# Logic check for חצי שיעור (`chatzi_shiur`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `ban`, what is forbidden (food: eating a forbidden food; fast: eating on Yom Kippur; benefit: benefit from a forbidden thing (איסורי הנאה); keeping: keeping chametz in the house; labour: labour on Shabbat; money: taking another's money; own_oath: what he forbade himself by an oath), `joins`, will the bit join up to a full measure (חזי לאיצטרופי) (completes: he means to complete the measure; not_meant: he shows that he does not mean to complete it; cannot: it cannot join, since the bites are too far apart), `form`, is the forbidden thing by itself (plain: by itself (בעין); mixed: in a mixture (תערובת)), `once_permitted`, was it ever permitted (היתה לו שעת היתר) (yes: yes, before its time came; no: no, never).
Rows the text only raises (certainty: possible), left out of every reading: `p_tzvi_verse_eating`, `p_tzvi_verse_act`, `p_fat_creature`, `p_tzvi_labour_eating`, `p_tzvi_labour_act`, `p_tzvi_keeping_clear`, `p_tzvi_keeping_eating`, `p_tzvi_keeping_act`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

None.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_contradicts_meiri_yk__meiri_oath`** (Meiri (R. Menachem HaMeiri); raised by the Gemara; outcome answered): `p_meiri_yk` (yesh in `yom_kippur_eating`, per own words, maskana) vs `p_meiri_oath` (ein in `oath_on_half`, per own words, maskana) [where joins is not_meant]. The map records an answer. Features: recorded case values part the two ends on `ban`, which no row in these readings names. A proposed distinction: the checker's question, not the Gemara's answer. In the whole reading of `p_meiri_yk`, {ban} fits as recorded. In the whole reading of `p_meiri_oath`, {ban} fits as recorded. Recorded answer: The Torah forbids it because it is fit to join. His oath shows that he does not mean to join it. The Meiri adds that the discussion in Yoma still points to the first view, and explains it as only the way of the discussion. Sources: Meiri on Yoma 73b:6; Meiri on Shevuot 21b:2.
- **`l_contradicts_ran_oath__ran_oath_first`** (Ran (R. Nissim of Gerona); raised by Mishneh LaMelech (R. Yehudah Rosanes); outcome answered): `p_ran_oath` (yesh in `oath_not_to_eat`, per own words, maskana) vs `p_ran_oath_first` (ein in `oath_not_to_eat`, per Mishneh LaMelech (R. Yehudah Rosanes), reversed) [where ban is own_oath]. One end is dropped in the map (`p_ran_oath_first`). Put back into its reading, `p_ran_oath_first` conflicts with that reading unless unknown values are filled (tested on the features that reading names). Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: He changed his mind. Sources: Mishneh LaMelech on Mishneh Torah, Oaths 4:1:1; Ran on Shevuot 9a:2.
- **`l_contradicts_rl_yk_bavli__rl_oath`** (Reish Lakish; raised by the Gemara; outcome answered): `p_rl_yk_bavli` (ein in `yom_kippur_eating`, per the Gemara, maskana) vs `p_rl_oath` (ein in `oath_on_half`, per the Gemara, maskana) [plain-text condition, not read: 'Since the Torah permits it, the oath takes hold, even though the Sages forbid it.']. The map records an answer. Features: the two ends do not clash as stances. Recorded answer: What the Torah permits can still be sworn about, though the Sages forbid it. The oath of testimony is no proof against this. There a gambler is exempt because he cannot give testimony at all. Sources: Yoma 73b:18; Yoma 73b:17; Yoma 74a:2.
- **`l_contradicts_tur_loaf__tur_oath`** (Tur (R. Yaakov b. Asher); raised by Shach (R. Shabtai HaKohen); outcome open): `p_tur_loaf` (yesh in `oath_whole_loaf`, per Bach (Bayit Chadash, R. Yoel Sirkis), maskana) vs `p_tur_oath` (yesh in `oath_on_half`, per Bach (Bayit Chadash, R. Yoel Sirkis), contested) [plain-text condition, not read: 'The oath does not take hold, since a half measure is already forbidden.']. The map records it as left standing (teyuvta, open or teiku). Features: the two ends do not clash as stances. Recorded answer: Both rows are the Bach's readings of the Tur. The Shach leaves the question for study. The Mishneh LaMelech asks it too, and says that the Bach's reading of the oath on a half measure is not forced, but that he still needs to settle the matter. Sources: Siftei Kohen on Shulchan Arukh, Yoreh De'ah 238:12:1; Tur, Yoreh Deah 238:1; Mishneh LaMelech on Mishneh Torah, Oaths 4:1:1.

## 3. Readings with clashing rows

7 readings with rows whose stances clash; 58 hold one stance throughout (or have one row).

### Maharalnach (R. Levi ibn Chaviv), as Mishneh LaMelech (R. Yehudah Rosanes) reads it

Frame `maharalnach/mishneh_lamelech`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {form}: fits if filled (1 value): `chametz_eve.form` = mixed
- {joins}: fits if filled (2 values): `chametz_eating.joins` = cannot, `chametz_eve.joins` = completes

Rows: `p_maharalnach_chametz` (yesh in `chametz_eating`, per Mishneh LaMelech (R. Yehudah Rosanes), maskana) [plain-text condition, not read: 'Only because chametz on Pesach has its own verse. It cannot be learned from fat, which was never permitted.']; `p_maharalnach_eve` (ein in `chametz_eve`, per Mishneh LaMelech (R. Yehudah Rosanes), maskana) [plain-text condition, not read: 'Chametz was once permitted, so the rule of half measures does not reach it from fat, and the special verse is only for Pesach itself.'].

Sources: Mishneh LaMelech on Mishneh Torah, Leavened and Unleavened Bread 1:7:1.

### Meiri (R. Menachem HaMeiri), plain reading

Frame `meiri/plain`. 5 rows count, 6 clashing pairs. Features named in its rows' conditions: `joins`.
Under those features: fits if filled: `oath_to_eat_half.joins` = completes, `selecting_shabbat.joins` = cannot, `yom_kippur_eating.joins` = cannot.
Plain-text splits it cannot place: `p_meiri_permitted`, `p_meiri_taste`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {joins}: fits if filled (3 values): `oath_to_eat_half.joins` = completes, `selecting_shabbat.joins` = cannot, `yom_kippur_eating.joins` = cannot
- {ban}: fits as recorded
- {form}: fits if filled (5 values): `oath_on_half.form` = plain, `oath_to_eat_half.form` = plain, `selecting_shabbat.form` = mixed, `sick_yom_kippur.form` = mixed, `yom_kippur_eating.form` = mixed
- {once_permitted}: fits if filled (5 values): `oath_on_half.once_permitted` = yes, `oath_to_eat_half.once_permitted` = yes, `selecting_shabbat.once_permitted` = no, `sick_yom_kippur.once_permitted` = no, `yom_kippur_eating.once_permitted` = no

Rows: `p_meiri_oath` (ein in `oath_on_half`, per own words, maskana) [where joins is not_meant]; `p_meiri_oath_eat` (ein in `oath_to_eat_half`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'The oath takes hold, but he is told to sit and not to carry it out.']; `p_meiri_selecting` (yesh in `selecting_shabbat`, per own words, maskana); `p_meiri_sick` (yesh in `sick_yom_kippur`, per own words, maskana) *(model-inferred)*; `p_meiri_yk` (yesh in `yom_kippur_eating`, per own words, maskana).

Sources: Meiri on Yoma 73b:6; Meiri on Shevuot 21b:2; Meiri on Shabbat 74a:2; Meiri on Yoma 82a:23.

### Mishneh LaMelech (R. Yehudah Rosanes), plain reading

Frame `mishneh_lamelech/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `ban`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {joins}: fits if filled (3 values): `less_labour.joins` = completes, `oath_not_to_eat.joins` = cannot, `oath_whole_loaf.joins` = completes
- {form}: fits if filled (3 values): `less_labour.form` = plain, `oath_not_to_eat.form` = mixed, `oath_whole_loaf.form` = plain
- {once_permitted}: fits if filled (3 values): `less_labour.once_permitted` = yes, `oath_not_to_eat.once_permitted` = no, `oath_whole_loaf.once_permitted` = yes

Rows: `p_mlm_labour` (yesh in `less_labour`, per own words, maskana); `p_mlm_loaf` (yesh in `oath_whole_loaf`, per own words, maskana) [plain-text condition, not read: 'Only by the view that an oath can take hold on a half measure.']; `p_mlm_oath_self` (safek in `oath_not_to_eat`, per own words, maskana) *(model-inferred)* [where ban is own_oath].

Sources: Mishneh LaMelech on Mishneh Torah, Sabbath 18:1:1; Mishneh LaMelech on Mishneh Torah, Oaths 4:1:1.

### R. Yochanan, as Meiri (R. Menachem HaMeiri) reads it

Frame `r_yochanan/meiri`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `joins`.
Under those features: fits if filled: `general_rule.joins` = cannot.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {joins}: fits if filled (1 value): `general_rule.joins` = cannot
- {form}: fits if filled (2 values): `general_rule.form` = plain, `oath_on_half.form` = mixed
- {once_permitted}: fits if filled (2 values): `general_rule.once_permitted` = yes, `oath_on_half.once_permitted` = no

Rows: `p_yochanan_general` (yesh in `general_rule`, per own words, maskana); `p_yochanan_oath_meiri` (ein in `oath_on_half`, per Meiri (R. Menachem HaMeiri), contested) [where joins is not_meant].

Sources: Yoma 74a:7; Meiri on Yoma 73b:6.

### Rashba (R. Shlomo b. Aderet), as Mishneh LaMelech (R. Yehudah Rosanes) reads it

Frame `rashba/mishneh_lamelech`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `ban`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {ban}: fits as recorded
- {joins}: fits if filled (3 values): `general_rule.joins` = cannot, `oath_on_half.joins` = cannot, `oath_whole_loaf.joins` = completes
- {form}: fits if filled (3 values): `general_rule.form` = mixed, `oath_on_half.form` = mixed, `oath_whole_loaf.form` = plain
- {once_permitted}: fits if filled (3 values): `general_rule.once_permitted` = no, `oath_on_half.once_permitted` = no, `oath_whole_loaf.once_permitted` = yes

Rows: `p_rashba_general` (yesh in `general_rule`, per own words, maskana); `p_rashba_loaf` (ein in `oath_whole_loaf`, per Mishneh LaMelech (R. Yehudah Rosanes), maskana) [where ban is own_oath]; `p_rashba_oath` (yesh in `oath_on_half`, per Mishneh LaMelech (R. Yehudah Rosanes), maskana) [plain-text condition, not read: 'No oath takes hold on a half measure, since the Torah already forbids it.'].

Sources: Rashba on Shabbat 91a:5; Mishneh LaMelech on Mishneh Torah, Oaths 4:1:1.

### Reish Lakish, as Penei Moshe (R. Moshe Margolies) reads it

Frame `reish_lakish/penei_moshe`. 6 rows count, 9 clashing pairs. Features named in its rows' conditions: `ban`, `joins`.
Under those features: fits if filled: `general_rule.joins` = cannot, `oath_on_half.joins` = cannot, `oath_to_eat_half.joins` = cannot.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {joins}: fits if filled (5 values): `forbidden_benefit.joins` = completes, `general_rule.joins` = cannot, `oath_on_half.joins` = cannot, `oath_to_eat_half.joins` = cannot, `yom_kippur_eating.joins` = completes
- {form}: fits if filled (6 values): `forbidden_benefit.form` = mixed, `general_rule.form` = plain, `intends_to_finish.form` = mixed, `oath_on_half.form` = plain, `oath_to_eat_half.form` = plain, `yom_kippur_eating.form` = mixed
- {once_permitted}: fits if filled (6 values): `forbidden_benefit.once_permitted` = no, `general_rule.once_permitted` = yes, `intends_to_finish.once_permitted` = no, `oath_on_half.once_permitted` = yes, `oath_to_eat_half.once_permitted` = yes, `yom_kippur_eating.once_permitted` = no

Rows: `p_rl_benefit` (yesh in `forbidden_benefit`, per Penei Moshe (R. Moshe Margolies), maskana) [where ban is benefit]; `p_rl_finish` (yesh in `intends_to_finish`, per Penei Moshe (R. Moshe Margolies), maskana) *(model-inferred)* [where joins is completes]; `p_rl_general` (ein in `general_rule`, per own words, maskana); `p_rl_oath` (ein in `oath_on_half`, per the Gemara, maskana) [plain-text condition, not read: 'Since the Torah permits it, the oath takes hold, even though the Sages forbid it.']; `p_rl_oath_eat` (ein in `oath_to_eat_half`, per the Gemara, maskana) [plain-text condition, not read: 'The oath is valid both ways, to eat and not to eat.']; `p_rl_yk_yerushalmi` (yesh in `yom_kippur_eating`, per Penei Moshe (R. Moshe Margolies), contested) *(model-inferred)* [where ban is fast].

Sources: Penei Moshe on Jerusalem Talmud Terumot 6:1:4:5; Jerusalem Talmud Terumot 6:1:4; Penei Moshe on Jerusalem Talmud Terumot 6:1:4:6; Yoma 74a:7; Yoma 74a:2; Shevuot 24a:4; Ritva on Shevuot 24a:3.

### Shach (R. Shabtai HaKohen), plain reading

Frame `siftei_kohen/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {ban}: fits as recorded
- {joins}: fits if filled (2 values): `oath_to_eat_half.joins` = cannot, `oath_whole_loaf.joins` = completes
- {form}: fits if filled (2 values): `oath_to_eat_half.form` = mixed, `oath_whole_loaf.form` = plain
- {once_permitted}: fits if filled (2 values): `oath_to_eat_half.once_permitted` = no, `oath_whole_loaf.once_permitted` = yes

Rows: `p_shach_loaf` (ein in `oath_whole_loaf`, per own words, maskana) [plain-text condition, not read: 'It is fully permitted: he swore only about the whole loaf.']; `p_shach_oath_eat` (yesh in `oath_to_eat_half`, per own words, maskana) [plain-text condition, not read: 'He should have the oath released, and not eat.'].

Sources: Siftei Kohen on Shulchan Arukh, Yoreh De'ah 238:12:1; Siftei Kohen on Shulchan Arukh, Yoreh De'ah 238:6:1.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `general_rule.joins` | cannot | 2 | `r_yochanan/meiri`, `reish_lakish/penei_moshe` |
| `chametz_eve.form` | mixed | 1 | `maharalnach/mishneh_lamelech` |
| `forbidden_benefit.joins` | completes | 1 | `reish_lakish/penei_moshe` |
| `less_labour.joins` | completes | 1 | `mishneh_lamelech/plain` |
| `oath_not_to_eat.joins` | cannot | 1 | `mishneh_lamelech/plain` |
| `oath_on_half.joins` | cannot | 1 | `reish_lakish/penei_moshe` |
| `oath_to_eat_half.joins` | cannot | 1 | `reish_lakish/penei_moshe` |
| `oath_to_eat_half.joins` | completes | 1 | `meiri/plain` |
| `oath_whole_loaf.joins` | completes | 1 | `mishneh_lamelech/plain` |
| `selecting_shabbat.joins` | cannot | 1 | `meiri/plain` |
| `yom_kippur_eating.joins` | cannot | 1 | `meiri/plain` |
| `yom_kippur_eating.joins` | completes | 1 | `reish_lakish/penei_moshe` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_chisda_selecting` (ein in `selecting_shabbat`, per own words, rejected) *(model-inferred)* [plain-text condition, not read: 'He permits it outright, not only by Torah law.'] in `rav_chisda/plain` (the reading names no feature, so tested on the whole schema: `ban`, `joins`, `form`, `once_permitted`): fits with the other rows of that reading. Sources: Shabbat 74a:3.
- `p_fat_koy` (ein in `fat_verse`, per the Gemara, deflected) [plain-text condition, not read: 'The verse cannot be a Torah source, for the koy is only a doubt, and no verse is needed for a doubt.'] in `baraita_yoma_74a_fat/plain` (the reading names no feature, so tested on the whole schema: `ban`, `joins`, `form`, `once_permitted`): fits with the other rows of that reading. Sources: Yoma 74a:9.
- `p_ran_oath_first` (ein in `oath_not_to_eat`, per Mishneh LaMelech (R. Yehudah Rosanes), reversed) [where ban is own_oath] in `ran/mishneh_lamelech` (tested on the features that reading names: `ban`): conflicts with that reading unless unknown values are filled: `bites_far_apart.ban` = benefit, `verse_and_reason.ban` = benefit. Sources: Mishneh LaMelech on Mishneh Torah, Oaths 4:1:1.
- `p_rl_yk_permitted` (ein in `yom_kippur_eating`, per Ritva (R. Yom Tov b. Avraham), hava_amina) [plain-text condition, not read: 'At first the Gemara thought that he permits it altogether.'] in `reish_lakish/ritva` (the reading names no feature, so tested on the whole schema: `ban`, `joins`, `form`, `once_permitted`): fits with the other rows of that reading. Sources: Ritva on Yoma 73b:14.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- ''Forbidden' refers to the other afflictions, such as washing and anointing.': `p_mishna_yk_rest`.
- 'A Jew who does it has done something forbidden, but he has not broken 'do not rob'. The Torah says 'and he shall return what he robbed', and only what must be returned is called robbery.': `p_papa_robbery`.
- 'A ban of the Torah without lashes is enough for him to count as already sworn, so an oath about half a measure would not take hold.': `p_yochanan_oath_rashba`.
- 'An oath can take hold against it, since the Torah forbids it only by the added word "any", with no command of its own.': `p_maharalnach_oath_eat`.
- 'An oath not to eat it takes hold. Only an oath to eat it does not.': `p_tosafot_oath_shach`, `p_tosafot_oath_mlm`.
- 'At first the Gemara thought that he permits it altogether.': `p_rl_yk_permitted`.
- 'By his first answer: only bans of eating have the verse 'any fat'.': `p_tzvi_labour_eating`.
- 'By his second answer: wherever he does an act. One who plucks a hair or carries something out does one.': `p_tzvi_labour_act`.
- 'Chametz was once permitted, so the rule of half measures does not reach it from fat, and the special verse is only for Pesach itself.': `p_maharalnach_eve`.
- 'Even for R. Yochanan he may call the smaller amount permitted, since it is only a mere ban and he does not count as sworn.': `p_ashi_seed_tosafot`.
- 'Except what no one minds, such as a splinter from a bundle to pick his teeth.': `p_sa_robbery`.
- 'Feeding in small amounts leaves a ban, but a lighter one, without karet or lashes.': `p_ran_sick`, `p_ramban_sick`.
- 'For him any amount brings lashes, so a crumb is already the full measure and the oath cannot take hold.': `p_shimon_oath`.
- 'For lashes any amount is the full measure. An olive is needed only for an offering.': `p_shimon_any`.
- 'For the same side, by his second answer: he does no act. He only leaves it in his house, and nothing shows that he counts it as something.': `p_tzvi_keeping_act`.
- 'For those who say that it must be cleared away. A bit stuck to a wall is different, for it has become like wood.': `p_tzvi_keeping_clear`.
- 'For those who say that it need not be cleared away, by his first answer: the verse 'any fat' is only for bans of eating.': `p_tzvi_keeping_eating`.
- 'He asks only by the view of Reish Lakish, who says that the Torah permits a half measure. So the question does not show what he himself holds.': `p_ashi_seed_ramban`.
- 'He does not accept that a wider ban can take hold on a thing already forbidden.': `p_shimon_oath_yochanan`.
- 'He forbids robbing any amount by the law of the Torah, and does not name a half measure.': `p_rambam_robbery`.
- 'He gives the measure for lashes: the limb needs an olive, since the verse speaks of eating.': `p_rav_limb`.
- 'He is fully liable, for his words 'I will not eat' take in any amount.': `p_akiva_oath_any`.
- 'He needs the full measure for lashes, like the Sages. Nothing is said of a ban without lashes.': `p_akiva_sages`.
- 'He permits it outright, not only by Torah law.': `p_chisda_selecting`.
- 'He should have the oath released, and not eat.': `p_shach_oath_eat`.
- 'He speaks of benefit taken in an unusual way, and only likens it to a half measure: forbidden by the Torah, with no lashes.': `p_maggid_benefit`.
- 'He swore without naming an amount, and the Mishna follows R. Akiva, for whom such an oath covers any amount.': `p_mishna_oath_rl_akiva`.
- 'He thought that selecting so little is a way of eating and no labour at all.': `p_chisda_selecting_tosafot`.
- 'He was lax about how much is needed to nullify it, because it was less than an olive. He does not say that the Torah permits it.': `p_mar_pot`.
- 'It is a light ban, so the heavier ban of an oath takes hold on it.': `p_yochanan_oath_ritva`, `p_ritva_seed`.
- 'It is fully permitted: he swore only about the whole loaf.': `p_shach_loaf`.
- 'No oath takes hold on a half measure, since the Torah already forbids it.': `p_rashba_oath`.
- 'Noahides do not forgive small sums, so for them less than a perutah is full robbery.': `p_stam_noahide`.
- 'Only a creeping thing is a worry here, and not other forbidden foods. He gives no reason in the gloss.': `p_rema_mouse`.
- 'Only because chametz on Pesach has its own verse. It cannot be learned from fat, which was never permitted.': `p_maharalnach_chametz`.
- 'Only by the view that an oath can take hold on a half measure.': `p_mlm_loaf`.
- 'Only where he does an act, which shows that he counts the bit as something.': `p_tzvi_verse_act`.
- 'Other forbidden foods are nullified by the majority here, since their taste is spoiled. The question is nullification, not a half measure.': `p_shach_mouse`.
- 'Perhaps for him too any amount brings lashes in all the Torah.': `p_akiva_any`.
- 'Since the Torah permits it, the oath takes hold, even though the Sages forbid it.': `p_rl_oath`.
- 'So long as the chametz is not nullified.': `p_ran_mixture`.
- 'The Torah forbids a half measure only when it is eaten alone, with no permitted food mixed in.': `p_some_permitted`.
- 'The Torah forbids it, but he does not count as sworn about it from Sinai, so the oath takes hold.': `p_rambam_oath`, `p_sa_oath`.
- 'The Torah forbids it, but he does not count as sworn about it, so the oath is valid.': `p_rambam_oath_eat`.
- 'The Torah forbids it, but the oath takes hold, since there are no lashes for it.': `p_sa_oath_eat`.
- 'The Torah forbids it, but with no negative or positive command, so he does not count as already sworn.': `p_yochanan_oath_mere`.
- 'The measures were given only to Israel, so for a Noahide any amount is the full measure.': `p_rambam_noahide`.
- 'The oath covers permitted foods together with forbidden ones, and so it takes hold on both.': `p_mishna_oath_yochanan`.
- 'The oath does not take hold, since a half measure is already forbidden.': `p_tur_oath`.
- 'The oath is not valid, since he is already sworn from Sinai not to eat it.': `p_yochanan_oath_eat`.
- 'The oath is not valid.': `p_rashba_oath_eat`, `p_tosafot_oath_eat`.
- 'The oath is valid both ways, to eat and not to eat.': `p_rl_oath_eat`.
- 'The oath takes hold, but he is told to sit and not to carry it out.': `p_meiri_oath_eat`.
- 'The text turns on taste without substance. If there is not an olive of fat in every three eggs of the mixture, even one who eats the whole pot gets only lashes of rebellion.': `p_rambam_taste`.
- 'The verse cannot be a Torah source, for the koy is only a doubt, and no verse is needed for a doubt.': `p_fat_koy`.
- 'Until the forbidden food is nullified in sixty.': `p_rashba_taste`.
- 'yesh for bans of eating, which have the verse 'any fat'; ein for every other ban of the Torah, since that the thing is fit to join is not enough by itself': `p_tzvi_verse_eating`.
- 'yesh where a full measure of the forbidden food fell in and spread, so that he does not eat an olive of it in the time of half a loaf; ein where less than an olive fell in, dissolved and gave its taste': `p_meiri_taste`.
- 'yesh while the forbidden bit is still by itself, though eaten with permitted food; ein once it is no longer by itself, as when a nazir soaks his bread in less than an olive of wine': `p_meiri_permitted`.
- `l_contradicts_ran_oath__ran_oath_first` (no feature parts it). Recorded answer: He changed his mind.
