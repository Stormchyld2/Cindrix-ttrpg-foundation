# Rules Reference A-14: Psychology (Stress, Resilience, Pressure and Recovery)

```
Aid: Rules Reference A-14 Psychology | Kind: reference sheet
Audience: Shared
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-022 Psychology (U10, F14, F14B) — see each entry
Modules required: none for stress, bands and recovery (core). Section 6 (dependence and recovery) is an optional module, off in every preset unless elected at Session Zero. Supernatural fear, corruption, possession and psychic affliction require approved module profiles.
Status classes shown: Approved | Provisional
This aid is derived. It is not rules authority.
```

Full rules: [Psychology](../../../Rules%20and%20Mechanics/Psychology.md). Fictional game mechanics, not clinical guidance or diagnosis. Playtest (F36) pending for pacing and recovery values [PROVISIONAL calibration]. The rule is the authority.

## 1. The three independent components
**Source:** [CAN-022#1-universal-psychological-system](../../../Rules%20and%20Mechanics/Psychology.md#1-universal-psychological-system); [CAN-022#pressure-and-resilience](../../../Rules%20and%20Mechanics/Psychology.md#pressure-and-resilience).
| Component | Function |
|---|---|
| Health | Physical injury and survival |
| Stamina | Physical exertion and fatigue |
| Stress | Psychological pressure |

- **Stress** is an integer **0 to 100**, starting at 0 unless agreed character history provides otherwise. There is **no mandatory separate sanity pool**. Health and stamina are separate pools.
- **Resilience** P = floor((effective WIL + effective CON) / 2). It is a reference threshold, not a spendable pool.

## 2. Pressure events (one Willpower check)
**Source:** [CAN-022#3-pressure-and-fear-resolution](../../../Rules%20and%20Mechanics/Psychology.md#3-pressure-and-fear-resolution); [CAN-022#2-meaningful-pressure-event-one-wil-check](../../../Rules%20and%20Mechanics/Psychology.md#2-meaningful-pressure-event-one-wil-check).
- **Trigger:** only a meaningful, distinct, consequential pressure event. No roll for ordinary tension, routine inconvenience or repeated unchanged exposure. The GM declares stakes and intensity **before** the check.
- **Inputs:** intensity Low 5, Moderate 10, High 20 (stress value). **Procedure:** one D100 Willpower check using the ordinary resolution rules ([A-02](A-02-Resolution.md)): possible target clamped 1–99; natural 01 is a critical success, 100 a critical failure. No extra pressure die.

| Check outcome | Low (5) | Moderate (10) | High (20) |
|---|---|---|---|
| Critical, exceptional or strong success | 0 | 0 | 0 |
| Standard success | 2 | 5 | 10 |
| Failure | 5 | 10 | 20 |
| Critical failure | 10 | 15 | 25 |

Rule form: standard success adds floor(intensity/2); failure adds intensity; critical failure adds intensity + 5. Clamp stress to 0–100.
- **Balance reference (analytic, not human-tested):** at a Willpower target of 50 the expected stress increments are 3.05, 6.3 and 12.55 for intensities 5, 10 and 20.

## 3. Stress bands and penalties
**Source:** [CAN-022#4-universal-stress-bands](../../../Rules%20and%20Mechanics/Psychology.md#4-universal-stress-bands); [CAN-022#bands-and-functional-effects](../../../Rules%20and%20Mechanics/Psychology.md#bands-and-functional-effects); [CAN-022#3-apply-the-current-band](../../../Rules%20and%20Mechanics/Psychology.md#3-apply-the-current-band).
| Band | Begins at (minimum 1) | Relevant-task penalty |
|---|---|---|
| Composed | below Strained | None |
| Strained | max(1, ceil(P/2)) | −5 |
| Pressured | max(1, P) | −10 |
| Overwhelmed | max(1, min(100, P + 25)) | −20 |

- **Example P = 50:** Composed 0–24; Strained 25–49; Pressured 50–74; Overwhelmed 75–100. Compute thresholds once; recalculate only if P changes (re-evaluate bands after resilience changes without changing stress).
- **Highest applicable band only**, including coincident thresholds. The penalty applies only to materially affected tasks and never duplicates another Willpower impairment.
- **Penalty cap:** in Quick Start, Casual and Standard, stress-band, injury and condition penalties are cumulative up to a combined **−30** cap (see [A-02](A-02-Resolution.md)); Advanced and Simulation have no cap; Custom uses the cap unless the campaign records otherwise. Stress, resilience, bands and recovery use the same numbers in every preset.
- **Agency:** the player chooses the response (pause, seek support, withdraw, continue with the penalty). Being Overwhelmed does not force fleeing, attacking or abandoning companions; no compulsory violence, diagnosis or arbitrary loss of agency.

## 4. Recovery
**Source:** [CAN-022#5-stress-recovery](../../../Rules%20and%20Mechanics/Psychology.md#5-stress-recovery); [CAN-022#recovery-and-support](../../../Rules%20and%20Mechanics/Psychology.md#recovery-and-support); [CAN-022#5-recovery-table](../../../Rules%20and%20Mechanics/Psychology.md#5-recovery-table).
| Safe situation | Stress reduction |
|---|---|
| One eligible quiet hour | −5 |
| Adequate eight-hour sleep | −20, **instead of** hourly recovery for those same hours |
| Successful consensual supportive interaction (appropriate skill) | Additional −5, once per day |
| Ongoing acute threat | No recovery |

- Choose one route per interval; never stack. Clamp at 0. No repeated farming of support. Failed support does not increase stress. Rest that qualifies applies the normal amount (illness may stop rest from qualifying; no illness-specific rate). A being with an equivalent eight-hour recovery period uses the sleep amount for that period and not also the hourly amounts; quiet hours remain available to every being.
- Eight quiet hours give 40; adequate sleep gives 20 for the same hours (the existing relationship; choose one route).
- Health and stamina recovery stay separate; one rest may update separate pools but never repeats the same stress award. Setting-specific recovery methods (meditation, sanctuary, support, technology) add mechanical benefit only if explicitly defined.

## 5. Persistent conditions and safety
**Source:** [CAN-022#8-persistent-psychological-conditions](../../../Rules%20and%20Mechanics/Psychology.md#8-persistent-psychological-conditions); [CAN-022#persistent-conditions-and-safety](../../../Rules%20and%20Mechanics/Psychology.md#persistent-conditions-and-safety); [CAN-022#4-major-psychological-event-optional-lasting-consequence](../../../Rules%20and%20Mechanics/Psychology.md#4-major-psychological-event-optional-lasting-consequence). Advanced and Simulation.
- A singular severe event or sustained Overwhelmed state may justify a **player- and GM-agreed** persistent condition in addition to the stress score. It is not automatic at a number and needs no second roll.
- Record: event; specific trigger; one concrete effect (not a second blanket penalty); the player's response; support and an in-world review date. Conditions change or clear through agreed reassessment; there is no clinical timetable and no automatic mental illness. Do not stack a second version of an existing stress penalty.
- **Safety:** respect table boundaries; distressing content may be omitted or abstracted; the player controls the character's personality; anomalies do not automatically impose sanity loss. Simulation adds longitudinal tracking, not compulsory extra rolls.
- **Ordinary vs supernatural:** ordinary fear is Psychology; intimidation is Social Interaction ([A-12](A-12-Social-Interaction.md)); mind control, corruption, possession and magical terror belong to their own modules and must not duplicate penalties automatically.

## 6. Optional: dependence and recovery (off by default)
**Source:** [CAN-022#f14b--fictional-dependence-and-recovery-od-30](../../../Rules%20and%20Mechanics/Psychology.md#f14b--fictional-dependence-and-recovery-od-30) [PROVISIONAL; F36 pending]. Modules required: this optional module, elected at Session Zero (disabled in every preset including Simulation). Fictional conditions only; no real substances, dosages or treatment; no mechanic makes consumption desirable or forces player decisions; a player may opt out or abstract it at any time.
- **Record per condition:** intensity D 0–3 (D0 none, D1 mild, D2 persistent, D3 severe), recovery progress R 0–3, trigger, agreed support, next review, event IDs, consent. Default D0/R0.
- **Exposure review:** at most one per meaningful distinct in-game day with recurring exposure and consent. If uncertain, one raw Willpower check at standard difficulty (or one declared difficulty for significant strain; no stacking). Strong or better and standard success: D unchanged. Failure: D +1. Critical failure: D +1 and an agreed fictional complication. Cap 3. No extra harm roll.
- **Trigger effect:** on a distinct agreed trigger, one pressure event ([§2](#2-pressure-events-one-willpower-check)) at intensity 5, 10 or 20 for D1, D2, D3. No separate dependence penalty; only stress bands impair.
- **Recovery:** one planned review interval chosen once (default one game week, seven mechanical days) with feasible agreed support and no unresolved exposure; one Medicine or suitable support check (with assistance), or routine progress if certain. Standard or better (including exceptional or critical): R +1. Failure: R unchanged. Critical failure: a declared fictional setback, no automatic harm. At R3: D −1 and R reset to 0. A distinct exposure that actually raises D resets R to 0; no automatic relapse. Example: D2/R2 with a successful eligible review becomes D1/R0.
