# Closing Package 2 Targeted Completion Report

**Status: implemented; self-verified digitally only. Awaiting Atlas's independent verification and Jay's explicit acceptance.** Not merged to main (main remains `7cab6b3`). Closing Package 3 has not begun. No physical print test, human onboarding test, playtest, calibration or independent verification has been performed or is claimed.

Baseline reviewed by the owner decision: `3ce40eb`. Decision recorded as CF-307, CH-0088, DL-0100, CM-0076.

## 1. Commit references
Commit refs are listed in the read-back record: [Targeted Completion Read-Back](Targeted%20Completion%20Read-Back.md).

## 2. Implementation evidence per owner decision
See [Owner Decisions Implementation](Owner%20Decisions%20Implementation.md) (O-1 to O-3, C-1 to C-5, G-1, D-1 to D-3, signed margin M = T - r) and [Aid Synchronization Record](Aid%20Synchronization%20Record.md). Archive entries W2-1 to W2-15 with SHA-256 are in `Archive/Superseded Material/Closing Package 2 Corrections.md`. Sheet decisions (9 pt provisional minimum, five portrait core pages, landscape modules, all 30 skills printed by default, Guide retained, masters preserved) are in `Templates/PHASE-4-PRODUCTION-STANDARD.md` section 8 and [Character Sheet Print Verification](Character%20Sheet%20Print%20Verification.md) section 7. Pregenerated characters and introductory adventures: approved scope disposition in `Player Resources/Player Guides/Pregenerated Characters and Introductory Scenario Dependencies.md`, with construction guidance added to `Introductory Scenario and Ready Character Guidance.md`.

## 3. Character Creation Worksheet
Location: `Characters/Character Sheets/Printable Forms/Creation Worksheet/` (HTML masters, `worksheet.css`, `build.py`, README, `pdf/`). Three US Letter pages (stages 01-04, 05-09, 10-14), a combined 3-page PDF and a separate 1-page instructions PDF. Digital verification: every page 612 x 792 pt, minimum font 9 pt, 0 clipped cells, no invented values. Stage-by-stage coverage: [Character Creation Worksheet Verification](Character%20Creation%20Worksheet%20Verification.md). Physical print and usability testing not performed.

## 4. C-5 comparison
[C-5 NPC Group Defense Comparison](C-5%20NPC%20Group%20Defense%20Comparison.md): all five clauses of "Defending against NPC groups" are equivalent to F12C and Block 4; no new mechanic. Classification Mixed (basis R). Optional question for the owner: whether F12C section 1 "GM's call, not a roll" at half-down overlaps the E10.5 group morale check.

## 5. Classification counts (Rule-Level Index, 1,985 rows)
Approved 1,618; Mixed 294; Provisional 35; Proposed 37; Superseded 1; Unresolved 0. Basis E 78, K 1,440, KM 260, R 207. Change from `3ce40eb`: one row Approved to Mixed (F10A). The 174 formerly Unresolved rows retain their dispositions.

## 6. Reference and template verification
Link and anchor check: 195 files, 2,557 links, 0 bad. Audience check: no GM-only passage in Player or Shared aids. Details and limits: [Aid Synchronization Record](Aid%20Synchronization%20Record.md).

## 7. Regression and archive preservation
Superseded text archived intact with SHA-256; no inherited source deleted; toolkit (62 sheets) and character sheet PDFs unchanged and not re-rendered.

## 8. Remaining genuine blockers
None for the gate.

## 9. Outstanding obligations
Atlas's independent verification; Jay's acceptance; physical print and readability testing (including the 9 pt provisional minimum); human onboarding tests; playtest; mechanical calibration; D-2 source recovery for F20D; the optional F12C/E10.5 question; utility need table cells and the harm-type library remain Provisional/Proposed unless separately approved; line-by-line in-context verification of the Rules Reference is not complete (each coverage file lists unread items); Decision Register entries for OD-30 and OD-31 are still absent.

## 10. Targeted balance correction — CF-308 (BAL-01 to BAL-08)

**Authority and scope:** owner-approved all eight balance decisions; baseline `826ca2edd4b5616decd6339c0eeb9664f51cd94e` on `claude/project-thread-x9cvol`; main `7cab6b38fa000829f6a6520d9a9868b8204e093d` at start. This is an explicitly authorized correction, not wider expansion, final freeze, independent verification or acceptance. CH-0089, DL-0101, CM-0077.

| Decision | Implementation and desk evidence |
|---|---|
| BAL-01 | Animal Husbandry INT → PER; technical husbandry can use INT under the existing task-alternative procedure. Riding F19A and B1 reference synchronized. |
| BAL-02 | Leadership PRE → WIL; inspirational leadership can use PRE. Command limit (PRE), morale (WIL), force action allowance and NPC fixed ratings are unchanged. |
| BAL-03 | Forensics INT → PER; analytical reconstruction can use INT. Investigation still distinguishes Search, Research, Forensics and direct PER cues; no procedure or evidence rule changed. |
| BAL-04 | F09 sets all seven illustrative alternatives, selection based on task before the roll, exact existing adjustment, disallows rating shopping/double counting, and preserves subsystem-specific checks and prerequisite eligibility. Worked examples: Leadership 55 + (26 − 30) + 10 − 10 = 51; Forensics 45 + (34 − 25) = 54. No new roll. |
| BAL-05 | Final possible target clamp 1–99 confirmed: totals 104→99, −3→1; routine and impossible tasks no roll. R03 unchanged except pointer. |
| BAL-06 | Highest relevant competency once, I–V 0/5/10/15/20; no change to underlying skill, costs, complexity, prerequisites, CDR, access or assessment. |
| BAL-07 | CCDD-20 separates capability, reliability and specific owning-rule performance. III/IV relevant together yield +15 once, not +25. F21 remains Exceptional eligible III–V at thresholds 6/11/16; no generalized degree/damage/progress upgrade. |
| BAL-08 | Attributes, health, stamina, initiative, recovery, capacity, and other existing derived formulas untouched; no change to the seven permanent attributes or their creation budget. |

**Dependency check:** read the 369 active text files in Rules and Mechanics, Characters, Player Resources, Game Master, Templates and the relevant Development registers/AGENTS. Checked all 30 F09 skills against A-04, the F10 table, master sheet and both HTML print forms. All 350 active competency roster rows retained exactly except 47 label changes (Animal Husbandry 5, Forensics 9, Leadership 33); three transitional profile-slot rows kept their slot IDs. The 200 historical Blackbox configuration competencies and original game-specific records remain unchanged. Default distribution (STR/CON/DEX/INT/PER/WIL/PRE): 1/2/6/12/5/0/4 → 1/2/6/10/7/1/3. This removes the zero-default WIL issue and reduces INT concentration; it is not proof of equal value across attributes. Creation worksheets, occupational allocations, NPC records, UPT, general skill progression, and subsystem-specific direct attribute checks were examined for dependencies; the relevant generic references/rules need no recalculation of their own. Existing learned allocations are retained; F09 requires recalculation from current permanent default and existing caps.

**Desk result:** 51 of 51 targeted checks pass, covering exact default changes, preserved 30 names, all active roster rows and recorded IDs/fields, all 30 labels in each affected form and reference, no stale default labels in the scanned active text, seven alternative examples, arithmetic, unchanged clamp, unchanged derived rules, crafting and riding integration. The standalone and combined PDFs were revised using their original vector text streams and embedded fonts because the local Chromium executable was absent; both PDF page 1 labels correspond to the updated HTML. PDF 1 and 5 expected pages, US Letter, same page dimensions; raster comparison shows no changes outside the three label cells, with pages 2–5 pixel-identical. Affected page visually inspected. No physical print test performed. Original superseded passages and PDF source blobs are recorded in [the BAL archive](../../../Archive/Superseded%20Material/BAL-01%20to%20BAL-08%20Corrections.md).

**Outstanding:** targeted independent verification and owner acceptance of this correction with Closing Package 2; physical readability, human playtesting, calibration (including relative attribute value and specialization vs. breadth), and all other unfulfilled release requirements. No broader new decision, merge to main, Phase 4 acceptance, Closing Package 3 or release authorized.
