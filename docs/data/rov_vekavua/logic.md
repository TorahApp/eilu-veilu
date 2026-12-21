# Logic check for רוב וקבוע (`rov_vekavua`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `kavua`, where the doubt arose (kavua: where the items are fixed (קבוע); parish: after it separated (פריש)), `domain`, area of law (issura: prohibition (איסורא); tumah: impurity (טומאה); mamona: money (ממונא); yuchasin: lineage (יוחסין); nefashot: capital cases (נפשות); pikuach_nefesh: saving life (פיקוח נפש)), `check`, can it be checked (possible: checking is possible (היכא דאפשר); impossible: checking is impossible (היכא דלא אפשר)), `before_us`, is the majority before us (itei_kaman: a majority before us (רובא דאיתיה קמן); leitei_kaman: a majority not before us (רובא דליתיה קמן)).
Rows the text only raises (certainty: possible), left out of every reading: `p_kahana_shechita`, `p_tosafot_father`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

None.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_rabbanan_cowife_vs_minors`** (Rabbanan (against R. Meir on minors and levirate marriage, Yevamot 119a); raised by the Gemara; outcome teyuvta): `p_rabbanan_cowife_ha` (split in `cowife_pregnant`, per the Gemara, rejected) [yesh where before_us is itei_kaman; ein where before_us is leitei_kaman] vs `p_rabbanan_minors` (yesh in `minor_yibbum`, per the Gemara, maskana). One end is dropped in the map (`p_rabbanan_cowife_ha`). Put back into its reading, `p_rabbanan_cowife_ha` conflicts with that reading whatever the unknown values (tested on the features that reading names): `p_rabbanan_minors`. Features: the recorded values do not part the ends. The smallest fill found that would: `cowife_pregnant.kavua` = kavua, `minor_yibbum.kavua` = parish (not recorded; other unrecorded values may also part them). Recorded answer: The suggestion falls; the Mishna is assigned to R. Meir instead. Sources: Yevamot 119a:7; Yevamot 119a:6; Yevamot 119a:8.
- **`l_rav_cow_vs_ox`** (Rav; raised by the Gemara; outcome answered): `p_rav_cow` (not_this_principle in `cow_fetus`, per the Gemara, maskana) vs `p_rav_ox` (yesh in `ox_sold_gorer`, per the Gemara, maskana). One end rests on something other than this principle, so there is no stance there to compare. Recorded answer: The majority of cows does not decide how the calf died, so the case does not test Rav's majority. Sources: Bava Batra 93a:4; Bava Batra 93a:5; Bava Batra 92b:3; Bava Kamma 46b:3.
- **`l_rav_virgin_vs_ox`** (Rav; raised by the Gemara; outcome answered): `p_rav_virgin` (ein in `virgin_claim`, per Ravina, maskana) [plain-text condition, not read: 'the majority is weakened when the marriage had no publicity (קול)'] vs `p_rav_ox` (yesh in `ox_sold_gorer`, per the Gemara, maskana). The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `ox_sold_gorer.kavua` = parish, `virgin_claim.kavua` = kavua (not recorded; other unrecorded values may also part them). Recorded answer: Ravina's answer (92b:7) as the Gemara restates it: the majority is weakened here. Sources: Bava Batra 92b:6; Bava Batra 92b:7; Bava Batra 92b:9; Bava Batra 92b:3; Bava Kamma 46b:3.
- **`l_shmuel_infant_vs_courtyard`** (Shmuel; raised by the Gemara; outcome answered): `p_shmuel_infant_first` (yesh in `abandoned_infant`, per the Gemara, rejected) [where domain is pikuach_nefesh] vs `p_shmuel_courtyard` (ein in `pikuach_courtyard`, per own words, maskana). One end is dropped in the map (`p_shmuel_infant_first`). Put back into its reading, `p_shmuel_infant_first` conflicts with that reading unless unknown values are filled (tested on the features that reading names). Features: the recorded values do not part the ends. The smallest fill found that would: `abandoned_infant.kavua` = kavua, `pikuach_courtyard.kavua` = parish (not recorded; other unrecorded values may also part them). Recorded answer: Shmuel's comment belongs to the gentile-majority clause, where it says one still clears the rubble. Sources: Ketubot 15b:6; Ketubot 15b:2; Yoma 84b:12.

## 3. Readings with clashing rows

7 readings with rows whose stances clash; 22 hold one stance throughout (or have one row).

### Anonymous baraita: nine shops and found meat, plain reading

Frame `baraita_nine_stores/plain`. 3 rows count, 4 clashing pairs. Features named in its rows' conditions: `kavua`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kavua}: fits as recorded

Rows: `p_baraita_meat_found` (yesh in `meat_found`, per own words, maskana) [where kavua is parish]; `p_baraita_stores_bought` (ein in `nine_stores_bought`, per own words, maskana) [where kavua is kavua]; `p_stores_matza_stam` (split in `matza_mouse`, per the Gemara, maskana) [yesh where kavua is parish; ein where kavua is kavua].

Sources: Ketubot 15a:7; Pesachim 9b:12; Pesachim 9b:11; Pesachim 9b:10.

### R. Meir, as Rav Kahana (Chullin 11b) reads it

Frame `r_meir/rav_kahana`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `check`.
Under those features: fits if filled: `child_beside_dough.check` = possible, `cowife_pregnant.check` = possible, `minor_yibbum.check` = possible.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {check}: fits if filled (3 values): `child_beside_dough.check` = possible, `cowife_pregnant.check` = possible, `minor_yibbum.check` = possible
- {kavua}: fits if filled (4 values): `child_beside_dough.kavua` = parish, `cowife_pregnant.kavua` = parish, `minor_yibbum.kavua` = parish, `shechita_hole.kavua` = kavua

Rows: `p_meir_cowife` (ein in `cowife_pregnant`, per the Gemara, maskana); `p_meir_dough` (ein in `child_beside_dough`, per the Gemara, maskana); `p_meir_minors` (ein in `minor_yibbum`, per own words, maskana); `p_meir_shechita` (yesh in `shechita_hole`, per Rav Kahana (Chullin 11b), maskana) [where check is impossible].

Sources: Yevamot 119a:5; Yevamot 119a:8; Kiddushin 80a:7; Niddah 18b:10; Chullin 11b:10; Chullin 11b:11; Chullin 12a:1.

### R. Yochanan, plain reading

Frame `r_yochanan/plain`. 1 row counts, 1 clashing pair. Features named in its rows' conditions: `kavua`.
Under those features: fits as recorded.
Plain-text splits it cannot place: `p_yochanan_dough`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kavua}: fits as recorded

Rows: `p_yochanan_courtyard` (split in `pikuach_courtyard`, per the Gemara, maskana) [yesh where kavua is parish; ein where kavua is kavua].

Sources: Yoma 84b:15.

### R. Zeira, plain reading

Frame `r_zeira/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `kavua`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kavua}: fits as recorded
- {domain}: fits as recorded *(degenerate)*
- {before_us}: fits if filled (2 values): `stone_into_group.before_us` = leitei_kaman, `tzippori_wagons.before_us` = leitei_kaman
- {check}: fits if filled (3 values): `meat_found.check` = impossible, `stone_into_group.check` = possible, `tzippori_wagons.check` = possible

Rows: `p_zeira_meat_found` (yesh in `meat_found`, per own words, maskana); `p_zeira_stone` (ein in `stone_into_group`, per the Gemara, maskana) [where kavua is kavua]; `p_zeira_tzippori` (ein in `tzippori_wagons`, per own words, maskana) [where kavua is kavua].

Sources: Ketubot 15a:8; Bava Batra 24a:6; Ketubot 15a:13; Ketubot 15a:15; Ketubot 15a:9.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 8 rows count, 21 clashing pairs. Features named in its rows' conditions: `kavua`, `domain`.
Under those features: fits if filled: `abandoned_infant.kavua` = parish, `cow_fetus.kavua` = kavua, `flax_seed.kavua` = kavua, `ox_sold_gorer.kavua` = kavua.
Plain-text splits it cannot place: `p_rambam_tzippori`, `p_rambam_dough`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kavua, domain}: fits if filled (4 values): `abandoned_infant.kavua` = parish, `cow_fetus.kavua` = kavua, `flax_seed.kavua` = kavua, `ox_sold_gorer.kavua` = kavua

Rows: `p_rambam_courtyard` (split in `pikuach_courtyard`, per own words, maskana) [yesh where kavua is parish; ein where kavua is kavua]; `p_rambam_cow` (ein in `cow_fetus`, per own words, maskana) *(model-inferred)* [where domain is mamona]; `p_rambam_flax` (ein in `flax_seed`, per own words, maskana) [where domain is mamona]; `p_rambam_infant` (split in `abandoned_infant`, per own words, maskana) [yesh where domain is issura/mamona; ein where domain is yuchasin]; `p_rambam_matza` (ein in `matza_mouse`, per own words, maskana) [where kavua is kavua]; `p_rambam_meat_found` (yesh in `meat_found`, per own words, maskana) [where kavua is parish]; `p_rambam_ox` (ein in `ox_sold_gorer`, per own words, maskana) *(model-inferred)* [where domain is mamona]; `p_rambam_stores_bought` (ein in `nine_stores_bought`, per own words, maskana) [where kavua is kavua].

Sources: Mishneh Torah, Sabbath 2:20; Mishneh Torah, Sabbath 2:21; Mishneh Torah, Damages to Property 9:3; Mishneh Torah, Sales 16:2; Mishneh Torah, Forbidden Intercourse 15:25; Mishneh Torah, Forbidden Intercourse 15:26; Mishneh Torah, Leavened and Unleavened Bread 2:10; Mishneh Torah, Forbidden Foods 8:11; Mishneh Torah, Forbidden Foods 8:12; Mishneh Torah, Sales 16:5.

### Rav, as Ravina reads it

Frame `rav/ravina`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kavua}: fits if filled (2 values): `ox_sold_gorer.kavua` = parish, `virgin_claim.kavua` = kavua
- {check}: fits if filled (2 values): `ox_sold_gorer.check` = possible, `virgin_claim.check` = impossible
- {before_us}: fits if filled (2 values): `ox_sold_gorer.before_us` = leitei_kaman, `virgin_claim.before_us` = itei_kaman

Rows: `p_rav_ox` (yesh in `ox_sold_gorer`, per the Gemara, maskana); `p_rav_virgin` (ein in `virgin_claim`, per Ravina, maskana) [plain-text condition, not read: 'the majority is weakened when the marriage had no publicity (קול)'].

Sources: Bava Batra 92b:3; Bava Kamma 46b:3; Bava Batra 92b:7; Bava Batra 92b:9.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 7 rows count, 18 clashing pairs. Features named in its rows' conditions: `kavua`, `domain`.
Under those features: fits as recorded.
Plain-text splits it cannot place: `p_sa_tzippori`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kavua}: fits if filled (3 values): `cow_fetus.kavua` = kavua, `flax_seed.kavua` = kavua, `ox_sold_gorer.kavua` = kavua

Rows: `p_sa_courtyard` (split in `pikuach_courtyard`, per own words, maskana) [yesh where kavua is parish; ein where kavua is kavua]; `p_sa_cow` (ein in `cow_fetus`, per own words, maskana) *(model-inferred)* [where domain is mamona]; `p_sa_flax` (ein in `flax_seed`, per own words, maskana) [where domain is mamona]; `p_sa_matza` (split in `matza_mouse`, per own words, maskana) [yesh where kavua is parish; ein where kavua is kavua]; `p_sa_meat_found` (yesh in `meat_found`, per own words, maskana) [where kavua is parish]; `p_sa_ox` (ein in `ox_sold_gorer`, per own words, maskana) [where domain is mamona]; `p_sa_stores_bought` (ein in `nine_stores_bought`, per own words, maskana) [where kavua is kavua].

Sources: Shulchan Arukh, Orach Chayim 329:2; Shulchan Arukh, Choshen Mishpat 399:3; Shulchan Arukh, Choshen Mishpat 232:21; Shulchan Arukh, Orach Chayim 439:1; Shulchan Arukh, Yoreh De'ah 110:3; Shulchan Arukh, Yoreh De'ah 63:1; Shulchan Arukh, Choshen Mishpat 232:23.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `cow_fetus.kavua` | kavua | 2 | `rambam/plain`, `shulchan_arukh/plain` |
| `flax_seed.kavua` | kavua | 2 | `rambam/plain`, `shulchan_arukh/plain` |
| `ox_sold_gorer.kavua` | kavua | 2 | `rambam/plain`, `shulchan_arukh/plain` |
| `ox_sold_gorer.kavua` | parish | 2 | `rav/ravina`, `l_rav_virgin_vs_ox` |
| `virgin_claim.kavua` | kavua | 2 | `rav/ravina`, `l_rav_virgin_vs_ox` |
| `abandoned_infant.kavua` | parish | 1 | `rambam/plain` |
| `child_beside_dough.check` | possible | 1 | `r_meir/rav_kahana` |
| `cowife_pregnant.check` | possible | 1 | `r_meir/rav_kahana` |
| `minor_yibbum.check` | possible | 1 | `r_meir/rav_kahana` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_acha_camel_ha` (yesh in `camel_found_dead`, per the Gemara, hava_amina) in `r_acha_bb_93a/plain` (the reading names no feature, so tested on the whole schema: `kavua`, `domain`, `check`, `before_us`): fits with the other rows of that reading. Sources: Bava Batra 93a:7.
- `p_rabbanan_cowife_ha` (split in `cowife_pregnant`, per the Gemara, rejected) [yesh where before_us is itei_kaman; ein where before_us is leitei_kaman] in `rabbanan_yevamot_119a/plain` (tested on the features that reading names: `before_us`): conflicts with that reading whatever the unknown values: the ein side of the split `p_rabbanan_cowife_ha` against `p_rabbanan_minors` (yesh). Sources: Yevamot 119a:6; Yevamot 119a:8.
- `p_shmuel_infant_first` (yesh in `abandoned_infant`, per the Gemara, rejected) [where domain is pikuach_nefesh] in `shmuel/plain` (tested on the features that reading names: `kavua`, `domain`): conflicts with that reading unless unknown values are filled: `abandoned_infant.kavua` = parish. Sources: Ketubot 15b:2; Ketubot 15b:6.
- `p_tk_camel_ha` (ein in `camel_found_dead`, per the Gemara, hava_amina) in `tanna_kamma_bb_93a/plain` (the reading names no feature, so tested on the whole schema: `kavua`, `domain`, `check`, `before_us`): fits with the other rows of that reading. Sources: Bava Batra 93a:7.
- `p_ybn_tzippori` (yesh in `tzippori_wagons`, per own words, hava_amina) in `r_yochanan_b_nuri/plain` (the reading names no feature, so tested on the whole schema: `kavua`, `domain`, `check`, `before_us`): fits with the other rows of that reading. Sources: Ketubot 14b:12.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'at a crossroads she may marry a kohen only if most passers-by and most of the town they came from are fit; in the town itself, which is fixed, she may not marry a kohen at the outset': `p_rambam_tzippori`, `p_sa_tzippori`.
- 'even when the animals are made to move first': `p_mishna_offering_rava`.
- 'follows the majority only for a piece that did not separate in front of us; one seen separating, or seen taken by the gentile, is as if taken from the shop': `p_rema_meat_found`.
- 'follows the town's majority, not the caravan's': `p_chanina_tzippori_reported`.
- 'she may marry a kohen only with two majorities, the town's and the caravan's; the town's majority alone does not suffice where she went to them, since they are fixed': `p_chanina_tzippori`.
- 'the dough is treated as impure on the child's tendency to touch, but not so surely as to burn terumah': `p_rambam_dough`.
- 'the dough is treated as impure on the majority, but not so surely as to burn terumah': `p_yochanan_dough`.
- 'the majority is weakened when the marriage had no publicity (קול)': `p_rav_virgin`.
- 'with a group of fit men passing as well as the town's majority': `p_ybn_tzippori_rav`.
