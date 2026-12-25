# U01 to U17 Substantive Verification Evidence

**Closing Package 1, directive section 3.2 | Baseline: Cindrix `main` at `dae6ccf` (2026-12-25) | Status: implementation-side desk evidence, read-only; not independently verified; no owner acceptance implied**

This file records targeted substantive evidence for the seventeen historical Phase 1 packages U01 to U17 against their approved requirements. It was produced from a fresh clone of `Stormchyld2/Cindrix-ttrpg-foundation` at `dae6ccf`. Nothing in the repository was changed. It does not use the words "independently verified": Atlas performs that step. U18 to U21 acceptance is untouched; no integration defect against them was found by these checks.

## 1. Scope, sources and what could not be checked

**Requirements checked against.** (a) The approved decision lists in the [Phase 1 Owner Approval Register](../../Development/Phase%201%20Owner%20Approval%20Register.md) (U01 to U17: 330 decision identifiers); (b) the source spans and owning-document map in [Phase 1 Source Recovery](../../Development/Phase%201%20Source%20Recovery.md); (c) the owning rules files; (d) the Blackbox-derived baseline held in this repository's own git history (`7e0d4a4`, the 2026-12-16 byte copy of the Rules and Mechanics directory) and in `Archive/`.

**Source parity: what is and is not claimed.**

| Source | Available here? | Consequence |
|---|---|---|
| Owner-supplied design transcript (`Pasted text(20261220-175251).txt`, U01 to U15 lines 864 to 9085; U16 lines 9124 to 9755) | **No.** It is not in the repository or the project files. `Archive/Original Source Material/` is empty by its own README. | **No source parity is claimed against the transcript.** The recovery tables in Phase 1 Source Recovery (4,071 nonblank lines accounted; U16 339 of 339) are the implementing agent's own statements; they were not recomputed and cannot be. |
| Blackbox-Protocol-Tabletop `83ab535` and Blackbox-Protocol `c7802a9` | **No** (outside the authorized repositories). | Parity against these is claimed only through copies preserved in this repository: the 2026-12-16 baseline `7e0d4a4` (git history) and the unaltered archive copies under `Archive/Blackbox Reference/`. |
| Cindrix git history | Yes | Used for the baseline-retention measure in section 3. |

A missing source is **missing evidence**, not missing implementation. Where this file says "no gap found" it means no gap against the evidence that exists.

**Method (all checks scripted from the clone; counts reproducible).**

1. **Decision traceability.** Every approved decision identifier of the register (U01-01 to U17-33) is searched for in the owning rules, Game Master and Characters files.
2. **Constant and procedure presence.** 109 targeted checks of approved constants and named procedures in the owning files (section 2).
3. **Baseline retention.** Every nonblank baseline line of at least 40 characters in the owning files at `7e0d4a4` (19,646 lines) is searched, after whitespace normalisation, verbatim in the active tree and then in `Archive/`. This tests that inherited approved text was kept or archived intact, not that it was correct.
4. **Integration.** File and anchor link integrity of the active tree; inbound references from Game Master, Characters, Templates and the Mechanical Index to each owning file.
5. **Approved decisions preserved.** Spot reading of the 33 U17 and the U16 decisions in their owning text, and the IS-006 relocations (section 6).

## 2. Result by package

Legend for "Decisions cited": identifiers found in an owning rules, Game Master or Characters file / identifiers in the register. "Constants" is the number of targeted presence checks that passed. "Baseline" is lines found verbatim in active / archived / not found, out of the lines tested.

| Package | Owning files | Decisions cited | Constants | Baseline (active / archived / not found of tested) | Evidence reading |
|---|---|---|---|---|---|
| U01 Game identity | Game Foundations | **0 / 20** by identifier (see F-1) | 9 / 9 | 306 / 47 / 13 of 366 | Content present; identifier concordance missing |
| U02 Attributes | Attributes | 10 / 10 | 9 / 9 | 32 / 2 / 0 of 34 | No gap found |
| U03 Dice and resolution | Resolution | 12 / 12 | 7 / 7 | 74 / 7 / 1 of 82 | No gap found |
| U04 Character creation | Character Creation | 13 / 13 (but see F-2) | 6 / 6 after manual check | 310 / 807 / 9 of 1,126 | Content present; identifier collision with the register |
| U05 Skills, competencies, occupations | Skills, Competencies, Occupations | 20 / 20 | 3 / 3 | 587 / 9,237 / 2 of 9,826 | Content preserved, mostly by relocation; one stale count statement (F-3) |
| U06 Advancement and training | Advancement and Training | 15 / 15 | 5 / 5 | 556 / 1,590 / 0 of 2,146 | No gap found |
| U07 Time and actions | Time and Actions | 16 / 16 | 5 / 5 | 48 / 25 / 0 of 73 | No gap found; Proposed actions correctly held back (section 5) |
| U08 Combat | Combat | 18 / 18 | 6 / 6 | 217 / 5 / 4 of 226 | No gap found |
| U09 Injury, recovery, disease | Injuries and Recovery, Disease | 19 / 19 | 7 / 7 | 164 / 4 / 14 of 182 | No gap found |
| U10 Psychology | Psychology | 19 / 19 | 5 / 5 | 86 / 3 / 5 of 94 | No gap found |
| U11 Investigation and social | Investigation, Social Interaction | 22 / 22 | 8 / 8 | 134 / 6 / 27 of 167 | Content present; superseded Proposed text not archived (F-5) |
| U12 Inventory and equipment | Inventory Rules | 23 / 23 | 5 / 5 | 343 / 319 / 4 of 666 | No gap found |
| U13 Economics and trade | Economics and Trade | 25 / 25 | 5 / 5 | 445 / 466 / 7 of 918 | No gap found |
| U14 Travel and exploration | Travel and Environment | 25 / 25 | 5 / 5 | 212 / 6 / 5 of 223 | No gap found |
| U15 Survival and hazards | Survival | 26 / 26 | 6 / 6 | 131 / 199 / 3 of 333 | No gap found |
| U16 Crafting | Crafting | 26 / 26 | 10 / 10 | 1,098 / 1,043 / 0 of 2,141 | No gap found |
| U17 Construction, agriculture, property | Construction, Agriculture, Property and Facilities | 33 / 33 | 8 / 8 after manual check | 773 / 269 / 1 of 1,043 | No gap found |
| **Total** | 23 files | 330 identifiers; 310 cited by identifier | 109 / 109 | 5,516 / 14,035 / 95 of 19,646 | |

**Reading the baseline column.** 99.5 percent of the inherited baseline lines tested are present verbatim, 28.1 percent in the active rules and 71.4 percent in the archive. The 71 percent archived share is the IS-006 and IS-007 relocation of game-specific catalogue and superseded text, which is itself covered by owner decision CF-031 and the closed IS-006. The 95 lines not found verbatim were each examined by a second, looser search (head and mid-fragment): 71 were found in edited form elsewhere. The remaining 24 were read individually. Sixteen are U11 Investigation procedure lines whose Proposed wording was replaced by the owner-approved security-grade procedure (section 4, F-5). The other eight are a table row, a sentence on the minor NPC rule, two lines of the lingering-injury recovery wording (the rule survives with different wording: a target of 3 progress), a pointer to an example table, a status sentence, a pointer to relocated inventory catalogues, and a scale-7 historical sentence. None is an approved rule that has disappeared. Two constants-check misses (U04 sequence wording, U17 scale count) were regex misses; the content exists (Character Creation section 1, Construction U17-01 ten-row scale table).

**Constants checked (summary).** Examples that passed: D100/D20 and Theater of the Mind (U01, U03, U08); Standard Array 65/60/55/50/45/40/30 with totals 345 and 350 and natural ceiling 100 (U02); 30 named skills in ten categories (Skills section 2: 2+3+2+5+5+1+4+3+1+4 = 30) (U05); six-second rounds and initiative (U07); three deterioration boxes by default and the twelve disease profiles (U09, Disease Profiles); standing -10 to +10 (U11); water thresholds 2/3/5 and food 4/7/21, five stamina per unmet category, 2,000 kcal (U15); the seventeen crafting disciplines, routine/important/major projects and M = T - r (U16); the ten-row construction scale table (maximum hours 2 to 20,000, crew 1 to 20) with the mandatory supervising lead at scales 9 and 10, and the 20,000-hour subproject division (U17).

## 3. Complete approved content

**Decisions.** 310 of 330 register identifiers are cited by identifier in the owning text. The other 20 are all U01, whose owning file is organised by recovered sections 1 to 6 and F01.01 to F01.10. A topic-keyword check found all twenty U01 topics present in Game Foundations (hits 1 to 43 each). The absence is an identifier concordance gap, not missing content (F-1).

**Catalogues.** The Foundation preserves the approved counts, but several are held in the archive by owner decision, with active interfaces:

| Approved quantity | Where it is now | Evidence |
|---|---|---|
| 30 skills (U05-01) | Active: Skills section 2 and the skill table | 30 rows counted |
| 550 competency records (U05-06) | 350 Core records G-001 to G-200 and P-001 to P-150 active in Competencies; 200 Signal Lost and Dead Zone additions (SL-G 35, SL-P 15, DZ-G 120, DZ-P 30) archived in `Archive/Blackbox Reference/Configuration/Catalogues/Competencies - Era Competency Records.md` | Archive file holds 550 rows: 200 G, 150 P, 120 DZ-G, 35 SL-G, 30 DZ-P, 15 SL-P. Original run text and SHA-256 recorded in `Profile Rows - Competencies.md` |
| 352 occupations (U05-10) | Active: families and ID-range tables; archive: `Occupation Catalogue/Occupations Catalogue Data.md` | Archive holds all 352 identifiers O-001 to O-352; active holds 29 identifier mentions plus the range tables |
| 17 crafting disciplines, 85 materials, 50 proposed recipes (U16) | Crafting (active); era recipe and competency records archived | Disciplines present; the 85 and 50 counts are cited in the text and rest on the implementing record only |
| 139 equipment identifiers (IS-002) | Inventory Rules rows | 139 of 139 cited identifiers have a row |

**Missing implementation versus missing evidence.** Nothing in U01 to U17 was found to be unimplemented. The items that cannot be confirmed are all missing evidence: the transcript spans (parity), the 85-material and 50-recipe counts (sources not held here), and the original U04 decision numbering (F-2).

## 4. Findings (documentary; none changes an approved mechanic)

Each finding is a discrepancy between a record and the rules it describes. Each is reported for Atlas and Jason. None is a reason to rewrite a completed package, in keeping with directive section 3.2.

| ID | Package | Finding | Type | Evidence | Suggested treatment |
|---|---|---|---|---|---|
| F-1 | U01 | The register lists U01-01 to U01-20; the owning file cites none of them by identifier, so a reader cannot map decision to text. All 20 topics are present. | Missing evidence (traceability) | Section 3; Game Foundations is organised by sections 1 to 6 and F01 | One concordance table in the Approval Register or the Foundation Integration Guide, mapping each U01 decision to the section that holds it. No rule text changes |
| F-2 | U04 | **Identifier collision.** The register's U04-01 to U04-13 (a "summary reconstruction", so recorded by the register itself) and the U04 table in Character Creation use the same identifiers for different decisions. Example: register U04-02 is "optional species and culture"; Character Creation U04-02 is the pathway decision and U04-06 is species. Eleven of 13 identifiers differ in meaning. | Evidence gap, a stated limitation of the record | Keyword context check of all 13 identifiers; only U04-01 and U04-10 coincide | Treat the Character Creation table as the recovered original (it follows the source span); add a note to the register stating the offset, or a two-column concordance. Do not renumber either |
| F-3 | U05 | Competencies still states "All 550 named game records ... are listed" and a table total of 355/195/550, while the active roster lists the 350 Core records; 200 era additions were relocated to the archive under CF-031. The 550 records exist; the active sentence is stale. | Documentary discrepancy | Competencies line 71 and the total row; archive roster counts above | Reword the one sentence and total row to say 350 active records plus 200 in the Blackbox reference configuration. No record changes |
| F-4 | U01 to U17 | The Development Register lists every U01 to U17 package as "Verification: **not verified**" and states that source parity, GM and reference synchronization and playtest are not certified. This file does not change that: it supplies evidence for Atlas. | Status | Development Register rows W-U01 to W-U17 | Update only after Atlas verifies and Jason accepts |
| F-5 | U11 | The original Proposed text of the barrier, intrusion and operation procedures (Investigation baseline, six-step barrier procedure and five-step operation procedure) was replaced by the owner-approved security-grade and operation procedures (U11-04, U11-06). The superseded wording is recoverable from `7e0d4a4` but is **not** in `Archive/Superseded Material/`, contrary to the preservation practice (AGENTS.md section 2). The current rules are approved and complete. | Traceability gap | 16 of the 24 unexplained baseline lines are these passages | Archive the superseded passages intact with provenance, as for IS-007. No active text changes |
| F-6 | U15 / U13 | Two baseline sentences, on household wages and on horses as the only supported mounts, were not found verbatim. The first is retained in edited form in Survival (search hit on its wording); the second was removed under CF-024 and is preserved in `Archive/Blackbox Reference/Configuration/Mount Restriction.md`. | Explained | Looser search; IS-008 | None |

**Integration defect against U18 to U21.** None found.

## 5. Approved and Proposed separation

Checks of the owning files and of Time and Actions show the following.

- Proposed actions (Delay, Ready, Aim, dedicated Hide, special surprise, hunker-down benefit) are labelled Proposed in Time and Actions lines 132 to 140, 214 and section 4.3. Section 4.3 states that standard combat does not depend on it. Abilities and Talents line 174 states that no ability may depend on them. No E-series module file used them as an action (search of 17 module files, zero hits). This supports IS-020 and directive Decision F.
- U16 and U17 owner approval explicitly does not ratify Proposed rates, quantitative capacities or the F22 provisional processes (Phase 1 Owner Approval Register, U17 Limits). The owning files keep those labels (Proposed counts: Construction 32, Crafting 18, Property and Facilities 15).
- Each owning file mixes Approved and Proposed text at section level, as AGENTS.md section 2 permits. No file was found that presents a Proposed value as Approved by a spot read of the U17 and U16 statuses.

## 6. Guidance, reference and template synchronization

- **Links.** The active tree (every `.md` outside `Archive/`) contains 4,285 relative links. **0** point to a missing file. 14 anchors did not resolve by heading text; 12 resolve to explicit `<a id>` anchors (`b05-reverse`, `minimum-session-record`, `gm-03-recovery`) and 2 are in an IS-006 evidence file, outside the rules. After counting explicit anchors, 2 unresolved anchors remain, both in `Validation/Release Acceptance/IS-006 Evidence/Property and Facilities.md` (a self-link to a heading that file does not contain). They affect no rule.
- **Inbound references.** Each of the 23 owning files is linked from the Mechanical Index and from at least four other rules or development files. Game Master files link to 20 of the 23 directly. Skills, Competencies and Occupations have no direct Game Master link; GM material uses their terms (competency 19 mentions, skill 73) without linking. This is a navigation note, not a gap.
- **GM and player guidance.** The GM reference sections (GM-01 onward) live inside the owning files and in Game Master Rules. Spot checks that the same values appear on both sides: survival thresholds 4/7/21 and five stamina per unmet category (Survival and Game Master Rules, GM-09); R03 difficulty ladder (Resolution and eleven Game Master mentions); standing -10 to +10 (Social Interaction; 74 Game Master mentions); construction scale (Construction; 33 Game Master mentions). No contradicting value was found in these spot checks. This is not an exhaustive cross-file value audit.
- **Characters and templates.** The Character Creation Worksheet and Character Sheets reproduce Standard Array, 345 and 350 totals, the 15 floor, the 80 ceiling and the 85 starting ceiling. They pre-date the E-series and the Universal Character Sheet Architecture defers printable templates to Phase 4, so they are a Phase 4 synchronization input, not a U-series defect.
- **Phase 4 templates.** `Templates/` holds 52 files: 50 template files plus `README.md` and `TEMPLATE-INVENTORY.md`. The reported 50 matches the file count; entry-by-entry reconciliation is separate work (directive section 3.6).

## 7. Preserved approvals

- U17 (33 decisions) has a one-to-one map from decision identifier to an owning-file section in the Approval Register, and all 33 anchors resolve. U16 (26 decisions) is mapped by identifier only (table in the register; each of U16-01 to U16-26 is cited in Crafting or the Inventory Rules quality section).
- The binding cross-package corrections (Theater of the Mind; no grids) hold: a search of Rules and Mechanics and Game Master for hex, square grid, battle map and miniature found no mandatory use; every occurrence is a prohibition or states grid and hex are notation only.
- The U05 and U06 flagged item "complexity 6/5 training-hour inversion remains flagged, not silently corrected" is still flagged in Advancement and Training ("Preserve the C6/C5 inversion for owner review", line 252). It has not been silently changed.
- Newer owner decisions (U16-09, CF-024, CF-031) supersede older text only where the register records them; superseded text is marked.

## 8. Limits

Desk evidence from one implementation-side pass. It does not establish playtesting, calibration, paper-play usability, source parity against the missing transcript, or any status above "implemented". Statements about a package being "present" mean text is present and consistent with the register; they are not a judgment that the mechanics are balanced.
