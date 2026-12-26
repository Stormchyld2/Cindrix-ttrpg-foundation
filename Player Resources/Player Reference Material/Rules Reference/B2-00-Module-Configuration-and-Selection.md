# Module Configuration and Selection — Rules Reference

```
Aid: Module configuration and selection reference | Kind: selection sheet
Audience: Shared
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-020#module-configuration-table (U21-D13, CF-091; Mixed), CAN-020#what-makes-a-campaign-custom (U21-D06, CF-084), CAN-020#where-a-campaign-writes-its-choices (U21-D17, CF-095), CAN-020#dependency-and-incompatibility-closure-requirements — [Optional Rules](../../../Rules%20and%20Mechanics/Optional%20Rules.md#module-configuration-table)
Modules required: none (this sheet decides which other B2 files apply). Excluded when module disabled: not applicable
Status classes shown: Approved | Provisional (calibration and playtest outstanding on every row)
This aid is derived. It is not rules authority.
```

Use this sheet to decide **which B2 reference files apply to a campaign's configuration**. The Optional Rules **module configuration table** is the one place that states a module's approval status, how it is switched on and what it needs (CAN-020#module-configuration-table, U21-D13, CF-091); it approves nothing by itself. **Human playtesting is outstanding for every row.** Where this sheet and the table or an owning rule differ, the table and the owning rule prevail.

## 1. How to select

1. **Find the configuration record.** Each campaign keeps **one** configuration record (campaign agreement, the optional Campaign settings block in GM-16, or another record it already has). Preset, each elected module and any departure from a default are written there once. **If nothing is written, play is Standard with no elective modules** (CAN-020#where-a-campaign-writes-its-choices, U21-D17).
2. **Read the preset** (Quick Start, Casual, Standard, Advanced, Simulation, Custom; see [B2-23](B2-23-Optional-Rules-and-Presets.md)). The preset does not switch on any B2 module.
3. **List the elected modules.** Every module in section 3 is *Elective* (off by default, available in **all six** presets, never changes the preset's name) except where the Kind column says otherwise. Electing one needs table agreement; where an owning rule says a module is elected at Session Zero, a group without one makes the same agreement before play or at a campaign boundary, with the same consent.
4. **Include a B2 aid only if its module is on.** If its module is off, **exclude the aid**: the "When off" column gives the approved rule that applies instead. Disabled modules generate no new effects; historical consequences persist.
5. **Check Needs** (section 4) before adding a module; a Custom selection must satisfy declared dependencies and incompatibilities, and a change that does not is rejected.
6. **Genre-neutral note.** The table supplies no species, class, spell, deity, device, level or number; each module is selected by what the campaign writes in its own records, so the same files serve any setting.

## 2. Quick answer by preset

| Preset | B2 aids that apply with no election | B2 aids available by election |
|---|---|---|
| Quick Start | B2-21 (F24 world activity: deadlines or a very short list); B2-22 (campaign profiles); B2-23 | Any module in section 3 (elective in all six presets) |
| Casual | Same | Same |
| Standard | Same, with the world list as written in B2-21 | Same |
| Advanced | Same, with regional event lists or fuller dependencies where they help | Same |
| Simulation | Same, with linked resource flows only where relevant | Same |
| Custom | Same | Same, plus F28A Resolve and F13A (Custom only) |

F24 (world activity) is *Conditional core*: "cannot be switched off"; if its subject never comes up it is never used. F23A (helpers) is *Elective*: "used when a campaign has helpers; never automatic". Choosing an Elective module never changes the preset's name; a **Custom only** module (F28A, F13A) or an override of a preset-defined procedure makes the campaign Custom.

## 3. Module-to-aid selection table (verbatim values from the module configuration table)

| Module ID | Aid to use when ON | Kind | Default | Presets | Approval | When off (aid excluded) |
|---|---|---|---|---|---|---|
| E01-SPEC | [B2-01-Species-and-Physiology](B2-01-Species-and-Physiology.md) | Elective | Off | All six | Approved decisions (E01-D01 to D18 and four clarifications; CF-117 to CF-135, CF-141); **calibration and playtest outstanding** | Every character uses the current rules and no species line appears |
| E02-CLASS | [B2-02-Classes-and-Specializations](B2-02-Classes-and-Specializations.md) | Elective | Off | All six | Approved decisions (E02-M1-D01 to D04, binding clarifications 3 and 4; CF-172); **calibration and playtest outstanding** | Every character uses occupation or classless creation and no class line appears |
| E03-ABIL | [B2-03-Abilities-and-Talents](B2-03-Abilities-and-Talents.md) | Elective | Off | All six | Approved decisions (E03-D01 to D18; CF-143 to CF-161; Part 2: E03-M2-D01 to D08 and nine binding clarifications, CF-172); **calibration and playtest outstanding** | No ability field, roll, resource track or reference material; ordinary skills, competencies and standard actions apply unchanged. Disabling suspends future scheduled effects and continues no benefit; re-enabling restores no expired effect |
| E04-MAGIC | [B2-04-Magic](B2-04-Magic.md) | Elective | Off | All six | Approved decisions (E04-M1-D01 to D04, binding clarifications 5 and 6, RD-013, RD-014, RD-021, RD-022; CF-172); **calibration and playtest outstanding** | No magical field, resource or check exists |
| E05-RITUAL | [B2-05-Rituals-and-Enchantment](B2-05-Rituals-and-Enchantment.md) | Elective | Off | All six | Approved decisions (E05-M1-D01 and D02, RD-020; CF-197 and CF-198; E05-M2-D01 to D03 and binding clarification 16; CF-222 to CF-224); **calibration and playtest outstanding** | No ritual or enchantment record exists |
| E06-DIVINE | [B2-06-Divine-and-Supernatural-Abilities](B2-06-Divine-and-Supernatural-Abilities.md) | Elective | Off | All six | Approved decisions (E06-M1-D01 to D03; CF-199 to CF-201); **calibration and playtest outstanding** | No granted-power record exists |
| E07-PSYCHIC | [B2-07-Psychic-Abilities](B2-07-Psychic-Abilities.md) | Elective | Off | All six | Approved decisions (E07-M1-D01 to D03; CF-202 to CF-204); **calibration and playtest outstanding** | No psychic record exists |
| E08-ENTITY | [B2-08-Summoning-and-Transformation](B2-08-Summoning-and-Transformation.md) | Elective | Off | All six | Approved decisions (E08-M1-D01 to D03, binding clarifications 10 and 11, RD-015, RD-016; CF-205 to CF-207; E08-M2-D01 to D03 and binding clarification 17; CF-225 to CF-227); **calibration and playtest outstanding** | No entity contract, method or form exists |
| E09-ALCHEMY | [B2-09-Alchemy-Curses-and-Corruption](B2-09-Alchemy-Curses-and-Corruption.md) | Elective | Off | All six | Approved decision (E09-M1-D01; CF-208); **calibration and playtest outstanding** | No substance record exists |
| E09-CURSE | [B2-09-Alchemy-Curses-and-Corruption](B2-09-Alchemy-Curses-and-Corruption.md) | Elective | Off | All six | Approved decisions (E09-M2-D01 and D02; CF-209 and CF-210); **calibration and playtest outstanding** | No curse or corruption record exists |
| SUP5-DREAM | [B2-10-Dreams-and-Altered-States](B2-10-Dreams-and-Altered-States.md) | Elective | Off | All six | Approved decision (SUP5-D01; CF-287); **calibration and playtest outstanding** | Dreams are ordinary narration |
| E14-TECH | [B2-11-Technology](B2-11-Technology.md) | Elective | Off | All six | Approved decisions (E14-M1-D01 and D02, binding clarification 13, RD-022; CF-213 and CF-214; E14-M2-D01 to D04 and binding clarification 20; CF-234 to CF-237); **calibration and playtest outstanding** | No device, power, scene or field record exists |
| SUP2B-TECH | [B2-18-Information-and-World-Activity](B2-18-Information-and-World-Activity.md) | Elective | Off | All six | Approved decision (SUP2b-D01, binding clarifications 36 and 37; CF-282, CF-270); **calibration and playtest outstanding** | Part 1, Technology and Equipment Design work as before; no technology label or Part 2 reference exists |
| E15-AUG | [B2-12-Cybernetics-and-Augmentation](B2-12-Cybernetics-and-Augmentation.md) | Elective | Off | All six | Approved decisions (E15-M1-D01 to D03, binding clarification 21; CF-238 to CF-240); **calibration and playtest outstanding** | No augmentation record exists |
| E11-MOUNT | [B2-13-Mounts-and-Companions](B2-13-Mounts-and-Companions.md) | Elective | Off | All six | Approved decisions (E11-M1-D01 to D03, binding clarification 18, RD-004; CF-228 to CF-230); **calibration and playtest outstanding** | F19A and the follower rules work as before; no mount, familiar or companion record exists |
| SUP4B-LIFEPATH | [B2-14-Lifepath](B2-14-Lifepath.md) | Elective | Off | All six | Approved decision (SUP4b-D01, binding clarification 38; CF-286); **calibration and playtest outstanding** | Character creation works as before |
| SUP1-RELIG | [B2-15-Religion-and-Belief](B2-15-Religion-and-Belief.md) | Elective | Off | All six | Approved decision (SUP1-D07, RD-030, binding clarifications 34 and 35; CF-277); **calibration and playtest outstanding** | No belief or religious institution record exists; E06-M1 works as before |
| SUP4A-RECREATION | [B2-16-Personal-Life](B2-16-Personal-Life.md) | Elective | Off | All six | Approved decision (SUP4a-D01; CF-284); **calibration and playtest outstanding** | F19D organized competitions work as before |
| SUP4A-RESERVE | [B2-16-Personal-Life](B2-16-Personal-Life.md) | Elective | Off | All six | Approved decision (SUP4a-D03, binding clarification 38; CF-285); **calibration and playtest outstanding** | Withdrawal and retirement work as before |
| SUP4A-EXERTION | [B2-16-Personal-Life](B2-16-Personal-Life.md) | Elective | Off | All six | Approved decision (RD-008-D01 Option A, Permission to Continue, binding clarification 40; CF-289); **calibration and playtest outstanding** | Zero Stamina prevents strenuous activity, as before |
| SUP1-INST | [B2-17-Institutions-and-Membership](B2-17-Institutions-and-Membership.md) | Elective | Off | All six | Approved decisions (SUP1-D01 to D06, binding clarifications 34 and 35; CF-271 to CF-276); **calibration and playtest outstanding** | F16, F16A, F23 and F10A work as before; no such record exists |
| SUP2A-WORLD | [B2-18-Information-and-World-Activity](B2-18-Information-and-World-Activity.md) | Elective | Off | All six | Approved decisions (SUP2a-D01 to D04, binding clarifications 36 and 37; CF-278 to CF-281); **calibration and playtest outstanding** | F15, F19C, F19D, F20, F22 and UPT work as before; no channel, chain, network or research record exists |
| SUP3-ENTERPRISE | [B2-19-Commercial-Enterprises](B2-19-Commercial-Enterprises.md) | Elective | Off | All six | Approved decision (SUP3-D01, binding clarification 36; CF-283); **calibration and playtest outstanding** | No enterprise record exists; a business is its property and transactions as before |
| F23A | [B2-20-Factions-and-Followers](B2-20-Factions-and-Followers.md) | Elective | Used when a campaign has helpers; never automatic | All six | Approved working (OD-29; U18-01) | Helpers are ordinary GM-run NPCs with no command limit or price ratios; assistance uses R02, and any pay is agreed and recorded per offer |
| F23-CLOCK | [B2-20-Factions-and-Followers](B2-20-Factions-and-Followers.md) | Elective | Off; chosen per project | All six | Approved (U18-07) | Record milestones only |
| F24 | [B2-21-World-Simulation](B2-21-World-Simulation.md) | Conditional core | Used when the world moves on | All six | Approved working (U19) | Cannot be switched off. If the subject never comes up, it is never used |
| F24-IND | [B2-21-World-Simulation](B2-21-World-Simulation.md) | Elective | Off | All six | Approved optional (U19-07); the 0–6 words are **provisional** | Lasting conditions describe the region |
| F24-TRANS | [B2-21-World-Simulation](B2-21-World-Simulation.md) | Elective | Off | All six | Approved (U19-08) | The profile is unchanged |

## 4. Needs, limits, dice and record per module (verbatim)
Needs names rules the module depends on; the owning rule says whether the named rule must itself be switched on. The *Derived prompt* line lists modules in this table whose names appear in Needs; it is a navigation prompt only, not a new dependency.

### E01-SPEC — Species, ancestry and physiology (E01) → [B2-01-Species-and-Physiology](B2-01-Species-and-Physiology.md)
- **Owning rule:** [Species and Physiology](../../../Rules%20and%20Mechanics/Species%20and%20Physiology.md)
- **Needs:** Attributes (creation); Character Creation; F11 action budget; Combat protection cap; Survival, Injuries and Recovery, Psychology (needs); Abilities and Talents for innate abilities
- **Limits:** Supplies no species, number, die, pool, action category or movement engine. Attribute changes sum to zero. Total protection stays inside the cap of 3. Ceilings above 100 are not available. Mixed ancestry is off unless elected
- **Dice:** None beyond D100 and D20  **Record:** One optional species block on the creation worksheet; only changed lines are written
- *Derived prompt (not a rule):* Needs names — E03-ABIL

### E02-CLASS — Classes, subclasses and specializations (E02-M1) → [B2-02-Classes-and-Specializations](B2-02-Classes-and-Specializations.md)
- **Owning rule:** [Classes and Specializations](../../../Rules%20and%20Mechanics/Classes%20and%20Specializations.md)
- **Needs:** Character Creation (the one 100-point background allocation); Occupations; Advancement and Training; Abilities and Talents
- **Limits:** Supplies no class, ability, obligation, level, experience, currency, starting package or number. A class takes a primary or secondary share of the existing allocation; class-only, occupation-only, classless and hybrid are all supported. Learned abilities are kept on leaving; membership-dependent abilities are suspended, never erased
- **Dice:** None beyond D100 and D20  **Record:** A class line on the character record, only when classes are used
- *Derived prompt (not a rule):* Needs names — E03-ABIL

### E03-ABIL — Universal ability framework and talents (E03 Parts 1 and 2) → [B2-03-Abilities-and-Talents](B2-03-Abilities-and-Talents.md)
- **Owning rule:** [Abilities and Talents, Parts 1 and 2](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md)
- **Needs:** F11 action budget; Resolution
- **Limits:** Supplies no ability, number, die, pool, cooldown or action category. No action exception is approved. A record that sustains an effect states its capacity before it is available. A non-harm effect that requires resistance and has no adequate approved procedure is unavailable until it states the procedure, governing attribute and outcome of the shared resistance procedure (section 10.5). Talents and disadvantages are separate switches, off unless a profile turns them on; turning them off disables no other ability. Protection counts inside the cap of 3
- **Dice:** None of its own: each ability uses the one governing procedure of its owning rule  **Record:** An ability entry on the character record, only when it matters

### E04-MAGIC — Magic and spellcasting (E04-M1) → [B2-04-Magic](B2-04-Magic.md)
- **Owning rule:** [Magic](../../../Rules%20and%20Mechanics/Magic.md)
- **Needs:** Abilities and Talents; Resolution; Time and Actions; Advancement and Training; Injuries and Recovery; Combat protection cap
- **Limits:** Supplies no paradigm, spell, skill list, cost amount, mana pool or number. A spell is an ability record. Casting adds no action, reaction or roll. Healing restores HP only. Resistance states procedure, attribute and outcome and is not interchangeable at the GM's discretion. A game may adopt an owner-approved magical resource system
- **Dice:** None beyond D100 and D20  **Record:** The selected paradigm, skills, spell records and actual resources only
- *Derived prompt (not a rule):* Needs names — E03-ABIL

### E05-RITUAL — Rituals and enchantment (E05-M1, E05-M2) → [B2-05-Rituals-and-Enchantment](B2-05-Rituals-and-Enchantment.md)
- **Owning rule:** [Rituals and Enchantment](../../../Rules%20and%20Mechanics/Rituals%20and%20Enchantment.md)
- **Needs:** Abilities and Talents; Magic; Universal Progress Tracking; Time and Actions
- **Limits:** Supplies no ritual, resource, cost or number. A ritual is an ability record plus one UPT project; helpers add +5 each to a maximum of +10; no second roll; a ritual stays inside its paradigm. An enchantment is an ability record carried by an item; its record must state what happens when the host is damaged; transfer preserves charges, duration and expenditure and never replenishes; a curse on an item is an affliction record
- **Dice:** None beyond D100 and D20  **Record:** The ritual's stated resources and time only
- *Derived prompt (not a rule):* Needs names — E03-ABIL, E04-MAGIC

### E06-DIVINE — Divine and supernatural abilities (E06-M1) → [B2-06-Divine-and-Supernatural-Abilities](B2-06-Divine-and-Supernatural-Abilities.md)
- **Owning rule:** [Divine and Supernatural Abilities](../../../Rules%20and%20Mechanics/Divine%20and%20Supernatural%20Abilities.md)
- **Needs:** Abilities and Talents; Magic; Psychology; Injuries and Recovery (sections 5 and 10)
- **Limits:** Supplies no deity, favor or devotion pool, power or number. A power is a granted ability with stated terms; the GM never judges morality; divine intervention is off by default and a GM event
- **Dice:** None beyond D100 and D20  **Record:** The stated terms of the source only
- *Derived prompt (not a rule):* Needs names — E03-ABIL, E04-MAGIC

### E07-PSYCHIC — Psychic abilities (E07-M1) → [B2-07-Psychic-Abilities](B2-07-Psychic-Abilities.md)
- **Owning rule:** [Psychic Abilities](../../../Rules%20and%20Mechanics/Psychic%20Abilities.md)
- **Needs:** Abilities and Talents; Psychology (sections 7 and 8); Disease section 8
- **Limits:** Supplies no power, range value or number. Contact, range and consent are stated; an effect never decides a player's actions or beliefs; one event charges stress or an affliction, never both
- **Dice:** None beyond D100 and D20  **Record:** The ability's stated costs only
- *Derived prompt (not a rule):* Needs names — E03-ABIL

### E08-ENTITY — Summoning, binding and transformation (E08-M1, E08-M2) → [B2-08-Summoning-and-Transformation](B2-08-Summoning-and-Transformation.md)
- **Owning rule:** [Summoning and Transformation](../../../Rules%20and%20Mechanics/Summoning%20and%20Transformation.md)
- **Needs:** Abilities and Talents; NPCs E10.1 and E10.4; Factions and Followers (F23A command limit)
- **Limits:** Supplies no entity, limit value or number. One shared command limit counts any entity under effective player tactical control; termination is an outcome list with no universal conversion to an independent NPC. No method is on by default; a form is a differences-only record on Base and Modifier; current Health and Stamina never rise on a change; restoring a form preserves injuries, conditions and expenditure
- **Dice:** None beyond D100 and D20  **Record:** The contract's stated upkeep only
- *Derived prompt (not a rule):* Needs names — E03-ABIL, E10-CREA

### E09-ALCHEMY — Alchemy (E09-M1) → [B2-09-Alchemy-Curses-and-Corruption](B2-09-Alchemy-Curses-and-Corruption.md)
- **Owning rule:** [Alchemy, Curses and Corruption, Part 1](../../../Rules%20and%20Mechanics/Alchemy%20Curses%20and%20Corruption.md#part-1-alchemy-e09-m1)
- **Needs:** Inventory Rules; Crafting; Equipment Design; Abilities and Talents
- **Limits:** Supplies no substance, recipe, shelf-life value or number. A substance is an item record whose effect is an ability record; a dose is consumed once; healing restores HP only
- **Dice:** None beyond D100 and D20  **Record:** The substance's stock and stated ingredients only
- *Derived prompt (not a rule):* Needs names — E03-ABIL, E16-EQUIP

### E09-CURSE — Curses and corruption (E09-M2) → [B2-09-Alchemy-Curses-and-Corruption](B2-09-Alchemy-Curses-and-Corruption.md)
- **Owning rule:** [Alchemy, Curses and Corruption, Part 2](../../../Rules%20and%20Mechanics/Alchemy%20Curses%20and%20Corruption.md#part-2-curses-and-corruption-e09-m2)
- **Needs:** Abilities and Talents; Disease section 8; Psychology; Universal Progress Tracking
- **Limits:** Supplies no curse, corruption meter, sanity pool or number. A curse is an ability record plus an affliction record with removal conditions; it never forces a player's choices
- **Dice:** None beyond D100 and D20  **Record:** As the affliction record states
- *Derived prompt (not a rule):* Needs names — E03-ABIL

### SUP5-DREAM — Dreams and altered states (SUP-5) → [B2-10-Dreams-and-Altered-States](B2-10-Dreams-and-Altered-States.md)
- **Owning rule:** [Dreams and Altered States](../../../Rules%20and%20Mechanics/Dreams%20and%20Altered%20States.md)
- **Needs:** Technology section 12 scene contract; Psychic Abilities; Divine and Supernatural Abilities; Alchemy, Curses and Corruption; Psychology
- **Limits:** Supplies no method, activation or number. Reuses the one scene contract; no second Health pool; no resource appears or vanishes; only a newly introduced persistent affliction needs an owner-approved affliction profile, while information, memories and existing consequences persist as the contract and approved rules state, and entering or leaving never heals or resets; consent and safe exit remain
- **Dice:** None beyond D100 and D20  **Record:** The scene contract only
- *Derived prompt (not a rule):* Needs names — E06-DIVINE, E07-PSYCHIC, E09-ALCHEMY / E09-CURSE, E14-TECH

### E14-TECH — Technology levels, devices, power, robots and AI, virtual scenes, protective fields (E14-M1, E14-M2) → [B2-11-Technology](B2-11-Technology.md)
- **Owning rule:** [Technology](../../../Rules%20and%20Mechanics/Technology.md)
- **Needs:** Inventory Rules; Crafting; Equipment Design; Abilities and Talents; Campaign Profiles
- **Limits:** Supplies no level scale, device, energy unit or number. A level is a descriptive label; a device is an item record whose function is an ability record; a shared reserve is recorded once. A robot or AI is a creature or NPC record; automation alone is not; a scene contract states carry-in, what reaches the body and persistence; a field is harm protection inside the cap of 3; a device never replaces a skill prerequisite
- **Dice:** None beyond D100 and D20  **Record:** The power source's actual quantity only
- *Derived prompt (not a rule):* Needs names — E03-ABIL, E16-EQUIP

### SUP2B-TECH — Communications technology, advanced networks and utilities, prototypes of advanced items (SUP-2b) → [B2-18-Information-and-World-Activity](B2-18-Information-and-World-Activity.md)
- **Owning rule:** [Information and World Activity](../../../Rules%20and%20Mechanics/Information%20and%20World%20Activity.md) Part 2
- **Needs:** SUP2A-WORLD (Part 1); Technology (E14-M1, E14-M2) and Equipment Design (E16-M1, E16-M2) where selected; Crafting F21; Universal Progress Tracking; Investigation F15; Enterprise and Trade (SUP-3)
- **Limits:** Supplies no technology level number, research currency, capacity table, device table, reliability roll or number. A technology label is descriptive; a channel or network record refers to the device, power and property records and holds no value of its own; a prototype of an advanced item passes the existing collective balance review before it is an accepted item; a new capability is added only by the owner
- **Dice:** None beyond D100 and D20  **Record:** The research record; label and references on the channel and network records
- *Derived prompt (not a rule):* Needs names — E16-EQUIP, SUP2A-WORLD

### E15-AUG — Cybernetics and augmentation (E15-M1) → [B2-12-Cybernetics-and-Augmentation](B2-12-Cybernetics-and-Augmentation.md)
- **Owning rule:** [Cybernetics and Augmentation](../../../Rules%20and%20Mechanics/Augmentation.md)
- **Needs:** Abilities and Talents; Equipment Design; Technology; Injuries and Recovery; Universal Progress Tracking
- **Limits:** Supplies no augmentation, humanity or sanity score, universal limit, failure roll or number. One record for powered, unpowered, biological and magical augmentation; four kinds of function; installation is a UPT project; removal keeps learned skill; nothing heals or replenishes
- **Dice:** None beyond D100 and D20  **Record:** The power source's actual quantity only
- *Derived prompt (not a rule):* Needs names — E03-ABIL, E14-TECH, E16-EQUIP

### E11-MOUNT — Mounts, familiars and companions (E11-M1) → [B2-13-Mounts-and-Companions](B2-13-Mounts-and-Companions.md)
- **Owning rule:** [Mounts and Companions](../../../Rules%20and%20Mechanics/Mounts%20and%20Companions.md)
- **Needs:** NPCs E10; Summoning and Transformation (command limit); Travel and Environment F19A; Universal Progress Tracking; Abilities and Talents
- **Limits:** Supplies no animal, gait table, bond rating, companion level or number. A mount is a creature record plus a profile; a familiar is a creature record plus a link ability; shared perception grants no extra action; companions change only through recorded events or a UPT project, never a currency; F19A horse results unchanged
- **Dice:** None beyond D100 and D20  **Record:** The animal's own care and stamina only
- *Derived prompt (not a rule):* Needs names — E03-ABIL, E08-ENTITY, E10-CREA

### SUP4B-LIFEPATH — Optional lifepath (SUP-4b) → [B2-14-Lifepath](B2-14-Lifepath.md)
- **Owning rule:** [Lifepath](../../../Rules%20and%20Mechanics/Lifepath.md)
- **Needs:** Character Creation F07 and F07A; Psychology; Abilities and Talents (access gates)
- **Limits:** Supplies the procedure only: no table, outcome, modifier, skill, ability or number. An outcome is a suggestion the player may decline; the 350 attribute total, creation budgets, prerequisites and consent are unchanged
- **Dice:** None beyond D100 and D20 (a game's table names its die)  **Record:** One dossier entry per accepted event
- *Derived prompt (not a rule):* Needs names — E03-ABIL

### SUP1-RELIG — Religion and belief: layers 1 and 2 (SUP-1) → [B2-15-Religion-and-Belief](B2-15-Religion-and-Belief.md)
- **Owning rule:** [Religion and Belief](../../../Rules%20and%20Mechanics/Religion%20and%20Belief.md)
- **Needs:** Social Interaction F16; Institutions and Membership (**optional interface only**; usable with SUP1-INST off); Factions and Followers F23; Property and Facilities; World Simulation F24; Divine and Supernatural Abilities (E06-M1, layer 3 only)
- **Limits:** Supplies no Faith attribute, morality score, belief check, piety rating or number. Belief and doctrine are descriptive records; institutions may use the membership record when SUP1-INST is on and otherwise use the F23 faction record; oaths and vows are F16 obligations that grant no power; layer 3 stays with E06-M1
- **Dice:** None beyond D100 and D20  **Record:** None
- *Derived prompt (not a rule):* Needs names — E06-DIVINE, SUP1-INST

### SUP4A-RECREATION — Recreation and competition (SUP-4a) → [B2-16-Personal-Life](B2-16-Personal-Life.md)
- **Owning rule:** [Personal Life](../../../Rules%20and%20Mechanics/Personal%20Life.md) section 3
- **Needs:** Travel and Environment F19D sections 6 and 7; Resolution R01; Economics and Trade F18; Time and Actions; Universal Progress Tracking
- **Limits:** Supplies no die, scoring system or number. A contest states entry terms, judging and prizes before play; rounds reuse opposed checks or one UPT project; a wager is a declared F18 obligation recorded once
- **Dice:** None beyond D100 and D20  **Record:** None

### SUP4A-RESERVE — Active and reserve characters (SUP-4a) → [B2-16-Personal-Life](B2-16-Personal-Life.md)
- **Owning rule:** [Personal Life](../../../Rules%20and%20Mechanics/Personal%20Life.md) section 4
- **Needs:** Character Creation F07A (withdrawal, retirement); Advancement and Training F10, F10A; World Simulation F24
- **Limits:** Supplies no reserve roster, currency or advancement route. A reserve character is an ordinary record; rotation is by player and GM agreement; being in reserve grants nothing; one record per character
- **Dice:** None beyond D100 and D20  **Record:** None

### SUP4A-EXERTION — Emergency exertion (SUP-4a, RD-008) → [B2-16-Personal-Life](B2-16-Personal-Life.md)
- **Owning rule:** [Personal Life](../../../Rules%20and%20Mechanics/Personal%20Life.md) section 5
- **Needs:** Injuries and Recovery F13; Combat (Exhausted); Resolution (push); Survival; Abilities and Talents
- **Limits:** Supplies permission only: no bonus, no additional action, no Stamina cost, no frequency limit, no tracker, no number. Consequences are stated before the player commits and use existing mechanics
- **Dice:** None beyond D100 and D20  **Record:** The existing Stamina and recovery rules only
- *Derived prompt (not a rule):* Needs names — E03-ABIL

### SUP1-INST — Institutions and membership: membership, dispute, status and identity, family and inheritance, education, treaty, sanction and connection records (SUP-1) → [B2-17-Institutions-and-Membership](B2-17-Institutions-and-Membership.md)
- **Owning rule:** [Institutions and Membership](../../../Rules%20and%20Mechanics/Institutions%20and%20Membership.md)
- **Needs:** Social Interaction F16, F16A, F16B; Factions and Followers F23, F23A; Property and Facilities F22E; Economics and Trade F18; Advancement and Training F10, F10A; Character Creation F07A; World Simulation F24
- **Limits:** Supplies no rank formula, standing-to-rank link, status rating, kinship score, inheritance share, credit conversion rate, sanction severity number, relationship score or threshold. One record per person and organization; a dispute is settled once; an alias is an identity claim with its own scope; property is conserved and counted once
- **Dice:** None beyond D100 and D20  **Record:** None

### SUP2A-WORLD — Information channels, disaster chains, network records and research stages (SUP-2a) → [B2-18-Information-and-World-Activity](B2-18-Information-and-World-Activity.md)
- **Owning rule:** [Information and World Activity](../../../Rules%20and%20Mechanics/Information%20and%20World%20Activity.md)
- **Needs:** Investigation F15; World Simulation F24; Travel and Environment F19C and F19D section 2; Survival F20; Property and Facilities F22 and F22F; Universal Progress Tracking; Crafting F21
- **Limits:** Supplies no capacity figure, severity scale, reliability roll, research currency or number. Channel reliability is in words and is distinct from message reliability; shelter is counted once; failure follows written dependencies only; a new capability is added only by the owner. Part 2 is the separate row SUP2B-TECH
- **Dice:** None beyond D100 and D20  **Record:** None

### SUP3-ENTERPRISE — Commercial enterprise record (SUP-3) → [B2-19-Commercial-Enterprises](B2-19-Commercial-Enterprises.md)
- **Owning rule:** [Commercial Enterprises](../../../Rules%20and%20Mechanics/Commercial%20Enterprises.md)
- **Needs:** Property and Facilities F22A to F22G; Economics and Trade F18; Crafting F21; Agriculture F20A; Factions and Followers F23A; Inventory Rules; World Simulation F24 (usable with SUP1-INST off)
- **Limits:** Supplies no profit table, demand number, price, margin, tax rate or valuation. The record holds pointers to existing assets, staff, stock and financial records; revenue is actual recorded earnings; each flow is counted once
- **Dice:** None beyond D100 and D20  **Record:** None
- *Derived prompt (not a rule):* Needs names — F23A

### F23A — Helpers: followers, allies and hirelings → [B2-20-Factions-and-Followers](B2-20-Factions-and-Followers.md)
- **Owning rule:** [F23A](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md#f23a--followers-allies-and-hirelings)
- **Needs:** F16 standing
- **Limits:** Command limit; work crews are counted as labor instead
- **Dice:** D100 only if uncertain  **Record:** Helper line

### F23-CLOCK — Faction progress clocks → [B2-20-Factions-and-Followers](B2-20-Factions-and-Followers.md)
- **Owning rule:** [F23](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md#faction-projects-u18-07)
- **Needs:** A declared positive-integer target
- **Limits:** One tracker per project; each accomplishment counted once; never replaces prerequisites
- **Dice:** None  **Record:** Project line

### F24 — World activity → [B2-21-World-Simulation](B2-21-World-Simulation.md)
- **Owning rule:** [F24](../../../Rules%20and%20Mechanics/World%20Simulation.md)
- **Needs:** F11 clock
- **Limits:** One list; no second clock, daily processing or required event roll
- **Dice:** D100 only if uncertain  **Record:** World list

### F24-IND — Regional indicators → [B2-21-World-Simulation](B2-21-World-Simulation.md)
- **Owning rule:** [F24](../../../Rules%20and%20Mechanics/World%20Simulation.md#lasting-conditions-u19-06)
- **Needs:** Names chosen by the campaign; a recorded cause for each change
- **Limits:** Not a service rating, market state or availability category
- **Dice:** None  **Record:** World list

### F24-TRANS — Campaign profile transitions → [B2-21-World-Simulation](B2-21-World-Simulation.md)
- **Owning rule:** [F24](../../../Rules%20and%20Mechanics/World%20Simulation.md#optional-campaign-transitions-u19-08)
- **Needs:** More than one profile; conditions written in advance; the group's agreement
- **Limits:** Never automatic. The campaign says whether one can be reversed
- **Dice:** None  **Record:** World list

## 5. Dependency closure (CAN-020#dependency-and-incompatibility-closure-requirements; Approved)
Before changing a preset or electing/disabling a module, check the owning rules and layer precedence, module approval, profile, inputs, records, dependencies, conflicts, event ownership, continuity and disclosure. The GM reviews affected characters, records, events and history and approves at a meaningful boundary (the GM previews dependency closure and affected records, obtains table agreement where agency or tone changes, snapshots, applies at a meaningful boundary and records migration; see [B2-23 Part F](B2-23-Optional-Rules-and-Presets.md)). Disabling a module stops future optional effects only after dependency and event review; it never restores spent resources, reverses consequences, erases history or deletes required records. A package that overrides a preset procedure makes the campaign Custom; F27 homebrew dependency checks apply to packages.

**Stated module-to-module relationships in the table:** SUP2B-TECH needs SUP2A-WORLD (Part 1); SUP1-RELIG uses SUP1-INST only as an **optional interface** (usable with SUP1-INST off; otherwise the F23 faction record is used); SUP3-ENTERPRISE is usable with SUP1-INST off; E08-ENTITY's command limit is the F23A command limit; SUP5-DREAM reuses the Technology scene contract (section 12) and names Psychic Abilities, Divine and Supernatural Abilities, Alchemy, Curses and Corruption and Psychology; F23-CLOCK is chosen per project; SUP1-RELIG layer 3 stays with E06-M1.

## 6. Modules outside the B2 scope but named in Needs
E10-CREA (creature and adversary record), E16-EQUIP (equipment design), E12-ENV, E12-COMBAT, E12-VESSEL, E13-MASS, E17-THREAT, E18-LOC and SUP5-HUSBANDRY are covered by other aids; their rows are in [B2-23](B2-23-Optional-Rules-and-Presets.md) Part H by ID and kind.
