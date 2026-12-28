# Columns not included in the determination tables

DOL's `PW_Disclosure_Data` workbooks have 128 columns. `pw_determinations_fy2026q4`
and `pw_determinations_fy2025q4` carry 97 of them, plus `source_row`. These 31 are
not included:

| Group | Columns |
|---|---|
| Employer contact person (14) | `employer_poc_last_name`, `employer_poc_first_name`, `employer_poc_middle_name`, `employer_poc_job_title`, `employer_poc_address1`, `employer_poc_address2`, `employer_poc_city`, `employer_poc_state`, `employer_poc_postal_code`, `employer_poc_country`, `employer_poc_province`, `employer_poc_phone`, `employer_poc_phone_ext`, `employer_poc_email` |
| Employer phone (2) | `employer_phone`, `employer_extension` |
| Agent or attorney contact (13) | `agent_attorney_last_name`, `agent_attorney_first_name`, `agent_attorney_middle_name`, `agent_attorney_address_1`, `agent_attorney_address_2`, `agent_attorney_city`, `agent_attorney_state`, `agent_attorney_postal_code`, `agent_attorney_country`, `agent_attorney_province`, `agent_attorney_phone`, `agent_attorney_phone_ext`, `agent_attorney_email_address` |
| Federal tax numbers (2) | `employer_fein`, `lawfirm_business_fein` |

No key, hash or count derived from these columns is included either.

## What remains

Employer legal and trade names, employer business addresses, law firm names,
`type_of_representation`, and all case, job, occupation, worksite and wage columns.
The tables are not anonymous. All remaining text is carried exactly as filed:

* about 1,500 of the 456,031 determination rows come from an individual employer
  whose business name is also the contact person's name;
* 107 rows contain an email address and about 40 a phone number that the filer typed
  into another field, such as a business name or job requirement. In 31 rows the
  address, and in 11 rows the tax number, is the one given in a removed column.

## Getting the original columns

The `sources` table gives the DOL address, size and SHA-256 of each workbook.
Revisions of this dataset published before December 28, 2026 contain all 128 columns
and stay available at their own addresses.
