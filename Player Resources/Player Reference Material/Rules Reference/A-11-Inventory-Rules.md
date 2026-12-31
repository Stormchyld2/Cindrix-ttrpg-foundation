# Rules Reference A-11: Inventory Rules (Equipment, Carrying Capacity, Encumbrance)

```
Aid: Rules Reference A-11 Inventory Rules | Kind: reference sheet
Audience: Shared
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-015 Inventory Rules (U12, F17, F17A, F17D) — see each entry
Modules required: none (core). Encumbrance requires the Advanced or Simulation complexity configuration. Magical, advanced and cybernetic items require optional modules and are not covered here.
Status classes shown: Approved | Provisional
This aid is derived. It is not rules authority.
```

Full rules: [Inventory Rules](../../../Rules%20and%20Mechanics/Inventory%20Rules.md). Numbers in F17A still need playtest [PROVISIONAL calibration]. Catalogue records (item lists, prices, stock, equipment archetypes, kits, no-market candidates) are **not** reproduced: they are supplied by the campaign's catalogue ([Catalogue Interfaces](../../../Rules%20and%20Mechanics/Catalogue%20Interfaces.md)). The rule is the authority.

## 1. Inventory structure
**Source:** [CAN-015#1-universal-inventory-structure](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#1-universal-inventory-structure); [CAN-015#item-and-stock-model](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#item-and-stock-model).
- **Purpose:** keep equipment definitions, actual possessions and stock distinct, and conserve goods.
- **Definitions vs records:** an equipment definition describes an item. An inventory record establishes ownership, quantity, condition and location. Records exist for a character inventory, party inventory, merchant stock and settlement storage.
- **One record:** each item or stock lot has one authoritative inventory record (one ledger). Transfers cannot duplicate goods. Ownership does not automatically imply possession, permission or usability.
- **Record fields (F17):** item definition ID, instance or lot ID, owner, custodian, location, access, condition, quantity and unit, mass and bulk, compatibility, requirements, availability, cost basis, rule references.
- **Transfers and stock:** a transfer debits the source and credits the destination atomically. A reservation reduces available quantity but not physical stock. Consumption reduces stock once. No negative quantities, duplicate transactions or unit mixing without an explicit conversion.
- **Shared stock** is one authoritative ledger, not copied into personal inventory. An owned device with depleted power remains owned but unavailable for use.
- **Starting kit** per Character Creation (see [A-07](A-07-Character-Creation.md)); no duplicate secondary kit or transition refill.

## 2. Equipment categories and records
**Source:** [CAN-015#2-universal-equipment-categories](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#2-universal-equipment-categories); [CAN-015#3-standardized-equipment-records](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#3-standardized-equipment-records).
Categories (a game selects those it needs and may add more): Weapons, Armor, Clothing, Tools, Medical, Consumables, Materials, Containers, Exploration, Communications, Scientific, Magical, Alchemical, Technological, Transportation, Construction, Personal, Commercial, Property, Specialized.

Record fields, where applicable (not every item needs every field): Unique ID; Name; Category and subcategory; Description; Mass and bulk; Quantity and unit; Condition; Durability (the existing condition states; the proposed 1 to 5 scale is retired); Governing skill; Competencies; Requirements; Compatibility; Mechanical properties; Resource consumption; Maintenance; Reference value; Availability; Historical eligibility; Provenance; Rule references.

## 3. Carrying capacity (C and C′)
**Source:** [CAN-015#4-universal-carrying-capacity](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#4-universal-carrying-capacity); [CAN-015#1-what-already-exists-kept](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#1-what-already-exists-kept); [CAN-015#4-training-to-carry-more-athletics-capacity-bonus-p](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#4-training-to-carry-more-athletics-capacity-bonus-p) [PROVISIONAL].
- **Capacity:** C = effective STR × 0.5 kg, recorded in pounds as **C = STR × 1.10231 lb**. The sheet prints C to the ounce, **rounded down**. STR 30 gives 33 lb 1 oz, STR 50 gives 55 lb 1 oz, STR 80 gives 88 lb 2 oz.
- **Unit reconciliation:** item masses and load totals are recorded in pounds and ounces (16 oz = 1 lb). The kg expression is the original definition. Convert once; do not compare raw pound totals to the unconverted kg figure. Zero capacity with positive load needs GM adjudication (no division by zero).
- **Load L:** mass carried, containers and contents counted once; remote stock not counted. Capacity is a reference, not a hard maximum.
- **Total capacity:** C′ = **unrounded** C × (1 + A), with A from the character's **underlying Athletics rating** (not the competency bonus, not temporary modifiers). Use effective STR × 1.10231 lb without intermediate rounding; round the resulting capacity down to the ounce; use the same recorded C′ for all load classifications.

| Underlying Athletics | A |
|---|---|
| 0 to 39 | +0% |
| 40 to 54 | +5% |
| 55 to 69 | +10% |
| 70 to 84 | +15% |
| 85 and over | +20% (cap) |

- The bonus never stacks with competencies. Attribute changes, injuries or conditions that change effective STR change C first, then A applies. Temporary loss of Athletics does not lower C′.
- Does not apply automatically to vehicles, mounts or shared loads (those follow their own rules). A species may carry an explicit physiological adjustment only where STR does not already account for it; size alone changes nothing.
- Example rounding: STR 50 with +20%: 50 × 1.10231 × 16 × 1.20 rounds down to 1,058 oz (66 lb 2 oz). That exact load is 100%; at 1,059 oz the load exceeds capacity.

## 4. Encumbrance (Advanced and Simulation only)
**Source:** [CAN-015#2-encumbrance-bands-p](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#2-encumbrance-bands-p) [PROVISIONAL]; [CAN-015#5-encumbrance](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#5-encumbrance); [CAN-015#encumbrance-and-stock-detail](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#encumbrance-and-stock-detail).
- **Procedure:** compute R = L / C′ (do not round the ratio). Exactly 50%, 75% and 100% stay in the lower band; any excess enters the next band. Reading R is bookkeeping, not a roll. Alternatively precompute the exact weight limits (50%, 75%, 100%, 150%, 200% of C′) once when C′ changes, then compare actual carried weight directly. Preserve fractional ounces in thresholds and load; never round the comparison. Equality stays in the lower band. Zero C′ with positive load is adjudicated under the existing rule. No turn, grid, clock or additional record is created.
- **Standard:** counts items, not pounds. The GM calls a load heavy only when it is plainly beyond what the character could carry. Optional item bulk (0 to 3) is not added to mass.

| Band | R (share of C′) | Skill checks (D100) | Encounter movement | Foot travel |
|---|---|---|---|---|
| Unencumbered | up to 50% | none | normal | normal |
| Encumbered | over 50% through 75% | Stealth −10 | normal | normal |
| Heavily Encumbered | over 75% through 100% | Stealth and Athletics −10 | walk allowance −1 metre (minimum 1) | normal |
| Overloaded | over 100% | Stealth and Athletics −20; Close Combat and Firearms −10 | walk allowance halved (round down, minimum 1); no sprint or run | ×0.75 up to 150%; ×0.5 over 150% (once) |

- **Exceptions:** penalties use the ordinary ±10 ladder and **do not stack with each other** (apply the single listed number per skill). Over 150% through 200%: one movement per round and no main action that round except dropping load. Over 200%: cannot move under own power unaided. Dropping or stowing load recomputes the band immediately. Weight does not change armor value, harm or any combat number. Additional weapon skills need explicitly defined encumbrance effects. Mounted riders, vehicles and pack animals follow their own rules.
- **Travel load classes (F17):** R ≤ 1 normal; > 1 burdened; > 1.5 heavily burdened. The travel factors (×0.75 and ×0.5) are applied once; no second burden modifier exists. See [B1 Travel Environment](B1-Travel-Environment.md).
- **Worked example (source):** STR 50, Athletics 25, C′ = 55 lb 1 oz; L = 40 lb 1 oz gives R = 72.8% Encumbered (Stealth −10). Adding 20 lb makes L = 60 lb 1 oz, R = 109% Overloaded. After training Athletics to 70 (+15%), C′ = 63 lb 6 oz and the same load is R = 94.8%: Heavily Encumbered, no travel penalty.

**Sheet fields (all fill in):** base capacity (STR × 1.10231 lb, to the ounce); Athletics tier and bonus; total capacity C′; current load; load class (load as % of C′ and the band name, derived, never chosen); band tick boxes; penalties printed from the band. The absolute weight-class row is dropped.

## 5. Food, water and load
**Source:** [CAN-015#7-rulings-2026-12-01](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#7-rulings-2026-12-01); [CAN-015#4-universal-carrying-capacity](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#4-universal-carrying-capacity) (U12 §11). Approved in principle; numbers need playtest [PROVISIONAL].
- Food energy, physical mass and days of supply are separate measurements. A ration unit is 2,000 kcal of food energy, **not a mass**; no universal mass per ration, per day or per person is defined or derived.
- **Standard:** abstract ration accounting and days of supply; never needs mass.
- **Advanced:** carried food mass comes from the item's inventory record; ration quantities come separately from the nutritional conversion. Neither is computed from the other.
- **Simulation:** same separation, plus the storage, preservation, spoilage and consumption rules that apply to each lot.
- Food with no catalogue record: where the complexity level counts mass, the GM establishes a physical mass through the usual item procedures; do not invent one from rations.
- A carried package counts **once at its gross catalogue mass**; a second container mass is never added. A partly consumed package keeps its catalogue mass until empty, then leaves the load. Recompute load only when a meaningful change could shift the band.
- **Water:** in **Advanced and Simulation** (where mass is counted; Standard counts items, not pounds) water counts at **2.1 lb per US quart** (33.6 oz), a simplified gameplay mass. One quart is one water ration unit. A reusable container counts at its listed empty mass plus the quarts it actually holds × 2.1 lb, never more than its stated capacity; a container whose record states no capacity is not given an invented one. A record sold already filled counts at gross catalogue mass with no water mass added. A container is acquired empty unless its record or the declared fiction says otherwise; a transfer conserves quarts and cannot exceed free capacity.
- Food and water consumed by animals are supply costs, not load.

## 6. Condition, maintenance and workmanship
**Source:** [CAN-015#6-equipment-condition-and-maintenance](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#6-equipment-condition-and-maintenance); [CAN-015#7-equipment-quality](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#7-equipment-quality) (the Crafting procedure governs thresholds).

| Condition | Meaning |
|---|---|
| Usable | Performs its intended function |
| Degraded | Operates with defined limitations |
| Unusable | Cannot perform its intended function until restored |

- There is **no universal degradation rate**: condition changes only through use, damage, environmental exposure or other defined events. Maintenance and repair require time, skills, materials and facilities. Ordinary successful repair restores one condition step; repair updates the existing item. Manufacture creates a new item or lot. Salvage retires its source and credits recovered materials once. Maintenance does not upgrade workmanship.
- **Workmanship** (four tiers; determined by the Crafting D100 roll-under procedure, see [B1 Crafting](B1-Crafting.md)): Basic (competency I), Standard (I), Superior (II), Exceptional (III). Workmanship is distinct from condition, rarity, availability and supernatural properties. No quality, repair, rarity or magical effect automatically grants combat bonuses. Proposed numeric item-quality descriptors and 1–5 durability values are not rules.

## 7. Availability
**Source:** [CAN-015#8-equipment-availability](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#8-equipment-availability); [CAN-015#availability-codes](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#availability-codes) [PROVISIONAL]; [CAN-015#9-historical-and-technological-applicability](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#9-historical-and-technological-applicability).

| Code | Classification | Meaning |
|---|---|---|
| C | Common | Ordinary acquisition when stock exists; displayed when local stock exists |
| R | Restricted | Authorization, licence, credential, contact or seller required; no automatic purchase |
| Ra | Rare | Exceptional or limited sources; special-order or known source; rare does not mean illegal |
| U | Unavailable | No ordinary marketplace acquisition; GM may introduce through scenario provenance |

- A record lists one code per availability context the campaign defines, in the order the campaign declares. Defaults are per category; overrides per item.
- Availability does not automatically establish stock, price, legality or ownership. A refused transaction transfers neither funds nor goods. An item does not become available simply because a catalogue lists it.
- Availability may depend on campaign date, regional resources, technology, magical knowledge, settlement infrastructure, trade networks and local supply; the GM establishes actual stock and access.
- **Profile transitions (where used):** owned equipment, ammunition counts, condition, location and acquisition history are preserved; only local access, sellers, repairability and supply are recomputed. No confiscation, automatic restock or retroactive licence.

## 8. Complexity configurations and what to track
**Source:** [CAN-015#11-inventory-complexity-configurations](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#11-inventory-complexity-configurations); [CAN-015#block-4-what-to-track-on-paper-author-direction-2026-12-09](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#block-4-what-to-track-on-paper-author-direction-2026-12-09).

| Configuration | Inventory management |
|---|---|
| Quick Start | Essential equipment and limited consumables |
| Casual | Important possessions and resources |
| Standard | Item counts, relevant uses and condition |
| Advanced | Mass, encumbrance, compatibility and maintenance |
| Simulation | Component lots, reservations, storage and logistics |
| Custom | Selected compatible procedures |

Ordinary everyday equipment may be grouped into kits; items that meaningfully affect decisions are tracked individually. **Track on paper:** weapons and armor with condition step, ammunition by rounds or magazines, power sources and fuel, medical supplies, valuable materials, specialized tools, and anything unique or hard to replace. The occupation kit is one entry. Compare load to capacity only when load changes meaningfully. Nothing is tracked twice; a duplicate entry is deleted. Optional stepped depletion is in [B1 Resource Depletion and Availability](B1-Resource-Depletion-Availability.md) (structure approved, values provisional).
