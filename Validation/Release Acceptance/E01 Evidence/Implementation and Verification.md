# E01 Implementation and Verification

**Evidence record | 2026-12-24 | Status: E01 (species, ancestry and physiology) is implemented, independently verified by Atlas and formally accepted by the owner at `5d0b182` (CF-170). Sections 1 to 10 are the implementation-time record and are retained unchanged; see section 11.**

All checks in this record were made by the implementing agent. **None is independent verification, calibration or human playtesting.** Do not read this record as any of those.

## 1. Authority and scope

| Item | Value |
|---|---|
| Owner directive | 2026-12-24 22:54Z: E03 Part 1 formally accepted at `70a7391` (CF-167); E01 released; "implement all eighteen approved decisions and four binding clarifications in full under the accelerated development directive" (AGENTS.md section 11). Recorded as CF-168 |
| Decisions implemented | E01-D01 to E01-D18 (Option A each) with the four binding clarifications on D08, D09, D10 and D13, recorded as CF-117 to CF-135; documentation accepted CF-141; dependency sequence CF-163 and CF-164 |
| Baseline | `main` at `9edf2c0` (E03 acceptance record). No later commit existed when implementation began |
| Not done, by instruction | E03 Part 2; any other E package; any named species, attribute amount, resistance rating, movement rate, sense table, regeneration or healing rate; ceilings above 100; the aging review; printable templates (Phase 4); software; Codex |
| Records | CF-168, CH-0051, DL-0063, CM-0039, CAN-058 |

E01-M1 (profile core, D01 to D07, D09 to D18) and E01-M2 (innate abilities, D08) were implemented together, as the owner's directive requires ("all eighteen decisions"). E01-M2 needed E03-M1 only, which is accepted.

## 2. What was delivered

| File | Change |
|---|---|
| [Species and Physiology](../../../Rules%20and%20Mechanics/Species%20and%20Physiology.md) | New. Sections 1 to 16 the rules; 17 arithmetic checks; 18 blank profile; 19 three illustrations; 20 scenario tests; open items |
| [Optional Rules](../../../Rules%20and%20Mechanics/Optional%20Rules.md#module-configuration-table) | Row E01-SPEC added (Elective, Off, all six presets); row E01-E10 retained for the rest |
| [Abilities and Talents](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md) | Section 10.4 sequencing note replaced by the link; open item 7 discharged |
| [Character Creation](../../../Rules%20and%20Mechanics/Character%20Creation.md) | F11 sentence corrected; species stage row and dependency note; other lifespans note under F07A 2.4; F13 revision date; F07B "Human characters only" wording |
| [Attributes](../../../Rules%20and%20Mechanics/Attributes.md), [Time and Actions](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md), [Combat](../../../Rules%20and%20Mechanics/Combat.md), [Injuries and Recovery](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md), [Survival](../../../Rules%20and%20Mechanics/Survival.md), [Inventory Rules](../../../Rules%20and%20Mechanics/Inventory%20Rules.md), [Disease](../../../Rules%20and%20Mechanics/Disease.md), [Psychology](../../../Rules%20and%20Mechanics/Psychology.md), [Game Foundations](../../../Rules%20and%20Mechanics/Game%20Foundations.md) | One pointer or operative sentence each. No existing rule text or number changed |
| [Character Creation Worksheet](../../../Characters/Character%20Creation%20Worksheet.md) | One optional row (species change, sums to 0) and block 2A. No sheet page added |
| [Mechanical Index](../../../Development/MECHANICAL-INDEX.md), [Rules README](../../../Rules%20and%20Mechanics/README.md), Species and Cultures README, SPECIES template, TEMPLATE-INVENTORY | MI-037 added; pointers; F12 corrected; lore-only status kept (CF-017) |
| [Archive entry](../../../Archive/Superseded%20Material/E01%20Cross-Reference%20Corrections.md) | 12 replaced passages archived verbatim with SHA-256 before any other check |
| Registers | Decision CF-168, Change CH-0051, Log DL-0063, Master CM-0039, Canon CAN-058, Development Register, Roadmap, E01-E18 plan, E01 package status |

## 3. Decision map

| Decision | Where implemented |
|---|---|
| D01 scope; FEX-02, 03, 04, 17 | Rule file section 1 |
| D02 elective module | Section 2; Optional Rules row E01-SPEC |
| D03 three terms; word conflicts F09 | Section 3 |
| D04 differences-only profile | Section 4 |
| D05 zero-sum change; D06 tighter limits | Section 5 (order of steps, rejection, rearrangement; no ceilings above 100) |
| D07 no skills, competencies or languages | Section 6; Character Creation F07B wording |
| D08 innate abilities, with clarification | Section 7: E03 ability records, E01 says which, E03 says how, no separate subsystem; whole-package review, no price |
| D09 needs, with clarification | Section 8: normal, modified, not applicable; game-defined alternatives; no biological requirement on nonbiological beings; no-advantage test (IJ-01) |
| D10 protection, with clarification | Section 9: one rule, cap 3, vulnerability one step, immunity only by the exposure case or an approved module or profile, no stacking, no new numbers or duplicate system |
| D11 natural attacks, limbs | Section 10 |
| D12 size | Section 11 |
| D13 movement and senses, with clarification | Section 12: defaults, per-mode approved exceptions, no assumed equal rates, no engine, no extra action |
| D14 mixed ancestry | Section 13 |
| D15 other lifespans; D16 aging | Section 14; Character Creation F07A note |
| D17 recording at creation | Section 15; Character Creation stage 3 and dependency note; worksheet row and block 2A |
| D18 one rule file; F10 to F13 | The file itself; F11, F12, F13 corrected; F10 recorded below |

## 4. Baseline findings

| ID | Disposition |
|---|---|
| F01 | Closed by section 5.1 (zero-sum, order, limits checked twice) |
| F02 | Stated in section 5.1 (method note) |
| F03 | Section 5.2 (no ceiling above 100; assigned to E10) |
| F04 | Section 9.1 (no separate step reduction) |
| F05 | Section 8.3 (alternative rest counts as sleep; no-advantage test) |
| F06 | Section 14.1 (profile maps its own ages) |
| F07 | Section 15 and worksheet row and block 2A |
| F08 | Section 12.1 (journey rate stated by the profile or unchanged) |
| F09 | Section 3 (words kept apart) |
| F10 | **Recorded, not edited.** The register's U04-02 and the rule file's U04-06 are the same approval under two numberings; Character Creation line 161 and the Phase 1 Owner Approval Register both stand unchanged, and the rule file cites U04-06 as that file numbers it |
| F11, F12, F13 | Corrected (archive entries) |

## 5. Acceptance criteria (fourteen)

| AC | Result | Evidence |
|---|---|---|
| 1 Module off changes nothing | Pass (desk) | Section 2; no existing number or rule text replaced except the archived entries; scenario test 1 |
| 2 Every profile line names an existing rule; innate abilities are E03 records | Pass | Section 4.2 table; section 7 |
| 3 No named species, lore or uncalibrated value | Pass | Check N1; sample figures only in section 17, labelled arithmetic |
| 4 Three methods end at 350 inside the limits with a sample change and age trade; breach rejected | Pass | Section 17; checks A1 to A7 |
| 5 Total protection never exceeds 3; one resistance procedure; immunity only as approved | Pass | Section 9; scenario 3 |
| 6 No extra action from limbs, modes or traits; per-mode rates; no movement engine | Pass | Sections 10 and 12 |
| 7 "Not applicable" and modified needs work without faster recovery | Pass | Section 8.3 with the worked comparison (cases A to E, CF-169); illustration B |
| 8 Mixed ancestry never combines profiles | Pass | Section 13 |
| 9 Age bands and aging review unchanged | Pass | Section 14; Character Creation edits are additions only |
| 10 No ancestry-based social or behavioral penalty | Pass | Section 3 |
| 11 Three neutral sample profiles, paper only | Pass (desk) | Sections 18 and 19. Not tested by a human |
| 12 Archived, links, registers match | Pass | Section 6 below |
| 13 Record fields meet the sheet architecture 2B; none compulsory when off | Pass | Section 15.2 |
| 14 Verification stages recorded separately | Pass | This record, section 8 |

## 6. Targeted checks run

Scripted, by the implementing agent, on the working tree before the commit (results repeated after the fresh-clone read-back in section 9): 49 checks, **all pass**: all eighteen decisions and four clarifications cited; the arithmetic of section 17 recomputed independently; the random-pair minimum over all 39 first scores; seventeen required rule sentences present; no named species; twelve archive entries each verbatim at `9edf2c0` with matching SHA-256. A link and anchor check of every changed file found no new broken link (three existing anchors in Optional Rules and Survival were already broken before this work and are untouched). Of 20 changed or removed lines in 18 existing files, 9 are archived replacements, 7 are lines extended at the end with the original text intact, and 4 are lines with a sentence inserted or a passage replaced inside them (two of them archived passages); no approved formula, number or classification was altered.

Compatibility was checked against the targeted rules only, as the directive requires: Attributes and Character Creation (the 345 plus 5 plus species change plus age trade order), Time and Actions (walking allowance, no extra action), Combat (armor cap, harm profiles, conditions), Injuries and Recovery and Psychology (sleep and quiet-hour amounts), Survival (needs), Inventory Rules (carrying), Disease (susceptibility), Abilities and Talents (record format, resistance, stacking, balance review). **No genuine conflict with an accepted rule was found.** The broad fifteen-topic check was performed once for E03 Part 1 and was not repeated.

## 7. Implementation judgments (for Atlas and the owner)

| ID | Judgment | Why |
|---|---|---|
| IJ-01 | The "no-advantage test", **accepted in principle and clarified by the owner (CF-169)**: an equivalent eight-hour recovery period uses the existing adequate-sleep amounts and never also the hourly amounts for the same hours; eligible quiet hours stay available; the 40-versus-20 difference is stated as existing and unchanged; approved regeneration, shortened rest and accelerated recovery stay possible as E03 abilities. IJ-02 to IJ-08 accepted | Adds no number, track or bookkeeping. See section 10 |
| IJ-02 | The species choice is a **dependency of stage 04**, adding no stage number to the fourteen-stage F07.1 | The outline's stage 3 is a different numbering; no renumbering of an accepted sequence |
| IJ-03 | Module id **E01-SPEC**; row E01-E10 kept for the other packages | Mirrors the E03-ABIL precedent |
| IJ-04 | An innate ability's Category label is **Species**; the profile line is headed "Innate abilities"; "innate trait" (D03) is kept as the approved term for the same thing | Avoids the F07A "trait" meaning (finding F09) |
| IJ-05 | The Character Creation F07B words "Human characters only" now say humans are the reference and a species grants no language (D07) | The wording U21 left for E01; no mechanic changed |
| IJ-06 | Section 17's sample change (STR +5, PRE −5) and illustration B's armor 1 are arithmetic or the existing bear rating, not species values | Acceptance criteria 4 and 11 need worked cases |
| IJ-07 | F10 recorded, not edited | The register and rule numberings are both correct for their files |
| IJ-08 | The aging review remains Proposed and unextended | D16 |

## 8. Not verified

Independent verification by Atlas; the owner's acceptance; calibration of any value a game will write; human playtesting; paper-play usability of the profile and worksheet block; the whole-package balance review of any actual species (none exists). Calibration and playtesting remain mandatory before final mechanical acceptance.

## 9. Read-back

Implementation commit `a2d01b0564394b03d049db876d93a35b220a0b6f` (on `3e7cf3b`, which added only a Phase 4 research note). A fresh clone of `main` at that commit was read back: the rule file, the archive entry and this record are byte-identical to the working tree, and the 49 scripted checks pass on the clone (all eighteen decisions and four clarifications cited, arithmetic, archive hashes against `9edf2c0`). This read-back is self-verification, not independent verification.

## 10. Targeted correction after Atlas's review at `8e8153d` (CF-169, owner message 2026-12-24 23:05Z)

Atlas's independent review passed the framework subject to one correction; IJ-02 to IJ-08 are accepted and IJ-01 is accepted in principle. Corrected, with no new number, track, currency or record:

| Item | Change |
|---|---|
| [Species and Physiology section 8.3](../../../Rules%20and%20Mechanics/Species%20and%20Physiology.md#83-no-unintended-recovery-advantage-finding-f05-ij-01-as-clarified-by-the-owner) | Rewritten: the existing 40-versus-20 difference is stated once and left unchanged; an equivalent recovery period uses the adequate-sleep amounts and never accumulates hourly recovery for the same hours; quiet-hour recovery stays available; no biological sleep requirement on nonbiological beings; approved regeneration, shortened rest and accelerated recovery stay possible only as owner-approved E03 abilities; one worked comparison (cases A to E) |
| Section 8.2 rest row, scenario test 6, open item 3 | Aligned |
| [Psychology](../../../Rules%20and%20Mechanics/Psychology.md) and [Injuries and Recovery](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md) | The three E01 pointers (Psychology recovery, Injuries sleep note, Injuries stamina paragraph) aligned to the same wording |

Checks (implementing agent): the worked comparison recomputed by script (A 40 and 50; B 20 and 50; C equals A; D equals B; E would remove 60 and is rejected); the scripted checks extended to 55 (the changed 8.3 phrases, the worked comparison, and every earlier check) and all pass; link and anchor check of the changed files (one wrong link in this record was found and fixed). Correction commit `81e89ce2bd94c66b64d6e7de68cfe44a693ef03f`; a fresh clone of `main` at that commit was read back: the three changed rule files are byte-identical to the working tree and the 55 checks pass on the clone. Self-verification only, not independent verification.

## 11. Acceptance (CF-170)

Atlas independently verified E01 (pass; one targeted correction applied under CF-169). The owner formally accepted E01, including both internal milestones, at commit `5d0b182` on 2026-12-24 (23:10Z). No rule text changed after acceptance; this entry and the registers (CF-170, CH-0053, DL-0065, CM-0041) are the only changes.
