GM ONLY — do not hand to players

# GM Toolkit Coverage and Print Checks

| Field | Value |
|---|---|
| Aid | Gamemaster Reference Toolkit: coverage record and digital print checks |
| Kind | Coverage record (evidence, not authority) |
| Audience | Owner and verifiers; GM-only |
| Foundation baseline | Foundation as of Closing Package 1 corrections (CF-305) |
| Aid revision | CP2-1 (2026-12-25) |
| Controlling rules | RD-028, RD-029, PL-001 (as updated by CF-296), `Templates/PHASE-4-PRODUCTION-STANDARD.md`, `Development/CANON-RULE-LEVEL-INDEX.md` |
| Modules required | None (paper, theater of the mind) |

The toolkit is in [`Game Master/GM Tools and Tables/Toolkit/`](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/README.md). It contains 33 reference inserts and 6 writable worksheets (39 sheets), each a derived aid, not rules authority.

## 1. Digital checks (performed)

Method: each HTML master was rendered in headless Chromium (Playwright, print media) and printed to PDF with the page size taken from CSS (`@page` 11 in x 8.5 in, 0.5 in margin). Scripts are kept outside the repository. Page count and size come from `pdfinfo`. Overflow is the rendered `scrollHeight` minus `clientHeight` of the content box (`oh`), and `scrollWidth` minus `clientWidth` (`ow`), in CSS pixels; the content box is 10 in x 7.5 in (960 x 720 px). Minimum font is the smallest computed font size of any rendered text, in points. Grayscale: each PDF was rasterized at 72 dpi and counted for pixels whose red, green and blue values differ by more than 8; ink is the percentage of pixels with red below 128.

### Summary

| Check | Result |
|---|---|
| Sheets checked | 39 of 39 |
| PDF page count | 1 page for 39 of 39 |
| PDF page size | 792 x 612 pt (11 x 8.5 in, Letter landscape) for 39 of 39 |
| Text overflow (vertical) | 0 px for 39 of 39 |
| Text overflow (horizontal) | 0 px for 39 of 39 |
| Minimum rendered font size | 9.0 pt for 39 of 39 (required minimum 9 pt) |
| Colored pixels in grayscale check | 0 across 39 of 39 |
| Ink coverage range | 6.3% to 12.2% |
| Lowest and highest used bottom edge of content (px of 720) | 244 and 582 |
| Link integrity | See section 2 |

### Per-sheet results

| Sheet | PDF pages | PDF page size | Overflow vertical (px) | Overflow horizontal (px) | Right overflow (px) | Min font (pt) | Content bottom (px of 720) | Colored pixels | Ink (%) |
|---|---|---|---|---|---|---|---|---|---|
| core-01-d100-resolution | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 532 | 0 | 11.0 |
| core-02-modifiers-help-retries | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 467 | 0 | 8.8 |
| core-03-chance-and-circumstance-rolls | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 244 | 0 | 6.3 |
| core-04-time-and-actions | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 417 | 0 | 9.2 |
| core-05-standard-actions | 1 | 792 x 612 pts | 0 | 0 | -327 | 9 | 582 | 0 | 8.0 |
| core-06-combat-sequence | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 380 | 0 | 6.9 |
| core-07-harm-and-area-effects | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 378 | 0 | 8.1 |
| core-08-conditions | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 452 | 0 | 8.5 |
| core-09-injury-and-stabilization | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 394 | 0 | 8.0 |
| core-10-recovery | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 474 | 0 | 8.5 |
| core-11-extended-tasks-progress | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 347 | 0 | 7.1 |
| core-12-extended-tasks-cooperation | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 338 | 0 | 6.9 |
| core-13-npc-records | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 399 | 0 | 9.1 |
| core-14-npc-morale-withdrawal | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 520 | 0 | 10.6 |
| core-15-social-resolution | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 427 | 0 | 10.6 |
| core-16-stress-and-pressure | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 405 | 0 | 9.3 |
| opt-01-resource-depletion | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 459 | 0 | 10.8 |
| opt-02-resource-availability | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 470 | 0 | 11.5 |
| opt-03-survival-and-deprivation | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 502 | 0 | 9.9 |
| opt-04-environmental-hazards | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 509 | 0 | 9.4 |
| opt-05-travel-and-exertion | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 464 | 0 | 10.9 |
| opt-06-factions-and-projects | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 501 | 0 | 12.2 |
| opt-07-world-events-and-calendar | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 379 | 0 | 9.4 |
| opt-08-world-time-passing | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 378 | 0 | 8.6 |
| opt-09-ability-use | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 294 | 0 | 7.2 |
| opt-10-ability-action-cost-duration | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 305 | 0 | 7.5 |
| opt-11-rituals | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 511 | 0 | 10.7 |
| opt-12-mounted-and-vehicle-combat | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 275 | 0 | 6.8 |
| opt-13-vehicle-crews-boarding | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 307 | 0 | 7.3 |
| opt-14-large-vessels-and-spacecraft | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 534 | 0 | 10.8 |
| opt-15-mass-conflict-and-sieges | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 362 | 0 | 10.0 |
| opt-16-battle-characters-sieges | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 307 | 0 | 9.0 |
| opt-17-casting-a-spell | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 469 | 0 | 10.5 |
| ws-01-encounter-preparation | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 503 | 0 | 9.9 |
| ws-02-encounter-round-tracker | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 404 | 0 | 6.6 |
| ws-03-npc-record-crossreference | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 341 | 0 | 7.4 |
| ws-04-gm-resource-records | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 452 | 0 | 9.3 |
| ws-05-campaign-events-and-clocks | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 407 | 0 | 8.4 |
| ws-06-session-record | 1 | 792 x 612 pts | 0 | 0 | 0 | 9 | 399 | 0 | 6.7 |

Notes on the checks:
- Fonts: the rendering environment used DejaVu Sans or Liberation Sans fallbacks. A printer or viewer with different fonts may flow text differently; the checks do not cover that.
- The grayscale check confirms the rendered PDFs contain no colored pixels at 72 dpi. It is not a physical print in grayscale or monochrome and does not test photocopying.
- The checks prove no digital overflow at the stated size. They do not prove readability on paper.

## 2. Link integrity (performed)

Relative links were checked in every Markdown file under `Game Master/GM Tools and Tables/` (excluding the separately recorded `Rules Reference GM/` aids) and in every `href` of the Toolkit HTML files. Targets were tested for existence by path (anchors were not resolved).

Files scanned: 48 (9 Markdown, 39 HTML). Relative links tested: 151 (112 in Markdown, 39 in HTML). Broken: 0. The first run found 6 broken relative paths in this record (wrong parent depth); they were corrected and the check was re-run with 0 broken.

## 3. Physical validation (NOT performed)

None of the following was performed, and none is claimed: pocket clearance in the Master's Tome, printer margins on real printers, font readability on paper at the 9 pt minimum, a physical print test, an insertion test, handwriting space on paper, photocopying and repeated use, A4 output, and any playtest of the sheets or arrangements. The 0.5 in margins, 9 pt minimum and 10 x 7.5 in content box are proposals. See the [Print Instructions](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/PRINT-INSTRUCTIONS.md).

## 4. RD-028 items

| RD-028 item | Where satisfied | Status |
|---|---|---|
| 1 Printable screen inserts and standalone sheets; GM chooses display and loose paper | 33 inserts and 6 worksheets, each single-page and independently printable; [Panel Selection](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/PANEL-ARRANGEMENTS.md) | Built |
| 2 Master's Tome 3 panels, 11.5 x 10 in, Letter inserts; verify fit against physical screen | [Master's Tome configuration](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/configurations/master-s-tome.md); inserts at Letter landscape | Built; fit verification not performed |
| 3 Common core and optional inserts; no fixed three panels or all sheets | Core sheets core-01 to core-16, optional sheets opt-01 to opt-17; arrangements are non-binding | Built |
| 4 Core content | Resolution core-01 to 03; action timing and time procedures core-04, 05; combat core-06, 07; conditions core-08; harm and recovery core-07, 09, 10; UPT core-11, 12; NPC adjudication core-13, 14; social core-15; stress core-16 | Built |
| 5 Optional content | Resource depletion opt-01; availability opt-02; survival opt-03; hazards opt-04; travel opt-05; factions opt-06; world events opt-07, 08; abilities opt-09, 10, 17; rituals opt-11; mounted and vehicle opt-12 to 14; mass conflict opt-15, 16 | Built; see gaps in section 5 |
| 6 Worksheets: encounter preparation, NPCs, progress/danger, regional availability, campaign events | ws-01 encounter preparation; ws-02 round tracker; ws-03 NPC record and social card; ws-04 availability, depletion pool and daily ledger; ws-05 world list and tracker lines; ws-06 session record | Built, reusing existing templates and records. No separate independent progress or danger worksheet was built; ws-05 carries the UPT tracker line and core-11, core-12 reference it |
| 7 Reference-only distinguished from writable | Manifest column "Reference or writable"; worksheets are `kind: worksheet`; inserts point to the owning record for persistent state | Built |
| 8 Source-linked, versioned content; classifications and GM-only preserved | Every sheet carries controlling rules, revision CP2-1, status labels and GM ONLY bands; no player-facing sheet contains GM ONLY content | Built |
| 9 Branding and catalogue substitution without changing procedures; paper first | Sheets are genre-neutral; catalogue entries are not reproduced; no software required | Built (no branding layer was built) |
| 10 Print-ready layouts and editable masters; letter fit, margins, orientation; consider A4 | HTML masters plus shared `print.css` plus PDFs; Letter landscape checked digitally (section 1); [A4 note](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/configurations/a4-note.md) | Digital checks done; physical evaluation not performed; A4 not produced |
| 11 Artwork optional and separate | No artwork is included | Not built (optional) |
| 12 Manifest of title, purpose, modules, owning rules, version, page size, intended use | [Manifest](../../../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/MANIFEST.md) (also audience and reference or writable) | Built |

## 5. PL-001 resource coverage

| PL-001 coverage area | Where satisfied | Status |
|---|---|---|
| Core mechanics: resolution, difficulty, modifiers, opposed checks, attributes, skills, competencies | core-01, 02, 03 | Partial. Resolution, difficulty, modifiers, penalty cap, help and retries and competency bonuses are covered; no sheet describes attributes or skills as such |
| Combat: initiative, actions, reactions, attacks, defenses, damage, special procedures | core-04, 05, 06, 07; ws-02 | Built; Proposed actions (Aim, Hide as an action, Hunker down, Ready, Delay, special surprise procedure) are excluded |
| Health and conditions: injuries, disease, healing, recovery, environmental effects, status | core-08, 09, 10; opt-04 | Partial. Disease is not covered (no disease sheet was built) |
| Character management: party tracking, advancement, training, status | none | Not built |
| Encounter management: initiative, adversary records, threat assessment, planning, round tracking | core-04, 14; ws-01, ws-02, ws-03 | Built. No separate boss record |
| Social interaction: reputation, negotiation, relationships, law and authority | core-15; ws-03 | Partial. Law and authority (F16A, F16B) are pointers only on core-15 |
| Exploration and survival | opt-03, 04, 05; ws-04 | Built; navigation is covered only as far as opt-05 and opt-14 state it |
| Equipment: inventory, condition, crafting, repair | none | Not built |
| Organizations: settlements, factions, followers, hirelings | opt-06 | Partial. Factions only; settlements, followers and hirelings not built |
| World simulation: clocks, scheduled events, regional developments | opt-07, 08; ws-05 | Built |
| Supernatural: magic, spellcasting, rituals, enchantment, psychic, summoning, transformation | opt-09, 10, 11, 17 | Partial. Abilities, casting and rituals are built; enchantment (Part 2), psychic, divine, summoning, transformation, alchemy and technology are not separate sheets |
| Specialized combat: mounted, vehicle, aerial, naval, mass | opt-12 to 16 | Built |
| Campaign management: session preparation, objectives, NPC records, plot threads, notes | ws-01, ws-03, ws-05, ws-06 | Partial. Session record is GM-18 minimum; objectives, plot threads and notes beyond that are not built |
| Random generation | none | Not built |
| Session Zero | pointer on ws-06 to the GM-16 printable worksheet in [Campaign Management](../../../Game%20Master/Campaign%20Management.md) | Covered by pointer, not duplicated |
| Recovered GM-02 and GM-15 material (CF-078): complete example of play | none | Not built |
| Recovered: one-page combat round sequence | core-06 | Built |
| Recovered: copyable encounter, check and extended-task records | ws-01, ws-02, core-11, core-12 | Partial. Encounter and round records built; no separate check record sheet |
| Recovered: "decide whether and what to roll" table with retry example | core-01, core-02 | Built |
| Four-sheet recommended set | not adopted as mandatory | The default is three panels with alternates; see Panel Selection |

## 6. Findings (exact)

1. **Unresolved classification.** The Canon Rule-Level Index classifies these as Unresolved: NPCs GM-05 archetype tiers, derived statistics and F12C forces; Factions and Followers F23 sections (standing, independent actions, territory, projects) although the source text records owner approval (CF-056, CF-057); Campaign Management GM-18 and worksheets; Game Master Rules GM-01, GM-03, GM-07, GM-08 and GM-09 pointer copies. The Production Standard section 3 says Unresolved material is not placed on active play aids unless labeled. These provisions appear on sheets labeled [UNRESOLVED] (core-13, core-15, opt-06, opt-15, ws-03, ws-06) and are shown as written, not certified. The label is [UNRESOLVED], not the longer form "[UNRESOLVED: see Findings]". The owner or verifier should decide whether to keep, reclassify or remove them.
2. **Source inconsistency.** The Combat quick reference and F11A quick reference mark Aim and Ready as (P), while the Time and Actions judgment-call register calls Aim, Hide and Hunker "Proposed". They were excluded from all inserts. An owner decision on their classification is needed.
3. **Catalogues not reproduced.** The hazard (H-xx) and animal (AN-xx) catalogues are Blackbox-derived configurable catalogues classified Provisional in the Index. They are not reproduced; opt-04 states the one exposure procedure and points to the game's own entries.
4. **Provisional numbers shown.** F12C force-clash values (marked (P)), Resource Depletion and Availability numerics and table figures (provisional working defaults), and several F19B travel and F19C hazard values (approved, playtest required) appear with [PROVISIONAL] or [PLAYTEST] labels.
5. **Coverage gaps.** Section 5 lists areas not built or partly built: character management, equipment, settlements, followers and hirelings, random generation, disease, investigation and evidence, psychic, divine, summoning, transformation, alchemy, technology, enchantment Part 2, a complete example of play, and a separate independent progress or danger worksheet.
6. **A4.** No A4 variant was produced or tested; the A4 content box is shorter (about 7.27 in) than the 7.5 in the sheets use.
7. **Panel arrangements.** The default and alternate arrangements are design suggestions, not tested in use.
8. **Blank panel assignments.** The configuration records leave the panel assignments blank for the GM to fill in.

Registers (Decision, Change, Development, Master) are not updated by this record.
