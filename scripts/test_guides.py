import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_guides as bg

ROOT = Path(__file__).resolve().parents[1]


class GuidePages(unittest.TestCase):
    def test_thirty_tipping_pages_keep_their_own_advice(self):
        pages = bg.build_pages()
        countries = [key for key in pages if key.startswith("tipping/")]
        self.assertEqual(len(countries), 30)
        self.assertIn("tipping/japan", pages)
        self.assertIn("tipping/united-states", pages)
        japan = pages["tipping/japan"]
        usa = pages["tipping/united-states"]
        france = pages["tipping/france"]
        self.assertIn("https://tolpar.app/tipping/japan/", japan)
        self.assertIn("Tipping is not customary", japan)
        self.assertIn("13 December 2026", japan)
        self.assertIn("general practice", japan)
        self.assertIn('value="0"', japan)
        self.assertNotIn("Tipping is not customary", usa)
        self.assertIn("15–20%", usa)
        self.assertIn('value="18"', usa)
        self.assertIn("service compris", france)
        self.assertNotIn("service compris", japan)
        hub = pages["tipping"]
        self.assertIn("https://tolpar.app/tipping/japan/", hub)
        self.assertIn("https://tolpar.app/tipping/romania/", hub)
        self.assertIn("13 December 2026", hub)

    def test_about_and_methodology_name_the_publisher_and_the_rate_source(self):
        pages = bg.build_pages()
        about = pages["about"]
        method = pages["methodology"]
        self.assertIn("https://github.com/tazhibaevnurs", about)
        self.assertIn("No photo is published", about)
        self.assertNotIn("Nurs Tazhibaev", about)
        self.assertIn("ExchangeRate-API", method)
        self.assertIn("once a day", method)
        self.assertIn("general practice", method)
        self.assertIn("13 December 2026", method)

    def test_sitemap_lists_the_guide_pages(self):
        xml = bg.tipping_sitemap(bg.country_slugs())
        self.assertEqual(xml.count("<loc>"), 30)
        self.assertIn("https://tolpar.app/tipping/japan/", xml)
        self.assertIn("https://tolpar.app/sitemaps/tipping.xml", bg.SITEMAP_INDEX)
        self.assertIn("https://tolpar.app/about/", bg.MAIN_SITEMAP)
        self.assertIn("https://tolpar.app/methodology/", bg.MAIN_SITEMAP)
        self.assertIn("https://tolpar.app/tipping/", bg.MAIN_SITEMAP)

    def test_homepage_records_consent_and_does_not_load_an_ad(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('id="consent"', html)
        self.assertIn('id="tolpar-ad"', html)
        self.assertIn('href="/tipping/"', html)
        self.assertIn('href="/about/"', html)
        self.assertIn('href="/methodology/"', html)
        self.assertNotIn("adsbygoogle", html)
        self.assertNotIn("pagead2.googlesyndication.com", html)


if __name__ == "__main__":
    unittest.main()
