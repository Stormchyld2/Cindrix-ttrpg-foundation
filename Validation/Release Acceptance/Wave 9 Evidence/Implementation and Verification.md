# Wave 9 (E17-M2): Implementation and Verification

**Status.** E17-M2 is implemented and **self-verified** on 2026-12-25 (CH-0077, DL-0089, CM-0065). **Self-verification is not independent verification and is not owner acceptance.** Independent verification (Atlas) and owner acceptance are outstanding; nothing is accepted. Human playtesting, calibration, paper-play usability and release acceptance are not complete. Baseline: `7eacb10` (acceptance record CF-293).

## 1. Decision and clarification coverage

| Decision | CF | Implemented in [Game Master Rules](../../../Game%20Master/Game%20Master%20Rules.md) E17.9 |
|---|---|---|
| E17-M2-D01 one consolidated check, descriptive prompts, defects as targeted amendments | CF-266 | Sections 1, 3, 4, 5 |
| E17-M2-D02 GM-02A unchanged; further examples of existing flags; forces and groups outside the budget | CF-267 | Section 2 |
| Clarification 32 five words; historical Grave provision presented as Severe; GM-02A optional inside calibrated scope; no universal challenge rating | CF-256 | Sections 1 and 2; scenario tests 1 to 6; GM-02A sentence parenthetical |

Preserved: the five bands; contextual assessment; the GM-02A calculation and examples; existing material-disadvantage provision; observable warning, circumstances, resources and exits; calibration restrictions for forces and groups; no Condition Rating, scale, mandatory calculation or modifier; no change to any accepted mechanic.

## 2. Check grid (milestone by milestone)

Each row was read for observable cues, context and exits, and for conflict with the five words, the warning duty and GM-02A. Result for every row: **no genuine conflict; capability file not edited.**

| Family and milestones | Result |
|---|---|
| Abilities and Talents (E03), Classes and Specializations (E02) | Prompted; no conflict |
| Species and Physiology (E01) | Prompted through Abilities and records; no conflict |
| Magic (E04), Rituals and Enchantment (E05), Divine and Supernatural (E06) | Prompted; no conflict |
| Psychic Abilities (E07) | Prompted; contact and safeguards preserved |
| Summoning and Transformation (E08) | Prompted; command limit and termination preserved |
| Alchemy, Curses and Corruption (E09) | Prompted; "no practical treatment" is the existing flag |
| NPCs and creatures (E10), Mounts and Companions (E11) | Prompted; groups and forces outside the budget |
| Environment Profiles (E12-Mb), Mounted and Vehicle Combat (E12-Ma), Large Vessels and Spacecraft (E12-Mc) | Prompted; response round of disabled vehicles preserved |
| Mass Conflict and Sieges (E13-M1) | Forces described, never weighted |
| Technology (E14), Augmentation (E15), Equipment Design (E16) | Prompted; depleted is not broken, no automatic healing preserved |
| Encounter and threat (E17-M1), Adventure design (E18-M1) | Unchanged; E17-M1 mapping retained |
| Supplementary SUP-1 to SUP-5 (social, institutional, information, enterprise, personal life, dreams, husbandry) | Prompted; Social Interaction "Grave" is an offense severity, not a threat word |

Targeted search of Rules and Mechanics, Game Master and Templates for "Condition Rating", "challenge rating", "threat rating": only retirement and prohibition statements found (Resolution N-011, Game Foundations, E17.7).

## 3. Changed files

Game Master Rules (E17.9 added; two sentences and one open-item row replaced; archived), ENCOUNTER template (one prompt line), NPCs (one pointer paragraph), Optional Rules (E17-THREAT and E14-E18 rows), MI-067, CAN-092, registers, Roadmap. No template added (templates remain 49). Superseded text: [E17-M2 Implementation](../../../Archive/Superseded%20Material/E17-M2%20Implementation.md).

## 4. Judgments for Atlas

J1 (parenthetical presentation of the Grave provision), J2 (capability prompts as one table, not edits to capability files), J3 (Social Interaction "Grave" left unchanged).

## 5. Results and remaining gates

Results: see the read-back note. Unresolved findings: none known. Gates: Atlas's independent verification and owner acceptance of E17-M2, then E18-M2 (Wave 10) releases; Wave 10 is not started.

## 6. Read-back (self-verification)

Fresh clone of `main` at `dd1b1c4`: 36 of 36 E17-M2 scripted checks passed (decision and clarification coverage, five words, Grave presented as Severe, GM-02A formula and example intact, no new number or rating, 49 templates, 12-cell E17-THREAT row, MI-067 in both tables, CAN-092, CH-0077, DL-0089, CM-0065, archive SHA-256 recomputation, E18-M2 not implemented, CF-293 acceptance and the three editorial clarifications present); the 51-check acceptance regression passed in the working tree; 0 broken links in 190 files except one pre-existing relative link inside the verbatim archive file `Blackbox Superseded Passages.md`. Self-verification only.

## 7. Owner acceptance (2026-12-25, CF-294)

Atlas's independent substantive verification passed without findings requiring remediation and the owner formally accepted E17-M2 at accepted baseline `0c101af`, including judgments J1 to J3. Sections 1 to 6 are the historical record. The three Wave 8 and SUP-2b editorial corrections were independently verified. Calibration, human playtesting, paper-play usability and final release acceptance are outstanding.
