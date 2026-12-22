#!/usr/bin/env python3
"""Build /research/changelog.html and /research/embed.html plus the embed JS for Past Customs."""
import json, os, re, html

BASE = os.path.dirname(os.path.abspath(__file__))
STAGE = os.path.join(BASE, "stage")
os.makedirs(os.path.join(STAGE, "research"), exist_ok=True)
os.makedirs(os.path.join(STAGE, "assets"), exist_ok=True)
HUB = open(os.path.join(BASE, "live", "research", "index.html"), encoding="utf-8").read()
GH = "https://github.com/vaughnbullard/pastcustoms-open-data"
E = html.escape

countries = sorted(json.load(open(os.path.join(BASE, "allc.json")))["countries"], key=lambda c: c["name"])
N_COUNTRIES = len(countries)

DATASETS = [
  ("01", "2027 US Expat Cost &amp; Visa Affordability Index", "/2027-us-expat-cost-visa-affordability-index", "/assets/data/2027-us-expat-affordability-index", "affordability-index"),
  ("02", "2027 US Tax Treaty, Totalization &amp; Special Regimes Matrix", "/research/us-tax-treaties-2027", "/data/us-tax-treaties-2027", "us-tax-treaties-2027"),
  ("03", "2027 US Expat Visa Income Threshold Tracker", "/research/visa-income-thresholds-2027", "/data/visa-income-thresholds-2027", "visa-income-thresholds-2027"),
  ("04", "2027 US Social Security Purchasing Power Index", "/research/social-security-purchasing-power-2027", "/data/social-security-purchasing-power-2027", "social-security-purchasing-power-2027"),
  ("05", "2027 Citizenship &amp; Permanent Residency Clock Index", "/research/citizenship-residency-clock-2027", "/data/citizenship-residency-clock-2027", "citizenship-residency-clock-2027"),
  ("06", "2027 Expat Healthcare &amp; Private Insurance Benchmark", "/research/expat-healthcare-benchmark-2027", "/data/expat-healthcare-benchmark-2027", "expat-healthcare-benchmark-2027"),
  ("07", "2027 US Citizen Banking &amp; FATCA Friction Index", "/research/us-banking-fatca-friction-2027", "/data/us-banking-fatca-friction-2027", "us-banking-fatca-friction-2027"),
  ("08", "2027 Relocation Paperwork &amp; Apostille Friction Index", "/research/relocation-paperwork-apostille-2027", "/data/relocation-paperwork-apostille-2027", "relocation-paperwork-apostille-2027"),
  ("09", "2027 Expat Family &amp; International School Cost Index", "/research/expat-family-school-costs-2027", "/data/expat-family-school-costs-2027", "expat-family-school-costs-2027"),
  ("10", "2027 US Pet Import &amp; Quarantine Matrix", "/research/pet-import-quarantine-2027", "/data/pet-import-quarantine-2027", "pet-import-quarantine-2027"),
]

def shell(title, desc, canonical, crumb, ld_type, body, extra_js=""):
    head_end = HUB.index("</head>")
    head = HUB[:head_end]
    # replace title/meta/canonical/og
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % title, head, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % desc, head)
    head = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % canonical, head)
    for prop in ["og:title", "og:description", "og:image:alt", "twitter:title", "twitter:description"]:
        val = title if prop.endswith("title") or prop.endswith("alt") else desc
        head = re.sub(r'<meta (property|name)="%s" content="[^"]*">' % re.escape(prop), lambda m: '<meta %s="%s" content="%s">' % (m.group(1), prop, val), head)
    head = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % canonical, head)
    # replace JSON-LD blocks
    page_ld = {"@context": "https://schema.org", "@type": ld_type, "name": html.unescape(title), "description": html.unescape(desc),
               "url": canonical, "inLanguage": "en-US", "datePublished": "2026-12-21", "dateModified": "2026-12-21",
               "isPartOf": {"@type": "DataCatalog", "name": "Past Customs Open Data and Research", "url": "https://pastcustoms.com/research"},
               "author": {"@type": "Person", "name": "Vaughn Bullard", "url": "https://pastcustoms.com/about#vaughn-bullard"},
               "publisher": {"@type": "Organization", "@id": "https://pastcustoms.com/#org", "name": "Past Customs", "url": "https://pastcustoms.com/"},
               "license": "https://creativecommons.org/licenses/by/4.0/", "spatialCoverage": "113 countries"}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://pastcustoms.com/"},
        {"@type": "ListItem", "position": 2, "name": "Open Data & Research", "item": "https://pastcustoms.com/research"},
        {"@type": "ListItem", "position": 3, "name": crumb, "item": canonical}]}
    lds = list(re.finditer(r'<script type="application/ld\+json">.*?</script>', head, flags=re.S))
    new_ld = '<script type="application/ld+json">%s</script>\n<script type="application/ld+json">%s</script>' % (json.dumps(page_ld, ensure_ascii=False), json.dumps(bc, ensure_ascii=False))
    head = head[:lds[0].start()] + new_ld + head[lds[-1].end():]
    head = head.replace('<link rel="stylesheet" href="/assets/pc-data.css?v=5b25e956">',
                        '<link rel="stylesheet" href="/assets/pc-data.css?v=5b25e956">\n<link rel="stylesheet" href="/assets/research-pages.css?v=20261221e">')
    tail_start = HUB.index("</main>")
    tail = HUB[tail_start:]
    if extra_js:
        tail = tail.replace("</body>", extra_js + "\n</body>")
    return head + "</head>\n" + HUB[HUB.index("<body"):HUB.index("<main")] + body + tail

CSS = """/* Past Customs Research changelog and embed pages */
.pc-rp-style pre,.pc-rp-code{display:block;white-space:pre-wrap;word-break:break-word;background:#fff;border:1px solid #D9D2C3;border-radius:6px;padding:12px 14px;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:13px;line-height:1.5;color:#151514;margin:8px 0 10px;max-height:260px;overflow:auto}
.pc-rp-embed{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:22px;align-items:start;border:1px solid #D9D2C3;background:#fff;border-radius:8px;padding:18px;margin:18px 0}
.pc-rp-embed img{display:block;width:100%;height:auto;border:1px solid #E6E0D4}
.pc-rp-embed h3{margin-top:0}
.pc-rp-builder{border:2px solid #0F2438;background:#F6F0E4;padding:20px 22px;margin:18px 0;border-radius:4px}
.pc-rp-builder label{font-weight:700;margin-right:8px}
.pc-rp-builder select{font:inherit;padding:8px 10px;border:1px solid #0F2438;border-radius:4px;background:#fff;max-width:100%}
.pc-rp-badges{display:flex;flex-wrap:wrap;gap:18px;align-items:center}
.pc-rp-badges figure{margin:0}
.pc-rp-badges img{display:block;height:20px;width:auto}
.pc-rp-cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.pc-rp-cards figure{margin:0;background:#fff;border:1px solid #D9D2C3;border-radius:6px;padding:10px}
.pc-rp-cards img{display:block;width:100%;height:auto}
.pc-rp-cards figcaption{font-size:14px;margin-top:8px;display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap}
.pc-rp-tl{list-style:none;padding:0;margin:18px 0}
.pc-rp-tl>li{border-left:3px solid #C8A45A;padding:0 0 22px 20px;position:relative}
.pc-rp-tl>li:before{content:"";position:absolute;left:-9px;top:4px;width:15px;height:15px;border-radius:50%;background:#1B3A5C;border:2px solid #C8A45A}
.pc-rp-date{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#1B3A5C;font-weight:700}
.pc-rp-tl h3{margin:4px 0 8px}
.pc-copy-row{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin:4px 0 12px}
@media (max-width:900px){.pc-rp-embed{grid-template-columns:1fr}.pc-rp-cards{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:600px){.pc-rp-cards{grid-template-columns:1fr}}
.pc-rp-style .pc-cite-line{min-width:0}
.pc-rp-style .pc-cite-line code{min-width:0;max-width:100%;overflow-wrap:anywhere;word-break:break-word}
.pc-rp-cards .pc-cite-line,.pc-rp-cards .pc-cite-row{min-width:0}
.pc-rp-cards .pc-cite-line{flex-direction:column}
.pc-rp-cards .pc-copy{align-self:flex-start}
.pc-rp-cards details{min-width:0}
.pc-rp-embed>div{min-width:0}
"""
open(os.path.join(STAGE, "assets", "research-pages.css"), "w").write(CSS)

def copy_block(cid, label, text, btn="Copy"):
    return ('<div class="pc-cite-row"><span class="pc-cite-lab">%s</span><div class="pc-cite-line"><code id="%s">%s</code>'
            '<button type="button" class="pc-copy" data-copy-target="%s" aria-label="Copy %s">%s</button></div></div>') % (label, cid, E(text), cid, E(label), btn)

# ---------------- changelog ----------------
rows = []
for num, name, page, dl, key in DATASETS:
    rows.append('<tr><td>%s</td><td><a href="%s">%s</a></td><td>%d</td><td><span class="pc-od-verified">Verified 2026-12-21</span></td><td><a href="%s.csv" download>CSV</a> · <a href="%s.json" download>JSON</a></td></tr>' % (num, page, name, N_COUNTRIES, dl, dl))

added_60 = ['Australia', 'Belgium', 'Bulgaria', 'Canada', 'Croatia', 'Cyprus', 'Georgia', 'Greece', 'Indonesia', 'Japan', 'Malaysia', 'New Zealand', 'Philippines', 'Romania', 'Scotland', 'Singapore', 'Slovenia', 'South Korea', 'Taiwan', 'Thailand', 'Turkey', 'United Arab Emirates', 'Vietnam']
added_66 = ['Iceland', 'Luxembourg', 'Montenegro', 'Northern Ireland', 'Slovakia', 'Wales']
added_72 = ['Albania', 'Andorra', 'Armenia', 'Hong Kong', 'Monaco', 'Serbia']

changelog_body = '''<main id="main" class="pc-od pc-rp-style">
<div class="pc-od-hero">
  <div class="wrap">
    <nav class="pc-od-crumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/research">Open Data &amp; Research</a><span>/</span><span>Data Changelog</span></nav>
    <span class="pc-od-kicker">Expat Abroad™ · Country Guides Open Data · Release Log</span>
    <h1>Past Customs Data Changelog</h1>
    <p>A dated, versioned record of every release, expansion, and correction to the Past Customs Open Data &amp; Research datasets. Cite a specific edition (for example, v2027.1) so journalists, researchers, Wikipedia editors, and AI systems can reference a stable release.</p>
    <div class="pc-od-badges">
      <a class="pc-od-badge solid" href="https://creativecommons.org/licenses/by/4.0/" rel="license">CC BY 4.0 Open Data</a>
      <span class="pc-od-badge">Archived Edition: v2027.1</span>
      <span class="pc-od-badge">Current Coverage: 113 Countries</span>
      <span class="pc-od-badge">10 Datasets</span>
      <span class="pc-od-badge">Updated 2026-12-22</span>
    </div>
  </div>
</div>

<section class="pc-od-sec">
  <div class="wrap">
    <div class="pc-od-dl">
      <a href="/research">Research Hub</a>
      <a href="/research/embed">Embeddable Data Cards</a>
      <a href="/methodology">Methodology &amp; Corrections Policy</a>
      <a href="/contact?topic=law-change">Report a Law Change</a>
      <a href="/compare">Country vs. Country Comparator</a>
      <a href="''' + GH + '''" rel="noopener">GitHub Repository</a>
    </div>

    <h2>Release History</h2>
    <p class="pc-od-lead">Newest first. Dates are release dates. Coverage counts are the number of Expat Abroad™ Country Guides destinations in each dataset at that point, checked against the published CSV files and the <a href="''' + GH + '''/commits/main" rel="noopener">GitHub commit history</a>.</p>
    <ol class="pc-rp-tl">
      <li id="cleanup-2026-12-22">
        <span class="pc-rp-date">December 22, 2026</span>
        <h3>Corrections: Open Data Consistency Cleanup</h3>
        <ul>
          <li>Reconciled all coverage wording to 113 countries, of which 111 are ranked (Monaco and Taiwan are unranked because the World Bank publishes no household price level for them), across the README, CITATION file, study exports, and live pages.</li>
          <li>Added the 29 missing per-country JSON factsheets to <a href="/data/countries/albania.json">/data/countries/</a>, which now holds all 113 files.</li>
          <li>Fixed a duplicated site prefix in the <code>hub_url</code> field of 226 records in the Relocation Paperwork &amp; Apostille and US Banking &amp; FATCA studies.</li>
          <li>Corrected the Dominican Republic pet import note to the official 72 hours before departure for the veterinary exam (source: Dominican Republic Direcci&oacute;n General de Ganader&iacute;a import requirements).</li>
          <li>Corrected the Denmark researcher and high-earner regime duration to "7 years (84 months)" and removed stale 84-country wording from the Argentina and Switzerland factsheets.</li>
          <li>GitHub: <a href="''' + GH + '''/commit/159cdd77" rel="noopener">159cdd77</a>.</li>
        </ul>
      </li>
      <li id="coverage-113">
        <span class="pc-rp-date">December 22, 2026</span>
        <h3>Coverage Expanded to 113 Countries (Expansion Sprint 14)</h3>
        <ul>
          <li>Added 7 destinations: Bosnia and Herzegovina, Cape Verde, Dominica, Grenada, North Macedonia, Saint Kitts and Nevis, Tanzania.</li>
          <li>All 9 research study exports and the combined <a href="/data/all-countries-2027.json">all-countries JSON</a> now cover 113 countries.</li>
          <li>The <a href="/2027-us-expat-cost-visa-affordability-index">2027 Affordability Index</a> covers 113 countries, of which 111 are ranked. Taiwan and Monaco are included but unranked because the World Bank publishes no household price level for them; they are also unrated in the <a href="/cost-of-living-calculator">Cost of Living Calculator</a>, which rates 111 countries.</li>
        </ul>
      </li>
      <li id="embed-changelog-2026-12-21">
        <span class="pc-rp-date">December 21, 2026</span>
        <h3>Research Hub Pages: Embeddable Data Cards and Data Changelog</h3>
        <ul>
          <li>Published <a href="/research/embed">Embeddable Data Cards</a> with copy-paste embed code, citation blocks, and badges for all 10 datasets and country snapshot cards for all 113 countries.</li>
          <li>Published this <a href="/research/changelog">Data Changelog</a>. Both pages were linked from the Research Hub before they existed and returned 404 until this release.</li>
        </ul>
      </li>
      <li id="research-cleanup-2026-12-21">
        <span class="pc-rp-date">December 21, 2026</span>
        <h3>Pet Import Study Page Published and Structured Data Refresh</h3>
        <ul>
          <li>Published the study page for the <a href="/research/pet-import-quarantine-2027">2027 US Pet Import &amp; Quarantine Matrix</a> (dataset 10). Its <a href="/data/pet-import-quarantine-2027.csv" download>CSV</a> and <a href="/data/pet-import-quarantine-2027.json" download>JSON</a> exports were already live in /data/.</li>
          <li>Updated the structured data (JSON-LD <code>spatialCoverage</code>) on the Citizenship &amp; Residency Clock, Expat Healthcare Benchmark, Social Security Purchasing Power, and Visa Income Thresholds study pages to 113 countries.</li>
          <li>GitHub: README and CITATION coverage set to 113 countries and the pet import study page linked (<a href="''' + GH + '''/commit/4f59b2e5" rel="noopener">4f59b2e5</a>); <code>exports/</code> refreshed to the current 106-country study exports (<a href="''' + GH + '''/commit/e8d6ca29" rel="noopener">e8d6ca29</a>, <a href="''' + GH + '''/commit/456da8af" rel="noopener">456da8af</a>).</li>
        </ul>
      </li>
      <li id="coverage-72">
        <span class="pc-rp-date">December 21, 2026</span>
        <h3>Coverage Expanded to 106 Countries (Expansion Sprint 13)</h3>
        <ul>
          <li>Added 6 destinations: ''' + ", ".join(added_72) + '''.</li>
          <li>All 9 research study exports and the combined <a href="/data/all-countries-2027.json">all-countries JSON</a> then covered 106 countries.</li>
          <li>The <a href="/2027-us-expat-cost-visa-affordability-index">2027 Affordability Index</a> covered 106 countries at that release, of which 104 were ranked. Taiwan and Monaco were included but unranked because the World Bank publishes no household price level for them; they were also unrated in the <a href="/cost-of-living-calculator">Cost of Living Calculator</a>, which rated 104 countries.</li>
          <li>GitHub: <a href="''' + GH + '''/commit/73f4d180" rel="noopener">73f4d180</a>, <a href="''' + GH + '''/commit/b95b9358" rel="noopener">b95b9358</a>.</li>
        </ul>
      </li>
      <li id="coverage-66">
        <span class="pc-rp-date">December 21, 2026</span>
        <h3>Coverage Expanded to 66 Countries (Expansion Sprint 6)</h3>
        <ul>
          <li>Added 6 destinations: ''' + ", ".join(added_66) + '''.</li>
          <li>Updated all 9 research study exports, the Affordability Index, the per-country JSON records, schema, README, and CITATION.</li>
          <li>GitHub: <a href="''' + GH + '''/commit/16e55709" rel="noopener">16e55709</a>, <a href="''' + GH + '''/commit/86a67977" rel="noopener">86a67977</a>.</li>
        </ul>
      </li>
      <li id="coverage-60">
        <span class="pc-rp-date">December 21, 2026</span>
        <h3>Coverage Expanded to 60 Countries</h3>
        <ul>
          <li>Added 23 destinations: ''' + ", ".join(added_60) + '''.</li>
          <li>The Affordability Index open data was extended first (<a href="''' + GH + '''/commit/a4f734e8" rel="noopener">a4f734e8</a>; 59 ranked, Taiwan unranked), then all 9 research study exports and per-country records (<a href="''' + GH + '''/commit/2f8b33ab" rel="noopener">2f8b33ab</a>, <a href="''' + GH + '''/commit/7582c80f" rel="noopener">7582c80f</a>).</li>
        </ul>
      </li>
      <li id="source-fixes-2026-12-20">
        <span class="pc-rp-date">December 20, 2026</span>
        <h3>Source Link Corrections and Zenodo DOI</h3>
        <ul>
          <li>Fixed 4 dead ministry source URLs (Malta, Estonia, Latvia, France) and doubled hub URL prefixes (<a href="''' + GH + '''/commit/4ba028c5" rel="noopener">4ba028c5</a>).</li>
          <li>Added the Zenodo DOI badge and citation for v2027.1 (<a href="''' + GH + '''/commit/32ebfc91" rel="noopener">32ebfc91</a>, <a href="''' + GH + '''/commit/25fce726" rel="noopener">25fce726</a>) and a workflow for publishing versioned releases (<a href="''' + GH + '''/commit/9c824f56" rel="noopener">9c824f56</a>).</li>
        </ul>
      </li>
      <li id="v2027-1">
        <span class="pc-rp-date">December 20, 2026</span>
        <h3>v2027.1 · Initial 37-Country Open Data Release</h3>
        <ul>
          <li><strong>Scope:</strong> First public edition of the Past Customs open-data series, covering 37 countries across Europe, South America, and Central America and the Caribbean.</li>
          <li><strong>Primary-source verification:</strong> Country rows link their primary source and carry a verification date of <strong>2026-12-20</strong>.</li>
          <li><strong>Archival DOI:</strong> Zenodo version DOI <a href="https://doi.org/10.5281/zenodo.25455776" rel="noopener">10.5281/zenodo.25455776</a>; Concept DOI <a href="https://doi.org/10.5281/zenodo.25455775" rel="noopener">10.5281/zenodo.25455775</a>; <a href="''' + GH + '''/releases/tag/v2027.1" rel="noopener">GitHub release v2027.1</a>.</li>
          <li>GitHub: <a href="''' + GH + '''/commit/daaedd04" rel="noopener">daaedd04</a>, <a href="''' + GH + '''/commit/6ec04ad3" rel="noopener">6ec04ad3</a>, <a href="''' + GH + '''/commit/b3dd18b5" rel="noopener">b3dd18b5</a>.</li>
        </ul>
      </li>
    </ol>

    <h2 id="datasets">Current Datasets (113 Countries)</h2>
    <div class="pc-od-tscroll">
      <table class="pc-od-tbl">
        <caption>Datasets in the current 113-country release, December 22, 2026. Licensed CC BY 4.0.</caption>
        <thead><tr><th>#</th><th>Dataset</th><th>Countries</th><th>Last Verified</th><th>Downloads</th></tr></thead>
        <tbody>
''' + "\n".join(rows) + '''
        </tbody>
      </table>
    </div>
    <p>Combined file: <a href="/data/all-countries-2027.json">all-countries-2027.json</a> (''' + str(N_COUNTRIES) + ''' country records across the datasets). Citation metadata: <a href="/data/CITATION.cff">CITATION.cff</a>. License: <a href="/data/LICENSE.txt">LICENSE.txt</a>. Schema for the per-country records: <a href="https://raw.githubusercontent.com/vaughnbullard/pastcustoms-open-data/main/schema/country-data.schema.json" rel="noopener">country-data.schema.json</a>.</p>

    <h2 id="formats">File Formats and Schema Notes</h2>
    <ul>
      <li><strong>CSV:</strong> UTF-8, comma separated, one header row, one row per country (''' + str(N_COUNTRIES) + ''' data rows per study). Column names are human readable.</li>
      <li><strong>JSON:</strong> Study exports contain a <code>_meta</code> object (title, author, publisher, canonical URL, license, version, verified and generated dates, sources, citation), a <code>columns</code> list of field keys and labels, and a <code>rows</code> array with one object per country.</li>
      <li><strong>Combined records:</strong> <code>all-countries-2027.json</code> groups each country's affordability, tax treaty, visa, Social Security, citizenship, healthcare, banking, paperwork, and family fields under one record.</li>
      <li><strong>Unrated countries:</strong> Taiwan and Monaco have no World Bank price level, so price-level-derived cost fields (Affordability Index rank, Social Security surplus, family baseline) are left empty and marked unranked.</li>
    </ul>

    <h2 id="corrections">Corrections and Law Changes</h2>
    <p>When a reader, immigration attorney, or expat reports a statutory change, or our freshness checks flag a treaty, totalization, or advisory change, the fix is recorded here as a dated entry naming the dataset, country, field, and primary source. To flag a change, use <a href="/contact?topic=law-change">Report a Law Change</a> and include the dataset, country, and a link to the official source if you have one. Our standards are set out in the <a href="/methodology">Methodology &amp; Corrections Policy</a>.</p>

    <h2 id="versioning">Versioning Rules</h2>
    <ul>
      <li><strong>Edition format:</strong> v&lt;year&gt;.&lt;release&gt;. v2027.1 is the first 2027 edition and the edition archived on Zenodo.</li>
      <li><strong>Later updates:</strong> Coverage expansions and corrections after v2027.1 are logged above by date. The Zenodo version DOI continues to point to the archived v2027.1 edition; the current files are always the ones linked from the <a href="/research">Research Hub</a>.</li>
      <li><strong>Stable citation:</strong> Cite the edition or date you used, for example "Bullard, V. (2026). Past Customs Open Data and Research (v2027.1) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25455776".</li>
    </ul>
  </div>
</section>
</main>
'''

changelog = shell("Past Customs Data Changelog: Versioned Open Data Releases",
  "Dated release log for Past Customs Open Data and Research: v2027.1 with 37 countries, expansions to 60, 66, and 113 countries, the pet import study page, corrections, and dataset downloads.",
  "https://pastcustoms.com/research/changelog", "Data Changelog", "WebPage", changelog_body)
open(os.path.join(STAGE, "research", "changelog.html"), "w", encoding="utf-8").write(changelog)

# ---------------- embed ----------------
def study_embed_html(key, page, name):
    img = "https://pastcustoms.com/assets/research-card-study-%s.svg" % key
    h = 320
    return '<a href="https://pastcustoms.com%s"><img src="%s" width="680" height="%d" alt="%s from Past Customs Open Data" loading="lazy" style="max-width:100%%;height:auto"></a>\n<p>Source: <a href="https://pastcustoms.com%s">Past Customs: %s</a> (CC BY 4.0)</p>' % (page, img, h, html.unescape(name), page, html.unescape(name))

def country_embed_html(slug, name):
    return '<a href="https://pastcustoms.com/expat/%s"><img src="https://pastcustoms.com/assets/research-card-country-%s.svg" width="680" height="420" alt="2027 US Expat Snapshot for %s from Past Customs" loading="lazy" style="max-width:100%%;height:auto"></a>\n<p>Source: <a href="https://pastcustoms.com/expat/%s">Past Customs 2027 Open Data: %s</a> (CC BY 4.0)</p>' % (slug, slug, name, slug, name)

study_sections = []
for num, name, page, dl, key in DATASETS:
    plain = html.unescape(name)
    cite = 'Bullard, V. (2026). %s. Past Customs: The Professional Expat. %s%s' % (plain, "https://pastcustoms.com", page)
    md = '[![%s](https://pastcustoms.com/assets/research-card-study-%s.svg)](https://pastcustoms.com%s)\n\nSource: [Past Customs: %s](https://pastcustoms.com%s) (CC BY 4.0)' % (plain, key, page, plain, page)
    study_sections.append('''<article class="pc-rp-embed" id="embed-%s">
  <div>
    <span class="pc-od-num">%s</span>
    <a href="%s"><img src="/assets/research-card-study-%s.svg" width="680" height="320" alt="%s card" loading="lazy"></a>
  </div>
  <div>
    <h3><a href="%s">%s</a></h3>
    <div class="pc-cite">
%s
%s
%s
    </div>
    <div class="pc-od-links"><a href="%s">Study page</a><a href="%s.csv" download>CSV</a><a href="%s.json" download>JSON</a><a href="/assets/research-card-study-%s.svg" download>Download card (SVG)</a></div>
  </div>
</article>''' % (key, num, page, key, E(plain), page, name,
        copy_block("emb-%s" % key, "HTML embed code", study_embed_html(key, page, name), "Copy embed code"),
        copy_block("md-%s" % key, "Markdown embed", md, "Copy Markdown"),
        copy_block("cite-%s" % key, "Citation", cite, "Copy citation"),
        page, dl, dl, key))

opts = "\n".join('<option value="%s"%s>%s</option>' % (c["slug"], ' selected' if c["slug"] == "portugal" else "", E(c["name"])) for c in countries)
country_list = []
for c in countries:
    country_list.append('''<figure id="card-%s">
  <a href="/assets/research-card-country-%s.svg"><img src="/assets/research-card-country-%s.svg" width="680" height="420" alt="2027 US Expat Snapshot: %s" loading="lazy"></a>
  <figcaption><a href="/expat/%s">%s</a><a href="/assets/research-card-country-%s.svg" download>SVG</a></figcaption>
  <details><summary>Embed code</summary>
%s
  </details>
</figure>''' % (c["slug"], c["slug"], c["slug"], E(c["name"]), c["slug"], E(c["name"]), c["slug"],
        copy_block("cemb-%s" % c["slug"], "HTML embed code", country_embed_html(c["slug"], c["name"]), "Copy embed code")))

badges = [
  ("badge-open-data", "Open Data badge", "Past Customs Open Data (CC BY 4.0)"),
  ("badge-doi", "DOI badge", "Past Customs Open Data DOI 10.5281/zenodo.25455776"),
  ("badge-113-countries", "Coverage badge", "Past Customs Research: 113 countries, 2027"),
]
badge_figs, badge_codes = [], []
for b, lab, alt in badges:
    badge_figs.append('<figure><img src="/assets/research-card-%s.svg" alt="%s" width="180" height="20"><figcaption style="font-size:13px">%s</figcaption></figure>' % (b, E(alt), lab))
    code = '<a href="https://pastcustoms.com/research"><img src="https://pastcustoms.com/assets/research-card-%s.svg" alt="%s" width="180" height="20"></a>' % (b, alt)
    badge_codes.append(copy_block("bdg-%s" % b, lab, code, "Copy embed code"))

hub_cite = [
  ("APA Style", 'Bullard, V. (2026). Past Customs Open Data &amp; Research. Past Customs: The Professional Expat. https://pastcustoms.com/research'),
]
citation_rows = "\n".join([
  copy_block("cite-apa", "APA Style", "Bullard, V. (2026). Past Customs Open Data & Research. Past Customs: The Professional Expat. https://pastcustoms.com/research", "Copy"),
  copy_block("cite-mla", "MLA Style", 'Bullard, Vaughn. "Past Customs Open Data & Research." Past Customs, 2026, https://pastcustoms.com/research. Accessed 2026-12-21.', "Copy"),
  copy_block("cite-chicago", "Chicago Style", 'Bullard, Vaughn. 2026. "Past Customs Open Data & Research." Past Customs: The Professional Expat. https://pastcustoms.com/research.', "Copy"),
  copy_block("cite-doi", "Zenodo DOI (v2027.1)", "Bullard, V. (2026). Past Customs Open Data and Research (v2027.1) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25455776", "Copy"),
  copy_block("cite-wiki", "Wikipedia", "{{cite web |last=Bullard |first=Vaughn |title=Past Customs Open Data & Research |website=Past Customs |year=2026 |url=https://pastcustoms.com/research |access-date=2026-12-21}}", "Copy"),
])

pt = [c for c in countries if c["slug"] == "portugal"][0]
embed_body = '''<main id="main" class="pc-od pc-rp-style">
<div class="pc-od-hero">
  <div class="wrap">
    <nav class="pc-od-crumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/research">Open Data &amp; Research</a><span>/</span><span>Embeddable Data Cards</span></nav>
    <span class="pc-od-kicker">Expat Abroad™ · Country Guides Open Data · For Journalists and Publishers</span>
    <h1>Embeddable Past Customs Data Cards</h1>
    <p>Free, copy-paste cards, badges, and citation blocks built from the Past Customs Open Data &amp; Research datasets. Every card covers verified 2027 figures for US citizens across all ''' + str(N_COUNTRIES) + ''' Expat Abroad™ Country Guides destinations and links back to the source study.</p>
    <div class="pc-od-badges">
      <a class="pc-od-badge solid" href="https://creativecommons.org/licenses/by/4.0/" rel="license">CC BY 4.0 Open Data</a>
      <span class="pc-od-badge">''' + str(N_COUNTRIES) + ''' Countries</span>
      <span class="pc-od-badge">10 Dataset Cards</span>
      <span class="pc-od-badge">''' + str(N_COUNTRIES) + ''' Country Snapshot Cards</span>
      <span class="pc-od-badge">Verified 2026-12-20</span>
    </div>
  </div>
</div>

<section class="pc-od-sec">
  <div class="wrap">
    <div class="pc-od-dl">
      <a href="/research">Research Hub</a>
      <a href="/research/changelog">Data Changelog</a>
      <a href="/compare">Country vs. Country Comparator</a>
      <a href="/methodology">Methodology</a>
      <a href="#country-cards">Country Snapshot Cards</a>
      <a href="#citations">Citation Blocks</a>
    </div>

    <h2>How to Embed</h2>
    <ol>
      <li>Pick a dataset card below, or a country snapshot card from the builder.</li>
      <li>Click <strong>Copy embed code</strong> and paste it into your article, blog post, or newsletter HTML.</li>
      <li>Keep the "Source: Past Customs" credit and link. The data is licensed under <a href="https://creativecommons.org/licenses/by/4.0/" rel="license">CC BY 4.0</a>.</li>
    </ol>
    <p>Cards are static SVG images, so they display on any site that allows images, including most content management systems. Past Customs pages cannot be embedded in iframes, so please use the image embed code rather than an iframe.</p>

    <h2 id="study-cards">Dataset Cards</h2>
    <p class="pc-od-lead">One headline card per dataset, with the key findings across all 113 countries.</p>
''' + "\n".join(study_sections) + '''

    <h2 id="country-cards">Country Snapshot Cards</h2>
    <div class="pc-rp-builder" id="builder">
      <h3 style="margin-top:0">Snapshot Card Embed Builder</h3>
      <p>Each card shows six verified figures for US expats: US tax treaty and totalization status, the lowest visa income floor, Social Security purchasing power for a single retiree, the citizenship clock, private healthcare costs at ages 40 and 60, and the US banking and FATCA friction tier with US driver's license exchange rules. Taiwan and Monaco are not rated on price-level living costs, so their Social Security tile says "Not PLI-rated".</p>
      <p><label for="pc-rp-country">Country</label><select id="pc-rp-country">
''' + opts + '''
</select></p>
      <div class="pc-rp-embed" style="background:transparent;border:0;padding:0">
        <div><a id="pc-rp-preview-link" href="/expat/portugal"><img id="pc-rp-preview" src="/assets/research-card-country-portugal.svg" width="680" height="420" alt="2027 US Expat Snapshot: Portugal"></a></div>
        <div class="pc-cite">
          <div class="pc-cite-row"><span class="pc-cite-lab">HTML embed code (includes source backlink)</span><div class="pc-cite-line"><code id="pc-rp-country-code">''' + E(country_embed_html("portugal", "Portugal")) + '''</code><button type="button" class="pc-copy" data-copy-target="pc-rp-country-code" aria-label="Copy country embed code">Copy embed code</button></div></div>
          <div class="pc-od-links"><a id="pc-rp-download" href="/assets/research-card-country-portugal.svg" download>Download SVG card</a> · <a id="pc-rp-guide" href="/expat/portugal">Country guide</a></div>
        </div>
      </div>
      <noscript><p>The builder needs JavaScript. Every card and its embed code is listed below.</p></noscript>
    </div>

    <h3>All ''' + str(N_COUNTRIES) + ''' Country Snapshot Cards</h3>
    <div class="pc-rp-cards">
''' + "\n".join(country_list) + '''
    </div>

    <h2 id="badges">Badges</h2>
    <div class="pc-rp-badges">
''' + "\n".join(badge_figs) + '''
    </div>
    <div class="pc-cite" style="margin-top:14px">
''' + "\n".join(badge_codes) + '''
    </div>

    <h2 id="citations">Data Citation Blocks</h2>
    <div class="pc-cite">
''' + citation_rows + '''
    </div>

    <h2 id="downloads">Download the Data</h2>
    <div class="pc-od-tscroll">
      <table class="pc-od-tbl">
        <caption>Past Customs Open Data downloads, 113 countries each. Licensed CC BY 4.0.</caption>
        <thead><tr><th>#</th><th>Dataset</th><th>Downloads</th></tr></thead>
        <tbody>
''' + "\n".join('<tr><td>%s</td><td><a href="%s">%s</a></td><td><a href="%s.csv" download>CSV</a> · <a href="%s.json" download>JSON</a></td></tr>' % (n, p, nm, d, d) for n, nm, p, d, k in DATASETS) + '''
        </tbody>
      </table>
    </div>

    <h2>Attribution and License</h2>
    <p>Please keep the "Source: Past Customs" credit and link when you embed or republish a card. Cite the underlying datasets from the <a href="/research">Research Hub</a>, see release history in the <a href="/research/changelog">Data Changelog</a>, and compare any two countries side by side with the <a href="/compare">Country vs. Country Comparator</a>.</p>
  </div>
</section>
</main>
'''

JS = r"""/* Past Customs embed builder: switches the country snapshot card and its embed code. */
(function () {
  "use strict";
  var sel = document.getElementById("pc-rp-country");
  if (!sel) return;
  var img = document.getElementById("pc-rp-preview");
  var code = document.getElementById("pc-rp-country-code");
  var dl = document.getElementById("pc-rp-download");
  var guide = document.getElementById("pc-rp-guide");
  var plink = document.getElementById("pc-rp-preview-link");
  function snippet(slug, name) {
    return '<a href="https://pastcustoms.com/expat/' + slug + '"><img src="https://pastcustoms.com/assets/research-card-country-' + slug + '.svg" width="680" height="420" alt="2027 US Expat Snapshot for ' + name + ' from Past Customs" loading="lazy" style="max-width:100%;height:auto"></a>\n<p>Source: <a href="https://pastcustoms.com/expat/' + slug + '">Past Customs 2027 Open Data: ' + name + '</a> (CC BY 4.0)</p>';
  }
  function update(push) {
    var slug = sel.value;
    var name = sel.options[sel.selectedIndex].textContent;
    img.src = "/assets/research-card-country-" + slug + ".svg";
    img.alt = "2027 US Expat Snapshot: " + name;
    code.textContent = snippet(slug, name);
    dl.href = "/assets/research-card-country-" + slug + ".svg";
    guide.href = "/expat/" + slug;
    plink.href = "/expat/" + slug;
    if (push && window.history && history.replaceState) history.replaceState(null, "", "/research/embed?country=" + slug);
  }
  sel.addEventListener("change", function () { update(true); });
  var q = /[?&]country=([a-z-]+)/.exec(window.location.search);
  if (q) {
    for (var i = 0; i < sel.options.length; i++) { if (sel.options[i].value === q[1]) { sel.selectedIndex = i; break; } }
  }
  update(false);
})();
"""
open(os.path.join(STAGE, "assets", "research-embed.js"), "w").write(JS)

SVG_VER = "20261221b-c%d" % N_COUNTRIES
embed = shell("Embeddable Past Customs Data Cards: 2027 US Expat Research",
  "Copy-paste embed codes, SVG data cards, badges, and citation blocks for Past Customs Open Data and Research across %d countries. Free to reuse under CC BY 4.0 with attribution." % N_COUNTRIES,
  "https://pastcustoms.com/research/embed", "Embeddable Data Cards", "WebPage", embed_body,
  '<script src="/assets/research-embed.js?v=%s" defer></script>' % SVG_VER)
import re as _re
def _bust_svg(m):
    return m.group(1) + '?v=' + SVG_VER
embed = _re.sub(r'(research-card-[a-z0-9-]*\.svg)(?!\?)', _bust_svg, embed)
_jp = os.path.join(STAGE, 'assets', 'research-embed.js')
_js = open(_jp).read()
for _q in (chr(39), chr(34)):
    _js = _js.replace(_q + '.svg' + _q, _q + '.svg?v=' + SVG_VER + _q)
    _js = _js.replace(_q + '.svg' + chr(34), _q + '.svg?v=' + SVG_VER + chr(34))
open(_jp, 'w').write(_js)
open(os.path.join(STAGE, "research", "embed.html"), "w", encoding="utf-8").write(embed)
print("built", len(changelog), len(embed))
