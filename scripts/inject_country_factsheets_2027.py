#!/usr/bin/env python3
"""Sprint 16 (Dec 20, 2026): inject the citable "2027 US Expat Fact Sheet" onto the 37
Past Customs country hub pages (/expat/<slug>.html).

- Pulls verified values from data/countries/<slug>.json (8 open datasets).
- Inserts one self-contained <section id="pc-fact-sheet-2027"> immediately before </main>,
  i.e. after every existing tab panel, so the header, tab bar, tab panels, and footer are untouched.
- Idempotent: the block is wrapped in <!-- PC-FACT-SHEET-2027:START/END --> and replaced in place.
- Adds <link /assets/pc-data.css> and <script /assets/pc-cite.js defer> once, if missing.
- No inline scripts, no inline event handlers, no em/en dashes.

Usage:
  python3 inject_country_factsheets_2027.py --dir /path/to/expat [--check]
  (as a build hook) import and call inject_dir(build_output + '/expat')
"""
import argparse, hashlib, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(HERE, "data", "countries")
START = "<!-- PC-FACT-SHEET-2027:START -->"
END = "<!-- PC-FACT-SHEET-2027:END -->"
SITE = "https://pastcustoms.com"
VERIFIED = "Dec 20, 2026"

STUDIES = [
    ("us-tax-treaties-2027", "US Tax Treaties and Totalization 2027"),
    ("visa-income-thresholds-2027", "Visa Income Thresholds 2027"),
    ("social-security-purchasing-power-2027", "Social Security Purchasing Power 2027"),
    ("citizenship-residency-clock-2027", "Citizenship and Residency Clock 2027"),
    ("expat-healthcare-benchmark-2027", "Expat Healthcare Benchmark 2027"),
    ("us-banking-fatca-friction-2027", "US Banking and FATCA Friction 2027"),
    ("relocation-paperwork-apostille-2027", "Relocation Paperwork and Apostille 2027"),
    ("expat-family-school-costs-2027", "Expat Family and International School Costs 2027"),
]

CSS_RULES = """
/* Sprint 16 (Dec 20, 2026): country hub "2027 US Expat Fact Sheet" (.pc-od-factsheet) */
.pc-od-factsheet{padding:40px 0 56px;color:#14293F}
.pc-od-factsheet .pc-od-fs-card{background:#F6F0E4;border:2px solid #0F2438;border-top:6px solid #1B3A5C;box-shadow:0 8px 18px rgba(6,18,32,.22);padding:28px 28px 24px}
.pc-od-fs-head{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:12px 20px;border-bottom:2px solid #0F2438;padding-bottom:16px;margin-bottom:6px}
.pc-od-fs-kicker{font:600 11px/1 var(--sans,Inter,system-ui,sans-serif);letter-spacing:.16em;text-transform:uppercase;color:#B5432F;margin:0 0 8px}
.pc-od-factsheet h2{font-family:var(--serif,"Libre Caslon Text",Georgia,serif);font-size:clamp(24px,3vw,34px);line-height:1.15;margin:0;color:#0F2438}
.pc-od-fs-badges{display:flex;flex-wrap:wrap;gap:8px;margin:0;padding:0;list-style:none}
.pc-od-fs-badges li{font:600 11px/1 var(--sans,Inter,system-ui,sans-serif);letter-spacing:.1em;text-transform:uppercase;padding:7px 10px;border:1.5px solid #1B3A5C;color:#1B3A5C;background:#fff}
.pc-od-fs-badges li.solid{background:#1B3A5C;color:#fff}
.pc-od-fs-lead{font-size:15.5px;line-height:1.55;margin:14px 0 6px;max-width:84ch}
.pc-od-fs-rows{margin:10px 0 0}
.pc-od-fs-row{display:grid;grid-template-columns:minmax(0,250px) minmax(0,1fr);gap:6px 28px;padding:16px 0;border-bottom:1px solid #D8CFBE}
.pc-od-fs-row dt{margin:0}
.pc-od-fs-row dt .n{display:block;font:600 10.5px/1 var(--sans,Inter,system-ui,sans-serif);letter-spacing:.14em;color:#B5432F;margin-bottom:6px}
.pc-od-fs-row dt a{font-family:var(--serif,"Libre Caslon Text",Georgia,serif);font-size:19px;line-height:1.25;color:#0F2438;text-decoration:none;font-weight:700}
.pc-od-fs-row dt a:hover,.pc-od-fs-row dt a:focus-visible{text-decoration:underline;text-underline-offset:3px}
.pc-od-fs-row dt .src{display:block;font-size:12.5px;margin-top:6px}
.pc-od-fs-row dt .src a{font-family:var(--sans,Inter,system-ui,sans-serif);font-size:12.5px;font-weight:600;color:#B5432F;text-decoration:underline;text-underline-offset:2px}
.pc-od-fs-row dd{margin:0}
.pc-od-fs-facts{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 26px}
.pc-od-fs-facts li{font-size:15px;line-height:1.45;color:#14293F}
.pc-od-fs-facts li .k{display:block;font:600 10.5px/1.3 var(--sans,Inter,system-ui,sans-serif);letter-spacing:.1em;text-transform:uppercase;color:#3E4F61;margin-bottom:2px}
.pc-od-fs-foot{margin-top:20px;padding-top:4px}
.pc-od-fs-foot h3{font-family:var(--serif,"Libre Caslon Text",Georgia,serif);font-size:20px;margin:0 0 8px;color:#0F2438}
.pc-od-fs-foot p{font-size:14.5px;line-height:1.55;margin:0 0 10px}
.pc-od-fs-dl{list-style:none;margin:0 0 14px;padding:0;display:flex;flex-wrap:wrap;gap:6px 18px;font-size:14px}
.pc-od-fs-dl a{color:#B5432F;font-weight:600;text-decoration:underline;text-underline-offset:2px}
.pc-od-fs-cite{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:6px 0 10px}
.pc-od-fs-cite code{flex:1 1 320px;display:block;white-space:normal;overflow-wrap:anywhere;font-size:13.5px;line-height:1.5;background:#fff;border:1px solid #0F2438;padding:9px 11px;color:#14293F}
.pc-od-fs-note{font-size:13px;line-height:1.5;color:#3E4F61;margin:8px 0 0}
@media (max-width:760px){
 .pc-od-factsheet{padding:28px 0 40px}
 .pc-od-factsheet .pc-od-fs-card{padding:20px 16px 18px}
 .pc-od-fs-row{grid-template-columns:minmax(0,1fr);gap:8px}
 .pc-od-fs-facts{grid-template-columns:minmax(0,1fr)}
}
"""


def e(v):
    return html.escape("" if v is None else str(v), quote=True)


def usd(v):
    return "${:,.0f}".format(v)


def yrs(n, zero="Available on arrival (0 years)"):
    if n == 0:
        return zero
    return f"{n} year" if n == 1 else f"{n} years"


def pathway(v, cat):
    for p in v.get("pathways", []):
        if p.get("category") == cat:
            return p
    return {}


def status_label(p):
    st = (p or {}).get("status")
    if st == "Active":
        return "Active"
    if st == "None" or not st:
        return "No dedicated program"
    if st == "Ended":
        return "Ended (closed to new applicants)"
    if st.startswith("Enacted"):
        return "Enacted, not yet active"
    return st


def retirement_floor(v, s):
    p = pathway(v, "retirement_passive")
    if p.get("status") != "Active":
        return "No dedicated passive or retirement visa"
    val = p.get("min_monthly_income_usd")
    if val is None:
        val = s.get("retirement_visa_floor_usd")
    name = p.get("visa_name") or "Passive / retirement visa"
    sep = ": " if "(" in name else " ("
    tail = "" if sep == ": " else ")"
    if val is None:
        return f"No fixed statutory USD floor{sep}{name}{tail}"
    return f"{usd(val)}/mo{sep}{name}{tail}"


def translation_label(v):
    return {"Yes": "Sworn translator required", "Certified": "Certified translation accepted",
            "No": "English documents accepted"}.get(v, v)


def facts(items):
    return '<ul class="pc-od-fs-facts">' + "".join(
        f'<li><span class="k">{e(k)}</span>{e(val)}</li>' for k, val in items) + "</ul>"


def row(num, label, study_slug, study_name, items):
    return (f'<div class="pc-od-fs-row"><dt><span class="n">{num:02d}</span>'
            f'<a href="/research/{study_slug}">{e(label)}</a>'
            f'<span class="src"><a href="/research/{study_slug}">Source: {e(study_name)}</a></span></dt>'
            f'<dd>{facts(items)}</dd></div>')


def render(d):
    slug, name = d["slug"], d["name"]
    ds = d["datasets"]
    t, v, s = ds["tax_treaty"], ds["visa_thresholds"], ds["social_security"]
    c, h, b = ds["citizenship_clock"], ds["healthcare"], ds["banking_fatca"]
    p, f = ds["paperwork_apostille"], ds["family_schools"]

    treaty = "In force" if t["irs_income_tax_treaty"] == "Yes" else "No US income tax treaty"
    if t["irs_income_tax_treaty"] == "Yes" and t.get("treaty_in_force_date"):
        dt = t['treaty_in_force_date']
        treaty += f": {dt}" if "(" in dt else f" (since {dt})"
    total = "In force" if t["ssa_totalization"] == "Yes" else "No totalization agreement"
    if t["ssa_totalization"] == "Yes" and t.get("totalization_in_force_date"):
        dt = t['totalization_in_force_date']
        total += f": {dt}" if "(" in dt else f" (since {dt})"

    dnv = pathway(v, "digital_nomad")
    inv = pathway(v, "investor")
    dnv_label = status_label(dnv)
    if dnv.get("status") == "Active" and dnv.get("min_monthly_income_usd"):
        dnv_label += f", from {usd(dnv['min_monthly_income_usd'])}/mo"
    inv_label = status_label(inv)
    if inv.get("status") == "Active" and inv.get("min_investment_usd"):
        inv_label += f", from {usd(inv['min_investment_usd'])}"

    def cover(ok, pct):
        return ("Covers 100%" if ok else "Does not cover 100%") + f" (needs {pct:.1f}% of the benefit)"

    fbi = p["fbi_background_check_required"]
    if p.get("fbi_background_check_validity_days"):
        fbi += f" (valid {p['fbi_background_check_validity_days']} days)"

    a40 = h["private_insurance_monthly_usd_age_40"]
    a60 = h["private_insurance_monthly_usd_age_60"]

    rows = [
        row(1, "US Tax Treaty & Social Security", *STUDIES[0], [
            ("US income tax treaty", treaty),
            ("SSA totalization agreement", total),
            ("Local tax on US Social Security", s["local_tax_category"]),
            ("Local tax system", t["tax_system"]),
        ]),
        row(2, "Visa Income Floors", *STUDIES[1], [
            ("Passive / retirement visa floor", retirement_floor(v, s)),
            ("Digital Nomad Visa", dnv_label),
            ("Investor / Golden Visa", inv_label),
            ("Single SS benefit meets retirement floor", s["single_ssa_qualifies_retirement_visa"]),
        ]),
        row(3, "Social Security Purchasing Power", *STUDIES[2], [
            ("Single, $2,170/mo (2027 average)", cover(s["single_ssa_covers_100pct"], s["single_pct_of_ssa_required"])),
            ("Couple, $3,355/mo (2027 average)", cover(s["couple_ssa_covers_100pct"], s["couple_pct_of_ssa_required"])),
            ("Benchmark cities", s["benchmark_cities"]),
            ("SSA International Direct Deposit", "Available" if s["ssa_idd_available"] else "Not available"),
        ]),
        row(4, "Residency & Citizenship Clock", *STUDIES[3], [
            ("Years to permanent residency", yrs(c["years_to_permanent_residency"])),
            ("Years to citizenship", yrs(c["years_to_citizenship"], "0 years")),
            ("Dual citizenship", c["dual_citizenship_allowed"]),
            ("Language requirement", c["language_level_required"]),
        ]),
        row(5, "Expat Healthcare", *STUDIES[4], [
            ("Public healthcare access", f'{h["public_access_tier"]}: {h["public_eligibility_wait_label"]}'),
            ("Private insurance, age 40", f"{usd(a40[0])} to {usd(a40[1])}/mo"),
            ("Private insurance, age 60", f"{usd(a60[0])} to {usd(a60[1])}/mo"),
            ("Visa private insurance mandate", h["visa_private_insurance_mandate"]),
        ]),
        row(6, "US Banking & FATCA", *STUDIES[5], [
            ("FATCA IGA", b["fatca_iga_status"]),
            ("Local tax ID required to open", f'{b["local_tax_id_required"]}: {b["local_tax_id_name"]}'),
            ("Non-resident account opening", "Possible" if b["non_resident_account_possible"] else "Not generally possible"),
            ("US citizen banking friction", b["fatca_friction_tier"]),
        ]),
        row(7, "Relocation Paperwork", *STUDIES[6], [
            ("Hague Apostille Convention", "Member" if p["hague_apostille_member"] == "Yes" else p["hague_apostille_member"]),
            ("FBI background check", fbi),
            ("Translation rule", translation_label(p["sworn_translation_required"])),
            ("US driver's license exchange", p["us_license_exchange"]),
        ]),
        row(8, "Family & International Schools", *STUDIES[7], [
            ("Hub city", f["school_hub_city"]),
            ("Median international school tuition", f'{usd(f["intl_school_tuition_median_usd"])}/yr'),
            ("Family of 4, monthly (no international school)", f'{usd(f["family_4_monthly_cost_no_school_usd"])}/mo'),
            ("Family of 4, monthly (with 2 international schools)", f'{usd(f["family_4_monthly_cost_with_2_intl_schools_usd"])}/mo'),
            ("Private preschool / childcare median", f'{usd(f["childcare_monthly_usd"])}/mo'),
            ("Family affordability tier", f["family_affordability_tier"]),
        ]),
    ]

    hub = f"{SITE}/expat/{slug}"
    apa = (f"Bullard, V. (2026). 2027 US Expat Fact Sheet: {name}. Past Customs: The Professional Expat. "
           f"{hub}#pc-fact-sheet-2027")
    dl = ['<li><a href="/research">Research Hub</a></li>',
          '<li><a href="/2027-us-expat-cost-visa-affordability-index">2027 Affordability Index</a> '
          '(<a href="/assets/data/2027-us-expat-affordability-index.csv">CSV</a>, '
          '<a href="/assets/data/2027-us-expat-affordability-index.json">JSON</a>)</li>']
    for ss, sn in STUDIES:
        dl.append(f'<li><a href="/research/{ss}">{e(sn)}</a> (<a href="/data/{ss}.csv">CSV</a>, <a href="/data/{ss}.json">JSON</a>)</li>')

    ld = {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "name": f"2027 US Expat Fact Sheet: {name}",
        "description": (f"Verified 2027 facts for US citizens moving to {name}: US tax treaty and totalization, visa income floors, "
                        "Social Security purchasing power, residency and citizenship timelines, healthcare, US banking and FATCA, "
                        "relocation paperwork, and family and international school costs."),
        "url": hub + "#pc-fact-sheet-2027",
        "creator": {"@type": "Person", "name": "Vaughn Bullard"},
        "publisher": {"@type": "Organization", "name": "Past Customs: The Professional Expat", "url": SITE + "/"},
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "dateModified": "2026-12-20",
        "spatialCoverage": {"@type": "Country", "name": name},
        "isBasedOn": [f"{SITE}/research/{ss}" for ss, _ in STUDIES],
        "isAccessibleForFree": True,
    }
    ld_s = json.dumps(ld, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    cid = f"pc-fs-cite-{slug}"

    out = f"""{START}
<section id="pc-fact-sheet-2027" class="pc-od pc-od-factsheet" aria-labelledby="pc-fact-sheet-2027-title"><div class="wrap"><div class="pc-od-fs-card">
<div class="pc-od-fs-head"><div><p class="pc-od-fs-kicker">Past Customs Open Data</p><h2 id="pc-fact-sheet-2027-title">2027 US Expat Fact Sheet: {e(name)}</h2></div>
<ul class="pc-od-fs-badges"><li class="solid">Verified {VERIFIED}</li><li>CC BY 4.0 Open Data</li></ul></div>
<p class="pc-od-fs-lead">Eight verified data points for US citizens weighing a move to {e(name)}, drawn from the Past Customs 2027 open datasets. Each row links to the full study, its primary sources, and downloadable data.</p>
<dl class="pc-od-fs-rows">{"".join(rows)}</dl>
<div class="pc-od-fs-foot"><h3>Open Data &amp; Citation</h3>
<p>Free to reuse with attribution under <a href="https://creativecommons.org/licenses/by/4.0/" rel="license">CC BY 4.0</a>. Browse every study on the <a href="/research">Past Customs Research Hub</a>.</p>
<ul class="pc-od-fs-dl">{"".join(dl)}</ul>
<div class="pc-od-fs-cite"><code id="{cid}">{e(apa)}</code><button type="button" class="pc-copy" data-copy-target="{cid}" aria-label="Copy APA citation for the 2027 US Expat Fact Sheet: {e(name)}">Copy citation</button></div>
<p class="pc-od-fs-note">Figures are benchmarks verified on {VERIFIED} and are general information, not legal, tax, immigration, or financial advice. Confirm current rules with the official sources listed in each study.</p></div>
</div></div>
<script type="application/ld+json">{ld_s}</script>
</section>
{END}"""
    return out


BLOCK_RE = re.compile(re.escape(START) + r".*?" + re.escape(END) + r"\n?", re.S)


def asset_version(path):
    try:
        return hashlib.md5(open(path, "rb").read()).hexdigest()[:8]
    except OSError:
        return None


def inject_html(page, block, css_v=None, js_v=None):
    page = BLOCK_RE.sub("", page)  # drop any previous block, then insert fresh
    if page.count("</main>") != 1:
        raise ValueError("expected exactly one </main>")
    i = page.rfind("</main>")
    page = page[:i] + block + "\n" + page[i:]
    if "pc-data.css" not in page:
        q = f"?v={css_v}" if css_v else ""
        page = page.replace("</head>", f'<link rel="stylesheet" href="/assets/pc-data.css{q}">\n</head>', 1)
    if "pc-cite.js" not in page:
        q = f"?v={js_v}" if js_v else ""
        page = page.replace("</body>", f'<script src="/assets/pc-cite.js{q}" defer></script>\n</body>', 1)
    return page


def inject_dir(expat_dir, data_dir=DATA_DIR, css_v=None, js_v=None, check=False):
    results = []
    for fn in sorted(os.listdir(data_dir)):
        if not fn.endswith(".json"):
            continue
        d = json.load(open(os.path.join(data_dir, fn), encoding="utf-8"))
        path = os.path.join(expat_dir, d["slug"] + ".html")
        if not os.path.isfile(path):
            results.append((d["slug"], "missing"))
            continue
        src = open(path, encoding="utf-8").read()
        new = inject_html(src, render(d), css_v, js_v)
        state = "unchanged" if new == src else ("would-change" if check else "patched")
        if new != src and not check:
            open(path, "w", encoding="utf-8").write(new)
        results.append((d["slug"], state))
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True, help="directory holding <slug>.html country hub pages")
    ap.add_argument("--data", default=DATA_DIR)
    ap.add_argument("--css", default=os.path.join(HERE, "assets", "pc-data.css"))
    ap.add_argument("--js", default=os.path.join(HERE, "assets", "pc-cite.js"))
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    res = inject_dir(a.dir, a.data, asset_version(a.css), asset_version(a.js), a.check)
    counts = {}
    for _, st in res:
        counts[st] = counts.get(st, 0) + 1
    print(len(res), "countries:", counts)
    for slug, st in res:
        if st == "missing":
            print("MISSING", slug)
    return 0 if len(res) == 37 and "missing" not in counts.values() else 1


if __name__ == "__main__":
    sys.exit(main())
