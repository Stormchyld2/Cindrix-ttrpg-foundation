# Rules Reference A-02: Resolution

```
Aid: Rules Reference A-02 Resolution | Kind: reference sheet
Audience: Shared
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-023 Resolution (U03, R01 to R06, CF-045, CF-052, N-011, OD-32) — see each entry
Modules required: none (core). Optional: R04 circumstance die (GM may omit throughout a campaign)
Status classes shown: Approved | Provisional
This aid is derived. It is not rules authority.
```

Full rules: [Resolution](../../../Rules%20and%20Mechanics/Resolution.md). Where this sheet and the rule differ, the rule governs. R01 to R06 are delegated working rules **subject to playtest** (the section's own status line); playtesting is outstanding.

## 1. Dice
**Source:** [CAN-023#1-universal-dice-system](../../../Rules%20and%20Mechanics/Resolution.md#1-universal-dice-system) (U03-01); [CAN-023#required-dice](../../../Rules%20and%20Mechanics/Resolution.md#required-dice).
| Dice | Function |
|---|---|
| D100 | Attribute checks, skill checks, attacks and opposed checks |
| D20 | Harm, initiative, chance rolls, random tables and optional independent circumstances |

D100 and D20 are the only universally required dice. Elected modules may require additional approved dice (for example Resource Depletion and Availability uses D4 to D12). No rule may require another die type without explicit owner approval. Earlier D4, D6, D8 and D10 harm dice are superseded.

## 2. The check (resolution procedure)
**Source:** [CAN-023#resolution-procedure](../../../Rules%20and%20Mechanics/Resolution.md#resolution-procedure); [CAN-023#before-the-roll](../../../Rules%20and%20Mechanics/Resolution.md#before-the-roll); R01 [CAN-023#r01-direct-attribute-checks](../../../Rules%20and%20Mechanics/Resolution.md#r01-direct-attribute-checks).
1. **Feasibility.** Establish intent, stakes, time, consequences and the governing attribute or skill. A routine, uncontested feasible task succeeds without a roll. An impossible task cannot succeed by rolling (the GM explains the barrier).
2. **Choose the stat.** Use a **skill** when learned technique materially determines the outcome. Use the **full effective attribute** for uncertain raw capacity (STR lifting within plausible limits, CON resisting physical strain, WIL maintaining composure, PER noticing an immediate stimulus, DEX reflex, INT reasoning, PRE raw social presence). No substitution merely to obtain a higher target. The GM determines applicability and stakes before the roll.
3. **Target.** Effective attribute or underlying skill, plus the applicable competency bonus, plus one inherent difficulty and distinct situational modifiers. Clamp the final D100 target to **1 to 99** after summing.
4. **Roll D100** and classify (below).

**Effective attribute (R01).** Read Base plus signed Modifier once ([Attributes](../../../Rules%20and%20Mechanics/Attributes.md)). Example: Base 65 with +3 gives 68. A challenging −10 check then targets 58. The signed temporary adjustment is already in 68. A situational −10 on a skill check changes that target only, unless its rule explicitly alters an attribute. Never write it into Base. Example: STR 65, challenging −10: target 55; roll 22 is strong.

Deception is normally opposed by the appropriate learned skill or PER for immediate observation; it never automatically reveals truth.

## 3. Degrees of success
**Source:** [CAN-023#2-degrees-of-success](../../../Rules%20and%20Mechanics/Resolution.md#2-degrees-of-success); R06 [CAN-023#r06-probability-reference](../../../Rules%20and%20Mechanics/Resolution.md#r06-probability-reference). Higher degrees take precedence.
| D100 result (final target T) | Outcome |
|---|---|
| Natural 01 | Critical success |
| 02 through floor(T/5) | Exceptional success (within the lowest 20% of the target) |
| floor(T/5)+1 through floor(T/2) | Strong success (within the lowest 50%) |
| remaining rolls through T | Standard success |
| Above T through 99 | Failure |
| Natural 100 | Critical failure |
Empty ranges do not apply. At T = 99, 99% total success and 1% critical failure; at T = 1 only a critical success succeeds.

**Exact outcome lookup (CF-316; derived from R06, not a new rule).** Find the final clamped target. Read the highest applicable cutoff; — means no rolls in that band. Natural 01 and 100 always retain their critical results. If no success cutoff applies, the roll fails. [Optional printable desk lookup](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/pdf/core-01a-d100-resolution-lookup.pdf).

| Target | Exc. ≤ | Strong ≤ | Std ≤ | Target | Exc. ≤ | Strong ≤ | Std ≤ | Target | Exc. ≤ | Strong ≤ | Std ≤ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | — | — | — | 34 | 6 | 17 | 34 | 67 | 13 | 33 | 67 |
| 2 | — | — | 2 | 35 | 7 | 17 | 35 | 68 | 13 | 34 | 68 |
| 3 | — | — | 3 | 36 | 7 | 18 | 36 | 69 | 13 | 34 | 69 |
| 4 | — | 2 | 4 | 37 | 7 | 18 | 37 | 70 | 14 | 35 | 70 |
| 5 | — | 2 | 5 | 38 | 7 | 19 | 38 | 71 | 14 | 35 | 71 |
| 6 | — | 3 | 6 | 39 | 7 | 19 | 39 | 72 | 14 | 36 | 72 |
| 7 | — | 3 | 7 | 40 | 8 | 20 | 40 | 73 | 14 | 36 | 73 |
| 8 | — | 4 | 8 | 41 | 8 | 20 | 41 | 74 | 14 | 37 | 74 |
| 9 | — | 4 | 9 | 42 | 8 | 21 | 42 | 75 | 15 | 37 | 75 |
| 10 | 2 | 5 | 10 | 43 | 8 | 21 | 43 | 76 | 15 | 38 | 76 |
| 11 | 2 | 5 | 11 | 44 | 8 | 22 | 44 | 77 | 15 | 38 | 77 |
| 12 | 2 | 6 | 12 | 45 | 9 | 22 | 45 | 78 | 15 | 39 | 78 |
| 13 | 2 | 6 | 13 | 46 | 9 | 23 | 46 | 79 | 15 | 39 | 79 |
| 14 | 2 | 7 | 14 | 47 | 9 | 23 | 47 | 80 | 16 | 40 | 80 |
| 15 | 3 | 7 | 15 | 48 | 9 | 24 | 48 | 81 | 16 | 40 | 81 |
| 16 | 3 | 8 | 16 | 49 | 9 | 24 | 49 | 82 | 16 | 41 | 82 |
| 17 | 3 | 8 | 17 | 50 | 10 | 25 | 50 | 83 | 16 | 41 | 83 |
| 18 | 3 | 9 | 18 | 51 | 10 | 25 | 51 | 84 | 16 | 42 | 84 |
| 19 | 3 | 9 | 19 | 52 | 10 | 26 | 52 | 85 | 17 | 42 | 85 |
| 20 | 4 | 10 | 20 | 53 | 10 | 26 | 53 | 86 | 17 | 43 | 86 |
| 21 | 4 | 10 | 21 | 54 | 10 | 27 | 54 | 87 | 17 | 43 | 87 |
| 22 | 4 | 11 | 22 | 55 | 11 | 27 | 55 | 88 | 17 | 44 | 88 |
| 23 | 4 | 11 | 23 | 56 | 11 | 28 | 56 | 89 | 17 | 44 | 89 |
| 24 | 4 | 12 | 24 | 57 | 11 | 28 | 57 | 90 | 18 | 45 | 90 |
| 25 | 5 | 12 | 25 | 58 | 11 | 29 | 58 | 91 | 18 | 45 | 91 |
| 26 | 5 | 13 | 26 | 59 | 11 | 29 | 59 | 92 | 18 | 46 | 92 |
| 27 | 5 | 13 | 27 | 60 | 12 | 30 | 60 | 93 | 18 | 46 | 93 |
| 28 | 5 | 14 | 28 | 61 | 12 | 30 | 61 | 94 | 18 | 47 | 94 |
| 29 | 5 | 14 | 29 | 62 | 12 | 31 | 62 | 95 | 19 | 47 | 95 |
| 30 | 6 | 15 | 30 | 63 | 12 | 31 | 63 | 96 | 19 | 48 | 96 |
| 31 | 6 | 15 | 31 | 64 | 12 | 32 | 64 | 97 | 19 | 48 | 97 |
| 32 | 6 | 16 | 32 | 65 | 13 | 32 | 65 | 98 | 19 | 49 | 98 |
| 33 | 6 | 16 | 33 | 66 | 13 | 33 | 66 | 99 | 19 | 49 | 99 |

**Probability reference (percent), R06.**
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
Total success is T%. The source states the probability enumeration is mathematical verification, not playtest.

**Opposed contests (R06 enumeration of all 10,000 independent D100 pairs; category then signed margin; a tie keeps the status quo; "both fail" means neither achieves the intended action).** Difficulty example: base 60 gives targets 90/80/70/60/50/40/30/20 across the ladder, each target being the total success percentage.
| A target | B target | A wins % | B wins % | Successful tie % | Both fail % |
|---:|---:|---:|---:|---:|---:|
| 30 | 30 | 25.35 | 25.35 | 0.30 | 49.00 |
| 30 | 60 | 18.74 | 53.11 | 0.15 | 28.00 |
| 50 | 50 | 37.25 | 37.25 | 0.50 | 25.00 |
| 60 | 40 | 50.32 | 25.46 | 0.22 | 24.00 |
| 75 | 75 | 46.50 | 46.50 | 0.75 | 6.25 |
| 90 | 50 | 72.63 | 22.12 | 0.25 | 5.00 |

**Reading results** ([CAN-023#table-communication-and-reading-results](../../../Rules%20and%20Mechanics/Resolution.md#table-communication-and-reading-results), guidance only, no mechanical effect): *Failure*: intent not achieved and a declared consequence applies. *Standard*: intent achieved as stated. *Strong*: achieved with a small extra benefit in time, quality, subtlety or information. *Exceptional*: a notable extra benefit. *Critical success*: an outstanding result. *Critical failure*: the declared consequence plus a complication. These are fictional benefits; they add no numeric bonus, progress or harm beyond what an owning rule gives. Specific subsystem rules take precedence and benefits must not duplicate effects already awarded. Before the roll, the GM asks for intended outcome and approach and states stakes and any risk the character could perceive; the player may commit, change approach, or use help, preparation, more time, a retry with declared cost, or a push. Risks the character could not reasonably perceive may remain hidden.

## 4. Difficulty ladder (R03)
**Source:** [CAN-023#3-universal-difficulty-ladder](../../../Rules%20and%20Mechanics/Resolution.md#3-universal-difficulty-ladder); [CAN-023#r03-difficulty-and-modifier-handling](../../../Rules%20and%20Mechanics/Resolution.md#r03-difficulty-and-modifier-handling).
| Difficulty | Modifier |
|---|---:|
| Very easy | +30 |
| Easy | +20 |
| Favorable | +10 |
| Standard | 0 |
| Challenging | −10 |
| Difficult | −20 |
| Severe | −30 |
| Extreme | −40 |
Choose **one** difficulty for the inherent task; add **distinct** situational modifiers (including applicable specialization, assistance, adaptation, attribute adjustment); do not double count; apply each distinct modifier once. Clamp 1 to 99 only after the sum. There is no universal extra modifier cap beyond specific limits and the final clamp; the combined injury, stress and condition penalty cap below is one such limit. Routine and impossible actions are determined first. Example: base 60 gives targets 90 / 80 / 70 / 60 / 50 / 40 / 30 / 20 across the ladder. Example clamp: attribute 95 with very easy +30 gives 99, not 125; natural 100 is still a critical failure.

### Stacked penalties: order and cap
**Source:** [CAN-023#stacked-penalties-order-and-cap-quick-start-casual-and-standard](../../../Rules%20and%20Mechanics/Resolution.md#stacked-penalties-order-and-cap-quick-start-casual-and-standard) (U21-D07).
- **Quick Start, Casual and Standard** (and Custom by default): (1) **Feasible?** Judge on raw penalties first: a raw sum below −40, or impossible in the fiction, means no roll. (2) **Cap:** injury (highest once) + stress band (highest once) + conditions, combined no worse than **−30**. (3) **Difficulty** is applied separately, outside the cap. (4) Add bonuses, clamp 1 to 99, roll. Example: skill 60 + III (+10), injury −20, pressured −10, condition −10 (raw −40, capped −30), Challenging −10: target 30. Raw −60 is infeasible, not a capped roll.
- **Advanced and Simulation**: cumulative penalties with no −30 cap (step 2 skipped; the raw −40 infeasibility test still applies). **Custom** follows Advanced if the campaign records "no penalty cap" (U21-D07).

### Competency bonus
**Source:** [CAN-023#competency-bonus-existing-approved-values](../../../Rules%20and%20Mechanics/Resolution.md#competency-bonus-existing-approved-values); see [A-05 Competencies](A-05-Competencies.md).
| Competency level | Untrained | I | II | III | IV | V |
|---|---:|---:|---:|---:|---:|---:|
| Bonus to the D100 target | +0 | +0 | +5 | +10 | +15 | +20 |
Apply only the **highest** applicable competency bonus once per check; never sum overlapping competencies or earlier level totals. Example: skill 60, Difficult (−20), competency IV (+15): target 55.

## 5. Opposed checks, assistance, retries and pushes (R02)
**Source:** [CAN-023#r02-assistance-retries-and-extended-checks](../../../Rules%20and%20Mechanics/Resolution.md#r02-assistance-retries-and-extended-checks); [CAN-023#assistance-and-retry-r02](../../../Rules%20and%20Mechanics/Resolution.md#assistance-and-retry-r02).
- **Opposed checks.** Compare outcome degree first, then signed margin. A successful opposed action must strictly win; a tie preserves the status quo (the source retains the existing tie procedure). If both fail, neither achieves the intended action. **Signed margin** (M = T − r, owner-confirmed 2026-12-25, CF-307; changes no category, target or tie handling; [CAN-023#before-the-roll](../../../Rules%20and%20Mechanics/Resolution.md#before-the-roll)): within the same degree, a side's signed margin is its final target minus its natural D100 roll (T − r); the larger signed margin wins and equal margins are a tie; a side that fails does not win. Illustrative arithmetic (not a rule example): A target 60 rolls 25 and B target 50 rolls 20. Both are strong successes (A: 13 to 30; B: 11 to 25), so margins decide: A 60 − 25 = 35, B 50 − 20 = 30; A wins. If the degrees differed, the higher degree would win and margin would not be used.
- **Assistance.** One lead rolls. Up to **two** relevant helpers each grant **+5** if able to materially contribute: total **+10** maximum. No helper roll for routine contribution; if an independent risky task is needed, resolve it separately and do not also award the bonus for the same contribution. Helpers share applicable consequences. No assistance where space, knowledge or circumstances prevent it. Example: skill 55 plus two helpers and Difficult −20: target 45.
- **Retries.** Only after changed circumstances, new information, new resources, or meaningful additional time with a declared cost. No repeated identical rolls. No essential clue is gated by a retry.
- **Optional push.** Once per failed **noncritical** check, if plausible: declare the extra risk and cost **before** rolling again at the same target (or a changed target only if justified). A second failure incurs the declared consequence. A critical failure cannot be pushed. Original consequences already incurred remain. No push for instantaneous irreversible events or opposed checks unless a new contest.
- **Pushing never** grants an additional combat action, bypasses restrictions on opposed checks, or gives a free extended-task interval; all action, time, resource and consequence requirements stay (approved clarification 2026-12-15).
| Situation | Handling |
|---|---|
| One eligible helper | +5 |
| Two eligible helpers | +10 total; maximum two |
| Helper cannot contribute | No bonus |
| Repeating unchanged failed attempt | Not allowed |
| Retry with changed circumstances or meaningful cost | May be attempted |
| Optional push after noncritical failure | Once if plausible; announce additional risk; second failure incurs declared consequence |
| Critical failure, irreversible action, unchanged opposed contest | No ordinary push |

**Combined skills.** Select the lead skill when one dominates. Distinct sequential prerequisites use separate checks only when each has meaningful stakes. Contributors to a single check use assistance; contributors to an extended task use the assisted and parallel methods of [Universal Progress Tracking](A-10-Universal-Progress-Tracking.md). If inseparable, equally essential competencies: use the lower effective target, one roll. Never average to bypass prerequisites.

## 6. Extended tasks
**Source:** [CAN-023#5-extended-task-resolution](../../../Rules%20and%20Mechanics/Resolution.md#5-extended-task-resolution) (CF-052). Resolved by [Universal Progress Tracking](A-10-Universal-Progress-Tracking.md), the single authoritative extended-task framework: standard sizes **4** (minor), **6** (moderate), **8** (substantial), **12** (major). Progress: failure 0; standard or strong +1; exceptional or critical success +2; assured routine work +1 per completed work interval without a roll. A critical failure keeps its declared consequence and complication and removes no progress automatically; progress is lost only where causally justified (R02, CF-052). Retained from R02: the GM defines goal, prerequisites, lead skill, work interval, size, deadline and consequences before work; each interval consumes actual time and resources; the task finishes at its size with no overflow benefit; stop and resume retains progress unless deterioration is justified; no additional roll for the same work interval. Example: size 6, results standard, strong, failure, exceptional, standard, strong give 1+1+0+2+1+1 = 6.

## 7. Optional circumstance die (R04)  — GM may omit throughout the campaign
**Source:** [CAN-023#r04-circumstance-d20](../../../Rules%20and%20Mechanics/Resolution.md#r04-circumstance-d20); [CAN-023#optional-independent-circumstance-d20-r04](../../../Rules%20and%20Mechanics/Resolution.md#optional-independent-circumstance-d20-r04).
The GM declares it before the D100 only when an independent uncertainty matters (time, external interruption, collateral resource cost), not on routine checks or every attack. Roll with or just after the D100; the dice are independent. Declare plausible consequence categories before rolling; respect the primary result: no arbitrary injury or automatic reversal. On a failed check an opportunity may offer new information or an alternative path, never retroactive success. If no plausible independent outcome exists, omit the die.
| D20 | Independent outcome |
|---|---|
| 1 to 3 | Major complication (15%) |
| 4 to 7 | Minor complication (20%) |
| 8 to 17 | Neutral (50%) |
| 18 to 20 | Opportunity (15%) |
Joint probability multiplies (target 60 success and major complication: 0.60 x 0.15 = 9%). Example: a successful repair with a minor complication consumes an extra spare part if available; the repair still succeeds. R05: psychological pressure uses existing D100 attribute and skill resolution and the stress records of [Psychology](A-14-Psychology.md); there is no separate pressure die.

## 8. GM chance roll (every campaign profile)
**Source:** [CAN-023#gm-chance-roll](../../../Rules%20and%20Mechanics/Resolution.md#gm-chance-roll). For an uncertain circumstance governed entirely by probability when no ability check or existing procedure applies. Certain or impossible outcomes are resolved directly; if skill or raw capacity matters use the normal check; never resolve the same uncertainty twice. The GM states the event and fixes its probability **before** one D20. The event occurs on a result **less than or equal to** the target; intermediate integer targets are allowed; each face is 5 percentage points; a natural 1 or 20 has no automatic critical effect.
| Likelihood | Target | Probability |
|---|---:|---:|
| Very unlikely | 2 | 10% |
| Unlikely | 5 | 25% |
| Even chance | 10 | 50% |
| Likely | 15 | 75% |
| Very likely | 18 | 90% |
Example: a 35% chance is target 7; a 7 means present, an 8 means absent. No attribute, skill, competency, Resolve or other modifier applies. It gives no Luck attribute or reward currency.

## 9. Sensory access and obscured information (OD-32; F36 required)
**Source:** [CAN-023#r01--sensory-access-and-obscured-information-od-32](../../../Rules%20and%20Mechanics/Resolution.md#r01--sensory-access-and-obscured-information-od-32). **Owner-approved working clarification.** Before a perception-dependent task, establish which senses or fictional aids actually carry the information and whether they are available, impaired or absent. Obvious information available to the character is given with no check. With no usable channel the task is infeasible as stated (a different feasible approach may be declared). If partially available and uncertainty matters, use one ordinary R03 difficulty and distinct applicable modifiers; do not count the same obscuration again. Raw PER is for immediate noticing; Search or another learned skill for deliberate technique (OD-27). Active concealment uses F11/F15 ordinary opposed checks. Blinded/Deafened (F12B), attack range and cover (F12) and travel speed (F19) keep their own effects. No new penalty, automatic blindness, passive perception target or special-sense catalogue. No extra roll for an obvious answer.

## 10. Rounding convention (CF-045)
**Source:** [CAN-023#foundation-wide-rounding-convention-cf-045](../../../Rules%20and%20Mechanics/Resolution.md#foundation-wide-rounding-convention-cf-045). (1) Keep full intermediate precision; round only the final result, and only where a rule requires a rounded figure. (2) Round to the increment the rule specifies; an exact half rounds **upward**. (3) A subsystem's explicit rounding rule takes precedence. (4) Display rounding never changes the recorded time, resources, hours, funds or progress; record the exact figure.

## 11. Other standing provisions
- **No Condition Rating** (N-011, [CAN-023#n-011--condition-rating-retirement-approved-2026-12-06](../../../Rules%20and%20Mechanics/Resolution.md#n-011--condition-rating-retirement-approved-2026-12-06)): no standalone Condition Rating mechanic or sheet field. Injury, recovery and incapacitation: Injuries and Recovery; stress: Psychology; environmental exposure: Travel and Environment; deprivation and illness: Survival and Disease. Do not introduce a replacement universal condition score.
- **New modules** use this engine unless an explicit exception is approved (U03-10, which sits in the Mixed "universalization decisions" table; see the coverage file).
- **Investigation (F15):** obvious essential evidence is not withheld by a failed roll; roll for uncertain interpretation, reliability, timing or extra detail ([A-13 Investigation](A-13-Investigation.md)).

## 12. Worked examples (source-checked)
1. STR 65, challenging −10: target 55; D100 22 is strong (floor(55/2) = 27).
2. Skill 55, two helpers (+10), difficult −20: target 45.
3. Skill 60, severe −30: target 30; roll 26 is standard (strong threshold 15).
4. Raw attribute 95, very easy +30: target 99; natural 100 still critical failure.
