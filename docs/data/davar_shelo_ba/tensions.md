# Tensions in אדם מקנה דבר שלא בא לעולם (`davar_shelo_ba`)

These are machine-generated candidates, not findings. `tools/find_tensions.py` looks for places where one authority seems to hold opposite views in two cases (accepting the principle, `yesh`, in one and rejecting it, `ein`, in the other), the way the Gemara asks a kashya, and for inferences that lean on a weak premise. It sees only what the map records: stances, who reports them, branches, statuses, conditions and links. It does not read the Gemara, so every candidate needs a reader to check it against the sugya. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- Each row is shown as `id` (stance in `case`, per whose reading, status). An id with `<=` is derived: the first row's authority, committed to the second row's stance because that authority follows it.
- **Unanswered**: nothing in the map separates the rows.
- **Known false positive**: a reviewer checked the candidate against the text and found no contradiction.
- **Explained**: something in the map appears to separate them: the reader has their own row for the other case, a premise is replaced in that reading, a split reading limits one side, a row's condition is written against a case feature (such as `law_level` or `hangs_on`) and the other row's case falls outside it, or both rows carry different plain-text conditions (there the engine only sees that the texts differ; it does not check that they exclude each other).
- **Answered**: one side is rejected, reversed, hava_amina or deflected, or is blocked by a defeats_inference from the same reading, the anonymous Gemara, or a settled conclusion.
- Rules: `same_authority` (one authority, two cases), `inherited` (through a follower), `inference` (a follows_from or depends_on with a weak premise), `link_structure` (a link whose ends don't fit its type).
- The `contradicts` links are the known contradictions: the Gemara's own, and those a commentator such as Tosafot raises (`raised_by`). The engine never reads them; they are the answer key for the recall tables, one per raiser.

## Recall on the Gemara's own contradictions

The engine ignores the `contradicts` links and rediscovers 1 of 1 (100%) of the contradictions the Gemara raises.

| Known contradiction | Rows | Outcome | Found | How the engine reads it |
|---|---|---|---|---|
| `l_shmuel_surplus_konam` | `p_shmuel_surplus` / `p_shmuel_konam` | answered | yes | answered: `p_shmuel_konam` is hava_amina |

## Recall on Ran (R. Nissim of Gerona)'s contradictions

The engine ignores the `contradicts` links and rediscovers 0 of 1 (0%) of the contradictions Ran (R. Nissim of Gerona) raises.

| Known contradiction | Rows | Outcome | Found | How the engine reads it |
|---|---|---|---|---|
| `l_p_rambam_konam_neder_contradicts_p_rambam_surplus` | `p_rambam_konam_neder` / `p_rambam_surplus` | answered | no |  |

## Recall on Rema (R. Moshe Isserles)'s contradictions

The engine ignores the `contradicts` links and rediscovers 0 of 1 (0%) of the contradictions Rema (R. Moshe Isserles) raises.

| Known contradiction | Rows | Outcome | Found | How the engine reads it |
|---|---|---|---|---|
| `l_p_sa_hekdesh_price_contradicts_p_sa_hekdesh_price_land` | `p_sa_hekdesh_price` / `p_sa_hekdesh_price_land` | answered | no |  |

## New candidates

26 pairs that no `contradicts` link records: 8 unanswered, 0 known false positives, 18 explained, 0 answered.

### Unanswered (8)

Nothing in the map separates the two rows: a real kashya, a repeat of one, or a sign that the map is missing a row or a condition.

- **R. Meir** (same_authority): `p_meir_conv_stam` (yesh in `kiddushin_after_conversion`, per the Gemara, maskana) vs `p_meir_keifel_rbc` (ein in `deposit_double_payment`, per Rami bar Chama, maskana). Only `p_meir_keifel_rbc` is scoped ('here, because a theft, a found thief and a payment are not bound to come; dates are'); the other row is unqualified. Refs: Bava Metzia 16b:4; Bava Metzia 16b:7; Ketubot 58b:11; Ketubot 58b:12; Bava Metzia 33b:13; Bava Metzia 34a:1.
- **R. Meir** (same_authority): `p_meir_surplus_stam` (yesh in `wife_surplus`, per the Gemara, contested) vs `p_meir_keifel_rbc` (ein in `deposit_double_payment`, per Rami bar Chama, maskana). Only `p_meir_keifel_rbc` is scoped ('here, because a theft, a found thief and a payment are not bound to come; dates are'); the other row is unqualified. Refs: Ketubot 58b:9; Nedarim 85b:1; Bava Metzia 33b:13; Bava Metzia 34a:1.
- **Shmuel** (same_authority): `p_shmuel_surplus` (ein in `wife_surplus`, per the Gemara, maskana) vs `p_shmuel_fetus` (yesh in `recipient_not_born`, per own words, contested). No condition, status or variant row separates the cases. Same shape as the known `l_shmuel_surplus_konam`. Refs: Ketubot 59a:6; Nedarim 85b:1; Bava Batra 142b:7.
- **Rav Huna** (same_authority): `p_huna_palm_nby` (yesh in `palm_fruits_sale`, per Rav Nachman bar Yitzchak, contested) vs `p_huna_fetus` (ein in `recipient_not_born`, per own words, contested). No condition, status or variant row separates the cases. Refs: Yevamot 93a:4; Yevamot 93a:5; Bava Batra 141b:3; Bava Batra 142a:1; Bava Batra 142a:2.
- **Rav Huna** (inherited): `p_huna_fetus` (ein in `recipient_not_born`, per own words, contested) vs `p_huna_palm_nby<=p_rav_field_nby` (yesh in `field_when_i_buy`, per Rav Nachman bar Yitzchak, contested). No condition, status or variant row separates the cases. Refs: Bava Batra 141b:3; Bava Batra 142a:1; Bava Batra 142a:2; Yevamot 93a:4; Yevamot 93a:7.
- **R. Meir** (same_authority): `p_meir_keifel_rbc` (ein in `deposit_double_payment`, per Rami bar Chama, maskana) vs `p_meir_daikni` (yesh in `daikni_lien`, per the Gemara, maskana). Only `p_meir_keifel_rbc` is scoped ('here, because a theft, a found thief and a payment are not bound to come; dates are'); the other row is unqualified. Refs: Bava Metzia 33b:13; Bava Metzia 34a:1; Bava Batra 157a:6; Bava Batra 157b:1; Bava Batra 157b:4; Bava Batra 157b:7.
- **R. Meir** (same_authority): `p_meir_keifel_rbc` (ein in `deposit_double_payment`, per Rami bar Chama, maskana) vs `p_meir_yakir` (yesh in `firstborn_yakir`, per the Gemara, maskana). Only `p_meir_keifel_rbc` is scoped ('here, because a theft, a found thief and a payment are not bound to come; dates are'); the other row is unqualified. Refs: Bava Metzia 33b:13; Bava Metzia 34a:1; Bava Batra 127b:10; Bava Batra 127b:11; Kiddushin 78b:13.
- **Rema (R. Moshe Isserles) / Shulchan Arukh (R. Yosef Karo)** (link_structure): `p_rema_konam` (ein in `konam_hands`, per Taz (Turei Zahav, R. David HaLevi Segal), maskana) vs `p_sa_konam` (split in `konam_hands`, per Beit Yosef (R. Yosef Karo), maskana). Link `l_rema_sa_konam`. Opposes across different readers: the dispute may come from mixing readings. Refs: Shulchan Arukh, Yoreh De'ah 234:71; Turei Zahav on Shulchan Arukh, Yoreh De'ah 234:64; Beit Yosef, Yoreh De'ah 234:95:1.

### Known false positives (0)

A reviewer checked these against the text. Each gives the reason, and the field the map would need for the engine to see it.

None.

### Explained (18)

Something in the map appears to separate the two rows.

- **R. Meir** (same_authority): `p_meir_conv_abaye` (yesh in `kiddushin_after_conversion`, per Abaye, maskana) vs `p_meir_unborn_stam` (ein in `recipient_not_born`, per the Gemara, maskana). By case feature `recipient`: `p_meir_unborn_stam` holds only where it is not_in_world, and `kiddushin_after_conversion` is in_world. Refs: Kiddushin 62b:11; Kiddushin 63a:2; Bava Batra 141b:5; Bava Batra 141b:6.
- **R. Meir** (same_authority): `p_meir_conv_nby` (yesh in `kiddushin_after_conversion`, per Rav Nachman bar Yitzchak, maskana) vs `p_meir_unborn_stam` (ein in `recipient_not_born`, per the Gemara, maskana). By case feature `recipient`: `p_meir_unborn_stam` holds only where it is not_in_world, and `kiddushin_after_conversion` is in_world. Refs: Yevamot 93a:4; Yevamot 93b:4; Bava Batra 141b:5; Bava Batra 141b:6.
- **R. Meir** (same_authority): `p_meir_conv_stam` (yesh in `kiddushin_after_conversion`, per the Gemara, maskana) vs `p_meir_unborn_stam` (ein in `recipient_not_born`, per the Gemara, maskana). By case feature `recipient`: `p_meir_unborn_stam` holds only where it is not_in_world, and `kiddushin_after_conversion` is in_world. Refs: Bava Metzia 16b:4; Bava Metzia 16b:7; Ketubot 58b:11; Ketubot 58b:12; Bava Batra 141b:5; Bava Batra 141b:6.
- **R. Meir** (same_authority): `p_meir_conv_stam` (yesh in `kiddushin_after_conversion`, per the Gemara, maskana) vs `p_meir_unborn_ashi` (ein in `recipient_not_born`, per Rav Ashi, maskana). By case feature `recipient`: `p_meir_unborn_ashi` holds only where it is not_in_world, and `kiddushin_after_conversion` is in_world. Refs: Bava Metzia 16b:4; Bava Metzia 16b:7; Ketubot 58b:11; Ketubot 58b:12; Gittin 13b:10; Gittin 13b:11.
- **R. Meir** (same_authority): `p_meir_conv_stam` (yesh in `kiddushin_after_conversion`, per the Gemara, maskana) vs `p_meir_unborn_papa` (ein in `recipient_not_born`, per Rav Papa, maskana). By case feature `recipient`: `p_meir_unborn_papa` holds only where it is not_in_world, and `kiddushin_after_conversion` is in_world. Refs: Bava Metzia 16b:4; Bava Metzia 16b:7; Ketubot 58b:11; Ketubot 58b:12; Bava Batra 131a:7; Bava Batra 131a:8.
- **R. Meir** (same_authority): `p_meir_surplus_stam` (yesh in `wife_surplus`, per the Gemara, contested) vs `p_meir_unborn_stam` (ein in `recipient_not_born`, per the Gemara, maskana). By case feature `recipient`: `p_meir_unborn_stam` holds only where it is not_in_world, and `wife_surplus` is in_world. Refs: Ketubot 58b:9; Nedarim 85b:1; Bava Batra 141b:5; Bava Batra 141b:6.
- **R. Meir** (same_authority): `p_meir_surplus_stam` (yesh in `wife_surplus`, per the Gemara, contested) vs `p_meir_unborn_ashi` (ein in `recipient_not_born`, per Rav Ashi, maskana). By case feature `recipient`: `p_meir_unborn_ashi` holds only where it is not_in_world, and `wife_surplus` is in_world. Refs: Ketubot 58b:9; Nedarim 85b:1; Gittin 13b:10; Gittin 13b:11.
- **R. Meir** (same_authority): `p_meir_surplus_stam` (yesh in `wife_surplus`, per the Gemara, contested) vs `p_meir_unborn_papa` (ein in `recipient_not_born`, per Rav Papa, maskana). By case feature `recipient`: `p_meir_unborn_papa` holds only where it is not_in_world, and `wife_surplus` is in_world. Refs: Ketubot 58b:9; Nedarim 85b:1; Bava Batra 131a:7; Bava Batra 131a:8.
- **R. Meir** (same_authority): `p_meir_unborn_stam` (ein in `recipient_not_born`, per the Gemara, maskana) vs `p_meir_daikni` (yesh in `daikni_lien`, per the Gemara, maskana). By case feature `recipient`: `p_meir_unborn_stam` holds only where it is not_in_world, and `daikni_lien` is in_world. Refs: Bava Batra 141b:5; Bava Batra 141b:6; Bava Batra 157a:6; Bava Batra 157b:1; Bava Batra 157b:4; Bava Batra 157b:7.
- **R. Meir** (same_authority): `p_meir_unborn_stam` (ein in `recipient_not_born`, per the Gemara, maskana) vs `p_meir_hekdesh_rav` (yesh in `hekdesh_future_price`, per Rav, maskana). By case feature `recipient`: `p_meir_unborn_stam` holds only where it is not_in_world, and `hekdesh_future_price` is in_world. Refs: Bava Batra 141b:5; Bava Batra 141b:6; Arakhin 20b:8; Arakhin 21a:4.
- **R. Meir** (same_authority): `p_meir_unborn_stam` (ein in `recipient_not_born`, per the Gemara, maskana) vs `p_meir_hekdesh_abaye` (yesh in `hekdesh_future_price`, per Abaye, maskana). By case feature `recipient`: `p_meir_unborn_stam` holds only where it is not_in_world, and `hekdesh_future_price` is in_world. Refs: Bava Batra 141b:5; Bava Batra 141b:6; Arakhin 20b:9; Arakhin 21a:4.
- **R. Meir** (same_authority): `p_meir_unborn_stam` (ein in `recipient_not_born`, per the Gemara, maskana) vs `p_meir_hekdesh_chisda` (yesh in `hekdesh_future_price`, per Rav Chisda, maskana). By case feature `recipient`: `p_meir_unborn_stam` holds only where it is not_in_world, and `hekdesh_future_price` is in_world. Refs: Bava Batra 141b:5; Bava Batra 141b:6; Arakhin 20b:9; Arakhin 21a:4.
- **R. Meir** (same_authority): `p_meir_unborn_stam` (ein in `recipient_not_born`, per the Gemara, maskana) vs `p_meir_yakir` (yesh in `firstborn_yakir`, per the Gemara, maskana). By case feature `recipient`: `p_meir_unborn_stam` holds only where it is not_in_world, and `firstborn_yakir` is in_world. Refs: Bava Batra 141b:5; Bava Batra 141b:6; Bava Batra 127b:10; Bava Batra 127b:11; Kiddushin 78b:13.
- **R. Meir** (inherited): `p_meir_unborn_stam` (ein in `recipient_not_born`, per the Gemara, maskana) vs `p_meir_conv_nby<=p_reby_terumah_nby` (yesh in `terumah_attached_bed`, per Rav Nachman bar Yitzchak, maskana). By case feature `recipient`: `p_meir_unborn_stam` holds only where it is not_in_world, and `terumah_attached_bed` is none. Refs: Bava Batra 141b:5; Bava Batra 141b:6; Yevamot 93a:4; Yevamot 93b:5.
- **R. Meir** (same_authority): `p_meir_unborn_ashi` (ein in `recipient_not_born`, per Rav Ashi, maskana) vs `p_meir_daikni` (yesh in `daikni_lien`, per the Gemara, maskana). By case feature `recipient`: `p_meir_unborn_ashi` holds only where it is not_in_world, and `daikni_lien` is in_world. Refs: Gittin 13b:10; Gittin 13b:11; Bava Batra 157a:6; Bava Batra 157b:1; Bava Batra 157b:4; Bava Batra 157b:7.
- **R. Meir** (same_authority): `p_meir_unborn_ashi` (ein in `recipient_not_born`, per Rav Ashi, maskana) vs `p_meir_yakir` (yesh in `firstborn_yakir`, per the Gemara, maskana). By case feature `recipient`: `p_meir_unborn_ashi` holds only where it is not_in_world, and `firstborn_yakir` is in_world. Refs: Gittin 13b:10; Gittin 13b:11; Bava Batra 127b:10; Bava Batra 127b:11; Kiddushin 78b:13.
- **R. Meir** (same_authority): `p_meir_unborn_papa` (ein in `recipient_not_born`, per Rav Papa, maskana) vs `p_meir_daikni` (yesh in `daikni_lien`, per the Gemara, maskana). By case feature `recipient`: `p_meir_unborn_papa` holds only where it is not_in_world, and `daikni_lien` is in_world. Refs: Bava Batra 131a:7; Bava Batra 131a:8; Bava Batra 157a:6; Bava Batra 157b:1; Bava Batra 157b:4; Bava Batra 157b:7.
- **R. Meir** (same_authority): `p_meir_unborn_papa` (ein in `recipient_not_born`, per Rav Papa, maskana) vs `p_meir_yakir` (yesh in `firstborn_yakir`, per the Gemara, maskana). By case feature `recipient`: `p_meir_unborn_papa` holds only where it is not_in_world, and `firstborn_yakir` is in_world. Refs: Bava Batra 131a:7; Bava Batra 131a:8; Bava Batra 127b:10; Bava Batra 127b:11; Kiddushin 78b:13.

### Answered (0)

One side is dropped in the map, or blocked by a defeats_inference that binds the other side.

None.

## Across principles

Stances are not compared across principles. These are pointers for a reader.

- R. Meir has positions in `bereira` (safek, yesh), `davar_shelo_ba` (ein, not_this_principle, safek, yesh), `kinyan_peirot` (yesh).
- R. Yochanan has positions in `bereira` (ein, yesh), `davar_shelo_ba` (ein, not_this_principle), `kinyan_peirot` (yesh).
- Rambam (Mishneh Torah) has positions in `bereira` (ein, not_this_principle, safek, split, yesh), `davar_shelo_ba` (ein, not_this_principle, safek, split), `kinyan_peirot` (ein, not_this_principle).
- Shulchan Arukh (R. Yosef Karo) has positions in `bereira` (ein, not_this_principle, safek, split, yesh), `davar_shelo_ba` (ein, not_this_principle, split), `kinyan_peirot` (ein, not_this_principle).
- Rav has positions in `bereira` (yesh), `davar_shelo_ba` (yesh).
- Shmuel has positions in `bereira` (ein, yesh), `davar_shelo_ba` (ein, split, yesh), `kinyan_peirot` (not_this_principle, yesh).
- Rav Nachman has positions in `bereira` (ein, not_this_principle, yesh), `davar_shelo_ba` (ein, split).
- Rav Sheshet has positions in `bereira` (not_this_principle), `davar_shelo_ba` (yesh).
- Rebbi has positions in `bereira` (ein, not_this_principle), `davar_shelo_ba` (yesh), `kinyan_peirot` (ein).
- R. Eliezer ben Yaakov has positions in `bereira` (yesh), `davar_shelo_ba` (yesh).
- Rav Huna has positions in `bereira` (not_this_principle, yesh), `davar_shelo_ba` (ein, yesh).
- depends_on `x_meir_devarav` (R. Meir on `ein_adam_motzi_devarav_levatala`): not mapped yet, so not checked.
- depends_on `x_yochanan_bidi` (R. Yochanan on `kol_shebeyado`): not mapped yet, so not checked.
- depends_on `x_yosef_konam_chaveiro` (Rav Yosef on `konamot`): not mapped yet, so not checked.
- depends_on `x_rava_mafkia` (Rava on `hekdesh_mafkia_shibud`): not mapped yet, so not checked.
