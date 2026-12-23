# Logic check for מתוך שהותרה לצורך (`mitoch`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `question`, what is asked? (torah: does Torah law forbid it: is he lashed? (לוקה); outright: may he do it to begin with? (לכתחלה)), `work`, which work is it? (carrying: carrying out (הוצאה); kindling: kindling (הבערה); cooking: cooking or baking (בישול, אפייה); slaughter: slaughter, or a wound (שחיטה, חבורה); extinguishing: putting out a fire (כיבוי); building: building (בנין)), `need`, what need is there, other than food? (blank where disputed) (some: some need or enjoyment of the day (צורך היום קצת); mitzvah: a mitzvah of the day (לצורך מצוה); heaven: an offering for Heaven (צורך גבוה); forbidden: to eat what is forbidden to him; later: for after the festival (לצורך חול); none: none (שלא לצורך כלל)), `common`, who enjoys such a thing? (blank where disputed) (everyone: everyone (שוה לכל נפש); not_everyone: not everyone (אינו שוה לכל נפש)), `for_whom`, whom is it done for? (jew: a Jew; gentile: a gentile; animal: an animal).
Rows the text only raises (certainty: possible), left out of every reading: `p_bs_child_rabba`, `p_bh_child_rabba`, `p_chananel_stroll`, `p_dibrot_stroll`, `p_ma_ball`, `p_papi_stroll`, `p_ran_stones`, `p_rif_stones_ran`, `p_rashi_vessels`, `p_ran_vessels`, `p_rif_vessels_ran`, `p_bh_offering_rabba`, `p_rashba_offering`, `p_baraita_nerve`, `p_rashba_nerve`, `p_rabba_nerve_teacher2`, `p_rashi_weekday_ran`, `p_rambam_weekday_lm`, `p_papi_intercourse_tosafot`, `p_papi_intercourse_tosafot2`, `p_nachman_fruit_lm`, `p_huna_fruit_lm`, `p_raavad_feet`, `p_sa_feet`, `p_ran_bonfire_sh`, `p_maharil_winter`, `p_rema_winter`, `p_akiva_chametz_sh`, `p_akiva_chametz_py`, `p_tam_chametz`, `p_meiri_found`, `p_rambam_found`, `p_ma_found`, `p_rambam_sacred_lm`, `p_sa_extinguish`, `p_rambam_gentile`, `p_rambam_gentile_maggid`, `p_ran_dead`, `p_gra_dead`, `p_rambam_house_py`, `p_meiri_house`, `p_abuhav_wood`, `p_ma_wood`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

None.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_animals_sa_gentile`** (Shulchan Arukh (R. Yosef Karo); raised by Mishnah Berurah (R. Yisrael Meir Kagan); outcome answered): `p_sa_animals` (yesh in `for_animals`, per Vilna Gaon (Be'ur HaGra), maskana) vs `p_sa_gentile` (ein in `for_gentile`, per own words, maskana) *(model-inferred)* [where for_whom is gentile]. The map records an answer. Features: recorded case values part the two ends on `for_whom`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_sa_animals`, {for_whom} fits if unknown values are filled. In the whole reading of `p_sa_gentile`, {for_whom} fits if unknown values are filled. Recorded answer: Perhaps for animals he relied on the Rishonim who rule like R. Akiva, that work may be done for them. Sources: Biur Halacha 512:1:1; Beur HaGra on Shulchan Arukh, Orach Chayim 512:3:1; Shulchan Arukh, Orach Chayim 518:2.
- **`l_carcass_lamp`** (R. Yochanan; raised by Sha'ar HaMelekh; outcome open): `p_yochanan_carcass` (yesh in `carcass_meat`, per own words, maskana) vs `p_yochanan_lamp` (safek in `idle_lamp`, per Penei Yehoshua, maskana). The map records it as left standing (teyuvta, open or teiku). Features: recorded case values part the two ends on `question`, `work`, `need`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_yochanan_carcass`, {question, work, need} (tested together) fits as recorded. In the whole reading of `p_yochanan_lamp`, {question, work, need} (tested together) fits as recorded. Recorded answer: In the Yerushalmi itself R. Yochanan says the rule of cooking and will not permit the idle lamp. He asks it against the Maggid Mishneh, who sets the Bavli against the Yerushalmi, and leaves it: it can be settled only with strain. Sources: Sha'ar HaMelekh on Mishneh Torah, Rest on a Holiday 1:4:1; Jerusalem Talmud Beitzah 1:3:2; Penei Yehoshua on Beitzah 23a:3; Jerusalem Talmud Beitzah 5:2:16.
- **`l_carcass_plow`** (R. Yochanan; raised by R. Ba bar Mamal (Yerushalmi); outcome answered): `p_yochanan_carcass` (yesh in `carcass_meat`, per own words, maskana) vs `p_yochanan_plow` (ein in `carcass_meat`, per R. Ila'a (R. Ela), contested) [plain-text condition, not read: 'for a work that was never permitted in its usual way, such as plowing']. The map records an answer. Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: The plowing that a festival allows is not done in the usual way, so nothing is carried over from it. Sources: Jerusalem Talmud Beitzah 1:3:2; Sha'ar HaMelekh on Mishneh Torah, Rest on a Holiday 1:4:1.
- **`l_extinguish_intercourse`** (Tosafot; raised by Ri (R. Yitzchak of Dampierre); outcome answered): `p_tosafot_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [where work is extinguishing] vs `p_tosafot_intercourse` (yesh in `intercourse`, per own words, maskana) [where need is some/mitzvah]. The map records an answer. Features: recorded case values part the two ends on `work`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_tosafot_extinguish`, {work} does not fit. In the whole reading of `p_tosafot_intercourse`, {work} does not fit. Recorded answer: First intercourse is a mitzvah and so a need of the day. And putting out a lamp only serves the act: that is forbidden even for food. Sources: Tosafot on Ketubot 7a:7:1; Tosafot on Beitzah 23a:1:1.
- **`l_extinguish_rashba`** (Rashba (R. Shlomo b. Aderet); raised by Rashba (R. Shlomo b. Aderet); outcome answered): `p_rashba_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [plain-text condition, not read: 'where the act is not part of the enjoyment itself'] vs `p_rashba_intercourse` (yesh in `intercourse`, per own words, maskana) [where common is everyone]. The map records an answer. Features: recorded case values part the two ends on `need`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rashba_extinguish`, {need} does not fit. In the whole reading of `p_rashba_intercourse`, {need} does not fit. Recorded answer: The wound is part of the act. The lamp is something apart from it. Sources: Rashba on Beitzah 22a:1; Rashba on Ketubot 7a:4.
- **`l_extinguish_rosh`** (Rosh (R. Asher b. Yechiel); raised by Rosh (R. Asher b. Yechiel); outcome answered): `p_rosh_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [plain-text condition, not read: 'where there is no such mitzvah, or where the act only serves the need'] vs `p_rosh_intercourse` (yesh in `intercourse`, per own words, maskana) [where need is some/mitzvah]. The map records an answer. Features: recorded case values part the two ends on `work`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_rosh_extinguish`, {work} does not fit. In the whole reading of `p_rosh_intercourse`, {work} does not fit. Recorded answer: The same two answers. Sources: Rosh on Beitzah 2:19:1; Rosh on Beitzah 1:18:2.
- **`l_gentile_sa_vessels`** (Shulchan Arukh (R. Yosef Karo); raised by Mishnah Berurah (R. Yisrael Meir Kagan); outcome answered): `p_sa_gentile` (ein in `for_gentile`, per own words, maskana) *(model-inferred)* [where for_whom is gentile] vs `p_sa_vessels` (yesh in `vessels`, per Vilna Gaon (Be'ur HaGra), contested). A reader's own row replaces one end (`p_sa_vessels_bh`). Features: the recorded values do not part the ends. The smallest fill found that would: `for_gentile.need` = forbidden (not recorded; other unrecorded values may also part them). Recorded answer: He gives up the reading: for vessels too the Shulchan Arukh keeps a ban of the Sages, and so for a gentile. A first answer, that a gentile's need is worse than none, he calls forced: 'ודוחק הוא'. Sources: Biur Halacha 518:1:1; Shulchan Arukh, Orach Chayim 518:2; Beur HaGra on Shulchan Arukh, Orach Chayim 518:1:2.
- **`l_incense_papi`** (Rav Papa; raised by Rav Papi; outcome answered): `p_papa_intercourse` (yesh in `intercourse`, per own words, maskana) [where common is everyone] vs `p_papa_incense` (ein in `incense`, per own words, maskana) [where common is not_everyone]. The map records an answer. Features: recorded case values part the two ends on `common`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_papa_intercourse`, {common} fits as recorded. In the whole reading of `p_papa_incense`, {common} fits as recorded. Recorded answer: The verse on food sets the limit. Everyone enjoys the first, and incense is for the few. Sources: Ketubot 7a:5; Ketubot 7a:6.
- **`l_lamp_yochanan`** (R. Yochanan; raised by Maggid Mishneh (R. Vidal of Tolosa); outcome answered): `p_yochanan_lamp` (safek in `idle_lamp`, per Penei Yehoshua, maskana) vs `p_yochanan_nerve` (yesh in `nerve_milk`, per the Gemara, maskana). The map records an answer. Features: recorded case values part the two ends on `question`, `need`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_yochanan_lamp`, {question, need} (tested together) fits as recorded. In the whole reading of `p_yochanan_nerve`, {question, need} (tested together) fits as recorded. Recorded answer: The Rambam follows the Bavli, where R. Yochanan says the rule of kindling as of carrying. So he does not reconcile the two sayings; he chooses. Sources: Maggid Mishneh on Mishneh Torah, Rest on a Holiday 1:4:1; Penei Yehoshua on Beitzah 23a:3; Jerusalem Talmud Beitzah 5:2:16; Beitzah 12a:10; Beitzah 12b:2.
- **`l_offering_verse`** (Beit Hillel; raised by Tosafot; outcome answered): `p_bh_offering` (yesh in `freewill_offering`, per R. Yitzchak bar Avdimi, maskana) vs `p_bh_offering_verse` (not_this_principle in `freewill_offering`, per Tosafot, maskana). One end rests on something other than this principle, so there is no stance there to compare. Recorded answer: The rule lifts the ban that carries lashes. The verse brings back only what it says, the positive command, so he is not lashed. Sources: Tosafot on Beitzah 12a:3:1; Beitzah 12a:4.

## 3. Readings with clashing rows

55 readings with rows whose stances clash; 60 hold one stance throughout (or have one row).

### Ba'al HaMaor (R. Zerachya HaLevi), plain reading

Frame `baal_hamaor/plain`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `question`, `need`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits as recorded *(degenerate)*
- {question, work}: fits as recorded *(degenerate)*
- {common}: fits if filled (2 values): `freewill_offering.common` = everyone, `stones.common` = not_everyone

Rows: `p_maor_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_maor_nerve` (yesh in `nerve_milk`, per own words, maskana) [where question is torah]; `p_maor_offering` (yesh in `freewill_offering`, per own words, maskana) [where question is torah]; `p_maor_stones` (ein in `stones`, per own words, maskana) [where need is none/later].

Sources: HaMaor HaKatan on Beitzah 5b:1.

### Beit Yosef (R. Yosef Karo), plain reading

Frame `beit_yosef/plain`. 2 rows count, 2 clashing pairs. Features named in its rows' conditions: `question`, `need`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded

Rows: `p_beit_yosef_stones` (yesh in `stones`, per own words, maskana) [where question is torah]; `p_by_vessels` (split in `vessels`, per own words, maskana) [yesh where question is torah; ein where question is outright, need is none/later].

Sources: Beit Yosef, Orach Chayim 518:3:1.

### Magen Avraham (R. Avraham Gombiner), plain reading

Frame `magen_avraham/plain`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `work`, `need`, `common`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work, need}: fits as recorded *(degenerate)*
- {work, common}: fits if filled (3 values): `food_works.common` = not_everyone, `synagogue_lamp.common` = everyone, `weekday_baking.common` = everyone *(degenerate)*
- {question, need}: fits as recorded
- {for_whom}: fits if filled (2 values): `food_works.for_whom` = animal, `synagogue_lamp.for_whom` = animal

Rows: `p_ma_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [where work is extinguishing]; `p_ma_synagogue` (yesh in `synagogue_lamp`, per own words, maskana) [plain-text condition, not read: 'but not to fireworks on Simchat Torah, which not everyone enjoys']; `p_ma_tobacco` (ein in `tobacco`, per own words, maskana) *(model-inferred)* [where common is not_everyone]; `p_ma_weekday` (ein in `weekday_baking`, per own words, maskana) [where need is none/later]; `p_ma_works` (yesh in `food_works`, per own words, maskana) [where need is some/mitzvah].

Sources: Magen Avraham 507:8; Magen Avraham 514:20; Magen Avraham 514:13; Magen Avraham 514:4; Magen Avraham 518:1.

### Maharshal (Yam Shel Shlomo), as Magen Avraham (R. Avraham Gombiner) reads it

Frame `maharshal/magen_avraham`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits if filled (1 value): `money_key.need` = forbidden *(degenerate)*
- {for_whom}: fits if filled (2 values): `idle_lamp.for_whom` = gentile, `stroll_ball.for_whom` = animal *(degenerate)*
- {common}: fits if filled (3 values): `idle_lamp.common` = not_everyone, `money_key.common` = not_everyone, `stroll_ball.common` = everyone

Rows: `p_maharshal_key` (ein in `money_key`, per Magen Avraham (R. Avraham Gombiner), maskana) [plain-text condition, not read: 'for what serves neither food nor adornment']; `p_maharshal_lamp` (ein in `idle_lamp`, per Magen Avraham (R. Avraham Gombiner), maskana) [plain-text condition, not read: 'only for a lamp lit to show off his wealth']; `p_maharshal_stroll` (yesh in `stroll_ball`, per Magen Avraham (R. Avraham Gombiner), maskana).

Sources: Magen Avraham 518:2; Magen Avraham 514:12; Magen Avraham 518:1.

### Meiri (R. Menachem HaMeiri), plain reading

Frame `meiri/plain`. 15 rows count, 56 clashing pairs. Features named in its rows' conditions: `question`, `work`, `need`, `common`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work, common}: fits if filled (8 values): `burning_sacred.common` = not_everyone, `food_works.common` = everyone, `freewill_offering.common` = everyone, `idle_lamp.common` = everyone, `late_circumcision.common` = not_everyone, `stones.common` = not_everyone, `synagogue_lamp.common` = everyone, `weekday_baking.common` = not_everyone

Rows: `p_meiri_body` (ein in `water_for_body`, per own words, maskana) [where common is not_everyone]; `p_meiri_bonfire` (yesh in `bonfire`, per own words, maskana) [where common is everyone]; `p_meiri_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah, common is everyone]; `p_meiri_circ` (ein in `late_circumcision`, per own words, maskana) [where need is none/later]; `p_meiri_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [where work is extinguishing]; `p_meiri_incense` (ein in `incense`, per own words, maskana) [where common is not_everyone]; `p_meiri_intercourse` (yesh in `intercourse`, per own words, maskana) [where work is cooking/slaughter/carrying/kindling]; `p_meiri_lamp` (yesh in `idle_lamp`, per own words, maskana) [plain-text condition, not read: 'since it is of some need, and is something that everyone needs or enjoys']; `p_meiri_nerve` (yesh in `nerve_milk`, per own words, maskana) [where question is torah]; `p_meiri_offering` (yesh in `freewill_offering`, per own words, maskana) [where question is torah]; `p_meiri_sacred` (ein in `burning_sacred`, per own words, maskana) [where need is none/later]; `p_meiri_stones` (ein in `stones`, per own words, maskana) [where need is none/later]; `p_meiri_synagogue` (yesh in `synagogue_lamp`, per own words, maskana); `p_meiri_weekday` (ein in `weekday_baking`, per own words, maskana) [where need is none/later]; `p_meiri_works` (yesh in `food_works`, per own words, maskana) [where work is cooking/slaughter/carrying/kindling, need is some/mitzvah/heaven/forbidden].

Sources: Meiri on Beitzah 21b:13; Meiri on Beitzah 12a:6; Meiri on Shabbat 124a:6; Meiri on Shabbat 24b:11; Meiri on Beitzah 22b:11; Meiri on Beitzah 12a:2; Meiri on Beitzah 12a:8; Meiri on Beitzah 12a:7; Meiri on Beitzah 12a:10; Meiri on Pesachim 46b:1.

### Mishnah Berurah (R. Yisrael Meir Kagan), plain reading

Frame `mishnah_berurah/plain`. 12 rows count, 40 clashing pairs. Features named in its rows' conditions: `work`, `need`, `common`, `for_whom`.
Under those features: fits if filled: `food_works.common` = everyone, `for_gentile.need` = forbidden, `money_key.need` = forbidden.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {common}: fits if filled (8 values): `burning_sacred.common` = not_everyone, `food_works.common` = everyone, `for_gentile.common` = not_everyone, `found_chametz.common` = not_everyone, `idle_lamp.common` = not_everyone, `money_key.common` = not_everyone, `stones.common` = not_everyone, `the_dead.common` = everyone

Rows: `p_mb_body` (ein in `water_for_body`, per own words, maskana) *(model-inferred)* [where common is not_everyone]; `p_mb_bonfire` (yesh in `bonfire`, per own words, maskana) [where need is some/mitzvah, common is everyone]; `p_mb_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_mb_dead` (yesh in `the_dead`, per own words, maskana) [where need is some/mitzvah]; `p_mb_found` (ein in `found_chametz`, per own words, maskana) [where need is none/later]; `p_mb_gentile` (ein in `for_gentile`, per own words, maskana) [where for_whom is gentile]; `p_mb_key` (ein in `money_key`, per own words, maskana) [plain-text condition, not read: 'for fear of theft alone']; `p_mb_lamp` (ein in `idle_lamp`, per own words, maskana) [where need is none/later]; `p_mb_sacred` (ein in `burning_sacred`, per own words, maskana) [plain-text condition, not read: 'for a mitzvah that is not of that day']; `p_mb_stones` (ein in `stones`, per own words, maskana) [where need is none/later]; `p_mb_tobacco` (split in `tobacco`, per own words, maskana) *(model-inferred)* [yesh where common is everyone; ein where common is not_everyone]; `p_mb_works` (yesh in `food_works`, per own words, maskana) [where work is cooking/slaughter/carrying/kindling, need is some/mitzvah].

Sources: Mishnah Berurah 511:10; Biur Halacha 511:2:3; Mishnah Berurah 511:1; Mishnah Berurah 518:1; Mishnah Berurah 518:4; Mishnah Berurah 526:9; Mishnah Berurah 446:6; Biur Halacha 512:1:1; Mishnah Berurah 518:6; Biur Halacha 514:5:1; Biur Halacha 518:1:3; Biur Halacha 518:1:1; Biur Halacha 511:4:1.

### Rabbeinu Chananel, as Rashba (R. Shlomo b. Aderet) reads it

Frame `r_chananel/rashba`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `need`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits as recorded
- {question}: fits as recorded
- {common}: fits if filled (3 values): `stones.common` = not_everyone, `stroll_ball.common` = everyone, `weekday_baking.common` = not_everyone

Rows: `p_chananel_child` (yesh in `carry_child`, per own words, maskana); `p_chananel_stones` (ein in `stones`, per Rashba (R. Shlomo b. Aderet), maskana) [where need is none/later]; `p_chananel_stroll_rashba` (yesh in `stroll_ball`, per Rashba (R. Shlomo b. Aderet), contested) [where need is some/mitzvah]; `p_chananel_weekday` (ein in `weekday_baking`, per Rashba (R. Shlomo b. Aderet), maskana) [where need is none/later].

Sources: Rabbeinu Chananel on Beitzah 12a:5; Rabbeinu Chananel on Beitzah 12a:3; Rabbeinu Chananel on Beitzah 12a:2; Rashba on Beitzah 12a:3.

### R. Yochanan, as Penei Yehoshua reads it

Frame `r_yochanan/penei_yehoshua`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {need}: fits as recorded
- {common}: fits if filled (2 values): `carcass_meat.common` = everyone, `idle_lamp.common` = not_everyone
- {for_whom}: fits if filled (2 values): `carcass_meat.for_whom` = gentile, `idle_lamp.for_whom` = animal *(degenerate)*

Rows: `p_yochanan_carcass` (yesh in `carcass_meat`, per own words, maskana); `p_yochanan_lamp` (safek in `idle_lamp`, per Penei Yehoshua, maskana); `p_yochanan_nerve` (yesh in `nerve_milk`, per the Gemara, maskana).

Sources: Jerusalem Talmud Beitzah 1:3:2; Sha'ar HaMelekh on Mishneh Torah, Rest on a Holiday 1:4:1; Penei Yehoshua on Beitzah 23a:3; Jerusalem Talmud Beitzah 5:2:16; Beitzah 12a:10; Beitzah 12b:2.

### R. Yochanan, as R. Ila'a (R. Ela) reads it

Frame `r_yochanan/r_ilaa`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work}: fits as recorded
- {common}: fits if filled (1 value): `carcass_meat.common` = not_everyone
- {for_whom}: fits if filled (1 value): `carcass_meat.for_whom` = animal

Rows: `p_yochanan_nerve` (yesh in `nerve_milk`, per the Gemara, maskana); `p_yochanan_plow` (ein in `carcass_meat`, per R. Ila'a (R. Ela), contested) [plain-text condition, not read: 'for a work that was never permitted in its usual way, such as plowing'].

Sources: Beitzah 12a:10; Beitzah 12b:2; Jerusalem Talmud Beitzah 1:3:2.

### Raavad (R. Avraham b. David), as Shita Mekubetzet (R. Betzalel Ashkenazi) reads it

Frame `raavad/shita_mekubetzet`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `common`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {common}: fits as recorded
- {need}: fits as recorded *(degenerate)*
- {question, work}: fits as recorded *(degenerate)*
- {for_whom}: fits if filled (1 value): `incense.for_whom` = animal

Rows: `p_raavad_incense` (ein in `incense`, per Shita Mekubetzet (R. Betzalel Ashkenazi), maskana) [where common is not_everyone]; `p_raavad_intercourse` (yesh in `intercourse`, per Shita Mekubetzet (R. Betzalel Ashkenazi), maskana) [plain-text condition, not read: 'for what everyone needs or enjoys, and only if it could not have been done before the festival']; `p_raavad_nerve` (yesh in `nerve_milk`, per Shita Mekubetzet (R. Betzalel Ashkenazi), maskana) [where common is everyone].

Sources: Shita Mekubetzet on Ketubot 7a:7.

### Rabbeinu Tam, as Rashba (R. Shlomo b. Aderet) reads it

Frame `rabbeinu_tam/rashba`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `need`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits as recorded
- {question}: fits as recorded
- {common}: fits if filled (2 values): `stones.common` = not_everyone, `weekday_baking.common` = not_everyone

Rows: `p_tam_child` (yesh in `carry_child`, per Rashba (R. Shlomo b. Aderet), maskana) [where need is some/mitzvah]; `p_tam_stones` (ein in `stones`, per Rashba (R. Shlomo b. Aderet), maskana) [where need is none/later]; `p_tam_weekday` (ein in `weekday_baking`, per Rashba (R. Shlomo b. Aderet), maskana) [where need is none/later].

Sources: Rashba on Beitzah 12a:3.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 6 rows count, 9 clashing pairs. Features named in its rows' conditions: `work`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work}: fits as recorded

Rows: `p_rambam_child` (yesh in `carry_child`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [where work is extinguishing]; `p_rambam_house` (ein in `fallen_house`, per own words, maskana) [where work is cooking/slaughter/extinguishing/building]; `p_rambam_key` (yesh in `money_key`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_kindling` (yesh in `bonfire`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_works` (ein in `food_works`, per own words, contested) [where work is cooking/slaughter/extinguishing/building].

Sources: Mishneh Torah, Rest on a Holiday 1:4; Mishneh Torah, Rest on a Holiday 5:1; Mishneh Torah, Rest on a Holiday 1:6; Mishneh Torah, Rest on a Holiday 4:2.

### Rambam (Mishneh Torah), as Beit Yosef (R. Yosef Karo) reads it

Frame `rambam/beit_yosef`. 6 rows count, 9 clashing pairs. Features named in its rows' conditions: `work`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work}: fits as recorded

Rows: `p_rambam_child` (yesh in `carry_child`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [where work is extinguishing]; `p_rambam_house` (ein in `fallen_house`, per own words, maskana) [where work is cooking/slaughter/extinguishing/building]; `p_rambam_key` (yesh in `money_key`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_kindling` (yesh in `bonfire`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_works` (ein in `food_works`, per own words, contested) [where work is cooking/slaughter/extinguishing/building].

Sources: Mishneh Torah, Rest on a Holiday 1:4; Mishneh Torah, Rest on a Holiday 5:1; Mishneh Torah, Rest on a Holiday 1:6; Mishneh Torah, Rest on a Holiday 4:2.

### Rambam (Mishneh Torah), as Vilna Gaon (Be'ur HaGra) reads it

Frame `rambam/gra`. 7 rows count, 12 clashing pairs. Features named in its rows' conditions: `work`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work}: fits as recorded

Rows: `p_rambam_child` (yesh in `carry_child`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [where work is extinguishing]; `p_rambam_house` (ein in `fallen_house`, per own words, maskana) [where work is cooking/slaughter/extinguishing/building]; `p_rambam_key` (yesh in `money_key`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_kindling` (yesh in `bonfire`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_vessels` (yesh in `vessels`, per Vilna Gaon (Be'ur HaGra), maskana); `p_rambam_works` (ein in `food_works`, per own words, contested) [where work is cooking/slaughter/extinguishing/building].

Sources: Mishneh Torah, Rest on a Holiday 1:4; Mishneh Torah, Rest on a Holiday 5:1; Mishneh Torah, Rest on a Holiday 1:6; Mishneh Torah, Rest on a Holiday 4:2; Beur HaGra on Shulchan Arukh, Orach Chayim 518:1:2.

### Rambam (Mishneh Torah), as Maggid Mishneh (R. Vidal of Tolosa) reads it, taking the alternative `p_rambam_works`

Frame `rambam/maggid_mishneh #p_rambam_works`. 9 rows count, 18 clashing pairs. Features named in its rows' conditions: `question`, `work`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work}: fits as recorded

Rows: `p_rambam_animals` (yesh in `for_animals`, per Maggid Mishneh (R. Vidal of Tolosa), maskana) [where work is carrying]; `p_rambam_child` (yesh in `carry_child`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [where work is extinguishing]; `p_rambam_house` (ein in `fallen_house`, per own words, maskana) [where work is cooking/slaughter/extinguishing/building]; `p_rambam_key` (yesh in `money_key`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_kindling` (yesh in `bonfire`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_lamp` (yesh in `idle_lamp`, per Maggid Mishneh (R. Vidal of Tolosa), maskana) [where work is carrying/kindling]; `p_rambam_stones` (yesh in `stones`, per Maggid Mishneh (R. Vidal of Tolosa), contested) [where question is torah]; `p_rambam_works` (ein in `food_works`, per own words, contested) [where work is cooking/slaughter/extinguishing/building].

Sources: Maggid Mishneh on Mishneh Torah, Rest on a Holiday 1:13:1; Mishneh Torah, Rest on a Holiday 1:4; Mishneh Torah, Rest on a Holiday 5:1; Mishneh Torah, Rest on a Holiday 1:6; Mishneh Torah, Rest on a Holiday 4:2; Maggid Mishneh on Mishneh Torah, Rest on a Holiday 1:4:1; Mishneh Torah, Rest on a Holiday 1:17.

### Rambam (Mishneh Torah), as Maggid Mishneh (R. Vidal of Tolosa) reads it, taking the alternative `p_rambam_works_maggid`

Frame `rambam/maggid_mishneh #p_rambam_works_maggid`. 9 rows count, 14 clashing pairs. Features named in its rows' conditions: `question`, `work`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work, need}: fits if filled (1 value): `food_works.need` = forbidden
- {work, for_whom}: fits if filled (1 value): `food_works.for_whom` = animal
- {work, common}: fits if filled (2 values): `fallen_house.common` = not_everyone, `food_works.common` = everyone

Rows: `p_rambam_animals` (yesh in `for_animals`, per Maggid Mishneh (R. Vidal of Tolosa), maskana) [where work is carrying]; `p_rambam_child` (yesh in `carry_child`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [where work is extinguishing]; `p_rambam_house` (ein in `fallen_house`, per own words, maskana) [where work is cooking/slaughter/extinguishing/building]; `p_rambam_key` (yesh in `money_key`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_kindling` (yesh in `bonfire`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_lamp` (yesh in `idle_lamp`, per Maggid Mishneh (R. Vidal of Tolosa), maskana) [where work is carrying/kindling]; `p_rambam_stones` (yesh in `stones`, per Maggid Mishneh (R. Vidal of Tolosa), contested) [where question is torah]; `p_rambam_works_maggid` (yesh in `food_works`, per Maggid Mishneh (R. Vidal of Tolosa), contested) [where work is cooking/slaughter/carrying/kindling].

Sources: Maggid Mishneh on Mishneh Torah, Rest on a Holiday 1:13:1; Mishneh Torah, Rest on a Holiday 1:4; Mishneh Torah, Rest on a Holiday 5:1; Mishneh Torah, Rest on a Holiday 1:6; Mishneh Torah, Rest on a Holiday 4:2; Maggid Mishneh on Mishneh Torah, Rest on a Holiday 1:4:1; Mishneh Torah, Rest on a Holiday 1:17.

### Rambam (Mishneh Torah), as Mishnah Berurah (R. Yisrael Meir Kagan) reads it

Frame `rambam/mishnah_berurah`. 7 rows count, 12 clashing pairs. Features named in its rows' conditions: `work`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work}: fits as recorded

Rows: `p_rambam_child` (yesh in `carry_child`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [where work is extinguishing]; `p_rambam_house` (ein in `fallen_house`, per own words, maskana) [where work is cooking/slaughter/extinguishing/building]; `p_rambam_key` (yesh in `money_key`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_kindling` (yesh in `bonfire`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_vessels_bh` (yesh in `vessels`, per Mishnah Berurah (R. Yisrael Meir Kagan), maskana); `p_rambam_works` (ein in `food_works`, per own words, contested) [where work is cooking/slaughter/extinguishing/building].

Sources: Mishneh Torah, Rest on a Holiday 1:4; Mishneh Torah, Rest on a Holiday 5:1; Mishneh Torah, Rest on a Holiday 1:6; Mishneh Torah, Rest on a Holiday 4:2; Biur Halacha 510:8:1.

### Rambam (Mishneh Torah), as Peri Chadash reads it

Frame `rambam/peri_chadash`. 8 rows count, 15 clashing pairs. Features named in its rows' conditions: `work`, `need`.
Under those features: fits if filled: `money_key.need` = forbidden.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work, need}: fits if filled (1 value): `money_key.need` = forbidden
- {question, work}: fits as recorded
- {work, common}: fits if filled (3 values): `burning_sacred.common` = not_everyone, `money_key.common` = everyone, `stones.common` = not_everyone

Rows: `p_rambam_bonfire_pc` (yesh in `bonfire`, per Peri Chadash, contested); `p_rambam_child` (yesh in `carry_child`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [where work is extinguishing]; `p_rambam_house` (ein in `fallen_house`, per own words, maskana) [where work is cooking/slaughter/extinguishing/building]; `p_rambam_key` (yesh in `money_key`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_sacred_pc` (ein in `burning_sacred`, per Peri Chadash, contested) [where need is none/later]; `p_rambam_stones_pc` (ein in `stones`, per Peri Chadash, contested) [where need is none/later]; `p_rambam_works_pc` (ein in `food_works`, per Peri Chadash, contested) [where work is cooking/slaughter/extinguishing/building].

Sources: Sha'ar HaMelekh on Mishneh Torah, Rest on a Holiday 1:4:1; Mishneh Torah, Rest on a Holiday 1:4; Mishneh Torah, Rest on a Holiday 5:1; Mishneh Torah, Rest on a Holiday 1:6; Mishneh Torah, Rest on a Holiday 4:2.

### Rambam (Mishneh Torah), as Sha'ar HaMelekh reads it, taking the alternative `p_rambam_works`

Frame `rambam/shaar_hamelech #p_rambam_works`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `work`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work}: fits as recorded
- {need}: fits if filled (2 values): `food_works.need` = forbidden, `money_key.need` = heaven

Rows: `p_rambam_child` (yesh in `carry_child`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [where work is extinguishing]; `p_rambam_house` (ein in `fallen_house`, per own words, maskana) [where work is cooking/slaughter/extinguishing/building]; `p_rambam_key` (yesh in `money_key`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_works` (ein in `food_works`, per own words, contested) [where work is cooking/slaughter/extinguishing/building].

Sources: Mishneh Torah, Rest on a Holiday 1:4; Mishneh Torah, Rest on a Holiday 5:1; Mishneh Torah, Rest on a Holiday 1:6; Mishneh Torah, Rest on a Holiday 4:2.

### Rambam (Mishneh Torah), as Sha'ar HaMelekh reads it, taking the alternative `p_rambam_works_sh`

Frame `rambam/shaar_hamelech #p_rambam_works_sh`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `work`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work, for_whom}: fits if filled (1 value): `food_works.for_whom` = animal
- {need}: fits if filled (2 values): `food_works.need` = forbidden, `money_key.need` = forbidden
- {work, common}: fits if filled (2 values): `fallen_house.common` = not_everyone, `food_works.common` = everyone

Rows: `p_rambam_child` (yesh in `carry_child`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [where work is extinguishing]; `p_rambam_house` (ein in `fallen_house`, per own words, maskana) [where work is cooking/slaughter/extinguishing/building]; `p_rambam_key` (yesh in `money_key`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_works_sh` (yesh in `food_works`, per Sha'ar HaMelekh, contested) [where work is cooking/slaughter/carrying/kindling].

Sources: Mishneh Torah, Rest on a Holiday 1:4; Mishneh Torah, Rest on a Holiday 5:1; Mishneh Torah, Rest on a Holiday 1:6; Mishneh Torah, Rest on a Holiday 4:2; Sha'ar HaMelekh on Mishneh Torah, Rest on a Holiday 1:4:1.

### Rambam (Mishneh Torah), as Taz (Turei Zahav, R. David HaLevi Segal) reads it

Frame `rambam/turei_zahav`. 6 rows count, 9 clashing pairs. Features named in its rows' conditions: `work`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work}: fits as recorded

Rows: `p_rambam_child` (yesh in `carry_child`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [where work is extinguishing]; `p_rambam_house` (ein in `fallen_house`, per own words, maskana) [where work is cooking/slaughter/extinguishing/building]; `p_rambam_key` (yesh in `money_key`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_kindling` (yesh in `bonfire`, per own words, maskana) [where work is carrying/kindling]; `p_rambam_works` (ein in `food_works`, per own words, contested) [where work is cooking/slaughter/extinguishing/building].

Sources: Mishneh Torah, Rest on a Holiday 1:4; Mishneh Torah, Rest on a Holiday 5:1; Mishneh Torah, Rest on a Holiday 1:6; Mishneh Torah, Rest on a Holiday 4:2.

### Ramban (R. Moshe b. Nachman), plain reading

Frame `ramban/plain`. 10 rows count, 24 clashing pairs. Features named in its rows' conditions: `question`, `need`, `common`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work, need}: fits as recorded
- {work, common}: fits if filled (6 values): `burning_sacred.common` = not_everyone, `freewill_offering.common` = everyone, `late_circumcision.common` = not_everyone, `money_key.common` = not_everyone, `stones.common` = not_everyone, `stroll_ball.common` = everyone

Rows: `p_ramban_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah, common is everyone]; `p_ramban_circ` (ein in `late_circumcision`, per own words, maskana) [where need is none/later]; `p_ramban_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [plain-text condition, not read: 'where the act only serves the need']; `p_ramban_key` (ein in `money_key`, per own words, maskana) [where need is none/later]; `p_ramban_nerve` (yesh in `nerve_milk`, per own words, maskana) [plain-text condition, not read: 'since it could be eaten, and he does enjoy it on the festival']; `p_ramban_offering` (yesh in `freewill_offering`, per own words, maskana) [where question is torah]; `p_ramban_sacred` (ein in `burning_sacred`, per own words, maskana) [where need is none/later]; `p_ramban_stones` (ein in `stones`, per own words, maskana) [where need is none/later]; `p_ramban_stroll` (yesh in `stroll_ball`, per own words, maskana) [where need is some/mitzvah]; `p_ramban_weekday` (ein in `weekday_baking`, per own words, maskana) [where need is none/later].

Sources: Chiddushei Ramban on Shabbat 124b:1.

### Ramban (R. Moshe b. Nachman), as Ran (R. Nissim of Gerona) reads it

Frame `ramban/ran`. 11 rows count, 28 clashing pairs. Features named in its rows' conditions: `question`, `need`, `common`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work, need, for_whom}: fits if filled (2 values): `stroll_ball.for_whom` = gentile, `the_dead.for_whom` = animal
- {work, common}: fits if filled (7 values): `burning_sacred.common` = not_everyone, `freewill_offering.common` = everyone, `late_circumcision.common` = not_everyone, `money_key.common` = not_everyone, `stones.common` = not_everyone, `stroll_ball.common` = everyone, `the_dead.common` = not_everyone

Rows: `p_ramban_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah, common is everyone]; `p_ramban_circ` (ein in `late_circumcision`, per own words, maskana) [where need is none/later]; `p_ramban_dead` (ein in `the_dead`, per Ran (R. Nissim of Gerona), maskana) [plain-text condition, not read: 'where no living person has enjoyment from it']; `p_ramban_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [plain-text condition, not read: 'where the act only serves the need']; `p_ramban_key` (ein in `money_key`, per own words, maskana) [where need is none/later]; `p_ramban_nerve` (yesh in `nerve_milk`, per own words, maskana) [plain-text condition, not read: 'since it could be eaten, and he does enjoy it on the festival']; `p_ramban_offering` (yesh in `freewill_offering`, per own words, maskana) [where question is torah]; `p_ramban_sacred` (ein in `burning_sacred`, per own words, maskana) [where need is none/later]; `p_ramban_stones` (ein in `stones`, per own words, maskana) [where need is none/later]; `p_ramban_stroll` (yesh in `stroll_ball`, per own words, maskana) [where need is some/mitzvah]; `p_ramban_weekday` (ein in `weekday_baking`, per own words, maskana) [where need is none/later].

Sources: Chiddushei Ramban on Shabbat 124b:1; Ran on Beitzah 3b:1.

### Ran (R. Nissim of Gerona), plain reading

Frame `ran/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `need`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits as recorded
- {work}: fits as recorded
- {common}: fits if filled (2 values): `found_chametz.common` = not_everyone, `stroll_ball.common` = everyone
- {for_whom}: fits if filled (2 values): `found_chametz.for_whom` = animal, `stroll_ball.for_whom` = gentile *(degenerate)*

Rows: `p_ran_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_ran_found` (ein in `found_chametz`, per own words, maskana) [where need is none/later]; `p_ran_stroll` (yesh in `stroll_ball`, per own words, maskana) [where need is some/mitzvah].

Sources: Ran on Beitzah 5b:15; Ran on Pesachim 2b:7.

### Ran (R. Nissim of Gerona), as Beit Yosef (R. Yosef Karo) reads it

Frame `ran/beit_yosef`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `need`.
Under those features: fits if filled: `split_wood.need` = forbidden.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits if filled (1 value): `split_wood.need` = forbidden
- {common}: fits if filled (3 values): `found_chametz.common` = not_everyone, `split_wood.common` = everyone, `stroll_ball.common` = everyone
- {for_whom}: fits if filled (3 values): `found_chametz.for_whom` = animal, `split_wood.for_whom` = gentile, `stroll_ball.for_whom` = gentile

Rows: `p_ran_bonfire` (yesh in `bonfire`, per Beit Yosef (R. Yosef Karo), contested); `p_ran_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_ran_feet` (yesh in `water_for_feet`, per Beit Yosef (R. Yosef Karo), maskana); `p_ran_found` (ein in `found_chametz`, per own words, maskana) [where need is none/later]; `p_ran_stroll` (yesh in `stroll_ball`, per own words, maskana) [where need is some/mitzvah]; `p_ran_wood` (yesh in `split_wood`, per Beit Yosef (R. Yosef Karo), maskana).

Sources: Beit Yosef, Orach Chayim 511:1:1; Ran on Beitzah 5b:15; Ran on Pesachim 2b:7; Beit Yosef, Orach Chayim 501:8:1.

### Rashba (R. Shlomo b. Aderet), plain reading

Frame `rashba/plain`. 8 rows count, 15 clashing pairs. Features named in its rows' conditions: `need`, `common`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, work}: fits as recorded
- {work, need}: fits as recorded
- {work, common}: fits if filled (2 values): `stones.common` = not_everyone, `stroll_ball.common` = everyone

Rows: `p_rashba_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_rashba_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [plain-text condition, not read: 'where the act is not part of the enjoyment itself']; `p_rashba_incense` (ein in `incense`, per own words, maskana) [where common is not_everyone]; `p_rashba_intercourse` (yesh in `intercourse`, per own words, maskana) [where common is everyone]; `p_rashba_sacred` (ein in `burning_sacred`, per own words, maskana) [where need is none/later]; `p_rashba_stones` (ein in `stones`, per own words, maskana) [where need is none/later]; `p_rashba_stroll` (yesh in `stroll_ball`, per own words, maskana) [where need is some/mitzvah]; `p_rashba_weekday` (ein in `weekday_baking`, per own words, maskana) [where need is none/later].

Sources: Rashba on Beitzah 12a:3; Rashba on Beitzah 22a:1; Rashba on Ketubot 7a:5; Rashba on Ketubot 7a:4.

### Rashba (R. Shlomo b. Aderet), as Beit Yosef (R. Yosef Karo) reads it

Frame `rashba/beit_yosef`. 9 rows count, 23 clashing pairs. Features named in its rows' conditions: `need`, `common`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work, need}: fits as recorded
- {question, work, for_whom}: fits if filled (2 values): `incense.for_whom` = gentile, `synagogue_lamp.for_whom` = animal
- {work, common}: fits if filled (4 values): `burning_sacred.common` = not_everyone, `stones.common` = not_everyone, `stroll_ball.common` = everyone, `synagogue_lamp.common` = everyone

Rows: `p_rashba_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_rashba_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [plain-text condition, not read: 'where the act is not part of the enjoyment itself']; `p_rashba_incense` (ein in `incense`, per own words, maskana) [where common is not_everyone]; `p_rashba_intercourse` (yesh in `intercourse`, per own words, maskana) [where common is everyone]; `p_rashba_sacred` (ein in `burning_sacred`, per own words, maskana) [where need is none/later]; `p_rashba_stones` (ein in `stones`, per own words, maskana) [where need is none/later]; `p_rashba_stroll` (yesh in `stroll_ball`, per own words, maskana) [where need is some/mitzvah]; `p_rashba_synagogue` (safek in `synagogue_lamp`, per Beit Yosef (R. Yosef Karo), maskana) [plain-text condition, not read: 'for honour alone, which is neither food nor what everyone needs or enjoys']; `p_rashba_weekday` (ein in `weekday_baking`, per own words, maskana) [where need is none/later].

Sources: Rashba on Beitzah 12a:3; Rashba on Beitzah 22a:1; Rashba on Ketubot 7a:5; Rashba on Ketubot 7a:4; Beit Yosef, Orach Chayim 514:7:1.

### Rashba (R. Shlomo b. Aderet), as Vilna Gaon (Be'ur HaGra) reads it

Frame `rashba/gra`. 9 rows count, 18 clashing pairs. Features named in its rows' conditions: `need`, `common`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, work, for_whom}: fits if filled (2 values): `stroll_ball.for_whom` = gentile, `the_dead.for_whom` = animal
- {work, need, for_whom}: fits if filled (2 values): `stroll_ball.for_whom` = gentile, `the_dead.for_whom` = animal
- {work, common}: fits if filled (3 values): `stones.common` = not_everyone, `stroll_ball.common` = everyone, `the_dead.common` = not_everyone

Rows: `p_rashba_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_rashba_dead` (ein in `the_dead`, per Vilna Gaon (Be'ur HaGra), maskana) [plain-text condition, not read: 'where no living person has enjoyment from it']; `p_rashba_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [plain-text condition, not read: 'where the act is not part of the enjoyment itself']; `p_rashba_incense` (ein in `incense`, per own words, maskana) [where common is not_everyone]; `p_rashba_intercourse` (yesh in `intercourse`, per own words, maskana) [where common is everyone]; `p_rashba_sacred` (ein in `burning_sacred`, per own words, maskana) [where need is none/later]; `p_rashba_stones` (ein in `stones`, per own words, maskana) [where need is none/later]; `p_rashba_stroll` (yesh in `stroll_ball`, per own words, maskana) [where need is some/mitzvah]; `p_rashba_weekday` (ein in `weekday_baking`, per own words, maskana) [where need is none/later].

Sources: Rashba on Beitzah 12a:3; Beur HaGra on Shulchan Arukh, Orach Chayim 526:1:4; Rashba on Beitzah 22a:1; Rashba on Ketubot 7a:5; Rashba on Ketubot 7a:4.

### Rashba (R. Shlomo b. Aderet), as Maggid Mishneh (R. Vidal of Tolosa) reads it

Frame `rashba/maggid_mishneh`. 9 rows count, 18 clashing pairs. Features named in its rows' conditions: `need`, `common`, `for_whom`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work, need}: fits if filled (1 value): `for_animals.need` = forbidden
- {question, work, for_whom}: fits if filled (1 value): `stroll_ball.for_whom` = gentile
- {work, common}: fits if filled (3 values): `for_animals.common` = not_everyone, `stones.common` = not_everyone, `stroll_ball.common` = everyone

Rows: `p_rashba_animals` (ein in `for_animals`, per Maggid Mishneh (R. Vidal of Tolosa), maskana) [where for_whom is animal]; `p_rashba_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_rashba_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [plain-text condition, not read: 'where the act is not part of the enjoyment itself']; `p_rashba_incense` (ein in `incense`, per own words, maskana) [where common is not_everyone]; `p_rashba_intercourse` (yesh in `intercourse`, per own words, maskana) [where common is everyone]; `p_rashba_sacred` (ein in `burning_sacred`, per own words, maskana) [where need is none/later]; `p_rashba_stones` (ein in `stones`, per own words, maskana) [where need is none/later]; `p_rashba_stroll` (yesh in `stroll_ball`, per own words, maskana) [where need is some/mitzvah]; `p_rashba_weekday` (ein in `weekday_baking`, per own words, maskana) [where need is none/later].

Sources: Maggid Mishneh on Mishneh Torah, Rest on a Holiday 1:13:1; Rashba on Beitzah 12a:3; Rashba on Beitzah 22a:1; Rashba on Ketubot 7a:5; Rashba on Ketubot 7a:4.

### Rashba (R. Shlomo b. Aderet), as Ritva (R. Yom Tov b. Avraham) reads it

Frame `rashba/ritva`. 9 rows count, 18 clashing pairs. Features named in its rows' conditions: `need`, `common`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, work}: fits as recorded
- {work, need}: fits as recorded
- {work, common}: fits if filled (2 values): `stones.common` = not_everyone, `stroll_ball.common` = everyone

Rows: `p_rashba_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_rashba_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [plain-text condition, not read: 'where the act is not part of the enjoyment itself']; `p_rashba_found` (ein in `found_chametz`, per Ritva (R. Yom Tov b. Avraham), maskana) [plain-text condition, not read: 'for a mitzvah whose time came before the festival']; `p_rashba_incense` (ein in `incense`, per own words, maskana) [where common is not_everyone]; `p_rashba_intercourse` (yesh in `intercourse`, per own words, maskana) [where common is everyone]; `p_rashba_sacred` (ein in `burning_sacred`, per own words, maskana) [where need is none/later]; `p_rashba_stones` (ein in `stones`, per own words, maskana) [where need is none/later]; `p_rashba_stroll` (yesh in `stroll_ball`, per own words, maskana) [where need is some/mitzvah]; `p_rashba_weekday` (ein in `weekday_baking`, per own words, maskana) [where need is none/later].

Sources: Rashba on Beitzah 12a:3; Rashba on Beitzah 22a:1; Ritva on Pesachim 4b:3; Rashba on Ketubot 7a:5; Rashba on Ketubot 7a:4.

### Rashi, plain reading

Frame `rashi/plain`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `question`, `need`, `common`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {common}: fits if filled (1 value): `stones.common` = everyone
- {question, work}: fits as recorded *(degenerate)*
- {work, need}: fits as recorded *(degenerate)*
- {for_whom}: fits if filled (1 value): `incense.for_whom` = animal

Rows: `p_rashi_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_rashi_incense` (ein in `incense`, per own words, maskana) [where common is not_everyone]; `p_rashi_nerve` (yesh in `nerve_milk`, per own words, maskana) [where question is torah]; `p_rashi_stones` (yesh in `stones`, per own words, maskana) [where question is torah].

Sources: Rashi on Beitzah 12a:8:4; Rashi on Ketubot 7a:6:1; Rashi on Beitzah 12b:2:1.

### Rashi, as Penei Yehoshua reads it, taking the alternative `p_rashi_stones`

Frame `rashi/penei_yehoshua #p_rashi_stones`. 6 rows count, 9 clashing pairs. Features named in its rows' conditions: `question`, `need`, `common`.
Under those features: fits if filled: `stones.common` = everyone.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {common}: fits if filled (1 value): `stones.common` = everyone
- {work, need}: fits as recorded *(degenerate)*
- {for_whom}: fits if filled (3 values): `burning_sacred.for_whom` = animal, `incense.for_whom` = animal, `late_circumcision.for_whom` = animal

Rows: `p_rashi_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_rashi_circ_py` (ein in `late_circumcision`, per Penei Yehoshua, maskana) [where common is not_everyone]; `p_rashi_incense` (ein in `incense`, per own words, maskana) [where common is not_everyone]; `p_rashi_nerve` (yesh in `nerve_milk`, per own words, maskana) [where question is torah]; `p_rashi_sacred_py` (ein in `burning_sacred`, per Penei Yehoshua, maskana) [where common is not_everyone]; `p_rashi_stones` (yesh in `stones`, per own words, maskana) [where question is torah].

Sources: Rashi on Beitzah 12a:8:4; Penei Yehoshua on Beitzah 12a:12; Rashi on Ketubot 7a:6:1; Rashi on Beitzah 12b:2:1.

### Rashi, as Penei Yehoshua reads it, taking the alternative `p_rashi_stones_py`

Frame `rashi/penei_yehoshua #p_rashi_stones_py`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `question`, `need`, `common`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {common}: fits if filled (1 value): `stones.common` = not_everyone
- {work, need}: fits as recorded *(degenerate)*
- {need, for_whom}: fits if filled (1 value): `incense.for_whom` = animal
- {question, work, for_whom}: fits if filled (1 value): `burning_sacred.for_whom` = animal

Rows: `p_rashi_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_rashi_circ_py` (ein in `late_circumcision`, per Penei Yehoshua, maskana) [where common is not_everyone]; `p_rashi_incense` (ein in `incense`, per own words, maskana) [where common is not_everyone]; `p_rashi_nerve` (yesh in `nerve_milk`, per own words, maskana) [where question is torah]; `p_rashi_sacred_py` (ein in `burning_sacred`, per Penei Yehoshua, maskana) [where common is not_everyone]; `p_rashi_stones_py` (ein in `stones`, per Penei Yehoshua, contested) [where need is none/later].

Sources: Rashi on Beitzah 12a:8:4; Penei Yehoshua on Beitzah 12a:12; Rashi on Ketubot 7a:6:1; Rashi on Beitzah 12b:2:1.

### Rashi, as The teacher quoted in the Shita Mekubetzet on Beitzah reads it

Frame `rashi/teacher_shita`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `question`, `need`, `common`, `for_whom`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {for_whom}: fits if filled (1 value): `incense.for_whom` = animal
- {common}: fits if filled (2 values): `for_gentile.common` = not_everyone, `stones.common` = everyone
- {work, need}: fits if filled (1 value): `for_gentile.need` = forbidden *(degenerate)*

Rows: `p_rashi_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_rashi_gentile_teacher` (ein in `for_gentile`, per The teacher quoted in the Shita Mekubetzet on Beitzah, maskana) [where for_whom is gentile]; `p_rashi_incense` (ein in `incense`, per own words, maskana) [where common is not_everyone]; `p_rashi_nerve` (yesh in `nerve_milk`, per own words, maskana) [where question is torah]; `p_rashi_stones` (yesh in `stones`, per own words, maskana) [where question is torah].

Sources: Rashi on Beitzah 12a:8:4; Shita Mekubetzet on Beitzah 12a:2; Rashi on Ketubot 7a:6:1; Rashi on Beitzah 12b:2:1.

### Rashi, as Tosafot reads it

Frame `rashi/tosafot`. 5 rows count, 8 clashing pairs. Features named in its rows' conditions: `question`, `need`, `common`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, common}: fits if filled (1 value): `vessels.common` = not_everyone
- {question, work, need}: fits as recorded
- {question, for_whom}: fits if filled (2 values): `incense.for_whom` = animal, `vessels.for_whom` = animal

Rows: `p_rashi_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_rashi_incense` (ein in `incense`, per own words, maskana) [where common is not_everyone]; `p_rashi_nerve` (yesh in `nerve_milk`, per own words, maskana) [where question is torah]; `p_rashi_stones` (yesh in `stones`, per own words, maskana) [where question is torah]; `p_rashi_vessels_tosafot` (split in `vessels`, per Tosafot, contested) [yesh where question is torah; ein where question is outright, need is none/later].

Sources: Rashi on Beitzah 12a:8:4; Rashi on Ketubot 7a:6:1; Rashi on Beitzah 12b:2:1; Tosafot on Beitzah 12a:8:1.

### Rav Papa, plain reading

Frame `rav_papa/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `common`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {common}: fits as recorded
- {work}: fits as recorded
- {need}: fits as recorded
- {for_whom}: fits if filled (1 value): `incense.for_whom` = animal

Rows: `p_papa_incense` (ein in `incense`, per own words, maskana) [where common is not_everyone]; `p_papa_intercourse` (yesh in `intercourse`, per own words, maskana) [where common is everyone].

Sources: Ketubot 7a:6; Ketubot 7a:5.

### Rema (R. Moshe Isserles), plain reading

Frame `rema/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `need`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits as recorded
- {for_whom}: fits if filled (2 values): `stroll_ball.for_whom` = gentile, `vessels.for_whom` = animal *(degenerate)*
- {common}: fits if filled (3 values): `money_key.common` = everyone, `stroll_ball.common` = everyone, `vessels.common` = not_everyone

Rows: `p_rema_ball` (yesh in `stroll_ball`, per own words, maskana) [where need is some/mitzvah]; `p_rema_key` (yesh in `money_key`, per own words, maskana) [where need is some/mitzvah]; `p_rema_vessels` (ein in `vessels`, per own words, maskana) [where need is none/later].

Sources: Shulchan Arukh, Orach Chayim 518:1; Shulchan Arukh, Orach Chayim 308:45.

### Rema (R. Moshe Isserles), as Vilna Gaon (Be'ur HaGra) reads it

Frame `rema/gra`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `need`, `for_whom`.
Under those features: fits if filled: `for_animals.need` = forbidden.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits if filled (1 value): `for_animals.need` = forbidden
- {for_whom}: fits if filled (2 values): `stroll_ball.for_whom` = gentile, `vessels.for_whom` = animal
- {common}: fits if filled (4 values): `for_animals.common` = everyone, `money_key.common` = not_everyone, `stroll_ball.common` = not_everyone, `vessels.common` = everyone

Rows: `p_rema_animals` (ein in `for_animals`, per Vilna Gaon (Be'ur HaGra), maskana) [where for_whom is animal]; `p_rema_ball` (yesh in `stroll_ball`, per own words, maskana) [where need is some/mitzvah]; `p_rema_key` (yesh in `money_key`, per own words, maskana) [where need is some/mitzvah]; `p_rema_vessels` (ein in `vessels`, per own words, maskana) [where need is none/later].

Sources: Shulchan Arukh, Orach Chayim 512:3; Shulchan Arukh, Orach Chayim 518:1; Shulchan Arukh, Orach Chayim 308:45.

### Rema (R. Moshe Isserles), as Taz (Turei Zahav, R. David HaLevi Segal) reads it

Frame `rema/turei_zahav`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `need`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits as recorded
- {for_whom}: fits if filled (3 values): `found_chametz.for_whom` = animal, `stroll_ball.for_whom` = gentile, `vessels.for_whom` = animal
- {common}: fits if filled (4 values): `found_chametz.common` = everyone, `money_key.common` = not_everyone, `stroll_ball.common` = not_everyone, `vessels.common` = everyone

Rows: `p_rema_ball` (yesh in `stroll_ball`, per own words, maskana) [where need is some/mitzvah]; `p_rema_found` (ein in `found_chametz`, per Taz (Turei Zahav, R. David HaLevi Segal), maskana) [where need is none/later]; `p_rema_key` (yesh in `money_key`, per own words, maskana) [where need is some/mitzvah]; `p_rema_vessels` (ein in `vessels`, per own words, maskana) [where need is none/later].

Sources: Shulchan Arukh, Orach Chayim 518:1; Shulchan Arukh, Orach Chayim 308:45; Shulchan Arukh, Orach Chayim 446:1; Turei Zahav on Shulchan Arukh, Orach Chayim 446:3.

### Rif (R. Yitzchak Alfasi), as Rosh (R. Asher b. Yechiel) reads it

Frame `rif/rosh`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `need`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits as recorded
- {question}: fits as recorded
- {common}: fits if filled (1 value): `stones.common` = not_everyone

Rows: `p_rif_child` (yesh in `carry_child`, per own words, maskana); `p_rif_stones_rosh` (ein in `stones`, per Rosh (R. Asher b. Yechiel), contested) [where need is none/later].

Sources: Rif Beitzah 5b:8; Biur Halacha 518:1:1; Beit Yosef, Orach Chayim 518:3:1.

### Ritva (R. Yom Tov b. Avraham), plain reading

Frame `ritva/plain`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `question`, `need`.
Under those features: fits if filled: `found_chametz.need` = forbidden.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits if filled (1 value): `found_chametz.need` = heaven
- {question, work}: fits as recorded *(degenerate)*
- {common}: fits if filled (3 values): `found_chametz.common` = not_everyone, `late_circumcision.common` = not_everyone, `stones.common` = not_everyone

Rows: `p_ritva_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_ritva_circ` (ein in `late_circumcision`, per own words, maskana) [plain-text condition, not read: 'for a mitzvah whose time came before the festival']; `p_ritva_found` (ein in `found_chametz`, per own words, maskana) [plain-text condition, not read: 'for a mitzvah whose time came before the festival']; `p_ritva_nerve` (yesh in `nerve_milk`, per own words, maskana) [where question is torah]; `p_ritva_stones` (ein in `stones`, per own words, maskana) [where need is none/later].

Sources: Ritva on Pesachim 4b:3; Ritva on Makkot 21b:9; Ritva on Megillah 7b:2.

### Ritva (R. Yom Tov b. Avraham), as Shita Mekubetzet (R. Betzalel Ashkenazi) reads it

Frame `ritva/shita_mekubetzet`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `question`, `need`.
Under those features: fits if filled: `found_chametz.need` = forbidden.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits if filled (1 value): `found_chametz.need` = heaven
- {question, work}: fits as recorded *(degenerate)*
- {common}: fits if filled (3 values): `found_chametz.common` = not_everyone, `late_circumcision.common` = not_everyone, `stones.common` = not_everyone

Rows: `p_ritva_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_ritva_circ` (ein in `late_circumcision`, per own words, maskana) [plain-text condition, not read: 'for a mitzvah whose time came before the festival']; `p_ritva_found` (ein in `found_chametz`, per own words, maskana) [plain-text condition, not read: 'for a mitzvah whose time came before the festival']; `p_ritva_nerve` (yesh in `nerve_milk`, per own words, maskana) [where question is torah]; `p_ritva_stones` (ein in `stones`, per own words, maskana) [where need is none/later].

Sources: Ritva on Pesachim 4b:3; Ritva on Makkot 21b:9; Ritva on Megillah 7b:2.

### Rosh (R. Asher b. Yechiel), plain reading

Frame `rosh/plain`. 11 rows count, 30 clashing pairs. Features named in its rows' conditions: `need`, `common`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work, common}: fits if filled (4 values): `burning_sacred.common` = not_everyone, `synagogue_lamp.common` = everyone, `the_dead.common` = everyone, `vessels.common` = not_everyone
- {work, for_whom}: fits if filled (5 values): `burning_sacred.for_whom` = animal, `incense.for_whom` = animal, `synagogue_lamp.for_whom` = gentile, `the_dead.for_whom` = gentile, `vessels.for_whom` = animal

Rows: `p_rosh_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_rosh_dead` (yesh in `the_dead`, per own words, maskana) [where need is mitzvah]; `p_rosh_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [plain-text condition, not read: 'where there is no such mitzvah, or where the act only serves the need']; `p_rosh_incense` (ein in `incense`, per own words, maskana) [where common is not_everyone]; `p_rosh_intercourse` (yesh in `intercourse`, per own words, maskana) [where need is some/mitzvah]; `p_rosh_nerve` (yesh in `nerve_milk`, per own words, maskana) [plain-text condition, not read: 'where the day has some need of it']; `p_rosh_offering` (yesh in `freewill_offering`, per own words, maskana) [plain-text condition, not read: 'where the day has some need of it']; `p_rosh_sacred` (ein in `burning_sacred`, per own words, maskana) [where need is none/later]; `p_rosh_synagogue` (yesh in `synagogue_lamp`, per own words, maskana) [where need is some/mitzvah]; `p_rosh_vessels` (ein in `vessels`, per own words, maskana) [where need is none/later]; `p_rosh_weekday` (ein in `weekday_baking`, per own words, maskana) [where need is none/later].

Sources: Rosh on Beitzah 1:18:2; Rosh on Beitzah 1:5:1; Beit Yosef, Orach Chayim 526:3:1; Rosh on Beitzah 2:19:1; Rosh on Beitzah 2:22:1.

### Rosh (R. Asher b. Yechiel), as Mishnah Berurah (R. Yisrael Meir Kagan) reads it

Frame `rosh/mishnah_berurah`. 12 rows count, 36 clashing pairs. Features named in its rows' conditions: `need`, `common`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work, need, for_whom}: fits if filled (2 values): `incense.for_whom` = animal, `synagogue_lamp.for_whom` = gentile
- {work, common}: fits if filled (5 values): `burning_sacred.common` = not_everyone, `stones.common` = not_everyone, `synagogue_lamp.common` = everyone, `the_dead.common` = everyone, `vessels.common` = not_everyone
- {question, work, for_whom}: fits if filled (5 values): `burning_sacred.for_whom` = animal, `incense.for_whom` = animal, `synagogue_lamp.for_whom` = gentile, `the_dead.for_whom` = gentile, `vessels.for_whom` = animal

Rows: `p_rosh_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_rosh_dead` (yesh in `the_dead`, per own words, maskana) [where need is mitzvah]; `p_rosh_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [plain-text condition, not read: 'where there is no such mitzvah, or where the act only serves the need']; `p_rosh_incense` (ein in `incense`, per own words, maskana) [where common is not_everyone]; `p_rosh_intercourse` (yesh in `intercourse`, per own words, maskana) [where need is some/mitzvah]; `p_rosh_nerve` (yesh in `nerve_milk`, per own words, maskana) [plain-text condition, not read: 'where the day has some need of it']; `p_rosh_offering` (yesh in `freewill_offering`, per own words, maskana) [plain-text condition, not read: 'where the day has some need of it']; `p_rosh_sacred` (ein in `burning_sacred`, per own words, maskana) [where need is none/later]; `p_rosh_stones` (ein in `stones`, per Mishnah Berurah (R. Yisrael Meir Kagan), maskana) [where need is none/later]; `p_rosh_synagogue` (yesh in `synagogue_lamp`, per own words, maskana) [where need is some/mitzvah]; `p_rosh_vessels` (ein in `vessels`, per own words, maskana) [where need is none/later]; `p_rosh_weekday` (ein in `weekday_baking`, per own words, maskana) [where need is none/later].

Sources: Rosh on Beitzah 1:18:2; Rosh on Beitzah 1:5:1; Beit Yosef, Orach Chayim 526:3:1; Rosh on Beitzah 2:19:1; Biur Halacha 518:1:1; Rosh on Beitzah 2:22:1.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `need`, `for_whom`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits if filled (1 value): `for_gentile.need` = forbidden *(degenerate)*
- {for_whom}: fits if filled (1 value): `idle_lamp.for_whom` = animal *(degenerate)*
- {common}: fits if filled (2 values): `for_gentile.common` = not_everyone, `idle_lamp.common` = not_everyone

Rows: `p_sa_child` (yesh in `carry_child`, per own words, maskana); `p_sa_gentile` (ein in `for_gentile`, per own words, maskana) *(model-inferred)* [where for_whom is gentile]; `p_sa_lamp` (ein in `idle_lamp`, per own words, maskana) [where need is none/later].

Sources: Shulchan Arukh, Orach Chayim 518:1; Shulchan Arukh, Orach Chayim 510:8; Shulchan Arukh, Orach Chayim 495:1; Shulchan Arukh, Orach Chayim 518:2; Shulchan Arukh, Orach Chayim 514:5.

### Shulchan Arukh (R. Yosef Karo), as Beit Yosef (R. Yosef Karo) reads it

Frame `shulchan_arukh/beit_yosef`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `need`, `for_whom`.
Under those features: fits if filled: `for_gentile.need` = forbidden.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits if filled (1 value): `for_gentile.need` = forbidden
- {for_whom}: fits if filled (2 values): `idle_lamp.for_whom` = gentile, `synagogue_lamp.for_whom` = animal
- {common}: fits if filled (3 values): `for_gentile.common` = not_everyone, `idle_lamp.common` = not_everyone, `synagogue_lamp.common` = everyone

Rows: `p_sa_child` (yesh in `carry_child`, per own words, maskana); `p_sa_gentile` (ein in `for_gentile`, per own words, maskana) *(model-inferred)* [where for_whom is gentile]; `p_sa_lamp` (ein in `idle_lamp`, per own words, maskana) [where need is none/later]; `p_sa_synagogue` (yesh in `synagogue_lamp`, per Beit Yosef (R. Yosef Karo), maskana) [where need is some/mitzvah].

Sources: Shulchan Arukh, Orach Chayim 518:1; Shulchan Arukh, Orach Chayim 510:8; Shulchan Arukh, Orach Chayim 495:1; Shulchan Arukh, Orach Chayim 518:2; Shulchan Arukh, Orach Chayim 514:5; Beit Yosef, Orach Chayim 514:7:1.

### Shulchan Arukh (R. Yosef Karo), as Vilna Gaon (Be'ur HaGra) reads it

Frame `shulchan_arukh/gra`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `need`, `for_whom`.
Under those features: fits if filled: `idle_lamp.for_whom` = gentile, `vessels.for_whom` = animal.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {for_whom}: fits if filled (2 values): `idle_lamp.for_whom` = gentile, `vessels.for_whom` = animal
- {work, need}: fits if filled (2 values): `for_animals.need` = heaven, `for_gentile.need` = forbidden *(degenerate)*
- {common}: fits if filled (4 values): `for_animals.common` = everyone, `for_gentile.common` = not_everyone, `idle_lamp.common` = not_everyone, `vessels.common` = everyone

Rows: `p_sa_animals` (yesh in `for_animals`, per Vilna Gaon (Be'ur HaGra), maskana); `p_sa_child` (yesh in `carry_child`, per own words, maskana); `p_sa_gentile` (ein in `for_gentile`, per own words, maskana) *(model-inferred)* [where for_whom is gentile]; `p_sa_lamp` (ein in `idle_lamp`, per own words, maskana) [where need is none/later]; `p_sa_vessels` (yesh in `vessels`, per Vilna Gaon (Be'ur HaGra), contested).

Sources: Beur HaGra on Shulchan Arukh, Orach Chayim 512:3:1; Shulchan Arukh, Orach Chayim 518:1; Shulchan Arukh, Orach Chayim 510:8; Shulchan Arukh, Orach Chayim 495:1; Shulchan Arukh, Orach Chayim 518:2; Shulchan Arukh, Orach Chayim 514:5; Beur HaGra on Shulchan Arukh, Orach Chayim 518:1:2.

### Shulchan Arukh (R. Yosef Karo), as Magen Avraham (R. Avraham Gombiner) reads it

Frame `shulchan_arukh/magen_avraham`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `need`, `common`, `for_whom`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {common}: fits if filled (2 values): `for_gentile.common` = not_everyone, `idle_lamp.common` = not_everyone

Rows: `p_sa_body` (ein in `water_for_body`, per Magen Avraham (R. Avraham Gombiner), maskana) [where common is not_everyone]; `p_sa_bonfire` (yesh in `bonfire`, per Magen Avraham (R. Avraham Gombiner), maskana); `p_sa_child` (yesh in `carry_child`, per own words, maskana); `p_sa_gentile` (ein in `for_gentile`, per own words, maskana) *(model-inferred)* [where for_whom is gentile]; `p_sa_incense` (ein in `incense`, per Magen Avraham (R. Avraham Gombiner), maskana) [where common is not_everyone]; `p_sa_lamp` (ein in `idle_lamp`, per own words, maskana) [where need is none/later].

Sources: Magen Avraham 511:4; Magen Avraham 511:1; Shulchan Arukh, Orach Chayim 518:1; Shulchan Arukh, Orach Chayim 510:8; Shulchan Arukh, Orach Chayim 495:1; Shulchan Arukh, Orach Chayim 518:2; Magen Avraham 511:9; Shulchan Arukh, Orach Chayim 514:5.

### Shulchan Arukh (R. Yosef Karo), as Mishnah Berurah (R. Yisrael Meir Kagan) reads it

Frame `shulchan_arukh/mishnah_berurah`. 5 rows count, 9 clashing pairs. Features named in its rows' conditions: `question`, `need`, `for_whom`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, need}: fits if filled (1 value): `for_gentile.need` = forbidden
- {question, for_whom}: fits if filled (2 values): `idle_lamp.for_whom` = animal, `vessels.for_whom` = animal
- {question, common}: fits if filled (3 values): `for_gentile.common` = not_everyone, `idle_lamp.common` = not_everyone, `vessels.common` = not_everyone

Rows: `p_sa_child` (yesh in `carry_child`, per own words, maskana); `p_sa_gentile` (ein in `for_gentile`, per own words, maskana) *(model-inferred)* [where for_whom is gentile]; `p_sa_lamp` (ein in `idle_lamp`, per own words, maskana) [where need is none/later]; `p_sa_stones` (yesh in `stones`, per Mishnah Berurah (R. Yisrael Meir Kagan), maskana) [where question is torah]; `p_sa_vessels_bh` (split in `vessels`, per Mishnah Berurah (R. Yisrael Meir Kagan), contested) [yesh where question is torah; ein where question is outright, need is none/later].

Sources: Shulchan Arukh, Orach Chayim 518:1; Shulchan Arukh, Orach Chayim 510:8; Shulchan Arukh, Orach Chayim 495:1; Shulchan Arukh, Orach Chayim 518:2; Shulchan Arukh, Orach Chayim 514:5; Biur Halacha 518:1:1.

### Shulchan Arukh (R. Yosef Karo), as Taz (Turei Zahav, R. David HaLevi Segal) reads it

Frame `shulchan_arukh/turei_zahav`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `need`, `for_whom`.
Under those features: fits if filled: `for_gentile.need` = forbidden.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits if filled (1 value): `for_gentile.need` = forbidden
- {for_whom}: fits if filled (2 values): `idle_lamp.for_whom` = gentile, `the_dead.for_whom` = animal
- {common}: fits if filled (3 values): `for_gentile.common` = not_everyone, `idle_lamp.common` = not_everyone, `the_dead.common` = everyone

Rows: `p_sa_child` (yesh in `carry_child`, per own words, maskana); `p_sa_dead` (yesh in `the_dead`, per Taz (Turei Zahav, R. David HaLevi Segal), maskana) [where need is some/mitzvah]; `p_sa_gentile` (ein in `for_gentile`, per own words, maskana) *(model-inferred)* [where for_whom is gentile]; `p_sa_lamp` (ein in `idle_lamp`, per own words, maskana) [where need is none/later].

Sources: Shulchan Arukh, Orach Chayim 518:1; Shulchan Arukh, Orach Chayim 510:8; Shulchan Arukh, Orach Chayim 495:1; Turei Zahav on Shulchan Arukh, Orach Chayim 526:1; Shulchan Arukh, Orach Chayim 526:1; Shulchan Arukh, Orach Chayim 518:2; Shulchan Arukh, Orach Chayim 514:5.

### Smag (R. Moshe of Coucy), plain reading

Frame `smag/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `work`, `need`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work, need}: fits as recorded *(degenerate)*
- {question, work}: fits as recorded *(degenerate)*
- {work, common}: fits if filled (1 value): `stones.common` = not_everyone *(degenerate)*

Rows: `p_smag_child` (yesh in `carry_child`, per own words, maskana) [where work is carrying/kindling, need is some/mitzvah]; `p_smag_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [where work is extinguishing]; `p_smag_stones` (ein in `stones`, per own words, maskana) [where need is none/later].

Sources: Sefer Mitzvot Gadol, Negative Commandments 75:1.

### Tosafot, plain reading

Frame `tosafot/plain`. 16 rows count, 64 clashing pairs. Features named in its rows' conditions: `question`, `work`, `need`, `common`, `for_whom`.
Under those features: fits if filled: `for_gentile.need` = forbidden.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work, common}: fits if filled (4 values): `burning_sacred.common` = not_everyone, `for_gentile.common` = not_everyone, `stones.common` = not_everyone, `stroll_ball.common` = everyone

Rows: `p_tosafot_ball` (yesh in `stroll_ball`, per own words, maskana) [where need is some/mitzvah]; `p_tosafot_body` (ein in `water_for_body`, per own words, maskana) [where common is not_everyone]; `p_tosafot_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_tosafot_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [where work is extinguishing]; `p_tosafot_extinguish_tools` (ein in `extinguish_lamp`, per own words, maskana) [plain-text condition, not read: 'where the act only serves the need']; `p_tosafot_feet` (yesh in `water_for_feet`, per own words, maskana) [where common is everyone]; `p_tosafot_gentile` (ein in `for_gentile`, per own words, maskana) [where for_whom is gentile]; `p_tosafot_house` (yesh in `fallen_house`, per own words, maskana) [where need is some/mitzvah]; `p_tosafot_incense` (ein in `incense`, per own words, maskana) *(model-inferred)* [where common is not_everyone]; `p_tosafot_intercourse` (yesh in `intercourse`, per own words, maskana) [where need is some/mitzvah]; `p_tosafot_nerve` (yesh in `nerve_milk`, per own words, maskana) [plain-text condition, not read: 'where the day has some need of it']; `p_tosafot_offering` (yesh in `freewill_offering`, per own words, maskana) [plain-text condition, not read: 'where the day has some need of it']; `p_tosafot_offering_verse` (yesh in `freewill_offering`, per own words, maskana) [where question is torah]; `p_tosafot_sacred` (ein in `burning_sacred`, per own words, maskana) [where need is none/later]; `p_tosafot_stones` (ein in `stones`, per own words, maskana) [where need is none/later]; `p_tosafot_weekday` (ein in `weekday_baking`, per own words, maskana) [where need is none/later].

Sources: Tosafot on Beitzah 12a:8:1; Tosafot on Beitzah 21b:12:1; Tosafot on Beitzah 23a:1:1; Tosafot on Ketubot 7a:7:1; Tosafot on Ketubot 7a:5:1; Tosafot on Shabbat 95a:2:2; Tosafot on Beitzah 12b:3:1; Tosafot on Beitzah 12a:3:1; Tosafot on Shabbat 24b:6:1.

### Tosafot, as Rashba (R. Shlomo b. Aderet) reads it

Frame `tosafot/rashba`. 17 rows count, 72 clashing pairs. Features named in its rows' conditions: `question`, `work`, `need`, `common`, `for_whom`.
Under those features: fits if filled: `for_gentile.need` = forbidden.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work, common}: fits if filled (5 values): `burning_sacred.common` = not_everyone, `for_gentile.common` = not_everyone, `idle_lamp.common` = not_everyone, `stones.common` = not_everyone, `stroll_ball.common` = everyone

Rows: `p_tosafot_ball` (yesh in `stroll_ball`, per own words, maskana) [where need is some/mitzvah]; `p_tosafot_body` (ein in `water_for_body`, per own words, maskana) [where common is not_everyone]; `p_tosafot_child` (yesh in `carry_child`, per own words, maskana) [where need is some/mitzvah]; `p_tosafot_extinguish` (ein in `extinguish_lamp`, per own words, maskana) [where work is extinguishing]; `p_tosafot_extinguish_tools` (ein in `extinguish_lamp`, per own words, maskana) [plain-text condition, not read: 'where the act only serves the need']; `p_tosafot_feet` (yesh in `water_for_feet`, per own words, maskana) [where common is everyone]; `p_tosafot_gentile` (ein in `for_gentile`, per own words, maskana) [where for_whom is gentile]; `p_tosafot_house` (yesh in `fallen_house`, per own words, maskana) [where need is some/mitzvah]; `p_tosafot_incense` (ein in `incense`, per own words, maskana) *(model-inferred)* [where common is not_everyone]; `p_tosafot_intercourse` (yesh in `intercourse`, per own words, maskana) [where need is some/mitzvah]; `p_tosafot_lamp` (ein in `idle_lamp`, per Rashba (R. Shlomo b. Aderet), maskana) [where need is none/later]; `p_tosafot_nerve` (yesh in `nerve_milk`, per own words, maskana) [plain-text condition, not read: 'where the day has some need of it']; `p_tosafot_offering` (yesh in `freewill_offering`, per own words, maskana) [plain-text condition, not read: 'where the day has some need of it']; `p_tosafot_offering_verse` (yesh in `freewill_offering`, per own words, maskana) [where question is torah]; `p_tosafot_sacred` (ein in `burning_sacred`, per own words, maskana) [where need is none/later]; `p_tosafot_stones` (ein in `stones`, per own words, maskana) [where need is none/later]; `p_tosafot_weekday` (ein in `weekday_baking`, per own words, maskana) [where need is none/later].

Sources: Tosafot on Beitzah 12a:8:1; Tosafot on Beitzah 21b:12:1; Tosafot on Beitzah 23a:1:1; Tosafot on Ketubot 7a:7:1; Tosafot on Ketubot 7a:5:1; Tosafot on Shabbat 95a:2:2; Rashba on Beitzah 22b:7; Tosafot on Beitzah 12b:3:1; Tosafot on Beitzah 12a:3:1; Tosafot on Shabbat 24b:6:1.

### Tur (R. Yaakov b. Asher), plain reading

Frame `tur/plain`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `work`, `need`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits as recorded
- {common}: fits if filled (3 values): `money_key.common` = not_everyone, `stroll_ball.common` = everyone, `vessels.common` = not_everyone

Rows: `p_tur_child` (yesh in `carry_child`, per own words, maskana) [where work is carrying/kindling, need is some/mitzvah]; `p_tur_key` (ein in `money_key`, per own words, maskana) [where need is none/later]; `p_tur_stroll` (yesh in `stroll_ball`, per own words, maskana) [plain-text condition, not read: 'if he cannot leave the child at home alone']; `p_tur_vessels` (ein in `vessels`, per own words, maskana) [where need is none/later].

Sources: Tur, Orach Chayim 495:1; Tur, Orach Chayim 518:1.

### Tur (R. Yaakov b. Asher), as Beit Yosef (R. Yosef Karo) reads it

Frame `tur/beit_yosef`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `work`, `need`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {need}: fits as recorded
- {common}: fits if filled (4 values): `idle_lamp.common` = not_everyone, `money_key.common` = not_everyone, `stroll_ball.common` = everyone, `vessels.common` = not_everyone

Rows: `p_tur_child` (yesh in `carry_child`, per own words, maskana) [where work is carrying/kindling, need is some/mitzvah]; `p_tur_key` (ein in `money_key`, per own words, maskana) [where need is none/later]; `p_tur_lamp` (ein in `idle_lamp`, per Beit Yosef (R. Yosef Karo), maskana) [where need is none/later]; `p_tur_stroll` (yesh in `stroll_ball`, per own words, maskana) [plain-text condition, not read: 'if he cannot leave the child at home alone']; `p_tur_vessels` (ein in `vessels`, per own words, maskana) [where need is none/later].

Sources: Tur, Orach Chayim 495:1; Tur, Orach Chayim 518:1; Beit Yosef, Orach Chayim 514:6:1.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `burning_sacred.common` | not_everyone | 5 | `meiri/plain`, `mishnah_berurah/plain`, `rosh/plain`, `tosafot/plain`, `tosafot/rashba` |
| `for_gentile.need` | forbidden | 5 | `shulchan_arukh/plain`, `shulchan_arukh/beit_yosef`, `shulchan_arukh/mishnah_berurah`, `shulchan_arukh/turei_zahav`, `l_gentile_sa_vessels` |
| `stones.common` | not_everyone | 5 | `meiri/plain`, `mishnah_berurah/plain`, `rashi/penei_yehoshua #p_rashi_stones_py`, `tosafot/plain`, `tosafot/rashba` |
| `for_gentile.common` | not_everyone | 4 | `mishnah_berurah/plain`, `shulchan_arukh/magen_avraham`, `tosafot/plain`, `tosafot/rashba` |
| `idle_lamp.common` | not_everyone | 3 | `mishnah_berurah/plain`, `shulchan_arukh/magen_avraham`, `tosafot/rashba` |
| `food_works.common` | everyone | 2 | `meiri/plain`, `mishnah_berurah/plain` |
| `for_animals.need` | forbidden | 2 | `rashba/maggid_mishneh`, `rema/gra` |
| `found_chametz.need` | heaven | 2 | `ritva/plain`, `ritva/shita_mekubetzet` |
| `incense.for_whom` | animal | 2 | `rashi/teacher_shita`, `rosh/mishnah_berurah` |
| `money_key.need` | forbidden | 2 | `maharshal/magen_avraham`, `rambam/peri_chadash` |
| `stones.common` | everyone | 2 | `rashi/plain`, `rashi/penei_yehoshua #p_rashi_stones` |
| `stroll_ball.common` | everyone | 2 | `tosafot/plain`, `tosafot/rashba` |
| `stroll_ball.for_whom` | gentile | 2 | `ramban/ran`, `rashba/gra` |
| `synagogue_lamp.common` | everyone | 2 | `meiri/plain`, `rosh/plain` |
| `the_dead.common` | everyone | 2 | `mishnah_berurah/plain`, `rosh/plain` |
| `the_dead.for_whom` | animal | 2 | `ramban/ran`, `rashba/gra` |
| `vessels.common` | not_everyone | 2 | `rashi/tosafot`, `rosh/plain` |
| `food_works.for_whom` | animal | 1 | `rambam/shaar_hamelech #p_rambam_works_sh` |
| `food_works.need` | forbidden | 1 | `rambam/maggid_mishneh #p_rambam_works_maggid` |
| `found_chametz.common` | not_everyone | 1 | `mishnah_berurah/plain` |
| `freewill_offering.common` | everyone | 1 | `meiri/plain` |
| `idle_lamp.common` | everyone | 1 | `meiri/plain` |
| `idle_lamp.for_whom` | gentile | 1 | `shulchan_arukh/gra` |
| `late_circumcision.common` | not_everyone | 1 | `meiri/plain` |
| `money_key.common` | not_everyone | 1 | `mishnah_berurah/plain` |
| `split_wood.need` | forbidden | 1 | `ran/beit_yosef` |
| `synagogue_lamp.for_whom` | gentile | 1 | `rosh/mishnah_berurah` |
| `vessels.for_whom` | animal | 1 | `shulchan_arukh/gra` |
| `weekday_baking.common` | not_everyone | 1 | `meiri/plain` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_py_tobacco_first` (ein in `tobacco`, per own words, rejected) *(model-inferred)* [where common is not_everyone] in `penei_yehoshua/plain #p_py_tobacco_first` (tested on the features that reading names: `work`, `common`): conflicts with that reading unless unknown values are filled: `food_works.common` = everyone. Sources: Penei Yehoshua on Shabbat 39b:17.
- `p_shita_gentile` (yesh in `for_gentile`, per own words, rejected) [plain-text condition, not read: 'for food, as the kind of work that was permitted, whoever eats it'] in `shita_mekubetzet/plain` (the reading names no feature, so tested on the whole schema: `question`, `work`, `need`, `common`, `for_whom`): fits with the other rows of that reading. Sources: Shita Mekubetzet on Ketubot 7a:7.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'but not to fireworks on Simchat Torah, which not everyone enjoys': `p_ma_synagogue`.
- 'for a mitzvah that is not of that day': `p_mb_sacred`.
- 'for a mitzvah whose time came before the festival': `p_ritva_found`, `p_raah_found`, `p_rashba_found`, `p_ma_found`, `p_gra_found`, `p_ritva_circ`.
- 'for a work that was never permitted in its usual way, such as plowing': `p_yochanan_plow`.
- 'for an idle lamp, such as one lit for honour': `p_raavad_lamp`.
- 'for building: it was never permitted for food': `p_rambam_house_py`.
- 'for fear of theft alone': `p_taz_key`, `p_mb_key`.
- 'for food, as the kind of work that was permitted, whoever eats it': `p_shita_gentile`.
- 'for honour alone, which is neither food nor what everyone needs or enjoys': `p_rashba_synagogue`.
- 'for the key of vessels, and not of food': `p_bh_key`.
- 'for what everyone needs or enjoys, and only if it could not have been done before the festival': `p_raavad_intercourse`.
- 'for what is not usual, such as this': `p_papi_intercourse_tosafot2`.
- 'for what serves neither food nor adornment': `p_geonim_key`, `p_maharshal_key`.
- 'for what the Torah requires to be burned': `p_akiva_chametz_sh`, `p_rambam_sacred_lm`.
- 'from a leave that itself came only by this rule': `p_abuhav_wood`.
- 'if he cannot leave the child at home alone': `p_tam_stroll`, `p_tur_stroll`.
- 'if he did not annul it, so that he would transgress by keeping it': `p_yechiel_found`.
- 'if he does not take them out for tomorrow': `p_rashi_vessels`, `p_rif_vessels_ran`.
- 'if they are fit for use on the festival': `p_shl_vessels`.
- 'only for a lamp lit to show off his wealth': `p_maharshal_lamp`.
- 'since it could be eaten, and he does enjoy it on the festival': `p_ramban_nerve`.
- 'since it is for health, as a sweat bath is': `p_py_tobacco`.
- 'since it is of some need, and is something that everyone needs or enjoys': `p_meiri_lamp`.
- 'where a verse ('for you') brings the first ban back': `p_rambam_weekday_lm`.
- 'where gentiles will tend to the dead in any case, so that he has no honour from it': `p_ran_dead`.
- 'where no living person has enjoyment from it': `p_ramban_dead`, `p_rashba_dead`.
- 'where the act is not part of the enjoyment itself': `p_rashba_extinguish`.
- 'where the act only serves the need': `p_tosafot_extinguish_tools`, `p_ramban_extinguish`.
- 'where the day has no need of it at all': `p_akiva_chametz_py`.
- 'where the day has some need of it': `p_tosafot_offering`, `p_rosh_offering`, `p_tosafot_nerve`, `p_rosh_nerve`.
- 'where there is no such mitzvah, or where the act only serves the need': `p_rosh_extinguish`.
- `l_carcass_plow` (no feature parts it). Recorded answer: The plowing that a festival allows is not done in the usual way, so nothing is carried over from it.
