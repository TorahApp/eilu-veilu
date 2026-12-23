# Logic check for שינוי קונה (`shinui_koneh`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `field`, where the question is asked (theft: a stolen or robbed thing (גזילה, גניבה); altar: a harlot's hire, for the altar (אתנן); gifts: gifts to the poor or the priest (פאה, ראשית הגז); worker: a craftsman or agent who departed from his orders (כל המשנה); mitzvah: a stolen thing used for a commandment or a blessing), `change`, what kind of change (act: he worked on it (שינוי מעשה); name: only its name changed (שינוי השם); itself: it changed of itself (ממילא)), `returns`, can it go back to what it was (stays: it cannot go back (לא הדר); returns: it can go back (שינוי החוזר לברייתו)), `name`, does its name change (changed: it is called by a new name; same: it keeps its name (שמו עליו)), `law`, by what law (torah: by Torah law (דבר תורה); enactment: by rabbinic law or the enactment for penitents (דרבנן, תקנת השבים)).
Rows the text only raises (certainty: possible), left out of every reading: `p_rava_temurah`, `p_bsh_hire_rava`, `p_reby_rava`, `p_rsbe_rava_beyond`, `p_meir_aged_deflect`, `p_yishmael_rava`, `p_meir_ewe_stands`, `p_rambam_tzitzit`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

None.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_huna_wine_coin`** (Anonymous Mishna, Bava Kamma 96b; raised by Rav Chisda; outcome answered): `p_mishna_wine` (yesh in `spoiled_goods`, per Rav Huna, maskana) [plain-text condition, not read: 'for fruit and wine, whose taste and smell changed'] vs `p_mishna_void_huna` (ein in `voided_goods`, per Rav Huna, contested) [plain-text condition, not read: 'for a coin voided by the kingdom, which has not itself changed']. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `voided_goods.change` = act (not recorded; other unrecorded values may also part them). Recorded answer: Their taste and smell changed; the coin did not change. Sources: Bava Kamma 97a:12; Bava Kamma 97a:13; Bava Kamma 96b:11; Bava Kamma 97a:10; Bava Kamma 96b:12.
- **`l_meiri_white_fleece`** (Meiri (R. Menachem HaMeiri); raised by Meiri (R. Menachem HaMeiri); outcome answered): `p_meiri_white` (yesh in `whitened_wool`, per own words, maskana) [where field is theft] vs `p_meiri_fleece` (ein in `whitened_fleece`, per own words, maskana) [where field is gifts]. The map records an answer. Features: recorded case values part the two ends on `field`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_meiri_white`, {field} does not fit. In the whole reading of `p_meiri_fleece`, {field} does not fit. Recorded answer: He holds that robbery and the first shearing are not measured alike. Sources: Meiri on Bava Kamma 93b:9.
- **`l_rambam_thread_rev`** (Rambam (Mishneh Torah); raised by Kesef Mishneh (R. Yosef Karo); outcome open): `p_rambam_thread` (yesh in `thread_garment`, per own words, maskana) vs `p_rambam_rev` (ein in `reversible`, per own words, maskana) [where returns is returns]. The map records it as left standing (teyuvta, open or teiku). Features: the recorded values do not part the ends. The smallest fill found that would: `reversible.name` = same, `thread_garment.name` = changed (not recorded; other unrecorded values may also part them). Recorded answer: The Kesef Mishneh and the Lechem Mishneh leave it as a wonder. The Meiri, who rules the same, says that a garment is a new thing and the thread's form is gone (93b:5). Sources: Kessef Mishneh on Mishneh Torah, Robbery and Lost Property 2:11:1; Mishneh Torah, Robbery and Lost Property 2:12; Mishneh Torah, Robbery and Lost Property 2:10.
- **`l_sa_white_fleece`** (Shulchan Arukh (R. Yosef Karo); raised by Shach (R. Shabtai HaKohen); outcome answered): `p_sa_white` (yesh in `whitened_wool`, per own words, maskana) vs `p_sa_fleece` (ein in `whitened_fleece`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'only whitened, which does nothing to the body of the wool']. The map records an answer. Features: recorded case values part the two ends on `field`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_sa_white`, {field} does not fit. In the whole reading of `p_sa_fleece`, {field} does not fit. Recorded answer: He takes 'או לבנו' as a copyist's error for 'ולבנו': beaten and then whitened. Sources: Siftei Kohen on Shulchan Arukh, Choshen Mishpat 360:3:1; Shulchan Arukh, Choshen Mishpat 360:6; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 333:3:1; Shulchan Arukh, Yoreh De'ah 333:3.
- **`l_shimon_white_dye`** (R. Shimon; raised by the Gemara; outcome answered): `p_shimon_white_abaye` (yesh in `whitened_wool`, per Abaye, contested) vs `p_shimon_dye_yehuda` (ein in `dyed_fleece`, per Abaye, contested). The map records an answer. Features: recorded case values part the two ends on `field`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_shimon_white_abaye`, {field} fits as recorded. In the whole reading of `p_shimon_dye_yehuda`, {field} fits as recorded. Recorded answer: Abaye: two versions of R. Shimon. Rava: dye is different, since soap removes it. Sources: Bava Kamma 93b:14; Bava Kamma 93b:11; Bava Kamma 93b:15.
- **`l_shmuel_kashya`** (Shmuel; raised by the Gemara; outcome answered): `p_shmuel_wasted` (ein in `wasted_animal`, per own words, maskana) [where returns is returns] vs `p_shmuel_shards` (yesh in `wasted_beyond`, per the Gemara, maskana). The map records an answer. Features: recorded case values part the two ends on `returns`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_shmuel_wasted`, {returns} fits as recorded. In the whole reading of `p_shmuel_shards`, {returns} fits as recorded. Recorded answer: The Gemara, on Rava's explanation of R. Shimon b. Elazar: one ruling is for a loss that comes back and the other for one that does not. Abaye teaches instead that Shmuel only reported the first ruling and did not hold it. Sources: Bava Kamma 94a:21; Bava Kamma 94a:20; Bava Kamma 94a:22.
- **`l_tur_thread_rev`** (Tur (R. Yaakov b. Asher); raised by Beit Yosef (R. Yosef Karo); outcome open): `p_tur_thread` (yesh in `thread_garment`, per own words, maskana) vs `p_tur_rev` (ein in `reversible`, per own words, maskana) [where returns is returns]. The map records it as left standing (teyuvta, open or teiku). Features: the recorded values do not part the ends. The smallest fill found that would: `reversible.name` = same, `thread_garment.name` = changed (not recorded; other unrecorded values may also part them). Recorded answer: The Beit Yosef ends 'וצ"ע', unresolved. In the Shulchan Arukh the words are 'או עשאו לבדים', made it into felt (360:6). Sources: Beit Yosef, Choshen Mishpat 360:3:1; Tur, Choshen Mishpat 360:4; Tur, Choshen Mishpat 353:2.
- **`l_yehuda_coin_terumah`** (Anonymous Mishna, Bava Kamma 96b; raised by Rava; outcome answered): `p_mishna_void_yehuda` (split in `voided_goods`, per Meiri (R. Menachem HaMeiri), contested) [plain-text condition, not read: 'a coin voided by the kingdom counts as cracked; one voided in one province and still current in another does not'] vs `p_mishna_terumah` (ein in `voided_goods`, per Rav Yehuda, maskana) [plain-text condition, not read: 'for impure terumah, where the loss does not show']. One end is a plain-text split, which the checker cannot place. Recorded answer: In terumah the loss does not show; in the coin it does. Sources: Bava Kamma 97a:14; Meiri on Bava Kamma 97a:4; Bava Kamma 97a:11; Bava Kamma 97a:15; Bava Kamma 96b:12.
- **`l_yehuda_ewe_dyer`** (R. Yehuda (bar Ilai); raised by Tosafot; outcome answered): `p_yehuda_ewe_tam_papa` (yesh in `shorn_ewe`, per Rabbeinu Tam, contested) [where returns is stays/returns] vs `p_yehuda_dyer_tosafot` (ein in `dyer_colour`, per Tosafot, contested). A reader's own row replaces one end (`p_yehuda_dyer_tam`). Features: recorded case values part the two ends on `field`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_yehuda_ewe_tam_papa`, {field} fits as recorded. In the whole reading of `p_yehuda_dyer_tosafot`, {field} fits as recorded. Recorded answer: Tosafot first explain the robber's gain by the enactment for penitents, which does not apply to a dyer. Rabbeinu Tam says that a change acquires, and that the dyer does not mean to acquire. Sources: Tosafot on Bava Kamma 95b:7:1.
- **`l_yishmael_abaye_temurah`** (R. Yishmael; raised by Tosafot; outcome answered): `p_yishmael_abaye` (ein in `peah_dough`, per Abaye, contested) vs `p_yishmael_temurah` (not_this_principle in `peah_dough`, per Abaye, contested). One end rests on something other than this principle, so there is no stance there to compare. Recorded answer: Temurah speaks for the first Tanna. For R. Yishmael, by Abaye, a change leaves the thing as it was, or he would not give from the dough. Sources: Tosafot on Temurah 6a:11:1; Bava Kamma 93b:17; Bava Kamma 94a:10; Temurah 6a:11; Temurah 6a:10.
- **`l_yochanan_general_dye`** (R. Yochanan; raised by the Gemara; outcome answered): `p_yochanan_general` (ein in `changed_theft`, per own words, hava_amina) [where law is torah] vs `p_yochanan_dye` (yesh in `dyed_fleece`, per the Gemara, maskana). One end is dropped in the map (`p_yochanan_general`). Put back into its reading, `p_yochanan_general` conflicts with that reading unless unknown values are filled (tested on the features that reading names). Features: recorded case values part the two ends on `field`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_yochanan_general`, {field} fits as recorded. In the whole reading of `p_yochanan_dye`, {field} fits as recorded. Recorded answer: He spoke only of a change that can be undone, such as planed wood made into vessels. Sources: Bava Kamma 94b:3; Bava Kamma 94b:2.
- **`l_yosef_hides_beam`** (Rav Yosef; raised by the Gemara; outcome answered): `p_yosef_hides` (yesh in `name_only`, per own words, maskana) vs `p_yosef_beam` (ein in `beam`, per own words, maskana) [where name is same]. The map records an answer. Features: recorded case values and the rows' structured conditions part the two ends on `name`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_yosef_hides`, {name} fits as recorded. In the whole reading of `p_yosef_beam`, {name} fits as recorded. Recorded answer: Rav Yosef: the beam keeps its name. R. Zeira: a change of name that can go back is no change. Sources: Bava Kamma 66b:16; Bava Kamma 66b:14; Bava Kamma 67a:1.

## 3. Readings with clashing rows

34 readings with rows whose stances clash; 60 hold one stance throughout (or have one row).

### Meiri (R. Menachem HaMeiri), plain reading

Frame `meiri/plain`. 20 rows count, 126 clashing pairs. Features named in its rows' conditions: `field`, `change`, `returns`, `name`.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_meiri_void`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns, law}: fits if filled (22 values): `aged_animal.law` = enactment, `bricks_coins.law` = enactment, `changed_theft.law` = enactment, `coins_melted.law` = enactment, `dyed_fleece.law` = enactment, `dyed_wool.law` = enactment, `harlots_hire.law` = enactment, `lamb_ram.law` = enactment, `name_only.law` = enactment, `name_only.returns` = returns, `palm.law` = torah, `palm_beams.law` = enactment, `planed_wood.law` = enactment, `reversible.law` = enactment, `stolen_challah.law` = enactment, `stolen_challah.returns` = stays, `thread_garment.law` = torah, `wasted_animal.law` = enactment, `wasted_beyond.law` = enactment, `whitened_fleece.law` = torah, `whitened_wool.law` = enactment, `wood_vessels.law` = enactment

Rows: `p_meiri_aged` (yesh in `aged_animal`, per own words, maskana) [where returns is stays]; `p_meiri_beams` (yesh in `palm_beams`, per own words, maskana); `p_meiri_beyond` (yesh in `wasted_beyond`, per own words, maskana); `p_meiri_bricks` (ein in `bricks_coins`, per own words, maskana) [where returns is returns]; `p_meiri_challah` (yesh in `stolen_challah`, per own words, maskana); `p_meiri_dye` (split in `dyed_fleece`, per own words, maskana) [yesh where returns is stays; ein where returns is returns]; `p_meiri_dyed` (split in `dyed_wool`, per own words, maskana) [yesh where returns is stays; ein where returns is returns]; `p_meiri_fleece` (ein in `whitened_fleece`, per own words, maskana) [where field is gifts]; `p_meiri_general` (split in `changed_theft`, per own words, maskana) [yesh where returns is stays; ein where returns is returns]; `p_meiri_hire` (yesh in `harlots_hire`, per own words, maskana); `p_meiri_lamb` (yesh in `lamb_ram`, per own words, maskana); `p_meiri_melted` (yesh in `coins_melted`, per own words, maskana); `p_meiri_name` (ein in `name_only`, per own words, maskana) [where change is name]; `p_meiri_palm` (ein in `palm`, per own words, maskana) [where name is same]; `p_meiri_planed` (yesh in `planed_wood`, per own words, maskana); `p_meiri_rev` (ein in `reversible`, per own words, maskana) [where returns is returns]; `p_meiri_thread` (yesh in `thread_garment`, per own words, maskana); `p_meiri_wasted` (ein in `wasted_animal`, per own words, maskana) [where returns is returns]; `p_meiri_white` (yesh in `whitened_wool`, per own words, maskana) [where field is theft]; `p_meiri_wood` (yesh in `wood_vessels`, per own words, maskana) [where returns is stays].

Sources: Meiri on Bava Kamma 96b:8; Meiri on Bava Kamma 96a:4; Meiri on Bava Kamma 94a:2; Meiri on Bava Kamma 96b:2; Meiri on Bava Kamma 94a:1; Meiri on Bava Kamma 93b:8; Meiri on Bava Kamma 93b:9; Meiri on Bava Kamma 66a:1; Meiri on Bava Kamma 93b:5; Meiri on Bava Kamma 93b:10; Meiri on Bava Kamma 96b:5; Meiri on Bava Kamma 66b:7; Meiri on Bava Kamma 93b:4; Meiri on Bava Kamma 93b:2.

### Anonymous Mishna, Bava Kamma 96b, as Rav Huna reads it

Frame `mishna_bk_96b/rav_huna`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {change}: fits if filled (1 value): `voided_goods.change` = act
- {returns}: fits if filled (2 values): `spoiled_goods.returns` = stays, `voided_goods.returns` = returns
- {name}: fits if filled (2 values): `spoiled_goods.name` = same, `voided_goods.name` = changed
- {law}: fits if filled (3 values): `aged_animal.law` = enactment, `spoiled_goods.law` = enactment, `voided_goods.law` = torah

Rows: `p_mishna_aged` (yesh in `aged_animal`, per the Gemara, maskana); `p_mishna_void_huna` (ein in `voided_goods`, per Rav Huna, contested) [plain-text condition, not read: 'for a coin voided by the kingdom, which has not itself changed']; `p_mishna_wine` (yesh in `spoiled_goods`, per Rav Huna, maskana) [plain-text condition, not read: 'for fruit and wine, whose taste and smell changed'].

Sources: Bava Kamma 95a:8; Bava Kamma 95a:6; Bava Kamma 96b:10; Bava Kamma 97a:13; Bava Kamma 97a:10; Bava Kamma 96b:12; Bava Kamma 97a:12; Bava Kamma 96b:11.

### Anonymous Mishna, Bava Kamma 96b, as Rav Yehuda reads it

Frame `mishna_bk_96b/rav_yehuda`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {change}: fits if filled (1 value): `voided_goods.change` = act
- {returns}: fits if filled (1 value): `voided_goods.returns` = returns
- {name}: fits if filled (1 value): `voided_goods.name` = changed
- {law}: fits if filled (2 values): `aged_animal.law` = torah, `voided_goods.law` = enactment

Rows: `p_mishna_aged` (yesh in `aged_animal`, per the Gemara, maskana); `p_mishna_terumah` (ein in `voided_goods`, per Rav Yehuda, maskana) [plain-text condition, not read: 'for impure terumah, where the loss does not show'].

Sources: Bava Kamma 95a:8; Bava Kamma 95a:6; Bava Kamma 96b:10; Bava Kamma 97a:15; Bava Kamma 97a:14; Bava Kamma 96b:12.

### Anonymous Mishna, Chullin 135a, as Rava reads it

Frame `mishna_chullin_135a/rava`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `returns`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {name}: fits if filled (2 values): `dyed_fleece.name` = same, `whitened_fleece.name` = changed
- {law}: fits if filled (2 values): `dyed_fleece.law` = torah, `whitened_fleece.law` = enactment

Rows: `p_mishna_dye_rava` (yesh in `dyed_fleece`, per Rava, maskana) [where returns is stays]; `p_mishna_fleece_rava` (ein in `whitened_fleece`, per Rava, contested) [plain-text condition, not read: 'by Rashi, where the wool was only beaten by hand'].

Sources: Bava Kamma 93b:16; Bava Kamma 93b:12.

### R. Shimon, as Rava reads it

Frame `r_shimon/rava`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `returns`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns}: fits as recorded
- {field}: fits as recorded
- {name}: fits if filled (1 value): `dyed_fleece.name` = changed
- {law}: fits if filled (2 values): `dyed_fleece.law` = torah, `whitened_wool.law` = enactment

Rows: `p_shimon_dye_rava` (ein in `dyed_fleece`, per Rava, contested) [where returns is returns]; `p_shimon_white_rava` (yesh in `whitened_wool`, per Rava, contested) [plain-text condition, not read: 'by Rashi, where it was combed and not only beaten by hand'].

Sources: Bava Kamma 93b:16; Bava Kamma 93b:12.

### R. Yehuda (bar Ilai), as Rabbeinu Tam reads it, taking the alternative `p_yehuda_ewe_tam_zevid`

Frame `r_yehuda/rabbeinu_tam #p_yehuda_ewe_tam_zevid`. 1 row counts, 1 clashing pair. Features named in its rows' conditions: `returns`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns}: fits as recorded

Rows: `p_yehuda_ewe_tam_zevid` (split in `shorn_ewe`, per Rabbeinu Tam, contested) [yesh where returns is stays; ein where returns is returns].

Sources: Tosafot on Bava Kamma 95b:7:1.

### R. Yochanan, as R. Yaakov (in R. Yochanan's name, Bava Kamma 94b) reads it

Frame `r_yochanan/r_yaakov_bk_94b`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `returns`, `law`.
Under those features: fits if filled: `dyed_fleece.returns` = stays.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns}: fits if filled (1 value): `dyed_fleece.returns` = stays
- {law}: fits if filled (1 value): `dyed_fleece.law` = enactment
- {field}: fits as recorded
- {name}: fits if filled (2 values): `dyed_fleece.name` = same, `reversible.name` = changed

Rows: `p_yochanan_dye` (yesh in `dyed_fleece`, per the Gemara, maskana); `p_yochanan_rev` (ein in `reversible`, per R. Yaakov (in R. Yochanan's name, Bava Kamma 94b), maskana) [where law is torah, returns is returns].

Sources: Bava Kamma 94b:3; Bava Kamma 94b:4.

### R. Yonatan (b. Elazar), as Tosafot reads it, taking the alternative `p_yonatan_yesh`

Frame `r_yonatan_b_elazar/tosafot #p_yonatan_yesh`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `returns`.
Under those features: fits if filled: `changed_theft.returns` = stays.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns}: fits if filled (1 value): `changed_theft.returns` = stays
- {change}: fits if filled (1 value): `changed_theft.change` = itself
- {name}: fits if filled (2 values): `changed_theft.name` = same, `reversible.name` = changed
- {law}: fits if filled (2 values): `changed_theft.law` = torah, `reversible.law` = enactment

Rows: `p_yonatan_rev` (ein in `reversible`, per Tosafot, contested) [where returns is returns]; `p_yonatan_yesh` (yesh in `changed_theft`, per own words, contested).

Sources: Tosafot on Bava Kamma 65b:21:1; Bava Kamma 67a:9.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 21 rows count, 112 clashing pairs. Features named in its rows' conditions: `returns`, `name`, `law`.
Under those features: fits if filled: `aged_animal.law` = enactment, `bricks_coins.law` = torah, `changed_theft.law` = torah, `changed_theft.name` = changed, `coins_melted.name` = changed, `dyed_fleece.law` = enactment, `dyed_wool.law` = enactment, `lamb_ram.name` = changed, `palm.law` = torah, `planed_wood.name` = changed, `reversible.law` = torah, `shorn_ewe.law` = torah, `shorn_ewe.returns` = returns, `thread_garment.law` = enactment, `wasted_animal.law` = torah, `wasted_beyond.law` = enactment, `whitened_fleece.law` = torah, `whitened_fleece.name` = same, `whitened_wool.law` = enactment.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns, law}: fits if filled (23 values): `aged_animal.law` = torah, `bricks_coins.law` = torah, `changed_theft.law` = torah, `coins_melted.law` = torah, `dyed_fleece.law` = torah, `dyed_fleece.returns` = stays, `dyed_wool.law` = torah, `dyed_wool.returns` = stays, `harlots_hire.law` = torah, `lamb_ram.law` = torah, `lulav_leaves.law` = torah, `palm.law` = enactment, `palm_beams.law` = torah, `planed_wood.law` = torah, `reversible.law` = torah, `shorn_ewe.law` = torah, `shorn_ewe.returns` = returns, `thread_garment.law` = enactment, `wasted_animal.law` = torah, `wasted_beyond.law` = torah, `whitened_fleece.law` = enactment, `whitened_wool.law` = torah, `wood_vessels.law` = torah

Rows: `p_rambam_aged` (yesh in `aged_animal`, per own words, maskana) [where returns is stays]; `p_rambam_beam` (ein in `beam`, per own words, maskana) [where law is torah]; `p_rambam_beams` (yesh in `palm_beams`, per own words, maskana); `p_rambam_beyond` (yesh in `wasted_beyond`, per own words, maskana); `p_rambam_bricks` (ein in `bricks_coins`, per own words, maskana) [where returns is returns]; `p_rambam_dye` (yesh in `dyed_fleece`, per own words, maskana) *(model-inferred)*; `p_rambam_dyed` (yesh in `dyed_wool`, per own words, maskana); `p_rambam_ewe` (ein in `shorn_ewe`, per own words, maskana) [plain-text condition, not read: 'before despair; he does not count birth or shearing as a change']; `p_rambam_fleece` (ein in `whitened_fleece`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'only whitened, not dyed']; `p_rambam_general` (split in `changed_theft`, per own words, maskana) [yesh where returns is stays; ein where returns is returns]; `p_rambam_hire` (yesh in `harlots_hire`, per own words, maskana); `p_rambam_lamb` (yesh in `lamb_ram`, per own words, maskana); `p_rambam_lulav` (yesh in `lulav_leaves`, per own words, maskana); `p_rambam_melted` (yesh in `coins_melted`, per own words, maskana); `p_rambam_palm` (ein in `palm`, per own words, maskana) [where name is same]; `p_rambam_planed` (yesh in `planed_wood`, per own words, maskana); `p_rambam_rev` (ein in `reversible`, per own words, maskana) [where returns is returns]; `p_rambam_thread` (yesh in `thread_garment`, per own words, maskana); `p_rambam_wasted` (ein in `wasted_animal`, per own words, maskana) [where returns is returns]; `p_rambam_white` (yesh in `whitened_wool`, per own words, maskana) [plain-text condition, not read: 'beaten and whitened']; `p_rambam_wood` (yesh in `wood_vessels`, per own words, maskana) [where returns is stays].

Sources: Mishneh Torah, Robbery and Lost Property 3:4; Mishneh Torah, Robbery and Lost Property 1:5; Mishneh Torah, Robbery and Lost Property 2:14; Mishneh Torah, Robbery and Lost Property 2:13; Mishneh Torah, Robbery and Lost Property 2:11; Mishneh Torah, First Fruits and other Gifts to Priests Outside the Sanctuary 10:6; Mishneh Torah, Robbery and Lost Property 2:12; Mishneh Torah, Robbery and Lost Property 2:7; Mishneh Torah, Theft 1:11; Mishneh Torah, Robbery and Lost Property 2:1; Mishneh Torah, Robbery and Lost Property 2:2; Mishneh Torah, Robbery and Lost Property 2:10; Mishneh Torah, Theft 1:18; Mishneh Torah, Things Forbidden on the Altar 4:15; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 360:3:1; Lechem Mishneh on Mishneh Torah, Robbery and Lost Property 2:12:1.

### Rambam (Mishneh Torah), as Kesef Mishneh (R. Yosef Karo) reads it

Frame `rambam/kesef_mishneh`. 21 rows count, 112 clashing pairs. Features named in its rows' conditions: `returns`, `name`, `law`.
Under those features: fits if filled: `aged_animal.law` = enactment, `bricks_coins.law` = torah, `changed_theft.law` = torah, `changed_theft.name` = changed, `coins_melted.name` = changed, `dyed_fleece.law` = enactment, `dyed_wool.law` = enactment, `lamb_ram.name` = changed, `palm.law` = torah, `planed_wood.name` = changed, `reversible.law` = torah, `shorn_ewe.law` = torah, `shorn_ewe.returns` = returns, `thread_garment.law` = enactment, `wasted_animal.law` = torah, `wasted_beyond.law` = enactment, `whitened_fleece.law` = torah, `whitened_fleece.name` = same, `whitened_wool.law` = enactment.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns, law}: fits if filled (23 values): `aged_animal.law` = torah, `bricks_coins.law` = torah, `changed_theft.law` = torah, `coins_melted.law` = torah, `dyed_fleece.law` = torah, `dyed_fleece.returns` = stays, `dyed_wool.law` = torah, `dyed_wool.returns` = stays, `harlots_hire.law` = torah, `lamb_ram.law` = torah, `lulav_leaves.law` = torah, `palm.law` = enactment, `palm_beams.law` = torah, `planed_wood.law` = torah, `reversible.law` = torah, `shorn_ewe.law` = torah, `shorn_ewe.returns` = returns, `thread_garment.law` = enactment, `wasted_animal.law` = torah, `wasted_beyond.law` = torah, `whitened_fleece.law` = enactment, `whitened_wool.law` = torah, `wood_vessels.law` = torah

Rows: `p_rambam_aged` (yesh in `aged_animal`, per own words, maskana) [where returns is stays]; `p_rambam_beam` (ein in `beam`, per own words, maskana) [where law is torah]; `p_rambam_beams` (yesh in `palm_beams`, per own words, maskana); `p_rambam_beyond` (yesh in `wasted_beyond`, per own words, maskana); `p_rambam_bricks` (ein in `bricks_coins`, per own words, maskana) [where returns is returns]; `p_rambam_dye` (yesh in `dyed_fleece`, per own words, maskana) *(model-inferred)*; `p_rambam_dyed` (yesh in `dyed_wool`, per own words, maskana); `p_rambam_ewe` (ein in `shorn_ewe`, per own words, maskana) [plain-text condition, not read: 'before despair; he does not count birth or shearing as a change']; `p_rambam_fleece` (ein in `whitened_fleece`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'only whitened, not dyed']; `p_rambam_general` (split in `changed_theft`, per own words, maskana) [yesh where returns is stays; ein where returns is returns]; `p_rambam_hire` (yesh in `harlots_hire`, per own words, maskana); `p_rambam_lamb` (yesh in `lamb_ram`, per own words, maskana); `p_rambam_lulav` (yesh in `lulav_leaves`, per own words, maskana); `p_rambam_melted` (yesh in `coins_melted`, per own words, maskana); `p_rambam_palm` (ein in `palm`, per own words, maskana) [where name is same]; `p_rambam_planed` (yesh in `planed_wood`, per own words, maskana); `p_rambam_rev` (ein in `reversible`, per own words, maskana) [where returns is returns]; `p_rambam_thread` (yesh in `thread_garment`, per own words, maskana); `p_rambam_wasted` (ein in `wasted_animal`, per own words, maskana) [where returns is returns]; `p_rambam_white` (yesh in `whitened_wool`, per own words, maskana) [plain-text condition, not read: 'beaten and whitened']; `p_rambam_wood` (yesh in `wood_vessels`, per own words, maskana) [where returns is stays].

Sources: Mishneh Torah, Robbery and Lost Property 3:4; Mishneh Torah, Robbery and Lost Property 1:5; Mishneh Torah, Robbery and Lost Property 2:14; Mishneh Torah, Robbery and Lost Property 2:13; Mishneh Torah, Robbery and Lost Property 2:11; Mishneh Torah, First Fruits and other Gifts to Priests Outside the Sanctuary 10:6; Mishneh Torah, Robbery and Lost Property 2:12; Mishneh Torah, Robbery and Lost Property 2:7; Mishneh Torah, Theft 1:11; Mishneh Torah, Robbery and Lost Property 2:1; Mishneh Torah, Robbery and Lost Property 2:2; Mishneh Torah, Robbery and Lost Property 2:10; Mishneh Torah, Theft 1:18; Mishneh Torah, Things Forbidden on the Altar 4:15; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 360:3:1; Lechem Mishneh on Mishneh Torah, Robbery and Lost Property 2:12:1.

### Rambam (Mishneh Torah), as Maggid Mishneh (R. Vidal of Tolosa) reads it

Frame `rambam/maggid_mishneh`. 22 rows count, 120 clashing pairs. Features named in its rows' conditions: `returns`, `name`, `law`.
Under those features: fits if filled: `aged_animal.law` = enactment, `bricks_coins.law` = torah, `changed_theft.law` = torah, `changed_theft.name` = changed, `coins_melted.name` = changed, `dyed_fleece.law` = enactment, `dyed_wool.law` = enactment, `lamb_ram.name` = changed, `palm.law` = torah, `planed_wood.name` = changed, `reversible.law` = torah, `shorn_ewe.law` = torah, `shorn_ewe.returns` = returns, `stolen_matza.law` = enactment, `thread_garment.law` = enactment, `wasted_animal.law` = torah, `wasted_beyond.law` = enactment, `whitened_fleece.law` = torah, `whitened_fleece.name` = same, `whitened_wool.law` = enactment.
Plain-text splits it cannot place: `p_rambam_void`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns, law}: fits if filled (25 values): `aged_animal.law` = torah, `bricks_coins.law` = torah, `changed_theft.law` = torah, `coins_melted.law` = torah, `dyed_fleece.law` = torah, `dyed_fleece.returns` = stays, `dyed_wool.law` = torah, `dyed_wool.returns` = stays, `harlots_hire.law` = torah, `lamb_ram.law` = torah, `lulav_leaves.law` = torah, `palm.law` = enactment, `palm_beams.law` = torah, `planed_wood.law` = torah, `reversible.law` = torah, `shorn_ewe.law` = torah, `shorn_ewe.returns` = returns, `stolen_matza.law` = torah, `stolen_matza.returns` = stays, `thread_garment.law` = enactment, `wasted_animal.law` = torah, `wasted_beyond.law` = torah, `whitened_fleece.law` = enactment, `whitened_wool.law` = torah, `wood_vessels.law` = torah

Rows: `p_rambam_aged` (yesh in `aged_animal`, per own words, maskana) [where returns is stays]; `p_rambam_beam` (ein in `beam`, per own words, maskana) [where law is torah]; `p_rambam_beams` (yesh in `palm_beams`, per own words, maskana); `p_rambam_beyond` (yesh in `wasted_beyond`, per own words, maskana); `p_rambam_bricks` (ein in `bricks_coins`, per own words, maskana) [where returns is returns]; `p_rambam_dye` (yesh in `dyed_fleece`, per own words, maskana) *(model-inferred)*; `p_rambam_dyed` (yesh in `dyed_wool`, per own words, maskana); `p_rambam_ewe` (ein in `shorn_ewe`, per own words, maskana) [plain-text condition, not read: 'before despair; he does not count birth or shearing as a change']; `p_rambam_fleece` (ein in `whitened_fleece`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'only whitened, not dyed']; `p_rambam_general` (split in `changed_theft`, per own words, maskana) [yesh where returns is stays; ein where returns is returns]; `p_rambam_hire` (yesh in `harlots_hire`, per own words, maskana); `p_rambam_lamb` (yesh in `lamb_ram`, per own words, maskana); `p_rambam_lulav` (yesh in `lulav_leaves`, per own words, maskana); `p_rambam_matza` (yesh in `stolen_matza`, per Maggid Mishneh (R. Vidal of Tolosa), maskana); `p_rambam_melted` (yesh in `coins_melted`, per own words, maskana); `p_rambam_palm` (ein in `palm`, per own words, maskana) [where name is same]; `p_rambam_planed` (yesh in `planed_wood`, per own words, maskana); `p_rambam_rev` (ein in `reversible`, per own words, maskana) [where returns is returns]; `p_rambam_thread` (yesh in `thread_garment`, per own words, maskana); `p_rambam_wasted` (ein in `wasted_animal`, per own words, maskana) [where returns is returns]; `p_rambam_white` (yesh in `whitened_wool`, per own words, maskana) [plain-text condition, not read: 'beaten and whitened']; `p_rambam_wood` (yesh in `wood_vessels`, per own words, maskana) [where returns is stays].

Sources: Mishneh Torah, Robbery and Lost Property 3:4; Mishneh Torah, Robbery and Lost Property 1:5; Mishneh Torah, Robbery and Lost Property 2:14; Mishneh Torah, Robbery and Lost Property 2:13; Mishneh Torah, Robbery and Lost Property 2:11; Mishneh Torah, First Fruits and other Gifts to Priests Outside the Sanctuary 10:6; Mishneh Torah, Robbery and Lost Property 2:12; Mishneh Torah, Robbery and Lost Property 2:7; Mishneh Torah, Theft 1:11; Mishneh Torah, Robbery and Lost Property 2:1; Mishneh Torah, Robbery and Lost Property 2:2; Mishneh Torah, Robbery and Lost Property 2:10; Mishneh Torah, Theft 1:18; Mishneh Torah, Things Forbidden on the Altar 4:15; Maggid Mishneh on Mishneh Torah, Leavened and Unleavened Bread 6:7:1; Mishneh Torah, Leavened and Unleavened Bread 6:7; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 360:3:1; Lechem Mishneh on Mishneh Torah, Robbery and Lost Property 2:12:1.

### Rambam (Mishneh Torah), as Sma (Me'irat Einayim) reads it

Frame `rambam/sma`. 22 rows count, 126 clashing pairs. Features named in its rows' conditions: `returns`, `name`, `law`.
Under those features: fits if filled: `aged_animal.law` = enactment, `bricks_coins.law` = torah, `changed_theft.law` = torah, `changed_theft.name` = changed, `coins_melted.name` = changed, `dyed_fleece.law` = enactment, `dyed_wool.law` = enactment, `lamb_ram.name` = changed, `palm.law` = torah, `planed_wood.name` = changed, `reversible.law` = torah, `shorn_ewe.law` = torah, `thread_garment.law` = enactment, `wasted_animal.law` = torah, `wasted_beyond.law` = enactment, `whitened_fleece.law` = torah, `whitened_fleece.name` = same, `whitened_wool.law` = enactment.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns, law}: fits if filled (22 values): `aged_animal.law` = torah, `bricks_coins.law` = torah, `changed_theft.law` = torah, `coins_melted.law` = torah, `dyed_fleece.law` = torah, `dyed_fleece.returns` = stays, `dyed_wool.law` = torah, `dyed_wool.returns` = stays, `harlots_hire.law` = torah, `lamb_ram.law` = torah, `lulav_leaves.law` = torah, `palm.law` = enactment, `palm_beams.law` = torah, `planed_wood.law` = torah, `reversible.law` = torah, `shorn_ewe.law` = torah, `thread_garment.law` = enactment, `wasted_animal.law` = torah, `wasted_beyond.law` = torah, `whitened_fleece.law` = enactment, `whitened_wool.law` = torah, `wood_vessels.law` = torah

Rows: `p_rambam_aged` (yesh in `aged_animal`, per own words, maskana) [where returns is stays]; `p_rambam_beam` (ein in `beam`, per own words, maskana) [where law is torah]; `p_rambam_beams` (yesh in `palm_beams`, per own words, maskana); `p_rambam_beyond` (yesh in `wasted_beyond`, per own words, maskana); `p_rambam_bricks` (ein in `bricks_coins`, per own words, maskana) [where returns is returns]; `p_rambam_dye` (yesh in `dyed_fleece`, per own words, maskana) *(model-inferred)*; `p_rambam_dyed` (yesh in `dyed_wool`, per own words, maskana); `p_rambam_ewe` (ein in `shorn_ewe`, per own words, maskana) [plain-text condition, not read: 'before despair; he does not count birth or shearing as a change']; `p_rambam_ewe_sma` (ein in `shorn_ewe`, per Sma (Me'irat Einayim), maskana) [where returns is returns]; `p_rambam_fleece` (ein in `whitened_fleece`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'only whitened, not dyed']; `p_rambam_general` (split in `changed_theft`, per own words, maskana) [yesh where returns is stays; ein where returns is returns]; `p_rambam_hire` (yesh in `harlots_hire`, per own words, maskana); `p_rambam_lamb` (yesh in `lamb_ram`, per own words, maskana); `p_rambam_lulav` (yesh in `lulav_leaves`, per own words, maskana); `p_rambam_melted` (yesh in `coins_melted`, per own words, maskana); `p_rambam_palm` (ein in `palm`, per own words, maskana) [where name is same]; `p_rambam_planed` (yesh in `planed_wood`, per own words, maskana); `p_rambam_rev` (ein in `reversible`, per own words, maskana) [where returns is returns]; `p_rambam_thread` (yesh in `thread_garment`, per own words, maskana); `p_rambam_wasted` (ein in `wasted_animal`, per own words, maskana) [where returns is returns]; `p_rambam_white` (yesh in `whitened_wool`, per own words, maskana) [plain-text condition, not read: 'beaten and whitened']; `p_rambam_wood` (yesh in `wood_vessels`, per own words, maskana) [where returns is stays].

Sources: Mishneh Torah, Robbery and Lost Property 3:4; Mishneh Torah, Robbery and Lost Property 1:5; Mishneh Torah, Robbery and Lost Property 2:14; Mishneh Torah, Robbery and Lost Property 2:13; Mishneh Torah, Robbery and Lost Property 2:11; Mishneh Torah, First Fruits and other Gifts to Priests Outside the Sanctuary 10:6; Mishneh Torah, Robbery and Lost Property 2:12; Mishneh Torah, Robbery and Lost Property 2:7; Mishneh Torah, Theft 1:11; Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 354:1; Mishneh Torah, Robbery and Lost Property 2:1; Mishneh Torah, Robbery and Lost Property 2:2; Mishneh Torah, Robbery and Lost Property 2:10; Mishneh Torah, Theft 1:18; Mishneh Torah, Things Forbidden on the Altar 4:15; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 360:3:1; Lechem Mishneh on Mishneh Torah, Robbery and Lost Property 2:12:1.

### Rashba (R. Shlomo b. Aderet), plain reading

Frame `rashba/plain`. 6 rows count, 12 clashing pairs. Features named in its rows' conditions: `change`, `returns`, `name`.
Under those features: fits if filled: `bricks_coins.name` = changed, `dyed_wool.returns` = returns, `reversible.name` = changed.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns, name}: fits if filled (5 values): `bricks_coins.name` = changed, `dyed_wool.returns` = returns, `lamb_ram.name` = changed, `name_only.returns` = stays, `reversible.name` = changed
- {name, law}: fits if filled (7 values): `bricks_coins.law` = enactment, `bricks_coins.name` = same, `dyed_wool.law` = torah, `lamb_ram.name` = changed, `planed_wood.law` = enactment, `reversible.law` = enactment, `reversible.name` = same

Rows: `p_rashba_cup` (ein in `bricks_coins`, per own words, maskana) [where returns is returns]; `p_rashba_dyed` (yesh in `dyed_wool`, per own words, maskana); `p_rashba_lamb` (yesh in `lamb_ram`, per own words, maskana); `p_rashba_name` (yesh in `name_only`, per own words, maskana) [where change is name]; `p_rashba_planed` (split in `planed_wood`, per own words, maskana) [yesh where name is changed; ein where name is same]; `p_rashba_rev` (ein in `reversible`, per own words, maskana) [where returns is returns].

Sources: Rashba on Bava Kamma 96b:1; Rashba on Bava Kamma 96a:2; Rashba on Bava Kamma 65b:6; Rashba on Bava Kamma 66b:5; Rashba on Bava Kamma 93b:1.

### Rav Papa, plain reading

Frame `rav_papa/plain`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `returns`, `name`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {change, name}: fits if filled (2 values): `bricks_coins.name` = same, `coins_melted.name` = changed
- {law}: fits if filled (5 values): `bricks_coins.law` = torah, `coins_melted.law` = enactment, `palm.law` = torah, `palm_beams.law` = enactment, `wasted_beyond.law` = enactment

Rows: `p_papa_beams` (yesh in `palm_beams`, per own words, maskana); `p_papa_bricks` (ein in `bricks_coins`, per own words, maskana) [where returns is returns]; `p_papa_melted` (yesh in `coins_melted`, per own words, maskana); `p_papa_palm` (ein in `palm`, per own words, maskana) [where name is same]; `p_papa_wasted` (yesh in `wasted_beyond`, per own words, maskana).

Sources: Bava Kamma 96a:9; Bava Kamma 96b:3; Bava Kamma 96b:4; Bava Kamma 96a:8; Bava Kamma 96b:13.

### Rav Yosef, plain reading

Frame `rav_yosef/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `name`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {name}: fits as recorded
- {change}: fits if filled (1 value): `beam.change` = act
- {returns}: fits if filled (1 value): `name_only.returns` = stays
- {law}: fits if filled (2 values): `beam.law` = torah, `name_only.law` = enactment

Rows: `p_yosef_beam` (ein in `beam`, per own words, maskana) [where name is same]; `p_yosef_hides` (yesh in `name_only`, per own words, maskana).

Sources: Bava Kamma 67a:1; Bava Kamma 66b:14.

### Rav Yosef, as Tosafot reads it, taking the alternative `p_yosef_name_alone`

Frame `rav_yosef/tosafot #p_yosef_name_alone`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `change`, `name`.
Under those features: fits if filled: `beam.change` = itself.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {change}: fits if filled (1 value): `beam.change` = itself *(degenerate)*
- {name}: fits if filled (1 value): `reversible.name` = changed
- {law}: fits if filled (3 values): `beam.law` = torah, `name_only.law` = enactment, `reversible.law` = enactment

Rows: `p_yosef_beam` (ein in `beam`, per own words, maskana) [where name is same]; `p_yosef_name_alone` (yesh in `name_only`, per Tosafot, contested) [where change is name]; `p_yosef_rev` (yesh in `reversible`, per Tosafot, maskana).

Sources: Bava Kamma 67a:1; Tosafot on Bava Kamma 67a:1:1; Tosafot on Bava Kamma 66b:6:1.

### Rav Yosef, as Tosafot reads it, taking the alternative `p_yosef_name_great`

Frame `rav_yosef/tosafot #p_yosef_name_great`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `name`.
Under those features: fits if filled: `reversible.name` = changed.
Plain-text splits it cannot place: `p_yosef_name_great`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {name}: fits if filled (1 value): `reversible.name` = changed
- {change}: fits if filled (1 value): `beam.change` = itself
- {law}: fits if filled (2 values): `beam.law` = torah, `reversible.law` = enactment

Rows: `p_yosef_beam` (ein in `beam`, per own words, maskana) [where name is same]; `p_yosef_rev` (yesh in `reversible`, per Tosafot, maskana).

Sources: Bava Kamma 67a:1; Tosafot on Bava Kamma 66b:6:1.

### Rava, plain reading

Frame `rava/plain`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `change`, `returns`.
Under those features: fits if filled: `changed_theft.returns` = stays.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns}: fits if filled (1 value): `changed_theft.returns` = stays
- {name}: fits if filled (2 values): `changed_theft.name` = changed, `reversible.name` = same
- {law}: fits if filled (3 values): `changed_theft.law` = enactment, `lulav_leaves.law` = enactment, `reversible.law` = torah

Rows: `p_rava_general` (yesh in `changed_theft`, per own words, maskana) [where change is act]; `p_rava_lulav` (yesh in `lulav_leaves`, per own words, maskana); `p_rava_rope` (ein in `reversible`, per own words, maskana) [where returns is returns]; `p_rava_temurah_robbery` (yesh in `changed_theft`, per own words, contested) [plain-text condition, not read: 'for robbery, from the verse'].

Sources: Bava Kamma 68a:13; Bava Kamma 66b:6; Bava Kamma 96a:10; Temurah 6a:4; Temurah 6a:3.

### Rema (R. Moshe Isserles), plain reading

Frame `rema/plain`. 6 rows count, 12 clashing pairs. Features named in its rows' conditions: `returns`, `name`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {name, law}: fits if filled (8 values): `dyed_wool.law` = torah, `lamb_ram.name` = changed, `planed_wood.law` = enactment, `reversible.law` = enactment, `reversible.name` = same, `voided_goods.law` = enactment, `voided_goods.name` = same, `whitened_wool.law` = torah

Rows: `p_rema_dyed` (yesh in `dyed_wool`, per own words, maskana) [where returns is stays]; `p_rema_lamb` (yesh in `lamb_ram`, per own words, maskana); `p_rema_planed` (split in `planed_wood`, per own words, maskana) [yesh where name is changed; ein where name is same]; `p_rema_rev` (ein in `reversible`, per own words, maskana) [where returns is returns]; `p_rema_void` (ein in `voided_goods`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'for a coin voided by the kingdom']; `p_rema_white` (yesh in `whitened_wool`, per own words, maskana) [where returns is stays].

Sources: Shulchan Arukh, Choshen Mishpat 360:7; Shulchan Arukh, Choshen Mishpat 360:10; Shulchan Arukh, Choshen Mishpat 360:6; Shulchan Arukh, Choshen Mishpat 358:12; Shulchan Arukh, Choshen Mishpat 363:1.

### Rema (R. Moshe Isserles), as Magen Avraham (R. Avraham Gombiner) reads it

Frame `rema/magen_avraham`. 7 rows count, 15 clashing pairs. Features named in its rows' conditions: `returns`, `name`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {name, law}: fits if filled (9 values): `dyed_wool.law` = torah, `lamb_ram.name` = changed, `planed_wood.law` = enactment, `reversible.law` = enactment, `reversible.name` = same, `tzitzit_wool.name` = changed, `voided_goods.law` = enactment, `voided_goods.name` = same, `whitened_wool.law` = torah

Rows: `p_rema_dyed` (yesh in `dyed_wool`, per own words, maskana) [where returns is stays]; `p_rema_lamb` (yesh in `lamb_ram`, per own words, maskana); `p_rema_planed` (split in `planed_wood`, per own words, maskana) [yesh where name is changed; ein where name is same]; `p_rema_rev` (ein in `reversible`, per own words, maskana) [where returns is returns]; `p_rema_tzitzit` (yesh in `tzitzit_wool`, per Magen Avraham (R. Avraham Gombiner), maskana); `p_rema_void` (ein in `voided_goods`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'for a coin voided by the kingdom']; `p_rema_white` (yesh in `whitened_wool`, per own words, maskana) [where returns is stays].

Sources: Shulchan Arukh, Choshen Mishpat 360:7; Shulchan Arukh, Choshen Mishpat 360:10; Shulchan Arukh, Choshen Mishpat 360:6; Shulchan Arukh, Choshen Mishpat 358:12; Magen Avraham 11:10; Shulchan Arukh, Orach Chayim 11:6; Shulchan Arukh, Choshen Mishpat 363:1.

### Rema (R. Moshe Isserles), as Sma (Me'irat Einayim) reads it

Frame `rema/sma`. 7 rows count, 15 clashing pairs. Features named in its rows' conditions: `returns`, `name`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {name, law}: fits if filled (9 values): `dyed_wool.law` = torah, `lamb_ram.name` = changed, `planed_wood.law` = enactment, `reversible.law` = enactment, `reversible.name` = same, `shorn_ewe.name` = changed, `voided_goods.law` = enactment, `voided_goods.name` = same, `whitened_wool.law` = torah

Rows: `p_rema_dyed` (yesh in `dyed_wool`, per own words, maskana) [where returns is stays]; `p_rema_ewe` (yesh in `shorn_ewe`, per Sma (Me'irat Einayim), maskana) [where returns is stays]; `p_rema_lamb` (yesh in `lamb_ram`, per own words, maskana); `p_rema_planed` (split in `planed_wood`, per own words, maskana) [yesh where name is changed; ein where name is same]; `p_rema_rev` (ein in `reversible`, per own words, maskana) [where returns is returns]; `p_rema_void` (ein in `voided_goods`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'for a coin voided by the kingdom']; `p_rema_white` (yesh in `whitened_wool`, per own words, maskana) [where returns is stays].

Sources: Shulchan Arukh, Choshen Mishpat 360:7; Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 354:1; Shulchan Arukh, Choshen Mishpat 354:1; Shulchan Arukh, Choshen Mishpat 360:10; Shulchan Arukh, Choshen Mishpat 360:6; Shulchan Arukh, Choshen Mishpat 358:12; Shulchan Arukh, Choshen Mishpat 363:1.

### Rif (R. Yitzchak Alfasi), plain reading

Frame `rif/plain`. 6 rows count, 9 clashing pairs. Features named in its rows' conditions: `returns`.
Under those features: fits if filled: `agent_grain.returns` = returns.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns}: fits if filled (1 value): `agent_grain.returns` = returns
- {law}: fits if filled (6 values): `agent_grain.law` = torah, `lamb_ram.law` = enactment, `reversible.law` = torah, `wasted_animal.law` = torah, `wasted_beyond.law` = enactment, `wood_vessels.law` = enactment

Rows: `p_rif_agent` (ein in `agent_grain`, per own words, maskana); `p_rif_beyond` (yesh in `wasted_beyond`, per own words, maskana); `p_rif_lamb` (yesh in `lamb_ram`, per own words, maskana); `p_rif_rev` (ein in `reversible`, per own words, maskana) [where returns is returns]; `p_rif_wasted` (ein in `wasted_animal`, per own words, maskana) [where returns is returns]; `p_rif_wood` (yesh in `wood_vessels`, per own words, maskana) [where returns is stays].

Sources: Rif Bava Kamma 36a:7; Rif Bava Kamma 34b:1; Rif Bava Kamma 27a:2; Rif Bava Kamma 34a:1.

### Rosh (R. Asher b. Yechiel), plain reading

Frame `rosh/plain`. 13 rows count, 48 clashing pairs. Features named in its rows' conditions: `returns`, `name`.
Under those features: no completion fits.
Plain-text splits it cannot place: `p_rosh_white`, `p_rosh_name`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {change, returns, name}: fits if filled (5 values): `agent_grain.change` = name, `coins_melted.name` = changed, `dyer_colour.returns` = returns, `shorn_ewe.change` = itself, `voided_goods.change` = name
- {name, law}: fits if filled (17 values): `agent_grain.law` = enactment, `agent_grain.name` = same, `bricks_coins.law` = enactment, `bricks_coins.name` = same, `coins_melted.name` = changed, `dyer_colour.law` = enactment, `dyer_colour.name` = same, `lamb_ram.name` = changed, `palm.law` = enactment, `planed_wood.law` = enactment, `reversible.law` = enactment, `reversible.name` = same, `shorn_ewe.name` = changed, `voided_goods.law` = enactment, `voided_goods.name` = same, `wasted_animal.law` = enactment, `wasted_beyond.law` = torah

Rows: `p_rosh_agent` (ein in `agent_grain`, per own words, maskana); `p_rosh_beams` (yesh in `palm_beams`, per own words, maskana); `p_rosh_beyond` (yesh in `wasted_beyond`, per own words, maskana); `p_rosh_bricks` (ein in `bricks_coins`, per own words, maskana) [where returns is returns]; `p_rosh_dyer` (ein in `dyer_colour`, per own words, maskana) *(model-inferred)*; `p_rosh_ewe` (yesh in `shorn_ewe`, per own words, maskana) [where returns is stays]; `p_rosh_lamb` (yesh in `lamb_ram`, per own words, maskana); `p_rosh_melted` (yesh in `coins_melted`, per own words, maskana); `p_rosh_palm` (ein in `palm`, per own words, maskana) [where name is same]; `p_rosh_planed` (split in `planed_wood`, per own words, maskana) [yesh where name is changed; ein where name is same]; `p_rosh_rev` (ein in `reversible`, per own words, maskana) [where returns is returns]; `p_rosh_void` (ein in `voided_goods`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'for a coin voided by the kingdom']; `p_rosh_wasted` (ein in `wasted_animal`, per own words, maskana) [where returns is returns].

Sources: Rosh on Bava Kamma 9:18:1; Rosh on Bava Kamma 9:4:1; Rosh on Bava Kamma 9:6:2; Rosh on Bava Kamma 9:17:1; Rosh on Bava Kamma 9:3:1; Rosh on Bava Kamma 7:2:1; Rosh on Bava Kamma 9:1:1; Rosh on Bava Kamma 9:10:1.

### Shmuel, plain reading

Frame `shmuel/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `returns`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns}: fits as recorded
- {law}: fits if filled (2 values): `wasted_animal.law` = enactment, `wasted_beyond.law` = torah

Rows: `p_shmuel_shards` (yesh in `wasted_beyond`, per the Gemara, maskana); `p_shmuel_wasted` (ein in `wasted_animal`, per own words, maskana) [where returns is returns].

Sources: Bava Kamma 94a:22; Bava Kamma 94a:21; Bava Kamma 94a:20.

### Shmuel, as Abaye reads it

Frame `shmuel/abaye`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `returns`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns}: fits as recorded
- {law}: fits if filled (2 values): `wasted_animal.law` = torah, `wasted_beyond.law` = enactment

Rows: `p_shmuel_wasted` (ein in `wasted_animal`, per own words, maskana) [where returns is returns]; `p_shmuel_wasted_abaye` (yesh in `wasted_beyond`, per Abaye, contested).

Sources: Bava Kamma 94a:20; Bava Kamma 94a:22; Bava Kamma 94b:1; Bava Kamma 94a:24.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 19 rows count, 91 clashing pairs. Features named in its rows' conditions: `returns`, `name`, `law`.
Under those features: fits if filled: `aged_animal.law` = enactment, `changed_theft.name` = changed, `coins_melted.name` = changed, `dyed_wool.law` = enactment, `dyed_wool.returns` = stays, `lamb_ram.name` = changed, `palm.law` = torah, `planed_wood.name` = changed, `shorn_ewe.returns` = returns, `stolen_lulav.name` = changed, `stolen_lulav.returns` = stays, `stolen_matza.name` = changed, `stolen_matza.returns` = stays, `wasted_beyond.law` = enactment, `whitened_wool.law` = enactment.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns, law}: fits if filled (18 values): `aged_animal.law` = enactment, `changed_theft.law` = enactment, `coins_melted.law` = enactment, `dyed_wool.law` = enactment, `dyed_wool.returns` = stays, `lamb_ram.law` = enactment, `lulav_leaves.law` = enactment, `palm.law` = torah, `palm_beams.law` = enactment, `planed_wood.law` = enactment, `shorn_ewe.returns` = returns, `stolen_lulav.law` = enactment, `stolen_lulav.returns` = stays, `stolen_matza.law` = enactment, `stolen_matza.returns` = stays, `wasted_beyond.law` = enactment, `whitened_wool.law` = enactment, `wood_vessels.law` = enactment

Rows: `p_sa_aged` (yesh in `aged_animal`, per own words, maskana) [where returns is stays]; `p_sa_beam` (ein in `beam`, per own words, maskana) [where law is torah]; `p_sa_beams` (yesh in `palm_beams`, per own words, maskana); `p_sa_beyond` (yesh in `wasted_beyond`, per own words, maskana); `p_sa_bricks` (ein in `bricks_coins`, per own words, maskana) [where returns is returns]; `p_sa_dyed` (yesh in `dyed_wool`, per own words, maskana); `p_sa_ewe` (ein in `shorn_ewe`, per own words, maskana) [plain-text condition, not read: 'before despair; he does not count birth or shearing as a change']; `p_sa_general` (split in `changed_theft`, per own words, maskana) [yesh where returns is stays; ein where returns is returns]; `p_sa_lamb` (yesh in `lamb_ram`, per own words, maskana) [where returns is stays]; `p_sa_lulav` (yesh in `lulav_leaves`, per own words, maskana); `p_sa_lulav649` (yesh in `stolen_lulav`, per own words, maskana); `p_sa_matza` (yesh in `stolen_matza`, per own words, maskana); `p_sa_melted` (yesh in `coins_melted`, per own words, maskana); `p_sa_palm` (ein in `palm`, per own words, maskana) [where name is same]; `p_sa_planed` (yesh in `planed_wood`, per own words, maskana); `p_sa_rev` (ein in `reversible`, per own words, maskana) [where returns is returns]; `p_sa_wasted` (ein in `wasted_animal`, per own words, maskana) [where returns is returns]; `p_sa_white` (yesh in `whitened_wool`, per own words, maskana); `p_sa_wood` (yesh in `wood_vessels`, per own words, maskana) [where returns is stays].

Sources: Shulchan Arukh, Choshen Mishpat 363:1; Shulchan Arukh, Choshen Mishpat 360:1; Shulchan Arukh, Choshen Mishpat 360:9; Shulchan Arukh, Choshen Mishpat 360:8; Shulchan Arukh, Choshen Mishpat 360:5; Shulchan Arukh, Choshen Mishpat 360:6; Shulchan Arukh, Choshen Mishpat 354:1; Shulchan Arukh, Choshen Mishpat 362:8; Shulchan Arukh, Choshen Mishpat 362:1; Shulchan Arukh, Choshen Mishpat 353:1; Shulchan Arukh, Choshen Mishpat 360:10; Shulchan Arukh, Orach Chayim 649:1; Shulchan Arukh, Orach Chayim 454:4.

### Shulchan Arukh (R. Yosef Karo), as Vilna Gaon (Be'ur HaGra) reads it

Frame `shulchan_arukh/gra`. 19 rows count, 91 clashing pairs. Features named in its rows' conditions: `returns`, `name`, `law`.
Under those features: fits if filled: `aged_animal.law` = enactment, `bricks_coins.law` = torah, `changed_theft.law` = torah, `changed_theft.name` = changed, `coins_melted.name` = changed, `dyed_wool.law` = enactment, `lamb_ram.name` = changed, `palm.law` = torah, `planed_wood.name` = changed, `reversible.law` = torah, `shorn_ewe.law` = torah, `shorn_ewe.returns` = returns, `stolen_lulav.law` = enactment, `stolen_matza.law` = enactment, `wasted_animal.law` = torah, `wasted_beyond.law` = enactment, `whitened_wool.law` = enactment.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns, law}: fits if filled (21 values): `aged_animal.law` = torah, `bricks_coins.law` = torah, `changed_theft.law` = torah, `coins_melted.law` = torah, `dyed_wool.law` = enactment, `lamb_ram.law` = torah, `lulav_leaves.law` = torah, `palm.law` = enactment, `palm_beams.law` = torah, `planed_wood.law` = torah, `reversible.law` = torah, `shorn_ewe.law` = enactment, `shorn_ewe.returns` = stays, `stolen_lulav.law` = torah, `stolen_lulav.returns` = stays, `stolen_matza.law` = torah, `stolen_matza.returns` = stays, `wasted_animal.law` = torah, `wasted_beyond.law` = torah, `whitened_wool.law` = torah, `wood_vessels.law` = torah

Rows: `p_sa_aged` (yesh in `aged_animal`, per own words, maskana) [where returns is stays]; `p_sa_beam` (ein in `beam`, per own words, maskana) [where law is torah]; `p_sa_beams` (yesh in `palm_beams`, per own words, maskana); `p_sa_beyond` (yesh in `wasted_beyond`, per own words, maskana); `p_sa_bricks` (ein in `bricks_coins`, per own words, maskana) [where returns is returns]; `p_sa_dyed_gra` (yesh in `dyed_wool`, per Vilna Gaon (Be'ur HaGra), contested) [where returns is returns]; `p_sa_ewe` (ein in `shorn_ewe`, per own words, maskana) [plain-text condition, not read: 'before despair; he does not count birth or shearing as a change']; `p_sa_general` (split in `changed_theft`, per own words, maskana) [yesh where returns is stays; ein where returns is returns]; `p_sa_lamb` (yesh in `lamb_ram`, per own words, maskana) [where returns is stays]; `p_sa_lulav` (yesh in `lulav_leaves`, per own words, maskana); `p_sa_lulav649` (yesh in `stolen_lulav`, per own words, maskana); `p_sa_matza` (yesh in `stolen_matza`, per own words, maskana); `p_sa_melted` (yesh in `coins_melted`, per own words, maskana); `p_sa_palm` (ein in `palm`, per own words, maskana) [where name is same]; `p_sa_planed` (yesh in `planed_wood`, per own words, maskana); `p_sa_rev` (ein in `reversible`, per own words, maskana) [where returns is returns]; `p_sa_wasted` (ein in `wasted_animal`, per own words, maskana) [where returns is returns]; `p_sa_white` (yesh in `whitened_wool`, per own words, maskana); `p_sa_wood` (yesh in `wood_vessels`, per own words, maskana) [where returns is stays].

Sources: Shulchan Arukh, Choshen Mishpat 363:1; Shulchan Arukh, Choshen Mishpat 360:1; Shulchan Arukh, Choshen Mishpat 360:9; Shulchan Arukh, Choshen Mishpat 360:8; Shulchan Arukh, Choshen Mishpat 360:5; Beur HaGra on Shulchan Arukh, Choshen Mishpat 360:8; Shulchan Arukh, Choshen Mishpat 354:1; Shulchan Arukh, Choshen Mishpat 362:8; Shulchan Arukh, Choshen Mishpat 362:1; Shulchan Arukh, Choshen Mishpat 353:1; Shulchan Arukh, Choshen Mishpat 360:10; Shulchan Arukh, Orach Chayim 649:1; Shulchan Arukh, Orach Chayim 454:4; Shulchan Arukh, Choshen Mishpat 360:6.

### Shulchan Arukh (R. Yosef Karo), as Shach (R. Shabtai HaKohen) reads it

Frame `shulchan_arukh/siftei_kohen`. 21 rows count, 126 clashing pairs. Features named in its rows' conditions: `returns`, `name`, `law`.
Under those features: fits if filled: `aged_animal.law` = torah, `changed_theft.name` = changed, `coins_melted.name` = changed, `dyed_fleece.name` = changed, `dyed_fleece.returns` = stays, `dyed_wool.law` = torah, `dyed_wool.returns` = stays, `lamb_ram.name` = changed, `palm.law` = enactment, `planed_wood.law` = enactment, `shorn_ewe.returns` = returns, `stolen_lulav.name` = changed, `stolen_lulav.returns` = stays, `stolen_matza.name` = changed, `stolen_matza.returns` = stays, `wasted_beyond.law` = torah, `whitened_fleece.law` = enactment, `whitened_fleece.name` = same, `whitened_wool.law` = torah.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns, name, law}: fits if filled (19 values): `aged_animal.law` = torah, `changed_theft.name` = changed, `coins_melted.name` = changed, `dyed_fleece.name` = changed, `dyed_fleece.returns` = stays, `dyed_wool.law` = torah, `dyed_wool.returns` = stays, `lamb_ram.name` = changed, `palm.law` = enactment, `planed_wood.law` = enactment, `shorn_ewe.returns` = returns, `stolen_lulav.name` = changed, `stolen_lulav.returns` = stays, `stolen_matza.name` = changed, `stolen_matza.returns` = stays, `wasted_beyond.law` = torah, `whitened_fleece.law` = enactment, `whitened_fleece.name` = same, `whitened_wool.law` = torah

Rows: `p_sa_aged` (yesh in `aged_animal`, per own words, maskana) [where returns is stays]; `p_sa_beam` (ein in `beam`, per own words, maskana) [where law is torah]; `p_sa_beams` (yesh in `palm_beams`, per own words, maskana); `p_sa_beyond` (yesh in `wasted_beyond`, per own words, maskana); `p_sa_bricks` (ein in `bricks_coins`, per own words, maskana) [where returns is returns]; `p_sa_dye` (yesh in `dyed_fleece`, per Shach (R. Shabtai HaKohen), maskana); `p_sa_dyed` (yesh in `dyed_wool`, per own words, maskana); `p_sa_ewe` (ein in `shorn_ewe`, per own words, maskana) [plain-text condition, not read: 'before despair; he does not count birth or shearing as a change']; `p_sa_fleece` (ein in `whitened_fleece`, per Shach (R. Shabtai HaKohen), maskana) [plain-text condition, not read: 'only whitened, which does nothing to the body of the wool']; `p_sa_general` (split in `changed_theft`, per own words, maskana) [yesh where returns is stays; ein where returns is returns]; `p_sa_lamb` (yesh in `lamb_ram`, per own words, maskana) [where returns is stays]; `p_sa_lulav` (yesh in `lulav_leaves`, per own words, maskana); `p_sa_lulav649` (yesh in `stolen_lulav`, per own words, maskana); `p_sa_matza` (yesh in `stolen_matza`, per own words, maskana); `p_sa_melted` (yesh in `coins_melted`, per own words, maskana); `p_sa_palm` (ein in `palm`, per own words, maskana) [where name is same]; `p_sa_planed_shach` (split in `planed_wood`, per Shach (R. Shabtai HaKohen), contested) [yesh where name is changed; ein where name is same]; `p_sa_rev` (ein in `reversible`, per own words, maskana) [where returns is returns]; `p_sa_wasted` (ein in `wasted_animal`, per own words, maskana) [where returns is returns]; `p_sa_white` (yesh in `whitened_wool`, per own words, maskana); `p_sa_wood` (yesh in `wood_vessels`, per own words, maskana) [where returns is stays].

Sources: Shulchan Arukh, Choshen Mishpat 363:1; Shulchan Arukh, Choshen Mishpat 360:1; Shulchan Arukh, Choshen Mishpat 360:9; Shulchan Arukh, Choshen Mishpat 360:8; Shulchan Arukh, Choshen Mishpat 360:5; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 333:3:1; Shulchan Arukh, Yoreh De'ah 333:3; Shulchan Arukh, Choshen Mishpat 360:6; Shulchan Arukh, Choshen Mishpat 354:1; Shulchan Arukh, Choshen Mishpat 362:8; Shulchan Arukh, Choshen Mishpat 362:1; Shulchan Arukh, Choshen Mishpat 353:1; Shulchan Arukh, Choshen Mishpat 360:10; Shulchan Arukh, Orach Chayim 649:1; Shulchan Arukh, Orach Chayim 454:4; Siftei Kohen on Shulchan Arukh, Choshen Mishpat 360:4:1.

### Shulchan Arukh (R. Yosef Karo), as Sma (Me'irat Einayim) reads it

Frame `shulchan_arukh/sma`. 19 rows count, 91 clashing pairs. Features named in its rows' conditions: `returns`, `name`, `law`.
Under those features: fits if filled: `aged_animal.law` = enactment, `changed_theft.name` = changed, `coins_melted.name` = changed, `dyed_wool.law` = enactment, `lamb_ram.name` = changed, `palm.law` = torah, `planed_wood.name` = changed, `shorn_ewe.returns` = returns, `stolen_lulav.name` = changed, `stolen_lulav.returns` = stays, `stolen_matza.name` = changed, `stolen_matza.returns` = stays, `wasted_beyond.law` = enactment, `whitened_wool.law` = enactment.
Plain-text splits it cannot place: `p_sa_void`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns, law}: fits if filled (17 values): `aged_animal.law` = enactment, `changed_theft.law` = enactment, `coins_melted.law` = enactment, `dyed_wool.law` = enactment, `lamb_ram.law` = enactment, `lulav_leaves.law` = enactment, `palm.law` = torah, `palm_beams.law` = enactment, `planed_wood.law` = enactment, `shorn_ewe.returns` = returns, `stolen_lulav.law` = enactment, `stolen_lulav.returns` = stays, `stolen_matza.law` = enactment, `stolen_matza.returns` = stays, `wasted_beyond.law` = enactment, `whitened_wool.law` = enactment, `wood_vessels.law` = enactment

Rows: `p_sa_aged` (yesh in `aged_animal`, per own words, maskana) [where returns is stays]; `p_sa_beam` (ein in `beam`, per own words, maskana) [where law is torah]; `p_sa_beams` (yesh in `palm_beams`, per own words, maskana); `p_sa_beyond` (yesh in `wasted_beyond`, per own words, maskana); `p_sa_bricks` (ein in `bricks_coins`, per own words, maskana) [where returns is returns]; `p_sa_dyed_sma` (yesh in `dyed_wool`, per Sma (Me'irat Einayim), contested) [where returns is stays]; `p_sa_ewe` (ein in `shorn_ewe`, per own words, maskana) [plain-text condition, not read: 'before despair; he does not count birth or shearing as a change']; `p_sa_general` (split in `changed_theft`, per own words, maskana) [yesh where returns is stays; ein where returns is returns]; `p_sa_lamb` (yesh in `lamb_ram`, per own words, maskana) [where returns is stays]; `p_sa_lulav` (yesh in `lulav_leaves`, per own words, maskana); `p_sa_lulav649` (yesh in `stolen_lulav`, per own words, maskana); `p_sa_matza` (yesh in `stolen_matza`, per own words, maskana); `p_sa_melted` (yesh in `coins_melted`, per own words, maskana); `p_sa_palm` (ein in `palm`, per own words, maskana) [where name is same]; `p_sa_planed` (yesh in `planed_wood`, per own words, maskana); `p_sa_rev` (ein in `reversible`, per own words, maskana) [where returns is returns]; `p_sa_wasted` (ein in `wasted_animal`, per own words, maskana) [where returns is returns]; `p_sa_white` (yesh in `whitened_wool`, per own words, maskana); `p_sa_wood` (yesh in `wood_vessels`, per own words, maskana) [where returns is stays].

Sources: Shulchan Arukh, Choshen Mishpat 363:1; Shulchan Arukh, Choshen Mishpat 360:1; Shulchan Arukh, Choshen Mishpat 360:9; Shulchan Arukh, Choshen Mishpat 360:8; Shulchan Arukh, Choshen Mishpat 360:5; Me'irat Einayim on Shulchan Arukh, Choshen Mishpat 360:14; Shulchan Arukh, Choshen Mishpat 354:1; Shulchan Arukh, Choshen Mishpat 362:8; Shulchan Arukh, Choshen Mishpat 362:1; Shulchan Arukh, Choshen Mishpat 353:1; Shulchan Arukh, Choshen Mishpat 360:10; Shulchan Arukh, Orach Chayim 649:1; Shulchan Arukh, Orach Chayim 454:4; Shulchan Arukh, Choshen Mishpat 360:6.

### Tosafot, plain reading, taking the alternative `p_tosafot_planed`, taking the alternative `p_tosafot_name`

Frame `tosafot/plain #p_tosafot_planed #p_tosafot_name`. 9 rows count, 30 clashing pairs. Features named in its rows' conditions: `change`, `returns`, `name`, `law`.
Under those features: fits if filled: `bricks_coins.law` = enactment, `changed_theft.law` = enactment, `palm.law` = torah, `planed_wood.law` = torah, `stolen_lulav.law` = torah, `stolen_lulav.returns` = returns, `whitened_wool.law` = enactment.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {name, law}: fits if filled (12 values): `aged_animal.law` = torah, `bricks_coins.law` = torah, `bricks_coins.name` = same, `changed_theft.law` = torah, `changed_theft.name` = same, `name_only.law` = torah, `palm.law` = enactment, `planed_wood.law` = enactment, `reversible.name` = changed, `stolen_lulav.law` = torah, `stolen_lulav.name` = changed, `whitened_wool.law` = torah

Rows: `p_tosafot_aged` (yesh in `aged_animal`, per own words, maskana); `p_tosafot_cup` (yesh in `bricks_coins`, per own words, maskana) [where returns is returns]; `p_tosafot_general` (yesh in `changed_theft`, per own words, maskana) [where change is act]; `p_tosafot_lulav` (ein in `stolen_lulav`, per own words, maskana) [plain-text condition, not read: 'only cut from the ground']; `p_tosafot_name` (ein in `name_only`, per own words, contested) [where change is name]; `p_tosafot_palm` (ein in `palm`, per own words, maskana) [plain-text condition, not read: 'only felled']; `p_tosafot_planed` (split in `planed_wood`, per own words, contested) [yesh where name is changed; ein where name is same]; `p_tosafot_rev` (split in `reversible`, per own words, maskana) [yesh where law is enactment, change is act; ein where law is torah, change is act]; `p_tosafot_white` (yesh in `whitened_wool`, per own words, maskana).

Sources: Tosafot on Sukkah 30b:4:1; Tosafot on Bava Kamma 96b:4:1; Tosafot on Bava Kamma 66b:6:1; Tosafot on Bava Kamma 66b:14:1; Tosafot on Bava Kamma 96a:8:1; Tosafot on Bava Kamma 93b:9:1; Tosafot on Sukkah 30b:5:1.

### Tosafot, plain reading, taking the alternative `p_tosafot_planed`, taking the alternative `p_tosafot_name_sukkah`

Frame `tosafot/plain #p_tosafot_planed #p_tosafot_name_sukkah`. 9 rows count, 35 clashing pairs. Features named in its rows' conditions: `change`, `returns`, `name`, `law`.
Under those features: fits if filled: `bricks_coins.law` = enactment, `changed_theft.law` = enactment, `palm.law` = torah, `planed_wood.law` = torah, `stolen_lulav.law` = torah, `stolen_lulav.returns` = returns, `whitened_wool.law` = enactment.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns, name, law}: fits if filled (9 values): `aged_animal.law` = enactment, `bricks_coins.law` = enactment, `changed_theft.law` = enactment, `name_only.law` = torah, `palm.law` = torah, `planed_wood.law` = torah, `stolen_lulav.law` = torah, `stolen_lulav.returns` = returns, `whitened_wool.law` = enactment

Rows: `p_tosafot_aged` (yesh in `aged_animal`, per own words, maskana); `p_tosafot_cup` (yesh in `bricks_coins`, per own words, maskana) [where returns is returns]; `p_tosafot_general` (yesh in `changed_theft`, per own words, maskana) [where change is act]; `p_tosafot_lulav` (ein in `stolen_lulav`, per own words, maskana) [plain-text condition, not read: 'only cut from the ground']; `p_tosafot_name_sukkah` (split in `name_only`, per own words, contested) [yesh where returns is stays, change is name; ein where returns is returns, change is name]; `p_tosafot_palm` (ein in `palm`, per own words, maskana) [plain-text condition, not read: 'only felled']; `p_tosafot_planed` (split in `planed_wood`, per own words, contested) [yesh where name is changed; ein where name is same]; `p_tosafot_rev` (split in `reversible`, per own words, maskana) [yesh where law is enactment, change is act; ein where law is torah, change is act]; `p_tosafot_white` (yesh in `whitened_wool`, per own words, maskana).

Sources: Tosafot on Sukkah 30b:4:1; Tosafot on Bava Kamma 96b:4:1; Tosafot on Bava Kamma 66b:6:1; Tosafot on Sukkah 30b:5:1; Tosafot on Bava Kamma 96a:8:1; Tosafot on Bava Kamma 93b:9:1.

### Tosafot, plain reading, taking the alternative `p_tosafot_planed_sukkah`, taking the alternative `p_tosafot_name`

Frame `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name`. 9 rows count, 24 clashing pairs. Features named in its rows' conditions: `change`, `returns`, `law`.
Under those features: fits if filled: `bricks_coins.law` = enactment, `changed_theft.law` = enactment, `palm.law` = torah, `planed_wood.law` = enactment, `stolen_lulav.law` = torah, `whitened_wool.law` = enactment.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {law}: fits if filled (8 values): `aged_animal.law` = enactment, `bricks_coins.law` = enactment, `changed_theft.law` = enactment, `name_only.law` = torah, `palm.law` = torah, `planed_wood.law` = enactment, `stolen_lulav.law` = torah, `whitened_wool.law` = enactment

Rows: `p_tosafot_aged` (yesh in `aged_animal`, per own words, maskana); `p_tosafot_cup` (yesh in `bricks_coins`, per own words, maskana) [where returns is returns]; `p_tosafot_general` (yesh in `changed_theft`, per own words, maskana) [where change is act]; `p_tosafot_lulav` (ein in `stolen_lulav`, per own words, maskana) [plain-text condition, not read: 'only cut from the ground']; `p_tosafot_name` (ein in `name_only`, per own words, contested) [where change is name]; `p_tosafot_palm` (ein in `palm`, per own words, maskana) [plain-text condition, not read: 'only felled']; `p_tosafot_planed_sukkah` (yesh in `planed_wood`, per own words, contested); `p_tosafot_rev` (split in `reversible`, per own words, maskana) [yesh where law is enactment, change is act; ein where law is torah, change is act]; `p_tosafot_white` (yesh in `whitened_wool`, per own words, maskana).

Sources: Tosafot on Sukkah 30b:4:1; Tosafot on Bava Kamma 96b:4:1; Tosafot on Bava Kamma 66b:6:1; Tosafot on Bava Kamma 66b:14:1; Tosafot on Bava Kamma 96a:8:1; Tosafot on Sukkah 30b:5:1.

### Tosafot, plain reading, taking the alternative `p_tosafot_planed_sukkah`, taking the alternative `p_tosafot_name_sukkah`

Frame `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name_sukkah`. 9 rows count, 28 clashing pairs. Features named in its rows' conditions: `change`, `returns`, `law`.
Under those features: fits if filled: `bricks_coins.law` = enactment, `changed_theft.law` = enactment, `palm.law` = torah, `planed_wood.law` = enactment, `stolen_lulav.law` = torah, `whitened_wool.law` = enactment.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns, law}: fits if filled (10 values): `aged_animal.law` = torah, `bricks_coins.law` = enactment, `changed_theft.law` = torah, `changed_theft.returns` = stays, `name_only.law` = torah, `palm.law` = enactment, `planed_wood.law` = torah, `stolen_lulav.law` = torah, `stolen_lulav.returns` = returns, `whitened_wool.law` = torah

Rows: `p_tosafot_aged` (yesh in `aged_animal`, per own words, maskana); `p_tosafot_cup` (yesh in `bricks_coins`, per own words, maskana) [where returns is returns]; `p_tosafot_general` (yesh in `changed_theft`, per own words, maskana) [where change is act]; `p_tosafot_lulav` (ein in `stolen_lulav`, per own words, maskana) [plain-text condition, not read: 'only cut from the ground']; `p_tosafot_name_sukkah` (split in `name_only`, per own words, contested) [yesh where returns is stays, change is name; ein where returns is returns, change is name]; `p_tosafot_palm` (ein in `palm`, per own words, maskana) [plain-text condition, not read: 'only felled']; `p_tosafot_planed_sukkah` (yesh in `planed_wood`, per own words, contested); `p_tosafot_rev` (split in `reversible`, per own words, maskana) [yesh where law is enactment, change is act; ein where law is torah, change is act]; `p_tosafot_white` (yesh in `whitened_wool`, per own words, maskana).

Sources: Tosafot on Sukkah 30b:4:1; Tosafot on Bava Kamma 96b:4:1; Tosafot on Bava Kamma 66b:6:1; Tosafot on Sukkah 30b:5:1; Tosafot on Bava Kamma 96a:8:1.

### Tur (R. Yaakov b. Asher), plain reading

Frame `tur/plain`. 15 rows count, 66 clashing pairs. Features named in its rows' conditions: `returns`, `name`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {returns, name, law}: fits if filled (15 values): `bricks_coins.law` = enactment, `changed_theft.law` = enactment, `changed_theft.name` = changed, `coins_melted.name` = changed, `dyed_fleece.law` = torah, `dyed_wool.law` = torah, `lamb_ram.name` = changed, `palm.law` = enactment, `planed_wood.law` = enactment, `reversible.law` = enactment, `shorn_ewe.law` = torah, `thread_garment.law` = torah, `whitened_fleece.law` = enactment, `whitened_fleece.name` = same, `whitened_wool.law` = torah

Rows: `p_tur_beams` (yesh in `palm_beams`, per own words, maskana); `p_tur_bricks` (ein in `bricks_coins`, per own words, maskana) [where returns is returns]; `p_tur_dye` (yesh in `dyed_fleece`, per own words, maskana); `p_tur_dyed` (yesh in `dyed_wool`, per own words, maskana) [where returns is stays]; `p_tur_ewe` (yesh in `shorn_ewe`, per own words, maskana); `p_tur_fleece` (ein in `whitened_fleece`, per own words, maskana) [plain-text condition, not read: 'only whitened, not dyed']; `p_tur_general` (split in `changed_theft`, per own words, maskana) [yesh where returns is stays; ein where returns is returns]; `p_tur_lamb` (yesh in `lamb_ram`, per own words, maskana) [where returns is stays]; `p_tur_lulav` (yesh in `lulav_leaves`, per own words, maskana); `p_tur_melted` (yesh in `coins_melted`, per own words, maskana); `p_tur_palm` (ein in `palm`, per own words, maskana) [where name is same]; `p_tur_planed` (split in `planed_wood`, per own words, maskana) [yesh where name is changed; ein where name is same]; `p_tur_rev` (ein in `reversible`, per own words, maskana) [where returns is returns]; `p_tur_thread` (yesh in `thread_garment`, per own words, maskana); `p_tur_white` (yesh in `whitened_wool`, per own words, maskana) [plain-text condition, not read: 'where he whitened it with sulphur'].

Sources: Tur, Choshen Mishpat 360:4; Tur, Yoreh Deah 333:1; Tur, Choshen Mishpat 354:1; Tur, Choshen Mishpat 360:3; Tur, Choshen Mishpat 353:1; Tur, Choshen Mishpat 353:2.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `whitened_wool.law` | torah | 12 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `rema/plain`, `rema/magen_avraham`, `rema/sma`, `shulchan_arukh/gra`, `shulchan_arukh/siftei_kohen`, `tosafot/plain #p_tosafot_planed #p_tosafot_name`, `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name_sukkah`, `tur/plain` |
| `planed_wood.law` | enactment | 10 | `meiri/plain`, `rema/plain`, `rema/magen_avraham`, `rema/sma`, `shulchan_arukh/plain`, `shulchan_arukh/siftei_kohen`, `shulchan_arukh/sma`, `tosafot/plain #p_tosafot_planed #p_tosafot_name`, `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name`, `tur/plain` |
| `dyed_wool.law` | torah | 9 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `rema/plain`, `rema/magen_avraham`, `rema/sma`, `shulchan_arukh/siftei_kohen`, `tur/plain` |
| `palm.law` | enactment | 9 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `shulchan_arukh/gra`, `shulchan_arukh/siftei_kohen`, `tosafot/plain #p_tosafot_planed #p_tosafot_name`, `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name_sukkah`, `tur/plain` |
| `aged_animal.law` | torah | 8 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `shulchan_arukh/gra`, `shulchan_arukh/siftei_kohen`, `tosafot/plain #p_tosafot_planed #p_tosafot_name`, `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name_sukkah` |
| `changed_theft.law` | torah | 7 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `shulchan_arukh/gra`, `tosafot/plain #p_tosafot_planed #p_tosafot_name`, `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name_sukkah` |
| `planed_wood.law` | torah | 7 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `shulchan_arukh/gra`, `tosafot/plain #p_tosafot_planed #p_tosafot_name_sukkah`, `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name_sukkah` |
| `bricks_coins.law` | torah | 6 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `shulchan_arukh/gra`, `tosafot/plain #p_tosafot_planed #p_tosafot_name` |
| `changed_theft.law` | enactment | 6 | `meiri/plain`, `shulchan_arukh/plain`, `shulchan_arukh/sma`, `tosafot/plain #p_tosafot_planed #p_tosafot_name_sukkah`, `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name`, `tur/plain` |
| `dyed_fleece.returns` | stays | 6 | `r_yochanan/r_yaakov_bk_94b`, `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `shulchan_arukh/siftei_kohen` |
| `dyed_wool.returns` | stays | 6 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `shulchan_arukh/plain`, `shulchan_arukh/siftei_kohen` |
| `lamb_ram.name` | changed | 6 | `rashba/plain`, `rema/plain`, `rema/magen_avraham`, `rema/sma`, `shulchan_arukh/siftei_kohen`, `tur/plain` |
| `shorn_ewe.returns` | returns | 6 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/siftei_kohen`, `shulchan_arukh/sma` |
| `wasted_beyond.law` | torah | 6 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `shulchan_arukh/gra`, `shulchan_arukh/siftei_kohen` |
| `whitened_fleece.law` | enactment | 6 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `shulchan_arukh/siftei_kohen`, `tur/plain` |
| `aged_animal.law` | enactment | 5 | `meiri/plain`, `shulchan_arukh/plain`, `shulchan_arukh/sma`, `tosafot/plain #p_tosafot_planed #p_tosafot_name_sukkah`, `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name` |
| `bricks_coins.law` | enactment | 5 | `meiri/plain`, `tosafot/plain #p_tosafot_planed #p_tosafot_name_sukkah`, `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name`, `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name_sukkah`, `tur/plain` |
| `coins_melted.law` | torah | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `shulchan_arukh/gra` |
| `dyed_fleece.law` | torah | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `tur/plain` |
| `lamb_ram.law` | torah | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `shulchan_arukh/gra` |
| `lulav_leaves.law` | torah | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `shulchan_arukh/gra` |
| `palm.law` | torah | 5 | `meiri/plain`, `shulchan_arukh/plain`, `shulchan_arukh/sma`, `tosafot/plain #p_tosafot_planed #p_tosafot_name_sukkah`, `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name` |
| `palm_beams.law` | torah | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `shulchan_arukh/gra` |
| `reversible.law` | enactment | 5 | `meiri/plain`, `rema/plain`, `rema/magen_avraham`, `rema/sma`, `tur/plain` |
| `reversible.law` | torah | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `shulchan_arukh/gra` |
| `reversible.name` | same | 5 | `rema/plain`, `rema/magen_avraham`, `rema/sma`, `l_rambam_thread_rev`, `l_tur_thread_rev` |
| `shorn_ewe.law` | torah | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `tur/plain` |
| `stolen_lulav.law` | torah | 5 | `shulchan_arukh/gra`, `tosafot/plain #p_tosafot_planed #p_tosafot_name`, `tosafot/plain #p_tosafot_planed #p_tosafot_name_sukkah`, `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name`, `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name_sukkah` |
| `stolen_matza.returns` | stays | 5 | `rambam/maggid_mishneh`, `shulchan_arukh/plain`, `shulchan_arukh/gra`, `shulchan_arukh/siftei_kohen`, `shulchan_arukh/sma` |
| `wasted_animal.law` | torah | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `shulchan_arukh/gra` |
| `whitened_wool.law` | enactment | 5 | `meiri/plain`, `shulchan_arukh/plain`, `shulchan_arukh/sma`, `tosafot/plain #p_tosafot_planed #p_tosafot_name_sukkah`, `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name` |
| `wood_vessels.law` | torah | 5 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma`, `shulchan_arukh/gra` |
| `coins_melted.name` | changed | 4 | `rav_papa/plain`, `rosh/plain`, `shulchan_arukh/siftei_kohen`, `tur/plain` |
| `dyed_wool.law` | enactment | 4 | `meiri/plain`, `shulchan_arukh/plain`, `shulchan_arukh/gra`, `shulchan_arukh/sma` |
| `harlots_hire.law` | torah | 4 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma` |
| `name_only.law` | torah | 4 | `tosafot/plain #p_tosafot_planed #p_tosafot_name`, `tosafot/plain #p_tosafot_planed #p_tosafot_name_sukkah`, `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name`, `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name_sukkah` |
| `stolen_lulav.returns` | stays | 4 | `shulchan_arukh/plain`, `shulchan_arukh/gra`, `shulchan_arukh/siftei_kohen`, `shulchan_arukh/sma` |
| `thread_garment.law` | enactment | 4 | `rambam/plain`, `rambam/kesef_mishneh`, `rambam/maggid_mishneh`, `rambam/sma` |
| `changed_theft.returns` | stays | 3 | `r_yonatan_b_elazar/tosafot #p_yonatan_yesh`, `rava/plain`, `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name_sukkah` |
| `coins_melted.law` | enactment | 3 | `meiri/plain`, `shulchan_arukh/plain`, `shulchan_arukh/sma` |
| `lamb_ram.law` | enactment | 3 | `meiri/plain`, `shulchan_arukh/plain`, `shulchan_arukh/sma` |
| `palm_beams.law` | enactment | 3 | `meiri/plain`, `shulchan_arukh/plain`, `shulchan_arukh/sma` |
| `reversible.name` | changed | 3 | `rashba/plain`, `rav_yosef/tosafot #p_yosef_name_great`, `tosafot/plain #p_tosafot_planed #p_tosafot_name` |
| `voided_goods.change` | act | 3 | `mishna_bk_96b/rav_huna`, `mishna_bk_96b/rav_yehuda`, `l_huna_wine_coin` |
| `voided_goods.law` | enactment | 3 | `rema/plain`, `rema/magen_avraham`, `rema/sma` |
| `voided_goods.name` | same | 3 | `rema/plain`, `rema/magen_avraham`, `rema/sma` |
| `wasted_beyond.law` | enactment | 3 | `meiri/plain`, `shulchan_arukh/plain`, `shulchan_arukh/sma` |
| `wood_vessels.law` | enactment | 3 | `meiri/plain`, `shulchan_arukh/plain`, `shulchan_arukh/sma` |
| `bricks_coins.name` | same | 2 | `rav_papa/plain`, `tosafot/plain #p_tosafot_planed #p_tosafot_name` |
| `changed_theft.name` | changed | 2 | `shulchan_arukh/siftei_kohen`, `tur/plain` |
| `lulav_leaves.law` | enactment | 2 | `shulchan_arukh/plain`, `shulchan_arukh/sma` |
| `stolen_lulav.law` | enactment | 2 | `shulchan_arukh/plain`, `shulchan_arukh/sma` |
| `stolen_lulav.name` | changed | 2 | `shulchan_arukh/siftei_kohen`, `tosafot/plain #p_tosafot_planed #p_tosafot_name` |
| `stolen_lulav.returns` | returns | 2 | `tosafot/plain #p_tosafot_planed #p_tosafot_name_sukkah`, `tosafot/plain #p_tosafot_planed_sukkah #p_tosafot_name_sukkah` |
| `stolen_matza.law` | enactment | 2 | `shulchan_arukh/plain`, `shulchan_arukh/sma` |
| `stolen_matza.law` | torah | 2 | `rambam/maggid_mishneh`, `shulchan_arukh/gra` |
| `thread_garment.law` | torah | 2 | `meiri/plain`, `tur/plain` |
| `thread_garment.name` | changed | 2 | `l_rambam_thread_rev`, `l_tur_thread_rev` |
| `whitened_fleece.name` | same | 2 | `shulchan_arukh/siftei_kohen`, `tur/plain` |
| `agent_grain.change` | name | 1 | `rosh/plain` |
| `agent_grain.returns` | returns | 1 | `rif/plain` |
| `beam.change` | itself | 1 | `rav_yosef/tosafot #p_yosef_name_alone` |
| `bricks_coins.name` | changed | 1 | `rashba/plain` |
| `changed_theft.name` | same | 1 | `tosafot/plain #p_tosafot_planed #p_tosafot_name` |
| `dyed_fleece.law` | enactment | 1 | `meiri/plain` |
| `dyed_fleece.name` | changed | 1 | `shulchan_arukh/siftei_kohen` |
| `dyed_fleece.name` | same | 1 | `mishna_chullin_135a/rava` |
| `dyed_wool.returns` | returns | 1 | `rashba/plain` |
| `dyer_colour.returns` | returns | 1 | `rosh/plain` |
| `harlots_hire.law` | enactment | 1 | `meiri/plain` |
| `name_only.law` | enactment | 1 | `meiri/plain` |
| `name_only.returns` | returns | 1 | `meiri/plain` |
| `name_only.returns` | stays | 1 | `rashba/plain` |
| `shorn_ewe.change` | itself | 1 | `rosh/plain` |
| `shorn_ewe.law` | enactment | 1 | `shulchan_arukh/gra` |
| `shorn_ewe.name` | changed | 1 | `rema/sma` |
| `shorn_ewe.returns` | stays | 1 | `shulchan_arukh/gra` |
| `stolen_challah.law` | enactment | 1 | `meiri/plain` |
| `stolen_challah.returns` | stays | 1 | `meiri/plain` |
| `stolen_matza.name` | changed | 1 | `shulchan_arukh/siftei_kohen` |
| `tzitzit_wool.name` | changed | 1 | `rema/magen_avraham` |
| `voided_goods.change` | name | 1 | `rosh/plain` |
| `wasted_animal.law` | enactment | 1 | `meiri/plain` |
| `whitened_fleece.law` | torah | 1 | `meiri/plain` |
| `whitened_fleece.name` | changed | 1 | `mishna_chullin_135a/rava` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_lamb_name_zeira` (ein in `lamb_ram`, per R. Zeira, deflected) [plain-text condition, not read: 'by a change of name'] in `baraita_bk_65b/r_zeira` (the reading names no feature, so tested on the whole schema: `field`, `change`, `returns`, `name`, `law`): fits with the other rows of that reading. Sources: Bava Kamma 65b:16; Bava Kamma 65b:13.
- `p_meir_aged` (yesh in `aged_animal`, per the Gemara, deflected) in `r_meir/plain` (the reading names no feature, so tested on the whole schema: `field`, `change`, `returns`, `name`, `law`): fits with the other rows of that reading. Sources: Bava Kamma 95a:7; Bava Kamma 95a:6.
- `p_mishna_planed_stam` (ein in `planed_wood`, per the Gemara, deflected) [plain-text condition, not read: 'planed only, not made into vessels'] in `mishna_bk_93b/plain` (the reading names no feature, so tested on the whole schema: `field`, `change`, `returns`, `name`, `law`): fits with the other rows of that reading. Sources: Bava Kamma 93b:4.
- `p_pipe_name` (ein in `pipe`, per the Gemara, deflected) [plain-text condition, not read: 'by a change of name'] in `baraita_pipe_bk_67a/plain` (the reading names no feature, so tested on the whole schema: `field`, `change`, `returns`, `name`, `law`): fits with the other rows of that reading. Sources: Bava Kamma 67a:5; Bava Kamma 67a:3.
- `p_yochanan_general` (ein in `changed_theft`, per own words, hava_amina) [where law is torah] in `r_yochanan/plain` (tested on the features that reading names: `law`): conflicts with that reading unless unknown values are filled: `dyed_fleece.law` = enactment. Sources: Bava Kamma 94b:2.
- `p_yochanan_lamb` (yesh in `lamb_ram`, per own words, rejected) in `r_yochanan/plain` (the reading names no feature, so tested on the whole schema: `field`, `change`, `returns`, `name`, `law`): fits with the other rows of that reading. Sources: Bava Kamma 96b:14.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'a change for the young and the fleece themselves, and not for the body of the animal': `p_ramban_ewe`.
- 'a coin voided by the kingdom counts as cracked; one voided in one province and still current in another does not': `p_mishna_void_yehuda`, `p_rambam_void`, `p_meiri_void`, `p_sa_void`.
- 'a great change of name acquires alone, a small one only with despair': `p_yosef_name_great`.
- 'a proper change of name (a lamb into a ram) acquires alone; a weak one only with despair': `p_rosh_name`.
- 'acquires where he wanted the grain to eat, not where he wanted it for trade': `p_meir_agent_elazar`.
- 'as to a change of name': `p_lamb_name_rava`.
- 'beaten and whitened': `p_rambam_white`.
- 'before despair; he does not count birth or shearing as a change': `p_rambam_ewe`, `p_sa_ewe`.
- 'by Rashi, where it was combed and not only beaten by hand': `p_shimon_white_rava`.
- 'by Rashi, where the wool was only beaten by hand': `p_mishna_fleece_rava`.
- 'by a change of name': `p_lamb_name_zeira`, `p_pipe_name`.
- 'for a coin voided by the kingdom': `p_rosh_void`, `p_rema_void`.
- 'for a coin voided by the kingdom, which has not itself changed': `p_mishna_void_huna`.
- 'for fruit and wine, whose taste and smell changed': `p_mishna_wine`.
- 'for impure terumah, where the loss does not show': `p_mishna_terumah`.
- 'for robbery, from the verse': `p_rava_temurah_robbery`.
- 'for the cracked coin, a change that shows': `p_mishna_cracked`.
- 'only cut from the ground': `p_tosafot_lulav`.
- 'only felled': `p_tosafot_palm`.
- 'only whitened, not dyed': `p_chachamim_fleece`, `p_mishna_fleece_abaye`, `p_rambam_fleece`, `p_tur_fleece`.
- 'only whitened, which does nothing to the body of the wool': `p_sa_fleece`.
- 'planed only, not made into vessels': `p_mishna_planed_stam`.
- 'where he whitened it with sulphur': `p_tur_white`.
- 'where it was treated with sulphur': `p_baraita_white_chiya`.
- 'where it was washed and not treated with sulphur': `p_mishna_fleece_chiya`.
- 'whitening with sulphur is a change; beating, combing or washing is not': `p_rosh_white`.
