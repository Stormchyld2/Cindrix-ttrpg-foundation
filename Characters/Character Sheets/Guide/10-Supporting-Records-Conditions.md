# Guide to the Supplementary Condition Records

```
Aid: Guide to the Supplementary Condition Records | Kind: guide
Audience: Player (the player and GM agree what is written; sensitive fictional notes are access-controlled by table agreement)
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-2 (2026-12-25)
Controlling rules: CAN-014 Injuries and Recovery (F13, F20A); CAN-022 Psychology (F14, F14B); CAN-026 Survival (F20, B05); CAN-005 Combat (Modes and records); CAN-094 Universal Progress Tracking; CAN-027 Time and Actions
Modules required: none for forms 1, 3, 5, 6 and 7; form 2 (illness) only where disease is in use; form 4 (fictional dependence) is off in every preset unless elected at Session Zero
Status classes shown: Approved | Provisional ([PROVISIONAL])
This aid is derived. It is not rules authority.
```

The printable [Supplementary Condition Records](../Printable%20Forms/Supporting%20Records/supplementary-condition-records.pdf) are four pages: injury and illness (page 1), stress and dependence (page 2), survival and supply (page 3), encounter and extended tasks (page 4). They add **no tracker the rules do not already define**. Page 1 of the character sheet keeps the current values and counters; these forms hold the working detail behind a line on page 1, under the **same ID**. In Standard play most are never needed: use a form when the campaign mode (Advanced, Simulation) or a decision requires the detail. [Back to the guide index](README.md).

The printable *Optional Fictional Dependence Record* is the single-page form of record 4 and is guided in section 4 below. The development masters of these forms are in [Supplementary Condition Records](../Supplementary%20Condition%20Records.md).

Illustrative numbers use the **Fixture character** from the [index](README.md#how-each-field-entry-is-organized): STR 20, CON 25, DEX 50, INT 80, PER 70, WIL 60, PRE 45. Every die roll in an example is invented and *illustrative*.

<a id="1-injury-record"></a>

## 1. Injury record (Advanced and Simulation; one line per injury ID)

Printed as two tables: the first line holds the event and its severity; the second ("continued") repeats the injury ID and holds the care and recovery state. Standard play does not need this form: Standard records current HP and the most consequential unresolved condition on page 1 ([Injuries and Recovery, Modes and records](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#modes-and-records), `CAN-014#modes-and-records`). All fields below are the injury record fields the rule lists: ID, character, source event, penetrating harm, actual HP decrement, severity, affected tasks, stability, deterioration episode, care assessment ID, eligible rest, reassessment and resolution.

**Injury ID (same as page 1).**
- *What it is.* The label that ties this line to the injury entry on page 1. The character name is written once at the top of the form.
- *Creation.* Not used at creation; a new character has no injuries.
- *In play.* Copy the ID you wrote on page 1 when the injury occurred. The continued table repeats the same ID.
- *Mistakes.* Do not start a second numbering. One ID per injury, used on both pages.
- *Example.* Page 1 shows injury "I-1"; this form's line starts "I-1".
- *Rules.* [Injuries and Recovery, Modes and records](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#modes-and-records) (`CAN-014#modes-and-records`).

**Source event.**
- *What it is.* The event that caused the harm, in a few words.
- *In play.* Write it when the harm is applied.
- *Mistakes.* None specific; a label, not a rule.
- *Rules.* As above.

**Penetrating harm.**
- *What it is.* The harm that got past protection, **before** it is clamped to the HP you had left.
- *Calculation.* Harm is calculated by the combat rules (the D20 harm roll plus profile and degree adjustments, minus armor, see [Page 3 guide](03-Page-3-Equipment-and-Combat.md)); this field records the result after protection, before the clamp.
- *In play.* Enter it when the harm lands. Severity is decided from this number.
- *Mistakes.* Do not enter the HP actually lost here (that is the next field). A character on 3 HP who takes penetrating harm of 6 has penetrating harm 6, not 3.
- *Example (illustrative).* The Fixture character has maximum HP floor((20+25)/10) = 4. Penetrating harm of 3 is recorded as 3 even though only 3 of 4 HP can be lost.
- *Rules.* [Injuries and Recovery, Health and injury](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#health-and-injury) (`CAN-014#health-and-injury`).

**Actual HP decrement.**
- *What it is.* The HP the character really lost: penetrating harm, limited by the HP they had.
- *Calculation.* Current HP clamps downward at zero; HP never goes below zero.
- *In play.* Subtract it from current HP on page 1 once. Record it separately from penetrating harm.
- *Mistakes.* Severity is **not** reduced because remaining HP was low. Low HP can reach zero from a single harm event.
- *Rules.* As above.

**Severity (minor / moderate −10 / severe −20 / critical −30 or infeasible).**
- *What it is.* How serious the injury is, which sets the penalty.
- *Calculation.* From penetrating harm: 0 none; 1 minor; 2 to 3 moderate (−10); 4 to 6 severe (−20); 7 or more critical (−30, or the task is infeasible). Apply the **highest** applicable injury penalty once.
- *In play.* Circle one. The penalty applies to tasks the injury would affect and counts toward the combined penalty cap of your preset ([page 1 guide](01-Page-1-Primary-Character-Sheet.md)).
- *Mistakes.* Do not add injuries together; do not classify from the HP lost.
- *Example (illustrative).* Penetrating harm 3 is moderate: −10.
- *Rules.* [Injuries and Recovery, Health and injury](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#health-and-injury).

**Affected tasks.**
- *What it is.* The kinds of action the injury penalty applies to, by agreement with the GM.
- *In play.* Write them when the injury is recorded; update if the GM rules differently after care.
- *Mistakes.* An injury penalty must not be stacked with a condition that already imposes the same effect on the same task.
- *Rules.* [Injuries and Recovery, Modes and records](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#modes-and-records).

**Stability (stable / unstable).**
- *What it is.* Whether the injury is getting worse or being held.
- *In play.* A character at zero HP is incapacitated; an injury is **unstable** if it is severe or critical or the life threat is ongoing. Circle stable only when the rule says it is. Recovery does not begin while unstable or deteriorating.
- *Mistakes.* Do not mark stable merely because time passed.
- *Rules.* [Injuries and Recovery, stabilization and deterioration](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#modes-and-records) (see also the section on stabilization in the same file).

**Deterioration (boxes marked / limit).**
- *What it is.* The count of deterioration episodes that have occurred against the limit for your campaign.
- *Calculation.* Deterioration boxes: forgiving 4, standard 3, unforgiving 2 (the campaign's lethality setting). Write the number marked over the limit, for example 1 / 3.
- *In play.* Mark one box at each deterioration tick; marked boxes are retained as the rule says. Reaching the limit has the consequences the rule states.
- *Mistakes.* The limit comes from the campaign setting, not from this form.
- *Rules.* [Injuries and Recovery, Health and injury](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#health-and-injury).

**Care assessment ID.**
- *What it is.* The label of the qualified care assessment performed.
- *In play.* One qualified care assessment per 24 hours can add 1 HP of recovery on a strong or better result with adequate resources; an ordinary success or failure adds nothing; a critical failure is a declared fictional setback, not automatic harm.
- *Mistakes.* Duplicate helpers do not stack; the total recovery in an eligible interval is at most 3 HP and never above maximum HP.
- *Rules.* [Injuries and Recovery, Recovery](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#recovery).

**Eligible rest (days elapsed / minimum).**
- *What it is.* Days of eligible rest completed against the minimum for the injury's severity.
- *Calculation.* Minimum eligible rest: minor 1 day, moderate 3 days, severe 7 days, critical 14 days **[PROVISIONAL]**. Stable eligible rest per 24 hours restores 1 HP if Resilience R is below 60, otherwise 2, where R = floor((2 × effective CON + effective WIL) ÷ 3) (this R is the recovery number, not the psychological Resilience P).
- *In play.* Add one day for each eligible 24-hour interval. An injury penalty ends only when current HP is at maximum **and** the minimum eligible rest for its severity has elapsed; the minimum is not automatic clearance.
- *Mistakes.* Do not confuse the recovery R with the psychological Resilience P used on the stress forms. No recovery while unstable or deteriorating.
- *Example (illustrative).* Fixture: R = floor((2 × 25 + 60) ÷ 3) = floor(110 ÷ 3) = 36, below 60, so 1 HP per eligible 24 hours. A moderate injury needs at least 3 days of eligible rest and full HP before its −10 ends; with 4 maximum HP and 3 lost, that is 3 days.
- *Rules.* [Injuries and Recovery, Recovery](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#recovery) (`CAN-014#recovery`).

**Reassessment date; Resolution.**
- *What they are.* The in-world date the GM or care provider reassesses the injury, and how it ended (healed, remaining effect, death, or carried to a lingering record).
- *In play.* Write the date when set; write the resolution only when the rule's end conditions are met, then update page 1.
- *Mistakes.* Changing campaign mode or transitioning does not cure an injury: there is **no automatic recovery** from a change of mode.
- *Rules.* [Injuries and Recovery, Modes and records](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#modes-and-records).

<a id="2-illness-and-exposure-record"></a>

## 2. Illness and exposure record (one line per illness; only where disease is in use)

Values for each disease come from the disease catalogue (D-01 to D-12) held by the GM; **do not copy them onto this form** ([Illness and exposure record](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#illness-and-exposure-record-f20a-disease), `CAN-014#illness-and-exposure-record-f20a-disease`). For open-ended or settlement-scale entries use their specific end conditions instead of inventing an interval count. Eligible rest restores stress normally; illness can prevent eligibility or affect physical recovery. Apply the highest injury-type penalty once.

**Illness ID.** *What it is:* the label for this illness. *In play:* assign when exposure produces an infection result; use the same ID on both lines. *Mistakes:* one illness, one ID. *Rules:* as above.

**Exposure and date.** *What it is:* what exposed the character and when. *In play:* write at the exposure. *Mistakes:* routine exposure that the GM rules is not a meaningful exposure creates no entry. *Rules:* as above.

**Infection result.** *What it is:* the outcome of the infection check made at exposure. *Creation:* none. *In play:* record it exactly as the GM rules it; no entry continues if the check shows no infection. *Mistakes:* do not re-roll. *Rules:* as above.

**Incubation ends; Next resistance interval; Intervals remaining.** *What they are:* the date incubation finishes, the date of the next resistance check, and how many intervals the disease entry says remain. *In play:* fill from the disease entry; move the next-interval date forward and reduce the remaining count after each interval. For entries without a fixed count write the end condition instead. *Mistakes:* do not invent a count. *Rules:* as above.

**Recovery progress / target.** *What it is:* progress toward recovery as the disease entry defines it (for example 2 / 5). *In play:* update after each resolved interval; keep one representation. *Mistakes:* do not record the same progress on a second tracker. *Rules:* as above; see also [Universal Progress Tracking](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#8-minimal-bookkeeping).

**Active effect.** *What it is:* the effect the illness currently has, written as the disease entry states it. *In play:* update when the stage changes; the highest injury-type penalty applies once. *Mistakes:* do not stack the same effect with an injury or condition. *Rules:* as above.

**Care and supplies.** *What it is:* the care given and the supplies consumed. *In play:* the supplies themselves are recorded in the equipment record on page 3 (page 4 summary); write only a reference here. *Mistakes:* do not keep a second stock. *Rules:* [Inventory Rules](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#item-and-stock-model).

**Once-per-illness treatment reduction used? (yes / no).** *What it is:* whether the single treatment reduction the illness allows has been used. *In play:* circle yes when used. *Mistakes:* it is once per illness, not once per interval. *Rules:* as above.

**End or review.** *What it is:* the date or condition at which the illness ends or is reviewed. *In play:* write it when known; update page 1. *Rules:* as above.

<a id="3-stress-event-record"></a>

## 3. Stress event record (Advanced: distinct events; Standard keeps only the stress number on page 1)

Only a **distinct consequential event** qualifies for a WIL check; routine tension and repeated unchanged exposure do not, and no extra pressure die is rolled. State the stakes and intensity first. Fields follow [Psychology, Modes and records](../../../Rules%20and%20Mechanics/Psychology.md#modes-and-records) (`CAN-022#modes-and-records`): character, event ID, intensity, declared stakes, WIL target, roll and category, prior and result stress, resilience, applicable band, affected tasks, recovery interval ID, support date and consent, condition review and GM adjudication. Stress, resilience, bands and recovery use the same numbers in every preset; only the combined penalty cap differs. There is no automatic reset on a mode or era transition.

**Event ID; Event and declared stakes.** *What they are:* a label and a short statement of what is at stake. *In play:* write both before rolling. *Mistakes:* do not roll first and invent stakes afterwards. *Rules:* as above.

**Intensity (5 / 10 / 20).** *What it is:* the size of the pressure: Low 5, Moderate 10, High 20. *In play:* the GM sets it from the event. *Mistakes:* no other values exist. *Rules:* [Psychology, pressure and stress](../../../Rules%20and%20Mechanics/Psychology.md#modes-and-records); see the [page 1 guide](01-Page-1-Primary-Character-Sheet.md) for the stress pool.

**WIL target; Roll and category.** *What they are:* your effective WIL as the D100 target (clamped 1 to 99 with any modifiers the rules allow) and the die result with its degree (critical success, exceptional, strong, standard, failure, critical failure). *In play:* roll D100 against WIL; roll at or under the target to succeed. *Mistakes:* a higher degree always takes precedence. *Example (illustrative):* Fixture WIL 60, roll 41: standard success (above floor(60 ÷ 2) = 30, at or under 60). *Rules:* [Resolution](../../../Rules%20and%20Mechanics/Resolution.md).

**Prior stress; Stress gained; Result stress.** *What they are:* stress before the event, the amount added, and the total after (clamped 0 to 100). *Calculation:* strong, exceptional or critical success 0; standard success floor(intensity ÷ 2); failure the full intensity; critical failure intensity + 5. *In play:* update the stress pool on page 1 once. *Mistakes:* a natural 01 is a critical success (0 gained). *Example (illustrative):* prior 10, intensity 10, standard success: gained floor(10 ÷ 2) = 5, result 15. *Rules:* as above.

**Resilience P; Band now.** *What they are:* the character's psychological Resilience and the band the result stress puts them in. *Calculation:* P = floor((WIL + CON) ÷ 2); strained at or above ceil(P ÷ 2) (minimum 1), pressured at or above P (minimum 1), overwhelmed at or above min(100, P + 25) (minimum 1); penalties −5, −10, −20, **highest relevant only**. *Example (illustrative):* Fixture P = floor((60 + 25) ÷ 2) = 42; strained from 21, pressured from 42, overwhelmed from 67. *Mistakes:* do not use the injury recovery R here. *Rules:* [Psychology, psychological resilience](../../../Rules%20and%20Mechanics/Psychology.md#2-psychological-resilience).

**Affected tasks.** *What it is:* the kinds of action the band penalty applies to, by agreement. *In play:* write when the band changes. *Mistakes:* no duplicate penalty for an effect already imposed by an injury or condition. *Rules:* as above.

**Recovery interval ID; Support date and consent.** *What they are:* the label of the recovery interval and when consensual support was given. *Calculation (recovery):* one eligible quiet hour −5; adequate eight-hour sleep −20 **instead of** the hourly recovery for those hours; consensual supportive interaction with an appropriate skill success an additional −5 once daily; no recovery during ongoing acute threat. Choose one route per interval; never stack. *Mistakes:* support needs the player's consent; never forced. *Rules:* as above.

**Condition review / GM adjudication.** *What it is:* the date or outcome of any review of an agreed persistent condition. *In play:* the GM rules; write the outcome. *Rules:* as above.

**Agreed persistent condition (major event only; no second roll).** *What it is:* a condition agreed by player and GM after a major event, with a specific trigger, one concrete functional effect (not a second blanket penalty), the player's response, support, review date and consent. *In play:* fill all lines together; no forced behavior or diagnosis. *Mistakes:* do not roll a second time; do not invent a mandatory sanity pool. *Rules:* [Psychology, persistent pressure](../../../Rules%20and%20Mechanics/Psychology.md#persistent-pressure-and-optional-dependence).

## 4. Fictional dependence record (optional; off in every preset unless elected at Session Zero)

An owner-approved optional working module **[PROVISIONAL; F36 playtest required]** ([F14B, OD-30](../../../Rules%20and%20Mechanics/Psychology.md#f14b--fictional-dependence-and-recovery-od-30), `CAN-022#f14b--fictional-dependence-and-recovery-od-30`). Fictional conditions only: no real substances, doses or timelines, and nothing that makes consumption desirable or forces a player decision. One record per fictional condition. It is printed both as form 4 on the condition records and as the single-page Optional Fictional Dependence Record.

**Condition (fictional).** *What it is:* the name of the invented condition. *Creation:* by agreement; default D0 and R0, or an established history by agreement. *Mistakes:* use no real-world substance. *Rules:* as above.

**Intensity D (0 to 3).** *What it is:* the current level: D0 no condition, D1 mild, D2 persistent, D3 severe. *Calculation:* after one exposure review, strong or better and standard success leave D unchanged; failure raises D by one; critical failure raises D by one and records an agreed fictional complication; cap 3. *In play:* at most one exposure review per meaningful distinct in-game day with recurring exposure and consent; one raw WIL check at standard difficulty (0), or one R03 difficulty declared for significant fictional strain, not stacked. *Mistakes:* no automatic review per dose or item; no additional harm roll by default. *Rules:* as above.

**Recovery progress R (0 to 3).** *What it is:* progress toward lowering D. *Calculation:* at each eligible review a Medicine or suitable support check (with R02 assistance) that succeeds at standard or better adds +1 R; failure keeps R; critical failure is a fictional setback with no automatic harm. At R3, D falls by one and R resets to 0. An exposure that actually raises D resets R to 0 once. *Mistakes:* no automatic relapse from a failed check. *Rules:* as above.

**Trigger description; Agreed eligible support; Next review; Event IDs; Consent noted.** *What they are:* what prompts the condition (trigger pressure 5, 10 or 20, with no separate penalty), who or what counts as eligible support, the next review date (default one game week, seven mechanical days, chosen once with table agreement), the IDs of stress events involved, and consent. *In play:* update review date after each review; support and rest still follow the stress recovery rules once per interval with no duplicate benefit. *Mistakes:* a player may leave the module off or opt out. *Rules:* as above.

<a id="5-survival-and-supply-record"></a>

## 5. Survival and supply record (group days of supply; individual detail only when a shortage or decision needs it)

Write the group's food and water as **days of supply** (stock ÷ people). Stock itself lives in the equipment record (F17); this form refers to it and holds **no second inventory**. At each day boundary subtract one day of each. If both are covered, nothing else happens. If a category falls short, run the deprivation lookup once for that category and day. Never combine two shortage systems ([Survival, Block 5](../../../Rules%20and%20Mechanics/Survival.md#block-5-survival-at-the-table-author-direction-2026-12-09), `CAN-026#block-5-survival-at-the-table-author-direction-2026-12-09`; current deprivation reference and restated section 7.3). **[PROVISIONAL; playtest required]**

**Date; Food days of supply; Water days of supply.** *What they are:* the day boundary and the stock divided by the people counted, for each of food and water. *Calculation:* stock ÷ people; each day boundary subtract one day. *Example (illustrative):* 12 rations for 3 people is 4 days of supply. *Mistakes:* one demand unit per character per eligible day unless the GM declared altered demand before the interval; stock never goes negative. *Rules:* [Survival, abstract consumption and deprivation](../../../Rules%20and%20Mechanics/Survival.md#abstract-consumption-current-deprivation-reference-below-governs).

**Food covered?; Water covered?** *What they are:* tick when the day's demand was met. *In play:* a day with at least half a ration counts as supplied for the counting rule, but only a **full** ration is a fully supplied day for the streak. *Mistakes:* do not tick on a partial supply and then also count it fully supplied. *Rules:* as above.

**Food counted shortage days; Water counted shortage days.** *What they are:* the counted days of shortage in each category (the whole-day method used in Quick Start, Casual and Standard; Custom records which method it uses). *Calculation:* count whole days a category went unsupplied; every four consecutive fully supplied days remove one counted day. Thresholds: water 2 / 3 / 5 days and food 4 / 7 / 21 days. Advanced and Simulation use fractional accounting instead. *Mistakes:* do not use both methods. *Rules:* as above.

**Fully supplied streak (food / water).** *What it is:* the number of consecutive fully supplied days toward the next removal (0 to 3). *In play:* reset to 0 on any day that is not fully supplied. *Rules:* as above.

**Stamina lost (5 per unmet category per day).** *What it is:* the stamina charged for the day. *Calculation:* flat 5 stamina per unmet category per day in the whole-day method; protected shortage stamina stays unrecovered until the balances clear. *In play:* subtract it from stamina on page 1 once; no automatic HP loss or mortality timetable. *Mistakes:* do not charge the same shortage twice. *Example (illustrative):* water unmet, food met: 5 stamina; both unmet: 10. *Rules:* as above.

**Condition, threshold reached; Notes.** *What they are:* the deprivation condition reached (record its name from the table) and free notes. *In play:* update page 1 conditions. *Rules:* as above.

**Method change record (B05).** *What it is:* the record kept when moving from the fractional method (Advanced or Simulation) to the whole-day method. Fields: character, date, active method, pending method, food shortage, water shortage, fully supplied streaks, unrecovered shortage stamina, condition, next review. *In play:* each character is checked separately at the agreed boundary; if both shortages are zero use Standard immediately, otherwise mark "fractional active, Standard pending", keeping both counters exactly. *Mistakes:* never round a balance, reassess a past day, or charge for the switch; changing back and forth gains nothing. *Rules:* [Survival B05](../../../Rules%20and%20Mechanics/Survival.md#b05) (`CAN-026#b05`).

**Conversion to the fractional method.** *What it is:* the record for the reverse change (whole-day to Advanced or Simulation), worked for food and water separately. *Calculation:* **B = max(0, D − 0.25 × R)**, where D is the outstanding counted shortage days and R the fully supplied days in the current streak not yet used (0 to 3). Keep B exactly; write the converted streak as 0. Unrecovered shortage stamina is unchanged. *Example (rule's own):* water D = 2, R = 3 gives B = 1.25. *Mistakes:* finish the current day's review under the old method first; never round B. *Rules:* [Survival B05 reverse](../../../Rules%20and%20Mechanics/Survival.md#b05-reverse) (U21-D12, CF-090).

<a id="6-encounter-record"></a>

## 6. Encounter record (temporary encounter state)

Printed as two tables repeating the participant name. Fields come from [Combat, Modes and records](../../../Rules%20and%20Mechanics/Combat.md#modes-and-records) (`CAN-005#modes-and-records`): participant, initiative, awareness, position, action usage, declared intent, target, modifiers, roll and category, opposition, abstract harm, protection, pool change, condition reference, elapsed time. This is **temporary** state: carry lasting harm, stress and uses back to pages 1 and 3 when the encounter ends. The GM adjudicates incompatible simultaneous actions.

**Participant.** *What it is:* each character or opponent in the encounter, one line each. *In play:* write at the start. *Mistakes:* do not copy HP or equipment onto this form; those live on the sheets. *Rules:* as above.

**Initiative die + IM = order value.** *What it is:* the D20 roll plus the initiative modifier, and the resulting order. *Calculation:* initiative stat I = floor((DEX + PER) ÷ 2); IM = floor((I − 50) ÷ 10); score = D20 + IM. Roll once per encounter. *Example (illustrative):* Fixture I = floor((50 + 70) ÷ 2) = 60, IM = floor(10 ÷ 10) = 1; a D20 roll of 12 gives 13. *Mistakes:* use effective attributes; do not re-roll each round. *Rules:* [Time and Actions, initiative](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#4-encounter-action-economy) and the [page 1 guide](01-Page-1-Primary-Character-Sheet.md). The IM conversion is **[PROVISIONAL]** pending playtest.

**Awareness.** *What it is:* who has noticed whom. *In play:* a character cannot react to an attack they have not noticed. *Rules:* [Combat, encounter procedure](../../../Rules%20and%20Mechanics/Combat.md#encounter-procedure).

**Position (engaged / near / far / out of reach).** *What it is:* where a participant is in theater of the mind terms; no map, grid or miniatures. *In play:* update as movement and cover change. *Rules:* as above.

**Action used (main / movement / reaction).** *What it is:* which of the round's allowances are spent. *In play:* each round you have one main action, one movement allowance and one reaction; unused actions expire and nothing is banked. *Mistakes:* do not record actions from the Proposed procedures (Aim, Ready, Delay, dedicated Hide, Hunker down); they are not active. *Rules:* [Time and Actions section 4](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#4-encounter-action-economy).

**Declared intent, target; Modifiers.** *What they are:* what the participant declared and against whom, and the distinct modifiers applied. *In play:* defenders declare evasion or close defense before dice are rolled. *Mistakes:* count cover, armor or impairment only once. *Rules:* [Combat, Resolution](../../../Rules%20and%20Mechanics/Combat.md#resolution).

**Roll, category; Opposition.** *What they are:* the D100 result and degree, and the opposing result. *In play:* the attacker must succeed and strictly win (higher degree first, then the signed margin); a tie or both failing means no hit. *Rules:* [Resolution, opposed checks](../../../Rules%20and%20Mechanics/Resolution.md).

**Harm; Protection; Pool change; Condition; Elapsed time.** *What they are:* penetrating harm applied, the armor value subtracted once, the changes to HP, stamina or stress, any condition applied, and time elapsed. *Calculation:* one D20: 1 to 5 = 1, 6 to 10 = 2, 11 to 15 = 3, 16 to 20 = 4; add the harm profile (Low 0, Moderate +1, High +2, Extreme +3) and the degree (strong +1, exceptional +2, critical +3); subtract armor (0 to 3, once). *In play:* carry lasting results to pages 1 and 3; the clock advances once for completed rounds. *Mistakes:* a condition already imposed is not stacked. *Rules:* [Combat, harm and protection](../../../Rules%20and%20Mechanics/Combat.md#harm-and-protection).

## 7. Extended task and project tracker (UPT)

One tracker per task, shared by everyone working on it. Record only the task, size, current progress (**one** representation), work interval, who may contribute in parallel, the danger tracker with trigger and consequence if used, and any prerequisite or suspension reason ([Universal Progress Tracking, minimal bookkeeping](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#8-minimal-bookkeeping), `CAN-094#8-minimal-bookkeeping`).

**Task.** *What it is:* the task in a few words. *In play:* write at the start. *Mistakes:* one tracker per task; no individual trackers for shared work. *Rules:* as above.

**Size (4 / 6 / 8 / 12).** *What it is:* the number of boxes: minor 4, moderate 6, substantial 8, major 12. A very large project is staged and only the current stage is tracked. *In play:* the GM sets it. *Mistakes:* no other sizes. *Rules:* [UPT tracker sizes](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#2-tracker-sizes-and-records).

**Progress (5/8 or boxes, not both).** *What it is:* how much of the task is done. *In play:* write the number over the size **or** mark boxes; never both. *Example (illustrative):* substantial size 8 with 5 boxes marked is 5/8. *Rules:* as above.

**Work interval; Method (assisted or parallel; capacity).** *What they are:* how long one unit of work takes, and how helpers contribute. *In play:* one check per interval; helpers follow the assistance rule (+5 each, at most two, total +10) or parallel capacity as the GM sets. *Rules:* [UPT](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#2-tracker-sizes-and-records); [Resolution, assistance](../../../Rules%20and%20Mechanics/Resolution.md).

**Danger tracker (size, n, trigger, consequence).** *What it is:* an optional tracker of the same sizes for a genuine escalating threat attached to the work. *In play:* the declared trigger (for example elapsed time) advances it; write the consequence when it fills. *Mistakes:* use it only for a real escalating threat. *Rules:* [UPT, danger tracker](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#2-tracker-sizes-and-records).

**Prerequisite or suspension reason, notes.** *What it is:* why work cannot proceed, if it cannot. *In play:* suspended work keeps its progress. *Rules:* as above.
