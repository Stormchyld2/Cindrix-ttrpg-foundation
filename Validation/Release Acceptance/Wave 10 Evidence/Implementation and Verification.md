# Wave 10 (E18-M2): Implementation and Verification

**Status.** E18-M2 is implemented and **self-verified** on 2026-12-25 (CH-0079, DL-0091, CM-0067). **Self-verification is not independent verification and is not owner acceptance.** Independent verification (Atlas) and owner acceptance are outstanding; nothing is accepted. Human playtesting, calibration, paper-play usability and release acceptance are not complete. Baseline: `a7cad3d` (acceptance record CF-294).

## 1. Decision and clarification coverage

| Decision | CF | Implemented in [Campaign Management](../../../Game%20Master/Campaign%20Management.md) |
|---|---|---|
| E18-M2-D01 arc as a GM record tied to F24, U20, Session Zero; no sequence, points, currency or length; UPT and clocks only for real processes | CF-268 | E18.8 to E18.10, E18.13 |
| E18-M2-D02 four descriptive patterns, each with a worked example; the three-genre location; E18-M1 records; rewards as assets; no catalogue | CF-269 | E18.11, E18.12, E18.13 |
| Clarification 33 circumstances and consequences, not predetermined actions; world events and clocks continue; players may abandon, change allegiance, negotiate; patterns optional | CF-256 | E18.9 rules 2 to 5; E18.11; tests 1 to 3, 6 |

Preserved: unrestricted player agency; no advancement currency, campaign score, mandatory arc length, new subsystem or numerical scale; genre neutrality; minimal bookkeeping; paper first; theater of the mind.

## 2. Changed files

New: Campaign Management sections E18.8 to E18.18 (including four patterns with worked examples: Salt Mine of Harren, Harbor Festival, Cold Relay, Vanished Charter; the signal station in three genres); template ARC-RECORD (50 templates). Changed: Campaign Management (E18-M1 status pointer and open item), LOCATION (one optional line), Game Master README, Optional Rules (E18-LOC), Template Inventory, MI-068, CAN-093, registers, Roadmap. Superseded text: [E18-M2 Implementation](../../../Archive/Superseded%20Material/E18-M2%20Implementation.md).

## 3. Scenario tests

The twelve tests of E18.16 (arc with no sequence, points, currency, score or length; no required player choice; independent world events as F24 lines; UPT only for real work or escalating processes; deprivation not duplicated; four optional patterns with worked examples and E18-M1 records; route test and independent clues; one location form in three genres; rewards as assets; Session Zero decides; one authoritative state; module off unchanged).

## 4. Judgments for Atlas

J1 (three-genre requirement met by E18.2.2 plus the signal station), J2 (dated lines are never trackers), J3 ("[game value]" placeholders in examples), J4 (new ARC-RECORD template; the imported Adventure or Scenario template left unchanged).

## 5. Results and remaining gates

Results: see the read-back note. Unresolved findings: none known. This is the last implementation wave: the final expansion verification and owner acceptance gate follows. The final integration pass and FEX-35 to FEX-40 remain and are not started here; the obligations inventory is prepared separately.

## 6. Read-back (self-verification)

Fresh clone of `main` at `f909469`: 57 of 57 E18-M2 scripted checks passed (decision and clarification coverage, the four patterns with worked examples, the three-genre location, no point, currency, score or length, 12-cell E18-LOC row, 50 templates and inventory counts, MI-068 in both tables, CAN-093, CH-0079, DL-0091, CM-0067, CF-294, archive SHA-256 recomputation, E17-M2 acceptance present); the 51-check acceptance regression passed in the working tree; 0 broken links in 192 files except one pre-existing relative link inside the verbatim archive file `Blackbox Superseded Passages.md`. Self-verification only.

## 7. Owner acceptance (2026-12-25, CF-295)

Atlas's independent substantive verification passed and the owner formally accepted E18-M2 at accepted baseline `dae6ccf`, including judgments J1 to J4. Sections 1 to 6 are the historical record. Calibration, human playtesting, paper-play usability and final release acceptance are outstanding. This completes the planned mechanical expansion; it is not v1.0 certification.
