"""Find candidate contradictions (kashyot) in the maps, the way the Gemara raises them.

Usage:
  python3 tools/find_tensions.py                      # every principle in principles.json
  python3 tools/find_tensions.py docs/data/bereira    # report on these principle dirs only
  python3 tools/find_tensions.py --json               # print JSON instead of the summary
  python3 tools/find_tensions.py --no-write           # don't write docs/data/<principle>/tensions.md
  python3 tools/find_tensions.py --update-expected    # rewrite each principle's expected.json

Rules (all on the reassembled map from mapdata.load_principle):
- same_authority: one authority, two cases, clashing stances, under one
  reading: the same reader, or a plain reading (self, stam) against a named
  reader; and no clashing branches. Stances clash when one is yesh and the
  other ein; when one is safek and the other definite (yesh or ein), unless the
  safek is one the text leaves open (status teiku); or when one is split and the
  other's case is not on the split's side of the same stance (a structured
  split puts it on a side by the case features; a plain-text one can't).
- cross_reader: as same_authority, but the two rows are two Amoraim's (or
  Tannaim's) readings of the authority, the way Tosafot set them against each
  other. Readings by two commentators are still not compared.
- same_case: two rows of one authority in one case, both in his own words
  (`self`) and on one branch, whose stances clash (one ruling sure and the
  other unsure, or a split whose side for that very case is not the other
  ruling's stance) and that no link relates. Rows
  that agree are not flagged; an opposed yesh/ein pair is a link_structure
  rival.
- inherited: a live follows_from or depends_on between two authorities commits
  the follower to the premise's stance in the premise's case (one hop only);
  a code that rules_like a row (without a stance_note) is committed to that
  row's premises in other cases (its own authority's follows_from chain, the
  whole chain under one reading and branch, or one hop to another), unless the
  code rules there itself, in its own reading and branch, with the premise's stance (or a split that puts that case
  on the premise's side); a row that merely does not clash is not agreement. A derived
  row is then checked like any other, and a code's against its own ruling in
  the premise's case.
- inference: a live follows_from or depends_on between two authorities whose
  ends have opposite stances, or any whose premise is dropped, blocked, or
  caught in a standoff (two rows that block each other).
- link_structure: an opposes or reverses_attribution whose ends do not have
  opposite stances, an opposes across two readings or branches, a live link
  between two dropped rows, and rival rows of one authority in one case and one
  reading that no link connects.

Each tension gets a kind: `unanswered` (nothing in the map separates the rows),
`explained` (the reader's own row for the other case, a premise that reading
replaces, a structured condition whose features exclude the other row's case,
differing plain-text conditions, a structured split variant row, or a code's
safek in a case where the Talmud itself leaves a teiku safek: a Tanna's, an
Amora's or the stam's, from a source, not a code's or a commentator's),
`unchecked` (a split, or a split variant, whose condition is plain text and so
cannot be placed against the other case; or a structured condition on a feature
the other row's case leaves blank), `answered` (one side is
rejected, reversed, hava_amina or deflected, or blocked by a defeats_inference
from the same reading or a settled one), or `false_positive` (listed in
KNOWN_FALSE_POSITIVES after a reviewer checked the text).

The `contradicts` links are never used as input. They are the answer key: the
report gives the recall on them, separately for each raiser (`raised_by`: the
Gemara, or a commentator such as Tosafot), and lists every other pair as a new
candidate.
Across principles the report lists shared authorities and depends_on targets
for a reader to check; an external proposition with a definite or safek
`stance` is compared, by the same clash rules, with its authority's live rows
in the target principle, if that is mapped (a split row there is listed as not
placed, and a split stance is not compared), with the live rows there of any
other authority whose live row directly `depends_on` it, and with those of any
authority (other than the proposition's) whose live row follows that dependent
row one hop through a `rules_like` without `stance_note` or a derivation
`follows_from` (marked `answered` when the follow link carries a
`premise_resolution` with outcome `answered`); it always loads every principle
for that part, even when reporting on one.
"""
import argparse
import json
import sys
from itertools import combinations
from pathlib import Path

from mapdata import (AUTHORITIES, BASE_READERS, CODES, DATA, DEFINITE, DROPPED, EXPECTED, POLARITY, branch_clash,
                     clauses, condition_text, display_path, excluded_by, gemara_doubt, is_derivation, live,
                     load_principle, one_branch, principle_dirs, read_json, satisfies, stances_clash, write_json)
from render_md import resolution_text, row_label
import stance_logic

OPPOSITE = {"yesh": "ein", "ein": "yesh"}
TALMUD_ERAS = {"Tanna", "Amora"}
GEMARA = "stam"
INFERENCE_LINKS = {"follows_from", "depends_on"}
CODE_LINKS = {"rules_like"}
STRUCTURE_LINKS = {"opposes", "reverses_attribution", "alternative_reading", "follows_from", "depends_on",
                   "defeats_inference"}
KINDS = ("unanswered", "false_positive", "explained", "unchecked", "answered")
REPORT = "tensions.md"

# Candidates a reviewer checked against the text and found to be false positives,
# keyed by (principle, frozenset of the two position ids) -> {"reason", "field"}.
# `field` names what the map would need for the engine to see it without this
# list. (The `hangs_on` case feature resolved the first entry: Rav Mesharshya's R. Yehuda on Kutim wine vs the
# poor's gleanings.)
KNOWN_FALSE_POSITIVES = {
    ("bereira", frozenset({"p_rambam_kutim", "p_rambam_whichever"})): {
        "reason": "by the Ran's resolution, not a fact about the Rambam's own words: since rabbinic law has bereira, "
                  "Torah law's 'no bereira' holds only to be stringent, so a stringent ein in Torah law and a "
                  "doubtful divorce are one rule, and the Ran says the Rambam rules so (Ran on Gittin 12b:16, "
                  "quoted in Beit Yosef, Even HaEzer 131:6:1)",
        "field": "a strict-only marker on ein rows (no bereira only to be stringent)"},
}


# --- rows ---------------------------------------------------------------

def polarity(row):
    return POLARITY.get(row["stance"])


def opposed(p, q):
    a, b = polarity(p), polarity(q)
    return a is not None and b is not None and a == -b


def plain(row):
    return row["according_to"] in BASE_READERS


def same_spot(row, authority, case):
    return row["authority"] == authority and row["case"] == case


def known_links(m):
    return [l for l in m["links"] if l["type"] == "contradicts"]


def raiser(m, l):
    """Who asked the kashya: GEMARA for the Gemara itself (stam, self, a Tanna or an Amora), else the commentator's id."""
    who = l.get("raised_by", GEMARA)
    eras = {a["id"]: a.get("era") for a in m["authorities"]}
    return GEMARA if who in BASE_READERS or eras.get(who) in TALMUD_ERAS else who


def talmudic(ctx, who):
    return ctx["eras"].get(who) in TALMUD_ERAS


def cross_reader(ctx, p, q):
    """Two Amoraim (or Tannaim) who each report the same authority: Tosafot set such readings against each other."""
    return p["according_to"] != q["according_to"] and talmudic(ctx, p["according_to"]) and talmudic(ctx, q["according_to"])


def frame_gap(p, q):
    """Why p and q are not under one reading, or None if they are."""
    if p["according_to"] != q["according_to"] and not (plain(p) or plain(q)):
        return "different readers"
    return "different branches" if branch_clash(p, q) else None


def context(m):
    """The map, with `contradicts` set aside as the answer key."""
    ctx = {"m": m, "pos": {p["id"]: p for p in m["positions"]},
           "links": [l for l in m["links"] if l["type"] != "contradicts"],
           "names": {a["id"]: a["name"] for a in m["authorities"]},
           "eras": {a["id"]: a.get("era") for a in m["authorities"]},
           "features": {c["id"]: c.get("features", {}) for c in m.get("cases", [])}}
    pairs = block_pairs(ctx)
    ctx["blocked"], ctx["standoff"] = blockers(ctx, pairs), standoffs(ctx, pairs)
    ctx["rows"] = m["positions"] + inherited_rows(ctx)
    return ctx


def position_links(ctx, types):
    return [l for l in ctx["links"] if l["type"] in types and l["from"] in ctx["pos"] and l["to"] in ctx["pos"]]


def block_pairs(ctx):
    return {(l["from"], l["to"]) for l in position_links(ctx, {"defeats_inference"}) if live(l)}


def blockers(ctx, pairs):
    """{blocked id: [blocker rows]} for live one-way blocks. A mutual block is a standoff, not an answer."""
    out = {}
    for a, b in sorted(pairs):
        if live(ctx["pos"][a]) and (b, a) not in pairs:
            out.setdefault(b, []).append(ctx["pos"][a])
    return out


def standoffs(ctx, pairs):
    """{id: rival row} for two live rows that block each other: the sugyot disagree and neither wins."""
    both_live = lambda a, b: live(ctx["pos"][a]) and live(ctx["pos"][b])
    return {b: ctx["pos"][a] for a, b in pairs if (b, a) in pairs and both_live(a, b)}


def blockers_of(ctx, row, other):
    """Blockers of row that also bind other: same reading or branch, and either plain, the same reader, or settled."""
    return [a for a in ctx["blocked"].get(row["id"], []) if not frame_gap(a, other)
            and (plain(a) or a["according_to"] == other["according_to"] or a["status"] == "maskana")]


def premises(ctx, row_id):
    """row_id and every same-authority premise it rests on, through live follows_from chains."""
    return [row_id] + [b["id"] for b, _ in premise_chain(ctx, row_id)]


def committed_row(a, b, via, refs):
    """a's authority, in b's case, with b's stance: what a is committed to by leaning on b."""
    return b | {"id": f"{a['id']}<={b['id']}", "authority": a["authority"], "according_to": a["according_to"],
                "status": b["status"] if not live(b) or gemara_doubt(b) else a["status"], "branch": a.get("branch") or b.get("branch"),
                "via": via, "refs": refs + b["refs"]}


def inference_hops(ctx):
    """(follower, premise, link) for every live follows_from or depends_on between two authorities in one reading."""
    for l in position_links(ctx, INFERENCE_LINKS):
        a, b = ctx["pos"][l["from"]], ctx["pos"][l["to"]]
        if a["authority"] != b["authority"] and live(l) and not frame_gap(a, b):
            yield a, b, l


def chain_step(ctx, rows, l):
    """A live follows_from from the last of rows to a premise of the same authority, under one reading and branch
    with every row the chain has passed through."""
    frm, to = rows[-1], ctx["pos"][l["to"]]
    return (l["from"] == frm["id"] and live(l) and to["authority"] == frm["authority"]
            and not any(frame_gap(r, to) for r in rows))


def chain_frame(rows):
    """The named reader and branch a chain has committed to: what the rest of it must fit."""
    return (next((r["according_to"] for r in rows if not plain(r)), None),
            next((r["branch"] for r in rows if r.get("branch")), None))


def premise_chain(ctx, row_id):
    """(premise, [follows_from links from row_id to it]) for each same-authority premise row_id rests on."""
    root = ctx["pos"][row_id]
    out, todo, seen = {}, [([root], [])], set()
    while todo:
        rows, path = todo.pop(0)
        for l in position_links(ctx, {"follows_from"}):
            nxt = rows + [ctx["pos"][l["to"]]]
            key = (l["to"], chain_frame(nxt))
            if l["to"] != row_id and chain_step(ctx, rows, l) and key not in seen:
                seen.add(key)
                out.setdefault(l["to"], (nxt[-1], path + [l]))
                todo.append((nxt, path + [l]))
    return list(out.values())


def row_premises(ctx, row):
    """(premise, links) for each row this one rests on: its own authority's follows_from chain, then one hop to
    another authority."""
    return premise_chain(ctx, row["id"]) + [(b, [l]) for a, b, l in inference_hops(ctx) if a["id"] == row["id"]]


def stance_in(ctx, row, case_row):
    """row's stance in case_row's case: a split's side there by the case features (None if it can't be placed)."""
    return split_side(ctx, row, case_row) if row["stance"] == "split" else row["stance"]


def agrees(ctx, r, premise):
    """r holds the premise's stance in the premise's case: the same stance, or for a split (on either end) the same
    side in that case. A row that does not clash (not_this_principle, a split that cannot be placed) is not agreement."""
    if "split" in {r["stance"], premise["stance"]}:
        side = stance_in(ctx, r, premise)
        return side is not None and side == stance_in(ctx, premise, premise)
    return r["stance"] == premise["stance"] != "not_this_principle"


def rules_there(ctx, code, premise):
    """The code already rules in the premise's case, in the code's reading and branch, in agreement with it:
    inheriting adds nothing."""
    return any(same_spot(r, code["authority"], premise["case"]) and live(r) and not frame_gap(code, r)
               and agrees(ctx, r, premise) for r in ctx["m"]["positions"])


def code_takes(ctx, c, b):
    return (b["authority"] != c["authority"] and b["case"] != c["case"] and not branch_clash(c, b)
            and not rules_there(ctx, c, b))


def code_hops(ctx):
    """(code row, premise, [rules_like, inference links]): a code that rules like a row takes on that row's premises
    in other cases, once per code row and premise. A rules_like with a stance_note takes the outcome, not the
    reasoning, so it is skipped."""
    seen = set()
    for r in position_links(ctx, CODE_LINKS):
        c, t = ctx["pos"][r["from"]], ctx["pos"][r["to"]]
        if not live(r) or "stance_note" in r:
            continue
        for b, ls in row_premises(ctx, t):
            if (c["id"], b["id"]) not in seen and code_takes(ctx, c, b):
                seen.add((c["id"], b["id"]))
                yield c, b, [r, *ls]


def inherited_rows(ctx):
    """Rows an authority is committed to by a follows_from or depends_on (one hop), or by a code's rules_like on top of one."""
    out = [committed_row(a, b, l["id"], l["refs"]) for a, b, l in inference_hops(ctx)]
    return out + [committed_row(c, b, ls[0]["id"], [r for l in ls for r in l["refs"]]) | {"by_code": True}
                  for c, b, ls in code_hops(ctx)]


# --- explanations -------------------------------------------------------

def stance_text(ctx, row):
    return row_label(row, ctx["names"])


def shadow(ctx, p, q, skip=()):
    """A live row of p's reading or branch, other than q and the ids in skip, that stands in for q: same authority
    and case as q. Whole-case, whatever the conditions; stance_logic.covers keeps a row about another sub-situation."""
    keys = [k for k in ("according_to", "branch") if p.get(k) and p.get(k) != q.get(k)]
    keys = [k for k in keys if not (k == "according_to" and plain(p))]
    return next((r for k in keys for r in ctx["m"]["positions"] if same_spot(r, q["authority"], q["case"])
                 and r.get(k) == p[k] and r["id"] not in {q["id"], *skip} and live(r)
                 and not frame_gap(p, r)), None)


def premise_shadow(ctx, a, b):
    """(premise, row standing in for it): b rests on a premise that a's reading replaces."""
    for c in premises(ctx, b["id"])[1:]:
        s = shadow(ctx, a, ctx["pos"][c])
        if s and s["stance"] != ctx["pos"][c]["stance"]:
            return ctx["pos"][c], s
    return None


def case_features(ctx, row):
    return ctx["features"].get(row["case"], {})


def split_fits(ctx, v, row, other):
    """Are row and other both definite, and do the split's structured clauses (if any) put them on the sides their
    stances claim? A case that lacks a feature the side names does not fit: missing features never separate rows."""
    sides = clauses(v)
    if not sides:
        return all(r["stance"] in DEFINITE for r in (row, other))
    return all(r["stance"] in sides and satisfies(sides[r["stance"]], case_features(ctx, r)) for r in (row, other))


def scoped_variant(ctx, row, other):
    """A live split reading of row (alternative_reading) with a condition, in other's reading; a structured one
    first."""
    ids = {l["to"] if l["from"] == row["id"] else l["from"] for l in position_links(ctx, {"alternative_reading"})
           if row["id"] in (l["from"], l["to"])}
    variants = sorted((ctx["pos"][i] for i in ids), key=lambda v: (not clauses(v), v["id"]))
    return next((v for v in variants if live(v) and v["stance"] == "split"
                 and v.get("conditions") and not frame_gap(v, other) and split_fits(ctx, v, row, other)), None)


def by_shadow(ctx, p, q):
    """The other row's case has its own row in this row's reading (never this row itself, which would be the pair
    explaining itself), or this row's reading replaces a premise the other row rests on (there this row may be the
    replacement)."""
    for a, b in ((p, q), (q, p)):
        s = shadow(ctx, a, b, skip={a["id"]})
        if s:
            return "explained", f"in the reading of `{a['id']}`, `{b['case']}` is {stance_text(ctx, s)}", [s]
        found = b["id"] in ctx["pos"] and premise_shadow(ctx, a, b)
        if found:
            c, s = found
            itself = s["id"] == a["id"]
            who = "that row itself" if itself else stance_text(ctx, s)
            return ("explained", f"`{b['id']}` rests on `{c['id']}`, which the reading of `{a['id']}` replaces with {who}",
                    [c] if itself else [c, s])
    return None


def by_status(ctx, p, q):
    r = next((r for r in (p, q) if not live(r)), None)
    return r and ("answered", f"`{r['id']}` is {r['status']}", [])


def by_block(ctx, p, q):
    for r, other in ((p, q), (q, p)):
        found = blockers_of(ctx, r, other)
        if found:
            return "answered", f"`{r['id']}` is blocked by {stance_text(ctx, found[0])} (defeats_inference)", found
    return None


def other_scope(ctx, r, other):
    """(case features, clause, label): where other's stance holds, as set against r. For a split that is only the
    side opposite r's stance, since its own case may sit on either side; otherwise other's case and its `when`."""
    if other["stance"] == "split":
        side = OPPOSITE.get(r["stance"])
        return ({}, clauses(other).get(side, {}), f"the {side} side of `{other['id']}`") if side else ({}, {}, "")
    return case_features(ctx, other), clauses(other).get("when", {}), f"`{other['case']}`"


def disjoint_feature(when, theirs):
    return next((k for k in sorted(when.keys() & theirs.keys()) if set(when[k]).isdisjoint(theirs[k])), None)


def feature_gap(ctx, r, other):
    """(feature, allowed values, label, their values) where r's structured condition excludes other: other's case has
    a value outside it, or other's own clause allows none of the same values."""
    when = clauses(r).get("when", {})
    features, theirs, label = other_scope(ctx, r, other)
    k = excluded_by(when, features) or disjoint_feature(when, theirs)
    return k and (k, when[k], label, features.get(k) or "/".join(theirs[k]))


def by_features(ctx, p, q):
    for r, other in ((p, q), (q, p)):
        gap = feature_gap(ctx, r, other)
        if gap:
            k, allowed, label, theirs = gap
            return ("explained", f"by case feature `{k}`: `{r['id']}` holds only where it is {'/'.join(allowed)}, "
                                 f"and {label} is {theirs}", [])
    return None


def by_conditions(ctx, p, q):
    """Differing condition texts, unless both rows are structured (by_features alone compares those) or one is a
    split (placed by the clash itself, or unchecked by by_split_text)."""
    if any(r["stance"] == "split" for r in (p, q)):
        return None
    conds = [condition_text(r) for r in (p, q)]
    if all(conds) and conds[0] != conds[1] and not (clauses(p) and clauses(q)):
        return "explained", f"by condition: '{conds[0]}' vs '{conds[1]}' (not checked for overlap)", []
    return None


def gemara_voice(ctx, row):
    """The row is the Talmud's own: the anonymous Gemara, or a Tanna or Amora speaking or reporting."""
    who = row["authority"] if row["according_to"] == "self" else row["according_to"]
    return who == GEMARA or talmudic(ctx, who)


def sugya_doubt(ctx, row):
    """In a code's safek case, a safek the Talmud itself leaves open (teiku), from a source rather than our reading:
    the code rules out of the doubt the sugya leaves. A later authority's doubt or a contested one does not count."""
    if row["authority"] not in CODES or row["stance"] != "safek":
        return None
    return next((r for r in ctx["m"]["positions"] if r["case"] == row["case"] and gemara_doubt(r)
                 and r["authority"] not in CODES and gemara_voice(ctx, r) and r["evidence"] != "llm_inferred"), None)


def by_sugya_doubt(ctx, p, q):
    for r in (p, q):
        s = sugya_doubt(ctx, r)
        if s:
            return "explained", f"`{r['id']}` rules out of the doubt the sugya leaves in `{r['case']}`: {stance_text(ctx, s)}", [s]
    return None


def by_split_text(ctx, p, q):
    """A split whose condition is plain text cannot be placed against the other case; like differing plain-text
    conditions, it may separate the rows, unchecked."""
    r = next((r for r in (p, q) if r["stance"] == "split" and isinstance(r.get("conditions"), str)), None)
    return r and ("unchecked", f"by the split `{r['id']}`: '{r['conditions']}' (not placed against the other case)", [])


def by_variant(ctx, p, q):
    """A split reading that puts both rows on their sides; one whose condition is plain text is unchecked."""
    for r, other in ((p, q), (q, p)):
        v = scoped_variant(ctx, r, other)
        if v:
            kind = "explained" if clauses(v) else "unchecked"
            return kind, f"by the split reading {stance_text(ctx, v)}: '{condition_text(v)}'", [v]
    return None


def unrecorded(clause, row, features):
    """The features the clause names that neither row's case nor its own `when` gives; empty if a recorded value
    already breaks the clause: then the blank decides nothing."""
    given = features.keys() | clauses(row).get("when", {}).keys()
    return [] if excluded_by(clause, features) else [k for k in clause if k not in given]


def by_blank_feature(ctx, p, q):
    """A structured limit names a feature that the other row's case leaves blank. Filling it might separate the rows,
    so the pair is unchecked, never explained. Only the two rows' own conditions are read: a split variant whose
    sides cannot be placed for a blank leaves the pair unanswered."""
    for r, other in ((p, q), (q, p)):
        if other["stance"] == "split":
            continue
        clause = clauses(r).get(other["stance"] if r["stance"] == "split" else "when", {})
        blanks = unrecorded(clause, other, case_features(ctx, other))
        if blanks:
            names = " and ".join(f"`{k}`" for k in blanks)
            return "unchecked", f"`{r['id']}` depends on {names}, which `{other['case']}` does not record", []
    return None


def scope_note(p, q):
    """Which rows carry a condition that did not separate them. A split's own condition is already placed by the
    clash note, so only a non-split row's is named."""
    scoped = [r for r in (p, q) if r.get("conditions")]
    if len(scoped) == 2:
        return [f"both rows are scoped ('{condition_text(p)}' / '{condition_text(q)}'), but no feature they share "
                "separates them"]
    return [f"only `{r['id']}` is scoped ('{condition_text(r)}'); the other row is unqualified"
            for r in scoped if r["stance"] != "split"]


def one_sided(p, q):
    notes = scope_note(p, q)
    notes += [f"`{r['id']}` is only raised as possible" for r in (p, q) if r.get("certainty") == "possible"]
    return "; ".join(notes) or "no condition, status or variant row separates the two rows"


def explain(ctx, p, q, note=None):
    """(kind, reason, rows cited) for a clashing pair of one authority; the first answer wins. `note` says how the
    stances clash, when it is not plain yesh against ein."""
    for check in (by_shadow, by_status, by_block, by_features, by_conditions, by_variant, by_split_text,
                  by_sugya_doubt, by_blank_feature):
        found = check(ctx, p, q)
        if found:
            return found
    return "unanswered", "; ".join(filter(None, [note, one_sided(p, q)])), []


# --- rules --------------------------------------------------------------

def tension(ctx, rule, kind, reason, rows, cited=(), link=None):
    linked = [l["refs"] for l in ctx["links"] if l["id"] == link]
    refs = list(dict.fromkeys(r for row in [*rows, *cited] for r in row["refs"]))
    refs += [r for rs in linked for r in rs if r not in refs]
    authorities = list(dict.fromkeys(r["authority"] for r in rows))
    return {"rule": rule, "kind": kind, "authorities": authorities, "name": " / ".join(ctx["names"][a] for a in authorities),
            "ids": [r["id"] for r in rows], "cited": [r["id"] for r in cited], "ends": [stance_text(ctx, r) for r in rows],
            "cases": [r["case"] for r in rows], "reason": reason, "link": link, "refs": refs}


def split_side(ctx, split, other):
    """The side of a structured split (`yesh` or `ein`) that other's case falls on, or None if it can't be placed."""
    sides = clauses(split)
    return next((s for s in sorted(DEFINITE) if s in sides and satisfies(sides[s], case_features(ctx, other))), None)


def split_clash(ctx, split, other):
    side = split_side(ctx, split, other)
    if side == other["stance"]:
        return None
    if side:
        return f"`{other['case']}` falls on the {side} side of the split `{split['id']}`"
    return f"`{other['case']}` cannot be placed on a side of the split `{split['id']}`"


def clash(ctx, p, q):
    """None if p's and q's stances can both hold; else how they pull apart ('' for plain yesh against ein)."""
    if stances_clash(p["stance"], q["stance"]) and not (gemara_doubt(p) or gemara_doubt(q)):
        unsure = next((r for r in (p, q) if r["stance"] == "safek"), None)
        if unsure:
            return f"`{unsure['id']}` is unsure (safek) where the other row is definite"
        return ""
    split = next((r for r in (p, q) if r["stance"] == "split"), None)
    other = q if split is p else p
    return split_clash(ctx, split, other) if split and other["stance"] in DEFINITE else None


def same_case_pair(ctx, p, q):
    """Two of one authority's own rulings in one case, on one branch, whose stances clash and that no link relates
    (one sure and the other unsure, or a split whose side for this case is not the other's stance). Rulings that agree are not a tension,
    and an opposed yesh/ein pair is left to unlinked_rivals."""
    if p["case"] != q["case"] or not p["according_to"] == q["according_to"] == "self":
        return False
    if "via" in p or "via" in q or opposed(p, q) or branch_clash(p, q) or linked(ctx, p, q):
        return False
    return clash(ctx, p, q) is not None


def linked(ctx, p, q):
    return any({l["from"], l["to"]} == {p["id"], q["id"]} for l in ctx["links"])


def code_against_premise(ctx, p, q):
    """A code that rules like a row whose premise it rules against in the premise's own case."""
    inherited = next((r for r in (p, q) if r.get("by_code")), None)
    other = q if inherited is p else p
    if not inherited or "via" in other or frame_gap(p, q):
        return None
    note = clash(ctx, p, q)
    return None if note is None else ("inherited", note)


def pair_rule(ctx, p, q):
    """(rule, note) for two rows of one authority that may contradict, or None."""
    if p["case"] == q["case"]:
        if same_case_pair(ctx, p, q):
            return "same_case", f"two clashing rulings in his own words in one case that no link relates: {clash(ctx, p, q)}"
        return code_against_premise(ctx, p, q)
    note, gap = clash(ctx, p, q), frame_gap(p, q)
    across = gap == "different readers" and cross_reader(ctx, p, q) and not branch_clash(p, q)
    if note is None or (gap and not across):
        return None
    rule = "inherited" if "via" in p or "via" in q else "cross_reader" if across else "same_authority"
    return rule, note


def same_authority_tensions(ctx):
    out = []
    for p, q in combinations(ctx["rows"], 2):
        found = p["authority"] == q["authority"] and pair_rule(ctx, p, q)
        if found:
            rule, note = found
            kind, reason, cited = explain(ctx, p, q, note)
            out.append(tension(ctx, rule, kind, reason, [p, q], cited))
    return out


def premise_problems(ctx, a, b):
    """(reason, rows cited) for a premise b that a cannot lean on."""
    out = [(f"premise `{b['id']}` is {b['status']}", [])] if not live(b) else []
    out += [(f"premise `{b['id']}` is blocked by {stance_text(ctx, x)} (defeats_inference)", [x]) for x in blockers_of(ctx, b, a)]
    rival = ctx["standoff"].get(b["id"])
    if rival:
        out.append((f"premise `{b['id']}` and {stance_text(ctx, rival)} block each other, so the inference rests "
                    "on a contested premise", [rival]))
    return out


def inference_tensions(ctx):
    out = []
    for l in (l for l in position_links(ctx, INFERENCE_LINKS) if live(l)):
        a, b = ctx["pos"][l["from"]], ctx["pos"][l["to"]]
        if a["authority"] != b["authority"] and opposed(a, b):
            kind = "unanswered" if live(a) and live(b) else "answered"
            out.append(tension(ctx, "inference", kind, "follows from a premise with the opposite stance", [a, b], link=l["id"]))
        if live(a):
            out += [tension(ctx, "inference", "unanswered", reason, [a, b], cited, link=l["id"])
                    for reason, cited in premise_problems(ctx, a, b)]
    return out


def link_problem(l, a, b):
    stances = polarity(a) is not None and polarity(b) is not None
    if l["type"] in {"opposes", "reverses_attribution"} and stances and not opposed(a, b):
        return f"{l['type']} but both rows are {a['stance']}"
    if l["type"] == "opposes" and frame_gap(a, b):
        return f"opposes across {frame_gap(a, b)}: the dispute may come from mixing readings"
    if live(l) and not (live(a) or live(b)):
        return f"live {l['type']} between two dropped rows ({a['status']}, {b['status']})"
    return None


def unlinked_rivals(ctx):
    pairs = {frozenset((l["from"], l["to"])) for l in ctx["links"]}
    rivals = [(p, q) for p, q in combinations(ctx["m"]["positions"], 2)
              if same_spot(p, q["authority"], q["case"]) and opposed(p, q) and live(p) and live(q)
              and p["according_to"] == q["according_to"] and p.get("branch") == q.get("branch")
              and frozenset((p["id"], q["id"])) not in pairs]
    return [tension(ctx, "link_structure", "unanswered", "rival rows of one reading that no link connects", [p, q])
            for p, q in rivals]


def link_structure_tensions(ctx):
    out = []
    for l in position_links(ctx, STRUCTURE_LINKS):
        a, b = ctx["pos"][l["from"]], ctx["pos"][l["to"]]
        problem = link_problem(l, a, b)
        if problem:
            out.append(tension(ctx, "link_structure", "unanswered", problem, [a, b], link=l["id"]))
    return out + unlinked_rivals(ctx)


def mark_false_positive(pid, t):
    known = KNOWN_FALSE_POSITIVES.get((pid, pair_key(t["ids"])))
    return t | {"kind": "false_positive", "reason": f"{known['reason']}. Field that would resolve it: {known['field']}"} if known else t


def find_tensions(m):
    ctx = context(m)
    pid = m["principle"]["id"]
    found = same_authority_tensions(ctx) + inference_tensions(ctx) + link_structure_tensions(ctx)
    return [mark_false_positive(pid, t) | {"principle": pid} for t in found]


# --- self-test against the contradicts links ----------------------------

def pair_key(ids):
    """Pair key on real position ids; an inherited row counts as its follower's row."""
    return frozenset(i.split("<=")[0] for i in ids)


def via_cited(tensions, pair, pos):
    """An unanswered inference whose follower is one end of pair and whose premise the other end blocks or stands off
    against, with the two ends under one reading and branch."""
    return next((t for t in tensions if t["rule"] == "inference" and t["kind"] == "unanswered"
                 for c in t["cited"] if pair == {t["ids"][0], c} and not frame_gap(pos[t["ids"][0]], pos[c])), None)


def recall(m, tensions):
    """One row per known contradiction: found as a pair, or (`cited`) as an inference whose premise the other end contests."""
    seen = {}
    for t in tensions:
        seen.setdefault(pair_key(t["ids"]), t)
    pos = {p["id"]: p for p in m["positions"]}
    rows = []
    for l in known_links(m):
        pair = frozenset((l["from"], l["to"]))
        t = seen.get(pair) or via_cited(tensions, pair, pos)
        who = raiser(m, l)
        own = [e for e in (l["from"], l["to"]) if who != GEMARA and pos[e]["according_to"] == who]
        rows.append({"link": l["id"], "from": l["from"], "to": l["to"], "outcome": l["resolution"]["outcome"],
                     "raised_by": who, "own_rows": own, "found": bool(t), "cited": bool(t) and pair not in seen,
                     "kind": t and t["kind"], "rule": t and t["rule"], "reason": t and t["reason"]})
    return rows


def by_raiser(rows):
    """{raiser: recall rows}, the Gemara first."""
    order = sorted({r["raised_by"] for r in rows}, key=lambda k: (k != GEMARA, k))
    return {k: [r for r in rows if r["raised_by"] == k] for k in order}


def echo_of(ctx, known, ends):
    """A known contradiction of the same authority this pair repeats: one end is (or, failing that, rests on) a
    known end, and the other end has the other known end's stance."""
    for direct in (True, False):
        for l in known:
            for x, y in ((l["from"], l["to"]), (l["to"], l["from"])):
                y = ctx["pos"][y]
                for e, other in ((ends[0], ends[1]), (ends[1], ends[0])):
                    hit = e["id"] == x if direct else x in premises(ctx, e["id"])
                    if hit and other["authority"] == y["authority"] and other["stance"] == y["stance"]:
                        return l["id"]
    return None


def new_candidates(m, tensions):
    ctx, known = context(m), known_links(m)
    keys = {frozenset((l["from"], l["to"])) for l in known}
    out = []
    for t in (t for t in tensions if pair_key(t["ids"]) not in keys):
        ends = [ctx["pos"][i] for i in sorted(pair_key(t["ids"]))]
        out.append(t | {"echoes": echo_of(ctx, known, ends) if len(ends) == 2 else None})
    return out


# --- across principles --------------------------------------------------

def shared_authorities(maps):
    holders = {}
    for m in maps:
        for p in m["positions"]:
            holders.setdefault(p["authority"], {}).setdefault(m["principle"]["id"], set()).add(p["stance"])
    return {a: {k: sorted(v) for k, v in by.items()} for a, by in holders.items() if len(by) > 1}


def external_conflicts(ctx, x, rows):
    """(clashing, unplaced): the authority's live rows in the mapped principle whose stance clashes with the
    proposition's, by the same rules as within a principle (a teiku safek does not clash), and, against a definite
    claim, the split rows, which a general claim with no case cannot be placed against. A split or missing stance is
    not compared, and a safek claim is not compared with a split."""
    if x.get("stance") in (None, "split"):
        return [], []
    claim = x | {"case": None, "status": "maskana"}
    rows = [p for p in rows if live(p)]
    unplaced = [p["id"] for p in rows if p["stance"] == "split" and x["stance"] in DEFINITE]
    return [p["id"] for p in rows if p["stance"] != "split" and clash(ctx, claim, p) is not None], unplaced


def target_contexts(maps):
    """(loaded maps by id, contexts for loaded principles named by any external proposition)."""
    loaded = {m["principle"]["id"]: m for m in maps}
    targets = {x["principle"] for m in maps for x in m.get("external_propositions", [])} & loaded.keys()
    return loaded, {pid: context(loaded[pid]) for pid in targets}


def external_checks(maps):
    """depends_on targets in another loaded principle: the authority's rows there, and those that clash with the
    proposition's stance, if it has one."""
    loaded, contexts = target_contexts(maps)
    out = []
    for m in maps:
        for x in m.get("external_propositions", []):
            target = loaded.get(x["principle"])
            rows = [p for p in target["positions"] if p["authority"] == x["authority"]] if target else []
            conflicts, unplaced = external_conflicts(contexts[x["principle"]], x, rows) if target else ([], [])
            out.append({"principle": m["principle"]["id"], "external": x["id"], "target": x["principle"],
                        "loaded": bool(target), "authority": x["authority"], "rows": [p["id"] for p in rows],
                        "stance": x.get("stance"), "conflicts": conflicts, "unplaced": unplaced})
    return out


def follower_commits(l, q, p):
    """Does a live link q -> p carry p's cross-principle premises onto q? A rules_like without stance_note does; a
    derivation follows_from under one reading does. Branch compatibility across the chain is checked by one_branch."""
    if not live(l):
        return False
    if l["type"] == "rules_like":
        return "stance_note" not in l
    return is_derivation(l) and not frame_gap(q, p)


def external_dependents(m):
    """(p, l2, x) for each live depends_on from a live position p to an external proposition x."""
    pos = {r["id"]: r for r in m["positions"]}
    exts = {x["id"]: x for x in m.get("external_propositions", [])}
    for l2 in m["links"]:
        if l2["type"] == "depends_on" and live(l2) and l2["from"] in pos and l2["to"] in exts:
            p, x = pos[l2["from"]], exts[l2["to"]]
            if live(p) and one_branch(p, l2):
                yield p, l2, x


def commitment(m, target, ctx, p, l2, x, q=None, l1=None):
    """One cross-principle clash for holder (q if 1-hop, else p) against x's stance in target, or None."""
    holder = q or p
    if holder["authority"] == x["authority"]:
        return None
    rows = [r for r in target["positions"] if r["authority"] == holder["authority"]]
    conflicts, unplaced = external_conflicts(ctx, x, rows)
    if not conflicts:
        return None
    target_pos = {r["id"]: r for r in target["positions"]}
    res = l1.get("premise_resolution") if l1 else None
    srcs = [s for s in (q, l1, p, l2, x, res, *(target_pos[i] for i in conflicts)) if s]
    refs = list(dict.fromkeys(r for src in srcs for r in src.get("refs", [])))
    kind = "answered" if res and res["outcome"] == "answered" else "unanswered"
    return {"principle": m["principle"]["id"], "authority": holder["authority"], "row": holder["id"],
            "link": l1["id"] if l1 else None, "link_type": l1["type"] if l1 else None,
            "follows": p["id"] if q else None, "depends_link": l2["id"], "external": x["id"],
            "target": x["principle"], "stance": x["stance"], "conflicts": conflicts, "unplaced": unplaced,
            "kind": kind, "resolution": res, "refs": refs}


def inherited_commitments(maps):
    """Cross-principle commitments through a live depends_on to an external proposition x with a stance on a loaded
    principle T: directly on p (when p's authority differs from x's), and inherited one hop by a live row q
    following p via a rules_like without stance_note or a derivation follows_from (when q's authority differs from
    x's)."""
    loaded, contexts = target_contexts(maps)
    out = []
    for m in maps:
        pos = {r["id"]: r for r in m["positions"]}
        for p, l2, x in external_dependents(m):
            target = loaded.get(x["principle"])
            if not target:
                continue
            ctx = contexts[x["principle"]]
            direct = commitment(m, target, ctx, p, l2, x)
            if direct:
                out.append(direct)
            for l1 in m["links"]:
                if l1["to"] != p["id"] or l1["from"] not in pos:
                    continue
                q = pos[l1["from"]]
                if not live(q) or not follower_commits(l1, q, p) or not one_branch(q, l1, p, l2):
                    continue
                hit = commitment(m, target, ctx, p, l2, x, q, l1)
                if hit:
                    out.append(hit)
    return out


# --- output -------------------------------------------------------------

def analyse(requested):
    """(result, {principle id: dir}) for the requested dirs; cross-principle checks use every principle. Each
    principle also carries stance_logic's snapshot, for expected.json."""
    dirs = list(dict.fromkeys(Path(d).resolve() for d in [*principle_dirs(), *requested]))
    maps = {d: load_principle(d) for d in dirs}
    result = {"principles": [], "shared_authorities": shared_authorities(maps.values()),
              "external": external_checks(maps.values()),
              "inherited_commitments": inherited_commitments(maps.values())}
    out_dirs = {}
    for d in (Path(d).resolve() for d in requested):
        m, found = maps[d], find_tensions(maps[d])
        pid = m["principle"]["id"]
        out_dirs[pid] = d
        result["principles"].append({"id": pid, "he": m["principle"]["he"], "dir": display_path(d),
                                     "recall": recall(m, found), "candidates": new_candidates(m, found),
                                     "logic": stance_logic.snapshot(m)})
    return result, out_dirs


def counts(items, key, values):
    return {v: sum(1 for i in items if i[key] == v) for v in values}


def recall_line(rows):
    hit = sum(r["found"] for r in rows)
    return f"{hit} of {len(rows)} ({100 * hit // len(rows)}%)"


def raiser_name(key, names):
    return "the Gemara" if key == GEMARA else names.get(key, key)


def row_ids(r):
    """The pair, with an end the raiser itself added starred: finding that pair is partly circular."""
    return " / ".join(f"`{e}`" + ("*" if e in r["own_rows"] else "") for e in (r["from"], r["to"]))


def found_text(r):
    return "no" if not r["found"] else "yes, via a contested premise" if r["cited"] else "yes"


def md_recall(rows, who):
    blind = sum(r["found"] and not r["own_rows"] for r in rows)
    own = f"; {blind} of those finds use no row that {who} itself reports" if any(r["own_rows"] for r in rows) else ""
    out = [f"The engine ignores the `contradicts` links and rediscovers {recall_line(rows)} of the contradictions {who} "
           f"raises{own}.", "",
           "| Known contradiction | Rows | Outcome | Found | How the engine reads it |", "|---|---|---|---|---|"]
    out += [f"| `{r['link']}` | {row_ids(r)} | {r['outcome']} | {found_text(r)} | "
            f"{(r['kind'] or '') + (': ' + r['reason'] if r['reason'] else '')} |" for r in rows]
    if any(r["own_rows"] for r in rows):
        out += ["", f"\\* A row that {who} itself reports. The engine sees it, so a pair with one is not a blind find."]
    return out


def md_recalls(rows, names):
    if not rows:
        return ["", "## Recall on known contradictions", "",
                "This map has no `contradicts` links, so there is nothing to measure recall against."]
    out = []
    for key, group in by_raiser(rows).items():
        who = raiser_name(key, names)
        title = "the Gemara's own contradictions" if key == GEMARA else f"{who}'s contradictions"
        out += ["", f"## Recall on {title}", ""] + md_recall(group, who)
    return out


def md_candidate(t):
    via = f" Link `{t['link']}`." if t["link"] else ""
    echo = f" Same shape as the known `{t['echoes']}`." if t.get("echoes") else ""
    reason = t["reason"][0].upper() + t["reason"][1:]
    return (f"- **{t['name']}** ({t['rule']}): {' vs '.join(t['ends'])}.{via} {reason}.{echo} "
            f"Refs: {'; '.join(t['refs'])}.")


SECTIONS = {
    "unanswered": ("Unanswered", "Nothing in the map separates the two rows: a real kashya, a repeat of one, or a sign "
                                 "that the map is missing a row or a condition."),
    "false_positive": ("Known false positives", "A reviewer checked these against the text. Each gives the reason, "
                                                "and the field the map would need for the engine to see it."),
    "explained": ("Explained", "Something in the map appears to separate the two rows."),
    "unchecked": ("Unchecked", "A condition may separate the two rows, but the engine cannot tell: it is a split's "
                               "plain text, or it depends on a detail that the other row's case does not record."),
    "answered": ("Answered", "One side is dropped in the map, or blocked by a defeats_inference that binds the other side."),
}

INTRO = """These are machine-generated candidates, not findings. `tools/find_tensions.py` looks for places where one authority's stances in two cases seem to clash (accepting the principle, `yesh`, in one and rejecting it, `ein`, in the other; sure in one and unsure, `safek`, in the other; or a `split` that the other case falls on the wrong side of), the way the Gemara asks a kashya, and for inferences that lean on a weak premise. It sees only what the map records: stances, who reports them, branches, statuses, conditions and links. It does not read the Gemara, so every candidate needs a reader to check it against the sugya. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- Each row is shown as `id` (stance in `case`, per whose reading, status). An id with `<=` is derived: the first row's authority, committed to the second row's stance because that authority follows it.
- **Unanswered**: nothing in the map separates the rows.
- **Known false positive**: a reviewer checked the candidate against the text and found no contradiction.
- **Explained**: something in the map appears to separate them: the reader has their own row for the other case, a premise is replaced in that reading, a structured split reading places both cases on their sides, a code rules out of a doubt the Talmud itself leaves open in that case (a Tanna's, an Amora's or the anonymous Gemara's teiku safek, from a source), a row's condition is written against a case feature (such as `law_level` or `hangs_on`) and the other row's case falls outside it, or both rows carry different plain-text conditions (there the engine only sees that the texts differ; it does not check that they exclude each other).
- **Unchecked**: a split (or split variant) whose condition is plain text may separate them, but the engine cannot place the other case on one of its sides; or a row's condition is written against a case feature that the other row's case does not record, because it was not looked up, is disputed or varies within the case (the case's `features_note` may say which), so the engine cannot tell whether it separates them.
- **Answered**: one side is rejected, reversed, hava_amina or deflected, or is blocked by a defeats_inference from the same reading, the anonymous Gemara, or a settled conclusion.
- Stances clash when one row is `yesh` and the other `ein`; when one is `safek` (the authority is unsure) and the other definite, unless the text itself leaves the safek open (teiku); or when one is `split` and the other row's case does not fall on the split's side of the same stance.
- Rules: `same_authority` (one authority, two cases), `cross_reader` (the same, across two Amoraim's readings of him), `same_case` (two of his own rulings in one case whose stances clash and that no link relates), `inherited` (through a follower, or a code that rules like one), `inference` (a follows_from or depends_on with a weak premise), `link_structure` (a link whose ends don't fit its type).
- The `contradicts` links are the known contradictions: the Gemara's own, and those a commentator such as Tosafot raises (`raised_by`). The engine never reads them; they are the answer key for the recall tables, one per raiser."""


def md_section(kind, items):
    title, intro = SECTIONS[kind]
    return ["", f"### {title} ({len(items)})", "", intro, ""] + ([md_candidate(t) for t in items] or ["None."])


def md_principle(p, shared, external, names, inherited):
    cands = p["candidates"]
    out = [f"# Tensions in {p['he']} (`{p['id']}`)", "", INTRO]
    out += md_recalls(p["recall"], names)
    out += ["", "## New candidates", "", f"{len(cands)} pairs that no `contradicts` link records: " +
            ", ".join(f"{n} {SECTIONS[k][0].lower()}" for k, n in counts(cands, "kind", KINDS).items()) + "."]
    for kind in KINDS:
        out += md_section(kind, [t for t in cands if t["kind"] == kind])
    return out + md_cross(p["id"], shared, external, names, inherited)


def external_verdict(x):
    if not x["stance"]:
        return "no stance recorded, so not compared"
    if x["stance"] == "split":
        return "split stance; not compared"
    clashing = ", ".join(f"`{r}`" for r in x["conflicts"])
    verdict = f"clashes with {clashing}" if clashing else "no live row clashes"
    unplaced = ", ".join(f"`{r}`" for r in x["unplaced"])
    return f"against its stance ({x['stance']}): {verdict}" + (f"; split rows not placed: {unplaced}" if unplaced else "")


def md_inherited_commitment(c, names):
    clashing = ", ".join(f"`{r}`" for r in c["conflicts"])
    unplaced = ", ".join(f"`{r}`" for r in c["unplaced"])
    extra = f"; split rows not placed: {unplaced}" if unplaced else ""
    refs = "; ".join(c["refs"])
    via = (f"`{c['link_type']}` `{c['follows']}`, which `depends_on` `{c['external']}`"
           if c["follows"] else f"`depends_on` `{c['external']}`")
    answer = resolution_text(c["resolution"], names, "Premise resolution") if c["resolution"] else ""
    return (f"- **{names.get(c['authority'], c['authority'])}** ({c['kind']}): `{c['row']}` ({via}, "
            f"`{c['target']}` = {c['stance']}) appears to clash in `{c['target']}` "
            f"with {clashing}{extra}.{answer} Refs: {refs}.")


def md_cross(pid, shared, external, names, inherited):
    out = ["", "## Across principles", "",
           "Rows are compared across principles only where an external proposition here records a stance on a mapped "
           "principle (directly, or inherited through `depends_on` and one hop of `rules_like` without `stance_note` or "
           "a derivation `follows_from`); the rest are pointers for a reader.", ""]
    for a, by in shared.items():
        if pid in by:
            held = ", ".join(f"`{k}` ({', '.join(v)})" for k, v in by.items())
            out.append(f"- {names.get(a, a)} has positions in {held}.")
    for x in (x for x in external if x["principle"] == pid):
        rows = ", ".join(f"`{r}`" for r in x["rows"]) or "none"
        status = f"mapped; rows there: {rows}; {external_verdict(x)}" if x["loaded"] else "not mapped yet, so not checked"
        out.append(f"- depends_on `{x['external']}` ({names.get(x['authority'], x['authority'])} on `{x['target']}`): {status}.")
    inh = [c for c in inherited if c["principle"] == pid]
    if inh:
        if out[-1] != "":
            out.append("")
        out += ["### Inherited commitments", "",
                "Machine candidates: a live row depends on (directly or one hop through a follow link) an external "
                "proposition whose stance on a mapped principle appears to clash with that authority's live rows there. "
                "Check against the text; a known answer may exist in the commentaries.",
                ""]
        out += [md_inherited_commitment(c, names) for c in inh]
    return out if out[-1] != "" else out + ["None."]


def recall_entry(r):
    return {k: r[k] for k in ("cited", "found", "kind", "raised_by", "rule")}


def candidate_id(t):
    return f"{' vs '.join(sorted(t['ids']))} ({t['rule']})"


def external_conflict_entry(x):
    return {"external": x["external"], "conflicts": sorted(x["conflicts"]), "unplaced": sorted(x["unplaced"])}


def inherited_entry(c):
    keys = ("row", "link", "follows", "depends_link", "external", "target", "kind")
    return {k: c[k] for k in keys} | {"conflicts": sorted(c["conflicts"]), "unplaced": sorted(c["unplaced"])}


def expected_snapshot(p, result):
    """Stable, id-only regression snapshot for one principle from analyse()'s result."""
    pid = p["id"]
    ext = sorted((x for x in result["external"] if x["principle"] == pid and (x["conflicts"] or x["unplaced"])),
                 key=lambda x: x["external"])
    inh = sorted((inherited_entry(c) for c in result["inherited_commitments"] if c["principle"] == pid),
                 key=lambda c: (c["row"], c["link"] or "", c["depends_link"], c["external"]))
    return {
        "candidates": {k: sorted(candidate_id(t) for t in p["candidates"] if t["kind"] == k) for k in sorted(KINDS)},
        "contradicts": {r["link"]: recall_entry(r) for r in sorted(p["recall"], key=lambda r: r["link"])},
        "cross_principle": {
            "external_conflicts": [external_conflict_entry(x) for x in ext],
            "inherited": inh,
            "shared_authorities": sorted(a for a, by in result["shared_authorities"].items() if pid in by),
        },
        "logic": p["logic"],
    }


def write_expected(result, dirs):
    for p in result["principles"]:
        path = dirs[p["id"]] / EXPECTED
        write_json(path, expected_snapshot(p, result))
        print(f"wrote {display_path(path)}", file=sys.stderr)


def write_reports(result, dirs):
    names = {k: v["name"] for k, v in read_json(AUTHORITIES).items()}
    for p in result["principles"]:
        path = dirs[p["id"]] / REPORT
        path.write_text("\n".join(md_principle(p, result["shared_authorities"], result["external"], names,
                                               result["inherited_commitments"])) + "\n")
        print(f"wrote {display_path(path)}", file=sys.stderr)


def summary(result):
    lines = []
    for p in result["principles"]:
        groups = by_raiser(p["recall"])
        rec = "; ".join(f"{k} {recall_line(g)}" for k, g in groups.items()) or "n/a (no contradicts links)"
        lines.append(f"{p['id']}: recall {rec}; new candidates {len(p['candidates'])} {counts(p['candidates'], 'kind', KINDS)}")
        lines += [f"  missed {r['link']} ({r['raised_by']})" for r in p["recall"] if not r["found"]]
    return "\n".join(lines + [f"shared authorities: {len(result['shared_authorities'])}",
                              f"inherited cross-principle commitments: {len(result['inherited_commitments'])}"])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("dirs", nargs="*", type=Path, help="principle dirs to report on (default: all)")
    ap.add_argument("--json", action="store_true", help="print the full result as JSON")
    ap.add_argument("--no-write", action="store_true", help="don't write tensions.md")
    ap.add_argument("--update-expected", action="store_true", help="rewrite each principle's expected.json")
    args = ap.parse_args(argv)
    result, dirs = analyse(args.dirs or principle_dirs())
    if not args.no_write:
        write_reports(result, dirs)
    if args.update_expected:
        write_expected(result, dirs)
    print(json.dumps(result, ensure_ascii=False, indent=1) if args.json else summary(result))


if __name__ == "__main__":
    main()
