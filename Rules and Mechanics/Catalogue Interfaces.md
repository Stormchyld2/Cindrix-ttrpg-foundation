# Catalogue Interfaces

## Purpose

The Foundation's rules consume **catalogues**: lists of records (foods and local supplies, competencies, products, equipment) whose contents depend on a campaign's setting. This document defines the generic catalogue structure and the interface between a catalogue and the rules that use it (owner decision CF-031). The Foundation defines the record types, the fields and the rules that consume them. **A campaign supplies the records.** No Foundation rule requires the records of the source game, which are preserved in the archived [Blackbox reference configuration](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Catalogues/README.md).

## Interface rules

1. **Records are identified by a key** unique within the campaign's catalogue. A rule that cites a key means the record that the active catalogue supplies under that key. The keys cited in the rules are those of the source game's catalogue; a derived game maps each cited function to a record in its own catalogue, or applies the rule without the optional alternative.
2. **A rule that offers alternatives** (for example a universal competency *or* a catalogue competency for the same task) is satisfied by the universal alternative alone. The catalogue alternative is available only where the campaign's catalogue supplies it.
3. **Approved formulas, relationships, constraints and procedures are unchanged.** Only the data they read comes from the catalogue. The Foundation supplies no catalogue values, prices or yields.
4. **A catalogue may be single-profile or multi-profile.** Records may carry the profile(s) under which they apply (see [Campaign Profiles](Campaign%20Profiles.md)); a game with one profile needs no profile field.
5. **Currency is a profile choice.** Prices and values are stated in the campaign's own currency or value unit. The source game's unit (BVU) is a Blackbox-specific currency, not a Foundation requirement (CF-032).

## Record types

| Record type | Fields (as in the source game's records) | Consuming rules (citations in the current text) |
|---|---|---|
| Local supply and food-price records (DZ-LOCAL-nnn) | Catalogue ID; item; unit; role; local-trade status; production and ration fields; price basis; source; approval status. Full field set in the archived records: Catalogue ID, Food, Preparation State, Sale Unit, Base Points, Current BVU Per Sale Unit, Ration Equivalents Per Sale Unit, Role, Level 1Wage BVU Per Working Day, Level 1Sale Units Per Working Day, Price Basis, Source, Assumptions, Approval Status, BVU Per Ration Equivalent, Level 1Ration Equivalents Per Working Day, Level 1Wage Share For One Ration Equivalent, Resolution, Catalogue ID, Food, Preparation State, Sale Unit, Base Points, Current BVU Per Sale Unit, Ration Equivalents Per Sale Unit | Campaign Management (1); Human Playtest (1); Agriculture (9); Construction (19); Economics and Trade (4); Inventory Rules (6); Survival (56) |
| Competency records (DZ-G-nnn, DZ-P-nnn, SL-G-nnn, SL-P-nnn) | Header in the source: ID  /  Competency  /  Governing skill  /  Complexity  /  Supporting prerequisites | Advancement and Training (1); Agriculture (2); Competency Assessment Approval (10); Construction (34); Crafting (13); Inventory Rules (2); Property and Facilities (3) |
| Crafting recipe and output definition records (CR-BP-nnn, CO-BP-nnn) | Header in the source: output item, unit, quantity, basis, notes (see the archived records) | Crafting (35) |

Additional record types handled the same way: food entries in Survival (DZ-LOCAL blocks) and crafting recipe records (CR-BP blocks, with their output definitions). Their records are in the archived configuration; the Crafting rules define the recipe structure (material table, output mode, definition id, quantity, unit) and the consuming procedures, and a campaign supplies its recipes.

## How a derived game operates without the archive

- **One profile:** define one set of profile slot values, one availability context and one catalogue; ignore profile transitions (CF-032).
- **Several profiles:** define slot values per profile and, optionally, tag catalogue records by profile.
- **Its own currency:** state prices in its own unit; rules that compute from price relationships use the relationships, not the source game's unit.
- **Its own equipment catalogue:** supply equipment rows (key, item, notes, availability codes per its availability contexts, weight, price slot). The equipment archetypes in [Inventory Rules](Inventory%20Rules.md) are classified in five parts (CF-299). **(1) Archetype identity and function** (key, item, category, function) are the Foundation's generic definitions. **(2) Weights, price points, availability and harm values carried by an archetype row are inherited game-specific reference values**: configurable, retaining their original source classification, and authoritative for no derived game; restoring a row approved none of them (Equipment Identifier Resolution). **(3) Approved universal mechanical procedures** (for example the condition states, the protection cap and harm profile procedure) stay authoritative within their approved scope wherever an archetype row cites them. **(4) Approved universal numerical relationships** (a value or ratio that an owner decision approved as a universal mechanical rule, not as a catalogue figure) stay authoritative within their approved scope and are not downgraded because they appear in an inherited row. **(5) Game-specific profile assignments** (which archetypes, prices and availability a campaign uses) belong to the derived game.

## Required fields and executable procedures (CF-036 usability check)

An interface is operational only if the consuming rule can be executed from the fields below and the cited procedure. Each record type lists the fields a catalogue must supply, where the active rules define their use, and the fields that are record metadata only.

### 1. Food and local-supply entries

| Required field | Used by |
|---|---|
| Key (catalogue id) | every citing rule |
| Item and sale unit | [Agriculture](Agriculture.md) (units "kept apart": production rations, abstract ration units, sale units) |
| Price per sale unit in the profile's value unit (VU) | Agriculture ("Comparing other foods"), [Economics and Trade](Economics%20and%20Trade.md) |
| Ration units per sale unit (an energy equivalent only) | Agriculture: VU per energy-ration equivalent = price per sale unit divided by ration units per sale unit |
| Role (reference food, or livestock fodder with no human ration credit) | Agriculture, Economics and Trade (exclusions) |

Derived values (price per ration equivalent, ration equivalents bought by a level 1 working day, wage share for one ration equivalent) follow from those fields and the profile's labor valuation by the stated divisions. Metadata fields carried by the source game's entries and not needed to execute a rule: preparation state, base points, price basis, source, assumptions, approval status, resolution, grams per sale unit, sale-unit definition, variants, verification. **Mechanical consistency check (not text reconstruction):** for the 39 archived entries with numeric values, price divided by ration units equals the stated value per ration equivalent, wage divided by that value equals the stated ration equivalents per working day, and that value divided by wage equals the stated wage share, within 0.01% (39 of 39; three entries state no conversion).

### 2. Competency records

Required fields: key, competency name, governing skill, level or complexity as the owning table states, supporting prerequisites, assessment focus and additional requirement where the owning table has them. The levels, assessment and advancement procedures are defined in [Competencies](Competencies.md), [Competency Assessment Approval](Competency%20Assessment%20Approval.md) and [Advancement and Training](Advancement%20and%20Training.md); the universal (G-nnn and P-nnn) records stay in those files. A rule that names a campaign-catalogue competency alongside a universal one is executable with the universal one alone (interface rule 2).

### 3. Equipment rows

Required fields, as in each Inventory Rules table: id, item, gameplay notes, availability (one code per availability context the campaign defines, in its declared order; a table header may name a subset), weight, price (profile slot), source. The pricing mechanics read the price from the row; the availability field supplies the campaign's availability codes. See [Campaign Profiles](Campaign%20Profiles.md).

### 4. Crafting recipe and output-definition records

Required fields are the recipe record fields of [Crafting](Crafting.md) section 5 (recipe id and version, discipline, output, quantity, governing skill, required competencies, materials, substitutions, tools, facility, labor hours, minimum elapsed time, difficulty, quality criteria, failure consequences, availability, source and status), consumed by the procedures in Crafting sections 2, 3, 6, 7 and 8. The source game's recipe records state the standard policies below in every record; they are preserved here verbatim as the **record format defaults of the source game (Proposed, not approved by this document)** so that a derived game's records can state them the same way:

- Consumption stage: Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- Resolution: F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- Quality policy: F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- Substitutions: GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- Price status: planning estimates only; actual F18 quotes govern
- Supplier: potential only; acceptance specification and actual buyer required; no automatic sale
- Failure, ordinary: pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- Failure, critical: pause incomplete; inspection required; no automatic destruction or injury
- Waste: no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- Rework policy: Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

Output-definition records: id, name, unit, quantity, status, mass in ounces and rule, as in the archived header.

### 5. Era-labelled profile rows

The table header stays in the active file, so a campaign adds its own rows with the fields named there; the formula or procedure that reads the row is in the surrounding text.

### Limits of this check

Restoring the archived text reproduces the earlier files exactly. That is **exact text reconstruction**, not proof of mechanical equivalence. Mechanical equivalence is supported here only by the formula consistency check above and by the unchanged rule text; no full recomputation of the Foundation's tables and no human playtest has been run.

## Reconciliation of consuming rules

Each consuming file carries a short catalogue-interface note (see the Change Register, CH-0011). No operative formula or procedure was altered. The citations of source-game keys inside consuming text are retained as keys into the Blackbox reference configuration; they are not Foundation values.
