# Logic check for אין איסור חל על איסור (`issur_al_issur`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `kind`, what kind of ban is the second? (plain: none of the three: later, no wider, adding nothing (איסור גרידא); kolel: wider: it takes in something that was permitted (איסור כולל); mosif: adding: it forbids the same thing in more ways or to more people (איסור מוסיף); together: it comes at the same moment as the first (איסור בת אחת)), `weight`, the second ban against the first (graver: graver than the first (חמור על קל); lighter: lighter than the first (קל על חמור); same: no graver than the first), `source`, where the second ban comes from (of_itself: it comes of itself (איסור הבא מאליו); by_word: from his own word, such as an oath (איסור הבא על ידי עצמו)), `field`, holy things or not (holy: an offering (קדשים); other: nothing of an offering is in the case).

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

- **Meiri (R. Menachem HaMeiri), plain reading**: `p_meiri_mil` (yesh) against `p_meiri_sister` (ein). Rows: `p_meiri_mil` (yesh in `mother_in_law_then_married`, per own words, maskana) [plain-text condition, not read: 'It adds to the first ban (mosif). For lashes and offerings; for death he is judged by the graver.']; `p_meiri_sister` (ein in `widowed_sister`, per own words, maskana). Sources: Meiri on Yevamot 32a:5; Meiri on Kiddushin 77b:3.
- **R. Yose, as Rav Ashi reads it, taking the alternative `p_yose_service_ashi`**: `p_yose_service_ashi` (ein) against `p_yose_service_once` (yesh). Rows: `p_yose_service_ashi` (ein in `unfit_service`, per Rav Ashi, maskana) [plain-text condition, not read: 'The baraita only counts bans, not offerings or lashes. They count for one end: to bury him among the utterly wicked.']; `p_yose_service_once` (yesh in `unfit_service`, per the Gemara, maskana) [plain-text condition, not read: 'Both bans come at once (bat achat). Such as one who came of age on Shabbat.']. Sources: Yevamot 33b:3; Yevamot 33b:8; Yevamot 33a:4; Yevamot 33b:4.

The readings below pair a reader with a branch on which he has no row of his own: the pairing is the checker's, not the reader's.

- **R. Yochanan, as R. Abahu reads it, with the rows of First account (Chullin 103a:12-13), paired by the checker, taking the alternative `p_fat_two_1`**: `p_yochanan_fat_three` (yesh) against `p_fat_two_1` (ein). Rows: `p_fat_two_1` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban comes only when it is cut off, and does not take effect on the two others.']; `p_yochanan_fat_three` (yesh in `fat_of_living_terefa`, per R. Abahu, contested) [plain-text condition, not read: 'He is liable for all three.']. Sources: Chullin 103a:13; Chullin 103a:11.
- **R. Yochanan, as R. Abahu reads it, with the rows of Second account (Chullin 103a:14), paired by the checker, taking the alternative `p_fat_two_2`**: `p_yochanan_fat_three` (yesh) against `p_fat_two_2` (ein). Rows: `p_fat_two_2` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban does not take effect on those of fat and terefa.']; `p_yochanan_fat_three` (yesh in `fat_of_living_terefa`, per R. Abahu, contested) [plain-text condition, not read: 'He is liable for all three.']. Sources: Chullin 103a:14; Chullin 103a:11.
- **R. Yochanan, as R. Abahu reads it, with the rows of Third account (Chullin 103a:15-103b:1), paired by the checker, taking the alternative `p_fat_two_3`**: `p_yochanan_fat_three` (yesh) against `p_fat_two_3` (ein). Rows: `p_fat_two_3` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of fat, which was permitted out of its own rule, but not on that of the limb, which never was.']; `p_yochanan_fat_three` (yesh in `fat_of_living_terefa`, per R. Abahu, contested) [plain-text condition, not read: 'He is liable for all three.']. Sources: Chullin 103a:15; Chullin 103a:17; Chullin 103a:11.
- **R. Yochanan, as R. Chiya b. Abba reads it, with the rows of First account (Chullin 103a:12-13), paired by the checker, taking the alternative `p_fat_three_1`**: `p_yochanan_fat_two` (ein) against `p_fat_three_1` (yesh). Rows: `p_fat_three_1` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'All come at once (bat achat). It became terefa as most of it was born, and a living animal's limbs already bear their ban.']; `p_yochanan_fat_two` (ein in `fat_of_living_terefa`, per R. Chiya b. Abba, contested) [plain-text condition, not read: 'He is liable for two of the three.']. Sources: Chullin 103a:12; Chullin 103a:11.
- **R. Yochanan, as R. Chiya b. Abba reads it, with the rows of Second account (Chullin 103a:14), paired by the checker, taking the alternative `p_fat_three_2`**: `p_yochanan_fat_two` (ein) against `p_fat_three_2` (yesh). Rows: `p_fat_three_2` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban takes effect on those of fat and terefa.']; `p_yochanan_fat_two` (ein in `fat_of_living_terefa`, per R. Chiya b. Abba, contested) [plain-text condition, not read: 'He is liable for two of the three.']. Sources: Chullin 103a:14; Chullin 103a:11.
- **R. Yochanan, as R. Chiya b. Abba reads it, with the rows of Third account (Chullin 103a:15-103b:1), paired by the checker, taking the alternative `p_fat_three_3`**: `p_yochanan_fat_two` (ein) against `p_fat_three_3` (yesh). Rows: `p_fat_three_3` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb, as a verse lets it take effect on that of fat.']; `p_yochanan_fat_two` (ein in `fat_of_living_terefa`, per R. Chiya b. Abba, contested) [plain-text condition, not read: 'He is liable for two of the three.']. Sources: Chullin 103a:15; Chullin 103a:16; Chullin 103a:11.
- **R. Yochanan, as Tosafot reads it, with the rows of First account (Chullin 103a:12-13), paired by the checker, taking the alternative `p_fat_three_1`**: `p_yochanan_limb_tos` (ein) against `p_yochanan_limb_2` (yesh). Rows: `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_tos` (ein in `limb_of_terefa`, per Tosafot, maskana) [where kind is plain/kolel/mosif]. Sources: Chullin 103a:6; Tosafot on Chullin 103a:4:1.
- **R. Yochanan, as Tosafot reads it, with the rows of First account (Chullin 103a:12-13), paired by the checker, taking the alternative `p_fat_two_1`**: `p_yochanan_limb_tos` (ein) against `p_yochanan_limb_2` (yesh). Rows: `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_tos` (ein in `limb_of_terefa`, per Tosafot, maskana) [where kind is plain/kolel/mosif]. Sources: Chullin 103a:6; Tosafot on Chullin 103a:4:1.
- **R. Yochanan, as Tosafot reads it, with the rows of Second account (Chullin 103a:14), paired by the checker, taking the alternative `p_fat_three_2`**: `p_yochanan_limb_tos` (ein) against `p_yochanan_limb_2` (yesh). Rows: `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_tos` (ein in `limb_of_terefa`, per Tosafot, maskana) [where kind is plain/kolel/mosif]. Sources: Chullin 103a:6; Tosafot on Chullin 103a:4:1.
- **R. Yochanan, as Tosafot reads it, with the rows of Second account (Chullin 103a:14), paired by the checker, taking the alternative `p_fat_two_2`**: `p_yochanan_limb_tos` (ein) against `p_yochanan_limb_2` (yesh). Rows: `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_tos` (ein in `limb_of_terefa`, per Tosafot, maskana) [where kind is plain/kolel/mosif]. Sources: Chullin 103a:6; Tosafot on Chullin 103a:4:1.
- **R. Yochanan, as Tosafot reads it, with the rows of Third account (Chullin 103a:15-103b:1), paired by the checker, taking the alternative `p_fat_three_3`**: `p_yochanan_limb_tos` (ein) against `p_yochanan_limb_2` (yesh). Rows: `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_tos` (ein in `limb_of_terefa`, per Tosafot, maskana) [where kind is plain/kolel/mosif]. Sources: Chullin 103a:6; Tosafot on Chullin 103a:4:1.
- **R. Yochanan, as Tosafot reads it, with the rows of Third account (Chullin 103a:15-103b:1), paired by the checker, taking the alternative `p_fat_two_3`**: `p_yochanan_limb_tos` (ein) against `p_yochanan_limb_2` (yesh). Rows: `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_tos` (ein in `limb_of_terefa`, per Tosafot, maskana) [where kind is plain/kolel/mosif]. Sources: Chullin 103a:6; Tosafot on Chullin 103a:4:1.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_galili_galili`** (R. Yose HaGelili; raised by the Gemara; outcome answered): `p_galili_impure` (ein in `impure_ate_impure`, per Rava, maskana) [plain-text condition, not read: 'Not in a wider ban (kolel): 'we do not say since'. Whether the man's impurity is the graver ban here is left open (Chullin 101a:13-14).'] vs `p_galili_olah` (yesh in `sinew_olah`, per Rava, maskana) [where kind is kolel, weight is graver]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `impure_ate_impure.weight` = lighter (not recorded; other unrecorded values may also part them). Recorded answer: So the second ban here may not be the graver one. Sources: Chullin 101a:13; Chullin 101a:8; Chullin 101a:12; Chullin 101a:6; Chullin 101a:7.
- **`l_rambam_milk_benefit`** (Rambam (Mishneh Torah); raised by Lechem Mishneh (R. Avraham di Boton); outcome answered): `p_rambam_milk` (ein in `dead_meat_in_milk`, per own words, maskana) [where kind is plain] vs `p_rambam_eating` (yesh in `four_offerings`, per own words, maskana) [where kind is kolel/mosif/together]. The map records an answer. Features: recorded case values and the rows' structured conditions part the two ends on `kind`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rambam_milk`, {kind} fits if unknown values are filled. In the whole reading of `p_rambam_eating`, {kind} fits if unknown values are filled. Recorded answer: One is not lashed for benefit from meat in milk, so that light ban cannot bring in the ban on eating, for which one is lashed. He ends: 'and this is forced.' Sources: Lechem Mishneh on Mishneh Torah, Forbidden Foods 9:6:3; Mishneh Torah, Forbidden Foods 9:6; Mishneh Torah, Forbidden Foods 14:18; Mishneh Torah, Forbidden Foods 14:19.
- **`l_shimon_fat_yk`** (R. Shimon; raised by Rava; outcome answered): `p_shimon_fat_holy` (yesh in `fat_of_offering`, per the Gemara, contested) [where field is holy] vs `p_shimon_yk_grave` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [plain-text condition, not read: 'Not even a graver ban on a lighter one.']. The map records an answer. Features: recorded case values part the two ends on `field`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_shimon_fat_holy`, {field} does not fit. In the whole reading of `p_shimon_yk_grave`, {field} does not fit. Recorded answer: Holy things are an exception. Sources: Keritot 23a:14; Keritot 23a:15; Keritot 23a:18; Keritot 23b:8; Keritot 23a:17.
- **`l_shmuel_rule_verse`** (Shmuel; raised by the Gemara; outcome answered): `p_shmuel_milk` (yesh in `dead_meat_in_milk`, per the Gemara, contested) vs `p_shmuel_teruma_verse` (ein in `impure_teruma`, per the Gemara, contested) [plain-text condition, not read: 'A verse excludes it here. Elsewhere one ban does take effect on another.']. The map records an answer. Features: recorded case values part the two ends on `kind`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_shmuel_milk`, {kind} fits as recorded. In the whole reading of `p_shmuel_teruma_verse`, {kind} fits as recorded. Recorded answer: Impure teruma is the exception. The third answer: that ruling is his teacher's, not his own. Sources: Chullin 113b:9; Chullin 113b:8; Chullin 113b:10.
- **`l_shmuel_verse_rule`** (Shmuel; raised by the Gemara; outcome answered): `p_shmuel_milk_verse` (yesh in `dead_meat_in_milk`, per the Gemara, contested) [plain-text condition, not read: 'A verse says so for meat in milk. Elsewhere one ban does not take effect on another.'] vs `p_shmuel_teruma_rule` (ein in `impure_teruma`, per the Gemara, contested) [plain-text condition, not read: 'Unless a verse says so, as it does for meat in milk.']. The map records an answer. Features: recorded case values part the two ends on `kind`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_shmuel_milk_verse`, {kind} fits as recorded. In the whole reading of `p_shmuel_teruma_rule`, {kind} fits as recorded. Recorded answer: Meat in milk is the exception. Sources: Chullin 113b:9; Chullin 113b:10.
- **`l_yehuda_yehuda`** (R. Yehuda (bar Ilai); raised by the Gemara; outcome answered): `p_yehuda_sinew` (yesh in `sinew_impure`, per the Gemara, maskana) [where weight is graver] vs `p_yehuda_plain` (ein in `plain_ban`, per the Gemara, maskana) [plain-text condition, not read: 'Unless the second ban is graver, as the sinew's is: it bound the sons of Noah too (Chullin 100b:13).']. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `sinew_impure.kind` = kolel (not recorded; other unrecorded values may also part them). Recorded answer: The sinew is an exception because its ban also bound the sons of Noah. Sources: Chullin 100b:4; Chullin 100b:13; Chullin 100b:5.
- **`l_yochanan_limb_oath`** (R. Yochanan; raised by Tosafot; outcome answered): `p_yochanan_limb_tos` (ein in `limb_of_terefa`, per Tosafot, maskana) [where kind is plain/kolel/mosif] vs `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]. The map records an answer. Features: recorded case values part the two ends on `source`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_yochanan_limb_tos`, {source} does not fit. In the whole reading of `p_yochanan_oath`, {source} does not fit. Recorded answer: He explained the Mishna by a wider ban, but does not hold so himself. Sources: Tosafot on Chullin 103a:4:1; Jerusalem Talmud Shevuot 3:3:2.
- **`l_yose_ada`** (R. Yose; raised by Rav Ada b. Ahavah (before Rava); outcome answered): `p_yose_living_first_abbahu` (yesh in `wifes_sister_then_brother`, per R. Abahu, maskana) [where kind is mosif] vs `p_yose_mil_plain` (ein in `mother_in_law_then_married`, per the Gemara, rejected). One end is dropped in the map (`p_yose_mil_plain`). Put back into its reading, `p_yose_mil_plain` fits with the other rows of that reading (tested on the features that reading names). Features: the recorded values do not part the ends. The smallest fill found that would: `wifes_sister_then_brother.weight` = graver (not recorded; other unrecorded values may also part them). Recorded answer: The second ban did take effect, but a man is not put to death twice. Sources: Sanhedrin 81a:13; Sanhedrin 81a:14; Yevamot 32b:1; Yevamot 32b:2; Yevamot 32a:12; Yevamot 32a:13.
- **`l_yose_kolel`** (R. Yose; raised by Ri (R. Yitzchak of Dampierre); outcome answered): `p_yose_service` (yesh in `unfit_service`, per the Gemara, maskana) [where kind is kolel/together] vs `p_yose_married_first` (ein in `married_then_mother_in_law`, per the Gemara, maskana). The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `married_then_mother_in_law.kind` = mosif (not recorded; other unrecorded values may also part them). Recorded answer: The Ri: on the account that R. Yose accepts a wider ban, it must be of one name. His wife's kin are forbidden under several names; the priest's food and service are both called 'drawing near'. Sources: Tosafot on Yevamot 32b:4:1; Yevamot 33b:3; Yevamot 33b:4; Yevamot 32a:13; Keritot 14b:9; Keritot 14b:11.
- **`l_yose_kolel_ritva`** (R. Yose; raised by Ritva (R. Yom Tov b. Avraham); outcome answered): `p_yose_service` (yesh in `unfit_service`, per the Gemara, maskana) [where kind is kolel/together] vs `p_yose_married_first_ritva` (ein in `married_then_mother_in_law`, per Ritva (R. Yom Tov b. Avraham), maskana) [plain-text condition, not read: 'Not in a wider ban (kolel), even a graver one.']. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `married_then_mother_in_law.kind` = mosif (not recorded; other unrecorded values may also part them). Recorded answer: The answer he prefers: R. Chiya sets that baraita where his wife has no other kin, so the ban of a mother-in-law is not a wider one. Sources: Ritva on Yevamot 33a:2; Yevamot 33b:3; Yevamot 33b:4; Ritva on Chullin 101a:2.
- **`l_yose_yose`** (R. Yose; raised by the Gemara; outcome answered): `p_yose_fathers_wife` (yesh in `fathers_wife`, per R. Abahu, maskana) [where kind is mosif] vs `p_yose_married_first` (ein in `married_then_mother_in_law`, per the Gemara, maskana). The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `married_then_mother_in_law.kind` = kolel (not recorded; other unrecorded values may also part them). Recorded answer: In that baraita the later ban adds nothing; here it does. Sources: Keritot 14b:9; Keritot 14b:4; Keritot 14b:12; Keritot 14b:13; Yevamot 32a:13; Keritot 14b:11.
- **`l_yose_yose_yevamot`** (R. Yose; raised by the Gemara; outcome answered): `p_yose_dead_first_plain` (yesh in `brothers_wife_then_sister`, per the Gemara, rejected) vs `p_yose_married_first` (ein in `married_then_mother_in_law`, per the Gemara, maskana). One end is dropped in the map (`p_yose_dead_first_plain`). Put back into its reading, `p_yose_dead_first_plain` conflicts with that reading unless unknown values are filled (tested on the features that reading names). Features: the recorded values do not part the ends. The smallest fill found that would: `married_then_mother_in_law.kind` = mosif (not recorded; other unrecorded values may also part them). Recorded answer: R. Abahu first answered that R. Yose accepts a ban that adds. That does not explain the brother who married first and died, and Rava gives this answer in its place. Sources: Yevamot 32a:12; Yevamot 32a:13; Yevamot 32a:8; Keritot 14b:9; Keritot 14b:11.

## 3. Readings with clashing rows

77 readings with rows whose stances clash; 45 hold one stance throughout (or have one row).

### Baraita, Kiddushin 77a, as Rava reads it

Frame `baraita_kiddushin_77a/rava`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `kind`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits as recorded
- {weight}: fits if filled (2 values): `widow_in_order.weight` = graver, `widow_reversed.weight` = lighter

Rows: `p_baraita_order` (yesh in `widow_in_order`, per Rava, maskana) [where kind is mosif]; `p_baraita_reversed` (ein in `widow_reversed`, per Rava, maskana) [where kind is plain].

Sources: Kiddushin 77a:17; Kiddushin 77b:6.

### Sages against R. Meir (Chullin 101a), plain reading

Frame `chachamim_chullin_101a/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `kind`, `weight`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {weight}: fits as recorded
- {field}: fits if filled (1 value): `sinew_olah.field` = holy

Rows: `p_sages_olah` (yesh in `sinew_olah`, per the Gemara, maskana) [where kind is kolel, weight is graver]; `p_sages_sinew` (ein in `sinew_carcass`, per the Gemara, maskana) [where kind is plain/kolel, weight is same/lighter].

Sources: Chullin 101a:5; Chullin 101a:6; Chullin 101a:4.

### Meiri (R. Menachem HaMeiri), plain reading

Frame `meiri/plain`. 15 rows count, 54 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_meiri_loaf` (ein in `same_loaf`, per own words, maskana) [plain-text condition, not read: 'As long as the first oath stands. The second one hangs and waits, and takes effect at once if the first is released.']; `p_meiri_married_first` (yesh in `married_then_mother_in_law`, per own words, maskana) [plain-text condition, not read: 'It is a wider ban (kolel).']; `p_meiri_matza` (yesh in `oath_against_commandment`, per own words, maskana) [plain-text condition, not read: 'A wider ban (kolel), against a positive commandment by sitting still, when he did not name the thing of the commandment itself. An oath to eat carcass does not take effect even so.']; `p_meiri_mil` (yesh in `mother_in_law_then_married`, per own words, maskana) [plain-text condition, not read: 'It adds to the first ban (mosif). For lashes and offerings; for death he is judged by the graver.']; `p_meiri_milk` (ein in `dead_meat_in_milk`, per own words, maskana) [where kind is plain]; `p_meiri_nazirite` (yesh in `oath_then_nazirite`, per own words, maskana) [plain-text condition, not read: 'He had sworn to drink, and naziriteship is a wider ban (kolel).']; `p_meiri_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_meiri_olah` (yesh in `sinew_olah`, per own words, maskana) [plain-text condition, not read: 'It adds a ban on benefit (mosif); in offerings that are eaten, it adds or is wider (kolel).']; `p_meiri_plain` (ein in `plain_ban`, per own words, maskana) [where kind is plain]; `p_meiri_reversed` (ein in `widow_reversed`, per own words, maskana) [plain-text condition, not read: 'The second ban adds nothing to the first.']; `p_meiri_service` (yesh in `unfit_service`, per own words, maskana) [plain-text condition, not read: 'It is a wider ban (kolel).']; `p_meiri_shabbat` (yesh in `shabbat_yom_kippur`, per own words, maskana) [plain-text condition, not read: 'Both bans come at once (bat achat).']; `p_meiri_sister` (ein in `widowed_sister`, per own words, maskana); `p_meiri_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain]; `p_meiri_yk` (yesh in `carcass_yom_kippur`, per own words, maskana) [plain-text condition, not read: 'It adds karet (mosif), and it is wider (kolel).'].

Sources: Meiri on Shevuot 27b:5; Meiri on Nedarim 18a:2; Meiri on Yevamot 32a:5; Meiri on Shevuot 25a:6; Meiri on Chullin 113b:2; Meiri on Shevuot 24b:2; Meiri on Chullin 89b:10; Meiri on Chullin 89b:8; Meiri on Kiddushin 77b:3; Meiri on Yevamot 33a:1; Meiri on Chullin 101a:2; Meiri on Chullin 101b:1; Meiri on Shevuot 21b:2; Meiri on Kiddushin 77b:4; Meiri on Pesachim 36a:1.

### R. Meir, plain reading

Frame `r_meir/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `daughter_and_sister.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (1 value): `daughter_and_sister.kind` = kolel
- {weight}: fits if filled (3 values): `daughter_and_sister.weight` = lighter, `four_offerings.weight` = lighter, `plain_ban.weight` = graver

Rows: `p_meir_daughter` (yesh in `daughter_and_sister`, per the Gemara, maskana) [plain-text condition, not read: 'Both come at once (bat achat), as daughter and sister do, or the later one adds (mosif). A plain one does not take effect.']; `p_meir_eating` (yesh in `four_offerings`, per the Gemara, maskana) [where kind is kolel/mosif]; `p_meir_plain` (ein in `plain_ban`, per the Gemara, maskana) [where kind is plain].

Sources: Keritot 14b:1; Keritot 14b:2; Keritot 14a:1.

### R. Meir, as Rav reads it

Frame `r_meir/rav`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `daughter_and_sister.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (1 value): `daughter_and_sister.kind` = kolel
- {weight}: fits if filled (4 values): `daughter_and_sister.weight` = graver, `exchanged_brides.weight` = graver, `four_offerings.weight` = graver, `plain_ban.weight` = lighter

Rows: `p_meir_brides` (yesh in `exchanged_brides`, per Rav, maskana) [where kind is kolel/mosif/together]; `p_meir_daughter` (yesh in `daughter_and_sister`, per the Gemara, maskana) [plain-text condition, not read: 'Both come at once (bat achat), as daughter and sister do, or the later one adds (mosif). A plain one does not take effect.']; `p_meir_eating` (yesh in `four_offerings`, per the Gemara, maskana) [where kind is kolel/mosif]; `p_meir_olah` (yesh in `sinew_olah`, per Rav, maskana) [where kind is kolel/mosif]; `p_meir_plain` (ein in `plain_ban`, per the Gemara, maskana) [where kind is plain]; `p_meir_sinew` (yesh in `sinew_carcass`, per Rav, maskana) [where kind is kolel/mosif].

Sources: Yevamot 34a:2; Yevamot 34a:4; Keritot 14b:1; Keritot 14b:2; Keritot 14a:1; Chullin 101a:4; Chullin 101a:5.

### R. Meir, as Ritva (R. Yom Tov b. Avraham) reads it

Frame `r_meir/ritva`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `daughter_and_sister.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (1 value): `daughter_and_sister.kind` = kolel
- {weight}: fits if filled (3 values): `daughter_and_sister.weight` = graver, `four_offerings.weight` = graver, `plain_ban.weight` = lighter

Rows: `p_meir_daughter` (yesh in `daughter_and_sister`, per the Gemara, maskana) [plain-text condition, not read: 'Both come at once (bat achat), as daughter and sister do, or the later one adds (mosif). A plain one does not take effect.']; `p_meir_eating` (yesh in `four_offerings`, per the Gemara, maskana) [where kind is kolel/mosif]; `p_meir_plain` (ein in `plain_ban`, per the Gemara, maskana) [where kind is plain]; `p_ritva_eating` (yesh in `four_offerings`, per Ritva (R. Yom Tov b. Avraham), maskana) [plain-text condition, not read: 'A wider ban, or one that adds.'].

Sources: Keritot 14b:1; Keritot 14b:2; Keritot 14a:1; Ritva on Shevuot 24b:3.

### R. Shimon, plain reading, taking the alternative `p_shimon_fat_holy`

Frame `r_shimon/plain #p_shimon_fat_holy`. 9 rows count, 20 clashing pairs. Features named in its rows' conditions: `kind`, `field`.
Under those features: fits if filled: `fat_of_offering.kind` = mosif, `oath_then_nazirite.kind` = together.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_offering.kind` = together, `oath_then_nazirite.kind` = together
- {weight}: fits if filled (7 values): `exchanged_brides.weight` = lighter, `fat_of_offering.weight` = lighter, `melika.weight` = lighter, `oath_then_nazirite.weight` = lighter, `oath_wider.weight` = graver, `unfit_service.weight` = graver, `wifes_sister_then_brother.weight` = graver

Rows: `p_shimon_brides` (yesh in `exchanged_brides`, per the Gemara, contested) [where kind is together]; `p_shimon_fat_holy` (yesh in `fat_of_offering`, per the Gemara, contested) [where field is holy]; `p_shimon_living_first` (ein in `wifes_sister_then_brother`, per the Gemara, maskana); `p_shimon_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_shimon_nazirite` (yesh in `oath_then_nazirite`, per the Gemara, maskana) [plain-text condition, not read: 'A verse says so: 'from wine and strong drink he shall abstain'. He had sworn to drink.']; `p_shimon_oath` (ein in `oath_wider`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_service` (ein in `unfit_service`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk_grave` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [plain-text condition, not read: 'Not even a graver ban on a lighter one.'].

Sources: Yevamot 34a:9; Yevamot 34a:10; Keritot 23a:18; Keritot 23b:8; Yevamot 32a:8; Yevamot 32a:9; Yevamot 32b:2; Yevamot 33b:3; Yevamot 33b:4; Nazir 3b:12; Nazir 4a:2; Shevuot 24a:3; Nazir 4a:6; Keritot 23a:17.

### R. Shimon, plain reading, taking the alternative `p_shimon_fat_not`

Frame `r_shimon/plain #p_shimon_fat_not`. 9 rows count, 18 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_offering.kind` = kolel, `oath_then_nazirite.kind` = together.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_offering.kind` = kolel, `oath_then_nazirite.kind` = together
- {weight}: fits if filled (7 values): `exchanged_brides.weight` = lighter, `fat_of_offering.weight` = graver, `melika.weight` = lighter, `oath_then_nazirite.weight` = lighter, `oath_wider.weight` = graver, `unfit_service.weight` = graver, `wifes_sister_then_brother.weight` = graver

Rows: `p_shimon_brides` (yesh in `exchanged_brides`, per the Gemara, contested) [where kind is together]; `p_shimon_fat_not` (ein in `fat_of_offering`, per the Gemara, contested) [plain-text condition, not read: 'Not even in holy things, unless both come at once (bat achat).']; `p_shimon_living_first` (ein in `wifes_sister_then_brother`, per the Gemara, maskana); `p_shimon_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_shimon_nazirite` (yesh in `oath_then_nazirite`, per the Gemara, maskana) [plain-text condition, not read: 'A verse says so: 'from wine and strong drink he shall abstain'. He had sworn to drink.']; `p_shimon_oath` (ein in `oath_wider`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_service` (ein in `unfit_service`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk_grave` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [plain-text condition, not read: 'Not even a graver ban on a lighter one.'].

Sources: Yevamot 34a:9; Yevamot 34a:10; Keritot 23b:7; Keritot 23b:8; Keritot 23b:10; Yevamot 32a:8; Yevamot 32a:9; Yevamot 32b:2; Yevamot 33b:3; Yevamot 33b:4; Nazir 3b:12; Nazir 4a:2; Shevuot 24a:3; Nazir 4a:6; Keritot 23a:17.

### R. Shimon, as R. Zeira reads it, taking the alternative `p_shimon_fat_holy`

Frame `r_shimon/r_zeira #p_shimon_fat_holy`. 7 rows count, 12 clashing pairs. Features named in its rows' conditions: `kind`, `field`.
Under those features: fits if filled: `fat_of_offering.kind` = mosif, `oath_then_nazirite.kind` = together.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_offering.kind` = together, `oath_then_nazirite.kind` = together
- {weight}: fits if filled (7 values): `exchanged_brides.weight` = lighter, `fat_of_offering.weight` = lighter, `melika.weight` = lighter, `oath_then_nazirite.weight` = lighter, `oath_wider.weight` = graver, `unfit_service.weight` = graver, `wifes_sister_then_brother.weight` = graver

Rows: `p_shimon_brides` (yesh in `exchanged_brides`, per the Gemara, contested) [where kind is together]; `p_shimon_fat_holy` (yesh in `fat_of_offering`, per the Gemara, contested) [where field is holy]; `p_shimon_living_first` (ein in `wifes_sister_then_brother`, per the Gemara, maskana); `p_shimon_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_shimon_nazirite` (yesh in `oath_then_nazirite`, per the Gemara, maskana) [plain-text condition, not read: 'A verse says so: 'from wine and strong drink he shall abstain'. He had sworn to drink.']; `p_shimon_oath` (ein in `oath_wider`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_service` (ein in `unfit_service`, per the Gemara, maskana) [where kind is plain/kolel].

Sources: Yevamot 34a:9; Yevamot 34a:10; Keritot 23a:18; Keritot 23b:8; Yevamot 32a:8; Yevamot 32a:9; Yevamot 32b:2; Yevamot 33b:3; Yevamot 33b:4; Nazir 3b:12; Nazir 4a:2; Shevuot 24a:3.

### R. Shimon, as R. Zeira reads it, taking the alternative `p_shimon_fat_not`

Frame `r_shimon/r_zeira #p_shimon_fat_not`. 7 rows count, 12 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_offering.kind` = kolel, `oath_then_nazirite.kind` = together.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_offering.kind` = kolel, `oath_then_nazirite.kind` = together
- {weight}: fits if filled (7 values): `exchanged_brides.weight` = lighter, `fat_of_offering.weight` = graver, `melika.weight` = lighter, `oath_then_nazirite.weight` = lighter, `oath_wider.weight` = graver, `unfit_service.weight` = graver, `wifes_sister_then_brother.weight` = graver

Rows: `p_shimon_brides` (yesh in `exchanged_brides`, per the Gemara, contested) [where kind is together]; `p_shimon_fat_not` (ein in `fat_of_offering`, per the Gemara, contested) [plain-text condition, not read: 'Not even in holy things, unless both come at once (bat achat).']; `p_shimon_living_first` (ein in `wifes_sister_then_brother`, per the Gemara, maskana); `p_shimon_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_shimon_nazirite` (yesh in `oath_then_nazirite`, per the Gemara, maskana) [plain-text condition, not read: 'A verse says so: 'from wine and strong drink he shall abstain'. He had sworn to drink.']; `p_shimon_oath` (ein in `oath_wider`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_service` (ein in `unfit_service`, per the Gemara, maskana) [where kind is plain/kolel].

Sources: Yevamot 34a:9; Yevamot 34a:10; Keritot 23b:7; Keritot 23b:8; Keritot 23b:10; Yevamot 32a:8; Yevamot 32a:9; Yevamot 32b:2; Yevamot 33b:3; Yevamot 33b:4; Nazir 3b:12; Nazir 4a:2; Shevuot 24a:3.

### R. Shimon, as Rav Ashi reads it, taking the alternative `p_shimon_fat_holy`

Frame `r_shimon/rav_ashi #p_shimon_fat_holy`. 10 rows count, 24 clashing pairs. Features named in its rows' conditions: `kind`, `field`.
Under those features: fits if filled: `fat_of_offering.kind` = mosif, `oath_then_nazirite.kind` = together.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_offering.kind` = together, `oath_then_nazirite.kind` = together
- {weight}: fits if filled (8 values): `brothers_wife_then_sister.weight` = graver, `exchanged_brides.weight` = lighter, `fat_of_offering.weight` = lighter, `melika.weight` = lighter, `oath_then_nazirite.weight` = lighter, `oath_wider.weight` = graver, `unfit_service.weight` = graver, `wifes_sister_then_brother.weight` = graver

Rows: `p_shimon_brides` (yesh in `exchanged_brides`, per the Gemara, contested) [where kind is together]; `p_shimon_dead_first` (ein in `brothers_wife_then_sister`, per Rav Ashi, maskana) [plain-text condition, not read: 'The second ban hangs and waits, and takes effect if the first one goes.']; `p_shimon_fat_holy` (yesh in `fat_of_offering`, per the Gemara, contested) [where field is holy]; `p_shimon_living_first` (ein in `wifes_sister_then_brother`, per the Gemara, maskana); `p_shimon_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_shimon_nazirite` (yesh in `oath_then_nazirite`, per the Gemara, maskana) [plain-text condition, not read: 'A verse says so: 'from wine and strong drink he shall abstain'. He had sworn to drink.']; `p_shimon_oath` (ein in `oath_wider`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_service` (ein in `unfit_service`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk_grave` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [plain-text condition, not read: 'Not even a graver ban on a lighter one.'].

Sources: Yevamot 34a:9; Yevamot 34a:10; Yevamot 32a:8; Yevamot 32a:11; Keritot 23a:18; Keritot 23b:8; Yevamot 32a:9; Yevamot 32b:2; Yevamot 33b:3; Yevamot 33b:4; Nazir 3b:12; Nazir 4a:2; Shevuot 24a:3; Nazir 4a:6; Keritot 23a:17.

### R. Shimon, as Rav Ashi reads it, taking the alternative `p_shimon_fat_not`

Frame `r_shimon/rav_ashi #p_shimon_fat_not`. 10 rows count, 21 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_offering.kind` = kolel, `oath_then_nazirite.kind` = together.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_offering.kind` = kolel, `oath_then_nazirite.kind` = together
- {weight}: fits if filled (8 values): `brothers_wife_then_sister.weight` = graver, `exchanged_brides.weight` = lighter, `fat_of_offering.weight` = graver, `melika.weight` = lighter, `oath_then_nazirite.weight` = lighter, `oath_wider.weight` = graver, `unfit_service.weight` = graver, `wifes_sister_then_brother.weight` = graver

Rows: `p_shimon_brides` (yesh in `exchanged_brides`, per the Gemara, contested) [where kind is together]; `p_shimon_dead_first` (ein in `brothers_wife_then_sister`, per Rav Ashi, maskana) [plain-text condition, not read: 'The second ban hangs and waits, and takes effect if the first one goes.']; `p_shimon_fat_not` (ein in `fat_of_offering`, per the Gemara, contested) [plain-text condition, not read: 'Not even in holy things, unless both come at once (bat achat).']; `p_shimon_living_first` (ein in `wifes_sister_then_brother`, per the Gemara, maskana); `p_shimon_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_shimon_nazirite` (yesh in `oath_then_nazirite`, per the Gemara, maskana) [plain-text condition, not read: 'A verse says so: 'from wine and strong drink he shall abstain'. He had sworn to drink.']; `p_shimon_oath` (ein in `oath_wider`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_service` (ein in `unfit_service`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk_grave` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [plain-text condition, not read: 'Not even a graver ban on a lighter one.'].

Sources: Yevamot 34a:9; Yevamot 34a:10; Yevamot 32a:8; Yevamot 32a:11; Keritot 23b:7; Keritot 23b:8; Keritot 23b:10; Yevamot 32a:9; Yevamot 32b:2; Yevamot 33b:3; Yevamot 33b:4; Nazir 3b:12; Nazir 4a:2; Shevuot 24a:3; Nazir 4a:6; Keritot 23a:17.

### R. Shimon, as Rav Sheshet reads it, taking the alternative `p_shimon_fat_holy`

Frame `r_shimon/rav_sheshet #p_shimon_fat_holy`. 11 rows count, 28 clashing pairs. Features named in its rows' conditions: `kind`, `field`.
Under those features: fits if filled: `fat_of_offering.kind` = mosif, `oath_then_nazirite.kind` = together, `tevel_leaven.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (3 values): `fat_of_offering.kind` = together, `oath_then_nazirite.kind` = together, `tevel_leaven.kind` = kolel
- {weight}: fits if filled (7 values): `exchanged_brides.weight` = same, `fat_of_offering.weight` = same, `melika.weight` = same, `oath_then_nazirite.weight` = same, `oath_wider.weight` = graver, `unfit_service.weight` = graver, `wifes_sister_then_brother.weight` = graver

Rows: `p_shimon_brides` (yesh in `exchanged_brides`, per the Gemara, contested) [where kind is together]; `p_shimon_fat_holy` (yesh in `fat_of_offering`, per the Gemara, contested) [where field is holy]; `p_shimon_living_first` (ein in `wifes_sister_then_brother`, per the Gemara, maskana); `p_shimon_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_shimon_nazirite` (yesh in `oath_then_nazirite`, per the Gemara, maskana) [plain-text condition, not read: 'A verse says so: 'from wine and strong drink he shall abstain'. He had sworn to drink.']; `p_shimon_oath` (ein in `oath_wider`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_service` (ein in `unfit_service`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_sister` (ein in `widowed_sister`, per Rav Sheshet, contested); `p_shimon_tevel` (ein in `tevel_leaven`, per Rav Sheshet, maskana); `p_shimon_yk` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk_grave` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [plain-text condition, not read: 'Not even a graver ban on a lighter one.'].

Sources: Yevamot 34a:9; Yevamot 34a:10; Keritot 23a:18; Keritot 23b:8; Yevamot 32a:8; Yevamot 32a:9; Yevamot 32b:2; Yevamot 33b:3; Yevamot 33b:4; Nazir 3b:12; Nazir 4a:2; Shevuot 24a:3; Kiddushin 77b:10; Pesachim 35b:20; Pesachim 36a:3; Nazir 4a:6; Keritot 23a:17.

### R. Shimon, as Rav Sheshet reads it, taking the alternative `p_shimon_fat_not`

Frame `r_shimon/rav_sheshet #p_shimon_fat_not`. 11 rows count, 24 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_offering.kind` = kolel, `oath_then_nazirite.kind` = together, `tevel_leaven.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (3 values): `fat_of_offering.kind` = kolel, `oath_then_nazirite.kind` = together, `tevel_leaven.kind` = kolel
- {weight}: fits if filled (7 values): `exchanged_brides.weight` = same, `fat_of_offering.weight` = graver, `melika.weight` = same, `oath_then_nazirite.weight` = same, `oath_wider.weight` = graver, `unfit_service.weight` = graver, `wifes_sister_then_brother.weight` = graver

Rows: `p_shimon_brides` (yesh in `exchanged_brides`, per the Gemara, contested) [where kind is together]; `p_shimon_fat_not` (ein in `fat_of_offering`, per the Gemara, contested) [plain-text condition, not read: 'Not even in holy things, unless both come at once (bat achat).']; `p_shimon_living_first` (ein in `wifes_sister_then_brother`, per the Gemara, maskana); `p_shimon_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_shimon_nazirite` (yesh in `oath_then_nazirite`, per the Gemara, maskana) [plain-text condition, not read: 'A verse says so: 'from wine and strong drink he shall abstain'. He had sworn to drink.']; `p_shimon_oath` (ein in `oath_wider`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_service` (ein in `unfit_service`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_sister` (ein in `widowed_sister`, per Rav Sheshet, contested); `p_shimon_tevel` (ein in `tevel_leaven`, per Rav Sheshet, maskana); `p_shimon_yk` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk_grave` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [plain-text condition, not read: 'Not even a graver ban on a lighter one.'].

Sources: Yevamot 34a:9; Yevamot 34a:10; Keritot 23b:7; Keritot 23b:8; Keritot 23b:10; Yevamot 32a:8; Yevamot 32a:9; Yevamot 32b:2; Yevamot 33b:3; Yevamot 33b:4; Nazir 3b:12; Nazir 4a:2; Shevuot 24a:3; Kiddushin 77b:10; Pesachim 35b:20; Pesachim 36a:3; Nazir 4a:6; Keritot 23a:17.

### R. Shimon, as Rava reads it, taking the alternative `p_shimon_fat_holy`

Frame `r_shimon/rava #p_shimon_fat_holy`. 9 rows count, 20 clashing pairs. Features named in its rows' conditions: `kind`, `field`.
Under those features: fits if filled: `fat_of_offering.kind` = mosif, `oath_then_nazirite.kind` = together.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_offering.kind` = together, `oath_then_nazirite.kind` = together
- {weight}: fits if filled (7 values): `exchanged_brides.weight` = lighter, `fat_of_offering.weight` = lighter, `melika.weight` = lighter, `oath_then_nazirite.weight` = lighter, `oath_wider.weight` = graver, `unfit_service.weight` = graver, `wifes_sister_then_brother.weight` = graver

Rows: `p_shimon_brides` (yesh in `exchanged_brides`, per the Gemara, contested) [where kind is together]; `p_shimon_fat_holy` (yesh in `fat_of_offering`, per the Gemara, contested) [where field is holy]; `p_shimon_living_first` (ein in `wifes_sister_then_brother`, per the Gemara, maskana); `p_shimon_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_shimon_nazirite` (yesh in `oath_then_nazirite`, per the Gemara, maskana) [plain-text condition, not read: 'A verse says so: 'from wine and strong drink he shall abstain'. He had sworn to drink.']; `p_shimon_oath` (ein in `oath_wider`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_service` (ein in `unfit_service`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk_grave` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [plain-text condition, not read: 'Not even a graver ban on a lighter one.'].

Sources: Yevamot 34a:9; Yevamot 34a:10; Keritot 23a:18; Keritot 23b:8; Yevamot 32a:8; Yevamot 32a:9; Yevamot 32b:2; Yevamot 33b:3; Yevamot 33b:4; Nazir 3b:12; Nazir 4a:2; Shevuot 24a:3; Nazir 4a:6; Keritot 23a:17.

### R. Shimon, as Rava reads it, taking the alternative `p_shimon_fat_not`

Frame `r_shimon/rava #p_shimon_fat_not`. 9 rows count, 18 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_offering.kind` = kolel, `oath_then_nazirite.kind` = together.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_offering.kind` = kolel, `oath_then_nazirite.kind` = together
- {weight}: fits if filled (7 values): `exchanged_brides.weight` = lighter, `fat_of_offering.weight` = graver, `melika.weight` = lighter, `oath_then_nazirite.weight` = lighter, `oath_wider.weight` = graver, `unfit_service.weight` = graver, `wifes_sister_then_brother.weight` = graver

Rows: `p_shimon_brides` (yesh in `exchanged_brides`, per the Gemara, contested) [where kind is together]; `p_shimon_fat_not` (ein in `fat_of_offering`, per the Gemara, contested) [plain-text condition, not read: 'Not even in holy things, unless both come at once (bat achat).']; `p_shimon_living_first` (ein in `wifes_sister_then_brother`, per the Gemara, maskana); `p_shimon_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_shimon_nazirite` (yesh in `oath_then_nazirite`, per the Gemara, maskana) [plain-text condition, not read: 'A verse says so: 'from wine and strong drink he shall abstain'. He had sworn to drink.']; `p_shimon_oath` (ein in `oath_wider`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_service` (ein in `unfit_service`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk_grave` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [plain-text condition, not read: 'Not even a graver ban on a lighter one.'].

Sources: Yevamot 34a:9; Yevamot 34a:10; Keritot 23b:7; Keritot 23b:8; Keritot 23b:10; Yevamot 32a:8; Yevamot 32a:9; Yevamot 32b:2; Yevamot 33b:3; Yevamot 33b:4; Nazir 3b:12; Nazir 4a:2; Shevuot 24a:3; Nazir 4a:6; Keritot 23a:17.

### R. Shimon, as Reish Lakish reads it, taking the alternative `p_shimon_fat_holy`

Frame `r_shimon/reish_lakish #p_shimon_fat_holy`. 8 rows count, 16 clashing pairs. Features named in its rows' conditions: `kind`, `field`.
Under those features: fits if filled: `fat_of_offering.kind` = mosif, `oath_then_nazirite.kind` = together.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_offering.kind` = together, `oath_then_nazirite.kind` = together
- {weight}: fits if filled (6 values): `exchanged_brides.weight` = lighter, `fat_of_offering.weight` = lighter, `melika.weight` = lighter, `oath_then_nazirite.weight` = lighter, `unfit_service.weight` = graver, `wifes_sister_then_brother.weight` = graver

Rows: `p_shimon_brides` (yesh in `exchanged_brides`, per the Gemara, contested) [where kind is together]; `p_shimon_fat_holy` (yesh in `fat_of_offering`, per the Gemara, contested) [where field is holy]; `p_shimon_living_first` (ein in `wifes_sister_then_brother`, per the Gemara, maskana); `p_shimon_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_shimon_nazirite` (yesh in `oath_then_nazirite`, per the Gemara, maskana) [plain-text condition, not read: 'A verse says so: 'from wine and strong drink he shall abstain'. He had sworn to drink.']; `p_shimon_service` (ein in `unfit_service`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk_grave` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [plain-text condition, not read: 'Not even a graver ban on a lighter one.'].

Sources: Yevamot 34a:9; Yevamot 34a:10; Keritot 23a:18; Keritot 23b:8; Yevamot 32a:8; Yevamot 32a:9; Yevamot 32b:2; Yevamot 33b:3; Yevamot 33b:4; Nazir 3b:12; Nazir 4a:2; Shevuot 24a:3; Nazir 4a:6; Keritot 23a:17.

### R. Shimon, as Reish Lakish reads it, taking the alternative `p_shimon_fat_not`

Frame `r_shimon/reish_lakish #p_shimon_fat_not`. 8 rows count, 15 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_offering.kind` = kolel, `oath_then_nazirite.kind` = together.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_offering.kind` = kolel, `oath_then_nazirite.kind` = together
- {weight}: fits if filled (6 values): `exchanged_brides.weight` = lighter, `fat_of_offering.weight` = graver, `melika.weight` = lighter, `oath_then_nazirite.weight` = lighter, `unfit_service.weight` = graver, `wifes_sister_then_brother.weight` = graver

Rows: `p_shimon_brides` (yesh in `exchanged_brides`, per the Gemara, contested) [where kind is together]; `p_shimon_fat_not` (ein in `fat_of_offering`, per the Gemara, contested) [plain-text condition, not read: 'Not even in holy things, unless both come at once (bat achat).']; `p_shimon_living_first` (ein in `wifes_sister_then_brother`, per the Gemara, maskana); `p_shimon_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_shimon_nazirite` (yesh in `oath_then_nazirite`, per the Gemara, maskana) [plain-text condition, not read: 'A verse says so: 'from wine and strong drink he shall abstain'. He had sworn to drink.']; `p_shimon_service` (ein in `unfit_service`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk_grave` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [plain-text condition, not read: 'Not even a graver ban on a lighter one.'].

Sources: Yevamot 34a:9; Yevamot 34a:10; Keritot 23b:7; Keritot 23b:8; Keritot 23b:10; Yevamot 32a:8; Yevamot 32a:9; Yevamot 32b:2; Yevamot 33b:3; Yevamot 33b:4; Nazir 3b:12; Nazir 4a:2; Shevuot 24a:3; Nazir 4a:6; Keritot 23a:17.

### R. Shimon, as Tosafot reads it, taking the alternative `p_shimon_fat_holy`

Frame `r_shimon/tosafot #p_shimon_fat_holy`. 10 rows count, 24 clashing pairs. Features named in its rows' conditions: `kind`, `field`.
Under those features: fits if filled: `fat_of_offering.kind` = mosif, `oath_then_nazirite.kind` = together.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_offering.kind` = together, `oath_then_nazirite.kind` = together
- {weight}: fits if filled (7 values): `exchanged_brides.weight` = same, `fat_of_offering.weight` = same, `melika.weight` = same, `oath_then_nazirite.weight` = same, `oath_wider.weight` = graver, `unfit_service.weight` = graver, `wifes_sister_then_brother.weight` = graver

Rows: `p_shimon_brides` (yesh in `exchanged_brides`, per the Gemara, contested) [where kind is together]; `p_shimon_fat_holy` (yesh in `fat_of_offering`, per the Gemara, contested) [where field is holy]; `p_shimon_living_first_tos` (ein in `wifes_sister_then_brother`, per Tosafot, maskana) [where kind is plain/mosif]; `p_shimon_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_shimon_nazirite` (yesh in `oath_then_nazirite`, per the Gemara, maskana) [plain-text condition, not read: 'A verse says so: 'from wine and strong drink he shall abstain'. He had sworn to drink.']; `p_shimon_oath` (ein in `oath_wider`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_service` (ein in `unfit_service`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_sister_tos` (ein in `widowed_sister`, per Tosafot, maskana) [where kind is plain/mosif]; `p_shimon_yk` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk_grave` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [plain-text condition, not read: 'Not even a graver ban on a lighter one.'].

Sources: Yevamot 34a:9; Yevamot 34a:10; Keritot 23a:18; Keritot 23b:8; Tosafot on Shevuot 24b:4:1; Yevamot 33b:3; Yevamot 33b:4; Nazir 3b:12; Nazir 4a:2; Shevuot 24a:3; Tosafot on Kiddushin 77b:9:1; Nazir 4a:6; Keritot 23a:17.

### R. Shimon, as Tosafot reads it, taking the alternative `p_shimon_fat_not`

Frame `r_shimon/tosafot #p_shimon_fat_not`. 10 rows count, 21 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_offering.kind` = kolel, `oath_then_nazirite.kind` = together.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_offering.kind` = kolel, `oath_then_nazirite.kind` = together
- {weight}: fits if filled (7 values): `exchanged_brides.weight` = same, `fat_of_offering.weight` = graver, `melika.weight` = same, `oath_then_nazirite.weight` = same, `oath_wider.weight` = graver, `unfit_service.weight` = graver, `wifes_sister_then_brother.weight` = graver

Rows: `p_shimon_brides` (yesh in `exchanged_brides`, per the Gemara, contested) [where kind is together]; `p_shimon_fat_not` (ein in `fat_of_offering`, per the Gemara, contested) [plain-text condition, not read: 'Not even in holy things, unless both come at once (bat achat).']; `p_shimon_living_first_tos` (ein in `wifes_sister_then_brother`, per Tosafot, maskana) [where kind is plain/mosif]; `p_shimon_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_shimon_nazirite` (yesh in `oath_then_nazirite`, per the Gemara, maskana) [plain-text condition, not read: 'A verse says so: 'from wine and strong drink he shall abstain'. He had sworn to drink.']; `p_shimon_oath` (ein in `oath_wider`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_service` (ein in `unfit_service`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_sister_tos` (ein in `widowed_sister`, per Tosafot, maskana) [where kind is plain/mosif]; `p_shimon_yk` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [where kind is plain/kolel]; `p_shimon_yk_grave` (ein in `carcass_yom_kippur`, per the Gemara, maskana) [plain-text condition, not read: 'Not even a graver ban on a lighter one.'].

Sources: Yevamot 34a:9; Yevamot 34a:10; Keritot 23b:7; Keritot 23b:8; Keritot 23b:10; Tosafot on Shevuot 24b:4:1; Yevamot 33b:3; Yevamot 33b:4; Nazir 3b:12; Nazir 4a:2; Shevuot 24a:3; Tosafot on Kiddushin 77b:9:1; Nazir 4a:6; Keritot 23a:17.

### R. Yehuda (bar Ilai), plain reading

Frame `r_yehuda/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `weight`.
Under those features: fits if filled: `plain_ban.weight` = lighter.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {weight}: fits if filled (1 value): `plain_ban.weight` = lighter
- {kind}: fits if filled (1 value): `sinew_impure.kind` = kolel

Rows: `p_yehuda_plain` (ein in `plain_ban`, per the Gemara, maskana) [plain-text condition, not read: 'Unless the second ban is graver, as the sinew's is: it bound the sons of Noah too (Chullin 100b:13).']; `p_yehuda_sinew` (yesh in `sinew_impure`, per the Gemara, maskana) [where weight is graver].

Sources: Chullin 100b:4; Chullin 100b:5; Chullin 100b:13.

### R. Yochanan, plain reading, within: First account (Chullin 103a:12-13), taking the alternative `p_fat_three_1`

Frame `r_yochanan/plain [First account (Chullin 103a:12-13)] #p_fat_three_1`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = graver, `limb_of_terefa.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_wider.weight` = graver

Rows: `p_fat_three_1` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'All come at once (bat achat). It became terefa as most of it was born, and a living animal's limbs already bear their ban.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:12; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, plain reading, within: First account (Chullin 103a:12-13), taking the alternative `p_fat_two_1`

Frame `r_yochanan/plain [First account (Chullin 103a:12-13)] #p_fat_two_1`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = graver, `limb_of_terefa.weight` = lighter, `oath_on_carcass.weight` = graver, `oath_wider.weight` = lighter

Rows: `p_fat_two_1` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban comes only when it is cut off, and does not take effect on the two others.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:13; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, plain reading, within: Second account (Chullin 103a:14), taking the alternative `p_fat_three_2`

Frame `r_yochanan/plain [Second account (Chullin 103a:14)] #p_fat_three_2`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = graver, `limb_of_terefa.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_wider.weight` = graver

Rows: `p_fat_three_2` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban takes effect on those of fat and terefa.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:14; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, plain reading, within: Second account (Chullin 103a:14), taking the alternative `p_fat_two_2`

Frame `r_yochanan/plain [Second account (Chullin 103a:14)] #p_fat_two_2`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = graver, `limb_of_terefa.weight` = lighter, `oath_on_carcass.weight` = graver, `oath_wider.weight` = lighter

Rows: `p_fat_two_2` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban does not take effect on those of fat and terefa.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:14; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, plain reading, within: Third account (Chullin 103a:15-103b:1), taking the alternative `p_fat_three_3`

Frame `r_yochanan/plain [Third account (Chullin 103a:15-103b:1)] #p_fat_three_3`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = graver, `limb_of_terefa.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_wider.weight` = graver

Rows: `p_fat_three_3` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb, as a verse lets it take effect on that of fat.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:15; Chullin 103a:16; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, plain reading, within: Third account (Chullin 103a:15-103b:1), taking the alternative `p_fat_two_3`

Frame `r_yochanan/plain [Third account (Chullin 103a:15-103b:1)] #p_fat_two_3`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = graver, `limb_of_terefa.weight` = lighter, `oath_on_carcass.weight` = graver, `oath_wider.weight` = lighter

Rows: `p_fat_two_3` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of fat, which was permitted out of its own rule, but not on that of the limb, which never was.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:15; Chullin 103a:17; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as Abaye reads it, with the rows of First account (Chullin 103a:12-13), paired by the checker, taking the alternative `p_fat_three_1`

Frame `r_yochanan/abaye [First account (Chullin 103a:12-13)] #p_fat_three_1`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = graver, `limb_of_terefa.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_wider.weight` = graver

Rows: `p_fat_three_1` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'All come at once (bat achat). It became terefa as most of it was born, and a living animal's limbs already bear their ban.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_limb_abaye` (yesh in `limb_of_terefa`, per Abaye, contested) [plain-text condition, not read: 'Both bans come at once (bat achat). It became terefa as most of it was born, and a living animal's limbs already bear their ban.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:12; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Chullin 103a:1; Chullin 103a:4; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as Abaye reads it, with the rows of First account (Chullin 103a:12-13), paired by the checker, taking the alternative `p_fat_two_1`

Frame `r_yochanan/abaye [First account (Chullin 103a:12-13)] #p_fat_two_1`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = lighter, `limb_of_terefa.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_wider.weight` = graver

Rows: `p_fat_two_1` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban comes only when it is cut off, and does not take effect on the two others.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_limb_abaye` (yesh in `limb_of_terefa`, per Abaye, contested) [plain-text condition, not read: 'Both bans come at once (bat achat). It became terefa as most of it was born, and a living animal's limbs already bear their ban.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:13; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Chullin 103a:1; Chullin 103a:4; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as Abaye reads it, with the rows of Second account (Chullin 103a:14), paired by the checker, taking the alternative `p_fat_three_2`

Frame `r_yochanan/abaye [Second account (Chullin 103a:14)] #p_fat_three_2`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = graver, `limb_of_terefa.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_wider.weight` = graver

Rows: `p_fat_three_2` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban takes effect on those of fat and terefa.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_limb_abaye` (yesh in `limb_of_terefa`, per Abaye, contested) [plain-text condition, not read: 'Both bans come at once (bat achat). It became terefa as most of it was born, and a living animal's limbs already bear their ban.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:14; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Chullin 103a:1; Chullin 103a:4; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as Abaye reads it, with the rows of Second account (Chullin 103a:14), paired by the checker, taking the alternative `p_fat_two_2`

Frame `r_yochanan/abaye [Second account (Chullin 103a:14)] #p_fat_two_2`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = lighter, `limb_of_terefa.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_wider.weight` = graver

Rows: `p_fat_two_2` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban does not take effect on those of fat and terefa.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_limb_abaye` (yesh in `limb_of_terefa`, per Abaye, contested) [plain-text condition, not read: 'Both bans come at once (bat achat). It became terefa as most of it was born, and a living animal's limbs already bear their ban.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:14; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Chullin 103a:1; Chullin 103a:4; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as Abaye reads it, with the rows of Third account (Chullin 103a:15-103b:1), paired by the checker, taking the alternative `p_fat_three_3`

Frame `r_yochanan/abaye [Third account (Chullin 103a:15-103b:1)] #p_fat_three_3`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = graver, `limb_of_terefa.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_wider.weight` = graver

Rows: `p_fat_three_3` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb, as a verse lets it take effect on that of fat.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_limb_abaye` (yesh in `limb_of_terefa`, per Abaye, contested) [plain-text condition, not read: 'Both bans come at once (bat achat). It became terefa as most of it was born, and a living animal's limbs already bear their ban.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:15; Chullin 103a:16; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Chullin 103a:1; Chullin 103a:4; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as Abaye reads it, with the rows of Third account (Chullin 103a:15-103b:1), paired by the checker, taking the alternative `p_fat_two_3`

Frame `r_yochanan/abaye [Third account (Chullin 103a:15-103b:1)] #p_fat_two_3`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = lighter, `limb_of_terefa.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_wider.weight` = graver

Rows: `p_fat_two_3` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of fat, which was permitted out of its own rule, but not on that of the limb, which never was.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_limb_abaye` (yesh in `limb_of_terefa`, per Abaye, contested) [plain-text condition, not read: 'Both bans come at once (bat achat). It became terefa as most of it was born, and a living animal's limbs already bear their ban.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:15; Chullin 103a:17; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Chullin 103a:1; Chullin 103a:4; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as R. Abahu reads it, with the rows of First account (Chullin 103a:12-13), paired by the checker, taking the alternative `p_fat_three_1`

Frame `r_yochanan/r_abahu [First account (Chullin 103a:12-13)] #p_fat_three_1`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = graver, `limb_of_terefa.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_wider.weight` = graver

Rows: `p_fat_three_1` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'All come at once (bat achat). It became terefa as most of it was born, and a living animal's limbs already bear their ban.']; `p_yochanan_fat_three` (yesh in `fat_of_living_terefa`, per R. Abahu, contested) [plain-text condition, not read: 'He is liable for all three.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:12; Chullin 103a:11; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as R. Abahu reads it, with the rows of First account (Chullin 103a:12-13), paired by the checker, taking the alternative `p_fat_two_1`

Frame `r_yochanan/r_abahu [First account (Chullin 103a:12-13)] #p_fat_two_1`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_fat_two_1` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban comes only when it is cut off, and does not take effect on the two others.']; `p_yochanan_fat_three` (yesh in `fat_of_living_terefa`, per R. Abahu, contested) [plain-text condition, not read: 'He is liable for all three.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:13; Chullin 103a:11; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as R. Abahu reads it, with the rows of Second account (Chullin 103a:14), paired by the checker, taking the alternative `p_fat_three_2`

Frame `r_yochanan/r_abahu [Second account (Chullin 103a:14)] #p_fat_three_2`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = graver, `limb_of_terefa.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_wider.weight` = graver

Rows: `p_fat_three_2` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban takes effect on those of fat and terefa.']; `p_yochanan_fat_three` (yesh in `fat_of_living_terefa`, per R. Abahu, contested) [plain-text condition, not read: 'He is liable for all three.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:14; Chullin 103a:11; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as R. Abahu reads it, with the rows of Second account (Chullin 103a:14), paired by the checker, taking the alternative `p_fat_two_2`

Frame `r_yochanan/r_abahu [Second account (Chullin 103a:14)] #p_fat_two_2`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_fat_two_2` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban does not take effect on those of fat and terefa.']; `p_yochanan_fat_three` (yesh in `fat_of_living_terefa`, per R. Abahu, contested) [plain-text condition, not read: 'He is liable for all three.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:14; Chullin 103a:11; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as R. Abahu reads it, with the rows of Third account (Chullin 103a:15-103b:1), paired by the checker, taking the alternative `p_fat_three_3`

Frame `r_yochanan/r_abahu [Third account (Chullin 103a:15-103b:1)] #p_fat_three_3`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = graver, `limb_of_terefa.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_wider.weight` = graver

Rows: `p_fat_three_3` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb, as a verse lets it take effect on that of fat.']; `p_yochanan_fat_three` (yesh in `fat_of_living_terefa`, per R. Abahu, contested) [plain-text condition, not read: 'He is liable for all three.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:15; Chullin 103a:16; Chullin 103a:11; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as R. Abahu reads it, with the rows of Third account (Chullin 103a:15-103b:1), paired by the checker, taking the alternative `p_fat_two_3`

Frame `r_yochanan/r_abahu [Third account (Chullin 103a:15-103b:1)] #p_fat_two_3`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_fat_two_3` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of fat, which was permitted out of its own rule, but not on that of the limb, which never was.']; `p_yochanan_fat_three` (yesh in `fat_of_living_terefa`, per R. Abahu, contested) [plain-text condition, not read: 'He is liable for all three.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:15; Chullin 103a:17; Chullin 103a:11; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as R. Chiya b. Abba reads it, with the rows of First account (Chullin 103a:12-13), paired by the checker, taking the alternative `p_fat_three_1`

Frame `r_yochanan/r_chiya_b_abba [First account (Chullin 103a:12-13)] #p_fat_three_1`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_fat_three_1` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'All come at once (bat achat). It became terefa as most of it was born, and a living animal's limbs already bear their ban.']; `p_yochanan_fat_two` (ein in `fat_of_living_terefa`, per R. Chiya b. Abba, contested) [plain-text condition, not read: 'He is liable for two of the three.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:12; Chullin 103a:11; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as R. Chiya b. Abba reads it, with the rows of First account (Chullin 103a:12-13), paired by the checker, taking the alternative `p_fat_two_1`

Frame `r_yochanan/r_chiya_b_abba [First account (Chullin 103a:12-13)] #p_fat_two_1`. 6 rows count, 9 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = graver, `limb_of_terefa.weight` = lighter, `oath_on_carcass.weight` = graver, `oath_wider.weight` = lighter

Rows: `p_fat_two_1` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban comes only when it is cut off, and does not take effect on the two others.']; `p_yochanan_fat_two` (ein in `fat_of_living_terefa`, per R. Chiya b. Abba, contested) [plain-text condition, not read: 'He is liable for two of the three.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:13; Chullin 103a:11; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as R. Chiya b. Abba reads it, with the rows of Second account (Chullin 103a:14), paired by the checker, taking the alternative `p_fat_three_2`

Frame `r_yochanan/r_chiya_b_abba [Second account (Chullin 103a:14)] #p_fat_three_2`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_fat_three_2` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban takes effect on those of fat and terefa.']; `p_yochanan_fat_two` (ein in `fat_of_living_terefa`, per R. Chiya b. Abba, contested) [plain-text condition, not read: 'He is liable for two of the three.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:14; Chullin 103a:11; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as R. Chiya b. Abba reads it, with the rows of Second account (Chullin 103a:14), paired by the checker, taking the alternative `p_fat_two_2`

Frame `r_yochanan/r_chiya_b_abba [Second account (Chullin 103a:14)] #p_fat_two_2`. 6 rows count, 9 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = graver, `limb_of_terefa.weight` = lighter, `oath_on_carcass.weight` = graver, `oath_wider.weight` = lighter

Rows: `p_fat_two_2` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban does not take effect on those of fat and terefa.']; `p_yochanan_fat_two` (ein in `fat_of_living_terefa`, per R. Chiya b. Abba, contested) [plain-text condition, not read: 'He is liable for two of the three.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:14; Chullin 103a:11; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as R. Chiya b. Abba reads it, with the rows of Third account (Chullin 103a:15-103b:1), paired by the checker, taking the alternative `p_fat_three_3`

Frame `r_yochanan/r_chiya_b_abba [Third account (Chullin 103a:15-103b:1)] #p_fat_three_3`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_fat_three_3` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb, as a verse lets it take effect on that of fat.']; `p_yochanan_fat_two` (ein in `fat_of_living_terefa`, per R. Chiya b. Abba, contested) [plain-text condition, not read: 'He is liable for two of the three.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:15; Chullin 103a:16; Chullin 103a:11; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as R. Chiya b. Abba reads it, with the rows of Third account (Chullin 103a:15-103b:1), paired by the checker, taking the alternative `p_fat_two_3`

Frame `r_yochanan/r_chiya_b_abba [Third account (Chullin 103a:15-103b:1)] #p_fat_two_3`. 6 rows count, 9 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = graver, `limb_of_terefa.weight` = lighter, `oath_on_carcass.weight` = graver, `oath_wider.weight` = lighter

Rows: `p_fat_two_3` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of fat, which was permitted out of its own rule, but not on that of the limb, which never was.']; `p_yochanan_fat_two` (ein in `fat_of_living_terefa`, per R. Chiya b. Abba, contested) [plain-text condition, not read: 'He is liable for two of the three.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:15; Chullin 103a:17; Chullin 103a:11; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as Rava reads it, with the rows of First account (Chullin 103a:12-13), paired by the checker, taking the alternative `p_fat_three_1`

Frame `r_yochanan/rava [First account (Chullin 103a:12-13)] #p_fat_three_1`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = graver, `limb_of_terefa.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_wider.weight` = graver

Rows: `p_fat_three_1` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'All come at once (bat achat). It became terefa as most of it was born, and a living animal's limbs already bear their ban.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_limb_rava` (yesh in `limb_of_terefa`, per Rava, contested) [plain-text condition, not read: 'Both bans come at once (bat achat). Tearing off the limb made the animal terefa.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:12; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Chullin 103a:9; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as Rava reads it, with the rows of First account (Chullin 103a:12-13), paired by the checker, taking the alternative `p_fat_two_1`

Frame `r_yochanan/rava [First account (Chullin 103a:12-13)] #p_fat_two_1`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = lighter, `limb_of_terefa.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_wider.weight` = graver

Rows: `p_fat_two_1` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban comes only when it is cut off, and does not take effect on the two others.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_limb_rava` (yesh in `limb_of_terefa`, per Rava, contested) [plain-text condition, not read: 'Both bans come at once (bat achat). Tearing off the limb made the animal terefa.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:13; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Chullin 103a:9; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as Rava reads it, with the rows of Second account (Chullin 103a:14), paired by the checker, taking the alternative `p_fat_three_2`

Frame `r_yochanan/rava [Second account (Chullin 103a:14)] #p_fat_three_2`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = graver, `limb_of_terefa.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_wider.weight` = graver

Rows: `p_fat_three_2` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban takes effect on those of fat and terefa.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_limb_rava` (yesh in `limb_of_terefa`, per Rava, contested) [plain-text condition, not read: 'Both bans come at once (bat achat). Tearing off the limb made the animal terefa.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:14; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Chullin 103a:9; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as Rava reads it, with the rows of Second account (Chullin 103a:14), paired by the checker, taking the alternative `p_fat_two_2`

Frame `r_yochanan/rava [Second account (Chullin 103a:14)] #p_fat_two_2`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = lighter, `limb_of_terefa.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_wider.weight` = graver

Rows: `p_fat_two_2` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban does not take effect on those of fat and terefa.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_limb_rava` (yesh in `limb_of_terefa`, per Rava, contested) [plain-text condition, not read: 'Both bans come at once (bat achat). Tearing off the limb made the animal terefa.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:14; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Chullin 103a:9; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as Rava reads it, with the rows of Third account (Chullin 103a:15-103b:1), paired by the checker, taking the alternative `p_fat_three_3`

Frame `r_yochanan/rava [Third account (Chullin 103a:15-103b:1)] #p_fat_three_3`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = graver, `limb_of_terefa.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_wider.weight` = graver

Rows: `p_fat_three_3` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb, as a verse lets it take effect on that of fat.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_limb_rava` (yesh in `limb_of_terefa`, per Rava, contested) [plain-text condition, not read: 'Both bans come at once (bat achat). Tearing off the limb made the animal terefa.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:15; Chullin 103a:16; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Chullin 103a:9; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as Rava reads it, with the rows of Third account (Chullin 103a:15-103b:1), paired by the checker, taking the alternative `p_fat_two_3`

Frame `r_yochanan/rava [Third account (Chullin 103a:15-103b:1)] #p_fat_two_3`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_living_terefa.kind` = mosif, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_living_terefa.weight` = lighter, `limb_of_terefa.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_wider.weight` = graver

Rows: `p_fat_two_3` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of fat, which was permitted out of its own rule, but not on that of the limb, which never was.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_limb_rava` (yesh in `limb_of_terefa`, per Rava, contested) [plain-text condition, not read: 'Both bans come at once (bat achat). Tearing off the limb made the animal terefa.']; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:15; Chullin 103a:17; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Chullin 103a:9; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as Tosafot reads it, with the rows of First account (Chullin 103a:12-13), paired by the checker, taking the alternative `p_fat_three_1`

Frame `r_yochanan/tosafot [First account (Chullin 103a:12-13)] #p_fat_three_1`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_fat_three_1` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'All come at once (bat achat). It became terefa as most of it was born, and a living animal's limbs already bear their ban.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_limb_tos` (ein in `limb_of_terefa`, per Tosafot, maskana) [where kind is plain/kolel/mosif]; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:12; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Tosafot on Chullin 103a:4:1; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as Tosafot reads it, with the rows of First account (Chullin 103a:12-13), paired by the checker, taking the alternative `p_fat_two_1`

Frame `r_yochanan/tosafot [First account (Chullin 103a:12-13)] #p_fat_two_1`. 6 rows count, 9 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_fat_two_1` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban comes only when it is cut off, and does not take effect on the two others.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_limb_tos` (ein in `limb_of_terefa`, per Tosafot, maskana) [where kind is plain/kolel/mosif]; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:13; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Tosafot on Chullin 103a:4:1; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as Tosafot reads it, with the rows of Second account (Chullin 103a:14), paired by the checker, taking the alternative `p_fat_three_2`

Frame `r_yochanan/tosafot [Second account (Chullin 103a:14)] #p_fat_three_2`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_fat_three_2` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban takes effect on those of fat and terefa.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_limb_tos` (ein in `limb_of_terefa`, per Tosafot, maskana) [where kind is plain/kolel/mosif]; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:14; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Tosafot on Chullin 103a:4:1; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as Tosafot reads it, with the rows of Second account (Chullin 103a:14), paired by the checker, taking the alternative `p_fat_two_2`

Frame `r_yochanan/tosafot [Second account (Chullin 103a:14)] #p_fat_two_2`. 6 rows count, 9 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_fat_two_2` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The limb's ban does not take effect on those of fat and terefa.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_limb_tos` (ein in `limb_of_terefa`, per Tosafot, maskana) [where kind is plain/kolel/mosif]; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:14; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Tosafot on Chullin 103a:4:1; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as Tosafot reads it, with the rows of Third account (Chullin 103a:15-103b:1), paired by the checker, taking the alternative `p_fat_three_3`

Frame `r_yochanan/tosafot [Third account (Chullin 103a:15-103b:1)] #p_fat_three_3`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_fat_three_3` (yesh in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb, as a verse lets it take effect on that of fat.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_limb_tos` (ein in `limb_of_terefa`, per Tosafot, maskana) [where kind is plain/kolel/mosif]; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:15; Chullin 103a:16; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Tosafot on Chullin 103a:4:1; Jerusalem Talmud Shevuot 3:3:2.

### R. Yochanan, as Tosafot reads it, with the rows of Third account (Chullin 103a:15-103b:1), paired by the checker, taking the alternative `p_fat_two_3`

Frame `r_yochanan/tosafot [Third account (Chullin 103a:15-103b:1)] #p_fat_two_3`. 6 rows count, 9 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_fat_two_3` (ein in `fat_of_living_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of fat, which was permitted out of its own rule, but not on that of the limb, which never was.']; `p_yochanan_limb_2` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the limb takes effect on that of the terefa.']; `p_yochanan_limb_3` (yesh in `limb_of_terefa`, per the Gemara, contested) [plain-text condition, not read: 'The ban of the terefa takes effect on that of the limb.']; `p_yochanan_limb_tos` (ein in `limb_of_terefa`, per Tosafot, maskana) [where kind is plain/kolel/mosif]; `p_yochanan_oath` (yesh in `oath_wider`, per own words, maskana) [where kind is kolel]; `p_yochanan_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Chullin 103a:15; Chullin 103a:17; Chullin 103a:6; Chullin 103a:7; Chullin 103a:8; Tosafot on Chullin 103a:4:1; Jerusalem Talmud Shevuot 3:3:2.

### R. Yose, plain reading

Frame `r_yose/plain`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `married_then_mother_in_law.kind` = mosif.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (1 value): `married_then_mother_in_law.kind` = mosif
- {field}: fits if filled (1 value): `unfit_service.field` = holy
- {weight}: fits if filled (2 values): `melika.weight` = lighter, `unfit_service.weight` = lighter

Rows: `p_yose_married_first` (ein in `married_then_mother_in_law`, per the Gemara, maskana); `p_yose_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_yose_service` (yesh in `unfit_service`, per the Gemara, maskana) [where kind is kolel/together]; `p_yose_service_once` (yesh in `unfit_service`, per the Gemara, maskana) [plain-text condition, not read: 'Both bans come at once (bat achat). Such as one who came of age on Shabbat.'].

Sources: Yevamot 32a:13; Keritot 14b:9; Keritot 14b:11; Yevamot 33b:4; Yevamot 33b:3; Yevamot 33a:4.

### R. Yose, as R. Abahu reads it

Frame `r_yose/r_abahu`. 7 rows count, 6 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `married_then_mother_in_law.kind` = plain.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (1 value): `married_then_mother_in_law.kind` = plain
- {weight}: fits if filled (4 values): `fathers_wife.weight` = lighter, `melika.weight` = lighter, `unfit_service.weight` = lighter, `wifes_sister_then_brother.weight` = lighter

Rows: `p_yose_fathers_wife` (yesh in `fathers_wife`, per R. Abahu, maskana) [where kind is mosif]; `p_yose_living_first_abbahu` (yesh in `wifes_sister_then_brother`, per R. Abahu, maskana) [where kind is mosif]; `p_yose_married_first` (ein in `married_then_mother_in_law`, per the Gemara, maskana); `p_yose_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_yose_mil_abbahu` (yesh in `mother_in_law_then_married`, per R. Abahu, maskana) [where kind is mosif]; `p_yose_service` (yesh in `unfit_service`, per the Gemara, maskana) [where kind is kolel/together]; `p_yose_service_once` (yesh in `unfit_service`, per the Gemara, maskana) [plain-text condition, not read: 'Both bans come at once (bat achat). Such as one who came of age on Shabbat.'].

Sources: Keritot 14b:4; Keritot 14b:12; Keritot 14b:13; Yevamot 32b:1; Yevamot 32b:2; Yevamot 32a:13; Keritot 14b:9; Keritot 14b:11; Yevamot 33b:4; Sanhedrin 81a:14; Yevamot 33b:3; Yevamot 33a:4.

### R. Yose, as Rashi reads it

Frame `r_yose/rashi`. 8 rows count, 15 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {weight}: fits if filled (4 values): `fathers_wife.weight` = lighter, `melika.weight` = lighter, `unfit_service.weight` = lighter, `wifes_sister_then_brother.weight` = graver

Rows: `p_yose_fathers_wife_rashi` (yesh in `fathers_wife`, per Rashi, maskana) [where kind is kolel/mosif/together]; `p_yose_living_first_rava` (ein in `wifes_sister_then_brother`, per Rashi, contested) [plain-text condition, not read: 'He is liable for one only. It is counted as two for one end: to bury him among the utterly wicked.']; `p_yose_married_first_rashi` (ein in `married_then_mother_in_law`, per Rashi, maskana) [plain-text condition, not read: 'Not even a graver ban on a lighter one.']; `p_yose_married_first_rashi_kind` (ein in `married_then_mother_in_law`, per Rashi, maskana) [plain-text condition, not read: 'The second ban is neither wider nor adding.']; `p_yose_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_yose_mil_rashi` (yesh in `mother_in_law_then_married`, per Rashi, maskana) [where kind is mosif]; `p_yose_service` (yesh in `unfit_service`, per the Gemara, maskana) [where kind is kolel/together]; `p_yose_service_once` (yesh in `unfit_service`, per the Gemara, maskana) [plain-text condition, not read: 'Both bans come at once (bat achat). Such as one who came of age on Shabbat.'].

Sources: Rashi on Keritot 14b:12:1; Rashi on Yevamot 32b:5:1; Rashi on Sanhedrin 81a:12:1; Yevamot 33b:4; Rashi on Sanhedrin 81b:1:1; Rashi on Yevamot 32b:4:3; Yevamot 33b:3; Yevamot 33a:4.

### R. Yose, as Rav Ashi reads it, taking the alternative `p_yose_service`

Frame `r_yose/rav_ashi #p_yose_service`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `married_then_mother_in_law.kind` = mosif.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (1 value): `married_then_mother_in_law.kind` = mosif
- {field}: fits if filled (1 value): `unfit_service.field` = holy
- {weight}: fits if filled (2 values): `melika.weight` = lighter, `unfit_service.weight` = lighter

Rows: `p_yose_married_first` (ein in `married_then_mother_in_law`, per the Gemara, maskana); `p_yose_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_yose_service` (yesh in `unfit_service`, per the Gemara, maskana) [where kind is kolel/together]; `p_yose_service_once` (yesh in `unfit_service`, per the Gemara, maskana) [plain-text condition, not read: 'Both bans come at once (bat achat). Such as one who came of age on Shabbat.'].

Sources: Yevamot 32a:13; Keritot 14b:9; Keritot 14b:11; Yevamot 33b:4; Yevamot 33b:3; Yevamot 33a:4.

### R. Yose, as Rav Ashi reads it, taking the alternative `p_yose_service_ashi`

Frame `r_yose/rav_ashi #p_yose_service_ashi`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_yose_married_first` (ein in `married_then_mother_in_law`, per the Gemara, maskana); `p_yose_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_yose_service_ashi` (ein in `unfit_service`, per Rav Ashi, maskana) [plain-text condition, not read: 'The baraita only counts bans, not offerings or lashes. They count for one end: to bury him among the utterly wicked.']; `p_yose_service_once` (yesh in `unfit_service`, per the Gemara, maskana) [plain-text condition, not read: 'Both bans come at once (bat achat). Such as one who came of age on Shabbat.'].

Sources: Yevamot 32a:13; Keritot 14b:9; Keritot 14b:11; Yevamot 33b:4; Yevamot 33b:3; Yevamot 33b:8; Yevamot 33a:4.

### R. Yose, as Rava reads it

Frame `r_yose/rava`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {field}: fits if filled (1 value): `unfit_service.field` = holy
- {weight}: fits if filled (3 values): `brothers_wife_then_sister.weight` = graver, `melika.weight` = lighter, `unfit_service.weight` = lighter

Rows: `p_yose_dead_first_rava` (ein in `brothers_wife_then_sister`, per Rava, maskana) [plain-text condition, not read: 'He is liable for one only. It is counted as two for one end: to bury him among the utterly wicked.']; `p_yose_married_first` (ein in `married_then_mother_in_law`, per the Gemara, maskana); `p_yose_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_yose_service` (yesh in `unfit_service`, per the Gemara, maskana) [where kind is kolel/together]; `p_yose_service_once` (yesh in `unfit_service`, per the Gemara, maskana) [plain-text condition, not read: 'Both bans come at once (bat achat). Such as one who came of age on Shabbat.'].

Sources: Yevamot 32b:5; Yevamot 32a:13; Keritot 14b:9; Keritot 14b:11; Yevamot 33b:4; Yevamot 33b:3; Yevamot 33a:4.

### R. Yose, as Ritva (R. Yom Tov b. Avraham) reads it

Frame `r_yose/ritva`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {field}: fits if filled (1 value): `unfit_service.field` = holy
- {weight}: fits if filled (3 values): `brothers_wife_then_sister.weight` = graver, `melika.weight` = lighter, `unfit_service.weight` = lighter

Rows: `p_ritva_dead_first` (ein in `brothers_wife_then_sister`, per Ritva (R. Yom Tov b. Avraham), maskana) [where kind is plain/kolel]; `p_yose_married_first_ritva` (ein in `married_then_mother_in_law`, per Ritva (R. Yom Tov b. Avraham), maskana) [plain-text condition, not read: 'Not in a wider ban (kolel), even a graver one.']; `p_yose_melika` (yesh in `melika`, per the Gemara, maskana) [where kind is together]; `p_yose_service` (yesh in `unfit_service`, per the Gemara, maskana) [where kind is kolel/together]; `p_yose_service_once` (yesh in `unfit_service`, per the Gemara, maskana) [plain-text condition, not read: 'Both bans come at once (bat achat). Such as one who came of age on Shabbat.'].

Sources: Yevamot 32b:4; Ritva on Yevamot 32b:2; Ritva on Chullin 101a:2; Yevamot 33b:4; Yevamot 33b:3; Yevamot 33a:4.

### R. Yose HaGelili, as Rava reads it

Frame `r_yose_haglili/rava`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `kind`, `weight`.
Under those features: fits if filled: `impure_ate_impure.weight` = lighter.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {weight}: fits if filled (1 value): `impure_ate_impure.weight` = lighter

Rows: `p_galili_impure` (ein in `impure_ate_impure`, per Rava, maskana) [plain-text condition, not read: 'Not in a wider ban (kolel): 'we do not say since'. Whether the man's impurity is the graver ban here is left open (Chullin 101a:13-14).']; `p_galili_olah` (yesh in `sinew_olah`, per Rava, maskana) [where kind is kolel, weight is graver]; `p_galili_sinew` (ein in `sinew_carcass`, per Rava, maskana) [where kind is plain/kolel, weight is same/lighter].

Sources: Chullin 101a:8; Chullin 101a:12; Chullin 101a:6; Chullin 101a:7.

### Sages against R. Shimon (carcass on Yom Kippur, Kiddushin 77b), plain reading

Frame `rabbanan_carcass_yk/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `weight`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {weight}: fits as recorded
- {kind}: fits as recorded

Rows: `p_rabbanan_sister` (ein in `widowed_sister`, per the Gemara, maskana) [where weight is lighter]; `p_rabbanan_yk` (yesh in `carcass_yom_kippur`, per the Gemara, maskana) [where weight is graver].

Sources: Kiddushin 77b:11; Kiddushin 77b:12; Kiddushin 77b:10.

### Sages against R. Shimon (carcass on Yom Kippur, Kiddushin 77b), as Rashi reads it

Frame `rabbanan_carcass_yk/rashi`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `weight`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {weight}: fits as recorded
- {kind}: fits as recorded

Rows: `p_rabbanan_sister` (ein in `widowed_sister`, per the Gemara, maskana) [where weight is lighter]; `p_rabbanan_yk` (yesh in `carcass_yom_kippur`, per the Gemara, maskana) [where weight is graver]; `p_rabbanan_yk_rashi` (yesh in `carcass_yom_kippur`, per Rashi, maskana) [plain-text condition, not read: 'It is a wider ban (kolel).'].

Sources: Kiddushin 77b:11; Kiddushin 77b:12; Kiddushin 77b:10; Rashi on Shevuot 24a:1:1.

### Sages against R. Shimon (carcass on Yom Kippur, Kiddushin 77b), as Ritva (R. Yom Tov b. Avraham) reads it

Frame `rabbanan_carcass_yk/ritva`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `kind`, `weight`, `field`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits as recorded
- {weight}: fits as recorded

Rows: `p_rabbanan_sister` (ein in `widowed_sister`, per the Gemara, maskana) [where weight is lighter]; `p_rabbanan_yk` (yesh in `carcass_yom_kippur`, per the Gemara, maskana) [where weight is graver]; `p_ritva_sister` (ein in `widowed_sister`, per Ritva (R. Yom Tov b. Avraham), maskana) [where weight is lighter, field is other]; `p_ritva_yk` (yesh in `carcass_yom_kippur`, per Ritva (R. Yom Tov b. Avraham), maskana) [where kind is kolel, weight is graver].

Sources: Kiddushin 77b:11; Kiddushin 77b:12; Kiddushin 77b:10; Ritva on Kiddushin 77b:5; Ritva on Kiddushin 77b:4.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 21 rows count, 90 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_carcass.kind` = kolel, `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (3 values): `fat_of_carcass.kind` = kolel, `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (18 values): `dead_meat_in_milk.weight` = lighter, `exchanged_brides.weight` = graver, `fat_of_carcass.weight` = graver, `fat_of_living_terefa.weight` = graver, `fathers_wife.weight` = graver, `figs_and_grapes.weight` = graver, `four_offerings.weight` = graver, `limb_of_terefa.weight` = graver, `melika.weight` = graver, `oath_against_commandment.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_to_break_commandment.weight` = lighter, `oath_wider.weight` = graver, `plain_ban.weight` = lighter, `same_loaf.weight` = lighter, `shabbat_yom_kippur.weight` = graver, `widow_in_order.weight` = graver, `widow_reversed.weight` = lighter

Rows: `p_rambam_brides` (yesh in `exchanged_brides`, per own words, maskana) [where kind is kolel/mosif/together]; `p_rambam_brides_code` (yesh in `exchanged_brides`, per own words, maskana) [plain-text condition, not read: 'A wider ban, one that adds, or both at once.']; `p_rambam_commandment` (ein in `oath_to_break_commandment`, per own words, maskana) [plain-text condition, not read: 'He used an oath. A vow does take effect, since it falls on the thing and not on the man.']; `p_rambam_eating` (yesh in `four_offerings`, per own words, maskana) [where kind is kolel/mosif/together]; `p_rambam_fat` (yesh in `fat_of_carcass`, per own words, maskana) [plain-text condition, not read: 'It takes in the meat, which was permitted.']; `p_rambam_fat_three` (yesh in `fat_of_living_terefa`, per own words, maskana) [plain-text condition, not read: 'He is liable for all three.']; `p_rambam_fathers_wife` (yesh in `fathers_wife`, per own words, maskana) [where kind is mosif]; `p_rambam_figs` (yesh in `figs_and_grapes`, per own words, maskana) [plain-text condition, not read: 'It is a wider ban (kolel).']; `p_rambam_limb` (yesh in `limb_of_terefa`, per own words, maskana) [plain-text condition, not read: 'Both bans come at once (bat achat). Tearing off the limb made the animal terefa.']; `p_rambam_loaf` (ein in `same_loaf`, per own words, maskana) [plain-text condition, not read: 'Unless the second oath is wider (kolel), as in Oaths 4:11, or he breaks it by a smaller amount, as in Oaths 4:10. If the first is released, he is liable by the second.']; `p_rambam_matza` (yesh in `oath_against_commandment`, per own words, maskana) [plain-text condition, not read: 'It is a wider ban (kolel).']; `p_rambam_melika` (yesh in `melika`, per own words, maskana) [plain-text condition, not read: 'Both bans come at once (bat achat).']; `p_rambam_milk` (ein in `dead_meat_in_milk`, per own words, maskana) [where kind is plain]; `p_rambam_oath` (yesh in `oath_wider`, per own words, maskana) [plain-text condition, not read: 'It is a wider ban (kolel).']; `p_rambam_olah` (yesh in `sinew_olah`, per own words, maskana) [plain-text condition, not read: 'It is a wider ban (kolel).']; `p_rambam_order` (yesh in `widow_in_order`, per own words, maskana) [plain-text condition, not read: 'It adds to the first ban (mosif).']; `p_rambam_plain` (ein in `plain_ban`, per own words, maskana) [where kind is plain]; `p_rambam_reversed` (ein in `widow_reversed`, per own words, maskana) [plain-text condition, not read: 'The second ban adds nothing to the first.']; `p_rambam_shabbat` (yesh in `shabbat_yom_kippur`, per own words, maskana) [plain-text condition, not read: 'Both bans come at once (bat achat).']; `p_rambam_sinew` (yesh in `sinew_carcass`, per own words, maskana) [plain-text condition, not read: 'It is a wider ban (kolel).']; `p_rambam_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Rambam on Mishnah Yevamot 3:10:1; Mishneh Torah, Offerings for Unintentional Transgressions 4:1; Mishneh Torah, Forbidden Intercourse 2:1; Mishneh Torah, Vows 3:7; Mishneh Torah, Forbidden Foods 14:18; Mishneh Torah, Forbidden Foods 14:19; Mishneh Torah, Forbidden Foods 7:2; Mishneh Torah, Forbidden Foods 5:5; Mishneh Torah, Offerings for Unintentional Transgressions 4:2; Mishneh Torah, Offerings for Unintentional Transgressions 4:3; Mishneh Torah, Oaths 4:11; Mishneh Torah, Oaths 6:17; Mishneh Torah, Oaths 4:10; Mishneh Torah, Oaths 5:18; Mishneh Torah, Sacrificial Procedure 11:9; Mishneh Torah, Forbidden Foods 9:6; Mishneh Torah, Oaths 5:10; Mishneh Torah, Forbidden Foods 8:6; Mishneh Torah, Forbidden Intercourse 17:9; Mishneh Torah, Forbidden Intercourse 17:10; Mishneh Torah, Forbidden Intercourse 17:8; Mishneh Torah, Heave Offerings 10:25; Mishneh Torah, Offerings for Unintentional Transgressions 6:6; Mishneh Torah, Oaths 5:11; Mishneh Torah, Oaths 5:9.

### Rambam (Mishneh Torah), as Kesef Mishneh (R. Yosef Karo) reads it

Frame `rambam/kesef_mishneh`. 22 rows count, 96 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_carcass.kind` = kolel, `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (3 values): `fat_of_carcass.kind` = kolel, `fat_of_living_terefa.kind` = kolel, `limb_of_terefa.kind` = kolel
- {weight}: fits if filled (19 values): `dead_meat_in_milk.weight` = lighter, `exchanged_brides.weight` = graver, `fat_of_carcass.weight` = graver, `fat_of_living_terefa.weight` = graver, `fathers_wife.weight` = graver, `figs_and_grapes.weight` = graver, `four_offerings.weight` = graver, `limb_of_terefa.weight` = graver, `melika.weight` = graver, `oath_against_commandment.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_to_break_commandment.weight` = lighter, `oath_wider.weight` = graver, `plain_ban.weight` = lighter, `same_loaf.weight` = lighter, `shabbat_yom_kippur.weight` = graver, `unfit_service.weight` = graver, `widow_in_order.weight` = graver, `widow_reversed.weight` = lighter

Rows: `p_rambam_brides` (yesh in `exchanged_brides`, per own words, maskana) [where kind is kolel/mosif/together]; `p_rambam_brides_code` (yesh in `exchanged_brides`, per own words, maskana) [plain-text condition, not read: 'A wider ban, one that adds, or both at once.']; `p_rambam_commandment` (ein in `oath_to_break_commandment`, per own words, maskana) [plain-text condition, not read: 'He used an oath. A vow does take effect, since it falls on the thing and not on the man.']; `p_rambam_eating` (yesh in `four_offerings`, per own words, maskana) [where kind is kolel/mosif/together]; `p_rambam_fat` (yesh in `fat_of_carcass`, per own words, maskana) [plain-text condition, not read: 'It takes in the meat, which was permitted.']; `p_rambam_fat_three` (yesh in `fat_of_living_terefa`, per own words, maskana) [plain-text condition, not read: 'He is liable for all three.']; `p_rambam_fathers_wife` (yesh in `fathers_wife`, per own words, maskana) [where kind is mosif]; `p_rambam_figs` (yesh in `figs_and_grapes`, per own words, maskana) [plain-text condition, not read: 'It is a wider ban (kolel).']; `p_rambam_limb` (yesh in `limb_of_terefa`, per own words, maskana) [plain-text condition, not read: 'Both bans come at once (bat achat). Tearing off the limb made the animal terefa.']; `p_rambam_loaf` (ein in `same_loaf`, per own words, maskana) [plain-text condition, not read: 'Unless the second oath is wider (kolel), as in Oaths 4:11, or he breaks it by a smaller amount, as in Oaths 4:10. If the first is released, he is liable by the second.']; `p_rambam_matza` (yesh in `oath_against_commandment`, per own words, maskana) [plain-text condition, not read: 'It is a wider ban (kolel).']; `p_rambam_melika` (yesh in `melika`, per own words, maskana) [plain-text condition, not read: 'Both bans come at once (bat achat).']; `p_rambam_milk` (ein in `dead_meat_in_milk`, per own words, maskana) [where kind is plain]; `p_rambam_oath` (yesh in `oath_wider`, per own words, maskana) [plain-text condition, not read: 'It is a wider ban (kolel).']; `p_rambam_olah` (yesh in `sinew_olah`, per own words, maskana) [plain-text condition, not read: 'It is a wider ban (kolel).']; `p_rambam_order` (yesh in `widow_in_order`, per own words, maskana) [plain-text condition, not read: 'It adds to the first ban (mosif).']; `p_rambam_plain` (ein in `plain_ban`, per own words, maskana) [where kind is plain]; `p_rambam_reversed` (ein in `widow_reversed`, per own words, maskana) [plain-text condition, not read: 'The second ban adds nothing to the first.']; `p_rambam_service` (yesh in `unfit_service`, per Kesef Mishneh (R. Yosef Karo), maskana) [where kind is kolel]; `p_rambam_shabbat` (yesh in `shabbat_yom_kippur`, per own words, maskana) [plain-text condition, not read: 'Both bans come at once (bat achat).']; `p_rambam_sinew` (yesh in `sinew_carcass`, per own words, maskana) [plain-text condition, not read: 'It is a wider ban (kolel).']; `p_rambam_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain].

Sources: Rambam on Mishnah Yevamot 3:10:1; Mishneh Torah, Offerings for Unintentional Transgressions 4:1; Mishneh Torah, Forbidden Intercourse 2:1; Mishneh Torah, Vows 3:7; Mishneh Torah, Forbidden Foods 14:18; Mishneh Torah, Forbidden Foods 14:19; Mishneh Torah, Forbidden Foods 7:2; Mishneh Torah, Forbidden Foods 5:5; Mishneh Torah, Offerings for Unintentional Transgressions 4:2; Mishneh Torah, Offerings for Unintentional Transgressions 4:3; Mishneh Torah, Oaths 4:11; Mishneh Torah, Oaths 6:17; Mishneh Torah, Oaths 4:10; Mishneh Torah, Oaths 5:18; Mishneh Torah, Sacrificial Procedure 11:9; Mishneh Torah, Forbidden Foods 9:6; Mishneh Torah, Oaths 5:10; Mishneh Torah, Forbidden Foods 8:6; Mishneh Torah, Forbidden Intercourse 17:9; Mishneh Torah, Forbidden Intercourse 17:10; Mishneh Torah, Forbidden Intercourse 17:8; Mishneh Torah, Heave Offerings 10:25; Mishneh Torah, Admission into the Sanctuary 9:12; Kessef Mishneh on Mishneh Torah, Admission into the Sanctuary 9:12:1; Mishneh Torah, Offerings for Unintentional Transgressions 6:6; Mishneh Torah, Oaths 5:11; Mishneh Torah, Oaths 5:9.

### Rava, plain reading

Frame `rava/plain`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `fat_of_carcass.kind` = kolel, `oath_then_nazirite.kind` = kolel.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (2 values): `fat_of_carcass.kind` = kolel, `oath_then_nazirite.kind` = kolel
- {weight}: fits if filled (4 values): `fat_of_carcass.weight` = graver, `figs_and_grapes.weight` = graver, `oath_then_nazirite.weight` = graver, `same_loaf.weight` = lighter

Rows: `p_rava_fat` (yesh in `fat_of_carcass`, per own words, maskana) [plain-text condition, not read: 'A verse says so.']; `p_rava_figs` (yesh in `figs_and_grapes`, per own words, maskana) [where kind is kolel]; `p_rava_loaf` (ein in `same_loaf`, per own words, maskana) [plain-text condition, not read: 'As long as the first oath stands. If a sage releases it, the second takes its place.']; `p_rava_nazirite` (yesh in `oath_then_nazirite`, per own words, maskana) [plain-text condition, not read: 'He had sworn to drink.'].

Sources: Zevachim 70a:8; Shevuot 24b:5; Shevuot 24b:7; Shevuot 27b:15; Nedarim 18a:7; Nedarim 18a:8; Nazir 4a:2.

### Ritva (R. Yom Tov b. Avraham), plain reading

Frame `ritva/plain`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (1 value): `tevel_leaven.kind` = kolel
- {weight}: fits if filled (2 values): `oath_against_commandment.weight` = graver, `same_loaf.weight` = same

Rows: `p_ritva_loaf` (ein in `same_loaf`, per own words, maskana) [plain-text condition, not read: 'As long as the first oath stands. The second one is there: it hangs and waits, and if the first is released it takes its place.']; `p_ritva_matza` (yesh in `oath_against_commandment`, per own words, maskana) [plain-text condition, not read: 'A wider ban (kolel), against a positive commandment and by sitting still. An oath to eat carcass does not take effect even so.']; `p_ritva_mil` (yesh in `mother_in_law_then_married`, per own words, maskana) [plain-text condition, not read: 'It adds to the first ban (mosif).']; `p_ritva_tevel` (yesh in `tevel_leaven`, per own words, maskana).

Sources: Ritva on Shevuot 27b:3; Ritva on Shevuot 24a:3; Ritva on Yevamot 32b:3; Ritva on Pesachim 35b:1.

### Sefer HaChinukh, plain reading

Frame `sefer_hachinukh/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits as recorded
- {weight}: fits if filled (3 values): `plain_ban.weight` = graver, `widow_in_order.weight` = lighter, `widow_reversed.weight` = graver

Rows: `p_chinukh_order` (yesh in `widow_in_order`, per own words, maskana) [plain-text condition, not read: 'It adds to the first ban (mosif).']; `p_chinukh_plain` (ein in `plain_ban`, per own words, maskana) [where kind is plain]; `p_chinukh_reversed` (ein in `widow_reversed`, per own words, maskana) [plain-text condition, not read: 'The second ban adds nothing to the first.'].

Sources: Sefer HaChinukh 268:4.

### Shmuel, plain reading, within: First answer (Chullin 113b:10)

Frame `shmuel/plain [First answer (Chullin 113b:10)]`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits as recorded
- {weight}: fits if filled (1 value): `dead_meat_in_milk.weight` = lighter
- {field}: fits if filled (1 value): `impure_teruma.field` = holy

Rows: `p_shmuel_milk` (yesh in `dead_meat_in_milk`, per the Gemara, contested); `p_shmuel_teruma_verse` (ein in `impure_teruma`, per the Gemara, contested) [plain-text condition, not read: 'A verse excludes it here. Elsewhere one ban does take effect on another.'].

Sources: Chullin 113b:8; Chullin 113b:10.

### Shmuel, plain reading, within: Second answer (Chullin 113b:10)

Frame `shmuel/plain [Second answer (Chullin 113b:10)]`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits as recorded
- {weight}: fits if filled (1 value): `dead_meat_in_milk.weight` = lighter
- {field}: fits if filled (1 value): `impure_teruma.field` = holy

Rows: `p_shmuel_milk_verse` (yesh in `dead_meat_in_milk`, per the Gemara, contested) [plain-text condition, not read: 'A verse says so for meat in milk. Elsewhere one ban does not take effect on another.']; `p_shmuel_teruma_rule` (ein in `impure_teruma`, per the Gemara, contested) [plain-text condition, not read: 'Unless a verse says so, as it does for meat in milk.'].

Sources: Chullin 113b:10.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `oath_then_nazirite.kind` = mosif.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (1 value): `oath_then_nazirite.kind` = mosif
- {weight}: fits if filled (4 values): `oath_against_commandment.weight` = lighter, `oath_on_carcass.weight` = graver, `oath_then_nazirite.weight` = graver, `same_loaf.weight` = graver

Rows: `p_sa_fast` (yesh in `oath_against_commandment`, per own words, maskana) [plain-text condition, not read: 'It is a wider ban (kolel).']; `p_sa_loaf` (ein in `same_loaf`, per own words, maskana) [plain-text condition, not read: 'Unless the second oath is wider (kolel), as in Yoreh De'ah 238:6. If the first is released, the second takes effect.']; `p_sa_loaf_vow` (ein in `same_loaf`, per own words, maskana) [plain-text condition, not read: 'A vow on what he has already forbidden himself by an oath. He is liable for the oath only.']; `p_sa_nazirite` (ein in `oath_then_nazirite`, per own words, maskana) [plain-text condition, not read: 'He had sworn not to drink. If the oath is released, naziriteship takes effect.']; `p_sa_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain]; `p_sa_vow_specific` (ein in `oath_on_carcass`, per own words, maskana) [plain-text condition, not read: 'A vow on a prohibition of the Torah, to keep it or to break it.'].

Sources: Shulchan Arukh, Orach Chayim 570:3; Shulchan Arukh, Yoreh De'ah 239:13; Shulchan Arukh, Yoreh De'ah 238:6; Shulchan Arukh, Yoreh De'ah 215:5; Shulchan Arukh, Yoreh De'ah 238:4.

### Shulchan Arukh (R. Yosef Karo), as Beit Yosef (R. Yosef Karo) reads it

Frame `shulchan_arukh/beit_yosef`. 8 rows count, 15 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `oath_then_nazirite.kind` = mosif.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (1 value): `oath_then_nazirite.kind` = mosif
- {weight}: fits if filled (6 values): `figs_and_grapes.weight` = graver, `oath_against_commandment.weight` = graver, `oath_on_carcass.weight` = lighter, `oath_then_nazirite.weight` = lighter, `oath_wider.weight` = graver, `same_loaf.weight` = lighter

Rows: `p_sa_fast` (yesh in `oath_against_commandment`, per own words, maskana) [plain-text condition, not read: 'It is a wider ban (kolel).']; `p_sa_figs` (yesh in `figs_and_grapes`, per Beit Yosef (R. Yosef Karo), maskana) [where kind is kolel]; `p_sa_loaf` (ein in `same_loaf`, per own words, maskana) [plain-text condition, not read: 'Unless the second oath is wider (kolel), as in Yoreh De'ah 238:6. If the first is released, the second takes effect.']; `p_sa_loaf_vow` (ein in `same_loaf`, per own words, maskana) [plain-text condition, not read: 'A vow on what he has already forbidden himself by an oath. He is liable for the oath only.']; `p_sa_nazirite` (ein in `oath_then_nazirite`, per own words, maskana) [plain-text condition, not read: 'He had sworn not to drink. If the oath is released, naziriteship takes effect.']; `p_sa_oath` (yesh in `oath_wider`, per Beit Yosef (R. Yosef Karo), maskana) [where kind is kolel]; `p_sa_specific` (ein in `oath_on_carcass`, per own words, maskana) [where kind is plain]; `p_sa_vow_specific` (ein in `oath_on_carcass`, per own words, maskana) [plain-text condition, not read: 'A vow on a prohibition of the Torah, to keep it or to break it.'].

Sources: Shulchan Arukh, Orach Chayim 570:3; Shulchan Arukh, Yoreh De'ah 238:6; Beit Yosef, Yoreh De'ah 238:9:1; Shulchan Arukh, Yoreh De'ah 239:13; Shulchan Arukh, Yoreh De'ah 215:5; Beit Yosef, Yoreh De'ah 238:7:1; Shulchan Arukh, Yoreh De'ah 238:4.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `limb_of_terefa.kind` | kolel | 26 | `r_yochanan/plain [First account (Chullin 103a:12-13)] #p_fat_three_1`, `r_yochanan/plain [First account (Chullin 103a:12-13)] #p_fat_two_1`, `r_yochanan/plain [Second account (Chullin 103a:14)] #p_fat_three_2`, `r_yochanan/plain [Second account (Chullin 103a:14)] #p_fat_two_2`, `r_yochanan/plain [Third account (Chullin 103a:15-103b:1)] #p_fat_three_3`, `r_yochanan/plain [Third account (Chullin 103a:15-103b:1)] #p_fat_two_3`, `r_yochanan/abaye [First account (Chullin 103a:12-13)] #p_fat_three_1`, `r_yochanan/abaye [First account (Chullin 103a:12-13)] #p_fat_two_1`, `r_yochanan/abaye [Second account (Chullin 103a:14)] #p_fat_three_2`, `r_yochanan/abaye [Second account (Chullin 103a:14)] #p_fat_two_2`, `r_yochanan/abaye [Third account (Chullin 103a:15-103b:1)] #p_fat_three_3`, `r_yochanan/abaye [Third account (Chullin 103a:15-103b:1)] #p_fat_two_3`, `r_yochanan/r_abahu [First account (Chullin 103a:12-13)] #p_fat_three_1`, `r_yochanan/r_abahu [Second account (Chullin 103a:14)] #p_fat_three_2`, `r_yochanan/r_abahu [Third account (Chullin 103a:15-103b:1)] #p_fat_three_3`, `r_yochanan/r_chiya_b_abba [First account (Chullin 103a:12-13)] #p_fat_two_1`, `r_yochanan/r_chiya_b_abba [Second account (Chullin 103a:14)] #p_fat_two_2`, `r_yochanan/r_chiya_b_abba [Third account (Chullin 103a:15-103b:1)] #p_fat_two_3`, `r_yochanan/rava [First account (Chullin 103a:12-13)] #p_fat_three_1`, `r_yochanan/rava [First account (Chullin 103a:12-13)] #p_fat_two_1`, `r_yochanan/rava [Second account (Chullin 103a:14)] #p_fat_three_2`, `r_yochanan/rava [Second account (Chullin 103a:14)] #p_fat_two_2`, `r_yochanan/rava [Third account (Chullin 103a:15-103b:1)] #p_fat_three_3`, `r_yochanan/rava [Third account (Chullin 103a:15-103b:1)] #p_fat_two_3`, `rambam/plain`, `rambam/kesef_mishneh` |
| `fat_of_living_terefa.kind` | kolel | 14 | `r_yochanan/plain [First account (Chullin 103a:12-13)] #p_fat_three_1`, `r_yochanan/plain [Second account (Chullin 103a:14)] #p_fat_three_2`, `r_yochanan/plain [Third account (Chullin 103a:15-103b:1)] #p_fat_three_3`, `r_yochanan/abaye [First account (Chullin 103a:12-13)] #p_fat_three_1`, `r_yochanan/abaye [Second account (Chullin 103a:14)] #p_fat_three_2`, `r_yochanan/abaye [Third account (Chullin 103a:15-103b:1)] #p_fat_three_3`, `r_yochanan/r_abahu [First account (Chullin 103a:12-13)] #p_fat_three_1`, `r_yochanan/r_abahu [Second account (Chullin 103a:14)] #p_fat_three_2`, `r_yochanan/r_abahu [Third account (Chullin 103a:15-103b:1)] #p_fat_three_3`, `r_yochanan/rava [First account (Chullin 103a:12-13)] #p_fat_three_1`, `r_yochanan/rava [Second account (Chullin 103a:14)] #p_fat_three_2`, `r_yochanan/rava [Third account (Chullin 103a:15-103b:1)] #p_fat_three_3`, `rambam/plain`, `rambam/kesef_mishneh` |
| `oath_then_nazirite.kind` | together | 14 | `r_shimon/plain #p_shimon_fat_holy`, `r_shimon/plain #p_shimon_fat_not`, `r_shimon/r_zeira #p_shimon_fat_holy`, `r_shimon/r_zeira #p_shimon_fat_not`, `r_shimon/rav_ashi #p_shimon_fat_holy`, `r_shimon/rav_ashi #p_shimon_fat_not`, `r_shimon/rav_sheshet #p_shimon_fat_holy`, `r_shimon/rav_sheshet #p_shimon_fat_not`, `r_shimon/rava #p_shimon_fat_holy`, `r_shimon/rava #p_shimon_fat_not`, `r_shimon/reish_lakish #p_shimon_fat_holy`, `r_shimon/reish_lakish #p_shimon_fat_not`, `r_shimon/tosafot #p_shimon_fat_holy`, `r_shimon/tosafot #p_shimon_fat_not` |
| `fat_of_living_terefa.kind` | mosif | 12 | `r_yochanan/plain [First account (Chullin 103a:12-13)] #p_fat_two_1`, `r_yochanan/plain [Second account (Chullin 103a:14)] #p_fat_two_2`, `r_yochanan/plain [Third account (Chullin 103a:15-103b:1)] #p_fat_two_3`, `r_yochanan/abaye [First account (Chullin 103a:12-13)] #p_fat_two_1`, `r_yochanan/abaye [Second account (Chullin 103a:14)] #p_fat_two_2`, `r_yochanan/abaye [Third account (Chullin 103a:15-103b:1)] #p_fat_two_3`, `r_yochanan/r_chiya_b_abba [First account (Chullin 103a:12-13)] #p_fat_two_1`, `r_yochanan/r_chiya_b_abba [Second account (Chullin 103a:14)] #p_fat_two_2`, `r_yochanan/r_chiya_b_abba [Third account (Chullin 103a:15-103b:1)] #p_fat_two_3`, `r_yochanan/rava [First account (Chullin 103a:12-13)] #p_fat_two_1`, `r_yochanan/rava [Second account (Chullin 103a:14)] #p_fat_two_2`, `r_yochanan/rava [Third account (Chullin 103a:15-103b:1)] #p_fat_two_3` |
| `fat_of_offering.kind` | kolel | 7 | `r_shimon/plain #p_shimon_fat_not`, `r_shimon/r_zeira #p_shimon_fat_not`, `r_shimon/rav_ashi #p_shimon_fat_not`, `r_shimon/rav_sheshet #p_shimon_fat_not`, `r_shimon/rava #p_shimon_fat_not`, `r_shimon/reish_lakish #p_shimon_fat_not`, `r_shimon/tosafot #p_shimon_fat_not` |
| `fat_of_offering.kind` | together | 7 | `r_shimon/plain #p_shimon_fat_holy`, `r_shimon/r_zeira #p_shimon_fat_holy`, `r_shimon/rav_ashi #p_shimon_fat_holy`, `r_shimon/rav_sheshet #p_shimon_fat_holy`, `r_shimon/rava #p_shimon_fat_holy`, `r_shimon/reish_lakish #p_shimon_fat_holy`, `r_shimon/tosafot #p_shimon_fat_holy` |
| `married_then_mother_in_law.kind` | mosif | 4 | `r_yose/plain`, `r_yose/rav_ashi #p_yose_service`, `l_yose_kolel`, `l_yose_kolel_ritva` |
| `daughter_and_sister.kind` | kolel | 3 | `r_meir/plain`, `r_meir/rav`, `r_meir/ritva` |
| `fat_of_carcass.kind` | kolel | 3 | `rambam/plain`, `rambam/kesef_mishneh`, `rava/plain` |
| `tevel_leaven.kind` | kolel | 3 | `r_shimon/rav_sheshet #p_shimon_fat_holy`, `r_shimon/rav_sheshet #p_shimon_fat_not`, `ritva/plain` |
| `impure_ate_impure.weight` | lighter | 2 | `r_yose_haglili/rava`, `l_galili_galili` |
| `oath_then_nazirite.kind` | mosif | 2 | `shulchan_arukh/plain`, `shulchan_arukh/beit_yosef` |
| `unfit_service.field` | holy | 2 | `r_yose/rava`, `r_yose/ritva` |
| `fathers_wife.weight` | lighter | 1 | `r_yose/rashi` |
| `married_then_mother_in_law.kind` | kolel | 1 | `l_yose_yose` |
| `married_then_mother_in_law.kind` | plain | 1 | `r_yose/r_abahu` |
| `melika.weight` | lighter | 1 | `r_yose/rashi` |
| `oath_then_nazirite.kind` | kolel | 1 | `rava/plain` |
| `plain_ban.weight` | lighter | 1 | `r_yehuda/plain` |
| `sinew_impure.kind` | kolel | 1 | `l_yehuda_yehuda` |
| `unfit_service.weight` | lighter | 1 | `r_yose/rashi` |
| `wifes_sister_then_brother.weight` | graver | 1 | `r_yose/rashi` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_akiva_shabbat_first` (ein in `shabbat_yom_kippur`, per the Gemara, reversed) [plain-text condition, not read: 'He is liable for one of the two days only.'] in `r_akiva/plain` (the reading names no feature, so tested on the whole schema: `kind`, `weight`, `source`, `field`): fits with the other rows of that reading. Sources: Chullin 101b:1; Chullin 101b:2.
- `p_exempt_first` (ein in `dead_meat_in_milk`, per the Gemara, rejected) in `ami_asi_exempt/plain` (the reading names no feature, so tested on the whole schema: `kind`, `weight`, `source`, `field`): fits with the other rows of that reading. Sources: Chullin 113b:13.
- `p_galili_shabbat_abaye` (ein in `shabbat_yom_kippur`, per Abaye, rejected) [plain-text condition, not read: 'Shabbat comes first, since it is fixed, while the court sets Yom Kippur.'] in `r_yose_haglili/abaye` (the reading names no feature, so tested on the whole schema: `kind`, `weight`, `source`, `field`): fits with the other rows of that reading. Sources: Chullin 101b:5.
- `p_galili_shabbat_first` (yesh in `shabbat_yom_kippur`, per the Gemara, reversed) [plain-text condition, not read: 'Two verses say so, one for each day.'] in `r_yose_haglili/plain` (the reading names no feature, so tested on the whole schema: `kind`, `weight`, `source`, `field`): fits with the other rows of that reading. Sources: Chullin 101b:1; Chullin 101b:2.
- `p_galili_shabbat_yochanan` (ein in `shabbat_yom_kippur`, per R. Yochanan, rejected) [plain-text condition, not read: 'He is liable for Shabbat and not for Yom Kippur.'] in `r_yose_haglili/r_yochanan` (the reading names no feature, so tested on the whole schema: `kind`, `weight`, `source`, `field`): fits with the other rows of that reading. Sources: Chullin 101b:4.
- `p_kappara_melika` (ein in `melika`, per the Gemara, rejected) [plain-text condition, not read: 'Not even when both come at once (bat achat), in R. Shimon's name.'] in `bar_kappara/plain` (tested on the features that reading names: `kind`): fits with the other rows of that reading. Sources: Yevamot 32b:10; Yevamot 33b:2.
- `p_lashes_first` (yesh in `dead_meat_in_milk`, per the Gemara, rejected) in `ami_asi_lashes/plain` (the reading names no feature, so tested on the whole schema: `kind`, `weight`, `source`, `field`): fits with the other rows of that reading. Sources: Chullin 113b:13.
- `p_mishna_sinew_grave` (yesh in `sinew_firstborn`, per the Gemara, rejected) [plain-text condition, not read: 'A graver ban on a lighter one: the sinew's ban binds the sons of Noah too.'] in `mishna_chullin_89b/plain` (tested on the features that reading names: `kind`): fits with the other rows of that reading. Sources: Chullin 90a:2.
- `p_rabbanan_tevel` (yesh in `tevel_leaven`, per Ravina, rejected) [plain-text condition, not read: 'It takes effect, but not alone: the ban of tevel is there too.'] in `rabbanan_carcass_yk/ravina` (tested on the features that reading names: `weight`): fits with the other rows of that reading. Sources: Pesachim 36a:2.
- `p_shimon_melika_bk` (ein in `melika`, per the Gemara, rejected) [plain-text condition, not read: 'Not even when both come at once (bat achat).'] in `r_shimon/plain #p_shimon_melika_bk #p_shimon_fat_not` (tested on the features that reading names: `kind`): conflicts with that reading whatever the unknown values: `p_shimon_melika_bk` (ein) against `p_shimon_brides` (yesh). Sources: Yevamot 34a:9; Yevamot 34a:10; Yevamot 33a:8; Yevamot 33b:2.
- `p_yehuda_sinew_once` (yesh in `sinew_impure`, per the Gemara, rejected) [plain-text condition, not read: 'Both bans come at once (bat achat).'] in `r_yehuda/plain` (tested on the features that reading names: `weight`): conflicts with that reading unless unknown values are filled: `plain_ban.weight` = lighter. Sources: Chullin 100b:8.
- `p_yose_dead_first_plain` (yesh in `brothers_wife_then_sister`, per the Gemara, rejected) in `r_yose/plain` (tested on the features that reading names: `kind`): conflicts with that reading unless unknown values are filled: `married_then_mother_in_law.kind` = mosif. Sources: Yevamot 32a:8; Yevamot 32a:12.
- `p_yose_mil_plain` (ein in `mother_in_law_then_married`, per the Gemara, rejected) in `r_yose/plain` (tested on the features that reading names: `kind`): fits with the other rows of that reading. Sources: Yevamot 32a:12; Yevamot 32a:13.
- `p_yose_service_bk` (ein in `unfit_service`, per the Gemara, rejected) [where kind is plain/kolel] in `r_yose/plain #p_yose_service_bk` (tested on the features that reading names: `kind`): conflicts with that reading whatever the unknown values: `p_yose_service_bk` (ein) against `p_yose_service_once` (yesh). Sources: Yevamot 33a:1; Yevamot 33a:4; Yevamot 33b:4.
- `p_yose_service_once_bk` (ein in `unfit_service`, per the Gemara, rejected) [plain-text condition, not read: 'Not even when both come at once (bat achat).'] in `r_yose/plain #p_yose_service_once_bk` (tested on the features that reading names: `kind`): conflicts with that reading whatever the unknown values: `p_yose_service_once_bk` (ein) against `p_yose_service` (yesh). Sources: Yevamot 33b:3; Yevamot 33b:4; Yevamot 33a:4.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'A graver ban on a lighter one: the sinew's ban binds the sons of Noah too.': `p_mishna_sinew_grave`.
- 'A verse excludes it here. Elsewhere one ban does take effect on another.': `p_shmuel_teruma_verse`.
- 'A verse excludes it: only for teruma that he profanes, and this was profaned already.': `p_elazar_teruma`.
- 'A verse says so for meat in milk. Elsewhere one ban does not take effect on another.': `p_shmuel_milk_verse`.
- 'A verse says so, and fat is a light ban: it was permitted out of its own rule.': `p_tosafot_fat`.
- 'A verse says so.': `p_rava_fat`, `p_maggid_fat`.
- 'A verse says so: 'from wine and strong drink he shall abstain'. He had sworn to drink.': `p_shimon_nazirite`, `p_rabbanan_nazirite`.
- 'A vow on a prohibition of the Torah, to keep it or to break it.': `p_sa_vow_specific`.
- 'A vow on what he has already forbidden himself by an oath. He is liable for the oath only.': `p_sa_loaf_vow`.
- 'A wider ban (kolel), against a positive commandment and by sitting still. An oath to eat carcass does not take effect even so.': `p_rashba_matza`, `p_ritva_matza`.
- 'A wider ban (kolel), against a positive commandment by sitting still, when he did not name the thing of the commandment itself. An oath to eat carcass does not take effect even so.': `p_meiri_matza`.
- 'A wider ban (kolel), and only against a positive commandment, not against a prohibition.': `p_rema_matza`.
- 'A wider ban (kolel), when he breaks his oath by an act, as one who swore not to eat and ate.': `p_ri_matza`.
- 'A wider ban (kolel), when his oath does not name the commandment. If he names it among the rest, the oath does not take effect on it.': `p_ritzba_matza`.
- 'A wider ban, one that adds, or both at once.': `p_rambam_brides_code`.
- 'A wider ban, or one that adds.': `p_ritva_eating`.
- 'All come at once (bat achat). It became terefa as most of it was born, and a living animal's limbs already bear their ban.': `p_fat_three_1`.
- 'As long as the first oath stands. If a sage releases it, the second takes its place.': `p_rava_loaf`.
- 'As long as the first oath stands. The second one hangs and waits, and takes effect at once if the first is released.': `p_meiri_loaf`.
- 'As long as the first oath stands. The second one is there: it hangs and waits, and if the first is released it takes its place.': `p_ritva_loaf`.
- 'Both bans come at once (bat achat).': `p_rambam_melika`, `p_yehuda_sinew_once`, `p_rambam_shabbat`, `p_meiri_shabbat`.
- 'Both bans come at once (bat achat). He came of age on Shabbat, or cut his finger with an impure knife.': `p_raavad_service`.
- 'Both bans come at once (bat achat). In R. Shimon's name.': `p_chiya_melika`.
- 'Both bans come at once (bat achat). It became terefa as most of it was born, and a living animal's limbs already bear their ban.': `p_yochanan_limb_abaye`.
- 'Both bans come at once (bat achat). Such as one who came of age on Shabbat.': `p_yose_service_once`.
- 'Both bans come at once (bat achat). Tearing off the limb made the animal terefa.': `p_yochanan_limb_rava`, `p_rambam_limb`.
- 'Both come at once (bat achat), as daughter and sister do, or the later one adds (mosif). A plain one does not take effect.': `p_meir_daughter`.
- 'Both come at once (bat achat), or the later one adds (mosif): it forbids her to other men too.': `p_mishna_daughter`.
- 'He had sworn not to drink. If the oath is released, naziriteship takes effect.': `p_sa_nazirite`.
- 'He had sworn not to drink. The extra words of the verse teach it.': `p_tosafot_nazirite`.
- 'He had sworn to drink, and naziriteship is a wider ban (kolel).': `p_meiri_nazirite`.
- 'He had sworn to drink.': `p_rava_nazirite`.
- 'He is liable for Shabbat and not for Yom Kippur.': `p_galili_shabbat_yochanan`.
- 'He is liable for all three.': `p_yochanan_fat_three`, `p_ami_fat_three`, `p_rambam_fat_three`.
- 'He is liable for one of the two days only.': `p_akiva_shabbat_first`, `p_galili_shabbat`.
- 'He is liable for one only. It is counted as two for one end: to bury him among the utterly wicked.': `p_yose_dead_first_rava`, `p_yose_living_first_rava`.
- 'He is liable for two of the three.': `p_yochanan_fat_two`.
- 'He used an oath. A vow does take effect on a ban.': `p_yudan_specific`.
- 'He used an oath. A vow does take effect, since it falls on the thing and not on the man.': `p_rambam_commandment`.
- 'In holy things, even a lighter ban on a graver one. Elsewhere only a graver on a lighter.': `p_rebbi_fat`.
- 'It adds a ban on benefit (mosif); in offerings that are eaten, it adds or is wider (kolel).': `p_meiri_olah`.
- 'It adds karet (mosif), and it is wider (kolel).': `p_meiri_yk`.
- 'It adds to the first ban (mosif).': `p_ritva_mil`, `p_rambam_order`, `p_chinukh_order`.
- 'It adds to the first ban (mosif). For lashes and offerings; for death he is judged by the graver.': `p_meiri_mil`.
- 'It is a wider ban (kolel).': `p_meiri_married_first`, `p_meiri_service`, `p_rabbanan_yk_rashi`, `p_rambam_sinew`, `p_rambam_olah`, `p_rambam_oath`, `p_rabba_figs`, `p_rambam_figs`, `p_rambam_matza`, `p_sa_fast`, `p_mb_fast`.
- 'It takes effect, but not alone: the ban of tevel is there too.': `p_rabbanan_tevel`.
- 'It takes in the meat, which was permitted.': `p_rambam_fat`.
- 'Not even a graver ban on a lighter one.': `p_yose_married_first_rashi`, `p_shimon_yk_grave`.
- 'Not even in holy things, unless both come at once (bat achat).': `p_shimon_fat_not`.
- 'Not even when both come at once (bat achat), in R. Shimon's name.': `p_kappara_melika`.
- 'Not even when both come at once (bat achat).': `p_yose_service_once_bk`, `p_shimon_melika_bk`.
- 'Not in a wider ban (kolel), even a graver one.': `p_yose_married_first_ritva`.
- 'Not in a wider ban (kolel): 'we do not say since'. Whether the man's impurity is the graver ban here is left open (Chullin 101a:13-14).': `p_galili_impure`.
- 'Shabbat comes first, since it is fixed, while the court sets Yom Kippur.': `p_galili_shabbat_abaye`.
- 'The Torah wrote eating with the word for cooking: since he is lashed for the cooking, he is lashed for the eating.': `p_lashes_2`.
- 'The ban of the limb takes effect on that of the terefa.': `p_yochanan_limb_2`.
- 'The ban of the terefa takes effect on that of fat, which was permitted out of its own rule, but not on that of the limb, which never was.': `p_fat_two_3`.
- 'The ban of the terefa takes effect on that of the limb, as a verse lets it take effect on that of fat.': `p_fat_three_3`.
- 'The ban of the terefa takes effect on that of the limb.': `p_yochanan_limb_3`.
- 'The baraita only counts bans, not offerings or lashes. They count for one end: to bury him among the utterly wicked.': `p_yose_service_ashi`.
- 'The limb bore its ban all along, before that of the terefa.': `p_lakish_limb_rava`.
- 'The limb's ban comes only when it is cut off, after that of the terefa.': `p_lakish_limb_abaye`.
- 'The limb's ban comes only when it is cut off, and does not take effect on the two others.': `p_fat_two_1`.
- 'The limb's ban does not take effect on that of the terefa.': `p_lakish_limb_2`.
- 'The limb's ban does not take effect on those of fat and terefa.': `p_fat_two_2`.
- 'The limb's ban takes effect on those of fat and terefa.': `p_fat_three_2`.
- 'The second ban adds nothing to the first.': `p_rambam_reversed`, `p_meiri_reversed`, `p_chinukh_reversed`.
- 'The second ban hangs and waits, and takes effect if the first one goes.': `p_shimon_dead_first`.
- 'The second ban is neither wider nor adding.': `p_yose_married_first_rashi_kind`.
- 'There is no liability by it, but the oath is there. If it finds room, it takes effect.': `p_mishna_loaf`.
- 'Two verses say so, one for each day.': `p_galili_shabbat_first`, `p_akiva_shabbat`.
- 'Unless a verse says so, as it does for meat in milk.': `p_shmuel_teruma_rule`.
- 'Unless the second ban is graver, as the sinew's is: it bound the sons of Noah too (Chullin 100b:13).': `p_yehuda_plain`.
- 'Unless the second oath is wider (kolel), as in Oaths 4:11, or he breaks it by a smaller amount, as in Oaths 4:10. If the first is released, he is liable by the second.': `p_rambam_loaf`.
- 'Unless the second oath is wider (kolel), as in Yoreh De'ah 238:6. If the first is released, the second takes effect.': `p_sa_loaf`.
