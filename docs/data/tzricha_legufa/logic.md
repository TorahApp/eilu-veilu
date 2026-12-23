# Logic check for מלאכה שאינה צריכה לגופה (`tzricha_legufa`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `question`, what is asked? (liable: does he owe a sin offering? (חייב או פטור); outright: may he do it to begin with? (לכתחילה)), `purpose`, what does he do it for? (own: for the use that the work or the thing itself has (לגופה); rid: to be rid of the thing; harm: to keep off harm, pain or dirt; save: to save something; other: for another use; none: for no use), `work`, which work is it? (carrying: carrying out (הוצאה); extinguishing: putting out a fire (כיבוי); kindling: kindling (הבערה); digging: digging (חופר); building: building, or making an opening (בונה); demolishing: demolishing (סותר); trapping: trapping (צידה); killing: killing (נטילת נשמה); wounding: wounding (חובל); tearing: tearing (קורע); selecting: selecting (בורר); not_shabbat: none: a ban outside Shabbat), `stake`, what is at stake? (blank where disputed) (pain: his own pain or fright, with no danger to life; many: harm to many people; dignity: human dignity (כבוד הבריות); holy: a mitzvah or holy writings; money: property; none: none of these), `spoils`, does the act mend or spoil? (blank where disputed or not said) (improves: it mends something (מתקן); spoils: it only spoils (מקלקל)).
Rows the text only raises (certainty: possible), left out of every reading: `p_gen_hai`, `p_gen_rif_meiri`, `p_gen_rif_maor`, `p_gen_rif_maggid`, `p_gen_meiri`, `p_dead_meiri`, `p_dignity_sa`, `p_smell_hanaah`, `p_smell_maor`, `p_spade_hava`, `p_spade_bed_riva`, `p_pit_yehuda_first`, `p_coal_rosh`, `p_thorn_meiri`, `p_snake_maor`, `p_abscess_maor`, `p_kill_huna`, `p_kill_meiri`, `p_kill_rambam_tread`, `p_tdead_rambam`, `p_books_rambam`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

None.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_anger_kashya`** (R. Yehuda (bar Ilai); raised by the Gemara; outcome answered): `p_anger_yehuda` (ein in `tear_anger`, per the Gemara, maskana) vs `p_pit_yehuda` (not_this_principle in `pit_earth`, per the Gemara, maskana). One end rests on something other than this principle, so there is no stance there to compare. Recorded answer: Tearing in anger mends something: it calms his temper. The Gemara asks from what R. Yehuda is known to hold of a man who spoils, and names no case; that the pit is one is our own tie. Sources: Shabbat 105b:8; Shabbat 105b:7; Shabbat 73b:6; Chagigah 10a:16.
- **`l_sick_meiri_abscess`** (Meiri (R. Menachem HaMeiri); raised by Meiri (R. Menachem HaMeiri); outcome answered): `p_sick_meiri` (yesh in `lamp_sick`, per own words, maskana) [where question is liable] vs `p_abscess_meiri` (yesh in `abscess`, per own words, maskana) [where stake is pain]. The map records an answer. Features: the two ends do not clash as stances. Recorded answer: Three answers: putting out the lamp does not itself take the harm away; it is not so clear that the harm comes from the lamp; and he can help himself in other ways, such as a screen. Sources: Meiri on Shabbat 29b:15; Meiri on Shabbat 3a:4; Meiri on Shabbat 3a:3.
- **`l_smell_dead_kashya`** (R. Shimon; raised by the Gemara; outcome answered): `p_smell_ilaa` (ein in `smelling_dead`, per R. Ila'a (R. Ela), maskana) [where purpose is own] vs `p_dead_shimon` (yesh in `carry_dead`, per R. Yochanan, maskana). The map records an answer. Features: recorded case values and the rows' structured conditions part the two ends on `purpose`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_smell_ilaa`, {purpose} fits if unknown values are filled. In the whole reading of `p_dead_shimon`, {purpose} fits as recorded. Recorded answer: The Mishna speaks of a gentile's corpse that does not smell, taken out for his dog. So R. Shimon's exemption there does not meet his agreement about a bad smell. Sources: Jerusalem Talmud Shabbat 10:5:4; Penei Moshe on Jerusalem Talmud Shabbat 10:5:4:2; Shabbat 94b:1; Shabbat 94a:5.
- **`l_snake_bahag`** (Shmuel; raised by Halakhot Gedolot; outcome answered): `p_snake_shmuel_bahag` (not_this_principle in `snake_trap`, per Halakhot Gedolot, contested) vs `p_coal_shmuel` (ein in `coal_public`, per the Gemara, maskana). One end rests on something other than this principle, so there is no stance there to compare. Recorded answer: Shmuel does follow R. Yehuda, but not where many are harmed; the report says both that R. Yehuda agrees there and that Shmuel disputes him there. Glowing metal hurts many, since its glow fades while it still burns. A coal of wood does not. Sources: Sefer Yereim 274:18; Shabbat 42a:2; Shabbat 42a:3.
- **`l_snake_bahag_yer`** (Shmuel; raised by Halakhot Gedolot; outcome answered): `p_snake_shmuel_yereim` (not_this_principle in `snake_trap`, per R. Eliezer of Metz, maskana) vs `p_coal_shmuel` (ein in `coal_public`, per the Gemara, maskana). One end rests on something other than this principle, so there is no stance there to compare. Recorded answer: Shmuel does not hold what Rav said, that this trapping is a work not needed for itself. For him, trapping only to drive off a harm is no trapping at all. Sources: Sefer Yereim 274:18; Shabbat 42a:2; Shabbat 42a:3.
- **`l_snake_hai_rashba`** (Shmuel; raised by Rashba (R. Shlomo b. Aderet); outcome answered): `p_snake_shmuel_hai` (not_this_principle in `snake_trap`, per Rav Hai Gaon, maskana) vs `p_coal_shmuel` (ein in `coal_public`, per the Gemara, maskana). One end rests on something other than this principle, so there is no stance there to compare. Recorded answer: A snake goes about and harms many, and they cannot all guard against it, so Shmuel counts it like danger to life. A coal of wood stays where it is, and each can keep away from it. Sources: Rashba on Shabbat 42a:1; Shabbat 42a:2; Shabbat 42a:3.
- **`l_snake_rmb_self`** (Rambam (Mishneh Torah); raised by Ramach (R. Moshe HaKohen); outcome answered): `p_snake_rambam` (not_this_principle in `snake_trap`, per Maggid Mishneh (R. Vidal of Tolosa), maskana) vs `p_gen_rambam` (ein in `general_rule`, per own words, maskana). One end rests on something other than this principle, so there is no stance there to compare. Recorded answer: Only trapping for no need depends on R. Shimon. The snake and the abscess are no full work, so R. Yehuda permits them too. Sources: Kessef Mishneh on Mishneh Torah, Sabbath 1:7:3; Maggid Mishneh on Mishneh Torah, Sabbath 10:17:1; Mishneh Torah, Sabbath 1:7.

## 3. Readings with clashing rows

20 readings with rows whose stances clash; 73 hold one stance throughout (or have one row).

### Meiri (R. Menachem HaMeiri), plain reading

Frame `meiri/plain`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `question`, `work`, `stake`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work}: fits as recorded *(degenerate)*
- {stake}: fits as recorded
- {purpose}: fits as recorded
- {spoils}: fits if filled (4 values): `abscess.spoils` = improves, `lamp_sick.spoils` = improves, `outside_shabbat.spoils` = spoils, `snake_trap.spoils` = improves

Rows: `p_abscess_meiri` (yesh in `abscess`, per own words, maskana) [where stake is pain]; `p_outside_meiri` (ein in `outside_shabbat`, per own words, maskana) [where work is not_shabbat]; `p_sick_meiri` (yesh in `lamp_sick`, per own words, maskana) [where question is liable]; `p_snake_meiri` (yesh in `snake_trap`, per own words, maskana) [where stake is pain].

Sources: Meiri on Shabbat 3a:4; Meiri on Shabbat 3a:3; Meiri on Shabbat 29b:10; Meiri on Shabbat 29b:15; Meiri on Shabbat 3a:2.

### Mishnah Berurah (R. Yisrael Meir Kagan), plain reading

Frame `mishnah_berurah/plain`. 13 rows count, 36 clashing pairs. Features named in its rows' conditions: `question`, `purpose`, `stake`.
Under those features: fits if filled: `general_rule.purpose` = harm.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question, purpose}: fits if filled (1 value): `general_rule.purpose` = harm
- {question, work, stake}: fits if filled (1 value): `general_rule.work` = building
- {purpose, spoils}: fits if filled (3 values): `general_rule.purpose` = harm, `house_fire.spoils` = spoils, `lamp_spare.spoils` = improves
- {stake, spoils}: fits if filled (4 values): `general_rule.stake` = holy, `house_fire.spoils` = spoils, `lamp_spare.spoils` = improves, `trap_no_need.spoils` = spoils
- {work, spoils}: fits if filled (5 values): `coal_public.spoils` = spoils, `general_rule.work` = building, `house_fire.spoils` = improves, `lamp_sick.spoils` = spoils, `lamp_spare.spoils` = spoils

Rows: `p_abscess_mb` (yesh in `abscess`, per own words, maskana) [where stake is pain]; `p_coal_mb` (yesh in `coal_public`, per own words, maskana) [where stake is many]; `p_dignity_mb` (ein in `dead_dignity`, per own words, maskana) [where question is outright]; `p_fest_mb` (yesh in `pit_festival`, per own words, maskana) [where stake is holy]; `p_fire_mb` (ein in `house_fire`, per own words, maskana) [where stake is money]; `p_gen_mb` (yesh in `general_rule`, per own words, maskana) [where question is liable]; `p_pit_mb` (yesh in `pit_earth`, per own words, maskana) [where question is liable]; `p_select_bh` (ein in `selecting`, per own words, maskana) [where purpose is own]; `p_sick_mb` (yesh in `lamp_sick`, per own words, maskana) [where question is liable]; `p_snake_mb` (yesh in `snake_trap`, per own words, maskana) [where stake is pain]; `p_spare_mb` (yesh in `lamp_spare`, per own words, maskana) [where question is liable]; `p_trap_mb` (yesh in `trap_no_need`, per own words, maskana) [where question is liable]; `p_wick_mb` (ein in `wick_singe`, per own words, maskana) [where purpose is own].

Sources: Mishnah Berurah 328:90; Mishnah Berurah 334:84; Mishnah Berurah 311:10; Mishnah Berurah 498:73; Mishnah Berurah 334:76; Mishnah Berurah 316:34; Mishnah Berurah 278:3; Biur Halacha 319:3:4; Mishnah Berurah 316:27; Mishnah Berurah 316:33.

### Rabbeinu Chananel, as Ramban (R. Moshe b. Nachman) reads it

Frame `r_chananel/ramban`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {stake}: fits if filled (1 value): `general_rule.stake` = holy

Rows: `p_dignity_chananel` (ein in `dead_dignity`, per Ramban (R. Moshe b. Nachman), maskana) [where question is outright]; `p_gen_chananel` (yesh in `general_rule`, per own words, maskana); `p_purse_chananel` (yesh in `dead_child_purse`, per own words, maskana); `p_zav_chananel` (yesh in `zav_pouch`, per own words, maskana).

Sources: Chiddushei Ramban on Shabbat 94b:1; Rabbeinu Chananel on Shabbat 142a:1; Rabbeinu Chananel on Shabbat 12a:1.

### R. Shimon, as Ba'al HaMaor (R. Zerachya HaLevi) reads it

Frame `r_shimon/baal_hamaor`. 9 rows count, 8 clashing pairs. Features named in its rows' conditions: `question`, `work`.
Under those features: fits if filled: `general_rule.work` = building.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work}: fits if filled (1 value): `general_rule.work` = building
- {purpose}: fits if filled (2 values): `general_rule.purpose` = harm, `selecting.purpose` = none

Rows: `p_anger_shimon` (yesh in `tear_anger`, per the Gemara, maskana); `p_coal_shimon` (yesh in `coal_public`, per the Gemara, maskana); `p_dead_shimon_maor` (yesh in `carry_dead`, per Ba'al HaMaor (R. Zerachya HaLevi), maskana); `p_gen_shimon` (yesh in `general_rule`, per the Gemara, maskana); `p_pit_shimon_maor` (yesh in `pit_earth`, per Ba'al HaMaor (R. Zerachya HaLevi), maskana); `p_select_maor` (ein in `selecting`, per Ba'al HaMaor (R. Zerachya HaLevi), maskana) [where work is selecting]; `p_sick_shimon` (yesh in `lamp_sick`, per the Gemara, maskana) [where question is liable]; `p_spare_shimon` (yesh in `lamp_spare`, per the Gemara, maskana); `p_tflesh_shimon` (yesh in `thorn_flesh`, per the Gemara, maskana).

Sources: Shabbat 105b:7; Shabbat 42a:2; HaMaor HaKatan on Shabbat 37b:1; Chagigah 10a:15; Shabbat 30a:2; Shabbat 31b:6; Sanhedrin 85a:1; Sanhedrin 84b:19.

### R. Shimon, as Meiri (R. Menachem HaMeiri) reads it

Frame `r_shimon/meiri`. 13 rows count, 30 clashing pairs. Features named in its rows' conditions: `question`, `purpose`.
Under those features: fits if filled: `general_rule.purpose` = harm, `smelling_dead.purpose` = harm, `tear_dead.purpose` = harm.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {purpose}: fits if filled (3 values): `general_rule.purpose` = harm, `smelling_dead.purpose` = harm, `tear_dead.purpose` = harm

Rows: `p_anger_shimon` (yesh in `tear_anger`, per the Gemara, maskana); `p_coal_shimon` (yesh in `coal_public`, per the Gemara, maskana); `p_dead_shimon_meiri` (yesh in `carry_dead`, per Meiri (R. Menachem HaMeiri), maskana); `p_demolish_meiri` (ein in `demolish`, per Meiri (R. Menachem HaMeiri), maskana) [where purpose is own]; `p_gen_shimon` (yesh in `general_rule`, per the Gemara, maskana); `p_pit_shimon` (yesh in `pit_earth`, per the Gemara, maskana); `p_select_meiri` (ein in `selecting`, per Meiri (R. Menachem HaMeiri), maskana) [where purpose is own]; `p_sick_shimon` (yesh in `lamp_sick`, per the Gemara, maskana) [where question is liable]; `p_smell_meiri` (yesh in `smelling_dead`, per Meiri (R. Menachem HaMeiri), maskana); `p_spade_grave` (ein in `spade_scroll`, per Meiri (R. Menachem HaMeiri), maskana) [where purpose is own]; `p_spare_shimon` (yesh in `lamp_spare`, per the Gemara, maskana); `p_tdead_shimon_meiri` (yesh in `tear_dead`, per Meiri (R. Menachem HaMeiri), maskana); `p_tflesh_shimon` (yesh in `thorn_flesh`, per the Gemara, maskana).

Sources: Shabbat 105b:7; Shabbat 42a:2; Meiri on Shabbat 3a:4; Meiri on Shabbat 106a:8; Chagigah 10a:15; Meiri on Shabbat 106a:5; Shabbat 30a:2; Meiri on Shabbat 93b:8; Meiri on Shabbat 94b:1; Shabbat 31b:6; Meiri on Shabbat 29b:15; Sanhedrin 85a:1; Sanhedrin 84b:19.

### R. Shimon, as Rabbeinu Chananel reads it

Frame `r_shimon/r_chananel`. 8 rows count, 7 clashing pairs. Features named in its rows' conditions: `question`, `purpose`.
Under those features: fits if filled: `general_rule.purpose` = harm.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {purpose}: fits if filled (1 value): `general_rule.purpose` = harm
- {work}: fits if filled (1 value): `general_rule.work` = building
- {stake}: fits if filled (2 values): `general_rule.stake` = holy, `smelling_dead.stake` = dignity

Rows: `p_anger_shimon` (yesh in `tear_anger`, per the Gemara, maskana); `p_coal_shimon` (yesh in `coal_public`, per the Gemara, maskana); `p_gen_shimon` (yesh in `general_rule`, per the Gemara, maskana); `p_pit_shimon` (yesh in `pit_earth`, per the Gemara, maskana); `p_sick_shimon` (yesh in `lamp_sick`, per the Gemara, maskana) [where question is liable]; `p_smell_chananel` (ein in `smelling_dead`, per Rabbeinu Chananel, maskana) [where purpose is own]; `p_spare_shimon` (yesh in `lamp_spare`, per the Gemara, maskana); `p_tflesh_shimon` (yesh in `thorn_flesh`, per the Gemara, maskana).

Sources: Shabbat 105b:7; Shabbat 42a:2; Chagigah 10a:15; Shabbat 30a:2; Rabbeinu Chananel on Shabbat 95b:2; Shabbat 31b:6; Sanhedrin 85a:1; Sanhedrin 84b:19.

### R. Shimon, as R. Eliezer of Metz reads it

Frame `r_shimon/r_eliezer_metz`. 9 rows count, 8 clashing pairs. Features named in its rows' conditions: `question`, `purpose`.
Under those features: fits if filled: `general_rule.purpose` = harm.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {purpose}: fits if filled (1 value): `general_rule.purpose` = harm

Rows: `p_anger_shimon` (yesh in `tear_anger`, per the Gemara, maskana); `p_coal_shimon` (yesh in `coal_public`, per the Gemara, maskana); `p_dead_shimon_yereim` (yesh in `carry_dead`, per R. Eliezer of Metz, maskana); `p_gen_shimon` (yesh in `general_rule`, per the Gemara, maskana); `p_pit_shimon` (yesh in `pit_earth`, per the Gemara, maskana); `p_sick_shimon` (yesh in `lamp_sick`, per the Gemara, maskana) [where question is liable]; `p_spade_bed_yereim` (ein in `spade_scroll`, per R. Eliezer of Metz, maskana) [where purpose is own]; `p_spare_shimon` (yesh in `lamp_spare`, per the Gemara, maskana); `p_tflesh_shimon` (yesh in `thorn_flesh`, per the Gemara, maskana).

Sources: Shabbat 105b:7; Shabbat 42a:2; Sefer Yereim 274:28; Chagigah 10a:15; Shabbat 30a:2; Shabbat 31b:6; Sanhedrin 85a:1; Sanhedrin 84b:19.

### R. Shimon, as R. Ila'a (R. Ela) reads it

Frame `r_shimon/r_ilaa`. 8 rows count, 7 clashing pairs. Features named in its rows' conditions: `question`, `purpose`.
Under those features: fits if filled: `general_rule.purpose` = harm.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {purpose}: fits if filled (1 value): `general_rule.purpose` = harm
- {work}: fits if filled (1 value): `general_rule.work` = building
- {stake}: fits if filled (2 values): `general_rule.stake` = holy, `smelling_dead.stake` = dignity

Rows: `p_anger_shimon` (yesh in `tear_anger`, per the Gemara, maskana); `p_coal_shimon` (yesh in `coal_public`, per the Gemara, maskana); `p_gen_shimon` (yesh in `general_rule`, per the Gemara, maskana); `p_pit_shimon` (yesh in `pit_earth`, per the Gemara, maskana); `p_sick_shimon` (yesh in `lamp_sick`, per the Gemara, maskana) [where question is liable]; `p_smell_ilaa` (ein in `smelling_dead`, per R. Ila'a (R. Ela), maskana) [where purpose is own]; `p_spare_shimon` (yesh in `lamp_spare`, per the Gemara, maskana); `p_tflesh_shimon` (yesh in `thorn_flesh`, per the Gemara, maskana).

Sources: Shabbat 105b:7; Shabbat 42a:2; Chagigah 10a:15; Shabbat 30a:2; Jerusalem Talmud Shabbat 10:5:4; Penei Moshe on Jerusalem Talmud Shabbat 10:5:4:2; Shabbat 31b:6; Sanhedrin 85a:1; Sanhedrin 84b:19.

### R. Shimon, as R. Yochanan, brother of Mar b. Ravana reads it

Frame `r_shimon/r_yochanan_achuha`. 8 rows count, 7 clashing pairs. Features named in its rows' conditions: `question`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {purpose}: fits if filled (1 value): `general_rule.purpose` = harm
- {work}: fits if filled (1 value): `general_rule.work` = building
- {stake}: fits if filled (1 value): `general_rule.stake` = holy
- {question, spoils}: fits if filled (1 value): `coal_public.spoils` = spoils

Rows: `p_anger_shimon` (yesh in `tear_anger`, per the Gemara, maskana); `p_coal_shimon` (yesh in `coal_public`, per the Gemara, maskana); `p_dignity_shimon` (ein in `dead_dignity`, per R. Yochanan, brother of Mar b. Ravana, maskana) [where question is outright]; `p_gen_shimon` (yesh in `general_rule`, per the Gemara, maskana); `p_pit_shimon` (yesh in `pit_earth`, per the Gemara, maskana); `p_sick_shimon` (yesh in `lamp_sick`, per the Gemara, maskana) [where question is liable]; `p_spare_shimon` (yesh in `lamp_spare`, per the Gemara, maskana); `p_tflesh_shimon` (yesh in `thorn_flesh`, per the Gemara, maskana).

Sources: Shabbat 105b:7; Shabbat 42a:2; Shabbat 94b:2; Chagigah 10a:15; Shabbat 30a:2; Shabbat 31b:6; Sanhedrin 85a:1; Sanhedrin 84b:19.

### R. Shimon, as Ramban (R. Moshe b. Nachman) reads it

Frame `r_shimon/ramban`. 8 rows count, 7 clashing pairs. Features named in its rows' conditions: `question`, `purpose`.
Under those features: fits if filled: `general_rule.purpose` = harm.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {purpose}: fits if filled (1 value): `general_rule.purpose` = harm
- {work}: fits if filled (1 value): `general_rule.work` = building
- {stake, spoils}: fits if filled (2 values): `general_rule.stake` = dignity, `tear_anger.spoils` = spoils

Rows: `p_anger_shimon` (yesh in `tear_anger`, per the Gemara, maskana); `p_coal_shimon` (yesh in `coal_public`, per the Gemara, maskana); `p_gen_shimon` (yesh in `general_rule`, per the Gemara, maskana); `p_pit_shimon` (yesh in `pit_earth`, per the Gemara, maskana); `p_select_ramban` (ein in `selecting`, per Ramban (R. Moshe b. Nachman), maskana) [where purpose is own]; `p_sick_shimon` (yesh in `lamp_sick`, per the Gemara, maskana) [where question is liable]; `p_spare_shimon` (yesh in `lamp_spare`, per the Gemara, maskana); `p_tflesh_shimon` (yesh in `thorn_flesh`, per the Gemara, maskana).

Sources: Shabbat 105b:7; Shabbat 42a:2; Chagigah 10a:15; Chiddushei Ramban on Shabbat 106a:1; Shabbat 30a:2; Shabbat 31b:6; Sanhedrin 85a:1; Sanhedrin 84b:19.

### R. Shimon, as Rashba (R. Shlomo b. Aderet) reads it

Frame `r_shimon/rashba`. 12 rows count, 11 clashing pairs. Features named in its rows' conditions: `question`, `purpose`, `stake`.
Under those features: fits if filled: `general_rule.purpose` = harm, `tear_dead.purpose` = harm.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {purpose}: fits if filled (2 values): `general_rule.purpose` = harm, `tear_dead.purpose` = harm
- {stake}: fits if filled (2 values): `general_rule.stake` = holy, `smelling_dead.stake` = dignity

Rows: `p_anger_shimon` (yesh in `tear_anger`, per the Gemara, maskana); `p_books_shimon_rashba` (yesh in `fire_books`, per Rashba (R. Shlomo b. Aderet), maskana) [where stake is holy]; `p_coal_shimon` (yesh in `coal_public`, per the Gemara, maskana); `p_dead_shimon_rashba` (yesh in `carry_dead`, per Rashba (R. Shlomo b. Aderet), maskana); `p_fest_gemara` (yesh in `pit_festival`, per Rashba (R. Shlomo b. Aderet), maskana); `p_gen_shimon` (yesh in `general_rule`, per the Gemara, maskana); `p_pit_shimon` (yesh in `pit_earth`, per the Gemara, maskana); `p_sick_shimon` (yesh in `lamp_sick`, per the Gemara, maskana) [where question is liable]; `p_smell_rashba` (ein in `smelling_dead`, per Rashba (R. Shlomo b. Aderet), maskana) [where purpose is own]; `p_spare_shimon` (yesh in `lamp_spare`, per the Gemara, maskana); `p_tdead_shimon_rashba` (yesh in `tear_dead`, per Rashba (R. Shlomo b. Aderet), maskana); `p_tflesh_shimon` (yesh in `thorn_flesh`, per the Gemara, maskana).

Sources: Shabbat 105b:7; Rashba on Shabbat 115a:2; Shabbat 42a:2; Rashba on Shabbat 94a:3; Rashba on Shabbat 39a:4; Chagigah 10a:15; Shabbat 30a:2; Shabbat 31b:6; Rashba on Shabbat 105b:2; Sanhedrin 85a:1; Sanhedrin 84b:19.

### R. Shimon, as Rav Hai Gaon reads it

Frame `r_shimon/rav_hai`. 8 rows count, 7 clashing pairs. Features named in its rows' conditions: `question`, `purpose`.
Under those features: fits if filled: `general_rule.purpose` = harm.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {purpose}: fits if filled (1 value): `general_rule.purpose` = harm
- {work}: fits if filled (1 value): `general_rule.work` = building
- {stake}: fits if filled (2 values): `general_rule.stake` = holy, `smelling_dead.stake` = dignity

Rows: `p_anger_shimon` (yesh in `tear_anger`, per the Gemara, maskana); `p_coal_shimon` (yesh in `coal_public`, per the Gemara, maskana); `p_gen_shimon` (yesh in `general_rule`, per the Gemara, maskana); `p_pit_shimon` (yesh in `pit_earth`, per the Gemara, maskana); `p_sick_shimon` (yesh in `lamp_sick`, per the Gemara, maskana) [where question is liable]; `p_smell_hai` (ein in `smelling_dead`, per Rav Hai Gaon, maskana) [where purpose is own]; `p_spare_shimon` (yesh in `lamp_spare`, per the Gemara, maskana); `p_tflesh_shimon` (yesh in `thorn_flesh`, per the Gemara, maskana).

Sources: Shabbat 105b:7; Shabbat 42a:2; Chagigah 10a:15; Shabbat 30a:2; Rav Nissim Gaon on Shabbat 12a:1; Shabbat 31b:6; Sanhedrin 85a:1; Sanhedrin 84b:19.

### R. Shimon, as Rav Hamnuna reads it

Frame `r_shimon/rav_hamnuna`. 8 rows count, 7 clashing pairs. Features named in its rows' conditions: `question`, `purpose`.
Under those features: fits if filled: `general_rule.purpose` = harm.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {purpose}: fits if filled (1 value): `general_rule.purpose` = harm
- {work, stake}: fits if filled (1 value): `general_rule.work` = building
- {stake, spoils}: fits if filled (2 values): `general_rule.stake` = dignity, `tear_anger.spoils` = spoils
- {work, spoils}: fits if filled (4 values): `coal_public.spoils` = spoils, `general_rule.work` = building, `lamp_sick.spoils` = spoils, `lamp_spare.spoils` = spoils

Rows: `p_anger_shimon` (yesh in `tear_anger`, per the Gemara, maskana); `p_coal_shimon` (yesh in `coal_public`, per the Gemara, maskana); `p_gen_shimon` (yesh in `general_rule`, per the Gemara, maskana); `p_pit_shimon` (yesh in `pit_earth`, per the Gemara, maskana); `p_sick_shimon` (yesh in `lamp_sick`, per the Gemara, maskana) [where question is liable]; `p_spare_shimon` (yesh in `lamp_spare`, per the Gemara, maskana); `p_tflesh_shimon` (yesh in `thorn_flesh`, per the Gemara, maskana); `p_wick_shimon` (ein in `wick_singe`, per Rav Hamnuna, maskana) [where purpose is own].

Sources: Shabbat 105b:7; Shabbat 42a:2; Chagigah 10a:15; Shabbat 30a:2; Shabbat 31b:6; Sanhedrin 85a:1; Sanhedrin 84b:19; Shabbat 31b:8.

### R. Shimon, as Rava reads it

Frame `r_shimon/rava`. 8 rows count, 7 clashing pairs. Features named in its rows' conditions: `question`, `purpose`.
Under those features: fits if filled: `general_rule.purpose` = harm.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {purpose}: fits if filled (1 value): `general_rule.purpose` = harm
- {work}: fits if filled (1 value): `general_rule.work` = building
- {stake, spoils}: fits if filled (2 values): `general_rule.stake` = dignity, `tear_anger.spoils` = spoils

Rows: `p_anger_shimon` (yesh in `tear_anger`, per the Gemara, maskana); `p_coal_shimon` (yesh in `coal_public`, per the Gemara, maskana); `p_gen_shimon` (yesh in `general_rule`, per the Gemara, maskana); `p_pit_shimon` (yesh in `pit_earth`, per the Gemara, maskana); `p_sick_shimon` (yesh in `lamp_sick`, per the Gemara, maskana) [where question is liable]; `p_spade_rava` (ein in `spade_scroll`, per Rava, maskana) [where purpose is own]; `p_spare_shimon` (yesh in `lamp_spare`, per the Gemara, maskana); `p_tflesh_shimon` (yesh in `thorn_flesh`, per the Gemara, maskana).

Sources: Shabbat 105b:7; Shabbat 42a:2; Chagigah 10a:15; Shabbat 30a:2; Shabbat 94b:1; Shabbat 31b:6; Sanhedrin 85a:1; Sanhedrin 84b:19.

### R. Shimon, as Ri (R. Yitzchak of Dampierre) reads it, taking the alternative `p_tdead_shimon_ri`

Frame `r_shimon/ri #p_tdead_shimon_ri`. 9 rows count, 8 clashing pairs. Features named in its rows' conditions: `question`, `purpose`.
Under those features: fits if filled: `general_rule.purpose` = harm.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {purpose}: fits if filled (1 value): `general_rule.purpose` = harm
- {stake}: fits if filled (1 value): `general_rule.stake` = dignity
- {work, spoils}: fits if filled (2 values): `tear_anger.spoils` = improves, `tear_dead.spoils` = spoils

Rows: `p_anger_shimon` (yesh in `tear_anger`, per the Gemara, maskana); `p_coal_shimon` (yesh in `coal_public`, per the Gemara, maskana); `p_gen_shimon` (yesh in `general_rule`, per the Gemara, maskana); `p_pit_shimon` (yesh in `pit_earth`, per the Gemara, maskana); `p_sick_shimon` (yesh in `lamp_sick`, per the Gemara, maskana) [where question is liable]; `p_spare_shimon` (yesh in `lamp_spare`, per the Gemara, maskana); `p_tdead_shimon_ri` (ein in `tear_dead`, per Ri (R. Yitzchak of Dampierre), contested) [where purpose is own]; `p_tflesh_shimon` (yesh in `thorn_flesh`, per the Gemara, maskana); `p_zav_shimon_tos` (yesh in `zav_pouch`, per Ri (R. Yitzchak of Dampierre), maskana).

Sources: Shabbat 105b:7; Shabbat 42a:2; Chagigah 10a:15; Shabbat 30a:2; Shabbat 31b:6; Tosafot on Shabbat 105b:7:1; Sanhedrin 85a:1; Sanhedrin 84b:19; Tosafot on Shabbat 93b:7:2.

### R. Shimon, as Tosafot reads it, taking the alternative `p_demolish_tos_mishkan`

Frame `r_shimon/tosafot #p_demolish_tos_mishkan`. 10 rows count, 9 clashing pairs. Features named in its rows' conditions: `question`, `work`.
Under those features: fits if filled: `general_rule.work` = building.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work}: fits if filled (1 value): `general_rule.work` = building
- {purpose}: fits if filled (2 values): `demolish.purpose` = own, `general_rule.purpose` = harm

Rows: `p_anger_shimon_tos` (yesh in `tear_anger`, per Tosafot, maskana); `p_coal_shimon` (yesh in `coal_public`, per the Gemara, maskana); `p_dead_shimon_tos` (yesh in `carry_dead`, per Tosafot, maskana); `p_demolish_tos_mishkan` (ein in `demolish`, per Tosafot, contested) [where work is demolishing]; `p_gen_shimon` (yesh in `general_rule`, per the Gemara, maskana); `p_pit_shimon_tos` (yesh in `pit_earth`, per Tosafot, maskana); `p_sick_shimon` (yesh in `lamp_sick`, per the Gemara, maskana) [where question is liable]; `p_spare_shimon` (yesh in `lamp_spare`, per the Gemara, maskana); `p_tflesh_shimon` (yesh in `thorn_flesh`, per the Gemara, maskana); `p_trap_shimon_tos` (yesh in `trap_no_need`, per Tosafot, maskana).

Sources: Tosafot on Shabbat 93b:7:2; Shabbat 42a:2; Tosafot on Shabbat 31b:6:1; Chagigah 10a:15; Shabbat 30a:2; Shabbat 31b:6; Sanhedrin 85a:1; Sanhedrin 84b:19; Tosafot on Shabbat 107a:5:3.

### Ramban (R. Moshe b. Nachman), as Rashba (R. Shlomo b. Aderet) reads it, taking the alternative `p_dignity_ramban_rashba`

Frame `ramban/rashba #p_dignity_ramban_rashba`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `question`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {purpose}: fits if filled (1 value): `general_rule.purpose` = harm
- {work}: fits if filled (1 value): `general_rule.work` = building *(degenerate)*
- {stake}: fits if filled (2 values): `general_rule.stake` = holy, `kill_harmful.stake` = holy

Rows: `p_dignity_ramban_rashba` (ein in `dead_dignity`, per Rashba (R. Shlomo b. Aderet), contested) [where question is outright]; `p_gen_milchemet` (yesh in `general_rule`, per own words, maskana); `p_kill_ramban` (yesh in `kill_harmful`, per own words, maskana) [plain-text condition, not read: 'only by treading on it as he walks, as if he did not mean to; the five may be killed outright'].

Sources: Rashba on Shabbat 94b:2; Chiddushei Ramban on Shabbat 94b:1; Milchemet Hashem on Shabbat 45b:1; Chiddushei Ramban on Shabbat 121b:3.

### Ran (R. Nissim of Gerona), plain reading

Frame `ran/plain`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `question`, `stake`.
Under those features: fits if filled: `kill_harmful.stake` = holy.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {stake}: fits if filled (2 values): `general_rule.stake` = holy, `kill_harmful.stake` = holy
- {purpose}: fits if filled (1 value): `general_rule.purpose` = harm
- {work}: fits if filled (1 value): `general_rule.work` = building *(degenerate)*

Rows: `p_dignity_ran` (ein in `dead_dignity`, per own words, maskana) [where question is outright]; `p_fire_ran` (ein in `house_fire`, per own words, maskana) [where stake is money]; `p_gen_ran` (yesh in `general_rule`, per own words, maskana); `p_kill_ran` (yesh in `kill_harmful`, per own words, maskana) [plain-text condition, not read: 'only by treading on it as he walks, as if he did not mean to; the five may be killed outright'].

Sources: Ran on Shabbat 35b:19; Ran on Shabbat 61a:5; Ran on Shabbat 35b:20; Ran on Shabbat 45b:15.

### Tosafot, plain reading

Frame `tosafot/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `work`.
Under those features: fits if filled: `general_rule.work` = building.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {work}: fits if filled (1 value): `general_rule.work` = building *(degenerate)*
- {stake}: fits if filled (1 value): `general_rule.stake` = dignity *(degenerate)*
- {question, purpose}: fits if filled (1 value): `general_rule.purpose` = harm *(degenerate)*
- {question, spoils}: fits if filled (1 value): `outside_shabbat.spoils` = spoils *(degenerate)*
- {purpose, spoils}: fits if filled (2 values): `general_rule.purpose` = harm, `outside_shabbat.spoils` = improves *(degenerate)*

Rows: `p_fest_tosafot` (yesh in `pit_festival`, per own words, maskana) [plain-text condition, not read: 'for the joy of the festival; otherwise the Sages forbid it']; `p_gen_tosafot` (yesh in `general_rule`, per own words, maskana); `p_outside_tosafot` (ein in `outside_shabbat`, per own words, maskana) [where work is not_shabbat].

Sources: Tosafot on Beitzah 8a:2:1; Tosafot on Shabbat 3a:2:2; Tosafot on Zevachim 92a:1:1; Tosafot on Shabbat 42a:2:1.

### Tur (R. Yaakov b. Asher), as Beit Yosef (R. Yosef Karo) reads it

Frame `tur/beit_yosef`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `question`, `purpose`, `stake`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {purpose}: fits as recorded
- {stake}: fits as recorded *(degenerate)*
- {spoils}: fits if filled (3 values): `coal_public.spoils` = spoils, `lamp_sick.spoils` = spoils, `lamp_spare.spoils` = spoils

Rows: `p_coal_tur` (yesh in `coal_public`, per Beit Yosef (R. Yosef Karo), maskana) [where stake is many]; `p_sick_tur` (yesh in `lamp_sick`, per Beit Yosef (R. Yosef Karo), maskana) [where question is liable]; `p_spare_tur` (yesh in `lamp_spare`, per Beit Yosef (R. Yosef Karo), maskana); `p_wick_tur` (ein in `wick_singe`, per Beit Yosef (R. Yosef Karo), maskana) [where purpose is own].

Sources: Beit Yosef, Orach Chayim 334:33:1; Beit Yosef, Orach Chayim 278:1:1; Beit Yosef, Orach Chayim 278:2:1.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `general_rule.purpose` | harm | 13 | `mishnah_berurah/plain`, `r_shimon/meiri`, `r_shimon/r_chananel`, `r_shimon/r_eliezer_metz`, `r_shimon/r_ilaa`, `r_shimon/r_yochanan_achuha`, `r_shimon/ramban`, `r_shimon/rashba`, `r_shimon/rav_hai`, `r_shimon/rav_hamnuna`, `r_shimon/rava`, `r_shimon/ri #p_tdead_shimon_ri`, `ramban/rashba #p_dignity_ramban_rashba` |
| `general_rule.work` | building | 3 | `r_shimon/baal_hamaor`, `r_shimon/tosafot #p_demolish_tos_mishkan`, `tosafot/plain` |
| `tear_dead.purpose` | harm | 2 | `r_shimon/meiri`, `r_shimon/rashba` |
| `general_rule.stake` | holy | 1 | `ran/plain` |
| `kill_harmful.stake` | holy | 1 | `ran/plain` |
| `smelling_dead.purpose` | harm | 1 | `r_shimon/meiri` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_demolish_yesh_omrim` (yesh in `demolish`, per Meiri (R. Menachem HaMeiri), rejected) in `r_shimon/meiri` (tested on the features that reading names: `question`, `purpose`): conflicts with that reading unless unknown values are filled: `demolish.purpose` = harm. Sources: Meiri on Shabbat 73a:5.
- `p_kill_yannai` (yesh in `kill_harmful`, per Ramban (R. Moshe b. Nachman), deflected) [plain-text condition, not read: 'he would kill even a hornet, and all the more a snake or a scorpion'] in `r_yannai/ramban` (the reading names no feature, so tested on the whole schema: `question`, `purpose`, `work`, `stake`, `spoils`): fits with the other rows of that reading. Sources: Milchemet Hashem on Shabbat 45b:1; Shabbat 121b:9.
- `p_tdead_shimon_some` (ein in `tear_dead`, per Rashba (R. Shlomo b. Aderet), rejected) [where purpose is own] in `r_shimon/rashba` (tested on the features that reading names: `question`, `purpose`, `stake`): conflicts with that reading unless unknown values are filled: `general_rule.purpose` = harm. Sources: Rashba on Shabbat 105b:2.
- `p_tflesh_shimon_first` (ein in `thorn_flesh`, per the Gemara, hava_amina) [plain-text condition, not read: 'he may draw blood, and for R. Shimon a man is liable for a wound even when he only spoils'] in `r_shimon/plain` (tested on the features that reading names: `question`): conflicts with that reading whatever the unknown values: `p_tflesh_shimon_first` (ein) against `p_coal_shimon` (yesh). Sources: Shabbat 42a:2; Sanhedrin 84b:18; Sanhedrin 84b:19.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'for a bed taken out to carry the dead on: it is like the pouch of the zav, which R. Shimon exempts': `p_spade_bed_riva`.
- 'for a coal of wood: it glows, so people keep away from it and no harm comes': `p_coal_shmuel_hai`.
- 'for a coal of wood: while it is red everyone keeps away from it, and once it is black it is out': `p_coal_shmuel_chananel`.
- 'for a spade to dig a grave with, or a bed for the dead': `p_spade_grave_others`.
- 'for the five that are named; the Sages forbid the others': `p_kill_shimon_five`.
- 'for the five, whose harm is common; the others may only be trodden on as one walks': `p_kill_five_rashba`.
- 'for the joy of the festival; otherwise the Sages forbid it': `p_fest_tosafot`, `p_fest_taz`.
- 'he fears that the man owes a sin offering, and is not sure': `p_bowl_yohanan`.
- 'he is exempt; that he may do it outright is Shmuel's word, not Rav's': `p_snake_shimon`, `p_abscess_shimon`.
- 'he may draw blood, and for R. Shimon a man is liable for a wound even when he only spoils': `p_tflesh_shimon_first`.
- 'he would kill even a hornet, and all the more a snake or a scorpion': `p_kill_yannai`.
- 'in steps: he covers it with a bowl; if he cannot, he treads on it as he walks; if he cannot do that, he kills it outright': `p_kill_meiri`.
- 'on a festival, to cover the blood (the Penei Moshe: outright, for the joy of the festival)': `p_fest_shammai_ilaa`.
- 'only by treading on it as he walks, and only if he cannot trap it; the five may be killed outright': `p_kill_rashba`.
- 'only by treading on it as he walks, as if he did not mean to': `p_kill_sheshet_ramban`, `p_kill_sa_tread`.
- 'only by treading on it as he walks, as if he did not mean to; the five may be killed outright': `p_kill_ramban`, `p_kill_ran`.
- 'only where the world too has no use for such a creature: what everyone hunts is a full work though this man does not need it': `p_trap_shimon_rid`.
- 'they may not be killed outright': `p_kill_huna`.
- 'unless the new building will be better than the old one was': `p_demolish_tos`.
- 'where harm is feared: for that the Sages did not forbid it': `p_kill_rybl_maor`.
