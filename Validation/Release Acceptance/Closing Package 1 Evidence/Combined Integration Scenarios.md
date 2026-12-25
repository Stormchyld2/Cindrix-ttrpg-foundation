# Combined Integration Scenarios (Closing Package 1, section 3.1)

**Status: self-verification by the implementing agent. These are desk checks of written rules against each other. They are not human playtesting, not calibration, not paper-play usability testing, not independent verification and not owner acceptance.** No participant, session or result is claimed. No rule, number, resource, exception, currency or catalogue is introduced; every statement below quotes or points to approved text. Anything a scenario needs that the rules do not state is recorded as a **finding** at the end and is not invented here.

Baseline: `main` at `7dbf4dc` (acceptance of E18-M2, CF-295). Rule links are relative to this folder.

**Method.** For each scenario: the modules it needs (module ids from the [module configuration table](../../../Rules%20and%20Mechanics/Optional%20Rules.md)); a numbered walk through the rules in the order a table would meet them, naming the rule that applies, which record owns each changed state, and what each action costs; then three variants: *single module* (the one new module with only core rules), *combined* (the walk itself) and *disabled* (each module's "When off" cell, quoted from the table). A scenario passes when every step has exactly one governing rule, no step needs a number or exception the rules do not give, and no state is recorded in two places.

Shorthand: HP, Stamina, harm, injuries, deterioration are from [Injuries and Recovery](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md); "cap of 3" is the combat protection cap; "UPT" is [Universal Progress Tracking](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md).

---

## Scenario 1. A transformed, injured summoner on a flying mount loses consciousness

**Modules:** E03-ABIL, E08-ENTITY (summoning and form), E11-MOUNT, E12-COMBAT, E12-ENV (air profile), E10-CREA (the mount's creature record). Core: Injuries and Recovery, Factions and Followers F23A.

**Setup.** Ilse (PRE 50) holds a form record (a differences-only record on her Base, with temporary Modifiers) and has summoned a guardian under an entity contract. She rides a trained flying mount, which is an E10 creature record plus a mount profile. She has taken harm earlier in the scene.

| # | Event | Governing rule | State owner | Result |
|---|---|---|---|---|
| 1 | Ilse changes form before the flight | [Summoning and Transformation](../../../Rules%20and%20Mechanics/Summoning%20and%20Transformation.md) sections 15 to 17 | Form record (differences only) on her character record | The change gives no extra action and takes the action the record states. Max Health and max Stamina follow section 16; **current values never rise** and are clamped down if the new maximum is lower |
| 2 | The guardian and the mount are both directed | Section 3 of that file; [Factions and Followers](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md) F23A (OD-29); [Mounted and Vehicle Combat](../../../Rules%20and%20Mechanics/Mounted%20and%20Vehicle%20Combat.md) section 4 rule 3 | Limit max(1, floor(PRE/25)) = 2 for PRE 50, counted once per being directed | The guardian and the directed mount use the whole limit. Directing gives no free action. A third being would be **beyond the limit**, and its outcome is whatever its contract's "number beyond the shared limit" row states |
| 3 | Rider and mount move and fight | Mounted and Vehicle Combat section 4 rules 1 and 2 | Rider's record and mount's record are separate | The rider's movement action moves both, **counted once**; the mount's own turn gives the rider no second movement. Each has one reaction of its own |
| 4 | The mount flies | [Environment Profiles](../../../Rules%20and%20Mechanics/Environment%20Profiles.md) section 7 (air: movement by flight; falling belongs to E12-Ma); Mounted and Vehicle Combat section 11 example 3 | Air profile written by the game | Speed classes from F19E; breathing and exposure only where the profile names them; no map |
| 5 | Ilse takes harm and reaches zero HP | [Injuries and Recovery](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md) "Zero HP and deterioration" | HP and injuries on her record | **Incapacitated, not dead.** Stable or unstable by the injury's severity; deterioration boxes (three by default) start after the initial round |
| 6 | The guardian loses its director | Summoning and Transformation section 5 row "Director incapacitated or lost" | The entity contract | The contract's own stated outcome applies, chosen from its approved list (dismissal, return, dissolution, release, continued independent existence or another approved outcome). **Injuries and resource expenditure stay.** The guardian is not automatically hostile |
| 7 | The form's maintenance can no longer be met | Section 17 rule 3 (a form that ends abnormally) and the form record's own maintenance statement | Form record | She returns to her original form **with the injuries the form took and no free recovery**; current values are clamped to the original maxima and **reverting never heals** |
| 8 | Whether she stays mounted | Mounted and Vehicle Combat section 6 rule 2 | GM states the circumstances in words | An unconscious rider's seat is a fiction judgement the GM states (harness, grip, saddle); no table decides it. **If she falls,** the actual height uses the **existing fall bands** of Injuries and Recovery (Falls and environmental harm). No mounted fall table exists; **harm is applied once** (section 6 rule 4) |
| 9 | The mount's behaviour | Section 6 rule 3 | Mount's creature record | A mount whose rider no longer directs it acts from its own motives under the GM and **leaves the command limit**. It resolves morale as an individual and may run, balk or stay as its record says |
| 10 | Ilse's allies respond | Injuries and Recovery "Saving a fallen teammate" | The one stabilization procedure | One procedure applies whatever her form was; the form record is not consulted for stabilization |

**Variants.**
- *Single module, E12-COMBAT alone, no summoning:* steps 3, 4, 5, 8 and 9 work unchanged; the thrown or fallen rider is the Low profile or a height band as stated.
- *Single module, E08-ENTITY alone, no mount:* steps 1, 2, 5, 6 and 7 work unchanged.
- *Disabled:* E08-ENTITY off: "No entity contract, method or form exists"; E11-MOUNT off: "F19A and the follower rules work as before; no mount, familiar or companion record exists"; E12-COMBAT off: "F19A, F12B and F19E apply as before"; E12-ENV off: "F19C works as before; no profile exists". The command limit stays in force with every other module off because **its authority is F23A in Factions and Followers**, so a game with mounts and no entity module is not left without a limit.

**Result: pass by desk check.** Each changed state has one record: HP and injuries on the character record, the form on the form record, the contract on the contract, the mount on its creature record. Findings 1 and 2 below concern wording only.

---

## Scenario 2. An augmented character with an enchanted weapon against a resistant creature

**Modules:** E15-AUG, E05-RITUAL (enchantment, section 15 host damage), E16-EQUIP, E10-CREA, E03-ABIL. Core: Combat harm and the cap of 3.

**Setup.** Joss has one augmentation record (a powered arm, with a power source and upkeep) and carries a weapon with an enchantment record. The creature has an E10 record with a natural protection rating of 0 to 3 for a named kind of harm and a vulnerability to a second kind.

| # | Event | Governing rule | State owner | Result |
|---|---|---|---|---|
| 1 | Joss attacks | Combat (the one D100 attack check; the one D20 harm roll) | Weapon record (harm profile); augmentation record (function) | No second attack roll arises from the arm or the enchantment. The augmentation is one of four kinds of function in [Augmentation](../../../Rules%20and%20Mechanics/Augmentation.md); any bonus it gives is a **temporary modifier from the record**, never a new statistic |
| 2 | The enchantment applies | [Rituals and Enchantment](../../../Rules%20and%20Mechanics/Rituals%20and%20Enchantment.md); [Abilities and Talents](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md) section 10.4 | Enchantment record on the host item | Where the item is a weapon, **the harm profile stays inside the existing limits** whatever the enchantment's state (section 15 rule 5). No positive modifier from the enchantment and the arm is counted twice for the same advantage (Abilities and Talents stacking rule) |
| 3 | The creature's protection | [Species and Physiology](../../../Rules%20and%20Mechanics/Species%20and%20Physiology.md) section 9; Abilities and Talents section 10.4 | The creature's record | Natural protection counts **inside the cap of 3 together with armor and any other protection**, only against the kind of harm it protects against. **Vulnerability raises the harm profile one step.** Exceptional immunity exists only through a specifically approved module or profile and is not assumed |
| 4 | The enchanted weapon names a kind of harm | Abilities and Talents section 10.4 and section 11 (compatibility decided before rolling) | Enchantment record (source label in its Description) | The protection or vulnerability applies only if the kind of harm named matches. A source-named effect does not affect another source (Divine and Supernatural Abilities section 6) |
| 5 | The weapon is damaged in the fight | Rituals and Enchantment section 15 rules 1 to 4 | Item condition (Usable, Degraded, Unusable) and enchantment status are **two separate states** | The enchantment record must already state what happens when the host is Degraded, Unusable or destroyed (continues, suspended, destroyed, recoverable). A record silent on this is **incomplete and unavailable for play** before the fight, so this step never arises with an incomplete record |
| 6 | The arm fails or loses power | Augmentation sections 5 and 6 | Augmentation record; the power source's actual quantity | **Depleted, not broken.** Upkeep is the source's own quantity, not a new pool. Removing or replacing the arm **preserves injuries and learned skills and heals nothing automatically** |
| 7 | Joss is struck back | Combat protection cap | Armor and any augmentation protection together | **One cap of 3** across armor, augmentation and enchantment; the same protection is never counted through two records |

**Variants.**
- *Single module, E15-AUG only:* steps 1, 6 and 7 work with ordinary equipment.
- *Single module, E05-RITUAL only:* steps 2, 4 and 5 work with an ordinary body.
- *Disabled:* E15-AUG off: "No augmentation record exists"; E05-RITUAL off: "No ritual or enchantment record exists"; E10-CREA off: "The existing NPC procedures apply unchanged"; E16-EQUIP off: "Existing records and rules apply unchanged". With the creature's protection written as an ordinary natural-protection line, the scenario works with only E01-SPEC or the existing NPC record.

**Result: pass by desk check.** Protection and vulnerability have one procedure (the E01-D10 rating of 0 to 3, inside the cap of 3), so the resistant creature, armor, an augmentation and an enchantment cannot stack past it. No finding.

---

## Scenario 3. An alchemical remedy for a cursed injury during a siege

**Modules:** E09-ALCHEMY, E09-CURSE, E13-MASS, E14-TECH not needed. Core: Disease section 8 (affliction record), Injuries and Recovery, Property and Facilities F22C, Food and supply rules F20, F24.

**Setup.** Marek was wounded by a cursed blade during the defence of a fortified town. The curse is an ability record plus an affliction record (classification Supernatural). A healer carries a prepared substance. The town is under siege and supplies are short.

| # | Event | Governing rule | State owner | Result |
|---|---|---|---|---|
| 1 | The siege is running | [Mass Conflict and Sieges](../../../Rules%20and%20Mechanics/Mass%20Conflict%20and%20Sieges.md) sections 3, 4, 6 | The force record and the fortification's F22 structure record | Mass combat is the F12C clash extended; **player characters are never abstracted**: Marek and the healer act as individuals while the clash is resolved by leaders' opposed checks. The prepared position gives the existing ground modifier and nothing more |
| 2 | Supply is short | Section 6 rules 4 and 5; F20 and F24 | **Recorded once** in F20 and F24 | The effect on the clash is the existing supply and morale modifier. **UPT does not duplicate** the deprivation; there is no blockade number or starvation clock |
| 3 | The healer treats the injury | Injuries and Recovery (stabilization and healing) | Marek's HP and injury record | Ordinary treatment is the one stabilization procedure |
| 4 | The substance is used | [Alchemy, Curses and Corruption](../../../Rules%20and%20Mechanics/Alchemy%20Curses%20and%20Corruption.md) section 4 rules 1 to 4 | Substance record and inventory stock | **A dose is consumed once**; no second depletion check. **Healing stays HP only: an injury remains** unless the game writes an owner-approved exception in its profile. Ingredients come from stock, not from a successful check (rule 7); preparation uses crafting and UPT where extended, adding no check of its own |
| 5 | Is the curse removed? | Section 8 (curse record); [Abilities and Talents](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md) section 11 | Curse ability record and affliction record | Removal is **by the curse's own terms, or by an effect that names the curse's source** (Divine and Supernatural Abilities section 6). **Compatibility is decided before rolling** (section 11 rule 3): an ordinary remedy does not automatically neutralize a supernatural effect. If the substance record names the curse's source and states a counteracting method, the uncertain attempt is **one ordinary D100 resolution**, opposed or passive as the curse record's three resistance statements say; otherwise the remedy treats HP only and the curse stays |
| 6 | The curse pressures Marek | Section 8 (a curse never forces player choices) | Affliction record | **One event charges stress or affliction, not both.** Marek's decisions stay his |
| 7 | The siege ends | Mass Conflict and Sieges section 7 | Force records | Losses and recovery use the existing loss table; Marek's own injury and curse are not recovered by the clash result |

**Variants.**
- *Single module, E09-ALCHEMY only:* steps 3 and 4 work; a curse-free injury is healed to HP as stated.
- *Single module, E09-CURSE only:* steps 5 and 6 work with removal by the curse's own terms (a quest, an oath, an event).
- *Single module, E13-MASS only:* steps 1, 2, 7 work with ordinary wounds.
- *Disabled:* E09-ALCHEMY off: "No substance record exists"; E09-CURSE off: "No curse or corruption record exists"; E13-MASS off: "The F12C force clash works as before".

**Result: pass by desk check.** Healing, curse, supply shortage and siege labour each have one owner; the remedy cannot silently do two jobs. Marek's HP is restored once, the injury and the curse remain unless a stated method names the source.

---

## Scenario 4. Class change, an order, a divine power, a broken vow and loss of access

**Modules:** E02-CLASS, E06-DIVINE, SUP1-RELIG, SUP1-INST, E03-ABIL. Core: Advancement and Training, Social Interaction F16, Factions and Followers F23.

**Setup.** Brother Tamsin has a class, belongs to an order (an F23 organization with a membership record), holds a divine power from a source that states terms, and has taken a vow.

| # | Event | Governing rule | State owner | Result |
|---|---|---|---|---|
| 1 | Tamsin changes class | [Classes and Specializations](../../../Rules%20and%20Mechanics/Classes%20and%20Specializations.md) section 7.1 and 7.3 | Class record and character record | **No new creation points and no second starting package.** Previously earned skills and competencies **remain intact**. Learned grants are kept; membership-dependent grants are **suspended while the requirement is unmet, not erased and not refunded**. Every grant must be classified; an unclassified grant is **incomplete and unavailable** |
| 2 | Two classes held together | Section 7.2 | Class records | They **share the one 100-point allocation**; a benefit granted by both is granted once |
| 3 | The order | [Institutions and Membership](../../../Rules%20and%20Mechanics/Institutions%20and%20Membership.md); Factions and Followers | Membership record | Membership and any office are one record; leaving the order is a membership change, not a class change, unless the class record ties them (Classes section 8 obligations: duty, vow, code, affiliation) |
| 4 | The divine power | [Divine and Supernatural Abilities](../../../Rules%20and%20Mechanics/Divine%20and%20Supernatural%20Abilities.md) section 4 | E03 ability record with source terms in **Prerequisites and Restrictions** | Each term is either a permanent prerequisite or a continuing activation requirement, **stated in the record**; an unstated classification makes the record incomplete and unavailable. Judged **by the stated terms, never by a universal morality system** |
| 5 | Tamsin breaks the vow | [Religion and Belief](../../../Rules%20and%20Mechanics/Religion%20and%20Belief.md) section 5 | A recorded F16 obligation | Breach is what the **terms state**, decided by whoever the record names (a dispute record where contested). The **one consequence** is a standing event under F16 or F23, or an F18 obligation. **A breach never takes a player's decision**; Tamsin may break it. A vow grants no power here |
| 6 | Loss of access | Divine and Supernatural Abilities section 4; Abilities and Talents section 12.3; Classes section 7.3 | The ability record's own terms | If the broken vow was a **continuing term** of the power, use is **suspended** while unmet: training and learning stay, resources and duration are not reset, nothing is refunded; regaining the term restores use. If the term was a one-time prerequisite, the power is **kept**. If the power was a membership-dependent class grant, the same suspension applies |
| 7 | Restoration | Same sections; counteracting rules | The source and the term | Regaining the term, or an effect that **names the source**, restores use. Divine intervention is off unless the profile turns it on and never decides a player's actions (section 5) |

**Variants.**
- *Single module, E02-CLASS only:* steps 1, 2 and the class obligation in step 3 work with ordinary occupation skills.
- *Single module, E06-DIVINE only, no classes:* steps 4, 6, 7 work with the power as a granted E03 record.
- *Single module, SUP1-RELIG only:* step 5 works with a vow and no power: the consequence is the one standing event.
- *Disabled:* E02-CLASS off: "Every character uses occupation or classless creation and no class line appears"; E06-DIVINE off: "No granted-power record exists"; SUP1-RELIG off: "No belief or religious institution record exists; E06-M1 works as before"; SUP1-INST can be off because it is an **optional interface only** of SUP1-RELIG and membership then falls back to Factions and Followers F23.

**Result: pass by desk check.** The three losses (class, membership, power) use one suspension rule (Abilities and Talents 12.3) and nothing is deleted or refunded. No finding.

---

## Scenario 5. Death, an heir and return by an approved method

**Modules:** Core (Character Creation, Injuries and Recovery); optional: E01-SPEC (optional), SUP4A-RESERVE optional, E08-ENTITY for identity, E06-DIVINE or E04-MAGIC for a resurrection method, SUP1-INST for succession.

**Setup.** Corin's player has chosen Standard mortality. Corin reaches the deterioration limit and dies; the party owns property; Corin led a faction; later a game that turns on an approved resurrection method considers returning him.

| # | Event | Governing rule | State owner | Result |
|---|---|---|---|---|
| 1 | Death | Injuries and Recovery "Zero HP and deterioration" | The deterioration record | At the configured limit, **Standard mortality resolves as death**; the chosen less lethal variant is the one agreed before play |
| 2 | The player makes a successor | [Character Creation](../../../Rules%20and%20Mechanics/Character%20Creation.md) section 3 | New character record | **Same point budget**; up to the stated training lead-in; personal gear to the successor **only if the fiction allows** it (an heir, a friend, a will); **no inherited stress or injury** |
| 3 | Standing carries | Same section | Standing record | Standing carries at **half, rounded toward zero**, as written |
| 4 | An heir to property and office | [Factions and Followers](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md) succession; Property and Facilities; Institutions and Membership | Property record; leader record | Succession of leaders and assets follows the F23 succession rules; ownership is **one record** and passes once |
| 5 | A return is proposed | [Injuries and Recovery](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md) section 10 (Death and resurrection) | The game's approved profile | **Resurrection and restoration are optional supernatural modules** that need an approved profile; **nothing is on by default**, and Blackbox does not inherit it from the Foundation |
| 6 | The identity statements | [Summoning and Transformation](../../../Rules%20and%20Mechanics/Summoning%20and%20Transformation.md) section 6 | Identity statement before play | Four statements before play: **same person, who plays, what is kept, and the player agrees.** No method is on by default; the player's consent is required |
| 7 | The returned character | Sections 5, 17 and 6 of the same file; Injuries and Recovery | Character record | **Injuries and resource expenditure stay as the method states**; healing from a method restores HP only; no free recovery; the successor, if any, is a separate decision of the player (retire or keep) |
| 8 | Retirement instead | Character Creation section 3.3 | Character record | A retired character leaves play by the player's choice; the same successor rules apply |

**Variants.**
- *Core only:* steps 1 to 4 and 8 work with no module.
- *Single module, E08-ENTITY only:* step 6 works for a resurrection written by the game as a method; with the module off the **core** has no identity statement, so a game must not claim a return.
- *Disabled:* E06-DIVINE off: "No granted-power record exists"; E04-MAGIC off: "No magical field, resource or check exists"; E08-ENTITY off: "No entity contract, method or form exists". With all three off, a return is not available and the successor rule governs, which is the stated default.

**Result: pass by desk check.** A death is never reversed unless a profile approves the method, the player agrees, and identity is stated; the successor and the returned character cannot both be the same record.

**Boundary.** The rules give no rule for a returned character who finds a successor already in play; this is the player's choice (retire either) and is left to the table, not written here. See finding 4.

---

## Scenario 6. One new game configured from each genre, using only rules and templates

**Method.** Each game follows the derived-game procedure in [Project Initialization](../../../Governance/PROJECT-INITIALIZATION.md): provenance, fresh records, project definition, module applicability in the Mechanical Index, then the game's own setting. Nothing here edits a rule file or a template; every choice is a selection the existing files provide. The Foundation's own statements (Optional Rules "module configuration table"; [Campaign Profiles](../../../Rules%20and%20Mechanics/Campaign%20Profiles.md) independent configuration domains; the three-genre signal station in [Campaign Management](../../../Game%20Master/Campaign%20Management.md) E18.12) are the sources. The genre belongs to the game, never to the Foundation.

| Item | Game A: nonmagical (a river-port crime drama) | Game B: fantasy (a borderland survey) | Game C: technological (an orbital relay station) |
|---|---|---|---|
| Preset | Standard | Standard | Standard |
| Modules on (examples) | E10-CREA, E17-THREAT, E18-LOC, E11-MOUNT (horses), SUP1-INST | the same plus E03-ABIL, E04-MAGIC, E06-DIVINE, E05-RITUAL, E09-ALCHEMY, E02-CLASS, E12-COMBAT | E03-ABIL, E14-TECH, E15-AUG, E12-ENV (vacuum and zero gravity), E12-VESSEL, E10-CREA |
| Modules off | every supernatural and technology module; each "When off" cell supplies the fallback | E14-TECH, E15-AUG, E12-VESSEL | E04-MAGIC and the other supernatural modules |
| Currency, units, catalogue | Currency and value domain; own catalogue slots | the same domain, a different selection | the same domain, a different selection |
| Templates used | CHARACTER-CREATION, SETTING-OR-REGION, ORGANIZATION-OR-FACTION, NPC-OR-CREATURE, LOCATION, ENCOUNTER, CAMPAIGN-CALENDAR-CONFIGURATION, EQUIPMENT-CATEGORY | plus SPECIES, CLASS, PARADIGM, ABILITY, RELIGION-OR-DIVINE-TRADITION, ENVIRONMENT-PROFILE | plus DEVICE, AUGMENTATION, VEHICLE-RECORD, VESSEL-SECTION, ENVIRONMENT-PROFILE, SCENE-CONTRACT, NETWORK-RECORD |
| Rule files edited | none | none | none |

**One scenario in each game (same procedure, different selections).** A signal station goes silent. In Game A the station is a harbour light with a keeper; in Game B a hilltop beacon; in Game C a relay buoy. The same LOCATION fields, ENCOUNTER record, ARC-RECORD and SCENE-CONTRACT apply, as E18.12 already demonstrates for the location.

Desk checks, repeated for each game:
1. **Initialization completes from rules and templates.** All steps of the derived-game procedure name an existing file; nothing needs a new rule. *Pass.*
2. **Every mechanic the game uses has one owner.** Game A resolves a chase with F12B; Game B resolves a ritual with E05; Game C resolves a leak with E12-ENV and Technology. *Pass.*
3. **Disabled modules cost nothing.** Game A has no ability field, resource, device or form record (the "When off" cells above); Game C has no magical field. No sheet carries an empty required field for a disabled module. *Pass.*
4. **No genre bleed.** The Foundation's examples are marked non-normative; game values are marked as game values. Nothing in the rule files names a setting. *Pass with one finding on residual setting terms (finding 5).*
5. **Needed content is a game value.** The three games each need game values the Foundation deliberately does not supply (a catalogue, a spell list, a device list). The rules direct the game to supply them; none is required for the rules to work. *Pass.*

**Result: pass by desk check.** These are paper configurations; no game was built, and no usability claim is made.

---

## Findings from the scenario desk checks

These are the only defects or gaps found. None is a new mechanical rule. Corrections made under Closing Package 1 are limited to restoring consistency of approved text and are recorded in the Change Register.

1. **Stale sentence (defect, correct).** [Mounts and Companions](../../../Rules%20and%20Mechanics/Mounts%20and%20Companions.md) section 3 rule 3 says combat in flying and swimming modes "waits for E12 and is not written here". E12-Ma is accepted and written in [Mounted and Vehicle Combat](../../../Rules%20and%20Mechanics/Mounted%20and%20Vehicle%20Combat.md). The sentence is replaced with a pointer; the replaced line is archived with its SHA-256.
2. **Ownership wording (defect, correct).** [Summoning and Transformation](../../../Rules%20and%20Mechanics/Summoning%20and%20Transformation.md) scope says E08-M1 "owns ... the shared command limit", but section 3 and Factions and Followers F23A (OD-29) state the limit max(1, floor(PRE/25)) as an existing approved rule. The scope sentence is clarified to say that E08-M1 owns how the one limit applies to entities and F23A owns the limit itself; no value changes. The replaced text is archived.
3. **Observation, no change.** No rule states whether an unconscious rider stays seated. Mounted and Vehicle Combat section 6 rule 2 deliberately leaves it to the GM's statement of actual circumstances. This is consistent with the approved design (no new table) and is recorded for the human playtest plan.
4. **Observation, no change.** No rule states what happens when a character is returned while the player's successor is already in play. The player's choice and the identity statements cover it; recorded for the playtest plan.
5. **Observation for Phase 5.** Residual setting terms in some older rule files (IS-006 context) are recorded in the Issue Register reconciliation, not here.

**What this evidence does not show.** It does not show that the rules are fun, balanced, quick or usable at a table; that any number is right; or that a new reader can run these scenarios. Those need human playtesting (FEX-35, FEX-36, FEX-40), which has not been done.
