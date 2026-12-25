# Guide to the Module Sheets: Abilities, Magic, Rituals and Enchantment

```
Aid: Guide to Module Sheets 1 to 3 · Abilities, Talents and Classes; Magic and Spellcasting; Rituals and Enchantment | Kind: guide
Audience: Player
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-2 (2026-12-25)
Controlling rules: CAN-057 Abilities and Talents; CAN-059 Classes and Specializations; CAN-060 Magic; CAN-064 Rituals and Enchantment; CAN-094 Universal Progress Tracking
Modules required: Abilities, Talents and Classes (section 1 below); Magic and Spellcasting (section 5); Rituals and Enchantment (section 6)
Status classes shown: Approved | Provisional ([PROVISIONAL])
This aid is derived. It is not rules authority.
```

**Not needed if the module is off.** Each module sheet is printed only when the module is switched on for the campaign. A character who does not use a module carries nothing from it and no other sheet depends on it. If the module is off, skip its section of this guide. [Back to the guide index](README.md).

**Rules that apply to every module sheet.**
- **The module owns its fields; the sheet records and presents, it never calculates or grants.** Copy each entry from the campaign's own record (the game supplies it). The Foundation supplies no ability, spell, cost amount or capacity number.
- Existing records hold state (Health, stamina, stress, conditions, inventory). A module sheet adds **no tracker** for them. **Resource state is recorded once, where the resource lives** (on the item, the character or the campaign clock), never here and also there. Routine activity needs no record merely because the module is on.
- Anything that the module's record is silent about is not available: a record that states no required field, capacity or classification is *incomplete and unavailable for play* until completed.
- *Rules.* [Abilities and Talents 14](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md#14-records-on-character-sheets-and-for-the-gm-e03-d15) (`CAN-057#14-records-on-character-sheets-and-for-the-gm-e03-d15`); [Universal Character Sheet Architecture](../../Universal%20Character%20Sheet%20Architecture.md).

## 1. Module sheet: Abilities, Talents and Classes

### A. Abilities held (the table reference: one line per ability)

- *What it is.* The compact **play-time view** of one ability, called the **table reference**. The authoritative record is the *development record* (twenty-five fields) held by the GM or the game. **If the table line and the record differ, the record governs and the difference is a defect.** A character carries the table reference, never the development record.
- *Creation.* For each ability you start with, copy the GM's table reference. Mark a **talent** or **disadvantage** in the Category column; no field is added for them. **A disadvantage's Trigger and Termination are required content.**
- *In play.* Add a line only when you acquire an ability by an existing route; remove it only if the record says it ends. Nothing is calculated here.
- *Column by column.*
  - **Ability ID and name; Category.** The record's stable ID and name; the category (ability, Talent, Disadvantage, or the game's own label).
  - **Source.** Where it comes from (race, class, training, item, grant).
  - **Activation.** One or more of **passive, active, reactive, triggered, sustained**. *These labels add nothing:* they grant no extra action, no category of action, no die, no cooldown and no resource. A **reactive** ability uses the round's **one reaction**, competes with Defend, and cannot be used if the reaction is already used; a **triggered** effect gives no action; a reaction cannot generate further reactions.
  - **Cost: action and resource.** The existing allowance used (**main action, movement, reaction, incidental, none**) or an approved action exception; and the resource, with its owner. A cost is **charged once**; operator resources and equipment resources stay distinct. There is no universal ability pool, "ability points" or mandatory mana. Stamina may be a cost only in amounts the campaign's module has approved.
  - **Target and range.** The abstract bands only (engaged, near, far, out of reach; area: contained, wide, massive). No grid.
  - **Resolution.** Routine, uncertain or impossible; the skill or attribute; the **one governing resolution procedure** the record names (an ordinary D100 check, or an opposed check). No extra roll is added because an effect is special.
  - **Effect.** The owning-rule procedure applied (harm, area effect, exposure, stress event, condition, temporary Modifier, recovery, item state). If it imposes a **temporary Modifier**, write it in page 1's Modifier box with its source and expiry, and do not also write it here.
  - **Duration.** Instantaneous; until the end of a stated turn; a number of rounds; declared elapsed time; or until a defined event.
  - **Restrictions and qualifications.** Limits, exceptions, and **any qualification needed to resolve the ability correctly**.
- *Mistakes (from the rule).* Treating an activation label as an extra action; counting a protective effect outside the cap of 3 (protection counts inside it and only against the harm it protects against); assuming a granted ability is competence (acquisition, prerequisites and continuing requirements are separate gates).
- *Rules.* [4.4](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md#44-development-record-and-table-reference) (`CAN-057#44-development-record-and-table-reference`); [4.2](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md#42-required-content-inside-existing-fields) (`CAN-057#42-required-content-inside-existing-fields`); [4.3](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md#43-the-five-activation-classifications) (`CAN-057#43-the-five-activation-classifications`); [6](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md#6-action-economy-and-action-exceptions-e03-d06-rd-011) (`CAN-057#6-action-economy-and-action-exceptions-e03-d06-rd-011`); [7](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md#7-costs-and-resource-consumption-e03-d07-rd-012-rd-013-rd-022) (`CAN-057#7-costs-and-resource-consumption-e03-d07-rd-012-rd-013-rd-022`).

### B. State that matters in play (write only when it matters)

- *What it is.* The running state of an ability that persists. Resource state is recorded **once**, where the resource lives.
- *Creation.* Blank.
- *In play.* **Active / suspended; Start; Expiry or end event; Next upkeep (actor, attention, action, resource, interval); Where its resource is recorded.** Write the start in in-world time (the campaign clock or the encounter round). **There is no duplicate countdown for the same effect.** A **suspended** effect keeps its recorded state and its **original expiry** unless the record explicitly pauses duration; resumption must satisfy prerequisites and costs, with no automatic reset or extension. Termination removes only the continuing effect and its authorized modifiers; completed harm, expenditure and obligations persist. Maintenance grants no free action and cannot overlap incompatible exclusive activities. A maintenance roll is needed only where real uncertainty exists.
- *Capacity.* **An ability that sustains an effect has a stated capacity.** A sustaining record with no capacity statement is not available for play. Silence never implies unlimited simultaneous sustained effects.
- *Rules.* [Abilities and Talents 8](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md#8-duration-sustained-effects-maintenance-and-interruption-e03-d08-e03-d09-rd-021) (`CAN-057#8-duration-sustained-effects-maintenance-and-interruption-e03-d08-e03-d09-rd-021`); [8.4](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md#84-capacity-of-sustained-effects-clarification-2) (`CAN-057#84-capacity-of-sustained-effects-clarification-2`).

### C. Acquisition and continuing restrictions (recorded once)

- *What it is.* How the ability was gained and any continuing requirement for using it.
- *Fields.* **How acquired** (creation, advancement, unlock or training route; **no new budget or ledger**); **Continuing restriction on activation** (a focus, tool, power source, installed equipment, or a continuing membership or obligation); **Reference record** (the GM holds the development record).
- *Rules to apply.* Permanent acquisition prerequisites are kept apart from continuing activation requirements. **Losing a requirement stops use without erasing what is learned.** **Temporary inability to activate is not loss of the ability; regaining access does not refund resources or reset duration.** There is no interchangeable cross-module resource, automatic cross-training or stacking. Duplicate acquisition follows the rule's own limits (see 12.4 of the rule).
- *Rules.* [12.3](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md#123-continuing-requirements-and-temporary-inability) (`CAN-057#123-continuing-requirements-and-temporary-inability`); [12](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md#12-access-acquisition-and-prerequisites-e03-d13-rd-018-rd-019) (`CAN-057#12-access-acquisition-and-prerequisites-e03-d13-rd-018-rd-019`).

### D. Class, subclass or specialization (only where the game uses classes)

- *What it is.* A classless character shows nothing here. A class unlocks abilities through its record; it never supplies a second progression.
- *Fields.* **Class (name); Subclass or specialization (name); Ability records it has granted (ID, and the kind of grant); Obligation note** (only if the game's class defines one: what it requires and what ends it).
- *Kind of grant (required).* Every class-granted ability is **learned** (you keep it after leaving) or **membership-dependent** (depends on continuing membership, affiliation or obligation; use is **suspended** while the requirement is unmet, never erased or refunded, and resumes if restored; resources and duration are not reset). **A grant with no classification is incomplete and unavailable.** Learned status is never assumed from silence.
- *Leaving.* Leaving a class **keeps all learned skills and competencies.** Nothing is deleted or refunded.
- *Rules.* [Classes and Specializations 7.3](../../../Rules%20and%20Mechanics/Classes%20and%20Specializations.md#73-leaving) (`CAN-059#73-leaving`); [11](../../../Rules%20and%20Mechanics/Classes%20and%20Specializations.md#11-records-and-sheets) (`CAN-059#11-records-and-sheets`).

### Optional ability card

Sections A to D above are the whole of this module sheet. The optional printable [Spell and Ability Card](../../../Templates/SPELL-AND-ABILITY-CARD.md) carries the same table reference as section A and nothing more.

## 5. Module sheet: Magic and Spellcasting

**A game with no magic has no magical field, resource or check.** Only the selected paradigm, the applicable skills, the available spell records and the actual resources or restrictions appear here. **Enabling basic spellcasting does not make rituals, enchantment, sustained-effect extras, counteraction, summoning or transformation available:** each needs its own module sheet. [Magic 13](../../../Rules%20and%20Mechanics/Magic.md#13-records-and-sheets) (`CAN-060#13-records-and-sheets`).

### A. Paradigm (one line; only the paradigm this character may use)

Copy from the paradigm record the game supplies.
- **Paradigm name and record ID.** The game's own. A paradigm is a game-defined way magic works.
- **Fictional permission.** What in the fiction allows the magic, and what it cannot do. It is also the limit of the permitted effect categories.
- **Access gate and acquisition route.** Grant, training, innate or other, each by an existing rule. **Innate access is not mastery; granted access is not competence.** Learned magic uses the ordinary training and qualification architecture: a training project, the competency level or instruction the spell names, the existing prerequisites and shared slots and hours. **There are no spell points, no spell levels and no separate magical advancement track**, and learning is credited once.
- **Skills and competencies used.** Existing skills and competencies, or the game's own skill written through the skill procedure; the values are on pages 1 and 2. No magic skill list is supplied by the Foundation.
- **Cost type.** Tick: stamina, consumed materials or components, time, charges, obligations, none, or another system the owner approved for this game. **The Foundation approves no cost amount.** Amounts are profile values the owner approves; write the amount the game states. There is no mandatory universal mana pool. *Mistake:* writing a Stamina amount the game has not approved.
- **Recovery of the cost.** By an existing rule or the stated one. Operator resources and equipment resources stay distinct: a successful check does not supply a missing component.
- **Failure consequences.** Costs in time, trust or resources; **never a lost path**; a failed casting never closes the story's path.
- **Maintenance, capacity and compatibility statement.** **Required before any sustained spell is available.**
- **Improvisation.** Allowed or not; **off by default.** If allowed, the paradigm states a bounded effect permission and a cost procedure **before play**; it is not permission to invent unlimited effects.
- **Shares with other paradigms.** Which skills, training credit, costs and access it shares. **Never assume** duplicate bonuses, interchangeable resources or free cross-training.
- *Rules.* [Magic 3](../../../Rules%20and%20Mechanics/Magic.md#3-the-paradigm-record-rd-013-items-2-to-5) (`CAN-060#3-the-paradigm-record-rd-013-items-2-to-5`); [6](../../../Rules%20and%20Mechanics/Magic.md#6-learning-magic-rd-013-item-5) (`CAN-060#6-learning-magic-rd-013-item-5`); [7](../../../Rules%20and%20Mechanics/Magic.md#7-cost-e04-m1-d01-binding-clarification-5) (`CAN-060#7-cost-e04-m1-d01-binding-clarification-5`); [10](../../../Rules%20and%20Mechanics/Magic.md#10-several-paradigms-improvisation-and-counteraction) (`CAN-060#10-several-paradigms-improvisation-and-counteraction`).

### B. Spells and powers known

Each spell is an **ability record** (the same twenty-five fields as section 1); **a spell is never a second kind of record.** The line carries the table reference: Activation, Action cost (the one existing allowance used), Cost (type and amount, charged **once**), Target and range, Resolution (the **one** procedure the record names, plus its resistance procedure if used), Effect, Duration, Restrictions and qualifications.
- *Casting in play.* The record's gates are met; you declare the spell, target and action cost; you pay the cost (a failed cost payment means the spell is not cast); the one governing resolution procedure is resolved; resistance, if required, is by the procedure the record states; the effect is applied through its owning rule; any sustained effect, cost or condition is recorded (sections C and D). No casting action category exists and no spell gives an extra action or reaction. **A defensive spell that uses a reaction uses the one existing reaction and is declared before the roll; protection counts inside the cap of 3 and only against the harm it protects against.**
- *Resistance.* An effect that needs resistance states the procedure (opposed, passive on a named difficulty, or none), the governing attribute (CON for bodily exposure, WIL for pressure or mental strain, DEX for evasion of an area) and the outcome determination. They are not interchangeable at the GM's discretion; a spell that needs resistance and does not state them is unavailable. Opposed: the effect applies only where the source's result **strictly beats** the target's. Passive: the effect applies on a failed resistance check.
- *Healing.* A healing effect restores **HP only**; an injury remains and recovers under Injuries and Recovery, unless the game's profile writes an owner-approved exception.
- *Limits.* No spell makes an essential clue unnecessary, and none compels a player's decision or belief.
- *Rules.* [Magic 4](../../../Rules%20and%20Mechanics/Magic.md#4-a-spell-is-an-ability-record) (`CAN-060#4-a-spell-is-an-ability-record`); [5](../../../Rules%20and%20Mechanics/Magic.md#5-casting-one-procedure-rd-013-item-7) (`CAN-060#5-casting-one-procedure-rd-013-item-7`); [8](../../../Rules%20and%20Mechanics/Magic.md#8-resistance-e04-m1-d02-binding-clarification-6) (`CAN-060#8-resistance-e04-m1-d02-binding-clarification-6`); [9](../../../Rules%20and%20Mechanics/Magic.md#9-healing-limits-e04-m1-d03) (`CAN-060#9-healing-limits-e04-m1-d03`); [shared resistance procedure](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md#105-the-shared-resistance-procedure-approved-extension-cf-172-binding-clarification-6) (`CAN-057#105-the-shared-resistance-procedure-approved-extension-cf-172-binding-clarification-6`).

### C. Actual resources and restrictions (only what is real in play)

- *What it is.* One line for each resource or restriction that exists in play, and **where it is recorded once**: stamina on page 1; materials on page 3; charges at the supplying asset; obligations on the obligation record.
- *In play.* Write the pointer and the current note, not a second copy of the balance.

### D. Sustained effects now running

- *Fields.* **Spell (ID); Target; Started; Capacity used / available; Maintenance due (actor, action, resource, interval); Ends when.**
- *In play.* Use the paradigm's capacity statement; never exceed it. A sustained spell is available only where its paradigm states maintenance, capacity and compatibility. Interruption, suspension and termination are as in section 1 B. A long casting (minutes or hours) uses the shared clock, not repeated combat rounds.
- *Rules.* [Abilities and Talents 8.4](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md#84-capacity-of-sustained-effects-clarification-2) (`CAN-057#84-capacity-of-sustained-effects-clarification-2`).

## 6. Module sheet: Rituals and Enchantment

The sheet carries the rituals the character may lead and any project in progress, **and nothing more.** A ritual is an ability record plus a project note. [Rituals and Enchantment 8](../../../Rules%20and%20Mechanics/Rituals%20and%20Enchantment.md#8-records-and-sheets) (`CAN-064#8-records-and-sheets`).

### A. Rituals this character may lead

- *Fields.* **Ability record ID and name; Activation and action cost; Cost and where it is recorded; Participants and requirements; Duration; Resolution and resistance; Restrictions and qualifications.** Copy from the ability record (same rules as section 1).
- *What the record states.* The permitted effect; the lead practitioner's requirements; assistant eligibility and participant roles; location, materials and tools; preparation; duration and work interval; costs; the resolution; interruption; completion and consequences.
- *A ritual stays inside its paradigm:* it may take more time, people or materials but may not exceed the effects the paradigm permits. A ritual's larger scale comes from the record's stated size and cost, never from extra rolls.
- *Rules.* [Rituals 3](../../../Rules%20and%20Mechanics/Rituals%20and%20Enchantment.md#3-a-ritual-is-an-ability-record-plus-one-upt-project-e05-m1-d01) (`CAN-064#3-a-ritual-is-an-ability-record-plus-one-upt-project-e05-m1-d01`); [7](../../../Rules%20and%20Mechanics/Rituals%20and%20Enchantment.md#7-a-ritual-stays-inside-its-paradigm-e05-m1-d02) (`CAN-064#7-a-ritual-stays-inside-its-paradigm-e05-m1-d02`).

### B. Ritual projects in progress (use the one UPT tracker line; do not keep a second)

- *What it is.* A ritual with extended uncertain work is one **Universal Progress Tracking** project, declared **before work begins**. A **simple ritual** uses one ordinary resolution or routine completion and needs no project.
- *Fields.* **Project (ritual ID); UPT size (4 / 6 / 8 / 12), as the ritual's record states; Progress (one representation); Work interval; Contributors and method; Danger tracker (if used); Prerequisite or suspension reason.**
- *In play.* The **work interval** is an actual span of in-game time and is not subdivided later to generate extra progress. The lead practitioner owns the primary resolution. **Helpers use ordinary assistance: +5 each, maximum +10; additional participants never give cumulative bonuses.** Parallel work is permitted only for genuinely divisible tasks. A progress tracker cannot bypass a minimum elapsed time or a required input. Work is suspended while materials, equipment or qualified personnel are unavailable, and **accumulated progress is kept**; a lost lead suspends the project without erasing progress. A replacement practitioner must meet the requirements; there is no automatic restart or free completion. **Completion** occurs when all specified prerequisites and work are satisfied and progress reaches its size; completion does not need a generic success roll and never allows a second roll; the effect is applied once; no duplicate training credit is awarded. **No danger tracker is compulsory**: use one only for a genuine escalating threat.
- *Rules.* [Rituals 4](../../../Rules%20and%20Mechanics/Rituals%20and%20Enchantment.md#4-running-the-project) (`CAN-064#4-running-the-project`); [5](../../../Rules%20and%20Mechanics/Rituals%20and%20Enchantment.md#5-interruption-lost-lead-replacement-and-completion) (`CAN-064#5-interruption-lost-lead-replacement-and-completion`); [6](../../../Rules%20and%20Mechanics/Rituals%20and%20Enchantment.md#6-resources) (`CAN-064#6-resources`); [Universal Progress Tracking](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#universal-progress-tracking) (`CAN-094#universal-progress-tracking`).

### C. Enchanted items made or held (Part 2)

- *What it is.* The **item** carries its enchantment record (or a reference), its **charges (current quantity at the item only)**, its **capacity and limits** and its **host-damage statement**. A holder's sheet lists the item as an ordinary inventory line on [page 3](03-Page-3-Equipment-and-Combat.md#a-carried-equipment); a character who made an enchantment keeps nothing but the ritual or crafting record.
- *Fields.* **Item (page 3 line); Enchantment record reference; Charges (current, at the item only); Capacity and limits; Host-damage statement; Transfer events (date; from; to).**
- *In play.* The charges are a property of the **item**, not of the holder; a holder's check never supplies a missing charge. Each release spends what the record says, once; releasing a stored ability gives no extra action, reaction or second roll. A recharge needs a stated condition; there is no free refill. **Host damage and enchantment damage are separate events:** the record states, for host *Degraded*, *Unusable* and *destroyed*, whether the effect **continues, is suspended, is destroyed or is recoverable**; a record silent on this is incomplete and unavailable. Repairing the host never repairs the enchantment, and the reverse. A **transfer** is **one event on both items**: the source loses it as the target gains it; it preserves remaining charges, duration, restrictions and expenditure; it never replenishes. Enchantments with the same effect do not stack unless the record says so; protection stays inside the cap of 3.
- *Rules.* [Rituals and Enchantment 19](../../../Rules%20and%20Mechanics/Rituals%20and%20Enchantment.md#19-records-and-sheets-part-2) (`CAN-064#19-records-and-sheets-part-2`); [14](../../../Rules%20and%20Mechanics/Rituals%20and%20Enchantment.md#14-charges-recharge-and-stored-abilities-e05-m2-d02) (`CAN-064#14-charges-recharge-and-stored-abilities-e05-m2-d02`); [15](../../../Rules%20and%20Mechanics/Rituals%20and%20Enchantment.md#15-host-damage-and-enchantment-damage-e05-m2-d03-binding-clarification-16) (`CAN-064#15-host-damage-and-enchantment-damage-e05-m2-d03-binding-clarification-16`); [16](../../../Rules%20and%20Mechanics/Rituals%20and%20Enchantment.md#16-breaking-removing-and-transferring-e05-m2-d03) (`CAN-064#16-breaking-removing-and-transferring-e05-m2-d03`).
