# Wave 6 Consolidated Owner Decision Package: E12-Ma and E16-M2

> **Approval record (CF-244).** Owner approved Option A for all 11 decisions of this package on 2026-12-25 00:22Z, subject to binding clarifications 23 to 28 (recorded in full in CF-244; a clarification governs where it adds to an option). The package text below is preserved as presented. **Implementation is not started and not yet released:** it is authorized once the mandatory acceptance gates are met (E12-Ma needs accepted E11-M1 and E12-Mb; E16-M2 needs accepted E05-M2), with no further authorization required.

Prepared 2026-12-25 for Jason, to be read with the [Wave 5 package](Wave-5-Consolidated-Owner-Decision-Package.md), which you approved with binding clarifications 16 to 22, and the [Wave 4 package](Wave-4-Consolidated-Owner-Decision-Package.md), now accepted. Read-only: nothing here is approved, no rule text exists, nothing is committed. Baseline: Cindrix main `72f1857` and the approved Development Plan. Prepared concurrently with Wave 5 implementation under AGENTS.md section 11 (CF-166, CF-171): only genuinely unresolved mechanical decisions, no baseline audit, no approved decision reopened.

## 1. How to answer

Option A is the recommendation everywhere. "A for all" approves the package. There are eleven decisions: **E12-Ma-D01 to D07** (mounted and vehicle combat, which includes plan Decision 15) and **E16-M2-D01 to D04** (advanced equipment and enchantment integration).

Every recommendation keeps to what is approved: no new die, pool, currency, action allowance, action exception or advancement track, no catalogue, and no number unless an option says so and flags it provisional. Option A never adds a number.

## 2. Eligibility and gates (from the approved plan, not a new audit)

| Milestone | Needs | Gate: accepted before it starts | Decisions |
|---|---|---|---|
| E12-Ma mounted and vehicle combat | E11-M1, E16-M1 | E11-M1 (Wave 5). E16-M1 accepted. Where a mount or vehicle moves through air or water, it uses the E12-Mb profile, also Wave 5 | 7 |
| E16-M2 advanced equipment and enchantment integration | E05-M2, E14-M1, E16-M1 | E05-M2 (Wave 5). E14-M1 and E16-M1 accepted | 4 |

Both milestones are Wave 6 and can run in parallel after Wave 5 is accepted. Not asked here, because their gates are in Wave 6 or later: E12-Mc (large vessels and spacecraft, wave 7), E13-M1 (mass combat, wave 8, plan Decision 16), E17-M2 (wave 9) and E18-M2 (wave 10).

## 3. Applied directly, not asked again

| Applied | Source |
|---|---|
| One shared command limit, max(1, floor(PRE/25)). Any entity under effective player tactical control counts, whatever its origin. Directing gives no free action. Each being acts on its own turn | E08-M1-D01 (CF-205), clarification 11 |
| A mount is a creature record with the Travel profile. Training belongs to the animal's record and records the trainer's real time and expense. Receiving information through a companion grants no extra observation, investigation, spellcasting or combat action | E11-M1; Wave 5 clarification 18 |
| Horse results and F19A travel values are unchanged. Gallop is infeasible on broken terrain | F19A; CF-024 |
| Combat is theater of the mind. Range bands engaged, near, far, out of reach. No grid | Combat |
| Passive protection and active defense are distinct. Active defense uses the one existing reaction. Combined harm protection is capped at 3. No extra reaction | Authorization clarification 9; E16-M1-D02 |
| The cap of 3 does not apply to ordinary environmental isolation, breathing support or physiological prevention of exposure. Environmental protection grants no unrelated harm immunity. No oxygen tracker | Wave 5 clarification 19 |
| Collective entities and coordinated groups are distinct. Splitting or combining preserves injuries, losses and capabilities, restores no Health and multiplies no actions | Clarification 8; E10-M1-D03 |
| Morale resolves per group or individual using the group's Willpower. No morale statistic | Clarification 7; E10-M1-D01 |
| An enchantment record states whether its effect is suspended, destroyed or recoverable when the host is damaged or destroyed. Transfer preserves charges, duration, restrictions and expenditure and never replenishes | Wave 5 clarification 16 |
| A property is valued by comparison with the nearest F12A entry and stays inside armor 0 to 3, the four harm profiles and no unapproved stacking. No automatic bonus from workmanship, material or magic | E16-M1-D03; Inventory Rules |
| Power sources are independent, replaceable or shared. Expenditure is recorded against the actual supplying source. Transfer and reconnection never replenish. Depleted is not broken. Ordinary equipment stays an ordinary item record | E14-M1; clarification 13 |
| A device never replaces a skill or competency prerequisite. A value is a game profile value approved by the owner | E14-M2-D04; E03-M2-D05 |
| Condition uses the existing states (Usable, Degraded, Unusable) and recovery follows Injuries and Recovery. Healing restores HP only | Inventory Rules; E04-M1-D03 |
| Hull, Hull armor 0 to 3, speed classes, driving, ramming and the single D20 collision roll from F12B stay unchanged | F12B |
| Vehicles beyond Hull 20, spacecraft and automated vessels wait for E12-Mc and E14-M2 | Plan |

## 4. E12-Ma: Mounted and vehicle combat

### E12-Ma-D01. What happens to the mounted combat values in F19A section 4? (plan Decision 15)

F19A section 4 says a rider attacks with −10 at a gallop and no extra penalty at a walk or trot, and that attacks against a mount are favorable (+10). The module table says E12-COMBAT has no rule yet.

| Option | Effect |
|---|---|
| **A (recommended).** E12-Ma **takes these values as its starting values** and states them in the new rule with the same wording, flagged working and playtest required. They are not treated as in force for mounted combat until E12-Ma is accepted. Horse travel values are unchanged. | Keeps the accepted module table and loses nothing |
| B. Treat the values as in force now. | Usable sooner, but contradicts the accepted module table |

### E12-Ma-D02. How do rider and mount share a turn?

| Option | Effect |
|---|---|
| **A (recommended).** **Two individuals, never one combatant.** The rider keeps the rider's own main action, movement and reaction. A ridden mount supplies the movement and the rider's movement action moves both. A trained mount that also acts (an attack by its natural weapons, for example) takes **its own turn under its own record and counts toward the shared command limit**. Neither gains an extra action, and the mount's reaction belongs to the mount's record. | Fits the shared limit and "no free actions"; no new combat mode |
| B. Rider and mount are one combatant with one action budget. | Simpler, but the mount's natural attacks and reactions disappear |

### E12-Ma-D03. Is there a mounted charge bonus?

| Option | Effect |
|---|---|
| **A (recommended).** **No.** A charge is a described use of the existing movement and attack actions. It gives no bonus, harm step or action. A game may attach a bonus to an E03 ability record or a lance property, valued in its profile and owner approved. | Matches "no automatic bonus"; nothing to calibrate |
| B. A provisional charge bonus. | Dramatic, but a number and a stacking risk |

### E12-Ma-D04. Falling, thrown riders and a frightened mount

| Option | Effect |
|---|---|
| **A (recommended).** A thrown rider uses the **existing environmental harm at the Low profile** (F19A critical failure). Other falls use the **existing F19C hazard procedure**, with the profile chosen by the GM and stated in words, never from a height table. A frightened or wounded mount **resolves morale on its own** as an individual (clarification 7). It may run, balk or stay, as the record says. | Reuses F19A, F19C and morale; no new number |
| B. A fall table by height. | Predictable, but a new number set and a measured-distance rule |

### E12-Ma-D05. Crews and stations

| Option | Effect |
|---|---|
| **A (recommended).** A vehicle record may list **stations** (driver, gunner, navigator, lookout, engineer). Each crew member acts on their own turn with their own main action, movement and reaction. The **driver's main action** maneuvers in a consequential situation (F12B). A weapon station is worked by one crew member's main action. **The vehicle itself has no actions, no reaction and no separate turn**, and extra crew never multiply vehicle actions. Passengers have no station. | Preserves F12B and "a crew never multiplies vehicle actions" |
| B. The vehicle takes a fixed number of actions per round, shared among the crew. | Easy to adjudicate, but it is a new action allowance |

### E12-Ma-D06. Boarding and pursuit

| Option | Effect |
|---|---|
| **A (recommended).** Boarding is an **ordinary movement into engaged range** followed by the existing grapple, restraint or attack procedures, with the vehicle's relative state stated in words. Pursuit by mount, aircraft or ship uses the **existing F12 chase procedure** and F19E speed classes. Environment effects come from the **E12-Mb profile**. No map or grid. | One chase engine; no new boarding roll |
| B. A dedicated boarding and pursuit roll. | Clear, but a second engine and new numbers |

### E12-Ma-D07. What happens to a disabled vehicle and its occupants?

| Option | Effect |
|---|---|
| **A (recommended).** At zero Hull the vehicle is disabled under F12B. For a crash, sinking or fall, the event is a **hazard of its own** under F19C, stated by the GM in words, and its harm is **separate from harm to Hull** (F12B no double counting). Occupants **always get at least one round to act** before a sinking or crash completes, unless the fiction already ended it. **No automatic death.** Escape, rescue and recovery use existing exposure, injury and recovery rules. | Matches the plan's test (sinking without automatic deaths) |
| B. A fixed sinking or crash timer and automatic harm. | Predictable, but invents a clock and an automatic outcome |

## 5. E16-M2: Advanced equipment and enchantment integration

### E16-M2-D01. How is an item with several advanced properties valued?

| Option | Effect |
|---|---|
| **A (recommended).** Each property (enchantment, device function, power source) is valued **separately by the E16-M1 method** and recorded against its own source. The item as a whole then passes **one collective balance review** under Part 1 section 13. **Nothing stacks past the existing limits**, including the cap of 3 on harm protection. There is no item tier, rarity score or total-power number. An item that fails review is **not available for play** until the owner approves an exception. | One method for every item; no new rating |
| B. A total power budget per item. | Easy to compare, but a new number set |

### E16-M2-D02. How is an item modified?

| Option | Effect |
|---|---|
| **A (recommended).** A modification is a **crafting or UPT project** under the existing F21 recipe record, producing a changed record valued by the same method. It **never resets condition, repairs damage, replenishes charges or power, or removes a curse**. Workmanship is kept unless the record says otherwise. A transferred or added enchantment follows clarification 16. Adding power or a device follows clarification 13. | Reuses crafting and progress; no hidden refill |
| B. A modification table with fixed effects. | Quick, but a catalogue and numbers |

### E16-M2-D03. What do materials do?

| Option | Effect |
|---|---|
| **A (recommended).** Materials are **descriptive** (what the item is made of, how it is worked). A material gives **no automatic bonus**. Any mechanical effect is an E03 record valued by the E16-M1 method, and the Foundation supplies **no material list or value table**. | Consistent with "no catalogue" and workmanship rules |
| B. A provisional material table. | Ready to use, but adds a catalogue and numbers |

### E16-M2-D04. Applied substances and coatings

| Option | Effect |
|---|---|
| **A (recommended).** A coating, poison or applied substance gives an item a **temporary property from a consumed E09-M1 substance record**, with the record's own duration and use, **consumed once**. A new substance of the same kind **replaces** the earlier one and never stacks. Harm from it uses the item's existing profile and the cap. A cursed substance is an E09-M2 affliction record. | One consumed substance, one effect; no stacking |
| B. Let applied substances stack with enchantments. | Rich, but breaks the existing limits and adds stacking numbers |

## 6. If you approve

Each Wave 6 milestone is written as soon as its gate clears. E12-Ma extends Combat (F12B), Travel and Environment and the vehicle record, and adds a mounted and vehicle combat section, templates, examples and tests, including the plan's required cases (car chase unchanged, mounted charge, aerial pursuit, boarding, sinking without automatic deaths, a crew that never multiplies actions, no map). E16-M2 extends Equipment Design and its templates with advanced and enchanted items. Registers, a fresh-clone read-back and one consolidated verification follow. No accepted rule is reopened. Calibration and playtesting stay outstanding.

**Recommendation: A for all eleven decisions.**

## 7. Outcome

E12-Ma and E16-M2 were implemented (CH-0069), corrected (CH-0070), independently verified by Atlas and formally accepted by the owner on 2026-12-25 at `4357b84` (CF-291). Decision 15 is in effect.
