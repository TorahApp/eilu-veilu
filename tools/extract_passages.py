"""List every Bavli segment whose Hebrew contains a term.

Usage: python3 tools/extract_passages.py ברירה > docs/data/bereira/passages.json
Output is refs plus Hebrew text; it is regenerated locally and not committed.
It is a literal string search: it finds the term, not the idea. A sugya that
applies the principle without naming it (or names it in another form) is
missed, so the hit list is a starting point, not the full set of sugyot.
"""
import json
import sys

from text import TRACTATES, daf_segments, dafs


def hits(term):
    for tractate in TRACTATES:
        for daf in dafs(tractate):
            for loc, he in daf_segments(tractate, daf).items():
                if term in he:
                    yield {"ref": f"{tractate} {loc}", "he": he}


if __name__ == "__main__":
    json.dump(list(hits(sys.argv[1])), sys.stdout, ensure_ascii=False, indent=1)
