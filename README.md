# Past Customs Open Data and Research (v2027.4.1)

Decision-grade, primary-sourced datasets for Americans moving, retiring, and working abroad, covering all 113 foreign countries and territories in the Expat Abroad Country Guides on [pastcustoms.com](https://pastcustoms.com/expat).

Canonical home: https://pastcustoms.com/research  
Author and creator: Vaughn Bullard, Past Customs: The Professional Expat.  
Version: v2027.4.1. Release date: December 24, 2026.  
License: CC BY 4.0 (see LICENSE).

## What is new in v2027.4.1

v2027.4.1 is a data quality patch to v2027.4. It keeps the same 70 CC BY 4.0 datasets across the same 113 countries, and applies two post-audit fixes:

- Dataset 34 (Safety and Stability for US Expats): aligned the Global Peace Index score and global rank for 9 countries to the verified Institute for Economics and Peace (IEP) Global Peace Index 2026 report. This corrects 3 corrupted ranks (Taiwan to 42, Greece to 53, South Africa to 123) and updates 6 legacy GPI 2024 rows (Mongolia, Laos, Sri Lanka, Cambodia, Nepal, and India). GPI ranks are now monotonic with GPI scores across all 92 GPI-covered rows, and the Safe and Cheaper Than US KPI is 61 / 111.
- Dataset 47 (Governance and Corruption Context): aligned the `ti_cpi_reference_score` column license label to CC BY-ND 4.0, matching the Transparency International CPI source license. The column remains an unmodified reference column and is not used in any derived score.
- Refreshed SHA-256 checksums in `catalog.json` for all files.

## What was new in v2027.4

v2027.4 adds 60 correlation studies (datasets 11 to 70) to the 10 base studies published in v2027.2, for 70 CC BY 4.0 datasets in total:

- Datasets 1 to 10: the base pillar studies (unchanged from v2027.2).
- Datasets 11 to 40: 30 internal cross-pillar correlation studies built from the Past Customs base tables.
- Datasets 41 to 70: 30 external pairings that join Past Customs base tables with world open data (for example World Bank, IMF, UN, OECD, V-Dem, and the World Happiness Report).
- Dataset 40 publishes the full 66 pair cross-pillar Pearson r and Spearman rho correlation matrix with sample sizes and two-sided p-values.

Coverage footnote: the World Bank publishes no household Price Level Index (PLI) for Monaco or Taiwan. Both are included in every dataset; their PLI-derived cost fields are explicit null or unranked, leaving 111 PLI-rated countries and 113 in total. Puerto Rico is not one of the 113.

## Datasets (70)

| # | Dataset | Category | Rows | Files | Study page |
|---|---|---|---|---|---|
| 1 | 2027 US Expat Cost and Visa Affordability Index | base | 113 | `data/2027-us-expat-affordability-index.csv`, `data/2027-us-expat-affordability-index.json` | https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index |
| 2 | 2027 US Tax Treaties and Totalization Agreements | base | 113 | `data/us-tax-treaties-2027.csv`, `data/us-tax-treaties-2027.json` | https://pastcustoms.com/research/us-tax-treaties-2027 |
| 3 | 2027 Visa Income Thresholds | base | 113 | `data/visa-income-thresholds-2027.csv`, `data/visa-income-thresholds-2027.json` | https://pastcustoms.com/research/visa-income-thresholds-2027 |
| 4 | 2027 Social Security Purchasing Power | base | 113 | `data/social-security-purchasing-power-2027.csv`, `data/social-security-purchasing-power-2027.json` | https://pastcustoms.com/research/social-security-purchasing-power-2027 |
| 5 | 2027 Citizenship and Residency Clock | base | 113 | `data/citizenship-residency-clock-2027.csv`, `data/citizenship-residency-clock-2027.json` | https://pastcustoms.com/research/citizenship-residency-clock-2027 |
| 6 | 2027 Expat Healthcare Benchmark | base | 113 | `data/expat-healthcare-benchmark-2027.csv`, `data/expat-healthcare-benchmark-2027.json` | https://pastcustoms.com/research/expat-healthcare-benchmark-2027 |
| 7 | 2027 US Banking and FATCA Friction Index | base | 113 | `data/us-banking-fatca-friction-2027.csv`, `data/us-banking-fatca-friction-2027.json` | https://pastcustoms.com/research/us-banking-fatca-friction-2027 |
| 8 | 2027 Relocation Paperwork and Apostille Friction Index | base | 113 | `data/relocation-paperwork-apostille-2027.csv`, `data/relocation-paperwork-apostille-2027.json` | https://pastcustoms.com/research/relocation-paperwork-apostille-2027 |
| 9 | 2027 Expat Family and International School Cost Index | base | 113 | `data/expat-family-school-costs-2027.csv`, `data/expat-family-school-costs-2027.json` | https://pastcustoms.com/research/expat-family-school-costs-2027 |
| 10 | 2027 US Pet Import and Quarantine Matrix | base | 113 | `data/pet-import-quarantine-2027.csv`, `data/pet-import-quarantine-2027.json` | https://pastcustoms.com/research/pet-import-quarantine-2027 |
| 11 | 2027 US Retiree Net Income Abroad: Social Security Purchasing Power After Local Tax, Treaty Relief, and Healthcare | correlation | 113 | `data/us-retiree-net-income-abroad-2027.csv`, `data/us-retiree-net-income-abroad-2027.json`, `research/us-retiree-net-income-abroad-2027.html` | https://pastcustoms.com/research/us-retiree-net-income-abroad-2027 |
| 12 | 2027 US Tax Treaty and Social Security Totalization Stack for Americans Abroad | correlation | 113 | `data/treaty-totalization-stack-2027.csv`, `data/treaty-totalization-stack-2027.json`, `research/treaty-totalization-stack-2027.html` | https://pastcustoms.com/research/treaty-totalization-stack-2027 |
| 13 | 2027 Retirement Visa Eligibility on US Social Security: Income Floors Versus the Average SSA Benefit | correlation | 113 | `data/retirement-visa-ssa-eligibility-2027.csv`, `data/retirement-visa-ssa-eligibility-2027.json`, `research/retirement-visa-ssa-eligibility-2027.html` | https://pastcustoms.com/research/retirement-visa-ssa-eligibility-2027 |
| 14 | 2027 Roth IRA and Territorial Tax Exposure Matrix for US Retirees and Savers Abroad | correlation | 113 | `data/roth-territorial-tax-exposure-2027.csv`, `data/roth-territorial-tax-exposure-2027.json`, `research/roth-territorial-tax-exposure-2027.html` | https://pastcustoms.com/research/roth-territorial-tax-exposure-2027 |
| 15 | 2027 Special Expat Tax Regimes Versus Cost of Living for Americans | correlation | 113 | `data/special-regime-affordability-2027.csv`, `data/special-regime-affordability-2027.json`, `research/special-regime-affordability-2027.html` | https://pastcustoms.com/research/special-regime-affordability-2027 |
| 16 | 2027 Lowest-Cost Legal Residency Routes for Americans: Income Floors, Living Costs, and Paperwork Friction | correlation | 113 | `data/lowest-cost-legal-residency-2027.csv`, `data/lowest-cost-legal-residency-2027.json`, `research/lowest-cost-legal-residency-2027.html` | https://pastcustoms.com/research/lowest-cost-legal-residency-2027 |
| 17 | 2027 Digital Nomad Visa Value Index for US Remote Workers | correlation | 113 | `data/digital-nomad-visa-value-2027.csv`, `data/digital-nomad-visa-value-2027.json`, `research/digital-nomad-visa-value-2027.html` | https://pastcustoms.com/research/digital-nomad-visa-value-2027 |
| 18 | 2027 Citizenship Clock Versus Cost of Living for US Citizens | correlation | 113 | `data/citizenship-clock-vs-cost-2027.csv`, `data/citizenship-clock-vs-cost-2027.json`, `research/citizenship-clock-vs-cost-2027.html` | https://pastcustoms.com/research/citizenship-clock-vs-cost-2027 |
| 19 | 2027 Settlement Friction Index: Paperwork, Apostille, Residency Cards, and US License Exchange | correlation | 113 | `data/settlement-friction-index-2027.csv`, `data/settlement-friction-index-2027.json`, `research/settlement-friction-index-2027.html` | https://pastcustoms.com/research/settlement-friction-index-2027 |
| 20 | 2027 Ancestry and Dual Citizenship Routes for US Citizens | correlation | 113 | `data/ancestry-dual-citizenship-routes-2027.csv`, `data/ancestry-dual-citizenship-routes-2027.json`, `research/ancestry-dual-citizenship-routes-2027.html` | https://pastcustoms.com/research/ancestry-dual-citizenship-routes-2027 |
| 21 | 2027 FATCA Banking Access for US Citizens Abroad | correlation | 113 | `data/fatca-banking-access-2027.csv`, `data/fatca-banking-access-2027.json`, `research/fatca-banking-access-2027.html` | https://pastcustoms.com/research/fatca-banking-access-2027 |
| 22 | 2027 US Investor and Brokerage Access Abroad: FATCA, Treaty Withholding, and Local Tax Systems | correlation | 113 | `data/us-investor-brokerage-access-2027.csv`, `data/us-investor-brokerage-access-2027.json`, `research/us-investor-brokerage-access-2027.html` | https://pastcustoms.com/research/us-investor-brokerage-access-2027 |
| 23 | 2027 Banking Onboarding Timeline for New US Residents Abroad | correlation | 113 | `data/banking-residency-onboarding-2027.csv`, `data/banking-residency-onboarding-2027.json`, `research/banking-residency-onboarding-2027.html` | https://pastcustoms.com/research/banking-residency-onboarding-2027 |
| 24 | 2027 Cross-Border Money Friction for Americans: Banking Access, Currency Stability, and Price Levels | correlation | 113 | `data/cross-border-money-friction-2027.csv`, `data/cross-border-money-friction-2027.json`, `research/cross-border-money-friction-2027.html` | https://pastcustoms.com/research/cross-border-money-friction-2027 |
| 25 | 2027 US Financial Compliance Load Abroad: FBAR, Form 8938, FATCA Self-Certification, and Treaty Position | correlation | 113 | `data/financial-compliance-load-2027.csv`, `data/financial-compliance-load-2027.json`, `research/financial-compliance-load-2027.html` | https://pastcustoms.com/research/financial-compliance-load-2027 |
| 26 | 2027 Healthcare Cost and Coverage for US Retirees Abroad | correlation | 113 | `data/retiree-healthcare-cost-coverage-2027.csv`, `data/retiree-healthcare-cost-coverage-2027.json`, `research/retiree-healthcare-cost-coverage-2027.html` | https://pastcustoms.com/research/retiree-healthcare-cost-coverage-2027 |
| 27 | 2027 Total Monthly Cost for a US Family of Four Relocating Abroad | correlation | 113 | `data/family-relocation-total-cost-2027.csv`, `data/family-relocation-total-cost-2027.json`, `research/family-relocation-total-cost-2027.html` | https://pastcustoms.com/research/family-relocation-total-cost-2027 |
| 28 | 2027 International Schooling Value for Money for US Families Abroad | correlation | 113 | `data/schooling-value-for-money-2027.csv`, `data/schooling-value-for-money-2027.json`, `research/schooling-value-for-money-2027.html` | https://pastcustoms.com/research/schooling-value-for-money-2027 |
| 29 | 2027 Family Visa and Dependent Costs for US Households Moving Abroad | correlation | 113 | `data/family-visa-dependent-cost-2027.csv`, `data/family-visa-dependent-cost-2027.json`, `research/family-visa-dependent-cost-2027.html` | https://pastcustoms.com/research/family-visa-dependent-cost-2027 |
| 30 | 2027 Pet Relocation Burden for Americans Moving Abroad | correlation | 113 | `data/pet-relocation-burden-2027.csv`, `data/pet-relocation-burden-2027.json`, `research/pet-relocation-burden-2027.html` | https://pastcustoms.com/research/pet-relocation-burden-2027 |
| 31 | 2027 Remote Worker Runway: Digital Nomad Floors, Living Costs, and Tax Position | correlation | 113 | `data/remote-worker-runway-2027.csv`, `data/remote-worker-runway-2027.json`, `research/remote-worker-runway-2027.html` | https://pastcustoms.com/research/remote-worker-runway-2027 |
| 32 | 2027 Broadband Speed and Cost of Living for US Remote Workers Abroad | correlation | 113 | `data/broadband-and-cost-remote-work-2027.csv`, `data/broadband-and-cost-remote-work-2027.json`, `research/broadband-and-cost-remote-work-2027.html` | https://pastcustoms.com/research/broadband-and-cost-remote-work-2027 |
| 33 | 2027 Quality of Life Versus Affordability for Americans Abroad | correlation | 113 | `data/quality-of-life-vs-affordability-2027.csv`, `data/quality-of-life-vs-affordability-2027.json`, `research/quality-of-life-vs-affordability-2027.html` | https://pastcustoms.com/research/quality-of-life-vs-affordability-2027 |
| 34 | 2027 Safety and Stability for US Expats: Peace Index, Homicide Rates, and State Department Advisories | correlation | 113 | `data/safety-and-stability-for-us-expats-2027.csv`, `data/safety-and-stability-for-us-expats-2027.json`, `research/safety-and-stability-for-us-expats-2027.html` | https://pastcustoms.com/research/safety-and-stability-for-us-expats-2027 |
| 35 | 2027 Language Integration for Americans: English Proficiency, Citizenship Language Exams, and Public School Language | correlation | 113 | `data/english-and-language-integration-2027.csv`, `data/english-and-language-integration-2027.json`, `research/english-and-language-integration-2027.html` | https://pastcustoms.com/research/english-and-language-integration-2027 |
| 36 | 2027 US Expat Decision Engine: Composite Score Across Cost, Visa, Tax, Healthcare, Banking, and Paperwork | correlation | 113 | `data/us-expat-decision-engine-2027.csv`, `data/us-expat-decision-engine-2027.json`, `research/us-expat-decision-engine-2027.html` | https://pastcustoms.com/research/us-expat-decision-engine-2027 |
| 37 | 2027 Macro Context for US Expats: Income Levels, Inflation, and Affordability | correlation | 113 | `data/macro-affordability-adjusted-income-2027.csv`, `data/macro-affordability-adjusted-income-2027.json`, `research/macro-affordability-adjusted-income-2027.html` | https://pastcustoms.com/research/macro-affordability-adjusted-income-2027 |
| 38 | 2027 Total Relocation Friction for Americans: Paperwork, Banking, Pets, and Healthcare Access | correlation | 113 | `data/relocation-friction-total-2027.csv`, `data/relocation-friction-total-2027.json`, `research/relocation-friction-total-2027.html` | https://pastcustoms.com/research/relocation-friction-total-2027 |
| 39 | 2027 Savings Opportunity for Americans Leaving New York, San Francisco, and Miami | correlation | 113 | `data/us-metro-savings-opportunity-2027.csv`, `data/us-metro-savings-opportunity-2027.json`, `research/us-metro-savings-opportunity-2027.html` | https://pastcustoms.com/research/us-metro-savings-opportunity-2027 |
| 40 | 2027 Cross-Pillar Correlation Matrix for US Expat Open Data | correlation | 113 | `data/country-correlation-matrix-2027.csv`, `data/country-correlation-matrix-2027.json`, `research/country-correlation-matrix-2027.html` | https://pastcustoms.com/research/country-correlation-matrix-2027 |
| 41 | 2027 Americans Abroad: International Migrant Presence, Retirement Demographics, and US Social Security Purchasing Power | correlation | 113 | `data/ssa-beneficiaries-feie-filers-abroad-2027.csv`, `data/ssa-beneficiaries-feie-filers-abroad-2027.json`, `research/ssa-beneficiaries-feie-filers-abroad-2027.html` | https://pastcustoms.com/research/ssa-beneficiaries-feie-filers-abroad-2027 |
| 42 | 2027 Health System Outcomes Versus Expat Healthcare Costs | correlation | 113 | `data/health-system-outcomes-vs-expat-costs-2027.csv`, `data/health-system-outcomes-vs-expat-costs-2027.json`, `research/health-system-outcomes-vs-expat-costs-2027.html` | https://pastcustoms.com/research/health-system-outcomes-vs-expat-costs-2027 |
| 43 | 2027 Currency and Inflation Risk for US Dollar Earners Abroad | correlation | 113 | `data/currency-and-inflation-risk-2027.csv`, `data/currency-and-inflation-risk-2027.json`, `research/currency-and-inflation-risk-2027.html` | https://pastcustoms.com/research/currency-and-inflation-risk-2027 |
| 44 | 2027 Broadband and Remote Work Readiness for Americans Abroad | correlation | 113 | `data/broadband-remote-work-readiness-2027.csv`, `data/broadband-remote-work-readiness-2027.json`, `research/broadband-remote-work-readiness-2027.html` | https://pastcustoms.com/research/broadband-remote-work-readiness-2027 |
| 45 | 2027 Air Quality and Climate Comfort for Americans Abroad | correlation | 113 | `data/air-quality-and-climate-comfort-2027.csv`, `data/air-quality-and-climate-comfort-2027.json`, `research/air-quality-and-climate-comfort-2027.html` | https://pastcustoms.com/research/air-quality-and-climate-comfort-2027 |
| 46 | 2027 Safety for Americans Abroad: UNODC Homicide, Global Peace Index, and State Department Advisories | correlation | 113 | `data/safety-crime-and-advisory-2027.csv`, `data/safety-crime-and-advisory-2027.json`, `research/safety-crime-and-advisory-2027.html` | https://pastcustoms.com/research/safety-crime-and-advisory-2027 |
| 47 | 2027 Governance and Corruption Context for Americans Relocating Abroad | correlation | 113 | `data/governance-and-corruption-2027.csv`, `data/governance-and-corruption-2027.json`, `research/governance-and-corruption-2027.html` | https://pastcustoms.com/research/governance-and-corruption-2027 |
| 48 | 2027 Air Connectivity Between US Gateways and Expat Destinations | correlation | 113 | `data/air-connectivity-to-the-us-2027.csv`, `data/air-connectivity-to-the-us-2027.json`, `research/air-connectivity-to-the-us-2027.html` | https://pastcustoms.com/research/air-connectivity-to-the-us-2027 |
| 49 | 2027 Education Outcomes and School Costs for US Families Abroad | correlation | 113 | `data/education-outcomes-and-school-costs-2027.csv`, `data/education-outcomes-and-school-costs-2027.json`, `research/education-outcomes-and-school-costs-2027.html` | https://pastcustoms.com/research/education-outcomes-and-school-costs-2027 |
| 50 | 2027 Electricity Access, Reliability, and Cost Context for Americans Abroad | correlation | 113 | `data/electricity-reliability-and-cost-2027.csv`, `data/electricity-reliability-and-cost-2027.json`, `research/electricity-reliability-and-cost-2027.html` | https://pastcustoms.com/research/electricity-reliability-and-cost-2027 |
| 51 | 2027 Cost and Affordability of a Healthy Diet for Americans Abroad | correlation | 113 | `data/healthy-diet-affordability-2027.csv`, `data/healthy-diet-affordability-2027.json`, `research/healthy-diet-affordability-2027.html` | https://pastcustoms.com/research/healthy-diet-affordability-2027 |
| 52 | 2027 Housing Cost Pressure, Price Levels, and Cumulative Inflation for Americans Abroad | correlation | 113 | `data/housing-prices-and-rents-2027.csv`, `data/housing-prices-and-rents-2027.json`, `research/housing-prices-and-rents-2027.html` | https://pastcustoms.com/research/housing-prices-and-rents-2027 |
| 53 | 2027 Safely Managed Drinking Water for Americans Abroad | correlation | 113 | `data/safe-tap-water-2027.csv`, `data/safe-tap-water-2027.json`, `research/safe-tap-water-2027.html` | https://pastcustoms.com/research/safe-tap-water-2027 |
| 54 | 2027 Car-Free Living and Public Transit Access for Americans Abroad | correlation | 113 | `data/car-free-transit-access-2027.csv`, `data/car-free-transit-access-2027.json`, `research/car-free-transit-access-2027.html` | https://pastcustoms.com/research/car-free-transit-access-2027 |
| 55 | 2027 Natural Disaster Risk History for Americans Abroad | correlation | 113 | `data/disaster-risk-history-2027.csv`, `data/disaster-risk-history-2027.json`, `research/disaster-risk-history-2027.html` | https://pastcustoms.com/research/disaster-risk-history-2027 |
| 56 | 2027 to 2045 Coastal Elevation Exposure and Observed Heat Trend for US Expats | correlation | 113 | `data/coastal-and-heat-outlook-2027-2045.csv`, `data/coastal-and-heat-outlook-2027-2045.json`, `research/coastal-and-heat-outlook-2027-2045.html` | https://pastcustoms.com/research/coastal-and-heat-outlook-2027-2045 |
| 57 | 2027 Protected Lands and Nature Access for Americans Abroad | correlation | 113 | `data/protected-lands-and-nature-access-2027.csv`, `data/protected-lands-and-nature-access-2027.json`, `research/protected-lands-and-nature-access-2027.html` | https://pastcustoms.com/research/protected-lands-and-nature-access-2027 |
| 58 | 2027 Happiness and Well-Being Versus Cost for Americans Abroad | correlation | 113 | `data/happiness-and-wellbeing-2027.csv`, `data/happiness-and-wellbeing-2027.json`, `research/happiness-and-wellbeing-2027.html` | https://pastcustoms.com/research/happiness-and-wellbeing-2027 |
| 59 | 2027 International Migrant Stock and Expat Communities Abroad | correlation | 113 | `data/us-migrant-stock-abroad-2027.csv`, `data/us-migrant-stock-abroad-2027.json`, `research/us-migrant-stock-abroad-2027.html` | https://pastcustoms.com/research/us-migrant-stock-abroad-2027 |
| 60 | 2027 Language Distance From English and English Proficiency for Americans | correlation | 113 | `data/language-distance-and-english-2027.csv`, `data/language-distance-and-english-2027.json`, `research/language-distance-and-english-2027.html` | https://pastcustoms.com/research/language-distance-and-english-2027 |
| 61 | 2027 Gender Equality and Legal Inclusion for Americans Abroad | correlation | 113 | `data/gender-equality-and-inclusion-2027.csv`, `data/gender-equality-and-inclusion-2027.json`, `research/gender-equality-and-inclusion-2027.html` | https://pastcustoms.com/research/gender-equality-and-inclusion-2027 |
| 62 | 2027 Business Climate and Entrepreneurship for US Founders Abroad | correlation | 113 | `data/business-climate-and-entrepreneurship-2027.csv`, `data/business-climate-and-entrepreneurship-2027.json`, `research/business-climate-and-entrepreneurship-2027.html` | https://pastcustoms.com/research/business-climate-and-entrepreneurship-2027 |
| 63 | 2027 Innovation Ecosystems and Remote Career Hubs for Americans | correlation | 113 | `data/innovation-and-remote-careers-2027.csv`, `data/innovation-and-remote-careers-2027.json`, `research/innovation-and-remote-careers-2027.html` | https://pastcustoms.com/research/innovation-and-remote-careers-2027 |
| 64 | 2027 Cashless Payments and Financial Access for Americans Abroad | correlation | 113 | `data/cashless-payments-access-2027.csv`, `data/cashless-payments-access-2027.json`, `research/cashless-payments-access-2027.html` | https://pastcustoms.com/research/cashless-payments-access-2027 |
| 65 | 2027 Fiscal and Macro Stability for Americans Abroad | correlation | 113 | `data/fiscal-and-macro-stability-2027.csv`, `data/fiscal-and-macro-stability-2027.json`, `research/fiscal-and-macro-stability-2027.html` | https://pastcustoms.com/research/fiscal-and-macro-stability-2027 |
| 66 | 2027 Investment Income Tax Context and Brokerage Access for US Investors Abroad | correlation | 113 | `data/investment-income-tax-abroad-2027.csv`, `data/investment-income-tax-abroad-2027.json`, `research/investment-income-tax-abroad-2027.html` | https://pastcustoms.com/research/investment-income-tax-abroad-2027 |
| 67 | 2027 US Consular Filing Rules, Apostille Legalization, and State Department Advisories | correlation | 113 | `data/us-consular-footprint-2027.csv`, `data/us-consular-footprint-2027.json`, `research/us-consular-footprint-2027.html` | https://pastcustoms.com/research/us-consular-footprint-2027 |
| 68 | 2027 Second Passport Travel Uplift for US Citizens | correlation | 113 | `data/passport-and-visa-uplift-2027.csv`, `data/passport-and-visa-uplift-2027.json`, `research/passport-and-visa-uplift-2027.html` | https://pastcustoms.com/research/passport-and-visa-uplift-2027 |
| 69 | 2027 Civic and Digital Freedom Context for Americans Abroad | correlation | 113 | `data/civic-and-internet-freedom-2027.csv`, `data/civic-and-internet-freedom-2027.json`, `research/civic-and-internet-freedom-2027.html` | https://pastcustoms.com/research/civic-and-internet-freedom-2027 |
| 70 | 2027 Daylight Hours and US Market-Hours Overlap for American Remote Workers | correlation | 113 | `data/daylight-and-us-market-hours-overlap-2027.csv`, `data/daylight-and-us-market-hours-overlap-2027.json`, `research/daylight-and-us-market-hours-overlap-2027.html` | https://pastcustoms.com/research/daylight-and-us-market-hours-overlap-2027 |

## Layout

```
CITATION.cff                 Citation metadata (version v2027.4.1)
LICENSE                      CC BY 4.0
README.md                    This file
METHODOLOGY.md               Methods, null policy, and per-study methodology notes
catalog.json                 Manifest of all 70 datasets with files, rows, sources, and SHA-256 hashes
countries.json               Registry of the 113 countries (slug, name, ISO2, region, hub URL)
schema/country-data.schema.json
data/*.csv, data/*.json      70 datasets (113 rows each) plus all-countries-2027.json and research-hub-stats.json
data/countries/*.json        Combined per-country records (113 files)
research/*.html              Study pages for the 10 base and 60 correlation studies, the research hub, and the changelog
methodology/                 External source manifest (source URLs, fetch status, and source licenses)
```

## How to cite

Bullard, V. (2026). Past Customs Open Data and Research (v2027.4.1) [Data set]. Past Customs: The Professional Expat. https://pastcustoms.com/research

- Version DOI (v2027.4.1, December 24, 2026): [10.5281/zenodo.25616950](https://doi.org/10.5281/zenodo.25616950) ([Zenodo record](https://zenodo.org/records/25616950))
- Concept DOI (all versions, resolves to the latest version): [10.5281/zenodo.25455775](https://doi.org/10.5281/zenodo.25455775)
- Previous version DOI (v2027.4, December 24, 2026): [10.5281/zenodo.25615955](https://doi.org/10.5281/zenodo.25615955)
- Previous version DOI (v2027.2, December 23, 2026): [10.5281/zenodo.25547388](https://doi.org/10.5281/zenodo.25547388)
- Zenodo community: https://zenodo.org/communities/pastcustoms
- GitHub: https://github.com/pastcustoms/pastcustoms-open-data
- Hugging Face: https://huggingface.co/datasets/pastcustoms/past-customs-2027-expat-open-data

