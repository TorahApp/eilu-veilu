"""Tests for tools/build_code_index.py and the code_index freshness check in check_map.py.

Run from repo root: python3 -m unittest discover -s tools -p 'test_code_index.py'
"""
import re
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from build_code_index import (ROLE_LABELS, SA_LAB_BASE, code_index, count_seifim, is_code_ref, lab_url,
                              parse_code_ref, render_code_index_md)
from check_map import BUILD_CODE_INDEX, LINK_ENDS, REF, check_code_index, check_map, check_source
from mapdata import format_json


class ParseAndLabUrl(unittest.TestCase):
    def test_parses_direct_sa_and_mt_refs(self):
        self.assertEqual(parse_code_ref("Shulchan Arukh, Orach Chayim 55:16"), ("Shulchan Arukh", "Orach Chayim", "55", "16"))
        self.assertEqual(parse_code_ref("Shulchan Arukh, Yoreh De'ah 234:7"), ("Shulchan Arukh", "Yoreh De'ah", "234", "7"))
        self.assertEqual(parse_code_ref("Shulchan Arukh, Even HaEzer 145:2"), ("Shulchan Arukh", "Even HaEzer", "145", "2"))
        self.assertEqual(parse_code_ref("Shulchan Arukh, Choshen Mishpat 209:4"), ("Shulchan Arukh", "Choshen Mishpat", "209", "4"))
        self.assertEqual(parse_code_ref("Mishneh Torah, Sales 22:1"), ("Mishneh Torah", "Sales", "22", "1"))
        self.assertEqual(
            parse_code_ref("Mishneh Torah, Tefillin, Mezuzah and the Torah Scroll 1:1"),
            ("Mishneh Torah", "Tefillin, Mezuzah and the Torah Scroll", "1", "1"),
        )
        self.assertEqual(
            parse_code_ref("Mishneh Torah, Shofar, Sukkah and Lulav 3:2"),
            ("Mishneh Torah", "Shofar, Sukkah and Lulav", "3", "2"),
        )
        self.assertRegex("Mishneh Torah, Tefillin, Mezuzah and the Torah Scroll 1:1", REF)
        self.assertRegex("Maggid Mishneh on Mishneh Torah, Tefillin, Mezuzah and the Torah Scroll 1:1:1", REF)

    def test_ignores_bavli_and_commentaries(self):
        for ref in [
            "Beitzah 37b:11",
            "Rashi on Eruvin 82a:14:1",
            "Maggid Mishneh on Mishneh Torah, Sales 22:1:1",
            "Beit Yosef, Orach Chayim 397:10:1",
            "Siftei Kohen on Shulchan Arukh, Choshen Mishpat 209:4:1",
            "Be'ur HaGra on Shulchan Arukh, Choshen Mishpat 212:20",
            "Mishnah Berurah 397:30",
        ]:
            self.assertFalse(is_code_ref(ref), ref)
            self.assertIsNone(parse_code_ref(ref), ref)

    def test_check_map_rejects_unparseable_code_refs(self):
        bad_refs = [
            "Shulchan Arukh, Choshen Mishpat 209:4-5",
            "Shulchan Arukh, Choshen Mishpat 209",
            "Shulchan Arukh, Choshen Mishpat 209:4:1",
            "Mishneh Torah, Sales 22:1-2",
            "Mishneh Torah, Sales 22",
            "Mishneh Torah, Sales 22:1:1",
        ]
        for ref in bad_refs:
            self.assertTrue(is_code_ref(ref), ref)
            self.assertIsNone(parse_code_ref(ref), ref)
            errs = check_source("case c", [ref], require_quote=False)
            self.assertEqual(len(errs), 1, ref)
            self.assertIn("cannot be indexed", errs[0], ref)
            with mock.patch("check_map.REF", re.compile(r".+")):
                errs_wide = check_source("case c", [ref], require_quote=False)
                self.assertEqual(len(errs_wide), 1, ref)
                self.assertIn("cannot be indexed", errs_wide[0], ref)

        m = {
            "principle": {"id": "alpha", "he": "אלפא", "en": "Alpha", "stances": ["yesh", "ein"]},
            "authorities": [{"id": "shulchan_arukh", "name": "Shulchan Arukh", "he": "שולחן ערוך", "era": "Acharon"}],
            "cases": [{"id": "c1", "summary": "Case", "refs": ["Shulchan Arukh, Choshen Mishpat 209:4-5"]}],
            "positions": [],
            "links": [],
            "open_questions": [{"q": "Q?", "refs": ["Mishneh Torah, Sales 22:1:1"]}],
            "excluded_hits": [{"ref": "Shulchan Arukh, Orach Chayim 55", "reason": "r"}],
        }
        errs = check_map(m)
        self.assertTrue(any("209:4-5" in e and "cannot be indexed" in e for e in errs), errs)
        self.assertTrue(any("22:1:1" in e and "cannot be indexed" in e for e in errs), errs)
        self.assertTrue(any("Orach Chayim 55" in e and "cannot be indexed" in e for e in errs), errs)

    def test_lab_url_four_parts_and_skips_appendices_and_mt(self):
        self.assertEqual(lab_url("Shulchan Arukh", "Orach Chayim", "55", "16"), f"{SA_LAB_BASE}/oc/55/16")
        self.assertEqual(lab_url("Shulchan Arukh", "Yoreh De'ah", "234", "7"), f"{SA_LAB_BASE}/yd/234/7")
        self.assertEqual(lab_url("Shulchan Arukh", "Even HaEzer", "145", "2"), f"{SA_LAB_BASE}/eh/145/2")
        self.assertEqual(lab_url("Shulchan Arukh", "Choshen Mishpat", "209", "4"), f"{SA_LAB_BASE}/cm/209/4")
        self.assertIsNone(lab_url("Shulchan Arukh", "Even HaEzer, Seder HaGet", "1", "1"))
        self.assertIsNone(lab_url("Shulchan Arukh", "Even HaEzer, Seder Halitzah", "1", "5"))
        self.assertIsNone(lab_url("Mishneh Torah", "Sales", "22", "1"))


class RoleLabels(unittest.TestCase):
    def test_covers_every_role_without_underscores(self):
        expected = set(LINK_ENDS) | {
            "position", "resolution", "premise_resolution", "external_proposition",
            "case", "open_question", "excluded_hit",
        }
        self.assertTrue(expected <= set(ROLE_LABELS), sorted(expected - set(ROLE_LABELS)))
        for role, label in ROLE_LABELS.items():
            self.assertTrue(label and isinstance(label, str), role)
            self.assertNotIn("_", label, f"{role}: {label!r}")


def sample_map():
    return {
        "principle": {"id": "alpha", "he": "אלפא", "en": "Alpha"},
        "cases": [
            {"id": "c_sales", "title": "Future fruit sale", "refs": ["Bava Metzia 33b:1", "Shulchan Arukh, Choshen Mishpat 209:4"]},
            {"id": "c_other", "title": "Other case", "refs": ["Gittin 25a:1"]},
        ],
        "positions": [
            {"id": "p_sa_209", "authority": "shulchan_arukh", "case": "c_sales", "stance": "ein", "status": "maskana",
             "refs": ["Shulchan Arukh, Choshen Mishpat 209:4", "Beur HaGra on Shulchan Arukh, Choshen Mishpat 209:19",
                      "Shulchan Arukh, Choshen Mishpat 209:4"]},
            {"id": "p_sa_60", "authority": "shulchan_arukh", "case": "c_sales", "stance": "yesh", "status": "maskana",
             "refs": ["Shulchan Arukh, Choshen Mishpat 60:1"]},
            {"id": "p_rav", "authority": "rav", "case": "c_sales", "stance": "ein", "status": "maskana", "refs": ["Bava Metzia 33b:1"]},
            {"id": "p_mt_10", "authority": "rambam", "case": "c_sales", "stance": "ein", "status": "maskana",
             "refs": ["Mishneh Torah, Sales 22:10"]},
            {"id": "p_mt_2", "authority": "rambam", "case": "c_other", "stance": "yesh", "status": "maskana",
             "refs": ["Mishneh Torah, Sales 22:2"]},
            {"id": "p_mt_tefillin", "authority": "rambam", "case": "c_other", "stance": "ein", "status": "maskana",
             "refs": ["Mishneh Torah, Tefillin, Mezuzah and the Torah Scroll 1:1"]},
        ],
        "links": [
            {"id": "l_rl", "type": "rules_like", "from": "p_sa_209", "to": "p_rav",
             "refs": ["Shulchan Arukh, Choshen Mishpat 209:4"],
             "premise_resolution": {"outcome": "answered", "refs": ["Shulchan Arukh, Choshen Mishpat 209:5"], "note": "n"}},
            {"id": "l_contra", "type": "contradicts", "from": "p_mt_10", "to": "p_mt_2",
             "refs": ["Mishneh Torah, Sales 22:2"],
             "resolution": {"outcome": "answered", "refs": ["Mishneh Torah, Sales 22:3"], "note": "n"}},
            {"id": "l_same", "type": "same_dispute_as", "from": "c_sales", "to": "c_other",
             "refs": ["Shulchan Arukh, Choshen Mishpat 60:2"]},
        ],
        "external_propositions": [
            {"id": "x_bereira", "principle": "bereira", "authority": "rambam",
             "claim": "No bereira in Torah law.",
             "refs": ["Mishneh Torah, Sales 22:4"]},
        ],
        "open_questions": [
            {"q": "Check OC 55:16.", "refs": ["Shulchan Arukh, Orach Chayim 55:16"]},
            {"q": "R. Meir's 'a person knows ... and resolved' applies here (MT Sales 22:5). Does it extend further? Third sentence.",
             "refs": ["Mishneh Torah, Sales 22:5"]},
        ],
        "excluded_hits": [
            {"ref": "Shulchan Arukh, Even HaEzer, Seder HaGet 1:1", "reason": "Appendix wording only."},
        ],
    }


class CodeIndexBuild(unittest.TestCase):
    def test_groups_orders_and_records_roles(self):
        idx = code_index([sample_map()])
        self.assertEqual(idx["role_labels"], ROLE_LABELS)
        works = idx["works"]
        self.assertEqual(list(works.keys()), ["Shulchan Arukh", "Mishneh Torah"])
        # Orach Chayim precedes Choshen Mishpat; appendix sorts after standard four parts
        self.assertEqual(list(works["Shulchan Arukh"].keys()), ["Orach Chayim", "Choshen Mishpat", "Even HaEzer, Seder HaGet"])
        # Tefillin (Sefer Ahavah) precedes Sales (Sefer Kinyan) even though both have valid BOOK_ORDER positions
        self.assertEqual(list(works["Mishneh Torah"].keys()), ["Tefillin, Mezuzah and the Torah Scroll", "Sales"])
        # Simanim sort numerically ("60" before "209"), halakhot sort numerically ("2" before "10")
        self.assertEqual(list(works["Shulchan Arukh"]["Choshen Mishpat"].keys()), ["60", "209"])
        self.assertEqual(list(works["Mishneh Torah"]["Sales"]["22"].keys()), ["2", "3", "4", "5", "10"])

        cm209 = works["Shulchan Arukh"]["Choshen Mishpat"]["209"]["4"]
        self.assertEqual(cm209["lab_url"], f"{SA_LAB_BASE}/cm/209/4")
        # Duplicate ref on p_sa_209 deduplicated; commentary Beur HaGra 209:19 not indexed
        self.assertEqual([e["role"] for e in cm209["entries"]], ["position", "rules_like", "case"])
        self.assertNotIn("19", works["Shulchan Arukh"]["Choshen Mishpat"]["209"])

        # Premise resolution, resolution, external proposition, and same_dispute_as roles
        prem = works["Shulchan Arukh"]["Choshen Mishpat"]["209"]["5"]["entries"]
        self.assertEqual(prem, [{
            "principle": "alpha", "case": "c_sales", "case_title": "Future fruit sale",
            "role": "premise_resolution", "link": "l_rl", "position": "p_sa_209",
            "from": "p_sa_209", "to": "p_rav",
        }])
        res = works["Mishneh Torah"]["Sales"]["22"]["3"]["entries"]
        self.assertEqual(res, [{
            "principle": "alpha", "case": "c_sales", "case_title": "Future fruit sale",
            "role": "resolution", "link": "l_contra", "position": "p_mt_10",
            "from": "p_mt_10", "to": "p_mt_2",
        }])
        ext = works["Mishneh Torah"]["Sales"]["22"]["4"]["entries"]
        self.assertEqual(ext, [{
            "principle": "alpha", "role": "external_proposition", "external": "x_bereira",
            "authority": "rambam", "claim": "No bereira in Torah law.",
        }])
        same = works["Shulchan Arukh"]["Choshen Mishpat"]["60"]["2"]["entries"]
        self.assertEqual(same, [{
            "principle": "alpha", "case": "c_sales", "case_title": "Future fruit sale",
            "role": "same_dispute_as", "link": "l_same", "from": "c_sales", "to": "c_other",
        }])

        # Contradicts link citing MT Sales 22:2 selects p_mt_2 (the endpoint that cites 22:2)
        mt2 = works["Mishneh Torah"]["Sales"]["22"]["2"]
        self.assertNotIn("lab_url", mt2)
        contra = [e for e in mt2["entries"] if e["role"] == "contradicts"][0]
        self.assertEqual(contra["position"], "p_mt_2")
        self.assertEqual(contra["case"], "c_other")
        self.assertEqual(contra["link"], "l_contra")

        # Open question and set-aside appendix hit
        oc55 = works["Shulchan Arukh"]["Orach Chayim"]["55"]["16"]
        self.assertEqual(oc55["entries"], [{"principle": "alpha", "role": "open_question", "index": 0, "text": "Check OC 55:16."}])
        app = works["Shulchan Arukh"]["Even HaEzer, Seder HaGet"]["1"]["1"]
        self.assertNotIn("lab_url", app)
        self.assertEqual(app["entries"], [{"principle": "alpha", "role": "excluded_hit", "reason": "Appendix wording only."}])

        self.assertEqual(count_seifim(idx), {"Shulchan Arukh": 6, "Mishneh Torah": 6})

    def test_markdown_rendering(self):
        idx = code_index([sample_map()])
        md = render_code_index_md(idx, {"shulchan_arukh": {"name": "Shulchan Arukh"}, "rambam": {"name": "Rambam"}},
                                  [{"id": "alpha"}])
        self.assertIn("## Shulchan Arukh (6 seifim)", md)
        self.assertIn("## Mishneh Torah (6 halakhot)", md)
        self.assertIn(f"[Shulchan Aruch Lab]({SA_LAB_BASE}/cm/209/4)", md)
        self.assertNotIn("Seder HaGet/1/1", md)
        # Human role labels, no raw underscores in prose labels
        self.assertIn("rules like `l_rl`", md)
        self.assertNotIn("rules_like `l_rl`", md)
        self.assertIn("premise resolution `l_rl`", md)
        self.assertIn("resolution `l_contra`", md)
        self.assertIn("same dispute `l_same`", md)
        self.assertIn("external proposition `x_bereira` (Rambam): No bereira in Torah law.", md)
        # Single-sentence open question kept intact; multi-sentence open question truncated to first sentence with pointer
        self.assertIn("open question: Check OC 55:16.\n", md)
        self.assertIn(
            "open question: R. Meir's 'a person knows ... and resolved' applies here (MT Sales 22:5). ([full question](alpha/map.md#open-questions))",
            md,
        )
        self.assertNotIn("Does it extend further?", md)
        self.assertIn("set-aside hit: Appendix wording only.", md)

    def test_check_code_index_missing_fresh_and_stale(self):
        idx = code_index([sample_map()])
        md = render_code_index_md(idx, {}, [{"id": "alpha"}])
        with tempfile.TemporaryDirectory() as d:
            jp, mp = Path(d) / "code_index.json", Path(d) / "code_index.md"
            self.assertEqual(check_code_index(jp, mp, idx, md), [
                f"code_index.json: missing (run {BUILD_CODE_INDEX})",
                f"code_index.md: missing (run {BUILD_CODE_INDEX})",
            ])
            jp.write_text(format_json(idx))
            mp.write_text(md)
            self.assertEqual(check_code_index(jp, mp, idx, md), [])
            jp.write_text("{}\n")
            self.assertEqual(check_code_index(jp, mp, idx, md), [f"code_index.json: stale (run {BUILD_CODE_INDEX})"])
            jp.write_text(format_json(idx))
            mp.write_text("# stale\n")
            self.assertEqual(check_code_index(jp, mp, idx, md), [f"code_index.md: stale (run {BUILD_CODE_INDEX})"])

    def test_live_code_index_is_fresh(self):
        self.assertEqual(check_code_index(), [])


if __name__ == "__main__":
    unittest.main()
