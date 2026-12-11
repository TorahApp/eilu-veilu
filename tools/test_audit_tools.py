"""Tests for the read-only report tools: links.py, discover_coverage.py, audit_claims.py, upgrade_inferred.py.

Run from tools/: python3 -m unittest test_audit_tools
None of them touches the network: link and segment lookups are patched.
"""
import io
import json
import tempfile
import unittest
from argparse import Namespace
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

import audit_claims
import discover_coverage
import links
import text
import upgrade_inferred
from links import bounds, bucket, covers
from mapdata import DATA, emit, write_report


def lnk(ref, category="Commentary", index_title=None, title=None, year=None):
    index_title = index_title or ref.rsplit(" ", 1)[0]
    return {"ref": ref, "anchorRef": "Gittin 25a:14", "category": category, "index_title": index_title,
            "compDate": [year] if year is not None else None, "title": title or index_title.split(" on ")[0]}


class Buckets(unittest.TestCase):
    def test_groups(self):
        self.assertEqual(bucket(lnk("Eruvin 37b:14", "Talmud", year=500)), "bavli_parallels")
        self.assertEqual(bucket(lnk("Tosafot on Eruvin 37b:14:1", "Quoting Commentary", year=1150)), "tosafot")
        self.assertEqual(bucket(lnk("Tosafot HaRosh on Kiddushin 1a:1:1", "Quoting Commentary")), "tosafot")  # undated
        self.assertEqual(bucket(lnk("Mishneh Torah, Sales 22:1", "Halakhah", year=1170)), "rambam")
        self.assertEqual(bucket(lnk("Shulchan Arukh, Choshen Mishpat 209:4", "Halakhah", year=1565)), "shulchan_arukh")
        self.assertEqual(bucket(lnk("Rashba on Gittin 25a:1", year=1270)), "rishonim")
        self.assertEqual(bucket(lnk("Rashba on Gittin 25a:1")), "rishonim")  # undated, known by name
        self.assertEqual(bucket(lnk("Rash MiShantz on Mishnah Demai 7:4:4", "Quoting Commentary", year=1180)), "rishonim")
        self.assertEqual(bucket(lnk("Sha'ar HaMelekh on Mishneh Torah, Eruvin 8:7:1", year=1730)), "acharonim")

    def test_medieval_codes_are_rishonim(self):
        self.assertEqual(bucket(lnk("Tur, Choshen Mishpat 209:1", "Halakhah", title="Tur", year=1300)), "rishonim")
        self.assertEqual(bucket(lnk("Sefer Mitzvot Gadol, Positive Commandments 82:1", "Halakhah",
                                    title="Sefer Mitzvot Gadol", year=1243)), "rishonim")

    def test_geonim_are_filed_with_the_rishonim(self):
        self.assertEqual(bucket(lnk("Halakhot Gedolot 1:1", "Halakhah", title="Halakhot Gedolot", year=760)), "rishonim")
        self.assertEqual(bucket(lnk("Rabbeinu Gershom on Bava Batra 3a:1:1", year=980)), "rishonim")
        self.assertEqual(bucket(lnk("Rav Nissim Gaon on Shabbat 2a:1:1", "Quoting Commentary", year=995)), "rishonim")

    def test_later_codes_are_acharonim(self):
        self.assertEqual(bucket(lnk("Arukh HaShulchan, Choshen Mishpat 209:1", "Halakhah", title="Arukh HaShulchan",
                                    year=1865)), "acharonim")
        self.assertEqual(bucket(lnk("Chokhmat Adam 1:1", "Halakhah", title="Chokhmat Adam", year=1795)), "acharonim")
        self.assertEqual(bucket(lnk("Kitzur Shulchan Arukh 1:1", "Halakhah", title="Kitzur", year=1864)), "acharonim")

    def test_undated_rishonim_by_title(self):
        for link in (lnk("Ra'avad on Sifra, Behar 3:1", "Quoting Commentary", title="Ra'avad on Sifra"),
                     lnk("Ra'avad on Mishnah Kinnim 1:1", "Quoting Commentary", title="Ra'avad"),
                     lnk("Chiddushei HaRa'ah on Berakhot 2a:1", title="Chiddushei HaRa'ah"),
                     lnk("Hilkhot HaRamban on Nedarim 1:1", title="Hilkhot HaRamban on Nedarim"),
                     lnk("Sefer HaMakhria 1:1", "Halakhah", title="Sefer HaMakhria"),
                     lnk("Leket Yosher, Yoreh De'ah 1:1", "Halakhah", title="Leket Yosher")):
            self.assertEqual(bucket(link), "rishonim", link["ref"])

    def test_undated_acharonim_by_title(self):
        for title in ("Lechem Mishneh", "Yam shel Shelomoh", "Gevurat Ari"):
            self.assertEqual(bucket(lnk(f"{title} on Yoma 1:1", title=title)), "acharonim", title)

    def test_an_unknown_undated_tosafot_is_not_assumed(self):
        self.assertIsNone(bucket(lnk("Tosafot Chadashim on Mishnah Demai 1:1", "Quoting Commentary")))
        self.assertEqual(bucket(lnk("Tosafot HaRid on Jerusalem Talmud Demai 1:1", "Quoting Commentary",
                                    title="Tosafot HaRid on Jerusalem Talmud Demai")), "tosafot")
        self.assertIsNone(bucket(lnk("Rosh David 12:1", "Quoting Commentary")))  # undated: not 'Rosh'

    def test_code_buckets_need_the_halakhah_category(self):
        self.assertIsNone(bucket(lnk("Mishneh Torah, Sales 22:1", "Reference", year=1170)))
        self.assertIsNone(bucket(lnk("Shulchan Arukh, Choshen Mishpat 209:4", "Reference", year=1565)))

    def test_texts_that_are_not_commentaries_are_left_out(self):
        for link in (lnk("Leviticus 25:14", "Tanakh", title="Torah", year=-1400),
                     lnk("Mishnah Gittin 3:8", "Mishnah", title="Mishnah", year=190),
                     lnk("Tosefta Demai 8:7", "Tosefta", title="Tosefta", year=190),
                     lnk("Jerusalem Talmud Gittin 3:1:1", "Talmud", title="Jerusalem Talmud", year=400),
                     lnk("Sifra, Behar 3:1", "Midrash", title="Sifra", year=250),
                     lnk("Teshuvot Maharam 4:1", "Responsa", title="Teshuvot Maharam", year=1240),
                     lnk("Sefer HeArukh, ברר 1", "Reference", title="Arukh", year=1061)):
            self.assertIsNone(bucket(link), link["ref"])

    def test_later_tosafot_and_dated_names_are_acharonim(self):
        self.assertEqual(bucket(lnk("Tosafot Yom Tov on Mishnah Demai 7:4:1", "Quoting Commentary", year=1613)),
                         "acharonim")
        self.assertEqual(bucket(lnk("Tosafot Rabbi Akiva Eiger on Mishnah Eruvin 3:1:1", "Quoting Commentary",
                                    year=1785)), "acharonim")
        self.assertEqual(bucket(lnk("Rosh David 12:1", "Quoting Commentary", year=1768)), "acharonim")

    def test_modern_and_other_works_are_left_out(self):
        self.assertIsNone(bucket(lnk("Steinsaltz on Gittin 25a:14", year=1950)))
        self.assertIsNone(bucket(lnk("Some Essay 1", "Essay", index_title=None, title="Essay")))
        self.assertIsNone(bucket(lnk("Shoel uMeshiv Mahadura I 1:80:2", "Responsa", year=1825)))

    def test_missing_index_title(self):
        self.assertIsNone(bucket(lnk("x 1", "Talmud") | {"index_title": None}))

    def test_bounds(self):
        self.assertEqual(bounds("Gittin 25a:14-15"), ("Gittin", (50, 14), (50, 15)))
        self.assertEqual(bounds("Mishneh Torah, Sales 22:1-2"), ("Mishneh Torah, Sales", (22, 1), (22, 2)))
        self.assertEqual(bounds("Gittin 25a:15-25b:1"), ("Gittin", (50, 15), (51, 1)))
        self.assertEqual(bounds("Gittin 25a:14"), ("Gittin", (50, 14), (50, 14)))
        self.assertEqual(bounds("Eruvin 37b"), ("Eruvin", (75,), (75,)))

    def test_covers(self):
        self.assertTrue(covers("Gittin 25a:14-15", "Gittin 25a:15"))
        self.assertFalse(covers("Gittin 25a:14-15", "Gittin 25a:16"))
        self.assertTrue(covers("Yoma 55b:6-56b:1", "Yoma 56a:1"))  # an interior segment, not an end
        self.assertTrue(covers("Yoma 55b:6-56b:1", "Yoma 55b:9"))
        self.assertFalse(covers("Yoma 55b:6-56b:1", "Yoma 56b:2"))
        self.assertFalse(covers("Yoma 55b:6-56b:1", "Yoma 55b:5"))
        self.assertTrue(covers("Eruvin 37b", "Eruvin 37b:14"))  # a whole amud
        self.assertFalse(covers("Eruvin 37b", "Eruvin 38a:1"))
        self.assertFalse(covers("Gittin 25a:14", "Tosafot on Gittin 25a:14:1"))

    def test_undated_dropped(self):
        rows = [lnk("Pardes Yosef 1:1", "Quoting Commentary"), lnk("Rashba on Gittin 25a:1"),
                lnk("Steinsaltz on Gittin 25a:14", year=1950), lnk("Sifra, Behar 3:1", "Midrash", title="Sifra")]
        with mock.patch("links.segment_links", lambda ref: rows):
            self.assertEqual([l["ref"] for l in links.undated_dropped("Gittin 25a:14")], ["Pardes Yosef 1:1"])


class LinksCache(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        patcher = mock.patch("links.CACHE_DIR", Path(self.tmp.name))
        patcher.start()
        self.addCleanup(patcher.stop)
        links.segment_links.cache_clear()
        self.addCleanup(links.segment_links.cache_clear)

    def test_path_has_no_colon(self):
        self.assertEqual(links.cache_path("Gittin 25a:14").relative_to(self.tmp.name), Path("Gittin/25a/14.json"))
        self.assertEqual(links.cache_path("Shulchan Arukh, Choshen Mishpat 209:4").relative_to(self.tmp.name),
                         Path("Shulchan Arukh, Choshen Mishpat/209/4.json"))

    def test_downloads_once_then_reads_the_cache(self):
        rows = [lnk("Rashi on Gittin 25a:14:1", year=1065)]
        with mock.patch("links.download", return_value=json.dumps(rows).encode()) as download:
            self.assertEqual(links.segment_links("Gittin 25a:14"), rows)
            links.segment_links.cache_clear()
            self.assertEqual(links.segment_links("Gittin 25a:14"), rows)
        download.assert_called_once_with("Gittin 25a:14")
        self.assertTrue((Path(self.tmp.name) / "Gittin" / "25a" / "14.json").exists())

    def test_missing_collective_title_names_the_ref(self):
        with self.assertRaisesRegex(ValueError, "Rashi on Gittin 25a:14:1"):
            links.collective_title({"ref": "Rashi on Gittin 25a:14:1", "anchorRef": "Gittin 25a:14"})


class SegmentWindow(unittest.TestCase):
    SEGMENTS = {f"25a:{i}": f"seg{i}" for i in range(1, 7)}

    def test_neighbours_on_the_same_amud(self):
        with mock.patch("text.daf_segments", lambda book, daf: self.SEGMENTS):
            self.assertEqual(text.segment_window("Gittin 25a:2"),
                             [(f"Gittin 25a:{i}", f"seg{i}") for i in range(1, 6)])
            self.assertEqual(text.segment_window("Gittin 25a:6", before=0, after=3), [("Gittin 25a:6", "seg6")])
            self.assertEqual(text.segment_hebrew("Gittin 25a:3"), "seg3")
            self.assertIsNone(text.segment_hebrew("Gittin 25a:9"))


def principle(**extra):
    return {"principle": {"id": "t"}, "cases": [{"id": "c1", "refs": ["Gittin 25a:14"]},
                                                 {"id": "c2", "refs": ["Eruvin 37b:14"]}],
            "positions": [], "links": [], "open_questions": [], "excluded_hits": []} | extra


LINKS = {"Gittin 25a:14": [lnk("Tosafot on Sukkah 23b:5:4", year=1150), lnk("Yoma 56b:1", "Talmud"),
                           lnk("Gittin 25b:1-2", "Talmud"), lnk("Rashba on Gittin 25a:14:1", year=1270),
                           lnk("Gittin 24b:9-26a:1", "Talmud"), lnk("Pardes Yosef 1:1", "Quoting Commentary")],
         "Eruvin 37b:14": [lnk("Tosafot on Sukkah 23b:5:4", year=1150), lnk("Steinsaltz on Eruvin 37b:14", year=1950),
                           lnk("Eruvin 37b", "Talmud")]}


@mock.patch("links.segment_links", lambda ref: LINKS[ref])
class Coverage(unittest.TestCase):
    def report(self):
        m = principle(excluded_hits=[{"ref": "Yoma 56b:1", "reason": "x"}], open_questions=[{"q": "?", "refs": ["Gittin 25b:2"]}])
        return discover_coverage.coverage(m)

    def test_ranked_by_cases_and_filtered_by_map(self):
        groups = self.report()["groups"]
        self.assertEqual([(r["ref"], r["cases"]) for r in groups["tosafot"]], [("Tosafot on Sukkah 23b:5:4", ["c1", "c2"])])
        # one excluded hit, a range the map cites a segment of, a range the map cites an interior segment of (25a:14),
        # and the whole amud of a case ref
        self.assertEqual(groups["bavli_parallels"], [])
        self.assertEqual(groups["acharonim"], [])  # Steinsaltz is modern

    def test_markdown(self):
        md = discover_coverage.markdown(self.report(), top=5)
        self.assertIn("- Tosafot on Sukkah 23b:5:4 [Tosafot] (2 cases: c1, c2; from Eruvin 37b:14, Gittin 25a:14)", md)
        self.assertIn("- Rashba on Gittin 25a:14:1 [Rashba] (1 case: c1; from Gittin 25a:14)", md)
        self.assertIn("Left out: 1 undated link no group takes (Pardes Yosef).", md)
        self.assertIn("## acharonim (0)", md)
        self.assertNotIn("more (see --json)", md)
        self.assertIn("- ... 1 more (see --json)", discover_coverage.markdown(self.report(), top=0))


SEGMENTS = {
    "Gittin 25a:1": "קמא", "Gittin 25a:2": "אמר רבי יוחנן יש ברירה", "Gittin 25a:3": "מתקיף לה רב",
    "Gittin 25a:4": "תיובתא דרבי יוחנן תיובתא",
    "Gittin 26b:1": "שלא בפניו",
    "Shulchan Arukh, Choshen Mishpat 209:4": "המוכר דבר שלא בא לעולם לא קנה. הגה: ויש אומרים דקנה",
    "Shulchan Arukh, Choshen Mishpat 209:5": "וכן נהגה מנהגה כהגהת אשר״י",
}


def window(ref, before=1, after=3):
    keys = list(SEGMENTS)
    i = keys.index(ref)
    return [(k, SEGMENTS[k]) for k in keys[max(0, i - before):i + after + 1]
            if k.rsplit(":", 1)[0] == ref.rsplit(":", 1)[0]]


@mock.patch.multiple("audit_claims", segment_hebrew=SEGMENTS.get, segment_window=window)
class AuditFlags(unittest.TestCase):
    SA = "Shulchan Arukh, Choshen Mishpat 209:4"

    def test_rema_gloss_on_shulchan_arukh_rows(self):
        row = {"authority": "shulchan_arukh", "refs": [self.SA], "quote_he": "ויש אומרים דקנה"}
        self.assertEqual(audit_claims.rema_gloss_risk(row), [f"{self.SA}: quote_after_gloss"])
        # an SA quote before the gloss is where it belongs: labelled neutrally, not as a risk
        self.assertEqual(audit_claims.rema_gloss_risk(row | {"quote_he": "לא קנה"}),
                         [f"{self.SA}: gloss in seif (quote before it)"])
        self.assertIsNone(audit_claims.rema_gloss_risk(row | {"authority": "rambam"}))

    def test_a_quote_starting_with_the_gloss_is_after_it(self):
        row = {"authority": "shulchan_arukh", "refs": [self.SA], "quote_he": "הגה: ויש אומרים"}
        self.assertEqual(audit_claims.rema_gloss_risk(row), [f"{self.SA}: quote_after_gloss"])
        self.assertIsNone(audit_claims.rema_gloss_risk(row | {"authority": "rema"}))

    def test_raised_by_and_according_to_name_the_quoted_authority(self):
        link = {"kind": "link", "refs": [self.SA], "quote_he": "ויש אומרים דקנה",
                "ends": {"from": {"authority": "shulchan_arukh"}, "to": {"authority": "shulchan_arukh"}}}
        self.assertIsNone(audit_claims.rema_gloss_risk(link | {"raised_by": "rema"}))
        row = {"authority": "shulchan_arukh", "refs": [self.SA], "quote_he": "לא קנה"}
        self.assertIsNone(audit_claims.rema_gloss_risk(row | {"according_to": "beit_yosef"}))
        self.assertEqual(audit_claims.rema_gloss_risk(row | {"according_to": "rema"}), [f"{self.SA}: quote_before_gloss"])
        self.assertIsNotNone(audit_claims.rema_gloss_risk(row | {"according_to": "self"}))  # not an authority

    def test_rema_rows_flag_a_quote_before_the_gloss(self):
        row = {"authority": "rema", "refs": [self.SA], "quote_he": "לא קנה"}
        self.assertEqual(audit_claims.rema_gloss_risk(row), [f"{self.SA}: quote_before_gloss"])
        self.assertIsNone(audit_claims.rema_gloss_risk(row | {"quote_he": "ויש אומרים דקנה"}))

    def test_links_from_a_code_row(self):
        row = {"kind": "link", "refs": [self.SA], "quote_he": "ויש אומרים דקנה",
               "ends": {"from": {"authority": "shulchan_arukh"}, "to": {"authority": "rava"}}}
        self.assertEqual(audit_claims.rema_gloss_risk(row), [f"{self.SA}: quote_after_gloss"])

    def test_gloss_is_a_whole_word(self):
        row = {"authority": "shulchan_arukh", "refs": ["Shulchan Arukh, Choshen Mishpat 209:5"], "quote_he": "וכן נהגה"}
        self.assertIsNone(audit_claims.rema_gloss_risk(row))

    def test_post_refutation(self):
        row = {"kind": "position", "status": "maskana", "refs": ["Gittin 25a:2"], "quote_he": "יש ברירה"}
        self.assertEqual(audit_claims.post_refutation_risk(row), ["Gittin 25a:3: מתקיף", "Gittin 25a:4: תיובתא"])
        self.assertIsNone(audit_claims.post_refutation_risk(row | {"status": "rejected"}))
        self.assertIsNone(audit_claims.post_refutation_risk(row | {"kind": "link"}))

    def test_post_refutation_skips_segments_the_row_cites(self):
        row = {"kind": "position", "status": "maskana", "refs": ["Gittin 25a:2", "Gittin 25a:3"], "quote_he": "יש ברירה"}
        self.assertEqual(audit_claims.post_refutation_risk(row), ["Gittin 25a:4: תיובתא"])

    def test_multi_ref_quote_mismatch(self):
        row = {"refs": ["Gittin 25a:1", "Gittin 25a:2", "Gittin 25a:3"], "quote_he": "יש ברירה"}
        self.assertIsNone(audit_claims.multi_ref_quote_mismatch(row))  # the others are on the quote's amud
        self.assertEqual(audit_claims.multi_ref_quote_mismatch(row | {"refs": [*row["refs"], "Gittin 26b:1"]}),
                         "quote in Gittin 25a:2; elsewhere: Gittin 26b:1")
        self.assertEqual(audit_claims.multi_ref_quote_mismatch(row | {"quote_he": "אין ברירה"}), "quote in none of 3 refs")
        self.assertIsNone(audit_claims.multi_ref_quote_mismatch(row | {"refs": ["Gittin 25a:1", "Gittin 26b:1"]}))

    def test_next_amud_and_commentaries_are_adjacent(self):
        self.assertTrue(audit_claims.adjacent("Gittin 25a:14", "Gittin 25b:2"))
        self.assertTrue(audit_claims.adjacent("Beitzah 37b:19", "Beitzah 38a:1"))
        self.assertFalse(audit_claims.adjacent("Gittin 25a:14", "Gittin 26a:1"))
        self.assertTrue(audit_claims.adjacent("Tosafot on Gittin 25b:1:3", "Gittin 25a:14"))
        self.assertTrue(audit_claims.adjacent("Maggid Mishneh on Mishneh Torah, Divorce 9:19:1", "Mishneh Torah, Divorce 9:19"))
        self.assertFalse(audit_claims.adjacent("Mishneh Torah, Divorce 9:19", "Mishneh Torah, Divorce 10:1"))
        self.assertTrue(audit_claims.adjacent("Beit Yosef, Even HaEzer 131:6:1", "Shulchan Arukh, Even HaEzer 131:4"))
        self.assertFalse(audit_claims.adjacent("Beit Yosef, Even HaEzer 133:1:1", "Shulchan Arukh, Even HaEzer 131:4"))

    def test_on_inside_a_base_title_is_not_a_commentary(self):
        self.assertEqual(audit_claims.place("Mishneh Torah, Rest on a Holiday 5:20"),
                         ("Mishneh Torah, Rest on a Holiday", "5"))
        self.assertTrue(audit_claims.adjacent("Maggid Mishneh on Mishneh Torah, Rest on a Holiday 5:20:1",
                                              "Mishneh Torah, Rest on a Holiday 5:20"))
        self.assertFalse(audit_claims.adjacent("Mishneh Torah, Things Forbidden on the Altar 1:1",
                                               "Mishneh Torah, Rest on a Holiday 1:1"))

    def test_the_ran_on_the_rif_is_not_on_the_daf(self):
        self.assertFalse(audit_claims.adjacent("Ran on Gittin 12b:16", "Gittin 12b:1"))

    def test_blind_drops_notes(self):
        row = {"id": "l", "note": "ours", "stance_note": "ours", "features_note": "kept",
               "resolution": {"outcome": "answered", "note": "ours", "refs": ["x"]}}
        self.assertEqual(audit_claims.blind(row),
                         {"id": "l", "features_note": "kept", "resolution": {"outcome": "answered", "refs": ["x"]}})

    def test_context_marks_cited_and_resolution(self):
        rows = audit_claims.context(["Gittin 25a:2"], ["Gittin 25a:4"])
        self.assertEqual([(c["ref"], c["role"]) for c in rows], [
            ("Gittin 25a:1", "context"), ("Gittin 25a:2", "cited"), ("Gittin 25a:3", "context"),
            ("Gittin 25a:4", "resolution")])

    def test_context_in_reading_order_with_both_roles(self):
        rows = audit_claims.context(["Gittin 25a:4", "Gittin 25a:2"], ["Gittin 25a:2"])
        self.assertEqual([(c["ref"], c["role"]) for c in rows], [
            ("Gittin 25a:1", "context"), ("Gittin 25a:2", "cited+resolution"), ("Gittin 25a:3", "context"),
            ("Gittin 25a:4", "cited")])


def audit_map():
    pos = {"authority": "rava", "stance": "yesh", "status": "maskana", "refs": ["Gittin 25a:2"], "quote_he": "יש ברירה"}
    return principle(
        positions=[pos | {"id": "p1", "case": "c1", "evidence": "explicit"},
                   pos | {"id": "p2", "case": "c1", "evidence": "explicit", "conditions_evidence": "llm_inferred"},
                   pos | {"id": "p3", "case": "c2", "authority": "shulchan_arukh", "evidence": "explicit"}],
        links=[{"id": "l1", "type": "contradicts", "from": "p1", "to": "p2", "evidence": "stam_attributes",
                "refs": ["Gittin 25a:2"], "quote_he": "יש ברירה", "note": "ours",
                "resolution": {"outcome": "answered", "evidence": "llm_inferred", "refs": ["Gittin 25a:4"], "note": "ours"}},
               {"id": "l2", "type": "same_dispute_as", "from": "c1", "to": "c2", "evidence": "explicit",
                "refs": ["Gittin 25a:2"], "quote_he": "יש ברירה"},
               {"id": "l3", "type": "depends_on", "from": "p1", "to": "x1", "evidence": "explicit",
                "refs": ["Gittin 25a:2"], "quote_he": "יש ברירה"}],
        external_propositions=[{"id": "x1", "principle": "other", "claim": "a claim", "authority": "rema",
                                "refs": ["Gittin 25a:2"], "quote_he": "יש ברירה"}])


def args(**kw):
    return Namespace(**({"only_inferred": False, "codes_only": False, "case": None} | kw))


@mock.patch.multiple("audit_claims", segment_hebrew=SEGMENTS.get, segment_window=window)
class AuditItems(unittest.TestCase):
    def ids(self, **kw):
        return [i["id"] for i in audit_claims.audit_items(audit_map(), args(**kw))]

    def test_every_row_by_default(self):
        self.assertEqual(self.ids(), ["p1", "p2", "p3", "l1", "l2", "l3"])

    def test_only_inferred_includes_conditions_and_resolutions(self):
        self.assertEqual(self.ids(only_inferred=True), ["p2", "l1"])

    def test_codes_only(self):
        self.assertEqual(self.ids(codes_only=True), ["p3", "l3"])  # l3 ends at a Rema proposition

    def test_case_includes_links_between_cases(self):
        self.assertEqual(self.ids(case="c2"), ["p3", "l2"])
        self.assertEqual(self.ids(case="c1"), ["p1", "p2", "l1", "l2", "l3"])  # an external end has no case

    def test_external_ends_reach_the_packet(self):
        l3 = next(i for i in audit_claims.audit_items(audit_map(), args()) if i["id"] == "l3")
        self.assertEqual(l3["ends"]["to"], {"authority": "rema", "principle": "other", "claim": "a claim"})

    def test_inferred_tier_is_shared(self):
        self.assertIs(audit_claims.INFERRED, upgrade_inferred.INFERRED)

    def test_link_item_is_blind_with_resolution_context(self):
        l1 = next(i for i in audit_claims.audit_items(audit_map(), args()) if i["id"] == "l1")
        self.assertNotIn("note", l1)
        self.assertNotIn("note", l1["resolution"])
        self.assertEqual(l1["ends"]["from"], {"authority": "rava", "case": "c1", "stance": "yesh"})
        self.assertEqual({c["ref"]: c["role"] for c in l1["context_he"]}["Gittin 25a:4"], "resolution")
        self.assertEqual(l1["flags"], {})  # a link is not a maskana claim

    def test_position_flags(self):
        p1 = next(i for i in audit_claims.audit_items(audit_map(), args()) if i["id"] == "p1")
        self.assertEqual(p1["flags"], {"post_refutation_risk": ["Gittin 25a:3: מתקיף", "Gittin 25a:4: תיובתא"]})


COMMENTARY_LINKS = {"a": [lnk("Rashba on Gittin 25a:14:1", year=1270), lnk("Tosafot on Gittin 25a:14:1", year=1150),
                          lnk("Yoma 56b:1", "Talmud")],
                    "b": [lnk("Rashba on Gittin 25a:14:1", year=1270), lnk("Ketzot HaChoshen 209:1:1", year=1790)],
                    "c": []}


@mock.patch("links.segment_links", lambda ref: COMMENTARY_LINKS[ref])
class Upgrade(unittest.TestCase):
    def test_targets_every_inferred_claim(self):
        m = principle(
            positions=[{"id": "p1", "evidence": "llm_inferred", "refs": ["a"]},
                       {"id": "p2", "evidence": "explicit", "conditions_evidence": "llm_inferred", "refs": ["b"]},
                       {"id": "p3", "evidence": "explicit", "refs": ["c"]}],
            links=[{"id": "l1", "evidence": "llm_inferred", "type": "opposes", "refs": ["d"]},
                   {"id": "l2", "evidence": "stam_attributes", "type": "contradicts", "refs": ["e"],
                    "resolution": {"evidence": "llm_inferred", "outcome": "answered"}}])
        self.assertEqual(upgrade_inferred.inferred_targets(m), [
            ("position", "p1", "stance", ["a"]), ("position", "p2", "conditions", ["b"]),
            ("link", "l1", "opposes", ["d"]), ("link", "l2", "resolution", ["e"])])

    def test_commentaries_skip_parallels_and_merge_refs(self):
        self.assertEqual(upgrade_inferred.commentaries(["a", "b"]), {
            "tosafot": ["Tosafot on Gittin 25a:14:1"], "rishonim": ["Rashba on Gittin 25a:14:1"],
            "acharonim": ["Ketzot HaChoshen 209:1:1"]})
        self.assertEqual(upgrade_inferred.commentaries(["c"]), {})

    def test_markdown(self):
        items = [{"id": "p1", "kind": "position", "inferred": "stance", "subject": "rava, c1", "refs": ["a"],
                  "commentaries": {"rishonim": ["Rashba on Gittin 25a:14:1"]}},
                 {"id": "p3", "kind": "position", "inferred": "stance", "subject": "rava, c2", "refs": ["c"],
                  "commentaries": {}}]
        self.assertEqual(upgrade_inferred.markdown("t", items).splitlines()[2:], [
            "2 inferred claims. Each lists the commentaries linked to its own refs; none has been read.", "",
            "- **p1** (position stance; rava, c1): a", "  - rishonim: Rashba on Gittin 25a:14:1",
            "- **p3** (position stance; rava, c2): c", "  - no linked commentary"])


class Reports(unittest.TestCase):
    def test_never_written_into_docs_data(self):
        with self.assertRaises(SystemExit):
            write_report(DATA / "bereira" / "report.json", "{}")

    def test_written_elsewhere_with_a_final_newline(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sub" / "report.json"
            write_report(path, "{}")
            self.assertEqual(path.read_text(), "{}\n")
            emit("a\n", path)
            self.assertEqual(path.read_text(), "a\n")

    def test_emit_to_stdout(self):
        out = io.StringIO()
        with redirect_stdout(out):
            emit("a")
            emit("b\n")
        self.assertEqual(out.getvalue(), "a\nb\n")


if __name__ == "__main__":
    unittest.main()
