"""Tests for propagate.py on small hand-made maps and on the real maps, and that the viewer's
docs/propagate.js gives the same answers.

Run from tools/: python3 -m unittest test_propagate
"""
import json
import shutil
import subprocess
import unittest

import find_tensions
from mapdata import DATA, load_principle, principle_dirs
from propagate import propagate, simulate, summary
from test_find_tensions import link, make_map, pos

VIEWER_JS = DATA.parent / "propagate.js"


def chains(m, kind, **scenario):
    return {i: c["via_chain"] for i, c in propagate(m, **scenario)[kind].items()}


def superseded(m, **scenario):
    return {i: s["rule"] for i, s in propagate(m, **scenario)["superseded"].items()}


def ids(rows):
    return [x["id"] for x in rows]


class Supersede(unittest.TestCase):
    def test_defeats_and_reverses(self):
        m = make_map([pos("a", "x", "c1", "not_this_principle"), pos("b", "y", "c1", "yesh"),
                      pos("c", "z", "c1", "ein")],
                     [link("defeats_inference", "a", "b"), link("reverses_attribution", "a", "c")])
        self.assertEqual(superseded(m, assume=["a"]), {"b": "defeats_inference", "c": "reverses_attribution"})

    def test_no_link_no_rival(self):
        """Two readings of one authority in one case may coexist: without a displacing link nothing is pushed aside."""
        m = make_map([pos("a", "x", "c1", "yesh", according_to="r1"), pos("b", "x", "c1", "ein", according_to="r2"),
                      pos("c", "x", "c1", "split", according_to="r3")],
                     [link("alternative_reading", "c", "a")])
        self.assertEqual(superseded(m, assume=["a"]), {})
        self.assertEqual(superseded(m, assume=["c"]), {})

    def test_a_dead_displacing_link_still_fires_from_the_assumed_row(self):
        m = make_map([pos("swap", "x", "c1", "ein", status="rejected"), pos("b", "x", "c1", "yesh")],
                     [link("reverses_attribution", "swap", "b", status="rejected")])
        self.assertEqual(superseded(m, assume=["swap"]), {"b": "reverses_attribution"})

    def test_dead_targets_are_not_pushed_aside(self):
        m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "x", "c1", "ein", status="deflected")],
                     [link("defeats_inference", "a", "b")])
        self.assertEqual(superseded(m, assume=["a"]), {})

    def test_clashing_assumptions_fail(self):
        m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "x", "c1", "ein", according_to="r")],
                     [link("defeats_inference", "a", "b")])
        with self.assertRaises(SystemExit):
            propagate(m, assume=["a", "b"])

    def test_unknown_or_doubled_ids_fail(self):
        m = make_map([pos("a", "x", "c1", "yesh")])
        for scenario in ({"assume": ["nope"]}, {"assume": ["a"], "drop": ["a"]}):
            with self.assertRaises(SystemExit):
                propagate(m, **scenario)

    def test_a_row_dropped_and_pushed_aside_is_reported_once(self):
        m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "x", "c1", "ein", according_to="r")],
                     [link("defeats_inference", "a", "b")])
        r = simulate(m, ["a"], ["b"])
        self.assertEqual((ids(r["superseded_rows"]), ids(r["dropped_rows"])), ([], ["b"]))

    def test_an_alternative_reading_pushes_nothing_aside(self):
        """Ulla and Rav each set aside the other's version of R. Yehuda (Eruvin 36b-37a), recorded as
        alternative_reading: two reports of one sage, which the simulation does not set against each other."""
        r = simulate(real("bereira"), ["p_yehuda_sage_ulla"])
        self.assertTrue(any(l["type"] == "alternative_reading" and l["from"] == "p_yehuda_sage_ulla"
                            and l["to"] == "p_yehuda_ayo_stam" for l in real("bereira")["links"]))
        self.assertEqual(scenario_rows(r), {k: [] for k in ("superseded_rows", "collapsed_rows", "unsupported_rows", "unmoored_codes")})
        self.assertEqual((r["tensions_resolved"], r["tensions_opened"]), ([], []))

    def test_repeated_ids_count_once(self):
        m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "y", "c2", "yesh")], [link("depends_on", "b", "a")])
        self.assertEqual(propagate(m, drop=["a", "a"])["dropped"], ["a"])


class Propagate(unittest.TestCase):
    def chain(self, n, kind="depends_on", **extra):
        rows = [pos(f"r{i}", f"x{i}", f"c{i}", "yesh") for i in range(n)]
        return make_map(rows, [link(kind, f"r{i + 1}", f"r{i}", **extra) for i in range(n - 1)])

    def test_depends_on_falls(self):
        got = chains(self.chain(5), "collapsed", drop=["r0"])
        self.assertEqual(sorted(got), ["r1", "r2", "r3", "r4"])
        self.assertEqual(got["r4"], ["l_r4_depends_on_r3", "l_r3_depends_on_r2", "l_r2_depends_on_r1", "l_r1_depends_on_r0"])

    def test_derivation_loses_support_and_does_not_fall(self):
        m = self.chain(4, "follows_from")
        r = propagate(m, drop=["r0"])
        self.assertEqual(r["collapsed"], {})
        self.assertEqual(sorted(r["unsupported"]), ["r1", "r2", "r3"])
        self.assertEqual(r["fallen"], ["r0"])
        self.assertEqual(r["unsupported"]["r3"]["root"], "r0")

    def test_agreement_carries_nothing(self):
        m = self.chain(3, "follows_from", basis="agreement")
        self.assertEqual(propagate(m, drop=["r0"])["unsupported"], {})

    def test_a_row_that_falls_passes_its_loss_on_to_what_it_proves(self):
        m = make_map([pos(i, f"x{i}", f"c{i}", "yesh") for i in "abc"],
                     [link("depends_on", "b", "a"), link("follows_from", "c", "b")])
        r = propagate(m, drop=["a"])
        self.assertEqual(list(r["collapsed"]), ["b"])
        self.assertEqual(r["unsupported"]["c"]["via_chain"], ["l_c_follows_from_b", "l_b_depends_on_a"])

    def test_shortest_chain_wins(self):
        m = self.chain(4)
        m["links"].append(link("depends_on", "r3", "r0", id="l_short"))
        self.assertEqual(chains(m, "collapsed", drop=["r0"])["r3"], ["l_short"])

    @staticmethod
    def long_and_short():
        """y is proved from d, four links below r, and from x, one link below r."""
        m = make_map([pos(i, f"x{i}", f"c{i}", "yesh") for i in ("r", "a", "b", "c", "d", "x", "y")],
                     [link("depends_on", "a", "r"), link("depends_on", "b", "a"), link("depends_on", "c", "b"),
                      link("depends_on", "d", "c"), link("follows_from", "y", "d"), link("follows_from", "x", "r"),
                      link("follows_from", "y", "x")])
        return m

    def test_a_fallen_row_keeps_its_distance_from_the_root(self):
        """A row that fell four links from r does not hand y a five-link chain when y -> x -> r is two."""
        self.assertEqual(chains(self.long_and_short(), "unsupported", drop=["r"])["y"],
                         ["l_y_follows_from_x", "l_x_follows_from_r"])

    def test_cycle_terminates(self):
        m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "y", "c2", "yesh"), pos("c", "z", "c3", "yesh")],
                     [link("depends_on", "a", "b"), link("depends_on", "b", "a"), link("depends_on", "b", "c")])
        self.assertEqual(sorted(chains(m, "collapsed", drop=["c"])), ["a", "b"])
        self.assertEqual(chains(m, "collapsed", drop=["a"]), {"b": ["l_b_depends_on_a"]})

    def test_dead_links_and_rows_do_not_carry(self):
        m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "y", "c2", "yesh"),
                      pos("c", "z", "c3", "yesh", status="rejected")],
                     [link("depends_on", "b", "a", status="rejected"), link("depends_on", "c", "a")])
        self.assertEqual(propagate(m, drop=["a"])["collapsed"], {})

    def test_assumed_row_is_pinned(self):
        m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "y", "c2", "yesh")],
                     [link("depends_on", "b", "a"), link("reverses_attribution", "b", "a")])
        r = propagate(m, assume=["b"])
        self.assertEqual((list(r["superseded"]), r["collapsed"], r["unsupported"]), (["a"], {}, {}))

    def test_external_premises_are_listed_not_followed(self):
        m = make_map([pos("a", "x", "c1", "yesh")], [link("depends_on", "a", "x_other_principle")])
        self.assertEqual(propagate(m, assume=["a"])["external"],
                         [{"id": "a", "link_id": "l_a_depends_on_x_other_principle", "to": "x_other_principle"}])


class Unmoor(unittest.TestCase):
    def rows(self):
        return [pos("t", "x", "c1", "ein"), pos("t2", "y", "c1", "ein"), pos("code", "rambam", "c1", "ein")]

    def test_code_loses_its_source(self):
        m = make_map(self.rows(), [link("rules_like", "code", "t"), link("rules_like", "code", "t2")])
        r = propagate(m, drop=["t"])
        self.assertEqual(r["unmoored"], [{"id": "code", "target_id": "t", "link_id": "l_code_rules_like_t", "still_backed_by": ["t2"]}])
        self.assertEqual(r["collapsed"], {})

    def test_a_dead_backer_does_not_count(self):
        rows = self.rows()
        rows[1]["status"] = "rejected"
        m = make_map(rows, [link("rules_like", "code", "t"), link("rules_like", "code", "t2")])
        self.assertEqual(propagate(m, drop=["t"])["unmoored"][0]["still_backed_by"], [])

    def test_stance_note_does_not_unmoor(self):
        m = make_map(self.rows(), [link("rules_like", "code", "t", stance_note="takes the outcome for another reason")])
        self.assertEqual(propagate(m, drop=["t"])["unmoored"], [])


class Tensions(unittest.TestCase):
    def test_standoff_broken(self):
        """Two rows that block each other: assuming one supersedes the other, and the contested premise is gone."""
        m = make_map([pos("w", "x", "c1", "not_this_principle"), pos("s", "x", "c1", "ein", according_to="r"),
                      pos("f", "y", "c2", "ein")],
                     [link("defeats_inference", "w", "s"), link("defeats_inference", "s", "w"),
                      link("depends_on", "f", "s")])
        r = simulate(m, ["w"])
        self.assertEqual(ids(r["superseded_rows"]), ["s"])
        self.assertEqual(ids(r["collapsed_rows"]), ["f"])
        self.assertTrue(any("block each other" in t["reason"] for t in r["tensions_resolved"]))

    def test_assuming_a_dropped_row_opens_a_tension(self):
        m = make_map([pos("a", "x", "c1", "yesh", status="hava_amina"), pos("b", "x", "c2", "ein")])
        r = simulate(m, ["a"])
        self.assertEqual([t["ids"] for t in r["tensions_opened"]], [["a", "b"]])

    def test_an_unsupported_row_still_stands(self):
        """b loses its proof from a: it is contested, not rejected, so its other tensions are not resolved, and the
        only one opened is that its premise fell."""
        m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "y", "c2", "yesh"), pos("c", "y", "c3", "ein")],
                     [link("follows_from", "b", "a")])
        r = simulate(m, drop=["a"])
        self.assertEqual(ids(r["unsupported_rows"]), ["b"])
        self.assertEqual([(t["rule"], t["ids"]) for t in r["tensions_opened"]], [("inference", ["b", "a"])])
        self.assertFalse([t for t in r["tensions_resolved"] if "b" in t["ids"]])

    def test_an_assumed_teiku_stays_a_doubt(self):
        """Assuming a safek the text leaves open (teiku) does not make it a stance against the others."""
        m = make_map([pos("a", "x", "c1", "safek", status="teiku"), pos("b", "x", "c2", "yesh")])
        self.assertEqual(simulate(m, ["a"])["tensions_opened"], [])
        self.assertEqual(simulate(real("davar_shelo_ba"), ["p_meir_knas"])["tensions_opened"], [])

    def test_the_cli_explains_premise_tensions(self):
        m = real("bereira")
        out = summary(m, simulate(m, drop=["p_yochanan_brothers"]))
        self.assertIn("premise `p_yochanan_brothers` is rejected", out)
        self.assertIn("whose row keeps its own source", out)
        m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "y", "c2", "yesh")])
        self.assertNotIn("whose row keeps its own source", summary(m, simulate(m, drop=["a"])))

    def test_links_between_dead_rows_are_retired(self):
        """A link into a fallen row from a row already dead opens no tension."""
        m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "y", "c1", "ein", status="deflected")],
                     [link("defeats_inference", "b", "a")])
        self.assertEqual(simulate(m, drop=["a"])["tensions_opened"], [])


def real(name):
    return load_principle(DATA / name)


def scenario_rows(r):
    return {k: ids(r[k]) for k in ("superseded_rows", "collapsed_rows", "unsupported_rows", "unmoored_codes")}


class RealMaps(unittest.TestCase):
    def test_konam_reading_leaves_the_list_of_sages_alone(self):
        """Yevamot 93a:4 lists sages who hold alike; each has his own source, so the list is agreement, not proof."""
        r = simulate(real("davar_shelo_ba"), ["p_akiva_konam_rhbry"])
        self.assertEqual((r["collapsed_rows"], r["unsupported_rows"]), ([], []))

    def test_wineskin_reading_takes_only_the_proof_from_the_sage_case(self):
        """Chullin 14b keeps Ayo after the wineskin deflection: Rav's reading loses its proof, it is not refuted."""
        r = simulate(real("bereira"), ["p_yehuda_kutim_wineskin"])
        self.assertIn("p_yehuda_kutim_stam", ids(r["superseded_rows"]))
        self.assertEqual(ids(r["collapsed_rows"]), [])
        self.assertIn("p_yehuda_sage_rav", ids(r["unsupported_rows"]))
        self.assertIn("p_rambam_kutim", ids(r["unmoored_codes"]))
        steps = [i for c in r["unsupported_rows"] for i in c["via_chain"]]
        self.assertTrue(all(r["links"][i]["refs"] and r["links"][i]["quote_he"] for i in steps))

    def test_dropping_ayo_takes_only_the_proof_from_the_temple_chests(self):
        r = simulate(real("bereira"), drop=["p_yehuda_ayo_stam"])
        self.assertEqual(ids(r["unsupported_rows"]), ["p_yehuda_chests"])
        self.assertEqual(r["collapsed_rows"], [])

    def test_a_swapped_reading_fires_through_its_rejected_link(self):
        r = simulate(real("bereira"), ["p_hoshaya_barrel_ipuch"])
        self.assertEqual(ids(r["superseded_rows"]), ["p_hoshaya_barrel"])
        self.assertEqual(ids(r["unsupported_rows"]), ["p_mar_zutra_barrel"])

    def test_coexisting_readings_are_not_pushed_aside(self):
        """Readings of one authority in one case that the map does not set against each other."""
        for name, rows in (("bereira", ["p_hoshaya_split", "p_hoshaya_barrel", "p_mar_zutra_barrel",
                                        "p_rambam_courtyard", "p_rambam_courtyard_divided_ran"]),
                           ("davar_shelo_ba", ["p_rambam_konam", "p_rambam_konam_neder"]),
                           ("kinyan_peirot", ["p_wife_baraita_rl_v1", "p_wife_baraita_yochanan_v2"])):
            m = real(name)
            for row in rows:
                with self.subTest(row=row):
                    self.assertEqual(scenario_rows(simulate(m, [row])),
                                     {k: [] for k in ("superseded_rows", "collapsed_rows", "unsupported_rows", "unmoored_codes")})

    def test_dropping_a_row_opens_no_tension_between_dead_rows(self):
        for name, row in (("davar_shelo_ba", "p_tk_konam"), ("kinyan_peirot", "p_wife_baraita_rl_v1"),
                          ("kinyan_peirot", "p_wife_baraita_yochanan_v2")):
            with self.subTest(row=row):
                self.assertEqual(simulate(real(name), drop=[row])["tensions_opened"], [])


@unittest.skipUnless(shutil.which("node"), "node is not installed")
class ViewerAgrees(unittest.TestCase):
    """docs/propagate.js against propagate.py: every row of every principle in turn, the hand-made maps above,
    several rows at once, and the scenarios both reject."""
    RUNNER = ("const {propagate} = require(process.argv[1]); const {m, scenarios} = JSON.parse(require('fs')"
              ".readFileSync(0, 'utf8')); const run = ([a, d]) => { try { return propagate(m, a, d); } "
              "catch (e) { return {error: e.message}; } }; console.log(JSON.stringify(scenarios.map(run)));")

    def run_js(self, m, scenarios):
        out = subprocess.run(["node", "-e", self.RUNNER, str(VIEWER_JS)], input=json.dumps({"m": m, "scenarios": scenarios}),
                             capture_output=True, text=True, check=True)
        return json.loads(out.stdout)

    @staticmethod
    def run_py(m, a, d):
        try:
            return json.loads(json.dumps(propagate(m, a, d)))
        except SystemExit as e:
            return {"error": str(e)}

    def agree(self, m, scenarios, label):
        for (a, d), js in zip(scenarios, self.run_js(m, scenarios)):
            self.assertEqual(self.run_py(m, a, d), js, f"{label}: assume {a} drop {d}")

    def test_every_single_row_scenario(self):
        for d in principle_dirs():
            m = load_principle(d)
            self.agree(m, [s for p in m["positions"] for s in (([p["id"]], []), ([], [p["id"]]))], d.name)

    def test_several_rows_at_once(self):
        m = real("bereira")
        self.agree(m, [(["p_yehuda_kutim_wineskin", "p_hoshaya_barrel_ipuch"], ["p_yehuda_ayo_stam"]),
                       ([], ["p_yochanan_brothers", "p_yehuda_ayo_stam", "p_yochanan_brothers"])], "bereira")

    def test_hand_made_maps_and_errors(self):
        m = make_map([pos("a", "x", "c1", "yesh"), pos("b", "x", "c1", "ein", according_to="r"), pos("c", "y", "c2", "yesh"),
                      pos("d", "z", "c3", "yesh"), pos("code", "rambam", "c1", "ein")],
                     [link("defeats_inference", "a", "b"), link("defeats_inference", "b", "a"), link("depends_on", "c", "b"),
                      link("follows_from", "d", "c"), link("follows_from", "d", "a", basis="agreement"),
                      link("rules_like", "code", "b"), link("depends_on", "a", "x_other")])
        self.agree(m, [(["a"], []), ([], ["b"]), (["d"], ["b"]), (["a"], ["b"]), (["a", "b"], []), (["nope"], []),
                       (["a"], ["a", "c", "a"])], "hand-made")
        self.agree(Propagate.long_and_short(), [([], ["r"]), ([], ["a"]), ([], ["r", "c"])], "long and short")

    def test_dropped_statuses_match_find_tensions(self):
        out = subprocess.run(["node", "-e", "console.log(JSON.stringify(require(process.argv[1]).propagate.DROPPED))",
                              str(VIEWER_JS)], capture_output=True, text=True, check=True)
        self.assertEqual(set(json.loads(out.stdout)), set(find_tensions.DROPPED))


if __name__ == "__main__":
    unittest.main()
