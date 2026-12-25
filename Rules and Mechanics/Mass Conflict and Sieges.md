# Mass Conflict and Sieges

**Status of this file.** E13-M1 (mass combat and siege warfare) is **implemented and self-verified on 2026-12-25, independently verified by Atlas and formally accepted by the owner on 2026-12-25 (CF-293, accepted baseline `cda09f0`). Calibration, human playtesting, paper-play usability and final release acceptance remain outstanding.** Approval authority: owner decisions E13-M1-D01 to D05 (Option A each, CF-261 to CF-265; D01 resolves Development Plan Decision 16) and binding clarifications 30 and 31 (CF-256), released by the owner's acceptance of E12-Mc (CF-292).

**What this file is.** An **optional module, off by default**, that **extends the existing F12C force clash** ([NPCs](../Game%20Master/NPCs.md), section F12C 4) to battles, fronts, fortifications and sieges. **There is no second engine, no grid, no tokens, no battle score or track, no wall Health, no siege damage table, no blockade number, no equipment table and no new number.** The only numbers here are the existing F12C and UPT values it cites.

**Classification.** Framework: owner-approved decisions. The F12C clash values remain as approved for provisional use ("P" items stay Proposed; **this file promotes none**). Calibration and human playtesting are **outstanding**.

**Fixed principles.** D100 and D20 remain the primary dice; skills remain the core; **theater of the mind, no grid, no tokens**; minimal bookkeeping; paper only; one authoritative record per mechanical state; **player characters are never abstracted into a force.**

---

## 1. Scope and ownership

E13-M1 owns: **the battle as a sequence of F12C clash rounds** (sections 3 and 4); **the force record** (section 5); **fortifications and sieges** (section 6); **losses and recovery** (section 7). It does **not** own, and never replaces:

| Existing owner | Still owns |
|---|---|
| [NPCs](../Game%20Master/NPCs.md) F12C section 4 | The force rating (1 to 5), the clash round, the rating-difference, ground, supply and morale, surprise and character modifiers, the loss table, rating 0 |
| NPCs E10 (E10.4 to E10.6) | Collective continuity, morale, withdrawal |
| [Property and Facilities](Property%20and%20Facilities.md) F22, F22C | Structure records and condition states |
| Agriculture F20; [World Simulation](World%20Simulation.md) F24; [Survival](Survival.md) | Supply, passive starvation, exposure, recovery periods |
| [Universal Progress Tracking](Universal%20Progress%20Tracking.md) | Projects and the optional danger tracker |
| [Abilities and Talents](Abilities%20and%20Talents.md) | Special capacities as ability records; R03 modifier limits |
| [Mounted and Vehicle Combat](Mounted%20and%20Vehicle%20Combat.md); [Large Vessels and Spacecraft](Large%20Vessels%20and%20Spacecraft.md) | Vehicles and vessels present in a clash |
| [Combat](Combat.md) F12 to F12B | Personal-scale scenes of characters |

Where this file and an owner differ, **the owner governs.**

## 2. Module status and switching

**Elective, off by default, available in every preset** (Optional Rules row **E13-MASS**; the row F12C-CLASH governs the base clash). With the module off, the F12C force clash works exactly as before and **no battle, siege or fortification procedure exists beyond it.** Disabling never removes a force or a record.

## 3. Mass combat is the F12C clash, extended (E13-M1-D01, plan Decision 16)

1. **Mass combat is the F12C force clash, extended**: a force is a record with a **rating of 1 to 5**; a clash round is **one opposed D100 check per side's leader** (Leadership, or Resource Management for a logistics-driven clash) with the **existing distinct modifiers**, resolved and **losses applied by the existing loss table**. This file adds **no engine**, no battle score or track, no tokens and no grid.
2. **The sentence "No mass combat system is authorized" in NPCs is replaced** by a reference to this file (archived with SHA-256). The F12C text, ratings, size bands and modifiers are unchanged.
3. **A larger army is several forces of rating 5 or less**, **each with its own leader**. **No rating above 5 exists** and no sixth rating is created (judgment J1). A game states how many forces a side has; **no number is supplied**.
4. **No artificial subdivision, but legitimate allocation.** **A force is not divided into several forces to multiply its mechanical effectiveness** (clarification 30): such a division **never adds rating, modifiers, checks or capacity.** **Allocating a force's actual people, equipment and resources to separate fronts is legitimate** (section 5 rule 5): **each front is a separate clash that requires its existing clash procedure and its own leader**, and the allocated parts together never exceed the actual force.

## 4. The battle (E13-M1-D02)

1. **Objectives and the price of failure are set before the first clash**: what each side is trying to achieve, what withdrawal costs, what surrender means. **Written before the first roll, never invented after it.**
2. **A battle is a sequence of clash rounds** (a round of about a minute to a quarter hour, as the fiction sets, F12C). **No battle score, victory track or point total exists.** The battle ends when the fiction or an objective ends it, or when a side withdraws, surrenders, is routed (rating 0) or is relieved.
3. **Several fronts are separate clashes with separate leaders and checks** (clarification 30). Each front's clash uses the **forces actually allocated to it before resolution** (section 5 rule 5). **One commander cannot give incompatible simultaneous leadership** to several fronts: a leader leads one clash at a time and delegates the others to other leaders, whose checks are their own.
4. **Withdrawal, surrender and relief are legitimate outcomes.** **An uncontested withdrawal needs no roll.** A contested withdrawal is the Exceptional-category result of F12C ("the loser must withdraw or surrender") or follows the existing morale and withdrawal rules (NPCs E10.5, E10.6); **no new roll type** is created.
5. **Player characters are not abstracted.** Between clash rounds the GM runs their scenes at personal scale (F12) or as an F15A-style task; **their success or failure gives the leader the existing character modifier of F12C (up to ±10 in total)** as the **direct character contribution modifier**, and **never more**. **That limit does not prevent player characters from achieving meaningful fictional objectives that affect the battle** (holding a gate, taking a bridge, capturing a leader, firing a signal): such achievements change the fiction, and the GM reflects them through the existing distinct modifiers (ground, supply and morale, surprise), the objectives set before the clash, or the situation of the next round, **never through a second character modifier**. **Characters are never averaged into a force**, and a character who commands a force is an **individual leader** whose personal actions remain their own.
6. **Reinforcement and relief** add **actual forces** to a front under section 5 rule 5; they **never replenish losses already taken**.

## 5. The force record (E13-M1-D03, clarifications 30 and 31)

1. **A force record states**: its **rating** (1 to 5, **chosen honestly** for the force's actual people), its **leader**, its **quality, training, equipment and special capacity in words**, its **current allocation** (which front it is on), its **supplies and their source** (a pointer, not a ledger) and its **losses so far**.
2. **Quality, training and equipment act only through the rating and the existing distinct modifiers** (ground, supply and morale, surprise, character actions). **A force's description gives no modifier of its own.** **No equipment table exists.**
3. **Clarification 31: the same advantage is never counted through both rating and a modifier.** If quality, training or equipment is already reflected in the **rating the GM chose**, it gives **no modifier**; a fortification's benefit is **the existing ground modifier** and **not a second "defender" bonus**; a supply advantage is **the supply and morale modifier** and not also a rating step.
4. **A special capacity** (a spell, a device, a trained beast, a standing formation) **is an E03 ability record**. **Any extra modifier is a game profile value approved by the owner, inside the R03 modifier limits**; **none is supplied here.** Without such an approved value, a special capacity is **descriptive or acts only through an existing modifier**.
5. **Allocation before resolution** (clarification 30). A force on several fronts **cannot give its full rating, people, equipment or resources to every front.** The record **states, before resolution, which actual people, equipment and resources are on which front**; **splitting, reinforcing and recombining preserve losses and expenditure**: a force that splits keeps each part's share of losses, expenditure and allocation, and **splitting never repairs or replenishes, and recombining never adds**. **No new calculation** is introduced: the GM chooses the honest rating of each part by the F12C size bands.
6. **Collective continuity** follows NPCs E10.4: a force is a collective record; splitting or combining **never multiplies its actions or allowances**.
7. **Resources recorded once.** Supplies, losses and expenditure are recorded at the force record and referenced elsewhere; nothing is counted twice.

## 6. Fortifications and sieges (E13-M1-D04, clarification 31)

1. **A fortification is an F22 structure record** with its **F22C condition states** (Property and Facilities). **A prepared position gives the existing ground modifier** of F12C (±10 or ±20 as the GM sets) and **nothing more**; **there is no wall Health, siege damage table or blockade number.**
2. **Breaching, building works and other deliberate siege labor are UPT projects** (size 4, 6, 8 or 12) **recorded once** under the existing UPT rules: **breaching a wall is a project on the structure's record; success moves the F22C condition by the existing steps** (and **only as the project's completion says**); failure costs time or resources, not automatic harm. **Siege construction (a ramp, a tower, a tunnel) is a project**, not a modifier.
3. **A danger tracker** (UPT section 7, same sizes) is used **only where a real escalating threat exists** (a collapsing tunnel, a rising flood, an approaching relief force), **never by default.**
4. **Passive starvation continues through F20, exposure and World Simulation** (clarification 31): **UPT never duplicates deprivation resolved elsewhere**. A besieged force's **supply shortage is recorded once** (F20 and F24), and its effect on the clash is **the existing supply and morale modifier (−10 for short or exhausted)**; **no blockade number or starvation clock** is created.
5. **Deliberate extended work may use UPT**; **deprivation, exposure and attrition by supply never use UPT**. A starving garrison's rating changes only by the existing loss table, withdrawal or the F24 period, **not by a separate siege track**.
6. **Relief, sortie and assault** are clash rounds under section 4; **an assault on a breached position uses the existing ground modifier of the position's current condition** (a breached wall no longer gives a prepared-position bonus **only if the condition record says so**).

## 7. Losses and recovery (E13-M1-D05)

1. **Losses are the existing rating steps** of the F12C loss table. **A step is not a death count**: the record states in words what a step means (casualties, desertion, exhaustion, loss of order); **no loss figure and no casualty number** is supplied.
2. **Recovery is the F24 period** (World Simulation), with a **duration that is a game value**. **A recovering force regains rating only as that period states, and never by a roll during the battle.** Losses preserved by splitting or combining are recovered under that same record, once.
3. **Named leaders and player characters are individuals**: they are never "lost" with a rating step. A leader's capture, wounding or death follows personal-scale rules (F12, F13) when the fiction places them in danger.
4. **Rating 0** (routed or destroyed) follows F12C: the force may regroup after a recovery period.

## 8. Records and sheets

Use the [Force Record template](../Templates/FORCE-RECORD.md) (one per force) and the [Battle or Siege Record template](../Templates/BATTLE-RECORD.md) (objectives, fronts, allocation, structures, projects and outcome). Link a battle to an Encounter record ([template](../Templates/ENCOUNTER.md)) when the GM uses one. Only what the scene needs is recorded.

## 9. Examples (non-normative; they approve nothing)

*[game value] marks something a game would supply.*

1. **A field battle.** Two forces of rating 4 meet. Before the first round, the GM records: the militia wants to hold a bridge for [game value] hours; failing means the village falls. Each leader makes one opposed Leadership check; rating difference is 0, the militia has a prepared position (+10 ground) and the raiders are fresh (+10 supply and morale). The characters' scene earns the militia leader +5. The raiders win with a Strong category: the militia loses one rating. No battle score exists.
2. **An army larger than rating 5.** A kingdom's field army is three forces of rating 5, each with its own leader and its own check; no rating above 5 exists.
3. **Two fronts.** A force of rating 4 splits into two parts of rating 2 and rating 2 after the GM allocates the actual people and equipment; each front's clash is separate with its own leader. Reinforcements join one front. Splitting did not add effectiveness, and the losses of each part stay with it.
4. **Double counting avoided.** The defenders' walls are already the prepared-position ground modifier (+20); the GM does not also give them a "defender" bonus or raise their rating for the walls.
5. **A siege.** The besiegers' sappers undermine the wall as a UPT project of size [game value]; when it completes, the wall's F22C condition drops by the existing step. The garrison's food runs short: F20 and F24 record the shortage once; the clash applies −10 supply and morale; no starvation track exists. A danger tracker is used only because the tunnel really may collapse on the sappers.
6. **A named hero.** The player character leads a sortie at personal scale; the force's check is the leader's; the hero is never reduced a rating step.
7. **Withdrawal.** A force withdraws uncontested; no roll.

## 10. Scenario tests that must remain true

1. Mass combat is the F12C clash extended; there is no second engine, battle score, track, grid or token.
2. Force ratings stay 1 to 5; a larger army is several forces, each with its own leader.
3. A force is never divided to multiply effectiveness; splitting never adds rating, checks or modifiers; allocation to separate fronts is legitimate when each front keeps its own clash procedure and leader.
4. Objectives and the price of failure are set before the first clash.
5. Several fronts are separate clashes with separate leaders and checks; actual forces are allocated before resolution; one commander cannot lead incompatible fronts at once.
6. Splitting, reinforcing and recombining preserve losses and expenditure; nothing is repaired or replenished by them.
7. The same advantage is never counted through both rating and a modifier; a fortification gives the existing ground modifier only.
8. A special capacity is an E03 record; an extra modifier is an owner-approved profile value inside R03 limits; none is supplied.
9. A fortification is an F22 structure record with F22C states; breaching, works and siege labor are UPT projects; a danger tracker only for a real escalating threat.
10. Passive starvation stays under F20, exposure and World Simulation; a supply shortage is recorded once; UPT never duplicates deprivation.
11. Losses are rating steps, not death counts; recovery is the F24 period with a game-value duration.
12. Player characters and named leaders are individuals; characters are never averaged into a force; the direct character contribution modifier is at most ±10 in total, and characters may still achieve meaningful fictional objectives that affect the battle without a second modifier.
13. Surrender, withdrawal and relief are legitimate; uncontested withdrawal needs no roll.
14. With the module off, the F12C clash works as before.

## 11. Interfaces

| Rule | Interface |
|---|---|
| NPCs F12C section 4; E10.4 to E10.6 | Clash, ratings, modifiers, loss table, collective continuity, morale, withdrawal |
| Property and Facilities (F22, F22C) | Fortification records and condition |
| Agriculture F20; World Simulation F24; Survival | Supply, passive starvation, recovery period |
| Universal Progress Tracking | Breaching, works, danger tracker |
| Abilities and Talents; Magic; Technology | Special capacity as ability records; R03 limits |
| Mounted and Vehicle Combat; Large Vessels and Spacecraft | Vehicles and vessels in a clash |
| Combat F12 to F12B; Injuries and Recovery | Personal-scale scenes of characters |

## 12. Exceptions

1. A clash with **one force on each side and no fortification** is the unextended F12C clash; nothing from sections 4 to 7 is required.
2. A game that wants **a rating above 5, a battle score, a siege track, a wall Health or a casualty figure** needs an **owner exception**.
3. A force of **mixed quality** is described in words and given one honest rating; it is divided into forces only for **actual separate allocation**.
4. A **fortified position held by characters alone** is a personal-scale scene (F12, F19C), not a force clash.

## 13. Judgment-call register

| # | Judgment | Where |
|---|---|---|
| J1 | A larger army is several forces of rating 5 or less; no sixth rating | Section 3 rule 3 |
| J2 | The ±10 limit governs the direct character contribution modifier; it does not prevent characters from achieving meaningful fictional objectives that affect the battle | Section 4 rule 5 |
| J3 | A breached position loses the prepared-position modifier only if its condition record says so | Section 6 rule 6 |
| J4 | The F12C "P" items stay Proposed; none is promoted | Classification |

## 14. Acceptance (desk check; not verification or playtest)

(a) Every decision E13-M1-D01 to D05, Decision 16 and clarifications 30 and 31 has complete rules, templates, examples and tests; (b) off means nothing changes; (c) one profile and several, any genre; (d) one authoritative state per force, loss, supply and structure; (e) references resolve; (f) desk checks recorded in the Wave 8 evidence; (g) paper only, no grid.

E13-M1 is accepted (CF-293). **Outstanding:** calibration, human playtesting and paper-play usability.
