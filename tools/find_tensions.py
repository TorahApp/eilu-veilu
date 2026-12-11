"""Find candidate contradictions (kashyot) in the maps, the way the Gemara raises them.

Usage:
  python3 tools/find_tensions.py                      # every principle in principles.json
  python3 tools/find_tensions.py docs/data/bereira    # report on these principle dirs only
  python3 tools/find_tensions.py --json               # print JSON instead of the summary
  python3 tools/find_tensions.py --no-write           # don't write docs/data/<principle>/tensions.md

Rules (all on the reassembled map from mapdata.load_principle):
- same_authority: one authority, two cases, opposite stances (yesh/ein), under
  one reading: the same reader, or a plain reading (self, stam) against a named
  reader; and no clashing branches.
- inherited: a live follows_from or depends_on between two authorities commits
  the follower to the premise's stance in the premise's case (one hop only);
  that derived row is then checked like any other.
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
differing plain-text conditions, or a split variant row), `answered` (one side is
rejected, reversed, hava_amina or deflected, or blocked by a defeats_inference
from the same reading or a settled one), or `false_positive` (listed in
KNOWN_FALSE_POSITIVES after a reviewer checked the text).

The `contradicts` links are never used as input. They are the answer key: the
report gives the recall on them, separately for each raiser (`raised_by`: the
Gemara, or a commentator such as Tosafot), and lists every other pair as a new
candidate.
Stances only compare within one principle. Across principles the report lists
shared authorities and depends_on targets for a reader to check; it always
loads every principle for that part, even when reporting on one.
"""
import argparse
import json
import sys
from itertools import combinations
from pathlib import Path

from mapdata import AUTHORITIES, DATA, clauses, condition_text, excluded_by, load_principle, principle_dirs, read_json, satisfies
from render_md import reader

REPO = DATA.parent.parent
POLARITY = {"yesh": 1, "ein": -1}
DROPPED = {"rejected", "reversed", "hava_amina", "deflected"}
BASE_READERS = {"self", "stam"}
TALMUD_ERAS = {"Tanna", "Amora"}
GEMARA = "stam"
INFERENCE_LINKS = {"follows_from", "depends_on"}
STRUCTURE_LINKS = {"opposes", "reverses_attribution", "alternative_reading", "follows_from", "depends_on",
                   "defeats_inference"}
KINDS = ("unanswered", "false_positive", "explained", "answered")
REPORT = "tensions.md"

# Candidates a reviewer checked against the text and found to be false positives,
# keyed by (principle, frozenset of the two position ids) -> {"reason", "field"}.
# `field` names what the map would need for the engine to see it without this
# list. Empty since the `hangs_on` case feature resolves the one entry it had
# (Rav Mesharshya's R. Yehuda on Kutim wine vs the poor's gleanings).
KNOWN_FALSE_POSITIVES = {}


# --- rows ---------------------------------------------------------------

def polarity(row):
    return POLARITY.get(row["stance"])


def opposed(p, q):
    a, b = polarity(p), polarity(q)
    return a is not None and b is not None and a == -b


def live(row):
    return row.get("status", "maskana") not in DROPPED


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


def frame_gap(p, q):
    """Why p and q are not under one reading, or None if they are."""
    if p["according_to"] != q["according_to"] and not (plain(p) or plain(q)):
        return "different readers"
    if p.get("branch") and q.get("branch") and p["branch"] != q["branch"]:
        return "different branches"
    return None


def context(m):
    """The map, with `contradicts` set aside as the answer key."""
    ctx = {"m": m, "pos": {p["id"]: p for p in m["positions"]},
           "links": [l for l in m["links"] if l["type"] != "contradicts"],
           "names": {a["id"]: a["name"] for a in m["authorities"]},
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
    pos, seen, todo = ctx["pos"], [], [row_id]
    while todo:
        i = todo.pop()
        if i in seen:
            continue
        seen.append(i)
        todo += [l["to"] for l in position_links(ctx, {"follows_from"})
                 if l["from"] == i and live(l) and pos[l["to"]]["authority"] == pos[i]["authority"]]
    return seen


def inherited_rows(ctx):
    """For a live A follows_from B across two authorities in one reading: A's authority, in B's case, with B's stance."""
    out = []
    for l in position_links(ctx, INFERENCE_LINKS):
        a, b = ctx["pos"][l["from"]], ctx["pos"][l["to"]]
        if a["authority"] != b["authority"] and live(l) and not frame_gap(a, b):
            out.append(b | {"id": f"{a['id']}<={b['id']}", "authority": a["authority"], "according_to": a["according_to"],
                            "status": b["status"] if not live(b) else a["status"], "branch": a.get("branch") or b.get("branch"),
                            "via": l["id"], "refs": l["refs"] + b["refs"]})
    return out


# --- explanations -------------------------------------------------------

def stance_text(ctx, row):
    who = reader(row["according_to"], ctx["names"])
    return f"`{row['id']}` ({row['stance']} in `{row['case']}`, per {who}, {row['status']})"


def shadow(ctx, p, q):
    """A live row of p's reading or branch that stands in for q: same authority and case as q."""
    keys = [k for k in ("according_to", "branch") if p.get(k) and p.get(k) != q.get(k)]
    keys = [k for k in keys if not (k == "according_to" and plain(p))]
    return next((r for k in keys for r in ctx["m"]["positions"] if same_spot(r, q["authority"], q["case"])
                 and r.get(k) == p[k] and r is not q and live(r) and not frame_gap(p, r)), None)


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
    """Do the split's structured clauses (if any) put row and other on the sides their stances claim?
    A case that lacks a feature the side names does not fit: missing features never separate rows."""
    sides = clauses(v)
    return all(satisfies(sides.get(r["stance"], {}), case_features(ctx, r)) for r in (row, other))


def scoped_variant(ctx, row, other):
    """A live split reading of row (alternative_reading) with a condition, in other's reading."""
    ids = {l["to"] if l["from"] == row["id"] else l["from"] for l in position_links(ctx, {"alternative_reading"})
           if row["id"] in (l["from"], l["to"])}
    return next((v for v in (ctx["pos"][i] for i in sorted(ids)) if live(v) and v["stance"] == "split"
                 and v.get("conditions") and not frame_gap(v, other) and split_fits(ctx, v, row, other)), None)


def by_shadow(ctx, p, q):
    for a, b in ((p, q), (q, p)):
        s = shadow(ctx, a, b)
        if s:
            return "explained", f"in the reading of `{a['id']}`, `{b['case']}` is {stance_text(ctx, s)}", [s]
        if b["id"] in ctx["pos"] and premise_shadow(ctx, a, b):
            c, s = premise_shadow(ctx, a, b)
            who = "that row itself" if s["id"] == a["id"] else stance_text(ctx, s)
            return "explained", f"`{b['id']}` rests on `{c['id']}`, which the reading of `{a['id']}` replaces with {who}", [c, s]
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


def feature_gap(ctx, r, other):
    """(feature, allowed values) where r's structured condition excludes other: other's case has a value outside it,
    or other's own condition allows none of the same values."""
    when, theirs = clauses(r).get("when", {}), clauses(other).get("when", {})
    k = excluded_by(when, case_features(ctx, other))
    k = k or next((k for k in sorted(when.keys() & theirs.keys()) if set(when[k]).isdisjoint(theirs[k])), None)
    return k and (k, when[k])


def by_features(ctx, p, q):
    for r, other in ((p, q), (q, p)):
        gap = feature_gap(ctx, r, other)
        if gap:
            k, allowed = gap
            theirs = case_features(ctx, other).get(k) or "/".join(clauses(other)["when"][k])
            return ("explained", f"by case feature `{k}`: `{r['id']}` holds only where it is {'/'.join(allowed)}, "
                                 f"and `{other['case']}` is {theirs}", [])
    return None


def by_conditions(ctx, p, q):
    """Differing condition texts, unless both rows are structured: by_features alone compares those."""
    conds = [condition_text(r) for r in (p, q)]
    if all(conds) and conds[0] != conds[1] and not (clauses(p) and clauses(q)):
        return "explained", f"by condition: '{conds[0]}' vs '{conds[1]}' (not checked for overlap)", []
    return None


def by_variant(ctx, p, q):
    for r, other in ((p, q), (q, p)):
        v = scoped_variant(ctx, r, other)
        if v:
            return "explained", f"by the split reading {stance_text(ctx, v)}: '{condition_text(v)}'", [v]
    return None


def one_sided(p, q):
    notes = [f"only `{r['id']}` is scoped ('{condition_text(r)}'); the other row is unqualified" for r in (p, q) if r.get("conditions")]
    notes += [f"`{r['id']}` is only raised as possible" for r in (p, q) if r.get("certainty") == "possible"]
    return "; ".join(notes) or "no condition, status or variant row separates the cases"


def explain(ctx, p, q):
    """(kind, reason, rows cited) for an opposed pair of one authority; the first answer wins."""
    for check in (by_shadow, by_status, by_block, by_features, by_conditions, by_variant):
        found = check(ctx, p, q)
        if found:
            return found
    return "unanswered", one_sided(p, q), []


# --- rules --------------------------------------------------------------

def tension(ctx, rule, kind, reason, rows, cited=(), link=None):
    linked = [l["refs"] for l in ctx["links"] if l["id"] == link]
    refs = list(dict.fromkeys(r for row in [*rows, *cited] for r in row["refs"]))
    refs += [r for rs in linked for r in rs if r not in refs]
    authorities = list(dict.fromkeys(r["authority"] for r in rows))
    return {"rule": rule, "kind": kind, "authorities": authorities, "name": " / ".join(ctx["names"][a] for a in authorities),
            "ids": [r["id"] for r in rows], "cited": [r["id"] for r in cited], "ends": [stance_text(ctx, r) for r in rows],
            "cases": [r["case"] for r in rows], "reason": reason, "link": link, "refs": refs}


def same_authority_tensions(ctx):
    out = []
    for p, q in combinations(ctx["rows"], 2):
        if p["authority"] == q["authority"] and p["case"] != q["case"] and opposed(p, q) and not frame_gap(p, q):
            rule = "inherited" if "via" in p or "via" in q else "same_authority"
            kind, reason, cited = explain(ctx, p, q)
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
    linked = {frozenset((l["from"], l["to"])) for l in ctx["links"]}
    pairs = [(p, q) for p, q in combinations(ctx["m"]["positions"], 2)
             if same_spot(p, q["authority"], q["case"]) and opposed(p, q) and live(p) and live(q)
             and p["according_to"] == q["according_to"] and p.get("branch") == q.get("branch")
             and frozenset((p["id"], q["id"])) not in linked]
    return [tension(ctx, "link_structure", "unanswered", "rival rows of one reading that no link connects", [p, q])
            for p, q in pairs]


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
                     "kind": t and t["kind"], "reason": t and t["reason"]})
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


def external_checks(maps):
    """depends_on targets in another loaded principle: the authority's rows there, for a reader to compare."""
    loaded = {m["principle"]["id"]: m for m in maps}
    out = []
    for m in maps:
        for x in m.get("external_propositions", []):
            target = loaded.get(x["principle"])
            rows = [p["id"] for p in target["positions"] if p["authority"] == x["authority"]] if target else []
            out.append({"principle": m["principle"]["id"], "external": x["id"], "target": x["principle"],
                        "loaded": bool(target), "authority": x["authority"], "rows": rows})
    return out


# --- output -------------------------------------------------------------

def display_path(d):
    d = Path(d).resolve()
    return str(d.relative_to(REPO)) if d.is_relative_to(REPO) else d.name


def analyse(requested):
    """(result, {principle id: dir}) for the requested dirs; cross-principle checks use every principle."""
    dirs = list(dict.fromkeys(Path(d).resolve() for d in [*principle_dirs(), *requested]))
    maps = {d: load_principle(d) for d in dirs}
    result = {"principles": [], "shared_authorities": shared_authorities(maps.values()),
              "external": external_checks(maps.values())}
    out_dirs = {}
    for d in (Path(d).resolve() for d in requested):
        m, found = maps[d], find_tensions(maps[d])
        pid = m["principle"]["id"]
        out_dirs[pid] = d
        result["principles"].append({"id": pid, "he": m["principle"]["he"], "dir": display_path(d),
                                     "recall": recall(m, found), "candidates": new_candidates(m, found)})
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
    "answered": ("Answered", "One side is dropped in the map, or blocked by a defeats_inference that binds the other side."),
}

INTRO = """These are machine-generated candidates, not findings. `tools/find_tensions.py` looks for places where one authority seems to hold opposite views in two cases (accepting the principle, `yesh`, in one and rejecting it, `ein`, in the other), the way the Gemara asks a kashya, and for inferences that lean on a weak premise. It sees only what the map records: stances, who reports them, branches, statuses, conditions and links. It does not read the Gemara, so every candidate needs a reader to check it against the sugya. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- Each row is shown as `id` (stance in `case`, per whose reading, status). An id with `<=` is derived: the first row's authority, committed to the second row's stance because that authority follows it.
- **Unanswered**: nothing in the map separates the rows.
- **Known false positive**: a reviewer checked the candidate against the text and found no contradiction.
- **Explained**: something in the map appears to separate them: the reader has their own row for the other case, a premise is replaced in that reading, a split reading limits one side, a row's condition is written against a case feature (such as `law_level` or `hangs_on`) and the other row's case falls outside it, or both rows carry different plain-text conditions (there the engine only sees that the texts differ; it does not check that they exclude each other).
- **Answered**: one side is rejected, reversed, hava_amina or deflected, or is blocked by a defeats_inference from the same reading, the anonymous Gemara, or a settled conclusion.
- Rules: `same_authority` (one authority, two cases), `inherited` (through a follower), `inference` (a follows_from or depends_on with a weak premise), `link_structure` (a link whose ends don't fit its type).
- The `contradicts` links are the known contradictions: the Gemara's own, and those a commentator such as Tosafot raises (`raised_by`). The engine never reads them; they are the answer key for the recall tables, one per raiser."""


def md_section(kind, items):
    title, intro = SECTIONS[kind]
    return ["", f"### {title} ({len(items)})", "", intro, ""] + ([md_candidate(t) for t in items] or ["None."])


def md_principle(p, shared, external, names):
    cands = p["candidates"]
    out = [f"# Tensions in {p['he']} (`{p['id']}`)", "", INTRO]
    out += md_recalls(p["recall"], names)
    out += ["", "## New candidates", "", f"{len(cands)} pairs that no `contradicts` link records: " +
            ", ".join(f"{n} {SECTIONS[k][0].lower()}" for k, n in counts(cands, "kind", KINDS).items()) + "."]
    for kind in KINDS:
        out += md_section(kind, [t for t in cands if t["kind"] == kind])
    return out + md_cross(p["id"], shared, external, names)


def md_cross(pid, shared, external, names):
    out = ["", "## Across principles", "",
           "Stances are not compared across principles. These are pointers for a reader.", ""]
    for a, by in shared.items():
        if pid in by:
            held = ", ".join(f"`{k}` ({', '.join(v)})" for k, v in by.items())
            out.append(f"- {names.get(a, a)} has positions in {held}.")
    for x in (x for x in external if x["principle"] == pid):
        rows = ", ".join(f"`{r}`" for r in x["rows"]) or "none"
        status = f"mapped; rows there: {rows}" if x["loaded"] else "not mapped yet, so not checked"
        out.append(f"- depends_on `{x['external']}` ({names.get(x['authority'], x['authority'])} on `{x['target']}`): {status}.")
    return out if out[-1] != "" else out + ["None."]


def write_reports(result, dirs):
    names = {k: v["name"] for k, v in read_json(AUTHORITIES).items()}
    for p in result["principles"]:
        path = dirs[p["id"]] / REPORT
        path.write_text("\n".join(md_principle(p, result["shared_authorities"], result["external"], names)) + "\n")
        print(f"wrote {display_path(path)}", file=sys.stderr)


def summary(result):
    lines = []
    for p in result["principles"]:
        groups = by_raiser(p["recall"])
        rec = "; ".join(f"{k} {recall_line(g)}" for k, g in groups.items()) or "n/a (no contradicts links)"
        lines.append(f"{p['id']}: recall {rec}; new candidates {len(p['candidates'])} {counts(p['candidates'], 'kind', KINDS)}")
        lines += [f"  missed {r['link']} ({r['raised_by']})" for r in p["recall"] if not r["found"]]
    return "\n".join(lines + [f"shared authorities: {len(result['shared_authorities'])}"])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("dirs", nargs="*", type=Path, help="principle dirs to report on (default: all)")
    ap.add_argument("--json", action="store_true", help="print the full result as JSON")
    ap.add_argument("--no-write", action="store_true", help="don't write tensions.md")
    args = ap.parse_args(argv)
    result, dirs = analyse(args.dirs or principle_dirs())
    if not args.no_write:
        write_reports(result, dirs)
    print(json.dumps(result, ensure_ascii=False, indent=1) if args.json else summary(result))


if __name__ == "__main__":
    main()
