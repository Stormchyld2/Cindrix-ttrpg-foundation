# Rules Reference B1 — Combat (F12, F12A, F12B)

```
Aid: Rules Reference B1 — Combat | Kind: reference sheet
Audience: Shared (no GM-only passage; F12C group procedures are GM-only, covered by RR-B3)
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-005 Combat — #1-universal-combat-resolution, #encounter-procedure, #resolution, #harm-and-protection, #f12a--weapons-ranges-and-armor-combat-numbers-pack, #f12b--conditions-area-effects-and-vehicle-records, #grappling-and-restraint-streamlined, #chases-existing-subsystem-d100 (identifiers U08, F12, F12A, F12B)
Modules required: core combat; vehicle section needs vehicle combat; area effects and conditions are core
Excluded when module disabled: yes (vehicle section)
Status classes shown: Approved | Provisional (Proposed, Superseded and Unresolved excluded)
This aid is derived. It is not rules authority.
```

Owning file: [Combat](../../../Rules%20and%20Mechanics/Combat.md). Where this sheet and the rule differ, the rule governs. Values marked **[PROVISIONAL]** are approved judgment calls marked (P) (CF-301): playtesting or calibration is outstanding. All F12 numbers are approved "playtest required"; no combat playtest has been performed. Theater of the Mind only: no map, grid or miniatures.

## 1. Encounter procedure
Source: [Combat, Encounter procedure](../../../Rules%20and%20Mechanics/Combat.md#encounter-procedure), CAN-005#encounter-procedure.
- Establish fictional stakes, participants, awareness, positions, feasible actions and consequences.
- Six-second rounds ([Time and Actions 4](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#4-encounter-action-economy)). Initiative: each participant rolls one D20 and adds IM, once per encounter ([4.1](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#41-initiative-roll-d20); IM = floor((Initiative − 50) / 10)). Each round: one main action, one movement allowance, one reaction. A main action may convert to a movement. No banked actions.
- No extra surprise round and no automatic hit. A character cannot react to an attack they have not noticed; otherwise they keep a normal turn. (The special surprise procedure and Delay/Ready are **Proposed**, not active, and are not shown here.)
- The encounter ends when the stakes resolve, disengagement occurs, or meaningful opposition ends. Surrender and negotiation are legitimate outcomes. No automatic morale roll (pressure and social consequences: Psychology and Social rules).
- Joining combat is an approved working procedure: [Time and Actions 4.4](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#44-joining-and-leaving-mid-encounter).
- Encounter sheet fields (Standard/Advanced/Simulation): participant ID, initiative, awareness, position, action usage, declared intent, target, modifiers, roll/category, opposition, abstract harm, protection, pool change, condition reference, elapsed time. The GM adjudicates incompatible simultaneous actions. Standard uses abstract positions and the most consequential conditions; Advanced adds distance and conditions; Simulation adds equipment and resource records, with the same checks.

## 2. Attack and defense (one D100, opposed)
Source: [Combat, Resolution](../../../Rules%20and%20Mechanics/Combat.md#resolution), CAN-005#resolution; [1. Universal combat resolution](../../../Rules%20and%20Mechanics/Combat.md#1-universal-combat-resolution).

| Step | Procedure |
|---|---|
| 1 Declare | Intent, target, feasibility. Routine and impossible are settled before rolling. |
| 2 Attack target | Existing relevant skill, contextual attribute adjustment, highest applicable competency bonus, difficulty and distinct modifiers. Possible uncertain target clamps to 1–99. |
| 3 Defense | An aware eligible defender with a reaction declares **DEX evasion** or an applicable **Close Combat defense** before dice. |
| 4 Roll | One D100 each. Natural 01 critical success; 100 critical failure. Exceptional ≤ floor(T/5); strong ≤ floor(T/2); standard ≤ T; otherwise failure. Compare category, then signed margin (within the same category an opposed side's signed margin is its final target minus its natural roll, T − r; the larger wins, equal is a tie; a side that fails does not win; [Resolution, Before the roll, step 4](../../../Rules%20and%20Mechanics/Resolution.md#before-the-roll); owner-confirmed 2026-12-25, CF-307; the NPC group-conflict text uses the same definition). |
| 5 Harm | A successful harmful attack rolls harm (section 3). |
| 6 Consequences | Protection, injury, conditions, resource changes. |

- The attacker must succeed **and strictly defeat** the defender's result. A tie or both failing means **no hit**.
- If no reaction is available, make an ordinary check (no opposition).
- No extra attacks from retreat. No numeric bonus for multiple opponents.
- Position is abstract: **engaged, near, far, out of reach.** Equipment defines feasibility. Complete obstruction prevents a direct attack.
- Cover: partial **−10**, substantial **−20** on the attack, only when not already included in difficulty. Never double-count cover, armor or impairment.
- Unarmed, ranged, offensive spells and other applicable abilities use this same procedure.

### Standard actions (F11A; approved working procedures, playtest required, U21-D10)
Source: [Time and Actions F11A](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#f11a--standard-actions). Each round: one main action, one movement allowance, one reaction; nothing is banked; brief speech and dropping an item are incidental. If an action is not listed the GM sorts it by what it demands (a hand and a moment is a movement, concentration or effort is a main action, an instant answer to something done to the character is a reaction).
| Action | Costs | Check | Effect |
|---|---|---|---|
| Attack | Main | Skill, against a reaction | Strike, shoot or throw |
| Grab, restrain, escape | Main | Opposed Close Combat or Athletics | Establish, tighten or break a hold |
| Reload or clear | Movement or main per equipment entry | None unless a malfunction | Ready a weapon again |
| Move; Dash | Movement; main (a second movement allowance) | None | Walk the allowance |
| Stand up | Movement | None | End prone (dropping prone is incidental) |
| **Help** | Main | None | Materially assist one ally within reach; the ally's next check before the helper's next turn gets +5 (the R02 helper bonus: up to two helpers, total never above +10); helper shares R02 consequences; cannot raise a reaction already declared |
| **Take cover** | Movement | None | Reach partial or substantial cover (−10 or −20 to attacks against you); already beside the cover is incidental; cover that does not block a line of fire gives nothing |
| **Use item** | Free if incidental and in hand; movement to draw or switch a ready item; main to retrieve from a pack or use anything complex | Only the check the owning system names | Spends the action it costs; no extra action |
| **Operate or interact** | Movement if brief; main if strength, care or two steps | Only if uncertain | Open an unlocked door, work a lever, hand an item over; a locked or jammed barrier is not interaction (physical security, F15A) |
| Observe or search; Stabilize; Defend; Communicate | Main; main; reaction; incidental or main | PER/Search; Medicine; DEX evasion or Close Combat; social skill only if uncertain | Owners: F15, F13, F12, F16 |
**Not active (Proposed, deferred outside v1.0; Decision F, CF-295):** Aim, the dedicated Hide action, Hunker down, Ready, Delay and the special surprise procedure. Hiding still works by ordinary resolution (one opposed Stealth check where the fiction offers something to hide behind).

## 3. Harm and protection
Source: [Combat, Harm and protection](../../../Rules%20and%20Mechanics/Combat.md#harm-and-protection), CAN-005#harm-and-protection; [2. Universal harm system](../../../Rules%20and%20Mechanics/Combat.md#2-universal-harm-system).

| D20 | Base harm |
|---|---|
| 1–5 | 1 |
| 6–10 | 2 |
| 11–15 | 3 |
| 16–20 | 4 |

| Harm profile | Adjustment | Standard-success unarmored range |
|---|---|---|
| Low | +0 | 1–4 |
| Moderate | +1 | 2–5 |
| High | +2 | 3–6 |
| Extreme | +3 | 4–7 |

| Success degree | Degree bonus |
|---|---|
| Standard | +0 |
| Strong | +1 |
| Exceptional | +2 |
| Critical | +3 |

**Penetrating harm = max(0, base harm + profile adjustment + degree bonus − armor)**, before the current-HP clamp. Roll **one D20** only. No other damage dice, no minimum penetrating damage, no extra harm die, no armor roll.

**Ordinary harmful actions: pre-armor harm lookup (CF-316; F12, derived).** Find the profile, attack degree and D20 band. Subtract applicable capped armor once, minimum 0. No added rolls or bonuses; area and environmental harm use their own existing procedures. [Optional printable desk lookup](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/pdf/core-07a-ordinary-harm-lookup.pdf).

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

- **Armor** 0–3 is subtracted **once**, only for harm types the piece protects against. Several pieces add together, **capped at 3** in total (approved, playtest required). Environmental harm uses the same D20 conversion and profile adjustment with no degree bonus unless specified.
- HP clamp, injury classification and care: [Injuries and Recovery](B1-Injuries-Recovery-Disease.md). Noninjurious effects use stamina, not HP; declaring an act harmless does not make it so. Zero stamina blocks strenuous activity (no automatic HP conversion).
- Functional objective (Advanced and Simulation, optional): use the existing **−20** and a temporary functional condition instead of extra harm. No anatomical tables. No called shots exist.
- Simulation tracks equipment state only on explicit wear events.
- Protection beyond armor (shields, magical barriers, natural armor, energy shields) stays inside the cap of 3: [Equipment Design 5](../../../Rules%20and%20Mechanics/Equipment%20Design.md#5-shields-e16-m1-d02-binding-clarification-9), [Magic](../../../Rules%20and%20Mechanics/Magic.md), [Species and Physiology 9](../../../Rules%20and%20Mechanics/Species%20and%20Physiology.md#9-natural-armor-resistance-immunity-and-vulnerability-e01-d10-owner-clarification), [Abilities and Talents 10](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md). A shield's active use consumes the one reaction.

## 4. Weapons, ranges and ammunition (F12A)
Source: [F12A](../../../Rules%20and%20Mechanics/Combat.md#f12a--weapons-ranges-and-armor-combat-numbers-pack), CAN-005#f12a--weapons-ranges-and-armor-combat-numbers-pack. A weapon record has: identifier, name, category, governing skill, applicable competencies, harm profile, harm type, range, action requirements, resource consumption, properties, prerequisites (U08 section 4). Weapon catalogues are game content; this sheet gives the class numbers only.

### Harm profile by class
| Class | Profile |
|---|---|
| Unarmed | Low |
| Improvised object | Low; Moderate if solid, heavy and hard **[PROVISIONAL]** |
| Light hand weapon | Moderate |
| Heavy hand weapon | High |
| Thrown object | Low; Moderate for a knife or hatchet **[PROVISIONAL]** |
| Bow or crossbow | High |
| Handgun | High |
| SMG, PDW, light rifle | High **[PROVISIONAL]** |
| Rifle, heavy rifle, shotgun, muzzleloader, support | Extreme |

Hand weapons are one-handed unless stated and grant no reach, parry or disarm rules. No named model adds harm. Named catalogue entries (for example a chainsaw, firearm models, felling axe) are reference-configuration content: see the owning file; a derived game supplies its own.

### Range-band modifier to the attack target
Out of reach is infeasible for every weapon. Do not add this on top of difficulty already chosen for the same circumstance.

| Class | Engaged | Near | Far |
|---|---:|---:|---:|
| Unarmed and hand weapons | +0 | infeasible | infeasible |
| Thrown | infeasible | −10 | infeasible |
| Bow | −20 | +0 | −20 |
| Crossbow | −10 | +0 | −20 |
| Handgun, SMG | +0 | +0 | −20 |
| PDW | +0 | +0 | −10 |
| Rifle | −10 | +0 | +0 |
| Light rifle, muzzleloader | −10 | +0 | −10 |
| Shotgun | +0 | +0 | −30 |
| Heavy rifle, support | −20 | +0 | +0 |

Handguns are one-handed; other ranged weapons need two hands. A **Heavy** weapon takes its extra modifier (the weapon's entry value) unless braced; bracing costs the movement allowance and lasts until the user moves.

### Ammunition and reload
Standard: one abstract ammunition use per firing encounter, no reload bookkeeping. Advanced and Simulation track loads.

| Action | Loads spent |
|---|---:|
| Ordinary attack | 1 |
| Press (weapons tagged Press; spent even on a miss) | 3 |
| Suppress (weapons tagged Suppress) | 6 |
| Bow or crossbow attack | 1 projectile |

| Feed | Reload cost |
|---|---|
| Magazine, ready in reach | Movement allowance |
| Magazine, loading loose | Main action |
| Cylinder | Main action; movement allowance with a matching reload accessory |
| Tubular or internal | Main action, up to capacity |
| Break-action or single | Movement allowance |
| Belt box | Main action |
| Single charge | Two main actions |
| Crossbow | Main action |

A weapon that cannot spend the loads an action needs cannot take that action; a reload never exceeds capacity or loads held. A relevant critical failure may jam or empty the weapon, costing a main action to clear; it is not automatic breakage.

**Suppress.** Instead of dealing harm, one Firearms D100 check at ordinary difficulty establishes covering pressure over a feasible area until the shooter's next turn. On success exposed characters in the area take **−10 to attacks** while it lasts (condition Suppressed). No automatic harm, free attack, loss of reaction or separate stress roll. A support weapon's Suppress may cover up to the near band; other weapons cover one engaged band or a doorway, corridor or window.

### Armor
Rating 0–3, applied once per hit, only to harm types the piece protects against. Worn pieces add, capped at 3; two pieces on the head count only the higher **[PROVISIONAL]**. Armor does not reduce fall or collision harm unless an entry says so. Named armor pieces and ratings are catalogue content (owning file, "Armor" table).

## 5. Conditions (F12B 1)
Source: [F12B 1](../../../Rules%20and%20Mechanics/Combat.md#1-conditions), CAN-005#1-conditions. Distinct conditions stack as modifiers on the D100 target; the same condition never stacks with itself. A target below 1 clamps to 1 only after all modifiers are summed. Injury penalties and stress bands are separate and not duplicated here.

| Condition | Effect | Ends |
|---|---|---|
| Prone | −10 on Close Combat attacks and DEX evasion. Attackers at engaged get +10 against. Ranged attacks from far or beyond take −10 (low profile). Cover applies normally. | Standing costs the movement allowance. Dropping prone is incidental and free. |
| Dim light | −10 on sight-reliant tasks | Lighting improves |
| Dark | −20 on sight-reliant tasks | Light source, dawn, power restored |
| Blinded | Sight-based tasks infeasible. Attacks need a known position by sound or contact, −30; ranged beyond near infeasible. | Source sets duration; flash effects last until the end of the character's second turn after exposure |
| Deafened | Hearing-dependent tasks infeasible; −10 to PER checks relying on sound; cannot receive spoken orders unless seen | Source sets duration |
| Dazed | −10 to all checks and no reaction | End of the character's next turn |
| Burning | Start of each of the character's turns: one D20 environmental harm roll, Moderate profile, no degree bonus; armor counts only if it protects against fire and heat | Main action to put out: routine with water, sand or smothering cloth in reach, otherwise one standard Athletics check. Leaving the fire source alone does not end it. |
| Held and Restrained | As grappling (section 8) | As grappling |
| Suppressed | −10 to attacks while pressure lasts | Shooter's next turn |
| Exhausted | Zero stamina blocks strenuous activity | As Injuries and Recovery |
| Helpless | Cannot act or react. Attacks at engaged range are **routine** (no attack roll), resolve as a standard success (degree bonus +0), then roll harm normally. | The causing condition ends |
| Unconscious | Helpless, unaware, cannot perceive events | See below |

**Unconscious and incapacitated (owner-approved 2026-12-15; playtest not yet verified).**
- At zero HP a character is **unconscious if unstable** (severe or critical injury, or an established life-threatening condition) and **conscious but incapacitated if stable**. Incapacitated characters cannot take ordinary actions but can speak a few words and perceive surroundings.
- A non-injury knock-out (gas, sedative, strangulation, a concussive effect the source declares) lasts for the duration the source sets.
- An unconscious character regains consciousness when stabilized and at least one hour has passed, or when HP is restored above zero, whichever is first; remains incapacitated at zero HP until recovery restores HP.
- An adjacent character can use a main action to wake someone put to sleep or stunned by a non-injury cause: routine unless a drug or poison is involved (exposure rules apply). Waking an unstable unconscious character needs stabilization first.
- Nonlethal intent: noninjurious effects spend stamina, not HP; "knocked out" by declaration alone is not a harm substitute.

**Penalty cap and order (author decision 2026-12-10; U21-D07).** Applies in Quick Start, Casual and Standard, and in Custom unless the campaign record states "no penalty cap". Advanced and Simulation have no −30 cap. No other cap value may be set.
1. Feasibility first on the raw, uncapped penalties: if the raw sum is worse than −40 (or the fiction makes it impossible) the task is infeasible and no roll is made. The cap never converts an infeasible task into a roll. (This −40 rule also applies in Advanced and Simulation.)
2. Cap: injury penalty (highest once) + stress band penalty (highest once) + condition penalties cannot combine worse than **−30**.
3. Apply task difficulty separately; it does not count toward the −30.
4. Add bonuses, clamp to 1–99, roll.
Worked case from the rule: raw injury −30, stress −20, condition −10 = −60 → infeasible. Raw injury −20, stress −10, condition −10 = −40 (not worse than −40) → capped to −30, then difficulty applies.

## 6. Area effects (F12B 2) — one rule
Source: [F12B 2](../../../Rules%20and%20Mechanics/Combat.md#2-area-effects-one-rule), CAN-005#2-area-effects-one-rule. Reach is abstract: **Contained** = the origin's engaged band; **Wide** = engaged and near; **Massive** = engaged, near and far.
1. Place the origin in a band. For a thrown or launched device the placer makes one Athletics or Firearms check at ordinary difficulty: success, it lands as intended; failure, the GM shifts the origin one band; critical failure, the GM chooses a worse spot (possibly the placer's band). Timed effects trigger at the start of the placer's next turn; instant effects when placed. Anyone may spend movement before a timed trigger.
2. Roll **one D20 once** for the whole effect: base harm 1–4 plus the effect's Profile adjustment = the **effect total**.
3. Each character, NPC or object in Reach makes **one D100 evasion** (DEX, as a reaction; one reaction per round). Difficulty is the GM's choice, standard by default. Partial cover **+10**, substantial cover **+20** on this check. Complete obstruction: unaffected by the direct effect.
4. **Strong or better**: no harm. **Standard success**: half the effect total, rounded down. **Failure**: full effect total. **Critical failure**: full effect total and the GM may add a condition (no extra harm).
5. Distance: targets in the origin's band take the Profile as given; each band farther lowers the Profile one step (Low steps to none). Apply before halving.
6. Subtract armor once, only if it protects against the harm type. No degree bonus.
7. Riders: a fire rider sets failing targets **Burning**; flash and smoke riders as in the table.

| Effect class | Profile | Reach | Rider |
|---|---|---|---|
| Flash and noise device | none | Wide | Strong+: unaffected. Standard: Dazed. Failure: Dazed, Blinded and Deafened. |
| Smoke or obscurant | none | Wide | Area becomes Dark for ten rounds; ordinary sight rules apply |
| Fragmentation device | High | Wide | None |
| Incendiary or fuel burst | High | Contained | Failure: Burning; the area becomes a fire hazard until it burns out |
| Demolition charge | Extreme | Wide | Against vehicles and structures the effect total is doubled before armor **[PROVISIONAL]** |
| Hazard explosion (fuel fire) | High to Extreme by scale | GM sets | As the hazard entry |
| Gas or toxin release | Per exposure | GM sets | Use the exposure rule (Injuries and Recovery) instead for intervals |

Witnessing a large effect is a pressure event; the GM declares moderate (10) or high (20) intensity. Effect classes are abstract game classes with no composition or deployment detail.

## 7. Grappling and restraint
Source: [Grappling and restraint](../../../Rules%20and%20Mechanics/Combat.md#grappling-and-restraint-streamlined), CAN-005#grappling-and-restraint-streamlined.
- At engaged range, a **main action** to grab instead of harming: Close Combat D100 against the defender's eligible declared reaction (Close Combat or DEX evasion), ordinary opposed rules; no reaction available → ordinary Close Combat check. Success **and** strictly winning establishes a **hold**; otherwise none. No special grapple bonuses.
- A **held** character cannot move away from the holder but may still act and defend when feasible. The holder keeps contact with a hand or equivalent occupied; either becoming unable ends the hold; the holder may release at any time. No automatic penalty to all the held character's checks, no new condition track.
- **Escape**: a main action on Close Combat or applicable Athletics, opposed by the holder's Close Combat; ties leave the hold in place.
- **Restrain**: a later main action by the holder, another opposed Close Combat check. On a win the target cannot move freely or take actions needing free limbs but can attempt escape the same way. No automatic −20 or blanket loss of reactions; the GM decides which actions remain feasible.
- Applying rope or restraints to a cooperative or incapacitated target is routine when circumstances permit. Escaping a secured restraint uses ordinary skill and extended-task rules; the GM sets difficulty and time; no grapple-specific pool.
- Striking a held character uses ordinary attack, defense and D20 harm. A hold causes no automatic damage. No new dice, free attacks or mandatory maintenance rolls.

## 8. Chases (D100)
Source: [Chases](../../../Rules%20and%20Mechanics/Combat.md#chases-existing-subsystem-d100), CAN-005#chases-existing-subsystem-d100.
- Use engaged, near, far, out of reach; set the initial band from the fiction.
- Each consequential round, quarry and pursuer each make **one D100 opposed check**: Athletics on foot, Vehicle Operation in vehicles, or the appropriate riding skill. Quarry wins: one band farther; pursuer wins: one band closer; tie or both fail: no change. At out of reach the quarry escapes for now. At engaged the pursuer may attempt a grab or attack on a later turn.
- **Vehicle pursuit timing:** each driver commits their main action to pursuit or evasion on their own turn. Resolve the opposed check once, when the second driver commits, with the conditions then in effect. If the pursuit ends before the second commitment (vehicle disabled, driver abandons), do not roll. A spent main action is never refunded. The contest costs each driver one main action and grants no extra action, movement or reaction.
- Ordinary terrain, assistance, movement and feasibility apply. An overwhelmingly faster participant may make pursuit routine or impossible without rolling. If the quarry breaks line of sight at far, an ordinary opposed Stealth versus Search (or applicable perception) check may let them escape. No chase-specific speed bonus, stamina cost, obstacle die or progress track; longer pursuit uses time, fatigue and travel rules. A chase causes **no automatic damage**; collisions or falls use the D20 environmental harm procedure.

## 9. Vehicle combat (F12B 4) — Modules required: vehicle combat
Source: [F12B 4](../../../Rules%20and%20Mechanics/Combat.md#4-vehicle-combat), CAN-005#4-vehicle-combat. Larger or specialized classes: [Mounted and Vehicle Combat](B1-Mounted-Vehicle-Vessels-Mass.md).
- **Vehicle record:** a **Hull** pool (integer, like HP); **Hull armor** 0–3 (against Projectile and Impact only); **speed class** (Slow = Low, Urban = Moderate, Road = High, Highway = Extreme, used for collision harm); **enclosed** or **open**. Example vehicle values are reference-configuration content in the owning file (each marked **[PROVISIONAL]** there).
- **Driving:** holding a course on a clear road is routine and uses the movement allowance. Maneuvering in a consequential situation (pursuit, evasion, ramming) uses the driver's main action. Chase check as in section 8. A vehicle **two or more speed classes** faster keeps or breaks contact without rolling; the slower cannot close at all. Compare top speed classes when both can use them in the scene; if terrain or route limits prevent it, the GM declares the feasible classes first. Journey rates do not set combat classes. For collisions use the current speed class.
- **Hull states:** at half Hull or less, **damaged**: −10 to Vehicle Operation. At zero Hull, **disabled**: a ground vehicle coasts to a stop within the round and the chase ends (expanded air and water classes: [F19E](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md#f19e--expanded-vehicle-classes-and-journeys-od-30)). Repair uses Equipment and Crafting rules; Hull recovers only through repair. Wrecked is a GM judgment for demolition and fire.
- **Shooting from a vehicle** **[PROVISIONAL]:** a passenger attacks at −20 from a moving vehicle (−10 if Slow, no penalty if stationary). The driver cannot make a ranged attack from a moving vehicle with a two-handed weapon; a one-handed weapon takes the same penalty and costs the driver's main action.
- **Attacking a vehicle** **[PROVISIONAL]:** the vehicle is a large object: difficulty favorable (+10) at near, standard at far. (The rule for engaged range is **Proposed** and is not shown.) A moving vehicle's driver may use the reaction on Vehicle Operation as defense. On a hit roll harm normally; subtract Hull armor if the harm is Projectile or Impact; the result reduces Hull. Occupants are not harmed by an attack on the vehicle; an attack aimed at occupants has partial cover (−10) for enclosed vehicles, none for open. A functional-objective attack (−20) can disable wheels, an engine or steering instead of Hull harm.
- **Ramming and collisions:** at engaged range a driver may use a main action to ram or sideswipe: opposed Vehicle Operation against the defender's reaction; attacker wins on the ordinary rule. Collisions (critical-failure loss of control, ram, obstacle) use environmental harm:
  1. Profile by speed class: Slow Low, Urban Moderate, Road High, Highway Extreme. A sideswipe or same-direction ram uses one class lower (minimum Low); head-on or fixed-obstacle uses the current class.
  2. Roll **one D20** for the collision. Each vehicle takes the profile result against its Hull minus Hull armor. If one vehicle's Hull exceeds the other's by 6 or more, the smaller takes +1 profile step (max Extreme) and the larger −1 (min Low) **[PROVISIONAL]**.
  3. Occupants take the same result: enclosed vehicle one profile step lower (min Low); open vehicle the full result. Worn armor does not mitigate a collision. No evasion check, no degree bonus.
  4. Fuel fire after a severe collision is the GM's call (hazard rules) and then uses section 6.
  Harm to Hull and harm to occupants are separate events from one roll; never double-counted.

## 10. Not shown (and why)
- **Proposed or not active:** special surprise procedure; Delay/Ready; engaged-range vehicle-attack value; the harm-type library (U08 section 6, proposed classifications, not approved resistance or damage rules); "potential future" conditions (Petrified, Frozen, Cursed, Silenced, Charmed, Possessed, Paralyzed, Electrified, Banished, Entangled, Frightened, Transformed); prior D4/D6/D8/D10 balance fixtures (Superseded).
- **Design analysis, not play rules:** analytical balance tables; area-effect expected-loss table; U08 decision list.
- **GM-only, covered by RR-B3:** F12C minor NPCs, NPC groups, group conflict.
- **Catalogue content (game-supplied):** named weapon, firearm, armor and vehicle entries.
