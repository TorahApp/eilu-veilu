# Logic check for הואיל (`hoil`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `question`, what is asked? (liability: is one who did it punished?; permitted: may he do it to begin with (לכתחלה)?; status: what is the thing, or the man, now?), `result`, what does a yes lead to? (lenient: leniency (לקולא); strict: stringency (לחומרא)), `act`, is an act still lacking? (blank where disputed) (none: no act is lacking (לא מחוסר מעשה); needed: an act is still lacking (מחוסר מעשה)), `chance`, how likely is it? (likely: likely (שכיח); unlikely: not common (לא שכיח); gone: it cannot happen (any more)), `whose`, whom would the possibility concern? (his: the man himself (לדידיה); others: others, such as guests, a priest or a child (לאורחין)), `count`, how many "sinces" does it take? (one: one (חד הואיל); two: two (תרי הואיל)), `need`, is there a pressing need? (given only where a text raises it) (pressing: Shabbat's needs, a loss, duress or ill will (שעת הדחק, פסידא, אונס, איבה); none: none).
Rows the text only raises (certainty: possible), left out of every reading: `p_eliezer_benefit_ran`, `p_yehoshua_ask_maor`, `p_eliezer_ask_rashi`, `p_eliezer_bake_papa`, `p_eliezer_bake_papa_rashi`, `p_yehoshua_bake_shisha`, `p_eliezer_weekday_papa`, `p_yehoshua_weekday_shisha`, `p_eliezer_weekday_ramban`, `p_tk_showbread`, `p_rashbag_showbread`, `p_sa_troops`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

- **Meiri (R. Menachem HaMeiri), plain reading**: `p_meiri_uncirc` (ein) against `p_meiri_uncirc_46` (yesh). Rows: `p_meiri_uncirc` (ein in `uncircumcised`, per own words, maskana) [where act is needed]; `p_meiri_uncirc_46` (yesh in `uncircumcised`, per own words, maskana) [where result is strict]. Sources: Meiri on Pesachim 62a:1; Meiri on Pesachim 46b:8.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_dogs_outright`** (Rambam (Mishneh Torah); raised by Lechem Mishneh (R. Avraham di Boton); outcome answered): `p_rambam_dogs_lm` (yesh in `dogs_dough`, per Lechem Mishneh (R. Avraham di Boton), maskana) [where question is permitted] vs `p_rambam_outright` (ein in `bake_outright`, per Lechem Mishneh (R. Avraham di Boton), maskana) [where question is permitted, result is lenient]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `dogs_dough.act` = needed (not recorded; other unrecorded values may also part them). Recorded answer: Baking all of it for dogs is forbidden with no lashes. A dough that is partly the shepherds' is one step easier, so it is allowed. Sources: Lechem Mishneh on Mishneh Torah, Rest on a Holiday 1:14:2; Mishneh Torah, Rest on a Holiday 1:9.
- **`l_outright_rabba`** (Rabba; raised by Ba'al HaMaor (R. Zerachya HaLevi); outcome answered): `p_rabba_weekday` (yesh in `bake_for_weekday`, per own words, maskana) [where act is none] vs `p_rabba_outright` (ein in `bake_outright`, per Ba'al HaMaor (R. Zerachya HaLevi), maskana) [where question is permitted, result is lenient, need is none]. The map records an answer. Features: recorded case values part the two ends on `question`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rabba_weekday`, {question} fits as recorded. In the whole reading of `p_rabba_outright`, {question} does not fit. Recorded answer: A baraita forbids baking from a festival for Shabbat, and all the more for a weekday. No one asks from it against Rabba, so he speaks only of lashes. Sources: HaMaor HaKatan on Pesachim 14b:1; Pesachim 46b:5; Pesachim 62a:4; Pesachim 62a:5.
- **`l_pesach_goat`** (Rav Chisda; raised by the Gemara; outcome answered): `p_chisda_pesach` (ein in `pesach_outside`, per the Gemara, maskana) [where act is needed] vs `p_chisda_goat` (yesh in `goat_outside`, per own words, maskana) [where act is none]. The map records an answer. Features: recorded case values and the rows' structured conditions part the two ends on `act`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_chisda_pesach`, {act} does not fit. In the whole reading of `p_chisda_goat`, {act} does not fit. Recorded answer: The lamb must first lose its name. The goat need not: both goats are sin offerings (Rashi). Sources: Yoma 63a:2; Yoma 63a:5; Yoma 62b:17; Yoma 62b:18.
- **`l_pesach_rabba`** (Rabba; raised by the Gemara; outcome answered): `p_rabba_pesach_shimi` (ein in `pesach_outside`, per Rabba bar Shimi, contested) [where act is needed] vs `p_rabba_goat_shimi` (yesh in `goat_outside`, per Rabba bar Shimi, contested) [where act is none]. The map records an answer. Features: recorded case values and the rows' structured conditions part the two ends on `act`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rabba_pesach_shimi`, {act} fits as recorded. In the whole reading of `p_rabba_goat_shimi`, {act} fits as recorded. Recorded answer: The same answer as for Rav Chisda: the lamb must first lose its name, and the goat need not. Sources: Yoma 63a:6; Yoma 63a:5; Yoma 62b:17.
- **`l_pesach_uncirc`** (Rav Chisda; raised by Ba'al HaMaor (R. Zerachya HaLevi); outcome answered): `p_chisda_pesach` (ein in `pesach_outside`, per the Gemara, maskana) [where act is needed] vs `p_chisda_uncirc` (yesh in `uncircumcised`, per Rav Ashi, contested) [where result is strict]. The map records an answer. Features: recorded case values part the two ends on `question`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_chisda_pesach`, {question} does not fit. In the whole reading of `p_chisda_uncirc`, {question} does not fit. Recorded answer: An act lacking in the owner does not stop Rav Chisda. An act lacking in the offering itself does. Sources: HaMaor HaKatan on Pesachim 14b:1; Yoma 63a:5; Pesachim 62a:2; Pesachim 62a:5.
- **`l_plow_crush`** (Rabba; raised by Riva (R. Yitzchak b. Asher); outcome answered): `p_rabba_uncirc` (ein in `uncircumcised`, per the Gemara, maskana) [where act is needed] vs `p_rabba_crush` (yesh in `plow_birds_blood`, per Riva (R. Yitzchak b. Asher), maskana) [plain-text condition, not read: 'even where a small act is lacking, such as crushing the stones, if it is one he may do on the festival']. The map records an answer. Features: recorded case values part the two ends on `question`, `result`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_rabba_uncirc`, {question, result} (tested together) fits as recorded. In the whole reading of `p_rabba_crush`, {question, result} (tested together) fits as recorded. Recorded answer: Circumcision is a weightier act than crushing. Sources: Tosafot on Pesachim 62a:5:1; Pesachim 62a:5; Pesachim 47b:3.
- **`l_teruma_nazir`** (Sumchus; raised by the Gemara; outcome answered): `p_sumchus_teruma` (ein in `eruv_teruma`, per the Gemara, maskana) [where act is needed] vs `p_sumchus_nazir` (yesh in `eruv_nazir`, per the Gemara, maskana). The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `eruv_nazir.act` = none (not recorded; other unrecorded values may also part them). Recorded answer: Released wine can be drunk at once. From released produce he would have to separate teruma anew, and that is forbidden at twilight. Sources: Eruvin 30b:8; Eruvin 30b:11; Eruvin 30b:7.
- **`l_uncirc_chisda`** (Rav Chisda; raised by the Gemara; outcome answered): `p_chisda_uncirc` (yesh in `uncircumcised`, per Rav Ashi, contested) [where result is strict] vs `p_chisda_weekday` (ein in `bake_for_weekday`, per own words, maskana) [where result is lenient]. The map records an answer. Features: recorded case values part the two ends on `result`, `act`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_chisda_uncirc`, {result, act} (tested together) does not fit. In the whole reading of `p_chisda_weekday`, {result, act} (tested together) fits as recorded. Recorded answer: He refuses it for leniency and accepts it for stringency. Sources: Pesachim 62a:3; Pesachim 62a:2; Pesachim 62a:5; Pesachim 46b:5.
- **`l_uncirc_rabba`** (Rabba; raised by the Gemara; outcome answered): `p_rabba_uncirc` (ein in `uncircumcised`, per the Gemara, maskana) [where act is needed] vs `p_rabba_weekday` (yesh in `bake_for_weekday`, per own words, maskana) [where act is none]. The map records an answer. Features: recorded case values part the two ends on `act`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rabba_uncirc`, {act} fits as recorded. In the whole reading of `p_rabba_weekday`, {act} fits as recorded. Recorded answer: Circumcision is an act that is still lacking. For guests nothing is lacking. Sources: Pesachim 62a:5; Pesachim 46b:5; Pesachim 62a:4.

## 3. Readings with clashing rows

29 readings with rows whose stances clash; 68 hold one stance throughout (or have one row).

### Vilna Gaon (Be'ur HaGra), plain reading

Frame `gra/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `question`, `result`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {need}: fits if filled (1 value): `bake_for_weekday.need` = pressing

Rows: `p_gra_outright` (ein in `bake_outright`, per own words, maskana) [where question is permitted, result is lenient]; `p_gra_weekday` (yesh in `bake_for_weekday`, per own words, maskana).

Sources: Beur HaGra on Shulchan Arukh, Orach Chayim 503:1:9; Beur HaGra on Shulchan Arukh, Orach Chayim 503:1:11.

### Magen Avraham (R. Avraham Gombiner), plain reading

Frame `magen_avraham/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `question`, `result`, `chance`, `need`.
Under those features: fits if filled: `fasting_cook.chance` = gone.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {chance}: fits if filled (1 value): `fasting_cook.chance` = gone
- {need}: fits if filled (2 values): `bake_near_dark.need` = none, `fasting_cook.need` = none
- {question, whose}: fits as recorded *(degenerate)*
- {question, act}: fits if filled (1 value): `fasting_cook.act` = needed *(degenerate)*
- {question, count}: fits if filled (1 value): `fasting_cook.count` = two *(degenerate)*

Rows: `p_ma_dark` (ein in `bake_near_dark`, per own words, maskana) [where chance is gone]; `p_ma_fast` (ein in `fasting_cook`, per own words, maskana) [where question is permitted, result is lenient]; `p_ma_shabbat` (yesh in `bake_for_shabbat`, per own words, maskana) [where need is pressing].

Sources: Magen Avraham 527:1; Magen Avraham 527:22.

### Meiri (R. Menachem HaMeiri), plain reading

Frame `meiri/plain`. 10 rows count, 21 clashing pairs. Features named in its rows' conditions: `question`, `result`, `act`, `need`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_meiri_animal` (yesh in `endangered_animal`, per own words, maskana) [where need is pressing]; `p_meiri_goat` (yesh in `goat_outside`, per own words, maskana) [where act is none]; `p_meiri_outright` (ein in `bake_outright`, per own words, maskana) [where question is permitted, result is lenient, need is none]; `p_meiri_pesach` (yesh in `pesach_outside`, per own words, maskana) [where act is none]; `p_meiri_plow` (ein in `plow_birds_blood`, per own words, maskana) [plain-text condition, not read: 'since covering the blood is not a need of food, and he may cover it after the festival']; `p_meiri_shabbat` (yesh in `bake_for_shabbat`, per own words, maskana); `p_meiri_troops` (yesh in `troops_flour`, per own words, maskana) [where need is pressing]; `p_meiri_uncirc` (ein in `uncircumcised`, per own words, maskana) [where act is needed]; `p_meiri_uncirc_46` (yesh in `uncircumcised`, per own words, maskana) [where result is strict]; `p_meiri_weekday` (yesh in `bake_for_weekday`, per own words, maskana) [where act is none].

Sources: Meiri on Pesachim 46b:7; Meiri on Yoma 62b:4; Meiri on Yoma 63a:2; Meiri on Pesachim 47a:3; Meiri on Pesachim 46b:4; Meiri on Beitzah 21a:6; Meiri on Pesachim 62a:1; Meiri on Pesachim 46b:8.

### Mishnah Berurah (R. Yisrael Meir Kagan), plain reading

Frame `mishnah_berurah/plain`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `chance`.
Under those features: fits if filled: `endangered_animal.chance` = likely.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {chance}: fits if filled (1 value): `endangered_animal.chance` = likely
- {question}: fits as recorded
- {need}: fits if filled (2 values): `bake_near_dark.need` = none, `challah_impure.need` = pressing

Rows: `p_mb_animal` (yesh in `endangered_animal`, per own words, maskana); `p_mb_ask` (yesh in `challah_impure`, per own words, maskana); `p_mb_dark` (ein in `bake_near_dark`, per own words, maskana) [where chance is gone]; `p_mb_shabbat` (yesh in `bake_for_shabbat`, per own words, maskana).

Sources: Mishnah Berurah 498:34; Mishnah Berurah 457:16; Mishnah Berurah 527:3.

### Rabba, plain reading, taking the alternative `p_rabba_uncirc`

Frame `rabba/plain #p_rabba_uncirc`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `act`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits as recorded
- {question}: fits as recorded *(degenerate)*
- {result}: fits as recorded
- {whose}: fits if filled (1 value): `endangered_animal.whose` = others
- {chance}: fits if filled (2 values): `endangered_animal.chance` = likely, `uncircumcised.chance` = gone
- {need}: fits if filled (2 values): `bake_for_weekday.need` = pressing, `uncircumcised.need` = none

Rows: `p_rabba_animal` (yesh in `endangered_animal`, per own words, maskana); `p_rabba_uncirc` (ein in `uncircumcised`, per the Gemara, maskana) [where act is needed]; `p_rabba_weekday` (yesh in `bake_for_weekday`, per own words, maskana) [where act is none].

Sources: Pesachim 46b:8; Pesachim 62a:5; Pesachim 46b:5; Pesachim 62a:4.

### Rabba, as Ba'al HaMaor (R. Zerachya HaLevi) reads it, taking the alternative `p_rabba_uncirc`

Frame `rabba/baal_hamaor #p_rabba_uncirc`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `question`, `result`, `act`, `need`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits if filled (2 values): `bake_for_weekday.need` = pressing, `uncircumcised.need` = none
- {question, chance}: fits if filled (2 values): `endangered_animal.chance` = gone, `troops_flour.chance` = gone

Rows: `p_rabba_animal` (yesh in `endangered_animal`, per own words, maskana); `p_rabba_outright` (ein in `bake_outright`, per Ba'al HaMaor (R. Zerachya HaLevi), maskana) [where question is permitted, result is lenient, need is none]; `p_rabba_troops_maor` (yesh in `troops_flour`, per Ba'al HaMaor (R. Zerachya HaLevi), maskana) [where need is pressing]; `p_rabba_uncirc` (ein in `uncircumcised`, per the Gemara, maskana) [where act is needed]; `p_rabba_weekday` (yesh in `bake_for_weekday`, per own words, maskana) [where act is none].

Sources: Pesachim 46b:8; HaMaor HaKatan on Pesachim 14b:1; Pesachim 62a:5; Pesachim 46b:5; Pesachim 62a:4.

### Rabba, as Ba'al HaMaor (R. Zerachya HaLevi) reads it, taking the alternative `p_rabba_uncirc_verse`

Frame `rabba/baal_hamaor #p_rabba_uncirc_verse`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `question`, `result`, `act`, `need`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits if filled (1 value): `bake_for_weekday.need` = pressing
- {question, chance}: fits if filled (2 values): `endangered_animal.chance` = gone, `troops_flour.chance` = gone

Rows: `p_rabba_animal` (yesh in `endangered_animal`, per own words, maskana); `p_rabba_outright` (ein in `bake_outright`, per Ba'al HaMaor (R. Zerachya HaLevi), maskana) [where question is permitted, result is lenient, need is none]; `p_rabba_troops_maor` (yesh in `troops_flour`, per Ba'al HaMaor (R. Zerachya HaLevi), maskana) [where need is pressing]; `p_rabba_weekday` (yesh in `bake_for_weekday`, per own words, maskana) [where act is none].

Sources: Pesachim 46b:8; HaMaor HaKatan on Pesachim 14b:1; Pesachim 46b:5; Pesachim 62a:4; Pesachim 62a:5.

### Rabba, as Beit Yosef (R. Yosef Karo) reads it, taking the alternative `p_rabba_uncirc`

Frame `rabba/beit_yosef #p_rabba_uncirc`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `act`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits as recorded
- {question}: fits as recorded *(degenerate)*
- {result}: fits as recorded
- {whose}: fits if filled (1 value): `endangered_animal.whose` = others
- {chance}: fits if filled (2 values): `endangered_animal.chance` = likely, `uncircumcised.chance` = gone
- {need}: fits if filled (2 values): `bake_for_weekday.need` = pressing, `uncircumcised.need` = none

Rows: `p_rabba_animal` (yesh in `endangered_animal`, per own words, maskana); `p_rabba_uncirc` (ein in `uncircumcised`, per the Gemara, maskana) [where act is needed]; `p_rabba_weekday` (yesh in `bake_for_weekday`, per own words, maskana) [where act is none].

Sources: Pesachim 46b:8; Pesachim 62a:5; Pesachim 46b:5; Pesachim 62a:4.

### Rabba, as Rabba bar Shimi reads it, taking the alternative `p_rabba_uncirc`

Frame `rabba/rabba_bar_shimi #p_rabba_uncirc`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `act`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits as recorded
- {whose}: fits if filled (3 values): `endangered_animal.whose` = others, `goat_outside.whose` = others, `pesach_outside.whose` = his
- {chance}: fits if filled (4 values): `endangered_animal.chance` = likely, `goat_outside.chance` = likely, `pesach_outside.chance` = gone, `uncircumcised.chance` = gone
- {need}: fits if filled (4 values): `bake_for_weekday.need` = pressing, `goat_outside.need` = pressing, `pesach_outside.need` = none, `uncircumcised.need` = none

Rows: `p_rabba_animal` (yesh in `endangered_animal`, per own words, maskana); `p_rabba_goat_shimi` (yesh in `goat_outside`, per Rabba bar Shimi, contested) [where act is none]; `p_rabba_pesach_shimi` (ein in `pesach_outside`, per Rabba bar Shimi, contested) [where act is needed]; `p_rabba_uncirc` (ein in `uncircumcised`, per the Gemara, maskana) [where act is needed]; `p_rabba_weekday` (yesh in `bake_for_weekday`, per own words, maskana) [where act is none].

Sources: Pesachim 46b:8; Yoma 63a:6; Yoma 62b:17; Yoma 63a:5; Pesachim 62a:5; Pesachim 46b:5; Pesachim 62a:4.

### Rabba, as Rabba bar Shimi reads it, taking the alternative `p_rabba_uncirc_verse`

Frame `rabba/rabba_bar_shimi #p_rabba_uncirc_verse`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `act`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits as recorded
- {chance}: fits if filled (3 values): `endangered_animal.chance` = likely, `goat_outside.chance` = likely, `pesach_outside.chance` = gone
- {whose}: fits if filled (3 values): `endangered_animal.whose` = others, `goat_outside.whose` = others, `pesach_outside.whose` = his
- {need}: fits if filled (3 values): `bake_for_weekday.need` = pressing, `goat_outside.need` = pressing, `pesach_outside.need` = none

Rows: `p_rabba_animal` (yesh in `endangered_animal`, per own words, maskana); `p_rabba_goat_shimi` (yesh in `goat_outside`, per Rabba bar Shimi, contested) [where act is none]; `p_rabba_pesach_shimi` (ein in `pesach_outside`, per Rabba bar Shimi, contested) [where act is needed]; `p_rabba_weekday` (yesh in `bake_for_weekday`, per own words, maskana) [where act is none].

Sources: Pesachim 46b:8; Yoma 63a:6; Yoma 62b:17; Yoma 63a:5; Pesachim 46b:5; Pesachim 62a:4; Pesachim 62a:5.

### Rabba, as Rashba (R. Shlomo b. Aderet) reads it, taking the alternative `p_rabba_uncirc`

Frame `rabba/rashba #p_rabba_uncirc`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `question`, `result`, `act`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, chance}: fits if filled (1 value): `endangered_animal.chance` = gone
- {question, whose}: fits if filled (1 value): `endangered_animal.whose` = his *(degenerate)*
- {need}: fits if filled (2 values): `bake_for_weekday.need` = pressing, `uncircumcised.need` = none

Rows: `p_rabba_animal` (yesh in `endangered_animal`, per own words, maskana); `p_rabba_outright_rashba` (ein in `bake_outright`, per Rashba (R. Shlomo b. Aderet), maskana) [where question is permitted, result is lenient]; `p_rabba_uncirc` (ein in `uncircumcised`, per the Gemara, maskana) [where act is needed]; `p_rabba_weekday` (yesh in `bake_for_weekday`, per own words, maskana) [where act is none].

Sources: Pesachim 46b:8; Rashba on Beitzah 21a:2; Pesachim 62a:5; Pesachim 46b:5; Pesachim 62a:4.

### Rabba, as Rashba (R. Shlomo b. Aderet) reads it, taking the alternative `p_rabba_uncirc_verse`

Frame `rabba/rashba #p_rabba_uncirc_verse`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `question`, `result`, `act`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits if filled (1 value): `bake_for_weekday.need` = pressing
- {question, chance}: fits if filled (1 value): `endangered_animal.chance` = gone *(degenerate)*
- {question, whose}: fits if filled (1 value): `endangered_animal.whose` = his *(degenerate)*

Rows: `p_rabba_animal` (yesh in `endangered_animal`, per own words, maskana); `p_rabba_outright_rashba` (ein in `bake_outright`, per Rashba (R. Shlomo b. Aderet), maskana) [where question is permitted, result is lenient]; `p_rabba_weekday` (yesh in `bake_for_weekday`, per own words, maskana) [where act is none].

Sources: Pesachim 46b:8; Rashba on Beitzah 21a:2; Pesachim 46b:5; Pesachim 62a:4; Pesachim 62a:5.

### Rabba, as Rashi reads it, taking the alternative `p_rabba_uncirc`

Frame `rabba/rashi #p_rabba_uncirc`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `act`.
Under those features: fits if filled: `two_loaves.act` = needed.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits if filled (1 value): `two_loaves.act` = needed
- {whose}: fits if filled (2 values): `endangered_animal.whose` = others, `two_loaves.whose` = his
- {chance}: fits if filled (3 values): `endangered_animal.chance` = likely, `two_loaves.chance` = gone, `uncircumcised.chance` = gone
- {need}: fits if filled (3 values): `bake_for_weekday.need` = pressing, `two_loaves.need` = none, `uncircumcised.need` = none

Rows: `p_rabba_animal` (yesh in `endangered_animal`, per own words, maskana); `p_rabba_loaves` (ein in `two_loaves`, per Rashi, maskana) [plain-text condition, not read: 'for what is not fit at the time of baking, until lambs are offered over it']; `p_rabba_shabbat` (yesh in `bake_for_shabbat`, per Rashi, maskana); `p_rabba_uncirc` (ein in `uncircumcised`, per the Gemara, maskana) [where act is needed]; `p_rabba_weekday` (yesh in `bake_for_weekday`, per own words, maskana) [where act is none].

Sources: Pesachim 46b:8; Rashi on Pesachim 47a:5:3; Rashi on Pesachim 46b:6:1; Pesachim 46b:6; Pesachim 62a:5; Pesachim 46b:5; Pesachim 62a:4.

### Rabba, as Rashi reads it, taking the alternative `p_rabba_uncirc_verse`

Frame `rabba/rashi #p_rabba_uncirc_verse`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `act`.
Under those features: fits if filled: `two_loaves.act` = needed.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits if filled (1 value): `two_loaves.act` = needed
- {chance}: fits if filled (2 values): `endangered_animal.chance` = likely, `two_loaves.chance` = gone
- {whose}: fits if filled (2 values): `endangered_animal.whose` = others, `two_loaves.whose` = his
- {need}: fits if filled (2 values): `bake_for_weekday.need` = pressing, `two_loaves.need` = none

Rows: `p_rabba_animal` (yesh in `endangered_animal`, per own words, maskana); `p_rabba_loaves` (ein in `two_loaves`, per Rashi, maskana) [plain-text condition, not read: 'for what is not fit at the time of baking, until lambs are offered over it']; `p_rabba_shabbat` (yesh in `bake_for_shabbat`, per Rashi, maskana); `p_rabba_weekday` (yesh in `bake_for_weekday`, per own words, maskana) [where act is none].

Sources: Pesachim 46b:8; Rashi on Pesachim 47a:5:3; Rashi on Pesachim 46b:6:1; Pesachim 46b:6; Pesachim 46b:5; Pesachim 62a:4; Pesachim 62a:5.

### Rabba, as Riva (R. Yitzchak b. Asher) reads it, taking the alternative `p_rabba_uncirc`

Frame `rabba/riva #p_rabba_uncirc`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: `act`.
Under those features: fits if filled: `plow_birds_blood.act` = none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits if filled (1 value): `plow_birds_blood.act` = none
- {question}: fits as recorded
- {result}: fits as recorded
- {chance}: fits if filled (4 values): `endangered_animal.chance` = likely, `nerve_fire.chance` = likely, `plow_birds_blood.chance` = likely, `uncircumcised.chance` = gone
- {need}: fits if filled (4 values): `bake_for_weekday.need` = pressing, `nerve_fire.need` = pressing, `plow_birds_blood.need` = pressing, `uncircumcised.need` = none

Rows: `p_rabba_animal` (yesh in `endangered_animal`, per own words, maskana); `p_rabba_crush` (yesh in `plow_birds_blood`, per Riva (R. Yitzchak b. Asher), maskana) [plain-text condition, not read: 'even where a small act is lacking, such as crushing the stones, if it is one he may do on the festival']; `p_rabba_nerve` (yesh in `nerve_fire`, per Riva (R. Yitzchak b. Asher), maskana); `p_rabba_uncirc` (ein in `uncircumcised`, per the Gemara, maskana) [where act is needed]; `p_rabba_weekday` (yesh in `bake_for_weekday`, per own words, maskana) [where act is none].

Sources: Pesachim 46b:8; Tosafot on Pesachim 62a:5:1; Pesachim 47b:3; Tosafot on Pesachim 47b:6:2; Tosafot on Pesachim 47b:6:1; Pesachim 62a:5; Pesachim 46b:5; Pesachim 62a:4.

### Rambam (Mishneh Torah), as Lechem Mishneh (R. Avraham di Boton) reads it

Frame `rambam/lechem_mishneh`. 9 rows count, 8 clashing pairs. Features named in its rows' conditions: `question`, `result`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, chance}: fits if filled (3 values): `adar_30.chance` = gone, `dogs_dough.chance` = gone, `troops_flour.chance` = gone
- {need}: fits if filled (7 values): `adar_30.need` = pressing, `asham_outside.need` = pressing, `bake_for_weekday.need` = pressing, `demai.need` = pressing, `dogs_dough.need` = pressing, `konam.need` = pressing, `tenant_hold.need` = pressing

Rows: `p_rambam_adar` (yesh in `adar_30`, per own words, maskana); `p_rambam_asham` (yesh in `asham_outside`, per own words, maskana) [plain-text condition, not read: 'where he slaughtered it as another offering']; `p_rambam_demai` (yesh in `demai`, per own words, maskana); `p_rambam_dogs_lm` (yesh in `dogs_dough`, per Lechem Mishneh (R. Avraham di Boton), maskana) [where question is permitted]; `p_rambam_hold` (yesh in `tenant_hold`, per own words, maskana); `p_rambam_konam` (yesh in `konam`, per own words, maskana); `p_rambam_outright` (ein in `bake_outright`, per Lechem Mishneh (R. Avraham di Boton), maskana) [where question is permitted, result is lenient]; `p_rambam_troops` (yesh in `troops_flour`, per own words, maskana) [plain-text condition, not read: 'if the troops do not mind']; `p_rambam_weekday` (yesh in `bake_for_weekday`, per own words, maskana).

Sources: Mishneh Torah, Sanctification of the New Month 4:14; Mishneh Torah, Sacrificial Procedure 18:10; Mishneh Torah, Shofar, Sukkah and Lulav 8:2; Lechem Mishneh on Mishneh Torah, Rest on a Holiday 1:14:2; Mishneh Torah, Eruvin 4:14; Mishneh Torah, Vows 5:12; Mishneh Torah, Rest on a Holiday 1:9; Mishneh Torah, Rest on a Holiday 1:14; Mishneh Torah, Rest on a Holiday 1:15.

### Ramban (R. Moshe b. Nachman), plain reading

Frame `ramban/plain`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `question`, `result`, `act`, `chance`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits as recorded
- {chance}: fits as recorded
- {whose}: fits if filled (1 value): `challah_named.whose` = his
- {count}: fits if filled (1 value): `challah_named.count` = two
- {need}: fits if filled (2 values): `bake_for_weekday.need` = pressing, `challah_named.need` = none

Rows: `p_ramban_immerse` (ein in `challah_named`, per own words, maskana) [where act is needed]; `p_ramban_named` (ein in `challah_named`, per own words, maskana) [where question is permitted, result is lenient, chance is unlikely]; `p_ramban_shabbat` (yesh in `bake_for_shabbat`, per own words, maskana); `p_ramban_weekday` (yesh in `bake_for_weekday`, per own words, maskana).

Sources: Milchemet Hashem on Pesachim 14b:1.

### Ran (R. Nissim of Gerona), plain reading

Frame `ran/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `question`, `result`, `act`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {need}: fits if filled (2 values): `bake_for_weekday.need` = pressing, `challah_named.need` = none

Rows: `p_ran_named` (ein in `challah_named`, per own words, maskana) [where act is needed]; `p_ran_outright` (ein in `bake_outright`, per own words, maskana) [where question is permitted, result is lenient]; `p_ran_weekday` (yesh in `bake_for_weekday`, per own words, maskana).

Sources: Ran on Pesachim 14b:1; Ran on Pesachim 14b:2; Ran on Beitzah 10b:1; Ran on Beitzah 10b:8.

### Ran (R. Nissim of Gerona), as Magen Avraham (R. Avraham Gombiner) reads it

Frame `ran/magen_avraham`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `question`, `result`, `act`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits if filled (2 values): `bake_for_weekday.need` = pressing, `challah_named.need` = none

Rows: `p_ran_named` (ein in `challah_named`, per own words, maskana) [where act is needed]; `p_ran_outright` (ein in `bake_outright`, per own words, maskana) [where question is permitted, result is lenient]; `p_ran_shabbat` (yesh in `bake_for_shabbat`, per Magen Avraham (R. Avraham Gombiner), maskana) [plain-text condition, not read: 'with an eruv tavshilin']; `p_ran_weekday` (yesh in `bake_for_weekday`, per own words, maskana).

Sources: Ran on Pesachim 14b:1; Ran on Pesachim 14b:2; Ran on Beitzah 10b:1; Ran on Beitzah 10b:8; Magen Avraham 527:1.

### Ran (R. Nissim of Gerona), as Taz (Turei Zahav, R. David HaLevi Segal) reads it

Frame `ran/turei_zahav`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `question`, `result`, `act`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, chance}: fits if filled (2 values): `challah_named.chance` = likely, `dogs_dough.chance` = gone
- {question, whose}: fits if filled (2 values): `challah_named.whose` = others, `dogs_dough.whose` = his
- {question, act, count}: fits if filled (2 values): `challah_named.count` = two, `dogs_dough.act` = needed *(degenerate)*
- {need}: fits if filled (3 values): `bake_for_weekday.need` = pressing, `challah_named.need` = none, `dogs_dough.need` = pressing

Rows: `p_ran_dogs_taz` (yesh in `dogs_dough`, per Taz (Turei Zahav, R. David HaLevi Segal), contested); `p_ran_named` (ein in `challah_named`, per own words, maskana) [where act is needed]; `p_ran_outright` (ein in `bake_outright`, per own words, maskana) [where question is permitted, result is lenient]; `p_ran_weekday` (yesh in `bake_for_weekday`, per own words, maskana).

Sources: Turei Zahav on Shulchan Arukh, Orach Chayim 512:9; Ran on Pesachim 14b:1; Ran on Pesachim 14b:2; Ran on Beitzah 10b:1; Ran on Beitzah 10b:8.

### Rav Chilkiya of the school of Rav Tovi, plain reading

Frame `rav_chilkiya/plain`. 1 row counts, 1 clashing pair. Features named in its rows' conditions: `act`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits as recorded

Rows: `p_chilkiya_asham` (split in `asham_outside`, per own words, maskana) [yesh where act is none; ein where act is needed].

Sources: Zevachim 114b:11; Zevachim 114b:12.

### Rav Chisda, plain reading

Frame `rav_chisda/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `result`, `act`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {result, act}: fits as recorded *(degenerate)*
- {chance}: fits if filled (2 values): `goat_outside.chance` = gone, `pesach_outside.chance` = likely
- {whose}: fits if filled (2 values): `goat_outside.whose` = his, `pesach_outside.whose` = others
- {need}: fits if filled (3 values): `bake_for_weekday.need` = none, `goat_outside.need` = pressing, `pesach_outside.need` = none

Rows: `p_chisda_goat` (yesh in `goat_outside`, per own words, maskana) [where act is none]; `p_chisda_pesach` (ein in `pesach_outside`, per the Gemara, maskana) [where act is needed]; `p_chisda_weekday` (ein in `bake_for_weekday`, per own words, maskana) [where result is lenient].

Sources: Yoma 62b:17; Yoma 62b:18; Yoma 63a:5; Pesachim 46b:5; Pesachim 62a:5.

### Rav Chisda, as Ba'al HaMaor (R. Zerachya HaLevi) reads it

Frame `rav_chisda/baal_hamaor`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `result`, `act`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, result, act}: fits as recorded *(degenerate)*
- {whose}: fits if filled (2 values): `goat_outside.whose` = his, `pesach_outside.whose` = others
- {chance}: fits if filled (3 values): `goat_outside.chance` = gone, `pesach_outside.chance` = likely, `uncircumcised.chance` = gone
- {need}: fits if filled (4 values): `bake_for_weekday.need` = pressing, `goat_outside.need` = none, `pesach_outside.need` = pressing, `uncircumcised.need` = none

Rows: `p_chisda_goat` (yesh in `goat_outside`, per own words, maskana) [where act is none]; `p_chisda_pesach` (ein in `pesach_outside`, per the Gemara, maskana) [where act is needed]; `p_chisda_uncirc_maor` (yesh in `uncircumcised`, per Ba'al HaMaor (R. Zerachya HaLevi), contested) [where result is strict]; `p_chisda_weekday` (ein in `bake_for_weekday`, per own words, maskana) [where result is lenient].

Sources: Yoma 62b:17; Yoma 62b:18; Yoma 63a:5; HaMaor HaKatan on Pesachim 14b:1; Pesachim 46b:5; Pesachim 62a:5.

### Rav Chisda, as R. Elchanan (in the Tosafot Yeshanim) reads it

Frame `rav_chisda/r_elchanan`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `result`, `act`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, result, act}: fits as recorded *(degenerate)*
- {whose}: fits if filled (2 values): `goat_outside.whose` = his, `pesach_outside.whose` = others
- {chance}: fits if filled (3 values): `goat_outside.chance` = gone, `pesach_outside.chance` = likely, `uncircumcised.chance` = gone
- {need}: fits if filled (4 values): `bake_for_weekday.need` = pressing, `goat_outside.need` = none, `pesach_outside.need` = pressing, `uncircumcised.need` = none

Rows: `p_chisda_goat` (yesh in `goat_outside`, per own words, maskana) [where act is none]; `p_chisda_pesach` (ein in `pesach_outside`, per the Gemara, maskana) [where act is needed]; `p_chisda_uncirc_elchanan` (yesh in `uncircumcised`, per R. Elchanan (in the Tosafot Yeshanim), contested) [where result is strict]; `p_chisda_weekday` (ein in `bake_for_weekday`, per own words, maskana) [where result is lenient].

Sources: Yoma 62b:17; Yoma 62b:18; Yoma 63a:5; Tosafot Yeshanim on Yoma 63a:1; Pesachim 46b:5; Pesachim 62a:5.

### Rav Chisda, as Rav Ashi reads it

Frame `rav_chisda/rav_ashi`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `result`, `act`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, result, act}: fits as recorded *(degenerate)*
- {whose}: fits if filled (2 values): `goat_outside.whose` = his, `pesach_outside.whose` = others
- {chance}: fits if filled (3 values): `goat_outside.chance` = gone, `pesach_outside.chance` = likely, `uncircumcised.chance` = gone
- {need}: fits if filled (4 values): `bake_for_weekday.need` = pressing, `goat_outside.need` = none, `pesach_outside.need` = pressing, `uncircumcised.need` = none

Rows: `p_chisda_goat` (yesh in `goat_outside`, per own words, maskana) [where act is none]; `p_chisda_pesach` (ein in `pesach_outside`, per the Gemara, maskana) [where act is needed]; `p_chisda_uncirc` (yesh in `uncircumcised`, per Rav Ashi, contested) [where result is strict]; `p_chisda_weekday` (ein in `bake_for_weekday`, per own words, maskana) [where result is lenient].

Sources: Yoma 62b:17; Yoma 62b:18; Yoma 63a:5; Pesachim 62a:2; Pesachim 62a:5; Pesachim 46b:5.

### Rav Chisda, as Tosafot reads it

Frame `rav_chisda/tosafot`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `result`, `act`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, result, act}: fits as recorded *(degenerate)*
- {whose}: fits if filled (2 values): `goat_outside.whose` = his, `pesach_outside.whose` = others
- {chance}: fits if filled (3 values): `goat_outside.chance` = gone, `pesach_outside.chance` = likely, `uncircumcised.chance` = gone
- {need}: fits if filled (4 values): `bake_for_weekday.need` = pressing, `goat_outside.need` = none, `pesach_outside.need` = pressing, `uncircumcised.need` = none

Rows: `p_chisda_goat` (yesh in `goat_outside`, per own words, maskana) [where act is none]; `p_chisda_pesach` (ein in `pesach_outside`, per the Gemara, maskana) [where act is needed]; `p_chisda_uncirc_tos` (yesh in `uncircumcised`, per Tosafot, contested) [where result is strict]; `p_chisda_weekday` (ein in `bake_for_weekday`, per own words, maskana) [where result is lenient].

Sources: Yoma 62b:17; Yoma 62b:18; Yoma 63a:5; Tosafot on Pesachim 62a:5:2; Pesachim 46b:5; Pesachim 62a:5.

### Reish Lakish, plain reading, taking the alternative `p_lakish_challah_sure`

Frame `reish_lakish/plain #p_lakish_challah_sure`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `count`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {count}: fits as recorded
- {act}: fits if filled (2 values): `matzah_bought.act` = none, `matzah_challah.act` = needed
- {chance}: fits if filled (2 values): `matzah_bought.chance` = likely, `matzah_challah.chance` = gone
- {need}: fits if filled (2 values): `matzah_bought.need` = pressing, `matzah_challah.need` = none

Rows: `p_lakish_bought` (safek in `matzah_bought`, per own words, maskana) [where count is two]; `p_lakish_challah_sure` (yesh in `matzah_challah`, per own words, contested).

Sources: Pesachim 38a:15; Pesachim 38a:11.

### Sumchus, plain reading

Frame `sumchus/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `act`.
Under those features: fits if filled: `eruv_nazir.act` = none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits if filled (1 value): `eruv_nazir.act` = none
- {count}: fits if filled (1 value): `eruv_teruma.count` = two
- {chance}: fits if filled (2 values): `eruv_nazir.chance` = gone, `eruv_teruma.chance` = likely
- {need}: fits if filled (2 values): `eruv_nazir.need` = none, `eruv_teruma.need` = pressing

Rows: `p_sumchus_nazir` (yesh in `eruv_nazir`, per the Gemara, maskana); `p_sumchus_teruma` (ein in `eruv_teruma`, per the Gemara, maskana) [where act is needed].

Sources: Eruvin 30b:7; Eruvin 30b:11.

### Tosafot, plain reading

Frame `tosafot/plain`. 7 rows count, 10 clashing pairs. Features named in its rows' conditions: `result`, `chance`.
Under those features: fits if filled: `matzah_challah.chance` = likely.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {chance}: fits if filled (1 value): `matzah_challah.chance` = likely
- {question, whose, count}: fits if filled (3 values): `challah_named.whose` = his, `eruv_tower.count` = two, `showbread.whose` = his
- {question, act}: fits if filled (4 values): `challah_named.act` = needed, `eruv_tower.act` = none, `matzah_challah.act` = needed, `showbread.act` = needed
- {need}: fits if filled (6 values): `bake_near_dark.need` = none, `challah_named.need` = none, `eruv_tower.need` = none, `matzah_challah.need` = pressing, `shabbat_sick.need` = none, `showbread.need` = none

Rows: `p_tosafot_dark` (ein in `bake_near_dark`, per own words, maskana) [where chance is gone]; `p_tosafot_first_fruits` (yesh in `matzah_challah`, per own words, maskana) [plain-text condition, not read: 'where the name itself may be eaten anywhere; not for first fruits']; `p_tosafot_named` (ein in `challah_named`, per own words, maskana) [where chance is unlikely, result is lenient]; `p_tosafot_rope` (ein in `eruv_tower`, per own words, maskana) [plain-text condition, not read: 'for a rope that one would first have to have with him']; `p_tosafot_shabbat` (yesh in `bake_for_shabbat`, per own words, maskana); `p_tosafot_showbread` (ein in `showbread`, per own words, maskana) [where chance is unlikely, result is lenient]; `p_tosafot_sick` (ein in `shabbat_sick`, per own words, maskana) [where chance is unlikely].

Sources: Tosafot on Pesachim 46b:4:1; Tosafot on Beitzah 21a:9:1; Tosafot on Shabbat 95a:2:2; Tosafot on Pesachim 38a:10:1; Tosafot on Pesachim 46b:3:1; Tosafot on Eruvin 34a:6:1; Tosafot on Eruvin 38a:13:2; Tosafot on Beitzah 2b:10:1.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `bake_for_weekday.need` | pressing | 4 | `rabba/baal_hamaor #p_rabba_uncirc`, `rabba/baal_hamaor #p_rabba_uncirc_verse`, `rabba/rashba #p_rabba_uncirc_verse`, `ran/magen_avraham` |
| `dogs_dough.chance` | gone | 2 | `rambam/lechem_mishneh`, `ran/turei_zahav` |
| `eruv_nazir.act` | none | 2 | `sumchus/plain`, `l_teruma_nazir` |
| `two_loaves.act` | needed | 2 | `rabba/rashi #p_rabba_uncirc`, `rabba/rashi #p_rabba_uncirc_verse` |
| `adar_30.chance` | gone | 1 | `rambam/lechem_mishneh` |
| `challah_named.chance` | likely | 1 | `ran/turei_zahav` |
| `challah_named.need` | none | 1 | `ran/magen_avraham` |
| `dogs_dough.act` | needed | 1 | `l_dogs_outright` |
| `endangered_animal.chance` | gone | 1 | `rabba/rashba #p_rabba_uncirc` |
| `endangered_animal.chance` | likely | 1 | `mishnah_berurah/plain` |
| `fasting_cook.chance` | gone | 1 | `magen_avraham/plain` |
| `matzah_challah.chance` | likely | 1 | `tosafot/plain` |
| `plow_birds_blood.act` | none | 1 | `rabba/riva #p_rabba_uncirc` |
| `troops_flour.chance` | gone | 1 | `rambam/lechem_mishneh` |
| `uncircumcised.need` | none | 1 | `rabba/baal_hamaor #p_rabba_uncirc` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_asham_mishna` (ein in `asham_outside`, per the Gemara, deflected) in `mishna_zevachim_112b/plain` (the reading names no feature, so tested on the whole schema: `question`, `result`, `act`, `chance`, `whose`, `count`, `need`): fits with the other rows of that reading. Sources: Yoma 63a:15; Yoma 63a:13.
- `p_bava_calf_no` (ein in `troops_calf`, per the Gemara, deflected) in `r_yehuda_b_bava/plain` (the reading names no feature, so tested on the whole schema: `question`, `result`, `act`, `chance`, `whose`, `count`, `need`): fits with the other rows of that reading. Sources: Beitzah 21a:13.
- `p_bring_no` (ein in `eruv_bring`, per the Gemara, deflected) in `mishna_eruvin_38a/plain` (the reading names no feature, so tested on the whole schema: `question`, `result`, `act`, `chance`, `whose`, `count`, `need`): fits with the other rows of that reading. Sources: Eruvin 34a:1.
- `p_chizkiyahu_adar` (ein in `adar_30`, per the Gemara, rejected) in `chizkiyahu_king/plain` (the reading names no feature, so tested on the whole schema: `question`, `result`, `act`, `chance`, `whose`, `count`, `need`): fits with the other rows of that reading. Sources: Sanhedrin 12b:9; Berakhot 10b:10.
- `p_dogs_since` (yesh in `dogs_dough`, per the Gemara, deflected) in `mishna_challah_1_8/plain` (the reading names no feature, so tested on the whole schema: `question`, `result`, `act`, `chance`, `whose`, `count`, `need`): fits with the other rows of that reading. Sources: Beitzah 21a:7.
- `p_eliezer_year_no` (ein in `pesach_past_year`, per Rav Huna b. R. Yehoshua, deflected) in `r_eliezer/rav_huna_b_r_yehoshua` (the reading names no feature, so tested on the whole schema: `question`, `result`, `act`, `chance`, `whose`, `count`, `need`): conflicts with that reading unless unknown values are filled: `pesach_past_year.chance` = gone. Sources: Pesachim 62b:5.
- `p_mishna_plow_no` (ein in `plow_birds_blood`, per Rav Chisda, deflected) in `mishna_makkot_21b/rav_chisda` (the reading names no feature, so tested on the whole schema: `question`, `result`, `act`, `chance`, `whose`, `count`, `need`): fits with the other rows of that reading. Sources: Pesachim 47b:1.
- `p_nerve_no` (ein in `nerve_fire`, per Abaye, deflected) in `baraita_nerve_milk/abaye` (the reading names no feature, so tested on the whole schema: `question`, `result`, `act`, `chance`, `whose`, `count`, `need`): fits with the other rows of that reading. Sources: Pesachim 47b:6.
- `p_sumchus_teruma_first` (ein in `eruv_teruma`, per the Gemara, deflected) [plain-text condition, not read: 'since even after he asked it would be untithed'] in `sumchus/plain` (tested on the features that reading names: `act`): conflicts with that reading unless unknown values are filled: `eruv_nazir.act` = none. Sources: Eruvin 30b:8.
- `p_teruma_priest` (ein in `teruma_mixed`, per the Gemara, deflected) [where chance is gone] in `mishna_terumot_5_1/plain` (tested on the features that reading names: `chance`): fits with the other rows of that reading. Sources: Nedarim 59a:4.
- `p_tower_no` (ein in `eruv_tower`, per the Gemara, deflected) in `baraita_eruv_tower/plain` (the reading names no feature, so tested on the whole schema: `question`, `result`, `act`, `chance`, `whose`, `count`, `need`): fits with the other rows of that reading. Sources: Eruvin 34a:4.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'even for a man who has no child': `p_ramban_troops`.
- 'even where a small act is lacking, such as crushing the stones, if it is one he may do on the festival': `p_rabba_crush`.
- 'even where he needs others and it is not common, for leniency and for stringency alike': `p_eliezer_ask_ramban`.
- 'for a rope that one would first have to have with him': `p_tosafot_rope`.
- 'for a thing that is not his now, that he could bring back into his possession': `p_rashi_ask`, `p_rashi_hekdesh`.
- 'for vows, since it is a mitzvah to have them released': `p_abba_konam`.
- 'for what he does not have in mind': `p_eliezer_weekday_ramban`.
- 'for what is not fit at the time of baking, until lambs are offered over it': `p_rabba_loaves`.
- 'he has not asked yet, and who says that he will?': `p_yehoshua_ask_chananel`.
- 'if the troops do not mind': `p_huna_troops`, `p_rambam_troops`, `p_sa_troops`.
- 'once it has reached the treasurer, and no one says it of redeeming at all': `p_ri_treasurer`.
- 'since covering the blood is not a need of food, and he may cover it after the festival': `p_meiri_plow`.
- 'since even after he asked it would be untithed': `p_sumchus_teruma_first`.
- 'since in the end he will take one of them as challah': `p_yehoshua_bake_rashi`.
- 'since its name must be uprooted, and uprooting it outside is no uprooting': `p_yochanan_pesach_difti`.
- 'since one loaf is fit neither for him nor for guests': `p_yehoshua_bake_shisha`.
- 'since there is no mitzvah to have it released': `p_teruma_no_mitzvah`.
- 'since uprooting its name outside is no uprooting': `p_yochanan_pesach_dimi`.
- 'where he can manage without it': `p_ri_named`.
- 'where he slaughtered it as another offering': `p_rambam_asham`.
- 'where the Torah itself calls it God's': `p_ri_written`.
- 'where the child could have had no loaf unless all of it is baked': `p_rambam_troops_ran`.
- 'where the name itself may be eaten anywhere; not for first fruits': `p_tosafot_first_fruits`.
- 'where without it he could not even cook for himself': `p_mahariv_fast`.
- 'with an eruv tavshilin': `p_ran_shabbat`.
