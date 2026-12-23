"""Tests for find_tensions.py on small hand-made maps.

Run from tools/: python3 -m unittest test_find_tensions
"""
import unittest
from unittest import mock

from check_map import check_external, raised_by_errors
import find_tensions as ft
from find_tensions import (by_raiser, external_checks, find_tensions, inherited_commitments, md_principle,
                            new_candidates, recall, shared_authorities, summary)
from mapdata import load_principle, principle_dirs


def pos(id, authority, case, stance, according_to="stam", status="maskana", **extra):
    return {"id": id, "authority": authority, "case": case, "stance": stance, "according_to": according_to,
            "status": status, "refs": [f"Ref {id}"], **extra}


def link(type, frm, to, **extra):
    return {"id": f"l_{frm}_{type}_{to}", "type": type, "from": frm, "to": to, "refs": ["Ref link"], **extra}


ERAS = {"tos": "Rishon", "amora": "Amora", "amora2": "Amora"}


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
                      pos("c", "x", "c2", "not_this_principle")])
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

    def test_plain_text_variant_is_unchecked(self):
        m = make_map([pos("a", "x", "c1", "yesh"), pos("a2", "x", "c1", "split", conditions="rabbinic only"),
                      pos("b", "x", "c2", "ein")], [link("alternative_reading", "a2", "a")])
        self.assertEqual(kinds(m)[frozenset({"a", "b"})], "unchecked")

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
        text = "\n".join(md_principle(p, {}, [], {"tos": "Tosafot"}, []))
        self.assertIn("## Recall on the Gemara's own contradictions", text)
        self.assertIn("## Recall on Tosafot's contradictions", text)
        self.assertIn("`c`*", text)
        line = summary({"principles": [p], "shared_authorities": {}, "inherited_commitments": []})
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

    def test_blank_feature_is_unchecked(self):
        rows = [pos("a", "x", "c1", "ein", **when(level=["torah"])), pos("b", "x", "c3", "yesh")]
        self.assertEqual(self.kind(*rows), "unchecked")
        self.assertEqual(self.kind(*reversed(rows)), "unchecked")

    def test_disjoint_whens_explain(self):
        self.assertEqual(self.kind(pos("a", "x", "c3", "ein", **when(level=["torah"])),
                                   pos("b", "x", "c4", "yesh", **when(level=["rabbinic"]))), "explained")

    def test_two_whens_on_different_features_are_unchecked(self):
        self.assertEqual(self.kind(pos("a", "x", "c3", "ein", **when("one", level=["torah"])),
                                   pos("b", "x", "c4", "yesh", **when("two", trigger=["own"]))), "unchecked")

    def test_a_blank_the_other_rows_own_when_fills_is_not_unchecked(self):
        self.assertEqual(self.kind(pos("a", "x", "c3", "ein", **when("one", level=["torah"])),
                                   pos("b", "x", "c4", "yesh", **when("two", level=["torah", "rabbinic"]))), "unanswered")

    def test_split_variant_must_fit_the_cases(self):
        split = {"yesh": {"level": ["rabbinic"]}, "ein": {"level": ["torah"]}, "text": "t"}
        rows = [pos("a", "x", "c1", "yesh"), pos("b", "x", "c2", "ein"),
                pos("v", "x", "c1", "split", conditions=split, conditions_evidence="stam_attributes")]
        reversed_split = {**split, "yesh": split["ein"], "ein": split["yesh"]}
        m = make_map(rows, [link("alternative_reading", "v", "a")], features=self.FEATURES)
        self.assertEqual(kinds(m)[frozenset({"a", "b"})], "unanswered")
        rows[2]["conditions"] = reversed_split
        self.assertEqual(kinds(m)[frozenset({"a", "b"})], "explained")

    def test_when_row_against_a_split_uses_the_opposite_side(self):
        split = {"conditions": {"yesh": {"level": ["rabbinic"]}, "ein": {"level": ["torah"]}, "text": "t"},
                 "conditions_evidence": "stam_attributes"}
        # ein in rabbinic law, against a split that says yesh in rabbinic law: a real clash, though the split's own
        # case (torah) lies outside the ein row's `when`.
        clash = [pos("s", "x", "c1", "split", **split), pos("a", "x", "c2", "ein", **when(level=["rabbinic"]))]
        self.assertEqual(self.kind(*clash), "unanswered")
        # ein in Torah law, against a split that says ein in Torah law: the split's yesh side is rabbinic only.
        fits = [pos("s", "x", "c1", "split", **split), pos("a", "x", "c3", "ein", **when(level=["torah"]))]
        self.assertEqual(self.kind(*fits), "explained")

    def test_split_variant_does_not_explain_a_safek(self):
        split = {"yesh": {"level": ["rabbinic"]}, "ein": {"level": ["torah"]}, "text": "t"}
        rows = [pos("a", "x", "c1", "safek"), pos("b", "x", "c2", "yesh"),
                pos("v", "x", "c1", "split", conditions=split, conditions_evidence="stam_attributes")]
        m = make_map(rows, [link("alternative_reading", "v", "a")], features=self.FEATURES)
        self.assertEqual(kinds(m)[frozenset({"a", "b"})], "unanswered")

    def test_split_needs_the_features_set(self):
        split = {"yesh": {"level": ["rabbinic"]}, "ein": {"level": ["torah"]}, "text": "t"}
        rows = [pos("a", "x", "c3", "yesh"), pos("b", "x", "c4", "ein"),
                pos("v", "x", "c3", "split", conditions=split, conditions_evidence="stam_attributes")]
        m = make_map(rows, [link("alternative_reading", "v", "a")], features=self.FEATURES)
        self.assertEqual(kinds(m)[frozenset({"a", "b"})], "unanswered")


class Polarity(unittest.TestCase):
    FEATURES = {"c1": {"level": "torah"}, "c2": {"level": "rabbinic"}, "c3": {}}
    SPLIT = {"conditions": {"yesh": {"level": ["rabbinic"]}, "ein": {"level": ["torah"]}, "text": "t"},
             "conditions_evidence": "stam_attributes"}

    def found(self, rows):
        return {frozenset(t["ids"]): t for t in find_tensions(make_map(rows, features=self.FEATURES))}

    def test_safek_against_definite(self):
        t = self.found([pos("a", "x", "c1", "safek"), pos("b", "x", "c2", "yesh")])[frozenset({"a", "b"})]
        self.assertEqual(t["kind"], "unanswered")
        self.assertIn("`a` is unsure (safek)", t["reason"])

    def test_teiku_safek_and_two_safeks_do_not_clash(self):
        self.assertEqual(self.found([pos("a", "x", "c1", "safek", status="teiku"), pos("b", "x", "c2", "ein")]), {})
        self.assertEqual(self.found([pos("a", "x", "c1", "safek"), pos("b", "x", "c2", "safek")]), {})

    def doubt_kind(self, doubt):
        rows = [pos("a", "rambam", "c1", "safek", according_to="self"), doubt,
                pos("b", "rambam", "c2", "ein", according_to="self")]
        return self.found(rows)[frozenset({"a", "b"})]

    def test_code_safek_in_a_teiku_sugya_is_explained(self):
        t = self.doubt_kind(pos("z", "y", "c1", "safek", status="teiku", evidence="stam_attributes"))
        self.assertEqual(t["kind"], "explained")
        self.assertIn("doubt the sugya leaves", t["reason"])
        amora = pos("z", "amora", "c1", "safek", according_to="self", status="teiku", evidence="explicit")
        self.assertEqual(self.doubt_kind(amora)["kind"], "explained")

    def test_sugya_doubt_needs_a_talmudic_teiku_from_a_source(self):
        not_teiku = pos("z", "y", "c1", "safek", evidence="stam_attributes")
        inferred = pos("z", "y", "c1", "safek", status="teiku", evidence="llm_inferred")
        commentator = pos("z", "tos", "c1", "safek", according_to="self", status="teiku", evidence="explicit")
        code = pos("z", "shulchan_arukh", "c1", "safek", according_to="self", status="teiku", evidence="explicit")
        for doubt in (not_teiku, inferred, commentator, code):
            self.assertEqual(self.doubt_kind(doubt)["kind"], "unanswered", doubt)

    def test_split_on_the_matching_side_does_not_clash(self):
        self.assertEqual(self.found([pos("s", "x", "c3", "split", **self.SPLIT), pos("b", "x", "c2", "yesh")]), {})

    def test_split_on_the_other_side_clashes(self):
        t = self.found([pos("s", "x", "c3", "split", **self.SPLIT), pos("b", "x", "c1", "yesh")])[frozenset({"s", "b"})]
        self.assertEqual(t["kind"], "unanswered")
        self.assertIn("`c1` falls on the ein side of the split `s`", t["reason"])

    def test_structured_split_against_a_blank_is_unchecked(self):
        t = self.found([pos("s", "x", "c1", "split", **self.SPLIT), pos("b", "x", "c3", "yesh")])[frozenset({"s", "b"})]
        self.assertEqual(t["kind"], "unchecked")
        self.assertIn("which `c3` does not record", t["reason"])

    def test_a_split_names_every_blank(self):
        split = {"conditions": {"yesh": {"wording": ["alai"], "owner": ["own"]}, "ein": {"wording": ["harei_zo"]},
                                "text": "t"}, "conditions_evidence": "amora_attributes"}
        t = find_tensions(make_map([pos("s", "x", "c1", "split", **split), pos("b", "x", "c2", "yesh")],
                                   features={"c1": {}, "c2": {}}))[0]
        self.assertEqual(t["kind"], "unchecked")
        self.assertIn("depends on `wording` and `owner`, which `c2` does not record", t["reason"])

    def test_multi_feature_split_requires_all_side_features(self):
        features = {"c1": {"owner": "others"}, "c2": {"wording": "alai", "owner": "own"},
                    "c3": {"wording": "harei_zo", "owner": "own"}, "c4": {"wording": "harei_zo", "owner": "others"}}
        split = {"conditions": {"yesh": {"wording": ["alai"]},
                                "ein": {"wording": ["harei_zo"], "owner": ["others"]}, "text": "t"},
                 "conditions_evidence": "amora_attributes"}
        def check(rows):
            return {frozenset(t["ids"]): t for t in find_tensions(make_map(rows, features=features))}
        self.assertEqual(check([pos("s", "x", "c1", "split", **split), pos("b", "x", "c2", "yesh")]), {})
        self.assertEqual(check([pos("s", "x", "c1", "split", **split), pos("b", "x", "c4", "ein")]), {})
        own_ein = check([pos("s", "x", "c1", "split", **split), pos("b", "x", "c3", "ein")])[frozenset({"s", "b"})]
        self.assertEqual(own_ein["kind"], "unanswered")
        self.assertIn("cannot be placed", own_ein["reason"])
        other_yesh = check([pos("s", "x", "c1", "split", **split), pos("b", "x", "c4", "yesh")])[frozenset({"s", "b"})]
        self.assertIn("falls on the ein side", other_yesh["reason"])

    def test_plain_text_split_is_unchecked(self):
        rows = [pos("s", "x", "c1", "split", conditions="yes in Syria, no in the Land"), pos("b", "x", "c2", "ein")]
        t = self.found(rows)[frozenset({"s", "b"})]
        self.assertEqual(t["kind"], "unchecked")
        self.assertIn("by the split `s`", t["reason"])

    def test_split_against_split_or_safek_is_not_compared(self):
        rows = [pos("s", "x", "c1", "split", conditions="one"), pos("t", "x", "c2", "split", conditions="two"),
                pos("u", "x", "c3", "safek")]
        self.assertEqual(self.found(rows), {})


    def test_split_against_a_conditioned_row_is_not_explained_by_text(self):
        plain_split = [pos("s", "x", "c1", "split", conditions="yes in Syria, no in the Land"),
                       pos("b", "x", "c2", "ein", conditions="only in the Land", conditions_evidence="stam_attributes")]
        self.assertEqual(self.found(plain_split)[frozenset({"s", "b"})]["kind"], "unchecked")
        wrong_side = [pos("s", "x", "c3", "split", **self.SPLIT),
                      pos("b", "x", "c1", "yesh", conditions="only here", conditions_evidence="stam_attributes")]
        t = self.found(wrong_side)[frozenset({"s", "b"})]
        self.assertEqual(t["kind"], "unanswered")
        self.assertIn("falls on the ein side", t["reason"])

    def test_agrees_compares_the_sides_of_two_splits(self):
        rows = [pos("p", "y", "c1", "split", **self.SPLIT),
                pos("same", "x", "c1", "split", **self.SPLIT),
                pos("rev", "x", "c1", "split", conditions={"yesh": {"level": ["torah"]}, "ein": {"level": ["rabbinic"]},
                                                           "text": "t"}, conditions_evidence="stam_attributes"),
                pos("txt", "x", "c1", "split", conditions="plain"), pos("ptxt", "y", "c1", "split", conditions="plain")]
        ctx = ft.context(make_map(rows, features=self.FEATURES))
        get = {r["id"]: r for r in rows}
        self.assertTrue(ft.agrees(ctx, get["same"], get["p"]))
        self.assertFalse(ft.agrees(ctx, get["rev"], get["p"]))
        self.assertFalse(ft.agrees(ctx, get["txt"], get["ptxt"]))


class CrossReader(unittest.TestCase):
    def test_two_amoraim_readings_are_compared(self):
        m = make_map([pos("a", "x", "c1", "ein", according_to="amora"), pos("b", "x", "c2", "yesh", according_to="amora2")])
        self.assertEqual([(t["rule"], t["kind"]) for t in find_tensions(m)], [("cross_reader", "unanswered")])

    def test_amora_against_commentator_is_not(self):
        m = make_map([pos("a", "x", "c1", "ein", according_to="amora"), pos("b", "x", "c2", "yesh", according_to="tos")])
        self.assertEqual(find_tensions(m), [])

    def test_branches_still_clash(self):
        m = make_map([pos("a", "x", "c1", "ein", according_to="amora", branch="B1"),
                      pos("b", "x", "c2", "yesh", according_to="amora2", branch="B2")])
        self.assertEqual(find_tensions(m), [])


class OneSided(unittest.TestCase):
    def test_both_scoped_says_so_once(self):
        rows = [pos("a", "x", "c3", "ein", **when("one", level=["torah"])),
                pos("b", "x", "c4", "yesh", **when("two", level=["torah", "rabbinic"]))]
        reason = find_tensions(make_map(rows))[0]["reason"]
        self.assertIn("both rows are scoped ('one' / 'two')", reason)
        self.assertNotIn("unqualified", reason)


class SameCase(unittest.TestCase):
    def test_agreeing_own_rulings_are_not_flagged(self):
        rows = [pos("a", "x", "c1", "ein", according_to="self"), pos("b", "x", "c1", "ein", according_to="self")]
        self.assertEqual(find_tensions(make_map(rows)), [])

    def test_safek_against_yesh_in_one_case(self):
        rows = [pos("a", "x", "c1", "safek", according_to="self"), pos("b", "x", "c1", "yesh", according_to="self")]
        t = find_tensions(make_map(rows))
        self.assertEqual([(x["rule"], x["kind"]) for x in t], [("same_case", "unanswered")])
        self.assertNotIn("separates the cases", t[0]["reason"])

    def test_not_this_principle_and_branches_are_not(self):
        ntp = [pos("a", "x", "c1", "not_this_principle", according_to="self"), pos("b", "x", "c1", "yesh", according_to="self")]
        self.assertEqual(find_tensions(make_map(ntp)), [])
        branches = [pos("a", "x", "c1", "safek", according_to="self", branch="B1"),
                    pos("b", "x", "c1", "yesh", according_to="self", branch="B2")]
        self.assertEqual(find_tensions(make_map(branches)), [])

    def test_linked_or_reported_rows_are_not(self):
        rows = [pos("a", "x", "c1", "safek", according_to="self"), pos("b", "x", "c1", "ein", according_to="self")]
        self.assertEqual(find_tensions(make_map(rows, [link("alternative_reading", "b", "a")])), [])
        rows = [pos("a", "x", "c1", "safek", according_to="self"), pos("b", "x", "c1", "ein")]
        self.assertEqual(find_tensions(make_map(rows)), [])

    def test_inherited_row_in_its_own_case_is_not(self):
        rows = [pos("a", "x", "c1", "yesh", according_to="self"), pos("p", "y", "c1", "yesh", according_to="self")]
        self.assertEqual(find_tensions(make_map(rows, [link("follows_from", "a", "p")])), [])


    def test_a_row_does_not_stand_in_for_its_own_pair(self):
        rows = [pos("a", "x", "c1", "safek", according_to="self", branch="B1"),
                pos("b", "x", "c1", "yesh", according_to="self")]
        self.assertEqual([(t["rule"], t["kind"]) for t in find_tensions(make_map(rows))], [("same_case", "unanswered")])


    def test_a_reader_may_replace_a_premise_with_its_own_row(self):
        rows = [pos("a", "x", "c1", "yesh", according_to="amora"), pos("b", "x", "c2", "ein"),
                pos("c", "x", "c1", "ein")]
        t = kinds(make_map(rows, [link("follows_from", "b", "c")]))
        self.assertEqual(t[frozenset({"a", "b"})], "explained")


class RulesLike(unittest.TestCase):
    def rows(self):
        return [pos("t", "y", "c1", "yesh"), pos("p", "z", "c2", "yesh"),
                pos("r", "rambam", "c1", "yesh", according_to="self"), pos("o", "rambam", "c3", "ein", according_to="self")]

    def test_code_inherits_the_premise_of_the_row_it_follows(self):
        m = make_map(self.rows(), [link("follows_from", "t", "p"), link("rules_like", "r", "t")])
        t = [t for t in find_tensions(m) if t["rule"] == "inherited"]
        self.assertEqual([set(x["ids"]) for x in t], [{"r<=p", "o"}])
        self.assertIn("Ref link", t[0]["refs"])

    def test_same_sage_premise_is_inherited_by_its_own_link(self):
        rows = self.rows() + [pos("t2", "y", "c2", "yesh"), pos("f", "w", "c4", "ein")]
        links = [link("follows_from", "t", "t2"), link("follows_from", "f", "t2", refs=["Ref other"]),
                 link("rules_like", "r", "t")]
        t = [t for t in find_tensions(make_map(rows, links)) if "r<=t2" in t["ids"]]
        self.assertEqual([set(x["ids"]) for x in t], [{"r<=t2", "o"}])
        self.assertNotIn("Ref other", t[0]["refs"])

    def test_own_ruling_in_the_premise_case(self):
        links = [link("follows_from", "t", "p"), link("rules_like", "r", "t")]
        agrees = self.rows() + [pos("own", "rambam", "c2", "yesh", according_to="self")]
        self.assertFalse(any(t["rule"] == "inherited" for t in find_tensions(make_map(agrees, links))))
        clashes = self.rows() + [pos("own", "rambam", "c2", "ein", according_to="self")]
        found = [set(t["ids"]) for t in find_tensions(make_map(clashes, links)) if t["rule"] == "inherited"]
        self.assertIn({"r<=p", "own"}, found)

    def test_non_clashing_own_row_is_not_agreement(self):
        links = [link("follows_from", "t", "p"), link("rules_like", "r", "t")]
        for stance, extra in (("not_this_principle", {}), ("split", {"conditions": "plain text"})):
            rows = self.rows() + [pos("own", "rambam", "c2", stance, according_to="self", **extra)]
            found = [set(t["ids"]) for t in find_tensions(make_map(rows, links)) if t["rule"] == "inherited"]
            self.assertIn({"r<=p", "o"}, found, stance)

    def test_split_on_the_premise_side_is_agreement(self):
        links = [link("follows_from", "t", "p"), link("rules_like", "r", "t")]
        split = {"yesh": {"level": ["rabbinic"]}, "ein": {"level": ["torah"]}, "text": "t"}
        rows = self.rows() + [pos("own", "rambam", "c2", "split", according_to="self", conditions=split)]
        found = lambda level: [t for t in find_tensions(make_map(rows, links, features={"c2": {"level": level}}))
                               if t["rule"] == "inherited"]
        self.assertEqual(found("rabbinic"), [])
        self.assertTrue(found("torah"))

    def test_premise_chain_keeps_to_one_branch(self):
        rows = [pos("t", "y", "c1", "yesh", branch="B1"), pos("t2", "y", "c2", "yesh", branch="B2"),
                pos("r", "rambam", "c1", "yesh", according_to="self"), pos("o", "rambam", "c3", "ein", according_to="self")]
        links = [link("follows_from", "t", "t2"), link("rules_like", "r", "t")]
        self.assertFalse(any(t["rule"] == "inherited" for t in find_tensions(make_map(rows, links))))

    def test_premise_chain_keeps_to_one_reader(self):
        rows = [pos("t", "y", "c1", "yesh", according_to="r1"), pos("t2", "y", "c2", "yesh", according_to="r2"),
                pos("r", "rambam", "c1", "yesh", according_to="self"), pos("o", "rambam", "c3", "ein", according_to="self")]
        links = [link("follows_from", "t", "t2"), link("rules_like", "r", "t")]
        self.assertFalse(any(t["rule"] == "inherited" for t in find_tensions(make_map(rows, links))))

    def test_code_hop_reported_once(self):
        rows = self.rows() + [pos("t3", "y", "c1", "yesh", according_to="self")]
        links = [link("follows_from", "t", "p"), link("follows_from", "t3", "p"), link("rules_like", "r", "t"),
                 link("rules_like", "r", "t3")]
        found = [t for t in find_tensions(make_map(rows, links)) if t["rule"] == "inherited"]
        self.assertEqual([set(t["ids"]) for t in found], [{"r<=p", "o"}])

    def test_stance_note_takes_the_outcome_only(self):
        m = make_map(self.rows(), [link("follows_from", "t", "p"), link("rules_like", "r", "t", stance_note="n")])
        self.assertFalse(any(t["rule"] == "inherited" for t in find_tensions(m)))


    def test_own_ruling_on_another_branch(self):
        rows = [pos("t", "y", "c1", "yesh"), pos("p", "z", "c2", "yesh"),
                pos("r", "rambam", "c1", "yesh", according_to="self", branch="B1"),
                pos("o", "rambam", "c3", "ein", according_to="self", branch="B1")]
        links = [link("follows_from", "t", "p"), link("rules_like", "r", "t")]
        inherited = lambda extra: [set(t["ids"]) for t in find_tensions(make_map(rows + extra, links))
                                   if t["rule"] == "inherited"]
        agrees_elsewhere = [pos("own", "rambam", "c2", "yesh", according_to="self", branch="B2")]
        self.assertIn({"r<=p", "o"}, inherited(agrees_elsewhere))
        clashes_elsewhere = [pos("own", "rambam", "c2", "ein", according_to="self", branch="B2")]
        self.assertNotIn({"r<=p", "own"}, inherited(clashes_elsewhere))

    def test_own_branch_row_does_not_shadow_itself(self):
        rows = self.rows() + [pos("own", "rambam", "c2", "ein", according_to="self", branch="B1")]
        m = make_map(rows, [link("follows_from", "t", "p"), link("rules_like", "r", "t")])
        t = next(t for t in find_tensions(m) if set(t["ids"]) == {"r<=p", "own"})
        self.assertEqual(t["kind"], "unanswered")

    def chain(self, rows):
        links = [link("follows_from", a["id"], b["id"]) for a, b in zip(rows, rows[1:])]
        return ft.premises(ft.context(make_map(rows, links)), rows[0]["id"])

    def test_premise_chain_keeps_to_one_reader_over_many_hops(self):
        rows = [pos("t1", "y", "c1", "yesh"), pos("t2", "y", "c2", "yesh", according_to="amora"),
                pos("t3", "y", "c3", "yesh"), pos("t4", "y", "c4", "yesh", according_to="amora2")]
        self.assertEqual(self.chain(rows), ["t1", "t2", "t3"])

    def test_premise_chain_keeps_to_one_branch_over_many_hops(self):
        rows = [pos("t1", "y", "c1", "yesh"), pos("t2", "y", "c2", "yesh", branch="B1"),
                pos("t3", "y", "c3", "yesh"), pos("t4", "y", "c4", "yesh", branch="B2")]
        self.assertEqual(self.chain(rows), ["t1", "t2", "t3"])

    def test_inherited_teiku_premise_stays_teiku(self):
        rows = [pos("a", "x", "c1", "yesh", according_to="self"), pos("o", "x", "c3", "ein", according_to="self"),
                pos("b", "y", "c2", "safek", according_to="self", status="teiku")]
        found = [set(t["ids"]) for t in find_tensions(make_map(rows, [link("follows_from", "a", "b")]))]
        self.assertNotIn({"a<=b", "o"}, found)


class ExternalStance(unittest.TestCase):
    def maps(self, **stance):
        x = {"id": "e1", "principle": "p2", "authority": "x", "claim": "...", "refs": [], **stance}
        m1 = make_map([pos("a", "x", "c1", "yesh")], pid="p1", external=[x])
        m2 = make_map([pos("q", "x", "k1", "ein"), pos("r", "x", "k2", "yesh"),
                       pos("s", "x", "k3", "ein", status="rejected")], pid="p2")
        return [m1, m2]

    def test_clashing_rows(self):
        self.assertEqual(external_checks(self.maps(stance="yesh"))[0]["conflicts"], ["q"])

    def test_no_stance_no_comparison(self):
        self.assertEqual(external_checks(self.maps())[0]["conflicts"], [])

    def test_teiku_row_does_not_clash(self):
        maps = self.maps(stance="yesh")
        maps[1]["positions"].append(pos("t", "x", "k4", "safek", status="teiku"))
        maps[1]["positions"].append(pos("u", "x", "k5", "safek"))
        self.assertEqual(external_checks(maps)[0]["conflicts"], ["q", "u"])

    def test_split_stance_is_not_compared(self):
        x = external_checks(self.maps(stance="split"))[0]
        self.assertEqual(x["conflicts"], [])
        self.assertEqual(ft.external_verdict(x), "split stance; not compared")

    def test_split_row_is_listed_as_not_placed(self):
        maps = self.maps(stance="yesh")
        maps[1]["positions"].append(pos("s", "x", "k4", "split", conditions="plain"))
        x = external_checks(maps)[0]
        self.assertEqual([x["conflicts"], x["unplaced"]], [["q"], ["s"]])
        self.assertIn("split rows not placed: `s`", ft.external_verdict(x))

    def test_safek_claim_leaves_split_rows_unlisted(self):
        maps = self.maps(stance="safek")
        maps[1]["positions"].append(pos("s", "x", "k4", "split", conditions="plain"))
        self.assertEqual(external_checks(maps)[0]["unplaced"], [])

    def test_checker_rejects_a_non_string_stance(self):
        x = {"id": "e1", "authority": "x", "refs": ["Berakhot 2a:1"], "quote_he": "", "stance": ["yesh"]}
        with mock.patch("check_map.check_source", return_value=[]):
            self.assertEqual(len(check_external(x, {"x": "Amora"})), 1)

    def test_checker_rejects_a_bad_stance(self):
        x = {"id": "e1", "authority": "x", "refs": ["Berakhot 2a:1"], "quote_he": "", "stance": "maybe"}
        with mock.patch("check_map.check_source", return_value=[]):
            self.assertEqual(check_external(x, {"x": "Amora"}), ["external e1: bad stance maybe"])


class InheritedCrossPrinciple(unittest.TestCase):
    def pair(self, *, l1_type="rules_like", l1_extra=None, l2_extra=None, p_extra=None, q_extra=None,
             p_auth="sage", q_auth="rambam", x_auth="sage", target_id="p2", target_rows=None,
             extra_links=(), extra_positions=()):
        x = {"id": "x1", "principle": target_id, "authority": x_auth, "claim": "...", "stance": "yesh",
             "refs": ["Ref x1"]}
        m1 = make_map(
            [pos("p", p_auth, "c1", "ein", **(p_extra or {})),
             pos("q", q_auth, "c1", "ein", according_to="self", **(q_extra or {})), *extra_positions],
            [link("depends_on", "p", "x1", refs=["Ref dep"], **(l2_extra or {})),
             link(l1_type, "q", "p", refs=["Ref follow"], **(l1_extra or {})), *extra_links],
            pid="p1", external=[x])
        if target_rows is None:
            target_rows = [pos("t1", q_auth, "k1", "ein", according_to="self"),
                           pos("t2", q_auth, "k2", "ein", status="rejected", according_to="self")]
        m2 = make_map(target_rows, pid="p2")
        return [m1, m2]

    def test_direct_rules_like_clash(self):
        found = inherited_commitments(self.pair())
        self.assertEqual(len(found), 1)
        c = found[0]
        self.assertEqual([c["principle"], c["authority"], c["row"], c["link_type"], c["follows"],
                          c["external"], c["target"], c["stance"], c["conflicts"], c["kind"]],
                         ["p1", "rambam", "q", "rules_like", "p", "x1", "p2", "yesh", ["t1"], "unanswered"])
        self.assertTrue({"Ref q", "Ref follow", "Ref p", "Ref dep", "Ref x1", "Ref t1"} <= set(c["refs"]))

    def test_stance_note_rules_like_produces_no_candidate(self):
        self.assertEqual(inherited_commitments(self.pair(l1_extra={"stance_note": "takes outcome only"})), [])

    def test_follows_from_derivation_and_agreement(self):
        self.assertEqual(len(inherited_commitments(self.pair(l1_type="follows_from"))), 1)
        self.assertEqual(len(inherited_commitments(self.pair(l1_type="follows_from", l1_extra={"basis": "derivation"}))), 1)
        self.assertEqual(inherited_commitments(self.pair(l1_type="follows_from", l1_extra={"basis": "agreement"})), [])

    def test_one_hop_only(self):
        maps = self.pair(
            l1_type="follows_from",
            extra_positions=[pos("r", "other", "c2", "ein")],
            extra_links=[link("follows_from", "r", "q")],
            target_rows=[pos("t1", "other", "k1", "ein")])
        self.assertEqual(inherited_commitments(maps), [])

    def test_dead_intermediate_follower_or_links_produce_no_candidate(self):
        for status in ("rejected", "hava_amina"):
            self.assertEqual(inherited_commitments(self.pair(p_extra={"status": status})), [], ("p", status))
            self.assertEqual(inherited_commitments(self.pair(q_extra={"status": status})), [], ("q", status))
            self.assertEqual(inherited_commitments(self.pair(l1_extra={"status": status})), [], ("l1", status))
            self.assertEqual(inherited_commitments(self.pair(l2_extra={"status": status})), [], ("l2", status))

    def test_conflicting_branches_across_chain(self):
        for kw in ({"q_extra": {"branch": "B1"}, "l1_extra": {"branch": "B2"}},
                   {"l1_extra": {"branch": "B1"}, "p_extra": {"branch": "B2"}},
                   {"l1_extra": {"branch": "B1"}, "l2_extra": {"branch": "B2"}},
                   {"q_extra": {"branch": "B1"}, "l2_extra": {"branch": "B2"}},
                   {"p_extra": {"branch": "B1"}, "l2_extra": {"branch": "B2"}}):
            self.assertEqual(inherited_commitments(self.pair(**kw)), [], kw)
        same = self.pair(q_extra={"branch": "B1"}, l1_extra={"branch": "B1"},
                         p_extra={"branch": "B1"}, l2_extra={"branch": "B1"})
        self.assertEqual(len(inherited_commitments(same)), 1)

    def test_same_authority_derivation_and_zero_hop_p_authority_check(self):
        maps = self.pair(l1_type="follows_from", p_auth="rambam", q_auth="rambam", x_auth="sage",
                         p_extra={"according_to": "self"})
        found = inherited_commitments(maps)
        self.assertEqual([(c["row"], c["follows"], c["authority"], c["conflicts"]) for c in found],
                         [("p", None, "rambam", ["t1"]), ("q", "p", "rambam", ["t1"])])

    def test_zero_hop_p_authority_check_without_follower_and_no_x_duplicate(self):
        x = {"id": "x1", "principle": "p2", "authority": "sage", "claim": "...", "stance": "yesh", "refs": ["Ref x1"]}
        m1 = make_map([pos("p", "rambam", "c1", "ein", according_to="self")],
                      [link("depends_on", "p", "x1", refs=["Ref dep"])], pid="p1", external=[x])
        m2 = make_map([pos("t1", "rambam", "k1", "ein", according_to="self"),
                       pos("t2", "sage", "k2", "ein")], pid="p2")
        found = inherited_commitments([m1, m2])
        self.assertEqual(len(found), 1)
        c = found[0]
        self.assertEqual([c["row"], c["follows"], c["link"], c["authority"], c["conflicts"], c["kind"]],
                         ["p", None, None, "rambam", ["t1"], "unanswered"])
        p_rep = {"id": "p1", "he": "", "recall": [], "candidates": []}
        md = "\n".join(md_principle(p_rep, {}, [], {"rambam": "Rambam"}, found))
        self.assertIn("**Rambam** (unanswered): `p` (`depends_on` `x1`, `p2` = yesh) appears to clash in `p2` with `t1`.", md)
        # When p shares x's authority, external_checks covers it directly, so inherited_commitments emits nothing.
        self.assertEqual(inherited_commitments(self.pair(p_auth="sage", q_auth="sage", x_auth="sage")), [])

    def test_answered_vs_unanswered_kind(self):
        ans = {"outcome": "answered", "refs": ["Ref LM"], "evidence": "commentator",
               "according_to": "lm", "note": "known answer"}
        hit = inherited_commitments(self.pair(l1_extra={"premise_resolution": ans}))[0]
        self.assertEqual(hit["kind"], "answered")
        self.assertEqual(hit["resolution"], ans)
        self.assertIn("Ref LM", hit["refs"])
        open_res = ans | {"outcome": "open"}
        self.assertEqual(inherited_commitments(self.pair(l1_extra={"premise_resolution": open_res}))[0]["kind"],
                         "unanswered")

    def test_unloaded_target_principle_produces_no_candidate_and_no_error(self):
        self.assertEqual(inherited_commitments(self.pair(target_id="unmapped_principle")), [])

    def test_teiku_safek_target_row_does_not_clash(self):
        maps = self.pair(target_rows=[pos("t1", "rambam", "k1", "safek", status="teiku", according_to="self")])
        self.assertEqual(inherited_commitments(maps), [])

    def test_markdown_includes_inherited_commitments(self):
        ans = {"outcome": "answered", "refs": ["Ref LM"], "evidence": "commentator",
               "according_to": "lm", "note": "known answer"}
        found = inherited_commitments(self.pair(l1_extra={"premise_resolution": ans}))
        p = {"id": "p1", "he": "", "recall": [], "candidates": []}
        text = "\n".join(md_principle(p, {}, [], {"rambam": "Rambam", "lm": "Lechem Mishneh"}, found))
        self.assertIn("### Inherited commitments", text)
        self.assertIn("known answer may exist in the commentaries", text)
        self.assertIn("**Rambam** (answered): `q` (`rules_like` `p`, which `depends_on` `x1`, `p2` = yesh) "
                      "appears to clash in `p2` with `t1`.", text)
        self.assertIn("Premise resolution: **answered**, answer of Lechem Mishneh (Ref LM): known answer", text)
        self.assertIn("Refs: ", text)

    def test_real_data_rambam_brothers_yovel_case(self):
        maps = [load_principle(d) for d in principle_dirs()]
        found = inherited_commitments(maps)
        hit = [c for c in found if c["row"] == "p_rambam_brothers_yovel"]
        self.assertEqual(len(hit), 1)
        c = hit[0]
        self.assertEqual([c["principle"], c["authority"], c["follows"], c["external"], c["target"], c["stance"], c["kind"]],
                         ["bereira", "rambam", "p_yochanan_brothers", "x_yochanan_kinyan_peirot", "kinyan_peirot",
                          "yesh", "answered"])
        self.assertEqual(c["resolution"]["according_to"], "lechem_mishneh")
        self.assertEqual(c["conflicts"],
                         ["p_rambam_produce", "p_rambam_jubilee", "p_rambam_son_sells", "p_rambam_borrowed"])


class Report(unittest.TestCase):
    def test_empty_map(self):
        m = make_map([])
        found = find_tensions(m)
        p = {"id": "p1", "he": "", "recall": recall(m, found), "candidates": new_candidates(m, found)}
        text = "\n".join(md_principle(p, {}, [], {}, []))
        self.assertIn("no `contradicts` links", text)
        self.assertIn("None.", text)


if __name__ == "__main__":
    unittest.main()
