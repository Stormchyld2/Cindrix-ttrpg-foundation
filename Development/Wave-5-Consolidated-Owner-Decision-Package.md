# Wave 5 Consolidated Owner Decision Package

> **Approval record (CF-221).** Owner approved Option A for all 22 decisions of this package on 2026-12-25 00:12Z, subject to binding clarifications 16 to 22 (recorded in full in CF-221; a clarification governs where it adds to an option). The package text below is preserved as presented. Implementation of the seven Wave 5 milestones was authorized in the same message.
> 
> **Acceptance record (CF-290, 2026-12-25 01:25Z).** The implementation of this package was independently verified by Atlas and formally accepted by the owner at baseline `e0c5ca6` (all seven Wave 5 milestones). Human playtesting, calibration and release acceptance remain outstanding.

Prepared 2026-12-24 for Jason, to be read with the [Wave 4 package](Wave-4-Consolidated-Owner-Decision-Package.md), which you approved as CF-195 to CF-217 with binding clarifications 10 to 15. Read-only: nothing here is approved, no rule text exists, nothing is committed. Baseline: Cindrix main `c246b0e` and the approved Development Plan. Prepared concurrently with Wave 4 implementation under AGENTS.md section 11 (CF-166, CF-171): only genuinely unresolved mechanical decisions, no baseline audit, no approved decision reopened.

## 1. How to answer

Option A is the recommendation everywhere. "A for all" approves the package. There are twenty-two decisions: **E05-M2-D01 to D03**, **E08-M2-D01 to D03**, **E11-M1-D01 to D03**, **E12-Mb-D01 to D03**, **E14-M2-D01 to D04**, **E15-M1-D01 to D03** and **E18-M1-D01 to D03**.

Every recommendation keeps to what is approved: no new die, pool, currency, action allowance, action exception or advancement track, no catalogue, and no number unless an option says so and flags it provisional. Option A never adds a number.

**Timing.** You can answer now and approve this together with Wave 4 acceptance. Each milestone still needs its dependencies accepted (section 2). An answer here is not acceptance of anything.

## 2. Eligibility and gates (from the approved plan, not a new audit)

| Milestone | Needs | Gate: accepted before it starts | Decisions |
|---|---|---|---|
| E05-M2 enchantment | E05-M1, E16-M1 | E05-M1 (Wave 4). E16-M1 accepted | 3 |
| E08-M2 summoning, binding and transformation methods | E01-M1, E04-M1, E08-M1 | E08-M1 (Wave 4) | 3 |
| E11-M1 mounts, familiars and companions | E08-M1, E10-M1 | E08-M1 (Wave 4). E10-M1 accepted | 3 |
| E12-Mb environment profiles (water, air, vacuum, zero gravity) | E01-M1, E14-M1 | E14-M1 (Wave 4) | 3 |
| E14-M2 robots and AI, virtual scenes, protective fields, device-assisted checks | E03-M1, E08-M1, E10-M1, E14-M1 | E08-M1 and E14-M1 (Wave 4) | 4 |
| E15-M1 cybernetics and augmentation | E01-M1, E03-M1, E14-M1, E16-M1 | E14-M1 (Wave 4) | 3 |
| E18-M1 adventure, dungeon and campaign design, first version | E17-M1 | E17-M1 (Wave 4) | 3 |

Release once the gates clear: E05-M1 releases E05-M2. E08-M1 releases E08-M2 and E11-M1. E14-M1 releases E12-Mb and E15-M1, and with E08-M1 releases E14-M2. E17-M1 releases E18-M1. Wave 6 and later (E12-Ma, E16-M2, E12-Mc, E13-M1, E17-M2, E18-M2) are not asked here, including plan Decisions 15 and 16.

## 3. Applied directly, not asked again

| Applied | Source |
|---|---|
| Identity after restoration, copying or transfer is stated per method, none on by default, player agrees, copies never double possessions, advancement or standing. E15 consciousness transfer and E06 restoration use this | E08-M1-D02 (CF-206) |
| One shared command limit max(1, floor(PRE/25)). Any entity under effective player tactical control counts, whatever its origin or classification. Directing takes no action and gives no free action. Written once in E08-M1, used by E11-M1 and E14-M2 | E08-M1-D01 (CF-205), clarification 11 |
| Contract termination states dismissal, return, dissolution, release, continued independent existence or another approved outcome. No universal conversion to an independent NPC. Injuries and resource expenditure preserved | E08-M1-D03 (CF-207), clarification 10 |
| Repeated summoning never resupplies. Changing form and back never heals. Summoned beings never give free actions | E08-M1-D03; plan section 4 |
| Creature attributes above 100 in creature records only. Raw attribute, derived statistic, modifier and final target are distinct. Targets stay capped at 99. No universal creature ceiling. Natural attacks use the four harm profiles. No size bonus, no fifth profile | E10-M2 (CF-211, CF-212), clarification 12 |
| Technology level is a descriptive label that never overrides availability or economy. Independent, replaceable and shared power sources. Expenditure is recorded against the actual supplying source. Transfer, disconnection and reconnection never duplicate or replenish. Ordinary equipment stays an ordinary item record. Depleted is not broken. No universal energy unit | E14-M1 (CF-213, CF-214), clarification 13; RD-022 |
| Threat classifications are contextual, never permanent creature ratings. Current Health alone never determines threat. No score or challenge rating | E17-M1 (CF-215 to CF-217), clarifications 14 and 15 |
| Enchantment, workmanship and condition are distinct. No automatic combat bonus from quality or magic. Property values are compared with the nearest F12A entry inside armor 0 to 3, the four harm profiles and the cap of 3 | Inventory Rules; E16-M1-D03 |
| A ritual may not exceed what its paradigm permits. Rituals run as UPT projects. Healing restores HP only | E05-M1 (CF-197, CF-198); E04-M1-D03 |
| Shields and protective coverage: passive protection and active defense are distinct, active defense uses the one existing reaction, combined harm protection stays capped at 3, no extra reaction | Authorization clarification 9; E16-M1-D02 |
| Resistance: each effect record names its procedure, attribute and outcome. The shared extension is reused, not rewritten. Social influence never controls a player's decisions | Clarification 6; E04-M1-D02; E07-M1 (CF-203) |
| Morale: the group's Willpower, existing outcomes map to the five responses, no statistic. Collective entities and coordinated groups are distinct and splitting never restores Health or multiplies actions | Clarifications 7 and 8 |
| Source labels are descriptive. A counteracting effect names the sources it affects | E06-M1-D03 (CF-201) |
| Lasting mental effects are affliction records. One event charges stress or another affliction, not both. No sanity, humanity or morality pool | E07-M1-D03; Psychology; plan section 4 |
| Horse results and F19A travel values stay unchanged. F19A mounted combat values wait for E12-Ma | Plan; Decision 15 is Wave 6 |
| Combat is theater of the mind. No grid or measured distance | Combat |

## 4. E05-M2: Enchantment

### E05-M2-D01. How much can one item carry?

| Option | Effect |
|---|---|
| **A (recommended).** An enchantment is an **E03 ability record carried by the item**. The item record states its **capacity and limits as game values**, valued by comparison with the nearest F12A entry and kept inside armor 0 to 3, the four harm profiles and no unapproved stacking. The Foundation approves **no capacity number, item tier or property list**. An effect an item already has is not added twice. | A method, not a catalogue; consistent with E16-M1 |
| B. A provisional per-item capacity scale. | Quick to use, but adds numbers and a second item scale to calibrate |

### E05-M2-D02. Charges, recharge and stored spells

| Option | Effect |
|---|---|
| **A (recommended).** Charges and recharge use the **cost types already approved** (charges, consumed materials, time, obligations). Recharge needs a stated condition in the record, never a free refill. A stored spell is the original ability record, resolved under its **one governing procedure**. Releasing it uses the item's activation and the owner's existing action. It **gives no extra action, reaction or second roll**. Amounts are game values. | No new resource; no hidden action |
| B. A universal charge count and recharge rate. | Easy to read, but adds a currency and numbers |

### E05-M2-D03. Breaking, transferring and identifying enchantments

| Option | Effect |
|---|---|
| **A (recommended).** **Breaking** an enchantment never breaks the item, and a broken item keeps its record until the GM states otherwise. **Transferring or removing** is a UPT project under the paradigm's permissions and the ritual rules. It never copies the enchantment and never doubles it. **Identifying** uses the existing investigation evidence levels, with no automatic reveal. A cursed item is an E09-M2 affliction record. | Reuses UPT and investigation; nothing new to calibrate |
| B. A dedicated enchantment-appraisal roll with a fixed table. | Quick, but adds a roll and numbers |

## 5. E08-M2: Summoning, binding and transformation methods

### E08-M2-D01. Which methods exist, and how are unwilling beings bound?

| Option | Effect |
|---|---|
| **A (recommended).** **No method is on by default.** Each method (summoning, binding, reanimation, calling) is an E03 record whose Effect names the contract of E08-M1: consent, autonomy, persistence, duration and termination. A being under direction counts toward the shared command limit. An **unwilling being resists with the record's named procedure from the shared resistance extension**. A binding never applies to a player character without the Psychology consent route (E07-M1-D02 applies). Reanimation uses the identity answer in E08-M1-D02. | One contract format for every method; no new roll |
| B. A general binding roll for every method. | Faster to write, but a second resistance engine |

### E08-M2-D02. What is the form record, and what carries across a change?

| Option | Effect |
|---|---|
| **A (recommended).** A form is a **differences-only record** like a species profile: which attributes, movement, senses, natural attacks and protection differ, as **temporary Modifiers** on the existing Base and Modifier record. Learned skills, competencies, languages and memories carry across unless the record says otherwise. The 350-point creation total is a creation rule and does not apply to a temporary form. The change takes the action the record states and gives no extra action. | Matches RD-016 and E01-D04; no new field set |
| B. A full replacement profile for every form. | Cleaner for a monster, but repeats the core rules and loses learned skill by default |

### E08-M2-D03. Health when a form changes the maximum

| Option | Effect |
|---|---|
| **A (recommended).** Maximum Health is recalculated from the form's attributes. **Current Health never rises** on the change, and a lower maximum clamps it downward, as in Injuries and Recovery. Reverting recalculates again with **no refill**. Injuries, conditions and spent Stamina stay. Healing happens only by recovery or a healing effect. | Follows the approved clamp; changing and reverting never heals |
| B. Scale current Health in proportion to the new maximum. | Smooth, but a round trip can heal or kill and it adds a fraction rule |

## 6. E11-M1: Mounts, familiars and companions

### E11-M1-D01. Mount profiles beyond horses

| Option | Effect |
|---|---|
| **A (recommended).** A mount is an **E10 creature record** plus the profile Travel and Environment section 6 already requires. Gaits, load and feed for other animals are **game values** in the record. Horse results stay unchanged. Flying and swimming mounts state their mode in words, and combat in those modes waits for E12. The mount's own turn and the shared command limit apply. Training is a UPT project on the animal's record and **never uses the player's training record**. | One animal record; F19A unchanged |
| B. Provisional gait tables for several animals. | Ready to use, but adds numbers and a catalogue |

### E11-M1-D02. Familiars and the link

| Option | Effect |
|---|---|
| **A (recommended).** A familiar is a **creature record plus a link that is an E03 ability record**. The link states what is shared (for example perception or messages), contact needs, and what ends it. Shared perception gives **no extra action and no second check**. The familiar acts on its own turn and counts toward the command limit. Loss follows the record's stated consequence, and **no automatic penalty** exists. | Uses abilities and the shared limit |
| B. A universal familiar bond with a fixed loss penalty. | Dramatic, but adds a penalty number and a duplicate resource |

### E11-M1-D03. Do companions improve?

| Option | Effect |
|---|---|
| **A (recommended).** A companion changes only through **recorded in-play events or a UPT project**, with GM agreement and a record change. There is **no companion advancement currency and no automatic improvement**. An animal that becomes a companion keeps its record and is **counted once** as herd animal or companion. | Matches skill-based advancement; no new track |
| B. A companion level or bond rating. | Familiar, but adds a currency and a numeric track |

## 7. E12-Mb: Environment profiles

### E12-Mb-D01. What is an environment profile, and who supplies values?

| Option | Effect |
|---|---|
| **A (recommended).** A profile for water, air, vacuum or zero gravity states **movement mode, breathing and exposure, communication, the actions affected, and the equipment it needs**. Effects use existing channels: conditions, exposure, existing penalty channels and the cap. Any modifier **value is a game profile value approved by the owner**. The Foundation supplies **no environment modifier**. | Framework only; nothing to calibrate |
| B. Provisional modifiers for each environment. | Playable out of the box, but adds numbers before calibration |

### E12-Mb-D02. How are depth, height and distance recorded?

| Option | Effect |
|---|---|
| **A (recommended).** **In words**, using the existing range bands (engaged, near, far, out of reach) and narrative positions. Movement uses the existing budget, with main-to-movement conversion. No measured distance or grid. Attacks and cover work as in Combat. Falling is not asked here (E12-Ma). | Keeps theater of the mind; no new unit |
| B. A depth and height scale in units. | Precise, but adds a measured-distance system |

### E12-Mb-D03. Vacuum, drowning and exposure

| Option | Effect |
|---|---|
| **A (recommended).** These use the **existing exposure procedure** (CON D100, standard half environmental harm, failure full, critical failure a complication), with the interval a **game value**. Protective gear is an ordinary item record or an E14 device. Gear gives no automatic immunity unless its record says so, and a damaged or depleted item protects as its condition and reserve allow. No new pool. | Reuses Survival and F20; one exposure rule |
| B. A dedicated oxygen or breath tracker. | Clear to use, but it is a second pool |

## 8. E14-M2: Robots and AI, virtual scenes, protective fields, device-assisted checks

### E14-M2-D01. How are robots and AI recorded?

| Option | Effect |
|---|---|
| **A (recommended).** A robot or AI is an **E10 creature or NPC record** (construct record, FEX-21), with E03 abilities for any special function. **Repair uses F21** and any construct repair outside it needs an approved profile (Injuries). A being under player control counts toward the command limit (clarification 11). Autonomy and consent follow the E08-M1 contract. Software is never required. | One record family; no new engine |
| B. A separate machine record with its own damage model. | Clear, but duplicates creature rules |

### E14-M2-D02. What is a virtual scene?

| Option | Effect |
|---|---|
| **A (recommended).** A **scene contract** states what carries in (knowledge, skills, items), which harm and conditions reach the real body, and how the scene ends. **Nothing else applies**, and there is no second Health pool. A resource spent is spent once. Exit follows the contract and never heals. Area 15 reuses the contract (SUP-5). | One simple contract; no duplicate state |
| B. A virtual scene with its own Health and rules. | Self-contained, but doubles records and invites resupply |

### E14-M2-D03. How do protective fields work?

| Option | Effect |
|---|---|
| **A (recommended).** A field is **harm protection inside the cap of 3**, never an extra layer. Coverage and activation are stated. An active field uses the existing reaction (clarification 9). Power is drawn from the actual supplying source (clarification 13). Depleted means it stops protecting, not that it breaks. Stacking with armor, shields and natural protection never exceeds 3. | Same rule as shields; no new reaction |
| B. A separate field layer with its own capacity. | Distinct feel, but breaks the cap and adds a pool |

### E14-M2-D04. Device-assisted checks

| Option | Effect |
|---|---|
| **A (recommended).** A device may unlock an access, permission or use, or carry a situational Modifier whose **value is a game profile value approved by the owner**, within the existing stacking limits. It **never replaces** the skill, training or competency prerequisite, and it adds no second check. | Reuses E03-M2-D05's rule for talents |
| B. A device bonus table supplied by the Foundation. | Usable at once, but adds numbers and stacking risk |

## 9. E15-M1: Cybernetics and augmentation

### E15-M1-D01. Installation, compatibility and limits

| Option | Effect |
|---|---|
| **A (recommended).** Installation is a **UPT project** under the skill the record names, and a recovery period follows the Injuries rules. Compatibility is stated in the item record. Limits on amount or legal status are **game values**. The Foundation approves **no humanity, sanity or morality score** and no universal limit. | Matches the plan's test; no new pool |
| B. A universal augmentation limit. | Simple, but a new score the design principles forbid |

### E15-M1-D02. Natural versus augmented, and removal

| Option | Effect |
|---|---|
| **A (recommended).** Augmentation uses the existing **Base and Modifier recording**. A prosthesis that restores a natural ability **adds nothing**. An enhancement is an E03 record and passes the balance review. Powered, unpowered, biological and magical augmentations share one record. **Removal keeps learned skill.** Identity after transfer or copying follows E08-M1-D02. | One record; no loss of skill |
| B. A separate augmentation attribute track. | Clear, but a second attribute system |

### E15-M1-D03. Upkeep and failure

| Option | Effect |
|---|---|
| **A (recommended).** Condition uses the existing states (Usable, Degraded, Unusable). Power uses E14-M1 records and the actual supplying source. Failure applies the record's stated effect. **No automatic Health loss** and no failure number. Maintenance is the existing upkeep rule for equipment. | Reuses condition and power records |
| B. A universal failure roll. | Familiar, but adds a roll and a number |

## 10. E18-M1: Adventure, dungeon and campaign design (first version)

### E18-M1-D01. Location record and generation

| Option | Effect |
|---|---|
| **A (recommended).** A location record states **purpose, access, hazards, inhabitants, clues, rewards and links to the F24 world list and F19C.1**. It needs no map. The Foundation gives a **procedure and one worked example in three genres**. Generation tables, if any, belong to a game profile. | Supports "no map required"; no setting content |
| B. Foundation-supplied generation tables. | Faster start, but adds setting content and numbers |

### E18-M1-D02. Puzzles and traps

| Option | Effect |
|---|---|
| **A (recommended).** Traps use F19C.1 hazards. A puzzle is solved by player reasoning **or** by an existing check, **never both required**. **No essential clue sits behind one roll.** Failure changes cost, time or position and does not stop the adventure. | Extends accepted rules; keeps play moving |
| B. Puzzle difficulty ratings and fixed trap damage. | Easy to prepare, but adds numbers and new ratings |

### E18-M1-D03. Treasure and rewards

| Option | Effect |
|---|---|
| **A (recommended).** Rewards are **real recorded assets** (an item, standing, resource, knowledge or access) set by the game's economy. **No experience points and no value table.** One reward is recorded once. | Matches skill-based advancement and RD-017 |
| B. A provisional treasure scale. | Quick, but adds numbers against the approved economy |

Campaign arcs and the final version belong to E18-M2 and are not asked here.

## 11. If you approve

Each Wave 5 milestone is written as soon as its gate clears, in the order in section 2, in one run with one consolidated verification. Wave 5 touches Rituals and Enchantment (E05-M2), Summoning and Transformation (E08-M2), Mounts and Companions (E11-M1), Travel and Environment and Survival (E12-Mb), Technology (E14-M2), Augmentation (E15-M1) and Campaign Management with location and encounter templates (E18-M1), together with templates, examples, registers and fresh-clone read-back. No accepted rule is reopened, and calibration and playtesting remain outstanding.

**Recommendation: A for all twenty-two decisions.**
