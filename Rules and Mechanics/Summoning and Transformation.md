# Summoning and Transformation

**Status of this file.** Part 1, the shared control rule and entity contract (E08-M1), is **implemented on 2026-12-24, independently verified by Atlas (including three targeted corrections at `72f1857`) and formally accepted by the owner on 2026-12-25 (CF-220). Calibration, human playtesting, paper-play usability and final release acceptance remain outstanding.** Approval authority: owner decisions E08-M1-D01 to D03 (Option A each, CF-205 to CF-207), binding clarifications 10 and 11, within the Wave 4 approval CF-195, released 2026-12-24 (CF-218), and the approved research decisions RD-015 (summoning and binding) and RD-016 (transformation). Dependencies met: E01-M1, E03-M1 and E10-M1 (accepted). **Part 2, summoning, binding and transformation methods (E08-M2), is implemented and self-verified on 2026-12-25** under owner decisions E08-M2-D01 to D03 (Option A each, CF-225 to CF-227) and binding clarification 17, within the Wave 5 approval CF-221; **independently verified by Atlas and formally accepted by the owner on 2026-12-25 (CF-290); calibration, human playtesting, paper-play usability and final release acceptance remain outstanding.** Dependencies met: E01-M1, E04-M1 and E08-M1 (accepted).

**What this file is.** One optional module that says **how a being a character directs is controlled, limited and ended, and what happens to identity when someone is restored, copied or transferred**. Part 1 defines the control rule and identity; Part 2 defines how a method and a form are written. It defines **no entity, no method, no form, no number and no catalogue.** The only numbers in this file are existing rules it cites.

**Classification.** Framework: owner-approved decisions. Calibration and human playtesting are **outstanding** and mandatory before final mechanical acceptance. Nothing here approves a method, an entity, an exception or a number.

**Fixed principles.** D100 and D20 remain the primary dice. Skills remain the core. Play stays theater of the mind. Bookkeeping stays minimal. Everything works on paper. The module adds **no die, control roll, minion engine, pool, action category or software.**

---

# Part 1. The shared control rule and entity contract (E08-M1)

## 1. Scope and ownership

E08-M1 owns: the **entity contract**; how the one **shared command limit** applies to entities (the limit itself, max(1, floor(PRE / 25)), is owned by Factions and Followers F23A, OD-29, and is not restated as a new value here); **termination** of a contract; and **identity** when a character is restored, copied or transferred. It does **not** own: how a being is summoned, bound or transformed (E08-M2), creatures ([NPCs, E10-M1 and E10-M2](../Game%20Master/NPCs.md)), followers and hirelings ([Factions and Followers](Factions%20and%20Followers.md)), the ability record ([Abilities and Talents](Abilities%20and%20Talents.md)) or the action budget ([Time and Actions](Time%20and%20Actions.md)).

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

A character's or creature's **change of form** is written as an **E03 ability record** whose **Effect** states what changes (body, abilities, size, needs under the species rules, equipment worn or merged) and what does not, **duration, maintenance and termination**, and what happens to injuries, resources and equipment when the form ends. It gives **no extra action, no extra reaction and no bypass** of anything not named; the result's capabilities are the E01 physiology profile or the creature record of the new form, within current limits; protection stays inside the cap of 3. **Transformation methods and forms are written under Part 2 of this file (E08-M2).**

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
| 2 | Part 2, summoning, binding and transformation methods (E08-M2): done, sections 12 to 21 | Done (awaiting verification) |
| 3 | Calibration and playtesting of the command limit with several entities | Closing calibration and playtest work (FEX-40) |

---

# Part 2. Methods and forms (E08-M2)

**Authority.** Owner decisions E08-M2-D01 (methods and unwilling beings, CF-225), D02 (the form record, CF-226) and D03 (Health when a form changes the maximum, CF-227), binding clarification 17 (transformation and character continuity), and the E08-M1 decisions it applies directly (CF-205 to CF-207, clarifications 10 and 11), within the Wave 5 approval CF-221 of 2026-12-25. It adds **no die, control roll, binding roll, minion engine, pool, form catalogue, attribute number, action category or extra action.** Every number it mentions is an existing rule.

## 12. Scope and ownership

Part 2 owns: how a **method** (summoning, binding, reanimation, calling) is written; how an **unwilling being** resists; the **form record**; what **carries across** a change of form; **maximum and current Health and Stamina** when a form changes; and **restoring the original form**. It does **not** own: the shared command limit, the entity contract, termination and identity (Part 1); the ability record ([Abilities and Talents](Abilities%20and%20Talents.md)); species and physiology ([Species and Physiology](Species%20and%20Physiology.md)); creature records ([NPCs E10](../Game%20Master/NPCs.md#e101-record-tiers-rd-004-topic-43)); psychic effects and consent ([Psychic Abilities](Psychic%20Abilities.md)); or injury and recovery ([Injuries and Recovery](Injuries%20and%20Recovery.md)).

## 13. Methods (E08-M2-D01)

**No method is on by default.** Each method (**summoning**, **binding**, **reanimation**, **calling**, or another the game's profile names) is an **E03 ability record** whose **Effect names the contract of Part 1** (section 4): **consent, autonomy, persistence, duration and termination**. A method that does not name them is unavailable (Abilities and Talents section 10.3). A method states, in its existing fields:

| What the method states | Where |
|---|---|
| The **kind** (summoning, binding, reanimation, calling) and the source label | Category and Description (Divine and Supernatural Abilities section 6) |
| What may be brought or bound (a being's kind, never an individual by name unless the record names it) | Prerequisites and Effect |
| **Consent**: whether the being must agree, and what a refusal causes | The contract, field 8 |
| **Autonomy, persistence, duration and termination** | The contract, fields 6, 9 and 12 |
| **Costs and upkeep**, preparation, materials | Costs (Magic section 7); a ritual where the method is long (Rituals and Enchantment Part 1) |
| **Resistance**, if the being is unwilling | Section 13.2 |
| **Interruption** and the result of failure | Interruption entry; **a failed arrival creates no hostile entity by itself** (section 4, field 3) |

1. **The shared command limit applies.** A being under effective player tactical control **counts toward the one limit** (section 3), however the method labels it. A method never adds an exemption, never gives a free action and never gives a shared reaction or initiative exception.
2. **An unwilling being resists with the record's named procedure from the shared resistance extension** (Abilities and Talents section 10.5): the **procedure**, the **governing attribute** and the **outcome determination**. These are not interchangeable at the GM's discretion. **There is no general binding roll** and no second resistance engine.
3. **Binding never applies to a player character without the Psychology consent route** (section 13.4).
4. **Reanimation uses the identity answer of Part 1 section 6.** The method states the four statements (same person or not, who plays the being, what is kept, that the player agrees where the being is a player character). A reanimated being keeps the injuries and conditions of the body as the record states; it is not restored to full Health.
5. **Repeated calling never resupplies** (section 5): a being called again returns with the injuries and expenditure it left with.
6. **Calling and summoning are not creation.** A method does not make something that already exists exist twice; a copy follows section 6 (a copy never doubles possessions, advancement or standing).

## 14. The psychic consent safeguards (integration with E07-M1)

A method that binds, bargains with, controls or transforms a **player character** is written under the **same safeguards** as a psychic effect on a player character ([Psychic Abilities section 4](Psychic%20Abilities.md#4-what-a-psychic-effect-may-do-to-a-player-character-e07-m1-d02)):

1. **Willing or unwilling is stated before play.** A willing player character is affected as the record states. **Willing contact removes the resistance step, not the effect's own resolution** (Psychic Abilities section 3).
2. **A method never decides a player's actions or beliefs.** It may impose a condition, a restriction, a form or a complication within the existing rules; the player decides what the character does. **Control of a character's actions exists only under an explicit owner-approved profile, negotiated under the Psychology rules** with the **player's agreement**, a **review date** and **no forced play**.
3. **A lasting binding or form change** that burdens a character over time is an **affliction record** under the Psychology persistent-condition procedure (Psychology section 8; Alchemy, Curses and Corruption section 8 where it is a curse). **One cause is charged once**: stress or an affliction, not both.
4. **A form's mental traits** (instinct, appetite, a creature's temperament) are **descriptions the player may play**, never mechanics that take decisions away. Where a form forbids a thing physically, section 15 handles it as a physical restriction; where it merely suggests, the player decides.
5. **Withdrawal.** A player may ask to end a binding or form that is causing harm at the table; the contract's termination (section 5) states the outcome, and the review date of the agreement applies.

## 15. The form record (E08-M2-D02, binding clarification 17)

A form is written as a **differences-only record**, like a species profile ([Species and Physiology section 18](Species%20and%20Physiology.md)): it states **only what differs** from the character's own record, as **temporary Modifiers on the existing Base and Modifier record** (Attributes: Base is permanent, Modifier temporary, Effective is their sum). The Base never changes by transformation. A form is an **E03 ability record** (Part 1 section 7) and states:

1. **Attributes, movement, senses, natural attacks and protection that differ,** as temporary Modifiers or as the form's creature-record entries. Natural attacks use the **four existing harm profiles** with no fifth profile and no size bonus; protection stays inside the **cap of 3**.
2. **What carries across.** **Learned skills, competencies, languages and memories carry across unless the record says otherwise.** The record **distinguishes retained knowledge from physical capability**: the character still knows how to do a thing, but **can do it only if the form physically allows it**. A skill that needs hands, speech or fine manipulation is **not usable** in a form without them, and the record names such restrictions. Retained knowledge never restores a capability the form lacks, and a capability the form adds is not a learned skill.
3. **Physical restrictions.** What the form cannot do (speak, grasp, use tools, fit through a space) and what it can only do differently.
4. **Equipment compatibility and accessibility.** What happens to **worn and carried equipment** (it falls away, merges, stays worn, is carried but **inaccessible**), whether it can be used in the form, and whether the form can wear or carry what it needs. Equipment never duplicates or disappears: it returns as the record states.
5. **Attribute limits.** **Temporary transformation cannot circumvent player-character attribute limits** (creation limits inside the existing range, and the natural advancement ceiling of 100, Attributes and Species and Physiology). A form's Modifiers may not push a player character's Effective attribute past the player-character limit unless the game's profile writes an **approved exception**; **attributes above 100 belong to creature records only** (NPCs E10.10), and a form that borrows a creature record's values is **capped at the player-character limit** for a player character unless an owner-approved exception says otherwise. Final D100 targets stay clamped to 1 through 99 (Resolution).
6. **Approved exceptions** the form needs, each written in the game's profile and owner approved. None is approved here.
7. **Changes to maximum Health and Stamina** (section 16) and **how the change takes effect**: the change takes **the action the record states** and **gives no extra action**.
8. **Duration, maintenance and termination** (Abilities and Talents section 8) and what happens to injuries, conditions, resources and equipment when the form ends (section 17).

**The 350-point creation total is a creation rule** (Attributes) and **does not apply to a temporary form**; a form is never built from points. The Foundation supplies **no form catalogue** and no list of forms.

## 16. Health and Stamina when a form changes the maximum (E08-M2-D03)

1. **Maximum Health is recalculated from the form's Effective attributes** by the existing formula, **max(1, floor((STR + CON) / 10))**, and **maximum Stamina by the existing formula**, **floor((CON + WIL) / 2)** (Attributes). For a creature-record form the creature's own formulas are unchanged (NPCs E10.10).
2. **Current Health and current Stamina never rise on the change.** If the new maximum is **lower**, the current value **clamps downward** to it, as in Injuries and Recovery (a maximum change clamps current down and never refills). If the new maximum is **higher**, **the current value stays where it was**.
3. **Reverting recalculates again with no refill.** The maximum returns to the original value, **the current value stays**, and a value clamped downward during the form **does not return**: a round trip never heals and never harms beyond the clamp.
4. **Injuries, conditions and spent Stamina stay** through every change. **Healing happens only by recovery or a healing effect** (Injuries and Recovery; Magic section 9: healing restores HP only and an injury remains).
5. **No fraction rule exists.** The Foundation does not scale current Health in proportion to the new maximum.
6. **Injury while in a form** is recorded as ordinary injury; severity is by harm before the HP clamp, as always. If the form ends while the character has injuries, they remain.

## 17. Restoring the original form (binding clarification 17)

1. **Restoring the original form preserves** the **applicable injuries, conditions and resource expenditure.** Nothing is refilled, healed or reset by reverting.
2. **Equipment returns as the record states** and is never duplicated or lost by a change; where the record says an item was merged or carried, it returns with the condition it had.
3. **A form that ends abnormally** (the host dies, the effect is counteracted by an effect that **names the source**, maintenance fails) follows the termination outcomes (section 5): the character returns to the original form with the injuries the form took, as the record states, never with a free recovery.
4. **Changing form repeatedly never resupplies resources**, never repeats a one-time benefit, and never gives a free action. **A change of form gives no extra action** and takes the action the record states.
5. **Identity** is unchanged by a temporary form: the character remains the same person. A **permanent** change, a copy or a transfer of identity uses Part 1 section 6.

## 18. Records and sheets (Part 2)

The character's sheet carries the forms the character may take (by name, with a reference to the form record), the **current form** if any, and the injuries and conditions recorded as ordinary. The [Form record template](../Templates/FORM-RECORD.md) carries the differences-only record; the [Entity contract template](../Templates/ENTITY-CONTRACT.md) carries the contract of a method. A character with no forms carries nothing.

## 19. Examples (non-normative; they approve nothing)

*[game value] marks something a game would supply.*

1. **A shape-changing character.** The form record lists Modifiers to STR and DEX as temporary values [game value], no hands, no speech, carried equipment inaccessible. The character knows how to pick a lock but cannot in this form. Maximum Health recalculates; current Health stays.
2. **A round trip.** A character with 4 current Health and a higher maximum takes the form (maximum goes up, current stays 4), then reverts (maximum returns, current stays 4); no healing. If the form's maximum had been lower, current would have clamped and **stayed clamped**.
3. **Limits.** A form borrowing a creature's STR above 100: for a player character it is capped at the player-character limit unless the profile writes an approved exception.
4. **A binding of an unwilling spirit.** The method names the contract, the resistance procedure (opposed, WIL), and termination (release). The spirit counts toward the command limit while directed.
5. **A binding proposed for a player character.** Not applied until the player agrees under the Psychology route; a review date is set; no forced play.
6. **Reanimation.** The method states the four identity statements; the body's injuries remain; the being is not at full Health.
7. **Repeated calling.** A being returned with an injury is called again and still has it.

## 20. Scenario tests that must remain true

1. No method is on by default; a method that does not name consent, autonomy, persistence, duration and termination is unavailable.
2. An unwilling being resists with the record's named procedure; no general binding roll exists.
3. A method never decides a player's actions; control needs an approved profile, agreement, a review date and no forced play.
4. A form is a differences-only record on Base and Modifier; Base never changes.
5. Learned knowledge carries, physical capability does not unless the form allows it; equipment returns as the record states.
6. A temporary form never raises a player character past the player-character limit without an approved exception.
7. Current Health and Stamina never rise on a change; a round trip never heals; injuries and conditions stay.
8. Restoring the original form preserves injuries, conditions and resource expenditure; repeated calling never resupplies.
9. The command limit applies to every method and gives no extra action.

## 21. Open items (Part 2)

| # | Item | Owner |
|---|---|---|
| 1 | Every method, form, exception and termination list is written by a game and approved there | Games; owner |
| 2 | Calibration and playtesting of forms and the command limit with several entities | Closing calibration and playtest work (FEX-40) |
