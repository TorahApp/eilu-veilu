"""Tests for the feature checks and the mechanical row checks in check_map.py.

Run from tools/: python3 -m unittest test_check_map
"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from check_map import (CASE_DOC_KEYS, basis_checks, check_case_doc, unformatted, check_authority_index, check_feature_labels, check_feature_schema, check_link, check_quotes,
                       check_resolution, check_search_terms, check_starts, check_symmetric, condition_errors,
                       feature_errors, optional_text_errors, quote_errors, sage_names, title_errors,
                       viewer_start_errors, parse_start, table_selectors)
from mapdata import authority_index, format_json

SCHEMA = {"level": ["torah", "rabbinic"], "trigger": ["own", "others"]}


def row(stance, conditions):
    return {"id": "p", "stance": stance, "conditions": conditions}


def errors(stance, conditions, features=None):
    return condition_errors("p", row(stance, conditions), SCHEMA, features or {})


class FeatureSchema(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(check_feature_schema(SCHEMA), [])

    def test_bad_values(self):
        self.assertEqual(len(check_feature_schema({"a": [], "b": ["x", "x"], "c": "x", "d": [""]})), 4)

    def test_unhashable_values_are_errors(self):
        self.assertEqual(len(check_feature_schema({"a": [["x"]], "b": [{"v": "x"}]})), 2)

    def test_feature_labels(self):
        schema = {"level": ["torah", "rabbinic"], "kind": ["a"]}
        good = {"level": {"label": "level of law", "values": {"torah": "Torah law", "rabbinic": "rabbinic law"}},
                "kind": {"label": "kind", "values": {"a": "a"}}}
        self.assertEqual(check_feature_labels(good, schema), [])
        missing_value = good | {"kind": {"label": "kind", "values": {}}}
        extra = good | {"other": {"label": "x", "values": {}}}
        self.assertEqual(len(check_feature_labels(missing_value, schema)), 1)
        self.assertEqual(len(check_feature_labels(extra, schema)), 1)
        self.assertEqual(len(check_feature_labels({"level": good["level"]}, schema)), 1)
        self.assertEqual(len(check_feature_labels([], schema)), 1)

    def test_case_features(self):
        self.assertEqual(feature_errors("c", {"level": "torah"}, SCHEMA), [])
        self.assertEqual(feature_errors("c", {"level": "x", "kind": "y"}, SCHEMA),
                         ["c: bad value 'x' for feature level", "c: unknown feature kind"])


class SearchTerms(unittest.TestCase):
    def test_valid_phrases_and_regexes(self):
        self.assertEqual(check_search_terms(["ברירה", "יש ברירה", "קניי?ן פי?רות"]), [])

    def test_rejects_empty_non_list_non_hebrew_bad_regex_and_duplicates(self):
        self.assertEqual(len(check_search_terms([])), 1)
        self.assertIn("empty string", check_search_terms(["ברירה|"])[0])
        self.assertEqual(len(check_search_terms("ברירה")), 1)
        self.assertEqual(len(check_search_terms(["", "  ", "english", 3, ["ברירה"]])), 5)
        self.assertTrue(any("invalid" in e for e in check_search_terms(["(ברירה"])))
        self.assertTrue(any("repeat" in e for e in check_search_terms(["ברירה", "ברירה"])))


class Basis(unittest.TestCase):
    def failed(self, **link):
        return [msg for ok, msg in basis_checks(link) if not ok]

    def test_follows_from_takes_either_basis_or_none(self):
        for extra in ({}, {"basis": "derivation"}, {"basis": "agreement"}):
            self.assertEqual(self.failed(type="follows_from", **extra), [])

    def test_bad_or_misplaced_basis(self):
        self.assertEqual(self.failed(type="follows_from", basis="x"), ["bad basis x"])
        self.assertEqual(self.failed(type="depends_on", basis="agreement"), ["only follows_from has a basis"])


class CaseTitle(unittest.TestCase):
    def test_title_is_optional(self):
        self.assertEqual(optional_text_errors("c", {}, ("title",)), [])
        self.assertEqual(optional_text_errors("c", {"title": "Get if I die"}, ("title",)), [])

    def test_title_must_be_text(self):
        self.assertEqual(optional_text_errors("c", {"title": " "}, ("title",)), ["c: empty title"])
        self.assertEqual(optional_text_errors("c", {"title": 3}, ("title",)), ["c: empty title"])

    def test_title_is_two_to_five_words(self):
        self.assertEqual(title_errors("c", {}), [])
        self.assertEqual(title_errors("c", {"title": "Kutim wine"}), [])
        self.assertEqual(title_errors("c", {"title": "Slave sold for the fine"}), [])
        self.assertEqual(title_errors("c", {"title": "Wine"}), ["c: title 'Wine' is not two to five words"])
        self.assertEqual(title_errors("c", {"title": "One two three four five six"}),
                         ["c: title 'One two three four five six' is not two to five words"])


class Conditions(unittest.TestCase):
    def test_plain_string_still_valid(self):
        self.assertEqual(errors("ein", "only in Torah law"), [])

    def test_when(self):
        self.assertEqual(errors("ein", {"when": {"level": ["torah"]}, "text": "Torah law"}, {"level": "torah"}), [])

    def test_when_without_schema(self):
        self.assertIn("p: conditions.when: unknown feature level",
                      condition_errors("p", row("ein", {"when": {"level": ["torah"]}, "text": "t"}), {}, {}))

    def test_when_excludes_own_case(self):
        self.assertEqual(errors("ein", {"when": {"level": ["torah"]}, "text": "t"}, {"level": "rabbinic"}),
                         ["p: conditions.when excludes its own case on level"])

    def test_split_needs_yesh_and_ein(self):
        self.assertEqual(len(errors("split", {"when": {"level": ["torah"]}, "text": "t"})), 1)
        self.assertEqual(len(errors("ein", {"yesh": {"level": ["torah"]}, "ein": {"level": ["rabbinic"]}, "text": "t"})), 1)

    def test_split(self):
        split = {"yesh": {"level": ["rabbinic"]}, "ein": {"level": ["torah"]}, "text": "t"}
        self.assertEqual(errors("split", split, {"level": "torah"}), [])

    def test_split_sides_must_exclude_each_other(self):
        split = {"yesh": {"level": ["rabbinic", "torah"]}, "ein": {"level": ["torah"]}, "text": "t"}
        self.assertEqual(errors("split", split), ["p: conditions.yesh and conditions.ein must exclude each other on some feature"])

    def test_split_own_case_fits_a_side(self):
        split = {"yesh": {"level": ["rabbinic"], "trigger": ["own"]}, "ein": {"level": ["torah"]}, "text": "t"}
        self.assertEqual(errors("split", split, {"level": "rabbinic", "trigger": "others"}),
                         ["p: its own case fits neither conditions.yesh nor conditions.ein"])

    def test_multi_feature_split_with_partial_case_features(self):
        split = {"yesh": {"level": ["rabbinic"]}, "ein": {"level": ["torah"], "trigger": ["others"]}, "text": "t"}
        self.assertEqual(errors("split", split, {"trigger": "others"}), [])
        self.assertEqual(errors("split", split, {"level": "torah", "trigger": "own"}),
                         ["p: its own case fits neither conditions.yesh nor conditions.ein"])

    def test_needs_text_and_lists(self):
        self.assertEqual(len(errors("ein", {"when": {"level": ["torah"]}})), 1)
        self.assertEqual(errors("ein", {"when": {"level": "torah"}, "text": "t"}),
                         ["p: conditions.when.level must be a non-empty list"])
        self.assertEqual(errors("ein", ["x"]), ["p: conditions must be a string or an object"])


NAMES = {"רבא", "שמואל", "רבה", "רבי"}


class QuoteLength(unittest.TestCase):
    def test_two_words_pass(self):
        self.assertEqual(quote_errors("p", "אלא איפוך", NAMES), [])

    def test_one_plain_word_fails(self):
        self.assertEqual(quote_errors("p", "מקודשת", NAMES),
                         ["p: quote_he 'מקודשת' is one word; quote at least 2 or name the sage"])

    def test_one_word_gemara_term_or_sage_passes(self):
        self.assertEqual(quote_errors("p", "ורמינהי", NAMES), [])
        self.assertEqual(quote_errors("p", "וכדרבא", NAMES), [])

    def test_punctuation_is_not_a_word(self):
        self.assertEqual(len(quote_errors("p", "מקודשת:", NAMES)), 1)

    def test_new_gemara_terms(self):
        for term in ("תיובתא", "קשיא", "תיקו", "ותסברא", "לימא", "מיתיבי", "ולטעמיה", "ולטעמייהו"):
            self.assertEqual(quote_errors("p", term, NAMES), [], term)

    def test_sage_name_must_be_the_whole_word(self):
        for word in ("רבא", "דרבא", "כרבא", "ולרבה", "כרבי"):
            self.assertEqual(quote_errors("p", word, NAMES), [], word)
        for word in ("הרבה", "מרבה", "רבים", "רביעית", "ורבנן"):
            self.assertEqual(len(quote_errors("p", word, NAMES)), 1, word)

    def test_no_hebrew_word_fails(self):
        self.assertEqual(quote_errors("p", "...", NAMES), ["p: quote_he '...' has no Hebrew word"])
        self.assertEqual(quote_errors("p", "", NAMES), [])  # check_source reports an empty quote

    def test_trailing_quotation_marks_are_not_part_of_the_word(self):
        for quote in ("״איפוך״", '"ורמינהי"', "״רבא״", "'תיקו'", "כרבא׳"):
            self.assertEqual(quote_errors("p", quote, NAMES), [], quote)

    def test_only_sages_count_as_names(self):
        rows = [{"id": "rava", "he": "רבא", "sage": "rava"}, {"id": "chachamim", "he": "חכמים"},
                {"id": "rabbanan", "he": "רבנן"}, {"id": "baraita", "he": "ברייתא"},
                {"id": "rav", "he": "רב", "sage": "rav"}, {"id": "r_yochanan", "he": "רבי יוחנן", "sage": "r-y"},
                {"id": "rebbi", "he": "רבי", "sage": "rebbi"}]
        self.assertEqual(sage_names(rows), {"rava": "רבא"})  # רבי is a title, not a name


class QuoteNamesOwnSage(unittest.TestCase):
    NAMES = {"rava": "רבא", "abaye": "אביי"}

    def quote_map(self, **link):
        pos = {"case": "c", "stance": "yesh"}
        return {"positions": [pos | {"id": "pa", "authority": "abaye", "quote_he": "דאביי"},
                              pos | {"id": "pr", "authority": "rava", "quote_he": "כרבא"}],
                "links": [{"id": "l", "from": "pa", "to": "pr", "quote_he": "רבא"} | link]}

    def test_a_name_pins_only_its_own_row(self):
        m = self.quote_map()
        m["positions"][0]["quote_he"] = "רבא"
        self.assertEqual(check_quotes(m, self.NAMES),
                         ["position pa: quote_he 'רבא' is one word; quote at least 2 or name the sage"])

    def test_a_link_takes_either_end(self):
        self.assertEqual(check_quotes(self.quote_map(), self.NAMES), [])
        self.assertEqual(check_quotes(self.quote_map(quote_he="דאביי"), self.NAMES), [])

    def test_a_link_to_an_external_proposition(self):
        m = self.quote_map(to="x1", quote_he="אביי") | {"external_propositions": [
            {"id": "x1", "authority": "rava", "quote_he": "אמר רבא"}]}
        self.assertEqual(check_quotes(m, self.NAMES), [])
        m["links"][0]["quote_he"] = "רבא"
        self.assertEqual(check_quotes(m, self.NAMES), [])
        m["links"][0]["from"] = "pr"
        m["positions"][0]["quote_he"] = "דאביי ורבא"
        m["links"][0]["quote_he"] = "אביי"
        self.assertEqual(len(check_quotes(m, self.NAMES)), 1)

    def test_rebbi_is_never_a_one_word_quote(self):
        m = {"positions": [{"id": "p", "authority": "rebbi", "quote_he": "ורבי"}], "links": []}
        names = sage_names([{"id": "rebbi", "he": "רבי", "sage": "rebbi"}])
        self.assertEqual(len(check_quotes(m, names)), 1)


def link(id, a, type, b, **kw):
    return {"id": id, "from": a, "type": type, "to": b, **kw}


class SymmetricLinks(unittest.TestCase):
    def test_both_directions_fail_once(self):
        links = [link("l1", "a", "opposes", "b"), link("l2", "b", "opposes", "a")]
        self.assertEqual(check_symmetric(links), ["opposes link a -> b is also stored as b -> a"])

    def test_one_direction_and_directed_types_pass(self):
        links = [link("l1", "a", "opposes", "b"), link("l2", "a", "follows_from", "b"), link("l3", "b", "follows_from", "a")]
        self.assertEqual(check_symmetric(links), [])

    def test_case_and_reading_links_are_symmetric(self):
        for t in ("same_dispute_as", "alternative_reading"):
            self.assertEqual(len(check_symmetric([link("l1", "a", t, "b"), link("l2", "b", t, "a")])), 1)


@mock.patch("check_map.segment_hebrew", lambda ref: "טקסט")
class Resolution(unittest.TestCase):
    ERAS = {"rava": "Amora", "tosafot": "Rishon"}

    def errors(self, **res):
        return check_resolution("link l", {"outcome": "answered", "note": "n"} | res, self.ERAS)

    def test_sourced_answer_needs_refs_and_reader(self):
        self.assertEqual(self.errors(evidence="stam_attributes"), [
            "link l resolution: no refs", "link l resolution: evidence stam_attributes does not fit according_to None"])
        self.assertEqual(self.errors(evidence="commentator", refs=["Gittin 25a:14"]),
                         ["link l resolution: evidence commentator does not fit according_to None"])

    def test_our_answer_needs_refs_not_a_reader(self):
        self.assertEqual(self.errors(evidence="llm_inferred", refs=["Gittin 25a:14"]), [])
        self.assertEqual(self.errors(evidence="llm_inferred"), ["link l resolution: no refs"])

    def test_complete_answer_passes(self):
        self.assertEqual(self.errors(evidence="stam_attributes", according_to="stam", refs=["Gittin 25a:14"]), [])
        self.assertEqual(self.errors(evidence="commentator", according_to="tosafot", refs=["Gittin 25a:14"]), [])

    def test_outcome_and_note(self):
        self.assertEqual(self.errors(outcome="maybe", evidence="llm_inferred"),
                         ["link l resolution: outcome must be one of ['answered', 'open', 'teiku', 'teyuvta']"])
        self.assertEqual(self.errors(evidence="llm_inferred", refs=["Gittin 25a:14"], note=""),
                         ["link l resolution: note must be non-empty text"])
        self.assertEqual(self.errors(evidence="llm_inferred", refs=["Gittin 25a:14"], note="  "),
                         ["link l resolution: note must be non-empty text"])
        self.assertEqual(check_resolution("link l", {"outcome": "open"}, self.ERAS),
                         ["link l resolution: missing evidence, note"])
        self.assertEqual(check_resolution("link l", "not a dict", self.ERAS),
                         ["link l resolution: must be an object"])

    def test_optional_quote_checked_when_present(self):
        self.assertEqual(self.errors(evidence="llm_inferred", refs=["Gittin 25a:14"], quote_he="טקסט"), [])
        self.assertEqual(self.errors(evidence="llm_inferred", refs=["Gittin 25a:14"], quote_he="אחר"),
                         ["link l resolution: quote not in its refs: אחר"])
        self.assertEqual(self.errors(evidence="llm_inferred", refs=["Gittin 25a:14"], quote_he=""),
                         ["link l resolution: quote_he must be non-empty text"])


@mock.patch("check_map.segment_hebrew", lambda ref: "אבג דהו")
class PremiseResolution(unittest.TestCase):
    ERAS = {"rambam": "Rishon", "rav": "Amora", "shmuel": "Amora", "lechem_mishneh": "Acharon"}
    NODES = {
        "positions": {
            "a": {"id": "a", "authority": "rambam", "case": "c1", "stance": "ein"},
            "b": {"id": "b", "authority": "rav", "case": "c1", "stance": "ein"},
            "c": {"id": "c", "authority": "shmuel", "case": "c2", "stance": "ein"},
            "d": {"id": "d", "authority": "rav", "case": "c1", "stance": "not_this_principle"},
        },
        "cases": {"c1": {}, "c2": {}},
        "external": {},
    }
    RES = {"outcome": "answered", "refs": ["Gittin 48a:14"], "quote_he": "אבג דהו",
           "evidence": "commentator", "according_to": "lechem_mishneh", "note": "answer"}

    def link(self, ltype, frm="a", to="b", **extra):
        return {"id": "l", "type": ltype, "from": frm, "to": to, "refs": ["Gittin 48a:14"], "quote_he": "אבג דהו",
                "evidence": "stam_attributes", **extra}

    def test_allowed_on_rules_like_without_stance_note_and_derivation_follows_from(self):
        rl = self.link("rules_like", according_to="self", evidence="explicit", premise_resolution=self.RES)
        self.assertEqual(check_link(rl, self.NODES, self.ERAS), [])
        for extra in ({}, {"basis": "derivation"}):
            ff = self.link("follows_from", frm="a", to="c", premise_resolution=self.RES, **extra)
            self.assertEqual(check_link(ff, self.NODES, self.ERAS), [], extra)

    def test_rejected_on_stance_note_agreement_or_other_link_types(self):
        rl_note = self.link("rules_like", to="d", according_to="self", evidence="explicit",
                            stance_note="outcome only", premise_resolution=self.RES)
        agree = self.link("follows_from", frm="a", to="c", basis="agreement", premise_resolution=self.RES)
        opp = self.link("opposes", premise_resolution=self.RES)
        for bad in (rl_note, agree, opp):
            self.assertIn("link l: only rules_like (without stance_note) or derivation follows_from has a premise_resolution",
                          check_link(bad, self.NODES, self.ERAS))

    def test_validates_premise_resolution_fields_and_quote(self):
        bad_res = self.RES | {"quote_he": "לא נמצא"}
        rl = self.link("rules_like", according_to="self", evidence="explicit", premise_resolution=bad_res)
        self.assertEqual(check_link(rl, self.NODES, self.ERAS),
                         ["link l premise_resolution: quote not in its refs: לא נמצא"])
        m = {"positions": [p | {"quote_he": "אבג דהו"} for p in self.NODES["positions"].values()],
             "links": [self.link("follows_from", frm="a", to="c", premise_resolution=self.RES | {"quote_he": "מילה"})]}
        self.assertEqual(check_quotes(m, {}),
                         ["link l premise_resolution: quote_he 'מילה' is one word; quote at least 2 or name the sage"])


DETAIL = "const DETAIL = { position: positionDetail, case: caseDetail, authority: authorityDetail, summary: summaryDetail };\n"
VIEWER = """const X = 1;
const START = {
  alpha: { start: "position:p1", picks: [
    ["Kashya", "position:p2"], ["Switch", "authority:r_meir"]] },
  beta: { start: "case:c9", picks: [] },
};
const LAYERS = {};
""" + DETAIL


def viewer(entries):
    return "const START = {\n" + entries + "};\n" + DETAIL


ALPHA = '  alpha: { start: "position:p1", picks: [["Kashya", "position:p2"]] },\n'
BETA = '  beta: { start: "case:c9", picks: [] },\n'
M = {"principle": {"id": "alpha"}, "positions": [{"id": "p1"}, {"id": "p2"}], "authorities": [{"id": "r_meir"}],
     "cases": []}
KINDS = "authority|case|position|summary"


def beta(entry):
    return viewer(ALPHA + f"  beta: {entry},\n")


@mock.patch("check_map.read_json", lambda path: [{"id": "alpha"}, {"id": "beta"}])
class ViewerStartTable(unittest.TestCase):
    def test_clean_table(self):
        self.assertEqual(viewer_start_errors(M, VIEWER.replace('"position:p2"', '"position:p1"')), [])

    def test_no_table(self):
        self.assertEqual(viewer_start_errors(M, "const LAYERS = {};"), ["index.html: no START table found"])

    def test_no_detail_table(self):
        self.assertEqual(viewer_start_errors(M, viewer(ALPHA + BETA).replace(DETAIL, "")),
                         ["index.html: no DETAIL table found (the kinds a START selector may name)"])

    def test_keys_must_match_principles(self):
        self.assertEqual(viewer_start_errors(M, viewer(ALPHA)), ["index.html START: no entry for beta"])
        self.assertEqual(viewer_start_errors(M, viewer(ALPHA + BETA + '  gamma: { start: "case:c1" },\n')),
                         ["index.html START: gamma is not in principles.json"])
        self.assertEqual(viewer_start_errors(M, viewer(ALPHA + BETA + ALPHA)),
                         ["index.html START: cannot parse: alpha listed twice"])

    def test_missing_start(self):
        self.assertEqual(viewer_start_errors(M, beta('{ picks: [["A", "case:c9"]] }')),
                         ["index.html START beta: missing start"])

    def test_malformed_start_fails_even_with_valid_picks(self):
        self.assertEqual(viewer_start_errors(M, beta('{ start: "misspelled-selector", picks: [["A", "case:c9"]] }')),
                         [f"index.html START beta: start 'misspelled-selector' is not a {KINDS}:<id> selector"])
        self.assertEqual(viewer_start_errors(M, beta('{ start: "p1", picks: [["A", "case:c9"]] }')),
                         [f"index.html START beta: start 'p1' is not a {KINDS}:<id> selector"])
        self.assertEqual(viewer_start_errors(M, beta('{ start: "case:", picks: [] }')),
                         [f"index.html START beta: start 'case:' is not a {KINDS}:<id> selector"])

    def test_unknown_selector_kind(self):
        self.assertEqual(viewer_start_errors(M, beta('{ start: "sugya:c9" }')),
                         [f"index.html START beta: start 'sugya:c9' is not a {KINDS}:<id> selector"])

    def test_summary_can_start_but_not_be_a_pick(self):
        self.assertEqual(viewer_start_errors(M, beta('{ start: "summary:yesh|c9" }')), [])
        self.assertEqual(viewer_start_errors(M, beta('{ start: "case:c9", picks: [["A", "summary:x"]] }')),
                         ["index.html START beta: pick 0 'summary:x' is not a authority|case|position:<id> selector"])

    def test_every_pick_is_checked(self):
        errors = viewer_start_errors(M, beta('{ start: "case:c9", picks: [["A", "case:c9"], ["B", "p2"], ["only"]] }'))
        self.assertEqual(errors, ["index.html START beta: pick 2 must be [label, selector]",
                                  "index.html START beta: pick 1 'p2' is not a authority|case|position:<id> selector"])

    def test_unknown_key(self):
        self.assertEqual(viewer_start_errors(M, beta('{ start: "case:c9", pick: [] }')),
                         ["index.html START beta: unknown key pick"])

    def test_text_before_the_first_entry_is_unparsed(self):
        errors = viewer_start_errors(M, viewer('  // comment\n' + ALPHA + BETA))
        self.assertEqual(len(errors), 1)
        self.assertTrue(errors[0].startswith("index.html START: cannot parse:"), errors)

    def test_single_quotes_are_unparsed(self):
        errors = viewer_start_errors(M, beta("{ start: 'case:c9', picks: [] }"))
        self.assertTrue(errors[0].startswith("index.html START: cannot parse:"), errors)

    def test_object_picks_are_not_pairs(self):
        self.assertEqual(viewer_start_errors(M, beta('{ start: "case:c9", picks: [{ kind: "x" }] }')),
                         ["index.html START beta: pick 0 must be [label, selector]"])

    def test_colon_inside_a_label_is_left_alone(self):
        self.assertEqual(viewer_start_errors(M, viewer(ALPHA.replace('"Kashya"', '"Compare Switch: Rava"') + BETA)), [])

    def test_null_picks_is_reported_not_raised(self):
        self.assertEqual(viewer_start_errors(M, viewer('  alpha: { start: "position:p1", picks: null },\n' + BETA)),
                         ["index.html START alpha: picks must be a list"])

    def test_indentation_does_not_matter(self):
        self.assertEqual(viewer_start_errors(M, viewer(ALPHA + '    beta: { start: "case:c9" },\n')), [])


def viewer_starts(html):
    return table_selectors(parse_start(html)[0] or {})


class ViewerStarts(unittest.TestCase):
    def test_parses_each_principle(self):
        self.assertEqual(viewer_starts(VIEWER), {
            "alpha": [("position", "p1"), ("position", "p2"), ("authority", "r_meir")], "beta": [("case", "c9")]})

    def test_no_table(self):
        self.assertEqual(viewer_starts("const LAYERS = {};"), {})

    def test_unknown_ids(self):
        m = {"principle": {"id": "alpha"}, "positions": [{"id": "p1"}], "authorities": [{"id": "r_meir"}], "cases": []}
        self.assertEqual(check_starts(m, viewer_starts(VIEWER)), ["index.html START alpha: unknown position p2"])


class AuthorityIndex(unittest.TestCase):
    def test_orders_live_stances_and_keeps_dropped_only_principle_empty(self):
        m1 = {"principle": {"id": "p1", "stances": ["yesh", "ein", "split", "safek"]},
              "positions": [{"authority": "rambam", "stance": "not_this_principle", "status": "maskana"},
                            {"authority": "rambam", "stance": "ein", "status": "maskana"},
                            {"authority": "rambam", "stance": "yesh", "status": "rejected"},
                            {"authority": "r_meir", "stance": "yesh", "status": "maskana"},
                            {"authority": "rabba", "stance": "ein", "status": "hava_amina"}]}
        m2 = {"principle": {"id": "p2", "stances": ["yesh", "ein"]},
              "positions": [{"authority": "rambam", "stance": "yesh", "status": "contested"},
                            {"authority": "rabba", "stance": "yesh", "status": "maskana"}]}
        self.assertEqual(authority_index([m1, m2]), {
            "r_meir": {"p1": ["yesh"]},
            "rabba": {"p1": [], "p2": ["yesh"]},
            "rambam": {"p1": ["ein", "not_this_principle"], "p2": ["yesh"]},
        })

    def test_check_authority_index_fresh_stale_order_drift_and_missing(self):
        expected = {"r_meir": {"p1": ["yesh"]}, "rambam": {"p1": ["ein"]}}
        cmd = "python3 tools/render_md.py docs/data/<principle>"
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "authority_index.json"
            self.assertEqual(check_authority_index(p, expected), [f"authority_index.json: missing (run {cmd})"])
            p.write_text(format_json(expected))
            self.assertEqual(check_authority_index(p, expected), [])
            p.write_text(format_json({"rambam": {"p1": ["ein"]}, "r_meir": {"p1": ["yesh"]}}))
            self.assertEqual(check_authority_index(p, expected), [f"authority_index.json: stale (run {cmd})"])
            p.write_text(format_json({"r_meir": {"p1": ["yesh"]}, "rambam": {"p1": ["yesh"]}}))
            self.assertEqual(check_authority_index(p, expected), [f"authority_index.json: stale (run {cmd})"])



class CaseFileLayout(unittest.TestCase):
    def test_unknown_top_level_key(self):
        doc = {"case": {"id": "c"}, "positions": [], "links": [], "features_note": "x"}
        errs = check_case_doc(Path("cases/c.json"), doc, {})
        self.assertEqual(len(errs), 1)
        self.assertIn("'features_note'", errs[0])
        self.assertEqual(CASE_DOC_KEYS, {"case", "positions", "links"})

    def test_formatting(self):
        with tempfile.TemporaryDirectory() as tmp:
            good, bad = Path(tmp) / "good.json", Path(tmp) / "bad.json"
            good.write_text(format_json({"a": ["א"]}))
            bad.write_text(json.dumps({"a": ["א"]}, ensure_ascii=False, indent=2) + "\n")
            errs = unformatted([good, bad])
            self.assertEqual(len(errs), 1)
            self.assertIn("bad.json", errs[0])


if __name__ == "__main__":
    unittest.main()
