# Logic check for גרמא וגרמי (`grama`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `question`, what the ruling answers (pay: must he pay by human law? (בדיני אדם); heaven: is he liable by the law of Heaven? (בדיני שמים); forbidden: is it forbidden, so that he must stop or keep away? (גרמא בניזקין אסור); din: is garmi law, and not a fine or a rabbinic rule? (דינא או קנסא)), `deed`, how the harm is done (by_hand: with his own hands (בידים); himself: he himself does it, but indirectly: by a word, by showing, by leaving things be, or without touching what is lost (עושה הוא עצמו היזק); through: something else finishes it: a person, an animal, the wind, the sun, a fall (ממילא)), `loss`, what is lost (thing: the property itself, ruined, forbidden or taken; claim: a debt or a lien, not property in itself (אין גופו ממון); worth: its value or use, while the thing is still there (כדקיימא קיימא)), `intent`, his intent (meant: he meant it, or did it of his own accord (מתכוון, מעצמו); unmeant: he erred, or did not mean harm (לא נתכוון להזיק); forced: he was forced (אנסוהו)), `sure`, was the harm sure to follow (sure: sure to come (ברי היזקא); unsure: only sometimes or unlikely (רוח שאינה מצויה, לא עבידא דאכלה)).
Rows the text only raises (certainty: possible), left out of every reading: `p_rif_lien`, `p_mareimar_chaff_pay`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

- **Raavad (R. Avraham b. David), as Maggid Mishneh (R. Vidal of Tolosa) reads it**: `p_raavad_stood` (yesh) against `p_raavad_stood_comm` (ein). Rows: `p_raavad_stood` (yesh in `stood_before_animal`, per Maggid Mishneh (R. Vidal of Tolosa), contested); `p_raavad_stood_comm` (ein in `stood_before_animal`, per Maggid Mishneh (R. Vidal of Tolosa), contested). Sources: Maggid Mishneh on Mishneh Torah, Damages to Property 4:3:2.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_nachman_kashya`** (Rav Nachman; raised by Tosafot; outcome answered): `p_nachman_forgave` (ein in `forgave_sold_debt`, per Tosafot, hava_amina) vs `p_nachman_informer` (yesh in `informer`, per own words, maskana). One end is dropped in the map (`p_nachman_forgave`). Put back into its reading, `p_nachman_forgave` fits with the other rows of that reading (the reading names no feature, so tested on the whole schema). Features: recorded case values part the two ends on `loss`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_nachman_forgave`, {loss} fits as recorded. In the whole reading of `p_nachman_informer`, {loss} fits as recorded. Recorded answer: She is liable, but only for the price she was paid, so she still gains. Others answer that she was a minor. Sources: Tosafot on Ketubot 86a:1:1; Ketubot 86a:1; Bava Kamma 116b:21; Bava Kamma 116b:22.
- **`l_raavad_kashya`** (Raavad (R. Avraham b. David); raised by Maggid Mishneh (R. Vidal of Tolosa); outcome open): `p_raavad_stood` (yesh in `stood_before_animal`, per Maggid Mishneh (R. Vidal of Tolosa), contested) vs `p_raavad_stood_comm` (ein in `stood_before_animal`, per Maggid Mishneh (R. Vidal of Tolosa), contested). The map records it as left standing (teyuvta, open or teiku). Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: He does not explain the gloss: 'ולא ידעתי מהו'. Sources: Maggid Mishneh on Mishneh Torah, Damages to Property 4:3:2.
- **`l_rambam_fan_kashya`** (Rambam (Mishneh Torah); raised by Maggid Mishneh (R. Vidal of Tolosa); outcome answered): `p_rambam_fan` (yesh in `fanned_with_wind`, per own words, maskana) vs `p_rambam_chaff_pay` (ein in `chaff_pays`, per own words, maskana) [where question is pay, deed is through, intent is unmeant]. The map records an answer. Features: recorded case values part the two ends on `intent`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rambam_fan`, {intent} does not fit. In the whole reading of `p_rambam_chaff_pay`, {intent} does not fit. Recorded answer: The Maggid Mishneh leaves it open ('וצל"ע'). The answer is the Beit Yosef's, as the Shach reports it: chaff is not carried by the harmer's own force. The Shach calls that forced ('דוחק'), since the chaff flies when he strikes, and gives his own: a man wants the fire to go where the wind takes it, but means the chaff to fall and not to fly off. He adds that the Beit Yosef may have meant this. Sources: Maggid Mishneh on Mishneh Torah, Damages to Property 14:7:5; Mishneh Torah, Damages to Property 14:7; Mishneh Torah, Neighbors 11:2; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 418:4:1.
- **`l_rambam_judge_kashya`** (Rambam (Mishneh Torah); raised by Kesef Mishneh (R. Yosef Karo); outcome answered): `p_rambam_no_mandate` (yesh in `judge_no_mandate`, per own words, maskana) vs `p_rambam_judge` (ein in `judge_error`, per own words, maskana). A reader's own row replaces one end (`p_rambam_no_mandate_km`). Features: the recorded values do not part the ends. The smallest fill found that would: `judge_error.loss` = thing, `judge_no_mandate.loss` = claim (not recorded; other unrecorded values may also part them). Recorded answer: The exemption for a plain error is learned from R. Tarfon's cow and goes no further; for an error of judgment the litigant should not lose, and the reason is not garmi. Sources: Kessef Mishneh on Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 6:3:3; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 6:3; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 6:1.

## 3. Readings with clashing rows

20 readings with rows whose stances clash; 51 hold one stance throughout (or have one row).

### Anonymous baraita: poison set before an animal (Bava Kamma 47b), plain reading

Frame `baraita_bk_47b/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {deed}: fits if filled (1 value): `law_of_heaven.deed` = by_hand
- {loss}: fits if filled (1 value): `law_of_heaven.loss` = claim
- {sure}: fits if filled (1 value): `law_of_heaven.sure` = sure
- {intent}: fits if filled (2 values): `law_of_heaven.intent` = forced, `poison.intent` = meant

Rows: `p_baraita_heaven` (yesh in `law_of_heaven`, per the Gemara, maskana) [where question is heaven]; `p_baraita_poison` (ein in `poison`, per own words, maskana) [where question is pay].

Sources: Bava Kamma 47b:9; Bava Kamma 47b:10.

### Maharshal (Yam Shel Shlomo), as Shach (R. Shabtai HaKohen) reads it

Frame `maharshal/siftei_kohen`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `question`, `intent`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {intent}: fits if filled (3 values): `coin_into_sea.intent` = forced, `law_or_fine.intent` = meant, `worth_spoiled.intent` = forced
- {deed}: fits if filled (1 value): `law_or_fine.deed` = by_hand
- {loss}: fits if filled (1 value): `law_or_fine.loss` = thing
- {sure}: fits if filled (3 values): `coin_into_sea.sure` = sure, `law_or_fine.sure` = unsure, `worth_spoiled.sure` = sure

Rows: `p_maharshal_burned_forced` (ein in `burned_forced`, per Shach (R. Shabtai HaKohen), maskana) [where intent is forced]; `p_maharshal_law` (yesh in `law_or_fine`, per Shach (R. Shabtai HaKohen), maskana) [where question is din]; `p_maharshal_sea` (ein in `coin_into_sea`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'by the Shach, only if he did not lift it, pushed it into the open sea, and the water is clear']; `p_maharshal_spoiled` (ein in `worth_spoiled`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'by the Shach, only if he took nothing off the coin and did not lift it'].

Sources: Siftei Kohen on Shulchan Arukh, Choshen Mishpat 386:6:1; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 386:1:3; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 386:7:1.

### Mar bar Rav Ashi, as Tosafot reads it

Frame `mar_bar_rav_ashi/tosafot`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {loss}: fits if filled (2 values): `chaff_distance.loss` = thing, `chaff_pays.loss` = claim
- {sure}: fits if filled (2 values): `chaff_distance.sure` = unsure, `chaff_pays.sure` = sure

Rows: `p_mar_chaff` (yesh in `chaff_distance`, per own words, maskana) [where question is forbidden]; `p_mar_chaff_pay` (ein in `chaff_pays`, per Tosafot, maskana) [where question is pay].

Sources: Bava Batra 26a:3; Tosafot on Bava Batra 26a:3:1.

### R. Yehoshua, plain reading

Frame `r_yehoshua/plain`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `question`, `sure`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {sure}: fits if filled (3 values): `false_witnesses.sure` = unsure, `fence_breach.sure` = unsure, `law_of_heaven.sure` = sure
- {deed}: fits if filled (1 value): `law_of_heaven.deed` = by_hand
- {loss}: fits if filled (3 values): `false_witnesses.loss` = thing, `fence_breach.loss` = thing, `law_of_heaven.loss` = claim
- {intent}: fits if filled (3 values): `crops_bent.intent` = meant, `fence_breach.intent` = meant, `law_of_heaven.intent` = forced

Rows: `p_yehoshua_crops` (ein in `crops_bent`, per the Gemara, contested) [where question is pay, sure is unsure]; `p_yehoshua_fence` (ein in `fence_breach`, per the Gemara, maskana) [where question is pay]; `p_yehoshua_heaven` (yesh in `law_of_heaven`, per own words, maskana) [where question is heaven]; `p_yehoshua_witnesses` (ein in `false_witnesses`, per the Gemara, maskana) [where question is pay].

Sources: Bava Kamma 56a:2; Bava Kamma 55b:19; Bava Kamma 55b:20; Bava Kamma 56a:1; Bava Kamma 56a:4.

### R. Yehoshua, as Rav Ashi reads it

Frame `r_yehoshua/rav_ashi`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: `question`, `sure`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {sure}: fits if filled (3 values): `false_witnesses.sure` = unsure, `fence_breach.sure` = unsure, `law_of_heaven.sure` = sure
- {deed}: fits if filled (1 value): `law_of_heaven.deed` = by_hand
- {loss}: fits if filled (3 values): `false_witnesses.loss` = thing, `fence_breach.loss` = thing, `law_of_heaven.loss` = claim
- {intent}: fits if filled (3 values): `crops_bent.intent` = meant, `fence_breach.intent` = meant, `law_of_heaven.intent` = forced

Rows: `p_yehoshua_crops` (ein in `crops_bent`, per the Gemara, contested) [where question is pay, sure is unsure]; `p_yehoshua_crops_ashi` (ein in `crops_bent`, per Rav Ashi, contested) [where question is pay]; `p_yehoshua_fence` (ein in `fence_breach`, per the Gemara, maskana) [where question is pay]; `p_yehoshua_heaven` (yesh in `law_of_heaven`, per own words, maskana) [where question is heaven]; `p_yehoshua_witnesses` (ein in `false_witnesses`, per the Gemara, maskana) [where question is pay].

Sources: Bava Kamma 56a:2; Bava Kamma 55b:19; Bava Kamma 56a:3; Bava Kamma 55b:20; Bava Kamma 56a:1; Bava Kamma 56a:4.

### Raavad (R. Avraham b. David), as Maggid Mishneh (R. Vidal of Tolosa) reads it

Frame `raavad/maggid_mishneh`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

No feature set fits.

Rows: `p_raavad_stood` (yesh in `stood_before_animal`, per Maggid Mishneh (R. Vidal of Tolosa), contested); `p_raavad_stood_comm` (ein in `stood_before_animal`, per Maggid Mishneh (R. Vidal of Tolosa), contested).

Sources: Maggid Mishneh on Mishneh Torah, Damages to Property 4:3:2.

### Rabba, plain reading

Frame `rabba/plain`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {deed, loss}: fits as recorded
- {intent}: fits if filled (4 values): `burned_document.intent` = forced, `coin_into_sea.intent` = forced, `cushions_removed.intent` = forced, `worth_spoiled.intent` = forced

Rows: `p_rabba_cushions` (ein in `cushions_removed`, per own words, maskana); `p_rabba_document` (ein in `burned_document`, per own words, maskana); `p_rabba_informer` (yesh in `informer`, per own words, maskana); `p_rabba_sea` (ein in `coin_into_sea`, per own words, maskana) [plain-text condition, not read: 'in clear water where the coin can be seen, and only if he knocked it and did not pick it up']; `p_rabba_spoiled` (ein in `worth_spoiled`, per own words, maskana).

Sources: Bava Kamma 26b:10; Bava Kamma 98a:11; Bava Kamma 117a:12; Bava Kamma 98a:3; Bava Kamma 98a:5; Bava Kamma 98a:8.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 23 rows count, 102 clashing pairs. Features named in its rows' conditions: `question`, `deed`, `intent`, `sure`.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_rambam_fence`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {loss, intent}: fits if filled (16 values): `chaff_distance.loss` = claim, `chaff_pays.loss` = worth, `coin_into_sea.intent` = forced, `crops_bent.intent` = forced, `cushions_removed.intent` = meant, `false_witnesses.loss` = worth, `firstborn_ruling.intent` = meant, `judge_error.loss` = worth, `judge_no_mandate.loss` = claim, `judge_unfit.loss` = claim, `ladder_dovecote.intent` = meant, `law_of_heaven.loss` = claim, `moneychanger.loss` = claim, `poison.intent` = forced, `sun_shut_in.intent` = meant, `worth_spoiled.intent` = forced

Rows: `p_rambam_chaff` (yesh in `chaff_distance`, per own words, maskana) [where question is forbidden]; `p_rambam_chaff_pay` (ein in `chaff_pays`, per own words, maskana) [where question is pay, deed is through, intent is unmeant]; `p_rambam_coin_expert` (yesh in `moneychanger`, per own words, maskana) [plain-text condition, not read: 'if he was paid, even an expert; if he was not paid, only one who is not an expert, and only if the owner said that he relies on him or it was evident that he does']; `p_rambam_crops` (ein in `crops_bent`, per own words, maskana) [where question is pay, sure is unsure]; `p_rambam_cushions` (yesh in `cushions_removed`, per own words, maskana); `p_rambam_document` (yesh in `burned_document`, per own words, maskana); `p_rambam_fan` (yesh in `fanned_with_wind`, per own words, maskana); `p_rambam_firstborn` (yesh in `firstborn_ruling`, per own words, maskana); `p_rambam_forced` (ein in `informer_forced`, per own words, maskana) [where intent is forced, deed is himself]; `p_rambam_forgave` (yesh in `forgave_sold_debt`, per own words, maskana); `p_rambam_heaven` (yesh in `law_of_heaven`, per own words, maskana) [where question is heaven]; `p_rambam_informer` (yesh in `informer`, per own words, maskana); `p_rambam_judge` (ein in `judge_error`, per own words, maskana); `p_rambam_ladder` (yesh in `ladder_dovecote`, per own words, maskana) [where question is forbidden]; `p_rambam_lien` (yesh in `lien_damage`, per own words, maskana); `p_rambam_no_mandate` (yesh in `judge_no_mandate`, per own words, maskana); `p_rambam_poison` (ein in `poison`, per own words, maskana) [where question is pay]; `p_rambam_ravens` (yesh in `bloodletters_ravens`, per own words, maskana) [where question is forbidden]; `p_rambam_sea` (yesh in `coin_into_sea`, per own words, maskana); `p_rambam_spoiled` (yesh in `worth_spoiled`, per own words, maskana); `p_rambam_sun` (yesh in `sun_shut_in`, per own words, maskana); `p_rambam_unfit` (yesh in `judge_unfit`, per own words, maskana) [where intent is meant]; `p_rambam_witnesses` (ein in `false_witnesses`, per own words, maskana) [where question is pay].

Sources: Mishneh Torah, Neighbors 11:1; Mishneh Torah, Neighbors 11:2; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 418:4:1; Mishneh Torah, Hiring 10:5; Mishneh Torah, Damages to Property 14:14; Mishneh Torah, One Who Injures a Person or Property 7:7; Mishneh Torah, One Who Injures a Person or Property 7:8; Mishneh Torah, One Who Injures a Person or Property 7:9; Mishneh Torah, Damages to Property 14:7; Mishneh Torah, Firstlings 3:6; Mishneh Torah, One Who Injures a Person or Property 8:2; Mishneh Torah, One Who Injures a Person or Property 8:4; Mishneh Torah, One Who Injures a Person or Property 7:10; Mishneh Torah, Damages to Property 4:2; Mishneh Torah, Testimony 17:7; Mishneh Torah, One Who Injures a Person or Property 8:1; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 6:1; Mishneh Torah, Neighbors 9:7; Mishneh Torah, One Who Injures a Person or Property 7:11; Mishneh Torah, Creditor and Debtor 18:6; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 6:3; Mishneh Torah, Neighbors 11:5; Mishneh Torah, One Who Injures a Person or Property 6:12; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 6:4.

### Rambam (Mishneh Torah), as Kesef Mishneh (R. Yosef Karo) reads it

Frame `rambam/kesef_mishneh`. 22 rows count, 96 clashing pairs. Features named in its rows' conditions: `question`, `deed`, `intent`, `sure`.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_rambam_fence`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {loss, intent}: fits if filled (15 values): `chaff_distance.loss` = claim, `chaff_pays.loss` = worth, `coin_into_sea.intent` = forced, `crops_bent.intent` = forced, `cushions_removed.intent` = meant, `false_witnesses.loss` = worth, `firstborn_ruling.intent` = meant, `judge_error.loss` = worth, `judge_unfit.loss` = claim, `ladder_dovecote.intent` = meant, `law_of_heaven.loss` = claim, `moneychanger.loss` = claim, `poison.intent` = forced, `sun_shut_in.intent` = meant, `worth_spoiled.intent` = forced

Rows: `p_rambam_chaff` (yesh in `chaff_distance`, per own words, maskana) [where question is forbidden]; `p_rambam_chaff_pay` (ein in `chaff_pays`, per own words, maskana) [where question is pay, deed is through, intent is unmeant]; `p_rambam_coin_expert` (yesh in `moneychanger`, per own words, maskana) [plain-text condition, not read: 'if he was paid, even an expert; if he was not paid, only one who is not an expert, and only if the owner said that he relies on him or it was evident that he does']; `p_rambam_crops` (ein in `crops_bent`, per own words, maskana) [where question is pay, sure is unsure]; `p_rambam_cushions` (yesh in `cushions_removed`, per own words, maskana); `p_rambam_document` (yesh in `burned_document`, per own words, maskana); `p_rambam_fan` (yesh in `fanned_with_wind`, per own words, maskana); `p_rambam_firstborn` (yesh in `firstborn_ruling`, per own words, maskana); `p_rambam_forced` (ein in `informer_forced`, per own words, maskana) [where intent is forced, deed is himself]; `p_rambam_forgave` (yesh in `forgave_sold_debt`, per own words, maskana); `p_rambam_heaven` (yesh in `law_of_heaven`, per own words, maskana) [where question is heaven]; `p_rambam_informer` (yesh in `informer`, per own words, maskana); `p_rambam_judge` (ein in `judge_error`, per own words, maskana); `p_rambam_ladder` (yesh in `ladder_dovecote`, per own words, maskana) [where question is forbidden]; `p_rambam_lien` (yesh in `lien_damage`, per own words, maskana); `p_rambam_poison` (ein in `poison`, per own words, maskana) [where question is pay]; `p_rambam_ravens` (yesh in `bloodletters_ravens`, per own words, maskana) [where question is forbidden]; `p_rambam_sea` (yesh in `coin_into_sea`, per own words, maskana); `p_rambam_spoiled` (yesh in `worth_spoiled`, per own words, maskana); `p_rambam_sun` (yesh in `sun_shut_in`, per own words, maskana); `p_rambam_unfit` (yesh in `judge_unfit`, per own words, maskana) [where intent is meant]; `p_rambam_witnesses` (ein in `false_witnesses`, per own words, maskana) [where question is pay].

Sources: Mishneh Torah, Neighbors 11:1; Mishneh Torah, Neighbors 11:2; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 418:4:1; Mishneh Torah, Hiring 10:5; Mishneh Torah, Damages to Property 14:14; Mishneh Torah, One Who Injures a Person or Property 7:7; Mishneh Torah, One Who Injures a Person or Property 7:8; Mishneh Torah, One Who Injures a Person or Property 7:9; Mishneh Torah, Damages to Property 14:7; Mishneh Torah, Firstlings 3:6; Mishneh Torah, One Who Injures a Person or Property 8:2; Mishneh Torah, One Who Injures a Person or Property 8:4; Mishneh Torah, One Who Injures a Person or Property 7:10; Mishneh Torah, Damages to Property 4:2; Mishneh Torah, Testimony 17:7; Mishneh Torah, One Who Injures a Person or Property 8:1; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 6:1; Mishneh Torah, Neighbors 9:7; Mishneh Torah, One Who Injures a Person or Property 7:11; Mishneh Torah, Creditor and Debtor 18:6; Mishneh Torah, Neighbors 11:5; Mishneh Torah, One Who Injures a Person or Property 6:12; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 6:4.

### Rambam (Mishneh Torah), as Maggid Mishneh (R. Vidal of Tolosa) reads it

Frame `rambam/maggid_mishneh`. 24 rows count, 108 clashing pairs. Features named in its rows' conditions: `question`, `deed`, `intent`, `sure`.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_rambam_fence`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {loss, intent}: fits if filled (17 values): `chaff_distance.loss` = claim, `chaff_pays.loss` = worth, `coin_into_sea.intent` = forced, `crops_bent.intent` = forced, `cushions_removed.intent` = meant, `false_witnesses.loss` = worth, `firstborn_ruling.intent` = meant, `judge_error.loss` = worth, `judge_no_mandate.loss` = claim, `judge_unfit.loss` = claim, `ladder_dovecote.intent` = meant, `law_of_heaven.loss` = claim, `law_or_fine.loss` = claim, `moneychanger.loss` = claim, `poison.intent` = forced, `sun_shut_in.intent` = meant, `worth_spoiled.intent` = forced

Rows: `p_rambam_chaff` (yesh in `chaff_distance`, per own words, maskana) [where question is forbidden]; `p_rambam_chaff_pay` (ein in `chaff_pays`, per own words, maskana) [where question is pay, deed is through, intent is unmeant]; `p_rambam_coin_expert` (yesh in `moneychanger`, per own words, maskana) [plain-text condition, not read: 'if he was paid, even an expert; if he was not paid, only one who is not an expert, and only if the owner said that he relies on him or it was evident that he does']; `p_rambam_crops` (ein in `crops_bent`, per own words, maskana) [where question is pay, sure is unsure]; `p_rambam_cushions` (yesh in `cushions_removed`, per own words, maskana); `p_rambam_document` (yesh in `burned_document`, per own words, maskana); `p_rambam_fan` (yesh in `fanned_with_wind`, per own words, maskana); `p_rambam_firstborn` (yesh in `firstborn_ruling`, per own words, maskana); `p_rambam_forced` (ein in `informer_forced`, per own words, maskana) [where intent is forced, deed is himself]; `p_rambam_forgave` (yesh in `forgave_sold_debt`, per own words, maskana); `p_rambam_heaven` (yesh in `law_of_heaven`, per own words, maskana) [where question is heaven]; `p_rambam_informer` (yesh in `informer`, per own words, maskana); `p_rambam_judge` (ein in `judge_error`, per own words, maskana); `p_rambam_ladder` (yesh in `ladder_dovecote`, per own words, maskana) [where question is forbidden]; `p_rambam_law` (yesh in `law_or_fine`, per Maggid Mishneh (R. Vidal of Tolosa), maskana) [where question is din]; `p_rambam_lien` (yesh in `lien_damage`, per own words, maskana); `p_rambam_no_mandate` (yesh in `judge_no_mandate`, per own words, maskana); `p_rambam_poison` (ein in `poison`, per own words, maskana) [where question is pay]; `p_rambam_ravens` (yesh in `bloodletters_ravens`, per own words, maskana) [where question is forbidden]; `p_rambam_sea` (yesh in `coin_into_sea`, per own words, maskana); `p_rambam_spoiled` (yesh in `worth_spoiled`, per own words, maskana); `p_rambam_sun` (yesh in `sun_shut_in`, per own words, maskana); `p_rambam_unfit` (yesh in `judge_unfit`, per own words, maskana) [where intent is meant]; `p_rambam_witnesses` (ein in `false_witnesses`, per own words, maskana) [where question is pay].

Sources: Mishneh Torah, Neighbors 11:1; Mishneh Torah, Neighbors 11:2; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 418:4:1; Mishneh Torah, Hiring 10:5; Mishneh Torah, Damages to Property 14:14; Mishneh Torah, One Who Injures a Person or Property 7:7; Mishneh Torah, One Who Injures a Person or Property 7:8; Mishneh Torah, One Who Injures a Person or Property 7:9; Mishneh Torah, Damages to Property 14:7; Mishneh Torah, Firstlings 3:6; Mishneh Torah, One Who Injures a Person or Property 8:2; Mishneh Torah, One Who Injures a Person or Property 8:4; Mishneh Torah, One Who Injures a Person or Property 7:10; Mishneh Torah, Damages to Property 4:2; Mishneh Torah, Testimony 17:7; Mishneh Torah, One Who Injures a Person or Property 8:1; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 6:1; Mishneh Torah, Neighbors 9:7; Maggid Mishneh on Mishneh Torah, One Who Injures a Person or Property 8:1:2; Mishneh Torah, One Who Injures a Person or Property 7:11; Mishneh Torah, Creditor and Debtor 18:6; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 6:3; Mishneh Torah, Neighbors 11:5; Mishneh Torah, One Who Injures a Person or Property 6:12; Mishneh Torah, The Sanhedrin and the Penalties within Their Jurisdiction 6:4.

### Ramban (R. Moshe b. Nachman), as Shach (R. Shabtai HaKohen) reads it

Frame `ramban/siftei_kohen`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `question`, `intent`.
Under those features: fits if filled: `burned_forced.intent` = meant.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {intent}: fits if filled (2 values): `burned_forced.intent` = meant, `law_or_fine.intent` = meant
- {loss}: fits if filled (3 values): `judge_error.loss` = thing, `judge_unfit.loss` = claim, `law_or_fine.loss` = claim

Rows: `p_ramban_burned_forced` (yesh in `burned_forced`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'burning, even under duress or without knowing; harm done by words alone, such as forgiving a debt, he exempts under duress']; `p_ramban_forced` (ein in `informer_forced`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'forced, and only where the harm is done by words, such as informing or forgiving a debt']; `p_ramban_judge_error` (ein in `judge_error`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'an error in a plain matter: his ruling is void, so he did nothing']; `p_ramban_law` (yesh in `law_or_fine`, per Shach (R. Shabtai HaKohen), maskana) [where question is din]; `p_ramban_unfit` (yesh in `judge_unfit`, per Shach (R. Shabtai HaKohen), maskana) [where intent is meant].

Sources: Siftei Kohen on Shulchan Arukh, Choshen Mishpat 386:6:1; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 386:1:3; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 25:5:2; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 25:1:1.

### Ravina, plain reading

Frame `ravina/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {loss}: fits if filled (1 value): `chaff_distance.loss` = claim
- {intent}: fits if filled (1 value): `sun_shut_in.intent` = forced
- {sure}: fits if filled (2 values): `chaff_distance.sure` = unsure, `sun_shut_in.sure` = sure

Rows: `p_ravina_chaff` (ein in `chaff_distance`, per own words, maskana) [where question is forbidden]; `p_ravina_sun` (yesh in `sun_shut_in`, per own words, maskana).

Sources: Bava Batra 26a:2; Sanhedrin 76b:16; Sanhedrin 77a:1.

### Rema (R. Moshe Isserles), plain reading

Frame `rema/plain`. 11 rows count, 18 clashing pairs. Features named in its rows' conditions: `question`, `deed`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {loss}: fits if filled (3 values): `ban_until_removed.loss` = claim, `fence_breach.loss` = thing, `scribe_trustee.loss` = thing
- {deed, sure}: fits if filled (4 values): `ban_until_removed.deed` = by_hand, `coin_into_sea.sure` = unsure, `scribe_trustee.deed` = through, `worth_spoiled.sure` = unsure
- {intent}: fits if filled (10 values): `ban_until_removed.intent` = forced, `coin_into_sea.intent` = meant, `cushions_removed.intent` = meant, `fence_breach.intent` = meant, `forgave_sold_debt.intent` = forced, `scribe_trustee.intent` = meant, `stench_water.intent` = meant, `stood_before_animal.intent` = meant, `sun_shut_in.intent` = meant, `worth_spoiled.intent` = meant

Rows: `p_rema_animal` (ein in `stench_water`, per own words, maskana) [plain-text condition, not read: 'the loss was caused by his animal, not by a person']; `p_rema_ban` (yesh in `ban_until_removed`, per own words, maskana) [where question is forbidden]; `p_rema_cushions` (ein in `cushions_removed`, per own words, maskana) [where deed is through]; `p_rema_fan` (ein in `fanned_with_wind`, per own words, maskana) [plain-text condition, not read: 'his fanning alone was not enough, or the wind alone was']; `p_rema_fence` (ein in `fence_breach`, per own words, maskana) [plain-text condition, not read: 'for harm the animal does, unless he struck it and set it on the harm']; `p_rema_forgave` (yesh in `forgave_sold_debt`, per own words, maskana) [plain-text condition, not read: 'only the price the buyer paid and his expenses, not the whole debt']; `p_rema_scribe` (ein in `scribe_trustee`, per own words, maskana); `p_rema_sea` (ein in `coin_into_sea`, per own words, maskana); `p_rema_spoiled` (ein in `worth_spoiled`, per own words, maskana); `p_rema_stood` (ein in `stood_before_animal`, per own words, maskana); `p_rema_sun` (ein in `sun_shut_in`, per own words, maskana) [plain-text condition, not read: 'he only closed the door on it; if he held it with his hand he is liable'].

Sources: Shulchan Arukh, Choshen Mishpat 386:1; Shulchan Arukh, Choshen Mishpat 386:3; Shulchan Arukh, Choshen Mishpat 55:1; Shulchan Arukh, Choshen Mishpat 418:9; Shulchan Arukh, Choshen Mishpat 396:4; Shulchan Arukh, Choshen Mishpat 66:32; Shulchan Arukh, Choshen Mishpat 394:3; Shulchan Arukh, Choshen Mishpat 383:5.

### Ri (R. Yitzchak of Dampierre), as Tosafot reads it

Frame `ri/tosafot`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `question`, `deed`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {deed}: fits if filled (1 value): `law_or_fine.deed` = by_hand
- {intent}: fits if filled (3 values): `burned_document.intent` = meant, `cushions_removed.intent` = forced, `law_or_fine.intent` = forced

Rows: `p_ri_cushions` (ein in `cushions_removed`, per Tosafot, maskana) [where deed is through]; `p_ri_document` (yesh in `burned_document`, per Tosafot, maskana) [where question is pay, deed is himself]; `p_ri_law` (ein in `law_or_fine`, per Tosafot, maskana) [where question is din]; `p_ri_vineyard` (yesh in `vineyard_partition`, per Tosafot, maskana) [plain-text condition, not read: 'only if he was warned to rebuild it'].

Sources: Tosafot on Bava Kamma 26b:10:1; Tosafot on Bava Batra 22b:12:2; Tosafot on Bava Kamma 54a:12:1; Tosafot on Bava Kamma 100b:1:1.

### Rif (R. Yitzchak Alfasi), as Shach (R. Shabtai HaKohen) reads it

Frame `rif/siftei_kohen`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {intent}: fits as recorded
- {loss}: fits if filled (3 values): `judge_error.loss` = claim, `judge_no_mandate.loss` = claim, `judge_unfit.loss` = thing

Rows: `p_rif_judge_error` (ein in `judge_error`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'an error in a plain matter']; `p_rif_judge_words` (ein in `judge_no_mandate`, per Shach (R. Shabtai HaKohen), contested) [plain-text condition, not read: 'only a judge: in damages R. Meir does judge garmi']; `p_rif_unfit` (yesh in `judge_unfit`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'he is no judge at all, and did not take and give by hand; if the winner has nothing to return'].

Sources: Siftei Kohen on Shulchan Arukh, Choshen Mishpat 25:5:2; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 25:1:1.

### Ritzba (R. Yitzchak b. Avraham), as Tosafot reads it

Frame `ritzba/tosafot`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {deed}: fits if filled (1 value): `law_or_fine.deed` = by_hand
- {loss}: fits if filled (1 value): `law_or_fine.loss` = thing
- {sure}: fits if filled (1 value): `law_or_fine.sure` = unsure
- {intent}: fits if filled (2 values): `burned_document.intent` = forced, `law_or_fine.intent` = meant

Rows: `p_ritzba_document` (yesh in `burned_document`, per Tosafot, maskana) [where question is pay]; `p_ritzba_law` (ein in `law_or_fine`, per Tosafot, maskana) [where question is din].

Sources: Tosafot on Bava Batra 22b:12:2; Tosafot on Ketubot 34a:9:1.

### Rosh (R. Asher b. Yechiel), as Shach (R. Shabtai HaKohen) reads it

Frame `rosh/siftei_kohen`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {loss}: fits if filled (1 value): `judge_error.loss` = claim
- {intent}: fits if filled (2 values): `coin_into_sea.intent` = forced, `worth_spoiled.intent` = forced
- {sure}: fits if filled (2 values): `coin_into_sea.sure` = unsure, `worth_spoiled.sure` = unsure

Rows: `p_rosh_judge` (yesh in `judge_error`, per Shach (R. Shabtai HaKohen), contested) [plain-text condition, not read: 'an expert whom the parties did not accept, or a non-expert whom they accepted; not an expert whom they accepted']; `p_rosh_sea_shach` (ein in `coin_into_sea`, per Shach (R. Shabtai HaKohen), contested) [plain-text condition, not read: 'by the Shach, only if he did not lift it, pushed it into the open sea, and the water is clear']; `p_rosh_spoiled_shach` (ein in `worth_spoiled`, per Shach (R. Shabtai HaKohen), contested) [plain-text condition, not read: 'by the Shach, only if he took nothing off the coin and did not lift it'].

Sources: Siftei Kohen on Shulchan Arukh, Choshen Mishpat 25:1:2; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 25:5:1; Shulchan Arukh, Choshen Mishpat 25:1; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 386:7:1.

### Rosh (R. Asher b. Yechiel), as Sma (Me'irat Einayim) reads it

Frame `rosh/sma`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `deed`, `sure`.
Under those features: fits if filled: `coin_into_sea.sure` = unsure.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {deed, sure}: fits if filled (1 value): `coin_into_sea.sure` = unsure *(degenerate)*
- {loss}: fits as recorded *(degenerate)*
- {intent}: fits if filled (3 values): `burned_document.intent` = forced, `coin_into_sea.intent` = meant, `cushions_removed.intent` = meant

Rows: `p_rosh_cushions` (ein in `cushions_removed`, per Sma (Me'irat Einayim), maskana) [where deed is through]; `p_rosh_document` (yesh in `burned_document`, per Sma (Me'irat Einayim), maskana) [where deed is himself, sure is sure]; `p_rosh_sea_sma` (ein in `coin_into_sea`, per Sma (Me'irat Einayim), contested).

Sources: Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 386:1.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 22 rows count, 90 clashing pairs. Features named in its rows' conditions: `question`, `deed`, `intent`, `sure`.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_sa_fence`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {loss, intent, sure}: fits if filled (16 values): `chaff_distance.loss` = claim, `chaff_pays.loss` = worth, `coin_into_sea.intent` = forced, `crops_bent.intent` = meant, `cushions_removed.intent` = meant, `false_witnesses.loss` = worth, `fanned_with_wind.sure` = sure, `firstborn_ruling.intent` = unmeant, `judge_error.loss` = worth, `judge_no_mandate.loss` = claim, `judge_unfit.loss` = claim, `ladder_dovecote.intent` = forced, `law_of_heaven.loss` = claim, `moneychanger.loss` = claim, `sun_shut_in.intent` = unmeant, `worth_spoiled.intent` = forced

Rows: `p_sa_chaff` (yesh in `chaff_distance`, per own words, maskana) [where question is forbidden]; `p_sa_chaff_pay` (ein in `chaff_pays`, per own words, maskana) [where question is pay, deed is through, intent is unmeant]; `p_sa_coin_expert` (yesh in `moneychanger`, per own words, maskana) [plain-text condition, not read: 'if he was paid, even an expert; if he was not paid, only one who is not an expert, and only if the owner said that he relies on him or it was evident that he does']; `p_sa_crops` (split in `crops_bent`, per own words, maskana) [yesh where question is pay, sure is sure; ein where question is pay, sure is unsure]; `p_sa_cushions` (yesh in `cushions_removed`, per own words, maskana); `p_sa_document` (yesh in `burned_document`, per own words, maskana); `p_sa_fan` (yesh in `fanned_with_wind`, per own words, maskana); `p_sa_firstborn` (yesh in `firstborn_ruling`, per own words, maskana); `p_sa_forced` (ein in `informer_forced`, per own words, maskana) [where intent is forced, deed is himself]; `p_sa_forgave` (yesh in `forgave_sold_debt`, per own words, maskana); `p_sa_heaven` (yesh in `law_of_heaven`, per own words, maskana) [where question is heaven]; `p_sa_informer` (yesh in `informer`, per own words, maskana); `p_sa_judge` (ein in `judge_error`, per own words, maskana); `p_sa_ladder` (yesh in `ladder_dovecote`, per own words, maskana) [where question is forbidden]; `p_sa_lien` (yesh in `lien_damage`, per own words, maskana); `p_sa_no_mandate` (yesh in `judge_no_mandate`, per own words, maskana); `p_sa_ravens` (yesh in `bloodletters_ravens`, per own words, maskana) [where question is forbidden]; `p_sa_sea` (yesh in `coin_into_sea`, per own words, maskana); `p_sa_spoiled` (yesh in `worth_spoiled`, per own words, maskana); `p_sa_sun` (yesh in `sun_shut_in`, per own words, maskana); `p_sa_unfit` (yesh in `judge_unfit`, per own words, maskana) [where intent is meant]; `p_sa_witnesses` (ein in `false_witnesses`, per own words, maskana) [where question is pay, deed is through].

Sources: Shulchan Arukh, Choshen Mishpat 155:34; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 418:4:1; Shulchan Arukh, Choshen Mishpat 306:6; Shulchan Arukh, Choshen Mishpat 418:11; Shulchan Arukh, Choshen Mishpat 386:3; Shulchan Arukh, Choshen Mishpat 386:2; Shulchan Arukh, Choshen Mishpat 418:9; Shulchan Arukh, Yoreh De'ah 310:3; Shulchan Arukh, Choshen Mishpat 388:2; Shulchan Arukh, Choshen Mishpat 388:3; Shulchan Arukh, Choshen Mishpat 388:4; Shulchan Arukh, Choshen Mishpat 66:32; Shulchan Arukh, Choshen Mishpat 66:23; Shulchan Arukh, Choshen Mishpat 32:2; Shulchan Arukh, Choshen Mishpat 28:1; Shulchan Arukh, Choshen Mishpat 396:4; Shulchan Arukh, Choshen Mishpat 418:16; Shulchan Arukh, Choshen Mishpat 1:4; Shulchan Arukh, Choshen Mishpat 25:1; Shulchan Arukh, Choshen Mishpat 155:16; Shulchan Arukh, Choshen Mishpat 104:1; Shulchan Arukh, Choshen Mishpat 25:3; Shulchan Arukh, Choshen Mishpat 155:39; Shulchan Arukh, Choshen Mishpat 386:1; Shulchan Arukh, Choshen Mishpat 383:5; Shulchan Arukh, Choshen Mishpat 25:4.

### Shulchan Arukh (R. Yosef Karo), as Shach (R. Shabtai HaKohen) reads it

Frame `shulchan_arukh/siftei_kohen`. 23 rows count, 95 clashing pairs. Features named in its rows' conditions: `question`, `deed`, `intent`, `sure`.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_sa_fence`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {loss, intent, sure}: fits if filled (17 values): `chaff_distance.loss` = claim, `chaff_pays.loss` = worth, `coin_into_sea.intent` = forced, `crops_bent.intent` = meant, `cushions_removed.intent` = meant, `false_witnesses.loss` = worth, `fanned_with_wind.sure` = sure, `firstborn_ruling.intent` = unmeant, `judge_error.loss` = worth, `judge_no_mandate.loss` = claim, `judge_unfit.loss` = claim, `ladder_dovecote.intent` = forced, `law_of_heaven.loss` = claim, `law_or_fine.loss` = claim, `moneychanger.loss` = claim, `sun_shut_in.intent` = unmeant, `worth_spoiled.intent` = forced

Rows: `p_sa_chaff` (yesh in `chaff_distance`, per own words, maskana) [where question is forbidden]; `p_sa_chaff_pay` (ein in `chaff_pays`, per own words, maskana) [where question is pay, deed is through, intent is unmeant]; `p_sa_coin_expert` (yesh in `moneychanger`, per own words, maskana) [plain-text condition, not read: 'if he was paid, even an expert; if he was not paid, only one who is not an expert, and only if the owner said that he relies on him or it was evident that he does']; `p_sa_crops` (split in `crops_bent`, per own words, maskana) [yesh where question is pay, sure is sure; ein where question is pay, sure is unsure]; `p_sa_cushions` (yesh in `cushions_removed`, per own words, maskana); `p_sa_document` (yesh in `burned_document`, per own words, maskana); `p_sa_fan` (yesh in `fanned_with_wind`, per own words, maskana); `p_sa_firstborn` (yesh in `firstborn_ruling`, per own words, maskana); `p_sa_forced` (ein in `informer_forced`, per own words, maskana) [where intent is forced, deed is himself]; `p_sa_forgave` (yesh in `forgave_sold_debt`, per own words, maskana); `p_sa_heaven` (yesh in `law_of_heaven`, per own words, maskana) [where question is heaven]; `p_sa_informer` (yesh in `informer`, per own words, maskana); `p_sa_judge` (ein in `judge_error`, per own words, maskana); `p_sa_ladder` (yesh in `ladder_dovecote`, per own words, maskana) [where question is forbidden]; `p_sa_law` (yesh in `law_or_fine`, per Shach (R. Shabtai HaKohen), maskana) [where question is din]; `p_sa_lien` (yesh in `lien_damage`, per own words, maskana); `p_sa_no_mandate` (yesh in `judge_no_mandate`, per own words, maskana); `p_sa_ravens` (yesh in `bloodletters_ravens`, per own words, maskana) [where question is forbidden]; `p_sa_sea` (yesh in `coin_into_sea`, per own words, maskana); `p_sa_spoiled` (yesh in `worth_spoiled`, per own words, maskana); `p_sa_sun` (yesh in `sun_shut_in`, per own words, maskana); `p_sa_unfit` (yesh in `judge_unfit`, per own words, maskana) [where intent is meant]; `p_sa_witnesses` (ein in `false_witnesses`, per own words, maskana) [where question is pay, deed is through].

Sources: Shulchan Arukh, Choshen Mishpat 155:34; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 418:4:1; Shulchan Arukh, Choshen Mishpat 306:6; Shulchan Arukh, Choshen Mishpat 418:11; Shulchan Arukh, Choshen Mishpat 386:3; Shulchan Arukh, Choshen Mishpat 386:2; Shulchan Arukh, Choshen Mishpat 418:9; Shulchan Arukh, Yoreh De'ah 310:3; Shulchan Arukh, Choshen Mishpat 388:2; Shulchan Arukh, Choshen Mishpat 388:3; Shulchan Arukh, Choshen Mishpat 388:4; Shulchan Arukh, Choshen Mishpat 66:32; Shulchan Arukh, Choshen Mishpat 66:23; Shulchan Arukh, Choshen Mishpat 32:2; Shulchan Arukh, Choshen Mishpat 28:1; Shulchan Arukh, Choshen Mishpat 396:4; Shulchan Arukh, Choshen Mishpat 418:16; Shulchan Arukh, Choshen Mishpat 1:4; Shulchan Arukh, Choshen Mishpat 25:1; Shulchan Arukh, Choshen Mishpat 155:16; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 386:1:2; Shulchan Arukh, Choshen Mishpat 104:1; Shulchan Arukh, Choshen Mishpat 25:3; Shulchan Arukh, Choshen Mishpat 155:39; Shulchan Arukh, Choshen Mishpat 386:1; Shulchan Arukh, Choshen Mishpat 383:5; Shulchan Arukh, Choshen Mishpat 25:4.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `chaff_distance.loss` | claim | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/siftei_kohen` |
| `chaff_pays.loss` | worth | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/siftei_kohen` |
| `coin_into_sea.intent` | forced | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/siftei_kohen` |
| `cushions_removed.intent` | meant | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/siftei_kohen` |
| `false_witnesses.loss` | worth | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/siftei_kohen` |
| `judge_error.loss` | worth | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/siftei_kohen` |
| `judge_no_mandate.loss` | claim | 5 | `rambam/plain`, `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/siftei_kohen`, `l_rambam_judge_kashya` |
| `judge_unfit.loss` | claim | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/siftei_kohen` |
| `law_of_heaven.loss` | claim | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/siftei_kohen` |
| `moneychanger.loss` | claim | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/siftei_kohen` |
| `worth_spoiled.intent` | forced | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/siftei_kohen` |
| `crops_bent.intent` | forced | 3 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `firstborn_ruling.intent` | meant | 3 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `ladder_dovecote.intent` | meant | 3 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `poison.intent` | forced | 3 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `sun_shut_in.intent` | meant | 3 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `crops_bent.intent` | meant | 2 | `shulchan_arukh/plain`, `shulchan_arukh/siftei_kohen` |
| `fanned_with_wind.sure` | sure | 2 | `shulchan_arukh/plain`, `shulchan_arukh/siftei_kohen` |
| `firstborn_ruling.intent` | unmeant | 2 | `shulchan_arukh/plain`, `shulchan_arukh/siftei_kohen` |
| `ladder_dovecote.intent` | forced | 2 | `shulchan_arukh/plain`, `shulchan_arukh/siftei_kohen` |
| `law_or_fine.loss` | claim | 2 | `rambam/maggid_mishneh`, `shulchan_arukh/siftei_kohen` |
| `sun_shut_in.intent` | unmeant | 2 | `shulchan_arukh/plain`, `shulchan_arukh/siftei_kohen` |
| `ban_until_removed.loss` | claim | 1 | `rema/plain` |
| `burned_forced.intent` | meant | 1 | `ramban/siftei_kohen` |
| `coin_into_sea.sure` | unsure | 1 | `rosh/sma` |
| `fence_breach.loss` | thing | 1 | `rema/plain` |
| `judge_error.loss` | claim | 1 | `rosh/siftei_kohen` |
| `judge_error.loss` | thing | 1 | `l_rambam_judge_kashya` |
| `law_or_fine.deed` | by_hand | 1 | `ri/tosafot` |
| `law_or_fine.intent` | meant | 1 | `ramban/siftei_kohen` |
| `scribe_trustee.loss` | thing | 1 | `rema/plain` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_baraita_spoiled_rava` (yesh in `worth_spoiled`, per Rava, deflected) in `baraita_bk_98a/rava` (the reading names no feature, so tested on the whole schema: `question`, `deed`, `loss`, `intent`, `sure`): fits with the other rows of that reading. Sources: Bava Kamma 98a:9.
- `p_huna_forced` (yesh in `informer_forced`, per own words, rejected) in `rav_huna_bar_yehuda/plain` (the reading names no feature, so tested on the whole schema: `question`, `deed`, `loss`, `intent`, `sure`): fits with the other rows of that reading. Sources: Bava Kamma 117a:10.
- `p_meir_dyer` (yesh in `dyer_and_vine`, per the Gemara, deflected) in `r_meir/plain` (the reading names no feature, so tested on the whole schema: `question`, `deed`, `loss`, `intent`, `sure`): fits with the other rows of that reading. Sources: Bava Kamma 100a:7.
- `p_meir_vine_over` (yesh in `dyer_and_vine`, per the Gemara, deflected) in `r_meir/plain` (the reading names no feature, so tested on the whole schema: `question`, `deed`, `loss`, `intent`, `sure`): fits with the other rows of that reading. Sources: Bava Kamma 100a:8.
- `p_mishna_judge_meir` (yesh in `judge_error`, per the Gemara, deflected) in `mishna_bekhorot_28b/plain` (the reading names no feature, so tested on the whole schema: `question`, `deed`, `loss`, `intent`, `sure`): fits with the other rows of that reading. Sources: Bekhorot 28b:8; Bekhorot 28b:9.
- `p_nachman_forgave` (ein in `forgave_sold_debt`, per Tosafot, hava_amina) in `rav_nachman/tosafot` (the reading names no feature, so tested on the whole schema: `question`, `deed`, `loss`, `intent`, `sure`): fits with the other rows of that reading. Sources: Tosafot on Ketubot 86a:1:1; Ketubot 86a:1.
- `p_reish_coin_supposed` (ein in `moneychanger`, per R. Elazar, rejected) in `reish_lakish/r_elazar` (the reading names no feature, so tested on the whole schema: `question`, `deed`, `loss`, `intent`, `sure`): fits with the other rows of that reading. Sources: Bava Kamma 100a:2.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'an error in a plain matter': `p_rif_judge_error`.
- 'an error in a plain matter, where he did nothing by hand': `p_shach_judge`.
- 'an error in a plain matter: his ruling is void, so he did nothing': `p_ramban_judge_error`.
- 'an expert whom the parties did not accept, or a non-expert whom they accepted; not an expert whom they accepted': `p_rosh_judge`.
- 'anyone who still has something to learn; one who has nothing left to learn, such as Dankcho and Issur, is exempt': `p_baraita_coin`.
- 'burning, even under duress or without knowing; harm done by words alone, such as forgiving a debt, he exempts under duress': `p_ramban_burned_forced`.
- 'by the Shach, only if he did not lift it, pushed it into the open sea, and the water is clear': `p_ri_sea`, `p_rosh_sea_shach`, `p_maharshal_sea`.
- 'by the Shach, only if he took nothing off the coin and did not lift it': `p_ri_spoiled`, `p_rosh_spoiled_shach`, `p_maharshal_spoiled`.
- 'even experts whom the parties accepted': `p_rosh_judge_bach`.
- 'for harm the animal does, unless he struck it and set it on the harm': `p_rema_fence`.
- 'forced, and only where the harm is done by words, such as informing or forgiving a debt': `p_ramban_forced`.
- 'he acted on what is his own, and did nothing to the other's property': `p_rif_lien`.
- 'he is no judge at all, and did not take and give by hand; if the winner has nothing to return': `p_rif_unfit`.
- 'he only closed the door on it; if he held it with his hand he is liable': `p_rema_sun`.
- 'his fanning alone was not enough, or the wind alone was': `p_rema_fan`.
- 'his fanning alone would not have been enough': `p_baraita_fan_ashi`.
- 'if he was paid, even an expert; if he was not paid, only one who is not an expert, and only if the owner said that he relies on him or it was evident that he does': `p_rambam_coin_expert`, `p_sa_coin_expert`.
- 'in clear water where the coin can be seen, and only if he did not pick it up': `p_shach_sea`.
- 'in clear water where the coin can be seen, and only if he knocked it and did not pick it up': `p_rabba_sea`.
- 'liable if the fence was sound and strong; exempt if the wall was weak': `p_sa_fence`.
- 'liable if the fence was strong and sound; exempt if the wall was weak': `p_rambam_fence`.
- 'one who is not an expert, though accepted, and who erred in weighing opinions; not one who erred in a plain matter, whose ruling is void': `p_mishna_judge_shach`.
- 'only a judge: in damages R. Meir does judge garmi': `p_rif_judge_words`.
- 'only if he took nothing off the coin and did not lift it': `p_shach_spoiled`.
- 'only if he was warned to rebuild it': `p_ri_vineyard`.
- 'only the price the buyer paid and his expenses, not the whole debt': `p_rema_forgave`.
- 'only the price the buyer paid, not the whole debt': `p_nachman_forgave_ri`, `p_rosh_forgave`.
- 'the loss was caused by his animal, not by a person': `p_rema_animal`.
- `l_raavad_kashya` (no feature parts it). Recorded answer: He does not explain the gloss: 'ולא ידעתי מהו'.
