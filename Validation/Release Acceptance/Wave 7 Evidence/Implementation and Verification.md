# Wave 7 (E12-Mc): Implementation and Verification

**Status.** E12-Mc is implemented and **self-verified** on 2026-12-25 (CH-0072, DL-0084, CM-0060). **Self-verification is not independent verification and is not owner acceptance.** Independent verification (Atlas) and owner acceptance are outstanding; nothing is accepted. Human playtesting, calibration, paper-play usability and release acceptance are not complete. Baseline: `5d7d1ff` (acceptance record CF-291; accepted baseline `4357b84`).

## 1. Decision and clarification coverage

| Decision | CF | Implemented in [Large Vessels and Spacecraft](../../../Rules%20and%20Mechanics/Large%20Vessels%20and%20Spacecraft.md) |
|---|---|---|
| E12-Mc-D01 sections; Hull cap 20 | CF-257 | Section 3 (rules 1 to 12) |
| E12-Mc-D02 spacecraft | CF-258 | Section 4 |
| E12-Mc-D03 vessel weapons | CF-259 | Section 5 |
| E12-Mc-D04 voyages | CF-260 | Section 6 |
| Clarification 29 | CF-256 | Section 3 rules 2, 3, 5, 6; scenario tests 1 to 4 |

Applied unchanged: clarifications 8 (splitting and combining preserve damage; section 3 rule 8), 13 (power sources; section 4), 19 (E12-Mb profiles), 25 (stations; sections 3 and 5), 27 (disabled sections; section 3 rule 7 and E12-Ma section 9 as corrected), the F12B record, Hull armor 0 to 3, the cap of 3, the F19E table.

## 2. Changed files

New: Large Vessels and Spacecraft; template VESSEL-SECTION (46 templates). Changed: VEHICLE-RECORD (sections block), Mounted and Vehicle Combat (pointers only; sections 9 and 14 exception 4 untouched), Travel and Environment F19E (pointer; table unchanged), Optional Rules (row E12-VESSEL; E14-E18 placeholder), README, Template Inventory, MI-064, CAN-089, registers, Roadmap. Superseded text: [E12-Mc Implementation](../../../Archive/Superseded%20Material/E12-Mc%20Implementation.md).

## 3. Scenario tests (desk, paper)

The twelve scenario tests of section 9 of the rule: Hull cap and no vessel-wide pool; no added durability or action and no universal section count; dependencies set before the encounter; no automatic cascade; disabled section response round per occurrence with no automatic death; splitting and combining preserve damage; undivided F19E vessel stays valid; references not ledgers; spacecraft adds no class, speed or drive; weapons use existing profiles, exceptions need the owner; routine navigation needs no roll; module off means F12B and F19E unchanged.

## 4. Judgments for Atlas

J1 (collision compares the struck section's Hull), J2 (response round per occurrence and per section), J3 (a game states a sectioned vessel's crew). Module row E12-VESSEL added beside E12-COMBAT (the readiness note proposed a row of this kind).

## 5. Results and remaining gates

Results: see the read-back note. Unresolved findings: none known. Remaining gates: Atlas's independent verification and owner acceptance of E12-Mc, then E13-M1 releases. SUP-2b is implemented separately. Waves 8 to 10 not started.

## 6. Read-back (self-verification)

Fresh clone of `main` at `003182d`: 39 of 39 E12-Mc scripted checks passed (decision and clarification coverage, 12-cell module row, 46 templates and inventory counts, MI-064 in both tables, CAN-089, CH-0072, DL-0084, CM-0060, archive SHA-256 recomputation, "not accepted" banner, E12-Ma sections 9 and 14 untouched); the 16 targeted correction checks and the 51-check acceptance regression passed; 0 broken links in 179 Development, Rules, Templates, Game Master, archive and evidence files except one pre-existing relative link inside the verbatim archive file `Blackbox Superseded Passages.md`. Self-verification only.

## 7. Owner acceptance (2026-12-25, CF-292)

Atlas's independent substantive verification passed and the owner formally accepted E12-Mc at accepted baseline `2b464e4`, including judgments J1 to J3. Sections 1 to 6 are preserved as the historical record. The parent VEHICLE-RECORD Hull field is inapplicable for sectioned vessels. Self-verification, independent verification and acceptance remain distinct; calibration, human playtesting, paper-play usability and final release acceptance are outstanding.
