# Logic check for קנין פירות כקנין הגוף דמי (`kinyan_peirot`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: none.

## 1. Readings no completion fits

This principle has no `feature_schema` yet, so the checker cannot look for a rule in its features. The clashing pairs are in `tensions.md`.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_tos_yehuda_father_vs_slave`** (R. Yehuda (bar Ilai); raised by Tosafot; outcome answered): `p_yehuda_father_field_rnby` (yesh in `field_bought_from_father`, per Rav Nachman bar Yitzchak, maskana) vs `p_yehuda_slave` (ein in `slave_sold_with_service`, per the Gemara, contested). The map records an answer. Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: Rav Nachman bar Yitzchak's 'in general they hold it' is only a deflection: he means the Mishna proves nothing. Tosafot on Bava Batra also read Arakhin as naming R. Shimon alone; our printed Arakhin 26b:21 names both. Sources: Tosafot on Gittin 48a:13:1; Tosafot on Bava Batra 50a:10:1; Gittin 48a:13; Arakhin 26b:21; Bava Kamma 90a:6; Bava Batra 50a:10.

## 3. Readings with clashing rows

1 reading with rows whose stances clash; 22 hold one stance throughout (or have one row).

### R. Yehuda (bar Ilai), as Rav Nachman bar Yitzchak reads it

Frame `r_yehuda/rav_nachman_b_yitzchak`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

No feature set fits.

Rows: `p_yehuda_father_field_rnby` (yesh in `field_bought_from_father`, per Rav Nachman bar Yitzchak, maskana); `p_yehuda_slave` (ein in `slave_sold_with_service`, per the Gemara, contested).

Sources: Gittin 48a:13; Arakhin 26b:21; Bava Kamma 90a:6; Bava Batra 50a:10.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

None.

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_shimon_father_field_stam` (ein in `field_bought_from_father`, per the Gemara, deflected) in `r_shimon/plain` (the reading names no feature, so tested on the whole schema: none): fits with the other rows of that reading. Sources: Gittin 48a:12; Arakhin 26b:20.
- `p_shmuel_melog_son_yosef` (yesh in `melog_written_to_son`, per Rav Yosef, rejected) in `shmuel/rav_yosef` (the reading names no feature, so tested on the whole schema: none): fits with the other rows of that reading. Sources: Bava Kamma 88b:13; Bava Kamma 88b:14; Bava Kamma 88b:15.
- `p_wife_baraita_yochanan_v1` (yesh in `wife_bikkurim`, per R. Yochanan, deflected) in `baraita_ulveitecha/r_yochanan [First version (Gittin 47b:9-10)]` (the reading names no feature, so tested on the whole schema: none): fits with the other rows of that reading. Sources: Gittin 47b:9.
- `p_yehuda_father_field_stam` (ein in `field_bought_from_father`, per the Gemara, deflected) in `r_yehuda/plain` (the reading names no feature, so tested on the whole schema: none): fits with the other rows of that reading. Sources: Gittin 48a:12; Arakhin 26b:20.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'from the second jubilee cycle on': `p_rl_jubilee_chisda`.
- 'when the seller sells the field again after it returned to him in a jubilee': `p_rambam_jubilee`.
- `l_tos_yehuda_father_vs_slave` (no feature parts it). Recorded answer: Rav Nachman bar Yitzchak's 'in general they hold it' is only a deflection: he means the Mishna proves nothing. Tosafot on Bava Batra also read Arakhin as naming R. Shimon alone; our printed Arakhin 26b:21 names both.
