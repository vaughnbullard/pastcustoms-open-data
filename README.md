# Past Customs Open Data and Research

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25455776.svg)](https://doi.org/10.5281/zenodo.25455776)

Decision-grade, primary-sourced datasets for Americans moving and living abroad, covering all 60 Expat Abroad Country Guides destinations on [pastcustoms.com](https://pastcustoms.com/expat).

Canonical home: https://pastcustoms.com/research
Author and creator: Vaughn Bullard, Past Customs: The Professional Expat.
Last verified: December 21, 2026.

## Datasets (60 Countries)

| Dataset | Study page | Coverage | Files |
|---|---|---|---|
| 2027 US Expat Cost and Visa Affordability Index | https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index | 113 countries (104 ranked) | `data/2027-us-expat-affordability-index.json`, `data/2027-us-expat-affordability-index.csv` | `data/2027-us-expat-affordability-index.json`, `data/2027-us-expat-affordability-index.csv` | `data/2027-us-expat-affordability-index.json`, `data/2027-us-expat-affordability-index.csv` | `data/2027-us-expat-affordability-index.json`, `data/2027-us-expat-affordability-index.csv` | `data/2027-us-expat-affordability-index.json`, `data/2027-us-expat-affordability-index.csv` |
| 2027 US Tax Treaties and Totalization Agreements | https://pastcustoms.com/research/us-tax-treaties-2027 | 37 countries | `exports/us-tax-treaties-2027.csv`, `.json` |
| 2027 Visa Income Thresholds | https://pastcustoms.com/research/visa-income-thresholds-2027 | 37 countries | `exports/visa-income-thresholds-2027.csv`, `.json` |
| 2027 Social Security Purchasing Power | https://pastcustoms.com/research/social-security-purchasing-power-2027 | 37 countries | `exports/social-security-purchasing-power-2027.csv`, `.json` |
| 2027 Citizenship and Residency Clock | https://pastcustoms.com/research/citizenship-residency-clock-2027 | 37 countries | `exports/citizenship-residency-clock-2027.csv`, `.json` |
| 2027 Expat Healthcare Benchmark | https://pastcustoms.com/research/expat-healthcare-benchmark-2027 | 37 countries | `exports/expat-healthcare-benchmark-2027.csv`, `.json` |
| 2027 US Banking and FATCA Friction Index | https://pastcustoms.com/research/us-banking-fatca-friction-2027 | 37 countries | `exports/us-banking-fatca-friction-2027.csv`, `.json` |
| 2027 Relocation Paperwork and Apostille Friction Index | https://pastcustoms.com/research/relocation-paperwork-apostille-2027 | 37 countries | `exports/relocation-paperwork-apostille-2027.csv`, `.json` |
| 2027 Expat Family and International School Cost Index | https://pastcustoms.com/research/expat-family-school-costs-2027 | 37 countries | `exports/expat-family-school-costs-2027.csv`, `.json` |
| 2027 US Pet Import and Quarantine Matrix | https://pastcustoms.com/research | 37 countries | `exports/pet-import-quarantine-2027.csv`, `.json` |

`data/countries/<slug>.json` holds the combined per-country record across all datasets (one file per country, 60 files). `schema/country-data.schema.json` describes that record.

**Coverage footnote:** World Bank WDI does not publish a Price Level Index (PLI) for Taiwan. Taiwan is included in all 72-country datasets with verified statutory tax, visa, citizenship, healthcare, FATCA, apostille, school tuition, and pet-import data, while World Bank PLI-derived living cost fields (Affordability Index rank, Social Security surplus, and Family-of-4 baseline) are explicitly marked `null` / Unranked.

Coverage note: the 2027 US Expat Cost and Visa Affordability Index covers all 106 live Expat Abroad Country Guides destinations (104 ranked; Monaco, Taiwan not ranked because the World Bank publishes no household price level). The other study exports and `data/countries/*.json` still cover the original 37 destinations.

## Layout

```
CITATION.cff                 Citation metadata (GitHub and Zenodo read this)
LICENSE                      CC BY 4.0
README.md
schema/country-data.schema.json
data/countries/*.json        Combined per-country records (90 countries)
data/2027-us-expat-affordability-index.csv, .json
exports/*.csv, exports/*.json  Flat exports per study (90 countries each)
scripts/inject_country_factsheets_2027.py  Builds the country hub fact sheets from data/countries
```

## License

CC BY 4.0. See `LICENSE`. You may share and adapt the data, including commercially, with attribution.

## How to cite

Bullard, V. (2026). Past Customs Open Data and Research. Past Customs: The Professional Expat. https://pastcustoms.com/research

Archived on Zenodo (CC BY 4.0):

- Version DOI (v2027.1): [10.5281/zenodo.25455776](https://doi.org/10.5281/zenodo.25455776)
- Concept DOI (always resolves to the latest version): [10.5281/zenodo.25455775](https://doi.org/10.5281/zenodo.25455775)
- Zenodo record: https://zenodo.org/records/25455776
- GitHub release: https://github.com/vaughnbullard/pastcustoms-open-data/releases/tag/v2027.1

Bullard, V. (2026). Past Customs Open Data and Research (v2027.1) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25455776
