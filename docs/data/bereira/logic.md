# Logic check for ברירה (`bereira`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `hangs_on` (own_choice / others), `law_level` (torah / rabbinic), `stipulation` (explicit / none).
Rows the text only raises (certainty: possible), left out of every reading: `p_yehuda_kutim_wineskin`, `p_yochanan_kutim_tosafot`, `p_shimon_split_stam`, `p_yose_bundle_tosafot`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

None.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_abba_vs_ayo`** (R. Yehuda (bar Ilai); raised by the Gemara; outcome teyuvta): `p_yehuda_animal_abba` (yesh in `animal_slaughtered_yt`, per R. Abba, rejected) vs `p_yehuda_ayo_stam` (ein in `eruv_conditional_sage`, per the Gemara, contested). One end is dropped in the map (`p_yehuda_animal_abba`). Put back into its reading, `p_yehuda_animal_abba` conflicts with that reading unless unknown values are filled (the reading names no feature, so tested on the whole schema). Features: the recorded values do not part the ends. The smallest fill found that would: `animal_slaughtered_yt.law_level` = torah (this value is not recorded; other unrecorded values may also part them). Recorded answer: R. Abba's reading falls; Rav Yosef identifies a different R. Yehuda (vessels). Sources: Chullin 14a:6; Chullin 14b:2; Chullin 14a:5; Yoma 56b:3; Yoma 56b:5; Beitzah 37b:19; Beitzah 38a:1; Chullin 14b:3; Chullin 14b:4.
- **`l_bh_dovecote_vs_met`** (Beit Hillel; raised by the Gemara; outcome answered): `p_bh_dovecote_stam` (ein in `dovecote_yt`, per the Gemara, contested) vs `p_bh_met_plain` (yesh in `met_bebayit`, per the Gemara, hava_amina). One end is dropped in the map (`p_bh_met_plain`). Put back into its reading, `p_bh_met_plain` conflicts with that reading unless unknown values are filled (the reading names no feature, so tested on the whole schema). Features: the recorded values do not part the ends. The smallest fill found that would: `dovecote_yt.law_level` = rabbinic (this value is not recorded; other unrecorded values may also part them). Recorded answer: Rabba: the corpse ruling is prospective only. Rava: it is retroactive, and the dovecote rule is about muktzeh. Sources: Beitzah 10a:14; Beitzah 10a:13; Beitzah 10a:16.
- **`l_hoshaya_barrel_vs_met`** (R. Hoshaya (also spelled Oshaya); raised by the Gemara; outcome answered): `p_hoshaya_barrel` (yesh in `partners_barrel_animal`, per own words, maskana) vs `p_hoshaya_met` (ein in `met_bebayit`, per the Gemara, maskana) [where law_level is torah]. The map records an answer. Features: recorded case values part the two ends on `law_level`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_hoshaya_barrel`, {law_level} fits as recorded. In the whole reading of `p_hoshaya_met`, {law_level} fits as recorded. Recorded answer: No swap: R. Oshaya rejects bereira in Torah law and accepts it in rabbinic law. Sources: Beitzah 37b:12; Beitzah 37b:14; Beitzah 37b:11; Beitzah 10a:17.
- **`l_nachman_water_vs_tithe`** (Rav Nachman; raised by the Gemara; outcome answered): `p_nachman_water_yesh` (yesh in `water_drawn_for_other`, per the Gemara, hava_amina) vs `p_nachman_kalbon` (ein in `brothers_kalbon_maaser`, per the Gemara, maskana). One end is dropped in the map (`p_nachman_water_yesh`). Put back into its reading, `p_nachman_water_yesh` conflicts with that reading unless unknown values are filled (the reading names no feature, so tested on the whole schema). Features: the recorded values do not part the ends. The smallest fill found that would: `water_drawn_for_other.law_level` = rabbinic (this value is not recorded; other unrecorded values may also part them). Recorded answer: The water dispute is recast as one about acquiring a find for another. Sources: Beitzah 39b:5; Beitzah 39b:9; Beitzah 39a:14; Beitzah 39a:15; Bekhorot 56b:18.
- **`l_p_rambam_brothers_yovel_contradicts_p_rambam_whichever`** (Rambam (Mishneh Torah); raised by Maharshal (Yam Shel Shlomo); outcome answered): `p_rambam_brothers_yovel` (ein in `brothers_divided`, per own words, maskana) vs `p_rambam_whichever` (safek in `get_whichever_i_want`, per Ran (R. Nissim of Gerona), maskana). The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `brothers_divided.hangs_on` = others (this value is not recorded; other unrecorded values may also part them). Recorded answer: Sha'ar HaMelekh: the rule that the claimant must bring proof does not apply here because the Jubilee is a mitzvah. Sources: Sha'ar HaMelekh on Mishneh Torah, Divorce 3:4:1; Mishneh Torah, Divorce 3:4; Mishneh Torah, Sabbatical Year and the Jubilee 11:20; Kessef Mishneh on Mishneh Torah, Sabbatical Year and the Jubilee 11:20:1; Ran on Gittin 12b:16; Beit Yosef, Even HaEzer 131:6:1.
- **`l_p_rambam_coin_contradicts_p_rambam_kutim`** (Rambam (Mishneh Torah); raised by Kesef Mishneh (R. Yosef Karo); outcome answered): `p_rambam_coin` (yesh in `maaser_coin`, per Kesef Mishneh (R. Yosef Karo), maskana) [where law_level is rabbinic] vs `p_rambam_kutim` (ein in `kutim_wine`, per own words, maskana) [where law_level is torah]. The map records an answer. Features: recorded case values and the rows' structured conditions part the two ends on `law_level`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rambam_coin`, {law_level} does not fit. In the whole reading of `p_rambam_kutim`, {law_level} fits if unknown values are filled. Recorded answer: Kesef Mishneh: the Rambam follows his own view that terumah nowadays is rabbinic, so bereira applies. R. Yosef Corcos instead says the case needs no bereira. Sources: Kessef Mishneh on Mishneh Torah, Second Tithes and Fourth Year's Fruit 4:16:1; Mishneh Torah, Tithes 7:1; Mishneh Torah, Second Tithes and Fourth Year's Fruit 4:15.
- **`l_p_rambam_courtyard_divided_contradicts_p_rambam_gentile`** (Rambam (Mishneh Torah); raised by Ran (R. Nissim of Gerona); outcome answered): `p_rambam_courtyard_divided` (yesh in `partners_vow_courtyard`, per Ran (R. Nissim of Gerona), hava_amina) [plain-text condition, not read: 'a courtyard large enough to divide, once divided: before that both are forbidden'] vs `p_rambam_gentile` (split in `gentile_partner_field`, per own words, maskana) [plain-text condition, not read: 'ein where tithes are Torah law (the Land of Israel); yesh where they are rabbinic (Syria)']. One end is a plain-text split, which the checker cannot place. Recorded answer: The Ran: it is self-evident that they entered the partnership on terms that neither could forbid the other's share after division, so no bereira is needed. Sources: Ran on Nedarim 46b:3:2; Mishneh Torah, Vows 7:4; Mishneh Torah, Heave Offerings 1:21; Mishneh Torah, Heave Offerings 1:20.
- **`l_p_rambam_kalbon_contradicts_p_rambam_dog_lm`** (Rambam (Mishneh Torah); raised by Lechem Mishneh (R. Avraham di Boton); outcome open): `p_rambam_kalbon` (ein in `brothers_kalbon_maaser`, per own words, maskana) vs `p_rambam_dog_lm` (yesh in `partners_dog_maaser`, per Lechem Mishneh (R. Avraham di Boton), contested). The map records it as left standing (teyuvta, open or teiku). Features: the recorded values do not part the ends. The smallest fill found that would: `partners_dog_maaser.law_level` = rabbinic (this value is not recorded; other unrecorded values may also part them). Recorded answer: He leaves the question open (צריך עיון). Sources: Lechem Mishneh on Mishneh Torah, Firstlings 6:10:2; Mishneh Torah, Things Forbidden on the Altar 4:17; Mishneh Torah, Firstlings 6:10.
- **`l_p_rambam_kalbon_contradicts_p_rambam_whichever`** (Rambam (Mishneh Torah); raised by Maharshal (Yam Shel Shlomo); outcome answered): `p_rambam_kalbon` (ein in `brothers_kalbon_maaser`, per own words, maskana) vs `p_rambam_whichever` (safek in `get_whichever_i_want`, per Ran (R. Nissim of Gerona), maskana). The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `brothers_kalbon_maaser.hangs_on` = others (this value is not recorded; other unrecorded values may also part them). Recorded answer: Sha'ar HaMelekh: for animal tithe any doubtful animal is exempt anyway, so the exemption fits a doubt too. Sources: Sha'ar HaMelekh on Mishneh Torah, Divorce 3:4:1; Mishneh Torah, Divorce 3:4; Mishneh Torah, Firstlings 6:10; Ran on Gittin 12b:16; Beit Yosef, Even HaEzer 131:6:1.
- **`l_p_rambam_kinim_contradicts_p_rambam_kutim`** (Rambam (Mishneh Torah); raised by Kesef Mishneh (R. Yosef Karo); outcome answered): `p_rambam_kinim` (not_this_principle in `kinim_two_women`, per Kesef Mishneh (R. Yosef Karo), maskana) vs `p_rambam_kutim` (ein in `kutim_wine`, per own words, maskana) [where law_level is torah]. One end is not_this_principle: there is no stance there to compare. Recorded answer: Even without a stipulation the women count as having stipulated, so the kohen's choice is not retroactive clarification. Sources: Kessef Mishneh on Mishneh Torah, Sacrifices Rendered Unfit 8:8:2; Mishneh Torah, Tithes 7:1; Mishneh Torah, Sacrifices Rendered Unfit 8:8.
- **`l_shimon_shab_vs_kutim`** (R. Shimon; raised by the Gemara; outcome answered): `p_shimon_shab_written` (yesh in `eruv_all_shabbatot`, per Rav Yosef, reversed) vs `p_shimon_kutim_stam` (ein in `kutim_wine`, per the Gemara, contested). One end is dropped in the map (`p_shimon_shab_written`, by a swap). Put back into its reading, `p_shimon_shab_written` fits with the other rows of that reading (the reading names no feature, so tested on the whole schema). Features: recorded case values part the two ends on `law_level`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_shimon_shab_written`, {law_level} fits as recorded. In the whole reading of `p_shimon_kutim_stam`, {law_level} fits as recorded. Recorded answer: Two answers: Rav Yosef swaps the names; Rava says Kutim wine rests on other grounds. A Torah/rabbinic split is proposed and set aside within Rav Yosef's view (37b:13-14). Sources: Eruvin 37b:12; Eruvin 37b:11.
- **`l_tos_meir_kutim_vs_brothers`** (R. Meir; raised by Tosafot; outcome answered): `p_meir_kutim` (yesh in `kutim_wine`, per the Gemara, maskana) vs `p_meir_brothers_rava` (safek in `brothers_divided`, per Rava, maskana). The map records an answer. Features: recorded case values part the two ends on `stipulation`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_meir_kutim`, {stipulation} fits as recorded. In the whole reading of `p_meir_brothers_rava`, {stipulation} fits as recorded. Recorded answer: Here he stipulates outright what he will separate; brothers who divide clarify nothing in advance. Sources: Tosafot on Eruvin 37a:1:4; Tosafot on Gittin 25b:1:2; Sukkah 24a:7; Eruvin 37b:19; Bekhorot 48a:7; Bekhorot 48a:8.
- **`l_tos_rav_yehuda_vs_die`** (R. Yehuda (bar Ilai); raised by Tosafot; outcome answered): `p_yehuda_sage_rav` (ein in `eruv_conditional_sage`, per Rav, contested) vs `p_yehuda_die_mesharshya` (yesh in `get_if_i_die`, per Rav Mesharshya, contested) [where hangs_on is others]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `eruv_conditional_sage.hangs_on` = own_choice (this value is not recorded; other unrecorded values may also part them). Recorded answer: Rav splits own choice from another's, as at the start of Gittin: the get and the gleanings hang on others, so R. Yehuda accepts bereira there; the eruv hangs on his own choice. Sources: Tosafot on Eruvin 36b:13:1; Tosafot on Gittin 25b:3:1; Tosafot on Yoma 56b:5:1; Eruvin 36b:9; Eruvin 36b:10; Gittin 25a:14; Gittin 25b:2; Gittin 25b:3.
- **`l_tos_rav_yehuda_vs_gleanings`** (R. Yehuda (bar Ilai); raised by Tosafot; outcome answered): `p_yehuda_sage_rav` (ein in `eruv_conditional_sage`, per Rav, contested) vs `p_yehuda_gleanings` (yesh in `poor_gleanings_hefker`, per the Gemara, contested). The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `eruv_conditional_sage.hangs_on` = own_choice (this value is not recorded; other unrecorded values may also part them). Recorded answer: Rav splits own choice from another's: what the poor glean hangs on others. Sources: Tosafot on Eruvin 36b:13:1; Tosafot on Gittin 25b:3:1; Tosafot on Yoma 56b:5:1; Eruvin 36b:9; Eruvin 36b:10; Bava Kamma 69a:14; Bava Kamma 69a:17.
- **`l_tos_rav_yehuda_vs_wineskin`** (R. Yehuda (bar Ilai); raised by Tosafot; outcome answered): `p_yehuda_sage_rav` (ein in `eruv_conditional_sage`, per Rav, contested) vs `p_yehuda_kutim_wineskin` (not_this_principle in `kutim_wine`, per the Gemara, contested) *(possible)*. One end is not_this_principle: there is no stance there to compare. Recorded answer: The wineskin answer in Chullin is only a deflection; the real proof that R. Yehuda rejects bereira is Ayo. This result rests on a row the text only raises (possible). Sources: Tosafot on Chullin 14b:1:1; Eruvin 36b:9; Eruvin 36b:10; Yoma 56b:2; Chullin 14b:1.
- **`l_tos_shimon_yosef_vs_kiddushin`** (R. Shimon; raised by Tosafot; outcome answered): `p_shimon_shab_ipuch` (ein in `eruv_all_shabbatot`, per Rav Yosef, contested) vs `p_shimon_kid_mesharshya` (yesh in `kiddushin_father_consents`, per Rav Mesharshya, contested) [where hangs_on is others]. The map records an answer. Features: recorded case values part the two ends on `hangs_on`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_shimon_shab_ipuch`, {hangs_on} fits as recorded. In the whole reading of `p_shimon_kid_mesharshya`, {hangs_on} fits as recorded. Recorded answer: Rav Yosef splits own choice from another's, like Rav Mesharshya: the eruv hangs on his own choice, the father's consent on another's. Rava, who does not split, concludes here that R. Shimon accepts bereira. Sources: Tosafot on Eruvin 37b:14:1; Tosafot on Gittin 26a:2:1; Eruvin 37b:12; Eruvin 37b:14; Gittin 25b:4; Gittin 25b:5; Gittin 26a:1.
- **`l_tos_shmuel_barrel_vs_get`** (Shmuel; raised by Tosafot; outcome answered): `p_shmuel_barrel` (ein in `partners_barrel_animal`, per the Gemara, contested) *(model-inferred)* vs `p_shmuel_get_tosafot` (yesh in `get_dying_shmuel`, per Tosafot, maskana) [where hangs_on is others]. The map records an answer. Features: recorded case values part the two ends on `hangs_on`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_shmuel_barrel`, {hangs_on} fits as recorded. In the whole reading of `p_shmuel_get_tosafot`, {hangs_on} fits if unknown values are filled. Recorded answer: The get hangs on another's act (his death); the barrel on the partners' own later choice. Gittin 25b adds: the get is bound to be clarified, which the barrel is not. Sources: Tosafot on Beitzah 37b:8:1; Tosafot on Gittin 25b:1:2; Beitzah 37b:8; Beitzah 37b:9; Gittin 75b:3.
- **`l_tos_yehuda_chests_vs_die`** (R. Yehuda (bar Ilai); raised by Tosafot; outcome answered): `p_yehuda_chests` (ein in `temple_chests`, per the Gemara, maskana) vs `p_yehuda_die_mesharshya` (yesh in `get_if_i_die`, per Rav Mesharshya, contested) [where hangs_on is others]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `temple_chests.hangs_on` = own_choice (this value is not recorded; other unrecorded values may also part them). Recorded answer: Bereira on another's choice works only where one stipulated, as the get 'if I die' does; the chests had no stipulation. Yoma 56b: or the chests count as one's own choice. Sources: Tosafot on Eruvin 36b:13:1; Tosafot on Gittin 25b:3:1; Yoma 55b:5; Gittin 25a:14; Gittin 25b:2; Gittin 25b:3.
- **`l_tos_yehuda_chests_vs_gleanings`** (R. Yehuda (bar Ilai); raised by Tosafot; outcome answered): `p_yehuda_chests` (ein in `temple_chests`, per the Gemara, maskana) vs `p_yehuda_gleanings` (yesh in `poor_gleanings_hefker`, per the Gemara, contested). The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `temple_chests.hangs_on` = own_choice (this value is not recorded; other unrecorded values may also part them). Recorded answer: Bereira on another's choice works only where one stipulated; the chests had no stipulation. Yoma 56b answers instead that the chests count as one's own choice: the bird-offerings are fixed by the owners' purchase or by the priest acting for them. Sources: Tosafot on Eruvin 36b:13:1; Tosafot on Gittin 25b:3:1; Yoma 55b:5; Bava Kamma 69a:14; Bava Kamma 69a:17.
- **`l_tos_yochanan_kutim_vs_brothers`** (R. Yochanan; raised by Tosafot; outcome answered): `p_yochanan_kutim_tosafot` (yesh in `kutim_wine`, per Tosafot, maskana) *(possible)* [where stipulation is explicit] vs `p_yochanan_brothers` (ein in `brothers_divided`, per the Gemara, maskana). The map records an answer. Features: recorded case values part the two ends on `stipulation`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_yochanan_kutim_tosafot`, {stipulation} fits if unknown values are filled. In the whole reading of `p_yochanan_brothers`, {stipulation} fits as recorded. Recorded answer: Perhaps R. Yochanan does not reject bereira where one stipulates explicitly. His rejection in a get (Gittin 25a) is different: 'and he shall write for her' needs the get clarified when it is written. Tosafot Eruvin 37a doubt the first half, since R. Yochanan rejects bereira in a get even where it is spelled out. This result rests on a row the text only raises (possible). Sources: Tosafot on Bava Kamma 69b:6:1; Beitzah 37b:16; Bava Kamma 69b:4; Bava Kamma 69b:5.
- **`l_tos_yose_coin_vs_die`** (R. Yose; raised by Tosafot; outcome answered): `p_yose_coin_ipuch` (ein in `maaser_coin`, per the Gemara, maskana) vs `p_yose_die_tosafot` (yesh in `get_if_i_die`, per Tosafot, maskana) [plain-text condition, not read: 'where the matter is bound to be clarified (he will either live or die)']. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `maaser_coin.hangs_on` = own_choice (this value is not recorded; other unrecorded values may also part them). Recorded answer: The get is bound to be clarified (he lives or dies); the coin may never come up from the purse. Sources: Tosafot on Gittin 25b:1:3; Tosafot on Eruvin 37a:1:5; Eruvin 37b:5; Eruvin 37b:6; Gittin 73b:14; Tosafot on Gittin 73b:15:1.
- **`l_tos_yose_kutim_vs_die`** (R. Yose; raised by Tosafot; outcome answered): `p_yose_kutim` (ein in `kutim_wine`, per the Gemara, maskana) vs `p_yose_die_tosafot` (yesh in `get_if_i_die`, per Tosafot, maskana) [plain-text condition, not read: 'where the matter is bound to be clarified (he will either live or die)']. The map records an answer. Features: recorded case values part the two ends on `hangs_on`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_yose_kutim`, {hangs_on} fits as recorded. In the whole reading of `p_yose_die_tosafot`, {hangs_on} fits if unknown values are filled. Recorded answer: Whoever splits own choice from another's has no difficulty. For whoever does not: a get 'if I die' is bound to be clarified, since he will live or die; Kutim wine may never be separated. Sukkah adds that Rava gives R. Yose the wineskin reason and Rabba 'first fruits whose remainder is recognisable'. Sources: Tosafot on Eruvin 37a:1:5; Tosafot on Gittin 25b:1:3; Tosafot on Sukkah 24a:1:1; Eruvin 37a:3; Eruvin 37a:4; Gittin 73b:14; Tosafot on Gittin 73b:15:1.
- **`l_yehuda_gleanings_vs_kutim`** (R. Yehuda (bar Ilai); raised by the Gemara; outcome open): `p_yehuda_gleanings` (yesh in `poor_gleanings_hefker`, per the Gemara, contested) vs `p_yehuda_kutim_stam` (ein in `kutim_wine`, per the Gemara, contested). The map records it as left standing (teyuvta, open or teiku). Features: recorded case values part the two ends on `hangs_on`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_yehuda_gleanings`, {hangs_on} fits if unknown values are filled. In the whole reading of `p_yehuda_kutim_stam`, {hangs_on} fits if unknown values are filled. Recorded answer: The Gemara answers by swapping R. Yehuda and R. Dosa (69a:16-17). That the answer lapses once 69b:6 keeps 'nilkat' is our reading, not the Gemara's. Sources: Bava Kamma 69a:17; Bava Kamma 69a:14; Sukkah 24a:5; Sukkah 24a:7; Eruvin 36b:13.
- **`l_yochanan_ipuch_vs_brothers`** (R. Yochanan; raised by the Gemara; outcome teyuvta): `p_yochanan_barrel_ipuch` (yesh in `partners_barrel_animal`, per the Gemara, rejected) vs `p_yochanan_brothers` (ein in `brothers_divided`, per the Gemara, maskana). One end is dropped in the map (`p_yochanan_barrel_ipuch`, by a swap). Put back into its reading, `p_yochanan_barrel_ipuch` conflicts with that reading whatever the unknown values (tested on the features that reading names): `p_yochanan_ayo`. Features: recorded case values part the two ends on `law_level`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_yochanan_barrel_ipuch`, {law_level} does not fit. In the whole reading of `p_yochanan_brothers`, {law_level} fits as recorded. Recorded answer: The rabbinic-law escape fails too (Ayo), so the swap is withdrawn (38a:3). The text does not say תיובתא; the challenge simply stands. Sources: Beitzah 37b:16; Beitzah 37b:15; Bava Kamma 69b:4; Bava Kamma 69b:5.
- **`l_yochanan_tsnuim_vs_brothers`** (R. Yochanan; raised by the Gemara; outcome answered): `p_yochanan_tsnuim` (yesh in `tsnuim_redemption`, per the Gemara, rejected) vs `p_yochanan_brothers` (ein in `brothers_divided`, per the Gemara, maskana). One end is dropped in the map (`p_yochanan_tsnuim`). Put back into its reading, `p_yochanan_tsnuim` conflicts with that reading whatever the unknown values (tested on the features that reading names): `p_yochanan_ayo`. Features: the recorded values do not part the ends. The smallest fill found that would: `tsnuim_redemption.law_level` = rabbinic (this value is not recorded; other unrecorded values may also part them). Recorded answer: Keep the reading 'nilkat'; R. Yochanan relied on a different anonymous Mishna (the thief from a thief). Sources: Bava Kamma 69b:3; Bava Kamma 69b:4; Bava Kamma 69b:5; Beitzah 37b:16.
- **`l_yose_bundle_vs_kutim`** (R. Yose; raised by the Gemara; outcome answered): `p_yose_bundle_written` (yesh in `amhaaretz_bundle`, per the Gemara, reversed) vs `p_yose_kutim` (ein in `kutim_wine`, per the Gemara, maskana). One end is dropped in the map (`p_yose_bundle_written`, by a swap). Put back into its reading, `p_yose_bundle_written` conflicts with that reading unless unknown values are filled (the reading names no feature, so tested on the whole schema). Features: the recorded values do not part the ends. The smallest fill found that would: `amhaaretz_bundle.hangs_on` = others (this value is not recorded; other unrecorded values may also part them). Recorded answer: The names in the baraita are swapped. Sources: Eruvin 37b:2; Eruvin 37a:3; Eruvin 37a:4.
- **`l_yose_coin_vs_kutim`** (R. Yose; raised by the Gemara; outcome answered): `p_yose_coin_written` (yesh in `maaser_coin`, per the Gemara, reversed) vs `p_yose_kutim` (ein in `kutim_wine`, per the Gemara, maskana). One end is dropped in the map (`p_yose_coin_written`, by a swap). Put back into its reading, `p_yose_coin_written` conflicts with that reading unless unknown values are filled (the reading names no feature, so tested on the whole schema). Features: the recorded values do not part the ends. The smallest fill found that would: `maaser_coin.hangs_on` = others (this value is not recorded; other unrecorded values may also part them). Recorded answer: Swapped too, and the swap is proven from the seifa. Sources: Eruvin 37b:4; Eruvin 37b:5; Eruvin 37a:3; Eruvin 37a:4.
- **`l_yose_kinim_vs_kutim`** (R. Yose; raised by the Gemara; outcome answered): `p_yose_kinim_stam` (yesh in `kinim_two_women`, per the Gemara, hava_amina) vs `p_yose_kutim` (ein in `kutim_wine`, per the Gemara, maskana). One end is dropped in the map (`p_yose_kinim_stam`). Put back into its reading, `p_yose_kinim_stam` conflicts with that reading unless unknown values are filled (the reading names no feature, so tested on the whole schema). Features: the recorded values do not part the ends. The smallest fill found that would: `kinim_two_women.hangs_on` = others (this value is not recorded; other unrecorded values may also part them). Recorded answer: Rabba: the women stipulated. Sources: Eruvin 37a:4; Eruvin 37a:3.

## 3. Readings with clashing rows

23 readings with rows whose stances clash; 34 hold one stance throughout (or have one row).

### Mar Zutra, plain reading

Frame `mar_zutra/plain`. 1 row counts, 1 clashing pair. Features named in its rows' conditions: `law_level`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {law_level}: fits as recorded

Rows: `p_mar_zutra_barrel` (split in `partners_barrel_animal`, per own words, maskana) *(model-inferred)* [yesh where law_level is rabbinic; ein where law_level is torah].

Sources: Beitzah 38a:3; Beitzah 38a:4.

### R. Hoshaya (also spelled Oshaya), plain reading, taking the alternative `p_hoshaya_barrel`

Frame `r_hoshaya/plain #p_hoshaya_barrel`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `law_level`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {law_level}: fits as recorded
- {hangs_on}: fits if filled (1 value): `met_bebayit.hangs_on` = others
- {stipulation}: fits if filled (2 values): `met_bebayit.stipulation` = none, `partners_barrel_animal.stipulation` = explicit

Rows: `p_hoshaya_barrel` (yesh in `partners_barrel_animal`, per own words, maskana); `p_hoshaya_met` (ein in `met_bebayit`, per the Gemara, maskana) [where law_level is torah].

Sources: Beitzah 37b:11; Beitzah 37b:14; Beitzah 10a:17.

### R. Hoshaya (also spelled Oshaya), plain reading, taking the alternative `p_hoshaya_split`

Frame `r_hoshaya/plain #p_hoshaya_split`. 2 rows count, 2 clashing pairs. Features named in its rows' conditions: `law_level`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {law_level}: fits as recorded

Rows: `p_hoshaya_met` (ein in `met_bebayit`, per the Gemara, maskana) [where law_level is torah]; `p_hoshaya_split` (split in `partners_barrel_animal`, per the Gemara, maskana) [yesh where law_level is rabbinic; ein where law_level is torah].

Sources: Beitzah 37b:14; Beitzah 10a:17; Beitzah 38a:3.

### R. Meir, as Rava reads it

Frame `r_meir/rava`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {stipulation}: fits as recorded
- {hangs_on}: fits if filled (1 value): `brothers_divided.hangs_on` = others

Rows: `p_meir_brothers_rava` (safek in `brothers_divided`, per Rava, maskana); `p_meir_kutim` (yesh in `kutim_wine`, per the Gemara, maskana).

Sources: Bekhorot 48a:7; Bekhorot 48a:8; Sukkah 24a:7; Eruvin 37b:19.

### R. Shimon, as Rav Mesharshya reads it

Frame `r_shimon/rav_mesharshya`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `hangs_on`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {hangs_on}: fits as recorded
- {law_level}: fits if filled (1 value): `kiddushin_father_consents.law_level` = rabbinic
- {stipulation}: fits if filled (1 value): `kiddushin_father_consents.stipulation` = none

Rows: `p_shimon_kid_mesharshya` (yesh in `kiddushin_father_consents`, per Rav Mesharshya, contested) [where hangs_on is others]; `p_shimon_kutim_stam` (ein in `kutim_wine`, per the Gemara, contested).

Sources: Gittin 25b:4; Gittin 25b:5; Gittin 26a:1; Eruvin 37b:12.

### R. Yehuda (bar Ilai), plain reading

Frame `r_yehuda/plain`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {hangs_on}: fits if filled (2 values): `eruv_conditional_sage.hangs_on` = own_choice, `temple_chests.hangs_on` = own_choice
- {stipulation}: fits if filled (3 values): `eruv_conditional_sage.stipulation` = explicit, `poor_gleanings_hefker.stipulation` = none, `temple_chests.stipulation` = explicit

Rows: `p_yehuda_ayo_stam` (ein in `eruv_conditional_sage`, per the Gemara, contested); `p_yehuda_chests` (ein in `temple_chests`, per the Gemara, maskana); `p_yehuda_gleanings` (yesh in `poor_gleanings_hefker`, per the Gemara, contested); `p_yehuda_kutim_stam` (ein in `kutim_wine`, per the Gemara, contested).

Sources: Yoma 56b:3; Yoma 56b:5; Beitzah 37b:19; Beitzah 38a:1; Chullin 14b:3; Chullin 14b:4; Yoma 55b:5; Bava Kamma 69a:14; Bava Kamma 69a:17; Sukkah 24a:5; Sukkah 24a:7; Eruvin 36b:13.

### R. Yehuda (bar Ilai), as Rav reads it

Frame `r_yehuda/rav`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {hangs_on}: fits if filled (2 values): `eruv_conditional_sage.hangs_on` = own_choice, `temple_chests.hangs_on` = own_choice
- {stipulation}: fits if filled (3 values): `eruv_conditional_sage.stipulation` = explicit, `poor_gleanings_hefker.stipulation` = none, `temple_chests.stipulation` = explicit

Rows: `p_yehuda_chests` (ein in `temple_chests`, per the Gemara, maskana); `p_yehuda_gleanings` (yesh in `poor_gleanings_hefker`, per the Gemara, contested); `p_yehuda_kutim_stam` (ein in `kutim_wine`, per the Gemara, contested); `p_yehuda_sage_rav` (ein in `eruv_conditional_sage`, per Rav, contested).

Sources: Yoma 55b:5; Bava Kamma 69a:14; Bava Kamma 69a:17; Sukkah 24a:5; Sukkah 24a:7; Eruvin 36b:13; Eruvin 36b:9; Eruvin 36b:10.

### R. Yehuda (bar Ilai), as Rav Mesharshya reads it

Frame `r_yehuda/rav_mesharshya`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `hangs_on`.
Under those features: fits if filled: `eruv_conditional_sage.hangs_on` = own_choice, `temple_chests.hangs_on` = own_choice.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {hangs_on}: fits if filled (2 values): `eruv_conditional_sage.hangs_on` = own_choice, `temple_chests.hangs_on` = own_choice
- {stipulation}: fits if filled (4 values): `eruv_conditional_sage.stipulation` = explicit, `get_if_i_die.stipulation` = none, `poor_gleanings_hefker.stipulation` = none, `temple_chests.stipulation` = explicit

Rows: `p_yehuda_ayo_stam` (ein in `eruv_conditional_sage`, per the Gemara, contested); `p_yehuda_chests` (ein in `temple_chests`, per the Gemara, maskana); `p_yehuda_die_mesharshya` (yesh in `get_if_i_die`, per Rav Mesharshya, contested) [where hangs_on is others]; `p_yehuda_gleanings` (yesh in `poor_gleanings_hefker`, per the Gemara, contested); `p_yehuda_kutim_mesharshya` (ein in `kutim_wine`, per Rav Mesharshya, contested) [where hangs_on is own_choice].

Sources: Yoma 56b:3; Yoma 56b:5; Beitzah 37b:19; Beitzah 38a:1; Chullin 14b:3; Chullin 14b:4; Yoma 55b:5; Gittin 25a:14; Gittin 25b:2; Gittin 25b:3; Bava Kamma 69a:14; Bava Kamma 69a:17; Gittin 25a:15.

### R. Yehuda (bar Ilai), as Rava reads it

Frame `r_yehuda/rava`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {hangs_on}: fits if filled (2 values): `eruv_conditional_sage.hangs_on` = own_choice, `temple_chests.hangs_on` = own_choice
- {law_level}: fits if filled (3 values): `get_if_i_die.law_level` = torah, `poor_gleanings_hefker.law_level` = torah, `temple_chests.law_level` = rabbinic
- {stipulation}: fits if filled (4 values): `eruv_conditional_sage.stipulation` = none, `get_if_i_die.stipulation` = explicit, `poor_gleanings_hefker.stipulation` = explicit, `temple_chests.stipulation` = none

Rows: `p_yehuda_ayo_stam` (ein in `eruv_conditional_sage`, per the Gemara, contested); `p_yehuda_chests` (ein in `temple_chests`, per the Gemara, maskana); `p_yehuda_die_rava` (yesh in `get_if_i_die`, per Rava, contested); `p_yehuda_gleanings` (yesh in `poor_gleanings_hefker`, per the Gemara, contested).

Sources: Yoma 56b:3; Yoma 56b:5; Beitzah 37b:19; Beitzah 38a:1; Chullin 14b:3; Chullin 14b:4; Yoma 55b:5; Gittin 25a:13; Gittin 26a:2; Bava Kamma 69a:14; Bava Kamma 69a:17.

### R. Yehuda (bar Ilai), as Tosafot reads it

Frame `r_yehuda/tosafot`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {hangs_on}: fits if filled (2 values): `eruv_conditional_sage.hangs_on` = own_choice, `temple_chests.hangs_on` = own_choice
- {stipulation}: fits if filled (3 values): `eruv_conditional_sage.stipulation` = explicit, `poor_gleanings_hefker.stipulation` = none, `temple_chests.stipulation` = explicit

Rows: `p_yehuda_ayo_stam` (ein in `eruv_conditional_sage`, per the Gemara, contested); `p_yehuda_chests` (ein in `temple_chests`, per the Gemara, maskana); `p_yehuda_gleanings` (yesh in `poor_gleanings_hefker`, per the Gemara, contested); `p_yehuda_kutim_tosafot` (ein in `kutim_wine`, per Tosafot, maskana).

Sources: Yoma 56b:3; Yoma 56b:5; Beitzah 37b:19; Beitzah 38a:1; Chullin 14b:3; Chullin 14b:4; Yoma 55b:5; Bava Kamma 69a:14; Bava Kamma 69a:17; Tosafot on Yoma 56b:1:1; Tosafot on Sukkah 24a:1:1.

### R. Yehuda (bar Ilai), as Ulla reads it

Frame `r_yehuda/ulla`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {stipulation}: fits if filled (3 values): `eruv_conditional_sage.stipulation` = explicit, `poor_gleanings_hefker.stipulation` = explicit, `temple_chests.stipulation` = none
- {hangs_on, law_level}: fits if filled (3 values): `poor_gleanings_hefker.law_level` = rabbinic, `temple_chests.hangs_on` = others, `temple_chests.law_level` = torah

Rows: `p_yehuda_chests` (ein in `temple_chests`, per the Gemara, maskana); `p_yehuda_gleanings` (yesh in `poor_gleanings_hefker`, per the Gemara, contested); `p_yehuda_kutim_ulla` (yesh in `kutim_wine`, per Ulla, contested); `p_yehuda_sage_ulla` (yesh in `eruv_conditional_sage`, per Ulla, contested).

Sources: Yoma 55b:5; Bava Kamma 69a:14; Bava Kamma 69a:17; Eruvin 37a:2; Eruvin 37a:3; Eruvin 36b:4.

### R. Yose, as Tosafot reads it

Frame `r_yose/tosafot`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {hangs_on}: fits if filled (2 values): `amhaaretz_bundle.hangs_on` = own_choice, `maaser_coin.hangs_on` = own_choice
- {law_level}: fits if filled (3 values): `amhaaretz_bundle.law_level` = torah, `get_if_i_die.law_level` = rabbinic, `maaser_coin.law_level` = torah
- {stipulation}: fits if filled (3 values): `amhaaretz_bundle.stipulation` = explicit, `get_if_i_die.stipulation` = none, `maaser_coin.stipulation` = explicit

Rows: `p_yose_bundle_ipuch` (ein in `amhaaretz_bundle`, per the Gemara, maskana); `p_yose_coin_ipuch` (ein in `maaser_coin`, per the Gemara, maskana); `p_yose_die_tosafot` (yesh in `get_if_i_die`, per Tosafot, maskana) [plain-text condition, not read: 'where the matter is bound to be clarified (he will either live or die)']; `p_yose_kutim` (ein in `kutim_wine`, per the Gemara, maskana).

Sources: Eruvin 37b:3; Eruvin 37b:5; Eruvin 37b:6; Gittin 73b:14; Tosafot on Gittin 25b:1:3; Tosafot on Gittin 73b:15:1; Eruvin 37a:3; Eruvin 37a:4.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 11 rows count, 30 clashing pairs. Features named in its rows' conditions: `law_level`.
Under those features: fits if filled: `partners_vow_courtyard.law_level` = rabbinic, `pit_bucket.law_level` = rabbinic.
Plain-text splits it cannot place: `p_rambam_gentile`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {law_level}: fits if filled (2 values): `partners_vow_courtyard.law_level` = rabbinic, `pit_bucket.law_level` = rabbinic
- {hangs_on, stipulation}: fits if filled (10 values): `brothers_divided.hangs_on` = others, `brothers_kalbon_maaser.hangs_on` = others, `eruv_all_shabbatot.stipulation` = none, `eruv_five_people.stipulation` = none, `met_bebayit.hangs_on` = others, `partners_barrel_animal.stipulation` = none, `partners_vow_courtyard.hangs_on` = own_choice, `partners_vow_courtyard.stipulation` = none, `pit_bucket.hangs_on` = own_choice, `pit_bucket.stipulation` = none

Rows: `p_rambam_barrel` (yesh in `partners_barrel_animal`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_brothers_movables` (ein in `brothers_divided`, per own words, maskana); `p_rambam_brothers_neighbors` (ein in `brothers_divided`, per own words, maskana); `p_rambam_brothers_yovel` (ein in `brothers_divided`, per own words, maskana); `p_rambam_courtyard` (yesh in `partners_vow_courtyard`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'only where the courtyard is too small to divide']; `p_rambam_five` (yesh in `eruv_five_people`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_kalbon` (ein in `brothers_kalbon_maaser`, per own words, maskana); `p_rambam_kutim` (ein in `kutim_wine`, per own words, maskana) [where law_level is torah]; `p_rambam_met` (ein in `met_bebayit`, per own words, maskana) *(model-inferred)*; `p_rambam_pit` (yesh in `pit_bucket`, per own words, maskana) *(model-inferred)*; `p_rambam_shabbatot` (yesh in `eruv_all_shabbatot`, per own words, maskana) [where law_level is rabbinic].

Sources: Mishneh Torah, Rest on a Holiday 5:20; Mishneh Torah, Sales 13:12; Mishneh Torah, Neighbors 2:12; Maggid Mishneh on Mishneh Torah, Neighbors 2:12:2; Mishneh Torah, Sabbatical Year and the Jubilee 11:20; Kessef Mishneh on Mishneh Torah, Sabbatical Year and the Jubilee 11:20:1; Mishneh Torah, Vows 7:4; Mishneh Torah, Eruvin 8:7; Maggid Mishneh on Mishneh Torah, Eruvin 8:7:1; Mishneh Torah, Firstlings 6:10; Mishneh Torah, Tithes 7:1; Mishneh Torah, Defilement by a Corpse 7:2; Mishneh Torah, Damages to Property 12:7.

### Rambam (Mishneh Torah), as Beit Yosef (R. Yosef Karo) reads it

Frame `rambam/beit_yosef`. 12 rows count, 36 clashing pairs. Features named in its rows' conditions: `law_level`.
Under those features: fits if filled: `partners_vow_courtyard.law_level` = rabbinic, `pit_bucket.law_level` = rabbinic.
Plain-text splits it cannot place: `p_rambam_gentile`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {law_level}: fits if filled (2 values): `partners_vow_courtyard.law_level` = rabbinic, `pit_bucket.law_level` = rabbinic
- {hangs_on, stipulation}: fits if filled (12 values): `brothers_divided.hangs_on` = others, `brothers_kalbon_maaser.hangs_on` = others, `eruv_all_shabbatot.stipulation` = none, `eruv_five_people.stipulation` = none, `met_bebayit.hangs_on` = others, `partners_barrel_animal.stipulation` = none, `partners_vow_courtyard.hangs_on` = own_choice, `partners_vow_courtyard.stipulation` = none, `pit_bucket.hangs_on` = own_choice, `pit_bucket.stipulation` = none, `shituf_techumin.hangs_on` = own_choice, `shituf_techumin.stipulation` = none

Rows: `p_rambam_barrel` (yesh in `partners_barrel_animal`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_brothers_movables` (ein in `brothers_divided`, per own words, maskana); `p_rambam_brothers_neighbors` (ein in `brothers_divided`, per own words, maskana); `p_rambam_brothers_yovel` (ein in `brothers_divided`, per own words, maskana); `p_rambam_courtyard` (yesh in `partners_vow_courtyard`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'only where the courtyard is too small to divide']; `p_rambam_five` (yesh in `eruv_five_people`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_kalbon` (ein in `brothers_kalbon_maaser`, per own words, maskana); `p_rambam_kutim` (ein in `kutim_wine`, per own words, maskana) [where law_level is torah]; `p_rambam_met` (ein in `met_bebayit`, per own words, maskana) *(model-inferred)*; `p_rambam_pit` (yesh in `pit_bucket`, per own words, maskana) *(model-inferred)*; `p_rambam_shabbatot` (yesh in `eruv_all_shabbatot`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_shituf` (yesh in `shituf_techumin`, per Beit Yosef (R. Yosef Karo), maskana) [where law_level is rabbinic].

Sources: Mishneh Torah, Rest on a Holiday 5:20; Mishneh Torah, Sales 13:12; Mishneh Torah, Neighbors 2:12; Maggid Mishneh on Mishneh Torah, Neighbors 2:12:2; Mishneh Torah, Sabbatical Year and the Jubilee 11:20; Kessef Mishneh on Mishneh Torah, Sabbatical Year and the Jubilee 11:20:1; Mishneh Torah, Vows 7:4; Mishneh Torah, Eruvin 8:7; Maggid Mishneh on Mishneh Torah, Eruvin 8:7:1; Mishneh Torah, Firstlings 6:10; Mishneh Torah, Tithes 7:1; Mishneh Torah, Defilement by a Corpse 7:2; Mishneh Torah, Damages to Property 12:7; Mishneh Torah, Eruvin 6:18; Beit Yosef, Orach Chayim 413:6:1.

### Rambam (Mishneh Torah), as Kesef Mishneh (R. Yosef Karo) reads it, taking the alternative `p_rambam_bundle`

Frame `rambam/kesef_mishneh #p_rambam_bundle`. 14 rows count, 55 clashing pairs. Features named in its rows' conditions: `law_level`.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_rambam_gentile`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {hangs_on, law_level}: fits if filled (7 values): `brothers_divided.hangs_on` = own_choice, `brothers_kalbon_maaser.hangs_on` = own_choice, `met_bebayit.hangs_on` = own_choice, `partners_vow_courtyard.law_level` = rabbinic, `pit_bucket.law_level` = rabbinic, `sotah_scrolls_mixed.hangs_on` = others, `sotah_scrolls_mixed.law_level` = torah
- {law_level, stipulation}: fits if filled (11 values): `amhaaretz_bundle.stipulation` = explicit, `eruv_all_shabbatot.stipulation` = explicit, `eruv_five_people.stipulation` = explicit, `maaser_coin.stipulation` = explicit, `partners_barrel_animal.stipulation` = explicit, `partners_vow_courtyard.law_level` = rabbinic, `partners_vow_courtyard.stipulation` = explicit, `pit_bucket.law_level` = rabbinic, `pit_bucket.stipulation` = explicit, `sotah_scrolls_mixed.law_level` = rabbinic, `sotah_scrolls_mixed.stipulation` = none
- {hangs_on, stipulation}: fits if filled (17 values): `amhaaretz_bundle.hangs_on` = own_choice, `amhaaretz_bundle.stipulation` = none, `brothers_divided.hangs_on` = others, `brothers_kalbon_maaser.hangs_on` = others, `eruv_all_shabbatot.stipulation` = none, `eruv_five_people.stipulation` = none, `maaser_coin.hangs_on` = own_choice, `maaser_coin.stipulation` = none, `met_bebayit.hangs_on` = others, `met_bebayit.stipulation` = none, `partners_barrel_animal.stipulation` = none, `partners_vow_courtyard.hangs_on` = own_choice, `partners_vow_courtyard.stipulation` = none, `pit_bucket.hangs_on` = own_choice, `pit_bucket.stipulation` = none, `sotah_scrolls_mixed.hangs_on` = others, `sotah_scrolls_mixed.stipulation` = explicit

Rows: `p_rambam_barrel` (yesh in `partners_barrel_animal`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_brothers_movables` (ein in `brothers_divided`, per own words, maskana); `p_rambam_brothers_neighbors` (ein in `brothers_divided`, per own words, maskana); `p_rambam_brothers_yovel` (ein in `brothers_divided`, per own words, maskana); `p_rambam_bundle` (yesh in `amhaaretz_bundle`, per Kesef Mishneh (R. Yosef Karo), maskana) [where law_level is rabbinic]; `p_rambam_coin` (yesh in `maaser_coin`, per Kesef Mishneh (R. Yosef Karo), maskana) [where law_level is rabbinic]; `p_rambam_courtyard` (yesh in `partners_vow_courtyard`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'only where the courtyard is too small to divide']; `p_rambam_five` (yesh in `eruv_five_people`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_kalbon` (ein in `brothers_kalbon_maaser`, per own words, maskana); `p_rambam_kutim` (ein in `kutim_wine`, per own words, maskana) [where law_level is torah]; `p_rambam_met` (ein in `met_bebayit`, per own words, maskana) *(model-inferred)*; `p_rambam_pit` (yesh in `pit_bucket`, per own words, maskana) *(model-inferred)*; `p_rambam_shabbatot` (yesh in `eruv_all_shabbatot`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_sotah` (safek in `sotah_scrolls_mixed`, per Kesef Mishneh (R. Yosef Karo), maskana).

Sources: Mishneh Torah, Rest on a Holiday 5:20; Mishneh Torah, Sales 13:12; Mishneh Torah, Neighbors 2:12; Maggid Mishneh on Mishneh Torah, Neighbors 2:12:2; Mishneh Torah, Sabbatical Year and the Jubilee 11:20; Kessef Mishneh on Mishneh Torah, Sabbatical Year and the Jubilee 11:20:1; Mishneh Torah, Tithes 10:8; Kessef Mishneh on Mishneh Torah, Tithes 10:8:1; Mishneh Torah, Second Tithes and Fourth Year's Fruit 4:15; Kessef Mishneh on Mishneh Torah, Second Tithes and Fourth Year's Fruit 4:16:1; Mishneh Torah, Vows 7:4; Mishneh Torah, Eruvin 8:7; Maggid Mishneh on Mishneh Torah, Eruvin 8:7:1; Mishneh Torah, Firstlings 6:10; Mishneh Torah, Tithes 7:1; Mishneh Torah, Defilement by a Corpse 7:2; Mishneh Torah, Damages to Property 12:7; Mishneh Torah, Woman Suspected of Infidelity 4:11; Kessef Mishneh on Mishneh Torah, Woman Suspected of Infidelity 4:11:3.

### Rambam (Mishneh Torah), as Kesef Mishneh (R. Yosef Karo) reads it, taking the alternative `p_rambam_bundle_pihm`

Frame `rambam/kesef_mishneh #p_rambam_bundle_pihm`. 13 rows count, 48 clashing pairs. Features named in its rows' conditions: `law_level`.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_rambam_gentile`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {hangs_on, law_level}: fits if filled (7 values): `maaser_coin.hangs_on` = own_choice, `partners_vow_courtyard.hangs_on` = own_choice, `partners_vow_courtyard.law_level` = rabbinic, `pit_bucket.hangs_on` = own_choice, `pit_bucket.law_level` = rabbinic, `sotah_scrolls_mixed.hangs_on` = others, `sotah_scrolls_mixed.law_level` = rabbinic
- {law_level, stipulation}: fits if filled (10 values): `eruv_all_shabbatot.stipulation` = explicit, `eruv_five_people.stipulation` = explicit, `maaser_coin.stipulation` = explicit, `partners_barrel_animal.stipulation` = explicit, `partners_vow_courtyard.law_level` = rabbinic, `partners_vow_courtyard.stipulation` = explicit, `pit_bucket.law_level` = rabbinic, `pit_bucket.stipulation` = explicit, `sotah_scrolls_mixed.law_level` = rabbinic, `sotah_scrolls_mixed.stipulation` = none
- {hangs_on, stipulation}: fits if filled (15 values): `brothers_divided.hangs_on` = others, `brothers_kalbon_maaser.hangs_on` = others, `eruv_all_shabbatot.stipulation` = none, `eruv_five_people.stipulation` = none, `maaser_coin.hangs_on` = own_choice, `maaser_coin.stipulation` = none, `met_bebayit.hangs_on` = others, `met_bebayit.stipulation` = none, `partners_barrel_animal.stipulation` = none, `partners_vow_courtyard.hangs_on` = own_choice, `partners_vow_courtyard.stipulation` = none, `pit_bucket.hangs_on` = own_choice, `pit_bucket.stipulation` = none, `sotah_scrolls_mixed.hangs_on` = others, `sotah_scrolls_mixed.stipulation` = explicit

Rows: `p_rambam_barrel` (yesh in `partners_barrel_animal`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_brothers_movables` (ein in `brothers_divided`, per own words, maskana); `p_rambam_brothers_neighbors` (ein in `brothers_divided`, per own words, maskana); `p_rambam_brothers_yovel` (ein in `brothers_divided`, per own words, maskana); `p_rambam_coin` (yesh in `maaser_coin`, per Kesef Mishneh (R. Yosef Karo), maskana) [where law_level is rabbinic]; `p_rambam_courtyard` (yesh in `partners_vow_courtyard`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'only where the courtyard is too small to divide']; `p_rambam_five` (yesh in `eruv_five_people`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_kalbon` (ein in `brothers_kalbon_maaser`, per own words, maskana); `p_rambam_kutim` (ein in `kutim_wine`, per own words, maskana) [where law_level is torah]; `p_rambam_met` (ein in `met_bebayit`, per own words, maskana) *(model-inferred)*; `p_rambam_pit` (yesh in `pit_bucket`, per own words, maskana) *(model-inferred)*; `p_rambam_shabbatot` (yesh in `eruv_all_shabbatot`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_sotah` (safek in `sotah_scrolls_mixed`, per Kesef Mishneh (R. Yosef Karo), maskana).

Sources: Mishneh Torah, Rest on a Holiday 5:20; Mishneh Torah, Sales 13:12; Mishneh Torah, Neighbors 2:12; Maggid Mishneh on Mishneh Torah, Neighbors 2:12:2; Mishneh Torah, Sabbatical Year and the Jubilee 11:20; Kessef Mishneh on Mishneh Torah, Sabbatical Year and the Jubilee 11:20:1; Mishneh Torah, Second Tithes and Fourth Year's Fruit 4:15; Kessef Mishneh on Mishneh Torah, Second Tithes and Fourth Year's Fruit 4:16:1; Mishneh Torah, Vows 7:4; Mishneh Torah, Eruvin 8:7; Maggid Mishneh on Mishneh Torah, Eruvin 8:7:1; Mishneh Torah, Firstlings 6:10; Mishneh Torah, Tithes 7:1; Mishneh Torah, Defilement by a Corpse 7:2; Mishneh Torah, Damages to Property 12:7; Mishneh Torah, Woman Suspected of Infidelity 4:11; Kessef Mishneh on Mishneh Torah, Woman Suspected of Infidelity 4:11:3.

### Rambam (Mishneh Torah), as Lechem Mishneh (R. Avraham di Boton) reads it

Frame `rambam/lechem_mishneh`. 12 rows count, 36 clashing pairs. Features named in its rows' conditions: `law_level`.
Under those features: fits if filled: `partners_dog_maaser.law_level` = rabbinic, `partners_vow_courtyard.law_level` = rabbinic, `pit_bucket.law_level` = rabbinic.
Plain-text splits it cannot place: `p_rambam_gentile`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {law_level}: fits if filled (3 values): `partners_dog_maaser.law_level` = rabbinic, `partners_vow_courtyard.law_level` = rabbinic, `pit_bucket.law_level` = rabbinic
- {hangs_on, stipulation}: fits if filled (12 values): `brothers_divided.hangs_on` = others, `brothers_kalbon_maaser.hangs_on` = others, `eruv_all_shabbatot.stipulation` = none, `eruv_five_people.stipulation` = none, `met_bebayit.hangs_on` = others, `partners_barrel_animal.stipulation` = none, `partners_dog_maaser.hangs_on` = own_choice, `partners_dog_maaser.stipulation` = none, `partners_vow_courtyard.hangs_on` = own_choice, `partners_vow_courtyard.stipulation` = none, `pit_bucket.hangs_on` = own_choice, `pit_bucket.stipulation` = none

Rows: `p_rambam_barrel` (yesh in `partners_barrel_animal`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_brothers_movables` (ein in `brothers_divided`, per own words, maskana); `p_rambam_brothers_neighbors` (ein in `brothers_divided`, per own words, maskana); `p_rambam_brothers_yovel` (ein in `brothers_divided`, per own words, maskana); `p_rambam_courtyard` (yesh in `partners_vow_courtyard`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'only where the courtyard is too small to divide']; `p_rambam_dog_lm` (yesh in `partners_dog_maaser`, per Lechem Mishneh (R. Avraham di Boton), contested); `p_rambam_five` (yesh in `eruv_five_people`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_kalbon` (ein in `brothers_kalbon_maaser`, per own words, maskana); `p_rambam_kutim` (ein in `kutim_wine`, per own words, maskana) [where law_level is torah]; `p_rambam_met` (ein in `met_bebayit`, per own words, maskana) *(model-inferred)*; `p_rambam_pit` (yesh in `pit_bucket`, per own words, maskana) *(model-inferred)*; `p_rambam_shabbatot` (yesh in `eruv_all_shabbatot`, per own words, maskana) [where law_level is rabbinic].

Sources: Mishneh Torah, Rest on a Holiday 5:20; Mishneh Torah, Sales 13:12; Mishneh Torah, Neighbors 2:12; Maggid Mishneh on Mishneh Torah, Neighbors 2:12:2; Mishneh Torah, Sabbatical Year and the Jubilee 11:20; Kessef Mishneh on Mishneh Torah, Sabbatical Year and the Jubilee 11:20:1; Mishneh Torah, Vows 7:4; Mishneh Torah, Things Forbidden on the Altar 4:17; Lechem Mishneh on Mishneh Torah, Firstlings 6:10:2; Mishneh Torah, Eruvin 8:7; Maggid Mishneh on Mishneh Torah, Eruvin 8:7:1; Mishneh Torah, Firstlings 6:10; Mishneh Torah, Tithes 7:1; Mishneh Torah, Defilement by a Corpse 7:2; Mishneh Torah, Damages to Property 12:7.

### Rambam (Mishneh Torah), as Maggid Mishneh (R. Vidal of Tolosa) reads it

Frame `rambam/maggid_mishneh`. 13 rows count, 42 clashing pairs. Features named in its rows' conditions: `law_level`.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_rambam_gentile`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {hangs_on, stipulation}: fits if filled (13 values): `brothers_divided.hangs_on` = others, `brothers_kalbon_maaser.hangs_on` = others, `eruv_all_shabbatot.stipulation` = none, `eruv_conditional_sage.hangs_on` = own_choice, `eruv_conditional_sage.stipulation` = none, `eruv_five_people.stipulation` = none, `get_whichever_i_want.stipulation` = none, `met_bebayit.hangs_on` = others, `partners_barrel_animal.stipulation` = none, `partners_vow_courtyard.hangs_on` = own_choice, `partners_vow_courtyard.stipulation` = none, `pit_bucket.hangs_on` = own_choice, `pit_bucket.stipulation` = none

Rows: `p_rambam_barrel` (yesh in `partners_barrel_animal`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_brothers_movables` (ein in `brothers_divided`, per own words, maskana); `p_rambam_brothers_neighbors` (ein in `brothers_divided`, per own words, maskana); `p_rambam_brothers_yovel` (ein in `brothers_divided`, per own words, maskana); `p_rambam_courtyard` (yesh in `partners_vow_courtyard`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'only where the courtyard is too small to divide']; `p_rambam_five` (yesh in `eruv_five_people`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_kalbon` (ein in `brothers_kalbon_maaser`, per own words, maskana); `p_rambam_kutim` (ein in `kutim_wine`, per own words, maskana) [where law_level is torah]; `p_rambam_met` (ein in `met_bebayit`, per own words, maskana) *(model-inferred)*; `p_rambam_pit` (yesh in `pit_bucket`, per own words, maskana) *(model-inferred)*; `p_rambam_sage` (yesh in `eruv_conditional_sage`, per Maggid Mishneh (R. Vidal of Tolosa), maskana) [where law_level is rabbinic]; `p_rambam_shabbatot` (yesh in `eruv_all_shabbatot`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_whichever_mm` (yesh in `get_whichever_i_want`, per Maggid Mishneh (R. Vidal of Tolosa), maskana).

Sources: Mishneh Torah, Rest on a Holiday 5:20; Mishneh Torah, Sales 13:12; Mishneh Torah, Neighbors 2:12; Maggid Mishneh on Mishneh Torah, Neighbors 2:12:2; Mishneh Torah, Sabbatical Year and the Jubilee 11:20; Kessef Mishneh on Mishneh Torah, Sabbatical Year and the Jubilee 11:20:1; Mishneh Torah, Vows 7:4; Mishneh Torah, Eruvin 8:7; Maggid Mishneh on Mishneh Torah, Eruvin 8:7:1; Mishneh Torah, Firstlings 6:10; Mishneh Torah, Tithes 7:1; Mishneh Torah, Defilement by a Corpse 7:2; Mishneh Torah, Damages to Property 12:7; Mishneh Torah, Eruvin 8:3; Maggid Mishneh on Mishneh Torah, Eruvin 8:3:1; Mishneh Torah, Divorce 3:4; Maggid Mishneh on Mishneh Torah, Divorce 3:4:2.

### Rambam (Mishneh Torah), as R. Yosef Corcos reads it

Frame `rambam/r_yosef_corcos`. 11 rows count, 30 clashing pairs. Features named in its rows' conditions: `law_level`.
Under those features: fits if filled: `partners_vow_courtyard.law_level` = rabbinic, `pit_bucket.law_level` = rabbinic.
Plain-text splits it cannot place: `p_rambam_gentile`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {law_level}: fits if filled (2 values): `partners_vow_courtyard.law_level` = rabbinic, `pit_bucket.law_level` = rabbinic
- {hangs_on, stipulation}: fits if filled (10 values): `brothers_divided.hangs_on` = others, `brothers_kalbon_maaser.hangs_on` = others, `eruv_all_shabbatot.stipulation` = none, `eruv_five_people.stipulation` = none, `met_bebayit.hangs_on` = others, `partners_barrel_animal.stipulation` = none, `partners_vow_courtyard.hangs_on` = own_choice, `partners_vow_courtyard.stipulation` = none, `pit_bucket.hangs_on` = own_choice, `pit_bucket.stipulation` = none

Rows: `p_rambam_barrel` (yesh in `partners_barrel_animal`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_brothers_movables` (ein in `brothers_divided`, per own words, maskana); `p_rambam_brothers_neighbors` (ein in `brothers_divided`, per own words, maskana); `p_rambam_brothers_yovel` (ein in `brothers_divided`, per own words, maskana); `p_rambam_courtyard` (yesh in `partners_vow_courtyard`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'only where the courtyard is too small to divide']; `p_rambam_five` (yesh in `eruv_five_people`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_kalbon` (ein in `brothers_kalbon_maaser`, per own words, maskana); `p_rambam_kutim` (ein in `kutim_wine`, per own words, maskana) [where law_level is torah]; `p_rambam_met` (ein in `met_bebayit`, per own words, maskana) *(model-inferred)*; `p_rambam_pit` (yesh in `pit_bucket`, per own words, maskana) *(model-inferred)*; `p_rambam_shabbatot` (yesh in `eruv_all_shabbatot`, per own words, maskana) [where law_level is rabbinic].

Sources: Mishneh Torah, Rest on a Holiday 5:20; Mishneh Torah, Sales 13:12; Mishneh Torah, Neighbors 2:12; Maggid Mishneh on Mishneh Torah, Neighbors 2:12:2; Mishneh Torah, Sabbatical Year and the Jubilee 11:20; Kessef Mishneh on Mishneh Torah, Sabbatical Year and the Jubilee 11:20:1; Mishneh Torah, Vows 7:4; Mishneh Torah, Eruvin 8:7; Maggid Mishneh on Mishneh Torah, Eruvin 8:7:1; Mishneh Torah, Firstlings 6:10; Mishneh Torah, Tithes 7:1; Mishneh Torah, Defilement by a Corpse 7:2; Mishneh Torah, Damages to Property 12:7.

### Rambam (Mishneh Torah), as Ran (R. Nissim of Gerona) reads it

Frame `rambam/ran`. 12 rows count, 41 clashing pairs. Features named in its rows' conditions: `law_level`.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_rambam_gentile`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {hangs_on, law_level, stipulation}: fits if filled (6 values): `brothers_divided.hangs_on` = others, `brothers_kalbon_maaser.hangs_on` = others, `get_whichever_i_want.stipulation` = none, `met_bebayit.hangs_on` = others, `partners_vow_courtyard.law_level` = rabbinic, `pit_bucket.law_level` = rabbinic

Rows: `p_rambam_barrel` (yesh in `partners_barrel_animal`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_brothers_movables` (ein in `brothers_divided`, per own words, maskana); `p_rambam_brothers_neighbors` (ein in `brothers_divided`, per own words, maskana); `p_rambam_brothers_yovel` (ein in `brothers_divided`, per own words, maskana); `p_rambam_courtyard` (yesh in `partners_vow_courtyard`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'only where the courtyard is too small to divide']; `p_rambam_five` (yesh in `eruv_five_people`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_kalbon` (ein in `brothers_kalbon_maaser`, per own words, maskana); `p_rambam_kutim` (ein in `kutim_wine`, per own words, maskana) [where law_level is torah]; `p_rambam_met` (ein in `met_bebayit`, per own words, maskana) *(model-inferred)*; `p_rambam_pit` (yesh in `pit_bucket`, per own words, maskana) *(model-inferred)*; `p_rambam_shabbatot` (yesh in `eruv_all_shabbatot`, per own words, maskana) [where law_level is rabbinic]; `p_rambam_whichever` (safek in `get_whichever_i_want`, per Ran (R. Nissim of Gerona), maskana).

Sources: Mishneh Torah, Rest on a Holiday 5:20; Mishneh Torah, Sales 13:12; Mishneh Torah, Neighbors 2:12; Maggid Mishneh on Mishneh Torah, Neighbors 2:12:2; Mishneh Torah, Sabbatical Year and the Jubilee 11:20; Kessef Mishneh on Mishneh Torah, Sabbatical Year and the Jubilee 11:20:1; Mishneh Torah, Vows 7:4; Mishneh Torah, Eruvin 8:7; Maggid Mishneh on Mishneh Torah, Eruvin 8:7:1; Mishneh Torah, Firstlings 6:10; Mishneh Torah, Tithes 7:1; Mishneh Torah, Defilement by a Corpse 7:2; Mishneh Torah, Damages to Property 12:7; Mishneh Torah, Divorce 3:4; Ran on Gittin 12b:16; Beit Yosef, Even HaEzer 131:6:1; Sha'ar HaMelekh on Mishneh Torah, Divorce 3:4:1.

### Shmuel, as Tosafot reads it

Frame `shmuel/tosafot`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `hangs_on`.
Under those features: fits if filled: `brothers_divided.hangs_on` = own_choice.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {hangs_on}: fits if filled (1 value): `brothers_divided.hangs_on` = own_choice
- {stipulation}: fits if filled (2 values): `get_dying_shmuel.stipulation` = explicit, `partners_barrel_animal.stipulation` = none

Rows: `p_shmuel_barrel` (ein in `partners_barrel_animal`, per the Gemara, contested) *(model-inferred)*; `p_shmuel_brothers` (ein in `brothers_divided`, per the Gemara, contested) *(model-inferred)*; `p_shmuel_get_tosafot` (yesh in `get_dying_shmuel`, per Tosafot, maskana) [where hangs_on is others].

Sources: Beitzah 37b:8; Beitzah 37b:9; Bava Kamma 9a:16; Bava Batra 107a:4; Gittin 75b:3; Tosafot on Beitzah 37b:8:1.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `law_level`.
Under those features: fits if filled: `pit_bucket.law_level` = rabbinic.
Plain-text splits it cannot place: `p_sa_gentile`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {law_level}: fits if filled (1 value): `pit_bucket.law_level` = rabbinic
- {hangs_on}: fits if filled (2 values): `brothers_divided.hangs_on` = others, `pit_bucket.hangs_on` = own_choice
- {stipulation}: fits if filled (2 values): `partners_barrel_animal.stipulation` = explicit, `pit_bucket.stipulation` = explicit

Rows: `p_sa_barrel` (yesh in `partners_barrel_animal`, per own words, maskana) [where law_level is rabbinic]; `p_sa_brothers_movables` (ein in `brothers_divided`, per own words, maskana); `p_sa_brothers_neighbors` (ein in `brothers_divided`, per own words, maskana); `p_sa_pit` (yesh in `pit_bucket`, per own words, maskana) *(model-inferred)*.

Sources: Shulchan Arukh, Orach Chayim 397:10; Beit Yosef, Orach Chayim 413:6:1; Beit Yosef, Even HaEzer 131:6:1; Shulchan Arukh, Choshen Mishpat 227:37; Shulchan Arukh, Choshen Mishpat 173:3; Shulchan Arukh, Choshen Mishpat 410:25.

### Shulchan Arukh (R. Yosef Karo), as Beit Yosef (R. Yosef Karo) reads it

Frame `shulchan_arukh/beit_yosef`. 11 rows count, 32 clashing pairs. Features named in its rows' conditions: `law_level`.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_sa_gentile`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {law_level, stipulation}: fits if filled (4 values): `get_first_out_door.stipulation` = explicit, `get_whichever_i_want.stipulation` = explicit, `partners_vow_courtyard.law_level` = rabbinic, `pit_bucket.law_level` = rabbinic
- {hangs_on, stipulation}: fits if filled (14 values): `brothers_divided.hangs_on` = others, `eruv_all_shabbatot.stipulation` = explicit, `eruv_conditional_sage.hangs_on` = own_choice, `eruv_conditional_sage.stipulation` = explicit, `eruv_five_people.stipulation` = explicit, `get_first_out_door.stipulation` = explicit, `get_whichever_i_want.stipulation` = none, `partners_barrel_animal.stipulation` = explicit, `partners_vow_courtyard.hangs_on` = own_choice, `partners_vow_courtyard.stipulation` = explicit, `pit_bucket.hangs_on` = own_choice, `pit_bucket.stipulation` = explicit, `shituf_techumin.hangs_on` = own_choice, `shituf_techumin.stipulation` = explicit

Rows: `p_sa_barrel` (yesh in `partners_barrel_animal`, per own words, maskana) [where law_level is rabbinic]; `p_sa_brothers_movables` (ein in `brothers_divided`, per own words, maskana); `p_sa_brothers_neighbors` (ein in `brothers_divided`, per own words, maskana); `p_sa_courtyard` (yesh in `partners_vow_courtyard`, per Beit Yosef (R. Yosef Karo), maskana) [plain-text condition, not read: 'only where the courtyard is too small to divide; where it can be divided, both are forbidden until they divide']; `p_sa_door` (safek in `get_first_out_door`, per Beit Yosef (R. Yosef Karo), maskana); `p_sa_five` (yesh in `eruv_five_people`, per Beit Yosef (R. Yosef Karo), maskana) [where law_level is rabbinic]; `p_sa_pit` (yesh in `pit_bucket`, per own words, maskana) *(model-inferred)*; `p_sa_sage` (yesh in `eruv_conditional_sage`, per Beit Yosef (R. Yosef Karo), maskana) [where law_level is rabbinic]; `p_sa_shabbatot` (yesh in `eruv_all_shabbatot`, per Beit Yosef (R. Yosef Karo), maskana) [where law_level is rabbinic]; `p_sa_shituf` (yesh in `shituf_techumin`, per Beit Yosef (R. Yosef Karo), maskana) [where law_level is rabbinic]; `p_sa_whichever` (safek in `get_whichever_i_want`, per Beit Yosef (R. Yosef Karo), maskana).

Sources: Shulchan Arukh, Orach Chayim 397:10; Beit Yosef, Orach Chayim 413:6:1; Beit Yosef, Even HaEzer 131:6:1; Shulchan Arukh, Choshen Mishpat 227:37; Shulchan Arukh, Choshen Mishpat 173:3; Shulchan Arukh, Yoreh De'ah 226:1; Beit Yosef, Yoreh De'ah 226:1:1; Beit Yosef, Yoreh De'ah 226:3:1; Shulchan Arukh, Even HaEzer 131:4; Shulchan Arukh, Orach Chayim 413:1; Beit Yosef, Orach Chayim 413:9:1; Shulchan Arukh, Choshen Mishpat 410:25; Beit Yosef, Orach Chayim 413:8:1; Beit Yosef, Orach Chayim 413:7:1; Turei Zahav on Shulchan Arukh, Even HaEzer 131:1.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `pit_bucket.law_level` | rabbinic | 9 | `rambam/plain`, `rambam/beit_yosef`, `rambam/kesef_mishneh #p_rambam_bundle`, `rambam/kesef_mishneh #p_rambam_bundle_pihm`, `rambam/lechem_mishneh`, `rambam/r_yosef_corcos`, `rambam/ran`, `shulchan_arukh/plain`, `shulchan_arukh/beit_yosef` |
| `eruv_conditional_sage.hangs_on` | own_choice | 8 | `r_yehuda/plain`, `r_yehuda/rav`, `r_yehuda/rav_mesharshya`, `r_yehuda/rava`, `r_yehuda/tosafot`, `rambam/maggid_mishneh`, `l_tos_rav_yehuda_vs_die`, `l_tos_rav_yehuda_vs_gleanings` |
| `partners_vow_courtyard.law_level` | rabbinic | 8 | `rambam/plain`, `rambam/beit_yosef`, `rambam/kesef_mishneh #p_rambam_bundle`, `rambam/kesef_mishneh #p_rambam_bundle_pihm`, `rambam/lechem_mishneh`, `rambam/r_yosef_corcos`, `rambam/ran`, `shulchan_arukh/beit_yosef` |
| `temple_chests.hangs_on` | own_choice | 7 | `r_yehuda/plain`, `r_yehuda/rav`, `r_yehuda/rav_mesharshya`, `r_yehuda/rava`, `r_yehuda/tosafot`, `l_tos_yehuda_chests_vs_die`, `l_tos_yehuda_chests_vs_gleanings` |
| `brothers_divided.hangs_on` | others | 3 | `rambam/maggid_mishneh`, `rambam/ran`, `l_p_rambam_brothers_yovel_contradicts_p_rambam_whichever` |
| `brothers_kalbon_maaser.hangs_on` | others | 3 | `rambam/maggid_mishneh`, `rambam/ran`, `l_p_rambam_kalbon_contradicts_p_rambam_whichever` |
| `maaser_coin.hangs_on` | own_choice | 3 | `r_yose/tosafot`, `rambam/kesef_mishneh #p_rambam_bundle_pihm`, `l_tos_yose_coin_vs_die` |
| `brothers_divided.hangs_on` | own_choice | 2 | `rambam/kesef_mishneh #p_rambam_bundle`, `shmuel/tosafot` |
| `get_whichever_i_want.stipulation` | none | 2 | `rambam/maggid_mishneh`, `rambam/ran` |
| `met_bebayit.hangs_on` | others | 2 | `rambam/maggid_mishneh`, `rambam/ran` |
| `partners_dog_maaser.law_level` | rabbinic | 2 | `rambam/lechem_mishneh`, `l_p_rambam_kalbon_contradicts_p_rambam_dog_lm` |
| `partners_vow_courtyard.hangs_on` | own_choice | 2 | `rambam/kesef_mishneh #p_rambam_bundle_pihm`, `rambam/maggid_mishneh` |
| `pit_bucket.hangs_on` | own_choice | 2 | `rambam/kesef_mishneh #p_rambam_bundle_pihm`, `rambam/maggid_mishneh` |
| `sotah_scrolls_mixed.hangs_on` | others | 2 | `rambam/kesef_mishneh #p_rambam_bundle`, `rambam/kesef_mishneh #p_rambam_bundle_pihm` |
| `amhaaretz_bundle.hangs_on` | own_choice | 1 | `r_yose/tosafot` |
| `brothers_kalbon_maaser.hangs_on` | own_choice | 1 | `rambam/kesef_mishneh #p_rambam_bundle` |
| `eruv_all_shabbatot.stipulation` | none | 1 | `rambam/maggid_mishneh` |
| `eruv_conditional_sage.stipulation` | explicit | 1 | `r_yehuda/ulla` |
| `eruv_conditional_sage.stipulation` | none | 1 | `rambam/maggid_mishneh` |
| `eruv_five_people.stipulation` | none | 1 | `rambam/maggid_mishneh` |
| `get_first_out_door.stipulation` | explicit | 1 | `shulchan_arukh/beit_yosef` |
| `get_whichever_i_want.stipulation` | explicit | 1 | `shulchan_arukh/beit_yosef` |
| `met_bebayit.hangs_on` | own_choice | 1 | `rambam/kesef_mishneh #p_rambam_bundle` |
| `partners_barrel_animal.stipulation` | none | 1 | `rambam/maggid_mishneh` |
| `partners_vow_courtyard.stipulation` | none | 1 | `rambam/maggid_mishneh` |
| `pit_bucket.stipulation` | none | 1 | `rambam/maggid_mishneh` |
| `poor_gleanings_hefker.stipulation` | explicit | 1 | `r_yehuda/ulla` |
| `sotah_scrolls_mixed.law_level` | rabbinic | 1 | `rambam/kesef_mishneh #p_rambam_bundle_pihm` |
| `sotah_scrolls_mixed.law_level` | torah | 1 | `rambam/kesef_mishneh #p_rambam_bundle` |
| `temple_chests.stipulation` | none | 1 | `r_yehuda/ulla` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_bh_met_plain` (yesh in `met_bebayit`, per the Gemara, hava_amina) in `beit_hillel/plain` (the reading names no feature, so tested on the whole schema: `hangs_on`, `law_level`, `stipulation`): conflicts with that reading unless unknown values are filled: `dovecote_yt.law_level` = rabbinic. Sources: Beitzah 10a:14; Beitzah 10a:16.
- `p_chachamim_shab_written` (ein in `eruv_all_shabbatot`, per Rav Yosef, reversed) in `chachamim_eruvin_37b/rav_yosef [Rav Yosef's swap (Eruvin 37b:12-14)]` (the reading names no feature, so tested on the whole schema: `hangs_on`, `law_level`, `stipulation`): fits with the other rows of that reading. Sources: Eruvin 37b:11.
- `p_dog_inference` (ein in `partners_dog_maaser`, per the Gemara, deflected) in `baraita_partners_dog/plain` (the reading names no feature, so tested on the whole schema: `hangs_on`, `law_level`, `stipulation`): fits with the other rows of that reading. Sources: Bekhorot 57a:4.
- `p_dosa_gleanings_ipuch` (yesh in `poor_gleanings_hefker`, per the Gemara, hava_amina) in `r_dosa/plain [Swap of R. Yehuda and R. Dosa (Bava Kamma 69a:16-17)]` (the reading names no feature, so tested on the whole schema: `hangs_on`, `law_level`, `stipulation`): fits with the other rows of that reading. Sources: Bava Kamma 69a:16; Bava Kamma 69a:17.
- `p_hoshaya_barrel_ipuch` (ein in `partners_barrel_animal`, per the Gemara, rejected) in `r_hoshaya/plain` (tested on the features that reading names: `law_level`): fits with the other rows of that reading. Sources: Beitzah 37b:15.
- `p_nachman_water_yesh` (yesh in `water_drawn_for_other`, per the Gemara, hava_amina) in `rav_nachman/plain` (the reading names no feature, so tested on the whole schema: `hangs_on`, `law_level`, `stipulation`): conflicts with that reading unless unknown values are filled: `water_drawn_for_other.law_level` = rabbinic. Sources: Beitzah 39a:14; Beitzah 39a:15; Beitzah 39b:5.
- `p_pesach_orphan_inference` (yesh in `pesach_orphan`, per the Gemara, deflected) in `mishna_pesachim/plain` (the reading names no feature, so tested on the whole schema: `hangs_on`, `law_level`, `stipulation`): fits with the other rows of that reading. Sources: Pesachim 88a:6.
- `p_pesach_sons_inference` (yesh in `pesach_sons_first`, per the Gemara, deflected) in `mishna_pesachim/plain` (the reading names no feature, so tested on the whole schema: `hangs_on`, `law_level`, `stipulation`): fits with the other rows of that reading. Sources: Pesachim 89a:16; Gittin 25a:8.
- `p_pesach_wife_inference` (yesh in `pesach_wife`, per the Gemara, deflected) in `mishna_pesachim/plain` (the reading names no feature, so tested on the whole schema: `hangs_on`, `law_level`, `stipulation`): fits with the other rows of that reading. Sources: Pesachim 87a:3.
- `p_rambam_courtyard_divided` (yesh in `partners_vow_courtyard`, per Ran (R. Nissim of Gerona), hava_amina) [plain-text condition, not read: 'a courtyard large enough to divide, once divided: before that both are forbidden'] in `rambam/ran` (tested on the features that reading names: `law_level`): conflicts with that reading unless unknown values are filled: `partners_vow_courtyard.law_level` = rabbinic. Sources: Mishneh Torah, Vows 7:4; Ran on Nedarim 46b:3:2.
- `p_rashbag_tree` (yesh in `tree_on_border`, per the Gemara, hava_amina) *(model-inferred)* in `rashbag/plain` (the reading names no feature, so tested on the whole schema: `hangs_on`, `law_level`, `stipulation`): fits with the other rows of that reading. Sources: Bava Batra 27b:4; Bava Batra 27b:5.
- `p_rebbi_tree` (ein in `tree_on_border`, per the Gemara, hava_amina) *(model-inferred)* in `rebbi/plain` (the reading names no feature, so tested on the whole schema: `hangs_on`, `law_level`, `stipulation`): fits with the other rows of that reading. Sources: Bava Batra 27b:3; Bava Batra 27b:5.
- `p_reby_courtyard_zeiri_rabba` (yesh in `partners_vow_courtyard`, per Ze'eiri, rejected) *(model-inferred)* [plain-text condition, not read: 'only in a courtyard large enough to divide; in one too small to divide, all permit'] in `r_eliezer_b_yaakov/zeiri [Rabba's report of Ze'eiri (Nedarim 46a:9-46b:1)]` (the reading names no feature, so tested on the whole schema: `hangs_on`, `law_level`, `stipulation`): fits with the other rows of that reading. Sources: Nedarim 46a:9; Nedarim 46b:1.
- `p_shimon_shab_written` (yesh in `eruv_all_shabbatot`, per Rav Yosef, reversed) in `r_shimon/rav_yosef [Rav Yosef's swap (Eruvin 37b:12-14)]` (the reading names no feature, so tested on the whole schema: `hangs_on`, `law_level`, `stipulation`): fits with the other rows of that reading. Sources: Eruvin 37b:11; Eruvin 37b:12.
- `p_shituf_inference` (ein in `shituf_techumin`, per the Gemara, deflected) in `mishna_shituf/plain` (the reading names no feature, so tested on the whole schema: `hangs_on`, `law_level`, `stipulation`): fits with the other rows of that reading. Sources: Eruvin 82a:13.
- `p_yehuda_animal_abba` (yesh in `animal_slaughtered_yt`, per R. Abba, rejected) in `r_yehuda/r_abba` (the reading names no feature, so tested on the whole schema: `hangs_on`, `law_level`, `stipulation`): conflicts with that reading unless unknown values are filled: `animal_slaughtered_yt.hangs_on` = others, `eruv_conditional_sage.hangs_on` = own_choice, `temple_chests.hangs_on` = own_choice. Sources: Chullin 14a:5; Chullin 14a:6.
- `p_yehuda_gleanings_ipuch` (ein in `poor_gleanings_hefker`, per the Gemara, hava_amina) in `r_yehuda/plain [Swap of R. Yehuda and R. Dosa (Bava Kamma 69a:16-17)]` (the reading names no feature, so tested on the whole schema: `hangs_on`, `law_level`, `stipulation`): fits with the other rows of that reading. Sources: Bava Kamma 69a:16; Bava Kamma 69a:17.
- `p_yochanan_barrel_ipuch` (yesh in `partners_barrel_animal`, per the Gemara, rejected) in `r_yochanan/plain` (tested on the features that reading names: `law_level`): conflicts with that reading whatever the unknown values: `p_yochanan_barrel_ipuch` (yesh) against `p_yochanan_ayo` (ein). Sources: Beitzah 38a:2; Eruvin 36b:11; Beitzah 37b:15.
- `p_yochanan_tsnuim` (yesh in `tsnuim_redemption`, per the Gemara, rejected) in `r_yochanan/plain ['mitlaket' emendation (Bava Kamma 69a:12, dropped at 69b:6)]` (tested on the features that reading names: `law_level`): conflicts with that reading whatever the unknown values: `p_yochanan_tsnuim` (yesh) against `p_yochanan_ayo` (ein). Sources: Beitzah 38a:2; Eruvin 36b:11; Bava Kamma 69b:4.
- `p_yose_bundle_written` (yesh in `amhaaretz_bundle`, per the Gemara, reversed) in `r_yose/plain` (the reading names no feature, so tested on the whole schema: `hangs_on`, `law_level`, `stipulation`): conflicts with that reading unless unknown values are filled: `amhaaretz_bundle.hangs_on` = others, `maaser_coin.hangs_on` = own_choice. Sources: Eruvin 37b:2.
- `p_yose_coin_written` (yesh in `maaser_coin`, per the Gemara, reversed) in `r_yose/plain` (the reading names no feature, so tested on the whole schema: `hangs_on`, `law_level`, `stipulation`): conflicts with that reading unless unknown values are filled: `amhaaretz_bundle.hangs_on` = own_choice, `maaser_coin.hangs_on` = others. Sources: Eruvin 37b:4.
- `p_yose_kinim_stam` (yesh in `kinim_two_women`, per the Gemara, hava_amina) in `r_yose/plain` (the reading names no feature, so tested on the whole schema: `hangs_on`, `law_level`, `stipulation`): conflicts with that reading unless unknown values are filled: `amhaaretz_bundle.hangs_on` = own_choice, `kinim_two_women.hangs_on` = others, `maaser_coin.hangs_on` = own_choice. Sources: Eruvin 37a:4.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'a courtyard large enough to divide, once divided: before that both are forbidden': `p_rambam_courtyard_divided`, `p_rambam_courtyard_divided_ran`.
- 'counts as Torah law: vegetables are tithed by rabbinic law, but tithing at root is Torah law': `p_yose_bundle_tosafot`.
- 'ein where tithes are Torah law (the Land of Israel); yesh where they are rabbinic (Syria)': `p_rambam_gentile`.
- 'ein where tithes are Torah law (the Land of Israel); yesh where they are rabbinic (Syria); today, the Land of Israel counts as rabbinic': `p_sa_gentile`.
- 'except the animal, whose parts under the two partners' techumin nourish one another': `p_rav_barrel`.
- 'only in a courtyard large enough to divide; in one too small to divide, all permit': `p_reby_courtyard_zeiri_rabba`.
- 'only in a courtyard too small to divide; in one large enough to divide, all forbid': `p_reby_courtyard_zeiri_yosef`.
- 'only in a get, which must be clarified when it is written ('and he shall write for her')': `p_mishna_get_tosafot`.
- 'only when like was divided against like (kids for kids, lambs for lambs)': `p_anan_kalbon`.
- 'only when the shares were equal (nine against nine, ten against ten)': `p_elazar_tithe`.
- 'only where the courtyard is too small to divide': `p_rambam_courtyard`.
- 'only where the courtyard is too small to divide; where it can be divided, both are forbidden until they divide': `p_sa_courtyard`.
- 'where the matter is bound to be clarified (he will either live or die)': `p_yose_die_tosafot`.
