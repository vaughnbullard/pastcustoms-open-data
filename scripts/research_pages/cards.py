#!/usr/bin/env python3
"""Generate Past Customs Research embed cards (SVG) from the live open datasets."""
import json, csv, os
from xml.sax.saxutils import escape

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "live", "data")
OUT = os.path.join(BASE, "stage", "assets")
os.makedirs(OUT, exist_ok=True)

NAVY, GOLD, CREAM, INK, MUTED, LINE = "#1B3A5C", "#C8A45A", "#F7F4EE", "#151514", "#4A463E", "#D9D2C3"
SANS = "Helvetica, Arial, 'Liberation Sans', sans-serif"
SERIF = "Georgia, 'Times New Roman', 'Liberation Serif', serif"

def clean(s):
    s = "" if s is None else str(s)
    return s.replace("\u2014", ", ").replace("\u2013", "-").replace("\u2212", "-").strip()

def E(s):
    return escape(clean(s))

def load_csv(name):
    return {r["Country"]: r for r in csv.DictReader(open(os.path.join(DATA, name), encoding="utf-8"))}

allc = {c["name"]: c for c in json.load(open(os.path.join(BASE, "allc.json")))["countries"]}
N_COUNTRIES = len(allc)
N_RATED = N_COUNTRIES - 2
paper = load_csv("relocation-paperwork-apostille-2027.csv")
stats = json.load(open("/workspace/pastcustoms-open-data/exports/research-hub-stats.json"))

def wrap(text, maxchars):
    words = clean(text).split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if len(t) <= maxchars or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def money(v):
    try:
        return "$" + format(float(v), ",.0f")
    except Exception:
        return None

def tile(x, y, label, big, lines, bigsize=22):
    out = ['<rect x="%d" y="%d" width="204" height="132" rx="4" fill="#FFFFFF" stroke="%s"/>' % (x, y, LINE)]
    out.append('<text x="%d" y="%d" font-family="%s" font-size="10" font-weight="700" letter-spacing="1.1" fill="%s">%s</text>' % (x+12, y+20, SANS, NAVY, E(label)))
    big = clean(big)
    size = bigsize if len(big) <= 16 else (18 if len(big) <= 20 else 15)
    out.append('<text x="%d" y="%d" font-family="%s" font-size="%d" fill="%s">%s</text>' % (x+12, y+50, SERIF, size, INK, E(big)))
    yy = y + 74
    flat = []
    for ln in lines:
        flat.extend(wrap(ln, 32))
    for ln in flat[:4]:
        out.append('<text x="%d" y="%d" font-family="%s" font-size="11" fill="%s">%s</text>' % (x+12, yy, SANS, MUTED, E(ln)))
        yy += 15
    return "\n".join(out)

def frame(w, h, kicker, title, body, foot):
    tsize = 28 if len(title) <= 40 else 23
    return '''<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img" aria-labelledby="t d">
<title id="t">%s</title>
<desc id="d">%s</desc>
<rect width="%d" height="%d" fill="%s"/>
<rect width="%d" height="84" fill="%s"/>
<rect y="84" width="%d" height="4" fill="%s"/>
<text x="24" y="30" font-family="%s" font-size="12" letter-spacing="2.2" fill="%s">%s</text>
<text x="24" y="64" font-family="%s" font-size="%d" fill="#FFFFFF">%s</text>
%s
<line x1="24" y1="%d" x2="%d" y2="%d" stroke="%s"/>
<text x="24" y="%d" font-family="%s" font-size="11" fill="%s">%s</text>
<rect x="0.5" y="0.5" width="%d" height="%d" fill="none" stroke="%s"/>
</svg>
''' % (w, h, w, h, E(title), E(foot["desc"]), w, h, CREAM, w, NAVY, w, GOLD, SANS, GOLD, E(kicker), SERIF, tsize, E(title), body, h-36, w-24, h-36, LINE, h-16, SANS, NAVY, E(foot["text"]), w-1, h-1, NAVY)

def yn(v):
    v = clean(v)
    return v if v else "n/a"

def country_card(name):
    c = allc[name]
    slug = c["slug"]
    tt, vi, ss, cz, hc, bk = c["tax_treaty"], c["visa"], c["social_security"], c["citizenship_clock"], c["healthcare"], c["banking_fatca"]
    pw = paper.get(name, {})
    treaty = yn(tt.get("irs_income_tax_treaty"))
    t1 = ["SSA totalization: " + yn(tt.get("ssa_totalization")), "Tax system: " + (clean(tt.get("tax_system")) or "n/a")]
    floor = money(vi.get("lowest_monthly_income_usd"))
    dn = vi.get("digital_nomad") or {}
    rp = vi.get("retirement_passive") or {}
    vlines = ["Lowest published long-stay", "visa income floor"]
    parts = []
    if money(dn.get("min_monthly_income_usd")): parts.append("Nomad " + money(dn.get("min_monthly_income_usd")))
    if money(rp.get("min_monthly_income_usd")): parts.append("Retire " + money(rp.get("min_monthly_income_usd")))
    if parts: vlines.append(" / ".join(parts))
    if floor is not None:
        floor = floor + "/mo"
    if floor is None:
        floor = "No income floor"
        vlines = ["No published monthly income", "minimum for long-stay visas"]
    sur = ss.get("single_monthly_surplus_usd")
    if sur is None:
        sbig = "Not PLI-rated"
        slines = ["No World Bank price level,", "so living cost is unrated"]
    else:
        sur = float(sur)
        sbig = ("+" if sur >= 0 else "-") + "$" + format(abs(sur), ",.0f") + "/mo"
        slines = ["Single avg benefit vs solo", "monthly living cost", "Covers solo budget: " + ("Yes" if ss.get("single_ssa_covers_100pct") else "No")]
    yrs = cz.get("years_to_citizenship")
    try:
        cbig = format(float(yrs), "g") + " years"
    except Exception:
        cbig = clean(yrs) or "n/a"
    pr = cz.get("years_to_permanent_residency")
    try:
        prs = "Permanent residency: " + format(float(pr), "g") + " yrs"
    except Exception:
        prs = "Permanent residency: " + (clean(pr) or "n/a")
    clines = [prs, "Language: " + (clean(cz.get("language_level_required")) or "n/a"), "Dual citizenship: " + yn(cz.get("dual_citizenship_allowed"))]
    a40 = hc.get("private_insurance_monthly_usd_age_40") or []
    a60 = hc.get("private_insurance_monthly_usd_age_60") or []
    hbig = "%s to %s/mo" % (money(a40[0]), money(a40[1])) if len(a40) == 2 and money(a40[0]) else "See study"
    hlines = []
    if len(a60) == 2 and money(a60[0]): hlines.append("Age 60: %s to %s/mo" % (money(a60[0]), money(a60[1])))
    hlines.append("Public: " + (clean(hc.get("public_access_tier")) or "n/a"))
    tier = clean(bk.get("fatca_friction_tier")) or "n/a"
    bbig = tier if "friction" in tier.lower() else tier + " friction"
    blines = ["FATCA IGA: " + (clean(bk.get("fatca_iga_status")) or "n/a"), "US license exchange: " + (clean(pw.get("US Driver's License Exchange")) or "n/a")]
    body = "\n".join([
        tile(24, 100, "US TAX TREATY", treaty, t1),
        tile(238, 100, "VISA INCOME FLOOR", floor, vlines),
        tile(452, 100, "SOCIAL SECURITY (SINGLE)", sbig, slines),
        tile(24, 242, "CITIZENSHIP CLOCK", cbig, clines),
        tile(238, 242, "PRIVATE HEALTHCARE, AGE 40", hbig, hlines, 18),
        tile(452, 242, "US BANKING / FATCA", bbig, blines, 18),
    ])
    title = "2027 US Expat Snapshot: " + name
    foot = {"text": "Source: Past Customs (pastcustoms.com/expat/%s) - Verified Dec 20, 2026 - CC BY 4.0" % slug,
            "desc": "Verified 2027 data for US expats in %s: tax treaty, visa income floor, Social Security purchasing power, citizenship clock, private healthcare, banking and license exchange. Source: Past Customs." % name}
    return slug, frame(680, 420, "PAST CUSTOMS - 2027 OPEN DATA", title, body, foot)

STUDIES = [
  ("affordability-index", "01", "2027 Cost and Visa Affordability Index", "https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index",
   [(str(N_COUNTRIES), "countries covered"), (str(N_RATED), "PLI-ranked"), ("2 unranked", "Taiwan and Monaco, no World Bank price level")]),
  ("us-tax-treaties-2027", "02", "2027 US Tax Treaty and Totalization Matrix", "https://pastcustoms.com/research/us-tax-treaties-2027", None),
  ("visa-income-thresholds-2027", "03", "2027 Visa Income Threshold Tracker", "https://pastcustoms.com/research/visa-income-thresholds-2027", None),
  ("social-security-purchasing-power-2027", "04", "2027 Social Security Purchasing Power", "https://pastcustoms.com/research/social-security-purchasing-power-2027", None),
  ("citizenship-residency-clock-2027", "05", "2027 Citizenship and Residency Clock", "https://pastcustoms.com/research/citizenship-residency-clock-2027", None),
  ("expat-healthcare-benchmark-2027", "06", "2027 Expat Healthcare Benchmark", "https://pastcustoms.com/research/expat-healthcare-benchmark-2027", None),
  ("us-banking-fatca-friction-2027", "07", "2027 US Banking and FATCA Friction Index", "https://pastcustoms.com/research/us-banking-fatca-friction-2027", None),
  ("relocation-paperwork-apostille-2027", "08", "2027 Paperwork and Apostille Friction", "https://pastcustoms.com/research/relocation-paperwork-apostille-2027", None),
  ("expat-family-school-costs-2027", "09", "2027 Family and School Cost Index", "https://pastcustoms.com/research/expat-family-school-costs-2027", None),
  ("pet-import-quarantine-2027", "10", "2027 US Pet Import and Quarantine Matrix", "https://pastcustoms.com/research/pet-import-quarantine-2027", None),
]
STATKEY = {"us-tax-treaties-2027": "tax", "visa-income-thresholds-2027": "visa", "social-security-purchasing-power-2027": "ssa",
           "citizenship-residency-clock-2027": "citizenship", "expat-healthcare-benchmark-2027": "healthcare", "us-banking-fatca-friction-2027": "banking",
           "relocation-paperwork-apostille-2027": "paperwork", "expat-family-school-costs-2027": "family", "pet-import-quarantine-2027": "pet"}

def split_stat(s):
    s = clean(s)
    if s.startswith("Median tuition "):
        return s[len("Median tuition "):], "median international school tuition per year"
    if s.startswith("family of 4"):
        return s.split("schools ", 1)[1], "family of 4 per month with 2 international schools"
    if " fastest" in s:
        a, b = s.split(" fastest", 1)
        return a, "fastest" + b
    parts = s.split(" ", 1)
    return parts[0], (parts[1] if len(parts) > 1 else "")

def study_card(key, num, title, url, fixed):
    tiles = fixed if fixed else [split_stat(p) for p in stats[STATKEY[key]].split(" \u00b7 ")]
    body = []
    for i, (big, lab) in enumerate(tiles[:3]):
        x = 24 + i * 214
        body.append('<rect x="%d" y="104" width="204" height="150" rx="4" fill="#FFFFFF" stroke="%s"/>' % (x, LINE))
        big = clean(big)
        size = 34 if len(big) <= 9 else (24 if len(big) <= 14 else 19)
        body.append('<text x="%d" y="166" font-family="%s" font-size="%d" fill="%s">%s</text>' % (x+16, SERIF, size, NAVY, E(big)))
        yy = 196
        for ln in wrap(lab, 28)[:3]:
            body.append('<text x="%d" y="%d" font-family="%s" font-size="13" fill="%s">%s</text>' % (x+16, yy, SANS, MUTED, E(ln)))
            yy += 18
    body.append('<text x="24" y="282" font-family="%s" font-size="12" fill="%s">All %d Expat Abroad Country Guides destinations. Primary sources linked on every row.</text>' % (SANS, MUTED, N_COUNTRIES))
    foot = {"text": "Source: Past Customs (" + url.replace("https://", "") + ") - CC BY 4.0",
            "desc": "%s: headline findings across %d countries from Past Customs Open Data and Research. Source: Past Customs." % (title, N_COUNTRIES)}
    return frame(680, 320, "PAST CUSTOMS RESEARCH - DATASET " + num, title, "\n".join(body), foot)

def badge(label, value, color):
    lw = int(6.6 * len(label)) + 20
    vw = int(6.6 * len(value)) + 20
    w = lw + vw
    return '''<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="20" viewBox="0 0 %d 20" role="img" aria-label="%s: %s">
<rect width="%d" height="20" rx="3" fill="#4A463E"/>
<rect x="%d" width="%d" height="20" rx="3" fill="%s"/>
<rect x="%d" width="6" height="20" fill="%s"/>
<rect x="%d" width="3" height="20" fill="#4A463E"/>
<text x="%s" y="14" text-anchor="middle" font-family="%s" font-size="11" fill="#FFFFFF">%s</text>
<text x="%s" y="14" text-anchor="middle" font-family="%s" font-size="11" fill="#FFFFFF">%s</text>
</svg>
''' % (w, w, E(label), E(value), lw, lw, vw, color, lw-3, color, lw-3, lw/2, SANS, E(label), lw + vw/2, SANS, E(value))

manifest = {"countries": [], "studies": []}
for name in sorted(allc):
    slug, svg = country_card(name)
    open(os.path.join(OUT, "research-card-country-" + slug + ".svg"), "w", encoding="utf-8").write(svg)
    manifest["countries"].append({"slug": slug, "name": name})
for key, num, title, url, fixed in STUDIES:
    open(os.path.join(OUT, "research-card-study-" + key + ".svg"), "w", encoding="utf-8").write(study_card(key, num, title, url, fixed))
    manifest["studies"].append({"key": key, "num": num, "title": title, "url": url})
open(os.path.join(OUT, "research-card-badge-open-data.svg"), "w", encoding="utf-8").write(badge("Past Customs", "Open Data CC BY 4.0", NAVY))
open(os.path.join(OUT, "research-card-badge-doi.svg"), "w", encoding="utf-8").write(badge("DOI", "10.5281/zenodo.25455776", NAVY))
open(os.path.join(OUT, "research-card-badge-113-countries.svg"), "w", encoding="utf-8").write(badge("Past Customs Research", "113 countries, 2027", NAVY))
json.dump(manifest, open(os.path.join(BASE, "cards-manifest.json"), "w"), indent=1)
print("countries", len(manifest["countries"]), "studies", len(manifest["studies"]))
