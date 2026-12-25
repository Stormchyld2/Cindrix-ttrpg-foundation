# Decision D — FEX-39 catalogue treatment

Read-only. Baseline Cindrix main `dae6ccf`. No catalogue entry, value or rule text was created or changed.

## 1. Controlling direction and existing approved treatment (recovered)

- Owner directive (Closure Directive): Foundation stays universal; games supply their own catalogues, profiles and values; inherited Blackbox material is kept for traceability, not as automatic universal authority.
- CF-023: Blackbox baseline `83ab535` ratified (2026-12-22, not backdated). CF-029: active hazard, animal and equipment references approved conditionally on genre neutrality. CF-031: era-tagged catalogue records converted to configurable structures. CF-033: equipment price estimates are configurable; the Blackbox values are preserved in its reference configuration. CF-036: rules prose neutralized without changing behavior.
- `Rules and Mechanics/Catalogue Interfaces.md`: keys cited in rules are the source game's keys; a derived game maps each cited function to its own record, or applies the rule without the optional alternative. A rule offering a universal alternative is satisfied by that alternative alone. The Foundation supplies no catalogue values, prices or yields.
- `Development/EQUIPMENT-IDENTIFIER-RESOLUTION.md`: restoring a row approves no price, weight, availability or harm value.

## 2. Verified current figures (counted 2026-12-25; the old numbers are historical)

| Item | Historical figure | Verified now | Method |
|---|---|---|---|
| Distinct EQ identifiers cited by rule, Game Master, Character and Template files | 139 | **139**, each with a row in Inventory Rules (139 distinct EQ rows; the table holds 140 EQ lines including one repeat) | grep of `EQ-nnn` in `Rules and Mechanics`, `Game Master`, `Characters`, `Templates`, `Governance`; row count in Inventory Rules |
| Catalogue-key citations in active rules | "approximately 170" | **168** prefix mentions (DZ 111, SL 43, CO 14); **107** citations of **61 distinct keys** in the DZ/SL/CO/CR-LOCAL/G/P/BP key forms, in 9 files | two counting methods; they differ because the first counts every prefix mention |
| Files carrying those keys | not stated | 9: Construction 23, Crafting 15, Agriculture 10, Inventory Rules 8, Survival 4, Property and Facilities 2, Economics and Trade 2, Competency Assessment Approval 1, Advancement and Training 1 | per-file count |
| Do the 61 keys resolve to an archived record? | not stated | **61 of 61** found in `Archive/` (string presence; not a field-by-field comparison) | grep |
| Archetypes in the source catalogue but not cited | 7 | EQ-028, 031, 103, 105, 106, 107, 136; not restored, per the resolution record | resolution record |
| Open verification | IS-001 to IS-005, IS-007 to IS-010 "remediated, pending verification" | unchanged; no independent verification is on record | Issue Register |

Limits: the 61/61 check shows the key exists in the archive, not that the archived row matches how the rule uses it. Independent verification (Atlas) of the remediated issues is closing work for Closing Package 1, not an owner decision.

## 3. Conclusive (no owner decision)

- The three source-game catalogues, hazard and animal references and key families stay in the archive as historical reference configuration. Active citations stay, as traceability references resolved through Catalogue Interfaces.
- The seven uncited archetypes stay unrestored. No replacement entries or values are invented.

## 4. Genuine source conflict, decision D-1

Two sources describe the 139 equipment archetype rows in `Inventory Rules.md` differently.

| Source | Says |
|---|---|
| Catalogue Interfaces (CF-031) | "The universal equipment archetypes in Inventory Rules stay as the Foundation's generic definitions" |
| Equipment Identifier Resolution and CF-033 | Rows were restored verbatim from the Blackbox catalogue; restoration approves no price, weight, availability or harm value; price estimates are configurable |
| Closure Directive | Inherited Blackbox material is traceability, "not automatically universal authority" |

The rows carry Blackbox-origin weights, price points and harm profiles (for example EQ-032 felling axe: harm High, 5 lb, "Game-reference estimate, 2026-11-25").

**Options.**
- A (recommended): classify each row's identity (key, item name, category and function) as the Foundation's generic definition, and its weight, price-point, availability and harm values as **configurable reference defaults carrying their source status**, authoritative for no derived game. One classification statement plus the Optional Rules/Canon entries; no row text changes.
- B: classify the whole table as inherited Blackbox reference (traceability only) and say derived games define their own archetypes. This changes what the current rules cite as "universal."
- C: leave both statements as they are.

**Implications.** A needs no rule change and no new values. B means Combat, Character Creation (EQ-118 cited 30 times) and Construction citations all point at reference rows, so the Catalogue Interfaces sentence must be reworded. C leaves the contradiction the directive asked to surface.
