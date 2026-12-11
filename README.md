# eilu-veilu

EXPERIMENTAL: Try to graph/map out opinions within Torah.

A map of shitot: who holds what on a Talmudic principle, where the Gemara
carries one view from one sugya to another, and where an authority seems to
contradict himself.

The name is from Eruvin 13b: *eilu va'eilu divrei Elokim chayim*, "these and
these are the words of the living God". The goal is to map disagreements, not
to decide them. Nothing here is psak.

## How it works

- Each principle (starting with *bereira*, retroactive clarification) gets a
  map in `docs/data/<principle>/`: `principle.json` lists its cases in order
  and holds its open questions, and each case has a file in `cases/` with its
  positions and the links that start there. Authorities are shared by all
  principles, in `docs/data/authorities.json`; `docs/data/principles.json`
  lists the principles. `map.md` is a readable summary generated from them.
- To add a principle: create `docs/data/<principle>/` with a `principle.json`
  and one file per case in `cases/`, add any new authorities to
  `authorities.json`, and add the principle to `principles.json`.
- Every position and link cites the segments it comes from and quotes the
  Aramaic exactly. It also says whose reading it is (the authority himself,
  the anonymous Gemara, a named Amora or a commentator) and how strong the
  evidence is. Rows that are our own reading are labelled model-inferred; a
  person checking a row does not upgrade it, only a source does.
- The map covers selected sugyot, found by searching for the word ברירה. A
  sugya that uses the idea without the word may be missing.
- [SCHEMA.md](SCHEMA.md) defines the format. `tools/check_map.py` checks the
  shape, that every ref exists, that each quote occurs in its refs, and that
  each evidence tier fits whose reading it is. It cannot check that a quote
  supports the claim, so the content still needs review.

## Viewer

`docs/index.html` is a static page (no build step) served by GitHub Pages from
`docs/`. It shows a grid of authorities by case, with each position coloured by
stance and faded when it is not where the sugya ends up. Pick a position to see
the quote, whose reading it is, the evidence tier and the links to other
positions. The Tensions tab lists the open questions, self-contradictions and
disputes. To try it locally: `python3 -m http.server -d docs`.

## Finding contradictions

`tools/find_tensions.py` looks for the kind of contradiction the Gemara itself
raises: one authority holding opposite stances in two cases (or sure in one and
unsure in the other, or a split that the other case falls on the wrong side
of), even across two Amoraim's readings of him; two of an authority's own
rulings in one case whose stances clash and that no link relates; or a position
that follows from a premise the same reader rejects elsewhere. Each candidate is
labelled unanswered, explained, unchecked (a plain-text split the engine cannot
place), answered or known false positive, and written to
`docs/data/<principle>/tensions.md`. The `contradicts` links are used only as an
answer key, to measure recall; the rules never read them. Each link says who
raised the kashya (`raised_by`), and recall is reported separately for the
Gemara's own kashyot and for those Tosafot raise. Where a Tosafot kashya needs a
row that Tosafot themselves report, the report marks it, since the engine could
see that row. A candidate is a question to check against the text, not a
finding.

## Running the tools

The tools read the Bavli's Aramaic from the public
[TorahLM](https://torahlm.org) API and cache each amud under `.cache/`. Python
3.10+ and no dependencies.

```bash
python3 tools/extract_passages.py ברירה > docs/data/bereira/passages.json
python3 tools/check_map.py docs/data/bereira
python3 tools/render_md.py docs/data/bereira   # regenerate map.md's tables
python3 tools/find_tensions.py                 # regenerate each tensions.md
python3 tools/propagate.py docs/data/bereira --assume p_yehuda_kutim_wineskin  # what-if simulation, not the text
python3 -m unittest discover -s tools -p 'test_*.py'  # all the tests
python3 tools/privacy_check.py
```

Three read-only reports help find and check work. They print to stdout (or
`--out`, never under `docs/data/`) and change no data:

```bash
python3 tools/discover_coverage.py docs/data/bereira  # cross-referenced passages the map lacks
python3 tools/audit_claims.py docs/data/bereira       # blind audit queue (JSONL): rows, context, flags
python3 tools/upgrade_inferred.py docs/data/bereira   # llm_inferred rows and the commentaries on their refs
```

The cross-references come from Sefaria's public links API (refs and titles
only, no text), cached under `.cache/links/`; the coverage report counts the
undated links it can't file. `audit_claims.py --codes-only` keeps the Rambam,
Shulchan Arukh and Rema rows. A listed passage or flag is a place to read, not
a finding.

## Sources and licensing

Refs follow Sefaria's segment numbering. The repo stores refs, short quotes
and our own annotations, not translations. The English translation the text
comes with is CC BY-NC and is not redistributed here.

Sage names, generations and places in `docs/data/sages.json` come from the
registry in [talmud.dev](https://github.com/Shaun-Regenbaum/talmud)
(`rabbi-places.json`), which is built from Sefaria's person topics.
`tools/build_sages.py` regenerates it and records the registry commit it read.

## Status

Early and unreviewed. Expect errors; corrections with a source are welcome.
