# dol-pwd-database

Build pipeline for [`Nason/dol-pwd-database`](https://huggingface.co/datasets/Nason/dol-pwd-database)
(registry id **`dol-pwd`**): U.S. Department of Labor, Office of Foreign
Labor Certification public disclosure data — **prevailing wage
determinations** (Form ETA-9141, native case+release grain), the **PW
Appendix A additional-worksite addendum**, and **LCA (Form ETA-9035)
disclosed worksites** — for two explicitly labeled editions, `FY2026_Q4`
and the prior comparison vintage `FY2025_Q4`.

## Model

| table | grain |
|---|---|
| `pw_determinations_fy2026q4` / `_fy2025q4` | one row per PW case released in the edition's reporting period (97 of the 128 workbook columns, verbatim, + `source_row`) |
| `pw_worksites_fy2026q4` / `_fy2025q4` | one row per additional worksite (Appendix A); `worksite_seq` = within-case sequence in workbook order |
| `lca_worksites_fy2026q4` / `_fy2025q4` | one row per disclosed LCA worksite (≤10 per case) with per-site workers and wages; `worksite_seq` as above |
| `editions`, `sources` | reporting periods + in-build cumulative proof; exact source identities (URL, sha256, bytes) |

Views `v_pw_determinations`, `v_pw_worksites`, `v_lca_worksites` union the
two editions with an `edition` label; they are conveniences, not a merged
series — OFLC Q4 files are FY-cumulative and a case can appear in both.

## Rules enforced by the build (fail closed)

* sources verified sha256 + bytes against `locks/source-lock.json` before reading;
* primary parser `tools/xlsx_stream.py` (style-aware streaming XLSX reader):
  stored text verbatim, date-styled serials → DATE, all-zero format codes
  (ZIP codes) zero-padded exactly as displayed, Excel error literals
  (`#NAME?`) preserved and counted, populated fields never cast to NULL;
* independent second parser (DuckDB `read_xlsx(all_varchar=true)`)
  reconciles row counts, per-column non-null counts, distinct case counts
  and wage-column sums for every workbook;
* worksite sequence conservation (`max(worksite_seq) = rows per case`), PW
  worksite → PW determination linkage within each edition, decision-date
  span proof of FY-cumulative coverage.

## Linkage discipline

A PWD case number and a later LCA/PERM case number are different
identifiers. Link across programs only through a documented cross-reference
(`pw_tracking_number` on LCA worksites, where populated) or by cohort
comparison on occupation, area, dates, program, units and wage level —
never by inferring a case match from similar wages. Employer-identity
matching is out of scope for this release.

A raw tracking-number match is a candidate, not a link: validate timing
(determination issued on or before the LCA filing; filing inside the PWD
validity window), uniqueness (one determination per reference), program
and worksite-state consistency first. On this revision (FY2026 Q4 LCA
worksites, validated 2026-12-26 against the pinned dol-visas release): 865
candidate rows → 752 validated (379 references, 465 LCA cases); 103 rows
cite a PERM-program determination from an LCA, 10 fail the validity
window. See the sponsorship-atlas package for the validation recipe.

## Columns not included

The determination tables leave out 31 workbook columns: the employer contact
person, the employer phone, the agent or attorney's contact details, and both
federal tax numbers. [PRIVACY-COLUMNS.md](PRIVACY-COLUMNS.md) lists them. The
build drops them while reading, and stops if one is missing from a workbook
or an unlisted contact column appears.

## Build and publish

```bash
# download the workbooks listed in locks/source-lock.json into raw/ first
python tools/make_source_manifest.py
python build_database.py            # writes data/dol_pwd.duckdb + DICTIONARY.md + evidence/
python -m pytest tests/ -q
python publish_to_hf.py             # verified release to Hugging Face
```
