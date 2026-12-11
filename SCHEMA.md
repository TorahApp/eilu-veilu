# Map schema (v0.6)

## Files

| File | What it holds |
|------|---------------|
| `docs/data/authorities.json` | Every authority, shared by all principles: `{id: {name, he, era, sage}}`. Ids are global. |
| `docs/data/principles.json` | The principles, for the viewer's picker: `[{id, he, en}]`. |
| `docs/data/<principle>/principle.json` | `id`, `he`, `en`, `stances`; optionally `feature_schema` (below); `cases`, the ordered list of case ids (the viewer's column order); `open_questions`, `excluded_hits`, `external_propositions`; and `links` whose `from` is an external proposition, if any. |
| `docs/data/<principle>/cases/<case_id>.json` | `{case, positions, links}`: the case, its positions, and the links whose `from` is this case or one of its positions. |

Files are JSON with `indent=1`, so a diff shows one field per line.
`tools/mapdata.py` reassembles a principle into one map with the sections
below; the checker and `tools/render_md.py` work on that.

`tools/check_map.py` checks the following:
- the file layout: `cases` and the files in `cases/` match one to one, a
  file's name is its case id, each position and link is in the right file, and
  every authority in `authorities.json` is used by some principle;
- the shape: required fields and allowed values;
- that ids are unique and every reference points at a real row;
- that every ref exists and each quote occurs in its refs;
- that each evidence tier fits whose reading it is;
- that a `rules_like` link joins rows of agreeing stances, or says why not;
- that case features and structured conditions use the principle's
  `feature_schema`, and that a structured condition does not exclude its own
  case;
- that every `quote_he` has at least two Hebrew words, unless its one word is a
  Gemara term (ורמינהי, תניתוה, קשיא, ...) or is a sage's name with at most a
  few prefix letters (וכדרבא);
- that an `opposes`, `same_dispute_as` or `alternative_reading` link is stored
  in one direction only;
- that the viewer's `START` table in `docs/index.html` has one entry per
  principle, holds nothing the checker cannot parse, and names only rows that
  exist.

It does not check meaning: whether a quote supports a claim, whether a link
points the right way, or whether the map is complete. That is left to review.

## Sections of the reassembled map

| Key | What it holds |
|-----|---------------|
| `principle` | `{id, he, en, stances}`. `stances` lists the positions one can hold on it: `yesh`, `ein`, `split` (yes in one domain, no in another), `safek` (the authority is unsure in this case). |
| `authorities` | `{id, name, he, era, sage}`. `era` is `Tanna`, `Amora`, `Rishon` or `Acharon`. `sage` is optional: the slug in `docs/data/sages.json` (built by `tools/build_sages.py`). Stored in `authorities.json`; a principle's map has the ones it uses. A sage of the transitional generation takes the era of the registry's generation: `tanna-6` is `Tanna`, so R. Chiya and R. Hoshaya are Tannaim here, though some scholars count R. Hoshaya as an Amora. |
| `cases` | `{id, title, summary, refs, features, features_note}`. A case is the concrete situation a sugya rules on. `title` is optional: a short English label of two to five words ("Kutim wine", "Get if I die") that the viewer shows in place of the daf. `features` and `features_note` are optional; see Features below. |
| `positions` | See below. |
| `links` | See below. |
| `external_propositions` | Optional. `{id, principle, claim, authority, refs, quote_he, stance}`: a statement about another principle that a position here depends on. A stub, not a map of that principle; `principle` is that principle's future slug and need not be in `principles.json` yet. `stance` is optional: where the claim is a stance on that principle itself (`yesh`, `ein`, `split` or `safek`), `tools/find_tensions.py` compares it with the authority's rows there once that principle is mapped. |
| `open_questions` | `{q, refs}`: questions the map surfaces. |
| `excluded_hits` | `{ref, reason}`: search hits that are not this principle. |

Refs use Sefaria segment form: `Beitzah 37b:11` for the Bavli, and
`Tosafot on Eruvin 37b:14:1` (amud, comment, paragraph) for Tosafot. Where Sefaria prints the Ran on the Rif's pages (Gittin), his ref is the Rif page and comment, `Ran on Gittin 12b:16`. Quotes are
exact substrings of a ref's Hebrew or Aramaic, nikud stripped. The repo stores refs, quotes and our own
English annotations, never a translation.

## Positions

An authority's stance on the principle in one case, as some reader reports it.

| Field | Meaning |
|-------|---------|
| `id`, `authority`, `case` | Unique id; whose position; the case it is about. |
| `stance` | One of `principle.stances`, or `not_this_principle`: the ruling, as the Gemara ends up explaining it, neither rests on nor proves a stance on this principle. It does not mean the authority rejects it. |
| `conditions` | Optional: the stance holds only in some domain. Needs `conditions_evidence` (a tier). A plain string, or a structured condition written against the principle's features (below). |
| `according_to` | Who reports it: `self` (the authority's own words), `stam` (the anonymous Gemara), or an authority id (an Amora's reading, a commentator). |
| `status` | Where it ends up: `maskana`, `hava_amina`, `rejected`, `reversed`, `deflected`, `contested`, `teiku` (the text leaves it unresolved; compare the `safek` stance). |
| `certainty` | Optional. `possible` when the text only raises it (דילמא, "perhaps"); default `asserted`. |
| `branch` | Optional. The line of argument the row belongs to (e.g. one Amora's swap). Its `status` holds inside that branch only. |
| `evidence` | Tier, below. |
| `refs`, `quote_he`, `note` | Sources, exact quote, optional note. |

Rival readings of one authority are separate rows, never merged. They may share
`according_to` when one reader offers both (link them with `alternative_reading`).

## Features

New in v0.6, and optional throughout: a principle without `feature_schema`
still validates, and its conditions stay plain strings.

`principle.feature_schema` names the features along which the Gemara
distinguishes the principle's cases, each with its allowed values:

```json
"feature_schema": {
 "hangs_on": ["own_choice", "others"],
 "law_level": ["torah", "rabbinic"],
 "stipulation": ["explicit", "none"]
}
```

A case may set any of them, one value each, plus `features_note` saying where
each value comes from. Leave a feature out when the text doesn't settle it; a
missing feature never separates two rows.

```json
"features": {"hangs_on": "own_choice", "law_level": "torah", "stipulation": "explicit"},
"features_note": "He decides later which portion is terumah (Gittin 25a:14-15); tevel is Torah law (Eruvin 37b:13)."
```

A position's `conditions` may then be structured. On a `yesh`, `ein`, `safek`
or `not_this_principle` row, `when` lists the values for which the stance
holds; `text` is the same condition in prose:

```json
"conditions": {"when": {"law_level": ["torah"]}, "text": "in Torah law"}
```

On a `split` row, `yesh` and `ein` say where each side holds. The two must
exclude each other on at least one feature they share:

```json
"conditions": {"yesh": {"law_level": ["rabbinic"]}, "ein": {"law_level": ["torah"]},
               "text": "accepts it in rabbinic law, not in Torah law"}
```

A clause with several features holds only where all of them match. The checker
rejects a structured condition that excludes its own case: a `when` the row's
case falls outside, or a split whose case fits neither side.

`tools/find_tensions.py` treats a tension as explained when one row's `when`
excludes the other row's case, or when the two rows' `when` clauses allow no
common value of some feature. A split reading answers a tension only if the
two rows' cases fall on the sides their stances claim. Two structured
conditions are never compared as text: if their features don't separate the
rows, the tension stays unanswered.

A `split` row clashes with a `yesh` or `ein` row of the same authority in
another case unless that case falls on the split's side of the same stance. With
structured sides the finder places the case by its features; a case it cannot
place stays unanswered. A split whose condition is plain text cannot be placed,
so the finder reports the pair as `unchecked`, apart from what it explains.
Against a split, a `when` row is compared with the split's opposite side only,
not with the split's own case.
A `safek` row clashes with any `yesh` or `ein` row of the same authority, unless
its status is `teiku` (the doubt is the text's, not the authority's). A code's
`safek` is explained only where the Talmud itself leaves the same case open: a
`teiku` safek of a Tanna, an Amora or the anonymous Gemara (in their own words
or as reader), from a source rather than `llm_inferred`. Another code's or a
commentator's doubt, or a contested one, does not explain it.
A `safek` row is not compared with a `split` row (nor a split with a split):
neither is a definite stance the other could be placed against.
The finder also has no way to see that an `ein` holds only to be stringent. By
the Ran (Ran on Gittin 12b:16, quoted in Beit Yosef, Even HaEzer 131:6:1),
Torah law's "no bereira" is a stringency, so a strict `ein` and a doubtful
`safek` in Torah law are one rule; pairs a reviewer settled that way are listed
in `KNOWN_FALSE_POSITIVES` in `tools/find_tensions.py`.

## Evidence tiers

Strongest first. A tier says who stands behind the row, and the checker
requires it to match `according_to`.

1. `explicit`: the authority's own words. Needs `according_to: self`.
2. `amora_attributes`: a named Amora attributes it. Needs an Amora.
3. `stam_attributes`: the anonymous Gemara. Needs `stam`.
4. `commentator`: a named Rishon or Acharon. Needs one.
5. `llm_inferred`: a model's reading. Any `according_to`. A person reviewing a
   row does not raise its tier; only a source does.

A link's tier speaks to the link itself, not to details inferred about its
endpoints.

## Links

| Type | From → to | Meaning |
|------|-----------|---------|
| `follows_from` | position → position | `from` is derived from `to`, or agrees with it (לטעמיה): see `basis` below. `to` is the premise. |
| `opposes` | position → position | Two sides of one machloket: same case, different authorities. |
| `contradicts` | position → position | Same authority, apparent self-contradiction (a kashya). Carries a `resolution`, and may say who raised it (`raised_by`). |
| `defeats_inference` | position → position | `from` blocks the inference that produced `to` (דילמא שאני התם). |
| `reverses_attribution` | position → position | `from` is the swapped reading (איפוך) of `to`. Same authority and case. |
| `alternative_reading` | position → position | `from` is another reading of the same authority in the same case, e.g. a qualified version or a second report. |
| `depends_on` | position → position or external proposition | `from` commits the authority to `to`, a claim about another principle. |
| `same_dispute_as` | case → case | The Gemara equates two disputes (כתנאי). |

Every link has `id`, `type`, `from`, `to`, `refs`, `quote_he`, `evidence`, and
optionally `note`, `status` (as for positions; default `maskana`) and `branch`.

Only `contradicts` has `raised_by`: who asks the kashya. It is `stam` (the
Gemara itself; the default when absent), `self`, or an authority id, e.g.
`tosafot` for a question Tosafot raise against two rows. The link's `evidence`
must fit `raised_by` as a tier fits `according_to` (`stam_attributes` for the
Gemara, `commentator` for Tosafot), unless it is `llm_inferred`. This keeps the
Gemara's kashyot and a commentator's apart: `tools/find_tensions.py` scores its
recall on each separately. A Tanna or Amora who raises one counts with the
Gemara's.

Only `contradicts` has a `resolution: {outcome, refs, evidence, according_to, note}`:
- `outcome` is `answered`, `teyuvta` (the challenge stands and the challenged
  reading is dropped), `teiku` or `open`.
- `evidence` and `according_to` say whose answer it is. An answer that is ours
  is `llm_inferred` and may omit `according_to`.

Only `follows_from` has `basis`, which says what kind of support it records:
- `derivation` (the default): the Gemara derives `from` from `to` (e.g.
  "דהא שמעינן ליה לר' יהודה דלית ליה ברירה"). Without `to`, `from` loses its proof.
- `agreement`: `from` has its own source, and the Gemara notes that it matches
  `to` (ואזדא לטעמיה, a list of sages who hold alike). It carries no proof.

`tools/find_tensions.py` treats both alike: an agreement still shares the
premise. `tools/propagate.py` passes a premise's fall on only through a
derivation.

A `(from, type, to)` triple appears at most once.

## Codes: Rambam and Shulchan Arukh

The codes record how each case is ruled: the Rambam's Mishneh Torah
(`rambam`, a Rishon) and R. Yosef Karo's Shulchan Arukh (`shulchan_arukh`).
The Shulchan Arukh is filed as an Acharon, following the usual convention that
it opens the period of the Acharonim; his Beit Yosef and Kesef Mishneh are filed
with it, so one author's works share an era. The Maggid Mishneh is a Rishon.
The `shulchan_arukh` rows are R. Karo's text, not the Rema's glosses. Sefaria
prints most glosses in small type or after הגה, but not all of them (Yoreh De'ah
234:71 is unmarked), so read a quote in context and check the commentators
before taking it as Karo's. A gloss worth recording goes in its own `rema` row.

Refs: `Mishneh Torah, Sales 22:1` (chapter, halakha), `Shulchan Arukh, Choshen
Mishpat 209:4` (siman, se'if), and commentaries in their Sefaria form, e.g.
`Maggid Mishneh on Mishneh Torah, Sales 22:1:1`, `Beit Yosef, Orach Chayim
397:10:1`, `Siftei Kohen on Shulchan Arukh, Choshen Mishpat 209:4:1`.
`tools/check_map.py` lists the works it accepts.

A code's position is `according_to: self`. It is `explicit` when the code's
words show the stance, and `llm_inferred` when the stance is only our reading of
the ruling; a commentator's reading is `according_to` that commentator.

| Type | From → to | Meaning |
|------|-----------|---------|
| `rules_like` | position → position | `from` (a code) rules like `to` (the row whose side the halacha follows). Same case, different authorities. |

Only a code's row starts a `rules_like` link: `rambam` or `shulchan_arukh`
(`CODES` in `tools/mapdata.py`). Other authorities who rule, such as the Rema
or the Rif, are not codes here; their rulings are positions like any other, and
a new code needs an entry in `CODES` and in this section.

A `rules_like` link must say whose statement it is: `according_to: self` with
`explicit` when the code names the sage or gives an outcome only that side
gives, or a commentator id with `commentator` when, say, the Maggid Mishneh or
the Beit Yosef names the source. It is never `llm_inferred`: where no text says
whom the code follows, there is no link. Its two ends normally share a stance; a `split` code
may rule like a `yesh` or an `ein` row, each in its own domain. Any other
pairing (say, a code that takes a sage's outcome for a reason that is not this
principle) needs `stance_note`, a short line saying why the stances differ.
Only `rules_like` has `stance_note`. A code ruling that seems to contradict
its ruling on another case is a `contradicts` link only when a commentator
raises it (`raised_by`).
