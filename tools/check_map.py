"""Validate a principle's map files in docs/data/<principle>/ against SCHEMA.md.

Usage: python3 tools/check_map.py docs/data/bereira
Prints every problem and exits 1 if there are any.

It first checks the file layout: every case listed in principle.json has its
file and vice versa, file names match case ids, each position and link sits in
its case's file, and every authority in authorities.json is used by some
principle. On the reassembled map it then checks shape, ids, that every ref exists, that each quote occurs in its
refs, that each quote is at least two words (or a Gemara term, or names a sage),
that a symmetric link is stored in one direction only, that a row's evidence
tier fits whose reading it is, and that the viewer's START table
(docs/index.html) parses cleanly and names real rows. It cannot check
that a quote supports the claim, that a link's direction is right, or that the
map is complete.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

from build_code_index import build_code_index, is_code_ref, parse_code_ref, render_code_index_md
from mapdata import (AUTHORITIES, AUTHORITY_INDEX, CODE_INDEX, CODE_INDEX_MD, CODES, DATA, EXPECTED, PRINCIPLES,
                     authority_rows, build_authority_index, case_files, case_path, clauses, excluded_by, format_json,
                     is_derivation, load_principle, principle_dirs, read_json, used_authority_ids)
from export_lean import stale_lean
from stance_logic import stale_outputs
from text import TRACTATES, segment_hebrew

VIEWER = DATA.parent / "index.html"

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
SYMMETRIC_LINKS = {"opposes", "same_dispute_as", "alternative_reading"}  # stored once, in one direction
HEBREW_WORD = re.compile(r"[\u05d0-\u05ea][\u05d0-\u05ea\"'״׳]*")
QUOTE_MARKS = "\"'״׳"  # may close a quoted word ('״איפוך״'); stripped before the word is checked
MIN_QUOTE_WORDS = 2
# One-word quotes that still pin the link: the Gemara's own terms for raising, pressing or settling one.
ONE_WORD_TERMS = {"ורמינהי", "ורמינהו", "תניתוה", "איפוך", "כתנאי", "לטעמיה", "לטעמייהו", "ולטעמיה", "ולטעמייהו",
                  "תיובתא", "קשיא", "תיקו", "ותסברא", "לימא", "מיתיבי"}
MIN_NAME_LETTERS = 3  # a one-word quote of a shorter name (רב, כרב) says too little to pin the row
# Letters that may prefix a sage's name in a one-word quote: וכדרבא, דרבא, כרבא, לרבא. Not ה or מ, which would let
# ordinary words through (הרבה, מרבה).
NAME_PREFIX = "[ודכל]{0,3}"
HONORIFICS = {"רבי", "רבן", "מר"}  # titles that name no one in particular, even where an authority is called by one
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
YERUSHALMI = f"Jerusalem Talmud ({TRACTATE}|Challah|Terumot)"  # Challah and Terumot have no Bavli
MISHNEH_TORAH = r"Mishneh Torah, [A-Z][A-Za-z', ]+"
SA_SECTION = "(Orach Chayim|Yoreh De'ah|Even HaEzer|Choshen Mishpat)"
SHULCHAN_ARUKH = f"Shulchan Arukh, {SA_SECTION}"
RAMBAM_COMMENTARIES = "(Maggid Mishneh|Kessef Mishneh|Lechem Mishneh|Mishneh LaMelech|Sha'ar HaMelekh|Hasagot HaRaavad|Migdal Oz)"
SA_COMMENTARIES = "(Siftei Kohen|Turei Zahav|Me'irat Einayim|Beur HaGra|Be'ur HaGra|Ketzot HaChoshen|Be'er HaGolah|Nekudot HaKesef)"
LOC = r"\d+(:\d+){1,2}"
REF = re.compile("^(" + "|".join([
    rf"{TRACTATE} \d+[ab]:\d+",
    # Commentary printed on the Talmud page (Ran on Nedarim): daf, Gemara segment, comment.
    rf"(Rashi|Rashbam|Tosafot|Ran) on {TRACTATE} \d+[ab]:\d+:\d+",
    # Ran (e.g. Gittin), Nimukei Yosef, Shiltei HaGiborim and Rabbeinu Yonah on the Rif: folio, then comment. The others: daf, comment
    rf"(Ran|Nimukei Yosef|Shiltei HaGiborim|Tosafot Rid|Tosafot HaRosh|Tosafot Yeshanim|Shita Mekubetzet|Rabbeinu Yonah|Rabbeinu Chananel|Rashba|Ritva|Meiri|Rav Nissim Gaon) on {TRACTATE} \d+[ab]:\d+",
    rf"(Chiddushei Ramban|Penei Yehoshua) on {TRACTATE} \d+[ab]:\d+",  # daf, comment
    # The Ba'al HaMaor and the Ramban's answers to him: folio of the Rif, then paragraph
    rf"(HaMaor HaKatan|HaMaor HaGadol|Milchemet Hashem) on {TRACTATE} \d+[ab]:\d+",
    rf"Rambam on Mishnah {TRACTATE} \d+:\d+:\d+",  # chapter, mishna, comment
    rf"{YERUSHALMI} \d+:\d+:\d+",  # chapter, halakha, segment
    rf"Penei Moshe on {YERUSHALMI} \d+:\d+:\d+:\d+",  # and his comment
    r"Ramban on (Genesis|Exodus|Leviticus|Numbers|Deuteronomy) \d+:\d+:\d+",  # chapter, verse, comment
    r"(Sefer HaChinukh|Sefer Yereim|Hasagot HaRamban on Sefer HaMitzvot, (Positive|Negative) Commandments) \d+:\d+",  # mitzvah, paragraph
    r"Sefer Mitzvot Gadol, (Positive|Negative) Commandments \d+:\d+",  # mitzvah, paragraph
    r"(Shibbolei HaLeket|Chakham Tzvi|Teshuvot HaRan|Terumat HaDeshen, Part II?|Sefer HaTerumah, (Simanim|Psakim)|Ohr Zarua, Volume II?) \d+:\d+",  # siman, paragraph
    rf"Rif {TRACTATE} \d+[ab]:\d+",  # folio of the Rif, then paragraph
    rf"Rosh on {TRACTATE} \d+:\d+:\d+",  # chapter, siman, paragraph
    rf"Tur, ({SA_SECTION}|Yoreh Deah) \d+:\d+",  # the API spells the Tur's section without the apostrophe
    rf"{MISHNEH_TORAH} \d+:\d+",
    rf"{RAMBAM_COMMENTARIES} on {MISHNEH_TORAH} \d+:\d+:\d+",
    rf"{SHULCHAN_ARUKH} \d+:\d+",
    rf"Beit Yosef, {SA_SECTION} \d+:\d+:\d+",
    rf"{SA_COMMENTARIES} on {SHULCHAN_ARUKH} {LOC}",
    rf"(Magen Avraham|Mishnah Berurah|Beit Shmuel|Chelkat Mechokek) \d+:\d+",
    r"Biur Halacha \d+:\d+:\d+",  # siman, seif, comment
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
    bad = [
        f"{label}: code ref {r} cannot be indexed (use single siman:seif or chapter:halakha)"
        if is_code_ref(r) and not parse_code_ref(r)
        else f"{label}: malformed ref {r}"
        for r in refs
        if (is_code_ref(r) and not parse_code_ref(r)) or not REF.match(r)
    ]
    if bad:
        return bad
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


def check_feature_labels(labels, schema):
    """`feature_labels`, when present, gives each schema feature a readable label and each of its values one, and
    names nothing the schema lacks."""
    if not isinstance(labels, dict):
        return ["principle: feature_labels must map feature names to {label, values}"]
    errors = [f"principle: feature_labels names {g}, which feature_schema lacks" for g in labels if g not in schema]
    for g, values in schema.items():
        lab = labels.get(g)
        ok = isinstance(lab, dict) and set(lab) == {"label", "values"} and is_text(lab["label"]) \
            and isinstance(lab["values"], dict) and set(lab["values"]) == set(values) and all(map(is_text, lab["values"].values()))
        errors += [] if ok else [f"principle: feature_labels.{g} needs a label and one label for each of {', '.join(values)}"]
    return errors


def regex_error(pattern):
    """The re.error message if `pattern` does not compile, or None."""
    try:  # a checker reports bad input instead of crashing on it
        re.compile(pattern)
    except re.error as e:
        return str(e)
    return None


def check_search_terms(terms):
    """`search_terms` is a non-empty list of unique Hebrew phrases or valid regexes."""
    if not isinstance(terms, list) or not terms:
        return ["principle: search_terms must be a non-empty list of Hebrew phrases or regexes"]
    errors = []
    for t in terms:
        if not is_text(t) or not HEBREW_WORD.search(t):
            errors.append(f"principle: search_terms entry {t!r} must be a non-empty Hebrew phrase or regex")
        elif err := regex_error(t):
            errors.append(f"principle: search_terms regex {t!r} is invalid: {err}")
        elif re.search(t, ""):
            errors.append(f"principle: search_terms regex {t!r} matches the empty string")
    strings = [t for t in terms if isinstance(t, str)]
    if len(set(strings)) != len(strings):
        errors.append("principle: search_terms must not repeat entries")
    return errors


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


def check_resolution(label, res, eras, field="resolution"):
    label = f"{label} {field}"
    if not isinstance(res, dict):
        return [f"{label}: must be an object"]
    if res.get("outcome") not in OUTCOMES:
        return [f"{label}: outcome must be one of {sorted(OUTCOMES)}"]
    missing = [k for k in ("evidence", "note") if k not in res]
    if missing:
        return [f"{label}: missing {', '.join(missing)}"]
    if not is_text(res["note"]):
        return [f"{label}: note must be non-empty text"]
    quote = res["quote_he"] if is_text(res.get("quote_he")) else None
    errors = check_source(label, res.get("refs"), quote, require_quote=False)
    if "quote_he" in res and quote is None:
        errors.append(f"{label}: quote_he must be non-empty text")
    return errors + attribution_errors(label, res, eras)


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


def basis_checks(l):
    """Only follows_from has a `basis`: derivation (the default) or agreement."""
    return [(l["type"] == "follows_from" or "basis" not in l, "only follows_from has a basis"),
            (l["type"] != "follows_from" or is_derivation(l) or l.get("basis") == "agreement", f"bad basis {l.get('basis')}")]


def can_inherit_premise(l):
    return (l["type"] == "rules_like" and "stance_note" not in l) or is_derivation(l)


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
        ("premise_resolution" not in l or can_inherit_premise(l),
         "only rules_like (without stance_note) or derivation follows_from has a premise_resolution"),
    ] + basis_checks(l)
    if ends_ok and kind == "positions" and l["to"] in nodes["positions"]:
        a, b = nodes["positions"][l["from"]], nodes["positions"][l["to"]]
        checks += endpoint_checks(l["type"], a, b) + rules_like_from_code(l["type"], a) + rules_like_stances(l, a, b)
    if "resolution" in l:
        errors += check_resolution(label, l["resolution"], eras)
    if "premise_resolution" in l:
        errors += check_resolution(label, l["premise_resolution"], eras, field="premise_resolution")
    if l["evidence"] in TIERS:
        errors += raised_by_errors(label, l, eras) + rules_like_errors(label, l, eras)
    return errors + [f"{label}: {msg}" for ok, msg in checks if not ok]


def check_external(x, eras):
    label = f"external {x['id']}"
    errors = check_source(label, x["refs"], x["quote_he"])
    checks = [(x["authority"] in eras, f"unknown authority {x['authority']}"),
              ("stance" not in x or (isinstance(x["stance"], str) and x["stance"] in EXTERNAL_STANCES), f"bad stance {x.get('stance')}")]
    return errors + [f"{label}: {msg}" for ok, msg in checks if not ok]


def sage_names(authorities):
    """{authority id: one-word Hebrew name} of the sages (registry rows with a `sage`) whose name can stand as a
    row's whole quote. Generic rows (חכמים, רבנן, ברייתא) have no `sage`, and a title (רבי) is no one's name."""
    return {a["id"]: a["he"] for a in authorities if a.get("sage") and " " not in a["he"]
            and len(a["he"]) >= MIN_NAME_LETTERS and a["he"] not in HONORIFICS}


def names_sage(word, names):
    """Is `word` a sage's name, whole, with at most a few prefix letters (וכדרבא names רבא; הרבה does not)?"""
    return any(re.fullmatch(NAME_PREFIX + re.escape(n), word) for n in names)


def quote_errors(label, quote, names):
    """A quote with no Hebrew word fails. One of fewer than two Hebrew words is too thin to pin a row, unless it is a
    Gemara term or names one of `names`, the row's own sages. An empty quote is check_source's to report."""
    words = [w.rstrip(QUOTE_MARKS) for w in HEBREW_WORD.findall(quote or "")]
    if quote and not words:
        return [f"{label}: quote_he {quote!r} has no Hebrew word"]
    if not words or len(words) >= MIN_QUOTE_WORDS or words[0] in ONE_WORD_TERMS or names_sage(words[0], names):
        return []
    return [f"{label}: quote_he {quote!r} is one word; quote at least {MIN_QUOTE_WORDS} or name the sage"]


def row_authorities(row, ends):
    """The authorities a row is about: its own, or for a link those of its two ends (`ends`: id -> row)."""
    if "authority" in row:
        return {row["authority"]}
    return {ends[e]["authority"] for e in (row["from"], row["to"]) if e in ends}


def check_quotes(m, names):
    """quote_errors on every row, a one-word name passing only when it is the name of the row's own authority (for
    a link, either end's): a lone רבא does not pin a row about Abaye. `names`: sage_names()."""
    externals = m.get("external_propositions", [])
    ends = {r["id"]: r for r in m["positions"] + externals}
    rows = [("position", p) for p in m["positions"]] + [("link", l) for l in m["links"]] + \
        [("external", x) for x in externals]
    errors = [e for kind, r in rows for e in quote_errors(
        f"{kind} {r['id']}", r["quote_he"], {names[a] for a in row_authorities(r, ends) if a in names})]
    for l in m["links"]:
        row_names = {names[a] for a in row_authorities(l, ends) if a in names}
        for field in ("resolution", "premise_resolution"):
            res = l.get(field)
            if isinstance(res, dict) and is_text(res.get("quote_he")):
                errors += quote_errors(f"link {l['id']} {field}", res["quote_he"], row_names)
    return errors


def check_symmetric(links):
    """An opposes, same_dispute_as or alternative_reading link is stored once, not in both directions."""
    triples = {(l["from"], l["type"], l["to"]) for l in links if l["type"] in SYMMETRIC_LINKS}
    return [f"{t} link {a} -> {b} is also stored as {b} -> {a}" for a, t, b in sorted(triples)
            if (b, t, a) in triples and a < b]


START_BLOCK = re.compile(r"^const START = (\{\n.*?^\});", re.M | re.S)
DETAIL_BLOCK = re.compile(r"^const DETAIL = \{(.*?)\};", re.M)  # the kinds the viewer can select (parseSel)
JS_KEY = re.compile(r"(\w+)\s*:")  # an unquoted key, matched only outside string literals
JS_STRING = re.compile(r'("(?:[^"\\]|\\.)*")')  # a double-quoted literal, left untouched
TRAILING_COMMA = re.compile(r",(\s*[}\]])")
SELECTOR = re.compile(r"(\w+):(.+)")  # "kind:id", split at the first colon as parseSel does
PICK_KINDS = ("position", "authority", "case")  # the viewer's POOL: a pick of another kind is dropped
ENTRY_KEYS = {"start", "picks"}


def unique_keys(pairs):
    """json object_pairs_hook: a key given twice is an error, not silently the last one."""
    keys = Counter(k for k, _ in pairs)
    twice = [k for k, n in keys.items() if n > 1]
    if twice:
        raise ValueError(f"{', '.join(twice)} listed twice")
    return dict(pairs)


def parse_start(html):
    """The viewer's START table as {principle: {start, picks}}, read as JSON once its keys are quoted and trailing
    commas dropped, so anything it cannot read is an error. (None, [error]) when absent or unreadable."""
    block = START_BLOCK.search(html)
    if not block:
        return None, [f"{VIEWER.name}: no START table found"]
    parts = JS_STRING.split(block.group(1))  # odd indices are string literals
    as_json = "".join(p if i % 2 else TRAILING_COMMA.sub(r"\1", JS_KEY.sub(r'"\1":', p)) for i, p in enumerate(parts))
    try:  # a checker reports bad input instead of crashing on it
        table = json.loads(as_json, object_pairs_hook=unique_keys)
    except ValueError as e:
        return None, [f"index.html START: cannot parse: {e}"]
    return table, []


def detail_kinds(html):
    """The selector kinds the viewer's DETAIL table accepts (position, case, authority, summary)."""
    block = DETAIL_BLOCK.search(html)
    return set(re.findall(r"(\w+):", block.group(1))) if block else set()


def selector_errors(label, sel, kinds):
    """A "kind:id" string whose kind is one of `kinds`."""
    parsed = SELECTOR.fullmatch(sel) if isinstance(sel, str) else None
    if not parsed or parsed[1] not in kinds:
        return [f"{label} {sel!r} is not a {'|'.join(sorted(kinds))}:<id> selector"]
    return []


def pick_errors(label, picks):
    """picks is a list of [label, selector] pairs, each selector of a kind the viewer can show as a pick."""
    if not isinstance(picks, list):
        return [f"{label}: picks must be a list"]
    shaped = [(i, p) for i, p in enumerate(picks) if isinstance(p, list) and len(p) == 2 and is_text(p[0])]
    errors = [f"{label}: pick {i} must be [label, selector]" for i, p in enumerate(picks) if (i, p) not in shaped]
    return errors + [e for i, p in shaped for e in selector_errors(f"{label}: pick {i}", p[1], PICK_KINDS)]


def start_entry_errors(name, entry, start_kinds):
    """An entry is {start, picks?}: start a selector the viewer can open, each pick a selector it can list."""
    label = f"index.html START {name}"
    if not isinstance(entry, dict):
        return [f"{label}: must be an object with start and picks"]
    errors = [f"{label}: unknown key {k}" for k in sorted(entry.keys() - ENTRY_KEYS)]
    errors += [f"{label}: missing start"] if "start" not in entry else \
        selector_errors(f"{label}: start", entry["start"], start_kinds)
    return errors + pick_errors(label, entry.get("picks", []))


def start_table_errors(table, principle_ids, start_kinds):
    """The START table has one clean entry per principle in principles.json, and no other."""
    errors = [f"index.html START: {n} is not in principles.json" for n in table if n not in principle_ids]
    errors += [f"index.html START: no entry for {p}" for p in principle_ids if p not in table]
    return errors + [e for n, entry in table.items() for e in start_entry_errors(n, entry, start_kinds)]


def entry_selectors(entry):
    """[(kind, id)] of an entry's start and picks, those that parse."""
    sels = [entry.get("start")] + [p[1] for p in entry.get("picks", []) if isinstance(p, list) and len(p) == 2]
    return [tuple(m.groups()) for s in sels if isinstance(s, str) and (m := SELECTOR.fullmatch(s))]


def table_selectors(table):
    """{principle id: [(kind, id), ...]} over a parsed START table's entries."""
    return {name: entry_selectors(e) for name, e in table.items() if isinstance(e, dict)}


def check_starts(m, starts):
    """Every position, authority or case the viewer's START names for this principle is in its map. A summary
    selector names a grid cell, not a row, so it is not checked here."""
    known = {"position": {p["id"] for p in m["positions"]}, "authority": {a["id"] for a in m["authorities"]},
             "case": {c["id"] for c in m["cases"]}}
    return [f"index.html START {m['principle']['id']}: unknown {kind} {i}"
            for kind, i in starts.get(m["principle"]["id"], []) if kind in known and i not in known[kind]]


def viewer_start_errors(m, html=None):
    """The START table in docs/index.html (or `html`) parses cleanly and names only rows of this principle's map."""
    html = VIEWER.read_text() if html is None else html
    table, errors = parse_start(html)
    if errors:
        return errors
    kinds = detail_kinds(html)
    if not kinds:
        return [f"{VIEWER.name}: no DETAIL table found (the kinds a START selector may name)"]
    ids = [p["id"] for p in read_json(PRINCIPLES)]
    return start_table_errors(table, ids, kinds) or check_starts(m, table_selectors(table))  # ids only once well formed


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


CASE_DOC_KEYS = {"case", "positions", "links"}


def check_case_doc(path, doc, owner):
    label = f"cases/{path.name}"
    if doc["case"]["id"] != path.stem:
        return [f"{label}: holds case {doc['case']['id']}, not {path.stem}"]
    extra = [f"{label}: unknown top-level key {k!r} (only case, positions, links)" for k in sorted(set(doc) - CASE_DOC_KEYS)]
    stray = [f"{label}: position {p['id']} is about case {p['case']}" for p in doc["positions"] if p["case"] != path.stem]
    return extra + stray + misfiled_links(label, doc["links"], path.stem, owner)


def endpoint_owners(principle, docs):
    """Which file each possible link `from` lives in: a case id, or None for the principle file."""
    owner = {x["id"]: None for x in principle.get("external_propositions", [])}
    for d in docs:
        owner |= {d["case"]["id"]: d["case"]["id"]} | {p["id"]: p["case"] for p in d["positions"]}
    return owner


def unformatted(paths):
    """Hand-written JSON must be saved as format_json writes it, so diffs stay small."""
    return [f"{p.parent.name}/{p.name}: not formatted like format_json (indent=1, raw UTF-8)"
            for p in paths if p.read_text() != format_json(read_json(p))]


def check_layout(principle_dir):
    """Problems with how the map is split into files. load_principle assumes there are none."""
    principle = read_json(Path(principle_dir) / "principle.json")
    errors = check_principles_list(principle_dir, principle)
    errors += check_case_files(principle_dir, principle.get("cases", []))
    docs = {p: read_json(p) for p in case_files(principle_dir)}
    errors += unformatted([Path(principle_dir) / "principle.json", *docs])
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
    if not errors and "feature_labels" in m["principle"]:
        errors += check_feature_labels(m["principle"]["feature_labels"], schema)
    if errors:
        return errors
    cases = {c["id"]: c.get("features", {}) for c in m["cases"]}
    externals = {x["id"]: x for x in m.get("external_propositions", [])}
    nodes = {"positions": {p["id"]: p for p in m["positions"]}, "cases": cases, "external": externals}
    return (
        check_ids(m) + check_unused(m) + check_authorities(m) + check_symmetric(m["links"])
        + check_quotes(m, sage_names(m["authorities"]))
        + (check_search_terms(m["principle"]["search_terms"]) if "search_terms" in m["principle"] else [])
        + [e for c in m["cases"] for e in check_case(c, schema)]
        + [e for p in m["positions"] for e in check_position(p, m, eras, cases)]
        + [e for l in m["links"] for e in check_link(l, nodes, eras)]
        + [e for x in externals.values() for e in check_external(x, eras)]
        + [e for i, q in enumerate(m["open_questions"])
           for e in check_source(f"open question {i}", q["refs"], require_quote=False)]
        + [e for h in m["excluded_hits"] for e in check_source(f"excluded hit {h['ref']}", [h["ref"]], require_quote=False)]
    )


def check_generated(path, want, cmd):
    """A generated file exists and matches `want` byte for byte."""
    path = Path(path)
    if not path.exists():
        return [f"{path.name}: missing (run {cmd})"]
    if path.read_text() != want:
        return [f"{path.name}: stale (run {cmd})"]
    return []


def check_authority_index(path=AUTHORITY_INDEX, expected=None):
    """authority_index.json exists and matches the live positions across every principle."""
    want = build_authority_index() if expected is None else expected
    return check_generated(path, format_json(want), "python3 tools/render_md.py docs/data/<principle>")


BUILD_CODE_INDEX = "python3 tools/build_code_index.py"


def check_code_index(json_path=CODE_INDEX, md_path=CODE_INDEX_MD, expected=None, expected_md=None):
    """code_index.json and code_index.md exist and match the live code citations across every principle."""
    want = build_code_index() if expected is None else expected
    want_md = render_code_index_md(want, read_json(AUTHORITIES), read_json(PRINCIPLES)) if expected_md is None else expected_md
    return (check_generated(json_path, format_json(want), BUILD_CODE_INDEX)
            + check_generated(md_path, want_md, BUILD_CODE_INDEX))


UPDATE_EXPECTED = "python3 tools/find_tensions.py --update-expected"


def check_expected_file(principle_dir):
    """The principle directory has an expected.json regression snapshot (contents are checked by test_expected.py)."""
    path = Path(principle_dir) / EXPECTED
    if not path.is_file():
        return [f"{path.name}: missing (run {UPDATE_EXPECTED})"]
    return []


if __name__ == "__main__":
    errors = check_layout(sys.argv[1])
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    m = load_principle(sys.argv[1])
    errors = (check_registry() + check_authority_index() + check_code_index() + check_expected_file(sys.argv[1])
              + stale_outputs(sys.argv[1]) + stale_lean(sys.argv[1]) + check_map(m) + viewer_start_errors(m))
    print("\n".join(errors) or "OK")
    print({k: len(m.get(k, [])) for k in ("authorities", "cases", "positions", "links", "external_propositions")})
    sys.exit(1 if errors else 0)
