# Logic check for ספק ספיקא (`sfek_sfeika`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `pair`, how the two doubts stand to each other (grounds: two different grounds, about what happened or what the law is; one_name: both come to one ground (שם אחד); body_mix: the first is in the thing itself, the second comes from a mixture; mixtures: both come from mixtures), `law`, what is in doubt (marriage: whether a wife is forbidden to her husband; lineage: fitness to marry a kohen (יוחסין); forbidden: forbidden food or benefit; idolatry: idolatry; impurity: impurity; money: money; blessing: whether to say a blessing), `prior`, its status before the doubt (permitted: permitted, fit or pure (חזקת היתר); forbidden: forbidden (חזקת איסור); none: it had no known status), `reversible`, can each doubt be put first (מתהפך) (yes: yes, in either order; no: no, only in one order), `matir`, will it be permitted anyway (יש לו מתירין) (yes: yes, by waiting; no: no).
Rows the text only raises (certainty: possible), left out of every reading: `p_rema_second_day`, `p_chisda_knife`, `p_elazar_soldiers_tam`, `p_elazar_soldiers_rashi`, `p_meiri_chaver`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

- **Rashba (R. Shlomo b. Aderet), as Shach (R. Shabtai HaKohen) reads it**: `p_rashba_rule` (yesh) against `p_rashba_check` (ein). Rows: `p_rashba_check` (ein in `general_rule`, per own words, maskana) [plain-text condition, not read: 'Where the matter can be found out, one must check.']; `p_rashba_rule` (yesh in `general_rule`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'Even against a prior status of being forbidden, since a double doubt is as strong as a majority.']. Sources: Rashba on Chullin 53b:1; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:64:2.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_daughter_widow`** (R. Yehoshua; raised by Tosafot; outcome answered): `p_yehoshua_daughter` (ein in `issa_daughter`, per Tosafot, maskana) [where prior is none, law is lineage] vs `p_yehoshua_widow` (yesh in `issa_widow`, per Rava, maskana). The map records an answer. Features: recorded case values part the two ends on `prior`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_yehoshua_daughter`, {prior} fits as recorded. In the whole reading of `p_yehoshua_widow`, {prior} fits as recorded. Recorded answer: The widow was fit before she married; the daughter was never known to be. Sources: Tosafot on Ketubot 14a:4:1; Ketubot 14a:8; Ketubot 14a:4.
- **`l_gamliel_twice`** (Rabban Gamliel; raised by Rava; outcome answered): `p_gamliel_secluded` (not_this_principle in `secluded_woman`, per Rava, maskana) [plain-text condition, not read: 'She is believed because she is sure, not because of two doubts.'] vs `p_gamliel_widow` (ein in `issa_widow`, per the Gemara, contested) [plain-text condition, not read: 'Where no one is sure, even two doubts do not make her fit.']. One end rests on something other than this principle, so there is no stance there to compare. Recorded answer: There she is sure; the widow of a doubtful family cannot be. Sources: Ketubot 14a:6; Ketubot 14a:7; Ketubot 14a:9.
- **`l_rambam_cup_badan`** (Rambam (Mishneh Torah); raised by Kesef Mishneh (R. Yosef Karo); outcome answered): `p_rambam_badan` (yesh in `badan_pomegranates`, per own words, maskana) [plain-text condition, not read: 'Only the third mixture.'] vs `p_rambam_cup` (yesh in `idol_cup`, per own words, maskana) [plain-text condition, not read: 'Already the first cups that the mixture's cup falls into.']. The map records an answer. Features: the two ends do not clash as stances. Recorded answer: Eating needs three mixtures, other benefit only two. The Shach brings this from a colleague, R. Mordechai Ashkenaz, and agrees ('וכן נ"ל'). The Kesef Mishneh himself suggests two answers. Two mixtures are enough by law, but with the pomegranates the Sages asked for three, since they would become permitted if they came apart; or people make light of them, while everyone keeps away from idols. He then says that the Rambam's words read as the law itself, and ends 'וצ"ע'. Sources: Kessef Mishneh on Mishneh Torah, Foreign Worship and Customs of the Nations 7:10:5; Mishneh Torah, Forbidden Foods 16:10; Mishneh Torah, Foreign Worship and Customs of the Nations 7:10.
- **`l_rashba_egg_door`** (Rashba (R. Shlomo b. Aderet); raised by Rashba (R. Shlomo b. Aderet); outcome answered): `p_rashba_egg` (ein in `doubtful_egg_mixed`, per own words, maskana) [where pair is body_mix] vs `p_rashba_door` (yesh in `open_door_israelite`, per own words, maskana) [plain-text condition, not read: 'Because the case cannot come before the court except with both doubts at once: she was never forbidden by the first one.']. The map records an answer. Features: recorded case values part the two ends on `pair`, `law`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rashba_egg`, {pair, law} (tested together) fits if unknown values are filled. In the whole reading of `p_rashba_door`, {pair, law} (tested together) fits if unknown values are filled. Recorded answer: The wife comes before us only with both doubts at once. The egg was forbidden by the first before the second came. Sources: Rashba on Beitzah 3b:3.
- **`l_rashba_shop_trefa`** (Rashba (R. Shlomo b. Aderet); raised by Shach (R. Shabtai HaKohen); outcome answered): `p_rashba_shop` (yesh in `shop_piece_mixed`, per Tur (R. Yaakov b. Asher), maskana) vs `p_rashba_trefa` (ein in `doubtful_trefa_mixed`, per own words, maskana) [where pair is body_mix]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `shop_piece_mixed.matir` = yes (not recorded; other unrecorded values may also part them). Recorded answer: That what stands in its place counts as half is a novel rule, so it is not extended to the mixture. Sources: Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:22:1; Tur, Yoreh Deah 110:1; Rashba on Chullin 53b:1.
- **`l_rashba_status`** (Rashba (R. Shlomo b. Aderet); raised by Taz (Turei Zahav, R. David HaLevi Segal); outcome answered): `p_rashba_knife` (ein in `nicked_knife`, per Taz (Turei Zahav, R. David HaLevi Segal), maskana) [plain-text condition, not read: 'Only where the doubts are about the slaughter itself: the animal has not surely left the very prohibition it was in.'] vs `p_rashba_rule` (yesh in `general_rule`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'Even against a prior status of being forbidden, since a double doubt is as strong as a majority.']. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `general_rule.law` = blessing (not recorded; other unrecorded values may also part them). Recorded answer: A doubt about the slaughter would undo the prior status itself. Elsewhere, such as a forbidden piece in two mixtures, two doubts work even against a prior status. Sources: Turei Zahav on Shulchan Arukh, Yoreh De'ah 110:15; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:64:2.
- **`l_rema_matir_new`** (Rema (R. Moshe Isserles); raised by Shach (R. Shabtai HaKohen); outcome answered): `p_rema_matir` (split in `matir_second_mixture`, per own words, maskana) [plain-text condition, not read: 'He brings a view, 'some say', that two doubts do not permit such a thing. His own ruling is that it is good to be strict when there is no need, since it will be permitted anyway. Where there is need, one may be lenient.'] vs `p_rema_new` (yesh in `new_crop`, per own words, maskana) [plain-text condition, not read: 'Ordinary grain. Not where such grain is surely sown after Pesach and most does not come from elsewhere.']. One end is a plain-text split, which the checker cannot place. Recorded answer: The Rosh's distinction settles it: new grain is a doubt about the thing itself, not a mixture. Even without that, grain is a matter of need. Sources: Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:56:1; Shulchan Arukh, Yoreh De'ah 110:8; Shulchan Arukh, Yoreh De'ah 293:3.
- **`l_rema_matir_second_day`** (Rema (R. Moshe Isserles); raised by Shach (R. Shabtai HaKohen); outcome answered): `p_rema_matir` (split in `matir_second_mixture`, per own words, maskana) [plain-text condition, not read: 'He brings a view, 'some say', that two doubts do not permit such a thing. His own ruling is that it is good to be strict when there is no need, since it will be permitted anyway. Where there is need, one may be lenient.'] vs `p_rema_second_day` (yesh in `second_day_prepared`, per Shach (R. Shabtai HaKohen), maskana) *(possible)* [plain-text condition, not read: 'By his silence: he adds nothing to the Shulchan Arukh there.']. One end is a plain-text split, which the checker cannot place. Recorded answer: The strict rule is for mixtures. A double doubt about the thing itself is permitted even here. The Shach calls this the main answer. He also suggests two others: the second day is only a custom, and a festival counts as need. This result rests on a row the text only raises (possible). Sources: Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:56:1; Shulchan Arukh, Yoreh De'ah 110:8.
- **`l_sa_badan_shop`** (Shulchan Arukh (R. Yosef Karo); raised by Taz (Turei Zahav, R. David HaLevi Segal); outcome open): `p_sa_badan` (yesh in `badan_pomegranates`, per own words, maskana) [plain-text condition, not read: 'Only the third mixture.'] vs `p_sa_shop` (yesh in `shop_piece_mixed`, per own words, maskana) [plain-text condition, not read: 'Once it was mixed with a majority of others.']. The map records it as left standing (teyuvta, open or teiku). Features: the two ends do not clash as stances. Recorded answer: The Taz leaves the question on the Shulchan Arukh without an answer here. Sources: Turei Zahav on Shulchan Arukh, Yoreh De'ah 110:10; Shulchan Arukh, Yoreh De'ah 110:8; Shulchan Arukh, Yoreh De'ah 110:4.
- **`l_sa_shop_trefa`** (Shulchan Arukh (R. Yosef Karo); raised by Shach (R. Shabtai HaKohen); outcome answered): `p_sa_shop` (yesh in `shop_piece_mixed`, per own words, maskana) [plain-text condition, not read: 'Once it was mixed with a majority of others.'] vs `p_sa_trefa` (ein in `doubtful_trefa_mixed`, per own words, maskana) [where pair is body_mix]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `shop_piece_mixed.matir` = yes (not recorded; other unrecorded values may also part them). Recorded answer: That what stands in its place counts as half is a novel rule, so it is not extended to the mixture. Sources: Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:22:1; Shulchan Arukh, Yoreh De'ah 110:4; Shulchan Arukh, Yoreh De'ah 110:9.
- **`l_shakh_reverse_wing`** (Shach (R. Shabtai HaKohen); raised by Shach (R. Shabtai HaKohen); outcome answered): `p_shakh_reverse` (split in `general_rule`, per own words, maskana) [plain-text condition, not read: 'Two doubts need not be reversible where one of them must be asked first, namely whether anything forbidden happened at all. Where both are about one thing and neither has to come first, as in the bird's broken bone, they do not permit unless they are reversible.'] vs `p_shakh_wing` (yesh in `broken_wing`, per own words, maskana) [plain-text condition, not read: 'But where the lung is before us and nothing is lost by it, one must check.']. One end is a plain-text split, which the checker cannot place. Recorded answer: A broken wing does not disqualify by itself, only through the lung, and nothing is seen to be wrong with the lung. So one must ask first when the wing broke. Sources: Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:63:15; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:66:2.
- **`l_yehoshua_twice`** (R. Yehoshua; raised by Abaye; outcome answered): `p_yehoshua_secluded` (not_this_principle in `secluded_woman`, per Rava, maskana) [plain-text condition, not read: 'There is only one doubt, and he forbids on it even though she is sure.'] vs `p_yehoshua_widow` (yesh in `issa_widow`, per Rava, maskana). One end rests on something other than this principle, so there is no stance there to compare. Recorded answer: One doubt there, two here. Rava's first answer, that a woman checks before she marries, was put aside. Sources: Ketubot 14a:4; Ketubot 14a:8.

## 3. Readings with clashing rows

29 readings with rows whose stances clash; 49 hold one stance throughout (or have one row).

### Meiri (R. Menachem HaMeiri), plain reading

Frame `meiri/plain`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `pair`.
Under those features: fits if filled: `idol_garment.pair` = mixtures, `issa_widow.pair` = mixtures, `kohen_pit.pair` = mixtures.
Plain-text splits it cannot place: `p_meiri_valley`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {pair}: fits if filled (3 values): `idol_garment.pair` = mixtures, `issa_widow.pair` = mixtures, `kohen_pit.pair` = mixtures
- {law}: fits as recorded
- {matir}: fits if filled (3 values): `idol_garment.matir` = no, `issa_widow.matir` = no, `kohen_pit.matir` = no
- {prior}: fits if filled (4 values): `doubtful_egg_mixed.prior` = forbidden, `idol_garment.prior` = none, `kohen_pit.prior` = none, `second_day_prepared.prior` = forbidden
- {reversible}: fits if filled (5 values): `doubtful_egg_mixed.reversible` = yes, `idol_garment.reversible` = no, `issa_widow.reversible` = no, `kohen_pit.reversible` = no, `second_day_prepared.reversible` = yes

Rows: `p_meiri_egg` (ein in `doubtful_egg_mixed`, per own words, maskana) [where pair is body_mix]; `p_meiri_garment` (yesh in `idol_garment`, per own words, maskana) [plain-text condition, not read: 'Once one of the first group fell among others.']; `p_meiri_pit` (yesh in `kohen_pit`, per own words, maskana) [plain-text condition, not read: 'Where it may have been no fetus and weasels are found there. If a fetus was surely thrown in, he is impure even though weasels are found there.']; `p_meiri_second_day` (ein in `second_day_prepared`, per own words, maskana) [plain-text condition, not read: 'The two doubts must be about one thing. Here one is about the day and one about the fruit.']; `p_meiri_widow` (yesh in `issa_widow`, per own words, maskana) [plain-text condition, not read: 'After the fact.'].

Sources: Meiri on Beitzah 3b:2; Meiri on Avodah Zarah 49b:5; Meiri on Pesachim 9b:1; Meiri on Beitzah 3b:3; Meiri on Kiddushin 75a:2.

### Mishnah Berurah (R. Yisrael Meir Kagan), plain reading

Frame `mishnah_berurah/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `law`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {prior}: fits if filled (2 values): `blessing_small_creature.prior` = none, `omer_missed_day.prior` = forbidden
- {reversible}: fits if filled (2 values): `blessing_small_creature.reversible` = yes, `omer_missed_day.reversible` = no
- {matir}: fits if filled (2 values): `blessing_small_creature.matir` = yes, `omer_missed_day.matir` = no

Rows: `p_mb_creature` (ein in `blessing_small_creature`, per own words, maskana) [where law is blessing]; `p_mb_omer` (yesh in `omer_missed_day`, per own words, maskana).

Sources: Mishnah Berurah 215:20; Mishnah Berurah 489:38.

### R. Eliezer (b. Hyrcanus), as Rashi reads it

Frame `r_eliezer/rashi`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `law`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {law}: fits as recorded
- {pair}: fits if filled (1 value): `idol_wood_bread.pair` = body_mix
- {prior}: fits if filled (1 value): `idol_wood_bread.prior` = forbidden
- {reversible}: fits if filled (2 values): `idol_wood_bread.reversible` = no, `valley_field.reversible` = yes
- {matir}: fits if filled (2 values): `idol_wood_bread.matir` = no, `valley_field.matir` = yes

Rows: `p_eliezer_bread_rashi` (ein in `idol_wood_bread`, per Rashi, contested) [where law is idolatry]; `p_eliezer_valley_rashi` (yesh in `valley_field`, per Rashi, contested).

Sources: Rashi on Zevachim 74b:2:1; Rashi on Pesachim 10a:6:4.

### R. Meir, as R. Yochanan reads it

Frame `r_meir/r_yochanan`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {law}: fits as recorded
- {pair}: fits if filled (1 value): `fenugreek_twice.pair` = body_mix
- {prior}: fits if filled (1 value): `fenugreek_twice.prior` = forbidden
- {matir}: fits if filled (1 value): `man_woman_bowl.matir` = yes
- {reversible}: fits if filled (2 values): `fenugreek_twice.reversible` = yes, `man_woman_bowl.reversible` = no

Rows: `p_meir_bowl_yochanan` (yesh in `man_woman_bowl`, per R. Yochanan, contested); `p_meir_fenugreek` (ein in `fenugreek_twice`, per own words, contested) [plain-text condition, not read: 'As the text stands: a thing that is sold by number stays forbidden through two mixtures.'].

Sources: Niddah 59b:12; Beitzah 3b:13.

### R. Shimon, plain reading

Frame `r_shimon/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {pair}: fits as recorded
- {law}: fits as recorded *(degenerate)*
- {prior}: fits if filled (2 values): `badan_pomegranates.prior` = forbidden, `idol_cup.prior` = forbidden
- {reversible}: fits if filled (3 values): `badan_pomegranates.reversible` = no, `idol_cup.reversible` = no, `man_woman_bowl.reversible` = yes
- {matir}: fits if filled (3 values): `badan_pomegranates.matir` = no, `idol_cup.matir` = no, `man_woman_bowl.matir` = yes

Rows: `p_shimon_badan` (yesh in `badan_pomegranates`, per the Gemara, contested) [plain-text condition, not read: 'The last place. His words do not say whether the middle three are permitted.']; `p_shimon_bowl` (ein in `man_woman_bowl`, per the Gemara, contested) [plain-text condition, not read: 'Blood is presumed to be the woman's.']; `p_shimon_cup` (yesh in `idol_cup`, per the Gemara, maskana).

Sources: Zevachim 74a:12; Niddah 59b:17; Niddah 59b:18; Zevachim 74a:13; Zevachim 74a:15.

### R. Shimon, as Meiri (R. Menachem HaMeiri) reads it, taking the alternative `p_shimon_bowl`

Frame `r_shimon/meiri #p_shimon_bowl`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {pair}: fits as recorded
- {law}: fits as recorded *(degenerate)*
- {prior}: fits if filled (2 values): `badan_pomegranates.prior` = forbidden, `idol_cup.prior` = forbidden
- {reversible}: fits if filled (3 values): `badan_pomegranates.reversible` = no, `idol_cup.reversible` = no, `man_woman_bowl.reversible` = yes
- {matir}: fits if filled (3 values): `badan_pomegranates.matir` = no, `idol_cup.matir` = no, `man_woman_bowl.matir` = yes

Rows: `p_shimon_badan` (yesh in `badan_pomegranates`, per the Gemara, contested) [plain-text condition, not read: 'The last place. His words do not say whether the middle three are permitted.']; `p_shimon_bowl` (ein in `man_woman_bowl`, per the Gemara, contested) [plain-text condition, not read: 'Blood is presumed to be the woman's.']; `p_shimon_cup` (yesh in `idol_cup`, per the Gemara, maskana).

Sources: Zevachim 74a:12; Niddah 59b:17; Niddah 59b:18; Zevachim 74a:13; Zevachim 74a:15.

### R. Shimon, as Rashi reads it

Frame `r_shimon/rashi`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {pair}: fits as recorded
- {law}: fits as recorded *(degenerate)*
- {prior}: fits if filled (2 values): `badan_pomegranates.prior` = forbidden, `idol_cup.prior` = forbidden
- {reversible}: fits if filled (3 values): `badan_pomegranates.reversible` = no, `idol_cup.reversible` = no, `man_woman_bowl.reversible` = yes
- {matir}: fits if filled (3 values): `badan_pomegranates.matir` = no, `idol_cup.matir` = no, `man_woman_bowl.matir` = yes

Rows: `p_shimon_badan` (yesh in `badan_pomegranates`, per the Gemara, contested) [plain-text condition, not read: 'The last place. His words do not say whether the middle three are permitted.']; `p_shimon_badan_rashi` (yesh in `badan_pomegranates`, per Rashi, contested) [plain-text condition, not read: 'Already the middle three.']; `p_shimon_bowl` (ein in `man_woman_bowl`, per the Gemara, contested) [plain-text condition, not read: 'Blood is presumed to be the woman's.']; `p_shimon_cup` (yesh in `idol_cup`, per the Gemara, maskana).

Sources: Zevachim 74a:12; Rashi on Zevachim 74a:12:1; Niddah 59b:17; Niddah 59b:18; Zevachim 74a:13; Zevachim 74a:15.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 7 rows count, 6 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {law, prior}: fits if filled (2 values): `teruma_not_burned.prior` = forbidden, `uncovered_water.prior` = forbidden
- {reversible}: fits if filled (7 values): `badan_pomegranates.reversible` = no, `idol_cup.reversible` = no, `issa_widow.reversible` = no, `open_door_israelite.reversible` = no, `teruma_not_burned.reversible` = no, `uncovered_water.reversible` = no, `valley_field.reversible` = yes
- {matir}: fits if filled (7 values): `badan_pomegranates.matir` = no, `idol_cup.matir` = no, `issa_widow.matir` = no, `open_door_israelite.matir` = no, `teruma_not_burned.matir` = no, `uncovered_water.matir` = no, `valley_field.matir` = yes

Rows: `p_rambam_badan` (yesh in `badan_pomegranates`, per own words, maskana) [plain-text condition, not read: 'Only the third mixture.']; `p_rambam_cup` (yesh in `idol_cup`, per own words, maskana) [plain-text condition, not read: 'Already the first cups that the mixture's cup falls into.']; `p_rambam_door` (yesh in `open_door_israelite`, per own words, maskana); `p_rambam_teruma` (yesh in `teruma_not_burned`, per own words, maskana) [plain-text condition, not read: 'It is not burned, but held in suspense.']; `p_rambam_valley` (ein in `valley_field`, per own words, maskana) [plain-text condition, not read: 'In a doubt of impurity in a private domain, however many doubts are added. In a public domain it is pure.']; `p_rambam_water` (yesh in `uncovered_water`, per own words, maskana) [plain-text condition, not read: 'If no weasel could have drunk from it and no dew fell into it.']; `p_rambam_widow` (yesh in `issa_widow`, per own words, maskana) [plain-text condition, not read: 'After the fact: she should not marry a kohen, but if she did, she need not leave him.'].

Sources: Mishneh Torah, Forbidden Foods 16:10; Mishneh Torah, Foreign Worship and Customs of the Nations 7:10; Mishneh Torah, Forbidden Intercourse 18:10; Mishneh Torah, Other Sources of Defilement 13:12; Mishneh Torah, Other Sources of Defilement 13:13; Mishneh Torah, Other Sources of Defilement 18:5; Mishneh Torah, Other Sources of Defilement 18:1; Mishneh Torah, Other Sources of Defilement 20:9; Mishneh Torah, Red Heifer 9:16; Mishneh Torah, Forbidden Intercourse 19:23.

### Rambam (Mishneh Torah), as Kesef Mishneh (R. Yosef Karo) reads it, taking the alternative `p_rambam_ring`

Frame `rambam/kesef_mishneh #p_rambam_ring`. 7 rows count, 6 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {law, prior}: fits if filled (2 values): `teruma_not_burned.prior` = forbidden, `uncovered_water.prior` = forbidden
- {reversible}: fits if filled (7 values): `badan_pomegranates.reversible` = no, `idol_cup.reversible` = no, `issa_widow.reversible` = no, `open_door_israelite.reversible` = no, `teruma_not_burned.reversible` = no, `uncovered_water.reversible` = no, `valley_field.reversible` = yes
- {matir}: fits if filled (7 values): `badan_pomegranates.matir` = no, `idol_cup.matir` = no, `issa_widow.matir` = no, `open_door_israelite.matir` = no, `teruma_not_burned.matir` = no, `uncovered_water.matir` = no, `valley_field.matir` = yes

Rows: `p_rambam_badan` (yesh in `badan_pomegranates`, per own words, maskana) [plain-text condition, not read: 'Only the third mixture.']; `p_rambam_cup` (yesh in `idol_cup`, per own words, maskana) [plain-text condition, not read: 'Already the first cups that the mixture's cup falls into.']; `p_rambam_door` (yesh in `open_door_israelite`, per own words, maskana); `p_rambam_teruma` (yesh in `teruma_not_burned`, per own words, maskana) [plain-text condition, not read: 'It is not burned, but held in suspense.']; `p_rambam_valley` (ein in `valley_field`, per own words, maskana) [plain-text condition, not read: 'In a doubt of impurity in a private domain, however many doubts are added. In a public domain it is pure.']; `p_rambam_water` (yesh in `uncovered_water`, per own words, maskana) [plain-text condition, not read: 'If no weasel could have drunk from it and no dew fell into it.']; `p_rambam_widow` (yesh in `issa_widow`, per own words, maskana) [plain-text condition, not read: 'After the fact: she should not marry a kohen, but if she did, she need not leave him.'].

Sources: Mishneh Torah, Forbidden Foods 16:10; Mishneh Torah, Foreign Worship and Customs of the Nations 7:10; Mishneh Torah, Forbidden Intercourse 18:10; Mishneh Torah, Other Sources of Defilement 13:12; Mishneh Torah, Other Sources of Defilement 13:13; Mishneh Torah, Other Sources of Defilement 18:5; Mishneh Torah, Other Sources of Defilement 18:1; Mishneh Torah, Other Sources of Defilement 20:9; Mishneh Torah, Red Heifer 9:16; Mishneh Torah, Forbidden Intercourse 19:23.

### Rambam (Mishneh Torah), as Kesef Mishneh (R. Yosef Karo) reads it, taking the alternative `p_rambam_ring_kesef`

Frame `rambam/kesef_mishneh #p_rambam_ring_kesef`. 8 rows count, 7 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {law, prior}: fits if filled (2 values): `teruma_not_burned.prior` = forbidden, `uncovered_water.prior` = forbidden
- {reversible}: fits if filled (8 values): `badan_pomegranates.reversible` = no, `idol_cup.reversible` = no, `idol_ring_split.reversible` = no, `issa_widow.reversible` = no, `open_door_israelite.reversible` = no, `teruma_not_burned.reversible` = no, `uncovered_water.reversible` = no, `valley_field.reversible` = yes
- {matir}: fits if filled (8 values): `badan_pomegranates.matir` = no, `idol_cup.matir` = no, `idol_ring_split.matir` = no, `issa_widow.matir` = no, `open_door_israelite.matir` = no, `teruma_not_burned.matir` = no, `uncovered_water.matir` = no, `valley_field.matir` = yes

Rows: `p_rambam_badan` (yesh in `badan_pomegranates`, per own words, maskana) [plain-text condition, not read: 'Only the third mixture.']; `p_rambam_cup` (yesh in `idol_cup`, per own words, maskana) [plain-text condition, not read: 'Already the first cups that the mixture's cup falls into.']; `p_rambam_door` (yesh in `open_door_israelite`, per own words, maskana); `p_rambam_ring_kesef` (yesh in `idol_ring_split`, per Kesef Mishneh (R. Yosef Karo), contested) [plain-text condition, not read: 'When all the forty went together into others.']; `p_rambam_teruma` (yesh in `teruma_not_burned`, per own words, maskana) [plain-text condition, not read: 'It is not burned, but held in suspense.']; `p_rambam_valley` (ein in `valley_field`, per own words, maskana) [plain-text condition, not read: 'In a doubt of impurity in a private domain, however many doubts are added. In a public domain it is pure.']; `p_rambam_water` (yesh in `uncovered_water`, per own words, maskana) [plain-text condition, not read: 'If no weasel could have drunk from it and no dew fell into it.']; `p_rambam_widow` (yesh in `issa_widow`, per own words, maskana) [plain-text condition, not read: 'After the fact: she should not marry a kohen, but if she did, she need not leave him.'].

Sources: Mishneh Torah, Forbidden Foods 16:10; Mishneh Torah, Foreign Worship and Customs of the Nations 7:10; Mishneh Torah, Forbidden Intercourse 18:10; Kessef Mishneh on Mishneh Torah, Foreign Worship and Customs of the Nations 7:10:7; Mishneh Torah, Other Sources of Defilement 13:12; Mishneh Torah, Other Sources of Defilement 13:13; Mishneh Torah, Other Sources of Defilement 18:5; Mishneh Torah, Other Sources of Defilement 18:1; Mishneh Torah, Other Sources of Defilement 20:9; Mishneh Torah, Red Heifer 9:16; Mishneh Torah, Forbidden Intercourse 19:23.

### Rashba (R. Shlomo b. Aderet), plain reading

Frame `rashba/plain`. 7 rows count, 6 clashing pairs. Features named in its rows' conditions: `pair`, `law`.
Under those features: fits if filled: `general_rule.pair` = body_mix, `open_door_kohen.pair` = body_mix.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {pair}: fits if filled (3 values): `general_rule.pair` = body_mix, `open_door_ketuba.pair` = body_mix, `open_door_kohen.pair` = body_mix
- {law, matir}: fits if filled (4 values): `general_rule.law` = blessing, `open_door_israelite.matir` = no, `open_door_kohen.matir` = yes, `open_door_under_three.matir` = yes
- {prior, matir}: fits if filled (6 values): `doubtful_trefa_mixed.prior` = forbidden, `general_rule.prior` = forbidden, `open_door_israelite.matir` = no, `open_door_ketuba.prior` = forbidden, `open_door_kohen.matir` = yes, `open_door_under_three.matir` = yes
- {reversible}: fits if filled (7 values): `doubtful_egg_mixed.reversible` = yes, `doubtful_trefa_mixed.reversible` = yes, `general_rule.reversible` = yes, `open_door_israelite.reversible` = no, `open_door_ketuba.reversible` = yes, `open_door_kohen.reversible` = yes, `open_door_under_three.reversible` = yes

Rows: `p_rashba_check` (ein in `general_rule`, per own words, maskana) [plain-text condition, not read: 'Where the matter can be found out, one must check.']; `p_rashba_door` (yesh in `open_door_israelite`, per own words, maskana) [plain-text condition, not read: 'Because the case cannot come before the court except with both doubts at once: she was never forbidden by the first one.']; `p_rashba_egg` (ein in `doubtful_egg_mixed`, per own words, maskana) [where pair is body_mix]; `p_rashba_ketuba` (ein in `open_door_ketuba`, per own words, maskana) [where law is money]; `p_rashba_kohen` (ein in `open_door_kohen`, per own words, maskana) [plain-text condition, not read: 'The second doubt is a rare event that she does not claim.']; `p_rashba_three` (ein in `open_door_under_three`, per own words, maskana) [where pair is one_name]; `p_rashba_trefa` (ein in `doubtful_trefa_mixed`, per own words, maskana) [where pair is body_mix].

Sources: Rashba on Chullin 53b:1; Rashba on Beitzah 3b:3; Rashba on Ketubot 9a:5; Rashba on Ketubot 9a:4.

### Rashba (R. Shlomo b. Aderet), as Beit Yosef (R. Yosef Karo) reads it

Frame `rashba/beit_yosef`. 10 rows count, 24 clashing pairs. Features named in its rows' conditions: `pair`, `law`.
Under those features: fits if filled: `general_rule.pair` = body_mix, `open_door_kohen.pair` = body_mix.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {pair}: fits if filled (3 values): `general_rule.pair` = body_mix, `open_door_ketuba.pair` = body_mix, `open_door_kohen.pair` = body_mix
- {reversible}: fits if filled (9 values): `doubtful_egg_mixed.reversible` = yes, `doubtful_trefa_mixed.reversible` = yes, `general_rule.reversible` = yes, `idol_ring_split.reversible` = no, `open_door_israelite.reversible` = no, `open_door_ketuba.reversible` = yes, `open_door_kohen.reversible` = yes, `open_door_under_three.reversible` = yes, `rain_on_grain.reversible` = no
- {prior, matir}: fits if filled (10 values): `doubtful_egg_mixed.prior` = forbidden, `doubtful_trefa_mixed.prior` = forbidden, `general_rule.prior` = forbidden, `idol_ring_split.prior` = none, `lion_claw.prior` = none, `open_door_israelite.matir` = no, `open_door_ketuba.prior` = forbidden, `open_door_kohen.matir` = yes, `open_door_under_three.matir` = yes, `rain_on_grain.prior` = none

Rows: `p_rashba_check` (ein in `general_rule`, per own words, maskana) [plain-text condition, not read: 'Where the matter can be found out, one must check.']; `p_rashba_door` (yesh in `open_door_israelite`, per own words, maskana) [plain-text condition, not read: 'Because the case cannot come before the court except with both doubts at once: she was never forbidden by the first one.']; `p_rashba_egg` (ein in `doubtful_egg_mixed`, per own words, maskana) [where pair is body_mix]; `p_rashba_grain` (yesh in `rain_on_grain`, per Beit Yosef (R. Yosef Karo), maskana) [plain-text condition, not read: 'Heaps in the field that were seen to be rained on.']; `p_rashba_ketuba` (ein in `open_door_ketuba`, per own words, maskana) [where law is money]; `p_rashba_kohen` (ein in `open_door_kohen`, per own words, maskana) [plain-text condition, not read: 'The second doubt is a rare event that she does not claim.']; `p_rashba_lion` (yesh in `lion_claw`, per Beit Yosef (R. Yosef Karo), maskana) [plain-text condition, not read: 'One claw. With two or three he leaves it for study and leans to forbid.']; `p_rashba_ring` (yesh in `idol_ring_split`, per Beit Yosef (R. Yosef Karo), maskana) [plain-text condition, not read: 'Where the mixture split in half.']; `p_rashba_three` (ein in `open_door_under_three`, per own words, maskana) [where pair is one_name]; `p_rashba_trefa` (ein in `doubtful_trefa_mixed`, per own words, maskana) [where pair is body_mix].

Sources: Rashba on Chullin 53b:1; Rashba on Beitzah 3b:3; Beit Yosef, Orach Chayim 467:3:1; Rashba on Ketubot 9a:5; Rashba on Ketubot 9a:4; Beit Yosef, Yoreh De'ah 57:25:1; Beit Yosef, Yoreh De'ah 110:25:1.

### Rashba (R. Shlomo b. Aderet), as Shach (R. Shabtai HaKohen) reads it

Frame `rashba/siftei_kohen`. 9 rows count, 18 clashing pairs. Features named in its rows' conditions: `pair`, `law`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_rashba_check` (ein in `general_rule`, per own words, maskana) [plain-text condition, not read: 'Where the matter can be found out, one must check.']; `p_rashba_door` (yesh in `open_door_israelite`, per own words, maskana) [plain-text condition, not read: 'Because the case cannot come before the court except with both doubts at once: she was never forbidden by the first one.']; `p_rashba_egg` (ein in `doubtful_egg_mixed`, per own words, maskana) [where pair is body_mix]; `p_rashba_ketuba` (ein in `open_door_ketuba`, per own words, maskana) [where law is money]; `p_rashba_kohen` (ein in `open_door_kohen`, per own words, maskana) [plain-text condition, not read: 'The second doubt is a rare event that she does not claim.']; `p_rashba_matir` (yesh in `matir_second_mixture`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'The second mixture is permitted even for a thing that will become permitted.']; `p_rashba_rule` (yesh in `general_rule`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'Even against a prior status of being forbidden, since a double doubt is as strong as a majority.']; `p_rashba_three` (ein in `open_door_under_three`, per own words, maskana) [where pair is one_name]; `p_rashba_trefa` (ein in `doubtful_trefa_mixed`, per own words, maskana) [where pair is body_mix].

Sources: Rashba on Chullin 53b:1; Rashba on Beitzah 3b:3; Rashba on Ketubot 9a:5; Rashba on Ketubot 9a:4; Beit Yosef, Yoreh De'ah 110:23:1; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:50:1; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:64:2.

### Rashba (R. Shlomo b. Aderet), as Tur (R. Yaakov b. Asher) reads it

Frame `rashba/tur`. 8 rows count, 12 clashing pairs. Features named in its rows' conditions: `pair`, `law`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {pair, prior}: fits if filled (6 values): `doubtful_egg_mixed.prior` = none, `doubtful_trefa_mixed.prior` = none, `general_rule.pair` = mixtures, `open_door_ketuba.pair` = mixtures, `open_door_kohen.pair` = body_mix, `shop_piece_mixed.prior` = forbidden
- {reversible}: fits if filled (8 values): `doubtful_egg_mixed.reversible` = yes, `doubtful_trefa_mixed.reversible` = yes, `general_rule.reversible` = yes, `open_door_israelite.reversible` = no, `open_door_ketuba.reversible` = yes, `open_door_kohen.reversible` = yes, `open_door_under_three.reversible` = yes, `shop_piece_mixed.reversible` = no
- {prior, matir}: fits if filled (8 values): `doubtful_egg_mixed.prior` = forbidden, `doubtful_trefa_mixed.prior` = forbidden, `general_rule.prior` = forbidden, `open_door_israelite.matir` = no, `open_door_ketuba.prior` = forbidden, `open_door_kohen.matir` = yes, `open_door_under_three.matir` = yes, `shop_piece_mixed.prior` = none

Rows: `p_rashba_check` (ein in `general_rule`, per own words, maskana) [plain-text condition, not read: 'Where the matter can be found out, one must check.']; `p_rashba_door` (yesh in `open_door_israelite`, per own words, maskana) [plain-text condition, not read: 'Because the case cannot come before the court except with both doubts at once: she was never forbidden by the first one.']; `p_rashba_egg` (ein in `doubtful_egg_mixed`, per own words, maskana) [where pair is body_mix]; `p_rashba_ketuba` (ein in `open_door_ketuba`, per own words, maskana) [where law is money]; `p_rashba_kohen` (ein in `open_door_kohen`, per own words, maskana) [plain-text condition, not read: 'The second doubt is a rare event that she does not claim.']; `p_rashba_shop` (yesh in `shop_piece_mixed`, per Tur (R. Yaakov b. Asher), maskana); `p_rashba_three` (ein in `open_door_under_three`, per own words, maskana) [where pair is one_name]; `p_rashba_trefa` (ein in `doubtful_trefa_mixed`, per own words, maskana) [where pair is body_mix].

Sources: Rashba on Chullin 53b:1; Rashba on Beitzah 3b:3; Rashba on Ketubot 9a:5; Rashba on Ketubot 9a:4; Tur, Yoreh Deah 110:1.

### Rashba (R. Shlomo b. Aderet), as Taz (Turei Zahav, R. David HaLevi Segal) reads it

Frame `rashba/turei_zahav`. 8 rows count, 7 clashing pairs. Features named in its rows' conditions: `pair`, `law`.
Under those features: fits if filled: `general_rule.pair` = body_mix, `open_door_kohen.pair` = body_mix.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {pair}: fits if filled (4 values): `general_rule.pair` = body_mix, `nicked_knife.pair` = body_mix, `open_door_ketuba.pair` = body_mix, `open_door_kohen.pair` = body_mix
- {law, matir}: fits if filled (4 values): `general_rule.law` = blessing, `open_door_israelite.matir` = no, `open_door_kohen.matir` = yes, `open_door_under_three.matir` = yes
- {prior, matir}: fits if filled (6 values): `doubtful_trefa_mixed.prior` = forbidden, `general_rule.prior` = forbidden, `open_door_israelite.matir` = no, `open_door_ketuba.prior` = forbidden, `open_door_kohen.matir` = yes, `open_door_under_three.matir` = yes
- {reversible}: fits if filled (8 values): `doubtful_egg_mixed.reversible` = no, `doubtful_trefa_mixed.reversible` = no, `general_rule.reversible` = no, `nicked_knife.reversible` = no, `open_door_israelite.reversible` = yes, `open_door_ketuba.reversible` = no, `open_door_kohen.reversible` = no, `open_door_under_three.reversible` = no

Rows: `p_rashba_check` (ein in `general_rule`, per own words, maskana) [plain-text condition, not read: 'Where the matter can be found out, one must check.']; `p_rashba_door` (yesh in `open_door_israelite`, per own words, maskana) [plain-text condition, not read: 'Because the case cannot come before the court except with both doubts at once: she was never forbidden by the first one.']; `p_rashba_egg` (ein in `doubtful_egg_mixed`, per own words, maskana) [where pair is body_mix]; `p_rashba_ketuba` (ein in `open_door_ketuba`, per own words, maskana) [where law is money]; `p_rashba_knife` (ein in `nicked_knife`, per Taz (Turei Zahav, R. David HaLevi Segal), maskana) [plain-text condition, not read: 'Only where the doubts are about the slaughter itself: the animal has not surely left the very prohibition it was in.']; `p_rashba_kohen` (ein in `open_door_kohen`, per own words, maskana) [plain-text condition, not read: 'The second doubt is a rare event that she does not claim.']; `p_rashba_three` (ein in `open_door_under_three`, per own words, maskana) [where pair is one_name]; `p_rashba_trefa` (ein in `doubtful_trefa_mixed`, per own words, maskana) [where pair is body_mix].

Sources: Rashba on Chullin 53b:1; Rashba on Beitzah 3b:3; Rashba on Ketubot 9a:5; Turei Zahav on Shulchan Arukh, Yoreh De'ah 110:15; Rashba on Ketubot 9a:4.

### Rema (R. Moshe Isserles), plain reading

Frame `rema/plain`. 10 rows count, 29 clashing pairs. Features named in its rows' conditions: none.
Plain-text splits it cannot place: `p_rema_matir`, `p_rema_grain`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {pair, prior}: fits if filled (5 values): `issa_daughter.pair` = one_name, `mouse_in_fat.prior` = forbidden, `new_crop.prior` = forbidden, `twin_goats.pair` = body_mix, `wound_blood.prior` = forbidden
- {pair, reversible}: fits if filled (6 values): `cheese_sircha.reversible` = yes, `issa_daughter.pair` = one_name, `mouse_in_fat.reversible` = no, `new_crop.reversible` = no, `twin_goats.pair` = body_mix, `wound_blood.reversible` = no
- {pair, matir}: fits if filled (6 values): `broken_wing.matir` = yes, `cheese_sircha.matir` = no, `issa_daughter.pair` = one_name, `mouse_in_fat.matir` = yes, `twin_goats.pair` = body_mix, `wound_blood.matir` = yes
- {law, prior}: fits if filled (6 values): `doubtful_trefa_mixed.prior` = none, `mouse_in_fat.prior` = forbidden, `new_crop.prior` = forbidden, `shop_piece_mixed.prior` = none, `third_mixture_at_once.prior` = none, `twin_goats.prior` = none
- {law, matir}: fits if filled (6 values): `broken_wing.matir` = yes, `cheese_sircha.matir` = no, `mouse_in_fat.matir` = yes, `shop_piece_mixed.matir` = no, `third_mixture_at_once.matir` = no, `twin_goats.matir` = no
- {law, reversible}: fits if filled (7 values): `cheese_sircha.reversible` = yes, `doubtful_trefa_mixed.reversible` = yes, `mouse_in_fat.reversible` = no, `new_crop.reversible` = no, `shop_piece_mixed.reversible` = yes, `third_mixture_at_once.reversible` = yes, `twin_goats.reversible` = yes
- {prior, reversible}: fits if filled (9 values): `cheese_sircha.reversible` = yes, `doubtful_trefa_mixed.prior` = permitted, `issa_daughter.reversible` = no, `mouse_in_fat.prior` = forbidden, `new_crop.prior` = forbidden, `shop_piece_mixed.prior` = permitted, `third_mixture_at_once.prior` = permitted, `twin_goats.prior` = permitted, `wound_blood.prior` = forbidden
- {prior, matir}: fits if filled (9 values): `cheese_sircha.matir` = yes, `doubtful_trefa_mixed.prior` = permitted, `issa_daughter.matir` = no, `mouse_in_fat.prior` = forbidden, `new_crop.prior` = forbidden, `shop_piece_mixed.prior` = permitted, `third_mixture_at_once.prior` = permitted, `twin_goats.prior` = permitted, `wound_blood.prior` = forbidden
- {reversible, matir}: fits if filled (12 values): `broken_wing.matir` = yes, `cheese_sircha.matir` = no, `issa_daughter.matir` = yes, `issa_daughter.reversible` = yes, `mouse_in_fat.matir` = yes, `mouse_in_fat.reversible` = no, `new_crop.reversible` = no, `shop_piece_mixed.matir` = no, `third_mixture_at_once.matir` = no, `twin_goats.matir` = no, `wound_blood.matir` = yes, `wound_blood.reversible` = no

Rows: `p_rema_all` (ein in `third_mixture_at_once`, per own words, maskana) [plain-text condition, not read: 'Not all of them by one person, when what was mixed was surely forbidden.']; `p_rema_cheese` (ein in `cheese_sircha`, per own words, maskana) [plain-text condition, not read: 'Milk of the last three days, unless the loss would be great.']; `p_rema_daughter` (safek in `issa_daughter`, per own words, maskana) [plain-text condition, not read: 'He brings two views. One forbids her even after the fact, for want of a prior status. The other makes no difference between her and the widow: 'ויש מקילין'.']; `p_rema_goats` (ein in `twin_goats`, per own words, maskana) [plain-text condition, not read: 'Where goats often give milk without having borne.']; `p_rema_mouse` (yesh in `mouse_in_fat`, per own words, maskana) [plain-text condition, not read: 'The place around it is cut away and the rest is permitted, where no hot fat was poured on it and the fat came before us hard.']; `p_rema_new` (yesh in `new_crop`, per own words, maskana) [plain-text condition, not read: 'Ordinary grain. Not where such grain is surely sown after Pesach and most does not come from elsewhere.']; `p_rema_shop` (ein in `shop_piece_mixed`, per own words, maskana) [plain-text condition, not read: 'Where the first doubt is one that the Torah forbids, and only the mixture is added to it.']; `p_rema_trefa` (ein in `doubtful_trefa_mixed`, per own words, maskana) [plain-text condition, not read: 'Where the first doubt is one that the Torah forbids, and nothing more can be said except that it was mixed.']; `p_rema_wing` (yesh in `broken_wing`, per own words, maskana) [plain-text condition, not read: 'When there are two doubts whether anything is forbidden at all, and both became known together. It holds even in Torah law, even against a prior status, and even though the lung could be checked.']; `p_rema_wound` (yesh in `wound_blood`, per own words, maskana) [plain-text condition, not read: 'Not if the blood is known to come from the womb, not at the time of her period, and not at the thirty-day interval.'].

Sources: Shulchan Arukh, Yoreh De'ah 110:8; Shulchan Arukh, Yoreh De'ah 81:2; Shulchan Arukh, Even HaEzer 2:5; Shulchan Arukh, Yoreh De'ah 316:3; Shulchan Arukh, Yoreh De'ah 104:2; Shulchan Arukh, Yoreh De'ah 293:3; Shulchan Arukh, Yoreh De'ah 110:4; Shulchan Arukh, Yoreh De'ah 110:9; Shulchan Arukh, Yoreh De'ah 187:5.

### Rema (R. Moshe Isserles), as Shach (R. Shabtai HaKohen) reads it

Frame `rema/siftei_kohen`. 11 rows count, 35 clashing pairs. Features named in its rows' conditions: none.
Plain-text splits it cannot place: `p_rema_matir`, `p_rema_grain`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {pair, prior}: fits if filled (5 values): `issa_daughter.pair` = one_name, `mouse_in_fat.prior` = forbidden, `new_crop.prior` = forbidden, `twin_goats.pair` = body_mix, `wound_blood.prior` = forbidden
- {law, prior}: fits if filled (6 values): `doubtful_trefa_mixed.prior` = none, `mouse_in_fat.prior` = forbidden, `new_crop.prior` = forbidden, `shop_piece_mixed.prior` = none, `third_mixture_at_once.prior` = none, `twin_goats.prior` = none
- {law, matir}: fits if filled (6 values): `broken_wing.matir` = yes, `cheese_sircha.matir` = no, `mouse_in_fat.matir` = yes, `shop_piece_mixed.matir` = no, `third_mixture_at_once.matir` = no, `twin_goats.matir` = no
- {pair, reversible}: fits if filled (7 values): `cheese_sircha.reversible` = yes, `issa_daughter.pair` = one_name, `man_woman_bowl.reversible` = no, `mouse_in_fat.reversible` = no, `new_crop.reversible` = no, `twin_goats.pair` = body_mix, `wound_blood.reversible` = no
- {pair, matir}: fits if filled (7 values): `broken_wing.matir` = yes, `cheese_sircha.matir` = no, `issa_daughter.pair` = one_name, `man_woman_bowl.matir` = yes, `mouse_in_fat.matir` = yes, `twin_goats.pair` = body_mix, `wound_blood.matir` = yes
- {law, reversible}: fits if filled (7 values): `cheese_sircha.reversible` = yes, `doubtful_trefa_mixed.reversible` = yes, `mouse_in_fat.reversible` = no, `new_crop.reversible` = no, `shop_piece_mixed.reversible` = yes, `third_mixture_at_once.reversible` = yes, `twin_goats.reversible` = yes
- {prior, matir}: fits if filled (12 values): `cheese_sircha.matir` = no, `doubtful_trefa_mixed.prior` = none, `issa_daughter.matir` = yes, `mouse_in_fat.prior` = forbidden, `new_crop.prior` = forbidden, `shop_piece_mixed.matir` = no, `shop_piece_mixed.prior` = none, `third_mixture_at_once.matir` = no, `third_mixture_at_once.prior` = none, `twin_goats.matir` = no, `twin_goats.prior` = none, `wound_blood.prior` = forbidden
- {prior, reversible}: fits if filled (13 values): `cheese_sircha.reversible` = yes, `doubtful_trefa_mixed.prior` = forbidden, `doubtful_trefa_mixed.reversible` = yes, `issa_daughter.reversible` = no, `mouse_in_fat.prior` = permitted, `new_crop.prior` = permitted, `shop_piece_mixed.prior` = forbidden, `shop_piece_mixed.reversible` = yes, `third_mixture_at_once.prior` = forbidden, `third_mixture_at_once.reversible` = yes, `twin_goats.prior` = forbidden, `twin_goats.reversible` = yes, `wound_blood.prior` = permitted
- {reversible, matir}: fits if filled (14 values): `broken_wing.matir` = yes, `cheese_sircha.matir` = no, `issa_daughter.matir` = yes, `issa_daughter.reversible` = yes, `man_woman_bowl.matir` = yes, `man_woman_bowl.reversible` = no, `mouse_in_fat.matir` = yes, `mouse_in_fat.reversible` = no, `new_crop.reversible` = no, `shop_piece_mixed.matir` = no, `third_mixture_at_once.matir` = no, `twin_goats.matir` = no, `wound_blood.matir` = yes, `wound_blood.reversible` = no

Rows: `p_rema_all` (ein in `third_mixture_at_once`, per own words, maskana) [plain-text condition, not read: 'Not all of them by one person, when what was mixed was surely forbidden.']; `p_rema_bowl` (yesh in `man_woman_bowl`, per Shach (R. Shabtai HaKohen), maskana); `p_rema_cheese` (ein in `cheese_sircha`, per own words, maskana) [plain-text condition, not read: 'Milk of the last three days, unless the loss would be great.']; `p_rema_daughter` (safek in `issa_daughter`, per own words, maskana) [plain-text condition, not read: 'He brings two views. One forbids her even after the fact, for want of a prior status. The other makes no difference between her and the widow: 'ויש מקילין'.']; `p_rema_goats` (ein in `twin_goats`, per own words, maskana) [plain-text condition, not read: 'Where goats often give milk without having borne.']; `p_rema_mouse` (yesh in `mouse_in_fat`, per own words, maskana) [plain-text condition, not read: 'The place around it is cut away and the rest is permitted, where no hot fat was poured on it and the fat came before us hard.']; `p_rema_new` (yesh in `new_crop`, per own words, maskana) [plain-text condition, not read: 'Ordinary grain. Not where such grain is surely sown after Pesach and most does not come from elsewhere.']; `p_rema_shop` (ein in `shop_piece_mixed`, per own words, maskana) [plain-text condition, not read: 'Where the first doubt is one that the Torah forbids, and only the mixture is added to it.']; `p_rema_trefa` (ein in `doubtful_trefa_mixed`, per own words, maskana) [plain-text condition, not read: 'Where the first doubt is one that the Torah forbids, and nothing more can be said except that it was mixed.']; `p_rema_wing` (yesh in `broken_wing`, per own words, maskana) [plain-text condition, not read: 'When there are two doubts whether anything is forbidden at all, and both became known together. It holds even in Torah law, even against a prior status, and even though the lung could be checked.']; `p_rema_wound` (yesh in `wound_blood`, per own words, maskana) [plain-text condition, not read: 'Not if the blood is known to come from the womb, not at the time of her period, and not at the thirty-day interval.'].

Sources: Shulchan Arukh, Yoreh De'ah 110:8; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 191:6:1; Shulchan Arukh, Yoreh De'ah 191:1; Shulchan Arukh, Yoreh De'ah 81:2; Shulchan Arukh, Even HaEzer 2:5; Shulchan Arukh, Yoreh De'ah 316:3; Shulchan Arukh, Yoreh De'ah 104:2; Shulchan Arukh, Yoreh De'ah 293:3; Shulchan Arukh, Yoreh De'ah 110:4; Shulchan Arukh, Yoreh De'ah 110:9; Shulchan Arukh, Yoreh De'ah 187:5.

### Rosh (R. Asher b. Yechiel), plain reading

Frame `rosh/plain`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: `prior`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {law}: fits as recorded
- {pair}: fits if filled (1 value): `issa_daughter.pair` = body_mix
- {reversible}: fits if filled (5 values): `cheese_sircha.reversible` = no, `gentile_vessels.reversible` = no, `issa_daughter.reversible` = yes, `open_door_israelite.reversible` = no, `thieves_barrels.reversible` = no
- {matir}: fits if filled (5 values): `cheese_sircha.matir` = no, `gentile_vessels.matir` = no, `issa_daughter.matir` = yes, `open_door_israelite.matir` = no, `thieves_barrels.matir` = no

Rows: `p_harosh_daughter` (ein in `issa_daughter`, per own words, maskana) [where prior is none]; `p_rosh_cheese` (yesh in `cheese_sircha`, per own words, maskana); `p_rosh_door` (yesh in `open_door_israelite`, per own words, maskana); `p_rosh_thieves` (yesh in `thieves_barrels`, per own words, maskana); `p_rosh_vessels` (yesh in `gentile_vessels`, per own words, maskana).

Sources: Tosafot HaRosh on Kiddushin 75a:5; Rosh on Chullin 1:16:1; Rosh on Ketubot 1:18:1; Rosh on Avodah Zarah 5:19:1; Rosh on Avodah Zarah 2:35:1.

### Rosh (R. Asher b. Yechiel), as Shach (R. Shabtai HaKohen) reads it

Frame `rosh/siftei_kohen`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `pair`, `prior`, `matir`.
Under those features: fits if filled: `issa_daughter.pair` = body_mix.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {pair}: fits if filled (1 value): `issa_daughter.pair` = body_mix
- {matir}: fits if filled (5 values): `cheese_sircha.matir` = no, `gentile_vessels.matir` = no, `issa_daughter.matir` = yes, `open_door_israelite.matir` = no, `thieves_barrels.matir` = no
- {law, prior}: fits if filled (2 values): `gentile_vessels.prior` = none, `matir_second_mixture.prior` = forbidden
- {reversible}: fits if filled (6 values): `cheese_sircha.reversible` = yes, `gentile_vessels.reversible` = yes, `issa_daughter.reversible` = no, `matir_second_mixture.reversible` = no, `open_door_israelite.reversible` = yes, `thieves_barrels.reversible` = yes

Rows: `p_harosh_daughter` (ein in `issa_daughter`, per own words, maskana) [where prior is none]; `p_rosh_cheese` (yesh in `cheese_sircha`, per own words, maskana); `p_rosh_door` (yesh in `open_door_israelite`, per own words, maskana); `p_rosh_matir` (ein in `matir_second_mixture`, per Shach (R. Shabtai HaKohen), maskana) [where matir is yes, pair is body_mix/mixtures]; `p_rosh_thieves` (yesh in `thieves_barrels`, per own words, maskana); `p_rosh_vessels` (yesh in `gentile_vessels`, per own words, maskana).

Sources: Tosafot HaRosh on Kiddushin 75a:5; Rosh on Chullin 1:16:1; Rosh on Ketubot 1:18:1; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:56:1; Rosh on Avodah Zarah 5:19:1; Rosh on Avodah Zarah 2:35:1.

### Rosh (R. Asher b. Yechiel), as Tur (R. Yaakov b. Asher) reads it

Frame `rosh/tur`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `prior`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {law}: fits as recorded
- {pair}: fits if filled (1 value): `issa_daughter.pair` = body_mix
- {matir}: fits if filled (5 values): `cheese_sircha.matir` = yes, `gentile_vessels.matir` = yes, `issa_daughter.matir` = no, `open_door_israelite.matir` = yes, `thieves_barrels.matir` = yes
- {reversible}: fits if filled (6 values): `cheese_sircha.reversible` = no, `gentile_vessels.reversible` = no, `issa_daughter.reversible` = yes, `new_crop.reversible` = no, `open_door_israelite.reversible` = no, `thieves_barrels.reversible` = no

Rows: `p_harosh_daughter` (ein in `issa_daughter`, per own words, maskana) [where prior is none]; `p_rosh_cheese` (yesh in `cheese_sircha`, per own words, maskana); `p_rosh_door` (yesh in `open_door_israelite`, per own words, maskana); `p_rosh_new` (yesh in `new_crop`, per Tur (R. Yaakov b. Asher), maskana); `p_rosh_thieves` (yesh in `thieves_barrels`, per own words, maskana); `p_rosh_vessels` (yesh in `gentile_vessels`, per own words, maskana).

Sources: Tosafot HaRosh on Kiddushin 75a:5; Rosh on Chullin 1:16:1; Rosh on Ketubot 1:18:1; Tur, Yoreh Deah 293:1; Rosh on Avodah Zarah 5:19:1; Rosh on Avodah Zarah 2:35:1.

### Shmuel, plain reading

Frame `shmuel/plain`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `law`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {pair, law}: fits as recorded
- {prior}: fits if filled (4 values): `badan_pomegranates.prior` = none, `idol_cup.prior` = forbidden, `idol_ring_split.prior` = forbidden, `thieves_barrels.prior` = none
- {reversible}: fits if filled (4 values): `badan_pomegranates.reversible` = yes, `idol_cup.reversible` = no, `idol_ring_split.reversible` = no, `thieves_barrels.reversible` = yes
- {matir}: fits if filled (4 values): `badan_pomegranates.matir` = yes, `idol_cup.matir` = no, `idol_ring_split.matir` = no, `thieves_barrels.matir` = yes

Rows: `p_shmuel_badan` (yesh in `badan_pomegranates`, per the Gemara, maskana) [plain-text condition, not read: 'Outside idolatry.']; `p_shmuel_cup` (ein in `idol_cup`, per own words, maskana) [where law is idolatry]; `p_shmuel_ring` (ein in `idol_ring_split`, per own words, maskana) [where law is idolatry]; `p_shmuel_thieves` (yesh in `thieves_barrels`, per the Gemara, maskana).

Sources: Zevachim 74a:15; Zevachim 74a:9; Avodah Zarah 70a:13.

### Shmuel, as Rashba (R. Shlomo b. Aderet) reads it

Frame `shmuel/rashba`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `law`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {pair, law}: fits as recorded
- {prior}: fits if filled (5 values): `badan_pomegranates.prior` = none, `idol_cup.prior` = forbidden, `idol_ring_split.prior` = forbidden, `open_door_ketuba.prior` = forbidden, `thieves_barrels.prior` = none
- {reversible}: fits if filled (5 values): `badan_pomegranates.reversible` = yes, `idol_cup.reversible` = no, `idol_ring_split.reversible` = no, `open_door_ketuba.reversible` = no, `thieves_barrels.reversible` = yes
- {matir}: fits if filled (5 values): `badan_pomegranates.matir` = yes, `idol_cup.matir` = no, `idol_ring_split.matir` = no, `open_door_ketuba.matir` = no, `thieves_barrels.matir` = yes

Rows: `p_shmuel_badan` (yesh in `badan_pomegranates`, per the Gemara, maskana) [plain-text condition, not read: 'Outside idolatry.']; `p_shmuel_cup` (ein in `idol_cup`, per own words, maskana) [where law is idolatry]; `p_shmuel_ketuba_rashba` (ein in `open_door_ketuba`, per Rashba (R. Shlomo b. Aderet), contested) [where law is money]; `p_shmuel_ring` (ein in `idol_ring_split`, per own words, maskana) [where law is idolatry]; `p_shmuel_thieves` (yesh in `thieves_barrels`, per the Gemara, maskana).

Sources: Zevachim 74a:15; Zevachim 74a:9; Rashba on Ketubot 9a:3; Ketubot 9b:5; Avodah Zarah 70a:13.

### Shmuel, as Tosafot reads it

Frame `shmuel/tosafot`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `law`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {pair, law}: fits as recorded
- {prior}: fits if filled (5 values): `badan_pomegranates.prior` = none, `idol_cup.prior` = forbidden, `idol_ring_split.prior` = forbidden, `open_door_ketuba.prior` = forbidden, `thieves_barrels.prior` = none
- {reversible}: fits if filled (5 values): `badan_pomegranates.reversible` = yes, `idol_cup.reversible` = no, `idol_ring_split.reversible` = no, `open_door_ketuba.reversible` = no, `thieves_barrels.reversible` = yes
- {matir}: fits if filled (5 values): `badan_pomegranates.matir` = yes, `idol_cup.matir` = no, `idol_ring_split.matir` = no, `open_door_ketuba.matir` = no, `thieves_barrels.matir` = yes

Rows: `p_shmuel_badan` (yesh in `badan_pomegranates`, per the Gemara, maskana) [plain-text condition, not read: 'Outside idolatry.']; `p_shmuel_cup` (ein in `idol_cup`, per own words, maskana) [where law is idolatry]; `p_shmuel_ketuba_tosafot` (ein in `open_door_ketuba`, per Tosafot, contested) [plain-text condition, not read: 'Whether she was forced is not a full doubt when it comes to giving her the ketuba, since the force may have come before the betrothal.']; `p_shmuel_ring` (ein in `idol_ring_split`, per own words, maskana) [where law is idolatry]; `p_shmuel_thieves` (yesh in `thieves_barrels`, per the Gemara, maskana).

Sources: Zevachim 74a:15; Zevachim 74a:9; Tosafot on Ketubot 9b:3:1; Ketubot 9b:5; Avodah Zarah 70a:13.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 7 rows count, 6 clashing pairs. Features named in its rows' conditions: `pair`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {prior}: fits if filled (4 values): `badan_pomegranates.prior` = none, `doubtful_trefa_mixed.prior` = forbidden, `second_day_prepared.prior` = none, `shop_piece_mixed.prior` = none
- {matir}: fits if filled (5 values): `badan_pomegranates.matir` = yes, `cheese_sircha.matir` = yes, `issa_widow.matir` = yes, `open_door_israelite.matir` = yes, `shop_piece_mixed.matir` = yes
- {reversible}: fits if filled (7 values): `badan_pomegranates.reversible` = no, `cheese_sircha.reversible` = no, `doubtful_trefa_mixed.reversible` = yes, `issa_widow.reversible` = no, `open_door_israelite.reversible` = no, `second_day_prepared.reversible` = no, `shop_piece_mixed.reversible` = no

Rows: `p_sa_badan` (yesh in `badan_pomegranates`, per own words, maskana) [plain-text condition, not read: 'Only the third mixture.']; `p_sa_cheese` (yesh in `cheese_sircha`, per own words, contested); `p_sa_door` (yesh in `open_door_israelite`, per own words, maskana); `p_sa_second_day` (yesh in `second_day_prepared`, per own words, maskana); `p_sa_shop` (yesh in `shop_piece_mixed`, per own words, maskana) [plain-text condition, not read: 'Once it was mixed with a majority of others.']; `p_sa_trefa` (ein in `doubtful_trefa_mixed`, per own words, maskana) [where pair is body_mix]; `p_sa_widow` (yesh in `issa_widow`, per own words, maskana) [plain-text condition, not read: 'After the fact: at first she is forbidden to a kohen.'].

Sources: Shulchan Arukh, Yoreh De'ah 110:8; Shulchan Arukh, Yoreh De'ah 81:2; Shulchan Arukh, Even HaEzer 6:14; Shulchan Arukh, Orach Chayim 497:4; Shulchan Arukh, Yoreh De'ah 110:4; Shulchan Arukh, Yoreh De'ah 110:9; Shulchan Arukh, Even HaEzer 2:5.

### Shulchan Arukh (R. Yosef Karo), as Mishnah Berurah (R. Yisrael Meir Kagan) reads it

Frame `shulchan_arukh/mishnah_berurah`. 8 rows count, 7 clashing pairs. Features named in its rows' conditions: `pair`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {prior}: fits if filled (5 values): `badan_pomegranates.prior` = none, `doubtful_trefa_mixed.prior` = forbidden, `omer_missed_day.prior` = none, `second_day_prepared.prior` = none, `shop_piece_mixed.prior` = none
- {matir}: fits if filled (6 values): `badan_pomegranates.matir` = yes, `cheese_sircha.matir` = yes, `issa_widow.matir` = yes, `omer_missed_day.matir` = yes, `open_door_israelite.matir` = yes, `shop_piece_mixed.matir` = yes
- {reversible}: fits if filled (8 values): `badan_pomegranates.reversible` = no, `cheese_sircha.reversible` = no, `doubtful_trefa_mixed.reversible` = yes, `issa_widow.reversible` = no, `omer_missed_day.reversible` = no, `open_door_israelite.reversible` = no, `second_day_prepared.reversible` = no, `shop_piece_mixed.reversible` = no

Rows: `p_sa_badan` (yesh in `badan_pomegranates`, per own words, maskana) [plain-text condition, not read: 'Only the third mixture.']; `p_sa_cheese` (yesh in `cheese_sircha`, per own words, contested); `p_sa_door` (yesh in `open_door_israelite`, per own words, maskana); `p_sa_omer` (yesh in `omer_missed_day`, per Mishnah Berurah (R. Yisrael Meir Kagan), maskana); `p_sa_second_day` (yesh in `second_day_prepared`, per own words, maskana); `p_sa_shop` (yesh in `shop_piece_mixed`, per own words, maskana) [plain-text condition, not read: 'Once it was mixed with a majority of others.']; `p_sa_trefa` (ein in `doubtful_trefa_mixed`, per own words, maskana) [where pair is body_mix]; `p_sa_widow` (yesh in `issa_widow`, per own words, maskana) [plain-text condition, not read: 'After the fact: at first she is forbidden to a kohen.'].

Sources: Shulchan Arukh, Yoreh De'ah 110:8; Shulchan Arukh, Yoreh De'ah 81:2; Shulchan Arukh, Even HaEzer 6:14; Shulchan Arukh, Orach Chayim 489:8; Mishnah Berurah 489:38; Shulchan Arukh, Orach Chayim 497:4; Shulchan Arukh, Yoreh De'ah 110:4; Shulchan Arukh, Yoreh De'ah 110:9; Shulchan Arukh, Even HaEzer 2:5.

### Shulchan Arukh (R. Yosef Karo), as Shach (R. Shabtai HaKohen) reads it

Frame `shulchan_arukh/siftei_kohen`. 9 rows count, 8 clashing pairs. Features named in its rows' conditions: `pair`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {prior}: fits if filled (6 values): `badan_pomegranates.prior` = none, `doubtful_trefa_mixed.prior` = forbidden, `gentile_vessels.prior` = none, `idol_cup.prior` = none, `second_day_prepared.prior` = none, `shop_piece_mixed.prior` = none
- {matir}: fits if filled (7 values): `badan_pomegranates.matir` = yes, `cheese_sircha.matir` = yes, `gentile_vessels.matir` = yes, `idol_cup.matir` = yes, `issa_widow.matir` = yes, `open_door_israelite.matir` = yes, `shop_piece_mixed.matir` = yes
- {reversible}: fits if filled (9 values): `badan_pomegranates.reversible` = no, `cheese_sircha.reversible` = no, `doubtful_trefa_mixed.reversible` = yes, `gentile_vessels.reversible` = no, `idol_cup.reversible` = no, `issa_widow.reversible` = no, `open_door_israelite.reversible` = no, `second_day_prepared.reversible` = no, `shop_piece_mixed.reversible` = no

Rows: `p_sa_badan` (yesh in `badan_pomegranates`, per own words, maskana) [plain-text condition, not read: 'Only the third mixture.']; `p_sa_cheese_shakh` (yesh in `cheese_sircha`, per Shach (R. Shabtai HaKohen), contested) [plain-text condition, not read: 'Only milk drawn more than three days before the slaughter.']; `p_sa_cup` (yesh in `idol_cup`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'Only the last group: one from the first mixture fell among two others, and then one of those three among two more.']; `p_sa_door` (yesh in `open_door_israelite`, per own words, maskana); `p_sa_second_day` (yesh in `second_day_prepared`, per own words, maskana); `p_sa_shop` (yesh in `shop_piece_mixed`, per own words, maskana) [plain-text condition, not read: 'Once it was mixed with a majority of others.']; `p_sa_trefa` (ein in `doubtful_trefa_mixed`, per own words, maskana) [where pair is body_mix]; `p_sa_vessels` (yesh in `gentile_vessels`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'After the fact: one may not set out to use them.']; `p_sa_widow` (yesh in `issa_widow`, per own words, maskana) [plain-text condition, not read: 'After the fact: at first she is forbidden to a kohen.'].

Sources: Shulchan Arukh, Yoreh De'ah 110:8; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 81:9:1; Shulchan Arukh, Yoreh De'ah 140:1; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:52:1; Shulchan Arukh, Even HaEzer 6:14; Shulchan Arukh, Orach Chayim 497:4; Shulchan Arukh, Yoreh De'ah 110:4; Shulchan Arukh, Yoreh De'ah 110:9; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 122:4:1; Shulchan Arukh, Yoreh De'ah 122:6; Shulchan Arukh, Even HaEzer 2:5.

### Shach (R. Shabtai HaKohen), plain reading

Frame `siftei_kohen/plain`. 10 rows count, 25 clashing pairs. Features named in its rows' conditions: `pair`.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_shakh_reverse`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {pair, prior}: fits if filled (5 values): `general_rule.pair` = mixtures, `lion_claw.prior` = forbidden, `nicked_knife.pair` = body_mix, `slipped_joint.prior` = none, `wound_blood.prior` = none
- {prior, reversible}: fits if filled (8 values): `badan_pomegranates.prior` = none, `doubtful_trefa_mixed.prior` = permitted, `general_rule.prior` = none, `lion_claw.prior` = forbidden, `nicked_knife.reversible` = yes, `slipped_joint.prior` = permitted, `third_mixture_at_once.prior` = none, `wound_blood.prior` = permitted
- {matir}: fits if filled (9 values): `badan_pomegranates.matir` = yes, `broken_wing.matir` = yes, `general_rule.matir` = yes, `lion_claw.matir` = yes, `nicked_knife.matir` = no, `open_door_under_three.matir` = no, `slipped_joint.matir` = no, `third_mixture_at_once.matir` = yes, `wound_blood.matir` = no

Rows: `p_shakh_all` (yesh in `third_mixture_at_once`, per own words, maskana) [plain-text condition, not read: 'The third mixture.']; `p_shakh_badan` (yesh in `badan_pomegranates`, per own words, maskana) [plain-text condition, not read: 'Already the second mixture, against the Shulchan Arukh, in a case of great loss and the like, and only if one does not eat all of it at once.']; `p_shakh_joint` (ein in `slipped_joint`, per own words, maskana) [plain-text condition, not read: 'A doubt that comes from lack of knowledge does not count, neither alone nor as one of two.']; `p_shakh_knife` (ein in `nicked_knife`, per own words, maskana) [plain-text condition, not read: 'Where the doubt is about the slaughter itself. Where it is about something else, such as a broken wing, two doubts do permit.']; `p_shakh_lion` (yesh in `lion_claw`, per own words, maskana) [plain-text condition, not read: 'Even though it cannot be put in either order, because the first doubt is whether anything happened at all.']; `p_shakh_rule` (yesh in `general_rule`, per own words, maskana) [plain-text condition, not read: 'Only a double doubt already set out in the sources, or one just like it, or where there are other grounds to permit. We should not make up new ones.']; `p_shakh_three` (ein in `open_door_under_three`, per own words, maskana) [where pair is one_name]; `p_shakh_trefa` (ein in `doubtful_trefa_mixed`, per own words, maskana) [plain-text condition, not read: 'Where the first doubt is one that the Torah forbids, even if both doubts became known together.']; `p_shakh_wing` (yesh in `broken_wing`, per own words, maskana) [plain-text condition, not read: 'But where the lung is before us and nothing is lost by it, one must check.']; `p_shakh_wound` (ein in `wound_blood`, per own words, maskana) [plain-text condition, not read: 'One can say at once 'perhaps it is menstrual blood', so these two do not count as a double doubt.'].

Sources: Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:53:1; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:50:1; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 55:4:1; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:64:4; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:63:15; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:66:3; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:63:12; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:63:1; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 110:66:2; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 187:22:1.

### Tosafot, plain reading

Frame `tosafot/plain`. 8 rows count, 15 clashing pairs. Features named in its rows' conditions: `pair`.
Under those features: fits if filled: `general_rule.pair` = body_mix, `kohen_pit.pair` = grounds, `open_door_kohen.pair` = body_mix.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {pair}: fits if filled (3 values): `general_rule.pair` = body_mix, `kohen_pit.pair` = grounds, `open_door_kohen.pair` = body_mix
- {law}: fits if filled (1 value): `general_rule.law` = blessing
- {prior}: fits if filled (5 values): `general_rule.prior` = permitted, `gentile_vessels.prior` = forbidden, `idol_cup.prior` = forbidden, `kohen_pit.prior` = forbidden, `third_mixture_at_once.prior` = forbidden
- {reversible}: fits if filled (8 values): `cheese_sircha.reversible` = yes, `general_rule.reversible` = no, `gentile_vessels.reversible` = yes, `idol_cup.reversible` = yes, `kohen_pit.reversible` = yes, `open_door_kohen.reversible` = no, `open_door_under_three.reversible` = no, `third_mixture_at_once.reversible` = yes
- {matir}: fits if filled (8 values): `cheese_sircha.matir` = yes, `general_rule.matir` = no, `gentile_vessels.matir` = yes, `idol_cup.matir` = yes, `kohen_pit.matir` = yes, `open_door_kohen.matir` = no, `open_door_under_three.matir` = no, `third_mixture_at_once.matir` = yes

Rows: `p_tosafot_all` (yesh in `third_mixture_at_once`, per own words, maskana) [plain-text condition, not read: 'The third mixture and on, not the second.']; `p_tosafot_cheese` (yesh in `cheese_sircha`, per own words, maskana); `p_tosafot_contradict` (ein in `general_rule`, per own words, maskana) [plain-text condition, not read: 'Where the leniencies contradict each other: the leniency for one day assumes a birth, and the leniency for another assumes none.']; `p_tosafot_cup` (yesh in `idol_cup`, per own words, maskana); `p_tosafot_kohen` (ein in `open_door_kohen`, per own words, maskana) [plain-text condition, not read: 'A second doubt that she herself does not claim is not counted: had she been injured by wood, she would have said so.']; `p_tosafot_pit` (yesh in `kohen_pit`, per own words, maskana) [plain-text condition, not read: 'In a private domain, only because dragging by weasels is a likely doubt (ספק הרגיל).']; `p_tosafot_three` (ein in `open_door_under_three`, per own words, maskana) [where pair is one_name]; `p_tosafot_vessels` (yesh in `gentile_vessels`, per own words, maskana).

Sources: Tosafot on Zevachim 74a:10:1; Tosafot on Chullin 11a:15:1; Tosafot on Niddah 27a:1:1; Tosafot on Zevachim 74b:2:1; Tosafot on Ketubot 9a:3:2; Tosafot on Pesachim 9b:2:1; Tosafot on Avodah Zarah 38b:13:1.

### Tur (R. Yaakov b. Asher), plain reading

Frame `tur/plain`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: `pair`.
Under those features: fits if filled: `general_rule.pair` = grounds.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {pair}: fits if filled (1 value): `general_rule.pair` = grounds
- {prior}: fits if filled (4 values): `doubtful_trefa_mixed.prior` = forbidden, `general_rule.prior` = none, `gentile_vessels.prior` = none, `idol_cup.prior` = none
- {matir}: fits if filled (4 values): `general_rule.matir` = yes, `gentile_vessels.matir` = yes, `idol_cup.matir` = yes, `open_door_israelite.matir` = yes
- {reversible}: fits if filled (5 values): `doubtful_trefa_mixed.reversible` = yes, `general_rule.reversible` = no, `gentile_vessels.reversible` = no, `idol_cup.reversible` = no, `open_door_israelite.reversible` = no

Rows: `p_tur_cup` (yesh in `idol_cup`, per own words, maskana); `p_tur_door` (yesh in `open_door_israelite`, per own words, maskana); `p_tur_rule` (yesh in `general_rule`, per own words, maskana) [plain-text condition, not read: 'In every prohibition, even idolatry.']; `p_tur_trefa` (ein in `doubtful_trefa_mixed`, per own words, maskana) [where pair is body_mix]; `p_tur_vessels` (yesh in `gentile_vessels`, per own words, maskana) [plain-text condition, not read: 'He carries it over to our own pots.'].

Sources: Tur, Yoreh Deah 140:1; Tur, Even HaEzer 68:1; Tur, Yoreh Deah 110:1; Tur, Yoreh Deah 122:1.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `open_door_kohen.pair` | body_mix | 5 | `rashba/plain`, `rashba/beit_yosef`, `rashba/tur`, `rashba/turei_zahav`, `tosafot/plain` |
| `general_rule.pair` | body_mix | 4 | `rashba/plain`, `rashba/beit_yosef`, `rashba/turei_zahav`, `tosafot/plain` |
| `badan_pomegranates.prior` | none | 3 | `shulchan_arukh/plain`, `shulchan_arukh/mishnah_berurah`, `shulchan_arukh/siftei_kohen` |
| `doubtful_trefa_mixed.prior` | forbidden | 3 | `shulchan_arukh/plain`, `shulchan_arukh/mishnah_berurah`, `shulchan_arukh/siftei_kohen` |
| `open_door_ketuba.pair` | body_mix | 3 | `rashba/plain`, `rashba/beit_yosef`, `rashba/turei_zahav` |
| `second_day_prepared.prior` | none | 3 | `shulchan_arukh/plain`, `shulchan_arukh/mishnah_berurah`, `shulchan_arukh/siftei_kohen` |
| `shop_piece_mixed.prior` | none | 3 | `shulchan_arukh/plain`, `shulchan_arukh/mishnah_berurah`, `shulchan_arukh/siftei_kohen` |
| `teruma_not_burned.prior` | forbidden | 3 | `rambam/plain`, `rambam/kesef_mishneh #p_rambam_ring`, `rambam/kesef_mishneh #p_rambam_ring_kesef` |
| `uncovered_water.prior` | forbidden | 3 | `rambam/plain`, `rambam/kesef_mishneh #p_rambam_ring`, `rambam/kesef_mishneh #p_rambam_ring_kesef` |
| `general_rule.pair` | mixtures | 2 | `rashba/tur`, `siftei_kohen/plain` |
| `issa_daughter.pair` | one_name | 2 | `rema/plain`, `rema/siftei_kohen` |
| `mouse_in_fat.prior` | forbidden | 2 | `rema/plain`, `rema/siftei_kohen` |
| `new_crop.prior` | forbidden | 2 | `rema/plain`, `rema/siftei_kohen` |
| `nicked_knife.pair` | body_mix | 2 | `rashba/turei_zahav`, `siftei_kohen/plain` |
| `shop_piece_mixed.matir` | yes | 2 | `l_rashba_shop_trefa`, `l_sa_shop_trefa` |
| `twin_goats.pair` | body_mix | 2 | `rema/plain`, `rema/siftei_kohen` |
| `wound_blood.prior` | forbidden | 2 | `rema/plain`, `rema/siftei_kohen` |
| `blessing_small_creature.prior` | none | 1 | `mishnah_berurah/plain` |
| `doubtful_egg_mixed.prior` | none | 1 | `rashba/tur` |
| `doubtful_trefa_mixed.prior` | none | 1 | `rashba/tur` |
| `general_rule.law` | blessing | 1 | `l_rashba_status` |
| `general_rule.pair` | grounds | 1 | `tur/plain` |
| `gentile_vessels.prior` | none | 1 | `shulchan_arukh/siftei_kohen` |
| `idol_cup.prior` | none | 1 | `shulchan_arukh/siftei_kohen` |
| `idol_garment.pair` | mixtures | 1 | `meiri/plain` |
| `issa_daughter.pair` | body_mix | 1 | `rosh/siftei_kohen` |
| `issa_widow.pair` | mixtures | 1 | `meiri/plain` |
| `kohen_pit.pair` | grounds | 1 | `tosafot/plain` |
| `kohen_pit.pair` | mixtures | 1 | `meiri/plain` |
| `lion_claw.prior` | forbidden | 1 | `siftei_kohen/plain` |
| `omer_missed_day.prior` | forbidden | 1 | `mishnah_berurah/plain` |
| `omer_missed_day.prior` | none | 1 | `shulchan_arukh/mishnah_berurah` |
| `open_door_ketuba.pair` | mixtures | 1 | `rashba/tur` |
| `shop_piece_mixed.prior` | forbidden | 1 | `rashba/tur` |
| `slipped_joint.prior` | none | 1 | `siftei_kohen/plain` |
| `wound_blood.prior` | none | 1 | `siftei_kohen/plain` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_elazar_door_all` (ein in `open_door_israelite`, per the Gemara, deflected) [plain-text condition, not read: 'If his words are taken to cover every wife: she is forbidden although there are two doubts.'] in `r_elazar/plain` (the reading names no feature, so tested on the whole schema: `pair`, `law`, `prior`, `reversible`, `matir`): fits with the other rows of that reading. Sources: Ketubot 9a:1.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'A bone surely nicks a knife and hide only may, so it is one doubt against a certainty.': `p_chisda_knife_gemara`.
- 'A doubt from a mixture does not join a doubt about the egg itself.': `p_baraita_egg_rashba`.
- 'A doubt that comes from lack of knowledge does not count, neither alone nor as one of two.': `p_shakh_joint`.
- 'A second doubt that she herself does not claim is not counted: had she been injured by wood, she would have said so.': `p_tosafot_kohen`.
- 'A thing that is never lost in any amount stays forbidden through every mixture.': `p_yehuda_badan`.
- 'After the fact.': `p_meiri_widow`.
- 'After the fact: at first she is forbidden to a kohen.': `p_sa_widow`.
- 'After the fact: one may not set out to use them.': `p_sa_vessels`.
- 'After the fact: she should not marry a kohen, but if she did, she need not leave him.': `p_rambam_widow`.
- 'All the forty are permitted because the forbidden ring is presumed to be in the larger part.': `p_rambam_ring`.
- 'Already the first cups that the mixture's cup falls into.': `p_rambam_cup`.
- 'Already the middle three.': `p_shimon_badan_rashi`.
- 'Already the second mixture, against the Shulchan Arukh, in a case of great loss and the like, and only if one does not eat all of it at once.': `p_shakh_badan`.
- 'As our text reads: a garment forbidden through idolatry stays forbidden through two mixtures.': `p_mishna_garment`.
- 'As the second of two reasons. The first is the chaver's presumption, which makes it like a certainty.': `p_meiri_chaver`.
- 'As the text stands: a thing that is sold by number stays forbidden through two mixtures.': `p_meir_fenugreek`.
- 'As the words run, once a cup went from the second group to a third.': `p_baraita_cup`.
- 'Because he rules like R. Eliezer, that a doubt whether one entered is pure.': `p_shmuel_thieves_eliezer`.
- 'Because most thieves there are Jews.': `p_rava_thieves`.
- 'Because the case cannot come before the court except with both doubts at once: she was never forbidden by the first one.': `p_rashba_door`.
- 'Because they opened more barrels than they could drink. Perhaps they were Jews; and if gentiles, perhaps they opened the barrels for money.': `p_elazar_soldiers_tam`.
- 'Blood is presumed to be the woman's.': `p_shimon_bowl`.
- 'But where the lung is before us and nothing is lost by it, one must check.': `p_shakh_wing`.
- 'By his silence: he adds nothing to the Shulchan Arukh there.': `p_rema_second_day`.
- 'By law she is fit; the kohanim took on a stricter custom.': `p_gamliel_widow_ran`.
- 'Even against a prior status of being forbidden, since a double doubt is as strong as a majority.': `p_rashba_rule`.
- 'Even in Torah law, and even though the egg will be permitted tomorrow.': `p_tam_egg`.
- 'Even in Torah law.': `p_raavad_rule`, `p_ritva_rule`.
- 'Even in Torah law. At first she should not marry a kohen; if she did, she need not leave him.': `p_mm_widow`.
- 'Even though it cannot be put in either order, because the first doubt is whether anything happened at all.': `p_shakh_lion`.
- 'Even though it will be permitted anyway. The second day is only a custom, and what was not prepared is forbidden only by the Sages: 'ספק ספיקא בדרבנן'.': `p_ran_second_day`.
- 'Even to begin with, not only after the fact.': `p_yose_bowl`.
- 'For him there is one doubt, since blood is presumed to be the woman's.': `p_shimon_bowl_meiri`.
- 'For what the Torah forbids. A fixed meal of such fruit is still forbidden by the Sages, and there he relies on the presumption that a chaver tithes.': `p_chaver_rashi`.
- 'He brings a view, 'some say', that two doubts do not permit such a thing. His own ruling is that it is good to be strict when there is no need, since it will be permitted anyway. Where there is need, one may be lenient.': `p_rema_matir`.
- 'He brings two views. One forbids her even after the fact, for want of a prior status. The other makes no difference between her and the widow: 'ויש מקילין'.': `p_rema_daughter`.
- 'He carries it over to our own pots.': `p_tur_vessels`.
- 'He counts only one doubt, and a doubt in Torah law is forbidden.': `p_rashba_cheese`.
- 'He permits the rest because the value of the forbidden part is thrown into the sea, not because of doubts.': `p_eliezer_garment`.
- 'He rejects the presumption that the forbidden ring is in the larger part, on which the leniency for the forty rests.': `p_raavad_ring`.
- 'Heaps in the field that were seen to be rained on.': `p_rashba_grain`.
- 'His reason is that whether one entered at all is a far doubt (ספק רחוק), unlike the suspected wife, who surely went in.': `p_eliezer_valley_ramban`.
- 'If his words are taken to cover every wife: she is forbidden although there are two doubts.': `p_elazar_door_all`.
- 'If no weasel could have drunk from it and no dew fell into it.': `p_rambam_water`.
- 'In a double doubt, unlike a single one, it does not matter that the doubt comes from lack of knowledge.': `p_masat_joint`.
- 'In a doubt of impurity in a private domain, even two doubts do not make it pure. In matters of what is forbidden, two doubts permit even in Torah law. Elsewhere he limits this second part: both doubts must be in one thing, or come from a mixture on top of a mixture (Meiri on Beitzah 3b:2-3).': `p_meiri_valley`.
- 'In a doubt of impurity in a private domain, however many doubts are added. In a public domain it is pure.': `p_rambam_valley`.
- 'In a private domain, only because dragging by weasels is a likely doubt (ספק הרגיל).': `p_tosafot_pit`.
- 'In every prohibition, even idolatry.': `p_tur_rule`.
- 'It is not burned, but held in suspense.': `p_rambam_teruma`.
- 'It is not burned. He does not say that it may be eaten.': `p_shimi_teruma`.
- 'Milk of the last three days, unless the loss would be great.': `p_rema_cheese`.
- 'Not all of them by one person, when what was mixed was surely forbidden.': `p_rema_all`.
- 'Not if the blood is known to come from the womb, not at the time of her period, and not at the thirty-day interval.': `p_rema_wound`.
- 'Once it was mixed with a majority of others.': `p_sa_shop`.
- 'Once one of the first group fell among others.': `p_meiri_garment`.
- 'Once the loaves were mixed a second time.': `p_ran_bread`.
- 'One can say at once 'perhaps it is menstrual blood', so these two do not count as a double doubt.': `p_shakh_wound`.
- 'One claw. With two or three he leaves it for study and leans to forbid.': `p_rashba_lion`.
- 'One doubt, since force does not help a kohen's wife.': `p_rashi_kohen`.
- 'One doubt, whether it was before or after the betrothal.': `p_rambam_kohen`, `p_sa_kohen`.
- 'One doubt, whether she was forced or willing.': `p_rashi_three`, `p_rambam_three`, `p_sa_three`.
- 'One of them must be thrown away, as a strictness, since a forbidden thing was surely there at first. He asks the same when what was mixed was only doubtfully forbidden and two mixtures are enough: there too one of them stays forbidden.': `p_taz_all`.
- 'Only a double doubt already set out in the sources, or one just like it, or where there are other grounds to permit. We should not make up new ones.': `p_shakh_rule`.
- 'Only milk drawn more than three days before the slaughter.': `p_sa_cheese_shakh`.
- 'Only one doubt is left, whether she was forced.': `p_elazar_three`.
- 'Only the last group, after a second separation.': `p_raavad_cup`.
- 'Only the last group: one from the first mixture fell among two others, and then one of those three among two more.': `p_sa_cup`.
- 'Only the third mixture.': `p_rambam_badan`, `p_sa_badan`.
- 'Only when all the forty went together into others. The forbidden ring is presumed to lie in the larger part, so the sixty forbid the rings that they fall into.': `p_rav_ring`.
- 'Only when the first doubt was known before the mixing. If both became known together, he agrees that two doubts permit.': `p_ri_trefa_known`.
- 'Only where the double doubt would undo the prior status itself, as here, where the doubt is about the slaughter. Against other prior statuses it works.': `p_taz_knife`.
- 'Only where the doubts are about the slaughter itself: the animal has not surely left the very prohibition it was in.': `p_rashba_knife`.
- 'Ordinary grain. Not where such grain is surely sown after Pesach and most does not come from elsewhere.': `p_rema_new`.
- 'Outside idolatry.': `p_shmuel_badan`.
- 'She is believed because she is sure, not because of two doubts.': `p_gamliel_secluded`.
- 'The animal keeps its forbidden status until it is known to be slaughtered, and here the doubt is about the slaughter.': `p_huna_knife`.
- 'The forbidden bundle itself surely went into the second mixture. There were two majorities, but only one doubt.': `p_meir_fenugreek_baruch`.
- 'The forbidden one itself surely went into the second mixture too, so there is only one doubt.': `p_mishna_garment_baruch`.
- 'The fruit was surely tithed, because a chaver does not let untithed fruit leave his hand.': `p_chaver_sure`.
- 'The grain may be kept over Pesach because of the double doubt. It may not be eaten on Pesach, and there the double doubt does not help.': `p_rema_grain`.
- 'The last place. His words do not say whether the middle three are permitted.': `p_shimon_badan`.
- 'The law of the suspected wife, which makes a doubt in a private place impure, does not teach about two doubts.': `p_eliezer_valley_ri`.
- 'The place around it is cut away and the rest is permitted, where no hot fat was poured on it and the fat came before us hard.': `p_rema_mouse`.
- 'The second doubt is a rare event that she does not claim.': `p_rashba_kohen`.
- 'The second doubt is a rare event.': `p_mm_kohen`.
- 'The second mixture is permitted even for a thing that will become permitted.': `p_rashba_matir`.
- 'The third mixture and on, not the second.': `p_tosafot_all`.
- 'The third mixture in the Shulchan Arukh's count, not the second.': `p_ri_all`.
- 'The third mixture.': `p_shakh_all`.
- 'The two doubts explain what the owner did, not what the law is. With one doubt he takes the trouble to immerse, with two he does not. So the finder must immerse the cleaver himself.': `p_gemara_cleaver`.
- 'The two doubts must be about one thing. Here one is about the day and one about the fruit.': `p_meiri_second_day`.
- 'The weasels surely dragged it away, so there is no doubt.': `p_sages_pit_sure`.
- 'The words 'and others into others' do not belong in the Mishna, so it speaks of one mixture.': `p_mishna_garment_tam`.
- 'The words 'and others into others' do not belong in the Mishna, so there is no second mixture and no second doubt.': `p_eliezer_bread_tosafot`.
- 'The words 'and others into others' do not belong in the text, so there is one mixture.': `p_meir_fenugreek_tam`.
- 'The words 'mixed with a thousand' speak of an egg that was surely laid on the festival.': `p_baraita_egg_tam`.
- 'There is only one doubt, and he forbids on it even though she is sure.': `p_yehoshua_secluded`.
- 'There is only one doubt, whether it was before or after the betrothal.': `p_elazar_kohen`.
- 'They learn from the suspected wife even for two doubts.': `p_chachamim_valley_ri`.
- 'They permit by nullification, one part in two hundred and one.': `p_sages_fenugreek`.
- 'They were surely gentiles, so there is one doubt, whether they touched the wine. The many open barrels point to leniency.': `p_elazar_soldiers_rashi`.
- 'Tosafot say 'like a double doubt'.': `p_chisda_knife`.
- 'Two doubts are like one: he makes her impure.': `p_meir_bowl_rl`.
- 'Two doubts need not be reversible where one of them must be asked first, namely whether anything forbidden happened at all. Where both are about one thing and neither has to come first, as in the bird's broken bone, they do not permit unless they are reversible.': `p_shakh_reverse`.
- 'Two doubts of this kind do not help, though they are two names, because the first is a doubt in Torah law.': `p_maharai_goats`.
- 'Unless the larger part of the first loaves went into the second mixture. Then both groups are forbidden.': `p_ritva_bread`.
- 'When all the forty went together into others.': `p_rambam_ring_kesef`.
- 'When there are two doubts whether anything is forbidden at all, and both became known together. It holds even in Torah law, even against a prior status, and even though the lung could be checked.': `p_rema_wing`.
- 'Where goats often give milk without having borne.': `p_rema_goats`.
- 'Where it is not clear which doubt arose first, two doubts permit only when each can be put first. Where one came to light first and the other was found only after it, he relies on them even in Torah law, though they cannot be turned around.': `p_azarya_rule`.
- 'Where it may have been no fetus and weasels are found there. If a fetus was surely thrown in, he is impure even though weasels are found there.': `p_meiri_pit`.
- 'Where it was only like a fetus. Perhaps it was none, and perhaps the weasels had dragged it away.': `p_sages_pit`.
- 'Where no one is sure, even two doubts do not make her fit.': `p_gamliel_widow`.
- 'Where only one doubt is left, the Sages treated consent as the likelier side.': `p_ri_door`.
- 'Where the double doubt comes from a mixture.': `p_ritva_cup`.
- 'Where the doubt is about the slaughter itself. Where it is about something else, such as a broken wing, two doubts do permit.': `p_shakh_knife`.
- 'Where the doubt is about the slaughter. The prior status decides that doubt, so only one is left.': `p_ivh_knife`.
- 'Where the field is full of impurity: if he entered he surely passed over it, so there is one doubt.': `p_chachamim_valley_rashi`.
- 'Where the first doubt is one that the Torah forbids, and nothing more can be said except that it was mixed.': `p_rema_trefa`.
- 'Where the first doubt is one that the Torah forbids, and only the mixture is added to it.': `p_rema_shop`.
- 'Where the first doubt is one that the Torah forbids, even if both doubts became known together.': `p_shakh_trefa`.
- 'Where the first doubt was not known before the mixing.': `p_masat_trefa`.
- 'Where the first mixture was half and half. A thing of importance is permitted only through two majorities.': `p_meir_fenugreek_ri`.
- 'Where the leniencies contradict each other: the leniency for one day assumes a birth, and the leniency for another assumes none.': `p_tosafot_contradict`.
- 'Where the matter can be found out, one must check.': `p_rashba_check`.
- 'Where the mixture split in half.': `p_rashba_ring`.
- 'Where you may not marry the daughter, you may not marry the widow.': `p_rashbag_widow`.
- 'Whether she was forced is not a full doubt when it comes to giving her the ketuba, since the force may have come before the betrothal.': `p_shmuel_ketuba_tosafot`.
