# Injuries and Recovery

**(P) marker (CF-301).** A (P) on an owner-approved working value or judgment call means **Provisional**, with playtesting or calibration outstanding. A genuinely unapproved mechanic marked (P) is **Proposed** and deferred outside v1.0. The marker alone establishes neither approval nor classification; the controlling owner decision determines the status. See the [glossary ruling](Game%20Foundations.md#block-3-glossary-supplement-p).

## U09 — Full recovered owner-approved design provisions

**Source:** Jay-supplied discussion text, 20 December 2026, lines 4663–4952, 5076–5223; explicit owner approval at line 5262. This is the detailed approved package content, not an abbreviated approval-register entry. Original proposal wording, examples, and status qualifications are retained; proposal wording in a package approved as a whole does not promote individually provisional mechanics, illustrative examples, or future module requirements to executable rules. Existing calibrated procedures and later owner rulings remain authoritative for their scope.

**Related owning provisions:** [Disease](Disease.md). The whole package is distributed across these files; consult the linked sections rather than creating another mechanical authority.

The objective is to establish a universal health system that supports different species, physiological characteristics, medical technologies and supernatural healing without requiring each game to develop independent health mechanics.

In Avendria's Legacy, a healer, physician and divine practitioner should all interact with the same underlying health system, even though their treatment methods and capabilities differ.

### 1. Universal health system

Retain the existing Health Points (HP) calculation for living characters.

**Maximum HP:** `HPmax = max(1, floor((STR + CON) / 10))`.

Effective attributes are used in the calculation.

Character health calculator

Strength

60

Constitution

60

Willpower

50

Maximum HP

12

Stamina

55

Recovery rating

56

Existing baseline formulas, before any future species-specific exceptions.

Individual species and creature modules may establish explicitly defined physiological exceptions for larger creatures, unusual anatomy, constructs, undead and supernatural entities. The approved procedure is [Species and Physiology section 8](Species%20and%20Physiology.md#8-physiological-needs-e01-d09-owner-clarification): a need is normal, modified or not applicable, recovery thresholds and rates stay the same, and no being recovers more than the human reference in the same interval.

### 2. Injury severity

Retain the existing injury classifications.

| Penetrating harm | Severity | Applicable penalty |
| --- | --- | --- |
| 0 | None | None |
| 1 | Minor | None |
| 2–3 | Moderate | −10 |
| 4–6 | Severe | −20 |
| 7+ | Critical | −30 or infeasible |

Injury severity is determined by penetrating harm before it is limited by remaining HP.

Only the highest applicable injury penalty applies to an affected task. Existing combined injury, stress and condition penalty rules remain unchanged.

### 3. Incapacitation and mortality

Retain the existing deterioration system.

Character reaches 0 HP

Incapacitated — not automatically dead

Stable

No deterioration while stable.

Eligible recovery required.

Unstable

Deterioration progresses.

Three boxes by default.

Recovery

Rest, treatment and reassessment.

Mortality outcome

If the deterioration limit is reached before stabilization.

Retain the existing mortality configurations:

| Lethality configuration | Deterioration boxes |
| --- | --- |
| Forgiving | 4 |
| Standard | 3 |
| Unforgiving | 2 |

The separately approved Gentle and No Death mortality alternatives remain optional campaign choices.

### 4. Natural recovery

Retain the existing Recovery Rating calculation.

**Recovery rating:** `R = floor((2 × CON + WIL) / 3)`.

| Recovery rating | HP restored per eligible 24 hours |
| --- | --- |
| Below 60 | 1 |
| 60 or higher | 2 |
| Qualifying successful care | Additional 1 |

The care bonus requires a strong or better result with adequate resources. Maximum ordinary recovery remains 3 HP per eligible 24-hour interval.

Injury penalties require both restored HP and the applicable minimum eligible rest period.

Minimum injury recovery periods

| Severity | Minimum eligible rest |
| --- | --- |
| Minor | 1 day |
| Moderate | 3 days |
| Severe | 7 days |
| Critical | 14 days |

Eligible rest days, not guaranteed recovery dates. Persistent conditions may require further reassessment.

### 5. Universal treatment framework

This is where the system becomes particularly useful across different genres.

| Treatment category | Example application |
| --- | --- |
| Natural recovery | Rest and recuperation |
| Conventional medicine | Physicians and medical practitioners |
| Herbal medicine | Herbalists and healers |
| Alchemical treatment | Potions and medicinal preparations |
| Divine healing | Sacred healing abilities |
| Arcane healing | Magical restoration |
| Technological treatment | Advanced medical devices |
| Regeneration | Species-specific natural abilities |
| Mechanical repair | Constructs and artificial entities |

Each treatment should explicitly define which aspects of health it affects.

Restoring HP, stabilizing a character, removing an injury, curing a disease and restoring consciousness are distinct mechanical outcomes.

For example, a healing spell that restores HP would not automatically remove a critical injury unless the spell explicitly provides that capability.

This allows Avendria to have meaningful magical healing without making its ordinary medical and herbal practitioners irrelevant.

### 6. Stamina and fatigue

Retain the existing stamina calculation.

**Maximum stamina:** `Smax = floor((CON + WIL) / 2)`.

Retain the existing recovery rules:

Eligible quiet rest restores one-quarter of maximum stamina per hour, rounded down, with a minimum of one.

Adequate eight-hour sleep restores remaining stamina instead of duplicating hourly recovery.

Zero stamina prevents strenuous activity. (The optional emergency exertion module, off by default, may permit one immediate, consequential attempt: [Personal Life](Personal%20Life.md) section 5. With the module off this rule is unchanged.)

Stamina depletion does not automatically cause HP loss.

Psychological stress remains a separate system.

Future species modules can establish different sleep requirements, metabolic needs and recovery characteristics. [Species and Physiology section 8](Species%20and%20Physiology.md#8-physiological-needs-e01-d09-owner-clarification) now defines how a profile names another form of eight-hour rest (that period uses the adequate-sleep amounts, never also the hourly amounts for the same hours) or no sleep requirement (eligible quiet hours remain available). It changes no recovery rate.

### 9. Lingering injuries and permanent consequences

Retain the existing owner-approved optional lingering injury module.

Its current provisions include functional impairments, recovery progress, assistive equipment and agreed lasting character traits.

It remains disabled by default in every preset unless expressly selected through table agreement.

Future games may expand this framework to support prosthetics, magical restoration, regenerative abilities and other setting-specific accommodations.

### 10. Death and resurrection

The Foundation should distinguish between ordinary mortality and optional supernatural or technological restoration.

| Mechanic | Availability |
| --- | --- |
| Incapacitation | Universal |
| Stabilization | Universal where feasible |
| Natural recovery | Applicable living characters |
| Death | Standard mortality |
| Resurrection | Optional supernatural module |
| Reanimation | Optional supernatural module |
| Cloning | Optional technology module |
| Consciousness transfer | Optional technology module |
| Construct reconstruction | Optional construct module |

These additional capabilities are not automatically available in every Cindrix game.

Avendria may support resurrection under carefully defined circumstances. Blackbox would not inherit supernatural resurrection simply because the Foundation supports it.

### 11. Decisions requiring approval

| ID | Proposed decision |
| --- | --- |
| U09-01 | Retain existing Health Point calculations. |
| U09-02 | Retain injury severity and penalty mechanics. |
| U09-03 | Retain incapacitation and deterioration. |
| U09-04 | Retain mortality configurations and optional alternatives. |
| U09-05 | Retain natural recovery and injury reassessment. |
| U09-06 | Retain stamina and fatigue mechanics. |
| U09-07 | Establish a universal treatment framework. |
| U09-08 | Distinguish HP restoration, stabilization, injury removal and disease treatment. |
| U09-09 | Support species-specific physiological exceptions. |
| U09-10 | Retain poison, toxin and exposure mechanics. |
| U09-11 | Retain the twelve existing fictional disease profiles. |
| U09-12 | Establish standardized disease and affliction records. |
| U09-13 | Support supernatural and technological afflictions. |
| U09-14 | Retain the optional lingering injury module. |
| U09-15 | Support prosthetics and regenerative capabilities. |
| U09-16 | Support optional resurrection and restoration modules. |
| U09-17 | Preserve GM-only disease and epidemic content classifications. |
| U09-18 | Preserve existing numerical defaults and approval statuses. |
| U09-19 | Require explicit balancing of healing and physiological exceptions. |

My recommendation is to approve all nineteen decisions.

Sources reviewed:

Injuries and Recovery.md

Disease.md

The GM-only individual disease profiles have not been independently reviewed in this package. Their existing content and classifications will be preserved. The source also contains an older reference describing lingering injuries as proposed; the later owner approval dated December 18 governs.

Magical healing, resurrection, regeneration and nonhuman physiology are new design provisions, not completed mechanics. Their detailed rules and balance will be addressed during Phase 2.

### Related authority and source qualifications

See [Disease](Disease.md) for U09 sections 7–8 and the [GM-only disease profiles](../Game%20Master/Disease%20Profiles.md).


> **Earlier repository material retained:** The following previously committed recovery summaries and original migrated rules are preserved without deletion. The detailed recovered provisions above supply the approved universalization scope. Existing approved detailed mechanics, later owner rulings and status qualifications continue to govern; where wording conflicts, retain both sources and refer to the [recovery reconciliation notes](../Development/Phase%201%20Source%20Recovery.md) rather than inventing a resolution.


## U09 — Rebuilt universal procedures

### Recovery and mortality integration
Hmax=max(1,floor((effective STR+CON)/10)); current clamps downward without refill. Severity from penetrating harm before HP clamp; zero none,1 minor,2–3 moderate−10,4–6 severe−20,7+ critical−30 or infeasible; highest relevant once. Zero HP incapacitated; unstable if severe/critical or ongoing life threat. Deterioration boxes forgiving4/standard3/unforgiving2; tick subsequent unresolved unstable rounds, not initial; retain until definitive care. Gentle/No Death optional, no duplicate mortality procedure. Stabilization main action D100 Medicine with supplies; success halts deterioration, not HP restoration or consciousness; trauma kit one per attempt, failure consumes, critical failure adds box. R=floor((2CON+WIL)/3); eligible24h recovery1 HP if R<60 else2, strong+ care +1 max3; no unstable recovery. Injury penalty ends only full HP and eligible rest minor1/moderate3/severe7/critical14 days; persistent reassessment. Stamina floor((CON+WIL)/2), eligible quiet hour max1 floor(Smax/4), eight-hour sleep restores remaining instead; zero blocks strenuous action, no automatic HP loss. Exposure D100 CON strong+ none, standard half D20 environmental harm, failure full, critical failure complication not extra interval. Lingering injury OD31 optional off all presets unless agreed Custom: target3 progress, 28 eligible days/check, care Medicine standard or CON−10; strong+2, standard1, critical failure target+1, partial relief; permanent only consent. Preserve GM classifications. New physiology, prosthetics, regeneration, construct repair and resurrection require approved profiles.

Reconstructed from retained owner decisions and existing source rules; original transcript parity not certified. Existing source and approval classifications retained.


## Owner-approved universal application — U09

Retain HP, stamina, severity, incapacitation, deterioration, mortality. Penetrating harm1 minor,2–3 moderate−10,4–6 severe−20,7+ critical−30 or infeasible; highest relevant once. Zero HP incapacitated; unstable if severe/critical or ongoing life threat. Deterioration4/3/2 boxes, subsequent unresolved rounds; stabilization stops deterioration not HP loss or unconsciousness. Eligible rest HP1/day if R<60 else2, strong care +1 max3; no unstable recovery. Injury removal full HP and rest1/3/7/14 days. Quiet hour stamina max1 floor(Smax/4), eight-hour sleep restores remaining instead. Distinct treatment outcomes; species, prosthetics, regeneration and resurrection need approved profiles. Lingering injury optional off presets, consent.

Existing detailed procedures and source statuses below remain authoritative; setting-specific content is reference configuration. New modules require explicit calibration. [Approval register](../Development/Phase%201%20Owner%20Approval%20Register.md).


Source approval and playtest statuses retained. All values are fictional game abstractions, not medical or real-world harm guidance.

Source: [Mechanics/Combat-and-Health/F13-Damage-Injuries-and-Recovery.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Mechanics/Combat-and-Health/F13-Damage-Injuries-and-Recovery.md) · blob `bc8f7469b9c1989a9c5407c5eabfa77c3252359d`.

# F13 — Damage, Injuries and Recovery

Fictional game mechanics only, not medical advice. This file is the tabletop authority, with [Attributes](Attributes.md) for derived statistics (historical source: DESIGN-NOTES Section 3 and 4.2–4.3, not compared line by line); F11 clock, F12 harm, F14 stress. Preserve approved numerical defaults.

## Health and injury
Hmax=max(1,floor((effective STR+effective CON)/10)) for living characters. Integer current HP 0..Hmax. Max changes clamp current down, never refill. F12 supplies post-protection harm. Severity based on post-protection harm before current-HP clamp (excess may inform severity): 0 none, 1 minor, 2–3 moderate, 4–6 severe, 7+ critical. This interpretation reconciles the earlier excess-harm rule with severity independent of current HP; record both penetrating harm and actual pool decrement. GM may escalate for documented fictional circumstances. Minor no automatic penalty; moderate -10, severe -20, critical -30 or infeasible for directly affected tasks. Apply highest relevant injury penalty once; no duplicate effective-attribute impairment. In the **Quick Start, Casual and Standard presets**, injury, stress and condition penalties are cumulative but their combined modifier is capped at −30 (Advanced and Simulation stay cumulative without the cap; Custom follows its modules), with task difficulty separate and feasibility judged first on the raw sum (F12B "Penalty cap and evaluation order"). Illness, exposure and fatigue retain distinct causes and records; F19/F20 own exposure and deprivation triggers, no arbitrary injury rolls.

**Health scale note.** Recovered from [DESIGN-NOTES](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Development/DESIGN-NOTES.md) (commit `c7802a9`, blob `e6530996cc1ce96d8a65fa3802650baa477e73e5`), §3.5 (provisional). Creation HP runs from 3 to 16 (attributes 15–80), with 20 at the natural attribute cap. The low end is deliberately vulnerable: one severe hit can take a 3 HP character to zero. This does not establish weapon or armor balance; test HP 3, 8, 16 and 20 before publication.

## Zero HP and deterioration
Zero HP incapacitates, not automatic death. Severe/critical injury or established ongoing life-threatening condition makes character unstable; otherwise stable incapacitated. Three abstract deterioration boxes by default; F28B sets four for Forgiving or two for Unforgiving. Mark one at the end of each subsequent unresolved unstable round, not the initial depletion round. At the configured limit resolve the chosen F07A mortality alternative, or death under Standard mortality. Stabilization follows the single procedure in "Saving a fallen teammate" below (the authoritative statement; GM-02 and GM-03 only point to it). New actual harm can reopen instability; retain boxes until definitive care resolves episode. Campaign-agreed less lethal variant selected before play. No real medical timetable implied.


## Saving a fallen teammate (existing stabilization rules)
*Authoritative stabilization procedure.* Other documents point here and do not restate it.

When a character reaches zero HP, mark them incapacitated and determine whether they are stable or unstable using the injury and ongoing-threat criteria above. A teammate with applicable medical training (an appropriate Medicine check) and suitable available supplies may spend their **main action** attempting stabilization. Use the existing D100 Medicine resolution: success stabilizes; ordinary failure consumes the action and resources without stabilizing; critical failure also adds one deterioration box. **Trauma kit use (author decision A-8, 2026-12-10).** Each stabilization attempt that relies on a trauma kit (EQ-056) consumes **one** kit, whether the attempt succeeds or fails; one kit supports one attempt. The first aid kit (EQ-055) stays limited to its daily-care function (one care-use per daily assessment) and is not a stabilization supply. Another eligible teammate may attempt care on a later turn if the patient remains alive and the circumstances permit. Other teammates can protect the patient, bring supplies or facilitate withdrawal through normal actions; these do not automatically stabilize the patient. Stabilization halts deterioration but does not restore HP, consciousness, or combat readiness. Routine and impossible attempts follow the shared dice rules. Do not add a rescue roll, bonus, free action or new die. Track the unstable round and deterioration boxes as usual.

## Falls and environmental harm (D20 conversion)

Falls use the **same single D20 harm roll** as other environmental hazards: D20 faces 1–5 = base 1, 6–10 = 2, 11–15 = 3, 16–20 = 4; add Low +0, Moderate +1, High +2 or Extreme +3. There is no success-degree bonus on environmental harm. Apply protection only if fictionally applicable; ordinary worn combat armor does not automatically mitigate impact from a fall. Classify injury using the resulting harm bands above.

For a simple reference: under 2 m generally no harm unless a hazardous landing is established; 2–4 m Moderate; 4–8 m High; 8–12 m Extreme; 12–20 m Extreme with **+2 situational harm**. These are game abstractions, not real-world fall-survival predictions. Aware characters with a feasible means to affect the landing may attempt one ordinary D100 Athletics check; success reduces severity by one profile band (Extreme to High, High to Moderate, Moderate to Low); failure leaves the hazard unchanged. Soft landing surfaces or genuine fall protection may mitigate or prevent harm as the fiction establishes. Do not stack the same mitigation twice.

**Exact fall bands (2026-12-06 boundary reconciliation; no harm values changed).** Measure the vertical drop in metres; metres govern and the feet column is a reference only. Every distance falls in exactly one row. A band includes its lower distance and excludes its upper distance, except the 12–20 m band, which includes 20 m (the ruling below applies only to drops of **more than** 20 m).

| Vertical drop | Approx. feet | Harm profile | Situational harm |
|---|---|---|---|
| 0 m up to but not including 2 m | 0–6.6 ft | None unless a hazardous landing is established | None |
| 2 m up to but not including 4 m | 6.6–13 ft | Moderate | None |
| 4 m up to but not including 8 m | 13–26 ft | High | None |
| 8 m up to but not including 12 m | 26–39 ft | Extreme | None |
| 12 m up to and including 20 m | 39–66 ft | Extreme | +2 situational harm |
| More than 20 m | Over 66 ft | Exceptional-fall ruling below | See ruling |

Examples: exactly 4 m is High; exactly 8 m is Extreme; exactly 12 m is Extreme with +2; exactly 20 m is Extreme with +2; 20.1 m uses the exceptional-fall ruling; 1.9 m is under the 2 m threshold.

For a fall over 20 m, resolve the fictional circumstances before rolling. If there is no credible mitigating circumstance, treat it as a life-threatening event causing zero HP and instability under the existing deterioration rules, **not automatic death**. If substantial mitigation is established, use the Extreme D20 profile and existing situational adjustments instead. This is an exceptional hazard ruling, not a general override of the D20 harm procedure.

## Poison, toxins, and illness (D100 resistance; D20 harm)

Define an exposure by its route, onset, potency (Low/Moderate/High/Extreme), duration or number of intervals, and available treatment. Give meaningful warning or discovery opportunities when fictionally plausible. At each consequential interval, make **one D100 CON resistance check** using the ordinary attribute-check procedure. On strong or better success, no harm; on standard success, take half of the **single D20 environmental harm result** rounded down; on failure, take the full result. A critical failure can establish a serious fictional complication but does **not** automatically add an extra damage interval. No extra dice or separate resistance ladder.

Use the D20 base and profile adjustments above, with **no degree bonus**; armor applies only if it genuinely protects against the specific exposure. A toxin may instead cause a defined functional condition or noninjurious stamina effect, not both by default. The GM sets intervals and duration according to the fictional exposure; do not add automatic daily damage or a universal poison counter. A qualified Medicine check with suitable supplies may stop or reduce further effects when treatment is feasible; success does not automatically restore lost HP. Extreme or explicitly life-threatening exposure at zero HP causes instability under the ordinary rules. Persistent illness uses the existing condition, reassessment and recovery framework rather than an independent injury system.

*Optional:* F13A (owner-approved optional module, OD-31; off unless elected, playtest required) lists lingering injuries and how they clear; F20A Disease (approved twelve-profile catalogue and working defaults, OD-31; playtest required) lists illnesses that use the poison and illness procedure.

## Recovery
R=floor((2 effective CON+effective WIL)/3). Stable eligible rest per24h restores1 HP if R<60, otherwise2. One qualified care assessment per24h can add1 on strong or better with adequate resources; ordinary success/failure no bonus; critical failure declared fictional setback, not automatic harm. Max3 per interval, clamp Hmax. No recovery while unstable/deteriorating. No duplicate helpers or assessments. Minimum eligible rest intervals for reassessment: minor1, moderate3, severe7, critical14 days; not automatic clearance. **Ending an injury penalty (author decision A-7):** an injury penalty ends only when **both** conditions hold: (1) current HP has returned to maximum, and (2) the minimum eligible rest period for that injury's severity has elapsed. Neither alone ends it; HP at maximum before the rest period elapses leaves the penalty in place, and a completed rest period with HP below maximum does the same. Persistent conditions that reassessment finds unresolved continue to apply their own effects. This adds no recovery rate: HP recovery and the rest period run together (a critical injury needs 14 eligible days regardless of how quickly HP returns). Persistent conditions require appropriate reassessment and may last longer. Track eligible intervals separately from calendar elapsed; interruptions do not grant unearned rest. F11 governs time and resources.

## Stamina and fatigue
Smax=floor((effective CON+effective WIL)/2). Quiet eligible rest restores max(1,floor(Smax/4)) per hour capped at Smax; adequate eight-hour sleep restores remaining stamina if eligible, instead of hourly recovery for same interval. Zero stamina blocks strenuous actions, no automatic HP loss. F19/F20 own exertion and deprivation costs. Stress is separate F14 pool; no duplicate impairment penalties. **Species (E01):** an equivalent eight-hour recovery period uses the adequate-sleep stamina rule above and never also the hourly amount for the same hours; quiet hours stay available; the worked comparison is in [Species and Physiology section 8.3](Species%20and%20Physiology.md#83-no-unintended-recovery-advantage-finding-f05-ij-01-as-clarified-by-the-owner).

## Modes and records
Standard HP and most consequential unresolved condition; Advanced individual injury IDs, cause, severity, affected functions, stability, boxes, care and eligible rest; Simulation adds provider capacity, supplies and time ledger. Same outcome rules. Record consciousness separately. Care availability varies by actual setting conditions, not era label. Injury record fields: ID, character, source event, penetrating harm, actual HP decrement, severity, affected tasks, stability, deterioration episode, care assessment ID, eligible rest, reassessment and resolution. No automatic recovery from a change of mode or transition.

## Analytical validation and dependencies
Boundary tests cover HP3/8/16/20, severity thresholds, deterioration, stabilization and retained boxes, recovery caps, stamina and sleep. Low HP can reach zero from a single abstract harm event; severity is not reduced merely by low remaining HP. F36 must test mortality pacing, care access, participation during recovery and rest availability. F17 equipment, F19/F20 environment and F14 psychology remain separate. No source numerical changes or real clinical claims.

## Optional less-lethal table (approved 2026-12-01; playtest required)
At Session Zero, a table may choose a less-lethal campaign (the Gentle and No death variants in F07A section 3.1, approved as optional rules on 2026-12-01) and record it alongside the F28B lethality dial. Favor feasible noninjurious objectives, restraint, surrender and withdrawal under F12; genuinely noninjurious effects use stamina, not HP. For mortality alternatives use F07A's optional Gentle or No death choices only by explicit table agreement; these alternatives were approved on 2026-12-01 and remain subject to playtest. The F28B dial governs instability settings, and the chosen F07A alternative governs the outcome where enabled. Neither intent nor a label converts a harmful act into safe harm. Default F13 harm, recovery and mortality remain unchanged.

**Judgment-call register:** (P) Cross-reference and explicit agreement procedure only; no new mechanic or number. **Acceptance:** Not playtested; F36 must test whether the variant supports the agreed tone without removing meaningful consequences.


---

Source: [Rules/Combat-and-Health/F13A-Lingering-Injuries.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Rules/Combat-and-Health/F13A-Lingering-Injuries.md) · blob `016240cf574a9d6f3282a857438c78ece4bd3a96`.

# F13A — Lingering Injuries (optional addendum)

Fictional game mechanics only, not medical advice. Addendum to F13. **Status: OD-31 owner-approved optional working module (2026-12-18); F36 playtest required. Off in every preset unless expressly elected by table agreement at Session Zero (Custom).** F13 has HP, severity, injury penalties and reassessment, but no list of what a badly hurt character is left with. This file adds one optional list and one recovery procedure that reuse F13's own pieces. It adds no new die beyond a D20 table pick, no pool and no permanent loss by default.

Canon kept: harm and recovery numbers are F12 and F13's; stress is separate (F14) and stays fully recoverable. A table that does not want lingering injuries ignores this file and nothing else changes.

**Marking.** *(P)* marks a new number or judgment call; section 6 lists them.

## 1. When it applies *(P)*

A **lingering injury** can arise when an injury episode ends in one of these ways:

- The character took **critical** harm (7 or more penetrating harm in one event, F13).
- The character reached **zero HP and gained two or more deterioration boxes** before being stabilized.
- The GM judges a specific event (a crush, a severe fall, a serious burn) warrants one and says so before it happens.

At the end of the episode (when the character is stable and above zero HP, or the scene ends), the GM either picks an entry from section 2 that fits the fiction or **rolls one D20** on the table. At most **one** lingering injury arises per episode. If the table prefers drama over variety, the GM always picks.

## 2. The list

Each entry is a functional effect on specific tasks. It uses the existing **−10** moderate injury penalty size, applies only to directly affected tasks, and counts as the character's **one** injury penalty for those tasks (it does not stack with an ordinary F13 penalty; apply the larger).

| D20 | Lingering injury | Affected tasks (−10) | Notes |
|---|---|---|---|
| 1–2 | **Weakened arm or hand** | Heavy lifting, Close Combat with that hand, tasks needing a firm grip | Left or right as the fiction chooses |
| 3–4 | **Damaged leg or foot** | Athletics, running, climbing; and the walking allowance is reduced by 1 m (minimum 1) *(P)* | Leg splint or support can reduce to −5 during use |
| 5–6 | **Torso strain** | Endurance and strenuous tasks; stamina recovery per hour is reduced by 1 (minimum 1) *(P)* | |
| 7–8 | **Head injury** | Concentration tasks (INT checks needing sustained effort) and WIL checks against stress | Not a mental illness; a physical injury with agreed support (F14) |
| 9–10 | **Sight impairment** | Sight-based tasks | Corrective equipment can remove the penalty |
| 11–12 | **Hearing impairment** | Hearing-based tasks | Equipment can reduce it |
| 13–14 | **Fine control loss** (tremor, numbness) | DEX tasks needing fine control (Crafting, Firearms, Electronics) | |
| 15–16 | **Chronic pain** | Any check made after strenuous exertion, until the character has rested an hour | Eases with rest and care |
| 17–18 | **Scarring or disfigurement** | PRE checks where appearance matters (GM call; rarely) | Often a story choice, not a roll |
| 19–20 | **Complication** | The GM chooses a setback tied to the event: an infection scare (F20A Disease), a medication dependency, a nerve problem | Resolves as an ordinary condition; neither illness nor dependence starts automatically, and either separate module requires its own eligibility and agreement |

## 3. Recovery *(P)*

Lingering injuries are not permanent by default. They are **persistent conditions** in the F13 and F14 sense: they clear through reassessment, not through the passage of time alone.

- **Recovery progress.** A lingering injury starts with a target of **3 progress** to resolve; record target and accumulated progress separately.
- **Reassessment interval.** Each **28 days** of eligible rest (F13), the patient may attempt **one** recovery check. Qualified care adds to the check; without it the check is harder.
- **The check.** If a qualified provider is available with adequate supplies, they make **one Medicine check** at standard difficulty. If not, the patient makes **one CON check** at challenging (−10). A strong or better success gives **2 progress**, a standard success **1**, a failure **0**. A critical failure is a declared setback (the injury needs one more progress), never a new injury.
- **Partial relief.** At any positive progress below the current target, the effect is **halved** (−5 instead of −10, a reduction of 1 m becomes 0 for walking after the first progress).
- **At or above the current target** the injury resolves and is removed. Critical failure raises the target by one, without erasing prior progress. Only the highest applicable injury penalty applies; halve the listed one-unit movement/stamina reductions to zero upon partial relief.
- **No double credit.** One reassessment per interval; no repeated rolls for the same interval (F13).
- **Support and aids.** Equipment, therapy and workarounds (a cane, corrective lenses, a brace) can reduce the effect immediately while the character is using them. They do not count as progress.

## 4. Optional: table-agreed lasting effect

Where the player and the GM both want a lasting consequence (the character wants to keep a limp, a scar or a disability as part of who they are), they may agree to record it as a **permanent trait** instead of using section 3. In that case:

- The functional effect is at most **−10** on the named tasks and the character can still do those tasks with the penalty. Accommodations (tools, help) may reduce it.
- It is written on the character record as an agreed trait with the player's consent, not as a punishment.
- It is **never** automatic, never from a roll, and never forces the player to change what the character does.

This keeps the game's rule that lingering consequences are agreed, not imposed, while still letting a table choose permanence.

## 5. Worked example

A character takes 8 penetrating harm in one event (critical), is stabilized with two boxes and is then at 1 HP. After the scene the GM rolls D20: 6 (torso strain). The character has −10 on Endurance and strenuous tasks and stamina recovers 1 less per hour. After 28 days of rest with a competent medic (Medicine 55, standard), the check succeeds on a standard result: 1 progress, effect halves to −5. After another 28 days a strong result gives 2 progress, reaching 3: resolved.

## 6. Judgment-call register

1. Trigger conditions: critical harm, two or more deterioration boxes, or GM judgment.
2. The ten entries and their D20 spread, and the −10 functional penalty size.
3. The walking allowance reduction of 1 m (minimum 1) and the stamina recovery reduction of 1 per hour (minimum 1).
4. Recovery: 3 progress, 28-day interval, Medicine standard with care or CON challenging without.
5. Halving at partial progress.
6. Optional agreed permanent trait capped at −10 and never imposed.

## 7. Acceptance

Not playtested; F36 must test whether lingering injuries slow play or add stories.


---

# GM-03 — Injury, Dying and Recovery Reference
**Status:** Working canonical quick reference; numeric calibration remains provisional pending playtest.

## Injury from penetrating harm
| Post-protection harm before HP clamp | Injury severity | Directly affected task penalty |
|---|---|---|
| 0 | No automatic wound | None |
| 1 | Minor | No automatic penalty |
| 2–3 | Moderate | −10 |
| 4–6 | Severe | −20 |
| 7+ | Critical | −30 or infeasible where justified |

Classify by **penetrating harm before the current-HP clamp**, not raw damage or the actual HP decrement. Record both values. For example, 5 penetrating harm against 2 remaining HP causes a severe injury and reduces HP by 2. Use only the **highest applicable injury penalty once** on a task (in the Quick Start, Casual and Standard presets, injury, stress and condition penalties together are capped at −30; feasibility is judged on the raw sum first; see GM-01); do not duplicate it through attribute impairment. HP stays between 0 and maximum.

## At zero HP
| Condition | Procedure |
|---|---|
| Zero HP, no severe/critical harm or ongoing life-threatening cause | Stable incapacitated; no ordinary actions |
| Zero HP following severe/critical harm or established life-threatening cause | Unstable; start with the configured deterioration limit (three boxes by default; F28B: Forgiving four, Unforgiving two) |
| End of each **subsequent** round while unstable | Mark one box; **do not tick in the initial depletion round** |
| Configured box limit reached | Death under Standard mortality; apply selected F07A Gentle or No death alternative where enabled |
| Stabilization attempt, success, failure, critical failure | One procedure: F13 "Saving a fallen teammate"; one trauma kit EQ-056 consumed per attempt, success or failure |
| Stable at zero | Still incapacitated until eligible HP recovery; consciousness is separate |
| New harm | May reopen instability; no reset of old boxes until definitive care resolves episode |

Deterioration (Standard example): □ □ □ — Use two, three or four boxes per F28B. Mark at the end of each subsequent unresolved round. No real-world medical timetable is implied.

<a id="gm-03-recovery"></a>
## Recovery
| Recovery circumstance | Canonical rate / limit |
|---|---|
| Stable, eligible rest, recovery index below 60 | +1 HP per 24 hours |
| Stable, eligible rest, recovery index 60 or above | +2 HP per 24 hours |
| Qualified Medicine care, strong or better, adequate resources | +1 additional HP for that 24-hour interval |
| Medicine standard success | Normal rest recovery only |
| Medicine failure | No care bonus |
| Medicine critical failure | Declared fictional setback; no automatic additional injury |
| Total HP recovery | Maximum **3 HP per day** |
| Unstable or deteriorating | No HP recovery |
| Eligible quiet rest | Restore floor(max stamina / 4), minimum 1, per hour |
| Adequate 8-hour sleep | Restore remaining stamina if no ongoing condition prevents it; **do not double count rest hours** |

Recovery index = floor((2×CON + WIL)/3). One qualified care assessment per 24-hour recovery interval; no repeated bonus farming.

## Injury reassessment
| Injury | Provisional minimum eligible rest before reassessment |
|---|---:|
| Minor | 1 day |
| Moderate | 3 days |
| Severe | 7 days |
| Critical | 14 days |

**Injury penalty ends only when both** current HP is at maximum **and** the minimum eligible rest for the injury's severity has elapsed (A-7). These are **not automatic cures**. Conditions may persist; record function, care, resources and reassessment. Same rates across all profiles, but care availability changes.

## Worked case
A character with recovery index **65**, stable and eligible to rest, gains **2 HP** after 24 hours. A qualified Medicine check at **strong** success with supplies adds **1 HP**, totaling **3 HP** that day. A second helper cannot add another recovery bonus.

**GM fields:** Character ____ | HP ____/____ | Injury severity ____ | Stability ____ | Boxes marked ____ / configured limit ____ | Care/resource ____ | Next recovery review ____ | Next injury reassessment ____.

## Illness and exposure record (F20A Disease)
Use the existing D-01–D-12 catalogue; do not copy its disease-specific values here. Record exposure, infection check, incubation end, next resistance interval, intervals remaining, recovery progress and target, active effect, care/supplies and reassessment. For open-ended or settlement-scale entries use their specific end conditions rather than inventing an interval count. Apply the highest injury-type penalty once. Eligible rest restores stress normally under F14; illness can prevent eligibility or affect physical recovery. OD-31 approves the generic case procedure and provisional fictional GM calibration; see [F20A (Disease)](Disease.md).

Character ____ | Illness ID ____ | Exposure/date ____ | Infection result ____ | Incubation ends ____ | Next interval ____ | Progress ____ / ____ | Effect ____ | Care/supplies ____ | End/review ____.
