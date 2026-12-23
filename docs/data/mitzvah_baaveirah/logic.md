# Logic check for מצוה הבאה בעבירה (`mitzvah_baaveirah`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `question`, what the ruling answers (fulfil: has he fulfilled the commandment?; offering: is the offering accepted?; blessing: does the sin taint the blessing?), `level`, level of the commandment (torah: Torah law (דאורייתא); rabbinic: rabbinic (דרבנן)), `sin`, the transgression (theft: theft or robbery (גזל); forbidden_food: food he may not eat (מאכלות אסורות); idolatry: idolatry (עבודה זרה); other: another transgression), `where`, where the transgression lies (body: in the thing he uses (גופה עבירה); sound: in a thing of which only the sound is used (בקולו הוא יוצא); act: only in what the man did (הוא עבר עבירה)), `acquired`, when a stolen thing becomes his (never: it cannot become his (לא קני לה כלל); not_yet: it is not his yet (לא קניא עדיין); by_commandment: the commandment completes it (המצוה מסייעתו בקנין); before: before the commandment (קנאו קודם המצוה)), `robber`, who robbed it (himself: the one who does the commandment (לגזלן עצמו); another: someone else (לאחרים)).
Rows the text only raises (certainty: possible), left out of every reading: `p_ma_blessing_changed`, `p_sa_another`, `p_gra_another`, `p_rambam_ashera_maggid`, `p_reby_challah_rava`, `p_meiri_challah_blessing`, `p_yehuda_peace_ritva`, `p_yehuda_peace_ritva2`, `p_ila_matza`, `p_rambam_matza_rosh`, `p_tosafot_tevel_matza`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

None.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_ashera_mishna_tosafot`** (Anonymous Mishna, Sukkah 29b; raised by Tosafot; outcome answered): `p_mishna_ashera` (not_this_principle in `ashera_lulav`, per the Gemara, maskana) vs `p_mishna_days_yochanan` (yesh in `lulav_other_days`, per R. Yochanan, contested). One end rests on something other than this principle, so there is no stance there to compare. Recorded answer: The rule holds only where the sin is what brings the commandment about. Sources: Tosafot on Sukkah 30a:1:1; Sukkah 31b:12; Sukkah 30a:1; Sukkah 29b:7.
- **`l_ashera_rambam_days`** (Rambam (Mishneh Torah); raised by Kesef Mishneh (R. Yosef Karo); outcome answered): `p_rambam_ashera_maggid` (yesh in `ashera_lulav`, per Maggid Mishneh (R. Vidal of Tolosa), contested) *(possible)* vs `p_rambam_days_kesef` (ein in `lulav_other_days`, per Kesef Mishneh (R. Yosef Karo), contested). A reader's own row replaces one end (`p_rambam_ashera_kesef`). Features: recorded case values part the two ends on `sin`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_rambam_ashera_maggid`, {sin} fits as recorded. In the whole reading of `p_rambam_days_kesef`, {sin} fits if unknown values are filled. Recorded answer: He drops the Maggid Mishneh's reading and explains the ashera by its being repulsive. This result rests on a row the text only raises (possible). Sources: Kessef Mishneh on Mishneh Torah, Shofar, Sukkah and Lulav 8:1:2; Maggid Mishneh on Mishneh Torah, Shofar, Sukkah and Lulav 8:1:1; Mishneh Torah, Shofar, Sukkah and Lulav 8:1; Kessef Mishneh on Mishneh Torah, Shofar, Sukkah and Lulav 8:1:1; Mishneh Torah, Shofar, Sukkah and Lulav 8:9.
- **`l_sa_649`** (Shulchan Arukh (R. Yosef Karo); raised by Magen Avraham (R. Avraham Gombiner); outcome open): `p_sa_days_ma` (ein in `lulav_other_days`, per Magen Avraham (R. Avraham Gombiner), contested) [where level is rabbinic] vs `p_sa_days_mb` (yesh in `lulav_other_days`, per Mishnah Berurah (R. Yisrael Meir Kagan), contested) [where acquired is not_yet/by_commandment, robber is himself]. The map records it as left standing (teyuvta, open or teiku). Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: He offers only a perhaps: that 649:1 keeps the robber himself from it at the outset. He also cites the Kol Bo that the two views disagree with one another. Sources: Magen Avraham 649:15; Shulchan Arukh, Orach Chayim 649:5; Mishnah Berurah 649:7; Shulchan Arukh, Orach Chayim 649:1.

## 3. Readings with clashing rows

20 readings with rows whose stances clash; 67 hold one stance throughout (or have one row).

### Halakhot Gedolot, as Ramban (R. Moshe b. Nachman) reads it

Frame `bahag/ramban`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `acquired`.
Under those features: fits if filled: `lulav_after_despair.acquired` = by_commandment.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {acquired}: fits if filled (1 value): `lulav_after_despair.acquired` = by_commandment
- {robber}: fits as recorded
- {level}: fits if filled (1 value): `lulav_bought.level` = rabbinic

Rows: `p_bahag_bought` (ein in `lulav_bought`, per Ramban (R. Moshe b. Nachman), maskana) [where acquired is before]; `p_bahag_despair` (yesh in `lulav_after_despair`, per Ramban (R. Moshe b. Nachman), maskana) [plain-text condition, not read: 'after despair, and not if another acquired it from him first'].

Sources: Milchemet Hashem on Sukkah 14b:1.

### Magen Avraham (R. Avraham Gombiner), plain reading

Frame `magen_avraham/plain`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `acquired`.
Under those features: fits if filled: `stolen_shofar_blessing.acquired` = by_commandment.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {acquired}: fits if filled (1 value): `stolen_shofar_blessing.acquired` = by_commandment *(degenerate)*
- {robber}: fits if filled (1 value): `stolen_shofar_blessing.robber` = another
- {level}: fits if filled (2 values): `stolen_bread_grace.level` = torah, `stolen_shofar_blessing.level` = rabbinic

Rows: `p_ma_another` (yesh in `lulav_by_another`, per own words, maskana) [where acquired is not_yet]; `p_ma_bread` (ein in `stolen_bread_grace`, per own words, maskana) [plain-text condition, not read: 'grace after a meal, which is Torah law; the blessing before it is not included']; `p_ma_land` (ein in `sukkah_land`, per own words, maskana) [where acquired is never]; `p_ma_shofar_blessing` (yesh in `stolen_shofar_blessing`, per own words, maskana) *(model-inferred)*.

Sources: Magen Avraham 649:3; Magen Avraham 196:1; Magen Avraham 637:3; Magen Avraham 586:4.

### Meiri (R. Menachem HaMeiri), plain reading

Frame `meiri/plain`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `where`, `acquired`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {acquired}: fits if filled (1 value): `stolen_shofar.acquired` = before

Rows: `p_meiri_bought` (ein in `lulav_bought`, per own words, maskana) [where acquired is before]; `p_meiri_bread` (ein in `stolen_bread_grace`, per own words, maskana) [where acquired is before]; `p_meiri_days` (yesh in `lulav_other_days`, per own words, maskana) [where acquired is not_yet/by_commandment]; `p_meiri_despair` (yesh in `lulav_after_despair`, per own words, maskana) [where acquired is not_yet/by_commandment]; `p_meiri_shofar` (ein in `stolen_shofar`, per own words, maskana) [where where is sound]; `p_meiri_wood` (ein in `sukkah_wood`, per own words, maskana) [plain-text condition, not read: 'once it is his; a sukkah is not used in its own body'].

Sources: Meiri on Sukkah 29b:4; Meiri on Bava Kamma 94a:1; Meiri on Sukkah 29b:5.

### Raavad (R. Avraham b. David), plain reading

Frame `raavad/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {sin}: fits as recorded
- {level}: fits if filled (1 value): `forbidden_food_blessing.level` = torah
- {acquired}: fits if filled (2 values): `forbidden_food_blessing.acquired` = by_commandment, `lulav_other_days.acquired` = before
- {robber}: fits if filled (2 values): `forbidden_food_blessing.robber` = himself, `lulav_other_days.robber` = another

Rows: `p_raavad_days` (yesh in `lulav_other_days`, per own words, maskana); `p_raavad_food` (ein in `forbidden_food_blessing`, per own words, contested).

Sources: Hasagot HaRaavad on Mishneh Torah, Shofar, Sukkah and Lulav 8:9:1; Hasagot HaRaavad on Mishneh Torah, Blessings 1:19:1.

### Raavad (R. Avraham b. David), as Ritva (R. Yom Tov b. Avraham) reads it

Frame `raavad/ritva`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {sin}: fits as recorded
- {level}: fits if filled (1 value): `forbidden_food_blessing.level` = torah
- {acquired}: fits if filled (2 values): `forbidden_food_blessing.acquired` = by_commandment, `lulav_other_days.acquired` = before
- {robber}: fits if filled (2 values): `forbidden_food_blessing.robber` = himself, `lulav_other_days.robber` = another

Rows: `p_raavad_days` (yesh in `lulav_other_days`, per own words, maskana); `p_raavad_food` (ein in `forbidden_food_blessing`, per own words, contested).

Sources: Hasagot HaRaavad on Mishneh Torah, Shofar, Sukkah and Lulav 8:9:1; Hasagot HaRaavad on Mishneh Torah, Blessings 1:19:1.

### Rambam (Mishneh Torah), as Kesef Mishneh (R. Yosef Karo) reads it

Frame `rambam/kesef_mishneh`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {sin}: fits if filled (1 value): `general_rule.sin` = forbidden_food
- {level}: fits if filled (3 values): `forbidden_food_blessing.level` = torah, `general_rule.level` = torah, `tevel_offering.level` = torah
- {acquired}: fits if filled (5 values): `forbidden_food_blessing.acquired` = by_commandment, `general_rule.acquired` = by_commandment, `lulav_other_days.acquired` = before, `tevel_matza.acquired` = by_commandment, `tevel_offering.acquired` = by_commandment
- {robber}: fits if filled (5 values): `forbidden_food_blessing.robber` = himself, `general_rule.robber` = himself, `lulav_other_days.robber` = another, `tevel_matza.robber` = himself, `tevel_offering.robber` = himself

Rows: `p_rambam_days_kesef` (ein in `lulav_other_days`, per Kesef Mishneh (R. Yosef Karo), contested); `p_rambam_food` (yesh in `forbidden_food_blessing`, per own words, contested) *(model-inferred)*; `p_rambam_general` (yesh in `general_rule`, per own words, contested); `p_rambam_tevel_matza` (yesh in `tevel_matza`, per own words, maskana) *(model-inferred)*; `p_rambam_tevel_offering` (yesh in `tevel_offering`, per own words, maskana).

Sources: Kessef Mishneh on Mishneh Torah, Shofar, Sukkah and Lulav 8:1:1; Kessef Mishneh on Mishneh Torah, Shofar, Sukkah and Lulav 8:1:2; Mishneh Torah, Shofar, Sukkah and Lulav 8:9; Mishneh Torah, Blessings 1:19; Rambam on Mishnah Sukkah 3:1:1; Mishneh Torah, Leavened and Unleavened Bread 6:7; Mishneh Torah, Things Forbidden on the Altar 5:9.

### Rambam (Mishneh Torah), as Magen Avraham (R. Avraham Gombiner) reads it

Frame `rambam/magen_avraham`. 7 rows count, 10 clashing pairs. Features named in its rows' conditions: `level`, `acquired`.
Under those features: fits if filled: `ashera_lulav.level` = torah, `forbidden_food_blessing.level` = torah, `general_rule.level` = torah, `stolen_bread_grace.level` = rabbinic, `tevel_offering.level` = torah.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {level}: fits if filled (5 values): `ashera_lulav.level` = torah, `forbidden_food_blessing.level` = torah, `general_rule.level` = torah, `stolen_bread_grace.level` = rabbinic, `tevel_offering.level` = torah
- {acquired}: fits if filled (6 values): `ashera_lulav.acquired` = by_commandment, `forbidden_food_blessing.acquired` = by_commandment, `general_rule.acquired` = by_commandment, `lulav_other_days.acquired` = before, `tevel_matza.acquired` = by_commandment, `tevel_offering.acquired` = by_commandment
- {sin}: fits if filled (1 value): `general_rule.sin` = forbidden_food
- {robber}: fits if filled (6 values): `ashera_lulav.robber` = another, `forbidden_food_blessing.robber` = another, `general_rule.robber` = another, `lulav_other_days.robber` = himself, `tevel_matza.robber` = another, `tevel_offering.robber` = another

Rows: `p_rambam_ashera_pm` (yesh in `ashera_lulav`, per own words, contested); `p_rambam_bread` (ein in `stolen_bread_grace`, per Magen Avraham (R. Avraham Gombiner), contested) [where acquired is before]; `p_rambam_days` (ein in `lulav_other_days`, per Magen Avraham (R. Avraham Gombiner), contested) [where level is rabbinic]; `p_rambam_food` (yesh in `forbidden_food_blessing`, per own words, contested) *(model-inferred)*; `p_rambam_general` (yesh in `general_rule`, per own words, contested); `p_rambam_tevel_matza` (yesh in `tevel_matza`, per own words, maskana) *(model-inferred)*; `p_rambam_tevel_offering` (yesh in `tevel_offering`, per own words, maskana).

Sources: Rambam on Mishnah Sukkah 3:1:1; Magen Avraham 196:1; Magen Avraham 649:15; Mishnah Berurah 649:30; Mishneh Torah, Shofar, Sukkah and Lulav 8:9; Mishneh Torah, Blessings 1:19; Mishneh Torah, Leavened and Unleavened Bread 6:7; Mishneh Torah, Things Forbidden on the Altar 5:9.

### Ramban (R. Moshe b. Nachman), plain reading

Frame `ramban/plain`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `acquired`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {acquired}: fits as recorded
- {question, level}: fits if filled (1 value): `lulav_bought.level` = torah

Rows: `p_ramban_after` (yesh in `offering_after_despair`, per own words, maskana) [where acquired is not_yet/by_commandment]; `p_ramban_bought` (ein in `lulav_bought`, per own words, maskana) [where acquired is before]; `p_ramban_changed` (ein in `lulav_changed_before`, per own words, maskana) [where acquired is before]; `p_ramban_days` (yesh in `lulav_other_days`, per own words, maskana) [where acquired is not_yet/by_commandment].

Sources: Milchemet Hashem on Sukkah 14b:1.

### Ramban (R. Moshe b. Nachman), as Magen Avraham (R. Avraham Gombiner) reads it

Frame `ramban/magen_avraham`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `acquired`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {acquired}: fits as recorded
- {question, level}: fits if filled (1 value): `lulav_bought.level` = torah

Rows: `p_ramban_after` (yesh in `offering_after_despair`, per own words, maskana) [where acquired is not_yet/by_commandment]; `p_ramban_another` (yesh in `lulav_by_another`, per Magen Avraham (R. Avraham Gombiner), maskana); `p_ramban_bought` (ein in `lulav_bought`, per own words, maskana) [where acquired is before]; `p_ramban_changed` (ein in `lulav_changed_before`, per own words, maskana) [where acquired is before]; `p_ramban_days` (yesh in `lulav_other_days`, per own words, maskana) [where acquired is not_yet/by_commandment].

Sources: Milchemet Hashem on Sukkah 14b:1; Magen Avraham 649:3.

### Ran (R. Nissim of Gerona), plain reading

Frame `ran/plain`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `acquired`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {acquired}: fits as recorded

Rows: `p_ran_after` (yesh in `offering_after_despair`, per own words, maskana) [where acquired is not_yet/by_commandment]; `p_ran_changed` (ein in `lulav_changed_before`, per own words, maskana) [where acquired is before]; `p_ran_days` (yesh in `lulav_other_days`, per own words, maskana) [where acquired is not_yet/by_commandment]; `p_ran_despair` (yesh in `lulav_after_despair`, per own words, maskana) [where acquired is not_yet/by_commandment].

Sources: Ran on Sukkah 13b:8; Ran on Sukkah 13b:10.

### Rav Huna, as Rashi reads it

Frame `rav_huna/rashi`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `acquired`, `robber`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {robber}: fits as recorded
- {acquired}: fits if filled (1 value): `myrtle_cut_himself.acquired` = by_commandment
- {level}: fits if filled (2 values): `lulav_bought.level` = rabbinic, `myrtle_cut_himself.level` = torah

Rows: `p_huna_bought_rashi` (ein in `lulav_bought`, per Rashi, maskana) [where robber is another, acquired is before]; `p_huna_cut_rashi` (yesh in `myrtle_cut_himself`, per Rashi, contested) [where robber is himself].

Sources: Rashi on Sukkah 30b:2:1; Rashi on Sukkah 30b:1:1; Sukkah 30b:1; Sukkah 30b:2.

### Rav Huna, as Ritva (R. Yom Tov b. Avraham) reads it

Frame `rav_huna/ritva`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `acquired`.
Under those features: fits if filled: `myrtle_cut_himself.acquired` = by_commandment.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {acquired}: fits if filled (1 value): `myrtle_cut_himself.acquired` = by_commandment
- {robber}: fits as recorded
- {level}: fits if filled (2 values): `lulav_bought.level` = rabbinic, `myrtle_cut_himself.level` = torah

Rows: `p_huna_bought_ritva` (ein in `lulav_bought`, per Ritva (R. Yom Tov b. Avraham), maskana) [where acquired is before]; `p_huna_cut_ritva` (yesh in `myrtle_cut_himself`, per Ritva (R. Yom Tov b. Avraham), contested).

Sources: Ritva on Sukkah 30a:2; Ritva on Sukkah 30b:2.

### Ritva (R. Yom Tov b. Avraham), plain reading

Frame `ritva/plain`. 12 rows count, 32 clashing pairs. Features named in its rows' conditions: `acquired`.
Under those features: fits if filled: `ashera_lulav.acquired` = before, `forbidden_food_blessing.acquired` = by_commandment, `forbidden_food_danger.acquired` = by_commandment.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {acquired}: fits if filled (3 values): `ashera_lulav.acquired` = before, `forbidden_food_blessing.acquired` = by_commandment, `forbidden_food_danger.acquired` = by_commandment

Rows: `p_ritva_after` (yesh in `offering_after_despair`, per own words, maskana) [where acquired is by_commandment]; `p_ritva_ashera` (ein in `ashera_lulav`, per own words, maskana) [plain-text condition, not read: 'he did no sin with this etrog']; `p_ritva_changed` (ein in `lulav_changed_before`, per own words, maskana) [where acquired is before]; `p_ritva_danger` (yesh in `forbidden_food_danger`, per own words, maskana) [plain-text condition, not read: 'for food that is itself forbidden, even when he is permitted to eat it']; `p_ritva_days` (yesh in `lulav_other_days`, per own words, maskana) [where acquired is by_commandment]; `p_ritva_despair` (yesh in `lulav_after_despair`, per own words, maskana) [where acquired is by_commandment]; `p_ritva_food` (yesh in `forbidden_food_blessing`, per own words, maskana); `p_ritva_general` (yesh in `general_rule`, per own words, maskana) [where acquired is by_commandment]; `p_ritva_land` (ein in `sukkah_land`, per own words, maskana) [where acquired is never]; `p_ritva_matza` (ein in `stolen_matza`, per own words, maskana) [where acquired is before]; `p_ritva_shofar` (yesh in `stolen_shofar`, per own words, maskana) [where acquired is by_commandment]; `p_ritva_wagon` (yesh in `sukkah_wagon`, per own words, maskana) [where acquired is by_commandment].

Sources: Ritva on Sukkah 29b:1; Ritva on Sukkah 35a:3; Ritva on Berakhot 45a:3; Ritva on Sukkah 30a:1; Ritva on Sukkah 9a:3; Ritva on Sukkah 31a:1; Ritva on Sukkah 35a:7; Ritva on Rosh Hashanah 28a:6; Ritva on Sukkah 31a:2.

### Shmuel, as Rosh (R. Asher b. Yechiel) reads it

Frame `shmuel/rosh`. 2 rows count, 2 clashing pairs. Features named in its rows' conditions: `level`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {level}: fits as recorded

Rows: `p_shmuel_days` (ein in `lulav_other_days`, per own words, maskana); `p_shmuel_general_rosh` (split in `general_rule`, per Rosh (R. Asher b. Yechiel), contested) [yesh where level is torah; ein where level is rabbinic].

Sources: Sukkah 30a:5; Rosh on Sukkah 3:3:1.

### Shmuel, as Tosafot reads it

Frame `shmuel/tosafot`. 2 rows count, 2 clashing pairs. Features named in its rows' conditions: `level`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {level}: fits as recorded

Rows: `p_shmuel_days` (ein in `lulav_other_days`, per own words, maskana); `p_shmuel_general_tosafot` (split in `general_rule`, per Tosafot, contested) [yesh where level is torah; ein where level is rabbinic].

Sources: Sukkah 30a:5; Tosafot on Sukkah 30a:5:1.

### Shulchan Arukh (R. Yosef Karo), as Magen Avraham (R. Avraham Gombiner) reads it

Frame `shulchan_arukh/magen_avraham`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `level`.
Under those features: fits if filled: `stolen_tefillin.level` = torah.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {level}: fits if filled (1 value): `stolen_tefillin.level` = torah
- {question}: fits as recorded
- {acquired}: fits if filled (2 values): `lulav_other_days.acquired` = before, `stolen_tefillin.acquired` = by_commandment
- {robber}: fits if filled (2 values): `lulav_other_days.robber` = another, `stolen_tefillin.robber` = himself

Rows: `p_sa_days_ma` (ein in `lulav_other_days`, per Magen Avraham (R. Avraham Gombiner), contested) [where level is rabbinic]; `p_sa_tefillin` (yesh in `stolen_tefillin`, per Magen Avraham (R. Avraham Gombiner), maskana).

Sources: Magen Avraham 649:15; Shulchan Arukh, Orach Chayim 649:5; Magen Avraham 25:26; Shulchan Arukh, Orach Chayim 25:12.

### Shulchan Arukh (R. Yosef Karo), as Mishnah Berurah (R. Yisrael Meir Kagan) reads it

Frame `shulchan_arukh/mishnah_berurah`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `acquired`, `robber`.
Under those features: fits if filled: `forbidden_food_blessing.acquired` = by_commandment.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {acquired}: fits if filled (1 value): `forbidden_food_blessing.acquired` = by_commandment
- {level}: fits if filled (1 value): `forbidden_food_blessing.level` = rabbinic

Rows: `p_sa_changed` (ein in `lulav_changed_before`, per Mishnah Berurah (R. Yisrael Meir Kagan), maskana) [where acquired is before]; `p_sa_days_mb` (yesh in `lulav_other_days`, per Mishnah Berurah (R. Yisrael Meir Kagan), contested) [where acquired is not_yet/by_commandment, robber is himself]; `p_sa_food` (yesh in `forbidden_food_blessing`, per Mishnah Berurah (R. Yisrael Meir Kagan), maskana).

Sources: Mishnah Berurah 649:3; Shulchan Arukh, Orach Chayim 649:1; Mishnah Berurah 649:7; Mishnah Berurah 196:3; Shulchan Arukh, Orach Chayim 196:1.

### Tosafot, plain reading

Frame `tosafot/plain`. 7 rows count, 10 clashing pairs. Features named in its rows' conditions: `question`, `acquired`.
Under those features: fits if filled: `ashera_lulav.acquired` = before.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, acquired}: fits if filled (1 value): `ashera_lulav.acquired` = before
- {level, acquired}: fits if filled (2 values): `ashera_lulav.acquired` = never, `challah_blessing.level` = rabbinic

Rows: `p_tosafot_after` (yesh in `offering_after_despair`, per own words, contested) [where acquired is not_yet/by_commandment]; `p_tosafot_ashera` (ein in `ashera_lulav`, per own words, maskana) [plain-text condition, not read: 'the sin done with it is not what brings the commandment to his hands, as it is in robbery']; `p_tosafot_challah` (yesh in `challah_blessing`, per own words, maskana) [where question is blessing]; `p_tosafot_changed` (ein in `lulav_changed_before`, per own words, maskana) [where question is fulfil/offering, acquired is before]; `p_tosafot_first` (yesh in `lulav_first_day`, per own words, maskana) [where acquired is not_yet/by_commandment]; `p_tosafot_general` (yesh in `general_rule`, per own words, contested) [where acquired is not_yet/by_commandment]; `p_tosafot_general_rabbinic` (yesh in `general_rule`, per own words, contested) [plain-text condition, not read: 'as a rule of the Rabbis, not of the Torah'].

Sources: Tosafot on Sukkah 30a:2:2; Tosafot on Sukkah 30a:1:1; Tosafot on Gittin 55a:16:1; Tosafot on Sukkah 9a:12:1.

### Tosafot, as Ritva (R. Yom Tov b. Avraham) reads it, taking the alternative `p_tosafot_general`

Frame `tosafot/ritva #p_tosafot_general`. 8 rows count, 15 clashing pairs. Features named in its rows' conditions: `question`, `acquired`.
Under those features: fits if filled: `ashera_lulav.acquired` = before.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, acquired}: fits if filled (1 value): `ashera_lulav.acquired` = before
- {level, acquired}: fits if filled (2 values): `ashera_lulav.acquired` = never, `challah_blessing.level` = rabbinic

Rows: `p_tosafot_after` (yesh in `offering_after_despair`, per own words, contested) [where acquired is not_yet/by_commandment]; `p_tosafot_ashera` (ein in `ashera_lulav`, per own words, maskana) [plain-text condition, not read: 'the sin done with it is not what brings the commandment to his hands, as it is in robbery']; `p_tosafot_challah` (yesh in `challah_blessing`, per own words, maskana) [where question is blessing]; `p_tosafot_changed` (ein in `lulav_changed_before`, per own words, maskana) [where question is fulfil/offering, acquired is before]; `p_tosafot_first` (yesh in `lulav_first_day`, per own words, maskana) [where acquired is not_yet/by_commandment]; `p_tosafot_general` (yesh in `general_rule`, per own words, contested) [where acquired is not_yet/by_commandment]; `p_tosafot_general_rabbinic` (yesh in `general_rule`, per own words, contested) [plain-text condition, not read: 'as a rule of the Rabbis, not of the Torah']; `p_tosafot_land_ritva` (ein in `sukkah_land`, per Ritva (R. Yom Tov b. Avraham), contested) [plain-text condition, not read: 'what does not come to win favour'].

Sources: Tosafot on Sukkah 30a:2:2; Tosafot on Sukkah 30a:1:1; Tosafot on Gittin 55a:16:1; Tosafot on Sukkah 9a:12:1; Ritva on Sukkah 31a:1.

### Tosafot, as Ritva (R. Yom Tov b. Avraham) reads it, taking the alternative `p_tosafot_general_ritva`

Frame `tosafot/ritva #p_tosafot_general_ritva`. 7 rows count, 12 clashing pairs. Features named in its rows' conditions: `question`, `acquired`.
Under those features: fits if filled: `ashera_lulav.acquired` = before, `general_rule.acquired` = by_commandment.
Plain-text splits it cannot place: `p_tosafot_general_ritva`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, acquired}: fits if filled (2 values): `ashera_lulav.acquired` = before, `general_rule.acquired` = by_commandment
- {level, acquired}: fits if filled (3 values): `ashera_lulav.acquired` = never, `challah_blessing.level` = rabbinic, `general_rule.acquired` = by_commandment

Rows: `p_tosafot_after` (yesh in `offering_after_despair`, per own words, contested) [where acquired is not_yet/by_commandment]; `p_tosafot_ashera` (ein in `ashera_lulav`, per own words, maskana) [plain-text condition, not read: 'the sin done with it is not what brings the commandment to his hands, as it is in robbery']; `p_tosafot_challah` (yesh in `challah_blessing`, per own words, maskana) [where question is blessing]; `p_tosafot_changed` (ein in `lulav_changed_before`, per own words, maskana) [where question is fulfil/offering, acquired is before]; `p_tosafot_first` (yesh in `lulav_first_day`, per own words, maskana) [where acquired is not_yet/by_commandment]; `p_tosafot_general_rabbinic` (yesh in `general_rule`, per own words, contested) [plain-text condition, not read: 'as a rule of the Rabbis, not of the Torah']; `p_tosafot_land_ritva` (ein in `sukkah_land`, per Ritva (R. Yom Tov b. Avraham), contested) [plain-text condition, not read: 'what does not come to win favour'].

Sources: Tosafot on Sukkah 30a:2:2; Tosafot on Sukkah 30a:1:1; Tosafot on Gittin 55a:16:1; Tosafot on Sukkah 9a:12:1; Ritva on Sukkah 31a:1.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `ashera_lulav.acquired` | before | 4 | `ritva/plain`, `tosafot/plain`, `tosafot/ritva #p_tosafot_general`, `tosafot/ritva #p_tosafot_general_ritva` |
| `forbidden_food_blessing.acquired` | by_commandment | 2 | `ritva/plain`, `shulchan_arukh/mishnah_berurah` |
| `ashera_lulav.level` | torah | 1 | `rambam/magen_avraham` |
| `forbidden_food_blessing.level` | torah | 1 | `rambam/magen_avraham` |
| `forbidden_food_danger.acquired` | by_commandment | 1 | `ritva/plain` |
| `general_rule.acquired` | by_commandment | 1 | `tosafot/ritva #p_tosafot_general_ritva` |
| `general_rule.level` | torah | 1 | `rambam/magen_avraham` |
| `general_rule.sin` | forbidden_food | 1 | `rambam/kesef_mishneh` |
| `lulav_after_despair.acquired` | by_commandment | 1 | `bahag/ramban` |
| `myrtle_cut_himself.acquired` | by_commandment | 1 | `rav_huna/ritva` |
| `stolen_bread_grace.level` | rabbinic | 1 | `rambam/magen_avraham` |
| `stolen_shofar.acquired` | before | 1 | `meiri/plain` |
| `stolen_shofar_blessing.acquired` | by_commandment | 1 | `magen_avraham/plain` |
| `stolen_tefillin.level` | torah | 1 | `shulchan_arukh/magen_avraham` |
| `tevel_offering.level` | torah | 1 | `rambam/magen_avraham` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_mishna_days_rnby` (yesh in `lulav_other_days`, per Rav Nachman bar Yitzchak, deflected) in `mishna_sukkah_29b/rav_nachman_b_yitzchak` (the reading names no feature, so tested on the whole schema: `question`, `level`, `sin`, `where`, `acquired`, `robber`): fits with the other rows of that reading. Sources: Sukkah 30a:6.
- `p_yehotzadak_tearing` (yesh in `tearing_shabbat`, per The colleagues before R. Yose (Yerushalmi), deflected) in `r_shimon_b_yehotzadak/chavraya` (the reading names no feature, so tested on the whole schema: `question`, `level`, `sin`, `where`, `acquired`, `robber`): fits with the other rows of that reading. Sources: Jerusalem Talmud Shabbat 13:3:3.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'No where a gentile cut it, so that he himself did not rob; no, perhaps, where there was a change of name together with despair; for any other change he leaves the ruling that one does not bless.': `p_ma_blessing_changed`.
- 'Yes before eating; no after it, since by then he owes only money.': `p_yona_matza_blessing`.
- 'Yes for one who ate knowing that it is forbidden; no for one who ate without knowing.': `p_raavad_food_taz`, `p_rosh_food_taz`, `p_taz_food`.
- 'Yes for what comes to win favour, such as an offering, a shofar or a lulav; no for other commandments.': `p_tosafot_general_ritva`.
- 'a commandment of many': `p_eliezer_slave`.
- 'after despair, and not if another acquired it from him first': `p_bahag_despair`.
- 'as a rule of the Rabbis, not of the Torah': `p_tosafot_general_rabbinic`.
- 'even at the outset, once it is his; but not for the blessing': `p_gra_fringes`.
- 'for food that is itself forbidden, even when he is permitted to eat it': `p_ritva_danger`.
- 'for healing the sick': `p_rambam_danger_by`.
- 'for one who ate without knowing, and for one in danger': `p_rambam_food_taz`.
- 'for one who bought it from the robber': `p_nachman_wood_gedolei`.
- 'grace after a meal, which is Torah law; the blessing before it is not included': `p_ma_bread`.
- 'he did no sin with this etrog': `p_ritva_ashera`.
- 'once it is his; a sukkah is not used in its own body': `p_meiri_wood`.
- 'the blessing is tainted, and still he must say it': `p_rosh_food`.
- 'the sin done with it is not what brings the commandment to his hands, as it is in robbery': `p_tosafot_ashera`, `p_ri_ashera`.
- 'until there is despair and a change of hands': `p_itur_tefillin`.
- 'valid if he took it; at the outset he should avoid it': `p_maor_days`.
- 'valid once done; at the outset he should not cut it himself': `p_rema_cut`.
- 'valid once done; at the outset not taken': `p_rava_ashera`.
- 'valid once made; at the outset forbidden, because he 'hates robbery in a burnt offering'': `p_nimukei_fringes`.
- 'valid once made; at the outset forbidden, by this principle': `p_rema_fringes`.
- 'what does not come to win favour': `p_tosafot_land_ritva`.
- 'where his life is in danger': `p_sa_danger`.
- `l_sa_649` (no feature parts it). Recorded answer: He offers only a perhaps: that 649:1 keeps the robber himself from it at the outset. He also cites the Kol Bo that the two views disagree with one another.
