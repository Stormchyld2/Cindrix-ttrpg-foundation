# Rules Reference Coverage — Part B1

Aid: Rules Reference coverage record, part B1 (fork RR-B1)
Kind: Validation evidence (implementation self-check; not independent verification)
Audience: Maintainers and verifiers (not a player aid)
Foundation baseline: Phase 4 Production Standard (Templates/PHASE-4-PRODUCTION-STANDARD.md)
Aid revision: CP2-1 (2026-12-25)
Controlling rules: Canon Rule-Level Index rows for the 19 scope files below
Status: Written by the sheet author. Counts are the author's own. The independent verification and owner acceptance gate of Closing Package 2 has not been performed.

This record is derived. It is not rules authority.

## 1. Result

Every one of the 668 Rule-Level Index rows of the 19 scope files has a disposition. Sheets are in `Player Resources/Player Reference Material/Rules Reference/` (13 files, `B1-*.md`).

| Disposition | Rows |
|---|---|
| included (content shown, [PROVISIONAL] where the Index says Provisional) | 518 |
| pointer-only (structure shown, table or list left in the source) | 19 |
| excluded (reason given per row) | 131 |
| **Total indexed rows** | **668** |

| Source file | CAN id | Sheet | Rows | included | pointer-only | excluded |
|---|---|---|---|---|---|---|
| Combat | CAN-005 | B1-Combat.md | 39 | 33 | 1 | 5 |
| Injuries and Recovery | CAN-014 | B1-Injuries-Recovery-Disease.md | 38 | 33 | 0 | 5 |
| Disease | CAN-010 | B1-Injuries-Recovery-Disease.md | 15 | 12 | 0 | 3 |
| Survival | CAN-026 | B1-Survival.md | 69 | 39 | 0 | 30 |
| Travel and Environment | CAN-028 | B1-Travel-Environment.md | 69 | 63 | 0 | 6 |
| Resource Depletion and Availability | CAN-095 | B1-Resource-Depletion-Availability.md | 19 | 19 | 0 | 0 |
| Resource Availability Reference Tables | CAN-096 | B1-Resource-Depletion-Availability.md | 9 | 2 | 7 | 0 |
| Environment Profiles | CAN-075 | B1-Environment-Profiles.md | 8 | 8 | 0 | 0 |
| Equipment Design | CAN-062 | B1-Equipment-Design-Catalogues.md | 17 | 17 | 0 | 0 |
| Catalogue Interfaces | CAN-098 | B1-Equipment-Design-Catalogues.md | 12 | 11 | 1 | 0 |
| Crafting | CAN-009 | B1-Crafting.md | 51 | 30 | 2 | 19 |
| Construction | CAN-008 | B1-Construction.md | 61 | 44 | 2 | 15 |
| Agriculture | CAN-002 | B1-Agriculture-Husbandry.md | 51 | 41 | 2 | 8 |
| Animal Husbandry | CAN-088 | B1-Agriculture-Husbandry.md | 6 | 5 | 0 | 1 |
| Property and Facilities | CAN-021 | B1-Property-Facilities.md | 82 | 71 | 2 | 9 |
| Economics and Trade | CAN-011 | B1-Economics-Trade.md | 96 | 64 | 2 | 30 |
| Mounted and Vehicle Combat | CAN-084 | B1-Mounted-Vehicle-Vessels-Mass.md | 11 | 11 | 0 | 0 |
| Large Vessels and Spacecraft | CAN-089 | B1-Mounted-Vehicle-Vessels-Mass.md | 7 | 7 | 0 | 0 |
| Mass Conflict and Sieges | CAN-091 | B1-Mounted-Vehicle-Vessels-Mass.md | 8 | 8 | 0 | 0 |

Row numbers below count the Index rows of each file in order. A row is the section named; its status is the Index status. "Included" means the section's operative rules and values appear in the sheet, with sub-passages listed in the sheet's own "Not shown" section where a sub-passage is excluded. Wrapper, scope and cross-reference rows (for example "Cross-system application", "Related authority") are marked included only where their operative content is folded into the topic sheets.

Rules applied to every row: an Index audience of GM is excluded as "GM-only, covered by RR-B3"; an Index status of Proposed is excluded; Provisional rows are shown with the **[PROVISIONAL]** label. No Index row of status Superseded or Unresolved occurs in these files.

## 1A. Context-level verification (rejection-correction round, fork VB1)

Status: author-side check by a worker fork. Not independent verification; no closure is certified. Digital reading only.

**Method.** (1) Windowed numeric/context check of every aid line in the 13 `B1-*.md` files: each line's numbers must all appear within a three-line window of a cited source with at least two shared words; lines that failed were triaged by hand. (2) Table-row matching of aid tables to source tables. (3) Re-derivation of the status of every cited anchor against the rebuilt Rule-Level Index (14 linked non-Approved rows, all Mixed; Provisional provisions handled as [PROVISIONAL], Proposed and Superseded excluded). (4) Manual in-context reading of about 25 flagged or high-risk passages: Survival sections 3-4 (B05/U21-D12 formulas), Combat resolution and conditions, Construction tables, Property F22F, Economics F18C, Injuries recovery and falls, the Travel same-route example, Mounted and mass conflict lines.

**Limits (stated honestly).** A full cell-by-cell manual reading of every claim in all 13 files was NOT completed. Not manually verified in context (automated check passed or was triaged as range-format or prose artifacts only): Agriculture lines 29, 49, 58, 77, 82, 87; Construction 33, 55, 76, 105, 108, 124, 126, 128; Crafting; Resource Depletion 79, 107; Property 57, 65, 81, 109, 137-146; Travel 84; Equipment Design 78; Mounted 35, 44, 52, 55, 58, 75; Injuries line 27 and 100-125 beyond rows grepped. The 668 per-row dispositions below were not re-derived row by row after the index rebuild (1,985 rows). The numeric checks establish that the numbers appear in context, not that the reading is correct.

**Errors found and fixed in the aids (before / after).**

| # | File | Before | After |
|---|---|---|---|
| 1 | B1-Economics-Trade | Scarcity paragraph and a "[PROVISIONAL, not mandatory] Purchase and rationing limits" paragraph; an incomplete "see the owning file" example | Scarcity rewritten as Approved working price factors (U21-D11) with the 4,999-cent validation example; limits paragraph replaced by "not shown" (F18C sections 3 and 4 are Proposed, not used); limits references removed from the disrupted-market and resupply bullets; section 12 and status line updated |
| 2 | B1-Combat | Signed margin not defined; standard actions list absent | Row "4 Roll" defines the margin (T - r; larger wins; equal ties; failing side does not win) with link to Resolution#before-the-roll; new "Standard actions" subsection (Help, Take cover, Use item, Operate or interact; Aim, dedicated Hide, Hunker down, Ready, Delay and the special surprise procedure listed as not active per Decision F, CF-295) |
| 3 | B1-Survival | Superseded-wording bullet stale after R-4 | Only the shortcut without counted-day thresholds is superseded (matches clarified source) |
| 4 | B1-Property-Facilities | Utility table cells classified inconsistently with U17-28 | Every cell restates the Approved U17-28 text; no cell found beyond it; reading flagged for independent verification or owner confirmation |
| 5 | B1-Equipment-Design-Catalogues | Sections 10 and 20 records and sheets not shown | "Records and sheets (sections 10 and 20)" bullet added |
| 6 | B1-Agriculture-Husbandry | Animal Husbandry section 5 not shown | "Records and sheets (Animal Husbandry 5)" paragraph added |

Link and anchor re-check after edits: 185 relative links in the B1 files, 0 broken.

**Findings for the maintainer (rule text and records; no rule file or index was edited).**

- F-B1-01 (Survival superseded wording): resolved in the aid by R-4.
- F-B1-02, F-B1-03, F-B1-04 (F20A 5a, F20D, F18B status): re-check against the rebuilt index: F20A 5a now Approved; F20D Provisional; F18B Mixed. Aid labels follow these.
- F-B1-05 (revised): Property utility table. The Approved text restates no cell-level requirement beyond U17-28. This refines the Closing Package 1 acceptance record's statement that no cell is separately approved. Awaits independent verification or owner confirmation.
- F-B1-06: DR-20 (2026-12-09) classified F18C limits "Provisional, not mandatory"; U21-D11 (2026-12-24) classifies them "Proposed, not used". The aid follows the later decision and excludes them. Rule-text inconsistency: Economics and Trade.md line 447 still says category limits apply at Limited or worse.
- F-B1-07: Signed margin definition (R-7): resolved by owner confirmation M = T − r (2026-12-25, CF-307); the NPC text now uses the same definition.

## 2. Findings (exact issues only)

- **F-B1-01 Survival.** Source "Abstract consumption" states the former flat five-stamina shortcut is superseded, while "Current deprivation reference" restates a flat 5 stamina per unmet category per day. The sheet follows the current deprivation reference. A source clarification is needed.
- **F-B1-02 Agriculture.** F20A section 5a is headed "(PROPOSED)" but the Index status is Approved and the F20A status text lists the nine staples as approved references. The sheet shows the nine staples as approved.
- **F-B1-03 Agriculture.** F20D heading says "Proposed (P), not canonical", while U17-16 and the Index treat the approved subrules as approved with an overall provisional status. The sheet shows the household cycle as [PROVISIONAL].
- **F-B1-04 Economics.** F18B is Approved in the Index, but its own status says the numerical defaults are proposed working defaults pending ratification. The sheet shows the procedure and omits the numeric defaults.
- **F-B1-05 Property.** CF-305 classifies the F22F utility need table (universal utility dependency procedures Approved; separately approved function-specific requirements Approved; remaining requirements Provisional) but cites no individual cells. The sheet shows the table as [PROVISIONAL] and notes that U17-28 text says a clinic and food need water and sanitation. Cell-level classification needs confirmation.

Notes (not defects):
- N-B1-01 Index gaps: Equipment Design sections 10-13 and 20-25 (records, examples, scenario tests, open items, interfaces, acceptance) and Animal Husbandry sections 5-7 have no Index rows; they are not covered here.
- N-B1-02 Equipment Design sections 4, 6, 8 and 15 are Mixed only because of the words "unapproved" or "proposed" in prohibitions; the sheet shows them as rules.
- N-B1-03 Combat: the engaged-range vehicle attack and special surprise, Delay/Ready are Proposed and not shown.
- N-B1-04 Resource Availability Reference Tables: all rows are Provisional; the 40 table columns are pointer-only.
- N-B1-05 Property F22F/F22D/F22G Provisional classifications are stated in `B1-Property-Facilities.md` section 1 exactly as CF-304 and CF-305 state them.

## 3. GM-only content left out for RR-B3 ("GM-only, covered by RR-B3")

GM-03 wrapper (Injuries and Recovery); Disease profiles D-01 to D-12 and epidemic clock; Combat F12C minor NPC, group and group-conflict tables; Survival GM-09 wrapper, daily baseline and GM ledger, horse travel/pack transport, disease and illness, Block 5-6 applications, GM lines of the equipment and load desk reference; Travel GM-08 wrapper and vehicle record format; Economics GM-10 wrapper and its nine GM rows, GM-only lines of the paper reconciliation; Mass Conflict F12C tables. Where an Index row of a mixed-audience file carries GM-only lines (marked Shared*), the sheet omits those lines.

## 4. Checks run (author's own, throwaway scripts kept outside the repository)

1. **Link check.** All 177 relative links in the 13 B1 sheets were resolved to an existing file and, where a fragment is present, to an existing heading anchor. Broken: 0. The link target of this record has none.
2. **Number pass.** For each sheet, every numeric token (2,206 in total, after removing link targets and identifiers) was looked up in the source files named for that sheet. 2,175 were found; 31 were not found. All 31 are section numbers or cross-references written by the author (for example "2.4", "Time and Actions 4.4"), not rule values. This is a presence check, not a context check. Table rows and critical values were also compared against the source by hand while each sheet was written.
3. **Row coverage.** 668 of 668 Index rows have a disposition (table below).

Not performed: independent verification, playtesting, print or accessibility testing. This record does not claim them.

## 5. Row-by-row disposition

### Combat (CAN-005) -> B1-Combat.md

| # | Row | Section | Audience | Index status | Disposition | Reason |
|---|---|---|---|---|---|---|
| 1 | `CAN-005#combat` | Combat | Shared | Approved | included |  |
| 2 | `CAN-005#u08--full-recovered-owner-approved-design-provisions` | U08 — Full recovered owner-approved design provisions | Shared | Mixed | included |  |
| 3 | `CAN-005#1-universal-combat-resolution` | 1. Universal combat resolution | Shared | Approved | included |  |
| 4 | `CAN-005#2-universal-harm-system` | 2. Universal harm system | Shared | Approved | included |  |
| 5 | `CAN-005#3-harm-and-protection-calculator` | 3. Harm and protection calculator | Shared | Approved | included |  |
| 6 | `CAN-005#4-universal-weapon-framework` | 4. Universal weapon framework | Shared | Approved | included |  |
| 7 | `CAN-005#5-universal-defense-and-armor` | 5. Universal defense and armor | Shared | Approved | included |  |
| 8 | `CAN-005#6-harm-types` | 6. Harm types | Shared | Mixed | excluded | Harm-type library is Proposed (P) in the source; inactive |
| 9 | `CAN-005#7-combat-conditions` | 7. Combat conditions | Shared | Approved | included |  |
| 10 | `CAN-005#8-area-effects` | 8. Area effects | Shared | Approved | included |  |
| 11 | `CAN-005#9-expanded-combat-modules` | 9. Expanded combat modules | Shared | Approved | included |  |
| 12 | `CAN-005#10-decisions-requiring-approval` | 10. Decisions requiring approval | Shared | Mixed | excluded | Decision list; not an operative rule |
| 13 | `CAN-005#related-authority-and-source-qualifications` | Related authority and source qualifications | Shared | Approved | excluded | Source-qualification list; not an operative rule |
| 14 | `CAN-005#u08--rebuilt-universal-procedures` | U08 — Rebuilt universal procedures | Shared | Approved | included |  |
| 15 | `CAN-005#combat-integration` | Combat integration | Shared | Approved | included |  |
| 16 | `CAN-005#owner-approved-universal-application--u08` | Owner-approved universal application — U08 | Shared | Mixed | included |  |
| 17 | `CAN-005#f12--combat` | F12 — Combat | Shared | Mixed | included |  |
| 18 | `CAN-005#encounter-procedure` | Encounter procedure | Shared | Mixed | included |  |
| 19 | `CAN-005#resolution` | Resolution | Shared | Approved | included |  |
| 20 | `CAN-005#harm-and-protection` | Harm and protection | Shared | Approved | included |  |
| 21 | `CAN-005#companion-numbers-and-conditions-approved-2026-11-30-playtest-required` | Companion numbers and conditions (approved 2026-11-30; playtest requir | Shared | Approved | included |  |
| 22 | `CAN-005#modes-and-records` | Modes and records | Shared | Approved | included |  |
| 23 | `CAN-005#combat-quick-reference` | Combat quick reference | Shared | Approved | included |  |
| 24 | `CAN-005#analytical-balance` | Analytical balance | Shared | Mixed | excluded | Analytical balance record; derived, not rules authority |
| 25 | `CAN-005#f12a--weapons-ranges-and-armor-combat-numbers-pack` | F12A — Weapons, Ranges and Armor (combat numbers pack) | Shared | Mixed | included |  |
| 26 | `CAN-005#harm-profile-by-class` | Harm profile by class | Shared | Mixed | included |  |
| 27 | `CAN-005#range-band-modifiers` | Range-band modifiers | Shared | Approved | included |  |
| 28 | `CAN-005#firearm-entries` | Firearm entries | Shared | Approved | pointer-only | Firearm catalogue rows; pointer to source table |
| 29 | `CAN-005#ammunition-and-reload` | Ammunition and reload | Shared | Mixed | included |  |
| 30 | `CAN-005#armor` | Armor | Shared | Mixed | included |  |
| 31 | `CAN-005#f12b--conditions-area-effects-and-vehicle-combat` | F12B — Conditions, Area Effects and Vehicle Combat | Shared | Mixed | included |  |
| 32 | `CAN-005#f12c--minor-npcs-npc-groups-and-group-conflict` | F12C — Minor NPCs, NPC Groups and Group Conflict | Shared | Approved | excluded | GM-only, covered by RR-B3 (F12C minor NPC/group tables) |
| 33 | `CAN-005#f12b--conditions-area-effects-and-vehicle-records` | F12B — Conditions, area effects and vehicle records | Shared | Mixed | included |  |
| 34 | `CAN-005#1-conditions` | 1. Conditions | Shared | Approved | included |  |
| 35 | `CAN-005#2-area-effects-one-rule` | 2. Area effects (one rule) | Shared | Mixed | included |  |
| 36 | `CAN-005#3-weapon-linked-conditions` | 3. Weapon-linked conditions | Shared | Approved | included |  |
| 37 | `CAN-005#4-vehicle-combat` | 4. Vehicle combat | Shared | Mixed | included |  |
| 38 | `CAN-005#grappling-and-restraint-streamlined` | Grappling and restraint (streamlined) | Shared | Approved | included |  |
| 39 | `CAN-005#chases-existing-subsystem-d100` | Chases (existing subsystem, D100) | Shared | Approved | included |  |

### Injuries and Recovery (CAN-014) -> B1-Injuries-Recovery-Disease.md

| # | Row | Section | Audience | Index status | Disposition | Reason |
|---|---|---|---|---|---|---|
| 1 | `CAN-014#injuries-and-recovery` | Injuries and Recovery | Shared | Approved | included |  |
| 2 | `CAN-014#u09--full-recovered-owner-approved-design-provisions` | U09 — Full recovered owner-approved design provisions | Shared | Mixed | included |  |
| 3 | `CAN-014#1-universal-health-system` | 1. Universal health system | Shared | Approved | included |  |
| 4 | `CAN-014#2-injury-severity` | 2. Injury severity | Shared | Approved | included |  |
| 5 | `CAN-014#3-incapacitation-and-mortality` | 3. Incapacitation and mortality | Shared | Approved | included |  |
| 6 | `CAN-014#4-natural-recovery` | 4. Natural recovery | Shared | Approved | included |  |
| 7 | `CAN-014#5-universal-treatment-framework` | 5. Universal treatment framework | Shared | Approved | included |  |
| 8 | `CAN-014#6-stamina-and-fatigue` | 6. Stamina and fatigue | Shared | Approved | included |  |
| 9 | `CAN-014#9-lingering-injuries-and-permanent-consequences` | 9. Lingering injuries and permanent consequences | Shared | Approved | included |  |
| 10 | `CAN-014#10-death-and-resurrection` | 10. Death and resurrection | Shared | Approved | included |  |
| 11 | `CAN-014#11-decisions-requiring-approval` | 11. Decisions requiring approval | Shared | Mixed | excluded | Decision list; not an operative rule |
| 12 | `CAN-014#related-authority-and-source-qualifications` | Related authority and source qualifications | Shared | Approved | excluded | Source-qualification list; not an operative rule |
| 13 | `CAN-014#u09--rebuilt-universal-procedures` | U09 — Rebuilt universal procedures | Shared | Approved | included |  |
| 14 | `CAN-014#recovery-and-mortality-integration` | Recovery and mortality integration | Shared | Approved | included |  |
| 15 | `CAN-014#owner-approved-universal-application--u09` | Owner-approved universal application — U09 | Shared | Approved | included |  |
| 16 | `CAN-014#f13--damage-injuries-and-recovery` | F13 — Damage, Injuries and Recovery | Shared | Approved | included |  |
| 17 | `CAN-014#health-and-injury` | Health and injury | Shared | Mixed | included |  |
| 18 | `CAN-014#zero-hp-and-deterioration` | Zero HP and deterioration | Shared | Approved | included |  |
| 19 | `CAN-014#saving-a-fallen-teammate-existing-stabilization-rules` | Saving a fallen teammate (existing stabilization rules) | Shared | Approved | included |  |
| 20 | `CAN-014#falls-and-environmental-harm-d20-conversion` | Falls and environmental harm (D20 conversion) | Shared | Approved | included |  |
| 21 | `CAN-014#poison-toxins-and-illness-d100-resistance-d20-harm` | Poison, toxins, and illness (D100 resistance; D20 harm) | Shared | Approved | included |  |
| 22 | `CAN-014#recovery` | Recovery | Shared | Approved | included |  |
| 23 | `CAN-014#stamina-and-fatigue` | Stamina and fatigue | Shared | Approved | included |  |
| 24 | `CAN-014#modes-and-records` | Modes and records | Shared | Approved | included |  |
| 25 | `CAN-014#analytical-validation-and-dependencies` | Analytical validation and dependencies | Shared | Approved | excluded | Analytical validation record; derived |
| 26 | `CAN-014#optional-less-lethal-table-approved-2026-12-01-playtest-required` | Optional less-lethal table (approved 2026-12-01; playtest required) | Shared | Mixed | included |  |
| 27 | `CAN-014#f13a--lingering-injuries-optional-addendum` | F13A — Lingering Injuries (optional addendum) | Shared | Mixed | included |  |
| 28 | `CAN-014#1-when-it-applies-p` | 1. When it applies *(P)* | Shared | Mixed | included |  |
| 29 | `CAN-014#2-the-list` | 2. The list | Shared | Mixed | included |  |
| 30 | `CAN-014#3-recovery-p` | 3. Recovery *(P)* | Shared | Mixed | included |  |
| 31 | `CAN-014#4-optional-table-agreed-lasting-effect` | 4. Optional: table-agreed lasting effect | Shared | Approved | included |  |
| 32 | `CAN-014#gm-03--injury-dying-and-recovery-reference` | GM-03 — Injury, Dying and Recovery Reference | GM | Mixed | excluded | GM-only, covered by RR-B3 (GM-03 wrapper, same numbers as sections 1-3) |
| 33 | `CAN-014#injury-from-penetrating-harm` | Injury from penetrating harm | Shared | Approved | included |  |
| 34 | `CAN-014#at-zero-hp` | At zero HP | Shared | Approved | included |  |
| 35 | `CAN-014#recovery-1` | Recovery | Shared | Approved | included |  |
| 36 | `CAN-014#injury-reassessment` | Injury reassessment | Shared | Mixed | included |  |
| 37 | `CAN-014#worked-case` | Worked case | Shared | Approved | included |  |
| 38 | `CAN-014#illness-and-exposure-record-f20a-disease` | Illness and exposure record (F20A Disease) | Shared | Mixed | excluded | GM record form; not shown |

### Disease (CAN-010) -> B1-Injuries-Recovery-Disease.md

| # | Row | Section | Audience | Index status | Disposition | Reason |
|---|---|---|---|---|---|---|
| 1 | `CAN-010#disease` | Disease | Shared | Approved | included |  |
| 2 | `CAN-010#u09--full-recovered-owner-approved-design-provisions` | U09 — Full recovered owner-approved design provisions | Shared | Mixed | included |  |
| 3 | `CAN-010#7-poison-disease-and-exposure` | 7. Poison, disease and exposure | Shared | Approved | included |  |
| 4 | `CAN-010#8-universal-disease-and-affliction-records` | 8. Universal disease and affliction records | Shared | Approved | included |  |
| 5 | `CAN-010#related-authority-and-source-qualifications` | Related authority and source qualifications | Shared | Approved | excluded | Source-qualification list; not an operative rule |
| 6 | `CAN-010#u09--rebuilt-universal-procedures` | U09 — Rebuilt universal procedures | Shared | Approved | included |  |
| 7 | `CAN-010#affliction-integration` | Affliction integration | Shared | Mixed | included |  |
| 8 | `CAN-010#owner-approved-universal-application--u09` | Owner-approved universal application — U09 | Shared | Mixed | included |  |
| 9 | `CAN-010#f20a--disease-catalogue` | F20A — Disease Catalogue | Shared | Mixed | included |  |
| 10 | `CAN-010#1-how-an-illness-works` | 1. How an illness works | Shared | Mixed | included |  |
| 11 | `CAN-010#2-effects-p` | 2. Effects *(P)* | Shared | Mixed | included |  |
| 12 | `CAN-010#3-the-catalogue` | 3. The catalogue | Shared | Approved | excluded | Disease profiles D-01 to D-12: catalogue entries, GM-only, covered by RR-B3 |
| 13 | `CAN-010#4-epidemic-clock-settlement-scale` | 4. Epidemic clock (settlement scale) | Shared | Approved | excluded | Epidemic clock, settlement scale: GM-only, covered by RR-B3 |
| 14 | `CAN-010#5-treatment-details` | 5. Treatment details | Shared | Approved | included |  |
| 15 | `CAN-010#6-table-safety` | 6. Table safety | Shared | Approved | included |  |

### Survival (CAN-026) -> B1-Survival.md

| # | Row | Section | Audience | Index status | Disposition | Reason |
|---|---|---|---|---|---|---|
| 1 | `CAN-026#survival` | Survival | Shared | Approved | included |  |
| 2 | `CAN-026#u17-connection--sustainable-production-property-and-utilities` | U17 connection — sustainable production, property and utilities | Shared | Approved | included |  |
| 3 | `CAN-026#u15--full-recovered-owner-approved-design-provisions` | U15 — Full recovered owner-approved design provisions | Shared | Mixed | included |  |
| 4 | `CAN-026#1-universal-resource-system` | 1. Universal resource system | Shared | Approved | included |  |
| 5 | `CAN-026#2-food-and-water` | 2. Food and water | Shared | Approved | included |  |
| 6 | `CAN-026#3-supply-management` | 3. Supply management | Shared | Mixed | included |  |
| 7 | `CAN-026#4-hunger-thirst-and-deprivation` | 4. Hunger, thirst and deprivation | Shared | Approved | included |  |
| 8 | `CAN-026#5-environmental-hazards` | 5. Environmental hazards | Shared | Approved | included |  |
| 9 | `CAN-026#6-standardized-hazard-records` | 6. Standardized hazard records | Shared | Approved | included |  |
| 10 | `CAN-026#7-shelter-and-protection` | 7. Shelter and protection | Shared | Approved | included |  |
| 11 | `CAN-026#8-resource-acquisition` | 8. Resource acquisition | Shared | Approved | included |  |
| 12 | `CAN-026#9-sanitation-and-contamination` | 9. Sanitation and contamination | Shared | Approved | included |  |
| 13 | `CAN-026#10-sustainable-production` | 10. Sustainable production | Shared | Approved | included |  |
| 14 | `CAN-026#11-species-specific-survival` | 11. Species-specific survival | Shared | Approved | included |  |
| 15 | `CAN-026#12-survival-complexity-configurations` | 12. Survival complexity configurations | Shared | Approved | included |  |
| 16 | `CAN-026#13-decisions-requiring-approval` | 13. Decisions requiring approval | Shared | Mixed | excluded | Decision list; not an operative rule |
| 17 | `CAN-026#u15--complete-approved-design-provisions-20-december-2026` | U15 — Complete approved design provisions (20 December 2026) | Shared | Approved | included |  |
| 18 | `CAN-026#resource-classifications` | Resource classifications | Shared | Approved | included |  |
| 19 | `CAN-026#food-water-and-supply` | Food, water and supply | Shared | Approved | included |  |
| 20 | `CAN-026#environmental-hazard-library` | Environmental hazard library | Shared | Approved | included |  |
| 21 | `CAN-026#shelter-and-protection` | Shelter and protection | Shared | Approved | included |  |
| 22 | `CAN-026#resource-acquisition` | Resource acquisition | Shared | Approved | included |  |
| 23 | `CAN-026#sanitation-and-contamination` | Sanitation and contamination | Shared | Approved | included |  |
| 24 | `CAN-026#sustainable-production` | Sustainable production | Shared | Approved | included |  |
| 25 | `CAN-026#species-specific-survival` | Species-specific survival | Shared | Approved | included |  |
| 26 | `CAN-026#complexity` | Complexity | Shared | Approved | included |  |
| 27 | `CAN-026#owner-approved-universal-application--u15` | Owner-approved universal application — U15 | Shared | Mixed | included |  |
| 28 | `CAN-026#f20-survival-and-resources` | F20 Survival and Resources | Shared | Approved | included |  |
| 29 | `CAN-026#resource-accounting` | Resource accounting | Shared | Approved | included |  |
| 30 | `CAN-026#abstract-consumption-current-deprivation-reference-below-governs` | Abstract consumption (current deprivation reference below governs) | Shared | Mixed | included |  |
| 31 | `CAN-026#production-and-losses` | Production and losses | Shared | Approved | included |  |
| 32 | `CAN-026#modes-and-records` | Modes and records | Shared | Approved | included |  |
| 33 | `CAN-026#approved-calibration-2026-11-25` | Approved calibration (2026-11-25) | Shared | Approved | included |  |
| 34 | `CAN-026#supplies-stock-and-other-rules` | Supplies, stock and other rules | Shared | Approved | included |  |
| 35 | `CAN-026#current-deprivation-reference-2026-11-30-balance-revision` | Current deprivation reference (2026-11-30 balance revision) | Shared | Mixed | included |  |
| 36 | `CAN-026#block-5-survival-at-the-table-author-direction-2026-12-09` | Block 5: survival at the table (author direction 2026-12-09) | Shared | Approved | included |  |
| 37 | `CAN-026#f20b-subsistence-economy-blackbox-reference-dead-zone-values-design-intent-and-affordability-reconciliation` | F20B Subsistence Economy (Blackbox reference Dead Zone values): Design | Shared | Approved | excluded | F20B Blackbox reference-configuration values; not universal |
| 38 | `CAN-026#1-economic-design-intent-approved-setting` | 1. Economic design intent (approved setting) | Shared | Approved | excluded | F20B reference-configuration child section |
| 39 | `CAN-026#2-values-kept-unchanged` | 2. Values kept unchanged | Shared | Approved | excluded | F20B reference-configuration child section |
| 40 | `CAN-026#3-reproduced-affordability-results` | 3. Reproduced affordability results | Shared | Approved | excluded | F20B reference-configuration child section |
| 41 | `CAN-026#4-gameplay-scenarios-executable-under-existing-rules` | 4. Gameplay scenarios (executable under existing rules?) | Shared | Approved | excluded | F20B reference-configuration child section |
| 42 | `CAN-026#5-cross-system-check` | 5. Cross-system check | Shared | Approved | excluded | F20B reference-configuration child section |
| 43 | `CAN-026#6-findings` | 6. Findings | Shared | Approved | excluded | F20B reference-configuration child section |
| 44 | `CAN-026#7-supplemental-mechanisms` | 7. Supplemental mechanisms | Shared | Mixed | excluded | Supplemental mechanisms: Mixed, none Approved to show |
| 45 | `CAN-026#f20c-supplemental-subsistence-mechanisms-blackbox-reference-dead-zone-proposals-b1-and-b2` | F20C Supplemental Subsistence Mechanisms (Blackbox reference Dead Zone | Shared | Proposed | excluded | F20C Proposed; inactive |
| 46 | `CAN-026#1-the-problem-both-address` | 1. The problem both address | Shared | Approved | excluded | F20C Proposed child section (comparison/proposals) |
| 47 | `CAN-026#2-proposal-b1-in-kind-compensation` | 2. Proposal B1: in-kind compensation | Shared | Approved | excluded | F20C Proposed child section (comparison/proposals) |
| 48 | `CAN-026#3-proposal-b2-household-production` | 3. Proposal B2: household production | Shared | Approved | excluded | F20C Proposed child section (comparison/proposals) |
| 49 | `CAN-026#4-comparison` | 4. Comparison | Shared | Approved | excluded | F20C Proposed child section (comparison/proposals) |
| 50 | `CAN-026#5-gaps-both-proposals-leave` | 5. Gaps both proposals leave | Shared | Approved | excluded | F20C Proposed child section (comparison/proposals) |
| 51 | `CAN-026#6-decision-dr-26b-2026-12-09` | 6. Decision DR-26B (2026-12-09) | Shared | Mixed | excluded | F20C Proposed child section (comparison/proposals) |
| 52 | `CAN-026#packaged-rations--product-references` | Packaged rations — product references | Shared | Approved | excluded | Named packaged-food products, records, counts: catalogue/reference configuration |
| 53 | `CAN-026#records` | Records | Shared | Approved | excluded | Named packaged-food products, records, counts: catalogue/reference configuration |
| 54 | `CAN-026#food-energy-reference-blackbox-reference-dead-zone-values` | Food energy reference (Blackbox reference Dead Zone values) | Shared | Approved | excluded | Named packaged-food products, records, counts: catalogue/reference configuration |
| 55 | `CAN-026#approved-interpretations` | Approved Interpretations | Shared | Approved | excluded | Named packaged-food products, records, counts: catalogue/reference configuration |
| 56 | `CAN-026#foods` | Foods | Shared | Approved | excluded | Named packaged-food products, records, counts: catalogue/reference configuration |
| 57 | `CAN-026#counts` | Counts | Shared | Approved | excluded | Named packaged-food products, records, counts: catalogue/reference configuration |
| 58 | `CAN-026#gm-09--survival-and-resource-reference` | GM-09 — Survival and Resource Reference | GM | Approved | excluded | GM-only, covered by RR-B3 (GM-09 wrapper) |
| 59 | `CAN-026#daily-baseline-approved` | Daily baseline (approved) | Shared | Approved | excluded | GM daily baseline and ledger form: GM-only, covered by RR-B3 |
| 60 | `CAN-026#daily-gm-resource-ledger` | Daily GM resource ledger | Shared | Approved | excluded | GM daily baseline and ledger form: GM-only, covered by RR-B3 |
| 61 | `CAN-026#deprivation-quick-reference--approved-playtest-required` | Deprivation quick reference — approved, playtest required | Shared | Approved | included |  |
| 62 | `CAN-026#b05` | B05 | Shared | Approved | included |  |
| 63 | `CAN-026#environmental-hazard-quick-reference-f19c--owner-approved-2026-12-15-playtest-required` | Environmental hazard quick reference (F19C — owner-approved 2026-12-15 | Shared | Approved | included |  |
| 64 | `CAN-026#equipment-and-load-desk-reference-f17` | Equipment and load desk reference (F17) | Shared* | Approved | included |  |
| 65 | `CAN-026#hazard-and-animal-catalogue-outline-proposed` | Hazard and animal catalogue outline (Proposed) | GM | Proposed | excluded | Proposed (GM) catalogue outlines; inactive |
| 66 | `CAN-026#block-4-catalogue-completion-proposed` | Block 4 catalogue completion (Proposed) | GM | Proposed | excluded | Proposed (GM) catalogue outlines; inactive |
| 67 | `CAN-026#horse-travel-draft-and-pack-transport` | Horse travel, draft and pack transport | GM | Approved | excluded | GM-only, covered by RR-B3 (horse travel/pack transport) |
| 68 | `CAN-026#disease-and-illness` | Disease and illness | GM | Approved | excluded | GM-only, covered by RR-B3 (disease and illness application) |
| 69 | `CAN-026#blocks-56-applications` | Blocks 5–6 applications | GM | Approved | excluded | GM-only, covered by RR-B3 (Block 5-6 applications) |

### Travel and Environment (CAN-028) -> B1-Travel-Environment.md

| # | Row | Section | Audience | Index status | Disposition | Reason |
|---|---|---|---|---|---|---|
| 1 | `CAN-028#travel-and-environment` | Travel and Environment | Shared | Approved | included |  |
| 2 | `CAN-028#u14--full-recovered-owner-approved-design-provisions` | U14 — Full recovered owner-approved design provisions | Shared | Mixed | included |  |
| 3 | `CAN-028#1-universal-travel-framework` | 1. Universal travel framework | Shared | Approved | included |  |
| 4 | `CAN-028#2-terrain-and-movement` | 2. Terrain and movement | Shared | Approved | included |  |
| 5 | `CAN-028#3-travel-pace-and-exertion` | 3. Travel pace and exertion | Shared | Approved | included |  |
| 6 | `CAN-028#4-travel-planning-calculator` | 4. Travel planning calculator | Shared | Approved | included |  |
| 7 | `CAN-028#5-universal-transportation-modules` | 5. Universal transportation modules | Shared | Approved | included |  |
| 8 | `CAN-028#6-mounts-and-animal-transportation` | 6. Mounts and animal transportation | Shared | Approved | included |  |
| 9 | `CAN-028#7-existing-vehicle-travel-profiles` | 7. Existing vehicle travel profiles | Shared | Approved | included |  |
| 10 | `CAN-028#8-universal-exploration-activities` | 8. Universal exploration activities | Shared | Approved | included |  |
| 11 | `CAN-028#9-dungeon-and-location-exploration` | 9. Dungeon and location exploration | Shared | Approved | included |  |
| 12 | `CAN-028#10-geography-and-character-knowledge` | 10. Geography and character knowledge | Shared | Mixed | included |  |
| 13 | `CAN-028#11-extended-exploration-and-expeditions` | 11. Extended exploration and expeditions | Shared | Approved | included |  |
| 14 | `CAN-028#12-travel-and-exploration-complexity` | 12. Travel and exploration complexity | Shared | Approved | included |  |
| 15 | `CAN-028#13-decisions-requiring-approval` | 13. Decisions requiring approval | Shared | Mixed | excluded | Decision list; not an operative rule |
| 16 | `CAN-028#related-authority-and-source-qualifications` | Related authority and source qualifications | Shared | Mixed | excluded | Source-qualification list; not an operative rule |
| 17 | `CAN-028#u14--rebuilt-universal-procedures` | U14 — Rebuilt universal procedures | Shared | Approved | included |  |
| 18 | `CAN-028#strategic-travel-reference-procedures` | Strategic travel reference procedures | Shared | Approved | included |  |
| 19 | `CAN-028#owner-approved-universal-application--u14` | Owner-approved universal application — U14 | Shared | Approved | included |  |
| 20 | `CAN-028#f19-travel-and-environment` | F19 Travel and Environment | Shared | Approved | included |  |
| 21 | `CAN-028#route-model` | Route model | Shared | Approved | included |  |
| 22 | `CAN-028#gameplay-procedure--f19b-calibration-approved-2026-11-30-playtest-required` | Gameplay procedure — F19B calibration approved 2026-11-30; playtest re | Shared | Approved | included |  |
| 23 | `CAN-028#modes-and-records` | Modes and records | Shared | Approved | included |  |
| 24 | `CAN-028#travel-and-other-rules` | Travel and other rules | Shared | Approved | included |  |
| 25 | `CAN-028#core-hazard-reference` | Core hazard reference | Shared | Approved | included |  |
| 26 | `CAN-028#f19a--mounts-and-animal-travel` | F19A — Mounts and Animal Travel | Shared | Mixed | included |  |
| 27 | `CAN-028#owner-ruling--horses-only-removed-from-the-universal-foundation-by-cf-024` | Owner ruling — horses only (removed from the universal Foundation by C | Shared | Approved | excluded | Archived ruling (horses-only removed); history, not an operative rule |
| 28 | `CAN-028#1-how-speed-works` | 1. How speed works | Shared | Mixed | included |  |
| 29 | `CAN-028#2-animal-stamina-and-rest-p` | 2. Animal stamina and rest *(P)* | Shared | Mixed | included |  |
| 30 | `CAN-028#3-load` | 3. Load | Shared | Mixed | included |  |
| 31 | `CAN-028#4-riding-and-handling` | 4. Riding and handling | Shared | Approved | included |  |
| 32 | `CAN-028#5-the-animal-table` | 5. The animal table | Shared | Approved | included |  |
| 33 | `CAN-028#6-feed-water-and-care-p` | 6. Feed, water and care *(P)* | Shared | Mixed | included |  |
| 34 | `CAN-028#6a-animal-water-reference-table-author-approved-2026-12-10-rf-104` | 6a. Animal water reference table (author-approved 2026-12-10, RF-104) | Shared | Approved | included |  |
| 35 | `CAN-028#f19b--travel-speed-and-exertion-calibration` | F19B — Travel Speed and Exertion Calibration | Shared | Mixed | included |  |
| 36 | `CAN-028#1-foot-speed-v` | 1. Foot speed v | Shared | Mixed | included |  |
| 37 | `CAN-028#2-pace-and-exertion` | 2. Pace and exertion | Shared | Mixed | included |  |
| 38 | `CAN-028#3-a-days-journey` | 3. A day's journey | Shared | Mixed | included |  |
| 39 | `CAN-028#4-other-modes-speeds-as-multiples-of-v-or-fixed` | 4. Other modes (speeds as multiples of v, or fixed) | Shared | Mixed | included |  |
| 40 | `CAN-028#vehicle-cargo-capacity` | Vehicle cargo capacity | Shared | Approved | included |  |
| 41 | `CAN-028#5-using-it` | 5. Using it | Shared | Approved | included |  |
| 42 | `CAN-028#fractional-hour-exertion-accounting--owner-approved-2026-11-30` | Fractional-hour exertion accounting — owner-approved 2026-11-30 | Shared | Approved | included |  |
| 43 | `CAN-028#f19c--core-environmental-hazards` | F19C — Core Environmental Hazards | Shared | Approved | included |  |
| 44 | `CAN-028#procedure` | Procedure | Shared | Approved | included |  |
| 45 | `CAN-028#f19d--exploration-and-extended-activities` | F19D — Exploration and extended activities | Shared | Approved | included |  |
| 46 | `CAN-028#1-exploration-activities-block-61` | 1. Exploration activities (Block 6.1) | Shared | Approved | included |  |
| 47 | `CAN-028#2-extended-research-block-62` | 2. Extended research (Block 6.2) | Shared | Approved | included |  |
| 48 | `CAN-028#3-extended-negotiations-block-63` | 3. Extended negotiations (Block 6.3) | Shared | Approved | included |  |
| 49 | `CAN-028#4-team-exploration-assistance-block-64` | 4. Team exploration assistance (Block 6.4) | Shared | Approved | included |  |
| 50 | `CAN-028#5-regional-exploration-block-65` | 5. Regional exploration (Block 6.5) | Shared | Approved | included |  |
| 51 | `CAN-028#6-organized-competitions-block-66` | 6. Organized competitions (Block 6.6) | Shared | Approved | included |  |
| 52 | `CAN-028#7-social-and-professional-gatherings-block-67` | 7. Social and professional gatherings (Block 6.7) | Shared | Approved | included |  |
| 53 | `CAN-028#8-at-table-reference-and-verification` | 8. At-table reference and verification | Shared | Approved | included |  |
| 54 | `CAN-028#core-travel-and-transportation--approved-working-rules` | Core Travel and Transportation — Approved Working Rules | Shared | Approved | included |  |
| 55 | `CAN-028#scope-and-calculation` | Scope and calculation | Shared | Approved | included |  |
| 56 | `CAN-028#foot-bicycle-and-road` | Foot, bicycle, and road | Shared | Approved | included |  |
| 57 | `CAN-028#other-transportation--planning-averages` | Other transportation — planning averages | Shared | Approved | included |  |
| 58 | `CAN-028#using-the-table` | Using the table | Shared | Approved | included |  |
| 59 | `CAN-028#application-by-profile-blackbox-reference-profiles` | Application by profile (Blackbox reference profiles) | Shared | Approved | excluded | Reference-configuration profile application notes |
| 60 | `CAN-028#integration-and-future-calibration` | Integration and future calibration | Shared | Approved | included |  |
| 61 | `CAN-028#quick-reference-example-journey-times` | Quick-reference example journey times | Shared | Approved | included |  |
| 62 | `CAN-028#gm-08--travel-and-exertion-reference` | GM-08 — Travel and Exertion Reference | GM | Approved | excluded | GM-only, covered by RR-B3 (GM-08 wrapper) |
| 63 | `CAN-028#travel-resolution` | Travel resolution | Shared | Approved | included |  |
| 64 | `CAN-028#route-worksheet` | Route worksheet | Shared | Approved | included |  |
| 65 | `CAN-028#standard-foot-travel-desk-table-f19b` | Standard foot travel desk table (F19B) | Shared | Approved | included |  |
| 66 | `CAN-028#fractional-travel-lookup-f19b-owner-approved` | Fractional travel lookup (F19B, owner-approved) | Shared* | Approved | included |  |
| 67 | `CAN-028#vehicle-record-format` | Vehicle record format | GM | Mixed | excluded | GM-only, covered by RR-B3 (vehicle record format) |
| 68 | `CAN-028#f19e--expanded-vehicle-classes-and-journeys-od-30` | F19E — Expanded vehicle classes and journeys (OD-30) | Shared | Approved | included |  |
| 69 | `CAN-028#f19c1--hidden-obstacles-and-persistent-scene-hazards-od-32` | F19C.1 — Hidden obstacles and persistent scene hazards (OD-32) | Shared | Approved | included |  |

### Resource Depletion and Availability (CAN-095) -> B1-Resource-Depletion-Availability.md

| # | Row | Section | Audience | Index status | Disposition | Reason |
|---|---|---|---|---|---|---|
| 1 | `CAN-095#resource-depletion-and-availability` | Resource Depletion and Availability | Shared | Mixed | included |  |
| 2 | `CAN-095#applicability-and-prerequisites` | Applicability and prerequisites | Shared | Approved | included |  |
| 3 | `CAN-095#terms-and-what-stays-separate` | Terms and what stays separate | Shared | Approved | included |  |
| 4 | `CAN-095#part-1-stepped-resource-depletion` | Part 1. Stepped resource depletion | Shared | Approved | included |  |
| 5 | `CAN-095#11-stages` | 1.1 Stages | Shared | Approved | included |  |
| 6 | `CAN-095#12-depletion-check` | 1.2 Depletion check | Shared | Approved | included |  |
| 7 | `CAN-095#13-replenishment` | 1.3 Replenishment | Shared | Approved | included |  |
| 8 | `CAN-095#14-shared-pools-and-consumption-units` | 1.4 Shared pools and consumption units | Shared | Approved | included |  |
| 9 | `CAN-095#15-no-double-charging` | 1.5 No double charging | Shared | Approved | included |  |
| 10 | `CAN-095#part-2-hierarchical-resource-availability` | Part 2. Hierarchical resource availability | Shared | Approved | included |  |
| 11 | `CAN-095#21-structure` | 2.1 Structure | Shared | Mixed | included |  |
| 12 | `CAN-095#22-what-a-percentage-means` | 2.2 What a percentage means | Shared | Approved | included |  |
| 13 | `CAN-095#23-the-three-procedures` | 2.3 The three procedures | Shared | Approved | included |  |
| 14 | `CAN-095#24-profile-scope` | 2.4 Profile scope | Shared | Approved | included |  |
| 15 | `CAN-095#25-refresh-and-continuity` | 2.5 Refresh and continuity | Shared | Approved | included |  |
| 16 | `CAN-095#26-stock-events-and-transitions` | 2.6 Stock, events and transitions | Shared | Approved | included |  |
| 17 | `CAN-095#27-interaction-with-existing-market-rules` | 2.7 Interaction with existing market rules | Shared | Approved | included |  |
| 18 | `CAN-095#gm-availability-record` | GM availability record | Shared | Approved | included |  |
| 19 | `CAN-095#verification-reference` | Verification reference | Shared | Approved | included |  |

### Resource Availability Reference Tables (CAN-096) -> B1-Resource-Depletion-Availability.md

| # | Row | Section | Audience | Index status | Disposition | Reason |
|---|---|---|---|---|---|---|
| 1 | `CAN-096#resource-availability-reference-tables` | Resource Availability Reference Tables | Shared | Provisional | included | shown with [PROVISIONAL] label |
| 2 | `CAN-096#how-to-use` | How to use | Shared | Provisional | included | shown with [PROVISIONAL] label |
| 3 | `CAN-096#construction-of-the-working-defaults-so-a-game-can-replace-them-consistently` | Construction of the working defaults (so a game can replace them consi | Shared | Provisional | pointer-only | Construction of working defaults; pointer |
| 4 | `CAN-096#category-1-most-severe-d4-4-columns` | Category 1 (most severe), D4: 4 columns | Shared | Provisional | pointer-only | Category tables (40 columns); pointer to source tables [PROVISIONAL] |
| 5 | `CAN-096#category-2-d6-6-columns` | Category 2, D6: 6 columns | Shared | Provisional | pointer-only | Category tables (40 columns); pointer to source tables [PROVISIONAL] |
| 6 | `CAN-096#category-3-d8-8-columns` | Category 3, D8: 8 columns | Shared | Provisional | pointer-only | Category tables (40 columns); pointer to source tables [PROVISIONAL] |
| 7 | `CAN-096#category-4-d10-10-columns` | Category 4, D10: 10 columns | Shared | Provisional | pointer-only | Category tables (40 columns); pointer to source tables [PROVISIONAL] |
| 8 | `CAN-096#category-5-most-favourable-d12-12-columns` | Category 5 (most favourable), D12: 12 columns | Shared | Provisional | pointer-only | Category tables (40 columns); pointer to source tables [PROVISIONAL] |
| 9 | `CAN-096#blank-reusable-templates` | Blank reusable templates | Shared | Provisional | pointer-only | Blank templates; pointer |

### Environment Profiles (CAN-075) -> B1-Environment-Profiles.md

| # | Row | Section | Audience | Index status | Disposition | Reason |
|---|---|---|---|---|---|---|
| 1 | `CAN-075#environment-profiles` | Environment Profiles | Shared | Approved | included |  |
| 2 | `CAN-075#1-scope-and-ownership` | 1. Scope and ownership | Shared | Approved | included |  |
| 3 | `CAN-075#2-module-status-and-switching` | 2. Module status and switching | Shared | Approved | included |  |
| 4 | `CAN-075#3-the-environment-profile-e12-mb-d01` | 3. The environment profile (E12-Mb-D01) | Shared | Approved | included |  |
| 5 | `CAN-075#4-depth-height-and-distance-in-words-e12-mb-d02` | 4. Depth, height and distance in words (E12-Mb-D02) | Shared | Approved | included |  |
| 6 | `CAN-075#5-exposure-isolation-and-protection-binding-clarification-19` | 5. Exposure, isolation and protection (binding clarification 19) | Shared | Approved | included |  |
| 7 | `CAN-075#6-breathing-support-and-reserves-no-oxygen-tracker` | 6. Breathing support and reserves (no oxygen tracker) | Shared | Approved | included |  |
| 8 | `CAN-075#7-water-air-vacuum-and-zero-gravity-prompts-not-values` | 7. Water, air, vacuum and zero gravity: prompts, not values | Shared | Approved | included |  |

### Equipment Design (CAN-062) -> B1-Equipment-Design-Catalogues.md

| # | Row | Section | Audience | Index status | Disposition | Reason |
|---|---|---|---|---|---|---|
| 1 | `CAN-062#equipment-design` | Equipment Design | Shared | Approved | included |  |
| 2 | `CAN-062#1-scope-and-ownership-e16-m1` | 1. Scope and ownership (E16-M1) | Shared | Approved | included |  |
| 3 | `CAN-062#2-module-status-and-switching` | 2. Module status and switching | Shared | Approved | included |  |
| 4 | `CAN-062#3-the-design-method` | 3. The design method | Shared | Approved | included |  |
| 5 | `CAN-062#4-item-limits-what-a-designer-may-never-exceed` | 4. Item limits (what a designer may never exceed) | Shared | Mixed | included |  |
| 6 | `CAN-062#5-shields-e16-m1-d02-binding-clarification-9` | 5. Shields (E16-M1-D02, binding clarification 9) | Shared | Approved | included |  |
| 7 | `CAN-062#6-item-properties-e16-m1-d03` | 6. Item properties (E16-M1-D03) | Shared | Mixed | included |  |
| 8 | `CAN-062#7-resources-and-the-item-rd-022` | 7. Resources and the item (RD-022) | Shared | Approved | included |  |
| 9 | `CAN-062#8-condition-wear-and-durability-e16-m1-d01` | 8. Condition, wear and durability (E16-M1-D01) | Shared | Mixed | included |  |
| 10 | `CAN-062#9-modification` | 9. Modification | Shared | Approved | included |  |
| 11 | `CAN-062#part-2-advanced-equipment-and-enchantment-integration-e16-m2` | Part 2. Advanced equipment and enchantment integration (E16-M2) | Shared | Approved | included |  |
| 12 | `CAN-062#14-scope-and-ownership-part-2` | 14. Scope and ownership (Part 2) | Shared | Approved | included |  |
| 13 | `CAN-062#15-fixed-principles-part-2` | 15. Fixed principles (Part 2) | Shared | Mixed | included |  |
| 14 | `CAN-062#16-an-item-with-several-advanced-properties-e16-m2-d01` | 16. An item with several advanced properties (E16-M2-D01) | Shared | Approved | included |  |
| 15 | `CAN-062#17-modifying-an-item-e16-m2-d02` | 17. Modifying an item (E16-M2-D02) | Shared | Approved | included |  |
| 16 | `CAN-062#18-materials-e16-m2-d03` | 18. Materials (E16-M2-D03) | Shared | Approved | included |  |
| 17 | `CAN-062#19-applied-substances-and-coatings-e16-m2-d04-binding-clarification-28` | 19. Applied substances and coatings (E16-M2-D04, binding clarification | Shared | Approved | included |  |

### Catalogue Interfaces (CAN-098) -> B1-Equipment-Design-Catalogues.md

| # | Row | Section | Audience | Index status | Disposition | Reason |
|---|---|---|---|---|---|---|
| 1 | `CAN-098#catalogue-interfaces` | Catalogue Interfaces | Shared | Approved | included |  |
| 2 | `CAN-098#interface-rules` | Interface rules | Shared | Approved | included |  |
| 3 | `CAN-098#record-types` | Record types | Shared | Approved | included |  |
| 4 | `CAN-098#how-a-derived-game-operates-without-the-archive` | How a derived game operates without the archive | Shared | Approved | included |  |
| 5 | `CAN-098#required-fields-and-executable-procedures-cf-036-usability-check` | Required fields and executable procedures (CF-036 usability check) | Shared | Approved | included |  |
| 6 | `CAN-098#1-food-and-local-supply-entries` | 1. Food and local-supply entries | Shared | Approved | included |  |
| 7 | `CAN-098#2-competency-records` | 2. Competency records | Shared | Approved | included |  |
| 8 | `CAN-098#3-equipment-rows` | 3. Equipment rows | Shared | Approved | included |  |
| 9 | `CAN-098#4-crafting-recipe-and-output-definition-records` | 4. Crafting recipe and output-definition records | Shared | Mixed | included |  |
| 10 | `CAN-098#5-era-labelled-profile-rows` | 5. Era-labelled profile rows | Shared | Approved | pointer-only | Era-labelled profile rows; pointer to source |
| 11 | `CAN-098#limits-of-this-check` | Limits of this check | Shared | Approved | included |  |
| 12 | `CAN-098#reconciliation-of-consuming-rules` | Reconciliation of consuming rules | Shared | Approved | included |  |

### Crafting (CAN-009) -> B1-Crafting.md

| # | Row | Section | Audience | Index status | Disposition | Reason |
|---|---|---|---|---|---|---|
| 1 | `CAN-009#crafting` | Crafting | Shared | Approved | included |  |
| 2 | `CAN-009#u17-connection--construction-projects-and-building-repair` | U17 connection — construction projects and building repair | Shared | Approved | included |  |
| 3 | `CAN-009#u16--crafting-and-manufacturing-full-owner-approved-provisions` | U16 — Crafting and Manufacturing: full owner-approved provisions | Shared | Approved | included |  |
| 4 | `CAN-009#1-universal-crafting-disciplines` | 1. Universal crafting disciplines | Shared | Approved | included |  |
| 5 | `CAN-009#2-universal-crafting-procedure` | 2. Universal crafting procedure | Shared | Approved | included |  |
| 6 | `CAN-009#3-workmanship-and-quality` | 3. Workmanship and quality | Shared | Approved | included |  |
| 7 | `CAN-009#4-exceptional-workmanship` | 4. Exceptional workmanship | Shared | Mixed | included |  |
| 8 | `CAN-009#5-standardized-recipe-records` | 5. Standardized recipe records | Shared | Approved | included |  |
| 9 | `CAN-009#6-labor-and-project-duration` | 6. Labor and project duration | Shared | Approved | included |  |
| 10 | `CAN-009#7-repair-maintenance-and-salvage` | 7. Repair, maintenance and salvage | Shared | Mixed | included |  |
| 11 | `CAN-009#8-material-processing-and-manufacturing` | 8. Material processing and manufacturing | Shared | Approved | included |  |
| 12 | `CAN-009#9-magical-crafting-and-alchemy` | 9. Magical crafting and alchemy | Shared | Approved | included |  |
| 13 | `CAN-009#10-commercial-crafting` | 10. Commercial crafting | Shared | Approved | included |  |
| 14 | `CAN-009#11-crafting-complexity-configurations` | 11. Crafting complexity configurations | Shared | Approved | included |  |
| 15 | `CAN-009#12-owner-approved-decisions` | 12. Owner-approved decisions | Shared | Approved | excluded | Owner-approved decision list; not an operative rule |
| 16 | `CAN-009#source-authority-and-cross-system-application` | Source authority and cross-system application | Shared | Approved | included |  |
| 17 | `CAN-009#f21-crafting-and-manufacturing` | F21 Crafting and Manufacturing | Shared | Approved | included |  |
| 18 | `CAN-009#project-contract` | Project contract | Shared | Approved | included |  |
| 19 | `CAN-009#procedure` | Procedure | Shared | Approved | included |  |
| 20 | `CAN-009#quality-and-failure` | Quality and failure | Shared | Approved | included |  |
| 21 | `CAN-009#modes-and-deliverables` | Modes and deliverables | Shared | Approved | included |  |
| 22 | `CAN-009#approved-calibration-2026-11-25` | Approved calibration (2026-11-25) | Shared | Approved | excluded | Reference-configuration calibration |
| 23 | `CAN-009#progressive-crafting-expansion` | Progressive crafting expansion | Shared | Approved | excluded | Progressive-expansion history; not operative |
| 24 | `CAN-009#amendment-history-moved` | Amendment history (moved) | Shared | Mixed | excluded | Superseded amendment history |
| 25 | `CAN-009#user-decision--canonical-roll-under-quality-resolution-2026-11-25` | User decision — canonical roll-under quality resolution (2026-11-25) | Shared | Approved | included |  |
| 26 | `CAN-009#approved-roll-under-workmanship-thresholds--2026-11-30` | Approved roll-under workmanship thresholds — 2026-11-30 | Shared | Approved | included |  |
| 27 | `CAN-009#crafting-and-other-rules` | Crafting and other rules | Shared | Approved | included |  |
| 28 | `CAN-009#proposed-crafting-data` | Proposed crafting data | Shared | Proposed | excluded | Proposed crafting data; inactive |
| 29 | `CAN-009#block-4-ordinary-crafting-at-the-table-author-direction-2026-12-09` | Block 4: ordinary crafting at the table (author direction 2026-12-09) | Shared | Approved | included |  |
| 30 | `CAN-009#progressive-crafting-repair-and-manufacturing--mapping-plan` | Progressive Crafting, Repair and Manufacturing — mapping plan | Shared | Approved | included |  |
| 31 | `CAN-009#discipline-map` | Discipline map | Shared | Approved | included |  |
| 32 | `CAN-009#progression-by-profile-blackbox-reference-profiles-optional` | Progression by profile (Blackbox reference profiles; optional) | Shared | Approved | excluded | Reference-profile progression |
| 33 | `CAN-009#equipment-and-repair-mapping` | Equipment and repair mapping | Shared | Approved | included |  |
| 34 | `CAN-009#supplier-contracts` | Supplier contracts | Shared | Approved | included |  |
| 35 | `CAN-009#recipe-record-and-dependencies` | Recipe record and dependencies | Shared | Approved | included |  |
| 36 | `CAN-009#work-sequence` | Work sequence | Shared | Approved | excluded | Reference-configuration work sequence |
| 37 | `CAN-009#crafting-disciplines-and-material-lots--proposed` | Crafting disciplines and material lots — Proposed | Shared | Proposed | excluded | Proposed disciplines/material lots (CRD/CM); inactive |
| 38 | `CAN-009#units` | Units | Shared | Approved | excluded | Proposed disciplines/material lots (CRD/CM); inactive |
| 39 | `CAN-009#disciplines` | Disciplines | Shared | Approved | excluded | Proposed disciplines/material lots (CRD/CM); inactive |
| 40 | `CAN-009#materials` | Materials | Shared | Approved | excluded | Proposed disciplines/material lots (CRD/CM); inactive |
| 41 | `CAN-009#from-a-package-to-an-inventory-entry` | From a package to an inventory entry | Shared | Approved | included |  |
| 42 | `CAN-009#container-and-package-crosswalk--proposed` | Container and package crosswalk — Proposed | Shared | Proposed | excluded | Proposed container crosswalk; inactive |
| 43 | `CAN-009#conditional-container-references` | Conditional container references | Shared | Approved | excluded | Proposed container crosswalk; inactive |
| 44 | `CAN-009#r-02-package-accounting-clarification--author-approved-2026-12-12` | R-02 package accounting clarification — author-approved 2026-12-12 | Shared | Approved | pointer-only | R-02 principle shown; per-archetype table pointer |
| 45 | `CAN-009#unresolved-package-references` | Unresolved package references | Shared | Approved | pointer-only | Principle shown; table pointer |
| 46 | `CAN-009#material-packages-and-specialty-tool-quotes--proposed` | Material packages and specialty tool quotes — Proposed | Shared | Proposed | excluded | Proposed material packages / tool candidates; inactive |
| 47 | `CAN-009#material-packages` | Material packages | Shared | Approved | excluded | Proposed material packages / tool candidates; inactive |
| 48 | `CAN-009#specialist-tool-candidates` | Specialist tool candidates | Shared | Mixed | excluded | Proposed material packages / tool candidates; inactive |
| 49 | `CAN-009#core-crafting-projects-and-output-definitions--proposed` | Core crafting projects and output definitions — Proposed | Shared | Proposed | excluded | Proposed core projects, outputs, recipes; inactive |
| 50 | `CAN-009#output-definitions` | Output definitions | Shared | Approved | excluded | Proposed core projects, outputs, recipes; inactive |
| 51 | `CAN-009#recipes` | Recipes | Shared | Approved | excluded | Proposed core projects, outputs, recipes; inactive |

### Construction (CAN-008) -> B1-Construction.md

| # | Row | Section | Audience | Index status | Disposition | Reason |
|---|---|---|---|---|---|---|
| 1 | `CAN-008#construction` | Construction | Shared | Approved | included |  |
| 2 | `CAN-008#u17--construction-full-owner-approved-provisions` | U17 — Construction: full owner-approved provisions | Shared | Mixed | included |  |
| 3 | `CAN-008#u17-01--construction-scale-and-competency-requirements` | U17-01 — Construction scale and competency requirements | Shared | Mixed | included |  |
| 4 | `CAN-008#u17-02--construction-labor-and-facility-templates` | U17-02 — Construction labor and facility templates | Shared | Mixed | included |  |
| 5 | `CAN-008#u17-03--construction-methods-and-site-conditions` | U17-03 — Construction methods and site conditions | Shared | Approved | included |  |
| 6 | `CAN-008#u17-04--construction-duration` | U17-04 — Construction duration | Shared | Approved | included |  |
| 7 | `CAN-008#u17-05--construction-checks-and-failure` | U17-05 — Construction checks and failure | Shared | Approved | included |  |
| 8 | `CAN-008#u17-06--large-construction-projects` | U17-06 — Large construction projects | Shared | Approved | included |  |
| 9 | `CAN-008#u17-07--construction-materials-and-procurement` | U17-07 — Construction materials and procurement | Shared | Mixed | included |  |
| 10 | `CAN-008#u17-08--infrastructure-construction` | U17-08 — Infrastructure construction | Shared | Mixed | included |  |
| 11 | `CAN-008#u17-09--mixed-construction-crews` | U17-09 — Mixed construction crews | Shared | Mixed | included |  |
| 12 | `CAN-008#cross-system-application` | Cross-system application | Shared | Approved | included |  |
| 13 | `CAN-008#f22-construction-and-settlements` | F22 Construction and Settlements | Shared | Approved | included |  |
| 14 | `CAN-008#settlement-record` | Settlement record | Shared | Approved | included |  |
| 15 | `CAN-008#settlement-scale-u18-02` | Settlement scale (U18-02) | Shared | Approved | included |  |
| 16 | `CAN-008#available-labor-u18-03` | Available labor (U18-03) | Shared | Approved | included |  |
| 17 | `CAN-008#settlement-condition-and-review-u18-04` | Settlement condition and review (U18-04) | Shared | Approved | included |  |
| 18 | `CAN-008#construction-and-operations` | Construction and operations | Shared | Approved | included |  |
| 19 | `CAN-008#governance-and-modes` | Governance and modes | Shared | Mixed | included |  |
| 20 | `CAN-008#approved-calibration-2026-11-25` | Approved calibration (2026-11-25) | Shared | Approved | excluded | Reference-configuration calibration |
| 21 | `CAN-008#construction-facilities-and-other-rules` | Construction, facilities and other rules | Shared | Approved | included |  |
| 22 | `CAN-008#current-calibration-pointer-2026-11-30-reconciliation` | Current calibration pointer (2026-11-30 reconciliation) | Shared | Approved | excluded | Reconciliation pointer; not operative |
| 23 | `CAN-008#maintenance-interval-pointer-2026-12-07` | Maintenance interval pointer (2026-12-07) | Shared | Approved | included |  |
| 24 | `CAN-008#f22d--construction-scale-extension-and-facility-mapping-mixed-classified-by-provision-cf-297` | F22D — Construction scale extension and facility mapping (Mixed, class | Shared | Mixed | included |  |
| 25 | `CAN-008#1-extension-of-the-approved-ladder` | 1. Extension of the approved ladder | Shared | Mixed | included |  |
| 26 | `CAN-008#2-hours-per-facility` | 2. Hours per facility | Shared | Approved | included |  |
| 27 | `CAN-008#3-competencies-materials-and-equipment-existing-records-only` | 3. Competencies, materials and equipment (existing records only) | Shared | Mixed | included |  |
| 28 | `CAN-008#4-consequences-for-the-author` | 4. Consequences for the author | Shared | Approved | excluded | Consequences-for-the-author discussion; not operative |
| 29 | `CAN-008#5-open-decisions` | 5. Open decisions | Shared | Mixed | excluded | Open decisions; not an operative rule |
| 30 | `CAN-008#6-crew-valuation-profile-mechanization-and-infrastructure-provisional-adjustable-defaults-dr-06-to-dr-09-added-2026-12-07` | 6. Crew valuation, profile mechanization and infrastructure (Provision | Shared | Provisional | included | shown with [PROVISIONAL] label |
| 31 | `CAN-008#61-five-things-kept-apart` | 6.1 Five things kept apart | Shared | Approved | included |  |
| 32 | `CAN-008#62-mixed-competency-crew-value-profile-value-unit` | 6.2 Mixed-competency crew value (profile value unit) | Shared | Mixed | included |  |
| 33 | `CAN-008#63-profile-mechanization` | 6.3 Profile mechanization | Shared | Approved | included |  |
| 34 | `CAN-008#63a-profile-and-site-factors-author-decision-dr-07-and-worked-comparison` | 6.3a Profile and site factors: author decision DR-07 and worked compar | Shared | Approved | included |  |
| 35 | `CAN-008#63b-n-1-crew-maximum-follows-the-profile-read-scale-author-direction-2026-12-09` | 6.3b N-1: crew maximum follows the profile-read scale (author directio | Shared | Approved | included |  |
| 36 | `CAN-008#64-infrastructure-without-floor-area` | 6.4 Infrastructure without floor area | Shared | Approved | included |  |
| 37 | `CAN-008#64a-infrastructure-rates-author-decision-dr-08-worked-examples-and-findings` | 6.4a Infrastructure rates: author decision DR-08, worked examples and | Shared | Mixed | included |  |
| 38 | `CAN-008#64b-competency-mapping-author-decision-d1-2026-12-09` | 6.4b Competency mapping: author decision D1 (2026-12-09) | Shared | Approved | included |  |
| 39 | `CAN-008#65-design-notes-74-reconciliation` | 6.5 DESIGN-NOTES 7.4 reconciliation | Shared | Approved | excluded | Design-notes reconciliation record; not operative |
| 40 | `CAN-008#65a-source-authority-and-generic-size-class-reconciliation-author-decision-dr-09-2026-12-09` | 6.5a Source authority and generic size-class reconciliation (author de | Shared | Mixed | included |  |
| 41 | `CAN-008#65b-generic-size-classes-base-profiles-and-the-wall-author-decision-d2-2026-12-09` | 6.5b Generic size classes: base, profiles and the wall (author decisio | Shared | Approved | included |  |
| 42 | `CAN-008#65c-ladder-governs-crews-projects-above-scale-10-are-divided-author-decision-2026-12-09-rf-47` | 6.5c Ladder governs crews; projects above scale 10 are divided (author | Shared | Mixed | included |  |
| 43 | `CAN-008#7-block-3-ordinary-construction-at-the-table-author-direction-2026-12-09` | 7. Block 3: ordinary construction at the table (author direction 2026- | Shared | Approved | included |  |
| 44 | `CAN-008#7a-crew-and-stage-record-r-031-2-5-and-6` | 7a. Crew and stage record (R-03.1, 2, 5 and 6) | Shared | Mixed | included |  |
| 45 | `CAN-008#paper-continuation-for-7a--one-project-one-material-account` | Paper continuation for §7a · one project, one material account | Shared | Approved | included |  |
| 46 | `CAN-008#7b-optional-material-planning-exercise-provisional-r-0334-and-710` | 7b. Optional material planning exercise (provisional R-03.3–4 and 7–10 | Shared | Mixed | included |  |
| 47 | `CAN-008#f22h--construction-materials-trade-units-and-equipment-mixed-classified-by-provision-cf-297` | F22H — Construction materials, trade units and equipment (Mixed, class | Shared | Mixed | included |  |
| 48 | `CAN-008#1-reuse-before-adding` | 1. Reuse before adding | Shared | Approved | pointer-only | Reuse-before-adding; pointer |
| 49 | `CAN-008#2-forms-trade-units-and-packages` | 2. Forms, trade units and packages | Shared | Approved | included |  |
| 50 | `CAN-008#3-profile-vu-approved-framework-only` | 3. Profile VU (approved framework only) | Shared | Approved | excluded | Profile VU framework note; profile-specific |
| 51 | `CAN-008#4-equipment` | 4. Equipment | Shared | Approved | excluded | Equipment section Proposed/profile-specific |
| 52 | `CAN-008#5-historical-eligibility-and-availability` | 5. Historical eligibility and availability | Shared | Mixed | excluded | Historical eligibility; profile-specific |
| 53 | `CAN-008#6-check-against-the-property-model` | 6. Check against the property model | Shared | Approved | excluded | Check against property model; analytical |
| 54 | `CAN-008#7-decision-history` | 7. Decision history | Shared | Approved | excluded | Decision history; not operative |
| 55 | `CAN-008#8-decision-of-2026-12-09-dr-14` | 8. Decision of 2026-12-09 (DR-14) | Shared | Mixed | included |  |
| 56 | `CAN-008#9-pricing-completion-author-directive-2026-12-10-rf-05-and-rf-07` | 9. Pricing completion (author directive 2026-12-10, RF-05 and RF-07) | Shared | Mixed | excluded | Pricing completion; reference prices |
| 57 | `CAN-008#exact-price-lookup-for-9` | Exact price lookup for §9 | Shared | Approved | pointer-only | Exact price lookup; pointer |
| 58 | `CAN-008#calibration-limits` | Calibration limits | Shared | Approved | excluded | Calibration limits; analytical |
| 59 | `CAN-008#construction-quantity-and-valuation-assumptions--proposed` | Construction quantity and valuation assumptions — Proposed | Shared | Proposed | excluded | Proposed quantity and valuation assumptions; inactive |
| 60 | `CAN-008#calibration` | Calibration | Shared | Approved | excluded | Proposed quantity and valuation assumptions; inactive |
| 61 | `CAN-008#author-rulings-d9-2026-12-13` | Author rulings D9 (2026-12-13) | Shared | Approved | excluded | Reference-configuration author rulings |

### Agriculture (CAN-002) -> B1-Agriculture-Husbandry.md

| # | Row | Section | Audience | Index status | Disposition | Reason |
|---|---|---|---|---|---|---|
| 1 | `CAN-002#agriculture` | Agriculture | Shared | Approved | included |  |
| 2 | `CAN-002#u17--agriculture-full-owner-approved-provisions` | U17 — Agriculture: full owner-approved provisions | Shared | Mixed | included |  |
| 3 | `CAN-002#u17-10--agricultural-production-framework` | U17-10 — Agricultural production framework | Shared | Approved | included |  |
| 4 | `CAN-002#u17-11--reference-crop-production` | U17-11 — Reference crop production | Shared | Approved | included |  |
| 5 | `CAN-002#u17-12--growing-conditions` | U17-12 — Growing conditions | Shared | Approved | included |  |
| 6 | `CAN-002#u17-13--agricultural-methods` | U17-13 — Agricultural methods | Shared | Approved | included |  |
| 7 | `CAN-002#u17-14--agricultural-land-and-labor` | U17-14 — Agricultural land and labor | Shared | Approved | included |  |
| 8 | `CAN-002#u17-15--seasonal-agriculture` | U17-15 — Seasonal agriculture | Shared | Approved | included |  |
| 9 | `CAN-002#u17-16--household-production-and-storage` | U17-16 — Household production and storage | Shared | Mixed | included |  |
| 10 | `CAN-002#u17-17--agricultural-tenancy` | U17-17 — Agricultural tenancy | Shared | Mixed | included |  |
| 11 | `CAN-002#u17-18--livestock` | U17-18 — Livestock | Shared | Mixed | included |  |
| 12 | `CAN-002#cross-system-application` | Cross-system application | Shared | Approved | included |  |
| 13 | `CAN-002#f20a--agricultural-production-procedure-reference-parameters-approved-2026-12-07-conversion-method-shortage-handling-and-livestock-structure-approved-2026-12-08-biological-and-food-energy-values-proposed-revision-5` | F20A — Agricultural production procedure (reference parameters approve | Shared | Approved | included |  |
| 14 | `CAN-002#1-units` | 1. Units | Shared | Approved | included |  |
| 15 | `CAN-002#2-crops-normal-year-human-powered-after-seed-retention-and-storage-loss` | 2. Crops (normal year, human-powered, after seed retention and storage | Shared | Approved | included |  |
| 16 | `CAN-002#3-growing-conditions` | 3. Growing conditions | Shared | Approved | included |  |
| 17 | `CAN-002#4-methods-field-labor-multiplier` | 4. Methods (field labor multiplier) | Shared | Approved | included |  |
| 18 | `CAN-002#5-household-surplus-and-other-work` | 5. Household, surplus and other work | Shared | Approved | included |  |
| 19 | `CAN-002#5a-production-ration-and-sale-units-proposed` | 5a. Production, ration and sale units (PROPOSED) | Shared | Approved | included |  |
| 20 | `CAN-002#5b-when-production-falls-short-approved-2026-12-08-as-a-mode-clarification-no-new-hunger-system` | 5b. When production falls short (approved 2026-12-08 as a mode clarifi | Shared | Approved | included |  |
| 21 | `CAN-002#5c-energy-bases-for-the-other-26-catalogue-foods-see-c5-below` | 5c. Energy bases for the other 26 catalogue foods (see C5 below) | Shared | Approved | included |  |
| 22 | `CAN-002#5c-i-approval-of-the-verified-energy-conversions-author-approved-2026-12-10-c5` | 5c-i. Approval of the verified energy conversions (author-approved 202 | Shared | Approved | included |  |
| 23 | `CAN-002#5c-ii-r-02--additional-food-conversions-author-approved-2026-12-12` | 5c-ii. R-02 — Additional food conversions (author-approved 2026-12-12) | Shared | Approved | included |  |
| 24 | `CAN-002#5d-food-price-policy-and-comparison-approved-2026-12-08-the-comparison-table-is-proposed` | 5d. Food price policy and comparison (approved 2026-12-08; the compari | Shared | Mixed | included |  |
| 25 | `CAN-002#6-livestock-structure-approved-2026-12-08-biological-figures-proposed` | 6. Livestock (structure approved 2026-12-08; biological figures PROPOS | Shared | Mixed | included |  |
| 26 | `CAN-002#7-profiles` | 7. Profiles | Shared | Approved | excluded | Reference-configuration profiles |
| 27 | `CAN-002#9a-output-to-wage-comparison-and-what-production-means-approved-2026-12-09-rf-70-option-a` | 9a. Output-to-wage comparison and what production means (approved 2026 | Shared | Approved | included |  |
| 28 | `CAN-002#10-open-decisions-for-the-creator` | 10. Open decisions for the creator | Shared | Approved | excluded | Open decisions; not an operative rule |
| 29 | `CAN-002#f20d-household-food-production-procedure-blackbox-reference-dead-zone` | F20D Household Food Production Procedure (Blackbox reference Dead Zone | Shared | Proposed | excluded | Proposed in the Index; inactive |
| 30 | `CAN-002#1-time-period-and-units` | 1. Time period and units | Shared | Approved | included |  |
| 31 | `CAN-002#2-records` | 2. Records | Shared | Approved | included |  |
| 32 | `CAN-002#3-rules-approved-in-dr-26c-and-where-they-apply` | 3. Rules approved in DR-26C and where they apply | Shared | Mixed | included |  |
| 33 | `CAN-002#4-the-household-cycle-in-order` | 4. The household cycle (in order) | Shared | Approved | included |  |
| 34 | `CAN-002#5-acreage-basis-and-the-184-acre-verification` | 5. Acreage basis and the 1.84-acre verification | Shared | Approved | included |  |
| 35 | `CAN-002#6-worked-results-four-persons-two-working-members-two-others-rations-a-year` | 6. Worked results (four persons: two working members, two others; rati | Shared | Approved | pointer-only | F20D worked results; pointer |
| 36 | `CAN-002#7-time-budget-finding-rf-86` | 7. Time-budget finding (RF-86) | Shared | Approved | excluded | Time-budget finding record |
| 37 | `CAN-002#8-economic-integration` | 8. Economic integration | Shared | Approved | excluded | Economic-integration analysis |
| 38 | `CAN-002#9-findings-and-remaining-dependencies` | 9. Findings and remaining dependencies | Shared | Mixed | excluded | Findings record |
| 39 | `CAN-002#10-approval-questions` | 10. Approval questions | Shared | Approved | excluded | Approval questions; not an operative rule |
| 40 | `CAN-002#11-shared-annual-labor-budget-rf-86-verified-2026-12-09` | 11. Shared annual labor budget (RF-86, verified 2026-12-09) | Shared | Mixed | included |  |
| 41 | `CAN-002#12-rf-70-reassessment-against-the-corrected-time-basis-2026-12-09` | 12. RF-70 reassessment against the corrected time basis (2026-12-09) | Shared | Approved | excluded | RF-70 reassessment record |
| 42 | `CAN-002#13-partial-labor-and-competencies-rf-87-and-rf-90-approved-2026-12-09` | 13. Partial labor and competencies (RF-87 and RF-90, approved 2026-12- | Shared | Approved | included |  |
| 43 | `CAN-002#14-affordability-on-the-shared-labor-budget-rf-86-correction-2026-12-09` | 14. Affordability on the shared labor budget (RF-86 correction, 2026-1 | Shared | Approved | pointer-only | Affordability results; pointer |
| 44 | `CAN-002#15-quarterly-labor-ledger-rf-94-2026-12-09` | 15. Quarterly labor ledger (RF-94, 2026-12-09) | Shared | Approved | included |  |
| 45 | `CAN-002#16-seasonal-labor-decisions-d-94a-d-94b-d-94c-2026-12-09` | 16. Seasonal labor decisions (D-94A, D-94B, D-94C; 2026-12-09) | Shared | Mixed | included |  |
| 46 | `CAN-002#16a-seasonal-worksheet-for-the-ten-step-household-cycle` | 16a. Seasonal worksheet for the ten-step household cycle | Shared | Approved | included |  |
| 47 | `CAN-002#seasonal-continuation-sheet--d-94a-and-f20d` | Seasonal continuation sheet · D-94A and F20D | Shared | Approved | included |  |
| 48 | `CAN-002#17-author-rulings-2026-12-13` | 17. Author rulings (2026-12-13) | Shared | Approved | included |  |
| 49 | `CAN-002#rf-89-seller-stock-d10` | RF-89 seller stock (D10) | Shared | Approved | included |  |
| 50 | `CAN-002#rf-92-competing-claims-d10` | RF-92 competing claims (D10) | Shared | Approved | included |  |
| 51 | `CAN-002#seasonal-labor-timing-rf-94-d11` | Seasonal labor timing, RF-94 (D11) | Shared | Approved | included |  |

### Animal Husbandry (CAN-088) -> B1-Agriculture-Husbandry.md

| # | Row | Section | Audience | Index status | Disposition | Reason |
|---|---|---|---|---|---|---|
| 1 | `CAN-088#animal-husbandry` | Animal Husbandry | Shared | Mixed | included |  |
| 2 | `CAN-088#1-scope-and-ownership` | 1. Scope and ownership | Shared | Approved | included |  |
| 3 | `CAN-088#2-module-status-and-switching` | 2. Module status and switching | Shared | Approved | included |  |
| 4 | `CAN-088#3-training-reuses-e11-m1` | 3. Training (reuses E11-M1) | Shared | Approved | included |  |
| 5 | `CAN-088#4-breeding-optional-off-by-default` | 4. Breeding (optional, off by default) | Shared | Mixed | included |  |
| 6 | `CAN-088#8-judgment-calls-and-acceptance` | 8. Judgment calls and acceptance | Shared | Approved | excluded | Judgment calls and acceptance record; not an operative rule |

### Property and Facilities (CAN-021) -> B1-Property-Facilities.md

| # | Row | Section | Audience | Index status | Disposition | Reason |
|---|---|---|---|---|---|---|
| 1 | `CAN-021#property-and-facilities` | Property and Facilities | Shared | Approved | included |  |
| 2 | `CAN-021#u17--property-and-facilities-full-owner-approved-provisions` | U17 — Property and facilities: full owner-approved provisions | Shared | Mixed | included |  |
| 3 | `CAN-021#u17-19--property-holding-categories` | U17-19 — Property holding categories | Shared | Approved | included |  |
| 4 | `CAN-021#u17-20--property-acquisition` | U17-20 — Property acquisition | Shared | Approved | included |  |
| 5 | `CAN-021#u17-21--starting-accommodation` | U17-21 — Starting accommodation | Shared | Approved | included |  |
| 6 | `CAN-021#u17-22--abandonment-and-disputed-ownership` | U17-22 — Abandonment and disputed ownership | Shared | Mixed | included |  |
| 7 | `CAN-021#u17-23--property-condition` | U17-23 — Property condition | Shared | Approved | included |  |
| 8 | `CAN-021#u17-24--maintenance` | U17-24 — Maintenance | Shared | Mixed | included |  |
| 9 | `CAN-021#u17-25--property-repair-and-restoration` | U17-25 — Property repair and restoration | Shared | Approved | included |  |
| 10 | `CAN-021#u17-26--property-economics` | U17-26 — Property economics | Shared | Mixed | included |  |
| 11 | `CAN-021#u17-27--facility-functions` | U17-27 — Facility functions | Shared | Approved | included |  |
| 12 | `CAN-021#u17-28--utilities` | U17-28 — Utilities | Shared | Approved | included |  |
| 13 | `CAN-021#u17-29--detailed-facility-capacity` | U17-29 — Detailed facility capacity | Shared | Mixed | included |  |
| 14 | `CAN-021#u17-30--economic-demand` | U17-30 — Economic demand | Shared | Approved | included |  |
| 15 | `CAN-021#cross-system-application` | Cross-system application | Shared | Approved | included |  |
| 16 | `CAN-021#f22a--property-businesses-and-headquarters` | F22A — Property, businesses and headquarters | Shared | Approved | included |  |
| 17 | `CAN-021#1-establish-the-premises` | 1. Establish the premises | Shared | Approved | included |  |
| 18 | `CAN-021#property-review-at-the-table-f22ag` | Property review at the table (F22A–G) | Shared | Approved | included |  |
| 19 | `CAN-021#2-operating-a-property` | 2. Operating a property | Shared | Approved | included |  |
| 20 | `CAN-021#4-property-card` | 4. Property card | Shared | Approved | included |  |
| 21 | `CAN-021#optional-business-demand-generation--owner-approved-2026-11-30` | Optional business demand generation — owner-approved 2026-11-30 | Shared | Approved | included |  |
| 22 | `CAN-021#f22b--property-acquisition-and-operating-costs-mixed-classified-by-provision-cf-298` | F22B — Property acquisition and operating costs (Mixed, classified by | Shared | Mixed | included |  |
| 23 | `CAN-021#1-what-already-exists-and-is-reused-unchanged` | 1. What already exists and is reused unchanged | Shared | Approved | included |  |
| 24 | `CAN-021#2-acquisition-routes-a-character-acquires-a-property-by-exactly-one-of-these` | 2. Acquisition routes (a character acquires a property by exactly one | Shared | Approved | included |  |
| 25 | `CAN-021#3-operating-costs-per-review-interval` | 3. Operating costs (per review interval) | Shared | Approved | included |  |
| 26 | `CAN-021#4-profiles` | 4. Profiles | Shared | Approved | excluded | Reference-configuration profiles |
| 27 | `CAN-021#5-open-decisions-for-the-creator` | 5. Open decisions for the creator | Shared | Mixed | excluded | Open decisions; not an operative rule |
| 28 | `CAN-021#6-real-property-financing-author-decision-a-3-applied-2026-12-10` | 6. Real-property financing (author decision A-3, applied 2026-12-10) | Shared | Approved | included |  |
| 29 | `CAN-021#f22c--property-maintenance-deterioration-damage-and-renovation` | F22C — Property maintenance, deterioration, damage and renovation | Shared | Mixed | included |  |
| 30 | `CAN-021#1-five-kinds-of-cost-kept-apart` | 1. Five kinds of cost, kept apart | Shared | Approved | included |  |
| 31 | `CAN-021#2-routine-maintenance-approved` | 2. Routine maintenance (approved) | Shared | Approved | included |  |
| 32 | `CAN-021#3-deterioration-thresholds-approved` | 3. Deterioration thresholds (approved) | Shared | Approved | included |  |
| 33 | `CAN-021#4-backlog-and-recovery-approved-2026-12-08-dr-05-option-b-gaps-in-4a` | 4. Backlog and recovery (approved 2026-12-08, DR-05 Option B; gaps in | Shared | Approved | included |  |
| 34 | `CAN-021#4a-calibration-note-and-closed-gaps` | 4a. Calibration note and closed gaps | Shared | Mixed | included |  |
| 35 | `CAN-021#4b-restoration-of-lost-condition-author-decision-a1-2026-12-10` | 4b. Restoration of lost condition (author decision A1, 2026-12-10) | Shared | Approved | included |  |
| 36 | `CAN-021#4c-unusable-property-author-decision-b1-2026-12-10` | 4c. Unusable property (author decision B1, 2026-12-10) | Shared | Approved | included |  |
| 37 | `CAN-021#5-small-residences-simplified-provisional-within-its-stated-scope-u17-24` | 5. Small residences (simplified; Provisional within its stated scope, | Shared | Provisional | included | shown with [PROVISIONAL] label |
| 38 | `CAN-021#6-consumables-and-damage` | 6. Consumables and damage | Shared | Approved | included |  |
| 39 | `CAN-021#6a-building-repair-by-condition-step-rf-100-author-direction-2026-12-09-provisional-working-alternatives-u17-25` | 6a. Building repair by condition step (RF-100, author direction 2026-1 | Shared | Provisional | included | shown with [PROVISIONAL] label |
| 40 | `CAN-021#6b-damage-event-record-and-classification-rf-100-approved-by-the-author-2026-12-09-recorded-event-outcomes-no-event-table` | 6b. Damage event record and classification (RF-100, approved by the au | Shared | Approved | included |  |
| 41 | `CAN-021#6c-depreciation-and-upkeep-are-distinct-funds-rf-58-approved-d5-2026-12-09` | 6c. Depreciation and upkeep are distinct funds (RF-58, approved D5, 20 | Shared | Approved | included |  |
| 42 | `CAN-021#6d-block-3-no-routine-property-accounting-author-direction-2026-12-09` | 6d. Block 3: no routine property accounting (author direction 2026-12- | Shared | Approved | included |  |
| 43 | `CAN-021#7-profiles` | 7. Profiles | Shared | Approved | excluded | Reference-configuration profiles |
| 44 | `CAN-021#f22e--minimal-ownership-and-claim-procedure` | F22E — Minimal ownership and claim procedure | Shared | Provisional | included | shown with [PROVISIONAL] label |
| 45 | `CAN-021#1-what-is-recorded-all-profiles` | 1. What is recorded (all profiles) | Shared | Approved | included |  |
| 46 | `CAN-021#2-the-three-procedures` | 2. The three procedures | Shared | Approved | pointer-only | Three procedures (PS-150 to 154); pointer |
| 47 | `CAN-021#3-no-market-profile-claim-ladder` | 3. No-market profile claim ladder | Shared | Approved | included |  |
| 48 | `CAN-021#3a-legitimate-explanations` | 3a. Legitimate explanations | Shared | Approved | included |  |
| 49 | `CAN-021#3b-jurisdiction` | 3b. Jurisdiction | Shared | Approved | included |  |
| 50 | `CAN-021#4-limits` | 4. Limits | Shared | Approved | included |  |
| 51 | `CAN-021#5-open` | 5. Open | Shared | Approved | excluded | Open items; not an operative rule |
| 52 | `CAN-021#f22f--facility-service-capacity-mixed-classified-by-provision-cf-298` | F22F — Facility service capacity (Mixed, classified by provision; CF-2 | Shared | Mixed | included |  |
| 53 | `CAN-021#1-rule` | 1. Rule | Shared | Approved | included |  |
| 54 | `CAN-021#2-simple-default-optional-detail` | 2. Simple default, optional detail | Shared | Approved | included |  |
| 55 | `CAN-021#3-function-units` | 3. Function units | Shared | Mixed | included |  |
| 56 | `CAN-021#4-installed-units-for-the-14-mapped-facilities` | 4. Installed units for the 14 mapped facilities | Shared | Approved | included |  |
| 57 | `CAN-021#5-worked-checks` | 5. Worked checks | Shared | Approved | excluded | Worked checks (examples); not shown |
| 58 | `CAN-021#6-open-decisions` | 6. Open decisions | Shared | Approved | excluded | Open decisions; not an operative rule |
| 59 | `CAN-021#7-author-decision-dr-10-and-recorded-findings-2026-12-09` | 7. Author decision DR-10 and recorded findings (2026-12-09) | Shared | Mixed | included |  |
| 60 | `CAN-021#8-author-decisions-d3-and-d4-2026-12-09` | 8. Author decisions D3 and D4 (2026-12-09) | Shared | Mixed | included |  |
| 61 | `CAN-021#9-block-3-utilities-as-three-states-and-simple-facility-operation-author-direction-2026-12-09` | 9. Block 3: utilities as three states and simple facility operation (a | Shared | Approved | included |  |
| 62 | `CAN-021#10-d4-numerical-correction-warehouse-storage-38-to-32-author-decision-2026-12-09-rf-50` | 10. D4 numerical correction: warehouse storage 38 to 32 (author decisi | Shared | Approved | included |  |
| 63 | `CAN-021#f22g--property-valuation-and-rental-reference-procedures-mixed-classified-by-provision-cf-297` | F22G — Property valuation and rental reference procedures (Mixed, clas | Shared | Mixed | included |  |
| 64 | `CAN-021#2-inputs-each-from-a-recorded-source` | 2. Inputs, each from a recorded source | Shared | Approved | included |  |
| 65 | `CAN-021#3-wages-used` | 3. Wages used | Shared | Approved | pointer-only | Wage table; pointer |
| 66 | `CAN-021#4-valuation-and-rental-reference` | 4. Valuation and rental reference | Shared | Mixed | included |  |
| 67 | `CAN-021#5-no-market-profile-land-use-value` | 5. No-market profile land use value | Shared | Mixed | included |  |
| 68 | `CAN-021#6-findings` | 6. Findings | Shared | Approved | excluded | Findings record |
| 69 | `CAN-021#7-open-decisions` | 7. Open decisions | Shared | Approved | excluded | Open decisions; not an operative rule |
| 70 | `CAN-021#8-author-decision-dr-11-and-recorded-findings-2026-12-09` | 8. Author decision DR-11 and recorded findings (2026-12-09) | Shared | Mixed | included |  |
| 71 | `CAN-021#9-author-decision-dr-12-market-profile-wage-mapping-2026-12-09` | 9. Author decision DR-12: Market profile wage mapping (2026-12-09) | Shared | Mixed | included |  |
| 72 | `CAN-021#9a-author-decisions-rf-62-and-rf-64-reference-wage-table-and-disrupted-market-profile-inheritance-2026-12-09-option-b` | 9a. Author decisions RF-62 and RF-64: reference wage table and disrupt | Shared | Approved | included |  |
| 73 | `CAN-021#10-author-decision-dr-13-no-market-profile-land-value-2026-12-09` | 10. Author decision DR-13: No-market profile land value (2026-12-09) | Shared | Approved | included |  |
| 74 | `CAN-021#11-author-decision-rf-08-market-and-disrupted-market-profiles-land-quote-2026-12-09-option-a` | 11. Author decision RF-08: market and disrupted-market profiles land q | Shared | Proposed | excluded | Proposed (RF-08 land quote); inactive |
| 75 | `CAN-021#12-n-2-residential-upkeep-and-the-household-maintenance-allowance-author-direction-2026-12-09` | 12. N-2: residential upkeep and the household maintenance allowance (a | Shared | Mixed | included |  |
| 76 | `CAN-021#13-building-materials-basis-rf-57-and-rf-98-author-direction-2026-12-09` | 13. Building materials basis (RF-57 and RF-98, author direction 2026-1 | Shared | Mixed | included |  |
| 77 | `CAN-021#14-market-profile-lease-accounting-rf-99-option-b-author-direction-2026-12-09` | 14. Market profile lease accounting (RF-99, Option B, author direction | Shared | Approved | included |  |
| 78 | `CAN-021#15-depreciation-and-upkeep-reconciliation-rf-58-approved-d5-2026-12-09` | 15. Depreciation and upkeep reconciliation (RF-58, approved D5, 2026-1 | Shared | Approved | included |  |
| 79 | `CAN-021#16-block-2-assigned-basic-living-replaces-standardized-residential-rent-and-affordability-author-direction-2026-12-09` | 16. Block 2: assigned basic living replaces standardized residential r | Shared | Approved | included |  |
| 80 | `CAN-021#17-block-3-valuation-and-rent-are-optional-detail-author-direction-2026-12-09` | 17. Block 3: valuation and rent are optional detail (author direction | Shared | Approved | included |  |
| 81 | `CAN-021#paper-service-and-obligation-check` | Paper service and obligation check | Shared | Approved | included |  |
| 82 | `CAN-021#author-ruling-d10-2026-12-13` | Author ruling D10 (2026-12-13) | Shared | Mixed | included |  |

### Economics and Trade (CAN-011) -> B1-Economics-Trade.md

| # | Row | Section | Audience | Index status | Disposition | Reason |
|---|---|---|---|---|---|---|
| 1 | `CAN-011#economics-and-trade` | Economics and Trade | Shared | Approved | included |  |
| 2 | `CAN-011#u17-connection--agricultural-and-property-transactions` | U17 connection — agricultural and property transactions | Shared | Approved | included |  |
| 3 | `CAN-011#u13--full-recovered-owner-approved-design-provisions` | U13 — Full recovered owner-approved design provisions | Shared | Mixed | included |  |
| 4 | `CAN-011#1-universal-economic-framework` | 1. Universal economic framework | Shared | Approved | included |  |
| 5 | `CAN-011#2-universal-currency-system` | 2. Universal currency system | Shared | Approved | included |  |
| 6 | `CAN-011#3-universal-transaction-procedure` | 3. Universal transaction procedure | Shared | Approved | included |  |
| 7 | `CAN-011#4-market-conditions-and-scarcity` | 4. Market conditions and scarcity | Shared | Approved | included |  |
| 8 | `CAN-011#5-starting-wealth` | 5. Starting wealth | Shared | Approved | included |  |
| 9 | `CAN-011#6-income-and-employment` | 6. Income and employment | Shared | Approved | included |  |
| 10 | `CAN-011#7-lifestyle-and-living-expenses` | 7. Lifestyle and living expenses | Shared | Approved | included |  |
| 11 | `CAN-011#8-labor-valuation` | 8. Labor valuation | Shared | Approved | included |  |
| 12 | `CAN-011#9-banking-credit-and-financial-institutions` | 9. Banking, credit and financial institutions | Shared | Approved | included |  |
| 13 | `CAN-011#10-trade-and-commercial-activity` | 10. Trade and commercial activity | Shared | Approved | included |  |
| 14 | `CAN-011#11-regional-and-settlement-economies` | 11. Regional and settlement economies | Shared | Approved | included |  |
| 15 | `CAN-011#12-optional-abstract-wealth-system` | 12. Optional abstract wealth system | Shared | Approved | included |  |
| 16 | `CAN-011#13-economic-complexity-configurations` | 13. Economic complexity configurations | Shared | Approved | included |  |
| 17 | `CAN-011#14-decisions-requiring-approval` | 14. Decisions requiring approval | Shared | Mixed | excluded | Decision list; not an operative rule |
| 18 | `CAN-011#related-authority-and-source-qualifications` | Related authority and source qualifications | Shared | Approved | excluded | Source-qualification list; not an operative rule |
| 19 | `CAN-011#u13--rebuilt-universal-procedures` | U13 — Rebuilt universal procedures | Shared | Approved | included |  |
| 20 | `CAN-011#economic-reference-procedures` | Economic reference procedures | Shared | Mixed | included |  |
| 21 | `CAN-011#owner-approved-universal-application--u13` | Owner-approved universal application — U13 | Shared | Approved | included |  |
| 22 | `CAN-011#catalogue-lookup-across-profile-behaviors` | Catalogue lookup across profile behaviors | Shared | Mixed | included |  |
| 23 | `CAN-011#paper-market-and-household-reconciliation` | Paper market and household reconciliation | Shared* | Approved | included |  |
| 24 | `CAN-011#f18-economics-and-trade` | F18 Economics and Trade | Shared | Approved | included |  |
| 25 | `CAN-011#markets-and-value` | Markets and value | Shared | Approved | included |  |
| 26 | `CAN-011#transactions` | Transactions | Shared | Approved | included |  |
| 27 | `CAN-011#starting-funds-and-standard-monthly-accounting-simplified-owner-approved-2026-11-26` | Starting funds and standard monthly accounting (simplified; owner-appr | Shared | Mixed | included |  |
| 28 | `CAN-011#approved-calibration-2026-11-25` | Approved calibration (2026-11-25) | Shared | Approved | excluded | Reference-configuration calibration |
| 29 | `CAN-011#purchases-delivery-and-consumption` | Purchases, delivery and consumption | Shared | Approved | included |  |
| 30 | `CAN-011#purchase-financing-f18b` | Purchase financing (F18B) | Shared | Approved | included |  |
| 31 | `CAN-011#basic-banking--cindrix-financial-owner-approved-2026-12-03` | Basic banking — Cindrix Financial (owner-approved 2026-12-03) | Shared | Approved | included |  |
| 32 | `CAN-011#unified-financial-procedure--reconciliation-2026-12-03` | Unified financial procedure — reconciliation (2026-12-03) | Shared | Approved | included |  |
| 33 | `CAN-011#resale-barter-and-compensation-owner-approved-d3d9d10-2026-12-03` | Resale, barter and compensation (owner-approved D3/D9/D10, 2026-12-03) | Shared | Approved | included |  |
| 34 | `CAN-011#market-profile-resale-listings-author-approved-2026-12-14-d-p4-02` | Market profile resale listings (author-approved 2026-12-14, D-P4-02) | Shared | Approved | included |  |
| 35 | `CAN-011#block-4-buying-selling-scavenging-and-resupply-at-the-table-author-direction-2026-12-09` | Block 4: buying, selling, scavenging and resupply at the table (author | Shared | Mixed | included |  |
| 36 | `CAN-011#f18a--lifestyle-and-income-calibration` | F18A — Lifestyle and Income Calibration | Shared | Mixed | included |  |
| 37 | `CAN-011#0-simple-monthly-model-block-1-simplification-author-direction-2026-12-09` | 0. Simple monthly model (Block 1 simplification, author direction 2026 | Shared | Approved | included |  |
| 38 | `CAN-011#1-monthly-lifestyle-reference-cost` | 1. Monthly lifestyle reference cost | Shared | Mixed | included |  |
| 39 | `CAN-011#2-net-monthly-income-ladder` | 2. Net monthly income ladder | Shared | Mixed | included |  |
| 40 | `CAN-011#3-the-monthly-line` | 3. The monthly line | Shared | Approved | included |  |
| 41 | `CAN-011#4-other-profile-behaviors-and-means` | 4. Other profile behaviors and Means | Shared | Approved | included |  |
| 42 | `CAN-011#purchase-financing-integration` | Purchase financing integration | Shared | Approved | included |  |
| 43 | `CAN-011#reconciled-monthly-processing` | Reconciled monthly processing | Shared | Approved | included |  |
| 44 | `CAN-011#f18b--cindrix-financial-and-purchase-financing` | F18B — Cindrix Financial and purchase financing | Shared | Approved | included |  |
| 45 | `CAN-011#1-setting-and-scope` | 1. Setting and scope | Shared | Approved | included |  |
| 46 | `CAN-011#2-eligibility-and-terms` | 2. Eligibility and terms | Shared | Approved | included |  |
| 47 | `CAN-011#3-calculation` | 3. Calculation | Shared | Approved | pointer-only | F18B numeric defaults Proposed; procedure shown, numbers not |
| 48 | `CAN-011#4-monthly-processing` | 4. Monthly processing | Shared | Approved | included |  |
| 49 | `CAN-011#5-purchases-and-profile` | 5. Purchases and profile | Shared | Approved | included |  |
| 50 | `CAN-011#5a-financing-at-character-creation-author-decision-rf-01-2026-12-09` | 5a. Financing at character creation (author decision RF-01, 2026-12-09 | Shared | Approved | included |  |
| 51 | `CAN-011#7-repossession-and-campaign-scoped-financial-history-owner-direction-2026-12-03` | 7. Repossession and campaign-scoped financial history (owner direction | Shared | Approved | included |  |
| 52 | `CAN-011#8-reconciled-financing-boundaries` | 8. Reconciled financing boundaries | Shared | Approved | included |  |
| 53 | `CAN-011#f18c-disrupted-market-profile-market-procedure-and-gm-worksheet` | F18C disrupted-market profile market procedure and GM worksheet | Shared | Mixed | included |  |
| 54 | `CAN-011#1-market-state-per-market-and-supply-category` | 1. Market state (per market and supply category) | Shared | Approved | included |  |
| 55 | `CAN-011#2-price` | 2. Price | Shared | Approved | included |  |
| 56 | `CAN-011#3-purchase-and-rationing-limits-by-category` | 3. Purchase and rationing limits by category | Shared | Approved | included |  |
| 57 | `CAN-011#4-selling-to-a-market` | 4. Selling to a market | Shared | Approved | included |  |
| 58 | `CAN-011#5-gm-worksheet` | 5. GM worksheet | Shared | Approved | pointer-only | F18C GM worksheet; pointer |
| 59 | `CAN-011#validation-cases-all-in-dollars` | Validation cases (all in dollars) | Shared | Approved | excluded | Validation cases (worked examples); not shown |
| 60 | `CAN-011#decision-of-2026-12-09-dr-20` | Decision of 2026-12-09 (DR-20) | Shared | Mixed | included |  |
| 61 | `CAN-011#proposed-food-price-comparisons` | Proposed food price comparisons | Shared | Proposed | excluded | Proposed food-price comparisons; inactive |
| 62 | `CAN-011#no-change` | No Change | Shared | Approved | excluded | Proposed food-price comparisons; inactive |
| 63 | `CAN-011#excluded` | Excluded | Shared | Approved | excluded | Proposed food-price comparisons; inactive |
| 64 | `CAN-011#observed` | Observed | Shared | Approved | excluded | Proposed food-price comparisons; inactive |
| 65 | `CAN-011#rows` | Rows | Shared | Approved | excluded | Proposed food-price comparisons; inactive |
| 66 | `CAN-011#counts` | Counts | Shared | Approved | excluded | Proposed food-price comparisons; inactive |
| 67 | `CAN-011#proposed-household-affordability-scenarios` | Proposed household affordability scenarios | Shared | Proposed | excluded | Proposed household affordability scenarios; inactive |
| 68 | `CAN-011#parameters` | Parameters | Shared | Approved | excluded | Proposed household affordability scenarios; inactive |
| 69 | `CAN-011#individual-level-1` | Individual Level 1 | Shared | Approved | excluded | Proposed household affordability scenarios; inactive |
| 70 | `CAN-011#individual-skilled-level-3` | Individual Skilled Level 3 | Shared | Approved | excluded | Proposed household affordability scenarios; inactive |
| 71 | `CAN-011#single-income-household-4` | Single Income Household 4 | Shared | Approved | excluded | Proposed household affordability scenarios; inactive |
| 72 | `CAN-011#two-income-household-4` | Two Income Household 4 | Shared | Approved | excluded | Proposed household affordability scenarios; inactive |
| 73 | `CAN-011#subsistence-farming-household` | Subsistence Farming Household | Shared | Approved | excluded | Proposed household affordability scenarios; inactive |
| 74 | `CAN-011#trade-supplement-poor-year` | Trade Supplement Poor Year | Shared | Approved | excluded | Proposed household affordability scenarios; inactive |
| 75 | `CAN-011#seasonal-shortage-sensitivity` | Seasonal Shortage Sensitivity | Shared | Approved | excluded | Proposed household affordability scenarios; inactive |
| 76 | `CAN-011#recovery-after-poor-year` | Recovery After Poor Year | Shared | Approved | excluded | Proposed household affordability scenarios; inactive |
| 77 | `CAN-011#gm-10--economy-scarcity-and-monthly-finances` | GM-10 — Economy, Scarcity and Monthly Finances | GM | Approved | excluded | GM-only, covered by RR-B3 (GM-10 wrapper) |
| 78 | `CAN-011#starting-funds-contemporary-us-baseline-2026` | Starting funds (contemporary US baseline, 2026) | Shared | Approved | included |  |
| 79 | `CAN-011#once-per-month-accounting` | Once-per-month accounting | Shared | Approved | included |  |
| 80 | `CAN-011#scarcity-and-access-f18` | Scarcity and access (F18) | Shared | Mixed | included |  |
| 81 | `CAN-011#optional-means-alternative-never-combine-with-cash-accounting` | Optional Means alternative (never combine with cash accounting) | Shared | Approved | included |  |
| 82 | `CAN-011#local-market-card` | Local market card | Shared | Approved | included |  |
| 83 | `CAN-011#purchase-financing-quick-reference-f18b` | Purchase financing quick reference (F18B) | Shared | Mixed | included |  |
| 84 | `CAN-011#exceptional-repossession-f18b-7` | Exceptional repossession (F18B §7) | Shared | Approved | included |  |
| 85 | `CAN-011#basic-banking-quick-reference` | Basic banking quick reference | Shared | Approved | included |  |
| 86 | `CAN-011#unified-monthly-finance-reminder` | Unified monthly finance reminder | Shared | Approved | included |  |
| 87 | `CAN-011#optional-business-demand-approved-2026-11-30` | Optional business demand (approved 2026-11-30) | Shared* | Approved | included |  |
| 88 | `CAN-011#fictional-marketplace-operations` | Fictional marketplace operations | GM | Mixed | excluded | GM-audience rows: GM-only, covered by RR-B3 |
| 89 | `CAN-011#checkout-defaults` | Checkout defaults | GM | Approved | excluded | GM-audience rows: GM-only, covered by RR-B3 |
| 90 | `CAN-011#logistics` | Logistics | GM | Approved | excluded | GM-audience rows: GM-only, covered by RR-B3 |
| 91 | `CAN-011#behavior-by-profile-behavior` | Behavior by profile behavior | GM | Approved | excluded | GM-audience rows: GM-only, covered by RR-B3 |
| 92 | `CAN-011#cross-system-reconciliation-addendum` | Cross-system reconciliation addendum | GM | Approved | excluded | GM-audience rows: GM-only, covered by RR-B3 |
| 93 | `CAN-011#cindrix-financial-purchase-financing-2026-12-03` | Cindrix Financial purchase financing (2026-12-03) | GM | Approved | excluded | GM-audience rows: GM-only, covered by RR-B3 |
| 94 | `CAN-011#repossession-history-and-subsequent-financing` | Repossession history and subsequent financing | GM | Approved | excluded | GM-audience rows: GM-only, covered by RR-B3 |
| 95 | `CAN-011#basic-banking-checkout` | Basic banking checkout | GM | Approved | excluded | GM-audience rows: GM-only, covered by RR-B3 |
| 96 | `CAN-011#unified-financial-transaction-boundary` | Unified financial transaction boundary | GM | Approved | excluded | GM-audience rows: GM-only, covered by RR-B3 |

### Mounted and Vehicle Combat (CAN-084) -> B1-Mounted-Vehicle-Vessels-Mass.md

| # | Row | Section | Audience | Index status | Disposition | Reason |
|---|---|---|---|---|---|---|
| 1 | `CAN-084#mounted-and-vehicle-combat` | Mounted and Vehicle Combat | Shared | Approved | included |  |
| 2 | `CAN-084#1-scope-and-ownership` | 1. Scope and ownership | Shared | Approved | included |  |
| 3 | `CAN-084#2-module-status-and-switching` | 2. Module status and switching | Shared | Approved | included |  |
| 4 | `CAN-084#3-the-mounted-combat-starting-values-e12-ma-d01-development-plan-decision-15` | 3. The mounted combat starting values (E12-Ma-D01, Development Plan De | Shared | Approved | included |  |
| 5 | `CAN-084#4-rider-and-mount-in-one-turn-e12-ma-d02-binding-clarification-23` | 4. Rider and mount in one turn (E12-Ma-D02, binding clarification 23) | Shared | Approved | included |  |
| 6 | `CAN-084#5-the-mounted-charge-e12-ma-d03` | 5. The mounted charge (E12-Ma-D03) | Shared | Approved | included |  |
| 7 | `CAN-084#6-falls-thrown-riders-and-frightened-mounts-e12-ma-d04-binding-clarification-24` | 6. Falls, thrown riders and frightened mounts (E12-Ma-D04, binding cla | Shared | Approved | included |  |
| 8 | `CAN-084#7-crews-and-stations-e12-ma-d05-binding-clarification-25` | 7. Crews and stations (E12-Ma-D05, binding clarification 25) | Shared | Approved | included |  |
| 9 | `CAN-084#8-boarding-and-pursuit-e12-ma-d06-binding-clarification-26` | 8. Boarding and pursuit (E12-Ma-D06, binding clarification 26) | Shared | Approved | included |  |
| 10 | `CAN-084#9-disabled-vehicles-and-occupants-e12-ma-d07-binding-clarification-27` | 9. Disabled vehicles and occupants (E12-Ma-D07, binding clarification | Shared | Approved | included |  |
| 11 | `CAN-084#10-the-vehicle-record-additional-fields` | 10. The vehicle record (additional fields) | Shared | Approved | included |  |

### Large Vessels and Spacecraft (CAN-089) -> B1-Mounted-Vehicle-Vessels-Mass.md

| # | Row | Section | Audience | Index status | Disposition | Reason |
|---|---|---|---|---|---|---|
| 1 | `CAN-089#large-vessels-and-spacecraft` | Large Vessels and Spacecraft | Shared | Approved | included |  |
| 2 | `CAN-089#1-scope-and-ownership` | 1. Scope and ownership | Shared | Approved | included |  |
| 3 | `CAN-089#2-module-status-and-switching` | 2. Module status and switching | Shared | Approved | included |  |
| 4 | `CAN-089#3-large-vessels-as-collectives-of-sections-e12-mc-d01-binding-clarification-29` | 3. Large vessels as collectives of sections (E12-Mc-D01, binding clari | Shared | Approved | included |  |
| 5 | `CAN-089#4-spacecraft-e12-mc-d02` | 4. Spacecraft (E12-Mc-D02) | Shared | Approved | included |  |
| 6 | `CAN-089#5-vessel-weapons-e12-mc-d03` | 5. Vessel weapons (E12-Mc-D03) | Shared | Approved | included |  |
| 7 | `CAN-089#6-voyages-e12-mc-d04` | 6. Voyages (E12-Mc-D04) | Shared | Approved | included |  |

### Mass Conflict and Sieges (CAN-091) -> B1-Mounted-Vehicle-Vessels-Mass.md

| # | Row | Section | Audience | Index status | Disposition | Reason |
|---|---|---|---|---|---|---|
| 1 | `CAN-091#mass-conflict-and-sieges` | Mass Conflict and Sieges | Shared | Mixed | included |  |
| 2 | `CAN-091#1-scope-and-ownership` | 1. Scope and ownership | Shared | Approved | included |  |
| 3 | `CAN-091#2-module-status-and-switching` | 2. Module status and switching | Shared | Approved | included |  |
| 4 | `CAN-091#3-mass-combat-is-the-f12c-clash-extended-e13-m1-d01-plan-decision-16` | 3. Mass combat is the F12C clash, extended (E13-M1-D01, plan Decision | Shared | Approved | included |  |
| 5 | `CAN-091#4-the-battle-e13-m1-d02` | 4. The battle (E13-M1-D02) | Shared | Approved | included |  |
| 6 | `CAN-091#5-the-force-record-e13-m1-d03-clarifications-30-and-31` | 5. The force record (E13-M1-D03, clarifications 30 and 31) | Shared | Approved | included |  |
| 7 | `CAN-091#6-fortifications-and-sieges-e13-m1-d04-clarification-31` | 6. Fortifications and sieges (E13-M1-D04, clarification 31) | Shared | Approved | included |  |
| 8 | `CAN-091#7-losses-and-recovery-e13-m1-d05` | 7. Losses and recovery (E13-M1-D05) | Shared | Approved | included |  |
