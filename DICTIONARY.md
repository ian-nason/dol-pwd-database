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

Rows: 985,032

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| source_row | BIGINT | 0.0% | 10 |  |
| case_number | VARCHAR | 74.7% | P-100-21291-651311 | joins pw_worksites_* to pw_determinations_* within the same edition; LCA case numbers join the dol-visas lca table (same program), never PW cases |
| case_status | VARCHAR | 74.7% | Center Director Review Affirmed Determination |  |
| received_date | DATE | 74.7% | 2021-10-18 |  |
| determination_date | DATE | 75.4% | 2023-03-20 |  |
| redetermination_date | DATE | 99.9% | 2023-10-31 |  |
| center_director_review_date | DATE | 100.0% | 2024-10-30 |  |
| withdrawal_date | DATE | 99.2% | 2024-10-01 |  |
| visa_class | VARCHAR | 74.7% | CW-1 |  |
| employer_poc_last_name | VARCHAR | 74.7% |   Huo |  |
| employer_poc_first_name | VARCHAR | 74.7% |  Arun |  |
| employer_poc_middle_name | VARCHAR | 94.9% |   |  |
| employer_poc_job_title | VARCHAR | 74.7% | 	HR Manager |  |
| employer_poc_address1 | VARCHAR | 74.7% | 	16767 N Perimeter Dr. |  |
| employer_poc_address2 | VARCHAR | 89.9% |   |  |
| employer_poc_city | VARCHAR | 74.7% |  Ada |  |
| employer_poc_state | VARCHAR | 74.7% | AK |  |
| employer_poc_postal_code | VARCHAR | 74.7% | 00234 |  |
| employer_poc_country | VARCHAR | 74.7% | AFGHANISTAN |  |
| employer_poc_province | VARCHAR | 98.7% |   |  |
| employer_poc_phone | VARCHAR | 74.7% |  +1 (808) 691-8518 |  |
| employer_poc_phone_ext | VARCHAR | 99.2% |   |  |
| employer_poc_email | VARCHAR | 74.7% |  GodshallR@ugicorp.com |  |
| employer_legal_business_name | VARCHAR | 74.7% |   PwC Product Sales LLC   |  |
| trade_name_dba | VARCHAR | 93.6% |   |  |
| employer_address_1 | VARCHAR | 74.7% | 	1105 CLARK STATION ROAD |  |
| employer_address_2 | VARCHAR | 91.0% |   |  |
| employer_city | VARCHAR | 74.7% |  Armonk |  |
| employer_state | VARCHAR | 74.7% | ALABAMA |  |
| employer_postal_code | VARCHAR | 74.7% |  32246  |  |
| employer_country | VARCHAR | 74.7% | AFGHANISTAN |  |
| employer_province | VARCHAR | 97.5% |   |  |
| employer_phone | VARCHAR | 74.7% | 10005550000 |  |
| employer_extension | VARCHAR | 98.9% |   |  |
| employer_fein | VARCHAR | 74.7% | 01-0024610 |  |
| naics_code | VARCHAR | 74.7% | -311121 |  |
| type_of_representation | VARCHAR | 74.7% | Agent |  |
| agent_attorney_last_name | VARCHAR | 76.8% |  ALLEN |  |
| agent_attorney_first_name | VARCHAR | 76.8% |  A John |  |
| agent_attorney_middle_name | VARCHAR | 87.9% |   |  |
| agent_attorney_address_1 | VARCHAR | 76.8% |  1524 Delancey Street, Floor 4 |  |
| agent_attorney_address_2 | VARCHAR | 82.3% |  # 1029 |  |
| agent_attorney_city | VARCHAR | 76.8% |  Fort Lauderdale |  |
| agent_attorney_state | VARCHAR | 77.7% | ALABAMA |  |
| agent_attorney_postal_code | VARCHAR | 76.8% |  M5X1A9 |  |
| agent_attorney_country | VARCHAR | 76.8% | AFGHANISTAN |  |
| agent_attorney_province | VARCHAR | 97.5% | 1010 |  |
| agent_attorney_phone | VARCHAR | 76.8% | (213) 375-1226 |  |
| agent_attorney_phone_ext | VARCHAR | 98.9% |   |  |
| agent_attorney_email_address | VARCHAR | 76.8% |  DBerger@gands-us.com |  |
| lawfirm_name_business_name | VARCHAR | 76.8% |   Somireddy Law Group PLLC |  |
| lawfirm_business_fein | VARCHAR | 76.8% | 01-0000000 |  |
| covered_by_acwia | VARCHAR | 74.7% | N |  |
| acwia_inst_higher_education | VARCHAR | 74.7% | N |  |
| acwia_affiliated_non_profit | VARCHAR | 74.7% | N |  |
| acwia_research_org | VARCHAR | 74.7% | N |  |
| acwia_status_changed | VARCHAR | 74.7% | N |  |
| prof_sports_league | VARCHAR | 74.7% | N |  |
| cba | VARCHAR | 74.7% | N |  |
| wage_source_requested | VARCHAR | 74.7% | DBA |  |
| survey_name | VARCHAR | 98.5% |  Occupational Employment and Wage Statistics Survey |  |
| survey_publication_date | DATE | 98.5% | 2003-10-27 |  |
| job_title | VARCHAR | 74.7% |    SOFTWARE DEVELOPER |  |
| supervise_other_emp | VARCHAR | 74.7% | N |  |
| emp_soc_codes | VARCHAR | 97.2% |  13-1161.00 |  |
| emp_soc_titles | VARCHAR | 97.2% |  Landscape Laborer. |  |
| required_education_level | VARCHAR | 74.7% | Associate's |  |
| required_other_degree | VARCHAR | 99.5% | 
The employer will accept a Doctor of Dental Surgery (DDS) Degree, Doctor of ... |  |
| required_education_major | VARCHAR | 80.2% | 	Bachelor's degree, or its equivalent, in Computer Science, Computer Engineer... |  |
| second_education | VARCHAR | 74.7% | N |  |
| second_education_major | VARCHAR | 74.9% | #NAME? |  |
| required_training | VARCHAR | 74.7% | N |  |
| required_training_months | VARCHAR | 99.6% | 0 |  |
| required_training_name | VARCHAR | 74.7% |  |  |
| required_experience | VARCHAR | 74.7% | N |  |
| required_experience_months | VARCHAR | 82.8% | 0 |  |
| required_occupation | VARCHAR | 74.7% |  |  |
| special_skills_requirements | VARCHAR | 74.7% | N |  |
| spec_req_license_cert | VARCHAR | 74.7% |  |  |
| spec_req_foreign_lang | VARCHAR | 74.7% |  |  |
| spec_req_res_fellow | VARCHAR | 74.7% |  |  |
| spec_req_other | VARCHAR | 74.7% |  |  |
| alternative_requirements | VARCHAR | 74.7% | N |  |
| alt_education_level | VARCHAR | 95.8% | Associate's |  |
| alt_other_degree | VARCHAR | 99.9% | "will accept three - or a four year degree" or "will accept a combination of ... |  |
| alt_education_major | VARCHAR | 96.1% | 	Bachelorâ€™s degree or its equivalent in Computer Science or a closely relat... |  |
| alt_training | VARCHAR | 74.7% | N |  |
| alt_training_months | VARCHAR | 100.0% | 0 |  |
| alt_training_name | VARCHAR | 74.7% |  |  |
| alt_experience | VARCHAR | 74.7% | N |  |
| alt_experience_months | VARCHAR | 96.3% | 0 |  |
| alt_special_skills | VARCHAR | 74.7% | N |  |
| alt_license_cert | VARCHAR | 74.7% |  |  |
| alt_foreign_language | VARCHAR | 74.7% |  |  |
| alt_res_fellowship | VARCHAR | 74.7% |  |  |
| alt_other_req | VARCHAR | 96.4% | 

5 years of progressive, postbaccalaureate experience in a data scientist/en... |  |
| suggested_soc_code | VARCHAR | 74.7% | 11-1011.00 |  |
| suggested_soc_title | VARCHAR | 74.7% |  Except Legal, Medical, and Executive |  |
| supervisor_job_title | VARCHAR | 81.3% |   |  |
| travel_required | VARCHAR | 74.7% | N |  |
| travel_details | VARCHAR | 93.2% | 	
***RFI Response***

As an initial note, international travel may be require... |  |
| primary_worksite_address_1 | VARCHAR | 74.7% | 	255 N. EGRET BAY BLVD |  |
| primary_worksite_address_2 | VARCHAR | 91.1% |   |  |
| primary_worksite_city | VARCHAR | 74.7% | 	Berkeley |  |
| primary_worksite_state | VARCHAR | 74.7% | ALABAMA |  |
| primary_worksite_county | VARCHAR | 74.9% | ABINGTON |  |
| primary_worksite_postal_code | VARCHAR | 74.7% |   94040  |  |
| other_worksite_location | VARCHAR | 74.7% | N |  |
| pwd_soc_code | VARCHAR | 74.7% |  |  |
| pwd_soc_title | VARCHAR | 75.4% | Accountants and Auditors |  |
| o_net_code | VARCHAR | 75.4% | 11-1011.03 |  |
| o_net_title | VARCHAR | 75.4% | Accountants and Auditors |  |
| o_net_code_combo | VARCHAR | 74.9% |  |  |
| o_net_title_combo | VARCHAR | 99.5% | Accountants and Auditors |  |
| pwd_wage_rate | VARCHAR | 75.4% | 10.02 |  |
| pwd_unit_of_pay | VARCHAR | 75.4% | Annual |  |
| pwd_oes_wage_level | VARCHAR | 76.8% | Level I |  |
| pwd_wage_source | VARCHAR | 75.4% | CBA |  |
| pwd_survey_name | VARCHAR | 99.0% |   Willis Towers Watson General Industry Middle Management, Professional and S... |  |
| alt_pwd_wage_rate | VARCHAR | 95.9% | 100006 |  |
| alt_pwd_unit_of_pay | VARCHAR | 95.9% | Bi-Weekly |  |
| alt_pwd_oes_wage_level | VARCHAR | 96.4% | Level I |  |
| alt_pwd_wage_source | VARCHAR | 95.9% | CBA |  |
| alt_pwd_survey_name | VARCHAR | 99.6% |   Willis Towers Watson General Industry Middle Management, Professional and S... |  |
| bls_area | VARCHAR | 75.6% | Abilene, TX |  |
| h2b_highest_pwd | VARCHAR | 97.5% | 10.02 |  |
| wage_det_notes | VARCHAR | 89.9% | 
 |  |
| prevail_wage_determ_date | DATE | 75.4% | 2024-10-01 |  |
| pwd_wage_expiration_date | DATE | 75.4% | 2024-06-29 |  |

## pw_determinations_fy2026q4

Prevailing wage determinations (Form ETA-9141), FY2026 Q4 cumulative disclosure file, native case+release grain: one row per case released in FY2026 (initial determination or post-determination decision dated 2025-10-01..2026-09-30). All employer-entered fields verbatim; dates typed.

Rows: 991,774

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| source_row | BIGINT | 0.0% | 10 |  |
| case_number | VARCHAR | 79.2% | P-100-21279-626907 | joins pw_worksites_* to pw_determinations_* within the same edition; LCA case numbers join the dol-visas lca table (same program), never PW cases |
| case_status | VARCHAR | 79.2% | Center Director Review Affirmed Determination |  |
| received_date | DATE | 79.2% | 2021-10-06 |  |
| determination_date | DATE | 79.9% | 2025-02-26 |  |
| redetermination_date | DATE | 99.9% | 2025-11-03 |  |
| center_director_review_date | DATE | 100.0% | 2025-11-04 |  |
| withdrawal_date | DATE | 99.3% | 2025-10-01 |  |
| visa_class | VARCHAR | 79.2% | CW-1 |  |
| employer_poc_last_name | VARCHAR | 79.2% |   PIEPHO |  |
| employer_poc_first_name | VARCHAR | 79.2% |   Travis |  |
| employer_poc_middle_name | VARCHAR | 95.7% |   |  |
| employer_poc_job_title | VARCHAR | 79.2% | 	HR Manager |  |
| employer_poc_address1 | VARCHAR | 79.2% | 	205 WATER STREET |  |
| employer_poc_address2 | VARCHAR | 91.7% |   |  |
| employer_poc_city | VARCHAR | 79.2% | 	Novi |  |
| employer_poc_state | VARCHAR | 79.2% | AK |  |
| employer_poc_postal_code | VARCHAR | 79.2% | 0000 |  |
| employer_poc_country | VARCHAR | 79.2% | AFGHANISTAN |  |
| employer_poc_province | VARCHAR | 98.9% |   |  |
| employer_poc_phone | VARCHAR | 79.2% | (208) 946-3905 |  |
| employer_poc_phone_ext | VARCHAR | 99.3% |   |  |
| employer_poc_email | VARCHAR | 79.2% |  Abhishek.Byrapogula@genpact.com  |  |
| employer_legal_business_name | VARCHAR | 79.2% | 	El Charro Texano, LLC |  |
| trade_name_dba | VARCHAR | 95.2% |   |  |
| employer_address_1 | VARCHAR | 79.2% | 	274 LAKE WALES DR |  |
| employer_address_2 | VARCHAR | 92.4% |   |  |
| employer_city | VARCHAR | 79.2% |  Albuquerque |  |
| employer_state | VARCHAR | 79.2% | ALABAMA |  |
| employer_postal_code | VARCHAR | 79.2% |  |  |
| employer_country | VARCHAR | 79.2% | AFGHANISTAN |  |
| employer_province | VARCHAR | 98.5% | 0 |  |
| employer_phone | VARCHAR | 79.2% | (208) 946-3905 |  |
| employer_extension | VARCHAR | 99.2% |   |  |
| employer_fein | VARCHAR | 79.2% | 01-0026590 |  |
| naics_code | VARCHAR | 79.2% | -3133 |  |
| type_of_representation | VARCHAR | 79.2% | Agent |  |
| agent_attorney_last_name | VARCHAR | 80.9% |   SYED |  |
| agent_attorney_first_name | VARCHAR | 80.9% |   Midhat |  |
| agent_attorney_middle_name | VARCHAR | 89.7% |  E |  |
| agent_attorney_address_1 | VARCHAR | 80.9% |   5625 Cypress Creek Parkway, Suite # 200 |  |
| agent_attorney_address_2 | VARCHAR | 85.6% |  # 1029 |  |
| agent_attorney_city | VARCHAR | 80.9% |   Houston |  |
| agent_attorney_state | VARCHAR | 81.6% | ALABAMA |  |
| agent_attorney_postal_code | VARCHAR | 80.9% | 00669 |  |
| agent_attorney_country | VARCHAR | 80.9% | ARGENTINA |  |
| agent_attorney_province | VARCHAR | 98.1% | Alberta |  |
| agent_attorney_phone | VARCHAR | 80.9% |  (312) 800-2889  |  |
| agent_attorney_phone_ext | VARCHAR | 99.1% |   |  |
| agent_attorney_email_address | VARCHAR | 80.9% |  PWDJDP@BAL.com  |  |
| lawfirm_name_business_name | VARCHAR | 80.9% |    Law Offices of Midhat Syed |  |
| lawfirm_business_fein | VARCHAR | 80.9% | 01-0000000 |  |
| covered_by_acwia | VARCHAR | 79.2% | N |  |
| acwia_inst_higher_education | VARCHAR | 79.2% | N |  |
| acwia_affiliated_non_profit | VARCHAR | 79.2% | N |  |
| acwia_research_org | VARCHAR | 79.2% | N |  |
| acwia_status_changed | VARCHAR | 79.2% | N |  |
| prof_sports_league | VARCHAR | 79.2% | N |  |
| cba | VARCHAR | 79.2% | N |  |
| wage_source_requested | VARCHAR | 79.2% | DBA |  |
| survey_name | VARCHAR | 98.4% | #NAME? |  |
| survey_publication_date | DATE | 98.4% | 2023-05-01 |  |
| job_title | VARCHAR | 79.2% |     Engineer I – Project, Beller Specialist |  |
| supervise_other_emp | VARCHAR | 79.2% | N |  |
| emp_soc_codes | VARCHAR | 97.7% |  15-2051.01 |  |
| emp_soc_titles | VARCHAR | 97.7% |  Amusement and Recreation Attendants |  |
| required_education_level | VARCHAR | 79.2% | Associate's |  |
| required_other_degree | VARCHAR | 99.6% |  Doctor of Veterinary Medicine (DVM) degree |  |
| required_education_major | VARCHAR | 83.8% | 
 Medical laboratory science, medical technology, clinical laboratory science... |  |
| second_education | VARCHAR | 79.2% | N |  |
| second_education_major | VARCHAR | 79.4% | 12 |  |
| required_training | VARCHAR | 79.2% | N |  |
| required_training_months | VARCHAR | 99.7% | 0 |  |
| required_training_name | VARCHAR | 79.2% |  |  |
| required_experience | VARCHAR | 79.2% | N |  |
| required_experience_months | VARCHAR | 86.0% | 0 |  |
| required_occupation | VARCHAR | 79.2% |  |  |
| special_skills_requirements | VARCHAR | 79.2% | N |  |
| spec_req_license_cert | VARCHAR | 79.2% |  |  |
| spec_req_foreign_lang | VARCHAR | 79.2% |  |  |
| spec_req_res_fellow | VARCHAR | 79.2% |  |  |
| spec_req_other | VARCHAR | 79.2% |  |  |
| alternative_requirements | VARCHAR | 79.2% | N |  |
| alt_education_level | VARCHAR | 96.7% | Associate's |  |
| alt_other_degree | VARCHAR | 100.0% | **Employer will accept a foreign diploma or degree equivalent to the required... |  |
| alt_education_major | VARCHAR | 97.0% |  Business Administration, any STEM field, or a related field. |  |
| alt_training | VARCHAR | 79.2% | N |  |
| alt_training_months | VARCHAR | 100.0% | 0 |  |
| alt_training_name | VARCHAR | 79.2% |  |  |
| alt_experience | VARCHAR | 79.2% | N |  |
| alt_experience_months | VARCHAR | 96.9% | 0 |  |
| alt_special_skills | VARCHAR | 79.2% | N |  |
| alt_license_cert | VARCHAR | 79.2% |  |  |
| alt_foreign_language | VARCHAR | 79.2% |  |  |
| alt_res_fellowship | VARCHAR | 79.2% |  |  |
| alt_other_req | VARCHAR | 97.1% | 

Employer is willing to accept three or four years of bachelor’s degree.

Em... |  |
| suggested_soc_code | VARCHAR | 79.2% | 11-1011.00 |  |
| suggested_soc_title | VARCHAR | 79.2% |  Except Maids and Housekeeping Cleaners |  |
| supervisor_job_title | VARCHAR | 84.9% |   |  |
| travel_required | VARCHAR | 79.2% | N |  |
| travel_details | VARCHAR | 94.0% | 	
***RFI Response***

DP World Tech US LLC (“DP World”) has partnered with cu... |  |
| primary_worksite_address_1 | VARCHAR | 79.2% | 	106 JONATHAN CT |  |
| primary_worksite_address_2 | VARCHAR | 92.6% |   |  |
| primary_worksite_city | VARCHAR | 79.2% |  Anchorage |  |
| primary_worksite_state | VARCHAR | 79.2% | ALABAMA |  |
| primary_worksite_county | VARCHAR | 79.4% | ABBEVILLE COUNTY |  |
| primary_worksite_postal_code | VARCHAR | 79.2% |  |  |
| other_worksite_location | VARCHAR | 79.2% | N |  |
| pwd_soc_code | VARCHAR | 79.2% |  |  |
| pwd_soc_title | VARCHAR | 79.9% | Accountants and Auditors |  |
| o_net_code | VARCHAR | 79.9% | 11-1011.00 |  |
| o_net_title | VARCHAR | 79.9% | Accountants and Auditors |  |
| o_net_code_combo | VARCHAR | 79.3% |  |  |
| o_net_title_combo | VARCHAR | 99.3% | Accountants and Auditors |  |
| pwd_wage_rate | VARCHAR | 79.9% | 10.02 |  |
| pwd_unit_of_pay | VARCHAR | 79.9% | Annual |  |
| pwd_oes_wage_level | VARCHAR | 81.2% | Level I |  |
| pwd_wage_source | VARCHAR | 79.9% | CBA |  |
| pwd_survey_name | VARCHAR | 99.0% | 	 Radford McLagan Compensation Database - US Prevailing Wage Report (H-1B/PER... |  |
| alt_pwd_wage_rate | VARCHAR | 96.8% | 10.17 |  |
| alt_pwd_unit_of_pay | VARCHAR | 96.8% | Hour |  |
| alt_pwd_oes_wage_level | VARCHAR | 97.2% | Level I |  |
| alt_pwd_wage_source | VARCHAR | 96.8% | CBA |  |
| alt_pwd_survey_name | VARCHAR | 99.6% | 	 Radford McLagan Compensation Database - US Prevailing Wage Report (H-1B/PER... |  |
| bls_area | VARCHAR | 80.1% | Abilene, TX |  |
| h2b_highest_pwd | VARCHAR | 97.5% | 10.47 |  |
| wage_det_notes | VARCHAR | 91.1% | 
 |  |
| prevail_wage_determ_date | DATE | 79.9% | 2025-11-03 |  |
| pwd_wage_expiration_date | DATE | 79.9% | 2026-06-29 |  |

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
