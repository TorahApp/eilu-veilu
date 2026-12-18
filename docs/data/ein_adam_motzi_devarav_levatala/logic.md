# Logic check for אין אדם מוציא דבריו לבטלה (`ein_adam_motzi_devarav_levatala`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `wording`, wording (alai: 'upon me' (עלי); harei_zo: 'this is' (הרי זו)), `owner`, whose property (own: his own; others: another's).

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

- **Rambam (Mishneh Torah), plain reading**: `p_rambam_self` (yesh) against `p_rambam_impure` (ein). This rests on model-inferred rows (`p_rambam_impure`, `p_rambam_self`). Rows: `p_rambam_impure` (ein in `impure_animal_burnt_offering`, per own words, maskana) *(model-inferred)*; `p_rambam_self` (yesh in `consecrating_self`, per own words, maskana) *(model-inferred)*. Sources: Mishneh Torah, Substitution 2:1; Mishneh Torah, Sacrificial Procedure 15:6; Kessef Mishneh on Mishneh Torah, Substitution 2:1:1; Kessef Mishneh on Mishneh Torah, Sacrificial Procedure 15:6:1; Mishneh Torah, Appraisals and Devoted Property 6:20; Mishneh LaMelech on Mishneh Torah, Appraisals and Devoted Property 6:20:1.
- **Rambam (Mishneh Torah), as Kesef Mishneh (R. Yosef Karo) reads it**: `p_rambam_self` (yesh) against `p_rambam_impure` (ein). This rests on model-inferred rows (`p_rambam_impure`, `p_rambam_self`). Rows: `p_rambam_impure` (ein in `impure_animal_burnt_offering`, per own words, maskana) *(model-inferred)*; `p_rambam_self` (yesh in `consecrating_self`, per own words, maskana) *(model-inferred)*. Sources: Mishneh Torah, Substitution 2:1; Mishneh Torah, Sacrificial Procedure 15:6; Kessef Mishneh on Mishneh Torah, Substitution 2:1:1; Kessef Mishneh on Mishneh Torah, Sacrificial Procedure 15:6:1; Mishneh Torah, Appraisals and Devoted Property 6:20; Mishneh LaMelech on Mishneh Torah, Appraisals and Devoted Property 6:20:1.

The readings below pair a reader with a branch on which he has no row of his own: the pairing is the checker's, not the reader's.

- **Rav, as Tosafot Rid (R. Isaiah di Trani) reads it, with the rows of Rabba's version of Rav (Gittin 38b:8), paired by the checker**: `p_rav_pesach_rid` (yesh) against `p_rav_slave_rabba` (ein). Rows: `p_rav_pesach_rid` (yesh in `pesach_meat`, per Tosafot Rid (R. Isaiah di Trani), maskana); `p_rav_slave_rabba` (ein in `consecrating_slave`, per the Gemara, contested). Sources: Pesachim 53a:13; Tosafot Rid on Pesachim 53a:1; Tosafot on Pesachim 53a:13:1; Gittin 38b:8; Gittin 39a:1.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_bsh_lentils_contradicts_figs`** (Beit Shammai; raised by the Gemara; outcome teyuvta): `p_bsh_lentils_chizkiyah` (ein in `barley_meal_offering`, per Chizkiyah, rejected) *(model-inferred)* vs `p_bsh_figs` (yesh in `nazir_from_figs`, per the Gemara, maskana). One end is dropped in the map (`p_bsh_lentils_chizkiyah`). Put back into its reading, `p_bsh_lentils_chizkiyah` conflicts with that reading unless unknown values are filled (the reading names no feature, so tested on the whole schema). Features: the recorded values do not part the ends. The smallest fill found that would: `nazir_from_figs.wording` = harei_zo (not recorded; other unrecorded values may also part them). Recorded answer: The challenge stands and Chizkiyah retracts tying the Menachot Mishna to Beit Shammai's figs ruling (Tosafot Nazir 9b:7:2, Rashi Menachot 103a:10:1), shifting to R. Yochanan's reading. He does not retract his lentils exemption itself; Rava explains that the Mishna turns on mistake (barley, not lentils, Menachot 103a:12) and that Chizkiyah read Beit Shammai on figs like R. Yehuda (Nazir 9b:8). Sources: Nazir 9b:7; Tosafot on Nazir 9b:7:1; Nazir 9b:6; Tosafot on Nazir 9b:7:2; Nazir 9a:5.
- **`l_rambam_self_vs_under_month`** (Rambam (Mishneh Torah); raised by Mishneh LaMelech (R. Yehudah Rosanes); outcome open): `p_rambam_self` (yesh in `consecrating_self`, per own words, maskana) *(model-inferred)* vs `p_rambam_under_month` (ein in `under_month_valuation`, per Kesef Mishneh (R. Yosef Karo), maskana). The map records it as left standing (teyuvta, open or teiku). Features: recorded case values part the two ends on `wording`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_rambam_self`, {wording} does not fit. In the whole reading of `p_rambam_under_month`, {wording} does not fit. Recorded answer: The Mishneh LaMelech leaves open how the Rambam can follow the baraita of Gittin 39a (attributed to R. Meir) when he rules against R. Meir in Appraisals 1:3. Sources: Mishneh LaMelech on Mishneh Torah, Appraisals and Devoted Property 6:20:1; Mishneh Torah, Appraisals and Devoted Property 6:20; Mishneh Torah, Appraisals and Devoted Property 1:3; Kessef Mishneh on Mishneh Torah, Appraisals and Devoted Property 1:3:1.
- **`l_rambam_self_vs_vessel`** (Rambam (Mishneh Torah); raised by Mishneh LaMelech (R. Yehudah Rosanes); outcome open): `p_rambam_self` (yesh in `consecrating_self`, per own words, maskana) *(model-inferred)* vs `p_rambam_vessel` (ein in `vessel_valuation`, per Kesef Mishneh (R. Yosef Karo), maskana). The map records it as left standing (teyuvta, open or teiku). Features: recorded case values part the two ends on `wording`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_rambam_self`, {wording} does not fit. In the whole reading of `p_rambam_vessel`, {wording} does not fit. Recorded answer: The Mishneh LaMelech cites chapter 1, where Appraisals 1:3 explicitly covers valuing a vessel alongside an under-month infant ('הרי זה כאומר ערך כלי זה עלי ואינו חיב כלום'), and leaves open how that squares with following the Gittin 39a baraita on consecrating oneself. Sources: Mishneh LaMelech on Mishneh Torah, Appraisals and Devoted Property 6:20:1; Mishneh Torah, Appraisals and Devoted Property 6:20; Mishneh Torah, Appraisals and Devoted Property 1:3; Kessef Mishneh on Mishneh Torah, Appraisals and Devoted Property 1:3:1.
- **`l_rav_slave_vs_limb`** (Rav; raised by Tosafot; outcome answered): `p_rav_slave_rabba` (ein in `consecrating_slave`, per the Gemara, contested) vs `p_rav_limb` (yesh in `limb_valuation`, per the Gemara, maskana). A reader's own row replaces one end (`p_rav_limb_tosafot`). Features: recorded case values part the two ends on `wording`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_rav_slave_rabba`, {wording} fits if unknown values are filled. In the whole reading of `p_rav_limb`, {wording} fits as recorded. Recorded answer: Rav was only stating the implication of R. Meir's view in Arakhin 20a, not ruling that way himself. Sources: Tosafot on Gittin 39a:1:1; Gittin 38b:8; Gittin 39a:1; Arakhin 20a:16; Arakhin 20a:17.
- **`l_rav_slave_vs_vessel`** (Rav; raised by Tosafot; outcome answered): `p_rav_slave_rabba` (ein in `consecrating_slave`, per the Gemara, contested) vs `p_rav_vessel` (yesh in `vessel_valuation`, per the Gemara, maskana). A reader's own row replaces one end (`p_rav_vessel_tosafot`). Features: recorded case values part the two ends on `wording`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_rav_slave_rabba`, {wording} fits if unknown values are filled. In the whole reading of `p_rav_vessel`, {wording} fits as recorded. Recorded answer: Tosafot answer that Rav in Arakhin 5a and Sanhedrin 15a was stating R. Meir's view without adopting it himself. Tosafot on Sanhedrin 15a:1:1 add a second answer: Gittin 38b has two versions of Rav, one about consecrating and one about declaring ownerless. Sources: Tosafot on Gittin 39a:1:1; Tosafot on Sanhedrin 15a:1:1; Gittin 38b:8; Gittin 39a:1; Arakhin 5a:19; Sanhedrin 14b:14; Sanhedrin 15a:1.

## 3. Readings with clashing rows

6 readings with rows whose stances clash; 15 hold one stance throughout (or have one row).

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: none.

No feature set fits.

Rows: `p_rambam_impure` (ein in `impure_animal_burnt_offering`, per own words, maskana) *(model-inferred)*; `p_rambam_limb` (ein in `limb_valuation`, per own words, maskana) *(model-inferred)*; `p_rambam_self` (yesh in `consecrating_self`, per own words, maskana) *(model-inferred)*.

Sources: Mishneh Torah, Substitution 2:1; Mishneh Torah, Sacrificial Procedure 15:6; Kessef Mishneh on Mishneh Torah, Substitution 2:1:1; Kessef Mishneh on Mishneh Torah, Sacrificial Procedure 15:6:1; Mishneh Torah, Appraisals and Devoted Property 2:1; Kessef Mishneh on Mishneh Torah, Appraisals and Devoted Property 2:1:1; Mishneh Torah, Appraisals and Devoted Property 6:20; Mishneh LaMelech on Mishneh Torah, Appraisals and Devoted Property 6:20:1.

### Rambam (Mishneh Torah), as Kesef Mishneh (R. Yosef Karo) reads it

Frame `rambam/kesef_mishneh`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: none.

No feature set fits.

Rows: `p_rambam_impure` (ein in `impure_animal_burnt_offering`, per own words, maskana) *(model-inferred)*; `p_rambam_limb` (ein in `limb_valuation`, per own words, maskana) *(model-inferred)*; `p_rambam_self` (yesh in `consecrating_self`, per own words, maskana) *(model-inferred)*; `p_rambam_under_month` (ein in `under_month_valuation`, per Kesef Mishneh (R. Yosef Karo), maskana); `p_rambam_vessel` (ein in `vessel_valuation`, per Kesef Mishneh (R. Yosef Karo), maskana).

Sources: Mishneh Torah, Substitution 2:1; Mishneh Torah, Sacrificial Procedure 15:6; Kessef Mishneh on Mishneh Torah, Substitution 2:1:1; Kessef Mishneh on Mishneh Torah, Sacrificial Procedure 15:6:1; Mishneh Torah, Appraisals and Devoted Property 2:1; Kessef Mishneh on Mishneh Torah, Appraisals and Devoted Property 2:1:1; Mishneh Torah, Appraisals and Devoted Property 6:20; Mishneh LaMelech on Mishneh Torah, Appraisals and Devoted Property 6:20:1; Mishneh Torah, Appraisals and Devoted Property 1:3; Kessef Mishneh on Mishneh Torah, Appraisals and Devoted Property 1:3:1.

### Rav, plain reading, within: Rabba's version of Rav (Gittin 38b:8)

Frame `rav/plain [Rabba's version of Rav (Gittin 38b:8)]`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {wording}: fits if filled (1 value): `fellows_animal_hekdesh.wording` = alai

Rows: `p_rav_fellows_animal` (yesh in `fellows_animal_hekdesh`, per the Gemara, maskana); `p_rav_limb` (yesh in `limb_valuation`, per the Gemara, maskana); `p_rav_slave_rabba` (ein in `consecrating_slave`, per the Gemara, contested); `p_rav_vessel` (yesh in `vessel_valuation`, per the Gemara, maskana).

Sources: Arakhin 5b:3; Arakhin 5b:4; Arakhin 5b:5; Arakhin 20a:16; Arakhin 20a:17; Gittin 38b:8; Gittin 39a:1; Arakhin 5a:19; Sanhedrin 14b:14; Sanhedrin 15a:1.

### Rav, as Rav Ashi reads it, with the rows of Rabba's version of Rav (Gittin 38b:8), paired by the checker

Frame `rav/rav_ashi [Rabba's version of Rav (Gittin 38b:8)]`. 4 rows count, 6 clashing pairs. Features named in its rows' conditions: `wording`, `owner`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {wording}: fits as recorded

Rows: `p_rav_fellows_animal_ashi` (split in `fellows_animal_hekdesh`, per Rav Ashi, maskana) [yesh where wording is alai; ein where wording is harei_zo, owner is others]; `p_rav_limb` (yesh in `limb_valuation`, per the Gemara, maskana); `p_rav_slave_rabba` (ein in `consecrating_slave`, per the Gemara, contested); `p_rav_vessel` (yesh in `vessel_valuation`, per the Gemara, maskana).

Sources: Arakhin 5b:6; Rashi on Arakhin 5b:6:1; Rashi on Arakhin 5b:6:2; Arakhin 20a:16; Arakhin 20a:17; Gittin 38b:8; Gittin 39a:1; Arakhin 5a:19; Sanhedrin 14b:14; Sanhedrin 15a:1.

### Rav, as Rav Ashi reads it, with the rows of Rav Yosef's version of Rav (Gittin 38b:9), paired by the checker

Frame `rav/rav_ashi [Rav Yosef's version of Rav (Gittin 38b:9)]`. 3 rows count, 3 clashing pairs. Features named in its rows' conditions: `wording`, `owner`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {wording}: fits as recorded

Rows: `p_rav_fellows_animal_ashi` (split in `fellows_animal_hekdesh`, per Rav Ashi, maskana) [yesh where wording is alai; ein where wording is harei_zo, owner is others]; `p_rav_limb` (yesh in `limb_valuation`, per the Gemara, maskana); `p_rav_vessel` (yesh in `vessel_valuation`, per the Gemara, maskana).

Sources: Arakhin 5b:6; Rashi on Arakhin 5b:6:1; Rashi on Arakhin 5b:6:2; Arakhin 20a:16; Arakhin 20a:17; Arakhin 5a:19; Sanhedrin 14b:14; Sanhedrin 15a:1.

### Rav, as Tosafot Rid (R. Isaiah di Trani) reads it, with the rows of Rabba's version of Rav (Gittin 38b:8), paired by the checker

Frame `rav/tosafot_rid [Rabba's version of Rav (Gittin 38b:8)]`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: none.

No feature set fits.

Rows: `p_rav_fellows_animal` (yesh in `fellows_animal_hekdesh`, per the Gemara, maskana); `p_rav_limb` (yesh in `limb_valuation`, per the Gemara, maskana); `p_rav_pesach_rid` (yesh in `pesach_meat`, per Tosafot Rid (R. Isaiah di Trani), maskana); `p_rav_slave_rabba` (ein in `consecrating_slave`, per the Gemara, contested); `p_rav_vessel` (yesh in `vessel_valuation`, per the Gemara, maskana).

Sources: Arakhin 5b:3; Arakhin 5b:4; Arakhin 5b:5; Arakhin 20a:16; Arakhin 20a:17; Pesachim 53a:13; Tosafot Rid on Pesachim 53a:1; Tosafot on Pesachim 53a:13:1; Gittin 38b:8; Gittin 39a:1; Arakhin 5a:19; Sanhedrin 14b:14; Sanhedrin 15a:1.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `fellows_animal_hekdesh.wording` | alai | 1 | `rav/plain [Rabba's version of Rav (Gittin 38b:8)]` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_bsh_cow_rami` (yesh in `cow_and_door_nazir`, per Rami bar Chama, rejected) in `beit_shammai/rami_bar_chama [R. Natan, first version (Nazir 9b:1)]` (the reading names no feature, so tested on the whole schema: `wording`, `owner`): fits with the other rows of that reading. Sources: Nazir 10a:3; Nazir 10a:4; Rashi on Nazir 10a:2:1.
- `p_bsh_figs_ha` (yesh in `nazir_from_figs`, per the Gemara, hava_amina) in `beit_shammai/plain [R. Natan, first version (Nazir 9b:1)]` (the reading names no feature, so tested on the whole schema: `wording`, `owner`): fits with the other rows of that reading. Sources: Nazir 9a:2; Nazir 9a:4.
- `p_bsh_lentils_chizkiyah` (ein in `barley_meal_offering`, per Chizkiyah, rejected) *(model-inferred)* in `beit_shammai/chizkiyah [Before Chizkiyah's retraction (Nazir 9b:4-7)]` (the reading names no feature, so tested on the whole schema: `wording`, `owner`): conflicts with that reading unless unknown values are filled: `nazir_from_figs.wording` = harei_zo. Sources: Nazir 9b:6; Nazir 9b:7; Tosafot on Nazir 9b:7:1; Tosafot on Nazir 9b:7:2.
- `p_tk_barley_chizkiyah` (yesh in `barley_meal_offering`, per Chizkiyah, rejected) in `tanna_kamma_menachot_103a/chizkiyah [Before Chizkiyah's retraction (Nazir 9b:4-7)]` (the reading names no feature, so tested on the whole schema: `wording`, `owner`): fits with the other rows of that reading. Sources: Nazir 9b:4; Tosafot on Nazir 9b:4:1.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

None.
