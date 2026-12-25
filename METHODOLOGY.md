# Methodology: Past Customs Open Data v2027.4.1

Patch v2027.4.1 (December 24, 2026) keeps the v2027.4 methods unchanged. It aligns the Dataset 34 Global Peace Index scores and global ranks for 9 countries to the verified IEP Global Peace Index 2026 report, and aligns the Dataset 47 ti_cpi_reference_score column license label to CC BY-ND 4.0. No formula, weight, or scoring rule changed.

## Shared rules

- Join key: every dataset is keyed on the country slug from the 113 country registry, with ISO2, ISO3, and ISO3 unit codes (GBR-ENG, GBR-SCT, GBR-WLS, GBR-NIR for the four UK nations).
- Null policy: null means not published or not applicable. Values are never imputed and never coerced to zero, and nulls are excluded from ranks and percentiles.
- Receipts: each country row carries primary source receipts (source URL and verified date) inherited from the base tables.
- Scores: composite scores use fixed, published weights listed in each dataset methodology note. Ranks are deterministic.
- Correlations: dataset 40 reports Pearson r, Spearman rho, n_pairs, and two-sided p-values for all 66 unique pairs of 12 core indicators, using pairwise deletion. Pairs with fewer than 30 paired observations are flagged low confidence.
- Interpretation: a correlation describes an association across countries. It does not establish causation.
- Each correlation JSON file carries a _meta block with title, description, sources, license, version, and dates. Each correlation study page in research/ repeats the methodology, sources, and the full 113 country table.

## Per-study methodology notes (datasets 11 to 70)

### 11. 2027 US Retiree Net Income Abroad: Social Security Purchasing Power After Local Tax, Treaty Relief, and Healthcare

Slug: us-retiree-net-income-abroad-2027. Study page: https://pastcustoms.com/research/us-retiree-net-income-abroad-2027

Description: Deterministic 113-country comparison of 2027 US Social Security purchasing power after assumed local tax treatment, bilateral treaty relief, and age-60 or statutory healthcare costs.

Method: Assumes 0% local Social Security tax where SSA.local_tax_exempt is Yes, 10% benchmark assumption where a US tax treaty is active, and 15% otherwise (illustrative benchmark, not personalized tax advice). Uses statutory buy-in where public access is Universal on Residency or Contributory / Buy-In with a published buy-in; otherwise uses private age-60 midpoint. Subtracting retiree_health_monthly_usd from solo_monthly_cost_usd is deliberately conservative because base living cost already embeds basic healthcare.

Sources:
- 2027 US Social Security Purchasing Power Index (CC BY 4.0): https://pastcustoms.com/research/social-security-purchasing-power-2027
- 2027 US Tax Treaty, Totalization & Special Expat Tax Regimes Matrix (CC BY 4.0): https://pastcustoms.com/research/us-tax-treaties-2027
- 2027 Expat Healthcare Benchmark (CC BY 4.0): https://pastcustoms.com/research/expat-healthcare-benchmark-2027
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index

### 12. 2027 US Tax Treaty and Social Security Totalization Stack for Americans Abroad

Slug: treaty-totalization-stack-2027. Study page: https://pastcustoms.com/research/treaty-totalization-stack-2027

Description: Full 113-country bilateral coordination stack combining US income tax treaties, SSA Totalization agreements, treaty ages, Roth IRA protection class, and local Social Security tax exemption.

Method: stack_score = 40*treaty + 30*totalization + 15*local_tax_exempt + 15*roth_protected. UK bilateral treaties apply to all four UK nation rows (GBR-ENG, GBR-SCT, GBR-WLS, GBR-NIR).

Sources:
- 2027 US Tax Treaty, Totalization & Special Expat Tax Regimes Matrix (CC BY 4.0): https://pastcustoms.com/research/us-tax-treaties-2027
- 2027 US Social Security Purchasing Power Index (CC BY 4.0): https://pastcustoms.com/research/social-security-purchasing-power-2027
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027

### 13. 2027 Retirement Visa Eligibility on US Social Security: Income Floors Versus the Average SSA Benefit

Slug: retirement-visa-ssa-eligibility-2027. Study page: https://pastcustoms.com/research/retirement-visa-ssa-eligibility-2027

Description: Compares published 2027 retirement and passive-income visa floors across 113 countries against the 2027 average US Social Security single ($2,170/mo) and couple ($3,355/mo) benefits, alongside years to permanent residency.

Method: ssa_to_passive_floor_ratio = ssa_single_2027_usd / passive_monthly_usd. Countries without a published numeric monthly passive floor keep null ratios and are categorized via eligibility_basis.

Sources:
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027
- 2027 US Social Security Purchasing Power Index (CC BY 4.0): https://pastcustoms.com/research/social-security-purchasing-power-2027
- 2027 Citizenship & Permanent Residency Clock Index (CC BY 4.0): https://pastcustoms.com/research/citizenship-residency-clock-2027

### 14. 2027 Roth IRA and Territorial Tax Exposure Matrix for US Retirees and Savers Abroad

Slug: roth-territorial-tax-exposure-2027. Study page: https://pastcustoms.com/research/roth-territorial-tax-exposure-2027

Description: Classifies local tax exposure on US Roth IRA distributions and foreign-source retirement income across 113 countries using tax system type, bilateral treaty status, Social Security exemptions, and top personal income tax rates.

Method: Exposure tiers use fixed deterministic rules: Low (territorial/remittance systems, or local SS exemption paired with Roth protection), Moderate (active treaty, local SS exemption, or special expat regime), High (worldwide taxation without treaty or local exemption). Missing top_pit values remain null and do not alter tier.

Sources:
- 2027 US Tax Treaty, Totalization & Special Expat Tax Regimes Matrix (CC BY 4.0): https://pastcustoms.com/research/us-tax-treaties-2027
- 2027 US Social Security Purchasing Power Index (CC BY 4.0): https://pastcustoms.com/research/social-security-purchasing-power-2027
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research

### 15. 2027 Special Expat Tax Regimes Versus Cost of Living for Americans

Slug: special-regime-affordability-2027. Study page: https://pastcustoms.com/research/special-regime-affordability-2027

Description: Pairs 2027 special expat tax regimes and territorial systems with World Bank Price Level Index affordability and lowest long-stay visa income floors across 113 countries.

Method: regime_value_index = (100 - price_level_index_us_100) + 20*regime_available + 10*us_income_tax_treaty. Monaco and Taiwan have null World Bank PLI and emit explicit null for regime_value_index and rank.

Sources:
- 2027 US Tax Treaty, Totalization & Special Expat Tax Regimes Matrix (CC BY 4.0): https://pastcustoms.com/research/us-tax-treaties-2027
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027

### 16. 2027 Lowest-Cost Legal Residency Routes for Americans: Income Floors, Living Costs, and Paperwork Friction

Slug: lowest-cost-legal-residency-2027. Study page: https://pastcustoms.com/research/lowest-cost-legal-residency-2027

Description: Ranks legal long-stay residency access for Americans across 113 countries by combining lowest monthly visa income floors, first-year solo living costs, and relocation paperwork friction.

Method: residency_access_score weights inverse lowest_monthly_income_usd (50%), inverse solo_modest_usd (35%), and inverse paperwork_friction_score (15%). Countries lacking a published monthly floor are renormalized over cost and paperwork with floor_status recorded; Monaco and Taiwan emit null for cost-dependent fields.

Sources:
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- 2027 Relocation Paperwork & Apostille Friction Index (CC BY 4.0): https://pastcustoms.com/research/relocation-paperwork-apostille-2027

### 17. 2027 Digital Nomad Visa Value Index for US Remote Workers

Slug: digital-nomad-visa-value-2027. Study page: https://pastcustoms.com/research/digital-nomad-visa-value-2027

Description: Evaluates digital nomad visas across 113 countries by comparing required monthly income floors to solo living costs, visa duration, and fixed broadband speed.

Method: dnv_value_score weights active DNV availability (40%), inverse dnv_floor_to_cost_ratio (30%), duration months (15%), and broadband_mbps (15%), renormalized over available components. Enacted (Not Active) programs are scored as unavailable with status preserved.

Sources:
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- Past Customs Work & Remote Visa Reference (CC BY 4.0): https://pastcustoms.com/research

### 18. 2027 Citizenship Clock Versus Cost of Living for US Citizens

Slug: citizenship-clock-vs-cost-2027. Study page: https://pastcustoms.com/research/citizenship-clock-vs-cost-2027

Description: Compares statutory years to naturalization, dual citizenship rules, and annual couple living costs across 113 countries to identify fast, affordable second-citizenship paths for Americans.

Method: citizenship_value_score weights inverse years_to_citizenship (45%), cost advantage vs US baseline (35%), and dual citizenship allowance (20%). Monaco and Taiwan emit explicit null for cost-derived fields.

Sources:
- 2027 Citizenship & Permanent Residency Clock Index (CC BY 4.0): https://pastcustoms.com/research/citizenship-residency-clock-2027
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027

### 19. 2027 Settlement Friction Index: Paperwork, Apostille, Residency Cards, and US License Exchange

Slug: settlement-friction-index-2027. Study page: https://pastcustoms.com/research/settlement-friction-index-2027

Description: Scores practical relocation settlement friction across 113 countries using Hague Apostille membership, FBI background check mandates, sworn translations, residency card wait times, and US driver's license reciprocity.

Method: settlement_friction_score (0 to 100, higher = more friction) = 0.50*normalized_paperwork_score + 0.20*non_hague_penalty + 0.15*fbi_penalty + 0.15*license_exchange_penalty. Rank 1 is lowest friction.

Sources:
- 2027 Relocation Paperwork & Apostille Friction Index (CC BY 4.0): https://pastcustoms.com/research/relocation-paperwork-apostille-2027
- 2027 Citizenship & Permanent Residency Clock Index (CC BY 4.0): https://pastcustoms.com/research/citizenship-residency-clock-2027
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027

### 20. 2027 Ancestry and Dual Citizenship Routes for US Citizens

Slug: ancestry-dual-citizenship-routes-2027. Study page: https://pastcustoms.com/research/ancestry-dual-citizenship-routes-2027

Description: Maps citizenship-by-descent eligibility, dual citizenship preservation, and apostille/translation document burden across 113 countries for Americans exploring ancestral nationality.

Method: ancestry_route_score = 50% descent openness + 30% dual citizenship allowance + 20% inverse document burden (FBI check + sworn translation + non-Hague Apostille penalty, 0 to 3).

Sources:
- 2027 Citizenship & Permanent Residency Clock Index (CC BY 4.0): https://pastcustoms.com/research/citizenship-residency-clock-2027
- 2027 Relocation Paperwork & Apostille Friction Index (CC BY 4.0): https://pastcustoms.com/research/relocation-paperwork-apostille-2027
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research

### 21. 2027 FATCA Banking Access for US Citizens Abroad

Slug: fatca-banking-access-2027. Study page: https://pastcustoms.com/research/fatca-banking-access-2027

Description: Scores practical retail banking access for US citizens across 113 countries using FATCA IGA model, account-opening friction, non-resident eligibility, EU basic account rights, and typical days to open.

Method: access_score = clamp(0, 100, (100 - 25*(friction_score - 1)) + 10*non_resident_possible + 5*eu_basic_right - 10*local_tax_id_required).

Sources:
- 2027 US Banking & FATCA Friction Index (CC BY 4.0): https://pastcustoms.com/research/us-banking-fatca-friction-2027
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- 2027 US Tax Treaty, Totalization & Special Expat Tax Regimes Matrix (CC BY 4.0): https://pastcustoms.com/research/us-tax-treaties-2027

### 22. 2027 US Investor and Brokerage Access Abroad: FATCA, Treaty Withholding, and Local Tax Systems

Slug: us-investor-brokerage-access-2027. Study page: https://pastcustoms.com/research/us-investor-brokerage-access-2027

Description: Compares brokerage account friction for US investors across 113 countries alongside FATCA IGA model, US tax treaty presence, local tax system, and top personal income tax rates.

Method: investor_access_score = 50% inverse brokerage friction + 30% US tax treaty presence + 20% FATCA IGA coordination (Model 1=100, Model 2=65, No IGA=25). Statutory withholding rates are not in base tables; treaty presence is used explicitly.

Sources:
- 2027 US Banking & FATCA Friction Index (CC BY 4.0): https://pastcustoms.com/research/us-banking-fatca-friction-2027
- 2027 US Tax Treaty, Totalization & Special Expat Tax Regimes Matrix (CC BY 4.0): https://pastcustoms.com/research/us-tax-treaties-2027
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research

### 23. 2027 Banking Onboarding Timeline for New US Residents Abroad

Slug: banking-residency-onboarding-2027. Study page: https://pastcustoms.com/research/banking-residency-onboarding-2027

Description: Estimates end-to-end banking onboarding time for newly arriving US residents across 113 countries by combining bank account opening times, residency card dependencies, biometrics waits, and local tax ID requirements.

Method: onboarding_days_estimate = days_to_open_mid + (card_wait_weeks * 7) where residency_card_required is Yes (Resident Only), else days_to_open_mid. Countries requiring a residency card without a numeric biometrics wait emit null.

Sources:
- 2027 US Banking & FATCA Friction Index (CC BY 4.0): https://pastcustoms.com/research/us-banking-fatca-friction-2027
- 2027 Relocation Paperwork & Apostille Friction Index (CC BY 4.0): https://pastcustoms.com/research/relocation-paperwork-apostille-2027
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027

### 24. 2027 Cross-Border Money Friction for Americans: Banking Access, Currency Stability, and Price Levels

Slug: cross-border-money-friction-2027. Study page: https://pastcustoms.com/research/cross-border-money-friction-2027

Description: Combines US citizen banking friction with local consumer price inflation, FX benchmarks, and World Bank price levels across 113 countries.

Method: inflation_pct uses calculator-data.json inflation falling back to QoL inflation. currency_stability_score is winsorized inverse normalized inflation. money_friction_score = 0.60*normalized_banking_friction + 0.40*(100 - currency_stability_score). Higher score = more friction; Rank 1 = lowest friction.

Sources:
- 2027 US Banking & FATCA Friction Index (CC BY 4.0): https://pastcustoms.com/research/us-banking-fatca-friction-2027
- Past Customs Cost of Living Calculator Data (CC BY 4.0): https://pastcustoms.com/assets/calculator-data.json
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research

### 25. 2027 US Financial Compliance Load Abroad: FBAR, Form 8938, FATCA Self-Certification, and Treaty Position

Slug: financial-compliance-load-2027. Study page: https://pastcustoms.com/research/financial-compliance-load-2027

Description: Measures the local financial compliance burden Americans carry on top of universal US FBAR and Form 8938 obligations across 113 countries.

Method: compliance_items = fbar_8938 (1) + w9_self_cert + local_tax_id_required + (1 - treaty) + (1 - totalization). compliance_load_score blends normalized compliance_items (50%) and banking friction_score (50%). Tiers use fixed cut points: Low (<35), Moderate (35 to <65), High (>=65). US filing duties apply worldwide regardless of country.

Sources:
- 2027 US Banking & FATCA Friction Index (CC BY 4.0): https://pastcustoms.com/research/us-banking-fatca-friction-2027
- 2027 US Tax Treaty, Totalization & Special Expat Tax Regimes Matrix (CC BY 4.0): https://pastcustoms.com/research/us-tax-treaties-2027
- 2027 US Social Security Purchasing Power Index (CC BY 4.0): https://pastcustoms.com/research/social-security-purchasing-power-2027

### 26. 2027 Healthcare Cost and Coverage for US Retirees Abroad

Slug: retiree-healthcare-cost-coverage-2027. Study page: https://pastcustoms.com/research/retiree-healthcare-cost-coverage-2027

Description: Benchmarks age-60 private premiums, statutory public buy-ins, residency wait periods, and healthcare share of the average 2027 US Social Security benefit across 113 countries.

Method: Uses statutory_buy_in_usd_monthly when public_access_tier is Universal on Residency or Contributory / Buy-In with a published buy-in; otherwise private_age_60_usd_mid. health_share_of_single_ssa_pct = retiree_health_monthly_usd / 2170 * 100. Medicare is not covered abroad in all 113 countries.

Sources:
- 2027 Expat Healthcare Benchmark (CC BY 4.0): https://pastcustoms.com/research/expat-healthcare-benchmark-2027
- 2027 US Social Security Purchasing Power Index (CC BY 4.0): https://pastcustoms.com/research/social-security-purchasing-power-2027
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index

### 27. 2027 Total Monthly Cost for a US Family of Four Relocating Abroad

Slug: family-relocation-total-cost-2027. Study page: https://pastcustoms.com/research/family-relocation-total-cost-2027

Description: Compares total monthly living costs for a US family of four across 113 countries with and without international school tuition for two children, alongside estimated family private healthcare and US baseline ratios.

Method: family_vs_us_baseline_pct = family_4_monthly_cost_no_school_usd / 6140 * 100. family_health_monthly_usd uses declared benchmark loading of 2.8x private_age_40_usd_mid (two adults + two children at 0.4x each). Monaco and Taiwan emit explicit null on cost-dependent columns.

Sources:
- 2027 Expat Family & International School Costs Index (CC BY 4.0): https://pastcustoms.com/research/expat-family-school-costs-2027
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- 2027 Expat Healthcare Benchmark (CC BY 4.0): https://pastcustoms.com/research/expat-healthcare-benchmark-2027
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027

### 28. 2027 International Schooling Value for Money for US Families Abroad

Slug: schooling-value-for-money-2027. Study page: https://pastcustoms.com/research/schooling-value-for-money-2027

Description: Pairs median annual international school tuition with national OECD PISA math, reading, and science outcomes, public school access, and monthly childcare costs across 113 countries.

Method: pisa_mean is the mean of available PISA Math, Reading, and Science scores. schooling_value = pisa_mean / (tuition_median_usd / 1000). Countries not participating in OECD PISA emit explicit null for pisa_mean and schooling_value while retaining tuition data.

Sources:
- 2027 Expat Family & International School Costs Index (CC BY 4.0): https://pastcustoms.com/research/expat-family-school-costs-2027
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index

### 29. 2027 Family Visa and Dependent Costs for US Households Moving Abroad

Slug: family-visa-dependent-cost-2027. Study page: https://pastcustoms.com/research/family-visa-dependent-cost-2027

Description: Tracks dependent income add-ons for spouses and children across 113 countries alongside base monthly visa floors and years to permanent residency.

Method: Where dependent percentage add-ons are explicitly stated, estimated_family_floor_usd = lowest_monthly_income_usd * (1 + spouse_pct + 2*child_pct). Where add-on rules are non-percentage or case-by-case, estimated_family_floor_usd stays explicit null and the full rule note is retained.

Sources:
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027
- 2027 Expat Family & International School Costs Index (CC BY 4.0): https://pastcustoms.com/research/expat-family-school-costs-2027
- 2027 Citizenship & Permanent Residency Clock Index (CC BY 4.0): https://pastcustoms.com/research/citizenship-residency-clock-2027

### 30. 2027 Pet Relocation Burden for Americans Moving Abroad

Slug: pet-relocation-burden-2027. Study page: https://pastcustoms.com/research/pet-relocation-burden-2027

Description: Scores the administrative and lead-time burden of moving a dog or cat from the US across all 113 countries, combining USDA APHIS friction, rabies titer tests, quarantine rules, and breed restrictions.

Method: pet_burden_score (0 to 100, higher = harder) = 70% normalized pet_friction_score (fixed 1 to 5) + 30% normalized prep_lead_days (rabies vaccine wait days + 90 days when RNATT titer is required). All 113 countries including Monaco and Taiwan are fully scored.

Sources:
- 2027 Pet Import & Quarantine Rules Index (CC BY 4.0): https://pastcustoms.com/research/pet-import-quarantine-2027
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- 2027 Relocation Paperwork & Apostille Friction Index (CC BY 4.0): https://pastcustoms.com/research/relocation-paperwork-apostille-2027

### 31. 2027 Remote Worker Runway: Digital Nomad Floors, Living Costs, and Tax Position

Slug: remote-worker-runway-2027. Study page: https://pastcustoms.com/research/remote-worker-runway-2027

Description: Measures how far a US remote worker's required Digital Nomad Visa income stretches against local solo living costs and bilateral tax position across 113 countries.

Method: runway_ratio = solo_modest_usd / dnv_monthly_usd (lower = more disposable cushion above local living costs). nomad_runway_score weights inverse runway_ratio (50%), PLI cost advantage (35%), and US tax treaty (15%).

Sources:
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- 2027 US Tax Treaty, Totalization & Special Expat Tax Regimes Matrix (CC BY 4.0): https://pastcustoms.com/research/us-tax-treaties-2027
- Past Customs Work & Remote Visa Reference (CC BY 4.0): https://pastcustoms.com/research

### 32. 2027 Broadband Speed and Cost of Living for US Remote Workers Abroad

Slug: broadband-and-cost-remote-work-2027. Study page: https://pastcustoms.com/research/broadband-and-cost-remote-work-2027

Description: Combines fixed broadband speeds with solo living costs and Digital Nomad Visa availability across 113 countries, preserving explicit nulls where QoL broadband speed is unpublished.

Method: mbps_per_1000usd_cost = broadband_mbps / solo_modest_usd * 1000. remote_readiness_score = 60% normalized broadband + 40% PLI cost advantage. Countries without QoL net_mbps emit explicit null (scheduled for external Ookla/M-Lab refresh in Phase 2 Dataset 44).

Sources:
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027
- Past Customs Cost of Living Calculator Data (CC BY 4.0): https://pastcustoms.com/assets/calculator-data.json

### 33. 2027 Quality of Life Versus Affordability for Americans Abroad

Slug: quality-of-life-vs-affordability-2027. Study page: https://pastcustoms.com/research/quality-of-life-vs-affordability-2027

Description: Balances a five-indicator Quality of Life composite (life expectancy, HDI, Global Peace Index, PM2.5 air quality, homicide rate) against World Bank price-level affordability across 113 countries.

Method: qol_composite weights life_exp (25%), HDI (25%), inverse GPI (20%), inverse PM2.5 (15%), and inverse winsorized homicide (15%) with 70% minimum weight coverage. value_score = 50% qol_composite + 50% affordability_score. Monaco and Taiwan emit null for value_score but retain qol_composite where covered.

Sources:
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- 2027 US Social Security Purchasing Power Index (CC BY 4.0): https://pastcustoms.com/research/social-security-purchasing-power-2027

### 34. 2027 Safety and Stability for US Expats: Peace Index, Homicide Rates, and State Department Advisories

Slug: safety-and-stability-for-us-expats-2027. Study page: https://pastcustoms.com/research/safety-and-stability-for-us-expats-2027

Description: Combines Global Peace Index scores, UNODC homicide rates, and US State Department Travel Advisory levels (1 to 4) with cost of living across 113 countries.

Method: safety_score = 50% inverse GPI + 30% inverse winsorized homicide + 20% US State Dept Advisory (Level 1=100, Level 2=66.7, Level 3=33.3, Level 4=0). safe_and_affordable_flag uses fixed cut safety_score >= 70 and couple_pct_vs_us_baseline < 0.

Sources:
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index

### 35. 2027 Language Integration for Americans: English Proficiency, Citizenship Language Exams, and Public School Language

Slug: english-and-language-integration-2027. Study page: https://pastcustoms.com/research/english-and-language-integration-2027

Description: Combines EF English Proficiency Index scores, naturalization language exam tiers, and public school instruction languages across 113 countries.

Method: language_ease_score = 60% normalized EF EPI + 40% inverse citizenship language exam burden (0=none/English official, 35=A1-A2/basic, 65=B1/conversational, 100=B2+/fluent). English-official destinations absent from EF EPI are flagged via epi_status rather than silently imputed.

Sources:
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- 2027 Citizenship & Permanent Residency Clock Index (CC BY 4.0): https://pastcustoms.com/research/citizenship-residency-clock-2027
- 2027 Expat Family & International School Costs Index (CC BY 4.0): https://pastcustoms.com/research/expat-family-school-costs-2027

### 36. 2027 US Expat Decision Engine: Composite Score Across Cost, Visa, Tax, Healthcare, Banking, and Paperwork

Slug: us-expat-decision-engine-2027. Study page: https://pastcustoms.com/research/us-expat-decision-engine-2027

Description: Unified 10-pillar composite decision engine scoring all 113 countries across default, retiree, remote worker, and family personas using Past Customs' 10 live Open Data pillars.

Method: Default weights: cost 20%, visa 15%, healthcare 15%, tax 10%, retirement 10%, banking 10%, citizenship 5%, paperwork 5%, family 5%, pet 5%. Also publishes Retiree, Remote Worker, and Family persona composites. Monaco and Taiwan emit null for PLI-dependent composites while showing all non-cost subscores.

Sources:
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027
- 2027 US Tax Treaty, Totalization & Special Expat Tax Regimes Matrix (CC BY 4.0): https://pastcustoms.com/research/us-tax-treaties-2027
- 2027 US Social Security Purchasing Power Index (CC BY 4.0): https://pastcustoms.com/research/social-security-purchasing-power-2027
- 2027 Citizenship & Permanent Residency Clock Index (CC BY 4.0): https://pastcustoms.com/research/citizenship-residency-clock-2027
- 2027 Expat Healthcare Benchmark (CC BY 4.0): https://pastcustoms.com/research/expat-healthcare-benchmark-2027
- 2027 US Banking & FATCA Friction Index (CC BY 4.0): https://pastcustoms.com/research/us-banking-fatca-friction-2027
- 2027 Relocation Paperwork & Apostille Friction Index (CC BY 4.0): https://pastcustoms.com/research/relocation-paperwork-apostille-2027
- 2027 Expat Family & International School Costs Index (CC BY 4.0): https://pastcustoms.com/research/expat-family-school-costs-2027
- 2027 Pet Import & Quarantine Rules Index (CC BY 4.0): https://pastcustoms.com/research/pet-import-quarantine-2027

### 37. 2027 Macro Context for US Expats: Income Levels, Inflation, and Affordability

Slug: macro-affordability-adjusted-income-2027. Study page: https://pastcustoms.com/research/macro-affordability-adjusted-income-2027

Description: Combines local GDP per capita (PPP), consumer price inflation vs the US benchmark, unemployment, and World Bank price levels across 113 countries.

Method: purchasing_power_ratio = gdp_pc_ppp / (solo_modest_usd * 12). macro_affordability_score = 60% PLI cost advantage + 25% inverse winsorized inflation + 15% winsorized GDP per capita PPP. Monaco and Taiwan emit explicit null on PLI-dependent metrics.

Sources:
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- Past Customs Cost of Living Calculator Data (CC BY 4.0): https://pastcustoms.com/assets/calculator-data.json

### 38. 2027 Total Relocation Friction for Americans: Paperwork, Banking, Pets, and Healthcare Access

Slug: relocation-friction-total-2027. Study page: https://pastcustoms.com/research/relocation-friction-total-2027

Description: Measures the full administrative friction of moving abroad from the US across all 113 countries: paperwork, FATCA banking, pet import, public healthcare access, and structured visa availability.

Method: total_friction_score = 35% paperwork + 25% banking + 15% pet + 15% healthcare access penalty + 10% visa availability penalty (all 0 to 100, higher = more friction). Fixed tiers: Low (<35), Moderate (35 to <60), High (>=60). All 113 countries covered with zero PLI dependency.

Sources:
- 2027 Relocation Paperwork & Apostille Friction Index (CC BY 4.0): https://pastcustoms.com/research/relocation-paperwork-apostille-2027
- 2027 US Banking & FATCA Friction Index (CC BY 4.0): https://pastcustoms.com/research/us-banking-fatca-friction-2027
- 2027 Pet Import & Quarantine Rules Index (CC BY 4.0): https://pastcustoms.com/research/pet-import-quarantine-2027
- 2027 Expat Healthcare Benchmark (CC BY 4.0): https://pastcustoms.com/research/expat-healthcare-benchmark-2027
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027

### 39. 2027 Savings Opportunity for Americans Leaving New York, San Francisco, and Miami

Slug: us-metro-savings-opportunity-2027. Study page: https://pastcustoms.com/research/us-metro-savings-opportunity-2027

Description: Quantifies monthly and annual living-cost savings for a couple leaving New York, San Francisco, or Miami for each of 113 destinations, grounded in BEA Regional Price Parities and World Bank PLI.

Method: annual_savings = 12 * monthly_savings from the 2027 Past Customs US Expat Affordability Index. Monaco and Taiwan lack World Bank PLI and emit explicit null across all metro savings columns.

Sources:
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- 2027 US Social Security Purchasing Power Index (CC BY 4.0): https://pastcustoms.com/research/social-security-purchasing-power-2027
- 2027 Expat Family & International School Costs Index (CC BY 4.0): https://pastcustoms.com/research/expat-family-school-costs-2027

### 40. 2027 Cross-Pillar Correlation Matrix for US Expat Open Data

Slug: country-correlation-matrix-2027. Study page: https://pastcustoms.com/research/country-correlation-matrix-2027

Description: Wide 113-country cross-pillar dataset and full 66-pair Pearson r / Spearman rho correlation matrix with two-sided p-values across all 10 Past Customs Open Data pillars and Quality of Life indicators.

Method: Each row provides 12 core numeric indicators across all 113 countries (wide companion format). _meta.correlation_matrix and the study page table report all 66 unique pairwise Pearson r, Spearman rho, n_pairs, and two-sided p-values using pairwise deletion (no imputation; pairs with n_pairs < 30 flagged low_confidence).

Sources:
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027
- 2027 US Tax Treaty, Totalization & Special Expat Tax Regimes Matrix (CC BY 4.0): https://pastcustoms.com/research/us-tax-treaties-2027
- 2027 US Social Security Purchasing Power Index (CC BY 4.0): https://pastcustoms.com/research/social-security-purchasing-power-2027
- 2027 Citizenship & Permanent Residency Clock Index (CC BY 4.0): https://pastcustoms.com/research/citizenship-residency-clock-2027
- 2027 Expat Healthcare Benchmark (CC BY 4.0): https://pastcustoms.com/research/expat-healthcare-benchmark-2027
- 2027 US Banking & FATCA Friction Index (CC BY 4.0): https://pastcustoms.com/research/us-banking-fatca-friction-2027
- 2027 Relocation Paperwork & Apostille Friction Index (CC BY 4.0): https://pastcustoms.com/research/relocation-paperwork-apostille-2027
- 2027 Expat Family & International School Costs Index (CC BY 4.0): https://pastcustoms.com/research/expat-family-school-costs-2027
- 2027 Pet Import & Quarantine Rules Index (CC BY 4.0): https://pastcustoms.com/research/pet-import-quarantine-2027
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- Past Customs Cost of Living Calculator Data (CC BY 4.0): https://pastcustoms.com/assets/calculator-data.json

### 41. 2027 Americans Abroad: International Migrant Presence, Retirement Demographics, and US Social Security Purchasing Power

Slug: ssa-beneficiaries-feie-filers-abroad-2027. Study page: https://pastcustoms.com/research/ssa-beneficiaries-feie-filers-abroad-2027

Description: Pairs World Bank/UN DESA international migrant stock, 65+ demographic share, and remittance inflows with 2027 US Social Security purchasing power, International Direct Deposit, and US tax/totalization treaties across 113 countries.

Method: Because SSA foreign-country beneficiary PDFs and IRS SOI Form 2555 country tables are not exposed via machine-readable ISO-3 APIs, this open-data release pairs UN DESA/World Bank WDI international migrant stock (SM.POP.TOTL.ZS), 65+ demographic share (SP.POP.65UP.TO.ZS), and remittances (BX.TRF.PWKR.DT.GD.ZS) with Past Customs SSA purchasing power and treaty tables. Monaco and Taiwan emit explicit null on PLI-dependent metrics.

Sources:
- 2027 US Social Security Purchasing Power Index (CC BY 4.0): https://pastcustoms.com/research/social-security-purchasing-power-2027
- 2027 US Tax Treaty, Totalization & Special Expat Tax Regimes Matrix (CC BY 4.0): https://pastcustoms.com/research/us-tax-treaties-2027
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- World Bank WDI / UN DESA International Migrant Stock (SM.POP.TOTL.ZS) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/SM.POP.TOTL.ZS
- World Bank WDI Population 65+ (SP.POP.65UP.TO.ZS) & Remittances (BX.TRF.PWKR.DT.GD.ZS) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/SP.POP.65UP.TO.ZS

### 42. 2027 Health System Outcomes Versus Expat Healthcare Costs

Slug: health-system-outcomes-vs-expat-costs-2027. Study page: https://pastcustoms.com/research/health-system-outcomes-vs-expat-costs-2027

Description: Pairs World Bank/WHO physician density, hospital bed capacity, per-capita health expenditure, and life expectancy against 2027 age-60 expat insurance premiums across 113 countries.

Method: health_outcome_composite weights life expectancy (50%), physicians per 1,000 (30%), and hospital beds per 1,000 (20%) using World Bank WDI CC BY 4.0 mirrors of WHO data. health_value_score = health_outcome_composite / (private_age_60_usd_mid / 100).

Sources:
- 2027 Expat Healthcare Benchmark (CC BY 4.0): https://pastcustoms.com/research/expat-healthcare-benchmark-2027
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- World Bank WDI / WHO Health Indicators (SH.MED.PHYS.ZS, SH.MED.BEDS.ZS, SH.XPD.CHEX.PC.CD, SP.DYN.LE00.IN) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/SH.MED.PHYS.ZS

### 43. 2027 Currency and Inflation Risk for US Dollar Earners Abroad

Slug: currency-and-inflation-risk-2027. Study page: https://pastcustoms.com/research/currency-and-inflation-risk-2027

Description: Combines IMF WEO 2027 inflation forecasts with 3-year World Bank/IMF USD exchange-rate volatility and Real Effective Exchange Rate shifts across 113 countries.

Method: usd_volatility_3y_pct is the population standard deviation of annual LCU/USD percentage moves over the latest 4 observed years in WB PA.NUS.FCRF. currency_risk_index = min(100, 4*abs(imf_2027_inflation) + 3*usd_volatility_3y_pct). Fixed tiers: Low (<20), Moderate (20 to <45), High (>=45).

Sources:
- Past Customs Cost of Living Calculator Data (CC BY 4.0): https://pastcustoms.com/assets/calculator-data.json
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- 2027 US Social Security Purchasing Power Index (CC BY 4.0): https://pastcustoms.com/research/social-security-purchasing-power-2027
- IMF World Economic Outlook DataMapper (PCPIPCH 2027 inflation forecast) (IMF Attribution): https://www.imf.org/external/datamapper/api/v1/PCPIPCH
- World Bank WDI Exchange Rate & REER (PA.NUS.FCRF, PX.REX.REER) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/PA.NUS.FCRF

### 44. 2027 Broadband and Remote Work Readiness for Americans Abroad

Slug: broadband-remote-work-readiness-2027. Study page: https://pastcustoms.com/research/broadband-remote-work-readiness-2027

Description: Pairs ITU/World Bank fixed broadband penetration, internet adoption, and mobile subscriptions with QoL broadband speeds, Digital Nomad Visas, and affordability across 113 countries.

Method: Uses ITU/World Bank WDI CC BY 4.0 telecom indicators (IT.NET.BBND.P2, IT.NET.USER.ZS, IT.CEL.SETS.P2) alongside Past Customs QoL speed data. remote_readiness_score weights fixed broadband penetration (35%), internet users % (25%), QoL download Mbps (20%), and PLI affordability (20%) with 50% minimum coverage.

Sources:
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- Past Customs Work & Remote Visa Reference (CC BY 4.0): https://pastcustoms.com/research
- World Bank WDI / ITU Telecom Statistics (IT.NET.BBND.P2, IT.NET.USER.ZS, IT.CEL.SETS.P2) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/IT.NET.BBND.P2

### 45. 2027 Air Quality and Climate Comfort for Americans Abroad

Slug: air-quality-and-climate-comfort-2027. Study page: https://pastcustoms.com/research/air-quality-and-climate-comfort-2027

Description: Pairs World Bank/WHO PM2.5 ambient air pollution with Copernicus ERA5 2020-2025 surface temperatures and cooling degree days across 113 countries.

Method: Generated using Copernicus Climate Change Service information (2020-2025 ERA5 reanalysis via OWID) and World Bank EN.ATM.PM25.MC.M3. climate_comfort_score weights clean air (55% inverse winsorized PM2.5) and mild annual temperature proximity to 19C (45%).

Sources:
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- World Bank WDI PM2.5 Air Pollution (EN.ATM.PM25.MC.M3) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/EN.ATM.PM25.MC.M3
- Copernicus Climate Change Service ERA5 Monthly Surface Temperature (via OWID) (CC BY 4.0 / Copernicus): https://ourworldindata.org/grapher/average-monthly-surface-temperature.csv

### 46. 2027 Safety for Americans Abroad: UNODC Homicide, Global Peace Index, and State Department Advisories

Slug: safety-crime-and-advisory-2027. Study page: https://pastcustoms.com/research/safety-crime-and-advisory-2027

Description: Triangulates live US Department of State Travel Advisory levels with UNODC homicide statistics (via World Bank WDI) and Global Peace Index benchmarks across 113 countries.

Method: safety_composite weights inverse winsorized UNODC homicide rate (40%), inverse Global Peace Index (35%), and live US State Department Travel Advisory level (25%).

Sources:
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- World Bank WDI / UNODC Intentional Homicides (VC.IHR.PSRC.P5) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/VC.IHR.PSRC.P5
- US Department of State Travel Advisories API (US Public Domain): https://cadataapi.state.gov/api/TravelAdvisories

### 47. 2027 Governance and Corruption Context for Americans Relocating Abroad

Slug: governance-and-corruption-2027. Study page: https://pastcustoms.com/research/governance-and-corruption-2027

Description: Pairs V-Dem Rule of Law and Political Corruption indices (CC BY 4.0) and Transparency International CPI reference scores with Past Customs paperwork and FATCA banking friction across 113 countries.

Method: Because World Bank WGI API indicators were archived under legacy codes, this dataset uses CC BY 4.0 V-Dem Rule of Law and Political Corruption indices (via OWID) to compute governance_score (50% Rule of Law + 50% inverse Political Corruption). TI CPI is included unmodified as a reference column only (respecting CC BY-ND 4.0).

Sources:
- 2027 Relocation Paperwork & Apostille Friction Index (CC BY 4.0): https://pastcustoms.com/research/relocation-paperwork-apostille-2027
- 2027 US Banking & FATCA Friction Index (CC BY 4.0): https://pastcustoms.com/research/us-banking-fatca-friction-2027
- 2027 Citizenship & Permanent Residency Clock Index (CC BY 4.0): https://pastcustoms.com/research/citizenship-residency-clock-2027
- V-Dem Rule of Law & Political Corruption Indices (via OWID) (CC BY 4.0): https://ourworldindata.org/grapher/rule-of-law-index.csv
- Transparency International CPI (via OWID, unmodified reference) (CC BY-ND 4.0): https://ourworldindata.org/grapher/ti-corruption-perception-index.csv

### 48. 2027 Air Connectivity Between US Gateways and Expat Destinations

Slug: air-connectivity-to-the-us-2027. Study page: https://pastcustoms.com/research/air-connectivity-to-the-us-2027

Description: Measures nonstop US gateway air connectivity and total national aviation volume across 113 expat destinations using OpenFlights route topology and ICAO/World Bank passenger data.

Method: connectivity_score weights winsorized US gateways with nonstop flights (45%), destination airports with US nonstop service (35%), and ICAO total air passenger volume (20%).

Sources:
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027
- OpenFlights Airports & Routes Database (US nonstop gateway summary) (ODbL 1.0): https://raw.githubusercontent.com/jpatokal/openflights/master/data/routes.dat
- World Bank WDI / ICAO Air Transport Passengers (IS.AIR.PSGR) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/IS.AIR.PSGR

### 49. 2027 Education Outcomes and School Costs for US Families Abroad

Slug: education-outcomes-and-school-costs-2027. Study page: https://pastcustoms.com/research/education-outcomes-and-school-costs-2027

Description: Pairs UNESCO/World Bank public education expenditure (% GDP) and tertiary enrollment with OECD PISA scores and 2027 international school tuition across 113 countries.

Method: schooling_value = pisa_mean / (intl_school_tuition_median_usd / 1000). Uses World Bank WDI CC BY 4.0 mirrors of UNESCO UIS education spending and enrollment.

Sources:
- 2027 Expat Family & International School Costs Index (CC BY 4.0): https://pastcustoms.com/research/expat-family-school-costs-2027
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- World Bank WDI / UNESCO UIS Education Indicators (SE.XPD.TOTL.GD.ZS, SE.TER.ENRR) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/SE.XPD.TOTL.GD.ZS

### 50. 2027 Electricity Access, Reliability, and Cost Context for Americans Abroad

Slug: electricity-reliability-and-cost-2027. Study page: https://pastcustoms.com/research/electricity-reliability-and-cost-2027

Description: Pairs IEA/World Bank electricity access rates and renewable energy shares with 2027 solo living costs across 113 countries.

Method: utility_reliability_score weights electricity access (70%, fixed scale 50% to 100%) and renewable energy share (30%, fixed scale 0% to 100%). World Bank Enterprise Survey firm outage counts (IC.ELC.OUTG) were archived in WB API v2 and are omitted rather than imputed.

Sources:
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- Past Customs Work & Remote Visa Reference (CC BY 4.0): https://pastcustoms.com/research
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- World Bank WDI / IEA Electricity Access & Renewables (EG.ELC.ACCS.ZS, EG.FEC.RNEW.ZS) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/EG.ELC.ACCS.ZS

### 51. 2027 Cost and Affordability of a Healthy Diet for Americans Abroad

Slug: healthy-diet-affordability-2027. Study page: https://pastcustoms.com/research/healthy-diet-affordability-2027

Description: Pairs FAO/World Bank daily Cost of a Healthy Diet (PPP USD) with 2027 Past Customs solo monthly living budgets across 113 countries.

Method: monthly_healthy_diet_ppp_usd = cost_healthy_diet_usd_ppp_day * 30.4375. diet_cost_share_of_solo_budget_pct = monthly_healthy_diet_ppp_usd / solo_modest_usd * 100.

Sources:
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- 2027 US Social Security Purchasing Power Index (CC BY 4.0): https://pastcustoms.com/research/social-security-purchasing-power-2027
- 2027 Expat Family & International School Costs Index (CC BY 4.0): https://pastcustoms.com/research/expat-family-school-costs-2027
- FAO / World Bank Cost and Affordability of a Healthy Diet (via OWID) (CC BY 4.0): https://ourworldindata.org/grapher/cost-healthy-diet.csv

### 52. 2027 Housing Cost Pressure, Price Levels, and Cumulative Inflation for Americans Abroad

Slug: housing-prices-and-rents-2027. Study page: https://pastcustoms.com/research/housing-prices-and-rents-2027

Description: Measures multi-year housing and living-cost pressure across 113 countries by pairing World Bank PLI, 5-year cumulative CPI inflation, fixed capital investment (% GDP), and IMF 2027 growth projections.

Method: Because BIS SDMX returned HTTP 503 and OECD RHPI covers <40 of our 113 countries, this release computes a 111-country housing_cost_pressure_index combining World Bank PLI (60%) and compounded 5-year CPI inflation from WB FP.CPI.TOTL.ZG (40%). Fixed tiers: Low (<40), Moderate (40 to <70), High (>=70).

Sources:
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- Past Customs Cost of Living Calculator Data (CC BY 4.0): https://pastcustoms.com/assets/calculator-data.json
- 2027 Expat Family & International School Costs Index (CC BY 4.0): https://pastcustoms.com/research/expat-family-school-costs-2027
- World Bank WDI CPI Inflation & Fixed Investment (FP.CPI.TOTL.ZG, NE.GDI.FTOT.ZS) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/FP.CPI.TOTL.ZG
- IMF World Economic Outlook Real GDP Growth (NGDP_RPCH) (IMF Attribution): https://www.imf.org/external/datamapper/api/v1/NGDP_RPCH

### 53. 2027 Safely Managed Drinking Water for Americans Abroad

Slug: safe-tap-water-2027. Study page: https://pastcustoms.com/research/safe-tap-water-2027

Description: Tracks WHO/UNICEF JMP safely managed and basic drinking water coverage across 113 expat destinations paired with World Bank cost of living.

Method: Uses World Bank WDI CC BY 4.0 mirrors of WHO/UNICEF Joint Monitoring Programme (JMP) drinking water indicators. Fixed tiers: High (>=95% safely managed), Moderate (75% to <95%), Caution (<75%).

Sources:
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- WHO/UNICEF JMP via World Bank WDI (SH.H2O.SMDW.ZS, SH.H2O.BASW.ZS) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/SH.H2O.SMDW.ZS

### 54. 2027 Car-Free Living and Public Transit Access for Americans Abroad

Slug: car-free-transit-access-2027. Study page: https://pastcustoms.com/research/car-free-transit-access-2027

Description: Combines rail network density (route-km per 1,000 sq km), urbanization share, and US driver's license reciprocity across 113 countries to assess car-free livability.

Method: car_free_score weights winsorized rail network density (55%) and urban population share (45%) using World Bank WDI CC BY 4.0 indicators (renormalized when rail data is not reported).

Sources:
- 2027 Relocation Paperwork & Apostille Friction Index (CC BY 4.0): https://pastcustoms.com/research/relocation-paperwork-apostille-2027
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- World Bank WDI / UN Urbanization & UIC Rail Network (SP.URB.TOTL.IN.ZS, IS.RRS.TOTL.KM, AG.LND.TOTL.K2) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/IS.RRS.TOTL.KM

### 55. 2027 Natural Disaster Risk History for Americans Abroad

Slug: disaster-risk-history-2027. Study page: https://pastcustoms.com/research/disaster-risk-history-2027

Description: Pairs EM-DAT decadal natural disaster mortality rates (all disasters, earthquakes, floods, extreme weather) with healthcare access and cost of living across 113 countries.

Method: Uses the latest decadal average death rate per 100,000 people from EM-DAT (via OWID, CC BY 4.0). Fixed tiers: Low (<0.2 per 100k), Moderate (0.2 to <1.0), Elevated (>=1.0).

Sources:
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- 2027 Expat Healthcare Benchmark (CC BY 4.0): https://pastcustoms.com/research/expat-healthcare-benchmark-2027
- EM-DAT International Disaster Database Decadal Death Rates (via OWID) (CC BY 4.0): https://ourworldindata.org/grapher/decadal-average-death-rates-from-natural-disasters.csv

### 56. 2027 to 2045 Coastal Elevation Exposure and Observed Heat Trend for US Expats

Slug: coastal-and-heat-outlook-2027-2045. Study page: https://pastcustoms.com/research/coastal-and-heat-outlook-2027-2045

Description: Combines CIESIN/World Bank low-elevation coastal population & land exposure (<5m) with Copernicus ERA5 hottest-month temperatures and 1990s-to-2020s observed warming across 113 countries.

Method: Combines CIESIN/World Bank population below 5m elevation (EN.POP.EL5M.ZS) with Copernicus ERA5 2020-2025 hottest-month mean temperature and observed warming since the 1990s. Fixed tiers: Low (<25), Moderate (25 to <55), Elevated (>=55).

Sources:
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- Past Customs Cost of Living Calculator Data (CC BY 4.0): https://pastcustoms.com/assets/calculator-data.json
- World Bank WDI / CIESIN Low-Elevation Coastal Zones (EN.POP.EL5M.ZS, AG.LND.EL5M.ZS) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/EN.POP.EL5M.ZS
- Copernicus ERA5 1990s-to-2020s Observed Surface Warming (via OWID) (CC BY 4.0 / Copernicus): https://ourworldindata.org/grapher/average-monthly-surface-temperature.csv

### 57. 2027 Protected Lands and Nature Access for Americans Abroad

Slug: protected-lands-and-nature-access-2027. Study page: https://pastcustoms.com/research/protected-lands-and-nature-access-2027

Description: Pairs UNEP-WCMC/World Bank terrestrial and marine protected area shares and FAO forest cover with air quality and affordability across 113 countries.

Method: nature_access_score weights terrestrial protected land % (50%), FAO forest cover % (30%), and marine protected waters % (20%), renormalized when landlocked countries lack marine areas.

Sources:
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- World Bank WDI / UNEP-WCMC WDPA Protected Areas & FAO Forest Area (ER.LND.PTLD.ZS, ER.MRN.PTMR.ZS, AG.LND.FRST.ZS) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/ER.LND.PTLD.ZS

### 58. 2027 Happiness and Well-Being Versus Cost for Americans Abroad

Slug: happiness-and-wellbeing-2027. Study page: https://pastcustoms.com/research/happiness-and-wellbeing-2027

Description: Pairs World Happiness Report Cantril Ladder life-evaluation scores with 2027 solo monthly living costs, UN HDI, and life expectancy across 113 countries.

Method: wellbeing_per_1000usd_mo = cantril_ladder_score / (solo_modest_usd / 1000). Countries absent from the World Happiness Report or World Bank PLI emit explicit null.

Sources:
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- World Happiness Report Cantril Ladder Life Evaluation (via OWID) (CC BY 4.0): https://ourworldindata.org/grapher/happiness-cantril-ladder.csv

### 59. 2027 International Migrant Stock and Expat Communities Abroad

Slug: us-migrant-stock-abroad-2027. Study page: https://pastcustoms.com/research/us-migrant-stock-abroad-2027

Description: Pairs UN DESA/World Bank international migrant stock counts and population shares with visa income floors, citizenship clocks, and cost of living across 113 countries.

Method: Uses World Bank WDI CC BY 4.0 mirrors of UN DESA International Migrant Stock (SM.POP.TOTL.ZS and SM.POP.TOTL). Bilateral US-born-only origin matrices are not exposed via ISO-3 REST API and are not imputed.

Sources:
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027
- 2027 Citizenship & Permanent Residency Clock Index (CC BY 4.0): https://pastcustoms.com/research/citizenship-residency-clock-2027
- UN DESA International Migrant Stock via World Bank WDI (SM.POP.TOTL.ZS, SM.POP.TOTL) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/SM.POP.TOTL.ZS

### 60. 2027 Language Distance From English and English Proficiency for Americans

Slug: language-distance-and-english-2027. Study page: https://pastcustoms.com/research/language-distance-and-english-2027

Description: Maps official languages across 113 countries to US Foreign Service Institute (FSI) learning difficulty categories (0=English official through 4=Category IV) alongside EF EPI scores and citizenship language exams.

Method: Official languages from mledoze/countries are mapped deterministically to US FSI difficulty categories for native English speakers (0=English official, 1=24 weeks Romance/Germanic, 2=36 weeks, 3=44 weeks, 4=88 weeks). language_ease_score blends inverse FSI distance (45%), English proficiency (35%), and inverse citizenship exam burden (20%).

Sources:
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- 2027 Citizenship & Permanent Residency Clock Index (CC BY 4.0): https://pastcustoms.com/research/citizenship-residency-clock-2027
- 2027 Expat Family & International School Costs Index (CC BY 4.0): https://pastcustoms.com/research/expat-family-school-costs-2027
- mledoze/countries Official Languages mapped to US Foreign Service Institute (FSI) Difficulty Categories (ODbL / US Public Domain): https://raw.githubusercontent.com/mledoze/countries/master/countries.json

### 61. 2027 Gender Equality and Legal Inclusion for Americans Abroad

Slug: gender-equality-and-inclusion-2027. Study page: https://pastcustoms.com/research/gender-equality-and-inclusion-2027

Description: Pairs World Bank Women, Business and the Law legal equality scores and UNDP Gender Inequality Index values with parliamentary representation and UN HDI across 113 countries.

Method: inclusion_score weights World Bank WBL legal equality (50%, fixed 0 to 100) and inverse UNDP Gender Inequality Index (50%).

Sources:
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- 2027 Citizenship & Permanent Residency Clock Index (CC BY 4.0): https://pastcustoms.com/research/citizenship-residency-clock-2027
- World Bank Women, Business and the Law Index (via OWID) (CC BY 4.0): https://ourworldindata.org/grapher/women-business-and-the-law-index.csv
- UNDP Gender Inequality Index (via OWID) (CC BY 4.0): https://ourworldindata.org/grapher/gender-inequality-index-from-the-human-development-report.csv

### 62. 2027 Business Climate and Entrepreneurship for US Founders Abroad

Slug: business-climate-and-entrepreneurship-2027. Study page: https://pastcustoms.com/research/business-climate-and-entrepreneurship-2027

Description: Pairs World Bank Entrepreneurship new-business density and V-Dem Rule of Law with investor visa tracks and US tax treaty status across 113 countries.

Method: business_setup_score weights winsorized World Bank new business density (35%), V-Dem Rule of Law (30%), active investor visa availability (20%), and US tax treaty presence (15%).

Sources:
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027
- 2027 US Tax Treaty, Totalization & Special Expat Tax Regimes Matrix (CC BY 4.0): https://pastcustoms.com/research/us-tax-treaties-2027
- Past Customs Work & Remote Visa Reference (CC BY 4.0): https://pastcustoms.com/research
- World Bank WDI Entrepreneurship Database New Business Density (IC.BUS.NDNS.ZS) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/IC.BUS.NDNS.ZS
- V-Dem Rule of Law Index (via OWID) (CC BY 4.0): https://ourworldindata.org/grapher/rule-of-law-index.csv

### 63. 2027 Innovation Ecosystems and Remote Career Hubs for Americans

Slug: innovation-and-remote-careers-2027. Study page: https://pastcustoms.com/research/innovation-and-remote-careers-2027

Description: Combines R&D expenditure (% GDP), high-technology export share, tertiary education enrollment, and Digital Nomad Visa availability across 113 countries.

Method: innovation_remote_score weights R&D spend % GDP (35%), high-tech export share (25%), tertiary enrollment (20%), and active Digital Nomad Visa availability (20%) using World Bank WDI CC BY 4.0 data.

Sources:
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- World Bank WDI / UNESCO R&D Spend & UN Comtrade High-Tech Exports (GB.XPD.RSDV.GD.ZS, TX.VAL.TECH.MF.ZS) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/GB.XPD.RSDV.GD.ZS

### 64. 2027 Cashless Payments and Financial Access for Americans Abroad

Slug: cashless-payments-access-2027. Study page: https://pastcustoms.com/research/cashless-payments-access-2027

Description: Pairs World Bank Global Findex account ownership and IMF FAS ATM/branch density with US citizen FATCA banking friction across 113 countries.

Method: cashless_score weights Global Findex account ownership (45%), inverse FATCA banking friction (30%), and winsorized ATM density per 100k adults (25%).

Sources:
- 2027 US Banking & FATCA Friction Index (CC BY 4.0): https://pastcustoms.com/research/us-banking-fatca-friction-2027
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- World Bank Global Findex & IMF Financial Access Survey via WDI (FX.OWN.TOTL.ZS, FB.ATM.TOTL.P5, FB.CBK.BRCH.P5) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/FX.OWN.TOTL.ZS

### 65. 2027 Fiscal and Macro Stability for Americans Abroad

Slug: fiscal-and-macro-stability-2027. Study page: https://pastcustoms.com/research/fiscal-and-macro-stability-2027

Description: Scores sovereign fiscal and macro stability across 113 countries using IMF Fiscal Monitor debt & balance ratios, IMF 2027 inflation forecasts, and World Bank FX reserve buffers.

Method: macro_stability_score weights inverse government debt % GDP (30%), inverse IMF 2027 inflation (30%), fiscal balance % GDP (25%), and FX reserves in months of imports (15%).

Sources:
- 2027 US Expat Cost & Visa Affordability Index (CC BY 4.0): https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index
- Past Customs Cost of Living Calculator Data (CC BY 4.0): https://pastcustoms.com/assets/calculator-data.json
- 2027 US Social Security Purchasing Power Index (CC BY 4.0): https://pastcustoms.com/research/social-security-purchasing-power-2027
- IMF Fiscal Monitor & WEO DataMapper (GGXWDG_NGDP, GGXCNL_NGDP, PCPIPCH) (IMF Attribution): https://www.imf.org/external/datamapper/api/v1/GGXWDG_NGDP
- World Bank WDI Total Reserves in Months of Imports (FI.RES.TOTL.MO) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/FI.RES.TOTL.MO

### 66. 2027 Investment Income Tax Context and Brokerage Access for US Investors Abroad

Slug: investment-income-tax-abroad-2027. Study page: https://pastcustoms.com/research/investment-income-tax-abroad-2027

Description: Pairs IMF/World Bank income & capital-gains tax share of revenue and overall tax-to-GDP ratios with US tax treaty status, territorial rules, and brokerage friction across 113 countries.

Method: Because OECD individual statutory capital-gains/dividend tables cover only ~38 OECD countries, this 113-country release pairs World Bank/IMF GC.TAX.YPKG.ZS and GC.TAX.TOTL.GD.ZS with Past Customs TAX and BNK tables. investor_tax_score = 40% territorial/system score + 35% US tax treaty + 25% inverse brokerage friction.

Sources:
- 2027 US Tax Treaty, Totalization & Special Expat Tax Regimes Matrix (CC BY 4.0): https://pastcustoms.com/research/us-tax-treaties-2027
- 2027 US Banking & FATCA Friction Index (CC BY 4.0): https://pastcustoms.com/research/us-banking-fatca-friction-2027
- World Bank WDI / IMF Government Finance Tax Indicators (GC.TAX.YPKG.ZS, GC.TAX.TOTL.GD.ZS) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/GC.TAX.YPKG.ZS

### 67. 2027 US Consular Filing Rules, Apostille Legalization, and State Department Advisories

Slug: us-consular-footprint-2027. Study page: https://pastcustoms.com/research/us-consular-footprint-2027

Description: Pairs live US Department of State advisory records with consular vs in-country visa filing mandates, Hague Apostille membership, and FBI federal apostille requirements across 113 countries.

Method: consular_access_score weights in-country filing flexibility (40%), Hague Apostille membership (35%), and US State Department Travel Advisory safety level (25%).

Sources:
- 2027 Relocation Paperwork & Apostille Friction Index (CC BY 4.0): https://pastcustoms.com/research/relocation-paperwork-apostille-2027
- 2027 Citizenship & Permanent Residency Clock Index (CC BY 4.0): https://pastcustoms.com/research/citizenship-residency-clock-2027
- US Department of State Travel Advisories & Consular Feed (US Public Domain): https://cadataapi.state.gov/api/TravelAdvisories

### 68. 2027 Second Passport Travel Uplift for US Citizens

Slug: passport-and-visa-uplift-2027. Study page: https://pastcustoms.com/research/passport-and-visa-uplift-2027

Description: Measures visa-free, visa-on-arrival, and eTA destination counts for all 113 countries relative to a US passport, paired with dual citizenship legality and naturalization timelines.

Method: Counts destinations with visa-free, visa-on-arrival, eTA, or numeric visa-free day allowances in the MIT-licensed Passport Index ISO-3 matrix. passport_uplift_vs_us = second_passport_visa_free_count - us_passport_visa_free_count.

Sources:
- 2027 Citizenship & Permanent Residency Clock Index (CC BY 4.0): https://pastcustoms.com/research/citizenship-residency-clock-2027
- Passport Index Open Dataset (ISO-3 Tidy Visa-Free Matrix) (MIT License): https://raw.githubusercontent.com/ilyankou/passport-index-dataset/master/passport-index-tidy-iso3.csv

### 69. 2027 Civic and Digital Freedom Context for Americans Abroad

Slug: civic-and-internet-freedom-2027. Study page: https://pastcustoms.com/research/civic-and-internet-freedom-2027

Description: Pairs V-Dem Liberal Democracy Index scores (CC BY 4.0) with ITU/World Bank internet penetration and US State Department Travel Advisories across 113 countries.

Method: Uses V-Dem Liberal Democracy Index (0 to 1, CC BY 4.0 via OWID) with fixed cut points: High Civic Freedom (>=0.65), Moderate / Mixed (0.35 to <0.65), Restricted (<0.35).

Sources:
- Past Customs Country Quality of Life Indicators (CC BY 4.0): https://pastcustoms.com/research
- Past Customs Work & Remote Visa Reference (CC BY 4.0): https://pastcustoms.com/research
- V-Dem Liberal Democracy Index (via OWID) (CC BY 4.0): https://ourworldindata.org/grapher/liberal-democracy-index.csv
- World Bank WDI / ITU Internet Penetration (IT.NET.USER.ZS) (CC BY 4.0): https://api.worldbank.org/v2/country/all/indicator/IT.NET.USER.ZS

### 70. 2027 Daylight Hours and US Market-Hours Overlap for American Remote Workers

Slug: daylight-and-us-market-hours-overlap-2027. Study page: https://pastcustoms.com/research/daylight-and-us-market-hours-overlap-2027

Description: Computes exact annual daylight hours, shortest winter day length, standard UTC offset, and local 09:00-18:00 workday overlap with NYSE (09:30-16:00 ET) and US Pacific hours across all 113 countries.

Method: Annual daylight and winter solstice shortest-day hours are computed analytically from country latitude using standard USNO solar declination equations. Overlap hours measure intersection of a local 09:00-18:00 workday with NYSE (14:30-21:00 UTC) and US Pacific (17:00-01:00 UTC). remote_schedule_score weights NYSE overlap (50%), US Pacific overlap (25%), and shortest winter day length (25%).

Sources:
- Past Customs Work & Remote Visa Reference (CC BY 4.0): https://pastcustoms.com/research
- 2027 US Expat Visa Income Threshold Tracker (CC BY 4.0): https://pastcustoms.com/research/visa-income-thresholds-2027
- Past Customs Cost of Living Calculator Data (CC BY 4.0): https://pastcustoms.com/assets/calculator-data.json
- USNO Astronomical Solar Declination Formula + mledoze/countries Coordinates (US Public Domain / ODbL): https://raw.githubusercontent.com/mledoze/countries/master/countries.json

## Base studies (datasets 1 to 10)

The 10 base studies are unchanged from v2027.2. Their methods, primary source ledgers, and field definitions are on their study pages in research/ (the Affordability Index page is linked from the research hub) and in the metadata of each JSON file.

