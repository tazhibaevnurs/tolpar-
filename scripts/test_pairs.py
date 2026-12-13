import datetime as dt
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_pairs as bp


RATES = {
    "USD": 1,
    "GBP": 0.77,
    "EUR": 0.92,
    "CAD": 1.36,
    "AUD": 1.51,
    "MXN": 19.85,
    "JPY": 156.2,
    "THB": 34.1,
    "TRY": 42.5,
}
UPDATED = dt.datetime(2026, 12, 13, tzinfo=dt.timezone.utc)


class PairPages(unittest.TestCase):
    def test_twenty_tourist_pairs_are_distinct(self):
        pages = bp.build_pages(RATES, UPDATED)
        self.assertEqual(len(pages), 20)
        self.assertIn("usd-to-mxn", pages)
        self.assertIn("aud-to-try", pages)
        mexico = pages["usd-to-mxn"]
        japan = pages["usd-to-jpy"]
        pounds = pages["gbp-to-mxn"]
        self.assertIn("https://tolpar.app/usd-to-mxn/", mexico)
        self.assertIn("Cash pesos help in markets", mexico)
        self.assertNotIn("Cash pesos help in markets", japan)
        self.assertIn("Tipping is not customary", japan)
        self.assertIn("1 GBP =", pounds)
        self.assertIn("1 USD =", mexico)
        self.assertIn("15,620", japan)
        self.assertNotIn("15,620.00", japan)

    def test_sitemap_and_homepage_list_every_pair(self):
        pages = bp.build_pages(RATES, UPDATED)
        xml = bp.pairs_sitemap(pages)
        links = bp.homepage_links(pages)
        for slug in pages:
            self.assertIn(f"https://tolpar.app/{slug}/", xml)
            self.assertIn(f'href="/{slug}/"', links)
        home = "<!-- pairs:start -->\n<!-- pairs:end -->"
        patched = bp.splice_pairs(home, links)
        self.assertIn('href="/eur-to-thb/"', patched)
        self.assertEqual(patched.count("<!-- pairs:start -->"), 1)


if __name__ == "__main__":
    unittest.main()
