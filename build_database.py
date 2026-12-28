#!/usr/bin/env python3
"""Build dol_pwd.duckdb — DOL OFLC prevailing wage determinations + disclosed worksites.

Product (registry id ``dol-pwd``): the OFLC Prevailing Wage program (Form
ETA-9141) public disclosure files at native case+release grain, their
Appendix A additional-worksite addendum, and the LCA (Form ETA-9035)
worksites file, for two explicitly labeled editions: FY2026 Q4 and the prior
comparison vintage FY2025 Q4. The OFLC quarterly Q4 files are FY-cumulative
(reporting period Oct 1 - Sep 30 printed in each record layout; proven again
in-build from decision-date spans), so FY2025 Q4 is the correct prior
vintage. Editions are kept in separate tables - no merging, no deduplication
across vintages.

Loading rules:
* every raw file is verified (sha256 + bytes) against locks/source-lock.json
  before it is read - fail closed;
* the primary parser is tools/xlsx_stream.py (style-aware streaming reader):
  stored text verbatim, date-styled serials -> DATE, all-zero format codes
  (ZIP codes) zero-padded exactly as displayed, numerics as shortest
  round-trip text; populated fields are never cast to NULL;
* the 31 contact and tax-identifier columns in EXCLUDED_PW_COLS are dropped
  while the workbook is read, so their values never reach the database, the
  logs or the evidence files;
* an independent second parser (DuckDB ``read_xlsx(all_varchar=true)``)
  reconciles row counts, per-column non-null counts, distinct case counts
  and wage-column sums - fail closed on any difference;
* worksite tables carry ``source_row`` (the workbook row number) and
  ``worksite_seq`` (within-case sequence in file order).

Usage: python build_database.py [--raw-dir DIR] [--db PATH] [--out DIR]
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import re
import sys
import time
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "tools"))
sys.path.insert(0, "/home/inason/datapond-maintenance/datapond-build/src")

from xlsx_stream import _col_index, iter_rows  # noqa: E402
from datapond_build import connect, ensure_metadata, build_columns_table, export_dictionary  # noqa: E402
from datapond_build.checks import Checker  # noqa: E402

DEFAULT_RAW = str(HERE / "raw")

# edition label -> (file kind -> workbook)
EDITIONS = {
    "FY2026_Q4": {
        "pw": "PW_Disclosure_Data_FY2026_Q4.xlsx",
        "pw_ws": "PW_Worksites_FY2026_Q4.xlsx",
        "lca_ws": "LCA_Worksites_FY2026_Q4.xlsx",
        "fy": 2026,
    },
    "FY2025_Q4": {
        "pw": "PW_Disclosure_Data_FY2025_Q4.xlsx",
        "pw_ws": "PW_Worksites_FY2025_Q4.xlsx",
        "lca_ws": "LCA_Worksites_FY2025_Q4.xlsx",
        "fy": 2025,
    },
}

TABLE_OF = {
    ("pw", "FY2026_Q4"): "pw_determinations_fy2026q4",
    ("pw", "FY2025_Q4"): "pw_determinations_fy2025q4",
    ("pw_ws", "FY2026_Q4"): "pw_worksites_fy2026q4",
    ("pw_ws", "FY2025_Q4"): "pw_worksites_fy2025q4",
    ("lca_ws", "FY2026_Q4"): "lca_worksites_fy2026q4",
    ("lca_ws", "FY2025_Q4"): "lca_worksites_fy2025q4",
}

# Columns the record layout defines as dates (all stored as date-styled
# serials in the workbooks). OFLC-issued decision dates must be castable
# (hard gate); SOFT_DATE_COLS are employer-entered and stay VARCHAR if any
# value is not a clean date (recorded, never nulled).
PW_DATE_COLS = [
    "received_date", "determination_date", "redetermination_date",
    "center_director_review_date", "withdrawal_date",
    "survey_publication_date", "prevail_wage_determ_date",
    "pwd_wage_expiration_date",
]
SOFT_DATE_COLS = {"survey_publication_date"}

# Columns of the PW determination workbooks that are not carried: the employer
# contact person, the employer phone, the agent or attorney's personal contact
# details, and both federal tax numbers. The build stops if one is missing from
# a workbook, so a renamed column cannot slip through.
EXCLUDED_PW_COLS = tuple(
    [f"employer_poc_{c}" for c in (
        "last_name", "first_name", "middle_name", "job_title", "address1", "address2",
        "city", "state", "postal_code", "country", "province", "phone", "phone_ext", "email")]
    + ["employer_phone", "employer_extension", "employer_fein"]
    + [f"agent_attorney_{c}" for c in (
        "last_name", "first_name", "middle_name", "address_1", "address_2", "city", "state",
        "postal_code", "country", "province", "phone", "phone_ext", "email_address")]
    + ["lawfirm_business_fein"])
EXCLUDED = {"pw": EXCLUDED_PW_COLS, "pw_ws": (), "lca_ws": ()}
RETAINED_PW_COLS = 97  # of 128 workbook columns

WAGE_SUM_COLS = {
    "pw": ["pwd_wage_rate", "alt_pwd_wage_rate"],
    "pw_ws": ["min_req_prevailing_wage", "alt_req_prevailing_wage"],
    "lca_ws": ["worksite_workers", "wage_rate_of_pay_from", "prevailing_wage"],
}

CHUNK = 20_000


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def verify_lock(raw_dir: Path, ck: Checker) -> dict:
    lock = json.loads((HERE / "locks" / "source-lock.json").read_text())
    by_name = {f["file"]: f for f in lock["files"]}
    for kinds in EDITIONS.values():
        for k in ("pw", "pw_ws", "lca_ws"):
            name = kinds[k]
            p = raw_dir / name
            ent = by_name[name]
            ok_b = p.stat().st_size == ent["bytes"]
            ok_h = sha256_file(p) == ent["sha256"]
            ck.check(f"lock {name}", ok_b and ok_h,
                     f"bytes {p.stat().st_size} vs {ent['bytes']}, sha {'ok' if ok_h else 'MISMATCH'}")
    return lock


def split_columns(header: list[str], excluded) -> tuple[list[str], list[int]]:
    """(retained names, their positions) of a workbook header; fails closed."""
    cols = [h.strip().lower() for h in header]
    if len(cols) != len(set(cols)):
        raise ValueError("duplicate headers")
    missing = [c for c in excluded if c not in cols]
    if missing:
        raise ValueError(f"columns to exclude are not in the workbook: {missing}")
    keep = [i for i, c in enumerate(cols) if c not in set(excluded)]
    left = [cols[i] for i in keep if re.search(r"_poc_|agent_attorney|fein|phone|email", cols[i])]
    if excluded and left:
        raise ValueError(f"unreviewed contact or tax columns: {left}")
    return [cols[i] for i in keep], keep


def load_workbook(con, path: Path, table: str, ck: Checker, excluded=()) -> dict:
    """Stream the workbook into ``table`` (all VARCHAR + source_row BIGINT)."""
    counters: dict = {}
    t0 = time.time()
    rows_iter = iter_rows(str(path), counters)
    _, header = next(rows_iter)
    cols, keep = split_columns(header, excluded)
    decl = ", ".join(f'"{c}" VARCHAR' for c in cols)
    con.execute(f'CREATE TABLE "{table}" (source_row BIGINT, {decl})')
    buf = []
    pending_empty = []  # all-NULL rows held back; kept only if data follows
    n = 0
    interior_empty = 0
    width = len(header)
    for ridx, vals in rows_iter:
        if len(vals) < width:
            vals = vals + [None] * (width - len(vals))
        elif len(vals) > width:
            extra = [v for v in vals[width:] if v is not None]
            if extra:
                raise ValueError(f"{path.name} row {ridx}: {len(extra)} values beyond header width")
            vals = vals[:width]
        if all(v is None for v in vals):
            # phantom styled-but-valueless row (the PW workbooks carry
            # hundreds of thousands of these after the last data row);
            # only the row index is held back
            pending_empty.append(ridx)
            continue
        if pending_empty:
            interior_empty += len(pending_empty)
            buf.extend([[r] + [None] * len(keep) for r in pending_empty])
            n += len(pending_empty)
            pending_empty = []
        buf.append([ridx] + [vals[i] for i in keep])
        n += 1
        if len(buf) >= CHUNK:
            _flush(con, table, cols, buf)
            buf = []
    if buf:
        _flush(con, table, cols, buf)
    trailing_empty = len(pending_empty)
    ck.check(f"{table}: no interior all-empty rows", interior_empty == 0, str(interior_empty))
    ck.check(f"{table}: trailing phantom rows dropped ({trailing_empty:,})", True,
             "styled rows with no values after the last data row")
    counters["trailing_empty_rows"] = trailing_empty
    counters["interior_empty_rows"] = interior_empty
    ck.check(f"{table}: no fractional date serials",
             counters.get("fractional_serials", 0) == 0,
             str(counters.get("fractional_serials", 0)))
    ck.check(f"{table}: single sheet", "sheet_names" not in counters,
             str(counters.get("sheet_names")))
    refs = counters.get("error_cell_refs", [])
    kept_refs = [r for r in refs if _col_index(r) in set(keep)]
    errs = len(kept_refs)
    ck.check(f"{table}: Excel error literals preserved verbatim ({errs})", True,
             "; ".join(kept_refs[:8]))
    print(f"    streamed {n:,} rows from {path.name} in {time.time()-t0:.0f}s")
    return {"rows": n, "cols": cols,
            "columns_excluded": len(header) - len(keep),
            "error_cells": errs,
            "error_cell_refs": kept_refs[:20],
            "trailing_empty_rows_dropped": counters.get("trailing_empty_rows", 0)}


def _flush(con, table, cols, buf):
    df = pd.DataFrame(buf, columns=["source_row"] + cols, dtype=object)
    chunk_df = df  # noqa: F841 - referenced by name in SQL
    con.execute(f'INSERT INTO "{table}" SELECT * FROM chunk_df')


def reconcile(con, path: Path, table: str, kind: str, ck: Checker) -> None:
    """Independent parser reconciliation: DuckDB read_xlsx(all_varchar)."""
    x = f"read_xlsx('{path}', all_varchar=true)"
    cols = [r[1] for r in con.execute(f'PRAGMA table_info("{table}")').fetchall()
            if r[1] != "source_row"]
    wage_cols = [c for c in WAGE_SUM_COLS[kind] if c in cols]

    def agg(rel, upper):
        parts = ["COUNT(*)", "COUNT(DISTINCT " + ("CASE_NUMBER" if upper else "case_number") + ")"]
        parts += [f'COUNT("{c.upper() if upper else c}")' for c in cols]
        parts += [f'COALESCE(SUM(TRY_CAST("{c.upper() if upper else c}" AS DOUBLE)),0)'
                  for c in wage_cols]
        parts += [f'COUNT(TRY_CAST("{c.upper() if upper else c}" AS DOUBLE))' for c in wage_cols]
        return con.execute("SELECT " + ", ".join(parts) + f" FROM {rel}").fetchone()

    mine = agg(f'"{table}"', False)
    theirs = agg(x, True)
    ck.check(f"{table}: row count {mine[0]:,} == read_xlsx", mine[0] == theirs[0],
             f"read_xlsx {theirs[0]:,}")
    ck.check(f"{table}: distinct case_number {mine[1]:,}", mine[1] == theirs[1],
             f"read_xlsx {theirs[1]:,}")
    nn_m, nn_t = mine[2:2 + len(cols)], theirs[2:2 + len(cols)]
    bad = [c for c, a, b in zip(cols, nn_m, nn_t) if a != b]
    ck.check(f"{table}: per-column non-null counts match ({len(cols)} cols)",
             not bad, f"mismatch: {bad[:5]}")
    off = 2 + len(cols)
    for i, c in enumerate(wage_cols):
        sa, sb = mine[off + i], theirs[off + i]
        ca, cb = mine[off + len(wage_cols) + i], theirs[off + len(wage_cols) + i]
        ok = ca == cb and (abs(sa - sb) <= 1e-6 * max(1.0, abs(sa)))
        ck.check(f"{table}: {c} castable count+sum match", ok,
                 f"mine n={ca} sum={sa}; read_xlsx n={cb} sum={sb}")
    n_mine = mine[0]
    # source_row contiguity (order comes from the streaming parser itself)
    lo, hi, cnt = con.execute(
        f'SELECT MIN(source_row), MAX(source_row), COUNT(DISTINCT source_row) FROM "{table}"').fetchone()
    ck.check(f"{table}: source_row contiguous 2..{hi}", lo == 2 and cnt == n_mine and hi == n_mine + 1,
             f"min {lo} max {hi} distinct {cnt}")


def type_dates(con, table: str, ck: Checker) -> None:
    cols = {r[1] for r in con.execute(f'PRAGMA table_info("{table}")').fetchall()}
    for c in PW_DATE_COLS:
        if c not in cols:
            ck.check(f"{table}: expected date column {c} present", False, "missing")
            continue
        bad, = con.execute(
            f'SELECT COUNT(*) FROM "{table}" WHERE "{c}" IS NOT NULL '
            f"AND TRY_CAST(\"{c}\" AS DATE) IS NULL").fetchone()
        if c in SOFT_DATE_COLS:
            ck.check(f"{table}: {c} soft date ({bad} non-date values kept verbatim)", True,
                     "typed DATE" if bad == 0 else "kept VARCHAR")
        else:
            ck.check(f"{table}: {c} all ISO-castable", bad == 0, f"{bad} non-castable")
        if bad == 0:
            con.execute(f'ALTER TABLE "{table}" ALTER COLUMN "{c}" SET DATA TYPE DATE')


def add_worksite_seq(con, table: str, ck: Checker) -> None:
    con.execute(f'ALTER TABLE "{table}" ADD COLUMN worksite_seq INTEGER')
    con.execute(f'''
        UPDATE "{table}" t SET worksite_seq = s.seq FROM (
            SELECT source_row,
                   row_number() OVER (PARTITION BY case_number ORDER BY source_row) AS seq
            FROM "{table}") s
        WHERE t.source_row = s.source_row''')
    n, = con.execute(f'SELECT COUNT(*) FROM "{table}"').fetchone()
    k, = con.execute(
        f'SELECT COUNT(*) FROM (SELECT case_number, MAX(worksite_seq) m, COUNT(*) c '
        f'FROM "{table}" GROUP BY case_number HAVING m <> c)').fetchone()
    ck.check(f"{table}: worksite_seq conserves per-case row counts ({n:,} rows)",
             k == 0, f"{k} cases off")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw-dir", default=DEFAULT_RAW)
    ap.add_argument("--db", default=str(HERE / "data" / "dol_pwd.duckdb"))
    ap.add_argument("--out", default=str(HERE), help="where DICTIONARY.md and evidence/ are written")
    args = ap.parse_args()
    out_dir = Path(args.out)
    raw_dir = Path(args.raw_dir)
    db_path = Path(args.db)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    ck = Checker("dol-pwd build gates")
    lock = verify_lock(raw_dir, ck)
    if ck.failures:
        ck.report()
        return 2

    con = connect(db_path, fresh=True, memory_limit="3GB", threads=4)
    stats = {}
    for ed, kinds in EDITIONS.items():
        for kind in ("pw", "pw_ws", "lca_ws"):
            name = kinds[kind]
            table = TABLE_OF[(kind, ed)]
            print(f"  loading {name} -> {table}")
            stats[table] = load_workbook(con, raw_dir / name, table, ck, EXCLUDED[kind])
            if kind == "pw":
                ck.check(f"{table}: {RETAINED_PW_COLS} workbook columns carried",
                         len(stats[table]["cols"]) == RETAINED_PW_COLS, str(len(stats[table]["cols"])))
            reconcile(con, raw_dir / name, table, kind, ck)

    for ed in EDITIONS:
        type_dates(con, TABLE_OF[("pw", ed)], ck)
        add_worksite_seq(con, TABLE_OF[("pw_ws", ed)], ck)
        add_worksite_seq(con, TABLE_OF[("lca_ws", ed)], ck)

    # FY-cumulative proof: earliest and latest decision event per PW edition
    spans = {}
    for ed, kinds in EDITIONS.items():
        fy = kinds["fy"]
        t = TABLE_OF[("pw", ed)]
        lo, hi, n_outside = con.execute(f'''
            WITH d AS (SELECT LEAST(
                    COALESCE(determination_date, DATE '9999-12-31'),
                    COALESCE(redetermination_date, DATE '9999-12-31'),
                    COALESCE(center_director_review_date, DATE '9999-12-31'),
                    COALESCE(withdrawal_date, DATE '9999-12-31')) AS first_dec,
                GREATEST(
                    COALESCE(determination_date, DATE '0001-01-01'),
                    COALESCE(redetermination_date, DATE '0001-01-01'),
                    COALESCE(center_director_review_date, DATE '0001-01-01'),
                    COALESCE(withdrawal_date, DATE '0001-01-01')) AS last_dec
                FROM "{t}")
            SELECT MIN(first_dec) FILTER (WHERE first_dec < DATE '9999-12-31'),
                   MAX(last_dec)  FILTER (WHERE last_dec  > DATE '0001-01-01'),
                   COUNT(*) FILTER (WHERE last_dec > DATE '0001-01-01'
                       AND (last_dec < DATE '{fy-1}-10-01' OR first_dec > DATE '{fy}-09-30'))
            FROM d''').fetchone()
        spans[ed] = {"min_decision": str(lo), "max_decision": str(hi),
                     "rows_decided_outside_fy": n_outside}
        ck.check(f"{t}: decision dates span the full FY (cumulative file)",
                 lo is not None and lo <= datetime.date(fy - 1, 12, 31)
                 and hi >= datetime.date(fy, 9, 1),
                 f"{lo}..{hi}, outside-FY decided rows {n_outside}")

    # PW worksites -> PW determinations linkage within each edition
    linkage = {}
    for ed in EDITIONS:
        ws, det = TABLE_OF[("pw_ws", ed)], TABLE_OF[("pw", ed)]
        tot, unmatched = con.execute(
            f'SELECT COUNT(*), COUNT(*) FILTER (WHERE d.case_number IS NULL) '
            f'FROM "{ws}" w LEFT JOIN (SELECT DISTINCT case_number FROM "{det}") d USING (case_number)'
        ).fetchone()
        linkage[ed] = {"pw_worksite_rows": tot, "unmatched_to_determinations": unmatched}
        ck.check(f"{ws}: rows link to {det} (within-program)", unmatched == 0,
                 f"{unmatched}/{tot} unmatched")

    # editions + sources tables
    con.execute("""CREATE TABLE editions (
        edition VARCHAR, fiscal_year INTEGER, reporting_period_start DATE,
        reporting_period_end DATE, cumulative BOOLEAN, note VARCHAR)""")
    for ed, kinds in EDITIONS.items():
        fy = kinds["fy"]
        con.execute("INSERT INTO editions VALUES (?,?,?,?,?,?)", [
            ed, fy, datetime.date(fy - 1, 10, 1), datetime.date(fy, 9, 30), True,
            "OFLC Q4 disclosure files are FY-cumulative; reporting period per the record layout, "
            f"proven in-build: decisions span {spans[ed]['min_decision']}..{spans[ed]['max_decision']}"])
    by_name = {f["file"]: f for f in lock["files"]}
    con.execute("""CREATE TABLE sources (
        file VARCHAR, edition VARCHAR, role VARCHAR, url VARCHAR,
        sha256 VARCHAR, bytes BIGINT, retrieved_utc VARCHAR, last_modified VARCHAR)""")
    for ed, kinds in EDITIONS.items():
        for kind in ("pw", "pw_ws", "lca_ws"):
            e = by_name[kinds[kind]]
            con.execute("INSERT INTO sources VALUES (?,?,?,?,?,?,?,?)", [
                e["file"], ed, kind, e["url"], e["sha256"], e["bytes"],
                e["retrieved_utc"], e.get("last_modified")])
    for e in lock["files"]:
        if e["file"].endswith((".pdf", ".html")):
            con.execute("INSERT INTO sources VALUES (?,?,?,?,?,?,?,?)", [
                e["file"], None, "layout/index", e["url"], e["sha256"], e["bytes"],
                e["retrieved_utc"], e.get("last_modified")])

    # convenience views (never summed into base-table counts)
    for kind, stem in (("pw", "pw_determinations"), ("pw_ws", "pw_worksites"),
                       ("lca_ws", "lca_worksites")):
        parts = [f"SELECT '{ed}' AS edition, * FROM \"{TABLE_OF[(kind, ed)]}\"" for ed in EDITIONS]
        con.execute(f'CREATE VIEW "v_{stem}" AS ' + " UNION ALL ".join(parts))

    descriptions = {
        "pw_determinations_fy2026q4": "Prevailing wage determinations (Form ETA-9141), FY2026 Q4 cumulative disclosure file, native case+release grain: one row per case released in FY2026 (initial determination or post-determination decision dated 2025-10-01..2026-09-30). Carries 97 of the 128 workbook columns, verbatim, with dates typed. The employer contact person, employer phone, agent or attorney contact details and federal tax numbers are not included.",
        "pw_determinations_fy2025q4": "Prevailing wage determinations (Form ETA-9141), FY2025 Q4 cumulative disclosure file (prior comparison vintage). Same grain, columns and rules as FY2026.",
        "pw_worksites_fy2026q4": "PW Appendix A additional worksites, FY2026 Q4: multiple worksite rows per case; worksite_seq is the within-case sequence in workbook order; source_row is the workbook row.",
        "pw_worksites_fy2025q4": "PW Appendix A additional worksites, FY2025 Q4 (prior comparison vintage).",
        "lca_worksites_fy2026q4": "LCA (Form ETA-9035) disclosed worksites, FY2026 Q4: up to 10 physical worksite rows per case with per-site worker counts and wages; worksite_seq is the within-case sequence in workbook order.",
        "lca_worksites_fy2025q4": "LCA (Form ETA-9035) disclosed worksites, FY2025 Q4 (prior comparison vintage).",
        "editions": "The two published editions carried in this release, with their reporting periods and the in-build cumulative proof.",
        "sources": "Exact source identity of every input file (URL, sha256, bytes, retrieval time) plus the record layouts and disclosure index.",
    }
    join_hints = {
        "case_number": "joins pw_worksites_* to pw_determinations_* within the same edition; LCA case numbers join the dol-visas lca table (same program), never PW cases",
        "pw_tracking_number": "LCA worksites: employer-reported PWD tracking number (documented cross-reference toward PW cases where populated)",
        "edition": "always filter or join within one edition; editions are separate releases of a cumulative file, not increments",
    }
    ensure_metadata(con, descriptions=descriptions,
                    source_url="https://www.dol.gov/agencies/eta/foreign-labor/performance",
                    license="Public domain (U.S. DOL public disclosure data)")
    build_columns_table(con, join_hints=join_hints)
    export_dictionary(con, out_dir / "DICTIONARY.md", intro=[
        "Source: [U.S. DOL OFLC public disclosure files](https://www.dol.gov/agencies/eta/foreign-labor/performance)",
        "Editions FY2026_Q4 and FY2025_Q4 are separate FY-cumulative releases; never union them as if disjoint.",
        "The determination tables carry 97 of the 128 workbook columns. The employer contact person, employer phone, agent or attorney contact details and federal tax numbers are not included.",
    ], style="registry")

    rc = ck.report()
    (out_dir / "evidence").mkdir(parents=True, exist_ok=True)
    (out_dir / "evidence" / "validation.json").write_text(json.dumps({
        "built_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "stats": {t: {"rows": s["rows"], "columns_excluded": s["columns_excluded"],
                      "error_cells": s["error_cells"],
                      "error_cell_refs": s["error_cell_refs"],
                      "trailing_empty_rows_dropped": s["trailing_empty_rows_dropped"]}
                  for t, s in stats.items()},
        "spans": spans, "pw_linkage": linkage,
        "gates": {"failures": ck.failures},
    }, indent=2) + "\n")
    con.close()
    ck.exit_if_failed()
    print("BUILD OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
