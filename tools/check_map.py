"""Validate a principle's map files in docs/data/<principle>/ against SCHEMA.md.

Usage: python3 tools/check_map.py docs/data/bereira
Prints every problem and exits 1 if there are any.

It first checks the file layout: every case listed in principle.json has its
file and vice versa, file names match case ids, each position and link sits in
its case's file, and every authority in authorities.json is used by some
principle. On the reassembled map it then checks shape, ids, that every ref exists, that each quote occurs in its
refs, and that a row's evidence tier fits whose reading it is. It cannot check
that a quote supports the claim, that a link's direction is right, or that the
map is complete.
"""
import re
import sys
from collections import Counter
from pathlib import Path

from mapdata import (AUTHORITIES, authority_rows, CODES, DATA, PRINCIPLES, case_files, case_path, clauses, excluded_by,
                     load_principle, principle_dirs, read_json, used_authority_ids)
from text import TRACTATES, segment_hebrew

STATUSES = {"maskana", "hava_amina", "rejected", "reversed", "deflected", "contested", "teiku"}
TIERS = {"explicit", "amora_attributes", "stam_attributes", "commentator", "llm_inferred"}
OUTCOMES = {"answered", "teyuvta", "teiku", "open"}
ERAS = {"Tanna", "Amora", "Rishon", "Acharon"}
CERTAINTIES = {"possible", "asserted"}
LINK_ENDS = {
    "follows_from": "positions", "opposes": "positions", "contradicts": "positions",
    "defeats_inference": "positions", "reverses_attribution": "positions",
    "alternative_reading": "positions", "depends_on": "positions",
    "same_dispute_as": "cases", "rules_like": "positions",
}
SAME_AUTHORITY_AND_CASE = {"reverses_attribution", "alternative_reading"}
RULES_LIKE_TIERS = {"explicit", "commentator"}
RULES_LIKE_ONLY = ("according_to", "stance_note")
EXTERNAL_STANCES = {"yesh", "ein", "split", "safek"}  # an external proposition's optional stance on its principle
SPLIT_SIDES = {"yesh", "ein"}  # a split code may rule like either side, each in its own domain
REQUIRED = {
    "authorities": {"id", "name", "he", "era"},
    "cases": {"id", "summary", "refs"},
    "positions": {"id", "authority", "case", "stance", "according_to", "status", "evidence", "refs", "quote_he"},
    "links": {"id", "type", "from", "to", "refs", "quote_he", "evidence"},
    "open_questions": {"q", "refs"},
    "excluded_hits": {"ref", "reason"},
    "external_propositions": {"id", "principle", "claim", "authority", "refs", "quote_he"},
}
OPTIONAL_SECTIONS = {"external_propositions"}
TRACTATE = f"({'|'.join(TRACTATES)})"
MISHNEH_TORAH = r"Mishneh Torah, [A-Z][A-Za-z' ]+"
SA_SECTION = "(Orach Chayim|Yoreh De'ah|Even HaEzer|Choshen Mishpat)"
SHULCHAN_ARUKH = f"Shulchan Arukh, {SA_SECTION}"
RAMBAM_COMMENTARIES = "(Maggid Mishneh|Kessef Mishneh|Lechem Mishneh|Mishneh LaMelech|Sha'ar HaMelekh)"
SA_COMMENTARIES = "(Siftei Kohen|Turei Zahav|Me'irat Einayim|Beur HaGra|Be'ur HaGra|Ketzot HaChoshen|Be'er HaGolah)"
LOC = r"\d+(:\d+){1,2}"
REF = re.compile("^(" + "|".join([
    rf"{TRACTATE} \d+[ab]:\d+",
    # Commentary printed on the Talmud page (Ran on Nedarim): daf, Gemara segment, comment.
    rf"(Rashi|Tosafot|Ran) on {TRACTATE} \d+[ab]:\d+:\d+",
    rf"Ran on {TRACTATE} \d+[ab]:\d+",  # Ran on the Rif (e.g. Gittin): the folio is the Rif's, not the Talmud's; then the comment
    rf"{MISHNEH_TORAH} \d+:\d+",
    rf"{RAMBAM_COMMENTARIES} on {MISHNEH_TORAH} \d+:\d+:\d+",
    rf"{SHULCHAN_ARUKH} \d+:\d+",
    rf"Beit Yosef, {SA_SECTION} \d+:\d+:\d+",
    rf"{SA_COMMENTARIES} on {SHULCHAN_ARUKH} {LOC}",
    rf"(Magen Avraham|Mishnah Berurah) \d+:\d+",
]) + ")$")


def preflight(m):
    """Missing top-level keys or row fields. The deeper checks assume there are none."""
    errors = [f"missing top-level key {k}" for k in ["principle", *REQUIRED] if k not in m and k not in OPTIONAL_SECTIONS]
    errors += [f"principle: missing {f}" for f in ("id", "he", "en", "stances") if f not in m.get("principle", {})]
    for section, fields in REQUIRED.items():
        for i, row in enumerate(m.get(section, [])):
            errors += [f"{section}[{i}] ({row.get('id', '?')}): missing {f}" for f in sorted(fields - row.keys())]
    return errors


def check_source(label, refs, quote=None, require_quote=True):
    """Every ref well-formed and present; the quote (required unless told otherwise) inside one of them."""
    if not isinstance(refs, list) or not refs:
        return [f"{label}: no refs"]
    bad = [r for r in refs if not REF.match(r)]
    if bad:
        return [f"{label}: malformed ref {r}" for r in bad]
    texts = [segment_hebrew(r) for r in refs]
    errors = [f"{label}: missing ref {r}" for r, t in zip(refs, texts) if t is None]
    if require_quote and not quote:
        errors.append(f"{label}: no quote_he")
    elif quote and not any(quote in t for t in texts if t):
        errors.append(f"{label}: quote not in its refs: {quote}")
    return errors


def tier_fits(evidence, according_to, eras):
    """Does the evidence tier match whose reading it is? `eras` maps authority id to era."""
    era = eras.get(according_to)
    return {
        "explicit": according_to == "self",
        "amora_attributes": era == "Amora",
        "stam_attributes": according_to == "stam",
        "commentator": era in {"Rishon", "Acharon"},
        "llm_inferred": True,
    }[evidence]


def attribution_errors(label, row, eras, field="according_to"):
    """Is `field` (whose reading the row is) a known reader, and does the row's evidence tier fit it?"""
    reader, evidence = row.get(field), row["evidence"]
    if evidence not in TIERS:
        return [f"{label}: bad evidence {evidence}"]
    if reader is not None and reader not in eras and reader not in {"self", "stam"}:
        return [f"{label}: bad {field} {reader}"]
    return [] if tier_fits(evidence, reader, eras) else [f"{label}: evidence {evidence} does not fit {field} {reader}"]


def rules_like_errors(label, l, eras):
    """Only rules_like says whose reading the link is: the code's own words (explicit) or a named commentator."""
    if l["type"] != "rules_like":
        return [f"{label}: only rules_like has {k}" for k in RULES_LIKE_ONLY if k in l]
    if "according_to" not in l:
        return [f"{label}: rules_like needs according_to"]
    if l["evidence"] not in RULES_LIKE_TIERS:
        return [f"{label}: rules_like evidence must be one of {sorted(RULES_LIKE_TIERS)}"]
    return attribution_errors(label, l, eras)


def raised_by_errors(label, l, eras):
    """Only a contradicts link says who raised it; unset means the Gemara (`stam`)."""
    if l["type"] != "contradicts":
        return [] if "raised_by" not in l else [f"{label}: only contradicts has raised_by"]
    if not isinstance(l.get("raised_by", "stam"), str):
        return [f"{label}: raised_by must be an authority id, self or stam, not {l['raised_by']!r}"]
    return attribution_errors(label, l | {"raised_by": l.get("raised_by", "stam")}, eras, field="raised_by")


def is_text(x):
    return isinstance(x, str) and x.strip() != ""


def check_feature_schema(schema):
    """`feature_schema` maps each feature name to its allowed values: non-empty, unique strings."""
    if not isinstance(schema, dict):
        return ["principle: feature_schema must map feature names to lists of values"]
    return [f"principle: feature {k} needs a list of unique, non-empty string values" for k, v in schema.items()
            if not is_text(k) or not isinstance(v, list) or not v or not all(map(is_text, v)) or len(set(v)) != len(v)]


def feature_errors(label, features, schema):
    """Unknown feature names or values. A case need not set every feature."""
    if not isinstance(features, dict):
        return [f"{label}: features must map feature names to values"]
    return [f"{label}: unknown feature {k}" if k not in schema else f"{label}: bad value {v!r} for feature {k}"
            for k, v in features.items() if k not in schema or v not in schema[k]]


def check_case(c, schema):
    label = f"case {c['id']}"
    errors = check_source(label, c["refs"], require_quote=False)
    if "features" in c:
        errors += feature_errors(label, c["features"], schema)
    return errors + optional_text_errors(label, c, ("title", "features_note")) + title_errors(label, c)


def optional_text_errors(label, row, fields):
    """Each optional field, when present, is a non-empty string."""
    return [f"{label}: empty {f}" for f in fields if not is_text(row.get(f, "x"))]


TITLE_WORDS = range(2, 6)


def title_errors(label, row):
    """A title, when present, is a short label of two to five words."""
    title = row.get("title")
    if not is_text(title) or len(title.split()) in TITLE_WORDS:
        return []
    return [f"{label}: title {title!r} is not two to five words"]


def clause_errors(label, name, clause, schema):
    """A clause maps features to the values it allows: {feature: [values]}."""
    if not isinstance(clause, dict) or not clause:
        return [f"{label}: conditions.{name} must map features to lists of values"]
    lists = [f"{label}: conditions.{name}.{k} must be a non-empty list" for k, v in clause.items()
             if not isinstance(v, list) or not v]
    return lists or [e for k, vs in clause.items() for v in vs
                     for e in feature_errors(f"{label}: conditions.{name}", {k: v}, schema)]


def structured_condition_errors(label, p, schema, features):
    """{when, text}, or {yesh, ein, text} on a split stance; every feature in the schema; consistent with its case."""
    c = p["conditions"]
    expected = {"yesh", "ein"} if p["stance"] == "split" else {"when"}
    if not is_text(c.get("text")) or set(c) - {"text"} != expected:
        return [f"{label}: structured conditions on a {p['stance']} stance need text and exactly {sorted(expected)}"]
    errors = [e for k in sorted(expected) for e in clause_errors(label, k, c[k], schema)]
    if errors:
        return errors
    if p["stance"] == "split":
        yesh, ein = c["yesh"], c["ein"]
        if not any(set(yesh[k]).isdisjoint(ein[k]) for k in yesh.keys() & ein.keys()):
            errors.append(f"{label}: conditions.yesh and conditions.ein must exclude each other on some feature")
        if excluded_by(yesh, features) and excluded_by(ein, features):
            errors.append(f"{label}: its own case fits neither conditions.yesh nor conditions.ein")
    elif excluded_by(c["when"], features):
        errors.append(f"{label}: conditions.when excludes its own case on {excluded_by(c['when'], features)}")
    return errors


def condition_errors(label, p, schema, features):
    """A plain string, or a structured condition written against the principle's feature_schema."""
    c = p["conditions"]
    if isinstance(c, str):
        return [] if is_text(c) else [f"{label}: empty conditions"]
    if not isinstance(c, dict):
        return [f"{label}: conditions must be a string or an object"]
    return structured_condition_errors(label, p, schema, features)


def check_position(p, m, eras, cases):
    label = f"position {p['id']}"
    stances = set(m["principle"]["stances"]) | {"not_this_principle"}
    checks = [
        (p["authority"] in eras, f"unknown authority {p['authority']}"),
        (p["case"] in cases, f"unknown case {p['case']}"),
        (p["stance"] in stances, f"bad stance {p['stance']}"),
        (p["status"] in STATUSES, f"bad status {p['status']}"),
        ("conditions" not in p or p.get("conditions_evidence") in TIERS, "conditions need conditions_evidence"),
        (p.get("certainty", "asserted") in CERTAINTIES, f"bad certainty {p.get('certainty')}"),
        (p.get("branch", "x") != "", "empty branch"),
    ]
    errors = check_source(label, p["refs"], p["quote_he"]) + attribution_errors(label, p, eras)
    if "conditions" in p and p["case"] in cases:
        errors += condition_errors(label, p, m["principle"].get("feature_schema", {}), cases[p["case"]])
    return errors + [f"{label}: {msg}" for ok, msg in checks if not ok]


def check_resolution(label, res, eras):
    label = f"{label} resolution"
    if res.get("outcome") not in OUTCOMES:
        return [f"{label}: outcome must be one of {sorted(OUTCOMES)}"]
    missing = [k for k in ("evidence", "note") if k not in res]
    if missing:
        return [f"{label}: missing {', '.join(missing)}"]
    return check_source(label, res.get("refs"), require_quote=False) + attribution_errors(label, res, eras)


def endpoint_checks(link_type, a, b):
    same = a["authority"] == b["authority"] and a["case"] == b["case"]
    return [
        (link_type != "contradicts" or a["authority"] == b["authority"], "contradicts needs one authority"),
        (link_type != "opposes" or (a["case"] == b["case"] and a["authority"] != b["authority"]),
         "opposes needs one case, two authorities"),
        (link_type not in SAME_AUTHORITY_AND_CASE or same, f"{link_type} needs one authority and one case"),
        (link_type != "rules_like" or (a["case"] == b["case"] and a["authority"] != b["authority"]),
         "rules_like needs one case, two authorities"),
    ]


def rules_like_from_code(link_type, a):
    """A rules_like link records a code's ruling, so its `from` row must be a code's."""
    return [(link_type != "rules_like" or a["authority"] in CODES,
             f"rules_like must start at a code ({', '.join(sorted(CODES))}), not {a['authority']}")]


def stances_agree(code, target):
    return code == target or (code == "split" and target in SPLIT_SIDES)


def rules_like_stances(l, a, b):
    """A code that rules like a row of another stance says why in `stance_note`, and only then has one."""
    if l["type"] != "rules_like":
        return []
    agree, has_note = stances_agree(a["stance"], b["stance"]), "stance_note" in l
    joins = f"rules_like joins stance {a['stance']} to stance {b['stance']}"
    return [
        (agree or is_text(l.get("stance_note")), f"{joins}: say why in stance_note"),
        (not has_note or is_text(l["stance_note"]), "stance_note must be non-empty text"),
        (not (agree and has_note), f"{joins}, which agree: drop stance_note"),
    ]


def check_link(l, nodes, eras):
    label = f"link {l['id']}"
    errors = check_source(label, l["refs"], l["quote_he"])
    kind = LINK_ENDS.get(l["type"])
    if kind is None:
        return errors + [f"{label}: bad type {l['type']}"]
    targets = nodes[kind] | (nodes["external"] if l["type"] == "depends_on" else {})
    ends_ok = l["from"] in nodes[kind] and l["to"] in targets
    checks = [
        (ends_ok, f"{l['type']} must join two {kind}"),
        (l["from"] != l["to"], "a link cannot join a row to itself"),
        (l["evidence"] in TIERS, f"bad evidence {l['evidence']}"),
        (l.get("status", "maskana") in STATUSES, f"bad status {l.get('status')}"),
        ((l["type"] == "contradicts") == ("resolution" in l), "contradicts, and only contradicts, has a resolution"),
    ]
    if ends_ok and kind == "positions" and l["to"] in nodes["positions"]:
        a, b = nodes["positions"][l["from"]], nodes["positions"][l["to"]]
        checks += endpoint_checks(l["type"], a, b) + rules_like_from_code(l["type"], a) + rules_like_stances(l, a, b)
    if "resolution" in l:
        errors += check_resolution(label, l["resolution"], eras)
    if l["evidence"] in TIERS:
        errors += raised_by_errors(label, l, eras) + rules_like_errors(label, l, eras)
    return errors + [f"{label}: {msg}" for ok, msg in checks if not ok]


def check_external(x, eras):
    label = f"external {x['id']}"
    errors = check_source(label, x["refs"], x["quote_he"])
    checks = [(x["authority"] in eras, f"unknown authority {x['authority']}"),
              ("stance" not in x or (isinstance(x["stance"], str) and x["stance"] in EXTERNAL_STANCES), f"bad stance {x.get('stance')}")]
    return errors + [f"{label}: {msg}" for ok, msg in checks if not ok]


def check_ids(m):
    sections = ("authorities", "cases", "positions", "links", "external_propositions")
    ids = Counter(x["id"] for k in sections for x in m.get(k, []))
    triples = Counter((l["from"], l["type"], l["to"]) for l in m["links"])
    return [f"duplicate id {i}" for i, n in ids.items() if n > 1] + \
           [f"duplicate link {t}" for t, n in triples.items() if n > 1]


def check_authorities(m):
    path = DATA / "sages.json"
    known = read_json(path)["sages"] if path.exists() else {}
    return [f"authority {a['id']}: bad era {a['era']}" for a in m["authorities"] if a["era"] not in ERAS] + \
           [f"authority {a['id']}: sage {a['sage']} not in sages.json (run tools/build_sages.py)"
            for a in m["authorities"] if a.get("sage") and a["sage"] not in known]


def check_unused(m):
    case_used = {p["case"] for p in m["positions"]} | {e for l in m["links"] for e in (l["from"], l["to"])}
    return [f"unused case {c['id']}" for c in m["cases"] if c["id"] not in case_used]


def check_registry():
    """Every authority in authorities.json is valid and used by at least one principle."""
    registry = read_json(AUTHORITIES)
    used = set().union(*(used_authority_ids(load_principle(d)) for d in principle_dirs()))
    return [f"authorities.json: {i} is used by no principle" for i in registry if i not in used] + \
           [f"authorities.json: {i} has a different embedded id {a['id']}" for i, a in registry.items()
            if a.get("id", i) != i] + \
           check_authorities({"authorities": authority_rows(registry)})


def check_principles_list(principle_dir, principle):
    """principles.json lists each principle once, matching its directory and principle.json."""
    entries = read_json(PRINCIPLES)
    errors = [f"principles.json: {i} listed twice" for i, n in Counter(e["id"] for e in entries).items() if n > 1]
    if Path(principle_dir).resolve().name != principle["id"]:
        errors.append(f"principle.json: id {principle['id']} does not match its directory {Path(principle_dir).name}")
    entry = next((e for e in entries if e["id"] == principle["id"]), None)
    if entry is None:
        return errors + [f"principles.json: {principle['id']} is not listed"]
    return errors + [f"principles.json: {principle['id']} {k} differs from principle.json"
                     for k in ("he", "en") if entry.get(k) != principle.get(k)]


def check_case_files(principle_dir, listed):
    """principle.json `cases` and the files in cases/ name the same cases, once each."""
    on_disk = {p.stem for p in case_files(principle_dir)}
    return [f"principle.json: case {c} listed twice" for c, n in Counter(listed).items() if n > 1] + \
           [f"principle.json: case {c} has no file {case_path(principle_dir, c).name}" for c in listed if c not in on_disk] + \
           [f"cases/{c}.json: not listed in principle.json cases" for c in sorted(on_disk - set(listed))]


def misfiled_links(label, links, home, owner):
    """Links whose `from` endpoint does not belong to `home` (a case id, or None for the principle file)."""
    return [f"{label}: link {l['id']} starts at unknown {l['from']}" if l["from"] not in owner else
            f"{label}: link {l['id']} belongs in the file of its from endpoint {l['from']}"
            for l in links if l["from"] not in owner or owner[l["from"]] != home]


def check_case_doc(path, doc, owner):
    label = f"cases/{path.name}"
    if doc["case"]["id"] != path.stem:
        return [f"{label}: holds case {doc['case']['id']}, not {path.stem}"]
    stray = [f"{label}: position {p['id']} is about case {p['case']}" for p in doc["positions"] if p["case"] != path.stem]
    return stray + misfiled_links(label, doc["links"], path.stem, owner)


def endpoint_owners(principle, docs):
    """Which file each possible link `from` lives in: a case id, or None for the principle file."""
    owner = {x["id"]: None for x in principle.get("external_propositions", [])}
    for d in docs:
        owner |= {d["case"]["id"]: d["case"]["id"]} | {p["id"]: p["case"] for p in d["positions"]}
    return owner


def check_layout(principle_dir):
    """Problems with how the map is split into files. load_principle assumes there are none."""
    principle = read_json(Path(principle_dir) / "principle.json")
    errors = check_principles_list(principle_dir, principle)
    errors += check_case_files(principle_dir, principle.get("cases", []))
    docs = {p: read_json(p) for p in case_files(principle_dir)}
    owner = endpoint_owners(principle, docs.values())
    errors += [e for p, d in docs.items() for e in check_case_doc(p, d, owner)]
    return errors + misfiled_links("principle.json", principle.get("links", []), None, owner)


def check_map(m):
    errors = preflight(m)
    if errors:
        return errors
    eras = {a["id"]: a["era"] for a in m["authorities"]}
    schema = m["principle"].get("feature_schema", {})
    errors = check_feature_schema(schema)
    if errors:
        return errors
    cases = {c["id"]: c.get("features", {}) for c in m["cases"]}
    externals = {x["id"]: x for x in m.get("external_propositions", [])}
    nodes = {"positions": {p["id"]: p for p in m["positions"]}, "cases": cases, "external": externals}
    return (
        check_ids(m) + check_unused(m) + check_authorities(m)
        + [e for c in m["cases"] for e in check_case(c, schema)]
        + [e for p in m["positions"] for e in check_position(p, m, eras, cases)]
        + [e for l in m["links"] for e in check_link(l, nodes, eras)]
        + [e for x in externals.values() for e in check_external(x, eras)]
        + [e for i, q in enumerate(m["open_questions"])
           for e in check_source(f"open question {i}", q["refs"], require_quote=False)]
        + [e for h in m["excluded_hits"] for e in check_source(f"excluded hit {h['ref']}", [h["ref"]], require_quote=False)]
    )


if __name__ == "__main__":
    errors = check_layout(sys.argv[1])
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    m = load_principle(sys.argv[1])
    errors = check_registry() + check_map(m)
    print("\n".join(errors) or "OK")
    print({k: len(m.get(k, [])) for k in ("authorities", "cases", "positions", "links", "external_propositions")})
    sys.exit(1 if errors else 0)
