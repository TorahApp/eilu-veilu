# Logic check for שליחות (`shlichut`)

A candidate is a question to check against the text, not a finding. A proposed distinction is the checker's, not the Gemara's.

These are machine-generated questions. `tools/stance_logic.py` asks, for each reading of each authority, whether his stances in this map could be one rule written in the principle's case features (`feature_schema`). It sees only what the map records. A proposed distinction or a missing value it asks for is the checker's question, never a claim about what the Gemara says or about how the sugya answers. A value goes into the data only with a source in the case's `features_note`, never because the checker wanted it. The file is regenerated from the JSON; do not edit it by hand.

## How to read this page

- **Reading (frame)**: one authority as one reader reports him: his own words and the anonymous Gemara's (*plain*), or a named reader's rows over the plain rows of the cases that reader does not speak to. A reader's row replaces a plain row when it covers the same sub-situation: it has no condition, the plain row has none, or both have the same condition. Rows on different branches, and alternative readings whose stances differ, go into separate frames. Where a reader has no row on a branch, the checker pairs the reader's rows with the branch's and says so. Two named readers are never mixed (`tools/find_tensions.py` compares them).
- **Which rows count**: live `yesh`, `ein` and `safek` rows, and structured splits, whose two sides count as two rows. A teiku `safek` (the text's doubt), a `not_this_principle` row and a dropped row add nothing. A row the text only raises (*possible*) is left out. A plain-text split cannot be placed. A plain-text condition is not read: the row counts for its case as recorded, and is listed under "Conditions outside the schema".
- **Values**: a row covers the values its structured condition lists on the features it names, and only its case's own value on every other feature. Where a case has no recorded value for a feature, that value is unknown: one value, the same for every row in that case, and inside what that case's own conditions allow.
- **Fits**: a set of features S fits a reading when one shared choice of the unknown values (a *fill*) makes every two clashing rows differ on some feature in S. Then some rule that reads only S gives every row its stance. **Fits as recorded**: no fill is needed. **Fits if filled**: the listed fill is the smallest that works (counted in unknown values assigned); another fill may work too. **No completion fits**: under every fill some rows clash with nothing in S between them; the rows listed are a core, a set no fill can part together.
- A fit is a consistency check on the map, not the authority's reason. *Degenerate* marks a fit in which every value combination holds one case only: it relabels the cases rather than grouping them. Rows marked *model-inferred* are our own reading.

Features: `question`, what the ruling answers (chalot: does the agent's act take effect for the sender? (שלוחו של אדם כמותו); chiyuv: is the sender liable for the agent's transgression? (שליח לדבר עבירה)), `verse`, what Scripture says (includes: a verse adds the agent (לרבות את השליח); limits: a verse limits it to the man himself (״ידו״ – ולא יד שלוחו); general: no verse of its own; the general rule (בכל התורה כולה)), `agent`, who the agent is (for a gentile, agent or sender) (bound: within that law himself (ישנו בתורת), or himself liable for that sin (בר חיובא); not_bound: one of two things: outside that law, as a slave is for a get (אינו בתורת), or not himself liable for that sin (לאו בר חיובא); gentile: a gentile is the agent or the sender (אין שליחות לגוי); no_daat: a deaf-mute, shoteh or minor (לאו בני שליחות)), `choice`, can the agent refuse (can_refuse: he can (אי בעי עביד, אי בעי לא עביד); no_choice: he has no choice (בעל כרחיה)), `matter`, what is entrusted (maaseh: an act or a thing handed over (מעשה); mili: words alone (מילי); hanaah: an act the agent enjoys (זה נהנה)), `mission`, what the agent did with it (done: did as he was told (עשה שליחותו); deviated: changed it or spoiled it (לא עשה שליחותו)).
Rows the text only raises (certainty: possible), left out of every reading: `p_rema_borrow`.

## 1. Readings no completion fits

Under every choice of the unknown values, some of these rows clash with no feature in the schema between them, or their conditions leave a case no value at all. Either a distinction the schema lacks separates them, or a row or a recorded value is wrong.

None.

## 2. Known contradictions (`contradicts` links)

For each link: what kind of answer the map records, then how the case features part the two ends. A feature that parts them is not proof that the recorded answer uses it.

- **`l_ravina_steal_kashya`** (Ravina; raised by the Gemara; outcome answered): `p_ravina_steal` (ein in `sent_to_steal`, per the Gemara, maskana) [where question is chiyuv, agent is bound, choice is can_refuse/no_choice] vs `p_ravina_divorcee` (yesh in `kohen_divorcee`, per the Gemara, maskana) [where question is chiyuv, agent is not_bound, choice is can_refuse/no_choice]. The map records an answer. Features: recorded case values part the two ends on `agent`, a feature these readings name. Whether the recorded answer rests on it is for a reader to check. In the whole reading of `p_ravina_steal`, {agent} fits as recorded. In the whole reading of `p_ravina_divorcee`, {agent} fits as recorded. Recorded answer: A woman and a slave are liable and only cannot pay now; a divorced woman or freed slave must pay. So they are not like an agent outside the prohibition. Sources: Bava Metzia 10b:12; Bava Metzia 10b:13; Bava Metzia 10b:15; Bava Metzia 10b:16.
- **`l_shmuel_words_tell`** (Shmuel; raised by the Gemara; outcome answered): `p_shmuel_words` (ein in `words_to_agent`, per the Gemara, maskana) [plain-text condition, not read: 'the husband did not say 'tell''] vs `p_shmuel_tell` (yesh in `tell_the_scribe`, per the Gemara, maskana) [plain-text condition, not read: 'the husband said 'tell'']. The map records an answer. Features: the recorded values do not part the ends. The smallest fill found that would: `tell_the_scribe.verse` = includes, `words_to_agent.verse` = general (not recorded; other unrecorded values may also part them). Recorded answer: Shmuel follows R. Yose where the husband did not say 'tell', and disagrees with him where he did (Rashi 67a:5:3-4). Sources: Gittin 66b:12; Gittin 66b:7; Gittin 67a:5; Rashi on Gittin 67a:5:3; Rashi on Gittin 67a:5:4.

## 3. Readings with clashing rows

13 readings with rows whose stances clash; 41 hold one stance throughout (or have one row).

### Anonymous Mishna, Meilah 20a-21a, plain reading

Frame `mishna_meilah/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `mission`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {mission}: fits as recorded
- {choice}: fits if filled (2 values): `meilah_deviated.choice` = no_choice, `meilah_done.choice` = can_refuse

Rows: `p_mishna_meilah` (yesh in `meilah_done`, per own words, maskana); `p_mishna_meilah_dev` (ein in `meilah_deviated`, per own words, maskana) [where mission is deviated].

Sources: Meilah 20a:12; Kiddushin 42b:9; Meilah 20a:13.

### Anonymous Mishna, Meilah 20a-21a, as R. Elazar reads it

Frame `mishna_meilah/r_elazar`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `mission`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {mission}: fits as recorded
- {choice}: fits if filled (2 values): `meilah_deviated.choice` = no_choice, `meilah_done.choice` = can_refuse

Rows: `p_mishna_meilah` (yesh in `meilah_done`, per own words, maskana); `p_mishna_meilah_dev` (ein in `meilah_deviated`, per own words, maskana) [where mission is deviated].

Sources: Meilah 20a:12; Kiddushin 42b:9; Meilah 20a:13.

### Anonymous Mishna, Meilah 20a-21a, as R. Yochanan reads it

Frame `mishna_meilah/r_yochanan`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `mission`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {mission}: fits as recorded
- {choice}: fits if filled (2 values): `meilah_deviated.choice` = no_choice, `meilah_done.choice` = can_refuse

Rows: `p_mishna_meilah` (yesh in `meilah_done`, per own words, maskana); `p_mishna_meilah_dev` (ein in `meilah_deviated`, per own words, maskana) [where mission is deviated].

Sources: Meilah 20a:12; Kiddushin 42b:9; Meilah 20a:13.

### Rambam (Mishneh Torah), plain reading

Frame `rambam/plain`. 19 rows count, 78 clashing pairs. Features named in its rows' conditions: `question`, `verse`, `agent`, `matter`, `mission`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {mission}: fits if filled (10 values): `borrow_with_owner.mission` = deviated, `fire_competent.mission` = deviated, `fire_minor.mission` = deviated, `gentile_loan.mission` = deviated, `gentile_teruma.mission` = deviated, `laying_hands.mission` = deviated, `sent_to_kill.mission` = deviated, `slave_get.mission` = deviated, `vows_guardian.mission` = deviated, `words_to_agent.mission` = deviated
- {choice}: fits if filled (19 values): `agent_price_error.choice` = no_choice, `borrow_with_owner.choice` = no_choice, `deposit_misuse.choice` = can_refuse, `divorce_betrothal.choice` = can_refuse, `fire_competent.choice` = no_choice, `fire_minor.choice` = no_choice, `gentile_loan.choice` = no_choice, `gentile_teruma.choice` = no_choice, `laying_hands.choice` = no_choice, `meilah_deviated.choice` = no_choice, `meilah_done.choice` = can_refuse, `pesach_agent.choice` = can_refuse, `sent_to_kill.choice` = no_choice, `slave_get.choice` = no_choice, `teruma_agent.choice` = can_refuse, `thief_slaughter.choice` = can_refuse, `vows_guardian.choice` = no_choice, `words_to_agent.choice` = no_choice, `wrong_place.choice` = no_choice

Rows: `p_rambam_betrothal` (yesh in `divorce_betrothal`, per own words, maskana); `p_rambam_borrow` (ein in `borrow_with_owner`, per own words, maskana) [where verse is limits]; `p_rambam_deposit` (yesh in `deposit_misuse`, per own words, maskana); `p_rambam_fire` (ein in `fire_competent`, per own words, maskana) [where question is chiyuv, verse is general]; `p_rambam_fire_minor` (ein in `fire_minor`, per own words, maskana) [where agent is no_daat]; `p_rambam_gentile` (ein in `gentile_loan`, per own words, maskana) [where agent is gentile]; `p_rambam_gentile_teruma` (ein in `gentile_teruma`, per own words, maskana) [where agent is gentile]; `p_rambam_hands` (ein in `laying_hands`, per own words, maskana) [where verse is limits]; `p_rambam_kill` (ein in `sent_to_kill`, per own words, maskana) [where verse is limits]; `p_rambam_meilah` (yesh in `meilah_done`, per own words, maskana) [plain-text condition, not read: 'me'ilah alone, with no other prohibition mixed in ('אלא במעילה לבדה שלא יתערב עמה אסור אחר')']; `p_rambam_meilah_dev` (ein in `meilah_deviated`, per own words, maskana) [where mission is deviated]; `p_rambam_pesach_agent` (yesh in `pesach_agent`, per own words, maskana) *(model-inferred)*; `p_rambam_place` (ein in `wrong_place`, per own words, maskana) [where mission is deviated]; `p_rambam_price` (ein in `agent_price_error`, per own words, maskana) [where mission is deviated]; `p_rambam_slaughter` (yesh in `thief_slaughter`, per own words, maskana); `p_rambam_slave` (ein in `slave_get`, per own words, maskana) [where question is chalot, agent is not_bound]; `p_rambam_teruma_agent` (yesh in `teruma_agent`, per own words, maskana); `p_rambam_vows` (ein in `vows_guardian`, per own words, maskana) [where verse is limits]; `p_rambam_words` (ein in `words_to_agent`, per own words, maskana) [where matter is mili].

Sources: Mishneh Torah, Marriage 3:14; Mishneh Torah, Marriage 3:15; Mishneh Torah, Divorce 6:3; Mishneh Torah, Borrowing and Deposit 2:5; Mishneh Torah, Robbery and Lost Property 3:11; Mishneh Torah, Damages to Property 14:6; Mishneh Torah, Trespass 7:2; Mishneh Torah, Damages to Property 14:5; Mishneh Torah, Agents and Partners 2:2; Mishneh Torah, Agents and Partners 2:1; Mishneh Torah, Creditor and Debtor 5:3; Mishneh Torah, Ownerless Property and Gifts 4:6; Mishneh Torah, Heave Offerings 4:1; Mishneh Torah, Heave Offerings 4:2; Mishneh Torah, Sacrificial Procedure 3:8; Mishneh Torah, Murderer and the Preservation of Life 2:2; Mishneh Torah, Murderer and the Preservation of Life 2:3; Mishneh Torah, Trespass 7:1; Mishneh Torah, Paschal Offering 3:2; Mishneh Torah, Paschal Offering 3:3; Mishneh Torah, Marriage 7:21; Mishneh Torah, Agents and Partners 1:2; Mishneh Torah, Theft 2:10; Mishneh Torah, Theft 3:6; Mishneh Torah, Marriage 3:17; Mishneh Torah, Divorce 6:6; Mishneh Torah, Heave Offerings 4:7; Mishneh Torah, Vows 13:9; Mishneh Torah, Divorce 2:5; Maggid Mishneh on Mishneh Torah, Divorce 2:6:1.

### Rambam (Mishneh Torah), as Maggid Mishneh (R. Vidal of Tolosa) reads it

Frame `rambam/maggid_mishneh`. 21 rows count, 104 clashing pairs. Features named in its rows' conditions: `question`, `verse`, `agent`, `matter`, `mission`.
Under those features: fits if filled: `gentile_loan.matter` = maaseh, `gentile_loan_strict.matter` = hanaah, `gentile_loan_strict.mission` = done, `tell_the_scribe.mission` = done, `vows_guardian.matter` = maaseh, `words_to_agent.mission` = deviated.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {mission}: fits if filled (12 values): `borrow_with_owner.mission` = deviated, `fire_competent.mission` = deviated, `fire_minor.mission` = deviated, `gentile_loan.mission` = deviated, `gentile_loan_strict.mission` = done, `gentile_teruma.mission` = deviated, `laying_hands.mission` = deviated, `sent_to_kill.mission` = deviated, `slave_get.mission` = deviated, `tell_the_scribe.mission` = done, `vows_guardian.mission` = deviated, `words_to_agent.mission` = deviated
- {choice}: fits if filled (21 values): `agent_price_error.choice` = no_choice, `borrow_with_owner.choice` = no_choice, `deposit_misuse.choice` = can_refuse, `divorce_betrothal.choice` = can_refuse, `fire_competent.choice` = no_choice, `fire_minor.choice` = no_choice, `gentile_loan.choice` = no_choice, `gentile_loan_strict.choice` = can_refuse, `gentile_teruma.choice` = no_choice, `laying_hands.choice` = no_choice, `meilah_deviated.choice` = no_choice, `meilah_done.choice` = can_refuse, `pesach_agent.choice` = can_refuse, `sent_to_kill.choice` = no_choice, `slave_get.choice` = no_choice, `tell_the_scribe.choice` = can_refuse, `teruma_agent.choice` = can_refuse, `thief_slaughter.choice` = can_refuse, `vows_guardian.choice` = no_choice, `words_to_agent.choice` = no_choice, `wrong_place.choice` = no_choice

Rows: `p_rambam_betrothal` (yesh in `divorce_betrothal`, per own words, maskana); `p_rambam_borrow` (ein in `borrow_with_owner`, per own words, maskana) [where verse is limits]; `p_rambam_deposit` (yesh in `deposit_misuse`, per own words, maskana); `p_rambam_fire` (ein in `fire_competent`, per own words, maskana) [where question is chiyuv, verse is general]; `p_rambam_fire_minor` (ein in `fire_minor`, per own words, maskana) [where agent is no_daat]; `p_rambam_gentile` (ein in `gentile_loan`, per own words, maskana) [where agent is gentile]; `p_rambam_gentile_teruma` (ein in `gentile_teruma`, per own words, maskana) [where agent is gentile]; `p_rambam_hands` (ein in `laying_hands`, per own words, maskana) [where verse is limits]; `p_rambam_kill` (ein in `sent_to_kill`, per own words, maskana) [where verse is limits]; `p_rambam_meilah` (yesh in `meilah_done`, per own words, maskana) [plain-text condition, not read: 'me'ilah alone, with no other prohibition mixed in ('אלא במעילה לבדה שלא יתערב עמה אסור אחר')']; `p_rambam_meilah_dev` (ein in `meilah_deviated`, per own words, maskana) [where mission is deviated]; `p_rambam_pesach_agent` (yesh in `pesach_agent`, per own words, maskana) *(model-inferred)*; `p_rambam_place` (ein in `wrong_place`, per own words, maskana) [where mission is deviated]; `p_rambam_price` (ein in `agent_price_error`, per own words, maskana) [where mission is deviated]; `p_rambam_slaughter` (yesh in `thief_slaughter`, per own words, maskana); `p_rambam_slave` (ein in `slave_get`, per own words, maskana) [where question is chalot, agent is not_bound]; `p_rambam_strict` (yesh in `gentile_loan_strict`, per Maggid Mishneh (R. Vidal of Tolosa), maskana) [plain-text condition, not read: 'as a stringency']; `p_rambam_tell` (yesh in `tell_the_scribe`, per Maggid Mishneh (R. Vidal of Tolosa), contested) [plain-text condition, not read: 'by Torah law; by rabbinic law the get is invalid']; `p_rambam_teruma_agent` (yesh in `teruma_agent`, per own words, maskana); `p_rambam_vows` (ein in `vows_guardian`, per own words, maskana) [where verse is limits]; `p_rambam_words` (ein in `words_to_agent`, per own words, maskana) [where matter is mili].

Sources: Mishneh Torah, Marriage 3:14; Mishneh Torah, Marriage 3:15; Mishneh Torah, Divorce 6:3; Mishneh Torah, Borrowing and Deposit 2:5; Mishneh Torah, Robbery and Lost Property 3:11; Mishneh Torah, Damages to Property 14:6; Mishneh Torah, Trespass 7:2; Mishneh Torah, Damages to Property 14:5; Mishneh Torah, Agents and Partners 2:2; Mishneh Torah, Agents and Partners 2:1; Mishneh Torah, Creditor and Debtor 5:3; Mishneh Torah, Ownerless Property and Gifts 4:6; Mishneh Torah, Heave Offerings 4:1; Mishneh Torah, Heave Offerings 4:2; Mishneh Torah, Sacrificial Procedure 3:8; Mishneh Torah, Murderer and the Preservation of Life 2:2; Mishneh Torah, Murderer and the Preservation of Life 2:3; Mishneh Torah, Trespass 7:1; Mishneh Torah, Paschal Offering 3:2; Mishneh Torah, Paschal Offering 3:3; Mishneh Torah, Marriage 7:21; Mishneh Torah, Agents and Partners 1:2; Mishneh Torah, Theft 2:10; Mishneh Torah, Theft 3:6; Mishneh Torah, Marriage 3:17; Mishneh Torah, Divorce 6:6; Mishneh Torah, Creditor and Debtor 5:4; Maggid Mishneh on Mishneh Torah, Creditor and Debtor 5:4:2; Mishneh Torah, Divorce 2:6; Maggid Mishneh on Mishneh Torah, Divorce 2:6:1; Mishneh Torah, Heave Offerings 4:7; Mishneh Torah, Vows 13:9; Mishneh Torah, Divorce 2:5.

### Rava, plain reading

Frame `rava/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `verse`, `mission`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {verse}: fits if filled (1 value): `agent_price_error.verse` = general
- {mission}: fits if filled (1 value): `sent_to_steal.mission` = deviated
- {choice}: fits if filled (3 values): `agent_price_error.choice` = no_choice, `sent_to_steal.choice` = no_choice, `thief_slaughter.choice` = can_refuse

Rows: `p_rava_price` (ein in `agent_price_error`, per own words, maskana) [where mission is deviated]; `p_rava_slaughter` (yesh in `thief_slaughter`, per own words, maskana) [where verse is includes]; `p_rava_steal` (ein in `sent_to_steal`, per own words, maskana).

Sources: Kiddushin 42b:3; Bava Kamma 71a:8; Bava Metzia 8a:7; Rashi on Bava Metzia 8a:7:2.

### Ravina, plain reading

Frame `ravina/plain`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `question`, `agent`, `choice`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {agent}: fits as recorded *(degenerate)*
- {mission}: fits if filled (3 values): `gentile_loan.mission` = deviated, `kohen_divorcee.mission` = done, `sent_to_steal.mission` = deviated

Rows: `p_ravina_divorcee` (yesh in `kohen_divorcee`, per the Gemara, maskana) [where question is chiyuv, agent is not_bound, choice is can_refuse/no_choice]; `p_ravina_gentile` (ein in `gentile_loan`, per own words, maskana) [where agent is gentile]; `p_ravina_steal` (ein in `sent_to_steal`, per the Gemara, maskana) [where question is chiyuv, agent is bound, choice is can_refuse/no_choice].

Sources: Bava Metzia 10b:15; Bava Metzia 10b:16; Bava Metzia 71b:14; Bava Metzia 72a:2; Bava Metzia 10b:12; Bava Metzia 10b:13.

### Rema (R. Moshe Isserles), plain reading

Frame `rema/plain`. 5 rows count, 7 clashing pairs. Features named in its rows' conditions: `question`, `verse`, `agent`, `matter`.
Under those features: fits if filled: `sent_informer.agent` = gentile, `tell_the_scribe.agent` = bound.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {agent}: fits if filled (2 values): `sent_informer.agent` = gentile, `tell_the_scribe.agent` = no_daat
- {choice, matter}: fits if filled (2 values): `gentile_loan_strict.matter` = hanaah, `sent_to_steal.choice` = no_choice
- {question, choice}: fits if filled (3 values): `gentile_loan_strict.choice` = can_refuse, `sent_to_steal.choice` = no_choice, `tell_the_scribe.choice` = no_choice
- {verse, choice}: fits if filled (3 values): `gentile_loan_strict.verse` = includes, `sent_to_steal.choice` = no_choice, `tell_the_scribe.verse` = limits
- {matter, mission}: fits if filled (4 values): `gentile_loan_strict.matter` = hanaah, `kohen_divorcee.mission` = done, `sent_informer.mission` = done, `sent_to_steal.mission` = deviated
- {question, mission}: fits if filled (5 values): `gentile_loan_strict.mission` = deviated, `kohen_divorcee.mission` = done, `sent_informer.mission` = done, `sent_to_steal.mission` = deviated, `tell_the_scribe.mission` = done
- {verse, mission}: fits if filled (5 values): `gentile_loan_strict.verse` = includes, `kohen_divorcee.mission` = done, `sent_informer.mission` = done, `sent_to_steal.mission` = deviated, `tell_the_scribe.verse` = limits
- {choice, mission}: fits if filled (5 values): `gentile_loan_strict.choice` = can_refuse, `sent_to_steal.choice` = no_choice, `sent_to_steal.mission` = deviated, `tell_the_scribe.choice` = no_choice, `tell_the_scribe.mission` = done

Rows: `p_rema_divorcee` (yesh in `kohen_divorcee`, per own words, maskana) [where question is chiyuv, agent is not_bound]; `p_rema_informer` (yesh in `sent_informer`, per own words, maskana) [plain-text condition, not read: 'the agent is known to do this']; `p_rema_steal` (ein in `sent_to_steal`, per own words, maskana) [where question is chiyuv, verse is general, agent is bound]; `p_rema_strict` (yesh in `gentile_loan_strict`, per own words, maskana) [plain-text condition, not read: 'as a stringency']; `p_rema_tell` (safek in `tell_the_scribe`, per own words, maskana) [where matter is mili].

Sources: Shulchan Arukh, Choshen Mishpat 182:1; Shulchan Arukh, Choshen Mishpat 348:8; Shulchan Arukh, Choshen Mishpat 388:15; Shulchan Arukh, Yoreh De'ah 168:5; Shulchan Arukh, Yoreh De'ah 168:6; Shulchan Arukh, Yoreh De'ah 168:7; Shulchan Arukh, Yoreh De'ah 168:9; Shulchan Arukh, Even HaEzer 120:4.

### Shammai the Elder, as Rava reads it, taking the alternative `p_shammai_kill_heaven`

Frame `shammai/rava #p_shammai_kill_heaven`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: `matter`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {matter}: fits as recorded
- {verse}: fits if filled (2 values): `forbidden_benefit.verse` = general, `sent_to_kill.verse` = includes
- {choice}: fits if filled (2 values): `forbidden_benefit.choice` = can_refuse, `sent_to_kill.choice` = no_choice
- {mission}: fits if filled (2 values): `forbidden_benefit.mission` = deviated, `sent_to_kill.mission` = done

Rows: `p_shammai_benefit` (ein in `forbidden_benefit`, per Rava, contested) [where matter is hanaah]; `p_shammai_kill` (yesh in `sent_to_kill`, per own words, maskana).

Sources: Kiddushin 43a:13; Kiddushin 43a:8.

### Shammai the Elder, as Rava reads it, taking the alternative `p_shammai_kill_two_verses`

Frame `shammai/rava #p_shammai_kill_two_verses`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `matter`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {matter}: fits as recorded
- {verse}: fits if filled (2 values): `forbidden_benefit.verse` = general, `sent_to_kill.verse` = includes
- {choice}: fits if filled (2 values): `forbidden_benefit.choice` = can_refuse, `sent_to_kill.choice` = no_choice
- {mission}: fits if filled (2 values): `forbidden_benefit.mission` = deviated, `sent_to_kill.mission` = done

Rows: `p_shammai_benefit` (ein in `forbidden_benefit`, per Rava, contested) [where matter is hanaah]; `p_shammai_kill` (yesh in `sent_to_kill`, per own words, maskana); `p_shammai_kill_two_verses` (yesh in `sent_to_kill`, per the Gemara, contested).

Sources: Kiddushin 43a:13; Kiddushin 43a:8; Kiddushin 43a:9.

### Shammai the Elder, as Rava reads it, taking the alternative `p_shammai_kill_uriah`

Frame `shammai/rava #p_shammai_kill_uriah`. 3 rows count, 2 clashing pairs. Features named in its rows' conditions: `verse`, `matter`.
Under those features: fits as recorded.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {matter}: fits as recorded
- {verse}: fits if filled (1 value): `forbidden_benefit.verse` = general
- {choice}: fits if filled (2 values): `forbidden_benefit.choice` = can_refuse, `sent_to_kill.choice` = no_choice
- {mission}: fits if filled (2 values): `forbidden_benefit.mission` = deviated, `sent_to_kill.mission` = done

Rows: `p_shammai_benefit` (ein in `forbidden_benefit`, per Rava, contested) [where matter is hanaah]; `p_shammai_kill` (yesh in `sent_to_kill`, per own words, maskana); `p_shammai_kill_uriah` (yesh in `sent_to_kill`, per the Gemara, contested) [where verse is includes].

Sources: Kiddushin 43a:13; Kiddushin 43a:8; Kiddushin 43a:11.

### Shmuel, plain reading

Frame `shmuel/plain`. 2 rows count, 1 clashing pair. Features named in its rows' conditions: none.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {verse}: fits if filled (2 values): `tell_the_scribe.verse` = includes, `words_to_agent.verse` = general
- {agent}: fits if filled (2 values): `tell_the_scribe.agent` = gentile, `words_to_agent.agent` = bound
- {choice}: fits if filled (2 values): `tell_the_scribe.choice` = no_choice, `words_to_agent.choice` = can_refuse
- {mission}: fits if filled (2 values): `tell_the_scribe.mission` = done, `words_to_agent.mission` = deviated

Rows: `p_shmuel_tell` (yesh in `tell_the_scribe`, per the Gemara, maskana) [plain-text condition, not read: 'the husband said 'tell'']; `p_shmuel_words` (ein in `words_to_agent`, per the Gemara, maskana) [plain-text condition, not read: 'the husband did not say 'tell''].

Sources: Gittin 67a:5; Rashi on Gittin 67a:5:4; Gittin 66b:7; Gittin 66b:12; Rashi on Gittin 67a:5:3.

### Shulchan Arukh (R. Yosef Karo), plain reading

Frame `shulchan_arukh/plain`. 15 rows count, 44 clashing pairs. Features named in its rows' conditions: `question`, `verse`, `agent`, `matter`, `mission`.
Under those features: fits if filled: `gentile_loan.verse` = includes, `gentile_loan_strict.matter` = hanaah, `gentile_loan_strict.mission` = done, `gentile_loan_strict.verse` = general.

Smallest feature sets that fit, fewest fills first (each is a competing answer):

- {verse}: fits if filled (9 values): `agent_price_error.verse` = general, `fire_minor.verse` = general, `gentile_loan.verse` = general, `gentile_loan_strict.verse` = includes, `gentile_teruma.verse` = general, `slave_get.verse` = general, `tell_the_scribe.verse` = general, `words_to_agent.verse` = general, `wrong_place.verse` = general
- {mission}: fits if filled (10 values): `borrow_with_owner.mission` = deviated, `fire_competent.mission` = deviated, `fire_minor.mission` = deviated, `gentile_loan.mission` = deviated, `gentile_loan_strict.mission` = done, `gentile_teruma.mission` = deviated, `slave_get.mission` = deviated, `tell_the_scribe.mission` = deviated, `vows_guardian.mission` = deviated, `words_to_agent.mission` = deviated
- {choice}: fits if filled (15 values): `agent_price_error.choice` = no_choice, `borrow_with_owner.choice` = no_choice, `deposit_misuse.choice` = can_refuse, `divorce_betrothal.choice` = can_refuse, `fire_competent.choice` = no_choice, `fire_minor.choice` = no_choice, `gentile_loan.choice` = no_choice, `gentile_loan_strict.choice` = can_refuse, `gentile_teruma.choice` = no_choice, `slave_get.choice` = no_choice, `tell_the_scribe.choice` = no_choice, `teruma_agent.choice` = can_refuse, `vows_guardian.choice` = no_choice, `words_to_agent.choice` = no_choice, `wrong_place.choice` = no_choice

Rows: `p_sa_betrothal` (yesh in `divorce_betrothal`, per own words, maskana); `p_sa_borrow` (ein in `borrow_with_owner`, per own words, maskana) [where verse is limits]; `p_sa_deposit` (yesh in `deposit_misuse`, per own words, maskana); `p_sa_fire` (ein in `fire_competent`, per own words, maskana) [where question is chiyuv, verse is general]; `p_sa_fire_minor` (ein in `fire_minor`, per own words, maskana) [where agent is no_daat]; `p_sa_gentile` (ein in `gentile_loan`, per own words, maskana) [where agent is gentile]; `p_sa_gentile_teruma` (ein in `gentile_teruma`, per own words, maskana) [where agent is gentile]; `p_sa_place` (ein in `wrong_place`, per own words, maskana) [where mission is deviated]; `p_sa_price` (ein in `agent_price_error`, per own words, maskana) [where mission is deviated]; `p_sa_slave` (ein in `slave_get`, per own words, maskana) [where question is chalot, agent is not_bound]; `p_sa_strict` (yesh in `gentile_loan_strict`, per own words, maskana) *(model-inferred)* [plain-text condition, not read: 'as a stringency']; `p_sa_tell` (ein in `tell_the_scribe`, per own words, maskana) [where matter is mili]; `p_sa_teruma_agent` (yesh in `teruma_agent`, per own words, maskana); `p_sa_vows` (ein in `vows_guardian`, per own words, maskana) [where verse is limits]; `p_sa_words` (ein in `words_to_agent`, per own words, maskana) [where matter is mili].

Sources: Shulchan Arukh, Even HaEzer 35:1; Shulchan Arukh, Even HaEzer 140:1; Shulchan Arukh, Choshen Mishpat 346:6; Shulchan Arukh, Choshen Mishpat 292:5; Shulchan Arukh, Choshen Mishpat 418:8; Shulchan Arukh, Choshen Mishpat 418:7; Shulchan Arukh, Choshen Mishpat 188:2; Shulchan Arukh, Choshen Mishpat 188:1; Shulchan Arukh, Choshen Mishpat 243:14; Shulchan Arukh, Yoreh De'ah 168:1; Shulchan Arukh, Yoreh De'ah 168:2; Shulchan Arukh, Yoreh De'ah 331:30; Shulchan Arukh, Even HaEzer 35:7; Shulchan Arukh, Even HaEzer 141:45; Shulchan Arukh, Choshen Mishpat 182:2; Shulchan Arukh, Choshen Mishpat 182:3; Shulchan Arukh, Choshen Mishpat 123:5; Shulchan Arukh, Even HaEzer 35:6; Shulchan Arukh, Even HaEzer 141:31; Shulchan Arukh, Yoreh De'ah 168:6; Shulchan Arukh, Even HaEzer 120:4; Shulchan Arukh, Yoreh De'ah 331:29; Shulchan Arukh, Yoreh De'ah 234:30.

## 4. Values to look up

Unrecorded case values that a fit or a link above needs, most needed first. Each is a reading list: look the case up, and record the value only with a source in `features_note`. A value with no source stays out.

| Case.feature | Value | Count | Needed by |
|---|---|---|---|
| `words_to_agent.verse` | general | 3 | `shmuel/plain`, `shulchan_arukh/plain`, `l_shmuel_words_tell` |
| `agent_price_error.verse` | general | 2 | `rava/plain`, `shulchan_arukh/plain` |
| `borrow_with_owner.mission` | deviated | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `fire_competent.mission` | deviated | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `fire_minor.mission` | deviated | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `gentile_loan.mission` | deviated | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `gentile_teruma.mission` | deviated | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `laying_hands.mission` | deviated | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `sent_to_kill.mission` | deviated | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `slave_get.mission` | deviated | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `tell_the_scribe.verse` | includes | 2 | `shmuel/plain`, `l_shmuel_words_tell` |
| `vows_guardian.mission` | deviated | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `words_to_agent.mission` | deviated | 2 | `rambam/plain`, `rambam/maggid_mishneh` |
| `fire_minor.verse` | general | 1 | `shulchan_arukh/plain` |
| `gentile_loan.verse` | general | 1 | `shulchan_arukh/plain` |
| `gentile_loan_strict.mission` | done | 1 | `rambam/maggid_mishneh` |
| `gentile_loan_strict.verse` | includes | 1 | `shulchan_arukh/plain` |
| `gentile_teruma.verse` | general | 1 | `shulchan_arukh/plain` |
| `sent_informer.agent` | gentile | 1 | `rema/plain` |
| `slave_get.verse` | general | 1 | `shulchan_arukh/plain` |
| `tell_the_scribe.agent` | no_daat | 1 | `rema/plain` |
| `tell_the_scribe.mission` | done | 1 | `rambam/maggid_mishneh` |
| `tell_the_scribe.verse` | general | 1 | `shulchan_arukh/plain` |
| `wrong_place.verse` | general | 1 | `shulchan_arukh/plain` |

## 5. Dropped rows put back

Each dropped row (rejected, reversed, hava amina, deflected) is put back into its reading in place of the rows it covers in its case, and checked under the features the reading names (the whole schema when it names none). This is a counterfactual test of the map, not a reconstruction of what the Gemara first thought. A row that fits may have been dropped for another reason (an emendation, a proof elsewhere, a swap).

- `p_ashi_gentile_sender` (yesh in `gentile_loan`, per own words, rejected) [plain-text condition, not read: 'an Israelite as a gentile's agent, not a gentile as ours'] in `rav_ashi/plain` (the reading names no feature, so tested on the whole schema: `question`, `verse`, `agent`, `choice`, `matter`, `mission`): fits with the other rows of that reading. Sources: Bava Metzia 71b:12; Bava Metzia 71b:13.
- `p_ashi_gentile_teruma_only` (yesh in `gentile_loan`, per own words, rejected) [plain-text condition, not read: 'outside teruma'] in `rav_ashi/plain` (the reading names no feature, so tested on the whole schema: `question`, `verse`, `agent`, `choice`, `matter`, `mission`): fits with the other rows of that reading. Sources: Bava Metzia 71b:9; Bava Metzia 71b:10; Bava Metzia 71b:11.
- `p_mishna_minor_first` (yesh in `meilah_minor`, per the Gemara, deflected) in `mishna_meilah/plain` (tested on the features that reading names: `mission`): fits with the other rows of that reading. Sources: Meilah 21a:3; Meilah 21a:7.
- `p_yonatan_pesach_first` (yesh in `pesach_agent`, per the Gemara, deflected) in `r_yonatan/plain` (the reading names no feature, so tested on the whole schema: `question`, `verse`, `agent`, `choice`, `matter`, `mission`): fits with the other rows of that reading. Sources: Kiddushin 42a:1; Kiddushin 42a:2.
- `p_yose_tell_first` (yesh in `tell_the_scribe`, per the Gemara, rejected) in `r_yose/plain` (tested on the features that reading names: `matter`): conflicts with that reading whatever the unknown values: `p_yose_tell_first` (yesh) against `p_yose_words` (ein). Sources: Gittin 66b:13; Gittin 66b:3; Gittin 66b:7.

## 6. Conditions outside the schema

Plain-text conditions the checker does not read, and known contradictions no schema feature parts. Each is a candidate for a new feature, or for writing the condition in the existing ones.

- 'an Israelite as a gentile's agent, not a gentile as ours': `p_ashi_gentile_sender`.
- 'as a rabbinic stringency': `p_baraita_strict`.
- 'as a stringency': `p_rambam_strict`, `p_sa_strict`, `p_rema_strict`.
- 'by Torah law; by rabbinic law the get is invalid': `p_rambam_tell`.
- 'me'ilah alone, with no other prohibition mixed in ('אלא במעילה לבדה שלא יתערב עמה אסור אחר')': `p_rambam_meilah`.
- 'outside teruma': `p_ashi_gentile_teruma_only`.
- 'the agent is known to do this': `p_rema_informer`.
- 'the husband did not say 'tell'': `p_shmuel_words`.
- 'the husband said 'tell'': `p_shmuel_tell`.
- 'three, told to give': `p_ono_words`.
- 'three, told to give and not to write': `p_meir_words`.
