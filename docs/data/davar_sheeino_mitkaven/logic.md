# Logic check for דבר שאין מתכוין מותר (`davar_sheeino_mitkaven`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `psik_reisha`, result certain (פסיק רישיה) (yes: certain; no: not certain), `nicha_lei`, does he want the result (nicha: he wants it (ניחא ליה); lo_ichpat: it brings him nothing; he does not care (לא איכפת ליה); lo_nicha: he wants it not to happen (קשה לו)), `avoidable`, could he avoid it (אפשר) (yes: avoidable (אפשר); no: unavoidable (לא אפשר)), `law_level`, level of the prohibition (torah: Torah law; rabbinic: rabbinic law), `question`, what the ruling answers (chatat: liable to a sin offering? (חייב / פטור); lechatchila: may he do it? (מותר / אסור)).

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

None.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_rashi_iron_vs_dragging`** (R. Yehuda (bar Ilai); raised by Tosafot; outcome teyuvta): `p_yehuda_iron_rashi` (split in `iron_lumps`, per Rashi, contested) [yesh where law_level is rabbinic; ein where law_level is torah] vs `p_yehuda_light` (ein in `drag_light`, per the Gemara, maskana). The map records it as left standing (teyuvta, open or teiku). Features: the recorded values do not part the ends. The smallest fill found that would: `iron_lumps.avoidable` = no (not recorded; other unrecorded values may also part them). Recorded answer: Dragging digs only in an unusual way, a rabbinic matter, yet R. Yehuda forbids it; Tosafot drop Rashi's reading for the Ri's. Sources: Tosafot on Shabbat 41b:2:1; Tosafot on Yoma 34b:6:1; Rashi on Yoma 34b:6:1; Beitzah 23b:6; Beitzah 23b:4.
- **`l_rashi_iron_vs_kettle`** (R. Yehuda (bar Ilai); raised by Tosafot; outcome answered): `p_yehuda_iron_rashi` (split in `iron_lumps`, per Rashi, contested) [yesh where law_level is rabbinic; ein where law_level is torah] vs `p_yehuda_kettle` (ein in `kettle_hardening`, per Abaye, maskana). The map records an answer. Features: recorded case values part the two ends on `law_level`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_yehuda_iron_rashi`, {law_level} does not fit. In the whole reading of `p_yehuda_kettle`, {law_level} does not fit. Recorded answer: Tempering loose lumps is rabbinic, but tempering a kettle finishes a vessel, a Torah labour. Sources: Tosafot on Yoma 34b:6:1; Tosafot on Shabbat 41b:2:1; Rashi on Yoma 34b:6:1; Shabbat 41b:2.
- **`l_rashi_snail_vs_field`** (R. Shimon; raised by Tosafot; outcome teyuvta): `p_shimon_snail_rashi` (split in `snail_crushing`, per Rashi, contested) [yesh where nicha_lei is lo_nicha, question is chatat; ein where psik_reisha is yes, nicha_lei is nicha/lo_ichpat] vs `p_shimon_field` (yesh in `weeding_friends_field`, per the Gemara, maskana) [where nicha_lei is lo_ichpat, question is chatat]. The map records it as left standing (teyuvta, open or teiku). Features: the recorded values do not part the ends. The smallest fill found that would: `snail_crushing.avoidable` = no, `weeding_friends_field.avoidable` = yes (not recorded; other unrecorded values may also part them). Recorded answer: Tosafot reject Rashi's line, since in another's field he does not care, yet R. Shimon exempts; they draw it at whether he wants the result instead. Sources: Tosafot on Shabbat 75a:6:2; Rashi on Shabbat 75a:6:2; Shabbat 103a:7; Rashi on Shabbat 103a:7:3; Tosafot on Shabbat 103a:7:2.
- **`l_rav_permit_vs_halacha`** (Rav; raised by the Gemara; outcome answered): `p_rav_intercourse_permit` (yesh in `first_intercourse`, per the Gemara, rejected) vs `p_rav_halacha_yehuda` (ein in `first_intercourse`, per own words, maskana). One end is dropped in the map (`p_rav_intercourse_permit`). Put back into its reading, `p_rav_intercourse_permit` fits with the other rows of that reading (tested on the features that reading names). Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: Rav holds like R. Yehuda; he permits because the act damages. Sources: Ketubot 6a:5; Ketubot 6a:2; Ketubot 6a:3.
- **`l_rav_permit_vs_stopper`** (Rav; raised by the Gemara; outcome answered): `p_rav_intercourse_permit` (yesh in `first_intercourse`, per the Gemara, rejected) vs `p_rav_stopper` (ein in `barrel_stopper`, per the Gemara, maskana) [where psik_reisha is yes]. One end is dropped in the map (`p_rav_intercourse_permit`). Put back into its reading, `p_rav_intercourse_permit` fits with the other rows of that reading (tested on the features that reading names). Features: recorded case values part the two ends on `psik_reisha`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rav_intercourse_permit`, {psik_reisha} fits as recorded. In the whole reading of `p_rav_stopper`, {psik_reisha} fits as recorded. Recorded answer: The stopper is a certain result, which even R. Shimon forbids. Sources: Ketubot 6a:3; Ketubot 6a:2; Ketubot 6a:4.
- **`l_ri_iron_vs_coals`** (R. Yehuda (bar Ilai); raised by Tosafot; outcome answered): `p_yehuda_iron_ri` (split in `iron_lumps`, per Ri (R. Yitzchak of Dampierre), maskana) [plain-text condition, not read: 'forbids an unintended result by Torah law in every prohibition but Shabbat; on Shabbat, which needs a planned labour (מלאכת מחשבת), only rabbinically unless the result is certain, and there is no rabbinic ban in the Temple'] vs `p_yehuda_coals_rav_ashi` (ein in `raking_coals`, per Rav Ashi, maskana). One end is a plain-text split, which the checker cannot place. Recorded answer: On the Ri's reading R. Yehuda forbids an unintended result on Shabbat only rabbinically, yet by Rav Ashi he makes the raker of coals liable to a sin offering; the coals are a certain result, which counts as intended. Sources: Tosafot on Yoma 34b:6:1; Tosafot on Shabbat 41b:2:1; Keritot 20b:4.
- **`l_shimon_coals_vs_bird`** (R. Shimon; raised by Tosafot; outcome answered): `p_shimon_coals_rav_ashi` (yesh in `raking_coals`, per Rav Ashi, maskana) [where question is chatat] vs `p_shimon_bird_rava` (ein in `bird_head`, per Rava, maskana) [where psik_reisha is yes, question is chatat/lechatchila]. A reader's own row replaces one end (`p_shimon_coals_tosafot`). Features: the recorded values do not part the ends. The smallest fill found that would: `bird_head.nicha_lei` = lo_nicha, `raking_coals.nicha_lei` = lo_ichpat (not recorded; other unrecorded values may also part them). Recorded answer: R. Shimon's exemption here rests on a labour not needed for itself, not on the unintended-result rule. Sources: Tosafot on Sukkah 33b:11:1; Keritot 20b:4; Shabbat 75a:6; Shabbat 103a:7; Shabbat 111b:1; Shabbat 133a:3; Sukkah 33b:11; Ketubot 6a:4.
- **`l_shimon_field_vs_bird`** (R. Shimon; raised by the Gemara; outcome answered): `p_shimon_field` (yesh in `weeding_friends_field`, per the Gemara, maskana) [where nicha_lei is lo_ichpat, question is chatat] vs `p_shimon_bird_rava` (ein in `bird_head`, per Rava, maskana) [where psik_reisha is yes, question is chatat/lechatchila]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `bird_head.nicha_lei` = lo_nicha (not recorded; other unrecorded values may also part them). Recorded answer: He weeds in another's field, whose improvement he does not care about. Sources: Shabbat 103a:7; Rashi on Shabbat 103a:7:3; Tosafot on Shabbat 103a:7:2; Shabbat 75a:6; Shabbat 111b:1; Shabbat 133a:3; Sukkah 33b:11; Ketubot 6a:4.
- **`l_shimon_snail_stam_vs_bird`** (R. Shimon; raised by the Gemara; outcome answered): `p_shimon_snail_stam` (yesh in `snail_crushing`, per the Gemara, maskana) [where psik_reisha is yes, nicha_lei is lo_nicha, question is chatat] vs `p_shimon_bird_rava` (ein in `bird_head`, per Rava, maskana) [where psik_reisha is yes, question is chatat/lechatchila]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `bird_head.nicha_lei` = lo_ichpat (not recorded; other unrecorded values may also part them). Recorded answer: He wants the snail alive, for a clearer dye. Sources: Shabbat 75a:6; Shabbat 103a:7; Shabbat 111b:1; Shabbat 133a:3; Sukkah 33b:11; Ketubot 6a:4.
- **`l_yehuda_iron_vs_milah`** (R. Yehuda (bar Ilai); raised by the Gemara; outcome answered): `p_yehuda_iron_abaye` (yesh in `iron_lumps`, per Abaye, maskana) [where law_level is rabbinic] vs `p_yehuda_milah` (ein in `milah_baheret`, per Abaye, maskana). The map records an answer. Features: recorded case values part the two ends on `law_level`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_yehuda_iron_abaye`, {law_level} does not fit. In the whole reading of `p_yehuda_milah`, {law_level} does not fit. Recorded answer: R. Yehuda's ban, for which the verse is needed, holds in the rest of the Torah; tempering here is rabbinic. Sources: Yoma 34b:5; Yoma 34b:4; Yoma 34b:6; Shabbat 133a:3.
- **`l_yirmeya_light_vs_sellers`** (R. Shimon; raised by Rabba; outcome teyuvta): `p_shimon_light_yirmeya` (ein in `drag_light`, per R. Yirmeya Rabba, rejected) vs `p_shimon_sellers` (yesh in `kilayim_sellers`, per Rabba, maskana). One end is dropped in the map (`p_shimon_light_yirmeya`). Put back into its reading, `p_shimon_light_yirmeya` conflicts with that reading unless unknown values are filled (tested on the features that reading names). Features: recorded case values part the two ends on `law_level`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_shimon_light_yirmeya`, {law_level} does not fit. In the whole reading of `p_shimon_sellers`, {law_level} does not fit. Recorded answer: R. Yirmeya Rabba's limit on R. Shimon falls. Sources: Shabbat 29b:11; Shabbat 29b:8.
- **`l_yochanan_shard_vs_nazir`** (R. Yochanan; raised by Rava; outcome answered): `p_yochanan_shard_rava` (ein in `shard_wiping`, per Rava, rejected) vs `p_yochanan_nazir_wash` (yesh in `nazir_washing`, per Rava, maskana). One end is dropped in the map (`p_yochanan_shard_rava`). Put back into its reading, `p_yochanan_shard_rava` conflicts with that reading unless unknown values are filled (the reading names no feature, so tested on the whole schema). Features: the recorded values do not part the ends. The smallest fill found that would: `shard_wiping.psik_reisha` = yes (not recorded; other unrecorded values may also part them). Recorded answer: The ban on the shard is not about hair, so it says nothing about an unintended result. Sources: Shabbat 81b:5.

## 3. Readings with clashing rows

19 readings with rows whose stances clash; 24 hold one stance throughout (or have one row).

### R. Shimon, plain reading, within: First version (Pesachim 25b:8-9)

Frame `r_shimon/plain [First version (Pesachim 25b:8-9)]`. 8 rows count, 12 clashing pairs. Features named in its rows' conditions: `psik_reisha`, `nicha_lei`, `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {psik_reisha, question}: fits as recorded
- {nicha_lei}: fits if filled (6 values): `barrel_stopper.nicha_lei` = nicha, `door_lamp.nicha_lei` = nicha, `drag_heavy.nicha_lei` = lo_ichpat, `drag_light.nicha_lei` = lo_ichpat, `incidental_benefit.nicha_lei` = lo_ichpat, `nazir_washing.nicha_lei` = lo_ichpat
- {psik_reisha, law_level}: fits if filled (2 values): `barrel_stopper.law_level` = rabbinic, `door_lamp.law_level` = rabbinic
- {psik_reisha, avoidable}: fits if filled (4 values): `barrel_stopper.avoidable` = no, `door_lamp.avoidable` = no, `snail_crushing.avoidable` = yes, `weeding_friends_field.avoidable` = yes
- {avoidable, law_level}: fits if filled (7 values): `barrel_stopper.avoidable` = no, `barrel_stopper.law_level` = torah, `door_lamp.avoidable` = no, `door_lamp.law_level` = torah, `nazir_washing.avoidable` = yes, `snail_crushing.avoidable` = yes, `weeding_friends_field.avoidable` = yes

Rows: `p_shimon_benefit_first` (yesh in `incidental_benefit`, per the Gemara, maskana); `p_shimon_field` (yesh in `weeding_friends_field`, per the Gemara, maskana) [where nicha_lei is lo_ichpat, question is chatat]; `p_shimon_heavy` (yesh in `drag_heavy`, per own words, maskana); `p_shimon_lamp` (ein in `door_lamp`, per the Gemara, maskana) [where psik_reisha is yes]; `p_shimon_light` (yesh in `drag_light`, per own words, maskana); `p_shimon_nazir_wash` (yesh in `nazir_washing`, per the Gemara, maskana); `p_shimon_snail_stam` (yesh in `snail_crushing`, per the Gemara, maskana) [where psik_reisha is yes, nicha_lei is lo_nicha, question is chatat]; `p_shimon_stopper` (ein in `barrel_stopper`, per the Gemara, maskana) [where psik_reisha is yes].

Sources: Pesachim 25b:8; Pesachim 25b:9; Shabbat 103a:7; Rashi on Shabbat 103a:7:3; Tosafot on Shabbat 103a:7:2; Beitzah 23b:7; Shabbat 29b:9; Shabbat 120b:5; Nazir 42a:9; Shabbat 75a:6; Shabbat 111b:1; Ketubot 6a:4.

### R. Shimon, plain reading, within: Second version (Pesachim 25b:10)

Frame `r_shimon/plain [Second version (Pesachim 25b:10)]`. 8 rows count, 12 clashing pairs. Features named in its rows' conditions: `psik_reisha`, `nicha_lei`, `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {psik_reisha, question}: fits as recorded
- {nicha_lei}: fits if filled (6 values): `barrel_stopper.nicha_lei` = nicha, `door_lamp.nicha_lei` = nicha, `drag_heavy.nicha_lei` = lo_ichpat, `drag_light.nicha_lei` = lo_ichpat, `incidental_benefit.nicha_lei` = lo_ichpat, `nazir_washing.nicha_lei` = lo_ichpat
- {psik_reisha, law_level}: fits if filled (2 values): `barrel_stopper.law_level` = rabbinic, `door_lamp.law_level` = rabbinic
- {psik_reisha, avoidable}: fits if filled (4 values): `barrel_stopper.avoidable` = no, `door_lamp.avoidable` = no, `snail_crushing.avoidable` = yes, `weeding_friends_field.avoidable` = yes
- {avoidable, law_level}: fits if filled (7 values): `barrel_stopper.avoidable` = no, `barrel_stopper.law_level` = torah, `door_lamp.avoidable` = no, `door_lamp.law_level` = torah, `nazir_washing.avoidable` = yes, `snail_crushing.avoidable` = yes, `weeding_friends_field.avoidable` = yes

Rows: `p_shimon_benefit_second` (yesh in `incidental_benefit`, per the Gemara, maskana); `p_shimon_field` (yesh in `weeding_friends_field`, per the Gemara, maskana) [where nicha_lei is lo_ichpat, question is chatat]; `p_shimon_heavy` (yesh in `drag_heavy`, per own words, maskana); `p_shimon_lamp` (ein in `door_lamp`, per the Gemara, maskana) [where psik_reisha is yes]; `p_shimon_light` (yesh in `drag_light`, per own words, maskana); `p_shimon_nazir_wash` (yesh in `nazir_washing`, per the Gemara, maskana); `p_shimon_snail_stam` (yesh in `snail_crushing`, per the Gemara, maskana) [where psik_reisha is yes, nicha_lei is lo_nicha, question is chatat]; `p_shimon_stopper` (ein in `barrel_stopper`, per the Gemara, maskana) [where psik_reisha is yes].

Sources: Pesachim 25b:10; Shabbat 103a:7; Rashi on Shabbat 103a:7:3; Tosafot on Shabbat 103a:7:2; Beitzah 23b:7; Shabbat 29b:9; Shabbat 120b:5; Nazir 42a:9; Shabbat 75a:6; Shabbat 111b:1; Ketubot 6a:4.

### R. Shimon, as Rabba reads it, with the rows of First version (Pesachim 25b:8-9), paired by the checker

Frame `r_shimon/rabba [First version (Pesachim 25b:8-9)]`. 10 rows count, 16 clashing pairs. Features named in its rows' conditions: `psik_reisha`, `nicha_lei`, `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {psik_reisha, question}: fits as recorded
- {nicha_lei}: fits if filled (8 values): `barrel_stopper.nicha_lei` = nicha, `door_lamp.nicha_lei` = nicha, `drag_heavy.nicha_lei` = lo_ichpat, `drag_light.nicha_lei` = lo_ichpat, `first_intercourse.nicha_lei` = lo_ichpat, `incidental_benefit.nicha_lei` = lo_ichpat, `kilayim_sellers.nicha_lei` = lo_ichpat, `nazir_washing.nicha_lei` = lo_ichpat
- {psik_reisha, law_level}: fits if filled (2 values): `barrel_stopper.law_level` = rabbinic, `door_lamp.law_level` = rabbinic
- {psik_reisha, avoidable}: fits if filled (4 values): `barrel_stopper.avoidable` = no, `door_lamp.avoidable` = no, `snail_crushing.avoidable` = yes, `weeding_friends_field.avoidable` = yes
- {avoidable, law_level}: fits if filled (8 values): `barrel_stopper.avoidable` = no, `barrel_stopper.law_level` = torah, `door_lamp.avoidable` = no, `door_lamp.law_level` = torah, `first_intercourse.avoidable` = yes, `nazir_washing.avoidable` = yes, `snail_crushing.avoidable` = yes, `weeding_friends_field.avoidable` = yes

Rows: `p_shimon_benefit_first` (yesh in `incidental_benefit`, per the Gemara, maskana); `p_shimon_field` (yesh in `weeding_friends_field`, per the Gemara, maskana) [where nicha_lei is lo_ichpat, question is chatat]; `p_shimon_heavy` (yesh in `drag_heavy`, per own words, maskana); `p_shimon_intercourse_rabba` (yesh in `first_intercourse`, per Rabba, maskana); `p_shimon_lamp` (ein in `door_lamp`, per the Gemara, maskana) [where psik_reisha is yes]; `p_shimon_light` (yesh in `drag_light`, per own words, maskana); `p_shimon_nazir_wash` (yesh in `nazir_washing`, per the Gemara, maskana); `p_shimon_sellers` (yesh in `kilayim_sellers`, per Rabba, maskana); `p_shimon_snail_stam` (yesh in `snail_crushing`, per the Gemara, maskana) [where psik_reisha is yes, nicha_lei is lo_nicha, question is chatat]; `p_shimon_stopper` (ein in `barrel_stopper`, per the Gemara, maskana) [where psik_reisha is yes].

Sources: Pesachim 25b:8; Pesachim 25b:9; Shabbat 103a:7; Rashi on Shabbat 103a:7:3; Tosafot on Shabbat 103a:7:2; Beitzah 23b:7; Shabbat 29b:9; Ketubot 6b:9; Shabbat 120b:5; Nazir 42a:9; Shabbat 29b:11; Shabbat 75a:6; Shabbat 111b:1; Ketubot 6a:4.

### R. Shimon, as Rabba reads it, with the rows of Second version (Pesachim 25b:10), paired by the checker

Frame `r_shimon/rabba [Second version (Pesachim 25b:10)]`. 10 rows count, 16 clashing pairs. Features named in its rows' conditions: `psik_reisha`, `nicha_lei`, `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {psik_reisha, question}: fits as recorded
- {nicha_lei}: fits if filled (8 values): `barrel_stopper.nicha_lei` = nicha, `door_lamp.nicha_lei` = nicha, `drag_heavy.nicha_lei` = lo_ichpat, `drag_light.nicha_lei` = lo_ichpat, `first_intercourse.nicha_lei` = lo_ichpat, `incidental_benefit.nicha_lei` = lo_ichpat, `kilayim_sellers.nicha_lei` = lo_ichpat, `nazir_washing.nicha_lei` = lo_ichpat
- {psik_reisha, law_level}: fits if filled (2 values): `barrel_stopper.law_level` = rabbinic, `door_lamp.law_level` = rabbinic
- {psik_reisha, avoidable}: fits if filled (4 values): `barrel_stopper.avoidable` = no, `door_lamp.avoidable` = no, `snail_crushing.avoidable` = yes, `weeding_friends_field.avoidable` = yes
- {avoidable, law_level}: fits if filled (8 values): `barrel_stopper.avoidable` = no, `barrel_stopper.law_level` = torah, `door_lamp.avoidable` = no, `door_lamp.law_level` = torah, `first_intercourse.avoidable` = yes, `nazir_washing.avoidable` = yes, `snail_crushing.avoidable` = yes, `weeding_friends_field.avoidable` = yes

Rows: `p_shimon_benefit_second` (yesh in `incidental_benefit`, per the Gemara, maskana); `p_shimon_field` (yesh in `weeding_friends_field`, per the Gemara, maskana) [where nicha_lei is lo_ichpat, question is chatat]; `p_shimon_heavy` (yesh in `drag_heavy`, per own words, maskana); `p_shimon_intercourse_rabba` (yesh in `first_intercourse`, per Rabba, maskana); `p_shimon_lamp` (ein in `door_lamp`, per the Gemara, maskana) [where psik_reisha is yes]; `p_shimon_light` (yesh in `drag_light`, per own words, maskana); `p_shimon_nazir_wash` (yesh in `nazir_washing`, per the Gemara, maskana); `p_shimon_sellers` (yesh in `kilayim_sellers`, per Rabba, maskana); `p_shimon_snail_stam` (yesh in `snail_crushing`, per the Gemara, maskana) [where psik_reisha is yes, nicha_lei is lo_nicha, question is chatat]; `p_shimon_stopper` (ein in `barrel_stopper`, per the Gemara, maskana) [where psik_reisha is yes].

Sources: Pesachim 25b:10; Shabbat 103a:7; Rashi on Shabbat 103a:7:3; Tosafot on Shabbat 103a:7:2; Beitzah 23b:7; Shabbat 29b:9; Ketubot 6b:9; Shabbat 120b:5; Nazir 42a:9; Shabbat 29b:11; Shabbat 75a:6; Shabbat 111b:1; Ketubot 6a:4.

### R. Shimon, as Rashi reads it, with the rows of First version (Pesachim 25b:8-9), paired by the checker, taking the alternative `p_shimon_snail_rashi`

Frame `r_shimon/rashi [First version (Pesachim 25b:8-9)] #p_shimon_snail_rashi`. 9 rows count, 24 clashing pairs. Features named in its rows' conditions: `psik_reisha`, `nicha_lei`, `question`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {nicha_lei, avoidable}: fits if filled (9 values): `barrel_stopper.nicha_lei` = nicha, `door_lamp.nicha_lei` = nicha, `drag_heavy.nicha_lei` = lo_nicha, `drag_light.nicha_lei` = lo_nicha, `incidental_benefit.nicha_lei` = lo_nicha, `nazir_combing.nicha_lei` = nicha, `nazir_washing.nicha_lei` = lo_nicha, `snail_crushing.avoidable` = no, `weeding_friends_field.avoidable` = yes

Rows: `p_shimon_benefit_first` (yesh in `incidental_benefit`, per the Gemara, maskana); `p_shimon_field` (yesh in `weeding_friends_field`, per the Gemara, maskana) [where nicha_lei is lo_ichpat, question is chatat]; `p_shimon_heavy` (yesh in `drag_heavy`, per own words, maskana); `p_shimon_lamp` (ein in `door_lamp`, per the Gemara, maskana) [where psik_reisha is yes]; `p_shimon_light` (yesh in `drag_light`, per own words, maskana); `p_shimon_nazir_comb_rashi` (ein in `nazir_combing`, per Rashi, maskana) [where psik_reisha is yes]; `p_shimon_nazir_wash` (yesh in `nazir_washing`, per the Gemara, maskana); `p_shimon_snail_rashi` (split in `snail_crushing`, per Rashi, contested) [yesh where nicha_lei is lo_nicha, question is chatat; ein where psik_reisha is yes, nicha_lei is nicha/lo_ichpat]; `p_shimon_stopper` (ein in `barrel_stopper`, per the Gemara, maskana) [where psik_reisha is yes].

Sources: Pesachim 25b:8; Pesachim 25b:9; Shabbat 103a:7; Rashi on Shabbat 103a:7:3; Tosafot on Shabbat 103a:7:2; Beitzah 23b:7; Shabbat 29b:9; Shabbat 120b:5; Rashi on Shabbat 81b:5:3; Nazir 42a:9; Rashi on Shabbat 75a:6:2; Shabbat 111b:1; Ketubot 6a:4.

### R. Shimon, as Rashi reads it, with the rows of First version (Pesachim 25b:8-9), paired by the checker, taking the alternative `p_shimon_snail_stam`

Frame `r_shimon/rashi [First version (Pesachim 25b:8-9)] #p_shimon_snail_stam`. 9 rows count, 18 clashing pairs. Features named in its rows' conditions: `psik_reisha`, `nicha_lei`, `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {psik_reisha, question}: fits as recorded
- {nicha_lei}: fits if filled (7 values): `barrel_stopper.nicha_lei` = nicha, `door_lamp.nicha_lei` = nicha, `drag_heavy.nicha_lei` = lo_ichpat, `drag_light.nicha_lei` = lo_ichpat, `incidental_benefit.nicha_lei` = lo_ichpat, `nazir_combing.nicha_lei` = nicha, `nazir_washing.nicha_lei` = lo_ichpat
- {psik_reisha, law_level}: fits if filled (3 values): `barrel_stopper.law_level` = rabbinic, `door_lamp.law_level` = rabbinic, `nazir_combing.law_level` = rabbinic
- {psik_reisha, avoidable}: fits if filled (5 values): `barrel_stopper.avoidable` = no, `door_lamp.avoidable` = no, `nazir_combing.avoidable` = no, `snail_crushing.avoidable` = yes, `weeding_friends_field.avoidable` = yes
- {avoidable, law_level}: fits if filled (9 values): `barrel_stopper.avoidable` = no, `barrel_stopper.law_level` = torah, `door_lamp.avoidable` = no, `door_lamp.law_level` = torah, `nazir_combing.avoidable` = no, `nazir_combing.law_level` = torah, `nazir_washing.avoidable` = yes, `snail_crushing.avoidable` = yes, `weeding_friends_field.avoidable` = yes

Rows: `p_shimon_benefit_first` (yesh in `incidental_benefit`, per the Gemara, maskana); `p_shimon_field` (yesh in `weeding_friends_field`, per the Gemara, maskana) [where nicha_lei is lo_ichpat, question is chatat]; `p_shimon_heavy` (yesh in `drag_heavy`, per own words, maskana); `p_shimon_lamp` (ein in `door_lamp`, per the Gemara, maskana) [where psik_reisha is yes]; `p_shimon_light` (yesh in `drag_light`, per own words, maskana); `p_shimon_nazir_comb_rashi` (ein in `nazir_combing`, per Rashi, maskana) [where psik_reisha is yes]; `p_shimon_nazir_wash` (yesh in `nazir_washing`, per the Gemara, maskana); `p_shimon_snail_stam` (yesh in `snail_crushing`, per the Gemara, maskana) [where psik_reisha is yes, nicha_lei is lo_nicha, question is chatat]; `p_shimon_stopper` (ein in `barrel_stopper`, per the Gemara, maskana) [where psik_reisha is yes].

Sources: Pesachim 25b:8; Pesachim 25b:9; Shabbat 103a:7; Rashi on Shabbat 103a:7:3; Tosafot on Shabbat 103a:7:2; Beitzah 23b:7; Shabbat 29b:9; Shabbat 120b:5; Rashi on Shabbat 81b:5:3; Nazir 42a:9; Shabbat 75a:6; Shabbat 111b:1; Ketubot 6a:4.

### R. Shimon, as Rashi reads it, with the rows of Second version (Pesachim 25b:10), paired by the checker, taking the alternative `p_shimon_snail_rashi`

Frame `r_shimon/rashi [Second version (Pesachim 25b:10)] #p_shimon_snail_rashi`. 9 rows count, 24 clashing pairs. Features named in its rows' conditions: `psik_reisha`, `nicha_lei`, `question`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {nicha_lei, avoidable}: fits if filled (9 values): `barrel_stopper.nicha_lei` = nicha, `door_lamp.nicha_lei` = nicha, `drag_heavy.nicha_lei` = lo_nicha, `drag_light.nicha_lei` = lo_nicha, `incidental_benefit.nicha_lei` = lo_nicha, `nazir_combing.nicha_lei` = nicha, `nazir_washing.nicha_lei` = lo_nicha, `snail_crushing.avoidable` = no, `weeding_friends_field.avoidable` = yes

Rows: `p_shimon_benefit_second` (yesh in `incidental_benefit`, per the Gemara, maskana); `p_shimon_field` (yesh in `weeding_friends_field`, per the Gemara, maskana) [where nicha_lei is lo_ichpat, question is chatat]; `p_shimon_heavy` (yesh in `drag_heavy`, per own words, maskana); `p_shimon_lamp` (ein in `door_lamp`, per the Gemara, maskana) [where psik_reisha is yes]; `p_shimon_light` (yesh in `drag_light`, per own words, maskana); `p_shimon_nazir_comb_rashi` (ein in `nazir_combing`, per Rashi, maskana) [where psik_reisha is yes]; `p_shimon_nazir_wash` (yesh in `nazir_washing`, per the Gemara, maskana); `p_shimon_snail_rashi` (split in `snail_crushing`, per Rashi, contested) [yesh where nicha_lei is lo_nicha, question is chatat; ein where psik_reisha is yes, nicha_lei is nicha/lo_ichpat]; `p_shimon_stopper` (ein in `barrel_stopper`, per the Gemara, maskana) [where psik_reisha is yes].

Sources: Pesachim 25b:10; Shabbat 103a:7; Rashi on Shabbat 103a:7:3; Tosafot on Shabbat 103a:7:2; Beitzah 23b:7; Shabbat 29b:9; Shabbat 120b:5; Rashi on Shabbat 81b:5:3; Nazir 42a:9; Rashi on Shabbat 75a:6:2; Shabbat 111b:1; Ketubot 6a:4.

### R. Shimon, as Rashi reads it, with the rows of Second version (Pesachim 25b:10), paired by the checker, taking the alternative `p_shimon_snail_stam`

Frame `r_shimon/rashi [Second version (Pesachim 25b:10)] #p_shimon_snail_stam`. 9 rows count, 18 clashing pairs. Features named in its rows' conditions: `psik_reisha`, `nicha_lei`, `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {psik_reisha, question}: fits as recorded
- {nicha_lei}: fits if filled (7 values): `barrel_stopper.nicha_lei` = nicha, `door_lamp.nicha_lei` = nicha, `drag_heavy.nicha_lei` = lo_ichpat, `drag_light.nicha_lei` = lo_ichpat, `incidental_benefit.nicha_lei` = lo_ichpat, `nazir_combing.nicha_lei` = nicha, `nazir_washing.nicha_lei` = lo_ichpat
- {psik_reisha, law_level}: fits if filled (3 values): `barrel_stopper.law_level` = rabbinic, `door_lamp.law_level` = rabbinic, `nazir_combing.law_level` = rabbinic
- {psik_reisha, avoidable}: fits if filled (5 values): `barrel_stopper.avoidable` = no, `door_lamp.avoidable` = no, `nazir_combing.avoidable` = no, `snail_crushing.avoidable` = yes, `weeding_friends_field.avoidable` = yes
- {avoidable, law_level}: fits if filled (9 values): `barrel_stopper.avoidable` = no, `barrel_stopper.law_level` = torah, `door_lamp.avoidable` = no, `door_lamp.law_level` = torah, `nazir_combing.avoidable` = no, `nazir_combing.law_level` = torah, `nazir_washing.avoidable` = yes, `snail_crushing.avoidable` = yes, `weeding_friends_field.avoidable` = yes

Rows: `p_shimon_benefit_second` (yesh in `incidental_benefit`, per the Gemara, maskana); `p_shimon_field` (yesh in `weeding_friends_field`, per the Gemara, maskana) [where nicha_lei is lo_ichpat, question is chatat]; `p_shimon_heavy` (yesh in `drag_heavy`, per own words, maskana); `p_shimon_lamp` (ein in `door_lamp`, per the Gemara, maskana) [where psik_reisha is yes]; `p_shimon_light` (yesh in `drag_light`, per own words, maskana); `p_shimon_nazir_comb_rashi` (ein in `nazir_combing`, per Rashi, maskana) [where psik_reisha is yes]; `p_shimon_nazir_wash` (yesh in `nazir_washing`, per the Gemara, maskana); `p_shimon_snail_stam` (yesh in `snail_crushing`, per the Gemara, maskana) [where psik_reisha is yes, nicha_lei is lo_nicha, question is chatat]; `p_shimon_stopper` (ein in `barrel_stopper`, per the Gemara, maskana) [where psik_reisha is yes].

Sources: Pesachim 25b:10; Shabbat 103a:7; Rashi on Shabbat 103a:7:3; Tosafot on Shabbat 103a:7:2; Beitzah 23b:7; Shabbat 29b:9; Shabbat 120b:5; Rashi on Shabbat 81b:5:3; Nazir 42a:9; Shabbat 75a:6; Shabbat 111b:1; Ketubot 6a:4.

### R. Shimon, as Rav Ashi reads it, with the rows of First version (Pesachim 25b:8-9), paired by the checker

Frame `r_shimon/rav_ashi [First version (Pesachim 25b:8-9)]`. 9 rows count, 14 clashing pairs. Features named in its rows' conditions: `psik_reisha`, `nicha_lei`, `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {psik_reisha, question}: fits as recorded
- {nicha_lei}: fits if filled (7 values): `barrel_stopper.nicha_lei` = nicha, `door_lamp.nicha_lei` = nicha, `drag_heavy.nicha_lei` = lo_ichpat, `drag_light.nicha_lei` = lo_ichpat, `incidental_benefit.nicha_lei` = lo_ichpat, `nazir_washing.nicha_lei` = lo_ichpat, `raking_coals.nicha_lei` = lo_ichpat
- {psik_reisha, law_level}: fits if filled (2 values): `barrel_stopper.law_level` = rabbinic, `door_lamp.law_level` = rabbinic
- {psik_reisha, avoidable}: fits if filled (5 values): `barrel_stopper.avoidable` = yes, `door_lamp.avoidable` = yes, `raking_coals.avoidable` = no, `snail_crushing.avoidable` = no, `weeding_friends_field.avoidable` = no
- {avoidable, law_level}: fits if filled (8 values): `barrel_stopper.avoidable` = no, `barrel_stopper.law_level` = torah, `door_lamp.avoidable` = no, `door_lamp.law_level` = torah, `nazir_washing.avoidable` = yes, `raking_coals.avoidable` = yes, `snail_crushing.avoidable` = yes, `weeding_friends_field.avoidable` = yes

Rows: `p_shimon_benefit_first` (yesh in `incidental_benefit`, per the Gemara, maskana); `p_shimon_coals_rav_ashi` (yesh in `raking_coals`, per Rav Ashi, maskana) [where question is chatat]; `p_shimon_field` (yesh in `weeding_friends_field`, per the Gemara, maskana) [where nicha_lei is lo_ichpat, question is chatat]; `p_shimon_heavy` (yesh in `drag_heavy`, per own words, maskana); `p_shimon_lamp` (ein in `door_lamp`, per the Gemara, maskana) [where psik_reisha is yes]; `p_shimon_light` (yesh in `drag_light`, per own words, maskana); `p_shimon_nazir_wash` (yesh in `nazir_washing`, per the Gemara, maskana); `p_shimon_snail_stam` (yesh in `snail_crushing`, per the Gemara, maskana) [where psik_reisha is yes, nicha_lei is lo_nicha, question is chatat]; `p_shimon_stopper` (ein in `barrel_stopper`, per the Gemara, maskana) [where psik_reisha is yes].

Sources: Pesachim 25b:8; Pesachim 25b:9; Keritot 20b:4; Shabbat 103a:7; Rashi on Shabbat 103a:7:3; Tosafot on Shabbat 103a:7:2; Beitzah 23b:7; Shabbat 29b:9; Shabbat 120b:5; Nazir 42a:9; Shabbat 75a:6; Shabbat 111b:1; Ketubot 6a:4.

### R. Shimon, as Rav Ashi reads it, with the rows of Second version (Pesachim 25b:10), paired by the checker

Frame `r_shimon/rav_ashi [Second version (Pesachim 25b:10)]`. 9 rows count, 14 clashing pairs. Features named in its rows' conditions: `psik_reisha`, `nicha_lei`, `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {psik_reisha, question}: fits as recorded
- {nicha_lei}: fits if filled (7 values): `barrel_stopper.nicha_lei` = nicha, `door_lamp.nicha_lei` = nicha, `drag_heavy.nicha_lei` = lo_ichpat, `drag_light.nicha_lei` = lo_ichpat, `incidental_benefit.nicha_lei` = lo_ichpat, `nazir_washing.nicha_lei` = lo_ichpat, `raking_coals.nicha_lei` = lo_ichpat
- {psik_reisha, law_level}: fits if filled (2 values): `barrel_stopper.law_level` = rabbinic, `door_lamp.law_level` = rabbinic
- {psik_reisha, avoidable}: fits if filled (5 values): `barrel_stopper.avoidable` = yes, `door_lamp.avoidable` = yes, `raking_coals.avoidable` = no, `snail_crushing.avoidable` = no, `weeding_friends_field.avoidable` = no
- {avoidable, law_level}: fits if filled (8 values): `barrel_stopper.avoidable` = no, `barrel_stopper.law_level` = torah, `door_lamp.avoidable` = no, `door_lamp.law_level` = torah, `nazir_washing.avoidable` = yes, `raking_coals.avoidable` = yes, `snail_crushing.avoidable` = yes, `weeding_friends_field.avoidable` = yes

Rows: `p_shimon_benefit_second` (yesh in `incidental_benefit`, per the Gemara, maskana); `p_shimon_coals_rav_ashi` (yesh in `raking_coals`, per Rav Ashi, maskana) [where question is chatat]; `p_shimon_field` (yesh in `weeding_friends_field`, per the Gemara, maskana) [where nicha_lei is lo_ichpat, question is chatat]; `p_shimon_heavy` (yesh in `drag_heavy`, per own words, maskana); `p_shimon_lamp` (ein in `door_lamp`, per the Gemara, maskana) [where psik_reisha is yes]; `p_shimon_light` (yesh in `drag_light`, per own words, maskana); `p_shimon_nazir_wash` (yesh in `nazir_washing`, per the Gemara, maskana); `p_shimon_snail_stam` (yesh in `snail_crushing`, per the Gemara, maskana) [where psik_reisha is yes, nicha_lei is lo_nicha, question is chatat]; `p_shimon_stopper` (ein in `barrel_stopper`, per the Gemara, maskana) [where psik_reisha is yes].

Sources: Pesachim 25b:10; Keritot 20b:4; Shabbat 103a:7; Rashi on Shabbat 103a:7:3; Tosafot on Shabbat 103a:7:2; Beitzah 23b:7; Shabbat 29b:9; Shabbat 120b:5; Nazir 42a:9; Shabbat 75a:6; Shabbat 111b:1; Ketubot 6a:4.

### R. Shimon, as Rava reads it, within: First version (Pesachim 25b:8-9)

Frame `r_shimon/rava [First version (Pesachim 25b:8-9)]`. 10 rows count, 30 clashing pairs. Features named in its rows' conditions: `psik_reisha`, `nicha_lei`, `avoidable`, `question`.
Under those features: fits if filled: `bird_head.nicha_lei` = nicha, `drag_light.nicha_lei` = lo_nicha, `incidental_benefit.nicha_lei` = lo_ichpat, `nazir_washing.nicha_lei` = lo_nicha.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {nicha_lei, avoidable}: fits if filled (9 values): `barrel_stopper.nicha_lei` = nicha, `bird_head.nicha_lei` = nicha, `door_lamp.nicha_lei` = nicha, `drag_heavy.nicha_lei` = lo_ichpat, `drag_light.nicha_lei` = lo_ichpat, `incidental_benefit.nicha_lei` = lo_nicha, `milah_baheret.nicha_lei` = nicha, `nazir_washing.nicha_lei` = lo_ichpat, `snail_crushing.avoidable` = no
- {avoidable, law_level}: fits if filled (9 values): `barrel_stopper.avoidable` = yes, `barrel_stopper.law_level` = torah, `bird_head.avoidable` = yes, `door_lamp.avoidable` = yes, `door_lamp.law_level` = torah, `milah_baheret.avoidable` = yes, `nazir_washing.avoidable` = no, `snail_crushing.avoidable` = no, `weeding_friends_field.avoidable` = no

Rows: `p_shimon_benefit_rava` (split in `incidental_benefit`, per Rava, maskana) [yesh where avoidable is no; ein where avoidable is yes]; `p_shimon_bird_rava` (ein in `bird_head`, per Rava, maskana) [where psik_reisha is yes, question is chatat/lechatchila]; `p_shimon_field` (yesh in `weeding_friends_field`, per the Gemara, maskana) [where nicha_lei is lo_ichpat, question is chatat]; `p_shimon_heavy` (yesh in `drag_heavy`, per own words, maskana); `p_shimon_lamp` (ein in `door_lamp`, per the Gemara, maskana) [where psik_reisha is yes]; `p_shimon_light` (yesh in `drag_light`, per own words, maskana); `p_shimon_milah_rava` (ein in `milah_baheret`, per Rava, maskana) [where psik_reisha is yes]; `p_shimon_nazir_wash` (yesh in `nazir_washing`, per the Gemara, maskana); `p_shimon_snail_stam` (yesh in `snail_crushing`, per the Gemara, maskana) [where psik_reisha is yes, nicha_lei is lo_nicha, question is chatat]; `p_shimon_stopper` (ein in `barrel_stopper`, per the Gemara, maskana) [where psik_reisha is yes].

Sources: Pesachim 25b:9; Shabbat 75a:6; Shabbat 103a:7; Shabbat 111b:1; Shabbat 133a:3; Sukkah 33b:11; Ketubot 6a:4; Rashi on Shabbat 103a:7:3; Tosafot on Shabbat 103a:7:2; Beitzah 23b:7; Shabbat 29b:9; Shabbat 120b:5; Nazir 42a:9.

### R. Shimon, as Rava reads it, with the rows of Second version (Pesachim 25b:10), paired by the checker

Frame `r_shimon/rava [Second version (Pesachim 25b:10)]`. 10 rows count, 24 clashing pairs. Features named in its rows' conditions: `psik_reisha`, `nicha_lei`, `question`.
Under those features: fits if filled: `bird_head.nicha_lei` = nicha.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {nicha_lei}: fits if filled (8 values): `barrel_stopper.nicha_lei` = nicha, `bird_head.nicha_lei` = nicha, `door_lamp.nicha_lei` = nicha, `drag_heavy.nicha_lei` = lo_ichpat, `drag_light.nicha_lei` = lo_ichpat, `incidental_benefit.nicha_lei` = lo_ichpat, `milah_baheret.nicha_lei` = nicha, `nazir_washing.nicha_lei` = lo_ichpat
- {psik_reisha, avoidable}: fits if filled (6 values): `barrel_stopper.avoidable` = no, `bird_head.avoidable` = no, `door_lamp.avoidable` = no, `milah_baheret.avoidable` = no, `snail_crushing.avoidable` = yes, `weeding_friends_field.avoidable` = yes
- {avoidable, law_level}: fits if filled (9 values): `barrel_stopper.avoidable` = no, `barrel_stopper.law_level` = torah, `bird_head.avoidable` = no, `door_lamp.avoidable` = no, `door_lamp.law_level` = torah, `milah_baheret.avoidable` = no, `nazir_washing.avoidable` = yes, `snail_crushing.avoidable` = yes, `weeding_friends_field.avoidable` = yes

Rows: `p_shimon_benefit_second` (yesh in `incidental_benefit`, per the Gemara, maskana); `p_shimon_bird_rava` (ein in `bird_head`, per Rava, maskana) [where psik_reisha is yes, question is chatat/lechatchila]; `p_shimon_field` (yesh in `weeding_friends_field`, per the Gemara, maskana) [where nicha_lei is lo_ichpat, question is chatat]; `p_shimon_heavy` (yesh in `drag_heavy`, per own words, maskana); `p_shimon_lamp` (ein in `door_lamp`, per the Gemara, maskana) [where psik_reisha is yes]; `p_shimon_light` (yesh in `drag_light`, per own words, maskana); `p_shimon_milah_rava` (ein in `milah_baheret`, per Rava, maskana) [where psik_reisha is yes]; `p_shimon_nazir_wash` (yesh in `nazir_washing`, per the Gemara, maskana); `p_shimon_snail_stam` (yesh in `snail_crushing`, per the Gemara, maskana) [where psik_reisha is yes, nicha_lei is lo_nicha, question is chatat]; `p_shimon_stopper` (ein in `barrel_stopper`, per the Gemara, maskana) [where psik_reisha is yes].

Sources: Pesachim 25b:10; Shabbat 75a:6; Shabbat 103a:7; Shabbat 111b:1; Shabbat 133a:3; Sukkah 33b:11; Ketubot 6a:4; Rashi on Shabbat 103a:7:3; Tosafot on Shabbat 103a:7:2; Beitzah 23b:7; Shabbat 29b:9; Shabbat 120b:5; Nazir 42a:9.

### R. Shimon, as Tosafot reads it, with the rows of First version (Pesachim 25b:8-9), paired by the checker

Frame `r_shimon/tosafot [First version (Pesachim 25b:8-9)]`. 7 rows count, 10 clashing pairs. Features named in its rows' conditions: `psik_reisha`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {psik_reisha}: fits as recorded
- {avoidable, law_level}: fits if filled (6 values): `barrel_stopper.avoidable` = no, `barrel_stopper.law_level` = torah, `door_lamp.avoidable` = no, `door_lamp.law_level` = torah, `kettle_hardening.avoidable` = yes, `nazir_washing.avoidable` = yes
- {nicha_lei}: fits if filled (7 values): `barrel_stopper.nicha_lei` = lo_nicha, `door_lamp.nicha_lei` = lo_nicha, `drag_heavy.nicha_lei` = lo_ichpat, `drag_light.nicha_lei` = lo_ichpat, `incidental_benefit.nicha_lei` = lo_ichpat, `kettle_hardening.nicha_lei` = lo_ichpat, `nazir_washing.nicha_lei` = lo_ichpat

Rows: `p_shimon_benefit_first` (yesh in `incidental_benefit`, per the Gemara, maskana); `p_shimon_heavy` (yesh in `drag_heavy`, per own words, maskana); `p_shimon_kettle` (yesh in `kettle_hardening`, per Tosafot, maskana); `p_shimon_lamp` (ein in `door_lamp`, per the Gemara, maskana) [where psik_reisha is yes]; `p_shimon_light` (yesh in `drag_light`, per own words, maskana); `p_shimon_nazir_wash` (yesh in `nazir_washing`, per the Gemara, maskana); `p_shimon_stopper` (ein in `barrel_stopper`, per the Gemara, maskana) [where psik_reisha is yes].

Sources: Pesachim 25b:8; Pesachim 25b:9; Beitzah 23b:7; Shabbat 29b:9; Tosafot on Shabbat 41b:2:1; Shabbat 120b:5; Nazir 42a:9; Shabbat 111b:1; Ketubot 6a:4.

### R. Shimon, as Tosafot reads it, with the rows of Second version (Pesachim 25b:10), paired by the checker

Frame `r_shimon/tosafot [Second version (Pesachim 25b:10)]`. 7 rows count, 10 clashing pairs. Features named in its rows' conditions: `psik_reisha`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {psik_reisha}: fits as recorded
- {avoidable, law_level}: fits if filled (6 values): `barrel_stopper.avoidable` = no, `barrel_stopper.law_level` = torah, `door_lamp.avoidable` = no, `door_lamp.law_level` = torah, `kettle_hardening.avoidable` = yes, `nazir_washing.avoidable` = yes
- {nicha_lei}: fits if filled (7 values): `barrel_stopper.nicha_lei` = lo_nicha, `door_lamp.nicha_lei` = lo_nicha, `drag_heavy.nicha_lei` = lo_ichpat, `drag_light.nicha_lei` = lo_ichpat, `incidental_benefit.nicha_lei` = lo_ichpat, `kettle_hardening.nicha_lei` = lo_ichpat, `nazir_washing.nicha_lei` = lo_ichpat

Rows: `p_shimon_benefit_second` (yesh in `incidental_benefit`, per the Gemara, maskana); `p_shimon_heavy` (yesh in `drag_heavy`, per own words, maskana); `p_shimon_kettle` (yesh in `kettle_hardening`, per Tosafot, maskana); `p_shimon_lamp` (ein in `door_lamp`, per the Gemara, maskana) [where psik_reisha is yes]; `p_shimon_light` (yesh in `drag_light`, per own words, maskana); `p_shimon_nazir_wash` (yesh in `nazir_washing`, per the Gemara, maskana); `p_shimon_stopper` (ein in `barrel_stopper`, per the Gemara, maskana) [where psik_reisha is yes].

Sources: Pesachim 25b:10; Beitzah 23b:7; Shabbat 29b:9; Tosafot on Shabbat 41b:2:1; Shabbat 120b:5; Nazir 42a:9; Shabbat 111b:1; Ketubot 6a:4.

### R. Yehuda (bar Ilai), as Abaye reads it

Frame `r_yehuda/abaye`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `law_level`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {avoidable}: fits if filled (4 values): `grooming_animal.avoidable` = yes, `iron_lumps.avoidable` = no, `kettle_hardening.avoidable` = yes, `milah_baheret.avoidable` = yes
- {nicha_lei}: fits if filled (6 values): `drag_light.nicha_lei` = lo_ichpat, `grooming_animal.nicha_lei` = lo_ichpat, `incidental_benefit.nicha_lei` = lo_ichpat, `iron_lumps.nicha_lei` = lo_nicha, `kettle_hardening.nicha_lei` = lo_ichpat, `milah_baheret.nicha_lei` = lo_ichpat

Rows: `p_yehuda_benefit` (ein in `incidental_benefit`, per the Gemara, maskana); `p_yehuda_grooming` (ein in `grooming_animal`, per the Gemara, maskana); `p_yehuda_iron_abaye` (yesh in `iron_lumps`, per Abaye, maskana) [where law_level is rabbinic]; `p_yehuda_kettle` (ein in `kettle_hardening`, per Abaye, maskana); `p_yehuda_light` (ein in `drag_light`, per the Gemara, maskana); `p_yehuda_milah` (ein in `milah_baheret`, per Abaye, maskana).

Sources: Pesachim 25b:9; Beitzah 23a:13; Yoma 34b:4; Yoma 34b:5; Yoma 34b:6; Shabbat 41b:2; Beitzah 23b:6; Beitzah 23b:4; Shabbat 133a:3.

### R. Yehuda (bar Ilai), as Rashi reads it

Frame `r_yehuda/rashi`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `law_level`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {avoidable, law_level}: fits if filled (2 values): `grooming_animal.avoidable` = yes, `iron_lumps.avoidable` = no
- {nicha_lei, law_level}: fits if filled (3 values): `drag_light.nicha_lei` = lo_nicha, `grooming_animal.nicha_lei` = lo_nicha, `iron_lumps.nicha_lei` = lo_ichpat

Rows: `p_yehuda_benefit` (ein in `incidental_benefit`, per the Gemara, maskana); `p_yehuda_grooming` (ein in `grooming_animal`, per the Gemara, maskana); `p_yehuda_iron_rashi` (split in `iron_lumps`, per Rashi, contested) [yesh where law_level is rabbinic; ein where law_level is torah]; `p_yehuda_light` (ein in `drag_light`, per the Gemara, maskana).

Sources: Pesachim 25b:9; Beitzah 23a:13; Tosafot on Shabbat 41b:2:1; Tosafot on Yoma 34b:6:1; Rashi on Yoma 34b:6:1; Beitzah 23b:6; Beitzah 23b:4.

### R. Yehuda (bar Ilai), as Ulla reads it

Frame `r_yehuda/ulla`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `avoidable`.
Under those features: fits if filled: `grooming_animal.avoidable` = yes.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {avoidable}: fits if filled (1 value): `grooming_animal.avoidable` = yes
- {nicha_lei}: fits if filled (4 values): `drag_heavy.nicha_lei` = lo_ichpat, `drag_light.nicha_lei` = lo_nicha, `grooming_animal.nicha_lei` = lo_nicha, `incidental_benefit.nicha_lei` = lo_nicha

Rows: `p_yehuda_benefit` (ein in `incidental_benefit`, per the Gemara, maskana); `p_yehuda_grooming` (ein in `grooming_animal`, per the Gemara, maskana); `p_yehuda_heavy_ulla` (yesh in `drag_heavy`, per Ulla, maskana) [where avoidable is no]; `p_yehuda_light` (ein in `drag_light`, per the Gemara, maskana).

Sources: Pesachim 25b:9; Beitzah 23a:13; Shabbat 29b:8; Beitzah 23b:6; Beitzah 23b:4.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `psik_reisha`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {psik_reisha}: fits as recorded
- {avoidable, law_level}: fits if filled (4 values): `bird_head.avoidable` = no, `nazir_combing.avoidable` = no, `nazir_combing.law_level` = torah, `nazir_washing.avoidable` = yes
- {nicha_lei}: fits if filled (6 values): `bird_head.nicha_lei` = lo_nicha, `drag_heavy.nicha_lei` = lo_ichpat, `drag_light.nicha_lei` = lo_ichpat, `kilayim_sellers.nicha_lei` = lo_ichpat, `nazir_combing.nicha_lei` = lo_nicha, `nazir_washing.nicha_lei` = lo_ichpat

Rows: `p_rambam_bird` (ein in `bird_head`, per own words, maskana) [where psik_reisha is yes]; `p_rambam_heavy` (yesh in `drag_heavy`, per own words, maskana); `p_rambam_light` (yesh in `drag_light`, per own words, maskana); `p_rambam_nazir_comb` (ein in `nazir_combing`, per own words, maskana) [where psik_reisha is yes]; `p_rambam_nazir_wash` (yesh in `nazir_washing`, per own words, maskana); `p_rambam_sellers` (yesh in `kilayim_sellers`, per own words, maskana).

Sources: Mishneh Torah, Sabbath 1:6; Mishneh Torah, Sabbath 1:5; Mishneh Torah, Nazariteship 5:14; Mishneh Torah, Diverse Species 10:16.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `psik_reisha`, `nicha_lei`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {psik_reisha}: fits as recorded
- {nicha_lei}: fits if filled (3 values): `drag_heavy.nicha_lei` = nicha, `drag_light.nicha_lei` = nicha, `kilayim_sellers.nicha_lei` = nicha
- {avoidable, law_level}: fits if filled (2 values): `flax_stopper.avoidable` = no, `flax_stopper.law_level` = torah *(degenerate)*

Rows: `p_sa_flax` (safek in `flax_stopper`, per own words, maskana) *(model-inferred)* [where psik_reisha is yes, nicha_lei is lo_ichpat/lo_nicha]; `p_sa_heavy` (yesh in `drag_heavy`, per own words, maskana); `p_sa_light` (yesh in `drag_light`, per own words, maskana); `p_sa_sellers` (yesh in `kilayim_sellers`, per own words, maskana).

Sources: Shulchan Arukh, Orach Chayim 320:18; Shulchan Arukh, Orach Chayim 337:1; Shulchan Arukh, Yoreh De'ah 301:6.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `barrel_stopper.nicha_lei` | nicha | 4 | `r_shimon/rashi [First version (Pesachim 25b:8-9)] #p_shimon_snail_rashi`, `r_shimon/rashi [Second version (Pesachim 25b:10)] #p_shimon_snail_rashi`, `r_shimon/rava [First version (Pesachim 25b:8-9)]`, `r_shimon/rava [Second version (Pesachim 25b:10)]` |
| `door_lamp.nicha_lei` | nicha | 4 | `r_shimon/rashi [First version (Pesachim 25b:8-9)] #p_shimon_snail_rashi`, `r_shimon/rashi [Second version (Pesachim 25b:10)] #p_shimon_snail_rashi`, `r_shimon/rava [First version (Pesachim 25b:8-9)]`, `r_shimon/rava [Second version (Pesachim 25b:10)]` |
| `snail_crushing.avoidable` | no | 4 | `r_shimon/rashi [First version (Pesachim 25b:8-9)] #p_shimon_snail_rashi`, `r_shimon/rashi [Second version (Pesachim 25b:10)] #p_shimon_snail_rashi`, `r_shimon/rava [First version (Pesachim 25b:8-9)]`, `l_rashi_snail_vs_field` |
| `grooming_animal.avoidable` | yes | 3 | `r_yehuda/abaye`, `r_yehuda/rashi`, `r_yehuda/ulla` |
| `incidental_benefit.nicha_lei` | lo_nicha | 3 | `r_shimon/rashi [First version (Pesachim 25b:8-9)] #p_shimon_snail_rashi`, `r_shimon/rashi [Second version (Pesachim 25b:10)] #p_shimon_snail_rashi`, `r_shimon/rava [First version (Pesachim 25b:8-9)]` |
| `iron_lumps.avoidable` | no | 3 | `r_yehuda/abaye`, `r_yehuda/rashi`, `l_rashi_iron_vs_dragging` |
| `weeding_friends_field.avoidable` | yes | 3 | `r_shimon/rashi [First version (Pesachim 25b:8-9)] #p_shimon_snail_rashi`, `r_shimon/rashi [Second version (Pesachim 25b:10)] #p_shimon_snail_rashi`, `l_rashi_snail_vs_field` |
| `bird_head.nicha_lei` | lo_nicha | 2 | `l_shimon_coals_vs_bird`, `l_shimon_field_vs_bird` |
| `bird_head.nicha_lei` | nicha | 2 | `r_shimon/rava [First version (Pesachim 25b:8-9)]`, `r_shimon/rava [Second version (Pesachim 25b:10)]` |
| `drag_heavy.nicha_lei` | lo_ichpat | 2 | `r_shimon/rava [First version (Pesachim 25b:8-9)]`, `r_shimon/rava [Second version (Pesachim 25b:10)]` |
| `drag_heavy.nicha_lei` | lo_nicha | 2 | `r_shimon/rashi [First version (Pesachim 25b:8-9)] #p_shimon_snail_rashi`, `r_shimon/rashi [Second version (Pesachim 25b:10)] #p_shimon_snail_rashi` |
| `drag_light.nicha_lei` | lo_ichpat | 2 | `r_shimon/rava [First version (Pesachim 25b:8-9)]`, `r_shimon/rava [Second version (Pesachim 25b:10)]` |
| `drag_light.nicha_lei` | lo_nicha | 2 | `r_shimon/rashi [First version (Pesachim 25b:8-9)] #p_shimon_snail_rashi`, `r_shimon/rashi [Second version (Pesachim 25b:10)] #p_shimon_snail_rashi` |
| `milah_baheret.nicha_lei` | nicha | 2 | `r_shimon/rava [First version (Pesachim 25b:8-9)]`, `r_shimon/rava [Second version (Pesachim 25b:10)]` |
| `nazir_combing.nicha_lei` | nicha | 2 | `r_shimon/rashi [First version (Pesachim 25b:8-9)] #p_shimon_snail_rashi`, `r_shimon/rashi [Second version (Pesachim 25b:10)] #p_shimon_snail_rashi` |
| `nazir_washing.nicha_lei` | lo_ichpat | 2 | `r_shimon/rava [First version (Pesachim 25b:8-9)]`, `r_shimon/rava [Second version (Pesachim 25b:10)]` |
| `nazir_washing.nicha_lei` | lo_nicha | 2 | `r_shimon/rashi [First version (Pesachim 25b:8-9)] #p_shimon_snail_rashi`, `r_shimon/rashi [Second version (Pesachim 25b:10)] #p_shimon_snail_rashi` |
| `bird_head.nicha_lei` | lo_ichpat | 1 | `l_shimon_snail_stam_vs_bird` |
| `incidental_benefit.nicha_lei` | lo_ichpat | 1 | `r_shimon/rava [Second version (Pesachim 25b:10)]` |
| `kettle_hardening.avoidable` | yes | 1 | `r_yehuda/abaye` |
| `milah_baheret.avoidable` | yes | 1 | `r_yehuda/abaye` |
| `raking_coals.nicha_lei` | lo_ichpat | 1 | `l_shimon_coals_vs_bird` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_baraita_lamp` (yesh in `door_lamp`, per the Gemara, rejected) in `baraita_door_lamp/plain` (the reading names no feature, so tested on the whole schema: `psik_reisha`, `nicha_lei`, `avoidable`, `law_level`, `question`): fits with the other rows of that reading. Sources: Shabbat 120b:4.
- `p_rav_intercourse_permit` (yesh in `first_intercourse`, per the Gemara, rejected) in `rav/plain` (tested on the features that reading names: `psik_reisha`): fits with the other rows of that reading. Sources: Ketubot 6a:2; Ketubot 6a:3.
- `p_shimon_intercourse_abaye` (ein in `first_intercourse`, per Abaye, rejected) in `r_shimon/abaye [First version (Pesachim 25b:8-9)]` (tested on the features that reading names: `psik_reisha`, `nicha_lei`, `question`): conflicts with that reading unless unknown values are filled: `drag_heavy.nicha_lei` = lo_nicha, `drag_light.nicha_lei` = lo_nicha, `first_intercourse.nicha_lei` = lo_ichpat, `incidental_benefit.nicha_lei` = lo_nicha, `nazir_washing.nicha_lei` = lo_nicha. Sources: Ketubot 6b:10.
- `p_shimon_light_yirmeya` (ein in `drag_light`, per R. Yirmeya Rabba, rejected) in `r_shimon/r_yirmeya_rabba [First version (Pesachim 25b:8-9)]` (tested on the features that reading names: `psik_reisha`, `nicha_lei`, `question`): conflicts with that reading unless unknown values are filled: `drag_heavy.nicha_lei` = lo_nicha, `drag_light.nicha_lei` = lo_ichpat, `incidental_benefit.nicha_lei` = lo_nicha, `nazir_washing.nicha_lei` = lo_nicha. Sources: Shabbat 29b:8.
- `p_shimon_milah_hava` (yesh in `milah_baheret`, per the Gemara, hava_amina) in `r_shimon/plain [First version (Pesachim 25b:8-9)]` (tested on the features that reading names: `psik_reisha`, `nicha_lei`, `question`): conflicts with that reading unless unknown values are filled: `barrel_stopper.nicha_lei` = lo_nicha, `door_lamp.nicha_lei` = lo_nicha, `milah_baheret.nicha_lei` = lo_ichpat. Sources: Shabbat 133a:2.
- `p_yehuda_nazir_comb_rashi` (ein in `nazir_combing`, per Rashi, rejected) in `r_yehuda/rashi` (tested on the features that reading names: `law_level`): conflicts with that reading unless unknown values are filled: `nazir_combing.law_level` = torah. Sources: Rashi on Nazir 42a:9:1; Nazir 42a:9.
- `p_yochanan_shard_rava` (ein in `shard_wiping`, per Rava, rejected) in `r_yochanan/rava` (the reading names no feature, so tested on the whole schema: `psik_reisha`, `nicha_lei`, `avoidable`, `law_level`, `question`): conflicts with that reading unless unknown values are filled: `shard_wiping.psik_reisha` = yes. Sources: Shabbat 81b:5.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'forbids an unintended result by Torah law in every prohibition but Shabbat; on Shabbat, which needs a planned labour (מלאכת מחשבת), only rabbinically unless the result is certain, and there is no rabbinic ban in the Temple': `p_yehuda_iron_ri`.
- `l_rav_permit_vs_halacha` (no feature parts it). Recorded answer: Rav holds like R. Yehuda; he permits because the act damages.
