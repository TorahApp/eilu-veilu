"""Write the logic check's claims as Lean theorems, so `lake build` in lean/ certifies them independently.

Usage:
  python3 tools/export_lean.py            # write lean/EiluVeilu/<Principle>.lean and lean/EiluVeilu.lean
  python3 tools/export_lean.py --check    # exit 1 if a committed file differs from a fresh export

Each principle's file encodes its schema, its cases' recorded values and the atoms `tools/stance_logic.py` builds,
then states every claim logic.json makes, each proved by `decide +kernel` through the soundness theorems in
lean/EiluVeilu/Core.lean:
- each reading's smallest fitting feature sets: fits as recorded (no fill) or fits if filled (the fill given);
- that each is smallest: dropping any one feature leaves no completion that fits (a core certificate);
- each reading no completion fits (its core), or whose rows' conditions leave an unknown no value;
- for each `contradicts` link, how the features part its two ends, and the whole-reading fit of each end;
- for each dropped row put back, whether it conflicts with its reading.
Python stays the single source; Lean re-checks the result. A failing proof means the two disagree.
"""
import argparse
import re
import sys
from pathlib import Path

import stance_logic as sl
from mapdata import REPO, display_path, load_principle, principle_dirs

LEAN = REPO / "lean"
PACKAGE = "EiluVeilu"
CMD = "python3 tools/export_lean.py"
CHECK = "fits_of_check (by decide +kernel)"
FIT, SMALLEST, NO_FIT = "reading fits", "smallest: one feature fewer, no completion fits", "reading: no completion fits"
LINK, END, DROP = "link ends parted or not", "whole reading of a link end", "dropped row put back"


def module(principle_id):
    return "".join(w.capitalize() for w in principle_id.split("_"))


def lean_path(principle_id):
    return LEAN / PACKAGE / f"{module(principle_id)}.lean"


def ident(*parts):
    """A Lean identifier from ids and keys: anything outside [A-Za-z0-9_] becomes _."""
    return re.sub(r"_+", "_", re.sub(r"[^A-Za-z0-9_]", "_", "_".join(parts))).strip("_")


def lean_list(items, indent=None):
    if indent is None or not items:
        return "[" + ", ".join(items) + "]"
    pad = " " * indent
    return "[\n" + ",\n".join(pad + "  " + i for i in items) + "\n" + pad + "]"


class Export:
    """Names and Lean terms for one principle's atoms, cases and features."""

    def __init__(self, m):
        self.m, self.ctx, self.result = m, sl.context(m), sl.analyse(m)
        self.schema = self.ctx["schema"]
        self.feats = list(self.schema)
        self.cases = [c["id"] for c in m["cases"]]
        self.rows = [p["id"] for p in m["positions"]]
        self.atoms, self.lists, self.claims, self.names = {}, [], [], set()

    def fresh(self, name):
        if name in self.names:
            raise SystemExit(f"{self.m['principle']['id']}: two Lean names would both be {name}")
        self.names.add(name)
        return name

    # --- terms

    def feature_list(self, S):
        return lean_list([str(self.feats.index(g)) for g in S])

    def value(self, g, v):
        return self.schema[g].index(v)

    def atom(self, a):
        """The atom's Lean name, defining it on first use."""
        key = (a["row"], a["stance"] if a["split"] else None)
        if key not in self.atoms:
            name = self.fresh(ident("a", a["row"], *([a["stance"]] if a["split"] else [])))
            clause = [f"some {lean_list([str(self.value(g, v)) for v in sorted(a['region'][g], key=self.schema[g].index)])}"
                      if g in a["named"] else "none" for g in self.feats]
            self.atoms[key] = (self.rows.index(a["row"]), name,
                               f"/-- `{a['row']}` ({a['case']}, {a['stance']}{', a side of a split' if a['split'] else ''}) -/\n"
                               f"def {name} : Atom := ⟨{self.rows.index(a['row'])}, {self.cases.index(a['case'])}, "
                               f".{a['stance']}, {lean_list(clause)}⟩")
        return self.atoms[key][1]

    def atom_list(self, name, doc, atoms):
        name = self.fresh(name)
        self.lists.append(f"/-- {doc} -/\ndef {name} : List Atom :=\n  {lean_list([self.atom(a) for a in atoms])}")
        return name

    def fill(self, fill):
        """{(case, feature): value} as a Lean Fill."""
        return lean_list([f"(({self.cases.index(c)}, {self.feats.index(g)}), {self.value(g, v)})"
                          for (c, g), v in sorted(fill.items())])

    def fill_from_keys(self, keys):
        """logic.json's {'case.feature': value} back to {(case, feature): value}."""
        return {tuple(k.split(".", 1)): v for k, v in keys.items()}

    def core(self, pairs):
        return lean_list([f"({self.atom(a)}, {self.atom(b)})" for a, b in pairs])

    def claim(self, role, name, doc, statement, proof):
        self.claims.append((role, f"/-- {doc} -/\ntheorem {self.fresh(name)} :\n    {statement} :=\n  {proof}"))

    # --- claims

    def fits(self, role, name, L, S, fill, doc):
        if fill:
            self.claim(role, name, f"{doc} fits on {set_text(S)} if filled: {fill_doc(fill)}.",
                       f"FitsIfFilled ctx {L} {self.feature_list(S)} {self.fill(fill)}", CHECK)
        else:
            self.claim(role, name, f"{doc} fits on {set_text(S)} as recorded.",
                       f"FitsAsRecorded ctx {L} {self.feature_list(S)}", "fitsAsRecorded_of_check (by decide +kernel)")

    def empty(self, role, name, L, doc):
        self.claim(role, name, f"{doc}: the rows' conditions leave an unknown no value.", f"NoCompletion ctx {L}",
                   "noCompletion_of_empty (by decide +kernel)")

    def no_fit(self, role, name, L, S, space, pairs, label, doc, core=None):
        """No completion fits on S: by a core (stance_logic's, or found by its core()), or because the conditions
        leave an unknown no value."""
        if space["empty"]:
            self.empty(role, name, L, doc)
            return
        core = core or sl.core(pairs, S, space, label)
        self.claim(role, name, f"{doc}: no completion fits on {set_text(S)}. Core: {sl.core_text(core)}.",
                   f"NoCompletionFits ctx {L} {self.feature_list(S)}",
                   f"noFit_of_core (core := {self.core(core)}) (by decide +kernel)")

    def frame(self, f):
        L = self.atom_list(ident("F", f["key"]), f"Reading `{f['key']}`.", f["atoms"])
        pairs = f["pairs"]
        for s in f["minimal"]:
            tag = ident(L, "fits", *s["S"]) if s["S"] else ident(L, "fits_none")
            self.fits(FIT, tag, L, s["S"], s["fill"], f"`{f['key']}`")
            for g in s["S"]:
                rest = [h for h in s["S"] if h != g]
                self.no_fit(SMALLEST, ident(tag, "without", g), L, rest, f["space"], pairs, f["key"],
                            f"`{f['key']}` without {g}")
        if f["space"]["empty"] or f["core"]:
            self.no_fit(NO_FIT, ident(L, "no_fit"), L, self.feats, f["space"], pairs, f["key"], f"`{f['key']}`",
                        f["core"])

    def end_frame(self, lid, e, S):
        """The whole-reading fit of one end of a link on S, as logic.json reports it."""
        ranked = sl.end_fits(self.ctx, e, S)
        if not ranked:
            return
        status, best = ranked[0]
        if status == "no_fit":
            for i, (_, f) in enumerate(ranked):
                L = self.atom_list(ident("E", lid, e["id"], str(i)), f"`{f['key']}`, the reading of `{e['id']}`.",
                                   f["atoms"])
                self.no_fit(END, ident(L, "no_fit"), L, S, f["space"], sl.clash_pairs(f["atoms"]), f["key"],
                            f"`{f['key']}`")
            return
        L = self.atom_list(ident("E", lid, e["id"]), f"`{best['key']}`, the reading of `{e['id']}`.", best["atoms"])
        fill = sl.search(sl.clash_pairs(best["atoms"]), S, best["space"], best["key"]) if status != "fits" else {}
        self.fits(END, ident(L, "fits"), L, S, fill, f"`{best['key']}`")

    def link(self, link, a):
        sep = a.get("separation")
        if sep is None:
            return
        lid = ident("L", link["id"])
        ends = sl.link_ends(self.ctx, link)
        atoms, pairs, space = sl.link_atoms(self.ctx, link)
        A = self.atom_list(ident(lid, "from"), f"`{link['id']}`: the atoms of `{link['from']}`.", atoms[0])
        B = self.atom_list(ident(lid, "to"), f"`{link['id']}`: the atoms of `{link['to']}`.", atoms[1])
        sp, doc = f"({A} ++ {B})", f"`{link['id']}`"
        if sep in ("named", "unnamed"):
            for g in a["features"]:
                self.claim(LINK, ident(lid, "parted_by", g), f"{doc}: {g} alone parts every clash of the two ends.",
                           f"PartsAsRecorded ctx {sp} {self.feature_list([g])} {A} {B}",
                           "partsAsRecorded_of_check (by decide +kernel)")
        elif sep == "recorded":
            self.claim(LINK, ident(lid, "parted_as_recorded"), f"{doc}: {set_text(a['features'])} part every clash.",
                       f"PartsAsRecorded ctx {sp} {self.feature_list(a['features'])} {A} {B}",
                       "partsAsRecorded_of_check (by decide +kernel)")
        elif sep == "if_filled":
            fill = self.fill_from_keys(a["fills"])
            self.claim(LINK, ident(lid, "parted_if_filled"), f"{doc}: the schema parts every clash if filled: "
                       f"{fill_doc(fill)}.", f"PartsIfFilled ctx {sp} {self.feature_list(self.feats)} "
                       f"{self.fill(fill)} {A} {B}", "parts_of_check (by decide +kernel)")
        elif sep in ("outside_schema", "conditions_conflict"):
            self.no_fit(LINK, ident(lid, "no_fit"), sp, self.feats, space, pairs, link["id"], doc)
        elif sep == "no_clash":
            self.claim(LINK, ident(lid, "no_clash"), f"{doc}: the two ends do not clash as stances.",
                       f"∀ a ∈ {A}, ∀ b ∈ {B}, a.stance = b.stance", "by decide +kernel")
        for e in ends if "frames" in a else []:
            self.end_frame(link["id"], e, a["features"])

    def drop(self, d):
        f = next(f for f in sl.end_frames(self.ctx, self.ctx["pos"][d["row"]]) if f["key"] == d["frame"])
        D = ident("D", d["row"])
        L = self.atom_list(D, f"`{f['key']}` with `{d['row']}` put back.", f["atoms"])
        mine = [a for a in f["atoms"] if a["row"] == d["row"]]
        R = self.atom_list(ident(D, "row"), f"The atoms of `{d['row']}`.", mine)
        O = self.atom_list(ident(D, "rest"), f"The other atoms of `{f['key']}`.",
                           [a for a in f["atoms"] if a["row"] != d["row"]])
        doc = f"`{d['row']}` put back into `{f['key']}`"
        if d["kind"] == "conflicts" and f["space"]["empty"]:
            self.empty(DROP, ident(D, "conflicts"), L, doc)
            return
        if d["kind"] == "conflicts":
            self.claim(DROP, ident(D, "conflicts"), f"{doc}: under every completion it meets a row it clashes with on "
                       f"all of {set_text(d['S'])}. Core: {sl.core_text(d['core'])}.",
                       f"NoParts ctx {L} {self.feature_list(d['S'])} {R} {O}",
                       f"noParts_of_core (core := {self.core(d['core'])}) (by decide +kernel)")
            return
        S = self.feature_list(d["S"])
        if d["fill"]:
            self.claim(DROP, ident(D, "parted_if_filled"), f"{doc}: {set_text(d['S'])} part it from every row it clashes "
                       f"with if filled: {fill_doc(d['fill'])}.", f"PartsIfFilled ctx {L} {S} {self.fill(d['fill'])} {R} {O}",
                       "parts_of_check (by decide +kernel)")
        else:
            self.claim(DROP, ident(D, "parted_as_recorded"), f"{doc}: {set_text(d['S'])} part it from every row it clashes "
                       "with.", f"PartsAsRecorded ctx {L} {S} {R} {O}", "partsAsRecorded_of_check (by decide +kernel)")

    def run(self):
        for f in self.result["frames"]:
            self.frame(f)
        links = {l["id"]: l for l in self.m["links"]}
        for lid, a in self.result["contradicts"].items():
            self.link(links[lid], a)
        for d in self.result["drops"]:
            self.drop(d)
        return self

    # --- the file

    def header(self):
        feats = "; ".join(f"{i} {g} ({', '.join(f'{j} {v}' for j, v in enumerate(vs))})"
                          for i, (g, vs) in enumerate(self.schema.items())) or "none"
        known = [lean_list(["none" if g not in self.ctx["features"][c] else
                            f"some {self.value(g, self.ctx['features'][c][g])}" for g in self.feats])
                 + f"  -- {i} {c}" for i, c in enumerate(self.cases)]
        known = [k.replace("  --", ",  --", 1) if i < len(known) - 1 else k for i, k in enumerate(known)]
        return (f"/-- Features: {feats}. Cases in order, with their recorded values. -/\n"
                f"def ctx : Ctx where\n  doms := {lean_list([str(len(v)) for v in self.schema.values()])}\n"
                f"  known := [\n" + "\n".join("    " + k for k in known) + "\n  ]")

    def text(self):
        pid = self.m["principle"]["id"]
        counts = claim_counts(self.claims)
        atoms = [d for _, _, d in sorted(self.atoms.values())]
        intro = (f"/-!\n# {pid}\n\nGenerated by `{CMD}` from `docs/data/{pid}`; do not edit by hand.\n\n"
                 "Every theorem restates a claim of `tools/stance_logic.py` (logic.json) and proves it by `decide +kernel`\n"
                 "through the soundness theorems in `EiluVeilu.Core`. They certify the computation over the data as\n"
                 "encoded here, not the readings, the stances or the case values.\n\n"
                 f"Claims: {counts}.\n-/")
        parts = [f"import {PACKAGE}.Core", "", intro, "", f"namespace {PACKAGE}.{module(pid)}", f"open {PACKAGE}", "",
                 self.header(), "", "/-! ## Atoms -/", "", "\n\n".join(atoms), "", "/-! ## Readings and ends -/", "",
                 "\n\n".join(self.lists), "", "/-! ## Claims -/", "", "\n\n".join(t for _, t in self.claims), "",
                 f"end {PACKAGE}.{module(pid)}", ""]
        return "\n".join(parts)


def set_text(S):
    return "{" + ", ".join(S) + "}"


def fill_doc(fill):
    return ", ".join(f"{c}.{g} = {v}" for (c, g), v in sorted(fill.items()))


ROLES = (FIT, SMALLEST, NO_FIT, LINK, END, DROP)


def claim_counts(claims):
    """How many claims of each role."""
    return ", ".join(f"{role} {n}" for role in ROLES if (n := sum(1 for r, _ in claims if r == role))) or "none"


def export(principle_dir):
    """(principle id, the text of its Lean file)."""
    ex = Export(load_principle(principle_dir)).run()
    return ex.m["principle"]["id"], ex.text()


def root_text(ids):
    return "\n".join([f"import {PACKAGE}.Core", *(f"import {PACKAGE}.{module(i)}" for i in ids)]) + "\n"


def outputs(dirs):
    """{path: text} for every generated file."""
    out = dict(export(d) for d in dirs)
    return {lean_path(i): t for i, t in out.items()} | {LEAN / f"{PACKAGE}.lean": root_text(out)}


def orphans(paths):
    """Generated Lean files no principle writes any more."""
    return sorted(p for p in (LEAN / PACKAGE).glob("*.lean") if p not in paths and p.name != "Core.lean")


def stale_lean(principle_dir):
    """The principle's Lean file exists and matches a fresh export, as stale_outputs checks logic.json."""
    pid, text = export(principle_dir)
    path = lean_path(pid)
    if path.is_file() and path.read_text() == text:
        return []
    return [f"{display_path(path)}: missing or stale (run {CMD})"]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="exit 1 if a committed file is stale; write nothing")
    args = ap.parse_args(argv)
    out = outputs(principle_dirs())
    stale = [f"{display_path(p)}: no principle writes it" for p in orphans(out)]
    for path, text in out.items():
        if args.check:
            stale += [] if path.is_file() and path.read_text() == text else [f"{display_path(path)}: stale"]
        else:
            path.write_text(text)
            print(f"wrote {display_path(path)}", file=sys.stderr)
    if stale:
        print("\n".join(stale + [f"run {CMD}"]))
        sys.exit(1)


if __name__ == "__main__":
    main()
