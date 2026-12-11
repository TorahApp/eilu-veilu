"""Tests for the feature checks in check_map.py.

Run from tools/: python3 -m unittest test_check_map
"""
import unittest

from check_map import check_feature_schema, condition_errors, feature_errors, optional_text_errors, title_errors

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

    def test_case_features(self):
        self.assertEqual(feature_errors("c", {"level": "torah"}, SCHEMA), [])
        self.assertEqual(feature_errors("c", {"level": "x", "kind": "y"}, SCHEMA),
                         ["c: bad value 'x' for feature level", "c: unknown feature kind"])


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

    def test_needs_text_and_lists(self):
        self.assertEqual(len(errors("ein", {"when": {"level": ["torah"]}})), 1)
        self.assertEqual(errors("ein", {"when": {"level": "torah"}, "text": "t"}),
                         ["p: conditions.when.level must be a non-empty list"])
        self.assertEqual(errors("ein", ["x"]), ["p: conditions must be a string or an object"])


if __name__ == "__main__":
    unittest.main()
