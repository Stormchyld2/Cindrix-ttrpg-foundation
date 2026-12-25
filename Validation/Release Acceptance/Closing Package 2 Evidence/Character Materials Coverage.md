# Closing Package 2: Character Materials Coverage

**Self-verification only. Not independent verification and not owner acceptance.** Closing Package 2 (Phase 4), CF-305. This records the printable character sheets, supporting records, module add-on sheets, field map and pregenerated-character record template built in `Characters/`. No mechanic, value or rule was created; every field label traces to an owning rule section ([Field Map](../../../Characters/Character%20Sheets/Field%20Map.md)).

## 1. Inventory

All under `Characters/Character Sheets/` unless stated.

| Group | Files |
|---|---|
| Core sheet (5 logical pages) | Core Sheet Page 1 - Primary Character Sheet; Page 2 - Competencies and Advancement; Page 3 - Equipment and Combat; Page 4 - Finances and Resources; Page 5 - Character Dossier |
| Supporting records | Supplementary Condition Records (injury, illness, stress event, dependence F14B, survival/supply, encounter, UPT tracker); Development Ledger and Credential Record; Party Record |
| Module add-on sheets (12) | Abilities Talents and Classes; Magic and Spellcasting; Rituals and Enchantment; Divine and Supernatural; Psychic Abilities; Summoning and Transformation; Alchemy Curses and Corruption; Technology and Augmentation; Companions and Mounts; Species Profile; Belief Membership and Obligations; Followers and Helpers |
| Map | Field Map (123 field groups) |
| Pregenerated | `Characters/Pre-generated Characters/Pregenerated Character Record Template.md` (blank structure, 14-check validation checklist, evidence-not-performed table) |
| Indexes updated | `Characters/README.md`, `Characters/Character Sheets/README.md` (contents, assembly by configuration, layout status), `Characters/Pre-generated Characters/README.md` |

## 2. Coverage against the directive

| Requirement | Result |
|---|---|
| Five core pages as printable forms, with field labels to owning rule, units, permanent/temporary/current, derived formulas and update triggers, RD-027 | Built. Eight derived formulas copied from the Character Creation reconciliation and compared character-for-character with the rule text. |
| Module add-ons carry only fields the owning rules define; nonmagical character never navigates spellcasting | Built. The Assembly section of the Character Sheets README shows the nonmagical configuration as core sheet only. |
| Supporting records only where a rule defines them | Built. No separate "status record" invented (finding 5). |
| Pregenerated record template with validation checklist; no actual pregens | Built. No character, attribute value or build was created. |
| Field-to-rule map and verification | 123 field groups, 0 left to review (self-verification). |
| Link verification | Throwaway audit script (outside repo): 0 broken links or anchors; no link to a non-Shared or non-Approved/Provisional/Mixed index row. 90 anchored links in sheets: 75 map to index rows, 15 point to module "Records and sheets" sections that are not separate index rows. |
| Production standard (header block, [PROVISIONAL] labels, no Proposed/Superseded, no GM-only content in Player/Shared aids, no new identifier series) | Applied. GM-03/GM-04 citations replaced by Shared F13/F14 text. |

## 3. Checks performed

1. Link and anchor audit over `Characters/` (result above).
2. Field-map verification: formula and number strings normalized and compared between sheet text and rule text; other rows verified by reading the section. The author is the verifier.
3. Digital render check (Markdown to HTML to Chromium PDF, US Letter, 0.5 in margins): no horizontal table overflow after tables of 11 or more columns were split into two stacked tables; landscape page viewed for one module sheet and readable.

## 4. Findings

1. Character Creation 7.1.16 states the current rules revision date as 2026-12-25 but its parenthetical names 2026-12-24 (CF-168) as the last mechanical change. Sheets say "copy the date stated in 7.1.16" and assert no date. Owner or editor to reconcile.
2. The Rule-Level Index has no rows for module "Records and sheets" sections, which carry the operative recording requirements. Classification is inherited from the file-level rows (Approved).
3. GM-03 hosts player-useful recovery and reassessment tables classified GM audience. Sheets cite F13 Recovery (Shared) instead; values are consistent.
4. Slot bases, CDR threshold bonuses, personal competency budget, lifestyle costs and starting funds are campaign-configuration values the Foundation does not supply. Fields are left blank.
5. No rule defines a printed "character status record" as such; status appears only through the Supplementary Condition Records using rule-defined fields.
6. Pregenerated characters were not created. They need game content, independent recalculation and a human onboarding test.
7. Layout: the Markdown masters are not one printed page per logical sheet page. Approximate printed pages in portrait (measured before table splitting): Page 1 about 6, Page 2 about 4, Page 3 about 4, Page 4 about 3, Page 5 about 4. Wide-table sheets suit landscape. Final one-page layout, PDF and fillable forms remain open, as the Character Sheets document already states.
8. Combat items that are unresolved or Mixed (for example F23A working procedure, head-piece (P) rule) are labeled [PROVISIONAL] on the sheets.

## 5. Limitations

No physical print, insertion, hole-punch, readability or user accessibility test was performed. No playtest, no calibration, and no independent verification was performed. Nothing here claims otherwise. Closing Package 2 independent verification and owner acceptance remain open.
