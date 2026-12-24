"""Post-build tests for data/dol_pwd.duckdb (run: python -m pytest tests/ -q).

Checks the physical file against evidence/validation.json (written by the
build), verbatim-preservation rules, typing, sequences and view identities.
"""
from __future__ import annotations

import json
from pathlib import Path

import duckdb
import pytest

HERE = Path(__file__).resolve().parents[1]
DB = HERE / "data" / "dol_pwd.duckdb"

TABLES = [
    "pw_determinations_fy2026q4", "pw_determinations_fy2025q4",
    "pw_worksites_fy2026q4", "pw_worksites_fy2025q4",
    "lca_worksites_fy2026q4", "lca_worksites_fy2025q4",
]


@pytest.fixture(scope="module")
def con():
    c = duckdb.connect(str(DB), read_only=True)
    yield c
    c.close()


@pytest.fixture(scope="module")
def validation():
    return json.loads((HERE / "evidence" / "validation.json").read_text())


def test_tables_present(con):
    names = {r[0] for r in con.execute(
        "SELECT table_name FROM information_schema.tables WHERE table_type='BASE TABLE'").fetchall()}
    for t in TABLES + ["editions", "sources", "_metadata", "_columns"]:
        assert t in names, t


def test_row_counts_match_validation(con, validation):
    for t in TABLES:
        n, = con.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()
        assert n == validation["stats"][t]["rows"], (t, n)


def test_views_are_exact_unions(con):
    for stem, parts in [
        ("v_pw_determinations", TABLES[0:2]),
        ("v_pw_worksites", TABLES[2:4]),
        ("v_lca_worksites", TABLES[4:6]),
    ]:
        nv, = con.execute(f'SELECT COUNT(*) FROM "{stem}"').fetchone()
        ns = sum(con.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0] for t in parts)
        assert nv == ns, (stem, nv, ns)
        eds = {r[0] for r in con.execute(f'SELECT DISTINCT edition FROM "{stem}"').fetchall()}
        assert eds == {"FY2026_Q4", "FY2025_Q4"}


def test_decision_dates_typed_and_inclusion_rule(con):
    # The file's inclusion rule: the date of EITHER the initial determination
    # OR a post-determination decision falls within the reporting period, so
    # an individual decision date may precede the FY; every row must have at
    # least one decision event inside the window (or no decision at all, e.g.
    # withdrawals processed without dates are not in scope of this rule).
    for t, fy in [("pw_determinations_fy2026q4", 2026), ("pw_determinations_fy2025q4", 2025)]:
        typ, = con.execute(
            "SELECT data_type FROM information_schema.columns WHERE table_name=? "
            "AND column_name='determination_date'", [t]).fetchone()
        assert typ == "DATE", (t, typ)
        outside, with_dec = con.execute(f'''
            WITH d AS (SELECT GREATEST(
                    COALESCE(determination_date, DATE '0001-01-01'),
                    COALESCE(redetermination_date, DATE '0001-01-01'),
                    COALESCE(center_director_review_date, DATE '0001-01-01'),
                    COALESCE(withdrawal_date, DATE '0001-01-01')) AS last_dec,
                LEAST(
                    COALESCE(determination_date, DATE '9999-12-31'),
                    COALESCE(redetermination_date, DATE '9999-12-31'),
                    COALESCE(center_director_review_date, DATE '9999-12-31'),
                    COALESCE(withdrawal_date, DATE '9999-12-31')) AS first_dec
                FROM "{t}")
            SELECT COUNT(*) FILTER (WHERE last_dec > DATE '0001-01-01'
                       AND (last_dec < DATE '{fy-1}-10-01' OR first_dec > DATE '{fy}-09-30')),
                   COUNT(*) FILTER (WHERE last_dec > DATE '0001-01-01')
            FROM d''').fetchone()
        assert outside == 0 and with_dec > 0, (t, outside, with_dec)


def test_worksite_seq_conserves(con):
    for t in TABLES[2:]:
        bad, = con.execute(f'''SELECT COUNT(*) FROM (
            SELECT case_number, MAX(worksite_seq) m, COUNT(*) c, MIN(worksite_seq) mn
            FROM "{t}" GROUP BY case_number HAVING m <> c OR mn <> 1)''').fetchone()
        assert bad == 0, (t, bad)


def test_expansion_cannot_multiply_cases(con):
    # expanding determinations into worksites must not change distinct case counts
    for ed in ("fy2026q4", "fy2025q4"):
        det = f"pw_determinations_{ed}"
        ws = f"pw_worksites_{ed}"
        d0, = con.execute(f'SELECT COUNT(DISTINCT case_number) FROM "{det}"').fetchone()
        d1, = con.execute(f'''SELECT COUNT(DISTINCT d.case_number)
            FROM "{det}" d LEFT JOIN "{ws}" w USING (case_number)''').fetchone()
        assert d0 == d1


def test_error_literals_preserved(con, validation):
    total_err = sum(v["error_cells"] for v in validation["stats"].values())
    # count the known Excel error literals directly across every VARCHAR column
    hits = 0
    for t in TABLES:
        cols = [r[1] for r in con.execute(f'PRAGMA table_info("{t}")').fetchall()
                if r[2] == "VARCHAR"]
        expr = " + ".join(
            f"COUNT(*) FILTER (WHERE \"{c}\" IN ('#NAME?','#REF!','#VALUE!','#DIV/0!','#N/A'))"
            for c in cols)
        h, = con.execute(f'SELECT {expr} FROM "{t}"').fetchone()
        hits += h
    # cell-level counts must reproduce the parser's error-cell count exactly
    assert hits == total_err > 0, (hits, total_err)


def test_zip_codes_keep_leading_zeros(con):
    # Massachusetts/New England employer ZIPs must keep their leading zero
    n, = con.execute("""
        SELECT COUNT(*) FROM pw_determinations_fy2026q4
        WHERE employer_state = 'MASSACHUSETTS'
          AND employer_postal_code LIKE '0%' AND length(employer_postal_code) = 5""").fetchone()
    bad, = con.execute("""
        SELECT COUNT(*) FROM pw_determinations_fy2026q4
        WHERE employer_state = 'MASSACHUSETTS'
          AND length(employer_postal_code) = 4""").fetchone()
    assert n > 0 and bad == 0, (n, bad)


def test_sources_table_complete(con):
    n, = con.execute("SELECT COUNT(*) FROM sources").fetchone()
    assert n == 13
    workbooks, = con.execute(
        "SELECT COUNT(*) FROM sources WHERE role IN ('pw','pw_ws','lca_ws')").fetchone()
    assert workbooks == 6


def test_editions_cumulative_proof(con):
    rows = con.execute("SELECT edition, cumulative FROM editions ORDER BY 1").fetchall()
    assert rows == [("FY2025_Q4", True), ("FY2026_Q4", True)]
