"""Regression tests comparing find_tensions.py output against each principle's expected.json.

Run from repo root: python3 -m unittest discover -s tools -p 'test_expected.py'
"""
import difflib
import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

from check_map import UPDATE_EXPECTED, check_expected_file
import find_tensions as ft
from find_tensions import analyse, expected_snapshot, write_expected
from mapdata import DATA, EXPECTED, format_json, principle_dirs, read_json


def check_principle_expected(principle_dir, p, result):
    """Error message if principle_dir/expected.json is missing or differs from the live snapshot; else None."""
    missing = check_expected_file(principle_dir)
    if missing:
        return f"{p['id']}: {missing[0]}"
    path = Path(principle_dir) / EXPECTED
    want, got = path.read_text(), format_json(expected_snapshot(p, result))
    if want == got:
        return None
    diff = difflib.unified_diff(
        want.splitlines(keepends=True), got.splitlines(keepends=True),
        fromfile=f"{p['id']}/{EXPECTED}", tofile="actual",
    )
    return "\n".join([*(line.rstrip("\n") for line in diff), f"If intentional, run: {UPDATE_EXPECTED}"])


def commitment_entry(row, external, kind, conflicts):
    return {"row": row, "link": f"l_{row}", "follows": f"f_{row}", "depends_link": f"d_{row}",
            "external": external, "target": "t", "kind": kind, "conflicts": conflicts, "unplaced": []}


def commitment(principle, row, external, kind, conflicts):
    return {"principle": principle} | commitment_entry(row, external, kind, conflicts)


LOGIC = {"beyond_schema": [],
         "contradicts": {"l_a": {"kind": "answered", "separation": "named", "features": ["f"], "by": "values"},
                         "l_b": {"kind": "answered", "separation": "recorded", "features": ["f", "g"],
                                 "by": "values_and_conditions"}},
         "drops": {}, "fill_queue_top": ["c.f"], "frames": {"x/plain": ["{f}: 0 fills"]}}


def sample_result():
    p = {
        "id": "p1",
        "recall": [
            {"link": "l_b", "raised_by": "tosafot", "found": True, "cited": True,
             "kind": "unanswered", "rule": "inference"},
            {"link": "l_a", "raised_by": "stam", "found": True, "cited": False,
             "kind": "answered", "rule": "same_authority"},
            {"link": "l_c", "raised_by": "rambam", "found": False, "cited": False,
             "kind": None, "rule": None},
        ],
        "candidates": [
            {"kind": "unanswered", "rule": "inherited", "ids": ["p_z", "p_a<=p_b"]},
            {"kind": "unanswered", "rule": "same_authority", "ids": ["p_y", "p_x"]},
            {"kind": "answered", "rule": "cross_reader", "ids": ["p_2", "p_1"]},
        ],
        "logic": LOGIC,
    }
    return {
        "principles": [p],
        "shared_authorities": {"r_yose": {"p1": ["yesh"], "p2": ["ein"]}, "r_meir": {"p1": ["ein"], "p2": ["yesh"]}},
        "external": [
            {"principle": "p1", "external": "x_empty", "conflicts": [], "unplaced": []},
            {"principle": "p1", "external": "x_both", "conflicts": ["p_t2", "p_t1"], "unplaced": ["p_s2", "p_s1"]},
            {"principle": "p1", "external": "x_only_unplaced", "conflicts": [], "unplaced": ["p_u1"]},
            {"principle": "p2", "external": "x_other", "conflicts": ["p_o1"], "unplaced": []},
        ],
        "inherited_commitments": [
            commitment("p1", "p_r2", "x_b", "unanswered", ["p_c2", "p_c1"]),
            commitment("p1", "p_r1", "x_a", "answered", ["p_c3"]),
            commitment("p1", "p_r1", "x_a", "unanswered", ["p_c3"]) | {"link": None, "follows": None},
            commitment("p2", "p_other", "x_o", "unanswered", []),
        ],
    }


class ExpectedGoldens(unittest.TestCase):
    def test_expected_coverage(self):
        listed = [d.name for d in principle_dirs()]
        self.assertEqual(len(listed), len(set(listed)))
        self.assertEqual(set(listed), {p.parent.name for p in DATA.glob("*/principle.json")})
        expected_paths = {(d / EXPECTED).resolve() for d in principle_dirs()}
        stray = [str(p.relative_to(DATA)) for p in DATA.rglob(EXPECTED) if p.resolve() not in expected_paths]
        self.assertEqual(stray, [])

    def test_live_principles_match_expected(self):
        result, dirs = analyse(principle_dirs())
        for p in result["principles"]:
            with self.subTest(principle=p["id"]):
                err = check_principle_expected(dirs[p["id"]], p, result)
                if err:
                    self.fail(err)


class ExpectedSnapshot(unittest.TestCase):
    def test_snapshot_structure_and_determinism(self):
        result = sample_result()
        snap = expected_snapshot(result["principles"][0], result)
        self.assertEqual(snap, {
            "candidates": {
                "answered": ["p_1 vs p_2 (cross_reader)"],
                "explained": [],
                "false_positive": [],
                "unanswered": [
                    "p_a<=p_b vs p_z (inherited)",
                    "p_x vs p_y (same_authority)",
                ],
                "unchecked": [],
            },
            "contradicts": {
                "l_a": {"cited": False, "found": True, "kind": "answered", "raised_by": "stam",
                        "rule": "same_authority"},
                "l_b": {"cited": True, "found": True, "kind": "unanswered", "raised_by": "tosafot",
                        "rule": "inference"},
                "l_c": {"cited": False, "found": False, "kind": None, "raised_by": "rambam", "rule": None},
            },
            "cross_principle": {
                "external_conflicts": [
                    {"external": "x_both", "conflicts": ["p_t1", "p_t2"], "unplaced": ["p_s1", "p_s2"]},
                    {"external": "x_only_unplaced", "conflicts": [], "unplaced": ["p_u1"]},
                ],
                "inherited": [
                    commitment_entry("p_r1", "x_a", "unanswered", ["p_c3"]) | {"link": None, "follows": None},
                    commitment_entry("p_r1", "x_a", "answered", ["p_c3"]),
                    commitment_entry("p_r2", "x_b", "unanswered", ["p_c1", "p_c2"]),
                ],
                "shared_authorities": ["r_meir", "r_yose"],
            },
            "logic": LOGIC,
        })


class ExpectedFiles(unittest.TestCase):
    def test_check_expected_file_missing_directory_and_present(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            self.assertEqual(check_expected_file(d), [f"{EXPECTED}: missing (run {UPDATE_EXPECTED})"])
            (d / EXPECTED).mkdir()
            self.assertEqual(check_expected_file(d), [f"{EXPECTED}: missing (run {UPDATE_EXPECTED})"])
            (d / EXPECTED).rmdir()
            (d / EXPECTED).write_text("{}\n")
            self.assertEqual(check_expected_file(d), [])

    def test_check_principle_expected_missing_mismatch_and_format_drift(self):
        result = sample_result()
        p = result["principles"][0]
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            self.assertEqual(check_principle_expected(d, p, result), f"p1: {EXPECTED}: missing (run {UPDATE_EXPECTED})")
            with redirect_stderr(io.StringIO()):
                write_expected(result, {"p1": d})
            self.assertIsNone(check_principle_expected(d, p, result))
            # Formatting drift (compact JSON)
            (d / EXPECTED).write_text(json.dumps(expected_snapshot(p, result)) + "\n")
            err = check_principle_expected(d, p, result)
            self.assertIn("--- p1/expected.json", err)
            self.assertIn(f"If intentional, run: {UPDATE_EXPECTED}", err)
            # Missing trailing newline
            (d / EXPECTED).write_text(format_json(expected_snapshot(p, result)).rstrip("\n"))
            err = check_principle_expected(d, p, result)
            self.assertIn("--- p1/expected.json", err)
            # Semantic drift: raised_by, rule, and candidate swap of the same kind
            stale = expected_snapshot(p, result)
            stale["contradicts"]["l_a"]["raised_by"] = "tosafot"
            stale["contradicts"]["l_a"]["rule"] = "inherited"
            stale["candidates"]["answered"] = ["p_1 vs p_3 (cross_reader)"]
            (d / EXPECTED).write_text(format_json(stale))
            err = check_principle_expected(d, p, result)
            self.assertIn('-   "raised_by": "tosafot"', err)
            self.assertIn('+   "raised_by": "stam"', err)
            self.assertIn('-   "rule": "inherited"', err)
            self.assertIn('+   "rule": "same_authority"', err)
            self.assertIn('-   "p_1 vs p_3 (cross_reader)"', err)
            self.assertIn('+   "p_1 vs p_2 (cross_reader)"', err)
            self.assertIn(f"If intentional, run: {UPDATE_EXPECTED}", err)

    def test_update_expected_cli_flag_writes_file(self):
        result = sample_result()
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            with mock.patch.object(ft, "analyse", return_value=(result, {"p1": d})):
                with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                    ft.main(["--no-write", "--update-expected"])
            self.assertEqual(read_json(d / EXPECTED), expected_snapshot(result["principles"][0], result))
            self.assertFalse((d / ft.REPORT).exists())


if __name__ == "__main__":
    unittest.main()
