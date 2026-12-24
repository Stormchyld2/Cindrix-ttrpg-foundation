# Summoning and Transformation

**Status of this file.** Part 1, the shared control rule and entity contract (E08-M1), is **implemented and self-verified on 2026-12-24; independent verification and the owner's formal acceptance are outstanding. It is not accepted and not closed.** Approval authority: owner decisions E08-M1-D01 to D03 (Option A each, CF-205 to CF-207), binding clarifications 10 and 11, within the Wave 4 approval CF-195, released 2026-12-24 (CF-218), and the approved research decisions RD-015 (summoning and binding) and RD-016 (transformation). Dependencies met: E01-M1, E03-M1 and E10-M1 (accepted). **Part 2, summoning, binding and transformation methods (E08-M2), is not developed** and is not authorized by this approval.

**What this file is.** One optional module that says **how a being a character directs is controlled, limited and ended, and what happens to identity when someone is restored, copied or transferred**. It defines **no entity, no summoning or binding method, no transformation, no number and no catalogue.** The only numbers in this file are existing rules it cites.

**Classification.** Framework: owner-approved decisions. Calibration and human playtesting are **outstanding** and mandatory before final mechanical acceptance. Nothing here approves a method, an entity, an exception or a number.

**Fixed principles.** D100 and D20 remain the primary dice. Skills remain the core. Play stays theater of the mind. Bookkeeping stays minimal. Everything works on paper. The module adds **no die, control roll, minion engine, pool, action category or software.**

---

# Part 1. The shared control rule and entity contract (E08-M1)

## 1. Scope and ownership

E08-M1 owns: the **entity contract**; the **shared command limit**; **termination** of a contract; and **identity** when a character is restored, copied or transferred. It does **not** own: how a being is summoned, bound or transformed (E08-M2), creatures ([NPCs, E10-M1 and E10-M2](../Game%20Master/NPCs.md)), followers and hirelings ([Factions and Followers](Factions%20and%20Followers.md)), the ability record ([Abilities and Talents](Abilities%20and%20Talents.md)) or the action budget ([Time and Actions](Time%20and%20Actions.md)).

**Summoning establishes an entity's presence; binding establishes a constraint, obligation or control relationship.** Neither implies the other. A summoned ally may stay autonomous; a bound entity may already exist (RD-015).

## 2. Module status and switching

**Elective, off by default, available in every preset** (Optional Rules row **E08-ENTITY**). **No method is on by default.** A game with no entities has no contract, no limit and no extra obligation. Disabling talents or disadvantages never disables this module. An existing NPC, follower, action, resource and effect rule is always used in preference to a new one: there is **no separate universal minion engine.**

## 3. The shared command limit (E08-M1-D01, binding clarification 11)

**One limit.** Helpers, summoned beings, companions and every other entity a character directs **share the existing command limit** of [Factions and Followers](Factions%20and%20Followers.md) (OD-29): **max(1, floor(PRE / 25))** beings directed at a time in an encounter.

**What counts.** **An entity under effective player tactical control counts toward the limit regardless of its origin or classification.** Origin (summoned, bound, hired, raised, copied, a creature, a device-borne intelligence) and classification (follower, companion, helper, entity) never exempt an entity. **Effective tactical control** means the character's decisions determine what the entity does in the encounter.

**Independent status cannot circumvent the limit.** A being does not stop counting because its contract calls it "independent" or "autonomous" while the character in fact directs what it does. **Only beings the character does not direct** (the GM runs them from their own motives, and they are not under effective player tactical control) **do not count.** The limit is checked against what actually happens in the encounter, not against a label.

**Rules.**

1. **A being acts on its own turn as an individual.** Directing it takes **no extra action and gives no free action**; it takes **no other NPC's turn** and gives **no shared reaction and no automatic initiative exception** ([Time and Actions](Time%20and%20Actions.md)). The director gains **no extra personal action** because an entity exists.
2. **No recursive chains.** A being a controlled entity calls or creates counts toward the **original director's** limit while the director effectively controls it. A chain never exceeds the limit.
3. **Beyond the limit.** The director chooses which beings are directed. The rest are **not under effective tactical control**: they act on their own motives under the GM, as their contract's autonomy and consequences state (section 6). **They do not return to the director's control by being called independent.**
4. **A character returning to combat never gets a second turn** for any entity.
5. The limit is **per character per encounter**. Employing people (wages, upkeep) is the follower rule and does not use the limit.

## 4. The entity contract (RD-015)

One short record per entity or kind of entity. It **adds no field to any ability, creature or follower record**; it uses the existing NPC record tiers and records identity, capabilities, condition, resources, objective, control relationship and duration **once** ([NPCs E10.1](../Game%20Master/NPCs.md#e101-record-tiers-rd-004-topic-43)).

| # | Field | Content |
|---:|---|---|
| 1 | Record ID | Stable identifier (F27) |
| 2 | Identity and category | What the entity is and which of the NPC tiers it uses |
| 3 | Source and arrival | Where it comes from; how it arrives; the arrival's success and failure under the ability record (**an unsuccessful arrival does not by itself create a hostile entity or any other complication**) |
| 4 | Location and environment | Where it can exist |
| 5 | **Terms** | The terms of the relationship; what the entity will and will not do |
| 6 | **Autonomy** | Illustrative modes: independent cooperation, negotiated obligation, limited directed service, explicitly constrained control. **Descriptive, not universal states** |
| 7 | **Control** | Commands permitted, who may issue them, communication, range, timing, conflicting instructions, refusal conditions, and the consequence of lost contact. **A summoned entity is not automatically omniscient or obedient** |
| 8 | **Consent** | Whether consent or negotiation is required by the game. A binding never erases identity, knowledge, motivation or agency |
| 9 | **Persistence and duration** | Temporary presence (expires under its contract), a persistent entity (continues by its nature), or another stated form |
| 10 | Costs and upkeep | One-time cost, maintenance, binding cost, operating resources, **when upkeep is due and what a missed one causes**; any amount is a profile value the owner approves |
| 11 | Number and duration limits | **Game values** stated as limits; the shared command limit (section 3) always applies on top |
| 12 | **Termination** | Section 5 |

A **group of interchangeable manifestations** may use a collective record only where **individual exceptions and resources remain traceable** ([NPCs E10.4](../Game%20Master/NPCs.md#e104-groups-e10-m1-d03-rd-004-topic-45-binding-clarification-8)).

## 5. Termination (E08-M1-D03, binding clarification 10)

**A contract that does not state its termination is incomplete and unavailable.** The contract states, **for each cause**, what happens:

| Cause | The contract states the outcome |
|---|---|
| **Voluntary dismissal** | By the director, by the entity |
| **Duration expiry** | |
| **Failed maintenance or missed upkeep** | |
| **Director incapacitated or lost** | |
| **Loss of binding or broken terms** | |
| **Number beyond the shared limit** | What the surplus entities do (section 3, rule 3) |
| **Entity incapacitated or destroyed** | |
| **Counteraction** | By the effect that names the source (Divine and Supernatural Abilities section 6) |

**The outcome is chosen from the contract's own approved list** and is **one of: dismissal, return, dissolution, release, continued independent existence, or another approved outcome** the game's profile states. **Ending control is not necessarily dismissal, and dismissal is not necessarily destruction.**

**A terminated entity is not universally converted into an independent NPC.** Becoming an independent NPC under the GM is **one possible outcome**, available only where the contract states it; and then the entity is **not automatically hostile** and requires no new roll.

**Whatever the outcome, these are preserved:**

- **Injuries stay.** A being keeps the harm it took. A being called again **does not return to full Health.**
- **Resource expenditure stays.** Repeated calling **never resupplies** lost resources, equipment, carried objects or obligations; they **follow the contract** on departure or return. **No free healing, no duplication and no removal of persistent consequences** through repeated summoning.
- Follower, faction and morale rules apply where the relationship is autonomous or negotiated (RD-015 item 13); they are **not** automatically imposed on a mindless temporary manifestation.

## 6. Identity: restored, copied or transferred (E08-M1-D02)

**There is no universal answer and no method on by default.** Each method that restores, copies, transfers, binds or reanimates a character (resurrection, copying, mind transfer, reanimation) **states before play**:

1. whether the result is **the same person**;
2. **who plays them**;
3. **what is kept** (memories, possessions, advancement, standing, injuries, obligations); and
4. that **the player agrees**.

**A copy never doubles possessions, advancement or standing** (a possession, a rank or a credit exists once). Applies to divine restoration (E06) and augmentation (E15) when they reach it. A method written without these four statements is unavailable.

## 7. Transformation (RD-016)

A character's or creature's **change of form** is written as an **E03 ability record** whose **Effect** states what changes (body, abilities, size, needs under the species rules, equipment worn or merged) and what does not, **duration, maintenance and termination**, and what happens to injuries, resources and equipment when the form ends. It gives **no extra action, no extra reaction and no bypass** of anything not named; the result's capabilities are the E01 physiology profile or the creature record of the new form, within current limits; protection stays inside the cap of 3. **Transformation methods and their balance belong to E08-M2** and are not developed here.

## 8. Records and sheets

A director's sheet carries, only where entities are used, the entities currently directed (by name) and their contract references. The [Entity contract template](../Templates/ENTITY-CONTRACT.md) carries the record.

## 9. Examples (non-normative; they approve nothing)

*[game value] marks something a game would supply.*

1. **A guardian summoned for a fight.** Terms: protects the summoner; autonomy: limited directed service; termination: dissolves at duration expiry (dissolution). It counts toward the command limit while directed.
2. **An independent guide.** Autonomy: negotiated obligation; the GM runs it from its own objectives; **it does not count** only because the character does not direct it. If the character begins directing its actions in an encounter, **it counts.**
3. **A bound spirit whose binding is broken.** The contract says: the entity is **released** and departs; nothing converts it to an NPC.
4. **Third summon beyond the limit.** The director directs two beings (limit 2 at PRE 50); the third acts under its contract's autonomy, not under the director's control.
5. **A copy of a character.** Method states: not the same person; played by the original's player with agreement; possessions and standing stay with the original only.
6. **A being returned and called again.** It keeps the injury it left with.

## 10. Scenario tests that must remain true

1. One command limit applies to helpers, summoned beings and companions alike.
2. An entity directed by the player counts however it is classified; "independent" cannot circumvent the limit.
3. Directing takes no extra action and no other NPC's turn.
4. A contract without a termination statement is unavailable; termination is never universally an independent NPC.
5. Injuries and resource expenditure survive dismissal, return and re-summoning.
6. No identity method is on by default; a copy never doubles possessions.
7. No control roll exists.

## 11. Open items

| # | Item | Owner |
|---|---|---|
| 1 | Every entity, method, limit value and termination outcome list is written by a game and approved there | Games; owner |
| 2 | **Part 2, summoning, binding and transformation methods (E08-M2)** | E08-M2 |
| 3 | Calibration and playtesting of the command limit with several entities | Closing calibration and playtest work (FEX-40) |
