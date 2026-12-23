# Logic check for זה וזה גורם (`zeh_vazeh_gorem`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `question`, what is asked (benefit: may one have any use of it (הנאה); food: may it be eaten (אכילה); altar: may it be offered (לגבוה)), `stage`, when it is asked (outset: from the outset (לכתחלה); after: after the fact (דיעבד)), `prohibition`, what the forbidden cause is (idolatry: idolatry and what serves it (עבודה זרה); other: any other prohibition (שאר איסורין)), `causes`, how the two causes act (together: both share in what is used (זה וזה גורם); first: the forbidden one gave its benefit before the permitted one came (מקמי דניתן עצים דהיתירא)).
Rows the text only raises (certainty: possible), left out of every reading: `p_eliezer_leaven_last`, `p_rebbi_orla_oven_yes`, `p_rebbi_orla_oven_no`, `p_rebbi_pot`, `p_rebbi_pot_second`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

- **R. Eliezer (b. Hyrcanus), as Rav Nachman reads it, taking the alternative `p_eliezer_trefa`, taking the alternative `p_eliezer_violated_nachman`**: `p_eliezer_violated_nachman` (ein) against `p_eliezer_trefa` (yesh). Rows: `p_eliezer_trefa` (yesh in `trefa_offspring`, per the Gemara, contested); `p_eliezer_violated_nachman` (ein in `violated_offspring`, per Rav Nachman, contested) [plain-text condition, not read: 'where the prohibition is only for the altar (איסור גבוה לבד), not where the thing is forbidden to an ordinary person too']. Sources: Temurah 30b:10; Temurah 31a:2; Chullin 58a:4; Chullin 58a:6; Temurah 30b:23; Tosafot on Temurah 30b:23:1.
- **Ramah (R. Meir HaLevi Abulafia), as Taz (Turei Zahav, R. David HaLevi Segal) reads it**: `p_ramah_manure` (ein) against `p_ramah_asheira_oven` (yesh). Rows: `p_ramah_asheira_oven` (yesh in `asheira_oven`, per Taz (Turei Zahav, R. David HaLevi Segal), contested) [where prohibition is idolatry]; `p_ramah_manure` (ein in `idol_manure_vetch`, per Taz (Turei Zahav, R. David HaLevi Segal), maskana). Sources: Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:4; Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:5; Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:16.
- **Rambam (Mishneh Torah), as Taz (Turei Zahav, R. David HaLevi Segal) reads it**: `p_rambam_asheira_bread_taz` (yesh) against `p_rambam_manure` (ein). Rows: `p_rambam_asheira_bread_taz` (yesh in `asheira_bread`, per Taz (Turei Zahav, R. David HaLevi Segal), contested) [where prohibition is idolatry]; `p_rambam_manure` (ein in `idol_manure_vetch`, per own words, maskana). Sources: Mishneh Torah, Foreign Worship and Customs of the Nations 7:13; Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:4; Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:5; Mishneh Torah, Foreign Worship and Customs of the Nations 7:14.
- **Taz (Turei Zahav, R. David HaLevi Segal), plain reading**: `p_taz_manure` (ein) against `p_taz_asheira_oven` (yesh). Rows: `p_taz_asheira_oven` (yesh in `asheira_oven`, per own words, maskana) [where prohibition is idolatry]; `p_taz_manure` (ein in `idol_manure_vetch`, per own words, maskana) [where stage is after]. Sources: Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:4; Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:10; Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:16.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_eliezer_sire_trefa`** (R. Eliezer (b. Hyrcanus); raised by the Gemara; outcome answered): `p_eliezer_sire_first` (ein in `unclean_sire`, per the Gemara, hava_amina) vs `p_eliezer_trefa` (yesh in `trefa_offspring`, per the Gemara, contested). One end is dropped in the map (`p_eliezer_sire_first`). Put back into its reading, `p_eliezer_sire_first` fits with the other rows of that reading (the reading names no feature, so tested on the whole schema). Features: recorded case values part the two ends on `question`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_eliezer_sire_first`, {question} fits as recorded. In the whole reading of `p_eliezer_trefa`, {question} fits as recorded. Recorded answer: Here a verse permits it. Sources: Bekhorot 7a:17; Bekhorot 7a:16; Temurah 30b:10; Temurah 31a:2; Chullin 58a:4; Chullin 58a:6.
- **`l_eliezer_violated_oven`** (R. Eliezer (b. Hyrcanus); raised by Tosafot; outcome answered): `p_eliezer_violated_nachman` (ein in `violated_offspring`, per Rav Nachman, contested) [plain-text condition, not read: 'where the prohibition is only for the altar (איסור גבוה לבד), not where the thing is forbidden to an ordinary person too'] vs `p_eliezer_orla_oven` (yesh in `orla_oven`, per the Gemara, maskana). A reader's own row replaces one end (`p_eliezer_violated_indignity`). Features: recorded case values part the two ends on `question`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_eliezer_violated_nachman`, {question} fits as recorded. In the whole reading of `p_eliezer_orla_oven`, {question} fits as recorded. Recorded answer: There the thing is forbidden to everyone; here only to the altar. In Pesachim (27a:5:1) the question is left without an answer. Sources: Tosafot on Temurah 30b:23:1; Tosafot on Pesachim 27a:5:1; Temurah 30b:23; Pesachim 26b:11; Pesachim 27a:5.
- **`l_ramah_bread_manure`** (Ramah (R. Meir HaLevi Abulafia); raised by Beit Yosef (R. Yosef Karo); outcome answered): `p_ramah_asheira_bread` (yesh in `asheira_bread`, per Taz (Turei Zahav, R. David HaLevi Segal), contested) [where prohibition is idolatry] vs `p_ramah_manure` (ein in `idol_manure_vetch`, per Taz (Turei Zahav, R. David HaLevi Segal), maskana). The map records an answer. Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: Manure only improves the ground, and the field could do without it; bread cannot be without the wood. Sources: Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:4; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 142:10:2; Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:16.
- **`l_rambam_bread_manure`** (Rambam (Mishneh Torah); raised by Kesef Mishneh (R. Yosef Karo); outcome answered): `p_rambam_asheira_bread_taz` (yesh in `asheira_bread`, per Taz (Turei Zahav, R. David HaLevi Segal), contested) [where prohibition is idolatry] vs `p_rambam_manure` (ein in `idol_manure_vetch`, per own words, maskana). A reader's own row replaces one end (`p_rambam_asheira_bread`). Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: The answer that fits this reading: manure and shade only improve what could have been without them. The Kesef Mishneh, who asks, has his own answer: the bread is forbidden where the flame is opposite it (7:13:2). Sources: Kessef Mishneh on Mishneh Torah, Foreign Worship and Customs of the Nations 7:13:2; Mishneh Torah, Foreign Worship and Customs of the Nations 7:13; Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:4; Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:5; Mishneh Torah, Foreign Worship and Customs of the Nations 7:14.
- **`l_rambam_bread_rain`** (Rambam (Mishneh Torah); raised by Kesef Mishneh (R. Yosef Karo); outcome answered): `p_rambam_asheira_bread_taz` (yesh in `asheira_bread`, per Taz (Turei Zahav, R. David HaLevi Segal), contested) [where prohibition is idolatry] vs `p_rambam_rain` (ein in `asheira_vegetables_rain`, per own words, maskana). A reader's own row replaces one end (`p_rambam_asheira_bread`). Features: recorded case values part the two ends on `stage`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_rambam_asheira_bread_taz`, {stage} does not fit. In the whole reading of `p_rambam_rain`, {stage} fits as recorded. Recorded answer: The answer that fits this reading: manure and shade only improve what could have been without them. The Kesef Mishneh, who asks, has his own answer: the bread is forbidden where the flame is opposite it (7:13:2). Sources: Kessef Mishneh on Mishneh Torah, Foreign Worship and Customs of the Nations 7:13:2; Mishneh Torah, Foreign Worship and Customs of the Nations 7:13; Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:4; Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:5; Mishneh Torah, Foreign Worship and Customs of the Nations 7:14.
- **`l_rambam_bread_summer`** (Rambam (Mishneh Torah); raised by Kesef Mishneh (R. Yosef Karo); outcome answered): `p_rambam_asheira_bread_taz` (yesh in `asheira_bread`, per Taz (Turei Zahav, R. David HaLevi Segal), contested) [where prohibition is idolatry] vs `p_rambam_summer` (ein in `asheira_vegetables_summer`, per own words, maskana). A reader's own row replaces one end (`p_rambam_asheira_bread`). Features: recorded case values part the two ends on `stage`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_rambam_asheira_bread_taz`, {stage} does not fit. In the whole reading of `p_rambam_summer`, {stage} fits as recorded. Recorded answer: The answer that fits this reading: manure and shade only improve what could have been without them. The Kesef Mishneh, who asks, has his own answer: the bread is forbidden where the flame is opposite it (7:13:2). Sources: Kessef Mishneh on Mishneh Torah, Foreign Worship and Customs of the Nations 7:13:2; Mishneh Torah, Foreign Worship and Customs of the Nations 7:13; Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:4; Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:5; Mishneh Torah, Foreign Worship and Customs of the Nations 7:14.
- **`l_sa_nut_rain`** (Shulchan Arukh (R. Yosef Karo); raised by Shach (R. Shabtai HaKohen); outcome answered): `p_sa_orla_plant` (yesh in `orla_nut`, per Shach (R. Shabtai HaKohen), maskana) [where stage is outset] vs `p_sa_rain` (ein in `asheira_vegetables_rain`, per own words, maskana). The map records an answer. Features: recorded case values part the two ends on `prohibition`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_sa_orla_plant`, {prohibition} does not fit. In the whole reading of `p_sa_rain`, {prohibition} fits as recorded. Recorded answer: In the Ran's name: the benefit to the vegetables comes by itself. Sources: Siftei Kohen on Shulchan Arukh, Yoreh De'ah 142:25:1; Shulchan Arukh, Yoreh De'ah 294:12; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 294:23:1; Shulchan Arukh, Yoreh De'ah 142:11.
- **`l_sa_nut_summer`** (Shulchan Arukh (R. Yosef Karo); raised by Shach (R. Shabtai HaKohen); outcome answered): `p_sa_orla_plant` (yesh in `orla_nut`, per Shach (R. Shabtai HaKohen), maskana) [where stage is outset] vs `p_sa_summer` (ein in `asheira_vegetables_summer`, per own words, maskana). The map records an answer. Features: recorded case values part the two ends on `prohibition`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_sa_orla_plant`, {prohibition} does not fit. In the whole reading of `p_sa_summer`, {prohibition} fits as recorded. Recorded answer: In the Ran's name: the benefit to the vegetables comes by itself. Sources: Siftei Kohen on Shulchan Arukh, Yoreh De'ah 142:25:1; Shulchan Arukh, Yoreh De'ah 294:12; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 294:23:1; Shulchan Arukh, Yoreh De'ah 142:11.
- **`l_sages_rain_grind`** (Chachamim (against R. Yose on the ashera, Avodah Zarah 48b); raised by the Gemara; outcome answered): `p_sages_rain_first` (ein in `asheira_vegetables_rain`, per the Gemara, hava_amina) vs `p_sages_grind` (yesh in `grind_scatter`, per the Gemara, maskana). One end is dropped in the map (`p_sages_rain_first`, by a swap). Put back into its reading, `p_sages_rain_first` conflicts with that reading whatever the unknown values (the reading names no feature, so tested on the whole schema): `p_sages_grind`. Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: The first answer is to swap the names (48b:16); the second, kept at 49a:18, is that the leaves' gain is lost to the shade. Sources: Avodah Zarah 48b:14; Avodah Zarah 48b:12; Avodah Zarah 43b:19; Avodah Zarah 48b:13.
- **`l_yehoshua_sire_trefa`** (R. Yehoshua; raised by the Gemara; outcome answered): `p_yehoshua_sire_first` (yesh in `unclean_sire`, per the Gemara, hava_amina) vs `p_yehoshua_trefa` (ein in `trefa_offspring`, per the Gemara, contested). One end is dropped in the map (`p_yehoshua_sire_first`). Put back into its reading, `p_yehoshua_sire_first` fits with the other rows of that reading (the reading names no feature, so tested on the whole schema). Features: recorded case values part the two ends on `question`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_yehoshua_sire_first`, {question} fits as recorded. In the whole reading of `p_yehoshua_trefa`, {question} fits as recorded. Recorded answer: Here a verse forbids it. Sources: Bekhorot 7a:17; Bekhorot 7a:16; Chullin 58a:4; Chullin 58a:5.
- **`l_yose_rain_grind`** (R. Yose; raised by the Gemara; outcome answered): `p_yose_rain_first` (yesh in `asheira_vegetables_rain`, per the Gemara, hava_amina) vs `p_yose_grind` (ein in `grind_scatter`, per the Gemara, maskana). One end is dropped in the map (`p_yose_rain_first`, by a swap). Put back into its reading, `p_yose_rain_first` conflicts with that reading whatever the unknown values (the reading names no feature, so tested on the whole schema): `p_yose_grind`. Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: This answer falls when the Gemara returns to R. Yose as the one who permits a joint cause (49a:15). Sources: Avodah Zarah 48b:14; Avodah Zarah 48b:12; Avodah Zarah 48b:15; Avodah Zarah 43b:19; Avodah Zarah 48b:13; Avodah Zarah 49a:15; Rashi on Avodah Zarah 49a:15:1.
- **`l_yose_rain_orla`** (R. Yose; raised by the Gemara; outcome answered): `p_yose_rain_first` (yesh in `asheira_vegetables_rain`, per the Gemara, hava_amina) vs `p_yose_orla_grown` (ein in `orla_nut_grown`, per the Gemara, maskana). One end is dropped in the map (`p_yose_rain_first`, by a swap). Put back into its reading, `p_yose_rain_first` conflicts with that reading whatever the unknown values (the reading names no feature, so tested on the whole schema): `p_yose_grind`. Features: recorded case values part the two ends on `stage`, `prohibition`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_yose_rain_first`, {stage, prohibition} (tested together) does not fit. In the whole reading of `p_yose_orla_grown`, {stage, prohibition} (tested together) fits as recorded. Recorded answer: He permits a joint cause and speaks in the Mishna on the Sages' view. A difference between idolatry and other prohibitions was raised (49a:2) and not kept. Sources: Avodah Zarah 48b:19; Avodah Zarah 48b:12; Avodah Zarah 48b:15; Avodah Zarah 48b:20; Avodah Zarah 49a:1.

## 3. Readings with clashing rows

8 readings with rows whose stances clash; 43 hold one stance throughout (or have one row).

### R. Eliezer (b. Hyrcanus), as Rav Nachman reads it, taking the alternative `p_eliezer_trefa`, taking the alternative `p_eliezer_violated_nachman`

Frame `r_eliezer/rav_nachman #p_eliezer_trefa #p_eliezer_violated_nachman`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: none.

No feature set fits.

Rows: `p_eliezer_asheira_oven` (yesh in `asheira_oven`, per the Gemara, maskana); `p_eliezer_orla_oven` (yesh in `orla_oven`, per the Gemara, maskana); `p_eliezer_trefa` (yesh in `trefa_offspring`, per the Gemara, contested); `p_eliezer_violated_nachman` (ein in `violated_offspring`, per Rav Nachman, contested) [plain-text condition, not read: 'where the prohibition is only for the altar (איסור גבוה לבד), not where the thing is forbidden to an ordinary person too'].

Sources: Avodah Zarah 49b:1; Pesachim 27a:3; Rashi on Pesachim 27a:4:1; Pesachim 26b:11; Pesachim 27a:5; Temurah 30b:10; Temurah 31a:2; Chullin 58a:4; Chullin 58a:6; Temurah 30b:23; Tosafot on Temurah 30b:23:1.

### R. Eliezer (b. Hyrcanus), as Rav Nachman reads it, taking the alternative `p_eliezer_trefa_limb`, taking the alternative `p_eliezer_violated_nachman`

Frame `r_eliezer/rav_nachman #p_eliezer_trefa_limb #p_eliezer_violated_nachman`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded

Rows: `p_eliezer_asheira_oven` (yesh in `asheira_oven`, per the Gemara, maskana); `p_eliezer_orla_oven` (yesh in `orla_oven`, per the Gemara, maskana); `p_eliezer_violated_nachman` (ein in `violated_offspring`, per Rav Nachman, contested) [plain-text condition, not read: 'where the prohibition is only for the altar (איסור גבוה לבד), not where the thing is forbidden to an ordinary person too'].

Sources: Avodah Zarah 49b:1; Pesachim 27a:3; Rashi on Pesachim 27a:4:1; Pesachim 26b:11; Pesachim 27a:5; Temurah 30b:23; Tosafot on Temurah 30b:23:1.

### R. Yose, as Tosafot reads it, with the rows of names_swapped, paired by the checker, taking the alternative `p_yose_orla_plant`, taking the alternative `p_yose_orla_grown_pesachim`

Frame `r_yose/tosafot [names_swapped] #p_yose_orla_plant #p_yose_orla_grown_pesachim`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: `stage`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {stage, prohibition}: fits as recorded

Rows: `p_yose_grind` (ein in `grind_scatter`, per the Gemara, maskana); `p_yose_manure` (ein in `idol_manure_vetch`, per the Gemara, maskana); `p_yose_orla_grown_pesachim` (ein in `orla_nut_grown`, per Tosafot, contested); `p_yose_orla_plant` (yesh in `orla_nut`, per Tosafot, contested) [where stage is outset]; `p_yose_rain_swapped` (ein in `asheira_vegetables_rain`, per the Gemara, contested) *(model-inferred)*.

Sources: Avodah Zarah 43b:19; Avodah Zarah 48b:13; Avodah Zarah 49a:15; Rashi on Avodah Zarah 49a:15:1; Avodah Zarah 49a:2; Tosafot on Pesachim 26b:10:1; Avodah Zarah 48b:19; Avodah Zarah 48b:16; Rashi on Avodah Zarah 48b:16:1.

### R. Yose, as Tosafot reads it, with the rows of names_swapped, paired by the checker, taking the alternative `p_yose_orla_plant`, taking the alternative `p_yose_orla_grown_tosafot`

Frame `r_yose/tosafot [names_swapped] #p_yose_orla_plant #p_yose_orla_grown_tosafot`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `stage`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {prohibition}: fits as recorded

Rows: `p_yose_grind` (ein in `grind_scatter`, per the Gemara, maskana); `p_yose_manure` (ein in `idol_manure_vetch`, per the Gemara, maskana); `p_yose_orla_plant` (yesh in `orla_nut`, per Tosafot, contested) [where stage is outset]; `p_yose_rain_swapped` (ein in `asheira_vegetables_rain`, per the Gemara, contested) *(model-inferred)*.

Sources: Avodah Zarah 43b:19; Avodah Zarah 48b:13; Avodah Zarah 49a:15; Rashi on Avodah Zarah 49a:15:1; Avodah Zarah 49a:2; Avodah Zarah 48b:19; Tosafot on Pesachim 26b:10:1; Avodah Zarah 48b:16; Rashi on Avodah Zarah 48b:16:1.

### Ramah (R. Meir HaLevi Abulafia), as Taz (Turei Zahav, R. David HaLevi Segal) reads it

Frame `ramah/turei_zahav`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `prohibition`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_ramah_asheira_bread` (yesh in `asheira_bread`, per Taz (Turei Zahav, R. David HaLevi Segal), contested) [where prohibition is idolatry]; `p_ramah_asheira_oven` (yesh in `asheira_oven`, per Taz (Turei Zahav, R. David HaLevi Segal), contested) [where prohibition is idolatry]; `p_ramah_manure` (ein in `idol_manure_vetch`, per Taz (Turei Zahav, R. David HaLevi Segal), maskana).

Sources: Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:4; Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:5; Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:16.

### Rambam (Mishneh Torah), as Taz (Turei Zahav, R. David HaLevi Segal) reads it

Frame `rambam/turei_zahav`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `prohibition`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_rambam_asheira_bread_taz` (yesh in `asheira_bread`, per Taz (Turei Zahav, R. David HaLevi Segal), contested) [where prohibition is idolatry]; `p_rambam_kohen_leaven` (ein in `kilayim_teruma_leaven`, per own words, maskana) *(model-inferred)*; `p_rambam_manure` (ein in `idol_manure_vetch`, per own words, maskana); `p_rambam_orla_grown` (ein in `orla_nut_grown`, per own words, maskana); `p_rambam_rain` (ein in `asheira_vegetables_rain`, per own words, maskana); `p_rambam_summer` (ein in `asheira_vegetables_summer`, per own words, maskana).

Sources: Mishneh Torah, Foreign Worship and Customs of the Nations 7:13; Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:4; Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:5; Mishneh Torah, Forbidden Foods 16:13; Kessef Mishneh on Mishneh Torah, Forbidden Foods 16:13:1; Mishneh Torah, Foreign Worship and Customs of the Nations 7:14; Mishneh Torah, Second Tithes and Fourth Year's Fruit 10:20; Mishneh Torah, Second Tithes and Fourth Year's Fruit 10:21.

### Shulchan Arukh (R. Yosef Karo), as Shach (R. Shabtai HaKohen) reads it

Frame `shulchan_arukh/siftei_kohen`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `stage`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {stage, prohibition}: fits as recorded

Rows: `p_sa_asheira_oven` (ein in `asheira_oven`, per Shach (R. Shabtai HaKohen), maskana); `p_sa_manure` (ein in `idol_manure_vetch`, per own words, maskana); `p_sa_orla_grown` (ein in `orla_nut_grown`, per own words, maskana); `p_sa_orla_plant` (yesh in `orla_nut`, per Shach (R. Shabtai HaKohen), maskana) [where stage is outset]; `p_sa_rain` (ein in `asheira_vegetables_rain`, per own words, maskana); `p_sa_summer` (ein in `asheira_vegetables_summer`, per own words, maskana).

Sources: Shulchan Arukh, Yoreh De'ah 142:4; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 142:10:5; Shulchan Arukh, Yoreh De'ah 142:11; Shulchan Arukh, Yoreh De'ah 294:12; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 294:23:1.

### Taz (Turei Zahav, R. David HaLevi Segal), plain reading

Frame `turei_zahav/plain`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `stage`, `prohibition`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_taz_asheira_bread` (yesh in `asheira_bread`, per own words, maskana) [where prohibition is idolatry]; `p_taz_asheira_oven` (yesh in `asheira_oven`, per own words, maskana) [where prohibition is idolatry]; `p_taz_manure` (ein in `idol_manure_vetch`, per own words, maskana) [where stage is after]; `p_taz_rain` (ein in `asheira_vegetables_rain`, per own words, maskana); `p_taz_rennet` (ein in `mixed_rennet`, per own words, maskana) [plain-text condition, not read: 'only where the forbidden agent alone was not enough to set it']; `p_taz_summer` (ein in `asheira_vegetables_summer`, per own words, maskana).

Sources: Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:4; Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:10; Turei Zahav on Shulchan Arukh, Yoreh De'ah 142:16; Turei Zahav on Shulchan Arukh, Yoreh De'ah 87:13.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

None.

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_eliezer_manure` (yesh in `idol_manure_vetch`, per the Gemara, rejected) in `r_eliezer/plain #p_eliezer_trefa` (the reading names no feature, so tested on the whole schema: `question`, `stage`, `prohibition`, `causes`): fits with the other rows of that reading. Sources: Avodah Zarah 49a:3; Avodah Zarah 49a:14.
- `p_eliezer_sire_first` (ein in `unclean_sire`, per the Gemara, hava_amina) in `r_eliezer/plain #p_eliezer_trefa` (the reading names no feature, so tested on the whole schema: `question`, `stage`, `prohibition`, `causes`): fits with the other rows of that reading. Sources: Bekhorot 7a:16.
- `p_rebbi_orla_oven_first` (yesh in `orla_oven`, per the Gemara, rejected) in `rebbi/plain` (the reading names no feature, so tested on the whole schema: `question`, `stage`, `prohibition`, `causes`): fits with the other rows of that reading. Sources: Pesachim 26b:10; Pesachim 26b:11.
- `p_sages_rain_first` (ein in `asheira_vegetables_rain`, per the Gemara, hava_amina) in `chachamim_az_48b/plain [names_swapped]` (the reading names no feature, so tested on the whole schema: `question`, `stage`, `prohibition`, `causes`): conflicts with that reading whatever the unknown values: `p_sages_rain_first` (ein) against `p_sages_grind` (yesh). Sources: Avodah Zarah 43b:19; Avodah Zarah 48b:13; Avodah Zarah 48b:12.
- `p_yehoshua_sire_first` (yesh in `unclean_sire`, per the Gemara, hava_amina) in `r_yehoshua/plain #p_yehoshua_trefa` (the reading names no feature, so tested on the whole schema: `question`, `stage`, `prohibition`, `causes`): fits with the other rows of that reading. Sources: Bekhorot 7a:16.
- `p_yose_manure_strict` (yesh in `idol_manure_vetch`, per the Gemara, hava_amina) in `r_yose/plain [names_swapped]` (the reading names no feature, so tested on the whole schema: `question`, `stage`, `prohibition`, `causes`): fits with the other rows of that reading. Sources: Avodah Zarah 49a:2; Rashi on Avodah Zarah 49a:2:1.
- `p_yose_rain_first` (yesh in `asheira_vegetables_rain`, per the Gemara, hava_amina) in `r_yose/plain [names_swapped]` (the reading names no feature, so tested on the whole schema: `question`, `stage`, `prohibition`, `causes`): conflicts with that reading whatever the unknown values: `p_yose_rain_first` (yesh) against `p_yose_grind` (ein). Sources: Avodah Zarah 43b:19; Avodah Zarah 48b:13; Avodah Zarah 49a:15; Rashi on Avodah Zarah 49a:15:1; Avodah Zarah 48b:12; Avodah Zarah 48b:15.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'if there is sixty against the forbidden agent': `p_rema_rennet`.
- 'only where the forbidden agent alone was not enough to set it': `p_taz_rennet`.
- 'only where the forbidden agent could not have set it alone': `p_shach_rennet`.
- 'unless it was fed all its days only on forbidden things': `p_rema_fattened`.
- 'where both leavens fell in at once (בבת אחת)': `p_eliezer_leaven_last`.
- 'where the prohibition is only for the altar (איסור גבוה לבד), not where the thing is forbidden to an ordinary person too': `p_eliezer_violated_nachman`.
- `l_ramah_bread_manure` (no feature parts it). Recorded answer: Manure only improves the ground, and the field could do without it; bread cannot be without the wood.
- `l_rambam_bread_manure` (no feature parts it). Recorded answer: The answer that fits this reading: manure and shade only improve what could have been without them. The Kesef Mishneh, who asks, has his own answer: the bread is forbidden where the flame is opposite it (7:13:2).
- `l_sages_rain_grind` (no feature parts it). Recorded answer: The first answer is to swap the names (48b:16); the second, kept at 49a:18, is that the leaves' gain is lost to the shade.
- `l_yose_rain_grind` (no feature parts it). Recorded answer: This answer falls when the Gemara returns to R. Yose as the one who permits a joint cause (49a:15).
