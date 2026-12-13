#!/usr/bin/env python3
"""Tipping guides, About, and Methodology. Static HTML, no ad script."""

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKED = "13 December 2026"
CHECKED_ISO = "2026-12-13"
ORIGIN = "https://tolpar.app"

# 2024 international overnight visitors, top 30 as listed by worlddata.info.
# flag is a local /flags file; badge is the fallback when that file is absent.
COUNTRIES = [
    ("france", "France", "fr", "FR", "EUR", 0,
     "A service charge is usually included (service compris), so an extra tip is not expected.",
     "Round the fare up if you want to. A percentage is not the custom.",
     "A small amount for a porter is optional.",
     "A tip on a group tour is optional."),
    ("spain", "Spain", "es", "ES", "EUR", 5,
     "A tip is not required. When nothing is already on the bill, about 5–10% in a sit-down restaurant is a common thank-you.",
     "Round the fare up.",
     "A small amount for a porter is optional.",
     "A tip on a group tour is optional."),
    ("united-states", "United States", "us", "US", "USD", 18,
     "In sit-down restaurants, 15–20% is common when service is not already on the bill.",
     "15–20% of the fare is common, or round up for a short trip.",
     "A small cash amount for housekeeping or a porter is a common traveler habit.",
     "On a guided tour, 15–20% of the tour price is a common range."),
    ("italy", "Italy", "", "IT", "EUR", 0,
     "Look for servizio or a cover charge on the bill. An extra tip is not required when service is already included.",
     "Round the fare up.",
     "A small amount for a porter is optional.",
     "A tip on a group tour is optional."),
    ("turkey", "Turkey", "tr", "TR", "TRY", 5,
     "A tip is not required. In tourist restaurants, about 5–10% is a common thank-you when service is not on the bill.",
     "Round the fare up.",
     "A small amount for a porter is appreciated in tourist hotels.",
     "A small tip for a guide on a tour is common."),
    ("mexico", "Mexico", "mx", "MX", "MXN", 10,
     "In sit-down restaurants, 10–15% is common when service is not already on the bill.",
     "Round the fare up rather than adding a set percentage.",
     "A small cash amount for housekeeping or a porter is a common traveler habit.",
     "A tip for a guide on a tour is common."),
    ("united-kingdom", "United Kingdom", "gb", "GB", "GBP", 10,
     "Check the bill for a service charge, often 10–12.5%. Do not add a second tip on top of one that is already there.",
     "Round the fare up, or about 10% for a longer ride.",
     "A small amount for a porter is optional.",
     "A tip on a group tour is optional."),
    ("germany", "Germany", "de", "DE", "EUR", 5,
     "Service is generally treated as included. Rounding up, or about 5–10% for good service, is the usual thank-you.",
     "Round the fare up.",
     "A tip for hotel staff is not expected.",
     "A tip on a group tour is optional."),
    ("japan", "Japan", "jp", "JP", "JPY", 0,
     "Tipping is not customary in restaurants, and offering one can be refused.",
     "Pay the fare shown. A tip is not part of the custom.",
     "Hotel staff do not expect a tip.",
     "A guide does not expect a tip. A thank-you is enough."),
    ("austria", "Austria", "", "AT", "EUR", 5,
     "Rounding up, or about 5–10%, is the usual thank-you in a restaurant.",
     "Round the fare up.",
     "A tip for hotel staff is not expected.",
     "A tip on a group tour is optional."),
    ("saudi-arabia", "Saudi Arabia", "sa", "SA", "SAR", 0,
     "Tipping is not a traditional requirement. Some hotel restaurants leave it to the guest.",
     "Round the fare up if you want to. It is not required.",
     "A small amount in an international hotel is optional.",
     "A tip on a tour is optional."),
    ("portugal", "Portugal", "pt", "PT", "EUR", 5,
     "A tip is not required. About 5–10% is a common thank-you when the bill has no service charge.",
     "Round the fare up.",
     "A small amount for a porter is optional.",
     "A tip on a group tour is optional."),
    ("greece", "Greece", "", "GR", "EUR", 0,
     "Service is often already included. A few euros extra, or rounding up, is a thank-you, not a rule.",
     "Round the fare up.",
     "A small amount for a porter is optional.",
     "A tip on a group tour is optional."),
    ("malaysia", "Malaysia", "my", "MY", "MYR", 0,
     "Tipping is not the local custom. Restaurants often add a service charge already, so read the bill before adding more.",
     "Round the fare up.",
     "A tip is not expected, including where a service charge is already on the hotel bill.",
     "A tip on a tour is optional."),
    ("china", "China", "cn", "CN", "CNY", 0,
     "Tipping is not customary, and in many places it is refused.",
     "Pay the fare shown. A tip is not part of the custom.",
     "Staff in ordinary hotels do not expect a tip.",
     "A guide on a private tour sometimes accepts a small thank-you. It is not a set rate."),
    ("thailand", "Thailand", "th", "TH", "THB", 0,
     "A tip is not required. Some tourist restaurants add a service charge, so check the bill before leaving more.",
     "Round the fare up.",
     "A small cash amount for a porter is appreciated in tourist hotels.",
     "A small tip for a guide is appreciated on tours."),
    ("hong-kong", "Hong Kong", "hk", "HK", "HKD", 0,
     "Many restaurants add about 10% as a service charge. An extra tip is not required.",
     "Round the small change up if you want to.",
     "A small amount for a porter is optional.",
     "A tip on a group tour is optional."),
    ("netherlands", "Netherlands", "", "NL", "EUR", 5,
     "A tip is not obligatory. Rounding up, or about 5–10% for good service, is the usual thank-you.",
     "Round the fare up.",
     "A tip for hotel staff is not expected.",
     "A tip on a group tour is optional."),
    ("india", "India", "in", "IN", "INR", 10,
     "About 10% is a common restaurant tip when the bill does not already include a service charge.",
     "Round the fare up.",
     "A small cash amount for housekeeping or a porter is a common traveler habit.",
     "A tip for a guide on a tour is commonly expected."),
    ("canada", "Canada", "ca", "CA", "CAD", 18,
     "In sit-down restaurants, 15–20% is common when service is not already on the bill.",
     "About 10–15% of the fare is common.",
     "A small cash amount for housekeeping or a porter is a common traveler habit.",
     "On a guided tour, about 10–15% is a common range."),
    ("poland", "Poland", "pl", "PL", "PLN", 10,
     "About 10% in a restaurant is common, and it is not obligatory.",
     "Round the fare up.",
     "A small amount for a porter is optional.",
     "A tip on a group tour is optional."),
    ("vietnam", "Vietnam", "vn", "VN", "VND", 0,
     "A tip is not required. Rounding up, or leaving small change, is a common thank-you in tourist places.",
     "Round the fare up.",
     "A small cash amount in a tourist hotel is appreciated and not required.",
     "A small tip for a guide is appreciated on tours."),
    ("croatia", "Croatia", "", "HR", "EUR", 5,
     "A tip is not obligatory. Rounding up, or about 5–10%, is a common thank-you.",
     "Round the fare up.",
     "A small amount for a porter is optional.",
     "A tip on a group tour is optional."),
    ("south-korea", "South Korea", "kr", "KR", "KRW", 0,
     "Tipping is not customary, and offering one can be refused. Some tourist hotels already add a service charge.",
     "Pay the fare shown. A tip is not part of the custom.",
     "Hotel staff do not expect a tip beyond a service charge already on the bill.",
     "A guide does not expect a tip."),
    ("macao", "Macao", "", "MO", "MOP", 0,
     "A service charge is often already on the restaurant bill. An extra tip is not required.",
     "Round the small change up if you want to.",
     "A small amount for a porter is optional.",
     "A tip on a group tour is optional."),
    ("morocco", "Morocco", "", "MA", "MAD", 5,
     "In tourist restaurants, about 5–10% is a common thank-you when service is not on the bill.",
     "Round the fare up.",
     "A small cash amount for a porter is part of tourist custom.",
     "A tip for a guide on a tour is commonly expected."),
    ("egypt", "Egypt", "eg", "EG", "EGP", 10,
     "In tourist restaurants, about 10% is common when service is not already on the bill. Small cash tips are part of tourist custom.",
     "Round the fare up.",
     "A small cash amount for a porter is part of tourist custom.",
     "A tip for a guide on a tour is commonly expected."),
    ("denmark", "Denmark", "dk", "DK", "DKK", 0,
     "Service is treated as included, and a tip is not expected. Rounding up for exceptional service is enough.",
     "Round the fare up only if you want to.",
     "A tip for hotel staff is not expected.",
     "A tip on a group tour is not expected."),
    ("indonesia", "Indonesia", "id", "ID", "IDR", 0,
     "A tip is not required. Some tourist restaurants and hotels leave room for about 5–10% when nothing is on the bill.",
     "Round the fare up.",
     "A small cash amount in a tourist hotel is appreciated and not required.",
     "A small tip for a guide is appreciated on tours."),
    ("romania", "Romania", "ro", "RO", "RON", 10,
     "About 10% in a restaurant is common, and it is not obligatory.",
     "Round the fare up.",
     "A small amount for a porter is optional.",
     "A tip on a group tour is optional."),
]

PAIRS = {
    "mexico": "/usd-to-mxn/",
    "japan": "/usd-to-jpy/",
    "thailand": "/usd-to-thb/",
    "turkey": "/usd-to-try/",
}

MAIN_SITEMAP = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{ORIGIN}/</loc><lastmod>{CHECKED_ISO}</lastmod><changefreq>daily</changefreq><priority>1.0</priority></url>
  <url><loc>{ORIGIN}/tipping/</loc><lastmod>{CHECKED_ISO}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>
  <url><loc>{ORIGIN}/about/</loc><lastmod>{CHECKED_ISO}</lastmod><changefreq>yearly</changefreq><priority>0.4</priority></url>
  <url><loc>{ORIGIN}/methodology/</loc><lastmod>{CHECKED_ISO}</lastmod><changefreq>yearly</changefreq><priority>0.4</priority></url>
</urlset>
"""

SITEMAP_INDEX = f"""<?xml version="1.0" encoding="UTF-8"?>
<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <sitemap><loc>{ORIGIN}/sitemaps/main.xml</loc></sitemap>
  <sitemap><loc>{ORIGIN}/sitemaps/pairs.xml</loc></sitemap>
  <sitemap><loc>{ORIGIN}/sitemaps/tipping.xml</loc></sitemap>
</sitemapindex>
"""

STYLE = """
:root{--lake:#0b4f6c;--paper:#fff;--ink:#0a1f2b;--mute:#53656f;--line:#d5e2e7;--sun:#ffc93c;--onlake:#eaf3f6}
*{box-sizing:border-box}
body{margin:0;background:var(--lake);color:var(--ink);font:17px/1.5 "Golos Text",system-ui,sans-serif}
a{color:inherit}
.wrap{max-width:760px;margin:0 auto;padding:20px 16px 48px}
header{display:flex;align-items:center;gap:12px;color:var(--onlake);margin-bottom:18px}
.logo{width:44px;height:44px;border-radius:14px;background:var(--sun);display:grid;place-items:center;color:#0a1f2b;flex:none;font:700 20px/1 Unbounded,sans-serif;text-decoration:none}
header a.brand{font:700 20px/1 Unbounded,sans-serif;text-decoration:none}
.crumb{margin-left:auto;font-size:14px;color:#a9c6d2}
.crumb a{color:#eaf3f6}
.card{background:var(--paper);border-radius:24px;padding:22px 18px 18px}
h1{font:700 28px/1.15 Unbounded,sans-serif;letter-spacing:-.02em;margin:0 0 12px}
.lead{font-size:18px;margin:0 0 18px}
.calc{display:grid;gap:10px}
@media(min-width:640px){.calc{grid-template-columns:1fr 1fr 1fr}}
label{display:grid;gap:6px;font-size:13px;font-weight:600;color:var(--mute)}
input{width:100%;border:1px solid var(--line);border-radius:14px;padding:14px 12px;font:600 22px/1.2 "Golos Text",system-ui,sans-serif;color:var(--ink);background:#f4fafb}
input:focus{outline:3px solid var(--sun);outline-offset:2px}
.out{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:14px}
.out div{background:#f4fafb;border-radius:14px;padding:10px 12px}
.out span{display:block;font-size:13px;color:var(--mute)}
.out b{font:700 18px/1.3 Unbounded,sans-serif}
table{width:100%;border-collapse:collapse;margin-top:8px}
th,td{text-align:left;padding:10px 8px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-size:13px;color:var(--mute);font-weight:600}
h2{font:700 20px/1.2 Unbounded,sans-serif;margin:28px 0 8px}
p{margin:0 0 12px}
ul{margin:0;padding:0;list-style:none;display:grid;gap:8px}
li a{display:block;background:#f4fafb;border-radius:14px;padding:12px 14px;text-decoration:none}
.note{font-size:14px;color:var(--mute)}
.home{display:inline-block;margin:8px 8px 0 0;background:var(--sun);color:#0a1f2b;text-decoration:none;font-weight:700;border-radius:999px;padding:12px 16px}
.badge{display:inline-grid;place-items:center;min-width:22px;height:22px;padding:0 4px;border-radius:999px;background:#0b4f6c;color:#fff;font:700 10px/1 Unbounded,sans-serif}
.flag{width:22px;height:22px;border-radius:50%;object-fit:cover;vertical-align:middle}
"""


def country_slugs():
    return [row[0] for row in COUNTRIES]


def tipping_sitemap(slugs):
    urls = "\n".join(
        f"""  <url><loc>{ORIGIN}/tipping/{slug}/</loc><lastmod>{CHECKED_ISO}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>"""
        for slug in slugs
    )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls}
</urlset>
"""


def esc(text):
    return html.escape(text, quote=True)


def shell(title, description, path, crumb, body):
    canonical = f"{ORIGIN}{path}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Tolpar">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:locale" content="en_US">
<meta name="theme-color" content="#0b4f6c">
<link rel="icon" href="/icons/icon.svg" type="image/svg+xml">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-NPC3ZN4JD1"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-NPC3ZN4JD1');</script>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@600;700&family=Golos+Text:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{STYLE}</style>
</head>
<body>
<div class="wrap">
<header>
  <a class="logo" href="{ORIGIN}/" aria-label="Tolpar">T</a>
  <a class="brand" href="{ORIGIN}/">Tolpar</a>
  <div class="crumb">{crumb}</div>
</header>
<article class="card">
{body}
</article>
</div>
</body>
</html>
"""


def mark(flag, badge):
    if flag:
        return f'<img class="flag" src="/flags/{esc(flag)}.svg" alt="">'
    return f'<span class="badge">{esc(badge)}</span>'


def country_page(row):
    slug, name, flag, badge, currency, pct, restaurants, taxis, hotels, guides = row
    lead = (
        f"{restaurants} This is general practice, checked {CHECKED}, not a Tolpar field survey."
    )
    pair = PAIRS.get(slug)
    pair_link = (
        f'<a class="home" href="{ORIGIN}{pair}">Related exchange rate</a>' if pair else ""
    )
    body = f"""
  <h1>Tipping in {esc(name)}</h1>
  <p class="lead">{esc(lead)}</p>
  <form class="calc" autocomplete="off">
    <label>Bill, {esc(currency)}
      <input id="bill" inputmode="decimal" value="100" aria-label="Bill amount in {esc(currency)}">
    </label>
    <label>Tip, percent
      <input id="pct" inputmode="decimal" value="{pct}" aria-label="Tip percent">
    </label>
    <label>People
      <input id="people" inputmode="numeric" value="1" aria-label="Number of people">
    </label>
  </form>
  <div class="out" aria-live="polite">
    <div><span>Tip</span><b id="tip">0</b></div>
    <div><span>Total</span><b id="total">0</b></div>
    <div><span>Each pays</span><b id="each">0</b></div>
  </div>
  <p class="meta note">The percent is a starting point you can change. {esc(currency)} amounts use two decimals even where local prices are round numbers.</p>
  <h2>Reference, checked {CHECKED}</h2>
  <table>
    <thead><tr><th>Place</th><th>What travelers usually do</th></tr></thead>
    <tbody>
      <tr><td>Restaurants</td><td>{esc(restaurants)}</td></tr>
      <tr><td>Taxis</td><td>{esc(taxis)}</td></tr>
      <tr><td>Hotels</td><td>{esc(hotels)}</td></tr>
      <tr><td>Guides</td><td>{esc(guides)}</td></tr>
    </tbody>
  </table>
  <p class="note">Checked {CHECKED}. These notes are general practice for travelers, not a Tolpar field survey and not legal or tax advice. <a href="{ORIGIN}/methodology/">How the notes were chosen</a>.</p>
  <p>
    <a class="home" href="{ORIGIN}/tipping/">All 30 destinations</a>
    <a class="home" href="{ORIGIN}/">Open the converter</a>
    {pair_link}
  </p>
<script>
const money=n=>new Intl.NumberFormat('en-US',{{minimumFractionDigits:2,maximumFractionDigits:2}}).format(n);
const num=s=>{{const v=parseFloat(String(s).replace(/,/g,''));return Number.isFinite(v)?v:0}};
const bill=document.getElementById('bill');
const pct=document.getElementById('pct');
const people=document.getElementById('people');
function paint(){{
  const amount=num(bill.value);
  const tip=amount*num(pct.value)/100;
  const count=Math.max(1,Math.round(num(people.value)||1));
  document.getElementById('tip').textContent=money(tip);
  document.getElementById('total').textContent=money(amount+tip);
  document.getElementById('each').textContent=money((amount+tip)/count);
}}
[bill,pct,people].forEach(el=>el.addEventListener('input',paint));
paint();
</script>
"""
    crumb = f'<a href="{ORIGIN}/">Converter</a> / <a href="{ORIGIN}/tipping/">Tipping</a> / {esc(name)}'
    return shell(
        f"Tipping in {name} | Tolpar",
        lead,
        f"/tipping/{slug}/",
        crumb,
        body,
    )


def hub_page():
    items = []
    for slug, name, flag, badge, currency, pct, restaurants, *_ in COUNTRIES:
        items.append(
            f'<li><a href="{ORIGIN}/tipping/{slug}/">{mark(flag, badge)} {esc(name)} <span class="note">— {esc(restaurants)}</span></a></li>'
        )
    body = f"""
  <h1>Tipping in 30 destinations</h1>
  <p class="lead">Short notes for the 30 most visited destinations in the 2024 international arrivals table, plus a calculator on each page. Checked {CHECKED}. This is general practice, not a Tolpar field survey.</p>
  <p class="note">The list follows the 2024 table of international overnight visitors published by <a href="https://www.worlddata.info/tourism.php">worlddata.info</a>. Checked {CHECKED}. Arrival counts are not reprinted here.</p>
  <ul>
    {''.join(items)}
  </ul>
  <p><a class="home" href="{ORIGIN}/methodology/">Methodology</a> <a class="home" href="{ORIGIN}/">Open the converter</a></p>
"""
    crumb = f'<a href="{ORIGIN}/">Converter</a> / Tipping'
    return shell(
        "Tipping in 30 destinations | Tolpar",
        f"Tipping notes and a calculator for 30 destinations. Checked {CHECKED}. General practice, not a field survey.",
        "/tipping/",
        crumb,
        body,
    )


def about_page():
    body = f"""
  <h1>About Tolpar</h1>
  <p class="lead">Tolpar is a currency converter for travelers, with notes on tipping and on what a mid-market rate does not include.</p>
  <p>The public site is published by the GitHub account <a href="https://github.com/tazhibaevnurs">tazhibaevnurs</a>. That profile is the contact for this project. No photo is published on this page.</p>
  <p>Tolpar started as a phone converter for a trip: a keypad, a few currencies, and a way to split a bill. The site at tolpar.app is that tool, plus pages that answer a single travel-money question in plain text.</p>
  <p>Rates and tipping notes are for reference only. They are not financial, legal, or tax advice. The source of the numbers is on the <a href="{ORIGIN}/methodology/">methodology</a> page.</p>
  <p><a class="home" href="{ORIGIN}/">Open the converter</a></p>
"""
    crumb = f'<a href="{ORIGIN}/">Converter</a> / About'
    return shell(
        "About Tolpar",
        "Tolpar is a travel currency converter published by the GitHub account tazhibaevnurs.",
        "/about/",
        crumb,
        body,
    )


def methodology_page():
    body = f"""
  <h1>Methodology</h1>
  <p class="lead">Where the rates come from, how often they change, and what the tipping notes are not.</p>
  <h2>Exchange rates</h2>
  <p>Rates come from <a href="https://www.exchangerate-api.com">ExchangeRate-API</a> (open.er-api.com). That source publishes a new mid-market table once a day. The converter asks for it when you open the page, and again every six hours while the page stays open. The last table is kept on the phone for offline use.</p>
  <p>A pair page such as dollars to pesos stores the rate from the last time the page was built, so a search engine can read a number and a date. When you open the page, the script replaces that number with the current daily table. The cross rate is the destination currency per US dollar, divided by the source currency per US dollar.</p>
  <p>This is a wholesale reference. A bank, a card, or an airport desk will usually give you less. The fee buttons in the converter are a percentage you type in. Tolpar does not measure that fee and does not know your bank's charge.</p>
  <h2>Tipping notes</h2>
  <p>The 30 destinations are the top of the 2024 international overnight-visitor table compiled by worlddata.info. Checked {CHECKED}.</p>
  <p>Each note is general practice for travelers: restaurants, taxis, hotels, and guides. Checked {CHECKED}. Tolpar did not run a field survey, and the notes are not a rule, a tax, or a promise of what a bill will say. The calculator starts from the percent on that page and recalculates when you change the bill, the percent, or the number of people.</p>
  <h2>Advertising and measurement</h2>
  <p>No advertising script is loaded. The dashed box beside the keypad is an empty slot for one banner. The consent bar only stores your choice in this browser. Allowing it does not contact an ad network, because none is connected.</p>
  <p>Google requires a certified consent platform with IAB TCF before personalized AdSense ads for people in the EEA, the UK, and Switzerland. That platform is not connected yet. The hosting plan is still Vercel Hobby. Advertising is a commercial use, so the plan has to be Pro before an ad runs.</p>
  <p>Google Analytics counts visits. It loads with the page. Rates are for reference only, not financial advice.</p>
  <p><a class="home" href="{ORIGIN}/about/">About</a> <a class="home" href="{ORIGIN}/tipping/">Tipping guides</a></p>
"""
    crumb = f'<a href="{ORIGIN}/">Converter</a> / Methodology'
    return shell(
        "Methodology | Tolpar",
        "Tolpar rates come from ExchangeRate-API and update once a day. Tipping notes are general practice, checked 13 December 2026.",
        "/methodology/",
        crumb,
        body,
    )


def build_pages():
    pages = {f"tipping/{row[0]}": country_page(row) for row in COUNTRIES}
    pages["tipping"] = hub_page()
    pages["about"] = about_page()
    pages["methodology"] = methodology_page()
    return pages


def write_site(root):
    pages = build_pages()
    for key, page in pages.items():
        path = root / key / "index.html"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(page, encoding="utf-8")
    site = root / "sitemaps"
    site.mkdir(exist_ok=True)
    (site / "tipping.xml").write_text(tipping_sitemap(country_slugs()), encoding="utf-8")
    (site / "main.xml").write_text(MAIN_SITEMAP, encoding="utf-8")
    (root / "sitemap.xml").write_text(SITEMAP_INDEX, encoding="utf-8")
    return pages


def main():
    pages = write_site(ROOT)
    print(f"wrote {len(pages)} guide pages")


if __name__ == "__main__":
    main()
