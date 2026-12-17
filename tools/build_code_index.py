"""Build docs/data/code_index.json and docs/data/code_index.md across all principles.

Usage: python3 tools/build_code_index.py

Indexes every direct Shulchan Arukh and Mishneh Torah location cited anywhere in
the maps (positions, links, resolutions, cases, external propositions, open
questions, and set-aside hits), grouped by work > part/book > siman/chapter >
seif/halakha. Commentaries on the codes are not indexed as base seifim, because
their second number in Sefaria is often a seif katan rather than a seif.

For each Shulchan Arukh seif in the four standard parts, includes an outbound
link to Shulchan Aruch Lab's Explorer. Even HaEzer appendices (Seder HaGet,
Seder Halitzah) use their own numbering there and receive no Lab link.
"""
import re
import urllib.parse
from collections import defaultdict

from mapdata import (AUTHORITIES, CODE_INDEX, CODE_INDEX_MD, PRINCIPLES, load_principle, plural, principle_dirs,
                     read_json, write_json)
from text import MISHNEH_TORAH, SHULCHAN_ARUKH

SA_WORK = "Shulchan Arukh"
MT_WORK = "Mishneh Torah"
WORK_ORDER = (SA_WORK, MT_WORK)
SA_PREFIX = f"{SA_WORK}, "
MT_PREFIX = f"{MT_WORK}, "
CODE_PREFIXES = (SA_PREFIX, MT_PREFIX)
CODE_REF = re.compile(r"^(Shulchan Arukh|Mishneh Torah), (.+) (\d+):(\d+)$")
# Sentence break in prose: skips single-letter abbreviations ("R.") and ellipses ("...").
SENTENCE_END = re.compile(r"(?<!\b[A-Za-z])(?<!\.)[.?!](?!\.)['\"\)\]]*\s+(?=\S)")

# Standard four parts of the Shulchan Arukh in Shulchan Aruch Lab's Explorer.
# Appendices (Even HaEzer's Seder HaGet and Seder Halitzah) have their own numbering
# there and are intentionally omitted here so no broken Lab URL is generated.
SA_LAB_BASE = "https://matanpaul.github.io/lean-shulchan-aruch/#en/read"
SA_LAB_PARTS = {
    "Orach Chayim": "oc",
    "Yoreh De'ah": "yd",
    "Even HaEzer": "eh",
    "Choshen Mishpat": "cm",
}

BOOK_ORDER = {
    SA_WORK: {b.removeprefix(SA_PREFIX): i for i, b in enumerate(SHULCHAN_ARUKH)},
    MT_WORK: {b.removeprefix(MT_PREFIX): i for i, b in enumerate(MISHNEH_TORAH)},
}
UNIT_NAMES = {SA_WORK: ("seif", "seifim"), MT_WORK: ("halakha", "halakhot")}
ROLE_LABELS = {
    "position": "position",
    "rules_like": "rules like",
    "contradicts": "contradicts",
    "opposes": "disputes",
    "alternative_reading": "alternative reading",
    "follows_from": "follows from",
    "defeats_inference": "blocks inference",
    "reverses_attribution": "reverses reading",
    "depends_on": "depends on",
    "same_dispute_as": "same dispute",
    "resolution": "resolution",
    "premise_resolution": "premise resolution",
    "external_proposition": "external proposition",
    "case": "case",
    "open_question": "open question",
    "excluded_hit": "set-aside hit",
}


def is_code_ref(ref):
    """Whether `ref` starts with a direct Shulchan Arukh or Mishneh Torah prefix."""
    return isinstance(ref, str) and ref.startswith(CODE_PREFIXES)


def parse_code_ref(ref):
    """(work, book, siman, seif) for a direct Shulchan Arukh or Mishneh Torah ref, else None."""
    m = CODE_REF.fullmatch(ref)
    return m.groups() if m else None


def lab_url(work, book, siman, seif):
    """Shulchan Aruch Lab Explorer URL for a standard four-part Shulchan Arukh seif, else None."""
    if work != SA_WORK or book not in SA_LAB_PARTS:
        return None
    if not (siman.isdigit() and seif.isdigit()):
        return None
    return f"{SA_LAB_BASE}/{SA_LAB_PARTS[book]}/{siman}/{seif}"


def torahlm_url(ref):
    book, loc = ref.rsplit(" ", 1)
    return f"https://torahlm.org/web/book/{urllib.parse.quote(book, safe=chr(39))}/r/{loc}"


def _case_fields(cases, case_id):
    if not case_id or case_id not in cases:
        return {}
    title = cases[case_id].get("title")
    return {"case": case_id, **({"case_title": title} if title else {})}


def _link_target(link, ref, positions, cases):
    """(primary_position_id, case_id) for a link citing `ref`."""
    frm, to = link["from"], link["to"]
    pos_id = None
    if frm in positions and ref in positions[frm].get("refs", []):
        pos_id = frm
    elif to in positions and ref in positions[to].get("refs", []):
        pos_id = to
    elif frm in positions:
        pos_id = frm
    elif to in positions:
        pos_id = to
    if pos_id:
        return pos_id, positions[pos_id]["case"]
    case_id = frm if frm in cases else (to if to in cases else None)
    return None, case_id


def _iter_principle_entries(m):
    """Yield (ref, entry_dict) for every direct code citation in one principle map."""
    pid = m["principle"]["id"]
    cases = {c["id"]: c for c in m["cases"]}
    positions = {p["id"]: p for p in m["positions"]}

    for p in m["positions"]:
        for ref in dict.fromkeys(p.get("refs", [])):
            if parse_code_ref(ref):
                yield ref, {
                    "principle": pid,
                    **_case_fields(cases, p["case"]),
                    "role": "position",
                    "position": p["id"],
                    "authority": p["authority"],
                    "stance": p["stance"],
                    "status": p["status"],
                }

    for l in m["links"]:
        for ref in dict.fromkeys(l.get("refs", [])):
            if parse_code_ref(ref):
                pos_id, case_id = _link_target(l, ref, positions, cases)
                yield ref, {
                    "principle": pid,
                    **_case_fields(cases, case_id),
                    "role": l["type"],
                    "link": l["id"],
                    **({"position": pos_id} if pos_id else {}),
                    "from": l["from"],
                    "to": l["to"],
                }
        for field in ("resolution", "premise_resolution"):
            res = l.get(field)
            if not isinstance(res, dict):
                continue
            for ref in dict.fromkeys(res.get("refs", [])):
                if parse_code_ref(ref):
                    pos_id, case_id = _link_target(l, ref, positions, cases)
                    yield ref, {
                        "principle": pid,
                        **_case_fields(cases, case_id),
                        "role": field,
                        "link": l["id"],
                        **({"position": pos_id} if pos_id else {}),
                        "from": l["from"],
                        "to": l["to"],
                    }

    for c in m["cases"]:
        for ref in dict.fromkeys(c.get("refs", [])):
            if parse_code_ref(ref):
                yield ref, {"principle": pid, **_case_fields(cases, c["id"]), "role": "case"}

    for x in m.get("external_propositions", []):
        for ref in dict.fromkeys(x.get("refs", [])):
            if parse_code_ref(ref):
                yield ref, {
                    "principle": pid,
                    "role": "external_proposition",
                    "external": x["id"],
                    "authority": x["authority"],
                    "claim": x["claim"],
                }

    for i, q in enumerate(m.get("open_questions", [])):
        for ref in dict.fromkeys(q.get("refs", [])):
            if parse_code_ref(ref):
                yield ref, {"principle": pid, "role": "open_question", "index": i, "text": q["q"]}

    for h in m.get("excluded_hits", []):
        ref = h["ref"]
        if parse_code_ref(ref):
            yield ref, {"principle": pid, "role": "excluded_hit", "reason": h["reason"]}


def _book_sort_key(work, book):
    order = BOOK_ORDER.get(work, {})
    return (order.get(book, len(order)), book)


def code_index(maps):
    """Group all direct Shulchan Arukh and Mishneh Torah citations by work > book > siman > seif."""
    raw = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(list))))
    for m in maps:
        for ref, entry in _iter_principle_entries(m):
            work, book, siman, seif = parse_code_ref(ref)
            raw[work][book][siman][seif].append(entry)

    out = {}
    for work in WORK_ORDER:
        if work not in raw:
            continue
        books = {}
        for book in sorted(raw[work], key=lambda b: _book_sort_key(work, b)):
            simanim = {}
            for siman in sorted(raw[work][book], key=int):
                seifim = {}
                for seif in sorted(raw[work][book][siman], key=int):
                    ref = f"{work}, {book} {siman}:{seif}"
                    url = lab_url(work, book, siman, seif)
                    seifim[seif] = {
                        "ref": ref,
                        **({"lab_url": url} if url else {}),
                        "entries": raw[work][book][siman][seif],
                    }
                simanim[siman] = seifim
            books[book] = simanim
        out[work] = books
    return {"role_labels": dict(ROLE_LABELS), "works": out}


def build_code_index():
    """The codes index across every principle listed in principles.json."""
    return code_index(load_principle(d) for d in principle_dirs())


def count_seifim(index):
    """{work: number of distinct seifim/halakhot}."""
    return {
        work: sum(len(seifim) for simanim in books.values() for seifim in simanim.values())
        for work, books in index["works"].items()
    }


def _md_case(e):
    if not e.get("case"):
        return ""
    return f"**{e['case_title']}** (`{e['case']}`)" if e.get("case_title") else f"`{e['case']}`"


def _open_question_md(text, pid):
    """Show a single-sentence open question in full, or the first sentence with a link to map.md#open-questions."""
    m = SENTENCE_END.search(text)
    if not m:
        return text
    return f"{text[:m.end()].rstrip()} ([full question]({pid}/map.md#open-questions))"


def _format_md_entry(e, auth_names, role_labels):
    role = role_labels.get(e["role"], e["role"])
    pid = f"`{e['principle']}`"
    case = _md_case(e)
    if e["role"] == "position":
        who = auth_names.get(e["authority"], e["authority"])
        return f"  - {pid} · {case}: {who}, `{e['stance']}` ({e['status']}), `{e['position']}`"
    if "link" in e:
        mid = f"{case}: " if case else ""
        return f"  - {pid} · {mid}{role} `{e['link']}` (`{e['from']}` -> `{e['to']}`)"
    if e["role"] == "case":
        return f"  - {pid} · {case} ({role})"
    if e["role"] == "external_proposition":
        who = auth_names.get(e["authority"], e["authority"])
        return f"  - {pid} · {role} `{e['external']}` ({who}): {e['claim']}"
    if e["role"] == "open_question":
        return f"  - {pid} · {role}: {_open_question_md(e['text'], e['principle'])}"
    if e["role"] == "excluded_hit":
        return f"  - {pid} · {role}: {e['reason']}"
    return f"  - {pid} · {role}"


def render_code_index_md(index, authorities=None, principles=None):
    """Render a readable markdown summary of `index`."""
    works = index["works"]
    role_labels = index.get("role_labels", ROLE_LABELS)
    auth_names = {i: a["name"] for i, a in (authorities or {}).items()}
    counts = count_seifim(index)
    summary_parts = [plural(counts.get(w, 0), *UNIT_NAMES[w]) + f" in {w}" for w in WORK_ORDER if w in works]
    n_principles = len(principles) if principles is not None else len(
        {e["principle"] for books in works.values() for simanim in books.values()
         for seifim in simanim.values() for loc in seifim.values() for e in loc["entries"]}
    )
    lines = [
        "# Codes index",
        "",
        "<!-- Generated by tools/build_code_index.py from the JSON files. Do not edit by hand. -->",
        "",
        f"Every Shulchan Arukh and Mishneh Torah location cited across {n_principles} principles: "
        + (", ".join(summary_parts) if summary_parts else "none") + ".",
        "Shulchan Arukh entries in the four standard parts also link to "
        "[Shulchan Aruch Lab](https://matanpaul.github.io/lean-shulchan-aruch/).",
    ]
    for work, books in works.items():
        one, many = UNIT_NAMES.get(work, ("entry", "entries"))
        lines += ["", f"## {work} ({plural(counts[work], one, many)})"]
        for book, simanim in books.items():
            book_count = sum(len(seifim) for seifim in simanim.values())
            lines += ["", f"### {book} ({book_count})", ""]
            for siman, seifim in simanim.items():
                for seif, loc in seifim.items():
                    links = [f"[TorahLM]({torahlm_url(loc['ref'])})"]
                    if loc.get("lab_url"):
                        links.append(f"[Shulchan Aruch Lab]({loc['lab_url']})")
                    lines.append(f"- **{siman}:{seif}** ({', '.join(links)})")
                    lines += [_format_md_entry(e, auth_names, role_labels) for e in loc["entries"]]
    return "\n".join(lines) + "\n"


def main():
    index = build_code_index()
    write_json(CODE_INDEX, index)
    md = render_code_index_md(index, read_json(AUTHORITIES), read_json(PRINCIPLES))
    CODE_INDEX_MD.write_text(md)
    print(f"wrote {CODE_INDEX} and {CODE_INDEX_MD}", count_seifim(index))


if __name__ == "__main__":
    main()
