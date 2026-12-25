# Technology

**Status of this file.** Part 1, technology levels, the device record and power (E14-M1), is **implemented on 2026-12-24, independently verified by Atlas (including three targeted corrections at `72f1857`) and formally accepted by the owner on 2026-12-25 (CF-220). Calibration, human playtesting, paper-play usability and final release acceptance remain outstanding.** Approval authority: owner decisions E14-M1-D01 and D02 (Option A each, CF-213 and CF-214), binding clarification 13, within the Wave 4 approval CF-195, released 2026-12-24 (CF-218), and the approved research decision RD-022 (operator versus equipment resources). Dependencies met: E01-M1 and E16-M1 (accepted). **Part 2, robots and AI as records, virtual scenes, protective fields and device-assisted checks (E14-M2), is implemented and self-verified on 2026-12-25** under owner decisions E14-M2-D01 to D04 (Option A each, CF-234 to CF-237) and binding clarification 20, within the Wave 5 approval CF-221; **independently verified by Atlas and formally accepted by the owner on 2026-12-25 (CF-290); calibration, human playtesting, paper-play usability and final release acceptance remain outstanding.** Dependencies met: E03-M1, E08-M1, E10-M1 and E14-M1 (accepted).

**What this file is.** One optional module that says **what a technology level is, how a device is recorded, and how power is supplied and spent**. Part 1 defines levels, devices and power; Part 2 defines how robots and AI, virtual scenes, protective fields and device-assisted checks are written. It defines **no technology, device, robot, AI, scene, field, level scale, energy unit, catalogue or number.** The only numbers in this file are existing rules it cites.

**Classification.** Framework: owner-approved decisions. Calibration and human playtesting are **outstanding** and mandatory before final mechanical acceptance. Nothing here approves a device, a power value or an exception.

**Fixed principles.** D100 and D20 remain the primary dice. Skills remain the core. Play stays theater of the mind. Bookkeeping stays minimal. Everything works on paper and **no software is ever required.** The module adds **no die, universal power unit, currency, level, track, action category or software.**

---

# Part 1. Technology levels, devices and power (E14-M1)

## 1. Scope and ownership

E14-M1 owns: the meaning of a **technology level**; the **device record**; the **power source record**; and the **shared-power rules**. It does **not** own: the equipment, inventory and crafting records ([Inventory Rules](Inventory%20Rules.md), [Crafting](Crafting.md)), the item design method and shields ([Equipment Design](Equipment%20Design.md)), the ability record ([Abilities and Talents](Abilities%20and%20Talents.md)), availability, economy and supply settings ([Campaign Profiles](Campaign%20Profiles.md), CF-027, CF-044) or robots, AI, virtual scenes, protective fields and device-assisted checks (E14-M2).

## 2. Module status and switching

**Elective, off by default, available in every preset** (Optional Rules row **E14-TECH**). A game with no advanced technology uses its ordinary equipment and has no device, power or level field. Disabling talents or disadvantages never disables this module.

## 3. What a technology level is (E14-M1-D01)

**A technology level is a descriptive profile label** for what exists in a setting (for example "pre-industrial", "industrial", "orbital", or a game's own word). **A game may use no level, one level or mixed levels by region.**

- **A level never overrides availability, economy or supply settings** (CF-044): whether an item is available, what it costs and how it is supplied are separate, independent domain selections (Campaign Profiles).
- **The Foundation supplies no numbered scale** and no list of what each level contains; a game states its levels and what each contains.
- A level label is a note on a setting, region or item; it grants no modifier and no ability.

## 4. The device record (E14-M1-D02)

**A device is an item record whose function is an E03 ability record** where it does something beyond ordinary use. **Ordinary equipment remains an ordinary item record where no ability record is needed** (binding clarification 13): a lamp, a tool or a radio whose use is the ordinary rules needs no ability record and no device record.

| Record | Carries |
|---|---|
| **Item record** ([Inventory Rules section 3](Inventory%20Rules.md)) | Identity, category, mass, condition (Usable, Degraded, Unusable), requirements, compatibility, **resource consumption**, maintenance, reference value, availability |
| **Ability record** (E03) | What the device does: activation, action cost, effect, duration, resistance statements, interactions, restrictions |
| **Technology level (optional)** | A descriptive label (section 3) |

The method for writing a new device is the item-design method of [Equipment Design](Equipment%20Design.md): compare with the nearest existing entry, stay inside existing limits (protection 0 to 3 and the cap of 3, four harm profiles), no extra action or reaction. **A device never gives an extra action; operator and device actions stay distinct** (RD-022 item 8).

## 5. The power source record (E14-M1-D02, binding clarification 13)

A **power source** is a **record** that states **its capacity and who draws on it.** It is held **at the supplying asset**. **The Foundation approves no universal energy unit:** amounts are **game values** in units the game states.

**Three kinds of power arrangement are supported:**

| Arrangement | Rule |
|---|---|
| **Independent** | A device carries its own source (a charge, a cell, a fuel tank). Expenditure is recorded at that source |
| **Replaceable** | A source may be removed and replaced (a cell swapped, a tank refilled). The new source has **its own** capacity and current quantity; **removing a source does not carry its charge to another** |
| **Shared** | One source supplies several devices (a generator feeding three devices is **one reserve, recorded once**). Each device draws against that **one actual reserve** |

**Rules for every arrangement.**

1. **Expenditure is recorded against the actual supplying source** (RD-022 items 4 and 5): no device keeps a private copy of the reserve, and **no duplicate depletion check** is made for the same consumption.
2. **Transfer, disconnection and reconnection never duplicate or replenish resources.** Moving a source to another device moves what it has; disconnecting does not refill it; reconnecting does not restore what was spent; copying a record does not copy the charge.
3. **Several operators do not multiply consumption** unless their actual use causes it. One operator using several devices pays only distinct applicable personal costs.
4. **Operator and equipment resources stay distinct** (RD-022 items 1 and 2): a successful operator check does not supply missing power; a fully powered device does not confer training.
5. **Depleted is not broken, and damaged is not empty** (RD-022 item 7): depletion and condition are separate. A depleted device is simply unpowered until resupplied; a damaged device keeps its charge.
6. **Replenishment, repair, replacement and transfer use existing inventory and crafting procedures** (F17, F21). **No self-sustaining loops:** a recharge needs a defined source and cost, and there is no automatic refill on transfer.
7. **When one prerequisite fails while others remain**, the record states the consequence: an operator may remain capable while the equipment is disabled; a device functions only while its power, its condition and its operator requirement are met.
8. **Reuse the existing accounting.** Use F17 inventory and RDA exact, fixed or abstract tracking as appropriate and proportionate (RD-022 item 4); reserve and consume at the boundaries the record states.

## 6. Records and sheets

The sheet carries a device as an inventory line, with its source (by name) and the **current** quantity at the **supplying asset**; a shared reserve is written **once** at the asset that supplies it. A character with no devices carries nothing. The [Device template](../Templates/DEVICE.md) carries the record.

## 7. Examples (non-normative; they approve nothing)

*[game value] marks something a game would supply.*

1. **No levels.** A game states none; ordinary equipment is ordinary.
2. **Mixed levels by region.** Region A's label is "industrial", region B's "orbital"; availability and prices are set separately.
3. **Independent power.** A handheld device with its own cell: spending is recorded at the cell. The operator's check does not supply a missing charge.
4. **Shared power.** One generator feeds a pump, a lamp and a lock: one reserve at the generator. Two operators using the lamp do not double its draw.
5. **Replaceable power.** The cell from the lamp is moved to the lock: it brings only what it has. Reconnecting the old one does not restore anything.
6. **Depleted, not broken.** A device with an empty source works again when a source is supplied; a damaged device with a full source is Degraded.
7. **Ordinary equipment.** A rope, a knife or a candle: item records only, no ability record.

## 8. Scenario tests that must remain true

1. A technology level never changes availability, economy or supply.
2. No universal energy unit and no numbered scale exist.
3. A shared reserve is one record; no duplicate copy exists.
4. Transfer, disconnection and reconnection never duplicate or replenish anything.
5. Depleted is not broken and damaged is not empty.
6. Operator resources and equipment resources are distinct.
7. A device gives no extra action; ordinary equipment needs no ability record.

## 9. Open items

| # | Item | Owner |
|---|---|---|
| 1 | Every technology level, device, power source and amount is written by a game and approved there | Games; owner |
| 2 | Part 2, robots and AI, virtual scenes, protective fields and device-assisted checks (E14-M2): done, sections 10 to 19 | Done (awaiting verification) |
| 3 | Cybernetics and augmentation (E15) uses these records | E15 |
| 4 | Calibration and playtesting | Closing calibration and playtest work (FEX-40) |

---

# Part 2. Robots and AI, virtual scenes, protective fields and device-assisted checks (E14-M2)

**Authority.** Owner decisions E14-M2-D01 (robots and AI, CF-234), D02 (virtual scenes, CF-235), D03 (protective fields, CF-236) and D04 (device-assisted checks, CF-237), and binding clarification 20 (artificial intelligence and virtual environments), within the Wave 5 approval CF-221 of 2026-12-25. It applies directly: the shared command limit and entity contract (E08-M1), identity after copying (E08-M1-D02), creature records (E10-M1, E10-M2), shields and the one reaction (E16-M1, clarification 9), the protection cap of 3, and the shared power rules of Part 1 (clarification 13). It adds **no die, second Health pool, machine damage model, field layer, bonus table, action category, extra action or software requirement.** Every number it mentions is an existing rule.

## 10. Scope and ownership

Part 2 owns: how a **robot or artificial intelligence** is recorded; how a **virtual scene** is contracted; how a **protective field** works; and how a **device assists a check**. It does **not** own: creature and NPC records ([NPCs E10](../Game%20Master/NPCs.md#e101-record-tiers-rd-004-topic-43)); the entity contract and command limit ([Summoning and Transformation](Summoning%20and%20Transformation.md)); repair ([Crafting](Crafting.md), F21); shields and the one reaction ([Equipment Design section 5](Equipment%20Design.md)); the ability record ([Abilities and Talents](Abilities%20and%20Talents.md)); cybernetics and augmentation (E15, [Augmentation](Augmentation.md)); or the Part 1 device and power records.

## 11. Robots and AI (E14-M2-D01, binding clarification 20)

**A robot or an artificial intelligence is an E10 creature or NPC record** (a construct record; E10.1 tiers), with **E03 ability records for any special function** (balance-reviewed, Abilities and Talents section 13). There is **no separate machine record and no separate damage model.** Constructs and other non-living creatures use the same record with an E01 physiology profile (NPCs E10.1).

**Autonomous entity or ordinary automated equipment.** Binding clarification 20 distinguishes them:

| Is | When | Recorded as |
|---|---|---|
| **Ordinary automated equipment** | It performs a function without an operator's continuous input (an automatic door, a thermostat, a timed lock, an autopilot following a set course) but **does not decide for itself what to do from motives of its own** | An **item record, and an E03 ability record where its function needs one** (section 4 of Part 1). **Automation alone does not require an NPC record.** It is not counted toward the command limit and has no turn |
| **An autonomous entity** | It **chooses what to do** from objectives, preferences or motives the GM runs, or a player directs it as a being | An **E10 creature or NPC record**, plus the **entity contract** of Summoning and Transformation section 4 where it is directed, bound, built or called |

1. **A being under player control counts toward the shared command limit**, whatever it is made of (clarification 11, Summoning and Transformation section 3). **A robot or AI that a character directs counts.** An AI that acts from its own motives under the GM does not. A robot that is **part of a device the operator controls** (a remote tool the operator moves) is equipment, not a directed being, and gives the operator no extra action.
2. **Autonomy and consent follow the E08-M1 contract**: terms, autonomy, control, consent, persistence, duration, termination. A **robot or AI that is a player character or a significant NPC** is a character like any other: it has attributes, records and consent. **Software is never required** to run it; the record is paper.
3. **Repair uses F21** (Crafting; Equipment Design section 8). An ordinary successful repair restores one condition step of the device or the body. **Any construct repair outside F21** (self-repair, regeneration, rebuilding after destruction) **needs an approved profile** (Injuries and Recovery: construct reconstruction is an optional construct module). A construct's maximum Health and recovery follow its species profile (Species and Physiology); **no automatic healing exists.**
4. **Power.** A robot's power source is recorded at its supplying asset (Part 1 section 5): independent, replaceable or shared; **depleted is not broken**; transfer never replenishes. Operator and equipment resources stay distinct.
5. **Copying, restoring or transferring an AI** is an identity method (Summoning and Transformation section 6): the four statements are made before play, **a copy never doubles possessions, advancement or standing**, and no method is on by default.
6. **Morale, groups and threat** follow NPCs E10.4, E10.5 and Game Master Rules E17-M1 as for any creature; an AI has **no special morale statistic** and no extra action.
7. **Hacking, jamming and control by another party** is an effect as any other: an E03 record with its three resistance statements (Abilities and Talents section 10.5); control of a **player character's** actions is never decided by it (Psychic Abilities section 4 and Summoning and Transformation section 14 apply to any control of a player character).
8. **No special harm engine.** A robot's natural attacks use the four harm profiles; protection stays inside the cap of 3; **harm beyond Extreme or an action exception needs an owner-approved profile exception** (NPCs E10.12).

## 12. Virtual scenes (E14-M2-D02, binding clarification 20)

A **virtual scene** is a place or experience whose events are generated by a device or system (a simulation, a shared dream-like environment, a remote presence). It is written as **one scene contract** that states:

| The scene contract states | Content |
|---|---|
| **What carries in** | Knowledge, skills, items and conditions the participant brings; which of them work inside |
| **What reaches the real body** | **Which harm and which conditions reach the participant's real body**, and which do not. **Nothing else applies**: unstated harm is not real |
| **Persistence** | **The persistence of information, conditions, resources and virtual assets**: what is kept after leaving (memories, learned information, conditions), what is not, and what exists only inside |
| **Virtual assets** | Whether items and standing gained inside persist outside, and what they are outside; **a virtual asset never duplicates a real possession** and is real only as the contract says |
| **How it ends** | Exit, disconnection, ejection, interruption and what each leaves |
| **Consent** | The participant's agreement, and the right to leave; if the scene touches the mind, the psychic safeguards apply (Summoning and Transformation section 14) |

1. **There is no second Health pool and no second record.** A participant has **one** Health and **one** set of resources. Harm that the contract says reaches the body is applied once through the existing harm rules; harm it does not reach is narrative.
2. **A resource spent is spent once.** Spending inside a scene spends the real resource when the contract says the resource is real; **it is never spent twice and never refunded because the scene ended.**
3. **Entering, exiting or reconnecting never duplicates resources, resets consequences or grants additional actions** (binding clarification 20). A character who leaves and returns resumes with what the contract preserves; **reconnecting gives no free recovery**, no new actions beyond the participant's own, and no second use of a one-time benefit.
4. **Exit follows the contract and never heals.** A scene that ends cleanly restores nothing unless the contract's persistence says a condition does not carry; injuries that reached the real body stay. **Healing is only by recovery or a healing effect** (Injuries and Recovery).
5. **Time.** The contract states how scene time relates to real time (the GM keeps the F11 clock accordingly); **a scene never gives a free rest** unless it says what rest is, in the contract.
6. **Several participants** share the one contract; each has their own record; **no participant gains an extra action** from the scene.
7. **The contract is reused** wherever the scene appears. Other uses of virtual or dream-like places (Area 15, supplementary) reuse the same contract (SUP-5): they add no second form.
8. **A scene run by an AI** follows section 11: the AI is a record; the scene is a contract; neither gives a free action.
9. **No software is required.** The contract is a short written record; the GM adjudicates the scene in theater of the mind.

## 13. Protective fields (E14-M2-D03)

A protective field is a **device effect that reduces harm** (or prevents exposure, section 13.6). It is **harm protection inside the cap of 3**, **never an extra layer**.

1. **Coverage and activation are stated** in the record: what it covers (a body, an area, a vehicle, in words), what it protects against, and its **activation requirements** (held, readied, a stated posture, a trigger).
2. **Passive and active are distinct, as for shields** (Equipment Design section 5): a field that **always protects** while powered is passive protection and uses **no action and no reaction**; a field that **must be raised** uses the character's **one existing reaction**, declared **before the roll** under the existing defense rules. It **never adds a reaction** and never gives an extra action.
3. **Power is drawn from the actual supplying source** (Part 1 section 5): a field keeps no private reserve; **a shared reserve is one record**. **Depleted means it stops protecting, not that it breaks**; damaged is not empty.
4. **Stacking.** A field's protection **stacks with armor, shields and natural protection but the combined harm protection never exceeds 3** (Combat protection cap; Equipment Design section 4). Protection applies only to the harm types the record names.
5. **A value is a profile value** inside **0 to 3** supplied by the game and **owner approved**; the Foundation supplies none. A field gives **no unrelated immunity**.
6. **A field that keeps exposure from happening at all** (an isolation field, a sealed barrier) is **prevention of exposure**, not harm protection, and **is not counted against the cap of 3** (Environment Profiles section 5, binding clarification 19). The field's record **states which it is**; a field that does both states each effect and counts only the harm protection inside the cap.
7. **Counteraction** is by an effect that **names the source** (Divine and Supernatural Abilities section 6).

## 14. Device-assisted checks (E14-M2-D04)

A device may help a check in **only two ways**, the same ways E03-M2-D05 allows for a talent (Abilities and Talents section 18):

1. **It unlocks an access, permission or use**: a tool makes a task possible or a device lets a character try something otherwise out of reach (a scanner lets a character examine a thing the eye cannot).
2. **It carries a situational Modifier whose value is a game profile value approved by the owner**, within the existing stacking limits (Abilities and Talents section 9) and the penalty-channel rule (counted once).

**A device never waives an established skill, training or competency prerequisite.** A device's **permission** (way 1) opens an access, permission or use that would otherwise be physically or practically unavailable; it **does not** remove a prerequisite the rules already attach to the task. Therefore:

- **A device designed for ordinary untrained operation** (a door control, a lamp, a simple lock, a consumer appliance, a scanner whose operation is a plain button) **may be used by an untrained character where that particular operation has no established training prerequisite.** That is not an exception: the operation never required one. **An untrained operation is not equivalent to performing a skilled or restricted task**: the same device used to do something that **does** carry a prerequisite (reading a scan as a diagnosis, bypassing a security system, piloting) still requires that skill, training or competency.
- **A device cannot bypass an established competency prerequisite**, whatever its record states. A device record that purports to make a **prerequisite-bearing** task available to an untrained character is **a genuine exception**, and it **requires explicit owner approval under the existing ability and profile architecture** (the access, acquisition and prerequisite gates of Abilities and Talents section 12 and the game profile); until approved it is not available.
- **A device may carry an owner-approved situational Modifier** (way 2) under the existing stacking limits; **no modifier value is introduced here**.
- The device **adds no second check**, no automatic success, no extra action and no new modifier value. The Foundation supplies **no device bonus table**. **A device that fails or is depleted** simply does not assist; the character may still try the task by the ordinary rules where it is feasible.

## 15. Records and sheets (Part 2)

A **robot or AI** uses the [NPC or creature template](../Templates/NPC-OR-CREATURE.md) and the [Entity contract template](../Templates/ENTITY-CONTRACT.md) where it is directed. A **virtual scene** uses the [Scene contract template](../Templates/SCENE-CONTRACT.md). **Protective fields and device-assisted checks** use the [Device template](../Templates/DEVICE.md) (Part 1), whose Function field is an ability record. A character with none carries nothing.

## 16. Examples (non-normative; they approve nothing)

*[game value] marks something a game would supply.*

1. **An automatic door.** An item record; no NPC record; no turn; not counted toward the command limit.
2. **A companion robot that chooses its own actions.** A creature record plus an entity contract; directed by the player in a fight, it counts toward the command limit; no extra action.
3. **A ship's AI under the GM.** An NPC record; does not count; it acts from its own motives.
4. **Repairing a robot.** F21: one condition step; self-repair needs an approved profile.
5. **A training simulation.** A scene contract: skills carry in; harm does not reach the body; learned information persists; virtual items do not. Leaving gives no healing; reconnecting gives no free actions.
6. **A harmful scene.** The contract says harm reaches the body: applied once under the existing harm rules.
7. **A deflector field.** Harm protection [game value, within 0 to 3], raised with the one reaction; stacked with armor it never exceeds 3; depleted, it stops.
8. **A sealed suit's field.** Prevention of exposure: not counted against the cap of 3.
9. **A targeting aid.** Unlocks a use and carries a situational Modifier [game value] within stacking limits; it does not waive the skill prerequisite.

## 17. Scenario tests that must remain true

1. Automation alone requires no NPC record; an autonomous being is a creature or NPC record; a directed one counts toward the command limit.
2. Construct repair outside F21 needs an approved profile; no automatic healing.
3. A scene contract states carry-in, what reaches the body, persistence, virtual assets and ending; there is no second Health pool.
4. Entering, exiting or reconnecting never duplicates resources, resets consequences or grants actions; exit never heals.
5. A protective field is harm protection inside the cap of 3; an active field uses the one reaction; depleted is not broken.
6. Prevention of exposure by a field is not counted against the cap of 3.
7. A device never waives an established skill, training or competency prerequisite and adds no second check; no bonus table exists. An untrained character may operate a device for an operation that has no established prerequisite (not a skilled or restricted task); a device cannot bypass an established competency prerequisite; any genuine exception needs explicit owner approval.
8. Software is never required.

## 18. Interfaces

| Rule | Interface |
|---|---|
| Summoning and Transformation | Command limit, entity contract, identity (E08-M1) |
| NPCs E10 | Creature and NPC records, groups, morale, special abilities |
| Equipment Design | Shields, the one reaction, the cap of 3 |
| Environment Profiles | Prevention of exposure versus protection |
| Crafting | Repair (F21) |
| Abilities and Talents | Ability records, stacking, resistance |
| Psychic Abilities | Consent safeguards for any control of a player character |
| Information and World Activity Part 2 (SUP-2b) | Channel, network and research records refer to device and power records; technology label is not a level |

## 19. Open items (Part 2)

| # | Item | Owner |
|---|---|---|
| 1 | Every robot, AI, scene, field, device and modifier value is written by a game and approved there | Games; owner |
| 2 | Cybernetics and augmentation | E15-M1 ([Augmentation](Augmentation.md)) |
| 3 | Calibration and playtesting | Closing calibration and playtest work (FEX-40) |
