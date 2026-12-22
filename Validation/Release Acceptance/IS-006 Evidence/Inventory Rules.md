# Inventory Rules: before-and-after evidence (IS-006, CF-036)

Self-verification by the implementing session. Not independent verification and not human playtesting. Base revision for 'before': Cindrix `4da167b2368d8878032d30d93af79648b3652d19`. File: `Rules and Mechanics/Inventory Rules.md`.

## Summary

- Line-level wording changes: 46. Relocated ranges: 0 (0 lines archived intact).
- Exact text reconstruction (undo every recorded change, compare with the base revision): **identical**.
- Mechanical equivalence evidence: Role-name and wording rewrite only: Core, Signal Lost and Dead Zone become market, disrupted-market and no-market profile roles with a mapping note; the F17B start-year sentence now says the profile supplies its window and gives the Blackbox values as reference. Archived link labels are prefixed 'Blackbox reference:'. Catalogue keys remain campaign-catalogue keys (interface rule 1). Relocated catalogue records from earlier batches are unchanged. No formula or procedure was edited. Numeric-token check: 2711 numeric tokens in the base file; the multiset of every number is identical in the rewritten file (so no value, threshold or formula constant changed).
- Distinction: reconstruction shows the original text is recoverable; it is not proof that the rules execute equivalently.

## Classification of each changed provision

Every change is one of: (a) universal mechanic restated without a source-game name, (b) configurable value now attributed to the campaign profile with the Blackbox reference value kept as a labelled reference, (c) game-specific content archived intact, (d) historical provenance kept. Formulas, thresholds, constraints, exceptions and procedures are unchanged in every entry.

## Relocated ranges

## Wording changes (before and after)

### Base line 382

Before:

~~~~
The approved source separates campaign inventory from catalogue reference data. Core uses commercial retailers, Signal Lost uses the same modern item definitions with disrupted access and supply, and Dead Zone uses its own local goods and supplier records. Seller stock and availability are separate from item identity; no purchase or transfer duplicates goods. The GM controls campaign-specific supply and prices. Paper supply tracking follows the GM's campaign decisions.
~~~~

After:

~~~~
The approved source separates campaign inventory from catalogue reference data. market profile uses commercial retailers, disrupted-market profile uses the same modern item definitions with disrupted access and supply, and no-market profile uses its own local goods and supplier records. Seller stock and availability are separate from item identity; no purchase or transfer duplicates goods. The GM controls campaign-specific supply and prices. Paper supply tracking follows the GM's campaign decisions.
~~~~

### Base line 423

Before:

~~~~
**Carried item with no listed mass (Proposed, playtest required).** In Advanced and Simulation, when a carried item has no catalogue mass, including Dead Zone local goods sold by count or volume, the GM records its actual mass when the character takes it, as for EQ-118. The recorded value then stays with that item. Water uses its simplified mass (section 7).
~~~~

After:

~~~~
**Carried item with no listed mass (Proposed, playtest required).** In Advanced and Simulation, when a carried item has no catalogue mass, including no-market profile local goods sold by count or volume, the GM records its actual mass when the character takes it, as for EQ-118. The recorded value then stays with that item. Water uses its simplified mass (section 7).
~~~~

### Base line 467

Before:

~~~~
3. **Carried food and water count toward Advanced and Simulation load (approved in principle 2026-12-09, PR 159).** Food and water a character carries contribute to carried load at the mass of the catalogue record that holds them (a pack, case, bottle or jug record with its listed mass), using only existing approved mass values. Standard is unchanged: it counts items, not pounds. **No food ration-unit mass is defined (water has its own simplified mass in (d)), and by author decision 2026-12-10 none will be (RF-103): food mass and food energy are separate.** A ration unit is 2,000 kcal of food energy, not a mass; different foods with the same energy weigh very different amounts, so no universal mass per ration unit exists and none is derived or assumed **Standard** keeps abstract ration accounting, days of supply and its existing inventory rules, and never needs mass. **Advanced** takes carried food mass from the inventory record of the food (the catalogue record, or the lot's recorded sale-unit mass) and takes ration quantities independently from the approved nutritional conversion (F20 item 8, F20A, the packaged-food and food-energy tables); neither is computed from the other. **Simulation** applies the same separation and keeps the storage, preservation, spoilage and consumption mechanics that apply to each lot. **Abstract or unidentified provisions** (food that enters inventory with no catalogue record) need an explicitly established physical mass wherever the complexity level counts mass, set through the existing GM-defined item and inventory procedures; where no record supplies a mass the GM does not invent one from rations. Consumption keeps the two synchronized lot by lot: eating removes rations from the lot, a loose lot's own units fall and its mass follows its own units, and a packaged lot keeps its gross catalogue mass until it is empty (rule (c)). **Editorial rules (author direction 2026-12-09):** (a) a carried package counts **once at its existing gross catalogue mass** (container and contents together); a second container mass is never added. (b) Days of supply (F20) is **never used as a mass-conversion formula**: no mass per ration, per day or per person is derived from it. (c) A **partly consumed package keeps its catalogue mass for encumbrance until it is empty**, then leaves the load; this is the simplified accounting, and load is recomputed only when a meaningful change could shift the band, never meal by meal. (d) **Water mass (author-approved 2026-12-10).** Carried water counts in Advanced and Simulation load at **2.1 lb per US quart** (33.6 oz), a simplified gameplay mass, not a redefinition of the quart. One quart is one F20 water ration unit, so N carried water units are N quarts. A reusable container counts at its listed empty mass plus the quarts it actually holds times 2.1 lb, never more than its stated capacity; a five-gallon jug (20 quarts) holds at most 20. Count the water once: a record sold already filled counts at its gross catalogue mass under (a) and gets no water mass added, and water mass is never also derived from days of supply under (b). A container whose record states no capacity is not given an invented one. Recompute only when a meaningful change could shift the band, never per drink (c). Standard is unchanged (items, not pounds), and water consumption rates are unchanged. **Dead Zone water vessels (author-approved 2026-12-10).** Their reference capacities and empty masses are in [Dead Zone water vessels] (#dead-zone-water-vessels): water barrel 30 US gal (120 quarts), 78 lb empty; water container 1 US gal (4 quarts), 8 oz empty (a derived, creator-approved gameplay reference assumption, not an independently sourced physical specification); water storage vessel 5 US gal (20 quarts), 40 oz empty (full: 330 lb, 8.9 lb, 44.5 lb). A container is acquired empty unless its record or the declared fiction says otherwise; acquiring a container, acquiring water and holding a filled container are separate events; a transfer conserves quarts and cannot exceed the destination's free capacity; emptying a vessel removes the water mass and keeps the vessel's empty mass. (e) Food and water consumed by animals (F19A section 6) are supply costs, not load; water that is carried counts under (d) whoever will drink it. Standard play is unaffected.
~~~~

After:

~~~~
3. **Carried food and water count toward Advanced and Simulation load (approved in principle 2026-12-09, PR 159).** Food and water a character carries contribute to carried load at the mass of the catalogue record that holds them (a pack, case, bottle or jug record with its listed mass), using only existing approved mass values. Standard is unchanged: it counts items, not pounds. **No food ration-unit mass is defined (water has its own simplified mass in (d)), and by author decision 2026-12-10 none will be (RF-103): food mass and food energy are separate.** A ration unit is 2,000 kcal of food energy, not a mass; different foods with the same energy weigh very different amounts, so no universal mass per ration unit exists and none is derived or assumed **Standard** keeps abstract ration accounting, days of supply and its existing inventory rules, and never needs mass. **Advanced** takes carried food mass from the inventory record of the food (the catalogue record, or the lot's recorded sale-unit mass) and takes ration quantities independently from the approved nutritional conversion (F20 item 8, F20A, the packaged-food and food-energy tables); neither is computed from the other. **Simulation** applies the same separation and keeps the storage, preservation, spoilage and consumption mechanics that apply to each lot. **Abstract or unidentified provisions** (food that enters inventory with no catalogue record) need an explicitly established physical mass wherever the complexity level counts mass, set through the existing GM-defined item and inventory procedures; where no record supplies a mass the GM does not invent one from rations. Consumption keeps the two synchronized lot by lot: eating removes rations from the lot, a loose lot's own units fall and its mass follows its own units, and a packaged lot keeps its gross catalogue mass until it is empty (rule (c)). **Editorial rules (author direction 2026-12-09):** (a) a carried package counts **once at its existing gross catalogue mass** (container and contents together); a second container mass is never added. (b) Days of supply (F20) is **never used as a mass-conversion formula**: no mass per ration, per day or per person is derived from it. (c) A **partly consumed package keeps its catalogue mass for encumbrance until it is empty**, then leaves the load; this is the simplified accounting, and load is recomputed only when a meaningful change could shift the band, never meal by meal. (d) **Water mass (author-approved 2026-12-10).** Carried water counts in Advanced and Simulation load at **2.1 lb per US quart** (33.6 oz), a simplified gameplay mass, not a redefinition of the quart. One quart is one F20 water ration unit, so N carried water units are N quarts. A reusable container counts at its listed empty mass plus the quarts it actually holds times 2.1 lb, never more than its stated capacity; a five-gallon jug (20 quarts) holds at most 20. Count the water once: a record sold already filled counts at its gross catalogue mass under (a) and gets no water mass added, and water mass is never also derived from days of supply under (b). A container whose record states no capacity is not given an invented one. Recompute only when a meaningful change could shift the band, never per drink (c). Standard is unchanged (items, not pounds), and water consumption rates are unchanged. **no-market profile water vessels (author-approved 2026-12-10).** Their reference capacities and empty masses are in [Blackbox reference: Dead Zone water vessels] (#dead-zone-water-vessels): water barrel 30 US gal (120 quarts), 78 lb empty; water container 1 US gal (4 quarts), 8 oz empty (a derived, creator-approved gameplay reference assumption, not an independently sourced physical specification); water storage vessel 5 US gal (20 quarts), 40 oz empty (full: 330 lb, 8.9 lb, 44.5 lb). A container is acquired empty unless its record or the declared fiction says otherwise; acquiring a container, acquiring water and holding a filled container are separate events; a transfer conserves quarts and cannot exceed the destination's free capacity; emptying a vessel removes the water mass and keeps the vessel's empty mass. (e) Food and water consumed by animals (F19A section 6) are supply costs, not load; water that is carried counts under (d) whoever will drink it. Standard play is unaffected.
~~~~

### Base line 474

Before:

~~~~
# F17B Dead Zone campaign-date applicability
~~~~

After:

~~~~
# F17B no-market profile campaign-date applicability
~~~~

### Base line 476

Before:

~~~~
**Status:** Proposed (P), 2026-12-07, under the creator's decision to keep one authoritative Dead Zone catalogue ([Dead Zone Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Dead%20Zone%20Inventory.md), reference baseline 2051) with campaign-date applicability. Gaps: `Development/Audits/DZ-CHRONOLOGY-GAPS-2026-12-07.md`.
~~~~

After:

~~~~
**Status:** Proposed (P), 2026-12-07, under the creator's decision to keep one authoritative no-market profile catalogue ([Blackbox reference: Dead Zone Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Dead%20Zone%20Inventory.md), reference baseline 2051) with campaign-date applicability. Gaps: `Development/Audits/DZ-CHRONOLOGY-GAPS-2026-12-07.md`.
~~~~

### Base line 478

Before:

~~~~
**Rule.** The Dead Zone begins in 2046. A campaign set in 2046 to 2050 uses the same catalogue as a campaign in 2051, **filtered by the campaign year**. The 2051 reference never makes every product, manufacturer, supplier or settlement retroactively available. Availability codes (F17D) and every other rule are unchanged; this rule only decides what exists yet.
~~~~

After:

~~~~
**Rule.** The no-market profile begins in 2046. A campaign set in 2046 to 2050 uses the same catalogue as a campaign in 2051, **filtered by the campaign year**. The 2051 reference never makes every product, manufacturer, supplier or settlement retroactively available. Availability codes (F17D) and every other rule are unchanged; this rule only decides what exists yet.
~~~~

### Base line 494

Before:

~~~~
## 2. Owned equipment and era transitions
~~~~

After:

~~~~
## 2. Owned equipment and profile transitions
~~~~

### Base line 502

Before:

~~~~
## 4. Archetypes whose Dead Zone eligibility is unresolved
~~~~

After:

~~~~
## 4. Archetypes whose no-market profile eligibility is unresolved
~~~~

### Base line 504

Before:

~~~~
The catalogue section `referenceArchetypes` holds the nine archetypes the product set omitted. Each record keeps five things apart: catalogue identity, reference valuation (an anchor only), historical eligibility, local stock and acquisition authorization. Where canon shows the archetype existed before the collapse (the 2026 Core catalogue lists it), that provenance is recorded and surviving or restored units are distinguished from new manufacture; where Dead Zone availability or manufacture cannot be established the status stays **unresolved**, and unresolved eligibility **never permits ordinary marketplace acquisition**. A settlement's founding year is only a lower bound for that settlement's operations, not proof that a product was available from that date. Nothing is assigned to a supplier and no stock is generated. A character keeps any unit they own, and a scenario may establish provenance (F17D, section 2 above). The outstanding dependencies are registered as gaps for Global History.
~~~~

After:

~~~~
The catalogue section `referenceArchetypes` holds the nine archetypes the product set omitted. Each record keeps five things apart: catalogue identity, reference valuation (an anchor only), historical eligibility, local stock and acquisition authorization. Where canon shows the archetype existed before the collapse (the 2026 market profile catalogue lists it), that provenance is recorded and surviving or restored units are distinguished from new manufacture; where no-market profile availability or manufacture cannot be established the status stays **unresolved**, and unresolved eligibility **never permits ordinary marketplace acquisition**. A settlement's founding year is only a lower bound for that settlement's operations, not proof that a product was available from that date. Nothing is assigned to a supplier and no stock is generated. A character keeps any unit they own, and a scenario may establish provenance (F17D, section 2 above). The outstanding dependencies are registered as gaps for Global History.
~~~~

### Base line 511

Before:

~~~~
# F17C — Dead Zone local candidates: assessment and activation (PROPOSED)
~~~~

After:

~~~~
# F17C — no-market profile local candidates: assessment and activation (PROPOSED)
~~~~

### Base line 513

Before:

~~~~
Status: **Proposed (P), not canonical.** Developed under the author's decision of 2026-12-07 on the 173 Dead Zone local catalogue candidates. Data: Dz Local Candidate Assessment.Proposed (historical source file, not included in this edition). It replaces the unrestricted wording "production and actual availability remain GM-established" in the catalogue and the commerce channel file with a reference to this procedure. It sets **no price, no stock and no date**. F17D codes and F17B date filtering are unchanged.
~~~~

After:

~~~~
Status: **Proposed (P), not canonical.** Developed under the author's decision of 2026-12-07 on the 173 no-market profile local catalogue candidates. Data: Dz Local Candidate Assessment.Proposed (historical source file, not included in this edition). It replaces the unrestricted wording "production and actual availability remain GM-established" in the catalogue and the commerce channel file with a reference to this procedure. It sets **no price, no stock and no date**. F17D codes and F17B date filtering are unchanged.
~~~~

### Base line 516

Before:

~~~~
The 173 items stay a **local-candidate** class. The Core and Signal Lost R11 availability defaults are **not** applied to them: those defaults describe goods in a market, while these are goods a settlement may or may not produce. Classification and availability are separate:
~~~~

After:

~~~~
The 173 items stay a **local-candidate** class. The market and disrupted-market profiles R11 availability defaults are **not** applied to them: those defaults describe goods in a market, while these are goods a settlement may or may not produce. Classification and availability are separate:
~~~~

### Base line 597

Before:

~~~~
**Status:** authoritative rule reference. Created 2026-12-06 under the owner ruling of the same date. The text below is copied verbatim from `World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md` (where it was written 2026-11-25); no rule has changed. It is the rule owner for the availability codes (C, R, Ra, U), their order (Blackbox Protocol / Signal Lost / Dead Zone) and the per-era access procedure.
~~~~

After:

~~~~
**Status:** authoritative rule reference. Created 2026-12-06 under the owner ruling of the same date. The text below is copied verbatim from `World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md` (where it was written 2026-11-25); no rule has changed. It is the rule owner for the availability codes (C, R, Ra, U), their order (Blackbox Protocol / disrupted-market profile / no-market profile) and the per-era access procedure.
~~~~

### Base line 599

Before:

~~~~
**Where the records are.** The equipment archetypes and EQ identifiers are in [Equipment archetype reference] (#equipment-archetype-reference--partial) in this file; that reference holds no product pricing or stock. The authoritative inventory catalogues are [Core Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Core%20Inventory.md), [Signal Lost Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Signal%20Lost%20Inventory.md) and [Dead Zone Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Dead%20Zone%20Inventory.md); their per-item availability codes are read with this section. Dead Zone campaign-date applicability (F17B, Proposed) never changes a code. Signal Lost market states and purchase limits are in [Economics and Trade] (Economics%20and%20Trade.md) (F18C, Proposed).
~~~~

After:

~~~~
**Where the records are.** The equipment archetypes and EQ identifiers are in [Equipment archetype reference] (#equipment-archetype-reference--partial) in this file; that reference holds no product pricing or stock. The authoritative inventory catalogues are [Blackbox reference: Core Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Core%20Inventory.md), [Blackbox reference: Signal Lost Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Signal%20Lost%20Inventory.md) and [Blackbox reference: Dead Zone Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Dead%20Zone%20Inventory.md); their per-item availability codes are read with this section. no-market profile campaign-date applicability (F17B, Proposed) never changes a code. disrupted-market profile market states and purchase limits are in [Economics and Trade] (Economics%20and%20Trade.md) (F18C, Proposed).
~~~~

### Base line 602

Before:

~~~~
C Common, R Restricted (needs a licence, credential, contact or seller), Ra Rare, U Unavailable. Order is Blackbox Protocol era / Signal Lost / Dead Zone. Defaults are per category; overrides are per item. All provisional until playtested.
~~~~

After:

~~~~
C Common, R Restricted (needs a licence, credential, contact or seller), Ra Rare, U Unavailable. Order is market profile / disrupted-market profile / no-market profile. Defaults are per category; overrides are per item. All provisional until playtested.
~~~~

### Base line 606

Before:

~~~~
**Status: integrated catalogue access policy, editorially completed for Core/Signal Lost/Dead Zone; specific numeric acquisition difficulties and legal codes remain setting/jurisdiction-dependent.** This section implements F17 ownership/accessibility/availability and F18 local market/trade principles without introducing a new universal scarcity multiplier, automatic credential or criminality mechanic. Access applies to firearms, linked support weapons, magazines, specialty ammunition, protective gear, communications and other controlled equipment—not merely weapons. **Availability is not ownership and ownership is not permission or usability.**
~~~~

After:

~~~~
**Status: integrated catalogue access policy, editorially completed for market profile/disrupted-market profile/no-market profile; specific numeric acquisition difficulties and legal codes remain setting/jurisdiction-dependent.** This section implements F17 ownership/accessibility/availability and F18 local market/trade principles without introducing a new universal scarcity multiplier, automatic credential or criminality mechanic. Access applies to firearms, linked support weapons, magazines, specialty ammunition, protective gear, communications and other controlled equipment—not merely weapons. **Availability is not ownership and ownership is not permission or usability.**
~~~~

### Base line 625

Before:

~~~~
**Era-transition continuity:** At BP→SL→DZ transitions preserve the character's **owned** equipment, ammunition counts, physical condition, location, and acquisition history. Recompute only current **local access, available sellers, repairability and supply** under the new era and location. No magical confiscation, automatic restock, retroactive license, or conversion of a 2026 USD price to barter. Settlement/party shared stores retain a single authoritative stock count; withdrawals and transfers cannot duplicate inventory.
~~~~

After:

~~~~
**Era-transition continuity:** At profile transitions preserve the character's **owned** equipment, ammunition counts, physical condition, location, and acquisition history. Recompute only current **local access, available sellers, repairability and supply** under the new era and location. No magical confiscation, automatic restock, retroactive license, or conversion of a 2026 USD price to barter. Settlement/party shared stores retain a single authoritative stock count; withdrawals and transfers cannot duplicate inventory.
~~~~

### Base line 630

Before:

~~~~
## Dead Zone water vessels
~~~~

After:

~~~~
## no-market profile water vessels
~~~~

### Base line 632

Before:

~~~~
- **Decision** — C4 (author, 2026-12-10): standardized gameplay reference specifications for the three Dead Zone water vessels; not assertions that real containers share one size or weight. Filled mass = empty mass + quarts held x 2.1 lb (C3).
~~~~

After:

~~~~
- **Decision** — C4 (author, 2026-12-10): standardized gameplay reference specifications for the three no-market profile water vessels; not assertions that real containers share one size or weight. Filled mass = empty mass + quarts held x 2.1 lb (C3).
~~~~

### Base line 741

Before:

~~~~
| *Catalogue records relocated intact to the Blackbox reference configuration (Dead Zone local reference records; CF-031). Records are supplied by the campaign's catalogue: see [Catalogue Interfaces] (Catalogue%20Interfaces.md) and [archived originals] (../Archive/Blackbox%20Reference/Configuration/Catalogues/Inventory%20Rules%20-%20Local%20Reference%20Records.md).* | | | | | | | | | | |
~~~~

After:

~~~~
| *Catalogue records relocated intact to the Blackbox reference configuration (no-market profile local reference records; CF-031). Records are supplied by the campaign's catalogue: see [Catalogue Interfaces] (Catalogue%20Interfaces.md) and [archived originals] (../Archive/Blackbox%20Reference/Configuration/Catalogues/Inventory%20Rules%20-%20Local%20Reference%20Records.md).* | | | | | | | | | | |
~~~~

### Base line 906

Before:

~~~~
Read the exact ID in [Core] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Core%20Inventory.md), the [Signal Lost overlay] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Signal%20Lost%20Inventory.md) or the separate [Dead Zone inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Dead%20Zone%20Inventory.md) as applicable. F17D access, GM review, date and local restrictions still govern. A shared ID does not carry current availability or price across eras.
~~~~

After:

~~~~
Read the exact ID in [Blackbox reference: Core] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Core%20Inventory.md), the [Blackbox reference: Signal Lost overlay] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Signal%20Lost%20Inventory.md) or the separate [Blackbox reference: Dead Zone inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Dead%20Zone%20Inventory.md) as applicable. F17D access, GM review, date and local restrictions still govern. A shared ID does not carry current availability or price across eras.
~~~~

### Base line 928

Before:

~~~~
- **Dollar Price Rationale** — the earlier proposal's recorded range ($60–$180 for 96 oz) scaled to the bundle's 60 oz gives $37.50–$112.50, rounded to $40–$120. It sits between the first aid kit ($25–$75) and the trauma kit ($60–$180), with the same one-to-three spread. The reference price is the midpoint. Applies to Core and Signal Lost; Signal Lost market states apply as for other goods. Dead Zone stays 5.62 VU
~~~~

After:

~~~~
- **Dollar Price Rationale** — the earlier proposal's recorded range ($60–$180 for 96 oz) scaled to the bundle's 60 oz gives $37.50–$112.50, rounded to $40–$120. It sits between the first aid kit ($25–$75) and the trauma kit ($60–$180), with the same one-to-three spread. The reference price is the midpoint. Applies to market and disrupted-market profiles; disrupted-market profile market states apply as for other goods. no-market profile stays 5.62 VU
~~~~

### Base line 930

Before:

~~~~
- **Availability Basis** — approved R11 category rule for ordinary durable goods (C/C for Core and Signal Lost) and the same third code C that the durable animal-husbandry goods EQ-120 to EQ-125 carry; Dead Zone date eligibility is not established (F17B)
~~~~

After:

~~~~
- **Availability Basis** — approved R11 category rule for ordinary durable goods (C/C for market and disrupted-market profiles) and the same third code C that the durable animal-husbandry goods EQ-120 to EQ-125 carry; no-market profile date eligibility is not established (F17B)
~~~~

### Base line 974

Before:

~~~~
- **Availability Basis** — Core common (farm supply); Signal Lost common; Dead Zone rare, special-order or salvage, never routine retail; proposed
~~~~

After:

~~~~
- **Availability Basis** — market profile common (farm supply); disrupted-market profile common; no-market profile rare, special-order or salvage, never routine retail; proposed
~~~~

### Base line 981

Before:

~~~~
- **Eras Note** — Dead Zone date eligibility: hand tools and handling gear exist in every campaign year; the consumables are the rare part (F17B)
~~~~

After:

~~~~
- **Eras Note** — no-market profile date eligibility: hand tools and handling gear exist in every campaign year; the consumables are the rare part (F17B)
~~~~

### Base line 1028

Before:

~~~~
This section covers a subset of the initial list. Archetype ranges are reference estimates. Product pricing and stock use the era inventories. See F17D for access and availability, and the separate EQ-146 records for the bundled kit.
~~~~

After:

~~~~
This section covers a subset of the initial list. Archetype ranges are reference estimates. Product pricing and stock use the profile inventories. See F17D for access and availability, and the separate EQ-146 records for the bundled kit.
~~~~

### Base line 1238

Before:

~~~~
**Status:** Approved publication concept; **working 145-item game-reference catalogue and Core equipment draft exist**, but the Equipment Compendium is not a finished, playtest-certified manuscript.
~~~~

After:

~~~~
**Status:** Approved publication concept; **working 145-item game-reference catalogue and market profile equipment draft exist**, but the Equipment Compendium is not a finished, playtest-certified manuscript.
~~~~

### Base line 1240

Before:

~~~~
The draft count is historical. EQ-146 was added to the price table and Core and Signal Lost inventories on 2026-12-13 (D-P2-01); see its classification above.
~~~~

After:

~~~~
The draft count is historical. EQ-146 was added to the price table and market and disrupted-market profiles inventories on 2026-12-13 (D-P2-01); see its classification above.
~~~~

### Base line 1243

Before:

~~~~
Record each item by stable EQ ID, unit and quantity, mass in pounds/ounces, relevant compatibility, availability by era, condition and maintenance needs. The F17 carrying-load *reference* is derived in kilograms and converted to pounds when comparing against item masses; it is not a second item-unit system. The three-era availability codes are gameplay abstractions, not predictions of real-world stock or future prices.
~~~~

After:

~~~~
Record each item by stable EQ ID, unit and quantity, mass in pounds/ounces, relevant compatibility, availability by profile, condition and maintenance needs. The F17 carrying-load *reference* is derived in kilograms and converted to pounds when comparing against item masses; it is not a second item-unit system. The three-era availability codes are gameplay abstractions, not predictions of real-world stock or future prices.
~~~~

### Base line 1247

Before:

~~~~
### Core equipment manual — playtest draft, 2026-11-25
~~~~

After:

~~~~
### market profile equipment manual — playtest draft, 2026-11-25
~~~~

### Base line 1250

Before:

~~~~
Equipment is recorded by stable catalogue ID, name, unit, quantity, compatibility, owner/custodian, location, access, condition and maintenance state as required by F17 and Design Notes §7.1. The authoritative item-record mass uses **US customary pounds and ounces per unit**. Use pounds for load calculations, converting ounces to fractional pounds as needed (16 oz = 1 lb). Dimensions use inches and feet, and distances use feet or miles as appropriate. No metric conversion is required. Optional bulk 0–3 is used only in Advanced or Simulation, not automatically in Standard. The contemporary Blackbox Protocol era is the reference for the listed **fictional game-estimate USD price bands**; these are not verified retail quotations. The Signal Lost and Dead Zone eras use the catalogue's availability codes and established campaign economy rather than invented future prices. An item's description is not permission to bypass a skill check or create an unlisted bonus.
~~~~

After:

~~~~
Equipment is recorded by stable catalogue ID, name, unit, quantity, compatibility, owner/custodian, location, access, condition and maintenance state as required by F17 and Design Notes §7.1. The authoritative item-record mass uses **US customary pounds and ounces per unit**. Use pounds for load calculations, converting ounces to fractional pounds as needed (16 oz = 1 lb). Dimensions use inches and feet, and distances use feet or miles as appropriate. No metric conversion is required. Optional bulk 0–3 is used only in Advanced or Simulation, not automatically in Standard. The contemporary market profile is the reference for the listed **fictional game-estimate USD price bands**; these are not verified retail quotations. The disrupted-market and no-market profiles eras use the catalogue's availability codes and established campaign economy rather than invented future prices. An item's description is not permission to bypass a skill check or create an unlisted bonus.
~~~~

### Base line 1252

Before:

~~~~
**Availability:** C = Common; R = Restricted (requires appropriate game-world access); Ra = Rare; U = Unavailable. A listing is not a guarantee that a merchant has stock. The GM establishes access and actual stock according to the era and scenario.
~~~~

After:

~~~~
**Availability:** C = Common; R = Restricted (requires appropriate game-world access); Ra = Rare; U = Unavailable. A listing is not a guarantee that a merchant has stock. The GM establishes access and actual stock according to the profile and scenario.
~~~~

### Base line 382

Before:

~~~~
The approved source separates campaign inventory from catalogue reference data. market profile uses commercial retailers, disrupted-market profile uses the same modern item definitions with disrupted access and supply, and no-market profile uses its own local goods and supplier records. Seller stock and availability are separate from item identity; no purchase or transfer duplicates goods. The GM controls campaign-specific supply and prices. Paper supply tracking follows the GM's campaign decisions.
~~~~

After:

~~~~
The approved source separates campaign inventory from catalogue reference data. Market profile uses commercial retailers, disrupted-market profile uses the same modern item definitions with disrupted access and supply, and no-market profile uses its own local goods and supplier records. Seller stock and availability are separate from item identity; no purchase or transfer duplicates goods. The GM controls campaign-specific supply and prices. Paper supply tracking follows the GM's campaign decisions.
~~~~

### Base line 467

Before:

~~~~
3. **Carried food and water count toward Advanced and Simulation load (approved in principle 2026-12-09, PR 159).** Food and water a character carries contribute to carried load at the mass of the catalogue record that holds them (a pack, case, bottle or jug record with its listed mass), using only existing approved mass values. Standard is unchanged: it counts items, not pounds. **No food ration-unit mass is defined (water has its own simplified mass in (d)), and by author decision 2026-12-10 none will be (RF-103): food mass and food energy are separate.** A ration unit is 2,000 kcal of food energy, not a mass; different foods with the same energy weigh very different amounts, so no universal mass per ration unit exists and none is derived or assumed **Standard** keeps abstract ration accounting, days of supply and its existing inventory rules, and never needs mass. **Advanced** takes carried food mass from the inventory record of the food (the catalogue record, or the lot's recorded sale-unit mass) and takes ration quantities independently from the approved nutritional conversion (F20 item 8, F20A, the packaged-food and food-energy tables); neither is computed from the other. **Simulation** applies the same separation and keeps the storage, preservation, spoilage and consumption mechanics that apply to each lot. **Abstract or unidentified provisions** (food that enters inventory with no catalogue record) need an explicitly established physical mass wherever the complexity level counts mass, set through the existing GM-defined item and inventory procedures; where no record supplies a mass the GM does not invent one from rations. Consumption keeps the two synchronized lot by lot: eating removes rations from the lot, a loose lot's own units fall and its mass follows its own units, and a packaged lot keeps its gross catalogue mass until it is empty (rule (c)). **Editorial rules (author direction 2026-12-09):** (a) a carried package counts **once at its existing gross catalogue mass** (container and contents together); a second container mass is never added. (b) Days of supply (F20) is **never used as a mass-conversion formula**: no mass per ration, per day or per person is derived from it. (c) A **partly consumed package keeps its catalogue mass for encumbrance until it is empty**, then leaves the load; this is the simplified accounting, and load is recomputed only when a meaningful change could shift the band, never meal by meal. (d) **Water mass (author-approved 2026-12-10).** Carried water counts in Advanced and Simulation load at **2.1 lb per US quart** (33.6 oz), a simplified gameplay mass, not a redefinition of the quart. One quart is one F20 water ration unit, so N carried water units are N quarts. A reusable container counts at its listed empty mass plus the quarts it actually holds times 2.1 lb, never more than its stated capacity; a five-gallon jug (20 quarts) holds at most 20. Count the water once: a record sold already filled counts at its gross catalogue mass under (a) and gets no water mass added, and water mass is never also derived from days of supply under (b). A container whose record states no capacity is not given an invented one. Recompute only when a meaningful change could shift the band, never per drink (c). Standard is unchanged (items, not pounds), and water consumption rates are unchanged. **no-market profile water vessels (author-approved 2026-12-10).** Their reference capacities and empty masses are in [Blackbox reference: Dead Zone water vessels] (#dead-zone-water-vessels): water barrel 30 US gal (120 quarts), 78 lb empty; water container 1 US gal (4 quarts), 8 oz empty (a derived, creator-approved gameplay reference assumption, not an independently sourced physical specification); water storage vessel 5 US gal (20 quarts), 40 oz empty (full: 330 lb, 8.9 lb, 44.5 lb). A container is acquired empty unless its record or the declared fiction says otherwise; acquiring a container, acquiring water and holding a filled container are separate events; a transfer conserves quarts and cannot exceed the destination's free capacity; emptying a vessel removes the water mass and keeps the vessel's empty mass. (e) Food and water consumed by animals (F19A section 6) are supply costs, not load; water that is carried counts under (d) whoever will drink it. Standard play is unaffected.
~~~~

After:

~~~~
3. **Carried food and water count toward Advanced and Simulation load (approved in principle 2026-12-09, PR 159).** Food and water a character carries contribute to carried load at the mass of the catalogue record that holds them (a pack, case, bottle or jug record with its listed mass), using only existing approved mass values. Standard is unchanged: it counts items, not pounds. **No food ration-unit mass is defined (water has its own simplified mass in (d)), and by author decision 2026-12-10 none will be (RF-103): food mass and food energy are separate.** A ration unit is 2,000 kcal of food energy, not a mass; different foods with the same energy weigh very different amounts, so no universal mass per ration unit exists and none is derived or assumed **Standard** keeps abstract ration accounting, days of supply and its existing inventory rules, and never needs mass. **Advanced** takes carried food mass from the inventory record of the food (the catalogue record, or the lot's recorded sale-unit mass) and takes ration quantities independently from the approved nutritional conversion (F20 item 8, F20A, the packaged-food and food-energy tables); neither is computed from the other. **Simulation** applies the same separation and keeps the storage, preservation, spoilage and consumption mechanics that apply to each lot. **Abstract or unidentified provisions** (food that enters inventory with no catalogue record) need an explicitly established physical mass wherever the complexity level counts mass, set through the existing GM-defined item and inventory procedures; where no record supplies a mass the GM does not invent one from rations. Consumption keeps the two synchronized lot by lot: eating removes rations from the lot, a loose lot's own units fall and its mass follows its own units, and a packaged lot keeps its gross catalogue mass until it is empty (rule (c)). **Editorial rules (author direction 2026-12-09):** (a) a carried package counts **once at its existing gross catalogue mass** (container and contents together); a second container mass is never added. (b) Days of supply (F20) is **never used as a mass-conversion formula**: no mass per ration, per day or per person is derived from it. (c) A **partly consumed package keeps its catalogue mass for encumbrance until it is empty**, then leaves the load; this is the simplified accounting, and load is recomputed only when a meaningful change could shift the band, never meal by meal. (d) **Water mass (author-approved 2026-12-10).** Carried water counts in Advanced and Simulation load at **2.1 lb per US quart** (33.6 oz), a simplified gameplay mass, not a redefinition of the quart. One quart is one F20 water ration unit, so N carried water units are N quarts. A reusable container counts at its listed empty mass plus the quarts it actually holds times 2.1 lb, never more than its stated capacity; a five-gallon jug (20 quarts) holds at most 20. Count the water once: a record sold already filled counts at its gross catalogue mass under (a) and gets no water mass added, and water mass is never also derived from days of supply under (b). A container whose record states no capacity is not given an invented one. Recompute only when a meaningful change could shift the band, never per drink (c). Standard is unchanged (items, not pounds), and water consumption rates are unchanged. **No-market profile water vessels (author-approved 2026-12-10).** Their reference capacities and empty masses are in [Blackbox reference: Dead Zone water vessels] (#dead-zone-water-vessels): water barrel 30 US gal (120 quarts), 78 lb empty; water container 1 US gal (4 quarts), 8 oz empty (a derived, creator-approved gameplay reference assumption, not an independently sourced physical specification); water storage vessel 5 US gal (20 quarts), 40 oz empty (full: 330 lb, 8.9 lb, 44.5 lb). A container is acquired empty unless its record or the declared fiction says otherwise; acquiring a container, acquiring water and holding a filled container are separate events; a transfer conserves quarts and cannot exceed the destination's free capacity; emptying a vessel removes the water mass and keeps the vessel's empty mass. (e) Food and water consumed by animals (F19A section 6) are supply costs, not load; water that is carried counts under (d) whoever will drink it. Standard play is unaffected.
~~~~

### Base line 599

Before:

~~~~
**Where the records are.** The equipment archetypes and EQ identifiers are in [Equipment archetype reference] (#equipment-archetype-reference--partial) in this file; that reference holds no product pricing or stock. The authoritative inventory catalogues are [Blackbox reference: Core Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Core%20Inventory.md), [Blackbox reference: Signal Lost Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Signal%20Lost%20Inventory.md) and [Blackbox reference: Dead Zone Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Dead%20Zone%20Inventory.md); their per-item availability codes are read with this section. no-market profile campaign-date applicability (F17B, Proposed) never changes a code. disrupted-market profile market states and purchase limits are in [Economics and Trade] (Economics%20and%20Trade.md) (F18C, Proposed).
~~~~

After:

~~~~
**Where the records are.** The equipment archetypes and EQ identifiers are in [Equipment archetype reference] (#equipment-archetype-reference--partial) in this file; that reference holds no product pricing or stock. The authoritative inventory catalogues are [Blackbox reference: Core Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Core%20Inventory.md), [Blackbox reference: Signal Lost Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Signal%20Lost%20Inventory.md) and [Blackbox reference: Dead Zone Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Dead%20Zone%20Inventory.md); their per-item availability codes are read with this section. No-market profile campaign-date applicability (F17B, Proposed) never changes a code. Disrupted-market profile market states and purchase limits are in [Economics and Trade] (Economics%20and%20Trade.md) (F18C, Proposed).
~~~~

### Base line 630

Before:

~~~~
## no-market profile water vessels
~~~~

After:

~~~~
## No-market profile water vessels
~~~~

### Base line 928

Before:

~~~~
- **Dollar Price Rationale** — the earlier proposal's recorded range ($60–$180 for 96 oz) scaled to the bundle's 60 oz gives $37.50–$112.50, rounded to $40–$120. It sits between the first aid kit ($25–$75) and the trauma kit ($60–$180), with the same one-to-three spread. The reference price is the midpoint. Applies to market and disrupted-market profiles; disrupted-market profile market states apply as for other goods. no-market profile stays 5.62 VU
~~~~

After:

~~~~
- **Dollar Price Rationale** — the earlier proposal's recorded range ($60–$180 for 96 oz) scaled to the bundle's 60 oz gives $37.50–$112.50, rounded to $40–$120. It sits between the first aid kit ($25–$75) and the trauma kit ($60–$180), with the same one-to-three spread. The reference price is the midpoint. Applies to market and disrupted-market profiles; disrupted-market profile market states apply as for other goods. No-market profile stays 5.62 VU
~~~~

### Base line 1247

Before:

~~~~
### market profile equipment manual — playtest draft, 2026-11-25
~~~~

After:

~~~~
### Market profile equipment manual — playtest draft, 2026-11-25
~~~~

### Base line 359

Before:

~~~~
Source approval and playtest status retained. Item records belong in the three era inventory files, not here. Item-specific restricted-equipment examples were not transferred and are not part of these rules. The inventory files and rules in this vault are authoritative; earlier catalogues are provenance only.
~~~~

After:

~~~~
Source approval and playtest status retained. Item records belong in the profile inventory files, not here. Item-specific restricted-equipment examples were not transferred and are not part of these rules. The inventory files and rules in this vault are authoritative; earlier catalogues are provenance only.
~~~~

### Base line 480

Before:

~~~~
**Rule.** The no-market profile begins in 2046. A campaign set in 2046 to 2050 uses the same catalogue as a campaign in 2051, **filtered by the campaign year**. The 2051 reference never makes every product, manufacturer, supplier or settlement retroactively available. Availability codes (F17D) and every other rule are unchanged; this rule only decides what exists yet.
~~~~

After:

~~~~
**Rule.** A profile with a campaign-date window supplies its own start date; in the Blackbox reference configuration the no-market profile begins in 2046. A campaign set in the first years of the window (2046 to 2050 in the reference configuration) uses the same catalogue as a campaign at the reference baseline (2051), **filtered by the campaign year**. The 2051 reference never makes every product, manufacturer, supplier or settlement retroactively available. Availability codes (F17D) and every other rule are unchanged; this rule only decides what exists yet.
~~~~

### Base line 597

Before:

~~~~
# F17D Availability codes and era access
~~~~

After:

~~~~
# F17D Availability codes and profile access
~~~~

### Base line 599

Before:

~~~~
**Status:** authoritative rule reference. Created 2026-12-06 under the owner ruling of the same date. The text below is copied verbatim from `World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md` (where it was written 2026-11-25); no rule has changed. It is the rule owner for the availability codes (C, R, Ra, U), their order (Blackbox Protocol / disrupted-market profile / no-market profile) and the per-era access procedure.
~~~~

After:

~~~~
**Status:** authoritative rule reference. Created 2026-12-06 under the owner ruling of the same date. The text below is copied verbatim from `World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md` (where it was written 2026-11-25); no rule has changed. It is the rule owner for the availability codes (C, R, Ra, U), their order (Blackbox Protocol / disrupted-market profile / no-market profile) and the per-profile access procedure.
~~~~

### Base line 619

Before:

~~~~
**Three-era interpretation:**
~~~~

After:

~~~~
**Interpretation by profile role:**
~~~~

### Base line 621

Before:

~~~~
| Era | Market authority and supply | Restricted stock | Currency and acquisition |
~~~~

After:

~~~~
| Profile role | Market authority and supply | Restricted stock | Currency and acquisition |
~~~~

### Base line 627

Before:

~~~~
**Era-transition continuity:** At profile transitions preserve the character's **owned** equipment, ammunition counts, physical condition, location, and acquisition history. Recompute only current **local access, available sellers, repairability and supply** under the new era and location. No magical confiscation, automatic restock, retroactive license, or conversion of a 2026 USD price to barter. Settlement/party shared stores retain a single authoritative stock count; withdrawals and transfers cannot duplicate inventory.
~~~~

After:

~~~~
**Profile-transition continuity (where a campaign uses transitions):** At profile transitions preserve the character's **owned** equipment, ammunition counts, physical condition, location, and acquisition history. Recompute only current **local access, available sellers, repairability and supply** under the new era and location. No magical confiscation, automatic restock, retroactive license, or conversion of a 2026 USD price to barter. Settlement/party shared stores retain a single authoritative stock count; withdrawals and transfers cannot duplicate inventory.
~~~~

### Base line 983

Before:

~~~~
- **Eras Note** — no-market profile date eligibility: hand tools and handling gear exist in every campaign year; the consumables are the rare part (F17B)
~~~~

After:

~~~~
- **Profiles Note** — no-market profile date eligibility: hand tools and handling gear exist in every campaign year; the consumables are the rare part (F17B)
~~~~
