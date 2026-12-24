# Data Dictionary

Source: [U.S. DOL OFLC public disclosure files](https://www.dol.gov/agencies/eta/foreign-labor/performance)
Editions FY2026_Q4 and FY2025_Q4 are separate FY-cumulative releases; never union them as if disjoint.

## editions

The two published editions carried in this release, with their reporting periods and the in-build cumulative proof.

Rows: 2

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| edition | VARCHAR | 0.0% | FY2025_Q4 | always filter or join within one edition; editions are separate releases of a cumulative file, not increments |
| fiscal_year | INTEGER | 0.0% | 2025 |  |
| reporting_period_start | DATE | 0.0% | 2024-10-01 |  |
| reporting_period_end | DATE | 0.0% | 2025-09-30 |  |
| cumulative | BOOLEAN | 0.0% | true |  |
| note | VARCHAR | 0.0% | OFLC Q4 disclosure files are FY-cumulative; reporting period per the record l... |  |

## lca_worksites_fy2025q4

LCA (Form ETA-9035) disclosed worksites, FY2025 Q4 (prior comparison vintage).

Rows: 897,289

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| source_row | BIGINT | 0.0% | 10 |  |
| case_number | VARCHAR | 0.0% | I-200-19299-110874 | joins pw_worksites_* to pw_determinations_* within the same edition; LCA case numbers join the dol-visas lca table (same program), never PW cases |
| worksite_workers | VARCHAR | 0.0% | 1 |  |
| secondary_entity | VARCHAR | 0.0% | N |  |
| secondary_entity_business_name | VARCHAR | 83.0% |   |  |
| worksite_address1 | VARCHAR | 0.0% | 	3712 Lake Clark St |  |
| worksite_address2 | VARCHAR | 68.5% |   |  |
| worksite_city | VARCHAR | 0.0% |   San Antonio |  |
| worksite_county | VARCHAR | 17.9% | ABBEVILLE |  |
| worksite_state | VARCHAR | 0.0% | ALABAMA |  |
| worksite_postal_code | VARCHAR | 0.0% | 00000 |  |
| wage_rate_of_pay_from | VARCHAR | 0.0% | 10.7 |  |
| wage_rate_of_pay_to | VARCHAR | 67.3% | 100 |  |
| wage_unit_of_pay | VARCHAR | 0.0% | Bi-Weekly |  |
| prevailing_wage | VARCHAR | 0.0% | 10.48 |  |
| pw_unit_of_pay | VARCHAR | 0.0% | Bi-Weekly |  |
| pw_tracking_number | VARCHAR | 99.9% | P-100-21120-277068 | LCA worksites: employer-reported PWD tracking number (documented cross-reference toward PW cases where populated) |
| pw_wage_level | VARCHAR | 8.2% | I |  |
| pw_oes_year | VARCHAR | 8.2% | 10/08/2020 - 6/30/2021 |  |
| pw_other_source | VARCHAR | 92.0% | CBA |  |
| pw_other_year | VARCHAR | 92.0% | 1990 |  |
| pw_survey_publisher | VARCHAR | 93.3% | #NAME? |  |
| pw_survey_name | VARCHAR | 93.3% |  AAMC Survey of Resident/Fellow Stipends and Benefits |  |
| worksite_seq | INTEGER | 0.0% | 1 |  |

## lca_worksites_fy2026q4

LCA (Form ETA-9035) disclosed worksites, FY2026 Q4: up to 10 physical worksite rows per case with per-site worker counts and wages; worksite_seq is the within-case sequence in workbook order.

Rows: 832,878

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| source_row | BIGINT | 0.0% | 10 |  |
| case_number | VARCHAR | 0.0% | I-200-21004-993926 | joins pw_worksites_* to pw_determinations_* within the same edition; LCA case numbers join the dol-visas lca table (same program), never PW cases |
| worksite_workers | VARCHAR | 0.0% | 1 |  |
| secondary_entity | VARCHAR | 0.0% | N |  |
| secondary_entity_business_name | VARCHAR | 84.0% |  Fiserv Inc |  |
| worksite_address1 | VARCHAR | 0.0% | 	11 River Court APT 2005 |  |
| worksite_address2 | VARCHAR | 68.9% |   |  |
| worksite_city | VARCHAR | 0.0% | 	Santa Monica |  |
| worksite_county | VARCHAR | 0.0% | ABBEVILLE COUNTY |  |
| worksite_state | VARCHAR | 0.0% | ALABAMA |  |
| worksite_postal_code | VARCHAR | 0.0% | 00000 |  |
| wage_rate_of_pay_from | VARCHAR | 0.0% | 10 |  |
| wage_rate_of_pay_to | VARCHAR | 67.8% | 100 |  |
| wage_unit_of_pay | VARCHAR | 0.0% | Bi-Weekly |  |
| prevailing_wage | VARCHAR | 0.0% | 10 |  |
| pw_unit_of_pay | VARCHAR | 0.0% | Bi-Weekly |  |
| pw_tracking_number | VARCHAR | 99.9% | P-100-22200-362915 | LCA worksites: employer-reported PWD tracking number (documented cross-reference toward PW cases where populated) |
| pw_wage_level | VARCHAR | 10.7% | I |  |
| pw_oes_year | VARCHAR | 10.7% | 7/1/2020 - 6/30/2021 |  |
| pw_other_source | VARCHAR | 89.5% | CBA |  |
| pw_other_year | VARCHAR | 89.5% | 1990 |  |
| pw_survey_publisher | VARCHAR | 90.9% | (06/2022 most current & custom survey)Pearl Meyer & Partners |  |
| pw_survey_name | VARCHAR | 90.9% |  US MBD/TRS Mercer/Gartner IT Survey  |  |
| worksite_seq | INTEGER | 0.0% | 1 |  |

## pw_determinations_fy2025q4

Prevailing wage determinations (Form ETA-9141), FY2025 Q4 cumulative disclosure file (prior comparison vintage). Same grain and rules as FY2026.

Rows: 249,555

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| source_row | BIGINT | 0.0% | 10 |  |
| case_number | VARCHAR | 0.0% | P-100-21291-651311 | joins pw_worksites_* to pw_determinations_* within the same edition; LCA case numbers join the dol-visas lca table (same program), never PW cases |
| case_status | VARCHAR | 0.0% | Center Director Review Affirmed Determination |  |
| received_date | DATE | 0.0% | 2021-10-18 |  |
| determination_date | DATE | 3.0% | 2023-03-20 |  |
| redetermination_date | DATE | 99.7% | 2023-10-31 |  |
| center_director_review_date | DATE | 100.0% | 2024-10-30 |  |
| withdrawal_date | DATE | 97.0% | 2024-10-01 |  |
| visa_class | VARCHAR | 0.0% | CW-1 |  |
| employer_poc_last_name | VARCHAR | 0.0% |   Huo |  |
| employer_poc_first_name | VARCHAR | 0.0% |  Arun |  |
| employer_poc_middle_name | VARCHAR | 79.8% |   |  |
| employer_poc_job_title | VARCHAR | 0.0% | 	HR Manager |  |
| employer_poc_address1 | VARCHAR | 0.0% | 	16767 N Perimeter Dr. |  |
| employer_poc_address2 | VARCHAR | 60.1% |   |  |
| employer_poc_city | VARCHAR | 0.0% |  Ada |  |
| employer_poc_state | VARCHAR | 0.2% | AK |  |
| employer_poc_postal_code | VARCHAR | 0.0% | 00234 |  |
| employer_poc_country | VARCHAR | 0.0% | AFGHANISTAN |  |
| employer_poc_province | VARCHAR | 94.8% |   |  |
| employer_poc_phone | VARCHAR | 0.0% |  +1 (808) 691-8518 |  |
| employer_poc_phone_ext | VARCHAR | 96.7% |   |  |
| employer_poc_email | VARCHAR | 0.0% |  GodshallR@ugicorp.com |  |
| employer_legal_business_name | VARCHAR | 0.0% |   PwC Product Sales LLC   |  |
| trade_name_dba | VARCHAR | 74.6% |   |  |
| employer_address_1 | VARCHAR | 0.0% | 	1105 CLARK STATION ROAD |  |
| employer_address_2 | VARCHAR | 64.5% |   |  |
| employer_city | VARCHAR | 0.0% |  Armonk |  |
| employer_state | VARCHAR | 0.2% | ALABAMA |  |
| employer_postal_code | VARCHAR | 0.0% |  32246  |  |
| employer_country | VARCHAR | 0.0% | AFGHANISTAN |  |
| employer_province | VARCHAR | 90.0% |   |  |
| employer_phone | VARCHAR | 0.0% | 10005550000 |  |
| employer_extension | VARCHAR | 95.7% |   |  |
| employer_fein | VARCHAR | 0.0% | 01-0024610 |  |
| naics_code | VARCHAR | 0.0% | -311121 |  |
| type_of_representation | VARCHAR | 0.0% | Agent |  |
| agent_attorney_last_name | VARCHAR | 8.5% |  ALLEN |  |
| agent_attorney_first_name | VARCHAR | 8.5% |  A John |  |
| agent_attorney_middle_name | VARCHAR | 52.1% |   |  |
| agent_attorney_address_1 | VARCHAR | 8.5% |  1524 Delancey Street, Floor 4 |  |
| agent_attorney_address_2 | VARCHAR | 30.0% |  # 1029 |  |
| agent_attorney_city | VARCHAR | 8.5% |  Fort Lauderdale |  |
| agent_attorney_state | VARCHAR | 12.1% | ALABAMA |  |
| agent_attorney_postal_code | VARCHAR | 8.5% |  M5X1A9 |  |
| agent_attorney_country | VARCHAR | 8.5% | AFGHANISTAN |  |
| agent_attorney_province | VARCHAR | 90.1% | 1010 |  |
| agent_attorney_phone | VARCHAR | 8.5% | (213) 375-1226 |  |
| agent_attorney_phone_ext | VARCHAR | 95.7% |   |  |
| agent_attorney_email_address | VARCHAR | 8.5% |  DBerger@gands-us.com |  |
| lawfirm_name_business_name | VARCHAR | 8.5% |   Somireddy Law Group PLLC |  |
| lawfirm_business_fein | VARCHAR | 8.5% | 01-0000000 |  |
| covered_by_acwia | VARCHAR | 0.0% | N |  |
| acwia_inst_higher_education | VARCHAR | 0.0% | N |  |
| acwia_affiliated_non_profit | VARCHAR | 0.0% | N |  |
| acwia_research_org | VARCHAR | 0.0% | N |  |
| acwia_status_changed | VARCHAR | 0.0% | N |  |
| prof_sports_league | VARCHAR | 0.0% | N |  |
| cba | VARCHAR | 0.0% | N |  |
| wage_source_requested | VARCHAR | 0.0% | DBA |  |
| survey_name | VARCHAR | 94.0% |  Occupational Employment and Wage Statistics Survey |  |
| survey_publication_date | DATE | 94.0% | 2003-10-27 |  |
| job_title | VARCHAR | 0.0% |    SOFTWARE DEVELOPER |  |
| supervise_other_emp | VARCHAR | 0.0% | N |  |
| emp_soc_codes | VARCHAR | 88.8% |  13-1161.00 |  |
| emp_soc_titles | VARCHAR | 88.8% |  Landscape Laborer. |  |
| required_education_level | VARCHAR | 0.0% | Associate's |  |
| required_other_degree | VARCHAR | 98.0% | 
The employer will accept a Doctor of Dental Surgery (DDS) Degree, Doctor of ... |  |
| required_education_major | VARCHAR | 21.8% | 	Bachelor's degree, or its equivalent, in Computer Science, Computer Engineer... |  |
| second_education | VARCHAR | 0.0% | N |  |
| second_education_major | VARCHAR | 0.9% | #NAME? |  |
| required_training | VARCHAR | 0.0% | N |  |
| required_training_months | VARCHAR | 98.4% | 0 |  |
| required_training_name | VARCHAR | 0.0% |  |  |
| required_experience | VARCHAR | 0.0% | N |  |
| required_experience_months | VARCHAR | 32.3% | 0 |  |
| required_occupation | VARCHAR | 0.0% |  |  |
| special_skills_requirements | VARCHAR | 0.0% | N |  |
| spec_req_license_cert | VARCHAR | 0.0% |  |  |
| spec_req_foreign_lang | VARCHAR | 0.0% |  |  |
| spec_req_res_fellow | VARCHAR | 0.0% |  |  |
| spec_req_other | VARCHAR | 0.0% |  |  |
| alternative_requirements | VARCHAR | 0.0% | N |  |
| alt_education_level | VARCHAR | 83.4% | Associate's |  |
| alt_other_degree | VARCHAR | 99.7% | "will accept three - or a four year degree" or "will accept a combination of ... |  |
| alt_education_major | VARCHAR | 84.8% | 	Bachelorâ€™s degree or its equivalent in Computer Science or a closely relat... |  |
| alt_training | VARCHAR | 0.0% | N |  |
| alt_training_months | VARCHAR | 99.8% | 0 |  |
| alt_training_name | VARCHAR | 0.0% |  |  |
| alt_experience | VARCHAR | 0.0% | N |  |
| alt_experience_months | VARCHAR | 85.2% | 0 |  |
| alt_special_skills | VARCHAR | 0.0% | N |  |
| alt_license_cert | VARCHAR | 0.0% |  |  |
| alt_foreign_language | VARCHAR | 0.0% |  |  |
| alt_res_fellowship | VARCHAR | 0.0% |  |  |
| alt_other_req | VARCHAR | 85.7% | 

5 years of progressive, postbaccalaureate experience in a data scientist/en... |  |
| suggested_soc_code | VARCHAR | 0.0% | 11-1011.00 |  |
| suggested_soc_title | VARCHAR | 0.0% |  Except Legal, Medical, and Executive |  |
| supervisor_job_title | VARCHAR | 26.3% |   |  |
| travel_required | VARCHAR | 0.0% | N |  |
| travel_details | VARCHAR | 73.2% | 	
***RFI Response***

As an initial note, international travel may be require... |  |
| primary_worksite_address_1 | VARCHAR | 0.0% | 	255 N. EGRET BAY BLVD |  |
| primary_worksite_address_2 | VARCHAR | 64.7% |   |  |
| primary_worksite_city | VARCHAR | 0.0% | 	Berkeley |  |
| primary_worksite_state | VARCHAR | 0.0% | ALABAMA |  |
| primary_worksite_county | VARCHAR | 0.8% | ABINGTON |  |
| primary_worksite_postal_code | VARCHAR | 0.0% |   94040  |  |
| other_worksite_location | VARCHAR | 0.0% | N |  |
| pwd_soc_code | VARCHAR | 0.0% |  |  |
| pwd_soc_title | VARCHAR | 3.0% | Accountants and Auditors |  |
| o_net_code | VARCHAR | 3.0% | 11-1011.03 |  |
| o_net_title | VARCHAR | 3.0% | Accountants and Auditors |  |
| o_net_code_combo | VARCHAR | 0.7% |  |  |
| o_net_title_combo | VARCHAR | 97.9% | Accountants and Auditors |  |
| pwd_wage_rate | VARCHAR | 3.0% | 10.02 |  |
| pwd_unit_of_pay | VARCHAR | 3.0% | Annual |  |
| pwd_oes_wage_level | VARCHAR | 8.4% | Level I |  |
| pwd_wage_source | VARCHAR | 3.0% | CBA |  |
| pwd_survey_name | VARCHAR | 96.1% |   Willis Towers Watson General Industry Middle Management, Professional and S... |  |
| alt_pwd_wage_rate | VARCHAR | 83.9% | 100006 |  |
| alt_pwd_unit_of_pay | VARCHAR | 83.9% | Bi-Weekly |  |
| alt_pwd_oes_wage_level | VARCHAR | 85.7% | Level I |  |
| alt_pwd_wage_source | VARCHAR | 83.9% | CBA |  |
| alt_pwd_survey_name | VARCHAR | 98.3% |   Willis Towers Watson General Industry Middle Management, Professional and S... |  |
| bls_area | VARCHAR | 3.9% | Abilene, TX |  |
| h2b_highest_pwd | VARCHAR | 90.1% | 10.02 |  |
| wage_det_notes | VARCHAR | 60.0% | 
 |  |
| prevail_wage_determ_date | DATE | 3.0% | 2024-10-01 |  |
| pwd_wage_expiration_date | DATE | 3.0% | 2024-06-29 |  |

## pw_determinations_fy2026q4

Prevailing wage determinations (Form ETA-9141), FY2026 Q4 cumulative disclosure file, native case+release grain: one row per case released in FY2026 (initial determination or post-determination decision dated 2025-10-01..2026-09-30). All employer-entered fields verbatim; dates typed.

Rows: 206,476

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| source_row | BIGINT | 0.0% | 10 |  |
| case_number | VARCHAR | 0.0% | P-100-21279-626907 | joins pw_worksites_* to pw_determinations_* within the same edition; LCA case numbers join the dol-visas lca table (same program), never PW cases |
| case_status | VARCHAR | 0.0% | Center Director Review Affirmed Determination |  |
| received_date | DATE | 0.0% | 2021-10-06 |  |
| determination_date | DATE | 3.4% | 2025-02-26 |  |
| redetermination_date | DATE | 99.6% | 2025-11-03 |  |
| center_director_review_date | DATE | 99.9% | 2025-11-04 |  |
| withdrawal_date | DATE | 96.6% | 2025-10-01 |  |
| visa_class | VARCHAR | 0.0% | CW-1 |  |
| employer_poc_last_name | VARCHAR | 0.0% |   PIEPHO |  |
| employer_poc_first_name | VARCHAR | 0.0% |   Travis |  |
| employer_poc_middle_name | VARCHAR | 79.2% |   |  |
| employer_poc_job_title | VARCHAR | 0.0% | 	HR Manager |  |
| employer_poc_address1 | VARCHAR | 0.0% | 	205 WATER STREET |  |
| employer_poc_address2 | VARCHAR | 60.3% |   |  |
| employer_poc_city | VARCHAR | 0.0% | 	Novi |  |
| employer_poc_state | VARCHAR | 0.2% | AK |  |
| employer_poc_postal_code | VARCHAR | 0.0% | 0000 |  |
| employer_poc_country | VARCHAR | 0.0% | AFGHANISTAN |  |
| employer_poc_province | VARCHAR | 94.7% |   |  |
| employer_poc_phone | VARCHAR | 0.0% | (208) 946-3905 |  |
| employer_poc_phone_ext | VARCHAR | 96.7% |   |  |
| employer_poc_email | VARCHAR | 0.0% |  Abhishek.Byrapogula@genpact.com  |  |
| employer_legal_business_name | VARCHAR | 0.0% | 	El Charro Texano, LLC |  |
| trade_name_dba | VARCHAR | 77.1% |   |  |
| employer_address_1 | VARCHAR | 0.0% | 	274 LAKE WALES DR |  |
| employer_address_2 | VARCHAR | 63.4% |   |  |
| employer_city | VARCHAR | 0.0% |  Albuquerque |  |
| employer_state | VARCHAR | 0.1% | ALABAMA |  |
| employer_postal_code | VARCHAR | 0.0% |  |  |
| employer_country | VARCHAR | 0.0% | AFGHANISTAN |  |
| employer_province | VARCHAR | 92.9% | 0 |  |
| employer_phone | VARCHAR | 0.0% | (208) 946-3905 |  |
| employer_extension | VARCHAR | 96.4% |   |  |
| employer_fein | VARCHAR | 0.0% | 01-0026590 |  |
| naics_code | VARCHAR | 0.0% | -3133 |  |
| type_of_representation | VARCHAR | 0.0% | Agent |  |
| agent_attorney_last_name | VARCHAR | 8.4% |   SYED |  |
| agent_attorney_first_name | VARCHAR | 8.4% |   Midhat |  |
| agent_attorney_middle_name | VARCHAR | 50.7% |  E |  |
| agent_attorney_address_1 | VARCHAR | 8.4% |   5625 Cypress Creek Parkway, Suite # 200 |  |
| agent_attorney_address_2 | VARCHAR | 30.9% |  # 1029 |  |
| agent_attorney_city | VARCHAR | 8.4% |   Houston |  |
| agent_attorney_state | VARCHAR | 11.6% | ALABAMA |  |
| agent_attorney_postal_code | VARCHAR | 8.4% | 00669 |  |
| agent_attorney_country | VARCHAR | 8.4% | ARGENTINA |  |
| agent_attorney_province | VARCHAR | 91.0% | Alberta |  |
| agent_attorney_phone | VARCHAR | 8.4% |  (312) 800-2889  |  |
| agent_attorney_phone_ext | VARCHAR | 95.6% |   |  |
| agent_attorney_email_address | VARCHAR | 8.4% |  PWDJDP@BAL.com  |  |
| lawfirm_name_business_name | VARCHAR | 8.4% |    Law Offices of Midhat Syed |  |
| lawfirm_business_fein | VARCHAR | 8.4% | 01-0000000 |  |
| covered_by_acwia | VARCHAR | 0.0% | N |  |
| acwia_inst_higher_education | VARCHAR | 0.0% | N |  |
| acwia_affiliated_non_profit | VARCHAR | 0.0% | N |  |
| acwia_research_org | VARCHAR | 0.0% | N |  |
| acwia_status_changed | VARCHAR | 0.0% | N |  |
| prof_sports_league | VARCHAR | 0.0% | N |  |
| cba | VARCHAR | 0.0% | N |  |
| wage_source_requested | VARCHAR | 0.0% | DBA |  |
| survey_name | VARCHAR | 92.5% | #NAME? |  |
| survey_publication_date | DATE | 92.5% | 2023-05-01 |  |
| job_title | VARCHAR | 0.0% |     Engineer I – Project, Beller Specialist |  |
| supervise_other_emp | VARCHAR | 0.0% | N |  |
| emp_soc_codes | VARCHAR | 89.1% |  15-2051.01 |  |
| emp_soc_titles | VARCHAR | 89.1% |  Amusement and Recreation Attendants |  |
| required_education_level | VARCHAR | 0.0% | Associate's |  |
| required_other_degree | VARCHAR | 98.1% |  Doctor of Veterinary Medicine (DVM) degree |  |
| required_education_major | VARCHAR | 22.2% | 
 Medical laboratory science, medical technology, clinical laboratory science... |  |
| second_education | VARCHAR | 0.0% | N |  |
| second_education_major | VARCHAR | 1.0% | 12 |  |
| required_training | VARCHAR | 0.0% | N |  |
| required_training_months | VARCHAR | 98.8% | 0 |  |
| required_training_name | VARCHAR | 0.0% |  |  |
| required_experience | VARCHAR | 0.0% | N |  |
| required_experience_months | VARCHAR | 32.8% | 0 |  |
| required_occupation | VARCHAR | 0.0% |  |  |
| special_skills_requirements | VARCHAR | 0.0% | N |  |
| spec_req_license_cert | VARCHAR | 0.0% |  |  |
| spec_req_foreign_lang | VARCHAR | 0.0% |  |  |
| spec_req_res_fellow | VARCHAR | 0.0% |  |  |
| spec_req_other | VARCHAR | 0.0% |  |  |
| alternative_requirements | VARCHAR | 0.0% | N |  |
| alt_education_level | VARCHAR | 84.1% | Associate's |  |
| alt_other_degree | VARCHAR | 99.8% | **Employer will accept a foreign diploma or degree equivalent to the required... |  |
| alt_education_major | VARCHAR | 85.7% |  Business Administration, any STEM field, or a related field. |  |
| alt_training | VARCHAR | 0.0% | N |  |
| alt_training_months | VARCHAR | 99.9% | 0 |  |
| alt_training_name | VARCHAR | 0.0% |  |  |
| alt_experience | VARCHAR | 0.0% | N |  |
| alt_experience_months | VARCHAR | 85.3% | 0 |  |
| alt_special_skills | VARCHAR | 0.0% | N |  |
| alt_license_cert | VARCHAR | 0.0% |  |  |
| alt_foreign_language | VARCHAR | 0.0% |  |  |
| alt_res_fellowship | VARCHAR | 0.0% |  |  |
| alt_other_req | VARCHAR | 86.3% | 

Employer is willing to accept three or four years of bachelor’s degree.

Em... |  |
| suggested_soc_code | VARCHAR | 0.0% | 11-1011.00 |  |
| suggested_soc_title | VARCHAR | 0.0% |  Except Maids and Housekeeping Cleaners |  |
| supervisor_job_title | VARCHAR | 27.4% |   |  |
| travel_required | VARCHAR | 0.0% | N |  |
| travel_details | VARCHAR | 71.3% | 	
***RFI Response***

DP World Tech US LLC (“DP World”) has partnered with cu... |  |
| primary_worksite_address_1 | VARCHAR | 0.0% | 	106 JONATHAN CT |  |
| primary_worksite_address_2 | VARCHAR | 64.3% |   |  |
| primary_worksite_city | VARCHAR | 0.0% |  Anchorage |  |
| primary_worksite_state | VARCHAR | 0.0% | ALABAMA |  |
| primary_worksite_county | VARCHAR | 1.0% | ABBEVILLE COUNTY |  |
| primary_worksite_postal_code | VARCHAR | 0.0% |  |  |
| other_worksite_location | VARCHAR | 0.0% | N |  |
| pwd_soc_code | VARCHAR | 0.0% |  |  |
| pwd_soc_title | VARCHAR | 3.4% | Accountants and Auditors |  |
| o_net_code | VARCHAR | 3.4% | 11-1011.00 |  |
| o_net_title | VARCHAR | 3.4% | Accountants and Auditors |  |
| o_net_code_combo | VARCHAR | 0.8% |  |  |
| o_net_title_combo | VARCHAR | 96.9% | Accountants and Auditors |  |
| pwd_wage_rate | VARCHAR | 3.4% | 10.02 |  |
| pwd_unit_of_pay | VARCHAR | 3.4% | Annual |  |
| pwd_oes_wage_level | VARCHAR | 9.7% | Level I |  |
| pwd_wage_source | VARCHAR | 3.4% | CBA |  |
| pwd_survey_name | VARCHAR | 95.2% | 	 Radford McLagan Compensation Database - US Prevailing Wage Report (H-1B/PER... |  |
| alt_pwd_wage_rate | VARCHAR | 84.7% | 10.17 |  |
| alt_pwd_unit_of_pay | VARCHAR | 84.7% | Hour |  |
| alt_pwd_oes_wage_level | VARCHAR | 86.8% | Level I |  |
| alt_pwd_wage_source | VARCHAR | 84.7% | CBA |  |
| alt_pwd_survey_name | VARCHAR | 98.0% | 	 Radford McLagan Compensation Database - US Prevailing Wage Report (H-1B/PER... |  |
| bls_area | VARCHAR | 4.4% | Abilene, TX |  |
| h2b_highest_pwd | VARCHAR | 88.2% | 10.47 |  |
| wage_det_notes | VARCHAR | 57.1% | 
 |  |
| prevail_wage_determ_date | DATE | 3.4% | 2025-11-03 |  |
| pwd_wage_expiration_date | DATE | 3.4% | 2026-06-29 |  |

## pw_worksites_fy2025q4

PW Appendix A additional worksites, FY2025 Q4 (prior comparison vintage).

Rows: 163,477

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| source_row | BIGINT | 0.0% | 10 |  |
| case_number | VARCHAR | 0.0% | P-100-23125-998565 | joins pw_worksites_* to pw_determinations_* within the same edition; LCA case numbers join the dol-visas lca table (same program), never PW cases |
| worksite_county | VARCHAR | 39.6% | ABBEVILLE |  |
| worksite_state | VARCHAR | 0.0% | ALABAMA |  |
| worksite_bls_area | VARCHAR | 0.0% | ABILENE, TX |  |
| soc_code | VARCHAR | 0.1% | 11-1011 |  |
| soc_title | VARCHAR | 0.1% | Accountants and Auditors |  |
| min_req_pw_source | VARCHAR | 0.1% | CBA |  |
| min_req_prevailing_wage | VARCHAR | 0.1% | 10.02 |  |
| min_req_pw_unit_of_pay | VARCHAR | 0.1% | Hour |  |
| alt_req_pw_source | VARCHAR | 97.3% | CBA |  |
| alt_req_prevailing_wage | VARCHAR | 97.3% | 100131 |  |
| alt_req_pw_unit_of_pay | VARCHAR | 97.3% | Hour |  |
| worksite_seq | INTEGER | 0.0% | 1 |  |

## pw_worksites_fy2026q4

PW Appendix A additional worksites, FY2026 Q4: multiple worksite rows per case; worksite_seq is the within-case sequence in workbook order; source_row is the workbook row.

Rows: 204,912

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| source_row | BIGINT | 0.0% | 10 |  |
| case_number | VARCHAR | 0.0% | P-100-25024-640971 | joins pw_worksites_* to pw_determinations_* within the same edition; LCA case numbers join the dol-visas lca table (same program), never PW cases |
| worksite_county | VARCHAR | 34.0% | ABBEVILLE COUNTY |  |
| worksite_state | VARCHAR | 0.0% | ALABAMA |  |
| worksite_bls_area | VARCHAR | 0.0% | ABILENE, TX |  |
| soc_code | VARCHAR | 3.4% | 11-1011 |  |
| soc_title | VARCHAR | 3.4% | Accountants and Auditors |  |
| min_req_pw_source | VARCHAR | 3.4% | CBA |  |
| min_req_prevailing_wage | VARCHAR | 3.4% | 10.12 |  |
| min_req_pw_unit_of_pay | VARCHAR | 3.4% | Hour |  |
| alt_req_pw_source | VARCHAR | 98.4% | OEWS (ACWIA) |  |
| alt_req_prevailing_wage | VARCHAR | 98.4% | 100194 |  |
| alt_req_pw_unit_of_pay | VARCHAR | 98.4% | Hour |  |
| worksite_seq | INTEGER | 0.0% | 1 |  |

## sources

Exact source identity of every input file (URL, sha256, bytes, retrieval time) plus the record layouts and disclosure index.

Rows: 13

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| file | VARCHAR | 0.0% | LCA_Worksites_FY2025_Q4.xlsx |  |
| edition | VARCHAR | 53.8% | FY2025_Q4 | always filter or join within one edition; editions are separate releases of a cumulative file, not increments |
| role | VARCHAR | 0.0% | layout/index |  |
| url | VARCHAR | 0.0% | https://www.dol.gov/agencies/eta/foreign-labor/performance |  |
| sha256 | VARCHAR | 0.0% | 0866f62ec16ef907d6b9243d02210797ee51a3b0618a60c28c7139d4b9663689 |  |
| bytes | BIGINT | 0.0% | 134090 |  |
| retrieved_utc | VARCHAR | 0.0% | 2026-12-23T19:47:00+00:00 |  |
| last_modified | VARCHAR | 53.8% | Thu, 12 Nov 2026 14:28:40 GMT |  |
