# Wave 4 Implementation and Verification (E04-M2 to E17-M1)

This is an implementation and self-verification record for the ten Wave 4 milestones. **It is not independent verification and not acceptance.** Atlas's independent verification and the owner's formal acceptance are outstanding. Calibration, human playtesting and paper-play usability are outstanding for every milestone. Nothing for Wave 5 was developed.

## 1. Authority

Owner release 2026-12-24 23:45Z (CF-218): "Release Wave 4. Immediately implement all ten authorized Wave 4 milestones under CF-195 through CF-217, including all 22 approved decisions and binding clarifications 10–15." Baseline: acceptance commit `272d0e1`. Decisions CF-196 to CF-217 (package: [Wave 4 Consolidated Owner Decision Package](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/fd8cd9e03aa3b44dbf8cf020bae993791631c2ba/Development/Wave-4-Consolidated-Owner-Decision-Package.md)). No new owner decision was needed and none was recorded; no numerical value, resource pool, advancement currency or action exception was introduced.

## 2. What was implemented

| Milestone | Decisions | Where | Module / record |
|---|---|---|---|
| E04-M2 supernatural travel | D01 (CF-196) | [Magic section 17 to 19](../../../Rules%20and%20Mechanics/Magic.md#17-supernatural-travel-e04-m2-d01) | E04-MAGIC; MI-039; CAN-063 |
| E05-M1 rituals | D01, D02 (CF-197, CF-198) | [Rituals and Enchantment](../../../Rules%20and%20Mechanics/Rituals%20and%20Enchantment.md) | E05-RITUAL; MI-042; CAN-064 |
| E06-M1 divine and supernatural | D01 to D03 (CF-199 to CF-201) | [Divine and Supernatural Abilities](../../../Rules%20and%20Mechanics/Divine%20and%20Supernatural%20Abilities.md) | E06-DIVINE; MI-043; CAN-065 |
| E07-M1 psychic | D01 to D03 (CF-202 to CF-204) | [Psychic Abilities](../../../Rules%20and%20Mechanics/Psychic%20Abilities.md) | E07-PSYCHIC; MI-044; CAN-066 |
| E08-M1 summoning and control | D01 to D03 (CF-205 to CF-207), clarifications 10, 11 | [Summoning and Transformation](../../../Rules%20and%20Mechanics/Summoning%20and%20Transformation.md); template ENTITY-CONTRACT | E08-ENTITY; MI-045; CAN-067 |
| E09-M1 alchemy | D01 (CF-208) | [Alchemy, Curses and Corruption, Part 1](../../../Rules%20and%20Mechanics/Alchemy%20Curses%20and%20Corruption.md#part-1-alchemy-e09-m1) | E09-ALCHEMY; MI-046; CAN-068 |
| E09-M2 curses and corruption | D01, D02 (CF-209, CF-210) | Part 2 of the same file (curse record at section 8) | E09-CURSE; MI-047; CAN-068 |
| E10-M2 special abilities, attributes above 100 | D01, D02 (CF-211, CF-212), clarification 12 | [NPCs E10.10 to E10.15](../../../Game%20Master/NPCs.md#e10-m2--creature-special-abilities-and-attributes-above-100) | E10-CREA; MI-040; CAN-069 |
| E14-M1 technology | D01, D02 (CF-213, CF-214), clarification 13 | [Technology](../../../Rules%20and%20Mechanics/Technology.md); template DEVICE | E14-TECH; MI-048; CAN-070 |
| E17-M1 threat | D01 to D03 (CF-215 to CF-217), clarifications 14, 15 | [Game Master Rules, E17-M1](../../../Game%20Master/Game%20Master%20Rules.md#e17-m1--threat-assessment-and-the-encounter-record-main-version); template ENCOUNTER | E17-THREAT; MI-049; CAN-071 |

Integration: Optional Rules rows for the eight new modules (each 12 cells, Off, Elective); MI-042 to MI-049 in both Mechanical Index tables; Template Inventory 25 to 28 templates (Encounters now covered; outstanding or partial 6); additive pointers in Travel and Environment, Factions and Followers, GM-02 and the READMEs; registers CH-0058, DL-0070, CM-0046, CAN-063 to CAN-071, Development Register rows and Roadmap note. Replaced passages (12) are archived verbatim with SHA-256 in [E04 to E17 Wave 4 Corrections](../../../Archive/Superseded%20Material/E04-E17%20Wave%204%20Corrections.md) (provenance `272d0e1`).

## 3. Not developed (kept out on purpose)

E05-M2 (enchantment), E08-M2 (transformation methods), E14-M2 (robots and AI, virtual scenes, protective fields, device-assisted checks) and E17-M2 (final threat check) are not authorized by this release and not written. Each file lists them as an open item. No Wave 5 content exists.

## 4. Judgments for Atlas

1. **New identifiers.** Eight module ids, MI-042 to MI-049 and CAN-063 to CAN-071 were assigned by the sequence; E04-M2 and E10-M2 reuse MI-039, MI-040 and the E04-MAGIC and E10-CREA rows. No CF number was added, since no new decision exists.
2. **File shape.** Enchantment is deferred, so the file is named Rituals and Enchantment with Part 1 only. Alchemy, curses and corruption share one file so that "Alchemy, Curses and Corruption section 8" (cited by the Divine and Psychic files) is the curse record.
3. **E08-M1 effective tactical control.** The text defines it as "the character's decisions determine what the entity does in the encounter", counts chains toward the original director, and says beings beyond the limit act on their own motives under the GM. This applies clarification 11 and adds no number.
4. **E17 word mapping.** Manageable stays; Serious becomes Significant; Grave becomes Severe; Minimal and Overwhelming are by judgment. A short pointer was inserted after GM-02's text; no GM-02 line was removed.
5. **E10.11 four-way distinction.** Raw attribute, modifier, derived statistic and final D100 target are separated; "no new cap on the modifier" restates the existing Attributes rule and does not add one.
6. **Three new templates** (ENTITY-CONTRACT, DEVICE, ENCOUNTER) carry only the fields the approved rules name.

## 5. Self-verification (implementation, not independent)

Working tree at the commit named in section 6. Scripted checks (Wave 4 script, 141 checks, 141 pass) cover: file and section presence; eight module rows (12 cells, Off); MI rows in both tables; template counts and links; CF-196 to CF-217 and all 22 decision ids cited; clarifications 10 to 15; key rules (shared command limit, no independent-NPC conversion, 1 to 99 target, no fifth harm profile, threat words, no corruption meter, removal required, no universal energy unit, depleted not broken); numeral review of the new files (only existing numbers cited); archive originals verbatim in `272d0e1` with matching SHA-256; ten owning files unchanged (Time and Actions, Resolution, Injuries and Recovery, Psychology, Attributes, Species and Physiology, Skills, Competencies, Occupations, Survival, plus Abilities and Talents, Classes, Equipment Design, Disease, UPT); GM-02 and Factions edits additive; registers; no Wave 5 files. The earlier 194-check script still passes except four checks that assert the pre-Wave 4 state (Wave 4 not implemented; CF range to 217; template count 25; 33 archive originals vs `272d0e1`), which are superseded by the Wave 4 script. Relative-link check: zero broken links.

## 6. Read-back

Content commit `4746e2e4b3ac9cfddef4568037fece229bceef7d` on main (pushed). Fresh clone of main at that revision: Wave 4 script 141 of 141 pass; relative-link check zero broken; earlier script 190 of 194 with the four stale pre-Wave 4 assertions listed in section 5 as the only failures. This read-back is self-verification, not independent verification.

## 7. Atlas's three corrections (CF-219, 2026-12-25)

Atlas reviewed Wave 4 independently at `f079f1f`; the owner authorized three targeted corrections. Accepted mechanics were not reopened and the Wave 4 audit was not repeated.

1. **E06 (Divine and Supernatural Abilities section 6).** The sentence that a game with one source needs no label at all is replaced: there is no single-source exemption, and every supernatural ability carries a source label.
2. **E07 (Psychic Abilities section 3, example 1, test 1).** "Willing contact needs no roll" is replaced: willing contact removes the resistance step and the contact roll, but the effect still resolves under the record's one governing resolution procedure where its outcome is uncertain (Abilities and Talents section 5); a record that states a routine effect needs no roll.
3. **E17 (Game Master Rules E17.4).** The example "environmental harm roll of 12" was impossible under the existing conversion (one D20 roll gives base 1 to 4, plus 0 to 3 by profile, so harm 1 to 7). It now reads: an unprotected 3-HP participant facing a High hazard reaches zero HP on any result (harm 3 to 6); an 8-HP participant keeps 2 to 5 HP but may take a moderate (2 to 3) or severe (4 to 6) injury, since severity is set by harm before the HP clamp ([Injuries and Recovery](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#falls-and-environmental-harm-d20-conversion)). No number was introduced; all values are existing.

The three replaced passages are entries 13 to 17 of the [Wave 4 archive](../../../Archive/Superseded%20Material/E04-E17%20Wave%204%20Corrections.md) (provenance `f079f1f`, SHA-256 each). Records: CF-219, CH-0059, DL-0071, CM-0047.

Read-back of the corrections: content commit `536cf752490d844cdb0be11b2c52f8c508696a42`; fresh clone of main at that revision: Wave 4 script 141 of 141 pass, zero broken links. Self-verification only, not independent verification.

## 8. Independent verification and acceptance (CF-220, 2026-12-25)

Atlas independently verified the three corrections at `72f1857`; all three passed and all six implementation judgments in section 4 were accepted. The owner formally accepted all ten Wave 4 milestones (CF-220). Calibration, human playtesting, paper-play usability and final release acceptance remain outstanding. Status wording in the Wave 4 files, Canon Register rows CAN-063 to CAN-071, Mechanical Index rows MI-042 to MI-049, the Template Inventory and the Development Register were updated to accepted.
