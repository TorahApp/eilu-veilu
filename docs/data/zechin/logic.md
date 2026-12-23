# Logic check for זכין לאדם שלא בפניו ואין חבין לו אלא בפניו (`zechin`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `question`, what is asked? (takes_effect: does the act take effect for him though he does not know?; by_torah_law: does it work by Torah law, or only by the Sages?; protest: does it stand when he later protests (יכולין למחות)?), `matter`, what is done for him (goods: goods, land or money; freedom: a slave's freedom; divorce: a get for a wife; betrothal: a betrothal (קידושין); conversion: conversion; eruv: an eruv; dues: teruma, challah or a firstborn's redemption), `recipient`, for whom (adult: an adult (גדול); minor: a minor (קטן); slave: a Canaanite slave (עבד כנעני); gentile: a gentile (נכרי); unsound: one not of sound mind (שוטה)), `source`, where the thing comes from (from_another: from someone else to him; from_his_own: from what is already his (זכין מאדם)), `benefit`, is it good for him? (blank where that is disputed) (benefit: a benefit to him (זכות); loss: a loss to him (חוב); mixed: some loss for the sake of a benefit (לחוב על מנת לזכות); in_doubt: not known to be a benefit), `others_lose`, do other people lose by it? (חב לאחרים, given only where a text raises it) (yes: yes; no: no), `own_claim`, could the man who acts have taken it for himself? (מיגו דזכי לנפשיה, given only where a text raises it) (yes: yes; no: no).
Rows the text only raises (certainty: possible), left out of every reading: `p_yochanan_officer`, `p_beit_yosef_levir`, `p_yochanan_boils`, `p_meiri_apostate`, `p_ran_apostate_taz`, `p_rava_find`, `p_rabbanan_poor_nachman`, `p_ravina_minor_french`, `p_ramban_convert`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

- **Ran (R. Nissim of Gerona), plain reading**: the conditions of `p_ran_quarrel_responsum`, `p_ran_quarrel` leave `get_quarrel` no value of benefit. Rows: `p_ran_quarrel` (safek in `get_quarrel`, per own words, maskana) [where benefit is in_doubt]; `p_ran_quarrel_responsum` (ein in `get_quarrel`, per own words, maskana) [where benefit is loss]. Sources: Ran on Gittin 28a:12; Beit Yosef, Even HaEzer 140:9:1; Teshuvot HaRan 43:17.
- **Ran (R. Nissim of Gerona), as Rema (R. Moshe Isserles) reads it**: the conditions of `p_ran_quarrel_responsum`, `p_ran_quarrel` leave `get_quarrel` no value of benefit. Rows: `p_ran_quarrel` (safek in `get_quarrel`, per own words, maskana) [where benefit is in_doubt]; `p_ran_quarrel_responsum` (ein in `get_quarrel`, per own words, maskana) [where benefit is loss]. Sources: Ran on Gittin 28a:12; Beit Yosef, Even HaEzer 140:9:1; Teshuvot HaRan 43:17.
- **Rav Nachman, plain reading**: `p_nachman_orphans` (yesh) against `p_nachman_orphans_erred` (ein). Rows: `p_nachman_orphans` (yesh in `orphans_protest`, per own words, maskana) [where question is protest]; `p_nachman_orphans_erred` (ein in `orphans_protest`, per the Gemara, maskana) [where question is protest]. Sources: Kiddushin 42a:9; Kiddushin 42a:10.
- **Rav Nachman, as Rabbeinu Tam reads it**: `p_nachman_orphans` (yesh) against `p_nachman_orphans_erred` (ein). Rows: `p_nachman_orphans` (yesh in `orphans_protest`, per own words, maskana) [where question is protest]; `p_nachman_orphans_erred` (ein in `orphans_protest`, per the Gemara, maskana) [where question is protest]. Sources: Kiddushin 42a:9; Kiddushin 42a:10.
- **Rav Nachman, as Rashbam (R. Shmuel b. Meir) reads it**: `p_nachman_orphans` (yesh) against `p_nachman_orphans_erred` (ein). Rows: `p_nachman_orphans` (yesh in `orphans_protest`, per own words, maskana) [where question is protest]; `p_nachman_orphans_erred` (ein in `orphans_protest`, per the Gemara, maskana) [where question is protest]. Sources: Kiddushin 42a:9; Kiddushin 42a:10.
- **Rav Nachman, as Rashi reads it**: `p_nachman_orphans` (yesh) against `p_nachman_orphans_erred` (ein). Rows: `p_nachman_orphans` (yesh in `orphans_protest`, per own words, maskana) [where question is protest]; `p_nachman_orphans_erred` (ein in `orphans_protest`, per the Gemara, maskana) [where question is protest]. Sources: Kiddushin 42a:9; Kiddushin 42a:10.
- **Ravina, as Raavad (R. Avraham b. David) reads it**: `p_ravina_minor_raavad` (yesh) against `p_ravina_minor_law` (ein). Rows: `p_ravina_minor_law` (ein in `minor_torah_law`, per own words, contested) [where question is by_torah_law]; `p_ravina_minor_raavad` (yesh in `minor_torah_law`, per Raavad (R. Avraham b. David), contested) [where question is by_torah_law]. Sources: Bava Metzia 71b:14; Bava Metzia 72a:1; Rashba on Bava Metzia 71b:7.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_money_writ`** (R. Meir; raised by the Gemara; outcome answered): `p_meir_money_abaye` (not_this_principle in `slave_money`, per Abaye, contested) vs `p_meir_slave` (ein in `slave_writ`, per own words, maskana) [where benefit is loss]. One end rests on something other than this principle, so there is no stance there to compare. Recorded answer: A writ of sale and a writ of freedom are two different writs. A coin is one coin, whatever it pays for. Sources: Kiddushin 23a:8; Kiddushin 23a:7; Gittin 12b:13; Gittin 11b:9; Gittin 9b:1.
- **`l_nachman_erred`** (Rav Nachman; raised by the Gemara; outcome answered): `p_nachman_orphans` (yesh in `orphans_protest`, per own words, maskana) [where question is protest] vs `p_nachman_orphans_erred` (ein in `orphans_protest`, per the Gemara, maskana) [where question is protest]. The map records an answer. Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: When the judges erred, the act falls. When they did not, it stands. Sources: Kiddushin 42a:10; Kiddushin 42a:9.
- **`l_rashi_apostate_versions`** (Rashi; raised by Maharai (R. Yisrael Isserlein); outcome answered): `p_rashi_apostate_maharam` (ein in `get_apostate`, per Maharam of Rothenburg, contested) [where benefit is in_doubt] vs `p_rashi_apostate` (yesh in `get_apostate`, per Hagahot Mordechai, contested) [where benefit is benefit]. The map records an answer. Features: the two ends' conditions leave one case no value at all, so no fill fits them. Recorded answer: A bride takes on the mere chance of a levir who left the faith, and does not mind it so much. This wife would surely have to live with such a man, and she does not want that. So the story about Rashi stands. Still, he finds it hard to be lenient against the custom. Sources: Terumat HaDeshen, Part I 237:2; Beit Yosef, Even HaEzer 140:16:1.
- **`l_seize_find`** (R. Yochanan; raised by Tosafot; outcome answered): `p_yochanan_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes] vs `p_yochanan_find_tosafot` (yesh in `find_for_another`, per Tosafot, contested) [where own_claim is yes]. The map records an answer. Features: recorded case values part the two ends on `own_claim`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_yochanan_seize`, {own_claim} fits as recorded. In the whole reading of `p_yochanan_find_tosafot`, {own_claim} fits as recorded. Recorded answer: The finder could have acquired the find for himself, and so he can acquire it for his friend. Sources: Tosafot on Gittin 11b:12:1; Tosafot on Ketubot 84b:12:2; Gittin 11b:12; Ketubot 84b:12; Ketubot 85a:1; Bava Metzia 10a:12.
- **`l_water_find`** (Rav Nachman; raised by Rashi; outcome answered): `p_nachman_water` (yesh in `water_for_friend`, per the Gemara, contested) vs `p_nachman_find` (ein in `find_for_another`, per the Gemara, maskana) [where others_lose is yes]. A reader's own row replaces one end (`p_nachman_water_rashi`). Features: the recorded values do not part the ends. The smallest fill found that would: `water_for_friend.others_lose` = no (not recorded; other unrecorded values may also part them). Recorded answer: The Rashbam: a find makes others lose, and here there is plenty of water. Others answer in other ways. Rashi changes the text. Rabbeinu Tam turns the two views round. Rabbeinu Chananel, as the Ramban reports, says that Rav Nachman retracted, and the Ramban wonders why the Gemara would not say so (Bava Metzia 10a:1). Sources: Rashi on Beitzah 39b:10:1; Beitzah 39a:14; Beitzah 39b:10; Bava Metzia 10a:5; Bava Metzia 10a:6.

## 3. Readings with clashing rows

55 readings with rows whose stances clash; 49 hold one stance throughout (or have one row).

### Ketzot HaChoshen (R. Aryeh Leib Heller), plain reading

Frame `ketzot_hachoshen/plain`. 6 rows count, 9 clashing pairs. Features named in its rows' conditions: `source`, `others_lose`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {matter, recipient, benefit}: fits if filled (1 value): `seize_harms_others.benefit` = in_doubt
- {recipient, source, benefit}: fits if filled (1 value): `seize_harms_others.benefit` = in_doubt
- {recipient, others_lose}: fits if filled (3 values): `challah_maid.others_lose` = yes, `gift_conferred.others_lose` = no, `teruma_owners_grain.others_lose` = yes
- {recipient, own_claim}: fits if filled (3 values): `challah_maid.own_claim` = no, `gift_conferred.own_claim` = yes, `teruma_owners_grain.own_claim` = no
- {matter, benefit, others_lose}: fits if filled (3 values): `gift_conferred.others_lose` = no, `seize_harms_others.benefit` = in_doubt, `unsound_mind.others_lose` = yes
- {matter, benefit, own_claim}: fits if filled (3 values): `gift_conferred.own_claim` = no, `seize_harms_others.benefit` = in_doubt, `unsound_mind.own_claim` = yes
- {source, benefit, others_lose}: fits if filled (3 values): `gift_conferred.others_lose` = no, `seize_harms_others.benefit` = in_doubt, `unsound_mind.others_lose` = yes
- {source, benefit, own_claim}: fits if filled (3 values): `gift_conferred.own_claim` = no, `seize_harms_others.benefit` = in_doubt, `unsound_mind.own_claim` = yes
- {others_lose, own_claim}: fits if filled (7 values): `challah_maid.others_lose` = yes, `firstborn_no_father.others_lose` = yes, `gift_conferred.others_lose` = no, `gift_conferred.own_claim` = no, `teruma_owners_grain.others_lose` = yes, `unsound_mind.others_lose` = no, `unsound_mind.own_claim` = yes

Rows: `p_ketzot_challah` (ein in `challah_maid`, per own words, maskana) [where source is from_his_own]; `p_ketzot_firstborn` (ein in `firstborn_no_father`, per own words, maskana) [plain-text condition, not read: 'from the child's own money he acquires nothing; from the court's it would be only rabbinic, which does not help a Torah duty']; `p_ketzot_gift` (yesh in `gift_conferred`, per own words, maskana) [plain-text condition, not read: 'by a decree of the verse, not because we know that he would want it']; `p_ketzot_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes]; `p_ketzot_teruma_his` (ein in `teruma_owners_grain`, per own words, maskana) [where source is from_his_own]; `p_ketzot_unsound` (safek in `unsound_mind`, per own words, maskana).

Sources: Ketzot HaChoshen on Shulchan Arukh, Choshen Mishpat 243:8:1; Ketzot HaChoshen on Shulchan Arukh, Choshen Mishpat 243:7:1; Ketzot HaChoshen on Shulchan Arukh, Choshen Mishpat 105:1:1; Ketzot HaChoshen on Shulchan Arukh, Choshen Mishpat 243:6:1.

### Meiri (R. Menachem HaMeiri), plain reading

Frame `meiri/plain`. 8 rows count, 19 clashing pairs. Features named in its rows' conditions: `matter`, `source`, `benefit`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {benefit}: fits if filled (2 values): `teruma_own_for_other.benefit` = benefit, `teruma_owners_grain.benefit` = loss
- {matter, others_lose}: fits if filled (6 values): `eruv_courtyards.others_lose` = no, `eruv_two_alleys.others_lose` = yes, `get_levir.others_lose` = no, `get_quarrel.others_lose` = yes, `teruma_own_for_other.others_lose` = no, `teruma_owners_grain.others_lose` = yes
- {matter, own_claim}: fits if filled (6 values): `eruv_courtyards.own_claim` = no, `eruv_two_alleys.own_claim` = yes, `get_levir.own_claim` = no, `get_quarrel.own_claim` = yes, `teruma_own_for_other.own_claim` = no, `teruma_owners_grain.own_claim` = yes
- {others_lose, own_claim}: fits if filled (12 values): `eruv_courtyards.own_claim` = yes, `eruv_two_alleys.others_lose` = yes, `eruv_two_alleys.own_claim` = no, `get_levir.others_lose` = no, `get_levir.own_claim` = no, `get_quarrel.others_lose` = yes, `get_quarrel.own_claim` = no, `minor_convert.own_claim` = yes, `orphans_division.own_claim` = yes, `teruma_own_for_other.own_claim` = yes, `teruma_owners_grain.others_lose` = yes, `teruma_owners_grain.own_claim` = no

Rows: `p_meiri_alleys` (ein in `eruv_two_alleys`, per own words, maskana) [where benefit is loss]; `p_meiri_convert` (yesh in `minor_convert`, per own words, maskana) [where benefit is benefit]; `p_meiri_eruv` (yesh in `eruv_courtyards`, per own words, maskana) [where benefit is benefit/mixed]; `p_meiri_levir` (safek in `get_levir`, per own words, maskana) [where benefit is in_doubt]; `p_meiri_orphans` (yesh in `orphans_division`, per own words, maskana) [where benefit is mixed]; `p_meiri_quarrel` (ein in `get_quarrel`, per own words, maskana) [where benefit is loss]; `p_meiri_teruma_his` (ein in `teruma_owners_grain`, per own words, maskana) [where source is from_his_own, matter is dues]; `p_meiri_teruma_own` (yesh in `teruma_own_for_other`, per own words, maskana).

Sources: Meiri on Eruvin 81b:2; Meiri on Ketubot 11a:1; Meiri on Yevamot 118b:12; Meiri on Kiddushin 42a:2; Meiri on Nedarim 36b:1.

### Anonymous Mishna, Chullin 83a (four seasons), as R. Shmuel b. Rav Yitzchak reads it

Frame `mishna_chullin_83a/r_shmuel_b_rav_yitzchak`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `benefit`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {benefit}: fits as recorded
- {others_lose}: fits if filled (2 values): `butcher_rest_of_year.others_lose` = yes, `butcher_season.others_lose` = no
- {own_claim}: fits if filled (2 values): `butcher_rest_of_year.own_claim` = yes, `butcher_season.own_claim` = no

Rows: `p_mishna_butcher_shmuel` (yesh in `butcher_season`, per R. Shmuel b. Rav Yitzchak, contested) [where benefit is benefit]; `p_mishna_ordinary_shmuel` (ein in `butcher_rest_of_year`, per R. Shmuel b. Rav Yitzchak, contested) [where benefit is loss].

Sources: Chullin 83a:12; Eruvin 81b:8.

### R. Eliezer (b. Hyrcanus), plain reading, taking the alternative `p_eliezer_adult`, taking the alternative `p_eliezer_minor`

Frame `r_eliezer/plain #p_eliezer_adult #p_eliezer_minor`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `recipient`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {recipient}: fits as recorded
- {others_lose}: fits if filled (2 values): `gift_conferred.others_lose` = no, `minor_gift.others_lose` = yes
- {own_claim}: fits if filled (2 values): `gift_conferred.own_claim` = no, `minor_gift.own_claim` = yes

Rows: `p_eliezer_adult` (ein in `gift_conferred`, per own words, contested) [where recipient is adult]; `p_eliezer_minor` (yesh in `minor_gift`, per own words, contested).

Sources: Bava Batra 156b:8; Rashbam on Bava Batra 156b:8:2; Bava Batra 157a:2.

### R. Eliezer (b. Hyrcanus), plain reading, taking the alternative `p_eliezer_adult_meir`, taking the alternative `p_eliezer_minor_meir`

Frame `r_eliezer/plain #p_eliezer_adult_meir #p_eliezer_minor_meir`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `recipient`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {recipient}: fits as recorded
- {others_lose}: fits if filled (2 values): `gift_conferred.others_lose` = no, `minor_gift.others_lose` = yes
- {own_claim}: fits if filled (2 values): `gift_conferred.own_claim` = no, `minor_gift.own_claim` = yes

Rows: `p_eliezer_adult_meir` (yesh in `gift_conferred`, per own words, contested); `p_eliezer_minor_meir` (ein in `minor_gift`, per own words, contested) [where recipient is minor].

Sources: Bava Batra 157a:1.

### R. Eliezer (b. Hyrcanus), as R. Yehoshua b. Levi reads it, taking the alternative `p_eliezer_adult`, taking the alternative `p_eliezer_minor`

Frame `r_eliezer/r_yehoshua_b_levi #p_eliezer_adult #p_eliezer_minor`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `recipient`, `own_claim`.
Under those features: fits if filled: `gift_conferred.own_claim` = no.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {own_claim}: fits if filled (2 values): `gift_conferred.own_claim` = no, `minor_gift.own_claim` = yes
- {recipient, benefit}: fits if filled (1 value): `peah_for_poor.benefit` = in_doubt *(degenerate)*
- {others_lose}: fits if filled (2 values): `gift_conferred.others_lose` = no, `minor_gift.others_lose` = yes

Rows: `p_eliezer_adult` (ein in `gift_conferred`, per own words, contested) [where recipient is adult]; `p_eliezer_minor` (yesh in `minor_gift`, per own words, contested); `p_eliezer_peah` (yesh in `peah_for_poor`, per R. Yehoshua b. Levi, maskana) [where own_claim is yes].

Sources: Bava Batra 156b:8; Rashbam on Bava Batra 156b:8:2; Bava Batra 157a:2; Bava Metzia 9b:10; Bava Metzia 9b:11; Bava Metzia 9b:12.

### R. Eliezer (b. Hyrcanus), as R. Yehoshua b. Levi reads it, taking the alternative `p_eliezer_adult`, taking the alternative `p_eliezer_minor_meir`

Frame `r_eliezer/r_yehoshua_b_levi #p_eliezer_adult #p_eliezer_minor_meir`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `recipient`, `own_claim`.
Under those features: fits if filled: `gift_conferred.own_claim` = no.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {own_claim}: fits if filled (2 values): `gift_conferred.own_claim` = no, `minor_gift.own_claim` = no
- {benefit}: fits if filled (1 value): `peah_for_poor.benefit` = in_doubt
- {others_lose}: fits if filled (2 values): `gift_conferred.others_lose` = no, `minor_gift.others_lose` = no

Rows: `p_eliezer_adult` (ein in `gift_conferred`, per own words, contested) [where recipient is adult]; `p_eliezer_minor_meir` (ein in `minor_gift`, per own words, contested) [where recipient is minor]; `p_eliezer_peah` (yesh in `peah_for_poor`, per R. Yehoshua b. Levi, maskana) [where own_claim is yes].

Sources: Bava Batra 156b:8; Rashbam on Bava Batra 156b:8:2; Bava Batra 157a:1; Bava Metzia 9b:10; Bava Metzia 9b:11; Bava Metzia 9b:12.

### R. Eliezer (b. Hyrcanus), as R. Yehoshua b. Levi reads it, taking the alternative `p_eliezer_adult_meir`, taking the alternative `p_eliezer_minor_meir`

Frame `r_eliezer/r_yehoshua_b_levi #p_eliezer_adult_meir #p_eliezer_minor_meir`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `recipient`, `own_claim`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {recipient}: fits as recorded
- {own_claim}: fits if filled (2 values): `gift_conferred.own_claim` = yes, `minor_gift.own_claim` = no
- {others_lose}: fits if filled (2 values): `gift_conferred.others_lose` = yes, `minor_gift.others_lose` = no

Rows: `p_eliezer_adult_meir` (yesh in `gift_conferred`, per own words, contested); `p_eliezer_minor_meir` (ein in `minor_gift`, per own words, contested) [where recipient is minor]; `p_eliezer_peah` (yesh in `peah_for_poor`, per R. Yehoshua b. Levi, maskana) [where own_claim is yes].

Sources: Bava Batra 157a:1; Bava Metzia 9b:10; Bava Metzia 9b:11; Bava Metzia 9b:12.

### R. Eliezer (b. Hyrcanus), as Rav Nachman reads it, taking the alternative `p_eliezer_adult`, taking the alternative `p_eliezer_minor`

Frame `r_eliezer/rav_nachman #p_eliezer_adult #p_eliezer_minor`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `recipient`, `own_claim`.
Under those features: fits if filled: `gift_conferred.own_claim` = no.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {own_claim}: fits if filled (2 values): `gift_conferred.own_claim` = no, `minor_gift.own_claim` = yes
- {recipient, benefit}: fits if filled (1 value): `poor_for_poor.benefit` = in_doubt *(degenerate)*
- {others_lose}: fits if filled (3 values): `gift_conferred.others_lose` = yes, `minor_gift.others_lose` = no, `poor_for_poor.others_lose` = no

Rows: `p_eliezer_adult` (ein in `gift_conferred`, per own words, contested) [where recipient is adult]; `p_eliezer_minor` (yesh in `minor_gift`, per own words, contested); `p_eliezer_poor_nachman` (yesh in `poor_for_poor`, per Rav Nachman, maskana) [where own_claim is yes].

Sources: Bava Batra 156b:8; Rashbam on Bava Batra 156b:8:2; Bava Batra 157a:2; Bava Metzia 9b:14; Bava Metzia 10a:1.

### R. Eliezer (b. Hyrcanus), as Rav Nachman reads it, taking the alternative `p_eliezer_adult`, taking the alternative `p_eliezer_minor_meir`

Frame `r_eliezer/rav_nachman #p_eliezer_adult #p_eliezer_minor_meir`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `recipient`, `own_claim`.
Under those features: fits if filled: `gift_conferred.own_claim` = no.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {own_claim}: fits if filled (2 values): `gift_conferred.own_claim` = no, `minor_gift.own_claim` = no
- {benefit}: fits if filled (1 value): `poor_for_poor.benefit` = in_doubt
- {others_lose}: fits if filled (3 values): `gift_conferred.others_lose` = yes, `minor_gift.others_lose` = yes, `poor_for_poor.others_lose` = no

Rows: `p_eliezer_adult` (ein in `gift_conferred`, per own words, contested) [where recipient is adult]; `p_eliezer_minor_meir` (ein in `minor_gift`, per own words, contested) [where recipient is minor]; `p_eliezer_poor_nachman` (yesh in `poor_for_poor`, per Rav Nachman, maskana) [where own_claim is yes].

Sources: Bava Batra 156b:8; Rashbam on Bava Batra 156b:8:2; Bava Batra 157a:1; Bava Metzia 9b:14; Bava Metzia 10a:1.

### R. Eliezer (b. Hyrcanus), as Rav Nachman reads it, taking the alternative `p_eliezer_adult_meir`, taking the alternative `p_eliezer_minor_meir`

Frame `r_eliezer/rav_nachman #p_eliezer_adult_meir #p_eliezer_minor_meir`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `recipient`, `own_claim`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {recipient}: fits as recorded
- {own_claim}: fits if filled (2 values): `gift_conferred.own_claim` = yes, `minor_gift.own_claim` = no
- {others_lose}: fits if filled (3 values): `gift_conferred.others_lose` = no, `minor_gift.others_lose` = yes, `poor_for_poor.others_lose` = no

Rows: `p_eliezer_adult_meir` (yesh in `gift_conferred`, per own words, contested); `p_eliezer_minor_meir` (ein in `minor_gift`, per own words, contested) [where recipient is minor]; `p_eliezer_poor_nachman` (yesh in `poor_for_poor`, per Rav Nachman, maskana) [where own_claim is yes].

Sources: Bava Batra 157a:1; Bava Metzia 9b:14; Bava Metzia 10a:1.

### R. Yehuda (bar Ilai), plain reading

Frame `r_yehuda/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `benefit`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {benefit}: fits as recorded
- {others_lose}: fits if filled (2 values): `eruv_courtyards.others_lose` = no, `eruv_techumin.others_lose` = yes
- {own_claim}: fits if filled (2 values): `eruv_courtyards.own_claim` = no, `eruv_techumin.own_claim` = yes

Rows: `p_yehuda_eruv` (yesh in `eruv_courtyards`, per own words, maskana) [where benefit is benefit]; `p_yehuda_techumin` (ein in `eruv_techumin`, per own words, maskana) [where benefit is loss].

Sources: Eruvin 81b:2; Eruvin 46b:2; Eruvin 81b:1.

### R. Yochanan, as Kesef Mishneh (R. Yosef Karo) reads it

Frame `r_yochanan/kesef_mishneh`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `others_lose`.
Under those features: fits if filled: `teruma_own_for_other.others_lose` = no.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {others_lose}: fits if filled (1 value): `teruma_own_for_other.others_lose` = no
- {matter}: fits as recorded
- {own_claim}: fits if filled (1 value): `teruma_own_for_other.own_claim` = yes
- {benefit}: fits if filled (2 values): `seize_harms_others.benefit` = in_doubt, `teruma_own_for_other.benefit` = benefit

Rows: `p_yochanan_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes]; `p_yochanan_teruma_own` (yesh in `teruma_own_for_other`, per Kesef Mishneh (R. Yosef Karo), maskana).

Sources: Gittin 11b:12; Ketubot 84b:12; Ketubot 85a:1; Nedarim 36b:8; Kessef Mishneh on Mishneh Torah, Heave Offerings 4:2:2.

### R. Yochanan, as Rabbeinu Tam reads it

Frame `r_yochanan/rabbeinu_tam`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `others_lose`, `own_claim`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {own_claim}: fits as recorded
- {benefit}: fits if filled (2 values): `seize_harms_others.benefit` = in_doubt, `seize_owed_too.benefit` = benefit

Rows: `p_yochanan_owed_too` (yesh in `seize_owed_too`, per Rabbeinu Tam, maskana) [where own_claim is yes]; `p_yochanan_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes].

Sources: Rosh on Bava Metzia 1:27:1; Gittin 11b:12; Ketubot 84b:12; Ketubot 85a:1.

### R. Yochanan, as Ramban (R. Moshe b. Nachman) reads it

Frame `r_yochanan/ramban`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `others_lose`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {others_lose}: fits as recorded
- {own_claim}: fits as recorded
- {benefit}: fits if filled (2 values): `find_for_another.benefit` = benefit, `seize_harms_others.benefit` = in_doubt

Rows: `p_yochanan_find_ramban` (yesh in `find_for_another`, per Ramban (R. Moshe b. Nachman), contested) [where others_lose is no]; `p_yochanan_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes].

Sources: Chiddushei Ramban on Bava Metzia 10a:2; Bava Metzia 10a:12; Rashba on Bava Metzia 10a:4; Gittin 11b:12; Ketubot 84b:12; Ketubot 85a:1.

### R. Yochanan, as Rosh (R. Asher b. Yechiel) reads it

Frame `r_yochanan/rosh`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `others_lose`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {others_lose}: fits as recorded
- {own_claim}: fits if filled (1 value): `seize_no_others.own_claim` = yes
- {benefit}: fits if filled (2 values): `seize_harms_others.benefit` = in_doubt, `seize_no_others.benefit` = benefit

Rows: `p_yochanan_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes]; `p_yochanan_seize_free` (yesh in `seize_no_others`, per Rosh (R. Asher b. Yechiel), maskana) [where others_lose is no].

Sources: Gittin 11b:12; Ketubot 84b:12; Ketubot 85a:1; Rosh on Bava Metzia 1:27:1.

### R. Yochanan, as Tosafot reads it

Frame `r_yochanan/tosafot`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `others_lose`, `own_claim`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {own_claim}: fits as recorded
- {others_lose}: fits if filled (1 value): `find_for_another.others_lose` = no
- {benefit}: fits if filled (2 values): `find_for_another.benefit` = benefit, `seize_harms_others.benefit` = in_doubt

Rows: `p_yochanan_find_tosafot` (yesh in `find_for_another`, per Tosafot, contested) [where own_claim is yes]; `p_yochanan_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes].

Sources: Bava Metzia 10a:12; Tosafot on Gittin 11b:12:1; Gittin 11b:12; Ketubot 84b:12; Ketubot 85a:1.

### Sages against R. Eliezer (gathering peah, Gittin 11b), as R. Yehoshua b. Levi reads it

Frame `rabbanan_peah/r_yehoshua_b_levi`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `own_claim`.
Under those features: fits if filled: `peah_for_poor.own_claim` = no.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {own_claim}: fits if filled (1 value): `peah_for_poor.own_claim` = no
- {others_lose}: fits if filled (1 value): `poor_for_poor.others_lose` = no
- {benefit}: fits if filled (2 values): `peah_for_poor.benefit` = benefit, `poor_for_poor.benefit` = in_doubt

Rows: `p_rabbanan_peah` (ein in `peah_for_poor`, per R. Yehoshua b. Levi, contested) [plain-text condition, not read: 'a rich man could acquire it for himself only by a second step']; `p_rabbanan_poor_rybl` (yesh in `poor_for_poor`, per R. Yehoshua b. Levi, contested) [where own_claim is yes].

Sources: Bava Metzia 9b:10; Bava Metzia 9b:11; Bava Metzia 9b:12; Bava Metzia 9b:13.

### Rabbanan (against R. Meir), plain reading

Frame `rabbanan_r_meir/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `benefit`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {benefit}: fits as recorded
- {matter}: fits as recorded
- {recipient}: fits as recorded
- {others_lose}: fits if filled (3 values): `slave_money.others_lose` = no, `slave_writ.others_lose` = no, `wife_get.others_lose` = yes
- {own_claim}: fits if filled (3 values): `slave_money.own_claim` = no, `slave_writ.own_claim` = no, `wife_get.own_claim` = yes

Rows: `p_rabbanan_money` (yesh in `slave_money`, per the Gemara, maskana) [where benefit is benefit]; `p_rabbanan_slave` (yesh in `slave_writ`, per own words, maskana) [where benefit is benefit]; `p_rabbanan_wife` (ein in `wife_get`, per own words, maskana) [where benefit is loss].

Sources: Kiddushin 23a:11; Kiddushin 23a:14; Gittin 11b:7; Gittin 11b:8; Gittin 12b:13; Gittin 9b:1; Gittin 12b:14; Rashi on Gittin 12b:14:1.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 20 rows count, 122 clashing pairs. Features named in its rows' conditions: `question`, `recipient`, `benefit`, `others_lose`, `own_claim`.
Under those features: fits if filled: `eruv_two_alleys.others_lose` = yes, `find_for_another.benefit` = benefit, `get_levir.others_lose` = no, `peah_for_poor.benefit` = mixed, `seize_harms_others.benefit` = in_doubt, `seize_no_others.benefit` = benefit.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, benefit, own_claim}: fits if filled (10 values): `convert_protests.own_claim` = yes, `eruv_two_alleys.own_claim` = yes, `find_for_another.benefit` = benefit, `gentile_acquire.benefit` = loss, `get_levir.own_claim` = no, `gift_silent_protest.own_claim` = no, `peah_for_poor.benefit` = mixed, `seize_harms_others.benefit` = loss, `seize_no_others.benefit` = benefit, `slave_writ.benefit` = benefit
- {recipient, benefit, own_claim}: fits if filled (13 values): `convert_protests.own_claim` = yes, `eruv_courtyards.own_claim` = no, `eruv_two_alleys.own_claim` = yes, `find_for_another.benefit` = mixed, `get_levir.own_claim` = no, `gift_conferred.own_claim` = no, `gift_silent_protest.own_claim` = yes, `minor_convert.own_claim` = no, `minor_gift.own_claim` = no, `peah_for_poor.benefit` = mixed, `seize_harms_others.benefit` = loss, `seize_no_others.benefit` = benefit, `seize_no_others.own_claim` = no
- {others_lose, own_claim}: fits if filled (23 values): `convert_protests.others_lose` = yes, `convert_protests.own_claim` = no, `eruv_courtyards.own_claim` = yes, `eruv_techumin.others_lose` = yes, `eruv_techumin.own_claim` = no, `eruv_two_alleys.others_lose` = yes, `eruv_two_alleys.own_claim` = no, `gentile_acquire.others_lose` = yes, `gentile_acquire.own_claim` = no, `get_levir.others_lose` = no, `get_levir.own_claim` = no, `gift_conferred.own_claim` = yes, `gift_silent_protest.others_lose` = no, `gift_silent_protest.own_claim` = no, `minor_convert.own_claim` = yes, `minor_gift.own_claim` = yes, `orphans_protest.own_claim` = yes, `seize_no_others.own_claim` = yes, `slave_money.own_claim` = yes, `slave_writ.own_claim` = yes, `unsound_mind.own_claim` = yes, `wife_get.others_lose` = yes, `wife_get.own_claim` = no
- {matter, benefit, own_claim}: fits if filled (11 values): `convert_protests.own_claim` = yes, `find_for_another.benefit` = in_doubt, `gentile_acquire.benefit` = loss, `gift_conferred.own_claim` = no, `gift_silent_protest.own_claim` = yes, `minor_convert.own_claim` = no, `minor_gift.own_claim` = no, `peah_for_poor.benefit` = in_doubt, `seize_harms_others.benefit` = in_doubt, `seize_no_others.benefit` = mixed, `unsound_mind.own_claim` = no
- {question, matter, own_claim}: fits if filled (12 values): `eruv_courtyards.own_claim` = no, `eruv_techumin.own_claim` = yes, `eruv_two_alleys.own_claim` = yes, `gentile_acquire.own_claim` = no, `get_levir.own_claim` = yes, `gift_conferred.own_claim` = yes, `gift_silent_protest.own_claim` = no, `minor_gift.own_claim` = yes, `orphans_protest.own_claim` = yes, `seize_no_others.own_claim` = yes, `unsound_mind.own_claim` = yes, `wife_get.own_claim` = no
- {source, benefit, own_claim}: fits if filled (19 values): `convert_protests.source` = from_his_own, `eruv_courtyards.own_claim` = no, `eruv_two_alleys.own_claim` = yes, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `get_levir.own_claim` = no, `gift_conferred.own_claim` = no, `gift_silent_protest.own_claim` = yes, `minor_convert.own_claim` = no, `minor_convert.source` = from_another, `minor_gift.own_claim` = no, `peah_for_poor.benefit` = mixed, `seize_harms_others.benefit` = loss, `seize_no_others.benefit` = benefit, `seize_no_others.own_claim` = no, `slave_money.own_claim` = no, `slave_writ.benefit` = benefit, `slave_writ.own_claim` = no, `unsound_mind.own_claim` = no

Rows: `p_rambam_alleys` (ein in `eruv_two_alleys`, per own words, maskana) [where benefit is in_doubt]; `p_rambam_convert` (yesh in `minor_convert`, per own words, maskana) [where benefit is benefit]; `p_rambam_eruv` (yesh in `eruv_courtyards`, per own words, maskana) [where benefit is benefit]; `p_rambam_find` (yesh in `find_for_another`, per own words, maskana) *(model-inferred)*; `p_rambam_gentile_acquire` (ein in `gentile_acquire`, per own words, maskana) [where recipient is gentile]; `p_rambam_gift` (yesh in `gift_conferred`, per own words, maskana) [where benefit is benefit]; `p_rambam_levir` (safek in `get_levir`, per own words, maskana) [where benefit is in_doubt]; `p_rambam_minor` (yesh in `minor_gift`, per own words, maskana); `p_rambam_minor_land` (yesh in `minor_gift`, per own words, maskana) [plain-text condition, not read: 'also when he pays for what he gets']; `p_rambam_money` (yesh in `slave_money`, per own words, maskana) [where benefit is benefit]; `p_rambam_orphans` (yesh in `orphans_protest`, per own words, maskana) *(model-inferred)* [where question is protest]; `p_rambam_peah` (split in `peah_for_poor`, per own words, maskana) [yesh where own_claim is yes; ein where own_claim is no]; `p_rambam_protest` (safek in `gift_silent_protest`, per own words, maskana) [where question is protest]; `p_rambam_protest_convert` (ein in `convert_protests`, per own words, maskana) [where question is protest]; `p_rambam_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes]; `p_rambam_seize_free` (yesh in `seize_no_others`, per own words, maskana) *(model-inferred)* [where others_lose is no]; `p_rambam_slave_writ` (yesh in `slave_writ`, per own words, maskana) [plain-text condition, not read: 'where the master said 'acquire this writ for my slave'']; `p_rambam_techumin` (ein in `eruv_techumin`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'unless they hear of it and are silent']; `p_rambam_unsound` (yesh in `unsound_mind`, per own words, maskana) *(model-inferred)*; `p_rambam_wife` (ein in `wife_get`, per own words, maskana) [where benefit is loss].

Sources: Mishneh Torah, Eruvin 5:4; Mishneh Torah, Forbidden Intercourse 13:7; Mishneh Torah, Eruvin 1:20; Mishneh Torah, Eruvin 5:23; Mishneh Torah, Robbery and Lost Property 17:3; Mishneh Torah, Ownerless Property and Gifts 4:6; Mishneh Torah, Ownerless Property and Gifts 4:2; Mishneh Torah, Divorce 9:21; Mishneh Torah, Ownerless Property and Gifts 4:8; Mishneh Torah, Sales 29:11; Mishneh Torah, Slaves 5:2; Mishneh Torah, Inheritances 10:4; Mishneh Torah, Gifts to the Poor 2:19; Mishneh Torah, Ownerless Property and Gifts 4:3; Maggid Mishneh on Mishneh Torah, Ownerless Property and Gifts 4:3:1; Chullin 39b:2; Chullin 39b:12; Mishneh Torah, Kings and Wars 10:3; Mishneh Torah, Creditor and Debtor 20:2; Mishneh Torah, Slaves 6:1; Kessef Mishneh on Mishneh Torah, Slaves 6:1:2; Mishneh Torah, Eruvin 6:21; Mishneh Torah, Ownerless Property and Gifts 4:7; Mishneh Torah, Divorce 5:2.

### Rambam (Mishneh Torah), as Kesef Mishneh (R. Yosef Karo) reads it

Frame `rambam/kesef_mishneh`. 21 rows count, 131 clashing pairs. Features named in its rows' conditions: `question`, `recipient`, `benefit`, `others_lose`, `own_claim`.
Under those features: fits if filled: `eruv_two_alleys.others_lose` = yes, `find_for_another.benefit` = benefit, `get_levir.others_lose` = no, `peah_for_poor.benefit` = mixed, `seize_harms_others.benefit` = in_doubt, `seize_no_others.benefit` = benefit, `teruma_own_for_other.benefit` = benefit.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, benefit, own_claim}: fits if filled (11 values): `convert_protests.own_claim` = yes, `eruv_two_alleys.own_claim` = yes, `find_for_another.benefit` = benefit, `gentile_acquire.benefit` = loss, `get_levir.own_claim` = no, `gift_silent_protest.own_claim` = no, `peah_for_poor.benefit` = mixed, `seize_harms_others.benefit` = loss, `seize_no_others.benefit` = benefit, `slave_writ.benefit` = benefit, `teruma_own_for_other.benefit` = benefit
- {recipient, benefit, own_claim}: fits if filled (15 values): `convert_protests.own_claim` = yes, `eruv_courtyards.own_claim` = no, `eruv_techumin.own_claim` = no, `eruv_two_alleys.own_claim` = yes, `find_for_another.benefit` = loss, `get_levir.own_claim` = no, `gift_conferred.own_claim` = no, `gift_silent_protest.own_claim` = yes, `minor_convert.own_claim` = no, `minor_gift.own_claim` = no, `peah_for_poor.benefit` = loss, `seize_harms_others.benefit` = loss, `seize_no_others.benefit` = mixed, `teruma_own_for_other.benefit` = mixed, `wife_get.own_claim` = no
- {others_lose, own_claim}: fits if filled (24 values): `convert_protests.others_lose` = yes, `convert_protests.own_claim` = no, `eruv_courtyards.own_claim` = yes, `eruv_techumin.others_lose` = yes, `eruv_techumin.own_claim` = no, `eruv_two_alleys.others_lose` = yes, `eruv_two_alleys.own_claim` = no, `gentile_acquire.others_lose` = yes, `gentile_acquire.own_claim` = no, `get_levir.others_lose` = no, `get_levir.own_claim` = no, `gift_conferred.own_claim` = yes, `gift_silent_protest.others_lose` = no, `gift_silent_protest.own_claim` = no, `minor_convert.own_claim` = yes, `minor_gift.own_claim` = yes, `orphans_protest.own_claim` = yes, `seize_no_others.own_claim` = yes, `slave_money.own_claim` = yes, `slave_writ.own_claim` = yes, `teruma_own_for_other.own_claim` = yes, `unsound_mind.own_claim` = yes, `wife_get.others_lose` = yes, `wife_get.own_claim` = no
- {matter, benefit, own_claim}: fits if filled (11 values): `convert_protests.own_claim` = yes, `find_for_another.benefit` = in_doubt, `gentile_acquire.benefit` = loss, `gift_conferred.own_claim` = no, `gift_silent_protest.own_claim` = yes, `minor_convert.own_claim` = no, `minor_gift.own_claim` = no, `peah_for_poor.benefit` = in_doubt, `seize_harms_others.benefit` = in_doubt, `seize_no_others.benefit` = mixed, `unsound_mind.own_claim` = no
- {question, matter, own_claim}: fits if filled (12 values): `eruv_courtyards.own_claim` = no, `eruv_techumin.own_claim` = yes, `eruv_two_alleys.own_claim` = yes, `gentile_acquire.own_claim` = no, `get_levir.own_claim` = yes, `gift_conferred.own_claim` = yes, `gift_silent_protest.own_claim` = no, `minor_gift.own_claim` = yes, `orphans_protest.own_claim` = yes, `seize_no_others.own_claim` = yes, `unsound_mind.own_claim` = yes, `wife_get.own_claim` = no
- {source, benefit, own_claim}: fits if filled (21 values): `convert_protests.source` = from_his_own, `eruv_courtyards.own_claim` = no, `eruv_techumin.own_claim` = no, `eruv_two_alleys.own_claim` = yes, `find_for_another.benefit` = loss, `gentile_acquire.benefit` = in_doubt, `gentile_acquire.own_claim` = yes, `get_levir.own_claim` = no, `gift_conferred.own_claim` = no, `gift_silent_protest.own_claim` = yes, `minor_convert.own_claim` = no, `minor_convert.source` = from_another, `minor_gift.own_claim` = no, `peah_for_poor.benefit` = loss, `seize_harms_others.benefit` = loss, `seize_no_others.benefit` = mixed, `slave_money.own_claim` = no, `slave_writ.benefit` = mixed, `teruma_own_for_other.benefit` = mixed, `unsound_mind.own_claim` = no, `wife_get.own_claim` = no

Rows: `p_rambam_alleys` (ein in `eruv_two_alleys`, per own words, maskana) [where benefit is in_doubt]; `p_rambam_convert` (yesh in `minor_convert`, per own words, maskana) [where benefit is benefit]; `p_rambam_eruv` (yesh in `eruv_courtyards`, per own words, maskana) [where benefit is benefit]; `p_rambam_find` (yesh in `find_for_another`, per own words, maskana) *(model-inferred)*; `p_rambam_gentile_acquire` (ein in `gentile_acquire`, per own words, maskana) [where recipient is gentile]; `p_rambam_gift` (yesh in `gift_conferred`, per own words, maskana) [where benefit is benefit]; `p_rambam_levir` (safek in `get_levir`, per own words, maskana) [where benefit is in_doubt]; `p_rambam_minor` (yesh in `minor_gift`, per own words, maskana); `p_rambam_minor_land` (yesh in `minor_gift`, per own words, maskana) [plain-text condition, not read: 'also when he pays for what he gets']; `p_rambam_money` (yesh in `slave_money`, per own words, maskana) [where benefit is benefit]; `p_rambam_orphans` (yesh in `orphans_protest`, per own words, maskana) *(model-inferred)* [where question is protest]; `p_rambam_peah` (split in `peah_for_poor`, per own words, maskana) [yesh where own_claim is yes; ein where own_claim is no]; `p_rambam_protest` (safek in `gift_silent_protest`, per own words, maskana) [where question is protest]; `p_rambam_protest_convert` (ein in `convert_protests`, per own words, maskana) [where question is protest]; `p_rambam_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes]; `p_rambam_seize_free` (yesh in `seize_no_others`, per own words, maskana) *(model-inferred)* [where others_lose is no]; `p_rambam_slave_writ` (yesh in `slave_writ`, per own words, maskana) [plain-text condition, not read: 'where the master said 'acquire this writ for my slave'']; `p_rambam_techumin` (ein in `eruv_techumin`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'unless they hear of it and are silent']; `p_rambam_teruma_own` (yesh in `teruma_own_for_other`, per Kesef Mishneh (R. Yosef Karo), maskana); `p_rambam_unsound` (yesh in `unsound_mind`, per own words, maskana) *(model-inferred)*; `p_rambam_wife` (ein in `wife_get`, per own words, maskana) [where benefit is loss].

Sources: Mishneh Torah, Eruvin 5:4; Mishneh Torah, Forbidden Intercourse 13:7; Mishneh Torah, Eruvin 1:20; Mishneh Torah, Eruvin 5:23; Mishneh Torah, Robbery and Lost Property 17:3; Mishneh Torah, Ownerless Property and Gifts 4:6; Mishneh Torah, Ownerless Property and Gifts 4:2; Mishneh Torah, Divorce 9:21; Mishneh Torah, Ownerless Property and Gifts 4:8; Mishneh Torah, Sales 29:11; Mishneh Torah, Slaves 5:2; Mishneh Torah, Inheritances 10:4; Mishneh Torah, Gifts to the Poor 2:19; Mishneh Torah, Ownerless Property and Gifts 4:3; Maggid Mishneh on Mishneh Torah, Ownerless Property and Gifts 4:3:1; Chullin 39b:2; Chullin 39b:12; Mishneh Torah, Kings and Wars 10:3; Mishneh Torah, Creditor and Debtor 20:2; Mishneh Torah, Slaves 6:1; Kessef Mishneh on Mishneh Torah, Slaves 6:1:2; Mishneh Torah, Eruvin 6:21; Mishneh Torah, Heave Offerings 4:2; Kessef Mishneh on Mishneh Torah, Heave Offerings 4:2:2; Mishneh Torah, Ownerless Property and Gifts 4:7; Mishneh Torah, Divorce 5:2.

### Ramban (R. Moshe b. Nachman), plain reading, taking the alternative `p_ramban_orphans_bm`

Frame `ramban/plain #p_ramban_orphans_bm`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {benefit}: fits if filled (2 values): `betroth_for_him.benefit` = benefit, `minor_torah_law.benefit` = in_doubt
- {others_lose}: fits if filled (4 values): `betroth_for_him.others_lose` = no, `gift_conferred.others_lose` = no, `minor_gift.others_lose` = no, `minor_torah_law.others_lose` = yes
- {own_claim}: fits if filled (4 values): `betroth_for_him.own_claim` = no, `gift_conferred.own_claim` = no, `minor_gift.own_claim` = no, `minor_torah_law.own_claim` = yes

Rows: `p_ramban_betroth` (yesh in `betroth_for_him`, per own words, maskana) [plain-text condition, not read: 'only if he agrees when he hears of it']; `p_ramban_gift` (yesh in `gift_conferred`, per own words, maskana) [plain-text condition, not read: 'only if he agrees when he hears of it']; `p_ramban_minor` (yesh in `minor_gift`, per own words, maskana) [plain-text condition, not read: 'by enactment of the Sages']; `p_ramban_minor_law` (ein in `minor_torah_law`, per own words, maskana) [where question is by_torah_law].

Sources: Chiddushei Ramban on Chullin 39b:2; Chiddushei Ramban on Bava Metzia 71b:5.

### Ramban (R. Moshe b. Nachman), plain reading, taking the alternative `p_ramban_orphans_gittin`

Frame `ramban/plain #p_ramban_orphans_gittin`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: `question`, `benefit`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {benefit}: fits if filled (2 values): `betroth_for_him.benefit` = benefit, `minor_torah_law.benefit` = in_doubt
- {others_lose}: fits if filled (5 values): `betroth_for_him.others_lose` = no, `gift_conferred.others_lose` = no, `minor_gift.others_lose` = no, `minor_torah_law.others_lose` = yes, `orphans_division.others_lose` = no
- {own_claim}: fits if filled (5 values): `betroth_for_him.own_claim` = no, `gift_conferred.own_claim` = no, `minor_gift.own_claim` = no, `minor_torah_law.own_claim` = yes, `orphans_division.own_claim` = no

Rows: `p_ramban_betroth` (yesh in `betroth_for_him`, per own words, maskana) [plain-text condition, not read: 'only if he agrees when he hears of it']; `p_ramban_gift` (yesh in `gift_conferred`, per own words, maskana) [plain-text condition, not read: 'only if he agrees when he hears of it']; `p_ramban_minor` (yesh in `minor_gift`, per own words, maskana) [plain-text condition, not read: 'by enactment of the Sages']; `p_ramban_minor_law` (ein in `minor_torah_law`, per own words, maskana) [where question is by_torah_law]; `p_ramban_orphans_gittin` (yesh in `orphans_division`, per own words, contested) [where benefit is benefit/mixed].

Sources: Chiddushei Ramban on Chullin 39b:2; Chiddushei Ramban on Bava Metzia 71b:5; Chiddushei Ramban on Gittin 52a:1.

### Ran (R. Nissim of Gerona), plain reading

Frame `ran/plain`. 6 rows count, 12 clashing pairs. Features named in its rows' conditions: `question`, `benefit`.

The conditions of `p_ran_quarrel_responsum`, `p_ran_quarrel` leave `get_quarrel` no value of benefit.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_ran_prozbul`.

No feature set fits.

Rows: `p_ran_gift` (yesh in `gift_conferred`, per own words, maskana) [plain-text condition, not read: 'only for one who has the capacity to appoint an agent, except where the Sages enacted it']; `p_ran_levir` (safek in `get_levir`, per own words, maskana) [where benefit is in_doubt]; `p_ran_minor` (yesh in `minor_gift`, per own words, maskana) [plain-text condition, not read: 'by enactment of the Sages']; `p_ran_minor_law` (ein in `minor_torah_law`, per own words, maskana) [where question is by_torah_law]; `p_ran_quarrel` (safek in `get_quarrel`, per own words, maskana) [where benefit is in_doubt]; `p_ran_quarrel_responsum` (ein in `get_quarrel`, per own words, maskana) [where benefit is loss].

Sources: Ran on Kiddushin 16b:5; Ran on Nedarim 36b:1:1; Ran on Gittin 28a:12; Beit Yosef, Even HaEzer 140:9:1; Teshuvot HaRan 43:17.

### Ran (R. Nissim of Gerona), as Rema (R. Moshe Isserles) reads it

Frame `ran/rema`. 7 rows count, 16 clashing pairs. Features named in its rows' conditions: `question`, `benefit`.

The conditions of `p_ran_quarrel_responsum`, `p_ran_quarrel` leave `get_quarrel` no value of benefit.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_ran_prozbul`.

No feature set fits.

Rows: `p_ran_apostate` (ein in `get_apostate`, per Rema (R. Moshe Isserles), contested) [where benefit is loss]; `p_ran_gift` (yesh in `gift_conferred`, per own words, maskana) [plain-text condition, not read: 'only for one who has the capacity to appoint an agent, except where the Sages enacted it']; `p_ran_levir` (safek in `get_levir`, per own words, maskana) [where benefit is in_doubt]; `p_ran_minor` (yesh in `minor_gift`, per own words, maskana) [plain-text condition, not read: 'by enactment of the Sages']; `p_ran_minor_law` (ein in `minor_torah_law`, per own words, maskana) [where question is by_torah_law]; `p_ran_quarrel` (safek in `get_quarrel`, per own words, maskana) [where benefit is in_doubt]; `p_ran_quarrel_responsum` (ein in `get_quarrel`, per own words, maskana) [where benefit is loss].

Sources: Shulchan Arukh, Even HaEzer 140:5; Teshuvot HaRan 43:17; Beit Yosef, Even HaEzer 140:16:1; Turei Zahav on Shulchan Arukh, Even HaEzer 140:5; Ran on Kiddushin 16b:5; Ran on Nedarim 36b:1:1; Ran on Gittin 28a:12; Beit Yosef, Even HaEzer 140:9:1.

### Rashba (R. Shlomo b. Aderet), plain reading

Frame `rashba/plain`. 11 rows count, 41 clashing pairs. Features named in its rows' conditions: `question`, `matter`, `recipient`, `source`, `benefit`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, matter, benefit}: fits if filled (1 value): `gentile_acquire.benefit` = in_doubt
- {question, source, benefit}: fits if filled (3 values): `betroth_for_him.source` = from_his_own, `gentile_acquire.benefit` = loss, `teruma_owners_grain.benefit` = in_doubt
- {matter, source, benefit}: fits if filled (4 values): `convert_protests.source` = from_his_own, `gentile_acquire.benefit` = in_doubt, `minor_convert.source` = from_another, `minor_torah_law.benefit` = benefit
- {recipient, source, benefit}: fits if filled (4 values): `betroth_for_him.source` = from_his_own, `convert_protests.source` = from_his_own, `minor_convert.source` = from_another, `teruma_owners_grain.benefit` = in_doubt
- {benefit, others_lose}: fits if filled (10 values): `betroth_for_him.others_lose` = no, `convert_protests.others_lose` = yes, `gentile_acquire.benefit` = loss, `get_levir.others_lose` = yes, `gift_conferred.others_lose` = no, `minor_convert.others_lose` = no, `minor_gift.others_lose` = no, `minor_torah_law.benefit` = mixed, `slave_writ.others_lose` = no, `teruma_owners_grain.benefit` = loss
- {benefit, own_claim}: fits if filled (10 values): `betroth_for_him.own_claim` = no, `convert_protests.own_claim` = yes, `gentile_acquire.benefit` = loss, `get_levir.own_claim` = yes, `gift_conferred.own_claim` = no, `minor_convert.own_claim` = no, `minor_gift.own_claim` = no, `minor_torah_law.benefit` = mixed, `slave_writ.own_claim` = no, `teruma_owners_grain.benefit` = loss

Rows: `p_rashba_betroth` (split in `betroth_for_him`, per own words, maskana) [yesh where benefit is benefit; ein where benefit is in_doubt]; `p_rashba_convert` (yesh in `minor_convert`, per own words, maskana); `p_rashba_gentile` (ein in `gentile_acquire`, per own words, maskana) [where recipient is gentile]; `p_rashba_gift` (yesh in `gift_conferred`, per own words, maskana) [plain-text condition, not read: 'by its own rule, not as agency']; `p_rashba_levir` (safek in `get_levir`, per own words, maskana) [where benefit is in_doubt]; `p_rashba_minor` (yesh in `minor_gift`, per own words, maskana) [plain-text condition, not read: 'by Torah law']; `p_rashba_minor_law` (yesh in `minor_torah_law`, per own words, maskana) [where question is by_torah_law]; `p_rashba_protest` (ein in `convert_protests`, per own words, maskana) [where question is protest]; `p_rashba_quarrel` (ein in `get_quarrel`, per own words, maskana) [where benefit is loss]; `p_rashba_slave` (yesh in `slave_writ`, per own words, maskana) [where benefit is benefit]; `p_rashba_teruma_his` (ein in `teruma_owners_grain`, per own words, maskana) [where source is from_his_own, matter is dues].

Sources: Rashba on Kiddushin 7a:1; Rashba on Ketubot 11a:2; Rashba on Ketubot 11a:11; Rashba on Bava Metzia 71b:3; Rashba on Kiddushin 42a:2; Rashba on Yevamot 118b:3; Rashba on Bava Metzia 71b:7; Rashba on Gittin 11b:1; Rashba on Nedarim 36b:1.

### Rashbam (R. Shmuel b. Meir), plain reading

Frame `rashbam/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {benefit}: fits if filled (1 value): `minor_torah_law.benefit` = in_doubt
- {others_lose}: fits if filled (2 values): `minor_gift.others_lose` = no, `minor_torah_law.others_lose` = yes
- {own_claim}: fits if filled (2 values): `minor_gift.own_claim` = no, `minor_torah_law.own_claim` = yes

Rows: `p_rashbam_minor` (yesh in `minor_gift`, per own words, maskana) [plain-text condition, not read: 'by enactment of the Sages']; `p_rashbam_minor_law` (ein in `minor_torah_law`, per own words, maskana) [where question is by_torah_law].

Sources: Rashbam on Bava Batra 156b:8:1.

### Rashi, plain reading

Frame `rashi/plain`. 7 rows count, 12 clashing pairs. Features named in its rows' conditions: `benefit`, `others_lose`.
Under those features: fits if filled: `seize_harms_others.benefit` = in_doubt.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {benefit}: fits if filled (1 value): `seize_harms_others.benefit` = in_doubt
- {others_lose}: fits if filled (6 values): `butcher_rest_of_year.others_lose` = yes, `eruv_techumin.others_lose` = yes, `gift_conferred.others_lose` = no, `land_division.others_lose` = no, `orphans_division.others_lose` = no, `wife_get.others_lose` = yes
- {own_claim}: fits if filled (6 values): `butcher_rest_of_year.own_claim` = no, `eruv_techumin.own_claim` = no, `gift_conferred.own_claim` = yes, `land_division.own_claim` = yes, `orphans_division.own_claim` = yes, `wife_get.own_claim` = no

Rows: `p_rashi_butcher` (ein in `butcher_rest_of_year`, per own words, maskana) [where benefit is loss]; `p_rashi_gift` (yesh in `gift_conferred`, per own words, maskana) [where benefit is benefit]; `p_rashi_land` (yesh in `land_division`, per own words, maskana) [where benefit is mixed]; `p_rashi_orphans` (yesh in `orphans_division`, per own words, maskana) [where benefit is mixed]; `p_rashi_seize` (ein in `seize_harms_others`, per own words, contested) [where others_lose is yes]; `p_rashi_techumin` (ein in `eruv_techumin`, per own words, maskana) [where benefit is loss]; `p_rashi_wife` (ein in `wife_get`, per own words, maskana) [where benefit is loss].

Sources: Rashi on Chullin 83a:12:4; Rashi on Bava Metzia 12a:1:1; Rashi on Kiddushin 42a:8:2; Rashi on Kiddushin 42a:7:1; Rashi on Bava Metzia 10a:6:3; Rashi on Eruvin 81b:2:1; Rashi on Yevamot 118b:14:2.

### Rashi, as Hagahot Mordechai reads it

Frame `rashi/hagahot_mordechai`. 8 rows count, 16 clashing pairs. Features named in its rows' conditions: `benefit`, `others_lose`.
Under those features: fits if filled: `seize_harms_others.benefit` = in_doubt.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {benefit}: fits if filled (1 value): `seize_harms_others.benefit` = in_doubt
- {others_lose}: fits if filled (7 values): `butcher_rest_of_year.others_lose` = yes, `eruv_techumin.others_lose` = yes, `get_apostate.others_lose` = no, `gift_conferred.others_lose` = no, `land_division.others_lose` = no, `orphans_division.others_lose` = no, `wife_get.others_lose` = yes
- {own_claim}: fits if filled (7 values): `butcher_rest_of_year.own_claim` = no, `eruv_techumin.own_claim` = no, `get_apostate.own_claim` = yes, `gift_conferred.own_claim` = yes, `land_division.own_claim` = yes, `orphans_division.own_claim` = yes, `wife_get.own_claim` = no

Rows: `p_rashi_apostate` (yesh in `get_apostate`, per Hagahot Mordechai, contested) [where benefit is benefit]; `p_rashi_butcher` (ein in `butcher_rest_of_year`, per own words, maskana) [where benefit is loss]; `p_rashi_gift` (yesh in `gift_conferred`, per own words, maskana) [where benefit is benefit]; `p_rashi_land` (yesh in `land_division`, per own words, maskana) [where benefit is mixed]; `p_rashi_orphans` (yesh in `orphans_division`, per own words, maskana) [where benefit is mixed]; `p_rashi_seize` (ein in `seize_harms_others`, per own words, contested) [where others_lose is yes]; `p_rashi_techumin` (ein in `eruv_techumin`, per own words, maskana) [where benefit is loss]; `p_rashi_wife` (ein in `wife_get`, per own words, maskana) [where benefit is loss].

Sources: Beit Yosef, Even HaEzer 140:16:1; Terumat HaDeshen, Part I 237:2; Rashi on Chullin 83a:12:4; Rashi on Bava Metzia 12a:1:1; Rashi on Kiddushin 42a:8:2; Rashi on Kiddushin 42a:7:1; Rashi on Bava Metzia 10a:6:3; Rashi on Eruvin 81b:2:1; Rashi on Yevamot 118b:14:2.

### Rashi, as Maharam of Rothenburg reads it

Frame `rashi/maharam_rothenburg`. 8 rows count, 15 clashing pairs. Features named in its rows' conditions: `benefit`, `others_lose`.
Under those features: fits if filled: `seize_harms_others.benefit` = in_doubt.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {benefit}: fits if filled (1 value): `seize_harms_others.benefit` = in_doubt
- {others_lose}: fits if filled (7 values): `butcher_rest_of_year.others_lose` = yes, `eruv_techumin.others_lose` = yes, `get_apostate.others_lose` = yes, `gift_conferred.others_lose` = no, `land_division.others_lose` = no, `orphans_division.others_lose` = no, `wife_get.others_lose` = yes
- {own_claim}: fits if filled (7 values): `butcher_rest_of_year.own_claim` = no, `eruv_techumin.own_claim` = no, `get_apostate.own_claim` = no, `gift_conferred.own_claim` = yes, `land_division.own_claim` = yes, `orphans_division.own_claim` = yes, `wife_get.own_claim` = no

Rows: `p_rashi_apostate_maharam` (ein in `get_apostate`, per Maharam of Rothenburg, contested) [where benefit is in_doubt]; `p_rashi_butcher` (ein in `butcher_rest_of_year`, per own words, maskana) [where benefit is loss]; `p_rashi_gift` (yesh in `gift_conferred`, per own words, maskana) [where benefit is benefit]; `p_rashi_land` (yesh in `land_division`, per own words, maskana) [where benefit is mixed]; `p_rashi_orphans` (yesh in `orphans_division`, per own words, maskana) [where benefit is mixed]; `p_rashi_seize` (ein in `seize_harms_others`, per own words, contested) [where others_lose is yes]; `p_rashi_techumin` (ein in `eruv_techumin`, per own words, maskana) [where benefit is loss]; `p_rashi_wife` (ein in `wife_get`, per own words, maskana) [where benefit is loss].

Sources: Beit Yosef, Even HaEzer 140:16:1; Terumat HaDeshen, Part I 237:2; Rashi on Chullin 83a:12:4; Rashi on Bava Metzia 12a:1:1; Rashi on Kiddushin 42a:8:2; Rashi on Kiddushin 42a:7:1; Rashi on Bava Metzia 10a:6:3; Rashi on Eruvin 81b:2:1; Rashi on Yevamot 118b:14:2.

### Rashi, as Ramban (R. Moshe b. Nachman) reads it

Frame `rashi/ramban`. 8 rows count, 16 clashing pairs. Features named in its rows' conditions: `question`, `benefit`, `others_lose`.
Under those features: fits if filled: `seize_harms_others.benefit` = in_doubt.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {benefit}: fits if filled (2 values): `minor_torah_law.benefit` = benefit, `seize_harms_others.benefit` = in_doubt
- {others_lose}: fits if filled (7 values): `butcher_rest_of_year.others_lose` = yes, `eruv_techumin.others_lose` = yes, `gift_conferred.others_lose` = no, `land_division.others_lose` = no, `minor_torah_law.others_lose` = no, `orphans_division.others_lose` = no, `wife_get.others_lose` = yes
- {own_claim}: fits if filled (7 values): `butcher_rest_of_year.own_claim` = no, `eruv_techumin.own_claim` = no, `gift_conferred.own_claim` = yes, `land_division.own_claim` = yes, `minor_torah_law.own_claim` = yes, `orphans_division.own_claim` = yes, `wife_get.own_claim` = no

Rows: `p_rashi_butcher` (ein in `butcher_rest_of_year`, per own words, maskana) [where benefit is loss]; `p_rashi_gift` (yesh in `gift_conferred`, per own words, maskana) [where benefit is benefit]; `p_rashi_land` (yesh in `land_division`, per own words, maskana) [where benefit is mixed]; `p_rashi_minor_law_ramban` (yesh in `minor_torah_law`, per Ramban (R. Moshe b. Nachman), maskana) [where question is by_torah_law]; `p_rashi_orphans` (yesh in `orphans_division`, per own words, maskana) [where benefit is mixed]; `p_rashi_seize` (ein in `seize_harms_others`, per own words, contested) [where others_lose is yes]; `p_rashi_techumin` (ein in `eruv_techumin`, per own words, maskana) [where benefit is loss]; `p_rashi_wife` (ein in `wife_get`, per own words, maskana) [where benefit is loss].

Sources: Rashi on Chullin 83a:12:4; Rashi on Bava Metzia 12a:1:1; Rashi on Kiddushin 42a:8:2; Rashi on Kiddushin 42a:7:1; Chiddushei Ramban on Bava Metzia 71b:5; Rashi on Bava Metzia 10a:6:3; Rashi on Eruvin 81b:2:1; Rashi on Yevamot 118b:14:2.

### Rashi, as Shach (R. Shabtai HaKohen) reads it

Frame `rashi/siftei_kohen`. 8 rows count, 15 clashing pairs. Features named in its rows' conditions: `benefit`, `others_lose`.
Under those features: fits if filled: `seize_harms_others.benefit` = in_doubt.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {benefit}: fits if filled (1 value): `seize_harms_others.benefit` = in_doubt
- {others_lose}: fits if filled (6 values): `butcher_rest_of_year.others_lose` = yes, `eruv_techumin.others_lose` = yes, `gift_conferred.others_lose` = no, `land_division.others_lose` = no, `orphans_division.others_lose` = no, `wife_get.others_lose` = yes
- {own_claim}: fits if filled (6 values): `butcher_rest_of_year.own_claim` = no, `eruv_techumin.own_claim` = no, `gift_conferred.own_claim` = yes, `land_division.own_claim` = yes, `orphans_division.own_claim` = yes, `wife_get.own_claim` = no

Rows: `p_rashi_butcher` (ein in `butcher_rest_of_year`, per own words, maskana) [where benefit is loss]; `p_rashi_gift` (yesh in `gift_conferred`, per own words, maskana) [where benefit is benefit]; `p_rashi_land` (yesh in `land_division`, per own words, maskana) [where benefit is mixed]; `p_rashi_orphans` (yesh in `orphans_division`, per own words, maskana) [where benefit is mixed]; `p_rashi_seize` (ein in `seize_harms_others`, per own words, contested) [where others_lose is yes]; `p_rashi_seize_shakh` (ein in `seize_harms_others`, per Shach (R. Shabtai HaKohen), contested) [where others_lose is yes]; `p_rashi_techumin` (ein in `eruv_techumin`, per own words, maskana) [where benefit is loss]; `p_rashi_wife` (ein in `wife_get`, per own words, maskana) [where benefit is loss].

Sources: Rashi on Chullin 83a:12:4; Rashi on Bava Metzia 12a:1:1; Rashi on Kiddushin 42a:8:2; Rashi on Kiddushin 42a:7:1; Rashi on Bava Metzia 10a:6:3; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 105:1:1; Rashi on Eruvin 81b:2:1; Rashi on Yevamot 118b:14:2.

### Rav Nachman, plain reading

Frame `rav_nachman/plain`. 5 rows count, 8 clashing pairs. Features named in its rows' conditions: `question`, `benefit`, `others_lose`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_nachman_find` (ein in `find_for_another`, per the Gemara, maskana) [where others_lose is yes]; `p_nachman_levir` (safek in `get_levir`, per own words, maskana) [where benefit is in_doubt]; `p_nachman_orphans` (yesh in `orphans_protest`, per own words, maskana) [where question is protest]; `p_nachman_orphans_erred` (ein in `orphans_protest`, per the Gemara, maskana) [where question is protest]; `p_nachman_water` (yesh in `water_for_friend`, per the Gemara, contested).

Sources: Bava Metzia 10a:5; Bava Metzia 10a:6; Yevamot 118b:15; Rashi on Yevamot 118b:15:1; Kiddushin 42a:9; Kiddushin 42a:10; Beitzah 39a:14; Beitzah 39b:10.

### Rav Nachman, as Rabbeinu Tam reads it

Frame `rav_nachman/rabbeinu_tam`. 5 rows count, 7 clashing pairs. Features named in its rows' conditions: `question`, `benefit`, `others_lose`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_nachman_find` (ein in `find_for_another`, per the Gemara, maskana) [where others_lose is yes]; `p_nachman_levir` (safek in `get_levir`, per own words, maskana) [where benefit is in_doubt]; `p_nachman_orphans` (yesh in `orphans_protest`, per own words, maskana) [where question is protest]; `p_nachman_orphans_erred` (ein in `orphans_protest`, per the Gemara, maskana) [where question is protest]; `p_nachman_water_tam` (ein in `water_for_friend`, per Rabbeinu Tam, contested) [plain-text condition, not read: 'the friend acquires it only when it reaches his hand'].

Sources: Bava Metzia 10a:5; Bava Metzia 10a:6; Yevamot 118b:15; Rashi on Yevamot 118b:15:1; Kiddushin 42a:9; Kiddushin 42a:10; Tosafot on Beitzah 39b:10:1.

### Rav Nachman, as Rashbam (R. Shmuel b. Meir) reads it

Frame `rav_nachman/rashbam`. 5 rows count, 8 clashing pairs. Features named in its rows' conditions: `question`, `benefit`, `others_lose`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_nachman_find` (ein in `find_for_another`, per the Gemara, maskana) [where others_lose is yes]; `p_nachman_levir` (safek in `get_levir`, per own words, maskana) [where benefit is in_doubt]; `p_nachman_orphans` (yesh in `orphans_protest`, per own words, maskana) [where question is protest]; `p_nachman_orphans_erred` (ein in `orphans_protest`, per the Gemara, maskana) [where question is protest]; `p_nachman_water_rashbam` (yesh in `water_for_friend`, per Rashbam (R. Shmuel b. Meir), contested) [where others_lose is no].

Sources: Bava Metzia 10a:5; Bava Metzia 10a:6; Yevamot 118b:15; Rashi on Yevamot 118b:15:1; Kiddushin 42a:9; Kiddushin 42a:10; Tosafot on Beitzah 39b:10:1.

### Rav Nachman, as Rashi reads it

Frame `rav_nachman/rashi`. 5 rows count, 7 clashing pairs. Features named in its rows' conditions: `question`, `benefit`, `others_lose`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_nachman_find` (ein in `find_for_another`, per the Gemara, maskana) [where others_lose is yes]; `p_nachman_levir` (safek in `get_levir`, per own words, maskana) [where benefit is in_doubt]; `p_nachman_orphans` (yesh in `orphans_protest`, per own words, maskana) [where question is protest]; `p_nachman_orphans_erred` (ein in `orphans_protest`, per the Gemara, maskana) [where question is protest]; `p_nachman_water_rashi` (ein in `water_for_friend`, per Rashi, contested) [plain-text condition, not read: 'the friend acquires it only when it reaches his hand'].

Sources: Bava Metzia 10a:5; Bava Metzia 10a:6; Yevamot 118b:15; Rashi on Yevamot 118b:15:1; Kiddushin 42a:9; Kiddushin 42a:10; Rashi on Beitzah 39b:10:1.

### Ravina, as The French rabbis (in the Ramban) reads it

Frame `ravina/french_rabbis_ramban`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {recipient}: fits as recorded
- {benefit}: fits if filled (2 values): `gentile_acquire.benefit` = benefit, `minor_torah_law.benefit` = in_doubt
- {others_lose}: fits if filled (2 values): `gentile_acquire.others_lose` = no, `minor_torah_law.others_lose` = yes
- {own_claim}: fits if filled (2 values): `gentile_acquire.own_claim` = no, `minor_torah_law.own_claim` = yes

Rows: `p_ravina_gentile_french` (yesh in `gentile_acquire`, per The French rabbis (in the Ramban), contested) [plain-text condition, not read: 'by Torah law, as for a minor']; `p_ravina_minor_law` (ein in `minor_torah_law`, per own words, contested) [where question is by_torah_law].

Sources: Chiddushei Ramban on Bava Metzia 71b:5; Bava Metzia 71b:14; Bava Metzia 72a:1.

### Ravina, as Raavad (R. Avraham b. David) reads it

Frame `ravina/raavad`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `question`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_ravina_gentile_raavad` (yesh in `gentile_acquire`, per Raavad (R. Avraham b. David), contested) [plain-text condition, not read: 'by Torah law, as for a minor']; `p_ravina_minor_law` (ein in `minor_torah_law`, per own words, contested) [where question is by_torah_law]; `p_ravina_minor_raavad` (yesh in `minor_torah_law`, per Raavad (R. Avraham b. David), contested) [where question is by_torah_law].

Sources: Rashba on Bava Metzia 71b:7; Bava Metzia 71b:14; Bava Metzia 72a:1.

### Rema (R. Moshe Isserles), plain reading

Frame `rema/plain`. 9 rows count, 24 clashing pairs. Features named in its rows' conditions: `question`, `benefit`.
Under those features: fits if filled: `eruv_courtyards.benefit` = benefit, `get_apostate.benefit` = in_doubt, `get_apostate_wife.benefit` = benefit, `get_levir.benefit` = in_doubt, `prozbul_land.benefit` = loss.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {benefit}: fits if filled (5 values): `eruv_courtyards.benefit` = benefit, `get_apostate.benefit` = in_doubt, `get_apostate_wife.benefit` = benefit, `get_levir.benefit` = in_doubt, `prozbul_land.benefit` = loss
- {matter, others_lose}: fits if filled (7 values): `attorney_in_absence.others_lose` = yes, `court_for_absent.others_lose` = no, `get_apostate.others_lose` = no, `get_apostate_wife.others_lose` = yes, `get_levir.others_lose` = no, `gift_silent_protest.others_lose` = no, `prozbul_land.others_lose` = yes
- {matter, own_claim}: fits if filled (7 values): `attorney_in_absence.own_claim` = yes, `court_for_absent.own_claim` = no, `get_apostate.own_claim` = no, `get_apostate_wife.own_claim` = yes, `get_levir.own_claim` = no, `gift_silent_protest.own_claim` = no, `prozbul_land.own_claim` = yes
- {others_lose, own_claim}: fits if filled (13 values): `attorney_in_absence.others_lose` = no, `attorney_in_absence.own_claim` = yes, `challah_maid.others_lose` = yes, `court_for_absent.others_lose` = yes, `eruv_courtyards.others_lose` = yes, `get_apostate.others_lose` = no, `get_apostate.own_claim` = no, `get_apostate_wife.others_lose` = yes, `get_levir.others_lose` = no, `get_levir.own_claim` = no, `gift_silent_protest.others_lose` = yes, `prozbul_land.others_lose` = no, `prozbul_land.own_claim` = yes

Rows: `p_rema_apostate` (safek in `get_apostate`, per own words, maskana); `p_rema_apostate_wife` (yesh in `get_apostate_wife`, per own words, maskana) *(model-inferred)*; `p_rema_attorney` (ein in `attorney_in_absence`, per own words, maskana) [where benefit is loss]; `p_rema_challah` (yesh in `challah_maid`, per own words, maskana) [where benefit is benefit]; `p_rema_eruv` (yesh in `eruv_courtyards`, per own words, maskana) *(model-inferred)*; `p_rema_guarantor` (yesh in `court_for_absent`, per own words, maskana) [where benefit is benefit]; `p_rema_levir` (safek in `get_levir`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'where the brother has left the Jewish faith']; `p_rema_protest_gift` (yesh in `gift_silent_protest`, per own words, maskana) [where question is protest]; `p_rema_prozbul` (ein in `prozbul_land`, per own words, maskana) [plain-text condition, not read: 'he is there and cries out against it'].

Sources: Shulchan Arukh, Even HaEzer 140:5; Shulchan Arukh, Even HaEzer 1:10; Shulchan Arukh, Choshen Mishpat 123:15; Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 123:23; Shulchan Arukh, Yoreh De'ah 328:3; Shulchan Arukh, Orach Chayim 366:10; Shulchan Arukh, Choshen Mishpat 122:1; Beit Yosef, Even HaEzer 140:16:1; Shulchan Arukh, Choshen Mishpat 245:11; Shulchan Arukh, Choshen Mishpat 67:22.

### Ri (R. Yitzchak of Dampierre), as Sma (Me'irat Einayim) reads it

Frame `ri/sma`. 1 row counts, 1 clashing pair. Features named in its rows' conditions: `benefit`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {benefit}: fits as recorded

Rows: `p_ri_attorney` (split in `attorney_in_absence`, per Sma (Me'irat Einayim), maskana) [yesh where benefit is benefit; ein where benefit is loss].

Sources: Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 123:23.

### Ritva (R. Yom Tov b. Avraham), plain reading

Frame `ritva/plain`. 7 rows count, 6 clashing pairs. Features named in its rows' conditions: `question`, `benefit`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {others_lose}: fits if filled (7 values): `betroth_for_him.others_lose` = no, `gift_conferred.others_lose` = no, `land_division.others_lose` = no, `minor_convert.others_lose` = no, `minor_torah_law.others_lose` = no, `orphans_division.others_lose` = no, `orphans_protest.others_lose` = yes
- {own_claim}: fits if filled (7 values): `betroth_for_him.own_claim` = no, `gift_conferred.own_claim` = no, `land_division.own_claim` = no, `minor_convert.own_claim` = no, `minor_torah_law.own_claim` = no, `orphans_division.own_claim` = no, `orphans_protest.own_claim` = yes

Rows: `p_ritva_betroth` (yesh in `betroth_for_him`, per own words, maskana) [where benefit is benefit]; `p_ritva_convert` (yesh in `minor_convert`, per own words, maskana) [where benefit is benefit]; `p_ritva_gift` (yesh in `gift_conferred`, per own words, maskana) [plain-text condition, not read: 'by its own rule, not as agency']; `p_ritva_land` (yesh in `land_division`, per own words, maskana) [where benefit is mixed]; `p_ritva_minor_law` (yesh in `minor_torah_law`, per own words, maskana) [where question is by_torah_law]; `p_ritva_orphans` (yesh in `orphans_division`, per own words, maskana) [where benefit is mixed]; `p_ritva_orphans_protest` (ein in `orphans_protest`, per own words, maskana) [where question is protest].

Sources: Ritva on Kiddushin 45b:1; Ritva on Ketubot 11a:3; Ritva on Ketubot 11a:4; Ritva on Kiddushin 42a:3; Ritva on Kiddushin 42a:4; Ritva on Kiddushin 42a:10.

### Ritva (R. Yom Tov b. Avraham), as Shach (R. Shabtai HaKohen) reads it

Frame `ritva/siftei_kohen`. 8 rows count, 12 clashing pairs. Features named in its rows' conditions: `question`, `benefit`, `others_lose`.
Under those features: fits if filled: `seize_harms_others.benefit` = in_doubt.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, benefit}: fits if filled (1 value): `seize_harms_others.benefit` = in_doubt
- {others_lose}: fits if filled (7 values): `betroth_for_him.others_lose` = no, `gift_conferred.others_lose` = no, `land_division.others_lose` = no, `minor_convert.others_lose` = no, `minor_torah_law.others_lose` = no, `orphans_division.others_lose` = no, `orphans_protest.others_lose` = yes
- {own_claim}: fits if filled (7 values): `betroth_for_him.own_claim` = yes, `gift_conferred.own_claim` = yes, `land_division.own_claim` = yes, `minor_convert.own_claim` = yes, `minor_torah_law.own_claim` = yes, `orphans_division.own_claim` = yes, `orphans_protest.own_claim` = no

Rows: `p_ritva_betroth` (yesh in `betroth_for_him`, per own words, maskana) [where benefit is benefit]; `p_ritva_convert` (yesh in `minor_convert`, per own words, maskana) [where benefit is benefit]; `p_ritva_gift` (yesh in `gift_conferred`, per own words, maskana) [plain-text condition, not read: 'by its own rule, not as agency']; `p_ritva_land` (yesh in `land_division`, per own words, maskana) [where benefit is mixed]; `p_ritva_minor_law` (yesh in `minor_torah_law`, per own words, maskana) [where question is by_torah_law]; `p_ritva_orphans` (yesh in `orphans_division`, per own words, maskana) [where benefit is mixed]; `p_ritva_orphans_protest` (ein in `orphans_protest`, per own words, maskana) [where question is protest]; `p_ritva_seize_shakh` (ein in `seize_harms_others`, per Shach (R. Shabtai HaKohen), maskana) [where others_lose is yes].

Sources: Ritva on Kiddushin 45b:1; Ritva on Ketubot 11a:3; Ritva on Ketubot 11a:4; Ritva on Kiddushin 42a:3; Ritva on Kiddushin 42a:4; Ritva on Kiddushin 42a:10; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 105:1:1.

### Rosh (R. Asher b. Yechiel), plain reading

Frame `rosh/plain`. 9 rows count, 14 clashing pairs. Features named in its rows' conditions: `question`, `benefit`, `others_lose`.
Under those features: fits if filled: `seize_harms_others.benefit` = in_doubt.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, benefit}: fits if filled (2 values): `seize_harms_others.benefit` = in_doubt, `seize_no_others.benefit` = benefit
- {others_lose}: fits if filled (7 values): `betroth_for_him.others_lose` = no, `better_goods.others_lose` = no, `convert_protests.others_lose` = yes, `gift_conferred.others_lose` = no, `minor_convert.others_lose` = no, `orphans_division.others_lose` = no, `slave_writ.others_lose` = no
- {source, benefit}: fits if filled (6 values): `betroth_for_him.source` = from_another, `better_goods.source` = from_another, `convert_protests.source` = from_his_own, `minor_convert.source` = from_another, `seize_harms_others.benefit` = in_doubt, `seize_no_others.benefit` = benefit
- {own_claim}: fits if filled (8 values): `betroth_for_him.own_claim` = yes, `better_goods.own_claim` = yes, `convert_protests.own_claim` = no, `gift_conferred.own_claim` = yes, `minor_convert.own_claim` = yes, `orphans_division.own_claim` = yes, `seize_no_others.own_claim` = yes, `slave_writ.own_claim` = yes

Rows: `p_rosh_betroth` (yesh in `betroth_for_him`, per own words, maskana) [where benefit is benefit]; `p_rosh_better` (yesh in `better_goods`, per own words, maskana) [where benefit is benefit]; `p_rosh_convert` (yesh in `minor_convert`, per own words, maskana) [where benefit is benefit]; `p_rosh_gift` (yesh in `gift_conferred`, per own words, maskana) [where benefit is benefit]; `p_rosh_protest` (ein in `convert_protests`, per own words, maskana) [where question is protest]; `p_rosh_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes]; `p_rosh_seize_free` (yesh in `seize_no_others`, per own words, maskana) [where others_lose is no]; `p_rosh_slave` (yesh in `slave_writ`, per own words, maskana) [where benefit is benefit]; `p_tosafot_harosh_orphans` (yesh in `orphans_division`, per own words, maskana) [where benefit is mixed].

Sources: Rosh on Kiddushin 2:6:1; Rosh on Kiddushin 2:7:1; Rosh on Bava Kamma 6:12:1; Rosh on Ketubot 1:23:1; Rosh on Gittin 1:13:1; Rosh on Bava Metzia 1:27:1; Tosafot HaRosh on Kiddushin 42a:3.

### Rosh (R. Asher b. Yechiel), as Ritva (R. Yom Tov b. Avraham) reads it

Frame `rosh/ritva`. 9 rows count, 14 clashing pairs. Features named in its rows' conditions: `question`, `benefit`, `others_lose`.
Under those features: fits if filled: `seize_harms_others.benefit` = in_doubt.
Plain-text splits it cannot place: `p_rosh_guardian`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, benefit}: fits if filled (2 values): `seize_harms_others.benefit` = in_doubt, `seize_no_others.benefit` = benefit
- {others_lose}: fits if filled (7 values): `betroth_for_him.others_lose` = no, `better_goods.others_lose` = no, `convert_protests.others_lose` = yes, `gift_conferred.others_lose` = no, `minor_convert.others_lose` = no, `orphans_division.others_lose` = no, `slave_writ.others_lose` = no
- {source, benefit}: fits if filled (6 values): `betroth_for_him.source` = from_another, `better_goods.source` = from_another, `convert_protests.source` = from_his_own, `minor_convert.source` = from_another, `seize_harms_others.benefit` = in_doubt, `seize_no_others.benefit` = benefit
- {own_claim}: fits if filled (8 values): `betroth_for_him.own_claim` = yes, `better_goods.own_claim` = yes, `convert_protests.own_claim` = no, `gift_conferred.own_claim` = yes, `minor_convert.own_claim` = yes, `orphans_division.own_claim` = yes, `seize_no_others.own_claim` = yes, `slave_writ.own_claim` = yes

Rows: `p_rosh_betroth` (yesh in `betroth_for_him`, per own words, maskana) [where benefit is benefit]; `p_rosh_better` (yesh in `better_goods`, per own words, maskana) [where benefit is benefit]; `p_rosh_convert` (yesh in `minor_convert`, per own words, maskana) [where benefit is benefit]; `p_rosh_gift` (yesh in `gift_conferred`, per own words, maskana) [where benefit is benefit]; `p_rosh_protest` (ein in `convert_protests`, per own words, maskana) [where question is protest]; `p_rosh_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes]; `p_rosh_seize_free` (yesh in `seize_no_others`, per own words, maskana) [where others_lose is no]; `p_rosh_slave` (yesh in `slave_writ`, per own words, maskana) [where benefit is benefit]; `p_tosafot_harosh_orphans` (yesh in `orphans_division`, per own words, maskana) [where benefit is mixed].

Sources: Rosh on Kiddushin 2:6:1; Rosh on Kiddushin 2:7:1; Rosh on Bava Kamma 6:12:1; Rosh on Ketubot 1:23:1; Rosh on Gittin 1:13:1; Rosh on Bava Metzia 1:27:1; Tosafot HaRosh on Kiddushin 42a:3.

### Rosh (R. Asher b. Yechiel), as Tur (R. Yaakov b. Asher) reads it

Frame `rosh/tur`. 10 rows count, 16 clashing pairs. Features named in its rows' conditions: `question`, `benefit`, `others_lose`.
Under those features: fits if filled: `convert_protests.others_lose` = yes, `gift_silent_protest.others_lose` = no, `seize_harms_others.benefit` = in_doubt.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {others_lose}: fits if filled (8 values): `betroth_for_him.others_lose` = no, `better_goods.others_lose` = no, `convert_protests.others_lose` = yes, `gift_conferred.others_lose` = no, `gift_silent_protest.others_lose` = no, `minor_convert.others_lose` = no, `orphans_division.others_lose` = no, `slave_writ.others_lose` = no
- {question, matter, benefit}: fits if filled (2 values): `seize_harms_others.benefit` = in_doubt, `seize_no_others.benefit` = benefit
- {question, recipient, benefit}: fits if filled (2 values): `seize_harms_others.benefit` = in_doubt, `seize_no_others.benefit` = benefit
- {source, benefit}: fits if filled (6 values): `betroth_for_him.source` = from_another, `better_goods.source` = from_another, `convert_protests.source` = from_his_own, `minor_convert.source` = from_another, `seize_harms_others.benefit` = in_doubt, `seize_no_others.benefit` = benefit
- {own_claim}: fits if filled (9 values): `betroth_for_him.own_claim` = yes, `better_goods.own_claim` = yes, `convert_protests.own_claim` = no, `gift_conferred.own_claim` = yes, `gift_silent_protest.own_claim` = yes, `minor_convert.own_claim` = yes, `orphans_division.own_claim` = yes, `seize_no_others.own_claim` = yes, `slave_writ.own_claim` = yes

Rows: `p_rosh_betroth` (yesh in `betroth_for_him`, per own words, maskana) [where benefit is benefit]; `p_rosh_better` (yesh in `better_goods`, per own words, maskana) [where benefit is benefit]; `p_rosh_convert` (yesh in `minor_convert`, per own words, maskana) [where benefit is benefit]; `p_rosh_gift` (yesh in `gift_conferred`, per own words, maskana) [where benefit is benefit]; `p_rosh_protest` (ein in `convert_protests`, per own words, maskana) [where question is protest]; `p_rosh_protest_gift` (yesh in `gift_silent_protest`, per Tur (R. Yaakov b. Asher), maskana) [where question is protest]; `p_rosh_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes]; `p_rosh_seize_free` (yesh in `seize_no_others`, per own words, maskana) [where others_lose is no]; `p_rosh_slave` (yesh in `slave_writ`, per own words, maskana) [where benefit is benefit]; `p_tosafot_harosh_orphans` (yesh in `orphans_division`, per own words, maskana) [where benefit is mixed].

Sources: Rosh on Kiddushin 2:6:1; Rosh on Kiddushin 2:7:1; Rosh on Bava Kamma 6:12:1; Rosh on Ketubot 1:23:1; Rosh on Gittin 1:13:1; Tur, Choshen Mishpat 245:15; Rosh on Bava Metzia 1:27:1; Tosafot HaRosh on Kiddushin 42a:3.

### Shmuel, plain reading

Frame `shmuel/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {matter}: fits as recorded
- {recipient}: fits as recorded
- {source}: fits as recorded
- {benefit}: fits if filled (1 value): `eruv_courtyards.benefit` = benefit
- {others_lose}: fits if filled (2 values): `eruv_courtyards.others_lose` = yes, `orphans_protest.others_lose` = no
- {own_claim}: fits if filled (2 values): `eruv_courtyards.own_claim` = yes, `orphans_protest.own_claim` = no

Rows: `p_shmuel_eruv` (yesh in `eruv_courtyards`, per own words, maskana); `p_shmuel_orphans` (ein in `orphans_protest`, per own words, maskana) [where question is protest].

Sources: Eruvin 81b:14; Kiddushin 42a:9; Kiddushin 42b:1.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 18 rows count, 92 clashing pairs. Features named in its rows' conditions: `question`, `recipient`, `benefit`, `others_lose`, `own_claim`.
Under those features: fits if filled: `better_goods.recipient` = minor, `challah_maid.others_lose` = yes, `eruv_courtyards.others_lose` = no, `find_for_another.benefit` = mixed, `get_levir.others_lose` = no, `gift_conferred.others_lose` = no, `seize_owed_too.benefit` = in_doubt.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, benefit, others_lose}: fits if filled (13 values): `better_goods.others_lose` = no, `challah_maid.others_lose` = yes, `convert_protests.others_lose` = yes, `eruv_courtyards.others_lose` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `gift_conferred.others_lose` = no, `gift_silent_protest.others_lose` = no, `minor_convert.others_lose` = no, `minor_gift.others_lose` = no, `seize_harms_others.benefit` = benefit, `seize_owed_too.benefit` = mixed, `slave_writ.others_lose` = no
- {question, benefit, own_claim}: fits if filled (13 values): `better_goods.own_claim` = no, `challah_maid.own_claim` = yes, `convert_protests.own_claim` = yes, `eruv_courtyards.own_claim` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `gift_conferred.own_claim` = no, `gift_silent_protest.own_claim` = no, `minor_convert.own_claim` = no, `minor_gift.own_claim` = no, `seize_harms_others.benefit` = loss, `seize_owed_too.benefit` = mixed, `slave_writ.own_claim` = no
- {others_lose, own_claim}: fits if filled (21 values): `better_goods.own_claim` = yes, `challah_maid.others_lose` = yes, `challah_maid.own_claim` = no, `convert_protests.others_lose` = yes, `convert_protests.own_claim` = no, `eruv_courtyards.own_claim` = yes, `gentile_acquire.others_lose` = yes, `gentile_acquire.own_claim` = no, `get_levir.others_lose` = no, `get_levir.own_claim` = no, `get_quarrel.others_lose` = yes, `get_quarrel.own_claim` = no, `gift_conferred.own_claim` = yes, `gift_silent_protest.others_lose` = no, `gift_silent_protest.own_claim` = no, `minor_convert.own_claim` = yes, `minor_gift.own_claim` = yes, `orphans_protest.own_claim` = yes, `slave_writ.own_claim` = yes, `wife_get.others_lose` = yes, `wife_get.own_claim` = no
- {question, matter, benefit}: fits if filled (4 values): `find_for_another.benefit` = benefit, `gentile_acquire.benefit` = in_doubt, `seize_harms_others.benefit` = in_doubt, `seize_owed_too.benefit` = benefit
- {question, source, benefit}: fits if filled (7 values): `better_goods.source` = from_another, `convert_protests.source` = from_his_own, `find_for_another.benefit` = benefit, `gentile_acquire.benefit` = loss, `minor_convert.source` = from_another, `seize_harms_others.benefit` = loss, `seize_owed_too.benefit` = benefit
- {question, matter, own_claim}: fits if filled (9 values): `better_goods.own_claim` = yes, `gentile_acquire.own_claim` = no, `get_levir.own_claim` = yes, `get_quarrel.own_claim` = no, `gift_conferred.own_claim` = yes, `gift_silent_protest.own_claim` = no, `minor_gift.own_claim` = yes, `orphans_protest.own_claim` = yes, `wife_get.own_claim` = no
- {matter, benefit, own_claim}: fits if filled (9 values): `better_goods.own_claim` = yes, `convert_protests.own_claim` = yes, `gentile_acquire.benefit` = in_doubt, `gentile_acquire.own_claim` = no, `gift_conferred.own_claim` = yes, `gift_silent_protest.own_claim` = no, `minor_convert.own_claim` = no, `minor_gift.own_claim` = yes, `seize_harms_others.benefit` = in_doubt
- {matter, benefit, others_lose}: fits if filled (10 values): `better_goods.others_lose` = no, `convert_protests.others_lose` = yes, `find_for_another.benefit` = loss, `gentile_acquire.benefit` = in_doubt, `gift_conferred.others_lose` = no, `gift_silent_protest.others_lose` = yes, `minor_convert.others_lose` = no, `minor_gift.others_lose` = no, `seize_harms_others.benefit` = in_doubt, `seize_owed_too.benefit` = loss
- {source, benefit, others_lose}: fits if filled (14 values): `better_goods.others_lose` = no, `better_goods.source` = from_another, `convert_protests.source` = from_his_own, `eruv_courtyards.others_lose` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `gift_conferred.others_lose` = no, `gift_silent_protest.others_lose` = yes, `minor_convert.others_lose` = no, `minor_convert.source` = from_another, `minor_gift.others_lose` = no, `seize_harms_others.benefit` = loss, `seize_owed_too.benefit` = mixed, `slave_writ.others_lose` = no
- {source, benefit, own_claim}: fits if filled (14 values): `better_goods.own_claim` = no, `better_goods.source` = from_another, `convert_protests.source` = from_his_own, `eruv_courtyards.own_claim` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `gift_conferred.own_claim` = no, `gift_silent_protest.own_claim` = yes, `minor_convert.own_claim` = no, `minor_convert.source` = from_another, `minor_gift.own_claim` = no, `seize_harms_others.benefit` = loss, `seize_owed_too.benefit` = mixed, `slave_writ.own_claim` = no

Rows: `p_sa_better` (yesh in `better_goods`, per own words, maskana) [where benefit is benefit]; `p_sa_challah` (ein in `challah_maid`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'without the leave of the dough's owner']; `p_sa_convert` (yesh in `minor_convert`, per own words, maskana) [where benefit is benefit]; `p_sa_eruv` (yesh in `eruv_courtyards`, per own words, maskana) [where benefit is benefit]; `p_sa_find` (yesh in `find_for_another`, per own words, maskana) *(model-inferred)*; `p_sa_gentile_acquire` (ein in `gentile_acquire`, per own words, maskana) [where recipient is gentile]; `p_sa_gift` (yesh in `gift_conferred`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'unless he refuses it when he hears']; `p_sa_levir` (safek in `get_levir`, per own words, maskana) [where benefit is in_doubt]; `p_sa_minor` (yesh in `minor_gift`, per own words, maskana); `p_sa_minor_land` (yesh in `minor_gift`, per own words, maskana) [plain-text condition, not read: 'also when he pays for what he gets']; `p_sa_orphans` (yesh in `orphans_protest`, per own words, maskana) *(model-inferred)* [where question is protest]; `p_sa_owed_too` (yesh in `seize_owed_too`, per own words, maskana) [where own_claim is yes]; `p_sa_protest_convert` (ein in `convert_protests`, per own words, maskana) [where question is protest]; `p_sa_protest_gift` (safek in `gift_silent_protest`, per own words, maskana) [where question is protest]; `p_sa_quarrel` (ein in `get_quarrel`, per own words, maskana) [where benefit is loss]; `p_sa_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes]; `p_sa_slave_writ` (yesh in `slave_writ`, per own words, maskana) [where benefit is benefit]; `p_sa_wife` (ein in `wife_get`, per own words, maskana) [where benefit is loss].

Sources: Shulchan Arukh, Choshen Mishpat 359:2; Shulchan Arukh, Yoreh De'ah 328:3; Shulchan Arukh, Yoreh De'ah 268:7; Shulchan Arukh, Orach Chayim 392:8; Shulchan Arukh, Choshen Mishpat 269:1; Shulchan Arukh, Choshen Mishpat 243:14; Shulchan Arukh, Choshen Mishpat 243:1; Shulchan Arukh, Even HaEzer 145:10; Shulchan Arukh, Choshen Mishpat 243:18; Shulchan Arukh, Choshen Mishpat 235:7; Shulchan Arukh, Choshen Mishpat 289:1; Shulchan Arukh, Choshen Mishpat 105:2; Shulchan Arukh, Yoreh De'ah 268:8; Shulchan Arukh, Choshen Mishpat 245:11; Shulchan Arukh, Even HaEzer 140:5; Shulchan Arukh, Choshen Mishpat 105:1; Shulchan Arukh, Yoreh De'ah 267:41.

### Shulchan Arukh (R. Yosef Karo), as Beit Yosef (R. Yosef Karo) reads it

Frame `shulchan_arukh/beit_yosef`. 20 rows count, 108 clashing pairs. Features named in its rows' conditions: `question`, `recipient`, `benefit`, `others_lose`, `own_claim`.
Under those features: fits if filled: `betroth_for_him.others_lose` = no, `better_goods.recipient` = minor, `challah_maid.others_lose` = yes, `eruv_courtyards.others_lose` = no, `find_for_another.benefit` = mixed, `get_levir.others_lose` = no, `gift_conferred.others_lose` = no, `seize_owed_too.benefit` = in_doubt.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, benefit, others_lose}: fits if filled (15 values): `betroth_for_him.others_lose` = no, `better_goods.others_lose` = no, `challah_maid.others_lose` = yes, `convert_protests.others_lose` = yes, `eruv_courtyards.others_lose` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `gift_conferred.others_lose` = no, `gift_silent_protest.others_lose` = no, `minor_convert.others_lose` = no, `minor_gift.others_lose` = no, `seize_harms_others.benefit` = benefit, `seize_owed_too.benefit` = mixed, `slave_writ.others_lose` = no, `unsound_mind.others_lose` = no
- {question, benefit, own_claim}: fits if filled (15 values): `betroth_for_him.own_claim` = no, `better_goods.own_claim` = no, `challah_maid.own_claim` = yes, `convert_protests.own_claim` = yes, `eruv_courtyards.own_claim` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `gift_conferred.own_claim` = no, `gift_silent_protest.own_claim` = no, `minor_convert.own_claim` = no, `minor_gift.own_claim` = no, `seize_harms_others.benefit` = loss, `seize_owed_too.benefit` = mixed, `slave_writ.own_claim` = no, `unsound_mind.own_claim` = no
- {others_lose, own_claim}: fits if filled (23 values): `betroth_for_him.own_claim` = yes, `better_goods.own_claim` = yes, `challah_maid.others_lose` = yes, `challah_maid.own_claim` = no, `convert_protests.others_lose` = yes, `convert_protests.own_claim` = no, `eruv_courtyards.own_claim` = yes, `gentile_acquire.others_lose` = yes, `gentile_acquire.own_claim` = no, `get_levir.others_lose` = no, `get_levir.own_claim` = no, `get_quarrel.others_lose` = yes, `get_quarrel.own_claim` = no, `gift_conferred.own_claim` = yes, `gift_silent_protest.others_lose` = no, `gift_silent_protest.own_claim` = no, `minor_convert.own_claim` = yes, `minor_gift.own_claim` = yes, `orphans_protest.own_claim` = yes, `slave_writ.own_claim` = yes, `unsound_mind.own_claim` = yes, `wife_get.others_lose` = yes, `wife_get.own_claim` = no
- {question, matter, benefit}: fits if filled (4 values): `find_for_another.benefit` = benefit, `gentile_acquire.benefit` = in_doubt, `seize_harms_others.benefit` = in_doubt, `seize_owed_too.benefit` = benefit
- {question, source, benefit}: fits if filled (8 values): `betroth_for_him.source` = from_another, `better_goods.source` = from_another, `convert_protests.source` = from_his_own, `find_for_another.benefit` = benefit, `gentile_acquire.benefit` = loss, `minor_convert.source` = from_another, `seize_harms_others.benefit` = loss, `seize_owed_too.benefit` = benefit
- {question, matter, own_claim}: fits if filled (10 values): `better_goods.own_claim` = yes, `gentile_acquire.own_claim` = no, `get_levir.own_claim` = yes, `get_quarrel.own_claim` = no, `gift_conferred.own_claim` = yes, `gift_silent_protest.own_claim` = no, `minor_gift.own_claim` = yes, `orphans_protest.own_claim` = yes, `unsound_mind.own_claim` = yes, `wife_get.own_claim` = no
- {matter, benefit, own_claim}: fits if filled (10 values): `better_goods.own_claim` = yes, `convert_protests.own_claim` = yes, `gentile_acquire.benefit` = in_doubt, `gentile_acquire.own_claim` = no, `gift_conferred.own_claim` = yes, `gift_silent_protest.own_claim` = no, `minor_convert.own_claim` = no, `minor_gift.own_claim` = yes, `seize_harms_others.benefit` = in_doubt, `unsound_mind.own_claim` = yes
- {matter, benefit, others_lose}: fits if filled (11 values): `better_goods.others_lose` = no, `convert_protests.others_lose` = yes, `find_for_another.benefit` = loss, `gentile_acquire.benefit` = in_doubt, `gift_conferred.others_lose` = no, `gift_silent_protest.others_lose` = yes, `minor_convert.others_lose` = no, `minor_gift.others_lose` = no, `seize_harms_others.benefit` = in_doubt, `seize_owed_too.benefit` = loss, `unsound_mind.others_lose` = no
- {source, benefit, others_lose}: fits if filled (16 values): `betroth_for_him.others_lose` = no, `better_goods.others_lose` = no, `challah_maid.others_lose` = yes, `convert_protests.others_lose` = yes, `convert_protests.source` = from_his_own, `eruv_courtyards.others_lose` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `gift_conferred.others_lose` = no, `gift_silent_protest.others_lose` = yes, `minor_convert.others_lose` = no, `minor_gift.others_lose` = no, `seize_harms_others.benefit` = loss, `seize_owed_too.benefit` = mixed, `slave_writ.others_lose` = no, `unsound_mind.others_lose` = no
- {source, benefit, own_claim}: fits if filled (16 values): `betroth_for_him.own_claim` = no, `better_goods.own_claim` = no, `challah_maid.own_claim` = yes, `convert_protests.own_claim` = yes, `convert_protests.source` = from_his_own, `eruv_courtyards.own_claim` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `gift_conferred.own_claim` = no, `gift_silent_protest.own_claim` = yes, `minor_convert.own_claim` = no, `minor_gift.own_claim` = no, `seize_harms_others.benefit` = loss, `seize_owed_too.benefit` = mixed, `slave_writ.own_claim` = no, `unsound_mind.own_claim` = no

Rows: `p_sa_betroth` (yesh in `betroth_for_him`, per Beit Yosef (R. Yosef Karo), maskana) [where benefit is benefit]; `p_sa_better` (yesh in `better_goods`, per own words, maskana) [where benefit is benefit]; `p_sa_challah` (ein in `challah_maid`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'without the leave of the dough's owner']; `p_sa_convert` (yesh in `minor_convert`, per own words, maskana) [where benefit is benefit]; `p_sa_eruv` (yesh in `eruv_courtyards`, per own words, maskana) [where benefit is benefit]; `p_sa_find` (yesh in `find_for_another`, per own words, maskana) *(model-inferred)*; `p_sa_gentile_acquire` (ein in `gentile_acquire`, per own words, maskana) [where recipient is gentile]; `p_sa_gift` (yesh in `gift_conferred`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'unless he refuses it when he hears']; `p_sa_levir` (safek in `get_levir`, per own words, maskana) [where benefit is in_doubt]; `p_sa_minor` (yesh in `minor_gift`, per own words, maskana); `p_sa_minor_land` (yesh in `minor_gift`, per own words, maskana) [plain-text condition, not read: 'also when he pays for what he gets']; `p_sa_orphans` (yesh in `orphans_protest`, per own words, maskana) *(model-inferred)* [where question is protest]; `p_sa_owed_too` (yesh in `seize_owed_too`, per own words, maskana) [where own_claim is yes]; `p_sa_protest_convert` (ein in `convert_protests`, per own words, maskana) [where question is protest]; `p_sa_protest_gift` (safek in `gift_silent_protest`, per own words, maskana) [where question is protest]; `p_sa_quarrel` (ein in `get_quarrel`, per own words, maskana) [where benefit is loss]; `p_sa_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes]; `p_sa_slave_writ` (yesh in `slave_writ`, per own words, maskana) [where benefit is benefit]; `p_sa_unsound` (yesh in `unsound_mind`, per Beit Yosef (R. Yosef Karo), maskana); `p_sa_wife` (ein in `wife_get`, per own words, maskana) [where benefit is loss].

Sources: Shulchan Arukh, Even HaEzer 35:4; Beit Yosef, Even HaEzer 35:6:1; Shulchan Arukh, Choshen Mishpat 359:2; Shulchan Arukh, Yoreh De'ah 328:3; Shulchan Arukh, Yoreh De'ah 268:7; Shulchan Arukh, Orach Chayim 392:8; Shulchan Arukh, Choshen Mishpat 269:1; Shulchan Arukh, Choshen Mishpat 243:14; Shulchan Arukh, Choshen Mishpat 243:1; Shulchan Arukh, Even HaEzer 145:10; Shulchan Arukh, Choshen Mishpat 243:18; Shulchan Arukh, Choshen Mishpat 235:7; Shulchan Arukh, Choshen Mishpat 289:1; Shulchan Arukh, Choshen Mishpat 105:2; Shulchan Arukh, Yoreh De'ah 268:8; Shulchan Arukh, Choshen Mishpat 245:11; Shulchan Arukh, Even HaEzer 140:5; Shulchan Arukh, Choshen Mishpat 105:1; Shulchan Arukh, Yoreh De'ah 267:41; Shulchan Arukh, Choshen Mishpat 243:16; Ketzot HaChoshen on Shulchan Arukh, Choshen Mishpat 243:6:1.

### Shulchan Arukh (R. Yosef Karo), as Mishnah Berurah (R. Yisrael Meir Kagan) reads it

Frame `shulchan_arukh/mishnah_berurah`. 20 rows count, 126 clashing pairs. Features named in its rows' conditions: `question`, `recipient`, `benefit`, `others_lose`, `own_claim`.
Under those features: fits if filled: `better_goods.recipient` = minor, `challah_maid.others_lose` = yes, `eruv_courtyards.others_lose` = no, `eruv_two_alleys.others_lose` = no, `find_for_another.benefit` = mixed, `get_levir.others_lose` = yes, `gift_conferred.others_lose` = no, `seize_harms_others.benefit` = benefit, `seize_owed_too.benefit` = mixed.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, benefit, others_lose}: fits if filled (15 values): `better_goods.others_lose` = no, `challah_maid.others_lose` = yes, `convert_protests.others_lose` = yes, `eruv_courtyards.others_lose` = no, `eruv_two_alleys.others_lose` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `get_levir.others_lose` = yes, `gift_conferred.others_lose` = no, `gift_silent_protest.others_lose` = no, `minor_convert.others_lose` = no, `minor_gift.others_lose` = no, `seize_harms_others.benefit` = benefit, `seize_owed_too.benefit` = mixed, `slave_writ.others_lose` = no
- {question, benefit, own_claim}: fits if filled (15 values): `better_goods.own_claim` = no, `challah_maid.own_claim` = yes, `convert_protests.own_claim` = yes, `eruv_courtyards.own_claim` = no, `eruv_two_alleys.own_claim` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `get_levir.own_claim` = yes, `gift_conferred.own_claim` = no, `gift_silent_protest.own_claim` = no, `minor_convert.own_claim` = no, `minor_gift.own_claim` = no, `seize_harms_others.benefit` = in_doubt, `seize_owed_too.benefit` = mixed, `slave_writ.own_claim` = no
- {benefit, others_lose, own_claim}: fits if filled (18 values): `better_goods.others_lose` = no, `challah_maid.others_lose` = yes, `challah_maid.own_claim` = yes, `convert_protests.others_lose` = yes, `convert_protests.own_claim` = yes, `eruv_courtyards.others_lose` = no, `eruv_two_alleys.others_lose` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `get_levir.others_lose` = yes, `gift_conferred.others_lose` = no, `gift_silent_protest.others_lose` = yes, `gift_silent_protest.own_claim` = no, `minor_convert.others_lose` = no, `minor_gift.others_lose` = no, `seize_harms_others.benefit` = loss, `seize_owed_too.benefit` = mixed, `slave_writ.others_lose` = no
- {question, matter, benefit}: fits if filled (4 values): `find_for_another.benefit` = benefit, `gentile_acquire.benefit` = in_doubt, `seize_harms_others.benefit` = in_doubt, `seize_owed_too.benefit` = benefit
- {matter, benefit, own_claim}: fits if filled (9 values): `better_goods.own_claim` = yes, `convert_protests.own_claim` = yes, `gentile_acquire.benefit` = in_doubt, `gentile_acquire.own_claim` = no, `gift_conferred.own_claim` = yes, `gift_silent_protest.own_claim` = no, `minor_convert.own_claim` = no, `minor_gift.own_claim` = yes, `seize_harms_others.benefit` = in_doubt
- {matter, benefit, others_lose}: fits if filled (10 values): `better_goods.others_lose` = no, `convert_protests.others_lose` = yes, `find_for_another.benefit` = loss, `gentile_acquire.benefit` = in_doubt, `gift_conferred.others_lose` = no, `gift_silent_protest.others_lose` = yes, `minor_convert.others_lose` = no, `minor_gift.others_lose` = no, `seize_harms_others.benefit` = in_doubt, `seize_owed_too.benefit` = loss
- {source, benefit, others_lose}: fits if filled (16 values): `better_goods.others_lose` = no, `better_goods.source` = from_another, `convert_protests.source` = from_his_own, `eruv_courtyards.others_lose` = no, `eruv_two_alleys.others_lose` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `get_levir.others_lose` = yes, `gift_conferred.others_lose` = no, `gift_silent_protest.others_lose` = yes, `minor_convert.others_lose` = no, `minor_convert.source` = from_another, `minor_gift.others_lose` = no, `seize_harms_others.benefit` = loss, `seize_owed_too.benefit` = mixed, `slave_writ.others_lose` = no
- {source, benefit, own_claim}: fits if filled (16 values): `better_goods.own_claim` = no, `better_goods.source` = from_another, `convert_protests.source` = from_his_own, `eruv_courtyards.own_claim` = no, `eruv_two_alleys.own_claim` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `get_levir.own_claim` = yes, `gift_conferred.own_claim` = no, `gift_silent_protest.own_claim` = yes, `minor_convert.own_claim` = no, `minor_convert.source` = from_another, `minor_gift.own_claim` = no, `seize_harms_others.benefit` = in_doubt, `seize_owed_too.benefit` = mixed, `slave_writ.own_claim` = no

Rows: `p_sa_alleys` (split in `eruv_two_alleys`, per Mishnah Berurah (R. Yisrael Meir Kagan), maskana) [yesh where benefit is benefit; ein where benefit is in_doubt]; `p_sa_better` (yesh in `better_goods`, per own words, maskana) [where benefit is benefit]; `p_sa_challah` (ein in `challah_maid`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'without the leave of the dough's owner']; `p_sa_convert` (yesh in `minor_convert`, per own words, maskana) [where benefit is benefit]; `p_sa_eruv` (yesh in `eruv_courtyards`, per own words, maskana) [where benefit is benefit]; `p_sa_find` (yesh in `find_for_another`, per own words, maskana) *(model-inferred)*; `p_sa_gentile_acquire` (ein in `gentile_acquire`, per own words, maskana) [where recipient is gentile]; `p_sa_gift` (yesh in `gift_conferred`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'unless he refuses it when he hears']; `p_sa_levir` (safek in `get_levir`, per own words, maskana) [where benefit is in_doubt]; `p_sa_minor` (yesh in `minor_gift`, per own words, maskana); `p_sa_minor_land` (yesh in `minor_gift`, per own words, maskana) [plain-text condition, not read: 'also when he pays for what he gets']; `p_sa_orphans` (yesh in `orphans_protest`, per own words, maskana) *(model-inferred)* [where question is protest]; `p_sa_owed_too` (yesh in `seize_owed_too`, per own words, maskana) [where own_claim is yes]; `p_sa_protest_convert` (ein in `convert_protests`, per own words, maskana) [where question is protest]; `p_sa_protest_gift` (safek in `gift_silent_protest`, per own words, maskana) [where question is protest]; `p_sa_quarrel` (ein in `get_quarrel`, per own words, maskana) [where benefit is loss]; `p_sa_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes]; `p_sa_slave_writ` (yesh in `slave_writ`, per own words, maskana) [where benefit is benefit]; `p_sa_techumin` (ein in `eruv_techumin`, per Mishnah Berurah (R. Yisrael Meir Kagan), maskana) [where benefit is loss]; `p_sa_wife` (ein in `wife_get`, per own words, maskana) [where benefit is loss].

Sources: Shulchan Arukh, Orach Chayim 367:1; Mishnah Berurah 367:10; Shulchan Arukh, Choshen Mishpat 359:2; Shulchan Arukh, Yoreh De'ah 328:3; Shulchan Arukh, Yoreh De'ah 268:7; Shulchan Arukh, Orach Chayim 392:8; Shulchan Arukh, Choshen Mishpat 269:1; Shulchan Arukh, Choshen Mishpat 243:14; Shulchan Arukh, Choshen Mishpat 243:1; Shulchan Arukh, Even HaEzer 145:10; Shulchan Arukh, Choshen Mishpat 243:18; Shulchan Arukh, Choshen Mishpat 235:7; Shulchan Arukh, Choshen Mishpat 289:1; Shulchan Arukh, Choshen Mishpat 105:2; Shulchan Arukh, Yoreh De'ah 268:8; Shulchan Arukh, Choshen Mishpat 245:11; Shulchan Arukh, Even HaEzer 140:5; Shulchan Arukh, Choshen Mishpat 105:1; Shulchan Arukh, Yoreh De'ah 267:41; Shulchan Arukh, Orach Chayim 414:1; Mishnah Berurah 414:1.

### Shulchan Arukh (R. Yosef Karo), as Sma (Me'irat Einayim) reads it

Frame `shulchan_arukh/sma`. 19 rows count, 100 clashing pairs. Features named in its rows' conditions: `question`, `recipient`, `benefit`, `others_lose`, `own_claim`.
Under those features: fits if filled: `better_goods.recipient` = minor, `challah_maid.others_lose` = yes, `eruv_courtyards.others_lose` = no, `find_for_another.benefit` = mixed, `get_levir.others_lose` = no, `gift_conferred.others_lose` = no, `seize_no_others.benefit` = benefit, `seize_owed_too.benefit` = in_doubt.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, benefit, others_lose}: fits if filled (14 values): `better_goods.others_lose` = no, `challah_maid.others_lose` = yes, `convert_protests.others_lose` = yes, `eruv_courtyards.others_lose` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `gift_conferred.others_lose` = no, `gift_silent_protest.others_lose` = no, `minor_convert.others_lose` = no, `minor_gift.others_lose` = no, `seize_harms_others.benefit` = benefit, `seize_no_others.benefit` = benefit, `seize_owed_too.benefit` = mixed, `slave_writ.others_lose` = no
- {question, benefit, own_claim}: fits if filled (14 values): `better_goods.own_claim` = no, `challah_maid.own_claim` = yes, `convert_protests.own_claim` = yes, `eruv_courtyards.own_claim` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `gift_conferred.own_claim` = no, `gift_silent_protest.own_claim` = no, `minor_convert.own_claim` = no, `minor_gift.own_claim` = no, `seize_harms_others.benefit` = loss, `seize_no_others.benefit` = mixed, `seize_owed_too.benefit` = mixed, `slave_writ.own_claim` = no
- {others_lose, own_claim}: fits if filled (22 values): `better_goods.own_claim` = yes, `challah_maid.others_lose` = yes, `challah_maid.own_claim` = no, `convert_protests.others_lose` = yes, `convert_protests.own_claim` = no, `eruv_courtyards.own_claim` = yes, `gentile_acquire.others_lose` = yes, `gentile_acquire.own_claim` = no, `get_levir.others_lose` = no, `get_levir.own_claim` = no, `get_quarrel.others_lose` = yes, `get_quarrel.own_claim` = no, `gift_conferred.own_claim` = yes, `gift_silent_protest.others_lose` = no, `gift_silent_protest.own_claim` = no, `minor_convert.own_claim` = yes, `minor_gift.own_claim` = yes, `orphans_protest.own_claim` = yes, `seize_no_others.own_claim` = yes, `slave_writ.own_claim` = yes, `wife_get.others_lose` = yes, `wife_get.own_claim` = no
- {question, matter, benefit}: fits if filled (5 values): `find_for_another.benefit` = benefit, `gentile_acquire.benefit` = in_doubt, `seize_harms_others.benefit` = in_doubt, `seize_no_others.benefit` = benefit, `seize_owed_too.benefit` = benefit
- {question, source, benefit}: fits if filled (8 values): `better_goods.source` = from_another, `convert_protests.source` = from_his_own, `find_for_another.benefit` = benefit, `gentile_acquire.benefit` = loss, `minor_convert.source` = from_another, `seize_harms_others.benefit` = loss, `seize_no_others.benefit` = benefit, `seize_owed_too.benefit` = benefit
- {question, matter, own_claim}: fits if filled (10 values): `better_goods.own_claim` = yes, `gentile_acquire.own_claim` = no, `get_levir.own_claim` = yes, `get_quarrel.own_claim` = no, `gift_conferred.own_claim` = yes, `gift_silent_protest.own_claim` = no, `minor_gift.own_claim` = yes, `orphans_protest.own_claim` = yes, `seize_no_others.own_claim` = yes, `wife_get.own_claim` = no
- {matter, benefit, own_claim}: fits if filled (10 values): `better_goods.own_claim` = yes, `convert_protests.own_claim` = yes, `gentile_acquire.benefit` = in_doubt, `gentile_acquire.own_claim` = no, `gift_conferred.own_claim` = yes, `gift_silent_protest.own_claim` = no, `minor_convert.own_claim` = no, `minor_gift.own_claim` = yes, `seize_harms_others.benefit` = in_doubt, `seize_no_others.benefit` = loss
- {matter, benefit, others_lose}: fits if filled (11 values): `better_goods.others_lose` = no, `convert_protests.others_lose` = yes, `find_for_another.benefit` = loss, `gentile_acquire.benefit` = in_doubt, `gift_conferred.others_lose` = no, `gift_silent_protest.others_lose` = yes, `minor_convert.others_lose` = no, `minor_gift.others_lose` = no, `seize_harms_others.benefit` = in_doubt, `seize_no_others.benefit` = benefit, `seize_owed_too.benefit` = loss
- {source, benefit, others_lose}: fits if filled (15 values): `better_goods.others_lose` = no, `better_goods.source` = from_another, `convert_protests.source` = from_his_own, `eruv_courtyards.others_lose` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `gift_conferred.others_lose` = no, `gift_silent_protest.others_lose` = yes, `minor_convert.others_lose` = no, `minor_convert.source` = from_another, `minor_gift.others_lose` = no, `seize_harms_others.benefit` = loss, `seize_no_others.benefit` = benefit, `seize_owed_too.benefit` = mixed, `slave_writ.others_lose` = no
- {source, benefit, own_claim}: fits if filled (15 values): `better_goods.own_claim` = no, `better_goods.source` = from_another, `convert_protests.source` = from_his_own, `eruv_courtyards.own_claim` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `gift_conferred.own_claim` = no, `gift_silent_protest.own_claim` = yes, `minor_convert.own_claim` = no, `minor_convert.source` = from_another, `minor_gift.own_claim` = no, `seize_harms_others.benefit` = loss, `seize_no_others.benefit` = mixed, `seize_owed_too.benefit` = mixed, `slave_writ.own_claim` = no

Rows: `p_sa_better` (yesh in `better_goods`, per own words, maskana) [where benefit is benefit]; `p_sa_challah` (ein in `challah_maid`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'without the leave of the dough's owner']; `p_sa_convert` (yesh in `minor_convert`, per own words, maskana) [where benefit is benefit]; `p_sa_eruv` (yesh in `eruv_courtyards`, per own words, maskana) [where benefit is benefit]; `p_sa_find` (yesh in `find_for_another`, per own words, maskana) *(model-inferred)*; `p_sa_gentile_acquire` (ein in `gentile_acquire`, per own words, maskana) [where recipient is gentile]; `p_sa_gift` (yesh in `gift_conferred`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'unless he refuses it when he hears']; `p_sa_levir` (safek in `get_levir`, per own words, maskana) [where benefit is in_doubt]; `p_sa_minor` (yesh in `minor_gift`, per own words, maskana); `p_sa_minor_land` (yesh in `minor_gift`, per own words, maskana) [plain-text condition, not read: 'also when he pays for what he gets']; `p_sa_orphans` (yesh in `orphans_protest`, per own words, maskana) *(model-inferred)* [where question is protest]; `p_sa_owed_too` (yesh in `seize_owed_too`, per own words, maskana) [where own_claim is yes]; `p_sa_protest_convert` (ein in `convert_protests`, per own words, maskana) [where question is protest]; `p_sa_protest_gift` (safek in `gift_silent_protest`, per own words, maskana) [where question is protest]; `p_sa_quarrel` (ein in `get_quarrel`, per own words, maskana) [where benefit is loss]; `p_sa_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes]; `p_sa_seize_free` (yesh in `seize_no_others`, per Sma (Me'irat Einayim), maskana) [where others_lose is no]; `p_sa_slave_writ` (yesh in `slave_writ`, per own words, maskana) [where benefit is benefit]; `p_sa_wife` (ein in `wife_get`, per own words, maskana) [where benefit is loss].

Sources: Shulchan Arukh, Choshen Mishpat 359:2; Shulchan Arukh, Yoreh De'ah 328:3; Shulchan Arukh, Yoreh De'ah 268:7; Shulchan Arukh, Orach Chayim 392:8; Shulchan Arukh, Choshen Mishpat 269:1; Shulchan Arukh, Choshen Mishpat 243:14; Shulchan Arukh, Choshen Mishpat 243:1; Shulchan Arukh, Even HaEzer 145:10; Shulchan Arukh, Choshen Mishpat 243:18; Shulchan Arukh, Choshen Mishpat 235:7; Shulchan Arukh, Choshen Mishpat 289:1; Shulchan Arukh, Choshen Mishpat 105:2; Shulchan Arukh, Yoreh De'ah 268:8; Shulchan Arukh, Choshen Mishpat 245:11; Shulchan Arukh, Even HaEzer 140:5; Shulchan Arukh, Choshen Mishpat 105:1; Shulchan Arukh, Choshen Mishpat 105:4; Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 105:1; Shulchan Arukh, Yoreh De'ah 267:41.

### Shulchan Arukh (R. Yosef Karo), as Taz (Turei Zahav, R. David HaLevi Segal) reads it

Frame `shulchan_arukh/turei_zahav`. 19 rows count, 100 clashing pairs. Features named in its rows' conditions: `question`, `recipient`, `benefit`, `others_lose`, `own_claim`.
Under those features: fits if filled: `better_goods.recipient` = minor, `challah_maid.others_lose` = yes, `eruv_courtyards.others_lose` = no, `find_for_another.benefit` = mixed, `gift_conferred.others_lose` = no, `seize_harms_others.benefit` = benefit, `seize_owed_too.benefit` = mixed, `teruma_own_for_other.benefit` = mixed.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, benefit, others_lose}: fits if filled (14 values): `better_goods.others_lose` = no, `challah_maid.others_lose` = yes, `convert_protests.others_lose` = yes, `eruv_courtyards.others_lose` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `gift_conferred.others_lose` = no, `gift_silent_protest.others_lose` = no, `minor_convert.others_lose` = no, `minor_gift.others_lose` = no, `seize_harms_others.benefit` = benefit, `seize_owed_too.benefit` = mixed, `slave_writ.others_lose` = no, `teruma_own_for_other.benefit` = mixed
- {question, benefit, own_claim}: fits if filled (14 values): `better_goods.own_claim` = no, `challah_maid.own_claim` = yes, `convert_protests.own_claim` = yes, `eruv_courtyards.own_claim` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `gift_conferred.own_claim` = no, `gift_silent_protest.own_claim` = no, `minor_convert.own_claim` = no, `minor_gift.own_claim` = no, `seize_harms_others.benefit` = loss, `seize_owed_too.benefit` = mixed, `slave_writ.own_claim` = no, `teruma_own_for_other.benefit` = mixed
- {others_lose, own_claim}: fits if filled (22 values): `better_goods.own_claim` = yes, `challah_maid.others_lose` = yes, `challah_maid.own_claim` = no, `convert_protests.others_lose` = yes, `convert_protests.own_claim` = no, `eruv_courtyards.own_claim` = yes, `gentile_acquire.others_lose` = yes, `gentile_acquire.own_claim` = no, `get_levir.others_lose` = no, `get_levir.own_claim` = no, `get_quarrel.others_lose` = yes, `get_quarrel.own_claim` = no, `gift_conferred.own_claim` = yes, `gift_silent_protest.others_lose` = no, `gift_silent_protest.own_claim` = no, `minor_convert.own_claim` = yes, `minor_gift.own_claim` = yes, `orphans_protest.own_claim` = yes, `slave_writ.own_claim` = yes, `teruma_own_for_other.own_claim` = yes, `wife_get.others_lose` = yes, `wife_get.own_claim` = no
- {question, matter, benefit}: fits if filled (5 values): `find_for_another.benefit` = benefit, `gentile_acquire.benefit` = in_doubt, `seize_harms_others.benefit` = in_doubt, `seize_owed_too.benefit` = benefit, `teruma_own_for_other.benefit` = in_doubt
- {question, source, benefit}: fits if filled (8 values): `better_goods.source` = from_another, `convert_protests.source` = from_his_own, `find_for_another.benefit` = benefit, `gentile_acquire.benefit` = loss, `minor_convert.source` = from_another, `seize_harms_others.benefit` = loss, `seize_owed_too.benefit` = benefit, `teruma_own_for_other.benefit` = benefit
- {matter, benefit, own_claim}: fits if filled (10 values): `better_goods.own_claim` = yes, `convert_protests.own_claim` = yes, `gentile_acquire.benefit` = in_doubt, `gentile_acquire.own_claim` = no, `gift_conferred.own_claim` = yes, `gift_silent_protest.own_claim` = no, `minor_convert.own_claim` = no, `minor_gift.own_claim` = yes, `seize_harms_others.benefit` = in_doubt, `teruma_own_for_other.benefit` = in_doubt
- {question, matter, own_claim}: fits if filled (11 values): `better_goods.own_claim` = yes, `challah_maid.own_claim` = yes, `gentile_acquire.own_claim` = no, `get_levir.own_claim` = yes, `get_quarrel.own_claim` = no, `gift_conferred.own_claim` = yes, `gift_silent_protest.own_claim` = no, `minor_gift.own_claim` = yes, `orphans_protest.own_claim` = yes, `teruma_own_for_other.own_claim` = no, `wife_get.own_claim` = no
- {matter, benefit, others_lose}: fits if filled (11 values): `better_goods.others_lose` = no, `convert_protests.others_lose` = yes, `find_for_another.benefit` = loss, `gentile_acquire.benefit` = in_doubt, `gift_conferred.others_lose` = no, `gift_silent_protest.others_lose` = yes, `minor_convert.others_lose` = no, `minor_gift.others_lose` = no, `seize_harms_others.benefit` = in_doubt, `seize_owed_too.benefit` = loss, `teruma_own_for_other.benefit` = in_doubt
- {source, benefit, others_lose}: fits if filled (15 values): `better_goods.others_lose` = no, `better_goods.source` = from_another, `convert_protests.source` = from_his_own, `eruv_courtyards.others_lose` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `gift_conferred.others_lose` = no, `gift_silent_protest.others_lose` = yes, `minor_convert.others_lose` = no, `minor_convert.source` = from_another, `minor_gift.others_lose` = no, `seize_harms_others.benefit` = loss, `seize_owed_too.benefit` = mixed, `slave_writ.others_lose` = no, `teruma_own_for_other.benefit` = mixed
- {source, benefit, own_claim}: fits if filled (15 values): `better_goods.own_claim` = no, `better_goods.source` = from_another, `convert_protests.source` = from_his_own, `eruv_courtyards.own_claim` = no, `find_for_another.benefit` = mixed, `gentile_acquire.benefit` = loss, `gift_conferred.own_claim` = no, `gift_silent_protest.own_claim` = yes, `minor_convert.own_claim` = no, `minor_convert.source` = from_another, `minor_gift.own_claim` = no, `seize_harms_others.benefit` = loss, `seize_owed_too.benefit` = mixed, `slave_writ.own_claim` = no, `teruma_own_for_other.benefit` = mixed

Rows: `p_sa_better` (yesh in `better_goods`, per own words, maskana) [where benefit is benefit]; `p_sa_challah` (ein in `challah_maid`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'without the leave of the dough's owner']; `p_sa_convert` (yesh in `minor_convert`, per own words, maskana) [where benefit is benefit]; `p_sa_eruv` (yesh in `eruv_courtyards`, per own words, maskana) [where benefit is benefit]; `p_sa_find` (yesh in `find_for_another`, per own words, maskana) *(model-inferred)*; `p_sa_gentile_acquire` (ein in `gentile_acquire`, per own words, maskana) [where recipient is gentile]; `p_sa_gift` (yesh in `gift_conferred`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'unless he refuses it when he hears']; `p_sa_levir` (safek in `get_levir`, per own words, maskana) [where benefit is in_doubt]; `p_sa_minor` (yesh in `minor_gift`, per own words, maskana); `p_sa_minor_land` (yesh in `minor_gift`, per own words, maskana) [plain-text condition, not read: 'also when he pays for what he gets']; `p_sa_orphans` (yesh in `orphans_protest`, per own words, maskana) *(model-inferred)* [where question is protest]; `p_sa_owed_too` (yesh in `seize_owed_too`, per own words, maskana) [where own_claim is yes]; `p_sa_protest_convert` (ein in `convert_protests`, per own words, maskana) [where question is protest]; `p_sa_protest_gift` (safek in `gift_silent_protest`, per own words, maskana) [where question is protest]; `p_sa_quarrel` (ein in `get_quarrel`, per own words, maskana) [where benefit is loss]; `p_sa_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes]; `p_sa_slave_writ` (yesh in `slave_writ`, per own words, maskana) [where benefit is benefit]; `p_sa_teruma_own` (yesh in `teruma_own_for_other`, per Taz (Turei Zahav, R. David HaLevi Segal), maskana); `p_sa_wife` (ein in `wife_get`, per own words, maskana) [where benefit is loss].

Sources: Shulchan Arukh, Choshen Mishpat 359:2; Shulchan Arukh, Yoreh De'ah 328:3; Shulchan Arukh, Yoreh De'ah 268:7; Shulchan Arukh, Orach Chayim 392:8; Shulchan Arukh, Choshen Mishpat 269:1; Shulchan Arukh, Choshen Mishpat 243:14; Shulchan Arukh, Choshen Mishpat 243:1; Shulchan Arukh, Even HaEzer 145:10; Shulchan Arukh, Choshen Mishpat 243:18; Shulchan Arukh, Choshen Mishpat 235:7; Shulchan Arukh, Choshen Mishpat 289:1; Shulchan Arukh, Choshen Mishpat 105:2; Shulchan Arukh, Yoreh De'ah 268:8; Shulchan Arukh, Choshen Mishpat 245:11; Shulchan Arukh, Even HaEzer 140:5; Shulchan Arukh, Choshen Mishpat 105:1; Shulchan Arukh, Yoreh De'ah 267:41; Shulchan Arukh, Yoreh De'ah 331:30; Turei Zahav on Shulchan Arukh, Yoreh De'ah 305:11.

### Shach (R. Shabtai HaKohen), plain reading

Frame `siftei_kohen/plain`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: `question`, `benefit`, `others_lose`.
Under those features: fits if filled: `seize_harms_others.benefit` = in_doubt.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {benefit}: fits if filled (2 values): `minor_torah_law.benefit` = benefit, `seize_harms_others.benefit` = in_doubt
- {others_lose}: fits if filled (4 values): `better_goods.others_lose` = no, `firstborn_no_father.others_lose` = no, `minor_convert.others_lose` = no, `minor_torah_law.others_lose` = no
- {recipient}: fits if filled (1 value): `better_goods.recipient` = gentile
- {question, source}: fits if filled (3 values): `better_goods.source` = from_his_own, `firstborn_no_father.source` = from_his_own, `minor_convert.source` = from_his_own
- {own_claim}: fits if filled (4 values): `better_goods.own_claim` = yes, `firstborn_no_father.own_claim` = yes, `minor_convert.own_claim` = yes, `minor_torah_law.own_claim` = yes

Rows: `p_shakh_better` (yesh in `better_goods`, per own words, maskana) [where benefit is benefit]; `p_shakh_convert` (yesh in `minor_convert`, per own words, maskana) [where benefit is benefit]; `p_shakh_firstborn` (yesh in `firstborn_no_father`, per own words, maskana) [where benefit is mixed]; `p_shakh_minor_law` (yesh in `minor_torah_law`, per own words, maskana) [where question is by_torah_law]; `p_shakh_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes].

Sources: Siftei Kohen on Shulchan Arukh, Choshen Mishpat 359:4:1; Nekudot HaKesef on Shulchan Arukh, Yoreh De'ah 305:1; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 105:1:1.

### Tosafot, plain reading

Frame `tosafot/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `benefit`, `others_lose`.
Under those features: fits if filled: `seize_harms_others.benefit` = in_doubt.
Plain-text splits it cannot place: `p_tosafot_guardian`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {benefit}: fits if filled (1 value): `seize_harms_others.benefit` = in_doubt
- {others_lose}: fits if filled (2 values): `gift_conferred.others_lose` = no, `minor_convert.others_lose` = no
- {own_claim}: fits if filled (2 values): `gift_conferred.own_claim` = yes, `minor_convert.own_claim` = yes

Rows: `p_tosafot_convert` (yesh in `minor_convert`, per own words, maskana) [where benefit is benefit]; `p_tosafot_gift` (yesh in `gift_conferred`, per own words, maskana) [where benefit is benefit]; `p_tosafot_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes].

Sources: Tosafot on Ketubot 11a:3:1; Tosafot on Gittin 11b:12:1; Tosafot on Nedarim 36b:1:2; Tosafot on Ketubot 84b:12:1.

### Tosafot, as Rashba (R. Shlomo b. Aderet) reads it

Frame `tosafot/rashba`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `question`, `benefit`, `others_lose`.
Under those features: fits if filled: `seize_harms_others.benefit` = in_doubt.
Plain-text splits it cannot place: `p_tosafot_guardian`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {benefit}: fits if filled (2 values): `minor_torah_law.benefit` = in_doubt, `seize_harms_others.benefit` = in_doubt
- {others_lose}: fits if filled (3 values): `gift_conferred.others_lose` = no, `minor_convert.others_lose` = no, `minor_torah_law.others_lose` = yes
- {own_claim}: fits if filled (3 values): `gift_conferred.own_claim` = yes, `minor_convert.own_claim` = yes, `minor_torah_law.own_claim` = no

Rows: `p_tosafot_convert` (yesh in `minor_convert`, per own words, maskana) [where benefit is benefit]; `p_tosafot_gift` (yesh in `gift_conferred`, per own words, maskana) [where benefit is benefit]; `p_tosafot_minor_law` (ein in `minor_torah_law`, per Rashba (R. Shlomo b. Aderet), contested) [where question is by_torah_law]; `p_tosafot_seize` (ein in `seize_harms_others`, per own words, maskana) [where others_lose is yes].

Sources: Tosafot on Ketubot 11a:3:1; Tosafot on Gittin 11b:12:1; Tosafot on Nedarim 36b:1:2; Rashba on Kiddushin 42a:2; Tosafot on Ketubot 84b:12:1.

### Tur (R. Yaakov b. Asher), plain reading

Frame `tur/plain`. 3 rows count, 3 clashing pairs. Features named in its rows' conditions: `benefit`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {benefit}: fits as recorded *(degenerate)*
- {matter, others_lose}: fits if filled (2 values): `get_levir.others_lose` = no, `get_quarrel.others_lose` = yes
- {matter, own_claim}: fits if filled (2 values): `get_levir.own_claim` = no, `get_quarrel.own_claim` = yes
- {recipient, others_lose}: fits if filled (3 values): `better_goods.recipient` = gentile, `get_levir.others_lose` = no, `get_quarrel.others_lose` = yes
- {recipient, own_claim}: fits if filled (3 values): `better_goods.recipient` = gentile, `get_levir.own_claim` = no, `get_quarrel.own_claim` = yes
- {source, others_lose}: fits if filled (3 values): `better_goods.source` = from_his_own, `get_levir.others_lose` = no, `get_quarrel.others_lose` = yes
- {source, own_claim}: fits if filled (3 values): `better_goods.source` = from_his_own, `get_levir.own_claim` = no, `get_quarrel.own_claim` = yes
- {others_lose, own_claim}: fits if filled (5 values): `better_goods.others_lose` = yes, `better_goods.own_claim` = yes, `get_levir.others_lose` = no, `get_quarrel.others_lose` = yes, `get_quarrel.own_claim` = no

Rows: `p_tur_better` (yesh in `better_goods`, per own words, maskana) [where benefit is benefit]; `p_tur_levir` (safek in `get_levir`, per own words, maskana) [where benefit is in_doubt]; `p_tur_quarrel` (ein in `get_quarrel`, per own words, maskana) [where benefit is loss].

Sources: Tur, Choshen Mishpat 359:3; Tur, Even HaEzer 145:1; Tur, Even HaEzer 140:1.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `seize_harms_others.benefit` | in_doubt | 12 | `ketzot_hachoshen/plain`, `rashi/plain`, `rashi/hagahot_mordechai`, `rashi/maharam_rothenburg`, `rashi/ramban`, `rashi/siftei_kohen`, `ritva/siftei_kohen`, `rosh/plain`, `rosh/ritva`, `siftei_kohen/plain`, `tosafot/plain`, `tosafot/rashba` |
| `gentile_acquire.benefit` | loss | 7 | `rambam/plain`, `rambam/kesef_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/beit_yosef`, `shulchan_arukh/mishnah_berurah`, `shulchan_arukh/sma`, `shulchan_arukh/turei_zahav` |
| `better_goods.others_lose` | no | 6 | `rosh/tur`, `shulchan_arukh/plain`, `shulchan_arukh/beit_yosef`, `shulchan_arukh/mishnah_berurah`, `shulchan_arukh/sma`, `shulchan_arukh/turei_zahav` |
| `convert_protests.others_lose` | yes | 6 | `rosh/tur`, `shulchan_arukh/plain`, `shulchan_arukh/beit_yosef`, `shulchan_arukh/mishnah_berurah`, `shulchan_arukh/sma`, `shulchan_arukh/turei_zahav` |
| `gift_conferred.others_lose` | no | 6 | `rosh/tur`, `shulchan_arukh/plain`, `shulchan_arukh/beit_yosef`, `shulchan_arukh/mishnah_berurah`, `shulchan_arukh/sma`, `shulchan_arukh/turei_zahav` |
| `gift_silent_protest.others_lose` | no | 6 | `rosh/tur`, `shulchan_arukh/plain`, `shulchan_arukh/beit_yosef`, `shulchan_arukh/mishnah_berurah`, `shulchan_arukh/sma`, `shulchan_arukh/turei_zahav` |
| `minor_convert.others_lose` | no | 6 | `rosh/tur`, `shulchan_arukh/plain`, `shulchan_arukh/beit_yosef`, `shulchan_arukh/mishnah_berurah`, `shulchan_arukh/sma`, `shulchan_arukh/turei_zahav` |
| `slave_writ.others_lose` | no | 6 | `rosh/tur`, `shulchan_arukh/plain`, `shulchan_arukh/beit_yosef`, `shulchan_arukh/mishnah_berurah`, `shulchan_arukh/sma`, `shulchan_arukh/turei_zahav` |
| `challah_maid.others_lose` | yes | 5 | `shulchan_arukh/plain`, `shulchan_arukh/beit_yosef`, `shulchan_arukh/mishnah_berurah`, `shulchan_arukh/sma`, `shulchan_arukh/turei_zahav` |
| `eruv_courtyards.others_lose` | no | 5 | `shulchan_arukh/plain`, `shulchan_arukh/beit_yosef`, `shulchan_arukh/mishnah_berurah`, `shulchan_arukh/sma`, `shulchan_arukh/turei_zahav` |
| `find_for_another.benefit` | mixed | 5 | `shulchan_arukh/plain`, `shulchan_arukh/beit_yosef`, `shulchan_arukh/mishnah_berurah`, `shulchan_arukh/sma`, `shulchan_arukh/turei_zahav` |
| `minor_gift.others_lose` | no | 5 | `shulchan_arukh/plain`, `shulchan_arukh/beit_yosef`, `shulchan_arukh/mishnah_berurah`, `shulchan_arukh/sma`, `shulchan_arukh/turei_zahav` |
| `seize_harms_others.benefit` | benefit | 5 | `shulchan_arukh/plain`, `shulchan_arukh/beit_yosef`, `shulchan_arukh/mishnah_berurah`, `shulchan_arukh/sma`, `shulchan_arukh/turei_zahav` |
| `seize_no_others.benefit` | benefit | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rosh/plain`, `rosh/ritva`, `shulchan_arukh/sma` |
| `seize_owed_too.benefit` | mixed | 5 | `shulchan_arukh/plain`, `shulchan_arukh/beit_yosef`, `shulchan_arukh/mishnah_berurah`, `shulchan_arukh/sma`, `shulchan_arukh/turei_zahav` |
| `gift_conferred.own_claim` | no | 4 | `r_eliezer/r_yehoshua_b_levi #p_eliezer_adult #p_eliezer_minor`, `r_eliezer/r_yehoshua_b_levi #p_eliezer_adult #p_eliezer_minor_meir`, `r_eliezer/rav_nachman #p_eliezer_adult #p_eliezer_minor`, `r_eliezer/rav_nachman #p_eliezer_adult #p_eliezer_minor_meir` |
| `betroth_for_him.others_lose` | no | 2 | `rosh/tur`, `shulchan_arukh/beit_yosef` |
| `convert_protests.own_claim` | yes | 2 | `rambam/plain`, `rambam/kesef_mishneh` |
| `eruv_two_alleys.own_claim` | yes | 2 | `rambam/plain`, `rambam/kesef_mishneh` |
| `find_for_another.benefit` | benefit | 2 | `rambam/plain`, `rambam/kesef_mishneh` |
| `get_levir.own_claim` | no | 2 | `rambam/plain`, `rambam/kesef_mishneh` |
| `gift_silent_protest.own_claim` | no | 2 | `rambam/plain`, `rambam/kesef_mishneh` |
| `minor_gift.own_claim` | no | 2 | `r_eliezer/r_yehoshua_b_levi #p_eliezer_adult #p_eliezer_minor_meir`, `r_eliezer/rav_nachman #p_eliezer_adult #p_eliezer_minor_meir` |
| `minor_gift.own_claim` | yes | 2 | `r_eliezer/r_yehoshua_b_levi #p_eliezer_adult #p_eliezer_minor`, `r_eliezer/rav_nachman #p_eliezer_adult #p_eliezer_minor` |
| `minor_torah_law.benefit` | benefit | 2 | `rashi/ramban`, `siftei_kohen/plain` |
| `peah_for_poor.benefit` | mixed | 2 | `rambam/plain`, `rambam/kesef_mishneh` |
| `seize_harms_others.benefit` | loss | 2 | `rambam/plain`, `rambam/kesef_mishneh` |
| `slave_writ.benefit` | benefit | 2 | `rambam/plain`, `rambam/kesef_mishneh` |
| `teruma_own_for_other.benefit` | benefit | 2 | `meiri/plain`, `rambam/kesef_mishneh` |
| `eruv_courtyards.benefit` | benefit | 1 | `rema/plain` |
| `eruv_two_alleys.others_lose` | no | 1 | `shulchan_arukh/mishnah_berurah` |
| `gentile_acquire.benefit` | in_doubt | 1 | `rashba/plain` |
| `get_apostate.benefit` | in_doubt | 1 | `rema/plain` |
| `get_apostate_wife.benefit` | benefit | 1 | `rema/plain` |
| `get_levir.benefit` | in_doubt | 1 | `rema/plain` |
| `get_levir.others_lose` | yes | 1 | `shulchan_arukh/mishnah_berurah` |
| `minor_torah_law.benefit` | in_doubt | 1 | `tosafot/rashba` |
| `orphans_division.others_lose` | no | 1 | `rosh/tur` |
| `peah_for_poor.own_claim` | no | 1 | `rabbanan_peah/r_yehoshua_b_levi` |
| `prozbul_land.benefit` | loss | 1 | `rema/plain` |
| `teruma_own_for_other.benefit` | mixed | 1 | `shulchan_arukh/turei_zahav` |
| `teruma_own_for_other.others_lose` | no | 1 | `r_yochanan/kesef_mishneh` |
| `teruma_owners_grain.benefit` | loss | 1 | `meiri/plain` |
| `unsound_mind.others_lose` | no | 1 | `shulchan_arukh/beit_yosef` |
| `water_for_friend.others_lose` | no | 1 | `l_water_find` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_eliezer_seize_chisda` (yesh in `seize_harms_others`, per Rav Chisda, deflected) in `r_eliezer/rav_chisda #p_eliezer_adult #p_eliezer_minor` (tested on the features that reading names: `recipient`): conflicts with that reading whatever the unknown values: `p_eliezer_seize_chisda` (yesh) against `p_eliezer_adult` (ein). Sources: Bava Batra 156b:8; Rashbam on Bava Batra 156b:8:2; Gittin 11b:14.
- `p_huna_seize` (yesh in `seize_harms_others`, per own words, rejected) [plain-text condition, not read: 'even where others lose by it'] in `rav_huna_gittin_11b/plain` (the reading names no feature, so tested on the whole schema: `question`, `matter`, `recipient`, `source`, `benefit`, `others_lose`, `own_claim`): fits with the other rows of that reading. Sources: Gittin 11b:10; Gittin 11b:11.
- `p_meir_money_stam` (ein in `slave_money`, per the Gemara, rejected) [where benefit is loss] in `r_meir/plain` (tested on the features that reading names: `benefit`): fits with the other rows of that reading. Sources: Kiddushin 23a:3; Kiddushin 23a:4.
- `p_mishna_convert_court` (yesh in `minor_convert`, per the Gemara, deflected) in `mishna_ketubot_11a/plain` (the reading names no feature, so tested on the whole schema: `question`, `matter`, `recipient`, `source`, `benefit`, `others_lose`, `own_claim`): fits with the other rows of that reading. Sources: Ketubot 11a:7.
- `p_mishna_protest_abaye` (yesh in `convert_protests`, per Abaye, deflected) [where question is protest] in `mishna_ketubot_11a/abaye` (tested on the features that reading names: `question`): fits with the other rows of that reading. Sources: Ketubot 11a:2; Ketubot 11a:9.
- `p_mishna_protest_rava` (yesh in `convert_protests`, per Rava, deflected) [where question is protest] in `mishna_ketubot_29a/rava` (tested on the features that reading names: `question`): fits with the other rows of that reading. Sources: Ketubot 11a:11.
- `p_mishna_teruma_own` (yesh in `teruma_own_for_other`, per the Gemara, deflected) in `mishna_nedarim_36b/plain` (the reading names no feature, so tested on the whole schema: `question`, `matter`, `recipient`, `source`, `benefit`, `others_lose`, `own_claim`): fits with the other rows of that reading. Sources: Nedarim 36b:3.
- `p_rabbanan_seize_chisda` (ein in `seize_harms_others`, per Rav Chisda, deflected) [where others_lose is yes] in `rabbanan_peah/rav_chisda` (tested on the features that reading names: `others_lose`): fits with the other rows of that reading. Sources: Gittin 11b:14.
- `p_ravina_gentile_acquire` (yesh in `gentile_acquire`, per own words, rejected) [plain-text condition, not read: 'by enactment of the Sages, as for a minor'] in `ravina/plain` (tested on the features that reading names: `question`): fits with the other rows of that reading. Sources: Bava Metzia 71b:14; Bava Metzia 72a:1.
- `p_rider_nachman` (ein in `rider_and_find`, per Rav Nachman, deflected) [where own_claim is yes] in `mishna_bm_9b/rav_nachman` (tested on the features that reading names: `own_claim`): fits with the other rows of that reading. Sources: Bava Metzia 9b:9; Bava Metzia 9b:14.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'a rich man could acquire it for himself only by a second step': `p_rabbanan_peah`.
- 'also when he pays for what he gets': `p_rambam_minor_land`, `p_sa_minor_land`.
- 'by Torah law': `p_rashba_minor`.
- 'by Torah law, as for a minor': `p_ravina_gentile_raavad`, `p_ravina_gentile_french`.
- 'by a decree of the verse, not because we know that he would want it': `p_ketzot_gift`.
- 'by enactment of the Sages': `p_rashbam_minor`, `p_ramban_minor`, `p_ran_minor`, `p_ri_convert`.
- 'by enactment of the Sages, as for a minor': `p_ravina_gentile_acquire`.
- 'by its own rule, not as agency': `p_ritva_gift`, `p_rashba_gift`.
- 'even where others lose by it': `p_huna_seize`.
- 'from the child's own money he acquires nothing; from the court's it would be only rabbinic, which does not help a Torah duty': `p_ketzot_firstborn`.
- 'he had shown that he wants her': `p_rabbanan_betroth`.
- 'he is there and cries out against it': `p_rema_prozbul`.
- 'one who lifts a find for another does not acquire it for him': `p_sheshet_water`.
- 'only for one who has the capacity to appoint an agent, except where the Sages enacted it': `p_ran_gift`.
- 'only if he agrees when he hears of it': `p_ramban_gift`, `p_ramban_betroth`.
- 'only if he has lucid times': `p_ramah_unsound`.
- 'only so that the master cannot take it back; the slave is free when the writ reaches him': `p_rif_slave`.
- 'only where the dough may spoil': `p_bach_challah`.
- 'the friend acquires it only when it reaches his hand': `p_nachman_water_rashi`, `p_sheshet_water_rashi`, `p_nachman_water_tam`.
- 'through others only, since the slave cannot take it himself': `p_rsbe_slave`.
- 'unless he refuses it when he hears': `p_sa_gift`.
- 'unless they hear of it and are silent': `p_rambam_techumin`.
- 'where the brother has left the Jewish faith': `p_berab_levir`, `p_rema_levir`.
- 'where the master said 'acquire this writ for my slave'': `p_rambam_slave_writ`.
- 'without the leave of the dough's owner': `p_sa_challah`.
- 'yes for a guardian whom the court appointed; no for one whom the father appointed': `p_rosh_guardian`.
- 'yes if he takes a share for himself in the same act; no if he lifts it only for his friend': `p_rava_find`.
- 'yes if he was not there; no if he was there and cried out against it': `p_ran_prozbul`.
- 'yes where he claims for them, as in dividing land; no against debts that others claim from them': `p_tosafot_guardian`.
- `l_nachman_erred` (no feature parts it). Recorded answer: When the judges erred, the act falls. When they did not, it stands.
