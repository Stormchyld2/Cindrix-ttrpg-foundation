# Pregenerated Character Record Template

```
Aid: Pregenerated Character Record Template | Kind: template (structure and validation checklist; contains NO character)
Audience: Shared (the character record is Player-facing; the validation block is for the GM and designer)
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-004 Character Creation (F07.1 stages 7.1.1 to 7.1.17; F07.10 validation; canonical reconciliation; 7.1.16 finalization); CAN-003 Attributes (F07.2); CAN-006 Competencies; CAN-015 Inventory Rules; RD-026 (progressive onboarding, items 4 and 10)
Modules required: none
Status classes shown: Approved | Provisional ([PROVISIONAL])
This aid is derived. It is not rules authority. Field sources: see the Field Map.
```

**This file is a blank structure. The Foundation holds no pregenerated character and this package creates none.** A pregenerated character is **game-specific content**: its occupation or class, species, catalogue items, funds, competencies and attribute assignments come from one derived game's own catalogues and approvals. Creating it here would mean inventing attribute values, occupations and catalogue entries, which the Foundation does not supply (CF-016; [Characters README](../README.md)). The 17 inherited reference characters are retained only in historical Git and are not Foundation or default characters ([Archive](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Pregenerated%20Characters/README.md)).

A pregenerated character follows **exactly the same creation rules as any character** (Character Creation canonical reconciliation: "Pregens follow the same rules. Printed character creation uses the same canonical rules"). There are **no special beginner bonuses, automatic successes or alternative advancement** (RD-026 item 10).

## 1. Record (one per pregenerated character; complete in a derived game)

| Field | Entry |
|---|---|
| Derived game, ruleset version (rules revision date YYYY-MM-DD) and campaign profile | |
| Pregenerated character ID and name; intended role in the quick-start (a description only; no mechanical effect) | |
| Creation configuration used (preset, optional modules enabled; a quick-start may use a deliberately restricted profile: state it and how full play differs) | |
| Attribute generation method (exactly one: ☐ point allocation ☐ Standard Array ☐ Random Generation), with the full ledger: generated 345, primary award, age trade | See the [Creation Worksheet](../Character%20Creation%20Worksheet.md) section 2 |
| Primary occupation and O-ID (or class / classless / hybrid pathway); secondary backgrounds if any | |
| Final Base attributes (total 350 at creation; each 15 plus award through 80) | STR ___ CON ___ DEX ___ INT ___ PER ___ WIL ___ PRE ___ |
| Skill allocation (occupational 100; personal 100; caps) | On the filled Core Sheet Page 1 |
| Competencies, levels, specializations, CDR, slots | On the filled Core Sheet Page 2 |
| Starting resources: funds entered once; kit | On the filled Core Sheet Pages 3 and 4 |
| Personal dossier prompts (two or three answers) | On the filled Core Sheet Page 5 |
| Module sheets in use | |
| Completed Character Creation Worksheet reference | |

## 2. Validation checklist (run in this order; F07.10; every line must pass before the character is finalized)

| # | Check | Pass | Finding and correction |
|---|---|---|---|
| 1 | Ruleset and campaign configuration recorded | ☐ | |
| 2 | Identifiers valid (occupation, competency, equipment) | ☐ | |
| 3 | Primary and secondary backgrounds valid | ☐ | |
| 4 | Attribute ledger: exactly 350 after the one primary award; each score inside creation limits (15 plus award through 80) after the age trade | ☐ | |
| 5 | Derived statistics recalculated from effective attributes with the printed formulas (Health, stamina, resilience, initiative and IM, movement, recovery, carry) | ☐ | |
| 6 | Skill bases = floor(Base ÷ 2) | ☐ | |
| 7 | Occupational and personal skill allocations and caps (starting ceiling 85) | ☐ | |
| 8 | Competency grants and purchases (prerequisites, merge duplicates at highest level, personal budget spent and unspent expires, CDR) | ☐ | |
| 9 | Specializations and qualifications | ☐ | |
| 10 | Starting resources (funds entered once; no duplicate kit; no kit deducted from funds) | ☐ | |
| 11 | Background claims consistent with the record | ☐ | |
| 12 | Authorized exceptions listed with rule affected, GM and date | ☐ | |
| 13 | Module fields present for each enabled module; none for disabled modules | ☐ | |
| 14 | No GM-only information on the player-facing record | ☐ | |

Checks 13 and 14 are not part of F07.10: they apply the module-sheet contract of the [Universal Character Sheet Architecture](../Universal%20Character%20Sheet%20Architecture.md) section 3 and the player/GM visibility rule of its section 5.

## 3. Evidence required before the character is used for onboarding or published (not performed here)

| Evidence | Status in this package |
|---|---|
| Independent recalculation of every number from the rules by someone other than the author | Not performed (no character exists) |
| Worked example outcomes in the quick-start match the current approved rules (RD-026 item 10) | Not performed |
| New-player test: can a new player identify the relevant sheet fields, resolve an ordinary task and understand a consequence without excessive rule searches (RD-026) | Human onboarding test required; not performed |
