"""Tests for stance_logic.py on small hand-made maps, plus the headline results on the real maps.

Run from repo root: python3 -m unittest discover -s tools -p 'test_stance_logic.py'
"""
import io
import json
import shutil
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

import stance_logic as sl
from mapdata import DATA, load_principle
from test_find_tensions import link, make_map, pos

SCHEMA = {"law_level": ["torah", "rabbinic"], "stipulation": ["explicit", "none"]}
SP = {"schema": SCHEMA, "allowed": {}, "empty": {}}


def logic_map(positions, links=(), features=None, schema=SCHEMA):
    m = make_map(positions, links, features=features)
    m["principle"] |= {"feature_schema": schema, "he": "test"}
    return m


def when(text="cond", **clause):
    return {"conditions": {"when": clause, "text": text}}


def frame(result, key):
    return next(f for f in result["frames"] if f["key"] == key)


def atom(case, stance, split=False, named=(), **region):
    """A bare atom over SCHEMA; a feature not given is the case's unrecorded value."""
    full = {g: frozenset(region[g]) if g in region else None for g in SCHEMA}
    return {"row": f"{case}_{stance}", "case": case, "stance": stance, "split": split, "named": list(named),
            "open": [g for g in SCHEMA if g not in region], "region": full}


def resolved(outcome="answered"):
    return {"resolution": {"outcome": outcome, "note": "answer"}}


class Separation(unittest.TestCase):
    def sep(self, a, b, g="law_level", fill=None):
        return sl.sep_g(a, b, g, SP, fill or {})

    def test_known_values(self):
        self.assertEqual(self.sep(atom("c1", "yesh", law_level={"torah"}), atom("c2", "ein", law_level={"rabbinic"})), sl.YES)
        self.assertEqual(self.sep(atom("c1", "yesh", law_level={"torah"}), atom("c2", "ein", law_level={"torah", "rabbinic"})), sl.NO)

    def test_unknowns(self):
        self.assertEqual(self.sep(atom("c1", "yesh"), atom("c2", "ein", law_level={"torah"})), sl.MAYBE)
        self.assertEqual(self.sep(atom("c1", "yesh"), atom("c2", "ein")), sl.MAYBE)
        self.assertEqual(self.sep(atom("c1", "yesh"), atom("c2", "ein", law_level={"torah", "rabbinic"})), sl.NO)
        self.assertEqual(self.sep(atom("c1", "yesh"), atom("c2", "ein"), fill={("c1", "law_level"): "torah",
                                                                                ("c2", "law_level"): "rabbinic"}), sl.YES)

    def test_one_case(self):
        """Two plain rows of one case meet everywhere; a split's side and an unknown of the same case meet too."""
        self.assertEqual(self.sep(atom("c1", "yesh", law_level={"torah"}), atom("c1", "ein", law_level={"rabbinic"})), sl.NO)
        self.assertEqual(self.sep(atom("c1", "yesh", split=True), atom("c1", "ein")), sl.NO)

    def test_when_generalises_only_along_named_features(self):
        """Ayo's ein even in rabbinic law does not clash with a yesh where one stipulated."""
        m = logic_map([pos("ayo", "y", "eruv", "ein", **when(law_level=["torah", "rabbinic"])),
                       pos("kutim", "y", "kutim", "yesh", **when(stipulation=["explicit"]))],
                      features={"eruv": {"law_level": "rabbinic"}, "kutim": {"law_level": "torah"}})
        f = frame(sl.analyse(m), "y/plain")
        self.assertEqual(f["minimal"][0]["S"], ["stipulation"])
        self.assertEqual(sl.fill_keys(f["minimal"][0]["fill"]), {"eruv.stipulation": "none"})
        self.assertEqual(f["core"], [])


class Frames(unittest.TestCase):
    def keys(self, m, **kw):
        return {f["key"]: sorted({a["row"] for a in f["atoms"]}) for f in sl.analyse(m, **kw)["frames"]}

    def test_reader_shadows_plain_row_in_its_case(self):
        m = logic_map([pos("a", "x", "c1", "yesh"), pos("b", "x", "c2", "ein"),
                       pos("b_r", "x", "c2", "not_this_principle", according_to="r")])
        self.assertEqual(self.keys(m), {"x/plain": ["a", "b"], "x/r": ["a"]})

    def test_shadow_is_scoped_to_the_sub_situation(self):
        """A reader's row with another condition speaks to another sub-situation: the plain row stays."""
        m = logic_map([pos("a", "x", "c1", "yesh", conditions="too small to divide"),
                       pos("a_r", "x", "c1", "not_this_principle", according_to="r", conditions="once divided"),
                       pos("b", "x", "c2", "ein")])
        self.assertEqual(self.keys(m)["x/r"], ["a", "b"])

    def test_two_named_readers_and_branches_never_share_a_frame(self):
        m = logic_map([pos("a", "x", "c1", "yesh", according_to="r1"), pos("b", "x", "c2", "ein", according_to="r2"),
                       pos("c", "x", "c3", "yesh", branch="one"), pos("d", "x", "c4", "ein", branch="two")])
        self.assertEqual(self.keys(m), {"x/plain [one]": ["c"], "x/plain [two]": ["d"], "x/r1 [one]": ["a", "c"],
                                        "x/r1 [two]": ["a", "d"], "x/r2 [one]": ["b", "c"], "x/r2 [two]": ["b", "d"]})

    def test_teiku_and_possible_rows_add_no_atom(self):
        m = logic_map([pos("a", "x", "c1", "yesh"), pos("t", "x", "c2", "safek", status="teiku"),
                       pos("p", "x", "c3", "ein", certainty="possible")])
        self.assertEqual(self.keys(m), {"x/plain": ["a"]})
        self.assertEqual(sl.analyse(m)["left_out"], ["p"])
        self.assertEqual(self.keys(m, possible=True), {"x/plain": ["a", "p"]})

    def test_clashing_alternative_readings_get_one_frame_each(self):
        m = logic_map([pos("a1", "x", "c1", "yesh", according_to="r"), pos("a2", "x", "c1", "ein", according_to="r"),
                       pos("b", "x", "c2", "ein")], [link("alternative_reading", "a1", "a2")])
        self.assertEqual(self.keys(m), {"x/plain": ["b"], "x/r #a1": ["a1", "b"], "x/r #a2": ["a2", "b"]})

    def test_unconditioned_reader_row_covers_a_conditioned_plain_row(self):
        m = logic_map([pos("a", "x", "c1", "yesh", conditions="in a partnership"),
                       pos("a_r", "x", "c1", "not_this_principle", according_to="r"), pos("b", "x", "c2", "ein")])
        self.assertEqual(self.keys(m)["x/r"], ["b"])

    def test_alternatives_split_on_any_differing_stance_and_only_live_links(self):
        rows = [pos("a1", "x", "c1", "yesh", according_to="r"),
                pos("a2", "x", "c1", "not_this_principle", according_to="r"), pos("b", "x", "c2", "ein")]
        m = logic_map(rows, [link("alternative_reading", "a1", "a2")])
        self.assertEqual(self.keys(m), {"x/plain": ["b"], "x/r #a1": ["a1", "b"], "x/r #a2": ["b"]})
        dead = logic_map(rows, [link("alternative_reading", "a1", "a2", status="rejected")])
        self.assertEqual(self.keys(dead), {"x/plain": ["b"], "x/r": ["a1", "b"]})

    def test_one_split_alone_clashes_with_itself(self):
        split = {"conditions": {"yesh": {"law_level": ["rabbinic"]}, "ein": {"law_level": ["torah"]}, "text": "t"}}
        m = logic_map([pos("s", "x", "c1", "split", **split)], features={"c1": {"law_level": "rabbinic"}})
        f = frame(sl.analyse(m), "x/plain")
        self.assertEqual(len(f["pairs"]), 1)
        self.assertEqual([s["S"] for s in f["minimal"]], [["law_level"]])

    def test_branchless_reader_paired_with_a_branch_says_so(self):
        m = logic_map([pos("a", "x", "c1", "yesh", according_to="r"), pos("b", "x", "c2", "ein", branch="one")])
        result = sl.analyse(m)
        ctx = sl.context(m)
        self.assertEqual(sl.frame_title(ctx, frame(result, "x/r [one]")), "x, as r reads it, with the rows of one, "
                                                                           "paired by the checker")
        self.assertEqual(sl.frame_title(ctx, frame(result, "x/plain [one]")), "x, plain reading, within: one")
        frames = sl.to_json(result)["frames"]
        self.assertEqual((frames["x/r [one]"]["paired"], frames["x/plain [one]"]["paired"]), (True, False))

    def test_paired_follows_the_readers_own_live_rows(self):
        own = logic_map([pos("a", "x", "c1", "yesh", according_to="r", branch="one"), pos("b", "x", "c2", "ein", branch="one")])
        self.assertFalse(sl.to_json(sl.analyse(own))["frames"]["x/r [one]"]["paired"])
        dropped = logic_map([pos("r0", "x", "c5", "yesh", according_to="r"),
                             pos("rej", "x", "c1", "yesh", according_to="r", branch="one", status="rejected"),
                             pos("b", "x", "c2", "ein", branch="one")])
        self.assertTrue(sl.to_json(sl.analyse(dropped))["frames"]["x/r [one]"]["paired"])

    def test_unlinked_rivals_in_one_case_have_no_completion(self):
        m = logic_map([pos("a1", "x", "c1", "yesh"), pos("a2", "x", "c1", "ein")])
        f = frame(sl.analyse(m), "x/plain")
        self.assertEqual((f["minimal"], sl.pair_ids(f["core"])), ([], ["a1", "a2"]))

    def test_plain_text_split_is_unplaced_and_plain_condition_is_a_point(self):
        m = logic_map([pos("s", "x", "c1", "split", conditions="in some domain"),
                       pos("a", "x", "c2", "yesh", conditions="only when the shares were equal"),
                       pos("b", "x", "c3", "ein")], features={c: {"law_level": "torah", "stipulation": "none"} for c in ("c2", "c3")})
        result = sl.analyse(m)
        f = frame(result, "x/plain")
        self.assertEqual(f["unplaced"], ["s"])
        self.assertEqual(sl.pair_ids(f["core"]), ["a", "b"])
        page = sl.md(m, result)
        self.assertIn("[plain-text condition, not read: 'only when the shares were equal']", page)
        self.assertIn("- 'only when the shares were equal': `a`.", page)


    def test_unbranched_row_is_checked_in_every_branch_of_its_reading(self):
        m = logic_map([pos("a", "x", "c1", "yesh", branch="one"), pos("b", "x", "c2", "ein", branch="two"),
                       pos("u", "x", "c3", "safek"), pos("d", "x", "c4", "safek", status="rejected")])
        ctx = sl.context(m)
        for rid in ("u", "d"):
            self.assertEqual([f["key"] for f in sl.end_frames(ctx, ctx["pos"][rid])], ["x/plain [one]", "x/plain [two]"])
        self.assertEqual([f["key"] for f in sl.end_frames(ctx, ctx["pos"]["a"])], ["x/plain [one]"])

    def test_dropped_reader_row_does_not_commit_the_reader_to_its_branch(self):
        m = logic_map([pos("r0", "x", "c5", "yesh", according_to="r"),
                       pos("rej", "x", "c1", "yesh", according_to="r", branch="one", status="rejected"),
                       pos("b", "x", "c2", "ein", branch="one")])
        title = sl.frame_title(sl.context(m), frame(sl.analyse(m), "x/r [one]"))
        self.assertTrue(title.endswith("paired by the checker"), title)

    def test_beyond_schema_lists_committed_readings_before_paired_ones(self):
        m = logic_map([pos("a1", "x", "c1", "yesh", branch="one"), pos("a2", "x", "c1", "ein", branch="one"),
                       pos("r0", "x", "c5", "yesh", according_to="r")])
        page = sl.md(m, sl.analyse(m))
        plain, caveat = page.index("**x, plain reading, within: one**"), page.index("the pairing is the checker's")
        self.assertLess(plain, caveat)
        self.assertLess(caveat, page.index("**x, as r reads it, with the rows of one, paired by the checker**"))

class JointFit(unittest.TestCase):
    def test_shared_unknowns_need_more_than_a_pair(self):
        """Three cases, three stances, one binary unknown: every pair could be parted, no fill parts all three."""
        atoms = [atom("c1", "yesh"), atom("c2", "ein"), atom("c3", "safek")]
        pairs = sl.clash_pairs(atoms)
        self.assertTrue(all(sl.sep(p, ["law_level"], SP, {}) == sl.MAYBE for p in pairs))
        self.assertIsNone(sl.search(pairs, ["law_level"], SP, "t"))
        self.assertEqual(sl.pair_ids(sl.core(pairs, ["law_level"], SP, "t")), ["c1_yesh", "c2_ein", "c3_safek"])

    def test_pairwise_maybe_but_jointly_impossible_with_known_ends(self):
        atoms = [atom("kutim", "yesh", stipulation={"explicit"}), atom("five", "ein"),
                 atom("brothers", "yesh", stipulation={"none"})]
        pairs = sl.clash_pairs(atoms)
        self.assertIsNone(sl.search(pairs, ["stipulation"], SP, "t"))
        self.assertEqual(len(sl.core(pairs, ["stipulation"], SP, "t")), 2)

    def test_fewest_fills(self):
        atoms = [atom("c1", "yesh", law_level={"rabbinic"}), atom("c2", "ein"), atom("c3", "ein"),
                 atom("c4", "ein", law_level={"torah"})]
        fill = sl.search(sl.clash_pairs(atoms), ["law_level"], SP, "t")
        self.assertEqual(fill, {("c2", "law_level"): "torah", ("c3", "law_level"): "torah"})

    def test_many_blank_cases_take_few_nodes(self):
        """Two blank cases part only when both get a value, so eight against eight need all sixteen."""
        atoms = [atom(f"y{i}", "yesh") for i in range(8)] + [atom(f"e{i}", "ein") for i in range(8)]
        pairs = sl.clash_pairs(atoms)
        self.assertEqual(sl.least_fills(pairs, ["law_level"], SP, {}), 16)
        self.assertEqual(len(sl.search(pairs, list(SCHEMA), SP, "t", budget=200)), 16)

    def test_search_does_not_ask_again_about_a_settled_pair(self):
        atoms = [atom("c1", "yesh"), atom("c2", "ein"), atom("c3", "yesh"), atom("c4", "ein")]
        settled, real = [], sl.sep

        def sep(pair, S, sp, fill):
            ids = tuple(a["row"] for a in pair)
            self.assertFalse(any(ids == p and f.items() < fill.items() for p, f in settled), (ids, fill))
            found = real(pair, S, sp, fill)
            settled.extend([(ids, dict(fill))] if found == sl.YES else [])
            return found

        with mock.patch.object(sl, "sep", sep):
            fill = sl.search(sl.clash_pairs(atoms), ["law_level", "stipulation"], SP, "t")
        self.assertEqual(len(fill), 4)

    def test_fill_respects_the_case_rows_own_condition(self):
        """c2's unknown law_level must lie inside its own row's `when`: no fill may set it to torah."""
        m = logic_map([pos("a", "x", "c1", "yesh"), pos("b", "x", "c2", "ein", **when(law_level=["rabbinic"]))],
                      features={"c1": {"law_level": "rabbinic", "stipulation": "none"}, "c2": {"stipulation": "none"}})
        f = frame(sl.analyse(m), "x/plain")
        self.assertEqual(f["minimal"], [])
        self.assertEqual(f["space"]["allowed"], {("c2", "law_level"): frozenset({"rabbinic"})})

    def test_split_sides_bound_the_case_value(self):
        split = {"conditions": {"yesh": {"law_level": ["rabbinic"]}, "ein": {"law_level": ["torah"]}, "text": "t"}}
        atoms = sl.row_atoms(pos("s", "x", "c1", "split", **split), {}, SCHEMA)
        self.assertEqual(sl.space(atoms, SCHEMA)["allowed"], {("c1", "law_level"): frozenset({"torah", "rabbinic"})})

    def test_one_slot_fill_when_both_ends_are_unknown_and_one_is_bounded(self):
        """c1 also holds a row that applies only at torah level, so c1 is torah and one fill (c2) parts all."""
        m = logic_map([pos("a", "x", "c1", "yesh"), pos("a2", "x", "c1", "yesh", **when(law_level=["torah"])),
                       pos("b", "x", "c2", "ein")], features={"c1": {"stipulation": "none"}, "c2": {"stipulation": "none"}})
        first = frame(sl.analyse(m), "x/plain")["minimal"][0]
        self.assertEqual((first["S"], first["fill"]), (["law_level"], {("c2", "law_level"): "rabbinic"}))

    def test_one_slot_fill_on_a_three_valued_feature(self):
        three = {"law_level": ["torah", "rabbinic", "custom"]}
        sp = {"schema": three, "empty": {}, "allowed": {("c1", "law_level"): frozenset({"torah", "rabbinic"}),
                                                        ("c2", "law_level"): frozenset({"rabbinic", "custom"})}}
        pairs = sl.clash_pairs([atom("c1", "yesh"), atom("c2", "ein")])
        self.assertEqual(len(sl.search(pairs, ["law_level"], sp, "t")), 1)

    def test_disjoint_conditions_on_one_unknown_leave_no_completion(self):
        m = logic_map([pos("a", "x", "c1", "yesh", **when(law_level=["torah"])),
                       pos("a2", "x", "c1", "ein", **when(law_level=["rabbinic"])), pos("b", "x", "c2", "ein")],
                      [link("contradicts", "a", "a2", **resolved())], features={"c1": {}, "c2": {"law_level": "torah"}})
        result = sl.analyse(m)
        f = frame(result, "x/plain")
        self.assertEqual((f["minimal"], f["space"]["empty"]), ([], {("c1", "law_level"): ["a", "a2"]}))
        self.assertIsNone(sl.search(f["pairs"], ["law_level"], f["space"], "t"))
        self.assertEqual(result["contradicts"]["l_a_contradicts_a2"]["separation"], "conditions_conflict")
        self.assertIn("the conditions of `a`, `a2` leave `c1` no value of law_level", sl.md(m, result))

    def test_same_stance_rows_with_disjoint_conditions_are_not_calm(self):
        m = logic_map([pos("a", "x", "c1", "yesh", **when(law_level=["torah"])),
                       pos("a2", "x", "c1", "yesh", **when(law_level=["rabbinic"]))], features={"c1": {}})
        result = sl.analyse(m)
        f = frame(result, "x/plain")
        self.assertEqual((f["pairs"], f["verdict"]), ([], "conditions_conflict"))
        frames = sl.md(m, result).split("## 3.")[1].split("## 4.")[0]
        self.assertIn("1 reading with rows whose stances clash", frames)
        self.assertIn("The conditions of `a`, `a2` leave `c1` no value of law_level.", frames)

    def test_a_condition_bounds_an_unknown_only_where_its_other_features_hold(self):
        clause = when(law_level=["rabbinic"], stipulation=["none"])
        for known, allowed in [("explicit", {}), ("none", {("c1", "law_level"): frozenset({"rabbinic"})})]:
            m = logic_map([pos("a", "x", "c1", "yesh", **clause)], features={"c1": {"stipulation": known}})
            self.assertEqual(frame(sl.analyse(m), "x/plain")["space"]["allowed"], allowed)

    def test_disjoint_counts_pairs_that_share_no_case(self):
        a, b, c, d = (atom(x, "yesh") for x in ("c1", "c2", "c3", "c4"))
        self.assertEqual(sl.disjoint([(a, b), (b, c), (c, d)]), 2)
        self.assertEqual(sl.disjoint([]), 0)

    def test_search_does_not_revisit_a_fill(self):
        atoms = [atom(f"y{i}", "yesh") for i in range(3)] + [atom(f"e{i}", "ein") for i in range(3)]
        fill = sl.search(sl.clash_pairs(atoms), ["law_level", "stipulation"], SP, "t", budget=30)  # 41+ nodes if revisited
        self.assertEqual(len(fill), 6)

    def test_both_search_orders_need_the_same_number_of_values(self):
        atoms = ([atom(f"y{i}", "yesh", law_level=["rabbinic"]) for i in range(3)]
                 + [atom("e", "ein"), atom("s", "safek", stipulation=["none"])])
        pairs, S = sl.clash_pairs(atoms), ["law_level", "stipulation"]
        found = [sl.search_in_order(pairs, S, SP, order, 1000) for order in (sl.fewest_ways, sl.most_shared)]
        self.assertEqual([(done, len(fill)) for done, fill in found], [(True, 3)] * 2)

    def test_search_turns_to_the_other_order_when_the_first_runs_long(self):
        pairs = sl.clash_pairs([atom("c1", "yesh"), atom("c2", "ein")])
        with mock.patch.object(sl, "FIRST_TRY", 1):
            self.assertEqual(len(sl.search(pairs, ["law_level"], SP, "t")), 2)

    def test_node_budget_fails_hard(self):
        pairs = sl.clash_pairs([atom("c1", "yesh"), atom("c2", "ein")])
        with self.assertRaises(SystemExit):
            sl.search(pairs, ["law_level"], SP, "t", budget=1)


class MinimalSets(unittest.TestCase):
    def test_minimal_sets_skip_supersets_and_rank_named_first(self):
        m = logic_map([pos("a", "x", "c1", "yesh", **when(stipulation=["explicit"])), pos("b", "x", "c2", "ein")],
                      features={"c1": {"law_level": "rabbinic"}, "c2": {"law_level": "torah", "stipulation": "none"}})
        sets = [s["S"] for s in frame(sl.analyse(m), "x/plain")["minimal"]]
        self.assertEqual(sets, [["stipulation"], ["law_level"]])

    def test_degenerate_flag(self):
        cases = {f"c{i}": {"law_level": v, "stipulation": s}
                 for i, (v, s) in enumerate([("torah", "explicit"), ("rabbinic", "none"), ("torah", "none")])}
        atoms = [sl.make_atom({"id": c, "case": c}, st, {}, cases[c], SCHEMA, False)
                 for c, st in zip(cases, ["yesh", "ein", "safek"])]
        self.assertTrue(sl.degenerate(atoms, ["law_level", "stipulation"], SP, {}))
        self.assertFalse(sl.degenerate(atoms, ["law_level"], SP, {}))

    def test_unplaced_atom_is_never_degenerate(self):
        atoms = [atom("c1", "yesh", law_level={"torah"}), atom("c2", "ein", law_level={"rabbinic"}), atom("c3", "safek")]
        self.assertFalse(sl.degenerate(atoms, ["law_level"], SP, {}))


class Drops(unittest.TestCase):
    def test_reinstated_swap_replaces_its_conditioned_original_and_conflicts_with_the_universal_row(self):
        """The swap has no condition, so put back it covers the whole case, the conditioned original included."""
        m = logic_map([pos("barrel", "y", "barrel", "ein", **when(law_level=["torah", "rabbinic"])),
                       pos("ipuch", "y", "barrel", "yesh", status="rejected"),
                       pos("ayo", "y", "eruv", "ein", **when(law_level=["torah", "rabbinic"])),
                       pos("brothers", "y", "brothers", "ein")],
                      [link("reverses_attribution", "ipuch", "barrel")],
                      features={"barrel": {"law_level": "rabbinic"}, "eruv": {"law_level": "rabbinic"},
                                "brothers": {"law_level": "torah"}})
        ctx = sl.context(m)
        [back] = sl.end_frames(ctx, ctx["pos"]["ipuch"])
        self.assertNotIn("barrel", back["rows"])
        [d] = sl.analyse(m)["drops"]
        self.assertEqual((d["row"], d["kind"], sl.pair_ids(d["core"])), ("ipuch", "conflicts", ["ayo", "ipuch"]))


class Links(unittest.TestCase):
    FEATURES = {"c1": {"law_level": "rabbinic"}, "c2": {"law_level": "torah"}, "c3": {}}

    def audit(self, positions, contradicts, outcome="answered", extra=(), **kw):
        m = logic_map(positions, [link("contradicts", *contradicts, **resolved(outcome), **kw), *extra],
                      features=self.FEATURES)
        return next(iter(sl.analyse(m)["contradicts"].values()))

    def test_named_and_unnamed_feature(self):
        named = self.audit([pos("a", "x", "c1", "yesh", **when(law_level=["rabbinic"])), pos("b", "x", "c2", "ein")], ("a", "b"))
        self.assertEqual(named, {"kind": "answered", "separation": "named", "features": ["law_level"],
                                 "by": "values", "frames": {"a": "fits", "b": "fits"}})
        unnamed = self.audit([pos("a", "x", "c1", "yesh"), pos("b", "x", "c2", "ein")], ("a", "b"))
        self.assertEqual((unnamed["separation"], unnamed["features"]), ("unnamed", ["law_level"]))

    def test_several_features_together_are_recorded(self):
        """Split sides that part the other end on different features: no one feature parts every clash."""
        split = {"conditions": {"yesh": {"law_level": ["rabbinic"]}, "ein": {"stipulation": ["none"]}, "text": "t"}}
        m = logic_map([pos("a", "x", "c1", "split", **split), pos("b", "x", "c2", "safek")],
                      [link("contradicts", "a", "b", **resolved())],
                      features={"c1": {}, "c2": {"law_level": "torah", "stipulation": "explicit"}})
        found = sl.analyse(m)["contradicts"]["l_a_contradicts_b"]
        self.assertEqual((found["separation"], found["features"], found["by"]),
                         ("recorded", ["law_level", "stipulation"], "values_and_conditions"))
        self.assertNotIn("fills", found)

    def test_a_condition_on_an_unrecorded_value_parts_by_conditions(self):
        found = self.audit([pos("a", "x", "c3", "yesh", **when(law_level=["rabbinic"])), pos("b", "x", "c2", "ein")],
                           ("a", "b"))
        self.assertEqual((found["separation"], found["by"]), ("named", "values_and_conditions"))
        text = sl.separation_text(found)
        self.assertTrue(text.startswith("recorded case values and the rows' structured conditions part"), text)

    def test_several_features_are_tested_together(self):
        text = sl.frames_text({"features": ["law_level", "stipulation"], "frames": {"a": "fits"}})
        self.assertIn("{law_level, stipulation} (tested together)", text)

    def test_dropped_end_in_a_reading_that_names_nothing_is_tested_on_the_whole_schema(self):
        rows = [pos("a", "x", "c1", "yesh", status="rejected"), pos("b", "x", "c2", "ein")]
        m = logic_map(rows, [link("contradicts", "a", "b", **resolved())], features=self.FEATURES)
        result = sl.analyse(m)
        self.assertEqual(result["contradicts"]["l_a_contradicts_b"]["reinstated"],
                         {"kind": "no_conflict", "on": "schema", "against": []})
        self.assertIn("the reading names no feature, so tested on the whole schema", sl.md(m, result))

    def test_fill_and_outside_schema(self):
        filled = self.audit([pos("a", "x", "c3", "yesh"), pos("b", "x", "c2", "ein")], ("a", "b"))
        self.assertEqual(filled["separation"], "if_filled")
        self.assertEqual(len(filled["fills"]), 1)
        outside = self.audit([pos("a", "x", "c2", "yesh"), pos("b", "x", "c2", "ein", according_to="r")], ("a", "b"))
        self.assertEqual(outside["separation"], "outside_schema")

    def test_recorded_answer_kinds_in_order(self):
        rows = [pos("a", "x", "c1", "yesh", status="reversed"), pos("b", "x", "c2", "ein")]
        swap = self.audit(rows + [pos("a2", "x", "c1", "ein")], ("a", "b"), extra=[link("reverses_attribution", "a2", "a")])
        self.assertEqual((swap["kind"], swap["row"], swap["via"]), ("dropped_end", "a", "swap"))
        self.assertEqual(swap["reinstated"], {"kind": "no_conflict", "on": "schema", "against": []})
        self.assertEqual(self.audit([pos("a", "x", "c1", "yesh"), pos("b", "x", "c2", "not_this_principle")],
                                    ("a", "b"))["kind"], "not_a_stance_clash")
        self.assertEqual(self.audit([pos("a", "x", "c1", "split", conditions="text"), pos("b", "x", "c2", "ein")],
                                    ("a", "b"))["kind"], "unchecked")
        self.assertEqual(self.audit([pos("a", "x", "c1", "yesh"), pos("b", "x", "c2", "ein")], ("a", "b"), "teyuvta")["kind"],
                         "unresolved")
        shadow = self.audit([pos("a", "x", "c1", "yesh"), pos("b", "x", "c2", "ein"),
                             pos("b_t", "x", "c2", "not_this_principle", according_to="tos")], ("a", "b"), raised_by="tos")
        self.assertEqual((shadow["kind"], shadow["row"]), ("reader_shadow", "b_t"))

    def test_reader_shadow_ignores_possible_rows_unless_asked(self):
        rows = [pos("a", "x", "c1", "yesh"), pos("b", "x", "c2", "ein"),
                pos("b_t", "x", "c2", "not_this_principle", according_to="tos", certainty="possible")]
        m = logic_map(rows, [link("contradicts", "a", "b", raised_by="tos", **resolved())], features=self.FEATURES)
        self.assertEqual(sl.analyse(m)["contradicts"]["l_a_contradicts_b"]["kind"], "answered")
        self.assertEqual(sl.analyse(m, possible=True)["contradicts"]["l_a_contradicts_b"]["kind"], "reader_shadow")

    def test_wording_is_pinned(self):
        m = logic_map([pos("a", "x", "c3", "yesh"), pos("b", "x", "c2", "ein"), pos("c", "x", "c1", "not_this_principle")],
                      [link("contradicts", "a", "b", **resolved()), link("contradicts", "a", "c", **resolved())],
                      features=self.FEATURES)
        page = sl.md(m, sl.analyse(m))
        self.assertIn("the recorded values do not part the ends. The smallest fill found that would: "
                      "`c3.law_level` = rabbinic (not recorded; other unrecorded values may also part them).", page)
        self.assertIn("One end rests on something other than this principle, so there is no stance there to compare.",
                      page)
        self.assertNotIn("only if", page)

    def test_possible_end_is_flagged(self):
        found = self.audit([pos("a", "x", "c1", "yesh", certainty="possible"), pos("b", "x", "c2", "ein")], ("a", "b"))
        self.assertTrue(found["possible"])


class Outputs(unittest.TestCase):
    def test_scenario_writes_nothing(self):
        with mock.patch.object(sl, "write_outputs") as write, redirect_stdout(io.StringIO()) as out:
            sl.main([str(DATA / "bereira"), "--set", "temple_chests.hangs_on=others"])
        write.assert_not_called()
        self.assertTrue(out.getvalue().startswith("SCENARIO"))

    def test_bad_set_fails(self):
        with self.assertRaises(SystemExit):
            sl.apply_sets(load_principle(DATA / "bereira"), ["temple_chests.hangs_on=maybe"])

    def test_stale_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / "gorem_lemamon"
            shutil.copytree(DATA / "gorem_lemamon", d)
            for name in (sl.LOGIC_MD, sl.LOGIC_JSON):
                (d / name).unlink()
            self.assertEqual(len(sl.stale_outputs(d)), 2)
            with redirect_stderr(io.StringIO()):
                sl.write_outputs(d, load_principle(d))
            self.assertEqual(sl.stale_outputs(d), [])

    def test_every_value_in_logic_json_has_a_phrase(self):
        """The viewer words logic.json from its own `phrases`; a kind or verdict without one would show a hole."""
        for d in sorted(p.parent for p in DATA.glob("*/principle.json")):
            j = json.loads((d / sl.LOGIC_JSON).read_text())
            ph = j["phrases"]
            used = {("verdict", f["verdict"]) for f in j["frames"].values()}
            used |= {("drop", x["kind"]) for x in j["drops"]} | {("on", x["on"]) for x in j["drops"]}
            for a in j["contradicts"].values():
                used |= {("link_kind", a["kind"])} | ({("separation", a["separation"])} if "separation" in a else set())
                used |= {("by", a["by"])} if "by" in a else set()
                used |= {("end_fit", s) for s in a.get("frames", {}).values()}
                back = a.get("reinstated")
                used |= {("drop", back["kind"]), ("on", back["on"])} if back else set()
            with self.subTest(principle=d.name):
                self.assertEqual(sorted(k for k in used if k[1] not in ph[k[0]]), [])
                self.assertTrue((sl.REPO / j["lean"]).is_file(), j["lean"])

    def test_committed_outputs_are_fresh(self):
        for d in sorted(p.parent for p in DATA.glob("*/principle.json")):
            with self.subTest(principle=d.name):
                self.assertEqual(sl.stale_outputs(d), [])


class NoSchema(unittest.TestCase):
    """kinyan_peirot has no feature_schema: clashing readings are untested, so nothing claims a feature fit, a core
    or a separation. A reading that holds one stance throughout needs no schema and still says so."""

    def test_kinyan_peirot_makes_no_feature_claims(self):
        m = load_principle(DATA / "kinyan_peirot")
        self.assertEqual(m["principle"].get("feature_schema", {}), {})
        result = sl.analyse(m)
        self.assertEqual({f["verdict"] for f in result["frames"] if f["pairs"]}, {"untested"})
        self.assertEqual({f["verdict"] for f in result["frames"] if not f["pairs"]}, {"one_stance"})
        self.assertEqual([f["key"] for f in result["frames"] if f["core"] or (f["pairs"] and f["minimal"])], [])
        self.assertEqual(result["drops"], [])
        self.assertEqual([k for k, a in result["contradicts"].items() if "separation" in a or "reinstated" in a], [])
        page = sl.md(m, result)
        for claim in ("No feature set fits", "no completion fits.", "no feature in the schema parts", "fits with the other"):
            self.assertNotIn(claim, page)


class Headlines(unittest.TestCase):
    """The results the design rests on, so a data edit that changes them fails with a readable message."""

    @classmethod
    def setUpClass(cls):
        cls.bereira = sl.analyse(load_principle(DATA / "bereira"))

    def test_hoshaya_fits_law_level_as_recorded(self):
        f = frame(self.bereira, "r_hoshaya/plain #p_hoshaya_split")
        self.assertEqual((f["minimal"][0]["S"], f["minimal"][0]["fill"]), (["law_level"], {}))

    def test_rav_mesharshya_reading_needs_chests_and_eruv_as_own_choice(self):
        first = frame(self.bereira, "r_yehuda/rav_mesharshya")["minimal"][0]
        self.assertEqual(first["S"], ["hangs_on"])
        self.assertEqual(sl.fill_keys(first["fill"]), {"eruv_conditional_sage.hangs_on": "own_choice",
                                                       "temple_chests.hangs_on": "own_choice"})

    def test_rambam_law_level_fails_with_pit_and_courtyard_torah(self):
        f = frame(self.bereira, "rambam/plain")
        self.assertEqual(f["declared"], ["law_level"])
        self.assertIsNone(f["declared_fill"])
        self.assertEqual(f["minimal"][0]["S"], ["hangs_on", "law_level"])

    def test_yochanan_swap_conflicts_with_ayo(self):
        d = next(d for d in self.bereira["drops"] if d["row"] == "p_yochanan_barrel_ipuch")
        self.assertEqual((d["kind"], sl.pair_ids(d["core"])), ("conflicts", ["p_yochanan_ayo", "p_yochanan_barrel_ipuch"]))

    def test_ein_adam_rambam_has_no_completion(self):
        result = sl.analyse(load_principle(DATA / "ein_adam_motzi_devarav_levatala"))
        self.assertEqual(sl.pair_ids(frame(result, "rambam/plain")["core"]), ["p_rambam_impure", "p_rambam_self"])


if __name__ == "__main__":
    unittest.main()
