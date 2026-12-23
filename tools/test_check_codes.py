"""Tests for the ref patterns and the rules_like link checks in check_map.py.

Run from tools/: python3 -m unittest test_check_codes
"""
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from check_map import REF, check_link
from text import daf_segments, segment_hebrew

ERAS = {"rambam": "Rishon", "shulchan_arukh": "Acharon", "maggid_mishneh": "Rishon", "rav": "Amora", "shmuel": "Amora"}


class RefPattern(unittest.TestCase):
    def test_accepts_codes_and_commentaries(self):
        for ref in ["Beitzah 37b:8", "Tosafot on Eruvin 37b:14:1", "Rashi on Eruvin 82a:14:1", "Mishneh Torah, Sales 22:1",
                    "Mishneh Torah, Rest on a Holiday 5:20", "Shulchan Arukh, Choshen Mishpat 209:4",
                    "Shulchan Arukh, Yoreh De'ah 331:1", "Maggid Mishneh on Mishneh Torah, Sales 22:1:1",
                    "Kessef Mishneh on Mishneh Torah, Rest on a Holiday 5:20:1", "Beit Yosef, Orach Chayim 397:10:1",
                    "Siftei Kohen on Shulchan Arukh, Choshen Mishpat 209:4:1", "Be'ur HaGra on Shulchan Arukh, Choshen Mishpat 209:4",
                    "Magen Avraham 397:12", "Mishnah Berurah 397:30", "Ran on Gittin 12b:16", "Ran on Nedarim 46b:3:2",
                    "Tosafot Rid on Pesachim 53a:1", "Rashbam on Bava Batra 31a:3:2",
                    "Rabbeinu Yonah on Berakhot 6a:4", "Rif Rosh Hashanah 7b:2",
                    "Rosh on Rosh Hashanah 3:11:2", "Tur, Orach Chayim 589:1", "Tur, Yoreh Deah 333:1",
                    "Rashba on Bava Kamma 66b:5", "Meiri on Bava Kamma 93b:5",
                    "Hasagot HaRaavad on Mishneh Torah, Robbery and Lost Property 2:7:1",
                    "Jerusalem Talmud Gittin 7:6:3", "Jerusalem Talmud Challah 2:1:5", "Jerusalem Talmud Terumot 6:1:4",
                    "Penei Moshe on Jerusalem Talmud Terumot 6:1:4:5", "Ritva on Ketubot 3a:4", "Beit Shmuel 145:10", "Biur Halacha 38:8:2",
                    "Chelkat Mechokek 144:1", "HaMaor HaKatan on Sukkah 14b:1", "HaMaor HaGadol on Sanhedrin 17a:1", "Milchemet Hashem on Sukkah 14b:1",
                    "Rambam on Mishnah Sukkah 3:1:1", "Tosafot HaRosh on Kiddushin 46b:7", "Shita Mekubetzet on Bava Metzia 113a:7", "Nimukei Yosef on Bava Metzia 36a:5",
                    "Shiltei HaGiborim on Beitzah 20b:4", "Rav Nissim Gaon on Shabbat 133a:1",
                    "Ramban on Leviticus 25:23:1", "Sefer HaChinukh 339:1", "Sefer Yereim 304:2", "Shibbolei HaLeket 294:3", "Chakham Tzvi 86:3", "Tosafot Yeshanim on Yoma 74a:1", "Rabbeinu Chananel on Pesachim 46b:1",
                    "Hasagot HaRamban on Sefer HaMitzvot, Negative Commandments 227:1",
                    "Chiddushei Ramban on Chullin 39b:2", "Penei Yehoshua on Beitzah 12a:7", "Sefer Mitzvot Gadol, Negative Commandments 75:1", "Teshuvot HaRan 43:17", "Terumat HaDeshen, Part I 237:2", "Terumat HaDeshen, Part II 256:1",
                    "Migdal Oz on Mishneh Torah, Sabbath 1:7:1", "Sefer HaTerumah, Simanim 254:1", "Sefer HaTerumah, Psakim 238:1", "Ohr Zarua, Volume II 432:1",
                    "Nekudot HaKesef on Shulchan Arukh, Yoreh De'ah 305:1"]:
            self.assertRegex(ref, REF)

    def test_rejects_malformed(self):
        for ref in ["Mishneh Torah, Sales 22", "Mishneh Torah Sales 22:1", "Shulchan Arukh, Orach Chaim 397:10",
                    "Shulchan Arukh, Choshen Mishpat 209:4:1", "Maggid Mishneh on Mishneh Torah, Sales 22:1",
                    "Rashi on Mishneh Torah, Sales 22:1:1", "Tosafot on Eruvin 37b:14",
                    "Tosafot Rid on Pesachim 53a", "Rabbeinu Yonah on Berakhot 6a", "Rif Rosh Hashanah 7b", "Rosh on Rosh Hashanah 3:11", "Tur, Orach Chayim 589",
                    "Rashba on Bava Kamma 66b", "Meiri on Bava Kamma 93b:5:1", "Rav Nissim Gaon on Shabbat 133a", "Hasagot HaRaavad on Mishneh Torah, Theft 1:11",
                    "Jerusalem Talmud Gittin 7:6", "Jerusalem Talmud Gittin 45b:3", "Beit Shmuel 145", "Biur Halacha 38:8",
                    "Jerusalem Talmud Demai 1:1:1", "Penei Moshe on Jerusalem Talmud Terumot 6:1:4", "HaMaor HaKatan on Sukkah 14b", "HaMaor HaGadol on Sanhedrin 17a", "Milchemet Hashem on Sukkah 14:1",
                    "Rambam on Mishnah Sukkah 3:1", "Rambam on Sukkah 3:1:1",
                    "Tosafot HaRosh on Kiddushin 46b", "Ramban on Leviticus 25:23", "Ramban on Kiddushin 46b:7", "Sefer HaChinukh 339", "Sefer Yereim 304", "Shibbolei HaLeket 294", "Chakham Tzvi 86", "Tosafot Yeshanim on Yoma 74a", "Rabbeinu Chananel on Pesachim 46b",
                    "Hasagot HaRamban on Sefer HaMitzvot 227:1",
                    "Chiddushei Ramban on Chullin 39b", "Penei Yehoshua on Beitzah 12a", "Sefer Mitzvot Gadol, Negative Commandments 75", "Sefer Mitzvot Gadol 75:1", "Teshuvot HaRan 43", "Terumat HaDeshen 237:2", "Terumat HaDeshen, Part III 1:1",
                    "Migdal Oz on Mishneh Torah, Sabbath 1:7", "Sefer HaTerumah 254:1", "Ohr Zarua 432:1", "Ohr Zarua, Volume III 1:1"]:
            self.assertNotRegex(ref, REF)


def pos(id, authority, case="c1", stance="yesh"):
    return {"id": id, "authority": authority, "case": case, "stance": stance}


def nodes(*positions):
    return {"positions": {p["id"]: p for p in positions}, "cases": {"c1": None, "c2": None}, "external": {}}


def rules_like(**extra):
    # refs left empty so check_source fails without fetching; the tests look only at the other messages.
    return {"id": "l", "type": "rules_like", "from": "a", "to": "b", "refs": [], "quote_he": "x", **extra}


def link_errors(link, *positions):
    return [e for e in check_link(link, nodes(*positions), ERAS) if "no refs" not in e]


class RulesLike(unittest.TestCase):
    def test_code_following_an_amora_by_a_commentator(self):
        link = rules_like(evidence="commentator", according_to="maggid_mishneh")
        self.assertEqual(link_errors(link, pos("a", "rambam"), pos("b", "rav")), [])

    def test_code_in_own_words(self):
        link = rules_like(evidence="explicit", according_to="self")
        self.assertEqual(link_errors(link, pos("a", "shulchan_arukh"), pos("b", "rav")), [])

    def test_needs_according_to(self):
        self.assertIn("link l: rules_like needs according_to",
                      link_errors(rules_like(evidence="explicit"), pos("a", "rambam"), pos("b", "rav")))

    def test_no_model_inferred_rules_like(self):
        errors = link_errors(rules_like(evidence="llm_inferred", according_to="self"), pos("a", "rambam"), pos("b", "rav"))
        self.assertTrue(any("rules_like evidence must be one of" in e for e in errors))

    def test_tier_must_fit_reader(self):
        errors = link_errors(rules_like(evidence="commentator", according_to="self"), pos("a", "rambam"), pos("b", "rav"))
        self.assertIn("link l: evidence commentator does not fit according_to self", errors)

    def test_one_case_two_authorities(self):
        link = rules_like(evidence="explicit", according_to="self")
        self.assertIn("link l: rules_like needs one case, two authorities",
                      link_errors(link, pos("a", "rambam"), pos("b", "rav", case="c2")))
        self.assertIn("link l: rules_like needs one case, two authorities",
                      link_errors(link, pos("a", "rambam"), pos("b", "rambam")))

    def test_only_a_code_rules_like(self):
        link = rules_like(evidence="explicit", according_to="self")
        self.assertIn("link l: rules_like must start at a code (rambam, shulchan_arukh), not rav",
                      link_errors(link, pos("a", "rav"), pos("b", "shmuel")))

    def test_stances_must_agree_or_be_explained(self):
        link = rules_like(evidence="explicit", according_to="self")
        msg = "link l: rules_like joins stance ein to stance not_this_principle: say why in stance_note"
        self.assertIn(msg, link_errors(link, pos("a", "rambam", stance="ein"), pos("b", "rav", stance="not_this_principle")))
        explained = rules_like(evidence="explicit", according_to="self", stance_note="Same outcome, other reason.")
        self.assertNotIn(msg, link_errors(explained, pos("a", "rambam", stance="ein"),
                                          pos("b", "rav", stance="not_this_principle")))

    def test_stance_note_must_be_text(self):
        args = (pos("a", "rambam", stance="ein"), pos("b", "rav", stance="not_this_principle"))
        for note in ("", "  ", None, 3, ["x"]):
            errors = link_errors(rules_like(evidence="explicit", according_to="self", stance_note=note), *args)
            self.assertIn("link l: stance_note must be non-empty text", errors)
            self.assertIn("link l: rules_like joins stance ein to stance not_this_principle: say why in stance_note",
                          errors)

    def test_no_stance_note_when_stances_agree(self):
        msg = "link l: rules_like joins stance ein to stance ein, which agree: drop stance_note"
        args = (pos("a", "rambam", stance="ein"), pos("b", "rav", stance="ein"))
        self.assertIn(msg, link_errors(rules_like(evidence="explicit", according_to="self", stance_note="Why."), *args))
        self.assertTrue(any("drop stance_note" in e for e in link_errors(
            rules_like(evidence="explicit", according_to="self", stance_note=""), *args)))
        self.assertEqual(link_errors(rules_like(evidence="explicit", according_to="self"), *args), [])

    def test_split_code_may_follow_either_side(self):
        link = rules_like(evidence="explicit", according_to="self")
        for side in ("yesh", "ein"):
            self.assertEqual(link_errors(link, pos("a", "rambam", stance="split"), pos("b", "rav", stance=side)), [])
        self.assertTrue(any("stance_note" in e for e in link_errors(
            link, pos("a", "rambam", stance="yesh"), pos("b", "rav", stance="split"))))

    def test_according_to_only_on_rules_like(self):
        link = {"id": "l", "type": "opposes", "from": "a", "to": "b", "refs": [], "quote_he": "x",
                "evidence": "explicit", "according_to": "self"}
        self.assertIn("link l: only rules_like has according_to", link_errors(link, pos("a", "rav"), pos("b", "shmuel")))
        self.assertIn("link l: only rules_like has stance_note",
                      link_errors(link | {"stance_note": "x"}, pos("a", "rav"), pos("b", "shmuel")))


class CodeRefsText(unittest.TestCase):
    """segment_hebrew splits a code ref into book and chapter the same way as a Bavli ref (book, amud)."""

    def test_reads_a_code_ref(self):
        with tempfile.TemporaryDirectory() as tmp:
            for book, chapter, loc in [("Mishneh Torah, Sales", "22", "22:1"),
                                       ("Maggid Mishneh on Mishneh Torah, Sales", "22", "22:1:1")]:
                path = Path(tmp) / book / "r" / f"{chapter}.json"
                path.parent.mkdir(parents=True)
                path.write_text(json.dumps({"segments": {loc: {"he": ["<b>אֵין</b> אָדָם"]}}}))
            daf_segments.cache_clear()
            with mock.patch.dict(os.environ, {"BAVLI_DATA_DIR": tmp}):
                self.assertEqual(segment_hebrew("Mishneh Torah, Sales 22:1"), "אין אדם")
                self.assertEqual(segment_hebrew("Maggid Mishneh on Mishneh Torah, Sales 22:1:1"), "אין אדם")
                self.assertIsNone(segment_hebrew("Mishneh Torah, Sales 22:2"))
            daf_segments.cache_clear()


if __name__ == "__main__":
    unittest.main()
