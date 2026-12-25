# Phase 5 Validation (Closing Package 1, section 3.5)

**Self-verification by the implementing agent. Not independent verification and not owner acceptance.** Method: a scripted pass over the active tree (everything except `Archive/`, `Research/` and `.git`) plus reading; the script is the one used for the earlier waves' read-backs and is not retained as a repository tool. Baseline: `main` after the Closing Package 1 changes of this session.

## 1. Scripted results

| Result | Check | Detail |
|---|---|---|
| FAIL | Broken internal links in active tree (307 files) | bad 2 / ANCHOR ./Validation/Release Acceptance/IS-006 Evidence/Property and Facilities.md #f22g--property-valuation-and-rental-reference-procedures-proposed; ANCHOR ./Validation/Release Acceptance/IS-006 Evidence/Property and Facilities.md #f22g--property-valuation-and-rental-reference-procedures-proposed |
| PASS | Module rows with 12 cells | 74 rows; non-12-cell candidates [] |
| PASS | Every module row states a When-off behaviour | 0 empty |
| PASS | Every module row has an Approval entry |  |
| PASS | Every module row has a Default |  |
| PASS | No module defaults to On other than conditional core/core |  |
| PASS | Owning rule of every module row exists | [] |
| PASS | CF identifiers unique | 295 rows; duplicates [] |
| PASS | CH identifiers unique | 80 rows; duplicates [] |
| PASS | DL identifiers unique | 92 rows; duplicates [] |
| PASS | CM identifiers unique | 68 rows; duplicates [] |
| PASS | CAN identifiers unique | 99 rows; duplicates [] |
| FAIL | MI identifiers unique | 135 rows; duplicates ['MI-001', 'MI-002', 'MI-003', 'MI-004', 'MI-005', 'MI-006'] |
| PASS | Blackbox mentions in active rule/GM/template files (provenance only, see detail) | 48 files mention Blackbox; top: [('Rules and Mechanics/Game Foundations.md', 45), ('Rules and Mechanics/Crafting.md', 42), ('Rules and Mechanics/Character Creation.md', 39), ('Rules and Mechanics/Inventory Rules.md', 35), ('Rules and Mechanics/Advancement and Training.md', 32), ('Game Master/NPCs.md', 28), ('Rules and Mechanics/Economics and Trade.md', 26), ('Rules and Mechanics/Occupations.md', 24)] |
| PASS | Active files linking to a Blackbox repository (provenance links) | ['Rules and Mechanics/Economics and Trade.md', 'Rules and Mechanics/Factions and Followers.md', 'Rules and Mechanics/Time and Actions.md', 'Rules and Mechanics/Character Creation.md', 'Rules and Mechanics/World Simulation.md', 'Rules and Mechanics/Property and Facilities.md', 'Rules and Mechanics/Optional Rules.md', 'Rules and Mechanics/Advancement and Training.md', 'Rules and Mechanics/Social Interaction.md', 'Rules and Mechanics/Inventory Rules.md', 'Rules and Mechanics/Attributes.md', 'Rules and Mechanics/Combat.md', 'Rules and Mechanics/Psychology.md', 'Rules and Mechanics/Survival.md', 'Rules and Mechanics/Competencies.md', 'Rules and Mechanics/Skills.md', 'Rules and Mechanics/Game Foun |
| PASS | Stale status or "not written" statements in active rule, GM, template and README files | 0 hits:  |
| PASS | Module ids unique | 74 rows, 74 ids |
| PASS | Templates: files = inventory entries = 50 | 50 files, 50 entries |

**Reading of the three FAIL lines in the table above as produced before corrections** (the table is the raw output of the last run before the stale-text fixes; the corrected state is in section 3):

- *Broken links, 2 anchor warnings:* both are the pre-existing anchor in the IS-006 evidence copy of Property and Facilities (a historical evidence snapshot, not an active rule file). No active rule, GM, template or governance link is broken.
- *MI identifiers duplicated:* the Mechanical Index carries **two tables** (the subsystem table MI-001 onward and the Integration directory table of RD-003, which numbers its rows MI-001 onward again). Within each table identifiers are unique. This is an **observation, not corrected**: renumbering a register is a governance change that needs the owner (recorded in section 4).
- *Stale statements, 4 hits:* corrected in this package (section 3).

## 2. Criteria and results

| Criterion (closing directive 3.5) | Result | Evidence and limits |
|---|---|---|
| No active Blackbox dependency | **Pass with a stated reading** | No rule needs a Blackbox repository to be read. 48 active files mention Blackbox as provenance (source notes, reference configuration pointers, extraction records) and 29 carry provenance links to Blackbox source revisions. These are citations, not dependencies; game-specific data is in `Archive/Blackbox Reference/`, excluded from derived-game initialization (Project Initialization step 7). Whether provenance links should remain in the universal rule files at v1.0 is an owner publication choice, not a defect |
| No missing approved foundational mechanic | **Pass by desk check** | All 31 primary milestones and the supplementary track are written and accepted (CF-295); the combined scenarios found no step lacking a governing rule (Combined Integration Scenarios). The closing evidence thread's capability review found no foundational gap |
| No duplicated mechanical authority | **One duplication corrected** | The shared command limit was described as owned by both Summoning and Transformation and by Factions and Followers F23A; the E08 scope sentence now says E08-M1 owns how the one limit applies and F23A owns the limit itself. The Canon Register has one owner row per subject (99 rows, unique) |
| No broken references | **Pass for the active tree** | 307 active files checked; see section 1 |
| Mandatory and optional module compatibility | **Pass by structure** | 74 module rows: 12 cells each, unique ids, an owning rule that exists, a Needs entry and a When-off entry for every row. Not shown: that every Needs entry names a module that is itself switched on in every preset; that is a configuration check for a derived game |
| Correct disabled-module behavior | **Pass by desk check** | Every row states what applies when off; the six combined scenarios applied the When-off cells of about twenty modules and found no required field, record or burden left behind |
| Preservation of approved decisions | **Pass** | Nothing deleted: every replaced text is archived verbatim with SHA-256 (47 entries in `Closing Package 1 Corrections.md`, hashes re-computed and matching). No value, rule or exception changed |
| Separation of Approved and Proposed | **Pass; owner labels pending** | Module table: 56 rows Approved, 12 Proposed; Proposed mechanics stay deferred outside v1.0 (Decision F). Section-level labels in mixed files remain *unresolved*, listed in the owner decision package (C-1, C-2, F-1); nothing was promoted |
| Versioning and inheritance consistency | **Pass after correction** | README states the four distinct identifiers; its mechanical Foundation row said E01 to E18 were outstanding and was corrected. Inherited framework v1.0 unchanged |
| No duplicate resource, condition or progression records | **Pass by desk check** | The scenarios found one record per state; the Canon and Mechanical Index owner rows are unique per subject |
| No unauthorized numerical values or exceptions | **Pass with a stated limit** | The expansion files were scanned file by file at each wave and each module row's Limits entry states what it adds (no number, die, pool or exception). This pass did not re-derive every number in the 65 rule files; it found none introduced since the freeze. Values inherited from the U-series approvals are not re-examined |

## 3. Corrections made in Closing Package 1 (all self-verified; none changes a value, rule or exception)

Stale approval banners (Species and Physiology, Classes and Specializations, Abilities and Talents Parts 1 and 2); stale pointers to E12 in Mounts and Companions (two places), Mounted and Vehicle Combat, COMPANION and Personal Life; stale pointer to E10-M2 in NPCs (two places); command-limit ownership wording in Summoning and Transformation; README status text for six rule entries and the Foundation row; MI-010 in the Mechanical Index; two Development Register checkpoint rows; the Template Inventory (intro, six Phase 4 rows, counts, three approval cells). Six missing Canon Register owner rows added (CAN-094 to CAN-099) and one missing Mechanical Index reference (Pressure Examples in MI-020). Original text archived in [Closing Package 1 Corrections](../../../Archive/Superseded%20Material/Closing%20Package%201%20Corrections.md).

## 4. Findings left for the owner or for later (not corrected)

1. **MI identifiers repeat across the Mechanical Index's two tables.** Nonblocking; renumbering is a governance change.
2. **Development Register "Open findings" row** still reads "IS-001 to IS-005 and IS-007 to IS-010 remediated, pending verification" with IS-011 to IS-021 registered open; it is the subject of the Issue Register reconciliation (other thread) and was not edited here.
3. **Developer-facing evidence files** older than the freeze contain period wording (for example "not accepted" in per-wave evidence). They are historical records, not active rules, and were left unchanged.
4. **Roadmap narrative sections** are dated append-only history; their "outstanding" statements describe their date. The current state is the Development Register checkpoint.
