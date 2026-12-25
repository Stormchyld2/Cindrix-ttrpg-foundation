# Condition Reference

```
Aid: Condition Reference | Kind: reference sheet (US Letter portrait; digital render 3 pages; not a physical print test)
Audience: Player
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Ruleset revision (Character Creation 7.1.16): 2026-12-25 | Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-005#1-conditions (F12B 1); CAN-005#grappling-and-restraint-streamlined; CAN-014 Injuries and Recovery (F13); CAN-022 Psychology (F14, bands); CAN-057 Abilities and Talents sections 9.1 to 9.4
Modules required: none (core). Conditions that an optional module or ability creates are defined on that module's or ability's own record.
Status classes shown: Approved; [PROVISIONAL] where the owning rule marks it. Proposed and Superseded mechanics are not shown as active.
This aid is derived. It is not rules authority.
```

**Reading this sheet.** A **condition** is a short-lived state with a fixed effect, a cause and an end. Unmarked entries are Approved; combat numbers are playtest-outstanding (F36). A condition applies as an ordinary situational modifier to the D100 **target**.

## 1. Stacking and penalties (apply to every condition below)

- **The same condition never stacks with itself.** Distinct conditions stack on the target as ordinary modifiers.
- Injury penalties (highest one, once) and stress-band penalties (highest one, once) are **separate** from condition penalties and are not duplicated by them.
- **Feasibility first:** if the **raw** penalties (injury + stress + conditions) are worse than **−40**, the task is infeasible and no roll is made.
- **Quick Start, Casual, Standard** (and Custom unless "no penalty cap" is recorded): the combined injury, stress and condition penalty is **capped at −30**; task difficulty is applied separately outside the cap. **Advanced and Simulation:** no cap.
- Clamp the target to 1 to 99 only after everything is summed.
- A condition cannot be relabelled as a temporary attribute modifier to avoid the cap.
- Source: [Combat F12B 1](../../../Rules%20and%20Mechanics/Combat.md#1-conditions); [Abilities and Talents 9.2](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md#92-existing-limits-come-first-clarification-3); [9.4](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md#94-penalty-channels-corrected-by-the-owners-final-correction-2).

## 2. Conditions

| Condition | Effect (what it does to you) | Typical trigger | Duration and how it ends | Stacking notes |
|---|---|---|---|---|
| **Prone** | −10 on Close Combat attacks and on DEX evasion. Attackers at **engaged** range get +10 against you. Ranged attacks from **far or beyond** take −10 against you. Cover rules apply normally. | Dropping prone (incidental, free) or being put down | Until you stand. **Standing costs your movement allowance.** | Does not stack with itself. |
| **Dim light** | −10 on tasks that rely on sight. | Poor lighting | Until lighting improves | Does not stack with itself. |
| **Dark** | −20 on tasks that rely on sight. | No usable light; a smoke or obscurant area sets Dark for ten rounds | Until a light source, dawn or restored power; smoke area: ten rounds | Does not stack with itself. |
| **Blinded** | Sight-based tasks are infeasible. Attacks need a known position by sound or contact and take **−30**; ranged attacks beyond **near** are infeasible. | A flash effect failure; other sources | The source sets the duration; **flash effects last until the end of your second turn after exposure** | Does not stack with itself. |
| **Deafened** | Hearing-dependent tasks are infeasible; **−10** to PER checks that rely on sound; you cannot receive spoken orders unless you can see the speaker. | Flash and noise effects; other sources | The source sets the duration | Does not stack with itself. |
| **Dazed** | **−10 to all checks and no reaction** until the end of your next turn. | Flash and noise effect (standard result) and other sources | End of your next turn | Does not stack with itself. |
| **Burning** | At the start of each of your turns: **one D20 environmental harm roll, Moderate profile, no degree bonus**; armor counts only if it protects against fire and heat. | A fire rider or incendiary effect (failure); other fire sources | A **main action** to put it out: **routine** with water, sand or a smothering cloth in reach; otherwise one standard D100 Athletics check. Leaving the fire source alone does not end it. | Do not count the same burning event twice. |
| **Held** and **Restrained** | **Held:** you cannot move away from the holder but may still act and defend where fictionally feasible. **Restrained:** you cannot move freely or take actions that need free limbs; the GM decides what is physically feasible. No automatic penalty to all checks and no loss of all reactions. | A successful grab (main action, opposed Close Combat); a later main action to restrain; applying restraints | **Escape:** a main action, Close Combat or applicable Athletics opposed by the holder's Close Combat; ties leave the hold. The holder may release at any time; either person becoming unable to maintain contact ends a hold. Escaping secured restraints uses the skill and extended-task rules. | A hold causes no automatic harm. Striking a held character uses normal attack, defense and harm. |
| **Suppressed** | **−10 to attacks** while the pressure lasts. | Suppress by a shooter (it takes the place of their attack) | Until the shooter's next turn | Does not stack with itself. |
| **Exhausted** | **Zero stamina blocks strenuous activity.** No automatic HP loss. | Stamina reaches 0 | Stamina recovery: quiet eligible rest restores max(1, floor(Smax / 4)) per hour; adequate eight-hour sleep restores the rest (instead of the hourly amount for the same hours) | Stamina and HP are separate pools. |
| **Helpless** | You **cannot act or react.** Attacks against you at **engaged** range are **routine** (no attack roll), count as a standard success (degree bonus +0), and then harm is rolled normally. | Whatever caused helplessness | Ends when its cause ends | Does not stack with itself. |
| **Unconscious** | Helpless, unaware and unable to perceive events. | Zero HP while **unstable**; a non-injury cause (gas, sedative, strangulation, a declared concussive effect) | Non-injury cause: for the duration the source sets. From zero HP: you regain consciousness when **stabilized and at least one hour has passed**, or when HP rises above zero, whichever comes first. You remain incapacitated while at zero HP. | An adjacent character can use a main action to wake someone put to sleep or stunned by a non-injury cause (routine unless a drug or poison is involved, then exposure rules apply). An **unstable** unconscious character must be stabilized first. |
| **Incapacitated** (zero HP, stable) | You cannot take ordinary actions but can speak a few words and perceive your surroundings. | Zero HP with no severe or critical injury and no life-threatening condition | Until recovery restores HP | Not the same as unconscious. |

**Awareness note.** "Knocked out" by declaration alone is not a substitute for harm: noninjurious effects spend stamina, not HP.

## 3. Injury penalty bands (not conditions; shown because they combine with them)

| Penetrating harm | Severity | Penalty to directly affected tasks |
|---|---|---|
| 0 | none | none |
| 1 | minor | none |
| 2 to 3 | moderate | −10 |
| 4 to 6 | severe | −20 |
| 7 or more | critical | −30, or infeasible |

An injury penalty ends only when **both** current HP is back at maximum **and** the minimum eligible rest for that severity has passed (minor 1, moderate 3, severe 7, critical 14 days). Neither alone ends it. Source: [F13 Health and injury](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#health-and-injury); [F13 Recovery](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#recovery).

## 4. Stress bands (not conditions; shown because they combine with them)

| Band | Stress is | Penalty to tasks the pressure materially affects |
|---|---|---|
| Composed | below the strained threshold | 0 |
| Strained | at or above strained | −5 |
| Pressured | at or above pressured | −10 |
| Overwhelmed | at or above overwhelmed | −20 |

Use the **highest applicable band only**. Thresholds come from your resilience P = floor((WIL + CON) / 2): strained = max(1, ceil(P / 2)), pressured = max(1, P), overwhelmed = max(1, min(100, P + 25)). An overwhelmed character keeps player choice: pause, continue, seek support, withdraw or another feasible response. Source: [Psychology, Bands and functional effects](../../../Rules%20and%20Mechanics/Psychology.md#bands-and-functional-effects).

## 5. Conditions that other things create

- An **ability** or optional module that imposes a condition must define its cause, effect, duration, removal and stacking on its own record. Such a condition is a condition however it is named and takes part in the cap. If it is not listed above, read it on that record, not here.
- Conditions in future or setting lists (for example petrified, frozen, cursed, charmed, possessed, paralyzed, entangled, frightened, transformed) are **not active** in the Foundation unless a module or ability record defines them with all five elements.
