# Inventory Rules: before-and-after evidence (IS-006, CF-036)

Self-verification by the implementing session. Not independent verification and not human playtesting. Base revision for 'before': Cindrix `90717c0efa1fea640e8b0f03912e2d510fdc0597`. File: `Rules and Mechanics/Inventory Rules.md`.

## Summary

- Line-level wording changes: 8. Relocated ranges: 0 (0 lines archived intact).
- Exact text reconstruction (undo every recorded change, compare with the base revision): **identical**.
- Mechanical equivalence evidence: Wording-only change from profile names to the campaign's selections in the named configuration domains (creation, training capacity, method factor, availability context, local economic condition); Blackbox values kept as labelled reference values and in the archived bundles. No formula, threshold, value or procedure edited. Numeric-token check: 2711 numeric tokens in the base file; the multiset of every number is NOT identical: removed {}, added {'11': 1}
- Distinction: reconstruction shows the original text is recoverable; it is not proof that the rules execute equivalently.

## Classification of each changed provision

Every change is one of: (a) universal mechanic restated without a source-game name, (b) configurable value now attributed to the campaign profile with the Blackbox reference value kept as a labelled reference, (c) game-specific content archived intact, (d) historical provenance kept. Formulas, thresholds, constraints, exceptions and procedures are unchanged in every entry.

## Relocated ranges

## Wording changes (before and after)

### Base line 599

Before:

~~~~
**Status:** authoritative rule reference. Created 2026-12-06 under the owner ruling of the same date. The text below is copied verbatim from `World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md` (where it was written 2026-11-25); no rule has changed. It is the rule owner for the availability codes (C, R, Ra, U), their order (Blackbox Protocol / disrupted-market profile / no-market profile) and the per-profile access procedure.
~~~~

After:

~~~~
**Status:** authoritative rule reference. Created 2026-12-06 under the owner ruling of the same date. The text below is copied verbatim from `World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md` (where it was written 2026-11-25); no rule has changed. It is the rule owner for the availability codes (C, R, Ra, U), the order in which a record lists them (one code per availability context the campaign defines, in the order it declares) and the per-context access procedure.
~~~~

### Base line 601

Before:

~~~~
**Where the records are.** The equipment archetypes and EQ identifiers are in [Equipment archetype reference] (#equipment-archetype-reference--partial) in this file; that reference holds no product pricing or stock. The authoritative inventory catalogues are [Blackbox reference: Core Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Core%20Inventory.md), [Blackbox reference: Signal Lost Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Signal%20Lost%20Inventory.md) and [Blackbox reference: Dead Zone Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Dead%20Zone%20Inventory.md); their per-item availability codes are read with this section. No-market profile campaign-date applicability (F17B, Proposed) never changes a code. Disrupted-market profile market states and purchase limits are in [Economics and Trade] (Economics%20and%20Trade.md) (F18C, Proposed).
~~~~

After:

~~~~
**Where the records are.** The equipment archetypes and EQ identifiers are in [Equipment archetype reference] (#equipment-archetype-reference--partial) in this file; that reference holds no product pricing or stock. A campaign's authoritative inventory catalogues hold its per-item availability codes. The source game's three catalogues are archived: [Blackbox reference: Core Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Core%20Inventory.md), [Blackbox reference: Signal Lost Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Signal%20Lost%20Inventory.md) and [Blackbox reference: Dead Zone Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Dead%20Zone%20Inventory.md); their per-item availability codes are read with this section, and a campaign's own catalogue is read the same way. No-market profile campaign-date applicability (F17B, Proposed) never changes a code. Disrupted-market profile market states and purchase limits are in [Economics and Trade] (Economics%20and%20Trade.md) (F18C, Proposed).
~~~~

### Base line 604

Before:

~~~~
C Common, R Restricted (needs a licence, credential, contact or seller), Ra Rare, U Unavailable. Order is market profile / disrupted-market profile / no-market profile. Defaults are per category; overrides are per item. All provisional until playtested.
~~~~

After:

~~~~
C Common, R Restricted (needs a licence, credential, contact or seller), Ra Rare, U Unavailable. A record lists one code for each **availability context** the campaign defines, in the order the campaign declares them; a campaign may define one context or any number, and a context is not tied to an economy, a technology level or a period unless the campaign says so. Where a record lists codes for only some contexts (as the R11 category rows do), its availability basis states how the others are established. The source game declares three contexts in the order Core, Signal Lost, Dead Zone, so its records read as three positional codes (for example C/C/Ra). Defaults are per category; overrides are per item. All provisional until playtested.
~~~~

### Base line 608

Before:

~~~~
**Status: integrated catalogue access policy, editorially completed for market profile/disrupted-market profile/no-market profile; specific numeric acquisition difficulties and legal codes remain setting/jurisdiction-dependent.** This section implements F17 ownership/accessibility/availability and F18 local market/trade principles without introducing a new universal scarcity multiplier, automatic credential or criminality mechanic. Access applies to firearms, linked support weapons, magazines, specialty ammunition, protective gear, communications and other controlled equipment—not merely weapons. **Availability is not ownership and ownership is not permission or usability.**
~~~~

After:

~~~~
**Status: integrated catalogue access policy, stated for any availability contexts a campaign defines (the source game's three are Core, Signal Lost and Dead Zone); specific numeric acquisition difficulties and legal codes remain setting/jurisdiction-dependent.** This section implements F17 ownership/accessibility/availability and F18 local market/trade principles without introducing a new universal scarcity multiplier, automatic credential or criminality mechanic. Access applies to firearms, linked support weapons, magazines, specialty ammunition, protective gear, communications and other controlled equipment—not merely weapons. **Availability is not ownership and ownership is not permission or usability.**
~~~~

### Base line 619

Before:

~~~~
**Interpretation by profile behavior:**
~~~~

After:

~~~~
**Interpretation by availability context (one row per context the campaign defines):**
~~~~

### Base line 621

Before:

~~~~
| Profile behavior | Market authority and supply | Restricted stock | Currency and acquisition |
~~~~

After:

~~~~
| Availability context | Market authority and supply | Restricted stock | Currency and acquisition |
~~~~

### Base line 469

Before:

~~~~
3. **Carried food and water count toward Advanced and Simulation load (approved in principle 2026-12-09, PR 159).** Food and water a character carries contribute to carried load at the mass of the catalogue record that holds them (a pack, case, bottle or jug record with its listed mass), using only existing approved mass values. Standard is unchanged: it counts items, not pounds. **No food ration-unit mass is defined (water has its own simplified mass in (d)), and by author decision 2026-12-10 none will be (RF-103): food mass and food energy are separate.** A ration unit is 2,000 kcal of food energy, not a mass; different foods with the same energy weigh very different amounts, so no universal mass per ration unit exists and none is derived or assumed **Standard** keeps abstract ration accounting, days of supply and its existing inventory rules, and never needs mass. **Advanced** takes carried food mass from the inventory record of the food (the catalogue record, or the lot's recorded sale-unit mass) and takes ration quantities independently from the approved nutritional conversion (F20 item 8, F20A, the packaged-food and food-energy tables); neither is computed from the other. **Simulation** applies the same separation and keeps the storage, preservation, spoilage and consumption mechanics that apply to each lot. **Abstract or unidentified provisions** (food that enters inventory with no catalogue record) need an explicitly established physical mass wherever the complexity level counts mass, set through the existing GM-defined item and inventory procedures; where no record supplies a mass the GM does not invent one from rations. Consumption keeps the two synchronized lot by lot: eating removes rations from the lot, a loose lot's own units fall and its mass follows its own units, and a packaged lot keeps its gross catalogue mass until it is empty (rule (c)). **Editorial rules (author direction 2026-12-09):** (a) a carried package counts **once at its existing gross catalogue mass** (container and contents together); a second container mass is never added. (b) Days of supply (F20) is **never used as a mass-conversion formula**: no mass per ration, per day or per person is derived from it. (c) A **partly consumed package keeps its catalogue mass for encumbrance until it is empty**, then leaves the load; this is the simplified accounting, and load is recomputed only when a meaningful change could shift the band, never meal by meal. (d) **Water mass (author-approved 2026-12-10).** Carried water counts in Advanced and Simulation load at **2.1 lb per US quart** (33.6 oz), a simplified gameplay mass, not a redefinition of the quart. One quart is one F20 water ration unit, so N carried water units are N quarts. A reusable container counts at its listed empty mass plus the quarts it actually holds times 2.1 lb, never more than its stated capacity; a five-gallon jug (20 quarts) holds at most 20. Count the water once: a record sold already filled counts at its gross catalogue mass under (a) and gets no water mass added, and water mass is never also derived from days of supply under (b). A container whose record states no capacity is not given an invented one. Recompute only when a meaningful change could shift the band, never per drink (c). Standard is unchanged (items, not pounds), and water consumption rates are unchanged. **No-market profile water vessels (author-approved 2026-12-10).** Their reference capacities and empty masses are in [Blackbox reference: Dead Zone water vessels] (#dead-zone-water-vessels): water barrel 30 US gal (120 quarts), 78 lb empty; water container 1 US gal (4 quarts), 8 oz empty (a derived, creator-approved gameplay reference assumption, not an independently sourced physical specification); water storage vessel 5 US gal (20 quarts), 40 oz empty (full: 330 lb, 8.9 lb, 44.5 lb). A container is acquired empty unless its record or the declared fiction says otherwise; acquiring a container, acquiring water and holding a filled container are separate events; a transfer conserves quarts and cannot exceed the destination's free capacity; emptying a vessel removes the water mass and keeps the vessel's empty mass. (e) Food and water consumed by animals (F19A section 6) are supply costs, not load; water that is carried counts under (d) whoever will drink it. Standard play is unaffected.
~~~~

After:

~~~~
3. **Carried food and water count toward Advanced and Simulation load (approved in principle 2026-12-09, PR 159).** Food and water a character carries contribute to carried load at the mass of the catalogue record that holds them (a pack, case, bottle or jug record with its listed mass), using only existing approved mass values. Standard is unchanged: it counts items, not pounds. **No food ration-unit mass is defined (water has its own simplified mass in (d)), and by author decision 2026-12-10 none will be (RF-103): food mass and food energy are separate.** A ration unit is 2,000 kcal of food energy, not a mass; different foods with the same energy weigh very different amounts, so no universal mass per ration unit exists and none is derived or assumed **Standard** keeps abstract ration accounting, days of supply and its existing inventory rules, and never needs mass. **Advanced** takes carried food mass from the inventory record of the food (the catalogue record, or the lot's recorded sale-unit mass) and takes ration quantities independently from the approved nutritional conversion (F20 item 8, F20A, the packaged-food and food-energy tables); neither is computed from the other. **Simulation** applies the same separation and keeps the storage, preservation, spoilage and consumption mechanics that apply to each lot. **Abstract or unidentified provisions** (food that enters inventory with no catalogue record) need an explicitly established physical mass wherever the complexity level counts mass, set through the existing GM-defined item and inventory procedures; where no record supplies a mass the GM does not invent one from rations. Consumption keeps the two synchronized lot by lot: eating removes rations from the lot, a loose lot's own units fall and its mass follows its own units, and a packaged lot keeps its gross catalogue mass until it is empty (rule (c)). **Editorial rules (author direction 2026-12-09):** (a) a carried package counts **once at its existing gross catalogue mass** (container and contents together); a second container mass is never added. (b) Days of supply (F20) is **never used as a mass-conversion formula**: no mass per ration, per day or per person is derived from it. (c) A **partly consumed package keeps its catalogue mass for encumbrance until it is empty**, then leaves the load; this is the simplified accounting, and load is recomputed only when a meaningful change could shift the band, never meal by meal. (d) **Water mass (author-approved 2026-12-10).** Carried water counts in Advanced and Simulation load at **2.1 lb per US quart** (33.6 oz), a simplified gameplay mass, not a redefinition of the quart. One quart is one F20 water ration unit, so N carried water units are N quarts. A reusable container counts at its listed empty mass plus the quarts it actually holds times 2.1 lb, never more than its stated capacity; a five-gallon jug (20 quarts) holds at most 20. Count the water once: a record sold already filled counts at its gross catalogue mass under (a) and gets no water mass added, and water mass is never also derived from days of supply under (b). A container whose record states no capacity is not given an invented one. Recompute only when a meaningful change could shift the band, never per drink (c). Standard is unchanged (items, not pounds), and water consumption rates are unchanged. **No-market profile water vessels (author-approved 2026-12-10).** Their reference capacities and empty masses are in [Blackbox reference: Dead Zone water vessels] (#no-market-profile-water-vessels): water barrel 30 US gal (120 quarts), 78 lb empty; water container 1 US gal (4 quarts), 8 oz empty (a derived, creator-approved gameplay reference assumption, not an independently sourced physical specification); water storage vessel 5 US gal (20 quarts), 40 oz empty (full: 330 lb, 8.9 lb, 44.5 lb). A container is acquired empty unless its record or the declared fiction says otherwise; acquiring a container, acquiring water and holding a filled container are separate events; a transfer conserves quarts and cannot exceed the destination's free capacity; emptying a vessel removes the water mass and keeps the vessel's empty mass. (e) Food and water consumed by animals (F19A section 6) are supply costs, not load; water that is carried counts under (d) whoever will drink it. Standard play is unaffected.
~~~~

### Base line 604

Before:

~~~~
C Common, R Restricted (needs a licence, credential, contact or seller), Ra Rare, U Unavailable. A record lists one code for each **availability context** the campaign defines, in the order the campaign declares them; a campaign may define one context or any number, and a context is not tied to an economy, a technology level or a period unless the campaign says so. Where a record lists codes for only some contexts (as the R11 category rows do), its availability basis states how the others are established. The source game declares three contexts in the order Core, Signal Lost, Dead Zone, so its records read as three positional codes (for example C/C/Ra). Defaults are per category; overrides are per item. All provisional until playtested.
~~~~

After:

~~~~
C Common, R Restricted (needs a licence, credential, contact or seller), Ra Rare, U Unavailable. A record lists one code for each **availability context** the campaign defines, in the order the campaign declares them (a table header may name a subset); a campaign may define one context or any number, and a context is not tied to an economy, a technology level or a period unless the campaign says so. Where a record lists codes for only some contexts (as the R11 category rows and the source game's food tables do, whose header names the contexts, for example Signal Lost and Dead Zone), its table header or availability basis names the contexts the codes belong to and states how the others are established. The source game declares three contexts in the order Core, Signal Lost, Dead Zone, so its records read as three positional codes (for example C/C/Ra). Defaults are per category; overrides are per item. All provisional until playtested.
~~~~
