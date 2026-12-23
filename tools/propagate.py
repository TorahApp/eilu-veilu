"""Simulate a counterfactual: what follows in a map if one reading holds, or falls.

Usage:
  python3 tools/propagate.py docs/data/bereira --assume p_yehuda_sage_ulla
  python3 tools/propagate.py docs/data/bereira --assume p_yehuda_kutim_wineskin --json
  python3 tools/propagate.py docs/data/bereira --drop p_yehuda_kutim_stam      # repeatable, may mix

This is a simulation, not the text. It adds nothing to the map and reads only
the links the map already cites; every hop it reports carries that link's refs
and quote, so a reader can check whether the Gemara's step really carries over.

Rules (the viewer's docs/propagate.js mirrors them; test_propagate checks they agree):
- An assumed row is taken as the conclusion, whatever its status; a teiku stays a doubt the text leaves open.
- It pushes aside only the live rows its own links displace: those it blocks
  (defeats_inference) or swaps (reverses_attribution), whatever that link's
  status. Nothing is pushed aside without such a link: two readings of one
  authority in one case may coexist, so the simulation infers no rival.
- A dropped row falls (and is reported as dropped, even if an assumed row also pushes it aside).
- Fixed point, falling: a live row whose live depends_on link points at a
  fallen row falls with it (collapsed): it commits to what fell.
- Fixed point, support: a live row whose live follows_from link, with basis
  `derivation` (the default), points at a row that fell or lost its own
  support, loses its support (unsupported). The Gemara's proof for it is gone;
  nothing refutes it, so it stays standing. A follows_from link with basis
  `agreement` (the row has its own source; the Gemara notes it matches the
  other) carries nothing.
- Each collapse or loss records the shortest chain of links back to the row that first fell: a row that
  falls counts its own chain, so a loss through it is not preferred to a shorter path.
- A live code whose live rules_like target (with no stance_note) fell is
  unmoored: its ruling stands, but the reading it is cited against is pushed aside.
- find_tensions runs on the map before and after (fallen rows as rejected,
  unsupported rows as contested, assumed rows as maskana), and the unanswered
  tensions are compared. A tension that touches an unsupported row is never
  reported as resolved: that row still stands.

Limits:
- It follows links downward only, from a premise to what rests on it. Assuming
  a row does not assume its premises, and dropping a row does not drop them.
- The depends_on links in the maps point at external propositions (claims about
  another principle). The simulation cannot assume or drop those; it lists the
  ones an assumed row commits to (external_premises).
- Only unanswered tensions are compared. One that the finder leaves unchecked (a
  plain-text split, or a detail a case does not record) is not reported.
"""
import argparse
import json
from pathlib import Path

from find_tensions import find_tensions, live
from mapdata import is_derivation, load_principle
from render_md import reader

NOTICE = "Simulation, not the text: what the map's own links imply if the assumption holds."
DISPLACES = ("defeats_inference", "reverses_attribution")


# --- scenario -------------------------------------------------------------

def check_scenario(pos, assume, drop):
    unknown = [i for i in (*assume, *drop) if i not in pos]
    both = set(assume) & set(drop)
    if unknown:
        raise SystemExit(f"not a position in this map: {', '.join(unknown)}")
    if both:
        raise SystemExit(f"both assumed and dropped: {', '.join(sorted(both))}")


def live_links(m, types):
    return [l for l in m["links"] if l["type"] in types and live(l)]


def displaced_by(m, pos, p):
    """[(row id, rule, link id)]: the live rows p's own displacing links point at, whatever those links' status."""
    return [(l["to"], l["type"], l["id"]) for l in m["links"]
            if l["type"] in DISPLACES and l["from"] == p["id"] and l["to"] in pos and live(pos[l["to"]])]


def supersede(m, pos, assume):
    """{row id: {id, by, rule, link}} for the rows the assumptions push aside."""
    out = {}
    for a in assume:
        for i, rule, link in displaced_by(m, pos, pos[a]):
            out.setdefault(i, {"id": i, "by": a, "rule": rule, "link": link})
    clash = [i for i in assume if i in out]
    if clash:
        raise SystemExit(f"the assumptions push each other aside: {', '.join(clash)}")
    return out


# --- propagation -----------------------------------------------------------

def carries(l):
    """Whether a link passes a premise's fall on: every depends_on, and a follows_from that is a derivation."""
    return l["type"] == "depends_on" or is_derivation(l)


def leaning(m, pos, types):
    return [l for l in live_links(m, types) if l["from"] in pos and l["to"] in pos and carries(l)]


def hop(l, before):
    """The record for l's from row, one link further from the root than `before` (None: l's premise is a root)."""
    return {"id": l["from"], "premise": l["to"], "root": before["root"] if before else l["to"],
            "via_chain": [l["id"], *(before["via_chain"] if before else [])]}


def depth(record):
    """How many links a seed already lies from its root: 0 for a root."""
    return len(record["via_chain"]) if record else 0


def spread(pos, leans, seeds, skip):
    """{row id: record} for live rows outside `skip` that lean on a seed, found in rounds so each chain is shortest.
    seeds: {row id: its own record, or None for a root}. A seed joins the round of its own depth, so a chain through
    a seed that is already far from its root does not beat a shorter one."""
    known, out = dict(seeds), {}
    last = max(map(depth, seeds.values()), default=0)
    d, frontier = 0, {i for i, r in seeds.items() if depth(r) == 0}
    while frontier or d < last:
        found = {}
        for l in leans:
            a = l["from"]
            if l["to"] in frontier and a not in skip and a not in known and a not in found and live(pos[a]):
                found[a] = hop(l, known[l["to"]])
        known |= found
        out |= found
        d += 1
        frontier = set(found) | {i for i, r in seeds.items() if depth(r) == d}
    return out


def standing(rules, pos, fallen, code):
    """The live rows, other than the fallen ones, that `code` still rules like."""
    return [l["to"] for l in rules if l["from"] == code and l["to"] not in fallen and live(pos[l["to"]])]


def unmoor(m, pos, fallen):
    """[{id, target_id, link_id, still_backed_by}] for live codes whose rules_like target fell."""
    rules = [l for l in live_links(m, ("rules_like",)) if not l.get("stance_note") and l["from"] in pos and l["to"] in pos]
    return [{"id": l["from"], "target_id": l["to"], "link_id": l["id"], "still_backed_by": standing(rules, pos, fallen, l["from"])}
            for l in rules if l["to"] in fallen and l["from"] not in fallen and live(pos[l["from"]])]


def external_premises(m, pos, assume):
    """[{id, link_id, to}]: the external propositions an assumed row commits to, which the simulation cannot follow."""
    return [{"id": l["from"], "link_id": l["id"], "to": l["to"]} for l in m["links"]
            if l["type"] == "depends_on" and l["from"] in assume and l["to"] not in pos]


def propagate(m, assume=(), drop=()):
    """The graph consequences of a scenario, without tensions: superseded, dropped, collapsed, unsupported, unmoored."""
    pos = {p["id"]: p for p in m["positions"]}
    assume, drop = list(dict.fromkeys(assume)), list(dict.fromkeys(drop))
    check_scenario(pos, assume, drop)
    superseded = {i: s for i, s in supersede(m, pos, assume).items() if i not in drop}  # a dropped row is reported once
    roots = set(superseded) | set(drop)
    collapsed = spread(pos, leaning(m, pos, ("depends_on",)), dict.fromkeys(roots), roots | set(assume))
    fallen = roots | set(collapsed)
    unsupported = spread(pos, leaning(m, pos, ("depends_on", "follows_from")), dict.fromkeys(roots) | collapsed,
                         fallen | set(assume))
    return {"superseded": superseded, "dropped": drop, "collapsed": collapsed, "unsupported": unsupported,
            "unmoored": unmoor(m, pos, fallen), "external": external_premises(m, pos, assume), "fallen": sorted(fallen)}


# --- tensions before and after ----------------------------------------------

def retired(l, fallen, now):
    """A link the scenario leaves between dead rows: it starts at a fallen row, or ends at one from a row already dead."""
    return l["from"] in fallen or (l["to"] in fallen and l["from"] in now and not live(now[l["from"]]))


def settled(row):
    """An assumed row's status: the conclusion, except that a doubt the text leaves open (teiku) stays open."""
    return "teiku" if row.get("status") == "teiku" else "maskana"


def projected(m, assume, fallen, unsupported):
    """The map as the scenario leaves it: assumed rows concluded (a teiku stays teiku), fallen rows rejected,
    unsupported rows contested, and the links left between dead rows retired, so they are not reported as live
    links between dead rows."""
    pos = {p["id"]: p for p in m["positions"]}
    status = {i: "contested" for i in unsupported} | {i: settled(pos[i]) for i in assume} | {i: "rejected" for i in fallen}
    rows = [p | {"status": status[p["id"]]} if p["id"] in status else p for p in m["positions"]]
    now = {p["id"]: p for p in rows}
    return m | {"positions": rows, "links": [l | {"status": "rejected"} if retired(l, fallen, now) else l for l in m["links"]]}


def tension_key(t):
    return t["rule"], tuple(t["ids"]), tuple(t["cited"]), t["link"]


def unanswered(tensions):
    return {tension_key(t): t for t in tensions if t["kind"] == "unanswered"}


def touches(t, rows):
    """Whether tension t involves one of rows (an inherited row counts as its follower's)."""
    return any(i.split("<=")[0] in rows for i in t["ids"])


def brief(t, now=None):
    out = {k: t[k] for k in ("rule", "ids", "reason", "refs")}
    return out | ({"now": now} if now else {})


def tension_diff(m, assume, fallen, unsupported):
    before, after = find_tensions(m), find_tensions(projected(m, assume, fallen, unsupported))
    kind_after = {tension_key(t): t["kind"] for t in after}
    old, new = unanswered(before), unanswered(after)
    return {"tensions_resolved": [brief(t, kind_after.get(k, "gone")) for k, t in old.items()
                                  if k not in new and not touches(t, unsupported)],
            "tensions_opened": [brief(t) for k, t in new.items() if k not in old]}


# --- the result --------------------------------------------------------------

def link_card(l):
    return {k: l.get(k) for k in ("id", "type", "from", "to", "refs", "quote_he", "evidence", "basis")}


def traversed(m, g):
    chains = [*g["collapsed"].values(), *g["unsupported"].values()]
    used = {s["link"] for s in g["superseded"].values()} | {i for c in chains for i in c["via_chain"]}
    used |= {u["link_id"] for u in g["unmoored"]} | {x["link_id"] for x in g["external"]}
    return {l["id"]: link_card(l) for l in m["links"] if l["id"] in used}


def chain_rows(records):
    return [{k: c[k] for k in ("id", "premise", "root", "via_chain")} for c in records.values()]


def simulate(m, assume=(), drop=()):
    g = propagate(m, assume, drop)
    assume = list(dict.fromkeys(assume))
    return {"principle": m["principle"]["id"], "notice": NOTICE, "scenario": {"assume": assume, "drop": g["dropped"]},
            "superseded_rows": [{"id": s["id"], "by": s["by"], "rule": s["rule"], "by_link": s["link"]}
                                for s in g["superseded"].values()],
            "dropped_rows": [{"id": i} for i in g["dropped"]],
            "collapsed_rows": chain_rows(g["collapsed"]), "unsupported_rows": chain_rows(g["unsupported"]),
            "unmoored_codes": g["unmoored"], "external_premises": g["external"],
            **tension_diff(m, assume, set(g["fallen"]), set(g["unsupported"])), "links": traversed(m, g)}


# --- text output ---------------------------------------------------------------

class Text:
    """Plain-text lines for a simulation result."""

    def __init__(self, m, r):
        self.pos, self.links, self.r = {p["id"]: p for p in m["positions"]}, r["links"], r
        self.names = {a["id"]: a["name"] for a in m["authorities"]}

    def row(self, i):
        p = self.pos[i]
        return f"{i} ({p['authority']}, {p['case']}, {p['stance']}, per {reader(p['according_to'], self.names)}, {p['status']})"

    def hop(self, link_id):
        l = self.links[link_id]
        return f"    {l['from']} {l['type']} {l['to']}: {l['quote_he']} [{'; '.join(l['refs'])}]"

    def superseded(self, x):
        return [f"  {self.row(x['id'])}: {x['rule']} by {x['by']}", self.hop(x["by_link"])]

    def chain(self, x):
        n = len(x["via_chain"])
        return [f"  {self.row(x['id'])}: premise {x['premise']} ({n} {'hop' if n == 1 else 'hops'} from {x['root']})"] + \
            [self.hop(i) for i in x["via_chain"]]

    def unmoored(self, x):
        backers = ", ".join(x["still_backed_by"]) or "nothing"
        return [f"  {self.row(x['id'])} rules like {x['target_id']}, which falls; still backed by {backers}",
                self.hop(x["link_id"])]

    def external(self, x):
        return [f"  {x['id']} depends on {x['to']}, outside this map: not followed", self.hop(x["link_id"])]

    @staticmethod
    def tension(t):
        return [f"  {t['rule']}: {' / '.join(t['ids'])}: {t['reason']}" + (f" (now {t['now']})" if "now" in t else "")]

    @staticmethod
    def section(title, items, line):
        return [f"\n{title} ({len(items)})"] + ([x for i in items for x in line(i)] or ["  none"])

    def lines(self):
        r, s = self.r, self.r["scenario"]
        head = [f"SIMULATION ({r['principle']}): assume {', '.join(s['assume']) or '-'}; drop {', '.join(s['drop']) or '-'}", NOTICE]
        parts = [("Superseded", r["superseded_rows"], self.superseded), ("Collapsed (falls)", r["collapsed_rows"], self.chain),
                 ("Unsupported (loses its proof)", r["unsupported_rows"], self.chain),
                 ("Unmoored codes", r["unmoored_codes"], self.unmoored),
                 ("External premises not followed", r["external_premises"], self.external),
                 ("Unanswered tensions resolved", r["tensions_resolved"], self.tension),
                 ("Unanswered tensions opened", r["tensions_opened"], self.tension)]
        return head + [x for title, items, line in parts for x in self.section(title, items, line)] + self.premise_note()

    def premise_note(self):
        """find_tensions reads every live link into a fallen row as a premise that is rejected, including a row
        that only loses its proof and a follows_from that is mere agreement. Say so where it shows."""
        fallen = {*self.r["scenario"]["drop"], *(x["id"] for x in self.r["superseded_rows"]),
                  *(x["id"] for x in self.r["collapsed_rows"])}
        if any(f"premise `{i}` is rejected" in t["reason"] for t in self.r["tensions_opened"] for i in fallen):
            return ["  (Each \"premise ... is rejected\" line is a link into a row that falls. It repeats a row listed "
                    "above as losing its support, or marks an agreement link, whose row keeps its own source.)"]
        return []


def summary(m, r):
    return "\n".join(Text(m, r).lines())


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("dir", type=Path, help="principle dir, e.g. docs/data/bereira")
    ap.add_argument("--assume", action="append", default=[], metavar="POS_ID", help="take this row as the conclusion")
    ap.add_argument("--drop", action="append", default=[], metavar="POS_ID", help="take this row as fallen")
    ap.add_argument("--json", action="store_true", help="print the result as JSON")
    args = ap.parse_args(argv)
    if not args.assume and not args.drop:
        ap.error("give at least one --assume or --drop")
    m = load_principle(args.dir)
    r = simulate(m, args.assume, args.drop)
    print(json.dumps(r, ensure_ascii=False, indent=1) if args.json else summary(m, r))


if __name__ == "__main__":
    main()
