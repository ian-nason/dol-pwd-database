# Employer contact and tax-identifier columns: necessity and redistribution scope

Assessed 2026-12-26 against the published revision
`12be447ddce92c4e86d54a76046eaf77181ec3a6` (sha256
`628d65b1586d0af8cc43e66d87c029b965d2fd0f025b082b8099247da3d1e5f9`),
prompted by the 2026-12-23 independent audit (section 5), which checked
aggregate presence only and asked for an explicit necessity/scope review.
Counts below are populated/distinct counts; no field values were inspected
or copied into this assessment.

## What the fields are and where they come from

`pw_determinations_fy2026q4` / `_fy2025q4` republish the DOL OFLC
prevailing-wage disclosure workbooks verbatim (128 source columns; see
`sources` for exact URLs, sha256 and bytes — `PW_Disclosure_Data_FY2026_Q4.xlsx`
and `PW_Disclosure_Data_FY2025_Q4.xlsx` from dol.gov, with the official
record-layout PDFs). Form ETA-9141 collects, and DOL's own public
disclosure files publish, three groups of direct-identification fields:

* **Employer point-of-contact** (`employer_poc_last_name`, `_first_name`,
  `_middle_name`, `_job_title`, `_address1/2`, `_city`, `_state`,
  `_postal_code`, `_country`, `_province`, `_phone`, `_phone_ext`,
  `_email`) plus the employer's business `employer_phone` /
  `employer_extension`. Populated on essentially every determination
  (FY2026 Q4: 206,476 of 206,476 rows have POC name, phone and email;
  ~49–51 thousand distinct emails/phones).
* **Tax identifiers**: `employer_fein` (populated on all rows, all
  9-digit; 51,668 distinct in FY2026 Q4) and `lawfirm_business_fein`
  (189,043 populated; 4,556 distinct).
* **Agent/attorney contact** (`agent_attorney_*` name, address, phone,
  email; `lawfirm_name_business_name`): populated on ~92% of rows.

**Redistribution scope.** These columns appear here because DOL publishes
them in its own public disclosure files; this dataset adds no field that
DOL does not itself disclose, and the `sources` table proves the exact
file identity. The redistribution scope is therefore exactly DOL's own
public-disclosure scope — nothing broader — but republication in queryable
DuckDB form does lower the cost of bulk harvesting (e.g., contact lists or
FEIN enumeration) relative to the original workbooks.

## Necessity for the supported analyses

None of the documented analyses need these fields. The sponsorship-atlas
recipes and the linkage checks in this repo use occupation (SOC/O*NET),
geography (worksite county/state/BLS area), dates, wage values, units,
levels, case numbers and `pw_tracking_number`. Employer identity, where an
analysis needs it at all, is the `employer_legal_business_name` /
`trade_name_dba` columns — never a contact person, phone, email or FEIN.
FEIN-based joins must not ship as reversible keys (see the builder README's
linkage discipline), and tracking-reference links are validated on timing
and uniqueness, not on employer fields.

## Guidance (binding for examples and derived outputs in this project)

* Analyses should not use POC, attorney-contact or FEIN fields for
  identification or linkage.
* These columns never appear in examples, published linkage outputs,
  dictionaries' example values, logs, or evidence files. The
  sponsorship-atlas package enforces this with a fixture test
  (`tests/test_privacy_rule.py`) that fails if any recipe, example or
  committed output names them.
* Evidence and receipts report populated counts and cardinalities only.

## Recommendation to the registry orchestrator (decision not taken here)

Two defensible options:

1. **Keep-as-published-by-DOL** (status quo): verbatim fidelity to the
   official disclosure file, zero divergence to document, and the scope is
   DOL's own. Cost: the dataset makes ~50k emails/phones and ~52k FEINs
   trivially harvestable, for columns no supported analysis uses.
2. **Drop-in-next-revision**: remove the direct-contact channels
   (`employer_poc_phone`, `employer_poc_phone_ext`, `employer_poc_email`,
   `employer_phone`, `employer_extension`, `agent_attorney_phone`,
   `agent_attorney_phone_ext`, `agent_attorney_email_address`), the POC and
   attorney person-name/address columns, and both FEIN columns from the
   published tables, keeping business names, geography and all wage/case
   fields. Document the projection in DICTIONARY.md and CHANGELOG.md, keep
   the `sources` table so anyone needing the dropped fields can fetch DOL's
   original file, and note the column-count change as a forward migration.

**Recommended: option 2 (drop in the next revision).** The fields are
unnecessary for every supported analysis, their only marginal effect in
this repackaging is to make bulk harvesting easier, and reproducibility is
preserved through the pinned source files. This repo already follows the
same reasoning elsewhere: the H-2B projection in the registry excludes
names, FEINs, contacts and detailed addresses by design. Until the
orchestrator decides, the published revision stays as is (dataset-only
description standard; no unreviewed republication change), and the binding
guidance above applies to all downstream work.
