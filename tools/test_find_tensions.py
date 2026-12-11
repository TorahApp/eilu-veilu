"""Tests for find_tensions.py on small hand-made maps.

Run from tools/: python3 -m unittest test_find_tensions
"""
import unittest
from unittest import mock

from check_map import raised_by_errors
import find_tensions as ft
from find_tensions import (by_raiser, external_checks, find_tensions, md_principle, new_candidates,
                            recall, shared_authorities, summary)


def pos(id, authority, case, stance, according_to="stam", status="maskana", **extra):
    return {"id": id, "authority": authority, "case": case, "stance": stance, "according_to": according_to,
            "status": status, "refs": [f"Ref {id}"], **extra}


def link(type, frm, to, **extra):
    return {"id": f"l_{frm}_{type}_{to}", "type": type, "from": frm, "to": to, "refs": ["Ref link"], **extra}


ERAS = {"tos": "Rishon", "amora": "Amora"}


def make_map(positions, links=(), pid="p1", external=(), features=None):
    authorities = sorted({p["authority"] for p in positions} | {p["according_to"] for p in positions} | set(ERAS))
    return {"principle": {"id": pid}, "cases": [{"id": c, "features": f} for c, f in (features or {}).items()],
            "authorities": [{"id": a, "name": a} | ({"era": ERAS[a]} if a in ERAS else {}) for a in authorities],
            "positions": list(positions), "links": list(links), "external_propositions": list(external)}


def kinds(m):
    return {frozenset(t["ids"]): t["kind"] for t in find_tensions(m)}


class SameAuthority(unittest.TestCase):
    def test_plain_contradiction(self):
        m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "x", "c2", "ein")])
        self.assertEqual(kinds(m), {frozenset({"a", "b"}): "unanswered"})

    def test_same_case_and_non_stances_are_not_compared(self):
        m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "x", "c1", "ein", according_to="r"),
                      pos("c", "x", "c2", "not_this_principle"), pos("d", "x", "c3", "split")])
        self.assertEqual(kinds(m), {})

    def test_dropped_side_is_answered(self):
        m = make_map([pos("a", "x", "c1", "yesh", status="reversed"), pos("b", "x", "c2", "ein")])
        self.assertEqual(kinds(m)[frozenset({"a", "b"})], "answered")

    def test_two_named_readers_are_not_compared(self):
        m = make_map([pos("a", "x", "c1", "yesh", according_to="r1"), pos("b", "x", "c2", "ein", according_to="r2")])
        self.assertEqual(kinds(m), {})

    def test_reader_with_own_row_explains(self):
        m = make_map([pos("a", "x", "c1", "yesh", according_to="r"), pos("b", "x", "c2", "ein"),
                      pos("b2", "x", "c2", "not_this_principle", according_to="r")])
        self.assertEqual(kinds(m)[frozenset({"a", "b"})], "explained")

    def test_branches_clash(self):
        m = make_map([pos("a", "x", "c1", "yesh", branch="B1"), pos("b", "x", "c2", "ein", branch="B2")])
        self.assertEqual(kinds(m), {})

    def test_conditions_on_both_sides_explain(self):
        m = make_map([pos("a", "x", "c1", "yesh", conditions="rabbinic"), pos("b", "x", "c2", "ein", conditions="Torah")])
        self.assertEqual(kinds(m)[frozenset({"a", "b"})], "explained")

    def test_condition_on_one_side_still_contradicts(self):
        m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "x", "c2", "ein", conditions="Torah")])
        t = find_tensions(m)[0]
        self.assertEqual(t["kind"], "unanswered")
        self.assertIn("only `b` is scoped", t["reason"])

    def test_scoped_variant_explains(self):
        m = make_map([pos("a", "x", "c1", "yesh"), pos("a2", "x", "c1", "split", conditions="rabbinic only"),
                      pos("b", "x", "c2", "ein")], [link("alternative_reading", "a2", "a")])
        self.assertEqual(kinds(m)[frozenset({"a", "b"})], "explained")

    def test_live_block_answers_but_standoff_does_not(self):
        rows = [pos("a", "x", "c1", "yesh"), pos("b", "x", "c2", "ein"), pos("w", "x", "c2", "not_this_principle")]
        self.assertEqual(kinds(make_map(rows, [link("defeats_inference", "w", "b")]))[frozenset({"a", "b"})], "answered")
        both = [link("defeats_inference", "w", "b"), link("defeats_inference", "b", "w")]
        self.assertEqual(kinds(make_map(rows, both))[frozenset({"a", "b"})], "unanswered")


class Inference(unittest.TestCase):
    def test_opposite_premise(self):
        m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "y", "c2", "ein")], [link("follows_from", "a", "b")])
        rules = {t["rule"] for t in find_tensions(m)}
        self.assertIn("inference", rules)

    def test_follower_inherits_premise(self):
        m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "y", "c2", "yesh"), pos("c", "x", "c3", "ein")],
                     [link("follows_from", "a", "b")])
        t = [t for t in find_tensions(m) if t["rule"] == "inherited"]
        self.assertEqual([set(t[0]["ids"]), t[0]["kind"]], [{"c", "a<=b"}, "unanswered"])

    def test_dropped_premise(self):
        m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "x", "c2", "yesh", status="rejected")],
                     [link("follows_from", "a", "b")])
        self.assertTrue(any("premise `b` is rejected" in t["reason"] for t in find_tensions(m)))


class LinkStructure(unittest.TestCase):
    def test_opposes_with_same_stance(self):
        m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "y", "c1", "yesh")], [link("opposes", "a", "b")])
        self.assertTrue(any("both rows are yesh" in t["reason"] for t in find_tensions(m)))

    def test_unlinked_rivals(self):
        m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "x", "c1", "ein")])
        self.assertEqual(find_tensions(m)[0]["rule"], "link_structure")


class SelfTest(unittest.TestCase):
    def test_contradicts_is_answer_key_not_input(self):
        rows = [pos("a", "x", "c1", "yesh"), pos("b", "x", "c2", "ein"), pos("c", "x", "c3", "ein")]
        m = make_map(rows, [link("contradicts", "a", "b", resolution={"outcome": "open"})])
        found = find_tensions(m)
        self.assertEqual([r["found"] for r in recall(m, found)], [True])
        cands = new_candidates(m, found)
        self.assertEqual([frozenset(t["ids"]) for t in cands], [frozenset({"a", "c"})])
        self.assertEqual(cands[0]["echoes"], "l_a_contradicts_b")


class RecallByRaiser(unittest.TestCase):
    def rows(self):
        return [pos("a", "x", "c1", "yesh"), pos("b", "x", "c2", "ein"), pos("c", "x", "c3", "ein", according_to="tos"),
                pos("d", "x", "c4", "ein"), pos("e", "x", "c5", "yesh", according_to="amora")]

    def known(self, frm, to, **extra):
        return link("contradicts", frm, to, resolution={"outcome": "answered"}, **extra)

    def test_gemara_and_commentator_are_scored_apart(self):
        m = make_map(self.rows(), [self.known("a", "b"), self.known("a", "c", raised_by="tos"),
                                   self.known("e", "d", raised_by="amora")])
        groups = by_raiser(recall(m, find_tensions(m)))
        self.assertEqual(list(groups), ["stam", "tos"])
        self.assertEqual([r["link"] for r in groups["stam"]], ["l_a_contradicts_b", "l_e_contradicts_d"])

    def test_commentator_row_is_marked_as_its_own(self):
        m = make_map(self.rows(), [self.known("a", "c", raised_by="tos")])
        r = recall(m, find_tensions(m))[0]
        self.assertEqual([r["found"], r["own_rows"]], [True, ["c"]])

    def test_commentator_links_are_not_new_candidates(self):
        m = make_map(self.rows(), [self.known("a", "c", raised_by="tos")])
        cands = {frozenset(t["ids"]) for t in new_candidates(m, find_tensions(m))}
        self.assertNotIn(frozenset({"a", "c"}), cands)
        self.assertIn(frozenset({"a", "b"}), cands)

    def test_report_and_summary_have_one_recall_per_raiser(self):
        m = make_map(self.rows(), [self.known("a", "b"), self.known("a", "c", raised_by="tos")])
        found = find_tensions(m)
        p = {"id": "p1", "he": "", "recall": recall(m, found), "candidates": new_candidates(m, found)}
        text = "\n".join(md_principle(p, {}, [], {"tos": "Tosafot"}))
        self.assertIn("## Recall on the Gemara's own contradictions", text)
        self.assertIn("## Recall on Tosafot's contradictions", text)
        self.assertIn("`c`*", text)
        line = summary({"principles": [p], "shared_authorities": {}})
        self.assertIn("stam 1 of 1 (100%); tos 1 of 1 (100%)", line)

    def test_found_through_a_cited_row(self):
        # f rests on k, and k is in a standoff with w: the tension on (f, k) cites w, so a kashya on (f, w) is found.
        rows = [pos("f", "x", "c2", "ein"), pos("k", "x", "c1", "ein"), pos("w", "x", "c1", "not_this_principle")]
        links = [link("follows_from", "f", "k"), link("defeats_inference", "w", "k"), link("defeats_inference", "k", "w"),
                 link("contradicts", "f", "w", resolution={"outcome": "answered"}, raised_by="tos")]
        m = make_map(rows, links)
        r = recall(m, find_tensions(m))[0]
        self.assertEqual([r["found"], r["cited"]], [True, True])

    def standoff_map(self, f_extra, w_extra):
        rows = [pos("f", "x", "c2", "ein", **f_extra), pos("k", "x", "c1", "ein", according_to="r1"),
                pos("w", "x", "c1", "yesh", **w_extra)]
        links = [link("follows_from", "f", "k"), link("defeats_inference", "w", "k"), link("defeats_inference", "k", "w"),
                 link("contradicts", "f", "w", resolution={"outcome": "answered"}, raised_by="tos")]
        return make_map(rows, links)

    def test_cited_row_under_another_reader_does_not_count(self):
        m = self.standoff_map({"according_to": "r1"}, {"according_to": "r2"})
        self.assert_cited_but_not_credited(m)

    def test_cited_row_on_another_branch_does_not_count(self):
        m = self.standoff_map({"branch": "B1"}, {"branch": "B2"})
        self.assert_cited_but_not_credited(m)

    def assert_cited_but_not_credited(self, m):
        found = find_tensions(m)
        self.assertTrue(any(t["kind"] == "unanswered" and t["cited"] == ["w"] for t in found))
        self.assertFalse(recall(m, found)[0]["found"])

    def test_cited_rows_of_an_explained_pair_do_not_count(self):
        rows = [pos("a", "x", "c1", "yesh", according_to="r"), pos("b", "x", "c2", "ein"),
                pos("b2", "x", "c2", "not_this_principle", according_to="r")]
        m = make_map(rows, [link("contradicts", "a", "b2", resolution={"outcome": "answered"}, raised_by="tos")])
        self.assertFalse(recall(m, find_tensions(m))[0]["found"])


class RaisedByCheck(unittest.TestCase):
    def kashya(self, **extra):
        return {"type": "contradicts", "evidence": "llm_inferred", **extra}

    def test_absent_raiser_defaults_to_the_gemara(self):
        self.assertEqual(raised_by_errors("l", self.kashya(evidence="stam_attributes"), {}), [])

    def test_null_or_non_string_raiser_is_rejected(self):
        for bad in (None, 3, ["tos"]):
            self.assertTrue(raised_by_errors("l", self.kashya(raised_by=bad), {"tos": "Rishon"}), bad)

    def test_commentator_kashya_needs_a_commentator_raiser(self):
        eras = {"tos": "Rishon"}
        self.assertEqual(raised_by_errors("l", self.kashya(evidence="commentator", raised_by="tos"), eras), [])
        self.assertTrue(raised_by_errors("l", self.kashya(evidence="commentator"), eras))

    def test_raiser_only_on_contradicts(self):
        self.assertTrue(raised_by_errors("l", {"type": "opposes", "evidence": "llm_inferred", "raised_by": "stam"}, {}))


class AcrossPrinciples(unittest.TestCase):
    def test_shared_authorities_and_external(self):
        x = {"id": "e1", "principle": "p2", "authority": "x", "claim": "...", "refs": []}
        m1 = make_map([pos("a", "x", "c1", "yesh")], pid="p1", external=[x])
        m2 = make_map([pos("q", "x", "k1", "ein")], pid="p2")
        self.assertEqual(shared_authorities([m1, m2]), {"x": {"p1": ["yesh"], "p2": ["ein"]}})
        self.assertEqual(external_checks([m1, m2])[0]["rows"], ["q"])

    def test_stances_never_compare_across_principles(self):
        m1, m2 = make_map([pos("a", "x", "c1", "yesh")], pid="p1"), make_map([pos("q", "x", "k1", "ein")], pid="p2")
        self.assertEqual(find_tensions(m1) + find_tensions(m2), [])


class ReviewFixes(unittest.TestCase):
    def test_unlinked_rivals_ignore_contradicts(self):
        rows = [pos("a", "x", "c1", "yesh"), pos("b", "x", "c1", "ein")]
        m = make_map(rows, [link("contradicts", "a", "b", resolution={"outcome": "open"})])
        self.assertEqual([t["rule"] for t in find_tensions(m)], ["link_structure"])

    def test_contested_named_blocker_binds_only_its_reader(self):
        rows = [pos("a", "x", "c1", "ein"), pos("w", "x", "c1", "not_this_principle", according_to="r1", status="contested"),
                pos("b", "x", "c2", "yesh", according_to="r2"), pos("c", "x", "c3", "yesh", according_to="r1")]
        m = make_map(rows, [link("defeats_inference", "w", "a")])
        k = kinds(m)
        self.assertEqual(k[frozenset({"a", "b"})], "unanswered")
        self.assertEqual(k[frozenset({"a", "c"})], "explained")

    def test_settled_named_blocker_binds_the_plain_reading(self):
        rows = [pos("a", "x", "c1", "ein"), pos("w", "x", "c1", "not_this_principle", according_to="r1"),
                pos("b", "x", "c2", "yesh")]
        self.assertEqual(kinds(make_map(rows, [link("defeats_inference", "w", "a")]))[frozenset({"a", "b"})], "answered")

    def test_status_is_checked_on_both_rows_before_blocks(self):
        rows = [pos("a", "x", "c1", "ein"), pos("w", "x", "c1", "not_this_principle"),
                pos("b", "x", "c2", "yesh", status="reversed")]
        t = find_tensions(make_map(rows, [link("defeats_inference", "w", "a")]))[0]
        self.assertIn("`b` is reversed", t["reason"])

    def test_variant_must_be_a_split_alternative_reading(self):
        rows = [pos("a", "x", "c1", "yesh"), pos("a2", "x", "c1", "ein", conditions="even in rabbinic law"),
                pos("b", "x", "c2", "ein")]
        m = make_map(rows, [link("reverses_attribution", "a2", "a")])
        self.assertEqual(kinds(m)[frozenset({"a", "b"})], "unanswered")

    def test_dropped_shadow_does_not_explain(self):
        rows = [pos("a", "x", "c1", "yesh", according_to="r"), pos("b", "x", "c2", "ein"),
                pos("b2", "x", "c2", "not_this_principle", according_to="r", status="rejected")]
        self.assertEqual(kinds(make_map(rows))[frozenset({"a", "b"})], "unanswered")

    def test_dropped_inference_link_is_ignored(self):
        rows = [pos("a", "x", "c1", "yesh"), pos("b", "y", "c2", "ein")]
        m = make_map(rows, [link("follows_from", "a", "b", status="rejected")])
        self.assertEqual(find_tensions(m), [])

    def test_same_authority_follows_from_reported_once(self):
        rows = [pos("a", "x", "c1", "yesh"), pos("b", "x", "c2", "ein")]
        self.assertEqual(len(find_tensions(make_map(rows, [link("follows_from", "a", "b")]))), 1)

    def test_premise_in_standoff(self):
        rows = [pos("a", "y", "c1", "ein"), pos("b", "x", "c2", "ein"), pos("w", "x", "c2", "not_this_principle")]
        m = make_map(rows, [link("follows_from", "a", "b"), link("defeats_inference", "w", "b"),
                            link("defeats_inference", "b", "w")])
        self.assertTrue(any("block each other" in t["reason"] for t in find_tensions(m)))

    def test_standoff_needs_two_live_rows(self):
        rows = [pos("a", "y", "c1", "ein"), pos("b", "x", "c2", "ein"),
                pos("w", "x", "c2", "not_this_principle", status="rejected")]
        m = make_map(rows, [link("follows_from", "a", "b"), link("defeats_inference", "w", "b"),
                            link("defeats_inference", "b", "w")])
        self.assertFalse(any("block each other" in t["reason"] for t in find_tensions(m)))

    def test_echo_prefers_direct_match_and_same_authority(self):
        rows = [pos("a", "x", "c1", "yesh"), pos("b", "x", "c2", "ein"), pos("c", "x", "c3", "ein"),
                pos("d", "x", "c4", "yesh", status="rejected")]
        m = make_map(rows, [link("contradicts", "d", "b", resolution={"outcome": "answered"}),
                            link("contradicts", "a", "b", resolution={"outcome": "open"})])
        cand = [t for t in new_candidates(m, find_tensions(m)) if set(t["ids"]) == {"a", "c"}][0]
        self.assertEqual(cand["echoes"], "l_a_contradicts_b")

    def test_live_link_between_dropped_rows(self):
        rows = [pos("a", "x", "c1", "yesh", status="rejected"), pos("b", "y", "c1", "ein", status="rejected")]
        t = find_tensions(make_map(rows, [link("opposes", "a", "b")]))
        self.assertTrue(any("two dropped rows" in x["reason"] for x in t))

    def test_opposes_across_readers(self):
        rows = [pos("a", "x", "c1", "yesh", according_to="r1"), pos("b", "y", "c1", "ein", according_to="r2")]
        self.assertIn("different readers", find_tensions(make_map(rows, [link("opposes", "a", "b")]))[0]["reason"])

    def test_refs_include_link_and_cited_rows(self):
        rows = [pos("a", "y", "c1", "ein"), pos("b", "x", "c2", "ein"), pos("w", "x", "c2", "not_this_principle")]
        m = make_map(rows, [link("follows_from", "a", "b"), link("defeats_inference", "w", "b"),
                            link("defeats_inference", "b", "w")])
        t = [t for t in find_tensions(m) if "block each other" in t["reason"]][0]
        self.assertTrue({"Ref w", "Ref link"} <= set(t["refs"]))

    def test_known_false_positive(self):
        entry = {("p1", frozenset({"a", "b"})): {"reason": "checked", "field": "f"}}
        with mock.patch.dict(ft.KNOWN_FALSE_POSITIVES, entry):
            m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "x", "c2", "ein")])
            self.assertEqual(find_tensions(m)[0]["kind"], "false_positive")


def when(text="t", **clause):
    return {"conditions": {"when": clause, "text": text}, "conditions_evidence": "stam_attributes"}


class Features(unittest.TestCase):
    FEATURES = {"c1": {"level": "torah"}, "c2": {"level": "rabbinic"}, "c3": {}, "c4": {}}

    def kind(self, a, b):
        return kinds(make_map([a, b], features=self.FEATURES))[frozenset({a["id"], b["id"]})]

    def test_case_outside_when_explains(self):
        a = pos("a", "x", "c1", "ein", **when(level=["torah"]))
        t = find_tensions(make_map([a, pos("b", "x", "c2", "yesh")], features=self.FEATURES))[0]
        self.assertEqual((t["kind"], "`level`" in t["reason"]), ("explained", True))

    def test_case_inside_when_stays(self):
        self.assertEqual(self.kind(pos("a", "x", "c1", "ein", **when(level=["torah", "rabbinic"])),
                                   pos("b", "x", "c2", "yesh")), "unanswered")

    def test_missing_feature_stays(self):
        self.assertEqual(self.kind(pos("a", "x", "c1", "ein", **when(level=["torah"])), pos("b", "x", "c3", "yesh")),
                         "unanswered")

    def test_disjoint_whens_explain(self):
        self.assertEqual(self.kind(pos("a", "x", "c3", "ein", **when(level=["torah"])),
                                   pos("b", "x", "c4", "yesh", **when(level=["rabbinic"]))), "explained")

    def test_two_whens_on_different_features_are_not_compared_as_text(self):
        self.assertEqual(self.kind(pos("a", "x", "c3", "ein", **when("one", level=["torah"])),
                                   pos("b", "x", "c4", "yesh", **when("two", trigger=["own"]))), "unanswered")

    def test_split_variant_must_fit_the_cases(self):
        split = {"yesh": {"level": ["rabbinic"]}, "ein": {"level": ["torah"]}, "text": "t"}
        rows = [pos("a", "x", "c1", "yesh"), pos("b", "x", "c2", "ein"),
                pos("v", "x", "c1", "split", conditions=split, conditions_evidence="stam_attributes")]
        reversed_split = {**split, "yesh": split["ein"], "ein": split["yesh"]}
        m = make_map(rows, [link("alternative_reading", "v", "a")], features=self.FEATURES)
        self.assertEqual(kinds(m)[frozenset({"a", "b"})], "unanswered")
        rows[2]["conditions"] = reversed_split
        self.assertEqual(kinds(m)[frozenset({"a", "b"})], "explained")

    def test_split_needs_the_features_set(self):
        split = {"yesh": {"level": ["rabbinic"]}, "ein": {"level": ["torah"]}, "text": "t"}
        rows = [pos("a", "x", "c3", "yesh"), pos("b", "x", "c4", "ein"),
                pos("v", "x", "c3", "split", conditions=split, conditions_evidence="stam_attributes")]
        m = make_map(rows, [link("alternative_reading", "v", "a")], features=self.FEATURES)
        self.assertEqual(kinds(m)[frozenset({"a", "b"})], "unanswered")


class Report(unittest.TestCase):
    def test_empty_map(self):
        m = make_map([])
        found = find_tensions(m)
        p = {"id": "p1", "he": "", "recall": recall(m, found), "candidates": new_candidates(m, found)}
        text = "\n".join(md_principle(p, {}, [], {}))
        self.assertIn("no `contradicts` links", text)
        self.assertIn("None.", text)


if __name__ == "__main__":
    unittest.main()
