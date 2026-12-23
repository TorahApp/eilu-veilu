# Logic check for העוסק במצוה פטור מן המצוה (`osek_bemitzvah`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `both`, can he do both? (cannot: no, the other would cost him something of the first (אי אפשר לקיים שתיהן); trouble: yes, but it takes trouble (צריך לטרוח); easily: yes, with no trouble (בלא טורח)), `work`, what he is taken up with (deed: a commandment to be done; worry: the worry of a commandment (טירדא דמצוה); calm: a commandment that does not trouble his mind (לא טריד); study: Torah study; own: something optional, not a commandment (דרשות)), `engaged`, is he at it now? (doing: yes, he is doing it (עוסק); between: no, he is on the way, resting, waiting or thinking of it; keeping: no, he only has the thing by him or on him (מקיים ולא עוסק)), `begun`, which came first (begun: he had begun before the other came (התחיל); together: both are before him and he has begun neither (שתיהן לפניו)).
Rows the text only raises (certainty: possible), left out of every reading: `p_akiva_paid`, `p_yehuda_public`, `p_mekhilta_ran`, `p_mekhilta_ran_sign`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

- **R. Chananya b. Akavya, as Magen Avraham (R. Avraham Gombiner) reads it**: the conditions of `p_chananya_scribes_ma`, `p_chananya_scribes_y` leave `scribes` no value of both. Rows: `p_chananya_scribes_ma` (yesh in `scribes`, per Magen Avraham (R. Avraham Gombiner), maskana) [where both is cannot/trouble]; `p_chananya_scribes_y` (ein in `scribes`, per Magen Avraham (R. Avraham Gombiner), maskana) [where both is easily]. Sources: Magen Avraham 38:9; Magen Avraham 38:10; Sukkah 26a:2; Jerusalem Talmud Berakhot 1:2:9.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_chananya_scribes`** (R. Chananya b. Akavya; raised by Magen Avraham (R. Avraham Gombiner); outcome answered): `p_chananya_scribes` (yesh in `scribes`, per own words, maskana) vs `p_chananya_scribes_y` (ein in `scribes`, per Magen Avraham (R. Avraham Gombiner), maskana) [where both is easily]. The map records an answer. Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: The Yerushalmi speaks of where he can do both, the Bavli of where he cannot. By his next comment (38:10), trouble is enough to exempt. The Beit Yosef does not settle them. From the Yerushalmi he suggests that the Bavli's baraita is one Tanna's view, with the Sages against it, and that this may be why the Rambam left it out. Sources: Magen Avraham 38:9; Sukkah 26a:2; Jerusalem Talmud Berakhot 1:2:9; Magen Avraham 38:10.
- **`l_digger_clauses`** (Anonymous baraita on a gravedigger (Berakhot 14b); raised by the Gemara; outcome answered): `p_bar_digger` (yesh in `digger_alone`, per Rashi, maskana) vs `p_bar_digger_two` (ein in `two_take_turns`, per the Gemara, maskana) [where both is easily]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `digger_alone.both` = cannot (not recorded; other unrecorded values may also part them). Recorded answer: The last clause speaks of two diggers, the first of one. Sources: Berakhot 14b:17; Berakhot 14b:16; Rashi on Berakhot 14b:16:4; Berakhot 14b:18.

## 3. Readings with clashing rows

32 readings with rows whose stances clash; 52 hold one stance throughout (or have one row).

### Anonymous baraita on a gravedigger (Berakhot 14b), as Rashi reads it

Frame `baraita_berakhot_14b/rashi`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `both`.
Under those features: fits if filled: `digger_alone.both` = cannot.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (1 value): `digger_alone.both` = cannot
- {begun}: fits if filled (1 value): `two_take_turns.begun` = together

Rows: `p_bar_digger` (yesh in `digger_alone`, per Rashi, maskana); `p_bar_digger_two` (ein in `two_take_turns`, per the Gemara, maskana) [where both is easily].

Sources: Berakhot 14b:16; Rashi on Berakhot 14b:16:4; Berakhot 14b:18.

### Anonymous baraita on the guard of the dead (Berakhot 18a), as Rashi reads it

Frame `baraita_berakhot_18a/rashi`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `both`.
Under those features: fits if filled: `guard_alone.both` = cannot.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (1 value): `guard_alone.both` = cannot
- {begun}: fits if filled (2 values): `guard_alone.begun` = begun, `two_take_turns.begun` = together

Rows: `p_bar_guard` (yesh in `guard_alone`, per Rashi, maskana); `p_bar_guard_two` (ein in `two_take_turns`, per own words, maskana) [where both is easily].

Sources: Berakhot 18a:8; Rashi on Berakhot 18a:8:1.

### Baraita: 'when you sit in your house' (Sukkah 25a, Berakhot 11a), plain reading

Frame `baraita_sukkah_25a/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `work`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work}: fits as recorded
- {both}: fits if filled (2 values): `groom_widow.both` = easily, `shema_verse.both` = cannot
- {engaged}: fits if filled (2 values): `groom_widow.engaged` = doing, `shema_verse.engaged` = between
- {begun}: fits if filled (2 values): `groom_widow.begun` = together, `shema_verse.begun` = begun

Rows: `p_bar_verse` (yesh in `shema_verse`, per own words, maskana); `p_bar_widow` (ein in `groom_widow`, per the Gemara, maskana) [where work is calm].

Sources: Sukkah 25a:5; Berakhot 11a:4; Sukkah 25a:8.

### Baraita: 'when you sit in your house' (Sukkah 25a, Berakhot 11a), as Rav Huna reads it

Frame `baraita_sukkah_25a/rav_huna`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `work`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work}: fits as recorded *(degenerate)*
- {engaged}: fits if filled (2 values): `groom_widow.engaged` = doing, `shema_verse.engaged` = between
- {both}: fits if filled (3 values): `groom_virgin.both` = cannot, `groom_widow.both` = easily, `shema_verse.both` = cannot
- {begun}: fits if filled (3 values): `groom_virgin.begun` = begun, `groom_widow.begun` = together, `shema_verse.begun` = begun

Rows: `p_bar_groom_huna` (yesh in `groom_virgin`, per Rav Huna, maskana); `p_bar_verse` (yesh in `shema_verse`, per own words, maskana); `p_bar_widow` (ein in `groom_widow`, per the Gemara, maskana) [where work is calm].

Sources: Sukkah 25a:5; Sukkah 25a:6; Berakhot 11a:4; Sukkah 25a:8.

### Anonymous Gemara, Sukkah 25a-b, plain reading

Frame `gemara_sukkah_25a/plain`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `work`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work}: fits as recorded
- {engaged}: fits if filled (2 values): `impure_men.engaged` = between, `own_trouble.engaged` = doing
- {begun}: fits if filled (2 values): `groom_virgin.begun` = begun, `own_trouble.begun` = together
- {both}: fits if filled (3 values): `agents_walking.both` = cannot, `groom_virgin.both` = cannot, `own_trouble.both` = easily

Rows: `p_gem_agents` (yesh in `agents_walking`, per own words, maskana); `p_gem_groom` (yesh in `groom_virgin`, per own words, maskana) [where work is worry]; `p_gem_men` (yesh in `impure_men`, per own words, maskana) [plain-text condition, not read: 'Even from a commandment that carries karet, and even once the time of the other has come.']; `p_gem_own` (ein in `own_trouble`, per own words, maskana) [where work is own].

Sources: Sukkah 25a:7; Sukkah 25a:8; Sukkah 25a:10; Sukkah 25b:3.

### Magen Avraham (R. Avraham Gombiner), plain reading

Frame `magen_avraham/plain`. 7 rows count, 18 clashing pairs. Features named in its rows' conditions: `both`, `engaged`, `begun`.
Under those features: fits if filled: `party_shema.both` = cannot, `scribes.both` = cannot.
Plain-text splits it cannot place: `p_ma_dealer`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (2 values): `party_shema.both` = cannot, `scribes.both` = cannot

Rows: `p_ma_digger` (yesh in `digger_alone`, per own words, maskana) [where both is cannot/trouble]; `p_ma_escorts` (split in `escorts`, per own words, maskana) [yesh where both is cannot/trouble; ein where both is easily]; `p_ma_guard` (yesh in `guard_alone`, per own words, maskana) [where both is cannot/trouble]; `p_ma_night` (split in `agents_night`, per own words, maskana) [yesh where both is cannot/trouble; ein where both is easily]; `p_ma_party` (yesh in `party_shema`, per own words, maskana) [plain-text condition, not read: 'For prayer, so long as the bridegroom dines with them.']; `p_ma_rest` (ein in `finder_at_rest`, per own words, maskana) [where engaged is keeping]; `p_ma_scribes` (yesh in `scribes`, per own words, maskana) [where begun is begun].

Sources: Magen Avraham 38:10; Magen Avraham 106:1; Magen Avraham 640:14; Magen Avraham 38:7.

### Meiri (R. Menachem HaMeiri), plain reading

Frame `meiri/plain`. 7 rows count, 12 clashing pairs. Features named in its rows' conditions: `both`, `work`.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_meiri_widow`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work, engaged}: fits if filled (2 values): `both_trouble.engaged` = keeping, `shema_verse.engaged` = between
- {both, engaged}: fits if filled (4 values): `both_trouble.engaged` = keeping, `finder_tending.both` = easily, `own_trouble.engaged` = keeping, `shema_verse.engaged` = between

Rows: `p_meiri_finder` (yesh in `finder_tending`, per own words, maskana) [plain-text condition, not read: 'While he tends it or guards it.']; `p_meiri_night` (yesh in `agents_night`, per own words, maskana) [where both is cannot/trouble]; `p_meiri_own` (ein in `own_trouble`, per own words, maskana) [where work is own]; `p_meiri_rest` (ein in `finder_at_rest`, per own words, maskana) [plain-text condition, not read: 'The object is safe. An animal, which needs constant guarding, is different.']; `p_meiri_rule` (yesh in `shema_verse`, per own words, maskana) [plain-text condition, not read: 'Even a light commandment exempts from a weighty one, wherever the second would cost something of the first.']; `p_meiri_study` (ein in `study_other`, per own words, maskana) [where work is study]; `p_meiri_trouble` (ein in `both_trouble`, per own words, maskana) [where both is trouble/easily].

Sources: Meiri on Bava Kamma 56b:2; Meiri on Sukkah 25a:3; Meiri on Sukkah 26a:2; Meiri on Sukkah 25a:6; Meiri on Sukkah 25a:7; Meiri on Sukkah 26a:1; Meiri on Moed Katan 9b:1.

### Anonymous Mishna, Berakhot 17b, as Mishnah Berurah (R. Yisrael Meir Kagan) reads it

Frame `mishna_berakhot_17b/mishnah_berurah`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `work`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work}: fits as recorded
- {engaged}: fits as recorded
- {both}: fits if filled (2 values): `bearers.both` = cannot, `escorts.both` = easily

Rows: `p_mishna_bearers` (yesh in `bearers`, per Mishnah Berurah (R. Yisrael Meir Kagan), contested) [plain-text condition, not read: 'All whom the bier needs, before it or behind it.']; `p_mishna_escorts` (ein in `escorts`, per Mishnah Berurah (R. Yisrael Meir Kagan), maskana) [where work is calm].

Sources: Jerusalem Talmud Berakhot 3:1:1; Tosafot on Berakhot 17b:13:1; Mishnah Berurah 72:2; Berakhot 17b:13; Mishnah Berurah 72:3.

### Anonymous Mishna, Berakhot 17b, as Rashi reads it

Frame `mishna_berakhot_17b/rashi`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work}: fits as recorded
- {engaged}: fits if filled (1 value): `own_dead.engaged` = doing
- {begun}: fits if filled (1 value): `own_dead.begun` = together
- {both}: fits if filled (2 values): `bearers.both` = easily, `own_dead.both` = cannot

Rows: `p_mishna_bearers_printed` (ein in `bearers`, per Rashi, contested) [plain-text condition, not read: 'Those behind the bier, even if it needs them: they have already done their duty to the dead.']; `p_mishna_dead` (yesh in `own_dead`, per Rashi, contested).

Sources: Berakhot 17b:13; Rashi on Berakhot 17b:13:5; Rashi on Berakhot 17b:12:1.

### Mishnah Berurah (R. Yisrael Meir Kagan), plain reading

Frame `mishnah_berurah/plain`. 9 rows count, 21 clashing pairs. Features named in its rows' conditions: `both`, `engaged`.
Under those features: fits if filled: `digger_alone.both` = cannot, `guard_alone.both` = cannot, `paid_work.both` = cannot, `scribes.both` = cannot.
Plain-text splits it cannot place: `p_mb_dealer`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (4 values): `digger_alone.both` = cannot, `guard_alone.both` = cannot, `paid_work.both` = cannot, `scribes.both` = cannot

Rows: `p_mb_both_aims` (yesh in `paid_work`, per own words, maskana) [plain-text condition, not read: 'He means both equally, the commandment and his own gain.']; `p_mb_digger` (yesh in `digger_alone`, per own words, maskana) [plain-text condition, not read: 'Even while he rests a little, since the rest gives him strength to dig again.']; `p_mb_guard` (yesh in `guard_alone`, per own words, maskana); `p_mb_night` (split in `agents_night`, per own words, maskana) [yesh where both is cannot/trouble; ein where both is easily]; `p_mb_paid_scribe` (yesh in `paid_work`, per own words, maskana) [plain-text condition, not read: 'A scribe, even one who began only for the pay: the writing itself is a commandment. Trade is not, so there the aim decides.']; `p_mb_public` (ein in `public_needs`, per own words, maskana) [where both is easily]; `p_mb_rest` (ein in `finder_at_rest`, per own words, maskana) [where engaged is keeping]; `p_mb_scribes` (yesh in `scribes`, per own words, maskana) [plain-text condition, not read: 'He began before the time came. Once it has come he may still write for a buyer who cannot wait, if he reckons that he will have time left to read.']; `p_mb_trouble` (yesh in `both_trouble`, per own words, maskana) [where both is cannot/trouble].

Sources: Biur Halacha 38:8:2; Mishnah Berurah 71:13; Mishnah Berurah 71:12; Mishnah Berurah 640:38; Mishnah Berurah 70:18; Mishnah Berurah 38:28; Mishnah Berurah 38:26; Mishnah Berurah 38:27; Mishnah Berurah 38:29.

### R. Chananya b. Akavya, as Magen Avraham (R. Avraham Gombiner) reads it

Frame `r_chananya_b_akavya/magen_avraham`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `both`.

The conditions of `p_chananya_scribes_ma`, `p_chananya_scribes_y` leave `scribes` no value of both.
Under those features: no completion fits.

No feature set fits.

Rows: `p_chananya_scribes_ma` (yesh in `scribes`, per Magen Avraham (R. Avraham Gombiner), maskana) [where both is cannot/trouble]; `p_chananya_scribes_y` (ein in `scribes`, per Magen Avraham (R. Avraham Gombiner), maskana) [where both is easily].

Sources: Magen Avraham 38:9; Magen Avraham 38:10; Sukkah 26a:2; Jerusalem Talmud Berakhot 1:2:9.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 9 rows count, 14 clashing pairs. Features named in its rows' conditions: `both`, `work`.
Under those features: fits if filled: `bearers.both` = cannot, `digger_alone.both` = cannot, `finder_tending.both` = cannot, `guard_alone.both` = cannot, `shema_verse.both` = cannot.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (7 values): `bearers.both` = cannot, `digger_alone.both` = cannot, `finder_tending.both` = cannot, `groom_virgin.both` = cannot, `groom_widow.both` = easily, `guard_alone.both` = cannot, `shema_verse.both` = cannot
- {begun}: fits if filled (6 values): `groom_virgin.begun` = begun, `groom_widow.begun` = together, `guard_alone.begun` = begun, `shema_verse.begun` = begun, `study_marriage.begun` = begun, `two_take_turns.begun` = together

Rows: `p_rambam_bearers` (yesh in `bearers`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'All whom the bier needs, before it or behind it.']; `p_rambam_digger` (yesh in `digger_alone`, per own words, maskana) *(model-inferred)*; `p_rambam_finder` (yesh in `finder_tending`, per own words, maskana) [plain-text condition, not read: 'As long as he is busy guarding it.']; `p_rambam_groom` (yesh in `groom_virgin`, per own words, maskana) [plain-text condition, not read: 'Until he comes to her; or, if he has not, until the end of Shabbat, by which time his mind is calm.']; `p_rambam_guard` (yesh in `guard_alone`, per own words, maskana) *(model-inferred)*; `p_rambam_marriage` (yesh in `study_marriage`, per own words, maskana); `p_rambam_rule` (yesh in `shema_verse`, per own words, maskana) [plain-text condition, not read: 'His mind is taken up with the commandment and he is hurrying to it.']; `p_rambam_two` (ein in `two_take_turns`, per own words, maskana) [where both is easily]; `p_rambam_widow` (ein in `groom_widow`, per own words, maskana) [where work is calm].

Sources: Mishneh Torah, Reading the Shema 4:4; Mishneh Torah, Reading the Shema 4:1; Mishneh Torah, Reading the Shema 4:3; Mishneh Torah, Robbery and Lost Property 13:10; Mishneh Torah, Marriage 15:2; Mishneh Torah, Marriage 15:3; Mishneh Torah, Reading the Shema 4:2.

### Rambam (Mishneh Torah), as Kesef Mishneh (R. Yosef Karo) reads it

Frame `rambam/kesef_mishneh`. 12 rows count, 20 clashing pairs. Features named in its rows' conditions: `both`, `work`.
Under those features: fits if filled: `bearers.both` = cannot, `digger_alone.both` = cannot, `finder_tending.both` = cannot, `guard_alone.both` = cannot, `priests_service.both` = cannot, `public_needs.both` = cannot, `shema_verse.both` = cannot.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (10 values): `bearers.both` = cannot, `digger_alone.both` = cannot, `finder_tending.both` = cannot, `groom_virgin.both` = cannot, `groom_widow.both` = easily, `guard_alone.both` = cannot, `own_dead.both` = cannot, `priests_service.both` = cannot, `public_needs.both` = cannot, `shema_verse.both` = cannot
- {begun}: fits if filled (8 values): `groom_virgin.begun` = begun, `groom_widow.begun` = together, `guard_alone.begun` = begun, `own_dead.begun` = begun, `priests_service.begun` = begun, `shema_verse.begun` = begun, `study_marriage.begun` = begun, `two_take_turns.begun` = together

Rows: `p_rambam_bearers` (yesh in `bearers`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'All whom the bier needs, before it or behind it.']; `p_rambam_dead` (yesh in `own_dead`, per Kesef Mishneh (R. Yosef Karo), maskana) *(model-inferred)* [where work is worry]; `p_rambam_digger` (yesh in `digger_alone`, per own words, maskana) *(model-inferred)*; `p_rambam_finder` (yesh in `finder_tending`, per own words, maskana) [plain-text condition, not read: 'As long as he is busy guarding it.']; `p_rambam_groom` (yesh in `groom_virgin`, per own words, maskana) [plain-text condition, not read: 'Until he comes to her; or, if he has not, until the end of Shabbat, by which time his mind is calm.']; `p_rambam_guard` (yesh in `guard_alone`, per own words, maskana) *(model-inferred)*; `p_rambam_marriage` (yesh in `study_marriage`, per own words, maskana); `p_rambam_priests` (yesh in `priests_service`, per Kesef Mishneh (R. Yosef Karo), maskana); `p_rambam_public` (yesh in `public_needs`, per Kesef Mishneh (R. Yosef Karo), maskana) [plain-text condition, not read: 'Even to save their money, where no one else will see to it.']; `p_rambam_rule` (yesh in `shema_verse`, per own words, maskana) [plain-text condition, not read: 'His mind is taken up with the commandment and he is hurrying to it.']; `p_rambam_two` (ein in `two_take_turns`, per own words, maskana) [where both is easily]; `p_rambam_widow` (ein in `groom_widow`, per own words, maskana) [where work is calm].

Sources: Mishneh Torah, Reading the Shema 4:4; Mishneh Torah, Reading the Shema 4:1; Mishneh Torah, Reading the Shema 4:3; Kessef Mishneh on Mishneh Torah, Reading the Shema 4:3:1; Mishneh Torah, Robbery and Lost Property 13:10; Mishneh Torah, Marriage 15:2; Mishneh Torah, Marriage 15:3; Mishneh Torah, Tefillin, Mezuzah and the Torah Scroll 4:13; Kessef Mishneh on Mishneh Torah, Tefillin, Mezuzah and the Torah Scroll 4:13:6; Mishneh Torah, Reading the Shema 2:5; Kessef Mishneh on Mishneh Torah, Reading the Shema 2:5:6; Mishneh Torah, Reading the Shema 4:2.

### Rambam (Mishneh Torah), as Magen Avraham (R. Avraham Gombiner) reads it

Frame `rambam/magen_avraham`. 10 rows count, 16 clashing pairs. Features named in its rows' conditions: `both`, `work`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {begun}: fits if filled (6 values): `groom_virgin.begun` = begun, `groom_widow.begun` = together, `guard_alone.begun` = begun, `shema_verse.begun` = begun, `study_marriage.begun` = begun, `two_take_turns.begun` = together
- {both, engaged}: fits if filled (6 values): `both_easily.engaged` = between, `digger_alone.both` = cannot, `finder_tending.both` = cannot, `groom_widow.engaged` = keeping, `guard_alone.both` = cannot, `shema_verse.engaged` = between

Rows: `p_rambam_bearers` (yesh in `bearers`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'All whom the bier needs, before it or behind it.']; `p_rambam_digger` (yesh in `digger_alone`, per own words, maskana) *(model-inferred)*; `p_rambam_easily` (yesh in `both_easily`, per Magen Avraham (R. Avraham Gombiner), maskana) [where both is cannot/trouble/easily]; `p_rambam_finder` (yesh in `finder_tending`, per own words, maskana) [plain-text condition, not read: 'As long as he is busy guarding it.']; `p_rambam_groom` (yesh in `groom_virgin`, per own words, maskana) [plain-text condition, not read: 'Until he comes to her; or, if he has not, until the end of Shabbat, by which time his mind is calm.']; `p_rambam_guard` (yesh in `guard_alone`, per own words, maskana) *(model-inferred)*; `p_rambam_marriage` (yesh in `study_marriage`, per own words, maskana); `p_rambam_rule` (yesh in `shema_verse`, per own words, maskana) [plain-text condition, not read: 'His mind is taken up with the commandment and he is hurrying to it.']; `p_rambam_two` (ein in `two_take_turns`, per own words, maskana) [where both is easily]; `p_rambam_widow` (ein in `groom_widow`, per own words, maskana) [where work is calm].

Sources: Mishneh Torah, Reading the Shema 4:4; Mishneh Torah, Reading the Shema 4:1; Mishneh Torah, Reading the Shema 4:3; Magen Avraham 38:9; Maggid Mishneh on Mishneh Torah, Shofar, Sukkah and Lulav 6:4:2; Mishneh Torah, Robbery and Lost Property 13:10; Mishneh Torah, Marriage 15:2; Mishneh Torah, Marriage 15:3; Mishneh Torah, Reading the Shema 4:2.

### Rambam (Mishneh Torah), as Maggid Mishneh (R. Vidal of Tolosa) reads it

Frame `rambam/maggid_mishneh`. 11 rows count, 18 clashing pairs. Features named in its rows' conditions: `both`, `work`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both, engaged}: fits if filled (5 values): `digger_alone.both` = cannot, `finder_tending.both` = cannot, `groom_widow.engaged` = keeping, `guard_alone.both` = cannot, `shema_verse.engaged` = between
- {begun}: fits if filled (6 values): `groom_virgin.begun` = begun, `groom_widow.begun` = together, `guard_alone.begun` = begun, `shema_verse.begun` = begun, `study_marriage.begun` = begun, `two_take_turns.begun` = together

Rows: `p_rambam_agents` (yesh in `agents_walking`, per Maggid Mishneh (R. Vidal of Tolosa), maskana); `p_rambam_bearers` (yesh in `bearers`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'All whom the bier needs, before it or behind it.']; `p_rambam_digger` (yesh in `digger_alone`, per own words, maskana) *(model-inferred)*; `p_rambam_finder` (yesh in `finder_tending`, per own words, maskana) [plain-text condition, not read: 'As long as he is busy guarding it.']; `p_rambam_groom` (yesh in `groom_virgin`, per own words, maskana) [plain-text condition, not read: 'Until he comes to her; or, if he has not, until the end of Shabbat, by which time his mind is calm.']; `p_rambam_guard` (yesh in `guard_alone`, per own words, maskana) *(model-inferred)*; `p_rambam_marriage` (yesh in `study_marriage`, per own words, maskana); `p_rambam_night` (yesh in `agents_night`, per Maggid Mishneh (R. Vidal of Tolosa), maskana) [where both is cannot/trouble/easily]; `p_rambam_rule` (yesh in `shema_verse`, per own words, maskana) [plain-text condition, not read: 'His mind is taken up with the commandment and he is hurrying to it.']; `p_rambam_two` (ein in `two_take_turns`, per own words, maskana) [where both is easily]; `p_rambam_widow` (ein in `groom_widow`, per own words, maskana) [where work is calm].

Sources: Mishneh Torah, Shofar, Sukkah and Lulav 6:4; Maggid Mishneh on Mishneh Torah, Shofar, Sukkah and Lulav 6:4:2; Mishneh Torah, Reading the Shema 4:4; Mishneh Torah, Reading the Shema 4:1; Mishneh Torah, Reading the Shema 4:3; Mishneh Torah, Robbery and Lost Property 13:10; Mishneh Torah, Marriage 15:2; Mishneh Torah, Marriage 15:3; Mishneh Torah, Reading the Shema 4:2.

### Ran (R. Nissim of Gerona), plain reading

Frame `ran/plain`. 10 rows count, 16 clashing pairs. Features named in its rows' conditions: `both`, `engaged`, `begun`.
Under those features: fits if filled: `both_easily.engaged` = between.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (2 values): `digger_alone.both` = cannot, `parent_begun.both` = cannot
- {engaged}: fits if filled (3 values): `both_easily.engaged` = keeping, `both_trouble.engaged` = between, `shema_verse.engaged` = between

Rows: `p_ran_begun` (yesh in `parent_begun`, per own words, maskana) [where begun is begun]; `p_ran_digger` (yesh in `digger_alone`, per own words, maskana) [plain-text condition, not read: 'Even while he rests between blows.']; `p_ran_easily` (ein in `both_easily`, per own words, maskana) [where both is easily]; `p_ran_finder` (yesh in `finder_tending`, per own words, maskana) [where both is cannot/trouble]; `p_ran_groom` (yesh in `groom_virgin`, per own words, maskana) [where both is cannot/trouble]; `p_ran_guard` (yesh in `guard_alone`, per own words, maskana) [where both is cannot/trouble]; `p_ran_night` (yesh in `agents_night`, per own words, maskana) [where both is cannot/trouble]; `p_ran_rest` (ein in `finder_at_rest`, per own words, maskana) [where engaged is keeping]; `p_ran_rule` (yesh in `shema_verse`, per own words, maskana) [where both is cannot/trouble]; `p_ran_trouble` (yesh in `both_trouble`, per own words, maskana) [where both is cannot/trouble].

Sources: Ran on Kiddushin 13b:2; Ran on Sukkah 11a:6; Ran on Sukkah 11a:7.

### Rav, as Ran (R. Nissim of Gerona) reads it

Frame `rav/ran`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `work`.
Under those features: fits if filled: `party_sukkah.work` = calm.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work}: fits if filled (1 value): `party_sukkah.work` = calm
- {engaged}: fits if filled (1 value): `own_trouble.engaged` = between
- {both}: fits if filled (2 values): `own_trouble.both` = easily, `party_sukkah.both` = cannot
- {begun}: fits if filled (2 values): `own_trouble.begun` = together, `party_sukkah.begun` = begun

Rows: `p_rav_own` (ein in `own_trouble`, per the Gemara, maskana) [where work is own]; `p_rav_party_ran` (yesh in `party_sukkah`, per Ran (R. Nissim of Gerona), contested) [plain-text condition, not read: 'Even with a sukkah in the same courtyard, since the joy is only under the canopy.'].

Sources: Sukkah 25a:9; Sukkah 25a:10; Sukkah 25b:7; Ran on Sukkah 11b:8; Ran on Sukkah 11a:7.

### Rav Hai Gaon, as Rashba (R. Shlomo b. Aderet) reads it

Frame `rav_hai/rashba`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `work`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work}: fits as recorded *(degenerate)*
- {engaged}: fits if filled (2 values): `groom_widow.engaged` = doing, `own_trouble.engaged` = doing
- {begun}: fits if filled (3 values): `groom_virgin.begun` = begun, `groom_widow.begun` = together, `own_trouble.begun` = together
- {both}: fits if filled (4 values): `agents_walking.both` = cannot, `groom_virgin.both` = cannot, `groom_widow.both` = easily, `own_trouble.both` = easily

Rows: `p_hai_agents` (yesh in `agents_walking`, per Rashba (R. Shlomo b. Aderet), maskana) [plain-text condition, not read: 'Only where the commandment also troubles his mind.']; `p_hai_groom` (yesh in `groom_virgin`, per Rashba (R. Shlomo b. Aderet), maskana) [where work is worry]; `p_hai_own` (ein in `own_trouble`, per Rashba (R. Shlomo b. Aderet), maskana) [where work is own]; `p_hai_widow` (ein in `groom_widow`, per Rashba (R. Shlomo b. Aderet), maskana) [where work is calm].

Sources: Rashba on Berakhot 11a:3.

### Rema (R. Moshe Isserles), plain reading

Frame `rema/plain`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `both`, `begun`.
Under those features: fits if filled: `parent_begun.both` = cannot.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (1 value): `parent_begun.both` = cannot
- {engaged}: fits if filled (2 values): `both_easily.engaged` = between, `both_trouble.engaged` = doing

Rows: `p_rema_begun` (yesh in `parent_begun`, per own words, maskana) [where begun is begun]; `p_rema_easily` (ein in `both_easily`, per own words, maskana) [where both is easily]; `p_rema_scribes` (yesh in `scribes`, per own words, maskana) [where both is cannot/trouble]; `p_rema_trouble` (yesh in `both_trouble`, per own words, maskana) [where both is cannot/trouble].

Sources: Shulchan Arukh, Yoreh De'ah 240:12; Shulchan Arukh, Orach Chayim 38:8.

### Ritva (R. Yom Tov b. Avraham), plain reading, taking the alternative `p_ritva_trouble`

Frame `ritva/plain #p_ritva_trouble`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `both`, `begun`.
Under those features: fits if filled: `parent_begun.both` = cannot, `shema_verse.both` = cannot.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (2 values): `parent_begun.both` = cannot, `shema_verse.both` = cannot
- {engaged}: fits if filled (2 values): `both_trouble.engaged` = keeping, `shema_verse.engaged` = between

Rows: `p_ritva_begun` (yesh in `parent_begun`, per own words, maskana) [where begun is begun]; `p_ritva_night` (yesh in `agents_night`, per own words, maskana) [where both is cannot]; `p_ritva_rest` (ein in `finder_at_rest`, per own words, maskana) [where both is trouble/easily]; `p_ritva_rule` (yesh in `shema_verse`, per own words, maskana) [plain-text condition, not read: 'Only where doing the other would hinder the first.']; `p_ritva_trouble` (ein in `both_trouble`, per own words, maskana) [where both is trouble/easily].

Sources: Ritva on Kiddushin 32a:2; Ritva on Sukkah 26a:1; Ritva on Sukkah 25a:1; Ritva on Sukkah 25b:8; Ritva on Sukkah 10b:4.

### Ritva (R. Yom Tov b. Avraham), plain reading, taking the alternative `p_ritva_trouble_kid`

Frame `ritva/plain #p_ritva_trouble_kid`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: `both`, `begun`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {engaged}: fits if filled (2 values): `both_trouble.engaged` = between, `shema_verse.engaged` = between

Rows: `p_ritva_begun` (yesh in `parent_begun`, per own words, maskana) [where begun is begun]; `p_ritva_night` (yesh in `agents_night`, per own words, maskana) [where both is cannot]; `p_ritva_rest` (ein in `finder_at_rest`, per own words, maskana) [where both is trouble/easily]; `p_ritva_rule` (yesh in `shema_verse`, per own words, maskana) [plain-text condition, not read: 'Only where doing the other would hinder the first.']; `p_ritva_trouble_kid` (yesh in `both_trouble`, per own words, maskana) [plain-text condition, not read: 'Once he has begun the first.'].

Sources: Ritva on Kiddushin 32a:2; Ritva on Sukkah 26a:1; Ritva on Sukkah 25a:1; Ritva on Sukkah 25b:8.

### Rosh (R. Asher b. Yechiel), plain reading

Frame `rosh/plain`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `both`, `engaged`.
Under those features: fits if filled: `finder_tending.both` = cannot, `party_shema.both` = easily.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (2 values): `finder_tending.both` = cannot, `party_shema.both` = easily
- {work, engaged}: fits if filled (2 values): `both_trouble.engaged` = keeping, `party_shema.work` = calm
- {engaged, begun}: fits if filled (2 values): `both_trouble.engaged` = keeping, `party_shema.begun` = together

Rows: `p_rosh_finder` (yesh in `finder_tending`, per own words, maskana) [plain-text condition, not read: 'While he brings it home or tends to its needs.']; `p_rosh_night` (yesh in `agents_night`, per own words, maskana) [where both is cannot]; `p_rosh_party` (ein in `party_shema`, per own words, maskana) [plain-text condition, not read: 'The party are not called busy with commandments.']; `p_rosh_rest` (ein in `finder_at_rest`, per own words, maskana) [where engaged is keeping]; `p_rosh_trouble` (ein in `both_trouble`, per own words, maskana) [where both is trouble/easily].

Sources: Rosh on Bava Kamma 6:4:1; Rosh on Sukkah 2:5:1; Rosh on Sukkah 2:7:1.

### Rosh (R. Asher b. Yechiel), as Beit Yosef (R. Yosef Karo) reads it

Frame `rosh/beit_yosef`. 6 rows count, 9 clashing pairs. Features named in its rows' conditions: `both`, `engaged`.
Under those features: fits if filled: `finder_tending.both` = cannot, `party_shema.both` = easily.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (2 values): `finder_tending.both` = cannot, `party_shema.both` = easily
- {work, engaged}: fits if filled (2 values): `both_trouble.engaged` = keeping, `party_shema.work` = calm
- {engaged, begun}: fits if filled (3 values): `both_trouble.engaged` = keeping, `guard_alone.begun` = begun, `party_shema.begun` = together

Rows: `p_rosh_finder` (yesh in `finder_tending`, per own words, maskana) [plain-text condition, not read: 'While he brings it home or tends to its needs.']; `p_rosh_guard` (yesh in `guard_alone`, per Beit Yosef (R. Yosef Karo), maskana) [where both is cannot]; `p_rosh_night` (yesh in `agents_night`, per own words, maskana) [where both is cannot]; `p_rosh_party` (ein in `party_shema`, per own words, maskana) [plain-text condition, not read: 'The party are not called busy with commandments.']; `p_rosh_rest` (ein in `finder_at_rest`, per own words, maskana) [where engaged is keeping]; `p_rosh_trouble` (ein in `both_trouble`, per own words, maskana) [where both is trouble/easily].

Sources: Rosh on Bava Kamma 6:4:1; Beit Yosef, Orach Chayim 71:5:1; Rosh on Sukkah 2:5:1; Rosh on Sukkah 2:7:1.

### Rosh (R. Asher b. Yechiel), as Taz (Turei Zahav, R. David HaLevi Segal) reads it

Frame `rosh/turei_zahav`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `both`, `engaged`.
Under those features: fits if filled: `finder_tending.both` = cannot, `party_shema.both` = easily, `party_sukkah.both` = easily.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (3 values): `finder_tending.both` = cannot, `party_shema.both` = easily, `party_sukkah.both` = easily
- {work, engaged}: fits if filled (3 values): `both_trouble.engaged` = keeping, `party_shema.work` = calm, `party_sukkah.work` = calm
- {engaged, begun}: fits if filled (3 values): `both_trouble.engaged` = keeping, `party_shema.begun` = together, `party_sukkah.begun` = together

Rows: `p_rosh_finder` (yesh in `finder_tending`, per own words, maskana) [plain-text condition, not read: 'While he brings it home or tends to its needs.']; `p_rosh_night` (yesh in `agents_night`, per own words, maskana) [where both is cannot]; `p_rosh_party` (ein in `party_shema`, per own words, maskana) [plain-text condition, not read: 'The party are not called busy with commandments.']; `p_rosh_party_sukkah` (ein in `party_sukkah`, per Taz (Turei Zahav, R. David HaLevi Segal), maskana) [plain-text condition, not read: 'The bridegroom, where he can easily do both. His friends in any case, since they are not so busy with a commandment.']; `p_rosh_rest` (ein in `finder_at_rest`, per own words, maskana) [where engaged is keeping]; `p_rosh_trouble` (ein in `both_trouble`, per own words, maskana) [where both is trouble/easily].

Sources: Rosh on Bava Kamma 6:4:1; Rosh on Sukkah 2:5:1; Rosh on Sukkah 2:7:1; Turei Zahav on Shulchan Arukh, Orach Chayim 640:9.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 3 rows count, 3 clashing pairs. Features named in its rows' conditions: `both`, `work`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (1 value): `groom_virgin.both` = cannot

Rows: `p_sa_groom` (yesh in `groom_virgin`, per own words, maskana) [plain-text condition, not read: 'In early times. Now that no one reads with full attention, he reads too.']; `p_sa_marriage` (yesh in `study_marriage`, per own words, maskana) *(model-inferred)*; `p_sa_two` (split in `two_take_turns`, per own words, maskana) [yesh where both is cannot, work is deed; ein where both is easily, work is deed].

Sources: Shulchan Arukh, Orach Chayim 70:3; Shulchan Arukh, Even HaEzer 1:3; Shulchan Arukh, Orach Chayim 71:4; Shulchan Arukh, Orach Chayim 71:6; Shulchan Arukh, Yoreh De'ah 365:1.

### Shulchan Arukh (R. Yosef Karo), as Beit Yosef (R. Yosef Karo) reads it

Frame `shulchan_arukh/beit_yosef`. 3 rows count, 3 clashing pairs. Features named in its rows' conditions: `both`, `work`.
Under those features: fits as recorded.
Plain-text splits it cannot place: `p_sa_scribes`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (1 value): `groom_virgin.both` = cannot

Rows: `p_sa_groom` (yesh in `groom_virgin`, per own words, maskana) [plain-text condition, not read: 'In early times. Now that no one reads with full attention, he reads too.']; `p_sa_marriage` (yesh in `study_marriage`, per own words, maskana) *(model-inferred)*; `p_sa_two` (split in `two_take_turns`, per own words, maskana) [yesh where both is cannot, work is deed; ein where both is easily, work is deed].

Sources: Shulchan Arukh, Orach Chayim 70:3; Shulchan Arukh, Even HaEzer 1:3; Shulchan Arukh, Orach Chayim 71:4; Shulchan Arukh, Orach Chayim 71:6; Shulchan Arukh, Yoreh De'ah 365:1.

### Shulchan Arukh (R. Yosef Karo), as Magen Avraham (R. Avraham Gombiner) reads it

Frame `shulchan_arukh/magen_avraham`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `both`, `work`.
Under those features: fits if filled: `party_sukkah.both` = cannot.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (2 values): `groom_virgin.both` = cannot, `party_sukkah.both` = cannot

Rows: `p_sa_groom` (yesh in `groom_virgin`, per own words, maskana) [plain-text condition, not read: 'In early times. Now that no one reads with full attention, he reads too.']; `p_sa_marriage` (yesh in `study_marriage`, per own words, maskana) *(model-inferred)*; `p_sa_party_sukkah` (yesh in `party_sukkah`, per Magen Avraham (R. Avraham Gombiner), maskana) *(model-inferred)*; `p_sa_two` (split in `two_take_turns`, per own words, maskana) [yesh where both is cannot, work is deed; ein where both is easily, work is deed].

Sources: Shulchan Arukh, Orach Chayim 70:3; Shulchan Arukh, Even HaEzer 1:3; Shulchan Arukh, Orach Chayim 640:6; Magen Avraham 640:13; Shulchan Arukh, Orach Chayim 71:4; Shulchan Arukh, Orach Chayim 71:6; Shulchan Arukh, Yoreh De'ah 365:1.

### Shulchan Arukh (R. Yosef Karo), as Mishnah Berurah (R. Yisrael Meir Kagan) reads it

Frame `shulchan_arukh/mishnah_berurah`. 8 rows count, 14 clashing pairs. Features named in its rows' conditions: `both`, `work`.
Under those features: fits if filled: `agents_night.both` = cannot, `bearers.both` = cannot, `digger_alone.both` = cannot, `public_needs.both` = cannot.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (6 values): `agents_night.both` = cannot, `bearers.both` = cannot, `digger_alone.both` = cannot, `escorts.both` = easily, `groom_virgin.both` = cannot, `public_needs.both` = cannot

Rows: `p_sa_bearers` (yesh in `bearers`, per Mishnah Berurah (R. Yisrael Meir Kagan), maskana); `p_sa_digger` (yesh in `digger_alone`, per Mishnah Berurah (R. Yisrael Meir Kagan), maskana); `p_sa_escorts` (ein in `escorts`, per Mishnah Berurah (R. Yisrael Meir Kagan), maskana) [where work is calm]; `p_sa_groom` (yesh in `groom_virgin`, per own words, maskana) [plain-text condition, not read: 'In early times. Now that no one reads with full attention, he reads too.']; `p_sa_marriage` (yesh in `study_marriage`, per own words, maskana) *(model-inferred)*; `p_sa_night` (yesh in `agents_night`, per Mishnah Berurah (R. Yisrael Meir Kagan), maskana); `p_sa_public` (yesh in `public_needs`, per Mishnah Berurah (R. Yisrael Meir Kagan), maskana) [plain-text condition, not read: 'Where no one else will see to it, even if it is only to save their money.']; `p_sa_two` (split in `two_take_turns`, per own words, maskana) [yesh where both is cannot, work is deed; ein where both is easily, work is deed].

Sources: Shulchan Arukh, Orach Chayim 72:1; Mishnah Berurah 72:2; Shulchan Arukh, Orach Chayim 71:5; Mishnah Berurah 71:13; Mishnah Berurah 72:3; Shulchan Arukh, Orach Chayim 70:3; Shulchan Arukh, Even HaEzer 1:3; Shulchan Arukh, Orach Chayim 640:7; Mishnah Berurah 640:37; Shulchan Arukh, Orach Chayim 70:4; Mishnah Berurah 70:16; Shulchan Arukh, Orach Chayim 71:4; Shulchan Arukh, Orach Chayim 71:6; Shulchan Arukh, Yoreh De'ah 365:1.

### Shulchan Arukh (R. Yosef Karo), as Shach (R. Shabtai HaKohen) reads it

Frame `shulchan_arukh/siftei_kohen`. 5 rows count, 5 clashing pairs. Features named in its rows' conditions: `both`, `work`.
Under those features: fits if filled: `guard_alone.both` = cannot, `lender_pledge.both` = cannot.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (3 values): `groom_virgin.both` = cannot, `guard_alone.both` = cannot, `lender_pledge.both` = cannot

Rows: `p_sa_groom` (yesh in `groom_virgin`, per own words, maskana) [plain-text condition, not read: 'In early times. Now that no one reads with full attention, he reads too.']; `p_sa_guard` (yesh in `guard_alone`, per Shach (R. Shabtai HaKohen), maskana); `p_sa_marriage` (yesh in `study_marriage`, per own words, maskana) *(model-inferred)*; `p_sa_pledge` (yesh in `lender_pledge`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'At the time of the loan.']; `p_sa_two` (split in `two_take_turns`, per own words, maskana) [yesh where both is cannot, work is deed; ein where both is easily, work is deed].

Sources: Shulchan Arukh, Orach Chayim 70:3; Shulchan Arukh, Yoreh De'ah 341:6; Shulchan Arukh, Orach Chayim 71:3; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 341:18:1; Shulchan Arukh, Even HaEzer 1:3; Shulchan Arukh, Choshen Mishpat 72:2; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 72:10:1; Shulchan Arukh, Orach Chayim 71:4; Shulchan Arukh, Orach Chayim 71:6; Shulchan Arukh, Yoreh De'ah 365:1.

### Shulchan Arukh (R. Yosef Karo), as Sma (Me'irat Einayim) reads it

Frame `shulchan_arukh/sma`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `both`, `work`.
Under those features: fits if filled: `finder_tending.both` = cannot.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits if filled (2 values): `finder_tending.both` = cannot, `groom_virgin.both` = cannot

Rows: `p_sa_finder` (yesh in `finder_tending`, per Sma (Me'irat Einayim), maskana) [plain-text condition, not read: 'While he is tending the object.']; `p_sa_groom` (yesh in `groom_virgin`, per own words, maskana) [plain-text condition, not read: 'In early times. Now that no one reads with full attention, he reads too.']; `p_sa_marriage` (yesh in `study_marriage`, per own words, maskana) *(model-inferred)*; `p_sa_two` (split in `two_take_turns`, per own words, maskana) [yesh where both is cannot, work is deed; ein where both is easily, work is deed].

Sources: Shulchan Arukh, Choshen Mishpat 267:16; Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 267:16; Shulchan Arukh, Orach Chayim 70:3; Shulchan Arukh, Even HaEzer 1:3; Shulchan Arukh, Orach Chayim 71:4; Shulchan Arukh, Orach Chayim 71:6; Shulchan Arukh, Yoreh De'ah 365:1.

### Tosafot, plain reading

Frame `tosafot/plain`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `both`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits as recorded
- {engaged}: fits if filled (1 value): `both_trouble.engaged` = keeping

Rows: `p_tos_finder` (yesh in `finder_tending`, per own words, maskana) [where both is cannot]; `p_tos_night` (yesh in `agents_night`, per own words, maskana) [where both is cannot]; `p_tos_rest` (ein in `finder_at_rest`, per own words, maskana) [where both is trouble/easily]; `p_tos_trouble` (ein in `both_trouble`, per own words, maskana) [where both is trouble/easily].

Sources: Tosafot on Bava Kamma 56b:10:1; Tosafot on Sukkah 25a:4:1.

### Tosafot, as Beit Yosef (R. Yosef Karo) reads it

Frame `tosafot/beit_yosef`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `both`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {both}: fits as recorded
- {engaged}: fits if filled (1 value): `both_trouble.engaged` = keeping

Rows: `p_tos_finder` (yesh in `finder_tending`, per own words, maskana) [where both is cannot]; `p_tos_guard` (yesh in `guard_alone`, per Beit Yosef (R. Yosef Karo), maskana) [where both is cannot]; `p_tos_night` (yesh in `agents_night`, per own words, maskana) [where both is cannot]; `p_tos_rest` (ein in `finder_at_rest`, per own words, maskana) [where both is trouble/easily]; `p_tos_trouble` (ein in `both_trouble`, per own words, maskana) [where both is trouble/easily].

Sources: Tosafot on Bava Kamma 56b:10:1; Beit Yosef, Orach Chayim 71:5:1; Tosafot on Sukkah 25a:4:1.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `digger_alone.both` | cannot | 8 | `baraita_berakhot_14b/rashi`, `mishnah_berurah/plain`, `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `ran/plain`, `shulchan_arukh/mishnah_berurah`, `l_digger_clauses` |
| `groom_virgin.both` | cannot | 8 | `rambam/plain`, `rambam/kesef_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/beit_yosef`, `shulchan_arukh/magen_avraham`, `shulchan_arukh/mishnah_berurah`, `shulchan_arukh/siftei_kohen`, `shulchan_arukh/sma` |
| `finder_tending.both` | cannot | 7 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rosh/plain`, `rosh/beit_yosef`, `rosh/turei_zahav`, `shulchan_arukh/sma` |
| `guard_alone.both` | cannot | 6 | `baraita_berakhot_18a/rashi`, `mishnah_berurah/plain`, `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `shulchan_arukh/siftei_kohen` |
| `bearers.both` | cannot | 3 | `rambam/plain`, `rambam/kesef_mishneh`, `shulchan_arukh/mishnah_berurah` |
| `parent_begun.both` | cannot | 3 | `ran/plain`, `rema/plain`, `ritva/plain #p_ritva_trouble` |
| `party_shema.both` | easily | 3 | `rosh/plain`, `rosh/beit_yosef`, `rosh/turei_zahav` |
| `shema_verse.both` | cannot | 3 | `rambam/plain`, `rambam/kesef_mishneh`, `ritva/plain #p_ritva_trouble` |
| `shema_verse.engaged` | between | 3 | `meiri/plain`, `rambam/maggid_mishneh`, `ritva/plain #p_ritva_trouble_kid` |
| `groom_widow.both` | easily | 2 | `rambam/plain`, `rambam/kesef_mishneh` |
| `public_needs.both` | cannot | 2 | `rambam/kesef_mishneh`, `shulchan_arukh/mishnah_berurah` |
| `scribes.both` | cannot | 2 | `magen_avraham/plain`, `mishnah_berurah/plain` |
| `agents_night.both` | cannot | 1 | `shulchan_arukh/mishnah_berurah` |
| `both_trouble.engaged` | between | 1 | `ritva/plain #p_ritva_trouble_kid` |
| `both_trouble.engaged` | keeping | 1 | `meiri/plain` |
| `escorts.both` | easily | 1 | `shulchan_arukh/mishnah_berurah` |
| `groom_virgin.begun` | begun | 1 | `rambam/magen_avraham` |
| `groom_widow.begun` | together | 1 | `rambam/magen_avraham` |
| `groom_widow.engaged` | keeping | 1 | `rambam/maggid_mishneh` |
| `guard_alone.begun` | begun | 1 | `rambam/magen_avraham` |
| `lender_pledge.both` | cannot | 1 | `shulchan_arukh/siftei_kohen` |
| `own_dead.both` | cannot | 1 | `rambam/kesef_mishneh` |
| `paid_work.both` | cannot | 1 | `mishnah_berurah/plain` |
| `party_shema.both` | cannot | 1 | `magen_avraham/plain` |
| `party_sukkah.both` | cannot | 1 | `shulchan_arukh/magen_avraham` |
| `party_sukkah.both` | easily | 1 | `rosh/turei_zahav` |
| `party_sukkah.work` | calm | 1 | `rav/ran` |
| `priests_service.both` | cannot | 1 | `rambam/kesef_mishneh` |
| `shema_verse.begun` | begun | 1 | `rambam/magen_avraham` |
| `study_marriage.begun` | begun | 1 | `rambam/magen_avraham` |
| `two_take_turns.begun` | together | 1 | `rambam/magen_avraham` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_akiva_pledge_finder` (yesh in `lender_pledge`, per Rashi, rejected) in `r_akiva/rashi` (the reading names no feature, so tested on the whole schema: `both`, `work`, `engaged`, `begun`): fits with the other rows of that reading. Sources: Bava Metzia 82a:9; Rashi on Bava Metzia 82a:9:1.
- `p_gem_agents_obj` (ein in `agents_walking`, per own words, rejected) [plain-text condition, not read: 'The verse 'as you go on the way' speaks of any way, even to a commandment.'] in `gemara_sukkah_25a/plain` (tested on the features that reading names: `work`): conflicts with that reading whatever the unknown values: `p_gem_agents_obj` (ein) against `p_gem_men` (yesh). Sources: Sukkah 25a:7; Sukkah 25b:3.
- `p_gem_own_obj` (yesh in `own_trouble`, per own words, rejected) in `gemara_sukkah_25a/plain` (tested on the features that reading names: `work`): fits with the other rows of that reading. Sources: Sukkah 25a:9.
- `p_gem_party_obj` (ein in `party_sukkah`, per Ran (R. Nissim of Gerona), rejected) [where both is easily] in `gemara_sukkah_25a/ran` (tested on the features that reading names: `both`, `work`): conflicts with that reading unless unknown values are filled: `party_sukkah.work` = calm. Sources: Sukkah 25b:7; Ran on Sukkah 11a:7.
- `p_gem_widow_obj` (yesh in `groom_widow`, per own words, rejected) in `gemara_sukkah_25a/plain` (tested on the features that reading names: `work`): fits with the other rows of that reading. Sources: Sukkah 25a:8.
- `p_mishna_guard_obj` (ein in `guard_alone`, per the Gemara, rejected) [plain-text condition, not read: 'He only watches over the dead, who is not his own.'] in `mishna_berakhot_17b/plain` (the reading names no feature, so tested on the whole schema: `both`, `work`, `engaged`, `begun`): fits with the other rows of that reading. Sources: Berakhot 18a:4.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'A commandment that others cannot do, such as a sukkah or a lulav.': `p_tos_study`.
- 'A commandment that others cannot do.': `p_gem_study`, `p_rambam_study`, `p_sa_study`.
- 'A light commandment now at hand need not wait for a weighty one still to come.': `p_rashi_men`.
- 'A scribe, even one who began only for the pay: the writing itself is a commandment. Trade is not, so there the aim decides.': `p_mb_paid_scribe`.
- 'All whom the bier needs, before it or behind it.': `p_mishna_bearers`, `p_rambam_bearers`.
- 'As long as he is busy guarding it.': `p_rambam_finder`.
- 'At the time of the loan.': `p_sa_pledge`.
- 'At the time of the loan. For that coin he is a paid guard as long as the pledge is with him.': `p_shach_pledge`.
- 'Dealers who buy in order to supply those in need.': `p_rashi_dealer`.
- 'Even a light commandment exempts from a weighty one, wherever the second would cost something of the first.': `p_meiri_rule`.
- 'Even from a commandment that carries karet, and even once the time of the other has come.': `p_gem_men`.
- 'Even from those that he could do while he stands before the dead.': `p_mishna_dead_rashba`.
- 'Even to save their money, where no one else will see to it.': `p_rambam_public`.
- 'Even where he also means his own benefit.': `p_akiva_paid`.
- 'Even while he rests a little, since the rest gives him strength to dig again.': `p_mb_digger`.
- 'Even while he rests between blows.': `p_ran_digger`.
- 'Even with a sukkah in the same courtyard, since the joy is only under the canopy.': `p_rav_party_ran`.
- 'Exempt from tefillin all day, but not at the time of the Shema and prayer.': `p_sa_scribes`.
- 'Exempt, even if he profits, when his main aim is to supply those in need; obliged when his main aim is only profit.': `p_mb_dealer`.
- 'For prayer, so long as the bridegroom dines with them.': `p_ma_party`.
- 'For prayer.': `p_rashi_party`.
- 'For the trouble of a commandment. On his way to the wedding he is already exempt by the first verse.': `p_rashba_groom`.
- 'He began before the time came. Once it has come he may still write for a buyer who cannot wait, if he reckons that he will have time left to read.': `p_mb_scribes`.
- 'He can do both: he eats in the sukkah and rejoices under the canopy.': `p_zeira_party`.
- 'He lends for his own benefit, to use the pledge, so it is no commandment.': `p_eliezer_pledge`.
- 'He means both equally, the commandment and his own gain.': `p_mb_both_aims`.
- 'He only watches over the dead, who is not his own.': `p_mishna_guard_obj`.
- 'His mind is taken up with the commandment and he is hurrying to it.': `p_rambam_rule`.
- 'In early times. Now that no one reads with full attention, he reads too.': `p_sa_groom`.
- 'Not busy with a commandment when his main aim is profit. Busy with one when he takes pay only for his lost time, or when his main aim is the commandment.': `p_ma_dealer`.
- 'On a ship they need not even take turns: they may leave the dead in one corner and pray together in another.': `p_azzai_two`.
- 'On his way to marry her he is exempt, as one busy with a commandment; after the wedding he is not, since he is not troubled.': `p_rashba_widow`.
- 'On his way to the wedding or at it he is exempt, as one busy with a commandment; once he has married her he is not.': `p_meiri_widow`.
- 'On whether he may be strict and read: he may not where no one else can see to the burial. If another sees to it he may, as he has no trouble.': `p_y_dead_load`.
- 'Once he has begun the first.': `p_ritva_trouble_kid`.
- 'One whose Torah is not his only craft.': `p_rambam_shema_us`.
- 'Only at the time of the loan. Still he is a paid guard until he returns the pledge, as one who was paid at the start.': `p_rashba_pledge`.
- 'Only the first verse needs full attention, and he can easily settle his mind for it.': `p_tk_rosh`.
- 'Only where doing the other would hinder the first.': `p_ritva_rule`.
- 'Only where the commandment also troubles his mind.': `p_hai_agents`.
- 'People like us, whose Torah is not their craft.': `p_yochanan_shema`, `p_sa_shema`.
- 'The bridegroom, where he can easily do both. His friends in any case, since they are not so busy with a commandment.': `p_rosh_party_sukkah`.
- 'The object is safe. An animal, which needs constant guarding, is different.': `p_meiri_rest`.
- 'The party are not called busy with commandments, so they read the Shema.': `p_shila_rosh`.
- 'The party are not called busy with commandments.': `p_rosh_party`.
- 'The party can put their minds to the Shema. He accepts the rule, and agrees that they are exempt from the rest.': `p_shila_tos`.
- 'The verse 'as you go on the way' speaks of any way, even to a commandment.': `p_gem_agents_obj`.
- 'They stop for the Shema and not for prayer, which is only rabbinic.': `p_tk_scribes_y`.
- 'Those behind the bier, even if it needs them: they have already done their duty to the dead.': `p_mishna_bearers_printed`.
- 'To make a sukkah and a lulav.': `p_rashbi_study`.
- 'Until he comes to her; or, if he has not, until the end of Shabbat, by which time his mind is calm.': `p_rambam_groom`.
- 'Where no one else will see to it, even if it is only to save their money.': `p_sa_public`.
- 'While he brings it home or tends to its needs.': `p_rosh_finder`.
- 'While he is tending the object.': `p_sma_finder`, `p_sa_finder`.
- 'While he tends it or guards it.': `p_meiri_finder`.
- `l_chananya_scribes` (no feature parts it). Recorded answer: The Yerushalmi speaks of where he can do both, the Bavli of where he cannot. By his next comment (38:10), trouble is enough to exempt. The Beit Yosef does not settle them. From the Yerushalmi he suggests that the Bavli's baraita is one Tanna's view, with the Sages against it, and that this may be why the Rambam left it out.
