# Logic check for יאוש (`yeush`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `owner_knew`, owner knew of the loss (yada: he knew (ידע); lo_yada: he did not yet know (לא ידע דנפל מיניה)), `siman`, identifying mark (yesh_siman: has a mark (יש בו סימן); ein_siman: no mark (אין בו סימן)), `lost_from_all`, lost to everyone (mikol_adam: lost to him and to everyone (אבודה ממנו ומכל אדם); metzuya: within everyone's reach (מצויה אצל כל אדם)), `question`, what the ruling answers (finder: may the one who found or rescued it keep it? (הרי אלו שלו / אסור); kone: does despair give it to a robber, thief or buyer? (יאוש קני / לא קני)), `reshut`, change of domain (shinui_reshut: it passed to another (שינוי רשות); none: despair alone (יאוש כדי)), `order`, order (yeush_first: despair, then a change of domain (יאוש ואחר כך שינוי רשות); reshut_first: a change of domain, then despair (שינוי רשות ואחר כך יאוש)), `subject`, matter (aveida: a lost object (אבידה); teruma: teruma (לענין תרומה)).

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

None.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_rambam_hinuach_vs_unaware`** (Rambam (Mishneh Torah); raised by Maggid Mishneh (R. Vidal of Tolosa); outcome answered): `p_rambam_hinuach` (yesh in `safek_hinuach`, per own words, maskana) vs `p_rambam_unaware` (ein in `no_siman_unaware`, per own words, maskana) [where owner_knew is lo_yada, question is finder]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `safek_hinuach.lost_from_all` = mikol_adam (not recorded; other unrecorded values may also part them). Recorded answer: The Kesef Mishneh reads the halacha like Abaye as forbidding the taking only: once an unmarked item is in hand and cannot be put back, the finder acquires it. Sources: Maggid Mishneh on Mishneh Torah, Robbery and Lost Property 15:1:4; Mishneh Torah, Robbery and Lost Property 15:1; Mishneh Torah, Robbery and Lost Property 14:5.
- **`l_rambam_teruma_vs_unaware`** (Rambam (Mishneh Torah); raised by Kesef Mishneh (R. Yosef Karo); outcome answered): `p_rambam_teruma` (yesh in `teruma_without_knowledge`, per Kesef Mishneh (R. Yosef Karo), maskana) [where subject is teruma] vs `p_rambam_unaware` (ein in `no_siman_unaware`, per own words, maskana) [where owner_knew is lo_yada, question is finder]. The map records an answer. Features: recorded case values part the two ends on `subject`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_rambam_teruma`, {subject} does not fit. In the whole reading of `p_rambam_unaware`, {subject} does not fit. Recorded answer: The agency answer was given only for Abaye before the Gemara distinguished teruma from a lost object (22a:11); once teruma is set apart as a mitzvah, consent revealed later suffices, and the Rambam, who rules like Abaye on lost objects, needs no agent here. Sources: Kessef Mishneh on Mishneh Torah, Heave Offerings 4:3:1; Mishneh Torah, Heave Offerings 4:3; Mishneh Torah, Robbery and Lost Property 14:5.
- **`l_rava_kone_contradicts`** (Rava; raised by the Gemara; outcome answered): `p_rava_kone` (ein in `stolen_yeush_kone`, per own words, maskana) [where question is kone] vs `p_rava_kone_defense` (not_this_principle in `stolen_yeush_kone`, per own words, contested). One end rests on something other than this principle, so there is no stance there to compare. Recorded answer: Either Rava retracted, or one of the two statements is Rav Papa's. Sources: Bava Kamma 67b:4; Bava Kamma 67b:2; Bava Kamma 67b:3; Bava Kamma 66b:5; Bava Kamma 66b:6.

## 3. Readings with clashing rows

15 readings with rows whose stances clash; 22 hold one stance throughout (or have one row).

### Abaye, plain reading

Frame `abaye/plain`. 7 rows count, 10 clashing pairs. Features named in its rows' conditions: `owner_knew`, `siman`, `lost_from_all`, `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {lost_from_all}: fits if filled (4 values): `figs_on_road.lost_from_all` = mikol_adam, `nemushot.lost_from_all` = mikol_adam, `scattered_coins.lost_from_all` = mikol_adam, `thief_robber_jordan.lost_from_all` = mikol_adam
- {reshut}: fits if filled (6 values): `figs_on_road.reshut` = shinui_reshut, `nemushot.reshut` = shinui_reshut, `no_siman_unaware.reshut` = none, `scattered_coins.reshut` = shinui_reshut, `siman_item.reshut` = none, `zuto_shel_yam.reshut` = shinui_reshut
- {order}: fits if filled (7 values): `figs_on_road.order` = yeush_first, `nemushot.order` = yeush_first, `no_siman_unaware.order` = reshut_first, `scattered_coins.order` = yeush_first, `siman_item.order` = reshut_first, `thief_robber_jordan.order` = yeush_first, `zuto_shel_yam.order` = yeush_first

Rows: `p_abaye_coins` (yesh in `scattered_coins`, per the Gemara, maskana) [where owner_knew is yada, question is finder]; `p_abaye_figs` (yesh in `figs_on_road`, per the Gemara, maskana) [where owner_knew is yada, question is finder]; `p_abaye_nemushot` (yesh in `nemushot`, per the Gemara, maskana) [where owner_knew is yada, question is finder]; `p_abaye_siman` (ein in `siman_item`, per the Gemara, maskana) [where siman is yesh_siman, question is finder]; `p_abaye_thief` (yesh in `thief_robber_jordan`, per the Gemara, maskana) [where owner_knew is yada]; `p_abaye_unaware` (ein in `no_siman_unaware`, per own words, maskana) [where owner_knew is lo_yada, question is finder]; `p_abaye_zuto` (yesh in `zuto_shel_yam`, per the Gemara, maskana) [where lost_from_all is mikol_adam, question is finder].

Sources: Bava Metzia 21b:7; Bava Metzia 21b:14; Bava Metzia 21b:12; Bava Metzia 21b:2; Bava Metzia 22a:2; Bava Metzia 21b:1; Bava Metzia 21b:4; Bava Metzia 22b:7; Bava Metzia 21b:3.

### Abaye, as Tosafot reads it

Frame `abaye/tosafot`. 8 rows count, 15 clashing pairs. Features named in its rows' conditions: `owner_knew`, `siman`, `lost_from_all`, `question`.
Under those features: fits if filled: `olives_under_tree.siman` = ein_siman.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {lost_from_all}: fits if filled (5 values): `figs_on_road.lost_from_all` = mikol_adam, `nemushot.lost_from_all` = mikol_adam, `olives_under_tree.lost_from_all` = metzuya, `scattered_coins.lost_from_all` = mikol_adam, `thief_robber_jordan.lost_from_all` = mikol_adam
- {reshut}: fits if filled (7 values): `figs_on_road.reshut` = shinui_reshut, `nemushot.reshut` = shinui_reshut, `no_siman_unaware.reshut` = none, `olives_under_tree.reshut` = none, `scattered_coins.reshut` = shinui_reshut, `siman_item.reshut` = none, `zuto_shel_yam.reshut` = shinui_reshut
- {order}: fits if filled (8 values): `figs_on_road.order` = yeush_first, `nemushot.order` = yeush_first, `no_siman_unaware.order` = reshut_first, `olives_under_tree.order` = reshut_first, `scattered_coins.order` = yeush_first, `siman_item.order` = reshut_first, `thief_robber_jordan.order` = yeush_first, `zuto_shel_yam.order` = yeush_first

Rows: `p_abaye_coins` (yesh in `scattered_coins`, per the Gemara, maskana) [where owner_knew is yada, question is finder]; `p_abaye_figs` (yesh in `figs_on_road`, per the Gemara, maskana) [where owner_knew is yada, question is finder]; `p_abaye_nemushot` (yesh in `nemushot`, per the Gemara, maskana) [where owner_knew is yada, question is finder]; `p_abaye_olives` (ein in `olives_under_tree`, per Tosafot, maskana) [where owner_knew is lo_yada, question is finder]; `p_abaye_siman` (ein in `siman_item`, per the Gemara, maskana) [where siman is yesh_siman, question is finder]; `p_abaye_thief` (yesh in `thief_robber_jordan`, per the Gemara, maskana) [where owner_knew is yada]; `p_abaye_unaware` (ein in `no_siman_unaware`, per own words, maskana) [where owner_knew is lo_yada, question is finder]; `p_abaye_zuto` (yesh in `zuto_shel_yam`, per the Gemara, maskana) [where lost_from_all is mikol_adam, question is finder].

Sources: Bava Metzia 21b:7; Bava Metzia 21b:14; Bava Metzia 21b:12; Tosafot on Bava Metzia 21b:14:1; Bava Metzia 21b:2; Bava Metzia 22a:2; Bava Metzia 21b:1; Bava Metzia 21b:4; Bava Metzia 22b:7; Bava Metzia 21b:3.

### Anonymous baraita: figs and olives by the road (Bava Metzia 21b), plain reading

Frame `baraita_bm_21b_figs/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {owner_knew}: fits as recorded
- {siman}: fits if filled (2 values): `figs_on_road.siman` = ein_siman, `olives_under_tree.siman` = yesh_siman
- {lost_from_all}: fits if filled (2 values): `figs_on_road.lost_from_all` = metzuya, `olives_under_tree.lost_from_all` = mikol_adam
- {reshut}: fits if filled (2 values): `figs_on_road.reshut` = none, `olives_under_tree.reshut` = shinui_reshut
- {order}: fits if filled (2 values): `figs_on_road.order` = reshut_first, `olives_under_tree.order` = yeush_first
- {subject}: fits if filled (2 values): `figs_on_road.subject` = aveida, `olives_under_tree.subject` = teruma

Rows: `p_baraita_figs` (yesh in `figs_on_road`, per own words, maskana); `p_baraita_olives` (ein in `olives_under_tree`, per own words, maskana).

Sources: Bava Metzia 21b:13.

### Anonymous baraita: figs and olives by the road (Bava Metzia 21b), as R. Abahu reads it

Frame `baraita_bm_21b_figs/r_abahu`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {owner_knew}: fits as recorded
- {siman}: fits if filled (2 values): `figs_on_road.siman` = yesh_siman, `olives_under_tree.siman` = ein_siman
- {lost_from_all}: fits if filled (2 values): `figs_on_road.lost_from_all` = mikol_adam, `olives_under_tree.lost_from_all` = metzuya
- {reshut}: fits if filled (2 values): `figs_on_road.reshut` = shinui_reshut, `olives_under_tree.reshut` = none
- {order}: fits if filled (2 values): `figs_on_road.order` = yeush_first, `olives_under_tree.order` = reshut_first
- {subject}: fits if filled (2 values): `figs_on_road.subject` = teruma, `olives_under_tree.subject` = aveida

Rows: `p_baraita_figs` (yesh in `figs_on_road`, per own words, maskana); `p_baraita_olives_abahu` (ein in `olives_under_tree`, per R. Abahu, maskana).

Sources: Bava Metzia 21b:13; Bava Metzia 21b:15.

### Anonymous baraita: figs and olives by the road (Bava Metzia 21b), as Rav Papa reads it

Frame `baraita_bm_21b_figs/rav_papa`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {owner_knew}: fits as recorded
- {siman}: fits if filled (2 values): `figs_on_road.siman` = ein_siman, `olives_under_tree.siman` = yesh_siman
- {lost_from_all}: fits if filled (2 values): `figs_on_road.lost_from_all` = metzuya, `olives_under_tree.lost_from_all` = mikol_adam
- {reshut}: fits if filled (2 values): `figs_on_road.reshut` = none, `olives_under_tree.reshut` = shinui_reshut
- {order}: fits if filled (2 values): `figs_on_road.order` = reshut_first, `olives_under_tree.order` = yeush_first
- {subject}: fits if filled (2 values): `figs_on_road.subject` = aveida, `olives_under_tree.subject` = teruma

Rows: `p_baraita_figs_papa` (yesh in `figs_on_road`, per Rav Papa, maskana); `p_baraita_olives` (ein in `olives_under_tree`, per own words, maskana).

Sources: Bava Metzia 21b:16; Bava Metzia 21b:13.

### R. Yochanan, plain reading

Frame `r_yochanan/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `lost_from_all`, `question`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {lost_from_all}: fits if filled (1 value): `slaughter_after_yeush.lost_from_all` = metzuya
- {siman}: fits if filled (1 value): `slaughter_after_yeush.siman` = ein_siman
- {reshut}: fits if filled (3 values): `no_siman_unaware.reshut` = none, `slaughter_after_yeush.reshut` = none, `zuto_shel_yam.reshut` = shinui_reshut
- {order}: fits if filled (3 values): `no_siman_unaware.order` = reshut_first, `slaughter_after_yeush.order` = reshut_first, `zuto_shel_yam.order` = yeush_first

Rows: `p_yochanan_slaughter` (ein in `slaughter_after_yeush`, per the Gemara, maskana) [where question is kone]; `p_yochanan_unaware` (ein in `no_siman_unaware`, per the Gemara, maskana) [where lost_from_all is metzuya, question is finder]; `p_yochanan_zuto` (yesh in `zuto_shel_yam`, per own words, maskana) [where lost_from_all is mikol_adam, question is finder].

Sources: Bava Kamma 68b:8; Bava Kamma 68b:11; Bava Metzia 22b:5; Bava Metzia 22b:6.

### R. Yochanan, as Maggid Mishneh (R. Vidal of Tolosa) reads it

Frame `r_yochanan/maggid_mishneh`. 4 rows count, 6 clashing pairs. Features named in its rows' conditions: `lost_from_all`, `question`, `order`.
Under those features: fits if filled: `slaughter_after_yeush.order` = reshut_first.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {order}: fits if filled (3 values): `no_siman_unaware.order` = reshut_first, `slaughter_after_yeush.order` = reshut_first, `zuto_shel_yam.order` = yeush_first

Rows: `p_yochanan_slaughter` (ein in `slaughter_after_yeush`, per the Gemara, maskana) [where question is kone]; `p_yochanan_sold` (split in `sold_after_theft`, per Maggid Mishneh (R. Vidal of Tolosa), maskana) [yesh where order is yeush_first, question is kone; ein where order is reshut_first, question is kone]; `p_yochanan_unaware` (ein in `no_siman_unaware`, per the Gemara, maskana) [where lost_from_all is metzuya, question is finder]; `p_yochanan_zuto` (yesh in `zuto_shel_yam`, per own words, maskana) [where lost_from_all is mikol_adam, question is finder].

Sources: Bava Kamma 68b:8; Bava Kamma 68b:11; Maggid Mishneh on Mishneh Torah, Theft 5:3:1; Bava Metzia 22b:5; Bava Metzia 22b:6.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 15 rows count, 63 clashing pairs. Features named in its rows' conditions: `owner_knew`, `siman`, `lost_from_all`, `question`, `reshut`.
Under those features: fits if filled: `coin_seen_falling.lost_from_all` = metzuya, `customs_exchange.reshut` = shinui_reshut, `olives_under_tree.lost_from_all` = metzuya, `orphans_dates.lost_from_all` = metzuya, `orphans_dates.owner_knew` = lo_yada, `safek_hinuach.lost_from_all` = mikol_adam.
Plain-text splits it cannot place: `p_rambam_rescue`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {owner_knew, reshut}: fits if filled (11 values): `coin_seen_falling.reshut` = none, `customs_exchange.owner_knew` = yada, `no_siman_unaware.reshut` = none, `olives_under_tree.reshut` = none, `orphans_dates.owner_knew` = lo_yada, `orphans_dates.reshut` = none, `safek_hinuach.reshut` = shinui_reshut, `siman_item.reshut` = none, `stolen_yeush_kone.owner_knew` = lo_yada, `thief_after_thief.owner_knew` = lo_yada, `zuto_shel_yam.reshut` = shinui_reshut
- {owner_knew, lost_from_all}: fits if filled (12 values): `coin_seen_falling.lost_from_all` = metzuya, `customs_exchange.owner_knew` = yada, `olives_under_tree.lost_from_all` = metzuya, `orphans_dates.lost_from_all` = metzuya, `orphans_dates.owner_knew` = lo_yada, `safek_hinuach.lost_from_all` = mikol_adam, `sold_after_theft.owner_knew` = yada, `stolen_from_buyer.owner_knew` = yada, `stolen_yeush_kone.lost_from_all` = metzuya, `stolen_yeush_kone.owner_knew` = lo_yada, `thief_after_thief.lost_from_all` = metzuya, `thief_after_thief.owner_knew` = lo_yada
- {owner_knew, order}: fits if filled (14 values): `coin_seen_falling.order` = yeush_first, `customs_exchange.owner_knew` = yada, `no_siman_unaware.order` = yeush_first, `olives_under_tree.order` = yeush_first, `orphans_dates.order` = yeush_first, `orphans_dates.owner_knew` = lo_yada, `safek_hinuach.order` = reshut_first, `siman_item.order` = yeush_first, `stolen_from_buyer.owner_knew` = yada, `stolen_yeush_kone.order` = yeush_first, `stolen_yeush_kone.owner_knew` = lo_yada, `thief_after_thief.order` = yeush_first, `thief_after_thief.owner_knew` = lo_yada, `zuto_shel_yam.order` = reshut_first

Rows: `p_rambam_beams` (yesh in `river_beams`, per own words, maskana) [plain-text condition, not read: 'only when it is known that the owners despaired; if the finder does not know, he must return them']; `p_rambam_coin_seen` (split in `coin_seen_falling`, per own words, maskana) [yesh where owner_knew is yada, question is finder; ein where owner_knew is lo_yada, question is finder]; `p_rambam_customs` (yesh in `customs_exchange`, per own words, maskana) [plain-text condition, not read: 'an exchange, which he likens to a sale ('שזו כמכירה היא')']; `p_rambam_figs` (yesh in `figs_on_road`, per own words, maskana); `p_rambam_hinuach` (yesh in `safek_hinuach`, per own words, maskana); `p_rambam_kone` (ein in `stolen_yeush_kone`, per own words, maskana) [where question is kone]; `p_rambam_olives` (ein in `olives_under_tree`, per own words, maskana); `p_rambam_orphans` (ein in `orphans_dates`, per own words, maskana); `p_rambam_siman` (ein in `siman_item`, per own words, maskana) [where siman is yesh_siman, question is finder]; `p_rambam_sold` (yesh in `sold_after_theft`, per own words, maskana) [where reshut is shinui_reshut, question is kone]; `p_rambam_thief_buyer` (yesh in `stolen_from_buyer`, per own words, maskana) [where reshut is shinui_reshut, question is kone]; `p_rambam_thief_thief` (ein in `thief_after_thief`, per own words, maskana) [where question is kone]; `p_rambam_unaware` (ein in `no_siman_unaware`, per own words, maskana) [where owner_knew is lo_yada, question is finder]; `p_rambam_wind_dates` (yesh in `wind_dates`, per own words, maskana); `p_rambam_zuto` (yesh in `zuto_shel_yam`, per own words, maskana) [where lost_from_all is mikol_adam, question is finder].

Sources: Mishneh Torah, Robbery and Lost Property 6:1; Mishneh Torah, Robbery and Lost Property 14:6; Mishneh Torah, Robbery and Lost Property 14:7; Mishneh Torah, Robbery and Lost Property 5:10; Mishneh Torah, Robbery and Lost Property 15:15; Mishneh Torah, Robbery and Lost Property 15:1; Mishneh Torah, Robbery and Lost Property 2:1; Mishneh Torah, Robbery and Lost Property 15:16; Mishneh Torah, Robbery and Lost Property 14:3; Mishneh Torah, Theft 5:3; Mishneh Torah, Theft 1:18; Mishneh Torah, Theft 1:17; Mishneh Torah, Robbery and Lost Property 14:5; Mishneh Torah, Robbery and Lost Property 11:10.

### Rambam (Mishneh Torah), as Kesef Mishneh (R. Yosef Karo) reads it

Frame `rambam/kesef_mishneh`. 16 rows count, 70 clashing pairs. Features named in its rows' conditions: `owner_knew`, `siman`, `lost_from_all`, `question`, `reshut`, `subject`.
Under those features: fits if filled: `coin_seen_falling.lost_from_all` = metzuya, `customs_exchange.reshut` = shinui_reshut, `olives_under_tree.lost_from_all` = metzuya, `orphans_dates.lost_from_all` = metzuya, `orphans_dates.owner_knew` = lo_yada, `safek_hinuach.lost_from_all` = mikol_adam, `teruma_without_knowledge.lost_from_all` = mikol_adam, `teruma_without_knowledge.question` = finder.
Plain-text splits it cannot place: `p_rambam_rescue`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {owner_knew, reshut}: fits if filled (12 values): `coin_seen_falling.reshut` = none, `customs_exchange.owner_knew` = yada, `no_siman_unaware.reshut` = none, `olives_under_tree.reshut` = none, `orphans_dates.owner_knew` = lo_yada, `orphans_dates.reshut` = none, `safek_hinuach.reshut` = shinui_reshut, `siman_item.reshut` = none, `stolen_yeush_kone.owner_knew` = lo_yada, `teruma_without_knowledge.reshut` = shinui_reshut, `thief_after_thief.owner_knew` = lo_yada, `zuto_shel_yam.reshut` = shinui_reshut
- {owner_knew, lost_from_all}: fits if filled (13 values): `coin_seen_falling.lost_from_all` = metzuya, `customs_exchange.owner_knew` = yada, `olives_under_tree.lost_from_all` = metzuya, `orphans_dates.lost_from_all` = metzuya, `orphans_dates.owner_knew` = lo_yada, `safek_hinuach.lost_from_all` = mikol_adam, `sold_after_theft.owner_knew` = yada, `stolen_from_buyer.owner_knew` = yada, `stolen_yeush_kone.lost_from_all` = metzuya, `stolen_yeush_kone.owner_knew` = lo_yada, `teruma_without_knowledge.lost_from_all` = mikol_adam, `thief_after_thief.lost_from_all` = metzuya, `thief_after_thief.owner_knew` = lo_yada
- {owner_knew, order}: fits if filled (15 values): `coin_seen_falling.order` = yeush_first, `customs_exchange.owner_knew` = yada, `no_siman_unaware.order` = yeush_first, `olives_under_tree.order` = yeush_first, `orphans_dates.order` = yeush_first, `orphans_dates.owner_knew` = lo_yada, `safek_hinuach.order` = reshut_first, `siman_item.order` = yeush_first, `stolen_from_buyer.owner_knew` = yada, `stolen_yeush_kone.order` = yeush_first, `stolen_yeush_kone.owner_knew` = lo_yada, `teruma_without_knowledge.order` = reshut_first, `thief_after_thief.order` = yeush_first, `thief_after_thief.owner_knew` = lo_yada, `zuto_shel_yam.order` = reshut_first

Rows: `p_rambam_beams` (yesh in `river_beams`, per own words, maskana) [plain-text condition, not read: 'only when it is known that the owners despaired; if the finder does not know, he must return them']; `p_rambam_coin_seen` (split in `coin_seen_falling`, per own words, maskana) [yesh where owner_knew is yada, question is finder; ein where owner_knew is lo_yada, question is finder]; `p_rambam_customs` (yesh in `customs_exchange`, per own words, maskana) [plain-text condition, not read: 'an exchange, which he likens to a sale ('שזו כמכירה היא')']; `p_rambam_figs` (yesh in `figs_on_road`, per own words, maskana); `p_rambam_hinuach` (yesh in `safek_hinuach`, per own words, maskana); `p_rambam_kone` (ein in `stolen_yeush_kone`, per own words, maskana) [where question is kone]; `p_rambam_olives` (ein in `olives_under_tree`, per own words, maskana); `p_rambam_orphans` (ein in `orphans_dates`, per own words, maskana); `p_rambam_siman` (ein in `siman_item`, per own words, maskana) [where siman is yesh_siman, question is finder]; `p_rambam_sold` (yesh in `sold_after_theft`, per own words, maskana) [where reshut is shinui_reshut, question is kone]; `p_rambam_teruma` (yesh in `teruma_without_knowledge`, per Kesef Mishneh (R. Yosef Karo), maskana) [where subject is teruma]; `p_rambam_thief_buyer` (yesh in `stolen_from_buyer`, per own words, maskana) [where reshut is shinui_reshut, question is kone]; `p_rambam_thief_thief` (ein in `thief_after_thief`, per own words, maskana) [where question is kone]; `p_rambam_unaware` (ein in `no_siman_unaware`, per own words, maskana) [where owner_knew is lo_yada, question is finder]; `p_rambam_wind_dates` (yesh in `wind_dates`, per own words, maskana); `p_rambam_zuto` (yesh in `zuto_shel_yam`, per own words, maskana) [where lost_from_all is mikol_adam, question is finder].

Sources: Mishneh Torah, Robbery and Lost Property 6:1; Mishneh Torah, Robbery and Lost Property 14:6; Mishneh Torah, Robbery and Lost Property 14:7; Mishneh Torah, Robbery and Lost Property 5:10; Mishneh Torah, Robbery and Lost Property 15:15; Mishneh Torah, Robbery and Lost Property 15:1; Mishneh Torah, Robbery and Lost Property 2:1; Mishneh Torah, Robbery and Lost Property 15:16; Mishneh Torah, Robbery and Lost Property 14:3; Mishneh Torah, Theft 5:3; Mishneh Torah, Heave Offerings 4:3; Kessef Mishneh on Mishneh Torah, Heave Offerings 4:3:1; Mishneh Torah, Theft 1:18; Mishneh Torah, Theft 1:17; Mishneh Torah, Robbery and Lost Property 14:5; Mishneh Torah, Robbery and Lost Property 11:10.

### Rambam (Mishneh Torah), as Maggid Mishneh (R. Vidal of Tolosa) reads it

Frame `rambam/maggid_mishneh`. 16 rows count, 72 clashing pairs. Features named in its rows' conditions: `owner_knew`, `siman`, `lost_from_all`, `question`, `reshut`.
Under those features: fits if filled: `coin_seen_falling.lost_from_all` = metzuya, `customs_exchange.reshut` = shinui_reshut, `olives_under_tree.lost_from_all` = metzuya, `orphans_dates.lost_from_all` = metzuya, `orphans_dates.owner_knew` = lo_yada, `safek_hinuach.lost_from_all` = mikol_adam, `slaughter_after_yeush.reshut` = none.
Plain-text splits it cannot place: `p_rambam_rescue`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {owner_knew, reshut}: fits if filled (13 values): `coin_seen_falling.reshut` = none, `customs_exchange.owner_knew` = yada, `no_siman_unaware.reshut` = none, `olives_under_tree.reshut` = none, `orphans_dates.owner_knew` = lo_yada, `orphans_dates.reshut` = none, `safek_hinuach.reshut` = shinui_reshut, `siman_item.reshut` = none, `slaughter_after_yeush.owner_knew` = lo_yada, `slaughter_after_yeush.reshut` = none, `stolen_yeush_kone.owner_knew` = lo_yada, `thief_after_thief.owner_knew` = lo_yada, `zuto_shel_yam.reshut` = shinui_reshut
- {owner_knew, lost_from_all}: fits if filled (14 values): `coin_seen_falling.lost_from_all` = metzuya, `customs_exchange.owner_knew` = yada, `olives_under_tree.lost_from_all` = metzuya, `orphans_dates.lost_from_all` = metzuya, `orphans_dates.owner_knew` = lo_yada, `safek_hinuach.lost_from_all` = mikol_adam, `slaughter_after_yeush.lost_from_all` = metzuya, `slaughter_after_yeush.owner_knew` = lo_yada, `sold_after_theft.owner_knew` = yada, `stolen_from_buyer.owner_knew` = yada, `stolen_yeush_kone.lost_from_all` = metzuya, `stolen_yeush_kone.owner_knew` = lo_yada, `thief_after_thief.lost_from_all` = metzuya, `thief_after_thief.owner_knew` = lo_yada
- {owner_knew, order}: fits if filled (16 values): `coin_seen_falling.order` = yeush_first, `customs_exchange.owner_knew` = yada, `no_siman_unaware.order` = yeush_first, `olives_under_tree.order` = yeush_first, `orphans_dates.order` = yeush_first, `orphans_dates.owner_knew` = lo_yada, `safek_hinuach.order` = reshut_first, `siman_item.order` = yeush_first, `slaughter_after_yeush.order` = yeush_first, `slaughter_after_yeush.owner_knew` = lo_yada, `stolen_from_buyer.owner_knew` = yada, `stolen_yeush_kone.order` = yeush_first, `stolen_yeush_kone.owner_knew` = lo_yada, `thief_after_thief.order` = yeush_first, `thief_after_thief.owner_knew` = lo_yada, `zuto_shel_yam.order` = reshut_first

Rows: `p_rambam_beams` (yesh in `river_beams`, per own words, maskana) [plain-text condition, not read: 'only when it is known that the owners despaired; if the finder does not know, he must return them']; `p_rambam_coin_seen` (split in `coin_seen_falling`, per own words, maskana) [yesh where owner_knew is yada, question is finder; ein where owner_knew is lo_yada, question is finder]; `p_rambam_customs` (yesh in `customs_exchange`, per own words, maskana) [plain-text condition, not read: 'an exchange, which he likens to a sale ('שזו כמכירה היא')']; `p_rambam_figs` (yesh in `figs_on_road`, per own words, maskana); `p_rambam_hinuach` (yesh in `safek_hinuach`, per own words, maskana); `p_rambam_kone` (ein in `stolen_yeush_kone`, per own words, maskana) [where question is kone]; `p_rambam_olives` (ein in `olives_under_tree`, per own words, maskana); `p_rambam_orphans` (ein in `orphans_dates`, per own words, maskana); `p_rambam_siman` (ein in `siman_item`, per own words, maskana) [where siman is yesh_siman, question is finder]; `p_rambam_slaughter` (ein in `slaughter_after_yeush`, per Maggid Mishneh (R. Vidal of Tolosa), maskana) [where question is kone]; `p_rambam_sold` (yesh in `sold_after_theft`, per own words, maskana) [where reshut is shinui_reshut, question is kone]; `p_rambam_thief_buyer` (yesh in `stolen_from_buyer`, per own words, maskana) [where reshut is shinui_reshut, question is kone]; `p_rambam_thief_thief` (ein in `thief_after_thief`, per own words, maskana) [where question is kone]; `p_rambam_unaware` (ein in `no_siman_unaware`, per own words, maskana) [where owner_knew is lo_yada, question is finder]; `p_rambam_wind_dates` (yesh in `wind_dates`, per own words, maskana); `p_rambam_zuto` (yesh in `zuto_shel_yam`, per own words, maskana) [where lost_from_all is mikol_adam, question is finder].

Sources: Mishneh Torah, Robbery and Lost Property 6:1; Mishneh Torah, Robbery and Lost Property 14:6; Mishneh Torah, Robbery and Lost Property 14:7; Mishneh Torah, Robbery and Lost Property 5:10; Mishneh Torah, Robbery and Lost Property 15:15; Mishneh Torah, Robbery and Lost Property 15:1; Mishneh Torah, Robbery and Lost Property 2:1; Mishneh Torah, Robbery and Lost Property 15:16; Mishneh Torah, Robbery and Lost Property 14:3; Mishneh Torah, Theft 1:16; Maggid Mishneh on Mishneh Torah, Theft 1:16:1; Mishneh Torah, Theft 5:3; Mishneh Torah, Theft 1:18; Mishneh Torah, Theft 1:17; Mishneh Torah, Robbery and Lost Property 14:5; Mishneh Torah, Robbery and Lost Property 11:10.

### Rav Ashi, plain reading

Frame `rav_ashi/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `owner_knew`, `question`.
Under those features: fits if filled: `orphans_dates.owner_knew` = lo_yada.
Plain-text splits it cannot place: `p_ashi_rescue`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {owner_knew}: fits if filled (1 value): `orphans_dates.owner_knew` = lo_yada
- {siman}: fits if filled (2 values): `orphans_dates.siman` = yesh_siman, `wind_dates.siman` = ein_siman
- {lost_from_all}: fits if filled (2 values): `orphans_dates.lost_from_all` = mikol_adam, `wind_dates.lost_from_all` = metzuya
- {reshut}: fits if filled (2 values): `orphans_dates.reshut` = shinui_reshut, `wind_dates.reshut` = none
- {order}: fits if filled (2 values): `orphans_dates.order` = yeush_first, `wind_dates.order` = reshut_first
- {subject}: fits if filled (2 values): `orphans_dates.subject` = teruma, `wind_dates.subject` = aveida

Rows: `p_ashi_orphans` (ein in `orphans_dates`, per own words, maskana); `p_ashi_wind_dates` (yesh in `wind_dates`, per own words, maskana) [where owner_knew is yada, question is finder].

Sources: Bava Metzia 22b:9; Bava Metzia 22b:8.

### Rava, plain reading

Frame `rava/plain`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `siman`, `lost_from_all`, `question`.
Under those features: fits if filled: `olives_under_tree.siman` = ein_siman.
Plain-text splits it cannot place: `p_rava_coin_seen`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {lost_from_all}: fits if filled (2 values): `olives_under_tree.lost_from_all` = metzuya, `stolen_yeush_kone.lost_from_all` = metzuya
- {reshut}: fits if filled (3 values): `olives_under_tree.reshut` = none, `siman_item.reshut` = none, `zuto_shel_yam.reshut` = shinui_reshut
- {order}: fits if filled (4 values): `olives_under_tree.order` = reshut_first, `siman_item.order` = reshut_first, `stolen_yeush_kone.order` = reshut_first, `zuto_shel_yam.order` = yeush_first

Rows: `p_rava_kone` (ein in `stolen_yeush_kone`, per own words, maskana) [where question is kone]; `p_rava_olives` (ein in `olives_under_tree`, per the Gemara, maskana); `p_rava_siman` (ein in `siman_item`, per the Gemara, maskana) [where siman is yesh_siman, question is finder]; `p_rava_zuto` (yesh in `zuto_shel_yam`, per the Gemara, maskana) [where lost_from_all is mikol_adam, question is finder].

Sources: Bava Kamma 67b:2; Bava Kamma 67b:3; Bava Metzia 21b:15; Bava Metzia 21b:2; Bava Metzia 21b:3.

### Rava, as Mar Zutra reads it

Frame `rava/mar_zutra`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `siman`, `lost_from_all`, `question`.
Under those features: fits if filled: `olives_under_tree.siman` = ein_siman.
Plain-text splits it cannot place: `p_rava_coin_seen`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {lost_from_all}: fits if filled (2 values): `olives_under_tree.lost_from_all` = metzuya, `stolen_yeush_kone.lost_from_all` = metzuya
- {reshut}: fits if filled (3 values): `olives_under_tree.reshut` = none, `siman_item.reshut` = none, `zuto_shel_yam.reshut` = shinui_reshut
- {order}: fits if filled (4 values): `olives_under_tree.order` = reshut_first, `siman_item.order` = reshut_first, `stolen_yeush_kone.order` = reshut_first, `zuto_shel_yam.order` = yeush_first

Rows: `p_rava_kone` (ein in `stolen_yeush_kone`, per own words, maskana) [where question is kone]; `p_rava_olives` (ein in `olives_under_tree`, per the Gemara, maskana); `p_rava_siman` (ein in `siman_item`, per the Gemara, maskana) [where siman is yesh_siman, question is finder]; `p_rava_zuto` (yesh in `zuto_shel_yam`, per the Gemara, maskana) [where lost_from_all is mikol_adam, question is finder].

Sources: Bava Kamma 67b:2; Bava Kamma 67b:3; Bava Metzia 21b:15; Bava Metzia 21b:2; Bava Metzia 21b:3.

### Rema (R. Moshe Isserles), plain reading

Frame `rema/plain`. 1 row counts, 1 clashing pair. Features named in its rows' conditions: `question`, `order`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {order}: fits as recorded

Rows: `p_rema_sold` (split in `sold_after_theft`, per own words, maskana) [yesh where order is yeush_first, question is kone; ein where order is reshut_first, question is kone].

Sources: Shulchan Arukh, Choshen Mishpat 356:3.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 10 rows count, 24 clashing pairs. Features named in its rows' conditions: `owner_knew`, `lost_from_all`, `question`, `reshut`.
Under those features: fits if filled: `customs_exchange.reshut` = shinui_reshut, `olives_under_tree.lost_from_all` = metzuya, `orphans_dates.lost_from_all` = metzuya, `orphans_dates.owner_knew` = lo_yada.
Plain-text splits it cannot place: `p_sa_coin_seen`, `p_sa_rescue`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {lost_from_all}: fits if filled (8 values): `customs_exchange.lost_from_all` = mikol_adam, `figs_on_road.lost_from_all` = mikol_adam, `olives_under_tree.lost_from_all` = metzuya, `orphans_dates.lost_from_all` = metzuya, `scattered_coins.lost_from_all` = mikol_adam, `sold_after_theft.lost_from_all` = mikol_adam, `stolen_yeush_kone.lost_from_all` = metzuya, `wind_dates.lost_from_all` = mikol_adam
- {reshut}: fits if filled (8 values): `customs_exchange.reshut` = shinui_reshut, `figs_on_road.reshut` = shinui_reshut, `no_siman_unaware.reshut` = none, `olives_under_tree.reshut` = none, `orphans_dates.reshut` = none, `scattered_coins.reshut` = shinui_reshut, `wind_dates.reshut` = shinui_reshut, `zuto_shel_yam.reshut` = shinui_reshut
- {owner_knew, siman}: fits if filled (7 values): `customs_exchange.owner_knew` = yada, `olives_under_tree.siman` = ein_siman, `orphans_dates.owner_knew` = lo_yada, `orphans_dates.siman` = ein_siman, `sold_after_theft.owner_knew` = yada, `stolen_yeush_kone.owner_knew` = lo_yada, `stolen_yeush_kone.siman` = ein_siman
- {order}: fits if filled (9 values): `customs_exchange.order` = reshut_first, `figs_on_road.order` = reshut_first, `no_siman_unaware.order` = yeush_first, `olives_under_tree.order` = yeush_first, `orphans_dates.order` = yeush_first, `scattered_coins.order` = reshut_first, `stolen_yeush_kone.order` = yeush_first, `wind_dates.order` = reshut_first, `zuto_shel_yam.order` = reshut_first
- {siman, subject}: fits if filled (11 values): `customs_exchange.siman` = yesh_siman, `figs_on_road.siman` = yesh_siman, `olives_under_tree.siman` = ein_siman, `olives_under_tree.subject` = aveida, `orphans_dates.siman` = ein_siman, `orphans_dates.subject` = aveida, `scattered_coins.subject` = teruma, `sold_after_theft.siman` = yesh_siman, `stolen_yeush_kone.siman` = ein_siman, `stolen_yeush_kone.subject` = aveida, `wind_dates.siman` = yesh_siman

Rows: `p_sa_coins` (yesh in `scattered_coins`, per own words, maskana) [where owner_knew is yada, question is finder]; `p_sa_customs` (yesh in `customs_exchange`, per own words, maskana) [plain-text condition, not read: 'an exchange, which he likens to a sale ('שזו כמכירה היא')']; `p_sa_figs` (yesh in `figs_on_road`, per own words, maskana); `p_sa_kone` (ein in `stolen_yeush_kone`, per own words, maskana) [where reshut is none, question is kone]; `p_sa_olives` (ein in `olives_under_tree`, per own words, maskana); `p_sa_orphans` (ein in `orphans_dates`, per own words, maskana); `p_sa_sold` (yesh in `sold_after_theft`, per own words, maskana) [where reshut is shinui_reshut, question is kone]; `p_sa_unaware` (ein in `no_siman_unaware`, per own words, maskana) [where owner_knew is lo_yada, question is finder]; `p_sa_wind_dates` (yesh in `wind_dates`, per own words, maskana); `p_sa_zuto` (yesh in `zuto_shel_yam`, per own words, maskana) [where lost_from_all is mikol_adam, question is finder].

Sources: Shulchan Arukh, Choshen Mishpat 262:6; Shulchan Arukh, Choshen Mishpat 369:5; Shulchan Arukh, Choshen Mishpat 260:6; Shulchan Arukh, Choshen Mishpat 361:1; Shulchan Arukh, Choshen Mishpat 356:3; Shulchan Arukh, Choshen Mishpat 362:3; Shulchan Arukh, Choshen Mishpat 361:4; Shulchan Arukh, Choshen Mishpat 262:3; Shulchan Arukh, Choshen Mishpat 259:7.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `olives_under_tree.lost_from_all` | metzuya | 4 | `abaye/tosafot`, `rava/plain`, `rava/mar_zutra`, `shulchan_arukh/plain` |
| `orphans_dates.owner_knew` | lo_yada | 4 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rav_ashi/plain` |
| `coin_seen_falling.reshut` | none | 3 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `customs_exchange.owner_knew` | yada | 3 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `figs_on_road.lost_from_all` | mikol_adam | 3 | `abaye/plain`, `abaye/tosafot`, `shulchan_arukh/plain` |
| `no_siman_unaware.reshut` | none | 3 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `olives_under_tree.reshut` | none | 3 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `orphans_dates.reshut` | none | 3 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `safek_hinuach.reshut` | shinui_reshut | 3 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `scattered_coins.lost_from_all` | mikol_adam | 3 | `abaye/plain`, `abaye/tosafot`, `shulchan_arukh/plain` |
| `siman_item.reshut` | none | 3 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `stolen_yeush_kone.lost_from_all` | metzuya | 3 | `rava/plain`, `rava/mar_zutra`, `shulchan_arukh/plain` |
| `stolen_yeush_kone.owner_knew` | lo_yada | 3 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `thief_after_thief.owner_knew` | lo_yada | 3 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `zuto_shel_yam.reshut` | shinui_reshut | 3 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh` |
| `nemushot.lost_from_all` | mikol_adam | 2 | `abaye/plain`, `abaye/tosafot` |
| `thief_robber_jordan.lost_from_all` | mikol_adam | 2 | `abaye/plain`, `abaye/tosafot` |
| `customs_exchange.lost_from_all` | mikol_adam | 1 | `shulchan_arukh/plain` |
| `no_siman_unaware.order` | reshut_first | 1 | `r_yochanan/maggid_mishneh` |
| `orphans_dates.lost_from_all` | metzuya | 1 | `shulchan_arukh/plain` |
| `safek_hinuach.lost_from_all` | mikol_adam | 1 | `l_rambam_hinuach_vs_unaware` |
| `slaughter_after_yeush.lost_from_all` | metzuya | 1 | `r_yochanan/plain` |
| `slaughter_after_yeush.order` | reshut_first | 1 | `r_yochanan/maggid_mishneh` |
| `slaughter_after_yeush.owner_knew` | lo_yada | 1 | `rambam/maggid_mishneh` |
| `slaughter_after_yeush.reshut` | none | 1 | `rambam/maggid_mishneh` |
| `sold_after_theft.lost_from_all` | mikol_adam | 1 | `shulchan_arukh/plain` |
| `teruma_without_knowledge.reshut` | shinui_reshut | 1 | `rambam/kesef_mishneh` |
| `wind_dates.lost_from_all` | mikol_adam | 1 | `shulchan_arukh/plain` |
| `zuto_shel_yam.order` | yeush_first | 1 | `r_yochanan/maggid_mishneh` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_baraita_beams_stam` (ein in `river_beams`, per the Gemara, deflected) in `baraita_bm_22a_river/plain` (the reading names no feature, so tested on the whole schema: `owner_knew`, `siman`, `lost_from_all`, `question`, `reshut`, `order`, `subject`): fits with the other rows of that reading. Sources: Bava Metzia 22a:3.
- `p_baraita_teruma_stam` (yesh in `teruma_without_knowledge`, per the Gemara, deflected) in `baraita_bm_22a_teruma/plain` (the reading names no feature, so tested on the whole schema: `owner_knew`, `siman`, `lost_from_all`, `question`, `reshut`, `order`, `subject`): fits with the other rows of that reading. Sources: Bava Metzia 22a:7.
- `p_meir_fruit_stam` (yesh in `scattered_fruit`, per the Gemara, deflected) in `r_meir/plain` (the reading names no feature, so tested on the whole schema: `owner_knew`, `siman`, `lost_from_all`, `question`, `reshut`, `order`, `subject`): fits with the other rows of that reading. Sources: Bava Metzia 21b:6.
- `p_rava_orphans` (yesh in `orphans_dates`, per Tosafot, rejected) in `rava/tosafot` (tested on the features that reading names: `siman`, `lost_from_all`, `question`): conflicts with that reading unless unknown values are filled: `olives_under_tree.siman` = yesh_siman, `orphans_dates.siman` = ein_siman. Sources: Tosafot on Bava Metzia 22b:9:1.
- `p_rava_unaware` (yesh in `no_siman_unaware`, per own words, rejected) [where siman is ein_siman, question is finder] in `rava/plain` (tested on the features that reading names: `siman`, `lost_from_all`, `question`): conflicts with that reading unless unknown values are filled: `olives_under_tree.siman` = yesh_siman. Sources: Bava Metzia 21b:1; Bava Metzia 21b:4; Bava Metzia 22b:6.
- `p_shimon_hides_abaye` (yesh in `thief_hides`, per Abaye, deflected) in `r_shimon/abaye` (the reading names no feature, so tested on the whole schema: `owner_knew`, `siman`, `lost_from_all`, `question`, `reshut`, `order`, `subject`): fits with the other rows of that reading. Sources: Bava Kamma 66b:10; Bava Kamma 66b:11.
- `p_shimon_hides_kitzuan` (yesh in `thief_hides`, per Rav Yosef, rejected) [plain-text condition, not read: 'despair together with trimming, a change of the item'] in `r_shimon/rav_yosef` (the reading names no feature, so tested on the whole schema: `owner_knew`, `siman`, `lost_from_all`, `question`, `reshut`, `order`, `subject`): fits with the other rows of that reading. Sources: Bava Kamma 66b:11; Bava Kamma 66b:12; Rashi on Bava Kamma 66b:11:1.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'an exchange, which he likens to a sale ('שזו כמכירה היא')': `p_rambam_customs`, `p_sa_customs`.
- 'despair together with a change of name': `p_shimon_hides_shem`.
- 'despair together with trimming, a change of the item': `p_shimon_hides_kitzuan`.
- 'if the owners despaired': `p_mishna_rescue`.
- 'only when it is known that the owners despaired; if the finder does not know, he must return them': `p_rambam_beams`.
- 'where the owners are known to have despaired': `p_shimon_hides_ulla`.
- 'where there is despair (a thief, whose victim does not know whom to sue)': `p_tanna_kamma_hides`.
- 'yesh from a Jewish robber, whose victim despairs; ein from a gentile robber, whose victim does not': `p_yosef_customs`.
- 'yesh from a Jewish robber, whose victim is presumed to despair; ein from a gentile robber, whose is not': `p_ashi_rescue`, `p_rambam_rescue`, `p_sa_rescue`.
- 'yesh from a gentile robber; ein from a Jewish robber, whom the owner expects to sue': `p_ashi_customs`.
- 'yesh if he waited until the owners despaired and then took it; ein if he took it before the despair, which is robbery': `p_rava_coin_seen`, `p_sa_coin_seen`.
