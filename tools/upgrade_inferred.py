"""List the llm_inferred rows with the commentaries on their sources, so each can be upgraded or dropped.

Usage: python3 tools/upgrade_inferred.py docs/data/bereira [--json] [--out FILE]

A row whose evidence is our own reading (`llm_inferred`) rises to `commentator`
only when a named commentator says the same thing, quoted exactly. For every
llm_inferred position, link, link resolution and position condition, this lists
the Tosafot, Rishonim, codes and pre-modern Acharonim that Sefaria links to the
row's own refs (tools/links.py), so a research agent knows where to look. A
commentary listed here has not been read: it may say nothing about the row.

Read-only: it writes the queue to stdout or --out, never into docs/data/.
"""
import argparse
import json
from collections import defaultdict

from links import BUCKETS, bucketed_links
from mapdata import INFERRED, emit, load_principle

COMMENTARY_BUCKETS = tuple(b for b in BUCKETS if b != "bavli_parallels")


def inferred_targets(m):
    """(kind, row id, what is inferred, refs) for each llm_inferred claim in the map."""
    targets = [("position", p["id"], "stance", p["refs"]) for p in m["positions"] if p["evidence"] == INFERRED]
    targets += [("position", p["id"], "conditions", p["refs"]) for p in m["positions"]
                if p.get("conditions_evidence") == INFERRED]
    targets += [("link", l["id"], l["type"], l["refs"]) for l in m["links"] if l["evidence"] == INFERRED]
    return targets + [("link", l["id"], "resolution", l["resolution"].get("refs") or l["refs"]) for l in m["links"]
                      if l.get("resolution", {}).get("evidence") == INFERRED]


def commentaries(refs):
    """{bucket: [linked ref, ...]} for the commentaries and codes Sefaria links to any of `refs`."""
    found = defaultdict(set)
    for ref in refs:
        for b, l in bucketed_links(ref, COMMENTARY_BUCKETS):
            found[b].add(l["ref"])
    return {b: sorted(found[b]) for b in COMMENTARY_BUCKETS if found[b]}


def subject(row):
    """Whose position on which case, or which two rows a link joins."""
    return f"{row['authority']}, {row['case']}" if "authority" in row else f"{row['from']} -> {row['to']}"


def queue(m):
    rows = {r["id"]: r for r in m["positions"] + m["links"]}
    return [{"kind": kind, "id": i, "inferred": what, "subject": subject(rows[i]), "refs": refs,
             "commentaries": commentaries(refs)}
            for kind, i, what, refs in inferred_targets(m)]


def markdown(principle, items):
    lines = [f"# llm_inferred upgrade queue: {principle}", "",
             f"{len(items)} inferred claims. Each lists the commentaries linked to its own refs; none has been read.", ""]
    for it in items:
        lines.append(f"- **{it['id']}** ({it['kind']} {it['inferred']}; {it['subject']}): "
                     f"{'; '.join(it['refs'])}")
        lines += [f"  - {b}: {', '.join(refs)}" for b, refs in it["commentaries"].items()]
        lines += ["  - no linked commentary"] if not it["commentaries"] else []
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("principle_dir")
    ap.add_argument("--json", action="store_true", help="print the queue as JSON")
    ap.add_argument("--out", help="write the queue here instead of stdout (not under docs/data/)")
    args = ap.parse_args()
    m = load_principle(args.principle_dir)
    items = queue(m)
    emit(json.dumps(items, ensure_ascii=False, indent=1) if args.json else markdown(m["principle"]["id"], items), args.out)


if __name__ == "__main__":
    main()
