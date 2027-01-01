# Abilities and Talents

**Status of this file.** Part 1, the Universal Ability Framework (E03-M1), is **implemented and self-verified on 2026-12-24, independently verified by Atlas and formally accepted by the owner on 2026-12-24 (CF-167).** Part 2 (talents, traits, advantages and disadvantages, E03-M2) is **implemented and self-verified on 2026-12-24 under CF-172** (sections 17 to 23), with the shared resistance procedure of section 10.5; independently verified by Atlas and formally accepted by the owner on 2026-12-24 (CF-218). Approval authority for Part 1: owner decisions E03-D01 to E03-D18 (Option A each) with the six binding clarifications, recorded as CF-143 to CF-161, as amended by CF-163 and CF-164, and the owner's implementation directive of 2026-12-24 20:48Z (CF-165). The full approved decision package is [E03 Part 1: Baseline Review and Owner Decision Package](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/fd8cd9e03aa3b44dbf8cf020bae993791631c2ba/Development/E03-Part-1-Baseline-Review-and-Owner-Decision-Package.md); where this file and the package differ, the package's binding clarifications govern and the difference is a defect to report.

**What this file is.** One optional framework that defines **how an ability is specified, gated, activated, resolved, sustained, interrupted, stacked, resisted, countered, balanced and recorded**. It does not define what any ability does. It contains **no ability, no catalogue, no numerical value, no die, no resource pool, no action allowance, no cooldown and no new statistic.** Every effect is applied through the rule that already owns it. The governing principle is that of the approved ability research decision (RD-005): **standardize how abilities are defined, not what abilities are capable of doing.**

**Classification.** Framework: owner-approved decisions (E03-D01 to D18). Calibration and human playtesting are **outstanding** and mandatory before final mechanical acceptance. Nothing here approves an ability, an action exception, a Stamina spending amount, a sustained-effect capacity, a non-harm resistance procedure or any number.

**Citation convention.** Resolution rules are written "Resolution R01" to "Resolution R06". Research topics are always written with their prefix ("research topic R42") or by decision number (RD-011), never as a bare number, because the numbers 01 to 06 with an R already name three different things in this repository (the Resolution rules, a set of research topics and a Resolution section on sensory access).

---

# Part 1. Universal Ability Framework (E03-M1)

## 1. What Part 1 owns, and what it does not (E03-D01)

Part 1 owns: what an ability is; the ability record; the gates that govern access; the one sequence for using an ability; how an ability records its action cost and any exception; how costs are named; duration, maintenance, interruption and termination; stacking and overlap; the named resistance procedure; counteraction; the balance checklist; the minimal character and GM entries; how profiles and presets treat abilities; and the open items that downstream modules inherit.

Part 1 does **not** own, and must not design: magic, psychic, divine, technological, cybernetic or any other domain mechanics; species abilities (E01); class grants (E02); talents, traits, advantages and disadvantages (Part 2); any specific ability, spell, power or catalogue; any numerical value; any action exception; any Stamina spending schedule; any sustained-effect capacity number; printable ability cards or sheet layouts (Phase 4).

**Neighbouring formats stay separate and unchanged.** The anomaly dossier (F25, GM-only phenomena), the hazard record (E17) and the disease profile (F20A) describe things that happen to characters, not capabilities of characters. An ability that causes an affliction hands off to the exposure and disease rules.

**Examples** in section 16 are illustrations. They are marked non-normative, approve nothing and contain no numerical value other than numbers that already exist in the rules they cite. "[game value]" marks something a game would supply.

## 2. Module status and switching (E03-D02)

The framework is an **elective module, off by default, available in every preset.** Switching it on never changes a preset's name. A game that uses only ordinary talents switches it on and nothing else.

- With the module off, a game has **no ability field, roll, resource track or reference material** imposed on any player. The core attribute and resolution architecture is unchanged.
- The module is listed in the [module configuration table](Optional%20Rules.md#module-configuration-table) as **E03-ABIL**: Elective; owning rule this file; approval "Approved decisions (E03-D01 to D18); calibration and playtest outstanding".
- The module row never implies that any ability exists. A game that switches the module on supplies its own abilities, or draws them from a domain module once one is approved.
- Presets change **record detail only**. The same ability is itemized more finely in Advanced and Simulation and more briefly in Quick Start, Casual and Standard. Outcomes, eligibility and rewards do not change with detail ([F11 section 7](Time%20and%20Actions.md#7-modes)).

## 3. What an ability is, and when a record is required (E03-D03)

An **ability** is a capability that creates an effect, an access gate or an exception beyond ordinary use of the rules, and is written as a record (section 4).

**Not abilities.** Skills, competencies, the standard actions of [F11A](Time%20and%20Actions.md#f11a--standard-actions) and ordinary equipment use are not abilities and need no record. A character who uses a skill, a competency or an item as the rules already describe is not using an ability.

**When a record is required.** A record is required only where an ability adds something the ordinary rules do not already give. An ability that is nothing more than ordinary use of a skill needs none.

**Category is a label.** The Category field names a kind of ability (for example innate, learned, granted, item-borne, occupational, magical, psychic, species, technological, equipment, supernatural, ritual, or a game's own kind). It is not a separate system and it grants nothing.

**Words kept apart.** Part 1 uses only "ability" and the Category field. *Trait* keeps its F07A meaning (personality, no modifiers); *advantage* keeps its F07 stage 15 meaning (one primary advantage, no combat bonus); *edge* is the optional Resolve rule; *condition* means a state under F12B, an item's condition under F17, or nothing else; *profile* means a campaign, harm, species or economic profile; *resistance* means a CON exposure check, natural protection under the species rules (E01-D10) or Resilience in Psychology; *recovery* in the record means a requirement before an ability can be used again, not F13 recovery. Part 2 decides whether talent, trait, advantage and disadvantage each mean a different kind of ability. Part 1 gives none of those words a new meaning. *(Part 2, section 17, now fixes the meaning of talent, disadvantage, trait and advantage; those meanings do not change the sentences above.)*

## 4. The ability record (E03-D04, RD-005)

### 4.1 The twenty-five fields

One authoritative record per ability. The fields are the twenty-five approved by RD-005, **unchanged**, in this order. The groups are for reading only and are not extra fields.

| Group | Fields |
|---|---|
| Identity | Ability ID; Name; Category; Description; Examples |
| Access | Prerequisites; Acquisition |
| Use | Activation; Trigger; Action cost; Resource cost; Target; Range; Area of effect |
| Resolution | Resolution; Effect; Outcome variations; Scaling |
| Lifecycle | Duration; Maintenance; Termination; Recovery |
| Interfaces | Restrictions; Interactions; Dependencies |

| # | Field | Purpose |
|---:|---|---|
| 1 | Ability ID | Stable, unique reference. Follows the stable namespaced identifier convention of F27 (layer resolution and homebrew records). The Foundation supplies no ability identifiers |
| 2 | Name | Name of the ability |
| 3 | Category | Type of ability (a label, section 3) |
| 4 | Description | What the ability represents |
| 5 | Prerequisites | Required skills, competencies, training, traits or other qualifications |
| 6 | Acquisition | How the ability is obtained or learned |
| 7 | Activation | How and when the ability is initiated (section 4.3) |
| 8 | Trigger | Circumstances that permit activation |
| 9 | Action cost | Required actions under existing time and action rules |
| 10 | Resource cost | Applicable resources consumed or committed |
| 11 | Target | Who or what can be affected |
| 12 | Range | Applicable distance or positioning restrictions |
| 13 | Area of effect | Extent of the effect, if applicable |
| 14 | Resolution | Required checks and applicable modifiers |
| 15 | Effect | What happens when the ability is used |
| 16 | Outcome variations | Applicable success, failure and other resolution outcomes |
| 17 | Duration | How long the effect remains active |
| 18 | Maintenance | Requirements for sustaining the effect |
| 19 | Termination | Circumstances that end the effect |
| 20 | Recovery | Requirements before the ability can be used again |
| 21 | Restrictions | Limitations, immunities and exceptions |
| 22 | Interactions | How the ability interacts with other mechanics and abilities |
| 23 | Scaling | How applicable advancement or proficiency changes its capabilities |
| 24 | Dependencies | References to existing authoritative mechanics |
| 25 | Examples | Illustrations where clarification is beneficial |

**Not every ability needs every field.** An inapplicable field is **marked inapplicable in the development record** and **omitted from the table reference** (section 4.4). No field is added, renamed or removed. A mandatory field for irrelevant information is not required.

### 4.2 Required content inside existing fields

Where the content applies, these statements go **inside** the fields named. They are not additional fields.

| Field | What it must state when applicable |
|---|---|
| Category | A label (section 3). One of the research categories or a game's own |
| Prerequisites, Acquisition | The five gates of section 12; the existing training, unlock or creation route; any **continuing activation requirement**, kept apart from permanent acquisition |
| Activation | One or more of the five classifications (section 4.3) |
| Trigger | The qualifying event; where the effect falls relative to it (**before** it, **in place of** it or **after** it); the awareness the user needs |
| Action cost | The F11 allowance used (main action, movement, reaction, incidental, or none) **or** an **action exception**: the rule overridden, its scope, trigger, duration, restrictions, interactions and the owner approval reference (section 6) |
| Resource cost | The actual owner of the resource (operator or asset), the consumption boundary and the existing tracking method. Charged once (section 7) |
| Target, Range, Area of effect | Existing abstract bands only: engaged, near, far, out of reach; Contained, Wide, Massive. No grid |
| Resolution | Routine, uncertain or impossible; the skill or the full effective attribute (Resolution R01); active opposition or a passive step on the Resolution R03 ladder; the **one governing resolution procedure** for the activation (section 5) |
| Effect | The owning-rule procedure applied: harm profile and D20 harm (F12), area effect (F12B), exposure (F13), stress event (F14), a condition from F12B or a new condition defined with all five elements (section 9.3), a temporary Modifier (Attributes), recovery (F13), an item state (F17). **Which penalty channel is used** when the effect imposes a penalty, as the existing owning rules determine it (section 9.4) |
| Outcome variations | Which degrees change the result. Fictional benefits only, unless the owning rule gives a number |
| Duration | Instantaneous; until the end of a stated turn; a number of rounds; declared elapsed time; or until a defined event. No new unit (section 8) |
| Maintenance | Who, what attention, what action, what resource, what interval; and, where the ability sustains an effect, its **capacity and compatibility** (section 8.4) |
| Termination | What ends it: incapacitation, equipment loss, separation, depletion, counteraction and voluntary cessation, as relevant |
| Recovery | Only where an ability genuinely needs one. There is no universal cooldown |
| Restrictions | Limitations, exceptions (each naming the rule it overrides) and immunities, which follow section 10.4 |
| Interactions | The **eight interaction questions** (section 9.1), **plus** the named resistance procedure (section 10) and the counteraction statement (section 11) |
| Dependencies | Stable identifiers of the authoritative mechanics the ability uses |

[Templates/ABILITY.md](../Templates/ABILITY.md) carries these statements as a checklist. Interactions is the busiest field. If playtesting shows it overloaded, the owner may add fields by a separate decision. Part 1 adds none.

**Development metadata is not a field.** Approval classification, version, balance-review result and owner approval reference sit where governance already puts them: the rule header of the [Individual Rule template](../Templates/INDIVIDUAL-RULE.md) and the registers. The ability record itself stays at twenty-five fields.

### 4.3 The five activation classifications

Activation takes one or more of these descriptive labels. An ability may combine them; for example an actively initiated protective effect may also be sustained.

| Classification | Description |
|---|---|
| Passive | Functions continuously while its applicable requirements are satisfied |
| Active | Deliberately initiated by the character |
| Reactive | Initiated in response to a qualifying event |
| Triggered | Occurs automatically when specified conditions are satisfied |
| Sustained | Requires continued maintenance after activation |

**These labels add nothing.** They grant no additional action, create no action category and no new action economy, add no die, no cooldown and no resource, and do not independently determine any cost (RD-005, RD-011). A Reactive ability is not a new kind of action: it uses the round's reaction (section 6).

### 4.4 Development record and table reference

There is one authoritative ability and two presentations of it. They are never merged and never counted as one.

- **Development record.** The complete, authoritative specification: all applicable fields, plus the balance-review result and approval references held in the rule header.
- **Table reference.** The compact play-time form: ability name, activation, cost, target and range, resolution, effect, duration, applicable restrictions, **plus any qualification needed to resolve the ability correctly**. It is a view of the same ability, not a second version. If the table reference and the development record ever differ, the development record governs and the difference is a defect.

A character sheet, an optional [ability card](../Templates/SPELL-AND-ABILITY-CARD.md) (Phase 4, Closing Package 2) or a GM reference presents the table reference. Players are never required to carry the development record.

## 5. Using an ability: one sequence (E03-D05)

This reuses [F11 section 3](Time%20and%20Actions.md#3-resolution-procedure) and the six steps of [Combat section 1](Combat.md#1-universal-combat-resolution). It adds no step to either and creates no separate ability resolution engine.

1. **Gates.** The ability exists in the profile; the character is eligible, has acquired it and is permitted to activate it; and the intent is feasible. Meeting one gate does not satisfy another (section 12).
2. **Declare.** Intent, target, timing, action cost, resources and any foreseeable consequence are stated before uncertainty is resolved.
3. **Validate.** Awareness, action availability, resources, target, range and environment are checked. An impossible action does not become possible by rolling.
4. **Resolve.** Routine: no roll. Impossible: no roll. Uncertain: the **one governing resolution procedure for the activation** (below). Degrees come from Resolution R06.
5. **Apply.** The effect is applied through the owning rule. Consequences and costs are applied once.
6. **Run.** If the effect persists: onset, active duration, maintenance, suspension, termination and recovery, in whichever of those stages the ability uses (section 8).
7. **End.** Termination removes the continuing effect and its authorized modifiers. Completed harm, expenditure and obligations persist.

**One governing resolution procedure per activation (clarification 1).** Each activation has exactly one governing resolution procedure: an ordinary D100 check under Resolution R01 against a passive step of the Resolution R03 ladder, or an opposed check where the target actively opposes. The components that belong to the owning procedure still apply: an opposed check, the D20 harm roll for a harmful effect, the independent resistance check where an owning rule requires one for a distinct uncertainty (research topic R02 allows a separate check for distinct uncertainty, never for the same one), and the checks of an extended task under [Universal Progress Tracking](Universal%20Progress%20Tracking.md). **No ability adds an activation check merely because its effect is extraordinary**, and no ability requires a second roll for being an ability.

**Two limits that apply to every ability, in every genre.**

1. **No essential clue is made unnecessary.** An ability never removes the independent routes to an essential conclusion that [Investigation](Investigation.md) requires, and information abilities have defined limits rather than automatically revealing every answer.
2. **No compelled decision or belief.** An ability never compels a player's decision and never compels belief. Success achieves a feasible declared result only; the player controls the character's beliefs and choices ([Social Interaction](Social%20Interaction.md): no mind control). Supernatural influence needs its own explicit rules and limitations, brought by the module that wants it.

**Effects the owning rules cannot yet express.** A harm kind not in the list of [Combat section 6](Combat.md#6-harm-types), or a new condition, is defined by the ability's module. A new condition must have an **explicitly defined cause, effect, duration, removal requirement and stacking behavior** ([Combat section 7](Combat.md#7-combat-conditions)). An ability never creates a new damage die, HP scale or recovery rate. A harmful ability may use the F12 procedure, which "can resolve ... offensive spells and other applicable abilities" (Combat section 1).

## 6. Action economy and action exceptions (E03-D06, RD-011)

[F11](Time%20and%20Actions.md#4-encounter-action-economy) remains the authoritative owner of action timing and allowances. Its budget is the universal default: one main action, one movement allowance and one reaction per round; the main action may become a second movement, never a reaction; no banking.

- An ability states in **Action cost** which F11 allowance it uses (main action, movement, reaction, incidental or none) and in **Activation** and **Trigger** when it may start.
- A **Reactive** ability uses the round's one reaction and **competes with Defend**. If the user has used the reaction this round, the ability cannot be used. A character who cannot react (for example one that is Dazed, or unaware of the trigger) cannot use it.
- A **Triggered** effect gives **no action**. A reaction **cannot generate further reactions**. A reaction cannot create a recursive chain.
- An **interruption** states in **Trigger** whether it occurs **before**, **in place of** or **after** the triggering event.
- **Incidental** activity never circumvents an ordinary action cost. F11A *Use item* sets the default cost of an item-borne ability: incidental if the use is incidental, movement to draw or switch, main action to retrieve from a pack or to use anything complex, unless the equipment entry or the GM states another cost.
- A **joiner or returner** is governed by [F11 section 4.4](Time%20and%20Actions.md#44-joining-and-leaving-mid-encounter): the round owns the budget; joining or returning grants no reaction or restored action.
- **Sustained** effects state their maintenance requirements (section 8).
- **Ready, Delay, Aim, the dedicated Hide action, Hunker down and the special surprise procedure are Proposed and used in no preset. No ability may depend on them.**

**Action exceptions.** An action exception is written in the **Action cost** field with: the rule overridden, scope, trigger, duration, restrictions and interactions, and the owner approval reference. Each exception needs **individual owner approval and balance verification** (RD-011). **Part 1 approves no exception.** No additional universal action category, mandatory tracker or die exists. Until an exception is approved, the framework cannot express something such as "enhanced reflexes". That is intended. E01-D11 (natural attacks add no action) and E01-D13 (per-mode movement exceptions) will use this same record.

## 7. Costs and resource consumption (E03-D07, RD-012, RD-013, RD-022)

An ability's **Resource cost** names the actual owner of each cost, from **existing resources only**.

- A cost may be **action or time** (F11); **Stamina** (F13); a **count or condition of an item or consumable** ([Inventory Rules](Inventory%20Rules.md) F17, [Resource Depletion and Availability](Resource%20Depletion%20and%20Availability.md)); **materials**; or an **obligation** that a module defines.
- The record says **who owns the resource** (the operator or the asset, RD-022), **when it is charged** (the consumption boundary) and **how it is tracked** (exact, fixed, abstract or dice tracking under RDA, in the proportion the purpose needs). A cost is **charged once**; the same resource is not charged both as activation and as maintenance unless the two costs are explicitly distinct.
- Operator resources and equipment resources are distinct: a successful operator check does not supply missing fuel or charges, and a powered device does not confer training. A shared reserve is recorded once at the supplying asset. Several operators do not multiply a device's consumption unless their actual use does.
- **No universal ability pool, no concentration pool, no "ability points", no mandatory mana system.** The optional Resolve module (F28A) is not an ability pool and is not used by Part 1.
- **Stamina as a cost is allowed only in amounts that a module brings and the owner approves. Part 1 supplies none**, so no ability may cost Stamina until a module's amounts are approved. The emergency exertion module (RD-008-D01 Option A, implemented in [Personal Life](Personal%20Life.md) section 5) grants **permission only** and supplies no Stamina cost; this paragraph is unaffected by it.
- Resource conversion and recharge need a defined source and cost; no self-sustaining loop and no automatic refill on transfer.

## 8. Duration, sustained effects, maintenance and interruption (E03-D08, E03-D09, RD-021)

### 8.1 The lifecycle

An ability uses only the stages it needs, in existing time units: **preparation, activation, onset, active duration, maintenance, suspension, termination and recovery.** Instantaneous, persisting independently, continuously maintained and "until a defined event" are descriptive contracts, not action categories. A persistent effect does not automatically require maintenance.

**Duration** is stated as instantaneous; until the end of a stated turn; a number of rounds; declared elapsed time ([F11 section 1 to 3](Time%20and%20Actions.md#1-shared-clock)); or until a defined event. An effect that lasts "for the scene" uses F11's declared duration, and the GM decides how long a scene lasts. **Start, expiry and next upkeep are recorded only if needed**, against the campaign clock or the encounter round. There is no duplicate countdown for the same effect.

### 8.2 Maintenance

**Maintenance** is stated by actor, required attention, action cost, resource, interval, range, equipment and other continuing prerequisites. Maintenance grants no free action and cannot overlap incompatible exclusive activities ([F11 section 5](Time%20and%20Actions.md#5-concurrent-activity-and-interruptions)): one actor cannot allocate overlapping exclusive active work. Upkeep is charged once, at its defined boundary. A maintenance roll is required **only where real uncertainty exists** (ordinary D100 resolution); routine maintenance needs no repeated checks merely because time passes. There is no universal concentration rule and no concentration pool.

### 8.3 Interruption, suspension, termination

- The record defines its **interruption triggers** and whether each suspends operation, ends maintenance, terminates the effect or prevents completion. Injury or distraction does not automatically interrupt every ability; use the ability's explicit requirements and existing conditions.
- A **suspended** effect keeps its recorded state and **original expiry** unless the record explicitly pauses duration. Resumption must satisfy prerequisites and costs; there is no automatic reset or extension.
- The record states the effect of **incapacitation, unconsciousness, equipment loss, range separation, resource depletion, counteraction and voluntary cessation** where relevant.
- **Termination removes only the continuing effect and its authorized modifiers.** Completed harm, expenditure, obligations and independent consequences persist. Recovery or cooldown is distinct and is specified only if applicable.
- **Extended activation.** An ability whose use is extended work (a ritual of several intervals, for example) uses [Universal Progress Tracking](Universal%20Progress%20Tracking.md) with its sizes, intervals and awards. No ability tracker exists. A separate danger tracker is added only where a genuinely independent developing threat warrants one.

### 8.4 Capacity of sustained effects (clarification 2)

**No universal numerical sustained-effect limit exists.** **Every ability or domain module that sustains an effect must state its maintenance requirements, capacity and compatibility before the ability is available for play.** **Silence never implies unlimited simultaneous sustained effects.** F11 section 5 (one actor cannot give overlapping exclusive active attention) remains the reused exclusive-activity rule, but it is **not** a fallback that makes an ability available when its record is silent. A record that sustains an effect and states no capacity is **incomplete and is not available for play.** No separate maintenance engine exists. The first domain module that sustains effects (expected E04) is the first test of its capacity statement; playtesting must test it.

## 9. Stacking and overlap (E03-D10, RD-005)

### 9.1 The eight interaction questions

There is **no blanket stacking rule** (RD-005). Every ability answers these eight questions in **Interactions**, or marks each inapplicable. An ability that leaves one unanswered is **incomplete**.

1. Can multiple instances of the same effect coexist?
2. Can different abilities producing similar effects coexist?
3. Does reactivation refresh, replace or extend an existing effect?
4. Can the ability be interrupted?
5. Does incapacitation terminate it?
6. Can it be dispelled, disabled or otherwise counteracted?
7. Can it affect the same target repeatedly?
8. Does it interact with existing conditions or resource restrictions?

### 9.2 Existing limits come first (clarification 3)

**Existing stacking restrictions take precedence over any ability.** They are cited, not restated or changed: the same condition never stacks with itself, and distinct conditions combine under Resolution R03 ([F12B](Combat.md#1-conditions)); the highest injury penalty and the highest stress band each count once, and combined injury, stress and condition penalties are capped at −30 in Quick Start, Casual and Standard ([Resolution GM-01](Resolution.md#stacked-penalties-order-and-cap-quick-start-casual-and-standard), U21-D07 for Custom); protective rating counts inside the cap of 3 (section 10.4); assistance is capped at +10; the highest applicable competency bonus counts once, never summed; a temporary attribute effect is counted once in the Modifier ([Attributes](Attributes.md)); the final target is clamped 1 to 99 after summing.

**Binding requirements for every ability:**

- **Every applicable ability explicitly defines its own stacking behavior.** An unspecified interaction **does not permit accumulation**: silence grants no stacking and no extra benefit.
- **Combinations are evaluated collectively as well as individually** (section 13), including passive abilities.
- **Unrestricted action generation, resource loops and duplicate application of the same benefit remain prohibited.**
- **The 1 to 99 resolution clamp is not evidence of mechanical balance** and is never cited as such.
- **No new universal numerical modifier cap is approved or created.**

### 9.3 New conditions

A condition not in the existing list is defined by the ability's module with cause, effect, duration, removal requirement and stacking behavior (Combat section 7), and is not a duplicate of an existing condition merely because a setting introduces a new cause. Supernatural conditions that genuinely restrict a character's capabilities carry explicit resistance, duration and removal ([Psychology section 8](Psychology.md#8-persistent-psychological-conditions)), and do not duplicate penalties already applied for the same impairment (Psychology section 7).

### 9.4 Penalty channels (corrected by the owner's final correction 2)

When an ability imposes a penalty, **the record states which channel it uses**, and **the channel follows the existing owning rules; the ability does not choose it.**

- **A condition is a condition however it is named.** A state that [F12B](Combat.md#1-conditions) defines as a condition, and a new condition defined under section 9.3, takes part in the injury, stress and condition combination and, where in force, the cap. **A condition cannot be relabelled as a temporary attribute Modifier, or described as anything else, to evade the applicable penalty cap.**
- **A temporary attribute Modifier** is only a net temporary numerical adjustment that [Attributes](Attributes.md) explicitly authorizes for that attribute. It is counted once, changes only the Modifier and never Base, and follows the governing stacking restrictions. It is not a way to deliver a condition's penalty.
- **Existing configuration is preserved unchanged:** the order and cap of stacked penalties in [Resolution GM-01](Resolution.md#stacked-penalties-order-and-cap-quick-start-casual-and-standard) (cap in Quick Start, Casual and Standard; none in Advanced and Simulation; Custom per U21-D07), and the raw feasibility test, are not changed by any ability.
- **Authorized difficulty and situational modifiers are preserved.** An ability's effect on a check's target that the owning rules treat as a distinct situational modifier is applied once under [Resolution R03](Resolution.md#r03-difficulty-and-modifier-handling), outside the cap as Resolution R03 and GM-01 already provide; it is neither a condition nor a Modifier by relabelling.
- Neither channel may apply the same impairment twice, and the combination is assessed collectively (section 9.2).

This statement changes no rule and no number. It records what the compatibility check found ([Core Compatibility Check](../Validation/Release%20Acceptance/E03%20Evidence/Core%20Compatibility%20Check.md), observation O1) and the owner's correction.

## 10. Resistance, immunity, vulnerability and protection (E03-D11, RD-014, E01-D10)

### 10.1 Two different things

**Resistance checks** decide **whether an effect successfully affects a target.** **Harm protection** reduces **applicable harm** through the existing protection procedure, including its cap of 3. The cap of 3 applies **only to harm protection** and is **not** applied to unrelated resistance checks (clarification 4).

### 10.2 The record names an existing resistance procedure

**Interactions** states which existing procedure applies, or that none is needed because the effect is harmless or cooperative:

| Procedure | Where it applies | Owner |
|---|---|---|
| The defender's reaction against an attack (D100 opposed, declared before the roll) | An ability that makes an attack | [Combat section 1](Combat.md#1-universal-combat-resolution) |
| DEX evasion as a reaction | An area effect | [F12B area effects](Combat.md#8-area-effects) |
| The CON resistance check | An exposure (poison-like, affliction-like) | [F13 exposure](Injuries%20and%20Recovery.md) |
| The WIL pressure check | A stress or pressure event | [Psychology](Psychology.md) |
| An opposed check under Resolution R01 and R06 | Active opposition | [Resolution](Resolution.md) |
| A passive difficulty on the Resolution R03 ladder | A passive resistance step (RD-014 item 5) | [Resolution R03](Resolution.md#r03-difficulty-and-modifier-handling) |
| None | The effect is harmless or cooperative | |

### 10.3 When no adequate approved procedure exists (corrected by the owner's final correction 3)

**Most non-harm effects are unaffected.** An effect that is harmless or cooperative needs no resistance. An effect whose resistance an existing procedure resolves adequately (the list in section 10.2, including an opposed check or a passive step on the Resolution R03 ladder) is valid and uses that procedure. Nothing here excludes such an effect.

**The restriction applies to one case only:** a non-harm effect that **requires resistance** (it can be opposed, avoided or shrugged off, and the outcome depends on that) and for which **no adequate approved resistance procedure exists**, for example an effect that imposes an impairment on one target without an attack roll and that none of the existing procedures can resolve (finding BF05). **Such an effect is unavailable for play. The owning module must propose an explicit procedure for owner approval before introducing it. The framework forbids silent invention.** A broadly reusable procedure, once approved, is added to this section as an **approved extension** rather than duplicated across downstream modules. Part 1 approves none. "No mind control" ([Social Interaction](Social%20Interaction.md)) stays: any mental or information effect brings its own limits (E04 and E07).

**Sustained abilities are separate and unchanged:** a sustained ability must define its maintenance capacity and compatibility before it is available for play (section 8.4), whether or not it needs resistance.

### 10.4 Protection, immunity and vulnerability (E01-D10)

Protection from harm is the single procedure approved in E01-D10: a **rating of 0 to 3 for a named kind of harm**, counted **inside the cap of 3** together with armor and any other protection, counting only against the kind of harm it protects against; **vulnerability raises the harm profile one step**; and **exceptional immunity** exists only through a specifically approved module or profile, with no unrestricted stacking, additional numerical value or duplicate resistance system. Protection from any ability counts inside the cap of 3. Combat section 5 requires future modules to define how additional protection interacts with the cap; magical barriers, natural armor and technological shields never stack without it.

**Link to the E01 rule file (BF06 closed).** The E01 rule file now exists: [Species and Physiology section 9](Species%20and%20Physiology.md#9-natural-armor-resistance-immunity-and-vulnerability-e01-d10-owner-clarification) states natural protection, vulnerability and immunity as one rule. Innate abilities of a species are written in this framework: [Species and Physiology section 7](Species%20and%20Physiology.md#7-innate-abilities-e01-d08-owner-clarification).

### 10.5 The shared resistance procedure (approved extension, CF-172; binding clarification 6)

This is the **reusable procedure** that section 10.3 asks owning modules to propose. It is approved by the owner for **magic, psychic abilities, curses and every other module** that needs a non-harm effect resisted. It adds **no die, number, pool, action or statistic**: it only fixes which existing procedure applies, so nobody chooses one afterwards.

**Each effect record states three things in its Interactions field, and they are not interchangeable at the GM's discretion:**

| The record states | Allowed values (all existing) |
|---|---|
| **The procedure** | **Opposed:** the source makes the ability's own check and the target makes a resistance check, resolved as an opposed check under Resolution. **Passive:** the target makes one check against a named difficulty on the Resolution R03 ladder, used where no actor opposes (a standing hazard, a persisting effect, an effect set earlier). **None:** the effect is harmless or cooperative |
| **The governing attribute** | One of the existing attributes the owning rules already use for resistance: **CON** for bodily exposure, **WIL** for pressure or mental strain, **DEX** for evasion of an area. A module may name another existing attribute only where an existing rule already does |
| **The outcome determination** | **Opposed:** outcome degree first, then signed margin, with the existing tie procedure. The effect applies only where the source's result strictly beats the target's. **Passive:** the effect applies on a failed resistance check and not on a success. In both, any scaling by degree is the one the record states under **Scaling**; if it states none, the effect applies in full or not at all |

**Rules.** A record that needs resistance and does not state all three is unavailable for play (section 10.3). The GM may not switch an effect from opposed to passive, or change the attribute, during play. The cap of 3 stays with harm protection only and is never applied to these checks. Resistance never grants an extra action or reaction: the target's one reaction (Time and Actions) is used only where the record names a reaction defense. A persisting effect is resisted again only where the record's Maintenance or Termination says so.

**Examples (non-normative).** An effect that dulls a target's senses: opposed, source check against the target's **CON**; applies on a strictly higher source result. A frightening presence: passive, **WIL** against a stated ladder difficulty. A beneficial aura on an ally: none.

## 11. Counteracting, suppression and dispelling (E03-D12, RD-014)

1. **Counteracting** is an authorized attempt to prevent, interrupt, suppress, remove or neutralize an effect. Four outcomes are distinct: **interruption** prevents completion; **suppression** temporarily disables operation; **removal** ends an existing effect; **neutralization** addresses its active cause where the effect permits.
2. The effect's record (in **Interactions**) says whether it can be counteracted, by which methods, at which stages, with what prerequisites, and what successful and unsuccessful counteraction do.
3. **Compatibility is decided before rolling.** A mundane tool may interrupt a physical source but cannot automatically dispel a supernatural effect; a magical countermeasure does not automatically neutralize technology or poison.
4. **Operator competence** (skill, competency, ordinary modifiers) and **effect potency** (the resistance or magnitude the approved record gives it) are separate and never double-counted; the same competence is not both an opposing check and a duplicate difficulty penalty. **Potency is stated on the existing Resolution R03 ladder** (a passive step) or as active opposition under Resolution R01; there is no potency scale, no universal potency statistic and no automatic extra attribute. The choice of ladder step or opposed check is provisional and for calibration.
5. Routine counteraction needs no roll; impossible needs none; uncertain uses one ordinary D100 resolution, opposed when the effect authorizes active opposition and passive otherwise.
6. **Declare** the target, intended outcome, method, timing, action cost and foreseeable consequences before resolving. A **reactive counteraction uses the authorized reaction**; a main-action countermeasure is not a free interrupt.
7. **Suppression keeps the original duration** unless the record states otherwise; it does not pause time, refund resources or reset maintenance. **Removal does not undo completed harm** or other completed consequences.
8. A **failed attempt costs its time and resources.** No retry without changed circumstances or an authorized retry cost (Resolution R02). No unlimited rerolls.
9. Multiple effects on a target remain distinct; counteracting one does not remove unrelated conditions or sources. An area countermeasure affects several compatible effects only where expressly defined. A continuing physical cause, sustained effect or bound entity may require source removal rather than a check against its consequence; treatment, repair, hazard mitigation and interruption rules stay authoritative.
10. **No universal counterspell resource, no potency scale, no automatic cancellation hierarchy and no new dice system exists.**

## 12. Access, acquisition and prerequisites (E03-D13, RD-018, RD-019)

### 12.1 Five distinct gates

1. The ability **exists in the game's profile.**
2. The character is **eligible to acquire** it.
3. The character **has acquired** it.
4. The character is **permitted to activate** it (continuing requirements, equipment, affiliation, permission).
5. The intended effect is **feasible** (awareness, action, resources, target, range, environment).

**Meeting one gate does not satisfy another.** Each ability names its acquisition route and prerequisites in **Prerequisites** and **Acquisition**. A restriction states whether it applies to acquisition, activation, maintenance, target eligibility or effect operation, and is not duplicated at several stages without distinct consequences. Exceptions identify the rule overridden, scope, precedence and duration.

### 12.2 Acquisition uses the existing rules

Acquisition uses the existing creation allocation ([Character Creation](Character%20Creation.md) stage 13, "Optional traits, talents and abilities", Configurable), advancement and unlock rules ([Advancement and Training](Advancement%20and%20Training.md), including class abilities and supernatural development; [Competencies](Competencies.md) class interface: not every ability is a five-level competency) and the competency level or separate training the record names. **Part 1 adds no creation budget.** A class, species, occupation or affiliation grants only what it explicitly authorizes; no competence is implied. Learning is **credited once**; no duplicate credit.

**No** eligibility score, permission currency, ability ledger, separate ability advancement track or new currency exists. CDR is not a currency.

### 12.3 Continuing requirements and temporary inability

**Permanent acquisition prerequisites are kept apart from continuing activation requirements.** Losing a focus, tool, power source or compatible installed equipment stops use without erasing what is learned. **Temporary inability to activate is not loss of the ability. Regaining access does not refund resources or reset duration.** Cross-module access implies no interchangeable resources, automatic cross-training or stacking.

### 12.4 Duplicate acquisition

A second source of the same ability gives access to the same record, not a second ability. The record states whether a second source changes anything (section 9). Whether an ability continues when an item-borne source is destroyed is stated in **Prerequisites**; the item rules handle the item. Equipment extensions for enchanted, cybernetic and advanced items remain "proposed equipment extensions, not approved item mechanics" ([Inventory Rules section 10](Inventory%20Rules.md)); an item-borne ability waits on the item properties of E14 and E16 for anything beyond the record.

## 13. Balance review (E03-D14, RD-012)

The twelve evaluation dimensions are a **development checklist for every ability**, not character statistics and not a score: **Access** (who can acquire it), **Investment** (training, advancement or acquisition required), **Effectiveness** (how reliably it works), **Magnitude** (how substantial the effect), **Versatility** (how many problems it solves), **Action economy** (actions and time), **Resource cost** (what is expended), **Sustainability** (how frequently it can be used), **Risk** (adverse consequences), **Restrictions** (when it is unavailable), **Counterplay** (how opposition can resist, mitigate or prevent it) and **Opportunity cost** (alternatives sacrificed).

The review result is development metadata (section 4.2), not a record field and not a number. **Balance is contextual** (RD-012 Option B); no numerical equivalence or balance score exists.

**The thirteen restrictions are acceptance rules.** Ordinary characters must remain meaningful contributors. Extraordinary abilities must not automatically invalidate ordinary skills or competencies. Greater power may require greater investment, restrictions or meaningful trade-offs. Resource costs must be relevant to actual gameplay. **Passive abilities require balance evaluation just as active abilities do. Ability combinations must be evaluated for unintended cumulative effects.** No unrestricted action generation or resource recovery loops. Counterplay must be appropriate to the ability and setting. **No mandatory universal extraordinary ability resource pool.** **No automatic character-level scaling.** Balance must account for noncombat utility as well as combat effectiveness. Games may establish different power expectations through approved profiles. **Numerical calibration and human playtesting remain mandatory before final mechanical acceptance.** Passing the checklist does not accept a downstream package.

## 14. Records on character sheets and for the GM (E03-D15)

**Character record, per ability held:** its name or identifier, its source, and the state that actually matters in play (active, suspended, start, expiry, next upkeep) **when it matters**, plus the table reference (section 4.4). **No new sheet page, no per-ability tracker, no required field when the module is off.** Resource state is recorded **once**, where the resource lives (the item, the character or the campaign clock). The GM holds the development records by reference. Acquisition and ongoing restrictions are recorded once on the character or relevant asset record.

Per [Universal Character Sheet Architecture](../Characters/Universal%20Character%20Sheet%20Architecture.md), each module owns its record fields and the sheet records and presents; it never calculates. The printable layout waits, as that architecture requires, until after E01 to E18. Ability cards are optional Phase 4 material (RD-005); the printable [Spell and Ability Card](../Templates/SPELL-AND-ABILITY-CARD.md) template now exists (Closing Package 2) and the printable sheets are in [Character Sheets](../Characters/Character%20Sheets/README.md). This rule designs neither.

## 15. Profiles, presets and module changes (E03-D16, RD-018)

- **Profile validation.** A game profile lists which abilities exist. Dependencies must resolve before an ability is enabled: if an included ability requires an excluded skill, resource or module, the profile gives an **approved alternative or excludes the ability**. Nothing is silently granted or substituted. A **missing dependency is refused**, and an excluded ability **cannot be acquired** merely because it exists in the master catalogue. Existence in a setting is not availability to a character, and RDA governs scarcity, not existence.
- **Profile changes mid-campaign** preserve earned qualifications, possessions and running effects; present feasibility is judged separately from retained knowledge. No second creation budget, automatic loss of earned competence or free adaptation.
- **Disabling the module (clarification 5).** Disabling preserves **acquired knowledge, possessions, historical consequences and necessary state records.** **Preservation of state does not authorize continuing mechanical benefits** from a disabled module. The existing module continuity rule applies and is cited, not changed ([Optional Rules, module changes and event continuity](Optional%20Rules.md#module-configuration-table)): disabling suspends future scheduled effects without erasing identity, visibility or history; re-enabling does not resume them automatically and the GM approves and confirms prerequisites. **Re-enabling does not restore expired effects, refund resources or reset durations**; overdue or invalid effects are reviewed rather than replayed.
- **Presets** change record detail only, never outcomes (section 2).

## 16. Examples (non-normative)

Illustrations only. **Not approved abilities, not game content, and not rules.** They contain no numerical value other than numbers that already exist in the rules they cite. A game that uses an example writes its own record and brings it for approval.

### 16.1 Four compact records across genres

**A. Interposing guard (reactive).**

| Field | Entry |
|---|---|
| Activation | Reactive |
| Trigger | An attack the user is aware of, against the user or a character within reach. Used before the attack is resolved |
| Action cost | The reaction. If the user has already used it this round, the ability cannot be used |
| Resolution | Uncertain; the one governing procedure is a D100 on the stated skill |
| Effect | On success, protection of [game value] against the named harm kind for that one attack, counted inside the cap of 3 |
| Duration | The one attack |
| Interactions | Same effect twice: does not stack. Interruptible: no. Counteractable: no. Target hit again: a new use needs the reaction again. Resistance: not applicable (defensive) |

*Shows:* a reactive ability competes with Defend (section 6), states its timing against the trigger, uses the cap of 3 (section 10.4) and has one governing procedure (section 5).

**B. Servo-assisted lift (technological or augmented).**

| Field | Entry |
|---|---|
| Activation | Active, while powered |
| Prerequisites | A compatible installed augmentation; power available |
| Acquisition | Installed; use needs no additional training beyond the lift's governing skill |
| Action cost | The same action the lift would cost unaided |
| Resource cost | Power from the augmentation's own reserve (owned by the asset, not the character) |
| Effect | A temporary Modifier to the stated attribute for the declared task only (penalty channel: attribute Modifier, counted once) |
| Termination | Power depleted; augmentation disabled |
| Recovery | The reserve recharges by the equipment's own rule |

*Shows:* operator capability and device power are separate (section 7); losing power stops use without losing the ability (section 12.3).

**C. Read the room (information effect).**

| Field | Entry |
|---|---|
| Activation | Active |
| Action cost | Main action |
| Target, Range | One being, within near |
| Resolution | Uncertain; one governing opposed check against the target's relevant skill, or a passive step if the target is unaware |
| Effect | The user learns a general emotional state. Never thoughts, never certainty, never a fact an essential clue depends on |
| Outcome variations | A strong or better degree adds a small extra detail (fictional benefit only) |

*Shows:* an information effect keeps its limits (section 5) and does not replace an independent route to the essential conclusion.

**D. Field improviser (nonmagical talent).**

| Field | Entry |
|---|---|
| Activation | Active |
| Prerequisites | A stated competency level in repair work |
| Action cost | The cost the repair would normally take; no exception |
| Effect | A repair made without the usual tools carries a stated fictional limit instead of a penalty. It never grants materials or time |
| Dependencies | F21 repair; F17 condition |

*Shows:* a game with no magic uses the same record and unlock rules, with the module on and everything else off (section 2).

### 16.1A Complete illustrative record and its table reference (non-normative; owner correction 1)

This is the existing illustrative ability A (interposing guard) written out in full: **all twenty-five fields**, then the matching table reference. It is **not an approved ability, not a rule and not game content**. It adds no mechanic and no numerical value; "[game value]" marks what a game would supply. A field that does not apply is marked so, as the development record requires.

**Development record**

| # | Field | Entry |
|---:|---|---|
| 1 | Ability ID | [game-supplied identifier, F27 convention] |
| 2 | Name | Interposing guard |
| 3 | Category | Combat maneuver (a label only) |
| 4 | Description | The user steps into the way of an incoming attack to shield themself or someone within reach |
| 5 | Prerequisites | A stated skill or competency level [game value]; awareness of the attack. Gates 1 to 4 of section 12.1 must be met |
| 6 | Acquisition | An existing creation, advancement or unlock route [game value]. No separate budget |
| 7 | Activation | Reactive |
| 8 | Trigger | An attack the user is aware of, against the user or a character within reach. The effect falls before the attack is resolved |
| 9 | Action cost | The reaction. If the user has already used it this round, the ability cannot be used. No action exception |
| 10 | Resource cost | Inapplicable: the reaction is the only cost, recorded under Action cost |
| 11 | Target | The user, or one character within reach |
| 12 | Range | Engaged |
| 13 | Area of effect | Inapplicable: single target |
| 14 | Resolution | Uncertain. The one governing procedure is a D100 on the stated skill (Resolution R01), at the Resolution R03 difficulty the GM sets. The attack itself is resolved afterwards by its own owning procedure |
| 15 | Effect | On success, protection of [game value] against the named kind of harm for that one attack, counted inside the cap of 3. Harm and its D20 roll are applied by F12. No condition and no attribute Modifier is imposed, so no penalty channel arises |
| 16 | Outcome variations | Standard or better: the protection applies. Strong or better: a small fictional benefit only. Failure: no protection and the attack resolves normally. Critical failure: the declared consequence and complication of Resolution R01 |
| 17 | Duration | The one attack |
| 18 | Maintenance | Inapplicable: not sustained, so no capacity statement is needed |
| 19 | Termination | The attack is resolved. A new use needs the reaction again |
| 20 | Recovery | Inapplicable: no cooldown; the reaction renews at the normal round boundary |
| 21 | Restrictions | Unavailable when the reaction is spent, when the user cannot react (for example Dazed) or is unaware of the attack. Protects only against the named kind of harm. Immunity: none |
| 22 | Interactions | **Same effect twice:** does not stack. **Different abilities with similar effects:** protection from every source counts inside the cap of 3; silence grants no accumulation. **Reactivation:** not applicable within one attack. **Interruptible:** no. **Incapacitation:** an incapacitated user cannot react, so it cannot start. **Counteracted:** no. **Same target repeatedly:** each new attack needs a new use and the reaction. **Existing conditions and resources:** a condition that removes the reaction blocks it; no resource is used. **Resistance:** not applicable (defensive); the attack's own procedure applies. **Stacking behavior:** as stated above. **Counteraction:** none |
| 23 | Scaling | Inapplicable: none stated; no automatic scaling |
| 24 | Dependencies | F11 section 4 (reaction); Combat section 1 (attack and defense) and section 5 (protection, cap of 3); Resolution R01, R03 and R06; F12B (conditions that remove the reaction) |
| 25 | Examples | Inapplicable: the record is itself the illustration |

**Table reference (the same ability, play-time form)**

| Item | Entry |
|---|---|
| Name | Interposing guard |
| Activation | Reactive |
| Cost | Your reaction for the round |
| Target and range | You, or one character within reach (engaged) |
| Resolution | One D100 on the stated skill |
| Effect | Protection of [game value] against the named harm for that one attack |
| Duration | The one attack |
| Applicable restrictions | Not if your reaction is spent, you cannot react or you are unaware of the attack |
| Qualification needed to resolve it | The protection counts inside the cap of 3 with armor and any other protection, and only against the named kind of harm; it does not stack with itself |

*Shows:* every field of the development record is either answered or marked inapplicable, and the table reference carries what play needs plus the qualification, with no content that the record lacks.

### 16.2 Two further examples

**E. Corrosive spit (extraordinary creature).** Active; uses the creature's main action. An ordinary attack check against the target's defense; on a hit the harm profile applies as for any attack, and a stated condition rider follows F12B (cause, effect, duration, removal; the same condition never stacks with itself). Armor counts only if it protects against that harm kind. A creature immune to the effect is immune only under an approved profile (E01-D10). *Shows:* a creature-sized record using existing attack and condition rules and no new dice.

**F. Sanctuary blessing (sustained).** Sustained; the maintainer must stay conscious, within near of the protected, and spend a stated attention. A second source of the same blessing does not stack with the first. Suppression by an authorized counteraction keeps the original expiry. If the maintainer is incapacitated the record says whether it ends or is suspended. The record states its capacity and compatibility, or it is not available for play (section 8.4). *Shows:* the lifecycle, stacking, counteraction and the capacity statement.

### 16.3 Fit tests for other domains (sentences that must remain true)

| Domain | Sentence |
|---|---|
| Summoning | The summoner gains no extra personal action because another being exists; the being takes its own turn |
| Transformation | Form changes capabilities, not identity; HP and Stamina continue and a changed maximum refills nothing |
| Ritual | Collaborative work uses Universal Progress Tracking and Resolution R02 assistance, not a new tracker |
| Psychic | An information effect never fully reveals the truth and never overrides player choice |
| Divine | Access comes from a source with stated terms, not from a belief system the Foundation requires |

### 16.4 Scenario tests

| Scenario | Expected result |
|---|---|
| Reaction already used | A reactive ability cannot be used; no exception applies unless one is approved |
| Duplicate acquisition | A second source gives access to the same record; the record says whether anything changes |
| Lost prerequisite, then restored | The ability is not lost; activation is blocked while the requirement is missing; resources and expiry are not refunded when access returns |
| Two similar effects | Existing stacking limits apply; silence grants no accumulation; a record that has not answered is incomplete |
| Non-magical game, talents only | Module on, no magical fields; no pool, no mana, no extra rolls |
| Module switched off mid-campaign | Future scheduled effects suspend; identity, knowledge and history keep; no continuing benefit; re-enabling needs GM confirmation and restores no expired effect |
| Suppression then expiry | Suppressed effect keeps its original expiry; it does not pause unless stated |
| Maintainer incapacitated | The record's stated termination or suspension applies |
| A condition with no existing name | The module defines cause, effect, duration, removal and stacking |
| Sustaining record with no capacity statement | Incomplete; not available for play |
| Non-harm effect that requires resistance, no adequate approved procedure | Unavailable for play until an owner-approved procedure exists |
| Harmless or cooperative effect, or one an existing procedure resolves | Valid; uses that procedure or none |
| Item-borne ability, item destroyed | Item rules handle the item; whether the ability exists apart from it is stated in Prerequisites |

---

# Part 2. Talents, traits, advantages and disadvantages (E03-M2)

**Status.** Implemented and self-verified 2026-12-24; independent verification, owner acceptance, calibration and playtesting outstanding. Approval authority: owner decisions E03-M2-D01 to D08 (Option A each) of the [E03 Part 2 package](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/fd8cd9e03aa3b44dbf8cf020bae993791631c2ba/Development/E03-Part-2-Consolidated-Owner-Decision-Package.md) and the nine binding clarifications, approved 2026-12-24 23:20Z and recorded as CF-172. Part 2 **adds no field, die, pool, currency, number, action category or action exception.** It is part of the existing elective module E03-ABIL.

## 17. The four words (E03-M2-D01)

| Word | Meaning | Mechanical? |
|---|---|---|
| **Ability** | Any capability written as an ability record (section 3) | Yes |
| **Talent** | A chosen or granted **ability record** with Category **Talent**: something a character learns, is trained in or is given, beyond ordinary use of skills and competencies | Yes |
| **Disadvantage** | An **ability record** with Category **Disadvantage**, whose effect is a limitation on its holder | Yes |
| **Trait** | Keeps its F07A meaning: a personality prompt with **no modifiers** and no mechanical effect | No |
| **Advantage** | Keeps its F07 stage 15 meaning: the one primary background advantage, grounded, with **no automatic modifier**. Where a game wants an advantage to have a mechanical effect, that effect is written as a **talent** and the advantage names it | No, unless written as a talent |

No rule outside this file is rewritten. **A game that wants a "mechanical trait" calls it a talent or a disadvantage.** The Category field remains a label (section 3) and grants nothing. Talent and Disadvantage are two Category values among the games' own; a game may add others.

## 18. Talents (E03-M2-D02, D05)

**Acquisition uses only existing routes** (section 12.2). A talent is obtained by (1) a **grant** from a species profile, class, occupation or affiliation that explicitly authorizes it, or (2) **advancement** through the existing training rules the record names (training project, competency level or other prerequisite, [Advancement and Training](Advancement%20and%20Training.md) section 6). There is **no talent budget, no talent point, no experience currency and no separate advancement track.** CDR is not a currency.

**How many a character may take at creation is a game-profile field with no Foundation default.** The profile states the count (including none). A creation grant does not give a second starting package. The collective balance review (section 13) is the check on a character's talents taken together. No hard cap exists in the Foundation.

**What a talent may do.** A talent record may only:

1. **Unlock** a use, access or permission through the five gates (section 12.1);
2. **Apply an existing mechanic by reference** (for example the existing assistance bonus, the existing Push, a natural-attack rule, an existing protection rule inside its cap);
3. Carry a **situational Modifier whose value is supplied in the game's profile and approved by the owner**, tested under sections 9 and 13.

The Foundation supplies **no modifier value, no action exception and no talent catalogue.** A talent never grants an extra action or reaction (section 6) and never changes a rule it does not name.

**Extensions remain possible (binding clarification 1).** The forms above are the forms **approved today**. They do not permanently prohibit a later owner-approved mechanical extension, which is added to this section as an approved extension and must remain compatible with the Universal Ability Framework (sections 4 to 15).

## 19. Disadvantages (E03-M2-D03, D04, D08)

**Nothing is given back.** A disadvantage gives **no creation points, no extra skills, no extra talents and no advancement benefit.** It is voluntary. Where the table has elected the optional Resolve module (F28A), a disadvantage may earn Resolve **only under F28A's own earning rule**; Part 2 adds no amount.

**Mechanical form.** A disadvantage acts only through channels that already exist:

| Channel | Rule that owns it |
|---|---|
| A **condition** | F12B conditions |
| A **restriction** on activation, access, acquisition, target or effect (section 12.1) | Part 1 |
| A **situational Modifier** through the penalty channel the owning rule already uses | Section 9.4; the cap of 3 and Resolution R03 unchanged |
| A **complication** the GM offers when a stated trigger occurs | Part 1 Trigger and Termination fields |

**No automatic failure. No new numeric penalty. No second penalty from the same cause.** A condition cannot be relabelled as an attribute Modifier to evade a cap (section 9.4). Each disadvantage is **one record** whose **Trigger** states when it applies and whose **Termination** states when it ends; an ability that does not state both is not available for play.

**Safeguard (D08).** A disadvantage models an **in-fiction limitation only**. It never defines a real-world group, disability or health condition as a character flaw. A disadvantage touching mental or emotional experience follows the negotiated rules of [Psychology](Psychology.md) (player and GM agreement, review, no forced play). **A player may decline any disadvantage.**

## 20. Changing, replacing and losing (E03-M2-D06)

- **No free swap.** A talent is changed or replaced only by an in-play event or by advancement under the existing training rules, with GM agreement. There is no respec.
- A disadvantage **ends by its stated end condition** or by table agreement through play. It is never bought off with points.
- **Losing a prerequisite suspends use and does not erase what was learned; restoring it restores use** (section 12.3). Regaining access does not refund resources or reset duration.
- A **duplicate source** gives the same record once (section 12.4). A second source changes only what the record states.

## 21. Switches and independence (E03-M2-D07, binding clarification 2)

Part 2 is **part of E03-ABIL**, not a new module and not a new index entry. A profile switches **talents** and **disadvantages** on **separately**, and **both are off unless the profile turns them on.** No preset changes name.

**Module independence.** Switching talents or disadvantages off **never disables** innate species abilities (E01), class-granted abilities (E02), magic (E04), psychic powers or any other ability governed by Part 1. Those abilities remain valid records under the framework whatever the talent and disadvantage switches say. Module continuity (section 15) is unchanged: preserved records give no continuing benefit while their module is off and nothing is restored on re-enabling.

## 22. Records and sheets (Part 2)

A talent or disadvantage uses the **same 25-field record** and the same sheet entry (section 14). **No field is added.** Category is **Talent** or **Disadvantage**. A disadvantage's Trigger and Termination are required content (section 19). The [Ability template](../Templates/ABILITY.md) carries the two labels as prompts.

## 23. Examples and tests (non-normative)

*[game value] marks something a game would supply. These examples approve nothing.*

1. **Talent as an unlock (three genres).** A "field medic" talent: Prerequisites a competency level; Effect: the holder may attempt a treatment the ordinary rules allow only with a kit, using improvised supplies, at the existing difficulty; no new modifier. The same record shape serves a fantasy herbalist and a starship surgeon.
2. **Talent that applies an existing mechanic.** "Steady hands": the holder counts as a helper under the existing assistance rule for a named task. No new bonus is written; the existing +5 applies.
3. **Disadvantage.** "Fear of deep water": Trigger: the holder must enter deep water; Effect: the existing pressure check (Psychology) applies at the difficulty the GM states; Termination: ends when the holder resolves the fear through the negotiated Psychology procedure or the table agrees. No points returned.
4. **A game with talents off.** Everything else works: species, class, magic records remain valid (section 21).
5. **Classless character.** Takes talents only by grant or training, never from a point pool.

**Scenario tests that must remain true.** Duplicate acquisition gives one record. Lost prerequisite suspends and restoration resumes. A condition-based disadvantage cannot be relabelled. Disabling disadvantages leaves innate abilities valid. A talent grants no action or reaction. A disadvantage returns nothing.

---

# Open items inherited by downstream packages

Recorded on approval (package section 15); **not resolved by Part 1** and not to be assumed resolved by any later package.

| # | Requirement | Owner of the work |
|---|---|---|
| 1 | **Stamina expenditure.** No approved Stamina spending amount exists. A module may make an ability cost Stamina only in amounts it brings and the owner approves (section 7) | The first domain module that needs one (expected E04) |
| 2 | **Sustained-effect capacity.** Each domain module states maintenance, capacity and compatibility before its abilities are available; playtesting must test them (section 8.4) | Each domain module; E04-M1 first |
| 3 | **Non-harm resistance procedures.** A non-harm effect that requires resistance and has no adequate approved procedure is unavailable until the owning module proposes one and the owner approves it; a broadly reusable one is added to section 10 by approved extension | Each owning module (E07-M1 for mental effects); owner approval | **Shared procedure approved (CF-172): section 10.5.** Each owning module still names its three required statements and any further procedure for a different need needs owner approval
| 4 | **Stacking definitions and combination review.** Each ability defines its stacking; combinations are reviewed collectively; calibration and playtesting remain mandatory (sections 9 and 13) | Each domain module; E17-M2 final check |
| 5 | **Module continuity wording.** The continuity rule in Optional Rules is cited, not changed (section 15) | Done in Part 1; stands |
| 6 | **Fifteen-topic core compatibility check.** Performed before any rule was written: no genuine conflict ([record](../Validation/Release%20Acceptance/E03%20Evidence/Core%20Compatibility%20Check.md)) | Done; awaits Atlas's independent verification |
| 7 | **E01 link.** Done: section 10.4 now links the E01 rule file (E01 implemented and self-verified 2026-12-24) | Done |
| 8 | **Action exceptions, calibration and playtesting** remain with the downstream packages and the closing calibration and playtest work (FEX-40). Trait wording is settled by Part 2 section 17 (CF-172) | Domain modules |

---

# Acceptance reference

Acceptance criteria AC01 to AC31 (the twenty-six original criteria and the five supplementary criteria of section 11A of the package) are stated in the [package](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/fd8cd9e03aa3b44dbf8cf020bae993791631c2ba/Development/E03-Part-1-Baseline-Review-and-Owner-Decision-Package.md#11-acceptance-criteria). Where a criterion carries a clarification, the clarified reading governs. Evidence of their desk verification is in [E03 Implementation and Verification](../Validation/Release%20Acceptance/E03%20Evidence/Implementation%20and%20Verification.md). Desk verification is not independent verification, calibration or human playtesting, and none of those has been performed.
