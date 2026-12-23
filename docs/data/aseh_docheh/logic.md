# Logic check for עשה דוחה לא תעשה (`aseh_docheh`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `prohibition`, what the prohibition carries (plain: a prohibition alone (לא תעשה גרידא); with_aseh: a positive commandment beside it (עשה ולא תעשה); karet: karet (לא תעשה שיש בו כרת)), `applies`, whom the prohibition binds (all: everyone (שוה בכל); some: only some, such as kohanim (אין שוה בכל); releasable: one who took it on and can be released (ישנו בשאלה)), `both`, can both be kept? (no: no, the one breaks the other; other_way: yes, in another way (אפשר לקיים שניהם); later: yes, by waiting), `moment`, when the prohibition is broken (same: as the commandment is done (בעידנא); before: before the commandment is done), `place`, what kind of law the prohibition is (outside: not a law of the Temple; temple: a law of the Temple and its offerings (לא תעשה שבמקדש)).
Rows the text only raises (certainty: possible), left out of every reading: `p_safra_service`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

None.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_drive_rule`** (Anonymous Gemara, Yevamot 3b-8a; raised by the Gemara; outcome answered): `p_gem_drive` (ein in `honour_drive`, per own words, maskana) [plain-text condition, not read: 'The forbidden act only prepares for the commandment.'] vs `p_gem_rule` (yesh in `general_rule`, per own words, maskana) [where prohibition is plain]. The map records an answer. Features: recorded case values part the two ends on `moment`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_gem_drive`, {moment} fits if unknown values are filled. In the whole reading of `p_gem_rule`, {moment} fits if unknown values are filled. Recorded answer: First answer: the prohibitions of Shabbat are stricter. Turned away, since the baraita puts them beside other prohibitions. Second: here the act is only a preparation for the commandment. Sources: Yevamot 6a:2; Yevamot 6a:5; Yevamot 6a:6; Yevamot 5b:6.
- **`l_rambam_nazir_q`** (Rambam (Mishneh Torah); raised by the Gemara; outcome answered): `p_rambam_nazir` (yesh in `leper_nazir`, per own words, maskana) [plain-text condition, not read: 'The days of his confirmed leprosy do not count for his vow and he is not holy in them, so the nazir's positive commandment lapses and only the prohibition is left.'] vs `p_rambam_burning` (ein in `burning_holy`, per own words, maskana) [where prohibition is with_aseh]. The map records an answer. Features: recorded case values part the two ends on `both`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rambam_nazir`, {both} does not fit. In the whole reading of `p_rambam_burning`, {both} does not fit. Recorded answer: He asks it himself, and answers that here only a prohibition is left. Sources: Mishneh Torah, Nazariteship 7:15; Mishneh Torah, Rest on a Holiday 3:8.
- **`l_rl_yev_q`** (Reish Lakish; raised by the Gemara; outcome answered): `p_rl_yev` (yesh in `yevama_forbidden`, per the Gemara, maskana) [where both is no] vs `p_rl_rule` (yesh in `general_rule`, per own words, maskana) [where both is no]. The map records an answer. Features: the two ends do not clash as stances. Recorded answer: The baraita shows that she is his by Torah law, though halitza was possible. His rule speaks only of another way that is itself the commandment. Sources: Yevamot 21a:2; Yevamot 21a:3; Shabbat 133a:8; Nazir 41a:2; Menachot 40a:7; Yevamot 20b:16.
- **`l_temple_rule`** (Anonymous Gemara, Yevamot 3b-8a; raised by the Gemara; outcome answered): `p_gem_temple` (ein in `temple_building`, per own words, maskana) [plain-text condition, not read: 'The forbidden act only prepares for the commandment, and that is already learned from the honour of parents.'] vs `p_gem_rule` (yesh in `general_rule`, per own words, maskana) [where prohibition is plain]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `temple_building.prohibition` = karet (not recorded; other unrecorded values may also part them). Recorded answer: The same question and answer as for the honour of parents: here the act is only a preparation for the commandment. Sources: Yevamot 6a:9; Yevamot 6a:11; Yevamot 6a:12; Yevamot 5b:6.

## 3. Readings with clashing rows

26 readings with rows whose stances clash; 67 hold one stance throughout (or have one row).

### Baraita: circumcision, leprosy and a holy day (Shabbat 132b), as Abaye reads it

Frame `baraita_milah_leprosy/abaye`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits as recorded
- {prohibition}: fits if filled (1 value): `circumcision_leprosy.prohibition` = karet
- {moment}: fits if filled (1 value): `late_circumcision.moment` = before

Rows: `p_bar_mark` (yesh in `circumcision_leprosy`, per the Gemara, maskana) [plain-text condition, not read: 'A verse says so here: 'the flesh', even with a mark on it. It is needed, in one version, because leprosy may be the stricter, since it sets aside the Temple service (132b:8); in the other, because the mark has a positive commandment beside its prohibition (132b:9).']; `p_late_abaye` (ein in `late_circumcision`, per Abaye, contested) [plain-text condition, not read: 'A verse says so here: 'the burnt offering of Shabbat on its Shabbat', and not a weekday's on a holy day.'].

Sources: Shabbat 132b:3; Shabbat 132b:4; Shabbat 132b:8; Shabbat 132b:9; Shabbat 133a:11.

### Baraita: circumcision, leprosy and a holy day (Shabbat 132b), as Chizkiyah reads it

Frame `baraita_milah_leprosy/chizkiyah`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits as recorded
- {prohibition}: fits if filled (1 value): `circumcision_leprosy.prohibition` = karet
- {moment}: fits if filled (1 value): `late_circumcision.moment` = before

Rows: `p_bar_mark` (yesh in `circumcision_leprosy`, per the Gemara, maskana) [plain-text condition, not read: 'A verse says so here: 'the flesh', even with a mark on it. It is needed, in one version, because leprosy may be the stricter, since it sets aside the Temple service (132b:8); in the other, because the mark has a positive commandment beside its prohibition (132b:9).']; `p_late_chizkiyah` (ein in `late_circumcision`, per Chizkiyah, contested) [plain-text condition, not read: 'A verse says so here: 'until morning', written twice, gives a second morning for the burning.'].

Sources: Shabbat 132b:3; Shabbat 132b:4; Shabbat 132b:8; Shabbat 132b:9; Shabbat 133a:10.

### Baraita: circumcision, leprosy and a holy day (Shabbat 132b), as Rav Ashi reads it

Frame `baraita_milah_leprosy/rav_ashi`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `prohibition`.
Under those features: fits if filled: `circumcision_leprosy.prohibition` = karet.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {prohibition}: fits if filled (1 value): `circumcision_leprosy.prohibition` = karet
- {both}: fits as recorded
- {moment}: fits if filled (1 value): `late_circumcision.moment` = before

Rows: `p_bar_mark` (yesh in `circumcision_leprosy`, per the Gemara, maskana) [plain-text condition, not read: 'A verse says so here: 'the flesh', even with a mark on it. It is needed, in one version, because leprosy may be the stricter, since it sets aside the Temple service (132b:8); in the other, because the mark has a positive commandment beside its prohibition (132b:9).']; `p_late_ashi` (ein in `late_circumcision`, per Rav Ashi, maskana) [where prohibition is with_aseh].

Sources: Shabbat 132b:3; Shabbat 132b:4; Shabbat 132b:8; Shabbat 132b:9; Shabbat 133a:13.

### Baraita: circumcision, leprosy and a holy day (Shabbat 132b), as Rava reads it

Frame `baraita_milah_leprosy/rava`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits as recorded
- {prohibition}: fits if filled (1 value): `circumcision_leprosy.prohibition` = karet
- {moment}: fits if filled (1 value): `late_circumcision.moment` = before

Rows: `p_bar_mark` (yesh in `circumcision_leprosy`, per the Gemara, maskana) [plain-text condition, not read: 'A verse says so here: 'the flesh', even with a mark on it. It is needed, in one version, because leprosy may be the stricter, since it sets aside the Temple service (132b:8); in the other, because the mark has a positive commandment beside its prohibition (132b:9).']; `p_late_rava` (ein in `late_circumcision`, per Rava, contested) [plain-text condition, not read: 'A verse says so here: 'that alone may be done for you'.'].

Sources: Shabbat 132b:3; Shabbat 132b:4; Shabbat 132b:8; Shabbat 132b:9; Shabbat 133a:12.

### Baraita: 'if they took them they acquired them' (Yevamot 20b), plain reading

Frame `baraita_yevamot_20b/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (1 value): `yevama_second_act.both` = later
- {moment}: fits if filled (1 value): `yevama_second_act.moment` = before
- {applies}: fits if filled (2 values): `yevama_forbidden.applies` = all, `yevama_second_act.applies` = releasable

Rows: `p_bar_acquired` (yesh in `yevama_forbidden`, per the Gemara, maskana); `p_bar_second` (ein in `yevama_second_act`, per own words, maskana) [plain-text condition, not read: 'A verse says so here: 'one wounded in the stones shall not come into the congregation'. The first act is over.'].

Sources: Yevamot 20b:4; Yevamot 20b:5; Yevamot 20b:15.

### Baraita: 'beside her' (Yevamot 3b), as Ri (R. Yitzchak of Dampierre) reads it

Frame `baraita_yevamot_3b/ri`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `prohibition`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (1 value): `yavam_sister.both` = later
- {moment}: fits if filled (1 value): `yavam_sister.moment` = before

Rows: `p_bar_sister` (ein in `yavam_sister`, per the Gemara, maskana) [plain-text condition, not read: 'A verse says so here: 'beside her'.']; `p_ri_karet` (yesh in `general_rule`, per Ri (R. Yitzchak of Dampierre), contested) [where prohibition is plain/karet].

Sources: Yevamot 3b:16; Tosafot on Yevamot 3b:16:1.

### Anonymous Gemara, Yevamot 3b-8a, plain reading

Frame `gemara_yevamot_3b/plain`. 10 rows count, 21 clashing pairs. Features named in its rows' conditions: `prohibition`, `applies`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (4 values): `honour_drive.both` = later, `offerings_shabbat.both` = no, `temple_building.both` = later, `yavam_sister.both` = later
- {moment}: fits if filled (7 values): `circumcision_shabbat.moment` = same, `leper_head.moment` = same, `leper_kohen.moment` = same, `leper_nazir.moment` = same, `offerings_shabbat.moment` = same, `temple_building.moment` = before, `yavam_sister.moment` = before

Rows: `p_gem_beard` (yesh in `leper_kohen`, per own words, maskana) [where applies is some]; `p_gem_drive` (ein in `honour_drive`, per own words, maskana) [plain-text condition, not read: 'The forbidden act only prepares for the commandment.']; `p_gem_fringes` (yesh in `fringes_linen`, per own words, maskana); `p_gem_head` (yesh in `leper_head`, per own words, maskana) [where applies is some]; `p_gem_karet` (ein in `yavam_sister`, per own words, maskana) [where prohibition is karet]; `p_gem_milah` (yesh in `circumcision_shabbat`, per own words, maskana) [plain-text condition, not read: 'Thirteen covenants were made over circumcision. Also, it was given before Sinai.']; `p_gem_nazir` (yesh in `leper_nazir`, per own words, maskana) [where applies is releasable]; `p_gem_offer` (yesh in `offerings_shabbat`, per own words, maskana) [plain-text condition, not read: 'Each has a strength of its own: the Passover offering carries karet, the daily offering is constant, both are for the Temple, and all of them came before Sinai.']; `p_gem_rule` (yesh in `general_rule`, per own words, maskana) [where prohibition is plain]; `p_gem_temple` (ein in `temple_building`, per own words, maskana) [plain-text condition, not read: 'The forbidden act only prepares for the commandment, and that is already learned from the honour of parents.'].

Sources: Yevamot 5a:7; Yevamot 6a:5; Yevamot 6a:6; Yevamot 4a:1; Yevamot 5a:4; Yevamot 3b:17; Yevamot 5b:7; Yevamot 5b:11; Yevamot 5a:9; Yevamot 5a:10; Yevamot 5b:8; Yevamot 5b:9; Yevamot 5b:10; Yevamot 5b:6; Yevamot 6a:9; Yevamot 6a:11; Yevamot 6a:12.

### Meiri (R. Menachem HaMeiri), plain reading

Frame `meiri/plain`. 7 rows count, 12 clashing pairs. Features named in its rows' conditions: `prohibition`, `both`, `moment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (1 value): `leprosy_service.both` = later
- {moment}: fits if filled (2 values): `burning_holy.moment` = before, `late_circumcision.moment` = before

Rows: `p_meiri_burning` (ein in `burning_holy`, per own words, maskana) [plain-text condition, not read: 'The Torah showed it here: 'until morning', written twice, gives a second morning for the burning.']; `p_meiri_fringes` (yesh in `fringes_linen`, per own words, maskana) [plain-text condition, not read: 'An open exception for fringes, from the two verses written side by side: he could make a wool garment and have no mixture.']; `p_meiri_late` (ein in `late_circumcision`, per own words, maskana) [plain-text condition, not read: 'The Torah showed it here: 'a rest' makes the holy day a positive commandment as well as a prohibition.']; `p_meiri_mark` (yesh in `circumcision_leprosy`, per own words, maskana) [where moment is same]; `p_meiri_matza` (yesh in `new_grain_matza`, per own words, maskana) [where moment is same]; `p_meiri_rule` (yesh in `general_rule`, per own words, maskana) [where both is no, moment is same, prohibition is plain/with_aseh]; `p_meiri_service` (ein in `leprosy_service`, per own words, maskana) [where moment is before].

Sources: Meiri on Shabbat 132b:2.

### Anonymous Mishna, Yevamot 20a, as Rava reads it

Frame `mishna_yevamot_20a/rava`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `prohibition`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {prohibition}: fits as recorded
- {applies}: fits if filled (2 values): `widow_high_priest_yevama.applies` = releasable, `yevama_forbidden.applies` = all

Rows: `p_mishna_widow` (ein in `widow_high_priest_yevama`, per the Gemara, maskana) [where prohibition is with_aseh]; `p_mishna_yev_rava` (yesh in `yevama_forbidden`, per Rava, maskana).

Sources: Yevamot 20a:6; Yevamot 20a:17; Yevamot 20b:14; Rashi on Yevamot 20b:14:1; Yevamot 61a:10; Yevamot 61a:11; Sanhedrin 19a:1; Sanhedrin 19a:2.

### Nimukei Yosef (R. Yosef Chaviva), plain reading

Frame `nimukei_yosef/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `both`.
Under those features: fits if filled: `yevama_second_act.both` = later.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (1 value): `yevama_second_act.both` = later
- {moment}: fits if filled (1 value): `yevama_second_act.moment` = before
- {applies}: fits if filled (2 values): `yevama_forbidden.applies` = all, `yevama_second_act.applies` = releasable

Rows: `p_ny_second` (ein in `yevama_second_act`, per own words, maskana) [plain-text condition, not read: 'The commandment was already done by the first act.']; `p_ny_yev` (yesh in `yevama_forbidden`, per own words, maskana) [where both is no].

Sources: Nimukei Yosef on Yevamot 4b:34.

### Rabbeinu Tam, as Magen Avraham (R. Avraham Gombiner) reads it

Frame `rabbeinu_tam/magen_avraham`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `prohibition`, `moment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {prohibition}: fits as recorded

Rows: `p_rt_public` (yesh in `general_rule`, per Magen Avraham (R. Avraham Gombiner), maskana) [where prohibition is plain, moment is same/before]; `p_rt_shofar` (ein in `shofar_holy_day`, per Magen Avraham (R. Avraham Gombiner), maskana) [where prohibition is with_aseh].

Sources: Magen Avraham 446:2.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 22 rows count, 112 clashing pairs. Features named in its rows' conditions: `prohibition`, `both`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {prohibition, applies, both}: fits if filled (8 values): `circumcision_leprosy.prohibition` = karet, `execution_shabbat.both` = later, `lost_object.applies` = all, `offerings_shabbat.both` = no, `parent_orders_sin.applies` = all, `temple_building.prohibition` = with_aseh, `widow_high_priest_yevama.applies` = all, `yevama_second_act.both` = later

Rows: `p_rambam_bird` (ein in `mother_bird_leper`, per own words, maskana) [where prohibition is with_aseh]; `p_rambam_blood` (ein in `covering_blood`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason here.']; `p_rambam_burning` (ein in `burning_holy`, per own words, maskana) [where prohibition is with_aseh]; `p_rambam_exec` (ein in `execution_shabbat`, per own words, maskana) [plain-text condition, not read: 'A verse says so here: 'you shall not burn a fire', a warning to the court.']; `p_rambam_fringes` (yesh in `fringes_linen`, per own words, maskana); `p_rambam_hpl` (yesh in `high_priest_leper`, per own words, maskana); `p_rambam_late` (ein in `late_circumcision`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason here; of a holy day he says elsewhere that it has both (Rest on a Holiday 3:8).']; `p_rambam_leaven` (ein in `leaven_holy_day`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason.']; `p_rambam_lost` (ein in `lost_object`, per own words, maskana) [where prohibition is with_aseh]; `p_rambam_mark` (yesh in `circumcision_leprosy`, per own words, maskana); `p_rambam_milah_shabbat` (yesh in `circumcision_shabbat`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'The commandment itself carries karet.']; `p_rambam_nazir` (yesh in `leper_nazir`, per own words, maskana) [plain-text condition, not read: 'The days of his confirmed leprosy do not count for his vow and he is not holy in them, so the nazir's positive commandment lapses and only the prohibition is left.']; `p_rambam_offer` (yesh in `offerings_shabbat`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'The commandment itself carries karet.']; `p_rambam_parent` (ein in `parent_orders_sin`, per own words, maskana) [plain-text condition, not read: 'A verse says so here: 'all of you owe Me honour'.']; `p_rambam_rapist` (ein in `rapist_forbidden`, per own words, maskana) [where both is other_way]; `p_rambam_rule` (yesh in `general_rule`, per own words, maskana) [where both is no]; `p_rambam_second` (ein in `yevama_second_act`, per own words, maskana) [plain-text condition, not read: 'The commandment was already done by the first act.']; `p_rambam_shofar` (ein in `shofar_holy_day`, per own words, maskana) [where prohibition is with_aseh]; `p_rambam_temple` (ein in `temple_building`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He writes of a holy day, and gives no reason.']; `p_rambam_white` (ein in `fringes_white`, per own words, maskana) [where both is other_way]; `p_rambam_widow` (ein in `widow_high_priest_yevama`, per own words, maskana) [where prohibition is with_aseh]; `p_rambam_yev` (yesh in `yevama_forbidden`, per own words, maskana).

Sources: Mishneh Torah, Ritual Slaughter 13:19; Mishneh Torah, Rest on a Holiday 3:1; Mishneh Torah, Rest on a Holiday 3:8; Mishneh Torah, Sabbath 24:7; Mishneh Torah, Fringes 3:6; Mishneh Torah, Fringes 3:7; Mishneh Torah, Defilement by Leprosy 10:6; Mishneh Torah, Circumcision 1:9; Mishneh Torah, Leavened and Unleavened Bread 3:8; Mishneh Torah, Robbery and Lost Property 11:18; Mishneh Torah, Defilement by Leprosy 10:5; Mishneh Torah, Sabbath 19:20; Mishneh Torah, Nazariteship 7:15; Mishneh Torah, Paschal Offering 5:1; Mishneh Torah, Rebels 6:12; Mishneh Torah, Virgin Maiden 3:5; Mishneh Torah, Levirate Marriage and Release 6:10; Mishneh Torah, Shofar, Sukkah and Lulav 1:4; Mishneh Torah, The Chosen Temple 1:12; Mishneh Torah, Levirate Marriage and Release 6:11.

### Rashba (R. Shlomo b. Aderet), plain reading

Frame `rashba/plain`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `prohibition`, `moment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {moment}: fits if filled (2 values): `honour_cook.moment` = before, `leper_kohen.moment` = same
- {both}: fits if filled (2 values): `honour_cook.both` = later, `honour_drive.both` = later

Rows: `p_rashba_beard` (yesh in `leper_kohen`, per own words, maskana); `p_rashba_cook` (ein in `honour_cook`, per own words, maskana) [where prohibition is karet]; `p_rashba_drive` (ein in `honour_drive`, per own words, maskana) [where moment is before]; `p_rashba_fringes` (yesh in `fringes_linen`, per own words, maskana).

Sources: Rashba on Yevamot 5a:4; Rashba on Yevamot 6a:1; Rashba on Yevamot 6a:6; Rashba on Yevamot 4a:1.

### Rashi, plain reading

Frame `rashi/plain`. 11 rows count, 30 clashing pairs. Features named in its rows' conditions: `prohibition`, `applies`, `both`, `moment`.
Under those features: fits if filled: `circumcision_leprosy.prohibition` = plain, `lost_object.applies` = all.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both, moment}: fits if filled (2 values): `honour_cook.both` = later, `leper_nazir.moment` = same
- {applies, both}: fits if filled (4 values): `honour_cook.both` = later, `leprosy_service.both` = later, `lost_object.applies` = some, `yevama_forbidden.applies` = all
- {prohibition, applies}: fits if filled (5 values): `circumcision_leprosy.prohibition` = plain, `leprosy_service.prohibition` = karet, `lost_object.applies` = all, `rapist_forbidden.applies` = releasable, `yevama_forbidden.applies` = all
- {applies, moment}: fits if filled (6 values): `burning_holy.moment` = before, `honour_cook.moment` = before, `late_circumcision.moment` = before, `lost_object.applies` = all, `rapist_forbidden.applies` = some, `yevama_forbidden.applies` = all

Rows: `p_rashi_burning` (ein in `burning_holy`, per own words, maskana) [where prohibition is with_aseh]; `p_rashi_cook` (ein in `honour_cook`, per own words, maskana) [plain-text condition, not read: 'A verse says so here; without it we would think that honour does set aside Shabbat, since there is no other way to do it.']; `p_rashi_fringes` (yesh in `fringes_linen`, per own words, maskana); `p_rashi_late` (ein in `late_circumcision`, per own words, maskana) [where both is later]; `p_rashi_lost` (ein in `lost_object`, per own words, maskana) [where prohibition is with_aseh]; `p_rashi_mark` (yesh in `circumcision_leprosy`, per own words, maskana) [where moment is same]; `p_rashi_nazir` (yesh in `leper_nazir`, per own words, maskana) [where applies is releasable]; `p_rashi_rapist` (ein in `rapist_forbidden`, per own words, maskana) [plain-text condition, not read: 'If she refuses there is no commandment at all, and she is told to refuse.']; `p_rashi_rule` (yesh in `general_rule`, per own words, maskana); `p_rashi_service` (ein in `leprosy_service`, per own words, maskana) [where moment is before]; `p_rashi_yev` (yesh in `yevama_forbidden`, per own words, maskana).

Sources: Rashi on Shabbat 25a:1:2; Rashi on Yevamot 6a:5:1; Rashi on Yevamot 4a:1:1; Rashi on Shabbat 24b:8:3; Rashi on Bava Metzia 30a:16:1; Rashi on Bava Metzia 30a:16:2; Rashi on Shabbat 132b:15:1; Rashi on Yevamot 5a:10:2; Rashi on Ketubot 40a:3:1; Rashi on Yevamot 20b:14:1.

### Rav Ashi, plain reading

Frame `rav_ashi/plain`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `moment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {moment}: fits as recorded
- {both}: fits if filled (1 value): `leprosy_service.both` = later
- {prohibition}: fits if filled (2 values): `circumcision_leprosy.prohibition` = plain, `leprosy_service.prohibition` = karet

Rows: `p_ashi_fringes` (yesh in `fringes_linen`, per own words, maskana) [where moment is same]; `p_ashi_mark` (yesh in `circumcision_leprosy`, per own words, maskana) [where moment is same]; `p_ashi_rule` (yesh in `general_rule`, per own words, maskana) [where moment is same]; `p_ashi_service` (ein in `leprosy_service`, per own words, maskana) [where moment is before].

Sources: Shabbat 132b:15.

### Reish Lakish, plain reading

Frame `reish_lakish/plain`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `both`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits as recorded

Rows: `p_rl_mark` (yesh in `circumcision_leprosy`, per the Gemara, maskana) [where both is no]; `p_rl_rule` (yesh in `general_rule`, per own words, maskana) [where both is no]; `p_rl_white` (ein in `fringes_white`, per the Gemara, maskana) [where both is other_way]; `p_rl_yev` (yesh in `yevama_forbidden`, per the Gemara, maskana) [where both is no].

Sources: Shabbat 133a:8; Nazir 41a:2; Menachot 40a:7; Yevamot 20b:16; Yevamot 21a:3.

### Ri (R. Yitzchak of Dampierre), as Tosafot reads it

Frame `ri/tosafot`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `prohibition`, `applies`, `both`, `moment`.
Under those features: fits if filled: `lost_object.applies` = all, `widow_high_priest_yevama.applies` = all.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {applies, moment}: fits if filled (2 values): `leper_kohen.moment` = same, `widow_high_priest_yevama.applies` = releasable
- {applies, both}: fits if filled (3 values): `honour_drive.both` = later, `lost_object.applies` = releasable, `widow_high_priest_yevama.applies` = releasable

Rows: `p_ri_beard` (yesh in `leper_kohen`, per Tosafot, maskana) [where applies is some]; `p_ri_drive` (ein in `honour_drive`, per Tosafot, maskana) [plain-text condition, not read: 'The Torah ruled it for the honour of parents in every case, even where he is doing the commandment itself.']; `p_ri_fringes` (yesh in `fringes_linen`, per Tosafot, maskana) [where both is no]; `p_ri_half` (ein in `half_slave`, per Tosafot, maskana) [where moment is before]; `p_ri_lost` (ein in `lost_object`, per Tosafot, maskana) [plain-text condition, not read: 'A prohibition is not put aside for money. By the other reason alone it might be, since it is for kohanim only.']; `p_ri_widow` (ein in `widow_high_priest_yevama`, per Tosafot, maskana) [where prohibition is with_aseh].

Sources: Tosafot on Yevamot 5a:7:1; Tosafot on Yevamot 6a:6:1; Tosafot on Ketubot 40a:3:1; Tosafot on Bava Batra 13a:5:1.

### Rif (R. Yitzchak Alfasi), plain reading

Frame `rif/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `both`.
Under those features: fits if filled: `yevama_second_act.both` = later.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (1 value): `yevama_second_act.both` = later
- {moment}: fits if filled (1 value): `yevama_second_act.moment` = before
- {applies}: fits if filled (2 values): `yevama_forbidden.applies` = all, `yevama_second_act.applies` = releasable

Rows: `p_rif_rule` (yesh in `general_rule`, per own words, maskana) [where both is no]; `p_rif_second` (ein in `yevama_second_act`, per own words, maskana) [plain-text condition, not read: 'The first act is over; the prohibition is back.']; `p_rif_yev` (yesh in `yevama_forbidden`, per own words, maskana).

Sources: Rif Yevamot 4b:10; Rif Yevamot 5a:1.

### Rif (R. Yitzchak Alfasi), as Beit Yosef (R. Yosef Karo) reads it

Frame `rif/beit_yosef`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `both`.
Under those features: fits if filled: `yevama_second_act.both` = later.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (1 value): `yevama_second_act.both` = later

Rows: `p_rif_rule` (yesh in `general_rule`, per own words, maskana) [where both is no]; `p_rif_second` (ein in `yevama_second_act`, per own words, maskana) [plain-text condition, not read: 'The first act is over; the prohibition is back.']; `p_rif_white` (ein in `fringes_white`, per Beit Yosef (R. Yosef Karo), maskana) [where both is other_way]; `p_rif_yev` (yesh in `yevama_forbidden`, per own words, maskana).

Sources: Rif Yevamot 4b:10; Rif Yevamot 5a:1; Beit Yosef, Orach Chayim 9:6:1.

### Ritva (R. Yom Tov b. Avraham), plain reading

Frame `ritva/plain`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `moment`.
Under those features: fits if filled: `yevama_second_act.moment` = before.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {moment}: fits if filled (1 value): `yevama_second_act.moment` = before
- {prohibition, both}: fits if filled (1 value): `yevama_second_act.both` = later
- {prohibition, applies}: fits if filled (2 values): `yevama_forbidden.applies` = all, `yevama_second_act.applies` = releasable

Rows: `p_ritva_fringes` (yesh in `fringes_linen`, per own words, maskana); `p_ritva_second` (ein in `yevama_second_act`, per own words, maskana) [plain-text condition, not read: 'The commandment was already done by the first act.']; `p_ritva_shofar` (ein in `shofar_holy_day`, per own words, maskana) [where moment is before]; `p_ritva_yev` (yesh in `yevama_forbidden`, per own words, maskana).

Sources: Ritva on Yevamot 4a:1; Ritva on Yevamot 20b:3; Ritva on Rosh Hashanah 32b:7.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 8 rows count, 7 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {prohibition}: fits if filled (1 value): `circumcision_leprosy.prohibition` = karet
- {both, moment}: fits if filled (1 value): `parent_orders_sin.both` = later
- {applies, both}: fits if filled (2 values): `lost_object.applies` = releasable, `parent_orders_sin.applies` = releasable

Rows: `p_sa_burning` (ein in `burning_holy`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason; he adds that it is left until the evening and burned then.']; `p_sa_late` (ein in `late_circumcision`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason.']; `p_sa_leaven` (ein in `leaven_holy_day`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason.']; `p_sa_lost` (ein in `lost_object`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason. He speaks of an animal lying under its load.']; `p_sa_mark` (yesh in `circumcision_leprosy`, per own words, maskana) *(model-inferred)*; `p_sa_parent` (ein in `parent_orders_sin`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason.']; `p_sa_rapist` (ein in `rapist_forbidden`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason.']; `p_sa_white` (ein in `fringes_white`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason why the commandment does not set it aside.'].

Sources: Shulchan Arukh, Orach Chayim 506:4; Shulchan Arukh, Yoreh De'ah 266:2; Shulchan Arukh, Orach Chayim 331:4; Shulchan Arukh, Orach Chayim 446:1; Shulchan Arukh, Choshen Mishpat 272:2; Shulchan Arukh, Yoreh De'ah 266:1; Shulchan Arukh, Yoreh De'ah 240:15; Shulchan Arukh, Even HaEzer 177:4; Shulchan Arukh, Orach Chayim 9:2; Shulchan Arukh, Orach Chayim 9:6.

### Shulchan Arukh (R. Yosef Karo), as Beit Shmuel (R. Shmuel b. Uri Shraga Phoebus) reads it

Frame `shulchan_arukh/beit_shmuel`. 9 rows count, 14 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {prohibition, both}: fits if filled (1 value): `circumcision_leprosy.prohibition` = karet
- {both, moment}: fits if filled (1 value): `parent_orders_sin.both` = later
- {prohibition, applies}: fits if filled (3 values): `circumcision_leprosy.prohibition` = karet, `rapist_forbidden.applies` = all, `yevama_forbidden.applies` = releasable
- {applies, both}: fits if filled (3 values): `lost_object.applies` = releasable, `parent_orders_sin.applies` = releasable, `yevama_forbidden.applies` = all

Rows: `p_sa_burning` (ein in `burning_holy`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason; he adds that it is left until the evening and burned then.']; `p_sa_late` (ein in `late_circumcision`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason.']; `p_sa_leaven` (ein in `leaven_holy_day`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason.']; `p_sa_lost` (ein in `lost_object`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason. He speaks of an animal lying under its load.']; `p_sa_mark` (yesh in `circumcision_leprosy`, per own words, maskana) *(model-inferred)*; `p_sa_parent` (ein in `parent_orders_sin`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason.']; `p_sa_rapist` (ein in `rapist_forbidden`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason.']; `p_sa_white` (ein in `fringes_white`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason why the commandment does not set it aside.']; `p_sa_yev` (yesh in `yevama_forbidden`, per Beit Shmuel (R. Shmuel b. Uri Shraga Phoebus), maskana).

Sources: Shulchan Arukh, Orach Chayim 506:4; Shulchan Arukh, Yoreh De'ah 266:2; Shulchan Arukh, Orach Chayim 331:4; Shulchan Arukh, Orach Chayim 446:1; Shulchan Arukh, Choshen Mishpat 272:2; Shulchan Arukh, Yoreh De'ah 266:1; Shulchan Arukh, Yoreh De'ah 240:15; Shulchan Arukh, Even HaEzer 177:4; Shulchan Arukh, Orach Chayim 9:2; Shulchan Arukh, Orach Chayim 9:6; Shulchan Arukh, Even HaEzer 174:1; Beit Shmuel 174:1.

### Shulchan Arukh (R. Yosef Karo), as Vilna Gaon (Be'ur HaGra) reads it

Frame `shulchan_arukh/gra`. 9 rows count, 14 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both, moment}: fits if filled (1 value): `parent_orders_sin.both` = later
- {applies, both}: fits if filled (2 values): `lost_object.applies` = releasable, `parent_orders_sin.applies` = releasable
- {prohibition, moment}: fits if filled (5 values): `burning_holy.moment` = before, `circumcision_leprosy.prohibition` = karet, `late_circumcision.moment` = before, `leaven_holy_day.moment` = before, `parent_orders_sin.moment` = before

Rows: `p_sa_blood` (yesh in `covering_blood`, per Vilna Gaon (Be'ur HaGra), contested) [plain-text condition, not read: 'After the fact, once he has slaughtered.']; `p_sa_burning` (ein in `burning_holy`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason; he adds that it is left until the evening and burned then.']; `p_sa_late` (ein in `late_circumcision`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason.']; `p_sa_leaven` (ein in `leaven_holy_day`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason.']; `p_sa_lost` (ein in `lost_object`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason. He speaks of an animal lying under its load.']; `p_sa_mark` (yesh in `circumcision_leprosy`, per own words, maskana) *(model-inferred)*; `p_sa_parent` (ein in `parent_orders_sin`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason.']; `p_sa_rapist` (ein in `rapist_forbidden`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason.']; `p_sa_white` (ein in `fringes_white`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason why the commandment does not set it aside.'].

Sources: Shulchan Arukh, Orach Chayim 498:15; Beur HaGra on Shulchan Arukh, Orach Chayim 498:15:1; Shulchan Arukh, Orach Chayim 506:4; Shulchan Arukh, Yoreh De'ah 266:2; Shulchan Arukh, Orach Chayim 331:4; Shulchan Arukh, Orach Chayim 446:1; Shulchan Arukh, Choshen Mishpat 272:2; Shulchan Arukh, Yoreh De'ah 266:1; Shulchan Arukh, Yoreh De'ah 240:15; Shulchan Arukh, Even HaEzer 177:4; Shulchan Arukh, Orach Chayim 9:2; Shulchan Arukh, Orach Chayim 9:6.

### Shulchan Arukh (R. Yosef Karo), as Magen Avraham (R. Avraham Gombiner) reads it

Frame `shulchan_arukh/magen_avraham`. 9 rows count, 8 clashing pairs. Features named in its rows' conditions: `prohibition`.
Under those features: fits if filled: `circumcision_leprosy.prohibition` = karet.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {prohibition}: fits if filled (1 value): `circumcision_leprosy.prohibition` = karet
- {both, moment}: fits if filled (1 value): `parent_orders_sin.both` = later

Rows: `p_sa_burning` (ein in `burning_holy`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason; he adds that it is left until the evening and burned then.']; `p_sa_late` (ein in `late_circumcision`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason.']; `p_sa_leaven` (ein in `leaven_holy_day`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason.']; `p_sa_lost` (ein in `lost_object`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason. He speaks of an animal lying under its load.']; `p_sa_mark` (yesh in `circumcision_leprosy`, per own words, maskana) *(model-inferred)*; `p_sa_parent` (ein in `parent_orders_sin`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason.']; `p_sa_rapist` (ein in `rapist_forbidden`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason.']; `p_sa_shofar` (ein in `shofar_holy_day`, per Magen Avraham (R. Avraham Gombiner), maskana) [where prohibition is with_aseh]; `p_sa_white` (ein in `fringes_white`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'He gives no reason why the commandment does not set it aside.'].

Sources: Shulchan Arukh, Orach Chayim 506:4; Shulchan Arukh, Yoreh De'ah 266:2; Shulchan Arukh, Orach Chayim 331:4; Shulchan Arukh, Orach Chayim 446:1; Shulchan Arukh, Choshen Mishpat 272:2; Shulchan Arukh, Yoreh De'ah 266:1; Shulchan Arukh, Yoreh De'ah 240:15; Shulchan Arukh, Even HaEzer 177:4; Shulchan Arukh, Orach Chayim 586:21; Magen Avraham 586:23; Shulchan Arukh, Orach Chayim 9:2; Shulchan Arukh, Orach Chayim 9:6.

### Tosafot, plain reading, taking the alternative `p_tos_matza_before`

Frame `tosafot/plain #p_tos_matza_before`. 8 rows count, 7 clashing pairs. Features named in its rows' conditions: `both`, `place`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {prohibition}: fits if filled (1 value): `circumcision_leprosy.prohibition` = karet

Rows: `p_tos_bone` (ein in `passover_bone`, per own words, maskana) [where place is temple]; `p_tos_burning` (ein in `burning_holy`, per own words, maskana) [where both is later]; `p_tos_half` (ein in `half_slave`, per own words, maskana) [where both is other_way]; `p_tos_mark` (yesh in `circumcision_leprosy`, per own words, maskana) [plain-text condition, not read: 'Thirteen covenants were made over circumcision, so nothing can be learned from it for other cases with a positive commandment beside the prohibition.']; `p_tos_matza_before` (ein in `new_grain_matza`, per own words, contested) [plain-text condition, not read: 'A commandment given before Sinai does not set aside a prohibition given after it.']; `p_tos_parent` (ein in `parent_orders_sin`, per own words, maskana) [plain-text condition, not read: 'The verse shows that honour is not stronger than other commandments, and it only prepares for the commandment, so the fringes teach nothing about it.']; `p_tos_rapist` (ein in `rapist_forbidden`, per own words, maskana) [plain-text condition, not read: 'A commandment that depends on her wish does not count as one that can set aside a prohibition.']; `p_tos_second` (ein in `yevama_second_act`, per own words, maskana) [plain-text condition, not read: 'The commandment was already done by the first act.'].

Sources: Tosafot on Zevachim 97b:5:1; Tosafot on Yevamot 5b:5:2; Tosafot on Gittin 41a:12:1; Tosafot on Shabbat 132b:9:1; Tosafot on Kiddushin 38a:1:1; Tosafot on Yevamot 6a:2:1; Tosafot on Ketubot 40a:2:1; Tosafot on Yevamot 20b:14:2.

### Tosafot, plain reading, taking the alternative `p_tos_matza_decree`

Frame `tosafot/plain #p_tos_matza_decree`. 8 rows count, 12 clashing pairs. Features named in its rows' conditions: `both`, `place`.
Under those features: fits if filled: `parent_orders_sin.both` = later, `yevama_second_act.both` = later.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (3 values): `parent_orders_sin.both` = later, `passover_bone.both` = later, `yevama_second_act.both` = later
- {prohibition, applies, place}: fits if filled (4 values): `circumcision_leprosy.prohibition` = karet, `half_slave.applies` = releasable, `rapist_forbidden.applies` = releasable, `yevama_second_act.applies` = releasable
- {applies, moment}: fits if filled (5 values): `burning_holy.moment` = before, `parent_orders_sin.applies` = releasable, `passover_bone.moment` = before, `rapist_forbidden.applies` = releasable, `yevama_second_act.applies` = releasable

Rows: `p_tos_bone` (ein in `passover_bone`, per own words, maskana) [where place is temple]; `p_tos_burning` (ein in `burning_holy`, per own words, maskana) [where both is later]; `p_tos_half` (ein in `half_slave`, per own words, maskana) [where both is other_way]; `p_tos_mark` (yesh in `circumcision_leprosy`, per own words, maskana) [plain-text condition, not read: 'Thirteen covenants were made over circumcision, so nothing can be learned from it for other cases with a positive commandment beside the prohibition.']; `p_tos_matza_decree` (yesh in `new_grain_matza`, per own words, contested); `p_tos_parent` (ein in `parent_orders_sin`, per own words, maskana) [plain-text condition, not read: 'The verse shows that honour is not stronger than other commandments, and it only prepares for the commandment, so the fringes teach nothing about it.']; `p_tos_rapist` (ein in `rapist_forbidden`, per own words, maskana) [plain-text condition, not read: 'A commandment that depends on her wish does not count as one that can set aside a prohibition.']; `p_tos_second` (ein in `yevama_second_act`, per own words, maskana) [plain-text condition, not read: 'The commandment was already done by the first act.'].

Sources: Tosafot on Zevachim 97b:5:1; Tosafot on Yevamot 5b:5:2; Tosafot on Gittin 41a:12:1; Tosafot on Shabbat 132b:9:1; Tosafot on Kiddushin 38a:1:1; Tosafot on Yevamot 6a:2:1; Tosafot on Ketubot 40a:2:1; Tosafot on Yevamot 20b:14:2.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `circumcision_leprosy.prohibition` | karet | 6 | `baraita_milah_leprosy/rav_ashi`, `rambam/plain`, `shulchan_arukh/plain`, `shulchan_arukh/beit_shmuel`, `shulchan_arukh/magen_avraham`, `tosafot/plain #p_tos_matza_before` |
| `yevama_second_act.both` | later | 6 | `baraita_yevamot_20b/plain`, `nimukei_yosef/plain`, `rambam/plain`, `rif/plain`, `rif/beit_yosef`, `tosafot/plain #p_tos_matza_decree` |
| `leper_kohen.moment` | same | 2 | `rashba/plain`, `ri/tosafot` |
| `offerings_shabbat.both` | no | 2 | `gemara_yevamot_3b/plain`, `rambam/plain` |
| `parent_orders_sin.both` | later | 2 | `shulchan_arukh/gra`, `tosafot/plain #p_tos_matza_decree` |
| `yavam_sister.both` | later | 2 | `baraita_yevamot_3b/ri`, `gemara_yevamot_3b/plain` |
| `execution_shabbat.both` | later | 1 | `rambam/plain` |
| `honour_cook.both` | later | 1 | `rashi/plain` |
| `honour_cook.moment` | before | 1 | `rashba/plain` |
| `honour_drive.both` | later | 1 | `gemara_yevamot_3b/plain` |
| `leper_nazir.moment` | same | 1 | `rashi/plain` |
| `leprosy_service.both` | later | 1 | `meiri/plain` |
| `lost_object.applies` | all | 1 | `rambam/plain` |
| `parent_orders_sin.applies` | all | 1 | `rambam/plain` |
| `passover_bone.both` | later | 1 | `tosafot/plain #p_tos_matza_decree` |
| `temple_building.both` | later | 1 | `gemara_yevamot_3b/plain` |
| `temple_building.prohibition` | karet | 1 | `l_temple_rule` |
| `temple_building.prohibition` | with_aseh | 1 | `rambam/plain` |
| `widow_high_priest_yevama.applies` | all | 1 | `rambam/plain` |
| `widow_high_priest_yevama.applies` | releasable | 1 | `ri/tosafot` |
| `yevama_second_act.moment` | before | 1 | `ritva/plain` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_bar_bone_first` (yesh in `passover_bone`, per own words, hava_amina) in `baraita_bone_85a/plain` (the reading names no feature, so tested on the whole schema: `prohibition`, `applies`, `both`, `moment`, `place`): fits with the other rows of that reading. Sources: Pesachim 85a:3.
- `p_bar_cook` (ein in `honour_cook`, per the Gemara, deflected) [plain-text condition, not read: 'A verse says so here: 'all of you owe Me honour'.'] in `baraita_honour_shabbat/plain` (the reading names no feature, so tested on the whole schema: `prohibition`, `applies`, `both`, `moment`, `place`): fits with the other rows of that reading. Sources: Yevamot 5b:13; Yevamot 5b:14.
- `p_bar_mark_first` (yesh in `circumcision_leprosy`, per the Gemara, hava_amina) in `baraita_milah_leprosy/plain` (the reading names no feature, so tested on the whole schema: `prohibition`, `applies`, `both`, `moment`, `place`): fits with the other rows of that reading. Sources: Shabbat 132b:9.
- `p_bs_tosafot` (ein in `fringes_linen`, per Tosafot, rejected) [plain-text condition, not read: 'Both can be kept, since the commandment of blue is only for a wool garment.'] in `beit_shammai/tosafot` (the reading names no feature, so tested on the whole schema: `prohibition`, `applies`, `both`, `moment`, `place`): fits with the other rows of that reading. Sources: Menachot 40a:1; Tosafot on Menachot 40a:1:1.
- `p_disciple_first` (yesh in `execution_shabbat`, per the Gemara, hava_amina) in `disciple_r_yishmael_6b/plain` (the reading names no feature, so tested on the whole schema: `prohibition`, `applies`, `both`, `moment`, `place`): fits with the other rows of that reading. Sources: Yevamot 7a:5.
- `p_gedila_blessing` (yesh in `kohen_blessing`, per R. Aha (Yerushalmi), rejected) in `gedila_brother_r_abba/r_acha_yerushalmi` (the reading names no feature, so tested on the whole schema: `prohibition`, `applies`, `both`, `moment`, `place`): fits with the other rows of that reading. Sources: Jerusalem Talmud Berakhot 3:1:19; Jerusalem Talmud Nazir 7:1:11.
- `p_gem_absorbed_q` (yesh in `absorbed_offering`, per own words, deflected) in `gemara_zevachim_97b/plain` (the reading names no feature, so tested on the whole schema: `prohibition`, `applies`, `both`, `moment`, `place`): fits with the other rows of that reading. Sources: Zevachim 97b:4.
- `p_gem_blood_moment` (ein in `covering_blood`, per own words, deflected) [plain-text condition, not read: 'When he breaks the prohibition he is not yet doing the commandment.'] in `gemara_beitzah_8b/plain` (tested on the features that reading names: `prohibition`): fits with the other rows of that reading. Sources: Beitzah 8b:5; Beitzah 8b:6.
- `p_gem_burning_q` (yesh in `burning_holy`, per own words, deflected) in `gemara_pesachim_83b/plain` (the reading names no feature, so tested on the whole schema: `prohibition`, `applies`, `both`, `moment`, `place`): fits with the other rows of that reading. Sources: Pesachim 83b:11.
- `p_gem_bw` (yesh in `yavam_brothers_wife`, per own words, deflected) in `gemara_yevamot_3b/plain` (tested on the features that reading names: `prohibition`, `applies`): conflicts with that reading whatever the unknown values: `p_gem_bw` (yesh) against `p_gem_karet` (ein). Sources: Yevamot 7a:11; Yevamot 7b:3; Yevamot 8a:6; Yevamot 3b:17.
- `p_gem_cook` (yesh in `honour_cook`, per own words, deflected) in `gemara_yevamot_3b/plain` (tested on the features that reading names: `prohibition`, `applies`): conflicts with that reading whatever the unknown values: `p_gem_cook` (yesh) against `p_gem_karet` (ein). Sources: Yevamot 5b:14; Yevamot 3b:17.
- `p_gem_exec` (yesh in `execution_shabbat`, per own words, deflected) in `gemara_yevamot_3b/plain` (tested on the features that reading names: `prohibition`, `applies`): conflicts with that reading whatever the unknown values: `p_gem_exec` (yesh) against `p_gem_karet` (ein). Sources: Yevamot 6b:12; Yevamot 3b:17.
- `p_gem_milah_src` (yesh in `circumcision_shabbat`, per own words, deflected) in `gemara_yevamot_3b/plain` (tested on the features that reading names: `prohibition`, `applies`): conflicts with that reading whatever the unknown values: `p_gem_milah_src` (yesh) against `p_gem_karet` (ein). Sources: Yevamot 3b:17; Yevamot 5b:7.
- `p_gem_offer_src` (yesh in `offerings_shabbat`, per own words, deflected) in `gemara_yevamot_3b/plain` (tested on the features that reading names: `prohibition`, `applies`): conflicts with that reading whatever the unknown values: `p_gem_offer_src` (yesh) against `p_gem_karet` (ein). Sources: Yevamot 3b:17; Yevamot 5b:8; Yevamot 5b:9; Yevamot 5b:10.
- `p_gem_temple_infer` (yesh in `temple_building`, per own words, deflected) in `gemara_yevamot_3b/plain` (tested on the features that reading names: `prohibition`, `applies`): conflicts with that reading unless unknown values are filled: `temple_building.prohibition` = with_aseh. Sources: Yevamot 6a:8.
- `p_kahana_rapist` (yesh in `rapist_forbidden`, per own words, deflected) in `rav_kahana_ketubot_40a/plain` (the reading names no feature, so tested on the whole schema: `prohibition`, `applies`, `both`, `moment`, `place`): fits with the other rows of that reading. Sources: Ketubot 40a:2.
- `p_ma_leaven_first` (ein in `leaven_holy_day`, per own words, rejected) [where prohibition is with_aseh] in `magen_avraham/plain` (tested on the features that reading names: `prohibition`): fits with the other rows of that reading. Sources: Magen Avraham 446:2.
- `p_md_not` (ein in `yevama_forbidden`, per the Gemara, rejected) [plain-text condition, not read: 'Both can be kept by halitza.'] in `md_not_exempts_yev_21a/plain` (the reading names no feature, so tested on the whole schema: `prohibition`, `applies`, `both`, `moment`, `place`): fits with the other rows of that reading. Sources: Yevamot 21a:1.
- `p_mishna_yev_halitza` (ein in `yevama_forbidden`, per Rava, rejected) [plain-text condition, not read: 'Both can be kept by halitza.'] in `mishna_yevamot_20a/rava` (tested on the features that reading names: `prohibition`): fits with the other rows of that reading. Sources: Yevamot 20b:16.
- `p_mishna_yev_holy` (ein in `yevama_forbidden`, per Rava, rejected) [plain-text condition, not read: 'A positive commandment, 'they shall be holy', is joined to it.'] in `mishna_yevamot_20a/rava` (tested on the features that reading names: `prohibition`): fits with the other rows of that reading. Sources: Yevamot 20b:6; Yevamot 20b:7; Yevamot 20b:8.
- `p_mishna_yev_rav` (ein in `yevama_forbidden`, per Rav, rejected) [plain-text condition, not read: 'A verse says so here: 'his yevama' goes up to halitza and not to levirate marriage.'] in `mishna_yevamot_20a/rav` (tested on the features that reading names: `prohibition`): fits with the other rows of that reading. Sources: Yevamot 20a:18.
- `p_rabba_blood` (yesh in `covering_blood`, per the Gemara, rejected) [plain-text condition, not read: 'When he surely owes the covering.'] in `rabba/plain` (the reading names no feature, so tested on the whole schema: `prohibition`, `applies`, `both`, `moment`, `place`): fits with the other rows of that reading. Sources: Beitzah 8b:2; Beitzah 8b:4.
- `p_rabbanan_src_beard` (yesh in `general_rule`, per the Gemara, deflected) in `rabbanan_yevamot_5a/plain` (the reading names no feature, so tested on the whole schema: `prohibition`, `applies`, `both`, `moment`, `place`): fits with the other rows of that reading. Sources: Yevamot 5a:5; Yevamot 5a:6.
- `p_rabbanan_src_head` (yesh in `general_rule`, per the Gemara, deflected) in `rabbanan_yevamot_5a/plain` (the reading names no feature, so tested on the whole schema: `prohibition`, `applies`, `both`, `moment`, `place`): fits with the other rows of that reading. Sources: Yevamot 5a:2.
- `p_rabbanan_src_nazir` (yesh in `general_rule`, per the Gemara, deflected) in `rabbanan_yevamot_5a/plain` (the reading names no feature, so tested on the whole schema: `prohibition`, `applies`, `both`, `moment`, `place`): fits with the other rows of that reading. Sources: Yevamot 5a:8.
- `p_rava_head` (yesh in `leper_head`, per the Gemara, rejected) [plain-text condition, not read: 'Shaving the whole head at once is not rounding; the verse is for one who rounded the corners first and shaved the rest after.'] in `rava/plain` (tested on the features that reading names: `prohibition`): conflicts with that reading whatever the unknown values: `p_rava_head` (yesh) against `p_rava_karet_rule` (ein). Sources: Nazir 58a:3; Nazir 58a:4; Yevamot 8a:9.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'A commandment given before Sinai does not set aside a prohibition given after it.': `p_tos_matza_before`.
- 'A commandment that depends on her wish does not count as one that can set aside a prohibition.': `p_tos_rapist`.
- 'A positive commandment, 'they shall be holy', is joined to it.': `p_mishna_yev_holy`.
- 'A prohibition is not put aside for money. By the other reason alone it might be, since it is for kohanim only.': `p_ri_lost`.
- 'A verse says so here: 'all of you owe Me honour'.': `p_bar_cook`, `p_bar_drive`, `p_bar_parent`, `p_rambam_parent`.
- 'A verse says so here: 'and the leper' adds the High Priest.': `p_bar_hpl`.
- 'A verse says so here: 'beside her'.': `p_bar_sister`.
- 'A verse says so here: 'his wife', a woman fit for him.': `p_mishna_rapist`.
- 'A verse says so here: 'his yevama' goes up to halitza and not to levirate marriage.': `p_mishna_yev_rav`.
- 'A verse says so here: 'keep My Sabbaths and fear My sanctuary'.': `p_bar_temple`.
- 'A verse says so here: 'one wounded in the stones shall not come into the congregation'. The first act is over.': `p_bar_second`.
- 'A verse says so here: 'that alone may be done for you'.': `p_late_rava`, `p_burn_rava`.
- 'A verse says so here: 'the burnt offering of Shabbat on its Shabbat', and not a weekday's on a holy day.': `p_late_abaye`, `p_burn_abaye`.
- 'A verse says so here: 'the flesh', even with a mark on it. It is needed, in one version, because leprosy may be the stricter, since it sets aside the Temple service (132b:8); in the other, because the mark has a positive commandment beside its prohibition (132b:9).': `p_bar_mark`.
- 'A verse says so here: 'the flesh'.': `p_yoshiya_mark`.
- 'A verse says so here: 'they shall not break a bone in it', said again of the second Passover.': `p_bar_bone`.
- 'A verse says so here: 'until morning', written twice, gives a second morning for the burning.': `p_late_chizkiyah`, `p_burn_chizkiyah`.
- 'A verse says so here: 'you shall not burn a fire in all your dwellings', which teaches of the courts.': `p_disciple_exec`.
- 'A verse says so here: 'you shall not burn a fire', a warning to the court.': `p_rambam_exec`.
- 'A verse says so here: 'you shall surely send'.': `p_rava_bird`.
- 'A verse says so here; without it we would think that honour does set aside Shabbat, since there is no other way to do it.': `p_rashi_cook`.
- 'After the fact, once he has slaughtered.': `p_sa_blood`.
- 'An open exception for fringes, from the two verses written side by side: he could make a wool garment and have no mixture.': `p_meiri_fringes`.
- 'Both can be kept by halitza.': `p_mishna_yev_halitza`, `p_md_not`.
- 'Both can be kept, since the commandment of blue is only for a wool garment.': `p_bs_tosafot`.
- 'By Torah law she is not for levirate marriage at all; the extra word 'his yevama' adds her only to halitza.': `p_rav_widow`.
- 'Each has a strength of its own: the Passover offering carries karet, the daily offering is constant, both are for the Temple, and all of them came before Sinai.': `p_gem_offer`.
- 'Except where the commandment is written beside the prohibition.': `p_yose_rule`, `p_mikraot_rule`.
- 'He does not count a positive commandment on a holy day. What stops the circumcision is the verse, 'that alone may be done for you'.': `p_tos_late`.
- 'He gives no reason here.': `p_rambam_blood`.
- 'He gives no reason here; of a holy day he says elsewhere that it has both (Rest on a Holiday 3:8).': `p_rambam_late`.
- 'He gives no reason why the commandment does not set it aside.': `p_sa_white`.
- 'He gives no reason.': `p_sa_late`, `p_rambam_leaven`, `p_sa_leaven`, `p_sa_rapist`, `p_sa_parent`, `p_acha_blessing`.
- 'He gives no reason. He speaks of an animal lying under its load.': `p_sa_lost`.
- 'He gives no reason; he adds that it is left until the evening and burned then.': `p_sa_burning`.
- 'He may not burn it even where it lies. The Rema does not say why.': `p_rema_leaven`.
- 'He writes of a holy day, and gives no reason.': `p_rambam_temple`.
- 'If she refuses there is no commandment at all, and she is told to refuse.': `p_rashi_rapist`.
- 'If she says that she does not want him there is no commandment, unlike circumcision through a mark.': `p_zevid_rapist`.
- 'It gives no reason here.': `p_mishna_bird`.
- 'It is like the burning of holy things, a positive commandment that does not set aside a holy day.': `p_km_leaven`.
- 'Learned from what the grown man and the eight-day-old, who have a verse, share.': `p_abaye_mark`.
- 'Leprosy is stricter than the service.': `p_safra_service`.
- 'Once he has slaughtered.': `p_chavraya_blood`, `p_yona_blood`, `p_taz_blood`.
- 'Only beside a thread of blue wool, which has already made the garment a mixture.': `p_yehuda_white`.
- 'Shaving the whole head at once is not rounding; the verse is for one who rounded the corners first and shaved the rest after.': `p_rava_head`.
- 'The Torah ruled it for the honour of parents in every case, even where he is doing the commandment itself.': `p_ri_drive`.
- 'The Torah showed it here: 'a rest' makes the holy day a positive commandment as well as a prohibition.': `p_meiri_late`.
- 'The Torah showed it here: 'until morning', written twice, gives a second morning for the burning.': `p_meiri_burning`.
- 'The commandment is not written beside the prohibition.': `p_yose_matza`.
- 'The commandment itself carries karet.': `p_rambam_milah_shabbat`, `p_rambam_offer`.
- 'The commandment was already done by the first act.': `p_mishna_second`, `p_tos_second`, `p_ritva_second`, `p_ny_second`, `p_rambam_second`.
- 'The days of his confirmed leprosy do not count for his vow and he is not holy in them, so the nazir's positive commandment lapses and only the prohibition is left.': `p_rambam_nazir`.
- 'The first act is over; the prohibition is back.': `p_rif_second`.
- 'The forbidden act only prepares for the commandment, and that is already learned from the honour of parents.': `p_gem_temple`.
- 'The forbidden act only prepares for the commandment.': `p_gem_drive`.
- 'The prohibition carries karet.': `p_rava_karet_rule`.
- 'The verse shows that honour is not stronger than other commandments, and it only prepares for the commandment, so the fringes teach nothing about it.': `p_tos_parent`.
- 'They do not read the two verses together, so nothing permits the mixture in fringes.': `p_bs_rashi`.
- 'Thirteen covenants were made over circumcision, so nothing can be learned from it for other cases with a positive commandment beside the prohibition.': `p_tos_mark`.
- 'Thirteen covenants were made over circumcision. Also, it was given before Sinai.': `p_gem_milah`.
- 'When he breaks the prohibition he is not yet doing the commandment.': `p_gem_blood_moment`.
- 'When he surely owes the covering.': `p_rabba_blood`.
- 'While the commandment applies, by day.': `p_zeira_fringes`.
