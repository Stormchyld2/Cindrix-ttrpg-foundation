# Resource Depletion and Availability

- Record ID: RDA (decision CF-048; owner decisions pending: OQ-13 to OQ-24 in the [Decision Register](../Development/DECISION-REGISTER.md))
- Owner / authority: owner direction of 2026-12-22 (resource dice and hierarchical condition tables) and 2026-12-23 (resource depletion and availability design direction), recorded in [Comparative SRD Research](../Research/External%20References/Comparative%20SRD%20Research.md#017--owner-approved-resource-depletion-and-availability-design-direction-2026-12-23); implementation authorized by the owner on 2026-12-23 14:06Z.
- Approval classification: **Proposed.** The design direction is owner-approved. The structure and procedures below implement it. Every numerical value and every point listed in [Open owner decisions](#open-owner-decisions) is **not approved**; numerical values shown are validation references or worked-example fixtures, not defaults. Nothing here has been playtested.
- Applicable revision: Foundation main after `fd4eacc`.
- Related records: [Economics and Trade](Economics%20and%20Trade.md) (F17, F17D, F18C), [Inventory Rules](Inventory%20Rules.md), [Survival](Survival.md) (F20), [World Simulation](World%20Simulation.md) (F24), [Time and Actions](Time%20and%20Actions.md), [Resolution](Resolution.md) (rounding, CF-045), [Campaign Profiles](Campaign%20Profiles.md).

## Purpose

Two optional, genre-neutral procedures that answer two different questions and are never merged:

- **Depletion** answers *how long the supplies a group already holds will last*. It is an abstract alternative to exact counting for supplies whose exact quantity the game does not need to know.
- **Availability** answers *how much of a resource a place can offer right now*. It is a reusable regional or settlement supply condition that persists between sessions.

The two share one table style (a die selects a stage or column) so that a GM learns one idea. Neither adds a mandatory subsystem. A game that wants only exact counts, or only fixed pools, or only the existing F18C market states, uses none of this file.

## Applicability and prerequisites

- Optional. A game elects depletion, availability, both or neither, and may elect them for some resources only.
- D100 remains the primary resolution mechanic and D20 the established secondary mechanic. Depletion adds the dice D12, D10, D8, D6 and D4 and availability adds D4, D6, D8, D10 and D12 **only when elected**; a game that does not elect them needs no further dice.
- Paper only. A pencil, the record in [GM availability record](#gm-availability-record) and physical dice suffice. No grid, hex, software or per-transaction simulation is used.
- No game-specific content. Resources, categories, intervals and table values are supplied by the campaign. The examples are illustrations, not canon, and not defaults.

## Terms and what stays separate

| Term | Meaning | Owner of the fact |
|---|---|---|
| Resource quantity | How much of a supply a holder has | Exact count (Inventory, F20 days of supply) or a depletion stage (this file) |
| Equipment condition | Wear of an item (Usable, Degraded, Unusable) | Inventory Rules, F21 |
| Temporary readiness | Short-term fitness such as fatigue or pressure | Existing readiness and pressure rules |
| Permanent competence | Skills and competencies | Competencies, Advancement |
| Access | Whether the buyer may obtain an item (codes C, R, Ra, U) | F17D |
| Stock | What a seller physically holds | F17, Inventory Rules |
| Availability profile | How much a place can supply in a resource category | This file |
| Market state and price | F18C route, local supply, state, price factor, purchase limits | Economics and Trade F18C |
| Affordability and price | Purchasing power and cost | F18, F18A |
| Legal restriction | Permission to possess or sell | Law and faction rules, access step of F17D |

A stage or profile never changes any other row of this table. Each effect is applied **once, at its own layer**: a shortage already expressed by an F18C state price factor is not priced a second time by the availability profile, and a depleted stage is never also charged as an exact quantity (see [No double charging](#15-no-double-charging)).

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

Labels are optional descriptions, not rules. A pool starts at the stage the GM states from the fiction, or at the stage its starting supply is converted to under [replenishment](#13-replenishment).

### 1.2 Depletion check

1. A **qualifying interval** is a span of consumption the game has declared meaningful for that resource (for example a day of food, an operating interval of fuel, the aftermath of an encounter for ammunition reserves). The game declares the interval per resource. Individual uses inside an interval do not trigger checks. There is no default interval.
2. At the end of each qualifying interval in which the pool was actually used, roll the pool's current die once.
3. If the roll is **at or below the game's depletion threshold T**, the pool drops one stage (D12 to D10, D10 to D8, D8 to D6, D6 to D4, D4 to depleted). Otherwise the stage is unchanged.
4. Depleted means exhausted: the pool supplies nothing. The consequences of lacking the supply are those of the existing rule for that supply (for example F20 deprivation for food and water, Inventory Rules for ammunition). This file adds no new penalty.
5. A pool not used during the interval is not checked.

The depletion threshold T is a game declaration. The proposed standard is a roll of 1 or 2 (T = 2), which is **pending owner approval** (OQ-16). Its probabilities and longevity are validated in [Verification reference](#verification-reference); the validation does not approve it.

### 1.3 Replenishment

Replenishment restores a pool by the supplies **actually acquired**, never by time alone and never by an unsupported assertion.

1. The game declares for each resource a **restoration quantity** Q, the amount of that supply that restores one stage (pending owner decision OQ-18; Q may differ by resource and by stage).
2. Acquired quantity ÷ Q (whole stages, the remainder is kept as a tally on the record and added to the next acquisition; the tally is never rounded up) gives the stages restored. The pool rises that many stages, to a maximum of stage 5. At stage 5 a tally is not kept: acquisition beyond the maximum is simply surplus stock held outside the pool (exact quantity or discarded).
3. A pool cannot rise past what its holder can store or carry under the existing capacity rules.
4. Acquisition is whatever the existing rules produce: purchase, scavenging, production, gift, delivery. The acquired quantity is counted once.

### 1.4 Shared pools and consumer numbers

A pool may be shared by several consumers. Measure demand in **consumer units**: one consumer using the resource's standard requirement counts 1; a consumer needing double counts 2; a consumer not using it counts 0. The game declares per resource a **group size per check** S (pending owner decision OQ-19). For each qualifying interval the pool is checked

**⌈consumer units ÷ S⌉** times (ceiling, CF-045), each check rolled with the die current at that moment, stopping early if the pool is depleted.

Examples of the arithmetic are in the [worked examples](#worked-examples). A pool shared by more people therefore reaches depletion sooner without any per-person bookkeeping.

### 1.5 No double charging

- An expenditure is charged to **exactly one** account, exact or abstract.
- A game may hold **exact quantities and an abstract reserve together**: known units (for example loaded rounds) stay exact and are reduced one at a time; the die tracks only the **reserve** whose count the game does not keep. A unit moved from the reserve into exact tracking is taken from the reserve once and the reserve is checked normally afterwards.
- A die can never supply what is known not to exist. If the exact count is zero, nothing is available from that count regardless of the die.
- Fixed pools (an explicit capacity such as a magazine, a charge count or a power rating) remain as the existing rules state them and are not converted into stages.
- F20 days of supply is a derived view of exact stock. A pool tracked by stage does not also keep a days count for the same supply.

## Part 2. Hierarchical resource availability

### 2.1 Structure

A **resource availability table set** has five tables, one for each **prevailing condition** (a severity category):

| Category (position) | Secondary die | Columns |
|---|---|---|
| 1 (most severe) | D4 | 4 |
| 2 | D6 | 6 |
| 3 | D8 | 8 |
| 4 | D10 | 10 |
| 5 (most favourable) | D12 | 12 |

That is 40 columns in all. Each column holds the **complete availability profile**: one **availability percentage** for every **resource category** the game defines (for example food, water, medicine, fuel, tools, construction materials, ammunition; the list belongs to the game and may be shorter or longer). A single secondary roll selects one column and therefore the percentage of every resource category at once; there is no roll per resource or per merchant.

Category names, the number of resource categories, and every percentage are game content (pending OQ-23). The tables are authored by the game; the Foundation supplies the structure only. Authoring guidance (not a rule): order the columns so that a higher column number is not less favourable than a lower one, so that a roll of 1 is always the worst case of its table.

### 2.2 The three procedures

| Procedure | When | What is rolled | Effect |
|---|---|---|---|
| **Initial generation** | A region or settlement profile first needs a condition | D20 selects the category (illustrative bands below), then that category's die selects the column | Records category and column |
| **Variation** | A refresh is due (section 2.4) | Only the current category's die. The D20 is **not** rolled | Replaces the column; category unchanged |
| **Transition** | A development justifies lasting change | None by default | The GM moves the category (see 2.5); then a variation roll selects a column |

**D20 category bands.** The bands and any weighting are a game and owner decision (OQ-14). Illustrative equal bands: 1 to 4 category 1, 5 to 8 category 2, 9 to 12 category 3, 13 to 16 category 4, 17 to 20 category 5. The GM may **assign** the category without rolling when established circumstances dictate (for example a city that is known to be well supplied); the assignment is recorded as such.

**Persistence.** The category is a persistent condition of the profile. It does not change because a session ended, because time passed, or because a variation roll gave a poor column.

### 2.3 What an availability percentage means

The meaning of the percentage is an **unresolved owner decision** (OQ-13) and is not settled by this file. The candidate readings are: the fraction of normal stock a seller holds; the probability that a sought item is present; a purchase restriction; or an approved combination. The structure above, the single-roll rule and the record work identically under each reading. Until OQ-13 is decided, a game that elects this framework must state in its declaration which one reading it uses; the Foundation default is none.

### 2.4 Profile scope, refresh and continuity

- A **profile** belongs to a unit the game names, a region or a settlement (pending OQ-15; recommended default region, with a separate settlement profile only where circumstances materially differ). All merchants and facilities in the unit **share** the profile; merchants are not individually generated.
- **At most one routine variation roll per applicable profile** is made in session preparation, and only when the in-game time since the profile's last refresh has reached its **refresh interval**. The game declares the interval per profile (pending OQ-20; the research lists candidate ranges by settlement type, none adopted). Intervals are in in-game time. A real-world session boundary, weekly cadence or calendar date never resets or refreshes a profile.
- **Never refresh during a continuing shopping trip.** If play resumes in the middle of a shopping trip, or before the interval has elapsed, the existing column is kept. A refresh may be applied only in preparation, or on arrival at the profile after an absence; it is never applied between two visits that are part of the same trip.
- **No rerolls.** Ordinary merchant visits and repeated shopping attempts generate no availability roll and cannot be repeated to look for a better result.
- **Merchants carry only goods appropriate to their business.** A percentage applies only to the resource categories the merchant actually deals in.
- **Supply severity and resupply frequency are independent.** The category and column say how much can be supplied; the refresh interval says how often it is re-examined. Frequent refreshes may still be poor.

### 2.5 Stock, events and transitions

- Where quantities are tracked, **purchases reduce established stock.** A refresh never erases previous transactions, never conjures stock the fiction does not explain and never overrides established fictional circumstances. At a refresh, tracked stock is restored only toward the level the new column allows, never below the stock actually held and never above that level; stock actually held is not removed by a refresh.
- **Actual events change stock directly:** deliveries, losses, raids, disruptions and player interventions add or remove tracked stock at once, without waiting for a refresh.
- **Transition.** A lasting change of category needs a **recorded cause** (for example a route cut or restored, a destroyed or rebuilt facility, a harvest, a sustained player intervention). The GM declares it and records the cause on the record; one cause moves a profile only as far as the fiction justifies. The triggers and step size, and the link to the F24 regional indicators, are pending (OQ-22). After a transition a variation roll with the new die selects the column. Recovery is causal and may be gradual; it is never automatic with time.
- **Regional indicators.** F24 indicators (food distribution, transportation, economy, healthcare and others) and this file's categories describe the same fiction at different scales. Any change recorded in an F24 indicator may be cited as a cause; the two records are never required to move together unless the game says so.

### 2.6 Interaction with existing market rules

| Existing rule | Relation |
|---|---|
| F17D codes C, R, Ra, U | Unchanged. The profile never changes a code. Access is decided first. |
| F17 stock and weekly restock | Where a game uses this framework, the refresh interval replaces the weekly restock note for that profile. Where it does not, F17 is unchanged. |
| F18 price | Unchanged. A profile adds no price factor. |
| F18C market state, price factors, category limits | Unchanged and still authoritative for any game that uses them. A category or column does not by itself add a price factor or a purchase limit. How (and whether) a profile feeds an F18C state is pending (OQ-21). Never apply both a state factor and a profile penalty for the same shortage. |
| F20 days of supply, rations | Exact food and water stock stays in days of supply. A pool tracked by stage is a game choice for a supply that is not counted exactly (1.5). |
| F24 world simulation | Cited causes only (2.5). |

## GM availability record

One line per profile. Fields:

| Field | Content |
|---|---|
| Unit | Region or settlement name |
| Category | 1 to 5, and whether rolled (D20) or assigned |
| Die and column | The secondary die and the selected column number |
| Percentages | The column's percentage for each resource category (copied once from the table) |
| Last refresh | In-game date and time of the last variation or transition |
| Interval | Refresh interval the game set for this profile |
| Notes | Causes of transitions, deliveries, losses, interventions, tracked stock changes |

Blank form:

| Unit | Category (D20 / assigned) | Die and column | Percentages by resource category | Last refresh (in-game) | Interval | Notes |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

Pool record for depletion (one line per tracked pool): pool and holder; stage (die); resource-specific interval; consumer units; S; threshold T; tally toward the next stage; date of last check.

## Open owner decisions

These are **not decided**. Each is stated with alternatives and a recommendation in the [Owner Decision Package](../Validation/Release%20Acceptance/RDA%20Evidence/Owner%20Decision%20Package.md).

| ID | Question |
|---|---|
| OQ-13 | Meaning of an availability percentage |
| OQ-14 | D20 severity boundaries and weighting |
| OQ-15 | Profile scope: region or settlement |
| OQ-16 | Final depletion threshold |
| OQ-17 | Resource-specific consumption intervals |
| OQ-18 | Replenishment conversions |
| OQ-19 | Shared-pool consumption scaling |
| OQ-20 | Refresh interval defaults |
| OQ-21 | Relation of a profile to F18C market states |
| OQ-22 | Persistent condition transition triggers and step size |
| OQ-23 | Availability table values and resource categories |
| OQ-24 | Whether the Foundation ships a calibrated reference table or only the empty structure |

## Worked examples

The examples are illustrations. Their numbers are fixtures chosen to exercise the procedures and are **not** defaults or approved values. No example is canon.

**Example 1, modern: car fuel (depletion, T = 2, S = 4).** A group of four drives a vehicle. Fuel is a pool at stage 4 (D10) and the game's fuel interval is one day of driving. At the end of a driving day: consumer units 4, S = 4, so ⌈4÷4⌉ = 1 check. Roll D10 = 7: no change. The next driving day the roll is 2: the pool drops to D8. The group then buys 20 litres at a station; Q = 10 litres per stage so the pool, at D8 (stage 3), rises two stages to D12 (stage 5, the cap), tally 0. The tank's exact fill (a fixed pool) is unchanged by the die.

**Example 2, survival: shared food (depletion, T = 2, S = 4).** A party of 8 carries food as a pool at stage 3 (D8). Consumer units 8, S = 4: ⌈8÷4⌉ = 2 checks per day. First roll D8 = 5: no change; second roll D8 = 1: drop to D6. Another party member with a double requirement would raise the units to 10 and the checks to 3. Foraging yields 15 units; Q = 10, so the pool, now at D6 (stage 2), rises one stage to D8 (stage 3) and a tally of 5 is kept toward the next stage.

**Example 3, fantasy: spell components (exact plus reserve).** A caster holds three exact rare crystals (tracked one by one, each use reduces the count by one) and a pouch of common reagent powder tracked as a pool at stage 4. A casting that uses a crystal is charged to the exact count only. Only an interval in which the powder is used (a day of casting) triggers a check of the pouch. If the crystals reach zero the die cannot supply any.

**Example 4, availability (settlement, fixture table).** A frontier settlement has no profile. The GM rolls D20 = 7, category 2 (D6). Rolling D6 = 4 selects column 4. The fixture table's column 4 reads food 30%, water 45%, medicine 20%, fuel 15%, tools 30%, construction materials 25%, ammunition 20% (the research's illustrative severe-shortage table, used here only as a fixture). The profile is recorded with a 7-day interval. The group visits the market on day 2 and returns on day 4 during the same trip: the column is kept. After the group goes away for 12 days, at the next preparation the interval has elapsed: the GM rolls only D6 (not D20) and records column 6; had a bridge been destroyed, the GM would instead record the cause and move the category.

**Example 5, availability and stock.** The market stocks 40 tracked units of an item at the old column. The group buys 15 (25 remain). At refresh the new column allows a normal stock level of 20: the market keeps its 25 (nothing is removed) and receives no restock until its stock falls below 20.

## Verification reference

The depletion threshold validation (exact fractions) and the executed checks are in the [RDA Evidence](../Validation/Release%20Acceptance/RDA%20Evidence/README.md). Reference results at T = 2 with independent checks and no replenishment: probabilities 1/6, 1/5, 1/4, 1/3, 1/2; expected checks to leave each stage 6, 5, 4, 3, 2 (total 20 from D12). These validate the proposed threshold's arithmetic and do not approve it.
