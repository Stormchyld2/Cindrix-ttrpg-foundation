# Phase 4 Production Standard

Binding production rules for every Phase 4 tabletop deliverable (Closing Package 2, CF-305). Authority: owner directive 2026-12-25 13:17Z; RD-025 to RD-029; PL-001 (as updated by CF-296); the Rules Reference and GM Screen working design (content and arrangement specification for printed aids only; its software parts stay unbuilt). This standard adds no mechanic, value or identifier series.

## 1. Nature of a Phase 4 aid
- A Phase 4 aid is a **derived aid**, never mechanical authority. Where an aid and a controlling rule differ, the rule governs and the aid is defective and must be corrected.
- Never invent a number, rule, exception, catalogue entry or game-specific default. Copy values only from the controlling rule, with its qualified reference. Where a rule is silent, say "not specified by the Foundation; GM or game decides" or leave a labeled blank. Where authorities conflict or a needed capability is missing, record it in the Findings list of the Closing Package 2 report instead of resolving it.
- Preserve complete mechanical meaning and every qualification that changes an outcome. A condensed aid may point to the full rule for a rare or complex procedure but must not omit an exception that alters an ordinary outcome.
- Paper first. Theater of the mind: no mandatory map, grid, hex or miniature. No software, no dependency on color, no new tracker where an existing record already holds the state.

## 2. Required header block (every aid)
```
Aid: <title> | Kind: <reference sheet | worksheet | template | card | insert | guide>
Audience: Player | GM | Shared      (GM ONLY passages carry paired GM ONLY — BEGIN / GM ONLY — END markers)
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: <qualified references: CAN-nnn#anchor, with the established identifier where one exists>
Modules required: <none | named modules>   Excluded when module disabled: yes/no
Status classes shown: Approved | Provisional  (Proposed, Superseded and Unresolved material is excluded from active play aids)
This aid is derived. It is not rules authority.
```
Qualified references use the form of the [Canon Rule-Level Index](../Development/CANON-RULE-LEVEL-INDEX.md) (`CAN-nnn#anchor`) and the owner identifier (F-series, GM-series, U-series, E-series, RD, OD, R, SUP) where present, plus a link to the owning file section. Do not introduce new identifier series; name aids by title and path.

## 3. Status handling
- Show **Approved** material plainly. Mark **Provisional** material with the text label **[PROVISIONAL]** (never color alone; the existing `(P)` marker means Provisional where TM-009 and CF-301 say so and is shown as [PROVISIONAL]).
- **Proposed**, **Superseded** and **Unresolved** mechanics are not placed on active play aids. If an aid needs a pointer, write "see <rule>; not active".
- Where a section is Mixed, classify at rule or provision level using the Rule-Level Index note and the owning rule's own markers. If the classification cannot be established, do not represent the provision as certified: label it **[UNRESOLVED: see Findings]** and report it.

## 4. Audience
- Player and Shared aids contain no GM-only passage. GM aids may include both. Keep GM-only information in separate files under `Game Master/`. Never copy a GM ONLY passage into a Player or Shared aid.

## 5. Modules and configuration
- Each aid states the modules it needs. Aids for optional modules are separate sheets or clearly separated sections so that a disabled or inapplicable module is simply not selected or printed. Core aids do not mention disabled-module procedures as active.
- Genre-neutral wording. No game-specific canon, catalogue entry or setting term as a universal default. Examples are labeled illustrative and use neutral fictional content.

## 6. Layout and accessibility (RD-029, RD-027)
- Standard sheet: US Letter. Screen inserts: US Letter landscape, 11 in wide x 8.5 in high, proposed 0.5 in margins, single page where practical. A4 may be provided without changing content.
- No state conveyed by color alone; use text labels, checkboxes, segmented boxes or symbols with words. Print legibly in monochrome. No background fill behind writing space; pencil-friendly.
- Minimum body text: 9 pt for screen inserts and 10 pt for other ordinary sheets (a proposed working minimum, subject to physical validation). **Character sheets: 9 pt is the owner-approved PROVISIONAL working minimum** (owner decision 2026-12-25, CF-307), subject to physical readability and human onboarding testing at the derived-game stage (CF-311); the 10 pt figure does not apply to the character sheets. Foundation retains digital minimum-size, fit and field-coverage checks. Never shrink below the applicable minimum to fit; split or reduce content instead, and never silently drop an approved field. Explicit units. Descriptive headings. Repeat table headings on continuation pages.
- Record state once: sheets reference the one authoritative record (UPT, RDA, character sheet) rather than adding another tracker for the same state.
- Page title, aid revision and page n of m on every page.

## 7. Verification claims
- Digital checks (link integrity, reference resolution, value comparison with sources, page-fit render) may be performed and reported. Physical print, insertion, fit, margin, printer compatibility, readability under ordinary lighting, human playtest, human onboarding/accessibility testing and setting-dependent calibration are transferred to derived-game validation (CF-309, CF-311); these tests are **not** performed in Foundation and must never be claimed. Digital readability, layout, accessibility and field-coverage desk checks remain applicable.

## 8. Character sheet decisions (owner, 2026-12-25, CF-307)
- Core sheet: five actual US Letter portrait pages; no additional mandatory core page; approved fields are not removed. Optional module sheets: landscape. Supporting records: whichever orientation best serves their practical purpose.
- Page 1 prints all 30 Foundation general skills by default (Skills section 2); a derived game may customize its applicable skill list without redesigning the sheet.
- The Character Sheet Guide carries all explanation (the working sheets carry labels, writing space and essential formulas only). The detailed Markdown masters and the Field Map are retained as development and verification resources.
- The printable Character Creation Worksheet is a creation resource, not a mandatory session page.
- Actual pregenerated characters and introductory adventures belong to derived games (approved scope disposition); the Foundation supplies templates, procedures, the worksheet, guidance and the example of play.
