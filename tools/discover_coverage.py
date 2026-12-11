"""List passages that cross-reference a principle's mapped cases but are not in its map yet.

Usage: python3 tools/discover_coverage.py docs/data/bereira [--json] [--top N] [--out FILE]

For every ref of every case, it reads the segment's cross-references (tools/links.py)
and keeps those in a report group: Bavli parallels, Tosafot, Rishonim, the
Rambam, the Shulchan Arukh and pre-modern Acharonim. It drops any the map already
cites (in a case, position, link, question or excluded hit; a range or a whole
amud counts as cited when the map cites any segment inside it) and ranks the rest
by how many mapped cases point at them. A hit is a passage to read, not a finding:
it may quote the case for another reason entirely. It also counts the undated
commentaries and codes it could not file (links.py), so nothing is dropped unseen.

Read-only: it writes the report to stdout or --out, never into docs/data/.
"""
import argparse
import json
from collections import defaultdict

from links import BUCKETS, bucketed_links, covers, undated_dropped
from mapdata import cited_refs, emit, load_principle

DEFAULT_TOP = 15


def case_hits(m):
    """{(bucket, ref): {title, cases, anchors}} over every case ref's links."""
    hits = defaultdict(lambda: {"cases": set(), "anchors": set()})
    for c in m["cases"]:
        for anchor in c["refs"]:
            for b, l in bucketed_links(anchor):
                hit = hits[(b, l["ref"])]
                hit["title"] = l["title"]
                hit["cases"].add(c["id"])
                hit["anchors"].add(anchor)
    return hits


def uncovered(hits, covered):
    """Hits none of whose segments the map cites, ranked by case count, then by ref."""
    rows = [{"bucket": b, "ref": ref, "title": h["title"], "cases": sorted(h["cases"]), "anchors": sorted(h["anchors"])}
            for (b, ref), h in hits.items() if not any(covers(ref, c) for c in covered)]
    return sorted(rows, key=lambda r: (-len(r["cases"]), r["ref"]))


def undated(m):
    """{count, titles}: the undated commentary and code links on case refs that no group takes."""
    dropped = [l for c in m["cases"] for anchor in c["refs"] for l in undated_dropped(anchor)]
    return {"count": len(dropped), "titles": sorted({l["title"] for l in dropped})}


def coverage(m):
    rows = uncovered(case_hits(m), cited_refs(m))
    return {"principle": m["principle"]["id"], "source": "Sefaria links API (refs only)",
            "queried_refs": sum(len(c["refs"]) for c in m["cases"]),
            "groups": {b: [r for r in rows if r["bucket"] == b] for b in BUCKETS}, "undated_dropped": undated(m)}


def plural(n, noun):
    return f"{n} {noun}" if n == 1 else f"{n} {noun}s"


def markdown(report, top):
    lines = [f"# Coverage queue: {report['principle']}", "",
             f"Cross-references of {report['queried_refs']} case refs that the map does not cite, "
             "ranked by how many mapped cases point at them.", ""]
    dropped = report["undated_dropped"]
    lines += [f"Left out: {plural(dropped['count'], 'undated link')} no group takes "
              f"({', '.join(dropped['titles'])}).", ""] if dropped["count"] else []
    for b, rows in report["groups"].items():
        lines += [f"## {b} ({len(rows)})", ""]
        lines += [f"- {r['ref']} [{r['title']}] ({plural(len(r['cases']), 'case')}: {', '.join(r['cases'])}; "
                  f"from {', '.join(r['anchors'])})" for r in rows[:top]]
        lines += [f"- ... {len(rows) - top} more (see --json)"] if len(rows) > top else []
        lines.append("")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("principle_dir")
    ap.add_argument("--json", action="store_true", help="print the whole report as JSON")
    ap.add_argument("--top", type=int, default=DEFAULT_TOP, help="rows per group in the Markdown report")
    ap.add_argument("--out", help="write the report here instead of stdout (not under docs/data/)")
    args = ap.parse_args()
    report = coverage(load_principle(args.principle_dir))
    emit(json.dumps(report, ensure_ascii=False, indent=1) if args.json else markdown(report, args.top), args.out)


if __name__ == "__main__":
    main()
