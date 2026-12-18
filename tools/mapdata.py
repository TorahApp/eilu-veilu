"""Read and write the split map files in docs/data/.

Layout (SCHEMA.md):
  docs/data/authorities.json                  {id: {name, he, era, sage?}}, shared by all principles
  docs/data/principles.json                   [{id, he, en}], the viewer's picker
  docs/data/<principle>/principle.json        principle fields, ordered `cases`, open_questions, ...
  docs/data/<principle>/cases/<case_id>.json  {case, positions, links}

load_principle() reassembles one principle into the single-dict shape the
checker and renderer work on: {principle, authorities, cases, positions, links,
open_questions, excluded_hits, external_propositions}.
"""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "docs" / "data"
REPO = DATA.parent.parent
LEAN = REPO / "lean"
LEAN_PACKAGE = "EiluVeilu"


def lean_module(principle_id):
    """The Lean module name for a principle: ein_adam -> EinAdam."""
    return "".join(w.capitalize() for w in principle_id.split("_"))


def lean_path(principle_id):
    return LEAN / LEAN_PACKAGE / f"{lean_module(principle_id)}.lean"
AUTHORITIES = DATA / "authorities.json"
AUTHORITY_INDEX = DATA / "authority_index.json"
CODE_INDEX = DATA / "code_index.json"
CODE_INDEX_MD = DATA / "code_index.md"
PRINCIPLES = DATA / "principles.json"
EXPECTED = "expected.json"
PRINCIPLE_FIELDS = ("id", "he", "en", "stances")
OPTIONAL_PRINCIPLE_FIELDS = ("feature_schema", "feature_labels", "search_terms")
LISTS = ("open_questions", "excluded_hits", "external_propositions")
CODES = {"rambam", "shulchan_arukh"}  # SCHEMA.md, "Codes": the only authorities a rules_like link starts from
INFERRED = "llm_inferred"  # the evidence tier for our own reading
DROPPED = {"rejected", "reversed", "hava_amina", "deflected"}
BASES = ("derivation", "agreement")
BASE_READERS = {"self", "stam"}  # the plain reading: the authority's own words and the anonymous Gemara
POLARITY = {"yesh": 1, "ein": -1}
DEFINITE = set(POLARITY)


def live(row):
    return row.get("status", "maskana") not in DROPPED


def is_derivation(link):
    """A follows_from link whose basis is derivation (the default when absent)."""
    return link["type"] == "follows_from" and link.get("basis", BASES[0]) == BASES[0]


def stances_clash(a, b):
    """Two stances that cannot both hold of one authority with nothing to separate them: yesh against ein, or a
    definite stance against safek (sure in one case, unsure in the other). Split is placed per case by the callers."""
    pair = {a, b}
    return pair == DEFINITE or ("safek" in pair and len(pair & DEFINITE) == 1)


def gemara_doubt(row):
    """A safek the text itself leaves open (teiku): the doubt is the Gemara's, not a stance set against his others."""
    return row["stance"] == "safek" and row["status"] == "teiku"


def one_branch(*rows):
    """At most one distinct non-empty branch across every element of a chain."""
    return len({r.get("branch") for r in rows if r.get("branch")}) <= 1


def branch_clash(p, q):
    return not one_branch(p, q)


def display_path(d):
    d = Path(d).resolve()
    return str(d.relative_to(REPO)) if d.is_relative_to(REPO) else d.name


def plural(n, one, many=None):
    return f"{n} {one if n == 1 else (many or f'{one}s')}"


def read_json(path):
    return json.loads(Path(path).read_text())


def format_json(data):
    """Pretty-printed, one field per line, so diffs stay small."""
    return json.dumps(data, ensure_ascii=False, indent=1) + "\n"


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(format_json(data))


def case_path(principle_dir, case_id):
    return Path(principle_dir) / "cases" / f"{case_id}.json"


def case_files(principle_dir):
    return sorted((Path(principle_dir) / "cases").glob("*.json"))


def principle_dirs():
    return [DATA / p["id"] for p in read_json(PRINCIPLES)]


def authority_rows(registry):
    """The registry as rows with their ids, in registry order."""
    return [{**a, "id": i} for i, a in registry.items()]


def used_authority_ids(m):
    """Every authority a principle names: as holder, as reader (of a position or a rules_like link), as who raised a
    kashya, or as the source of an answer."""
    rows = m["positions"] + m.get("external_propositions", [])
    return {r["authority"] for r in rows} | {p["according_to"] for p in m["positions"]} | \
        {l.get("raised_by") for l in m["links"]} | {l.get("according_to") for l in m["links"]} | \
        {l[k].get("according_to") for l in m["links"] for k in ("resolution", "premise_resolution") if k in l}


def assemble(principle, case_docs, registry):
    """One dict in the old map.json shape, authorities filtered to those used."""
    m = {
        "principle": {k: principle[k] for k in (*PRINCIPLE_FIELDS, *OPTIONAL_PRINCIPLE_FIELDS) if k in principle},
        "cases": [d["case"] for d in case_docs],
        "positions": [p for d in case_docs for p in d["positions"]],
        "links": [l for d in case_docs for l in d["links"]] + principle.get("links", []),
    } | {k: principle[k] for k in LISTS if k in principle}
    used = used_authority_ids(m)
    return {"authorities": [a for a in authority_rows(registry) if a["id"] in used]} | m


def load_principle(principle_dir):
    principle = read_json(Path(principle_dir) / "principle.json")
    case_docs = [read_json(case_path(principle_dir, c)) for c in principle["cases"]]
    return assemble(principle, case_docs, read_json(AUTHORITIES))


def authority_index(maps):
    """{authority_id: {principle_id: [live stances]}} for every authority with positions in at least one principle.
    Principles follow map order; stances follow each principle's declared order, then not_this_principle. An authority
    whose rows in a principle are all dropped keeps the principle with an empty list."""
    out = {}
    for m in maps:
        pid = m["principle"]["id"]
        order = [*m["principle"]["stances"], "not_this_principle"]
        by_auth = {}
        for p in m["positions"]:
            held = by_auth.setdefault(p["authority"], set())
            if live(p):
                held.add(p["stance"])
        for auth, held in by_auth.items():
            ordered = [s for s in order if s in held] + sorted(held - set(order))
            out.setdefault(auth, {})[pid] = ordered
    return dict(sorted(out.items()))


def build_authority_index():
    """The authority index across every principle listed in principles.json."""
    return authority_index(load_principle(d) for d in principle_dirs())


# --- conditions and case features (SCHEMA.md, v0.6) ----------------------

def condition_text(row):
    """A row's conditions as prose: the string itself, or the `text` of a structured condition."""
    c = row.get("conditions")
    return c.get("text") if isinstance(c, dict) else c


def clauses(row):
    """{stance or 'when': {feature: [values]}} from a structured condition; {} for none or a plain string."""
    c = row.get("conditions")
    return {k: v for k, v in c.items() if k != "text"} if isinstance(c, dict) else {}


def satisfies(clause, features):
    """Does the case positively set every feature the clause names, to an allowed value? Missing is not a match."""
    return all(k in features and features[k] in allowed for k, allowed in clause.items())


def excluded_by(clause, features):
    """The first feature the case has whose value the clause does not allow, or None."""
    return next((k for k, allowed in clause.items() if k in features and features[k] not in allowed), None)


# --- read-only reports (coverage, audit, upgrade queues) -----------------

def cited_refs(m):
    """Every ref the map already cites anywhere, its excluded search hits included."""
    rows = m["cases"] + m["positions"] + m["links"] + m.get("external_propositions", []) + m["open_questions"] + \
        [l[k] for l in m["links"] for k in ("resolution", "premise_resolution") if k in l]
    return {r for row in rows for r in row.get("refs", [])} | {h["ref"] for h in m["excluded_hits"]}


def write_report(path, text):
    """Write a report anywhere but docs/data/: reports only propose edits, they never make them."""
    path = Path(path).resolve()
    if path.is_relative_to(DATA):
        raise SystemExit(f"refusing to write a report into {DATA.name}/: {path.name}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text if text.endswith("\n") else text + "\n")


def emit(text, out=None):
    """A report to `out` (outside docs/data/) or to stdout."""
    if out:
        write_report(out, text)
    else:
        print(text, end="" if text.endswith("\n") else "\n")
