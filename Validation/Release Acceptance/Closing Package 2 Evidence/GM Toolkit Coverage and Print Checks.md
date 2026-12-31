GM ONLY — do not hand to players

# GM Toolkit Coverage and Print Checks

| Field | Value |
|---|---|
| Aid | Gamemaster Reference Toolkit: coverage record and digital print checks |
| Kind | Coverage record (evidence, not authority) |
| Audience | Owner and verifiers; GM-only |
| Foundation baseline | Foundation as of Closing Package 1 corrections (CF-305) |
| Aid revision | CP2-1 (2026-12-25), updated after the owner's Closing Package 2 rejection directive section 5 |
| Controlling rules | RD-028, RD-029, PL-001 (as updated by CF-296), `Templates/PHASE-4-PRODUCTION-STANDARD.md`, `Development/CANON-RULE-LEVEL-INDEX.md` |
| Modules required | None (paper, theater of the mind) |

The toolkit is in [`Game Master/GM Tools and Tables/Toolkit/`](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/README.md). It contains 55 reference inserts (16 core, 39 optional-module) and 7 writable worksheets: **62 sheets**, each a derived aid, not rules authority. This update adds 22 inserts (opt-18 to opt-39) and one worksheet (ws-07). No new mechanics or values were introduced. Nothing here is a physical validation, a playtest or a calibration. The check authority is the lead's pending Authority Reconciliation: no files existed in `Validation/Release Acceptance/Authority Reconciliation/` when last checked, so still-Unresolved index passages are labeled, not certified.

## 1. Digital checks (performed, all 62 sheets re-run)

Method: each HTML master was rendered in headless Chromium (Playwright, print media) and printed to PDF with the page size taken from CSS (`@page` 11 in x 8.5 in, 0.5 in margin). Scripts are kept outside the repository. Page count and size come from `pdfinfo`. Overflow is the rendered `scrollHeight` minus `clientHeight` of the content box (`oh`), and `scrollWidth` minus `clientWidth` (`ow`), in CSS pixels; the content box is 10 in x 7.5 in (960 x 720 px). Minimum font is the smallest computed font size of any rendered text, in points. Grayscale: each PDF was rasterized at 72 dpi and counted for pixels whose red, green and blue values differ by more than 8; ink is the percentage of pixels with red below 128.

### Summary

| Check | Result |
|---|---|
| Sheets checked | 62 of 62 |
| PDF page count | 1 page for 62 of 62 |
| PDF page size | 792 x 612 pt (11 x 8.5 in, Letter landscape) for 62 of 62 |
| Text overflow (vertical) | 0 px for 62 of 62 |
| Text overflow (horizontal, including the three-column container) | 0 px for 62 of 62 |
| Minimum rendered font size | 9 pt for 62 of 62 (required minimum 9 pt) |
| Colored pixels in grayscale check | 0 across 62 of 62 (link color was changed to black in `print.css` after the first run showed blue links) |
| Ink coverage range | 4.2% to 13% |
| Lowest and highest used bottom edge of content (px of 720) | 276 and 613 |
| Link integrity | See section 2 |

### Per-sheet results

The column "Columns overflow (px)" is the horizontal overflow of the three-column container, which is how multi-column text overflow appears.

| Sheet | PDF pages | PDF page size | Overflow vertical (px) | Overflow horizontal (px) | Columns overflow (px) | Min font (pt) | Content bottom (px of 720) | Colored pixels | Ink (%) |
|---|---|---|---|---|---|---|---|---|---|
| core-01-d100-resolution | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 564 | 0 | 8.9 |
| core-02-modifiers-help-retries | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 498 | 0 | 6.9 |
| core-03-chance-and-circumstance-rolls | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 276 | 0 | 5.2 |
| core-04-time-and-actions | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 448 | 0 | 6.7 |
| core-05-standard-actions | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 613 | 0 | 6.4 |
| core-06-combat-sequence | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 411 | 0 | 4.2 |
| core-07-harm-and-area-effects | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 409 | 0 | 6.6 |
| core-08-conditions | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 484 | 0 | 6.8 |
| core-09-injury-and-stabilization | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 426 | 0 | 6.2 |
| core-10-recovery | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 506 | 0 | 6.9 |
| core-11-extended-tasks-progress | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 378 | 0 | 5.6 |
| core-12-extended-tasks-cooperation | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 369 | 0 | 4.6 |
| core-13-npc-records | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 455 | 0 | 8 |
| core-14-npc-morale-withdrawal | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 576 | 0 | 9.2 |
| core-15-social-resolution | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 484 | 0 | 9.4 |
| core-16-stress-and-pressure | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 436 | 0 | 8.1 |
| opt-01-resource-depletion | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 516 | 0 | 7.8 |
| opt-02-resource-availability | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 526 | 0 | 8.9 |
| opt-03-survival-and-deprivation | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 558 | 0 | 8.2 |
| opt-04-environmental-hazards | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 541 | 0 | 6.6 |
| opt-05-travel-and-exertion | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 520 | 0 | 10.9 |
| opt-06-factions-and-projects | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 557 | 0 | 8.2 |
| opt-07-world-events-and-calendar | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 435 | 0 | 6.7 |
| opt-08-world-time-passing | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 434 | 0 | 6.6 |
| opt-09-ability-use | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 326 | 0 | 4.4 |
| opt-10-ability-action-cost-duration | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 336 | 0 | 4.6 |
| opt-11-rituals | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 542 | 0 | 7 |
| opt-12-mounted-and-vehicle-combat | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 307 | 0 | 4.5 |
| opt-13-vehicle-crews-boarding | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 339 | 0 | 4.5 |
| opt-14-large-vessels-and-spacecraft | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 565 | 0 | 6.5 |
| opt-15-mass-conflict-and-sieges | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 418 | 0 | 7.8 |
| opt-16-battle-characters-sieges | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 364 | 0 | 6.1 |
| opt-17-casting-a-spell | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 501 | 0 | 7.3 |
| opt-18-character-management | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 493 | 0 | 7.7 |
| opt-19-carrying-capacity-and-encumbrance | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 483 | 0 | 6.9 |
| opt-20-equipment-records-condition-availability | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 509 | 0 | 8.1 |
| opt-21-followers-and-hirelings | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 555 | 0 | 8.5 |
| opt-22-facility-capacity-and-services | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 343 | 0 | 6 |
| opt-23-facility-utilities-and-function-units | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 413 | 0 | 7.9 |
| opt-24-random-tables-rt01-rt03 | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 591 | 0 | 13 |
| opt-25-random-tables-rt04-rt06 | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 589 | 0 | 12.9 |
| opt-26-random-tables-rt07-rt09 | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 468 | 0 | 12.8 |
| opt-27-random-tables-rt10-and-generators | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 485 | 0 | 7.6 |
| opt-28-disease-and-poison | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 518 | 0 | 7.3 |
| opt-29-investigation-and-evidence | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 470 | 0 | 6.6 |
| opt-30-investigation-security-alert-operations | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 470 | 0 | 7.7 |
| opt-31-psychic-abilities | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 415 | 0 | 5.9 |
| opt-32-divine-and-supernatural-abilities | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 380 | 0 | 6.1 |
| opt-33-summoning-and-binding | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 507 | 0 | 6.7 |
| opt-34-transformation-and-forms | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 510 | 0 | 5.9 |
| opt-35-alchemy-curses-and-corruption | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 501 | 0 | 6.1 |
| opt-36-technology-devices-and-power | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 380 | 0 | 5.2 |
| opt-37-technology-robots-scenes-fields | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 513 | 0 | 6.2 |
| opt-38-enchantment-record-and-charges | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 387 | 0 | 5.3 |
| opt-39-enchantment-host-damage-transfer-identification | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 469 | 0 | 7 |
| ws-01-encounter-preparation | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 560 | 0 | 9.3 |
| ws-02-encounter-round-tracker | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 436 | 0 | 7.4 |
| ws-03-npc-record-crossreference | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 397 | 0 | 7.3 |
| ws-04-gm-resource-records | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 508 | 0 | 11.3 |
| ws-05-campaign-events-and-clocks | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 463 | 0 | 9.4 |
| ws-06-session-record | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 431 | 0 | 6.6 |
| ws-07-independent-progress-and-danger | 1 | 792 x 612 pts (letter) | 0 | 0 | 0 | 9 | 533 | 0 | 10.9 |

## 2. Link integrity (performed)

Relative links were checked in every Markdown and HTML file under `Game Master/GM Tools and Tables/Toolkit/` (Markdown links and every `href`). Targets were tested for existence by path (anchors were not resolved). Relative links tested: 209. Broken: 0. The Markdown files elsewhere under `Game Master/GM Tools and Tables/` were scanned in the earlier run (0 broken) and were not changed. opt-18 links to the Development Ledger and Credential Record under `Characters/Character Sheets/`; if that file is renamed, the link must be updated. Audience check: none of the 41 sheets marked SHARED (21 are GM ONLY) carries a GM ONLY band.

## 3. Physical validation (NOT performed)

None of the following was performed, and none is claimed: pocket clearance in the Master's Tome, printer margins on real printers, font readability on paper at the 9 pt minimum, a physical print test, an insertion test, handwriting space on paper (writable lines on opt-29, ws-07 and the older worksheets), photocopying and repeated use, A4 output, and any playtest of the sheets or arrangements. The 0.5 in margins, 9 pt minimum and 10 x 7.5 in content box are proposals. See the [Print Instructions](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/PRINT-INSTRUCTIONS.md).

## 4. Directive section 5 subject coverage

| Subject | Sheets | What is and is not on them |
|---|---|---|
| Character management | [opt-18](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-18-character-management.html) | Record, advancement D20 bands, attribute checkpoints; the record is the owning sheet, no second tracker |
| Equipment | [opt-19](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-19-carrying-capacity-and-encumbrance.html), [opt-20](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-20-equipment-records-condition-availability.html) | Capacity, load, bands, condition, availability. Standard play keeps abstract ration accounting; a ration is 2,000 kcal of food energy, not a mass |
| Settlements and followers | [opt-21](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-21-followers-and-hirelings.html), [opt-22](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-22-facility-capacity-and-services.html), [opt-23](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-23-facility-utilities-and-function-units.html) | F23A [PROVISIONAL] followers; F22F capacity, rated services, utilities and function units [PROVISIONAL]. Other F23 sections (Unresolved) are not shown. Settlement values are Provisional |
| Random generation | [opt-24](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-24-random-tables-rt01-rt03.html) to [opt-27](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-27-random-tables-rt10-and-generators.html) | RT-01 to RT-10 reproduced exactly from GM-11 (approved working GM guidance, playtest required), GM ONLY; replace and skip allowed as the source states. Only existing approved random tables are used |
| Disease | [opt-28](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-28-disease-and-poison.html) | Effect types, intervals, recovery, rest and exposure, treatment. Disease profiles D-01 to D-12 and the epidemic clock are not on this Shared sheet |
| Investigation and evidence | [opt-29](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-29-investigation-and-evidence.html), [opt-30](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-30-investigation-security-alert-operations.html) | Grade rows and operation beats shown. **The specialized objective and trace target numbers are not printed** (finding R-3: source conflict, reconciliation pending); marked [UNRESOLVED: see Findings] |
| Psychic abilities | [opt-31](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-31-psychic-abilities.html) | E07-M1 contact, consent, limits |
| Divine abilities | [opt-32](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-32-divine-and-supernatural-abilities.html) | Divine and supernatural limits |
| Summoning | [opt-33](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-33-summoning-and-binding.html) | Command limit, binding, ending |
| Transformation | [opt-34](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-34-transformation-and-forms.html) | Forms, states, willing or unwilling, return |
| Alchemy | [opt-35](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-35-alchemy-curses-and-corruption.html) | Alchemy, curses, corruption |
| Technology | [opt-36](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-36-technology-devices-and-power.html), [opt-37](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-37-technology-robots-scenes-fields.html) | Devices, power, robots, scenes, fields |
| Advanced enchantment | [opt-38](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-38-enchantment-record-and-charges.html), [opt-39](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/inserts/opt-39-enchantment-host-damage-transfer-identification.html) | Rituals and Enchantment Part 2: record, charges, host states, damage, transfer, identification |
| Independent progress and danger worksheet | [ws-07](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/worksheets/ws-07-independent-progress-and-danger.html) (GM ONLY) | UPT sizes 4/6/8/12, progress table, danger tracker. It is for work with no owning tracker; the owning subsystem's requirements are never bypassed, and it does not duplicate ws-05 or core-11/12 state |

Where a subject has **no approved GM-screen procedure**, this record says so: (a) hazard (H-xx) and animal (AN-xx) catalogue entries are game catalogue entries, not reproduced; (b) a separate boss record, a complete example of play, and a check-record sheet were not built; (c) settlement demand and similar open items are in the source as unresolved or provisional (finding R-5) and are printed only as labeled; (d) investigation specialized target numbers have no agreed value yet (R-3).

## 5. RD-028 items

| RD-028 item | Where satisfied | Status |
|---|---|---|
| 1 Printable screen inserts and standalone sheets; GM chooses display and loose paper | 55 inserts and 7 worksheets, each single-page and independently printable; [Panel Selection](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/PANEL-ARRANGEMENTS.md) | Built |
| 2 Master's Tome 3 panels, 11.5 x 10 in, Letter inserts; verify fit against physical screen | [Master's Tome configuration](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/configurations/master-s-tome.md); inserts at Letter landscape | Built; fit verification not performed |
| 3 Common core and optional inserts; no fixed three panels or all sheets | core-01 to core-16, opt-01 to opt-39; arrangements are non-binding; three-panel Master's Tome default plus configurable alternatives | Built |
| 4 Core content | As before: core-01 to core-16 | Built |
| 5 Optional content | opt-01 to opt-39 (adds character management, equipment, followers, settlements, random generation, disease, investigation, supernatural modules, technology, enchantment Part 2) | Built; gaps in section 6 |
| 6 Worksheets: encounter preparation, NPCs, progress/danger, regional availability, campaign events | ws-01 to ws-07; ws-07 is the independent progress and danger worksheet | Built |
| 7 Reference-only distinguished from writable | Manifest column "Reference or writable" | Built |
| 8 Source-linked, versioned content; classifications and GM-only preserved | Controlling rules, revision CP2-1, status labels and GM ONLY bands on every sheet | Built |
| 9 Branding and catalogue substitution without changing procedures; paper first | Genre-neutral; catalogues not reproduced; no software | Built (no branding layer) |
| 10 Print-ready layouts and editable masters; letter fit, margins, orientation; consider A4 | HTML masters, shared `print.css`, PDFs; digital checks in section 1; [A4 note](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/configurations/a4-note.md) | Digital checks done; physical evaluation not performed; A4 not produced |
| 11 Artwork optional and separate | No artwork | Not built (optional) |
| 12 Manifest of title, purpose, modules, owning rules, version, page size, intended use | [Manifest](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/MANIFEST.md): 62 rows, total stated | Built |

## 6. PL-001 resource coverage

| PL-001 coverage area | Where satisfied | Status |
|---|---|---|
| Core mechanics | core-01, 02, 03; opt-18 | Partial. No sheet describes attributes or skills as such beyond opt-18 advancement |
| Combat | core-04 to 07; ws-02 | Built; Proposed actions (Aim, Hide as an action, Hunker down, Ready, Delay, special surprise procedure) excluded (R-6) |
| Health and conditions | core-08 to 10; opt-04; opt-28 | Built (disease on opt-28; GM-only disease profiles not on the sheet) |
| Character management | opt-18, opt-19 | Built |
| Encounter management | core-04, 14; ws-01 to ws-03 | Built; no separate boss record |
| Social interaction | core-15; ws-03 | Partial. Law and authority (F16A, F16B) are pointers only |
| Exploration and survival | opt-03, 04, 05; ws-04 | Built; navigation only as far as opt-05 and opt-14 state it |
| Equipment | opt-19, opt-20 | Built (crafting and repair only as the equipment records state) |
| Organizations | opt-06, opt-21, 22, 23 | Built; F23 standing, independent actions, territory and projects (Approved, CF-056/CF-057) are on opt-06; settlement values Provisional |
| World simulation | opt-07, 08; ws-05 | Built |
| Supernatural modules | opt-09, 10, 11, 17, 31 to 39 | Built for the listed modules |
| Specialized combat | opt-12 to 16 | Built |
| Campaign management | ws-01, ws-03, ws-05, ws-06, ws-07 | Partial. Session record is GM-18 minimum; plot threads and notes beyond that are not built |
| Random generation | opt-24 to opt-27 | Built from approved tables RT-01 to RT-10 only |
| Session Zero | pointer on ws-06 to the GM-16 worksheet in [Campaign Management](../../../Game%20Master/Campaign%20Management.md) | Pointer, not duplicated |
| Recovered GM-02 and GM-15 material (CF-078): complete example of play | none | Not built |
| Recovered: one-page combat round sequence | core-06 | Built |
| Recovered: copyable encounter, check and extended-task records | ws-01, ws-02, core-11, core-12, ws-07 | Partial. No separate check record sheet |
| Recovered: "decide whether and what to roll" table with retry example | core-01, core-02 | Built |
| Four-sheet recommended set | not adopted as mandatory | Default is three panels with alternates; see Panel Selection |

## 7. In-context value verification

Values were checked by reading the controlling paragraph in the rule file, not by finding the number elsewhere. A summary aid (the Rules Reference sheets) was used only as a reading aid. Checked in context:

| Sheet | Claim | Controlling text read | Verdict |
|---|---|---|---|
| opt-18 | Skill advancement: D100 roll strictly above the current underlying value succeeds; 40 active hours per mark; attribute checkpoint after 30 in-world days | Advancement and Training, mark and checkpoint paragraphs (lines 275, 278, 482) | Matches |
| opt-19 | C = effective STR x 1.10231 lb, Athletics multiplier, rounded down to the ounce | Inventory Rules line 338 | Matches |
| opt-19 | Overloaded: Stealth and Athletics −20, Close Combat and Firearms −10 | Inventory Rules lines 128, 420 | Matches |
| opt-19 | Water 2.1 lb per US quart | Inventory Rules item (d), author-approved 2026-12-10; applies to Advanced and Simulation load. The first draft of opt-19 and the Rules Reference aid A-11 stated it without that scope; opt-19 now states the scope | Corrected |
| opt-20 | A ration unit is 2,000 kcal of food energy, not a mass (RF-103) | Inventory Rules paragraph beginning "and by author decision 2026-12-10 none will be" | Matches |
| opt-21 | Command limit max(1, floor(PRE/25)); starting standings; price tiers | Optional Rules line 489 and F23A text; Mounted and Vehicle Combat line 50 uses the same limit | Matches; [PROVISIONAL] kept |
| opt-22, 23 | Service rating 6/5/4/3/2/1/0 by delivered share; capacity = min(installed, staffing, input); function-unit rows and utility need table | Property and Facilities lines 115, 204 and function-unit table | Matches; utility need table cells are R-5 (shown [PROVISIONAL]) |
| opt-24 to 27 | RT-01 to RT-10 entries | Parsed programmatically from the tables in Game Master Rules (GM-11) and compared to the output | Matches |
| opt-28 | Recovery progress is half the interval count rounded up; rest +10 and exposure −10; treatment removes one interval once per illness | Disease and Poison rules, paragraphs at lines 113, 116, 123–126, 152–153, 162–163 | Matches |
| opt-29, 30 | Grade rows 3 and 4 (−20/8, −30/12); operation 3 to 6 beats; Noticed −10 | Investigation rules, grade table and operation paragraph | Matches; specialized targets 2/3/3/5 and defender trace progress 3/6 restored in the rejection-correction round (R-3) |
| opt-33, 34 | Command limit and form formulas; 350-point total not applicable | Summoning and Transformation section 3 | Matches |
| opt-36, 37 | Fields passive and active; one existing reaction | Technology rules | Matches |
| opt-38, 39 | Host states; protection cap of 3 and range 0 to 3 | Rituals and Enchantment Part 2 | Matches |
| ws-07 | UPT sizes 4/6/8/12; +2 exceptional; assisted +5/+10 | Extended tasks (UPT) rule | Matches |

Two statements in my own first drafts were corrected after in-context reading: an ammunition and valuables reference to the wrong page of a record, and a transformation line that said a form change on a player character is "not available" (replaced with the source's willing/unwilling statement).

## 7a. Rejection-correction round: in-context verification (CF-305 follow-up)

Method: the sheet text was extracted and each claim read against the controlling paragraph in context (value, condition, preset or module applicability, exception, outcome); tables were compared row by row with a script that requires every cell of a sheet row to occur, in order, in a single source table row (an any-number-anywhere match was not used); unmatched rows (204 of 554 table rows, mostly re-laid-out or transposed tables and two-column procedure lists) were read by hand. Cited CAN references were re-derived from the rebuilt Rule-Level Index (no Unresolved row remains).

**Read in full against the controlling text (no value, condition or exception error found):** core-01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 14, 16 (Resolution R01 to R06 and GM-01, Combat F12/F12B, Time and Actions F11/F11A, Injuries and Recovery, Universal Progress Tracking, NPCs E10.2/E10.5/E10.6, Psychology). Initiative modifier table recomputed from floor((I-50)/10) for every band; success-chance table at T = 10, 30, 50, 70, 90 recomputed from the degree bands; stress thresholds recomputed for P = 50.

**Table rows hand-checked against the source after the script flagged them:** opt-18 (training multipliers 1.50, 1.75, 2.00), opt-19 (encumbrance bands and penalties), opt-21 (standing bands), opt-22/opt-23 (function units: food 100 sq ft and 2.5 staff, water 0 and 1, power 0 and 2, transport 1,000 and 2), opt-03 (deprivation counts and penalties), opt-30 (grade table, with the grade 0 to 4 rows matching Investigation).

| Sheet | Error or gap found | Before | After |
|---|---|---|---|
| core-13 | Omitted approved GM-05 content now classified (Mixed) | Section 2 and 3 tagged [UNRESOLVED]; no profile-adaptation step; no support-skill rule; no carry row | Tagged [PROVISIONAL] (OD-31 working defaults, calibration pending); step 5 (contextual deficit) added; supporting skills 15 below the lead (minimum 15); base carry STR x 0.5 kg (= STR x 1.10231 lb) with the F17A adjustment added |
| core-15, ws-03 | Stale "unresolved in the Index" citation notes | Standing and GM-05 cited as unresolved | Standing cited as Approved (CF-056, CF-057); note removed |
| opt-06 | Entire sheet tagged [UNRESOLVED] | "Shown as written; not certified" | Standing, independent actions, territory, influence and projects shown as Approved (U18-05 to U18-07, CF-059); base faction-record field list and preset phrases stated as not shown (no separate approval located) |
| opt-15, opt-16 | [UNRESOLVED] tag on F12C forces | Unresolved | Provisional (approved for provisional tabletop use; approval is not balance validation) |
| opt-21 | F23 faction sections "not shown" | Unresolved, not shown | Points to opt-06 |
| opt-30 | R-3: specialized targets omitted | "Not printed; two statements differ" | Both quantities stated separately: tracker sizes 4/6/8/12 (CF-052, CF-053) and the specialized complex-objective targets 2/3/3/5 for grades 1 to 4, defender trace progress 3 (grades 1 to 2) and 6 (grades 3 to 4); grade 0 has no target (Investigation, physical grade paragraph) |
| ws-06 | GM-18 tagged [UNRESOLVED] | Unresolved | Approved GM guidance (2026-12-01) and the minimum session record (U20-D05, CF-072) |
| core-01, core-06 | R-7: signed margin named but undefined | "Compare degree, then signed margin" | Definition added from Resolution before-the-roll step 4: final target minus natural D100 roll, larger wins, equal is a tie |
| all 62 | Status-class footer | "[UNRESOLVED] = classification unresolved ... not certified" | "No section is Unresolved in the Rule-Level Index after the CF-305 reconciliation; Mixed sections show only their Approved and Provisional parts" |

**Not verifiable or not completed in this pass (stated, not claimed):**
- The remaining optional-module sheets (opt-01, 02, 04, 05, 07 to 17, 20, 24 to 29, 31 to 39 and ws-01 to ws-05, ws-07) were checked only by the row-matching script, the cited-status audit (every cited CAN row's status taken from the rebuilt index; all cited rows are Approved except Mixed rows, whose provisional and proposed parts the sheets already label or exclude) and the earlier authors' in-context reading recorded in section 7. They were not re-read line by line in this round. Independent verification should sample them.
- No new inserts were built for F23 content beyond opt-06 and for GM-18 or E17/E18 content beyond ws-06, because the sheets already carry the operative E17-M2/E18 procedures and no further approved GM-screen procedure was identified; this is a judgment, not a verified negative.
- opt-19 states that water at 2.1 lb per US quart applies to Advanced and Simulation load only (Inventory Rules item (d)); Rules Reference A-11 states it without that scope (not a toolkit file; reported to the lead).
- No physical print, insertion, readability, handwriting-space, photocopy or A4 check was performed.

Digital re-run after the edits (all 62 sheets): 62 of 62 render to exactly 1 page of 792 x 612 pt; 0 px vertical and horizontal overflow; minimum rendered font 9 pt; 0 colored pixels in the grayscale render; per-sheet figures in `/tmp/t1/results.json` and the table in section 1 (unchanged within rounding).

## 8. Findings (exact)

1. **Unresolved classification (R-1), resolved in the index.** The CF-305 reconciliation classified every formerly Unresolved row (GM-05 Mixed, F12C forces Provisional, F23 standing, independent actions, territory and projects Approved, GM-18 and its worksheets Approved GM guidance). The sheets core-13, core-15, opt-06, opt-15, opt-16, opt-21, ws-03 and ws-06 were corrected in the rejection-correction round and carry no [UNRESOLVED] tag. Open owner confirmations O-1 to O-3, C-1 to C-5, G-1 and D-1 to D-3 are listed in the Index Rebuild Record.
2. **Aim, Ready, Delay, dedicated Hide, Hunker down, special surprise procedure (R-6).** Resolved by Decision F as recorded in Time and Actions F11A Marking: Proposed, inactive, deferred outside v1.0. Excluded from all inserts; core-05 names them as not active.
3. **Catalogues not reproduced.** The hazard (H-xx) and animal (AN-xx) catalogues are Blackbox-derived configurable catalogues classified Provisional in the Index. They are not reproduced; opt-04 states the one exposure procedure and points to the game's own entries.
4. **Provisional numbers shown.** F12C force-clash values (marked (P)), Resource Depletion and Availability numerics and table figures (provisional working defaults), and several F19B travel and F19C hazard values (approved, playtest required) appear with [PROVISIONAL] or [PLAYTEST] labels.
5. **Coverage gaps remaining.** Not built: a complete example of play, a separate boss record, a check-record sheet, and plot-thread or notes sheets beyond GM-18. Everything else in the directive section 5 list is covered in section 4.
6. **A4.** No A4 variant was produced or tested; the A4 content box is shorter (about 7.27 in) than the 7.5 in the sheets use.
7. **Panel arrangements.** The default and alternate arrangements are design suggestions, not tested in use.
8. **Blank panel assignments.** The configuration records leave the panel assignments blank for the GM to fill in.
9. **R-3 investigation security target numbers: resolved.** 4/6/8/12 are the tracker sizes (CF-052, CF-053); 2/3/3/5 are the separately preserved specialized complex-objective targets; defender trace progress is 3 (grades 1 to 2) and 6 (grades 3 to 4). opt-30 now prints both quantities and says they differ in kind.
10. **F23 content.** Standing, independent actions, territory and influence, and projects are on opt-06; F23A followers on opt-21. The base faction-record field list and the preset phrases in Change and continuity (baseline text with no separate approval located; owner confirmation O-1) are not shown.
11. **R-5 utility need table.** The cells are shown [PROVISIONAL] (CF-305); settlement demand has no set rule in the source.
12. **F22F values.** Facility capacity, service and function-unit values are Provisional.
13. **Water mass scope.** The 2.1 lb per quart rule is author-approved for Advanced and Simulation load only. The Rules Reference aid A-11 states it without that scope; owner or Rules Reference maintainer should correct the aid. This toolkit states the scope.
14. **Random tables.** The RT example entries lean modern; the source allows replace and skip, and the sheets say so. They are approved working guidance, playtest required.

Registers (Decision, Change, Development, Master) are not updated by this record.

## CF-316 — optional D100 and ordinary harm lookup (2026-12-31)

Added one shared, optional reference insert core-01a; 56 inserts and 7 worksheets (63 PDFs), without changing configuration or adding a required sheet. Exact R06 cutoff and F12 pre-armor harm values, source statuses unchanged. Digital verification: 9,900 clamped target/roll cases and 1,280 ordinary harm/armor combinations; one US Letter landscape PDF generated using ReportLab, visually reviewed. PDF SHA-256 `7a1bb4ce9065daf90c20c56f99f58d9e4b926bebf64ab124715c8a3887b7dee3`. HTML source equivalent but not freshly printed (Chromium browser binary unavailable); independent verification and physical table use remain outstanding. Prior historical 62-sheet checks remain a record of the earlier package.

## CF-317 — separate optional lookup aids (2026-12-31)

Owner-approved replacement of the combined CF-316 reference with two independent shared aids; the original remains preserved intact in [Archive](../../../Archive/Superseded%20Material/CF-316%20Combined%20Lookup/README.md). Current inventory: 57 reference inserts (18 core, 39 optional modules), 7 worksheets, 64 HTML/PDF pairs; the two new Markdown files are alternate reference formats, not extra sheets. D100 lookup: 99 targets (9,900 cases); harm: 16 profile/degree rows (1,280 D20/armor outcomes). Both PDF tables extracted and compared to the original values, with one US Letter landscape page each, all text at least 9 pt, and visual review showing no clipping or overlap. PDF SHA-256: D100 `d4737f41a89b20f26851929896ddfbfab43ce945c011b8ea3401b94ad316b458`; harm `6c9a523b7678a8558fb0fc3a84c2456800c45fa0ae499c37a76d4b6b34b3d0c5`. ReportLab rendering directly from shared data used because the browser binary was unavailable; fresh print render of editable HTML and independent verification not performed. Historical 62/63-sheet checks describe their respective prior revisions. Physical testing belongs to derived-game validation.
