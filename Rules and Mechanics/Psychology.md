# Psychology

Original approval and playtest status retained. Fictional game mechanics, not clinical guidance.

Source: [Mechanics/Combat-and-Health/F14-Psychological-Mechanics.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Mechanics/Combat-and-Health/F14-Psychological-Mechanics.md) · blob `0982ada8fa1825a50d507b9c10383e754cca96b5`.

# F14 — Psychological Mechanics

Fictional game mechanics, not clinical assessment or advice. This file is the tabletop authority (historical source: DESIGN-NOTES Section 4.4, not compared line by line), with F03 player agency, F06 derived attributes, F11 clock, F13 physical recovery. No new numerical defaults.

## Pressure and resilience
Stress is integer0–100, initially0 unless agreed history. P=floor((effective WIL+effective CON)/2) is resilience reference, not a spendable pool. HP and stamina remain separate. GM establishes meaningful distinct pressure event, intensity low5/moderate10/high20 and stakes before one WIL check using R01–R03. Routine or unchanged repeated stimulus does not trigger repeated checks. Possible uncertain checks clamp1–99; natural01 critical success,100 critical failure. Ordinary success adds floor(intensity/2); strong, exceptional or critical success adds0; failure adds intensity; critical failure adds intensity+5. Clamp stress0–100. No additional pressure die.

## Bands and functional effects
For living characters use thresholds at least1: strained=max(1,ceil(P/2)), pressured=max(1,P), overwhelmed=max(1,min(100,P+25)). Highest applicable band wins, including coincident thresholds. Below strained composed, strained -5, pressured -10, overwhelmed -20. Apply only to materially affected tasks; no duplicate WIL impairment. In the **Quick Start, Casual and Standard presets**, stress-band, injury and condition penalties are cumulative up to a combined −30 cap; Advanced and Simulation stay cumulative without it (F12B "Penalty cap and evaluation order"). Reevaluate bands after resilience changes without automatically changing stress. Player chooses plausible response: pause, seek support, withdraw or continue with applicable penalty. No compulsory violence, arbitrary loss of agency or diagnosis.

*Examples:* F14A (proposed) gives worked examples for intensity 5, 10 and 20.

## Recovery and support
Safe eligible quiet hour reduces5; adequate eight-hour sleep reduces20 instead of hourly stress recovery for same interval. Illness may prevent rest from qualifying; whenever rest qualifies, apply the normal F14 recovery amount. No illness-specific stress recovery rate. (Owner-approved Stage 1 ruling.) Clamp at0. Consensual supportive interaction with appropriate skill may reduce additional5 once per day on success. No repeated farming or recovery during ongoing acute threat. F11 records elapsed intervals, evidence and unique outcome IDs. F13 stamina/HP recovery remains separate; eligible rest can update independent pools but not duplicate the same stress award. Failed support does not automatically increase stress. Resource and support availability depend on fiction, not era label.

## Persistent conditions and safety
Advanced persistent condition requires player and GM agreement following major event or sustained overwhelmed state; record specific fictional triggers, functional effects, review date and agreed support. Qualified support and time can modify or resolve through agreed reassessment; no fixed clinical timetable or automatic mental illness. Simulation adds longitudinal tracking and support availability, not compulsory extra rolls. Respect table safety boundaries, allow omission or abstraction of distressing content, and preserve player control of character personality. Anomalies in F25 do not automatically impose sanity loss. These procedural safeguards elaborate existing agency principles under delegated authority.

## Modes and records
Standard stress and current band; Advanced distinct events and agreed persistent conditions; Simulation longitudinal record and resource access. Same numeric rules. Record character, event ID, intensity, declared stakes, WIL target, roll/category, prior/result stress, resilience, applicable band, affected tasks, recovery interval ID, support date and consent, condition review and GM adjudication. Keep sensitive fictional notes access-controlled by table agreement. No automatic reset on era or mode transition.

## Analytical balance
For possible WIL target T, expected stress increment before clamp is [floor(I/2)*(T-floor(T/2)) + I*(99-T) + I+5]/100, except T=1 where natural01 replaces ordinary success. More generally enumerate categories explicitly. At T50, intensity5/10/20 expected increments3.05/6.3/12.55 respectively. Recovery rates intentionally differ between quiet hours and full sleep; choose one route per interval, never stack. F36 must test frequency, recovery availability, player agency, condition relevance and pacing. No human gameplay or clinical validation claimed.

## Acceptance
Reference tests cover all target/roll/intensity combinations, stress bounds, resilience thresholds including coincident bands, recovery eligibility and duplicate support/event protection. F25 anomaly and F16 social consequences remain separate. No canonical numeric changes.


---

Source: [Rules/Combat-and-Health/F14A-Fear-and-Pressure-Examples.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Rules/Combat-and-Health/F14A-Fear-and-Pressure-Examples.md) · blob `58f0bb32143fe3b44405f7b30817268def9b82f3`.

# F14A — Fear and Pressure Examples

Fictional game mechanics, not clinical assessment or advice. Companion to F14 and GM-04. **Status: Proposed, playtest required.** F14 already owns the mechanics: one WIL check per meaningful, distinct pressure event at intensity 5 (low), 10 (moderate) or 20 (high), stress 0 to 100, bands, recovery. This file adds no new numbers to that system. It gives the GM a table of worked examples so that "low, moderate or high" is a decision made against examples instead of a guess.

Stress stays fully recoverable. Nothing in this file creates permanent loss, a sanity pool, an insanity table or a forced behavior. Player agency stays intact (F14).

**Marking.** *(P)* marks a judgment call. Section 6 lists them.

## 1. Choosing the intensity

Ask three questions about the event, in order:

1. **Is it a distinct, consequential event?** Ordinary tension, a repeat of something already faced, or routine unpleasantness gets no check (F14).
2. **What is at risk right now?** Position or comfort points toward 5. Serious harm, loss or exposure to the character or someone they care about points toward 10. An immediate threat to life, or a loss that cannot be undone, points toward 20.
3. **How close and how sudden?** Something seen from a distance, expected, or already understood sits a step lower than the same thing arriving without warning. *(P)* Move the intensity **one step** (20 to 10, or 10 to 5) when the character is **prepared for that kind of event by occupation, training or direct recent experience**, and **one step up** (5 to 10, or 10 to 20) when it is close, sudden and personal. Never move more than one step in total, and never above 20 or below 5.

## 2. Examples by intensity

These are examples of the *fiction*, not a list of triggers. Use the closest row.

### Low pressure (intensity 5)

| Event | Notes |
|---|---|
| A tense but civil confrontation with someone who has authority over the character | Pressure, not danger |
| A near miss: a vehicle swerves, a ledge gives, a shelf falls an arm's length away | Over before it matters |
| Being followed for a few blocks by someone who might be nothing | Uncertain threat |
| Finding evidence of a break-in at home or at work | Violation without a present threat |
| A public embarrassment or accusation in front of colleagues | Social, no physical risk |
| Working in total darkness or a collapsed space for the first time | New and unpleasant, manageable |
| Hearing a gunshot at a distance | Alarming, not close |
| A sudden loud alarm in a place that should be quiet | Startle |

### Moderate pressure (intensity 10)

| Event | Notes |
|---|---|
| Being shot at, or threatened at close range with a weapon | Present danger, escape possible |
| Finding a body or serious scene of violence the character did not expect | Shock, no immediate threat |
| A trusted person turning on the character, or a betrayal confirmed | Loss of footing |
| Being trapped for an extended time with no clear way out | Rising helplessness |
| Realizing the character has been deceived at serious cost to others | Guilt and exposure |
| Watching an ally take a serious injury | Close and personal |
| A vehicle crash the character survives | Sudden, bodily |
| Facing an inexplicable event in an optional anomaly scenario (F25) that is distinct and close | Only when the scenario calls for it |

### High pressure (intensity 20)

| Event | Notes |
|---|---|
| The character's own life in immediate doubt: unstable at zero HP and aware of it, trapped in a failing structure, held at gunpoint with a fired weapon in the room | Immediate and personal |
| Witnessing the death of someone close | Irreversible loss |
| Being forced to choose between two people in immediate danger | No safe choice |
| Being hunted by someone who has already hurt the character, with no safe place left | Sustained, personal |
| Waking at the center of a disaster the character cannot affect | Overwhelming scale, personal stake |
| A direct confrontation with an anomaly in an optional horror scenario, at the scenario's climax | Only when the scenario calls for it and the table agreed to it (F14, F25) |

## 3. Reading the result

An example roll for a character with P = 50 (bands: composed 0 to 24, strained 25 to 49, pressured 50 to 74, overwhelmed 75 to 100):

| Event | Intensity | WIL check result | Stress gained | Resulting band (start 0 unless stated) |
|---|---:|---|---:|---|
| Distant gunshot | 5 | Failure | 5 | Composed |
| Close threat with a weapon | 10 | Standard success | 5 | Composed |
| Close threat with a weapon | 10 | Failure | 10 | Composed |
| Witnessing a death | 20 | Failure | 20 | Composed |
| Witnessing a death | 20 | Critical failure | 25 | Strained |
| Witnessing a death, with stress already 40 | 20 | Failure | 60 | Pressured |

Remember the benefit of a good roll: strong, exceptional or critical successes add nothing. The band penalty (−5, −10, −20) applies only to tasks the pressure actually affects.

## 4. Handling it at the table

- **Stakes first.** State the intensity and what is at risk before the player rolls.
- **One check per event.** A fight does not call for a WIL check each round. The distinct events within it (a close shot, an ally down, being cornered) each qualify once.
- **Offer the exits.** The player decides whether the character pauses, seeks support, withdraws or continues with the band penalty.
- **Aftermath.** Recovery follows F14. A scene in which the characters can sit quietly, eat and sleep does the work; GM-04 section 5 is the table.
- **Safety.** The table's agreed boundaries from Session Zero come first. Any example here may be omitted, abstracted or handled off-screen (F14).

## 5. Where this lives

GM-04 carries a short pointer to this table. The printable GM table for intensity 5, 10 and 20 is section 2 as written.

## 6. Judgment-call register

1. Preparedness lowers the intensity one step, and a close, sudden, personal event raises it one step; never more than one step total and never outside 5 to 20.
2. The placement of every example in a tier. The tiers themselves are F14 canon; the placement is a recommendation the GM can override.
3. Anomaly examples appear only for optional horror scenarios and only as distinct events the scenario calls for.

## 7. Acceptance

No human playtesting has taken place.


---

# GM-04 — Psychology: Stress, Resilience and Major Events
**GM desk reference — approved rules.** No additional sanity pool, pressure die, insanity table or forced character behavior.

## 1. Set up once per character
**Resilience P = floor((WIL + CON)/2).** Stress starts at **0/100**, unless established history says otherwise. Calculate these thresholds **once**, and only recalculate if P changes:

| Strained begins | Pressured begins | Overwhelmed begins |
|---|---|---|
| max(1, ceil(P/2)) | max(1, P) | max(1, min(100, P+25)) |

**Example P=50:** Composed 0–24; Strained 25–49; Pressured 50–74; Overwhelmed 75–100.

## 2. Meaningful pressure event: one WIL check
**Only distinct consequential events qualify.** No roll for ordinary tension, routine inconvenience or repeated unchanged exposure. Declare stakes and intensity first; use the ordinary D100 WIL rules.

| Event intensity | Low | Moderate | High |
|---|---:|---:|---:|
| Stress value | 5 | 10 | 20 |

| WIL outcome | Stress gained |
|---|---|
| Strong / exceptional / critical success | 0 |
| Standard success | floor(intensity/2) |
| Failure | Full intensity |
| Critical failure | Intensity +5 |

Clamp current Stress to **0–100**. Do not add a D20 pressure roll.

**Examples by intensity:** F14A (proposed) lists worked examples for 5, 10 and 20 to help choose the tier.

## 3. Apply the current band
| Band | When Stress is… | Relevant-task penalty |
|---|---|---:|
| Composed | Below strained threshold | 0 |
| Strained | At least strained threshold | −5 |
| Pressured | At least pressured threshold | −10 |
| Overwhelmed | At least overwhelmed threshold | −20 |

**Use the highest applicable band only, including coincident thresholds.** Penalty applies **only** when pressure materially affects the task; never duplicate the same WIL impairment. Overwhelmed characters retain player choice: pause, continue, seek support, withdraw or another feasible response.

## 4. Major psychological event: optional lasting consequence
A **singular severe event** or **sustained overwhelmed state** may justify a *player/GM-agreed* persistent fictional condition **in addition to** the existing Stress score. It is not automatic at a number and requires **no second roll**.

| Record | GM and player decide |
|---|---|
| Event | What happened and why it matters to this character |
| Specific trigger | Which future circumstances bring it into play |
| One concrete effect | A relevant functional or social consequence, **not** a second blanket penalty |
| Character response | What the **player** chooses to do |
| Support / review | What may help, and the in-world date for reassessment |

**Examples:** a survivor hesitates to return to one hazardous site; a witness is wary of a particular organization; an investigator asks for a pause before revisiting a distressing case. These are negotiated fictional effects, not diagnoses, compulsory phobias or forced loss of control. Existing checks resolve uncertain actions. Do not stack a second version of an existing stress penalty. Conditions change or clear through agreed reassessment, not arbitrary permanence.

## 5. Recovery table
| Safe situation | Stress reduction |
|---|---:|
| One quiet hour | −5 |
| Adequate eight-hour sleep | −20 **instead of** hourly recovery for those same hours |
| Consensual supportive interaction, appropriate skill succeeds | Additional −5, **once daily** |
| Ongoing acute threat | No recovery |

## 6. Fast GM record
Character ______ | P ______ | Stress ______/100 | Strained at ______ | Pressured at ______ | Overwhelmed at ______

Event / intensity ______ | WIL result ______ | Stress gained ______ | Current band ______ | Does pressure affect this task? □ Yes □ No

**Major event only:** Trigger ______ | One effect ______ | Player response ______ | Support ______ | Review date ______

**Pacing check:** meaningful distinct event? If no, **skip the WIL roll**. The psychology system is a tool for consequential fiction, not a check for every tense scene.

Illness may prevent rest qualifying; whenever rest qualifies, normal F14 stress recovery applies. See [F20A (Disease)](Disease.md).

---

## F14B — Fictional dependence and recovery (OD-30)

**Owner-approved optional working module; F36 required; off in every preset unless explicitly elected at Session Zero, even Simulation.** Fictional game conditions, not medical guidance, dosage, timelines, diagnosis or real withdrawal treatment. No mechanic makes consumption desirable or forces player decisions. No real substances or values assigned.

Use one record per fictional dependence condition: intensity D=0–3, recovery progress R=0–3, trigger description, agreed eligible support, next review, event IDs and consent. Default D0/R0; established history by agreement. GM and player elect whether a materially harmful recurring fictional exposure creates a dependence review; no automatic review per dose or item. At most one exposure review per meaningful distinct in-game day with recurring exposure and consent. If uncertainty matters, one raw WIL check at standard 0 (or one R03 difficulty declared for significant fictional strain, no stacking). Strong or better leaves D unchanged, standard success leaves D unchanged, failure increases D by one, critical failure increases D by one and records agreed fictional complication; cap 3. No additional harm roll by default. D0 no condition. D1 mild, D2 persistent, D3 severe. On a distinct agreed trigger when condition is relevant, use one F14 pressure event with intensity 5/10/20 respectively; no repeat rolls for unchanged circumstance. Only existing F14 stress bands create impairment; no separate dependence penalty, no duplication of injury, deprivation or exposure. Any independently established fictional medical complication uses F13 under its own criteria and qualified support, not automatic damage.

Recovery uses one planned eligible in-game review interval chosen once with table agreement (default one game week; abstract pacing, not clinical schedule). Require feasible agreed support and no unresolved acute exposure during interval; one Medicine or suitable support check by eligible lead with R02 assistance, or routine recovery progress when GM judges certain. Standard or better earns +1 R, exceptional/critical still +1; failure retains R, critical failure declared fictional setback but no automatic harm. On R3 decrease D by one and reset R0. A distinct exposure event that actually increases D resets R0 once; no automatic relapse from a failed check. At D0 remove active condition; preserve historical record only by consent. Support and rest still use F14 once per eligible interval, no duplicate benefit, recovery or time. A player may leave the module off or abstract it at any time; no penalty for opting out. Example D2/R2, eligible successful review → D1/R0; distinct mild trigger may use intensity 5 once. F36 tests pacing, consent, non-stacking and sensible integration, not clinical validity.

Source: [Blackbox tabletop OD-30](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/commit/46ddcc41ba676cdf3f78d9ea7015c11f6630ed33), owner-authorized universal synchronization, 2026-12-18; F36 pending.
