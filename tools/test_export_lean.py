"""Tests for export_lean.py: the committed Lean files are fresh, and the claims they state are logic.json's.

Run from repo root: python3 -m unittest discover -s tools -p 'test_export_lean.py'
The tests never need Lean; `lake build` in lean/ checks the proofs.
"""
import contextlib
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import export_lean as el
import mapdata
from mapdata import DATA, principle_dirs


def lean_root(tmp):
    """Point the Lean output root (shared by mapdata and export_lean) at tmp."""
    stack = contextlib.ExitStack()
    for owner in (mapdata, el):
        stack.enter_context(mock.patch.object(owner, "LEAN", Path(tmp)))
    return stack


class Fresh(unittest.TestCase):
    def test_committed_files_match_a_fresh_export(self):
        for path, text in el.outputs(principle_dirs()).items():
            with self.subTest(path=path.name):
                self.assertTrue(path.is_file(), f"{path} missing: run {el.CMD}")
                self.assertEqual(path.read_text(), text, f"{path} stale: run {el.CMD}")

    def test_stale_lean(self):
        with tempfile.TemporaryDirectory() as tmp, lean_root(tmp):
            (Path(tmp) / el.PACKAGE).mkdir()
            self.assertEqual(len(el.stale_lean(DATA / "gorem_lemamon")), 1)
            el.lean_path("gorem_lemamon").write_text(el.export(DATA / "gorem_lemamon")[1])
            self.assertEqual(el.stale_lean(DATA / "gorem_lemamon"), [])

    def test_orphans(self):
        with tempfile.TemporaryDirectory() as tmp, lean_root(tmp):
            (Path(tmp) / el.PACKAGE).mkdir()
            for name in ("Core.lean", "Bereira.lean", "Gone.lean"):
                (Path(tmp) / el.PACKAGE / name).write_text("")
            self.assertEqual([p.name for p in el.orphans({el.lean_path("bereira"): ""})], ["Gone.lean"])


class Names(unittest.TestCase):
    def test_ident(self):
        self.assertEqual(el.ident("F", "r_hoshaya/plain #p_hoshaya_split"), "F_r_hoshaya_plain_p_hoshaya_split")
        self.assertEqual(el.ident("F", "r_yehuda/plain [one]"), "F_r_yehuda_plain_one")

    def test_module(self):
        self.assertEqual(el.module("ein_adam_motzi_devarav_levatala"), "EinAdamMotziDevaravLevatala")

    def test_name_clash_fails(self):
        ex = el.Export.__new__(el.Export)
        ex.names, ex.m = {"x"}, {"principle": {"id": "p"}}
        with self.assertRaises(SystemExit):
            ex.fresh("x")


class Claims(unittest.TestCase):
    """The headline results of the logic check appear as Lean theorems with the right data."""

    @classmethod
    def setUpClass(cls):
        cls.bereira = el.export(DATA / "bereira")[1]

    def test_rav_mesharshya_fill(self):
        ex = el.Export.__new__(el.Export)
        el.Export.__init__(ex, el.load_principle(DATA / "bereira"))
        fill = ex.fill({("eruv_conditional_sage", "hangs_on"): "own_choice", ("temple_chests", "hangs_on"): "own_choice"})
        self.assertIn(f"FitsIfFilled ctx F_r_yehuda_rav_mesharshya [0] {fill} :=", self.bereira)

    def test_hoshaya_fits_law_level_as_recorded_and_not_without_it(self):
        self.assertIn("FitsAsRecorded ctx F_r_hoshaya_plain_p_hoshaya_split [1] :=", self.bereira)
        self.assertIn("theorem F_r_hoshaya_plain_p_hoshaya_split_fits_law_level_without_law_level :", self.bereira)

    def test_yochanan_swap_conflicts(self):
        self.assertIn("theorem D_p_yochanan_barrel_ipuch_conflicts :\n    NoParts ctx D_p_yochanan_barrel_ipuch [1] "
                      "D_p_yochanan_barrel_ipuch_row D_p_yochanan_barrel_ipuch_rest :=", self.bereira)
        self.assertIn("(core := [(a_p_yochanan_barrel_ipuch, a_p_yochanan_ayo)])", self.bereira)

    def test_ein_adam_rambam_core(self):
        text = el.export(DATA / "ein_adam_motzi_devarav_levatala")[1]
        self.assertIn("theorem F_rambam_plain_no_fit :", text)
        self.assertIn("(core := [(a_p_rambam_self, a_p_rambam_impure)])", text)

    def test_every_claim_is_counted(self):
        for d in principle_dirs():
            with self.subTest(principle=d.name):
                ex = el.Export(el.load_principle(d)).run()
                counted = [int(n) for n in el.claim_counts(ex.claims).replace(",", "").split() if n.isdigit()]
                self.assertEqual(sum(counted), len(ex.claims))

if __name__ == "__main__":
    unittest.main()
