# Logic check for אסמכתא (`asmachta`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `question`, what the commitment is (transfer: a thing passes to the other, or is pledged to him (קני); pay: he will pay a sum (אשלם); forfeit: he loses money or a right of his own (מחול לך); vow: a vow (נדר)), `control`, whether the condition is in his power (own: in his own power, or so he thinks (בידו); recipient: in the hands of the one who would gain (בדעת הקונה); others: it depends on third parties (לאו בידו); chance: in no one's power, as a throw of dice (לאו בידו כלל)), `amount`, how much he promised (loss: no more than what the other lost or is owed (לא גזים); beyond: more than that, an exaggeration (גוזמא)), `form`, how it was done (bare: words or a deed only; kinyan: an act of acquisition (קנו מידו); from_now: he said 'from now' (מעכשיו); bet_din: an act of acquisition before an important court (בית דין חשוב); clause: the deed says 'not like an asmachta' (דלא כאסמכתא)), `benefit`, what he got for the promise (received: a loan or favour given him at that time (בשעת מתן מעות); trusted: another parted with money on his word at that time (בההוא הנאה דקא מהימן ליה); already: the loan had already been given (לאחר מתן מעות)), `holder`, who holds what was promised (self: he himself; claimant: the other party already (תחת ידו); third: a third party (שליש); court: the court; laid_out: laid out between them (על הדף)).

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

None.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_ashi_wine_best`** (Rav Ashi; raised by the Gemara; outcome answered): `p_ashi_wine` (ein in `wine_agent`, per own words, maskana) [where control is others] vs `p_ashi_best` (yesh in `fallow_best`, per the Gemara, maskana) [where control is own]. The map records an answer. Features: recorded case values part the two ends on `control`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_ashi_wine`, {control} fits if unknown values are filled. In the whole reading of `p_ashi_best`, {control} fits if unknown values are filled. Recorded answer: There it is in his power to work the field; here others may not sell to him. Sources: Bava Metzia 73b:12; Bava Metzia 73b:11; Bava Metzia 74a:1.
- **`l_huna_court_after`** (Rav Huna; raised by Tosafot; outcome answered): `p_huna_court` (yesh in `court_rights`, per own words, maskana) [plain-text condition, not read: 'where he said that his rights are void ('דאמר לבטלן זכותיה')'] vs `p_huna_after` (ein in `field_after_loan`, per own words, maskana). The map records an answer. Features: recorded case values part the two ends on `question`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_huna_court`, {question} does not fit. In the whole reading of `p_huna_after`, {question} does not fit. Recorded answer: Holding land is not like holding movables. Sources: Tosafot on Bava Metzia 66a:11:1; Nedarim 27a:6; Nedarim 27b:4; Nedarim 27b:7; Bava Metzia 66a:7.
- **`l_huna_court_mortgage`** (Rav Huna; raised by Tosafot; outcome answered): `p_huna_court_assumed` (ein in `court_rights`, per the Gemara, deflected) [plain-text condition, not read: 'as long as this is taken for an ordinary asmachta'] vs `p_huna_mortgage` (yesh in `field_mortgage`, per own words, maskana) [where benefit is received]. One end is dropped in the map (`p_huna_court_assumed`). Put back into its reading, `p_huna_court_assumed` conflicts with that reading unless unknown values are filled (tested on the features that reading names). Features: recorded case values part the two ends on `question`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_huna_court_assumed`, {question} does not fit. In the whole reading of `p_huna_mortgage`, {question} does not fit. Recorded answer: The pledged field is no ordinary asmachta: the money was lent on just these terms. The Ran (27b:4:1) answers otherwise, that the Gemara knew that Rav Huna had gone back on that ruling, 'דהדר ביה רב הונא'. Rabbeinu Tam, in the same Tosafot: there the lender himself holds the field. Sources: Tosafot on Bava Metzia 66a:11:1; Ran on Nedarim 27b:4:1; Nedarim 27b:4; Bava Metzia 66a:7.
- **`l_rambam_best_gift`** (Rambam (Mishneh Torah); raised by Tur (R. Yaakov b. Asher); outcome answered): `p_rambam_best` (yesh in `fallow_best`, per own words, maskana) [plain-text condition, not read: 'where he did not set a fixed sum ('שלא פסק על עצמו דבר קצוב')'] vs `p_rambam_gift` (ein in `conditional_gift`, per own words, maskana) [where form is bare/kinyan]. The map records an answer. Features: recorded case values part the two ends on `question`, `control`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_rambam_best`, {question, control} (tested together) does not fit. In the whole reading of `p_rambam_gift`, {question, control} (tested together) does not fit. Recorded answer: Following Rav Hai Gaon: this promise too is an asmachta, and he pays by an enactment, because the other relied on him. The Kesef Mishneh grants that the Rambam's words in Hiring 8:13 sound as if it were no asmachta at all, and explains them otherwise. Sources: Kessef Mishneh on Mishneh Torah, Sales 11:6:2; Mishneh Torah, Hiring 8:13; Mishneh Torah, Sales 11:2; Mishneh Torah, Sales 11:3; Mishneh Torah, Sales 11:6; Mishneh Torah, Creditor and Debtor 25:8; Maggid Mishneh on Mishneh Torah, Sales 11:13:1.
- **`l_rambam_forfeit_bond`** (Rambam (Mishneh Torah); raised by Ran (R. Nissim of Gerona); outcome answered): `p_rambam_forfeit` (yesh in `deposit_forfeit`, per own words, maskana) [where holder is claimant] vs `p_rambam_bond` (ein in `bond_third_party`, per own words, maskana). The map records an answer. Features: recorded case values part the two ends on `holder`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rambam_forfeit`, {holder} does not fit. In the whole reading of `p_rambam_bond`, {holder} does not fit. Recorded answer: The bond is with a third party and not with the lender. Had the lender held both bond and money, the Maggid Mishneh says, he might well collect it all by the Rambam. The Shach takes this as the main answer; the Kesef Mishneh has one of his own, that the borrower means to bind himself anew for the whole sum. Sources: Kessef Mishneh on Mishneh Torah, Sales 11:4:2; Ran on Nedarim 27b:7:1; Mishneh Torah, Sales 11:4; Mishneh Torah, Sales 11:5.
- **`l_rambam_forfeit_mortgage`** (Rambam (Mishneh Torah); raised by Maggid Mishneh (R. Vidal of Tolosa); outcome answered): `p_rambam_forfeit` (yesh in `deposit_forfeit`, per own words, maskana) [where holder is claimant] vs `p_rambam_mortgage` (ein in `field_mortgage`, per own words, maskana). The map records an answer. Features: recorded case values part the two ends on `question`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_rambam_forfeit`, {question} does not fit. In the whole reading of `p_rambam_mortgage`, {question} does not fit. Recorded answer: The rule needs the owner to have handed it over for the purpose of acquiring if the condition is met; the lender held the field already because of his loan. He also says that the Gemara may speak of a field the lender does not hold. Sources: Maggid Mishneh on Mishneh Torah, Sales 11:2:1; Mishneh Torah, Sales 11:4; Mishneh Torah, Creditor and Debtor 6:4.
- **`l_rambam_guarantor_cond`** (Rambam (Mishneh Torah); raised by Tur (R. Yaakov b. Asher); outcome answered): `p_rambam_guarantor_cond` (ein in `guarantor_condition`, per own words, maskana) vs `p_rambam_guarantor` (yesh in `guarantor`, per own words, maskana) [where benefit is trusted]. The map records an answer. Features: recorded case values part the two ends on `form`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rambam_guarantor_cond`, {form} does not fit. In the whole reading of `p_rambam_guarantor`, {form} does not fit. Recorded answer: An ordinary guarantor does not hang his obligation on anything else, and for the pleasure of being trusted he makes up his mind; here he hangs it on a condition, and relies on its not being met. Sources: Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 131:20; Beit Yosef, Choshen Mishpat 131:13:1; Mishneh Torah, Creditor and Debtor 25:8; Mishneh Torah, Creditor and Debtor 25:14; Mishneh Torah, Creditor and Debtor 25:2.
- **`l_rava_planter_best`** (Rava; raised by the Gemara; outcome answered): `p_rava_planter` (ein in `planter_loss`, per own words, maskana) [where amount is beyond] vs `p_rava_best` (yesh in `fallow_best`, per the Gemara, maskana) [where amount is loss]. The map records an answer. Features: recorded case values part the two ends on `amount`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rava_planter`, {amount} fits as recorded. In the whole reading of `p_rava_best`, {amount} fits as recorded. Recorded answer: There he pays only what was lost; here too the loss is deducted, and only the rest is an asmachta. Sources: Bava Metzia 109a:16; Bava Metzia 109a:15; Rashi on Bava Metzia 109a:15:3; Bava Metzia 104b:10.
- **`l_rava_thousand_best`** (Rava; raised by the Gemara; outcome answered): `p_rava_thousand` (ein in `fallow_thousand`, per own words, maskana) [where amount is beyond] vs `p_rava_best` (yesh in `fallow_best`, per the Gemara, maskana) [where amount is loss]. The map records an answer. Features: recorded case values part the two ends on `amount`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rava_thousand`, {amount} fits as recorded. In the whole reading of `p_rava_best`, {amount} fits as recorded. Recorded answer: To pay for what was lost is no exaggeration; a thousand zuz is. Sources: Bava Metzia 104b:10; Bava Metzia 104b:9; Bava Metzia 109a:16.
- **`l_sa_clause_compromise`** (Shulchan Arukh (R. Yosef Karo); raised by Shach (R. Shabtai HaKohen); outcome open): `p_sa_compromise` (yesh in `compromise_pledge`, per own words, maskana) [where form is clause/from_now] vs `p_sa_clause` (ein in `penalty_clause`, per own words, maskana). The map records it as left standing (teyuvta, open or teiku). Features: recorded case values part the two ends on `question`, `holder`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_sa_compromise`, {question, holder} (tested together) does not fit. In the whole reading of `p_sa_clause`, {question, holder} (tested together) does not fit. Recorded answer: He leaves it needing further study. Sources: Siftei Kohen on Shulchan Arukh, Choshen Mishpat 12:26:1; Shulchan Arukh, Choshen Mishpat 12:19; Shulchan Arukh, Choshen Mishpat 207:18; Shulchan Arukh, Choshen Mishpat 61:5.
- **`l_sa_fast_charity`** (Shulchan Arukh (R. Yosef Karo); raised by Magen Avraham (R. Avraham Gombiner); outcome answered): `p_sa_fast` (ein in `fast_vow`, per own words, contested) [plain-text condition, not read: 'where the condition is an optional matter ('דבר הרשות')'] vs `p_sa_charity` (yesh in `charity_vow`, per own words, maskana) [where question is vow]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `charity_vow.amount` = loss, `fast_vow.amount` = beyond (not recorded; other unrecorded values may also part them). Recorded answer: Offered only as possible ('ואפשר'): he writes 'there is one who says' to show that many dispute it, and so one should be strict and keep the fast. Sources: Magen Avraham 562:16; Shulchan Arukh, Orach Chayim 562:13; Shulchan Arukh, Yoreh De'ah 258:10; Shulchan Arukh, Choshen Mishpat 207:19.
- **`l_sa_guarantor_cond`** (Shulchan Arukh (R. Yosef Karo); raised by Tur (R. Yaakov b. Asher); outcome answered): `p_sa_guarantor_cond` (ein in `guarantor_condition`, per own words, maskana) vs `p_sa_guarantor` (yesh in `guarantor`, per own words, maskana) [where benefit is trusted]. The map records an answer. Features: recorded case values part the two ends on `form`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_sa_guarantor_cond`, {form} does not fit. In the whole reading of `p_sa_guarantor`, {form} does not fit. Recorded answer: An ordinary guarantor does not hang his obligation on anything else; here he hangs it on a condition, and relies on its not being met. Sources: Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 131:20; Shulchan Arukh, Choshen Mishpat 131:10; Shulchan Arukh, Choshen Mishpat 131:12; Shulchan Arukh, Choshen Mishpat 129:2.
- **`l_sa_surplus_general`** (Shulchan Arukh (R. Yosef Karo); raised by Shach (R. Shabtai HaKohen); outcome answered): `p_sa_surplus` (ein in `pledge_surplus`, per own words, maskana) vs `p_sa_from_now` (yesh in `from_now_general`, per own words, maskana) [where form is from_now]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `pledge_surplus.control` = chance (not recorded; other unrecorded values may also part them). Recorded answer: 'From now' helps only where the deal looks like a sale. To collect the debt and give the surplus as a gift is a fine, and does not look like a sale at all. Sources: Siftei Kohen on Shulchan Arukh, Choshen Mishpat 73:47:1; Shulchan Arukh, Choshen Mishpat 207:14; Shulchan Arukh, Choshen Mishpat 73:17.
- **`l_sa_surplus_whole`** (Shulchan Arukh (R. Yosef Karo); raised by Sma (Me'irat Einayim); outcome answered): `p_sa_surplus` (ein in `pledge_surplus`, per own words, maskana) vs `p_sa_from_now_field` (yesh in `field_from_now`, per own words, maskana) [where form is from_now]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `field_from_now.holder` = court (not recorded; other unrecorded values may also part them). Recorded answer: Here 'from now' was said only of the surplus. The collection of the debt itself is an asmachta, and so the surplus is one too. The Shach (73:47:1) rejects this; his own answer is on the link to the general rule. Sources: Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 73:44; Shulchan Arukh, Choshen Mishpat 73:17; Shulchan Arukh, Choshen Mishpat 207:9.
- **`l_tosafot_from_now`** (Tosafot; raised by Tosafot; outcome answered): `p_tosafot_from_now` (ein in `from_now_general`, per own words, maskana) vs `p_tosafot_from_now_field` (yesh in `field_from_now`, per own words, maskana) [where form is from_now, benefit is received]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `field_from_now.control` = chance (not recorded; other unrecorded values may also part them). Recorded answer: The pledge of a field is by way of sale. Sources: Tosafot on Nedarim 27b:8:1; Tosafot on Bava Metzia 66a:11:1.

## 3. Readings with clashing rows

15 readings with rows whose stances clash; 36 hold one stance throughout (or have one row).

### R. Yehuda (bar Ilai), as Maggid Mishneh (R. Vidal of Tolosa) reads it

Frame `r_yehuda/maggid_mishneh`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `holder`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {holder}: fits as recorded
- {question}: fits as recorded
- {benefit}: fits if filled (2 values): `bond_third_party.benefit` = received, `deposit_forfeit.benefit` = already

Rows: `p_yehuda_bond` (ein in `bond_third_party`, per the Gemara, maskana); `p_yehuda_forfeit_maggid` (yesh in `deposit_forfeit`, per Maggid Mishneh (R. Vidal of Tolosa), contested) [where holder is claimant].

Sources: Bava Batra 168a:13; Bava Batra 168a:14; Bava Metzia 117b:6; Maggid Mishneh on Mishneh Torah, Sales 11:4:1; Maggid Mishneh on Mishneh Torah, Sales 11:5:1; Maggid Mishneh on Mishneh Torah, Sales 11:2:1.

### R. Yehuda (bar Ilai), as Rav Ashi reads it

Frame `r_yehuda/rav_ashi`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `benefit`.
Under those features: fits if filled: `bond_third_party.benefit` = already.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {benefit}: fits if filled (1 value): `bond_third_party.benefit` = already
- {question}: fits as recorded
- {holder}: fits as recorded
- {control}: fits if filled (1 value): `guarantor.control` = chance
- {amount}: fits if filled (1 value): `guarantor.amount` = loss

Rows: `p_yehuda_bond` (ein in `bond_third_party`, per the Gemara, maskana); `p_yehuda_guarantor_ashi` (yesh in `guarantor`, per Rav Ashi, maskana) *(model-inferred)* [where benefit is trusted].

Sources: Bava Batra 168a:13; Bava Batra 168a:14; Bava Metzia 117b:6; Bava Batra 173b:14; Bava Batra 173b:15.

### R. Yehuda (bar Ilai), as Tosafot reads it

Frame `r_yehuda/tosafot`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `control`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {control}: fits as recorded
- {holder}: fits if filled (1 value): `dice.holder` = claimant *(degenerate)*
- {benefit}: fits if filled (3 values): `bond_third_party.benefit` = already, `deposit_double.benefit` = already, `dice.benefit` = received

Rows: `p_yehuda_bond` (ein in `bond_third_party`, per the Gemara, maskana); `p_yehuda_dice_tosafot` (yesh in `dice`, per Tosafot, maskana) [where control is chance]; `p_yehuda_double` (ein in `deposit_double`, per Tosafot, maskana).

Sources: Bava Batra 168a:13; Bava Batra 168a:14; Bava Metzia 117b:6; Tosafot on Eruvin 82a:4:1; Bava Metzia 48b:8; Tosafot on Sanhedrin 24b:19:1.

### Raavad (R. Avraham b. David), as Maggid Mishneh (R. Vidal of Tolosa) reads it

Frame `raavad/maggid_mishneh`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {question}: fits as recorded
- {holder}: fits as recorded
- {control}: fits if filled (1 value): `warranty_guarantor.control` = chance
- {amount}: fits if filled (1 value): `warranty_guarantor.amount` = loss
- {benefit}: fits if filled (2 values): `deposit_forfeit.benefit` = already, `warranty_guarantor.benefit` = received

Rows: `p_raavad_forfeit` (ein in `deposit_forfeit`, per Maggid Mishneh (R. Vidal of Tolosa), maskana); `p_raavad_warranty` (yesh in `warranty_guarantor`, per Maggid Mishneh (R. Vidal of Tolosa), maskana) [plain-text condition, not read: 'where he said it when the money was given'].

Sources: Maggid Mishneh on Mishneh Torah, Sales 11:4:1; Shulchan Arukh, Choshen Mishpat 207:11; Maggid Mishneh on Mishneh Torah, Creditor and Debtor 25:7:1.

### Rabbeinu Tam, as Tosafot reads it

Frame `rabbeinu_tam/tosafot`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {control}: fits if filled (1 value): `match_fine.control` = others
- {amount}: fits if filled (1 value): `match_fine.amount` = loss
- {form}: fits if filled (1 value): `match_fine.form` = bet_din
- {holder}: fits if filled (1 value): `dice.holder` = claimant
- {benefit}: fits if filled (2 values): `dice.benefit` = already, `match_fine.benefit` = received

Rows: `p_tam_dice_other` (yesh in `dice`, per Tosafot, maskana) [plain-text condition, not read: 'where the very purpose is that one or the other should win']; `p_tam_match` (ein in `match_fine`, per Tosafot, maskana).

Sources: Tosafot on Bava Metzia 74a:1:1; Tosafot on Eruvin 82a:4:1; Tosafot on Nedarim 27b:8:1.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 17 rows count, 70 clashing pairs. Features named in its rows' conditions: `form`, `benefit`, `holder`.
Under those features: fits if filled: `conditional_gift.benefit` = already, `deposit_double.benefit` = already, `fallow_best.benefit` = received, `fallow_thousand.benefit` = already, `field_mortgage.holder` = court, `match_fine.form` = bet_din, `planter_loss.holder` = court, `warranty_guarantor.benefit` = already.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {form, benefit}: fits if filled (11 values): `bond_third_party.benefit` = already, `conditional_gift.benefit` = already, `court_nothing_left.benefit` = received, `deposit_double.benefit` = already, `deposit_forfeit.benefit` = trusted, `fallow_best.benefit` = trusted, `fallow_thousand.benefit` = already, `kinyan_in_court.benefit` = already, `match_fine.form` = kinyan, `planter_loss.benefit` = already, `warranty_guarantor.benefit` = already
- {benefit, holder}: fits if filled (13 values): `conditional_gift.benefit` = already, `court_nothing_left.benefit` = already, `deposit_double.benefit` = already, `fallow_best.benefit` = received, `fallow_thousand.benefit` = already, `field_from_now.holder` = claimant, `field_mortgage.holder` = laid_out, `from_now_general.holder` = claimant, `guarantor_condition.benefit` = already, `match_fine.benefit` = already, `movables_lien.holder` = claimant, `planter_loss.holder` = laid_out, `warranty_guarantor.benefit` = already
- {question, control, amount}: fits if filled (10 values): `court_nothing_left.question` = vow, `field_from_now.control` = chance, `field_mortgage.control` = others, `from_now_general.amount` = loss, `guarantor.control` = chance, `guarantor_condition.control` = others, `match_fine.control` = others, `movables_lien.control` = chance, `planter_loss.control` = chance, `warranty_guarantor.control` = others
- {amount, holder}: fits if filled (11 values): `conditional_gift.amount` = beyond, `court_nothing_left.amount` = beyond, `field_from_now.holder` = claimant, `field_mortgage.holder` = laid_out, `from_now_general.amount` = loss, `guarantor.amount` = loss, `guarantor_condition.amount` = beyond, `match_fine.amount` = beyond, `movables_lien.amount` = loss, `planter_loss.holder` = laid_out, `warranty_guarantor.amount` = beyond
- {control, benefit}: fits if filled (16 values): `bond_third_party.benefit` = already, `court_nothing_left.control` = others, `deposit_double.benefit` = already, `deposit_forfeit.benefit` = received, `fallow_best.benefit` = received, `fallow_thousand.benefit` = already, `field_from_now.control` = chance, `field_mortgage.control` = others, `from_now_general.benefit` = received, `guarantor.control` = chance, `guarantor_condition.control` = others, `kinyan_in_court.benefit` = received, `match_fine.control` = others, `movables_lien.control` = chance, `planter_loss.control` = others, `warranty_guarantor.control` = others

Rows: `p_rambam_best` (yesh in `fallow_best`, per own words, maskana) [plain-text condition, not read: 'where he did not set a fixed sum ('שלא פסק על עצמו דבר קצוב')']; `p_rambam_bond` (ein in `bond_third_party`, per own words, maskana); `p_rambam_court` (yesh in `kinyan_in_court`, per own words, maskana) [where form is bet_din, holder is court]; `p_rambam_court_any` (ein in `court_nothing_left`, per own words, maskana) *(model-inferred)*; `p_rambam_double` (ein in `deposit_double`, per own words, maskana); `p_rambam_forfeit` (yesh in `deposit_forfeit`, per own words, maskana) [where holder is claimant]; `p_rambam_from_now` (yesh in `from_now_general`, per own words, maskana) [where form is from_now]; `p_rambam_from_now_field` (yesh in `field_from_now`, per own words, maskana) [where form is from_now]; `p_rambam_gift` (ein in `conditional_gift`, per own words, maskana) [where form is bare/kinyan]; `p_rambam_guarantor` (yesh in `guarantor`, per own words, maskana) [where benefit is trusted]; `p_rambam_guarantor_cond` (ein in `guarantor_condition`, per own words, maskana); `p_rambam_lien` (yesh in `movables_lien`, per own words, maskana) [where form is clause]; `p_rambam_match` (ein in `match_fine`, per own words, maskana) *(model-inferred)*; `p_rambam_mortgage` (ein in `field_mortgage`, per own words, maskana); `p_rambam_planter` (ein in `planter_loss`, per own words, maskana); `p_rambam_thousand` (ein in `fallow_thousand`, per own words, maskana) [plain-text condition, not read: 'where he set a fixed sum ('דבר קצוב')']; `p_rambam_warranty` (ein in `warranty_guarantor`, per own words, maskana).

Sources: Mishneh Torah, Hiring 8:13; Mishneh Torah, Sales 11:5; Mishneh Torah, Sales 11:13; Mishneh Torah, Sales 11:14; Mishneh Torah, Sales 11:4; Mishneh Torah, Sales 11:7; Mishneh Torah, Creditor and Debtor 6:4; Mishneh Torah, Sales 11:2; Mishneh Torah, Sales 11:3; Mishneh Torah, Sales 11:6; Mishneh Torah, Creditor and Debtor 25:8; Maggid Mishneh on Mishneh Torah, Sales 11:13:1; Mishneh Torah, Creditor and Debtor 25:2; Mishneh Torah, Creditor and Debtor 25:14; Mishneh Torah, Creditor and Debtor 18:2; Mishneh Torah, Sales 11:18; Mishneh Torah, Hiring 10:6; Mishneh Torah, Creditor and Debtor 25:7.

### Rambam (Mishneh Torah), as Vilna Gaon (Be'ur HaGra) reads it

Frame `rambam/gra`. 18 rows count, 77 clashing pairs. Features named in its rows' conditions: `form`, `benefit`, `holder`.
Under those features: fits if filled: `conditional_gift.benefit` = already, `deposit_double.benefit` = already, `dice.holder` = court, `fallow_best.benefit` = received, `fallow_thousand.benefit` = already, `field_mortgage.holder` = court, `match_fine.form` = bet_din, `planter_loss.holder` = court, `warranty_guarantor.benefit` = already.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {form, benefit}: fits if filled (12 values): `bond_third_party.benefit` = already, `conditional_gift.benefit` = already, `court_nothing_left.benefit` = received, `deposit_double.benefit` = already, `deposit_forfeit.benefit` = trusted, `dice.benefit` = already, `fallow_best.benefit` = trusted, `fallow_thousand.benefit` = already, `kinyan_in_court.benefit` = already, `match_fine.form` = kinyan, `planter_loss.benefit` = already, `warranty_guarantor.benefit` = already
- {benefit, holder}: fits if filled (14 values): `conditional_gift.benefit` = already, `court_nothing_left.benefit` = already, `deposit_double.benefit` = already, `dice.holder` = laid_out, `fallow_best.benefit` = received, `fallow_thousand.benefit` = already, `field_from_now.holder` = claimant, `field_mortgage.holder` = laid_out, `from_now_general.holder` = claimant, `guarantor_condition.benefit` = already, `match_fine.benefit` = already, `movables_lien.holder` = claimant, `planter_loss.holder` = laid_out, `warranty_guarantor.benefit` = already
- {question, control, amount}: fits if filled (10 values): `court_nothing_left.question` = vow, `field_from_now.control` = chance, `field_mortgage.control` = others, `from_now_general.amount` = loss, `guarantor.control` = others, `guarantor_condition.control` = chance, `match_fine.control` = chance, `movables_lien.control` = chance, `planter_loss.control` = chance, `warranty_guarantor.control` = chance
- {amount, holder}: fits if filled (12 values): `conditional_gift.amount` = beyond, `court_nothing_left.amount` = beyond, `dice.holder` = laid_out, `field_from_now.holder` = claimant, `field_mortgage.holder` = laid_out, `from_now_general.amount` = loss, `guarantor.amount` = loss, `guarantor_condition.amount` = beyond, `match_fine.amount` = beyond, `movables_lien.amount` = loss, `planter_loss.holder` = laid_out, `warranty_guarantor.amount` = beyond
- {control, benefit}: fits if filled (16 values): `bond_third_party.benefit` = already, `court_nothing_left.control` = chance, `deposit_double.benefit` = already, `deposit_forfeit.benefit` = received, `fallow_best.benefit` = received, `fallow_thousand.benefit` = already, `field_from_now.control` = others, `field_mortgage.control` = chance, `from_now_general.benefit` = received, `guarantor.control` = others, `guarantor_condition.control` = chance, `kinyan_in_court.benefit` = received, `match_fine.control` = chance, `movables_lien.control` = others, `planter_loss.control` = chance, `warranty_guarantor.control` = chance

Rows: `p_rambam_best` (yesh in `fallow_best`, per own words, maskana) [plain-text condition, not read: 'where he did not set a fixed sum ('שלא פסק על עצמו דבר קצוב')']; `p_rambam_bond` (ein in `bond_third_party`, per own words, maskana); `p_rambam_court` (yesh in `kinyan_in_court`, per own words, maskana) [where form is bet_din, holder is court]; `p_rambam_court_any` (ein in `court_nothing_left`, per own words, maskana) *(model-inferred)*; `p_rambam_dice_gra` (ein in `dice`, per Vilna Gaon (Be'ur HaGra), contested); `p_rambam_double` (ein in `deposit_double`, per own words, maskana); `p_rambam_forfeit` (yesh in `deposit_forfeit`, per own words, maskana) [where holder is claimant]; `p_rambam_from_now` (yesh in `from_now_general`, per own words, maskana) [where form is from_now]; `p_rambam_from_now_field` (yesh in `field_from_now`, per own words, maskana) [where form is from_now]; `p_rambam_gift` (ein in `conditional_gift`, per own words, maskana) [where form is bare/kinyan]; `p_rambam_guarantor` (yesh in `guarantor`, per own words, maskana) [where benefit is trusted]; `p_rambam_guarantor_cond` (ein in `guarantor_condition`, per own words, maskana); `p_rambam_lien` (yesh in `movables_lien`, per own words, maskana) [where form is clause]; `p_rambam_match` (ein in `match_fine`, per own words, maskana) *(model-inferred)*; `p_rambam_mortgage` (ein in `field_mortgage`, per own words, maskana); `p_rambam_planter` (ein in `planter_loss`, per own words, maskana); `p_rambam_thousand` (ein in `fallow_thousand`, per own words, maskana) [plain-text condition, not read: 'where he set a fixed sum ('דבר קצוב')']; `p_rambam_warranty` (ein in `warranty_guarantor`, per own words, maskana).

Sources: Mishneh Torah, Hiring 8:13; Mishneh Torah, Sales 11:5; Mishneh Torah, Sales 11:13; Mishneh Torah, Sales 11:14; Beur HaGra on Shulchan Arukh, Choshen Mishpat 207:36; Mishneh Torah, Sales 11:4; Mishneh Torah, Sales 11:7; Mishneh Torah, Creditor and Debtor 6:4; Mishneh Torah, Sales 11:2; Mishneh Torah, Sales 11:3; Mishneh Torah, Sales 11:6; Mishneh Torah, Creditor and Debtor 25:8; Maggid Mishneh on Mishneh Torah, Sales 11:13:1; Mishneh Torah, Creditor and Debtor 25:2; Mishneh Torah, Creditor and Debtor 25:14; Mishneh Torah, Creditor and Debtor 18:2; Mishneh Torah, Sales 11:18; Mishneh Torah, Hiring 10:6; Mishneh Torah, Creditor and Debtor 25:7.

### Rav Ashi, plain reading

Frame `rav_ashi/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `control`, `benefit`.
Under those features: fits if filled: `guarantor.control` = chance.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {control}: fits if filled (1 value): `guarantor.control` = chance *(degenerate)*
- {benefit}: fits if filled (2 values): `fallow_best.benefit` = received, `wine_agent.benefit` = already *(degenerate)*

Rows: `p_ashi_best` (yesh in `fallow_best`, per the Gemara, maskana) [where control is own]; `p_ashi_guarantor` (yesh in `guarantor`, per own words, maskana) [where benefit is trusted]; `p_ashi_wine` (ein in `wine_agent`, per own words, maskana) [where control is others].

Sources: Bava Metzia 73b:12; Bava Batra 173b:14; Bava Batra 173b:15; Bava Metzia 73b:11; Bava Metzia 74a:1.

### Rav Huna, plain reading

Frame `rav_huna/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `benefit`.
Under those features: fits if filled: `court_rights.benefit` = received.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {benefit}: fits if filled (1 value): `court_rights.benefit` = received
- {control}: fits if filled (2 values): `field_after_loan.control` = chance, `field_mortgage.control` = others *(degenerate)*
- {holder}: fits if filled (2 values): `field_after_loan.holder` = claimant, `field_mortgage.holder` = court

Rows: `p_huna_after` (ein in `field_after_loan`, per own words, maskana); `p_huna_court` (yesh in `court_rights`, per own words, maskana) [plain-text condition, not read: 'where he said that his rights are void ('דאמר לבטלן זכותיה')']; `p_huna_mortgage` (yesh in `field_mortgage`, per own words, maskana) [where benefit is received].

Sources: Bava Metzia 66a:7; Nedarim 27a:6; Nedarim 27b:4; Nedarim 27b:7.

### Rava, plain reading

Frame `rava/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `amount`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {amount}: fits as recorded
- {benefit}: fits if filled (3 values): `fallow_best.benefit` = already, `fallow_thousand.benefit` = received, `planter_loss.benefit` = received

Rows: `p_rava_best` (yesh in `fallow_best`, per the Gemara, maskana) [where amount is loss]; `p_rava_planter` (ein in `planter_loss`, per own words, maskana) [where amount is beyond]; `p_rava_thousand` (ein in `fallow_thousand`, per own words, maskana) [where amount is beyond].

Sources: Bava Metzia 104b:10; Bava Metzia 109a:16; Bava Metzia 109a:15; Rashi on Bava Metzia 109a:15:3; Bava Metzia 104b:9.

### Rema (R. Moshe Isserles), plain reading

Frame `rema/plain`. 15 rows count, 54 clashing pairs. Features named in its rows' conditions: `question`, `control`, `amount`, `form`, `holder`.
Under those features: fits if filled: `borrower_signs.control` = chance, `handed_over.question` = forfeit, `mortgage_collect.control` = chance, `warranty_guarantor.control` = chance.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {control, amount}: fits if filled (9 values): `borrower_signs.control` = chance, `charity_vow.amount` = loss, `court_nothing_left.control` = chance, `from_now_general.amount` = beyond, `guarantor_condition.control` = chance, `handed_over.control` = others, `match_fine.control` = chance, `mortgage_collect.control` = chance, `warranty_guarantor.control` = chance
- {benefit}: fits if filled (13 values): `charity_vow.benefit` = received, `conditional_gift.benefit` = already, `court_nothing_left.benefit` = received, `deposit_forfeit.benefit` = already, `dice.benefit` = received, `fallow_best.benefit` = received, `fallow_thousand.benefit` = already, `from_now_general.benefit` = already, `guarantor_condition.benefit` = received, `handed_over.benefit` = already, `match_fine.benefit` = received, `warranty_guarantor.benefit` = received, `wine_agent.benefit` = already

Rows: `p_rema_best` (yesh in `fallow_best`, per own words, maskana) [where control is own, amount is loss]; `p_rema_charity` (yesh in `charity_vow`, per own words, maskana) [where question is vow]; `p_rema_collect` (yesh in `mortgage_collect`, per own words, maskana) [plain-text condition, not read: 'where he said that there would be no payment but from this']; `p_rema_court_any` (yesh in `court_nothing_left`, per own words, maskana) [where form is bet_din]; `p_rema_dice` (yesh in `dice`, per own words, maskana) [where holder is laid_out]; `p_rema_forfeit` (ein in `deposit_forfeit`, per own words, contested); `p_rema_from_now` (ein in `from_now_general`, per own words, contested); `p_rema_gift` (ein in `conditional_gift`, per own words, maskana) [where control is recipient]; `p_rema_guarantor_cond` (yesh in `guarantor_condition`, per own words, contested); `p_rema_handed` (ein in `handed_over`, per own words, contested); `p_rema_match` (yesh in `match_fine`, per own words, maskana) [where form is kinyan]; `p_rema_signs` (yesh in `borrower_signs`, per own words, maskana) [plain-text condition, not read: 'where he insisted at the start on pledging only this land']; `p_rema_thousand` (ein in `fallow_thousand`, per own words, maskana) [where amount is beyond]; `p_rema_warranty` (yesh in `warranty_guarantor`, per own words, maskana) [plain-text condition, not read: 'where he said it when the money was given']; `p_rema_wine` (ein in `wine_agent`, per own words, maskana) [where control is others].

Sources: Shulchan Arukh, Choshen Mishpat 207:13; Shulchan Arukh, Choshen Mishpat 207:19; Shulchan Arukh, Choshen Mishpat 207:9; Shulchan Arukh, Choshen Mishpat 55:1; Shulchan Arukh, Choshen Mishpat 207:15; Shulchan Arukh, Choshen Mishpat 370:3; Shulchan Arukh, Choshen Mishpat 207:11; Shulchan Arukh, Choshen Mishpat 207:14; Shulchan Arukh, Choshen Mishpat 131:10; Shulchan Arukh, Choshen Mishpat 131:12; Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 131:19; Shulchan Arukh, Choshen Mishpat 207:10; Shulchan Arukh, Even HaEzer 50:6; Shulchan Arukh, Choshen Mishpat 207:16; Shulchan Arukh, Choshen Mishpat 131:9.

### Rema (R. Moshe Isserles), as Sma (Me'irat Einayim) reads it

Frame `rema/sma`. 15 rows count, 54 clashing pairs. Features named in its rows' conditions: `question`, `control`, `amount`, `form`, `holder`.
Under those features: fits if filled: `borrower_signs.control` = chance, `handed_over.question` = forfeit, `mortgage_collect.control` = chance, `warranty_guarantor.control` = chance.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {control, amount}: fits if filled (9 values): `borrower_signs.control` = chance, `charity_vow.amount` = loss, `court_nothing_left.control` = chance, `from_now_general.amount` = beyond, `guarantor_condition.control` = chance, `handed_over.control` = others, `match_fine.control` = chance, `mortgage_collect.control` = chance, `warranty_guarantor.control` = chance
- {benefit}: fits if filled (13 values): `charity_vow.benefit` = received, `conditional_gift.benefit` = already, `court_nothing_left.benefit` = received, `deposit_forfeit.benefit` = already, `dice.benefit` = received, `fallow_best.benefit` = received, `fallow_thousand.benefit` = already, `from_now_general.benefit` = already, `guarantor_condition.benefit` = received, `handed_over.benefit` = already, `match_fine.benefit` = received, `warranty_guarantor.benefit` = received, `wine_agent.benefit` = already

Rows: `p_rema_best` (yesh in `fallow_best`, per own words, maskana) [where control is own, amount is loss]; `p_rema_charity` (yesh in `charity_vow`, per own words, maskana) [where question is vow]; `p_rema_collect` (yesh in `mortgage_collect`, per own words, maskana) [plain-text condition, not read: 'where he said that there would be no payment but from this']; `p_rema_court_any` (yesh in `court_nothing_left`, per own words, maskana) [where form is bet_din]; `p_rema_dice` (yesh in `dice`, per own words, maskana) [where holder is laid_out]; `p_rema_forfeit` (ein in `deposit_forfeit`, per own words, contested); `p_rema_from_now` (ein in `from_now_general`, per own words, contested); `p_rema_gift` (ein in `conditional_gift`, per own words, maskana) [where control is recipient]; `p_rema_guarantor_cond` (yesh in `guarantor_condition`, per own words, contested); `p_rema_handed` (ein in `handed_over`, per own words, contested); `p_rema_match` (yesh in `match_fine`, per own words, maskana) [where form is kinyan]; `p_rema_signs` (yesh in `borrower_signs`, per own words, maskana) [plain-text condition, not read: 'where he insisted at the start on pledging only this land']; `p_rema_thousand` (ein in `fallow_thousand`, per own words, maskana) [where amount is beyond]; `p_rema_warranty` (yesh in `warranty_guarantor`, per own words, maskana) [plain-text condition, not read: 'where he said it when the money was given']; `p_rema_wine` (ein in `wine_agent`, per own words, maskana) [where control is others].

Sources: Shulchan Arukh, Choshen Mishpat 207:13; Shulchan Arukh, Choshen Mishpat 207:19; Shulchan Arukh, Choshen Mishpat 207:9; Shulchan Arukh, Choshen Mishpat 55:1; Shulchan Arukh, Choshen Mishpat 207:15; Shulchan Arukh, Choshen Mishpat 370:3; Shulchan Arukh, Choshen Mishpat 207:11; Shulchan Arukh, Choshen Mishpat 207:14; Shulchan Arukh, Choshen Mishpat 131:10; Shulchan Arukh, Choshen Mishpat 131:12; Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 131:19; Shulchan Arukh, Choshen Mishpat 207:10; Shulchan Arukh, Even HaEzer 50:6; Shulchan Arukh, Choshen Mishpat 207:16; Shulchan Arukh, Choshen Mishpat 131:9.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 22 rows count, 117 clashing pairs. Features named in its rows' conditions: `question`, `form`, `benefit`, `holder`.
Under those features: fits if filled: `charity_vow.benefit` = already, `deposit_double.benefit` = already, `fallow_best.benefit` = received, `fallow_thousand.benefit` = already, `fast_vow.benefit` = received, `field_from_now.holder` = court, `from_now_general.benefit` = already, `match_fine.form` = bet_din, `movables_lien.benefit` = already, `planter_loss.holder` = court, `warranty_guarantor.benefit` = already.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {benefit, holder}: fits if filled (19 values): `bond_third_party.benefit` = already, `charity_vow.holder` = court, `compromise_pledge.benefit` = received, `conditional_gift.benefit` = already, `court_nothing_left.benefit` = already, `deposit_double.benefit` = already, `deposit_forfeit.benefit` = already, `fallow_best.benefit` = received, `fallow_thousand.benefit` = already, `fast_vow.holder` = laid_out, `field_from_now.holder` = court, `field_mortgage.holder` = claimant, `from_now_general.holder` = court, `guarantor_condition.benefit` = already, `match_fine.benefit` = already, `movables_lien.holder` = court, `penalty_clause.benefit` = already, `planter_loss.holder` = laid_out, `warranty_guarantor.benefit` = already
- {amount, form, holder}: fits if filled (11 values): `charity_vow.holder` = claimant, `conditional_gift.amount` = beyond, `fast_vow.holder` = court, `field_from_now.holder` = court, `field_mortgage.holder` = court, `from_now_general.amount` = loss, `guarantor.amount` = loss, `match_fine.amount` = beyond, `movables_lien.holder` = court, `planter_loss.holder` = court, `warranty_guarantor.amount` = beyond
- {question, amount, holder}: fits if filled (13 values): `charity_vow.amount` = beyond, `court_nothing_left.question` = forfeit, `fast_vow.amount` = loss, `field_from_now.holder` = court, `field_mortgage.holder` = claimant, `from_now_general.holder` = court, `guarantor.amount` = loss, `guarantor_condition.amount` = beyond, `match_fine.amount` = beyond, `movables_lien.holder` = court, `penalty_clause.amount` = beyond, `planter_loss.holder` = laid_out, `warranty_guarantor.amount` = beyond
- {question, control, amount}: fits if filled (15 values): `charity_vow.amount` = beyond, `compromise_pledge.control` = others, `court_nothing_left.control` = recipient, `fast_vow.amount` = loss, `field_from_now.control` = chance, `field_mortgage.control` = others, `from_now_general.amount` = loss, `guarantor.control` = chance, `guarantor_condition.control` = others, `match_fine.control` = others, `movables_lien.control` = chance, `penalty_clause.control` = others, `planter_loss.control` = chance, `pledge_surplus.control` = others, `warranty_guarantor.control` = others
- {control, amount, holder}: fits if filled (15 values): `charity_vow.holder` = claimant, `compromise_pledge.control` = chance, `court_nothing_left.control` = others, `fast_vow.holder` = laid_out, `field_from_now.holder` = court, `field_mortgage.holder` = laid_out, `from_now_general.holder` = claimant, `guarantor.control` = chance, `guarantor_condition.control` = others, `match_fine.control` = others, `movables_lien.holder` = court, `penalty_clause.control` = others, `planter_loss.holder` = laid_out, `pledge_surplus.control` = chance, `warranty_guarantor.control` = others
- {control, benefit}: fits if filled (21 values): `bond_third_party.benefit` = already, `charity_vow.benefit` = received, `compromise_pledge.control` = chance, `court_nothing_left.control` = others, `deposit_double.benefit` = already, `deposit_forfeit.benefit` = received, `fallow_best.benefit` = received, `fallow_thousand.benefit` = already, `fast_vow.benefit` = already, `field_from_now.control` = chance, `field_mortgage.control` = others, `from_now_general.benefit` = received, `guarantor.control` = chance, `guarantor_condition.control` = others, `kinyan_in_court.benefit` = received, `match_fine.control` = others, `movables_lien.control` = chance, `penalty_clause.control` = others, `planter_loss.control` = others, `pledge_surplus.control` = others, `warranty_guarantor.control` = others

Rows: `p_sa_best` (yesh in `fallow_best`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'only as much as the field could have yielded ('אלא נותן כפי מה שראויה לעשות בלבד')']; `p_sa_bond` (ein in `bond_third_party`, per own words, maskana); `p_sa_charity` (yesh in `charity_vow`, per own words, maskana) [where question is vow]; `p_sa_clause` (ein in `penalty_clause`, per own words, maskana); `p_sa_compromise` (yesh in `compromise_pledge`, per own words, maskana) [where form is clause/from_now]; `p_sa_court` (yesh in `kinyan_in_court`, per own words, maskana) [where form is bet_din, holder is court]; `p_sa_court_any` (ein in `court_nothing_left`, per own words, maskana) *(model-inferred)*; `p_sa_double` (ein in `deposit_double`, per own words, maskana); `p_sa_fast` (ein in `fast_vow`, per own words, contested) [plain-text condition, not read: 'where the condition is an optional matter ('דבר הרשות')']; `p_sa_forfeit` (yesh in `deposit_forfeit`, per own words, maskana) [where holder is claimant]; `p_sa_from_now` (yesh in `from_now_general`, per own words, maskana) [where form is from_now]; `p_sa_from_now_field` (yesh in `field_from_now`, per own words, maskana) [where form is from_now]; `p_sa_gift` (ein in `conditional_gift`, per own words, maskana); `p_sa_guarantor` (yesh in `guarantor`, per own words, maskana) [where benefit is trusted]; `p_sa_guarantor_cond` (ein in `guarantor_condition`, per own words, maskana); `p_sa_lien` (yesh in `movables_lien`, per own words, maskana) [where form is clause/from_now]; `p_sa_match` (ein in `match_fine`, per own words, maskana) *(model-inferred)*; `p_sa_mortgage` (ein in `field_mortgage`, per own words, maskana); `p_sa_planter` (ein in `planter_loss`, per own words, maskana); `p_sa_surplus` (ein in `pledge_surplus`, per own words, maskana); `p_sa_thousand` (ein in `fallow_thousand`, per own words, maskana); `p_sa_warranty` (ein in `warranty_guarantor`, per own words, maskana).

Sources: Shulchan Arukh, Choshen Mishpat 328:2; Shulchan Arukh, Choshen Mishpat 55:1; Shulchan Arukh, Choshen Mishpat 207:12; Shulchan Arukh, Yoreh De'ah 258:10; Shulchan Arukh, Choshen Mishpat 207:19; Shulchan Arukh, Choshen Mishpat 207:18; Shulchan Arukh, Choshen Mishpat 61:5; Shulchan Arukh, Choshen Mishpat 12:19; Shulchan Arukh, Choshen Mishpat 207:15; Shulchan Arukh, Choshen Mishpat 207:11; Shulchan Arukh, Orach Chayim 562:13; Shulchan Arukh, Choshen Mishpat 207:14; Shulchan Arukh, Choshen Mishpat 207:9; Shulchan Arukh, Choshen Mishpat 73:17; Shulchan Arukh, Choshen Mishpat 207:13; Shulchan Arukh, Choshen Mishpat 207:2; Shulchan Arukh, Choshen Mishpat 129:2; Shulchan Arukh, Choshen Mishpat 131:10; Shulchan Arukh, Choshen Mishpat 131:12; Shulchan Arukh, Choshen Mishpat 113:1; Shulchan Arukh, Choshen Mishpat 60:1; Shulchan Arukh, Even HaEzer 50:6; Shulchan Arukh, Choshen Mishpat 207:16; Shulchan Arukh, Choshen Mishpat 330:2; Shulchan Arukh, Choshen Mishpat 131:9.

### Tosafot, plain reading

Frame `tosafot/plain`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `form`, `benefit`, `holder`.
Under those features: fits if filled: `from_now_general.benefit` = already.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {form, holder}: fits if filled (2 values): `field_from_now.holder` = claimant, `from_now_general.holder` = court *(degenerate)*
- {benefit}: fits if filled (4 values): `court_nothing_left.benefit` = received, `dice.benefit` = received, `dice_credit.benefit` = already, `from_now_general.benefit` = already
- {control, holder}: fits if filled (2 values): `court_nothing_left.control` = others, `field_from_now.control` = others
- {question, holder}: fits if filled (3 values): `court_nothing_left.question` = forfeit, `field_from_now.holder` = claimant, `from_now_general.holder` = court *(degenerate)*
- {amount, holder}: fits if filled (3 values): `court_nothing_left.amount` = loss, `field_from_now.holder` = claimant, `from_now_general.holder` = court

Rows: `p_tosafot_court_any` (yesh in `court_nothing_left`, per own words, maskana) [where form is bet_din]; `p_tosafot_credit` (ein in `dice_credit`, per own words, contested) [where form is bare/kinyan]; `p_tosafot_dice` (yesh in `dice`, per own words, maskana) [where holder is laid_out]; `p_tosafot_from_now` (ein in `from_now_general`, per own words, maskana); `p_tosafot_from_now_field` (yesh in `field_from_now`, per own words, maskana) [where form is from_now, benefit is received].

Sources: Tosafot on Bava Metzia 66a:11:1; Tosafot on Sanhedrin 24b:19:1; Tosafot on Nedarim 27b:8:1.

### Tosafot, as Vilna Gaon (Be'ur HaGra) reads it

Frame `tosafot/gra`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `form`, `benefit`, `holder`.
Under those features: fits if filled: `from_now_general.benefit` = already.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {holder}: fits if filled (2 values): `field_from_now.holder` = court, `from_now_general.holder` = claimant *(degenerate)*
- {benefit}: fits if filled (3 values): `court_nothing_left.benefit` = received, `dice.benefit` = received, `from_now_general.benefit` = already
- {control}: fits if filled (2 values): `court_nothing_left.control` = chance, `field_from_now.control` = chance
- {amount}: fits if filled (2 values): `court_nothing_left.amount` = beyond, `from_now_general.amount` = loss

Rows: `p_tosafot_court_any` (yesh in `court_nothing_left`, per own words, maskana) [where form is bet_din]; `p_tosafot_dice` (yesh in `dice`, per own words, maskana) [where holder is laid_out]; `p_tosafot_from_now` (ein in `from_now_general`, per own words, maskana); `p_tosafot_from_now_field` (yesh in `field_from_now`, per own words, maskana) [where form is from_now, benefit is received].

Sources: Tosafot on Bava Metzia 66a:11:1; Tosafot on Sanhedrin 24b:19:1; Tosafot on Nedarim 27b:8:1.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `bond_third_party.benefit` | already | 4 | `r_yehuda/rav_ashi`, `rambam/plain`, `rambam/gra`, `shulchan_arukh/plain` |
| `charity_vow.amount` | loss | 3 | `rema/plain`, `rema/sma`, `l_sa_fast_charity` |
| `conditional_gift.benefit` | already | 3 | `rambam/plain`, `rambam/gra`, `shulchan_arukh/plain` |
| `deposit_double.benefit` | already | 3 | `rambam/plain`, `rambam/gra`, `shulchan_arukh/plain` |
| `fallow_thousand.benefit` | already | 3 | `rambam/plain`, `rambam/gra`, `shulchan_arukh/plain` |
| `field_from_now.holder` | court | 3 | `shulchan_arukh/plain`, `tosafot/gra`, `l_sa_surplus_whole` |
| `warranty_guarantor.benefit` | already | 3 | `rambam/plain`, `rambam/gra`, `shulchan_arukh/plain` |
| `borrower_signs.control` | chance | 2 | `rema/plain`, `rema/sma` |
| `court_nothing_left.benefit` | received | 2 | `rambam/plain`, `rambam/gra` |
| `court_nothing_left.control` | chance | 2 | `rema/plain`, `rema/sma` |
| `deposit_forfeit.benefit` | trusted | 2 | `rambam/plain`, `rambam/gra` |
| `fallow_best.benefit` | trusted | 2 | `rambam/plain`, `rambam/gra` |
| `from_now_general.amount` | beyond | 2 | `rema/plain`, `rema/sma` |
| `from_now_general.holder` | court | 2 | `shulchan_arukh/plain`, `tosafot/plain` |
| `guarantor_condition.control` | chance | 2 | `rema/plain`, `rema/sma` |
| `handed_over.control` | others | 2 | `rema/plain`, `rema/sma` |
| `kinyan_in_court.benefit` | already | 2 | `rambam/plain`, `rambam/gra` |
| `match_fine.control` | chance | 2 | `rema/plain`, `rema/sma` |
| `match_fine.form` | kinyan | 2 | `rambam/plain`, `rambam/gra` |
| `mortgage_collect.control` | chance | 2 | `rema/plain`, `rema/sma` |
| `planter_loss.benefit` | already | 2 | `rambam/plain`, `rambam/gra` |
| `warranty_guarantor.control` | chance | 2 | `rema/plain`, `rema/sma` |
| `charity_vow.holder` | court | 1 | `shulchan_arukh/plain` |
| `compromise_pledge.benefit` | received | 1 | `shulchan_arukh/plain` |
| `court_nothing_left.benefit` | already | 1 | `shulchan_arukh/plain` |
| `court_rights.benefit` | received | 1 | `rav_huna/plain` |
| `deposit_forfeit.benefit` | already | 1 | `shulchan_arukh/plain` |
| `dice.benefit` | already | 1 | `rambam/gra` |
| `fallow_best.benefit` | received | 1 | `shulchan_arukh/plain` |
| `fast_vow.amount` | beyond | 1 | `l_sa_fast_charity` |
| `fast_vow.holder` | laid_out | 1 | `shulchan_arukh/plain` |
| `field_from_now.control` | chance | 1 | `l_tosafot_from_now` |
| `field_from_now.holder` | claimant | 1 | `tosafot/plain` |
| `field_mortgage.holder` | claimant | 1 | `shulchan_arukh/plain` |
| `from_now_general.holder` | claimant | 1 | `tosafot/gra` |
| `guarantor.control` | chance | 1 | `rav_ashi/plain` |
| `guarantor_condition.benefit` | already | 1 | `shulchan_arukh/plain` |
| `match_fine.benefit` | already | 1 | `shulchan_arukh/plain` |
| `match_fine.control` | others | 1 | `rabbeinu_tam/tosafot` |
| `movables_lien.holder` | court | 1 | `shulchan_arukh/plain` |
| `penalty_clause.benefit` | already | 1 | `shulchan_arukh/plain` |
| `planter_loss.holder` | laid_out | 1 | `shulchan_arukh/plain` |
| `pledge_surplus.control` | chance | 1 | `l_sa_surplus_general` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_huna_court_assumed` (ein in `court_rights`, per the Gemara, deflected) [plain-text condition, not read: 'as long as this is taken for an ordinary asmachta'] in `rav_huna/plain #p_huna_court_assumed` (tested on the features that reading names: `benefit`): conflicts with that reading unless unknown values are filled: `court_rights.benefit` = already. Sources: Nedarim 27b:4.
- `p_nachman_after_first` (yesh in `field_after_loan`, per own words, rejected) in `rav_nachman/plain` (the reading names no feature, so tested on the whole schema: `question`, `control`, `amount`, `form`, `benefit`, `holder`): fits with the other rows of that reading. Sources: Bava Metzia 66a:7.
- `p_nachman_in_time` (yesh in `borrower_signs`, per The sages of Nehardea, rejected) [plain-text condition, not read: 'once the day has come ('בזמניה')'] in `rav_nachman/nehardai` (the reading names no feature, so tested on the whole schema: `question`, `control`, `amount`, `form`, `benefit`, `holder`): conflicts with that reading unless unknown values are filled: `borrower_signs.control` = chance, `field_mortgage.control` = others. Sources: Bava Metzia 66b:2; Bava Metzia 66b:3.
- `p_nachman_in_time_ashi` (yesh in `borrower_signs`, per Rav Ashi, rejected) [plain-text condition, not read: 'where he met him before the day and told him to acquire it'] in `rav_nachman/rav_ashi` (the reading names no feature, so tested on the whole schema: `question`, `control`, `amount`, `form`, `benefit`, `holder`): conflicts with that reading unless unknown values are filled: `borrower_signs.control` = chance, `field_mortgage.control` = others. Sources: Bava Metzia 66b:4; Bava Metzia 66b:5.
- `p_nachman_mortgage_first` (yesh in `field_mortgage`, per own words, rejected) in `rav_nachman/plain` (the reading names no feature, so tested on the whole schema: `question`, `control`, `amount`, `form`, `benefit`, `holder`): fits with the other rows of that reading. Sources: Bava Metzia 66a:7; Bava Metzia 66a:11.
- `p_papa_beer` (yesh in `borrower_signs`, per own words, rejected) [plain-text condition, not read: 'where he is found drinking, and not looking for money'] in `rav_papa/plain` (the reading names no feature, so tested on the whole schema: `question`, `control`, `amount`, `form`, `benefit`, `holder`): fits with the other rows of that reading. Sources: Bava Metzia 66b:6; Bava Metzia 66b:7.
- `p_papa_collect_first` (yesh in `mortgage_collect`, per own words, rejected) in `rav_papa/plain` (the reading names no feature, so tested on the whole schema: `question`, `control`, `amount`, `form`, `benefit`, `holder`): fits with the other rows of that reading. Sources: Bava Metzia 66b:9.
- `p_papa_wine` (yesh in `debt_wine`, per own words, rejected) in `rav_papa/plain` (the reading names no feature, so tested on the whole schema: `question`, `control`, `amount`, `form`, `benefit`, `holder`): fits with the other rows of that reading. Sources: Bava Metzia 66b:15.
- `p_ravina_price` (yesh in `borrower_signs`, per own words, rejected) [plain-text condition, not read: 'where he is particular about the price'] in `ravina/plain` (the reading names no feature, so tested on the whole schema: `question`, `control`, `amount`, `form`, `benefit`, `holder`): fits with the other rows of that reading. Sources: Bava Metzia 66b:7; Bava Metzia 66b:8.
- `p_tam_dice` (yesh in `dice`, per Tosafot, rejected) [plain-text condition, not read: 'where each of two stakes against the other, and so wants to acquire in turn'] in `rabbeinu_tam/tosafot` (the reading names no feature, so tested on the whole schema: `question`, `control`, `amount`, `form`, `benefit`, `holder`): conflicts with that reading unless unknown values are filled: `match_fine.control` = others. Sources: Tosafot on Sanhedrin 24b:19:1; Tosafot on Bava Metzia 74a:1:1.
- `p_yehuda_guarantor` (ein in `guarantor`, per Amemar, rejected) in `r_yehuda/amemar` (the reading names no feature, so tested on the whole schema: `question`, `control`, `amount`, `form`, `benefit`, `holder`): fits with the other rows of that reading. Sources: Bava Batra 173b:13.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'as long as this is taken for an ordinary asmachta': `p_huna_court_assumed`.
- 'even where he told him before the day to acquire it': `p_gemara_in_time`.
- 'for wine in general, not for a particular wine': `p_zevid_wine`.
- 'once the day has come ('בזמניה')': `p_nachman_in_time`.
- 'only as much as the field could have yielded ('אלא נותן כפי מה שראויה לעשות בלבד')': `p_sa_best`.
- 'since the fine only pays for the shame ('דדמי בושתו הוא')': `p_ri_match`.
- 'where each of two stakes against the other, and so wants to acquire in turn': `p_tam_dice`.
- 'where he did not set a fixed sum ('שלא פסק על עצמו דבר קצוב')': `p_rambam_best`.
- 'where he insisted at the start on pledging only this land': `p_rema_signs`.
- 'where he is found drinking, and not looking for money': `p_papa_beer`.
- 'where he is particular about the land': `p_papa_land`.
- 'where he is particular about the price': `p_ravina_price`.
- 'where he met him before the day and told him to acquire it': `p_nachman_in_time_ashi`.
- 'where he said 'without the improvement'': `p_kahana_planter`.
- 'where he said it when the money was given': `p_raavad_warranty`, `p_rema_warranty`.
- 'where he said that his rights are void ('דאמר לבטלן זכותיה')': `p_huna_court`.
- 'where he said that there would be no payment but from this': `p_rema_collect`.
- 'where he set a fixed sum ('דבר קצוב')': `p_rambam_thousand`.
- 'where the condition is an optional matter ('דבר הרשות')': `p_sa_fast`.
- 'where the very purpose is that one or the other should win': `p_tam_dice_other`.
