# Resolution

## U03 — Full recovered owner-approved design provisions

**Source:** Jay-supplied discussion text, 20 December 2026, lines 1485–1761; explicit owner approval at line 1782. This is the detailed approved package content, not an abbreviated approval-register entry. Original proposal wording, examples, and status qualifications are retained; proposal wording in a package approved as a whole does not promote individually provisional mechanics, illustrative examples, or future module requirements to executable rules. Existing calibrated procedures and later owner rulings remain authoritative for their scope.

This is arguably the most universal part of our existing system. Very little mechanical conversion is necessary. A sword attack, a computer repair and a magical ritual can all use the same underlying resolution engine.

### 1. Universal dice system

| Dice | Function |
| --- | --- |
| D100 | Attribute checks, skill checks, attacks and opposed checks |
| D20 | Harm, initiative, chance rolls, random tables and optional independent circumstances |

D100 and D20 are the only universally required dice across the Cindrix game line. Elected modules may require additional approved dice.

### 2. Degrees of success

Retain the existing resolution mechanics without numerical changes.

| Outcome | Roll requirement |
| --- | --- |
| Critical success | Natural 01 |
| Exceptional success | Within the lowest 20% of the target |
| Strong success | Within the lowest 50% of the target |
| Standard success | At or below the target |
| Failure | Above the target, through 99 |
| Critical failure | Natural 100 |

Higher degrees take precedence. Existing rounding rules remain unchanged; the Foundation-wide rounding convention below applies where a rule states none.

### Foundation-wide rounding convention (CF-045)

1. Keep full intermediate precision through a calculation; round only the final result, and only where a rule requires a rounded figure.
2. Round to the increment the rule specifies (whole unit, smallest currency unit, quarter unit, one decimal place for a displayed figure). An exact half rounds upward to that increment.
3. An explicit rounding rule of a subsystem takes precedence over this convention (for example integer seconds rounded upward, whole labor hours rounded once, half-up to a whole currency unit, or the quarter-unit rule); this convention supplies the rule only where a subsystem states none.
4. Display rounding never changes the actual recorded time, resources, hours, funds or progress. Record the exact figure; a rounded display of it is only a display.


Universal resolution reference

Effective D100 target

60

Critical success

1%

Exceptional success

11%

Strong success

18%

Standard success

30%

Failure

39%

Critical failure

1%

Total success probability

60%

Total failure probability

40%

### 3. Universal difficulty ladder

| Difficulty | Modifier |
| --- | --- |
| Very easy | +30 |
| Easy | +20 |
| Favorable | +10 |
| Standard | 0 |
| Challenging | −10 |
| Difficult | −20 |
| Severe | −30 |
| Extreme | −40 |

Final D100 targets remain bounded between 1 and 99. Routine and impossible actions do not require rolls.

### 4. Supporting resolution mechanics

All of the following existing procedures should remain universal.

| Mechanic | Existing procedure |
| --- | --- |
| Direct attribute checks | Full effective attribute |
| Skill checks | Applicable skill and competency modifiers |
| Opposed checks | Outcome degree, then signed margin |
| Assistance | +5 per eligible helper, maximum +10 |
| Retries | Changed circumstances or meaningful cost |
| Pushing a check | Optional additional attempt with declared risk |
| Extended tasks | Accumulated progress |
| Combined skills | Lead skill or lowest applicable target when inseparable |
| Chance rolls | Unmodified D20 against declared probability |
| Circumstance rolls | Optional independent D20 consequence |
| Modifier stacking | Apply each distinct modifier once |

### 5. Extended task resolution

Extended tasks are resolved by [Universal Progress Tracking](Universal%20Progress%20Tracking.md), the single authoritative extended-task framework (CF-052). Its standard tracker sizes are 4 (minor), 6 (moderate), 8 (substantial) and 12 (major). Progress by check outcome: failure 0; standard or strong success +1; exceptional or critical success +2; assured routine work +1 per completed work interval without a roll. The D100 outcome thresholds are unchanged. R02 assistance, retries, pushes and combined skills remain in this file.

This mechanic is particularly useful across different genres.

The same procedure can support research, engineering, magical rituals, construction, investigation and other extended activities. Individual modules determine the applicable time, resources and prerequisites.

### 6. Universalization decisions

| ID | Proposed decision |
| --- | --- |
| U03-01 | Retain D100 and D20 as the only universally required dice; elected modules may require additional approved dice (as clarified by CF-072). |
| U03-02 | Retain all existing degrees of success and probabilities. |
| U03-03 | Retain the difficulty ladder and target limits. |
| U03-04 | Retain direct attribute and skill checks. |
| U03-05 | Retain opposed checks and assistance. |
| U03-06 | Retain retry and optional push procedures. |
| U03-07 | Retain extended task and combined skill resolution. |
| U03-08 | Retain independent chance and optional circumstance rolls. |
| U03-09 | Retain existing modifier stacking and complexity-dependent penalty rules. |
| U03-10 | Require new mechanical modules to use the universal resolution engine unless an explicit exception is approved. |
| U03-11 | Replace Blackbox-specific references and examples with genre-independent equivalents. |
| U03-12 | Preserve the retirement of the standalone Condition Rating mechanic. |

My recommendation is to approve all twelve decisions. There is no reason to redesign a resolution engine we've already invested considerable time developing.

Source: Resolution.md, previously inspected.

### Related authority and source qualifications

No numerical changes were proposed (source line 1780).


> **Earlier repository material retained:** The following previously committed recovery summaries and original migrated rules are preserved without deletion. The detailed recovered provisions above supply the approved universalization scope. Existing approved detailed mechanics, later owner rulings and status qualifications continue to govern; where wording conflicts, retain both sources and refer to the [recovery reconciliation notes](../Development/Phase%201%20Source%20Recovery.md) rather than inventing a resolution.


## U03 — Rebuilt universal procedures

### Resolution procedure
1. Establish intent, feasibility, governing attribute or skill and consequences. Routine feasible tasks succeed without rolling; impossible tasks cannot succeed by rolling.
2. Calculate target from effective attribute or underlying skill plus applicable competency and distinct modifiers; clamp 1–99.
3. Roll D100 and classify in precedence order.

| Result | Outcome |
|---|---|
| Natural 01 | Critical success |
| Otherwise ≤ floor(T/5) | Exceptional |
| Otherwise ≤ floor(T/2) | Strong |
| Otherwise ≤ T | Standard |
| Above T through 99 | Failure |
| Natural 100 | Critical failure |

Difficulty ladder +30,+20,+10,0,−10,−20,−30,−40. Opposed checks compare degree then signed margin; retain existing tie procedure. Eligible helpers +5 each maximum10. Retry requires changed circumstances or meaningful cost; optional push declares risk first. Extended tasks: Universal Progress Tracking (sizes 4/6/8/12; standard and strong +1, exceptional and critical +2, failure and critical failure 0; a critical failure keeps its declared consequence and removes no progress automatically). Combined checks use lead skill or lowest where inseparable. D20 chance uses declared probability; optional circumstance rolls remain separate. No Condition Rating. Apply distinct modifiers once; preserve F12B penalty ordering. All modules share this engine unless explicitly authorized otherwise.

Reconstructed from retained owner decisions and existing source rules; preserve original classifications and detailed source procedures. Original transcript parity not certified.


## Owner-approved universal application — U03

D100 roll-under target 1–99; natural 01/100 critical success/failure; exceptional floor(T/5), strong floor(T/2), standard remaining successes. Difficulty +30 to −40 by 10. Routine/impossible no roll. Opposed outcome then margin; helpers +5 max10; retries changed circumstances or cost; optional push declared risk. Extended tasks: Universal Progress Tracking (sizes 4/6/8/12; standard and strong +1, exceptional and critical +2); combined lead or lowest inseparable. D20 chance, harm, initiative and tables; no Condition Rating. Distinct modifiers once.

Existing detailed procedures and source statuses below remain authoritative; setting-specific content is reference configuration. New modules require explicit calibration. [Approval register](../Development/Phase%201%20Owner%20Approval%20Register.md).


Migration status: R01–R06 retained, subject to their existing approval and playtest status. The later N-011 ruling below controls the retired terminology.

Source: [Rules/Foundation/R01-R06-CORE-RESOLUTION.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Rules/Foundation/R01-R06-CORE-RESOLUTION.md) · blob `ee75eb0fbe4e5367dedda1bc071e9f278ae171a4`.

# R01–R06 Core resolution rules (rule owner)

**Status:** authoritative rule owner for universal resolution, created 2026-12-06 (CICA Block 5). The rule text below derives from the historical DESIGN-NOTES ("Core resolution specification — audit items 2.1–2.6"), where it was approved as delegated working rules subject to playtest. Changes require creator approval; source provenance is retained.

**Mirrors and consumers:** (historical source-repository paths, not in this vault; within the vault this file is the rule owner) Players Handbook chapter 2 (`Publications/Players-Handbook/Chapters/02-resolution.md`), `Resources/GM-Support/GM-01-DIFFICULTY-AND-CHECKS-REFERENCE.md` and `Resources/Reference/MANUAL-CHARTS.md` state these rules for readers; combat (`Mechanics/Combat-and-Health/`), psychology (`F14`) and project systems reference these rules rather than duplicate them.

## Core resolution specification — audit items 2.1–2.6
Status: delegated working rules, subject to playtest. Owns universal resolution; combat, psychology and project-specific systems reference these rules rather than duplicate them.
### R01 Direct attribute checks
Read Base + signed Modifier once ([Attributes](Attributes.md)). Base 65 with +3 gives 68. A challenging −10 check then targets 58. The signed temporary adjustment is already included in 68. Apply the governing stacking limits. A situational −10 on a skill check changes that target alone unless its rule explicitly alters an attribute. Never write it into Base.

Use full effective attribute for uncertain raw capacity (STR lifting within plausible limits, CON resisting physical strain, WIL maintaining composure, PER noticing an immediate stimulus, DEX reflex, INT reasoning, PRE raw social presence). Use skill when learned technique materially determines outcome. No substitution merely to obtain higher target. GM determines applicability and stakes before roll. Apply difficulty and distinct contextual modifiers once, clamp 1–99; impossible and routine actions resolved without roll. Same degrees and opposed rules as skills. Example STR65 challenging -10 gives55; roll22 strong. Deception normally opposed by appropriate learned skill ([Resolve by task](Skills.md#resolve-by-task-not-job-title)), or PER for immediate observation; never automatically reveals truth.
### R02 Assistance, retries and extended checks
One lead rolls; up to two relevant helpers each grant +5 if able to materially contribute, total +10. No helper roll for routine contribution; if independent risky task needed resolve separately, do not also award bonus for same contribution. Helpers share applicable consequences. No assistance where space, knowledge or circumstances prevent it. Example skill55 plus two helpers and difficult -20 gives45.
Retry only after changed circumstances, new information, new resources or meaningful additional time with a declared cost. No repeated identical rolls. Optional push: once per failed noncritical check, if plausible, declare extra risk and cost before rolling again at same target (or changed target only if justified); second failure incurs declared consequence, critical failure cannot be pushed. Original consequences already incurred remain; no push for instantaneous irreversible events or opposed checks unless new contest. No essential clue gated by retry.

**Approved R02 clarification (2026-12-15):** Pushing a failed check never grants an additional combat action, bypasses the restrictions on opposed checks, or provides a free extended-task interval; all existing action, time, resource, and consequence requirements remain in effect.
Extended tasks are governed by [Universal Progress Tracking](Universal%20Progress%20Tracking.md) (CF-052, consolidating R02). Retained from R02: the GM defines goal, prerequisites, lead skill, work interval, size, deadline and consequences before work; each interval consumes actual time and resources; the task finishes at its size with no overflow benefit; stop and resume retains progress unless deterioration is justified; no additional roll for the same work interval; routine work grants +1 per interval without a roll. Critical failure no longer removes progress automatically; its declared consequence and complication apply (R01) and progress is lost only where causally justified. Project-specific time, material and quality tables are governed by [Crafting](Crafting.md) and [Construction](Construction.md). Combined skills: select lead skill when one dominates; distinct sequential prerequisites use separate checks only when each has meaningful stakes; contributors to a single check use assistance (above), and contributors to an extended task use the assisted and parallel methods of Universal Progress Tracking; if inseparable equally essential competencies use lower effective target, one roll. Never average to bypass prerequisites.
### R03 Difficulty and modifier handling
Add -30 severe between -20 difficult and -40 extreme. Full ladder +30 very easy,+20 easy,+10 favorable,0 standard,-10 challenging,-20 difficult,-30 severe,-40 extreme. Choose one difficulty for inherent task, add distinct situational modifiers (including applicable specialization, assistance, adaptation, attribute adjustment); do not double count. For the task-justified alternative governing attribute and highest-relevant competency, see [F09](Skills.md#framework) and [CCDD-20](Competencies.md#universal-competency-modifier-ccdd-20) (CF-308). Clamp final target 1–99 only after sum. No universal extra modifier cap beyond specific limits and final clamp. The Quick Start, Casual and Standard cap (also the Custom default) on combined injury, stress and condition penalties is one such limit ([Combat](Combat.md), conditions; summarized under Stacked penalties below). Routine/impossible determined first.
### R04 Circumstance D20
Optional, GM declares before D100 only when an independent uncertainty matters (e.g. time, external interruption, collateral resource cost), not routine checks or every attack. Roll together if convenient or immediately after D100, independent dice. 1–3 major complication 15%; 4–7 minor 20%; 8–17 neutral 50%; 18–20 opportunity 15%. Declare plausible consequence categories before rolling; respect primary result, no arbitrary injury or automatic reversal. On failure opportunity may offer new information or alternative path, not retroactive success. If no plausible independent outcome, omit die. Example successful repair with minor complication consumes extra spare part if available; repair still succeeds. GM may omit throughout campaign. 

### GM chance roll

In every campaign profile, use this only for an uncertain circumstance governed entirely by probability when no ability check or existing procedure applies. Resolve certain or impossible outcomes directly. If skill or raw capacity matters, use the normal character check. Keep named procedures, including the optional R04 consequence die, in their own scope. Never resolve the same uncertainty twice.

The GM states the event and fixes its probability **before** rolling one D20. The event occurs on a result **less than or equal to the target**. Intermediate integer targets are allowed. Each face is five percentage points. A natural 1 or 20 has no automatic critical effect.

| Likelihood | Target | Probability |
|---|---:|---:|
| Very unlikely | 2 | 10% |
| Unlikely | 5 | 25% |
| Even chance | 10 | 50% |
| Likely | 15 | 75% |
| Very likely | 18 | 90% |

For example, nobody has established whether a former neighbor is at the market today. With no schedule or other procedure, the GM sets the chance at 35% (7). A 7 means present and an 8 means absent. Whether the neighbor will help is a separate question governed by the usual social rules.

No attribute, skill, competency, Resolve or other modifier applies. The roll describes a circumstance. It gives no character a Luck attribute, spendable Luck or reward currency. The optional Resolve rules remain separate.

### R05 Psychological pressure
Remove separate D20 pressure die proposal. Use existing D100 attribute/skill resolution and dedicated stress/resilience records; no new universal die. Stress accumulation, thresholds, recovery and trauma are governed by [Psychology](Psychology.md).
### R06 Probability reference
For effective target T in 1–99, critical success 1%; exceptional max(0,floor(T/5)-1)%; strong max(0,floor(T/2)-max(1,floor(T/5)))%; standard T-max(1,floor(T/2))%; ordinary failure 99-T%; critical failure 1%. Highest category takes precedence. Success total T%. Example T=1: only critical success; T=99: 99% success, 1% critical failure. 
| T | Critical success | Exceptional | Strong | Standard | Failure | Critical failure |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 0 | 98 | 1 |
| 10 | 1 | 1 | 3 | 5 | 89 | 1 |
| 20 | 1 | 3 | 6 | 10 | 79 | 1 |
| 30 | 1 | 5 | 9 | 15 | 69 | 1 |
| 40 | 1 | 7 | 12 | 20 | 59 | 1 |
| 50 | 1 | 9 | 15 | 25 | 49 | 1 |
| 60 | 1 | 11 | 18 | 30 | 39 | 1 |
| 70 | 1 | 13 | 21 | 35 | 29 | 1 |
| 80 | 1 | 15 | 24 | 40 | 19 | 1 |
| 90 | 1 | 17 | 27 | 45 | 9 | 1 |
| 99 | 1 | 18 | 30 | 50 | 0 | 1 |
Difficulty example base60 targets 90/80/70/60/50/40/30/20 across ladder; each target is total success percentage. Opposed probabilities below enumerate all 10,000 independent D100 pairs, category then signed margin, tie status quo; both fail means neither achieves intended action. Relative-only contest may compare failed rolls separately, not counted as success here.
| A target | B target | A wins % | B wins % | Successful tie % | Both fail % |
|---:|---:|---:|---:|---:|---:|
| 30 | 30 | 25.35 | 25.35 | 0.30 | 49.00 |
| 30 | 60 | 18.74 | 53.11 | 0.15 | 28.00 |
| 50 | 50 | 37.25 | 37.25 | 0.50 | 25.00 |
| 60 | 40 | 50.32 | 25.46 | 0.22 | 24.00 |
| 75 | 75 | 46.50 | 46.50 | 0.75 | 6.25 |
| 90 | 50 | 72.63 | 22.12 | 0.25 | 5.00 |

D20 independent outcome probabilities above; joint probability multiply, e.g. target60 success and major complication 0.60×0.15=9%. Probability enumeration is mathematical verification, not playtest. Test boundaries 1/99, overlapping modifiers, retries, helper limits, both-fail contests and project interruption.

## N-011 — Condition Rating retirement (approved 2026-12-06)

There is no standalone Condition Rating mechanic or character-sheet field. The existing rules own the relevant functions: [Injuries and Recovery](Injuries%20and%20Recovery.md) governs injury, deterioration, stabilization, treatment, recovery and incapacitation; [Psychology](Psychology.md) governs stress and resilience; [Travel and Environment](Travel%20and%20Environment.md) governs environmental exposure; [Survival](Survival.md) and [Disease](Disease.md) govern deprivation and illness. Era-specific access to care and resources follows the applicable owning rules. Do not introduce a replacement universal condition score. R05 removes the separate psychological pressure die; R04 remains an independently optional circumstance die. Other authorized dice procedures retain their own status.

Source: [N-011 functional coverage decision](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Development/Audits/CONDITION-FUNCTIONAL-COVERAGE-2026-12-06.md).


---

# GM-01 — Difficulty and Checks Quick Reference
**Status:** Canonical-source-derived printable GM aid; no new mechanics. Use alongside the complete rules.

## Before the roll
For an ungoverned circumstance independent of ability, see [GM chance roll](#gm-chance-roll). The steps below cover character checks.

1. Is the attempt feasible? If impossible, explain the barrier; if routine and uncontested, resolve without rolling.
2. Establish intent, stakes, time and consequences. Choose a **skill** if learned technique matters; otherwise a **full effective attribute** for raw capacity (R01).
3. Select one inherent difficulty, then distinct situational modifiers and eligible assistance. Apply each source once; clamp final D100 target to **1–99** after summing.
4. Roll D100. Natural **01** is critical success; **100** is critical failure. A successful opposed action must strictly win the opposition (category, then signed margin); a tie preserves status quo.

   **Signed margin (owner-confirmed 2026-12-25).** Within the same outcome category, an opposed side's signed margin is M = T − r: its final target T minus its natural D100 roll r. Compare outcome degree first, then signed margin; the larger signed margin wins and equal margins are a tie. The strict-win requirement, the tie procedure and the failure handling are unchanged: a side that fails does not win. This is the existing definition, confirmed by the owner (final owner decisions 2026-12-25, CF-307); it reproduces every figure of the opposed-probability table in R06 (checked by complete enumeration of the 10,000 roll pairs for all six rows) and is the definition used by Crafting (success margin M = T − r) and the NPC group-conflict text. It changes no outcome category, target calculation, opposed-check behavior or probability table.

## Table communication and reading results
*Guidance and clarification added 2026-12-15 by owner decision D-10-1. It has no mechanical effect and changes no dice, probability, threshold, penalty, reward, advancement or existing outcome definition.*

**Before the roll.** Ask for the intended outcome and approach. Say what is at stake and any risk the character could perceive. The player may then commit, change the approach, or use a lever the rules already give: help, preparation, more time, a retry that carries a declared cost, or a push. Risks the character could not reasonably perceive may remain hidden. Consequences should follow logically from the established circumstances and applicable rules rather than being introduced arbitrarily after the roll.

**Reading a success.** Failure: the intent is not achieved and a declared consequence applies. Standard: the intent is achieved as stated. Strong: achieved with a small extra benefit in time, quality, subtlety or information. Exceptional: a notable extra benefit. Critical success: an outstanding result. Critical failure: the declared consequence plus a complication. These are fictional benefits. They add no numeric bonus, progress or harm beyond what an owning rule already gives. Where appropriate, these degrees guide the fictional interpretation of the result. Specific subsystem rules take precedence, and additional benefits must not duplicate effects already awarded by those rules.

**Choosing the scale.** No roll for routine or impossible actions. One check (R01) for a single uncertain act. Assisted (R02) when helpers contribute. Extended (Universal Progress Tracking) for sustained work. Opposed checks for contests. Group procedures (F12C) for many participants. Organization and world procedures (F23, F24) for institutions and regions.

## Difficulty ladder (R03)
| Task difficulty | Target modifier |
|---|---:|
| Very easy | +30 |
| Easy | +20 |
| Favorable | +10 |
| Standard | 0 |
| Challenging | −10 |
| Difficult | −20 |
| Severe | −30 |
| Extreme | −40 |

**Example:** base skill 60 gives targets **90 / 80 / 70 / 60 / 50 / 40 / 30 / 20** across the ladder, before other distinct modifiers.

## Stacked penalties: order and cap (Quick Start, Casual and Standard)
Advanced and Simulation keep cumulative penalties with no −30 cap (step 2 is skipped; the raw −40 infeasibility test still applies). Custom uses the steps below, cap included, unless the campaign records "no penalty cap", in which case it follows Advanced (U21-D07).
1. **Feasible?** Judge on the raw penalties first: raw sum below −40, or impossible in the fiction, means no roll.
2. **Cap:** injury (highest once) + stress band (highest once) + conditions, combined no worse than **−30**.
3. **Difficulty** (R03 ladder) is applied separately, outside the cap.
4. Add bonuses, clamp 1–99, roll. Example: skill 60 + III (+10), injury −20, pressured −10, condition −10 (raw −40, capped −30), Challenging −10: target 30. Raw −60 is infeasible, not a capped roll.

## Competency bonus (existing approved values)
| Competency level | Untrained | I | II | III | IV | V |
|---|---:|---:|---:|---:|---:|---:|
| Bonus to the D100 target | +0 | +0 | +5 | +10 | +15 | +20 |

Apply only the **highest** applicable competency bonus once per check; never sum overlapping competencies or earlier level totals (historical source: DESIGN-NOTES; B(L)=5×max(0,L−1)). Example: skill 60, Difficult (−20), competency IV (+15) gives a target of 55.

## D100 outcome bands (R06)
For final target **T**, after clamp: 01 critical success; rolls **02 through floor(T/5)** exceptional; rolls **floor(T/5)+1 through floor(T/2)** strong; remaining rolls through **T** standard; rolls above T through **99** failure; 100 critical failure. Empty ranges do not apply. A higher degree always takes precedence.

| Final target | Critical | Exceptional | Strong | Standard | Failure | Critical failure |
|---:|---:|---:|---:|---:|---:|---:|
| 10 | 1% | 1% | 3% | 5% | 89% | 1% |
| 30 | 1% | 5% | 9% | 15% | 69% | 1% |
| 50 | 1% | 9% | 15% | 25% | 49% | 1% |
| 70 | 1% | 13% | 21% | 35% | 29% | 1% |
| 90 | 1% | 17% | 27% | 45% | 9% | 1% |

## Assistance and retry (R02)
| Situation | Canonical handling |
|---|---|
| One eligible helper | +5 to lead's target |
| Two eligible helpers | +10 total; **maximum two** |
| Helper cannot contribute | No bonus |
| Repeating unchanged failed attempt | Not allowed |
| Retry with changed circumstances or meaningful cost | May be attempted |
| Optional push after noncritical failure | Once if plausible; announce additional risk; second failure incurs declared consequence |
| Critical failure, irreversible action, unchanged opposed contest | No ordinary push |

## Extended tasks (consolidated)
Superseded by [Universal Progress Tracking](Universal%20Progress%20Tracking.md) (CF-052). Standard sizes 4, 6, 8 and 12; failure 0, standard and strong success +1, exceptional and critical success +2, assured routine work +1 without a roll. The original R02 tables are archived intact in [Resolution R02 Extended-Task Progress](../Archive/Superseded%20Material/Resolution%20R02%20Extended-Task%20Progress.md).

## Optional independent circumstance D20 (R04)
Use only when a **separate** uncertain consequence matters and its categories are declared before rolling; it never overrides the D100 result.

| D20 | Independent outcome |
|---|---|
| 1–3 | Major complication |
| 4–7 | Minor complication |
| 8–17 | Neutral |
| 18–20 | Opportunity |

R05: Psychological pressure uses existing D100/stress rules, **not** a separate pressure die.

## Source-checked worked examples
1. **Raw strength:** STR 65, challenging −10 → target **55**; D100 22 is **strong** (floor(55/2)=27).
2. **Two helpers:** skill 55, two eligible helpers +10, difficult −20 → target **45**.
3. **Difficulty only:** skill 60, severe −30 → target **30**; roll 26 is **standard** (strong threshold 15).
4. **Extended task:** moderate size 6; results standard (+1), strong (+1), failure (0), exceptional (+2), standard (+1), strong (+1) → **6** progress in six intervals; no further completion check.
5. **Target clamp:** raw attribute 95, very easy +30 → target **99**, not 125; natural 100 still critical failure.
6. **Independent consequence:** repair check succeeds, optional D20 result 5 gives minor complication such as extra spare part consumed; **repair remains successful**.

**Investigation caution (F15):** obvious essential evidence is not withheld by a failed roll. Roll for uncertain interpretation, reliability, timing or additional detail, not whether the plot can proceed.

## Required dice

Recovered from [DESIGN-NOTES](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Development/DESIGN-NOTES.md) (commit `c7802a9`, blob `e6530996cc1ce96d8a65fa3802650baa477e73e5`), §7.2a (owner approved 2026-11-26). **D100 and D20 are the only universally required dice**, in every campaign profile and every play mode. Elected modules may require additional approved dice; [Resource Depletion and Availability](Resource%20Depletion%20and%20Availability.md) uses D4 to D12. D100 resolves checks and attacks. D20 resolves harm, table picks or optional independent circumstances, never an automatic second check. No rule may require another die type without explicit owner approval. Earlier D4, D6, D8 and D10 harm dice are superseded.


## R01 — Sensory access and obscured information (OD-32)

**Owner-approved working clarification; F36 required.** Before resolving a perception-dependent task, establish which senses or fictional aids actually carry the relevant information and whether they are available, impaired or absent. Obvious information available to the character is given without a check. If there is no usable channel, the task is infeasible as stated; a different feasible approach may be declared. If partially available and uncertainty matters, use one ordinary R03 difficulty and distinct applicable modifiers; do not count the same obscuration again as another penalty. Raw PER is for immediate noticing, Search or other learned skill is for deliberate technique (OD-27). Active concealment uses F11/F15 ordinary opposed checks when applicable. F12B Blinded/Deafened, F12 attack range/cover and F19 travel speed retain their own effects; no new penalty, automatic blindness, passive perception target or special-sense catalogue. Example: a character cannot read an unlit sign with no available visual information; they can instead ask a companion who has a usable light source, or use another feasible communication method. No extra roll for obtaining an obvious answer.
