# Logic check for חזקה קמייתא (`chazaka`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `question`, what is being decided (tumah: impurity (טומאה); issur: forbidden food (איסור); ishut: permission to marry (אישות); mamon: money (ממון); teruma: teruma (תרומה); yuchasin: fitness of lineage (יוחסין); shabbat: the Shabbat limit (תחומין)), `doubt`, how the doubt arose (found: a change is found; when it happened is unknown (הרי ... לפניך); feared: a past change is only feared (שמא מת); future: a coming change is feared (שמא ימות); act: it is unknown whether an act took effect (ספק טבל ספק לא טבל); witnesses: two sets of witnesses contradict each other (תרי ותרי); witnesses_clear: two sets of witnesses, and the doubt can be cleared up (איכא לברורה)), `flaw`, flaws against the status (one: one flaw (חדא לריעותא); two: two flaws (תרתי לריעותא); elsewhere: the flaw is in something else (סכין איתרעאי, בהמה לא איתרעאי)), `change`, how it changes (gradual: bit by bit (חסר ואתא); at_once: all at once (בבת אחת); due_today: due to change that day (עשויה להשתנות)), `known`, whether the status was ever established (yes: it was (בחזקת ... עומדת); never: it never was (לא היתה אותה שעה מבוררת)), `money`, presumption of money (against: stands against the status (חזקה דממונא); none: not in play (ליכא חזקה דממונא)).

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

None.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_hillel_woman_mikveh`** (Hillel; raised by the Gemara; outcome answered): `p_hillel_woman` (safek in `woman_sees_blood`, per the Gemara, maskana) [where flaw is one] vs `p_hillel_mikveh` (ein in `mikveh_short`, per the Gemara, maskana) [where flaw is two]. The map records an answer. Features: recorded case values part the two ends on `flaw`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_hillel_woman`, {flaw} fits as recorded. In the whole reading of `p_hillel_mikveh`, {flaw} fits as recorded. Recorded answer: Two flaws make the mikveh's case certain; one flaw leaves the woman's in doubt. Sources: Niddah 2b:4; Niddah 2a:6; Niddah 2b:1; Niddah 2b:8.
- **`l_meir_eruv_immersion`** (R. Meir; raised by the Gemara; outcome answered): `p_meir_eruv` (safek in `doubtful_eruv`, per own words, maskana) vs `p_meir_immersion` (split in `doubtful_immersion`, per the Gemara, maskana) *(model-inferred)* [plain-text condition, not read: 'after a severe impurity the person stays impure; after a light one they are pure']. One end is a plain-text split, which the checker cannot place. Recorded answer: He holds that the Shabbat limits are Torah law, so the doubtful eruv is like a severe impurity and not a light one. Sources: Eruvin 35b:2; Eruvin 35b:4; Eruvin 35a:12; Eruvin 35b:3.
- **`l_meir_eruv_touched`** (R. Meir; raised by the Gemara; outcome answered): `p_meir_eruv` (safek in `doubtful_eruv`, per own words, maskana) vs `p_meir_touched` (yesh in `touched_at_night`, per Rava, maskana). The map records an answer. Features: recorded case values part the two ends on `question`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_meir_eruv`, {question} fits as recorded. In the whole reading of `p_meir_touched`, {question} fits as recorded. Recorded answer: R. Yirmeya and then Rabba with Rav Yosef first limit the eruv case (35b:12-13); Rava counts two statuses for the one touched at night against one for the eruv. Sources: Eruvin 35b:10; Eruvin 35b:11; Eruvin 35a:12; Eruvin 36a:1.
- **`l_rambam_barrel_mikveh`** (Rambam (Mishneh Torah); raised by Kesef Mishneh (R. Yosef Karo); outcome answered): `p_rambam_barrel` (safek in `wine_vinegar`, per own words, maskana) vs `p_rambam_mikveh` (ein in `mikveh_short`, per own words, maskana) [plain-text condition, not read: 'after a severe impurity; after a light, rabbinic one the person is pure even if the mikveh is later found short']. The map records an answer. Features: recorded case values part the two ends on `question`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_rambam_barrel`, {question} does not fit. In the whole reading of `p_rambam_mikveh`, {question} does not fit. Recorded answer: Offered as possible ('ואפשר'): since Amoraim dispute how to read the baraita (Bava Batra 96a), it must be halacha. This explains the ruling's authority, not how the two cases differ. Sources: Kessef Mishneh on Mishneh Torah, Heave Offerings 5:24:1; Mishneh Torah, Heave Offerings 5:24; Mishneh Torah, Immersion Pools 10:6.
- **`l_shammai_woman_barrel`** (Shammai the Elder; raised by the Gemara; outcome answered): `p_shammai_woman` (yesh in `woman_sees_blood`, per the Gemara, contested) [where flaw is one] vs `p_shammai_barrel` (safek in `wine_vinegar`, per the Gemara, hava_amina) [where flaw is two]. One end is dropped in the map (`p_shammai_barrel`). Put back into its reading, `p_shammai_barrel` conflicts with that reading whatever the unknown values (tested on the features that reading names): `p_shammai_mikveh`. Features: recorded case values part the two ends on `flaw`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_shammai_woman`, {flaw} fits as recorded. In the whole reading of `p_shammai_barrel`, {flaw} does not fit. Recorded answer: The barrel has two flaws: the wine is now vinegar, and the produce is presumed untithed. Sources: Niddah 2b:9; Niddah 2b:10; Niddah 2a:1; Niddah 2a:6; Niddah 2b:8; Niddah 2b:11; Niddah 2b:14; Niddah 2b:16.
- **`l_shammai_woman_mikveh`** (Shammai the Elder; raised by the Gemara; outcome answered): `p_shammai_woman` (yesh in `woman_sees_blood`, per the Gemara, contested) [where flaw is one] vs `p_shammai_mikveh` (ein in `mikveh_short`, per the Gemara, maskana) [where flaw is two]. The map records an answer. Features: recorded case values part the two ends on `flaw`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_shammai_woman`, {flaw} fits as recorded. In the whole reading of `p_shammai_mikveh`, {flaw} fits as recorded. Recorded answer: The mikveh has two flaws against it, the woman one. An earlier answer, that a mikveh drains gradually, is set aside (2b:7). Sources: Niddah 2b:2; Niddah 2b:3; Niddah 2a:1; Niddah 2a:6; Niddah 2b:8.
- **`l_shmuel_bogeret_barrel`** (Shmuel; raised by the Gemara; outcome answered): `p_shmuel_bogeret` (safek in `bogeret_found`, per own words, maskana) [where flaw is one] vs `p_shmuel_barrel` (ein in `wine_vinegar`, per the Gemara, maskana) [where flaw is two]. The map records an answer. Features: recorded case values part the two ends on `flaw`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_shmuel_bogeret`, {flaw} fits as recorded. In the whole reading of `p_shmuel_barrel`, {flaw} fits as recorded. Recorded answer: The same answer: two flaws against one. Sources: Kiddushin 79a:12; Kiddushin 79a:16; Kiddushin 79a:5; Kiddushin 79a:7; Kiddushin 79a:11; Kiddushin 79a:18.
- **`l_shmuel_bogeret_donkey`** (Shmuel; raised by Tosafot; outcome answered): `p_shmuel_bogeret` (safek in `bogeret_found`, per own words, maskana) [where flaw is one] vs `p_shmuel_donkey_yehuda` (ein in `cow_for_donkey`, per Rav Yehuda, rejected). One end is dropped in the map (`p_shmuel_donkey_yehuda`). Put back into its reading, `p_shmuel_donkey_yehuda` conflicts with that reading unless unknown values are filled (tested on the features that reading names). Features: recorded case values part the two ends on `question`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_shmuel_bogeret`, {question} fits as recorded. In the whole reading of `p_shmuel_donkey_yehuda`, {question} fits as recorded. Recorded answer: From the Riva: the donkey's owner is himself in doubt and makes no firm claim, so the cow goes by its first owner's status. The ruling does not rest on reading the present back. Sources: Tosafot on Ketubot 76a:5:1; Kiddushin 79a:5; Kiddushin 79a:7; Kiddushin 79a:11; Ketubot 76a:5.
- **`l_shmuel_bogeret_mikveh`** (Shmuel; raised by the Gemara; outcome answered): `p_shmuel_bogeret` (safek in `bogeret_found`, per own words, maskana) [where flaw is one] vs `p_shmuel_mikveh` (ein in `mikveh_short`, per the Gemara, maskana) [where flaw is two]. The map records an answer. Features: recorded case values part the two ends on `flaw`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_shmuel_bogeret`, {flaw} fits as recorded. In the whole reading of `p_shmuel_mikveh`, {flaw} fits as recorded. Recorded answer: The mikveh has two flaws against it, the girl one. Sources: Kiddushin 79a:8; Kiddushin 79a:5; Kiddushin 79a:7; Kiddushin 79a:11; Kiddushin 79a:9.
- **`l_tosafot_plague_mikveh`** (Tosafot; raised by Tosafot; outcome answered): `p_tosafot_plague` (yesh in `house_plague`, per own words, maskana) [where change is at_once] vs `p_tosafot_mikveh` (ein in `mikveh_short`, per own words, maskana) [where change is gradual]. The map records an answer. Features: recorded case values part the two ends on `change`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_tosafot_plague`, {change} fits if unknown values are filled. In the whole reading of `p_tosafot_mikveh`, {change} fits if unknown values are filled. Recorded answer: Tosafot on Chullin leave the question; Tosafot on Niddah answer that a mikveh drains little by little, while a plague shrinks at once. Sources: Tosafot on Chullin 10b:8:1; Tosafot on Niddah 2b:8:1.
- **`l_yose_immersion_eruv`** (R. Yose; raised by the Gemara; outcome answered): `p_yose_immersion` (yesh in `doubtful_immersion`, per Rava, maskana) vs `p_yose_eruv` (yesh in `doubtful_eruv`, per the Gemara, maskana) [where known is yes]. The map records an answer. Features: the two ends do not clash as stances. Recorded answer: Three answers. Rav Huna b. Chinena: impurity has a root in the Torah, while R. Yose holds that the Shabbat limits are rabbinic (36a:3). Or: the ruling on the eruv is his teacher's, 'הא דידיה, הא דרביה' (36a:4). Rava: the impure person is left in that status; Rashi (36a:5:1) adds that the eruv has a status on each side, and in rabbinic law we are lenient. Sources: Eruvin 36a:2; Eruvin 35b:5; Eruvin 36a:5; Eruvin 35a:13; Eruvin 36a:7; Eruvin 36a:9.

## 3. Readings with clashing rows

24 readings with rows whose stances clash; 50 hold one stance throughout (or have one row).

### Abaye, plain reading

Frame `abaye/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {doubt}: fits as recorded
- {money}: fits if filled (1 value): `donor_died.money` = against
- {flaw}: fits if filled (2 values): `donor_died.flaw` = elsewhere, `yannai_mother.flaw` = one
- {change}: fits if filled (2 values): `donor_died.change` = at_once, `yannai_mother.change` = due_today
- {known}: fits if filled (2 values): `donor_died.known` = never, `yannai_mother.known` = yes

Rows: `p_abaye_died` (yesh in `donor_died`, per own words, maskana) *(model-inferred)*; `p_abaye_yannai` (safek in `yannai_mother`, per the Gemara, maskana).

Sources: Bava Batra 153b:1; Kiddushin 66a:13; Kiddushin 66a:14.

### Chachamim (against R. Shimon on the mikveh found short, Niddah 2b), as R. Elazar reads it

Frame `chachamim_mikveh/r_elazar`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `flaw`.
Under those features: fits if filled: `produce_set_aside.flaw` = elsewhere.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {flaw}: fits if filled (1 value): `produce_set_aside.flaw` = elsewhere
- {change}: fits if filled (1 value): `produce_set_aside.change` = at_once

Rows: `p_chachamim_barrel` (ein in `wine_vinegar`, per the Gemara, maskana); `p_chachamim_mikveh` (ein in `mikveh_short`, per the Gemara, maskana) [where flaw is two]; `p_colleagues_produce` (safek in `produce_set_aside`, per R. Elazar, maskana).

Sources: Kiddushin 79a:14; Kiddushin 79a:16; Niddah 2b:2; Niddah 2b:5; Niddah 3a:5; Gittin 31b:4; Gittin 31b:5; Rashi on Gittin 31b:4:1.

### Hillel, plain reading

Frame `hillel/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `flaw`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {flaw}: fits as recorded
- {change}: fits if filled (1 value): `woman_sees_blood.change` = at_once

Rows: `p_hillel_mikveh` (ein in `mikveh_short`, per the Gemara, maskana) [where flaw is two]; `p_hillel_woman` (safek in `woman_sees_blood`, per the Gemara, maskana) [where flaw is one].

Sources: Niddah 2b:4; Niddah 2b:8; Niddah 2a:6; Niddah 2b:1.

### R. Elazar b. R. Yannai, plain reading

Frame `r_elazar_b_r_yannai/plain`. 1 row counts, 1 clashing pair. Features named in its rows' conditions: `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded

Rows: `p_elazar_yannai_simanim` (split in `unchecked_simanim`, per the Gemara, maskana) [yesh where question is issur; ein where question is tumah].

Sources: Chullin 9a:7; Chullin 9a:9.

### R. Meir, as Abaye reads it

Frame `r_meir/abaye`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.
Plain-text splits it cannot place: `p_meir_immersion`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {doubt}: fits as recorded
- {flaw}: fits if filled (1 value): `get_before_death.flaw` = elsewhere
- {known}: fits if filled (1 value): `get_before_death.known` = never
- {change}: fits if filled (2 values): `doubtful_eruv.change` = due_today, `get_before_death.change` = at_once

Rows: `p_meir_eruv` (safek in `doubtful_eruv`, per own words, maskana); `p_meir_hour` (yesh in `get_before_death`, per Abaye, maskana).

Sources: Eruvin 35a:12; Gittin 28a:15; Gittin 28a:16.

### R. Meir, as Rav Huna reads it

Frame `r_meir/rav_huna`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.
Plain-text splits it cannot place: `p_meir_immersion`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {money}: fits as recorded
- {doubt}: fits if filled (1 value): `sick_donor.doubt` = act
- {flaw}: fits if filled (1 value): `sick_donor.flaw` = elsewhere
- {known}: fits if filled (1 value): `sick_donor.known` = never
- {change}: fits if filled (2 values): `doubtful_eruv.change` = due_today, `sick_donor.change` = at_once

Rows: `p_meir_donor` (yesh in `sick_donor`, per Rav Huna, contested); `p_meir_eruv` (safek in `doubtful_eruv`, per own words, maskana).

Sources: Bava Batra 153a:11; Bava Batra 154a:1; Bava Batra 154a:2; Bava Batra 154a:3; Eruvin 35a:12.

### R. Meir, as Rava reads it

Frame `r_meir/rava`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.
Plain-text splits it cannot place: `p_meir_blemishes_rava`, `p_meir_immersion`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {flaw}: fits if filled (1 value): `touched_at_night.flaw` = elsewhere
- {change}: fits if filled (2 values): `doubtful_eruv.change` = at_once, `touched_at_night.change` = due_today

Rows: `p_meir_eruv_rava` (safek in `doubtful_eruv`, per Rava, contested); `p_meir_touched` (yesh in `touched_at_night`, per Rava, maskana).

Sources: Eruvin 36a:1; Eruvin 35b:11.

### R. Natan, as R. Elazar reads it

Frame `r_natan/r_elazar`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {money}: fits as recorded
- {known}: fits if filled (1 value): `sick_donor.known` = never
- {doubt}: fits if filled (2 values): `sick_donor.doubt` = feared, `valley_entry.doubt` = act
- {flaw}: fits if filled (2 values): `sick_donor.flaw` = one, `valley_entry.flaw` = elsewhere
- {change}: fits if filled (2 values): `sick_donor.change` = due_today, `valley_entry.change` = at_once

Rows: `p_natan_donor` (yesh in `sick_donor`, per the Gemara, maskana) [plain-text condition, not read: 'when he is healthy now']; `p_natan_valley` (ein in `valley_entry`, per R. Elazar, maskana).

Sources: Kiddushin 79b:2; Kiddushin 79b:4; Bava Batra 153b:4.

### R. Shimon, plain reading

Frame `r_shimon/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {flaw}: fits as recorded
- {change}: fits if filled (1 value): `doubtful_eruv.change` = at_once

Rows: `p_shimon_eruv` (yesh in `doubtful_eruv`, per own words, maskana) *(model-inferred)*; `p_shimon_mikveh` (safek in `mikveh_short`, per own words, maskana).

Sources: Eruvin 35a:13; Niddah 2b:18.

### R. Shimon, as Rav Chanina of Sura reads it

Frame `r_shimon/rav_chanina_of_sura`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded *(degenerate)*
- {flaw}: fits as recorded
- {change}: fits if filled (1 value): `doubtful_eruv.change` = at_once

Rows: `p_shimon_barrel` (safek in `wine_vinegar`, per Rav Chanina of Sura, maskana); `p_shimon_eruv` (yesh in `doubtful_eruv`, per own words, maskana) *(model-inferred)*; `p_shimon_mikveh` (safek in `mikveh_short`, per own words, maskana).

Sources: Niddah 2b:9; Niddah 2b:10; Niddah 2b:16; Eruvin 35a:13; Niddah 2b:18.

### R. Yaakov (on the donor, Kiddushin 79b), as R. Elazar reads it

Frame `r_yaakov/r_elazar`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {money}: fits as recorded
- {known}: fits if filled (1 value): `sick_donor.known` = never
- {doubt}: fits if filled (2 values): `sick_donor.doubt` = feared, `valley_entry.doubt` = act
- {flaw}: fits if filled (2 values): `sick_donor.flaw` = one, `valley_entry.flaw` = elsewhere
- {change}: fits if filled (2 values): `sick_donor.change` = due_today, `valley_entry.change` = at_once

Rows: `p_yaakov_donor` (ein in `sick_donor`, per the Gemara, maskana); `p_yaakov_valley` (yesh in `valley_entry`, per R. Elazar, maskana).

Sources: Kiddushin 79b:2; Kiddushin 79b:3; Bava Batra 153b:4.

### R. Yehoshua, as Rava reads it

Frame `r_yehoshua/rava`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `money`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {money}: fits as recorded
- {question}: fits as recorded
- {flaw}: fits if filled (3 values): `brides_blemishes.flaw` = elsewhere, `bright_spot.flaw` = one, `raped_after_betrothal.flaw` = elsewhere
- {change}: fits if filled (3 values): `brides_blemishes.change` = at_once, `bright_spot.change` = due_today, `raped_after_betrothal.change` = at_once
- {known}: fits if filled (3 values): `brides_blemishes.known` = never, `bright_spot.known` = yes, `raped_after_betrothal.known` = never

Rows: `p_yehoshua_blemishes` (ein in `brides_blemishes`, per the Gemara, contested) [where money is against]; `p_yehoshua_raped` (ein in `raped_after_betrothal`, per Rava, maskana) [where money is against]; `p_yehoshua_spot` (yesh in `bright_spot`, per Rava, maskana).

Sources: Ketubot 75b:2; Rashi on Ketubot 75b:2:2; Ketubot 12b:5; Ketubot 75b:4; Ketubot 75b:5.

### R. Yehuda (bar Ilai), as Abaye reads it

Frame `r_yehuda/abaye`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {doubt}: fits as recorded
- {flaw}: fits if filled (1 value): `get_before_death.flaw` = elsewhere
- {known}: fits if filled (1 value): `get_before_death.known` = never
- {change}: fits if filled (2 values): `doubtful_eruv.change` = due_today, `get_before_death.change` = at_once

Rows: `p_yehuda_eruv` (safek in `doubtful_eruv`, per own words, maskana); `p_yehuda_hour` (ein in `get_before_death`, per Abaye, maskana).

Sources: Eruvin 35a:12; Gittin 28a:15; Gittin 28a:17.

### Rabba, plain reading

Frame `rabba/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {doubt}: fits as recorded
- {known}: fits if filled (1 value): `donor_died.known` = never
- {money}: fits if filled (1 value): `donor_died.money` = against
- {flaw}: fits if filled (2 values): `donor_died.flaw` = elsewhere, `get_thrown_two_pairs.flaw` = one
- {change}: fits if filled (2 values): `donor_died.change` = at_once, `get_thrown_two_pairs.change` = due_today

Rows: `p_rabba_died` (ein in `donor_died`, per own words, maskana); `p_rabba_two_pairs` (safek in `get_thrown_two_pairs`, per the Gemara, contested).

Sources: Bava Batra 153b:1; Yevamot 31a:9; Gittin 78b:2.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 20 rows count, 129 clashing pairs. Features named in its rows' conditions: `doubt`, `money`.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_rambam_knife`, `p_rambam_immersion`, `p_rambam_blemishes`, `p_rambam_siege`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, flaw}: fits if filled (16 values): `bright_spot.flaw` = one, `cow_for_donkey.flaw` = elsewhere, `cowife_doubtful_divorce.flaw` = one, `donor_died.flaw` = one, `get_before_death.flaw` = elsewhere, `get_old_husband.flaw` = elsewhere, `house_plague.flaw` = elsewhere, `produce_set_aside.flaw` = one, `raped_after_betrothal.flaw` = one, `sick_donor.flaw` = elsewhere, `son_abroad.flaw` = elsewhere, `touched_at_night.flaw` = two, `two_say_dead.flaw` = one, `two_say_divorced.flaw` = elsewhere, `unchecked_simanim.question` = issur, `wife_reports_deaths.flaw` = elsewhere
- {question, change}: fits if filled (16 values): `bright_spot.change` = due_today, `cow_for_donkey.change` = at_once, `cowife_doubtful_divorce.change` = due_today, `donor_died.change` = due_today, `get_before_death.change` = at_once, `get_old_husband.change` = at_once, `produce_set_aside.change` = due_today, `raped_after_betrothal.change` = due_today, `sick_donor.change` = at_once, `son_abroad.change` = at_once, `touched_at_night.change` = gradual, `two_say_dead.change` = due_today, `two_say_divorced.change` = at_once, `unchecked_simanim.question` = issur, `wife_reports_deaths.change` = at_once, `woman_sees_blood.change` = due_today

Rows: `p_rambam_barrel` (safek in `wine_vinegar`, per own words, maskana); `p_rambam_cowife` (safek in `cowife_doubtful_divorce`, per own words, maskana); `p_rambam_dead` (safek in `two_say_dead`, per own words, maskana) [plain-text condition, not read: 'if she married one of the witnesses to the death and says she is sure of it, she need not leave']; `p_rambam_died` (yesh in `donor_died`, per own words, maskana); `p_rambam_divorced` (yesh in `two_say_divorced`, per own words, maskana) [where doubt is witnesses_clear]; `p_rambam_donkey` (ein in `cow_for_donkey`, per own words, maskana) [plain-text condition, not read: 'the one in whose domain the doubt arose must bring proof']; `p_rambam_donor` (ein in `sick_donor`, per own words, maskana) [where money is against]; `p_rambam_hour` (ein in `get_before_death`, per own words, maskana) *(model-inferred)*; `p_rambam_mikveh` (ein in `mikveh_short`, per own words, maskana) [plain-text condition, not read: 'after a severe impurity; after a light, rabbinic one the person is pure even if the mikveh is later found short']; `p_rambam_old` (yesh in `get_old_husband`, per own words, maskana) [plain-text condition, not read: 'where he was not left dying, since most dying people die']; `p_rambam_plague` (yesh in `house_plague`, per own words, maskana) *(model-inferred)*; `p_rambam_produce` (safek in `produce_set_aside`, per own words, maskana); `p_rambam_raped` (yesh in `raped_after_betrothal`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'where she is certain and the husband can only say 'perhaps'']; `p_rambam_reports` (yesh in `wife_reports_deaths`, per own words, maskana) [plain-text condition, not read: 'if her report takes her out of that status she is not believed, but she still needs chalitza']; `p_rambam_simanim` (yesh in `unchecked_simanim`, per own words, maskana); `p_rambam_son` (yesh in `son_abroad`, per own words, maskana); `p_rambam_spot` (safek in `bright_spot`, per own words, maskana); `p_rambam_touched` (ein in `touched_at_night`, per own words, maskana) [plain-text condition, not read: 'unless the person was seen alive that evening; then the one who touched is pure, as with any doubt in the public domain']; `p_rambam_wolf` (yesh in `wolf_innards`, per own words, maskana); `p_rambam_woman` (safek in `woman_sees_blood`, per own words, maskana).

Sources: Mishneh Torah, Heave Offerings 5:24; Mishneh Torah, Levirate Marriage and Release 6:22; Mishneh Torah, Divorce 12:23; Tosafot on Ketubot 26b:2:1; Mishneh Torah, Ownerless Property and Gifts 8:27; Mishneh Torah, Divorce 12:6; Mishneh Torah, Divorce 12:7; Mishneh Torah, Sales 20:14; Mishneh Torah, Ownerless Property and Gifts 9:22; Maggid Mishneh on Mishneh Torah, Ownerless Property and Gifts 9:22:1; Mishneh Torah, Heave Offerings 9:1; Mishneh Torah, Immersion Pools 10:6; Mishneh Torah, Divorce 6:28; Tosafot on Bava Batra 153b:1:1; Mishneh Torah, Defilement by Leprosy 14:5; Mishneh Torah, Heave Offerings 5:26; Mishneh Torah, Marriage 11:11; Mishneh Torah, Levirate Marriage and Release 3:13; Mishneh Torah, Levirate Marriage and Release 3:14; Mishneh Torah, Ritual Slaughter 1:13; Mishneh Torah, Ritual Slaughter 1:12; Mishneh Torah, Levirate Marriage and Release 3:17; Mishneh Torah, Defilement by Leprosy 2:9; Mishneh Torah, Other Sources of Defilement 18:14; Mishneh Torah, Ritual Slaughter 6:14; Mishneh Torah, Those Who Defile Bed or Seat 3:4; Mishneh Torah, Those Who Defile Bed or Seat 3:9.

### Rambam (Mishneh Torah), as Maggid Mishneh (R. Vidal of Tolosa) reads it

Frame `rambam/maggid_mishneh`. 20 rows count, 129 clashing pairs. Features named in its rows' conditions: `doubt`, `money`.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_rambam_knife`, `p_rambam_immersion`, `p_rambam_blemishes`, `p_rambam_siege`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, flaw}: fits if filled (16 values): `bright_spot.flaw` = one, `cow_for_donkey.flaw` = elsewhere, `cowife_doubtful_divorce.flaw` = one, `donor_died.flaw` = one, `get_before_death.flaw` = elsewhere, `get_old_husband.flaw` = elsewhere, `house_plague.flaw` = elsewhere, `produce_set_aside.flaw` = one, `raped_after_betrothal.flaw` = one, `sick_donor.flaw` = elsewhere, `son_abroad.flaw` = elsewhere, `touched_at_night.flaw` = two, `two_say_dead.flaw` = one, `two_say_divorced.flaw` = elsewhere, `unchecked_simanim.question` = issur, `wife_reports_deaths.flaw` = elsewhere
- {question, change}: fits if filled (16 values): `bright_spot.change` = due_today, `cow_for_donkey.change` = at_once, `cowife_doubtful_divorce.change` = due_today, `donor_died.change` = due_today, `get_before_death.change` = at_once, `get_old_husband.change` = at_once, `produce_set_aside.change` = due_today, `raped_after_betrothal.change` = due_today, `sick_donor.change` = at_once, `son_abroad.change` = at_once, `touched_at_night.change` = gradual, `two_say_dead.change` = due_today, `two_say_divorced.change` = at_once, `unchecked_simanim.question` = issur, `wife_reports_deaths.change` = at_once, `woman_sees_blood.change` = due_today

Rows: `p_rambam_barrel` (safek in `wine_vinegar`, per own words, maskana); `p_rambam_cowife` (safek in `cowife_doubtful_divorce`, per own words, maskana); `p_rambam_dead` (safek in `two_say_dead`, per own words, maskana) [plain-text condition, not read: 'if she married one of the witnesses to the death and says she is sure of it, she need not leave']; `p_rambam_died` (yesh in `donor_died`, per own words, maskana); `p_rambam_divorced` (yesh in `two_say_divorced`, per own words, maskana) [where doubt is witnesses_clear]; `p_rambam_donkey` (ein in `cow_for_donkey`, per own words, maskana) [plain-text condition, not read: 'the one in whose domain the doubt arose must bring proof']; `p_rambam_donor` (ein in `sick_donor`, per own words, maskana) [where money is against]; `p_rambam_hour` (ein in `get_before_death`, per own words, maskana) *(model-inferred)*; `p_rambam_mikveh` (ein in `mikveh_short`, per own words, maskana) [plain-text condition, not read: 'after a severe impurity; after a light, rabbinic one the person is pure even if the mikveh is later found short']; `p_rambam_old` (yesh in `get_old_husband`, per own words, maskana) [plain-text condition, not read: 'where he was not left dying, since most dying people die']; `p_rambam_plague` (yesh in `house_plague`, per own words, maskana) *(model-inferred)*; `p_rambam_produce` (safek in `produce_set_aside`, per own words, maskana); `p_rambam_raped` (yesh in `raped_after_betrothal`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'where she is certain and the husband can only say 'perhaps'']; `p_rambam_reports` (yesh in `wife_reports_deaths`, per own words, maskana) [plain-text condition, not read: 'if her report takes her out of that status she is not believed, but she still needs chalitza']; `p_rambam_simanim` (yesh in `unchecked_simanim`, per own words, maskana); `p_rambam_son` (yesh in `son_abroad`, per own words, maskana); `p_rambam_spot` (safek in `bright_spot`, per own words, maskana); `p_rambam_touched` (ein in `touched_at_night`, per own words, maskana) [plain-text condition, not read: 'unless the person was seen alive that evening; then the one who touched is pure, as with any doubt in the public domain']; `p_rambam_wolf` (yesh in `wolf_innards`, per own words, maskana); `p_rambam_woman` (safek in `woman_sees_blood`, per own words, maskana).

Sources: Mishneh Torah, Heave Offerings 5:24; Mishneh Torah, Levirate Marriage and Release 6:22; Mishneh Torah, Divorce 12:23; Tosafot on Ketubot 26b:2:1; Mishneh Torah, Ownerless Property and Gifts 8:27; Mishneh Torah, Divorce 12:6; Mishneh Torah, Divorce 12:7; Mishneh Torah, Sales 20:14; Mishneh Torah, Ownerless Property and Gifts 9:22; Maggid Mishneh on Mishneh Torah, Ownerless Property and Gifts 9:22:1; Mishneh Torah, Heave Offerings 9:1; Mishneh Torah, Immersion Pools 10:6; Mishneh Torah, Divorce 6:28; Tosafot on Bava Batra 153b:1:1; Mishneh Torah, Defilement by Leprosy 14:5; Mishneh Torah, Heave Offerings 5:26; Mishneh Torah, Marriage 11:11; Mishneh Torah, Levirate Marriage and Release 3:13; Mishneh Torah, Levirate Marriage and Release 3:14; Mishneh Torah, Ritual Slaughter 1:13; Mishneh Torah, Ritual Slaughter 1:12; Mishneh Torah, Levirate Marriage and Release 3:17; Mishneh Torah, Defilement by Leprosy 2:9; Mishneh Torah, Other Sources of Defilement 18:14; Mishneh Torah, Ritual Slaughter 6:14; Mishneh Torah, Those Who Defile Bed or Seat 3:4; Mishneh Torah, Those Who Defile Bed or Seat 3:9.

### Rav Ashi, plain reading

Frame `rav_ashi/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {doubt}: fits as recorded
- {flaw}: fits if filled (1 value): `bar_shatya.flaw` = elsewhere
- {change}: fits if filled (1 value): `bar_shatya.change` = at_once
- {known}: fits if filled (1 value): `bogeret_found.known` = never
- {money}: fits if filled (1 value): `bar_shatya.money` = against

Rows: `p_ashi_bogeret` (ein in `bogeret_found`, per own words, maskana); `p_ashi_shatya` (yesh in `bar_shatya`, per own words, maskana) [plain-text condition, not read: 'land known to have been his fathers'; otherwise he may have bought it, too, while insane'].

Sources: Kiddushin 79b:9; Ketubot 20a:4; Yevamot 31a:12.

### Rema (R. Moshe Isserles), plain reading

Frame `rema/plain`. 8 rows count, 7 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {doubt}: fits if filled (1 value): `sick_donor.doubt` = future
- {known}: fits if filled (1 value): `sick_donor.known` = never
- {money}: fits if filled (3 values): `bar_shatya.money` = none, `son_abroad_estate.money` = none, `witness_found_unfit.money` = none
- {flaw}: fits if filled (7 values): `bar_shatya.flaw` = one, `sick_donor.flaw` = elsewhere, `slaughterer_found_ignorant.flaw` = one, `son_abroad_estate.flaw` = one, `unchecked_simanim.flaw` = one, `vessel_of_forbidden_egg.flaw` = one, `witness_found_unfit.flaw` = one
- {change}: fits if filled (8 values): `bar_shatya.change` = at_once, `sick_donor.change` = due_today, `slaughterer_found_ignorant.change` = at_once, `son_abroad_estate.change` = at_once, `unchecked_simanim.change` = at_once, `vessel_of_forbidden_egg.change` = at_once, `witness_found_unfit.change` = at_once, `wolf_innards.change` = at_once

Rows: `p_rema_donor` (ein in `sick_donor`, per own words, maskana) *(model-inferred)*; `p_rema_estate` (yesh in `son_abroad_estate`, per own words, maskana); `p_rema_shatya` (yesh in `bar_shatya`, per own words, maskana) [plain-text condition, not read: 'land; movables stay with whoever holds them']; `p_rema_simanim` (yesh in `unchecked_simanim`, per own words, maskana); `p_rema_slaughterer` (yesh in `slaughterer_found_ignorant`, per own words, maskana) [plain-text condition, not read: 'the slaughterer once received authorization; otherwise all that was slaughtered is forbidden']; `p_rema_vessel` (yesh in `vessel_of_forbidden_egg`, per own words, maskana); `p_rema_witness` (yesh in `witness_found_unfit`, per own words, maskana) [plain-text condition, not read: 'until it is known that he sinned before he testified']; `p_rema_wolf` (yesh in `wolf_innards`, per own words, maskana) [plain-text condition, not read: 'only where the flaw could have arisen after the slaughter'].

Sources: Shulchan Arukh, Choshen Mishpat 251:2; Beit Yosef, Choshen Mishpat 251:3:1; Shulchan Arukh, Choshen Mishpat 280:7; Shulchan Arukh, Choshen Mishpat 235:21; Shulchan Arukh, Yoreh De'ah 25:3; Shulchan Arukh, Yoreh De'ah 1:1; Shulchan Arukh, Yoreh De'ah 107:1; Shulchan Arukh, Choshen Mishpat 34:23; Shulchan Arukh, Yoreh De'ah 50:1.

### Shammai the Elder, plain reading, taking the alternative `p_shammai_woman`

Frame `shammai/plain #p_shammai_woman`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `flaw`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {flaw}: fits as recorded
- {change}: fits if filled (1 value): `woman_sees_blood.change` = at_once

Rows: `p_shammai_mikveh` (ein in `mikveh_short`, per the Gemara, maskana) [where flaw is two]; `p_shammai_woman` (yesh in `woman_sees_blood`, per the Gemara, contested) [where flaw is one].

Sources: Niddah 2b:3; Niddah 2b:8; Niddah 2a:1; Niddah 2a:6.

### Shmuel, plain reading

Frame `shmuel/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `flaw`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {flaw}: fits as recorded
- {question}: fits as recorded *(degenerate)*
- {change}: fits as recorded
- {known}: fits if filled (1 value): `bogeret_found.known` = never

Rows: `p_shmuel_barrel` (ein in `wine_vinegar`, per the Gemara, maskana) [where flaw is two]; `p_shmuel_bogeret` (safek in `bogeret_found`, per own words, maskana) [where flaw is one]; `p_shmuel_mikveh` (ein in `mikveh_short`, per the Gemara, maskana) [where flaw is two].

Sources: Kiddushin 79a:16; Kiddushin 79a:18; Kiddushin 79a:5; Kiddushin 79a:7; Kiddushin 79a:11; Kiddushin 79a:8; Kiddushin 79a:9.

### Shmuel, as Rashi reads it

Frame `shmuel/rashi`. 4 rows count, 5 clashing pairs. Features named in its rows' conditions: `flaw`.
Under those features: fits if filled: `cow_for_donkey.flaw` = elsewhere.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {flaw}: fits if filled (1 value): `cow_for_donkey.flaw` = elsewhere
- {question}: fits as recorded *(degenerate)*
- {change}: fits if filled (1 value): `cow_for_donkey.change` = at_once
- {known, money}: fits if filled (2 values): `bogeret_found.known` = never, `cow_for_donkey.money` = against

Rows: `p_shmuel_barrel` (ein in `wine_vinegar`, per the Gemara, maskana) [where flaw is two]; `p_shmuel_bogeret` (safek in `bogeret_found`, per own words, maskana) [where flaw is one]; `p_shmuel_donkey_rashi` (yesh in `cow_for_donkey`, per Rashi, contested) [plain-text condition, not read: 'where the doubt arose in the cow owner's domain']; `p_shmuel_mikveh` (ein in `mikveh_short`, per the Gemara, maskana) [where flaw is two].

Sources: Kiddushin 79a:16; Kiddushin 79a:18; Kiddushin 79a:5; Kiddushin 79a:7; Kiddushin 79a:11; Rashi on Ketubot 76b:9:2; Ketubot 76b:9; Beit Yosef, Choshen Mishpat 224:1:1; Kiddushin 79a:8; Kiddushin 79a:9.

### Shmuel, as Rif (R. Yitzchak Alfasi) reads it

Frame `shmuel/rif`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `flaw`.
Under those features: fits if filled: `cow_for_donkey.flaw` = elsewhere.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {flaw}: fits if filled (1 value): `cow_for_donkey.flaw` = elsewhere
- {question}: fits as recorded *(degenerate)*
- {change}: fits if filled (1 value): `cow_for_donkey.change` = at_once
- {known}: fits if filled (1 value): `bogeret_found.known` = never

Rows: `p_shmuel_barrel` (ein in `wine_vinegar`, per the Gemara, maskana) [where flaw is two]; `p_shmuel_bogeret` (safek in `bogeret_found`, per own words, maskana) [where flaw is one]; `p_shmuel_donkey_rif` (ein in `cow_for_donkey`, per Rif (R. Yitzchak Alfasi), contested) [plain-text condition, not read: 'where the doubt arose in the donkey owner's domain']; `p_shmuel_mikveh` (ein in `mikveh_short`, per the Gemara, maskana) [where flaw is two].

Sources: Kiddushin 79a:16; Kiddushin 79a:18; Kiddushin 79a:5; Kiddushin 79a:7; Kiddushin 79a:11; Beit Yosef, Choshen Mishpat 224:1:1; Ketubot 76b:9; Kiddushin 79a:8; Kiddushin 79a:9.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 17 rows count, 66 clashing pairs. Features named in its rows' conditions: `doubt`, `change`, `known`.
Under those features: fits if filled: `cheese_from_trefa.change` = at_once, `cow_for_donkey.change` = due_today, `cowife_doubtful_divorce.change` = due_today, `doubtful_eruv.change` = at_once, `doubtful_immersion.change` = at_once, `raped_after_betrothal.change` = at_once, `unchecked_simanim.change` = at_once, `wife_reports_deaths.doubt` = feared, `wolf_innards.change` = at_once.
Plain-text splits it cannot place: `p_sa_knife`, `p_sa_blemishes`, `p_sa_siege`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {doubt, change}: fits if filled (9 values): `cheese_from_trefa.change` = at_once, `cow_for_donkey.change` = due_today, `cowife_doubtful_divorce.change` = due_today, `doubtful_eruv.change` = at_once, `doubtful_immersion.change` = at_once, `raped_after_betrothal.change` = at_once, `unchecked_simanim.change` = at_once, `wife_reports_deaths.doubt` = feared, `wolf_innards.change` = at_once
- {change, known}: fits if filled (16 values): `bogeret_found.known` = never, `cheese_from_trefa.change` = at_once, `cow_for_donkey.change` = gradual, `cowife_doubtful_divorce.change` = due_today, `donor_died.change` = at_once, `doubtful_eruv.change` = at_once, `doubtful_immersion.change` = at_once, `fringes_on_shabbat.change` = at_once, `get_old_husband.change` = at_once, `raped_after_betrothal.change` = at_once, `son_abroad.change` = at_once, `two_say_dead.change` = due_today, `two_say_divorced.change` = at_once, `unchecked_simanim.change` = at_once, `wife_reports_deaths.change` = at_once, `wolf_innards.change` = at_once
- {question, doubt, known}: fits if filled (3 values): `raped_after_betrothal.known` = never, `unchecked_simanim.question` = issur, `wife_reports_deaths.doubt` = feared
- {question, doubt, money}: fits if filled (3 values): `cow_for_donkey.money` = none, `unchecked_simanim.question` = issur, `wife_reports_deaths.doubt` = feared
- {question, flaw}: fits if filled (12 values): `cow_for_donkey.flaw` = one, `cowife_doubtful_divorce.flaw` = two, `donor_died.flaw` = elsewhere, `doubtful_immersion.flaw` = elsewhere, `fringes_on_shabbat.question` = issur, `get_old_husband.flaw` = elsewhere, `raped_after_betrothal.flaw` = elsewhere, `son_abroad.flaw` = elsewhere, `two_say_dead.flaw` = two, `two_say_divorced.flaw` = elsewhere, `unchecked_simanim.question` = issur, `wife_reports_deaths.flaw` = elsewhere
- {question, change}: fits if filled (12 values): `cow_for_donkey.change` = due_today, `cowife_doubtful_divorce.change` = gradual, `donor_died.change` = at_once, `doubtful_immersion.change` = at_once, `fringes_on_shabbat.question` = issur, `get_old_husband.change` = at_once, `raped_after_betrothal.change` = at_once, `son_abroad.change` = at_once, `two_say_dead.change` = gradual, `two_say_divorced.change` = at_once, `unchecked_simanim.question` = issur, `wife_reports_deaths.change` = at_once
- {flaw, change}: fits if filled (17 values): `cheese_from_trefa.flaw` = elsewhere, `cow_for_donkey.flaw` = two, `cowife_doubtful_divorce.change` = gradual, `cowife_doubtful_divorce.flaw` = one, `donor_died.flaw` = elsewhere, `doubtful_eruv.change` = at_once, `doubtful_immersion.flaw` = elsewhere, `fringes_on_shabbat.flaw` = elsewhere, `get_old_husband.flaw` = elsewhere, `raped_after_betrothal.flaw` = elsewhere, `son_abroad.flaw` = elsewhere, `two_say_dead.change` = gradual, `two_say_dead.flaw` = one, `two_say_divorced.flaw` = elsewhere, `unchecked_simanim.flaw` = elsewhere, `wife_reports_deaths.flaw` = elsewhere, `wolf_innards.change` = at_once
- {flaw, known}: fits if filled (17 values): `bogeret_found.known` = never, `cheese_from_trefa.flaw` = elsewhere, `cheese_from_trefa.known` = never, `cow_for_donkey.flaw` = two, `cowife_doubtful_divorce.flaw` = elsewhere, `donor_died.flaw` = elsewhere, `donor_died.known` = never, `doubtful_immersion.flaw` = one, `fringes_on_shabbat.flaw` = one, `get_old_husband.flaw` = one, `raped_after_betrothal.flaw` = elsewhere, `raped_after_betrothal.known` = never, `son_abroad.flaw` = one, `two_say_dead.flaw` = elsewhere, `two_say_divorced.flaw` = one, `unchecked_simanim.flaw` = one, `wife_reports_deaths.flaw` = one

Rows: `p_sa_bogeret` (ein in `bogeret_found`, per own words, maskana) [where change is due_today]; `p_sa_cheese` (yesh in `cheese_from_trefa`, per own words, maskana) [plain-text condition, not read: 'a defect that could have arisen just now; if it was surely there before the milking, all the cheese is forbidden']; `p_sa_cowife` (safek in `cowife_doubtful_divorce`, per own words, maskana); `p_sa_dead` (safek in `two_say_dead`, per own words, maskana) [plain-text condition, not read: 'if she married one of the witnesses to the death and says she is sure of it, she need not leave']; `p_sa_died` (yesh in `donor_died`, per own words, maskana); `p_sa_divorced` (yesh in `two_say_divorced`, per own words, maskana) [where doubt is witnesses_clear]; `p_sa_donkey` (ein in `cow_for_donkey`, per own words, maskana) [plain-text condition, not read: 'the one in whose domain the doubt arose must bring proof']; `p_sa_eruv` (yesh in `doubtful_eruv`, per own words, maskana) [where known is yes]; `p_sa_fringes` (yesh in `fringes_on_shabbat`, per own words, maskana); `p_sa_immersion` (yesh in `doubtful_immersion`, per own words, maskana); `p_sa_mikveh` (ein in `mikveh_short`, per own words, maskana); `p_sa_old` (yesh in `get_old_husband`, per own words, maskana) [plain-text condition, not read: 'where he was not left dying, since most dying people die']; `p_sa_raped` (yesh in `raped_after_betrothal`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'where she is certain and the husband can only say 'perhaps'']; `p_sa_reports` (yesh in `wife_reports_deaths`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'if her report takes her out of that status she is not believed, but she still needs chalitza; for one who left with no child, only if she was already unfit to marry a priest or says the son died in a cave, with no one there to testify; otherwise she waits for witnesses']; `p_sa_simanim` (yesh in `unchecked_simanim`, per own words, maskana) *(model-inferred)*; `p_sa_son` (yesh in `son_abroad`, per own words, maskana); `p_sa_wolf` (yesh in `wolf_innards`, per own words, maskana).

Sources: Shulchan Arukh, Even HaEzer 37:5; Beit Yosef, Even HaEzer 37:6:1; Shulchan Arukh, Yoreh De'ah 81:2; Shulchan Arukh, Even HaEzer 173:6; Shulchan Arukh, Even HaEzer 17:42; Tosafot on Ketubot 26b:2:1; Shulchan Arukh, Choshen Mishpat 251:2; Shulchan Arukh, Even HaEzer 152:3; Shulchan Arukh, Choshen Mishpat 224:1; Shulchan Arukh, Orach Chayim 394:1; Shulchan Arukh, Orach Chayim 13:2; Shulchan Arukh, Yoreh De'ah 201:71; Shulchan Arukh, Even HaEzer 141:68; Tosafot on Bava Batra 153b:1:1; Shulchan Arukh, Even HaEzer 68:9; Shulchan Arukh, Even HaEzer 156:11; Shulchan Arukh, Even HaEzer 156:12; Shulchan Arukh, Yoreh De'ah 25:1; Shulchan Arukh, Even HaEzer 157:10; Shulchan Arukh, Yoreh De'ah 25:3.

### Tosafot, plain reading

Frame `tosafot/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `change`, `known`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {change}: fits if filled (1 value): `cheese_from_trefa.change` = due_today *(degenerate)*
- {doubt}: fits as recorded
- {flaw}: fits if filled (2 values): `cheese_from_trefa.flaw` = one, `house_plague.flaw` = elsewhere *(degenerate)*

Rows: `p_tosafot_cheese` (ein in `cheese_from_trefa`, per own words, maskana) [where known is never]; `p_tosafot_mikveh` (ein in `mikveh_short`, per own words, maskana) [where change is gradual]; `p_tosafot_plague` (yesh in `house_plague`, per own words, maskana) [where change is at_once].

Sources: Tosafot on Niddah 2b:1:1; Tosafot on Chullin 10b:8:1; Tosafot on Niddah 2b:8:1.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `cow_for_donkey.flaw` | elsewhere | 4 | `rambam/plain`, `rambam/maggid_mishneh`, `shmuel/rashi`, `shmuel/rif` |
| `bright_spot.flaw` | one | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `cowife_doubtful_divorce.flaw` | one | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `donor_died.flaw` | one | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `get_before_death.flaw` | elsewhere | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `get_old_husband.flaw` | elsewhere | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `house_plague.flaw` | elsewhere | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `produce_set_aside.flaw` | one | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `raped_after_betrothal.flaw` | one | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `sick_donor.flaw` | elsewhere | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `son_abroad.flaw` | elsewhere | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `touched_at_night.flaw` | two | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `two_say_dead.flaw` | one | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `two_say_divorced.flaw` | elsewhere | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `unchecked_simanim.question` | issur | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `wife_reports_deaths.flaw` | elsewhere | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `cheese_from_trefa.change` | at_once | 1 | `shulchan_arukh/plain` |
| `cheese_from_trefa.change` | due_today | 1 | `tosafot/plain` |
| `cow_for_donkey.change` | due_today | 1 | `shulchan_arukh/plain` |
| `cowife_doubtful_divorce.change` | due_today | 1 | `shulchan_arukh/plain` |
| `doubtful_eruv.change` | at_once | 1 | `shulchan_arukh/plain` |
| `doubtful_immersion.change` | at_once | 1 | `shulchan_arukh/plain` |
| `produce_set_aside.flaw` | elsewhere | 1 | `chachamim_mikveh/r_elazar` |
| `raped_after_betrothal.change` | at_once | 1 | `shulchan_arukh/plain` |
| `sick_donor.doubt` | future | 1 | `rema/plain` |
| `unchecked_simanim.change` | at_once | 1 | `shulchan_arukh/plain` |
| `wife_reports_deaths.doubt` | feared | 1 | `shulchan_arukh/plain` |
| `wolf_innards.change` | at_once | 1 | `shulchan_arukh/plain` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_mishna_cowife_rabba` (yesh in `cowife_doubtful_divorce`, per Rabba, rejected) in `mishna_yevamot_30b/rabba` (the reading names no feature, so tested on the whole schema: `question`, `doubt`, `flaw`, `change`, `known`, `money`): fits with the other rows of that reading. Sources: Yevamot 30b:9; Yevamot 30b:10.
- `p_rava_hour_first` (ein in `get_before_death`, per own words, rejected) in `rava/plain` (the reading names no feature, so tested on the whole schema: `question`, `doubt`, `flaw`, `change`, `known`, `money`): fits with the other rows of that reading. Sources: Gittin 28b:1.
- `p_shammai_barrel` (safek in `wine_vinegar`, per the Gemara, hava_amina) [where flaw is two] in `shammai/plain #p_shammai_woman` (tested on the features that reading names: `flaw`): conflicts with that reading whatever the unknown values: `p_shammai_barrel` (safek) against `p_shammai_mikveh` (ein). Sources: Niddah 2b:9; Niddah 2b:10; Niddah 2b:11; Niddah 2b:14; Niddah 2b:16; Niddah 2b:3; Niddah 2b:8.
- `p_shmuel_donkey_yehuda` (ein in `cow_for_donkey`, per Rav Yehuda, rejected) in `shmuel/rav_yehuda` (tested on the features that reading names: `flaw`): conflicts with that reading unless unknown values are filled: `cow_for_donkey.flaw` = elsewhere. Sources: Ketubot 76a:5.
- `p_tarfon_mikveh` (yesh in `mikveh_short`, per own words, rejected) in `r_tarfon/plain` (the reading names no feature, so tested on the whole schema: `question`, `doubt`, `flaw`, `change`, `known`, `money`): fits with the other rows of that reading. Sources: Kiddushin 66b:2; Kiddushin 66b:6.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'a defect that could have arisen just now; if it was surely there before the milking, all the cheese is forbidden': `p_sa_cheese`.
- 'after a severe impurity the person stays impure; after a light one they are pure': `p_meir_immersion`.
- 'after a severe impurity the person stays impure; after a light, rabbinic one the doubt is pure': `p_rambam_immersion`.
- 'after a severe impurity; after a light, rabbinic one the person is pure even if the mikveh is later found short': `p_rambam_mikveh`.
- 'for all the time after the first day': `p_elazar_produce_yannai`.
- 'for the time more than a day before he checked; for that last day he must separate again out of doubt': `p_elazar_produce_yochanan`.
- 'her body's status is followed when the blemishes are found in the husband's house, not when they are found in her father's': `p_meir_blemishes_rava`.
- 'her body's status is followed when the claim is hers, not when it is her father's': `p_meir_blemishes_ashi`.
- 'if her report takes her out of that status she is not believed, but she still needs chalitza': `p_mishna_reports`, `p_rambam_reports`.
- 'if her report takes her out of that status she is not believed, but she still needs chalitza; for one who left with no child, only if she was already unfit to marry a priest or says the son died in a cave, with no one there to testify; otherwise she waits for witnesses': `p_sa_reports`.
- 'if she married one of the witnesses to the death and says she is sure of it, she need not leave': `p_rambam_dead`, `p_sa_dead`.
- 'land known to have been his fathers'; otherwise he may have bought it, too, while insane': `p_ashi_shatya`.
- 'land; movables stay with whoever holds them': `p_rema_shatya`.
- 'one witness against one': `p_yochanan_divorced_abaye`.
- 'only where the flaw could have arisen after the slaughter': `p_rema_wolf`.
- 'presumed alive while the danger is open (a siege, a storm, a trial); once the city is captured, the ship lost or the sentence passed, the stringencies of both living and dead apply': `p_parta_siege`.
- 'presumed alive while the danger is open; once the city is captured or the ship lost, or he goes out to be executed by a gentile court, the stringencies of both living and dead apply': `p_rambam_siege`.
- 'presumed alive while the danger is open; once the city is captured or the ship lost, or he goes out to be executed, the stringencies of both living and dead apply': `p_sa_siege`.
- 'the animal stays forbidden, as a doubtful nevela, where nothing else explains the nick (1:24); its status is set aside where he broke a bone or wood with the knife before checking it, or lost the knife (1:25)': `p_rambam_knife`.
- 'the animal stays forbidden, as a nevela, where nothing else explains the nick (18:1); its status is set aside where he broke bones with the knife (18:15), or lost it before checking and later found it nicked (18:13)': `p_sa_knife`.
- 'the husband is presumed alive if old but short of eighty, or sick, since most sick people live; not if he has reached eighty or is dying, since most dying people die': `p_rava_old`.
- 'the husband must bring proof if the blemishes are found in his house, the father if they are found in his': `p_rambam_blemishes`, `p_sa_blemishes`.
- 'the one in whose domain the doubt arose must bring proof': `p_rambam_donkey`, `p_sa_donkey`.
- 'the slaughterer once received authorization; otherwise all that was slaughtered is forbidden': `p_rema_slaughterer`.
- 'the witnesses came before she married; if they came after, she need not leave': `p_menachem_dead`, `p_menachem_divorced`.
- 'two pairs of witnesses contradict each other': `p_meir_eruv_rabba`.
- 'unless the person was seen alive that evening; then the one who touched is pure, as with any doubt in the public domain': `p_rambam_touched`.
- 'until it is known that he sinned before he testified': `p_rema_witness`.
- 'when he is healthy now': `p_natan_donor`.
- 'where he was not left dying, since most dying people die': `p_rambam_old`, `p_sa_old`.
- 'where she is certain and the husband can only say 'perhaps'': `p_rambam_raped`, `p_sa_raped`.
- 'where the doubt arose in the cow owner's domain': `p_shmuel_donkey_rashi`.
- 'where the doubt arose in the donkey owner's domain': `p_shmuel_donkey_rif`.
