#!/usr/bin/env python3
"""Build the first wave of tourist currency-pair pages.

Run from the repo root: python3 scripts/build_pairs.py
Vercel serves the generated HTML as-is, so the output is committed.
"""

import datetime as dt
import json
import urllib.request
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SOURCES = [
    ("USD", "US dollar", "US dollars", "us"),
    ("GBP", "British pound", "British pounds", "gb"),
    ("EUR", "euro", "euros", "eu"),
    ("CAD", "Canadian dollar", "Canadian dollars", "ca"),
    ("AUD", "Australian dollar", "Australian dollars", "au"),
]

DESTINATIONS = {
    "MXN": {
        "one": "Mexican peso",
        "many": "Mexican pesos",
        "flag": "mx",
        "digits": 2,
        "place": "Mexico",
        "points": [
            "Cash pesos help in markets, small shops, and for tips. In cities, cards are widely accepted.",
            "Bank ATMs in town are the usual way to withdraw pesos. Airport exchange desks often price worse than this reference rate.",
            "In sit-down restaurants, a tip of 10–15% is common when service is not already on the bill. This is general practice, not a Tolpar field survey.",
        ],
    },
    "JPY": {
        "one": "Japanese yen",
        "many": "Japanese yen",
        "flag": "jp",
        "digits": 0,
        "place": "Japan",
        "points": [
            "Yen prices in shops are usually whole numbers, so amounts on this page are rounded to the yen.",
            "Cards and transit cards cover a lot of cities. Smaller restaurants and shrines still expect cash.",
            "Tipping is not customary in restaurants. A service charge may already be on the bill, so check before adding more.",
        ],
    },
    "THB": {
        "one": "Thai baht",
        "many": "Thai baht",
        "flag": "th",
        "digits": 2,
        "place": "Thailand",
        "points": [
            "Baht cash still matters for street food, markets, and many taxis. Cards work in malls and hotels.",
            "Bank ATMs are common in cities. Your own bank may add a fee that this page does not know.",
            "Many tourist restaurants already add a service charge. Read the bill before leaving an extra tip.",
        ],
    },
    "TRY": {
        "one": "Turkish lira",
        "many": "Turkish lira",
        "flag": "tr",
        "digits": 2,
        "place": "Turkey",
        "points": [
            "The lira's mid-market rate moves often, so read the date on this page before you exchange.",
            "Cards are common in cities. Cash lira helps in bazaars and smaller cafés.",
            "A tip of about 10% is common in sit-down restaurants when service is not included. This is general practice, not a Tolpar field survey.",
        ],
    },
}

AMOUNTS = (10, 20, 50, 100, 200, 500)


def cross_rate(rates, source, dest):
    return rates[dest] / rates[source]


def money(value, digits):
    return f"{value:,.{digits}f}"


def unit_rate(value):
    return f"{value:,.2f}"


def label(text):
    return text[:1].upper() + text[1:]


def build_pages(rates, updated):
    stamp = f"{updated.day} {updated.strftime('%B %Y')}"
    pages = {}
    for code, one, many, flag in SOURCES:
        for dest, info in DESTINATIONS.items():
            slug = f"{code.lower()}-to-{dest.lower()}"
            rate = cross_rate(rates, code, dest)
            pages[slug] = render_page(code, one, many, flag, dest, info, rate, stamp, int(updated.timestamp()))
    return pages


def render_page(code, one, many, flag, dest, info, rate, stamp, unix):
    digits = info["digits"]
    hundred = money(100 * rate, digits)
    rows = "\n".join(
        f"      <tr><td>{amount} {code}</td><td>{money(amount * rate, digits)} {dest}</td></tr>"
        for amount in AMOUNTS
    )
    points = "\n".join(f"    <li>{escape(point)}</li>" for point in info["points"])
    title = f"1 {code} to {dest} — {label(one)} to {label(info['one'])}"
    lead = (
        f"On {stamp}, 1 {code} = {unit_rate(rate)} {dest} at the mid-market rate. "
        f"100 {many} is about {hundred} {info['many']}."
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)} | Tolpar</title>
<meta name="description" content="{escape(lead)}">
<link rel="canonical" href="https://tolpar.app/{code.lower()}-to-{dest.lower()}/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Tolpar">
<meta property="og:url" content="https://tolpar.app/{code.lower()}-to-{dest.lower()}/">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(lead)}">
<meta property="og:locale" content="en_US">
<meta name="theme-color" content="#0b4f6c">
<link rel="icon" href="/icons/icon.svg" type="image/svg+xml">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-NPC3ZN4JD1"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-NPC3ZN4JD1');</script>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@600;700&family=Golos+Text:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{{--lake:#0b4f6c;--paper:#fff;--ink:#0a1f2b;--mute:#53656f;--line:#d5e2e7;--sun:#ffc93c;--onlake:#eaf3f6}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--lake);color:var(--ink);font:17px/1.5 "Golos Text",system-ui,sans-serif}}
a{{color:inherit}}
.wrap{{max-width:760px;margin:0 auto;padding:20px 16px 48px}}
header{{display:flex;align-items:center;gap:12px;color:var(--onlake);margin-bottom:18px}}
.logo{{width:44px;height:44px;border-radius:14px;background:var(--sun);display:grid;place-items:center;color:#0a1f2b;flex:none;font:700 20px/1 Unbounded,sans-serif;text-decoration:none}}
header a.brand{{font:700 20px/1 Unbounded,sans-serif;text-decoration:none}}
.crumb{{margin-left:auto;font-size:14px;color:#a9c6d2}}
.crumb a{{color:#eaf3f6}}
.card{{background:var(--paper);border-radius:24px;padding:22px 18px 18px}}
h1{{font:700 28px/1.15 Unbounded,sans-serif;letter-spacing:-.02em;margin:0 0 12px}}
.lead{{font-size:18px;margin:0 0 18px}}
.pair{{display:grid;gap:10px}}
@media(min-width:640px){{.pair{{grid-template-columns:1fr 1fr}}}}
label{{display:grid;gap:6px;font-size:13px;font-weight:600;color:var(--mute)}}
label span{{display:flex;align-items:center;gap:8px;color:var(--ink);font:700 14px Unbounded,sans-serif}}
.flag{{width:22px;height:22px;border-radius:50%;object-fit:cover}}
input{{width:100%;border:1px solid var(--line);border-radius:14px;padding:14px 12px;font:600 22px/1.2 "Golos Text",system-ui,sans-serif;color:var(--ink);background:#f4fafb}}
input:focus{{outline:3px solid var(--sun);outline-offset:2px}}
.meta{{margin:14px 0 0;color:var(--mute);font-size:14px}}
table{{width:100%;border-collapse:collapse;margin-top:8px}}
th,td{{text-align:right;padding:10px 8px;border-bottom:1px solid var(--line)}}
th:first-child,td:first-child{{text-align:left}}
th{{font-size:13px;color:var(--mute);font-weight:600}}
h2{{font:700 20px/1.2 Unbounded,sans-serif;margin:28px 0 8px}}
p{{margin:0 0 12px}}
ul{{margin:0 0 12px;padding-left:1.2em}}
li{{margin:6px 0}}
.note{{font-size:14px;color:var(--mute)}}
.home{{display:inline-block;margin-top:8px;background:var(--sun);color:#0a1f2b;text-decoration:none;font-weight:700;border-radius:999px;padding:12px 16px}}
</style>
</head>
<body>
<div class="wrap">
<header>
  <a class="logo" href="https://tolpar.app/" aria-label="Tolpar">T</a>
  <a class="brand" href="https://tolpar.app/">Tolpar</a>
  <div class="crumb"><a href="https://tolpar.app/">Converter</a> / {code} to {dest}</div>
</header>
<article class="card">
  <h1>1 {code} to {dest}</h1>
  <p class="lead" id="lead">{escape(lead)}</p>
  <form class="pair" autocomplete="off">
    <label>You pay
      <span><img class="flag" src="/flags/{flag}.svg" alt="">{escape(label(many))}</span>
      <input id="src" inputmode="decimal" value="100" aria-label="Amount in {escape(many)}">
    </label>
    <label>You get, at the mid-market rate
      <span><img class="flag" src="/flags/{info['flag']}.svg" alt="">{escape(label(info['many']))}</span>
      <input id="dst" inputmode="decimal" value="{hundred}" aria-label="Amount in {escape(info['many'])}">
    </label>
  </form>
  <p class="meta" id="stamp">Mid-market rate from <a href="https://www.exchangerate-api.com">ExchangeRate-API</a>, updated {escape(stamp)}. Rates are for reference only, not financial advice. A bank, card, or airport desk will usually give you less.</p>
  <h2>Common amounts</h2>
  <table>
    <thead><tr><th>{escape(label(many))}</th><th>{escape(label(info['many']))}</th></tr></thead>
    <tbody id="rows">
{rows}
    </tbody>
  </table>
  <h2>Paying in {escape(info['place'])}</h2>
  <ul>
    <li>The number above is the mid-market rate for {code} to {dest}. It is a wholesale reference, not a promise of what an exchange desk will hand you.</li>
{points}
  </ul>
  <p class="note">Your own bank may add a fee on a foreign card or ATM withdrawal. Tolpar does not know that fee.</p>
  <a class="home" href="https://tolpar.app/">Open the full converter</a>
</article>
</div>
<script>
const SRC={json.dumps(code)};
const DST={json.dumps(dest)};
const DIGITS={digits};
let rate={rate};
let stamp={json.dumps(stamp)};
const money=n=>new Intl.NumberFormat('en-US',{{minimumFractionDigits:DIGITS,maximumFractionDigits:DIGITS}}).format(n);
const unit=n=>new Intl.NumberFormat('en-US',{{minimumFractionDigits:2,maximumFractionDigits:2}}).format(n);
const num=s=>{{const v=parseFloat(String(s).replace(/,/g,''));return Number.isFinite(v)?v:0}};
const src=document.getElementById('src');
const dst=document.getElementById('dst');
function paint(){{
  document.getElementById('lead').textContent='On '+stamp+', 1 '+SRC+' = '+unit(rate)+' '+DST+' at the mid-market rate. 100 {escape(many)} is about '+money(rate*100)+' {escape(info['many'])}.';
  document.getElementById('rows').innerHTML=[10,20,50,100,200,500].map(n=>'<tr><td>'+n+' '+SRC+'</td><td>'+money(n*rate)+' '+DST+'</td></tr>').join('');
  dst.value=money(num(src.value)*rate);
}}
src.addEventListener('input',()=>{{dst.value=money(num(src.value)*rate)}});
dst.addEventListener('input',()=>{{src.value=unit(rate?num(dst.value)/rate:0)}});
fetch('https://open.er-api.com/v6/latest/USD').then(r=>r.json()).then(j=>{{
  if(!j||j.result!=='success')return;
  const a=j.rates[SRC], b=j.rates[DST];
  if(typeof a!=='number'||typeof b!=='number'||a<=0)return;
  rate=b/a;
  stamp=new Intl.DateTimeFormat('en-GB',{{day:'numeric',month:'long',year:'numeric',timeZone:'UTC'}}).format(new Date(j.time_last_update_unix*1000));
  paint();
}}).catch(()=>{{}});
</script>
</body>
</html>
"""


def pairs_sitemap(pages):
    urls = "\n".join(
        f"""  <url>
    <loc>https://tolpar.app/{slug}/</loc>
    <changefreq>daily</changefreq>
    <priority>0.8</priority>
  </url>"""
        for slug in sorted(pages)
    )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls}
</urlset>
"""


def homepage_links(pages):
    items = []
    for slug in sorted(pages):
        label = slug.upper().replace("-TO-", " to ")
        items.append(f'    <li><a href="/{slug}/">{label}</a></li>')
    return "\n".join(items)


def splice_pairs(html, links):
    start = "<!-- pairs:start -->"
    end = "<!-- pairs:end -->"
    if start not in html or end not in html:
        raise SystemExit("index.html is missing pair link markers")
    before, rest = html.split(start, 1)
    _, after = rest.split(end, 1)
    return f"{before}{start}\n{links}\n    {end}{after}"


def fetch_rates():
    with urllib.request.urlopen("https://open.er-api.com/v6/latest/USD", timeout=20) as response:
        data = json.load(response)
    if data.get("result") != "success":
        raise SystemExit("rate API did not return success")
    updated = dt.datetime.fromtimestamp(data["time_last_update_unix"], dt.timezone.utc)
    rates = {"USD": 1.0}
    for code, *_ in SOURCES:
        if code != "USD":
            rates[code] = data["rates"][code]
    for code in DESTINATIONS:
        rates[code] = data["rates"][code]
    return rates, updated


def write_site(root, rates, updated):
    pages = build_pages(rates, updated)
    for slug, html in pages.items():
        path = root / slug / "index.html"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html, encoding="utf-8")
    site = root / "sitemaps"
    site.mkdir(exist_ok=True)
    (site / "pairs.xml").write_text(pairs_sitemap(pages), encoding="utf-8")
    (site / "main.xml").write_text(
        """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://tolpar.app/</loc>
    <lastmod>2026-12-13</lastmod>
    <changefreq>daily</changefreq>
    <priority>1.0</priority>
  </url>
</urlset>
""",
        encoding="utf-8",
    )
    (root / "sitemap.xml").write_text(
        """<?xml version="1.0" encoding="UTF-8"?>
<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <sitemap><loc>https://tolpar.app/sitemaps/main.xml</loc></sitemap>
  <sitemap><loc>https://tolpar.app/sitemaps/pairs.xml</loc></sitemap>
</sitemapindex>
""",
        encoding="utf-8",
    )
    index = root / "index.html"
    index.write_text(splice_pairs(index.read_text(encoding="utf-8"), homepage_links(pages)), encoding="utf-8")
    return pages


def main():
    rates, updated = fetch_rates()
    pages = write_site(ROOT, rates, updated)
    print(f"wrote {len(pages)} pair pages, updated {updated.isoformat()}")


if __name__ == "__main__":
    main()
