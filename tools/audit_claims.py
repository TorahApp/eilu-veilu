"""Build a blind audit queue: each row with the text around its sources, our notes left out.

Usage: python3 tools/audit_claims.py docs/data/bereira [--only-inferred] [--codes-only] [--case CASE] [--out FILE]

Prints one JSON object per line, for every position and link (filtered by the
options): its claim fields, `quote_he`, and `context_he`, the cited segments with
one segment before and three after (tools/text.py). Each context segment has a
`role`: `cited` by the row, cited by its `resolution`, or `context`. `note`,
`stance_note` and a resolution's `note` are left out, so a reviewer grades the
claim against the text without our reasoning. `flags` lists what a mechanical
pass can see:

- rema_gloss_risk: a row whose quote is the Shulchan Arukh's or the Rema's cites a
  seif with a gloss marker (the word הגה). Whose words the quote is: the link's
  `raised_by` or the row's `according_to` when either names an authority, else the
  row's authority, else (for a link) its `from` end's. `quote_after_gloss` for the
  Shulchan Arukh and `quote_before_gloss` for the Rema mean the quote may be the
  other's words (a quote that starts at the marker is after it). A Shulchan Arukh
  quote is also listed, neutrally, for any other gloss in its seif ("gloss in seif
  (quote before it)"). Unmarked glosses (Yoreh De'ah 234:71) are not caught.
- post_refutation_risk: a maskana position whose Bavli source is followed, within
  three segments on the same amud, by a refutation marker (תיובתא, מתקיף, אלא אמר)
  in a segment the row does not cite itself.
- multi_ref_quote_mismatch: a row cites three or more refs, and its quote is in
  none of them, or some refs are not near any ref holding the quote (another
  book, chapter or siman, or an amud not next to it), so check they belong. A
  commentary on the Talmud page, the Mishneh Torah or the Shulchan Arukh counts as
  sitting at the text it comments on, and the Beit Yosef at the Shulchan Arukh's
  siman of the same number; the Ran on the Rif (a Rif folio) sits nowhere on the daf.

A flag is a place to look, not an error. Read-only: nothing is written under docs/data/.
"""
import argparse
import json
import re

from mapdata import CODES, INFERRED, emit, load_principle
from text import AMUD, TRACTATES, loc_key, segment_hebrew, segment_window

BLIND = {"note", "stance_note"}  # our reasoning, hidden from the reviewer
GLOSS = re.compile(r"(?<![\u05d0-\u05ea])הגה(?![\u05d0-\u05ea])")  # the word, not נהגה or הגהת
REFUTATION = re.compile(r"תיובתא|מתקיף|אלא אמר")
SHULCHAN_ARUKH = "Shulchan Arukh, "
GLOSS_RISK = {"shulchan_arukh": "after", "rema": "before"}  # where each one's quote may be the other's words
READERS = ("raised_by", "according_to")  # fields that say whose words a row quotes, when they name an authority
NOT_AN_AUTHORITY = {None, "self", "stam"}
CODE_ROWS = CODES | {"rema"}  # --codes-only: the codes and the Rema's glosses on the Shulchan Arukh
FOLLOWING = 3
MULTI_REF = 3
# 'Maggid Mishneh on ' before a base text: the Mishneh Torah, the Shulchan Arukh, or a daf (whose ref then has
# daf:segment:comment). Not ' on ' inside a title ('Rest on a Holiday'), nor the Ran on the Rif's folio (two parts).
COMMENTARY_ON = re.compile(rf"^.+? on (?=Mishneh Torah, |Shulchan Arukh, |(?:{'|'.join(TRACTATES)}) \d+[ab]:\d+:\d+$)")
BEIT_YOSEF = re.compile(r"^Beit Yosef, ")  # on the Tur, whose simanim the Shulchan Arukh keeps


def role(ref, refs, resolution_refs):
    """`cited` by the row, `resolution`, both (`cited+resolution`), or `context`."""
    roles = [name for name, group in (("cited", refs), ("resolution", resolution_refs)) if ref in group]
    return "+".join(roles) or "context"


def ref_order(ref):
    """(book, numbers of its place) so segments sort in reading order: 'Gittin 25b:3' -> ('Gittin', (51, 3))."""
    book, loc = ref.rsplit(" ", 1)
    return book, loc_key(loc)


def context(refs, resolution_refs=()):
    """The cited segments and their neighbours, each once and in reading order within each book (books in the
    order first cited), marking which the row or its resolution cites."""
    window = {r: he for ref in [*refs, *resolution_refs] for r, he in segment_window(ref, after=FOLLOWING)}
    books = list(dict.fromkeys(ref_order(r)[0] for r in window))
    ordered = sorted(window, key=lambda r: (books.index(ref_order(r)[0]), ref_order(r)[1]))
    return [{"ref": r, "role": role(r, refs, resolution_refs), "he": window[r]} for r in ordered]


def quoted_authority(row):
    """Whose words the quote is: who raised the link or whose reading the row is, when that names an authority;
    else the row's own authority, or for a link the authority of its `from` end."""
    reader = next((row[f] for f in READERS if row.get(f) not in NOT_AN_AUTHORITY), None)
    return reader or row.get("authority") or row.get("ends", {}).get("from", {}).get("authority")


def gloss_place(text, quote):
    """'before' or 'after' the seif's gloss marker (a quote starting at it is after), 'unfound' when the quote is not
    in the seif, or None when the seif has no marker."""
    gloss = GLOSS.search(text)
    if not gloss:
        return None
    at = text.find(quote)
    return "unfound" if at < 0 else "after" if at >= gloss.start() else "before"


def gloss_label(place, who):
    """The flag for a quote at `place` by `who`: its risk by name, any other place neutrally for the Shulchan Arukh
    (whose seif holds a gloss), or None."""
    if place == GLOSS_RISK[who]:
        return f"quote_{place}_gloss"
    if who != "shulchan_arukh":
        return None
    return "gloss in seif" if place == "unfound" else f"gloss in seif (quote {place} it)"


def rema_gloss_risk(row):
    """Shulchan Arukh refs of a row quoting the Shulchan Arukh or the Rema whose seif has a gloss marker, and where
    the quote sits. A Rema quote before the marker is a risk; a Shulchan Arukh quote before it still gets the
    neutral label, so a reader checks the seif."""
    who = quoted_authority(row)
    if who not in GLOSS_RISK:
        return None
    places = [(ref, gloss_place(segment_hebrew(ref), row["quote_he"])) for ref in row["refs"]
              if ref.startswith(SHULCHAN_ARUKH)]
    hits = [f"{ref}: {label}" for ref, place in places if place and (label := gloss_label(place, who))]
    return hits or None


def post_refutation_risk(row):
    """Refutation markers in the FOLLOWING segments after any cited Bavli ref of a maskana position, skipping the
    segments the row cites. Links are left out: one without a status is not a maskana claim."""
    if row.get("kind") != "position" or row["status"] != "maskana":
        return None
    hits = {f"{r}: {m}" for ref in row["refs"] if ref.rsplit(" ", 1)[0] in TRACTATES
            for r, he in segment_window(ref, before=0, after=FOLLOWING) if r not in row["refs"]
            for m in REFUTATION.findall(he)}
    return sorted(hits) or None


def place(ref):
    """(book, amud number or chapter) of a ref, a commentary placed at the text it comments on:
    'Tosafot on Gittin 25b:1:3' -> ('Gittin', 51), 'Maggid Mishneh on Mishneh Torah, Divorce 9:19:1' -> (..., '9'),
    'Beit Yosef, Even HaEzer 131:6:1' -> ('Shulchan Arukh, Even HaEzer', '131')."""
    book, loc = BEIT_YOSEF.sub(SHULCHAN_ARUKH, COMMENTARY_ON.sub("", ref)).rsplit(" ", 1)
    first = loc.split(":")[0]
    return book, loc_key(first)[0] if AMUD.fullmatch(first) else first


def adjacent(a, b):
    """Same chapter or siman, or the same or the next amud (a sugya that runs over the page)."""
    (book_a, at_a), (book_b, at_b) = place(a), place(b)
    return book_a == book_b and (at_a == at_b or isinstance(at_a, int) and isinstance(at_b, int) and abs(at_a - at_b) == 1)


def multi_ref_quote_mismatch(row):
    """For a row of MULTI_REF or more refs: its quote is in none, or some refs are not adjacent to any ref holding it."""
    if len(row["refs"]) < MULTI_REF:
        return None
    holding = [r for r in row["refs"] if row["quote_he"] in (segment_hebrew(r) or "")]
    if not holding:
        return f"quote in none of {len(row['refs'])} refs"
    away = [r for r in row["refs"] if not any(adjacent(r, h) for h in holding)]
    return f"quote in {', '.join(holding)}; elsewhere: {', '.join(away)}" if away else None


FLAGS = {"rema_gloss_risk": rema_gloss_risk, "post_refutation_risk": post_refutation_risk,
         "multi_ref_quote_mismatch": multi_ref_quote_mismatch}


def flags(row):
    return {name: hit for name, check in FLAGS.items() if (hit := check(row))}


def blind(row):
    """The row without our notes; a resolution keeps its outcome and sources, not its reasoning."""
    out = {k: v for k, v in row.items() if k not in BLIND}
    if "resolution" in row:
        out["resolution"] = {k: v for k, v in row["resolution"].items() if k not in BLIND}
    return out


def position_item(p):
    return {"kind": "position"} | blind(p)


def end(row_id, positions, cases, externals):
    """A link end as the reviewer needs it: a position's authority, case and stance, a case's id, or an external
    proposition's authority, principle and claim."""
    if row_id in positions:
        return {f: positions[row_id][f] for f in ("authority", "case", "stance")}
    if row_id in externals:
        return {f: externals[row_id][f] for f in ("authority", "principle", "claim")}
    return {"case": row_id} if row_id in cases else None


def link_item(l, positions, cases, externals):
    """A link, with each end's authority, case and stance (or case, for a link between cases, or an external
    proposition's claim, for a depends_on link), so the reviewer needs no other file."""
    ends = {k: e for k in ("from", "to") if (e := end(l[k], positions, cases, externals))}
    return {"kind": "link"} | blind(l) | {"ends": ends}


def inferred(item):
    """Is any part of the item our own reading: the row, its conditions or its resolution?"""
    tiers = (item["evidence"], item.get("conditions_evidence"), item.get("resolution", {}).get("evidence"))
    return INFERRED in tiers


def wanted(item, args):
    """Does the item pass the --only-inferred, --codes-only and --case filters?"""
    ends = item.get("ends", {}).values()
    authorities = {item.get("authority")} | {e.get("authority") for e in ends}
    cases = {item.get("case")} | {e.get("case") for e in ends}
    return (not args.only_inferred or inferred(item)) and (not args.codes_only or bool(authorities & CODE_ROWS)) \
        and (not args.case or args.case in cases)


def audit_items(m, args):
    positions, cases = {p["id"]: p for p in m["positions"]}, {c["id"] for c in m["cases"]}
    externals = {x["id"]: x for x in m.get("external_propositions", [])}
    items = [position_item(p) for p in m["positions"]] + [link_item(l, positions, cases, externals) for l in m["links"]]
    return [i | {"context_he": context(i["refs"], i.get("resolution", {}).get("refs", [])), "flags": flags(i)}
            for i in items if wanted(i, args)]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("principle_dir")
    ap.add_argument("--only-inferred", action="store_true",
                    help="only rows whose evidence, conditions or resolution is llm_inferred")
    ap.add_argument("--codes-only", action="store_true", help="only Rambam, Shulchan Arukh and Rema rows and their links")
    ap.add_argument("--case", help="only rows about this case, links between cases included")
    ap.add_argument("--out", help="write the JSONL here instead of stdout (not under docs/data/)")
    args = ap.parse_args()
    items = audit_items(load_principle(args.principle_dir), args)
    emit("".join(json.dumps(i, ensure_ascii=False) + "\n" for i in items), args.out)


if __name__ == "__main__":
    main()
