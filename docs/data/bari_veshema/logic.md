# Logic check for ברי ושמא (`bari_veshema`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `sure`, who is sure (ברי) (claimant: the one who claims; holder: the one who holds the money; both: both of them), `known`, should the unsure one have known (ought: he should have known (שמא גרוע); need_not: he had no way to know (שמא טוב)), `doubt`, what the unsure one doubts (owed: whether he ever owed it; repaid: whether he gave back what he owed; to_whom: to which of several people he owes it), `forum`, what is asked (court: what a court makes him pay; heaven: what satisfies Heaven (לצאת ידי שמים)), `backing`, what else supports the claim (alone: nothing but his certainty; migo: a better claim that he gave up (מיגו); status: a prior status (חזקה); part_admitted: the other admits part of the claim; witness: one witness).
Rows the text only raises (certainty: possible), left out of every reading: `p_shmuel_maneh_tosafot`, `p_rav_maneh_tosafot`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

None.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_gamliel_widow_bride`** (Rabban Gamliel; raised by the Gemara; outcome answered): `p_gamliel_widow` (ein in `married_as_widow`, per the Gemara, maskana) [where sure is both] vs `p_gamliel_bride_sure` (yesh in `bride_forced`, per the Gemara, contested). The map records an answer. Features: recorded case values part the two ends on `sure`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_gamliel_widow`, {sure} fits as recorded. In the whole reading of `p_gamliel_bride_sure`, {sure} fits as recorded. Recorded answer: He believes her only against a husband who is unsure. The question had some ground: most women marry as virgins, which makes it like sure against unsure (16a:4). Rashi (16a:4:3): her claim is nearer to the truth than his. Sources: Ketubot 16a:2; Ketubot 16a:3; Ketubot 12b:8; Ketubot 12b:5.
- **`l_shmuel_gored_bride`** (Shmuel; raised by Tosafot; outcome answered): `p_shmuel_gored` (ein in `gored_cow`, per Tosafot, maskana) [where known is need_not] vs `p_shmuel_bride` (yesh in `bride_forced`, per the Gemara, contested). The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `bride_forced.backing` = alone (not recorded; other unrecorded values may also part them). Recorded answer: The husband too has no way to know, and yet there Shmuel rules that the sure one wins. Tosafot in Bava Metzia: Abaye, who brings the proof from the bride, takes 'a great rule' in the gored cow to teach something else (Bava Kamma 46a:11), and not that a sure claim fails. Tosafot in Bava Batra say the same (135a:11:1). In Ketubot (12b:6:2) they raise this answer and find it hard, since the Rabbis say outright in Bava Kamma 35b that the sure one fails, and Shmuel holds like them; there they also say that the Gemara could have asked 'and by your own view?'. The Rashba: Shmuel rules so for the better claim or the prior status, not for her certainty (Ketubot 12b:3). Sources: Tosafot on Ketubot 12b:6:2; Tosafot on Bava Kamma 46a:10:1; Ketubot 12b:8.
- **`l_shmuel_gored_maneh`** (Shmuel; raised by Tosafot; outcome answered): `p_shmuel_gored` (ein in `gored_cow`, per Tosafot, maskana) [where known is need_not] vs `p_shmuel_maneh_abaye` (yesh in `maneh_dont_know`, per Abaye, contested). The map records an answer. Features: recorded case values part the two ends on `known`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_shmuel_gored`, {known} does not fit. In the whole reading of `p_shmuel_maneh_abaye`, {known} fits as recorded. Recorded answer: A loan and a goring differ: in a loan the sure claim is strong and the unsure one weak. Sources: Tosafot on Bava Kamma 46a:10:1; Ketubot 12b:7.
- **`l_yehuda_gored_maneh`** (Rav Yehuda; raised by Tosafot; outcome answered): `p_yehuda_gored` (ein in `gored_cow`, per Tosafot, maskana) [where known is need_not] vs `p_yehuda_maneh` (yesh in `maneh_dont_know`, per own words, maskana). The map records an answer. Features: recorded case values part the two ends on `known`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_yehuda_gored`, {known} fits if unknown values are filled. In the whole reading of `p_yehuda_maneh`, {known} fits as recorded. Recorded answer: The ox's owner was not there and need not know, and the cow's owner can claim to be sure without fear. In a loan the other ought to know, and no one dares to claim falsely before him. Sources: Tosafot on Ketubot 12b:6:2; Tosafot on Bava Metzia 97b:6:3; Ketubot 12b:6.

## 3. Readings with clashing rows

22 readings with rows whose stances clash; 36 hold one stance throughout (or have one row).

### R. Akiva, as Rava reads it, taking the alternative `p_akiva_bought`

Frame `r_akiva/rava #p_akiva_bought`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {known}: fits if filled (2 values): `bought_one_of_five.known` = ought, `robbed_one_of_five.known` = need_not
- {backing}: fits if filled (2 values): `bought_one_of_five.backing` = migo, `robbed_one_of_five.backing` = alone

Rows: `p_akiva_bought` (ein in `bought_one_of_five`, per the Gemara, contested) [plain-text condition, not read: 'He lays the price down among them and goes.']; `p_akiva_robbed` (yesh in `robbed_one_of_five`, per Rava, contested).

Sources: Yevamot 118b:5; Bava Metzia 37b:5; Bava Metzia 37b:3; Bava Metzia 37b:4.

### R. Akiva, as Tosafot reads it, taking the alternative `p_akiva_bought`

Frame `r_akiva/tosafot #p_akiva_bought`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `known`, `doubt`.
Under those features: fits if filled: `bought_one_of_five.known` = need_not.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {known, doubt}: fits if filled (1 value): `bought_one_of_five.known` = need_not *(degenerate)*
- {backing}: fits if filled (2 values): `bought_one_of_five.backing` = alone, `deposit_two_bundles.backing` = migo

Rows: `p_akiva_bought` (ein in `bought_one_of_five`, per the Gemara, contested) [plain-text condition, not read: 'He lays the price down among them and goes.']; `p_akiva_deposit` (yesh in `deposit_two_bundles`, per Tosafot, maskana) [where known is ought, doubt is to_whom]; `p_akiva_maneh` (ein in `maneh_dont_know`, per Tosafot, maskana).

Sources: Yevamot 118b:5; Tosafot on Bava Metzia 37b:9:1; Tosafot on Bava Metzia 37a:14:1.

### R. Akiva, as Tosafot reads it, taking the alternative `p_akiva_bought_pious`

Frame `r_akiva/tosafot #p_akiva_bought_pious`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `known`, `doubt`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {doubt}: fits as recorded
- {backing}: fits if filled (1 value): `deposit_two_bundles.backing` = migo

Rows: `p_akiva_deposit` (yesh in `deposit_two_bundles`, per Tosafot, maskana) [where known is ought, doubt is to_whom]; `p_akiva_maneh` (ein in `maneh_dont_know`, per Tosafot, maskana).

Sources: Tosafot on Bava Metzia 37b:9:1; Tosafot on Bava Metzia 37a:14:1.

### R. Tarfon, as Tosafot reads it

Frame `r_tarfon/tosafot`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `doubt`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {doubt}: fits as recorded
- {known}: fits if filled (2 values): `bought_one_of_five.known` = need_not, `robbed_one_of_five.known` = need_not
- {backing}: fits if filled (2 values): `bought_one_of_five.backing` = migo, `robbed_one_of_five.backing` = migo

Rows: `p_tarfon_bought` (ein in `bought_one_of_five`, per the Gemara, maskana) [plain-text condition, not read: 'He lays the price down among them and goes.']; `p_tarfon_maneh` (yesh in `maneh_dont_know`, per Tosafot, maskana); `p_tarfon_robbed` (ein in `robbed_one_of_five`, per the Gemara, maskana) [plain-text condition, not read: 'He lays the money down among them and goes.']; `p_tarfon_robbed_tosafot` (ein in `robbed_one_of_five`, per Tosafot, maskana) [where doubt is to_whom].

Sources: Yevamot 118b:5; Bava Kamma 103b:10; Tosafot on Bava Metzia 37a:14:1; Bava Metzia 37a:14.

### R. Yochanan, as Rashi reads it

Frame `r_yochanan/rashi`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `forum`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {forum}: fits as recorded

Rows: `p_yochanan_heaven` (yesh in `maneh_heaven`, per Rashi, maskana) [where forum is heaven]; `p_yochanan_maneh` (ein in `maneh_dont_know`, per own words, maskana).

Sources: Rashi on Bava Kamma 118a:10:1; Bava Kamma 118a:10; Ketubot 12b:6.

### Rabban Gamliel, plain reading, taking the alternative `p_gamliel_bride_sure`

Frame `rabban_gamliel/plain #p_gamliel_bride_sure`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `sure`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {sure}: fits as recorded
- {known}: fits if filled (1 value): `married_as_widow.known` = ought
- {backing}: fits if filled (1 value): `bride_forced.backing` = alone

Rows: `p_gamliel_bride_sure` (yesh in `bride_forced`, per the Gemara, contested); `p_gamliel_widow` (ein in `married_as_widow`, per the Gemara, maskana) [where sure is both].

Sources: Ketubot 12b:8; Ketubot 12b:5; Ketubot 16a:3.

### Rabban Gamliel, as Meiri (R. Menachem HaMeiri) reads it, taking the alternative `p_gamliel_bride_meiri`

Frame `rabban_gamliel/meiri #p_gamliel_bride_meiri`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `sure`, `backing`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {sure}: fits as recorded
- {backing}: fits as recorded
- {known}: fits if filled (2 values): `bride_wood.known` = need_not, `married_as_widow.known` = ought

Rows: `p_gamliel_bride_meiri` (yesh in `bride_forced`, per Meiri (R. Menachem HaMeiri), maskana) [where backing is status]; `p_gamliel_widow` (ein in `married_as_widow`, per the Gemara, maskana) [where sure is both]; `p_gamliel_wood_meiri` (yesh in `bride_wood`, per Meiri (R. Menachem HaMeiri), maskana) [where backing is status].

Sources: Meiri on Ketubot 12b:2; Meiri on Ketubot 12b:11; Ketubot 16a:3; Meiri on Ketubot 12b:3.

### Rabban Gamliel, as Meiri (R. Menachem HaMeiri) reads it, taking the alternative `p_gamliel_bride_migo`

Frame `rabban_gamliel/meiri #p_gamliel_bride_migo`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `sure`, `backing`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {sure}: fits as recorded
- {backing}: fits as recorded
- {known}: fits if filled (2 values): `bride_wood.known` = need_not, `married_as_widow.known` = ought

Rows: `p_gamliel_widow` (ein in `married_as_widow`, per the Gemara, maskana) [where sure is both]; `p_gamliel_wood_meiri` (yesh in `bride_wood`, per Meiri (R. Menachem HaMeiri), maskana) [where backing is status].

Sources: Ketubot 16a:3; Meiri on Ketubot 12b:3; Meiri on Ketubot 12b:11.

### Rabban Gamliel, as Rashba (R. Shlomo b. Aderet) reads it, taking the alternative `p_gamliel_bride_migo`

Frame `rabban_gamliel/rashba #p_gamliel_bride_migo`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `sure`, `backing`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {sure}: fits as recorded
- {backing}: fits as recorded
- {known}: fits if filled (2 values): `bride_wood.known` = need_not, `married_as_widow.known` = ought

Rows: `p_gamliel_widow` (ein in `married_as_widow`, per the Gemara, maskana) [where sure is both]; `p_gamliel_wood_rashba` (yesh in `bride_wood`, per Rashba (R. Shlomo b. Aderet), contested) [where backing is status].

Sources: Ketubot 16a:3; Rashba on Ketubot 12b:4.

### Rabban Gamliel, as Rashba (R. Shlomo b. Aderet) reads it, taking the alternative `p_gamliel_bride_sure`

Frame `rabban_gamliel/rashba #p_gamliel_bride_sure`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `sure`, `backing`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {sure}: fits as recorded
- {backing}: fits if filled (1 value): `bride_forced.backing` = alone *(degenerate)*
- {known}: fits if filled (2 values): `bride_wood.known` = need_not, `married_as_widow.known` = ought

Rows: `p_gamliel_bride_sure` (yesh in `bride_forced`, per the Gemara, contested); `p_gamliel_widow` (ein in `married_as_widow`, per the Gemara, maskana) [where sure is both]; `p_gamliel_wood_rashba` (yesh in `bride_wood`, per Rashba (R. Shlomo b. Aderet), contested) [where backing is status].

Sources: Ketubot 12b:8; Ketubot 12b:5; Ketubot 16a:3; Rashba on Ketubot 12b:4.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 8 rows count, 7 clashing pairs. Features named in its rows' conditions: `doubt`, `forum`, `backing`.
Under those features: fits if filled: `repaid_dont_know.backing` = migo.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {doubt}: fits if filled (3 values): `cow_lender_sure.doubt` = owed, `slave_seller_unsure.doubt` = owed, `swapped_cow_buyer_sure.doubt` = owed
- {backing}: fits if filled (3 values): `bought_one_of_five.backing` = alone, `ox_owner_unsure.backing` = alone, `repaid_dont_know.backing` = migo

Rows: `p_rambam_bought` (ein in `bought_one_of_five`, per own words, maskana) [where forum is court]; `p_rambam_brother` (ein in `this_is_my_brother`, per own words, maskana) *(model-inferred)*; `p_rambam_cow` (ein in `cow_lender_sure`, per own words, maskana) [where backing is alone]; `p_rambam_maneh` (ein in `maneh_dont_know`, per own words, maskana) [where doubt is owed]; `p_rambam_ox` (ein in `ox_owner_unsure`, per own words, maskana) [plain-text condition, not read: 'He who takes must bring proof.']; `p_rambam_repaid` (yesh in `repaid_dont_know`, per own words, maskana) [where doubt is repaid]; `p_rambam_slave` (ein in `slave_seller_unsure`, per own words, maskana) [where backing is alone]; `p_rambam_swap_sure` (ein in `swapped_cow_buyer_sure`, per own words, maskana) [plain-text condition, not read: 'The buyer must bring proof. When both are unsure and neither holds it, they divide (20:11).'].

Sources: Mishneh Torah, Sales 20:2; Mishneh Torah, Inheritances 4:8; Mishneh Torah, Borrowing and Deposit 3:3; Mishneh Torah, Plaintiff and Defendant 1:8; Mishneh Torah, Damages to Property 9:6; Mishneh Torah, Plaintiff and Defendant 1:9; Mishneh Torah, Sales 20:13; Mishneh Torah, Sales 20:10.

### Rambam (Mishneh Torah), as Maggid Mishneh (R. Vidal of Tolosa) reads it

Frame `rambam/maggid_mishneh`. 8 rows count, 7 clashing pairs. Features named in its rows' conditions: `doubt`, `forum`, `backing`.
Under those features: fits if filled: `repaid_dont_know.backing` = migo.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {doubt}: fits if filled (3 values): `cow_lender_sure.doubt` = owed, `slave_seller_unsure.doubt` = owed, `swapped_cow_buyer_sure.doubt` = owed
- {backing}: fits if filled (3 values): `bought_one_of_five.backing` = alone, `ox_owner_unsure.backing` = alone, `repaid_dont_know.backing` = migo

Rows: `p_rambam_bought` (ein in `bought_one_of_five`, per own words, maskana) [where forum is court]; `p_rambam_brother` (ein in `this_is_my_brother`, per own words, maskana) *(model-inferred)*; `p_rambam_cow` (ein in `cow_lender_sure`, per own words, maskana) [where backing is alone]; `p_rambam_maneh` (ein in `maneh_dont_know`, per own words, maskana) [where doubt is owed]; `p_rambam_ox` (ein in `ox_owner_unsure`, per own words, maskana) [plain-text condition, not read: 'He who takes must bring proof.']; `p_rambam_repaid` (yesh in `repaid_dont_know`, per own words, maskana) [where doubt is repaid]; `p_rambam_slave` (ein in `slave_seller_unsure`, per own words, maskana) [where backing is alone]; `p_rambam_swap_sure` (ein in `swapped_cow_buyer_sure`, per own words, maskana) [plain-text condition, not read: 'The buyer must bring proof. When both are unsure and neither holds it, they divide (20:11).'].

Sources: Mishneh Torah, Sales 20:2; Mishneh Torah, Inheritances 4:8; Mishneh Torah, Borrowing and Deposit 3:3; Mishneh Torah, Plaintiff and Defendant 1:8; Mishneh Torah, Damages to Property 9:6; Mishneh Torah, Plaintiff and Defendant 1:9; Mishneh Torah, Sales 20:13; Mishneh Torah, Sales 20:10.

### Rav Huna, as Tosafot reads it

Frame `rav_huna/tosafot`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `doubt`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {doubt}: fits as recorded
- {known}: fits if filled (1 value): `robbed_one_of_five.known` = need_not
- {backing}: fits if filled (1 value): `robbed_one_of_five.backing` = migo

Rows: `p_huna_maneh` (yesh in `maneh_dont_know`, per own words, maskana); `p_huna_robbed` (ein in `robbed_one_of_five`, per Tosafot, maskana) [where doubt is to_whom].

Sources: Ketubot 12b:6; Tosafot on Bava Kamma 103b:3:2.

### Rav Nachman, as Rashi reads it

Frame `rav_nachman/rashi`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `forum`, `backing`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {forum}: fits as recorded

Rows: `p_nachman_heaven` (yesh in `maneh_heaven`, per Rashi, maskana) [where forum is heaven]; `p_nachman_maneh` (ein in `maneh_dont_know`, per own words, maskana); `p_nachman_maneh_limit` (ein in `maneh_dont_know`, per the Gemara, maskana) [where backing is alone].

Sources: Rashi on Bava Kamma 118a:10:1; Ketubot 12b:6; Ketubot 12b:10; Ketubot 12b:11.

### Rav Yehuda, as Rashba (R. Shlomo b. Aderet) reads it

Frame `rav_yehuda/rashba`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `known`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {known}: fits as recorded
- {backing}: fits as recorded

Rows: `p_rashba_gored_yehuda` (ein in `gored_cow`, per Rashba (R. Shlomo b. Aderet), maskana) [where known is need_not]; `p_yehuda_maneh` (yesh in `maneh_dont_know`, per own words, maskana).

Sources: Rashba on Bava Kamma 46a:4; Ketubot 12b:6.

### Rav Yehuda, as Tosafot reads it

Frame `rav_yehuda/tosafot`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `known`, `doubt`.
Under those features: fits if filled: `robbed_one_of_five.known` = need_not.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {known}: fits if filled (1 value): `robbed_one_of_five.known` = need_not
- {backing}: fits if filled (2 values): `house_stones.backing` = alone, `robbed_one_of_five.backing` = migo

Rows: `p_yehuda_gored` (ein in `gored_cow`, per Tosafot, maskana) [where known is need_not]; `p_yehuda_maneh_tosafot` (yesh in `maneh_dont_know`, per Tosafot, maskana) [where known is ought]; `p_yehuda_robbed` (ein in `robbed_one_of_five`, per Tosafot, maskana) [where doubt is to_whom]; `p_yehuda_stones` (yesh in `house_stones`, per Tosafot, maskana) [where known is ought].

Sources: Tosafot on Bava Metzia 97b:6:3; Tosafot on Ketubot 12b:6:2; Tosafot on Bava Kamma 103b:3:2; Tosafot on Bava Kamma 46a:10:1.

### Ritva (R. Yom Tov b. Avraham), plain reading

Frame `ritva/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `backing`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {backing}: fits as recorded
- {known}: fits if filled (1 value): `blemishes_father_sure.known` = need_not

Rows: `p_ritva_father` (yesh in `blemishes_father_sure`, per own words, maskana) [where backing is status]; `p_ritva_maneh` (ein in `maneh_dont_know`, per own words, maskana).

Sources: Ritva on Ketubot 76a:2; Ritva on Ketubot 12b:3.

### Rosh (R. Asher b. Yechiel), plain reading

Frame `rosh/plain`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `forum`, `backing`.
Under those features: fits if filled: `bought_one_of_five.backing` = alone, `bride_forced.backing` = migo.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {forum, backing}: fits if filled (2 values): `bought_one_of_five.backing` = alone, `bride_forced.backing` = migo
- {known, forum}: fits if filled (1 value): `bought_one_of_five.known` = ought

Rows: `p_rosh_bought` (ein in `bought_one_of_five`, per own words, maskana); `p_rosh_bride` (yesh in `bride_forced`, per own words, maskana); `p_rosh_heaven` (yesh in `maneh_heaven`, per own words, maskana) [where forum is heaven]; `p_rosh_maneh` (ein in `maneh_dont_know`, per own words, maskana) [where backing is alone, forum is court].

Sources: Rosh on Bava Metzia 3:8:2; Rosh on Ketubot 1:18:1; Rosh on Bava Kamma 10:31:2.

### Shmuel, as Tosafot reads it

Frame `shmuel/tosafot`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `known`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {backing}: fits if filled (1 value): `bride_forced.backing` = alone

Rows: `p_shmuel_bride` (yesh in `bride_forced`, per the Gemara, contested); `p_shmuel_gored` (ein in `gored_cow`, per Tosafot, maskana) [where known is need_not].

Sources: Ketubot 12b:8; Tosafot on Bava Kamma 46a:10:1.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 9 rows count, 8 clashing pairs. Features named in its rows' conditions: `known`, `doubt`, `forum`.
Under those features: fits if filled: `bought_one_of_five.known` = need_not, `cow_lender_sure.doubt` = owed, `slave_seller_unsure.known` = need_not, `swapped_cow_buyer_sure.known` = need_not.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {known, doubt}: fits if filled (4 values): `bought_one_of_five.known` = need_not, `cow_lender_sure.doubt` = owed, `slave_seller_unsure.known` = need_not, `swapped_cow_buyer_sure.known` = need_not
- {backing}: fits if filled (5 values): `bought_one_of_five.backing` = alone, `cow_lender_sure.backing` = alone, `deposit_two_bundles.backing` = migo, `ox_owner_unsure.backing` = alone, `slave_seller_unsure.backing` = alone

Rows: `p_sa_bought` (ein in `bought_one_of_five`, per own words, maskana) [where forum is court]; `p_sa_brother` (ein in `this_is_my_brother`, per own words, maskana) *(model-inferred)*; `p_sa_cow` (ein in `cow_lender_sure`, per own words, maskana) [plain-text condition, not read: 'He who takes from another must bring proof. He swears that he does not know.']; `p_sa_deposit` (yesh in `deposit_two_bundles`, per own words, maskana) [where known is ought]; `p_sa_gored` (ein in `gored_cow`, per own words, maskana) [plain-text condition, not read: 'Even when the goring ox is not in its owner's hands. He does not even swear.']; `p_sa_maneh` (ein in `maneh_dont_know`, per own words, maskana) [where forum is court, doubt is owed]; `p_sa_ox` (ein in `ox_owner_unsure`, per own words, maskana); `p_sa_slave` (ein in `slave_seller_unsure`, per own words, maskana) [plain-text condition, not read: 'The buyer must bring proof, or the seller swears that he does not know.']; `p_sa_swap_sure` (ein in `swapped_cow_buyer_sure`, per own words, maskana) [plain-text condition, not read: 'The buyer must bring proof.'].

Sources: Shulchan Arukh, Choshen Mishpat 222:2; Shulchan Arukh, Choshen Mishpat 280:2; Shulchan Arukh, Choshen Mishpat 344:4; Shulchan Arukh, Choshen Mishpat 300:1; Shulchan Arukh, Choshen Mishpat 399:3; Shulchan Arukh, Choshen Mishpat 75:9; Shulchan Arukh, Yoreh De'ah 168:25; Shulchan Arukh, Choshen Mishpat 400:1; Shulchan Arukh, Choshen Mishpat 223:5; Shulchan Arukh, Choshen Mishpat 223:1; Shulchan Arukh, Choshen Mishpat 223:2.

### Shulchan Arukh (R. Yosef Karo), as Sma (Me'irat Einayim) reads it

Frame `shulchan_arukh/sma`. 10 rows count, 16 clashing pairs. Features named in its rows' conditions: `known`, `doubt`, `forum`.
Under those features: fits if filled: `bought_one_of_five.known` = need_not, `cow_lender_sure.doubt` = owed, `slave_seller_unsure.known` = need_not, `swapped_cow_buyer_sure.known` = need_not.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {known, doubt, forum}: fits if filled (4 values): `bought_one_of_five.known` = need_not, `cow_lender_sure.doubt` = owed, `slave_seller_unsure.known` = need_not, `swapped_cow_buyer_sure.known` = need_not
- {forum, backing}: fits if filled (5 values): `bought_one_of_five.backing` = alone, `cow_lender_sure.backing` = alone, `deposit_two_bundles.backing` = migo, `ox_owner_unsure.backing` = alone, `slave_seller_unsure.backing` = alone

Rows: `p_sa_bought` (ein in `bought_one_of_five`, per own words, maskana) [where forum is court]; `p_sa_brother` (ein in `this_is_my_brother`, per own words, maskana) *(model-inferred)*; `p_sa_cow` (ein in `cow_lender_sure`, per own words, maskana) [plain-text condition, not read: 'He who takes from another must bring proof. He swears that he does not know.']; `p_sa_deposit` (yesh in `deposit_two_bundles`, per own words, maskana) [where known is ought]; `p_sa_gored` (ein in `gored_cow`, per own words, maskana) [plain-text condition, not read: 'Even when the goring ox is not in its owner's hands. He does not even swear.']; `p_sa_heaven` (yesh in `maneh_heaven`, per Sma (Me'irat Einayim), maskana) [where forum is heaven, doubt is owed]; `p_sa_maneh` (ein in `maneh_dont_know`, per own words, maskana) [where forum is court, doubt is owed]; `p_sa_ox` (ein in `ox_owner_unsure`, per own words, maskana); `p_sa_slave` (ein in `slave_seller_unsure`, per own words, maskana) [plain-text condition, not read: 'The buyer must bring proof, or the seller swears that he does not know.']; `p_sa_swap_sure` (ein in `swapped_cow_buyer_sure`, per own words, maskana) [plain-text condition, not read: 'The buyer must bring proof.'].

Sources: Shulchan Arukh, Choshen Mishpat 222:2; Shulchan Arukh, Choshen Mishpat 280:2; Shulchan Arukh, Choshen Mishpat 344:4; Shulchan Arukh, Choshen Mishpat 300:1; Shulchan Arukh, Choshen Mishpat 399:3; Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 75:22; Shulchan Arukh, Choshen Mishpat 75:9; Shulchan Arukh, Choshen Mishpat 75:17; Shulchan Arukh, Yoreh De'ah 168:25; Shulchan Arukh, Choshen Mishpat 400:1; Shulchan Arukh, Choshen Mishpat 223:5; Shulchan Arukh, Choshen Mishpat 223:1; Shulchan Arukh, Choshen Mishpat 223:2.

### Tur (R. Yaakov b. Asher), plain reading

Frame `tur/plain`. 10 rows count, 21 clashing pairs. Features named in its rows' conditions: `known`, `doubt`, `forum`, `backing`.
Under those features: fits if filled: `bought_one_of_five.known` = need_not, `cow_lender_sure.doubt` = repaid, `deposit_two_bundles.backing` = migo.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {forum, backing}: fits if filled (4 values): `bought_one_of_five.backing` = alone, `cow_lender_sure.backing` = alone, `deposit_two_bundles.backing` = migo, `ox_owner_unsure.backing` = alone

Rows: `p_tur_bought` (ein in `bought_one_of_five`, per own words, maskana) [where forum is court]; `p_tur_cow` (ein in `cow_lender_sure`, per own words, maskana) [plain-text condition, not read: 'He who takes from another must bring proof.']; `p_tur_deposit` (yesh in `deposit_two_bundles`, per own words, maskana) *(model-inferred)* [where known is ought]; `p_tur_gored` (ein in `gored_cow`, per own words, maskana) [plain-text condition, not read: 'Even when the goring ox is not in its owner's hands. In the Rosh's name: if the injured one has seized it without witnesses and is sure, he is believed by a migo.']; `p_tur_heaven` (yesh in `maneh_heaven`, per own words, maskana) [where forum is heaven, doubt is owed]; `p_tur_maneh` (ein in `maneh_dont_know`, per own words, maskana) [where backing is alone, forum is court]; `p_tur_ox` (ein in `ox_owner_unsure`, per own words, maskana); `p_tur_slave` (ein in `slave_seller_unsure`, per own words, maskana) [where backing is alone]; `p_tur_swap_sure` (ein in `swapped_cow_buyer_sure`, per own words, maskana) [plain-text condition, not read: 'It stays with the first owner. So too when both are unsure, against the Rambam.']; `p_tur_witness` (yesh in `one_witness_dont_know`, per own words, maskana) [where backing is witness].

Sources: Tur, Choshen Mishpat 222:2; Tur, Choshen Mishpat 344:6; Tur, Choshen Mishpat 300:2; Tur, Choshen Mishpat 399:4; Tur, Choshen Mishpat 75:25; Tur, Choshen Mishpat 75:6; Tur, Choshen Mishpat 223:2; Tur, Choshen Mishpat 400:1; Tur, Choshen Mishpat 223:1; Tur, Choshen Mishpat 75:12.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `cow_lender_sure.doubt` | owed | 4 | `rambam/plain`, `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/sma` |
| `bought_one_of_five.known` | need_not | 3 | `r_akiva/tosafot #p_akiva_bought`, `shulchan_arukh/plain`, `shulchan_arukh/sma` |
| `bought_one_of_five.backing` | alone | 2 | `rosh/plain`, `tur/plain` |
| `bride_forced.backing` | alone | 2 | `shmuel/tosafot`, `l_shmuel_gored_bride` |
| `robbed_one_of_five.known` | need_not | 2 | `r_akiva/rava #p_akiva_bought`, `rav_yehuda/tosafot` |
| `slave_seller_unsure.doubt` | owed | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `slave_seller_unsure.known` | need_not | 2 | `shulchan_arukh/plain`, `shulchan_arukh/sma` |
| `swapped_cow_buyer_sure.doubt` | owed | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `swapped_cow_buyer_sure.known` | need_not | 2 | `shulchan_arukh/plain`, `shulchan_arukh/sma` |
| `bought_one_of_five.known` | ought | 1 | `r_akiva/rava #p_akiva_bought` |
| `bride_forced.backing` | migo | 1 | `rosh/plain` |
| `cow_lender_sure.backing` | alone | 1 | `tur/plain` |
| `deposit_two_bundles.backing` | migo | 1 | `tur/plain` |
| `ox_owner_unsure.backing` | alone | 1 | `tur/plain` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_mishna_cow_inferred` (yesh in `cow_lender_sure`, per the Gemara, deflected) in `mishna_bm_97b/plain` (the reading names no feature, so tested on the whole schema: `sure`, `known`, `doubt`, `forum`, `backing`): fits with the other rows of that reading. Sources: Bava Metzia 97b:5.
- `p_mishna_maneh_inferred` (ein in `maneh_dont_know`, per the Gemara, deflected) in `mishna_bk_118a/plain` (the reading names no feature, so tested on the whole schema: `sure`, `known`, `doubt`, `forum`, `backing`): fits with the other rows of that reading. Sources: Bava Kamma 118a:8.
- `p_mishna_stones_inferred` (yesh in `house_stones`, per the Gemara, deflected) in `mishna_bm_116b/plain` (the reading names no feature, so tested on the whole schema: `sure`, `known`, `doubt`, `forum`, `backing`): fits with the other rows of that reading. Sources: Bava Metzia 116b:6.
- `p_ri_father_first` (yesh in `blemishes_father_sure`, per Tosafot, rejected) [plain-text condition, not read: 'If the father were sure, he would not have to bring proof.'] in `ri/tosafot` (the reading names no feature, so tested on the whole schema: `sure`, `known`, `doubt`, `forum`, `backing`): fits with the other rows of that reading. Sources: Tosafot on Ketubot 76a:2:1.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'A fine on a sinner.': `p_rosh_robbed`.
- 'A fine: by Torah law he would not pay in a doubt. Each one swears and is paid.': `p_rambam_robbed`.
- 'Because he knows for certain that he owes one of them. The reason is the certain debt, not that each man is sure.': `p_akiva_robbed_tosafot`.
- 'Because the claim is her father's, and he is unsure.': `p_ritva_blemish`.
- 'Because the claim is her father's.': `p_ri_blemish`.
- 'Because the claim is not hers: the money is her father's, and he is not sure.': `p_meir_blemish_ashi`.
- 'Because where a flaw is found, there it is presumed to have been (כאן נמצאו).': `p_rambam_father`.
- 'Both are sure, and they divide it.': `p_sumchus_swap_rabba`.
- 'Both are sure.': `p_rambam_widow`, `p_sa_widow`.
- 'By R. Elazar: she claims a hundred against nothing, and is believed for a better claim that she gave up.': `p_gamliel_wood_elazar`.
- 'By an oath: the one who knows swears and takes.': `p_rema_expenses`.
- 'Even when the goring ox is not in its owner's hands. He does not even swear.': `p_sa_gored`.
- 'Even when the goring ox is not in its owner's hands. In the Rosh's name: if the injured one has seized it without witnesses and is sure, he is believed by a migo.': `p_tur_gored`.
- 'For Rav Huna: the sure brother speaks for one who is unsure. Even a power of attorney would not help, since he is no better than the man who sent him.': `p_rashba_brother`.
- 'He lays the money down among them and goes.': `p_tarfon_robbed`.
- 'He lays the price down among them and goes.': `p_tarfon_bought`, `p_akiva_bought`.
- 'He pays because he admits that he owed, and doubts whether he was freed.': `p_ran_repaid`.
- 'He pays because he cannot swear against the witness.': `p_avraham_witness`.
- 'He pays because he knows that he owes, and does not know whether he paid.': `p_sa_repaid`.
- 'He pays because he knows that he owes, and doubts whether he paid.': `p_tur_repaid`.
- 'He pays because he owes an oath and cannot swear it.': `p_sa_witness`.
- 'He pays because he was careless.': `p_rambam_deposit`.
- 'He pays because he was careless. Each depositor swears and takes what he claims.': `p_rosh_deposit`.
- 'He pays because the Torah makes him swear and he cannot, not because the other is sure.': `p_abba_half`, `p_rava_half`, `p_rosh_half`, `p_rambam_half`, `p_tur_half`, `p_sa_half`.
- 'He pays because the debt is certain and the release is in doubt.': `p_mishna_repaid`, `p_rif_repaid`.
- 'He pays each of them as a fine, though he did not swear falsely.': `p_akiva_bought_pious`.
- 'He pays each of them because he should have been careful.': `p_mishna_deposit`.
- 'He pays each of them in law, though he did nothing wrong.': `p_akiva_bought_law`.
- 'He pays each one as a fine, even if he did not swear falsely.': `p_akiva_robbed_fine`.
- 'He rules like Rabban Gamliel for the better claim, or for her prior status.': `p_shmuel_bride_rashba`.
- 'He spoke only where both are unsure, so his rule of dividing does not reach this case.': `p_sumchus_swap_rava`.
- 'He swears heset and does not pay, though the claimant is sure and has a witness.': `p_some_witness`.
- 'He who takes from another must bring proof.': `p_tur_cow`.
- 'He who takes from another must bring proof. He swears that he does not know.': `p_sa_cow`.
- 'He who takes must bring proof, and the owner is the one taking.': `p_rambam_renter`, `p_sa_renter`.
- 'He who takes must bring proof.': `p_rambam_ox`.
- 'If the father were sure, he would not have to bring proof.': `p_ri_father_first`.
- 'If the man himself had claimed 'I am your brother'. Even though such a claim is weak, since the brothers cannot know.': `p_abaye_brother`.
- 'It is about the oath, from which heirs are free. He gives no reason; that this is the reason is our reading, from the Tur.': `p_sa_heirs`.
- 'It is about the oath: an heir was not expected to know, so he does not pay for want of it. He need not even swear.': `p_tur_heirs`.
- 'It is about the oath: he who cannot swear pays only where he ought to have known, and heirs are not expected to know what their father did.': `p_ri_heirs`.
- 'It is about the oath: he who cannot swear pays only where his 'I do not know' is weak, and that of heirs is not.': `p_rashba_heirs`.
- 'It is in the seller's presumed ownership, even in the marsh.': `p_meiri_swap_sure`.
- 'It stays with the first owner until the other proves his claim. So too when one is sure and one is not.': `p_rif_swap`, `p_rosh_swap`.
- 'It stays with the first owner. So too when both are unsure, against the Rambam.': `p_tur_swap_sure`.
- 'No heed is paid to the husband, though he claims: perhaps a man came to you, and you have nothing.': `p_rambam_wood`.
- 'Of one cow, borrowed and then rented: he was surely liable for it, so it is like 'I do not know whether I returned it'. The ground is the certain debt.': `p_nachman_cow_rashba`.
- 'On the oath alone he does not pay: the oath goes back to Sinai.': `p_rav_half`, `p_shmuel_half`.
- 'Only where he swore falsely, from the verse "to him whose it is he shall give it".': `p_akiva_robbed_swore`.
- 'Rav Ashi, by Rashi: it is her body's prior status that does not serve another person.': `p_meir_blemish_rashi`.
- 'She is believed because of her body's prior status.': `p_gamliel_bride_status`.
- 'She is believed because she gave up a better claim.': `p_gamliel_bride_migo`.
- 'That it is a fine is our reading, from the Rambam, whose words he follows without the reason.': `p_sa_robbed`.
- 'The buyer does not take it all without proof. But the seller does not keep it by swearing that he does not know: they divide it (20:10:3).': `p_maggid_swap_sure`.
- 'The buyer must bring proof, or the seller swears that he does not know.': `p_sa_slave`.
- 'The buyer must bring proof.': `p_sa_swap_sure`.
- 'The buyer must bring proof. When both are unsure and neither holds it, they divide (20:11).': `p_rambam_swap_sure`.
- 'The father must bring proof. He does not say whether it matters that he is sure; that he follows the place where the flaw was found is our reading, from his likeness to the Rambam.': `p_sa_father`.
- 'The halacha is like Rabban Gamliel, but for her body's prior status.': `p_ritva_bride`.
- 'The sure one claims for another, so he is not a party to the claim.': `p_mishna_brother_abaye`.
- 'The verse frees heirs from the oath that their father would owe, and so from paying for want of it.': `p_baraita_heirs`.
- 'The view of some, which he brings in the Rashba's name.': `p_rema_father`.
- 'The words 'a great rule' teach instead that in money we do not follow the majority.': `p_chachamim_gored_alt`.
- 'They divide it, by his own rule that money in doubt is divided. The unsure answer weakens the one claimed from.': `p_sumchus_ox_unsure`.
- 'To satisfy Heaven.': `p_rif_heaven`, `p_ran_heaven`.
- 'To satisfy Heaven. No one claims, so there is no sure claimant.': `p_mishna_unclaimed`, `p_rosh_unclaimed`, `p_rif_unclaimed`, `p_rambam_unclaimed`, `p_tur_unclaimed`, `p_sa_unclaimed`, `p_rema_unclaimed`.
