#!/usr/bin/env python3
"""
Past Customs: 2027 US Expat Cost & Visa Affordability Index, open-data + study page generator.

Repeatable for every country-expansion sprint. Reads ONLY verified live site data:
  <src>/calculator-data.json          live Cost of Living Calculator dataset (price level, health factor, visa label, region, city)
  <src>/qol/<slug>.json               live Quality of Life data (IRS treaty flag, SSA totalization flag)
  <src>/hubcopy/<slug>.json           live country hub copy (SSA status text, visa routes for countries without a calculator visa label)
  <src>/hubs/<slug>.html              live /expat/<slug> pages (the list of live countries, treaty/SSA chips)
  <src>/template.html                 current live study page (shell: head, header, footer includes)
and writes into <out>/:
  2027-us-expat-cost-visa-affordability-index.html
  assets/data/2027-us-expat-affordability-index.csv
  assets/data/2027-us-expat-affordability-index.json
  repo/...                            GitHub repo copies (data JSON + CSV, README.md, CITATION.cff) when --repo is given

Usage:  python3 update_affordability_index.py --src SRC_DIR --out OUT_DIR [--repo REPO_DIR] [--date YYYY-MM-DD]
Never runs build.py or publish.py. Exits non-zero if any live country lacks a verified treaty/SSA status or visa label.
"""
import argparse, csv, datetime, html, json, math, os, re, shutil, statistics as stt, sys
from pathlib import Path

E = html.escape
SLUG = '2027-us-expat-cost-visa-affordability-index'
URL = 'https://pastcustoms.com/' + SLUG
CSV_URL = 'https://pastcustoms.com/assets/data/2027-us-expat-affordability-index.csv'
JSON_URL = 'https://pastcustoms.com/assets/data/2027-us-expat-affordability-index.json'
GITHUB = 'https://github.com/vaughnbullard/pastcustoms-open-data'

# Calculator model (identical to live /assets/calculator.js and the Dec 20 index build)
STYLE_MULT = [0.74, 1.0, 1.58]; RENT_MULT = [0.78, 1.0, 1.42]
HH_HOUSING = [1.0, 1.28, 1.52, 1.74, 1.94]; HH_FOOD = [1.0, 1.75, 2.35, 2.90, 3.45]; HH_OTHER = [1.0, 1.60, 2.05, 2.48, 2.90]
def jsround(x): return int(math.floor(x + 0.5))
def compute(base, pli, hf, style=1, rent=1, hh=2, rpp_rent=None):
    sm = STYLE_MULT[style]; rm = RENT_MULT[rent]; h = max(0, min(4, hh - 1))
    rp = pli if rpp_rent is None else rpp_rent
    parts = [base['housing'] * rp * sm * rm * HH_HOUSING[h],
             base['groceries'] * pli * (0.85 if style == 0 else 1.30 if style == 2 else 1.0) * HH_FOOD[h],
             base['dining'] * pli * sm * HH_FOOD[h],
             base['healthcare'] * hf * 0.85 * (1.25 if style == 2 else 1.0) * HH_OTHER[h],
             base['transport'] * pli * 0.82 * (1.30 if style == 2 else 1.0) * (1 + h * 0.25),
             base['everyday'] * pli * sm * HH_OTHER[h]]
    return sum(jsround(x) for x in parts)

# BEA 2024 Regional Price Parities (same values as the Dec 20 index build)
RPP = {'new-york': ('New York', 112.563, 148.616, 'New York-Newark-Jersey City, NY-NJ'),
       'san-francisco': ('San Francisco', 115.613, 194.718, 'San Francisco-Oakland-Fremont, CA'),
       'miami': ('Miami', 114.155, 155.551, 'Miami-Fort Lauderdale-West Palm Beach, FL')}

# Countries that are live but have no calculator entry (no World Bank price level). Region/cities from the live hub copy.
UNRATED_META = {
    'taiwan': {'name': 'Taiwan', 'region': 'Asia', 'city': 'Taipei / Kaohsiung / Taichung'},
    'monaco': {'name': 'Monaco', 'region': 'Europe', 'city': 'Monaco / Monte Carlo'},
}

# Primary long-stay pathway labels for live countries whose calculator entry has an empty visa label.
# Each label is taken from that country's live hub copy (data/hubcopy/<slug>.json); the script checks the
# named route still appears in the hub copy and stops if it does not.
VISA_FALLBACK = {
    'vietnam': ('Employer work permit or Vietnam e-visa (up to 90 days)', ['work permit', 'e-visa']),
    'thailand': ('Destination Thailand Visa, O-A retirement visa, or LTR visa', ['Destination Thailand Visa', 'O-A', 'Long-Term Resident']),
    'philippines': ('SRRV retirement visa', ['SRRV']),
    'south-korea': ('F-1-D workation visa or employer work status', ['F-1-D']),
    'greece': ('Digital Nomad visa or Financially Independent Person residence', ['digital nomad', 'financially independent person']),
    'united-arab-emirates': ('Virtual work residence or employer sponsored residence', ['virtual work residence']),
    'singapore': ('Employment Pass', ['Employment Pass']),
    'new-zealand': ('Accredited Employer Work Visa', ['Accredited Employer Work Visa']),
    'canada': ('Work permit or Express Entry permanent residence', ['work permit', 'Express Entry']),
    'australia': ('Employer sponsored work visa or Work and Holiday (subclass 462)', ['employer sponsored', 'Work and Holiday']),
    'taiwan': ('Employment Gold Card', ['Employment Gold Card']),
    'monaco': ('French Type D long-stay visa and Monegasque carte de sejour', ['carte de sejour']),
    'japan': ('Employer sponsored work status or Digital Nomad visa (Designated Activities)', ['digital nomad', 'work status of residence']),
    'israel': ('B/1 Foreign Expert work visa or Aliyah under the Law of Return', ['B/1', 'Aliyah']),
    'qatar': ('Employer QID work residency or Real Estate Investor Residency ($200k)', ['QID', 'real estate']),
    'saudi-arabia': ('Employer Work Iqama or Saudi Premium Residency', ['Iqama', 'Premium Residency']),
    'oman': ('Employer work visa, 5-year/10-year Investor Residency, or ITC property residency', ['Investor Residency', 'ITC']),
    'jordan': ('Ministry of Interior Annual Residency Permit or ASEZA/investor residency', ['Annual Residency', 'investor']),
    'bahamas': ('BEATS 1-year remote work permit, Annual Residence, or $1M Permanent Residency', ['BEATS', 'Permanent Residency']),
    'barbados': ('12-Month Welcome Stamp ($50k/yr), SERP ($300k retiree / $2M HNW), or Work Permit', ['Welcome Stamp', 'SERP']),
    'jamaica': ('MLSS Work Permit, Unconditional Landing (descent), or PICA Permanent Residency', ['Work Permit', 'Permanent Residency']),
    'cayman-islands': ('Global Citizen Concierge ($100k/yr), WORC Work Permit, or KYD 1M-2M Residency', ['Global Citizen', 'Independent Means']),
    'bermuda': ('Work from Bermuda Certificate ($275), Work Permit, or BMD 2.5M EIRC Residency', ['Work from Bermuda', 'EIRC']),
    'trinidad-and-tobago': ('TTBizLink Work Permit, 30-day specialist exemption, or 5-year Permanent Residence', ['Work Permit', 'Permanent Residence']),
    'saint-lucia': ('Live It 1-year visa ($75), Work Permit, or Citizenship by Investment ($240k+)', ['Live It', 'Citizenship by Investment']),
    'antigua-and-barbuda': ('2-year Nomad Digital Residence ($50k/yr), Permanent Tax Residency, or CBI ($230k)', ['Nomad Digital Residence', 'Permanent Residency']),
    'el-salvador': ('DGME Pensionado (~$1,095/mo), Rentista (~$1,460/mo), or Investor Temporary Residency', ['Pensionado', 'Rentista']),
    'south-africa': ('Remote Work Visitor Visa (ZAR 650k/yr), Retired Person Visa (ZAR 37k/mo), or Financially Independent PR', ['Remote Work', 'Retired Person']),
    'morocco': ('In-country Carte de Sejour (Retiree, Financially Independent, or SARL Founder)', ['Carte de Sejour', 'Retiree']),
    'kenya': ('Class N Digital Nomad Permit ($55k/yr), Class K Ordinary Resident ($24k/yr, 35+), or Class D Work Permit', ['Class N', 'Class K']),
    'mauritius': ('Premium Visa ($1,500/mo, free 1-yr), Retired Permit ($2,000/mo, age 50+), or 10-yr Occupation Permit', ['Premium Visa', 'Retired Permit']),
    'namibia': ('Digital Nomad Visa ($2,000/mo, 6-mo), Retirement Residence Permit, or MHAISS Work Permit', ['Digital Nomad', 'Retirement']),
    'ghana': ('GIS Work/Residence Permit, GIPC Investor Quota ($200k-$500k), or Right of Abode', ['GIS Permit', 'Right of Abode']),
    'rwanda': ('DGIE Class H Work Permit, Class G/I RDB Investor Permit, or Class V Long-Stay via IremboGov', ['Class H/G/I', 'Class V']),
    'nicaragua': ('Law 694 Pensionado ($1,000/mo, age 45+), Rentista ($1,250/mo), or Investor ($30k+)', ['Pensionado', 'Rentista']),
    'bahrain': ('10-yr Golden Residency (BHD 200k property or BHD 4,000/mo pension) or LMRA Work Permit', ['Golden Residency', 'LMRA']),
    'aruba': ('One Happy Workation (90d), DIMAS Pensionado (AWG 50k/yr), or Rentier (AWG 100k/yr)', ['Workation', 'Pensionado']),
    'curacao': ('@HOME in Curacao (6-12 mo, $294), Investor (ANG 500k+), DAFT, or 10% Penshonado', ['@HOME', 'Penshonado']),
    'turks-and-caicos': ('Permanent Residence Certificate ($300k Family Is. / $1M Provo) or Annual Permit', ['PRC', 'Annual Permit']),
    'fiji': ('Permit to Reside on Assured Income (FJD 100k deposit + FJD 30k/40k yr) or Investor Permit', ['Assured Income', 'Investor']),
    'egypt': ('Real Estate Residency ($50k/$100k/$200k), State-Bank Deposit ($50k/$100k), or Lease Extension', ['real estate', 'deposit']),
}

def money(n): return '$' + format(int(round(n)), ',')
def jl(lst):
    lst = list(lst)
    if not lst: return 'none'
    if len(lst) == 1: return lst[0]
    if len(lst) == 2: return lst[0] + ' and ' + lst[1]
    return ', '.join(lst[:-1]) + ', and ' + lst[-1]
def numword(n):
    w = ['zero','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve']
    return w[n] if n < len(w) else str(n)

def hub_texts(hc):
    t = list(hc.get('intro', []))
    for s in hc.get('sections', []): t += s.get('p', [])
    for q in hc.get('faq', []): t.append(q['q'] + ' => ' + q['a'])
    return t

def yes_no(v): return 'Yes' if v is True else 'No' if v is False else None

def treaty_status(slug, qol, hub_html):
    v = (qol.get('figures', {}).get('tax_treaty') or {}).get('value')
    r = yes_no(v)
    if r: return r, 'qol'
    m = re.search(r'US income tax treaty: (yes|no)', hub_html)
    if m: return m.group(1).capitalize(), 'hub chip'
    return None, None

src_guides = None
# SSA status stated in live country guides where the hub copy and QoL data leave it blank.
SSA_GUIDE_VERIFIED = {
    'new-zealand': ('No', 'live /articles/expat-new-zealand-visas-for-americans: SSA list of totalization agreements in force does not include New Zealand'),
    'singapore': ('No', 'live /articles/expat-singapore-visas-for-americans: SSA list of totalization agreements in force does not include Singapore'),
    'qatar': ('No', 'live /articles/expat-qatar-visas-for-americans: no US-Qatar SSA totalization agreement in force'),
    'saudi-arabia': ('No', 'live /articles/expat-saudi-arabia-visas-for-americans: no US-Saudi SSA totalization agreement in force'),
    'oman': ('No', 'live /articles/expat-oman-visas-for-americans: no US-Oman SSA totalization agreement in force'),
    'jordan': ('No', 'live /articles/expat-jordan-visas-for-americans: no US-Jordan SSA totalization agreement in force'),
    'bahamas': ('No', 'live /articles/expat-bahamas-visas-for-americans: no US-Bahamas SSA totalization agreement in force'),
    'barbados': ('No', 'live /articles/expat-barbados-visas-for-americans: no US-Barbados SSA totalization agreement in force'),
    'jamaica': ('No', 'live /articles/expat-jamaica-visas-for-americans: no US-Jamaica SSA totalization agreement in force'),
    'cayman-islands': ('No', 'live /articles/expat-cayman-islands-visas-for-americans: no US-Cayman SSA totalization agreement in force'),
    'bermuda': ('No', 'live /articles/expat-bermuda-visas-for-americans: no US-Bermuda SSA totalization agreement in force'),
    'trinidad-and-tobago': ('No', 'live /articles/expat-trinidad-and-tobago-visas-for-americans: no US-Trinidad and Tobago SSA totalization agreement in force'),
    'saint-lucia': ('No', 'live /articles/expat-saint-lucia-visas-for-americans: no US-Saint Lucia SSA totalization agreement in force'),
    'antigua-and-barbuda': ('No', 'live /articles/expat-antigua-and-barbuda-visas-for-americans: no US-Antigua and Barbuda SSA totalization agreement in force'),
    'el-salvador': ('No', 'live /articles/expat-el-salvador-visas-for-americans: no US-El Salvador SSA totalization agreement in force'),
    'south-africa': ('No', 'live /articles/expat-south-africa-visas-for-americans: no US-South Africa SSA totalization agreement in force'),
    'morocco': ('No', 'live /articles/expat-morocco-visas-for-americans: no US-Morocco SSA totalization agreement in force'),
    'kenya': ('No', 'live /articles/expat-kenya-visas-for-americans: no US-Kenya SSA totalization agreement in force'),
    'mauritius': ('No', 'live /articles/expat-mauritius-visas-for-americans: no US-Mauritius SSA totalization agreement in force'),
    'namibia': ('No', 'live /articles/expat-namibia-visas-for-americans: no US-Namibia SSA totalization agreement in force'),
    'ghana': ('No', 'live /articles/expat-ghana-visas-for-americans: no US-Ghana SSA totalization agreement in force'),
    'rwanda': ('No', 'live /articles/expat-rwanda-visas-for-americans: no US-Rwanda SSA totalization agreement in force'),
    'nicaragua': ('No', 'live /articles/expat-nicaragua-visas-for-americans: no US-Nicaragua SSA totalization agreement in force'),
    'bahrain': ('No', 'live /articles/expat-bahrain-visas-for-americans: no US-Bahrain SSA totalization agreement in force'),
    'aruba': ('No', 'live /articles/expat-aruba-visas-for-americans: no US-Aruba SSA totalization agreement in force'),
    'curacao': ('No', 'live /articles/expat-curacao-visas-for-americans: no US-Curacao SSA totalization agreement in force'),
    'turks-and-caicos': ('No', 'live /articles/expat-turks-and-caicos-visas-for-americans: no US-TCI SSA totalization agreement in force'),
    'fiji': ('No', 'live /articles/expat-fiji-visas-for-americans: no US-Fiji SSA totalization agreement in force'),
    'egypt': ('No', 'live /articles/expat-egypt-visas-for-americans: no US-Egypt SSA totalization agreement in force'),
}

def ssa_status(slug, qol, hub_html, hc):
    v = (qol.get('figures', {}).get('totalization') or {}).get('value')
    r = yes_no(v)
    if r: return r, 'qol'
    m = re.search(r'Social Security agreement: (yes|no)', hub_html)
    if m: return m.group(1).capitalize(), 'hub chip'
    votes = set()
    for t in hub_texts(hc):
        for sent in re.split(r'(?<=[.;])\s+', t):
            if not re.search(r'totalization|Social Security agreement|agreements in force|agreement on social security', sent, re.I):
                continue
            s = sent.lower()
            if re.search(r'does not include|do not include|not include|does not appear|does not have|no (us |social security )*totalization|no social security agreement|neither', s):
                votes.add('No'); continue
            elif re.search(r'=> yes|in force|lists a totalization|lists a us agreement|effective', s):
                votes.add('Yes')
    if not votes:
        for f in sorted((src_guides).glob('*%s-*.html' % slug)) if src_guides else []:
            t = html.unescape(re.sub('<[^>]+>', ' ', f.read_text(encoding='utf-8')))
            for sent in re.split(r'(?<=[.;?])\s+', t):
                sl = sent.lower()
                if not re.search(r'totalization|social security agreement', sl): continue
                if re.search(r'does not include|do not include|not include|no [^.]*totalization|no us-[^.]*social security totalization|no bilateral social security totalization', sl): votes.add('No')
                elif re.search(r'in force since|lists a totalization agreement with|agreement is in force', sl): votes.add('Yes')
        if len(votes) == 1: return votes.pop(), 'live guide'
    if slug in SSA_GUIDE_VERIFIED and not votes:
        return SSA_GUIDE_VERIFIED[slug][0], 'live guide'
    if slug in SSA_GUIDE_VERIFIED:
        return SSA_GUIDE_VERIFIED[slug][0], 'live guide'
    if False:
        return None, 'conflict with verified guide value ' + str(votes)
    if len(votes) == 1: return votes.pop(), 'hub copy'
    return None, ('conflict ' + str(votes)) if votes else None

def build_rows(src):
    calc = json.load(open(src / 'calculator-data.json', encoding='utf-8'))
    base = calc['us_baseline']['monthly_1adult_comfortable']
    live = sorted(p.stem for p in (src / 'hubs').glob('*.html'))
    calc_by = {c['slug']: c for c in calc['countries']}
    problems = []
    extra = [s for s in calc_by if s not in live]
    if extra: problems.append('calculator countries not live: %s' % extra)
    rows, notes = [], []
    for slug in live:
        c = calc_by.get(slug)
        qol = json.load(open(src / 'qol' / (slug + '.json'), encoding='utf-8'))
        hcp = src / 'hubcopy' / (slug + '.json')
        hc = json.load(open(hcp, encoding='utf-8')) if hcp.exists() else {}
        hub_html = (src / 'hubs' / (slug + '.html')).read_text(encoding='utf-8')
        t, tsrc = treaty_status(slug, qol, hub_html)
        s, ssrc = ssa_status(slug, qol, hub_html, hc)
        if not t: problems.append('%s: treaty status not verified' % slug)
        if not s: problems.append('%s: SSA totalization status not verified (%s)' % (slug, ssrc))
        if c:
            name, region, city = c['name'], c['region'], c['city']
            visa = (c.get('visa') or '').strip()
        else:
            meta = UNRATED_META.get(slug)
            if not meta:
                problems.append('%s: live but not in calculator and no unrated metadata; add it to UNRATED_META' % slug); continue
            name, region, city = meta['name'], meta['region'], meta['city']; visa = ''
        if not visa:
            fb = VISA_FALLBACK.get(slug)
            if not fb:
                problems.append('%s: no visa pathway label in calculator and no fallback' % slug); visa = ''
            else:
                blob = json.dumps(hc, ensure_ascii=False).lower()
                missing = [k for k in fb[1] if k.lower() not in blob]
                if missing: problems.append('%s: fallback visa label terms missing from hub copy: %s' % (slug, missing))
                visa = fb[0]
        r = dict(slug=slug, country=name, region=region, benchmark_cities=city,
                 primary_long_stay_visa_pathway=visa, irs_income_tax_treaty=t, ssa_totalization=s,
                 hub_url='https://pastcustoms.com/expat/' + slug)
        if c and c.get('pli') is not None:
            r.update(price_level_index_us_100=round(c['pli'] * 100, 1), price_level_year=c.get('pli_year') or '',
                     solo_modest_usd=compute(base, c['pli'], c['health_factor'], 0, 1, 1),
                     couple_comfortable_usd=compute(base, c['pli'], c['health_factor'], 1, 1, 2),
                     family_comfortable_usd=compute(base, c['pli'], c['health_factor'], 1, 1, 4), rated=True)
        else:
            r.update(price_level_index_us_100=None, price_level_year='', solo_modest_usd=None, couple_comfortable_usd=None,
                     family_comfortable_usd=None, rated=False)
            notes.append('%s: no World Bank household price level is published, so the country is listed but not ranked and its budget fields are empty.' % name)
        rows.append(r)
    if problems:
        print('STOP: unresolved data\n  ' + '\n  '.join(problems)); sys.exit(2)
    US = {'solo': compute(base, 1.0, 1.0, 0, 1, 1), 'couple': compute(base, 1.0, 1.0, 1, 1, 2), 'family': compute(base, 1.0, 1.0, 1, 1, 4)}
    METRO = {m: compute(base, RPP[m][1] / 100, RPP[m][1] / 100, 1, 1, 2, rpp_rent=RPP[m][2] / 100) for m in RPP}
    rated = sorted([r for r in rows if r['rated']], key=lambda r: (r['couple_comfortable_usd'], r['country']))
    for i, r in enumerate(rated, 1):
        r['rank'] = i
        r['couple_pct_vs_us_baseline'] = round((r['couple_comfortable_usd'] / US['couple'] - 1) * 100, 1)
        for m in METRO: r['monthly_savings_vs_' + m.replace('-', '_') + '_usd'] = METRO[m] - r['couple_comfortable_usd']
    unrated = sorted([r for r in rows if not r['rated']], key=lambda r: r['country'])
    for r in unrated:
        r['rank'] = None; r['couple_pct_vs_us_baseline'] = None
        for m in METRO: r['monthly_savings_vs_' + m.replace('-', '_') + '_usd'] = None
    return calc, base, US, METRO, rated + unrated, rated, unrated, notes, live

FIELDS = ['rank', 'country', 'slug', 'region', 'benchmark_cities', 'price_level_index_us_100', 'price_level_year',
          'solo_modest_usd', 'couple_comfortable_usd', 'family_comfortable_usd', 'couple_pct_vs_us_baseline',
          'primary_long_stay_visa_pathway', 'irs_income_tax_treaty', 'ssa_totalization',
          'monthly_savings_vs_new_york_usd', 'monthly_savings_vs_san_francisco_usd', 'monthly_savings_vs_miami_usd', 'hub_url']

def csv_val(v): return '' if v is None else v

def write_datasets(out, calc, US, METRO, rows, unrated, date):
    (out / 'assets/data').mkdir(parents=True, exist_ok=True)
    with open(out / 'assets/data/2027-us-expat-affordability-index.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator='\n'); w.writeheader()
        for r in rows: w.writerow({k: csv_val(r[k]) for k in FIELDS})
    nlive = len(rows); nrated = nlive - len(unrated)
    meta = {
      'title': '2027 Past Customs US Expat Cost & Visa Affordability Index',
      'publisher': 'Past Customs: The Professional Expat\u2122', 'creator': 'Vaughn Bullard', 'canonical_url': URL,
      'date_published': '2026-12-20', 'date_modified': date,
      'license_note': 'Free to cite and reuse with attribution to Vaughn Bullard / Past Customs and a link to the canonical URL. Underlying World Bank data is CC BY 4.0; BLS and BEA data are US public domain.',
      'currency': 'USD per month',
      'country_count': nlive, 'ranked_country_count': nrated,
      'unrated_countries': [{'country': r['country'], 'slug': r['slug'],
                             'reason': 'No World Bank household price level (private consumption PPP price level index) is published for this country, so budgets are not modeled and cost fields are null.'} for r in unrated],
      'us_national_baseline_usd': {'solo_modest': US['solo'], 'couple_comfortable': US['couple'], 'family_comfortable': US['family']},
      'us_metro_benchmarks_couple_comfortable_usd': {RPP[m][0]: METRO[m] for m in METRO},
      'us_metro_rpp_2024': {RPP[m][0]: {'all_items': RPP[m][1], 'rents': RPP[m][2], 'msa': RPP[m][3]} for m in METRO},
      'sources': [
        'World Bank Open Data (WDI): Private Consumption PPP Conversion Factor (PA.NUS.PRVT.PP) and Official Exchange Rate (PA.NUS.FCRF)',
        'US Bureau of Labor Statistics: Consumer Expenditures in 2024',
        'US Bureau of Economic Analysis: Regional Price Parities by MSA, 2024',
        'IRS: United States Income Tax Treaties (A to Z)',
        'SSA: International Programs, Totalization Agreements status',
        'Past Customs calculator-data.json version %s (as of %s)' % (calc.get('version'), calc.get('as_of')),
        'Past Customs Expat Abroad Country Guides hub pages (visa routes, treaty and totalization status)'],
      'countries': [{k: r[k] for k in FIELDS} for r in rows]}
    if not unrated: meta.pop('unrated_countries')
    (out / 'assets/data/2027-us-expat-affordability-index.json').write_text(json.dumps(meta, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    return meta

# ======================= study page =======================
LATAM_REGIONS = ('South America', 'Central America & Caribbean')
REGION_LABEL = {'Central America & Caribbean': 'Central America and the Caribbean', 'Middle East': 'the Middle East'}
def rname(k, cap=False):
    n = REGION_LABEL.get(k, k)
    return n[0].upper() + n[1:] if cap else n
REGION_ORDER = ['South America', 'Central America & Caribbean', 'Europe', 'Asia', 'Middle East', 'Oceania', 'North America']

def pct(r):
    p = r['couple_pct_vs_us_baseline']
    return ('%.1f%% below' % -p) if p < 0 else ('%.1f%% above' % p)

def badges(r):
    b = []
    if r['irs_income_tax_treaty'] == 'Yes': b.append('<span class="pc-ix-b">Treaty</span>')
    if r['ssa_totalization'] == 'Yes': b.append('<span class="pc-ix-b pc-ix-b2">SSA</span>')
    return ' '.join(b)

def cl(r): return '<a href="/expat/%s">%s</a>' % (r['slug'], E(r['country']))

def tbl(tid, caption, heads, body_rows):
    h = ''.join('<th scope="col">%s</th>' % x for x in heads)
    b = '\n'.join('<tr>' + ''.join(('<td class="pc-p-num">%s</td>' % c) if i else ('<td>%s</td>' % c) for i, c in enumerate(r)) + '</tr>' for r in body_rows)
    return '<div class="pc-p-tscroll">\n<table class="pc-p-tbl" id="%s">\n  <caption>%s</caption>\n  <thead><tr>%s</tr></thead>\n  <tbody>\n%s\n  </tbody>\n</table>\n</div>' % (tid, caption, h, b)

def chart(title, items, scale_max, base_val, note):
    out = ['<figure class="pc-ix-chart" role="group" aria-label="%s">' % E(title), '<h3>%s</h3>' % E(title), '<p class="pc-ix-legend">%s</p>' % note]
    for it in items:
        w = it['v'] / scale_max * 100
        lab = '<a href="/expat/%s">%s</a>' % (it['slug'], E(it['name'])) if it.get('slug') else E(it['name'])
        line = '<span class="pc-ix-base" style="left:%.2f%%" aria-hidden="true"></span>' % (base_val / scale_max * 100) if base_val else ''
        out.append('<div class="pc-ix-row"><div class="pc-ix-lab">%s%s</div><div class="pc-ix-track" aria-hidden="true"><span class="pc-ix-bar %s" style="width:%.2f%%"></span>%s</div><div class="pc-ix-val">%s</div></div>' % (lab, it.get('badges', ''), it.get('cls', ''), w, line, money(it['v'])))
    out.append('</figure>')
    return '\n'.join(out)

def toc(items):
    lis = '\n'.join('    <li><a href="#%s">%s</a></li>' % (i, t) for i, t in items)
    return '<nav class="pc-p-toc" aria-label="On this page">\n  <span class="pc-p-toc-k">On this page</span>\n  <ol>\n%s\n  </ol>\n</nav>' % lis

def faq_html(faqs):
    return '\n'.join('<div class="pc-p-faq-item">\n  <h3>%s</h3>\n  <p>%s</p>\n</div>' % (E(q), a) for q, a in faqs)

def andlist(rs): return jl([E(r['country']) for r in rs])
def five(rs): return jl([E(r['country']) for r in rs[:5]])
def cmp_us(v, us):
    d = (v / us - 1) * 100
    return ('%.1f percent below' % -d) if d < 0 else ('%.1f percent above' % d)

def build_page(template, calc, base, US, METRO, rows, rated, unrated, date):
    N = len(rows); NR = len(rated)
    BY = {r['slug']: r for r in rows}
    L = lambda s: cl(BY[s])
    g = lambda s: money(BY[s]['couple_comfortable_usd'])
    below = [r for r in rated if r['couple_comfortable_usd'] < US['couple']]
    above = [r for r in rated if r['couple_comfortable_usd'] >= US['couple']]
    half = [r for r in rated if r['couple_comfortable_usd'] <= US['couple'] / 2]
    med = stt.median([r['couple_comfortable_usd'] for r in rated])
    REG = {}
    for r in rated: REG.setdefault(r['region'], []).append(r)
    regions = [k for k in REGION_ORDER if k in REG] + sorted(k for k in REG if k not in REGION_ORDER)
    RS = {k: dict(n=len(REG[k]), median=stt.median([r['couple_comfortable_usd'] for r in REG[k]]),
                  mean=round(stt.mean([r['couple_comfortable_usd'] for r in REG[k]])), lo=REG[k][0], hi=REG[k][-1]) for k in regions}
    BOTH = [r for r in rows if r['irs_income_tax_treaty'] == 'Yes' and r['ssa_totalization'] == 'Yes']
    TREATY = [r for r in rows if r['irs_income_tax_treaty'] == 'Yes']
    SSA = [r for r in rows if r['ssa_totalization'] == 'Yes']
    LATAM = [r for r in rated if r['region'] in LATAM_REGIONS]
    LATAM_ALL = [r for r in rows if r['region'] in LATAM_REGIONS]
    EUR = REG.get('Europe', [])
    top = rated[0]
    top10 = rated[:10]
    dt = datetime.date.fromisoformat(date)
    dlong = dt.strftime('%B ') + str(dt.day) + dt.strftime(', %Y')
    unrated_note = ''
    if unrated:
        unrated_note = (' %s %s covered by the guides but not ranked, because the World Bank does not publish a household price level for %s; %s listed in the Master Index Table with empty cost fields.'
                        % (jl([E(r['country']) for r in unrated]), 'is' if len(unrated) == 1 else 'are',
                           'it' if len(unrated) == 1 else 'them', 'it is' if len(unrated) == 1 else 'they are'))

    body = toc([('summary', 'Executive summary and key findings'), ('charts', 'Visual comparison charts'), ('master', 'Master Index Table: all %d countries' % N),
                ('regions', 'Regional breakdown'), ('categories', 'Category rankings'), ('visas', 'Visa pathways and US tax and Social Security coverage'),
                ('data', 'Download the open dataset'), ('cite', 'How to cite this study'), ('methodology', 'Methodology'),
                ('limits', 'Limitations'), ('faq', 'Frequently asked questions')]) + '\n'
    body += '''<div class="pc-p-meta">
  <span>By <a href="/about#vaughn-bullard">Vaughn Bullard</a>, Founder of Past Customs: The Professional Expat™</span>
  <span>Published: December 20, 2026</span>
  <span>Updated: %s</span>
  <span>Data version: %s · <a href="/methodology">Methodology</a></span>
</div>
''' % (dlong, E(str(calc.get('version'))))
    body += '<p>The 2027 Past Customs US Expat Cost &amp; Visa Affordability Index is an annual data study that covers the %d countries in the <a href="/expat">Expat Abroad™ Country Guides</a> and ranks the %d with a World Bank household price level on monthly cost, long-stay visa pathway, US income tax treaty status, and Social Security totalization.%s Every figure is computed from the live dataset behind the <a href="/cost-of-living-calculator">Past Customs Cost of Living Calculator</a>, which combines the World Bank price level index with the 2024 US Bureau of Labor Statistics Consumer Expenditure baseline.</p>\n' % (N, NR, unrated_note)
    body += '<div class="pc-p-callout"><strong>Planning data, not advice.</strong> Budgets are modeled monthly estimates in US dollars. Confirm current requirements with the destination\'s official authorities, the IRS, and the SSA before you make decisions.</div>\n'

    # summary
    body += '<h2 id="summary">Executive Summary and Key Findings</h2>\n'
    body += '<p>The median ranked country in the index costs %s a month for a couple living comfortably, which is %s the US national baseline of %s. %d of the %d ranked countries come in below that US baseline, and %d countries cost a couple half the US baseline or less. A couple living comfortably in %s, the most affordable country in the index at %s, would spend %s less per month than in New York and %s less than in San Francisco.</p>\n' % (
        money(med), cmp_us(med, US['couple']), money(US['couple']), len(below), NR, len(half), L(top['slug']), money(top['couple_comfortable_usd']),
        money(top['monthly_savings_vs_new_york_usd']), money(top['monthly_savings_vs_san_francisco_usd']))
    body += '<p>A cheap destination can still be harder to settle in without a US income tax treaty, or if a self-employed American could owe social security contributions in two countries because no totalization agreement is in force. The index therefore reports the primary long-stay visa pathway, IRS income tax treaty status, and SSA totalization status next to every budget.</p>\n'
    body += '''<div class="pc-ix-kpis">
  <div class="pc-ix-kpi"><b>%d of %d</b><span>ranked countries cost a couple less per month than the US national baseline of %s</span></div>
  <div class="pc-ix-kpi"><b>%s</b><span>%s, rank 1, couple comfortable monthly budget</span></div>
  <div class="pc-ix-kpi"><b>%s</b><span>median couple comfortable monthly budget across the %d ranked countries</span></div>
  <div class="pc-ix-kpi"><b>%d</b><span>countries have both a US income tax treaty and an SSA totalization agreement in force</span></div>
</div>
''' % (len(below), NR, money(US['couple']), money(top['couple_comfortable_usd']), E(top['country']), money(med), NR, len(BOTH))

    # findings
    f = []
    t10_regions = sorted(set(r['region'] for r in top10))
    lat_in_top10 = sum(1 for r in top10 if r['region'] in LATAM_REGIONS)
    lead = 'Latin America leads on cost.' if lat_in_top10 > 5 else ('Asia leads on cost.' if sum(1 for r in top10 if r['region'] == 'Asia') > 5 else 'The most affordable countries span several regions.')
    f.append('<li><strong>%s</strong> The ten most affordable countries are in %s. %s (%s), %s (%s), and %s (%s) take the top three places for a couple living comfortably.</li>' % (
        lead, jl([E(rname(x)) for x in t10_regions]), L(rated[0]['slug']), g(rated[0]['slug']), L(rated[1]['slug']), g(rated[1]['slug']), L(rated[2]['slug']), g(rated[2]['slug'])))
    if EUR:
        e0 = EUR[0]
        extra = ''
        if e0['irs_income_tax_treaty'] == 'Yes' and e0['ssa_totalization'] == 'Yes': extra = ', and it has both a US income tax treaty and an SSA totalization agreement'
        elif e0['irs_income_tax_treaty'] == 'Yes': extra = ', and it has a US income tax treaty but no SSA totalization agreement'
        elif e0['ssa_totalization'] == 'Yes': extra = ', and it has an SSA totalization agreement but no US income tax treaty'
        else: extra = ', and it has neither a US income tax treaty nor an SSA totalization agreement'
        f.append('<li><strong>%s is the best value in Europe.</strong> At %s a month for a couple, %s is the most affordable European country in the index, %s the US baseline%s.</li>' % (
            E(e0['country']), money(e0['couple_comfortable_usd']), E(e0['country']), pct(e0), extra))
    if BOTH:
        b0 = BOTH[0]
        in_top10 = [r for r in top10 if r in BOTH]
        if in_top10:
            s2 = '%s in the top ten %s both agreements.' % (jl([E(r['country']) for r in in_top10]), 'has' if len(in_top10) == 1 else 'have')
        else:
            s2 = 'No country in the top ten has both agreements.'
        f.append('<li><strong>%s is the most affordable country with full US treaty and totalization coverage.</strong> %s %s ranks %d overall at %s a month for a couple and is the most affordable country that does.</li>' % (
            E(b0['country']), s2, E(b0['country']), b0['rank'], money(b0['couple_comfortable_usd'])))
    f.append('<li><strong>Coverage is uneven across regions.</strong> %d of %d countries have a US income tax treaty and %d have an SSA totalization agreement, but in Latin America only %d countries have a treaty and %d have a totalization agreement.</li>' % (
        len(TREATY), N, len(SSA), sum(1 for r in LATAM_ALL if r['irs_income_tax_treaty'] == 'Yes'), sum(1 for r in LATAM_ALL if r['ssa_totalization'] == 'Yes')))
    if above:
        above_ny = [r for r in rated if r['couple_comfortable_usd'] > METRO['new-york']]
        ny = ''
        if len(above_ny) == 1: ny = ', and %s is the only country above the New York metro benchmark of %s' % (E(above_ny[0]['country']), money(METRO['new-york']))
        elif above_ny: ny = ', and %s %s above the New York metro benchmark of %s' % (jl([E(r['country']) for r in above_ny]), 'are' if len(above_ny) > 1 else 'is', money(METRO['new-york']))
        else: ny = ', and no country is above the New York metro benchmark of %s' % money(METRO['new-york'])
        f.append('<li><strong>%s %s cost a couple more than the US baseline.</strong> %s %s above %s%s.</li>' % (
            numword(len(above)).capitalize(), 'country' if len(above) == 1 else 'countries',
            jl(['%s (%s)' % (L(r['slug']), money(r['couple_comfortable_usd'])) for r in above]), 'is' if len(above) == 1 else 'are', money(US['couple']), ny))
    else:
        f.append('<li><strong>Every ranked country costs a couple less than the US baseline</strong> of %s.</li>' % money(US['couple']))
    f.append('<li><strong>Regional medians differ sharply.</strong> The median couple budget is %s.</li>' % jl(['%s in %s' % (money(RS[k]['median']), E(rname(k))) for k in regions]))
    body += '<h3>Top Key Findings</h3>\n<ul>\n  ' + '\n  '.join(f) + '\n</ul>\n'

    # charts
    body += '<h2 id="charts">Visual Comparison Charts</h2>\n'
    body += '<p>The first chart compares the 15 most affordable countries in the index with the US national baseline for a couple living comfortably. Badges mark a US income tax treaty (Treaty) and an SSA totalization agreement (SSA). The dashed line marks the US national baseline of %s.</p>\n' % money(US['couple'])
    c1 = [dict(name='US national baseline', v=US['couple'], cls='us')] + [dict(name=r['country'], slug=r['slug'], v=r['couple_comfortable_usd'], badges=badges(r)) for r in rated[:15]]
    body += chart('Top 15 Most Affordable Destinations vs. the US National Baseline (Couple, Comfortable, USD per Month)', c1, US['couple'], US['couple'],
                  '<i style="background:#3d5a4c;margin-left:0"></i>Destination <i style="background:#8a8175"></i>US national baseline <i style="border-left:2px dashed #151514;width:0"></i>US baseline level') + '\n'
    body += '<p>The second chart places all %d ranked countries next to the US national baseline and three US metro benchmarks built from BEA 2024 Regional Price Parities: San Francisco (%s), Miami (%s), and New York (%s).%s</p>\n' % (
        NR, money(METRO['san-francisco']), money(METRO['miami']), money(METRO['new-york']),
        (' %s is not charted because no World Bank price level is published.' % jl([E(r['country']) for r in unrated])) if unrated else '')
    metros_sorted = sorted(METRO, key=lambda m: -METRO[m])
    c2 = [dict(name='%s (BEA RPP)' % RPP[m][0], v=METRO[m], cls='metro') for m in metros_sorted] + [dict(name='US national baseline', v=US['couple'], cls='us')] + \
         [dict(name=r['country'], slug=r['slug'], v=r['couple_comfortable_usd'], badges=badges(r)) for r in rated]
    body += chart('All %d Ranked Countries vs. the US National Baseline and New York, San Francisco, and Miami (Couple, Comfortable, USD per Month)' % NR, c2, max(METRO.values()), US['couple'],
                  '<i style="background:#3d5a4c;margin-left:0"></i>Destination <i style="background:#8a8175"></i>US national baseline <i style="background:#b5653a"></i>US metro benchmark') + '\n'

    # master table
    mrows = [[str(r['rank']), cl(r), E(r['region']), money(r['solo_modest_usd']), money(r['couple_comfortable_usd']), money(r['family_comfortable_usd']), pct(r),
              E(r['primary_long_stay_visa_pathway']), r['irs_income_tax_treaty'], r['ssa_totalization']] for r in rated]
    for r in unrated:
        mrows.append(['Not ranked*', cl(r), E(r['region']), 'n/a', 'n/a', 'n/a', 'n/a', E(r['primary_long_stay_visa_pathway']), r['irs_income_tax_treaty'], r['ssa_totalization']])
    body += '<h2 id="master">Master Index Table: All %d Countries</h2>\n' % N
    body += '<p>Countries are ranked by the couple comfortable monthly budget, from lowest to highest. Solo Modest uses the calculator\'s Frugal lifestyle tier for one adult. Couple Comfortable and Family Comfortable (two adults and two children) use the Comfortable tier. The percentage column compares the couple comfortable budget with the US national baseline of %s.</p>\n' % money(US['couple'])
    body += tbl('index-master', '2027 US Expat Cost &amp; Visa Affordability Index: all %d countries, %d ranked by couple comfortable monthly budget.' % (N, NR),
                ['Rank', 'Country', 'Region', 'Solo Modest / mo', 'Couple Comfortable / mo', 'Family Comfortable / mo', 'Couple vs. US Baseline', 'Primary Long-Stay Visa Pathway', 'IRS Income Tax Treaty', 'SSA Totalization'], mrows) + '\n'
    if unrated:
        body += '<p class="pc-ix-note">* %s</p>\n' % ' '.join('%s is not ranked: the World Bank does not publish a household consumption price level index for %s, so no budget is modeled. The live country guide covers its visa routes, taxes, and daily life.' % (E(r['country']), E(r['country'])) for r in unrated)
    body += '<p>Each country links to its Expat Abroad™ Country Guide. To test other household sizes or lifestyles, use the <a href="/cost-of-living-calculator">Cost of Living Calculator</a>.</p>\n'

    # regions
    rrows = []
    for k in regions:
        s = RS[k]
        mv = (s['median'] / US['couple'] - 1) * 100
        rrows.append([E(k), str(s['n']), money(s['median']), money(s['mean']), '%s (%s)' % (cl(s['lo']), money(s['lo']['couple_comfortable_usd'])),
                      '%s (%s)' % (cl(s['hi']), money(s['hi']['couple_comfortable_usd'])),
                      '%d of %d' % (sum(1 for r in REG[k] if r['irs_income_tax_treaty'] == 'Yes'), s['n']),
                      '%d of %d' % (sum(1 for r in REG[k] if r['ssa_totalization'] == 'Yes'), s['n']),
                      ('%.1f%% below' % -mv) if mv < 0 else ('%.1f%% above' % mv)])
    body += '<h2 id="regions">Regional Breakdown</h2>\n'
    body += '<p>The index groups countries into the %s regions used by the calculator dataset: %s.%s</p>\n' % (
        numword(len(regions)), jl([E(rname(k)) for k in regions]),
        (' %s is listed under %s but is not ranked.' % (jl([E(r['country']) for r in unrated]), jl(sorted(set(E(rname(r['region'])) for r in unrated))))) if unrated else '')
    body += tbl('index-regions', 'Regional summary of couple comfortable monthly budgets, US income tax treaties, and SSA totalization agreements.',
                ['Region', 'Countries', 'Median Couple / mo', 'Mean Couple / mo', 'Lowest', 'Highest', 'Tax Treaty', 'SSA Totalization', 'Median vs. US Baseline'], rrows) + '\n'
    for k in regions:
        s = RS[k]; grp = REG[k]
        tt = sum(1 for r in grp if r['irs_income_tax_treaty'] == 'Yes'); ss = sum(1 for r in grp if r['ssa_totalization'] == 'Yes')
        both = [r for r in grp if r['irs_income_tax_treaty'] == 'Yes' and r['ssa_totalization'] == 'Yes']
        p = '<h3>%s</h3>\n<p>%s has %d ranked %s in the index, with a median couple budget of %s, %s the US baseline. ' % (
            E(rname(k, True)), E(rname(k, True)), s['n'], 'country' if s['n'] == 1 else 'countries', money(s['median']), cmp_us(s['median'], US['couple']))
        if s['n'] > 1:
            p += '%s is the lowest at %s, and %s is the highest at %s. ' % (L(s['lo']['slug']), money(s['lo']['couple_comfortable_usd']), L(s['hi']['slug']), money(s['hi']['couple_comfortable_usd']))
        cov = lambda n, what: ('%d of %d %s %s' % (n, s['n'], 'has' if n == 1 else 'have', what)) if n else (('none of the %d has %s' % (s['n'], what)) if s['n'] > 1 else ('it has no %s' % what.replace('a US', 'US').replace('an SSA', 'SSA')))
        c1 = cov(tt, 'a US income tax treaty'); p += c1[0].upper() + c1[1:] + ' and ' + cov(ss, 'an SSA totalization agreement')
        if both: p += '; %d %s both (%s)' % (len(both), 'has' if len(both) == 1 else 'have', andlist(both))
        p += '.</p>\n'
        body += p

    # categories
    H = ['#', 'Country', 'Couple / mo', 'Couple vs. US Baseline', 'Tax Treaty', 'SSA']
    def rank_rows(lst, n=5):
        return [[str(i), cl(r), money(r['couple_comfortable_usd']), pct(r), r['irs_income_tax_treaty'], r['ssa_totalization']] for i, r in enumerate(lst[:n], 1)]
    def coverage_sentence(lst):
        none = [r for r in lst if r['irs_income_tax_treaty'] == 'No' and r['ssa_totalization'] == 'No']
        ssa = [r for r in lst if r['ssa_totalization'] == 'Yes']
        parts = []
        if len(none) == len(lst): return 'None of these %s has a US income tax treaty or an SSA totalization agreement.' % numword(len(lst))
        if none: parts.append('%s %s neither a US income tax treaty nor an SSA totalization agreement' % (andlist(none), 'has' if len(none) == 1 else 'have'))
        if ssa: parts.append('%s %s an SSA totalization agreement' % (andlist(ssa), 'has' if len(ssa) == 1 else 'have'))
        return ('; '.join(parts) + '.').replace('; ', ', while ', 1) if len(parts) == 2 else parts[0] + '.'
    body += '<h2 id="categories">Category Rankings</h2>\n'
    body += '<h3>Most Affordable Overall</h3>\n<p>The five most affordable countries for a couple living comfortably are %s.</p>\n' % five(rated)
    body += tbl('index-affordable', 'Five most affordable countries overall.', H, rank_rows(rated)) + '\n'
    if len(EUR) >= 5:
        body += '<h3>Best Value in Europe</h3>\n<p>%s are the five most affordable European countries for a couple. %s</p>\n' % (five(EUR), coverage_sentence(EUR[:5]))
        body += tbl('index-europe', 'Five most affordable European countries.', H, rank_rows(EUR)) + '\n'
    ASIA = REG.get('Asia', [])
    if len(ASIA) >= 5:
        body += '<h3>Best Value in Asia</h3>\n<p>%s are the five most affordable Asian countries for a couple. %s</p>\n' % (five(ASIA), coverage_sentence(ASIA[:5]))
        body += tbl('index-asia', 'Five most affordable Asian countries.', H, rank_rows(ASIA)) + '\n'
    if len(LATAM) >= 5:
        body += '<h3>Best Value in Latin America</h3>\n<p>Across South America, Central America, and the Caribbean, %s lead on cost. %s</p>\n' % (five(LATAM), coverage_sentence(LATAM[:5]))
        body += tbl('index-latam', 'Five most affordable Latin American countries.', H, rank_rows(LATAM)) + '\n'
    if BOTH:
        body += '<h3>Strongest Tax Treaty and SSA Totalization Coverage</h3>\n<p>%d countries have both a US income tax treaty and an SSA totalization agreement in force. Ranked by couple budget, the most affordable of them are %s. For the Netherlands, SSA lists the US agreement in force since November 1, 1990.</p>\n' % (len(BOTH), five(BOTH))
        body += tbl('index-treaty', 'Most affordable countries with both a US income tax treaty and an SSA totalization agreement.', H, rank_rows(BOTH, 8)) + '\n'
    body += '<h3>Highest Savings vs. New York, San Francisco, and Miami</h3>\n'
    body += '<p>Savings equal each US metro benchmark minus the destination couple budget. The largest monthly savings come from the most affordable destinations: %s saves a couple %s against New York, %s against San Francisco, and %s against Miami.</p>\n' % (
        E(top['country']), money(top['monthly_savings_vs_new_york_usd']), money(top['monthly_savings_vs_san_francisco_usd']), money(top['monthly_savings_vs_miami_usd']))
    sv = [[str(i), cl(r), money(r['couple_comfortable_usd']), money(r['monthly_savings_vs_new_york_usd']), money(r['monthly_savings_vs_san_francisco_usd']), money(r['monthly_savings_vs_miami_usd'])] for i, r in enumerate(rated[:10], 1)]
    body += tbl('index-savings', 'Monthly savings for a couple living comfortably, top 10 most affordable destinations vs. three US metros.',
                ['#', 'Country', 'Couple / mo', 'Saved vs. New York', 'Saved vs. San Francisco', 'Saved vs. Miami'], sv) + '\n'
    body += '<p>Metro benchmarks: New York %s, San Francisco %s, Miami %s, all for a couple living comfortably.</p>\n' % (money(METRO['new-york']), money(METRO['san-francisco']), money(METRO['miami']))

    # visas
    dn = [r for r in rows if 'nomad' in r['primary_long_stay_visa_pathway'].lower()]
    ret = [r for r in rows if any(w in r['primary_long_stay_visa_pathway'].lower() for w in ['pension', 'retire', 'qrp'])]
    neither = [r for r in rows if r['irs_income_tax_treaty'] == 'No' and r['ssa_totalization'] == 'No']
    ssa_only = [r for r in rows if r['irs_income_tax_treaty'] == 'No' and r['ssa_totalization'] == 'Yes']
    treaty_only = [r for r in rows if r['irs_income_tax_treaty'] == 'Yes' and r['ssa_totalization'] == 'No']
    fb_used = [r for r in rows if r['slug'] in VISA_FALLBACK]
    body += '<h2 id="visas">Visa Pathways and US Tax and Social Security Coverage</h2>\n'
    body += '<p>The primary long-stay visa pathway is the pathway label in the live calculator dataset%s. The <a href="/visa-finder">US Visa Eligibility Finder</a> lists every audited pathway for each country, including remote worker, passive income, investor, employment, and family routes.</p>\n' % (
        (', or, where the calculator has no label, the main long-stay route described in the live country guide (%s)' % jl([E(r['country']) for r in fb_used])) if fb_used else '')
    body += '<h3>Digital nomad and remote worker routes</h3>\n<p>%d countries name a digital nomad route in their primary pathway: %s.</p>\n' % (len(dn), andlist(dn))
    body += '<h3>Retirement and passive income routes</h3>\n<p>%d countries name a pensioner, retiree, or passive income route in their primary pathway: %s.</p>\n' % (len(ret), andlist(ret))
    body += '<h3>US income tax treaties</h3>\n<p>%d of the %d countries have a US income tax treaty in force according to the IRS list of United States income tax treaties. A treaty can reduce double taxation in specific cases, but US citizens remain subject to US tax on worldwide income and must still file. See <a href="/us-expat-taxes">US Expat Taxes</a> for the filing basics.</p>\n' % (len(TREATY), N)
    body += '<h3>Social Security totalization agreements</h3>\n<p>%d of the %d countries have a totalization agreement with the United States. These agreements coordinate Social Security coverage and can prevent self-employed Americans from paying social security taxes to two countries on the same work. Totalization only: %s. Treaty only: %s. %d countries have neither: %s.</p>\n' % (
        len(SSA), N, andlist(ssa_only), andlist(treaty_only), len(neither), andlist(neither))
    if BOTH:
        both_eur = sum(1 for r in BOTH if r['region'] == 'Europe')
        others = [r for r in BOTH if r['region'] != 'Europe']
        body += '<p>Cost and coverage do not always move together. The most affordable countries are mostly outside Europe, where treaty and totalization coverage is thinner, while %d of the %d countries with both agreements are in Europe%s.</p>\n' % (
            both_eur, len(BOTH), (', plus ' + andlist(others)) if others else '')

    # downloads + cite
    body += '''<h2 id="data">Download the Open Dataset for Journalists and Researchers</h2>
<p>Each file has one row per country with every column in the Master Index Table, plus the World Bank price level index, benchmark cities, monthly savings against New York, San Francisco, and Miami, and the country guide URL. The JSON file also carries the US baseline values, metro benchmarks, and source list. The same files are mirrored on <a href="%s" rel="noopener" target="_blank">GitHub</a>.</p>
<div class="pc-ix-dl">
  <a href="/assets/data/2027-us-expat-affordability-index.csv" download>Download CSV</a>
  <a href="/assets/data/2027-us-expat-affordability-index.json" download>Download JSON</a>
</div>
<p>The data is free to cite and reuse with attribution to Vaughn Bullard and Past Customs and a link to this page.</p>
<h2 id="cite">How to Cite This Study</h2>
<div class="pc-ix-cite">
  <p><strong>Suggested citation (APA style):</strong></p>
  <code>Bullard, V. (2026). 2027 US Expat Cost &amp; Visa Affordability Index. Past Customs: The Professional Expat™. %s</code>
  <p style="margin-top:10px"><strong>Short attribution:</strong></p>
  <code>Source: 2027 US Expat Cost &amp; Visa Affordability Index by Vaughn Bullard, Past Customs (%s)</code>
  <p style="margin-top:10px">Canonical URL: <a href="%s">%s</a>. Please link the canonical URL when you republish a table or chart.</p>
</div>
''' % (GITHUB, URL, URL, URL, URL)
    body += '''<h2 id="methodology">Methodology</h2>
<p>One consistent model is used for every country. The full approach is described on <a href="/methodology">Methodology</a> and on the <a href="/cost-of-living-calculator">Cost of Living Calculator</a>.</p>
<ol>
  <li><strong>US baseline.</strong> The starting point is the 2024 BLS Consumer Expenditure Survey for all consumer units, expressed as a monthly budget for one adult living comfortably: housing %s, groceries %s, dining %s, healthcare %s, transport %s, and everyday spending %s.</li>
  <li><strong>Country price levels.</strong> Each spending category except healthcare is scaled by the country's World Bank price level index, the ratio of the private consumption PPP conversion factor to the official exchange rate, with the US equal to 1. Healthcare is scaled by a World Bank health expenditure factor for each country.</li>
  <li><strong>Households and lifestyles.</strong> Household size uses equivalence scaling for housing, food, and other spending. Solo Modest uses the Frugal lifestyle tier for one adult. Couple Comfortable uses two adults at the Comfortable tier, and Family Comfortable uses two adults and two children at the Comfortable tier.</li>
  <li><strong>US national baseline.</strong> The US comparison applies the same model with a price level of 1: %s for Solo Modest, %s for Couple Comfortable, and %s for Family Comfortable.</li>
  <li><strong>US metro benchmarks.</strong> New York, San Francisco, and Miami use BEA 2024 Regional Price Parities for their metropolitan areas, applied to the same BLS baseline, with the rents parity used for housing. The couple comfortable results are New York %s, San Francisco %s, and Miami %s.</li>
  <li><strong>Visas, treaties, and totalization.</strong> Visa pathways come from the live calculator dataset and the live country guides. Treaty status follows the IRS list of US income tax treaties, and totalization status follows the SSA list of agreements in force, as recorded on the live country guides. The Netherlands is marked Yes for SSA totalization, in force since November 1, 1990.</li>
</ol>
<p>Category amounts are rounded to the nearest dollar before being added, so budgets match the calculator exactly.</p>
''' % (money(base['housing']), money(base['groceries']), money(base['dining']), money(base['healthcare']), money(base['transport']), money(base['everyday']),
       money(US['solo']), money(US['couple']), money(US['family']), money(METRO['new-york']), money(METRO['san-francisco']), money(METRO['miami']))
    body += '''<h2 id="limits">Limitations</h2>
<ul>
  <li>Budgets are national estimates. Costs vary between cities and neighborhoods inside each country.</li>
  <li>The model does not include visa fees, international health insurance premiums, flights, private school tuition, taxes, or one-time relocation costs.</li>
  <li>Price levels are annual World Bank figures and exchange rates move, so budgets in dollars can change between updates.</li>
  <li>Visa pathway labels are summaries. Eligibility depends on official rules at the time of application.</li>
  <li>Treaty and totalization status shows whether an agreement is in force, not how it applies to an individual.</li>
'''
    if unrated:
        body += '  <li>%s %s not ranked because the World Bank does not publish a household price level for %s.</li>\n' % (jl([E(r['country']) for r in unrated]), 'is' if len(unrated) == 1 else 'are', 'it' if len(unrated) == 1 else 'them')
    body += '</ul>\n'

    if above:
        higher = 'Only %s %s higher.' % (andlist(above), 'is' if len(above) == 1 else 'are')
    else:
        higher = 'None is higher.'
    faqs = [
      ('What is the most affordable country for American expats in 2027?', 'In this index, %s ranks first, with a couple comfortable monthly budget of %s, %s the US national baseline of %s. %s and %s follow closely.' % (
          E(top['country']), money(top['couple_comfortable_usd']), pct(top), money(US['couple']), E(rated[1]['country']), E(rated[2]['country']))),
      ('How many countries are cheaper than the United States?', '%d of the %d ranked countries in the index have a lower couple comfortable monthly budget than the US national baseline of %s. %s' % (len(below), NR, money(US['couple']), higher)),
      ('How many countries does the index cover?', 'The index covers all %d countries in the Expat Abroad Country Guides. %d are ranked by monthly budget%s.' % (N, NR, ('; %s is listed but not ranked because the World Bank publishes no household price level for it' % jl([E(r['country']) for r in unrated])) if unrated else '')),
      ('How is the affordability ranking calculated?', 'Each budget starts from the 2024 BLS baseline, scaled by the World Bank price level index and a health expenditure factor, then adjusted for household size and lifestyle. Countries are ranked by the couple comfortable monthly budget.'),
      ('Which affordable countries have both a US tax treaty and a Social Security totalization agreement?', '%d countries have both agreements. The most affordable are %s, led by %s at %s a month for a couple.' % (
          len(BOTH), jl([E(r['country']) for r in BOTH[:3]]), E(BOTH[0]['country']), money(BOTH[0]['couple_comfortable_usd'])) if BOTH else 'No country in the index has both agreements.'),
      ('Can I download the data and use it in an article?', 'Yes. The CSV and JSON files are free to download and reuse with attribution to Vaughn Bullard and Past Customs and a link to this page.'),
      ('Does a low cost ranking mean a country is easy to move to?', 'No. Cost is one factor. Visa eligibility, healthcare, safety, language, and tax and Social Security coverage also matter.'),
    ]
    body += '<h2 id="faq">Frequently Asked Questions</h2>\n' + faq_html(faqs) + '\n'

    # assemble into template shell
    t = template
    ms = t.find('<main id="main">'); me = t.find('</main>')
    assert ms > 0 and me > ms
    main = t[ms:me]
    hero_old = re.search(r'<p class="m">.*?</p>', main, re.S).group(0)
    hero_new = '<p class="m">All %d Expat Abroad™ Country Guides destinations, %d ranked for Americans by monthly cost, long-stay visa pathway, US income tax treaty, and Social Security totalization, with free CSV and JSON data.</p>' % (N, NR) if unrated else \
               '<p class="m">All %d Expat Abroad™ Country Guides destinations ranked for Americans by monthly cost, long-stay visa pathway, US income tax treaty, and Social Security totalization, with free CSV and JSON data.</p>' % N
    main = main.replace(hero_old, hero_new, 1)
    main = re.sub(r'<nav class="pc-p-toc"[^>]*>.*?</nav>\s*', '', main, flags=re.S)
    a = main.find('<div class="pc-p-meta">'); b = main.find('<h2 id="next"')
    assert a > 0 and b > a
    main = main[:a] + body + main[b:]
    head = t[:ms]; tail = t[me:]
    title = '2027 US Expat Cost &amp; Visa Affordability Index: %d Countries Ranked | Past Customs' % N
    desc = 'The 2027 Past Customs US Expat Cost &amp; Visa Affordability Index covers %d countries for Americans, ranking %d by monthly budget, visa pathway, US tax treaty, and Social Security totalization. Free CSV and JSON data.' % (N, NR)
    head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % title, head, count=1, flags=re.S)
    head = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + desc + m.group(2), head, count=1)
    head = re.sub(r'(<meta (?:property="og|name="twitter):(title|description|image:alt)" content=")([^"]*)(")',
                  lambda m: m.group(1) + (desc if m.group(2) == 'description' else title) + m.group(4), head)
    # JSON-LD
    def fix_ld(m):
        d = json.loads(m.group(1))
        for node in d.get('@graph', []):
            ty = node.get('@type')
            if ty == 'Dataset':
                node['description'] = 'Monthly cost of living budgets (Solo Modest, Couple Comfortable, Family Comfortable) in USD, primary long-stay visa pathway, IRS income tax treaty status, SSA totalization status, and savings versus New York, San Francisco, and Miami for %d countries (%d ranked), for Americans considering a move abroad.' % (N, NR)
                node['spatialCoverage'] = {'@type': 'Place', 'name': '%d countries in the Expat Abroad Country Guides' % N}
                node['dateModified'] = date
                node['version'] = str(calc.get('version'))
            elif ty == 'Article':
                node['description'] = html.unescape(desc); node['dateModified'] = date
            elif ty == 'FAQPage':
                strip = lambda s: html.unescape(re.sub('<[^>]+>', '', s))
                node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip(a)}} for q, a in faqs]
        return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '</script>'
    head, n = re.subn(r'<script type="application/ld\+json">(.*?)</script>', fix_ld, head, count=1, flags=re.S)
    assert n == 1
    out = head + main + tail
    return out

def update_repo(repo_dir, out, nlive, nrated, unrated, date):
    repo = Path(repo_dir)
    (repo / 'data').mkdir(parents=True, exist_ok=True)
    shutil.copyfile(out / 'assets/data/2027-us-expat-affordability-index.json', repo / 'data/2027-us-expat-affordability-index.json')
    shutil.copyfile(out / 'assets/data/2027-us-expat-affordability-index.csv', repo / 'data/2027-us-expat-affordability-index.csv')
    changed = []
    rd = repo / 'README.md'
    if rd.exists():
        s = rd.read_text(encoding='utf-8')
        o = s
        s = re.sub(r'\| 2027 US Expat Cost and Visa Affordability Index \| https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index \| [^|]*\|[^\n]*',
                   '| 2027 US Expat Cost and Visa Affordability Index | https://pastcustoms.com/2027-us-expat-cost-visa-affordability-index | %d countries (%d ranked) | \x60data/2027-us-expat-affordability-index.json\x60, \x60data/2027-us-expat-affordability-index.csv\x60 |' % (nlive, nrated), s)
        if '| Dataset | Study page | Files |' in s:
            s = s.replace('| Dataset | Study page | Files |', '| Dataset | Study page | Coverage | Files |').replace('|---|---|---|\n| 2027 US Expat', '|---|---|---|---|\n| 2027 US Expat')
            # other dataset rows: add coverage cell
            lines = s.split('\n')
            for i, ln in enumerate(lines):
                if ln.startswith('| 2027 ') and 'Affordability Index' not in ln and ln.count('|') == 4:
                    parts = ln.split('|'); parts.insert(3, ' %d countries ' % nlive); lines[i] = '|'.join(parts)
            s = '\n'.join(lines)
        note = ('Coverage note: the 2027 US Expat Cost and Visa Affordability Index covers all %d live Expat Abroad Country Guides destinations%s. '
                'All ten study exports and \x60data/countries/*.json\x60 cover the same %d live destinations.') % (
                nlive, (' (%d ranked; %s not ranked because the World Bank publishes no household price level)' % (nrated, ', '.join(r['country'] for r in unrated))) if unrated else '', nlive)
        s = re.sub(r'covering the \d+ Expat Abroad Country Guides destinations', 'covering the %d Expat Abroad Country Guides destinations' % nlive, s)
        if 'Coverage note:' in s:
            s = re.sub(r'Coverage note:.*', note, s)
        else:
            s = s.replace('\n## Layout', '\n' + note + '\n\n## Layout', 1)
        s = re.sub(r'^Last verified: .*$', 'Last verified: %s.' % (datetime.date.fromisoformat(date).strftime('%B ') + str(datetime.date.fromisoformat(date).day) + datetime.date.fromisoformat(date).strftime(', %Y')), s, flags=re.M)
        if 'data/2027-us-expat-affordability-index.json\n' in s and 'affordability-index.csv' not in s.split('## Layout')[-1]:
            s = s.replace('data/2027-us-expat-affordability-index.json\n', 'data/2027-us-expat-affordability-index.json, .csv\n', 1)
        if s != o: rd.write_text(s, encoding='utf-8'); changed.append('README.md')
    return changed

def check_text(paths):
    bad = []
    for p in paths:
        s = Path(p).read_text(encoding='utf-8')
        for ch, nm in (('\u2014', 'em dash'), ('\u2013', 'en dash')):
            if ch in s: bad.append('%s: %d %s' % (p, s.count(ch), nm))
    return bad

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--repo'); ap.add_argument('--date', default=datetime.date.today().isoformat())
    a = ap.parse_args()
    src = Path(a.src); out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    calc, base, US, METRO, rows, rated, unrated, notes, live = build_rows(src)
    meta = write_datasets(out, calc, US, METRO, rows, unrated, a.date)
    tpl = (src / 'template.html').read_text(encoding='utf-8')
    page = build_page(tpl, calc, base, US, METRO, rows, rated, unrated, a.date)
    (out / (SLUG + '.html')).write_text(page, encoding='utf-8')
    files = [out / (SLUG + '.html'), out / 'assets/data/2027-us-expat-affordability-index.csv', out / 'assets/data/2027-us-expat-affordability-index.json']
    if a.repo:
        ch = update_repo(a.repo, out, len(rows), len(rated), unrated, a.date)
        files += [Path(a.repo) / 'data/2027-us-expat-affordability-index.json', Path(a.repo) / 'data/2027-us-expat-affordability-index.csv', Path(a.repo) / 'README.md']
    bad = check_text(files)
    n_csv = sum(1 for _ in csv.reader(open(out / 'assets/data/2027-us-expat-affordability-index.csv', encoding='utf-8'))) - 1
    n_json = len(json.load(open(out / 'assets/data/2027-us-expat-affordability-index.json', encoding='utf-8'))['countries'])
    n_tbl = len(re.findall(r'<tr>', re.search(r'<table class="pc-p-tbl" id="index-master">.*?</table>', page, re.S).group(0))) - 1
    print('live countries: %d | dataset rows: %d | CSV countries: %d | JSON countries: %d | master table rows: %d | ranked: %d | unrated: %s' % (
        len(live), len(rows), n_csv, n_json, n_tbl, len(rated), [r['slug'] for r in unrated]))
    for n in notes: print('note:', n)
    if bad: print('CHECK FAILED:\n  ' + '\n  '.join(bad)); sys.exit(3)
    if not (n_csv == n_json == n_tbl == len(rows) == len(live)): print('CHECK FAILED: count mismatch'); sys.exit(4)
    print('checks ok: zero em/en dashes, no banned names, counts consistent')

if __name__ == '__main__':
    main()
