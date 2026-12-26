# Guide to Page 2: Competencies and Advancement

```
Aid: Guide to Page 2 · Competencies and Advancement | Kind: guide
Audience: Player
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-2 (2026-12-25)
Controlling rules: CAN-006 Competencies; CAN-004 Character Creation (7.1.9, 7.1.10, 7.1.11, canonical reconciliation); CAN-001 Advancement and Training (F10, F10A, F10B); CAN-007 Competency Assessment Approval; CAN-024 Skills
Modules required: none
Status classes shown: Approved | Provisional ([PROVISIONAL])
This aid is derived. It is not rules authority.
```

Page 2 records competencies (named disciplines, levels I to V, complexity 1 to 7), development totals, training projects, the monthly attribute checkpoint, adaptation, credentials and occupational benefits. Skills are on [page 1](01-Page-1-Primary-Character-Sheet.md#e-skills-30-canonical-skills) and are not repeated. The sheet holds **current values**; working detail lives on the [development ledger](11-Supporting-Records-Ledger-Party-Creation.md#development-ledger-and-credential-record) with the same project ID, and nothing is credited twice. [Back to the guide index](README.md).

Illustrative arithmetic below uses a made-up competency of complexity c = 3 (an example only; real complexities come from the competency catalogue, [Competencies](../../../Rules%20and%20Mechanics/Competencies.md)).

## A. Competencies and levels

The table has ten rows. One row per unique canonical competency ID.

**Competency ID and name.**
- *What it is.* The catalogue ID and name (for example G-099 Translation fundamentals).
- *Creation.* Enter only competencies the occupation grants (occupational history) or you buy with the personal competency budget. Characters must satisfy access, sequential and supporting prerequisites (or an approved target-specific equivalency), using validated grants and earlier eligible purchases. A professional title alone does not establish competence in everything the profession does. **Duplicate canonical competency IDs merge at the highest justified level; they are never added.** No artificial ceiling applies to the number of granted competencies.
- *In play.* Add a row only when a competency project completes (section C) and the GM approves.
- *Rules.* [Character Creation, canonical reconciliation](../../../Rules%20and%20Mechanics/Character%20Creation.md#canonical-reconciliation--controlling-rules-references) (`CAN-004#canonical-reconciliation--controlling-rules-references`); [7.1.9](../../../Rules%20and%20Mechanics/Character%20Creation.md#719-competency-development) (`CAN-004#719-competency-development`).

**Complexity c (1 to 7).**
- *What it is.* The catalogue's complexity for that competency. It scales training time, personal cost and CDR.
- *Creation and in play.* Copy it from the catalogue; it never changes.
- *Rules.* [Competencies, record conventions](../../../Rules%20and%20Mechanics/Competencies.md#record-conventions) (`CAN-006#record-conventions`).

**Level acquired L (I to V).**
- *What it is.* The level you hold now (I fundamentals, II basic practical, III independent, IV advanced, V mastery). Levels progress sequentially.
- *Creation.* The higher of the occupational grant and any personal purchase. **Personal Level IV and V need documented history and GM approval.** Occupational history grants are not retroactively gated by CDR.
- *In play.* Raise it only on approved completion of the assessment for the next level (section C).
- *Rules.* [Character Creation, canonical reconciliation](../../../Rules%20and%20Mechanics/Character%20Creation.md#canonical-reconciliation--controlling-rules-references) (`CAN-004#canonical-reconciliation--controlling-rules-references`).

**Occupational level O (at most L).**
- *What it is.* The part of L that the occupation granted for free. It is the baseline for personal cost.
- *Creation.* Copy it from the occupation's grant. O cannot exceed L. O = 0 when the occupation grants nothing for this competency.
- *In play.* Does not change.
- *Rules.* [Character Creation, canonical reconciliation](../../../Rules%20and%20Mechanics/Character%20Creation.md#canonical-reconciliation--controlling-rules-references) (`CAN-004#canonical-reconciliation--controlling-rules-references`).

**Source (occupational grant / personal purchase / advancement).**
- *What it is.* How the level was obtained. Tick whichever applies; a row can combine them (occupational grant plus personal purchase).
- *In play.* Tick *advancement* when a later project completion raises L. Credentials are not a source (section F).

**Level bonus.**
- *What it is.* The bonus a competency adds to a D100 check it supports: **I +0, II +5, III +10, IV +15, V +20**. Apply the **highest relevant competency once**; bonuses never stack. CF-308: capability prerequisites and access remain separate from reliability bonuses; performance changes only where an owning rule specifies it (e.g. F21 Exceptional workmanship eligibility and thresholds). No universal result upgrade. [Competencies, CCDD-20](../../../Rules%20and%20Mechanics/Competencies.md#universal-competency-modifier-ccdd-20).
- *Calculation.* Read the bonus from L (III gives +10). It is added to the check, **not** to the underlying skill on page 1, and it is not part of an advancement roll.
- *In play.* Changes only when L changes.
- *Mistakes.* Adding the bonuses of two supporting competencies; adding the bonus into the skill value on page 1.
- *Rules.* [Skills, framework](../../../Rules%20and%20Mechanics/Skills.md#framework) (`CAN-024#framework`).

**Specialization and its contextual bonus B(L).**
- *What it is.* A focused application within an established skill or competency. It is not a separate purchase or advancement track, and it grants no unrelated competency, unrestricted professional authority or broader proficiency than the governing rules permit.
- *Creation.* Select a specialization only when its eligibility requirements are met (7.1.10 and F07.6).
- *Calculation.* B(L) = 5 × max(0, L − 1), highest applicable only (*illustrative:* L = I gives 0, III gives 10, V gives 20). The bonus applies only inside the specialization's defined scope.
- *In play.* Recalculate when L changes.
- *Rules.* [7.1.10](../../../Rules%20and%20Mechanics/Character%20Creation.md#7110-specialization-selection) (`CAN-004#7110-specialization-selection`); [canonical reconciliation](../../../Rules%20and%20Mechanics/Character%20Creation.md#canonical-reconciliation--controlling-rules-references) (`CAN-004#canonical-reconciliation--controlling-rules-references`).

**Prerequisite or qualification evidence.**
- *What it is.* The prerequisite competencies, equivalency or evidence that justified the level.
- *Creation.* Write the validated grant or earlier purchase (or the approved target-specific equivalency); the GM validates.
- *In play.* Add the assessment reference when a level is raised. Development detail stays on the ledger.
- *Rules.* [canonical reconciliation](../../../Rules%20and%20Mechanics/Character%20Creation.md#canonical-reconciliation--controlling-rules-references) (`CAN-004#canonical-reconciliation--controlling-rules-references`).

**Notes: G-099 application and language pair.**
- *What it is.* Only for **G-099**, which is one competency ID with two separately recorded applications: **written translation** and **spoken interpretation**. Write the application and the language pair (with direction).
- *Rules to apply.* A level earned in one application does not qualify the character in the other. The second application needs its own documented training or approved equivalency, its prerequisites and a successful assessment. Overlapping learning earns no duplicate training credit, CDR or PCP. The grant of occupation O-275 is written translation; that of O-283 is spoken interpretation. Each application advances I to V and is assessed separately; hours use the complexity 2 table (8 / 16 / 32 / 64 / 128 effective hours) and an hour is credited once, to one application. CDR is awarded once per level of G-099, the first time either application reaches that level. The second application is **not bought at creation**; it is acquired through play. The level covers any language pair that meets the minimum language ratings (page 5 section D). The second-application procedure is [PROVISIONAL] (playtest required).
- *Rules.* [Competencies, G-099 professional applications](../../../Rules%20and%20Mechanics/Competencies.md#g-099-professional-applications) (`CAN-006#g-099-professional-applications`).

## B. CDR, personal competency budget and learning slots

**Character Development Rating (CDR), non-spendable.**
- *What it is.* A cumulative record of development. It is **not** a currency: it never converts to skill points, and no minimum CDR is needed to start or complete a level (approved 2026-11-26). Its only mechanical use is to raise concurrent training slots (below).
- *Calculation.* CDR = the sum, over **unique** acquired competency IDs, of 100 × c × (2^L − 1). *Illustrative:* a c = 3 competency at L = III gives 100 × 3 × (8 − 1) = 2,100; at L = IV, 100 × 3 × 15 = 4,500.
- *Creation.* Calculate once from section A and write the total.
- *In play.* CDR is awarded only on approved completion of a level project, **incrementally**, once per level, using the unique outcome ID (never twice). Credentials, relationships, reputation and narrative achievements award none.
- *Rules.* [Character Creation, canonical reconciliation](../../../Rules%20and%20Mechanics/Character%20Creation.md#canonical-reconciliation--controlling-rules-references) (`CAN-004#canonical-reconciliation--controlling-rules-references`); [Approved CDR revision](../../../Rules%20and%20Mechanics/Advancement%20and%20Training.md#approved-cdr-revision--2026-11-26).

**Personal competency budget at creation: ___ spent.**
- *What it is.* The points available at creation for personal competency purchases. **The campaign configuration sets the amount**; the Foundation supplies none (the Blackbox reference bundles use 10, 15 and 20). Unspent points expire.
- *Calculation.* Personal cost per competency = c × [M(L) − M(O)], where M(0) = 0 and M(L) = 2^(L−1) otherwise. *Illustrative:* c = 3, L = III, O = I gives M(3) = 4 and M(1) = 1, so cost = 3 × (4 − 1) = 9. For O = 0, L = II: M(2) = 2, cost 3 × 2 = 6.
- *Creation.* Add up costs and write the total spent; the rule requires the total to stay within the campaign's budget.
- *In play.* Nothing: this field is closed after creation. Later development uses projects (section C), not the budget. A transitional character gets no second creation budget.
- *Rules.* [7.1.3](../../../Rules%20and%20Mechanics/Character%20Creation.md#713-campaign-configuration) (`CAN-004#713-campaign-configuration`); [7.1.9](../../../Rules%20and%20Mechanics/Character%20Creation.md#719-competency-development) (`CAN-004#719-competency-development`).

**Training-capacity base (campaign-selected).**
- *What it is.* The concurrent training slots the campaign gives before any CDR bonus (the Blackbox reference bundles use 2, 3 and 4). A campaign configuration value; leave blank until the campaign states it.
- *Rules.* [Campaign Profiles](../../../Rules%20and%20Mechanics/Campaign%20Profiles.md); [Catalogue Interfaces](../../../Rules%20and%20Mechanics/Catalogue%20Interfaces.md#catalogue-interfaces) (`CAN-098#catalogue-interfaces`).

**Threshold bonus slots from CDR (CCDD-12).**
- *What it is.* The extra slots earned when CDR reaches the campaign's thresholds. Take the **highest** threshold bonus that applies. Thresholds are campaign values; leave blank until stated.
- *In play.* Recheck after each CDR increase.
- *Rules.* [Advancement and Training MC-05](../../../Rules%20and%20Mechanics/Advancement%20and%20Training.md#mc-05-learning-capacity-by-configuration-blackbox-reference-bundles).

**Total concurrent training slots; slots in use now; career retraining subset.**
- *What they are.* Total slots = base + highest threshold bonus. Fill one box per project in use. **Only projects that are active or assessment pending use a slot**; a paused project keeps its hours and releases the slot. Career retraining is a project **classification** inside the shared capacity, not a second reward (the Blackbox reference subsets are 1/1/2; record the campaign's, if used).
- *In play.* Fill and clear boxes as projects change state. A transition reevaluates access and capacity without erasing earned progress.
- *Rules.* [Shared development ledger](../../../Rules%20and%20Mechanics/Advancement%20and%20Training.md#5-shared-development-ledger) (`CAN-001#5-shared-development-ledger`).

## C. Training and development record

One line per project; the same project ID on every continuation line; detail on the [ledger](11-Supporting-Records-Ledger-Party-Creation.md#development-ledger-and-credential-record).

**Project ID and Type.**
- *What they are.* A unique ID, and the type: competency next level, adaptation milestone, language modality, general skill practice or career retraining (a classification, not an extra reward).
- *Creation.* Normally empty. Create projects only for agreed history or for transition objectives.
- *In play.* Open a project when work begins; every continuation line repeats the ID. **No activity or hour is credited to two projects.** A language modality project records language, modality, prior and target rating, takes one slot and earns no CDR or PCP.
- *Rules.* [Shared development ledger](../../../Rules%20and%20Mechanics/Advancement%20and%20Training.md#5-shared-development-ledger) (`CAN-001#5-shared-development-ledger`).

**Target and context; Prior → target level.** The competency (or skill, deficit, language modality) and the level change, always the **next** sequential level. The assessment for a level cannot be certified by an example at an earlier level.

**Hours required / credited.**
- *What it is.* Required effective hours (from the competency's complexity table, MC-03; for example complexity 2: 8 / 16 / 32 / 64 / 128) and the hours credited so far.
- *In play.* Credit active hours once, to one project. **Hours make the character eligible for assessment; they do not make the character proficient.** Daily training time is guidance, not an entitlement (crisis 0 to 1 hours, full-time work 1 to 2, moderate duties 2 to 4, dedicated study 4 to 8, intensive programme 8 to 10 where plausible).
- *Rules.* [MC-03 Training hours by complexity](../../../Rules%20and%20Mechanics/Advancement%20and%20Training.md#mc-03-training-hours-by-complexity-core).

**State.** Planned, locked, ready, active, paused, assessment pending, completed. Only *active* and *assessment pending* use a slot.

**Assessment reference and evidence IDs; Result and GM approval.**
- *In play.* Follow the seven-step workflow: identify the competency and next level; verify prerequisites, access, resources and capacity; record qualifying time; confirm assessment eligibility and reference; adjudicate the fictional assessment (no extra universal certification roll); on approved completion record the new level, award the incremental CDR once, mark completed and release the slot; on failure retain eligible hours, record the deficiency and require corrective practice. Missing mandatory evidence keeps the project **pending or paused**; the common rubric does not waive it. The GM adjudicates evidence in the fiction; you are never asked to perform a real-world task.
- *Rules.* [R-01.1](../../../Rules%20and%20Mechanics/Competency%20Assessment%20Approval.md#r-011--common-competency-assessment-rubric) (`CAN-007#r-011--common-competency-assessment-rubric`); [R-01.2](../../../Rules%20and%20Mechanics/Competency%20Assessment%20Approval.md#r-012--advancement-workflow) (`CAN-007#r-012--advancement-workflow`); [R-01.3](../../../Rules%20and%20Mechanics/Competency%20Assessment%20Approval.md#r-013--assessment-ledger) (`CAN-007#r-013--assessment-ledger`).

**CDR change and unique outcome ID.**
- *In play.* Write the CDR increment (the difference between the new level's cumulative CDR and the old one) and the unique outcome ID. **On resumption of a carried-over project, check the outcome ID before posting any award** so an outcome is applied once.
- *Example (illustrative).* A c = 3 competency rising III → IV changes CDR from 2,100 to 4,500, an increment of 2,400.

## D. Attribute checkpoint record

- *What it is.* The monthly check for one nominated attribute, separate from skill marks. It adds no die, pool or track.
- *Creation.* Leave blank.
- *In play.* At most **one check per character per in-world month** (at least 30 days since the last), for **one** nominated attribute, which the GM approves after sustained, documented, relevant work for at least 30 in-world days. The record shows **at least 20 active hours** of that work in the period, without double-counting hours already credited to a skill mark (approved 2026-12-01). Roll D100 against the attribute's **Base** (not the effective score): a result **strictly above** Base gives **+1**, to the natural ceiling of 100; there is no D20 increase, no modifier and no second check in the month. The same attribute may be nominated in consecutive months. On success, recalculate the dependent statistics (page 1 section C) and skill bases; current Health, Stamina and Stress are not refilled. **At a close that has both skill marks and an attribute check, resolve all skill marks first, then the attribute check; a skill-base change applies from the next close** (approved 2026-12-01). Write the date of the previous checkpoint so the 30-day gap can be checked.
- *Note on failed checks.* A failed check is a used checkpoint. Whether the same evidence may be reused the next month is **not approved** (judgment call A3 is Proposed): ask the GM; do not assume either way.
- *Pacing note.* The monthly success chance is 100 minus the current value, in percent, so low attributes rise faster; the expected-month figures are provisional observations ([PROVISIONAL]).
- *Example (rule's own).* Priya (PER 52) logs 24 active hours across 31 days; the GM approves. D100 52 is not above 52, so no change and the month is used. Next month with new work, D100 53 succeeds: PER 53. Her skill base from PER stays floor(53 ÷ 2) = 26 (as floor(52 ÷ 2) = 26) but Initiative is recalculated.
- *Mistakes.* Comparing the roll with the effective score; resolving the attribute before the skill marks; rolling a D20 increase.
- *Rules.* [F10B, three checkpoints](../../../Rules%20and%20Mechanics/Advancement%20and%20Training.md#1-three-checkpoints) (`CAN-001#1-three-checkpoints`); [attribute advancement](../../../Rules%20and%20Mechanics/Advancement%20and%20Training.md#3-attribute-advancement) (`CAN-001#3-attribute-advancement`); [order at a close](../../../Rules%20and%20Mechanics/Advancement%20and%20Training.md#4-order-at-a-close-approved-2026-12-01) (`CAN-001#4-order-at-a-close-approved-2026-12-01`); [judgment-call register](../../../Rules%20and%20Mechanics/Advancement%20and%20Training.md#7-judgment-call-register) (`CAN-001 (section 7, Judgment-call register; no separate index row)`); [F10 §2](../../../Rules%20and%20Mechanics/Advancement%20and%20Training.md#2-attributes) (`CAN-001#2-attributes`).

## E. Adaptation deficits and milestones

- *What it is.* A **context-specific** deficit, tracked **separately** from the underlying skill (for example after changing setting, tools or conditions). Bands: **0 / 5 / 10 / 15 / 20 / 25**. Only the **largest** relevant deficit applies; overlapping contexts never stack, and profile defaults are not stacked. Prior relevant history can reduce or waive a deficit.
- *Creation.* Write a deficit only if the campaign or your history supplies one (a transitional character). Declare learning objectives at the transition on the [development plan](11-Supporting-Records-Ledger-Party-Creation.md#character-development-plan).
- *In play.* Each **distinct accepted milestone** removes min(5, outstanding deficit). Evidence types: familiarization, guided practice, independent application, advanced adaptation. They are evidence types, **not** automatic weekly awards. Normally at least 8 active hours plus a demonstration, or GM-approved equivalent field experience. Evidence is never duplicated: an activity that earns a milestone cannot also award a competency level. Missing facilities remain feasibility constraints. Write the deficit after each milestone. Milestones can be tracked as projects in section C.
- *Example (rule's own).* A skill of 75 with a deficit of 10 resolves at 65 before other modifiers; two distinct accepted milestones restore 75.
- *Provisional.* The deficit numbers need playtest [PROVISIONAL where the owning section so states].
- *Rules.* [Adaptation](../../../Rules%20and%20Mechanics/Advancement%20and%20Training.md#4-adaptation) (`CAN-001#4-adaptation`).

## F. Professional credentials

- *What it is.* A record of what an institution or community **recognizes**. A credential never adds skill, levels, bonuses or CDR. A valid document does not grant competence or universal authority, and an expired one does not erase learned competence. Procedure is [PROVISIONAL] (author decision D3, 2026-12-13; playtest required).
- *Creation.* List only credentials supported by the occupation and campaign (there is no blanket credential grant from an occupation). Record credentials and actual appointment separately. Keep the related competency in section A.
- *Fields.* Title and type; issuer or recognized authority; holder; scope; issue date; expiry (or "none"); restrictions; evidence reference; status (valid, expired, suspended, revoked, unverified). Statuses are descriptive and add no modifier.
- *In play.* **Before applying** the GM states the requirements (scope, required competencies, levels or evidence, how assessed, time, cost, validity period, renewal needs; "none" and "no expiry" are allowed). Acquire by meeting the stated requirements (training toward them is an ordinary project in section C; the credential itself uses no slot and earns no hours), applying and paying the stated cost once, and letting the stated time pass on the campaign calendar (waiting time is not training time). The GM records **granted**, **refused** (with the missing item) or **pending**; only a genuinely uncertain review calls for a roll. After a refusal you may apply again once the missing item is supplied. **Validity:** recognized within its scope by its issuer and anyone who accepts that issuer; someone who cannot check it may treat it as unverified; it may not be recognized in another place or profile. **Renewal:** apply before expiry with the stated evidence, time and cost; a renewal pending at expiry is valid only if the issuer's terms say so, otherwise the status becomes expired. **Suspension:** for a stated, recorded cause; no authority while suspended; returns to valid with the original expiry when the condition is met. **Revocation:** for a stated, recorded cause after the holder may answer; a revoked credential cannot be renewed (a new application is needed if allowed). Expiry, suspension or revocation removes recognition only; competence and CDR stay.
- *Mistakes.* Treating a credential as a skill bonus; counting training time for the credential itself; assuming a credential works in another profile or place.
- *Rules.* [Credentials](../../../Rules%20and%20Mechanics/Advancement%20and%20Training.md#4-professional-credentials-block-54) (`CAN-001#4-professional-credentials-block-54`); [Credential procedure](../../../Rules%20and%20Mechanics/Advancement%20and%20Training.md#credential-procedure-author-decision-d3-2026-12-13-provisional-playtest-required) (`CAN-001#credential-procedure-author-decision-d3-2026-12-13-provisional-playtest-required`).

## G. Occupation-related benefits and advantage

**Primary occupational advantage (one only) and its verification.**
- *What it is.* At creation the character takes **one primary advantage**; secondary backgrounds add none. Choose one grounded benefit: a professional contact (a named, willing person with stated access and limits); institutional access (a specific facility or service while the institution exists); a practiced workflow (once per in-world day, halve routine setup time for a familiar task; never training or a hazardous procedure); resource familiarity (identify ordinary supplies of the profession without a roll when obvious); or a mentor relationship (a named instructor, with availability and costs). The GM may approve an equivalent bounded benefit.
- *What it never gives.* Guaranteed success, rerolls, combat bonuses, free resources or universal access, and **no automatic mechanical modifier** unless a rule establishes one.
- *Creation.* Write the single chosen advantage and what the GM verified (the person, facility or instructor, with its limits).
- *In play.* Further advantages are earned in play, access can lapse, and a career change grants none automatically. Record changes here.
- *Rules.* [7.1.11](../../../Rules%20and%20Mechanics/Character%20Creation.md#7111-personal-history-and-occupational-advantages) (`CAN-004#7111-personal-history-and-occupational-advantages`).

**Occupation-related competencies and benefits granted.** List the IDs (cross-reference section A); no automatic modifier unless a rule establishes one.

**Qualifications held.** Cross-reference to section F. [Occupations](../../../Rules%20and%20Mechanics/Occupations.md).
