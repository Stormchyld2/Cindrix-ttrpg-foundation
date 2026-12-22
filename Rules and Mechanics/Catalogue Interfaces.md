# Catalogue Interfaces

## Purpose

The Foundation's rules consume **catalogues**: lists of records (foods and local supplies, competencies, products, equipment) whose contents depend on a campaign's setting. This document defines the generic catalogue structure and the interface between a catalogue and the rules that use it (owner decision CF-031). The Foundation defines the record types, the fields and the rules that consume them. **A campaign supplies the records.** No Foundation rule requires the records of the source game, which are preserved in the archived [Blackbox reference configuration](../Archive/Blackbox%20Reference/Configuration/Catalogues/README.md).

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

- **One profile:** define one set of profile slot values and one catalogue; ignore profile transitions (CF-032).
- **Several profiles:** define slot values per profile and, optionally, tag catalogue records by profile.
- **Its own currency:** state prices in its own unit; rules that compute from price relationships use the relationships, not the source game's unit.
- **Its own equipment catalogue:** supply equipment rows (key, item, notes, availability slot, weight, price slot). The universal equipment archetypes in [Inventory Rules](Inventory%20Rules.md) stay as the Foundation's generic definitions.

## Reconciliation of consuming rules

Each consuming file carries a short catalogue-interface note (see the Change Register, CH-0011). No operative formula or procedure was altered. The citations of source-game keys inside consuming text are retained as keys into the Blackbox reference configuration; they are not Foundation values.
