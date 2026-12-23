# Logic check for מיגו (`migo`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `aim`, what he wants from being believed (keep: to keep what he holds, or owe nothing (להחזיק); take: to take from another (להוציא); collect: to collect on a good bond that he holds (איכא שטרא); oath: to be free of an oath (ליפטר משבועה); issur: to be permitted: to marry, to marry a priest, to eat a firstborn (איסור); korban: to be exempt from an offering (קרבן); testimony: witnesses who want to undo their own signature (עדות)), `against`, what stands against his claim (edim: witnesses (במקום עדים); chazaka: a presumption (במקום חזקה); shtar: a deed in the other side's hand (שטרך בידי); void_deed: his own deed, void by his own admission (חספא בעלמא); chashash: only a fear (חששא); none: none of these, as the text tells it), `raised`, how the matter came up (by_him: only from his own mouth (הפה שאסר; אין שור שחוט לפניך); open: already open without him (שור שחוט לפניך)), `better`, the better claim he gave up (able: one that the text says he could have made, and that no source here calls brazen or frightening; brazen: one that people are ashamed to make to the face of a man who knows (מיגו דהעזה, אין אדם מעיז); afraid: one that he would be afraid to make, lest he be caught (שירא לומר); closed: one that was not really open to him (לא מצית אמרת)).

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

None.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_deposit_rava`** (Rava; raised by Tosafot; outcome answered): `p_rava_deposit` (ein in `deposit_deed`, per the Gemara, contested) vs `p_rava_deposit_tosafot` (yesh in `deposit_deed`, per Tosafot, contested) [plain-text condition, not read: 'with an oath']. The map records an answer. Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: He must return it against the deed only if he does not want to swear; with an oath he is believed. The Riva (Tosafot, Shevuot 45b:11:2) answers otherwise: a simple deposit must be returned before witnesses, since the depositor holds the deed; the ruling that he is believed is on an investment, half of it a loan, where he may say that the deed was left behind over the scribe's fee. Sources: Tosafot on Bava Batra 70b:1:1; Shevuot 45b:10; Shevuot 45b:11.
- **`l_divorced_yochanan`** (R. Yochanan; raised by the Gemara; outcome answered): `p_yochanan_divorced_no` (ein in `husband_divorced`, per Rav Yitzchak bar Yosef, maskana) [plain-text condition, not read: 'for the past (למפרע)'] vs `p_yochanan_divorced_yes` (yesh in `husband_divorced`, per R. Chiyya bar Avin, maskana) [plain-text condition, not read: 'from now on (להבא)']. The map records an answer. Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: The first is for the past, the second from now on. Sources: Bava Batra 134b:9; Bava Batra 134b:8; Bava Batra 134b:10; Bava Batra 134b:11.
- **`l_minor_court`** (Rema (R. Moshe Isserles); raised by Shach (R. Shabtai HaKohen); outcome answered): `p_rema_minor` (yesh in `signed_as_minor`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'against the presumption that witnesses sign only for an adult'] vs `p_rema_court` (ein in `court_acceptance`, per own words, maskana) [plain-text condition, not read: 'against so strong a presumption: had it been so, he would not have accepted in court to pay']. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `court_acceptance.raised` = open, `signed_as_minor.raised` = by_him (not recorded; other unrecorded values may also part them). Recorded answer: The Shach's own conclusion. Of the Nimukei Yosef's two reasons he keeps the first, since the later glosses refuse a migo against a presumption even where the money would stay with its holder. He does not say what makes one presumption stronger. Sources: Siftei Kohen on Shulchan Arukh, Choshen Mishpat 82:3:1; Shulchan Arukh, Choshen Mishpat 82:1; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 82:39:13; Shulchan Arukh, Choshen Mishpat 79:14.
- **`l_minor_damage`** (Rema (R. Moshe Isserles); raised by Shach (R. Shabtai HaKohen); outcome answered): `p_rema_minor` (yesh in `signed_as_minor`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'against the presumption that witnesses sign only for an adult'] vs `p_rema_damage` (ein in `permitted_damage`, per own words, maskana) [plain-text condition, not read: 'against the presumption that a man does not tell another to damage his property']. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `permitted_damage.raised` = open, `signed_as_minor.raised` = by_him (not recorded; other unrecorded values may also part them). Recorded answer: The Shach's own conclusion. Of the Nimukei Yosef's two reasons he keeps the first, since the later glosses refuse a migo against a presumption even where the money would stay with its holder. He does not say what makes one presumption stronger. Sources: Siftei Kohen on Shulchan Arukh, Choshen Mishpat 82:3:1; Shulchan Arukh, Choshen Mishpat 82:1; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 82:39:13; Shulchan Arukh, Choshen Mishpat 382:1; Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 382:3.
- **`l_minor_others`** (Rema (R. Moshe Isserles); raised by Shach (R. Shabtai HaKohen); outcome answered): `p_rema_minor` (yesh in `signed_as_minor`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'against the presumption that witnesses sign only for an adult'] vs `p_rema_others` (ein in `goods_of_others`, per own words, maskana) [plain-text condition, not read: 'against the presumption that whatever is found in a man's hand is his']. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `goods_of_others.raised` = open, `signed_as_minor.raised` = by_him (not recorded; other unrecorded values may also part them). Recorded answer: The Shach's own conclusion. Of the Nimukei Yosef's two reasons he keeps the first, since the later glosses refuse a migo against a presumption even where the money would stay with its holder. He does not say what makes one presumption stronger. Sources: Siftei Kohen on Shulchan Arukh, Choshen Mishpat 82:3:1; Shulchan Arukh, Choshen Mishpat 82:1; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 82:39:13; Shulchan Arukh, Choshen Mishpat 99:1.
- **`l_rashbam_divorced_son`** (Rashbam (R. Shmuel b. Meir); raised by the Gemara; outcome answered): `p_rashbam_divorced` (ein in `husband_divorced`, per own words, maskana) [plain-text condition, not read: 'since word would be out had he divorced her'] vs `p_rashbam_son` (yesh in `this_is_my_son`, per own words, maskana) [plain-text condition, not read: 'against a mere presumption, without witnesses']. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `husband_divorced.against` = chashash (not recorded; other unrecorded values may also part them). Recorded answer: His own distinction, made in passing and not as a question: one who says 'this is my son' could surely divorce her now, and nothing tells against him; had he already divorced her, word would be out, which is like witnesses against the better claim. Sources: Rashbam on Bava Batra 134b:8:1; Rashbam on Bava Batra 135a:3:2; Rashbam on Bava Batra 135a:3:1; Rashbam on Bava Batra 134b:3:2.
- **`l_rava_donkey_land`** (Rava; raised by Tosafot; outcome answered): `p_rava_donkey` (yesh in `rented_donkey`, per own words, contested) vs `p_rava_land` (ein in `ancestors_land`, per the Gemara, maskana) [where against is edim]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `ancestors_land.raised` = open, `rented_donkey.raised` = by_him (not recorded; other unrecorded values may also part them). Recorded answer: The one who believes the renter is Rabba, Abaye's teacher, not Rava. Sources: Tosafot on Bekhorot 36a:10:1; Bava Metzia 81b:5; Ketubot 27b:3; Bekhorot 36a:10; Bava Batra 33b:3.
- **`l_rosh_oaths`** (Rosh (R. Asher b. Yechiel); raised by Sma (Me'irat Einayim); outcome answered): `p_rosh_bailee` (ein in `bailee_oath`, per Sma (Me'irat Einayim), maskana) [where better is brazen] vs `p_rosh_partner` (yesh in `partner_oath`, per Sma (Me'irat Einayim), maskana) [plain-text condition, not read: 'for an oath that is only the Sages' enactment, even though the better claim is brazen']. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `bailee_oath.raised` = by_him, `partner_oath.raised` = open (not recorded; other unrecorded values may also part them). Recorded answer: The bailee's oath is Torah law, and a migo from a brazen claim does not lift it. The partner's oath is only the Sages' enactment, and there the migo leaves him under Torah law. Sources: Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 93:9; Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 296:1.
- **`l_yehoshua_migo`** (R. Yehoshua; raised by the Gemara; outcome answered): `p_yehoshua_bride` (ein in `bride_claim`, per the Gemara, maskana) [where raised is open] vs `p_yehoshua_field` (yesh in `father_field`, per own words, maskana) [where raised is by_him]. The map records an answer. Features: recorded case values part the two ends on `raised`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_yehoshua_bride`, {raised} fits if unknown values are filled. In the whole reading of `p_yehoshua_field`, {raised} fits if unknown values are filled. Recorded answer: Rashi (16a:13:1): of the field no one would have asked had he been silent; the bride was already challenged, and may be using a ruse. The Ri (Tosafot 16a:13:1): the fault is there to see and she cannot deny it, while he could have denied that the field was the father's. Sources: Ketubot 16a:13; Ketubot 16a:12; Ketubot 15b:13; Ketubot 16a:1.

## 3. Readings with clashing rows

18 readings with rows whose stances clash; 57 hold one stance throughout (or have one row).

### R. Shimshon of Chinon (Sefer HaKeritut), as Shach (R. Shabtai HaKohen) reads it

Frame `r_shimshon_of_chinon/siftei_kohen`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: `against`.
Under those features: fits if filled: `ate_fat.against` = chashash, `known_war.against` = chashash, `snatched_silver.against` = chashash.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {against}: fits if filled (3 values): `ate_fat.against` = chashash, `known_war.against` = chashash, `snatched_silver.against` = chashash
- {aim}: fits as recorded
- {raised}: fits if filled (4 values): `ate_fat.raised` = by_him, `known_war.raised` = by_him, `rented_donkey.raised` = by_him, `snatched_silver.raised` = by_him
- {better}: fits if filled (5 values): `ate_fat.better` = able, `bride_claim.better` = afraid, `known_war.better` = able, `rented_donkey.better` = able, `snatched_silver.better` = able

Rows: `p_shimshon_bride` (yesh in `bride_claim`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'to take from another, where she is certain and he is not']; `p_shimshon_donkey` (ein in `rented_donkey`, per Shach (R. Shabtai HaKohen), maskana) [where against is edim]; `p_shimshon_fat` (ein in `ate_fat`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'where the better claim would make him a sinner']; `p_shimshon_silver` (ein in `snatched_silver`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'where one witness obliges him to swear, and he cannot']; `p_shimshon_war` (ein in `known_war`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'where the fear is that she is mistaken, not that she lies'].

Sources: Siftei Kohen on Shulchan Arukh, Choshen Mishpat 82:39:20; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 82:39:15; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 82:39:17; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 82:39:29; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 82:39:32; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 82:39:31.

### R. Yehoshua, plain reading, taking the alternative `p_yehoshua_seen`

Frame `r_yehoshua/plain #p_yehoshua_seen`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `raised`.
Under those features: fits if filled: `seen_with_man.raised` = open, `wood_accident.raised` = open.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {raised}: fits if filled (2 values): `seen_with_man.raised` = open, `wood_accident.raised` = open
- {aim}: fits as recorded
- {better}: fits if filled (4 values): `bride_claim.better` = afraid, `father_field.better` = able, `seen_with_man.better` = afraid, `wood_accident.better` = afraid

Rows: `p_yehoshua_bride` (ein in `bride_claim`, per the Gemara, maskana) [where raised is open]; `p_yehoshua_field` (yesh in `father_field`, per own words, maskana) [where raised is by_him]; `p_yehoshua_seen` (ein in `seen_with_man`, per the Gemara, contested) [plain-text condition, not read: 'on Ze'eiri's reading, that she was seen going aside with him']; `p_yehoshua_wood` (ein in `wood_accident`, per the Gemara, contested) [plain-text condition, not read: 'on R. Elazar's account, that she claims a hundred and he gives nothing'].

Sources: Ketubot 16a:12; Ketubot 16a:13; Ketubot 15b:13; Ketubot 16a:1; Ketubot 16a:8; Ketubot 16a:9; Ketubot 16a:10; Ketubot 13a:2.

### R. Yehoshua, plain reading, taking the alternative `p_yehoshua_seen_none`

Frame `r_yehoshua/plain #p_yehoshua_seen_none`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `raised`.
Under those features: fits if filled: `wood_accident.raised` = open.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {raised}: fits if filled (1 value): `wood_accident.raised` = open
- {aim}: fits as recorded
- {better}: fits if filled (3 values): `bride_claim.better` = afraid, `father_field.better` = able, `wood_accident.better` = afraid

Rows: `p_yehoshua_bride` (ein in `bride_claim`, per the Gemara, maskana) [where raised is open]; `p_yehoshua_field` (yesh in `father_field`, per own words, maskana) [where raised is by_him]; `p_yehoshua_wood` (ein in `wood_accident`, per the Gemara, contested) [plain-text condition, not read: 'on R. Elazar's account, that she claims a hundred and he gives nothing'].

Sources: Ketubot 16a:12; Ketubot 16a:13; Ketubot 15b:13; Ketubot 16a:1; Ketubot 16a:9; Ketubot 16a:10; Ketubot 13a:2.

### Rabba, as Tosafot reads it

Frame `rabba/tosafot`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: `better`.
Under those features: fits if filled: `ancestors_land.better` = able, `forged_bond_money.better` = able, `rented_donkey.better` = able.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {better}: fits if filled (3 values): `ancestors_land.better` = able, `forged_bond_money.better` = able, `rented_donkey.better` = able
- {aim}: fits as recorded
- {against}: fits as recorded
- {raised}: fits if filled (5 values): `ancestors_land.raised` = by_him, `forged_bond_money.raised` = by_him, `forged_deed_land.raised` = by_him, `partial_admission.raised` = open, `rented_donkey.raised` = by_him

Rows: `p_rabba_bond` (yesh in `forged_bond_money`, per own words, maskana); `p_rabba_deed` (yesh in `forged_deed_land`, per own words, maskana); `p_rabba_donkey` (yesh in `rented_donkey`, per Tosafot, contested); `p_rabba_land` (yesh in `ancestors_land`, per own words, contested); `p_rabba_partial_tosafot` (ein in `partial_admission`, per Tosafot, contested) [where better is brazen].

Sources: Bava Batra 32b:4; Bava Batra 32b:2; Tosafot on Bekhorot 36a:10:1; Bava Batra 31a:3; Tosafot on Bava Metzia 3a:18:1.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 19 rows count, 70 clashing pairs. Features named in its rows' conditions: `aim`, `against`, `better`.
Under those features: fits if filled: `lost_mortgage.against` = chazaka, `orphans_field.against` = chashash.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {aim, against}: fits if filled (2 values): `lost_mortgage.against` = chashash, `orphans_field.against` = chazaka
- {better}: fits if filled (11 values): `ate_fat.better` = able, `bride_claim.better` = able, `captive_pure.better` = able, `forged_bond_money.better` = afraid, `hired_worker.better` = able, `lost_mortgage.better` = able, `rented_donkey.better` = afraid, `signed_witnesses.better` = able, `this_is_my_son.better` = able, `was_married.better` = able, `wood_accident.better` = able
- {aim, raised}: fits if filled (9 values): `deposit_deed.raised` = open, `forged_bond_money.raised` = by_him, `forged_deed_land.raised` = open, `hired_worker.raised` = open, `lost_mortgage.raised` = open, `orphans_field.raised` = by_him, `orphans_field_quiet.raised` = open, `rented_donkey.raised` = by_him, `wood_accident.raised` = open

Rows: `p_rambam_bailee` (ein in `bailee_oath`, per own words, maskana) [where aim is oath]; `p_rambam_bond` (ein in `forged_bond_money`, per own words, maskana) [where aim is take, against is void_deed]; `p_rambam_bride` (yesh in `bride_claim`, per own words, maskana) *(model-inferred)*; `p_rambam_captive` (yesh in `captive_pure`, per own words, maskana) [where against is none]; `p_rambam_deed` (yesh in `forged_deed_land`, per own words, maskana) [where aim is keep]; `p_rambam_deposit` (yesh in `deposit_deed`, per own words, maskana) [plain-text condition, not read: 'with an oath holding a sacred object, and only where he could have claimed an accident without having to prove it']; `p_rambam_donkey` (ein in `rented_donkey`, per own words, maskana) [where against is edim]; `p_rambam_fat` (yesh in `ate_fat`, per own words, maskana) [plain-text condition, not read: 'his words can be read as not contradicting the witnesses']; `p_rambam_married` (yesh in `was_married`, per own words, maskana) [where against is none]; `p_rambam_mortgage` (yesh in `lost_mortgage`, per own words, maskana) [plain-text condition, not read: 'where no witnesses know that he rented it or holds it as a pledge, and the owner did not protest']; `p_rambam_orphans` (ein in `orphans_field`, per own words, maskana) [where better is closed]; `p_rambam_orphans_quiet` (yesh in `orphans_field_quiet`, per own words, maskana) [plain-text condition, not read: 'where it is not known to have been the father's']; `p_rambam_partner` (ein in `partner_oath`, per own words, maskana) [where aim is oath]; `p_rambam_seen` (yesh in `seen_money`, per own words, maskana); `p_rambam_siege` (yesh in `siege_hideout`, per own words, maskana); `p_rambam_signed` (yesh in `signed_witnesses`, per own words, maskana) *(model-inferred)*; `p_rambam_son` (yesh in `this_is_my_son`, per own words, maskana) *(model-inferred)*; `p_rambam_wage` (yesh in `hired_worker`, per own words, maskana) [plain-text condition, not read: 'hired without witnesses']; `p_rambam_wood` (yesh in `wood_accident`, per own words, maskana) *(model-inferred)*.

Sources: Mishneh Torah, Hiring 2:8; Mishneh Torah, Creditor and Debtor 14:6; Mishneh Torah, Marriage 11:11; Mishneh Torah, Forbidden Intercourse 18:21; Mishneh Torah, Plaintiff and Defendant 15:9; Mishneh Torah, Hiring 2:12; Mishneh Torah, Hiring 4:3; Mishneh Torah, Offerings for Unintentional Transgressions 3:1; Mishneh Torah, Divorce 12:1; Mishneh Torah, Hiring 7:6; Maggid Mishneh on Mishneh Torah, Hiring 7:6:2; Mishneh Torah, Plaintiff and Defendant 14:8; Mishneh Torah, Agents and Partners 9:4; Mishneh Torah, Creditor and Debtor 14:9; Mishneh Torah, Forbidden Intercourse 18:28; Mishneh Torah, Testimony 3:6; Mishneh Torah, Levirate Marriage and Release 3:1; Mishneh Torah, Hiring 11:6; Mishneh Torah, Marriage 11:10.

### Rambam (Mishneh Torah), as Maggid Mishneh (R. Vidal of Tolosa) reads it

Frame `rambam/maggid_mishneh`. 22 rows count, 119 clashing pairs. Features named in its rows' conditions: `aim`, `against`, `better`.
Under those features: fits if filled: `lost_mortgage.against` = chazaka, `orphans_field.against` = chashash, `snatched_silver.against` = chashash, `this_is_my_son.better` = afraid, `war_claim.better` = able.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {better}: fits if filled (14 values): `ancestors_land.better` = brazen, `ate_fat.better` = able, `bride_claim.better` = able, `captive_pure.better` = able, `forged_bond_money.better` = brazen, `hired_worker.better` = able, `lost_mortgage.better` = able, `rented_donkey.better` = brazen, `signed_witnesses.better` = able, `snatched_silver.better` = brazen, `this_is_my_son.better` = able, `war_claim.better` = afraid, `was_married.better` = able, `wood_accident.better` = able
- {aim, against, raised}: fits if filled (4 values): `lost_mortgage.against` = chazaka, `orphans_field.against` = chashash, `snatched_silver.against` = chashash, `this_is_my_son.raised` = open

Rows: `p_rambam_bailee` (ein in `bailee_oath`, per own words, maskana) [where aim is oath]; `p_rambam_bond` (ein in `forged_bond_money`, per own words, maskana) [where aim is take, against is void_deed]; `p_rambam_bride` (yesh in `bride_claim`, per own words, maskana) *(model-inferred)*; `p_rambam_captive` (yesh in `captive_pure`, per own words, maskana) [where against is none]; `p_rambam_deed` (yesh in `forged_deed_land`, per own words, maskana) [where aim is keep]; `p_rambam_deposit` (yesh in `deposit_deed`, per own words, maskana) [plain-text condition, not read: 'with an oath holding a sacred object, and only where he could have claimed an accident without having to prove it']; `p_rambam_donkey` (ein in `rented_donkey`, per own words, maskana) [where against is edim]; `p_rambam_fat` (yesh in `ate_fat`, per own words, maskana) [plain-text condition, not read: 'his words can be read as not contradicting the witnesses']; `p_rambam_land` (ein in `ancestors_land`, per Maggid Mishneh (R. Vidal of Tolosa), maskana) [where against is edim]; `p_rambam_married` (yesh in `was_married`, per own words, maskana) [where against is none]; `p_rambam_mortgage` (yesh in `lost_mortgage`, per own words, maskana) [plain-text condition, not read: 'where no witnesses know that he rented it or holds it as a pledge, and the owner did not protest']; `p_rambam_orphans` (ein in `orphans_field`, per own words, maskana) [where better is closed]; `p_rambam_orphans_quiet` (yesh in `orphans_field_quiet`, per own words, maskana) [plain-text condition, not read: 'where it is not known to have been the father's']; `p_rambam_partner` (ein in `partner_oath`, per own words, maskana) [where aim is oath]; `p_rambam_seen` (yesh in `seen_money`, per own words, maskana); `p_rambam_siege` (yesh in `siege_hideout`, per own words, maskana); `p_rambam_signed` (yesh in `signed_witnesses`, per own words, maskana) *(model-inferred)*; `p_rambam_silver` (ein in `snatched_silver`, per Maggid Mishneh (R. Vidal of Tolosa), maskana) [plain-text condition, not read: 'where one witness obliges him to swear, and he cannot']; `p_rambam_son` (yesh in `this_is_my_son`, per own words, maskana) *(model-inferred)*; `p_rambam_wage` (yesh in `hired_worker`, per own words, maskana) [plain-text condition, not read: 'hired without witnesses']; `p_rambam_war` (safek in `war_claim`, per Maggid Mishneh (R. Vidal of Tolosa), maskana); `p_rambam_wood` (yesh in `wood_accident`, per own words, maskana) *(model-inferred)*.

Sources: Mishneh Torah, Hiring 2:8; Mishneh Torah, Creditor and Debtor 14:6; Mishneh Torah, Marriage 11:11; Mishneh Torah, Forbidden Intercourse 18:21; Mishneh Torah, Plaintiff and Defendant 15:9; Mishneh Torah, Hiring 2:12; Mishneh Torah, Hiring 4:3; Mishneh Torah, Offerings for Unintentional Transgressions 3:1; Mishneh Torah, Plaintiff and Defendant 15:6; Maggid Mishneh on Mishneh Torah, Plaintiff and Defendant 15:6:1; Mishneh Torah, Divorce 12:1; Mishneh Torah, Hiring 7:6; Maggid Mishneh on Mishneh Torah, Hiring 7:6:2; Mishneh Torah, Plaintiff and Defendant 14:8; Mishneh Torah, Agents and Partners 9:4; Mishneh Torah, Creditor and Debtor 14:9; Mishneh Torah, Forbidden Intercourse 18:28; Mishneh Torah, Testimony 3:6; Maggid Mishneh on Mishneh Torah, Plaintiff and Defendant 4:8:1; Mishneh Torah, Plaintiff and Defendant 4:8; Mishneh Torah, Levirate Marriage and Release 3:1; Mishneh Torah, Hiring 11:6; Maggid Mishneh on Mishneh Torah, Divorce 13:3:1; Mishneh Torah, Divorce 13:3; Mishneh Torah, Marriage 11:10.

### Rashbam (R. Shmuel b. Meir), plain reading

Frame `rashbam/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `against`.
Under those features: fits if filled: `husband_divorced.against` = chashash.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {against}: fits if filled (1 value): `husband_divorced.against` = chashash *(degenerate)*
- {raised}: fits if filled (3 values): `ancestors_land.raised` = by_him, `husband_divorced.raised` = by_him, `this_is_my_son.raised` = open
- {better}: fits if filled (3 values): `ancestors_land.better` = able, `husband_divorced.better` = able, `this_is_my_son.better` = afraid

Rows: `p_rashbam_divorced` (ein in `husband_divorced`, per own words, maskana) [plain-text condition, not read: 'since word would be out had he divorced her']; `p_rashbam_land` (ein in `ancestors_land`, per own words, maskana) [where against is edim]; `p_rashbam_son` (yesh in `this_is_my_son`, per own words, maskana) [plain-text condition, not read: 'against a mere presumption, without witnesses'].

Sources: Rashbam on Bava Batra 134b:8:1; Rashbam on Bava Batra 135a:3:2; Rashbam on Bava Batra 135a:3:1; Rashbam on Bava Batra 33b:3:2; Rashbam on Bava Batra 134b:3:2.

### Rav Idi bar Avin, plain reading

Frame `rav_idi_b_avin/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `aim`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {aim}: fits as recorded
- {better}: fits if filled (1 value): `forged_bond_money.better` = afraid
- {raised}: fits if filled (2 values): `forged_bond_money.raised` = open, `forged_deed_land.raised` = by_him

Rows: `p_idi_bond` (ein in `forged_bond_money`, per own words, maskana) [where aim is take]; `p_idi_deed` (yesh in `forged_deed_land`, per own words, maskana) [where aim is keep].

Sources: Bava Batra 32b:5.

### Rav Yosef, plain reading

Frame `rav_yosef/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `against`.
Under those features: fits if filled: `husband_divorced.against` = chashash.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {against}: fits if filled (1 value): `husband_divorced.against` = chashash
- {aim}: fits as recorded *(degenerate)*
- {better}: fits if filled (2 values): `forged_bond_money.better` = able, `husband_divorced.better` = afraid
- {raised}: fits if filled (3 values): `forged_bond_money.raised` = by_him, `forged_deed_land.raised` = by_him, `husband_divorced.raised` = open

Rows: `p_yosef_bond` (ein in `forged_bond_money`, per own words, maskana) [where against is void_deed]; `p_yosef_deed` (ein in `forged_deed_land`, per own words, maskana) [where against is void_deed]; `p_yosef_divorced` (yesh in `husband_divorced`, per own words, maskana).

Sources: Bava Batra 32b:4; Bava Batra 32b:2; Bava Batra 134b:7.

### Rava, plain reading

Frame `rava/plain`. 4 rows count, 5 clashing pairs. Features named in its rows' conditions: `against`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {better}: fits if filled (3 values): `ancestors_land.better` = able, `husband_divorced.better` = brazen, `rented_donkey.better` = afraid
- {aim, raised}: fits if filled (3 values): `ancestors_land.raised` = by_him, `deposit_deed.raised` = by_him, `rented_donkey.raised` = open
- {against, raised}: fits if filled (3 values): `ancestors_land.raised` = by_him, `husband_divorced.against` = chashash, `rented_donkey.raised` = open

Rows: `p_rava_deposit` (ein in `deposit_deed`, per the Gemara, contested); `p_rava_divorced` (safek in `husband_divorced`, per own words, maskana); `p_rava_donkey` (yesh in `rented_donkey`, per own words, contested); `p_rava_land` (ein in `ancestors_land`, per the Gemara, maskana) [where against is edim].

Sources: Shevuot 45b:10; Shevuot 45b:11; Bava Batra 135a:2; Bava Batra 135a:3; Bava Metzia 81b:5; Ketubot 27b:3; Bekhorot 36a:10; Bava Batra 33b:3.

### Rava, as Tosafot reads it

Frame `rava/tosafot`. 4 rows count, 5 clashing pairs. Features named in its rows' conditions: `against`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {better}: fits if filled (3 values): `ancestors_land.better` = afraid, `husband_divorced.better` = brazen, `rented_donkey.better` = able
- {aim, raised}: fits if filled (3 values): `ancestors_land.raised` = open, `deposit_deed.raised` = by_him, `rented_donkey.raised` = by_him
- {against, raised}: fits if filled (3 values): `ancestors_land.raised` = by_him, `husband_divorced.against` = chashash, `rented_donkey.raised` = open

Rows: `p_rava_deposit_tosafot` (yesh in `deposit_deed`, per Tosafot, contested) [plain-text condition, not read: 'with an oath']; `p_rava_divorced` (safek in `husband_divorced`, per own words, maskana); `p_rava_donkey` (yesh in `rented_donkey`, per own words, contested); `p_rava_land` (ein in `ancestors_land`, per the Gemara, maskana) [where against is edim].

Sources: Tosafot on Bava Batra 70b:1:1; Bava Batra 135a:2; Bava Batra 135a:3; Bava Metzia 81b:5; Ketubot 27b:3; Bekhorot 36a:10; Bava Batra 33b:3.

### Rema (R. Moshe Isserles), plain reading

Frame `rema/plain`. 8 rows count, 12 clashing pairs. Features named in its rows' conditions: `aim`, `better`.
Under those features: fits if filled: `court_acceptance.better` = afraid, `goods_of_others.better` = afraid, `permitted_damage.better` = afraid, `permitted_damage_mine.better` = able.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {better}: fits if filled (6 values): `conditional_bond.better` = able, `court_acceptance.better` = able, `goods_of_others.better` = able, `permitted_damage.better` = able, `permitted_damage_mine.better` = brazen, `signed_witnesses.better` = brazen
- {raised}: fits if filled (7 values): `conditional_bond.raised` = open, `court_acceptance.raised` = open, `goods_of_others.raised` = open, `permitted_damage.raised` = open, `permitted_damage_mine.raised` = by_him, `seen_money.raised` = open, `similar_vessel.raised` = open

Rows: `p_rema_condition` (ein in `conditional_bond`, per own words, maskana) [where aim is take]; `p_rema_court` (ein in `court_acceptance`, per own words, maskana) [plain-text condition, not read: 'against so strong a presumption: had it been so, he would not have accepted in court to pay']; `p_rema_damage` (ein in `permitted_damage`, per own words, maskana) [plain-text condition, not read: 'against the presumption that a man does not tell another to damage his property']; `p_rema_damage_mine` (yesh in `permitted_damage_mine`, per own words, maskana); `p_rema_others` (ein in `goods_of_others`, per own words, maskana) [plain-text condition, not read: 'against the presumption that whatever is found in a man's hand is his']; `p_rema_seen` (ein in `seen_money`, per own words, maskana) [where aim is collect]; `p_rema_signed` (yesh in `signed_witnesses`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'where the writing is known only from them, they say it in the same breath, and the duress was for their lives and not for money']; `p_rema_vessel` (ein in `similar_vessel`, per own words, maskana) [where better is afraid].

Sources: Shulchan Arukh, Choshen Mishpat 82:12; Shulchan Arukh, Choshen Mishpat 79:14; Shulchan Arukh, Choshen Mishpat 382:1; Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 382:3; Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 382:4; Shulchan Arukh, Choshen Mishpat 99:1; Shulchan Arukh, Choshen Mishpat 58:2; Shulchan Arukh, Choshen Mishpat 46:37; Shulchan Arukh, Choshen Mishpat 134:3.

### Rema (R. Moshe Isserles), as Shach (R. Shabtai HaKohen) reads it

Frame `rema/siftei_kohen`. 9 rows count, 18 clashing pairs. Features named in its rows' conditions: `aim`, `better`.
Under those features: fits if filled: `court_acceptance.better` = afraid, `goods_of_others.better` = afraid, `permitted_damage.better` = afraid, `permitted_damage_mine.better` = able, `signed_as_minor.better` = able.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {better}: fits if filled (7 values): `conditional_bond.better` = able, `court_acceptance.better` = able, `goods_of_others.better` = able, `permitted_damage.better` = able, `permitted_damage_mine.better` = brazen, `signed_as_minor.better` = brazen, `signed_witnesses.better` = brazen
- {raised}: fits if filled (8 values): `conditional_bond.raised` = open, `court_acceptance.raised` = open, `goods_of_others.raised` = open, `permitted_damage.raised` = open, `permitted_damage_mine.raised` = by_him, `seen_money.raised` = open, `signed_as_minor.raised` = by_him, `similar_vessel.raised` = open

Rows: `p_rema_condition` (ein in `conditional_bond`, per own words, maskana) [where aim is take]; `p_rema_court` (ein in `court_acceptance`, per own words, maskana) [plain-text condition, not read: 'against so strong a presumption: had it been so, he would not have accepted in court to pay']; `p_rema_damage` (ein in `permitted_damage`, per own words, maskana) [plain-text condition, not read: 'against the presumption that a man does not tell another to damage his property']; `p_rema_damage_mine` (yesh in `permitted_damage_mine`, per own words, maskana); `p_rema_minor` (yesh in `signed_as_minor`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'against the presumption that witnesses sign only for an adult']; `p_rema_others` (ein in `goods_of_others`, per own words, maskana) [plain-text condition, not read: 'against the presumption that whatever is found in a man's hand is his']; `p_rema_seen` (ein in `seen_money`, per own words, maskana) [where aim is collect]; `p_rema_signed` (yesh in `signed_witnesses`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'where the writing is known only from them, they say it in the same breath, and the duress was for their lives and not for money']; `p_rema_vessel` (ein in `similar_vessel`, per own words, maskana) [where better is afraid].

Sources: Shulchan Arukh, Choshen Mishpat 82:12; Shulchan Arukh, Choshen Mishpat 79:14; Shulchan Arukh, Choshen Mishpat 382:1; Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 382:3; Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 382:4; Shulchan Arukh, Choshen Mishpat 82:1; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 82:39:13; Shulchan Arukh, Choshen Mishpat 99:1; Shulchan Arukh, Choshen Mishpat 58:2; Shulchan Arukh, Choshen Mishpat 46:37; Shulchan Arukh, Choshen Mishpat 134:3.

### Ri (R. Yitzchak of Dampierre), as Tosafot reads it

Frame `ri/tosafot`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `aim`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {aim}: fits as recorded *(degenerate)*
- {better}: fits if filled (2 values): `forged_bond_money.better` = afraid, `other_debt.better` = able
- {raised}: fits if filled (3 values): `forged_bond_money.raised` = open, `forged_deed_land.raised` = by_him, `other_debt.raised` = by_him

Rows: `p_ri_bond` (ein in `forged_bond_money`, per Tosafot, maskana) [where aim is take]; `p_ri_deed` (yesh in `forged_deed_land`, per Tosafot, maskana) [where aim is keep]; `p_ri_other` (yesh in `other_debt`, per Tosafot, maskana) [where aim is collect].

Sources: Tosafot on Bava Batra 32b:5:1.

### Rosh (R. Asher b. Yechiel), as Sma (Me'irat Einayim) reads it

Frame `rosh/sma`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `better`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {raised}: fits if filled (2 values): `bailee_oath.raised` = by_him, `partner_oath.raised` = open

Rows: `p_rosh_bailee` (ein in `bailee_oath`, per Sma (Me'irat Einayim), maskana) [where better is brazen]; `p_rosh_partner` (yesh in `partner_oath`, per Sma (Me'irat Einayim), maskana) [plain-text condition, not read: 'for an oath that is only the Sages' enactment, even though the better claim is brazen'].

Sources: Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 296:1; Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 93:9.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 23 rows count, 118 clashing pairs. Features named in its rows' conditions: `aim`, `against`, `better`.
Under those features: fits if filled: `lost_mortgage.against` = chazaka, `orphans_field.against` = chashash, `snatched_silver.against` = chashash, `sons_at_betrothal.better` = able, `this_is_my_son.better` = able, `war_claim.better` = afraid.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {better}: fits if filled (15 values): `bride_claim.better` = able, `captive_pure.better` = able, `debt_early.better` = able, `firstborn_blemish.better` = able, `forged_bond_money.better` = brazen, `hired_worker.better` = able, `lost_mortgage.better` = able, `other_debt.better` = able, `scribal_error.better` = brazen, `snatched_silver.better` = brazen, `sons_at_betrothal.better` = able, `this_is_my_son.better` = able, `war_claim.better` = afraid, `was_married.better` = able, `wood_accident.better` = able
- {aim, against, raised}: fits if filled (5 values): `lost_mortgage.against` = chazaka, `orphans_field.against` = chashash, `snatched_silver.against` = chashash, `sons_at_betrothal.raised` = open, `this_is_my_son.raised` = open

Rows: `p_sa_bailee` (ein in `bailee_oath`, per own words, maskana) [where aim is oath]; `p_sa_bond` (ein in `forged_bond_money`, per own words, maskana) [where aim is take, against is void_deed]; `p_sa_bride` (yesh in `bride_claim`, per own words, maskana) *(model-inferred)*; `p_sa_captive` (yesh in `captive_pure`, per own words, maskana) [where against is none]; `p_sa_debt` (yesh in `debt_early`, per own words, maskana) [plain-text condition, not read: 'sued at the end of the day the debt falls due (as 'some say')']; `p_sa_deed` (yesh in `forged_deed_land`, per own words, maskana); `p_sa_deposit` (yesh in `deposit_deed`, per own words, maskana) [plain-text condition, not read: 'with an oath holding a sacred object']; `p_sa_firstborn` (yesh in `firstborn_blemish`, per own words, maskana) *(model-inferred)*; `p_sa_married` (yesh in `was_married`, per own words, maskana) [where against is none]; `p_sa_mortgage` (yesh in `lost_mortgage`, per own words, maskana) [plain-text condition, not read: 'where no witnesses know that he rented it or holds it as a pledge, and the owner did not protest']; `p_sa_orphans` (ein in `orphans_field`, per own words, maskana) [where better is closed]; `p_sa_orphans_quiet` (yesh in `orphans_field_quiet`, per own words, maskana) [plain-text condition, not read: 'where it is not known to have been the father's']; `p_sa_other` (yesh in `other_debt`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'if it was not paid before witnesses']; `p_sa_partner` (ein in `partner_oath`, per own words, maskana) [where aim is oath]; `p_sa_scribe` (ein in `scribal_error`, per own words, maskana) [where against is edim]; `p_sa_seen` (yesh in `seen_money`, per own words, maskana); `p_sa_siege` (yesh in `siege_hideout`, per own words, maskana); `p_sa_silver` (ein in `snatched_silver`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'where one witness obliges him to swear, and he cannot']; `p_sa_son` (yesh in `this_is_my_son`, per own words, maskana) *(model-inferred)*; `p_sa_sons` (yesh in `sons_at_betrothal`, per own words, maskana) *(model-inferred)*; `p_sa_wage` (yesh in `hired_worker`, per own words, maskana) [plain-text condition, not read: 'hired without witnesses']; `p_sa_war` (safek in `war_claim`, per own words, maskana) *(model-inferred)*; `p_sa_wood` (yesh in `wood_accident`, per own words, maskana) *(model-inferred)*.

Sources: Shulchan Arukh, Choshen Mishpat 296:1; Shulchan Arukh, Choshen Mishpat 83:4; Shulchan Arukh, Even HaEzer 68:9; Shulchan Arukh, Even HaEzer 7:4; Shulchan Arukh, Choshen Mishpat 78:4; Shulchan Arukh, Choshen Mishpat 78:1; Shulchan Arukh, Choshen Mishpat 146:25; Shulchan Arukh, Choshen Mishpat 296:2; Shulchan Arukh, Yoreh De'ah 314:6; Shulchan Arukh, Even HaEzer 152:6; Shulchan Arukh, Even HaEzer 152:7; Shulchan Arukh, Choshen Mishpat 317:4; Shulchan Arukh, Choshen Mishpat 149:21; Shulchan Arukh, Choshen Mishpat 58:1; Shulchan Arukh, Choshen Mishpat 93:2; Shulchan Arukh, Choshen Mishpat 140:6; Shulchan Arukh, Choshen Mishpat 58:2; Shulchan Arukh, Even HaEzer 7:10; Shulchan Arukh, Choshen Mishpat 75:13; Shulchan Arukh, Even HaEzer 156:6; Shulchan Arukh, Even HaEzer 156:7; Shulchan Arukh, Choshen Mishpat 89:3; Shulchan Arukh, Even HaEzer 17:49.

### Shulchan Arukh (R. Yosef Karo), as Rema (R. Moshe Isserles) reads it

Frame `shulchan_arukh/rema`. 24 rows count, 135 clashing pairs. Features named in its rows' conditions: `aim`, `against`, `better`.
Under those features: fits if filled: `lost_mortgage.against` = chazaka, `orphans_field.against` = chashash, `similar_vessel.against` = chashash, `snatched_silver.against` = chashash, `sons_at_betrothal.better` = able, `this_is_my_son.better` = able, `war_claim.better` = afraid.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {aim, better}: fits if filled (14 values): `bride_claim.better` = afraid, `captive_pure.better` = able, `debt_early.better` = able, `firstborn_blemish.better` = able, `forged_bond_money.better` = able, `hired_worker.better` = able, `lost_mortgage.better` = able, `scribal_error.better` = afraid, `snatched_silver.better` = afraid, `sons_at_betrothal.better` = able, `this_is_my_son.better` = able, `war_claim.better` = afraid, `was_married.better` = able, `wood_accident.better` = afraid
- {against, better}: fits if filled (15 values): `bride_claim.better` = able, `captive_pure.better` = able, `debt_early.better` = able, `forged_bond_money.better` = afraid, `hired_worker.better` = able, `lost_mortgage.against` = chashash, `orphans_field.against` = edim, `other_debt.better` = able, `similar_vessel.against` = edim, `snatched_silver.against` = edim, `sons_at_betrothal.better` = able, `this_is_my_son.better` = able, `war_claim.better` = afraid, `was_married.better` = able, `wood_accident.better` = able
- {aim, against, raised}: fits if filled (6 values): `lost_mortgage.against` = chazaka, `orphans_field.against` = chashash, `similar_vessel.against` = chashash, `snatched_silver.against` = chashash, `sons_at_betrothal.raised` = open, `this_is_my_son.raised` = open
- {raised, better}: fits if filled (16 values): `bride_claim.better` = able, `captive_pure.better` = able, `debt_early.better` = able, `firstborn_blemish.better` = able, `forged_bond_money.better` = brazen, `hired_worker.better` = able, `lost_mortgage.better` = able, `other_debt.better` = able, `scribal_error.better` = brazen, `similar_vessel.raised` = open, `snatched_silver.better` = brazen, `sons_at_betrothal.better` = able, `this_is_my_son.better` = able, `war_claim.better` = afraid, `was_married.better` = able, `wood_accident.better` = able

Rows: `p_sa_bailee` (ein in `bailee_oath`, per own words, maskana) [where aim is oath]; `p_sa_bond` (ein in `forged_bond_money`, per own words, maskana) [where aim is take, against is void_deed]; `p_sa_bride` (yesh in `bride_claim`, per own words, maskana) *(model-inferred)*; `p_sa_captive` (yesh in `captive_pure`, per own words, maskana) [where against is none]; `p_sa_debt` (yesh in `debt_early`, per own words, maskana) [plain-text condition, not read: 'sued at the end of the day the debt falls due (as 'some say')']; `p_sa_deed` (yesh in `forged_deed_land`, per own words, maskana); `p_sa_deposit` (yesh in `deposit_deed`, per own words, maskana) [plain-text condition, not read: 'with an oath holding a sacred object']; `p_sa_firstborn` (yesh in `firstborn_blemish`, per own words, maskana) *(model-inferred)*; `p_sa_married` (yesh in `was_married`, per own words, maskana) [where against is none]; `p_sa_mortgage` (yesh in `lost_mortgage`, per own words, maskana) [plain-text condition, not read: 'where no witnesses know that he rented it or holds it as a pledge, and the owner did not protest']; `p_sa_orphans` (ein in `orphans_field`, per own words, maskana) [where better is closed]; `p_sa_orphans_quiet` (yesh in `orphans_field_quiet`, per own words, maskana) [plain-text condition, not read: 'where it is not known to have been the father's']; `p_sa_other` (yesh in `other_debt`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'if it was not paid before witnesses']; `p_sa_partner` (ein in `partner_oath`, per own words, maskana) [where aim is oath]; `p_sa_scribe` (ein in `scribal_error`, per own words, maskana) [where against is edim]; `p_sa_seen` (yesh in `seen_money`, per own words, maskana); `p_sa_siege` (yesh in `siege_hideout`, per own words, maskana); `p_sa_silver` (ein in `snatched_silver`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'where one witness obliges him to swear, and he cannot']; `p_sa_son` (yesh in `this_is_my_son`, per own words, maskana) *(model-inferred)*; `p_sa_sons` (yesh in `sons_at_betrothal`, per own words, maskana) *(model-inferred)*; `p_sa_vessel` (ein in `similar_vessel`, per Rema (R. Moshe Isserles), maskana) [where better is afraid]; `p_sa_wage` (yesh in `hired_worker`, per own words, maskana) [plain-text condition, not read: 'hired without witnesses']; `p_sa_war` (safek in `war_claim`, per own words, maskana) *(model-inferred)*; `p_sa_wood` (yesh in `wood_accident`, per own words, maskana) *(model-inferred)*.

Sources: Shulchan Arukh, Choshen Mishpat 296:1; Shulchan Arukh, Choshen Mishpat 83:4; Shulchan Arukh, Even HaEzer 68:9; Shulchan Arukh, Even HaEzer 7:4; Shulchan Arukh, Choshen Mishpat 78:4; Shulchan Arukh, Choshen Mishpat 78:1; Shulchan Arukh, Choshen Mishpat 146:25; Shulchan Arukh, Choshen Mishpat 296:2; Shulchan Arukh, Yoreh De'ah 314:6; Shulchan Arukh, Even HaEzer 152:6; Shulchan Arukh, Even HaEzer 152:7; Shulchan Arukh, Choshen Mishpat 317:4; Shulchan Arukh, Choshen Mishpat 149:21; Shulchan Arukh, Choshen Mishpat 58:1; Shulchan Arukh, Choshen Mishpat 93:2; Shulchan Arukh, Choshen Mishpat 140:6; Shulchan Arukh, Choshen Mishpat 58:2; Shulchan Arukh, Even HaEzer 7:10; Shulchan Arukh, Choshen Mishpat 75:13; Shulchan Arukh, Even HaEzer 156:6; Shulchan Arukh, Even HaEzer 156:7; Shulchan Arukh, Choshen Mishpat 134:3; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 134:3:1; Shulchan Arukh, Choshen Mishpat 89:3; Shulchan Arukh, Even HaEzer 17:49.

### Shach (R. Shabtai HaKohen), plain reading

Frame `siftei_kohen/plain`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `against`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {aim}: fits as recorded
- {raised}: fits if filled (3 values): `conditional_bond.raised` = open, `partial_admission.raised` = by_him, `rented_donkey.raised` = by_him
- {better}: fits if filled (3 values): `bride_claim.better` = able, `conditional_bond.better` = able, `rented_donkey.better` = afraid

Rows: `p_shach_bride` (yesh in `bride_claim`, per own words, maskana) [plain-text condition, not read: 'to take from another, where she is certain and he is not']; `p_shach_condition` (yesh in `conditional_bond`, per own words, maskana); `p_shach_donkey` (ein in `rented_donkey`, per own words, maskana) [where against is edim]; `p_shach_partial` (ein in `partial_admission`, per own words, maskana) [plain-text condition, not read: 'for one who admits part of a claim, and the like, since that is a matter of denial'].

Sources: Siftei Kohen on Shulchan Arukh, Choshen Mishpat 82:39:20; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 82:28:1; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 82:39:17; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 82:39:28.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `captive_pure.better` | able | 3 | `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/rema` |
| `hired_worker.better` | able | 3 | `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/rema` |
| `husband_divorced.against` | chashash | 3 | `rashbam/plain`, `rav_yosef/plain`, `l_rashbam_divorced_son` |
| `lost_mortgage.better` | able | 3 | `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/rema` |
| `signed_as_minor.raised` | by_him | 3 | `l_minor_court`, `l_minor_damage`, `l_minor_others` |
| `this_is_my_son.better` | able | 3 | `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/rema` |
| `war_claim.better` | afraid | 3 | `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/rema` |
| `was_married.better` | able | 3 | `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/rema` |
| `ancestors_land.better` | able | 2 | `rabba/tosafot`, `rava/plain` |
| `bailee_oath.raised` | by_him | 2 | `rosh/sma`, `l_rosh_oaths` |
| `bride_claim.better` | able | 2 | `rambam/maggid_mishneh`, `shulchan_arukh/plain` |
| `conditional_bond.better` | able | 2 | `rema/plain`, `rema/siftei_kohen` |
| `court_acceptance.better` | able | 2 | `rema/plain`, `rema/siftei_kohen` |
| `debt_early.better` | able | 2 | `shulchan_arukh/plain`, `shulchan_arukh/rema` |
| `firstborn_blemish.better` | able | 2 | `shulchan_arukh/plain`, `shulchan_arukh/rema` |
| `forged_bond_money.better` | able | 2 | `rabba/tosafot`, `shulchan_arukh/rema` |
| `forged_bond_money.better` | brazen | 2 | `rambam/maggid_mishneh`, `shulchan_arukh/plain` |
| `goods_of_others.better` | able | 2 | `rema/plain`, `rema/siftei_kohen` |
| `husband_divorced.better` | brazen | 2 | `rava/plain`, `rava/tosafot` |
| `partner_oath.raised` | open | 2 | `rosh/sma`, `l_rosh_oaths` |
| `permitted_damage.better` | able | 2 | `rema/plain`, `rema/siftei_kohen` |
| `permitted_damage_mine.better` | brazen | 2 | `rema/plain`, `rema/siftei_kohen` |
| `rented_donkey.better` | able | 2 | `rabba/tosafot`, `rava/tosafot` |
| `signed_witnesses.better` | brazen | 2 | `rema/plain`, `rema/siftei_kohen` |
| `snatched_silver.better` | brazen | 2 | `rambam/maggid_mishneh`, `shulchan_arukh/plain` |
| `sons_at_betrothal.better` | able | 2 | `shulchan_arukh/plain`, `shulchan_arukh/rema` |
| `wood_accident.better` | able | 2 | `rambam/maggid_mishneh`, `shulchan_arukh/plain` |
| `wood_accident.raised` | open | 2 | `r_yehoshua/plain #p_yehoshua_seen`, `r_yehoshua/plain #p_yehoshua_seen_none` |
| `ancestors_land.better` | afraid | 1 | `rava/tosafot` |
| `ancestors_land.better` | brazen | 1 | `rambam/maggid_mishneh` |
| `ancestors_land.raised` | open | 1 | `l_rava_donkey_land` |
| `ate_fat.against` | chashash | 1 | `r_shimshon_of_chinon/siftei_kohen` |
| `ate_fat.better` | able | 1 | `rambam/maggid_mishneh` |
| `bride_claim.better` | afraid | 1 | `shulchan_arukh/rema` |
| `court_acceptance.raised` | open | 1 | `l_minor_court` |
| `goods_of_others.raised` | open | 1 | `l_minor_others` |
| `known_war.against` | chashash | 1 | `r_shimshon_of_chinon/siftei_kohen` |
| `lost_mortgage.against` | chashash | 1 | `rambam/plain` |
| `orphans_field.against` | chazaka | 1 | `rambam/plain` |
| `other_debt.better` | able | 1 | `shulchan_arukh/plain` |
| `permitted_damage.raised` | open | 1 | `l_minor_damage` |
| `rented_donkey.better` | afraid | 1 | `rava/plain` |
| `rented_donkey.better` | brazen | 1 | `rambam/maggid_mishneh` |
| `rented_donkey.raised` | by_him | 1 | `l_rava_donkey_land` |
| `scribal_error.better` | afraid | 1 | `shulchan_arukh/rema` |
| `scribal_error.better` | brazen | 1 | `shulchan_arukh/plain` |
| `seen_with_man.raised` | open | 1 | `r_yehoshua/plain #p_yehoshua_seen` |
| `signed_as_minor.better` | brazen | 1 | `rema/siftei_kohen` |
| `signed_witnesses.better` | able | 1 | `rambam/maggid_mishneh` |
| `snatched_silver.against` | chashash | 1 | `r_shimshon_of_chinon/siftei_kohen` |
| `snatched_silver.better` | afraid | 1 | `shulchan_arukh/rema` |
| `wood_accident.better` | afraid | 1 | `shulchan_arukh/rema` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_ashi_siege` (safek in `siege_hideout`, per own words, hava_amina) in `rav_ashi/plain` (the reading names no feature, so tested on the whole schema: `aim`, `against`, `raised`, `better`): fits with the other rows of that reading. Sources: Ketubot 27a:18; Ketubot 27b:1.
- `p_baraita_debt` (ein in `debt_early`, per Rav Acha b. Rava, deflected) in `baraita_bb_6a/rav_acha_b_rava` (the reading names no feature, so tested on the whole schema: `aim`, `against`, `raised`, `better`): fits with the other rows of that reading. Sources: Bava Batra 6a:5; Bava Batra 6a:6.
- `p_mishna_debt_no` (ein in `debt_early`, per the Gemara, deflected) in `mishna_bb_5a/plain` (the reading names no feature, so tested on the whole schema: `aim`, `against`, `raised`, `better`): fits with the other rows of that reading. Sources: Bava Batra 6a:3; Bava Batra 6a:4.
- `p_mishna_debt_yes` (yesh in `debt_early`, per the Gemara, deflected) in `mishna_bb_5a/plain` (the reading names no feature, so tested on the whole schema: `aim`, `against`, `raised`, `better`): fits with the other rows of that reading. Sources: Bava Batra 6a:1; Bava Batra 6a:2.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'against a mere presumption, without witnesses': `p_rashbam_son`.
- 'against so strong a presumption: had it been so, he would not have accepted in court to pay': `p_rema_court`.
- 'against the presumption that a man does not tell another to damage his property': `p_rema_damage`.
- 'against the presumption that whatever is found in a man's hand is his': `p_rema_others`.
- 'against the presumption that whatever is in a man's hand is his': `p_rashba_others`.
- 'against the presumption that witnesses sign only for an adult': `p_rema_minor`, `p_nimukei_minor`.
- 'for an oath that is only the Sages' enactment, even though the better claim is brazen': `p_rosh_partner`.
- 'for one who admits part of a claim, and the like, since that is a matter of denial': `p_shach_partial`.
- 'for the past (למפרע)': `p_yochanan_divorced_no`.
- 'for witnesses who say that they were forced': `p_meir_signed_forced`.
- 'for witnesses who say that they were minors, against a presumption': `p_meir_signed`.
- 'from now on (להבא)': `p_yochanan_divorced_yes`.
- 'hired without witnesses': `p_shmuel_wage`, `p_yochanan_wage`, `p_rav_wage`, `p_rambam_wage`, `p_sa_wage`.
- 'his words can be read as not contradicting the witnesses': `p_rambam_fat`.
- 'if it was not paid before witnesses': `p_sa_other`.
- 'on R. Elazar's account, that she claims a hundred and he gives nothing': `p_gamliel_wood`, `p_eliezer_wood`, `p_yehoshua_wood`.
- 'on Rav Assi's reading, that she was seen to be with him': `p_gamliel_seen_none`, `p_eliezer_seen_none`, `p_yehoshua_seen_none`.
- 'on Ze'eiri's reading, that she was seen going aside with him': `p_gamliel_seen`, `p_eliezer_seen`, `p_yehoshua_seen`.
- 'since word would be out had he divorced her': `p_rashbam_divorced`.
- 'sued at the end of the day the debt falls due (as 'some say')': `p_sa_debt`.
- 'sued at the end of the day the debt falls due, on which people do pay': `p_terumot_debt`.
- 'the bond was confirmed before he admitted it was forged': `p_ramban_bond`, `p_rashba_bond`.
- 'to take from another, where she is certain and he is not': `p_shimshon_bride`, `p_shach_bride`.
- 'unless he was given the deposit by a deed': `p_gemara_bailee`.
- 'where he later went back on his words': `p_natan_sons`.
- 'where it is not known to have been the father's': `p_rambam_orphans_quiet`, `p_sa_orphans_quiet`.
- 'where no witnesses know that he rented it or holds it as a pledge, and the owner did not protest': `p_rambam_mortgage`, `p_sa_mortgage`.
- 'where one witness obliges him to swear, and he cannot': `p_abba_silver_ri`, `p_abba_silver_tosafot`, `p_abba_silver_rashbam`, `p_shimshon_silver`, `p_rambam_silver`, `p_sa_silver`.
- 'where the better claim would make him a sinner': `p_shimshon_fat`.
- 'where the fear is that she is mistaken, not that she lies': `p_tosafot_war`, `p_shimshon_war`.
- 'where the writing is known only from them, they say it in the same breath, and the duress was for their lives and not for money': `p_rema_signed`.
- 'with an oath': `p_rav_silver`, `p_shmuel_silver`, `p_chisda_deposit`, `p_rava_deposit_tosafot`.
- 'with an oath holding a sacred object': `p_sa_deposit`.
- 'with an oath holding a sacred object, and only where he could have claimed an accident without having to prove it': `p_rambam_deposit`.
- `l_deposit_rava` (no feature parts it). Recorded answer: He must return it against the deed only if he does not want to swear; with an oath he is believed. The Riva (Tosafot, Shevuot 45b:11:2) answers otherwise: a simple deposit must be returned before witnesses, since the depositor holds the deed; the ruling that he is believed is on an investment, half of it a loan, where he may say that the deed was left behind over the scribe's fee.
- `l_divorced_yochanan` (no feature parts it). Recorded answer: The first is for the past, the second from now on.
