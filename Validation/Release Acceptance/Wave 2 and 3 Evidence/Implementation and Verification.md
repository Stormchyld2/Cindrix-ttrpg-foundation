# Wave 2 and Wave 3 Implementation and Verification (E03-M2, E02-M1, E04-M1, E10-M1, E16-M1)

Implementation self-verification, 2026-12-24, on main `543a626`. **This is not independent verification and not acceptance.** Atlas's consolidated independent verification and the owner's acceptance are outstanding; Wave 4 is released only after both (CF-172). Authority: owner authorization 2026-12-24 23:20Z, CF-172 to CF-194 (22 decisions, Option A each, nine binding clarifications). Decision packages: [E03 Part 2 and E02-M1](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/fd8cd9e03aa3b44dbf8cf020bae993791631c2ba/Development/E03-Part-2-Consolidated-Owner-Decision-Package.md); [Wave 3](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/fd8cd9e03aa3b44dbf8cf020bae993791631c2ba/Development/E04-E10-E16-Wave-3-Consolidated-Owner-Decision-Package.md).

## 1. Deliverables

| Milestone | Where implemented | Template |
|---|---|---|
| E03-M2 | [Abilities and Talents](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md) Part 2 (sections 17 to 23) and section 10.5, the shared resistance procedure | [ABILITY](../../../Templates/ABILITY.md) (Category and Resistance prompts) |
| E02-M1 | [Classes and Specializations](../../../Rules%20and%20Mechanics/Classes%20and%20Specializations.md) | [CLASS](../../../Templates/CLASS.md) |
| E04-M1 | [Magic](../../../Rules%20and%20Mechanics/Magic.md) | [PARADIGM](../../../Templates/PARADIGM.md) |
| E10-M1 | [NPCs](../../../Game%20Master/NPCs.md), section E10-M1 | [NPC-OR-CREATURE](../../../Templates/NPC-OR-CREATURE.md) (additive) |
| E16-M1 | [Equipment Design](../../../Rules%20and%20Mechanics/Equipment%20Design.md) | [EQUIPMENT-CATEGORY](../../../Templates/EQUIPMENT-CATEGORY.md) (additive) |

Also updated: Optional Rules rows E02-CLASS, E04-MAGIC, E10-CREA, E16-EQUIP and the E03-ABIL and E01-E10 rows; Mechanical Index MI-038 to MI-041; Template Inventory (25 templates); Character Creation, Combat, Inventory Rules, Advancement and Training, Crafting and the READMEs; the registers (CF-172 to CF-194, CH-0055, DL-0067, CM-0043, CAN-059 to CAN-062, Development Register, Roadmap). Replaced passages (26) are archived verbatim with SHA-256 in [E02 to E16 Wave Corrections](../../../Archive/Superseded%20Material/E02-E16%20Wave%20Corrections.md).

## 2. Binding clarifications

| # | Clarification | Where |
|---:|---|---|
| 1 | Talent flexibility | Abilities and Talents section 18, last paragraph |
| 2 | Module independence | Abilities and Talents section 21; echoed in Classes section 2, Magic section 2 |
| 3 | Classless and hybrid parity | Classes section 4 |
| 4 | Class architecture; learned vs membership-dependent | Classes sections 3 and 7.3 |
| 5 | Magical resources | Magic section 7 |
| 6 | Resistance | Abilities and Talents section 10.5; Magic section 8; ABILITY template |
| 7 | Morale resolution | NPCs section E10.5 |
| 8 | Collective creatures | NPCs section E10.4 |
| 9 | Shield operation | Equipment Design section 5 |

## 3. Decisions

All 22 are implemented as approved: E03-M2-D01 to D08 (CF-173 to CF-180), E02-M1-D01 to D04 (CF-181 to CF-184), E04-M1-D01 to D04 (CF-185 to CF-188), E10-M1-D01 to D03 (CF-189 to CF-191), E16-M1-D01 to D03 (CF-192 to CF-194).

## 4. Scripted verification

132 checks (register and decision presence, nine clarifications in CF-172, structure of each new rule and record, field counts, Optional Rules and Mechanical Index rows with matching columns, template inventory counts, unchanged owning files, archive originals verbatim in `543a626` with matching hashes, and cross-reference links): **132 of 132 pass** in the working tree. Fresh-clone read-back result is recorded in section 7. A separate numeric-token review of the new rule text found only numbers that already exist in the rules cited (the 100-point allocation and its 80 + 20 and 60 + 20 + 20 splits, protection 0 to 3 and the cap of 3, the existing +5 assistance, the 25 fields, section references). **No new number, die, pool, currency, action category or action exception was introduced.**

**Scope.** No change to Time and Actions, Resolution, Injuries and Recovery, Psychology, Attributes, Species and Physiology, Skills, Competencies, Occupations or Survival (diff against `543a626` is empty). Additive pointer text only in Combat, Inventory Rules, Character Creation, Advancement and Training.

## 5. Judgments for Atlas

- **J1.** Category labels Talent and Disadvantage; no new ability field.
- **J2 (replaced by correction 1, CF-195).** Original wording: a class ability record that states neither learned nor membership-dependent is treated as learned. **Now:** every class-granted ability must be classified explicitly; an unclassified grant is incomplete and unavailable; learned status is never assumed from silence. The replaced text is archived.
- **J3.** The morale lead rule (commander, else the GM-named lead, else next named) and the mapping of existing result bands to the five responses (critical or exceptional success to Resolute; strong or standard to Hesitant; failure to Disengaging; critical failure to Breaking, or Yielding where no escape exists). Clarification 7 required both to be stated; neither adds a statistic, number or tracker.
- **J4.** New identifiers E02-CLASS, E04-MAGIC, E10-CREA, E16-EQUIP and MI-038 to MI-041. E10-M1 is placed in the existing NPCs file, not a new file.
- **J5.** The retired 1 to 5 durability scale: three active Crafting passages edited, originals archived. The Phase 1 approval row U16-15 is left unchanged as a historical record.
- **J6.** Shield rule: passive or active defense, not both, for one attack.
- **J7.** The imported NPC-OR-CREATURE and EQUIPMENT-CATEGORY templates received additive sections; their originals remain in Archive/Template History.

## 6. Not done, by design

Calibration, human playtesting, paper-play usability. No spell, class, creature, item, cost amount or catalogue. E04-M2, E05 to E09, E10-M2, E14, E17 and later packages are not started. Wave 4 decisions are prepared separately and not asked here.

## 7. Commits and read-back (initial implementation)

Commits on main, on top of `543a626`: content, rules, templates, archive, evidence and decision packages (`implement E03 Part 2, E02-M1, E04-M1, E10-M1 and E16-M1`); registers (`46fd8fb`, CF-172 to CF-194, CH-0055, DL-0067, CM-0043, CAN-059 to CAN-062); and this read-back record.

**Fresh-clone read-back** of `46fd8fb` from the GitHub remote: 132 of 132 scripted checks pass; every register entry present; archive originals verbatim in `543a626`; all links in the new and changed files resolve. This is implementation self-verification, not independent verification.

## 8. Corrections (owner correction of 2026-12-24 23:39Z, CF-195)

Atlas's independent review at `81b9e7e` passed the architecture subject to three targeted corrections. The owner accepted judgments J1 and J3 to J7 and replaced J2. The consolidated implementation review is not repeated.

| # | Correction | Where | Replaced text |
|---:|---|---|---|
| 1 | Class grants must be classified explicitly; an unclassified grant is incomplete and unavailable; learned is never assumed from silence | [Classes and Specializations](../../../Rules%20and%20Mechanics/Classes%20and%20Specializations.md) sections 5, 7.3 and 13; [CLASS template](../../../Templates/CLASS.md) | [Archive entries 27, 28 and 33](../../../Archive/Superseded%20Material/E02-E16%20Wave%20Corrections.md) |
| 2 | Magic section 5: "one governing resolution procedure per activation" replaces "one check per activation"; opposed checks, resistance checks, harm resolution and extended-work procedures preserved; no redundant casting check | [Magic](../../../Rules%20and%20Mechanics/Magic.md) section 5, example 2 and test 3 | Same archive, entries 29 to 31 |
| 3 | A collective's actions are not multiplied by splitting, combining or extracting members in the current round; collective and coordinated allowances distinguished; F12C and Time and Actions unchanged | [NPCs](../../../Game%20Master/NPCs.md) section E10.4 and E10.8 | Same archive, entry 32 (the insertion of the new allowance table replaces nothing) |

No number, die, pool, currency, action category or action exception was added by the corrections. Scripted verification was extended to 138 checks for the corrections; the result is recorded in section 9.

## 9. Correction commits and read-back

Correction commit `ef462c1` (corrections, archive entries 27 to 33, evidence, CF-195 to CF-217, CH-0056, DL-0068, CM-0044, the Wave 4 package copied to Development with its approval banner), plus this read-back record.

**Fresh-clone read-back** of `ef462c1` from the GitHub remote: 194 of 194 scripted checks pass (the earlier 132 plus the three corrections, the 22 Wave 4 decision records, clarifications 10 to 15 in CF-195, and a check that no Wave 4 rule file exists). Archive originals verbatim in `543a626` (entries 1 to 26) and `81b9e7e` (entries 27 to 33) with matching hashes; all links resolve. Self-verification only. **Wave 4 is approved and not started.**

## 10. Acceptance (CF-218)

Atlas independently verified the three corrections at `c246b0e` (pass; no further remediation). On 2026-12-24 23:45Z the owner formally accepted E03-M2, E02-M1, E04-M1, E10-M1 and E16-M1 (CF-218) and released Wave 4. Calibration, human playtesting, paper-play usability and final release acceptance remain outstanding. No rule text changed by the acceptance record.
