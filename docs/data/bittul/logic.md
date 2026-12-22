# Logic check for ביטול (`bittul`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `kind`, what it is mixed with (same: its own kind (מין במינו); other: another kind (מין בשאינו מינו); with_other: its own kind and another kind together (מין ומינו ודבר אחר)), `item`, what the item is (ordinary: none of the things below (שאר איסורין); altar: one of two things both offered on the altar (עולין); counted_sometimes: sometimes sold by number (כל שדרכו לימנות); counted_always: always sold by number (את שדרכו לימנות); guest_piece: a piece fit to honour a guest (חתיכה הראויה להתכבד); creature: a creature (בריה); living: a living animal (בעלי חיים); libation_wine: libation wine (יין נסך); tevel: untithed produce (טבל)), `matirin`, can it become permitted (yes: it can become permitted (דבר שיש לו מתירין); no: it cannot become permitted (דבר שאין לו מתירין)), `alike`, which part can become like the other (minority: the smaller part can become like the larger (בטל כמבטל); majority: the larger part can become like the smaller (מבטל כבטל)).
Rows the text only raises (certainty: possible), left out of every reading: `p_chachamim_milk_acha`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

- **R. Yochanan, as Rav Dimi reads it**: `p_yochanan_wine_dimi` (yesh) against `p_yochanan_wine` (ein). Rows: `p_yochanan_wine` (ein in `wine_in_wine`, per own words, maskana) [where kind is same, item is libation_wine]; `p_yochanan_wine_dimi` (yesh in `wine_in_wine`, per Rav Dimi, contested) [plain-text condition, not read: 'forbidden wine poured gradually into permitted wine, even from a barrel']. Sources: Avodah Zarah 73b:13; Avodah Zarah 73b:17; Avodah Zarah 73a:4.
- **R. Yochanan, as Tosafot reads it**: `p_yochanan_wine_dimi_tosafot` (yesh) against `p_yochanan_wine` (ein). Rows: `p_yochanan_wine` (ein in `wine_in_wine`, per own words, maskana) [where kind is same, item is libation_wine]; `p_yochanan_wine_dimi_tosafot` (yesh in `wine_in_wine`, per Tosafot, contested) [plain-text condition, not read: 'forbidden wine poured gradually into permitted wine, while the permitted wine is still sixty times as much']. Sources: Avodah Zarah 73b:13; Avodah Zarah 73b:17; Avodah Zarah 73a:4; Tosafot on Avodah Zarah 73a:4:1.
- **Rashi, plain reading**: `p_rashi_chullin` (ein) against `p_rashi_az` (yesh). Rows: `p_rashi_az` (yesh in `all_prohibitions`, per own words, contested) [where kind is same, item is ordinary]; `p_rashi_chullin` (ein in `all_prohibitions`, per own words, contested) [where kind is same]. Sources: Rashi on Avodah Zarah 66a:8:1; Rashi on Chullin 109a:8:2; Rashi on Pesachim 30a:1:1.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_brine_vs_bull`** (R. Yehuda (bar Ilai); raised by the Gemara; outcome answered): `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat'] vs `p_yehuda_bull_goat` (ein in `bull_goat_blood`, per R. Yochanan, maskana) [where kind is same]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `brine_fish.item` = counted_always (not recorded; other unrecorded values may also part them). Recorded answer: Brine is mere sweat. Sources: Chullin 99b:7; Chullin 99b:6; Menachot 22a:9; Menachot 22b:1.
- **`l_bucket_vs_blood`** (R. Yehuda (bar Ilai); raised by Tosafot; outcome answered): `p_yehuda_bucket_abaye` (yesh in `bucket_purification_water`, per Abaye, contested) vs `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana). The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `bucket_purification_water.alike` = majority (not recorded; other unrecorded values may also part them). Recorded answer: By Tosafot, the Mishna is his teacher's view, that one kind is not nullified, and the baraita his own. Sources: Tosafot on Zevachim 79a:1:2; Zevachim 78b:9; Zevachim 78b:10; Zevachim 78b:11; Zevachim 79a:1; Zevachim 78a:1; Menachot 22a:8.
- **`l_chullin_vs_pieces`** (Baraita, Yevamot 81b; raised by the Gemara; outcome answered): `p_baraita_chullin` (ein in `offering_in_chullin`, per own words, maskana) vs `p_baraita_pieces_rl` (yesh in `offering_pieces`, per R. Chiya b. Rav Huna, maskana) [plain-text condition, not read: 'when the piece dissolved, so that it is no longer counted']. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `offering_in_chullin.matirin` = no, `offering_pieces.matirin` = yes (not recorded; other unrecorded values may also part them). Recorded answer: The impurity in the beginning is rabbinic; the prohibition at the end is Torah law. Sources: Yevamot 82a:4; Yevamot 81b:5; Yevamot 81b:6.
- **`l_handful_vs_chanina`** (R. Yehuda (bar Ilai); raised by the Gemara; outcome answered): `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority] vs `p_yehuda_shechutah_chanina` (yesh in `shechutah_in_nevelah`, per the Gemara, contested) [where alike is majority]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `handful_in_unscooped.item` = altar, `shechutah_in_nevelah.item` = counted_always (not recorded; other unrecorded values may also part them). Recorded answer: The handful is not nullified for another reason, the one R. Zeira gives from burning. Sources: Menachot 23b:16; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Menachot 23b:4; Menachot 23b:6.
- **`l_kometz_vs_bull`** (R. Yehuda (bar Ilai); raised by the Gemara; outcome answered): `p_yehuda_kometz` (yesh in `kometz_oil`, per Rava, maskana) [where kind is with_other] vs `p_yehuda_bull_goat` (ein in `bull_goat_blood`, per R. Yochanan, maskana) [where kind is same]. The map records an answer. Features: recorded case values part the two ends on `kind`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_yehuda_kometz`, {kind} does not fit. In the whole reading of `p_yehuda_bull_goat`, {kind} does not fit. Recorded answer: A third thing is present, the flour. R. Yehuda ignores the same kind and the flour nullifies the oil. Sources: Menachot 22b:8; Menachot 23a:1; Menachot 22a:7; Menachot 22a:9; Menachot 22b:1.
- **`l_rashi_vs_rashi`** (Rashi; raised by Tosafot; outcome open): `p_rashi_chullin` (ein in `all_prohibitions`, per own words, contested) [where kind is same] vs `p_rashi_az` (yesh in `all_prohibitions`, per own words, contested) [where kind is same, item is ordinary]. The map records it as left standing (teyuvta, open or teiku). Features: no feature in the schema parts the two ends under any values. The answer uses a distinction the schema lacks, or is not a distinction between the cases. Recorded answer: Tosafot give no reconciliation. Sources: Tosafot on Pesachim 30a:1:1; Rashi on Chullin 109a:8:2; Rashi on Pesachim 30a:1:1; Rashi on Avodah Zarah 66a:8:1.
- **`l_rava_chametz_vs_all`** (Rava; raised by Tosafot; outcome answered): `p_rava_chametz` (ein in `chametz_pesach`, per own words, maskana) [plain-text condition, not read: 'chametz during Passover'] vs `p_rava_all` (yesh in `all_prohibitions`, per own words, maskana) [where kind is same]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `chametz_pesach.kind` = other (not recorded; other unrecorded values may also part them). Recorded answer: Rava rules like Rav only for chametz, because of its severity. Rabbeinu Tam also says he does not have the words 'in any amount, like Rav'. Sources: Tosafot on Pesachim 30a:1:1; Pesachim 30a:1; Chullin 97b:2; Zevachim 79a:4.
- **`l_rava_vinegar_vs_all`** (Rava; raised by Tosafot; outcome answered): `p_rava_vinegar` (ein in `two_vinegars`, per own words, maskana) [where kind is same] vs `p_rava_all` (yesh in `all_prohibitions`, per own words, maskana) [where kind is same]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `all_prohibitions.item` = counted_always, `two_vinegars.item` = altar (not recorded; other unrecorded values may also part them). Recorded answer: The vinegar and leaven are of tevel or libation wine, which even R. Yochanan forbids in any amount in their own kind. Sources: Tosafot on Pesachim 30a:1:1; Avodah Zarah 66a:8; Chullin 97b:2; Zevachim 79a:4.
- **`l_unscooped_vs_chisda`** (R. Yehuda (bar Ilai); raised by the Gemara; outcome answered): `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority] vs `p_yehuda_nevelah_chisda` (yesh in `nevelah_in_shechutah`, per the Gemara, contested) [where alike is minority]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `nevelah_in_shechutah.item` = counted_always, `unscooped_offerings.item` = altar (not recorded; other unrecorded values may also part them). Recorded answer: The remainder does not nullify for another reason: burning is said of it as of the handful. Sources: Menachot 23b:10; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9; Menachot 23b:4; Menachot 23b:5.
- **`l_yehuda_nevelah_vs_blood`** (R. Yehuda (bar Ilai); raised by Rashi; outcome answered): `p_yehuda_nevelah_chisda` (yesh in `nevelah_in_shechutah`, per the Gemara, contested) [where alike is minority] vs `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana). The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `blood_in_blood.item` = counted_always, `nevelah_in_shechutah.item` = altar (not recorded; other unrecorded values may also part them). Recorded answer: For Rav Chisda, the Mishna in which R. Yehuda denies it does not agree with R. Chiya. For R. Chanina there is no question: sacred blood left overnight loses its sanctity and becomes like non-sacred blood. Sources: Rashi on Menachot 23b:4:1; Menachot 23b:4; Menachot 23b:5; Zevachim 78a:1; Menachot 22a:8.
- **`l_yehuda_nevelah_vs_bull`** (R. Yehuda (bar Ilai); raised by the Gemara; outcome answered): `p_yehuda_nevelah_chisda` (yesh in `nevelah_in_shechutah`, per the Gemara, contested) [where alike is minority] vs `p_yehuda_bull_goat` (ein in `bull_goat_blood`, per R. Yochanan, maskana) [where kind is same]. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `nevelah_in_shechutah.item` = counted_always (not recorded; other unrecorded values may also part them). Recorded answer: R. Yehuda denies nullification in one kind only where one can become like the other. Sources: Menachot 23b:3; Menachot 23b:4; Menachot 23b:5; Menachot 22a:9; Menachot 22b:1.

## 3. Readings with clashing rows

46 readings with rows whose stances clash; 28 hold one stance throughout (or have one row).

### Abaye, plain reading

Frame `abaye/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `kind`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits as recorded
- {item}: fits if filled (1 value): `two_vinegars.item` = altar
- {matirin}: fits if filled (2 values): `new_wine_grapes.matirin` = no, `two_vinegars.matirin` = yes
- {alike}: fits if filled (2 values): `new_wine_grapes.alike` = majority, `two_vinegars.alike` = minority

Rows: `p_abaye_grapes` (ein in `new_wine_grapes`, per own words, maskana) [where kind is same]; `p_abaye_vinegar` (yesh in `two_vinegars`, per own words, maskana) [where kind is other].

Sources: Avodah Zarah 66a:1; Avodah Zarah 66a:2; Avodah Zarah 66a:7.

### Baraita like Rav and Shmuel, Avodah Zarah 73b, plain reading

Frame `baraita_az_73b_rav/plain`. 1 row counts, 1 clashing pair. Features named in its rows' conditions: `kind`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits as recorded

Rows: `p_baraita_like_rav` (split in `all_prohibitions`, per own words, maskana) [yesh where kind is other; ein where kind is same].

Sources: Avodah Zarah 73b:15.

### Baraita like R. Yochanan and Reish Lakish, Avodah Zarah 73b, plain reading

Frame `baraita_az_73b_yochanan/plain`. 1 row counts, 1 clashing pair. Features named in its rows' conditions: `kind`, `item`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits as recorded
- {kind}: fits if filled (1 value): `all_prohibitions.kind` = other

Rows: `p_baraita_like_yochanan` (split in `all_prohibitions`, per own words, maskana) [yesh where item is ordinary; ein where kind is same, item is tevel/libation_wine].

Sources: Avodah Zarah 73b:16.

### Baraita, Yevamot 81b, plain reading

Frame `baraita_yevamot_81b/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {matirin}: fits if filled (2 values): `offering_in_chullin.matirin` = yes, `offering_pieces.matirin` = no
- {alike}: fits if filled (2 values): `offering_in_chullin.alike` = minority, `offering_pieces.alike` = majority

Rows: `p_baraita_chullin` (ein in `offering_in_chullin`, per own words, maskana); `p_baraita_pieces` (yesh in `offering_pieces`, per own words, maskana).

Sources: Yevamot 81b:5; Yevamot 81b:4.

### Baraita, Yevamot 81b, as R. Chiya b. Rav Huna reads it

Frame `baraita_yevamot_81b/r_chiya_b_rav_huna`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {matirin}: fits if filled (2 values): `offering_in_chullin.matirin` = yes, `offering_pieces.matirin` = no
- {alike}: fits if filled (2 values): `offering_in_chullin.alike` = minority, `offering_pieces.alike` = majority

Rows: `p_baraita_chullin` (ein in `offering_in_chullin`, per own words, maskana); `p_baraita_pieces_rl` (yesh in `offering_pieces`, per R. Chiya b. Rav Huna, maskana) [plain-text condition, not read: 'when the piece dissolved, so that it is no longer counted'].

Sources: Yevamot 81b:5; Yevamot 81b:6.

### Baraita, Yevamot 81b, as Rabba reads it

Frame `baraita_yevamot_81b/rabba`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {matirin}: fits if filled (2 values): `offering_in_chullin.matirin` = no, `offering_pieces.matirin` = yes
- {alike}: fits if filled (2 values): `offering_in_chullin.alike` = majority, `offering_pieces.alike` = minority

Rows: `p_baraita_chullin_rabba` (ein in `offering_in_chullin`, per Rabba, contested) [plain-text condition, not read: 'where the prohibition carries karet']; `p_baraita_pieces` (yesh in `offering_pieces`, per own words, maskana).

Sources: Yevamot 82a:7; Yevamot 82a:8; Yevamot 81b:4.

### Baraita, Yevamot 81b, as Rav Shisha b. Rav Idi reads it

Frame `baraita_yevamot_81b/rav_shisha_b_rav_idi`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {matirin}: fits if filled (2 values): `offering_in_chullin.matirin` = no, `offering_pieces.matirin` = yes
- {alike}: fits if filled (2 values): `offering_in_chullin.alike` = majority, `offering_pieces.alike` = minority

Rows: `p_baraita_chullin_shisha` (ein in `offering_in_chullin`, per Rav Shisha b. Rav Idi, maskana) [plain-text condition, not read: 'where the prohibition is Torah law']; `p_baraita_pieces` (yesh in `offering_pieces`, per own words, maskana).

Sources: Yevamot 82a:4; Yevamot 81b:4.

### R. Chanina (bar Chama), plain reading

Frame `r_chanina/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `alike`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {alike}: fits as recorded
- {item}: fits if filled (2 values): `nevelah_in_shechutah.item` = altar, `shechutah_in_nevelah.item` = counted_always
- {matirin}: fits if filled (2 values): `nevelah_in_shechutah.matirin` = no, `shechutah_in_nevelah.matirin` = yes

Rows: `p_chanina_nevelah` (ein in `nevelah_in_shechutah`, per own words, maskana) [where alike is minority]; `p_chanina_shechutah` (yesh in `shechutah_in_nevelah`, per own words, maskana) [where alike is majority].

Sources: Menachot 23a:17; Rashi on Menachot 23a:17:1.

### R. Shimon, plain reading

Frame `r_shimon/plain`. 1 row counts, 1 clashing pair. Features named in its rows' conditions: `kind`, `matirin`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {matirin}: fits as recorded

Rows: `p_shimon_matirin` (split in `tevel`, per own words, maskana) [yesh where matirin is no; ein where matirin is yes, kind is same].

Sources: Nedarim 57b:8; Nedarim 58a:1; Ran on Nedarim 58a:1:3.

### R. Yehuda (bar Ilai), plain reading, within: judged by the nullifier (Rav Chisda)

Frame `r_yehuda/plain [judged by the nullifier (Rav Chisda)]`. 7 rows count, 10 clashing pairs. Features named in its rows' conditions: `kind`, `alike`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (7 values): `blood_in_blood.item` = counted_always, `brine_fish.item` = altar, `handful_in_unscooped.item` = counted_always, `milk_drop.item` = counted_always, `nevelah_in_shechutah.item` = altar, `shechutah_in_nevelah.item` = counted_always, `unscooped_offerings.item` = counted_always
- {matirin}: fits if filled (7 values): `blood_in_blood.matirin` = yes, `brine_fish.matirin` = no, `handful_in_unscooped.matirin` = yes, `milk_drop.matirin` = yes, `nevelah_in_shechutah.matirin` = no, `shechutah_in_nevelah.matirin` = yes, `unscooped_offerings.matirin` = yes

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_nevelah_chisda` (yesh in `nevelah_in_shechutah`, per the Gemara, contested) [where alike is minority]; `p_yehuda_shechutah_chisda` (ein in `shechutah_in_nevelah`, per the Gemara, contested) [where alike is majority]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Chullin 108b:9; Menachot 23b:4; Menachot 23b:5; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yehuda (bar Ilai), plain reading, within: judged by what is nullified (R. Chanina)

Frame `r_yehuda/plain [judged by what is nullified (R. Chanina)]`. 7 rows count, 10 clashing pairs. Features named in its rows' conditions: `kind`, `alike`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (7 values): `blood_in_blood.item` = altar, `brine_fish.item` = counted_always, `handful_in_unscooped.item` = altar, `milk_drop.item` = altar, `nevelah_in_shechutah.item` = altar, `shechutah_in_nevelah.item` = counted_always, `unscooped_offerings.item` = altar
- {matirin}: fits if filled (7 values): `blood_in_blood.matirin` = no, `brine_fish.matirin` = yes, `handful_in_unscooped.matirin` = no, `milk_drop.matirin` = no, `nevelah_in_shechutah.matirin` = no, `shechutah_in_nevelah.matirin` = yes, `unscooped_offerings.matirin` = no

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_nevelah_chanina` (ein in `nevelah_in_shechutah`, per the Gemara, contested) [where alike is minority]; `p_yehuda_shechutah_chanina` (yesh in `shechutah_in_nevelah`, per the Gemara, contested) [where alike is majority]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Chullin 108b:9; Menachot 23b:4; Menachot 23b:6; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yehuda (bar Ilai), plain reading, within: the piece dissolved

Frame `r_yehuda/plain [the piece dissolved]`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `kind`, `alike`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (5 values): `blood_in_blood.item` = counted_always, `brine_fish.item` = altar, `handful_in_unscooped.item` = counted_always, `milk_drop.item` = counted_always, `unscooped_offerings.item` = counted_always
- {matirin}: fits if filled (6 values): `blood_in_blood.matirin` = no, `brine_fish.matirin` = yes, `handful_in_unscooped.matirin` = no, `milk_drop.matirin` = no, `offering_pieces.matirin` = no, `unscooped_offerings.matirin` = no

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_pieces_stam` (ein in `offering_pieces`, per the Gemara, maskana) [where kind is same]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Chullin 108b:9; Yevamot 81b:7; Yevamot 82a:1; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yehuda (bar Ilai), as Abaye reads it, with the rows of judged by the nullifier (Rav Chisda), paired by the checker

Frame `r_yehuda/abaye [judged by the nullifier (Rav Chisda)]`. 9 rows count, 20 clashing pairs. Features named in its rows' conditions: `kind`, `alike`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (9 values): `blood_in_blood.item` = counted_always, `brine_fish.item` = altar, `bucket_purification_water.item` = altar, `handful_in_unscooped.item` = counted_always, `milk_drop.item` = counted_always, `nevelah_in_shechutah.item` = altar, `ram_foreleg.item` = altar, `shechutah_in_nevelah.item` = counted_always, `unscooped_offerings.item` = counted_always
- {matirin}: fits if filled (9 values): `blood_in_blood.matirin` = yes, `brine_fish.matirin` = no, `bucket_purification_water.matirin` = no, `handful_in_unscooped.matirin` = yes, `milk_drop.matirin` = yes, `nevelah_in_shechutah.matirin` = no, `ram_foreleg.matirin` = no, `shechutah_in_nevelah.matirin` = yes, `unscooped_offerings.matirin` = yes

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_bucket_abaye` (yesh in `bucket_purification_water`, per Abaye, contested); `p_yehuda_foreleg` (yesh in `ram_foreleg`, per Abaye, contested) [plain-text condition, not read: 'the nazir's foreleg only, a novelty']; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_nevelah_chisda` (yesh in `nevelah_in_shechutah`, per the Gemara, contested) [where alike is minority]; `p_yehuda_shechutah_chisda` (ein in `shechutah_in_nevelah`, per the Gemara, contested) [where alike is majority]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Zevachim 78b:9; Zevachim 78b:10; Zevachim 78b:11; Zevachim 79a:1; Chullin 98b:6; Chullin 98b:7; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Chullin 108b:9; Menachot 23b:4; Menachot 23b:5; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yehuda (bar Ilai), as Abaye reads it, with the rows of judged by what is nullified (R. Chanina), paired by the checker

Frame `r_yehuda/abaye [judged by what is nullified (R. Chanina)]`. 9 rows count, 20 clashing pairs. Features named in its rows' conditions: `kind`, `alike`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (9 values): `blood_in_blood.item` = counted_always, `brine_fish.item` = altar, `bucket_purification_water.item` = altar, `handful_in_unscooped.item` = counted_always, `milk_drop.item` = counted_always, `nevelah_in_shechutah.item` = counted_always, `ram_foreleg.item` = altar, `shechutah_in_nevelah.item` = altar, `unscooped_offerings.item` = counted_always
- {matirin}: fits if filled (9 values): `blood_in_blood.matirin` = yes, `brine_fish.matirin` = no, `bucket_purification_water.matirin` = no, `handful_in_unscooped.matirin` = yes, `milk_drop.matirin` = yes, `nevelah_in_shechutah.matirin` = yes, `ram_foreleg.matirin` = no, `shechutah_in_nevelah.matirin` = no, `unscooped_offerings.matirin` = yes

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_bucket_abaye` (yesh in `bucket_purification_water`, per Abaye, contested); `p_yehuda_foreleg` (yesh in `ram_foreleg`, per Abaye, contested) [plain-text condition, not read: 'the nazir's foreleg only, a novelty']; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_nevelah_chanina` (ein in `nevelah_in_shechutah`, per the Gemara, contested) [where alike is minority]; `p_yehuda_shechutah_chanina` (yesh in `shechutah_in_nevelah`, per the Gemara, contested) [where alike is majority]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Zevachim 78b:9; Zevachim 78b:10; Zevachim 78b:11; Zevachim 79a:1; Chullin 98b:6; Chullin 98b:7; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Chullin 108b:9; Menachot 23b:4; Menachot 23b:6; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yehuda (bar Ilai), as Abaye reads it, with the rows of the piece dissolved, paired by the checker

Frame `r_yehuda/abaye [the piece dissolved]`. 8 rows count, 15 clashing pairs. Features named in its rows' conditions: `kind`, `alike`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (7 values): `blood_in_blood.item` = counted_always, `brine_fish.item` = altar, `bucket_purification_water.item` = altar, `handful_in_unscooped.item` = counted_always, `milk_drop.item` = counted_always, `ram_foreleg.item` = altar, `unscooped_offerings.item` = counted_always
- {matirin}: fits if filled (8 values): `blood_in_blood.matirin` = yes, `brine_fish.matirin` = no, `bucket_purification_water.matirin` = no, `handful_in_unscooped.matirin` = yes, `milk_drop.matirin` = yes, `offering_pieces.matirin` = yes, `ram_foreleg.matirin` = no, `unscooped_offerings.matirin` = yes

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_bucket_abaye` (yesh in `bucket_purification_water`, per Abaye, contested); `p_yehuda_foreleg` (yesh in `ram_foreleg`, per Abaye, contested) [plain-text condition, not read: 'the nazir's foreleg only, a novelty']; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_pieces_stam` (ein in `offering_pieces`, per the Gemara, maskana) [where kind is same]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Zevachim 78b:9; Zevachim 78b:10; Zevachim 78b:11; Zevachim 79a:1; Chullin 98b:6; Chullin 98b:7; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Chullin 108b:9; Yevamot 81b:7; Yevamot 82a:1; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yehuda (bar Ilai), as R. Yochanan reads it, with the rows of judged by the nullifier (Rav Chisda), paired by the checker

Frame `r_yehuda/r_yochanan [judged by the nullifier (Rav Chisda)]`. 8 rows count, 12 clashing pairs. Features named in its rows' conditions: `kind`, `alike`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (7 values): `blood_in_blood.item` = altar, `brine_fish.item` = counted_always, `handful_in_unscooped.item` = altar, `milk_drop.item` = altar, `nevelah_in_shechutah.item` = counted_always, `shechutah_in_nevelah.item` = altar, `unscooped_offerings.item` = altar
- {matirin}: fits if filled (8 values): `blood_in_blood.matirin` = no, `brine_fish.matirin` = yes, `bull_goat_blood.matirin` = no, `handful_in_unscooped.matirin` = no, `milk_drop.matirin` = no, `nevelah_in_shechutah.matirin` = yes, `shechutah_in_nevelah.matirin` = no, `unscooped_offerings.matirin` = no

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_bull_goat` (ein in `bull_goat_blood`, per R. Yochanan, maskana) [where kind is same]; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_nevelah_chisda` (yesh in `nevelah_in_shechutah`, per the Gemara, contested) [where alike is minority]; `p_yehuda_shechutah_chisda` (ein in `shechutah_in_nevelah`, per the Gemara, contested) [where alike is majority]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Menachot 22a:9; Menachot 22b:1; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Chullin 108b:9; Menachot 23b:4; Menachot 23b:5; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yehuda (bar Ilai), as R. Yochanan reads it, with the rows of judged by what is nullified (R. Chanina), paired by the checker

Frame `r_yehuda/r_yochanan [judged by what is nullified (R. Chanina)]`. 8 rows count, 12 clashing pairs. Features named in its rows' conditions: `kind`, `alike`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (7 values): `blood_in_blood.item` = altar, `brine_fish.item` = counted_always, `handful_in_unscooped.item` = altar, `milk_drop.item` = altar, `nevelah_in_shechutah.item` = altar, `shechutah_in_nevelah.item` = counted_always, `unscooped_offerings.item` = altar
- {matirin}: fits if filled (8 values): `blood_in_blood.matirin` = no, `brine_fish.matirin` = yes, `bull_goat_blood.matirin` = no, `handful_in_unscooped.matirin` = no, `milk_drop.matirin` = no, `nevelah_in_shechutah.matirin` = no, `shechutah_in_nevelah.matirin` = yes, `unscooped_offerings.matirin` = no

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_bull_goat` (ein in `bull_goat_blood`, per R. Yochanan, maskana) [where kind is same]; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_nevelah_chanina` (ein in `nevelah_in_shechutah`, per the Gemara, contested) [where alike is minority]; `p_yehuda_shechutah_chanina` (yesh in `shechutah_in_nevelah`, per the Gemara, contested) [where alike is majority]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Menachot 22a:9; Menachot 22b:1; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Chullin 108b:9; Menachot 23b:4; Menachot 23b:6; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yehuda (bar Ilai), as R. Yochanan reads it, with the rows of the piece dissolved, paired by the checker

Frame `r_yehuda/r_yochanan [the piece dissolved]`. 7 rows count, 6 clashing pairs. Features named in its rows' conditions: `kind`, `alike`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (5 values): `blood_in_blood.item` = altar, `brine_fish.item` = counted_always, `handful_in_unscooped.item` = altar, `milk_drop.item` = altar, `unscooped_offerings.item` = altar
- {matirin}: fits if filled (7 values): `blood_in_blood.matirin` = no, `brine_fish.matirin` = yes, `bull_goat_blood.matirin` = no, `handful_in_unscooped.matirin` = no, `milk_drop.matirin` = no, `offering_pieces.matirin` = no, `unscooped_offerings.matirin` = no

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_bull_goat` (ein in `bull_goat_blood`, per R. Yochanan, maskana) [where kind is same]; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_pieces_stam` (ein in `offering_pieces`, per the Gemara, maskana) [where kind is same]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Menachot 22a:9; Menachot 22b:1; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Chullin 108b:9; Yevamot 81b:7; Yevamot 82a:1; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yehuda (bar Ilai), as Rashi reads it, with the rows of judged by the nullifier (Rav Chisda), paired by the checker

Frame `r_yehuda/rashi [judged by the nullifier (Rav Chisda)]`. 7 rows count, 10 clashing pairs. Features named in its rows' conditions: `kind`, `alike`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (7 values): `blood_in_blood.item` = counted_always, `brine_fish.item` = altar, `handful_in_unscooped.item` = counted_always, `milk_drop.item` = counted_always, `nevelah_in_shechutah.item` = altar, `shechutah_in_nevelah.item` = counted_always, `unscooped_offerings.item` = counted_always
- {matirin}: fits if filled (7 values): `blood_in_blood.matirin` = yes, `brine_fish.matirin` = no, `handful_in_unscooped.matirin` = yes, `milk_drop.matirin` = yes, `nevelah_in_shechutah.matirin` = no, `shechutah_in_nevelah.matirin` = yes, `unscooped_offerings.matirin` = yes

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_nevelah_chisda` (yesh in `nevelah_in_shechutah`, per the Gemara, contested) [where alike is minority]; `p_yehuda_shechutah_chisda` (ein in `shechutah_in_nevelah`, per the Gemara, contested) [where alike is majority]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Chullin 108b:9; Menachot 23b:4; Menachot 23b:5; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yehuda (bar Ilai), as Rashi reads it, with the rows of judged by what is nullified (R. Chanina), paired by the checker

Frame `r_yehuda/rashi [judged by what is nullified (R. Chanina)]`. 7 rows count, 10 clashing pairs. Features named in its rows' conditions: `kind`, `alike`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (7 values): `blood_in_blood.item` = altar, `brine_fish.item` = counted_always, `handful_in_unscooped.item` = altar, `milk_drop.item` = altar, `nevelah_in_shechutah.item` = altar, `shechutah_in_nevelah.item` = counted_always, `unscooped_offerings.item` = altar
- {matirin}: fits if filled (7 values): `blood_in_blood.matirin` = no, `brine_fish.matirin` = yes, `handful_in_unscooped.matirin` = no, `milk_drop.matirin` = no, `nevelah_in_shechutah.matirin` = no, `shechutah_in_nevelah.matirin` = yes, `unscooped_offerings.matirin` = no

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_nevelah_chanina` (ein in `nevelah_in_shechutah`, per the Gemara, contested) [where alike is minority]; `p_yehuda_shechutah_chanina` (yesh in `shechutah_in_nevelah`, per the Gemara, contested) [where alike is majority]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Chullin 108b:9; Menachot 23b:4; Menachot 23b:6; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yehuda (bar Ilai), as Rashi reads it, with the rows of the piece dissolved, paired by the checker

Frame `r_yehuda/rashi [the piece dissolved]`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `kind`, `alike`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (5 values): `blood_in_blood.item` = counted_always, `brine_fish.item` = altar, `handful_in_unscooped.item` = counted_always, `milk_drop.item` = counted_always, `unscooped_offerings.item` = counted_always
- {matirin}: fits if filled (6 values): `blood_in_blood.matirin` = no, `brine_fish.matirin` = yes, `handful_in_unscooped.matirin` = no, `milk_drop.matirin` = no, `offering_pieces.matirin` = no, `unscooped_offerings.matirin` = no

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_pieces_stam` (ein in `offering_pieces`, per the Gemara, maskana) [where kind is same]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Chullin 108b:9; Yevamot 81b:7; Yevamot 82a:1; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yehuda (bar Ilai), as Rashi reads it, within: the piece is whole

Frame `r_yehuda/rashi [the piece is whole]`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `kind`, `alike`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (5 values): `blood_in_blood.item` = counted_always, `brine_fish.item` = altar, `handful_in_unscooped.item` = counted_always, `milk_drop.item` = counted_always, `unscooped_offerings.item` = counted_always
- {matirin}: fits if filled (6 values): `blood_in_blood.matirin` = no, `brine_fish.matirin` = yes, `handful_in_unscooped.matirin` = no, `milk_drop.matirin` = no, `offering_pieces.matirin` = no, `unscooped_offerings.matirin` = no

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_pieces_rashi` (ein in `offering_pieces`, per Rashi, contested) [where kind is same]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Chullin 108b:9; Yevamot 81b:4; Rashi on Yevamot 81b:4:1; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yehuda (bar Ilai), as Rava reads it, with the rows of judged by the nullifier (Rav Chisda), paired by the checker

Frame `r_yehuda/rava [judged by the nullifier (Rav Chisda)]`. 8 rows count, 15 clashing pairs. Features named in its rows' conditions: `kind`, `alike`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (7 values): `blood_in_blood.item` = counted_always, `brine_fish.item` = altar, `handful_in_unscooped.item` = counted_always, `milk_drop.item` = counted_always, `nevelah_in_shechutah.item` = altar, `shechutah_in_nevelah.item` = counted_always, `unscooped_offerings.item` = counted_always
- {matirin}: fits if filled (8 values): `blood_in_blood.matirin` = yes, `brine_fish.matirin` = no, `handful_in_unscooped.matirin` = yes, `kometz_oil.matirin` = no, `milk_drop.matirin` = yes, `nevelah_in_shechutah.matirin` = no, `shechutah_in_nevelah.matirin` = yes, `unscooped_offerings.matirin` = yes

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_kometz` (yesh in `kometz_oil`, per Rava, maskana) [where kind is with_other]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_nevelah_chisda` (yesh in `nevelah_in_shechutah`, per the Gemara, contested) [where alike is minority]; `p_yehuda_shechutah_chisda` (ein in `shechutah_in_nevelah`, per the Gemara, contested) [where alike is majority]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Menachot 23a:1; Menachot 22a:7; Chullin 108b:9; Menachot 23b:4; Menachot 23b:5; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yehuda (bar Ilai), as Rava reads it, with the rows of judged by what is nullified (R. Chanina), paired by the checker

Frame `r_yehuda/rava [judged by what is nullified (R. Chanina)]`. 8 rows count, 15 clashing pairs. Features named in its rows' conditions: `kind`, `alike`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (7 values): `blood_in_blood.item` = counted_always, `brine_fish.item` = altar, `handful_in_unscooped.item` = counted_always, `milk_drop.item` = counted_always, `nevelah_in_shechutah.item` = counted_always, `shechutah_in_nevelah.item` = altar, `unscooped_offerings.item` = counted_always
- {matirin}: fits if filled (8 values): `blood_in_blood.matirin` = yes, `brine_fish.matirin` = no, `handful_in_unscooped.matirin` = yes, `kometz_oil.matirin` = no, `milk_drop.matirin` = yes, `nevelah_in_shechutah.matirin` = yes, `shechutah_in_nevelah.matirin` = no, `unscooped_offerings.matirin` = yes

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_kometz` (yesh in `kometz_oil`, per Rava, maskana) [where kind is with_other]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_nevelah_chanina` (ein in `nevelah_in_shechutah`, per the Gemara, contested) [where alike is minority]; `p_yehuda_shechutah_chanina` (yesh in `shechutah_in_nevelah`, per the Gemara, contested) [where alike is majority]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Menachot 23a:1; Menachot 22a:7; Chullin 108b:9; Menachot 23b:4; Menachot 23b:6; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yehuda (bar Ilai), as Rava reads it, with the rows of the piece dissolved, paired by the checker

Frame `r_yehuda/rava [the piece dissolved]`. 7 rows count, 10 clashing pairs. Features named in its rows' conditions: `kind`, `alike`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (5 values): `blood_in_blood.item` = counted_always, `brine_fish.item` = altar, `handful_in_unscooped.item` = counted_always, `milk_drop.item` = counted_always, `unscooped_offerings.item` = counted_always
- {matirin}: fits if filled (7 values): `blood_in_blood.matirin` = yes, `brine_fish.matirin` = no, `handful_in_unscooped.matirin` = yes, `kometz_oil.matirin` = no, `milk_drop.matirin` = yes, `offering_pieces.matirin` = yes, `unscooped_offerings.matirin` = yes

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_kometz` (yesh in `kometz_oil`, per Rava, maskana) [where kind is with_other]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_pieces_stam` (ein in `offering_pieces`, per the Gemara, maskana) [where kind is same]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Menachot 23a:1; Menachot 22a:7; Chullin 108b:9; Yevamot 81b:7; Yevamot 82a:1; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yehuda (bar Ilai), as Tosafot reads it, with the rows of judged by the nullifier (Rav Chisda), paired by the checker

Frame `r_yehuda/tosafot [judged by the nullifier (Rav Chisda)]`. 7 rows count, 10 clashing pairs. Features named in its rows' conditions: `kind`, `alike`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (7 values): `blood_in_blood.item` = counted_always, `brine_fish.item` = altar, `handful_in_unscooped.item` = counted_always, `milk_drop.item` = counted_always, `nevelah_in_shechutah.item` = altar, `shechutah_in_nevelah.item` = counted_always, `unscooped_offerings.item` = counted_always
- {matirin}: fits if filled (7 values): `blood_in_blood.matirin` = yes, `brine_fish.matirin` = no, `handful_in_unscooped.matirin` = yes, `milk_drop.matirin` = yes, `nevelah_in_shechutah.matirin` = no, `shechutah_in_nevelah.matirin` = yes, `unscooped_offerings.matirin` = yes

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_nevelah_chisda` (yesh in `nevelah_in_shechutah`, per the Gemara, contested) [where alike is minority]; `p_yehuda_shechutah_chisda` (ein in `shechutah_in_nevelah`, per the Gemara, contested) [where alike is majority]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Chullin 108b:9; Menachot 23b:4; Menachot 23b:5; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yehuda (bar Ilai), as Tosafot reads it, with the rows of judged by what is nullified (R. Chanina), paired by the checker

Frame `r_yehuda/tosafot [judged by what is nullified (R. Chanina)]`. 7 rows count, 10 clashing pairs. Features named in its rows' conditions: `kind`, `alike`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (7 values): `blood_in_blood.item` = altar, `brine_fish.item` = counted_always, `handful_in_unscooped.item` = altar, `milk_drop.item` = altar, `nevelah_in_shechutah.item` = altar, `shechutah_in_nevelah.item` = counted_always, `unscooped_offerings.item` = altar
- {matirin}: fits if filled (7 values): `blood_in_blood.matirin` = no, `brine_fish.matirin` = yes, `handful_in_unscooped.matirin` = no, `milk_drop.matirin` = no, `nevelah_in_shechutah.matirin` = no, `shechutah_in_nevelah.matirin` = yes, `unscooped_offerings.matirin` = no

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_nevelah_chanina` (ein in `nevelah_in_shechutah`, per the Gemara, contested) [where alike is minority]; `p_yehuda_shechutah_chanina` (yesh in `shechutah_in_nevelah`, per the Gemara, contested) [where alike is majority]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Chullin 108b:9; Menachot 23b:4; Menachot 23b:6; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yehuda (bar Ilai), as Tosafot reads it, with the rows of the piece dissolved, paired by the checker

Frame `r_yehuda/tosafot [the piece dissolved]`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `kind`, `alike`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (5 values): `blood_in_blood.item` = counted_always, `brine_fish.item` = altar, `handful_in_unscooped.item` = counted_always, `milk_drop.item` = counted_always, `unscooped_offerings.item` = counted_always
- {matirin}: fits if filled (6 values): `blood_in_blood.matirin` = no, `brine_fish.matirin` = yes, `handful_in_unscooped.matirin` = no, `milk_drop.matirin` = no, `offering_pieces.matirin` = no, `unscooped_offerings.matirin` = no

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_pieces_stam` (ein in `offering_pieces`, per the Gemara, maskana) [where kind is same]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Chullin 108b:9; Yevamot 81b:7; Yevamot 82a:1; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yehuda (bar Ilai), as Tosafot reads it, within: the piece is whole

Frame `r_yehuda/tosafot [the piece is whole]`. 6 rows count, 5 clashing pairs. Features named in its rows' conditions: `kind`, `item`, `alike`.
Under those features: fits if filled: `brine_fish.alike` = majority, `brine_fish.item` = altar, `handful_in_unscooped.item` = counted_always, `milk_drop.item` = counted_always.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (5 values): `blood_in_blood.item` = counted_always, `brine_fish.item` = altar, `handful_in_unscooped.item` = counted_always, `milk_drop.item` = counted_always, `unscooped_offerings.item` = counted_always
- {matirin}: fits if filled (6 values): `blood_in_blood.matirin` = no, `brine_fish.matirin` = yes, `handful_in_unscooped.matirin` = no, `milk_drop.matirin` = no, `offering_pieces.matirin` = no, `unscooped_offerings.matirin` = no

Rows: `p_yehuda_blood` (ein in `blood_in_blood`, per own words, maskana); `p_yehuda_brine` (yesh in `brine_fish`, per own words, maskana) [plain-text condition, not read: 'brine, which is mere sweat']; `p_yehuda_handful` (ein in `handful_in_unscooped`, per the Gemara, maskana) [where alike is majority]; `p_yehuda_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_yehuda_pieces_tosafot` (ein in `offering_pieces`, per Tosafot, contested) [where item is counted_always/counted_sometimes]; `p_yehuda_unscooped` (ein in `unscooped_offerings`, per the Gemara, maskana) [where alike is minority].

Sources: Zevachim 78a:1; Menachot 22a:8; Chullin 99b:6; Chullin 99b:7; Menachot 23b:13; Menachot 23b:14; Menachot 23b:15; Chullin 108b:9; Yevamot 81b:4; Tosafot on Yevamot 81b:4:1; Menachot 23b:7; Menachot 23b:8; Menachot 23b:9.

### R. Yochanan, plain reading

Frame `r_yochanan/plain`. 6 rows count, 12 clashing pairs. Features named in its rows' conditions: `kind`, `item`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind, item}: fits as recorded
- {item, matirin}: fits if filled (3 values): `all_prohibitions.matirin` = no, `wine_in_wine.matirin` = no, `wine_water_pit.matirin` = yes
- {item, alike}: fits if filled (3 values): `all_prohibitions.alike` = majority, `wine_in_wine.alike` = majority, `wine_water_pit.alike` = minority
- {kind, matirin}: fits if filled (5 values): `all_prohibitions.kind` = other, `all_prohibitions.matirin` = yes, `chametz_pesach.kind` = other, `offering_pieces.matirin` = no, `wine_in_wine.matirin` = yes
- {kind, alike}: fits if filled (6 values): `all_prohibitions.alike` = majority, `all_prohibitions.kind` = other, `chametz_pesach.kind` = other, `offering_pieces.alike` = minority, `tevel.alike` = majority, `wine_in_wine.alike` = majority

Rows: `p_yochanan_all` (split in `all_prohibitions`, per own words, maskana) [yesh where item is ordinary; ein where kind is same, item is tevel/libation_wine]; `p_yochanan_chametz` (yesh in `chametz_pesach`, per own words, maskana); `p_yochanan_pieces` (yesh in `offering_pieces`, per own words, maskana) [where item is counted_sometimes]; `p_yochanan_pit` (yesh in `wine_water_pit`, per own words, maskana); `p_yochanan_tevel` (ein in `tevel`, per own words, maskana) [where kind is same, item is tevel]; `p_yochanan_wine` (ein in `wine_in_wine`, per own words, maskana) [where kind is same, item is libation_wine].

Sources: Avodah Zarah 73b:13; Pesachim 29b:13; Pesachim 29b:14; Yevamot 81a:10; Avodah Zarah 73b:2; Avodah Zarah 73b:7; Avodah Zarah 73b:18; Avodah Zarah 73b:17.

### R. Yochanan, as Rav Dimi reads it

Frame `r_yochanan/rav_dimi`. 7 rows count, 15 clashing pairs. Features named in its rows' conditions: `kind`, `item`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_yochanan_all` (split in `all_prohibitions`, per own words, maskana) [yesh where item is ordinary; ein where kind is same, item is tevel/libation_wine]; `p_yochanan_chametz` (yesh in `chametz_pesach`, per own words, maskana); `p_yochanan_pieces` (yesh in `offering_pieces`, per own words, maskana) [where item is counted_sometimes]; `p_yochanan_pit` (yesh in `wine_water_pit`, per own words, maskana); `p_yochanan_tevel` (ein in `tevel`, per own words, maskana) [where kind is same, item is tevel]; `p_yochanan_wine` (ein in `wine_in_wine`, per own words, maskana) [where kind is same, item is libation_wine]; `p_yochanan_wine_dimi` (yesh in `wine_in_wine`, per Rav Dimi, contested) [plain-text condition, not read: 'forbidden wine poured gradually into permitted wine, even from a barrel'].

Sources: Avodah Zarah 73b:13; Pesachim 29b:13; Pesachim 29b:14; Yevamot 81a:10; Avodah Zarah 73b:2; Avodah Zarah 73b:7; Avodah Zarah 73b:18; Avodah Zarah 73b:17; Avodah Zarah 73a:4.

### R. Yochanan, as Rav Shmuel bar Yehuda reads it

Frame `r_yochanan/rav_shmuel_b_yehuda`. 5 rows count, 9 clashing pairs. Features named in its rows' conditions: `kind`, `item`.
Under those features: fits as recorded.
Plain-text splits it cannot place: `p_yochanan_pit_shmuel`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits as recorded
- {kind, matirin}: fits if filled (5 values): `all_prohibitions.kind` = other, `all_prohibitions.matirin` = yes, `chametz_pesach.kind` = other, `offering_pieces.matirin` = no, `wine_in_wine.matirin` = yes
- {kind, alike}: fits if filled (6 values): `all_prohibitions.alike` = majority, `all_prohibitions.kind` = other, `chametz_pesach.kind` = other, `offering_pieces.alike` = minority, `tevel.alike` = majority, `wine_in_wine.alike` = majority

Rows: `p_yochanan_all` (split in `all_prohibitions`, per own words, maskana) [yesh where item is ordinary; ein where kind is same, item is tevel/libation_wine]; `p_yochanan_chametz` (yesh in `chametz_pesach`, per own words, maskana); `p_yochanan_pieces` (yesh in `offering_pieces`, per own words, maskana) [where item is counted_sometimes]; `p_yochanan_tevel` (ein in `tevel`, per own words, maskana) [where kind is same, item is tevel]; `p_yochanan_wine` (ein in `wine_in_wine`, per own words, maskana) [where kind is same, item is libation_wine].

Sources: Avodah Zarah 73b:13; Pesachim 29b:13; Pesachim 29b:14; Yevamot 81a:10; Avodah Zarah 73b:18; Avodah Zarah 73b:17.

### R. Yochanan, as Rav Yitzchak bar Yosef reads it

Frame `r_yochanan/rav_yitzchak_b_yosef`. 6 rows count, 12 clashing pairs. Features named in its rows' conditions: `kind`, `item`.
Under those features: fits as recorded.
Plain-text splits it cannot place: `p_yochanan_wine_yitzchak`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind, item}: fits as recorded
- {item, matirin}: fits if filled (3 values): `all_prohibitions.matirin` = no, `wine_in_wine.matirin` = no, `wine_water_pit.matirin` = yes
- {item, alike}: fits if filled (3 values): `all_prohibitions.alike` = majority, `wine_in_wine.alike` = majority, `wine_water_pit.alike` = minority
- {kind, matirin}: fits if filled (5 values): `all_prohibitions.kind` = other, `all_prohibitions.matirin` = yes, `chametz_pesach.kind` = other, `offering_pieces.matirin` = no, `wine_in_wine.matirin` = yes
- {kind, alike}: fits if filled (6 values): `all_prohibitions.alike` = majority, `all_prohibitions.kind` = other, `chametz_pesach.kind` = other, `offering_pieces.alike` = minority, `tevel.alike` = majority, `wine_in_wine.alike` = majority

Rows: `p_yochanan_all` (split in `all_prohibitions`, per own words, maskana) [yesh where item is ordinary; ein where kind is same, item is tevel/libation_wine]; `p_yochanan_chametz` (yesh in `chametz_pesach`, per own words, maskana); `p_yochanan_pieces` (yesh in `offering_pieces`, per own words, maskana) [where item is counted_sometimes]; `p_yochanan_pit` (yesh in `wine_water_pit`, per own words, maskana); `p_yochanan_tevel` (ein in `tevel`, per own words, maskana) [where kind is same, item is tevel]; `p_yochanan_wine` (ein in `wine_in_wine`, per own words, maskana) [where kind is same, item is libation_wine].

Sources: Avodah Zarah 73b:13; Pesachim 29b:13; Pesachim 29b:14; Yevamot 81a:10; Avodah Zarah 73b:2; Avodah Zarah 73b:7; Avodah Zarah 73b:18; Avodah Zarah 73b:17.

### R. Yochanan, as Ravin reads it

Frame `r_yochanan/ravin`. 6 rows count, 12 clashing pairs. Features named in its rows' conditions: `kind`, `item`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind, item}: fits as recorded
- {item, matirin}: fits if filled (3 values): `all_prohibitions.matirin` = yes, `wine_in_wine.matirin` = yes, `wine_water_pit.matirin` = no
- {item, alike}: fits if filled (3 values): `all_prohibitions.alike` = minority, `wine_in_wine.alike` = minority, `wine_water_pit.alike` = majority
- {kind, matirin}: fits if filled (5 values): `all_prohibitions.kind` = other, `all_prohibitions.matirin` = yes, `chametz_pesach.kind` = other, `offering_pieces.matirin` = no, `wine_in_wine.matirin` = yes
- {kind, alike}: fits if filled (6 values): `all_prohibitions.alike` = majority, `all_prohibitions.kind` = other, `chametz_pesach.kind` = other, `offering_pieces.alike` = minority, `tevel.alike` = majority, `wine_in_wine.alike` = majority

Rows: `p_yochanan_all` (split in `all_prohibitions`, per own words, maskana) [yesh where item is ordinary; ein where kind is same, item is tevel/libation_wine]; `p_yochanan_chametz` (yesh in `chametz_pesach`, per own words, maskana); `p_yochanan_pieces` (yesh in `offering_pieces`, per own words, maskana) [where item is counted_sometimes]; `p_yochanan_pit_ravin` (yesh in `wine_water_pit`, per Ravin, maskana); `p_yochanan_tevel` (ein in `tevel`, per own words, maskana) [where kind is same, item is tevel]; `p_yochanan_wine` (ein in `wine_in_wine`, per own words, maskana) [where kind is same, item is libation_wine].

Sources: Avodah Zarah 73b:13; Pesachim 29b:13; Pesachim 29b:14; Yevamot 81a:10; Avodah Zarah 73a:9; Avodah Zarah 73b:18; Avodah Zarah 73b:17.

### R. Yochanan, as Tosafot reads it

Frame `r_yochanan/tosafot`. 7 rows count, 15 clashing pairs. Features named in its rows' conditions: `kind`, `item`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_yochanan_all` (split in `all_prohibitions`, per own words, maskana) [yesh where item is ordinary; ein where kind is same, item is tevel/libation_wine]; `p_yochanan_chametz` (yesh in `chametz_pesach`, per own words, maskana); `p_yochanan_pieces` (yesh in `offering_pieces`, per own words, maskana) [where item is counted_sometimes]; `p_yochanan_pit` (yesh in `wine_water_pit`, per own words, maskana); `p_yochanan_tevel` (ein in `tevel`, per own words, maskana) [where kind is same, item is tevel]; `p_yochanan_wine` (ein in `wine_in_wine`, per own words, maskana) [where kind is same, item is libation_wine]; `p_yochanan_wine_dimi_tosafot` (yesh in `wine_in_wine`, per Tosafot, contested) [plain-text condition, not read: 'forbidden wine poured gradually into permitted wine, while the permitted wine is still sixty times as much'].

Sources: Avodah Zarah 73b:13; Pesachim 29b:13; Pesachim 29b:14; Yevamot 81a:10; Avodah Zarah 73b:2; Avodah Zarah 73b:7; Avodah Zarah 73b:18; Avodah Zarah 73b:17; Avodah Zarah 73a:4; Tosafot on Avodah Zarah 73a:4:1.

### Rabbanan (against R. Yehuda, Menachot 22a), as R. Yochanan reads it

Frame `rabbanan_menachot_22a/r_yochanan`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `kind`, `item`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits as recorded
- {matirin}: fits if filled (4 values): `blood_in_blood.matirin` = yes, `bull_goat_blood.matirin` = no, `nevelah_in_shechutah.matirin` = yes, `shechutah_in_nevelah.matirin` = yes

Rows: `p_rabbanan_blood` (yesh in `blood_in_blood`, per own words, maskana) [where kind is same, item is ordinary]; `p_rabbanan_bull_goat` (ein in `bull_goat_blood`, per R. Yochanan, maskana) [where item is altar]; `p_rabbanan_nevelah` (yesh in `nevelah_in_shechutah`, per the Gemara, maskana) [where kind is same, item is ordinary]; `p_rabbanan_shechutah` (yesh in `shechutah_in_nevelah`, per the Gemara, maskana) [where kind is same, item is ordinary].

Sources: Zevachim 77b:10; Menachot 22a:8; Menachot 23a:18; Menachot 22a:9; Menachot 22b:1; Menachot 23b:3; Rashi on Menachot 23a:18:1.

### Rabbanan (against R. Yehuda, Menachot 22a), as Rashi reads it

Frame `rabbanan_menachot_22a/rashi`. 4 rows count, 3 clashing pairs. Features named in its rows' conditions: `kind`, `item`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits as recorded
- {item}: fits as recorded
- {matirin}: fits if filled (4 values): `blood_in_blood.matirin` = yes, `kometz_oil.matirin` = no, `nevelah_in_shechutah.matirin` = yes, `shechutah_in_nevelah.matirin` = yes

Rows: `p_rabbanan_blood` (yesh in `blood_in_blood`, per own words, maskana) [where kind is same, item is ordinary]; `p_rabbanan_kometz` (ein in `kometz_oil`, per Rashi, maskana) [where item is altar]; `p_rabbanan_nevelah` (yesh in `nevelah_in_shechutah`, per the Gemara, maskana) [where kind is same, item is ordinary]; `p_rabbanan_shechutah` (yesh in `shechutah_in_nevelah`, per the Gemara, maskana) [where kind is same, item is ordinary].

Sources: Zevachim 77b:10; Menachot 22a:8; Menachot 23a:18; Menachot 22a:6; Menachot 23a:6; Rashi on Menachot 23a:6:2; Menachot 23b:3; Rashi on Menachot 23a:18:1.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 17 rows count, 80 clashing pairs. Features named in its rows' conditions: `kind`, `item`, `matirin`, `alike`.
Under those features: fits if filled: `blood_in_blood.item` = altar, `chametz_pesach.matirin` = yes, `konam.item` = counted_always, `nevelah_in_shechutah.item` = altar, `offering_in_chullin.matirin` = yes, `offering_pieces.matirin` = no.
Plain-text splits it cannot place: `p_rambam_wine`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {matirin}: fits if filled (12 values): `all_prohibitions.matirin` = yes, `blood_in_blood.matirin` = no, `chametz_pesach.matirin` = yes, `gid_creature.matirin` = yes, `living_animals.matirin` = yes, `nevelah_among_pieces.matirin` = yes, `nevelah_in_shechutah.matirin` = no, `new_wine_grapes.matirin` = no, `offering_in_chullin.matirin` = yes, `offering_pieces.matirin` = no, `two_vinegars.matirin` = yes, `wine_water_pit.matirin` = no
- {item, alike}: fits if filled (12 values): `all_prohibitions.alike` = majority, `blood_in_blood.item` = counted_always, `chametz_pesach.alike` = minority, `egg_yom_tov.alike` = minority, `konam.item` = altar, `nevelah_in_shechutah.item` = counted_always, `new_wine_grapes.alike` = minority, `offering_in_chullin.alike` = minority, `offering_pieces.alike` = majority, `pressed_figs.alike` = majority, `two_vinegars.alike` = majority, `wine_water_pit.alike` = minority
- {kind, alike}: fits if filled (18 values): `all_prohibitions.alike` = majority, `all_prohibitions.kind` = other, `chametz_pesach.alike` = majority, `chametz_pesach.kind` = same, `egg_yom_tov.alike` = majority, `fenugreek_bundles.kind` = other, `gid_creature.alike` = majority, `gid_creature.kind` = same, `konam.alike` = majority, `living_animals.alike` = majority, `living_animals.kind` = same, `nevelah_among_pieces.alike` = majority, `nevelah_among_pieces.kind` = same, `offering_in_chullin.alike` = majority, `offering_pieces.alike` = minority, `pressed_figs.kind` = other, `tevel.alike` = majority, `two_vinegars.alike` = majority

Rows: `p_rambam_all` (split in `all_prohibitions`, per own words, maskana) [yesh where item is ordinary/counted_sometimes/counted_always, matirin is no; ein where kind is same, item is tevel/libation_wine]; `p_rambam_animals` (ein in `living_animals`, per own words, maskana) [where item is living]; `p_rambam_blood` (yesh in `blood_in_blood`, per own words, maskana) [plain-text condition, not read: 'wine or non-sacred blood that fell into the offering's blood']; `p_rambam_bundles` (yesh in `fenugreek_bundles`, per own words, maskana) [plain-text condition, not read: 'things sold by number that are not on the list of seven']; `p_rambam_chametz` (ein in `chametz_pesach`, per own words, maskana) [plain-text condition, not read: 'chametz during Passover']; `p_rambam_chullin` (ein in `offering_in_chullin`, per own words, maskana); `p_rambam_egg` (ein in `egg_yom_tov`, per own words, maskana) [where matirin is yes, kind is same]; `p_rambam_figs` (yesh in `pressed_figs`, per own words, maskana); `p_rambam_gid` (ein in `gid_creature`, per own words, maskana) [where item is creature]; `p_rambam_grapes` (yesh in `new_wine_grapes`, per own words, maskana) [where kind is other]; `p_rambam_konam` (ein in `konam`, per own words, maskana) [where matirin is yes, kind is same]; `p_rambam_nevelah` (yesh in `nevelah_in_shechutah`, per own words, maskana) [where alike is minority]; `p_rambam_piece` (ein in `nevelah_among_pieces`, per own words, maskana) [where item is guest_piece]; `p_rambam_pieces` (yesh in `offering_pieces`, per own words, maskana); `p_rambam_pit` (yesh in `wine_water_pit`, per own words, maskana) [plain-text condition, not read: 'the water fell in first']; `p_rambam_tevel` (ein in `tevel`, per own words, maskana) [where kind is same, item is tevel]; `p_rambam_vinegar` (ein in `two_vinegars`, per own words, maskana) [where kind is same, item is libation_wine].

Sources: Mishneh Torah, Forbidden Foods 15:1; Mishneh Torah, Forbidden Foods 15:6; Mishneh Torah, Forbidden Foods 15:10; Mishneh Torah, Forbidden Foods 16:7; Mishneh Torah, Sacrifices Rendered Unfit 6:1; Mishneh Torah, Sacrifices Rendered Unfit 2:22; Mishneh Torah, Forbidden Foods 16:3; Mishneh Torah, Forbidden Foods 16:8; Mishneh Torah, Leavened and Unleavened Bread 1:5; Mishneh Torah, Forbidden Foods 15:9; Mishneh Torah, Forbidden Foods 15:12; Mishneh Torah, Sacrifices Rendered Unfit 6:24; Mishneh Torah, Rest on a Holiday 1:20; Mishneh Torah, Heave Offerings 14:6; Mishneh Torah, Forbidden Foods 16:6; Mishneh Torah, Forbidden Foods 16:32; Mishneh Torah, Vows 5:12; Mishneh Torah, Other Sources of Defilement 1:17; Mishneh Torah, Forbidden Foods 16:5; Mishneh Torah, Sacrifices Rendered Unfit 6:23; Mishneh Torah, Forbidden Foods 16:31; Mishneh Torah, Forbidden Foods 16:35.

### Rashi, plain reading

Frame `rashi/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `kind`, `item`.
Under those features: no completion fits.

No feature set fits.

Rows: `p_rashi_az` (yesh in `all_prohibitions`, per own words, contested) [where kind is same, item is ordinary]; `p_rashi_chullin` (ein in `all_prohibitions`, per own words, contested) [where kind is same]; `p_rashi_wine` (ein in `wine_in_wine`, per own words, maskana) [where kind is same, item is libation_wine].

Sources: Rashi on Avodah Zarah 66a:8:1; Rashi on Chullin 109a:8:2; Rashi on Pesachim 30a:1:1; Rashi on Avodah Zarah 73a:7:2.

### Rav, plain reading

Frame `rav/plain`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits if filled: `chametz_pesach.kind` = same.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits if filled (1 value): `chametz_pesach.kind` = same

Rows: `p_rav_all` (split in `all_prohibitions`, per own words, maskana) [yesh where kind is other; ein where kind is same]; `p_rav_chametz` (ein in `chametz_pesach`, per own words, maskana) [plain-text condition, not read: 'chametz during Passover']; `p_rav_milk` (ein in `milk_drop`, per own words, maskana) [where kind is same]; `p_rav_pot` (ein in `nevelah_piece_pot`, per own words, maskana) [where kind is same].

Sources: Avodah Zarah 73b:11; Pesachim 29b:6; Pesachim 29b:8; Pesachim 29b:9; Chullin 108a:6; Chullin 108a:7; Chullin 100a:7.

### Rav Chisda, plain reading

Frame `rav_chisda/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `alike`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {alike}: fits as recorded
- {item}: fits if filled (2 values): `nevelah_in_shechutah.item` = altar, `shechutah_in_nevelah.item` = counted_always
- {matirin}: fits if filled (2 values): `nevelah_in_shechutah.matirin` = no, `shechutah_in_nevelah.matirin` = yes

Rows: `p_chisda_nevelah` (yesh in `nevelah_in_shechutah`, per own words, maskana) [where alike is minority]; `p_chisda_shechutah` (ein in `shechutah_in_nevelah`, per own words, maskana) [where alike is majority].

Sources: Menachot 23a:15; Beitzah 38b:6; Menachot 23a:16; Beitzah 38b:7.

### Rava, plain reading

Frame `rava/plain`. 4 rows count, 4 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: no completion fits.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (2 values): `all_prohibitions.item` = altar, `two_vinegars.item` = counted_always *(degenerate)*
- {matirin}: fits if filled (4 values): `all_prohibitions.matirin` = no, `chametz_pesach.matirin` = yes, `new_wine_grapes.matirin` = no, `two_vinegars.matirin` = yes
- {alike}: fits if filled (4 values): `all_prohibitions.alike` = majority, `chametz_pesach.alike` = minority, `new_wine_grapes.alike` = majority, `two_vinegars.alike` = minority

Rows: `p_rava_all` (yesh in `all_prohibitions`, per own words, maskana) [where kind is same]; `p_rava_chametz` (ein in `chametz_pesach`, per own words, maskana) [plain-text condition, not read: 'chametz during Passover']; `p_rava_grapes` (yesh in `new_wine_grapes`, per own words, maskana) [where kind is other]; `p_rava_vinegar` (ein in `two_vinegars`, per own words, maskana) [where kind is same].

Sources: Chullin 97b:2; Zevachim 79a:4; Pesachim 30a:1; Avodah Zarah 66a:1; Avodah Zarah 66a:3; Avodah Zarah 66a:8.

### Reish Lakish, plain reading

Frame `reish_lakish/plain`. 3 rows count, 3 clashing pairs. Features named in its rows' conditions: `kind`, `item`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits as recorded
- {kind}: fits if filled (1 value): `all_prohibitions.kind` = other

Rows: `p_reish_lakish_all` (split in `all_prohibitions`, per own words, maskana) [yesh where item is ordinary; ein where kind is same, item is tevel/libation_wine]; `p_reish_lakish_tevel` (ein in `tevel`, per own words, maskana) [where kind is same, item is tevel]; `p_reish_lakish_wine` (ein in `wine_in_wine`, per own words, maskana) [where kind is same, item is libation_wine].

Sources: Avodah Zarah 73b:13; Avodah Zarah 73b:18; Avodah Zarah 73b:17.

### Rema (R. Moshe Isserles), plain reading

Frame `rema/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `kind`, `item`, `matirin`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {item}: fits if filled (1 value): `konam.item` = altar *(degenerate)*
- {kind}: fits if filled (2 values): `all_prohibitions.kind` = other, `fenugreek_bundles.kind` = same
- {alike}: fits if filled (3 values): `all_prohibitions.alike` = majority, `fenugreek_bundles.alike` = minority, `konam.alike` = minority

Rows: `p_rema_all` (yesh in `all_prohibitions`, per own words, maskana) [where item is ordinary, matirin is no]; `p_rema_bundles` (ein in `fenugreek_bundles`, per own words, maskana) [where item is counted_always]; `p_rema_konam` (ein in `konam`, per own words, maskana) [where matirin is yes, kind is same].

Sources: Shulchan Arukh, Yoreh De'ah 98:8; Shulchan Arukh, Yoreh De'ah 110:1; Shulchan Arukh, Yoreh De'ah 102:4; Shulchan Arukh, Yoreh De'ah 102:1.

### Shmuel, plain reading

Frame `shmuel/plain`. 2 rows count, 4 clashing pairs. Features named in its rows' conditions: `kind`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind}: fits as recorded

Rows: `p_shmuel_all` (split in `all_prohibitions`, per own words, maskana) [yesh where kind is other; ein where kind is same]; `p_shmuel_chametz` (split in `chametz_pesach`, per own words, maskana) [yesh where kind is other; ein where kind is same].

Sources: Avodah Zarah 73b:11; Pesachim 29b:11; Pesachim 29b:12.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 11 rows count, 28 clashing pairs. Features named in its rows' conditions: `kind`, `item`, `matirin`.
Under those features: fits if filled: `chametz_pesach.kind` = with_other.
Plain-text splits it cannot place: `p_sa_wine`.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {kind, item}: fits if filled (2 values): `chametz_pesach.kind` = with_other, `konam.item` = altar
- {matirin}: fits if filled (7 values): `chametz_pesach.matirin` = yes, `gid_creature.matirin` = yes, `living_animals.matirin` = yes, `nevelah_among_pieces.matirin` = yes, `new_wine_grapes.matirin` = no, `two_vinegars.matirin` = yes, `wine_water_pit.matirin` = no
- {alike}: fits if filled (11 values): `all_prohibitions.alike` = majority, `chametz_pesach.alike` = minority, `egg_yom_tov.alike` = minority, `fenugreek_bundles.alike` = majority, `gid_creature.alike` = minority, `konam.alike` = minority, `living_animals.alike` = minority, `nevelah_among_pieces.alike` = minority, `new_wine_grapes.alike` = majority, `two_vinegars.alike` = minority, `wine_water_pit.alike` = majority

Rows: `p_sa_all` (yesh in `all_prohibitions`, per own words, maskana) [where kind is same/other, item is ordinary, matirin is no]; `p_sa_animals` (ein in `living_animals`, per own words, maskana) [where item is living]; `p_sa_bundles` (yesh in `fenugreek_bundles`, per own words, maskana) [plain-text condition, not read: 'things sold by number that are not on the list of seven']; `p_sa_chametz` (ein in `chametz_pesach`, per own words, maskana) [plain-text condition, not read: 'chametz during Passover']; `p_sa_egg` (ein in `egg_yom_tov`, per own words, maskana) [where matirin is yes, kind is same]; `p_sa_gid` (ein in `gid_creature`, per own words, maskana) [where item is creature]; `p_sa_grapes` (yesh in `new_wine_grapes`, per own words, maskana) [where kind is other]; `p_sa_konam` (ein in `konam`, per own words, maskana) [where matirin is yes, kind is same]; `p_sa_piece` (ein in `nevelah_among_pieces`, per own words, maskana) [where item is guest_piece]; `p_sa_pit` (yesh in `wine_water_pit`, per own words, maskana) [plain-text condition, not read: 'the water fell in first']; `p_sa_vinegar` (ein in `two_vinegars`, per own words, maskana) [where kind is same, item is libation_wine].

Sources: Shulchan Arukh, Yoreh De'ah 98:1; Shulchan Arukh, Yoreh De'ah 98:2; Shulchan Arukh, Yoreh De'ah 109:1; Shulchan Arukh, Yoreh De'ah 102:1; Shulchan Arukh, Yoreh De'ah 110:1; Shulchan Arukh, Orach Chayim 447:1; Shulchan Arukh, Orach Chayim 513:1; Shulchan Arukh, Yoreh De'ah 100:1; Shulchan Arukh, Yoreh De'ah 134:8; Shulchan Arukh, Yoreh De'ah 216:10; Shulchan Arukh, Yoreh De'ah 101:1; Shulchan Arukh, Yoreh De'ah 134:4; Shulchan Arukh, Yoreh De'ah 134:7.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `blood_in_blood.item` | counted_always | 15 | `r_yehuda/plain [judged by the nullifier (Rav Chisda)]`, `r_yehuda/plain [the piece dissolved]`, `r_yehuda/abaye [judged by the nullifier (Rav Chisda)]`, `r_yehuda/abaye [judged by what is nullified (R. Chanina)]`, `r_yehuda/abaye [the piece dissolved]`, `r_yehuda/rashi [judged by the nullifier (Rav Chisda)]`, `r_yehuda/rashi [the piece dissolved]`, `r_yehuda/rashi [the piece is whole]`, `r_yehuda/rava [judged by the nullifier (Rav Chisda)]`, `r_yehuda/rava [judged by what is nullified (R. Chanina)]`, `r_yehuda/rava [the piece dissolved]`, `r_yehuda/tosafot [judged by the nullifier (Rav Chisda)]`, `r_yehuda/tosafot [the piece dissolved]`, `r_yehuda/tosafot [the piece is whole]`, `l_yehuda_nevelah_vs_blood` |
| `brine_fish.item` | altar | 14 | `r_yehuda/plain [judged by the nullifier (Rav Chisda)]`, `r_yehuda/plain [the piece dissolved]`, `r_yehuda/abaye [judged by the nullifier (Rav Chisda)]`, `r_yehuda/abaye [judged by what is nullified (R. Chanina)]`, `r_yehuda/abaye [the piece dissolved]`, `r_yehuda/rashi [judged by the nullifier (Rav Chisda)]`, `r_yehuda/rashi [the piece dissolved]`, `r_yehuda/rashi [the piece is whole]`, `r_yehuda/rava [judged by the nullifier (Rav Chisda)]`, `r_yehuda/rava [judged by what is nullified (R. Chanina)]`, `r_yehuda/rava [the piece dissolved]`, `r_yehuda/tosafot [judged by the nullifier (Rav Chisda)]`, `r_yehuda/tosafot [the piece dissolved]`, `r_yehuda/tosafot [the piece is whole]` |
| `handful_in_unscooped.item` | counted_always | 14 | `r_yehuda/plain [judged by the nullifier (Rav Chisda)]`, `r_yehuda/plain [the piece dissolved]`, `r_yehuda/abaye [judged by the nullifier (Rav Chisda)]`, `r_yehuda/abaye [judged by what is nullified (R. Chanina)]`, `r_yehuda/abaye [the piece dissolved]`, `r_yehuda/rashi [judged by the nullifier (Rav Chisda)]`, `r_yehuda/rashi [the piece dissolved]`, `r_yehuda/rashi [the piece is whole]`, `r_yehuda/rava [judged by the nullifier (Rav Chisda)]`, `r_yehuda/rava [judged by what is nullified (R. Chanina)]`, `r_yehuda/rava [the piece dissolved]`, `r_yehuda/tosafot [judged by the nullifier (Rav Chisda)]`, `r_yehuda/tosafot [the piece dissolved]`, `r_yehuda/tosafot [the piece is whole]` |
| `milk_drop.item` | counted_always | 14 | `r_yehuda/plain [judged by the nullifier (Rav Chisda)]`, `r_yehuda/plain [the piece dissolved]`, `r_yehuda/abaye [judged by the nullifier (Rav Chisda)]`, `r_yehuda/abaye [judged by what is nullified (R. Chanina)]`, `r_yehuda/abaye [the piece dissolved]`, `r_yehuda/rashi [judged by the nullifier (Rav Chisda)]`, `r_yehuda/rashi [the piece dissolved]`, `r_yehuda/rashi [the piece is whole]`, `r_yehuda/rava [judged by the nullifier (Rav Chisda)]`, `r_yehuda/rava [judged by what is nullified (R. Chanina)]`, `r_yehuda/rava [the piece dissolved]`, `r_yehuda/tosafot [judged by the nullifier (Rav Chisda)]`, `r_yehuda/tosafot [the piece dissolved]`, `r_yehuda/tosafot [the piece is whole]` |
| `unscooped_offerings.item` | counted_always | 14 | `r_yehuda/plain [judged by the nullifier (Rav Chisda)]`, `r_yehuda/plain [the piece dissolved]`, `r_yehuda/abaye [judged by the nullifier (Rav Chisda)]`, `r_yehuda/abaye [judged by what is nullified (R. Chanina)]`, `r_yehuda/abaye [the piece dissolved]`, `r_yehuda/rashi [judged by the nullifier (Rav Chisda)]`, `r_yehuda/rashi [the piece dissolved]`, `r_yehuda/rashi [the piece is whole]`, `r_yehuda/rava [judged by the nullifier (Rav Chisda)]`, `r_yehuda/rava [judged by what is nullified (R. Chanina)]`, `r_yehuda/rava [the piece dissolved]`, `r_yehuda/tosafot [judged by the nullifier (Rav Chisda)]`, `r_yehuda/tosafot [the piece dissolved]`, `r_yehuda/tosafot [the piece is whole]` |
| `nevelah_in_shechutah.item` | altar | 10 | `r_yehuda/plain [judged by the nullifier (Rav Chisda)]`, `r_yehuda/plain [judged by what is nullified (R. Chanina)]`, `r_yehuda/abaye [judged by the nullifier (Rav Chisda)]`, `r_yehuda/r_yochanan [judged by what is nullified (R. Chanina)]`, `r_yehuda/rashi [judged by the nullifier (Rav Chisda)]`, `r_yehuda/rashi [judged by what is nullified (R. Chanina)]`, `r_yehuda/rava [judged by the nullifier (Rav Chisda)]`, `r_yehuda/tosafot [judged by the nullifier (Rav Chisda)]`, `r_yehuda/tosafot [judged by what is nullified (R. Chanina)]`, `l_yehuda_nevelah_vs_blood` |
| `shechutah_in_nevelah.item` | counted_always | 10 | `r_yehuda/plain [judged by the nullifier (Rav Chisda)]`, `r_yehuda/plain [judged by what is nullified (R. Chanina)]`, `r_yehuda/abaye [judged by the nullifier (Rav Chisda)]`, `r_yehuda/r_yochanan [judged by what is nullified (R. Chanina)]`, `r_yehuda/rashi [judged by the nullifier (Rav Chisda)]`, `r_yehuda/rashi [judged by what is nullified (R. Chanina)]`, `r_yehuda/rava [judged by the nullifier (Rav Chisda)]`, `r_yehuda/tosafot [judged by the nullifier (Rav Chisda)]`, `r_yehuda/tosafot [judged by what is nullified (R. Chanina)]`, `l_handful_vs_chanina` |
| `brine_fish.item` | counted_always | 7 | `r_yehuda/plain [judged by what is nullified (R. Chanina)]`, `r_yehuda/r_yochanan [judged by the nullifier (Rav Chisda)]`, `r_yehuda/r_yochanan [judged by what is nullified (R. Chanina)]`, `r_yehuda/r_yochanan [the piece dissolved]`, `r_yehuda/rashi [judged by what is nullified (R. Chanina)]`, `r_yehuda/tosafot [judged by what is nullified (R. Chanina)]`, `l_brine_vs_bull` |
| `handful_in_unscooped.item` | altar | 7 | `r_yehuda/plain [judged by what is nullified (R. Chanina)]`, `r_yehuda/r_yochanan [judged by the nullifier (Rav Chisda)]`, `r_yehuda/r_yochanan [judged by what is nullified (R. Chanina)]`, `r_yehuda/r_yochanan [the piece dissolved]`, `r_yehuda/rashi [judged by what is nullified (R. Chanina)]`, `r_yehuda/tosafot [judged by what is nullified (R. Chanina)]`, `l_handful_vs_chanina` |
| `unscooped_offerings.item` | altar | 7 | `r_yehuda/plain [judged by what is nullified (R. Chanina)]`, `r_yehuda/r_yochanan [judged by the nullifier (Rav Chisda)]`, `r_yehuda/r_yochanan [judged by what is nullified (R. Chanina)]`, `r_yehuda/r_yochanan [the piece dissolved]`, `r_yehuda/rashi [judged by what is nullified (R. Chanina)]`, `r_yehuda/tosafot [judged by what is nullified (R. Chanina)]`, `l_unscooped_vs_chisda` |
| `blood_in_blood.item` | altar | 6 | `r_yehuda/plain [judged by what is nullified (R. Chanina)]`, `r_yehuda/r_yochanan [judged by the nullifier (Rav Chisda)]`, `r_yehuda/r_yochanan [judged by what is nullified (R. Chanina)]`, `r_yehuda/r_yochanan [the piece dissolved]`, `r_yehuda/rashi [judged by what is nullified (R. Chanina)]`, `r_yehuda/tosafot [judged by what is nullified (R. Chanina)]` |
| `milk_drop.item` | altar | 6 | `r_yehuda/plain [judged by what is nullified (R. Chanina)]`, `r_yehuda/r_yochanan [judged by the nullifier (Rav Chisda)]`, `r_yehuda/r_yochanan [judged by what is nullified (R. Chanina)]`, `r_yehuda/r_yochanan [the piece dissolved]`, `r_yehuda/rashi [judged by what is nullified (R. Chanina)]`, `r_yehuda/tosafot [judged by what is nullified (R. Chanina)]` |
| `nevelah_in_shechutah.item` | counted_always | 5 | `r_yehuda/abaye [judged by what is nullified (R. Chanina)]`, `r_yehuda/r_yochanan [judged by the nullifier (Rav Chisda)]`, `r_yehuda/rava [judged by what is nullified (R. Chanina)]`, `l_unscooped_vs_chisda`, `l_yehuda_nevelah_vs_bull` |
| `bucket_purification_water.item` | altar | 3 | `r_yehuda/abaye [judged by the nullifier (Rav Chisda)]`, `r_yehuda/abaye [judged by what is nullified (R. Chanina)]`, `r_yehuda/abaye [the piece dissolved]` |
| `offering_in_chullin.matirin` | no | 3 | `baraita_yevamot_81b/rabba`, `baraita_yevamot_81b/rav_shisha_b_rav_idi`, `l_chullin_vs_pieces` |
| `offering_in_chullin.matirin` | yes | 3 | `baraita_yevamot_81b/plain`, `baraita_yevamot_81b/r_chiya_b_rav_huna`, `rambam/plain` |
| `offering_pieces.matirin` | no | 3 | `baraita_yevamot_81b/plain`, `baraita_yevamot_81b/r_chiya_b_rav_huna`, `rambam/plain` |
| `offering_pieces.matirin` | yes | 3 | `baraita_yevamot_81b/rabba`, `baraita_yevamot_81b/rav_shisha_b_rav_idi`, `l_chullin_vs_pieces` |
| `ram_foreleg.item` | altar | 3 | `r_yehuda/abaye [judged by the nullifier (Rav Chisda)]`, `r_yehuda/abaye [judged by what is nullified (R. Chanina)]`, `r_yehuda/abaye [the piece dissolved]` |
| `shechutah_in_nevelah.item` | altar | 3 | `r_yehuda/abaye [judged by what is nullified (R. Chanina)]`, `r_yehuda/r_yochanan [judged by the nullifier (Rav Chisda)]`, `r_yehuda/rava [judged by what is nullified (R. Chanina)]` |
| `konam.item` | altar | 2 | `rema/plain`, `shulchan_arukh/plain` |
| `all_prohibitions.item` | altar | 1 | `rava/plain` |
| `all_prohibitions.item` | counted_always | 1 | `l_rava_vinegar_vs_all` |
| `all_prohibitions.matirin` | yes | 1 | `rambam/plain` |
| `blood_in_blood.matirin` | no | 1 | `rambam/plain` |
| `bucket_purification_water.alike` | majority | 1 | `l_bucket_vs_blood` |
| `chametz_pesach.kind` | other | 1 | `l_rava_chametz_vs_all` |
| `chametz_pesach.kind` | same | 1 | `rav/plain` |
| `chametz_pesach.kind` | with_other | 1 | `shulchan_arukh/plain` |
| `chametz_pesach.matirin` | yes | 1 | `rambam/plain` |
| `gid_creature.matirin` | yes | 1 | `rambam/plain` |
| `living_animals.matirin` | yes | 1 | `rambam/plain` |
| `nevelah_among_pieces.matirin` | yes | 1 | `rambam/plain` |
| `nevelah_in_shechutah.matirin` | no | 1 | `rambam/plain` |
| `new_wine_grapes.matirin` | no | 1 | `rambam/plain` |
| `two_vinegars.item` | altar | 1 | `l_rava_vinegar_vs_all` |
| `two_vinegars.item` | counted_always | 1 | `rava/plain` |
| `two_vinegars.matirin` | yes | 1 | `rambam/plain` |
| `wine_water_pit.matirin` | no | 1 | `rambam/plain` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_baraita_chullin_ashi` (ein in `offering_in_chullin`, per Rav Ashi, rejected) [where matirin is yes] in `baraita_yevamot_81b/rav_ashi` (tested on the features that reading names: `matirin`): conflicts with that reading unless unknown values are filled: `offering_pieces.matirin` = no. Sources: Yevamot 82a:9; Yevamot 82a:10.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'a remainder of a flour offering, which is spoken of with burning like the handful': `p_mishna_unscooped_zeira`.
- 'an egg of a doubtful tereifah, as a thing sold by number': `p_baraita_egg_papa`.
- 'as a thing sold by number, by the Tanna of the pressed figs': `p_mishna_animals_papa`.
- 'brine, which is mere sweat': `p_yehuda_brine`.
- 'chametz during Passover': `p_rav_chametz`, `p_rava_chametz`, `p_rambam_chametz`, `p_sa_chametz`.
- 'forbidden wine poured gradually into permitted wine, even from a barrel': `p_yochanan_wine_dimi`.
- 'forbidden wine poured gradually into permitted wine, while the permitted wine is still sixty times as much': `p_yochanan_wine_dimi_tosafot`.
- 'permitted wine falling into forbidden wine': `p_mishna_wine_dimi`.
- 'the handful of a flour offering, of which burning is said': `p_mishna_handful_zeira`.
- 'the nazir's foreleg only, a novelty': `p_yehuda_foreleg`.
- 'the water fell in first': `p_rambam_pit`, `p_sa_pit`.
- 'things sold by number that are not on the list of seven': `p_rambam_bundles`, `p_sa_bundles`.
- 'things sold by number that are not one of the seven': `p_akiva_bundles`.
- 'things sold by number that are not one of the six': `p_chachamim_bundles`.
- 'when the piece dissolved, so that it is no longer counted': `p_baraita_pieces_rl`.
- 'where the prohibition carries karet': `p_baraita_chullin_rabba`.
- 'where the prohibition is Torah law': `p_baraita_chullin_shisha`.
- 'wine or non-sacred blood that fell into the offering's blood': `p_rambam_blood`.
- 'yesh if the permitted part made the final volume; ein if the forbidden part did': `p_chizkiyah_pit`.
- 'yesh if the water fell in before the libation wine; ein if it did not': `p_yochanan_pit_shmuel`.
- 'yesh when forbidden wine is poured from a small jug; ein when permitted wine falls on forbidden, or when poured from a barrel': `p_rambam_wine`, `p_sa_wine`.
- 'yesh when poured from a small jug; ein when poured from a barrel, whose stream is thick': `p_yochanan_wine_yitzchak`.
- `l_rashi_vs_rashi` (no feature parts it). Recorded answer: Tosafot give no reconciliation.
