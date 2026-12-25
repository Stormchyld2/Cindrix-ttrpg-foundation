# Closing Package 1 Final Remediation Report

> **Superseded in part by CF-304 (2026-12-25).** This is the record of the earlier stage and is kept as written. The F22F classification, the rule-level classification counts and the rule identifiers it describes were corrected by the [Final Targeted Corrections Report](Closing%20Package%201%20Final%20Targeted%20Corrections%20Report.md).

**Self-verification only.** Nothing here is independently verified by Atlas, no issue or finding is closed, no approval label was promoted, and Foundation v1.0 is not certified. Baseline reviewed by the owner: `fa08e50`. Content commit: `13cf9ae` (CF-297 to CF-303, CH-0083, DL-0095, CM-0071). Stops at the Closing Package 1 independent verification and acceptance gate. Phase 4, human playtesting, calibration, paper-play usability, physical GM screen validation and certification have not begun.

## 1. The five owner decisions and implementation evidence

| Decision | Record | Implemented as |
|---|---|---|
| C-1 (Option A with safeguards) | CF-297 | F22D section 6 Provisional (DR-06 to DR-09); F22G Provisional (DR-11, DR-12, DR-13, RF-62, RF-64); F22H forms, units and packages Approved (DR-14), prices Proposed; no blanket promotion; Game Foundations status table synchronized |
| C-2 (modified Option A) | CF-298 | Six provisions classified individually, none blanket-demoted (see section 4); no irreconcilable authority conflict found |
| D-1 (Option A with clarification) | CF-299 | Five-part classification in Catalogue Interfaces and the Canon Register; counts rerun (section 5); weapons and armor and crafting recipe templates stay structural, no longer blocked |
| F-1 (Option A) | CF-301 | Glossary ruling (Game Foundations, TM-009) and a legend in the 22 files that carry (P) |
| E-1 (Option A) | CF-300 | RD-001 and RD-002 reserved, unassigned (TM-010, IS-011 note); IS-011 prepared for closure, not closed |

## 2. Authorized documentary corrections

| Item | Disposition |
|---|---|
| 2.1 U01 concordance | Done: U01-01 to U01-20 mapped to FP-01 to FP-20 in the Phase 1 Owner Approval Register; FP table column heading "Proposed direction" clarified (CF-302) |
| 2.2 U04 collision | Done by qualified identifiers `U04-nn[AR]` and `U04-nn[CC]` with a topic concordance; nothing renumbered; Character Creation table header clarified |
| 2.3 Competency counts | Verified, then wording corrected in Competencies, Advancement and Training and Competency Assessment Approval: 550 historical = 350 active (G 200, P 150) + 200 retained in the Blackbox reference configuration; active ids identical to baseline G/P ids; no omission. The Advancement and Training table row at line 1001 (Total 355, 195, 550, 550) was left as a historical-totals table |
| 2.4 U11 archive | Done: [U11 Baseline Superseded Passages](../../../Archive/Superseded%20Material/U11%20Baseline%20Superseded%20Passages.md), three passages verbatim from `7e0d4a4`, SHA-256 recomputed from the commit and equal to the helper's |
| 2.5 IS-017 | Done: "human NPC" replaced by "character-built NPC (a person in the game's own terms)"; eligibility, tiers, behavior unchanged; IS-017 Remediated, pending verification |
| 2.6 Mechanical Index | Done: `MI-nnn[SI]` and `MI-nnn[ID]` namespaces with a 67-row concordance; no renumbering |
| 2.7 Audience | Done at rule level in the [Canon Rule-Level Index](../../../Development/CANON-RULE-LEVEL-INDEX.md); marker-bounded GM-only passages tagged GM, and Shared sections that contain them tagged Shared* with line ranges |
| 2.8 Rule identifiers | Done: 1,933 operative sections across 65 files, established identifiers reused, `CAN-nnn#anchor` otherwise, unique within each file |
| 2.9 Regression | The failing assertion tested the superseded checkpoint text ("CF-001 to CF-290", "Wave 5 milestone accepted (CF-290)"). It now tests the current checkpoint (CF-001 to CF-303, the scope-freeze row, absence of "awaiting Atlas's verification and acceptance"), preserving its purpose of keeping the register current. Rerun: 51 of 51 |
| 2.10 Development Register | Done: revision, next action and open-findings rows synchronized with the Issue Register; nothing claimed verified or closed |
| 2.11 Historical anchors | Documented as historical exceptions in the Validation README; the snapshot was not rewritten |

## 3. Changed files and commits

Commits on main: `7dbf4dc` (acceptance and scope freeze), `404506c` and `30147d4` (Closing Package 1), `fa08e50` (P-1), `13cf9ae` (this remediation: 46 files, see below), plus the commit carrying this report.

- Archive/Superseded Material/Closing Package 1 Final Remediation.md
- Archive/Superseded Material/README.md
- Archive/Superseded Material/U11 Baseline Superseded Passages.md
- Development/CANON-REGISTER.md
- Development/CANON-RULE-LEVEL-INDEX.md
- Development/CHANGE-REGISTER.md
- Development/DECISION-REGISTER.md
- Development/DEVELOPMENT-LOG.md
- Development/DEVELOPMENT-REGISTER.md
- Development/ISSUE-REGISTER.md
- Development/MASTER-REGISTER.md
- Development/MECHANICAL-INDEX.md
- Development/Phase 1 Owner Approval Register.md
- Development/TERMINOLOGY-REGISTER.md
- Game Master/Campaign Management.md
- Game Master/Disease Profiles.md
- Game Master/NPCs.md
- Game Master/Pressure Examples.md
- Rules and Mechanics/Advancement and Training.md
- Rules and Mechanics/Agriculture.md
- Rules and Mechanics/Catalogue Interfaces.md
- Rules and Mechanics/Character Creation.md
- Rules and Mechanics/Combat.md
- Rules and Mechanics/Competencies.md
- Rules and Mechanics/Competency Assessment Approval.md
- Rules and Mechanics/Construction.md
- Rules and Mechanics/Disease.md
- Rules and Mechanics/Economics and Trade.md
- Rules and Mechanics/Factions and Followers.md
- Rules and Mechanics/Game Foundations.md
- Rules and Mechanics/Injuries and Recovery.md
- Rules and Mechanics/Inventory Rules.md
- Rules and Mechanics/Investigation.md
- Rules and Mechanics/Optional Rules.md
- Rules and Mechanics/Property and Facilities.md
- Rules and Mechanics/Social Interaction.md
- Rules and Mechanics/Survival.md
- Rules and Mechanics/Time and Actions.md
- Rules and Mechanics/Travel and Environment.md
- Templates/TEMPLATE-INVENTORY.md
- Validation/Release Acceptance/05-Closing-Five-Owner-Decisions-Standalone-Package.md
- Validation/Release Acceptance/06-Closing-Package-1-Evidence-for-Integration.md
- Validation/Release Acceptance/Closing Package 1 Evidence/Closing Package 1 Report.md
- Validation/Release Acceptance/Closing Package 1 Evidence/Identifier Status and Audience Coverage.md
- Validation/Release Acceptance/Closing Package 1 Evidence/Phase 5 Validation.md
- Validation/Release Acceptance/README.md

## 4. Before and after: corrected classifications

| Provision | Before | After (evidence) |
|---|---|---|
| F22D section 6 | Proposed (P), not canonical | Provisional adjustable defaults; the unapproved remainder Proposed (DR-06, DR-07, DR-08 provisional, DR-09) |
| F22H | Overall set proposed | 17 forms, units and packages Approved (DR-14), prices held; prices, valuations, masses, availability, equipment records Proposed |
| F22G | Proposed (P), not canonical | Wage reference, rent, reference wage table, land value Provisional (DR-11 to DR-13, RF-62, RF-64); RF-08 decision Approved, procedure Proposed |
| F22B | Proposed (P) | Routes and no-financing rule Approved (U17-20); cost parameters Proposed, deferred outside v1.0 |
| F22C section 5 | PROPOSED | Provisional within stated scope (U17-24, RF-101) |
| F22C section 6a | PROPOSED | Provisional working alternatives (U17-25, RF-100) |
| F22E claim ladder | PROPOSED | Provisional (U17-22); step wording awaits approval |
| F22F | Proposed (P), not canonical | Framework, service units and capacity relationship Approved (DR-10, U17-29); unit definitions, densities, staffing ratios Proposed, deferred outside v1.0 as parameters |

Exact before and after text, with SHA-256, is in [Closing Package 1 Final Remediation](../../../Archive/Superseded%20Material/Closing%20Package%201%20Final%20Remediation.md).

## 5. Verified counts (rerun on `fa08e50`; they agree with the helper's file)

Catalogue: 139 distinct EQ identifiers cited; 139 distinct archetype rows (140 table lines: the repeat is EQ-029 in a crosswalk table, not a duplicated archetype); none cited without a row; all 139 present in the archive; 168 source-game prefix mentions (DZ 111, SL 43, CO 14); 107 citations of 61 keys, all 61 present in the archive (string presence, not a field comparison). Competencies: 550, 350, 200 as above. **Atlas should read first the three key-dependent procedures that name a source key without a universal alternative:** Survival lines 611 to 614, Economics and Trade lines 349 and 369, Competency Assessment Approval line 84. I did not execute them.

## 6. Rule-level identifier and audience coverage

1,933 sections: 290 GM, 1,638 Shared, 5 Shared with passage-level GM-only text; no Player-only section is asserted. Status stated only where the section says so: 48 Approved, 6 Provisional, 19 Proposed, 1 Superseded, 1,859 Unresolved (section-level approval is not inferred). Limit: by heading, not by sentence. Detail in [Identifier Status and Audience Coverage](Identifier%20Status%20and%20Audience%20Coverage.md).

## 7. Issue Register reconciliation and recommended closures

Remediated, pending verification (submit to Atlas): IS-001 to IS-005, IS-007 to IS-010, IS-012 to IS-019, IS-021. IS-006 stays Closed. IS-011: decision E-1 applied, prepared for closure after verification. IS-020: Open under Decision F. Recommended for closure after Atlas confirms: IS-001, 002, 005, 009, 015, 016, 019 (no discrepancy found), and FEX-37, FEX-38, FEX-39 (evidence prepared). No closure is claimed.

## 8. Archive integrity

Three archive files hashed by script: Closing Package 1 Corrections (49 entries), Closing Package 1 Final Remediation (52 entries) and U11 Baseline Superseded Passages (3): every recorded SHA-256 equals the hash of the verbatim text in the file.

## 9. Regression

Acceptance regression: 51 of 51 (after the assertion update in 2.9). Earlier per-wave scripts still report failures for assertions that are stale by design (template counts, "not accepted" banners, MI row multiplicities) and one further group; none points at a changed mechanic. Link check on the active tree (319 files): 0 missing files, 2 documented historical anchor warnings. Fresh-clone read-back follows below.

## 10. Phase 5 validation update

All previously reported criteria still pass; the stale-text scan now returns 0 hits; the CF, CH, DL, CM and CAN identifiers are unique; the module table, template inventory (50 files = 50 entries) and Canon rows reconcile. Remaining observation: the Mechanical Index repeated numbers are now namespaced, not removed.

## 11. Phase 4 readiness and remaining prerequisites

Phase 4 is conditionally authorized and not started. Prerequisites: Atlas's verification and the owner's acceptance of this package; the physical GM screen validation (pocket and clearance, margins and printers, readability, print and insertion tests); human playtest participants (plan only). The template reassessment is now 17 complete, 4 partial, 1 printable adaptation, 2 missing, 0 blocked.

## 12. Genuine unresolved findings

1. F22F: the owner's decisions leave the function-specific parameters Proposed (DR-10, CF-137) while U17-29 keeps them available as optional detail; classified Proposed, deferred outside v1.0 as parameters. If the owner meant U17-29 to make them Provisional, that is a one-line change.
2. DR-15 and DR-16 appear in the closing evidence but not in the rule text, so no classification rests on them.
3. The 127 individual (P) markers were not each classified; the legend and glossary give the rule and ambiguous cases go to the Decision Register as found.
4. Older per-wave evidence files keep period wording (historical snapshots).
5. U-series source parity against the original owner transcript and the Blackbox repositories cannot be certified: those sources are unavailable here (missing evidence, not missing implementation).

## Fresh-clone read-back (self-verification)

Clone of `main` at `c512b18`: acceptance regression 51 of 51; links 0 missing files in 320 active files with the 2 documented historical anchor warnings; stale-text scan 0 hits; 50 template files = 50 inventory entries; Canon Rule-Level Index and U11 archive present. The two remaining scripted FAIL lines are the documented historical anchors and the two Mechanical Index tables that now carry namespaced identifiers.
