# Tensions in ברירה (`bereira`)

These are machine-generated candidates, not findings. `tools/find_tensions.py` looks for places where one authority seems to hold opposite views in two cases (accepting the principle, `yesh`, in one and rejecting it, `ein`, in the other), the way the Gemara asks a kashya, and for inferences that lean on a weak premise. It sees only what the map records: stances, who reports them, branches, statuses, conditions and links. It does not read the Gemara, so every candidate needs a reader to check it against the sugya. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- Each row is shown as `id` (stance in `case`, per whose reading, status). An id with `<=` is derived: the first row's authority, committed to the second row's stance because that authority follows it.
- **Unanswered**: nothing in the map separates the rows.
- **Known false positive**: a reviewer checked the candidate against the text and found no contradiction.
- **Explained**: something in the map appears to separate them: the reader has their own row for the other case, a premise is replaced in that reading, a split reading limits one side, or both rows carry different conditions (the engine only sees that the condition texts differ; it does not check that they exclude each other).
- **Answered**: one side is rejected, reversed, hava_amina or deflected, or is blocked by a defeats_inference from the same reading, the anonymous Gemara, or a settled conclusion.
- Rules: `same_authority` (one authority, two cases), `inherited` (through a follower), `inference` (a follows_from or depends_on with a weak premise), `link_structure` (a link whose ends don't fit its type).
- The `contradicts` links are the Gemara's own contradictions. The engine never reads them; they are the answer key for the recall table.

## Recall on the Gemara's own contradictions

The engine ignores the `contradicts` links and rediscovers 11 of 11 (100%) of them.

| Known contradiction | Rows | Gemara's outcome | Found | How the engine reads it |
|---|---|---|---|---|
| `l_shimon_shab_vs_kutim` | `p_shimon_shab_written` / `p_shimon_kutim_stam` | answered | yes | answered: `p_shimon_shab_written` is reversed |
| `l_yose_kinim_vs_kutim` | `p_yose_kinim_stam` / `p_yose_kutim` | answered | yes | answered: `p_yose_kinim_stam` is hava_amina |
| `l_yose_bundle_vs_kutim` | `p_yose_bundle_written` / `p_yose_kutim` | answered | yes | answered: `p_yose_bundle_written` is reversed |
| `l_yose_coin_vs_kutim` | `p_yose_coin_written` / `p_yose_kutim` | answered | yes | answered: `p_yose_coin_written` is reversed |
| `l_hoshaya_barrel_vs_met` | `p_hoshaya_barrel` / `p_hoshaya_met` | answered | yes | explained: by the split reading `p_hoshaya_split` (split in `partners_barrel_animal`, per the Gemara, maskana): 'rejects bereira in Torah law, accepts it in rabbinic law' |
| `l_yochanan_ipuch_vs_brothers` | `p_yochanan_barrel_ipuch` / `p_yochanan_brothers` | teyuvta | yes | answered: `p_yochanan_barrel_ipuch` is rejected |
| `l_bh_dovecote_vs_met` | `p_bh_dovecote_stam` / `p_bh_met_plain` | answered | yes | answered: `p_bh_met_plain` is hava_amina |
| `l_nachman_water_vs_tithe` | `p_nachman_water_yesh` / `p_nachman_kalbon` | answered | yes | answered: `p_nachman_water_yesh` is hava_amina |
| `l_abba_vs_ayo` | `p_yehuda_animal_abba` / `p_yehuda_ayo_stam` | teyuvta | yes | answered: `p_yehuda_animal_abba` is rejected |
| `l_yehuda_gleanings_vs_kutim` | `p_yehuda_gleanings` / `p_yehuda_kutim_stam` | open | yes | unanswered: no condition, status or variant row separates the cases |
| `l_yochanan_tsnuim_vs_brothers` | `p_yochanan_tsnuim` / `p_yochanan_brothers` | answered | yes | answered: `p_yochanan_tsnuim` is rejected |

## New candidates

39 pairs that no `contradicts` link records: 9 unanswered, 1 known false positives, 10 explained, 19 answered.

### Unanswered (9)

Nothing in the map separates the two rows: a real kashya, a repeat of one, or a sign that the map is missing a row or a condition.

- **R. Shimon** (same_authority): `p_shimon_kutim_stam` (ein in `kutim_wine`, per the Gemara, contested) vs `p_shimon_kid_mesharshya` (yesh in `kiddushin_father_consents`, per Rav Mesharshya, contested). Only `p_shimon_kid_mesharshya` is scoped ('only where the outcome hangs on someone else'); the other row is unqualified. Same shape as the known `l_shimon_shab_vs_kutim`. Refs: Eruvin 37b:12; Gittin 25b:4; Gittin 25b:5; Gittin 26a:1.
- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_sage_rav` (ein in `eruv_conditional_sage`, per Rav, contested) vs `p_yehuda_gleanings` (yesh in `poor_gleanings_hefker`, per the Gemara, contested). No condition, status or variant row separates the cases. Same shape as the known `l_yehuda_gleanings_vs_kutim`. Refs: Eruvin 36b:9; Eruvin 36b:10; Bava Kamma 69a:14; Bava Kamma 69a:17.
- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_ayo_stam` (ein in `eruv_conditional_sage`, per the Gemara, contested) vs `p_yehuda_die_mesharshya` (yesh in `get_if_i_die`, per Rav Mesharshya, contested). Only `p_yehuda_die_mesharshya` is scoped ('only where the outcome hangs on someone else or an outside event'); the other row is unqualified. Same shape as the known `l_abba_vs_ayo`. Refs: Yoma 56b:3; Yoma 56b:5; Beitzah 37b:19; Beitzah 38a:1; Chullin 14b:3; Chullin 14b:4; Gittin 25a:14; Gittin 25b:2; Gittin 25b:3.
- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_ayo_stam` (ein in `eruv_conditional_sage`, per the Gemara, contested) vs `p_yehuda_die_rava` (yesh in `get_if_i_die`, per Rava, contested). No condition, status or variant row separates the cases. Same shape as the known `l_abba_vs_ayo`. Refs: Yoma 56b:3; Yoma 56b:5; Beitzah 37b:19; Beitzah 38a:1; Chullin 14b:3; Chullin 14b:4; Gittin 25a:13; Gittin 26a:2.
- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_ayo_stam` (ein in `eruv_conditional_sage`, per the Gemara, contested) vs `p_yehuda_gleanings` (yesh in `poor_gleanings_hefker`, per the Gemara, contested). No condition, status or variant row separates the cases. Same shape as the known `l_abba_vs_ayo`. Refs: Yoma 56b:3; Yoma 56b:5; Beitzah 37b:19; Beitzah 38a:1; Chullin 14b:3; Chullin 14b:4; Bava Kamma 69a:14; Bava Kamma 69a:17.
- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_chests` (ein in `temple_chests`, per the Gemara, maskana) vs `p_yehuda_die_mesharshya` (yesh in `get_if_i_die`, per Rav Mesharshya, contested). Only `p_yehuda_die_mesharshya` is scoped ('only where the outcome hangs on someone else or an outside event'); the other row is unqualified. Same shape as the known `l_abba_vs_ayo`. Refs: Yoma 55b:5; Gittin 25a:14; Gittin 25b:2; Gittin 25b:3.
- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_chests` (ein in `temple_chests`, per the Gemara, maskana) vs `p_yehuda_die_rava` (yesh in `get_if_i_die`, per Rava, contested). No condition, status or variant row separates the cases. Same shape as the known `l_abba_vs_ayo`. Refs: Yoma 55b:5; Gittin 25a:13; Gittin 26a:2.
- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_chests` (ein in `temple_chests`, per the Gemara, maskana) vs `p_yehuda_gleanings` (yesh in `poor_gleanings_hefker`, per the Gemara, contested). No condition, status or variant row separates the cases. Same shape as the known `l_yehuda_gleanings_vs_kutim`. Refs: Yoma 55b:5; Bava Kamma 69a:14; Bava Kamma 69a:17.
- **R. Yehuda (bar Ilai)** (inference): `p_yehuda_sage_rav` (ein in `eruv_conditional_sage`, per Rav, contested) vs `p_yehuda_kutim_stam` (ein in `kutim_wine`, per the Gemara, contested). Link `l_rav_from_kutim`. Premise `p_yehuda_kutim_stam` and `p_yehuda_kutim_wineskin` (not_this_principle in `kutim_wine`, per the Gemara, contested) block each other, so the inference rests on a contested premise. Refs: Eruvin 36b:9; Eruvin 36b:10; Sukkah 24a:5; Sukkah 24a:7; Eruvin 36b:13; Bava Kamma 69a:17; Yoma 56b:2; Chullin 14b:1.

### Known false positives (1)

A reviewer checked these against the text. Each gives the reason, and the field the map would need for the engine to see it.

- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_kutim_mesharshya` (ein in `kutim_wine`, per Rav Mesharshya, contested) vs `p_yehuda_gleanings` (yesh in `poor_gleanings_hefker`, per the Gemara, contested). Rav Mesharshya limits R. Yehuda's rejection to a case that hangs on his own later choice (תולה בדעת עצמו, Gittin 25a:14-15). What the poor will glean hangs on others (תולה בדעת אחרים, Bava Kamma 69a:14), where Rav Mesharshya has R. Yehuda accept bereira, so the two rows agree. Field that would resolve it: a case feature such as `trigger: own_choice | others | event`, with conditions written against it. Same shape as the known `l_yehuda_gleanings_vs_kutim`. Refs: Gittin 25a:14; Gittin 25a:15; Bava Kamma 69a:14; Bava Kamma 69a:17.

### Explained (10)

Something in the map appears to separate the two rows.

- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_kutim_stam` (ein in `kutim_wine`, per the Gemara, contested) vs `p_yehuda_sage_ulla` (yesh in `eruv_conditional_sage`, per Ulla, contested). In the reading of `p_yehuda_sage_ulla`, `kutim_wine` is `p_yehuda_kutim_ulla` (yesh in `kutim_wine`, per Ulla, contested). Same shape as the known `l_yehuda_gleanings_vs_kutim`. Refs: Sukkah 24a:5; Sukkah 24a:7; Eruvin 36b:13; Bava Kamma 69a:17; Eruvin 36b:4; Eruvin 37a:2; Eruvin 37a:3.
- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_kutim_stam` (ein in `kutim_wine`, per the Gemara, contested) vs `p_yehuda_die_mesharshya` (yesh in `get_if_i_die`, per Rav Mesharshya, contested). In the reading of `p_yehuda_die_mesharshya`, `kutim_wine` is `p_yehuda_kutim_mesharshya` (ein in `kutim_wine`, per Rav Mesharshya, contested). Same shape as the known `l_yehuda_gleanings_vs_kutim`. Refs: Sukkah 24a:5; Sukkah 24a:7; Eruvin 36b:13; Bava Kamma 69a:17; Gittin 25a:14; Gittin 25b:2; Gittin 25b:3; Gittin 25a:15.
- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_kutim_stam` (ein in `kutim_wine`, per the Gemara, contested) vs `p_yehuda_die_rava` (yesh in `get_if_i_die`, per Rava, contested). In the reading of `p_yehuda_die_rava`, `kutim_wine` is `p_yehuda_kutim_rava` (not_this_principle in `kutim_wine`, per Rava, contested). Same shape as the known `l_yehuda_gleanings_vs_kutim`. Refs: Sukkah 24a:5; Sukkah 24a:7; Eruvin 36b:13; Bava Kamma 69a:17; Gittin 25a:13; Gittin 26a:2; Gittin 26a:3.
- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_kutim_mesharshya` (ein in `kutim_wine`, per Rav Mesharshya, contested) vs `p_yehuda_die_mesharshya` (yesh in `get_if_i_die`, per Rav Mesharshya, contested). By condition: 'only where the outcome depends on his own later choice' vs 'only where the outcome hangs on someone else or an outside event' (not checked for overlap). Refs: Gittin 25a:14; Gittin 25a:15; Gittin 25b:2; Gittin 25b:3.
- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_kutim_ulla` (yesh in `kutim_wine`, per Ulla, contested) vs `p_yehuda_ayo_stam` (ein in `eruv_conditional_sage`, per the Gemara, contested). In the reading of `p_yehuda_kutim_ulla`, `eruv_conditional_sage` is `p_yehuda_sage_ulla` (yesh in `eruv_conditional_sage`, per Ulla, contested). Same shape as the known `l_abba_vs_ayo`. Refs: Eruvin 37a:2; Eruvin 37a:3; Yoma 56b:3; Yoma 56b:5; Beitzah 37b:19; Beitzah 38a:1; Chullin 14b:3; Chullin 14b:4; Eruvin 36b:4.
- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_kutim_ulla` (yesh in `kutim_wine`, per Ulla, contested) vs `p_yehuda_chests` (ein in `temple_chests`, per the Gemara, maskana). `p_yehuda_chests` rests on `p_yehuda_ayo_stam`, which the reading of `p_yehuda_kutim_ulla` replaces with `p_yehuda_sage_ulla` (yesh in `eruv_conditional_sage`, per Ulla, contested). Same shape as the known `l_abba_vs_ayo`. Refs: Eruvin 37a:2; Eruvin 37a:3; Yoma 55b:5; Yoma 56b:3; Yoma 56b:5; Beitzah 37b:19; Beitzah 38a:1; Chullin 14b:3; Chullin 14b:4; Eruvin 36b:4.
- **R. Shimon** (same_authority): `p_shimon_kutim_stam` (ein in `kutim_wine`, per the Gemara, contested) vs `p_shimon_shab_rava` (yesh in `eruv_all_shabbatot`, per Rava, contested). In the reading of `p_shimon_shab_rava`, `kutim_wine` is `p_shimon_kutim_rava` (not_this_principle in `kutim_wine`, per Rava, contested). Same shape as the known `l_shimon_shab_vs_kutim`. Refs: Eruvin 37b:12; Eruvin 37b:11; Eruvin 37b:15; Eruvin 37b:18; Eruvin 37b:19.
- **R. Shimon** (same_authority): `p_shimon_kutim_stam` (ein in `kutim_wine`, per the Gemara, contested) vs `p_shimon_kid_rava` (yesh in `kiddushin_father_consents`, per Rava, contested). In the reading of `p_shimon_kid_rava`, `kutim_wine` is `p_shimon_kutim_rava` (not_this_principle in `kutim_wine`, per Rava, contested). Same shape as the known `l_shimon_shab_vs_kutim`. Refs: Eruvin 37b:12; Gittin 26a:2; Eruvin 37b:15; Eruvin 37b:18; Eruvin 37b:19.
- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_sage_ulla` (yesh in `eruv_conditional_sage`, per Ulla, contested) vs `p_yehuda_chests` (ein in `temple_chests`, per the Gemara, maskana). `p_yehuda_chests` rests on `p_yehuda_ayo_stam`, which the reading of `p_yehuda_sage_ulla` replaces with that row itself. Same shape as the known `l_abba_vs_ayo`. Refs: Eruvin 36b:4; Eruvin 37a:2; Yoma 55b:5; Yoma 56b:3; Yoma 56b:5; Beitzah 37b:19; Beitzah 38a:1; Chullin 14b:3; Chullin 14b:4.
- **Beit Hillel** (same_authority): `p_bh_met_rava` (yesh in `met_bebayit`, per Rava, contested) vs `p_bh_dovecote_stam` (ein in `dovecote_yt`, per the Gemara, contested). In the reading of `p_bh_met_rava`, `dovecote_yt` is `p_bh_dovecote_rava` (not_this_principle in `dovecote_yt`, per Rava, contested). Same shape as the known `l_bh_dovecote_vs_met`. Refs: Beitzah 10a:18; Beitzah 10a:13; Beitzah 10a:14.

### Answered (19)

One side is dropped in the map, or blocked by a defeats_inference that binds the other side.

- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_kutim_stam` (ein in `kutim_wine`, per the Gemara, contested) vs `p_yehuda_animal_abba` (yesh in `animal_slaughtered_yt`, per R. Abba, rejected). `p_yehuda_animal_abba` is rejected. Same shape as the known `l_abba_vs_ayo`. Refs: Sukkah 24a:5; Sukkah 24a:7; Eruvin 36b:13; Bava Kamma 69a:17; Chullin 14a:5; Chullin 14a:6.
- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_kutim_ulla` (yesh in `kutim_wine`, per Ulla, contested) vs `p_yehuda_gleanings_ipuch` (ein in `poor_gleanings_hefker`, per the Gemara, hava_amina). `p_yehuda_gleanings_ipuch` is hava_amina. Refs: Eruvin 37a:2; Eruvin 37a:3; Bava Kamma 69a:16; Bava Kamma 69a:17.
- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_sage_ulla` (yesh in `eruv_conditional_sage`, per Ulla, contested) vs `p_yehuda_gleanings_ipuch` (ein in `poor_gleanings_hefker`, per the Gemara, hava_amina). `p_yehuda_gleanings_ipuch` is hava_amina. Refs: Eruvin 36b:4; Eruvin 37a:2; Bava Kamma 69a:16; Bava Kamma 69a:17.
- **R. Yochanan** (same_authority): `p_yochanan_ayo` (ein in `eruv_conditional_sage`, per the Gemara, maskana) vs `p_yochanan_barrel_ipuch` (yesh in `partners_barrel_animal`, per the Gemara, rejected). `p_yochanan_barrel_ipuch` is rejected. Same shape as the known `l_yochanan_ipuch_vs_brothers`. Refs: Beitzah 38a:2; Eruvin 36b:11; Beitzah 37b:15.
- **R. Yochanan** (same_authority): `p_yochanan_ayo` (ein in `eruv_conditional_sage`, per the Gemara, maskana) vs `p_yochanan_tsnuim` (yesh in `tsnuim_redemption`, per the Gemara, rejected). `p_yochanan_tsnuim` is rejected. Same shape as the known `l_yochanan_tsnuim_vs_brothers`. Refs: Beitzah 38a:2; Eruvin 36b:11; Bava Kamma 69b:4.
- **R. Yose** (same_authority): `p_yose_kinim_stam` (yesh in `kinim_two_women`, per the Gemara, hava_amina) vs `p_yose_bundle_ipuch` (ein in `amhaaretz_bundle`, per the Gemara, maskana). `p_yose_kinim_stam` is hava_amina. Same shape as the known `l_yose_kinim_vs_kutim`. Refs: Eruvin 37a:4; Eruvin 37b:3.
- **R. Yose** (same_authority): `p_yose_kinim_stam` (yesh in `kinim_two_women`, per the Gemara, hava_amina) vs `p_yose_coin_ipuch` (ein in `maaser_coin`, per the Gemara, maskana). `p_yose_kinim_stam` is hava_amina. Same shape as the known `l_yose_kinim_vs_kutim`. Refs: Eruvin 37a:4; Eruvin 37b:5; Eruvin 37b:6.
- **R. Yose** (same_authority): `p_yose_bundle_written` (yesh in `amhaaretz_bundle`, per the Gemara, reversed) vs `p_yose_coin_ipuch` (ein in `maaser_coin`, per the Gemara, maskana). `p_yose_bundle_written` is reversed. Same shape as the known `l_yose_bundle_vs_kutim`. Refs: Eruvin 37b:2; Eruvin 37b:5; Eruvin 37b:6.
- **R. Yose** (same_authority): `p_yose_bundle_ipuch` (ein in `amhaaretz_bundle`, per the Gemara, maskana) vs `p_yose_coin_written` (yesh in `maaser_coin`, per the Gemara, reversed). `p_yose_coin_written` is reversed. Same shape as the known `l_yose_coin_vs_kutim`. Refs: Eruvin 37b:3; Eruvin 37b:4.
- **R. Yochanan** (same_authority): `p_yochanan_barrel` (ein in `partners_barrel_animal`, per own words, maskana) vs `p_yochanan_tsnuim` (yesh in `tsnuim_redemption`, per the Gemara, rejected). `p_yochanan_tsnuim` is rejected. Same shape as the known `l_yochanan_tsnuim_vs_brothers`. Refs: Beitzah 37b:11; Beitzah 37b:16; Beitzah 38a:2; Bava Kamma 69b:4.
- **R. Yochanan** (same_authority): `p_yochanan_barrel_ipuch` (yesh in `partners_barrel_animal`, per the Gemara, rejected) vs `p_yochanan_tithe` (ein in `brothers_kalbon_maaser`, per the Gemara, maskana). `p_yochanan_barrel_ipuch` is rejected. Same shape as the known `l_yochanan_ipuch_vs_brothers`. Refs: Beitzah 37b:15; Bekhorot 56b:21; Bekhorot 57a:1; Bekhorot 57a:4.
- **R. Yochanan** (same_authority): `p_yochanan_barrel_ipuch` (yesh in `partners_barrel_animal`, per the Gemara, rejected) vs `p_yochanan_get` (ein in `get_whichever_i_want`, per the Gemara, maskana). `p_yochanan_barrel_ipuch` is rejected. Same shape as the known `l_yochanan_ipuch_vs_brothers`. Refs: Beitzah 37b:15; Gittin 25a:3; Gittin 25a:5.
- **Rav Nachman** (same_authority): `p_nachman_brothers` (ein in `brothers_divided`, per own words, maskana) vs `p_nachman_water_yesh` (yesh in `water_drawn_for_other`, per the Gemara, hava_amina). `p_nachman_water_yesh` is hava_amina. Same shape as the known `l_nachman_water_vs_tithe`. Refs: Kiddushin 42b:2; Beitzah 39a:14; Beitzah 39a:15; Beitzah 39b:5.
- **R. Yochanan** (same_authority): `p_yochanan_tithe` (ein in `brothers_kalbon_maaser`, per the Gemara, maskana) vs `p_yochanan_tsnuim` (yesh in `tsnuim_redemption`, per the Gemara, rejected). `p_yochanan_tsnuim` is rejected. Same shape as the known `l_yochanan_tsnuim_vs_brothers`. Refs: Bekhorot 56b:21; Bekhorot 57a:1; Bekhorot 57a:4; Bava Kamma 69b:4.
- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_chests` (ein in `temple_chests`, per the Gemara, maskana) vs `p_yehuda_animal_abba` (yesh in `animal_slaughtered_yt`, per R. Abba, rejected). `p_yehuda_animal_abba` is rejected. Same shape as the known `l_abba_vs_ayo`. Refs: Yoma 55b:5; Chullin 14a:5; Chullin 14a:6.
- **R. Yochanan** (same_authority): `p_yochanan_get` (ein in `get_whichever_i_want`, per the Gemara, maskana) vs `p_yochanan_tsnuim` (yesh in `tsnuim_redemption`, per the Gemara, rejected). `p_yochanan_tsnuim` is rejected. Same shape as the known `l_yochanan_tsnuim_vs_brothers`. Refs: Gittin 25a:3; Gittin 25a:5; Bava Kamma 69b:4.
- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_die_mesharshya` (yesh in `get_if_i_die`, per Rav Mesharshya, contested) vs `p_yehuda_gleanings_ipuch` (ein in `poor_gleanings_hefker`, per the Gemara, hava_amina). `p_yehuda_gleanings_ipuch` is hava_amina. Refs: Gittin 25a:14; Gittin 25b:2; Gittin 25b:3; Bava Kamma 69a:16; Bava Kamma 69a:17.
- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_die_rava` (yesh in `get_if_i_die`, per Rava, contested) vs `p_yehuda_gleanings_ipuch` (ein in `poor_gleanings_hefker`, per the Gemara, hava_amina). `p_yehuda_gleanings_ipuch` is hava_amina. Refs: Gittin 25a:13; Gittin 26a:2; Bava Kamma 69a:16; Bava Kamma 69a:17.
- **R. Yehuda (bar Ilai)** (same_authority): `p_yehuda_animal_abba` (yesh in `animal_slaughtered_yt`, per R. Abba, rejected) vs `p_yehuda_gleanings_ipuch` (ein in `poor_gleanings_hefker`, per the Gemara, hava_amina). `p_yehuda_animal_abba` is rejected. Same shape as the known `l_abba_vs_ayo`. Refs: Chullin 14a:5; Chullin 14a:6; Bava Kamma 69a:16; Bava Kamma 69a:17.

## Across principles

Stances are not compared across principles. These are pointers for a reader.

- R. Meir has positions in `bereira` (yesh), `davar_shelo_ba` (ein, not_this_principle, safek, yesh).
- R. Yochanan has positions in `bereira` (ein, yesh), `davar_shelo_ba` (ein, not_this_principle).
- Rav has positions in `bereira` (yesh), `davar_shelo_ba` (yesh).
- Shmuel has positions in `bereira` (ein), `davar_shelo_ba` (ein, split, yesh).
- Rav Nachman has positions in `bereira` (ein, not_this_principle, yesh), `davar_shelo_ba` (ein, split).
- Rav Sheshet has positions in `bereira` (not_this_principle), `davar_shelo_ba` (yesh).
- Rebbi has positions in `bereira` (ein, not_this_principle), `davar_shelo_ba` (yesh).
- R. Eliezer ben Yaakov has positions in `bereira` (yesh), `davar_shelo_ba` (yesh).
- Rav Huna has positions in `bereira` (yesh), `davar_shelo_ba` (ein, yesh).
- depends_on `x_yochanan_kinyan_peirot` (R. Yochanan on `kinyan_peirot`): not mapped yet, so not checked.
