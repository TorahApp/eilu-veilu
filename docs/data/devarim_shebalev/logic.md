# Logic check for דברים שבלב אינם דברים (`devarim_shebalev`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `role`, what his thought would do (limits: limit or undo what he said or did; explains: choose a meaning that his words can bear; slip: undo words that his tongue slipped into; alone: take effect with no words), `shown`, how his intent is known (plain: plain to everyone from the facts (אומדנא דמוכח); told_before: known beforehand, but not said at the act; hidden: only he says so), `field`, area of law (sale: a sale (מכר); gift: a gift (מתנה); betrothal: betrothal (קידושין); get: a get (גיטין); vow: vows and oaths (נדרים, שבועות); holy: offerings, teruma, Temple property (קדשים, תרומה); charity: charity (צדקה); chametz: giving up chametz (ביטול חמץ)), `compelled`, was he forced (forced: forced (אנוס); free: not forced).
Rows the text only raises (certainty: possible), left out of every reading: `p_ritva_need`, `p_gemara_need`, `p_eliezer_debt`, `p_baraita_offering`, `p_baraita_get`, `p_mishna_mistaken_abaye`, `p_mishna_condition`, `p_meiri_offering`, `p_meiri_chametz`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

None.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_nachman_kashya`** (Rav Nachman; raised by the Gemara; outcome answered): `p_nachman_debt_first` (yesh in `wife_and_debt`, per the Gemara, hava_amina) vs `p_nachman_son` (ein in `son_reported_dead`, per own words, maskana). One end is dropped in the map (`p_nachman_debt_first`). Put back into its reading, `p_nachman_debt_first` conflicts with that reading unless unknown values are filled (the reading names no feature, so tested on the whole schema). Features: the recorded values do not part the ends. The smallest fill found that would: `wife_and_debt.shown` = hidden (not recorded; other unrecorded values may also part them). Recorded answer: There she is glad to have it known that he wrote her all his property. Sources: Bava Batra 132a:8; Bava Batra 132a:9; Bava Batra 132a:7.
- **`l_rosh_charity_two`** (Rosh (R. Asher b. Yechiel); raised by Maharik (R. Yosef Colon); outcome open): `p_rosh_charity` (yesh in `charity_by_thought`, per Tur (R. Yaakov b. Asher), contested) vs `p_rosh_charity_taanit` (ein in `charity_by_thought`, per Beit Yosef (R. Yosef Karo), contested) [where field is charity]. The map records it as left standing (teyuvta, open or teiku). Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: The Maharik rules that the heart is enough, so that he must give. How the Rosh wrote both is left open. Sources: Beit Yosef, Yoreh De'ah 258:8:1; Tur, Choshen Mishpat 212:12.
- **`l_rosh_need_kashya`** (Rosh (R. Asher b. Yechiel); raised by Beit Yosef (R. Yosef Karo); outcome open): `p_rosh_need` (yesh in `sale_no_need`, per own words, maskana) vs `p_rosh_need_responsum` (ein in `sale_no_need`, per Beit Yosef (R. Yosef Karo), contested). The map records it as left standing (teyuvta, open or teiku). Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: He leaves it as needing study. Sources: Beit Yosef, Choshen Mishpat 207:7:1; Rosh on Ketubot 11:7:1.
- **`l_shmuel_kashya`** (Shmuel; raised by the Gemara; outcome answered): `p_shmuel_oath` (yesh in `oath_by_thought`, per Rosh (R. Asher b. Yechiel), maskana) vs `p_shmuel_offering` (not_this_principle in `offering_by_thought`, per the Gemara, maskana). One end rests on something other than this principle, so there is no stance there to compare. Recorded answer: Teruma and offerings are two verses that teach the same, and such verses do not teach elsewhere; and even for one who says that they do, ordinary matters are not learned from sacred ones. Sources: Shevuot 26b:17; Shevuot 26b:9; Tur, Choshen Mishpat 212:12; Shevuot 26b:16; Tosafot on Shevuot 26b:16:1.
- **`l_tosafot_wheat_kashya`** (Tosafot; raised by Tosafot; outcome answered): `p_tosafot_wheat_question` (yesh in `vow_wheat_bread`, per own words, hava_amina) vs `p_tosafot_wheat` (ein in `vow_wheat_bread`, per own words, contested) [plain-text condition, not read: 'For a scholar. An unlearned man is not believed, and all bread is forbidden to him.']. One end is dropped in the map (`p_tosafot_wheat_question`). Put back into its reading, `p_tosafot_wheat_question` conflicts with that reading unless unknown values are filled (tested on the features that reading names). Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: There it is an unlearned man, and a scholar is allowed even without compulsion. Or, here bread with nothing added is wheat bread. Sources: Tosafot on Shevuot 26b:14:1; Tosafot on Nedarim 28a:5:1.

## 3. Readings with clashing rows

15 readings with rows whose stances clash; 39 hold one stance throughout (or have one row).

### Meiri (R. Menachem HaMeiri), plain reading

Frame `meiri/plain`. 9 rows count, 18 clashing pairs. Features named in its rows' conditions: `shown`, `compelled`.
Under those features: fits if filled: `sale_no_need.shown` = hidden, `vow_extorted.shown` = plain.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {shown}: fits if filled (2 values): `sale_no_need.shown` = hidden, `vow_extorted.shown` = plain
- {compelled}: fits if filled (7 values): `all_to_wife.compelled` = forced, `mavrachat.compelled` = forced, `messenger_purse.compelled` = free, `sale_no_need.compelled` = free, `sick_gift.compelled` = forced, `son_reported_dead.compelled` = forced, `vow_whoever_comes.compelled` = forced
- {field}: fits as recorded

Rows: `p_meiri_extorted` (ein in `vow_extorted`, per own words, maskana) [where compelled is forced]; `p_meiri_hide` (ein in `mavrachat`, per own words, maskana) [where shown is plain]; `p_meiri_need` (yesh in `sale_no_need`, per own words, maskana); `p_meiri_purse` (yesh in `messenger_purse`, per own words, maskana); `p_meiri_sale` (yesh in `sale_land_israel`, per own words, maskana); `p_meiri_sick` (ein in `sick_gift`, per own words, maskana) [where shown is plain]; `p_meiri_son` (ein in `son_reported_dead`, per own words, maskana) [where shown is plain]; `p_meiri_whoever` (ein in `vow_whoever_comes`, per own words, maskana) [where shown is plain]; `p_meiri_wife` (ein in `all_to_wife`, per own words, maskana) [where shown is plain].

Sources: Meiri on Nedarim 28a:2; Meiri on Kiddushin 49b:8; Meiri on Ketubot 78b:3; Meiri on Ketubot 97a:5; Meiri on Kiddushin 50a:3; Meiri on Kiddushin 49b:5; Meiri on Bava Batra 146b:5.

### R. Eliezer of Metz, as Rosh (R. Asher b. Yechiel) reads it

Frame `r_eliezer_metz/rosh`. 1 row counts, 1 clashing pair. Features named in its rows' conditions: `shown`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {shown}: fits as recorded

Rows: `p_metz_disclaimer` (split in `prior_disclaimer`, per Rosh (R. Asher b. Yechiel), maskana) [yesh where shown is hidden; ein where shown is told_before].

Sources: Rosh on Nedarim 3:4:1.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 12 rows count, 36 clashing pairs. Features named in its rows' conditions: `shown`, `field`, `compelled`.
Under those features: fits if filled: `oath_by_thought.shown` = hidden, `vow_extorted.shown` = plain.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {shown}: fits if filled (3 values): `oath_by_thought.shown` = hidden, `sale_no_need.shown` = hidden, `vow_extorted.shown` = plain
- {compelled}: fits if filled (10 values): `all_to_wife.compelled` = forced, `betrothal_condition.compelled` = free, `betrothal_mistaken.compelled` = free, `mavrachat.compelled` = forced, `messenger_purse.compelled` = free, `oath_by_thought.compelled` = free, `sale_no_need.compelled` = free, `sick_gift.compelled` = forced, `son_reported_dead.compelled` = forced, `vow_whoever_comes.compelled` = forced
- {role, field}: fits as recorded

Rows: `p_rambam_condition` (yesh in `betrothal_condition`, per own words, maskana); `p_rambam_extorted` (ein in `vow_extorted`, per own words, maskana) [where compelled is forced]; `p_rambam_hide` (ein in `mavrachat`, per own words, maskana) [plain-text condition, not read: 'If she gave away all her property.']; `p_rambam_mistaken` (yesh in `betrothal_mistaken`, per own words, maskana) *(model-inferred)*; `p_rambam_need` (yesh in `sale_no_need`, per own words, maskana); `p_rambam_oath` (yesh in `oath_by_thought`, per own words, maskana) *(model-inferred)*; `p_rambam_purse` (yesh in `messenger_purse`, per own words, maskana); `p_rambam_sale` (yesh in `sale_land_israel`, per own words, maskana); `p_rambam_sick` (ein in `sick_gift`, per own words, maskana) [where field is gift, shown is plain]; `p_rambam_son` (ein in `son_reported_dead`, per own words, maskana) [where field is gift, shown is plain]; `p_rambam_whoever` (ein in `vow_whoever_comes`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'Follow the occasion, not the full sense of the words.']; `p_rambam_wife` (ein in `all_to_wife`, per own words, maskana) [where field is gift, shown is plain].

Sources: Mishneh Torah, Marriage 8:2; Mishneh Torah, Oaths 3:3; Mishneh Torah, Oaths 3:4; Mishneh Torah, Vows 4:2; Mishneh Torah, Ownerless Property and Gifts 6:12; Mishneh Torah, Marriage 8:6; Mishneh Torah, Sales 11:9; Mishneh Torah, Sales 11:8; Mishneh Torah, Oaths 2:10; Kessef Mishneh on Mishneh Torah, Oaths 2:19:3; Mishneh Torah, Trespass 7:1; Mishneh Torah, Ownerless Property and Gifts 8:14; Mishneh Torah, Ownerless Property and Gifts 8:16; Mishneh Torah, Ownerless Property and Gifts 6:1; Mishneh Torah, Vows 8:8; Mishneh Torah, Ownerless Property and Gifts 6:2; Mishneh Torah, Ownerless Property and Gifts 6:4.

### Ran (R. Nissim of Gerona), plain reading

Frame `ran/plain`. 9 rows count, 18 clashing pairs. Features named in its rows' conditions: `shown`, `field`, `compelled`.
Under those features: fits if filled: `oath_by_thought.shown` = hidden, `oath_private_meaning.shown` = hidden, `vow_extorted.shown` = plain.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {shown}: fits if filled (4 values): `chametz_bitul.shown` = hidden, `oath_by_thought.shown` = told_before, `oath_private_meaning.shown` = told_before, `vow_extorted.shown` = hidden
- {compelled}: fits if filled (7 values): `chametz_bitul.compelled` = forced, `mavrachat.compelled` = forced, `oath_by_thought.compelled` = free, `oath_private_meaning.compelled` = free, `sick_gift.compelled` = forced, `son_reported_dead.compelled` = forced, `vow_whoever_comes.compelled` = forced

Rows: `p_ran_chametz` (ein in `chametz_bitul`, per own words, maskana) [where field is chametz]; `p_ran_extorted` (ein in `vow_extorted`, per own words, maskana) [where compelled is forced]; `p_ran_hide` (ein in `mavrachat`, per own words, maskana) [where shown is plain]; `p_ran_meaning` (yesh in `oath_private_meaning`, per own words, maskana); `p_ran_oath` (yesh in `oath_by_thought`, per own words, maskana) *(model-inferred)*; `p_ran_sale` (yesh in `sale_land_israel`, per own words, maskana); `p_ran_sick` (ein in `sick_gift`, per own words, maskana) [where shown is plain]; `p_ran_son` (ein in `son_reported_dead`, per own words, maskana) [where shown is plain]; `p_ran_whoever` (ein in `vow_whoever_comes`, per own words, maskana) [where shown is plain].

Sources: Ran on Pesachim 1a:5; Ran on Pesachim 1a:7; Ran on Nedarim 28a:6:1; Ran on Kiddushin 20b:18; Ran on Nedarim 25a:1:1; Ran on Shevuot 10b:7; Ran on Kiddushin 20b:17.

### Rashba (R. Shlomo b. Aderet), plain reading

Frame `rashba/plain`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `shown`.
Under those features: fits if filled: `oath_private_meaning.shown` = told_before, `vow_extorted.shown` = hidden.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {shown}: fits if filled (2 values): `oath_private_meaning.shown` = told_before, `vow_extorted.shown` = hidden
- {compelled}: fits if filled (3 values): `mavrachat.compelled` = forced, `oath_private_meaning.compelled` = free, `sick_gift.compelled` = forced

Rows: `p_rashba_extorted` (ein in `vow_extorted`, per own words, maskana) [plain-text condition, not read: 'On Nedarim: only under compulsion. On Shevuot: by the law itself even without it, and only the Rabbis forbade that.']; `p_rashba_hide` (ein in `mavrachat`, per own words, maskana) [where shown is plain]; `p_rashba_meaning` (yesh in `oath_private_meaning`, per own words, maskana); `p_rashba_sale` (yesh in `sale_land_israel`, per own words, maskana); `p_rashba_sick` (ein in `sick_gift`, per own words, maskana) [where shown is plain].

Sources: Rashba on Kiddushin 50a:3; Rashba on Nedarim 28a:3; Rashba on Shevuot 26b:3; Rashba on Ketubot 78b:5; Rashba on Kiddushin 49b:1.

### Rashba (R. Shlomo b. Aderet), as Beit Yosef (R. Yosef Karo) reads it

Frame `rashba/beit_yosef`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `shown`.
Under those features: fits if filled: `oath_private_meaning.shown` = hidden, `vow_extorted.shown` = plain.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {shown}: fits if filled (2 values): `oath_private_meaning.shown` = hidden, `vow_extorted.shown` = plain
- {compelled}: fits if filled (4 values): `engagement_gifts.compelled` = forced, `mavrachat.compelled` = forced, `oath_private_meaning.compelled` = free, `sick_gift.compelled` = forced

Rows: `p_rashba_extorted` (ein in `vow_extorted`, per own words, maskana) [plain-text condition, not read: 'On Nedarim: only under compulsion. On Shevuot: by the law itself even without it, and only the Rabbis forbade that.']; `p_rashba_gifts` (ein in `engagement_gifts`, per Beit Yosef (R. Yosef Karo), maskana) [where shown is plain]; `p_rashba_hide` (ein in `mavrachat`, per own words, maskana) [where shown is plain]; `p_rashba_meaning` (yesh in `oath_private_meaning`, per own words, maskana); `p_rashba_sale` (yesh in `sale_land_israel`, per own words, maskana); `p_rashba_sick` (ein in `sick_gift`, per own words, maskana) [where shown is plain].

Sources: Rashba on Kiddushin 50a:3; Rashba on Nedarim 28a:3; Rashba on Shevuot 26b:3; Beit Yosef, Even HaEzer 50:15:1; Rashba on Ketubot 78b:5; Rashba on Kiddushin 49b:1.

### Rema (R. Moshe Isserles), plain reading

Frame `rema/plain`. 6 rows count, 12 clashing pairs. Features named in its rows' conditions: `shown`, `field`, `compelled`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {shown}: fits if filled (3 values): `betrothal_joke.shown` = hidden, `charity_by_thought.shown` = plain, `vow_extorted.shown` = plain

Rows: `p_rema_charity` (ein in `charity_by_thought`, per own words, maskana) [where field is charity]; `p_rema_condition` (yesh in `betrothal_condition`, per own words, maskana) *(model-inferred)*; `p_rema_extorted` (ein in `vow_extorted`, per own words, maskana) [where compelled is forced]; `p_rema_joke` (yesh in `betrothal_joke`, per own words, maskana) [where field is betrothal]; `p_rema_sale` (split in `sale_land_israel`, per own words, maskana) [yesh where shown is told_before; ein where shown is plain]; `p_rema_whoever` (ein in `vow_whoever_comes`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'In a vow to another person, only where the circumstances prove what he meant. In a vow to himself, the occasion decides.'].

Sources: Shulchan Arukh, Yoreh De'ah 258:13; Shulchan Arukh, Choshen Mishpat 212:8; Shulchan Arukh, Even HaEzer 38:24; Shulchan Arukh, Yoreh De'ah 232:14; Shulchan Arukh, Even HaEzer 42:1; Shulchan Arukh, Choshen Mishpat 207:4; Shulchan Arukh, Yoreh De'ah 218:1.

### Ritva (R. Yom Tov b. Avraham), plain reading

Frame `ritva/plain`. 9 rows count, 20 clashing pairs. Features named in its rows' conditions: `shown`, `compelled`.
Under those features: fits if filled: `chametz_bitul.shown` = hidden, `oath_by_thought.shown` = hidden, `vow_extorted.shown` = plain.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {shown}: fits if filled (3 values): `chametz_bitul.shown` = hidden, `oath_by_thought.shown` = hidden, `vow_extorted.shown` = plain
- {compelled}: fits if filled (6 values): `betrothal_condition.compelled` = free, `chametz_bitul.compelled` = free, `mavrachat.compelled` = forced, `oath_by_thought.compelled` = free, `sick_gift.compelled` = forced, `son_reported_dead.compelled` = forced
- {role, field}: fits as recorded

Rows: `p_ritva_chametz` (yesh in `chametz_bitul`, per own words, maskana); `p_ritva_condition` (yesh in `betrothal_condition`, per own words, maskana); `p_ritva_extorted` (ein in `vow_extorted`, per own words, maskana) [where compelled is forced]; `p_ritva_get_unlawful` (ein in `get_forced`, per own words, maskana) [plain-text condition, not read: 'Forced by gentiles, or by a court unlawfully.']; `p_ritva_hide` (ein in `mavrachat`, per own words, maskana) [where shown is plain]; `p_ritva_oath` (yesh in `oath_by_thought`, per own words, maskana); `p_ritva_sale` (yesh in `sale_land_israel`, per own words, maskana); `p_ritva_sick` (ein in `sick_gift`, per own words, maskana) [where shown is plain]; `p_ritva_son` (ein in `son_reported_dead`, per own words, maskana) [where shown is plain].

Sources: Ritva on Pesachim 7a:2; Ritva on Kiddushin 50a:4; Ritva on Nedarim 28a:3; Ritva on Kiddushin 50a:1; Ritva on Ketubot 78b:3; Ritva on Kiddushin 50a:6; Ritva on Kiddushin 49b:4.

### Rosh (R. Asher b. Yechiel), plain reading

Frame `rosh/plain`. 8 rows count, 15 clashing pairs. Features named in its rows' conditions: `shown`.
Under those features: fits if filled: `oath_by_thought.shown` = hidden, `sale_no_need.shown` = hidden.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {shown}: fits if filled (2 values): `oath_by_thought.shown` = hidden, `sale_no_need.shown` = hidden
- {field}: fits as recorded
- {compelled}: fits if filled (7 values): `all_to_wife.compelled` = forced, `engagement_gifts.compelled` = forced, `mavrachat.compelled` = forced, `oath_by_thought.compelled` = free, `sale_no_need.compelled` = free, `sick_gift.compelled` = forced, `son_reported_dead.compelled` = forced

Rows: `p_rosh_gifts` (ein in `engagement_gifts`, per own words, maskana) [where shown is plain]; `p_rosh_hide` (ein in `mavrachat`, per own words, maskana) [where shown is plain]; `p_rosh_need` (yesh in `sale_no_need`, per own words, maskana); `p_rosh_oath` (yesh in `oath_by_thought`, per own words, maskana); `p_rosh_sale` (yesh in `sale_land_israel`, per own words, maskana); `p_rosh_sick` (ein in `sick_gift`, per own words, maskana) [where shown is plain]; `p_rosh_son` (ein in `son_reported_dead`, per own words, maskana) [where shown is plain]; `p_rosh_wife` (ein in `all_to_wife`, per own words, maskana) [where shown is plain].

Sources: Rosh on Ketubot 11:7:1; Rosh on Ketubot 8:2:1; Rosh on Shevuot 3:14:1; Tur, Choshen Mishpat 212:12; Rosh on Bava Batra 8:48:1; Rosh on Bava Batra 9:17:2.

### Rosh (R. Asher b. Yechiel), as Beit Yosef (R. Yosef Karo) reads it

Frame `rosh/beit_yosef`. 9 rows count, 14 clashing pairs. Features named in its rows' conditions: `shown`, `field`.
Under those features: fits if filled: `sale_no_need.shown` = hidden.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {shown}: fits if filled (3 values): `charity_by_thought.shown` = hidden, `oath_by_thought.shown` = told_before, `sale_no_need.shown` = hidden
- {compelled}: fits if filled (8 values): `all_to_wife.compelled` = forced, `charity_by_thought.compelled` = forced, `engagement_gifts.compelled` = forced, `mavrachat.compelled` = forced, `oath_by_thought.compelled` = free, `sale_no_need.compelled` = forced, `sick_gift.compelled` = forced, `son_reported_dead.compelled` = forced

Rows: `p_rosh_charity_taanit` (ein in `charity_by_thought`, per Beit Yosef (R. Yosef Karo), contested) [where field is charity]; `p_rosh_gifts` (ein in `engagement_gifts`, per own words, maskana) [where shown is plain]; `p_rosh_hide` (ein in `mavrachat`, per own words, maskana) [where shown is plain]; `p_rosh_need_responsum` (ein in `sale_no_need`, per Beit Yosef (R. Yosef Karo), contested); `p_rosh_oath` (yesh in `oath_by_thought`, per own words, maskana); `p_rosh_sale` (yesh in `sale_land_israel`, per own words, maskana); `p_rosh_sick` (ein in `sick_gift`, per own words, maskana) [where shown is plain]; `p_rosh_son` (ein in `son_reported_dead`, per own words, maskana) [where shown is plain]; `p_rosh_wife` (ein in `all_to_wife`, per own words, maskana) [where shown is plain].

Sources: Beit Yosef, Yoreh De'ah 258:8:1; Rosh on Ketubot 11:7:1; Rosh on Ketubot 8:2:1; Beit Yosef, Choshen Mishpat 207:7:1; Rosh on Shevuot 3:14:1; Tur, Choshen Mishpat 212:12; Rosh on Bava Batra 8:48:1; Rosh on Bava Batra 9:17:2.

### Rosh (R. Asher b. Yechiel), as Tur (R. Yaakov b. Asher) reads it

Frame `rosh/tur`. 9 rows count, 20 clashing pairs. Features named in its rows' conditions: `shown`.
Under those features: fits if filled: `charity_by_thought.shown` = hidden, `oath_by_thought.shown` = hidden, `sale_no_need.shown` = hidden.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {shown}: fits if filled (3 values): `charity_by_thought.shown` = hidden, `oath_by_thought.shown` = hidden, `sale_no_need.shown` = hidden
- {field}: fits as recorded
- {compelled}: fits if filled (8 values): `all_to_wife.compelled` = forced, `charity_by_thought.compelled` = free, `engagement_gifts.compelled` = forced, `mavrachat.compelled` = forced, `oath_by_thought.compelled` = free, `sale_no_need.compelled` = free, `sick_gift.compelled` = forced, `son_reported_dead.compelled` = forced

Rows: `p_rosh_charity` (yesh in `charity_by_thought`, per Tur (R. Yaakov b. Asher), contested); `p_rosh_gifts` (ein in `engagement_gifts`, per own words, maskana) [where shown is plain]; `p_rosh_hide` (ein in `mavrachat`, per own words, maskana) [where shown is plain]; `p_rosh_need` (yesh in `sale_no_need`, per own words, maskana); `p_rosh_oath` (yesh in `oath_by_thought`, per own words, maskana); `p_rosh_sale` (yesh in `sale_land_israel`, per own words, maskana); `p_rosh_sick` (ein in `sick_gift`, per own words, maskana) [where shown is plain]; `p_rosh_son` (ein in `son_reported_dead`, per own words, maskana) [where shown is plain]; `p_rosh_wife` (ein in `all_to_wife`, per own words, maskana) [where shown is plain].

Sources: Tur, Choshen Mishpat 212:12; Beit Yosef, Yoreh De'ah 258:8:1; Rosh on Ketubot 11:7:1; Rosh on Ketubot 8:2:1; Rosh on Shevuot 3:14:1; Rosh on Bava Batra 8:48:1; Rosh on Bava Batra 9:17:2.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 14 rows count, 55 clashing pairs. Features named in its rows' conditions: `shown`, `field`, `compelled`.
Under those features: fits if filled: `oath_by_thought.shown` = hidden, `vow_extorted.shown` = plain.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {shown, field}: fits if filled (2 values): `oath_by_thought.shown` = hidden, `vow_extorted.shown` = plain
- {field, compelled}: fits if filled (3 values): `oath_by_thought.compelled` = free, `prior_disclaimer.compelled` = free, `vow_whoever_comes.compelled` = forced
- {shown, compelled}: fits if filled (5 values): `charity_by_thought.compelled` = forced, `charity_by_thought.shown` = told_before, `oath_by_thought.shown` = hidden, `sale_no_need.shown` = hidden, `vow_extorted.shown` = plain
- {role, shown}: fits if filled (4 values): `charity_by_thought.shown` = plain, `oath_by_thought.shown` = hidden, `sale_no_need.shown` = hidden, `vow_extorted.shown` = plain
- {role, compelled}: fits if filled (12 values): `all_to_wife.compelled` = forced, `betrothal_condition.compelled` = free, `betrothal_mistaken.compelled` = free, `charity_by_thought.compelled` = free, `engagement_gifts.compelled` = forced, `mavrachat.compelled` = forced, `oath_by_thought.compelled` = forced, `prior_disclaimer.compelled` = free, `sale_no_need.compelled` = free, `sick_gift.compelled` = forced, `son_reported_dead.compelled` = forced, `vow_whoever_comes.compelled` = forced

Rows: `p_sa_charity` (safek in `charity_by_thought`, per own words, maskana); `p_sa_condition` (yesh in `betrothal_condition`, per own words, maskana) *(model-inferred)*; `p_sa_disclaimer` (yesh in `prior_disclaimer`, per own words, maskana); `p_sa_extorted` (ein in `vow_extorted`, per own words, maskana) [where compelled is forced]; `p_sa_gifts` (ein in `engagement_gifts`, per own words, maskana) [where shown is plain]; `p_sa_hide` (ein in `mavrachat`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'If she gave away all her property.']; `p_sa_mistaken` (yesh in `betrothal_mistaken`, per own words, maskana) *(model-inferred)*; `p_sa_need` (yesh in `sale_no_need`, per own words, maskana); `p_sa_oath` (yesh in `oath_by_thought`, per own words, maskana) *(model-inferred)*; `p_sa_sale` (yesh in `sale_land_israel`, per own words, maskana); `p_sa_sick` (ein in `sick_gift`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'If he kept nothing for himself.']; `p_sa_son` (ein in `son_reported_dead`, per own words, maskana) [where field is gift, shown is plain]; `p_sa_whoever` (ein in `vow_whoever_comes`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'Follow the occasion, not the full sense of the words.']; `p_sa_wife` (ein in `all_to_wife`, per own words, maskana) [where field is gift, shown is plain].

Sources: Shulchan Arukh, Choshen Mishpat 212:8; Shulchan Arukh, Even HaEzer 38:24; Shulchan Arukh, Yoreh De'ah 211:1; Shulchan Arukh, Yoreh De'ah 210:3; Shulchan Arukh, Yoreh De'ah 232:14; Shulchan Arukh, Even HaEzer 50:4; Shulchan Arukh, Even HaEzer 90:7; Shulchan Arukh, Even HaEzer 90:8; Shulchan Arukh, Choshen Mishpat 207:4; Shulchan Arukh, Choshen Mishpat 207:3; Shulchan Arukh, Yoreh De'ah 210:1; Shulchan Arukh, Choshen Mishpat 250:2; Beit Yosef, Choshen Mishpat 250:2:1; Shulchan Arukh, Choshen Mishpat 246:1; Shulchan Arukh, Choshen Mishpat 246:2; Shulchan Arukh, Yoreh De'ah 218:1; Shulchan Arukh, Choshen Mishpat 246:4; Shulchan Arukh, Even HaEzer 107:1.

### Tosafot, plain reading, taking the alternative `p_tosafot_wheat`

Frame `tosafot/plain #p_tosafot_wheat`. 6 rows count, 8 clashing pairs. Features named in its rows' conditions: `shown`, `compelled`.
Under those features: fits if filled: `sale_no_need.shown` = told_before, `vow_extorted.shown` = hidden, `vow_wheat_bread.shown` = hidden.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {shown}: fits if filled (3 values): `sale_no_need.shown` = told_before, `vow_extorted.shown` = hidden, `vow_wheat_bread.shown` = hidden
- {field}: fits as recorded

Rows: `p_tosafot_extorted` (ein in `vow_extorted`, per own words, maskana) [where compelled is forced]; `p_tosafot_four_vows` (ein in `four_vows`, per own words, maskana) [where shown is plain]; `p_tosafot_need` (yesh in `sale_no_need`, per own words, maskana); `p_tosafot_sale` (yesh in `sale_land_israel`, per own words, maskana); `p_tosafot_son` (ein in `son_reported_dead`, per own words, maskana) [where shown is plain]; `p_tosafot_wheat` (ein in `vow_wheat_bread`, per own words, contested) [plain-text condition, not read: 'For a scholar. An unlearned man is not believed, and all bread is forbidden to him.'].

Sources: Tosafot on Nedarim 28a:5:1; Tosafot on Shevuot 26b:14:1; Tosafot on Nedarim 20b:14:1; Tosafot on Ketubot 97a:10:2; Tosafot on Kiddushin 49b:13:1.

### Tosafot, plain reading, taking the alternative `p_tosafot_wheat_plain`

Frame `tosafot/plain #p_tosafot_wheat_plain`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `shown`, `compelled`.
Under those features: fits if filled: `sale_no_need.shown` = hidden, `vow_extorted.shown` = plain.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {shown}: fits if filled (2 values): `sale_no_need.shown` = told_before, `vow_extorted.shown` = hidden
- {field}: fits as recorded

Rows: `p_tosafot_extorted` (ein in `vow_extorted`, per own words, maskana) [where compelled is forced]; `p_tosafot_four_vows` (ein in `four_vows`, per own words, maskana) [where shown is plain]; `p_tosafot_need` (yesh in `sale_no_need`, per own words, maskana); `p_tosafot_sale` (yesh in `sale_land_israel`, per own words, maskana); `p_tosafot_son` (ein in `son_reported_dead`, per own words, maskana) [where shown is plain].

Sources: Tosafot on Nedarim 28a:5:1; Tosafot on Shevuot 26b:14:1; Tosafot on Nedarim 20b:14:1; Tosafot on Ketubot 97a:10:2; Tosafot on Kiddushin 49b:13:1.

### Tosafot Rid (R. Isaiah di Trani), plain reading

Frame `tosafot_rid/plain`. 7 rows count, 12 clashing pairs. Features named in its rows' conditions: `shown`, `field`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {field}: fits as recorded
- {compelled}: fits if filled (6 values): `betrothal_condition.compelled` = free, `gift_land_israel.compelled` = forced, `mavrachat.compelled` = forced, `sale_no_need.compelled` = free, `sick_gift.compelled` = forced, `teruma_slip.compelled` = free

Rows: `p_tosafot_rid_condition` (yesh in `betrothal_condition`, per own words, maskana); `p_tosafot_rid_gift` (ein in `gift_land_israel`, per own words, maskana) [where field is gift, shown is plain/told_before]; `p_tosafot_rid_hide` (ein in `mavrachat`, per own words, maskana) [where field is gift, shown is plain]; `p_tosafot_rid_need` (yesh in `sale_no_need`, per own words, maskana); `p_tosafot_rid_sale` (yesh in `sale_land_israel`, per own words, maskana); `p_tosafot_rid_sick` (ein in `sick_gift`, per own words, maskana) [where field is gift, shown is plain]; `p_tosafot_rid_teruma_slip` (yesh in `teruma_slip`, per own words, maskana) [plain-text condition, not read: 'Where his mouth contradicts his heart, even if the facts show what he meant.'].

Sources: Tosafot Rid on Bava Batra 146b:2; Tosafot Rid on Kiddushin 49b:2; Tosafot Rid on Ketubot 97a:4.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `vow_extorted.shown` | plain | 6 | `meiri/plain`, `rambam/plain`, `rashba/beit_yosef`, `rema/plain`, `ritva/plain`, `shulchan_arukh/plain` |
| `oath_by_thought.shown` | hidden | 5 | `rambam/plain`, `ritva/plain`, `rosh/plain`, `rosh/tur`, `shulchan_arukh/plain` |
| `sale_no_need.shown` | hidden | 5 | `meiri/plain`, `rambam/plain`, `rosh/plain`, `rosh/beit_yosef`, `rosh/tur` |
| `vow_extorted.shown` | hidden | 4 | `ran/plain`, `rashba/plain`, `tosafot/plain #p_tosafot_wheat`, `tosafot/plain #p_tosafot_wheat_plain` |
| `chametz_bitul.shown` | hidden | 2 | `ran/plain`, `ritva/plain` |
| `charity_by_thought.shown` | hidden | 2 | `rosh/beit_yosef`, `rosh/tur` |
| `oath_by_thought.shown` | told_before | 2 | `ran/plain`, `rosh/beit_yosef` |
| `oath_private_meaning.shown` | told_before | 2 | `ran/plain`, `rashba/plain` |
| `sale_no_need.shown` | told_before | 2 | `tosafot/plain #p_tosafot_wheat`, `tosafot/plain #p_tosafot_wheat_plain` |
| `betrothal_joke.shown` | hidden | 1 | `rema/plain` |
| `charity_by_thought.shown` | plain | 1 | `rema/plain` |
| `oath_private_meaning.shown` | hidden | 1 | `rashba/beit_yosef` |
| `vow_wheat_bread.shown` | hidden | 1 | `tosafot/plain #p_tosafot_wheat` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_baraita_court_first` (ein in `oath_private_meaning`, per the Gemara, deflected) in `baraita_nedarim_25a/plain` (the reading names no feature, so tested on the whole schema: `role`, `shown`, `field`, `compelled`): fits with the other rows of that reading. Sources: Nedarim 25a:3; Nedarim 25a:2.
- `p_baraita_get_first` (yesh in `get_forced`, per the Gemara, deflected) in `baraita_kiddushin_50a_press/plain` (the reading names no feature, so tested on the whole schema: `role`, `shown`, `field`, `compelled`): fits with the other rows of that reading. Sources: Kiddushin 50a:3.
- `p_baraita_offering_first` (yesh in `offering_forced`, per the Gemara, deflected) in `baraita_kiddushin_50a_press/plain` (the reading names no feature, so tested on the whole schema: `role`, `shown`, `field`, `compelled`): fits with the other rows of that reading. Sources: Kiddushin 50a:2.
- `p_chachamim_hide_first` (yesh in `mavrachat`, per the Gemara, deflected) in `chachamim_ketubot_79a/plain` (the reading names no feature, so tested on the whole schema: `role`, `shown`, `field`, `compelled`): fits with the other rows of that reading. Sources: Ketubot 79a:6; Ketubot 79a:5.
- `p_mishna_condition_abaye` (yesh in `betrothal_condition`, per Abaye, deflected) in `mishna_kiddushin_49b/abaye` (the reading names no feature, so tested on the whole schema: `role`, `shown`, `field`, `compelled`): fits with the other rows of that reading. Sources: Kiddushin 50a:5; Kiddushin 49b:12.
- `p_mishna_mistaken_yosef` (yesh in `betrothal_mistaken`, per Rav Yosef, deflected) in `mishna_kiddushin_62a/rav_yosef` (the reading names no feature, so tested on the whole schema: `role`, `shown`, `field`, `compelled`): fits with the other rows of that reading. Sources: Kiddushin 50a:4; Rashba on Kiddushin 50a:2; Ritva on Kiddushin 50a:3.
- `p_nachman_debt_first` (yesh in `wife_and_debt`, per the Gemara, hava_amina) in `rav_nachman/plain #p_nachman_houses` (the reading names no feature, so tested on the whole schema: `role`, `shown`, `field`, `compelled`): conflicts with that reading unless unknown values are filled: `wife_and_debt.shown` = hidden. Sources: Bava Batra 132a:8; Bava Batra 132a:7.
- `p_papa_field` (ein in `sale_no_need`, per the Gemara, deflected) in `rav_papa/plain` (the reading names no feature, so tested on the whole schema: `role`, `shown`, `field`, `compelled`): fits with the other rows of that reading. Sources: Ketubot 97a:11.
- `p_ritva_get_first` (yesh in `get_forced`, per own words, hava_amina) [plain-text condition, not read: 'Pressed lawfully by a court.'] in `ritva/plain` (tested on the features that reading names: `shown`, `compelled`): conflicts with that reading whatever the unknown values: `p_ritva_get_first` (yesh) against `p_ritva_get_unlawful` (ein). Sources: Ritva on Kiddushin 50a:1.
- `p_tosafot_wheat_question` (yesh in `vow_wheat_bread`, per own words, hava_amina) in `tosafot/plain` (tested on the features that reading names: `shown`, `compelled`): conflicts with that reading unless unknown values are filled: `vow_wheat_bread.shown` = hidden. Sources: Tosafot on Shevuot 26b:14:1.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'Follow the occasion, not the full sense of the words.': `p_rambam_whoever`, `p_sa_whoever`.
- 'For a scholar. An unlearned man is not believed, and all bread is forbidden to him.': `p_tosafot_wheat`, `p_smag_wheat`.
- 'Forced by gentiles, or by a court unlawfully.': `p_ritva_get_unlawful`.
- 'Forced by gentiles.': `p_tosafot_rid_get_gentiles`.
- 'If he chose to say 'bread' and only thought of wheat.': `p_bach_wheat`.
- 'If he kept nothing for himself.': `p_sa_sick`.
- 'If he knew that he was saying 'bread' and only thought of wheat.': `p_raavya_wheat`.
- 'If he resolved to say it with his lips and did not, there is no oath. If he resolved in his heart that it be an oath, there is.': `p_baraita_oath_first`.
- 'If she gave away all her property, her unspoken purpose voids the gift. If only a part, the gift stands unless she wrote otherwise.': `p_chachamim_hide_zeira`.
- 'If she gave away all her property.': `p_rambam_hide`, `p_sa_hide`.
- 'In a vow that they made him take it counts. In an oath, or in what he adds of himself, he is bound.': `p_shammai_extorted`.
- 'In a vow to another person, only where the circumstances prove what he meant. In a vow to himself, the occasion decides.': `p_rema_whoever`.
- 'Of a healthy man. Of a sick man he has no doubt.': `p_rava_wife`.
- 'Of an oath and of giving up chametz.': `p_meiri_chametz`.
- 'Of burnt offerings and peace offerings.': `p_meiri_offering`.
- 'On Nedarim: only under compulsion. On Shevuot: by the law itself even without it, and only the Rabbis forbade that.': `p_rashba_extorted`.
- 'Pressed by a court where the law requires him to divorce.': `p_rambam_get`.
- 'Pressed by a court.': `p_tosafot_rid_get`.
- 'Pressed lawfully by a court.': `p_ritva_get_first`, `p_ritva_get`.
- 'When he swears by the mind of others, or in court.': `p_rambam_meaning`.
- 'When it was known to the buyer and to everyone.': `p_gemara_need`.
- 'When we know what he wanted to buy.': `p_rashi_need`.
- 'Where his mouth contradicts his heart, even if the facts show what he meant.': `p_tosafot_rid_teruma_slip`.
- 'Where it is plain that he sold for this.': `p_chananel_sale`.
- 'Where she did not make her purpose known.': `p_view_hide_acquires`.
- `l_rosh_charity_two` (no feature parts it). Recorded answer: The Maharik rules that the heart is enough, so that he must give. How the Rosh wrote both is left open.
- `l_rosh_need_kashya` (no feature parts it). Recorded answer: He leaves it as needing study.
- `l_tosafot_wheat_kashya` (no feature parts it). Recorded answer: There it is an unlearned man, and a scholar is allowed even without compulsion. Or, here bread with nothing added is wheat bread.
