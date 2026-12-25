# Wave 6, SUP-4b and SUP-5: Implementation and Verification

**Status.** Implemented and **self-verified** on 2026-12-25 (CH-0069, DL-0081, CM-0057). **Self-verification is not independent verification and is not owner acceptance.** Independent verification (Atlas) and owner acceptance are outstanding. **Nothing here is accepted.** Human playtesting, calibration, paper-play usability and release acceptance are not complete. Baseline before this work: `960aa0d` (acceptance record CF-290; accepted baseline of Wave 5 and SUP-1, SUP-2a, SUP-3, SUP-4a is `e0c5ca6`).

## 1. Decision-to-implementation mapping

| Decision | Implemented in | Binding clarifications and notes |
|---|---|---|
| E12-Ma-D01 (starting values; Decision 15) | [Mounted and Vehicle Combat](../../../Rules%20and%20Mechanics/Mounted%20and%20Vehicle%20Combat.md) section 3 | F19A values restated as working values, effective on acceptance |
| E12-Ma-D02 rider and mount | same, section 4 | 23 |
| E12-Ma-D03 no charge bonus | section 5 | |
| E12-Ma-D04 falls and thrown riders | section 6 | 24 |
| E12-Ma-D05 crews and stations | section 7 | 25 |
| E12-Ma-D06 boarding and pursuit | section 8 | 26 |
| E12-Ma-D07 disabled vehicles | section 9 | 27 |
| E16-M2-D01 several advanced properties | [Equipment Design](../../../Rules%20and%20Mechanics/Equipment%20Design.md) section 16 | 13, 16 |
| E16-M2-D02 modification | section 17 | 13, 16 |
| E16-M2-D03 materials | section 18 | |
| E16-M2-D04 applied substances | section 19 | 28 |
| SUP4b-D01 (CF-286) lifepath | [Lifepath](../../../Rules%20and%20Mechanics/Lifepath.md) | 38 |
| SUP5-D01 (CF-287) dreams | [Dreams and Altered States](../../../Rules%20and%20Mechanics/Dreams%20and%20Altered%20States.md) | E14-M2 contract, clarification 20 |
| SUP5-D02 (CF-288) husbandry | [Animal Husbandry](../../../Rules%20and%20Mechanics/Animal%20Husbandry.md) | 39 |

## 2. Changed authoritative files and templates

New: Mounted and Vehicle Combat, Lifepath, Dreams and Altered States, Animal Husbandry; templates VEHICLE-RECORD, ADVANCED-ITEM, LIFEPATH-TABLE, HUSBANDRY-RECORD (45 templates in total). Changed: Equipment Design (banner, open items, Part 2 sections 14 to 25), Optional Rules (rows E12-COMBAT, E16-EQUIP, E14-E18, new SUP4B-LIFEPATH, SUP5-DREAM, SUP5-HUSBANDRY), Personal Life (status banner and acceptance dependency), Environment Profiles item 4, SCENE-CONTRACT template (altered-state prompts), README files, Template Inventory, MI-059 to MI-063, CAN-084 to CAN-088, Change, Development, Master, Development Registers and Roadmap.

## 3. Archived material

[Wave 6, SUP-4b and SUP-5 Implementation](../../../Archive/Superseded%20Material/Wave%206%2C%20SUP-4b%20and%20SUP-5%20Implementation.md): every replaced passage, original verbatim with SHA-256 and the active replacement. Nothing was deleted.

## 4. Scenario tests (desk, paper)

1. A rider at a gallop attacks: working value as in F19A; at walk or trot: none; against the mount: +10; stated as working values only (D01).
2. A mounted charge gains no bonus (D03). A thrown rider takes the existing Low profile and height bands; no mounted fall table (D04).
3. A rider and a mount are two individuals; movement is counted once (D02).
4. A crew member holds one station and gains no extra action (D05). Boarding and pursuit reuse existing procedures (D06). A disabled vehicle lasts at least one round, with no automatic death or countdown (D07).
5. An item with enchantment, device and power source: each valued separately, then one collective review; cap of 3 holds; no tier or number; a failing item is unavailable until an owner exception (E16-M2-D01).
6. A modification does not reset condition, repair, replenish or remove a curse (D02). A material gives no bonus (D03). A poisoned weapon delivers ordinary harm plus a separate exposure; a second application replaces the first (D04, clarification 28).
7. A lifepath outcome is declined without cost; the 350 total, budgets and prerequisites are unchanged; no new die (SUP4b).
8. A dream needs no check; a contract gives no second Health pool; a lasting effect without an approved affliction profile does nothing (SUP5-D01).
9. A breeding project cannot accelerate gestation, maturation or recovery; offspring and yields are recorded once; a herd animal that becomes a companion is counted once (SUP5-D02, clarification 39).
10. With each module off: no step, table or record is required.

## 5. Scripted checks

`verify_w6.py`: decision and clarification coverage, 12-cell module rows, 45 templates and inventory counts, MI-059 to MI-063 (both tables), CAN-084 to CAN-088, CH-0069, DL-0081, CM-0057, archive SHA-256 recomputation, "not accepted" banners, SUP-2b not implemented; plus a link check over the changed files. Results are recorded in section 7.

## 6. Judgments flagged for Atlas

E12-Ma J1 to J3 and E16-M2 J1 to J3 (Mounted and Vehicle Combat section 15; Equipment Design section 24); Lifepath J1 to J3 (placement in the concept and history stages; no number set; over-budget suggestion becomes description); Dreams J1 and J2; Husbandry J1 and J2 (failed project costs only the keeper; biological clock follows the F11 clock). Template count 45 (29 newly completed).

## 7. Results and remaining gates

Results: see the read-back note below. **Unresolved findings:** none known. **Remaining gates:** Atlas's independent verification and owner acceptance of E12-Ma, E16-M2, SUP-4b and SUP-5; SUP-2b waits for E16-M2 acceptance; Waves 7 to 10 (E12-Mc, E13-M1, E17-M2, E18-M2) are dependency-gated and not started. Human playtesting, calibration and paper-play usability remain outstanding.

## 8. Read-back (self-verification)

Fresh clone of `main` at `a715bdc` (implementation commit): 74 of 74 scripted checks passed; 0 broken links across 151 Development, Rules, Templates, Game Master, archive-index and evidence files; the 51-check acceptance regression passed in the working tree. This is self-verification only. Two pre-existing anchor warnings in the IS-006 evidence file were already present and are outside this work.

## 9. Targeted corrections (owner message 2026-12-25 01:45Z, CH-0070)

Atlas passed SUP-4b and found four issues at `0d87ae0`; all four corrected in one cycle (self-verification only):

| Finding | Corrected passage | Interfaces |
|---|---|---|
| W6-V01 | Mounted and Vehicle Combat section 9 rule 3, section 14 exception 4, example 5, scenario test 6 | F12B, F19C, E12-Mb |
| W6-V02 | Equipment Design section 19 rule 6 | Alchemy, Curses and Corruption (substance record), Combat cap of 3 |
| SUP5-V01 | Dreams and Altered States section 4 rule 4, example 3, scenario test 5 | Technology section 12, Psychology section 8 |
| SUP5-V02 | Animal Husbandry section 2, scenario test 1, SUP5-HUSBANDRY row, HUSBANDRY-RECORD template | Agriculture, Mounts and Companions section 6, UPT |

Superseded passages: [Wave 6 and SUP-5 Corrections](../../../Archive/Superseded%20Material/Wave%206%20and%20SUP-5%20Corrections.md) (12 entries, SHA-256). Targeted scenario checks (script `verify_w6c.py`) and the regression are recorded below in the read-back. Wave 7, SUP-2b and Wave 8 were not implemented.

Read-back of corrections: fresh clone at `2778784`: 16 of 16 targeted checks, 74 of 74 Wave 6 checks, 51 of 51 acceptance regression (working tree); 0 broken links in the changed rule, template, register and evidence files (one pre-existing relative link inside a verbatim archive file, `Blackbox Superseded Passages.md`, is unchanged and out of scope). Self-verification only.

## 10. Owner acceptance (2026-12-25, CF-291)

Atlas confirmed closure of W6-V01, W6-V02, SUP5-V01 and SUP5-V02, and the owner formally accepted **E12-Ma, E16-M2, SUP-4b and SUP-5** at accepted baseline `4357b84`. Development Plan Decision 15 takes effect: the F19A mounted combat values are working values subject to playtesting and calibration. **Supersession of historical wording.** Sections 1 to 8 are preserved as the historical record of the implementation. Where they differ from sections 9 and 10, these govern: scenario tests 4 and 8 of section 4 are superseded as follows. Test 4 (disabled vehicle): disablement alone never causes automatic occupant death; immediate collision, impact and destruction harm resolves normally; surviving occupants receive at least one round before a subsequent developing hazard completes, with no immunity and no tracker. Test 8 (altered state): a persistent affliction needs an owner-approved profile only when newly introduced; information, memories and existing consequences persist as the contract and approved rules state; entering or leaving never heals or resets. Self-verification, independent verification and acceptance remain distinct. Human playtesting, calibration, paper-play usability and final release acceptance are outstanding.
