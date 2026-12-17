"""Check whether each reading of an authority can be one rule written in the principle's case features.

Usage:
  python3 tools/stance_logic.py                        # every principle; writes docs/data/<p>/logic.md and logic.json
  python3 tools/stance_logic.py docs/data/bereira      # these principle dirs only
  python3 tools/stance_logic.py --no-write             # summary to stdout only
  python3 tools/stance_logic.py --json                 # the full result as JSON on stdout
  python3 tools/stance_logic.py docs/data/bereira --frame r_yehuda/rav_mesharshya   # one frame in detail
  python3 tools/stance_logic.py docs/data/bereira --set temple_chests.hangs_on=own_choice  # a scenario; writes nothing
  python3 tools/stance_logic.py docs/data/bereira --possible   # also use rows the text only raises (a scenario)

Model. A frame is one reading of one authority: his own words and the anonymous Gemara's (`plain`), or one named
reader's rows over the plain rows of the cases that reader does not cover, on at most one branch. A higher row (the
reader's over the plain, a branch's over the unbranched) replaces a lower row of its case when it covers the lower
row's sub-situation: the higher row has no condition, or the lower row has none, or both have the same condition
text. (`tools/find_tensions.py`'s shadow rule replaces the whole case; this one keeps a plain row about another
sub-situation, such as a courtyard after division.) Two alternative readings in one frame whose stances differ
become two frames.

Each live yesh, ein or safek row is an atom: a stance over a region. On a feature the row's structured condition
names, the region is the values it lists; on any other feature it is the case's recorded value, or the case's
unrecorded value (an unknown). A structured split gives one atom per side, and its two sides clash with each other
like any two rows; a plain-text split cannot be placed. A teiku safek, a not_this_principle row and a dropped row add
no atom; a row the text only raises (certainty: possible) is left out unless --possible is given, and every result
then says it is a scenario.

An unknown (case, feature) value can take only the values its case's own rows allow: inside every `when` of that
case that names the feature, and on some side of each split of that case that names it. For a feature set S, the
frame fits when one assignment of allowed values to the unknowns, shared by every row (a fill), makes every two
clashing atoms differ on some feature in S: then some stance rule that reads only the S features agrees with every
row. Three claims are kept apart:
- no completion fits: under every fill, some atoms clash with no S feature between them. The certificate is a set
  of clashing pairs (a core) that no fill separates together; it has two rows only when no fill can part them;
- fits as recorded: the recorded values and conditions alone separate every clash (no fill);
- fits if filled: one fill, with the fewest assigned values, makes it fit. Other fills may work too.
"fills" counts the unknown (case, feature) values the fill assigns. The search is exhaustive, so the count is a true
minimum; it fails hard if it exceeds NODE_BUDGET nodes.

Nothing here is a claim about the Gemara. A proposed distinction or a fill is a question to check against the text.
"""
import argparse
import json
import sys
from itertools import combinations, product
from pathlib import Path

from mapdata import (BASE_READERS, DROPPED, branch_clash, clauses, condition_text, display_path, format_json,
                     gemara_doubt, live, load_principle, principle_dirs, stances_clash)
from render_md import plural, reader, row_label

LOGIC_MD, LOGIC_JSON = "logic.md", "logic.json"
PLAIN = "plain"
VALUED = {"yesh", "ein", "safek"}
UNRESOLVED = {"teyuvta", "open", "teiku"}
YES, MAYBE, NO = "yes", "maybe", "no"
NODE_BUDGET = 1_000_000
FILL_QUEUE_TOP = 10
FIT_ORDER = ("fits", "fits_if_filled", "no_fit")


# --- atoms and separation ----------------------------------------------

def region(clause, known, schema):
    """{feature: frozenset of values, or None for the case's unrecorded value}."""
    return {g: frozenset(clause[g]) if g in clause else frozenset({known[g]}) if g in known else None for g in schema}


def make_atom(row, stance, clause, known, schema, split):
    return {"row": row["id"], "case": row["case"], "stance": stance, "split": split, "named": sorted(clause),
            "known": dict(known), "open": [g for g in schema if g not in known],
            "region": region(clause, known, schema)}


def row_atoms(row, known, schema):
    """The row's atoms, or None for a split whose condition is plain text (it cannot be placed)."""
    sides = clauses(row)
    if row["stance"] != "split":
        return [make_atom(row, row["stance"], sides.get("when", {}), known, schema, False)]
    return [make_atom(row, s, sides[s], known, schema, True) for s in ("yesh", "ein")] if sides else None


def consistent(a, g):
    """The atom's other named features allow its case's recorded values: its clause can be where the case falls."""
    return all(a["known"][h] in a["region"][h] for h in a["named"] if h != g and h in a["known"])


def space(atoms, schema):
    """{"schema", "allowed": {(case, feature): values}, "empty": {(case, feature): rows}}: what each unknown may be,
    by its case's own rows. A row restricts its case's unknown only through clauses whose other named features agree
    with the case's recorded values (a split: the union of such sides). "empty" holds unknowns that no value can
    satisfy: those rows' conditions exclude each other, and no fill fits."""
    by_row, allowed, by = {}, {}, {}
    for a in atoms:
        by_row.setdefault(a["row"], []).append(a)
    for rid, sides in by_row.items():
        for g in sides[0]["open"]:
            fit = [a for a in sides if consistent(a, g)]
            if any(g in a["named"] for a in fit):
                key = (sides[0]["case"], g)
                ok = frozenset().union(*(a["region"][g] if g in a["named"] else schema[g] for a in fit))
                allowed[key] = allowed.get(key, frozenset(schema[g])) & ok
                by.setdefault(key, []).append(rid)
    return {"schema": schema, "allowed": allowed, "empty": {k: by[k] for k, v in sorted(allowed.items()) if not v}}


def values(a, g, sp, fill):
    """(the values a may take on g, whether they are settled): its region, a filled value, or the allowed values."""
    if a["region"][g] is not None:
        return a["region"][g], True
    v = fill.get((a["case"], g))
    return (frozenset({v}), True) if v else (sp["allowed"].get((a["case"], g), frozenset(sp["schema"][g])), False)


def sep_g(a, b, g, sp, fill):
    """yes: a and b differ on g under every fill; no: they meet on g under every fill; maybe: some fill parts them.
    Two rows (not splits) of one case meet on every feature: both speak of that one case."""
    if a["case"] == b["case"] and not (a["split"] or b["split"]):
        return NO
    (x, kx), (y, ky) = values(a, g, sp, fill), values(b, g, sp, fill)
    if x.isdisjoint(y):
        return YES
    if (kx and ky) or (not kx and not ky and a["case"] == b["case"]):
        return NO
    if (not kx and ky and x <= y) or (kx and not ky and y <= x) or (len(x) == len(y) == 1):
        return NO
    return MAYBE


def sep(pair, S, sp, fill):
    seps = {sep_g(*pair, g, sp, fill) for g in S}
    return YES if YES in seps else MAYBE if MAYBE in seps else NO


def options(pair, g, sp, fill):
    """The smallest additions to fill that make the pair differ on g."""
    a, b = pair
    if sep_g(a, b, g, sp, fill) != MAYBE:
        return []
    (x, kx), (y, ky) = values(a, g, sp, fill), values(b, g, sp, fill)
    if not (kx or ky):
        ones = [{(a["case"], g): v} for v in sorted(x - y)] + [{(b["case"], g): w} for w in sorted(y - x)]
        both = x & y
        return ones + [{(a["case"], g): v, (b["case"], g): w} for v in sorted(both) for w in sorted(both) if v != w]
    slot, own, other = (a, x, y) if not kx else (b, y, x)
    return [{(slot["case"], g): v} for v in sorted(own - other)]


def clash_pairs(atoms, others=None):
    """Pairs of distinct atoms whose stances clash: within atoms, or atoms against others. The two sides of one split
    are such a pair."""
    pairs = combinations(atoms, 2) if others is None else product(atoms, others)
    return [(a, b) for a, b in pairs if a is not b and stances_clash(a["stance"], b["stance"])]


def search(pairs, S, sp, label, budget=NODE_BUDGET):
    """The fill with the fewest assigned values under which S separates every pair, or None if no fill does (always
    None when some unknown has no allowed value)."""
    if sp["empty"]:
        return None
    best, nodes = [None], [0]

    def visit(fill):
        nodes[0] += 1
        if nodes[0] > budget:
            raise SystemExit(f"{label}: the fill search for {sorted(S)} exceeded {budget} nodes")
        seps = [(p, sep(p, S, sp, fill)) for p in pairs]
        if any(s == NO for _, s in seps):
            return
        undecided = [p for p, s in seps if s == MAYBE]
        if best[0] is not None and len(fill) + bool(undecided) >= len(best[0]):
            return
        if not undecided:
            best[0] = dict(fill)
            return
        for opt in min(([o for g in S for o in options(p, g, sp, fill)] for p in undecided), key=len):
            visit(fill | opt)

    visit({})
    return best[0]


def core(pairs, S, sp, label):
    """A set of pairs that no fill separates together, none of which can be dropped: one pair that S never separates,
    or a minimal unsatisfiable subset found by deletion."""
    if sp["empty"]:
        return []
    never = next((p for p in pairs if sep(p, S, sp, {}) == NO), None)
    if never:
        return [never]
    keep = list(pairs)
    for p in pairs:
        rest = [q for q in keep if q is not p]
        if search(rest, S, sp, label) is None:
            keep = rest
    return keep


def fit_status(pairs, S, sp, label):
    fill = search(pairs, S, sp, label)
    return "no_fit" if fill is None else "fits_if_filled" if fill else "fits"


def fill_keys(fill):
    return {f"{c}.{g}": v for (c, g), v in sorted(fill.items())}


# --- frames --------------------------------------------------------------

def covers(upper, lower):
    """upper stands in for lower: same case, and upper has no condition, lower has none, or both have the same text."""
    return upper["case"] == lower["case"] and (condition_text(upper) is None
                                               or condition_text(lower) in (None, condition_text(upper)))


def stack(layers):
    """Rows from the top layer down; a row stands unless a row of a higher layer covers it."""
    out = []
    for layer in reversed(layers):
        out += [r for r in layer if not any(covers(u, r) for u in out)]
    return out


def reader_of(row):
    return PLAIN if row["according_to"] in BASE_READERS else row["according_to"]


def counted(row, possible):
    """Not a row the text only raises, unless the scenario asks for those."""
    return possible or row.get("certainty") != "possible"


def usable(row, possible):
    return live(row) and counted(row, possible)


def layers(rows, reader, branch):
    """Plain rows, then the plain rows of the branch, then the reader's, then the reader's on the branch."""
    order = [PLAIN] if reader == PLAIN else [PLAIN, reader]
    return [[r for r in rows if reader_of(r) == who and r.get("branch") == b] for who in order
            for b in dict.fromkeys((None, branch))]


def alternatives(m, rows):
    """Groups of a frame's rows that live alternative_reading links join and whose stances differ: one holds."""
    ids = {r["id"]: r for r in rows}
    groups = []
    for l in m["links"]:
        a, b = ids.get(l["from"]), ids.get(l["to"])
        if l["type"] == "alternative_reading" and live(l) and a and b and a["stance"] != b["stance"]:
            joined = [g for g in groups if g & {a["id"], b["id"]}]
            groups = [g for g in groups if g not in joined] + [set().union({a["id"], b["id"]}, *joined)]
    return [sorted(g) for g in groups]


def frame_key(authority, reader, branch, kept=()):
    return f"{authority}/{reader}" + (f" [{branch}]" if branch else "") + "".join(f" #{k}" for k in kept)


def make_frame(ctx, authority, reader, branch, rows, kept=()):
    schema, features = ctx["schema"], ctx["features"]
    atoms, unplaced = [], []
    for r in rows:
        if r["stance"] in VALUED | {"split"} and not gemara_doubt(r):
            found = row_atoms(r, features.get(r["case"], {}), schema)
            atoms += found or []
            unplaced += [] if found else [r["id"]]
    named = [g for g in schema if any(g in c for r in rows for c in clauses(r).values())]
    return {"key": frame_key(authority, reader, branch, kept), "authority": authority, "reader": reader,
            "branch": branch, "kept": list(kept), "rows": [r["id"] for r in rows], "atoms": atoms,
            "unplaced": unplaced, "declared": named, "space": space(atoms, schema)}


def variants(ctx, authority, reader, branch, rows):
    """One frame per choice among alternative readings (a single frame when there are none)."""
    groups = alternatives(ctx["m"], rows)
    out = []
    for kept in product(*groups) if groups else [()]:
        dropped = {i for g in groups for i in g} - set(kept)
        out.append(make_frame(ctx, authority, reader, branch, [r for r in rows if r["id"] not in dropped], kept))
    return out


def reading_frames(ctx, authority, reader, branch, top=()):
    rows = [r for r in ctx["by_authority"][authority] if usable(r, ctx["possible"])]
    return variants(ctx, authority, reader, branch, stack(layers(rows, reader, branch) + [list(top)]))


def reading_branches(ctx, authority, reader, extra=()):
    """The branches a reading's frames take: those of its usable rows (and extra), or [None] when it has none."""
    rows = [r for r in ctx["by_authority"][authority] if usable(r, ctx["possible"])] + list(extra)
    return sorted({r["branch"] for r in rows if reader_of(r) in {PLAIN, reader} and r.get("branch")}) or [None]


def frames(ctx, authority):
    readers = {reader_of(r) for r in ctx["by_authority"][authority] if usable(r, ctx["possible"])} - {PLAIN}
    return [f for reader in [PLAIN, *sorted(readers)] for branch in reading_branches(ctx, authority, reader)
            for f in reading_frames(ctx, authority, reader, branch)]


def end_frames(ctx, row):
    """The frames of row's reading that hold row (put back on top when it is dropped): its own branch if it has one,
    else every branch the reading takes."""
    top = [] if usable(row, ctx["possible"]) else [row]
    who = reader_of(row)
    branches = [row["branch"]] if row.get("branch") else reading_branches(ctx, row["authority"], who, top)
    found = [f for b in branches for f in reading_frames(ctx, row["authority"], who, b, top=top)]
    return [f for f in found if row["id"] in f["rows"]]


# --- fitting a frame ------------------------------------------------------

def degenerate(atoms, S, sp, fill):
    """Every atom is placed on every S feature, and every value combination the rows reach holds rows of one case
    only, across three or more cases: the fit relabels cases rather than grouping them."""
    placed = [[values(a, g, sp, fill) for g in S] for a in atoms]
    if not S or len({a["case"] for a in atoms}) < 3 or not all(k for vs in placed for _, k in vs):
        return False
    cells = {}
    for a, vs in zip(atoms, placed):
        for cell in product(*(v for v, _ in vs)):
            cells.setdefault(cell, set()).add(a["case"])
    return bool(cells) and all(len(c) == 1 for c in cells.values())


def minimal_sets(ctx, frame, pairs):
    """Feature sets that fit (by some fill) and have no fitting proper subset; those inside the frame's named
    features first, then by fewest fills, then fewest features."""
    schema, sp, found = ctx["schema"], frame["space"], []
    for k in range(len(schema) + 1):
        for S in combinations(schema, k):
            if any(set(f["S"]) <= set(S) for f in found):
                continue
            fill = search(pairs, S, sp, frame["key"])
            if fill is not None:
                found.append({"S": list(S), "fill": fill, "degenerate": degenerate(frame["atoms"], S, sp, fill)})
    named = set(frame["declared"])
    return sorted(found, key=lambda f: (not set(f["S"]) <= named or not named, len(f["fill"]), len(f["S"])))


def fit_frame(ctx, frame):
    pairs, sp = clash_pairs(frame["atoms"]), frame["space"]
    if sp["empty"]:
        return frame | {"pairs": pairs, "minimal": [], "core": [], "declared_fill": None}
    sets = minimal_sets(ctx, frame, pairs) if pairs else [{"S": [], "fill": {}, "degenerate": False}]
    stuck = core(pairs, list(ctx["schema"]), sp, frame["key"]) if pairs and not sets else []
    declared = search(pairs, frame["declared"], sp, frame["key"]) if pairs else {}
    return frame | {"pairs": pairs, "minimal": sets, "core": stuck, "declared_fill": declared}


# --- dropped rows, reinstated ---------------------------------------------

def reinstated(ctx, d):
    """Put a dropped row back in its reading and check it against the rows there, under the features that reading
    names (with the row's own), or under the whole schema when it names none. A counterfactual test, not the
    Gemara's hava amina."""
    out = []
    for frame in end_frames(ctx, d):
        mine = [a for a in frame["atoms"] if a["row"] == d["id"]]
        pairs = clash_pairs(mine, [a for a in frame["atoms"] if a["row"] != d["id"]])
        S, sp = frame["declared"] or list(ctx["schema"]), frame["space"]
        fill = search(pairs, S, sp, frame["key"])
        kind = "conflicts" if fill is None else "conflicts_unless_filled" if fill else "no_conflict"
        out.append({"row": d["id"], "frame": frame["key"], "kind": kind, "S": S,
                    "on": "named" if frame["declared"] else "schema", "fill": fill or {},
                    "core": core(pairs, S, sp, frame["key"]) if fill is None else []})
    return min(out, key=lambda r: ["conflicts", "conflicts_unless_filled", "no_conflict"].index(r["kind"]))


def placeable(row):
    return row["stance"] in VALUED | {"split"} and row_atoms(row, {}, {}) is not None


def drops(ctx):
    return [reinstated(ctx, d) for d in ctx["m"]["positions"]
            if d.get("status") in DROPPED and counted(d, ctx["possible"]) and placeable(d)]


def against(d):
    return sorted(set(pair_ids(d["core"])) - {d["row"]})


def drop_entry(d):
    return {"kind": d["kind"], "on": d["on"], "against": against(d)} | \
        ({"fills": sorted(fill_keys(d["fill"]))} if d["fill"] else {})


# --- contradicts links -----------------------------------------------------

def shadowing(ctx, link, end):
    """A usable row of a named reader (who raised the kashya, or whose reading an end is) that covers this end, with
    another stance: in that reading the end does not stand."""
    readers = {link.get("raised_by"), *(ctx["pos"][link[k]]["according_to"] for k in ("from", "to"))}
    readers -= BASE_READERS | {None}
    return next((r for r in ctx["by_authority"][end["authority"]] if r["according_to"] in readers
                 and usable(r, ctx["possible"]) and r["id"] not in {link["from"], link["to"]} and covers(r, end)
                 and r["stance"] != end["stance"] and not branch_clash(r, end)), None)


def named_in_readings(ctx, ends):
    return {g for e in ends for f in end_frames(ctx, e) for g in f["declared"]} | \
        {g for e in ends for c in clauses(e).values() for g in c}


def end_fits(ctx, e, S):
    """(fit status under S, frame) for each frame of e's reading, best first."""
    found = [(fit_status(clash_pairs(f["atoms"]), S, f["space"], f["key"]), f) for f in end_frames(ctx, e)]
    return sorted(found, key=lambda sf: FIT_ORDER.index(sf[0]))


def whole_frames(ctx, ends, S):
    """For each end, whether S also fits the whole of its reading (the best of its frames)."""
    return {e["id"]: (end_fits(ctx, e, S) or [("no_frame", None)])[0][0] for e in ends}


def parted_by(pairs, feats, sp):
    """What parts the pairs on feats: recorded case values, the rows' structured conditions (a when over an
    unrecorded value, or the limit the case's rows put on it), or both."""
    used = {"values" if g in x["known"] else "conditions"
            for a, b in pairs for g in feats if sep_g(a, b, g, sp, {}) == YES for x in (a, b)}
    return "_and_".join(sorted(used, reverse=True))


def separation(ctx, link, ends, pairs, sp):
    """How the case features part the two ends: one feature that parts every clash (named in their readings or not),
    several together, a fill that would, or nothing in the schema."""
    schema = ctx["schema"]
    if sp["empty"]:
        return {"separation": "conditions_conflict"}
    parting = [g for g in schema if all(sep_g(*p, g, sp, {}) == YES for p in pairs)]
    if parting:
        hits = [g for g in parting if g in named_in_readings(ctx, ends)]
        feats = hits or parting
        return {"separation": "named" if hits else "unnamed", "features": feats, "by": parted_by(pairs, feats, sp),
                "frames": whole_frames(ctx, ends, feats)}
    fill = search(pairs, list(schema), sp, link["id"])
    if fill is None:
        return {"separation": "outside_schema"}
    if not fill:
        feats = [g for g in schema if any(sep_g(*p, g, sp, {}) == YES for p in pairs)]
        return {"separation": "recorded", "features": feats, "by": parted_by(pairs, feats, sp),
                "frames": whole_frames(ctx, ends, feats)}
    return {"separation": "if_filled", "fills": fill_keys(fill)}


def link_ends(ctx, link):
    return [ctx["pos"][link["from"]], ctx["pos"][link["to"]]]


def link_atoms(ctx, link):
    """Each end's atoms (None for a plain-text split), their clashing pairs and their space."""
    atoms = [row_atoms(e, ctx["features"].get(e["case"], {}), ctx["schema"]) for e in link_ends(ctx, link)]
    if None in atoms:
        return atoms, None, None
    return atoms, clash_pairs(atoms[0], atoms[1]), space(atoms[0] + atoms[1], ctx["schema"])


def audit_link(ctx, link):
    """The recorded answer's kind, then how the features part the two ends (never a claim that the answer uses it)."""
    ends = link_ends(ctx, link)
    flags = {"possible": True} if any(e.get("certainty") == "possible" for e in ends) else {}
    if any(e["stance"] == "not_this_principle" for e in ends):
        return {"kind": "not_a_stance_clash"} | flags
    atoms, pairs, sp = link_atoms(ctx, link)
    if pairs is None:
        return {"kind": "unchecked"} | flags
    found = separation(ctx, link, ends, pairs, sp) if pairs else {"separation": "no_clash"}
    dropped = next((e for e in ends if not live(e)), None)
    if dropped:
        back = reinstated(ctx, dropped)
        swap = any(l["type"] == "reverses_attribution" and dropped["id"] in (l["from"], l["to"])
                   for l in ctx["m"]["links"])
        return {"kind": "dropped_end", "row": dropped["id"]} | ({"via": "swap"} if swap else {}) | found | flags | \
            {"reinstated": drop_entry(back)}
    if link["resolution"]["outcome"] in UNRESOLVED:
        return {"kind": "unresolved"} | found | flags
    shadow = next((s for s in (shadowing(ctx, link, e) for e in ends) if s), None)
    if shadow:
        return {"kind": "reader_shadow", "row": shadow["id"]} | found | flags
    return {"kind": "answered"} | found | flags


# --- a principle -----------------------------------------------------------

def context(m, possible=False):
    by_authority = {}
    for p in m["positions"]:
        by_authority.setdefault(p["authority"], []).append(p)
    return {"m": m, "schema": m["principle"].get("feature_schema", {}), "possible": possible,
            "features": {c["id"]: c.get("features", {}) for c in m["cases"]}, "by_authority": by_authority,
            "pos": {p["id"]: p for p in m["positions"]}, "names": {a["id"]: a["name"] for a in m["authorities"]}}


def fill_queue(result):
    """(case.feature, value) -> what needs it: the first-ranked set's fill per frame, and the fills of links whose
    two ends both stand (a dropped end's link asks nothing of the cases)."""
    need = {}
    for f in result["frames"]:
        first = f["minimal"][0] if f["pairs"] and f["minimal"] else None
        for k, v in fill_keys(first["fill"] if first else {}).items():
            need.setdefault((k, v), []).append(f["key"])
    for lid, a in result["contradicts"].items():
        for k, v in (a.get("fills", {}) if a["kind"] != "dropped_end" else {}).items():
            need.setdefault((k, v), []).append(lid)
    ranked = sorted(need.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    return [{"slot": k, "value": v, "needed_by": by} for (k, v), by in ranked]


def analyse(m, possible=False):
    ctx = context(m, possible)
    frames_ = [fit_frame(ctx, f) for a in sorted(ctx["by_authority"]) for f in frames(ctx, a)]
    result = {"principle": m["principle"]["id"], "schema": ctx["schema"], "possible": possible,
              "frames": [f for f in frames_ if f["atoms"]],
              "contradicts": {l["id"]: audit_link(ctx, l) for l in sorted(m["links"], key=lambda l: l["id"])
                              if l["type"] == "contradicts"},
              "drops": sorted(drops(ctx), key=lambda d: d["row"]),
              "left_out": [p["id"] for p in m["positions"] if not counted(p, possible)]}
    return result | {"fill_queue": fill_queue(result)}


def pair_ids(pairs):
    return sorted({a["row"] for p in pairs for a in p})


def beyond_schema(result):
    return [f for f in result["frames"] if result["schema"] and (f["core"] or f["space"]["empty"])]


def beyond_ids(f):
    return pair_ids(f["core"]) or sorted({r for rows in f["space"]["empty"].values() for r in rows})


def set_text(f):
    return "{" + ", ".join(f["S"]) + "}" + f": {len(f['fill'])} fills" + (" (degenerate)" if f["degenerate"] else "")


def link_entry(a):
    return {k: v for k, v in a.items() if k != "fills"} | ({"fills": sorted(a["fills"])} if "fills" in a else {})


def snapshot(m):
    """Stable ids and small values for expected.json; fill values stay in logic.md (another fill may tie)."""
    r = analyse(m)
    slots = list(dict.fromkeys(q["slot"] for q in r["fill_queue"]))
    return {
        "beyond_schema": [f"{f['key']}: {', '.join(beyond_ids(f))}" for f in beyond_schema(r)],
        "contradicts": {k: link_entry(a) for k, a in r["contradicts"].items()},
        "drops": {d["row"]: drop_entry(d) for d in r["drops"] if d["kind"] != "no_conflict"},
        "fill_queue_top": slots[:FILL_QUEUE_TOP],
        "frames": {f["key"]: [set_text(s) for s in f["minimal"]] for f in r["frames"] if f["pairs"]},
    }


def to_json(result):
    """The result without atoms' internals, for logic.json and --json."""
    def frame(f):
        return {"authority": f["authority"], "reader": f["reader"], "branch": f["branch"], "kept": f["kept"],
                "declared": f["declared"], "rows": sorted({a["row"] for a in f["atoms"]}), "unplaced": f["unplaced"],
                "clashing_pairs": [[a["row"], b["row"]] for a, b in f["pairs"]],
                "minimal": [{"S": s["S"], "fill": fill_keys(s["fill"]), "degenerate": s["degenerate"]}
                            for s in f["minimal"]],
                "core": [[a["row"], b["row"]] for a, b in f["core"]]}
    drops_ = [{k: d[k] for k in ("row", "frame", "kind", "S", "on")} | {"fill": fill_keys(d["fill"]),
              "core": [[a["row"], b["row"]] for a, b in d["core"]]} for d in result["drops"]]
    return {"principle": result["principle"], "schema": result["schema"], "possible": result["possible"],
            "left_out": result["left_out"], "frames": {f["key"]: frame(f) for f in result["frames"]},
            "contradicts": result["contradicts"], "drops": drops_, "fill_queue": result["fill_queue"]}


# --- logic.md ------------------------------------------------------------------

INTRO = """A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading."""


def condition_note(row):
    sides = clauses(row)
    where = lambda c: ", ".join(f"{g} is {'/'.join(v)}" for g, v in c.items())
    if row["stance"] == "split" and sides:
        return " [" + "; ".join(f"{side} where {where(c)}" for side, c in sides.items()) + "]"
    if sides:
        return f" [where {where(sides['when'])}]"
    cond = condition_text(row)
    return f" [plain-text condition, not read: '{cond}']" if cond else ""


def inferred(ctx, ids):
    return [i for i in ids if ctx["pos"][i].get("evidence") == "llm_inferred"]


def row_text(ctx, rid):
    row = ctx["pos"][rid]
    notes = [n for n, on in (("model-inferred", inferred(ctx, [rid])), ("possible", row.get("certainty") == "possible"))
             if on]
    return row_label(row, ctx["names"]) + (f" *({', '.join(notes)})*" if notes else "") + condition_note(row)


def refs_text(ctx, ids, extra=()):
    refs = list(dict.fromkeys([*extra, *(r for i in ids for r in ctx["pos"][i]["refs"])]))
    return "Sources: " + "; ".join(refs) + "."


def commits(ctx, f):
    """The frame's reader has a row of his own on its branch (not just the checker's pairing)."""
    return f["reader"] == PLAIN or any(reader_of(r) == f["reader"] and r.get("branch") == f["branch"]
                                       and usable(r, ctx["possible"]) for r in ctx["by_authority"][f["authority"]])


def frame_title(ctx, f):
    who = ctx["names"].get(f["authority"], f["authority"])
    read = "plain reading" if f["reader"] == PLAIN else f"as {reader(f['reader'], ctx['names'])} reads it"
    if f["branch"]:
        read += f", within: {f['branch']}" if commits(ctx, f) else \
            f", with the rows of {f['branch']}, paired by the checker"
    return f"{who}, {read}" + "".join(f", taking the alternative `{k}`" for k in f["kept"])


def values_text(a, g, sp):
    if g in a["named"]:
        return f"`{a['row']}` holds where {g} is {'/'.join(sorted(a['region'][g]))}"
    v, known = values(a, g, sp, {})
    return f"`{a['case']}` has {g} = {next(iter(v))}" if known else \
        f"`{a['case']}` has no recorded {g} (may be {'/'.join(sorted(v))})"


def fill_text(keys):
    """keys: {'case.feature': value}, as fill_keys gives."""
    return ", ".join(f"`{k}` = {v}" for k, v in keys.items()) or "no fill"


def atom_text(a):
    return f"the {a['stance']} side of the split `{a['row']}`" if a["split"] else f"`{a['row']}` ({a['stance']})"


def core_text(pairs):
    return "; ".join(f"{atom_text(a)} against {atom_text(b)}" for a, b in pairs)


def inferred_note(ctx, ids):
    rows = inferred(ctx, ids)
    return f" This rests on model-inferred rows ({', '.join(f'`{i}`' for i in rows)})." if rows else ""


def md_beyond(ctx, result):
    out = ["", "## 1. Readings no completion fits", ""]
    if not result["schema"]:
        return out + ["This principle has no `feature_schema` yet, so the checker cannot look for a rule in its "
                      "features. The clashing pairs are in `tensions.md`."]
    hits = beyond_schema(result)
    out += ["Under every choice of the unknown values, some of these rows clash with no feature in the schema between "
            "them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates "
            "them, or a row or a recorded value is wrong.", ""]
    own = [f for f in hits if commits(ctx, f)]
    paired = [f for f in hits if not commits(ctx, f)]
    out += [beyond_line(ctx, f) for f in own]
    if paired:
        out += ["", "The readings below pair a reader with a branch on which he has no row of his own: the pairing is "
                    "the checker's, not the reader's.", ""] + [beyond_line(ctx, f) for f in paired]
    return out + ([] if hits else ["None."])


def empty_text(f):
    return "; ".join(f"the conditions of {', '.join(f'`{r}`' for r in rows)} leave `{c}` no value of {g}"
                     for (c, g), rows in f["space"]["empty"].items())


def beyond_line(ctx, f):
    ids = beyond_ids(f)
    why = core_text(f["core"]) if f["core"] else empty_text(f)
    return (f"- **{frame_title(ctx, f)}**: {why}.{inferred_note(ctx, ids)} Rows: "
            + "; ".join(row_text(ctx, i) for i in ids) + ". " + refs_text(ctx, ids))


LINK_KINDS = {
    "answered": "The map records an answer",
    "dropped_end": "One end is dropped in the map",
    "reader_shadow": "A reader's own row replaces one end",
    "unresolved": "The map records it as left standing (teyuvta, open or teiku)",
    "not_a_stance_clash": "One end is not_this_principle: there is no stance there to compare",
    "unchecked": "One end is a plain-text split, which the checker cannot place",
}
FRAME_FIT = {"fits": "fits as recorded", "fits_if_filled": "fits if unknown values are filled",
             "no_fit": "does not fit",
             "no_frame": "has no reading to test"}


def frames_text(a):
    feats = "{" + ", ".join(a["features"]) + "}" + (" (tested together)" if len(a["features"]) > 1 else "")
    found = [f"In the whole reading of `{e}`, {feats} {FRAME_FIT[s]}" for e, s in a["frames"].items()]
    return " " + ". ".join(found) + "."


BY_TEXT = {"values": "recorded case values", "conditions": "the rows' structured conditions",
           "values_and_conditions": "recorded case values and the rows' structured conditions"}


def separation_text(a):
    s = a.get("separation")
    feats = ", ".join(f"`{g}`" for g in a.get("features", []))
    by = BY_TEXT.get(a.get("by"))
    if s == "named":
        return (f"{by} part the two ends on {feats}, a feature these readings name. Whether the recorded "
                "answer rests on it is for a reader to check." + frames_text(a))
    if s == "unnamed":
        return (f"{by} part the two ends on {feats}, which no row in these readings names. A proposed "
                "distinction: the checker's question, not the Gemara's answer." + frames_text(a))
    if s == "recorded":
        return f"{by} part every clash between the two ends, using {feats} together." + frames_text(a)
    if s == "conditions_conflict":
        return "the two ends' conditions leave one case no value at all, so no fill fits them."
    if s == "if_filled":
        n = len(a["fills"])
        return ("the recorded values do not part the ends. The smallest fill found that would: "
                f"{fill_text(a['fills'])} "
                f"({'this value is' if n == 1 else 'these values are'} not recorded; other unrecorded values may "
                "also part them).")
    if s == "outside_schema":
        return ("no feature in the schema parts the two ends under any values. The answer uses a distinction the "
                "schema lacks, or is not a distinction between the cases.")
    return "the two ends do not clash as stances." if s == "no_clash" else ""


def reinstated_text(a):
    back = a.get("reinstated")
    if not back:
        return ""
    rows = ", ".join(f"`{i}`" for i in back["against"])
    return (f" Put back into its reading, `{a['row']}` {DROP_TEXT[back['kind']]} ({ON_TEXT[back['on']]})"
            + (f": {rows}." if rows else "."))


def md_link(ctx, l, a):
    ends = [l["from"], l["to"]]
    raised = l.get("raised_by", "stam")
    who = "the Gemara" if raised in BASE_READERS else ctx["names"].get(raised, raised)
    res = l["resolution"]
    head = (f"- **`{l['id']}`** ({ctx['names'].get(ctx['pos'][l['from']]['authority'])}; raised by {who}; "
            f"outcome {res['outcome']}): {row_text(ctx, ends[0])} vs {row_text(ctx, ends[1])}.")
    swap = ", by a swap" if a.get("via") else ""
    kind = LINK_KINDS[a["kind"]] + (f" (`{a['row']}`{swap})" if "row" in a else "")
    sep_ = separation_text(a)
    note = f" Recorded answer: {res['note']}" if res.get("note") else ""
    flag = " This result rests on a row the text only raises (possible)." if a.get("possible") else ""
    return (f"{head} {kind}.{reinstated_text(a)}{(' Features: ' + sep_) if sep_ else ''}{note}{flag} "
            + refs_text(ctx, ends, l["refs"]))


def md_links(ctx, result):
    links = {l["id"]: l for l in ctx["m"]["links"]}
    out = ["", "## 2. Known contradictions (`contradicts` links)", "",
           "For each link: what kind of answer the map records, then how the case features part the two ends. A "
           "feature that parts them is not proof that the recorded answer uses it.", ""]
    return out + ([md_link(ctx, links[k], a) for k, a in result["contradicts"].items()] or ["None."])


def md_frame(ctx, f):
    n = len({a["row"] for a in f["atoms"]})
    out = ["", f"### {frame_title(ctx, f)}", "", f"Frame `{f['key']}`. {plural(n, 'row')} {'counts' if n == 1 else 'count'}, "
           f"{plural(len(f['pairs']), 'clashing pair')}. Features named in its rows' conditions: "
           f"{', '.join(f'`{g}`' for g in f['declared']) or 'none'}."]
    if f["declared"]:
        d = f["declared_fill"]
        out.append("Under those features: " + ("no completion fits." if d is None else "fits as recorded." if not d
                                               else f"fits if filled: {fill_text(fill_keys(d))}."))
    if f["unplaced"]:
        out.append(f"Plain-text splits it cannot place: {', '.join(f'`{i}`' for i in f['unplaced'])}.")
    sets = [f"- {{{', '.join(s['S'])}}}: " + ("fits as recorded" if not s["fill"] else
            f"fits if filled ({plural(len(s['fill']), 'value')}): {fill_text(fill_keys(s['fill']))}")
            + (" *(degenerate)*" if s["degenerate"] else "") for s in f["minimal"]]
    out += ["", "Smallest feature sets that fit, fewest fills first (each is a competing answer):", ""] + sets \
        if sets else ["", "No feature set fits."]
    ids = sorted({a["row"] for a in f["atoms"]})
    return out + ["", "Rows: " + "; ".join(row_text(ctx, i) for i in ids) + ".", "", refs_text(ctx, ids)]


def md_frames(ctx, result):
    clashing = [f for f in result["frames"] if f["pairs"]]
    calm = [f["key"] for f in result["frames"] if not f["pairs"]]
    out = ["", "## 3. Readings with clashing rows", "",
           f"{plural(len(clashing), 'reading')} with rows whose stances clash; {len(calm)} hold one stance throughout "
           "(or have one row)."]
    for f in clashing:
        out += md_frame(ctx, f)
    return out


def md_fill_queue(ctx, result):
    out = ["", "## 4. Values to look up", "",
           "Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look "
           "the case up, and record the value only with a source in `features_note`. A value with no source stays out.",
           ""]
    rows = [f"| `{q['slot']}` | {q['value']} | {len(q['needed_by'])} | {', '.join(f'`{n}`' for n in q['needed_by'])} |"
            for q in result["fill_queue"]]
    return out + (["| Case.feature | Value | Count | Needed by |", "|---|---|---|---|"] + rows if rows else ["None."])


DROP_TEXT = {"conflicts": "conflicts with that reading whatever the unknown values",
             "conflicts_unless_filled": "conflicts with that reading unless unknown values are filled",
             "no_conflict": "fits with the other rows of that reading"}
ON_TEXT = {"named": "tested on the features that reading names",
           "schema": "the reading names no feature, so tested on the whole schema"}


def md_drops(ctx, result):
    out = ["", "## 5. Dropped rows put back", "",
           "Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the "
           "rows it covers in its case, and checked under the features the reading names (the whole schema when it "
           "names none). This is a counterfactual "
           "test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been "
           "dropped for another reason (an emendation, a proof elsewhere, a swap).", ""]
    for d in result["drops"]:
        S = ON_TEXT[d["on"]] + ": " + (", ".join(f"`{g}`" for g in d["S"]) or "none")
        extra = f": {core_text(d['core'])}" if d["core"] else \
            f": {fill_text(fill_keys(d['fill']))}" if d["fill"] else ""
        ids = pair_ids(d["core"]) or [d["row"]]
        out.append(f"- {row_text(ctx, d['row'])} in `{d['frame']}` ({S}): {DROP_TEXT[d['kind']]}{extra}. "
                   + refs_text(ctx, ids))
    return out + ([] if result["drops"] else ["None."])


def md_outside(ctx, result):
    by_text = {}
    for p in ctx["m"]["positions"]:
        if isinstance(p.get("conditions"), str):
            by_text.setdefault(p["conditions"], []).append(p["id"])
    links = {l["id"]: l for l in ctx["m"]["links"]}
    items = [f"- '{t}': {', '.join(f'`{i}`' for i in ids)}." for t, ids in sorted(by_text.items())]
    items += [f"- `{k}` (no feature parts it). Recorded answer: {links[k]['resolution'].get('note', '')}"
              for k, a in result["contradicts"].items() if a.get("separation") == "outside_schema"]
    return ["", "## 6. Conditions outside the schema", "",
            "Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each "
            "is a candidate for a new feature, or for writing the condition in the existing ones.", ""] + \
        (items or ["None."])


def md(m, result):
    ctx = context(m, result["possible"])
    schema = ", ".join(f"`{g}` ({' / '.join(v)})" for g, v in result["schema"].items()) or "none"
    head = [f"# Logic check for {m['principle'].get('he', '')} (`{result['principle']}`)", ""]
    if result["possible"]:
        head += ["**Scenario: includes rows the text only raises (--possible). Not the map's reading.**", ""]
    out = head + [INTRO, "", f"Features: {schema}."]
    left = result["left_out"]
    out += [f"Rows the text only raises (certainty: possible), left out of every reading: "
            f"{', '.join(f'`{i}`' for i in left)}."] if left else []
    out += md_beyond(ctx, result) + md_links(ctx, result) + md_frames(ctx, result) + md_fill_queue(ctx, result)
    return "\n".join(out + md_drops(ctx, result) + md_outside(ctx, result)) + "\n"


# --- output ---------------------------------------------------------------------

def outputs(m):
    """{file name: text} for logic.md and logic.json."""
    result = analyse(m)
    return {LOGIC_MD: md(m, result), LOGIC_JSON: format_json(to_json(result))}


def write_outputs(principle_dir, m):
    for name, text in outputs(m).items():
        path = Path(principle_dir) / name
        path.write_text(text)
        print(f"wrote {display_path(path)}", file=sys.stderr)


def stale_outputs(principle_dir):
    """logic.md and logic.json exist and match a fresh run, as check_map.py checks authority_index.json."""
    cmd = f"python3 tools/stance_logic.py {display_path(principle_dir)}"
    want = outputs(load_principle(principle_dir))
    return [f"{name}: missing or stale (run {cmd})" for name, text in want.items()
            if not (Path(principle_dir) / name).is_file() or (Path(principle_dir) / name).read_text() != text]


def apply_sets(m, sets):
    """A copy of m with case values filled in, for a scenario."""
    schema = m["principle"].get("feature_schema", {})
    cases = {c["id"]: c | {"features": dict(c.get("features", {}))} for c in m["cases"]}
    for s in sets:
        slot, v = s.split("=", 1)
        case, g = slot.split(".", 1)
        if case not in cases or v not in schema.get(g, []):
            raise SystemExit(f"--set {s}: no case {case!r} or no value {v!r} for feature {g!r}")
        cases[case]["features"][g] = v
    return m | {"cases": list(cases.values())}


def summary(result):
    frames_ = [f for f in result["frames"] if f["pairs"]]
    kinds = {}
    for a in result["contradicts"].values():
        key = f"{a['kind']}/{a.get('separation', '-')}"
        kinds[key] = kinds.get(key, 0) + 1
    return (f"{result['principle']}: {len(frames_)} readings with clashes, {len(beyond_schema(result))} no completion "
            f"fits; contradicts {dict(sorted(kinds.items()))}; {len(result['fill_queue'])} values to look up")


def frame_detail(m, result, key):
    ctx = context(m, result["possible"])
    f = next((f for f in result["frames"] if f["key"] == key), None)
    if f is None:
        raise SystemExit(f"no frame {key!r}; frames: {', '.join(x['key'] for x in result['frames'])}")
    sp = f["space"]
    lines = md_frame(ctx, f) + ["", "Clashing pairs, separation per feature:"]
    lines += [f"- {atom_text(a)} vs {atom_text(b)}: " + ", ".join(
        f"{g} {sep_g(a, b, g, sp, {})} ({values_text(a, g, sp)}; {values_text(b, g, sp)})" for g in result["schema"])
        for a, b in f["pairs"]]
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("dirs", nargs="*", type=Path, help="principle dirs (default: all)")
    ap.add_argument("--no-write", action="store_true", help="don't write logic.md and logic.json")
    ap.add_argument("--json", action="store_true", help="print the full result as JSON")
    ap.add_argument("--frame", help="print one frame in detail, e.g. r_yehuda/rav_mesharshya")
    ap.add_argument("--set", action="append", default=[], metavar="CASE.FEATURE=VALUE",
                    help="scenario: fill a case value (repeatable); writes nothing")
    ap.add_argument("--possible", action="store_true", help="scenario: also use rows the text only raises")
    args = ap.parse_args(argv)
    scenario = bool(args.set or args.possible)
    if scenario:
        print("SCENARIO: a simulation on changed inputs, not the map's reading. Nothing is written.")
    for d in args.dirs or principle_dirs():
        m = apply_sets(load_principle(d), args.set)
        result = analyse(m, args.possible)
        if not (args.no_write or scenario or args.frame or args.json):
            write_outputs(d, m)
        print(frame_detail(m, result, args.frame) if args.frame else
              json.dumps(to_json(result), ensure_ascii=False, indent=1) if args.json else summary(result))


if __name__ == "__main__":
    main()
