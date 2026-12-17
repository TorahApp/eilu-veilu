# Logic check for אדם מקנה דבר שלא בא לעולם (`davar_shelo_ba`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `act` (kinyan / kiddushin / hekdesh / neder / terumah), `object` (owned / not_owned / not_in_world), `recipient` (in_world / not_in_world / none), `likelihood` (bound_to_come / contingent).
Rows the text only raises (certainty: possible), left out of every reading: `p_beroka_unborn`, `p_rami_vow_self`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

None.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_p_rambam_konam_neder_contradicts_p_rambam_surplus`** (Rambam (Mishneh Torah); raised by Ran (R. Nissim of Gerona); outcome answered): `p_rambam_konam_neder` (split in `konam_hands`, per Beit Yosef (R. Yosef Karo), maskana) [plain-text condition, not read: 'A konam (sanctity of the body) takes hold of what does not yet exist; consecration for value does not.'] vs `p_rambam_surplus` (ein in `wife_surplus`, per own words, maskana). One end is a plain-text split, which the checker cannot place. Recorded answer: Beit Yosef and Kesef Mishneh: konamot are a sanctity of the body, which cancels a lien and takes hold even of what is not yet in existence; the rule against consecrating such things concerns consecration for value. The Lechem Mishneh rejects this answer ('ולא נתברר לי תירוצא דמר'), citing the Rambam's own requirement of a pregnant animal for a burnt-offering vow on its offspring, so for him the question stays. Sources: Mishneh Torah, Vows 12:10; Mishneh Torah, Appraisals and Devoted Property 6:26; Beit Yosef, Yoreh De'ah 234:95:1; Kessef Mishneh on Mishneh Torah, Vows 12:10:1; Mishneh Torah, Appraisals and Devoted Property 6:28.
- **`l_p_sa_hekdesh_price_contradicts_p_sa_hekdesh_price_land`** (Shulchan Arukh (R. Yosef Karo); raised by Rema (R. Moshe Isserles); outcome answered): `p_sa_hekdesh_price_rema` (split in `hekdesh_future_price`, per Rema (R. Moshe Isserles), maskana) [plain-text condition, not read: 'direct consecration wording ('יהיה הקדש') and a dying man's charity pledge bind on what does not yet exist in 212:7, unlike ordinary transfers'] vs `p_sa_hekdesh_price_land` (ein in `hekdesh_future_price`, per own words, maskana). One end is a plain-text split, which the checker cannot place. Recorded answer: The Sma: the vow takes hold only on things that come by themselves, like a cow's young or a tree's fruit; buying land is not in his hands and does not come by itself. The Shach (212:12:1) accepts the Rema's charge against a different distinction, and a gloss there sides with the Rema. Sources: Shulchan Arukh, Choshen Mishpat 212:9; Shulchan Arukh, Choshen Mishpat 212:7.
- **`l_shmuel_surplus_konam`** (Shmuel; raised by the Gemara; outcome answered): `p_shmuel_surplus` (ein in `wife_surplus`, per the Gemara, maskana) vs `p_shmuel_konam` (yesh in `konam_hands`, per the Gemara, hava_amina). One end is dropped in the map (`p_shmuel_konam`). Put back into its reading, `p_shmuel_konam` fits with the other rows of that reading (the reading names no feature, so tested on the whole schema). Features: recorded case values part the two ends on `act`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_shmuel_surplus`, {act} fits as recorded. In the whole reading of `p_shmuel_konam`, {act} fits as recorded. Recorded answer: The ruling like R. Yochanan ben Nuri is not about this principle: she vowed on her hands, which exist. Rav Yosef's answer (konamot differ) falls to Abaye first. In Ketubot, after this answer is pressed, Rav Ashi gives another: a konam is a sanctity of the body. Sources: Nedarim 85a:9; Nedarim 85b:1; Ketubot 59a:7; Ketubot 59a:6.

## 3. Readings with clashing rows

21 readings with rows whose stances clash; 24 hold one stance throughout (or have one row).

### R. Meir, plain reading

Frame `r_meir/plain`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: `recipient`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {recipient}: fits as recorded
- {object}: fits if filled (2 values): `firstborn_yakir.object` = not_in_world, `kiddushin_after_conversion.object` = not_in_world
- {likelihood}: fits if filled (4 values): `daikni_lien.likelihood` = contingent, `firstborn_yakir.likelihood` = contingent, `recipient_not_born.likelihood` = bound_to_come, `wife_surplus.likelihood` = contingent

Rows: `p_meir_conv_stam` (yesh in `kiddushin_after_conversion`, per the Gemara, maskana); `p_meir_daikni` (yesh in `daikni_lien`, per the Gemara, maskana); `p_meir_surplus_stam` (yesh in `wife_surplus`, per the Gemara, contested); `p_meir_unborn_stam` (ein in `recipient_not_born`, per the Gemara, maskana) [where recipient is not_in_world]; `p_meir_yakir` (yesh in `firstborn_yakir`, per the Gemara, maskana).

Sources: Bava Metzia 16b:4; Bava Metzia 16b:7; Ketubot 58b:11; Ketubot 58b:12; Bava Batra 157a:6; Bava Batra 157b:1; Bava Batra 157b:4; Bava Batra 157b:7; Ketubot 58b:9; Nedarim 85b:1; Bava Batra 141b:5; Bava Batra 141b:6; Bava Batra 127b:10; Bava Batra 127b:11; Kiddushin 78b:13.

### R. Meir, as Abaye reads it

Frame `r_meir/abaye`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `recipient`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {recipient}: fits as recorded
- {object}: fits if filled (3 values): `firstborn_yakir.object` = not_in_world, `hekdesh_future_price.object` = not_in_world, `kiddushin_after_conversion.object` = not_in_world
- {likelihood}: fits if filled (5 values): `daikni_lien.likelihood` = contingent, `firstborn_yakir.likelihood` = contingent, `hekdesh_future_price.likelihood` = contingent, `recipient_not_born.likelihood` = bound_to_come, `wife_surplus.likelihood` = contingent

Rows: `p_meir_conv_abaye` (yesh in `kiddushin_after_conversion`, per Abaye, maskana); `p_meir_daikni` (yesh in `daikni_lien`, per the Gemara, maskana); `p_meir_hekdesh_abaye` (yesh in `hekdesh_future_price`, per Abaye, maskana); `p_meir_surplus_stam` (yesh in `wife_surplus`, per the Gemara, contested); `p_meir_unborn_stam` (ein in `recipient_not_born`, per the Gemara, maskana) [where recipient is not_in_world]; `p_meir_yakir` (yesh in `firstborn_yakir`, per the Gemara, maskana).

Sources: Kiddushin 62b:11; Kiddushin 63a:2; Bava Batra 157a:6; Bava Batra 157b:1; Bava Batra 157b:4; Bava Batra 157b:7; Arakhin 20b:9; Arakhin 21a:4; Ketubot 58b:9; Nedarim 85b:1; Bava Batra 141b:5; Bava Batra 141b:6; Bava Batra 127b:10; Bava Batra 127b:11; Kiddushin 78b:13.

### R. Meir, as Rami bar Chama reads it

Frame `r_meir/rami_bar_chama`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `recipient`, `likelihood`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act, object}: fits if filled (1 value): `firstborn_yakir.object` = not_owned
- {act, likelihood}: fits if filled (3 values): `daikni_lien.likelihood` = bound_to_come, `firstborn_yakir.likelihood` = bound_to_come, `recipient_not_born.likelihood` = contingent
- {object, likelihood}: fits if filled (3 values): `firstborn_yakir.object` = not_owned, `kiddushin_after_conversion.object` = not_owned, `wife_surplus.likelihood` = bound_to_come

Rows: `p_meir_conv_stam` (yesh in `kiddushin_after_conversion`, per the Gemara, maskana); `p_meir_daikni` (yesh in `daikni_lien`, per the Gemara, maskana); `p_meir_keifel_rbc` (ein in `deposit_double_payment`, per Rami bar Chama, maskana) [where likelihood is contingent]; `p_meir_surplus_stam` (yesh in `wife_surplus`, per the Gemara, contested); `p_meir_unborn_stam` (ein in `recipient_not_born`, per the Gemara, maskana) [where recipient is not_in_world]; `p_meir_yakir` (yesh in `firstborn_yakir`, per the Gemara, maskana).

Sources: Bava Metzia 16b:4; Bava Metzia 16b:7; Ketubot 58b:11; Ketubot 58b:12; Bava Batra 157a:6; Bava Batra 157b:1; Bava Batra 157b:4; Bava Batra 157b:7; Bava Metzia 33b:13; Bava Metzia 34a:1; Ketubot 58b:9; Nedarim 85b:1; Bava Batra 141b:5; Bava Batra 141b:6; Bava Batra 127b:10; Bava Batra 127b:11; Kiddushin 78b:13.

### R. Meir, as Rav reads it

Frame `r_meir/rav`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `recipient`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {recipient}: fits as recorded
- {object}: fits if filled (3 values): `firstborn_yakir.object` = not_in_world, `hekdesh_future_price.object` = not_in_world, `kiddushin_after_conversion.object` = not_in_world
- {likelihood}: fits if filled (5 values): `daikni_lien.likelihood` = contingent, `firstborn_yakir.likelihood` = contingent, `hekdesh_future_price.likelihood` = contingent, `recipient_not_born.likelihood` = bound_to_come, `wife_surplus.likelihood` = contingent

Rows: `p_meir_conv_stam` (yesh in `kiddushin_after_conversion`, per the Gemara, maskana); `p_meir_daikni` (yesh in `daikni_lien`, per the Gemara, maskana); `p_meir_hekdesh_rav` (yesh in `hekdesh_future_price`, per Rav, maskana); `p_meir_surplus_stam` (yesh in `wife_surplus`, per the Gemara, contested); `p_meir_unborn_stam` (ein in `recipient_not_born`, per the Gemara, maskana) [where recipient is not_in_world]; `p_meir_yakir` (yesh in `firstborn_yakir`, per the Gemara, maskana).

Sources: Bava Metzia 16b:4; Bava Metzia 16b:7; Ketubot 58b:11; Ketubot 58b:12; Bava Batra 157a:6; Bava Batra 157b:1; Bava Batra 157b:4; Bava Batra 157b:7; Arakhin 20b:8; Arakhin 21a:4; Ketubot 58b:9; Nedarim 85b:1; Bava Batra 141b:5; Bava Batra 141b:6; Bava Batra 127b:10; Bava Batra 127b:11; Kiddushin 78b:13.

### R. Meir, as Rav Ashi reads it

Frame `r_meir/rav_ashi`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: `recipient`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {recipient}: fits as recorded
- {object}: fits if filled (2 values): `firstborn_yakir.object` = not_in_world, `kiddushin_after_conversion.object` = not_in_world
- {likelihood}: fits if filled (4 values): `daikni_lien.likelihood` = contingent, `firstborn_yakir.likelihood` = contingent, `recipient_not_born.likelihood` = bound_to_come, `wife_surplus.likelihood` = contingent

Rows: `p_meir_conv_stam` (yesh in `kiddushin_after_conversion`, per the Gemara, maskana); `p_meir_daikni` (yesh in `daikni_lien`, per the Gemara, maskana); `p_meir_surplus_stam` (yesh in `wife_surplus`, per the Gemara, contested); `p_meir_unborn_ashi` (ein in `recipient_not_born`, per Rav Ashi, maskana) [where recipient is not_in_world]; `p_meir_yakir` (yesh in `firstborn_yakir`, per the Gemara, maskana).

Sources: Bava Metzia 16b:4; Bava Metzia 16b:7; Ketubot 58b:11; Ketubot 58b:12; Bava Batra 157a:6; Bava Batra 157b:1; Bava Batra 157b:4; Bava Batra 157b:7; Ketubot 58b:9; Nedarim 85b:1; Gittin 13b:10; Gittin 13b:11; Bava Batra 127b:10; Bava Batra 127b:11; Kiddushin 78b:13.

### R. Meir, as Rav Chisda reads it

Frame `r_meir/rav_chisda`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `recipient`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {recipient}: fits as recorded
- {object}: fits if filled (3 values): `firstborn_yakir.object` = not_in_world, `hekdesh_future_price.object` = not_in_world, `kiddushin_after_conversion.object` = not_in_world
- {likelihood}: fits if filled (5 values): `daikni_lien.likelihood` = contingent, `firstborn_yakir.likelihood` = contingent, `hekdesh_future_price.likelihood` = contingent, `recipient_not_born.likelihood` = bound_to_come, `wife_surplus.likelihood` = contingent

Rows: `p_meir_conv_stam` (yesh in `kiddushin_after_conversion`, per the Gemara, maskana); `p_meir_daikni` (yesh in `daikni_lien`, per the Gemara, maskana); `p_meir_hekdesh_chisda` (yesh in `hekdesh_future_price`, per Rav Chisda, maskana); `p_meir_surplus_stam` (yesh in `wife_surplus`, per the Gemara, contested); `p_meir_unborn_stam` (ein in `recipient_not_born`, per the Gemara, maskana) [where recipient is not_in_world]; `p_meir_yakir` (yesh in `firstborn_yakir`, per the Gemara, maskana).

Sources: Bava Metzia 16b:4; Bava Metzia 16b:7; Ketubot 58b:11; Ketubot 58b:12; Bava Batra 157a:6; Bava Batra 157b:1; Bava Batra 157b:4; Bava Batra 157b:7; Arakhin 20b:9; Arakhin 21a:4; Ketubot 58b:9; Nedarim 85b:1; Bava Batra 141b:5; Bava Batra 141b:6; Bava Batra 127b:10; Bava Batra 127b:11; Kiddushin 78b:13.

### R. Meir, as Rav Nachman bar Yitzchak reads it

Frame `r_meir/rav_nachman_b_yitzchak`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: `recipient`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {recipient}: fits as recorded
- {object}: fits if filled (2 values): `firstborn_yakir.object` = not_in_world, `kiddushin_after_conversion.object` = not_in_world
- {likelihood}: fits if filled (4 values): `daikni_lien.likelihood` = contingent, `firstborn_yakir.likelihood` = contingent, `recipient_not_born.likelihood` = bound_to_come, `wife_surplus.likelihood` = contingent

Rows: `p_meir_conv_nby` (yesh in `kiddushin_after_conversion`, per Rav Nachman bar Yitzchak, maskana); `p_meir_daikni` (yesh in `daikni_lien`, per the Gemara, maskana); `p_meir_surplus_stam` (yesh in `wife_surplus`, per the Gemara, contested); `p_meir_unborn_stam` (ein in `recipient_not_born`, per the Gemara, maskana) [where recipient is not_in_world]; `p_meir_yakir` (yesh in `firstborn_yakir`, per the Gemara, maskana).

Sources: Yevamot 93a:4; Yevamot 93b:4; Bava Batra 157a:6; Bava Batra 157b:1; Bava Batra 157b:4; Bava Batra 157b:7; Ketubot 58b:9; Nedarim 85b:1; Bava Batra 141b:5; Bava Batra 141b:6; Bava Batra 127b:10; Bava Batra 127b:11; Kiddushin 78b:13.

### R. Meir, as Rav Papa reads it

Frame `r_meir/rav_papa`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: `recipient`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {recipient}: fits as recorded
- {object}: fits if filled (2 values): `firstborn_yakir.object` = not_in_world, `kiddushin_after_conversion.object` = not_in_world
- {likelihood}: fits if filled (4 values): `daikni_lien.likelihood` = contingent, `firstborn_yakir.likelihood` = contingent, `recipient_not_born.likelihood` = bound_to_come, `wife_surplus.likelihood` = contingent

Rows: `p_meir_conv_stam` (yesh in `kiddushin_after_conversion`, per the Gemara, maskana); `p_meir_daikni` (yesh in `daikni_lien`, per the Gemara, maskana); `p_meir_surplus_stam` (yesh in `wife_surplus`, per the Gemara, contested); `p_meir_unborn_papa` (ein in `recipient_not_born`, per Rav Papa, maskana) [where recipient is not_in_world]; `p_meir_yakir` (yesh in `firstborn_yakir`, per the Gemara, maskana).

Sources: Bava Metzia 16b:4; Bava Metzia 16b:7; Ketubot 58b:11; Ketubot 58b:12; Bava Batra 157a:6; Bava Batra 157b:1; Bava Batra 157b:4; Bava Batra 157b:7; Ketubot 58b:9; Nedarim 85b:1; Bava Batra 131a:7; Bava Batra 131a:8; Bava Batra 127b:10; Bava Batra 127b:11; Kiddushin 78b:13.

### R. Meir, as Reish Lakish reads it

Frame `r_meir/reish_lakish`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `recipient`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {recipient}: fits as recorded
- {object}: fits if filled (2 values): `firstborn_yakir.object` = not_in_world, `kiddushin_after_conversion.object` = not_in_world
- {likelihood}: fits if filled (3 values): `daikni_lien.likelihood` = contingent, `firstborn_yakir.likelihood` = contingent, `recipient_not_born.likelihood` = bound_to_come

Rows: `p_meir_conv_stam` (yesh in `kiddushin_after_conversion`, per the Gemara, maskana); `p_meir_daikni` (yesh in `daikni_lien`, per the Gemara, maskana); `p_meir_unborn_stam` (ein in `recipient_not_born`, per the Gemara, maskana) [where recipient is not_in_world]; `p_meir_yakir` (yesh in `firstborn_yakir`, per the Gemara, maskana).

Sources: Bava Metzia 16b:4; Bava Metzia 16b:7; Ketubot 58b:11; Ketubot 58b:12; Bava Batra 157a:6; Bava Batra 157b:1; Bava Batra 157b:4; Bava Batra 157b:7; Bava Batra 141b:5; Bava Batra 141b:6; Bava Batra 127b:10; Bava Batra 127b:11; Kiddushin 78b:13.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 10 rows count, 9 clashing pairs. Features named in its rows' conditions: none.
Plain-text splits it cannot place: `p_rambam_daikni`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {likelihood}: fits if filled (8 values): `artisan_partnership.likelihood` = bound_to_come, `cistern_dovecote_hekdesh.likelihood` = bound_to_come, `field_when_i_buy.likelihood` = bound_to_come, `hekdesh_future_price.likelihood` = bound_to_come, `loan_transfer.likelihood` = bound_to_come, `marriage_psikah.likelihood` = bound_to_come, `recipient_not_born.likelihood` = bound_to_come, `wife_surplus.likelihood` = bound_to_come

Rows: `p_rambam_artisan` (ein in `artisan_partnership`, per own words, maskana); `p_rambam_cistern` (ein in `cistern_dovecote_hekdesh`, per own words, maskana) *(model-inferred)*; `p_rambam_field` (ein in `field_when_i_buy`, per own words, maskana); `p_rambam_hekdesh_price` (ein in `hekdesh_future_price`, per own words, maskana); `p_rambam_knas` (safek in `slave_sold_for_fine`, per own words, maskana); `p_rambam_loan` (ein in `loan_transfer`, per own words, maskana); `p_rambam_palm` (ein in `palm_fruits_sale`, per own words, maskana); `p_rambam_psikah` (ein in `marriage_psikah`, per own words, maskana); `p_rambam_surplus` (ein in `wife_surplus`, per own words, maskana); `p_rambam_unborn` (ein in `recipient_not_born`, per own words, maskana).

Sources: Mishneh Torah, Agents and Partners 4:2; Mishneh Torah, Trespass 5:6; Mishneh Torah, Sales 22:5; Maggid Mishneh on Mishneh Torah, Sales 22:5:2; Mishneh Torah, Appraisals and Devoted Property 6:26; Mishneh Torah, Appraisals and Devoted Property 6:31; Mishneh Torah, Sales 22:15; Mishneh Torah, Sales 22:16; Mishneh Torah, Sales 22:17; Mishneh Torah, Sales 23:3; Maggid Mishneh on Mishneh Torah, Sales 23:3:1; Mishneh Torah, Sales 22:9; Mishneh Torah, Agents and Partners 3:7; Mishneh Torah, Sales 22:1; Mishneh Torah, Sales 22:2; Mishneh Torah, Ownerless Property and Gifts 6:17; Mishneh Torah, Appraisals and Devoted Property 6:28; Mishneh Torah, Sales 22:10; Mishneh Torah, Sales 22:11; Mishneh Torah, Sales 22:12; Mishneh Torah, Ownerless Property and Gifts 8:5.

### Rambam (Mishneh Torah), as Beit Yosef (R. Yosef Karo) reads it

Frame `rambam/beit_yosef`. 10 rows count, 9 clashing pairs. Features named in its rows' conditions: none.
Plain-text splits it cannot place: `p_rambam_konam_neder`, `p_rambam_daikni`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {likelihood}: fits if filled (8 values): `artisan_partnership.likelihood` = bound_to_come, `cistern_dovecote_hekdesh.likelihood` = bound_to_come, `field_when_i_buy.likelihood` = bound_to_come, `hekdesh_future_price.likelihood` = bound_to_come, `loan_transfer.likelihood` = bound_to_come, `marriage_psikah.likelihood` = bound_to_come, `recipient_not_born.likelihood` = bound_to_come, `wife_surplus.likelihood` = bound_to_come

Rows: `p_rambam_artisan` (ein in `artisan_partnership`, per own words, maskana); `p_rambam_cistern` (ein in `cistern_dovecote_hekdesh`, per own words, maskana) *(model-inferred)*; `p_rambam_field` (ein in `field_when_i_buy`, per own words, maskana); `p_rambam_hekdesh_price` (ein in `hekdesh_future_price`, per own words, maskana); `p_rambam_knas` (safek in `slave_sold_for_fine`, per own words, maskana); `p_rambam_loan` (ein in `loan_transfer`, per own words, maskana); `p_rambam_palm` (ein in `palm_fruits_sale`, per own words, maskana); `p_rambam_psikah` (ein in `marriage_psikah`, per own words, maskana); `p_rambam_surplus` (ein in `wife_surplus`, per own words, maskana); `p_rambam_unborn` (ein in `recipient_not_born`, per own words, maskana).

Sources: Mishneh Torah, Agents and Partners 4:2; Mishneh Torah, Trespass 5:6; Mishneh Torah, Sales 22:5; Maggid Mishneh on Mishneh Torah, Sales 22:5:2; Mishneh Torah, Appraisals and Devoted Property 6:26; Mishneh Torah, Appraisals and Devoted Property 6:31; Mishneh Torah, Sales 22:15; Mishneh Torah, Sales 22:16; Mishneh Torah, Sales 22:17; Mishneh Torah, Sales 23:3; Maggid Mishneh on Mishneh Torah, Sales 23:3:1; Mishneh Torah, Sales 22:9; Mishneh Torah, Agents and Partners 3:7; Mishneh Torah, Sales 22:1; Mishneh Torah, Sales 22:2; Mishneh Torah, Ownerless Property and Gifts 6:17; Mishneh Torah, Appraisals and Devoted Property 6:28; Mishneh Torah, Sales 22:10; Mishneh Torah, Sales 22:11; Mishneh Torah, Sales 22:12; Mishneh Torah, Ownerless Property and Gifts 8:5.

### Rambam (Mishneh Torah), as Vilna Gaon (Be'ur HaGra) reads it

Frame `rambam/gra`. 9 rows count, 8 clashing pairs. Features named in its rows' conditions: none.
Plain-text splits it cannot place: `p_rambam_hekdesh_price_gra`, `p_rambam_daikni`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {likelihood}: fits if filled (7 values): `artisan_partnership.likelihood` = bound_to_come, `cistern_dovecote_hekdesh.likelihood` = bound_to_come, `field_when_i_buy.likelihood` = bound_to_come, `loan_transfer.likelihood` = bound_to_come, `marriage_psikah.likelihood` = bound_to_come, `recipient_not_born.likelihood` = bound_to_come, `wife_surplus.likelihood` = bound_to_come

Rows: `p_rambam_artisan` (ein in `artisan_partnership`, per own words, maskana); `p_rambam_cistern` (ein in `cistern_dovecote_hekdesh`, per own words, maskana) *(model-inferred)*; `p_rambam_field` (ein in `field_when_i_buy`, per own words, maskana); `p_rambam_knas` (safek in `slave_sold_for_fine`, per own words, maskana); `p_rambam_loan` (ein in `loan_transfer`, per own words, maskana); `p_rambam_palm` (ein in `palm_fruits_sale`, per own words, maskana); `p_rambam_psikah` (ein in `marriage_psikah`, per own words, maskana); `p_rambam_surplus` (ein in `wife_surplus`, per own words, maskana); `p_rambam_unborn` (ein in `recipient_not_born`, per own words, maskana).

Sources: Mishneh Torah, Agents and Partners 4:2; Mishneh Torah, Trespass 5:6; Mishneh Torah, Sales 22:5; Maggid Mishneh on Mishneh Torah, Sales 22:5:2; Mishneh Torah, Sales 23:3; Maggid Mishneh on Mishneh Torah, Sales 23:3:1; Mishneh Torah, Sales 22:9; Mishneh Torah, Agents and Partners 3:7; Mishneh Torah, Sales 22:1; Mishneh Torah, Sales 22:2; Mishneh Torah, Ownerless Property and Gifts 6:17; Mishneh Torah, Appraisals and Devoted Property 6:26; Mishneh Torah, Appraisals and Devoted Property 6:28; Mishneh Torah, Sales 22:10; Mishneh Torah, Sales 22:11; Mishneh Torah, Sales 22:12; Mishneh Torah, Ownerless Property and Gifts 8:5.

### Rambam (Mishneh Torah), as Kesef Mishneh (R. Yosef Karo) reads it

Frame `rambam/kesef_mishneh`. 12 rows count, 11 clashing pairs. Features named in its rows' conditions: none.
Plain-text splits it cannot place: `p_rambam_daikni`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act, likelihood}: fits if filled (5 values): `artisan_partnership.likelihood` = bound_to_come, `field_when_i_buy.likelihood` = bound_to_come, `loan_transfer.likelihood` = bound_to_come, `marriage_psikah.likelihood` = bound_to_come, `recipient_not_born.likelihood` = bound_to_come
- {object, likelihood}: fits if filled (7 values): `artisan_partnership.likelihood` = bound_to_come, `cistern_dovecote_hekdesh.likelihood` = bound_to_come, `hekdesh_future_price.object` = not_owned, `kiddushin_after_conversion.object` = not_owned, `loan_transfer.likelihood` = bound_to_come, `terumah_attached_bed.likelihood` = bound_to_come, `wife_surplus.likelihood` = bound_to_come

Rows: `p_rambam_artisan` (ein in `artisan_partnership`, per own words, maskana); `p_rambam_cistern` (ein in `cistern_dovecote_hekdesh`, per own words, maskana) *(model-inferred)*; `p_rambam_conv` (ein in `kiddushin_after_conversion`, per Kesef Mishneh (R. Yosef Karo), maskana); `p_rambam_field` (ein in `field_when_i_buy`, per own words, maskana); `p_rambam_hekdesh_price` (ein in `hekdesh_future_price`, per own words, maskana); `p_rambam_knas` (safek in `slave_sold_for_fine`, per own words, maskana); `p_rambam_loan` (ein in `loan_transfer`, per own words, maskana); `p_rambam_palm` (ein in `palm_fruits_sale`, per own words, maskana); `p_rambam_psikah` (ein in `marriage_psikah`, per own words, maskana); `p_rambam_surplus` (ein in `wife_surplus`, per own words, maskana); `p_rambam_terumah` (ein in `terumah_attached_bed`, per Kesef Mishneh (R. Yosef Karo), maskana); `p_rambam_unborn` (ein in `recipient_not_born`, per own words, maskana).

Sources: Mishneh Torah, Agents and Partners 4:2; Mishneh Torah, Trespass 5:6; Mishneh Torah, Marriage 7:14; Mishneh Torah, Marriage 7:15; Kessef Mishneh on Mishneh Torah, Marriage 7:15:1; Mishneh Torah, Sales 22:5; Maggid Mishneh on Mishneh Torah, Sales 22:5:2; Mishneh Torah, Appraisals and Devoted Property 6:26; Mishneh Torah, Appraisals and Devoted Property 6:31; Mishneh Torah, Sales 22:15; Mishneh Torah, Sales 22:16; Mishneh Torah, Sales 22:17; Mishneh Torah, Sales 23:3; Maggid Mishneh on Mishneh Torah, Sales 23:3:1; Mishneh Torah, Sales 22:9; Mishneh Torah, Agents and Partners 3:7; Mishneh Torah, Sales 22:1; Mishneh Torah, Sales 22:2; Mishneh Torah, Ownerless Property and Gifts 6:17; Mishneh Torah, Appraisals and Devoted Property 6:28; Mishneh Torah, Heave Offerings 5:9; Kessef Mishneh on Mishneh Torah, Heave Offerings 5:9:1; Mishneh Torah, Sales 22:10; Mishneh Torah, Sales 22:11; Mishneh Torah, Sales 22:12; Mishneh Torah, Ownerless Property and Gifts 8:5.

### Rambam (Mishneh Torah), as Maggid Mishneh (R. Vidal of Tolosa) reads it

Frame `rambam/maggid_mishneh`. 10 rows count, 9 clashing pairs. Features named in its rows' conditions: none.
Plain-text splits it cannot place: `p_rambam_daikni`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {likelihood}: fits if filled (8 values): `artisan_partnership.likelihood` = bound_to_come, `cistern_dovecote_hekdesh.likelihood` = bound_to_come, `field_when_i_buy.likelihood` = bound_to_come, `hekdesh_future_price.likelihood` = bound_to_come, `loan_transfer.likelihood` = bound_to_come, `marriage_psikah.likelihood` = bound_to_come, `recipient_not_born.likelihood` = bound_to_come, `wife_surplus.likelihood` = bound_to_come

Rows: `p_rambam_artisan` (ein in `artisan_partnership`, per own words, maskana); `p_rambam_cistern` (ein in `cistern_dovecote_hekdesh`, per own words, maskana) *(model-inferred)*; `p_rambam_field` (ein in `field_when_i_buy`, per own words, maskana); `p_rambam_hekdesh_price` (ein in `hekdesh_future_price`, per own words, maskana); `p_rambam_knas` (safek in `slave_sold_for_fine`, per own words, maskana); `p_rambam_loan` (ein in `loan_transfer`, per own words, maskana); `p_rambam_palm` (ein in `palm_fruits_sale`, per own words, maskana); `p_rambam_psikah` (ein in `marriage_psikah`, per own words, maskana); `p_rambam_surplus` (ein in `wife_surplus`, per own words, maskana); `p_rambam_unborn` (ein in `recipient_not_born`, per own words, maskana).

Sources: Mishneh Torah, Agents and Partners 4:2; Mishneh Torah, Trespass 5:6; Mishneh Torah, Sales 22:5; Maggid Mishneh on Mishneh Torah, Sales 22:5:2; Mishneh Torah, Appraisals and Devoted Property 6:26; Mishneh Torah, Appraisals and Devoted Property 6:31; Mishneh Torah, Sales 22:15; Mishneh Torah, Sales 22:16; Mishneh Torah, Sales 22:17; Mishneh Torah, Sales 23:3; Maggid Mishneh on Mishneh Torah, Sales 23:3:1; Mishneh Torah, Sales 22:9; Mishneh Torah, Agents and Partners 3:7; Mishneh Torah, Sales 22:1; Mishneh Torah, Sales 22:2; Mishneh Torah, Ownerless Property and Gifts 6:17; Mishneh Torah, Appraisals and Devoted Property 6:28; Mishneh Torah, Sales 22:10; Mishneh Torah, Sales 22:11; Mishneh Torah, Sales 22:12; Mishneh Torah, Ownerless Property and Gifts 8:5.

### Rav Huna, as Rav Nachman bar Yitzchak reads it

Frame `rav_huna/rav_nachman_b_yitzchak`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {object}: fits as recorded
- {recipient}: fits as recorded
- {likelihood}: fits if filled (1 value): `recipient_not_born.likelihood` = contingent

Rows: `p_huna_fetus` (ein in `recipient_not_born`, per own words, contested) *(model-inferred)*; `p_huna_palm_nby` (yesh in `palm_fruits_sale`, per Rav Nachman bar Yitzchak, contested).

Sources: Bava Batra 141b:3; Bava Batra 142a:1; Bava Batra 142a:2; Yevamot 93a:4; Yevamot 93a:5.

### Rema (R. Moshe Isserles), plain reading

Frame `rema/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits as recorded
- {object}: fits if filled (1 value): `hekdesh_future_price.object` = not_owned
- {likelihood}: fits if filled (2 values): `artisan_partnership.likelihood` = contingent, `hekdesh_future_price.likelihood` = bound_to_come

Rows: `p_rema_artisan` (yesh in `artisan_partnership`, per own words, maskana) [plain-text condition, not read: 'in a mutual partnership where both artisans work and bind themselves to share future earnings (some say even without a kinyan; some allow retraction for future earnings)']; `p_rema_hekdesh_price` (ein in `hekdesh_future_price`, per own words, maskana) [plain-text condition, not read: 'only a living vower's explicit future promise ('I will give it') binds as a vow; direct consecration or a dying man's pledge of future fruit fails'].

Sources: Shulchan Arukh, Choshen Mishpat 176:3; Shulchan Arukh, Choshen Mishpat 212:7.

### Rema (R. Moshe Isserles), as Taz (Turei Zahav, R. David HaLevi Segal) reads it

Frame `rema/turei_zahav`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits as recorded *(degenerate)*
- {object}: fits if filled (2 values): `hekdesh_future_price.object` = not_owned, `konam_hands.object` = not_owned
- {likelihood}: fits if filled (3 values): `artisan_partnership.likelihood` = contingent, `hekdesh_future_price.likelihood` = bound_to_come, `konam_hands.likelihood` = bound_to_come

Rows: `p_rema_artisan` (yesh in `artisan_partnership`, per own words, maskana) [plain-text condition, not read: 'in a mutual partnership where both artisans work and bind themselves to share future earnings (some say even without a kinyan; some allow retraction for future earnings)']; `p_rema_hekdesh_price` (ein in `hekdesh_future_price`, per own words, maskana) [plain-text condition, not read: 'only a living vower's explicit future promise ('I will give it') binds as a vow; direct consecration or a dying man's pledge of future fruit fails']; `p_rema_konam` (ein in `konam_hands`, per Taz (Turei Zahav, R. David HaLevi Segal), maskana).

Sources: Shulchan Arukh, Choshen Mishpat 176:3; Shulchan Arukh, Choshen Mishpat 212:7; Shulchan Arukh, Yoreh De'ah 234:71; Turei Zahav on Shulchan Arukh, Yoreh De'ah 234:64.

### Shmuel, plain reading

Frame `shmuel/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits as recorded
- {object}: fits as recorded
- {recipient}: fits as recorded
- {likelihood}: fits if filled (2 values): `recipient_not_born.likelihood` = contingent, `wife_surplus.likelihood` = bound_to_come

Rows: `p_shmuel_fetus` (yesh in `recipient_not_born`, per own words, contested) *(model-inferred)*; `p_shmuel_surplus` (ein in `wife_surplus`, per the Gemara, maskana).

Sources: Bava Batra 142b:7; Ketubot 59a:6; Nedarim 85b:1.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 11 rows count, 10 clashing pairs. Features named in its rows' conditions: `act`, `recipient`.
Under those features: fits as recorded.
Plain-text splits it cannot place: `p_sa_daikni`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits as recorded
- {likelihood}: fits if filled (9 values): `artisan_partnership.likelihood` = bound_to_come, `field_when_i_buy.likelihood` = bound_to_come, `hekdesh_future_price.likelihood` = bound_to_come, `loan_transfer.likelihood` = bound_to_come, `marriage_psikah.likelihood` = bound_to_come, `recipient_not_born.likelihood` = bound_to_come, `terumah_attached_bed.likelihood` = bound_to_come, `vow_on_self_future.likelihood` = contingent, `wife_surplus.likelihood` = bound_to_come

Rows: `p_sa_artisan` (ein in `artisan_partnership`, per own words, maskana); `p_sa_field` (ein in `field_when_i_buy`, per own words, maskana); `p_sa_hekdesh_price` (ein in `hekdesh_future_price`, per own words, maskana); `p_sa_hekdesh_price_land` (ein in `hekdesh_future_price`, per own words, maskana); `p_sa_loan` (ein in `loan_transfer`, per own words, maskana); `p_sa_palm` (ein in `palm_fruits_sale`, per own words, maskana); `p_sa_psikah` (ein in `marriage_psikah`, per own words, maskana); `p_sa_surplus` (ein in `wife_surplus`, per own words, maskana); `p_sa_terumah` (ein in `terumah_attached_bed`, per own words, maskana) *(model-inferred)*; `p_sa_unborn` (ein in `recipient_not_born`, per own words, maskana); `p_sa_vow_self` (yesh in `vow_on_self_future`, per own words, maskana) [where act is neder, recipient is none].

Sources: Shulchan Arukh, Choshen Mishpat 176:3; Shulchan Arukh, Choshen Mishpat 209:5; Shulchan Arukh, Choshen Mishpat 211:1; Shulchan Arukh, Choshen Mishpat 212:7; Shulchan Arukh, Choshen Mishpat 212:9; Shulchan Arukh, Choshen Mishpat 211:7; Shulchan Arukh, Choshen Mishpat 209:4; Shulchan Arukh, Even HaEzer 51:1; Shulchan Arukh, Even HaEzer 81:1; Shulchan Arukh, Yoreh De'ah 331:55; Shulchan Arukh, Choshen Mishpat 210:1; Shulchan Arukh, Choshen Mishpat 210:2; Shulchan Arukh, Choshen Mishpat 61:4; Beur HaGra on Shulchan Arukh, Choshen Mishpat 61:14; Shulchan Arukh, Yoreh De'ah 204:4.

### Shulchan Arukh (R. Yosef Karo), as Beit Yosef (R. Yosef Karo) reads it

Frame `shulchan_arukh/beit_yosef`. 12 rows count, 11 clashing pairs. Features named in its rows' conditions: `act`, `recipient`.
Under those features: fits as recorded.
Plain-text splits it cannot place: `p_sa_konam`, `p_sa_daikni`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits as recorded
- {recipient, likelihood}: fits if filled (2 values): `terumah_attached_bed.likelihood` = bound_to_come, `vow_on_self_future.likelihood` = contingent
- {object, likelihood}: fits if filled (7 values): `artisan_partnership.likelihood` = bound_to_come, `hekdesh_future_price.object` = not_owned, `kiddushin_after_conversion.object` = not_owned, `loan_transfer.likelihood` = bound_to_come, `terumah_attached_bed.likelihood` = bound_to_come, `vow_on_self_future.likelihood` = contingent, `wife_surplus.likelihood` = bound_to_come

Rows: `p_sa_artisan` (ein in `artisan_partnership`, per own words, maskana); `p_sa_conv` (ein in `kiddushin_after_conversion`, per Beit Yosef (R. Yosef Karo), maskana); `p_sa_field` (ein in `field_when_i_buy`, per own words, maskana); `p_sa_hekdesh_price` (ein in `hekdesh_future_price`, per own words, maskana); `p_sa_hekdesh_price_land` (ein in `hekdesh_future_price`, per own words, maskana); `p_sa_loan` (ein in `loan_transfer`, per own words, maskana); `p_sa_palm` (ein in `palm_fruits_sale`, per own words, maskana); `p_sa_psikah` (ein in `marriage_psikah`, per own words, maskana); `p_sa_surplus` (ein in `wife_surplus`, per own words, maskana); `p_sa_terumah` (ein in `terumah_attached_bed`, per own words, maskana) *(model-inferred)*; `p_sa_unborn` (ein in `recipient_not_born`, per own words, maskana); `p_sa_vow_self` (yesh in `vow_on_self_future`, per own words, maskana) [where act is neder, recipient is none].

Sources: Shulchan Arukh, Choshen Mishpat 176:3; Shulchan Arukh, Even HaEzer 40:5; Beit Yosef, Even HaEzer 40:6:1; Shulchan Arukh, Choshen Mishpat 209:5; Shulchan Arukh, Choshen Mishpat 211:1; Shulchan Arukh, Choshen Mishpat 212:7; Shulchan Arukh, Choshen Mishpat 212:9; Shulchan Arukh, Choshen Mishpat 211:7; Shulchan Arukh, Choshen Mishpat 209:4; Shulchan Arukh, Even HaEzer 51:1; Shulchan Arukh, Even HaEzer 81:1; Shulchan Arukh, Yoreh De'ah 331:55; Shulchan Arukh, Choshen Mishpat 210:1; Shulchan Arukh, Choshen Mishpat 210:2; Shulchan Arukh, Choshen Mishpat 61:4; Beur HaGra on Shulchan Arukh, Choshen Mishpat 61:14; Shulchan Arukh, Yoreh De'ah 204:4.

### Shulchan Arukh (R. Yosef Karo), as Rema (R. Moshe Isserles) reads it

Frame `shulchan_arukh/rema`. 9 rows count, 8 clashing pairs. Features named in its rows' conditions: `act`, `recipient`.
Under those features: fits as recorded.
Plain-text splits it cannot place: `p_sa_hekdesh_price_rema`, `p_sa_daikni`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits as recorded
- {likelihood}: fits if filled (8 values): `artisan_partnership.likelihood` = bound_to_come, `field_when_i_buy.likelihood` = bound_to_come, `loan_transfer.likelihood` = bound_to_come, `marriage_psikah.likelihood` = bound_to_come, `recipient_not_born.likelihood` = bound_to_come, `terumah_attached_bed.likelihood` = bound_to_come, `vow_on_self_future.likelihood` = contingent, `wife_surplus.likelihood` = bound_to_come

Rows: `p_sa_artisan` (ein in `artisan_partnership`, per own words, maskana); `p_sa_field` (ein in `field_when_i_buy`, per own words, maskana); `p_sa_loan` (ein in `loan_transfer`, per own words, maskana); `p_sa_palm` (ein in `palm_fruits_sale`, per own words, maskana); `p_sa_psikah` (ein in `marriage_psikah`, per own words, maskana); `p_sa_surplus` (ein in `wife_surplus`, per own words, maskana); `p_sa_terumah` (ein in `terumah_attached_bed`, per own words, maskana) *(model-inferred)*; `p_sa_unborn` (ein in `recipient_not_born`, per own words, maskana); `p_sa_vow_self` (yesh in `vow_on_self_future`, per own words, maskana) [where act is neder, recipient is none].

Sources: Shulchan Arukh, Choshen Mishpat 176:3; Shulchan Arukh, Choshen Mishpat 209:5; Shulchan Arukh, Choshen Mishpat 211:1; Shulchan Arukh, Choshen Mishpat 211:7; Shulchan Arukh, Choshen Mishpat 209:4; Shulchan Arukh, Even HaEzer 51:1; Shulchan Arukh, Even HaEzer 81:1; Shulchan Arukh, Yoreh De'ah 331:55; Shulchan Arukh, Choshen Mishpat 210:1; Shulchan Arukh, Choshen Mishpat 210:2; Shulchan Arukh, Choshen Mishpat 61:4; Beur HaGra on Shulchan Arukh, Choshen Mishpat 61:14; Shulchan Arukh, Yoreh De'ah 204:4.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `artisan_partnership.likelihood` | bound_to_come | 5 | `rambam/plain`, `rambam/beit_yosef`, `rambam/gra`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `field_when_i_buy.likelihood` | bound_to_come | 5 | `rambam/plain`, `rambam/beit_yosef`, `rambam/gra`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `loan_transfer.likelihood` | bound_to_come | 5 | `rambam/plain`, `rambam/beit_yosef`, `rambam/gra`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `marriage_psikah.likelihood` | bound_to_come | 5 | `rambam/plain`, `rambam/beit_yosef`, `rambam/gra`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `recipient_not_born.likelihood` | bound_to_come | 5 | `rambam/plain`, `rambam/beit_yosef`, `rambam/gra`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `cistern_dovecote_hekdesh.likelihood` | bound_to_come | 4 | `rambam/plain`, `rambam/beit_yosef`, `rambam/gra`, `rambam/maggid_mishneh` |
| `wife_surplus.likelihood` | bound_to_come | 4 | `rambam/plain`, `rambam/beit_yosef`, `rambam/gra`, `rambam/maggid_mishneh` |
| `hekdesh_future_price.likelihood` | bound_to_come | 3 | `rambam/plain`, `rambam/beit_yosef`, `rambam/maggid_mishneh` |
| `firstborn_yakir.object` | not_owned | 1 | `r_meir/rami_bar_chama` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_akiva_konam_stam` (yesh in `konam_hands`, per the Gemara, deflected) in `r_akiva/plain` (the reading names no feature, so tested on the whole schema: `act`, `object`, `recipient`, `likelihood`): fits with the other rows of that reading. Sources: Yevamot 92b:10; Yevamot 93a:3; Kiddushin 63a:5.
- `p_mishna_keifel_rbc` (yesh in `deposit_double_payment`, per Rami bar Chama, deflected) in `mishna_bm_33b/rami_bar_chama` (the reading names no feature, so tested on the whole schema: `act`, `object`, `recipient`, `likelihood`): fits with the other rows of that reading. Sources: Bava Metzia 33b:13.
- `p_rav_field_rava` (yesh in `field_when_i_buy`, per Rava, rejected) [plain-text condition, not read: 'only an unspecified field, not 'this field''] in `rav/rava` (the reading names no feature, so tested on the whole schema: `act`, `object`, `recipient`, `likelihood`): fits with the other rows of that reading. Sources: Bava Metzia 16b:3.
- `p_shmuel_konam` (yesh in `konam_hands`, per the Gemara, hava_amina) in `shmuel/plain` (the reading names no feature, so tested on the whole schema: `act`, `object`, `recipient`, `likelihood`): fits with the other rows of that reading. Sources: Nedarim 85a:9.
- `p_shmuel_konam_yosef` (split in `konam_hands`, per Rav Yosef, rejected) [yesh where act is neder; ein where act is hekdesh] in `shmuel/rav_yosef` (tested on the features that reading names: `act`): fits with the other rows of that reading. Sources: Ketubot 59a:10; Nedarim 85b:4.
- `p_ybn_konam_yosef` (yesh in `konam_hands`, per Rav Yosef, rejected) [where act is neder] in `r_yochanan_b_nuri/rav_yosef` (tested on the features that reading names: `act`): fits with the other rows of that reading. Sources: Ketubot 59a:10; Nedarim 85b:4.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- ''when she gives birth' works; a gift to the fetus now does not': `p_nachman_fetus`.
- 'A konam (sanctity of the body) takes hold of what does not yet exist; consecration for value does not.': `p_rambam_konam_neder`, `p_sa_konam`.
- 'a stipulated lien on property bought later takes hold; a sale or gift of it does not': `p_rambam_daikni`, `p_sa_daikni`.
- 'consecration takes hold on future property for hekdesh and charity pledges (so a dying man's pledge binds heirs), unlike ordinary sales': `p_rambam_hekdesh_price_gra`.
- 'direct consecration wording ('יהיה הקדש') and a dying man's charity pledge bind on what does not yet exist in 212:7, unlike ordinary transfers': `p_sa_hekdesh_price_rema`.
- 'in a mutual partnership where both artisans work and bind themselves to share future earnings (some say even without a kinyan; some allow retraction for future earnings)': `p_rema_artisan`.
- 'only a living vower's explicit future promise ('I will give it') binds as a vow; direct consecration or a dying man's pledge of future fruit fails': `p_rema_hekdesh_price`.
- 'only an unspecified field, not 'this field'': `p_rav_field_rava`.
- 'only produce close to growing (shachat), not agam': `p_reby_terumah_rabba`.
