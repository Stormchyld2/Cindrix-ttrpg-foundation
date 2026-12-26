# Index Rebuild Record

**Self-verification only. Not independent verification and not owner acceptance.** Closing Package 2 rejection-correction round (CF-305; directive section 3; findings R-1, R-2 and R-11). Applies the dispositions in [GM Reference Files](GM%20Reference%20Files.md), [Other Sections](Other%20Sections.md), [Omitted Index Sections](Omitted%20Index%20Sections.md) and [Mixed Rows and Conflicts](Mixed%20Rows%20and%20Conflicts.md) to the [Canon Rule-Level Index](../../../../Development/CANON-RULE-LEVEL-INDEX.md). No mechanic, value, formula or procedure changed. Rows were edited by script; a row-by-row comparison with the previous version (commit `e2a4452`) shows 1,933 original rows retained, 204 changed, 52 added, none removed, and every other row byte-identical.

## 1. Before and after

| Status | Before (CF-304) | After (CF-305) |
|---|---:|---:|
| Approved | 1,444 | 1,619 |
| Mixed | 279 | 293 |
| Provisional | 16 | 35 |
| Proposed | 19 | 37 |
| Superseded | 1 | 1 |
| Unresolved | 174 | 0 |
| **Rows** | **1,933** | **1,985** |

Status basis after: E 78, K 1,441, KM 262, R 204, N 0 (R is the new code for the owner-authorized reconciliation record; see the method text of the index). Audience after: Shared 1,689, Shared\* 5, GM 291 (the audience of no existing row was changed; the 52 added rows are Shared except one GM row).

Movements of existing rows: Unresolved to Approved 138, to Mixed 16, to Provisional 16, to Proposed 4 (total 174); Mixed to Approved 7; Mixed to Proposed 1; Approved to Mixed 5; Approved to Proposed 14; Proposed to Provisional 1; two rows changed note only.

## 2. Rows changed (204) and added (52)

| Group | Rows | Result |
|---|---:|---|
| Six Game Master files (Campaign Management 61, NPCs 30, Game Master Rules 29, Human Playtest 19, Pressure Examples 9, Disease Profiles 5) | 153 | Approved 124 (approved mechanic 11, GM guidance 68, GM guidance pointer 26, historical reference or example 19; the class is in the Note and the 19 non-normative rows carry "approves nothing"), Provisional 16, Mixed 12 (optional procedures Approved with Provisional numbers, containers), Proposed 1 (prospective F36 exercises, not performed; inactive) |
| Factions and Followers | 9 | Approved 5, Mixed 4 |
| Competency Assessment Approval | 7 | Approved 4, Proposed 3 (individual assessment records and evidence families are an inactive recovered working draft; competency records are reference configuration) |
| Occupational Attribute Development | 5 | Approved 5 (allocation data is reference configuration) |
| Mixed rows with no marker at the cited line | 7 Approved, 1 kept Mixed with its line number corrected (356 to 355) | 8 |
| Classification conflicts (Mixed Rows and Conflicts section 2) | 22 rows (10 are Approved to Proposed or Mixed for F17B and F17C children, F18B sections, the marketplace GM block and the addendum; F20D to Provisional; F20A 5a note) | 22 |
| Omitted operative sections added (R-11) | 52 added: Approved 49, Provisional 2, Mixed 1 | 52 |

Discrepancy with the directive's "36 omitted sections": the 36 is the count of omitted-section citations found in the Rules Reference coverage files. A heading-by-heading comparison of all 65 files found 207 headings with no row; 155 are examples, scenarios, acceptance records or judgment registers that the index method excludes by its own rules, and 52 are operative or boundary sections that now have rows. The 36 cited sections are among the 207; the exclusion of the 155 is stated in [Omitted Index Sections](Omitted%20Index%20Sections.md).

## 3. Rule-file corrections applied (task 2)

All replaced text is archived intact with SHA-256 in [Closing Package 2 Corrections](../../../../Archive/Superseded%20Material/Closing%20Package%202%20Corrections.md) (entries 12 to 15 for rule files, 16 to 23 for the Canon Register summaries; entries 1 to 11 are the earlier R-3 to R-10 corrections).

| Item | Action | Evidence checked |
|---|---|---|
| F16A legal clocks (Social Interaction) | Label changed from Proposed to Provisional (OD-29; U11-15; playtest required) | The F16A status line states OD-29 approves sections 1 to 9 severity, ladder and clock as working game rules and that prior (P) notes are historical; CF-301 |
| Inventory Rules line 349 "Quick/Casual proposed" | Relabeled: Quick Start and Casual are defined by the approved U21 presets and the section 11 table | Inventory section 11 lists the six configurations; CF-103; Optional Rules presets |
| F20D status line (Agriculture) | Proposed (P) to Provisional (U17-16; DR-26C); no rule, number or dependency changed | U17-16 text: "approved subrules and overall provisional implementation status" |
| F20A section 5a | Status note added under the heading; heading text unchanged so anchors and links stay valid; nothing removed | F20A status line and section 5c-i (conversion method approved 2026-12-08; nine staples and C5 conversions approved 2026-12-10) |
| F17B, F17C, F18B, F18C, Economics marketplace block, addendum | Index rows only; the files' own status lines already state Proposed or Mixed | Status lines at Inventory lines 480 and 519; Economics lines 552 to 561, 591 and 1134 |
| **Not applied (evidence not sound enough, reported)** | F07A and F10A status-line wording and F10B: the record itself ties them to confirmation O-2; the F07A status line says "all approved by Jason on 2026-12-01" without separating sections, and Migration Register approvals cover the catalogue and dossier prompts only. Combat section 6 harm types: U08-08 names only "harm types" in the package list and the section states "proposed classifications, not approved resistance or damage rules"; the proposed Approved wording cannot be supported from an owner decision text | Phase 1 Owner Approval Register U04 and U08; Migration Register |

The existing index rows for F07A, F10A, F10B and Combat section 6 are unchanged (Mixed, with their original marked-provision notes).

## 4. Verification

- Row identity: 1,933 original rows retained, 0 removed, 204 changed, 52 added, 0 duplicate qualified references.
- Anchors: every one of the 1,985 rows has a qualified reference whose CAN number matches the owning section and whose anchor exists as a heading (levels 1 to 6, fenced code excluded, index slug rule with `-1`, `-2` repeats) in its file: 0 mismatches.
- Totals line recounted programmatically from the table; the key line of each of the 19 sections that carry R rows defines R.
- The Closing Package 2 audience script `/tmp/lead/aud.py` read column c[7] (authority) instead of c[6]/c[5] (status). Re-checked with the correct status column against the aids under Player Resources, Characters, Templates and Game Master/GM Tools and Tables: 1 citation of a Proposed row and 1 of a Superseded row (both labeled in the aid line), 16 citations of GM-audience rows from the Templates NPC, creature and hazard records (templates for GM use, each labeled GM), 2 citations (CAN-001#7-judgment-call-register, CAN-004#personality-traits) that have no index row and are in the Rules Reference aids; no other unlabeled citation. Aids that carry [UNRESOLVED: see Findings] markers for the rows now reconciled need updating by the aid owners (the Closing Package 2 report finding R-1).
- Limits: independent verification has not been performed; the OD-30 and OD-31 decisions have no Decision Register entry and were accepted on the file text and the accepted U20 and U21 module tables (see GM Reference Files); the dispositions rest on the repository's records, not on original chat transcripts.

## 5. Remaining Unresolved rows and consolidated owner decision package

No row remains Unresolved. The reconciliation found no genuine owner decision that blocks acceptance. The following optional owner confirmations were identified; none changes any behavior, and each has a recommendation (the status shown in the index follows the recommendation until the owner decides otherwise).

| # | Question | Options | Recommendation |
|---|---|---|---|
| O-1 | Baseline F23 text inside Factions and Followers "Faction record" (base field list) and "Change and continuity" (preset phrases and aid list) has no located approval of its own: classify as Provisional, GM guidance or Proposed? | A Provisional (F23A pattern, U18-01); B GM guidance, non-binding; C Proposed, deferred | A. The two rows are Mixed meanwhile |
| O-2 | Confirm F10A working procedures as Provisional and the F07A reading under CF-301 | Yes or keep Proposed | Yes (not applied to rule-file text until confirmed) |
| O-3 | Optional promotion of the Competency Assessment recovered working-draft records (individual assessment records, evidence families) from inactive Proposed to Provisional | Promote or keep inactive | Keep inactive; PP-006 stays open |
| C-1 | "Mission boards (universal procedure)" has no Decision Register entry naming it; Approved GM guidance rests on containment in the approved F26 guidance (CF-068) and CF-036 | Confirm or reclassify | Confirm at owner acceptance |
| C-2 | GM-18 organizational authority restatement follows the F16/F23 outcome | Follow F23 reconciliation | Done (F23 rows reconciled) |
| C-3 | NPCs derived stats table restates Attributes and Character Creation formulas | Approved restatement; owning rule governs | Confirm |
| C-4 | Printable NPC card (blank GM aid) is superseded for production by the NPC-STATISTICS-RECORD template | Approved GM aid | Confirm |
| C-5 | "Defending against an NPC Group" falls under the F12C Block 4 decision; its text was to be compared with the group rules at index rebuild | Approved with Provisional numbers | **Not compared in this rebuild**: carried as a verification item for the independent verifier; row is Mixed |
| G-1 | GM-18 cites an owner approval dated 2026-12-01 in its own status line but no register row records it | Record the approval in the Decision Register or leave as a file-level statement | Recording gap only; no classification depends on it |
| D-1 | F22F utility need table cell-level approvals (CF-305) | Cite separate approvals per cell or keep the table Provisional | Keep Provisional until cited |
| D-2 | DR-26C is evidenced only inside the Agriculture text (SOURCE-DECISION-INDEX records no independent decision) | Locate the source record or accept the file text | Accept the file text; locate the source when the Blackbox record is next consulted |
| D-3 | Combat section 6 harm-type library and F07A, F10A, F10B status wording (section 3 above, not applied) | Owner states what U08-08 and U04/U06 approved | Owner clarification, small |
