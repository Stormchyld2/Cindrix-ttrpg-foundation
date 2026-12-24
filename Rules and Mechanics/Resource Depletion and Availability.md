# Resource Depletion and Availability

- Record ID: RDA (decisions CF-048 and CF-049)
- Owner / authority: owner direction of 2026-12-22 and 2026-12-23 recorded in [Comparative SRD Research](../Research/External%20References/Comparative%20SRD%20Research.md#017--owner-approved-resource-depletion-and-availability-design-direction-2026-12-23); implementation authorized 2026-12-23 14:06Z; the twelve design decisions (OQ-13 to OQ-24) were resolved by the owner on 2026-12-23 14:24Z and are recorded in the [Decision Register](../Development/DECISION-REGISTER.md) under CF-049.
- Approval classification: the **structure and procedures** are owner-approved (CF-049). **Every numerical value is a provisional working default that requires calibration and playtesting**, including the depletion threshold, the equal D20 bands, the seven-day fallback interval and every figure in the [Reference Tables](Resource%20Availability%20Reference%20Tables.md). Nothing here has been playtested; human playtesting and calibration obligations are preserved.
- Applicable revision: Foundation main after `ea03755`.
- Related records: [Economics and Trade](Economics%20and%20Trade.md) (F17, F17D, F18C), [Inventory Rules](Inventory%20Rules.md), [Survival](Survival.md) (F20), [World Simulation](World%20Simulation.md) (F24), [Time and Actions](Time%20and%20Actions.md), [Resolution](Resolution.md) (rounding, CF-045), [Campaign Profiles](Campaign%20Profiles.md).

## Purpose

Two optional, genre-neutral procedures that answer different questions and are never merged:

- **Depletion** answers *how long the supplies a group already holds will last*. It is an abstract alternative to exact counting for supplies whose exact quantity the game does not need to know.
- **Availability** answers *how much of a resource a place can supply right now*. It is a reusable regional or settlement supply condition that persists between sessions.

Both use one table style (a die selects a stage or a column). Neither adds a mandatory subsystem. A game that wants only exact counts, only fixed pools, or only the F18C market states uses none of this file.

## Applicability and prerequisites

- Optional. A game elects depletion, availability, both or neither, and may elect them for some resources only.
- **Presets (U21-D05):** both halves are off by default in all six complexity presets. Either may be elected in any preset, and electing one does not make a campaign Custom. See the [module configuration table](Optional%20Rules.md#module-configuration-table).
- D100 remains the primary resolution mechanic and D20 the established secondary mechanic. D12, D10, D8, D6 and D4 are needed **only when elected**.
- Paper only. A pencil, the records below and physical dice suffice. No grid, hex, software or per-transaction simulation is used.
- No game-specific content. Resources, categories, intervals and values are configurable; the examples and the reference tables are illustrations and working defaults, not canon.

## Terms and what stays separate

| Term | Meaning | Owner of the fact |
|---|---|---|
| Resource quantity | How much of a supply a holder has | Exact count (Inventory, F20 days of supply) or a depletion stage (this file) |
| Equipment condition | Wear of an item (Usable, Degraded, Unusable) | Inventory Rules, F21 |
| Temporary readiness | Short-term fitness such as fatigue or pressure | Existing readiness and pressure rules |
| Permanent competence | Skills and competencies | Competencies, Advancement |
| Access | Whether the buyer may obtain an item (codes C, R, Ra, U) | F17D |
| Stock | What a seller physically holds | F17, Inventory Rules |
| Availability profile | The share of normal stock a place can supply in a resource category | This file |
| Market state and price | F18C route, local supply, state, price factor, purchase limits | Economics and Trade F18C |
| Affordability and price | Purchasing power and cost | F18, F18A |
| Legal restriction | Permission to possess or sell | Law and faction rules, F17D access step |

A stage or profile never changes any other row. Each effect is applied **once, at its own layer**: a shortage already expressed by an F18C state factor is not applied a second time by an availability profile; a profile adds no price factor, purchase limit or access restriction; and a depleted stage is never also charged as an exact quantity (see [No double charging](#15-no-double-charging)).

## Part 1. Stepped resource depletion

### 1.1 Stages

A depletion-tracked supply (a **pool**) is always at one stage:

| Stage | Die | Optional descriptive label |
|---|---|---|
| 5 | D12 | abundant |
| 4 | D10 | well stocked |
| 3 | D8 | adequate |
| 2 | D6 | low |
| 1 | D4 | critical |
| 0 | none | depleted (exhausted) |

Labels are optional. A pool starts at the stage the GM states from the fiction.

### 1.2 Depletion check

1. A **qualifying interval** is a span of use the game declares meaningful for that resource. Intervals are **game-configurable**; the list below gives illustrations only, not defaults. Individual uses inside an interval trigger nothing.
2. At the end of a qualifying interval in which the pool was used, the pool is checked as many times as section 1.4 requires. A check is one roll of the pool's current die.
3. If the roll is **1 or 2** (depletion threshold 1–2), the pool drops one stage (D12 to D10, D10 to D8, D8 to D6, D6 to D4, D4 to depleted). Otherwise the stage is unchanged.
4. Depleted means exhausted: the pool supplies nothing. Consequences are those of the existing rule for that supply (for example F20 deprivation for food and water). This file adds no new penalty.
5. A pool not used during the interval is not checked.

The threshold 1–2 is **owner-adopted subject to playtesting**. A game may declare a different threshold; the probabilities and longevity for thresholds 1, 2 and 3 are in the [RDA Evidence](../Validation/Release%20Acceptance/RDA%20Evidence/README.md).

Illustrative qualifying intervals (not defaults): food, a day; water, a day or an extended activity; ammunition reserves, after an encounter; fuel, an operating interval of the vehicle or machine; medicine, a treatment; crafting materials, a work interval; ritual or spell components, a relevant casting; batteries, an operating interval; settlement provisions, a week; expedition supplies, a travel interval.

### 1.3 Replenishment

Replenishment restores a pool from the supplies **actually acquired**, never from time alone.

1. For each resource the game declares a **restoration quantity Q**: the fixed quantity of that supply that restores one stage. Q is one figure per resource; a game may declare a different Q for a particular stage.
2. The pool keeps a **remainder** (a tally of acquired quantity not yet enough for a stage). When supplies are acquired, add the acquired quantity to the remainder. While the pool is below stage 5 and the total is at least Q, subtract Q and raise the pool one stage. Repeat.
3. If the pool is below stage 5 after that, the total left (always less than Q) is the new remainder and stays on the record.
4. If the pool reaches stage 5, any quantity left over is **not lost and is not kept as a remainder**: it is recorded as **separate exact stock**. The holder may later add separate stock to the pool; that is then an acquisition, counted once, and the quantity leaves the separate stock.
5. A pool cannot rise past what its holder can store or carry under the existing capacity rules.
6. Acquisition is whatever the existing rules produce (purchase, scavenging, production, gift, delivery). The acquired quantity is counted once.
7. When a pool becomes depleted, its remainder keeps its value; replenishment then raises it from stage 0 as above.

### 1.4 Shared pools and consumption units

Demand is measured in **consumption units** defined by **how the resource is actually used**, declared by the game for each resource (the resource's **consumption driver**):

| Resource (illustration) | Consumption driver | One unit |
|---|---|---|
| Food, water | Each person fed | One person at the standard requirement (a person needing more or less counts proportionally) |
| Vehicle or machine fuel | Each vehicle or machine operated | One vehicle operated for the interval. Passengers and crew do not change it |
| Ammunition reserves | Each firing group in the encounter | One group |
| Medicine | Each patient treated | One patient |
| Ritual or spell components | Each relevant casting | One casting |

For each resource the game also declares **S**, the number of consumption units that produce one check. The pool record carries a **carried tally** of consumption units not yet used. At the end of each qualifying interval:

1. Add that interval's consumption units to the carried tally.
2. **Checks = the whole number of S contained in the carried tally** (round down).
3. Subtract checks × S from the tally and keep the remainder for the next interval. Incomplete units are **carried forward, never rounded up** at any interval.
4. Roll the checks one after another with the die current at that moment, stopping at once if the pool becomes depleted. A depleted pool's carried tally is set to 0.

A newly created pool has a carried tally of 0.

### 1.5 No double charging

- An expenditure is charged to **exactly one** account, exact or abstract.
- A game may hold **exact quantities and an abstract reserve together**: known units (for example loaded rounds) stay exact and fall one at a time; the die tracks only the **reserve** whose count the game does not keep. A unit moved from the reserve into exact tracking is taken from the reserve once.
- A die can never supply what is known not to exist. An exact count of zero supplies nothing, whatever the die says.
- Fixed pools (an explicit capacity such as a magazine, a charge count or a power rating) remain as the existing rules state and are not converted into stages.
- F20 days of supply is a derived view of exact stock. A pool tracked by stage does not also keep a days count for the same supply.

## Part 2. Hierarchical resource availability

### 2.1 Structure

A **resource availability table set** has five tables, one for each **severity category** (the prevailing condition):

| Category | Secondary die | Columns |
|---|---|---|
| 1 (most severe) | D4 | 4 |
| 2 | D6 | 6 |
| 3 | D8 | 8 |
| 4 | D10 | 10 |
| 5 (most favourable) | D12 | 12 |

That is 40 columns. Each column holds the **complete availability profile**: one **percentage of normal stock** for every resource category the game defines. One secondary roll selects one column and therefore every resource category at once; there is no roll per resource or per merchant. The Foundation provides one complete reference set of all 40 columns and blank templates in [Resource Availability Reference Tables](Resource%20Availability%20Reference%20Tables.md). Its figures are provisional working defaults; a game may replace any of them.

### 2.2 What a percentage means

An availability percentage is the **proportion of normal stock** that is available. A seller's **available stock level** = its normal stock of that resource category × the percentage, rounded once to a whole sale unit (Resolution rounding convention, CF-045). *Normal stock* is the quantity the GM or the game establishes for that seller when fully supplied. The percentage is **not** a probability of finding an item, and no routine per-item roll and no second purchase restriction is derived from it.

### 2.3 The three procedures

| Procedure | When | What is rolled | Effect |
|---|---|---|---|
| **Initial generation** | A profile first needs a condition | D20 selects the category, then that category's die selects the column | Records category and column |
| **Variation** | A refresh is due (2.5) | Only the current category's die. The D20 is **not** rolled | Replaces the column; category unchanged |
| **Transition** | A development justifies lasting change (2.6) | Nothing by default | The GM moves the category; then a variation roll selects a column |

**D20 category bands.** Equal bands are the **configurable working default**: 1 to 4 category 1, 5 to 8 category 2, 9 to 12 category 3, 13 to 16 category 4, 17 to 20 category 5. A game may reweight them. The GM may **assign** the category without rolling when established circumstances dictate, and records it as assigned.

**Persistence.** The category is persistent. It does not change because a session ended, because time passed or because a variation gave a poor column.

### 2.4 Profile scope

- The default is a **regional profile**. A **settlement override** (its own category, column and record line) is made only where a settlement's circumstances materially differ from its region.
- A settlement without an override uses the regional profile. All merchants and facilities share the profile of their settlement or region; merchants are not individually generated.
- The one-roll rule applies **per profile**: the regional profile and each settlement override are each rolled at most once per refresh.

### 2.5 Refresh and continuity

- **At most one routine variation roll per profile** is made in session preparation, and only when the in-game time since that profile's last refresh has reached its **refresh interval**.
- Refresh intervals are **configurable in-game durations**, declared per profile for its location, setting and economic circumstances. **Seven days is the optional fallback** used only when a game declares nothing. Illustrative ranges (not defaults): major commercial centre 1 to 3 days, established town 3 to 7, rural settlement 7 to 14, remote settlement 14 to 30; an isolated outpost depends on deliveries and wilderness on natural replenishment.
- A real-world session boundary, weekly cadence or calendar date never resets or refreshes a profile.
- **Never refresh during a continuing shopping trip.** If play resumes mid-trip, or before the interval has elapsed, the existing column is kept. A refresh is applied only in preparation, or on arrival at the profile after an absence.
- **No rerolls.** The D20 is never rerolled in a routine refresh. Ordinary merchant visits and repeated shopping attempts generate no roll and cannot be repeated for a better result.
- **Merchants carry only goods appropriate to their business.** A percentage applies only to categories a merchant actually deals in.
- **Supply severity and resupply frequency are independent.** The category and column say how much can be supplied; the interval says how often it is re-examined.

### 2.6 Stock, events and transitions

- Where quantities are tracked, **purchases reduce established stock.** A refresh **never erases previous purchases, losses or other recorded stock changes, never creates unexplained inventory and never overrides established fictional circumstances**. At a refresh, tracked stock is restored only toward the new available stock level, never above that level, and stock actually held is never removed by the refresh.
- **Actual events change stock directly:** deliveries, losses, raids, disruptions and player interventions add or remove tracked stock at once.
- **Transition.** A lasting change of category needs a **recorded cause** (for example a route cut or restored, a destroyed or rebuilt facility, a harvest, a sustained player intervention). **Ordinary developments change the category by one step** (toward category 1 for deterioration, toward category 5 for recovery). **Exceptional developments may justify a larger change at the GM's discretion**, with the cause recorded. The category stays within 1 to 5. After a transition, the new category's die selects the column. Recovery is causal and gradual; it is never automatic with time.
- **Lasting conditions and regional indicators.** A [lasting condition](World%20Simulation.md#lasting-conditions-u19-06) (a drought, a siege) or, where the campaign uses them, a recorded change in an F24 regional indicator may be cited as a cause; the records are never required to move together, and neither sets a category by itself.

### 2.7 Interaction with existing market rules

| Existing rule | Relation |
|---|---|
| F17D codes C, R, Ra, U | Unchanged. The profile never changes a code. Access is decided first. |
| F17 stock and restock | The profile's refresh interval replaces the weekly restock note for that profile only. Where a game does not use this file, F17 is unchanged. |
| F18 price | Unchanged. A profile adds no price factor. |
| F18C market state, price factors, limits | Unchanged and authoritative where used. **Availability, F18C states, prices, access and stock stay distinct; no scarcity effect is applied twice.** A game that uses both declares which one expresses each shortage. |
| F20 days of supply | Exact food and water stock stays in days of supply; a stage-tracked pool is a game choice for an uncounted supply (1.5). |
| F24 world simulation | Cited causes only (2.6). |

## GM availability record

One line per profile (regional or settlement override):

| Field | Content |
|---|---|
| Unit | Region or settlement name, and whether regional or an override |
| Category | 1 to 5, and whether rolled (D20) or assigned |
| Die and column | The secondary die and the selected column number |
| Percentages | The column's percentage for each resource category (copied once from the table) |
| Last refresh | In-game date and time of the last variation or transition |
| Interval | Refresh interval (seven days if none declared) |
| Notes | Causes of transitions; deliveries, losses, interventions; tracked stock changes |

Blank form:

| Unit | Category (D20 / assigned) | Die and column | Percentages by resource category | Last refresh (in-game) | Interval | Notes |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

Pool record (one line per depletion-tracked pool): pool and holder; stage (die); consumption driver and unit; S; carried tally; Q; remainder; separate stock; date of last check.

## Worked examples

Numbers in the examples are fixtures chosen to exercise the procedures. They are not defaults, and no example is canon.

**Example 1, modern: vehicle fuel (S = 1, Q = 10 litres).** Fuel is a pool at D10 (stage 4); the interval is a day of driving and the driver is the vehicle operated. A car carrying four people and a car carrying one each give 1 unit a day: 1 check. Day 1 roll 7: no change. Day 2 roll 2: the pool drops to D8. The group buys 20 litres: D8 rises to D10 and then to D12 (stage 5), nothing left over. Buying 30 litres instead: D10, D12, and the 10 litres left over become separate exact stock.

**Example 2, survival: shared food (S = 4, Q = 10 rations).** Three people at the standard requirement, pool at D8 (stage 3). Day 1: units 3, carried tally 3, checks ⌊3÷4⌋ = 0, tally kept 3. Day 2: tally 6, 1 check (roll 5: no change), tally 2. Day 3: tally 5, 1 check (roll 1: the pool drops to D6), tally 1. Foraging yields 15 rations: remainder 15, D6 rises to D8 (remainder 5), which stays on the record.

**Example 3, fantasy: spell components (exact plus reserve).** A caster holds three exact rare crystals, reduced one per use, and a pouch of common powder tracked as a pool at D10 with the casting as driver (S = 3). A casting that uses a crystal is charged to the exact count only. Each casting that uses the powder adds one unit; the third casting in the carried tally triggers one check. If the crystals reach zero, the die cannot supply any.

**Example 4, availability (settlement override).** A region's profile is category 3 (D8), column 5 (percentages from the [Reference Tables](Resource%20Availability%20Reference%20Tables.md): food 55%, water 60%, medicine 35%). A frontier settlement's circumstances materially differ, so it gets its own profile: D20 = 7, category 2 (D6); D6 = 4, column 4 (food 30%, water 45%, medicine 20%, fuel 15%, tools 30%, construction materials 25%, ammunition 20%, clothing 55%). Its normal food stock is 40 units; 30% available stock is 12 units. The interval is the seven-day fallback. The group returns on day 4 of the same trip: the column is kept. After 12 days away, at the next preparation the interval has elapsed: the GM rolls only D6 and records the new column; had a bridge been destroyed, the GM would record that cause and move the category one step.

**Example 5, stock continuity.** A seller has a normal stock of 80 units; at the old column (50%) its level is 40 and it holds 40. The group buys 15: 25 held. At refresh the new column is 25%: level 20. The seller keeps the 25 it holds (nothing is removed) and receives no restock until its stock is below 20. At a later refresh to 75% the level is 60: it may restock toward 60, never above it, with the deliveries explained in the fiction.

## Verification reference

Depletion longevity, boundaries and the executed checks are in the [RDA Evidence](../Validation/Release%20Acceptance/RDA%20Evidence/README.md). At threshold 1–2 with independent checks and no replenishment: stage probabilities 1/6, 1/5, 1/4, 1/3, 1/2 and expected checks 6, 5, 4, 3, 2 (20 from D12). This arithmetic validates the threshold; it is not a balance finding.
