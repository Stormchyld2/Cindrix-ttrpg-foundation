# Character Creation Worksheet Verification

**Digital checks only. Self-verification, not independent verification. No physical print, handwriting, human usability or playtest check was performed.** Closing Package 2 (owner decision 2026-12-25, section 2). Forms: [Creation Worksheet folder](../../../Characters/Character%20Sheets/Printable%20Forms/Creation%20Worksheet/README.md). Authoritative worksheet: [Character Creation Worksheet](../../../Characters/Character%20Creation%20Worksheet.md). Procedure: [Character Creation 7.1.2 to 7.1.16](../../../Rules%20and%20Mechanics/Character%20Creation.md#712-character-creation-stages).

## 1. Stage and requirement coverage

| Source item | Worksheet location |
|---|---|
| Authoritative section 1 Campaign and rules (character/player, campaign and profile, rules revision date, modules and tracking mode, campaign limits and starting-resource entry) | Part 1, Stage 01 (plus a line for GM-approved exceptions) |
| Stage 02 concept (7.1.4) | Part 1, Stage 02 |
| Stage 03 backgrounds, custom O-ID (7.1.6); authoritative section 3 primary/secondary rows | Part 1 Stage 03; Part 2 Stage 06 table |
| Authoritative section 2 attributes: method marks, ledger rows (start 30 each = 210, reclaimed up to 15, spent 135 + reclaimed, generated 345, primary award 5, species change 0 net, age trade 0 net, final 350) | Part 1 Stage 04 ledger, every row and total |
| Standard Array values 65, 60, 55, 50, 45, 40, 30 used once | Part 1 Stage 04 checkboxes |
| Random generation pairs, A + B + 30, partner 100 − first, fixed 45 | Part 1 Stage 04 table |
| Starting age, native primary award applied once, age trade (one, up to 5 points) | Part 1 Stage 04 |
| Authoritative 2A species: profile ID, change sums to zero, limits after change and trade, no grants | Part 1 Stage 03 species line and Stage 04 species/age line; fuller species record is the Species Profile module sheet |
| Stage 05 derived statistics (7.1.12) | Part 2 Stage 05 check (values live on sheet page 1) |
| Stage 06 skill bases floor(Base/2), occupational 100 total, 30 cap, alternative skill (one, listed, relevance, GM approval), secondaries +10/+5/+5, redistribution for the +30 cap (7.1.7, 7.1.8) | Part 2 Stage 06 |
| Stage 07 personal points, 20 per skill, 25 at age 50+, ceiling 85 | Part 2 Stage 07 |
| Stage 08 competencies: ID, source, level, prerequisite evidence, personal points; budget, spent, CDR total | Part 2 Stage 08 |
| Stage 09 specializations and qualifications (7.1.10) | Part 2 Stage 09 |
| Stages 10-11 history and one primary advantage with verification (7.1.11) | Part 3 |
| Stage 12 starting resources: funds, kit and access terms, starting assets and acquisition route, debts (7.1.13, F18) | Part 3 Stage 12 |
| Authoritative section 6 transition history | Part 3 transition table (4 columns as authoritative) |
| Stage 13 validation: the 12 ordered checks, severity class (error, warning, informational), exceptions table (7.1.14, F07.10) | Part 3 |
| Stage 14 finalization outcome, date, player, GM; ruleset version | Part 3 and footer line "Rules revision date" |
| 7.1.15 dependency revalidation | Instructions page |
| Instructions separated from working fields | Instructions page (separate file and PDF) |

Authoritative-worksheet items I could not place: none. Items intentionally not duplicated (finished-sheet content): derived statistic formulas and values, per-skill Occ./Pers. columns beyond the creation allocation table, equipment, funds balances, dossier (all on sheet pages 1 to 5). Campaign-configured values (personal skill points, personal competency budget, starting funds, campaign limits) are blank and tagged CAMPAIGN; no game-specific default (BP/SL/DZ budgets, currency amounts) is printed. The personal-skill pool line states that the authoritative worksheet records 100, as a pointer, not a default.

## 2. Essential calculations printed, verified in context

210 start and 135 + reclaimed (authoritative worksheet, 7 x 30); 345 generated score and 350 final Base (7.1.5: seven scores total 345, then add the five permanent Base points of the primary row); standard array values and random-pair formulas (7.1.5 and authoritative worksheet); limits 15 plus award through 80 and age-trade bands (F07A 2.4: one trade of up to 5 points, total stays 350); skill base floor(Base/2) (7.1.7); occupational 100 total with 30 per skill, personal 20 per skill and 25 once at age 50+, ceiling 85 (7.1.2 note under Creation budgets at a glance; 7.1.8; F07A 2.4); species change after the primary award and before any age trade, sums to zero (7.1.2 species note). Read in the rule text, not by number search.

## 3. Digital results

| File | Pages | Size | Min rendered font | Clipped cells | Spare vertical space above footer | Empty write-in cells |
|---|---:|---|---:|---:|---:|---:|
| Part 1 (stages 01 to 04) | 1 | 612 x 792 pt | 9 pt | 0 | 57 px | 90 |
| Part 2 (stages 05 to 09) | 1 | 612 x 792 pt | 9 pt | 0 | 71 px | 141 |
| Part 3 (stages 10 to 14) | 1 | 612 x 792 pt | 9 pt | 0 | 165 px | 45 |
| Complete working set | 3 | 612 x 792 pt | 9 pt | 0 | as above | 276 |
| Instructions | 1 | 612 x 792 pt | 9 pt | 0 | 263 px | 0 |

Method: HTML masters rendered in headless Chromium (playwright; scripts outside the repository), printed to PDF at CSS page size; page count and size from pdfinfo; minimum font from computed styles of every text node; clipping from scrollWidth/scrollHeight of every table cell; page-fit from the lowest content edge against the footer. All rendered pages were viewed as images; layout is monochrome and uses only borders and text labels. Portrait was kept for all pages because no table needs more than the 8.5 in width. 9 pt is the owner's provisional working minimum, subject to physical readability testing. Links: relative links in the README and this file checked by script, 0 broken.

## 4. Not done

Physical printing, pencil and erasing on paper, readability at 9 pt, human creation test (time to complete, errors), playtest, independent verification. Updates needed outside this fork's ownership: Characters/Character Sheets/README.md and Guide 11 should list the printable worksheet (Guide 11 currently says there is no printable form), and the field-coverage file Character Sheet Guide Coverage.md row for the worksheet.
