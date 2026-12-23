# Logic check for מצוות צריכות כוונה (`kavana`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `question`, what the ruling answers (latzet: does he fulfil it himself? (לצאת); motzi: must the one who blows or reads intend to discharge the hearer? (משמיע); laavor: does he transgress 'do not add'? (לעבור)), `act`, what the commandment is done with (eating: eating (אכילה); hearing: blowing, or hearing a blast, a reading or a blessing (שמיעה); words: saying or reading it himself (קריאה, אמירה); object: wearing, dwelling in or applying a thing (tefillin, sukkah, blood)), `level`, level of law (torah: Torah law; rabbinic: rabbinic law), `intent`, what he had in mind (the one whose intent is asked about: the hearer, or in the question of discharging, the blower or reader) (other: he means the act, but not to fulfil the commandment (or not for this hearer); unaware: he does not know the day or the thing (סבור שהוא חול או שאין זו מצה); against: he means not to fulfil it, or means another thing (מתכוין שלא לצאת)), `time`, in the commandment's time (in: in its time (בזמנו); out: outside its time (שלא בזמנו)).
Rows the text only raises (certainty: possible), left out of every reading: `p_rava_general_ramban`, `p_rava_music_ramban`, `p_baraita_music_bark`, `p_mishna_lettuce_children`, `p_sa_omer_ma`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

None.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_rambam_matza_shofar`** (Rambam (Mishneh Torah); raised by Maggid Mishneh (R. Vidal of Tolosa); outcome answered): `p_rambam_matza` (ein in `forced_matza`, per own words, maskana) vs `p_rambam_hearer_self` (yesh in `hearer_no_intent`, per own words, maskana). The map records an answer. Features: recorded case values part the two ends on `act`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_rambam_matza`, {act} fits as recorded. In the whole reading of `p_rambam_hearer_self`, {act} fits as recorded. Recorded answer: For the shofar the Rambam follows R. Zeira; for matza the Gemara shows no one who disagrees, and the eater enjoys it. The Maggid Mishneh suggests something close, that with the shofar there is no act but hearing, but is not satisfied and doubts the text. The Kesef Mishneh sets the question beside the Ran's answer. Sources: Maggid Mishneh on Mishneh Torah, Shofar, Sukkah and Lulav 2:4:2; Mishneh Torah, Leavened and Unleavened Bread 6:3; Mishneh Torah, Shofar, Sukkah and Lulav 2:4.
- **`l_rava_music_sukkah`** (Rava; raised by Abaye; outcome answered): `p_rava_music` (ein in `shofar_music`, per own words, maskana) vs `p_rava_sukkah` (yesh in `sukkah_eighth`, per own words, maskana) [where question is laavor, time is out]. The map records an answer. Features: recorded case values part the two ends on `question`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rava_music`, {question} fits as recorded. In the whole reading of `p_rava_sukkah`, {question} does not fit. Recorded answer: Rava's last answer. His first was that one does not transgress outside the commandment's time (28b:9). Sources: Rosh Hashanah 28b:8; Rosh Hashanah 28a:17; Rosh Hashanah 28b:24.
- **`l_sa_general_matza`** (Shulchan Arukh (R. Yosef Karo); raised by Vilna Gaon (Be'ur HaGra); outcome answered): `p_sa_general` (yesh in `any_mitzva`, per own words, maskana) vs `p_sa_matza` (ein in `forced_matza`, per own words, maskana) [plain-text condition, not read: 'he knows that it is Pesach night and that he is obliged to eat matza']. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `any_mitzva.act` = hearing (not recorded; other unrecorded values may also part them). Recorded answer: We do not follow Rava, who carries the ruling on matza over to the shofar, but the view the Gemara had raised first, that with matza 'he did eat'. Sources: Beur HaGra on Shulchan Arukh, Orach Chayim 475:4:1; Shulchan Arukh, Orach Chayim 60:4; Shulchan Arukh, Orach Chayim 475:4.
- **`l_sa_general_omer`** (Shulchan Arukh (R. Yosef Karo); raised by Magen Avraham (R. Avraham Gombiner); outcome answered): `p_sa_general` (yesh in `any_mitzva`, per own words, maskana) vs `p_sa_omer_gra` (ein in `omer_told`, per Vilna Gaon (Be'ur HaGra), contested). A reader's own row replaces one end (`p_sa_general_ma`). Features: the recorded values do not part the ends. The smallest fill found that would: `any_mitzva.act` = eating (not recorded; other unrecorded values may also part them). Recorded answer: Offered as a 'perhaps', and by another reading of the se'if (p_sa_omer_ma): he has not fulfilled it, but he may not bless again, since some say that commandments do not need intent. On the Gra's own reading, that the se'if follows those who do not require intent, the clash stands. Sources: Magen Avraham 489:8; Magen Avraham 489:10; Shulchan Arukh, Orach Chayim 60:4; Beur HaGra on Shulchan Arukh, Orach Chayim 489:4:1; Shulchan Arukh, Orach Chayim 489:4.

## 3. Readings with clashing rows

14 readings with rows whose stances clash; 39 hold one stance throughout (or have one row).

### Rabban Gamliel, plain reading, within: They dispute intent to transgress (Eruvin 96a:1)

Frame `rabban_gamliel/plain [They dispute intent to transgress (Eruvin 96a:1)]`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded

Rows: `p_rg_add` (yesh in `tefillin_add_in_time`, per the Gemara, contested) [where question is laavor]; `p_rg_fulfil_add` (ein in `tefillin_two_pairs`, per the Gemara, contested).

Sources: Eruvin 96a:1.

### Rabban Gamliel, as Rashi reads it, with the rows of They dispute intent to transgress (Eruvin 96a:1), paired by the checker

Frame `rabban_gamliel/rashi [They dispute intent to transgress (Eruvin 96a:1)]`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded

Rows: `p_rg_add` (yesh in `tefillin_add_in_time`, per the Gemara, contested) [where question is laavor]; `p_rg_fulfil_add` (ein in `tefillin_two_pairs`, per the Gemara, contested).

Sources: Eruvin 96a:1.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `question`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits as recorded
- {time}: fits if filled (5 values): `blessing_heard.time` = out, `hearer_and_blower.time` = out, `hearer_no_intent.time` = out, `megilla_writing.time` = out, `passerby_shofar.time` = out

Rows: `p_rambam_blessing` (yesh in `blessing_heard`, per own words, maskana) *(model-inferred)*; `p_rambam_hearer` (yesh in `hearer_and_blower`, per own words, maskana) [where question is motzi]; `p_rambam_hearer_self` (yesh in `hearer_no_intent`, per own words, maskana); `p_rambam_matza` (ein in `forced_matza`, per own words, maskana); `p_rambam_megilla` (yesh in `megilla_writing`, per own words, maskana); `p_rambam_passerby` (yesh in `passerby_shofar`, per own words, maskana).

Sources: Mishneh Torah, Blessings 1:11; Mishneh Torah, Shofar, Sukkah and Lulav 2:4; Mishneh Torah, Leavened and Unleavened Bread 6:3; Mishneh Torah, Scroll of Esther and Hanukkah 2:5; Mishneh Torah, Scroll of Esther and Hanukkah 2:6; Mishneh Torah, Shofar, Sukkah and Lulav 2:5.

### Rambam (Mishneh Torah), as Beit Yosef (R. Yosef Karo) reads it

Frame `rambam/beit_yosef`. 7 rows count, 6 clashing pairs. Features named in its rows' conditions: `question`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits if filled (1 value): `any_mitzva.act` = hearing
- {time}: fits if filled (6 values): `any_mitzva.time` = out, `blessing_heard.time` = out, `hearer_and_blower.time` = out, `hearer_no_intent.time` = out, `megilla_writing.time` = out, `passerby_shofar.time` = out

Rows: `p_rambam_blessing` (yesh in `blessing_heard`, per own words, maskana) *(model-inferred)*; `p_rambam_general` (yesh in `any_mitzva`, per Beit Yosef (R. Yosef Karo), maskana); `p_rambam_hearer` (yesh in `hearer_and_blower`, per own words, maskana) [where question is motzi]; `p_rambam_hearer_self` (yesh in `hearer_no_intent`, per own words, maskana); `p_rambam_matza` (ein in `forced_matza`, per own words, maskana); `p_rambam_megilla` (yesh in `megilla_writing`, per own words, maskana); `p_rambam_passerby` (yesh in `passerby_shofar`, per own words, maskana).

Sources: Mishneh Torah, Blessings 1:11; Beit Yosef, Orach Chayim 589:9:1; Mishneh Torah, Shofar, Sukkah and Lulav 2:4; Mishneh Torah, Leavened and Unleavened Bread 6:3; Mishneh Torah, Scroll of Esther and Hanukkah 2:5; Mishneh Torah, Scroll of Esther and Hanukkah 2:6; Mishneh Torah, Shofar, Sukkah and Lulav 2:5.

### Rambam (Mishneh Torah), as Kesef Mishneh (R. Yosef Karo) reads it

Frame `rambam/kesef_mishneh`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `question`.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_rambam_shema`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits as recorded
- {time}: fits if filled (5 values): `blessing_heard.time` = out, `hearer_and_blower.time` = out, `hearer_no_intent.time` = out, `megilla_writing.time` = out, `passerby_shofar.time` = out

Rows: `p_rambam_blessing` (yesh in `blessing_heard`, per own words, maskana) *(model-inferred)*; `p_rambam_hearer` (yesh in `hearer_and_blower`, per own words, maskana) [where question is motzi]; `p_rambam_hearer_self` (yesh in `hearer_no_intent`, per own words, maskana); `p_rambam_matza` (ein in `forced_matza`, per own words, maskana); `p_rambam_megilla` (yesh in `megilla_writing`, per own words, maskana); `p_rambam_passerby` (yesh in `passerby_shofar`, per own words, maskana).

Sources: Mishneh Torah, Blessings 1:11; Mishneh Torah, Shofar, Sukkah and Lulav 2:4; Mishneh Torah, Leavened and Unleavened Bread 6:3; Mishneh Torah, Scroll of Esther and Hanukkah 2:5; Mishneh Torah, Scroll of Esther and Hanukkah 2:6; Mishneh Torah, Shofar, Sukkah and Lulav 2:5.

### Rambam (Mishneh Torah), as Maggid Mishneh (R. Vidal of Tolosa) reads it

Frame `rambam/maggid_mishneh`. 7 rows count, 6 clashing pairs. Features named in its rows' conditions: `question`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits as recorded
- {time}: fits if filled (6 values): `blessing_heard.time` = out, `hearer_and_blower.time` = out, `hearer_no_intent.time` = out, `megilla_writing.time` = out, `passerby_shofar.time` = out, `shofar_practice.time` = out

Rows: `p_rambam_blessing` (yesh in `blessing_heard`, per own words, maskana) *(model-inferred)*; `p_rambam_hearer` (yesh in `hearer_and_blower`, per own words, maskana) [where question is motzi]; `p_rambam_hearer_self` (yesh in `hearer_no_intent`, per own words, maskana); `p_rambam_matza` (ein in `forced_matza`, per own words, maskana); `p_rambam_megilla` (yesh in `megilla_writing`, per own words, maskana); `p_rambam_passerby` (yesh in `passerby_shofar`, per own words, maskana); `p_rambam_practice` (yesh in `shofar_practice`, per Maggid Mishneh (R. Vidal of Tolosa), maskana).

Sources: Mishneh Torah, Blessings 1:11; Mishneh Torah, Shofar, Sukkah and Lulav 2:4; Mishneh Torah, Leavened and Unleavened Bread 6:3; Mishneh Torah, Scroll of Esther and Hanukkah 2:5; Mishneh Torah, Scroll of Esther and Hanukkah 2:6; Mishneh Torah, Shofar, Sukkah and Lulav 2:5; Maggid Mishneh on Mishneh Torah, Shofar, Sukkah and Lulav 2:4:1.

### Rambam (Mishneh Torah), as Ran (R. Nissim of Gerona) reads it

Frame `rambam/ran`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `question`, `act`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits as recorded
- {time}: fits if filled (5 values): `blessing_heard.time` = out, `hearer_and_blower.time` = out, `hearer_no_intent.time` = out, `megilla_writing.time` = out, `passerby_shofar.time` = out

Rows: `p_rambam_blessing` (yesh in `blessing_heard`, per own words, maskana) *(model-inferred)*; `p_rambam_hearer` (yesh in `hearer_and_blower`, per own words, maskana) [where question is motzi]; `p_rambam_hearer_self` (yesh in `hearer_no_intent`, per own words, maskana); `p_rambam_matza_ran` (ein in `forced_matza`, per Ran (R. Nissim of Gerona), maskana) [where act is eating]; `p_rambam_megilla` (yesh in `megilla_writing`, per own words, maskana); `p_rambam_passerby` (yesh in `passerby_shofar`, per own words, maskana).

Sources: Mishneh Torah, Blessings 1:11; Mishneh Torah, Shofar, Sukkah and Lulav 2:4; Ran on Rosh Hashanah 7b:5; Mishneh Torah, Scroll of Esther and Hanukkah 2:5; Mishneh Torah, Scroll of Esther and Hanukkah 2:6; Mishneh Torah, Shofar, Sukkah and Lulav 2:5.

### Rava, plain reading, taking the alternative `p_rava_sukkah`

Frame `rava/plain #p_rava_sukkah`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `question`, `time`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {time}: fits if filled (2 values): `any_mitzva.time` = in, `shofar_music.time` = in

Rows: `p_rava_blood` (ein in `blood_added`, per own words, maskana) [where question is laavor, time is in]; `p_rava_general` (ein in `any_mitzva`, per own words, maskana); `p_rava_music` (ein in `shofar_music`, per own words, maskana); `p_rava_sukkah` (yesh in `sukkah_eighth`, per own words, maskana) [where question is laavor, time is out].

Sources: Rosh Hashanah 28b:24; Rosh Hashanah 28b:1; Rosh Hashanah 28a:17.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 9 rows count, 8 clashing pairs. Features named in its rows' conditions: `question`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits if filled (1 value): `any_mitzva.act` = hearing
- {time}: fits if filled (8 values): `any_mitzva.time` = out, `blessing_heard.time` = out, `hearer_and_blower.time` = out, `hearer_no_intent.time` = out, `megilla_heard.time` = out, `megilla_writing.time` = out, `passerby_shofar.time` = out, `shofar_music.time` = out

Rows: `p_sa_blessing` (yesh in `blessing_heard`, per own words, maskana); `p_sa_general` (yesh in `any_mitzva`, per own words, maskana); `p_sa_hearer` (yesh in `hearer_and_blower`, per own words, maskana) [where question is motzi]; `p_sa_hearer_self` (yesh in `hearer_no_intent`, per own words, maskana); `p_sa_matza` (ein in `forced_matza`, per own words, maskana) [plain-text condition, not read: 'he knows that it is Pesach night and that he is obliged to eat matza']; `p_sa_megilla` (yesh in `megilla_writing`, per own words, maskana); `p_sa_megilla_heard` (yesh in `megilla_heard`, per own words, maskana); `p_sa_music` (yesh in `shofar_music`, per own words, maskana); `p_sa_passerby` (yesh in `passerby_shofar`, per own words, maskana).

Sources: Shulchan Arukh, Orach Chayim 213:3; Shulchan Arukh, Orach Chayim 167:13; Shulchan Arukh, Orach Chayim 273:6; Shulchan Arukh, Yoreh De'ah 19:3; Shulchan Arukh, Orach Chayim 60:4; Shulchan Arukh, Orach Chayim 589:8; Shulchan Arukh, Orach Chayim 475:4; Shulchan Arukh, Orach Chayim 690:13; Shulchan Arukh, Orach Chayim 690:14; Shulchan Arukh, Orach Chayim 589:9.

### Shulchan Arukh (R. Yosef Karo), as Vilna Gaon (Be'ur HaGra) reads it

Frame `shulchan_arukh/gra`. 11 rows count, 24 clashing pairs. Features named in its rows' conditions: `question`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act, level}: fits if filled (2 values): `any_mitzva.act` = hearing, `omer_told.level` = torah
- {act, intent}: fits if filled (2 values): `any_mitzva.act` = hearing, `omer_told.intent` = against
- {time}: fits if filled (9 values): `any_mitzva.time` = out, `blessing_heard.time` = out, `hearer_and_blower.time` = out, `hearer_no_intent.time` = out, `megilla_heard.time` = out, `megilla_writing.time` = out, `omer_told.time` = in, `passerby_shofar.time` = out, `shofar_music.time` = out

Rows: `p_sa_blessing` (yesh in `blessing_heard`, per own words, maskana); `p_sa_general` (yesh in `any_mitzva`, per own words, maskana); `p_sa_hearer` (yesh in `hearer_and_blower`, per own words, maskana) [where question is motzi]; `p_sa_hearer_self` (yesh in `hearer_no_intent`, per own words, maskana); `p_sa_matza` (ein in `forced_matza`, per own words, maskana) [plain-text condition, not read: 'he knows that it is Pesach night and that he is obliged to eat matza']; `p_sa_matza_gra` (ein in `forced_matza`, per Vilna Gaon (Be'ur HaGra), maskana) [plain-text condition, not read: 'matza, where 'he did eat', and not the shofar']; `p_sa_megilla` (yesh in `megilla_writing`, per own words, maskana); `p_sa_megilla_heard` (yesh in `megilla_heard`, per own words, maskana); `p_sa_music` (yesh in `shofar_music`, per own words, maskana); `p_sa_omer_gra` (ein in `omer_told`, per Vilna Gaon (Be'ur HaGra), contested); `p_sa_passerby` (yesh in `passerby_shofar`, per own words, maskana).

Sources: Shulchan Arukh, Orach Chayim 213:3; Shulchan Arukh, Orach Chayim 167:13; Shulchan Arukh, Orach Chayim 273:6; Shulchan Arukh, Yoreh De'ah 19:3; Shulchan Arukh, Orach Chayim 60:4; Shulchan Arukh, Orach Chayim 589:8; Shulchan Arukh, Orach Chayim 475:4; Beur HaGra on Shulchan Arukh, Orach Chayim 475:4:1; Shulchan Arukh, Orach Chayim 690:13; Shulchan Arukh, Orach Chayim 690:14; Beur HaGra on Shulchan Arukh, Orach Chayim 489:4:1; Shulchan Arukh, Orach Chayim 489:4; Shulchan Arukh, Orach Chayim 589:9.

### Shulchan Arukh (R. Yosef Karo), as Kesef Mishneh (R. Yosef Karo) reads it

Frame `shulchan_arukh/kesef_mishneh`. 9 rows count, 8 clashing pairs. Features named in its rows' conditions: `question`.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_sa_shema_km`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits if filled (1 value): `any_mitzva.act` = hearing
- {time}: fits if filled (8 values): `any_mitzva.time` = out, `blessing_heard.time` = out, `hearer_and_blower.time` = out, `hearer_no_intent.time` = out, `megilla_heard.time` = out, `megilla_writing.time` = out, `passerby_shofar.time` = out, `shofar_music.time` = out

Rows: `p_sa_blessing` (yesh in `blessing_heard`, per own words, maskana); `p_sa_general` (yesh in `any_mitzva`, per own words, maskana); `p_sa_hearer` (yesh in `hearer_and_blower`, per own words, maskana) [where question is motzi]; `p_sa_hearer_self` (yesh in `hearer_no_intent`, per own words, maskana); `p_sa_matza` (ein in `forced_matza`, per own words, maskana) [plain-text condition, not read: 'he knows that it is Pesach night and that he is obliged to eat matza']; `p_sa_megilla` (yesh in `megilla_writing`, per own words, maskana); `p_sa_megilla_heard` (yesh in `megilla_heard`, per own words, maskana); `p_sa_music` (yesh in `shofar_music`, per own words, maskana); `p_sa_passerby` (yesh in `passerby_shofar`, per own words, maskana).

Sources: Shulchan Arukh, Orach Chayim 213:3; Shulchan Arukh, Orach Chayim 167:13; Shulchan Arukh, Orach Chayim 273:6; Shulchan Arukh, Yoreh De'ah 19:3; Shulchan Arukh, Orach Chayim 60:4; Shulchan Arukh, Orach Chayim 589:8; Shulchan Arukh, Orach Chayim 475:4; Shulchan Arukh, Orach Chayim 690:13; Shulchan Arukh, Orach Chayim 690:14; Shulchan Arukh, Orach Chayim 589:9.

### Shulchan Arukh (R. Yosef Karo), as Magen Avraham (R. Avraham Gombiner) reads it

Frame `shulchan_arukh/magen_avraham`. 10 rows count, 24 clashing pairs. Features named in its rows' conditions: `question`, `act`, `level`.
Under those features: fits if filled: `any_mitzva.act` = object.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act, level}: fits if filled (1 value): `any_mitzva.act` = object
- {level, time}: fits if filled (10 values): `any_mitzva.time` = out, `blessing_heard.level` = torah, `blessing_heard.time` = out, `hearer_and_blower.time` = out, `hearer_no_intent.time` = out, `megilla_heard.time` = in, `megilla_writing.time` = in, `passerby_shofar.level` = torah, `passerby_shofar.time` = out, `shofar_music.time` = out

Rows: `p_sa_blessing` (yesh in `blessing_heard`, per own words, maskana); `p_sa_general_ma` (split in `any_mitzva`, per Magen Avraham (R. Avraham Gombiner), contested) [yesh where level is torah; ein where level is rabbinic]; `p_sa_hearer` (yesh in `hearer_and_blower`, per own words, maskana) [where question is motzi]; `p_sa_hearer_self` (yesh in `hearer_no_intent`, per own words, maskana); `p_sa_matza` (ein in `forced_matza`, per own words, maskana) [plain-text condition, not read: 'he knows that it is Pesach night and that he is obliged to eat matza']; `p_sa_matza_ma` (ein in `forced_matza`, per Magen Avraham (R. Avraham Gombiner), maskana) [where act is eating]; `p_sa_megilla` (yesh in `megilla_writing`, per own words, maskana); `p_sa_megilla_heard` (yesh in `megilla_heard`, per own words, maskana); `p_sa_music` (yesh in `shofar_music`, per own words, maskana); `p_sa_passerby` (yesh in `passerby_shofar`, per own words, maskana).

Sources: Shulchan Arukh, Orach Chayim 213:3; Shulchan Arukh, Orach Chayim 167:13; Shulchan Arukh, Orach Chayim 273:6; Shulchan Arukh, Yoreh De'ah 19:3; Magen Avraham 60:3; Shulchan Arukh, Orach Chayim 60:4; Shulchan Arukh, Orach Chayim 589:8; Shulchan Arukh, Orach Chayim 475:4; Magen Avraham 475:14; Shulchan Arukh, Orach Chayim 690:13; Shulchan Arukh, Orach Chayim 690:14; Shulchan Arukh, Orach Chayim 589:9.

### Shulchan Arukh (R. Yosef Karo), as Taz (Turei Zahav, R. David HaLevi Segal) reads it

Frame `shulchan_arukh/turei_zahav`. 10 rows count, 9 clashing pairs. Features named in its rows' conditions: `question`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits if filled (1 value): `any_mitzva.act` = hearing
- {time}: fits if filled (9 values): `any_mitzva.time` = out, `blessing_heard.time` = out, `hearer_and_blower.time` = out, `hearer_no_intent.time` = out, `megilla_heard.time` = out, `megilla_writing.time` = out, `passerby_shofar.time` = out, `shofar_music.time` = out, `shofar_practice.time` = out

Rows: `p_sa_blessing` (yesh in `blessing_heard`, per own words, maskana); `p_sa_general` (yesh in `any_mitzva`, per own words, maskana); `p_sa_hearer` (yesh in `hearer_and_blower`, per own words, maskana) [where question is motzi]; `p_sa_hearer_self` (yesh in `hearer_no_intent`, per own words, maskana); `p_sa_matza` (ein in `forced_matza`, per own words, maskana) [plain-text condition, not read: 'he knows that it is Pesach night and that he is obliged to eat matza']; `p_sa_megilla` (yesh in `megilla_writing`, per own words, maskana); `p_sa_megilla_heard` (yesh in `megilla_heard`, per own words, maskana); `p_sa_music` (yesh in `shofar_music`, per own words, maskana); `p_sa_passerby` (yesh in `passerby_shofar`, per own words, maskana); `p_sa_practice` (yesh in `shofar_practice`, per Taz (Turei Zahav, R. David HaLevi Segal), maskana).

Sources: Shulchan Arukh, Orach Chayim 213:3; Shulchan Arukh, Orach Chayim 167:13; Shulchan Arukh, Orach Chayim 273:6; Shulchan Arukh, Yoreh De'ah 19:3; Shulchan Arukh, Orach Chayim 60:4; Shulchan Arukh, Orach Chayim 589:8; Shulchan Arukh, Orach Chayim 475:4; Shulchan Arukh, Orach Chayim 690:13; Shulchan Arukh, Orach Chayim 690:14; Shulchan Arukh, Orach Chayim 589:9; Turei Zahav on Shulchan Arukh, Orach Chayim 589:3.

### Tur (R. Yaakov b. Asher), plain reading

Frame `tur/plain`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: `question`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {act}: fits if filled (1 value): `any_mitzva.act` = hearing
- {level}: fits if filled (1 value): `any_mitzva.level` = torah
- {intent}: fits if filled (2 values): `any_mitzva.intent` = other, `maror_unintended.intent` = against
- {time}: fits if filled (5 values): `any_mitzva.time` = in, `hearer_and_blower.time` = in, `hearer_no_intent.time` = in, `maror_unintended.time` = out, `shofar_music.time` = in

Rows: `p_tur_general` (yesh in `any_mitzva`, per own words, maskana); `p_tur_hearer` (yesh in `hearer_and_blower`, per own words, maskana) [where question is motzi]; `p_tur_hearer_self` (yesh in `hearer_no_intent`, per own words, maskana); `p_tur_maror` (ein in `maror_unintended`, per own words, maskana); `p_tur_music` (yesh in `shofar_music`, per own words, maskana).

Sources: Tur, Orach Chayim 589:1; Tur, Orach Chayim 475:1.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `any_mitzva.act` | hearing | 7 | `rambam/beit_yosef`, `shulchan_arukh/plain`, `shulchan_arukh/gra`, `shulchan_arukh/kesef_mishneh`, `shulchan_arukh/turei_zahav`, `tur/plain`, `l_sa_general_matza` |
| `any_mitzva.act` | eating | 1 | `l_sa_general_omer` |
| `any_mitzva.act` | object | 1 | `shulchan_arukh/magen_avraham` |
| `any_mitzva.time` | in | 1 | `rava/plain #p_rava_sukkah` |
| `omer_told.level` | torah | 1 | `shulchan_arukh/gra` |
| `shofar_music.time` | in | 1 | `rava/plain #p_rava_sukkah` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_baraita_music` (yesh in `shofar_music`, per the Gemara, deflected) in `baraita_rh_28b/plain` (tested on the features that reading names: `question`): fits with the other rows of that reading. Sources: Rosh Hashanah 28b:6.
- `p_mishna_hearer` (ein in `hearer_and_blower`, per the Gemara, deflected) in `mishna_rh_32b/plain` (the reading names no feature, so tested on the whole schema: `question`, `act`, `level`, `intent`, `time`): fits with the other rows of that reading. Sources: Rosh Hashanah 33b:3; Rosh Hashanah 33b:4.
- `p_mishna_lettuce` (yesh in `lettuce_twice`, per Reish Lakish, deflected) in `mishna_pesachim_114a/reish_lakish` (the reading names no feature, so tested on the whole schema: `question`, `act`, `level`, `intent`, `time`): fits with the other rows of that reading. Sources: Pesachim 114b:1.
- `p_mishna_music` (ein in `shofar_music`, per the Gemara, deflected) in `mishna_rh_32b/plain` (the reading names no feature, so tested on the whole schema: `question`, `act`, `level`, `intent`, `time`): fits with the other rows of that reading. Sources: Rosh Hashanah 33b:2.
- `p_mishna_passerby` (yesh in `passerby_shofar`, per the Gemara, deflected) in `mishna_rh_27b/plain` (the reading names no feature, so tested on the whole schema: `question`, `act`, `level`, `intent`, `time`): fits with the other rows of that reading. Sources: Rosh Hashanah 28b:4.
- `p_mishna_passerby_blower` (ein in `hearer_and_blower`, per the Gemara, deflected) [where question is motzi] in `mishna_rh_27b/plain` (tested on the features that reading names: `question`): fits with the other rows of that reading. Sources: Rosh Hashanah 29a:2.
- `p_mishna_shema` (yesh in `shema_reading`, per the Gemara, deflected) in `mishna_berakhot_13a/plain` (the reading names no feature, so tested on the whole schema: `question`, `act`, `level`, `intent`, `time`): fits with the other rows of that reading. Sources: Berakhot 13a:16; Berakhot 13a:22.
- `p_rava_blood_first` (yesh in `blood_added`, per own words, rejected) in `rava/plain #p_rava_sukkah` (tested on the features that reading names: `question`, `time`): fits with the other rows of that reading. Sources: Rosh Hashanah 28b:23.
- `p_rg_add_agreed` (ein in `tefillin_add_in_time`, per the Gemara, rejected) in `rabban_gamliel/plain [They dispute intent outside its time (Eruvin 96a:2-3)]` (the reading names no feature, so tested on the whole schema: `question`, `act`, `level`, `intent`, `time`): fits with the other rows of that reading. Sources: Eruvin 96a:2.
- `p_rg_add_out` (yesh in `tefillin_add_out_of_time`, per the Gemara, rejected) [where question is laavor, time is out] in `rabban_gamliel/plain [They dispute intent outside its time (Eruvin 96a:2-3)]` (tested on the features that reading names: `question`, `time`): fits with the other rows of that reading. Sources: Eruvin 96a:3.
- `p_rg_fulfil_out` (ein in `tefillin_two_pairs`, per the Gemara, rejected) in `rabban_gamliel/plain [They dispute intent outside its time (Eruvin 96a:2-3)]` (the reading names no feature, so tested on the whole schema: `question`, `act`, `level`, `intent`, `time`): fits with the other rows of that reading. Sources: Eruvin 96a:2.
- `p_tk_add_agreed` (ein in `tefillin_add_in_time`, per the Gemara, rejected) in `tk_eruvin_95a/plain [They dispute intent outside its time (Eruvin 96a:2-3)]` (the reading names no feature, so tested on the whole schema: `question`, `act`, `level`, `intent`, `time`): fits with the other rows of that reading. Sources: Eruvin 96a:2.
- `p_tk_add_out` (ein in `tefillin_add_out_of_time`, per the Gemara, rejected) [where question is laavor, time is out] in `tk_eruvin_95a/plain [They dispute intent outside its time (Eruvin 96a:2-3)]` (tested on the features that reading names: `question`, `time`): fits with the other rows of that reading. Sources: Eruvin 96a:3.
- `p_tk_fulfil_out` (ein in `tefillin_two_pairs`, per the Gemara, rejected) in `tk_eruvin_95a/plain [They dispute intent outside its time (Eruvin 96a:2-3)]` (the reading names no feature, so tested on the whole schema: `question`, `act`, `level`, `intent`, `time`): fits with the other rows of that reading. Sources: Eruvin 96a:2.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'after the fact; at the outset he should intend': `p_sherira_hearer`.
- 'he knows that it is Pesach and that this is matza': `p_raah_matza`.
- 'he knows that it is Pesach night and that he is obliged to eat matza': `p_sa_matza`.
- 'he thought that it was chametz': `p_yerucham_unaware`.
- 'matza, where 'he did eat', and not the shofar': `p_sa_matza_gra`.
- 'needed in the first verse; for the rest, even one who was proofreading has fulfilled it': `p_rambam_shema`.
- 'needed in the first verse; the rest is fulfilled without it': `p_sa_shema_km`.
