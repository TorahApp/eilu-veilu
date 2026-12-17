"""Search the Shulchan Arukh and Mishneh Torah for a principle's wording and report uncited hits.

Usage: python3 tools/discover_codes.py docs/data/bereira [docs/data/...] [--json] [--out FILE]

Reads each principle's `search_terms` (Hebrew phrases or regexes in principle.json),
walks every siman/seif of the four parts of the Shulchan Arukh (including the Rema's
glosses) and every chapter/halakha of the Mishneh Torah through tools/text.py's public
API and cache, and reports every matching segment with a short Hebrew snippet, the
matched term, and whether the map already cites that ref (directly or in a range).
Hits are grouped by principle and book, with uncited hits first.

It finds rulings that use the principle's wording, not rulings that apply it silently:
a missing hit means nothing. The longest match wins, so a longer term that contains a
shorter one only labels the hit. Needs the API (BAVLI_DATA_DIR must be unset).

Read-only: writes the report to stdout or --out, never into docs/data/.
"""
import argparse
import json
import re
from collections import defaultdict

from links import covers
from mapdata import cited_refs, emit, load_principle
from text import CODE_BOOKS, daf_segments, dafs

SNIPPET_RADIUS = 60


def compile_terms(m):
    """[(pattern_str, compiled_regex)] from a principle's `search_terms`."""
    terms = m["principle"].get("search_terms")
    if not terms:
        raise SystemExit(f"{m['principle']['id']}: no search_terms in principle.json")
    return [(t, re.compile(t)) for t in terms]


def best_match(he, compiled):
    """(term, Match) for the longest match of any pattern anywhere in `he`, or None."""
    hits = [(term, m) for term, rx in compiled for m in rx.finditer(he)]
    return max(hits, key=lambda tm: tm[1].end() - tm[1].start()) if hits else None


def snippet(he, match, radius=SNIPPET_RADIUS):
    """Short Hebrew window around `match`, snapped to word boundaries with ellipsis when clipped."""
    start = max(0, match.start() - radius)
    end = min(len(he), match.end() + radius)
    if start > 0 and (sp := he.find(" ", start, match.start())) != -1:
        start = sp + 1
    if end < len(he) and (sp := he.rfind(" ", match.end(), end)) != -1:
        end = sp
    body = " ".join(he[start:end].split())
    return f"{'…' if start > 0 else ''}{body}{'…' if end < len(he) else ''}"


def is_cited(ref, covered):
    """Does any cited ref in `covered` cover `ref` (exact match, range, or whole siman/chapter)?"""
    return any(covers(c, ref) for c in covered)


def iter_code_segments(books=None):
    """Yield (book, ref, he) for every segment of `books` in reading order."""
    for book in CODE_BOOKS if books is None else books:
        for unit in dafs(book):
            for loc, he in daf_segments(book, unit).items():
                yield book, f"{book} {loc}", he


def group_by_book(rows, books):
    """{book: [rows]} keeping only books with hits, in `books` order."""
    by_book = defaultdict(list)
    for row in rows:
        by_book[row["book"]].append({k: v for k, v in row.items() if k != "book"})
    return {b: by_book[b] for b in books if b in by_book}


def build_report(m, rows, books):
    uncited = [r for r in rows if not r["cited"]]
    cited = [r for r in rows if r["cited"]]
    return {
        "principle": m["principle"]["id"],
        "search_terms": list(m["principle"]["search_terms"]),
        "counts": {"total": len(rows), "uncited": len(uncited), "cited": len(cited)},
        "uncited": group_by_book(uncited, books),
        "cited": group_by_book(cited, books),
    }


def discover_all(maps, books=None):
    """Walk `books` once and build one report dict per principle in `maps`."""
    books = CODE_BOOKS if books is None else books
    specs = [(m, compile_terms(m), cited_refs(m), []) for m in maps]
    for book, ref, he in iter_code_segments(books):
        for _, compiled, covered, rows in specs:
            found = best_match(he, compiled)
            if found:
                term, match = found
                rows.append({"book": book, "ref": ref, "term": term,
                             "cited": is_cited(ref, covered), "snippet": snippet(he, match)})
    return [build_report(m, rows, books) for m, _, _, rows in specs]


def discover(m, books=None):
    return discover_all([m], books=books)[0]


def format_section(title, by_book, label):
    total = sum(len(rows) for rows in by_book.values())
    lines = [f"## {title} ({total})", ""]
    if not by_book:
        return lines + ["(none)", ""]
    for book, rows in by_book.items():
        lines += [f"### {book} ({len(rows)})", ""]
        lines += [f"- [{label}] {r['ref']} `{r['term']}`: {r['snippet']}" for r in rows]
        lines.append("")
    return lines


def markdown(report):
    c = report["counts"]
    lines = [
        f"# Code coverage: {report['principle']}",
        "",
        f"Search terms: {', '.join(report['search_terms'])}",
        f"Hits: {c['total']} total ({c['uncited']} uncited, {c['cited']} cited).",
        "",
    ]
    lines += format_section("Uncited", report["uncited"], "uncited")
    lines += format_section("Cited", report["cited"], "cited")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("principle_dirs", nargs="+", help="one or more docs/data/<principle> directories")
    ap.add_argument("--json", action="store_true", help="print the report as JSON")
    ap.add_argument("--out", help="write the report here instead of stdout (not under docs/data/)")
    args = ap.parse_args()
    reports = discover_all([load_principle(d) for d in args.principle_dirs])
    if args.json:
        payload = reports[0] if len(reports) == 1 else {"principles": reports}
        out = json.dumps(payload, ensure_ascii=False, indent=1)
    else:
        out = "\n---\n\n".join(markdown(r) for r in reports)
    emit(out, args.out)


if __name__ == "__main__":
    main()
