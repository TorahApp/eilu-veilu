# Logic check for אי עביד לא מהני (`avid_lo_mehani`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `level`, who forbade it (torah: the Torah; rabbinic: the Sages; oath: his own oath; ban: a communal ban or enactment), `where`, where the prohibition lies (act: in the act itself; outside: outside the act, such as the day; term: in an added term, such as interest), `kind`, kind of act (marriage: betrothal and divorce (קידושין וגירושין); sacred: consecration, teruma, gifts to the poor (קדשים, תרומה, פאה); money: sale, gift, robbery, pledge (ממון); slaughter: slaughter (שחיטה)), `verse`, a verse that makes an exception (the Gemara's answer, not a fact of the case) (works: a verse makes the act work, even for Rava; undone: a verse undoes the act, even for Abaye; none: no verse is brought).

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

- **Rema (R. Moshe Isserles), plain reading**: `p_rema_oath_sale` (ein) against `p_rema_oath_sale_yd` (yesh). Rows: `p_rema_oath_sale` (ein in `sale_against_oath`, per own words, contested); `p_rema_oath_sale_yd` (yesh in `sale_against_oath`, per own words, contested). Sources: Shulchan Arukh, Choshen Mishpat 208:1; Shulchan Arukh, Yoreh De'ah 230:1.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_bikkurim_kashya`** (Rava; raised by the Gemara; outcome answered): `p_rava_bikkurim` (ein in `teruma_before_bikkurim`, per the Gemara, maskana) [where verse is works] vs `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]. The map records an answer. Features: recorded case values part the two ends on `verse`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rava_bikkurim`, {verse} fits as recorded. In the whole reading of `p_rava_rule`, {verse} fits as recorded. Recorded answer: For Rava, this case has a verse of its own, so it does not test his rule. Sources: Temurah 5b:14; Temurah 5b:15; Temurah 4b:14; Rashi on Temurah 6b:6:1.
- **`l_blemished_kashya`** (Rava; raised by the Gemara; outcome answered): `p_rava_blemished` (ein in `blemished_to_altar`, per the Gemara, maskana) [where verse is works] vs `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]. The map records an answer. Features: recorded case values part the two ends on `verse`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rava_blemished`, {verse} fits as recorded. In the whole reading of `p_rava_rule`, {verse} fits as recorded. Recorded answer: For Rava, this case has a verse of its own, so it does not test his rule. Sources: Temurah 5b:22; Temurah 5b:23; Temurah 4b:14; Rashi on Temurah 6b:6:1.
- **`l_cherem_kashya`** (Abaye; raised by the Gemara; outcome answered): `p_abaye_cherem` (yesh in `priestly_cherem`, per the Gemara, maskana) [where verse is undone] vs `p_abaye_rule` (ein in `general_rule`, per own words, maskana) [where verse is works/none]. The map records an answer. Features: recorded case values part the two ends on `verse`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_abaye_cherem`, {verse} fits if unknown values are filled. In the whole reading of `p_abaye_rule`, {verse} fits if unknown values are filled. Recorded answer: For Abaye, this case has a verse of its own, so it does not test his rule. Sources: Temurah 5a:16; Temurah 5a:17; Temurah 4b:14; Rashi on Temurah 6b:6:1.
- **`l_cloak_kashya`** (Rava; raised by Sma (Me'irat Einayim); outcome answered): `p_rava_cloak` (ein in `cloak_for_interest`, per Rosh (R. Asher b. Yechiel), maskana) [plain-text condition, not read: 'The sale stands. Yet the cloak itself is returned, so that people should not talk.'] vs `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `general_rule.kind` = marriage (not recorded; other unrecorded values may also part them). Recorded answer: The sale of the cloak is itself permitted, and once the money is returned the prohibition is gone. Sources: Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 208:3; Rosh on Bava Metzia 5:19:1; Bava Metzia 65a:4; Temurah 4b:14; Rashi on Temurah 6b:6:1.
- **`l_firstborn_kashya`** (Abaye; raised by the Gemara; outcome answered): `p_abaye_firstborn` (yesh in `firstborn_redeemed`, per the Gemara, maskana) [where verse is undone] vs `p_abaye_rule` (ein in `general_rule`, per own words, maskana) [where verse is works/none]. The map records an answer. Features: recorded case values part the two ends on `verse`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_abaye_firstborn`, {verse} fits if unknown values are filled. In the whole reading of `p_abaye_rule`, {verse} fits if unknown values are filled. Recorded answer: For Abaye, this case has a verse of its own, so it does not test his rule. Sources: Temurah 5b:5; Temurah 5b:6; Temurah 4b:14; Rashi on Temurah 6b:6:1.
- **`l_interest_kashya`** (Abaye; raised by the Gemara; outcome teyuvta): `p_abaye_interest_offer` (ein in `fixed_interest`, per the Gemara, deflected) vs `p_abaye_interest_court` (not_this_principle in `fixed_interest`, per the Gemara, maskana). One end rests on something other than this principle, so there is no stance there to compare. Recorded answer: The offer is given up; they differ in whether a change acquires. Sources: Temurah 6b:8; Temurah 6b:7; Temurah 6a:15; Rashi on Temurah 6b:1:1.
- **`l_knife_kashya`** (Abaye; raised by Tosafot; outcome answered): `p_abaye_knife` (yesh in `food_tool_pledge`, per Tosafot, deflected) vs `p_abaye_rule` (ein in `general_rule`, per own words, maskana) [where verse is works/none]. One end is dropped in the map (`p_abaye_knife`). Put back into its reading, `p_abaye_knife` conflicts with that reading unless unknown values are filled (tested on the features that reading names). Features: the recorded values do not part the ends. The smallest fill found that would: `general_rule.where` = outside (not recorded; other unrecorded values may also part them). Recorded answer: He did not mean to transgress. Sources: Tosafot on Temurah 6a:7:1; Bava Metzia 116a:5; Temurah 4b:14; Rashi on Temurah 6b:6:1.
- **`l_maggid_coveted_kashya`** (Rambam (Mishneh Torah); raised by Maggid Mishneh (R. Vidal of Tolosa); outcome answered): `p_rambam_coveted` (ein in `coveted_purchase`, per Maggid Mishneh (R. Vidal of Tolosa), maskana) [plain-text condition, not read: 'He acquires it by the money, as one who robbed wool acquires it by making a garment.'] vs `p_rambam_rule_shaar` (yesh in `general_rule`, per Sha'ar HaMelekh, contested) [where where is act]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `coveted_purchase.where` = outside (not recorded; other unrecorded values may also part them). Recorded answer: One who robbed wool and made a garment acquires it by the change. Here he acquires it by the money. Sources: Maggid Mishneh on Mishneh Torah, Robbery and Lost Property 1:9:1; Sha'ar HaMelekh on Mishneh Torah, Divorce 3:19:1.
- **`l_mlm_kashya`** (Mishneh LaMelech (R. Yehudah Rosanes); raised by Mishneh LaMelech (R. Yehudah Rosanes); outcome answered): `p_mlm_interest_sale` (ein in `sale_with_interest`, per own words, maskana) [plain-text condition, not read: 'Because the interest is returned, nothing forbidden remains in the sale.'] vs `p_mishneh_lamelech_rule` (yesh in `general_rule`, per own words, maskana) [plain-text condition, not read: 'Where the thing can stand only through the prohibition, as with temura.']. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `sale_with_interest.level` = ban (not recorded; other unrecorded values may also part them). Recorded answer: In Temurah the standing of the thing is itself the prohibition. Here he returns the interest, and nothing forbidden is left in the sale. Sources: Mishneh LaMelech on Mishneh Torah, Creditor and Debtor 8:1:1.
- **`l_passover_kashya`** (Rava; raised by Tosafot; outcome answered): `p_rava_passover` (ein in `passover_over_chametz`, per Tosafot, maskana) [where verse is works] vs `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]. The map records an answer. Features: recorded case values and the rows' structured conditions part the two ends on `verse`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rava_passover`, {verse} does not fit. In the whole reading of `p_rava_rule`, {verse} fits as recorded. Recorded answer: The Yerushalmi has a verse that makes it valid. Sources: Tosafot on Temurah 4b:14:1; Temurah 4b:14; Rashi on Temurah 6b:6:1.
- **`l_peah_kashya`** (Abaye; raised by the Gemara; outcome answered): `p_abaye_peah` (yesh in `peah_not_left`, per the Gemara, maskana) [where verse is undone] vs `p_abaye_rule` (ein in `general_rule`, per own words, maskana) [where verse is works/none]. The map records an answer. Features: recorded case values part the two ends on `verse`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_abaye_peah`, {verse} fits if unknown values are filled. In the whole reading of `p_abaye_rule`, {verse} fits if unknown values are filled. Recorded answer: For Abaye, this case has a verse of its own, so it does not test his rule. Sources: Temurah 6a:10; Temurah 6a:11; Temurah 4b:14; Rashi on Temurah 6b:6:1.
- **`l_pledge_kashya`** (Rava; raised by the Gemara; outcome answered): `p_rava_pledge` (ein in `pledge_taken`, per the Gemara, maskana) [where verse is works] vs `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]. The map records an answer. Features: recorded case values part the two ends on `verse`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rava_pledge`, {verse} fits as recorded. In the whole reading of `p_rava_rule`, {verse} fits as recorded. Recorded answer: For Rava, this case has a verse of its own, so it does not test his rule. Sources: Temurah 6a:6; Temurah 6a:7; Temurah 4b:14; Rashi on Temurah 6b:6:1.
- **`l_rambam_coveted_kashya`** (Rambam (Mishneh Torah); raised by Lechem Mishneh (R. Avraham di Boton); outcome open): `p_rambam_coveted` (ein in `coveted_purchase`, per Maggid Mishneh (R. Vidal of Tolosa), maskana) [plain-text condition, not read: 'He acquires it by the money, as one who robbed wool acquires it by making a garment.'] vs `p_rambam_tithe` (not_this_principle in `animal_tithe`, per own words, maskana) *(model-inferred)*. One end rests on something other than this principle, so there is no stance there to compare. Recorded answer: Left open. If the Rambam rules like Rava, as the Maggid's words suppose, his freeing the seller of the tithe from lashes has no ground. Sources: Lechem Mishneh on Mishneh Torah, Firstlings 6:5:1; Maggid Mishneh on Mishneh Torah, Robbery and Lost Property 1:9:1; Mishneh Torah, Firstlings 6:5.
- **`l_rapist_kashya`** (Abaye; raised by the Gemara; outcome answered): `p_abaye_rapist` (yesh in `rapist_divorced`, per the Gemara, maskana) [where verse is undone] vs `p_abaye_rule` (ein in `general_rule`, per own words, maskana) [where verse is works/none]. The map records an answer. Features: recorded case values part the two ends on `verse`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_abaye_rapist`, {verse} fits if unknown values are filled. In the whole reading of `p_abaye_rule`, {verse} fits if unknown values are filled. Recorded answer: The verse 'all his days' singles out this case. Sources: Temurah 5a:4; Temurah 5a:5; Temurah 4b:14; Rashi on Temurah 6b:6:1.
- **`l_rema_two_glosses`** (Rema (R. Moshe Isserles); raised by Sma (Me'irat Einayim); outcome answered): `p_rema_oath_sale_yd` (yesh in `sale_against_oath`, per own words, contested) vs `p_rema_oath_sale` (ein in `sale_against_oath`, per own words, contested). The map records an answer. Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: The Taz: here he deals with the laws of sale themselves, and in Yoreh De'ah he brings it only in passing. The Sma holds the reverse, and the Shakh rules that it is a doubt. Sources: Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 208:3; Shulchan Arukh, Yoreh De'ah 230:1; Shulchan Arukh, Choshen Mishpat 208:1.
- **`l_robbed_kashya`** (Rava; raised by the Gemara; outcome answered): `p_rava_robbed` (ein in `robbed_changed`, per the Gemara, maskana) [where verse is works] vs `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]. The map records an answer. Features: recorded case values and the rows' structured conditions part the two ends on `verse`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rava_robbed`, {verse} fits as recorded. In the whole reading of `p_rava_rule`, {verse} fits as recorded. Recorded answer: For Rava, this case has a verse of its own, so it does not test his rule. Sources: Temurah 6a:3; Temurah 6a:4; Temurah 4b:14; Rashi on Temurah 6b:6:1.
- **`l_rosh_two_bans`** (Rosh (R. Asher b. Yechiel); raised by Taz (Turei Zahav, R. David HaLevi Segal); outcome answered): `p_rosh_ban_early` (yesh in `act_against_ban`, per Taz (Turei Zahav, R. David HaLevi Segal), rejected) vs `p_rosh_ban` (ein in `act_against_ban`, per Taz (Turei Zahav, R. David HaLevi Segal), maskana) [where level is ban]. One end is dropped in the map (`p_rosh_ban_early`). Put back into its reading, `p_rosh_ban_early` conflicts with that reading unless unknown values are filled (the reading names no feature, so tested on the whole schema). Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: The Rosh changed his mind. Sources: Turei Zahav on Shulchan Arukh, Yoreh De'ah 228:44; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 230:4:1.
- **`l_shaar_peah`** (Rambam (Mishneh Torah); raised by Sha'ar HaMelekh; outcome answered): `p_rambam_peah` (not_this_principle in `peah_not_left`, per own words, maskana) *(model-inferred)* vs `p_rambam_rule_shaar` (yesh in `general_rule`, per Sha'ar HaMelekh, contested) [where where is act]. One end rests on something other than this principle, so there is no stance there to compare. Recorded answer: The Rambam rules there like R. Yishmael, and for him Rava too needs the extra 'you shall leave'. So the prohibition is mended by a positive command, and there are no lashes. Sources: Sha'ar HaMelekh on Mishneh Torah, Divorce 3:19:1; Mishneh Torah, Gifts to the Poor 1:2.
- **`l_slaughter_kashya`** (Rava; raised by Sha'ar HaMelekh; outcome answered): `p_rava_shabbat_slaughter` (ein in `slaughter_on_shabbat`, per Sha'ar HaMelekh, contested) [where where is outside] vs `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `general_rule.where` = act (not recorded; other unrecorded values may also part them). Recorded answer: Rava speaks only where the act itself is the prohibition. Sources: Sha'ar HaMelekh on Mishneh Torah, Divorce 3:19:1; Temurah 4b:14; Rashi on Temurah 6b:6:1.
- **`l_stolen_shabbat_kashya`** (Rava; raised by Shiltei HaGiborim; outcome answered): `p_rava_stolen_shabbat` (ein in `stolen_sold_shabbat`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'Because it could have been done in a permitted way.'] vs `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `general_rule.where` = act (not recorded; other unrecorded values may also part them). Recorded answer: In Temurah's cases the act cannot be done at all without the sin; a sale could wait for a weekday. Sources: Shiltei HaGiborim on Beitzah 20b:4; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 208:2:1; Bava Kamma 70b:17; Bava Kamma 71a:1; Temurah 4b:14; Rashi on Temurah 6b:6:1.
- **`l_taz_kashya`** (Taz (Turei Zahav, R. David HaLevi Segal); raised by Taz (Turei Zahav, R. David HaLevi Segal); outcome answered): `p_taz_interest_sale` (ein in `sale_with_interest`, per own words, maskana) [where where is term] vs `p_taz_rule` (yesh in `general_rule`, per own words, maskana) [where where is act]. The map records an answer. Features: recorded case values and the rows' structured conditions part the two ends on `where`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_taz_interest_sale`, {where} fits if unknown values are filled. In the whole reading of `p_taz_rule`, {where} fits if unknown values are filled. Recorded answer: The rule is only for a flaw in the act itself. Sources: Turei Zahav on Shulchan Arukh, Choshen Mishpat 208:1.
- **`l_temura_kashya`** (Rava; raised by the Gemara; outcome answered): `p_rava_temura` (ein in `temura_exchange`, per the Gemara, maskana) [where verse is works] vs `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]. The map records an answer. Features: recorded case values part the two ends on `verse`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rava_temura`, {verse} fits as recorded. In the whole reading of `p_rava_rule`, {verse} fits as recorded. Recorded answer: For Rava, this case has a verse of its own, so it does not test his rule. Sources: Temurah 5b:2; Temurah 5b:3; Temurah 4b:14; Rashi on Temurah 6b:6:1.
- **`l_teruma_bad_kashya`** (Rava; raised by the Gemara; outcome answered): `p_rava_teruma_bad` (ein in `teruma_bad_for_good`, per the Gemara, maskana) [where verse is works] vs `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]. The map records an answer. Features: recorded case values part the two ends on `verse`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rava_teruma_bad`, {verse} fits as recorded. In the whole reading of `p_rava_rule`, {verse} fits as recorded. Recorded answer: For Rava, this case has a verse of its own, so it does not test his rule. Sources: Temurah 5a:8; Temurah 5a:9; Temurah 4b:14; Rashi on Temurah 6b:6:1.
- **`l_teruma_kind_kashya`** (Abaye; raised by the Gemara; outcome answered): `p_abaye_teruma_kind` (yesh in `teruma_other_kind`, per the Gemara, maskana) [where verse is undone] vs `p_abaye_rule` (ein in `general_rule`, per own words, maskana) [where verse is works/none]. The map records an answer. Features: recorded case values part the two ends on `verse`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_abaye_teruma_kind`, {verse} fits if unknown values are filled. In the whole reading of `p_abaye_rule`, {verse} fits if unknown values are filled. Recorded answer: For Abaye, this case has a verse of its own, so it does not test his rule. Sources: Temurah 5a:11; Temurah 5a:12; Temurah 4b:14; Rashi on Temurah 6b:6:1.
- **`l_tithe_kashya`** (Abaye; raised by the Gemara; outcome answered): `p_abaye_tithe` (yesh in `animal_tithe`, per the Gemara, maskana) [where verse is undone] vs `p_abaye_rule` (ein in `general_rule`, per own words, maskana) [where verse is works/none]. The map records an answer. Features: recorded case values part the two ends on `verse`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_abaye_tithe`, {verse} fits if unknown values are filled. In the whole reading of `p_abaye_rule`, {verse} fits if unknown values are filled. Recorded answer: For Abaye, this case has a verse of its own, so it does not test his rule. Sources: Temurah 5b:12; Temurah 5b:13; Temurah 4b:14; Rashi on Temurah 6b:6:1.
- **`l_unblemished_kashya`** (Rava; raised by the Gemara; outcome answered): `p_rava_unblemished` (ein in `unblemished_to_upkeep`, per the Gemara, maskana) [where verse is works] vs `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]. The map records an answer. Features: recorded case values part the two ends on `verse`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rava_unblemished`, {verse} fits as recorded. In the whole reading of `p_rava_rule`, {verse} fits as recorded. Recorded answer: For Rava, this case has a verse of its own, so it does not test his rule. Sources: Temurah 6a:1; Temurah 6a:2; Temurah 4b:14; Rashi on Temurah 6b:6:1.
- **`l_widow_kashya`** (Rava; raised by the Gemara; outcome answered): `p_rava_widow` (ein in `widow_high_priest`, per the Gemara, maskana) [where verse is works] vs `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]. The map records an answer. Features: recorded case values part the two ends on `verse`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rava_widow`, {verse} fits as recorded. In the whole reading of `p_rava_rule`, {verse} fits as recorded. Recorded answer: For Rava, this case has a verse of its own, so it does not test his rule. Sources: Temurah 5b:19; Temurah 5b:20; Temurah 4b:14; Rashi on Temurah 6b:6:1.

## 3. Readings with clashing rows

20 readings with rows whose stances clash; 27 hold one stance throughout (or have one row).

### Abaye, plain reading

Frame `abaye/plain`. 15 rows count, 54 clashing pairs. Features named in its rows' conditions: `verse`.
Under those features: fits if filled: `robbed_changed.verse` = none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {verse}: fits if filled (1 value): `robbed_changed.verse` = none

Rows: `p_abaye_bikkurim` (ein in `teruma_before_bikkurim`, per the Gemara, maskana); `p_abaye_blemished` (ein in `blemished_to_altar`, per the Gemara, maskana); `p_abaye_cherem` (yesh in `priestly_cherem`, per the Gemara, maskana) [where verse is undone]; `p_abaye_firstborn` (yesh in `firstborn_redeemed`, per the Gemara, maskana) [where verse is undone]; `p_abaye_peah` (yesh in `peah_not_left`, per the Gemara, maskana) [where verse is undone]; `p_abaye_pledge` (ein in `pledge_taken`, per the Gemara, maskana); `p_abaye_rapist` (yesh in `rapist_divorced`, per the Gemara, maskana) [where verse is undone]; `p_abaye_robbed` (ein in `robbed_changed`, per the Gemara, maskana); `p_abaye_rule` (ein in `general_rule`, per own words, maskana) [where verse is works/none]; `p_abaye_temura` (ein in `temura_exchange`, per the Gemara, maskana); `p_abaye_teruma_bad` (ein in `teruma_bad_for_good`, per the Gemara, maskana); `p_abaye_teruma_kind` (yesh in `teruma_other_kind`, per the Gemara, maskana) [where verse is undone]; `p_abaye_tithe` (yesh in `animal_tithe`, per the Gemara, maskana) [where verse is undone]; `p_abaye_widow` (ein in `widow_high_priest`, per the Gemara, maskana); `p_abaye_yavam` (ein in `yavam_sale`, per own words, maskana).

Sources: Temurah 5b:16; Temurah 5b:17; Temurah 5b:24; Temurah 5a:17; Temurah 5b:6; Temurah 6a:11; Temurah 6a:8; Temurah 5a:5; Temurah 6a:5; Temurah 4b:14; Rashi on Temurah 6b:6:1; Temurah 5b:4; Temurah 5a:10; Temurah 5a:12; Temurah 5b:13; Temurah 5b:21; Ketubot 81b:7; Ketubot 81b:8.

### Abaye, as Raavad (R. Avraham b. David) reads it

Frame `abaye/raavad`. 16 rows count, 60 clashing pairs. Features named in its rows' conditions: `verse`.
Under those features: fits if filled: `food_tool_pledge.verse` = none, `robbed_changed.verse` = none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {verse}: fits if filled (2 values): `food_tool_pledge.verse` = none, `robbed_changed.verse` = none

Rows: `p_abaye_bikkurim` (ein in `teruma_before_bikkurim`, per the Gemara, maskana); `p_abaye_blemished` (ein in `blemished_to_altar`, per the Gemara, maskana); `p_abaye_cherem` (yesh in `priestly_cherem`, per the Gemara, maskana) [where verse is undone]; `p_abaye_firstborn` (yesh in `firstborn_redeemed`, per the Gemara, maskana) [where verse is undone]; `p_abaye_knife_raavad` (ein in `food_tool_pledge`, per Raavad (R. Avraham b. David), contested); `p_abaye_peah` (yesh in `peah_not_left`, per the Gemara, maskana) [where verse is undone]; `p_abaye_pledge` (ein in `pledge_taken`, per the Gemara, maskana); `p_abaye_rapist` (yesh in `rapist_divorced`, per the Gemara, maskana) [where verse is undone]; `p_abaye_robbed` (ein in `robbed_changed`, per the Gemara, maskana); `p_abaye_rule` (ein in `general_rule`, per own words, maskana) [where verse is works/none]; `p_abaye_temura` (ein in `temura_exchange`, per the Gemara, maskana); `p_abaye_teruma_bad` (ein in `teruma_bad_for_good`, per the Gemara, maskana); `p_abaye_teruma_kind` (yesh in `teruma_other_kind`, per the Gemara, maskana) [where verse is undone]; `p_abaye_tithe` (yesh in `animal_tithe`, per the Gemara, maskana) [where verse is undone]; `p_abaye_widow` (ein in `widow_high_priest`, per the Gemara, maskana); `p_abaye_yavam` (ein in `yavam_sale`, per own words, maskana).

Sources: Temurah 5b:16; Temurah 5b:17; Temurah 5b:24; Temurah 5a:17; Temurah 5b:6; Rashba on Bava Metzia 113a:4; Temurah 6a:11; Temurah 6a:8; Temurah 5a:5; Temurah 6a:5; Temurah 4b:14; Rashi on Temurah 6b:6:1; Temurah 5b:4; Temurah 5a:10; Temurah 5a:12; Temurah 5b:13; Temurah 5b:21; Ketubot 81b:7; Ketubot 81b:8.

### Abaye, as Rashba (R. Shlomo b. Aderet) reads it

Frame `abaye/rashba`. 16 rows count, 60 clashing pairs. Features named in its rows' conditions: `verse`.
Under those features: fits if filled: `robbed_changed.verse` = none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {verse}: fits if filled (1 value): `robbed_changed.verse` = none

Rows: `p_abaye_bikkurim` (ein in `teruma_before_bikkurim`, per the Gemara, maskana); `p_abaye_blemished` (ein in `blemished_to_altar`, per the Gemara, maskana); `p_abaye_cherem` (yesh in `priestly_cherem`, per the Gemara, maskana) [where verse is undone]; `p_abaye_cloak` (ein in `cloak_for_interest`, per Rashba (R. Shlomo b. Aderet), maskana); `p_abaye_firstborn` (yesh in `firstborn_redeemed`, per the Gemara, maskana) [where verse is undone]; `p_abaye_peah` (yesh in `peah_not_left`, per the Gemara, maskana) [where verse is undone]; `p_abaye_pledge` (ein in `pledge_taken`, per the Gemara, maskana); `p_abaye_rapist` (yesh in `rapist_divorced`, per the Gemara, maskana) [where verse is undone]; `p_abaye_robbed` (ein in `robbed_changed`, per the Gemara, maskana); `p_abaye_rule` (ein in `general_rule`, per own words, maskana) [where verse is works/none]; `p_abaye_temura` (ein in `temura_exchange`, per the Gemara, maskana); `p_abaye_teruma_bad` (ein in `teruma_bad_for_good`, per the Gemara, maskana); `p_abaye_teruma_kind` (yesh in `teruma_other_kind`, per the Gemara, maskana) [where verse is undone]; `p_abaye_tithe` (yesh in `animal_tithe`, per the Gemara, maskana) [where verse is undone]; `p_abaye_widow` (ein in `widow_high_priest`, per the Gemara, maskana); `p_abaye_yavam` (ein in `yavam_sale`, per own words, maskana).

Sources: Temurah 5b:16; Temurah 5b:17; Temurah 5b:24; Temurah 5a:17; Rashba on Bava Metzia 65a:1; Bava Metzia 65a:4; Temurah 5b:6; Temurah 6a:11; Temurah 6a:8; Temurah 5a:5; Temurah 6a:5; Temurah 4b:14; Rashi on Temurah 6b:6:1; Temurah 5b:4; Temurah 5a:10; Temurah 5a:12; Temurah 5b:13; Temurah 5b:21; Ketubot 81b:7; Ketubot 81b:8.

### Abaye, as Tosafot reads it

Frame `abaye/tosafot`. 16 rows count, 60 clashing pairs. Features named in its rows' conditions: `verse`.
Under those features: fits if filled: `robbed_changed.verse` = none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {verse}: fits if filled (1 value): `robbed_changed.verse` = none

Rows: `p_abaye_bikkurim` (ein in `teruma_before_bikkurim`, per the Gemara, maskana); `p_abaye_blemished` (ein in `blemished_to_altar`, per the Gemara, maskana); `p_abaye_cherem` (yesh in `priestly_cherem`, per the Gemara, maskana) [where verse is undone]; `p_abaye_firstborn` (yesh in `firstborn_redeemed`, per the Gemara, maskana) [where verse is undone]; `p_abaye_oath_get` (ein in `divorce_against_oath`, per Tosafot, maskana); `p_abaye_peah` (yesh in `peah_not_left`, per the Gemara, maskana) [where verse is undone]; `p_abaye_pledge` (ein in `pledge_taken`, per the Gemara, maskana); `p_abaye_rapist` (yesh in `rapist_divorced`, per the Gemara, maskana) [where verse is undone]; `p_abaye_robbed` (ein in `robbed_changed`, per the Gemara, maskana); `p_abaye_rule` (ein in `general_rule`, per own words, maskana) [where verse is works/none]; `p_abaye_temura` (ein in `temura_exchange`, per the Gemara, maskana); `p_abaye_teruma_bad` (ein in `teruma_bad_for_good`, per the Gemara, maskana); `p_abaye_teruma_kind` (yesh in `teruma_other_kind`, per the Gemara, maskana) [where verse is undone]; `p_abaye_tithe` (yesh in `animal_tithe`, per the Gemara, maskana) [where verse is undone]; `p_abaye_widow` (ein in `widow_high_priest`, per the Gemara, maskana); `p_abaye_yavam` (ein in `yavam_sale`, per own words, maskana).

Sources: Temurah 5b:16; Temurah 5b:17; Temurah 5b:24; Temurah 5a:17; Temurah 5b:6; Tosafot on Temurah 6a:14:1; Temurah 6a:11; Temurah 6a:8; Temurah 5a:5; Temurah 6a:5; Temurah 4b:14; Rashi on Temurah 6b:6:1; Temurah 5b:4; Temurah 5a:10; Temurah 5a:12; Temurah 5b:13; Temurah 5b:21; Ketubot 81b:7; Ketubot 81b:8.

### Mishneh LaMelech (R. Yehudah Rosanes), plain reading

Frame `mishneh_lamelech/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {level}: fits if filled (1 value): `sale_with_interest.level` = ban *(degenerate)*
- {where}: fits if filled (2 values): `general_rule.where` = act, `sale_against_oath.where` = act

Rows: `p_mishneh_lamelech_rule` (yesh in `general_rule`, per own words, maskana) [plain-text condition, not read: 'Where the thing can stand only through the prohibition, as with temura.']; `p_mlm_interest_sale` (ein in `sale_with_interest`, per own words, maskana) [plain-text condition, not read: 'Because the interest is returned, nothing forbidden remains in the sale.']; `p_mlm_oath_sale` (yesh in `sale_against_oath`, per own words, maskana) [plain-text condition, not read: 'Because here the thing can stand only through the prohibition.'].

Sources: Mishneh LaMelech on Mishneh Torah, Creditor and Debtor 8:1:1.

### Rambam (Mishneh Torah), as Ramban (R. Moshe b. Nachman) reads it

Frame `rambam/ramban`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {level, kind}: fits as recorded *(degenerate)*
- {where}: fits if filled (1 value): `land_sold_forever.where` = act
- {verse}: fits if filled (4 values): `land_sold_forever.verse` = none, `sale_on_shabbat.verse` = undone, `slaughter_on_shabbat.verse` = undone, `teruma_on_shabbat.verse` = undone

Rows: `p_rambam_land` (yesh in `land_sold_forever`, per Ramban (R. Moshe b. Nachman), maskana); `p_rambam_shabbat_sale` (ein in `sale_on_shabbat`, per own words, maskana); `p_rambam_shabbat_slaughter` (ein in `slaughter_on_shabbat`, per own words, maskana); `p_rambam_teruma_shabbat` (ein in `teruma_on_shabbat`, per own words, maskana).

Sources: Hasagot HaRamban on Sefer HaMitzvot, Negative Commandments 227:1; Ramban on Leviticus 25:23:1; Mishneh Torah, Sabbatical Year and the Jubilee 11:1; Sefer HaChinukh 339:1; Mishneh Torah, Sales 30:7; Mishneh Torah, Sabbath 23:15; Mishneh Torah, Ritual Slaughter 1:29.

### Rambam (Mishneh Torah), as Sha'ar HaMelekh reads it

Frame `rambam/shaar_hamelech`. 5 rows count, 4 clashing pairs. Features named in its rows' conditions: `where`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {where}: fits as recorded
- {level, kind}: fits if filled (1 value): `general_rule.kind` = money *(degenerate)*
- {verse}: fits if filled (4 values): `get_on_holy_day.verse` = undone, `sale_on_shabbat.verse` = undone, `slaughter_on_shabbat.verse` = undone, `teruma_on_shabbat.verse` = undone

Rows: `p_rambam_get_day_shaar` (ein in `get_on_holy_day`, per Sha'ar HaMelekh, contested) [where where is outside]; `p_rambam_rule_shaar` (yesh in `general_rule`, per Sha'ar HaMelekh, contested) [where where is act]; `p_rambam_shabbat_sale` (ein in `sale_on_shabbat`, per own words, maskana); `p_rambam_shabbat_slaughter` (ein in `slaughter_on_shabbat`, per own words, maskana); `p_rambam_teruma_shabbat` (ein in `teruma_on_shabbat`, per own words, maskana).

Sources: Sha'ar HaMelekh on Mishneh Torah, Divorce 3:19:1; Mishneh Torah, Sales 30:7; Mishneh Torah, Sabbath 23:15; Mishneh Torah, Ritual Slaughter 1:29.

### Rashba (R. Shlomo b. Aderet), plain reading

Frame `rashba/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {level}: fits if filled (1 value): `sale_with_interest.level` = ban
- {where}: fits if filled (1 value): `general_rule.where` = act
- {kind}: fits if filled (1 value): `general_rule.kind` = marriage

Rows: `p_rashba_interest_sale` (ein in `sale_with_interest`, per own words, maskana); `p_rashba_rule` (yesh in `general_rule`, per own words, maskana).

Sources: Rashba on Bava Metzia 65a:1; Rashba on Kiddushin 67b:4; Tosafot HaRosh on Kiddushin 67b:1.

### Rava, plain reading

Frame `rava/plain`. 14 rows count, 48 clashing pairs. Features named in its rows' conditions: `verse`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {verse}: fits as recorded

Rows: `p_rava_bikkurim` (ein in `teruma_before_bikkurim`, per the Gemara, maskana) [where verse is works]; `p_rava_blemished` (ein in `blemished_to_altar`, per the Gemara, maskana) [where verse is works]; `p_rava_cherem` (yesh in `priestly_cherem`, per the Gemara, maskana); `p_rava_firstborn` (yesh in `firstborn_redeemed`, per the Gemara, maskana); `p_rava_peah` (yesh in `peah_not_left`, per the Gemara, maskana); `p_rava_pledge` (ein in `pledge_taken`, per the Gemara, maskana) [where verse is works]; `p_rava_rapist` (yesh in `rapist_divorced`, per the Gemara, maskana); `p_rava_robbed` (ein in `robbed_changed`, per the Gemara, maskana) [where verse is works]; `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]; `p_rava_temura` (ein in `temura_exchange`, per the Gemara, maskana) [where verse is works]; `p_rava_teruma_bad` (ein in `teruma_bad_for_good`, per the Gemara, maskana) [where verse is works]; `p_rava_teruma_kind` (yesh in `teruma_other_kind`, per the Gemara, maskana); `p_rava_unblemished` (ein in `unblemished_to_upkeep`, per the Gemara, maskana) [where verse is works]; `p_rava_widow` (ein in `widow_high_priest`, per the Gemara, maskana) [where verse is works].

Sources: Temurah 5b:15; Temurah 5b:23; Temurah 5b:1; Temurah 5b:7; Temurah 5b:9; Temurah 6a:12; Temurah 6a:13; Temurah 6a:7; Temurah 5a:6; Rashi on Temurah 5a:6:1; Temurah 6a:4; Temurah 4b:14; Rashi on Temurah 6b:6:1; Temurah 5b:3; Temurah 5a:9; Temurah 5a:13; Temurah 5a:14; Temurah 6a:2; Temurah 5b:20.

### Rava, as Ketzot HaChoshen (R. Aryeh Leib Heller) reads it

Frame `rava/ketzot_hachoshen`. 15 rows count, 54 clashing pairs. Features named in its rows' conditions: `verse`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {level, verse}: fits as recorded
- {kind, verse}: fits if filled (1 value): `general_rule.kind` = money
- {where, verse}: fits if filled (2 values): `divorce_against_oath.where` = act, `general_rule.where` = outside

Rows: `p_rava_bikkurim` (ein in `teruma_before_bikkurim`, per the Gemara, maskana) [where verse is works]; `p_rava_blemished` (ein in `blemished_to_altar`, per the Gemara, maskana) [where verse is works]; `p_rava_cherem` (yesh in `priestly_cherem`, per the Gemara, maskana); `p_rava_firstborn` (yesh in `firstborn_redeemed`, per the Gemara, maskana); `p_rava_oath_get_ketzot` (ein in `divorce_against_oath`, per Ketzot HaChoshen (R. Aryeh Leib Heller), contested) [plain-text condition, not read: 'Only of divorce: a get frees her in any case, and once the oath is broken nothing forbids him any longer, so he need not take her back.']; `p_rava_peah` (yesh in `peah_not_left`, per the Gemara, maskana); `p_rava_pledge` (ein in `pledge_taken`, per the Gemara, maskana) [where verse is works]; `p_rava_rapist` (yesh in `rapist_divorced`, per the Gemara, maskana); `p_rava_robbed` (ein in `robbed_changed`, per the Gemara, maskana) [where verse is works]; `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]; `p_rava_temura` (ein in `temura_exchange`, per the Gemara, maskana) [where verse is works]; `p_rava_teruma_bad` (ein in `teruma_bad_for_good`, per the Gemara, maskana) [where verse is works]; `p_rava_teruma_kind` (yesh in `teruma_other_kind`, per the Gemara, maskana); `p_rava_unblemished` (ein in `unblemished_to_upkeep`, per the Gemara, maskana) [where verse is works]; `p_rava_widow` (ein in `widow_high_priest`, per the Gemara, maskana) [where verse is works].

Sources: Temurah 5b:15; Temurah 5b:23; Temurah 5b:1; Temurah 5b:7; Temurah 5b:9; Ketzot HaChoshen on Shulchan Arukh, Choshen Mishpat 208:1:1; Temurah 6a:12; Temurah 6a:13; Temurah 6a:7; Temurah 5a:6; Rashi on Temurah 5a:6:1; Temurah 6a:4; Temurah 4b:14; Rashi on Temurah 6b:6:1; Temurah 5b:3; Temurah 5a:9; Temurah 5a:13; Temurah 5a:14; Temurah 6a:2; Temurah 5b:20.

### Rava, as Rashi reads it, taking the alternative `p_rava_robbed`

Frame `rava/rashi #p_rava_robbed`. 14 rows count, 48 clashing pairs. Features named in its rows' conditions: `verse`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {verse}: fits as recorded

Rows: `p_rava_bikkurim` (ein in `teruma_before_bikkurim`, per the Gemara, maskana) [where verse is works]; `p_rava_blemished` (ein in `blemished_to_altar`, per the Gemara, maskana) [where verse is works]; `p_rava_cherem` (yesh in `priestly_cherem`, per the Gemara, maskana); `p_rava_firstborn` (yesh in `firstborn_redeemed`, per the Gemara, maskana); `p_rava_peah` (yesh in `peah_not_left`, per the Gemara, maskana); `p_rava_pledge` (ein in `pledge_taken`, per the Gemara, maskana) [where verse is works]; `p_rava_rapist` (yesh in `rapist_divorced`, per the Gemara, maskana); `p_rava_robbed` (ein in `robbed_changed`, per the Gemara, maskana) [where verse is works]; `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]; `p_rava_temura` (ein in `temura_exchange`, per the Gemara, maskana) [where verse is works]; `p_rava_teruma_bad` (ein in `teruma_bad_for_good`, per the Gemara, maskana) [where verse is works]; `p_rava_teruma_kind` (yesh in `teruma_other_kind`, per the Gemara, maskana); `p_rava_unblemished` (ein in `unblemished_to_upkeep`, per the Gemara, maskana) [where verse is works]; `p_rava_widow` (ein in `widow_high_priest`, per the Gemara, maskana) [where verse is works].

Sources: Temurah 5b:15; Temurah 5b:23; Temurah 5b:1; Temurah 5b:7; Temurah 5b:9; Temurah 6a:12; Temurah 6a:13; Temurah 6a:7; Temurah 5a:6; Rashi on Temurah 5a:6:1; Temurah 6a:4; Temurah 4b:14; Rashi on Temurah 6b:6:1; Temurah 5b:3; Temurah 5a:9; Temurah 5a:13; Temurah 5a:14; Temurah 6a:2; Temurah 5b:20.

### Rava, as Rashi reads it, taking the alternative `p_rava_robbed_rashi`

Frame `rava/rashi #p_rava_robbed_rashi`. 14 rows count, 49 clashing pairs. Features named in its rows' conditions: `verse`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {verse}: fits as recorded

Rows: `p_rava_bikkurim` (ein in `teruma_before_bikkurim`, per the Gemara, maskana) [where verse is works]; `p_rava_blemished` (ein in `blemished_to_altar`, per the Gemara, maskana) [where verse is works]; `p_rava_cherem` (yesh in `priestly_cherem`, per the Gemara, maskana); `p_rava_firstborn` (yesh in `firstborn_redeemed`, per the Gemara, maskana); `p_rava_peah` (yesh in `peah_not_left`, per the Gemara, maskana); `p_rava_pledge` (ein in `pledge_taken`, per the Gemara, maskana) [where verse is works]; `p_rava_rapist` (yesh in `rapist_divorced`, per the Gemara, maskana); `p_rava_robbed_rashi` (yesh in `robbed_changed`, per Rashi, contested) [where verse is none]; `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]; `p_rava_temura` (ein in `temura_exchange`, per the Gemara, maskana) [where verse is works]; `p_rava_teruma_bad` (ein in `teruma_bad_for_good`, per the Gemara, maskana) [where verse is works]; `p_rava_teruma_kind` (yesh in `teruma_other_kind`, per the Gemara, maskana); `p_rava_unblemished` (ein in `unblemished_to_upkeep`, per the Gemara, maskana) [where verse is works]; `p_rava_widow` (ein in `widow_high_priest`, per the Gemara, maskana) [where verse is works].

Sources: Temurah 5b:15; Temurah 5b:23; Temurah 5b:1; Temurah 5b:7; Temurah 5b:9; Temurah 6a:12; Temurah 6a:13; Temurah 6a:7; Temurah 5a:6; Rashi on Temurah 5a:6:1; Rashi on Temurah 6b:6:1; Temurah 4b:14; Temurah 5b:3; Temurah 5a:9; Temurah 5a:13; Temurah 5a:14; Temurah 6a:2; Temurah 5b:20.

### Rava, as Rosh (R. Asher b. Yechiel) reads it

Frame `rava/rosh`. 15 rows count, 54 clashing pairs. Features named in its rows' conditions: `verse`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind, verse}: fits if filled (1 value): `general_rule.kind` = marriage
- {where, verse}: fits if filled (2 values): `cloak_for_interest.where` = act, `general_rule.where` = outside

Rows: `p_rava_bikkurim` (ein in `teruma_before_bikkurim`, per the Gemara, maskana) [where verse is works]; `p_rava_blemished` (ein in `blemished_to_altar`, per the Gemara, maskana) [where verse is works]; `p_rava_cherem` (yesh in `priestly_cherem`, per the Gemara, maskana); `p_rava_cloak` (ein in `cloak_for_interest`, per Rosh (R. Asher b. Yechiel), maskana) [plain-text condition, not read: 'The sale stands. Yet the cloak itself is returned, so that people should not talk.']; `p_rava_firstborn` (yesh in `firstborn_redeemed`, per the Gemara, maskana); `p_rava_peah` (yesh in `peah_not_left`, per the Gemara, maskana); `p_rava_pledge` (ein in `pledge_taken`, per the Gemara, maskana) [where verse is works]; `p_rava_rapist` (yesh in `rapist_divorced`, per the Gemara, maskana); `p_rava_robbed` (ein in `robbed_changed`, per the Gemara, maskana) [where verse is works]; `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]; `p_rava_temura` (ein in `temura_exchange`, per the Gemara, maskana) [where verse is works]; `p_rava_teruma_bad` (ein in `teruma_bad_for_good`, per the Gemara, maskana) [where verse is works]; `p_rava_teruma_kind` (yesh in `teruma_other_kind`, per the Gemara, maskana); `p_rava_unblemished` (ein in `unblemished_to_upkeep`, per the Gemara, maskana) [where verse is works]; `p_rava_widow` (ein in `widow_high_priest`, per the Gemara, maskana) [where verse is works].

Sources: Temurah 5b:15; Temurah 5b:23; Temurah 5b:1; Rosh on Bava Metzia 5:19:1; Bava Metzia 65a:4; Temurah 5b:7; Temurah 5b:9; Temurah 6a:12; Temurah 6a:13; Temurah 6a:7; Temurah 5a:6; Rashi on Temurah 5a:6:1; Temurah 6a:4; Temurah 4b:14; Rashi on Temurah 6b:6:1; Temurah 5b:3; Temurah 5a:9; Temurah 5a:13; Temurah 5a:14; Temurah 6a:2; Temurah 5b:20.

### Rava, as Sha'ar HaMelekh reads it

Frame `rava/shaar_hamelech`. 16 rows count, 60 clashing pairs. Features named in its rows' conditions: `where`, `verse`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {verse}: fits as recorded

Rows: `p_rava_bikkurim` (ein in `teruma_before_bikkurim`, per the Gemara, maskana) [where verse is works]; `p_rava_blemished` (ein in `blemished_to_altar`, per the Gemara, maskana) [where verse is works]; `p_rava_cherem` (yesh in `priestly_cherem`, per the Gemara, maskana); `p_rava_firstborn` (yesh in `firstborn_redeemed`, per the Gemara, maskana); `p_rava_peah` (yesh in `peah_not_left`, per the Gemara, maskana); `p_rava_pledge` (ein in `pledge_taken`, per the Gemara, maskana) [where verse is works]; `p_rava_rapist` (yesh in `rapist_divorced`, per the Gemara, maskana); `p_rava_robbed` (ein in `robbed_changed`, per the Gemara, maskana) [where verse is works]; `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]; `p_rava_shabbat_slaughter` (ein in `slaughter_on_shabbat`, per Sha'ar HaMelekh, contested) [where where is outside]; `p_rava_shabbat_slaughter_verse` (ein in `slaughter_on_shabbat`, per Sha'ar HaMelekh, contested) [where verse is works]; `p_rava_temura` (ein in `temura_exchange`, per the Gemara, maskana) [where verse is works]; `p_rava_teruma_bad` (ein in `teruma_bad_for_good`, per the Gemara, maskana) [where verse is works]; `p_rava_teruma_kind` (yesh in `teruma_other_kind`, per the Gemara, maskana); `p_rava_unblemished` (ein in `unblemished_to_upkeep`, per the Gemara, maskana) [where verse is works]; `p_rava_widow` (ein in `widow_high_priest`, per the Gemara, maskana) [where verse is works].

Sources: Temurah 5b:15; Temurah 5b:23; Temurah 5b:1; Temurah 5b:7; Temurah 5b:9; Temurah 6a:12; Temurah 6a:13; Temurah 6a:7; Temurah 5a:6; Rashi on Temurah 5a:6:1; Temurah 6a:4; Temurah 4b:14; Rashi on Temurah 6b:6:1; Sha'ar HaMelekh on Mishneh Torah, Divorce 3:19:1; Temurah 5b:3; Temurah 5a:9; Temurah 5a:13; Temurah 5a:14; Temurah 6a:2; Temurah 5b:20.

### Rava, as Shach (R. Shabtai HaKohen) reads it

Frame `rava/siftei_kohen`. 15 rows count, 54 clashing pairs. Features named in its rows' conditions: `verse`.
Under those features: fits if filled: `stolen_sold_shabbat.verse` = works.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {verse}: fits if filled (1 value): `stolen_sold_shabbat.verse` = works

Rows: `p_rava_bikkurim` (ein in `teruma_before_bikkurim`, per the Gemara, maskana) [where verse is works]; `p_rava_blemished` (ein in `blemished_to_altar`, per the Gemara, maskana) [where verse is works]; `p_rava_cherem` (yesh in `priestly_cherem`, per the Gemara, maskana); `p_rava_firstborn` (yesh in `firstborn_redeemed`, per the Gemara, maskana); `p_rava_peah` (yesh in `peah_not_left`, per the Gemara, maskana); `p_rava_pledge` (ein in `pledge_taken`, per the Gemara, maskana) [where verse is works]; `p_rava_rapist` (yesh in `rapist_divorced`, per the Gemara, maskana); `p_rava_robbed` (ein in `robbed_changed`, per the Gemara, maskana) [where verse is works]; `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]; `p_rava_stolen_shabbat` (ein in `stolen_sold_shabbat`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'Because it could have been done in a permitted way.']; `p_rava_temura` (ein in `temura_exchange`, per the Gemara, maskana) [where verse is works]; `p_rava_teruma_bad` (ein in `teruma_bad_for_good`, per the Gemara, maskana) [where verse is works]; `p_rava_teruma_kind` (yesh in `teruma_other_kind`, per the Gemara, maskana); `p_rava_unblemished` (ein in `unblemished_to_upkeep`, per the Gemara, maskana) [where verse is works]; `p_rava_widow` (ein in `widow_high_priest`, per the Gemara, maskana) [where verse is works].

Sources: Temurah 5b:15; Temurah 5b:23; Temurah 5b:1; Temurah 5b:7; Temurah 5b:9; Temurah 6a:12; Temurah 6a:13; Temurah 6a:7; Temurah 5a:6; Rashi on Temurah 5a:6:1; Temurah 6a:4; Temurah 4b:14; Rashi on Temurah 6b:6:1; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 208:2:1; Bava Kamma 70b:17; Bava Kamma 71a:1; Temurah 5b:3; Temurah 5a:9; Temurah 5a:13; Temurah 5a:14; Temurah 6a:2; Temurah 5b:20.

### Rava, as Tosafot reads it

Frame `rava/tosafot`. 16 rows count, 60 clashing pairs. Features named in its rows' conditions: `level`, `verse`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {level, verse}: fits as recorded
- {kind, verse}: fits if filled (1 value): `general_rule.kind` = money
- {where, verse}: fits if filled (2 values): `divorce_against_oath.where` = act, `general_rule.where` = outside

Rows: `p_rava_bikkurim` (ein in `teruma_before_bikkurim`, per the Gemara, maskana) [where verse is works]; `p_rava_blemished` (ein in `blemished_to_altar`, per the Gemara, maskana) [where verse is works]; `p_rava_cherem` (yesh in `priestly_cherem`, per the Gemara, maskana); `p_rava_firstborn` (yesh in `firstborn_redeemed`, per the Gemara, maskana); `p_rava_oath_get` (ein in `divorce_against_oath`, per Tosafot, contested) [where level is oath]; `p_rava_passover` (ein in `passover_over_chametz`, per Tosafot, maskana) [where verse is works]; `p_rava_peah` (yesh in `peah_not_left`, per the Gemara, maskana); `p_rava_pledge` (ein in `pledge_taken`, per the Gemara, maskana) [where verse is works]; `p_rava_rapist_tosafot` (yesh in `rapist_divorced`, per Tosafot, maskana) [plain-text condition, not read: 'The divorce does take her out of his domain. What fails is that it is not for good, since he must take her back.']; `p_rava_robbed` (ein in `robbed_changed`, per the Gemara, maskana) [where verse is works]; `p_rava_rule` (yesh in `general_rule`, per own words, maskana) [where verse is undone/none]; `p_rava_temura` (ein in `temura_exchange`, per the Gemara, maskana) [where verse is works]; `p_rava_teruma_bad` (ein in `teruma_bad_for_good`, per the Gemara, maskana) [where verse is works]; `p_rava_teruma_kind` (yesh in `teruma_other_kind`, per the Gemara, maskana); `p_rava_unblemished` (ein in `unblemished_to_upkeep`, per the Gemara, maskana) [where verse is works]; `p_rava_widow` (ein in `widow_high_priest`, per the Gemara, maskana) [where verse is works].

Sources: Temurah 5b:15; Temurah 5b:23; Temurah 5b:1; Temurah 5b:7; Temurah 5b:9; Tosafot on Temurah 6a:14:1; Tosafot on Temurah 4b:14:1; Temurah 6a:12; Temurah 6a:13; Temurah 6a:7; Tosafot on Temurah 5a:1:1; Temurah 6a:4; Temurah 4b:14; Rashi on Temurah 6b:6:1; Temurah 5b:3; Temurah 5a:9; Temurah 5a:13; Temurah 5a:14; Temurah 6a:2; Temurah 5b:20.

### Rema (R. Moshe Isserles), plain reading

Frame `rema/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

No feature set fits.

Rows: `p_rema_oath_sale` (ein in `sale_against_oath`, per own words, contested); `p_rema_oath_sale_yd` (yesh in `sale_against_oath`, per own words, contested).

Sources: Shulchan Arukh, Choshen Mishpat 208:1; Shulchan Arukh, Yoreh De'ah 230:1.

### Rosh (R. Asher b. Yechiel), as Shach (R. Shabtai HaKohen) reads it

Frame `rosh/siftei_kohen`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {level}: fits if filled (1 value): `sale_with_interest.level` = ban
- {where}: fits if filled (1 value): `general_rule.where` = act
- {kind}: fits if filled (1 value): `general_rule.kind` = marriage

Rows: `p_rosh_interest_sale` (ein in `sale_with_interest`, per own words, maskana); `p_rosh_rule` (yesh in `general_rule`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'Of commandments, which no one can annul. An enactment or a ban, which can be released, is different.'].

Sources: Rosh on Bava Metzia 5:19:1; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 230:4:1; Turei Zahav on Shulchan Arukh, Yoreh De'ah 228:44; Mishneh LaMelech on Mishneh Torah, Creditor and Debtor 8:1:1.

### Shach (R. Shabtai HaKohen), plain reading

Frame `siftei_kohen/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {level}: fits as recorded
- {where}: fits if filled (1 value): `sale_against_oath.where` = act
- {verse}: fits if filled (1 value): `sale_on_shabbat.verse` = undone

Rows: `p_shach_oath_sale` (safek in `sale_against_oath`, per own words, maskana) [plain-text condition, not read: 'Because an oath too may be a prohibition that can be released, which on the Rosh's distinction Rava does not void.']; `p_shach_shabbat_sale` (ein in `sale_on_shabbat`, per own words, maskana) [plain-text condition, not read: 'Because it could have been done in a permitted way, on another day.'].

Sources: Siftei Kohen on Shulchan Arukh, Yoreh De'ah 230:4:1; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 208:2:1.

### Taz (Turei Zahav, R. David HaLevi Segal), plain reading

Frame `turei_zahav/plain`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `where`.
Under those features: fits if filled: `sale_against_oath.where` = outside.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {where}: fits if filled (1 value): `sale_against_oath.where` = outside
- {level}: fits if filled (1 value): `sale_with_interest.level` = ban *(degenerate)*
- {kind}: fits if filled (1 value): `general_rule.kind` = marriage

Rows: `p_taz_interest_sale` (ein in `sale_with_interest`, per own words, maskana) [where where is term]; `p_taz_oath_sale` (ein in `sale_against_oath`, per own words, maskana) [plain-text condition, not read: 'Because the oath is what forbids it, and not the sale itself.']; `p_taz_rule` (yesh in `general_rule`, per own words, maskana) [where where is act]; `p_taz_shabbat_sale` (ein in `sale_on_shabbat`, per own words, maskana) [where where is outside].

Sources: Turei Zahav on Shulchan Arukh, Choshen Mishpat 208:1; Turei Zahav on Shulchan Arukh, Yoreh De'ah 230:1.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `robbed_changed.verse` | none | 4 | `abaye/plain`, `abaye/raavad`, `abaye/rashba`, `abaye/tosafot` |
| `sale_with_interest.level` | ban | 4 | `mishneh_lamelech/plain`, `rashba/plain`, `rosh/siftei_kohen`, `l_mlm_kashya` |
| `general_rule.kind` | marriage | 2 | `rava/rosh`, `l_cloak_kashya` |
| `general_rule.where` | act | 2 | `l_slaughter_kashya`, `l_stolen_shabbat_kashya` |
| `coveted_purchase.where` | outside | 1 | `l_maggid_coveted_kashya` |
| `food_tool_pledge.verse` | none | 1 | `abaye/raavad` |
| `sale_against_oath.where` | outside | 1 | `turei_zahav/plain` |
| `stolen_sold_shabbat.verse` | works | 1 | `rava/siftei_kohen` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_abaye_interest_offer` (ein in `fixed_interest`, per the Gemara, deflected) in `abaye/plain` (tested on the features that reading names: `verse`): conflicts with that reading unless unknown values are filled: `fixed_interest.verse` = none. Sources: Temurah 6b:7; Temurah 6a:15; Rashi on Temurah 6b:1:1.
- `p_abaye_knife` (yesh in `food_tool_pledge`, per Tosafot, deflected) in `abaye/tosafot` (tested on the features that reading names: `verse`): conflicts with that reading unless unknown values are filled: `food_tool_pledge.verse` = undone, `robbed_changed.verse` = none. Sources: Tosafot on Temurah 6a:7:1; Bava Metzia 116a:5.
- `p_baraita_yavam_yosef` (yesh in `yavam_sale`, per Rav Yosef, deflected) in `baraita_ketubot_81b/rav_yosef` (the reading names no feature, so tested on the whole schema: `level`, `where`, `kind`, `verse`): fits with the other rows of that reading. Sources: Ketubot 81b:9; Ketubot 81b:10.
- `p_rava_interest_offer` (yesh in `fixed_interest`, per the Gemara, deflected) in `rava/plain` (tested on the features that reading names: `verse`): conflicts with that reading unless unknown values are filled: `fixed_interest.verse` = none. Sources: Temurah 6b:7; Temurah 6a:15; Rashi on Temurah 6b:1:1.
- `p_rava_oath_get_ask` (yesh in `divorce_against_oath`, per Tosafot, deflected) in `rava/tosafot` (tested on the features that reading names: `verse`): fits with the other rows of that reading. Sources: Tosafot on Temurah 6a:14:1.
- `p_rosh_ban_early` (yesh in `act_against_ban`, per Taz (Turei Zahav, R. David HaLevi Segal), rejected) in `rosh/turei_zahav` (the reading names no feature, so tested on the whole schema: `level`, `where`, `kind`, `verse`): conflicts with that reading unless unknown values are filled: `sale_with_interest.level` = oath. Sources: Turei Zahav on Shulchan Arukh, Yoreh De'ah 228:44.
- `p_tanna_bikkurim` (ein in `teruma_before_bikkurim`, per the Gemara, deflected) in `mishna_terumot_3/plain` (the reading names no feature, so tested on the whole schema: `level`, `where`, `kind`, `verse`): fits with the other rows of that reading. Sources: Temurah 5b:14.
- `p_tanna_blemished` (ein in `blemished_to_altar`, per the Gemara, deflected) in `mishna_temurah_5b_blemished/plain` (the reading names no feature, so tested on the whole schema: `level`, `where`, `kind`, `verse`): fits with the other rows of that reading. Sources: Temurah 5b:22.
- `p_tanna_cherem` (yesh in `priestly_cherem`, per the Gemara, deflected) in `mishna_temurah_5a_cherem/plain` (the reading names no feature, so tested on the whole schema: `level`, `where`, `kind`, `verse`): fits with the other rows of that reading. Sources: Temurah 5a:16.
- `p_tanna_firstborn` (yesh in `firstborn_redeemed`, per the Gemara, deflected) in `mishna_temurah_21a/plain` (the reading names no feature, so tested on the whole schema: `level`, `where`, `kind`, `verse`): fits with the other rows of that reading. Sources: Temurah 5b:5; Temurah 21a:4.
- `p_tanna_peah` (yesh in `peah_not_left`, per the Gemara, deflected) in `tanna_kamma_bk_94a/plain` (the reading names no feature, so tested on the whole schema: `level`, `where`, `kind`, `verse`): fits with the other rows of that reading. Sources: Temurah 6a:9.
- `p_tanna_pledge` (ein in `pledge_taken`, per the Gemara, deflected) in `mishna_bm_113a/plain` (the reading names no feature, so tested on the whole schema: `level`, `where`, `kind`, `verse`): fits with the other rows of that reading. Sources: Temurah 6a:6; Tosafot on Temurah 6a:6:1.
- `p_tanna_rapist` (yesh in `rapist_divorced`, per the Gemara, deflected) in `baraita_temurah_5a/plain` (the reading names no feature, so tested on the whole schema: `level`, `where`, `kind`, `verse`): fits with the other rows of that reading. Sources: Temurah 5a:4.
- `p_tanna_robbed` (ein in `robbed_changed`, per the Gemara, deflected) in `mishna_bk_93b/plain` (the reading names no feature, so tested on the whole schema: `level`, `where`, `kind`, `verse`): fits with the other rows of that reading. Sources: Temurah 6a:3; Rashi on Temurah 6a:3:1.
- `p_tanna_temura` (ein in `temura_exchange`, per the Gemara, deflected) in `mishna_temurah_2a/plain` (the reading names no feature, so tested on the whole schema: `level`, `where`, `kind`, `verse`): fits with the other rows of that reading. Sources: Temurah 5b:2; Temurah 2a:1.
- `p_tanna_teruma_bad` (ein in `teruma_bad_for_good`, per the Gemara, deflected) in `mishna_terumot_2/plain` (the reading names no feature, so tested on the whole schema: `level`, `where`, `kind`, `verse`): fits with the other rows of that reading. Sources: Temurah 5a:8.
- `p_tanna_teruma_kind` (yesh in `teruma_other_kind`, per the Gemara, deflected) in `mishna_terumot_2/plain` (the reading names no feature, so tested on the whole schema: `level`, `where`, `kind`, `verse`): fits with the other rows of that reading. Sources: Temurah 5a:11.
- `p_tanna_tithe` (yesh in `animal_tithe`, per the Gemara, deflected) in `mishna_temurah_21a/plain` (the reading names no feature, so tested on the whole schema: `level`, `where`, `kind`, `verse`): fits with the other rows of that reading. Sources: Temurah 5b:12; Temurah 21a:4.
- `p_tanna_unblemished` (ein in `unblemished_to_upkeep`, per the Gemara, deflected) in `mishna_temurah_6a_unblemished/plain` (the reading names no feature, so tested on the whole schema: `level`, `where`, `kind`, `verse`): fits with the other rows of that reading. Sources: Temurah 6a:1.
- `p_tanna_widow` (ein in `widow_high_priest`, per the Gemara, deflected) in `mishna_kiddushin_66b/plain` (the reading names no feature, so tested on the whole schema: `level`, `where`, `kind`, `verse`): fits with the other rows of that reading. Sources: Temurah 5b:19; Kiddushin 66b:15; Rashi on Temurah 5b:19:2.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'Because an oath too may be a prohibition that can be released, which on the Rosh's distinction Rava does not void.': `p_shach_oath_sale`.
- 'Because here the thing can stand only through the prohibition.': `p_mlm_oath_sale`.
- 'Because it could have been done in a permitted way, on another day.': `p_shach_shabbat_sale`.
- 'Because it could have been done in a permitted way.': `p_rava_stolen_shabbat`.
- 'Because the interest is returned, nothing forbidden remains in the sale.': `p_mlm_interest_sale`.
- 'Because the oath is what forbids it, and not the sale itself.': `p_taz_oath_sale`.
- 'For one of the reasons that limit Rava's rule: the act itself is not forbidden, it could have been done in a permitted way, or voiding it would not undo the sin.': `p_riva_passover_shaar`.
- 'He acquires it by the money, as one who robbed wool acquires it by making a garment.': `p_rambam_coveted`.
- 'Of commandments, which no one can annul. An enactment or a ban, which can be released, is different.': `p_rosh_rule`.
- 'Of goods priced in place of the interest: he returns the full five. A cloak or vessel is itself taken back.': `p_rambam_cloak`.
- 'Of goods that no one would recognize. He returns their worth.': `p_ramban_cloak`.
- 'Of things that are not used to prepare food: he need not return them until he is paid.': `p_rema_pledge`.
- 'Only of divorce: a get frees her in any case, and once the oath is broken nothing forbids him any longer, so he need not take her back.': `p_rava_oath_get_ketzot`.
- 'The divorce does take her out of his domain. What fails is that it is not for good, since he must take her back.': `p_rava_rapist_tosafot`.
- 'The sale stands. Yet the cloak itself is returned, so that people should not talk.': `p_rava_cloak`.
- 'Where it was acquired in a proper way, and the prohibition is removed.': `p_nimukei_cloak`.
- 'Where the thing can stand only through the prohibition, as with temura.': `p_mishneh_lamelech_rule`.
- `l_rema_two_glosses` (no feature parts it). Recorded answer: The Taz: here he deals with the laws of sale themselves, and in Yoreh De'ah he brings it only in passing. The Sma holds the reverse, and the Shakh rules that it is a doubt.
- `l_rosh_two_bans` (no feature parts it). Recorded answer: The Rosh changed his mind.
