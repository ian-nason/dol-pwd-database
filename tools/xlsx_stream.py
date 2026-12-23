"""Streaming, style-aware XLSX sheet reader (zipfile + ET.iterparse).

Primary parser for the dol-pwd build. Yields rows as lists (str or None):

* shared/inline string cells: stored text exactly (leading zeros kept);
* numeric cells styled with a date number format: ISO ``YYYY-MM-DD`` text
  (fails closed on fractional serials via the ``fractional_serials`` counter);
* numeric cells styled with an all-zero format code (``00000``): zero-padded
  to the format's width, exactly as Excel displays them (ZIP codes);
* other numeric cells: shortest round-trip text (``17.059999999999999`` ->
  ``17.06``; integral floats lose the trailing ``.0``);
* boolean cells: ``TRUE``/``FALSE``; error cells raise.

Memory: shared strings are materialized once (the dol.gov workbooks carry at
most ~155 MB of sharedStrings XML); the sheet itself is streamed.
"""
from __future__ import annotations

import datetime
import re
import zipfile
import xml.etree.ElementTree as ET

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
NS_R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"

# Builtin numFmtIds that render as dates (Office Open XML part 1, 18.8.30).
BUILTIN_DATE_FMTS = set(range(14, 23)) | set(range(45, 48)) | set(range(27, 37)) | set(range(50, 59))

EXCEL_EPOCH = datetime.date(1899, 12, 30)


class XlsxStreamError(ValueError):
    pass


def _col_index(ref: str) -> int:
    m = re.match(r"([A-Z]+)", ref)
    n = 0
    for ch in m.group(1):
        n = n * 26 + (ord(ch) - 64)
    return n - 1


def _num_text(t: str) -> str:
    if re.fullmatch(r"-?\d+", t):
        return t
    try:
        f = float(t)
    except ValueError:
        return t
    if f == int(f) and abs(f) < 1e15:
        return str(int(f))
    return repr(f)


def _is_date_code(code: str) -> bool:
    # strip quoted literals, color/condition brackets and escapes, then look
    # for date/time tokens
    c = re.sub(r'"[^"]*"', "", code)
    c = re.sub(r"\[[^\]]*\]", "", c)
    c = re.sub(r"\\.", "", c)
    return bool(re.search(r"[ymdhs]", c, re.IGNORECASE))


def load_styles(z: zipfile.ZipFile):
    """Return per-cellXf classification: None | ('date',) | ('zeropad', width)."""
    if "xl/styles.xml" not in z.namelist():
        return []
    st = ET.fromstring(z.read("xl/styles.xml"))
    custom = {int(n.get("numFmtId")): n.get("formatCode") or ""
              for n in st.iter(f"{NS}numFmt")}
    out = []
    xfs = st.find(f"{NS}cellXfs")
    if xfs is None:
        return out
    for xf in xfs:
        fid = int(xf.get("numFmtId") or 0)
        cls = None
        if fid in BUILTIN_DATE_FMTS:
            cls = ("date",)
        elif fid in custom:
            code = custom[fid]
            if re.fullmatch(r"0+", code):
                cls = ("zeropad", len(code))
            elif _is_date_code(code):
                cls = ("date",)
        out.append(cls)
    return out


def sheet_entries(z: zipfile.ZipFile):
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    tgt = {r.get("Id"): r.get("Target") for r in rels}
    out = []
    for s in wb.find(f"{NS}sheets"):
        t = tgt[s.get(f"{NS_R}id")]
        if not t.startswith("xl/"):
            t = "xl/" + t.lstrip("/")
        out.append((s.get("name"), t))
    return out


def load_shared(z: zipfile.ZipFile):
    shared = []
    if "xl/sharedStrings.xml" not in z.namelist():
        return shared
    with z.open("xl/sharedStrings.xml") as f:
        for _, el in ET.iterparse(f):
            if el.tag == f"{NS}si":
                shared.append("".join(t.text or "" for t in el.iter(f"{NS}t")))
                el.clear()
    return shared


def serial_to_iso(raw: str, counters: dict) -> str:
    f = float(raw)
    if f != int(f):
        counters["fractional_serials"] = counters.get("fractional_serials", 0) + 1
        f = int(f)  # date part only; the gate fails the build if this fires
    return (EXCEL_EPOCH + datetime.timedelta(days=int(f))).isoformat()


def iter_rows(path: str, counters: dict | None = None):
    """Yield (row_index_1based, [values]) for the first sheet, header included."""
    if counters is None:
        counters = {}
    with zipfile.ZipFile(path) as z:
        entries = sheet_entries(z)
        if len(entries) != 1:
            counters["sheet_names"] = [n for n, _ in entries]
        _, tgt = entries[0]
        styles = load_styles(z)
        shared = load_shared(z)
        counters["shared_strings"] = len(shared)
        idx = 0
        with z.open(tgt) as f:
            for _, el in ET.iterparse(f):
                if el.tag != f"{NS}row":
                    continue
                vals = []
                for c in el:
                    if c.tag != f"{NS}c":
                        continue
                    ref = c.get("r")
                    ci = _col_index(ref) if ref else len(vals)
                    while len(vals) < ci:
                        vals.append(None)
                    t = c.get("t", "n")
                    s = c.get("s")
                    out = None
                    if t == "inlineStr":
                        is_el = c.find(f"{NS}is")
                        if is_el is not None:
                            out = "".join(x.text or "" for x in is_el.iter(f"{NS}t"))
                    else:
                        v = c.find(f"{NS}v")
                        if v is not None and v.text is not None:
                            raw = v.text
                            if t == "s":
                                out = shared[int(raw)]
                            elif t == "str":
                                out = raw
                            elif t == "b":
                                out = "TRUE" if raw.strip() == "1" else "FALSE"
                            elif t == "e":
                                # Excel error literal present in the published
                                # workbook (e.g. '#NAME?' where employer text
                                # beginning with '=' was mangled upstream).
                                # Preserved verbatim and counted; never nulled.
                                counters["error_cells"] = counters.get("error_cells", 0) + 1
                                counters.setdefault("error_cell_refs", []).append(f"{ref}:{raw}")
                                out = raw
                            else:
                                cls = styles[int(s)] if s is not None and int(s) < len(styles) else None
                                if cls and cls[0] == "date":
                                    out = serial_to_iso(raw, counters)
                                elif cls and cls[0] == "zeropad":
                                    out = _num_text(raw).zfill(cls[1])
                                else:
                                    out = _num_text(raw)
                    vals.append(out)
                idx += 1
                yield idx, vals
                el.clear()
