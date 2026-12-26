# Owner Decisions Implementation (authority dispositions and signed margin)

**Self-verification output; not independent verification and not owner acceptance.** Records how the final owner decisions of 2026-12-25 19:51Z (recorded as CF-307) for authority dispositions and the signed margin were implemented from baseline `3ce40eb`. Replaced text is archived with SHA-256 in [Closing Package 2 Corrections](../../../Archive/Superseded%20Material/Closing%20Package%202%20Corrections.md), entries W2-1 to W2-15. Sheet, worksheet and scope decisions are recorded in the targeted completion report.

## 1. Decision-by-decision implementation

| Decision | Instruction | What changed (file) | Index rows |
|---|---|---|---|
| O-1 | Faction baseline provisions Provisional | `Rules and Mechanics/Factions and Followers.md` status paragraph: baseline Faction record field list and Change-and-continuity preset phrases and aid list Provisional; separately approved rules unaffected. | `CAN-012#factions-and-followers`, `#f23-factions-and-organizations`, `#faction-record`, `#change-and-continuity` (notes) |
| O-2 | F10A/F07A working procedures Provisional where supported; no blanket promotion | `Character Creation.md` F07A status; `Advancement and Training.md` F10A status (scope Approved U06-13; working procedures Provisional, CF-301) and F10B status (Mixed: A1, A2, A5 Approved; A3, A4 and section 3 (P) pace figures Proposed, inactive). | `CAN-004#f07a…` Mixed R; `CAN-001#f10a…` Approved to Mixed R; `CAN-001#f10b…` Mixed R |
| O-3 | Competency assessment working drafts stay inactive Proposed | No rule-file change needed (sections already state inactive Proposed). Index notes record the confirmation. | `CAN-007#individual-assessment-records`, `#evidence-families`, `#competency-records` |
| C-1 | Mission boards approved GM guidance, not a mandatory subsystem | `Game Master/Campaign Management.md` mission-board status line. | `CAN-030#mission-boards-universal-procedure` |
| C-2 | Follow reconciled F23 | Covered by O-1; no further change. | (CAN-012 rows) |
| C-3 | NPC derived-stat formulas are restatements | `Game Master/NPCs.md` note under Derived stats; Attributes and Character Creation remain authoritative. | `CAN-034#derived-stats…` |
| C-4 | NPC Statistics Record replaces printable NPC card in production | `NPCs.md` card section note pointing to `Templates/NPC-STATISTICS-RECORD.md`; card text preserved. | `CAN-034#printable-npc-card` |
| C-5 | Compare full passage with F12C and Block 4 | [C-5 NPC Group Defense Comparison](C-5%20NPC%20Group%20Defense%20Comparison.md): all clauses equivalent. `NPCs.md` section 3 classification note links it. Passage text unchanged; no defense mechanic added. | `CAN-034#3-defending-against-an-npc-group` Mixed R |
| G-1 | GM-18 historical approval with exact source attribution | `Campaign Management.md` GM-18 status: the file's own 2026-12-01 statement "Owner-approved GM guidance (2026-12-01)"; no Decision Register record or transcript located; no transcript invented; 2026-12-25 confirmation stated as distinct. | `CAN-030#gm-18…` |
| D-1 | Utility need table cells Provisional unless separately approved; preserve CF-305 | `Property and Facilities.md` F22F status sentence. | `CAN-021#f22f…` |
| D-2 | Accept file-level DR-26C authority for F20D; retain source-recovery obligation | `Agriculture.md` F20D status sentence. | `CAN-002#f20d…`, `#3-rules-approved-in-dr-26c…` |
| D-3 | Preserve harm-type restrictions; no blanket approval | `Combat.md` section 6 sentence (harm-type library inactive Proposed; no resistance, immunity, vulnerability or damage rule approved). F07A and F10A/F10B are distinguished as above; F10B pace figures stay inactive. | `CAN-005#6-harm-types` |
| Signed margin | M = T − r; degree first, then margin; larger margin wins within the same category; tie, strict-win, failure unchanged | `Resolution.md` step 4 paragraph rewritten as owner-confirmed; `NPCs.md` F12C force-clash comparison wording; `Crafting.md` success-margin pointer. Probability tables, categories, target calculation and opposed behavior untouched. | `CAN-023#before-the-roll`, `CAN-034#4-group-conflict…`, `CAN-009#3-workmanship-and-quality` |

## 2. Classification counts

| | CF-305 state (`3ce40eb`) | After CF-307 |
|---|---|---|
| Sections | 1,985 | 1,985 |
| Approved | 1,619 | 1,618 |
| Mixed | 293 | 294 |
| Provisional | 35 | 35 |
| Proposed | 37 | 37 |
| Superseded | 1 | 1 |
| Unresolved | 0 | 0 |
| Status basis E / K / KM / R / N | 78 / 1,441 / 262 / 204 / 0 | 78 / 1,440 / 260 / 207 / 0 |

The only status change is F10A (Approved to Mixed). The 174 formerly Unresolved rows were not touched and keep their dispositions. The R definition was added to the CAN-001 and CAN-004 key lines. The Totals line and the Canon Register summary (line 16 and ten file rows) were updated.

## 3. Checks run

- Link and anchor check over changed files: 195 files, 2,541 links, 0 broken (includes the new C-5 link).
- Index counts recomputed programmatically from the rows; 0 Unresolved.
- Archive: 15 entries appended, each with SHA-256; original text kept verbatim.

## 4. Open items for the lead and the owner

- D-2 source-recovery obligation remains open and should appear as a register row.
- Optional owner question from C-5: F12C section 1 "GM's call, not a roll" at half-down versus the E10.5 group morale check overlap (see the C-5 file, section 5). Not resolved.
- Derived aids that cite signed margin or the changed statuses (Player Combat Sheet, Rules Reference A-02, B1 Combat, B2-03, B2-20, G-05, G-06, Quick Start, Worked Examples, point-of-use cards, toolkit core inserts, NPC and creature templates, Guide pages for F07A/F10) must be synchronized and re-checked.
