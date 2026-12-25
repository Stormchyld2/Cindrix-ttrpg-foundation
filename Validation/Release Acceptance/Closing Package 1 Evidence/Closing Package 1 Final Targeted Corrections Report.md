# Closing Package 1 Final Targeted Corrections Report

**Self-verification only. Not independent verification (Atlas) and not owner acceptance.** Directive: owner message 2026-12-25 05:35Z (CF-304), reviewed baseline `a4c38d8`. Scope freeze (CF-295) unchanged. No mechanic, value, formula, exception, resource or procedure was added or changed.

## 1. Commit references

Content commit `1181ead` (CH-0084, DL-0096, CM-0072, CF-304). Report commit and fresh-clone read-back commit are recorded in the Development Log entry DL-0096 and in the coordinator report.

## 2. F22F classification (correction 1)

Controlling text: U17-29, "retain their documented provisional and adjustable status, except for the existing separately approved service units, capacity relationship, demand scope and utility rules."

| Provision | Before (CF-298) | After (CF-304) |
|---|---|---|
| Framework (DR-10, Option B); separately approved service units, capacity relationship, demand scope, utility rules | Approved | Approved (unchanged) |
| Optional function-specific capacity framework, density and staffing values, demand calculations | Proposed, deferred outside v1.0 | **Provisional and adjustable** (U17-29); playtest and calibration requirements preserved |
| Anything genuinely outside those approvals | Proposed | Proposed (none identified) |

Synchronized: Property and Facilities (F22F status line, section 4 decision sentence, section 8 value sentence), Game Foundations F22 status table row, Canon Register CAN-021, Issue Register IS-021, Decision Register (CF-298 item 5 marked superseded; CF-304 added). Originals archived (entries 1 to 9, SHA-256).

**One provision is identified as not settled by the evidence:** the section 8 utility need table (which functions need which utilities) could be an approved utility rule or a Provisional function-specific value. The unsupported "Proposed" label was removed, the provision is applied as written and named in the status line. No owner decision is requested unless Jay wants it fixed.

## 3. Revised rule-level methodology

See [Canon Rule-Level Index](../../../Development/CANON-RULE-LEVEL-INDEX.md). Status comes from (E) the section's own statement, (K) an accepted package or decision that covers the file or the listed sections, (KM) the same where marked provisions occur (status Mixed, with the source lines of the marked provisions in the Note column, no text duplicated), provisional-defaults files (CAN-096, CAN-099), or (N) no mapped authority. Each file's key line names the controlling authority (for example CAN-057: E03-D01 to D18, CF-143 to CF-161, accepted CF-167). Not used: inference, blanket approval of mixed or listed-scope files.

Named examples now map as Approved: E03-M1 (Part 1), the twenty-five fields (4.1) and the shared resistance procedure (10.5, CF-172). Ability action economy (section 6) is Mixed with exactly one marked provision (line 174: Ready, Delay, Aim, dedicated Hide, Hunker down and the surprise procedure are Proposed and unused), so the package approval and that Proposed provision are distinguished by line.

## 4. Classification counts (1,933 operative sections)

| Status | Before | After |
|---|---|---|
| Approved | 48 | 1,444 |
| Mixed (package-approved, marked provisions noted) | n/a | 279 |
| Provisional | 6 | 16 |
| Proposed | 19 | 19 |
| Superseded | 1 | 1 |
| Unresolved | 1,859 | 174 |

Status basis after: E 78, K 1,411, KM 270, N 174. Audience unchanged: GM 290, Shared 1,638, Shared* 5 (passage-level GM-only lines preserved).

## 5. Remaining Unresolved (174), and why

| File | Rows | Reason |
|---|---|---|
| Competency Assessment Approval | 7 | Canon Register: package mapping not recorded in the Approval Register |
| Occupational Attribute Development | 5 | Same |
| Factions and Followers | 9 | CAN-012: remaining F23 text is a delegated working foundation whose classification is unresolved; the approved U18 sections are Approved |
| Campaign Management | 61 | GM reference not recorded as an approval; only GM-12, GM-14, GM-16, F26 (and the other CF-068 items) are mapped |
| Game Master Rules | 29 | Same; GM-02, 11, 12, 13, 14, 16, 17, F26 and E17-M1 are mapped |
| NPCs | 30 | Same; E10 sections are mapped |
| Human Playtest | 19 | Same |
| Disease Profiles | 5 | Same |
| Pressure Examples | 9 | Same |

These are genuine absences of recorded authority, not missing repeated approval statements. Unresolved was not driven toward zero.

## 6. Globally unambiguous identifiers

Every row carries one qualified reference `CAN-nnn#anchor` (owning Canon Register entry plus stable heading anchor). Verified across the whole index: 1,933 rows, 0 duplicate references, 0 unresolved references (CAN id exists, anchor resolves in the owning file). 436 rows carry an established identifier unchanged (F, GM, U, E, RD, OD, R, SUP); each is marked a section id or a record reference, and 154 are marked repeated (the qualified reference is the unambiguous one). No new identifier series, no text duplicated, no register renumbering.

## 7. Three inherited reference passages

- Survival (food energy reference): added an applicability paragraph; the four interpretations (DZ-LOCAL-042, 083, 073, 140) are Blackbox reference interpretations, not universal defaults; universal food and ration procedures work on a derived game's own catalogue. Content, values, identifiers and history unchanged.
- Economics and Trade (catalogue lookup): the universal lookup, identity, alias, stock and disclosure procedure is stated separately from the Blackbox counts and aliases, which are kept as reference examples; the GM-only alias paragraph keeps its restriction and is marked as an inherited example.
- Competency Assessment Approval (evidence-family corrections): retained as inactive proposals for their named source records; not activated, not promoted, not applied to other competencies; complete proposal preserved.

Nothing deleted. Originals archived (entries 11 to 14, SHA-256).

## 8. DR-15, DR-16, (P) markers, historical evidence

- DR-15 and DR-16: located only in two source records as "confirmed provisional" (2026-12-09); no separate decision text, not cited in rule text. Limitation recorded in the [Source Decision Index](../../../Development/SOURCE-DECISION-INDEX.md); no wording or authority supplied; no mechanic reopened.
- (P) markers: the CF-301 glossary and per-file legends are applied; marked provisions inside approved packages are shown as Mixed with line references; no editorial rewrite of individual markers.
- Historical U-series evidence: the limitation (original owner transcripts and source repositories unavailable) stands. Missing verification evidence is distinguished from missing implementation. No complete source parity is claimed and no recovery project was started.

## 9. Regression

Acceptance regression after the corrections: 51 of 51 pass (devreg assertion advanced to "CF-001 to CF-304", purpose unchanged). Links: 0 missing in the active tree except the 2 documented historical anchors. Stale-text scan 0 hits; 50 templates = 50 inventory entries; module table 74 rows, 12 cells, When-off present; CF/CH/DL/CM/CAN ids unique.

Earlier per-wave scripts, dispositioned (no check disabled or weakened; scripts kept as historical evidence):

| Script | Failures | Disposition |
|---|---|---|
| verify_w23 (194 checks, 12 fail) | Dev register "CF-001 to CF-217"; MI-038 to 041 "in both tables"; template counts; five "unchanged vs 543a626"; "Wave 4 not implemented" | Obsolete: expectations from the wave-2/3 state; later accepted changes (CF-218 onward, namespacing of MI ids, later waves) |
| verify_w6 (12 fail) | 45 templates, inventory counts, MI-059 to 063 in two tables, "not accepted" banners | Obsolete: counts now 50; acceptance recorded CF-290 to CF-295; MI ids namespaced |
| verify_w7, w8, w9, w10 | template count, inventory, MI id multiplicity, "not accepted" | Obsolete for the same reasons |
| verify_sup | six "status banner not accepted" | Obsolete: SUP packages accepted (CF-290, CF-291, CF-293, CF-295); NUM-REVIEW lines are informational |
| verify_fix | "inventory reconciled" (41 templates) | Obsolete: 50 templates |
| verify_w6c, w4, w5 | 0 failures or require a baseline argument | none |

Genuine current mechanical failures found: none.

## 10. Archive integrity and registers

Archive: [Closing Package 1 Final Targeted Corrections](../../../Archive/Superseded%20Material/Closing%20Package%201%20Final%20Targeted%20Corrections.md), 18 entries, all SHA-256 verified, including the complete earlier index (hash 99065bafba4c05404bab9fc0afa618ecf1f1894d21494919b807c2063593906e). The other archives (49 and 52 entries) still verify. Registers updated: CF-304, CH-0084, DL-0096, CM-0072, Development Register checkpoint (approvals CF-001 to CF-304), Canon Register (CAN-021 and rule-level pointer), Issue Register IS-021, Source Decision Index.

## 11. Remaining independent verification obligations

Atlas's independent verification and the owner's acceptance of Closing Package 1; human playtesting; calibration; paper-play usability; physical GM screen validation; v1.0 certification (owner). Atlas should read first: F22F status line (Property and Facilities), the utility need table note, the rebuilt index key lines for the U01 to U17 files (K rows are package-level statements, not section reviews), Survival 603 to 611, Economics and Trade 345 and the GM-only paragraph, Competency Assessment Approval line 84.

## 12. Blockers

None for acceptance. One open item that does not block: the utility need table classification (section 2), a decision only if Jay wants it fixed. IS-011 and IS-020 remain open as before.
