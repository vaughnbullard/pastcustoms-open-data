# Past Customs Open Data and Research

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25455776.svg)](https://doi.org/10.5281/zenodo.25455776)

Decision-grade, primary-sourced datasets for Americans moving and living abroad, covering all 113 foreign countries and territories in the Expat Abroad Country Guides on [pastcustoms.com](https://pastcustoms.com/expat). The 113 count is final.

Canonical home: https://pastcustoms.com/research
Author and creator: Vaughn Bullard, Past Customs: The Professional Expat.
Last verified: December 22, 2026.

## Datasets (113 countries)

All ten studies, the combined file, and the per-country records cover the same 113 countries. Puerto Rico (a U.S. territory) is not one of the 113 and has no row in any dataset.

| Dataset | Study page | Coverage | Files |
|---|---|---|---|
| 2027 US Expat Cost and Visa Affordability Index | https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index | 113 countries (111 ranked; Monaco and Taiwan unranked) | `data/2027-us-expat-affordability-index.json`, `data/2027-us-expat-affordability-index.csv` |
| 2027 US Tax Treaties and Totalization Agreements | https://pastcustoms.com/research/us-tax-treaties-2027 | 113 countries | `exports/us-tax-treaties-2027.csv`, `.json` |
| 2027 Visa Income Thresholds | https://pastcustoms.com/research/visa-income-thresholds-2027 | 113 countries | `exports/visa-income-thresholds-2027.csv`, `.json` |
| 2027 Social Security Purchasing Power | https://pastcustoms.com/research/social-security-purchasing-power-2027 | 113 countries (111 with cost and surplus figures; Monaco and Taiwan null) | `exports/social-security-purchasing-power-2027.csv`, `.json` |
| 2027 Citizenship and Residency Clock | https://pastcustoms.com/research/citizenship-residency-clock-2027 | 113 countries | `exports/citizenship-residency-clock-2027.csv`, `.json` |
| 2027 Expat Healthcare Benchmark | https://pastcustoms.com/research/expat-healthcare-benchmark-2027 | 113 countries | `exports/expat-healthcare-benchmark-2027.csv`, `.json` |
| 2027 US Banking and FATCA Friction Index | https://pastcustoms.com/research/us-banking-fatca-friction-2027 | 113 countries | `exports/us-banking-fatca-friction-2027.csv`, `.json` |
| 2027 Relocation Paperwork and Apostille Friction Index | https://pastcustoms.com/research/relocation-paperwork-apostille-2027 | 113 countries | `exports/relocation-paperwork-apostille-2027.csv`, `.json` |
| 2027 Expat Family and International School Cost Index | https://pastcustoms.com/research/expat-family-school-costs-2027 | 113 countries (111 with family-of-4 cost figures; Monaco and Taiwan null) | `exports/expat-family-school-costs-2027.csv`, `.json` |
| 2027 US Pet Import and Quarantine Matrix | https://pastcustoms.com/research/pet-import-quarantine-2027 | 113 countries | `exports/pet-import-quarantine-2027.csv`, `.json` |

`exports/all-countries-2027.json` combines the headline fields of every study (113 country records). `data/countries/<slug>.json` holds the combined per-country record across the nine detail datasets (one file per country, 113 files). `schema/country-data.schema.json` describes that record. `data/` carries the same ten study files as `exports/`.

**Coverage footnote (World Bank price level):** The World Bank publishes no household Price Level Index (PLI) for Monaco or Taiwan. Both are included in all ten studies with verified statutory tax, visa, citizenship, healthcare, FATCA, apostille, school tuition, and pet-import data. Their PLI-derived living cost fields (Affordability Index rank and budgets, Social Security cost and surplus figures, and the Family-of-4 baseline) are explicitly `null` or unranked. That leaves 111 PLI-rated countries and 2 unrated, for 113 in total.

## Layout

```
CITATION.cff                 Citation metadata (GitHub and Zenodo read this)
LICENSE                      CC BY 4.0
README.md
countries.json               Registry of the 113 countries (slug, name, ISO2, region, hub URL)
schema/country-data.schema.json
data/countries.json          Same registry
data/countries/*.json        Combined per-country records (113 files)
data/*.csv, data/*.json      Ten study files plus all-countries-2027.json (113 rows each)
exports/*.csv, exports/*.json  Flat exports per study plus all-countries-2027.json and research-hub-stats.json (113 rows each)
exports/research-cards/      SVG data cards (113 country snapshots, 10 study cards, 3 badges), CSS and JS
exports/research/            Embed and changelog pages
scripts/                     Build and update scripts for the exports, cards, and country fact sheets
```

## License

CC BY 4.0. See `LICENSE`. You may share and adapt the data, including commercially, with attribution.

## How to cite

Bullard, V. (2026). Past Customs Open Data and Research. Past Customs: The Professional Expat. https://pastcustoms.com/research

This GitHub repository (`main`) is the current 113-country dataset. The Zenodo archive is a dated snapshot and is behind it:

- Zenodo version v2027.1 (published December 20, 2026) archives 37 countries and 10 datasets. A newer Zenodo version covering all 113 countries has not been published yet.
- Version DOI (v2027.1): [10.5281/zenodo.25455776](https://doi.org/10.5281/zenodo.25455776)
- Concept DOI (all versions, always resolves to the latest version): [10.5281/zenodo.25455775](https://doi.org/10.5281/zenodo.25455775)
- Zenodo record: https://zenodo.org/records/25455776
- GitHub release: https://github.com/vaughnbullard/pastcustoms-open-data/releases/tag/v2027.1

To cite the 113-country data on `main`, cite the repository and the access date. To cite the archived snapshot:

Bullard, V. (2026). Past Customs Open Data and Research (v2027.1) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25455776
