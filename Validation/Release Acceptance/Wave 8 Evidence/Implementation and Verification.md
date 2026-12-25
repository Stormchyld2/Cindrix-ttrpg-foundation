# Wave 8 (E13-M1): Implementation and Verification

**Status.** E13-M1 is implemented and **self-verified** on 2026-12-25 (CH-0075, DL-0087, CM-0063). **Self-verification is not independent verification and is not owner acceptance.** Independent verification (Atlas) and owner acceptance are outstanding; nothing is accepted. Human playtesting, calibration, paper-play usability and release acceptance are not complete. Baseline: `6862416` plus SUP-2b `e0406f8`.

## 1. Decision and clarification coverage

| Decision | CF | Implemented in [Mass Conflict and Sieges](../../../Rules%20and%20Mechanics/Mass%20Conflict%20and%20Sieges.md) |
|---|---|---|
| E13-M1-D01 (plan Decision 16): F12C extended; NPCs sentence replaced | CF-261 | Section 3 |
| E13-M1-D02: objectives, clash sequence, fronts, withdrawal | CF-262 | Section 4 |
| E13-M1-D03: force record, distinct modifiers, special capacity | CF-263 | Section 5 |
| E13-M1-D04: fortification, breaching and works as UPT, supply once | CF-264 | Section 6 |
| E13-M1-D05: losses as rating steps, F24 recovery, individuals | CF-265 | Section 7 |
| Clarification 30: allocation, fronts, splitting, one commander | CF-256 | Sections 3 rule 4, 4 rule 3, 5 rule 5 |
| Clarification 31: no double counting; UPT versus passive starvation | CF-256 | Section 5 rule 3, section 6 rules 4 and 5 |

Constraints preserved: rating 1 to 5; no artificial subdivision; no duplicated forces, resources, losses or modifiers; passive starvation under F20, exposure and World Simulation; no grid.

## 2. Changed files

New: Mass Conflict and Sieges; templates FORCE-RECORD and BATTLE-RECORD (49 templates). Changed: NPCs (one sentence replaced; F12C text unchanged), Combat (pointer row), Optional Rules (E13-MASS row Undeveloped to Elective; F12C-CLASH wording; E14-E18 placeholder), README, Template Inventory, MI-066, CAN-091, registers, Roadmap. Superseded text: [E13-M1 Implementation](../../../Archive/Superseded%20Material/E13-M1%20Implementation.md).

## 3. Scenario tests

The fourteen tests of section 10 of the rule (F12C extended with no second engine; ratings 1 to 5 and several forces; no subdivision for effect; objectives first; fronts and allocation; split and recombine preserve losses; no double counting; special capacity as E03 record; F22 and UPT siege; passive starvation under F20; losses as steps; individuals and the ±10 character cap; legitimate withdrawal; module off unchanged).

## 4. Judgments for Atlas

J1 (several forces rather than a sixth rating), J2 (the ±10 F12C character modifier is the only character effect), J3 (a breached position loses the ground modifier only if the condition record says so), J4 (F12C "P" items stay Proposed).

## 5. Results and remaining gates

Results: see the read-back note. Unresolved findings: none known. Gates: Atlas's independent verification and owner acceptance of E13-M1, then E17-M2 releases. Waves 9 and 10 not started.

## 6. Read-back (self-verification)

Fresh clone of `main` at `99335e9` (implementation commit): 45 of 45 E13-M1 scripted checks passed (decision and clarification coverage, key rule statements, 12-cell module row with E13-MASS no longer Undeveloped, 49 templates and inventory counts, MI-065 and MI-066 in both tables, CAN-091, CH-0075, DL-0087, CM-0063, archive SHA-256 recomputation, NPCs sentence replaced, E17-M2 not implemented); the 51-check acceptance regression passed in the working tree; 0 broken links in 186 files except one pre-existing relative link inside the verbatim archive file `Blackbox Superseded Passages.md`. Self-verification only.

## 7. Owner acceptance (2026-12-25, CF-293)

Atlas's independent substantive verification passed and the owner formally accepted E13-M1 at accepted baseline `cda09f0`. Sections 1 to 6 are the historical record. **Superseding wording:** judgment J2 now reads that the ±10 limit governs the direct character contribution modifier and does not prevent characters from achieving meaningful fictional objectives; section 3 of this record's tests (no subdivision to multiply effectiveness) is read together with the clarification that allocation to separate fronts, each with its own clash procedure and leader, is legitimate. Calibration, human playtesting, paper-play usability and final release acceptance are outstanding.
