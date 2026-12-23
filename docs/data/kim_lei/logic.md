# Logic check for קים ליה בדרבה מיניה (`kim_lei`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `penalty`, graver penalty (court_death: death by the court; on_the_spot: may be killed on the spot; karet: karet; heaven_death: death from Heaven; lashes: lashes), `timing`, order of the two (together: both at once; payment_first: payment fell due first; payment_after: payment fell due after), `warned`, warning (warned: he was warned; unwarned: in error or not warned), `tie`, how the two are tied (one_party: one party (or a sin against Heaven); two_parties: death for one man, payment to another; two_doers: one man sins, another pays), `payment`, what is paid (value: damage or the price of the thing; thing: the stolen thing itself; fine: a fine; added: a payment that the Torah added in express words; contract: what he owes by agreement; seized: money that the payee already seized).
Rows the text only raises (certainty: possible), left out of every reading: `p_shakh_later`, `p_maharshal_seized`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

- **Rava, as Tosafot reads it, taking the alternative `p_rava_cow_first`**: `p_rava_rams` (yesh) against `p_rava_took` (ein). Rows: `p_rava_rams` (yesh in `breakin_took`, per Tosafot, contested) [plain-text condition, not read: 'in his own case, 'since it came out of Rav's mouth'']; `p_rava_took` (ein in `breakin_took`, per own words, maskana) [where payment is thing]. Sources: Sanhedrin 72a:14; Tosafot on Bava Kamma 70b:17:2; Sanhedrin 72a:5.
- **Rava, as Tosafot reads it, taking the alternative `p_rava_cow_second`**: `p_rava_rams` (yesh) against `p_rava_took` (ein). Rows: `p_rava_rams` (yesh in `breakin_took`, per Tosafot, contested) [plain-text condition, not read: 'in his own case, 'since it came out of Rav's mouth'']; `p_rava_took` (ein in `breakin_took`, per own words, maskana) [where payment is thing]. Sources: Sanhedrin 72a:14; Tosafot on Bava Kamma 70b:17:2; Sanhedrin 72a:5.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_contradicts_meir_money__meir_slaughter`** (R. Meir; raised by the Gemara; outcome answered): `p_meir_money` (yesh in `stack_shabbat`, per the Gemara, maskana) [where penalty is court_death, payment is value] vs `p_meir_slaughter` (ein in `shabbat_slaughter`, per Rabba, contested) [where payment is fine]. The map records an answer. Features: recorded case values part the two ends on `payment`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_meir_money`, {payment} fits as recorded. In the whole reading of `p_meir_slaughter`, {payment} fits as recorded. Recorded answer: The Gemara first gives R. Yochanan's answer: someone else slaughtered for the thief (33b:10). Sources: Ketubot 33b:9; Ketubot 37a:11; Ketubot 34b:1; Ketubot 34a:10.
- **`l_contradicts_meiri_slave__meiri_parties`** (Meiri (R. Menachem HaMeiri); raised by Meiri (R. Menachem HaMeiri); outcome answered): `p_meiri_slave` (yesh in `bound_slave`, per own words, maskana) [where tie is one_party] vs `p_meiri_parties` (ein in `two_parties`, per own words, maskana) [where tie is two_parties]. The map records an answer. Features: recorded case values and the rows' structured conditions part the two ends on `tie`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_meiri_slave`, {tie} does not fit. In the whole reading of `p_meiri_parties`, {tie} does not fit. Recorded answer: The fire makes him a pursuer, whom the owner of the kid may strike, so he owes his life to that owner too. Sources: Meiri on Bava Kamma 22b:3; Meiri on Sanhedrin 74a:3.
- **`l_contradicts_nechunya_teruma_abaye__nechunya_fat`** (R. Nechunya b. HaKana; raised by the Gemara; outcome answered): `p_nechunya_teruma_abaye` (yesh in `teruma_eaten`, per Abaye, contested) vs `p_nechunya_fat` (ein in `stolen_fat`, per Rav Chisda, maskana) [where timing is payment_first]. The map records an answer. Features: recorded case values part the two ends on `timing`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_nechunya_teruma_abaye`, {timing} fits as recorded. In the whole reading of `p_nechunya_fat`, {timing} fits as recorded. Recorded answer: A friend put the food in his mouth, or down his throat, so he had not acquired it before he ate. Sources: Ketubot 30b:4; Ketubot 30a:6; Ketubot 30b:3.
- **`l_contradicts_papa_cow__papa_muzzle`** (Rav Papa; raised by Rav Ashi; outcome answered): `p_papa_cow` (yesh in `borrowed_cow`, per own words, maskana) [where timing is together] vs `p_papa_muzzle` (ein in `muzzled_ox`, per own words, maskana) [where timing is payment_first]. The map records an answer. Features: the rows' structured conditions part the two ends on `timing`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_papa_cow`, {timing} fits as recorded. In the whole reading of `p_papa_muzzle`, {timing} fits as recorded. Recorded answer: Rav Ashi says only that Rav Papa 'comes to teach us' that the two are not alike. Rashi gives the reason. Sources: Ketubot 34b:5; Ketubot 34b:4; Bava Metzia 91a:6.
- **`l_contradicts_rambam_lifted__rambam_arrow`** (Rambam (Mishneh Torah); raised by Maggid Mishneh (R. Vidal of Tolosa); outcome answered): `p_rambam_lifted` (ein in `purse_lifted`, per own words, maskana) [where timing is payment_first] vs `p_rambam_arrow` (yesh in `arrow_silk`, per own words, maskana) [where timing is together]. The map records an answer. Features: recorded case values and the rows' structured conditions part the two ends on `timing`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rambam_lifted`, {timing} does not fit. In the whole reading of `p_rambam_arrow`, {timing} does not fit. Recorded answer: The Gemara gives the baraita to Ben Azzai only by its first version. By the second, an arrow is different because it cannot be called back, and the baraita is everyone's. Sources: Maggid Mishneh on Mishneh Torah, Theft 3:2:1; Mishneh Torah, Theft 3:2.
- **`l_contradicts_rava_pursuer__rava_two`** (Rava; raised by Tosafot; outcome answered): `p_rava_pursuer` (yesh in `pursuer`, per own words, maskana) vs `p_rava_two` (ein in `witnesses_two`, per own words, maskana) [where tie is two_parties]. The map records an answer. Features: recorded case values part the two ends on `penalty`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rava_pursuer`, {penalty} does not fit. In the whole reading of `p_rava_two`, {penalty} does not fit. Recorded answer: R. Yitzchak b. Mordechai's answer. Rabbeinu Tam answers that only false witnesses pay when there are two parties. Tosafot on Ketubot 30b:6:1 add that the author of the rule on the pursuer is Rabba and not Rava. Sources: Tosafot on Bava Kamma 22b:5:1; Sanhedrin 74a:7; Sanhedrin 10a:3.
- **`l_contradicts_rava_rams__rava_harlot`** (Rava; raised by Tosafot; outcome answered): `p_rava_rams` (yesh in `breakin_took`, per Tosafot, contested) [plain-text condition, not read: 'in his own case, 'since it came out of Rav's mouth''] vs `p_rava_harlot` (yesh in `harlot_fee`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; if he gives it, it is a true fee and not a gift']. The map records an answer. Features: the two ends do not clash as stances. Recorded answer: The Ketzot (28:1:1) answers otherwise: a burglar's penalty counts as carried out, so he owes nothing even before Heaven. Sources: Tosafot on Bava Kamma 70b:17:2; Sanhedrin 72a:14; Bava Kamma 70b:17; Bava Kamma 70b:18.
- **`l_contradicts_rava_rams__rava_took`** (Rava; raised by Ba'al HaMaor (R. Zerachya HaLevi); outcome answered): `p_rava_rams` (yesh in `breakin_took`, per Tosafot, contested) [plain-text condition, not read: 'in his own case, 'since it came out of Rav's mouth''] vs `p_rava_took` (ein in `breakin_took`, per own words, maskana) [where payment is thing]. A reader's own row replaces one end (`p_rava_rams_piety`). Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: It was piety, in honor of Rav, and the law is not learned from it. The Meiri says the same (Sanhedrin 72a:3). The Ba'al HaMaor's text has coins and not rams. Sources: HaMaor HaGadol on Sanhedrin 17a:1; Sanhedrin 72a:14; Tosafot on Bava Kamma 70b:17:2; Sanhedrin 72a:5.
- **`l_contradicts_yochanan_sister__yochanan_wound`** (R. Yochanan; raised by the Gemara; outcome answered): `p_yochanan_sister` (yesh in `sister_lashes`, per the Gemara, maskana) [where penalty is lashes, warned is warned] vs `p_yochanan_wound` (ein in `wounder_yk`, per the Gemara, maskana) [where penalty is lashes, payment is added]. The map records an answer. Features: recorded case values part the two ends on `payment`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_yochanan_sister`, {payment} fits as recorded. In the whole reading of `p_yochanan_wound`, {payment} fits as recorded. Recorded answer: Wounding is an exception that the Torah made in express words, as R. Ila'a says of false witnesses. Sources: Ketubot 32b:4; Ketubot 32b:3; Ketubot 32b:5.

## 3. Readings with clashing rows

46 readings with rows whose stances clash; 74 hold one stance throughout (or have one row).

### Ba'al HaMaor (R. Zerachya HaLevi), plain reading

Frame `baal_hamaor/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {payment}: fits as recorded
- {timing}: fits if filled (1 value): `breakin_later.timing` = payment_after
- {warned}: fits if filled (2 values): `breakin_later.warned` = unwarned, `breakin_took.warned` = warned

Rows: `p_hamaor_blater` (yesh in `breakin_later`, per own words, maskana) [plain-text condition, not read: 'he bought them with his blood when he took them, so nothing new falls due when he breaks them']; `p_hamaor_took` (ein in `breakin_took`, per own words, maskana) [where payment is thing].

Sources: HaMaor HaGadol on Sanhedrin 17a:1.

### Baraita (the stolen purse, Ketubot 31a), plain reading

Frame `baraita_ketubot_31a/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `timing`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {timing}: fits as recorded
- {warned}: fits if filled (2 values): `purse_dragged.warned` = warned, `purse_lifted.warned` = unwarned

Rows: `p_baraita_dragged` (yesh in `purse_dragged`, per own words, maskana) [where timing is together, payment is value]; `p_baraita_lifted` (ein in `purse_lifted`, per own words, maskana) [where timing is payment_first].

Sources: Ketubot 31a:5; Sanhedrin 72a:13.

### Meiri (R. Menachem HaMeiri), plain reading

Frame `meiri/plain`. 25 rows count, 156 clashing pairs. Features named in its rows' conditions: `penalty`, `timing`, `warned`, `tie`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {penalty, timing, payment}: fits if filled (1 value): `two_parties.payment` = seized
- {penalty, warned}: fits if filled (19 values): `arrow_silk.warned` = unwarned, `borrowed_cow.warned` = warned, `bound_slave.warned` = unwarned, `breakin_broke.warned` = unwarned, `breakin_later.warned` = warned, `breakin_took.warned` = warned, `death_rule.warned` = unwarned, `fig_sale.warned` = unwarned, `harlot_fee.warned` = unwarned, `kid_breakin.warned` = unwarned, `kid_earlier.warned` = unwarned, `purse_dragged.warned` = unwarned, `purse_lifted.warned` = warned, `pursuer.warned` = unwarned, `rescue_fine.warned` = warned, `shabbat_slaughter.warned` = unwarned, `stolen_fat.penalty` = heaven_death, `two_parties.warned` = warned, `wounder_shabbat.warned` = unwarned

Rows: `p_meiri_arrow` (yesh in `arrow_silk`, per own words, maskana) [where timing is together]; `p_meiri_blater` (ein in `breakin_later`, per own words, maskana) [where timing is payment_after]; `p_meiri_breakin` (yesh in `breakin_broke`, per own words, maskana) [where timing is together]; `p_meiri_cow` (ein in `borrowed_cow`, per own words, maskana) [where timing is payment_first]; `p_meiri_death` (yesh in `death_rule`, per own words, maskana); `p_meiri_dragged` (yesh in `purse_dragged`, per own words, maskana) [where timing is together, payment is value/fine]; `p_meiri_error` (yesh in `death_unwarned`, per own words, maskana) [where penalty is court_death]; `p_meiri_fat` (ein in `stolen_fat`, per own words, maskana) [where timing is payment_first]; `p_meiri_fig` (yesh in `fig_sale`, per own words, maskana); `p_meiri_harlot` (yesh in `harlot_fee`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; if he gives it, it is a true fee']; `p_meiri_karet` (ein in `karet_rule`, per own words, maskana) [where penalty is karet, warned is unwarned]; `p_meiri_kbreak` (yesh in `kid_breakin`, per own words, maskana) [where timing is together]; `p_meiri_kid` (yesh in `kid_earlier`, per own words, maskana) [where timing is together]; `p_meiri_lifted` (ein in `purse_lifted`, per own words, maskana) [where timing is payment_first]; `p_meiri_muzzle` (ein in `muzzled_ox`, per own words, maskana) [where timing is payment_first]; `p_meiri_parties` (ein in `two_parties`, per own words, maskana) [where tie is two_parties]; `p_meiri_pursuer` (yesh in `pursuer`, per own words, maskana) [where tie is one_party]; `p_meiri_rescue` (ein in `rescue_fine`, per own words, maskana) [where timing is payment_after]; `p_meiri_silk` (ein in `teruma_silk`, per own words, maskana) [where tie is two_parties]; `p_meiri_slaughter` (yesh in `shabbat_slaughter`, per own words, maskana); `p_meiri_slave` (yesh in `bound_slave`, per own words, maskana) [where tie is one_party]; `p_meiri_teruma` (ein in `teruma_eaten`, per own words, maskana) [where penalty is karet/heaven_death]; `p_meiri_took` (ein in `breakin_took`, per own words, maskana) [where payment is thing]; `p_meiri_unwarned` (ein in `lashes_unwarned`, per own words, maskana) [where penalty is lashes, warned is unwarned]; `p_meiri_wound_shabbat` (yesh in `wounder_shabbat`, per own words, maskana) [where penalty is court_death].

Sources: Meiri on Ketubot 31a:2; Meiri on Sanhedrin 72a:3; Meiri on Ketubot 34b:3; Meiri on Ketubot 34b:1; Meiri on Ketubot 31a:3; Meiri on Ketubot 30a:4; Meiri on Ketubot 31a:1; Meiri on Ketubot 30b:1; Meiri on Bava Kamma 70b:14; Meiri on Bava Kamma 70b:16; Meiri on Ketubot 34b:2; Meiri on Bava Metzia 91a:3; Meiri on Sanhedrin 74a:3; Meiri on Sanhedrin 73b:1; Meiri on Ketubot 30b:2; Meiri on Bava Kamma 70b:8; Meiri on Bava Kamma 22b:3; Meiri on Bava Kamma 70b:9; Meiri on Bava Kamma 87a:12.

### Anonymous Mishna (wounding on Yom Kippur and on Shabbat, Bava Kamma 87a), plain reading

Frame `mishna_bk_87a/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `penalty`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {penalty}: fits as recorded
- {tie}: fits if filled (1 value): `wounder_yk.tie` = two_doers
- {warned}: fits if filled (2 values): `wounder_shabbat.warned` = warned, `wounder_yk.warned` = unwarned

Rows: `p_mishna_wound_shabbat` (yesh in `wounder_shabbat`, per own words, maskana) [where penalty is court_death]; `p_mishna_wound_yk` (ein in `wounder_yk`, per the Gemara, maskana) [where payment is added].

Sources: Bava Kamma 87a:10; Bava Kamma 87a:6; Ketubot 32b:5.

### R. Mana (Yerushalmi), as Penei Moshe (R. Moshe Margolies) reads it

Frame `r_mana/penei_moshe`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `timing`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {timing}: fits as recorded
- {payment}: fits as recorded
- {tie}: fits if filled (1 value): `muzzled_ox.tie` = two_doers
- {warned}: fits if filled (2 values): `muzzled_ox.warned` = warned, `sister_lashes.warned` = unwarned

Rows: `p_mana_muzzle` (ein in `muzzled_ox`, per own words, maskana) [where timing is payment_after]; `p_mana_sister` (yesh in `sister_lashes`, per Penei Moshe (R. Moshe Margolies), maskana) [where timing is together].

Sources: Jerusalem Talmud Ketubot 3:1:14; Penei Moshe on Jerusalem Talmud Ketubot 3:1:14:2.

### R. Meir, plain reading

Frame `r_meir/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `penalty`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {penalty}: fits as recorded
- {payment}: fits as recorded
- {warned}: fits if filled (2 values): `stack_shabbat.warned` = unwarned, `witnesses_debt.warned` = warned

Rows: `p_meir_money` (yesh in `stack_shabbat`, per the Gemara, maskana) [where penalty is court_death, payment is value]; `p_meir_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes].

Sources: Ketubot 37a:11; Ketubot 34b:1; Makkot 4a:11.

### R. Meir, as Abaye reads it

Frame `r_meir/abaye`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `penalty`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {penalty}: fits as recorded
- {payment}: fits as recorded *(degenerate)*
- {warned}: fits if filled (3 values): `muzzled_ox.warned` = unwarned, `stack_shabbat.warned` = warned, `witnesses_debt.warned` = unwarned

Rows: `p_meir_money` (yesh in `stack_shabbat`, per the Gemara, maskana) [where penalty is court_death, payment is value]; `p_meir_muzzle` (ein in `muzzled_ox`, per Abaye, maskana) [where penalty is lashes]; `p_meir_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes].

Sources: Ketubot 37a:11; Ketubot 34b:1; Bava Metzia 91a:4; Makkot 4a:11.

### R. Meir, as R. Yochanan reads it

Frame `r_meir/r_yochanan`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `penalty`, `tie`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {payment}: fits as recorded *(degenerate)*
- {penalty, tie}: fits as recorded *(degenerate)*
- {warned}: fits if filled (3 values): `agent_slaughter.warned` = unwarned, `stack_shabbat.warned` = warned, `witnesses_debt.warned` = unwarned

Rows: `p_meir_agent` (ein in `agent_slaughter`, per R. Yochanan, contested) [where tie is two_doers]; `p_meir_money` (yesh in `stack_shabbat`, per the Gemara, maskana) [where penalty is court_death, payment is value]; `p_meir_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes].

Sources: Ketubot 33b:10; Ketubot 37a:11; Ketubot 34b:1; Makkot 4a:11.

### R. Meir, as Rabba reads it

Frame `r_meir/rabba`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `penalty`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {payment}: fits as recorded *(degenerate)*
- {warned}: fits if filled (3 values): `shabbat_slaughter.warned` = unwarned, `stack_shabbat.warned` = warned, `witnesses_debt.warned` = unwarned

Rows: `p_meir_money` (yesh in `stack_shabbat`, per the Gemara, maskana) [where penalty is court_death, payment is value]; `p_meir_slaughter` (ein in `shabbat_slaughter`, per Rabba, contested) [where payment is fine]; `p_meir_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes].

Sources: Ketubot 37a:11; Ketubot 34b:1; Ketubot 33b:9; Ketubot 34a:10; Makkot 4a:11.

### R. Meir, as Rav Ashi reads it

Frame `r_meir/rav_ashi`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `penalty`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {penalty}: fits as recorded
- {payment}: fits as recorded *(degenerate)*
- {warned}: fits if filled (3 values): `shabbat_slaughter.warned` = unwarned, `stack_shabbat.warned` = unwarned, `witnesses_debt.warned` = warned

Rows: `p_meir_money` (yesh in `stack_shabbat`, per the Gemara, maskana) [where penalty is court_death, payment is value]; `p_meir_slaughter_ashi` (yesh in `shabbat_slaughter`, per Rav Ashi, contested); `p_meir_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes].

Sources: Ketubot 37a:11; Ketubot 34b:1; Bava Kamma 71a:11; Ketubot 33b:13; Makkot 4a:11.

### R. Meir, as Rav Papa reads it

Frame `r_meir/rav_papa`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `penalty`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {payment}: fits as recorded *(degenerate)*
- {warned}: fits if filled (3 values): `death_rule.warned` = unwarned, `stack_shabbat.warned` = warned, `witnesses_debt.warned` = unwarned

Rows: `p_meir_daughter` (ein in `death_rule`, per Rav Papa, contested) [where payment is fine]; `p_meir_money` (yesh in `stack_shabbat`, per the Gemara, maskana) [where penalty is court_death, payment is value]; `p_meir_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes].

Sources: Ketubot 35b:4; Ketubot 37a:11; Ketubot 34b:1; Makkot 4a:11.

### R. Meir, as Reish Lakish reads it

Frame `r_meir/reish_lakish`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `penalty`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {penalty}: fits as recorded
- {payment}: fits as recorded *(degenerate)*
- {warned}: fits if filled (3 values): `sister_lashes.warned` = unwarned, `stack_shabbat.warned` = warned, `witnesses_debt.warned` = unwarned

Rows: `p_meir_money` (yesh in `stack_shabbat`, per the Gemara, maskana) [where penalty is court_death, payment is value]; `p_meir_sister` (ein in `sister_lashes`, per Reish Lakish, maskana) [where penalty is lashes]; `p_meir_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes].

Sources: Ketubot 37a:11; Ketubot 34b:1; Ketubot 33b:8; Makkot 4a:11.

### R. Meir, as Tosafot reads it

Frame `r_meir/tosafot`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `penalty`, `timing`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {payment}: fits as recorded *(degenerate)*
- {penalty, timing}: fits as recorded *(degenerate)*
- {warned}: fits if filled (3 values): `kid_earlier.warned` = unwarned, `stack_shabbat.warned` = warned, `witnesses_debt.warned` = unwarned

Rows: `p_meir_kid_tosafot` (ein in `kid_earlier`, per Tosafot, contested) [where timing is payment_first]; `p_meir_money` (yesh in `stack_shabbat`, per the Gemara, maskana) [where penalty is court_death, payment is value]; `p_meir_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes].

Sources: Tosafot on Ketubot 34b:1:2; Ketubot 34b:1; Ketubot 37a:11; Makkot 4a:11.

### R. Nechunya b. HaKana, as Rav Chisda reads it

Frame `r_nechunya_b_hakana/rav_chisda`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `timing`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {timing}: fits as recorded
- {penalty}: fits if filled (1 value): `stolen_fat.penalty` = court_death
- {payment}: fits if filled (1 value): `karet_rule.payment` = added
- {warned}: fits if filled (2 values): `karet_rule.warned` = warned, `stolen_fat.warned` = unwarned

Rows: `p_nechunya_fat` (ein in `stolen_fat`, per Rav Chisda, maskana) [where timing is payment_first]; `p_nechunya_yk` (yesh in `karet_rule`, per own words, maskana).

Sources: Ketubot 30b:4; Ketubot 30a:5.

### R. Nechunya b. HaKana, as Rava reads it

Frame `r_nechunya_b_hakana/rava`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `penalty`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {penalty}: fits as recorded
- {payment}: fits if filled (1 value): `karet_rule.payment` = added
- {warned}: fits if filled (2 values): `karet_rule.warned` = warned, `teruma_eaten.warned` = unwarned

Rows: `p_nechunya_teruma_rava` (ein in `teruma_eaten`, per Rava, contested) [where penalty is heaven_death]; `p_nechunya_yk` (yesh in `karet_rule`, per own words, maskana).

Sources: Ketubot 30b:2; Ketubot 30b:3; Ketubot 30a:5.

### R. Yochanan, plain reading

Frame `r_yochanan/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `penalty`, `warned`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {payment}: fits as recorded
- {warned}: fits if filled (2 values): `death_rule.warned` = warned, `wounder_yk.warned` = unwarned
- {tie}: fits if filled (1 value): `wounder_yk.tie` = two_doers

Rows: `p_yochanan_death` (yesh in `death_rule`, per own words, maskana) [where penalty is court_death]; `p_yochanan_sister` (yesh in `sister_lashes`, per the Gemara, maskana) [where penalty is lashes, warned is warned]; `p_yochanan_wound` (ein in `wounder_yk`, per the Gemara, maskana) [where penalty is lashes, payment is added].

Sources: Jerusalem Talmud Ketubot 3:1:8; Ketubot 32b:3; Ketubot 32b:4; Ketubot 32b:5.

### R. Yochanan, as Ravin reads it

Frame `r_yochanan/ravin`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `penalty`, `warned`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {penalty, payment}: fits as recorded *(degenerate)*
- {penalty, warned}: fits if filled (1 value): `wounder_yk.warned` = unwarned

Rows: `p_yochanan_death` (yesh in `death_rule`, per own words, maskana) [where penalty is court_death]; `p_yochanan_error_ravin` (yesh in `death_unwarned`, per Ravin, maskana) [where penalty is court_death]; `p_yochanan_sister` (yesh in `sister_lashes`, per the Gemara, maskana) [where penalty is lashes, warned is warned]; `p_yochanan_unwarned` (ein in `lashes_unwarned`, per Ravin, maskana) [where penalty is lashes, warned is unwarned]; `p_yochanan_wound` (ein in `wounder_yk`, per the Gemara, maskana) [where penalty is lashes, payment is added].

Sources: Jerusalem Talmud Ketubot 3:1:8; Ketubot 35a:4; Ketubot 32b:3; Ketubot 32b:4; Ketubot 32b:5.

### Rabba, plain reading

Frame `rabba/plain`. 5 rows count, 9 clashing pairs. Features named in its rows' conditions: `penalty`, `timing`, `warned`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {penalty, timing}: fits as recorded
- {timing, warned}: fits if filled (3 values): `kid_breakin.warned` = warned, `pursuer.warned` = warned, `shabbat_slaughter.warned` = warned
- {timing, tie, payment}: fits if filled (1 value): `pursuer.tie` = two_doers

Rows: `p_rabba_kbreak` (split in `kid_breakin`, per own words, maskana) [yesh where timing is together; ein where timing is payment_first]; `p_rabba_kid` (ein in `kid_earlier`, per own words, maskana) [where timing is payment_first]; `p_rabba_pursuer` (yesh in `pursuer`, per own words, maskana); `p_rabba_slaughter` (yesh in `shabbat_slaughter`, per own words, maskana) [where timing is together]; `p_rabba_unwarned` (ein in `lashes_unwarned`, per the Gemara, maskana) [where penalty is lashes, warned is unwarned].

Sources: Ketubot 34b:2; Ketubot 34b:1; Bava Kamma 117b:11; Ketubot 35b:5.

### Rabbeinu Tam, as Tosafot reads it

Frame `rabbeinu_tam/tosafot`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `tie`, `payment`.
Under those features: fits if filled: `two_parties.payment` = contract.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {payment}: fits if filled (2 values): `two_parties.payment` = contract, `witnesses_one.payment` = contract
- {warned}: fits if filled (3 values): `two_parties.warned` = warned, `witnesses_one.warned` = warned, `witnesses_two.warned` = unwarned

Rows: `p_rt_one` (yesh in `witnesses_one`, per Tosafot, maskana) [where tie is one_party]; `p_rt_parties` (yesh in `two_parties`, per Tosafot, maskana) [plain-text condition, not read: 'everywhere except for false witnesses']; `p_rt_two` (ein in `witnesses_two`, per Tosafot, maskana) [where payment is added].

Sources: Tosafot on Bava Kamma 22b:5:1; Tosafot on Ketubot 30b:6:1.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 28 rows count, 208 clashing pairs. Features named in its rows' conditions: `penalty`, `timing`, `warned`, `tie`, `payment`.
Under those features: fits if filled: `bound_slave.tie` = one_party, `teruma_chametz.warned` = warned, `yk_slaughter.warned` = warned.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {penalty, warned}: fits if filled (22 values): `agent_slaughter.warned` = warned, `arrow_silk.warned` = unwarned, `borrowed_cow.warned` = unwarned, `bound_slave.warned` = unwarned, `breakin_broke.warned` = unwarned, `breakin_leaving.warned` = warned, `death_rule.warned` = unwarned, `fig_sale.warned` = unwarned, `libation.warned` = warned, `muzzled_ox.warned` = unwarned, `penalty_first.warned` = warned, `purse_dragged.warned` = unwarned, `purse_lifted.warned` = warned, `pursuer.warned` = unwarned, `shabbat_slaughter.warned` = unwarned, `stack_shabbat.warned` = unwarned, `teruma_chametz.warned` = warned, `witnesses_debt.warned` = unwarned, `witnesses_two.warned` = warned, `wounder_shabbat.warned` = unwarned, `wounder_yk.warned` = unwarned, `yk_slaughter.warned` = warned

Rows: `p_rambam_agent` (ein in `agent_slaughter`, per own words, maskana) [where tie is two_doers]; `p_rambam_arrow` (yesh in `arrow_silk`, per own words, maskana) [where timing is together]; `p_rambam_breakin` (yesh in `breakin_broke`, per own words, maskana) [where penalty is on_the_spot, timing is together]; `p_rambam_cow` (yesh in `borrowed_cow`, per own words, maskana) [where timing is together]; `p_rambam_death` (yesh in `death_rule`, per own words, maskana) [where penalty is court_death, timing is together]; `p_rambam_dragged` (yesh in `purse_dragged`, per own words, maskana) [where timing is together, payment is value]; `p_rambam_error` (yesh in `death_unwarned`, per own words, maskana) [where penalty is court_death]; `p_rambam_fig` (yesh in `fig_sale`, per own words, maskana) [where timing is together]; `p_rambam_leaving` (ein in `breakin_leaving`, per own words, maskana) [where timing is payment_after]; `p_rambam_libation` (ein in `libation`, per own words, maskana) [where timing is payment_first]; `p_rambam_lifted` (ein in `purse_lifted`, per own words, maskana) [where timing is payment_first]; `p_rambam_muzzle` (ein in `muzzled_ox`, per own words, maskana) [where timing is payment_first]; `p_rambam_pfirst` (ein in `penalty_first`, per own words, maskana) [where timing is payment_after]; `p_rambam_pursuer` (yesh in `pursuer`, per own words, maskana); `p_rambam_sister` (yesh in `sister_lashes`, per own words, maskana) [where warned is warned, timing is together]; `p_rambam_slaughter` (yesh in `shabbat_slaughter`, per own words, maskana); `p_rambam_slave` (yesh in `bound_slave`, per own words, maskana) *(model-inferred)*; `p_rambam_stack` (yesh in `stack_shabbat`, per own words, maskana) [where timing is together]; `p_rambam_tchametz_comm` (yesh in `teruma_chametz`, per own words, maskana) [where penalty is lashes]; `p_rambam_teruma` (ein in `teruma_eaten`, per own words, maskana) [where warned is unwarned, penalty is heaven_death]; `p_rambam_two` (ein in `witnesses_two`, per own words, maskana) [where tie is two_parties]; `p_rambam_unwarned` (ein in `lashes_unwarned`, per own words, maskana) [where penalty is lashes, warned is unwarned]; `p_rambam_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes]; `p_rambam_wound` (ein in `wounder_yk`, per own words, maskana) [where penalty is lashes, payment is added]; `p_rambam_wound_shabbat` (yesh in `wounder_shabbat`, per own words, maskana) [where penalty is court_death]; `p_rambam_yk` (ein in `karet_rule`, per own words, maskana) [where warned is unwarned, penalty is karet]; `p_rambam_yks` (split in `yk_slaughter`, per own words, maskana) [yesh where warned is warned; ein where warned is unwarned]; `p_rambam_yks_comm` (yesh in `yk_slaughter`, per own words, maskana) [where penalty is karet/lashes].

Sources: Mishneh Torah, Theft 3:6; Mishneh Torah, Theft 3:2; Mishneh Torah, Theft 9:13; Mishneh Torah, Theft 3:4; Mishneh Torah, Virgin Maiden 1:13; Mishneh Torah, Theft 3:1; Mishneh Torah, One Who Injures a Person or Property 4:7; Mishneh Torah, One Who Injures a Person or Property 4:5; Mishneh Torah, One Who Injures a Person or Property 4:8; Mishneh Torah, Theft 3:5; Rambam on Mishnah Sanhedrin 8:6:1; Mishneh Torah, One Who Injures a Person or Property 7:6; Mishneh Torah, Hiring 13:2; Mishneh Torah, One Who Injures a Person or Property 8:12; Mishneh Torah, Virgin Maiden 1:11; Mishneh Torah, Theft 3:3; Mishneh Torah, Damages to Property 14:10; Rambam on Mishnah Pesachim 2:4:1; Mishneh Torah, Heave Offerings 10:5; Mishneh Torah, Heave Offerings 6:6; Mishneh Torah, Testimony 21:10; Mishneh Torah, Testimony 18:1; Mishneh Torah, One Who Injures a Person or Property 4:9; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 16:12; Rambam on Mishnah Bava Kamma 7:2:1.

### Rambam (Mishneh Torah), as Maggid Mishneh (R. Vidal of Tolosa) reads it

Frame `rambam/maggid_mishneh`. 30 rows count, 238 clashing pairs. Features named in its rows' conditions: `penalty`, `timing`, `warned`, `tie`, `payment`.
Under those features: fits if filled: `bound_slave.tie` = one_party, `purse_later.timing` = together, `teruma_chametz.warned` = warned, `yk_slaughter.warned` = warned.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {penalty, warned}: fits if filled (24 values): `agent_slaughter.warned` = warned, `arrow_silk.warned` = unwarned, `borrowed_cow.warned` = unwarned, `bound_slave.warned` = unwarned, `breakin_broke.warned` = warned, `breakin_leaving.warned` = unwarned, `breakin_took.warned` = unwarned, `death_rule.warned` = unwarned, `fig_sale.warned` = unwarned, `libation.warned` = warned, `muzzled_ox.warned` = unwarned, `penalty_first.warned` = warned, `purse_dragged.warned` = unwarned, `purse_later.warned` = unwarned, `purse_lifted.warned` = warned, `pursuer.warned` = warned, `shabbat_slaughter.warned` = unwarned, `stack_shabbat.warned` = unwarned, `teruma_chametz.warned` = warned, `witnesses_debt.warned` = unwarned, `witnesses_two.warned` = warned, `wounder_shabbat.warned` = unwarned, `wounder_yk.warned` = unwarned, `yk_slaughter.warned` = warned

Rows: `p_rambam_agent` (ein in `agent_slaughter`, per own words, maskana) [where tie is two_doers]; `p_rambam_arrow` (yesh in `arrow_silk`, per own words, maskana) [where timing is together]; `p_rambam_breakin` (yesh in `breakin_broke`, per own words, maskana) [where penalty is on_the_spot, timing is together]; `p_rambam_cow` (yesh in `borrowed_cow`, per own words, maskana) [where timing is together]; `p_rambam_death` (yesh in `death_rule`, per own words, maskana) [where penalty is court_death, timing is together]; `p_rambam_dragged` (yesh in `purse_dragged`, per own words, maskana) [where timing is together, payment is value]; `p_rambam_error` (yesh in `death_unwarned`, per own words, maskana) [where penalty is court_death]; `p_rambam_fig` (yesh in `fig_sale`, per own words, maskana) [where timing is together]; `p_rambam_later` (yesh in `purse_later`, per Maggid Mishneh (R. Vidal of Tolosa), maskana); `p_rambam_leaving` (ein in `breakin_leaving`, per own words, maskana) [where timing is payment_after]; `p_rambam_libation` (ein in `libation`, per own words, maskana) [where timing is payment_first]; `p_rambam_lifted` (ein in `purse_lifted`, per own words, maskana) [where timing is payment_first]; `p_rambam_muzzle` (ein in `muzzled_ox`, per own words, maskana) [where timing is payment_first]; `p_rambam_pfirst` (ein in `penalty_first`, per own words, maskana) [where timing is payment_after]; `p_rambam_pursuer` (yesh in `pursuer`, per own words, maskana); `p_rambam_sister` (yesh in `sister_lashes`, per own words, maskana) [where warned is warned, timing is together]; `p_rambam_slaughter` (yesh in `shabbat_slaughter`, per own words, maskana); `p_rambam_slave` (yesh in `bound_slave`, per own words, maskana) *(model-inferred)*; `p_rambam_stack` (yesh in `stack_shabbat`, per own words, maskana) [where timing is together]; `p_rambam_tchametz_comm` (yesh in `teruma_chametz`, per own words, maskana) [where penalty is lashes]; `p_rambam_teruma` (ein in `teruma_eaten`, per own words, maskana) [where warned is unwarned, penalty is heaven_death]; `p_rambam_took` (ein in `breakin_took`, per Maggid Mishneh (R. Vidal of Tolosa), maskana) [where payment is thing]; `p_rambam_two` (ein in `witnesses_two`, per own words, maskana) [where tie is two_parties]; `p_rambam_unwarned` (ein in `lashes_unwarned`, per own words, maskana) [where penalty is lashes, warned is unwarned]; `p_rambam_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes]; `p_rambam_wound` (ein in `wounder_yk`, per own words, maskana) [where penalty is lashes, payment is added]; `p_rambam_wound_shabbat` (yesh in `wounder_shabbat`, per own words, maskana) [where penalty is court_death]; `p_rambam_yk` (ein in `karet_rule`, per own words, maskana) [where warned is unwarned, penalty is karet]; `p_rambam_yks` (split in `yk_slaughter`, per own words, maskana) [yesh where warned is warned; ein where warned is unwarned]; `p_rambam_yks_comm` (yesh in `yk_slaughter`, per own words, maskana) [where penalty is karet/lashes].

Sources: Mishneh Torah, Theft 3:6; Mishneh Torah, Theft 3:2; Mishneh Torah, Theft 9:13; Mishneh Torah, Theft 3:4; Mishneh Torah, Virgin Maiden 1:13; Mishneh Torah, Theft 3:1; Mishneh Torah, One Who Injures a Person or Property 4:7; Mishneh Torah, One Who Injures a Person or Property 4:5; Mishneh Torah, One Who Injures a Person or Property 4:8; Mishneh Torah, Theft 3:5; Maggid Mishneh on Mishneh Torah, Theft 3:2:2; Rambam on Mishnah Sanhedrin 8:6:1; Mishneh Torah, One Who Injures a Person or Property 7:6; Mishneh Torah, Hiring 13:2; Mishneh Torah, One Who Injures a Person or Property 8:12; Mishneh Torah, Virgin Maiden 1:11; Mishneh Torah, Theft 3:3; Mishneh Torah, Damages to Property 14:10; Rambam on Mishnah Pesachim 2:4:1; Mishneh Torah, Heave Offerings 10:5; Mishneh Torah, Heave Offerings 6:6; Maggid Mishneh on Mishneh Torah, Theft 9:13:2; Mishneh Torah, Testimony 21:10; Mishneh Torah, Testimony 18:1; Mishneh Torah, One Who Injures a Person or Property 4:9; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 16:12; Rambam on Mishnah Bava Kamma 7:2:1.

### Ramban (R. Moshe b. Nachman), plain reading

Frame `ramban/plain`. 3 rows count, 3 clashing pairs. Features named in its rows' conditions: `timing`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {timing, payment}: fits as recorded
- {penalty, timing}: fits as recorded *(degenerate)*
- {timing, warned}: fits if filled (2 values): `breakin_took.warned` = warned, `purse_later.warned` = unwarned

Rows: `p_ramban_blater` (ein in `breakin_later`, per own words, maskana) [where timing is payment_after]; `p_ramban_later` (split in `purse_later`, per own words, maskana) [yesh where timing is together; ein where timing is payment_after]; `p_ramban_took` (ein in `breakin_took`, per own words, maskana) [where payment is thing].

Sources: Milchemet Hashem on Sanhedrin 17a:1.

### Ran (R. Nissim of Gerona), plain reading

Frame `ran/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `penalty`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {penalty}: fits as recorded
- {payment}: fits if filled (1 value): `karet_rule.payment` = added
- {warned}: fits if filled (2 values): `death_rule.warned` = unwarned, `karet_rule.warned` = warned

Rows: `p_ran_death` (yesh in `death_rule`, per own words, maskana); `p_ran_karet` (ein in `karet_rule`, per own words, maskana) [where penalty is karet].

Sources: Ran on Ketubot 13b:11; Ran on Ketubot 13a:20.

### Rashba (R. Shlomo b. Aderet), plain reading

Frame `rashba/plain`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `tie`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {timing, tie}: fits as recorded
- {timing, payment}: fits if filled (1 value): `two_parties.payment` = added
- {warned}: fits if filled (5 values): `bound_slave.warned` = unwarned, `penalty_first.warned` = warned, `pursuer.warned` = unwarned, `teruma_silk.warned` = unwarned, `two_parties.warned` = warned

Rows: `p_rashba_parties` (ein in `two_parties`, per own words, maskana) [where tie is two_parties]; `p_rashba_pfirst` (ein in `penalty_first`, per own words, maskana) [plain-text condition, not read: 'the payment came after the death penalty']; `p_rashba_pursuer` (yesh in `pursuer`, per own words, maskana) [where tie is one_party]; `p_rashba_silk` (yesh in `teruma_silk`, per own words, maskana) [where tie is one_party]; `p_rashba_slave` (yesh in `bound_slave`, per own words, maskana) [where tie is one_party].

Sources: Rashba on Ketubot 30b:4; Rashba on Bava Kamma 22b:3.

### Rashi, plain reading

Frame `rashi/plain`. 8 rows count, 7 clashing pairs. Features named in its rows' conditions: `timing`, `tie`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {payment}: fits if filled (1 value): `two_parties.payment` = added
- {warned}: fits if filled (8 values): `borrowed_cow.warned` = unwarned, `bound_slave.warned` = unwarned, `breakin_broke.warned` = unwarned, `breakin_later.warned` = unwarned, `harlot_fee.warned` = unwarned, `pursuer.warned` = unwarned, `seized.warned` = warned, `two_parties.warned` = unwarned

Rows: `p_rashi_blater` (yesh in `breakin_later`, per own words, maskana); `p_rashi_breakin` (yesh in `breakin_broke`, per own words, maskana); `p_rashi_cow` (yesh in `borrowed_cow`, per own words, maskana) [where timing is together]; `p_rashi_harlot` (yesh in `harlot_fee`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; before Heaven he is not quit until he pays']; `p_rashi_parties` (yesh in `two_parties`, per own words, maskana) [where tie is two_parties]; `p_rashi_pursuer` (yesh in `pursuer`, per own words, maskana) [where tie is two_parties]; `p_rashi_seized` (ein in `seized`, per own words, maskana) [where payment is seized]; `p_rashi_slave` (yesh in `bound_slave`, per own words, maskana).

Sources: Rashi on Sanhedrin 72a:5:4; Rashi on Sanhedrin 72a:3:5; Rashi on Ketubot 34b:5:4; Rashi on Bava Metzia 91a:5:1; Rashi on Sanhedrin 74a:7:1; Rashi on Sanhedrin 74a:7:2; Rashi on Bava Kamma 22b:2:4; Rashi on Bava Kamma 22b:5:1.

### Rashi, as Ketzot HaChoshen (R. Aryeh Leib Heller) reads it

Frame `rashi/ketzot_hachoshen`. 9 rows count, 8 clashing pairs. Features named in its rows' conditions: `timing`, `tie`, `payment`.
Under those features: fits if filled: `noahide_theft.payment` = added.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {payment}: fits if filled (2 values): `noahide_theft.payment` = added, `two_parties.payment` = added
- {warned}: fits if filled (9 values): `borrowed_cow.warned` = unwarned, `bound_slave.warned` = unwarned, `breakin_broke.warned` = unwarned, `breakin_later.warned` = unwarned, `harlot_fee.warned` = unwarned, `noahide_theft.warned` = unwarned, `pursuer.warned` = unwarned, `seized.warned` = warned, `two_parties.warned` = unwarned

Rows: `p_rashi_blater` (yesh in `breakin_later`, per own words, maskana); `p_rashi_breakin` (yesh in `breakin_broke`, per own words, maskana); `p_rashi_cow` (yesh in `borrowed_cow`, per own words, maskana) [where timing is together]; `p_rashi_harlot` (yesh in `harlot_fee`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; before Heaven he is not quit until he pays']; `p_rashi_noahide_ketzot` (yesh in `noahide_theft`, per Ketzot HaChoshen (R. Aryeh Leib Heller), contested); `p_rashi_parties` (yesh in `two_parties`, per own words, maskana) [where tie is two_parties]; `p_rashi_pursuer` (yesh in `pursuer`, per own words, maskana) [where tie is two_parties]; `p_rashi_seized` (ein in `seized`, per own words, maskana) [where payment is seized]; `p_rashi_slave` (yesh in `bound_slave`, per own words, maskana).

Sources: Rashi on Sanhedrin 72a:5:4; Rashi on Sanhedrin 72a:3:5; Rashi on Ketubot 34b:5:4; Rashi on Bava Metzia 91a:5:1; Ketzot HaChoshen on Shulchan Arukh, Choshen Mishpat 385:1:1; Rashi on Sanhedrin 74a:7:1; Rashi on Sanhedrin 74a:7:2; Rashi on Bava Kamma 22b:2:4; Rashi on Bava Kamma 22b:5:1.

### Rashi, as Maggid Mishneh (R. Vidal of Tolosa) reads it

Frame `rashi/maggid_mishneh`. 9 rows count, 8 clashing pairs. Features named in its rows' conditions: `timing`, `tie`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {payment}: fits if filled (1 value): `two_parties.payment` = added
- {warned}: fits if filled (9 values): `borrowed_cow.warned` = unwarned, `bound_slave.warned` = unwarned, `breakin_broke.warned` = unwarned, `breakin_later.warned` = unwarned, `harlot_fee.warned` = unwarned, `purse_later.warned` = unwarned, `pursuer.warned` = unwarned, `seized.warned` = warned, `two_parties.warned` = unwarned

Rows: `p_rashi_blater` (yesh in `breakin_later`, per own words, maskana); `p_rashi_breakin` (yesh in `breakin_broke`, per own words, maskana); `p_rashi_cow` (yesh in `borrowed_cow`, per own words, maskana) [where timing is together]; `p_rashi_harlot` (yesh in `harlot_fee`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; before Heaven he is not quit until he pays']; `p_rashi_later` (yesh in `purse_later`, per Maggid Mishneh (R. Vidal of Tolosa), maskana); `p_rashi_parties` (yesh in `two_parties`, per own words, maskana) [where tie is two_parties]; `p_rashi_pursuer` (yesh in `pursuer`, per own words, maskana) [where tie is two_parties]; `p_rashi_seized` (ein in `seized`, per own words, maskana) [where payment is seized]; `p_rashi_slave` (yesh in `bound_slave`, per own words, maskana).

Sources: Rashi on Sanhedrin 72a:5:4; Rashi on Sanhedrin 72a:3:5; Rashi on Ketubot 34b:5:4; Rashi on Bava Metzia 91a:5:1; Maggid Mishneh on Mishneh Torah, Theft 3:2:2; Rashi on Sanhedrin 74a:7:1; Rashi on Sanhedrin 74a:7:2; Rashi on Bava Kamma 22b:2:4; Rashi on Bava Kamma 22b:5:1.

### Rav, plain reading

Frame `rav/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `timing`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {timing}: fits as recorded
- {penalty}: fits as recorded
- {payment}: fits as recorded
- {warned}: fits if filled (2 values): `breakin_took.warned` = unwarned, `libation.warned` = warned

Rows: `p_rav_libation` (ein in `libation`, per the Gemara, maskana) [where timing is payment_first]; `p_rav_took` (yesh in `breakin_took`, per own words, maskana).

Sources: Gittin 52b:16; Sanhedrin 72a:5; Sanhedrin 72a:6.

### Rav, as Tosafot reads it

Frame `rav/tosafot`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `timing`.
Under those features: fits if filled: `breakin_later.timing` = payment_after.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {timing}: fits if filled (1 value): `breakin_later.timing` = payment_after *(degenerate)*
- {penalty}: fits as recorded
- {warned}: fits if filled (3 values): `breakin_later.warned` = unwarned, `breakin_took.warned` = unwarned, `libation.warned` = warned

Rows: `p_rav_blater` (yesh in `breakin_later`, per Tosafot, maskana); `p_rav_libation` (ein in `libation`, per the Gemara, maskana) [where timing is payment_first]; `p_rav_took` (yesh in `breakin_took`, per own words, maskana).

Sources: Tosafot on Sanhedrin 72a:5:1; Gittin 52b:16; Sanhedrin 72a:5; Sanhedrin 72a:6.

### Rav Papa, plain reading

Frame `rav_papa/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `timing`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {timing}: fits as recorded
- {payment}: fits as recorded *(degenerate)*
- {warned}: fits if filled (3 values): `borrowed_cow.warned` = warned, `kid_earlier.warned` = unwarned, `muzzled_ox.warned` = unwarned

Rows: `p_papa_cow` (yesh in `borrowed_cow`, per own words, maskana) [where timing is together]; `p_papa_kid` (ein in `kid_earlier`, per own words, maskana) [where timing is payment_first]; `p_papa_muzzle` (ein in `muzzled_ox`, per own words, maskana) [where timing is payment_first].

Sources: Ketubot 34b:4; Bava Metzia 91a:6.

### Rav Yosef, as Rashi reads it

Frame `rav_yosef/rashi`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `tie`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {tie}: fits as recorded
- {warned}: fits if filled (2 values): `witnesses_one.warned` = unwarned, `witnesses_two.warned` = warned
- {payment}: fits if filled (2 values): `witnesses_one.payment` = added, `witnesses_two.payment` = contract

Rows: `p_yosef_one` (yesh in `witnesses_one`, per Rashi, maskana) [where tie is one_party]; `p_yosef_two` (ein in `witnesses_two`, per own words, maskana) [where tie is two_parties].

Sources: Rashi on Sanhedrin 9b:5:2; Sanhedrin 9b:5; Sanhedrin 9b:6.

### Rava, plain reading, taking the alternative `p_rava_cow_first`

Frame `rava/plain #p_rava_cow_first`. 8 rows count, 16 clashing pairs. Features named in its rows' conditions: `penalty`, `timing`, `warned`, `tie`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {timing, payment}: fits if filled (1 value): `witnesses_two.payment` = added
- {penalty, timing, tie}: fits if filled (1 value): `pursuer.tie` = two_doers
- {warned, payment}: fits if filled (3 values): `borrowed_cow.warned` = warned, `pursuer.warned` = unwarned, `witnesses_two.payment` = added
- {penalty, warned}: fits if filled (6 values): `borrowed_cow.warned` = warned, `breakin_took.warned` = warned, `fig_sale.warned` = unwarned, `harlot_fee.warned` = unwarned, `pursuer.warned` = unwarned, `witnesses_two.warned` = warned

Rows: `p_rava_cow_first` (ein in `borrowed_cow`, per the Gemara, contested) [where timing is payment_first]; `p_rava_error` (yesh in `death_unwarned`, per own words, maskana) [where penalty is court_death]; `p_rava_fig` (yesh in `fig_sale`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; the sale itself stands']; `p_rava_harlot` (yesh in `harlot_fee`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; if he gives it, it is a true fee and not a gift']; `p_rava_pursuer` (yesh in `pursuer`, per own words, maskana); `p_rava_took` (ein in `breakin_took`, per own words, maskana) [where payment is thing]; `p_rava_two` (ein in `witnesses_two`, per own words, maskana) [where tie is two_parties]; `p_rava_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes, warned is unwarned].

Sources: Ketubot 34b:7; Rashi on Ketubot 34b:7:1; Rashi on Ketubot 34b:7:3; Ketubot 35a:2; Bava Kamma 70b:18; Bava Kamma 70b:17; Sanhedrin 74a:7; Sanhedrin 72a:5; Sanhedrin 10a:3; Ketubot 33a:4.

### Rava, plain reading, taking the alternative `p_rava_cow_second`

Frame `rava/plain #p_rava_cow_second`. 8 rows count, 15 clashing pairs. Features named in its rows' conditions: `penalty`, `timing`, `warned`, `tie`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {payment}: fits if filled (1 value): `witnesses_two.payment` = added
- {penalty, tie}: fits if filled (1 value): `pursuer.tie` = two_doers
- {penalty, warned}: fits if filled (6 values): `borrowed_cow.warned` = unwarned, `breakin_took.warned` = warned, `fig_sale.warned` = unwarned, `harlot_fee.warned` = unwarned, `pursuer.warned` = unwarned, `witnesses_two.warned` = warned

Rows: `p_rava_cow_second` (yesh in `borrowed_cow`, per the Gemara, contested) [where timing is together]; `p_rava_error` (yesh in `death_unwarned`, per own words, maskana) [where penalty is court_death]; `p_rava_fig` (yesh in `fig_sale`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; the sale itself stands']; `p_rava_harlot` (yesh in `harlot_fee`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; if he gives it, it is a true fee and not a gift']; `p_rava_pursuer` (yesh in `pursuer`, per own words, maskana); `p_rava_took` (ein in `breakin_took`, per own words, maskana) [where payment is thing]; `p_rava_two` (ein in `witnesses_two`, per own words, maskana) [where tie is two_parties]; `p_rava_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes, warned is unwarned].

Sources: Ketubot 34b:7; Rashi on Ketubot 34b:7:6; Ketubot 35a:2; Bava Kamma 70b:18; Bava Kamma 70b:17; Sanhedrin 74a:7; Sanhedrin 72a:5; Sanhedrin 10a:3; Ketubot 33a:4.

### Rava, as Ba'al HaMaor (R. Zerachya HaLevi) reads it, taking the alternative `p_rava_cow_first`

Frame `rava/baal_hamaor #p_rava_cow_first`. 7 rows count, 12 clashing pairs. Features named in its rows' conditions: `penalty`, `timing`, `warned`, `tie`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {penalty, timing, tie}: fits as recorded
- {penalty, warned}: fits if filled (4 values): `borrowed_cow.warned` = warned, `fig_sale.warned` = unwarned, `harlot_fee.warned` = unwarned, `witnesses_two.warned` = warned
- {timing, payment}: fits if filled (1 value): `witnesses_two.payment` = added
- {warned, payment}: fits if filled (3 values): `borrowed_cow.warned` = warned, `pursuer.warned` = unwarned, `witnesses_two.payment` = added

Rows: `p_rava_cow_first` (ein in `borrowed_cow`, per the Gemara, contested) [where timing is payment_first]; `p_rava_error` (yesh in `death_unwarned`, per own words, maskana) [where penalty is court_death]; `p_rava_fig` (yesh in `fig_sale`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; the sale itself stands']; `p_rava_harlot` (yesh in `harlot_fee`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; if he gives it, it is a true fee and not a gift']; `p_rava_pursuer` (yesh in `pursuer`, per own words, maskana); `p_rava_two` (ein in `witnesses_two`, per own words, maskana) [where tie is two_parties]; `p_rava_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes, warned is unwarned].

Sources: Ketubot 34b:7; Rashi on Ketubot 34b:7:1; Rashi on Ketubot 34b:7:3; Ketubot 35a:2; Bava Kamma 70b:18; Bava Kamma 70b:17; Sanhedrin 74a:7; Sanhedrin 10a:3; Ketubot 33a:4.

### Rava, as Ba'al HaMaor (R. Zerachya HaLevi) reads it, taking the alternative `p_rava_cow_second`

Frame `rava/baal_hamaor #p_rava_cow_second`. 7 rows count, 10 clashing pairs. Features named in its rows' conditions: `penalty`, `timing`, `warned`, `tie`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {penalty, tie}: fits as recorded
- {penalty, warned}: fits if filled (4 values): `borrowed_cow.warned` = unwarned, `fig_sale.warned` = unwarned, `harlot_fee.warned` = unwarned, `witnesses_two.warned` = warned
- {payment}: fits if filled (1 value): `witnesses_two.payment` = added

Rows: `p_rava_cow_second` (yesh in `borrowed_cow`, per the Gemara, contested) [where timing is together]; `p_rava_error` (yesh in `death_unwarned`, per own words, maskana) [where penalty is court_death]; `p_rava_fig` (yesh in `fig_sale`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; the sale itself stands']; `p_rava_harlot` (yesh in `harlot_fee`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; if he gives it, it is a true fee and not a gift']; `p_rava_pursuer` (yesh in `pursuer`, per own words, maskana); `p_rava_two` (ein in `witnesses_two`, per own words, maskana) [where tie is two_parties]; `p_rava_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes, warned is unwarned].

Sources: Ketubot 34b:7; Rashi on Ketubot 34b:7:6; Ketubot 35a:2; Bava Kamma 70b:18; Bava Kamma 70b:17; Sanhedrin 74a:7; Sanhedrin 10a:3; Ketubot 33a:4.

### Rava, as Rashi reads it, taking the alternative `p_rava_cow_first`

Frame `rava/rashi #p_rava_cow_first`. 8 rows count, 16 clashing pairs. Features named in its rows' conditions: `penalty`, `timing`, `warned`, `tie`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {timing, payment}: fits if filled (1 value): `witnesses_two.payment` = added
- {penalty, timing, tie}: fits if filled (1 value): `pursuer.tie` = two_doers
- {warned, payment}: fits if filled (3 values): `borrowed_cow.warned` = warned, `pursuer.warned` = unwarned, `witnesses_two.payment` = added
- {penalty, warned}: fits if filled (6 values): `borrowed_cow.warned` = warned, `breakin_took.warned` = warned, `fig_sale.warned` = unwarned, `harlot_fee.warned` = unwarned, `pursuer.warned` = unwarned, `witnesses_two.warned` = warned

Rows: `p_rava_cow_first` (ein in `borrowed_cow`, per the Gemara, contested) [where timing is payment_first]; `p_rava_error` (yesh in `death_unwarned`, per own words, maskana) [where penalty is court_death]; `p_rava_fig` (yesh in `fig_sale`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; the sale itself stands']; `p_rava_harlot` (yesh in `harlot_fee`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; if he gives it, it is a true fee and not a gift']; `p_rava_pursuer` (yesh in `pursuer`, per own words, maskana); `p_rava_took` (ein in `breakin_took`, per own words, maskana) [where payment is thing]; `p_rava_two` (ein in `witnesses_two`, per own words, maskana) [where tie is two_parties]; `p_rava_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes, warned is unwarned].

Sources: Ketubot 34b:7; Rashi on Ketubot 34b:7:1; Rashi on Ketubot 34b:7:3; Ketubot 35a:2; Bava Kamma 70b:18; Bava Kamma 70b:17; Sanhedrin 74a:7; Sanhedrin 72a:5; Sanhedrin 10a:3; Ketubot 33a:4.

### Rava, as Rashi reads it, taking the alternative `p_rava_cow_second`

Frame `rava/rashi #p_rava_cow_second`. 8 rows count, 15 clashing pairs. Features named in its rows' conditions: `penalty`, `timing`, `warned`, `tie`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {payment}: fits if filled (1 value): `witnesses_two.payment` = added
- {penalty, tie}: fits if filled (1 value): `pursuer.tie` = two_doers
- {penalty, warned}: fits if filled (6 values): `borrowed_cow.warned` = unwarned, `breakin_took.warned` = warned, `fig_sale.warned` = unwarned, `harlot_fee.warned` = unwarned, `pursuer.warned` = unwarned, `witnesses_two.warned` = warned

Rows: `p_rava_cow_second` (yesh in `borrowed_cow`, per the Gemara, contested) [where timing is together]; `p_rava_error` (yesh in `death_unwarned`, per own words, maskana) [where penalty is court_death]; `p_rava_fig` (yesh in `fig_sale`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; the sale itself stands']; `p_rava_harlot` (yesh in `harlot_fee`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; if he gives it, it is a true fee and not a gift']; `p_rava_pursuer` (yesh in `pursuer`, per own words, maskana); `p_rava_took` (ein in `breakin_took`, per own words, maskana) [where payment is thing]; `p_rava_two` (ein in `witnesses_two`, per own words, maskana) [where tie is two_parties]; `p_rava_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes, warned is unwarned].

Sources: Ketubot 34b:7; Rashi on Ketubot 34b:7:6; Ketubot 35a:2; Bava Kamma 70b:18; Bava Kamma 70b:17; Sanhedrin 74a:7; Sanhedrin 72a:5; Sanhedrin 10a:3; Ketubot 33a:4.

### Rava, as Rav Yaakov of Nehar Pekod reads it, taking the alternative `p_rava_cow_first`

Frame `rava/rav_yaakov_nehar_pekod #p_rava_cow_first`. 9 rows count, 20 clashing pairs. Features named in its rows' conditions: `penalty`, `timing`, `warned`, `tie`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {timing, payment}: fits if filled (1 value): `witnesses_two.payment` = added
- {penalty, timing, tie}: fits if filled (1 value): `pursuer.tie` = two_doers
- {warned, payment}: fits if filled (3 values): `borrowed_cow.warned` = warned, `pursuer.warned` = unwarned, `witnesses_two.payment` = added
- {penalty, warned}: fits if filled (6 values): `borrowed_cow.warned` = warned, `breakin_took.warned` = warned, `fig_sale.warned` = unwarned, `harlot_fee.warned` = unwarned, `pursuer.warned` = unwarned, `witnesses_two.warned` = warned

Rows: `p_rava_cow_first` (ein in `borrowed_cow`, per the Gemara, contested) [where timing is payment_first]; `p_rava_error` (yesh in `death_unwarned`, per own words, maskana) [where penalty is court_death]; `p_rava_fig` (yesh in `fig_sale`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; the sale itself stands']; `p_rava_harlot` (yesh in `harlot_fee`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; if he gives it, it is a true fee and not a gift']; `p_rava_pursuer` (yesh in `pursuer`, per own words, maskana); `p_rava_took` (ein in `breakin_took`, per own words, maskana) [where payment is thing]; `p_rava_two` (ein in `witnesses_two`, per own words, maskana) [where tie is two_parties]; `p_rava_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes, warned is unwarned]; `p_rava_wound` (ein in `wounder_yk`, per Rav Yaakov of Nehar Pekod, contested) [plain-text condition, not read: 'for wounding: he was warned, and still the verse makes him pay'].

Sources: Ketubot 34b:7; Rashi on Ketubot 34b:7:1; Rashi on Ketubot 34b:7:3; Ketubot 35a:2; Bava Kamma 70b:18; Bava Kamma 70b:17; Sanhedrin 74a:7; Sanhedrin 72a:5; Sanhedrin 10a:3; Ketubot 33a:4; Ketubot 33b:4; Ketubot 33b:3.

### Rava, as Rav Yaakov of Nehar Pekod reads it, taking the alternative `p_rava_cow_second`

Frame `rava/rav_yaakov_nehar_pekod #p_rava_cow_second`. 9 rows count, 20 clashing pairs. Features named in its rows' conditions: `penalty`, `timing`, `warned`, `tie`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {payment}: fits if filled (1 value): `witnesses_two.payment` = added
- {penalty, tie}: fits if filled (1 value): `pursuer.tie` = two_doers
- {penalty, warned}: fits if filled (6 values): `borrowed_cow.warned` = unwarned, `breakin_took.warned` = warned, `fig_sale.warned` = unwarned, `harlot_fee.warned` = unwarned, `pursuer.warned` = unwarned, `witnesses_two.warned` = warned

Rows: `p_rava_cow_second` (yesh in `borrowed_cow`, per the Gemara, contested) [where timing is together]; `p_rava_error` (yesh in `death_unwarned`, per own words, maskana) [where penalty is court_death]; `p_rava_fig` (yesh in `fig_sale`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; the sale itself stands']; `p_rava_harlot` (yesh in `harlot_fee`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; if he gives it, it is a true fee and not a gift']; `p_rava_pursuer` (yesh in `pursuer`, per own words, maskana); `p_rava_took` (ein in `breakin_took`, per own words, maskana) [where payment is thing]; `p_rava_two` (ein in `witnesses_two`, per own words, maskana) [where tie is two_parties]; `p_rava_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes, warned is unwarned]; `p_rava_wound` (ein in `wounder_yk`, per Rav Yaakov of Nehar Pekod, contested) [plain-text condition, not read: 'for wounding: he was warned, and still the verse makes him pay'].

Sources: Ketubot 34b:7; Rashi on Ketubot 34b:7:6; Ketubot 35a:2; Bava Kamma 70b:18; Bava Kamma 70b:17; Sanhedrin 74a:7; Sanhedrin 72a:5; Sanhedrin 10a:3; Ketubot 33a:4; Ketubot 33b:4; Ketubot 33b:3.

### Rava, as Tosafot reads it, taking the alternative `p_rava_cow_first`

Frame `rava/tosafot #p_rava_cow_first`. 9 rows count, 20 clashing pairs. Features named in its rows' conditions: `penalty`, `timing`, `warned`, `tie`, `payment`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_rava_cow_first` (ein in `borrowed_cow`, per the Gemara, contested) [where timing is payment_first]; `p_rava_error` (yesh in `death_unwarned`, per own words, maskana) [where penalty is court_death]; `p_rava_fig` (yesh in `fig_sale`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; the sale itself stands']; `p_rava_harlot` (yesh in `harlot_fee`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; if he gives it, it is a true fee and not a gift']; `p_rava_pursuer` (yesh in `pursuer`, per own words, maskana); `p_rava_rams` (yesh in `breakin_took`, per Tosafot, contested) [plain-text condition, not read: 'in his own case, 'since it came out of Rav's mouth'']; `p_rava_took` (ein in `breakin_took`, per own words, maskana) [where payment is thing]; `p_rava_two` (ein in `witnesses_two`, per own words, maskana) [where tie is two_parties]; `p_rava_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes, warned is unwarned].

Sources: Ketubot 34b:7; Rashi on Ketubot 34b:7:1; Rashi on Ketubot 34b:7:3; Ketubot 35a:2; Bava Kamma 70b:18; Bava Kamma 70b:17; Sanhedrin 74a:7; Sanhedrin 72a:14; Tosafot on Bava Kamma 70b:17:2; Sanhedrin 72a:5; Sanhedrin 10a:3; Ketubot 33a:4.

### Rava, as Tosafot reads it, taking the alternative `p_rava_cow_second`

Frame `rava/tosafot #p_rava_cow_second`. 9 rows count, 18 clashing pairs. Features named in its rows' conditions: `penalty`, `timing`, `warned`, `tie`, `payment`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_rava_cow_second` (yesh in `borrowed_cow`, per the Gemara, contested) [where timing is together]; `p_rava_error` (yesh in `death_unwarned`, per own words, maskana) [where penalty is court_death]; `p_rava_fig` (yesh in `fig_sale`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; the sale itself stands']; `p_rava_harlot` (yesh in `harlot_fee`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; if he gives it, it is a true fee and not a gift']; `p_rava_pursuer` (yesh in `pursuer`, per own words, maskana); `p_rava_rams` (yesh in `breakin_took`, per Tosafot, contested) [plain-text condition, not read: 'in his own case, 'since it came out of Rav's mouth'']; `p_rava_took` (ein in `breakin_took`, per own words, maskana) [where payment is thing]; `p_rava_two` (ein in `witnesses_two`, per own words, maskana) [where tie is two_parties]; `p_rava_witnesses` (ein in `witnesses_debt`, per own words, maskana) [where penalty is lashes, warned is unwarned].

Sources: Ketubot 34b:7; Rashi on Ketubot 34b:7:6; Ketubot 35a:2; Bava Kamma 70b:18; Bava Kamma 70b:17; Sanhedrin 74a:7; Sanhedrin 72a:14; Tosafot on Bava Kamma 70b:17:2; Sanhedrin 72a:5; Sanhedrin 10a:3; Ketubot 33a:4.

### Riva (R. Yitzchak b. Asher), as Tosafot reads it

Frame `riva/tosafot`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `tie`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {tie}: fits as recorded
- {penalty}: fits as recorded
- {payment}: fits if filled (1 value): `two_parties.payment` = added
- {warned}: fits if filled (2 values): `pursuer.warned` = warned, `two_parties.warned` = unwarned

Rows: `p_riva_parties` (ein in `two_parties`, per Tosafot, maskana) [where tie is two_parties]; `p_riva_pursuer` (yesh in `pursuer`, per Tosafot, maskana) [where tie is one_party].

Sources: Tosafot on Ketubot 30b:6:1.

### Rosh (R. Asher b. Yechiel), plain reading

Frame `rosh/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `timing`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {timing}: fits as recorded
- {penalty}: fits as recorded
- {payment}: fits as recorded
- {tie}: fits if filled (1 value): `muzzled_ox.tie` = two_doers
- {warned}: fits if filled (2 values): `fig_sale.warned` = unwarned, `muzzled_ox.warned` = warned

Rows: `p_rosh_fig` (yesh in `fig_sale`, per own words, maskana); `p_rosh_muzzle` (ein in `muzzled_ox`, per own words, maskana) [where timing is payment_first].

Sources: Rosh on Bava Kamma 7:6:1; Rosh on Bava Metzia 7:8:1.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 9 rows count, 20 clashing pairs. Features named in its rows' conditions: `penalty`, `timing`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {penalty, timing}: fits as recorded
- {timing, tie}: fits if filled (2 values): `pursuer.tie` = one_party, `wounder_yk.tie` = two_doers
- {warned}: fits if filled (8 values): `libation.warned` = warned, `muzzled_ox.warned` = warned, `purse_dragged.warned` = unwarned, `purse_lifted.warned` = warned, `pursuer.warned` = unwarned, `stolen_fat.warned` = warned, `wounder_shabbat.warned` = unwarned, `wounder_yk.warned` = warned

Rows: `p_sa_dragged` (yesh in `purse_dragged`, per own words, maskana) [where timing is together, payment is value]; `p_sa_error` (yesh in `death_unwarned`, per own words, maskana) [where penalty is court_death]; `p_sa_fat` (ein in `stolen_fat`, per own words, maskana) *(model-inferred)* [where timing is payment_first]; `p_sa_libation` (ein in `libation`, per own words, maskana) [where timing is payment_first]; `p_sa_lifted` (ein in `purse_lifted`, per own words, maskana) [where timing is payment_first]; `p_sa_muzzle` (ein in `muzzled_ox`, per own words, maskana) [where timing is payment_first]; `p_sa_pursuer` (yesh in `pursuer`, per own words, maskana); `p_sa_wound` (ein in `wounder_yk`, per own words, maskana) [where penalty is karet/lashes]; `p_sa_wound_parent` (yesh in `wounder_shabbat`, per own words, maskana) [where penalty is court_death].

Sources: Shulchan Arukh, Choshen Mishpat 351:1; Shulchan Arukh, Choshen Mishpat 424:2; Shulchan Arukh, Choshen Mishpat 424:1; Shulchan Arukh, Choshen Mishpat 423:4; Shulchan Arukh, Choshen Mishpat 350:1; Shulchan Arukh, Choshen Mishpat 385:2; Shulchan Arukh, Choshen Mishpat 338:4; Shulchan Arukh, Choshen Mishpat 380:3.

### Tosafot, plain reading

Frame `tosafot/plain`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `tie`, `payment`.
Under those features: fits if filled: `noahide_theft.payment` = added.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {payment}: fits if filled (1 value): `noahide_theft.payment` = added *(degenerate)*
- {warned}: fits if filled (4 values): `breakin_took.warned` = warned, `harlot_fee.warned` = unwarned, `noahide_theft.warned` = warned, `teruma_silk.warned` = unwarned

Rows: `p_tosafot_harlot` (yesh in `harlot_fee`, per own words, maskana) [plain-text condition, not read: 'the court does not make him pay; before Heaven he owes it']; `p_tosafot_noahide` (ein in `noahide_theft`, per own words, maskana) [plain-text condition, not read: 'this rule is not said of a Noahide']; `p_tosafot_silk` (yesh in `teruma_silk`, per own words, maskana) [where tie is one_party]; `p_tosafot_took` (ein in `breakin_took`, per own words, maskana) [where payment is thing].

Sources: Tosafot on Bava Kamma 70b:17:2; Tosafot on Eruvin 62a:10:1; Tosafot on Ketubot 30b:6:1.

### Tur (R. Yaakov b. Asher), plain reading

Frame `tur/plain`. 12 rows count, 32 clashing pairs. Features named in its rows' conditions: `penalty`, `timing`, `warned`, `payment`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {timing, payment}: fits as recorded
- {warned, payment}: fits if filled (4 values): `borrowed_cow.warned` = unwarned, `breakin_later.warned` = warned, `purse_dragged.warned` = unwarned, `purse_lifted.warned` = warned
- {penalty, warned}: fits if filled (10 values): `borrowed_cow.warned` = unwarned, `breakin_later.warned` = unwarned, `breakin_took.warned` = unwarned, `fig_sale.warned` = unwarned, `kid_breakin.warned` = warned, `kid_earlier.warned` = unwarned, `purse_dragged.warned` = unwarned, `purse_lifted.warned` = warned, `shabbat_slaughter.warned` = unwarned, `wounder_yk.warned` = unwarned
- {penalty, timing, tie}: fits if filled (3 values): `kid_breakin.timing` = payment_first, `wounder_yk.tie` = one_party, `yk_slaughter.tie` = two_doers
- {warned, tie}: fits if filled (11 values): `borrowed_cow.warned` = unwarned, `breakin_later.warned` = warned, `breakin_took.warned` = warned, `fig_sale.warned` = unwarned, `kid_breakin.warned` = unwarned, `kid_earlier.warned` = unwarned, `purse_dragged.warned` = unwarned, `purse_lifted.warned` = warned, `shabbat_slaughter.warned` = unwarned, `wounder_yk.tie` = two_parties, `yk_slaughter.tie` = two_doers

Rows: `p_tur_blater` (ein in `breakin_later`, per own words, maskana) [where timing is payment_after]; `p_tur_cow` (yesh in `borrowed_cow`, per own words, maskana) [where timing is together]; `p_tur_dragged` (yesh in `purse_dragged`, per own words, maskana) [where timing is together]; `p_tur_error` (yesh in `death_unwarned`, per own words, maskana) [where penalty is court_death]; `p_tur_fig` (yesh in `fig_sale`, per own words, maskana) [where timing is together]; `p_tur_kbreak` (yesh in `kid_breakin`, per own words, maskana) [plain-text condition, not read: 'because he may be killed at the hour of the break-in']; `p_tur_kid` (yesh in `kid_earlier`, per own words, maskana) [where timing is together]; `p_tur_lifted` (ein in `purse_lifted`, per own words, maskana) [where timing is payment_first]; `p_tur_slaughter` (yesh in `shabbat_slaughter`, per own words, maskana); `p_tur_took` (ein in `breakin_took`, per own words, maskana) [where payment is thing]; `p_tur_wound` (ein in `wounder_yk`, per own words, maskana) [where penalty is lashes, payment is added]; `p_tur_yks` (yesh in `yk_slaughter`, per own words, maskana) [where warned is warned].

Sources: Tur, Choshen Mishpat 351:2; Tur, Choshen Mishpat 350:16; Tur, Choshen Mishpat 351:1; Tur, Choshen Mishpat 424:3; Tur, Choshen Mishpat 350:17.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `witnesses_two.payment` | added | 6 | `rava/plain #p_rava_cow_first`, `rava/plain #p_rava_cow_second`, `rava/rashi #p_rava_cow_first`, `rava/rashi #p_rava_cow_second`, `rava/rav_yaakov_nehar_pekod #p_rava_cow_first`, `rava/rav_yaakov_nehar_pekod #p_rava_cow_second` |
| `two_parties.payment` | added | 3 | `rashi/plain`, `rashi/ketzot_hachoshen`, `rashi/maggid_mishneh` |
| `agent_slaughter.warned` | warned | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `arrow_silk.warned` | unwarned | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `borrowed_cow.warned` | unwarned | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `bound_slave.warned` | unwarned | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `death_rule.warned` | unwarned | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `fig_sale.warned` | unwarned | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `libation.warned` | warned | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `muzzled_ox.warned` | unwarned | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `noahide_theft.payment` | added | 2 | `rashi/ketzot_hachoshen`, `tosafot/plain` |
| `penalty_first.warned` | warned | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `purse_dragged.warned` | unwarned | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `purse_lifted.warned` | warned | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `shabbat_slaughter.warned` | unwarned | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `stack_shabbat.warned` | unwarned | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `teruma_chametz.warned` | warned | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `witnesses_debt.warned` | unwarned | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `witnesses_two.warned` | warned | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `wounder_shabbat.warned` | unwarned | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `wounder_yk.warned` | unwarned | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `yk_slaughter.warned` | warned | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `breakin_broke.warned` | unwarned | 1 | `rambam/plain` |
| `breakin_broke.warned` | warned | 1 | `rambam/maggid_mishneh` |
| `breakin_later.timing` | payment_after | 1 | `rav/tosafot` |
| `breakin_leaving.warned` | unwarned | 1 | `rambam/maggid_mishneh` |
| `breakin_leaving.warned` | warned | 1 | `rambam/plain` |
| `breakin_took.warned` | unwarned | 1 | `rambam/maggid_mishneh` |
| `purse_later.warned` | unwarned | 1 | `rambam/maggid_mishneh` |
| `pursuer.warned` | unwarned | 1 | `rambam/plain` |
| `pursuer.warned` | warned | 1 | `rambam/maggid_mishneh` |
| `two_parties.payment` | contract | 1 | `rabbeinu_tam/tosafot` |
| `two_parties.payment` | seized | 1 | `meiri/plain` |
| `witnesses_one.payment` | contract | 1 | `rabbeinu_tam/tosafot` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_yochanan_error_dimi` (ein in `death_unwarned`, per Rav Dimi, rejected) [where warned is unwarned] in `r_yochanan/rav_dimi` (tested on the features that reading names: `penalty`, `warned`, `payment`): fits with the other rows of that reading. Sources: Ketubot 34b:9.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'as Rashi says, the payee may keep it; but not where the graver penalty is carried out': `p_ketzot_seized`.
- 'because he may be killed at the hour of the break-in': `p_tur_kbreak`.
- 'every step counts as a stop, so the theft is complete before the carrying out': `p_azzai_lifted`.
- 'everywhere except for false witnesses': `p_rt_parties`.
- 'for eating teruma in error, where the payment is itself an atonement': `p_ri_teruma`.
- 'for stolen fat and stolen teruma that he then eats; the baraita gives no reason of timing': `p_chachamim_fat_yer`.
- 'for wounding: he was warned, and still the verse makes him pay': `p_rava_wound`.
- 'he bought them with his blood when he took them, so nothing new falls due when he breaks them': `p_hamaor_blater`.
- 'he is lashed and he pays': `p_mishna_sister_rl`, `p_mishna_yks_stam`, `p_baraita_muzzle_abaye`.
- 'he was already sentenced when he did the damage': `p_tanna_pfirst`.
- 'if he lost it afterwards, and not on the spot': `p_rema_later`.
- 'in his own case, 'since it came out of Rav's mouth'': `p_rava_rams`.
- 'karet is not death by the court': `p_mishna_sister_karet`.
- 'the court does not make him pay; before Heaven he is not quit until he pays': `p_rashi_harlot`.
- 'the court does not make him pay; before Heaven he owes it': `p_tosafot_harlot`.
- 'the court does not make him pay; he owes it before Heaven': `p_baraita_muzzle_rava`.
- 'the court does not make him pay; if he gives it, it is a true fee': `p_meiri_harlot`.
- 'the court does not make him pay; if he gives it, it is a true fee and not a gift': `p_rava_harlot`.
- 'the court does not make him pay; the sale itself stands': `p_rava_fig`.
- 'the court takes nothing by force; it tells him that he is not quit of the sin until he pays': `p_raavad_harlot`.
- 'the money is paid and he is not lashed': `p_mishna_sister_ulla`, `p_natan_sister`.
- 'the payment came after the death penalty': `p_rashba_pfirst`.
- 'the penalty is karet, which does not exempt': `p_mishna_shevuot_stack`.
- 'this rule is not said of a Noahide': `p_tosafot_noahide`.
- 'where a friend pours teruma drink into his mouth, so that the debt comes only with the swallowing': `p_nechunya_teruma_papa`.
- 'where he could have been stopped by wounding a limb, and no one may kill him': `p_mishna_rescue_abaye`.
- 'where he could have been stopped by wounding a limb, so no one might kill him': `p_gemara_woman`.
- 'where she lets him, and no one may kill him': `p_mishna_rescue_rava`.
- 'where she was seduced, and no one may kill him': `p_mishna_rescue_papa`.
- 'where the court would put him to death ('their death is by the court')': `p_mishna_daughter`.
- 'where the graver penalty is carried out: he owes nothing at all, and what was seized is taken back': `p_maharshal_seized_ketzot`.
- 'where the graver penalty is not carried out: an act in error, an act with no warning, or in our time; there the payee may keep it': `p_maharshal_seized`.
- 'where the river was far from the owner's ground; he is exempt only if it was near and he threw the purse in as soon as he took it out, so that it never stood in his hands': `p_ramah_later`.
- 'where the thief told him to slaughter on Shabbat': `p_mlm_agent`.
- `l_contradicts_rava_rams__rava_took` (no feature parts it). Recorded answer: It was piety, in honor of Rav, and the law is not learned from it. The Meiri says the same (Sanhedrin 72a:3). The Ba'al HaMaor's text has coins and not rams.
