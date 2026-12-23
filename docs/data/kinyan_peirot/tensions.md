# Tensions in קנין פירות כקנין הגוף דמי (`kinyan_peirot`)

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

## Recall on Tosafot's contradictions

The engine ignores the `contradicts` links and rediscovers 1 of 1 (100%) of the contradictions Tosafot raises.

| Known contradiction | Rows | Outcome | Found | How the engine reads it |
|---|---|---|---|---|
| `l_tos_yehuda_father_vs_slave` | `p_yehuda_father_field_rnby` / `p_yehuda_slave` | answered | yes | unanswered: no condition, status or variant row separates the two rows |

## New candidates

0 pairs that no `contradicts` link records: 0 unanswered, 0 known false positives, 0 explained, 0 unchecked, 0 answered.

### Unanswered (0)

Nothing in the map separates the two rows: a real kashya, a repeat of one, or a sign that the map is missing a row or a condition.

None.

### Known false positives (0)

A reviewer checked these against the text. Each gives the reason, and the field the map would need for the engine to see it.

None.

### Explained (0)

Something in the map appears to separate the two rows.

None.

### Unchecked (0)

A condition may separate the two rows, but the engine cannot tell: it is a split's plain text, or it depends on a detail that the other row's case does not record.

None.

### Answered (0)

One side is dropped in the map, or blocked by a defeats_inference that binds the other side.

None.

## Across principles

Rows are compared across principles only where an external proposition here records a stance on a mapped principle (directly, or inherited through `depends_on` and one hop of `rules_like` without `stance_note` or a derivation `follows_from`); the rest are pointers for a reader.

- R. Meir has positions in `bereira` (safek, yesh), `davar_shelo_ba` (ein, not_this_principle, safek, yesh), `kinyan_peirot` (yesh), `gorem_lemamon` (yesh), `ein_adam_motzi_devarav_levatala` (not_this_principle, yesh), `rov_vekavua` (ein, yesh), `yeush` (not_this_principle, yesh), `bittul` (ein), `shlichut` (yesh), `grama` (not_this_principle, yesh), `chazaka` (not_this_principle, safek, split, yesh), `asmachta` (yesh), `migo` (ein, not_this_principle), `shinui_koneh` (ein, not_this_principle, split, yesh), `ones_patur` (ein, not_this_principle, split), `devarim_shebalev` (not_this_principle), `bari_veshema` (not_this_principle), `sfek_sfeika` (ein, not_this_principle, yesh), `issur_al_issur` (ein, yesh), `kim_lei` (ein, yesh), `zechin` (ein, not_this_principle).
- R. Yehuda (bar Ilai) has positions in `bereira` (ein, not_this_principle, yesh), `kinyan_peirot` (ein, yesh), `davar_sheeino_mitkaven` (ein, split, yesh), `bittul` (ein, not_this_principle, yesh), `chazaka` (ein, safek), `asmachta` (ein, not_this_principle, yesh), `shinui_koneh` (ein, not_this_principle, split, yesh), `ones_patur` (yesh), `sfek_sfeika` (ein), `osek_bemitzvah` (yesh), `issur_al_issur` (ein, yesh), `zechin` (ein, yesh), `tzricha_legufa` (ein, not_this_principle).
- R. Yose has positions in `bereira` (ein, not_this_principle, yesh), `kinyan_peirot` (safek), `ein_adam_motzi_devarav_levatala` (not_this_principle, yesh), `rov_vekavua` (yesh), `shlichut` (ein, yesh), `grama` (yesh), `chazaka` (not_this_principle, yesh), `asmachta` (yesh), `zeh_vazeh_gorem` (ein, not_this_principle, yesh), `kavana` (yesh), `sfek_sfeika` (yesh), `issur_al_issur` (ein, yesh), `tzricha_legufa` (ein, not_this_principle, yesh).
- R. Shimon has positions in `bereira` (ein, not_this_principle, split, yesh), `kinyan_peirot` (ein, yesh), `gorem_lemamon` (not_this_principle, split, yesh), `ein_adam_motzi_devarav_levatala` (not_this_principle), `davar_sheeino_mitkaven` (ein, not_this_principle, split, yesh), `yeush` (yesh), `bittul` (split), `chazaka` (safek, yesh), `shinui_koneh` (ein, yesh), `ones_patur` (not_this_principle, yesh), `mitzvah_baaveirah` (yesh), `sfek_sfeika` (ein, not_this_principle, yesh), `osek_bemitzvah` (not_this_principle), `chatzi_shiur` (not_this_principle), `issur_al_issur` (ein, not_this_principle, yesh), `tzricha_legufa` (ein, yesh).
- R. Yochanan has positions in `bereira` (ein, yesh), `davar_shelo_ba` (ein, not_this_principle), `kinyan_peirot` (yesh), `davar_sheeino_mitkaven` (ein, not_this_principle, yesh), `rov_vekavua` (split), `yeush` (ein, split, yesh), `bittul` (ein, split, yesh), `shlichut` (ein), `chazaka` (not_this_principle, yesh), `asmachta` (yesh), `migo` (ein, yesh), `shinui_koneh` (ein, yesh), `ones_patur` (ein, yesh), `mitzvah_baaveirah` (ein, yesh), `avid_lo_mehani` (not_this_principle), `bari_veshema` (ein, not_this_principle, yesh), `aseh_docheh` (ein), `osek_bemitzvah` (not_this_principle), `chatzi_shiur` (ein, yesh), `issur_al_issur` (ein, yesh), `kim_lei` (ein, yesh), `zechin` (ein, yesh), `hoil` (ein, not_this_principle, yesh), `mitoch` (ein, safek, yesh).
- Rambam (Mishneh Torah) has positions in `bereira` (ein, not_this_principle, safek, split, yesh), `davar_shelo_ba` (ein, not_this_principle, safek, split), `kinyan_peirot` (ein, not_this_principle), `gorem_lemamon` (ein, not_this_principle), `ein_adam_motzi_devarav_levatala` (ein, not_this_principle, yesh), `davar_sheeino_mitkaven` (ein, yesh), `rov_vekavua` (ein, not_this_principle, split, yesh), `yeush` (ein, split, yesh), `bittul` (ein, split, yesh), `shlichut` (ein, not_this_principle, yesh), `grama` (ein, not_this_principle, split, yesh), `chazaka` (ein, not_this_principle, safek, split, yesh), `asmachta` (ein, not_this_principle, yesh), `zeh_vazeh_gorem` (ein, not_this_principle, yesh), `migo` (ein, not_this_principle, safek, yesh), `kavana` (ein, split, yesh), `shinui_koneh` (ein, not_this_principle, split, yesh), `ones_patur` (ein, not_this_principle, safek, yesh), `mitzvah_baaveirah` (ein, not_this_principle, yesh), `devarim_shebalev` (ein, not_this_principle, yesh), `avid_lo_mehani` (ein, not_this_principle, yesh), `bari_veshema` (ein, not_this_principle, yesh), `aseh_docheh` (ein, yesh), `sfek_sfeika` (ein, not_this_principle, yesh), `osek_bemitzvah` (ein, not_this_principle, yesh), `chatzi_shiur` (not_this_principle, yesh), `issur_al_issur` (ein, not_this_principle, yesh), `kim_lei` (ein, not_this_principle, split, yesh), `zechin` (ein, not_this_principle, safek, split, yesh), `hoil` (ein, not_this_principle, yesh), `mitoch` (ein, not_this_principle, yesh), `tzricha_legufa` (ein, not_this_principle).
- Shulchan Arukh (R. Yosef Karo) has positions in `bereira` (ein, not_this_principle, safek, split, yesh), `davar_shelo_ba` (ein, not_this_principle, split, yesh), `kinyan_peirot` (ein, not_this_principle), `gorem_lemamon` (not_this_principle), `ein_adam_motzi_devarav_levatala` (not_this_principle), `davar_sheeino_mitkaven` (safek, yesh), `rov_vekavua` (ein, split, yesh), `yeush` (ein, split, yesh), `bittul` (ein, split, yesh), `shlichut` (ein, yesh), `grama` (ein, split, yesh), `chazaka` (ein, safek, split, yesh), `asmachta` (ein, not_this_principle, yesh), `zeh_vazeh_gorem` (ein, not_this_principle, yesh), `migo` (ein, not_this_principle, safek, yesh), `kavana` (ein, not_this_principle, split, yesh), `shinui_koneh` (ein, not_this_principle, split, yesh), `ones_patur` (ein, not_this_principle, safek, yesh), `mitzvah_baaveirah` (ein, not_this_principle, yesh), `devarim_shebalev` (ein, not_this_principle, safek, yesh), `avid_lo_mehani` (ein, not_this_principle), `bari_veshema` (ein, not_this_principle, yesh), `aseh_docheh` (ein, not_this_principle, yesh), `sfek_sfeika` (ein, not_this_principle, yesh), `osek_bemitzvah` (ein, not_this_principle, split, yesh), `chatzi_shiur` (yesh), `issur_al_issur` (ein, yesh), `kim_lei` (ein, yesh), `zechin` (ein, not_this_principle, safek, split, yesh), `hoil` (not_this_principle, yesh), `mitoch` (ein, not_this_principle, split, yesh), `tzricha_legufa` (ein, not_this_principle, yesh).
- Shmuel has positions in `bereira` (ein, yesh), `davar_shelo_ba` (ein, split, yesh), `kinyan_peirot` (not_this_principle, yesh), `gorem_lemamon` (yesh), `davar_sheeino_mitkaven` (yesh), `rov_vekavua` (ein, yesh), `bittul` (split), `shlichut` (ein, yesh), `chazaka` (ein, safek, yesh), `zeh_vazeh_gorem` (ein, not_this_principle), `migo` (yesh), `shinui_koneh` (ein, yesh), `ones_patur` (ein), `mitzvah_baaveirah` (ein, split), `devarim_shebalev` (ein, not_this_principle, yesh), `bari_veshema` (ein, not_this_principle, yesh), `sfek_sfeika` (ein, not_this_principle, yesh), `issur_al_issur` (ein, yesh), `kim_lei` (yesh), `zechin` (ein, yesh), `hoil` (yesh), `tzricha_legufa` (ein, not_this_principle).
- Rav Yehuda has positions in `bereira` (ein), `kinyan_peirot` (ein), `asmachta` (yesh), `migo` (yesh), `ones_patur` (yesh), `mitzvah_baaveirah` (ein, not_this_principle, yesh), `bari_veshema` (ein, yesh), `aseh_docheh` (yesh).
- Rebbi has positions in `bereira` (ein, not_this_principle), `davar_shelo_ba` (yesh), `kinyan_peirot` (ein), `shlichut` (ein), `zeh_vazeh_gorem` (ein, not_this_principle, yesh), `migo` (yesh), `issur_al_issur` (yesh).
- Rabban Shimon ben Gamliel has positions in `bereira` (not_this_principle, yesh), `kinyan_peirot` (yesh), `grama` (not_this_principle, yesh), `ones_patur` (not_this_principle, yesh), `devarim_shebalev` (not_this_principle), `sfek_sfeika` (ein), `zechin` (ein), `hoil` (yesh).
- Rava has positions in `bereira` (safek), `kinyan_peirot` (ein), `gorem_lemamon` (not_this_principle, yesh), `davar_sheeino_mitkaven` (ein), `yeush` (ein, not_this_principle, split, yesh), `bittul` (ein, yesh), `shlichut` (ein, yesh), `grama` (ein), `chazaka` (ein, not_this_principle, split), `asmachta` (ein, not_this_principle, yesh), `migo` (ein, safek, yesh), `kavana` (ein, not_this_principle, yesh), `shinui_koneh` (ein, yesh), `ones_patur` (ein, not_this_principle, split, yesh), `mitzvah_baaveirah` (ein, not_this_principle), `devarim_shebalev` (safek, yesh), `avid_lo_mehani` (ein, yesh), `bari_veshema` (not_this_principle), `aseh_docheh` (ein, not_this_principle, yesh), `sfek_sfeika` (not_this_principle), `osek_bemitzvah` (not_this_principle), `issur_al_issur` (ein, yesh), `kim_lei` (ein, not_this_principle, yesh), `zechin` (split), `hoil` (not_this_principle, yesh), `mitoch` (not_this_principle, yesh), `tzricha_legufa` (yesh).
- Rami bar Chama has positions in `davar_shelo_ba` (yesh), `kinyan_peirot` (safek), `migo` (ein), `zechin` (yesh).
- Reish Lakish has positions in `davar_shelo_ba` (not_this_principle), `kinyan_peirot` (ein), `rov_vekavua` (yesh), `yeush` (yesh), `bittul` (ein, split), `grama` (ein, yesh), `kavana` (yesh), `ones_patur` (ein, yesh), `aseh_docheh` (ein, yesh), `chatzi_shiur` (ein, yesh), `issur_al_issur` (ein), `kim_lei` (yesh), `zechin` (ein), `hoil` (not_this_principle, safek, yesh), `mitoch` (ein).
- Amemar has positions in `kinyan_peirot` (not_this_principle), `gorem_lemamon` (not_this_principle), `chazaka` (safek), `zeh_vazeh_gorem` (ein, not_this_principle).
