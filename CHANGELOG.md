# Changelog — dol-pwd

## 2026-12-28 — 31 columns removed from the determination tables

* **Breaking schema change.** `pw_determinations_fy2026q4` and
  `pw_determinations_fy2025q4` now have 98 columns instead of 129, and
  `v_pw_determinations` has 99 instead of 130.
* Removed: the 14 `employer_poc_*` columns, `employer_phone`,
  `employer_extension`, `employer_fein`, the 13 `agent_attorney_*` columns
  and `lawfirm_business_fein`. Queries that name them will fail.
* Every other column, all row counts, the worksite tables, `editions` and
  `sources` are unchanged. Employer and law firm business names, employer
  business addresses and `type_of_representation` are still included.
* Revisions published before this date stay available at their own addresses
  and still contain the removed columns.

## 2026-12-23 — initial release

* FY2026 Q4 and FY2025 Q4 editions of the OFLC PW disclosure file
  (Form ETA-9141), PW Appendix A additional worksites, and LCA (ETA-9035)
  worksites, in separate per-edition tables at native grain.
* Style-aware verbatim loading (dates typed, ZIP codes zero-padded as
  published, Excel error literals preserved), dual-parser reconciliation,
  within-case worksite sequences, FY-cumulative proof, full source locks.
