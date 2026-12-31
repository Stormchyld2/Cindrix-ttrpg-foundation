# Player Combat Sheet

```
Aid: Player Combat Sheet | Kind: reference sheet (US Letter portrait; digital render 3 pages; not a physical print test)
Audience: Player
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Ruleset revision (Character Creation 7.1.16): 2026-12-25 | Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-005 Combat (F12, U08); CAN-023 Resolution (R01 to R03, R06); CAN-027 Time and Actions (F11 4, F11A); CAN-014 Injuries and Recovery (F13); CAN-022 Psychology (F14)
Modules required: none (core). Optional inserts are separate files.
Status classes shown: Approved; [PROVISIONAL] where the owning rule marks it. Proposed, Superseded and Unresolved mechanics are not shown as active.
This aid is derived. It is not rules authority. If this sheet and a controlling rule differ, the rule governs.
```

**Legend.** Unmarked means Approved. **[PROVISIONAL]** means the owning rule marks the item (P), provisional or an approved working procedure. Combat numbers in the Foundation are Approved with **playtesting still outstanding** (F36); that note applies to the whole sheet and is not repeated on each line. Theater of the mind: no map, grid or miniatures are used. Position is in words and in four bands: **engaged, near, far, out of reach**.

## 1. The encounter in order

| Step | What happens | Controlling rule |
|---|---|---|
| 1. Stakes and awareness | The GM sets out stakes, who is there, who has noticed whom, positions and the feasible actions. A character cannot react to an attack they have not noticed. There is **no free round and no automatic hit**. | [Combat, Encounter procedure](../../../Rules%20and%20Mechanics/Combat.md#encounter-procedure); [Time and Actions 4.2](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#42-surprise-round) |
| 2. Initiative | Everyone rolls **one D20** once per encounter and adds the **Initiative modifier IM = floor((Initiative − 50) / 10)** (the Initiative stat is floor((DEX + PER) / 2), using effective attributes). Highest score acts first; players and NPCs are interleaved by score. Not re-rolled each round (if effective DEX or PER changes, recompute IM; the score keeps the original die). A natural 1 or 20 has no special effect. **Ties:** higher initiative score, then higher Initiative stat, then higher effective PER; if still tied, declare together and the GM adjudicates incompatible actions. **[PROVISIONAL]** The IM conversion values need playtest. **Joining mid-encounter** (approved working procedure, **[PROVISIONAL]**): roll D20 + IM when you join; if your position has not passed this round you act in it, otherwise your first turn is next round. The round owns the action budget: leaving or returning never refills it. | [Time and Actions 4.1](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#41-initiative-roll-d20) |
| 3. Each round (six seconds) | You have **one main action, one movement allowance and one reaction**. A main action may become a second movement. Nothing is banked; unused actions expire. A brief word or dropping an item is incidental. | [Time and Actions 4](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#4-encounter-action-economy); [F11A 1](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#1-the-budget-existing-rule-f11-section-4) |
| 4. Attack | One D100 check against your target (skill, highest applicable competency bonus, difficulty, distinct modifiers). | [Combat, Resolution](../../../Rules%20and%20Mechanics/Combat.md#resolution) |
| 5. Defense | An aware defender with a reaction left declares **DEX evasion or Close Combat defense before dice are rolled**. | [Combat, Resolution](../../../Rules%20and%20Mechanics/Combat.md#resolution) |
| 6. Harm | A successful harmful attack rolls **one D20** for harm (section 4). | [Combat, Harm and protection](../../../Rules%20and%20Mechanics/Combat.md#harm-and-protection) |
| 7. Injury and conditions | Apply protection, injury, conditions and resource changes. Record penetrating harm and the actual HP lost. | [F13, Health and injury](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#health-and-injury) |
| 8. End | When the stakes are resolved, someone disengages or surrenders, or meaningful opposition ends. Surrender and negotiation are legitimate outcomes. The clock advances once for the completed rounds. | [Combat, Encounter procedure](../../../Rules%20and%20Mechanics/Combat.md#encounter-procedure) |

**Not in use (Decision F, CF-295).** The special surprise procedure (F11 4.2), **Delay** and **Ready** (F11 4.3), the **Aim** action, the dedicated **Hide** action and **Hunker down** (F11A) are Proposed: inactive, in no preset and deferred outside v1.0. A (P) on any of these whole procedures never means Provisional. Ordinary resolution still allows hiding (one opposed Stealth check; there is no aiming bonus) and ordinary attacks. The separately approved working procedures **[PROVISIONAL]** are Help, Take cover, Use item, Operate or interact, and joining and returning to combat (section 1A).

## 1A. What you can do with your actions (F11A)

Each round: one **main action**, one **movement allowance** and one **reaction**. A main action may be converted into a second movement (Dash). A character may never use one action to do two things. Brief speech and dropping an item are incidental and cost nothing. Nothing is banked. Unused actions expire.

| Action | Costs | Check | What it does |
|---|---|---|---|
| Attack (strike, shoot, throw) | Main | Skill, against the defender's reaction | Section 2 |
| Grab, restrain, escape | Main | Opposed Close Combat (escape may use Athletics) | Condition Reference, Held and Restrained |
| Reload or clear | Movement or main, as the equipment entry states | None unless a malfunction | Ready a weapon again |
| Move | Movement | None | Walk your allowance: max(1, floor(M / 5)) metres, M = floor((STR + DEX + CON) / 3); zero if unable |
| Dash | Main (converted) | None | A second movement allowance |
| Stand up | Movement | None | Ends prone; dropping prone is incidental |
| Help **[PROVISIONAL]** | Main | None | One ally within reach of the task: their next check before your next turn gets +5 (R02: at most two helpers, +10 total); it cannot raise a reaction already declared |
| Take cover **[PROVISIONAL]** | Movement | None | Reach partial (−10) or substantial (−20) cover against attacks on you; incidental if already beside it; cover that does not block the line of fire gives nothing |
| Use item **[PROVISIONAL]** | Free if incidental; movement to draw or switch a ready item; main to retrieve from a pack or use anything complex | Only if uncertain, the check the owning system names | The equipment entry or GM may state another cost |
| Operate or interact **[PROVISIONAL]** | Movement if brief; main if it needs strength, care or two steps | Only if uncertain | Open an unlocked door, work a lever, hand an item over. A locked or secured barrier is not interaction |
| Observe or search | Main | PER, Search or Surveillance | Results follow the clue rules |
| Stabilize a fallen character | Main | Medicine | Section 5 and the stabilization insert |
| Defend | Reaction | DEX evasion or Close Combat | Section 2 |
| Communicate | Incidental (a sentence); main (a conversation under pressure) | Social skill only if uncertain | Shout a warning, give an order, negotiate |

If an action is not on this list the GM sorts it by what it demands: a hand and a moment is a movement, concentration or effort a main action, an instant answer to something done to you a reaction. Source: [Time and Actions F11A](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#f11a--standard-actions), sections 1 to 3.6.

## 2. The D100 attack and defense

1. If the action is **routine** (and uncontested) it succeeds with no roll. If it is **impossible**, it fails with no roll. The GM decides this before anyone rolls.
2. Otherwise compute your **target** (section 3), clamp it to **1 to 99**, and roll D100. Roll **at or under** the target to succeed.
3. Use the [exact D100 lookup](../Rules%20Reference/A-02-Resolution.md#3-degrees-of-success) or the following equivalent rules. Degrees for target T: **01 critical success; 02 to floor(T/5) exceptional; up to floor(T/2) strong; up to T standard; above T failure; 100 critical failure.** A higher degree always takes precedence.
4. **Opposed (attack against a defense).** The attacker must **succeed and strictly win**. Compare the **outcome degree** first (critical success beats exceptional beats strong beats standard; a success beats a failure). If both sides have the **same degree**, compare the **signed margin**: each side's final target minus its natural D100 roll (T − r); the larger signed margin wins and equal margins are a **tie**. A side that fails does not win. A **tie or both failing means no hit** (the status quo stands). The signed-margin definition M = T − r is owner-confirmed (2026-12-25, CF-307) and changes no category, target or tie handling ([Resolution, Before the roll, step 4](../../../Rules%20and%20Mechanics/Resolution.md#before-the-roll)).
5. **No reaction available** (no reaction left, or unaware): the attack is an ordinary check with nothing opposing it.
6. **No extra attacks from retreat.** There is **no numeric bonus for multiple opponents**. Complete obstruction prevents a direct attack. Cover (−10 partial, −20 substantial) applies only when not already counted in the difficulty; never count cover, armor or impairment twice.
7. **Grappling** (main action, opposed Close Combat): a hold needs the attacker to succeed and strictly win; a held character cannot move away but may act and defend. Ties leave the hold in place. See the condition reference.

## 3. Building the target (order of operations)

| Step | Do this |
|---|---|
| a. Feasible? | Judge the situation on the **raw, uncapped** penalties first. If the raw sum of injury, stress and condition penalties is worse than **−40**, or the fiction makes it impossible, no roll is made. |
| b. Cap | In **Quick Start, Casual and Standard** (and Custom unless the campaign records "no penalty cap"): injury penalty (highest once) + stress band (highest once) + condition penalties together are **no worse than −30**. **Advanced and Simulation** have no cap (step a still applies). |
| c. Difficulty | Choose **one** difficulty for the task from the ladder; it is applied separately and does **not** count toward the −30. +30 very easy, +20 easy, +10 favorable, 0 standard, −10 challenging, −20 difficult, −30 severe, −40 extreme. |
| d. Add | Skill, the **highest** applicable competency bonus once (untrained and I +0, II +5, III +10, IV +15, V +20), other distinct modifiers once each (helpers: +5 each, at most two, total +10). |
| e. Clamp and roll | Clamp to 1 to 99, then roll. |

Sources: [Resolution R03](../../../Rules%20and%20Mechanics/Resolution.md#r03-difficulty-and-modifier-handling); [Combat F12B 1, Penalty cap and evaluation order](../../../Rules%20and%20Mechanics/Combat.md#1-conditions); [Resolution, competency bonus](../../../Rules%20and%20Mechanics/Resolution.md#competency-bonus-existing-approved-values); [Resolution R02](../../../Rules%20and%20Mechanics/Resolution.md#r02-assistance-retries-and-extended-checks).

## 4. Harm from a successful attack (the D20 harm roll)

**Ordinary harmful actions: pre-armor harm lookup (CF-316; F12, derived).** Find the profile, attack degree and D20 band. Subtract applicable capped armor once, minimum 0. No added rolls or bonuses; area and environmental harm use their own existing procedures.

| Profile | Degree | D20 1–5 | 6–10 | 11–15 | 16–20 |
|---|---|---:|---:|---:|---:|
| Low | Standard | 1 | 2 | 3 | 4 |
| Low | Strong | 2 | 3 | 4 | 5 |
| Low | Exceptional | 3 | 4 | 5 | 6 |
| Low | Critical | 4 | 5 | 6 | 7 |
| Moderate | Standard | 2 | 3 | 4 | 5 |
| Moderate | Strong | 3 | 4 | 5 | 6 |
| Moderate | Exceptional | 4 | 5 | 6 | 7 |
| Moderate | Critical | 5 | 6 | 7 | 8 |
| High | Standard | 3 | 4 | 5 | 6 |
| High | Strong | 4 | 5 | 6 | 7 |
| High | Exceptional | 5 | 6 | 7 | 8 |
| High | Critical | 6 | 7 | 8 | 9 |
| Extreme | Standard | 4 | 5 | 6 | 7 |
| Extreme | Strong | 5 | 6 | 7 | 8 |
| Extreme | Exceptional | 6 | 7 | 8 | 9 |
| Extreme | Critical | 7 | 8 | 9 | 10 |

| D20 | Base harm |
|---|---|
| 1 to 5 | 1 |
| 6 to 10 | 2 |
| 11 to 15 | 3 |
| 16 to 20 | 4 |

**Penetrating harm = base harm + profile adjustment + degree bonus − armor, never below 0.**

| Harm profile of the weapon or effect | Adjustment | | Degree of the successful attack | Bonus |
|---|---:|---|---|---:|
| Low | +0 | | Standard | +0 |
| Moderate | +1 | | Strong | +1 |
| High | +2 | | Exceptional | +2 |
| Extreme | +3 | | Critical success | +3 |

- **Armor** is rated 0 to 3 and is subtracted **once** per hit, only if it protects against that kind of harm. Several worn pieces add, **capped at 3 in total**. There is **no minimum harm** and no armor roll.
- The weapon or effect names its own harm profile; this sheet supplies none. Harm profiles per weapon class, range-band modifiers, firearm entries, ammunition costs and armor ratings are **inherited game-specific reference values** (configurable; the original classification is retained; authoritative for no derived game). A derived game records its own on its Equipment Statistics Record. The universal procedures on this sheet stay authoritative ([Combat F12A, classification statement](../../../Rules%20and%20Mechanics/Combat.md#f12a--weapons-ranges-and-armor-combat-numbers-pack); [Catalogue Interfaces](../../../Rules%20and%20Mechanics/Catalogue%20Interfaces.md)).
- **Environmental harm** (falls, fire, exposure) uses the same D20 and profile adjustment **without a degree bonus** unless the rule says otherwise.
- **Worked check** (from the harm calculator): High profile (+2), D20 result 12 (base 3), strong success (+1), armor 2: 3 + 2 + 1 − 2 = **4 penetrating harm**.

## 5. After the harm

| Penetrating harm | Injury | Penalty to directly affected tasks |
|---|---|---|
| 0 | None | none |
| 1 | Minor | none |
| 2 to 3 | Moderate | −10 |
| 4 to 6 | Severe | −20 |
| 7 or more | Critical | −30, or the task is infeasible |

Highest relevant injury penalty applies once. Your HP drops by the penetrating harm but not below 0. Record both figures. **A character at 0 HP is incapacitated, not dead.** If their injury is severe or critical (or a life-threatening condition exists) they are **unstable**: mark **one deterioration box at the end of each later unstable round** (three boxes by default; the campaign's lethality setting may change that). At the limit the campaign's chosen mortality outcome applies. See the stabilization steps on the [withdrawal and stabilization insert](../../../Player%20Resources/Player%20Reference%20Material/Combat/Insert%20-%20Withdrawal%20Surrender%20Nonlethal%20and%20Stabilization.md).

## 6. Quick conditions list

Prone, dim light, dark, blinded, deafened, dazed, burning, held and restrained, suppressed, exhausted, helpless, unconscious. Full effect, trigger, duration, termination and stacking are on the [Condition Reference](../../../Player%20Resources/Player%20Reference%20Material/Combat/Condition%20Reference.md). **The same condition never stacks with itself**; distinct conditions are ordinary modifiers.

## 7. Where to look when this sheet is not enough

Armor and protection: Armor and Protection insert. Positions, range and cover: Positioning insert. Withdrawal, surrender, nonlethal and stabilization: that insert. Mounts and vehicles; mass conflict: their inserts (only if the module is in use). Each insert is a separate sheet; leave out the ones your table does not use.
