# Guide to the Module Sheets: Technology and Augmentation, Companions and Mounts, Species Profile

```
Aid: Guide to Module Sheets 8 to 10 · Technology and Augmentation; Companions and Mounts; Species Profile | Kind: guide
Audience: Player
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-2 (2026-12-25)
Controlling rules: CAN-070 Technology; CAN-077 Augmentation; CAN-074 Mounts and Companions; CAN-058 Species and Physiology; CAN-015 Inventory Rules; CAN-057 Abilities and Talents
Modules required: Technology and Augmentation; Companions and Mounts; Species Profile (each only where the campaign switches it on)
Status classes shown: Approved | Provisional ([PROVISIONAL])
This aid is derived. It is not rules authority.
```

**Not needed if the module is off.** Skip a section whose module is not switched on. The rules that apply to every module sheet are in the [first module guide](06-Module-Sheets-Abilities-Magic-Rituals.md). [Back to the guide index](README.md).

## Technology and Augmentation

A **device** is an inventory line with its source (by name) and the **current** quantity at the **supplying asset**; a shared reserve is written **once** at the asset that supplies it. **Augmentations** installed (by name) each carry their **condition**, **source of power** (by name) and any **maintenance due**. A character with none carries nothing. **Depleted is not broken; damaged is not empty:** power, condition and operator requirement are distinct. [Technology 6](../../../Rules%20and%20Mechanics/Technology.md#6-records-and-sheets) (`CAN-070#6-records-and-sheets`); [Augmentation 7](../../../Rules%20and%20Mechanics/Augmentation.md#7-records-and-sheets) (`CAN-077#7-records-and-sheets`).

### A. Devices (the page 3 inventory line is the item; this adds only the module facts)

**Device (page 3 item ID); Device record ID.**
- *What it is.* A device is an item record whose function is an ability record, **where it does something beyond ordinary use**. Ordinary equipment (a lamp, a tool, a radio used in the ordinary way) needs no ability or device record and no entry here.
- *Creation and in play.* The item line is on [page 3](03-Page-3-Equipment-and-Combat.md#a-carried-equipment); write only the module facts below. **A device never gives an extra action**; operator and device actions stay distinct.

**Operator prerequisite.**
- *What it is.* The skill, training or competency the record requires, or "ordinary untrained operation".
- *Rules.* **A device never waives an established skill, training or competency prerequisite.** A device designed for ordinary untrained operation (a door control, a lamp, a plain scanner) may be used by an untrained character where that operation has no training prerequisite; the same device used for something that does carry one needs the prerequisite. A device that purports to open a prerequisite-bearing task to an untrained character is an exception needing explicit owner approval; until approved it is not available. A device may help a check only by **unlocking an access, permission or use**, or by carrying an owner-approved situational Modifier within the existing stacking limits. There is no device bonus table, no second check and no automatic success.

**Power source (independent / replaceable / shared; name the source record); Current quantity (at the supplying asset only).**
- *What it is.* **Independent:** the device carries its own source. **Replaceable:** a source may be swapped; the new source has **its own** capacity and current quantity, and removing a source does not carry its charge to another. **Shared:** one source supplies several devices and is **one reserve, recorded once**.
- *In play.* Expenditure is recorded **against the actual supplying source**; no device keeps a private copy. Write only the **pointer** here. Transfer, disconnection and reconnection never duplicate or replenish; copying a record does not copy the charge. Several operators do not multiply consumption unless their actual use does. Replenishment, repair and replacement use the ordinary inventory and crafting procedures; there is no automatic refill and no self-sustaining loop. The amounts are game values in units the game states; the Foundation approves no universal energy unit. A device functions only while its power, its condition and its operator requirement are all met.
- *Rules.* [Technology 5](../../../Rules%20and%20Mechanics/Technology.md#5-the-power-source-record-e14-m1-d02-binding-clarification-13) (`CAN-070#5-the-power-source-record-e14-m1-d02-binding-clarification-13`).

**Condition: usable / degraded / unusable.** As in page 3 section A: changes only on an explicit wear event, with the effects the record states.

*Not written on this sheet.* Robots and AI use the NPC or creature record and the entity contract where directed; virtual scenes use the scene contract; protective fields and device-assisted checks use the Device record. A **protective field** is harm protection **inside the cap of 3**, never an extra layer; one that is always on uses no action or reaction, one that must be raised uses your one reaction declared before the roll; **depleted means it stops protecting, not that it breaks**. A field that prevents exposure from happening at all is exposure prevention, not harm protection, and is not counted against the cap; the record states which it is. [Technology 15](../../../Rules%20and%20Mechanics/Technology.md#15-records-and-sheets-part-2) (`CAN-070#15-records-and-sheets-part-2`); [13](../../../Rules%20and%20Mechanics/Technology.md#13-protective-fields-e14-m2-d03) (`CAN-070#13-protective-fields-e14-m2-d03`); [14](../../../Rules%20and%20Mechanics/Technology.md#14-device-assisted-checks-e14-m2-d04) (`CAN-070#14-device-assisted-checks-e14-m2-d04`).

### B. Augmentations installed

**Augmentation (name and record ID); Source label (powered, unpowered, biological, magical).**
- *What it is.* An item record whose **functions** are ability records where a function does something beyond ordinary use of the body or item. One record serves every kind of augmentation; the source label says which.
- *Kinds of function (each function states one).* **Restored natural functionality** (restores only the capabilities the record lists; **adds nothing**; restoring is not enhancing); **enhanced** functionality; **entirely new** functionality (both are ability records that pass the balance review); and **dependent on power or maintenance** (works only while powered, supplied or maintained). A function that is more than one kind is listed separately.
- *Creation.* Copy from the record. **Attribute effects are temporary Modifiers while it works** (write them in page 1's Modifier box with the source), never changes to Base; **Base attributes are the character's own**; a prosthesis that restores a natural ability adds nothing. An augmentation's Modifiers cannot raise a player character past the player-character limit (creation range; ceiling 100) without an approved exception, **named on the record**.
- *Rules.* [Augmentation 3](../../../Rules%20and%20Mechanics/Augmentation.md#3-the-augmentation-record-e15-m1-d02) (`CAN-077#3-the-augmentation-record-e15-m1-d02`).

**Condition; Source of power (name; the supplying asset holds the quantity); Maintenance due (date or interval).**
- *In play.* Condition uses usable / degraded / unusable; repair uses the crafting procedure (an ordinary successful repair restores one condition step). A power-dependent function **stops while the source is empty and resumes when supplied**; it never "loses charge" by being installed or removed. **Missed maintenance** has the effect the record states (an entry in condition), never a hidden roll. **Failure** applies the record's stated effect: no automatic Health loss and no failure number; a failure is a condition or a stated restriction. Where use is uncertain, the one governing resolution procedure of its activation applies. An augmentation used against its owner is an effect with its three resistance statements or an affliction record, never control of your decisions.
- *Rules.* [Augmentation 6](../../../Rules%20and%20Mechanics/Augmentation.md#6-power-upkeep-and-failure-e15-m1-d03) (`CAN-077#6-power-upkeep-and-failure-e15-m1-d03`).

**Installation project (UPT line reference).**
- *What it is.* **Installation is a UPT project** under the skill the record names, declared before work begins, with no separate installation roll and no second roll on completion. A **recovery period** follows under the injury rules: installation that cuts, grafts or implants is treated as the injury or condition the record states, healed only by recovery or a healing effect. **Installation never heals anything and never replenishes a resource.** Compatibility is stated in the item record; an incompatible installation is not feasible. **Limits** on amount or legal status are game values (no humanity, sanity or morality score exists). A player character is augmented **only with the player's agreement**.
- *Removal and replacement.* **Removal, replacement and failure preserve** the applicable injuries, conditions, learned abilities and resource expenditure; a skill you learned stays learned. The record states what removal costs (a UPT project and its recovery) and what it leaves; a removal that would leave you worse than before is stated in the record, not decided at the table by surprise. Replacement is a removal plus an installation; nothing is duplicated. Transferring or copying a mind into a body or device is an identity method (see the [Summoning guide](07-Module-Sheets-Divine-Psychic-Summoning-Alchemy.md#3-module-sheet-summoning-and-transformation)).
- *Rules.* [4](../../../Rules%20and%20Mechanics/Augmentation.md#4-installation-e15-m1-d01) (`CAN-077#4-installation-e15-m1-d01`); [5](../../../Rules%20and%20Mechanics/Augmentation.md#5-natural-versus-augmented-removal-and-replacement-e15-m1-d02-binding-clarification-21) (`CAN-077#5-natural-versus-augmented-removal-and-replacement-e15-m1-d02-binding-clarification-21`); [UPT](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#universal-progress-tracking) (`CAN-094#universal-progress-tracking`).

**Notes: functions and failure effect as the record states.** Copy the functions and the failure effect; write nothing the record does not state.

## Companions and Mounts

The rider's or partner's sheet carries, **only where the module is used**, the mounts, familiars and companions (by name) with their **current creature records**, any link record and any training project in progress. **Rider and mount resources stay distinct.** Each fact is recorded **once, at the companion**; the creature record is the authority and is not copied here. [Mounts and Companions 7](../../../Rules%20and%20Mechanics/Mounts%20and%20Companions.md#7-records-and-sheets) (`CAN-074#7-records-and-sheets`).

**Name and Companion record ID; Creature record reference; Kind (mount / familiar / companion).**
- *What they are.* **A mount** is a creature record plus the travel profile (gaits, stamina, carrying and pulling capacity, rider eligibility, food, water and care, terrain limits, training state); gaits, load and feed for animals other than the horse are **game values** in the record. **A familiar** is a creature record plus a **link** that is an ability record. **A companion** changes only through recorded in-play events or a UPT project, with GM agreement and a change to its record: no companion level, bond rating or automatic improvement exists.
- *Creation.* Copy the identifiers. Write the kind.
- *Rules.* [Mounts 3](../../../Rules%20and%20Mechanics/Mounts%20and%20Companions.md#3-mounts-e11-m1-d01) (`CAN-074#3-mounts-e11-m1-d01`); [Companions 5](../../../Rules%20and%20Mechanics/Mounts%20and%20Companions.md#5-companions-changing-over-time-e11-m1-d03-binding-clarification-18) (`CAN-074#5-companions-changing-over-time-e11-m1-d03-binding-clarification-18`).

**Link record reference (familiars: an ability record).**
- *What it is.* The link states **what is shared** (each shared thing named; nothing is shared that is not named); **contact needs** (how it is kept and what breaks it); **what ends it and what loss causes** (no automatic penalty); and its **source label** and three resistance statements if it can be used on an unwilling being. **Shared perception is not acting**: receiving information through a familiar gives no extra observation, investigation, spellcasting or combat action and no second check; **performing an action through a companion is the companion's action on its own turn**, not yours; a partner's ability delivered through the familiar's contact is **one** activation, using the partner's action. A familiar that is an entity called or bound by a method also has the entity contract.
- *Rules.* [Familiars 4](../../../Rules%20and%20Mechanics/Mounts%20and%20Companions.md#4-familiars-and-the-link-e11-m1-d02-binding-clarification-18) (`CAN-074#4-familiars-and-the-link-e11-m1-d02-binding-clarification-18`).

**Directed by this character? (counts toward the shared command limit max(1, floor(PRE ÷ 25))).**
- *What it is.* A mount **directed by you in an encounter counts toward the one limit**, like any being under your effective tactical control. A mount that acts from its own motives under the GM does not. The mount **acts on its own turn**; riding takes no extra action for the rider and no shared reaction; mounting and dismounting cost the movement allowance. Calculation, example and the limit's rules: [Summoning guide, section A](07-Module-Sheets-Divine-Psychic-Summoning-Alchemy.md#a-entities-currently-directed).
- *Compensation.* An ordinary animal companion needs its stated food, water, shelter and care and is **not paid wages**. An intelligent or independently motivated companion may have a legitimate employment or service agreement under the ordinary follower and obligation procedures (record once); classification alone creates no entitlement to payment, and no loyalty score or command-limit exception is created.

**Training state and trained behaviors; Training project (UPT line reference).**
- *What they are.* Mount and companion training is a **UPT project on the animal's record**, declared before work, using Animal Husbandry or the specialization the record names. It **never uses your own training record, checkpoint or advancement credit**; the trainer records actual time and resources, gains no training credit, and the progress belongs to the companion's record. A trained command is recorded **once**, at the companion; another trainer who continues picks up the recorded progress with no restart. A trained mount gains **no automatic bonus**: a trained behavior is a stated entry of the record.
- *Rules.* [Mounts 6](../../../Rules%20and%20Mechanics/Mounts%20and%20Companions.md#6-training-a-mount) (`CAN-074#6-training-a-mount`).

**Care and resources (recorded at the animal); Current condition.** The animal's feed, water and stamina are **its own** and are recorded at the animal (a rider's check does not supply feed, and a rested mount does not confer riding skill). Update the current condition as events happen. An animal that becomes a companion is counted **once**, as a herd animal or a companion, never both.

### Owned vehicle (supplementary line)

**Vehicle and Vehicle record ID; Condition or Hull; Operator requirement; Cargo; Care or upkeep, fuel; Owner / custodian.**
- *What they are.* One supplementary line per owned vehicle: identity, condition or Hull, cargo, care or upkeep. Copy from the vehicle record. Vehicle combat numbers are in the combat rules, and a rider's or vehicle's capacity follows the vehicle rules, not the load table on page 3. Fuel and power are recorded **once**, at the supplying asset (see [page 3 section D](03-Page-3-Equipment-and-Combat.md#d-ammunition-medical-supplies-fuel-and-power-valuable-materials)).
- *Rules.* [Mounted and Vehicle Combat](../../../Rules%20and%20Mechanics/Mounted%20and%20Vehicle%20Combat.md); [Combat, vehicles](../../../Rules%20and%20Mechanics/Combat.md#f12b--conditions-area-effects-and-vehicle-combat) (`CAN-005#f12b--conditions-area-effects-and-vehicle-combat`).

## Species Profile

**Only fields the profile actually changes are written.** Each changed line states the rule it changes and nothing else (the *minimal-field test*). **With the module off, no species field is compulsory.** The five-page sheet gets **no new page**: Base attributes on page 1 already include the species change; natural attacks go on page 3; needs and protection are noted here. The profile is authored by the game; this sheet is your copy. **A species grants no skill, competency, language, qualification or class access.** [Species and Physiology 15.2](../../../Rules%20and%20Mechanics/Species%20and%20Physiology.md#152-fields-the-module-owns) (`CAN-058#152-fields-the-module-owns`); [section 6](../../../Rules%20and%20Mechanics/Species%20and%20Physiology.md#6-no-skills-competencies-or-languages-e01-d07) (`CAN-058#6-no-skills-competencies-or-languages-e01-d07`).

### A. Identity and creation record

**Species (name and profile ID).** Required when the module is on. Choose the species after the concept and before the culture and background; it is a dependency of attribute allocation. **Changing species rechecks everything that depends on it** (attributes, limits, derived statistics, age band, needs, protection, abilities, equipment fit, validation). Changes in play only through an approved module (transformation).

**Ancestry (optional).** Mixed ancestry is optional and **off unless the game elects it**: you choose **one** parent species' profile and describe the rest in words; benefits from two profiles are never added, and a character never has two profiles.

**Attribute change applied: STR ___ CON ___ DEX ___ INT ___ PER ___ WIL ___ PRE ___ (net 0).**
- *What it is.* A profile may **move points between attributes**; the changes add up to **zero**, so the creation total stays **350**.
- *Calculation and order.* Applied **once, to Base**: (1) generate and assign the seven scores by an approved method (345); (2) add the primary creation award (350); (3) **apply the species attribute change** (still 350); (4) apply any permitted **age trade** (still 350); (5) calculate derived statistics and skill bases. Limits are checked after step 3 and again after step 4: every final score stays inside 15 plus any protected award through 80 **and** inside the profile's own limits. If a change would break a limit, **you rearrange the assignment (step 1) and apply it again**; nothing is cut off or clipped. Validation rejects a change that does not sum to zero, one that breaks a limit, and one applied twice.
- *Example (rule's own).* Ten points in one attribute move the skill base by 5; ten points of STR or CON move Health by 1.
- *Mistake.* Writing the change as a Modifier (it is permanent Base), or writing it twice.

**Profile creation limits (inside 15 to 80; a tighter ceiling only).** A profile may **raise a minimum** or **lower a maximum** inside the creation range, and may **lower the natural advancement ceiling of 100** (for example to 90); it may not raise a creation limit above 80, lower a minimum below 15 plus the award, or raise the ceiling above 100. If a method cannot meet a raised minimum, choose another method or another species.

**Life-stage band and starting age (Band ___ Starting age ___ Adult at ___).** The profile matches its own ages to the four starting-age bands and states when a member is an **adult**; the human ages remain the reference. The age trade (up to 5 points), the 25-point personal-skill exception and the 350 total are unchanged. A species with no match uses the middle band, which has no trade. The aging review stays Proposed and is unused; a being that does not age uses the middle band. A long lifespan gives no extra skill, competency or money at creation. [section 14](../../../Rules%20and%20Mechanics/Species%20and%20Physiology.md#14-life-stages-and-age-e01-d15-e01-d16) (`CAN-058#14-life-stages-and-age-e01-d15-e01-d16`); [F07A 2.4](../../../Rules%20and%20Mechanics/Character%20Creation.md#24-starting-age-bands-standard-approved-by-jason-2026-12-01) (`CAN-004#24-starting-age-bands-standard-approved-by-jason-2026-12-01`).

**Balance review reference (GM or game record).** Held by the GM; visible to the GM only.

### B. Changed lines (write only the lines that differ from the reference; name the rule each one changes)

- **Body.** Size word (a descriptive word with **no automatic modifier**; Health, carrying and movement already follow attributes); hands or an equivalent grip; equipment fit (size decides whether equipment, vehicles and spaces fit, with no automatic resizing or free replacement); speech (a missing capability is a Body line, not a language penalty).
- **Movement.** Mode (flight, swimming, climbing, burrowing or another named mode), its conditions, and its allowance: **as the existing calculation** (movement index M = floor((STR + DEX + CON) ÷ 3), walk allowance max(1, floor(M ÷ 5)) metres per round) or an approved exception. Modes are not assumed to have identical rates. Foot travel on a journey uses the ordinary journey speeds unless the profile states a calibrated rate.
- **Senses.** The **condition changed** (for example ignoring dim light, treating dark as dim); a sense that works another way names the tasks it supports; a lost sense uses the existing blinded or deafened conditions. No new sense table or modifier.
- **Needs.** For each of food, water, air, rest, temperature and habitat state **Normal** (the default, not written), **Modified** (met in a different way or amount, in the terms of the existing rule) or **Not applicable** (the being has no such need; name the one rule it removes). No biological requirement is imposed on a nonbiological being; the game defines its alternative in the terms of the rule it replaces.
- **Health.** Recovery and care; susceptibility, as the profile states. The Health formula is unchanged.
- **Protection.** **Natural armor** is a rating 0 to 3 for a **named kind of harm**; it counts **inside the cap of 3** together with all other protection, once per hit, only against the kind it names. **Vulnerability** raises the harm profile **one step** for a named kind of harm (Low, Moderate, High, Extreme add +0, +1, +2, +3), once, never combined with another vulnerability to the same harm. **Immunity** only where the exposure cannot affect the being, or through a specifically approved module or profile naming the exact harm; it never covers a different harm and cures nothing.
- **Natural attack.** Uses **Close Combat** and an existing harm profile (**Low** by default; Moderate if the profile says so; more needs a specific review). It is an attack, **not an extra action**; copy it to [page 3](03-Page-3-Equipment-and-Combat.md#b-weapons) section B notes. A being without hands or an equivalent grip cannot use hand-held gear unless adapted.
- **Other changed line.** Only if the profile changes another existing rule; name it.
- *Rules.* [Needs](../../../Rules%20and%20Mechanics/Species%20and%20Physiology.md#8-physiological-needs-e01-d09-owner-clarification) (`CAN-058#8-physiological-needs-e01-d09-owner-clarification`); [Protection](../../../Rules%20and%20Mechanics/Species%20and%20Physiology.md#9-natural-armor-resistance-immunity-and-vulnerability-e01-d10-owner-clarification) (`CAN-058#9-natural-armor-resistance-immunity-and-vulnerability-e01-d10-owner-clarification`); [Natural attacks](../../../Rules%20and%20Mechanics/Species%20and%20Physiology.md#10-natural-attacks-and-unusual-limbs-e01-d11) (`CAN-058#10-natural-attacks-and-unusual-limbs-e01-d11`); [Movement and senses](../../../Rules%20and%20Mechanics/Species%20and%20Physiology.md#12-natural-movement-and-special-senses-e01-d13-owner-clarification) (`CAN-058#12-natural-movement-and-special-senses-e01-d13-owner-clarification`); [Size](../../../Rules%20and%20Mechanics/Species%20and%20Physiology.md#11-size-e01-d12) (`CAN-058#11-size-e01-d12`).

### C. Innate abilities

- *What it is.* One framework: state a line **or** an ability record, **once**. List the **ability record IDs**; the table reference is written on the [Abilities module sheet](06-Module-Sheets-Abilities-Magic-Rituals.md#1-module-sheet-abilities-talents-and-classes) (the second column says where). A record's GM-only elements stay GM-only.
- *Existing records hold the state* (Health, stamina, stress, condition): the module adds no tracker.
- *Rules.* [Innate abilities](../../../Rules%20and%20Mechanics/Species%20and%20Physiology.md#7-innate-abilities-e01-d08-owner-clarification) (`CAN-058#7-innate-abilities-e01-d08-owner-clarification`).
