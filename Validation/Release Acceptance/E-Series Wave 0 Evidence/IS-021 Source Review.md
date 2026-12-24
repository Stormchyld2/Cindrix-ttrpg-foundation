# IS-021 Source Review: FEX-37 and FEX-38

**Evidence record | 2026-12-24 | Status: self-verified; independent Atlas verification and owner acceptance pending**

Targeted source review under the owner's directive of 2026-12-24 19:07Z. Scope: the conflicting Proposed and Approved labels for F22C (property maintenance and deterioration) and F22F (facility service capacity), FEX-37 (optional property maintenance approval) and FEX-38 (reconcile outdated Proposed and Approved classifications). Rule: reconcile labels only where authoritative owner approval evidence supports it, report remaining ambiguity, and alter no mechanical rule or number. CF-028 governs the evidence standard: located source records are recovered source evidence and the classification the source supports is preserved.

## Passages compared

| Passage | Says |
|---|---|
| [Property and Facilities, F22C status line](../../../Rules%20and%20Mechanics/Property%20and%20Facilities.md) (line 231) | Proposed in part. Annual interval approved 2026-12-07. **Backlog model (section 4) approved 2026-12-08 (DR-05, Option B).** Section 5 household maintenance Proposed. Sections 4b and 4c approved 2026-12-10. 50% completion threshold Provisional (D-P5-01, 2026-12-14) |
| Same file, line 233, before correction | "Proposed and awaiting approval: the backlog and recovery procedure (section 4), the one-step-a-year cap, and the household-maintenance rule" |
| Same file, section 4 heading (line 258) | "Backlog and recovery (approved 2026-12-08, DR-05 Option B; gaps in 4a)" |
| [Game Foundations](../../../Rules%20and%20Mechanics/Game%20Foundations.md) line 770, before correction | F22C: "Proposed backlog procedure" |
| Property and Facilities, F22F heading and status | "PROPOSED"; framework approved 2026-12-09 (DR-10, Option B); all values Proposed |
| Game Foundations line 773, before correction | F22F: "Proposed" |
| Optional Rules line 441 | Optional maintenance applies the F22C backlog threshold; no label |

## Authoritative evidence

| Evidence | Location | Supports |
|---|---|---|
| DR-05 row: "Author decision: approved 2026-12-08, Option B. F22C section 4 and the 50% threshold preserved unchanged; ... subsystem not complete" | Archived source `CONSOLIDATED-DECISION-REGISTER-2026-12-08.md`, line 11 ([Source Decision Index](../../../Development/SOURCE-DECISION-INDEX.md), DR-05) | Backlog model and one-step-a-year cap approved; completeness not claimed |
| DR-10 row: "approved 2026-12-09, Option B (framework only; not certified as a complete operational facility system). ... all values unchanged, still Proposed" | Same register, line 16 (Index, DR-10) | F22F framework approved; values Proposed |
| CF-028 | [Decision Register](../../../Development/DECISION-REGISTER.md) | Located records are accepted as source evidence and the classification the source supports is preserved |
| U17-23 to U17-29 "Owner approved; individual source classifications retained" | [Phase 1 Owner Approval Register](../../../Development/Phase%201%20Owner%20Approval%20Register.md) | The U17 approval keeps each section's own classification, so the classification is the one the source supports |

## Disposition

1. **F22C backlog (sections 3 to 4): reconciled.** The conflicting statements were the older "Proposed and awaiting approval" paragraph and the Game Foundations label, against the status line, the section 4 heading and DR-05. The source evidence supports Approved for the backlog model and the cap. The paragraph and the label were corrected, with originals archived ([archive](../../../Archive/Superseded%20Material/Wave%200%20F22C%20and%20F22F%20Label%20Reconciliation.md), entries 1 and 2). The Game Foundations label now also records section 5 as Proposed and the 50% threshold as Provisional, as the status line says.
2. **F22F: label clarified, no conflict of classification.** Both files say Proposed. The source records a framework approval (DR-10) with all values Proposed. The Game Foundations row now says so (archive entry 3). No classification changed.
3. **FEX-37 (optional property maintenance approval): not resolved by this review.** The approval evidence for the optional ledger is the same DR-05 record. What remains for the owner is the single review of the Proposed parts (F22C section 5 household maintenance; F22B, F22D section 6, F22E ladder details, F22G and F22H values), which this review did not find recorded as decided. FEX-37 stays open owner review.
4. **FEX-38 (reconcile outdated classifications): partly done.** The F22C and F22F labels are reconciled. The wider reconciliation of other Proposed and Approved labels across the rule files was not part of this review and stays open.

## Remaining ambiguity (reported, not resolved)

- **DR-05 date.** The source register file is dated 2026-12-08 and the rule says approved 2026-12-08. No contradictory date was found.
- **Gap findings RF-29, RF-30 and RF-31.** The source records them as nonblocking for the model approval and unresolved for publication readiness. Sections 4b and 4c were later approved (2026-12-10) and the 50% threshold is mechanically complete and Provisional, with balance calibration awaiting playtesting. Nothing in this review closes calibration or playtesting.
- **F22B, F22D section 6, F22E ladder details, F22G, F22H.** Their Proposed labels agree across the files and were not changed.
- **Evidence standard.** The reconciliation rests on the author's decision recorded in the located source register (CF-028). If the owner wants a separate present-day confirmation of DR-05 and DR-10, that is an owner act and is listed as outstanding.

## Limits

No mechanic, formula or number was changed. No Blackbox repository file was touched. This is self-verification by the author of the change.

## Owner ruling (2026-12-24 19:25Z)

The owner reaffirmed DR-05 and DR-10 strictly within their original approval boundaries (CF-138), retained FEX-37 and FEX-38 as scheduled closing work (CF-140) and retained IS-011 as nonblocking (CF-139). The "present-day confirmation" listed above is therefore given, limited to those boundaries. The wider Proposed property rules are unchanged.
