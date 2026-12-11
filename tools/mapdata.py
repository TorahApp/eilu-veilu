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
AUTHORITIES = DATA / "authorities.json"
PRINCIPLES = DATA / "principles.json"
PRINCIPLE_FIELDS = ("id", "he", "en", "stances")
OPTIONAL_PRINCIPLE_FIELDS = ("feature_schema",)
LISTS = ("open_questions", "excluded_hits", "external_propositions")
CODES = {"rambam", "shulchan_arukh"}  # SCHEMA.md, "Codes": the only authorities a rules_like link starts from


def read_json(path):
    return json.loads(Path(path).read_text())


def write_json(path, data):
    """Pretty-printed, one field per line, so diffs stay small."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")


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
        {l["resolution"].get("according_to") for l in m["links"] if "resolution" in l}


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
