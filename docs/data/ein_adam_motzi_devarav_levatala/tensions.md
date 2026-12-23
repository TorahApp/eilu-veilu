# Tensions in אין אדם מוציא דבריו לבטלה (`ein_adam_motzi_devarav_levatala`)

These are machine-generated candidates, not findings. `tools/find_tensions.py` looks for places where one authority's stances in two cases seem to clash (accepting the principle, `yesh`, in one and rejecting it, `ein`, in the other; sure in one and unsure, `safek`, in the other; or a `split` that the other case falls on the wrong side of), the way the Gemara asks a kashya, and for inferences that lean on a weak premise. It sees only what the map records: stances, who reports them, branches, statuses, conditions and links. It does not read the Gemara, so every candidate needs a reader to check it against the sugya. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- Each row is shown as `id` (stance in `case`, per whose reading, status). An id with `<=` is derived: the first row's authority, committed to the second row's stance because that authority follows it.
- **Unanswered**: nothing in the map separates the rows.
- **Known false positive**: a reviewer checked the candidate against the text and found no contradiction.
- **Explained**: something in the map appears to separate them: the reader has their own row for the other case, a premise is replaced in that reading, a structured split reading places both cases on their sides, a code rules out of a doubt the Talmud itself leaves open in that case (a Tanna's, an Amora's or the anonymous Gemara's teiku safek, from a source), a row's condition is written against a case feature (such as `law_level` or `hangs_on`) and the other row's case falls outside it, or both rows carry different plain-text conditions (there the engine only sees that the texts differ; it does not check that they exclude each other).
- **Unchecked**: a split (or split variant) whose condition is plain text may separate them, but the engine cannot place the other case on one of its sides; or a row's condition is written against a case feature that the other row's case does not record, because it was not looked up, is disputed or varies within the case (the case's `features_note` may say which), so the engine cannot tell whether it separates them.
- **Answered**: one side is rejected, reversed, hava_amina or deflected, or is blocked by a defeats_inference from the same reading, the anonymous Gemara, or a settled conclusion.
- Stances clash when one row is `yesh` and the other `ein`; when one is `safek` (the authority is unsure) and the other definite, unless the text itself leaves the safek open (teiku); or when one is `split` and the other row's case does not fall on the split's side of the same stance.
- Rules: `same_authority` (one authority, two cases), `cross_reader` (the same, across two Amoraim's readings of him), `same_case` (two of his own rulings in one case whose stances clash and that no link relates), `inherited` (through a follower, or a code that rules like one), `inference` (a follows_from or depends_on with a weak premise), `link_structure` (a link whose ends don't fit its type).
- The `contradicts` links are the known contradictions: the Gemara's own, and those a commentator such as Tosafot raises (`raised_by`). The engine never reads them; they are the answer key for the recall tables, one per raiser.

## Recall on the Gemara's own contradictions

The engine ignores the `contradicts` links and rediscovers 1 of 1 (100%) of the contradictions the Gemara raises.

| Known contradiction | Rows | Outcome | Found | How the engine reads it |
|---|---|---|---|---|
| `l_bsh_lentils_contradicts_figs` | `p_bsh_lentils_chizkiyah` / `p_bsh_figs` | teyuvta | yes | answered: `p_bsh_lentils_chizkiyah` is rejected |

## Recall on Mishneh LaMelech (R. Yehudah Rosanes)'s contradictions

The engine ignores the `contradicts` links and rediscovers 2 of 2 (100%) of the contradictions Mishneh LaMelech (R. Yehudah Rosanes) raises.

| Known contradiction | Rows | Outcome | Found | How the engine reads it |
|---|---|---|---|---|
| `l_rambam_self_vs_under_month` | `p_rambam_self` / `p_rambam_under_month` | open | yes | unanswered: no condition, status or variant row separates the two rows |
| `l_rambam_self_vs_vessel` | `p_rambam_self` / `p_rambam_vessel` | open | yes | unanswered: no condition, status or variant row separates the two rows |

## Recall on Tosafot's contradictions

The engine ignores the `contradicts` links and rediscovers 2 of 2 (100%) of the contradictions Tosafot raises.

| Known contradiction | Rows | Outcome | Found | How the engine reads it |
|---|---|---|---|---|
| `l_rav_slave_vs_vessel` | `p_rav_slave_rabba` / `p_rav_vessel` | answered | yes | unanswered: no condition, status or variant row separates the two rows |
| `l_rav_slave_vs_limb` | `p_rav_slave_rabba` / `p_rav_limb` | answered | yes | unanswered: no condition, status or variant row separates the two rows |

## New candidates

9 pairs that no `contradicts` link records: 6 unanswered, 0 known false positives, 0 explained, 0 unchecked, 3 answered.

### Unanswered (6)

Nothing in the map separates the two rows: a real kashya, a repeat of one, or a sign that the map is missing a row or a condition.

- **Rambam (Mishneh Torah)** (same_authority): `p_rambam_limb` (ein in `limb_valuation`, per own words, maskana) vs `p_rambam_self` (yesh in `consecrating_self`, per own words, maskana). No condition, status or variant row separates the two rows. Same shape as the known `l_rambam_self_vs_under_month`. Refs: Mishneh Torah, Appraisals and Devoted Property 2:1; Kessef Mishneh on Mishneh Torah, Appraisals and Devoted Property 2:1:1; Mishneh Torah, Appraisals and Devoted Property 6:20; Mishneh LaMelech on Mishneh Torah, Appraisals and Devoted Property 6:20:1.
- **Rav** (same_authority): `p_rav_fellows_animal` (yesh in `fellows_animal_hekdesh`, per the Gemara, maskana) vs `p_rav_slave_rabba` (ein in `consecrating_slave`, per the Gemara, contested). No condition, status or variant row separates the two rows. Same shape as the known `l_rav_slave_vs_vessel`. Refs: Arakhin 5b:3; Arakhin 5b:4; Arakhin 5b:5; Gittin 38b:8; Gittin 39a:1.
- **Rav** (same_authority): `p_rav_fellows_animal_ashi` (split in `fellows_animal_hekdesh`, per Rav Ashi, maskana) vs `p_rav_slave_rabba` (ein in `consecrating_slave`, per the Gemara, contested). `consecrating_slave` cannot be placed on a side of the split `p_rav_fellows_animal_ashi`; no condition, status or variant row separates the two rows. Refs: Arakhin 5b:6; Rashi on Arakhin 5b:6:1; Rashi on Arakhin 5b:6:2; Gittin 38b:8; Gittin 39a:1.
- **Rav** (same_authority): `p_rav_slave_rabba` (ein in `consecrating_slave`, per the Gemara, contested) vs `p_rav_pesach_rid` (yesh in `pesach_meat`, per Tosafot Rid (R. Isaiah di Trani), maskana). No condition, status or variant row separates the two rows. Same shape as the known `l_rav_slave_vs_vessel`. Refs: Gittin 38b:8; Gittin 39a:1; Pesachim 53a:13; Tosafot Rid on Pesachim 53a:1; Tosafot on Pesachim 53a:13:1.
- **Rav** (inherited): `p_rav_slave_rabba` (ein in `consecrating_slave`, per the Gemara, contested) vs `p_rav_fellows_animal<=p_meir_fellows_animal` (yesh in `fellows_animal_hekdesh`, per the Gemara, maskana). No condition, status or variant row separates the two rows. Same shape as the known `l_rav_slave_vs_vessel`. Refs: Gittin 38b:8; Gittin 39a:1; Arakhin 5b:3; Arakhin 5b:5.
- **Rambam (Mishneh Torah)** (same_authority): `p_rambam_self` (yesh in `consecrating_self`, per own words, maskana) vs `p_rambam_impure` (ein in `impure_animal_burnt_offering`, per own words, maskana). No condition, status or variant row separates the two rows. Same shape as the known `l_rambam_self_vs_under_month`. Refs: Mishneh Torah, Appraisals and Devoted Property 6:20; Mishneh LaMelech on Mishneh Torah, Appraisals and Devoted Property 6:20:1; Mishneh Torah, Substitution 2:1; Mishneh Torah, Sacrificial Procedure 15:6; Kessef Mishneh on Mishneh Torah, Substitution 2:1:1; Kessef Mishneh on Mishneh Torah, Sacrificial Procedure 15:6:1.

### Known false positives (0)

A reviewer checked these against the text. Each gives the reason, and the field the map would need for the engine to see it.

None.

### Explained (0)

Something in the map appears to separate the two rows.

None.

### Unchecked (0)

A condition may separate the two rows, but the engine cannot tell: it is a split's plain text, or it depends on a detail that the other row's case does not record.

None.

### Answered (3)

One side is dropped in the map, or blocked by a defeats_inference that binds the other side.

- **Beit Shammai** (same_authority): `p_bsh_figs_ha` (yesh in `nazir_from_figs`, per the Gemara, hava_amina) vs `p_bsh_lentils_chizkiyah` (ein in `barley_meal_offering`, per Chizkiyah, rejected). `p_bsh_figs_ha` is hava_amina. Same shape as the known `l_bsh_lentils_contradicts_figs`. Refs: Nazir 9a:2; Nazir 9a:4; Nazir 9b:6; Nazir 9b:7; Tosafot on Nazir 9b:7:1; Tosafot on Nazir 9b:7:2.
- **Beit Shammai** (cross_reader): `p_bsh_lentils_chizkiyah` (ein in `barley_meal_offering`, per Chizkiyah, rejected) vs `p_bsh_cow_rami` (yesh in `cow_and_door_nazir`, per Rami bar Chama, rejected). `p_bsh_lentils_chizkiyah` is rejected. Same shape as the known `l_bsh_lentils_contradicts_figs`. Refs: Nazir 9b:6; Nazir 9b:7; Tosafot on Nazir 9b:7:1; Tosafot on Nazir 9b:7:2; Nazir 10a:3; Nazir 10a:4; Rashi on Nazir 10a:2:1.
- **Beit Shammai** (cross_reader): `p_bsh_lentils_chizkiyah` (ein in `barley_meal_offering`, per Chizkiyah, rejected) vs `p_bsh_cow_rava` (yesh in `cow_and_door_nazir`, per Rava, maskana). `p_bsh_lentils_chizkiyah` is rejected. Same shape as the known `l_bsh_lentils_contradicts_figs`. Refs: Nazir 9b:6; Nazir 9b:7; Tosafot on Nazir 9b:7:1; Tosafot on Nazir 9b:7:2; Nazir 10b:3; Nazir 10b:5; Tosafot on Nazir 10b:2:1.

## Across principles

Rows are compared across principles only where an external proposition here records a stance on a mapped principle (directly, or inherited through `depends_on` and one hop of `rules_like` without `stance_note` or a derivation `follows_from`); the rest are pointers for a reader.

- R. Meir has positions in `bereira` (safek, yesh), `davar_shelo_ba` (ein, not_this_principle, safek, yesh), `kinyan_peirot` (yesh), `gorem_lemamon` (yesh), `ein_adam_motzi_devarav_levatala` (not_this_principle, yesh), `rov_vekavua` (ein, yesh), `yeush` (not_this_principle, yesh), `bittul` (ein), `shlichut` (yesh), `grama` (not_this_principle, yesh), `chazaka` (not_this_principle, safek, split, yesh), `asmachta` (yesh), `migo` (ein, not_this_principle), `shinui_koneh` (ein, not_this_principle, split, yesh), `ones_patur` (ein, not_this_principle, split), `devarim_shebalev` (not_this_principle), `bari_veshema` (not_this_principle), `sfek_sfeika` (ein, not_this_principle, yesh), `issur_al_issur` (ein, yesh), `kim_lei` (ein, yesh), `zechin` (ein, not_this_principle).
- R. Yose has positions in `bereira` (ein, not_this_principle, yesh), `kinyan_peirot` (safek), `ein_adam_motzi_devarav_levatala` (not_this_principle, yesh), `rov_vekavua` (yesh), `shlichut` (ein, yesh), `grama` (yesh), `chazaka` (not_this_principle, yesh), `asmachta` (yesh), `zeh_vazeh_gorem` (ein, not_this_principle, yesh), `kavana` (yesh), `sfek_sfeika` (yesh), `issur_al_issur` (ein, yesh), `tzricha_legufa` (ein, not_this_principle, yesh).
- R. Shimon has positions in `bereira` (ein, not_this_principle, split, yesh), `kinyan_peirot` (ein, yesh), `gorem_lemamon` (not_this_principle, split, yesh), `ein_adam_motzi_devarav_levatala` (not_this_principle), `davar_sheeino_mitkaven` (ein, not_this_principle, split, yesh), `yeush` (yesh), `bittul` (split), `chazaka` (safek, yesh), `shinui_koneh` (ein, yesh), `ones_patur` (not_this_principle, yesh), `mitzvah_baaveirah` (yesh), `sfek_sfeika` (ein, not_this_principle, yesh), `osek_bemitzvah` (not_this_principle), `chatzi_shiur` (not_this_principle), `issur_al_issur` (ein, not_this_principle, yesh), `tzricha_legufa` (ein, yesh).
- Rambam (Mishneh Torah) has positions in `bereira` (ein, not_this_principle, safek, split, yesh), `davar_shelo_ba` (ein, not_this_principle, safek, split), `kinyan_peirot` (ein, not_this_principle), `gorem_lemamon` (ein, not_this_principle), `ein_adam_motzi_devarav_levatala` (ein, not_this_principle, yesh), `davar_sheeino_mitkaven` (ein, yesh), `rov_vekavua` (ein, not_this_principle, split, yesh), `yeush` (ein, split, yesh), `bittul` (ein, split, yesh), `shlichut` (ein, not_this_principle, yesh), `grama` (ein, not_this_principle, split, yesh), `chazaka` (ein, not_this_principle, safek, split, yesh), `asmachta` (ein, not_this_principle, yesh), `zeh_vazeh_gorem` (ein, not_this_principle, yesh), `migo` (ein, not_this_principle, safek, yesh), `kavana` (ein, split, yesh), `shinui_koneh` (ein, not_this_principle, split, yesh), `ones_patur` (ein, not_this_principle, safek, yesh), `mitzvah_baaveirah` (ein, not_this_principle, yesh), `devarim_shebalev` (ein, not_this_principle, yesh), `avid_lo_mehani` (ein, not_this_principle, yesh), `bari_veshema` (ein, not_this_principle, yesh), `aseh_docheh` (ein, yesh), `sfek_sfeika` (ein, not_this_principle, yesh), `osek_bemitzvah` (ein, not_this_principle, yesh), `chatzi_shiur` (not_this_principle, yesh), `issur_al_issur` (ein, not_this_principle, yesh), `kim_lei` (ein, not_this_principle, split, yesh), `zechin` (ein, not_this_principle, safek, split, yesh), `hoil` (ein, not_this_principle, yesh), `mitoch` (ein, not_this_principle, yesh), `tzricha_legufa` (ein, not_this_principle).
- Shulchan Arukh (R. Yosef Karo) has positions in `bereira` (ein, not_this_principle, safek, split, yesh), `davar_shelo_ba` (ein, not_this_principle, split, yesh), `kinyan_peirot` (ein, not_this_principle), `gorem_lemamon` (not_this_principle), `ein_adam_motzi_devarav_levatala` (not_this_principle), `davar_sheeino_mitkaven` (safek, yesh), `rov_vekavua` (ein, split, yesh), `yeush` (ein, split, yesh), `bittul` (ein, split, yesh), `shlichut` (ein, yesh), `grama` (ein, split, yesh), `chazaka` (ein, safek, split, yesh), `asmachta` (ein, not_this_principle, yesh), `zeh_vazeh_gorem` (ein, not_this_principle, yesh), `migo` (ein, not_this_principle, safek, yesh), `kavana` (ein, not_this_principle, split, yesh), `shinui_koneh` (ein, not_this_principle, split, yesh), `ones_patur` (ein, not_this_principle, safek, yesh), `mitzvah_baaveirah` (ein, not_this_principle, yesh), `devarim_shebalev` (ein, not_this_principle, safek, yesh), `avid_lo_mehani` (ein, not_this_principle), `bari_veshema` (ein, not_this_principle, yesh), `aseh_docheh` (ein, not_this_principle, yesh), `sfek_sfeika` (ein, not_this_principle, yesh), `osek_bemitzvah` (ein, not_this_principle, split, yesh), `chatzi_shiur` (yesh), `issur_al_issur` (ein, yesh), `kim_lei` (ein, yesh), `zechin` (ein, not_this_principle, safek, split, yesh), `hoil` (not_this_principle, yesh), `mitoch` (ein, not_this_principle, split, yesh), `tzricha_legufa` (ein, not_this_principle, yesh).
- Rav has positions in `bereira` (yesh), `davar_shelo_ba` (yesh), `ein_adam_motzi_devarav_levatala` (ein, not_this_principle, split, yesh), `davar_sheeino_mitkaven` (ein, not_this_principle, yesh), `rov_vekavua` (ein, not_this_principle, yesh), `yeush` (not_this_principle, yesh), `bittul` (ein, split), `shlichut` (yesh), `grama` (not_this_principle, yesh), `chazaka` (ein), `asmachta` (ein, yesh), `migo` (yesh), `ones_patur` (yesh), `bari_veshema` (ein, not_this_principle), `aseh_docheh` (ein), `sfek_sfeika` (yesh), `osek_bemitzvah` (ein, not_this_principle, yesh), `chatzi_shiur` (not_this_principle), `issur_al_issur` (ein), `kim_lei` (ein, yesh), `zechin` (yesh), `mitoch` (not_this_principle).
- Beit Hillel has positions in `bereira` (ein, not_this_principle, yesh), `ein_adam_motzi_devarav_levatala` (not_this_principle), `shlichut` (yesh), `shinui_koneh` (ein, yesh), `ones_patur` (yesh), `devarim_shebalev` (ein), `aseh_docheh` (yesh), `osek_bemitzvah` (yesh), `hoil` (yesh), `mitoch` (ein, not_this_principle, yesh).
- Beit Shammai has positions in `ein_adam_motzi_devarav_levatala` (ein, not_this_principle, yesh), `shlichut` (not_this_principle), `shinui_koneh` (ein, not_this_principle), `ones_patur` (split), `devarim_shebalev` (split), `aseh_docheh` (ein, yesh), `osek_bemitzvah` (yesh), `issur_al_issur` (ein), `hoil` (not_this_principle), `mitoch` (ein, not_this_principle), `tzricha_legufa` (not_this_principle, yesh).
- depends_on `x_bsh_ein_sheelah` (Beit Shammai on `sheelah_behekdesh`): not mapped yet, so not checked.
- depends_on `x_yose_gemar_devarav` (R. Yose on `gemar_devarav`): not mapped yet, so not checked.
- depends_on `x_shimon_hitnadev` (R. Shimon on `derech_hamitnadvim`): not mapped yet, so not checked.
