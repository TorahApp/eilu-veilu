# Logic check for אונס רחמנא פטריה (`ones_patur`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `question`, what the ruling answers (punish: is he punished, or must he bring an offering?; condition: is a condition or undertaking of his held against him?; vow: does his vow or oath bind him?; pay: must he pay?; effect: does the deed take its effect (forbid, acquire, disqualify)?), `field`, area of law (get: a get (גיטין); marriage: betrothal or yibum (קידושין, יבום); money: money (ממון); vow: vows and oaths (נדרים, שבועות); prohibition: prohibitions (איסורים)), `how_common`, how common the compulsion is (common: common (שכיח); middling: neither common nor rare (שכיח ולא שכיח); rare: not common at all (לא שכיח כלל)), `husband`, whose wife was forced (israelite: an Israelite's wife (אשת ישראל); priest: a priest's wife (אשת כהן)).
Rows the text only raises (certainty: possible), left out of every reading: `p_mishna_ill_teaches`, `p_shmuel_ferry`, `p_rava_ferry_open`, `p_mishna_died_plain`, `p_mishna_died_yavam`, `p_rava_died_wanted`, `p_rambam_die`, `p_sa_die`, `p_mishna_maintenance_ashi`, `p_altars_perhaps`, `p_father_captive`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

None.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_baraita_clauses`** (Baraita, Gittin 73a (if I die of this illness); raised by the Gemara; outcome teyuvta): `p_baraita_not_rise` (ein in `get_if_not_rise`, per Ravina, rejected) vs `p_baraita_die` (yesh in `get_if_die_of_illness`, per Rashi, contested) [where how_common is rare]. One end is dropped in the map (`p_baraita_not_rise`). Put back into its reading, `p_baraita_not_rise` fits with the other rows of that reading (the reading names no feature, so tested on the whole schema). Features: the recorded values do not part the ends. The smallest fill found that would: `get_if_die_of_illness.husband` = priest, `get_if_not_rise.husband` = israelite (not recorded; other unrecorded values may also part them). Recorded answer: Ravina to Rav Acha of Difti: since the clauses clash, it was not said in the study hall and is corrupt; follow the reasoning. From the Land of Israel they had sent that there is no get. Sources: Gittin 73a:8; Gittin 73a:12; Gittin 73a:7; Rashi on Gittin 73a:7:1.
- **`l_captive_clash`** (Rema (R. Moshe Isserles); raised by Taz (Turei Zahav, R. David HaLevi Segal); outcome answered): `p_rema_captive` (ein in `get_captive`, per own words, maskana) [where field is get] vs `p_rema_seized` (yesh in `land_river`, per own words, maskana) [where field is money, how_common is rare]. The map records an answer. Features: recorded case values part the two ends on `field`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rema_captive`, {field} fits as recorded. In the whole reading of `p_rema_seized`, {field} fits as recorded. Recorded answer: Captivity is not common, and so is a claim in money; but it is somewhat common, and in a get the enactment reaches everything short of a lion. The Taz himself gives no answer and rejects the gloss. Sources: Turei Zahav on Shulchan Arukh, Even HaEzer 144:5; Shulchan Arukh, Even HaEzer 144:1; Shulchan Arukh, Choshen Mishpat 176:48.
- **`l_father_kashya`** (Shmuel's father; raised by Rav; outcome answered): `p_father_wife` (ein in `forced_wife`, per own words, maskana) [plain-text condition, not read: 'Unless witnesses say that she cried out from beginning to end: that is the compulsion the Torah permits (51b:11).'] vs `p_father_captive` (yesh in `captive_wife`, per the Gemara, maskana) *(possible)*. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `captive_wife.how_common` = middling, `forced_wife.how_common` = common (not recorded; other unrecorded values may also part them). Recorded answer: With a captive they were lenient. The Gemara says it for him. This result rests on a row the text only raises (possible). Sources: Ketubot 51b:9; Ketubot 51b:10; Ketubot 51b:8; Ketubot 51b:11.
- **`l_meir_kashya`** (R. Meir; raised by the Gemara; outcome teyuvta): `p_meir_melted` (ein in `pitcher_melted`, per Rabba, rejected) vs `p_meir_wind` (split in `jugs_in_wind`, per the Gemara, maskana) [yesh where how_common is rare; ein where how_common is common]. One end is dropped in the map (`p_meir_melted`). Put back into its reading, `p_meir_melted` conflicts with that reading unless unknown values are filled (tested on the features that reading names). Features: the recorded values do not part the ends. The smallest fill found that would: `pitcher_melted.how_common` = common (not recorded; other unrecorded values may also part them). Recorded answer: Rabba's reading is dropped. Abaye explains the dispute another way: whether one who stumbles is negligent. Sources: Bava Kamma 28b:18; Bava Kamma 28b:19; Bava Kamma 28b:17; Bava Kamma 29a:2.
- **`l_rambam_man_sin`** (Rambam (Mishneh Torah); raised by Kesef Mishneh (R. Yosef Karo); outcome answered): `p_rambam_man` (ein in `forced_man`, per own words, maskana) [plain-text condition, not read: 'For the man in a forbidden union, since the act needs his will.'] vs `p_rambam_sin` (yesh in `forced_sin`, per own words, maskana) [where question is punish]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `forced_man.how_common` = common, `forced_sin.how_common` = middling (not recorded; other unrecorded values may also part them). Recorded answer: He offers the answer as possible ('ואפשר לומר'): an act of the hands can be done against one's will, but arousal cannot, so Rava says that compulsion does not apply to it at all. He then draws a consequence and leaves that needing study ('וצ"ע'): a man already aroused for his wife who was forced to come upon a forbidden woman is exempt, and one who was forced to become aroused is liable. Sources: Kessef Mishneh on Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 20:3:1; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 20:3; Mishneh Torah, Forbidden Intercourse 1:9; Mishneh Torah, Foundations of the Torah 5:4; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 20:2.
- **`l_rava_court_died`** (Rava; raised by the Gemara; outcome answered): `p_rava_court` (yesh in `court_rights`, per own words, maskana) vs `p_rava_died` (ein in `get_died`, per the Gemara, deflected). One end is dropped in the map (`p_rava_died`). Put back into its reading, `p_rava_died` conflicts with that reading unless unknown values are filled (tested on the features that reading names). Features: recorded case values part the two ends on `field`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rava_court`, {field} does not fit. In the whole reading of `p_rava_died`, {field} does not fit. Recorded answer: Had he known that he would die, he would have given the get at once. Sources: Nedarim 27a:9; Nedarim 27a:7; Ketubot 3a:9.
- **`l_rava_court_ferry`** (Rava; raised by the Gemara; outcome answered): `p_rava_court` (yesh in `court_rights`, per own words, maskana) vs `p_rava_ferry_open` (ein in `get_ferry`, per the Gemara, maskana) *(possible)* [plain-text condition, not read: 'Of a compulsion that is open to view (דמיגליא).']. The map records an answer. Features: recorded case values part the two ends on `field`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rava_court`, {field} does not fit. In the whole reading of `p_rava_ferry_open`, {field} does not fit. Recorded answer: A compulsion open to view is different. The Ran: it is common and he should have stipulated. The Gemara could also have answered that there is no compulsion in a get because of the enactment, but it answers the questioner on his own assumption (27b:3:1). This result rests on a row the text only raises (possible). Sources: Nedarim 27b:2; Nedarim 27a:7; Nedarim 27b:3.
- **`l_ri_rare`** (Rava; raised by Ri (R. Yitzchak of Dampierre); outcome answered): `p_rava_ill` (ein in `get_fell_ill`, per the Gemara, contested) [where field is get] vs `p_rava_lion` (yesh in `get_if_not_rise`, per Tosafot, maskana) [where how_common is rare]. The map records an answer. Features: recorded case values part the two ends on `how_common`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rava_ill`, {how_common} fits if unknown values are filled. In the whole reading of `p_rava_lion`, {how_common} fits if unknown values are filled. Recorded answer: Three kinds: what is not common at all voids the get in both versions, since it gives no cause for the enactment; what is common never does; the versions differ only on what lies between. Sources: Tosafot on Ketubot 3a:5:1; Ketubot 2b:5; Ketubot 2b:14; Ketubot 3a:1; Ketubot 3a:3; Tosafot on Gittin 73a:12:1.
- **`l_sa_rare`** (Shulchan Arukh (R. Yosef Karo); raised by Beit Shmuel (R. Shmuel b. Uri Shraga Phoebus); outcome open): `p_sa_lion` (safek in `get_if_not_rise`, per Beit Shmuel (R. Shmuel b. Uri Shraga Phoebus), maskana) vs `p_sa_rare` (yesh in `get_rare_by_date`, per own words, maskana) [where how_common is rare]. The map records it as left standing (teyuvta, open or teiku). Features: the recorded values do not part the ends. The smallest fill found that would: `get_if_not_rise.husband` = israelite, `get_rare_by_date.husband` = priest (not recorded; other unrecorded values may also part them). Recorded answer: He leaves it as needing study. Sources: Beit Shmuel 145:10; Shulchan Arukh, Even HaEzer 145:6; Shulchan Arukh, Even HaEzer 144:1.
- **`l_sa_river_taz`** (Shulchan Arukh (R. Yosef Karo); raised by Taz (Turei Zahav, R. David HaLevi Segal); outcome answered): `p_sa_ferry` (ein in `get_ferry`, per own words, maskana) [where field is get, how_common is common/middling] vs `p_sa_river` (yesh in `land_river`, per own words, maskana) [where how_common is rare]. The map records an answer. Features: recorded case values part the two ends on `field`, `how_common`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_sa_ferry`, {field, how_common} (tested together) fits if unknown values are filled. In the whole reading of `p_sa_river`, {field, how_common} (tested together) fits if unknown values are filled. Recorded answer: Here it happens from time to time; there it is not common at all, as Rashi says: the king ordered the river turned. Sources: Turei Zahav on Shulchan Arukh, Even HaEzer 144:4; Shulchan Arukh, Even HaEzer 144:1; Shulchan Arukh, Choshen Mishpat 225:3; Shulchan Arukh, Choshen Mishpat 225:4.
- **`l_second_died`** (Rava; raised by the Gemara; outcome answered): `p_rava_ill_second` (yesh in `get_fell_ill`, per the Gemara, contested) [where field is get] vs `p_rava_died` (ein in `get_died`, per the Gemara, deflected). One end is dropped in the map (`p_rava_died`). Put back into its reading, `p_rava_died` conflicts with that reading unless unknown values are filled (tested on the features that reading names). Features: the recorded values do not part the ends. The smallest fill found that would: `get_died.husband` = priest, `get_fell_ill.husband` = israelite (not recorded; other unrecorded values may also part them). Recorded answer: Only death: he does not want her to fall to a yavam. Sources: Ketubot 3a:9; Ketubot 3a:5; Nedarim 27a:9.
- **`l_second_ferry`** (Rava; raised by the Gemara; outcome answered): `p_rava_ill_second` (yesh in `get_fell_ill`, per the Gemara, contested) [where field is get] vs `p_rava_ferry` (ein in `get_ferry`, per the Gemara, maskana) [where how_common is common]. The map records an answer. Features: recorded case values part the two ends on `how_common`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rava_ill_second`, {how_common} fits if unknown values are filled. In the whole reading of `p_rava_ferry`, {how_common} fits if unknown values are filled. Recorded answer: A common compulsion is different: he should have stipulated for it, and it is he who caused his own loss. Sources: Ketubot 3a:10; Ketubot 3a:5; Ketubot 3a:11.

## 3. Readings with clashing rows

29 readings with rows whose stances clash; 44 hold one stance throughout (or have one row).

### The Sages, Bava Kamma 28b-29a, plain reading

Frame `chachamim_bk_29a/plain`. 1 row counts, 1 clashing pair. Features named in its rows' conditions: `how_common`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {how_common}: fits as recorded

Rows: `p_sages_wind` (split in `jugs_in_wind`, per the Gemara, maskana) [yesh where how_common is rare; ein where how_common is common].

Sources: Bava Kamma 29a:2; Bava Kamma 28b:19.

### The Sages, Bava Kamma 28b-29a, as R. Yochanan reads it

Frame `chachamim_bk_29a/r_yochanan`. 2 rows count, 2 clashing pairs. Features named in its rows' conditions: `how_common`.
Under those features: fits if filled: `pitcher_fall.how_common` = middling.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {how_common}: fits if filled (1 value): `pitcher_fall.how_common` = middling

Rows: `p_sages_fall` (yesh in `pitcher_fall`, per R. Yochanan, maskana); `p_sages_wind` (split in `jugs_in_wind`, per the Gemara, maskana) [yesh where how_common is rare; ein where how_common is common].

Sources: Bava Kamma 31a:5; Bava Kamma 29a:4; Bava Kamma 29a:2; Bava Kamma 28b:19.

### R. Meir, plain reading

Frame `r_meir/plain`. 1 row counts, 1 clashing pair. Features named in its rows' conditions: `how_common`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {how_common}: fits as recorded

Rows: `p_meir_wind` (split in `jugs_in_wind`, per the Gemara, maskana) [yesh where how_common is rare; ein where how_common is common].

Sources: Bava Kamma 29a:2; Bava Kamma 28b:19.

### R. Meir, as Abaye reads it

Frame `r_meir/abaye`. 1 row counts, 1 clashing pair. Features named in its rows' conditions: `how_common`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {how_common}: fits as recorded

Rows: `p_meir_wind` (split in `jugs_in_wind`, per the Gemara, maskana) [yesh where how_common is rare; ein where how_common is common].

Sources: Bava Kamma 29a:2; Bava Kamma 28b:19.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 18 rows count, 65 clashing pairs. Features named in its rows' conditions: `question`, `field`, `how_common`, `husband`.
Under those features: fits if filled: `forced_man.how_common` = middling, `forced_sin.how_common` = common, `stadium_ox.husband` = israelite, `worshipped_animal.husband` = priest.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {how_common}: fits if filled (12 values): `captive_wife.how_common` = rare, `court_rights.how_common` = rare, `forced_man.how_common` = common, `forced_sin.how_common` = rare, `forced_wife.how_common` = rare, `oath_mistaken.how_common` = rare, `oath_prevented.how_common` = rare, `pitcher_fall.how_common` = rare, `priests_wife.how_common` = common, `stadium_ox.how_common` = rare, `vow_extorted.how_common` = rare, `worshipped_animal.how_common` = common
- {husband}: fits if filled (12 values): `court_rights.husband` = israelite, `forced_man.husband` = priest, `forced_sin.husband` = israelite, `get_fell_ill.husband` = priest, `get_ferry.husband` = priest, `land_river.husband` = israelite, `oath_mistaken.husband` = israelite, `oath_prevented.husband` = israelite, `pitcher_fall.husband` = israelite, `stadium_ox.husband` = israelite, `vow_extorted.husband` = israelite, `worshipped_animal.husband` = priest

Rows: `p_rambam_animal` (ein in `worshipped_animal`, per own words, maskana) [plain-text condition, not read: 'For the altar.']; `p_rambam_captive` (yesh in `captive_wife`, per own words, maskana) [plain-text condition, not read: 'If they were let go and went to the robbers of themselves, they are forbidden.']; `p_rambam_court` (yesh in `court_rights`, per own words, maskana); `p_rambam_extorted` (yesh in `vow_extorted`, per own words, maskana); `p_rambam_fall` (yesh in `pitcher_fall`, per own words, maskana); `p_rambam_ferry` (ein in `get_ferry`, per own words, maskana) [where field is get]; `p_rambam_ill` (ein in `get_fell_ill`, per own words, maskana) [where field is get]; `p_rambam_man` (ein in `forced_man`, per own words, maskana) [plain-text condition, not read: 'For the man in a forbidden union, since the act needs his will.']; `p_rambam_oath` (yesh in `oath_mistaken`, per own words, maskana); `p_rambam_oath_bread` (yesh in `oath_mistaken`, per own words, maskana); `p_rambam_oath_testimony` (yesh in `oath_mistaken`, per own words, maskana); `p_rambam_offering` (yesh in `forced_sin`, per own words, maskana); `p_rambam_ox` (yesh in `stadium_ox`, per own words, maskana); `p_rambam_prevented` (yesh in `oath_prevented`, per own words, maskana); `p_rambam_priest` (ein in `priests_wife`, per own words, maskana) [where husband is priest]; `p_rambam_river` (yesh in `land_river`, per own words, maskana) [where how_common is rare]; `p_rambam_sin` (yesh in `forced_sin`, per own words, maskana) [where question is punish]; `p_rambam_wife` (yesh in `forced_wife`, per own words, maskana) [where husband is israelite].

Sources: Mishneh Torah, Things Forbidden on the Altar 4:6; Mishneh Torah, Marriage 24:20; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 7:10; Mishneh Torah, Sales 11:13; Mishneh Torah, Sales 11:14; Mishneh Torah, Oaths 3:1; Mishneh Torah, Vows 4:1; Mishneh Torah, Vows 4:2; Mishneh Torah, Damages to Property 13:7; Mishneh Torah, Divorce 9:8; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 20:3; Mishneh Torah, Forbidden Intercourse 1:9; Mishneh Torah, Oaths 1:10; Mishneh Torah, Oaths 3:9; Mishneh Torah, Oaths 3:10; Mishneh Torah, Oaths 1:13; Mishneh Torah, Offerings for Unintentional Transgressions 10:8; Kessef Mishneh on Mishneh Torah, Offerings for Unintentional Transgressions 10:8:1; Mishneh Torah, Forbidden Intercourse 1:18; Mishneh Torah, Things Forbidden on the Altar 4:3; Mishneh Torah, Marriage 24:21; Mishneh Torah, Forbidden Intercourse 18:6; Mishneh Torah, Sales 19:5; Mishneh Torah, Sales 19:6; Mishneh Torah, Sales 19:7; Mishneh Torah, Foundations of the Torah 5:4; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 20:2; Mishneh Torah, Marriage 24:19.

### Rambam (Mishneh Torah), as Maggid Mishneh (R. Vidal of Tolosa) reads it

Frame `rambam/maggid_mishneh`. 19 rows count, 70 clashing pairs. Features named in its rows' conditions: `question`, `field`, `how_common`, `husband`.
Under those features: fits if filled: `forced_man.how_common` = middling, `forced_sin.how_common` = common, `stadium_ox.husband` = israelite, `worshipped_animal.husband` = priest.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {field, how_common}: fits if filled (7 values): `captive_wife.how_common` = common, `forced_man.how_common` = middling, `forced_sin.how_common` = common, `forced_wife.how_common` = common, `priests_wife.how_common` = middling, `stadium_ox.how_common` = common, `worshipped_animal.how_common` = middling
- {question, how_common}: fits if filled (9 values): `captive_wife.how_common` = middling, `court_rights.how_common` = rare, `forced_man.how_common` = middling, `forced_sin.how_common` = common, `forced_wife.how_common` = middling, `oath_mistaken.how_common` = common, `priests_wife.how_common` = common, `stadium_ox.how_common` = middling, `worshipped_animal.how_common` = common
- {husband}: fits if filled (13 values): `court_rights.husband` = israelite, `forced_man.husband` = priest, `forced_sin.husband` = israelite, `get_fell_ill.husband` = priest, `get_ferry.husband` = priest, `groom_maintenance.husband` = israelite, `land_river.husband` = israelite, `oath_mistaken.husband` = israelite, `oath_prevented.husband` = israelite, `pitcher_fall.husband` = israelite, `stadium_ox.husband` = israelite, `vow_extorted.husband` = israelite, `worshipped_animal.husband` = priest

Rows: `p_rambam_animal` (ein in `worshipped_animal`, per own words, maskana) [plain-text condition, not read: 'For the altar.']; `p_rambam_captive` (yesh in `captive_wife`, per own words, maskana) [plain-text condition, not read: 'If they were let go and went to the robbers of themselves, they are forbidden.']; `p_rambam_court` (yesh in `court_rights`, per own words, maskana); `p_rambam_extorted` (yesh in `vow_extorted`, per own words, maskana); `p_rambam_fall` (yesh in `pitcher_fall`, per own words, maskana); `p_rambam_ferry` (ein in `get_ferry`, per own words, maskana) [where field is get]; `p_rambam_ill` (ein in `get_fell_ill`, per own words, maskana) [where field is get]; `p_rambam_maintenance` (yesh in `groom_maintenance`, per Maggid Mishneh (R. Vidal of Tolosa), maskana); `p_rambam_man` (ein in `forced_man`, per own words, maskana) [plain-text condition, not read: 'For the man in a forbidden union, since the act needs his will.']; `p_rambam_oath` (yesh in `oath_mistaken`, per own words, maskana); `p_rambam_oath_bread` (yesh in `oath_mistaken`, per own words, maskana); `p_rambam_oath_testimony` (yesh in `oath_mistaken`, per own words, maskana); `p_rambam_offering` (yesh in `forced_sin`, per own words, maskana); `p_rambam_ox` (yesh in `stadium_ox`, per own words, maskana); `p_rambam_prevented` (yesh in `oath_prevented`, per own words, maskana); `p_rambam_priest` (ein in `priests_wife`, per own words, maskana) [where husband is priest]; `p_rambam_river` (yesh in `land_river`, per own words, maskana) [where how_common is rare]; `p_rambam_sin` (yesh in `forced_sin`, per own words, maskana) [where question is punish]; `p_rambam_wife` (yesh in `forced_wife`, per own words, maskana) [where husband is israelite].

Sources: Mishneh Torah, Things Forbidden on the Altar 4:6; Mishneh Torah, Marriage 24:20; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 7:10; Mishneh Torah, Sales 11:13; Mishneh Torah, Sales 11:14; Mishneh Torah, Oaths 3:1; Mishneh Torah, Vows 4:1; Mishneh Torah, Vows 4:2; Mishneh Torah, Damages to Property 13:7; Mishneh Torah, Divorce 9:8; Mishneh Torah, Marriage 10:19; Maggid Mishneh on Mishneh Torah, Marriage 10:19:3; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 20:3; Mishneh Torah, Forbidden Intercourse 1:9; Mishneh Torah, Oaths 1:10; Mishneh Torah, Oaths 3:9; Mishneh Torah, Oaths 3:10; Mishneh Torah, Oaths 1:13; Mishneh Torah, Offerings for Unintentional Transgressions 10:8; Kessef Mishneh on Mishneh Torah, Offerings for Unintentional Transgressions 10:8:1; Mishneh Torah, Forbidden Intercourse 1:18; Mishneh Torah, Things Forbidden on the Altar 4:3; Mishneh Torah, Marriage 24:21; Mishneh Torah, Forbidden Intercourse 18:6; Mishneh Torah, Sales 19:5; Mishneh Torah, Sales 19:6; Mishneh Torah, Sales 19:7; Mishneh Torah, Foundations of the Torah 5:4; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 20:2; Mishneh Torah, Marriage 24:19.

### Rambam (Mishneh Torah), as Ran (R. Nissim of Gerona) reads it

Frame `rambam/ran`. 19 rows count, 83 clashing pairs. Features named in its rows' conditions: `question`, `field`, `how_common`, `husband`.
Under those features: fits if filled: `forced_man.how_common` = middling, `forced_sin.how_common` = common, `stadium_ox.husband` = israelite, `worshipped_animal.husband` = priest.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {field, how_common}: fits if filled (7 values): `captive_wife.how_common` = common, `forced_man.how_common` = middling, `forced_sin.how_common` = common, `forced_wife.how_common` = common, `priests_wife.how_common` = middling, `stadium_ox.how_common` = common, `worshipped_animal.how_common` = middling
- {field, husband}: fits if filled (7 values): `forced_man.husband` = priest, `forced_sin.husband` = israelite, `get_fell_ill.husband` = priest, `get_ferry.husband` = priest, `get_if_not_rise.husband` = israelite, `stadium_ox.husband` = israelite, `worshipped_animal.husband` = priest
- {how_common, husband}: fits if filled (16 values): `court_rights.husband` = israelite, `forced_man.how_common` = common, `forced_man.husband` = priest, `forced_sin.husband` = israelite, `get_fell_ill.husband` = priest, `get_ferry.husband` = priest, `get_if_not_rise.husband` = priest, `land_river.husband` = israelite, `oath_mistaken.husband` = israelite, `oath_prevented.husband` = israelite, `pitcher_fall.husband` = israelite, `priests_wife.how_common` = common, `stadium_ox.husband` = israelite, `vow_extorted.husband` = israelite, `worshipped_animal.how_common` = common, `worshipped_animal.husband` = priest

Rows: `p_rambam_animal` (ein in `worshipped_animal`, per own words, maskana) [plain-text condition, not read: 'For the altar.']; `p_rambam_captive` (yesh in `captive_wife`, per own words, maskana) [plain-text condition, not read: 'If they were let go and went to the robbers of themselves, they are forbidden.']; `p_rambam_court` (yesh in `court_rights`, per own words, maskana); `p_rambam_extorted` (yesh in `vow_extorted`, per own words, maskana); `p_rambam_fall` (yesh in `pitcher_fall`, per own words, maskana); `p_rambam_ferry` (ein in `get_ferry`, per own words, maskana) [where field is get]; `p_rambam_ill` (ein in `get_fell_ill`, per own words, maskana) [where field is get]; `p_rambam_lion` (safek in `get_if_not_rise`, per Ran (R. Nissim of Gerona), maskana); `p_rambam_man` (ein in `forced_man`, per own words, maskana) [plain-text condition, not read: 'For the man in a forbidden union, since the act needs his will.']; `p_rambam_oath` (yesh in `oath_mistaken`, per own words, maskana); `p_rambam_oath_bread` (yesh in `oath_mistaken`, per own words, maskana); `p_rambam_oath_testimony` (yesh in `oath_mistaken`, per own words, maskana); `p_rambam_offering` (yesh in `forced_sin`, per own words, maskana); `p_rambam_ox` (yesh in `stadium_ox`, per own words, maskana); `p_rambam_prevented` (yesh in `oath_prevented`, per own words, maskana); `p_rambam_priest` (ein in `priests_wife`, per own words, maskana) [where husband is priest]; `p_rambam_river` (yesh in `land_river`, per own words, maskana) [where how_common is rare]; `p_rambam_sin` (yesh in `forced_sin`, per own words, maskana) [where question is punish]; `p_rambam_wife` (yesh in `forced_wife`, per own words, maskana) [where husband is israelite].

Sources: Mishneh Torah, Things Forbidden on the Altar 4:6; Mishneh Torah, Marriage 24:20; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 7:10; Mishneh Torah, Sales 11:13; Mishneh Torah, Sales 11:14; Mishneh Torah, Oaths 3:1; Mishneh Torah, Vows 4:1; Mishneh Torah, Vows 4:2; Mishneh Torah, Damages to Property 13:7; Mishneh Torah, Divorce 9:8; Mishneh Torah, Divorce 9:18; Ran on Gittin 35a:5; Maggid Mishneh on Mishneh Torah, Divorce 9:17:1; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 20:3; Mishneh Torah, Forbidden Intercourse 1:9; Mishneh Torah, Oaths 1:10; Mishneh Torah, Oaths 3:9; Mishneh Torah, Oaths 3:10; Mishneh Torah, Oaths 1:13; Mishneh Torah, Offerings for Unintentional Transgressions 10:8; Kessef Mishneh on Mishneh Torah, Offerings for Unintentional Transgressions 10:8:1; Mishneh Torah, Forbidden Intercourse 1:18; Mishneh Torah, Things Forbidden on the Altar 4:3; Mishneh Torah, Marriage 24:21; Mishneh Torah, Forbidden Intercourse 18:6; Mishneh Torah, Sales 19:5; Mishneh Torah, Sales 19:6; Mishneh Torah, Sales 19:7; Mishneh Torah, Foundations of the Torah 5:4; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 20:2; Mishneh Torah, Marriage 24:19.

### Ran (R. Nissim of Gerona), plain reading

Frame `ran/plain`. 8 rows count, 16 clashing pairs. Features named in its rows' conditions: `field`, `how_common`.
Under those features: fits if filled: `get_appease.how_common` = common.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {how_common}: fits if filled (4 values): `betrothal_condition.how_common` = common, `court_rights.how_common` = rare, `get_appease.how_common` = common, `vow_meal.how_common` = rare
- {husband}: fits if filled (8 values): `betrothal_condition.husband` = israelite, `court_rights.husband` = priest, `get_appease.husband` = israelite, `get_fell_ill.husband` = israelite, `get_ferry.husband` = israelite, `get_rare_by_date.husband` = priest, `land_river.husband` = priest, `vow_meal.husband` = priest

Rows: `p_ran_appease` (ein in `get_appease`, per own words, maskana) [where field is get]; `p_ran_betrothal` (ein in `betrothal_condition`, per own words, maskana) [where field is marriage]; `p_ran_court` (yesh in `court_rights`, per own words, maskana); `p_ran_ferry` (ein in `get_ferry`, per own words, maskana) [where how_common is common]; `p_ran_ill` (ein in `get_fell_ill`, per own words, maskana) [where field is get, how_common is common/middling]; `p_ran_rare` (yesh in `get_rare_by_date`, per own words, maskana) [where how_common is rare]; `p_ran_river` (yesh in `land_river`, per own words, maskana) [where how_common is rare]; `p_ran_vow` (yesh in `vow_meal`, per own words, maskana).

Sources: Ran on Gittin 15a:24; Ran on Kiddushin 25a:8; Ran on Nedarim 27b:8:1; Ran on Gittin 15b:4; Ran on Gittin 35a:5; Ran on Nedarim 27a:5:2.

### Rashba (R. Shlomo b. Aderet), plain reading

Frame `rashba/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `field`, `how_common`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {field, how_common}: fits as recorded *(degenerate)*
- {question, how_common}: fits as recorded *(degenerate)*
- {husband}: fits if filled (3 values): `get_fell_ill.husband` = israelite, `get_rare_by_date.husband` = priest, `groom_maintenance.husband` = priest

Rows: `p_rashba_ill` (ein in `get_fell_ill`, per own words, maskana) [where field is get, how_common is common/middling]; `p_rashba_maintenance` (yesh in `groom_maintenance`, per own words, maskana) [where field is money]; `p_rashba_rare` (yesh in `get_rare_by_date`, per own words, maskana) [where how_common is rare].

Sources: Rashba on Ketubot 3a:2; Rashba on Ketubot 2b:7; Rashba on Ketubot 2b:4.

### Rav Yosef, as Rashi reads it, taking the alternative `p_yosef_appease_get`

Frame `rav_yosef/rashi #p_yosef_appease_get`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `field`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {field}: fits as recorded
- {question}: fits as recorded
- {how_common}: fits if filled (1 value): `get_appease.how_common` = common
- {husband}: fits if filled (2 values): `get_appease.husband` = priest, `groom_maintenance.husband` = israelite

Rows: `p_yosef_appease_get` (ein in `get_appease`, per the Gemara, contested) [where field is get]; `p_yosef_maintenance` (yesh in `groom_maintenance`, per Rashi, maskana).

Sources: Gittin 30a:3; Gittin 30a:5; Rashi on Ketubot 2a:7:1; Ketubot 2a:7.

### Rava, plain reading, taking the alternative `p_rava_ill`

Frame `rava/plain #p_rava_ill`. 7 rows count, 12 clashing pairs. Features named in its rows' conditions: `field`, `how_common`, `husband`.
Under those features: fits if filled: `forced_man.husband` = priest.
Plain-text splits it cannot place: `p_rava_animal`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {how_common}: fits if filled (4 values): `court_rights.how_common` = rare, `forced_man.how_common` = common, `forced_wife.how_common` = rare, `priests_wife.how_common` = common
- {husband}: fits if filled (5 values): `court_rights.husband` = israelite, `forced_man.husband` = priest, `get_fell_ill.husband` = priest, `get_ferry.husband` = priest, `land_river.husband` = israelite

Rows: `p_rava_court` (yesh in `court_rights`, per own words, maskana); `p_rava_ferry` (ein in `get_ferry`, per the Gemara, maskana) [where how_common is common]; `p_rava_ill` (ein in `get_fell_ill`, per the Gemara, contested) [where field is get]; `p_rava_man` (ein in `forced_man`, per own words, maskana) [plain-text condition, not read: 'For the man in a forbidden union, since the act needs his will.']; `p_rava_priest` (ein in `priests_wife`, per own words, maskana) [where husband is priest]; `p_rava_river` (yesh in `land_river`, per own words, maskana) [where how_common is rare]; `p_rava_wife` (yesh in `forced_wife`, per own words, maskana).

Sources: Nedarim 27a:7; Ketubot 3a:11; Ketubot 2b:5; Ketubot 2b:14; Ketubot 3a:1; Ketubot 3a:3; Yevamot 53b:12; Yevamot 56b:6; Gittin 73a:12; Gittin 73a:18; Ketubot 51b:12.

### Rava, plain reading, taking the alternative `p_rava_ill_second`

Frame `rava/plain #p_rava_ill_second`. 7 rows count, 12 clashing pairs. Features named in its rows' conditions: `field`, `how_common`, `husband`.
Under those features: fits if filled: `forced_man.husband` = priest.
Plain-text splits it cannot place: `p_rava_animal`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {how_common}: fits if filled (4 values): `court_rights.how_common` = middling, `forced_man.how_common` = common, `forced_wife.how_common` = middling, `priests_wife.how_common` = common
- {husband}: fits if filled (5 values): `court_rights.husband` = israelite, `forced_man.husband` = priest, `get_fell_ill.husband` = israelite, `get_ferry.husband` = priest, `land_river.husband` = israelite

Rows: `p_rava_court` (yesh in `court_rights`, per own words, maskana); `p_rava_ferry` (ein in `get_ferry`, per the Gemara, maskana) [where how_common is common]; `p_rava_ill_second` (yesh in `get_fell_ill`, per the Gemara, contested) [where field is get]; `p_rava_man` (ein in `forced_man`, per own words, maskana) [plain-text condition, not read: 'For the man in a forbidden union, since the act needs his will.']; `p_rava_priest` (ein in `priests_wife`, per own words, maskana) [where husband is priest]; `p_rava_river` (yesh in `land_river`, per own words, maskana) [where how_common is rare]; `p_rava_wife` (yesh in `forced_wife`, per own words, maskana).

Sources: Nedarim 27a:7; Ketubot 3a:11; Ketubot 3a:5; Yevamot 53b:12; Yevamot 56b:6; Gittin 73a:12; Gittin 73a:18; Ketubot 51b:12.

### Rava, as Rashba (R. Shlomo b. Aderet) reads it, taking the alternative `p_rava_ill`

Frame `rava/rashba #p_rava_ill`. 7 rows count, 12 clashing pairs. Features named in its rows' conditions: `field`, `how_common`, `husband`.
Under those features: fits if filled: `forced_man.husband` = priest.
Plain-text splits it cannot place: `p_rava_animal`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {how_common}: fits if filled (4 values): `court_rights.how_common` = rare, `forced_man.how_common` = common, `forced_wife.how_common` = rare, `priests_wife.how_common` = common
- {husband}: fits if filled (5 values): `court_rights.husband` = israelite, `forced_man.husband` = priest, `get_fell_ill.husband` = priest, `get_ferry.husband` = priest, `land_river.husband` = israelite

Rows: `p_rava_court` (yesh in `court_rights`, per own words, maskana); `p_rava_ferry` (ein in `get_ferry`, per the Gemara, maskana) [where how_common is common]; `p_rava_ill` (ein in `get_fell_ill`, per the Gemara, contested) [where field is get]; `p_rava_man` (ein in `forced_man`, per own words, maskana) [plain-text condition, not read: 'For the man in a forbidden union, since the act needs his will.']; `p_rava_priest` (ein in `priests_wife`, per own words, maskana) [where husband is priest]; `p_rava_river` (yesh in `land_river`, per own words, maskana) [where how_common is rare]; `p_rava_wife` (yesh in `forced_wife`, per own words, maskana).

Sources: Nedarim 27a:7; Ketubot 3a:11; Ketubot 2b:5; Ketubot 2b:14; Ketubot 3a:1; Ketubot 3a:3; Yevamot 53b:12; Yevamot 56b:6; Gittin 73a:12; Gittin 73a:18; Ketubot 51b:12.

### Rava, as Rashba (R. Shlomo b. Aderet) reads it, taking the alternative `p_rava_ill_second`

Frame `rava/rashba #p_rava_ill_second`. 7 rows count, 12 clashing pairs. Features named in its rows' conditions: `field`, `how_common`, `husband`.
Under those features: fits if filled: `forced_man.husband` = priest.
Plain-text splits it cannot place: `p_rava_animal`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {how_common}: fits if filled (4 values): `court_rights.how_common` = middling, `forced_man.how_common` = common, `forced_wife.how_common` = middling, `priests_wife.how_common` = common
- {husband}: fits if filled (5 values): `court_rights.husband` = israelite, `forced_man.husband` = priest, `get_fell_ill.husband` = israelite, `get_ferry.husband` = priest, `land_river.husband` = israelite

Rows: `p_rava_court` (yesh in `court_rights`, per own words, maskana); `p_rava_ferry` (ein in `get_ferry`, per the Gemara, maskana) [where how_common is common]; `p_rava_ill_second` (yesh in `get_fell_ill`, per the Gemara, contested) [where field is get]; `p_rava_man` (ein in `forced_man`, per own words, maskana) [plain-text condition, not read: 'For the man in a forbidden union, since the act needs his will.']; `p_rava_priest` (ein in `priests_wife`, per own words, maskana) [where husband is priest]; `p_rava_river` (yesh in `land_river`, per own words, maskana) [where how_common is rare]; `p_rava_wife` (yesh in `forced_wife`, per own words, maskana).

Sources: Nedarim 27a:7; Ketubot 3a:11; Ketubot 3a:5; Yevamot 53b:12; Yevamot 56b:6; Gittin 73a:12; Gittin 73a:18; Ketubot 51b:12.

### Rava, as Ritva (R. Yom Tov b. Avraham) reads it, taking the alternative `p_rava_ill`

Frame `rava/ritva #p_rava_ill`. 8 rows count, 16 clashing pairs. Features named in its rows' conditions: `field`, `how_common`, `husband`.
Under those features: fits if filled: `forced_man.husband` = priest.
Plain-text splits it cannot place: `p_rava_animal`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {field, how_common}: fits if filled (3 values): `forced_man.how_common` = common, `forced_wife.how_common` = middling, `priests_wife.how_common` = common
- {husband}: fits if filled (6 values): `court_rights.husband` = israelite, `forced_man.husband` = priest, `get_fell_ill.husband` = priest, `get_ferry.husband` = priest, `groom_maintenance.husband` = israelite, `land_river.husband` = israelite
- {question, how_common}: fits if filled (3 values): `court_rights.how_common` = rare, `forced_wife.how_common` = common, `priests_wife.how_common` = middling

Rows: `p_rava_court` (yesh in `court_rights`, per own words, maskana); `p_rava_ferry` (ein in `get_ferry`, per the Gemara, maskana) [where how_common is common]; `p_rava_ill` (ein in `get_fell_ill`, per the Gemara, contested) [where field is get]; `p_rava_maintenance` (yesh in `groom_maintenance`, per Ritva (R. Yom Tov b. Avraham), maskana); `p_rava_man` (ein in `forced_man`, per own words, maskana) [plain-text condition, not read: 'For the man in a forbidden union, since the act needs his will.']; `p_rava_priest` (ein in `priests_wife`, per own words, maskana) [where husband is priest]; `p_rava_river` (yesh in `land_river`, per own words, maskana) [where how_common is rare]; `p_rava_wife` (yesh in `forced_wife`, per own words, maskana).

Sources: Nedarim 27a:7; Ketubot 3a:11; Ketubot 2b:5; Ketubot 2b:14; Ketubot 3a:1; Ketubot 3a:3; Ritva on Ketubot 3a:4; Yevamot 53b:12; Yevamot 56b:6; Gittin 73a:12; Gittin 73a:18; Ketubot 51b:12.

### Rava, as Ritva (R. Yom Tov b. Avraham) reads it, taking the alternative `p_rava_ill_second`

Frame `rava/ritva #p_rava_ill_second`. 8 rows count, 15 clashing pairs. Features named in its rows' conditions: `field`, `how_common`, `husband`.
Under those features: fits if filled: `forced_man.husband` = priest.
Plain-text splits it cannot place: `p_rava_animal`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {how_common}: fits if filled (4 values): `court_rights.how_common` = middling, `forced_man.how_common` = common, `forced_wife.how_common` = middling, `priests_wife.how_common` = common
- {husband}: fits if filled (6 values): `court_rights.husband` = israelite, `forced_man.husband` = priest, `get_fell_ill.husband` = israelite, `get_ferry.husband` = priest, `groom_maintenance.husband` = israelite, `land_river.husband` = israelite

Rows: `p_rava_court` (yesh in `court_rights`, per own words, maskana); `p_rava_ferry` (ein in `get_ferry`, per the Gemara, maskana) [where how_common is common]; `p_rava_ill_second` (yesh in `get_fell_ill`, per the Gemara, contested) [where field is get]; `p_rava_maintenance` (yesh in `groom_maintenance`, per Ritva (R. Yom Tov b. Avraham), maskana); `p_rava_man` (ein in `forced_man`, per own words, maskana) [plain-text condition, not read: 'For the man in a forbidden union, since the act needs his will.']; `p_rava_priest` (ein in `priests_wife`, per own words, maskana) [where husband is priest]; `p_rava_river` (yesh in `land_river`, per own words, maskana) [where how_common is rare]; `p_rava_wife` (yesh in `forced_wife`, per own words, maskana).

Sources: Nedarim 27a:7; Ketubot 3a:11; Ketubot 3a:5; Ritva on Ketubot 3a:4; Yevamot 53b:12; Yevamot 56b:6; Gittin 73a:12; Gittin 73a:18; Ketubot 51b:12.

### Rava, as Tosafot reads it, taking the alternative `p_rava_ill`

Frame `rava/tosafot #p_rava_ill`. 8 rows count, 16 clashing pairs. Features named in its rows' conditions: `field`, `how_common`, `husband`.
Under those features: fits if filled: `forced_man.husband` = priest.
Plain-text splits it cannot place: `p_rava_animal`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {how_common}: fits if filled (4 values): `court_rights.how_common` = rare, `forced_man.how_common` = common, `forced_wife.how_common` = rare, `priests_wife.how_common` = common
- {husband}: fits if filled (6 values): `court_rights.husband` = israelite, `forced_man.husband` = priest, `get_fell_ill.husband` = priest, `get_ferry.husband` = priest, `get_if_not_rise.husband` = israelite, `land_river.husband` = israelite

Rows: `p_rava_court` (yesh in `court_rights`, per own words, maskana); `p_rava_ferry` (ein in `get_ferry`, per the Gemara, maskana) [where how_common is common]; `p_rava_ill` (ein in `get_fell_ill`, per the Gemara, contested) [where field is get]; `p_rava_lion` (yesh in `get_if_not_rise`, per Tosafot, maskana) [where how_common is rare]; `p_rava_man` (ein in `forced_man`, per own words, maskana) [plain-text condition, not read: 'For the man in a forbidden union, since the act needs his will.']; `p_rava_priest` (ein in `priests_wife`, per own words, maskana) [where husband is priest]; `p_rava_river` (yesh in `land_river`, per own words, maskana) [where how_common is rare]; `p_rava_wife` (yesh in `forced_wife`, per own words, maskana).

Sources: Nedarim 27a:7; Ketubot 3a:11; Ketubot 2b:5; Ketubot 2b:14; Ketubot 3a:1; Ketubot 3a:3; Tosafot on Gittin 73a:12:1; Tosafot on Ketubot 3a:5:1; Yevamot 53b:12; Yevamot 56b:6; Gittin 73a:12; Gittin 73a:18; Ketubot 51b:12.

### Rava, as Tosafot reads it, taking the alternative `p_rava_ill_second`

Frame `rava/tosafot #p_rava_ill_second`. 8 rows count, 15 clashing pairs. Features named in its rows' conditions: `field`, `how_common`, `husband`.
Under those features: fits if filled: `forced_man.husband` = priest.
Plain-text splits it cannot place: `p_rava_animal`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {how_common}: fits if filled (4 values): `court_rights.how_common` = middling, `forced_man.how_common` = common, `forced_wife.how_common` = middling, `priests_wife.how_common` = common
- {husband}: fits if filled (6 values): `court_rights.husband` = israelite, `forced_man.husband` = priest, `get_fell_ill.husband` = israelite, `get_ferry.husband` = priest, `get_if_not_rise.husband` = israelite, `land_river.husband` = israelite

Rows: `p_rava_court` (yesh in `court_rights`, per own words, maskana); `p_rava_ferry` (ein in `get_ferry`, per the Gemara, maskana) [where how_common is common]; `p_rava_ill_second` (yesh in `get_fell_ill`, per the Gemara, contested) [where field is get]; `p_rava_lion` (yesh in `get_if_not_rise`, per Tosafot, maskana) [where how_common is rare]; `p_rava_man` (ein in `forced_man`, per own words, maskana) [plain-text condition, not read: 'For the man in a forbidden union, since the act needs his will.']; `p_rava_priest` (ein in `priests_wife`, per own words, maskana) [where husband is priest]; `p_rava_river` (yesh in `land_river`, per own words, maskana) [where how_common is rare]; `p_rava_wife` (yesh in `forced_wife`, per own words, maskana).

Sources: Nedarim 27a:7; Ketubot 3a:11; Ketubot 3a:5; Tosafot on Gittin 73a:12:1; Tosafot on Ketubot 3a:5:1; Yevamot 53b:12; Yevamot 56b:6; Gittin 73a:12; Gittin 73a:18; Ketubot 51b:12.

### Rema (R. Moshe Isserles), plain reading

Frame `rema/plain`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `field`, `how_common`.
Under those features: fits as recorded.
Plain-text splits it cannot place: `p_rema_maintenance`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {field}: fits as recorded
- {how_common}: fits if filled (4 values): `forced_sin.how_common` = middling, `get_captive.how_common` = common, `oath_prevented.how_common` = middling, `vow_extorted.how_common` = middling
- {husband}: fits if filled (5 values): `forced_sin.husband` = priest, `get_captive.husband` = israelite, `land_river.husband` = priest, `oath_prevented.husband` = priest, `vow_extorted.husband` = priest

Rows: `p_rema_captive` (ein in `get_captive`, per own words, maskana) [where field is get]; `p_rema_extorted` (yesh in `vow_extorted`, per own words, maskana); `p_rema_prevented` (yesh in `oath_prevented`, per own words, maskana) [plain-text condition, not read: 'If he can keep it later and does not, he is as one who broke it on purpose. If the compulsion could easily be removed, it is not compulsion.']; `p_rema_seized` (yesh in `land_river`, per own words, maskana) [where field is money, how_common is rare]; `p_rema_sin` (yesh in `forced_sin`, per own words, maskana) [plain-text condition, not read: 'Only if he could not flee.']; `p_rema_worker` (yesh in `land_river`, per own words, maskana) [where how_common is rare].

Sources: Shulchan Arukh, Even HaEzer 144:1; Shulchan Arukh, Yoreh De'ah 232:14; Shulchan Arukh, Yoreh De'ah 232:12; Shulchan Arukh, Choshen Mishpat 176:48; Shulchan Arukh, Yoreh De'ah 157:1; Shulchan Arukh, Choshen Mishpat 335:1.

### Rif (R. Yitzchak Alfasi), plain reading

Frame `rif/plain`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `field`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {field}: fits as recorded
- {how_common}: fits if filled (2 values): `forced_wife.how_common` = middling, `get_appease.how_common` = common
- {husband}: fits if filled (3 values): `get_appease.husband` = priest, `get_ferry.husband` = priest, `land_river.husband` = israelite

Rows: `p_rif_appease` (ein in `get_appease`, per own words, maskana) [where field is get]; `p_rif_ferry` (ein in `get_ferry`, per own words, maskana) [where field is get]; `p_rif_river` (yesh in `land_river`, per own words, maskana); `p_rif_wife` (yesh in `forced_wife`, per own words, maskana).

Sources: Rif Gittin 15a:5; Rif Gittin 35a:1; Rif Ketubot 18b:8.

### Rif (R. Yitzchak Alfasi), as Rashi reads it

Frame `rif/rashi`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `field`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {field}: fits as recorded
- {how_common}: fits if filled (2 values): `forced_wife.how_common` = middling, `get_appease.how_common` = common
- {husband}: fits if filled (4 values): `get_appease.husband` = priest, `get_ferry.husband` = priest, `groom_maintenance.husband` = israelite, `land_river.husband` = israelite

Rows: `p_rif_appease` (ein in `get_appease`, per own words, maskana) [where field is get]; `p_rif_ferry` (ein in `get_ferry`, per own words, maskana) [where field is get]; `p_rif_maintenance` (yesh in `groom_maintenance`, per Rashi, maskana); `p_rif_river` (yesh in `land_river`, per own words, maskana); `p_rif_wife` (yesh in `forced_wife`, per own words, maskana).

Sources: Rif Gittin 15a:5; Rif Ketubot 1a:2; Rashi on Ketubot 2a:7:1; Rif Gittin 35a:1; Rif Ketubot 18b:8.

### Ritva (R. Yom Tov b. Avraham), plain reading

Frame `ritva/plain`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `field`, `how_common`.
Under those features: fits as recorded.
Plain-text splits it cannot place: `p_ritva_extorted`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {field, how_common}: fits as recorded
- {question, how_common}: fits as recorded
- {husband}: fits if filled (6 values): `get_fell_ill.husband` = israelite, `get_ferry.husband` = israelite, `get_rare_by_date.husband` = priest, `groom_maintenance.husband` = priest, `oath_prevented.husband` = priest, `vow_meal.husband` = priest

Rows: `p_ritva_ferry` (ein in `get_ferry`, per own words, maskana) [where how_common is common]; `p_ritva_ill` (ein in `get_fell_ill`, per own words, maskana) [where field is get, how_common is common/middling]; `p_ritva_maintenance` (yesh in `groom_maintenance`, per own words, maskana); `p_ritva_prevented` (yesh in `oath_prevented`, per own words, maskana) [plain-text condition, not read: 'Of an oath to do something. An oath not to do something is like the other prohibitions of the Torah, and yields only to danger to the body.']; `p_ritva_rare` (yesh in `get_rare_by_date`, per own words, maskana) [where how_common is rare]; `p_ritva_vow` (yesh in `vow_meal`, per own words, maskana).

Sources: Ritva on Ketubot 2b:3; Ritva on Ketubot 3a:4; Ritva on Nedarim 27a:2.

### Rosh (R. Asher b. Yechiel), plain reading

Frame `rosh/plain`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `field`, `how_common`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {how_common}: fits if filled (1 value): `vow_meal.how_common` = rare
- {husband}: fits if filled (4 values): `get_fell_ill.husband` = israelite, `get_ferry.husband` = israelite, `get_if_not_rise.husband` = priest, `vow_meal.husband` = priest

Rows: `p_rosh_ferry` (ein in `get_ferry`, per own words, maskana) [where how_common is common]; `p_rosh_ill` (ein in `get_fell_ill`, per own words, maskana) [where field is get, how_common is common/middling]; `p_rosh_lion` (yesh in `get_if_not_rise`, per own words, maskana) [where how_common is rare]; `p_rosh_vow` (yesh in `vow_meal`, per own words, maskana) [plain-text condition, not read: 'Of the river, which he sets apart from the ferry because it is not common; he does not say how common illness is.'].

Sources: Rosh on Ketubot 1:2:1; Rosh on Nedarim 3:9:1.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 12 rows count, 27 clashing pairs. Features named in its rows' conditions: `field`, `how_common`, `husband`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {field, how_common}: fits if filled (2 values): `forced_wife.how_common` = common, `priests_wife.how_common` = middling
- {husband}: fits if filled (10 values): `court_rights.husband` = israelite, `get_fell_ill.husband` = priest, `get_ferry.husband` = priest, `get_rare_by_date.husband` = israelite, `groom_maintenance.husband` = israelite, `land_river.husband` = israelite, `oath_prevented.husband` = israelite, `pitcher_fall.husband` = israelite, `vow_extorted.husband` = israelite, `vow_meal.husband` = israelite
- {question, how_common}: fits if filled (3 values): `court_rights.how_common` = rare, `forced_wife.how_common` = common, `priests_wife.how_common` = middling

Rows: `p_sa_court` (yesh in `court_rights`, per own words, maskana); `p_sa_extorted` (yesh in `vow_extorted`, per own words, maskana); `p_sa_fall` (yesh in `pitcher_fall`, per own words, maskana); `p_sa_ferry` (ein in `get_ferry`, per own words, maskana) [where field is get, how_common is common/middling]; `p_sa_ill` (ein in `get_fell_ill`, per own words, maskana) [where field is get, how_common is common/middling]; `p_sa_maintenance` (yesh in `groom_maintenance`, per own words, maskana); `p_sa_prevented` (yesh in `oath_prevented`, per own words, maskana); `p_sa_priest` (ein in `priests_wife`, per own words, maskana) [where husband is priest]; `p_sa_rare` (yesh in `get_rare_by_date`, per own words, maskana) [where how_common is rare]; `p_sa_river` (yesh in `land_river`, per own words, maskana) [where how_common is rare]; `p_sa_vow` (yesh in `vow_meal`, per own words, maskana); `p_sa_wife` (yesh in `forced_wife`, per own words, maskana) [where husband is israelite].

Sources: Shulchan Arukh, Choshen Mishpat 21:1; Shulchan Arukh, Choshen Mishpat 207:15; Shulchan Arukh, Choshen Mishpat 55:1; Shulchan Arukh, Yoreh De'ah 232:14; Shulchan Arukh, Yoreh De'ah 232:15; Shulchan Arukh, Choshen Mishpat 412:4; Shulchan Arukh, Even HaEzer 144:1; Shulchan Arukh, Even HaEzer 56:3; Shulchan Arukh, Yoreh De'ah 232:16; Shulchan Arukh, Even HaEzer 6:10; Shulchan Arukh, Even HaEzer 6:9; Shulchan Arukh, Choshen Mishpat 225:3; Shulchan Arukh, Choshen Mishpat 225:4; Shulchan Arukh, Yoreh De'ah 232:12; Shulchan Arukh, Even HaEzer 6:11.

### Shulchan Arukh (R. Yosef Karo), as Beit Shmuel (R. Shmuel b. Uri Shraga Phoebus) reads it

Frame `shulchan_arukh/beit_shmuel`. 13 rows count, 39 clashing pairs. Features named in its rows' conditions: `field`, `how_common`, `husband`.
Under those features: fits if filled: `get_if_not_rise.husband` = israelite, `get_rare_by_date.husband` = priest.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {how_common, husband}: fits if filled (12 values): `court_rights.husband` = israelite, `get_fell_ill.husband` = priest, `get_ferry.husband` = priest, `get_if_not_rise.husband` = priest, `get_rare_by_date.husband` = israelite, `groom_maintenance.husband` = israelite, `land_river.husband` = israelite, `oath_prevented.husband` = israelite, `pitcher_fall.husband` = israelite, `priests_wife.how_common` = common, `vow_extorted.husband` = israelite, `vow_meal.husband` = israelite

Rows: `p_sa_court` (yesh in `court_rights`, per own words, maskana); `p_sa_extorted` (yesh in `vow_extorted`, per own words, maskana); `p_sa_fall` (yesh in `pitcher_fall`, per own words, maskana); `p_sa_ferry` (ein in `get_ferry`, per own words, maskana) [where field is get, how_common is common/middling]; `p_sa_ill` (ein in `get_fell_ill`, per own words, maskana) [where field is get, how_common is common/middling]; `p_sa_lion` (safek in `get_if_not_rise`, per Beit Shmuel (R. Shmuel b. Uri Shraga Phoebus), maskana); `p_sa_maintenance` (yesh in `groom_maintenance`, per own words, maskana); `p_sa_prevented` (yesh in `oath_prevented`, per own words, maskana); `p_sa_priest` (ein in `priests_wife`, per own words, maskana) [where husband is priest]; `p_sa_rare` (yesh in `get_rare_by_date`, per own words, maskana) [where how_common is rare]; `p_sa_river` (yesh in `land_river`, per own words, maskana) [where how_common is rare]; `p_sa_vow` (yesh in `vow_meal`, per own words, maskana); `p_sa_wife` (yesh in `forced_wife`, per own words, maskana) [where husband is israelite].

Sources: Shulchan Arukh, Choshen Mishpat 21:1; Shulchan Arukh, Choshen Mishpat 207:15; Shulchan Arukh, Choshen Mishpat 55:1; Shulchan Arukh, Yoreh De'ah 232:14; Shulchan Arukh, Yoreh De'ah 232:15; Shulchan Arukh, Choshen Mishpat 412:4; Shulchan Arukh, Even HaEzer 144:1; Shulchan Arukh, Even HaEzer 145:6; Beit Shmuel 145:10; Shulchan Arukh, Even HaEzer 56:3; Shulchan Arukh, Yoreh De'ah 232:16; Shulchan Arukh, Even HaEzer 6:10; Shulchan Arukh, Even HaEzer 6:9; Shulchan Arukh, Choshen Mishpat 225:3; Shulchan Arukh, Choshen Mishpat 225:4; Shulchan Arukh, Yoreh De'ah 232:12; Shulchan Arukh, Even HaEzer 6:11.

### Shach (R. Shabtai HaKohen), plain reading

Frame `siftei_kohen/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `field`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {field}: fits as recorded
- {how_common}: fits if filled (2 values): `betrothal_condition.how_common` = common, `court_rights.how_common` = middling
- {husband}: fits if filled (2 values): `betrothal_condition.husband` = israelite, `court_rights.husband` = priest

Rows: `p_shach_betrothal` (ein in `betrothal_condition`, per own words, maskana) [plain-text condition, not read: 'When the other side bound himself (or herself) on condition that this one would do something. Where a man bound himself and was compelled, he is exempt.']; `p_shach_court` (yesh in `court_rights`, per own words, maskana) [where field is money].

Sources: Siftei Kohen on Shulchan Arukh, Choshen Mishpat 21:3:1.

### Tosafot, plain reading, taking the alternative `p_tosafot_rare`

Frame `tosafot/plain #p_tosafot_rare`. 7 rows count, 10 clashing pairs. Features named in its rows' conditions: `field`, `how_common`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {how_common}: fits if filled (2 values): `forced_sin.how_common` = rare, `oath_mistaken.how_common` = rare
- {husband}: fits if filled (7 values): `court_rights.husband` = priest, `forced_sin.husband` = priest, `get_fell_ill.husband` = israelite, `get_ferry.husband` = israelite, `get_if_not_rise.husband` = priest, `get_rare_by_date.husband` = priest, `oath_mistaken.husband` = priest

Rows: `p_tosafot_court` (yesh in `court_rights`, per own words, maskana) [where how_common is rare]; `p_tosafot_ferry` (ein in `get_ferry`, per own words, maskana) [where how_common is common]; `p_tosafot_ill` (ein in `get_fell_ill`, per own words, maskana) [where field is get, how_common is common/middling]; `p_tosafot_lion` (yesh in `get_if_not_rise`, per own words, maskana); `p_tosafot_oath` (yesh in `oath_mistaken`, per own words, maskana); `p_tosafot_rare` (yesh in `get_rare_by_date`, per own words, maskana) [where how_common is rare]; `p_tosafot_sin` (yesh in `forced_sin`, per own words, maskana).

Sources: Tosafot on Nedarim 27a:8:1; Tosafot on Ketubot 3a:5:1; Tosafot on Ketubot 2b:11:1; Tosafot on Shevuot 26a:18:1; Tosafot on Yevamot 53b:12:2; Tosafot on Avodah Zarah 54a:3:2.

### Tosafot, plain reading, taking the alternative `p_tosafot_rare_second`

Frame `tosafot/plain #p_tosafot_rare_second`. 7 rows count, 12 clashing pairs. Features named in its rows' conditions: `field`, `how_common`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {husband}: fits if filled (7 values): `court_rights.husband` = priest, `forced_sin.husband` = priest, `get_fell_ill.husband` = israelite, `get_ferry.husband` = israelite, `get_if_not_rise.husband` = priest, `get_rare_by_date.husband` = israelite, `oath_mistaken.husband` = priest

Rows: `p_tosafot_court` (yesh in `court_rights`, per own words, maskana) [where how_common is rare]; `p_tosafot_ferry` (ein in `get_ferry`, per own words, maskana) [where how_common is common]; `p_tosafot_ill` (ein in `get_fell_ill`, per own words, maskana) [where field is get, how_common is common/middling]; `p_tosafot_lion` (yesh in `get_if_not_rise`, per own words, maskana); `p_tosafot_oath` (yesh in `oath_mistaken`, per own words, maskana); `p_tosafot_rare_second` (ein in `get_rare_by_date`, per own words, contested) [plain-text condition, not read: 'In a get, because of the enactment, and because 'if I do not come' covers every way of not coming.']; `p_tosafot_sin` (yesh in `forced_sin`, per own words, maskana).

Sources: Tosafot on Nedarim 27a:8:1; Tosafot on Ketubot 3a:5:1; Tosafot on Ketubot 2b:11:1; Tosafot on Shevuot 26a:18:1; Tosafot on Gittin 73a:12:1; Tosafot on Yevamot 53b:12:2; Tosafot on Avodah Zarah 54a:3:2.

### Tur (R. Yaakov b. Asher), plain reading

Frame `tur/plain`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `field`, `how_common`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {how_common}: fits as recorded
- {husband}: fits if filled (4 values): `get_appease.husband` = israelite, `get_fell_ill.husband` = israelite, `get_ferry.husband` = israelite, `get_rare_by_date.husband` = priest

Rows: `p_tur_appease` (ein in `get_appease`, per own words, maskana) [where field is get, how_common is common/middling]; `p_tur_ferry` (ein in `get_ferry`, per own words, maskana) [where field is get, how_common is common/middling]; `p_tur_ill` (ein in `get_fell_ill`, per own words, maskana) [where field is get, how_common is common/middling]; `p_tur_rare` (yesh in `get_rare_by_date`, per own words, maskana) [where how_common is rare].

Sources: Tur, Even HaEzer 144:1.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `forced_man.how_common` | common | 10 | `rambam/plain`, `rava/plain #p_rava_ill`, `rava/plain #p_rava_ill_second`, `rava/rashba #p_rava_ill`, `rava/rashba #p_rava_ill_second`, `rava/ritva #p_rava_ill`, `rava/ritva #p_rava_ill_second`, `rava/tosafot #p_rava_ill`, `rava/tosafot #p_rava_ill_second`, `l_rambam_man_sin` |
| `priests_wife.how_common` | common | 10 | `rambam/plain`, `rava/plain #p_rava_ill`, `rava/plain #p_rava_ill_second`, `rava/rashba #p_rava_ill`, `rava/rashba #p_rava_ill_second`, `rava/ritva #p_rava_ill`, `rava/ritva #p_rava_ill_second`, `rava/tosafot #p_rava_ill`, `rava/tosafot #p_rava_ill_second`, `shulchan_arukh/beit_shmuel` |
| `court_rights.how_common` | rare | 5 | `rambam/plain`, `ran/plain`, `rava/plain #p_rava_ill`, `rava/rashba #p_rava_ill`, `rava/tosafot #p_rava_ill` |
| `forced_wife.how_common` | middling | 5 | `rava/plain #p_rava_ill_second`, `rava/rashba #p_rava_ill_second`, `rava/ritva #p_rava_ill`, `rava/ritva #p_rava_ill_second`, `rava/tosafot #p_rava_ill_second` |
| `court_rights.how_common` | middling | 4 | `rava/plain #p_rava_ill_second`, `rava/rashba #p_rava_ill_second`, `rava/ritva #p_rava_ill_second`, `rava/tosafot #p_rava_ill_second` |
| `forced_wife.how_common` | common | 4 | `rambam/maggid_mishneh`, `rambam/ran`, `shulchan_arukh/plain`, `l_father_kashya` |
| `forced_wife.how_common` | rare | 4 | `rambam/plain`, `rava/plain #p_rava_ill`, `rava/rashba #p_rava_ill`, `rava/tosafot #p_rava_ill` |
| `priests_wife.how_common` | middling | 3 | `rambam/maggid_mishneh`, `rambam/ran`, `shulchan_arukh/plain` |
| `captive_wife.how_common` | common | 2 | `rambam/maggid_mishneh`, `rambam/ran` |
| `forced_man.how_common` | middling | 2 | `rambam/maggid_mishneh`, `rambam/ran` |
| `forced_sin.how_common` | common | 2 | `rambam/maggid_mishneh`, `rambam/ran` |
| `forced_sin.how_common` | rare | 2 | `rambam/plain`, `tosafot/plain #p_tosafot_rare` |
| `get_if_not_rise.husband` | priest | 2 | `shulchan_arukh/beit_shmuel`, `tosafot/plain #p_tosafot_rare_second` |
| `get_rare_by_date.husband` | israelite | 2 | `shulchan_arukh/beit_shmuel`, `tosafot/plain #p_tosafot_rare_second` |
| `oath_mistaken.how_common` | rare | 2 | `rambam/plain`, `tosafot/plain #p_tosafot_rare` |
| `stadium_ox.how_common` | common | 2 | `rambam/maggid_mishneh`, `rambam/ran` |
| `vow_meal.how_common` | rare | 2 | `ran/plain`, `rosh/plain` |
| `worshipped_animal.how_common` | middling | 2 | `rambam/maggid_mishneh`, `rambam/ran` |
| `betrothal_condition.how_common` | common | 1 | `ran/plain` |
| `captive_wife.how_common` | middling | 1 | `l_father_kashya` |
| `captive_wife.how_common` | rare | 1 | `rambam/plain` |
| `court_rights.husband` | israelite | 1 | `shulchan_arukh/beit_shmuel` |
| `court_rights.husband` | priest | 1 | `tosafot/plain #p_tosafot_rare_second` |
| `forced_sin.how_common` | middling | 1 | `l_rambam_man_sin` |
| `forced_sin.husband` | priest | 1 | `tosafot/plain #p_tosafot_rare_second` |
| `get_appease.how_common` | common | 1 | `ran/plain` |
| `get_fell_ill.husband` | israelite | 1 | `tosafot/plain #p_tosafot_rare_second` |
| `get_fell_ill.husband` | priest | 1 | `shulchan_arukh/beit_shmuel` |
| `get_ferry.husband` | israelite | 1 | `tosafot/plain #p_tosafot_rare_second` |
| `get_ferry.husband` | priest | 1 | `shulchan_arukh/beit_shmuel` |
| `get_if_not_rise.husband` | israelite | 1 | `l_sa_rare` |
| `get_rare_by_date.husband` | priest | 1 | `l_sa_rare` |
| `groom_maintenance.husband` | israelite | 1 | `shulchan_arukh/beit_shmuel` |
| `land_river.husband` | israelite | 1 | `shulchan_arukh/beit_shmuel` |
| `oath_mistaken.husband` | priest | 1 | `tosafot/plain #p_tosafot_rare_second` |
| `oath_prevented.how_common` | rare | 1 | `rambam/plain` |
| `oath_prevented.husband` | israelite | 1 | `shulchan_arukh/beit_shmuel` |
| `pitcher_fall.how_common` | middling | 1 | `chachamim_bk_29a/r_yochanan` |
| `pitcher_fall.how_common` | rare | 1 | `rambam/plain` |
| `pitcher_fall.husband` | israelite | 1 | `shulchan_arukh/beit_shmuel` |
| `stadium_ox.how_common` | rare | 1 | `rambam/plain` |
| `vow_extorted.how_common` | rare | 1 | `rambam/plain` |
| `vow_extorted.husband` | israelite | 1 | `shulchan_arukh/beit_shmuel` |
| `vow_meal.husband` | israelite | 1 | `shulchan_arukh/beit_shmuel` |
| `worshipped_animal.how_common` | common | 1 | `rambam/plain` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_altars_animal` (ein in `worshipped_animal`, per The Rabbis before Rava, Avodah Zarah 54a, deflected) in `baraita_az_54a_altars/rabbanan_az_54a` (the reading names no feature, so tested on the whole schema: `question`, `field`, `how_common`, `husband`): fits with the other rows of that reading. Sources: Avodah Zarah 54a:6.
- `p_baraita_animal` (ein in `worshipped_animal`, per Rami bar Chama, rejected) in `baraita_az_54a/rami_bar_chama` (the reading names no feature, so tested on the whole schema: `question`, `field`, `how_common`, `husband`): fits with the other rows of that reading. Sources: Avodah Zarah 54a:2; Avodah Zarah 54a:3.
- `p_baraita_not_rise` (ein in `get_if_not_rise`, per Ravina, rejected) in `baraita_gittin_73a/ravina` (the reading names no feature, so tested on the whole schema: `question`, `field`, `how_common`, `husband`): fits with the other rows of that reading. Sources: Gittin 73a:12; Gittin 73a:7.
- `p_huna_b_yehoshua_river` (ein in `land_river`, per own words, rejected) [plain-text condition, not read: 'Because the other side accepted every mishap upon itself (קבילת עלך כל אונסא).'] in `rav_huna_b_r_yehoshua/plain` (the reading names no feature, so tested on the whole schema: `question`, `field`, `how_common`, `husband`): fits with the other rows of that reading. Sources: Gittin 73a:17.
- `p_meir_melted` (ein in `pitcher_melted`, per Rabba, rejected) in `r_meir/rabba` (tested on the features that reading names: `how_common`): conflicts with that reading unless unknown values are filled: `pitcher_melted.how_common` = common. Sources: Bava Kamma 28b:17.
- `p_mishna_ill_from_now` (ein in `get_fell_ill`, per the Gemara, deflected) in `mishna_gittin_76b/plain` (the reading names no feature, so tested on the whole schema: `question`, `field`, `how_common`, `husband`): fits with the other rows of that reading. Sources: Ketubot 2b:10; Ketubot 3a:9.
- `p_mishna_ill_not_get` (ein in `get_fell_ill`, per the Gemara, deflected) in `mishna_gittin_76b/plain` (the reading names no feature, so tested on the whole schema: `question`, `field`, `how_common`, `husband`): fits with the other rows of that reading. Sources: Ketubot 2b:6; Ketubot 3a:6.
- `p_mishna_maintenance_achai` (ein in `groom_maintenance`, per Rav Achai, deflected) in `mishna_ketubot_57a/rav_achai` (the reading names no feature, so tested on the whole schema: `question`, `field`, `how_common`, `husband`): fits with the other rows of that reading. Sources: Ketubot 2b:2; Ketubot 2b:3.
- `p_papa_river` (ein in `land_river`, per own words, rejected) [plain-text condition, not read: 'Because the other side accepted every mishap upon itself (קבילת עלך כל אונסא).'] in `rav_papa/plain` (the reading names no feature, so tested on the whole schema: `question`, `field`, `how_common`, `husband`): fits with the other rows of that reading. Sources: Gittin 73a:17.
- `p_rava_died` (ein in `get_died`, per the Gemara, deflected) in `rava/plain #p_rava_ill_second` (tested on the features that reading names: `field`, `how_common`, `husband`): conflicts with that reading unless unknown values are filled: `get_died.husband` = israelite, `get_fell_ill.husband` = priest. Sources: Nedarim 27a:9; Ketubot 3a:9.
- `p_ravina_river` (ein in `land_river`, per own words, rejected) [plain-text condition, not read: 'Because the other side accepted every mishap upon itself (קבילת עלך כל אונסא).'] in `ravina/plain` (the reading names no feature, so tested on the whole schema: `question`, `field`, `how_common`, `husband`): fits with the other rows of that reading. Sources: Gittin 73a:11.
- `p_shimon_ox` (yesh in `stadium_ox`, per the Gemara, deflected) in `r_shimon/plain` (the reading names no feature, so tested on the whole schema: `question`, `field`, `how_common`, `husband`): fits with the other rows of that reading. Sources: Bava Kamma 40b:19; Bava Kamma 40b:20.
- `p_shmuel_ill` (ein in `get_fell_ill`, per the Gemara, deflected) in `shmuel/plain` (the reading names no feature, so tested on the whole schema: `question`, `field`, `how_common`, `husband`): fits with the other rows of that reading. Sources: Ketubot 2b:12; Ketubot 3a:10.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'A vow they made him take does not bind. An oath does, and so does what he adds of himself.': `p_shammai_extorted`.
- 'Because a sin was done with it.': `p_shmuel_ox`.
- 'Because captivity is not common.': `p_taz_captive`.
- 'Because he agreed to give the get only on condition that she would do it.': `p_beit_shmuel_father`.
- 'Because he should have stipulated, and did not.': `p_huna_court_ran`.
- 'Because illness is a compulsion by Heaven (בידי שמים). By men (בידי אדם) there is no claim.': `p_miktzoot_ill`.
- 'Because she agreed to be betrothed only if he kept his condition, and did not agree otherwise even if he was compelled.': `p_ry_betrothal`.
- 'Because the other side accepted every mishap upon itself (קבילת עלך כל אונסא).': `p_ravina_river`, `p_papa_river`, `p_huna_b_yehoshua_river`.
- 'Compulsion counts in private (בצנעא) and not in public (בפרהסיא).': `p_rava_animal`.
- 'For the altar.': `p_rambam_animal`.
- 'For the man in a forbidden union, since the act needs his will.': `p_rava_man`, `p_rambam_man`.
- 'If he can keep it later and does not, he is as one who broke it on purpose. If the compulsion could easily be removed, it is not compulsion.': `p_rema_prevented`.
- 'If he fell ill before the time came, he is exempt. If the time came, he did not marry her, and then he fell ill, he must maintain her, though he is now compelled.': `p_rema_maintenance`.
- 'If the matter is money, as when they forced him to swear to pay them, the oath binds him. If it is not about money and his life was threatened, he is exempt.': `p_ritva_extorted`.
- 'If the robbers let them go and they went back of themselves, they are forbidden.': `p_yehuda_captive`.
- 'If they were let go and went to the robbers of themselves, they are forbidden.': `p_rambam_captive`.
- 'In a get, because of the enactment, and because 'if I do not come' covers every way of not coming.': `p_tosafot_rare_second`.
- 'In private the animal is permitted, since 'he shall live by them' takes the compelled man out. In public it is forbidden, since 'you shall not desecrate' applies even under compulsion.': `p_baraita_animal_rava`.
- 'Of a compulsion that is open to view (דמיגליא).': `p_rava_ferry_open`.
- 'Of an oath to do something. An oath not to do something is like the other prohibitions of the Torah, and yields only to danger to the body.': `p_ritva_prevented`.
- 'Of the river, which he sets apart from the ferry because it is not common; he does not say how common illness is.': `p_rosh_vow`.
- 'Only if he could not flee.': `p_rema_sin`.
- 'To be strict (לחומרא).': `p_gaon_ill`.
- 'Unless witnesses say that she cried out from beginning to end: that is the compulsion the Torah permits (51b:11).': `p_father_wife`.
- 'When he was already aroused.': `p_rema_man`.
- 'When he was threatened with death.': `p_yesh_omrim_man`.
- 'When the other side bound himself (or herself) on condition that this one would do something. Where a man bound himself and was compelled, he is exempt.': `p_shach_betrothal`.
- 'Where the arousal was permitted and the compulsion came afterwards.': `p_raavad_man`.
