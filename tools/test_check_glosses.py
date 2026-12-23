"""Tests for tools/check_glosses.py. No network: the seifim are canned.

Run from tools/: python3 -m unittest test_check_glosses
"""
import unittest

from check_glosses import findings, misplaced

SEIF = "<b>דין</b> מותר לצאת <i data-x='1'></i>בה <small>רק שלא יהא (מונח) על כתפו</small> ואין צריך (פי' טעם) לבדוק"


def row(authority, quote, according_to="self", refs=("Shulchan Arukh, Orach Chayim 13:2",)):
    return {"id": "p", "authority": authority, "according_to": according_to, "refs": list(refs), "quote_he": quote}


class Misplaced(unittest.TestCase):
    def test_main_text_and_gloss_are_told_apart(self):
        self.assertEqual(misplaced(SEIF, "מותר לצאת בה", "shulchan_arukh"), 0)
        self.assertEqual(misplaced(SEIF, "רק שלא", "shulchan_arukh"), 5)
        self.assertEqual(misplaced(SEIF, "רק שלא", "rema"), 0)
        self.assertEqual(misplaced(SEIF, "מותר", "rema"), 4)

    def test_a_quote_that_runs_into_the_gloss_is_counted_in_part(self):
        self.assertEqual(misplaced(SEIF, "לצאת בה רק", "shulchan_arukh"), 2)

    def test_an_explained_word_is_not_a_gloss(self):
        self.assertEqual(misplaced(SEIF, "ואין צריך (פי' טעם) לבדוק", "shulchan_arukh"), 0)
        self.assertEqual(misplaced("יין <small>(פי' פך)</small> בטל", "יין (פי' פך) בטל", "shulchan_arukh"), 0)

    def test_a_quote_from_elsewhere_is_not_judged(self):
        self.assertIsNone(misplaced(SEIF, "אסור", "rema"))


class Findings(unittest.TestCase):
    def found(self, *rows):
        return findings(rows, lambda book, number: ["", SEIF])

    def test_only_a_row_in_its_own_words_is_judged(self):
        bad = row("shulchan_arukh", "רק שלא")
        hits, checked = self.found(bad, row("shulchan_arukh", "רק שלא", "rema"), row("rosh", "רק שלא"), row("rema", "רק שלא"))
        self.assertEqual([(h[0], h[2]) for h in hits], [(bad, 5)])
        self.assertEqual(checked, 2)

    def test_other_books_are_skipped(self):
        self.assertEqual(self.found(row("shulchan_arukh", "רק", refs=["Beit Yosef, Orach Chayim 13:2:1"])), ([], 0))


if __name__ == "__main__":
    unittest.main()
