# Insert: Positioning, Range, Cover and Area Effects

```
Aid: Insert: Positioning, Range, Cover and Area Effects | Kind: insert (US Letter portrait; digital render 2 pages; not a physical print test)
Audience: Player
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Ruleset revision (Character Creation 7.1.16): 2026-12-25 | Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-005#resolution (F12); CAN-005#1-conditions; CAN-005#2-area-effects-one-rule (F12B 2); CAN-027#34-take-cover (F11A 3.4); CAN-005#chases-existing-subsystem-d100
Modules required: none (core)
Status classes shown: Approved; [PROVISIONAL] where the owning rule marks it. Proposed and Superseded mechanics are not shown as active.
This aid is derived. It is not rules authority.
```

## Theater of the mind: where everyone is

No map, grid or miniature is used. The GM and players describe positions in words and in four **bands**: **engaged** (in contact), **near**, **far**, **out of reach**. Equipment defines what is feasible from each band: the weapon's own record lists its modifier or its infeasibility for each band. **Out of reach is infeasible for every weapon.** **Complete obstruction** prevents a direct attack. A range-band modifier is a distinct modifier to the attack target; **do not add it on top of difficulty already chosen for the same circumstance.** The Foundation supplies no universal range table: read the weapon record.

## Cover (attacks against you)

| Cover | Modifier to the attack against you | Rule |
|---|---|---|
| Partial | −10 | Applies **only when not already counted in the difficulty**. Never counted twice with armor or impairment. |
| Substantial | −20 | Same. |

Cover that does not actually block a line of fire gives nothing. **Take cover** (an approved working procedure, **[PROVISIONAL]**) costs your **movement**: you reach a position with partial or substantial cover; if you are already beside the cover, getting behind it is incidental. Sources: [Combat, Resolution](../../../Rules%20and%20Mechanics/Combat.md#resolution); [F11A 3.4](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#34-take-cover). (Hunker down is Proposed and not in use.)

## Moving and standing

Walking uses your movement allowance, max(1, floor(M / 5)) metres where M = floor((STR + DEX + CON) / 3), zero if you are unable. A main action may become a second movement (**Dash**). Standing from prone costs movement; dropping prone is free. Mounting and dismounting cost movement. Source: [Time and Actions 4](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#4-encounter-action-economy).

## Chases (D100)

Start from the band the fiction sets. Each consequential round, quarry and pursuer each make **one opposed D100 check** (Athletics on foot, Vehicle Operation in a vehicle, the riding skill for a mount). **Quarry wins: one band farther apart. Pursuer wins: one band closer. Tie or both fail: no change.** At out of reach the quarry escapes for now; at engaged the pursuer may attempt a grab or attack on a later turn. A chase causes **no automatic damage**. Source: [Combat, Chases](../../../Rules%20and%20Mechanics/Combat.md#chases-existing-subsystem-d100).

## When an area effect reaches you (explosion, burst, gas, collapse)

Reach is **Contained** (the origin's engaged band), **Wide** (engaged and near) or **Massive** (engaged, near and far).

1. The GM rolls **one D20** for the whole effect (base harm 1 to 4 plus the profile adjustment).
2. Everyone in reach makes **one D100 DEX evasion** as their reaction. Difficulty is the GM's choice, standard by default. **Partial cover +10, substantial cover +20** on this check. Complete obstruction means you are unaffected by the direct effect.
3. **Strong success or better: no harm. Standard success: half the total (round down). Failure: the full total. Critical failure: the full total and the GM may add a condition (no extra harm).**
4. Each band farther from the origin lowers the profile one step (Low steps to none), applied before halving. Armor is subtracted once, only if it protects against that harm type. No degree bonus.
5. Riders set conditions: a fire rider sets failing targets **Burning**; flash effects: strong or better unaffected, standard Dazed, failure Dazed, Blinded and Deafened; smoke makes the area Dark for ten rounds.
6. The demolition-charge doubling against vehicles and structures is **[PROVISIONAL]**.

Source: [Combat F12B 2](../../../Rules%20and%20Mechanics/Combat.md#2-area-effects-one-rule).
