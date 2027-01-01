# E03 Part 1: Fifteen-Topic Core Compatibility Check

**Evidence record | 2026-12-24 | Status: self-verified by the implementing agent; independent Atlas verification and owner acceptance pending**

Required by Planning Decision 5, E03-D18 and binding owner clarification 6 (CF-143 to CF-161), and authorized with E03 Part 1 implementation by the owner directive of 2026-12-24 20:48Z. It was performed **before any new mechanical rule was written**, as clarification 6 requires. Every one of the fifteen topics was evaluated in full against its approved scope. No topic was assumed irrelevant on the preliminary touchpoint table in section 6 of the [E03 package](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/fd8cd9e03aa3b44dbf8cf020bae993791631c2ba/Development/E03-Part-1-Baseline-Review-and-Owner-Decision-Package.md), which is not the check.

## 1. Basis

| Item | Value |
|---|---|
| Repository | `Stormchyld2/Cindrix-ttrpg-foundation`, branch `main` |
| Baseline revision | `86c9acd` (Wave 0 formally closed, CF-164). No later commit existed when the check began |
| Governing decisions | E03-D01 to D18 (Option A) with clarifications 1 to 6, CF-143 to CF-161; CF-163; CF-164 |
| Scope of each topic | The topic's disposition in the Approved Research Decisions record (RD-007, RD-009, RD-018, as cited per topic) read with the topic's owning rules |
| What "conflict" means here | A statement of the E03 design (decisions D01 to D18 and the clarifications) that would contradict, or force a change to, an accepted U-series rule or approved number |
| Not done | No playtest, calibration or independent verification. This is a desk check |

The fifteen topics are those of the package's touchpoint list: R01, R02, R03, R04, R06, R07, R08, R09, R13, R22, R23, R26, R28, R29 and R40. All are **research topics**, cited here with their prefix. Where a Resolution rule is meant it is written "Resolution R01" and so on, so no identifier is ambiguous (finding BF02). Research topic R05 (modifier stacking) and the topics R10 and R25 are addressed by decisions D10, D06 and D08 and are not part of the fifteen.

## 2. Result

**No genuine conflict with an accepted U-series rule or approved number was found in any of the fifteen topics. Nothing is returned to the owner for resolution. Implementation proceeds.**

Fourteen topics are **Compatible**. One, research topic R26, is **Compatible with a required statement**: the framework must make each ability say whether an imposed penalty is a condition inside the Quick Start, Casual and Standard cap or a temporary attribute Modifier. That is a record requirement the approved design already supplies (D04, D10, clarification 3). It changes no rule and no number. Three observations that are not conflicts are recorded in section 4.

| # | Topic | Result |
|---|---|---|
| 1 | R01 Meaningful dice rolls | Compatible |
| 2 | R02 Single-roll efficiency | Compatible |
| 3 | R03 Graduated outcomes | Compatible |
| 4 | R04 Opposed resolution | Compatible |
| 5 | R06 Cooperation | Compatible |
| 6 | R07 Risk versus effectiveness | Compatible |
| 7 | R08 Consequential failure | Compatible |
| 8 | R09 Resolution granularity | Compatible |
| 9 | R13 Competing objectives | Compatible |
| 10 | R22 Competence versus readiness | Compatible |
| 11 | R23 Recovery versus safety | Compatible |
| 12 | R26 Condition interactions | Compatible, with a required statement (O1) |
| 13 | R28 Fatigue and carrying capacity | Compatible |
| 14 | R29 Injury and death spirals | Compatible |
| 15 | R40 Genre-specific availability | Compatible |

## 3. Topic-by-topic evaluation

Line numbers are at `86c9acd`. "Framework" means the E03 Part 1 design as approved.

### 3.1 Research topic R01: meaningful dice rolls

- **Approved scope.** RD-007: retain. Establish intent, feasibility, governing capability and stakes first; routine feasible actions need no roll; impossible actions cannot be made possible by rolling; do not require a roll merely because a skill exists. Owners: Resolution R01 (line 189) and GM-01 (line 260); UPT line 12; F11 section 3 (line 306).
- **Framework.** Gates, declaration and validation come before resolution; routine and impossible uses are resolved without a roll; an uncertain use takes the governing procedure. Being an ability is never a reason to roll.
- **Result: Compatible.** The framework adds no roll that R01 would not already require.

### 3.2 Research topic R02: single-roll efficiency

- **Approved scope.** RD-007: retain. One check resolves the declared uncertainty and its existing outcome band. Separate checks stay legitimate for distinct uncertainty (resistance, the optional circumstance D20), never a second attempt at the same success. Mandatory harm, quality and opposition procedures are not removed. Owners: Resolution R01 to R06; UPT section 3.
- **Framework.** Clarification 1: one governing resolution procedure per activation; opposed checks, D20 harm and extended-task checks that belong to it apply; no redundant activation check because an effect is extraordinary. This is the RD-007 R02 disposition stated for abilities.
- **Result: Compatible.** The package's older "one roll at most" wording is superseded by clarification 1 and is not carried into the rule.

### 3.3 Research topic R03: graduated outcomes

- **Approved scope.** RD-007: retain. Use existing outcome bands and owning-rule consequences; do not extrapolate UPT progress increments to other rules; preserve critical consequences and thresholds. Owners: Resolution R06 (line 224), GM-01 "Reading a success" (line 276).
- **Framework.** Outcome variations name which existing degrees change the result and give fictional benefits only unless an owning rule gives a number. No new band, threshold or increment.
- **Result: Compatible.**

### 3.4 Research topic R04: opposed resolution

- **Approved scope.** RD-007: reconcile. Preserve domain-specific ties, mutual failure and defense rules; invent no universal tie-breaker; if neither achieves intent, retain the established state unless an existing consequence applies. Owners: Resolution R06 opposed table (line 224 on), Combat section 1 (line 25).
- **Framework.** Active opposition and counteraction reuse the strict-win rule, the status-quo tie and mutual failure as written. A reactive defence uses the F11 reaction declared before dice (Combat line 21).
- **Result: Compatible.** No tie or probability is changed.

### 3.5 Research topic R06: cooperation

- **Approved scope.** RD-007: retain. Existing assistance eligibility and limits; one lead check; no duplicate credit or extra helper bonus for the same labor; crews under F23A are distinct from assistance. Owners: Resolution R02 (line 193), F11A Help (line 439), UPT section 5, F23A (line 145).
- **Framework.** Group or assisted abilities use R02 assistance: one lead, up to two helpers, +5 each, total +10. No cumulative bonus. Command of other beings is not touched (D09 boundary; owner F23A).
- **Result: Compatible.**

### 3.6 Research topic R07: risk versus effectiveness

- **Approved scope.** RD-007: reconcile. State risk and intended effect separately before resolution; use the circumstance or danger procedure only for genuinely independent uncertainty; add no risk rating, mandatory die or new outcome table. Owners: Resolution R04 (line 201), UPT section 7.
- **Framework.** The declare step states the foreseeable consequence before uncertainty is resolved (F11 section 3). No risk rating, die or outcome table is added.
- **Result: Compatible.**

### 3.7 Research topic R08: consequential failure

- **Approved scope.** RD-007: retain. Contextual failure; essential conclusions keep independent discovery routes; a failed check does not award the intended result; a retry needs changed circumstances or cost. Owners: Investigation F15 (lines 65, 126), Resolution R02 (line 193).
- **Framework.** A declared consequence, no new failure table, no retry without changed circumstances. The two universal limits of D05 (no essential clue made unnecessary; no compelled decision or belief) carry the Investigation and Social Interaction limits (Social lines 154, 221, 377) to every ability.
- **Result: Compatible.**

### 3.8 Research topic R09: resolution granularity

- **Approved scope.** RD-007: retain. Match resolution to meaningful uncertainty and scope; do not track minor steps; increase detail only when choices or consequences warrant it. Owners: UPT section 1, F11 section 2 (line 303).
- **Framework.** A record is required only where an ability adds something the ordinary rules do not give (D03). Start, expiry and next upkeep are recorded only if needed. No per-ability tracker.
- **Result: Compatible.** The preliminary table marked this topic "No"; the full evaluation finds it touched through D03 and D15, and compatible.

### 3.9 Research topic R13: competing objectives

- **Approved scope.** RD-007: reconcile. Use each authoritative progress record with declared intervals and deadlines; record shared accomplishments once; resolve simultaneous outcomes in F11 and F24 order; exclusive victory or unresolved tie rules escalate rather than invent a race mechanic. Owners: UPT sections 4 and 7, F24, F11 sections 3 and 5 (lines 306, 374).
- **Framework.** An extended activation reuses UPT with no ability tracker. A sustained effect and an exclusive active task by one actor are governed by F11 section 5. The framework invents no race, tie-break or priority rule.
- **Result: Compatible.** The preliminary table marked this topic "No"; the full evaluation finds the touch (extended activation, concurrent upkeep) and compatibility.

### 3.10 Research topic R22: competence versus readiness

- **Approved scope.** RD-007: retain. Learned capability stays separate from temporary readiness; fatigue never causes permanent skill loss; rest restores readiness, not competence. Owners: F13 stamina (line 156), F14, Skills.
- **Framework.** D13: temporary inability to activate is not loss of the ability; losing a continuing requirement stops use without erasing what is learned; regaining access refunds nothing.
- **Result: Compatible.**

### 3.11 Research topic R23: recovery versus safety

- **Approved scope.** RD-007: reconcile. Eligibility to recover, the actual rest or treatment interval and environmental safety are distinct; no duplicate rest credit; no blanket safety requirement. Owners: F13 recovery (lines 164 to 166), F11 section 6 (line 377), Survival.
- **Framework.** The record field "Recovery" is used only where an ability genuinely needs one and never as a universal cooldown. Stamina and HP recovery stay with F13. The framework adds no recovery rate, no safety gate and no second rest credit.
- **Result: Compatible.** The preliminary table marked this topic "No"; the full evaluation finds the label touch (the RD-005 field "Recovery" against F13 recovery) and requires the rule to say so (BF10).

### 3.12 Research topic R26: condition interactions

- **Approved scope.** RD-007: reconcile. Interaction references by cause, affected activity, owning penalty and duration; highest injury or illness penalty once; highest stress band once; distinct conditions follow R03; a conflict with approved numerical rules escalates. Owners: F12B conditions (Combat line 497 on), Resolution R03 and GM-01 stacked-penalty order (lines 199, 294), F13, F14, F20A.
- **Framework.** An ability-imposed state is either an existing condition, or a new condition defined with cause, effect, duration, removal and stacking (Combat line 195), or a temporary Modifier under Attributes (lines 97 to 119). The same condition never stacks with itself. The Interactions field answers the eight RD-005 questions.
- **Result: Compatible, with a required statement (O1).** The Quick Start, Casual and Standard cap of −30 covers "injury (highest once) + stress band (highest once) + conditions". A negative temporary attribute Modifier is not one of those three. The existing rules already treat the two channels separately, so this is not a conflict. The framework must therefore require each record to say which channel an imposed penalty uses, and combinations must be assessed collectively (clarification 3), so that a designer cannot route a penalty around the cap by silence.

### 3.13 Research topic R28: fatigue and carrying capacity

- **Approved scope.** RD-007: reconcile. Load is recorded once; effective capacity and exertion use owning rules; no second fatigue inventory slot system; Proposed load provisions are not promoted. Owners: Inventory Rules F17 and F17A (lines 117, 398), F13 stamina, Optional Rules F17A row.
- **Framework.** Resource cost names its actual owner and an existing tracking method; Stamina as a cost is allowed only in amounts a module brings and the owner approves. A change to carrying capacity is a temporary Modifier to effective STR, counted once; an ability that alters carried weight needs the explicit exception Inventory Rules line 265 already demands. Item-borne extensions stay Proposed (line 263).
- **Result: Compatible.** The preliminary table marked this topic "No"; the full evaluation finds the touch (cost owners, STR Modifier, item-borne abilities) and compatibility.

### 3.14 Research topic R29: injury and death spirals

- **Approved scope.** RD-009 (owner response b): controlled feedback. Retain existing injury values; only the highest injury penalty applies; independent conditions combine under existing modifier rules; multiple descriptions of one impairment give no extra penalty; no new injury pools, trackers or dice; balance by playtest. Owners: F13 (lines 253, 260), Resolution R03.
- **Framework.** An ability applies harm, exposure, stress and recovery only through the owning rule; it creates no new injury pool, tracker or die. Balance question "risk" and combination review are part of D14.
- **Result: Compatible.** The preliminary table marked this topic "No"; the full evaluation finds the touch (effects applied through F13) and compatibility. No injury value changes.

### 3.15 Research topic R40: genre-specific availability

- **Approved scope.** RD-018: owner-delegated design direction adopted; the profile determines which skills, competencies, abilities and technologies are available; implementation was a dependency of FEX-01. Owners: Campaign Profiles (lines 1 to 37), Catalogue Interfaces, Optional Rules module table (line 584) and continuity rule (line 675).
- **Framework.** D02 and D16: one Elective module, off by default; a profile lists which abilities exist; dependencies must resolve before an ability is enabled; preset detail changes record detail, never outcomes (F11 section 7). Clarification 5: disabling keeps knowledge, possessions, history and state, without continuing benefits; re-enabling does not restore expired effects, refund resources or reset durations. This reads consistently with the continuity rule at Optional Rules line 675 ("Disabling a module suspends its future scheduled effects without erasing identity, visibility or history. Re-enabling does not resume them automatically"), which is cited and not changed.
- **Result: Compatible.**

## 4. Observations that are not conflicts

| # | Observation | Disposition |
|---|---|---|
| O1 | Penalty channel (topic R26 above): the −30 cap covers injury, stress and conditions, not a temporary attribute Modifier | The rule requires each record to name the channel and requires collective assessment of combinations. No existing rule or number changes |
| O2 | The Dazed condition gives "no reaction until the end of the character's next turn" (Combat line 510) | A reactive ability uses the reaction, so a Dazed character cannot use it. This follows from the framework and from the condition. Stated in the rule as an application, not a change |
| O3 | Time and Actions line 57 already permits module exceptions "defined and balanced"; line 160 expects spellcasting and class modules to define time requirements "rather than introducing an entirely separate time system" | The framework supplies the record of an exception (D06) and approves none. Consistent |

**Read with the owner's final correction 2 (CF-166).** The finding stands that the cap and a temporary attribute Modifier are different channels. The channel follows the existing owning rules, and a condition cannot be relabelled as a Modifier to avoid the cap. This note does not alter the findings above.

## 5. Items the check confirms are open, not conflicts

These are the downstream requirements already recorded on approval (package section 15). They are gaps that a module fills, not contradictions of an accepted rule: no approved Stamina spending amount (BF07), no approved sustained-effect capacity (BF08, clarification 2), no approved procedure for a single-target non-harm effect (BF05, clarification 4), and the E01 link to be added when E01-M1 exists (BF06). The rule lists them as open items.

## 6. Disposition

No topic returns to the owner. The implementation of E03 Part 1 proceeds on this basis. Atlas's independent verification of this check, and the owner's formal acceptance, remain outstanding.
