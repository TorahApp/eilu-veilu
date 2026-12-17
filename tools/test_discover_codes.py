"""Tests for tools/discover_codes.py and code-book TOC/caching helpers in tools/text.py.

Run from tools/: python3 -m unittest test_discover_codes
None of them touches the network: book TOCs and segments are canned.
"""
import io
import json
import re
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

import discover_codes
import text
from mapdata import DATA

SA_OC = "Shulchan Arukh, Orach Chayim"
SA_CM = "Shulchan Arukh, Choshen Mishpat"
MT_SALES = "Mishneh Torah, Sales"
MT_TERUMOT = "Mishneh Torah, Heave Offerings"

CANNED_BOOKS = [SA_OC, SA_CM, MT_SALES, MT_TERUMOT]
CANNED_UNITS = {
    SA_OC: ["397", "413"],
    SA_CM: ["209"],
    MT_SALES: ["22"],
    MT_TERUMOT: ["1"],
}
# Synthetic text under real-looking refs, made up for the tests: these are not quotes.
CANNED_SEGMENTS = {
    (SA_OC, "397"): {
        "397:10": "אין אומרים יש ברירה בדבר של תורה אבל בדבר של דבריהם יש ברירה",
    },
    (SA_OC, "413"): {
        "413:1": "העומד בראש השנה והוברר הדבר לאחר מכן שאין ברירה",
    },
    (SA_CM, "209"): {
        "209:4": "אין אדם מקנה דבר שלא בא לעולם בין במכר בין במתנה",
        "209:5": "דבר שאינו ברשותו הרי הוא כדבר שלא בא לעולם הגה ויש אומרים קניין פירות כקניין הגוף",
    },
    (MT_SALES, "22"): {
        "22:1": "אין אדם מקנה דבר שלא בא לעולם בין במכר בין במתנת בריא",
        "22:2": "המוכר פרות דקל לחבירו יכול לחזור בו וקנין פרות אינו כקנין הגוף",
    },
    (MT_TERUMOT, "1"): {
        "1:21": "האומר שני לוגין שאני עתיד להפריש הרי הן תרומה לא אמר כלום לפי שאין ברירה",
    },
}


def fake_dafs(book):
    return CANNED_UNITS[book]


def fake_segments(book, unit):
    return CANNED_SEGMENTS[(book, unit)]


def make_map(pid, search_terms, cited=()):
    return {
        "principle": {"id": pid, "search_terms": search_terms},
        "cases": [{"id": "c1", "refs": list(cited)}],
        "positions": [],
        "links": [],
        "open_questions": [],
        "excluded_hits": [],
    }


@mock.patch.multiple("discover_codes", dafs=fake_dafs, daf_segments=fake_segments)
class DiscoverCodes(unittest.TestCase):
    def test_finds_hits_groups_by_book_and_puts_uncited_first(self):
        m = make_map("bereira", ["ברירה", "יש ברירה", "אין ברירה", "הוברר"],
                     cited=[f"{SA_OC} 397:10", f"Maggid Mishneh on {MT_TERUMOT} 1:21:1"])
        report = discover_codes.discover(m, books=CANNED_BOOKS)
        self.assertEqual(report["counts"], {"total": 3, "uncited": 2, "cited": 1})
        self.assertEqual(list(report["uncited"]), [SA_OC, MT_TERUMOT])
        self.assertEqual(list(report["cited"]), [SA_OC])
        # Longest match wins (אין ברירה / יש ברירה beats shorter ברירה), no duplicate hits per segment
        self.assertEqual(report["uncited"][SA_OC][0]["ref"], f"{SA_OC} 413:1")
        self.assertEqual(report["uncited"][SA_OC][0]["term"], "אין ברירה")
        self.assertFalse(report["uncited"][SA_OC][0]["cited"])
        # Commentary ref does not count as citing the code itself
        self.assertEqual(report["uncited"][MT_TERUMOT][0]["ref"], f"{MT_TERUMOT} 1:21")
        self.assertEqual(report["cited"][SA_OC][0]["ref"], f"{SA_OC} 397:10")
        self.assertEqual(report["cited"][SA_OC][0]["term"], "יש ברירה")
        self.assertTrue(report["cited"][SA_OC][0]["cited"])

    def test_range_and_whole_chapter_refs_count_as_cited(self):
        m = make_map("davar_shelo_ba", ["דבר שלא בא לעולם"],
                     cited=[f"{SA_CM} 209:4-5", f"{MT_SALES} 22"])
        report = discover_codes.discover(m, books=CANNED_BOOKS)
        self.assertEqual(report["counts"], {"total": 3, "uncited": 0, "cited": 3})
        self.assertEqual(report["uncited"], {})
        self.assertEqual(len(report["cited"][SA_CM]), 2)
        self.assertEqual(len(report["cited"][MT_SALES]), 1)

    def test_regex_matches_spelling_variants(self):
        m = make_map("kinyan_peirot", [r"קניי?ן פי?רות"])
        report = discover_codes.discover(m, books=CANNED_BOOKS)
        self.assertEqual(report["counts"], {"total": 2, "uncited": 2, "cited": 0})
        self.assertEqual([r["ref"] for rows in report["uncited"].values() for r in rows],
                         [f"{SA_CM} 209:5", f"{MT_SALES} 22:2"])

    def test_discover_all_walks_codes_once_for_multiple_principles(self):
        m1 = make_map("bereira", ["ברירה"])
        m2 = make_map("kinyan_peirot", [r"קניי?ן פי?רות"])
        with mock.patch("discover_codes.daf_segments", side_effect=fake_segments) as mocked:
            reports = discover_codes.discover_all([m1, m2], books=CANNED_BOOKS)
        self.assertEqual([r["principle"] for r in reports], ["bereira", "kinyan_peirot"])
        self.assertEqual(mocked.call_count, sum(len(u) for u in CANNED_UNITS.values()))

    def test_missing_search_terms_exits(self):
        with self.assertRaises(SystemExit):
            discover_codes.discover(make_map("empty", []), books=CANNED_BOOKS)

    def test_markdown_lists_uncited_before_cited(self):
        m = make_map("bereira", ["אין ברירה", "יש ברירה"], cited=[f"{SA_OC} 397:10"])
        md = discover_codes.markdown(discover_codes.discover(m, books=CANNED_BOOKS))
        self.assertIn("# Code coverage: bereira", md)
        self.assertIn("Hits: 3 total (2 uncited, 1 cited).", md)
        self.assertLess(md.index("## Uncited (2)"), md.index("## Cited (1)"))
        self.assertIn(f"- [uncited] {SA_OC} 413:1 `אין ברירה`:", md)
        self.assertIn(f"- [cited] {SA_OC} 397:10 `יש ברירה`:", md)

    def test_markdown_empty_section(self):
        m = make_map("bereira", ["מונח שלא קיים"])
        md = discover_codes.markdown(discover_codes.discover(m, books=CANNED_BOOKS))
        self.assertIn("## Uncited (0)\n\n(none)", md)
        self.assertIn("## Cited (0)\n\n(none)", md)

    def test_best_match_prefers_a_longer_later_occurrence(self):
        compiled = [("x", re.compile("אין (?:בו )?ברירה"))]
        term, m = discover_codes.best_match("אין ברירה כאן אבל אין בו ברירה שם", compiled)
        self.assertEqual(m.group(), "אין בו ברירה")

    def test_snippet_clips_on_word_boundaries(self):
        he = " ".join(["מילה"] * 30 + ["ברירה"] + ["עוד"] * 30)
        match = re.search("ברירה", he)
        s = discover_codes.snippet(he, match, radius=20)
        self.assertTrue(s.startswith("…") and s.endswith("…"))
        self.assertIn("ברירה", s)
        self.assertNotIn("ילה ", s[:5])

    def test_cli_json_and_refuses_docs_data(self):
        m = make_map("bereira", ["יש ברירה"])
        buf = io.StringIO()
        with mock.patch("discover_codes.CODE_BOOKS", CANNED_BOOKS), \
             mock.patch("discover_codes.load_principle", return_value=m), \
             mock.patch("sys.argv", ["discover_codes.py", "docs/data/bereira", "--json"]), \
             redirect_stdout(buf):
            discover_codes.main()
        data = json.loads(buf.getvalue())
        self.assertEqual(data["principle"], "bereira")
        self.assertEqual(data["counts"]["uncited"], 1)

        with mock.patch("discover_codes.CODE_BOOKS", CANNED_BOOKS), \
             mock.patch("discover_codes.load_principle", return_value=m), \
             mock.patch("sys.argv", ["discover_codes.py", "docs/data/bereira", "--out", str(DATA / "out.md")]):
            with self.assertRaises(SystemExit):
                discover_codes.main()


class TextCodeToc(unittest.TestCase):
    def test_dafs_skips_named_appendix_sections(self):
        toc = {
            "data": {
                "toc": [
                    {"path": "", "sectionNames": ["Siman", "Seif"], "refs": ["1", "2"]},
                    {"path": "Seder HaGet", "sectionNames": ["Seif"], "refs": ["all"]},
                    {"path": "Seder Halitzah", "sectionNames": ["Seif"], "refs": ["all"]},
                ]
            }
        }
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch("text.CACHE", Path(tmp)), \
                 mock.patch("text.local_dir", return_value=None), \
                 mock.patch("text.download", return_value=json.dumps(toc).encode()) as dl:
                self.assertEqual(text.dafs("Shulchan Arukh, Even HaEzer"), ["1", "2"])
                self.assertEqual(text.dafs("Shulchan Arukh, Even HaEzer"), ["1", "2"])
            dl.assert_called_once_with("Shulchan Arukh, Even HaEzer")


if __name__ == "__main__":
    unittest.main()
