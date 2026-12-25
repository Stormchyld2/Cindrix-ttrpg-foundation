# Rules Reference B1 — Resource Depletion and Availability (RDA)

```
Aid: Rules Reference B1 — Resource Depletion and Availability | Kind: reference sheet
Audience: Shared
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-095 Resource Depletion and Availability (RDA; CF-048, CF-049) — #part-1-stepped-resource-depletion, #part-2-hierarchical-resource-availability; CAN-096 Resource Availability Reference Tables (RDA-T)
Modules required: optional module "Resource depletion" and/or "Resource availability" (each off by default in all six presets; electing one does not make a campaign Custom)
Excluded when module disabled: yes (the whole sheet)
Status classes shown: structure and procedures Approved (CF-049); every numerical value Provisional (Proposed, Superseded and Unresolved excluded)
This aid is derived. It is not rules authority.
```

Owning files: [Resource Depletion and Availability](../../../Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md), [Resource Availability Reference Tables](../../../Rules%20and%20Mechanics/Resource%20Availability%20Reference%20Tables.md). **Every numerical value is a provisional working default requiring calibration and playtesting [PROVISIONAL]**: the depletion threshold, the equal D20 bands, the seven-day fallback interval and every figure in the reference tables. Nothing here has been playtested. Paper only; a pencil, the records and physical dice suffice. D12, D10, D8, D6 and D4 are needed only when the module is elected. No game-specific content: resources, categories, intervals and values are configurable; examples are illustrations.

Two procedures that answer different questions and are never merged: **depletion** (how long supplies already held will last; an abstract alternative to exact counting) and **availability** (how much a place can supply right now; a persistent regional or settlement condition). A game elects depletion, availability, both or neither, and may elect them for some resources only.

**What stays separate (apply each effect once, at its own layer).** Resource quantity (exact count, days of supply, or a depletion stage); equipment condition (usable, degraded, unusable: inventory and repair rules); temporary readiness; permanent competence; access (the access codes of the market rules); stock (what a seller holds); availability profile (this module); market state and price (market rules); affordability; legal restriction. A stage or profile never changes any other row. A shortage already expressed by a market-state factor is not applied again by an availability profile; a profile adds no price factor, purchase limit or access restriction; a depleted stage is never also charged as an exact quantity.

## 1. Stepped resource depletion (a pool)
Source: [Part 1](../../../Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md#part-1-stepped-resource-depletion), CAN-095#part-1-stepped-resource-depletion.

| Stage | Die | Optional label |
|---|---|---|
| 5 | D12 | abundant |
| 4 | D10 | well stocked |
| 3 | D8 | adequate |
| 2 | D6 | low |
| 1 | D4 | critical |
| 0 | none | depleted (exhausted) |

A pool starts at the stage the GM states from the fiction.
1. **Qualifying interval:** a span of use the game declares meaningful for that resource (game-configurable; the owning file's list of examples such as a day for food, an encounter for ammunition, a week for settlement provisions is illustrative, not default). Individual uses inside an interval trigger nothing.
2. At the end of a qualifying interval in which the pool was used, check it as many times as section 1.3 gives. A check is **one roll of the pool's current die.** A pool not used during the interval is not checked.
3. On a roll of **1 or 2** [PROVISIONAL: owner-adopted threshold, subject to playtesting; a game may declare a different threshold] the pool drops one stage (D12 to D10, D10 to D8, D8 to D6, D6 to D4, D4 to depleted). Otherwise it is unchanged.
4. **Depleted** means exhausted: the pool supplies nothing. Consequences are those of the existing rule for that supply (for example food and water deprivation). This module adds no new penalty.

### 1.1 Replenishment
Restores a pool from supplies **actually acquired**, never from time alone.
1. The game declares for each resource a **restoration quantity Q**: the fixed quantity that restores one stage (one figure per resource; a different Q per stage is allowed).
2. The pool keeps a **remainder**. When supplies are acquired add the quantity to the remainder; while the pool is below stage 5 and the total is at least Q, subtract Q and raise the pool one stage; repeat.
3. If still below stage 5, the total left (less than Q) is the new remainder and stays on the record.
4. If the pool reaches stage 5, any leftover is **not lost and not kept as a remainder**: it is recorded as **separate exact stock**. Adding separate stock to the pool later is an acquisition, counted once, and the quantity leaves the separate stock.
5. A pool cannot rise past what its holder can store or carry under the capacity rules. Acquisition is whatever the existing rules produce (purchase, scavenging, production, gift, delivery); the quantity is counted once.
6. When a pool becomes depleted its remainder keeps its value; replenishment then raises it from stage 0.

### 1.2 Consumption units and shared pools
Demand is measured in **consumption units** defined by how the resource is actually used (its **consumption driver**), declared by the game per resource. Illustrations: food and water, each person fed (one person at the standard requirement; a person needing more or less counts proportionally); vehicle or machine fuel, each vehicle or machine operated (passengers and crew do not change it); ammunition reserves, each firing group in the encounter; medicine, each patient treated; ritual or spell components, each relevant casting.

### 1.3 Number of checks
The game also declares **S**, the number of consumption units that produce one check. The pool carries a **carried tally** of units not yet used (a new pool starts at 0). At the end of each qualifying interval:
1. Add the interval's consumption units to the carried tally.
2. **Checks = the whole number of S contained in the tally** (round down).
3. Subtract checks × S and keep the remainder. Incomplete units carry forward and are **never rounded up**.
4. Roll the checks one after another with the die current at that moment, **stopping at once if the pool becomes depleted.** A depleted pool's carried tally is set to 0.

### 1.4 No double charging
An expenditure is charged to **exactly one** account, exact or abstract. A game may hold exact quantities and an abstract reserve together: known units (for example loaded rounds) stay exact and fall one at a time; the die tracks only the reserve whose count the game does not keep; a unit moved from the reserve into exact tracking is taken from the reserve once. **A die can never supply what is known not to exist; an exact count of zero supplies nothing.** Fixed pools (a magazine, a charge count, a power rating) stay as the existing rules state and are not converted into stages. Days of supply is a derived view of exact stock; a pool tracked by stage does not also keep a days count for the same supply.

**Pool record (one line per pool):** pool and holder; stage (die); consumption driver and unit; S; carried tally; Q; remainder; separate stock; date of last check.

Worked example (fixtures, not defaults): food, S = 4, Q = 10 rations; three people at the standard requirement, pool at D8 (stage 3). Day 1: units 3, tally 3, checks 0. Day 2: tally 6, 1 check (roll 5: no change), tally 2. Day 3: tally 5, 1 check (roll 1: drops to D6), tally 1. Foraging yields 15 rations: remainder 15, D6 rises to D8 (remainder 5), which stays on the record. Fuel example: S = 1, Q = 10 litres; pool D10; a car with four people and a car with one each give one unit a day; a roll of 2 drops it to D8; buying 20 litres raises D8 to D10 and D12; buying 30 litres does the same and the 10 left over becomes separate exact stock.

## 2. Hierarchical resource availability
Source: [Part 2](../../../Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md#part-2-hierarchical-resource-availability), CAN-095#part-2-hierarchical-resource-availability; [Reference Tables](../../../Rules%20and%20Mechanics/Resource%20Availability%20Reference%20Tables.md), CAN-096.

### 2.1 Structure
One **resource availability table set** has five tables, one per **severity category**. Each column holds a **complete availability profile**: one percentage of normal stock for every resource category the game defines. One secondary roll selects one column and therefore every resource category at once; there is no roll per resource or per merchant.

| Category | Secondary die | Columns |
|---|---|---|
| 1 (most severe) | D4 | 4 |
| 2 | D6 | 6 |
| 3 | D8 | 8 |
| 4 | D10 | 10 |
| 5 (most favourable) | D12 | 12 |

That is 40 columns. The Foundation provides one complete reference set of all 40 columns, and blank templates, in the Reference Tables; **all of its figures are [PROVISIONAL] working defaults** a game may replace, rename, extend or reduce. The default table set uses eight resource categories (food; water; medicine; fuel and power; clothing and textiles; tools; construction materials; ammunition). The 40 columns are **not reproduced here** (pointer-only): read them in the owning file ([Reference Tables](../../../Rules%20and%20Mechanics/Resource%20Availability%20Reference%20Tables.md)). In the working defaults every figure is between 0 and 100%, columns never decrease within a table, and a more favourable category is never worse at either end; no column is meant to be a normal market (100%) except at the favourable end of category 5.

### 2.2 What a percentage means
**Available stock level = the seller's normal stock of that category × the percentage, rounded once to a whole sale unit** (the standard rounding convention; exact halves upward). *Normal stock* is the quantity the GM or game establishes for that seller when fully supplied. The percentage is **not** a probability of finding an item; no routine per-item roll and no second purchase restriction is derived from it. Resource categories a merchant does not deal in are ignored (merchants carry only goods appropriate to their business).

### 2.3 The three procedures
| Procedure | When | What is rolled | Effect |
|---|---|---|---|
| Initial generation | A profile first needs a condition | D20 selects the category, then that category's die selects the column | Records category and column |
| Variation | A refresh is due (2.5) | Only the current category's die; the D20 is **not** rolled | Replaces the column; category unchanged |
| Transition | A development justifies lasting change (2.6) | Nothing by default | The GM moves the category; then a variation roll selects a column |

**D20 category bands** (configurable working default **[PROVISIONAL]**; a game may reweight): 1 to 4 = category 1; 5 to 8 = category 2; 9 to 12 = category 3; 13 to 16 = category 4; 17 to 20 = category 5. The GM may **assign** the category without rolling when established circumstances dictate, and records it as assigned. The category is **persistent**: it does not change because a session ended, time passed or a variation gave a poor column.

### 2.4 Scope, refresh and continuity
- Default is a **regional profile**; a **settlement override** (own category, column and record line) only where a settlement's circumstances materially differ from its region. Without an override a settlement uses the regional profile; all merchants and facilities share it; merchants are not individually generated. The one-roll rule applies per profile.
- **At most one routine variation roll per profile**, in session preparation, and only when the in-game time since that profile's last refresh has reached its **refresh interval**. Intervals are configurable in-game durations declared per profile; **seven days is the optional fallback [PROVISIONAL]** used only when a game declares nothing. (Illustrative, not defaults: major commercial centre 1 to 3 days, established town 3 to 7, rural 7 to 14, remote 14 to 30.) A real-world session boundary, weekly cadence or calendar date never refreshes a profile.
- **Never refresh during a continuing shopping trip**: if play resumes mid-trip, or before the interval has elapsed, the existing column is kept. Refresh only in preparation or on arrival after an absence. **No rerolls**: the D20 is never rerolled in a routine refresh, and repeated shopping attempts generate no roll.
- Supply severity and resupply frequency are independent: category and column say how much can be supplied; the interval says how often it is re-examined.

### 2.5 Stock, events and transitions
- Where quantities are tracked, **purchases reduce established stock.** A refresh **never erases previous purchases, losses or recorded stock changes, never creates unexplained inventory and never overrides established fictional circumstances.** At a refresh, tracked stock is restored only toward the new available stock level, never above it, and stock actually held is never removed. Example: normal stock 80; at 50% the level is 40 and it holds 40; the group buys 15 (25 held); at refresh to 25% the level is 20, the seller keeps its 25 and gets no restock until below 20; at a later refresh to 75% the level is 60 and it may restock toward 60 with deliveries explained in the fiction.
- **Actual events** (deliveries, losses, raids, disruptions, player interventions) change tracked stock directly and at once.
- **Transition:** a lasting change of category needs a **recorded cause** (a route cut or restored, a destroyed or rebuilt facility, a harvest, a sustained player intervention). **Ordinary developments change the category by one step** (toward category 1 for deterioration, toward 5 for recovery); **exceptional developments may justify a larger change at the GM's discretion**, cause recorded. The category stays within 1 to 5; then the new category's die selects the column. Recovery is causal and gradual, never automatic with time. A recorded lasting condition (for example a drought or siege) or a recorded change in a regional indicator may be cited as a cause; neither sets a category by itself.

### 2.6 Interaction with market rules
Access codes: unchanged; the profile never changes a code; access is decided first. Stock and restock: the profile's refresh interval replaces the weekly restock note for that profile only. Price: unchanged; a profile adds no price factor. Market state, price factors and purchase limits: unchanged and authoritative where used; availability, market states, prices, access and stock stay distinct and **no scarcity effect is applied twice**; a game that uses both declares which one expresses each shortage. Exact food and water stock stays in days of supply. World simulation records supply cited causes only.

**GM availability record (one line per profile):** unit (region or settlement; regional or override); category (1 to 5; rolled D20 or assigned); die and column; percentages for each resource category (copied once from the table); last refresh (in-game date and time); interval (seven days if none declared); notes (causes of transitions; deliveries, losses, interventions; tracked stock changes). Worked example: a frontier settlement override: D20 = 7 (category 2, D6), D6 = 4 (column 4: food 30%, water 45%); normal food stock 40 units, 30% = 12 units; on return on day 4 of the same trip the column is kept; after 12 days away, at next preparation the interval has elapsed, so roll only the D6.

## 3. Not shown (and why)
- **Pointer-only:** the 40 provisional reference-table columns and the blank templates (owning file: Reference Tables); the table construction note (endpoint figures and straight-line step method) and the longevity arithmetic in the verification reference (design evidence, not play rules).
- **Illustrations only:** interval lists, consumption-driver examples and the fantasy components and vehicle examples (fixtures chosen to exercise the procedures; no example is canon).
- No Proposed or Superseded rule applies to this module.
