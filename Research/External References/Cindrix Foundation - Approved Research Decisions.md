# Cindrix TTRPG Foundation — Approved Comparative Research Decisions

**Living implementation reference | Revision 1 | 24 December 2026**  
**Owner:** Jay · **Design collaborator:** Atlas  
**Scope:** approved additions arising from the separate comparative SRD research and paper-TTRPG design discussion; not the complete Foundation approval register.

## Purpose and status

This is the standalone decision document for our research-driven mechanical enhancements. It is deliberately outside the repository so the research discussion can continue without interrupting Claude's active development session. It captures the final rules and decisions at the recorded checkpoint in full detail, rather than the initial proposed mechanics or a synopsis.

**Do not implement an item merely because it appears here.** Approved design and implementation status are different. Already implemented work must not be implemented a second time. Future additions belong in this document until Jay expressly schedules a separate implementation batch. Authoritative mechanics remain in the Foundation repository; this document is a portable snapshot and decision record, not an overriding ruleset.

### Decision and implementation index

| Item | Research topics | Approval / integration records | Status at snapshot |
|---|---|---|---|
| Resource depletion | R18 | CF-048–050; OQ-16–19; CF-045 rounding | Implemented; owner-approved structure and provisional numerical working defaults |
| Regional/settlement resource availability | R19–20 | CF-048–050; OQ-13–15, OQ-20–24 | Implemented; owner-approved structure and provisional numerical working defaults |
| Universal progress tracking | R11–17 | CF-051–054; OQ-25–28 | Implemented as the single authoritative extended-task framework; numerical calibration outstanding |
| Independent danger tracking | R11–17, within UPT | CF-051–054 | Implemented within UPT; not a separate subsystem |
| Character/module complexity, NPC and encounter design, ability specification, hazards | R39, R43–49, R51, R71–72 | Research candidates only | Not approved for mechanical implementation in this discussion; retain for review |

### Non-negotiable design boundaries

- D100 remains primary and D20 the established secondary die. Other polyhedral dice are justified optional tools only.
- Paper-first, theater-of-the-mind play. No mandatory grid, tokens, software or external service. A dice tray utility may be offered separately but is not required or commissioned here.
- Foundation stays genre-neutral, classless at its base, modular and usable for a single campaign profile or multiple configurable ones. Blackbox Protocol, Signal Lost, Dead Zone and Avendria's Legacy are application examples, not mandatory defaults.
- Minimal bookkeeping: one record for one fact, one mechanical effect for one cause, no duplicate progress/resource/stock ledger unless different facts genuinely need separate records.
- Retain established time, prerequisites, costs, constraints, explicit subsystem exceptions and source traceability. Real-world session cadence must not reset the game world.
- No new mechanics, numerical values or balancing adjustments without owner authorization. Provisional defaults are not playtested or final.
- General comparative research findings are inspiration only. Do not copy third-party games' settings, wording or entire systems; no license clearance is established by this record.
- This artifact does not authorize changes to Claude's current assignment, development phase, issue register or other repositories.

### Source checkpoint and evidence

The read-only repository checkpoint is [main at a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/commit/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c), observed 24 December 2026. The primary research record is [Comparative SRD Research.md](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Research/External%20References/Comparative%20SRD%20Research.md), especially the initial 22 December approval and sections 017 and 018 (blob `f18dfd6b9fb30ecfdfbc2c742c87608b327a7768`). Later owner approvals and integration are recorded in the [Decision Register](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Development/DECISION-REGISTER.md) (blob `b1d4332a5380e855913d6889ded9d48277237d8a`).

The following three chapters preserve the **complete current rules text**, including worked examples, populated reference tables and blank templates, as retrieved from the owner repository. Headings and source links are adapted for this portable document; no mechanical wording or numbers are changed. Earlier tentative parameters in the research record were resolved by subsequent owner decisions, so the final implementation text takes precedence over initial research proposals.

| Chapter | Authoritative source | Retrieved blob SHA |
|---|---|---|
| 1 | [Resource Depletion and Availability.md](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md) | `a33d7def6e16695a1f2b4def146d20e07e9d1762` |
| 2 | [Resource Availability Reference Tables.md](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Resource%20Availability%20Reference%20Tables.md) | `13b7c1d70b1297bbecb22e6c995601a93af20aa5` |
| 3 | [Universal Progress Tracking.md](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md) | `c1f83d54f5245d810578359443895dbf3a26be02` |

**RDA verification status.** The implementation [c4306a7](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/commit/c4306a73894ad27fa96d5284ea4ff655c0dffb87) recorded 39 implementation desk checks. CF-050 records Jay's approval of the three housekeeping choices (reset the carried consumption tally on depletion, retain the replenishment remainder during depletion, round reference figures to the nearest 5), and Atlas's targeted independent verification as reported by Jay: all twelve decisions, 40 columns/320 percentages and representative calculations. [RDA evidence](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Validation/Release%20Acceptance/RDA%20Evidence/README.md). This document reads back the current files; it does not rerun those tests or independently claim new test results.

**UPT verification status.** CF-052 records implementation of the four OQ-25–28 decisions, 38 initial desk checks and archived R02 material. CF-053 records corrections after review of `d17c6c2`, six additional archived passages (22 total), 41 desk checks and the corrected count of 34 possible progress states including zero across the four sizes. CF-054 records the explicit retention of investigation's specialized objective and defender trace targets and the targeted independent verification of `8c01d3d` as reported by Jay. [UPT evidence](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Validation/Release%20Acceptance/UPT%20Evidence/README.md). Human playtesting, pacing and numerical calibration remain open for both systems. No new independent verification or human playtesting is asserted in this document.

---

## 1. Resource Depletion and Availability

- Record ID: RDA (decisions CF-048 and CF-049)
- Owner / authority: owner direction of 2026-12-22 and 2026-12-23 recorded in [Comparative SRD Research](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Research/External%20References/Comparative%20SRD%20Research.md#017--owner-approved-resource-depletion-and-availability-design-direction-2026-12-23); implementation authorized 2026-12-23 14:06Z; the twelve design decisions (OQ-13 to OQ-24) were resolved by the owner on 2026-12-23 14:24Z and are recorded in the [Decision Register](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Development/DECISION-REGISTER.md) under CF-049.
- Approval classification: the **structure and procedures** are owner-approved (CF-049). **Every numerical value is a provisional working default that requires calibration and playtesting**, including the depletion threshold, the equal D20 bands, the seven-day fallback interval and every figure in the [Reference Tables](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Resource%20Availability%20Reference%20Tables.md). Nothing here has been playtested; human playtesting and calibration obligations are preserved.
- Applicable revision: Foundation main after `ea03755`.
- Related records: [Economics and Trade](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Economics%20and%20Trade.md) (F17, F17D, F18C), [Inventory Rules](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Inventory%20Rules.md), [Survival](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Survival.md) (F20), [World Simulation](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/World%20Simulation.md) (F24), [Time and Actions](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Time%20and%20Actions.md), [Resolution](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Resolution.md) (rounding, CF-045), [Campaign Profiles](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Campaign%20Profiles.md).

### Purpose

Two optional, genre-neutral procedures that answer different questions and are never merged:

- **Depletion** answers *how long the supplies a group already holds will last*. It is an abstract alternative to exact counting for supplies whose exact quantity the game does not need to know.
- **Availability** answers *how much of a resource a place can supply right now*. It is a reusable regional or settlement supply condition that persists between sessions.

Both use one table style (a die selects a stage or a column). Neither adds a mandatory subsystem. A game that wants only exact counts, only fixed pools, or only the F18C market states uses none of this file.

### Applicability and prerequisites

- Optional. A game elects depletion, availability, both or neither, and may elect them for some resources only.
- D100 remains the primary resolution mechanic and D20 the established secondary mechanic. D12, D10, D8, D6 and D4 are needed **only when elected**.
- Paper only. A pencil, the records below and physical dice suffice. No grid, hex, software or per-transaction simulation is used.
- No game-specific content. Resources, categories, intervals and values are configurable; the examples and the reference tables are illustrations and working defaults, not canon.

### Terms and what stays separate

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

A stage or profile never changes any other row. Each effect is applied **once, at its own layer**: a shortage already expressed by an F18C state factor is not applied a second time by an availability profile; a profile adds no price factor, purchase limit or access restriction; and a depleted stage is never also charged as an exact quantity (see [No double charging](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md#15-no-double-charging)).

### Part 1. Stepped resource depletion

#### 1.1 Stages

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

#### 1.2 Depletion check

1. A **qualifying interval** is a span of use the game declares meaningful for that resource. Intervals are **game-configurable**; the list below gives illustrations only, not defaults. Individual uses inside an interval trigger nothing.
2. At the end of a qualifying interval in which the pool was used, the pool is checked as many times as section 1.4 requires. A check is one roll of the pool's current die.
3. If the roll is **1 or 2** (depletion threshold 1–2), the pool drops one stage (D12 to D10, D10 to D8, D8 to D6, D6 to D4, D4 to depleted). Otherwise the stage is unchanged.
4. Depleted means exhausted: the pool supplies nothing. Consequences are those of the existing rule for that supply (for example F20 deprivation for food and water). This file adds no new penalty.
5. A pool not used during the interval is not checked.

The threshold 1–2 is **owner-adopted subject to playtesting**. A game may declare a different threshold; the probabilities and longevity for thresholds 1, 2 and 3 are in the [RDA Evidence](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Validation/Release%20Acceptance/RDA%20Evidence/README.md).

Illustrative qualifying intervals (not defaults): food, a day; water, a day or an extended activity; ammunition reserves, after an encounter; fuel, an operating interval of the vehicle or machine; medicine, a treatment; crafting materials, a work interval; ritual or spell components, a relevant casting; batteries, an operating interval; settlement provisions, a week; expedition supplies, a travel interval.

#### 1.3 Replenishment

Replenishment restores a pool from the supplies **actually acquired**, never from time alone.

1. For each resource the game declares a **restoration quantity Q**: the fixed quantity of that supply that restores one stage. Q is one figure per resource; a game may declare a different Q for a particular stage.
2. The pool keeps a **remainder** (a tally of acquired quantity not yet enough for a stage). When supplies are acquired, add the acquired quantity to the remainder. While the pool is below stage 5 and the total is at least Q, subtract Q and raise the pool one stage. Repeat.
3. If the pool is below stage 5 after that, the total left (always less than Q) is the new remainder and stays on the record.
4. If the pool reaches stage 5, any quantity left over is **not lost and is not kept as a remainder**: it is recorded as **separate exact stock**. The holder may later add separate stock to the pool; that is then an acquisition, counted once, and the quantity leaves the separate stock.
5. A pool cannot rise past what its holder can store or carry under the existing capacity rules.
6. Acquisition is whatever the existing rules produce (purchase, scavenging, production, gift, delivery). The acquired quantity is counted once.
7. When a pool becomes depleted, its remainder keeps its value; replenishment then raises it from stage 0 as above.

#### 1.4 Shared pools and consumption units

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

#### 1.5 No double charging

- An expenditure is charged to **exactly one** account, exact or abstract.
- A game may hold **exact quantities and an abstract reserve together**: known units (for example loaded rounds) stay exact and fall one at a time; the die tracks only the **reserve** whose count the game does not keep. A unit moved from the reserve into exact tracking is taken from the reserve once.
- A die can never supply what is known not to exist. An exact count of zero supplies nothing, whatever the die says.
- Fixed pools (an explicit capacity such as a magazine, a charge count or a power rating) remain as the existing rules state and are not converted into stages.
- F20 days of supply is a derived view of exact stock. A pool tracked by stage does not also keep a days count for the same supply.

### Part 2. Hierarchical resource availability

#### 2.1 Structure

A **resource availability table set** has five tables, one for each **severity category** (the prevailing condition):

| Category | Secondary die | Columns |
|---|---|---|
| 1 (most severe) | D4 | 4 |
| 2 | D6 | 6 |
| 3 | D8 | 8 |
| 4 | D10 | 10 |
| 5 (most favourable) | D12 | 12 |

That is 40 columns. Each column holds the **complete availability profile**: one **percentage of normal stock** for every resource category the game defines. One secondary roll selects one column and therefore every resource category at once; there is no roll per resource or per merchant. The Foundation provides one complete reference set of all 40 columns and blank templates in [Resource Availability Reference Tables](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Resource%20Availability%20Reference%20Tables.md). Its figures are provisional working defaults; a game may replace any of them.

#### 2.2 What a percentage means

An availability percentage is the **proportion of normal stock** that is available. A seller's **available stock level** = its normal stock of that resource category × the percentage, rounded once to a whole sale unit (Resolution rounding convention, CF-045). *Normal stock* is the quantity the GM or the game establishes for that seller when fully supplied. The percentage is **not** a probability of finding an item, and no routine per-item roll and no second purchase restriction is derived from it.

#### 2.3 The three procedures

| Procedure | When | What is rolled | Effect |
|---|---|---|---|
| **Initial generation** | A profile first needs a condition | D20 selects the category, then that category's die selects the column | Records category and column |
| **Variation** | A refresh is due (2.5) | Only the current category's die. The D20 is **not** rolled | Replaces the column; category unchanged |
| **Transition** | A development justifies lasting change (2.6) | Nothing by default | The GM moves the category; then a variation roll selects a column |

**D20 category bands.** Equal bands are the **configurable working default**: 1 to 4 category 1, 5 to 8 category 2, 9 to 12 category 3, 13 to 16 category 4, 17 to 20 category 5. A game may reweight them. The GM may **assign** the category without rolling when established circumstances dictate, and records it as assigned.

**Persistence.** The category is persistent. It does not change because a session ended, because time passed or because a variation gave a poor column.

#### 2.4 Profile scope

- The default is a **regional profile**. A **settlement override** (its own category, column and record line) is made only where a settlement's circumstances materially differ from its region.
- A settlement without an override uses the regional profile. All merchants and facilities share the profile of their settlement or region; merchants are not individually generated.
- The one-roll rule applies **per profile**: the regional profile and each settlement override are each rolled at most once per refresh.

#### 2.5 Refresh and continuity

- **At most one routine variation roll per profile** is made in session preparation, and only when the in-game time since that profile's last refresh has reached its **refresh interval**.
- Refresh intervals are **configurable in-game durations**, declared per profile for its location, setting and economic circumstances. **Seven days is the optional fallback** used only when a game declares nothing. Illustrative ranges (not defaults): major commercial centre 1 to 3 days, established town 3 to 7, rural settlement 7 to 14, remote settlement 14 to 30; an isolated outpost depends on deliveries and wilderness on natural replenishment.
- A real-world session boundary, weekly cadence or calendar date never resets or refreshes a profile.
- **Never refresh during a continuing shopping trip.** If play resumes mid-trip, or before the interval has elapsed, the existing column is kept. A refresh is applied only in preparation, or on arrival at the profile after an absence.
- **No rerolls.** The D20 is never rerolled in a routine refresh. Ordinary merchant visits and repeated shopping attempts generate no roll and cannot be repeated for a better result.
- **Merchants carry only goods appropriate to their business.** A percentage applies only to categories a merchant actually deals in.
- **Supply severity and resupply frequency are independent.** The category and column say how much can be supplied; the interval says how often it is re-examined.

#### 2.6 Stock, events and transitions

- Where quantities are tracked, **purchases reduce established stock.** A refresh **never erases previous purchases, losses or other recorded stock changes, never creates unexplained inventory and never overrides established fictional circumstances**. At a refresh, tracked stock is restored only toward the new available stock level, never above that level, and stock actually held is never removed by the refresh.
- **Actual events change stock directly:** deliveries, losses, raids, disruptions and player interventions add or remove tracked stock at once.
- **Transition.** A lasting change of category needs a **recorded cause** (for example a route cut or restored, a destroyed or rebuilt facility, a harvest, a sustained player intervention). **Ordinary developments change the category by one step** (toward category 1 for deterioration, toward category 5 for recovery). **Exceptional developments may justify a larger change at the GM's discretion**, with the cause recorded. The category stays within 1 to 5. After a transition, the new category's die selects the column. Recovery is causal and gradual; it is never automatic with time.
- **Regional indicators.** F24 indicators (food distribution, transportation, economy, healthcare and others) may be cited as a cause; the records are never required to move together.

#### 2.7 Interaction with existing market rules

| Existing rule | Relation |
|---|---|
| F17D codes C, R, Ra, U | Unchanged. The profile never changes a code. Access is decided first. |
| F17 stock and restock | The profile's refresh interval replaces the weekly restock note for that profile only. Where a game does not use this file, F17 is unchanged. |
| F18 price | Unchanged. A profile adds no price factor. |
| F18C market state, price factors, limits | Unchanged and authoritative where used. **Availability, F18C states, prices, access and stock stay distinct; no scarcity effect is applied twice.** A game that uses both declares which one expresses each shortage. |
| F20 days of supply | Exact food and water stock stays in days of supply; a stage-tracked pool is a game choice for an uncounted supply (1.5). |
| F24 world simulation | Cited causes only (2.6). |

### GM availability record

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

### Worked examples

Numbers in the examples are fixtures chosen to exercise the procedures. They are not defaults, and no example is canon.

**Example 1, modern: vehicle fuel (S = 1, Q = 10 litres).** Fuel is a pool at D10 (stage 4); the interval is a day of driving and the driver is the vehicle operated. A car carrying four people and a car carrying one each give 1 unit a day: 1 check. Day 1 roll 7: no change. Day 2 roll 2: the pool drops to D8. The group buys 20 litres: D8 rises to D10 and then to D12 (stage 5), nothing left over. Buying 30 litres instead: D10, D12, and the 10 litres left over become separate exact stock.

**Example 2, survival: shared food (S = 4, Q = 10 rations).** Three people at the standard requirement, pool at D8 (stage 3). Day 1: units 3, carried tally 3, checks ⌊3÷4⌋ = 0, tally kept 3. Day 2: tally 6, 1 check (roll 5: no change), tally 2. Day 3: tally 5, 1 check (roll 1: the pool drops to D6), tally 1. Foraging yields 15 rations: remainder 15, D6 rises to D8 (remainder 5), which stays on the record.

**Example 3, fantasy: spell components (exact plus reserve).** A caster holds three exact rare crystals, reduced one per use, and a pouch of common powder tracked as a pool at D10 with the casting as driver (S = 3). A casting that uses a crystal is charged to the exact count only. Each casting that uses the powder adds one unit; the third casting in the carried tally triggers one check. If the crystals reach zero, the die cannot supply any.

**Example 4, availability (settlement override).** A region's profile is category 3 (D8), column 5 (percentages from the [Reference Tables](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Resource%20Availability%20Reference%20Tables.md): food 55%, water 60%, medicine 35%). A frontier settlement's circumstances materially differ, so it gets its own profile: D20 = 7, category 2 (D6); D6 = 4, column 4 (food 30%, water 45%, medicine 20%, fuel 15%, tools 30%, construction materials 25%, ammunition 20%, clothing 55%). Its normal food stock is 40 units; 30% available stock is 12 units. The interval is the seven-day fallback. The group returns on day 4 of the same trip: the column is kept. After 12 days away, at the next preparation the interval has elapsed: the GM rolls only D6 and records the new column; had a bridge been destroyed, the GM would record that cause and move the category one step.

**Example 5, stock continuity.** A seller has a normal stock of 80 units; at the old column (50%) its level is 40 and it holds 40. The group buys 15: 25 held. At refresh the new column is 25%: level 20. The seller keeps the 25 it holds (nothing is removed) and receives no restock until its stock is below 20. At a later refresh to 75% the level is 60: it may restock toward 60, never above it, with the deliveries explained in the fiction.

### Verification reference

Depletion longevity, boundaries and the executed checks are in the [RDA Evidence](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Validation/Release%20Acceptance/RDA%20Evidence/README.md). At threshold 1–2 with independent checks and no replenishment: stage probabilities 1/6, 1/5, 1/4, 1/3, 1/2 and expected checks 6, 5, 4, 3, 2 (20 from D12). This arithmetic validates the threshold; it is not a balance finding.

---

## 2. Resource Availability Reference Tables

- Record ID: RDA-T (decision CF-049; part of [Resource Depletion and Availability](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md#part-2-hierarchical-resource-availability))
- Approval classification: the owner approved providing one complete, configurable, genre-neutral reference set (2026-12-23). **Every number below is a provisional working default that requires calibration and playtesting.** The values are not balanced, not playtested and not canon. They contain no setting-specific inventory.

### How to use

1. Select the category (D20 or assignment) and roll that category's die to select a column.
2. Read down the column: each figure is the **percentage of normal stock** available in that resource category. A seller's available stock level is its normal stock × the percentage, rounded once to a whole sale unit (exact halves upward, Resolution rounding convention CF-045).
3. A game may replace any value, rename, add or remove resource categories, or use the blank tables at the end. Resource categories not sold by a merchant are ignored.

### Construction of the working defaults (so a game can replace them consistently)

- Category 2 (D6) is the research's illustrative severe-shortage table, adopted verbatim for the eight categories it lists.
- Every other table is generated from the first and last figure of each resource's row: the figures between are straight-line steps from the first to the last column, rounded to the nearest 5 (exact halves upward). The first and last figures are:

| Resource category | Cat 1 | Cat 2 | Cat 3 | Cat 4 | Cat 5 |
|---|---|---|---|---|---|
| Food | 0–20 | 10–50 | 30–70 | 55–90 | 80–100 |
| Water | 5–30 | 20–60 | 40–75 | 65–95 | 85–100 |
| Medicine | 0–10 | 5–30 | 15–50 | 35–75 | 65–100 |
| Fuel and power | 0–10 | 5–25 | 15–45 | 35–70 | 65–100 |
| Clothing and textiles | 5–30 | 30–70 | 50–85 | 70–95 | 85–100 |
| Tools | 0–15 | 15–40 | 30–60 | 50–80 | 75–100 |
| Construction materials | 0–15 | 10–35 | 25–55 | 45–75 | 70–100 |
| Ammunition | 0–10 | 5–30 | 15–45 | 35–70 | 65–100 |

- Every figure is between 0 and 100. Within a table, columns never decrease. Between tables, both endpoints never decrease from one category to the next, so a more favourable category is never worse at either end.
- No column is meant to be a normal market (100 percent) except at the favourable end of category 5.

### Category 1 (most severe), D4: 4 columns

| Resource category | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Food | 0% | 5% | 15% | 20% |
| Water | 5% | 15% | 20% | 30% |
| Medicine | 0% | 5% | 5% | 10% |
| Fuel and power | 0% | 5% | 5% | 10% |
| Clothing and textiles | 5% | 15% | 20% | 30% |
| Tools | 0% | 5% | 10% | 15% |
| Construction materials | 0% | 5% | 10% | 15% |
| Ammunition | 0% | 5% | 5% | 10% |

### Category 2, D6: 6 columns

| Resource category | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Food | 10% | 20% | 25% | 30% | 40% | 50% |
| Water | 20% | 30% | 40% | 45% | 50% | 60% |
| Medicine | 5% | 10% | 15% | 20% | 25% | 30% |
| Fuel and power | 5% | 10% | 10% | 15% | 20% | 25% |
| Clothing and textiles | 30% | 40% | 50% | 55% | 60% | 70% |
| Tools | 15% | 20% | 25% | 30% | 35% | 40% |
| Construction materials | 10% | 15% | 20% | 25% | 30% | 35% |
| Ammunition | 5% | 10% | 15% | 20% | 25% | 30% |

### Category 3, D8: 8 columns

| Resource category | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Food | 30% | 35% | 40% | 45% | 55% | 60% | 65% | 70% |
| Water | 40% | 45% | 50% | 55% | 60% | 65% | 70% | 75% |
| Medicine | 15% | 20% | 25% | 30% | 35% | 40% | 45% | 50% |
| Fuel and power | 15% | 20% | 25% | 30% | 30% | 35% | 40% | 45% |
| Clothing and textiles | 50% | 55% | 60% | 65% | 70% | 75% | 80% | 85% |
| Tools | 30% | 35% | 40% | 45% | 45% | 50% | 55% | 60% |
| Construction materials | 25% | 30% | 35% | 40% | 40% | 45% | 50% | 55% |
| Ammunition | 15% | 20% | 25% | 30% | 30% | 35% | 40% | 45% |

### Category 4, D10: 10 columns

| Resource category | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Food | 55% | 60% | 65% | 65% | 70% | 75% | 80% | 80% | 85% | 90% |
| Water | 65% | 70% | 70% | 75% | 80% | 80% | 85% | 90% | 90% | 95% |
| Medicine | 35% | 40% | 45% | 50% | 55% | 55% | 60% | 65% | 70% | 75% |
| Fuel and power | 35% | 40% | 45% | 45% | 50% | 55% | 60% | 60% | 65% | 70% |
| Clothing and textiles | 70% | 75% | 75% | 80% | 80% | 85% | 85% | 90% | 90% | 95% |
| Tools | 50% | 55% | 55% | 60% | 65% | 65% | 70% | 75% | 75% | 80% |
| Construction materials | 45% | 50% | 50% | 55% | 60% | 60% | 65% | 70% | 70% | 75% |
| Ammunition | 35% | 40% | 45% | 45% | 50% | 55% | 60% | 60% | 65% | 70% |

### Category 5 (most favourable), D12: 12 columns

| Resource category | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Food | 80% | 80% | 85% | 85% | 85% | 90% | 90% | 95% | 95% | 95% | 100% | 100% |
| Water | 85% | 85% | 90% | 90% | 90% | 90% | 95% | 95% | 95% | 95% | 100% | 100% |
| Medicine | 65% | 70% | 70% | 75% | 80% | 80% | 85% | 85% | 90% | 95% | 95% | 100% |
| Fuel and power | 65% | 70% | 70% | 75% | 80% | 80% | 85% | 85% | 90% | 95% | 95% | 100% |
| Clothing and textiles | 85% | 85% | 90% | 90% | 90% | 90% | 95% | 95% | 95% | 95% | 100% | 100% |
| Tools | 75% | 75% | 80% | 80% | 85% | 85% | 90% | 90% | 95% | 95% | 100% | 100% |
| Construction materials | 70% | 75% | 75% | 80% | 80% | 85% | 85% | 90% | 90% | 95% | 95% | 100% |
| Ammunition | 65% | 70% | 70% | 75% | 80% | 80% | 85% | 85% | 90% | 95% | 95% | 100% |

### Blank reusable templates

Copy one table per category; write the game's resource categories in the first column. The record form is in [GM availability record](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md#gm-availability-record).

**Category 1 (most severe), D4**

| Resource category | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
|  |   |   |   |   |

**Category 2, D6**

| Resource category | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
|  |   |   |   |   |   |   |

**Category 3, D8**

| Resource category | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
|  |   |   |   |   |   |   |   |   |

**Category 4, D10**

| Resource category | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
|  |   |   |   |   |   |   |   |   |   |   |

**Category 5 (most favourable), D12**

| Resource category | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  |   |   |   |   |   |   |   |   |   |   |   |   |

---

## 3. Universal Progress Tracking

- Record ID: UPT (decisions CF-051 and CF-052)
- Owner / authority: owner-approved design in [Comparative SRD Research, section 018](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Research/External%20References/Comparative%20SRD%20Research.md#018--owner-approved-universal-progress-tracking-2026-12-23); implementation authorized by the owner on 2026-12-23 15:03Z; the four integration decisions (OQ-25 to OQ-28) were resolved by the owner on 2026-12-23 21:33Z and are recorded under CF-052.
- Approval classification: the design and its integration with the existing rules are **owner-approved** (section 018; CF-052). This module is the **single authoritative extended-task framework** and consolidates R02's extended-task provisions (see [Consolidation of R02](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#consolidation-of-r02-cf-052)). Sizes, increments and work intervals are working values that have not been playtested; playtesting and calibration obligations are preserved.
- Related records: [Resolution](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Resolution.md) (D100 degrees, R02 assistance and extended tasks, consequences), [Time and Actions](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Time%20and%20Actions.md) (F11, F11A Help), [Crafting](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Crafting.md), [Construction](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Construction.md), [Investigation](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Investigation.md), [Advancement and Training](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Advancement%20and%20Training.md), [Factions and Followers](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Factions%20and%20Followers.md) (progress clocks), [Psychology](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Psychology.md) (pressure), [World Simulation](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/World%20Simulation.md) (F24).

### 1. Purpose and applicability

A **progress tracker** records accumulated progress toward a task that cannot reasonably be resolved by one check and whose progress is **not already recorded** by an authoritative measure. It is genre-neutral and paper-first: a pencil and a line on a record suffice. D100 remains the primary resolution mechanic; this module adds no die, pool, currency or resolution engine.

- **Ordinary tasks use no tracker.** Routine and impossible actions need no roll; a single uncertain act is one check; where an existing resolution procedure is sufficient, it is used.
- **Use a tracker** only for an extended task: sustained work where progress accumulates over several work intervals (examples: constructing, crafting, repairing, researching, investigating, medical recovery, performing a ritual, infiltrating, developing a settlement, negotiating, containing an emergency), and only where the owning subsystem's rules allow it.
- **One framework.** This is the only extended-task procedure in the Foundation; no other tracker is kept for the same work.
- **Do not duplicate an authoritative record.** Where a subsystem already tracks completed labor hours, training hours, project stages or another measurable progress, that record stays authoritative and no second tracker is kept for the same work (section 9).
- No tracker is mandatory, no danger tracker is compulsory, no software, grid or hex is needed.

### 2. Tracker sizes and records

| Scope | Size (progress required) |
|---|---|
| Minor extended task | 4 |
| Moderate extended task | 6 |
| Substantial extended task | 8 |
| Major extended task | 12 |

- The GM sets the size **before work begins**, with the task's completion conditions and work interval (section 4).
- A **particularly large project** consists of several **stages**, each a standardized tracker of one of these sizes representing a distinct necessary body of work (for example a major project of three stages: 8, 6, 6). Only the current stage is tracked; a completed stage tracker is removed.
- **Two interchangeable representations.** *Numerical*: written as progress over size, such as 5/8. *Segmented*: a row of boxes of that size with the first five marked. They mean the same thing. **Keep one; never maintain both** for the same tracker.
- **Four independent things.** *Scope* is how much work (the size). *Difficulty* is how hard each check is (the existing difficulty ladder). *Work interval* is the time one attempt takes. *Accumulated progress* is what has been achieved. Easy work can be lengthy (a large size, easy checks); hard work can be brief (a small size, hard checks).
- **One tracker per task.** Several workers on one task share one tracker (section 5). No individual progress trackers are kept.

### 3. Advancing progress

| Result of the interval | Progress |
|---|---|
| Failure | 0 |
| Ordinary success | +1 |
| Exceptional success | +2 |
| Assured routine work (no roll) | +1 per completed work interval |

**Outcome terminology (owner decision OQ-26, CF-052).** All existing D100 outcome thresholds and other outcome effects are preserved; this module adds no threshold. A **standard or strong** success is an **ordinary success** (+1 abstract progress). An **exceptional or critical** success is an **exceptional success** (+2). A failure or a critical failure advances no progress. Other effects of a degree (the fictional benefits of a strong, exceptional or critical result, and the consequences and complication of a critical failure) apply as the existing resolution rules say.

- **One check per work interval** is made by the person the method of section 5 makes responsible. The check is made at the difficulty and with the modifiers of the existing ladder. No extra roll is made for the same work interval.
- **Assured routine work.** If the worker is qualified, has the equipment and materials and faces no meaningful uncertainty (the Foundation's existing definition of routine), the completed interval adds +1 with no roll. Any separate check the owning subsystem requires for quality or consequence is still made as that subsystem says.
- **Failure does not erase accumulated progress; a critical failure removes none automatically (OQ-27, CF-052).** A failure has the consequence the existing resolution rules and the circumstances justify (lost time, wasted materials, detection, instability, actual damage), declared in advance where the risk could be perceived. A critical failure keeps its existing declared consequence and complication (R01). Accumulated progress is removed **only** where the consequence would cause that loss in the fiction (for example a collapse that destroys the work done). No progress is lost by default.
- **Retries and pushes.** R02 retries and the optional push apply to the interval's check as written in [Resolution](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Resolution.md). A push never provides a free work interval and never advances progress beyond the one result of the interval.
- **Requirements are not bypassed.** Competency, tool, material, resource and time requirements of the task still apply, and each interval consumes them as the owning rules say. **Exceptional success advances abstract task progress only.** It does not satisfy mandatory training hours, required physical labor, resource expenditure or an established assessment requirement.

### 4. Declared before work begins

The GM establishes, before work starts: the goal and **completion conditions**; the **size**; the **deadline** and consequences where the task has one; the **work interval** (an actual span of in-game time, chosen for the task and not imposed on unrelated activities); the lead competency and prerequisites; the difficulty; and any **danger trigger** (section 7). The work interval is **not subdivided** later to generate extra progress. It changes only if circumstances materially change, and the change is recorded.

### 5. Cooperation

Two distinct methods. Choose one for each participant for each work interval.

**Assisted work.** One **qualified lead** performs the task. Others help under the existing assistance mechanics ([Resolution](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Resolution.md) R02: up to two eligible helpers, +5 each, total +10; F11A Help). **One check** is made. The result gives the interval's progress to the one tracker. Helpers make no check and add no progress of their own. Typical: a task where one person must do the delicate work while others support (disarming an explosive, repairing a small engine, surgery).

**Parallel work.** Several **qualified participants** each perform a **divisible portion** of the task during the same work interval. Each participant makes **their own check** (or earns assured routine progress) and the progress from each is added to the **one shared tracker** when their interval is completed. Typical: constructing a building, searching a large building, harvesting a field.
- The GM declares the task's **divisibility** and its **parallel capacity**: the number of participants the task can usefully take at once, set by the portions available, the workspace, the equipment, the materials and the qualified personnel. Participants beyond the capacity cannot contribute through parallel work.
- Each parallel participant must satisfy the task's competency, tool and material requirements.
- A **hired work crew** contributes as parallel workers under these same limits, or through the labor-hour record where one governs the work. Employing the crew does not use an employer's F23A command limit ([Helpers and work crews](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Factions%20and%20Followers.md#2a-helpers-and-work-crews-u18-08), U18-08).

**Exclusivity.** A participant contributes **by only one method in a work interval**: as the lead, as a helper, or as a parallel worker. A helper to a lead does not also contribute progress in parallel in that interval. No contribution is counted twice, and **no extra cooperation bonus or separate teamwork mechanic** exists beyond R02 assistance.

### 6. Interruptions, retention and completion

**Retention.** Accumulated progress is **kept by default**: during voluntary breaks, between sessions, and while a project is suspended. Real-world session boundaries change nothing.
**Suspension.** Work is **suspended** while required materials, equipment or qualified personnel are unavailable. A suspended project needs **no additional bookkeeping** unless active deterioration warrants it.
**Loss.** Progress is removed only for a causal reason: environmental damage or deliberate destruction removes the **affected** progress (the GM states how much of the work was affected); an interruption of a time-sensitive process applies the established consequences of that process.
**Elapsed time and resources** keep their existing records; progress adds no second clock or ledger.

**Completion.** The task is complete when accumulated progress **reaches its size**. There is **no additional completion check**. This prohibits only redundant checks introduced by this module: mandatory assessments, inspections and qualification requirements of the owning subsystem stay. **Excess progress does not automatically transfer** to another task or stage; nothing is carried over. A completed tracker is removed from active tracking.

**Milestones** are optional. Declare one only where it yields a meaningful result (a usable partial product, an access gained, an interim effect). No milestone is mandatory and none is tracked unless declared.

### 7. Independent danger tracking

An optional **danger tracker** of the same sizes (4, 6, 8, 12) represents a genuine **escalating threat** attached to the work (a failing structure, a rising alarm, a spreading hazard).
- Use one only when such a threat exists. **No danger tracker is compulsory.**
- The GM declares before work: the threat, its size, **what advances it** (established events, elapsed time or consequences of actions), and its **predetermined consequence** on completion.
- It **does not advance whenever a progress check fails**, unless the circumstances declared as its trigger apply.
- **Reuse existing threat mechanics.** Where an existing pressure, hazard, alert or deterioration mechanic already represents the threat (for example psychological pressure, an F15A alert marker, F22C deterioration, an F24 scheduled event), use that mechanic and do not add a duplicate danger tracker.
- When the danger tracker completes, its predetermined consequence occurs.
- **Simultaneous completion.** If progress and danger both complete in the same work interval, **both established outcomes apply** unless one logically prevents the other; the GM judges that from the fiction (for example completing the repair may prevent the failure that the filled danger would cause). No fixed order and no separate resolution is added.

### 8. Minimal bookkeeping

No tracker for ordinary tasks; no compulsory danger tracker; no duplicate numerical and segmented records; no duplicate time or resource records; no separate progression currency; no check for assured routine work; no mandatory milestones; no tracking of suspended projects without deterioration; no universal work interval. **Record only:** the task, size, current progress (one representation), work interval, who may contribute in parallel (if used), the danger tracker and its trigger and consequence (if used), and the prerequisite or suspension reason.

Tracker line: task | size | progress (5/8 or boxes) | interval | method (assisted or parallel, capacity) | danger (size, n, trigger, consequence) | notes.

### 9. Integration with existing subsystems

| Subsystem | Treatment |
|---|---|
| Crafting and Construction (labor hours, elapsed time, stages, one D100 per stage) | Their hours, stages and checks remain authoritative. Use no tracker for work whose progress those records already measure. A tracker may represent work with no such record (a repair with no hour figure, for example). Exceptional success does not shorten required labor hours. |
| Advancement and Training (credited hours, assessment) | Training hours and assessments remain authoritative; no tracker replaces them and no exceptional success credits hours. |
| Investigation and research (F15A and F15B grades, alert marker) | Grades 1 to 4 use tracker sizes 4, 6, 8 and 12 (OQ-28, CF-052); difficulty modifiers, work intervals, essential clue access and the alert procedure are unchanged. Specialized investigation procedures keep their approved values and are not standard tracker sizes: the complex-objective targets (2, 3, 3, 5 for grades 1 to 4) and the defender trace targets (3 at grades 1 and 2, 6 at grades 3 and 4). The three-step alert marker is an existing threat mechanic and is preserved. |
| Factions and Followers (progress clocks of 4, 6, 8 and 12 steps) | The faction project clocks already use these sizes. One tracker per project. It may advance by evidenced milestones, by this module's checks and routine intervals, or both, and each accomplishment is credited once ([Faction projects](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Factions%20and%20Followers.md#faction-projects-u18-07), U18-07). The cap at target, real prerequisites, costs, labor, time and standing tiers are unchanged. A danger tracker may represent a declared threat to the project. |
| Injuries, disease, medical recovery | Existing recovery rules own recovery time; a tracker is used only where an extended treatment has no such record. |
| Rituals, exploration, negotiation, settlement development | A tracker may be used under the owning rule; the owning rule's prerequisites and costs still apply. |
| Time and Actions (F11, F11A) | Work intervals are F11 time; assistance is F11A Help and R02. |
| Resolution | Outcomes use the existing degrees and consequences; no threshold is added. |
| Pressure, hazards, deterioration, alerts | Reused as danger instead of a duplicate tracker (section 7). |

### Consolidation of R02 (CF-052)

The owner resolved the integration decisions on 2026-12-23: this module is the **single authoritative extended-task framework** (OQ-25). It replaces the R02 extended-task provisions (default targets 3, 6 and 10; progress +1 to +4; the default critical-failure loss of progress; and the statement that parallel contributors use assistance), which are archived intact in [Resolution R02 Extended-Task Progress](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Archive/Superseded%20Material/Resolution%20R02%20Extended-Task%20Progress.md). **Preserved in [Resolution](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Rules%20and%20Mechanics/Resolution.md), and not superseded:** assistance (up to two eligible helpers, +5 each, +10 total), retries, the optional push and the pushing clarification of 2026-12-15, and combined skills; they are superseded only where the cooperation provisions of section 5 apply to extended tasks. Retained R02 extended-task provisions are carried into sections 3, 4 and 6: declared goal, prerequisites, lead skill, interval, size, deadline and consequences; actual time and resources per interval; completion at the size with no overflow; retention on stop and resume; no extra roll in a work interval; routine progress without a roll.

The change in expected task length (smaller increments than the old +1 to +4 for strong, exceptional and critical results, and different sizes) is a **playtesting and calibration consideration**; no corrective modifier has been introduced. The comparison is in the [UPT Evidence](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Validation/Release%20Acceptance/UPT%20Evidence/README.md).

### 10. Worked examples

Fixtures only; no example is canon or a default.

**Example 1, modern: rewiring a building (moderate, size 6, parallel).** The GM sets size 6, a work interval of half a day, and a parallel capacity of 3 (three separable circuits, tools for three). Three qualified electricians each make a check per interval. Interval 1: results ordinary, failure, ordinary: +1 +0 +1 = 2 (2/6). A fourth qualified helper cannot contribute: capacity is 3. Interval 2: one exceptional (+2), two ordinary (+1 each): 4 more (6/6). The task completes with no further check. Had interval 2 produced 5, the extra 1 would be discarded, not carried to another job.

**Example 2, survival: building a shelter (substantial, size 8, assisted lead, danger 4).** Weather is closing in. The GM declares a work interval of half a day, a danger tracker of 4 that advances one box for each full day the shelter stays unroofed (elapsed time is the declared trigger), and the consequence "soaked and chilled" on completion. The lead makes one check per interval, with two helpers (+10) on a −10 task. Intervals 1 to 3: ordinary (+1), failure (0), exceptional (+2): 3/8. One full day has passed: danger 1/4. A voluntary night's rest keeps 3/8 (progress is retained); the rest is elapsed time, so the danger follows its declared trigger and nothing else. A storm that tears off the roof removes the roofing progress (the GM states that 2 of the 3 progress were roofing): 1/8.

**Example 3, fantasy: a ritual (major, size 12 in stages 8 and 4).** A warding ritual of two stages. Stage 1 (size 8): the officiant makes one check per interval; assured routine work applies to a practiced preliminary chant (+1, no roll) while the exacting phases are rolled. The component supply is exhausted at 5/8: work is suspended; progress is kept, with no bookkeeping, until components are brought. Stage 1 completes at exactly 8/8; stage 2 (size 4) starts empty. An exceptional success on stage 1 does not satisfy the ritual's required hours of attendance, which are recorded and still owed.

**Example 4, investigation (grade 3 research, size 8).** A researcher reconstructs a damaged archive's record (Difficult, −20, the F15 grade 3 size 8, a work interval of an evening). Standard +1, failure 0, strong +1, exceptional +2: 4/8. The archive is closed for a week for reasons outside the work: the progress is retained and nothing is tracked while it is suspended. The independent route to the same essential fact stays open (essential clue access is unchanged). The hidden alert marker of a rival is not a progress tracker and is not advanced by the failure.

**Example 5, simultaneous completion (repair against failure).** A reactor-style repair of size 8 and a danger tracker of 6 (overheating), both completing in the same interval. The repair completing prevents the failure the filled danger would cause (the fiction supports it), so only the repair outcome applies. If the repair instead finishes a task that cannot undo the damage already done (the filled danger is a flood already begun), both apply.

### Verification reference

The executed checks and the open decision numbers are in the [UPT Evidence](https://github.com/Stormchyld2/Cindrix-ttrpg-foundation/blob/a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c/Validation/Release%20Acceptance/UPT%20Evidence/README.md). They are the implementing agent's desk verification, not independent verification or playtesting.

---

## 4. Owner approval crosswalk for later handoff

This index is for checking scope and traceability, not another copy of the operative rules. All detailed provisions are in chapters 1–3. The subsequent implementation decisions supersede preliminary open questions in older research notes.

| Decision ID | Approved subject | Where preserved |
|---|---|---|
| OQ-13 | Meaning of availability percentages | Chapter 1 §2.2 |
| OQ-14 | D20 banding and configuration | Chapter 1 §2.3 |
| OQ-15 | Regional profile and settlement override | Chapter 1 §2.4 |
| OQ-16 | Depletion threshold | Chapter 1 §1.2 |
| OQ-17 | Resource-specific check intervals | Chapter 1 §1.2 |
| OQ-18 | Fixed replenishment and retained supplies | Chapter 1 §1.3 |
| OQ-19 | Shared-resource consumption scaling | Chapter 1 §1.4 |
| OQ-20 | Time-based refresh and fallback | Chapter 1 §2.5 |
| OQ-21 | Separate availability, stock, access, price and market states | Chapter 1 §2.7 |
| OQ-22 | Causally justified severity transitions | Chapter 1 §2.6 |
| OQ-23 | Populated 40-column reference set | Chapter 2 |
| OQ-24 | Populated and blank templates | Chapter 2 |
| CF-050 | Three approved housekeeping details | Chapter 1 §§1.3–1.4; chapter 2 table construction |
| OQ-25 | One authoritative extended-task framework; R02 consolidation | Chapter 3, Consolidation of R02 |
| OQ-26 | D100 outcome mapping | Chapter 3 §3 |
| OQ-27 | No automatic critical-failure progress loss; preserve consequences | Chapter 3 §3 |
| OQ-28 | Standardized investigation grades | Chapter 3 §9 |
| CF-053–054 | Reconciled wording, exceptions and preserved specialized targets | Chapter 3 §9 and Consolidation of R02 |

## 5. Deferred research discussion queue — NOT APPROVED mechanics

Only discuss these when Jay chooses the next topic. They are candidates for baseline comparison, not findings that the Foundation is deficient; none creates an implementation assignment or a reason to interrupt work in another chat.

| Priority | Research topic | Question to explore |
|---|---|---|
| Next | R39 — Character and module complexity | Could simple descriptive play-complexity guidance help players and GMs choose options without introducing another numerical ranking, replacing training complexity or making classes mandatory? |
| After that | R43–49 — NPC and encounter design | Can existing NPC records, opponent roles, groups, morale, retreat, surrender, complications and threat assessment be made more useful without introducing obligatory encounter budgets or new stat inflation? |
| Later | R51 — Standardized ability specification | Would a common record for activation, requirements, duration, effects, boundaries, costs, interaction and termination reduce rules ambiguity? Compare existing templates first. |
| Later | R71–72 — Environmental hazards | Do existing procedures adequately distinguish warning, exposure, trigger, consequence, mitigation and recovery, including one-shot and ongoing hazards? |
| Phase 4 parking lot | Gamemaster Reference Toolkit | Already deferred as a production aid, not a new mechanical system: create printable references and screen inserts from finalized authoritative rules. |

Other comparative observations remain in the source research record; this document deliberately does not promote them to Approved.

## 6. Continuing this document

For each new design decision:
1. Record a stable entry ID, date, topic and source inspiration; compare the relevant authoritative baseline before assuming a gap.
2. Discuss the actual design question, alternatives and consequences with Jay. Prefer using existing mechanics and minimizing bookkeeping. Record what is explicitly approved, including exact numbers, exceptions, dependencies, procedures and limitations; preserve unresolved decisions separately.
3. Add full approved wording here. Mark its status: **Approved — awaiting scheduled implementation**, **Implemented — self-verified**, **Independently verified (scope stated)**, or **Human playtested (evidence stated)**. Numerical calibration has its own status.
4. No repository edits or commits from this discussion merely to record an approval. Keep the working document updated separately. Once Jay wants a batch implemented, prepare one bounded Claude task with model recommendation, source references and acceptance criteria.
5. On completion, read back the authoritative changes, record the implementation commit and evidence, and update the decision's status. Do not put already implemented material back into the implementation queue. Never label a suggestion Approved.

### New decision entry (blank reusable form)

- **Decision ID / date:**
- **Research topic and source:**
- **Existing baseline and genuine gap:**
- **Owner-approved mechanical text:**
- **Approved parameters, exceptions and dependencies:**
- **Open questions / provisional values:**
- **Paper bookkeeping impact:**
- **Implementation state and authorization:**
- **Commit / self-verification / independent verification / playtesting evidence:**

## 7. Future implementation gate

When Jay explicitly schedules a research-derived batch, use **Claude Sonnet 5.5 by default** (Opus 5.6 only if substantive complexity warrants it). Select only entries marked Approved — awaiting scheduled implementation. Reconcile against the then-current authoritative Foundation and AGENTS.md, preserve existing approved rules, archive superseded material with traceability where necessary, and stop individual provisions needing new design decisions without inventing values. Verify every authorized provision in executable paper play, update only applicable development records and verify committed readback. Report self-verification separately from independent verification and human playtesting.

At this checkpoint there is **no newly confirmed pending implementation assignment from the two approved research packages**. U18's separate development track is outside this document's scope; its integration references in chapter 3 are retained because they are part of the current authoritative UPT text. U19 and other development packages are not authorized by this record.

**End of revision 1.** Future approvals are appended here rather than interleaved with another active development session.


## Revision 2 — R39 and Foundation integration architecture (24 December 2026)

**Decision ID:** RD-003 (local research decision identifier; not a new authoritative mechanic ID). **Owner:** Jay. **Status:** Approved — awaiting scheduled implementation. Owner approved complexity classifications and evaluation perspectives, then explicitly approved the README, Integration Guide and Mechanical Index architecture. Documentation only; no authorization to implement these deliverables or alter authoritative mechanics now. This entry supersedes revision 1's no-pending-research-assignment status and its instruction to keep approval documentation outside GitHub: the owner subsequently authorized this dedicated research file on main as the isolated record for full approvals. No other repository files are to be edited during this discussion workflow.

### A. Character and module complexity (R39)

Mechanical depth need not mean operational complexity. Classify mechanics and modules by operational and cognitive workload, not character power, competency level, or task difficulty. Low complexity means straightforward resolution, minimal tracking and few conditional rules. Moderate complexity means multiple options, limited resource management and situational modifiers. High complexity means interacting abilities, specialized resources, conditional effects and sustained management. Assess three perspectives separately: player (calculations, resources, abilities and decisions); gamemaster (preparation, adjudication, tracking and NPC management); module integration (dependencies, exceptions and interactions with other mechanics). A highly competent swordsman may have low operational complexity while a novice ritual practitioner may have high complexity. A reduction in player workload is not necessarily an improvement if it disproportionately increases GM workload.

These classifications are development and module-selection guidance, not new gameplay statistics or player/GM tracking obligations. Each game selects appropriate modules for its setting and intended experience. Optional modules must not burden players who do not use them. Complexity must provide meaningful gameplay benefit. Advanced mechanics build upon established procedures rather than separate resolution engines. Record information once and reuse it. Favor simple procedures for frequent actions; rare consequential activities may justify greater detail. Every module must remain practical for paper play; minimal bookkeeping remains a Foundation-wide objective. Avoid automatically creating simplified and advanced versions of every rule, which would multiply maintenance and playtesting. Illustrative module selections discussed (not new game-specific approvals): Blackbox Core selective resource depletion, situational survival, optional settlement management; Dead Zone extensive resource depletion, survival and settlement management; Avendria configurable depletion and survival, optional settlement management and included spellcasting/rituals; Blackbox excludes spellcasting and rituals; universal progress tracking available across games.

### B. Foundation orientation and integration documentation

Establish three coordinated deliverables, reconciled with existing authoritative documentation before implementation. The root README.md is the entry point for developers, including the owner, AI collaborators and future developers. Explain Foundation purpose and architecture, mandatory core mechanics versus optional modules, module selection and configuration, locating mechanics, identifying dependencies, extending existing mechanics without duplication, developing genuinely game-specific mechanics, maintaining compatibility, handling Foundation version updates, and approval/documentation/verification requirements. Link to the detailed Foundation Integration Guide.md and Mechanical Index.md. Reconcile the existing README rather than create competing instructions. The Integration Guide provides detailed game-development and integration procedures. The Mechanical Index is a dedicated directory linked from the README, not an exhaustive rulebook embedded in the README. Reconcile existing registers and indexes before creating or changing files; preserve compatible approved material and avoid competing sources of truth. Exact placement of the two new documents must follow existing repository organization and governance.

### C. Master Mechanical Index

Every authoritative mechanic receives an index entry. Required fields: existing unique mechanical ID; authoritative name; category/domain; purpose; core or optional classification; player complexity (low/moderate/high); GM complexity (low/moderate/high); integration complexity (low/moderate/high); dependencies (mechanics required for operation); integration points (existing procedures other mechanics should use); configuration (values a game is permitted to customize); source link to authoritative documentation; development and verification status. The index references rules rather than reproducing them. Complexity ratings belong in this index, not a separate complexity register. Do not invent IDs, dependencies, configuration permissions, or verification status. Identify unresolved baseline questions for owner review. The index is a required development reference for every game built upon Cindrix, not an optional reference.

### D. Mechanical reuse hierarchy

Before developing a game-specific mechanic, identify the gameplay requirement and consult the Mechanical Index to identify existing mechanics and dependencies. Evaluate the following approaches in order and stop at the first that adequately satisfies the requirement:

1. Reuse an existing mechanic unchanged wherever possible.
2. Configure permitted values, profiles and module selections.
3. Extend existing functionality through established integration points.
4. Propose a Foundation enhancement when the missing capability has universal applicability; obtain owner approval before changing the Foundation.
5. Develop a genuinely new game-specific mechanic only when preceding approaches cannot satisfy the requirement.

This hierarchy does not authorize a game to silently modify universal rules or require a Foundation enhancement to be implemented without approval. Game-specific extensions identify their dependencies. For illustration, an Avendria enchantment mechanic would use existing skills/competencies for qualifications, inventory/resource management for materials, D100 resolution for attempts, universal progress tracking for extended work where appropriate, cooperation for multiple participants, applicable supernatural resource modules for magical expenditure, independent danger tracking for instability where warranted, and equipment/item properties for finished enchanted items. Avendria supplies its own enchantment types, magical materials, lore, effects and balancing values. This is an illustrative integration example, not approval of new enchantment rules or confirmation that every named supporting module is implemented.

### E. Governance and implementation acceptance

Games identify their Foundation version and game-specific extensions identify their Foundation dependencies. Game-specific changes must not silently alter universal mechanics. Foundation enhancements require owner approval. Every new Foundation mechanic receives an index entry; modified mechanics require corresponding index updates. Identify duplicate mechanics during development review. Keep the index synchronized with authoritative documentation. Preserve the Foundation as the universal master and maintain traceability of inherited material. Before scheduled implementation, inspect current README, registers, indexes and authoritative mechanics; identify overlaps, existing equivalent provisions and gaps. Implement only the approved documentation architecture, reconcile rather than duplicate, and verify index coverage, unique identifiers, source links, dependencies, permitted configuration, complexity classifications, statuses, version guidance and reuse workflow. No new gameplay rules, thresholds, mandatory software or unrelated development. Baseline inventory and individual complexity ratings have not been verified or assigned in this discussion. Record implementation and verification evidence separately; no claim of completed implementation or human playtesting.

**Next discussion:** R43–R49, proportionate NPC and encounter design. R51 standardized ability specifications and R71–R72 environmental hazards remain queued. Earlier implemented resource and progress packages are not reopened by this entry.


---

## RD-004 — NPC and Encounter Design (R43–R49)

**Owner decision date:** 2026-12-24. **Status:** Owner-approved design direction; awaiting scheduled reconciliation and implementation. Approval of this entry does not authorize changes to authoritative mechanics in this discussion. Existing approved procedures remain operative until reconciled. Examples are illustrative, not setting canon or calibrated rules.

### Original approved discussions — full source record

The following seven discussions preserve the original conversational wording, tables, examples, recommendations and qualifications, together with Jay's approval replies. The visual cards and progress displays are represented in Markdown; their visible text and values are retained. The original design wording controls over the earlier consolidated record below. This is an approval record, not an authoritative mechanical implementation.

#### R43 — Original discussion

Let's return to **R43–R49 — NPC and Encounter Design**, Jay.

I want to approach these as a coordinated design package rather than seven disconnected mechanics. They all influence how much preparation and bookkeeping the GM must handle.

| ID | Research topic | Design objective |
|---|---|---|
| R43 | Proportionate NPC records | Only track information relevant to play. |
| R44 | Role-based adversaries | Define behavior and function rather than just statistics. |
| R45 | Grouped adversaries | Simplify managing multiple NPCs. |
| R46 | Morale and surrender | Allow believable responses to danger. |
| R47 | Retreat and nonlethal defeat | Make death one possible outcome, not the default. |
| R48 | Encounter complications | Create dynamic encounters beyond combat. |
| R49 | Threat assessment | Help GMs evaluate danger without rigid level-based balancing. |

## R43 — Proportionate NPC records

The Foundation already contains NPC quick-build procedures, archetypes, minor NPCs and group conflict mechanics under GM-05 and F12C. We should build upon those rather than introduce a competing NPC system.

My recommendation is to standardize three levels of NPC documentation.

**Minor NPC**
Low bookkeeping
Name or description, immediate purpose, relevant capabilities and any necessary condition information. No full character sheet.

*Examples: shopkeeper, guard, witness, traveler.*

**Supporting NPC**
Moderate bookkeeping
Identity, motivations, relevant attributes, skills, competencies, equipment, applicable derived statistics, relationships and persistent conditions.

*Examples: recurring merchant, hired companion, investigator, local faction representative.*

**Major NPC**
Detailed documentation
Full character record where justified, including advancement, resources, relationships, capabilities, motivations and persistent mechanical state.

*Examples: principal antagonist, permanent companion, faction leader, major campaign character.*

### Important distinctions

NPC documentation complexity should not determine NPC power.

An ancient dragon could have a relatively compact mechanical record despite being extraordinarily dangerous. Conversely, an ordinary merchant might require a detailed record because of their continuing importance to a campaign.

NPCs should also be expandable during play. If a minor NPC becomes important, the GM can develop their record into a supporting or major NPC without discarding established characteristics, relationships, injuries or previous outcomes.

The underlying resolution mechanics remain the same. We are changing how much information needs to be prepared and recorded, not creating three different mechanical engines.

### Decisions for discussion

| Question | My recommendation |
|---|---|
| Should NPC records have three documentation tiers? | Yes. |
| Should all NPCs require seven fully allocated attributes? | No, only where mechanically necessary. |
| Should every NPC have an occupation and competency record? | No, record relevant capabilities only. |
| Should NPCs be expandable during a campaign? | Yes, preserving established information. |
| Should major NPCs always require a complete character sheet? | No, only when their mechanical involvement justifies it. |
| Should documentation tier determine combat strength? | Absolutely not. |

This would establish a consistent approach across fantasy, modern, science fiction and survival games without increasing the GM's workload unnecessarily.

One qualification: these are proposed design principles. Before implementation, we will reconcile them against the existing F12C and GM-05 provisions to avoid duplication or inadvertently replacing approved mechanics.

What do you think of these three documentation tiers?

**Owner approval (verbatim):** yes

---

#### R44 — Original discussion

R43 is approved. We'll retain the three NPC documentation tiers — Minor, Supporting and Major — with documentation depth determined by mechanical and narrative relevance, not power.

## R44 — Role-based adversaries

I want to distinguish an adversary's **capabilities, behavior and purpose** from their statistics.

Rather than building another classification system that requires additional calculations, we could use descriptive encounter roles to help GMs prepare and operate adversaries.

| Role | Primary behavior |
|---|---|
| Assault | Directly engages opponents and applies pressure. |
| Defender | Protects individuals, locations or assets. |
| Skirmisher | Exploits mobility, openings and vulnerable opponents. |
| Ranged | Engages opponents from a distance. |
| Controller | Restricts movement, access or available actions. |
| Support | Assists, protects, heals or supplies allies. |
| Commander | Coordinates others and directs collective actions. |
| Infiltrator | Uses concealment, deception or surprise. |
| Specialist | Employs distinctive technical, supernatural or environmental capabilities. |

These roles would remain genre-neutral.

A fantasy wizard, modern electronic warfare specialist and science-fiction drone operator could all fulfill the Controller role through entirely different capabilities.

### Recommended governing principles

- Roles provide behavioral guidance, not automatic statistical bonuses.
- An NPC may fulfill multiple roles or change roles during an encounter.
- Roles do not grant abilities the NPC does not possess.
- Roles are optional preparation aids, not mandatory character classifications.
- Roles remain independent of NPC documentation tier, competency and threat level.
- All actions use existing Foundation mechanics.

The GM could simply write **Defender / Commander** on an NPC record and immediately have a useful reference for how that character operates.

I would avoid introducing role-specific action economies, modifiers or mandatory ability packages. Those would add complexity without sufficient benefit.

**My recommendation:** standardize these nine descriptive roles as an optional GM preparation aid, subject to reconciliation with existing NPC procedures.

Do you agree with that approach?

**Owner approval (verbatim):** i do like this approuch

---

#### R45 — Original discussion

Good. I consider R44 agreed in principle, including the nine descriptive roles and their independence from NPC power, documentation tier and mechanical bonuses.

## R45 — Grouped adversaries

This is particularly important for paper tabletop play. A GM should be able to manage an encounter involving twenty adversaries without maintaining twenty individual character sheets.

The Foundation already has group conflict provisions under F12C. Rather than replacing them, I want to establish consistent principles for when and how NPCs are grouped.

### Three approaches to NPC management

| Approach | Application | Bookkeeping |
|---|---|---|
| Individual | NPCs acting independently or requiring individual resolution. | Individual records |
| Coordinated group | NPCs working together toward a common objective while retaining individual identities. | Shared group record with individual exceptions |
| Collective | Interchangeable minor NPCs operating as a single functional unit. | One collective record |

A coordinated group might be a military patrol, an adventuring party or a team of investigators. A collective might be a swarm of insects, a mob of undead or a crowd of hostile civilians.

### Group record

I would recommend the following standardized information, recorded only where applicable:

- Group identity and current member count.
- Relevant capabilities and encounter roles.
- Shared objective and behavioral guidance.
- Relative position and engagement.
- Applicable shared resources and conditions.
- Leadership and morale.
- Individual exceptions that materially affect play.

The GM should not have to maintain both individual and collective records for interchangeable NPCs.

### Group formation and separation

Groups should be dynamic rather than permanent.

For example, a patrol of eight guards might begin an encounter as one coordinated group. Three guards move to protect an entrance while five pursue the players. The GM can divide the patrol into two groups without generating eight character sheets.

If one guard becomes individually important, that guard can be separated and given an appropriate NPC record.

Existing injuries, resource expenditure and conditions must carry forward when groups divide or recombine. Grouping must never become a mechanism for resetting mechanical state.

### Theater of the Mind

Group positioning should use the Foundation's existing abstract positioning and engagement procedures. No additional grid, formation diagram or miniature placement should be required.

### Recommended design decisions

| Question | Recommendation |
|---|---|
| Should grouping be mandatory? | No. |
| Can groups divide and recombine? | Yes. |
| Can an individual be extracted from a group? | Yes. |
| Should group size automatically grant bonuses? | No. Use existing assistance and group conflict rules. |
| Should groups have separate morale mechanics? | No. Use a common morale framework. |
| Should grouping erase individual injuries or conditions? | No. |
| Should collective resolution reduce dice rolling? | Yes, where mechanically appropriate. |

The key principle is **group NPCs to reduce administrative workload, not to arbitrarily increase or decrease their effectiveness.**

Before implementation, we will reconcile these decisions against F12C, existing assistance rules and the approved follower and faction procedures. I don't want to accidentally introduce a second group conflict system.

Do you agree with this approach?

**Owner approval (verbatim):** i like this approuch

---

#### R46 — Original discussion

R45 is approved in principle. Individual, coordinated group and collective management will provide scalable NPC administration without introducing a competing resolution system.

## R46 — Morale and surrender

One thing I dislike about many tabletop RPGs is the assumption that every adversary will fight until death. It makes encounters predictable and undermines believable worldbuilding.

Morale should represent an NPC's willingness to continue pursuing an objective under adverse circumstances, rather than simply their courage.

### Morale triggers

Instead of requiring morale checks every combat round, I recommend event-driven checks.

| Trigger | Example |
|---|---|
| Significant casualties | A group loses a substantial portion of its members. |
| Leadership loss | A commander is killed, incapacitated or captured. |
| Overwhelming opposition | An unexpected and substantially greater threat appears. |
| Resource exhaustion | Ammunition, magical reserves or essential equipment are depleted. |
| Objective failure | The asset the group was protecting is destroyed. |
| Isolation | Reinforcements or escape routes become unavailable. |
| Psychological pressure | Intimidation, supernatural terror or environmental danger. |
| Changing circumstances | Continuing the encounter no longer serves the NPC's interests. |

These are potential triggers, not automatic requirements to roll. If the appropriate response is obvious from the circumstances, the GM can resolve it narratively.

### Morale outcomes

I recommend five descriptive responses.

| Response | Behavior |
|---|---|
| Resolute | Continues pursuing the objective. |
| Hesitant | Becomes cautious, seeks cover or reassesses the situation. |
| Disengaging | Attempts an organized withdrawal or defensive repositioning. |
| Breaking | Abandons the objective and prioritizes immediate survival. |
| Yielding | Surrenders, negotiates or otherwise ceases hostile action. |

These should describe behavior rather than become five additional conditions that require tracking or automatic numerical penalties.

An NPC that withdraws is not necessarily frightened. A competent commander might withdraw because continuing the engagement is strategically pointless.

### Resolution

My recommendation is to use the existing D100 resolution and psychological pressure mechanics, rather than introduce a dedicated morale attribute or resource pool.

The GM considers relevant factors such as leadership, discipline, motivation, loyalty, perceived danger and available alternatives. Existing applicable modifiers and capabilities govern the check.

For groups, use one collective morale check when the circumstances affect the group as a whole. Individual checks are reserved for meaningful exceptions.

### Special considerations

Not every adversary responds to morale in the same way.

- Animals may retreat when injured or threatened.
- Trained soldiers may conduct organized withdrawals.
- Fanatics may continue despite overwhelming danger.
- Constructs may follow programming or command priorities.
- Undead may be driven by supernatural compulsions.
- Intelligent adversaries may negotiate when their objectives can no longer be achieved through force.

Game-specific modules can define these behavioral differences without creating entirely separate morale systems.

### Recommended decisions

| Question | Recommendation |
|---|---|
| Mandatory morale checks every round? | No. |
| Dedicated morale statistic? | No. |
| Existing D100 resolution? | Yes. |
| Group-level morale checks? | Yes. |
| GM narrative resolution when obvious? | Yes. |
| Persistent morale tracker? | No, unless an applicable optional subsystem specifically requires one. |
| Game-specific behavioral exceptions? | Yes. |
| Automatic penalties from descriptive morale responses? | No. Existing conditions govern penalties. |

This gives us believable adversary behavior with minimal bookkeeping.

We would reconcile the approved design with F12C, F14 and R05 before implementation, preserving existing psychological pressure and group conflict mechanics.

Do you agree with this direction?

**Owner approval (verbatim):** i do like that direction

---

#### R47 — Original discussion

R46 is approved in principle. Morale will be event-driven, use existing resolution mechanics and avoid dedicated statistics or unnecessary trackers.

## R47 — Retreat and nonlethal defeat

This naturally follows from morale. I want the Foundation to distinguish **winning an encounter from killing an opponent.**

Combat is often a means of achieving an objective rather than the objective itself. The rules should accommodate that distinction for both player characters and NPCs.

### Encounter outcomes

| Outcome | Description |
|---|---|
| Objective achieved | A participant accomplishes their purpose without necessarily defeating the opposition. |
| Withdrawal | A participant voluntarily leaves the encounter. |
| Forced retreat | A participant is compelled to abandon their position or objective. |
| Surrender | A participant voluntarily submits to opposing demands. |
| Incapacitation | A participant becomes physically or mentally unable to continue. |
| Capture | A participant is restrained or placed under another party's control. |
| Dispersal | A collective loses its cohesion and ceases functioning as a group. |
| Death | A participant dies under existing injury and mortality rules. |

These are descriptive outcomes, not additional mechanical conditions.

### Retreat and disengagement

Retreat should be a viable tactical decision without guaranteeing a safe escape.

I recommend distinguishing three circumstances:

| Circumstance | Resolution |
|---|---|
| Unopposed withdrawal | No roll required when departure is reasonably possible. |
| Contested withdrawal | Existing movement, engagement and opposed resolution mechanics apply. |
| Extended pursuit | Existing pursuit procedures or Universal Progress Tracking where appropriate. |

A withdrawal should not automatically trigger an additional attack simply because someone chooses to leave. Existing engagement and reaction rules determine whether opponents can interfere.

### Nonlethal intent

Players and NPCs should be able to declare an intention to incapacitate, restrain or capture rather than kill.

However, intent alone should not guarantee a nonlethal outcome.

The chosen method, equipment, capabilities, target characteristics and existing injury rules determine the actual consequences. This preserves the distinction between a controlled restraint, a blunt-force attack and an inherently lethal method.

I would avoid introducing a separate nonlethal damage pool. We should use existing Health, Stamina, conditions and applicable restraint or incapacitation procedures.

### Surrender and capture

Surrender does not automatically mean capture. The opposing party may accept surrender, negotiate terms, demand disarmament, permit departure or attempt restraint.

Likewise, capture does not erase existing injuries, equipment, relationships or mechanical state.

These distinctions create opportunities for interrogation, prisoner exchanges, negotiated settlements, rescue scenarios and recurring adversaries without requiring additional subsystems.

### Encounter completion

An encounter ends when meaningful opposition to the immediate objective has ceased, not necessarily when every opponent has been eliminated.

This applies equally to combat, pursuit, infiltration, social confrontation and other contested activities.

### Recommended decisions

| Question | Recommendation |
|---|---|
| Should retreat be a legitimate encounter outcome? | Yes. |
| Should uncontested withdrawal require a roll? | No. |
| Should escape always be guaranteed? | No. |
| Should nonlethal intent be supported? | Yes. |
| Should nonlethal intent guarantee survival? | No. |
| Separate nonlethal damage pool? | No. |
| Should players and NPCs follow the same underlying principles? | Yes. |
| Should encounter completion require eliminating every adversary? | No. |
| Should existing mechanical state persist after defeat? | Yes. |

This would also benefit campaign continuity. Adversaries can survive, learn, reorganize, change allegiance or return under different circumstances.

As with the previous decisions, we will reconcile this with existing combat, injury, pursuit and psychological pressure rules before implementation.

**The governing principle: defeat is the loss of the ability or willingness to contest an objective. Death is only one possible form of defeat.**

Do you agree?

**Owner approval (verbatim):** i agree

---

#### R48 — Original discussion

R47 is approved. Retreat, surrender, capture and other nonlethal outcomes will be recognized without introducing a separate damage or defeat system.

## R48 — Encounter complications

I want to make encounters more dynamic without making them more complicated to administer.

An encounter should be capable of evolving because of its environment, participants, objectives and consequences. It should not simply be a repetitive exchange of attacks until one side wins.

This applies to combat, exploration, investigation, negotiations and survival encounters.

### Standard complication categories

| Category | Examples |
|---|---|
| Environmental | Fire spreads, weather deteriorates, visibility decreases. |
| Structural | A bridge becomes unstable, a building collapses, an escape route becomes obstructed. |
| Opposition | Reinforcements arrive, adversaries change tactics, another faction intervenes. |
| Resource | Equipment fails, supplies run low, power is interrupted. |
| Time | A departure approaches, an opportunity closes, a deadline expires. |
| Protection | Civilians become endangered, an ally requires assistance, an important asset is threatened. |
| Information | New evidence emerges, an assumption proves incorrect, an unexpected identity is revealed. |
| Social | Allegiances shift, negotiations deteriorate, a third party intervenes. |
| Objective | The original objective changes, becomes inaccessible or conflicts with another priority. |

These are GM preparation categories, not new mechanical subsystems.

### Three complication triggers

I recommend standardizing how complications enter play.

| Trigger | Application |
|---|---|
| Established event | A predetermined event occurs when its established circumstances are met. |
| Consequence | A participant's action or resolution outcome produces a logically related complication. |
| Developing threat | An ongoing danger reaches a meaningful threshold or completes a progress tracker. |

Complications should have a plausible cause. They should not be introduced arbitrarily because the GM believes the players are succeeding too easily.

### Integration with Universal Progress Tracking

This is where our previously approved progress framework becomes particularly useful.

**Illustrative encounter: Evacuating a damaged facility**
Not a new mechanical rule or canonical scenario

Primary objective — Evacuate occupants 3/6

■ ■ ■ □ □ □

Developing danger — Structural failure 2/4

■ ■ □ □

Completing the evacuation tracker achieves the primary objective. Completing the danger tracker triggers the established structural failure consequence.

The GM uses our existing standardized trackers rather than introducing a new encounter complication mechanic.

Not every complication needs a tracker. A sudden equipment failure or an unexpected arrival can be resolved immediately.

### GM encounter preparation

For a prepared encounter, I recommend a compact, optional record:

- Primary objective and opposing objectives.
- Participants and relevant encounter roles.
- Environmental and situational conditions.
- Potential complications and their triggers.
- Secondary objectives, if applicable.
- Possible resolutions and consequences.

Simple encounters may need only a few lines. Complex encounters may justify more extensive preparation.

### Player agency

Complications should create meaningful decisions, not merely impose additional penalties.

For example, a spreading fire could force players to choose between pursuing an adversary, rescuing civilians or protecting important evidence. They may also find a creative solution that achieves several objectives.

The GM should not predetermine which solution must succeed.

### Recommended decisions

| Question | Recommendation |
|---|---|
| Standardized complication categories? | Yes. |
| Mandatory complication in every encounter? | No. |
| Dedicated complication dice or resource pool? | No. |
| Existing progress trackers where justified? | Yes. |
| Complications tied to plausible causes? | Yes. |
| Secondary and competing objectives? | Yes, where relevant. |
| Arbitrary escalation to counter player success? | No. |
| Optional encounter preparation record? | Yes. |
| Mandatory additional encounter bookkeeping? | No. |

The encounter preparation record can eventually be incorporated into our planned Gamemaster Reference Toolkit during Phase 4. We do not need to develop the printable aid now.

**The governing principle: encounters should evolve through meaningful circumstances and consequences, not artificial escalation.**

Do you agree with this approach?

**Owner approval (verbatim):** i like that approuch

---

#### R49 — Original discussion

R48 is approved. Encounter complications will be optional, causally grounded and integrated with existing mechanics and Universal Progress Tracking.

## R49 — Threat assessment

This is the final component of our NPC and encounter design package.

I want to give GMs a reliable way to assess encounter difficulty without introducing a traditional Challenge Rating system or assuming every encounter must be balanced against the player characters.

A universal, skill-based Foundation needs to accommodate wildly different threats across different genres.

### Threat assessment dimensions

Rather than assigning an adversary a single power rating, I recommend evaluating six dimensions.

| Dimension | Assessment |
|---|---|
| Offensive capability | Ability to inflict harm or otherwise defeat opposition. |
| Resilience | Ability to withstand damage, pressure and adverse conditions. |
| Mobility | Ability to pursue, escape, reposition or control distance. |
| Action capacity | Ability to act, coordinate and respond relative to the opposition. |
| Special capabilities | Unusual abilities, equipment, powers or environmental advantages. |
| Counterplay | Availability and accessibility of effective responses to the threat. |

These dimensions help the GM understand *why* something is dangerous rather than simply assigning it a numerical value.

### Contextual threat levels

I recommend five descriptive threat levels relative to the participants and circumstances.

**Minimal**
Little meaningful danger under current circumstances.

**Manageable**
Meaningful opposition that participants are reasonably equipped to overcome.

**Significant**
Substantial risk requiring sound decisions and appropriate capabilities.

**Severe**
Serious potential for defeat, major losses or lasting consequences.

**Overwhelming**
Direct confrontation is unlikely to succeed without a substantial change in circumstances.

These are advisory classifications, not mechanical modifiers.

### Threat is contextual

Consider the same adversary under different circumstances:

| Circumstances | Illustrative assessment |
|---|---|
| Armed guard against an experienced, equipped group | Manageable |
| Armed guard against an injured, unarmed individual | Severe |
| Armed guard supported by a coordinated patrol | Significant or severe |
| Armed guard unaware of the characters, who have an alternative route | Potentially minimal |

The adversary's statistics have not necessarily changed. The circumstances have.

This distinction is especially important for Blackbox Protocol, where equipment, ammunition, injuries, positioning and environmental conditions can substantially influence the danger of an encounter.

It is equally applicable to Avendria's Legacy, where knowledge of supernatural weaknesses, magical protections and environmental opportunities may determine whether a powerful creature is survivable.

### Assess the entire encounter

The GM should consider more than the individual adversaries.

Relevant factors include participant readiness, numerical superiority, equipment, terrain, visibility, surprise, time pressure, escape routes, secondary objectives and the consequences of failure.

An otherwise manageable opponent may become a severe threat when encountered during a dangerous river crossing or while the characters are protecting injured companions.

### Threat communication

Players should have reasonable opportunities to recognize danger through observation, knowledge, investigation, experience and established environmental clues.

This does not require revealing exact statistics or announcing the GM's threat classification.

Uncertainty remains legitimate, but overwhelming threats should generally have discoverable warning signs where circumstances permit.

### Encounter balance philosophy

I recommend that we explicitly reject mandatory encounter balancing.

The Foundation should support encounters that are:

- Easily overcome.
- Challenging but manageable.
- Dangerous and costly.
- Better resolved through negotiation, avoidance or preparation.
- Effectively impossible through direct confrontation under current circumstances.

The GM's responsibility is to present coherent circumstances and meaningful choices, not guarantee that every opponent can be defeated.

### Recommended decisions

| Question | Recommendation |
|---|---|
| Universal numerical Challenge Rating? | No. |
| Standardized assessment dimensions? | Yes. |
| Five descriptive threat levels? | Yes. |
| Threat relative to participants and circumstances? | Yes. |
| Automatic modifiers based on threat classification? | No. |
| Mandatory encounter balancing? | No. |
| Reasonable opportunities to recognize danger? | Yes. |
| Game-specific threat assessment guidance? | Yes. |
| Mandatory calculations or threat worksheets? | No. |

A compact threat assessment reference could also become part of the Phase 4 Gamemaster Reference Toolkit.

**The governing principle: assess danger, communicate it appropriately and preserve meaningful choices rather than artificially balancing the world around the characters.**

If you approve this, we will have completed the design discussion for R43–R49. I recommend documenting all seven decisions together, in full, in our Approved Research Decisions file before moving on to R51.

No authoritative mechanical changes have been made during this discussion.

**Owner approval (verbatim):** i agree

---

### Historical consolidation — retained for traceability only

The following earlier consolidated wording is retained intact as historical research documentation. It is not a substitute for the complete original approved discussions above. Its separate integration and acceptance notes remain implementation guidance, not additional mechanical approvals.

### R43 — Proportionate NPC records

Standardize three documentation tiers, independent of power, competence and threat. Minor NPCs use a name or description, immediate purpose, relevant capabilities and necessary condition information; no full sheet is required (shopkeeper, guard, witness, traveler). Supporting NPCs record identity, motivations, relevant attributes, skills, competencies, equipment, applicable derived statistics, relationships and persistent conditions (recurring merchant, hired companion, investigator, faction representative). Major NPCs use detailed records, including advancement, resources, relationships, capabilities, motivations and persistent state where justified (principal antagonist, permanent companion, faction leader). A full character sheet is required only where mechanical involvement justifies it. Do not require seven fully allocated attributes, occupation or complete competency records for every NPC; retain information necessary for applicable resolution. A powerful dragon can have a compact record while an ordinary recurring merchant may need detailed documentation. NPCs can expand from minor to supporting or major during play, preserving established characteristics, relationships, injuries and outcomes. All tiers use the same underlying resolution engine. Reconcile GM-05, F12C and existing NPC quick-build and archetype procedures; do not replace approved mechanics or create a competing NPC engine.

### R44 — Role-based adversaries

Use optional descriptive encounter roles for preparation and behavior, not mandatory classifications, statistical bonuses, ability packages or separate action economies.

| Role | Primary behavior |
|---|---|
| Assault | Directly engages opponents and applies pressure. |
| Defender | Protects individuals, locations or assets. |
| Skirmisher | Exploits mobility, openings and vulnerable opponents. |
| Ranged | Engages opponents from a distance. |
| Controller | Restricts movement, access or available actions. |
| Support | Assists, protects, heals or supplies allies. |
| Commander | Coordinates others and directs collective actions. |
| Infiltrator | Uses concealment, deception or surprise. |
| Specialist | Employs distinctive technical, supernatural or environmental capabilities. |

Roles are genre-neutral, may overlap and may change during encounters. They do not grant capabilities an NPC lacks and are independent of documentation tier, competency and threat. A wizard, electronic warfare specialist or drone operator could each fulfill Controller through different capabilities. A short label such as Defender / Commander is sufficient. Resolve all actions using existing mechanics.

### R45 — Grouped adversaries

Provide three optional management approaches: individual (independent action or individual resolution, individual records); coordinated group (common objective, retained identities, shared record with individual exceptions, e.g. patrol or investigator team); collective (interchangeable minor NPCs operating as a functional unit, one collective record, e.g. swarm, undead mob or hostile crowd). Record only applicable group identity/member count, relevant capabilities and roles, shared objective and behavioral guidance, relative position and engagement, shared resources and conditions, leadership and morale, and materially relevant individual exceptions. Do not require duplicate individual and collective records for interchangeable NPCs.

Groups can divide, recombine or release individuals into proportionate NPC records. For example eight guards may split into three protecting an entrance and five pursuing characters without generating eight sheets. Preserve injuries, expenditures and conditions across transitions; grouping never resets mechanical state. Use existing abstract positioning and engagement, with no required grid, miniature placement or formation diagram. Group size does not automatically grant bonuses; use existing assistance and group conflict rules. Collective resolution reduces dice rolling where appropriate. Use common morale principles, not separate group morale mechanics. Grouping reduces administration rather than arbitrarily changing effectiveness. Reconcile F12C, assistance, followers and faction procedures before implementation.

### R46 — Morale and surrender

Morale is willingness to continue pursuing an objective under adverse circumstances, not merely courage. Use event-driven checks, not mandatory checks every round. Potential triggers: significant casualties; leadership loss through death, incapacitation or capture; unexpected overwhelming opposition; exhaustion of ammunition, magical reserves or essential equipment; objective failure; isolation or loss of reinforcement/escape routes; intimidation, supernatural terror or environmental pressure; changing circumstances making continued engagement contrary to interests. Triggers are not automatic rolls; resolve narratively when the appropriate response is obvious.

| Descriptive response | Behavior |
|---|---|
| Resolute | Continues pursuing the objective. |
| Hesitant | Becomes cautious, seeks cover or reassesses. |
| Disengaging | Attempts organized withdrawal or defensive repositioning. |
| Breaking | Abandons the objective and prioritizes immediate survival. |
| Yielding | Surrenders, negotiates or otherwise ceases hostility. |

Responses describe behavior, not new tracked conditions or automatic penalties. Withdrawal can be a rational strategic choice rather than fear. Use existing D100 resolution and psychological pressure procedures, considering applicable leadership, discipline, motivation, loyalty, perceived danger and alternatives through existing capabilities and modifiers. No dedicated morale attribute or resource pool. One collective check for group-wide circumstances; individual checks only for meaningful exceptions. No persistent tracker unless an applicable optional subsystem specifically requires one. Existing conditions govern penalties. Game-specific behavioral exceptions may distinguish animals, trained soldiers, fanatics, programmed constructs, compelled undead and negotiating intelligent adversaries without creating separate morale systems. Reconcile F12C, F14 and R05.

### R47 — Retreat and nonlethal defeat

Defeat is loss of ability or willingness to contest an objective; death is only one possible form. Recognize descriptive encounter outcomes, not new mechanical conditions: objective achieved (purpose accomplished without necessarily defeating opposition); withdrawal (voluntary departure); forced retreat (compelled abandonment of position/objective); surrender (voluntary submission); incapacitation (physical or mental inability to continue); capture (restraint or opposing control); dispersal (collective loses cohesion and ceases functioning as a group); death (existing injury and mortality rules).

Unopposed withdrawal needs no roll when reasonably possible. Contested withdrawal uses existing movement, engagement and opposed resolution. Extended pursuit uses existing pursuit procedures or Universal Progress Tracking where appropriate. Escape is not guaranteed; withdrawal does not automatically grant an extra attack, and existing engagement and reaction rules determine interference. Players and NPCs may declare nonlethal intent to incapacitate, restrain or capture, but intent does not guarantee survival. Method, equipment, capabilities, target characteristics and injury rules determine consequences. No separate nonlethal damage pool; use existing Health, Stamina, conditions and applicable restraint/incapacitation procedures. Surrender does not automatically mean capture: opposing parties may accept, negotiate, demand disarmament, permit departure or attempt restraint. Capture and defeat preserve injuries, equipment, relationships and mechanical state. An encounter ends when meaningful opposition to its immediate objective ceases, not necessarily when all adversaries are eliminated. Apply to combat, pursuit, infiltration, social confrontation and other contested activities, for PCs and NPCs alike. Surviving adversaries may learn, reorganize, change allegiance or return. Reconcile combat, injury, pursuit and psychological pressure rules.

### R48 — Encounter complications

Encounters evolve through meaningful circumstances and consequences, not artificial escalation. Apply to combat, exploration, investigation, negotiation and survival. Optional preparation categories:

| Category | Illustrative complications |
|---|---|
| Environmental | Spreading fire, deteriorating weather, reduced visibility. |
| Structural | Unstable bridge, collapse, obstructed escape route. |
| Opposition | Reinforcements, changed tactics, faction intervention. |
| Resource | Equipment failure, dwindling supplies, power interruption. |
| Time | Departure, closing opportunity, deadline. |
| Protection | Endangered civilians, ally requiring assistance, threatened asset. |
| Information | New evidence, disproved assumption, unexpected identity. |
| Social | Shifting allegiance, deteriorating negotiation, third-party intervention. |
| Objective | Changed or inaccessible objective, competing priority. |

Three trigger types: established event when established circumstances are met; consequence logically related to participant action or resolution outcome; developing threat reaching a meaningful threshold or completing a progress tracker. Complications require plausible causes, not arbitrary escalation to counter player success. No mandatory complication, dedicated dice or resource pool. Use existing Universal Progress Tracking where justified, with immediate resolution for sudden events that do not require trackers. Illustrative damaged-facility evacuation: objective tracker 3/6, structural failure danger tracker 2/4; completing each triggers its established result. This is not a new rule or canonical scenario. Competing objectives may force meaningful choices, e.g. pursuing an adversary, rescuing civilians or protecting evidence during a fire; allow creative solutions and do not predetermine which must succeed.

Optional compact encounter preparation record: primary and opposing objectives, participants and roles, environmental/situational conditions, potential complications and triggers, applicable secondary objectives, possible resolutions and consequences. Simple encounters may need only a few lines; detail scales with relevance. No mandatory extra bookkeeping. Defer printable encounter preparation aid to Phase 4 Gamemaster Reference Toolkit.

### R49 — Threat assessment

Use contextual descriptive assessment, not a universal numerical Challenge Rating or mandatory encounter balancing. Six dimensions: offensive capability (harm or defeat opposition); resilience (withstand damage, pressure and adverse conditions); mobility (pursuit, escape, repositioning, distance control); action capacity (act, coordinate and respond relative to opposition); special capabilities (unusual abilities, equipment, powers or environmental advantages); counterplay (availability and accessibility of effective responses).

| Threat level | Relative assessment |
|---|---|
| Minimal | Little meaningful danger under current circumstances. |
| Manageable | Meaningful opposition participants are reasonably equipped to overcome. |
| Significant | Substantial risk requiring sound decisions and appropriate capabilities. |
| Severe | Serious potential for defeat, major losses or lasting consequences. |
| Overwhelming | Direct confrontation unlikely to succeed without substantial change in circumstances. |

These are advisory classifications, not modifiers. Assess relative to participants and circumstances, including readiness, numbers, equipment, terrain, visibility, surprise, time pressure, escape routes, secondary objectives and failure consequences. The same guard may be manageable for an equipped experienced group, severe for an injured unarmed individual, significant or severe with patrol support, or minimal if unaware and an alternative route exists. These examples are illustrative, not calibrated ratings. Assess the whole encounter, not only adversary statistics. Equipment, ammunition, injuries and positioning can influence Blackbox threats; knowledge of supernatural weaknesses, protections and environmental opportunities can influence Avendria threats. Allow game-specific guidance.

Provide reasonable opportunities to recognize danger through observation, knowledge, investigation, experience and environmental clues; no requirement to disclose exact statistics or GM classifications. Uncertainty is legitimate; overwhelming threats generally have discoverable warnings where circumstances permit. Support easy, challenging, dangerous, costly and effectively impossible direct confrontations, including encounters better resolved by negotiation, avoidance or preparation. GM presents coherent circumstances and meaningful choices, not guaranteed victory. No mandatory calculations or threat worksheets. Defer compact threat reference to Phase 4 Gamemaster Reference Toolkit.

### Integration and acceptance boundaries

All seven approved directions are a coordinated package. Reconcile authoritative GM-05, F12C, F14, R05, combat, injury, pursuit, assistance, follower, faction, positioning and progress procedures before scheduled implementation; identify existing equivalents and genuine gaps, preserve approved rules, avoid duplicate mechanics, and return unresolved mechanical conflicts or numerical decisions to the owner. Maintain the Mechanical Index and applicable integration documentation when implementation is authorized. Paper-first, genre-neutral, Theater of the Mind, D100/D20 primacy and minimal bookkeeping remain binding. No new numerical thresholds, mandatory trackers, software, grid or independent resolution engines are approved here. No authoritative implementation, independent mechanical verification or human playtesting is claimed. Phase 4 toolkit additions remain deferred.

**Next discussion:** R51 standardized ability specifications, followed by R71–R72 environmental hazards.

---

## RD-005 — Standardized Ability Specification (R51)

**Owner decision date:** 2026-12-24. **Status:** Approved — awaiting scheduled implementation. Documentation and design standard only; no authorization to create new abilities or change authoritative mechanics. Full original discussion follows. The two visual cards are represented as Markdown, retaining their visible wording.

## R51 — Standardized Ability Specification

Jay, this is another opportunity to improve the Foundation without adding unnecessary gameplay complexity.

I've reviewed the existing Individual Rule template, Skill or Competency template, and Template Inventory. We already have general standards for documenting mechanics, but a dedicated template for spells and abilities remains outstanding under Phase 4.

I think we should establish the design standard now, so that when we develop magic, psychic abilities, talents and other specialized mechanics, they all follow the same structure.

### 1. Universal ability architecture

An ability should be completely understandable and mechanically executable without the GM having to guess how it works.

The same documentation standard should accommodate:

| Ability category | Illustrative example |
|---|---|
| Combat maneuver | Defensive interception |
| Talent or perk | Specialized resource conservation |
| Occupational ability | Emergency equipment repair |
| Magical spell | Protective barrier |
| Psychic ability | Telepathic communication |
| Species ability | Natural resistance |
| Technological ability | Electronic countermeasures |
| Equipment ability | Activated protective device |
| Supernatural ability | Transformation |
| Ritual | Consecration |

These categories are illustrative. They do not establish new mechanics or abilities.

The Foundation defines **how abilities are specified**, while individual games and applicable Foundation modules define what those abilities actually do.

### 2. Standardized ability record

I recommend the following universal documentation fields.

| Field | Purpose |
|---|---|
| Ability ID | Stable, unique reference |
| Name | Name of the ability |
| Category | Type of ability |
| Description | What the ability represents |
| Prerequisites | Required skills, competencies, training, traits or other qualifications |
| Acquisition | How the ability is obtained or learned |
| Activation | How and when the ability is initiated |
| Trigger | Circumstances that permit activation |
| Action cost | Required actions under existing time and action rules |
| Resource cost | Applicable resources consumed or committed |
| Target | Who or what can be affected |
| Range | Applicable distance or positioning restrictions |
| Area of effect | Extent of the effect, if applicable |
| Resolution | Required checks and applicable modifiers |
| Effect | What happens when the ability is used |
| Outcome variations | Applicable success, failure and other resolution outcomes |
| Duration | How long the effect remains active |
| Maintenance | Requirements for sustaining the effect |
| Termination | Circumstances that end the effect |
| Recovery | Requirements before the ability can be used again |
| Restrictions | Limitations, immunities and exceptions |
| Interactions | How the ability interacts with other mechanics and abilities |
| Scaling | How applicable advancement or proficiency changes its capabilities |
| Dependencies | References to existing authoritative mechanics |
| Examples | Illustrations where clarification is beneficial |

Not every ability requires every field. Inapplicable fields can be omitted from player-facing documentation and identified as inapplicable in development records.

### 3. Distinguishing ability activation

I suggest standardizing five descriptive activation classifications.

| Classification | Description |
|---|---|
| Passive | Functions continuously while its applicable requirements are satisfied. |
| Active | Deliberately initiated by the character. |
| Reactive | Initiated in response to a qualifying event. |
| Triggered | Occurs automatically when specified conditions are satisfied. |
| Sustained | Requires continued maintenance after activation. |

An ability may combine classifications. For example, an actively initiated protective spell may also be sustained.

These classifications do not grant additional actions, establish a new action economy or independently determine resource costs.

### 4. Full development records versus table reference

This is where I want to reinforce our minimal-bookkeeping principle.

We should distinguish between two presentations of the **same authoritative ability**, not create two versions of the mechanic.

**Development record**

Complete specification

- Prerequisites
- Acquisition
- Activation and triggers
- Costs and resolution
- Effects and outcomes
- Duration and termination
- Restrictions and interactions
- Dependencies
- Balancing considerations

**Table reference**

Information needed during play

- Ability name
- Activation
- Cost
- Target and range
- Resolution
- Effect
- Duration
- Applicable restrictions

The complete development record remains authoritative. A character sheet, ability card or GM reference sheet presents the information needed during play without requiring players to carry the entire development specification.

Any qualification necessary to resolve the ability correctly must remain accessible.

### 5. Ability interaction and stacking

This is potentially one of the most valuable parts of the standard.

Every ability should identify applicable interaction boundaries:

- Can multiple instances of the same effect coexist?
- Can different abilities producing similar effects coexist?
- Does reactivation refresh, replace or extend an existing effect?
- Can the ability be interrupted?
- Does incapacitation terminate it?
- Can it be dispelled, disabled or otherwise counteracted?
- Can it affect the same target repeatedly?
- Does it interact with existing conditions or resource restrictions?

We should use existing Foundation interaction rules wherever applicable. Where they do not resolve an interaction, the ability's designer must specify it.

I would **not** introduce a blanket stacking rule at this point. Different mechanics may require different treatment, and imposing one universal answer prematurely could create balancing problems.

### 6. Integration with existing mechanics

Abilities should reuse our established Foundation systems.

| Ability requirement | Existing system to utilize |
|---|---|
| Character qualification | Skills and competencies |
| Success or failure | D100 resolution |
| Activation time | Time and Actions |
| Extended activation | Universal Progress Tracking |
| Developing instability or danger | Independent danger tracking |
| Resource expenditure | Applicable resource management |
| Injuries and conditions | Injuries and Recovery |
| Psychological effects | Psychology |
| Target positioning | Existing abstract positioning |
| Ability development | Advancement and Training |

Game-specific modules provide the actual effects, numerical values and additional procedures where necessary.

The ability specification standard must not create competing versions of these systems.

### 7. Recommended decisions

| Question | My recommendation |
|---|---|
| One universal ability specification standard? | Yes. |
| Applicable across all genres? | Yes. |
| Mandatory fields for irrelevant information? | No. |
| Standardized activation classifications? | Yes. |
| Separate ability resolution system? | No. |
| Complete authoritative development records? | Yes. |
| Compact table-facing references? | Yes. |
| Explicit interaction and termination rules? | Yes, where applicable. |
| Universal cooldown or recharge mechanic? | No. |
| Mandatory additional player bookkeeping? | No. |
| Game-specific ability mechanics? | Yes, within established integration boundaries. |
| Dedicated printable ability cards? | Optional, deferred to Phase 4. |

## My recommendation

Approve this as a **universal design and documentation standard**, rather than a new gameplay subsystem.

When we reach the E-series development packages, particularly magic, talents, psychic abilities and supernatural powers, we will already have an agreed structure for developing them consistently.

The existing templates and governing mechanics will need reconciliation before the standard is implemented. This proposal does not authorize new abilities, balancing values or mechanical changes.

**The governing principle: standardize how abilities are defined, not what abilities are capable of doing.**

What do you think of this approach?

**Owner approval (verbatim):** i do like this approuch

### Separate implementation notes

Read-only baseline inspected during R51 discussion: [Comparative SRD Research.md](Comparative%20SRD%20Research.md), [Individual Rule template](../../Templates/INDIVIDUAL-RULE.md), [Skill or Competency template](../../Templates/SKILL-OR-COMPETENCY.md), and [Template Inventory](../../Templates/TEMPLATE-INVENTORY.md). The inventory identifies spells and abilities as outstanding and mechanically dependent on E03–E09. Reconcile the approved documentation standard with those packages and existing templates when scheduled; preserve existing mechanics and their approval status. No new E-series implementation, mechanical values, template changes or authoritative rule changes are authorized by this research entry. Printable ability cards remain optional and deferred to Phase 4. Documentation approval is not implementation, independent verification or human playtesting.

**Next discussion:** R71–R72 — environmental hazards.


---

## RD-006 — Environmental hazard design, warning, exposure and mitigation (R71–R72)

**Owner decision date:** 2026-12-24. **Status:** Approved design/documentation direction under the owner's delegated authorization for routine, compatible research recommendations; awaiting scheduled reconciliation and implementation where a documentation gap remains. Existing approved mechanics stay in effect. This entry is the complete design specification prepared under that authorization, not a summary of an earlier approved discussion or a representation that Jay separately approved each sentence.

**Owner direction (verbatim):**

> I tell you what I have liked your recommendations on all these so far go ahead and do each of these with your recommendation and only bring to me the ones that are complex and need discussing if they are the small ones make sure there is no conflict and go with your recommendation we will compare all this at the end and do an audit on compatability later

> and make sure you commit these in detail not summary

### Scope and governing principle

Hazards should arise from the game world, signal danger through discoverable information where such information exists, create meaningful decisions, and produce consequences according to existing mechanical rules. A hazard need not cause injury to matter: it may obstruct a route, constrain visibility, consume supplies, disrupt an objective, exhaust characters, expose them to illness, or make otherwise manageable conditions dangerous.

A hazard is neither an adversary that requires a complete NPC record nor a separate resolution engine. Use one common design and documentation specification, expandable game-specific profiles and the existing exposure, harm, condition, investigation, travel, survival, time and recovery mechanics. The same approach supports mundane, technological, environmental and supernatural dangers, with particular effects permitted only where the relevant module and profile have approved them.

The foundation of this recommendation is **identify the danger, permit meaningful responses, determine when exposure actually occurs, resolve its established consequences once, and establish when it ends.** Do not require every hazard to be avoidable in every circumstance or every warning to be immediately apparent; do not withhold observable clues or make a necessary clue depend on one successful check. The existing rules on character knowledge, feasible actions, concealed obstacles and player agency govern access to information and responses.

### 1. Existing authority and actual gap

The following are existing provisions, not new mechanics established by this entry:

| Existing source | Applicable provision | Disposition |
|---|---|---|
| U15 — Survival, complete approved design provisions, Environmental hazard library | Expandable hazard categories; standardized hazard ID, classification, intensity, exposure trigger, susceptibility, exposure interval, resistance, difficulty, consequences, protection, mitigation, recovery and escalation | Retain all fields and authority. |
| U15 — Shelter and protection | Contextual shelter effectiveness; shelter does not automatically restore health or remove conditions | Retain. |
| F19C — Core Environmental Hazards, owner approval dated 2026-12-15 | Advance declaration, routine avoidance, uncertain D100 avoidance, F13 resistance for ongoing internal exposure, F12B for area effects, declared next exposure interval, applicable protection, existing injury and recovery | Retain all procedures, profiles, values and exceptions. |
| F19C.1 — Hidden obstacles and persistent scene hazards (OD-32) | Observable cues, appropriate detection, ordinary checks, feasible alternatives, actual trigger, no duplicate checks or consequences, active/inactive/ended state | Retain without a second hidden-hazard system. |
| GM catalogue H-01–H-22 | Twenty-two configurable reference profiles with harm/effect, signs, checks and mitigation | Retain exact source records and provisional calibration; derived games may replace or extend them. |
| F11 — Time and Actions | Authoritative campaign clock and event/interval timing | Use elapsed or calendar-based timing according to its existing rules; never depend on real-world session boundaries. |
| Universal Progress Tracking | Single standardized extended-task framework, with an independent danger tracker when justified | Use only when genuinely cumulative work or a developing consequence requires a tracker. |
| RD-004 R48–R49 | Design direction for encounter complications, objectives, meaningful alternatives and contextual threat | Coordinate at scheduled implementation; RD-004 remains an approved design direction, not an already implemented mechanic. |
| Phase 4 Template Inventory | Environmental hazard template remains outstanding | Complete the documentation template when scheduled using existing approved mechanics and correctly classified profile data; do not generate new statistics to fill it. |

The research therefore does not reveal a need for new dice, a new hazard severity ladder, universal exposure cadence, new damage system or a separate environmental resistance attribute. The principal value is a coherent specification and compact application guidance tying existing procedures together. Reconcile within existing authority rather than duplicate it.

### 2. R71 — Standardized hazard specification

#### Classification

Retain the existing expandable U15 hazard library:

| Category | Illustrative application |
|---|---|
| Temperature | Heat, cold, freezing |
| Atmospheric | Smoke, toxic air, insufficient oxygen |
| Weather | Storms, blizzards, severe winds |
| Geological | Earthquakes, unstable terrain, volcanic activity |
| Aquatic | Flooding, submersion, currents |
| Biological | Disease, parasites, contamination |
| Chemical | Toxic substances, corrosive environments |
| Radiation | Fictional harmful radiation exposure |
| Supernatural | Cursed terrain, magical storms, spiritual contamination |
| Extraterrestrial | Vacuum, unusual gravity, alien environments |

A hazard can belong to more than one descriptive category. Categories do not grant automatic penalties, set intensity, determine susceptibility or establish an additional check. They help a game designer and GM identify the relevant profile and its mechanical dependencies. The list is expandable by derived games; new categories or fictional profiles do not authorize new effects without the ordinary approval procedure.

#### Profile and scene records

A profile defines the reusable characteristics of a hazard. A scene instance identifies the particular hazard, affected area, current circumstances and any state that changes during play. The scene record references the profile; it must not duplicate the profile's arithmetic, character conditions, inventory or campaign calendar.

A single established hazard profile may be used in many locations and encounters. Individual occurrences may have different circumstances or authorized configurable values. Separate scene records are warranted only when they represent genuinely different locations, triggers, exposure intervals or states that matter in play. A GM may record a single combined group event when existing area/group rules allow, while preserving individual susceptibility, protection, consequences and exceptions.

#### Full development specification

All existing U15 fields are retained. Additional documentation prompts below make explicit the F19C and F19C.1 information already needed for adjudication and related record ownership. They are not additional statistics.

| Field | Required information where applicable |
|---|---|
| Stable hazard ID and title | Unique existing or newly authorized reference; concise identification. |
| Classification and description | Applicable category and what the hazard represents in the fictional world. |
| Profile authority and status | Owning rule, game configuration, source, approval status, and provisional/playtested status of values. |
| Intensity | Applicable existing harm profile or other authorized consequence severity; distinguish descriptive threat from an operative harm profile. |
| Affected area or target | Who or what can be exposed and the relevant abstract location, boundaries or reach; no grid required. |
| Susceptibility | Which entities can be affected and relevant approved exceptions, resistances or immunities. |
| Warning and clues | Observable signs, relevant advance information, conditions under which they can be perceived and applicable knowledge/observation procedure. Distinguish clues from hidden causes. |
| Exposure trigger | Fictional event or condition that actually makes the hazard apply; presence nearby does not automatically equal harmful exposure. |
| Exposure interval and duration | Whether the hazard is one-shot, continuing or recurring, the applicable next consequential exposure interval and when to reassess; use F11. |
| Avoidance | Feasible choices that prevent exposure, including alternate routes, preparation or withdrawal where circumstances permit. |
| Resistance | Applicable existing skill/attribute or internal exposure procedure; identify which rule owns the check and when no roll is needed. |
| Difficulty | Established authorized modifier or applicable existing ladder, declared under the governing resolution rules; no new numeric ladder. |
| Consequences | Exact established effect and the owning subsystem, including distinctions between damage, fatigue, stress, conditions, resource loss, delay, obstruction or other outcomes. |
| Protection | Applicable equipment, shelter, abilities or other established protective effects; coverage, limitations and rule references. |
| Mitigation and intervention | Feasible actions and their established effects on exposure, difficulty, duration, conditions or consequences. |
| Escalation | Established changes, event triggers, thresholds or ongoing danger; use an existing progress/danger tracker only where appropriate. |
| End or deactivation | What causes the hazard to cease, become inactive for the scene or stop affecting a particular participant; distinguish stopping exposure from removing its consequences. |
| Recovery | Treatment, rest or other authorized recovery/removal procedures for remaining effects, with owning rule references. |
| Interactions and exceptions | Applicable area effects, concurrent hazards, repeated exposure, condition ownership, species exceptions, travel/supply interaction and any existing specific rule that takes precedence. |
| Dependencies and examples | Authoritative mechanical links and illustrative tabletop examples where they clarify use; examples do not create new profile values. |

Not every hazard needs every detail in active play. Unused development prompts may be marked inapplicable; no GM is required to keep a full record of an insignificant environmental feature that has no meaningful consequence. Necessary information must, however, be accessible before resolving a consequential exposure. Do not treat a completed template as approval of its contents or evidence of numerical balance.

### 3. R72 — Hazard warning, exposure, mitigation and recovery

Use the following organizational sequence to present the existing procedures. It is a reference to their governing rules, not a second mechanical procedure that adds rolls or consequences to them.

#### A. Establish the circumstances and warning

Before resolving an uncertain hazard interaction, establish the affected area or participants, relevant available warning, feasible avoidance, actual exposure trigger, applicable harm or other effect profile and the next consequential interval if applicable. The applicable values come from the chosen profile and existing rules. An interval may not be shortened retroactively because the GM sees an unfavorable or favorable result.

Obvious signs require no observation roll. If discovering usable information is uncertain and the character can perceive it, apply the appropriate existing Search, immediate noticing or knowledge rules. Do not allow information unavailable through the character's senses or established methods to appear by arbitrary luck. A partial understanding can be meaningful without disclosing an entire hidden mechanism or exact mechanical figures. Use F15 for clue access and necessary information; do not introduce a mandatory detection check before every hazard.

#### B. Determine whether exposure can be avoided

Players may respond to the situation through feasible actions, such as choosing another route, delaying an approach, using appropriate protection, securing assistance, altering an objective or leaving the area. Routine feasible avoidance is automatic. If an attempt to prevent exposure is uncertain, use the single applicable ordinary check under existing rules; declare stakes, timing and applicable difficulty before adjudication.

Failure to notice or avoid a hazard is not in itself an automatic additional injury. Failure produces the established consequence only if the actual trigger or exposure takes place. Follow any existing rule-specific consequence of the attempt. Do not require a successful detection check followed by mandatory avoidance simply to add tension.

#### C. Resolve the correct consequence once

| Situation | Existing authority and treatment |
|---|---|
| Ordinary uncertain avoidance | Relevant D100 resolution under R01/R03 and F19C/F19C.1; failure leaves the character exposed if the triggering event occurs. |
| Continuing internal exposure | F13 resistance procedure; do not add a second avoidance check for the same consequential exposure. |
| Area effects and Burning | F12B owns affected-area resolution and recurring conditions; do not roll separately for the same effect under a second hazard rule. |
| Direct environmental harm | Established F12 D20 environmental harm procedure and declared profile; no degree bonus. Apply genuinely applicable protection once and F13 injury severity as specified. |
| Distinct psychological pressure | F14 only when the circumstances represent a distinct pressure event; not an automatic extra consequence on every harm roll. |
| Visibility or movement restriction | Apply the existing condition, sight-based or F19/F19B travel procedure, rather than converting a restriction into automatic injury. |
| Exertion or changed supply requirements | F19B and F20 govern their respective outcomes; use one applicable accounting method, without charging the same loss twice. |
| Disease or contamination | F20A and the existing exposure, resource and treatment procedures govern; not an automatic new damage roll. |
| Other fictional effects | Reference the governing approved module and specific profile; if none exists, the effect remains a design question, not an improvised universal mechanic. |

Distinct effects with independent established causes can coexist where the governing rules permit. For example, a scene could have a travel obstacle and a separate actual exposure; duplicate descriptions of the same exposure do not create duplicate checks, injury, depletion or psychological penalties. Apply protection and reductions in the order prescribed by the governing procedure; this record does not change that order or the numerical values.

#### D. Distinguish one-shot, continuing and developing hazards

| Pattern | Treatment |
|---|---|
| One-shot | An established event occurs once. Resolve the applicable consequence, then mark that instance ended or otherwise record its effect if relevant. No recurring check unless another distinct exposure occurs. |
| Continuing or recurring | Establish the next consequential interval using F11 and the governing profile. Reassess only when that interval or established event occurs and the participant is still susceptible and exposed. Retain the same interval and conditions until circumstances justify a change under the governing rule. No automatic reroll each round or session. |
| Developing | A danger changes as a result of established elapsed time, actions, events or consequences. Where accumulation matters and the existing governing mechanic does not already track it, use the approved independent danger tracker in Universal Progress Tracking, with its existing sizes, advancement, completion and simultaneous-resolution rules. Do not create a parallel countdown or treat every failed check as danger advancement. |
| Extended mitigation | If the activity qualifies as extended work under the existing governing subsystem, use Universal Progress Tracking as applicable. Preserve prerequisites, time, costs, cooperation and consequences. Separate a work-progress record from a danger record only when they track different facts. |

These are administrative descriptions of how an established hazard behaves, not additional hazard statistics. A recurring hazard can also develop, but its exposure cadence and an independent escalating danger represent different things and must not mechanically count the same event twice. A simple hazard needs no tracker at all.

#### E. Protection, intervention and cessation

Suitable protection may prevent exposure, reduce difficulty, reduce harm or otherwise affect the outcome only as specified by the applicable rule and profile. Do not assume that all protection provides numerical armor or that protection against one hazard protects against another. Shelter effectiveness remains contextual under U15. A character or group may alter a hazard, cease to be exposed, or leave the area while the hazard continues to exist elsewhere.

Use the smallest useful amount of state: active, inactive or ended where appropriate under F19C.1, together with the next consequential event only if one is required. If the condition of the hazard changes, record the reason. No arbitrary escalation to counter player success. A hazard that has ceased affecting a participant does not continue generating exposure rolls for that participant.

End further exposure when the character is clear. Existing injuries, disease, stress, depleted resources or persistent conditions do not automatically disappear when exposure ends. Recovery, treatment, replenishment and repair remain with their owning mechanics. Apply their existing limitations and exceptions; no universal recovery interval, automatic conversion of stamina into HP loss or new mortality threshold.

### 4. Paper tabletop presentation and examples

For the GM's table reference, use the authoritative profile with a concise optional scene note. Suggested fields:

- Hazard ID/name and affected area or participants.
- Warning and actual trigger.
- Feasible avoidance or mitigation; relevant check if uncertain.
- Established effect/profile and applicable protection.
- Next consequential exposure or event on the campaign clock, if required.
- Current state, changed circumstances or end condition, only where relevant.

For a straightforward known event, this can be a line in encounter notes. Complex ongoing hazards may deserve a separate note linked to the existing progress record and campaign clock. Character injuries, conditions and resources remain in their authoritative records. Do not use both a full profile worksheet and a mandatory duplicate GM tracker. A future printable reference belongs to the Phase 4 Gamemaster Reference Toolkit.

**Illustrative examples (fictional play situations; no new statistics or canon):**

1. **Unstable walkway.** Following F19C.1's existing example, deformation is visible in adequate light. The GM identifies a longer feasible route that can be taken routinely. If characters instead undertake an uncertain crossing, use the applicable existing Athletics check with the established fall consequence. A failure that actually causes a fall invokes the existing fall/harm procedure once. A character who reaches a safe area has no further exposure from that crossing; any injury follows F13 recovery.
2. **Darkened location.** The existing H-22 profile supplies its applicable sight-based restriction. Record the darkness and use the existing sight-based resolution when it affects an action; do not roll a separate injury check simply because a round passes in darkness. If the characters establish suitable illumination, apply the corresponding change under the profile. Darkness may complicate an objective without reducing HP.
3. **Continuing hostile environment.** A fictional environment uses an established profile with an exposure interval. The GM declares the next consequential interval before applying the effect. Participants who leave exposure no longer incur subsequent exposure checks; those remaining are assessed under the applicable existing exposure procedure at the due time. Any persistent effect is treated under its owning rules. No fixed new interval, damage value or universal physiological claim is established by this example.
4. **Damaged facility with an escalating danger.** As in RD-004 R48's illustrative encounter, an evacuation objective and a developing structural danger may warrant separate work and danger trackers if approved Universal Progress Tracking criteria are met. Advance each on its own established basis and apply its own established completion outcome, including the existing rules for simultaneous completion. If evacuation or intervention logically prevents a consequence, follow the applicable approved procedure rather than automatically adding injury. A scene with no developing danger needs no extra tracker.
5. **Genre-specific hazard.** A derived fantasy game may specify a supernatural region, or a science-fiction game an unusual planetary environment. The standardized record identifies exposure, susceptibility, warnings, counterplay, resolution, effects, intervals and recovery, referencing the applicable approved game module. The framework does not imply that Blackbox contains magic, grant special abilities, decide alien physiology, or supply unapproved effects and numerical values.

### 5. Recommended decisions under delegated authority

| Design question | Recommendation |
|---|---|
| Create a separate hazard resolution system? | No; retain F19C, F19C.1, U15 and owning subsystems. |
| Retain expandable genre-neutral categories? | Yes, without automatic mechanics attached to descriptive labels. |
| Standardize complete hazard records? | Yes, extending the existing required information with explicit applicable prompts and references, not new statistics. |
| Require a separate full scene sheet for every hazard? | No; proportional notes and reference the profile. |
| Allow warnings, information and counterplay? | Yes, consistent with F15 and F19C.1, including hidden hazards and feasible alternatives. |
| Roll on obvious warnings or routine avoidance? | No. |
| Resolve the same exposure using both avoidance and resistance? | No; follow its governing procedure. |
| Mandatory hazard checks each combat round or session? | No; use the declared consequential interval and actual trigger. |
| Treat every environmental restriction as harm? | No. |
| Require a separate danger tracker for every hazard? | No; existing UPT only when genuinely appropriate. |
| Universal automatic penalties from descriptive hazard labels? | No. |
| New harm bands, interval defaults or balancing values? | No. |
| Preserve existing equipment, conditions, recovery and supply interactions? | Yes. |
| Permit game-specific configurations and new profile proposals? | Yes, subject to existing authority and approval for their mechanics. |
| Printable hazard cards and GM screen material? | Optional production aids in Phase 4; not part of this design task. |

### 6. Separate implementation and compatibility notes

Read-only source evidence inspected in the Foundation on main during preparation:

- [Comparative SRD Research.md](Comparative%20SRD%20Research.md), blob `f18dfd6b9fb30ecfdfbc2c742c87608b327a7768`: research on warning, trigger, mitigation, one-shot and ongoing hazards.
- [Survival.md](../../Rules%20and%20Mechanics/Survival.md), U15-11 through U15-14, complete approved design provisions Environmental hazard library and Shelter and protection, plus GM-09 quick reference. The GM-09 heading still labels F19C source status proposed; F19C itself records the later owner approval. Reconcile the status presentation against the governing approval and retain the playtest qualification during scheduled implementation; do not alter canonical status from this record.
- [Travel and Environment.md](../../Rules%20and%20Mechanics/Travel%20and%20Environment.md), blob `84a62bce66333f7dfa8f972942e032b41180ad37`: F19C procedure, example and judgment-call register; F19C.1 (OD-32). These supply the unified procedure and existing exception handling.
- [Hazards and Animals.md](../../Game%20Master/Hazards%20and%20Animals.md), blob `d5dc22268540b61c05da28d583808e063065a188`: all H-01–H-22 identifiers present; catalogue is a configurable reference with original source preservation and provisional playtest status, not mandatory universal values.
- [Template Inventory](../../Templates/TEMPLATE-INVENTORY.md): hazard template remains mechanically dependent; verify the current inventory and issue dispositions when scheduled rather than assuming the older missing-catalogue note still applies.
- Related existing U09, F11, F12/F12B, F13, F14, F15, F19B, F20/F20A and Universal Progress Tracking authority is referenced in the inspected baseline. Perform full cross-rule and profile compatibility review at the later owner-directed audit. This targeted design check is not a comprehensive compatibility audit.

No unresolved new mechanical decision is required to adopt this design/documentation direction. Profile-specific interval calibration, new damaging or supernatural effects, changes to protection or stacking, new species susceptibility, and any conflict that would require changing approved mechanics remain for explicit owner decision when needed. Do not invent these under the routine recommendation authorization.

When scheduled, reconcile the hazard template and GM reference with authoritative rules, include only applicable fields, preserve the complete U15 hazard fields and F19C/F19C.1 procedures, preserve H-01–H-22 IDs and configured profiles, and ensure any example uses existing authority. Verify warning access, routine vs uncertain avoidance, actual activation, internal vs external exposure, area effects, distinct non-harm consequences, protection, duplicate-effect prevention, one-shot/continuing/developing hazards, time continuity, termination and recovery in paper-play examples using approved values; keep self-verification, independent review and human playtesting separate. No authoritative files, issue dispositions or mechanical packages are changed here.

### 7. Priority queue disposition and continuation

The explicitly recorded prioritized research sequence (R11–R17, R39, R43–R49, R51, R71–R72; earlier R18–R20) now has documented dispositions. R18–R20 and R11–R17 were already implemented at the recorded checkpoint; do not implement them again. R39 documentation architecture was addressed separately; verify its current implementation status at the later review. RD-004, RD-005 and this decision are approved designs awaiting scheduled reconciliation/implementation, not alternate authoritative rules.

The owner has delegated routine nonconflicting design recommendations and requests substantive documentation of each, with complex decisions brought forward for discussion. This is not blanket approval of every possible comparative research observation. Existing equivalent mechanics should be retained, and lower-priority concepts should be considered only where they yield a genuine benefit; do not manufacture additions to fill a list. The complete original numbered synopsis beyond the recorded priority queue was not recoverable during this pass. The full comparative research record remains available. Phase 4 production aids remain in the parking lot. The later compatibility audit will evaluate the approved material together against the then-current Foundation, including concurrently implemented development work; do not preempt that audit or alter Claude's assigned work.


## RD-007 — Automatic recommendation reconciliation (62 topics)

Owner authorization: process the 62 automatic recommendations using Instant only, under DP-01–20. This is a source-informed design disposition pass, not an exhaustive compatibility audit or mechanical implementation. Existing full RD-001–006 material remains intact and controlling. The new specifications below are delegated recommendations, not transcripts. Reviewed current owning files through GitHub; section locators identify evidence, not blanket approval of all content. Existing proposed/provisional values retain status. No Codex. Retain means existing approach recommended unchanged, Reconcile means detailed integration/guidance recommendation requiring later rule-level audit, Existing design means earlier full approval retained without rewriting it. No new numerical values or authoritative rules authorized.

### R01 — Meaningful dice rolls

**Disposition:** Retain.

**Source:** Resolution U03 procedure; UPT §1.

Before rolling establish intent, feasibility, governing capability and stakes. Routine feasible actions succeed without a roll; impossible actions cannot be made possible by rolling. Uncertain consequential actions use existing checks. Do not require a roll merely because a skill exists. Example: a qualified worker with tools performs routine maintenance without a check; uncertain diagnosis may require one. Audit GM examples for unnecessary checks.

### R02 — Single-roll efficiency

**Disposition:** Retain.

**Source:** Resolution U03; UPT §3; GM-17.

One check resolves the declared uncertainty and its existing outcome band. Separate checks remain legitimate for distinct uncertainty, such as independent circumstance D20 or resistance, not a second attempt to determine the same success. Do not remove mandatory harm, quality or opposition procedures. Audit repeated checks for duplicate purpose.

### R03 — Graduated outcomes

**Disposition:** Retain.

**Source:** Resolution U03 degrees and R06; UPT §3.

Use existing outcome bands and owning-rule consequences. Standard and strong progress remain +1, exceptional and critical +2 under UPT; failure zero. Do not extrapolate progress increments to other rules. Preserve critical consequences and numerical thresholds; examples must identify the actual governing band.

### R04 — Opposed resolution

**Disposition:** Reconcile.

**Source:** Resolution R01–R06; Combat F12.

For opposed actions identify each participant's intent, feasible outcome and applicable existing comparison procedure. Preserve domain-specific ties, mutual failure and defense rules; do not invent universal tie-breakers. If neither achieves intent, retain established state unless an existing consequence applies. Audit each opposed procedure; conflicting tie or probability changes require owner review.

### R05 — Modifier stacking

**Disposition:** Reconcile.

**Source:** Resolution R03; F12B; F13; F14.

Apply each distinct modifier once, using existing preset caps, ordering and final bounds. Highest-only injury and stress rules remain authoritative; independent impairments may combine only under existing stacking rules. Identify source and affected task, not merely condition label. Example dehydration-derived fatigue cannot be charged twice for the same impairment. Numerical changes escalate.

### R06 — Cooperation

**Disposition:** Retain.

**Source:** Resolution R02; UPT §5.

Use existing assistance eligibility and limits. One lead check for assisted work; independent qualified workers on divisible work contribute separately to one shared tracker. No duplicate credit or extra helper bonus for the same labor. Distinguish crews governed by F23A from individual assistance. Audit ordinary and extended examples.

### R07 — Risk versus effectiveness

**Disposition:** Reconcile.

**Source:** Resolution R04; UPT §7; GM-17.

State risk and intended effect separately before resolution. Use existing independent circumstance or danger procedure only for genuinely independent uncertainty. Success may coexist with a declared unrelated delay; failure need not trigger danger automatically. Do not add a risk rating, mandatory die or new outcome table.

### R08 — Consequential failure

**Disposition:** Retain.

**Source:** Investigation F15; Resolution R02; GM-17.

Apply contextual failure under DP-03. Essential conclusions retain independent discovery routes; a failed check does not award the intended result. Preserve accumulated progress unless causally damaged. A missed attack may simply miss; retry requires existing changed circumstances or cost. Audit examples for automatic complications or blocked essential clues.

### R09 — Resolution granularity

**Disposition:** Retain.

**Source:** UPT §1; F11 scales; GM-17.

Choose routine, single check or existing extended procedure according to meaningful uncertainty and scope. Do not track each minor step of routine work. Existing labor or training records take precedence over duplicate UPT trackers. Increase detail only when choices or consequences warrant it.

### R10 — Common rules and exceptions

**Disposition:** Reconcile.

**Source:** Game Foundations U01; Optional Rules F27; Integration Guide.

Use DP-09 hierarchy: reuse, configure, extend, documented exception, new mechanic last. Record affected rule, scope, trigger, rationale and interactions. Example respiration exception applies only to eligible creature, not all survival. No silent universal override; maintain index and approval history.

### R11 — Universal progress tracking

**Disposition:** Retain.

**Source:** UPT §§1–3 CF-051–054.

Keep approved 4/6/8/12 sizes, existing progress increments and ordinary-task exclusion. No second implementation. Human calibration remains pending.

### R12 — Independent progress and danger

**Disposition:** Retain.

**Source:** UPT §7 CF-051–054.

Independent danger only when meaningful; reuse existing alert, pressure or deterioration record. Declare triggers and consequences; simultaneous completion and danger follow existing causal procedure. No mandatory second tracker.

### R13 — Competing objectives

**Disposition:** Reconcile.

**Source:** UPT §§4,7; F24 competing events.

For genuinely competing independent objectives use each existing authoritative progress record, with declared intervals, prerequisites and deadline. Record shared accomplishments once; apply each completed interval and resolve simultaneous outcomes using existing F11/F24 order and causal feasibility. Example two groups repairing competing access routes may both finish; neither automatically cancels the other unless established stakes require it. Exclusive simultaneous victory or unresolved tie rules escalate rather than invent a new race mechanic.

### R14 — Progress deterioration

**Disposition:** Retain.

**Source:** UPT §6.

Retain progress through breaks and sessions; suspend when inputs missing. Remove only causally affected work, not automatic failure loss. Existing time-sensitive consequences govern.

### R15 — Milestones

**Disposition:** Retain.

**Source:** UPT §§6,9.

Optional meaningful milestones grant only their declared result; no mandatory extra tracker or duplicated progress. Keep existing stage and labor requirements.

### R16 — Interconnected subsystems

**Disposition:** Retain.

**Source:** UPT §§1,5,9.

Use one authoritative record per accomplishment. Link related projects rather than copying progress; prerequisites and downstream effects apply once. Existing labor, training and specialized investigation measures remain authoritative.

### R17 — Time and work intervals

**Disposition:** Retain.

**Source:** UPT §§2,4; F11.

Keep scope, difficulty, interval and accumulated work independent. Use elapsed clock and qualifying labor separately; no free work from calendar advancement. Preserve existing mandatory assessments.

### R18 — Stepped resource dice

**Disposition:** Retain.

**Source:** RDA Part 1 CF-048–050.

Keep D12→D10→D8→D6→D4→depleted, approved 1–2 threshold subject calibration, qualifying intervals and replenishment procedure. No new values or implementation. Expected 20 checks is arithmetic not balance evidence.

### R19 — Hierarchical condition tables

**Disposition:** Retain.

**Source:** RDA Part 2 and reference tables.

Keep D20 initial severity selection and table-defined secondary column. Percentages mean normal stock, not purchase probability. Routine variation only under approved time and session-prep gates; no mid-shopping reset.

### R20 — Persistent condition transitions

**Disposition:** Retain.

**Source:** RDA §§2.3–2.7; F24.

Preserve severity until causal transition; ordinary variation does not reroll severity. Apply actual stock events once and retain ownership. Refresh toward target, never erase recorded stock.

### R21 — Appropriate resource tracking

**Disposition:** Reconcile.

**Source:** RDA terms; Inventory F17.

Apply DP-07: exact units when consequential, fixed capacity when defined, aggregate stock for bulk, optional dice for uncertain reserves. Choose one record for same stock; known zero cannot be supplied by abstraction. Fixed capacity is not a new universal resource pool; module defines actual capacity and recovery.

### R22 — Competence versus readiness

**Disposition:** Retain.

**Source:** F13 stamina; F14 pressure; Skills F09.

Learned capability remains separate from temporary readiness. Apply existing effective attributes and relevant penalties, not permanent skill loss for fatigue. Rest restores eligible readiness, not competence. Persistent injury follows owning rule.

### R23 — Recovery versus safety

**Disposition:** Reconcile.

**Source:** F13 recovery; F20 deprivation; F14 recovery.

Distinguish eligibility to recover, actual rest or treatment interval and environmental safety. Unsafe location does not automatically prohibit every treatment; apply actual exposure, interruption and supply restrictions. No duplicate rest credit. Example sheltered rest with inadequate water remains subject to deprivation restrictions. Audit each recovery gate without adding blanket safety requirement.

### R25 — Reliability versus sustainability

**Disposition:** Reconcile.

**Source:** RDA; F13; F21.

Evaluate immediate effectiveness separately from repeated-use sustainability. Use existing action, supply, stamina, time and maintenance costs; do not invent universal exhaustion or cooldown. A device can be effective but unusable when its actual power is exhausted. Numerical ability balance remains R52.

### R26 — Condition interactions

**Disposition:** Reconcile.

**Source:** F12B; F13/F13A; F14; F20A.

Create interaction references by cause, affected activity, owning penalty and duration. Apply highest applicable injury/illness penalty once; stress highest band only; distinct conditions follow R03. Do not duplicate deprivation impairment as a second fatigue penalty unless existing rule establishes independent effect. Any conflict with approved numerical rules escalates.

### R27 — Afflictions

**Disposition:** Reconcile.

**Source:** Disease U09/F20A; F13 toxins.

Use existing affliction record for exposure, resistance, onset, intervals, effects, treatment and termination. Distinguish immediate poison harm from progressive illness; do not force every affliction into stages. Reuse epidemic clock only at settlement scale. Preserve profile-specific treatment and proposed status; future supernatural afflictions extend this interface.

### R28 — Fatigue and carrying capacity

**Disposition:** Reconcile.

**Source:** F17/F17A; F13 stamina; F19 travel.

Load is recorded once; effective capacity and exertion use owning rules. Do not create a second fatigue inventory slot system. Apply existing encumbrance bands and stamina costs only in applicable configurations; zero stamina restrictions remain F13. Proposed load provisions are not promoted.

### R30 — Meaningful learning

**Disposition:** Reconcile.

**Source:** F10 general advancement; U06.

Recognize meaningful scenario experience whether success or failure when genuine learning occurred. Preserve one mark per skill per meaningful scenario and existing eligibility, hours and assessment requirements; no repeated manufactured checks or duplicate scenario/hour credit. Example failed diagnosis followed by understanding may qualify under existing rules; repeating unchanged attempts does not. If current eligibility explicitly requires success, escalate rather than override.

### R31 — Remedial training

**Disposition:** Reconcile.

**Source:** F10/F10A; competency assessment records.

Use identified weaknesses to choose existing study, practice, supervision or reassessment activities. Record actual qualifying time and prerequisites; failed assessment does not grant competency or automatic bonus. No separate remedial XP or discount. Instructor feedback is guidance, not advancement credit itself.

### R33 — Competency documentation

**Disposition:** Reconcile.

**Source:** U05 Competencies; Skills templates.

Record stable ID, governing skill, application scope, complexity, levels, prerequisites, tools/resources, qualifying practice, assessment, supported tasks, limits and related competencies. Link shared progression tables rather than duplicating values. Preserve 550 inherited records and statuses; individual completeness audit remains required.

### R34 — Expertise separation

**Disposition:** Reconcile.

**Source:** Skills resolve by task; Competencies U05.

Distinguish operation, maintenance, repair and theory by actual task and qualification. Operating equipment does not automatically authorize repair; theory may inform diagnosis without granting practical proficiency. Reuse existing skill/competency scope and approved equivalencies; no new mandatory skill categories.

### R35 — Cross-disciplinary expertise

**Disposition:** Retain.

**Source:** Competencies professional applications; F10 equivalency.

Relevant expertise may assist through existing assistance or documented equivalency; second application requires its own training or approved equivalency, prerequisites and assessment. No duplicate CDR, PCP or training credit. Do not stack competency bonuses beyond highest applicable.

### R36 — Language proficiency

**Disposition:** Reconcile.

**Source:** Competencies professional language records G-099/G-100.

Distinguish spoken understanding, spoken expression, literacy and professional application where existing records support them. Partial comprehension follows recorded proficiency and context, not automatic full translation. Preserve approved minimum ratings and split applications; no new numerical fluency scale. Audit actual language procedures before implementation.

### R37 — Character identity

**Disposition:** Retain.

**Source:** Character Creation U04/F07; F10A.

Record concept, history, motivations, traits, connections, present purpose and goals in existing character records. Narrative identity grants no automatic mechanical advantage; use authorized creation benefits. Do not require all optional narrative fields or introduce trait currency.

### R39 — Character and module complexity

**Disposition:** Existing design.

**Source:** RD-003; Mechanical Index; Integration Guide.

Preserve low/moderate/high operational complexity independently for player, GM and integration. Initial subsystem index exists; individual-rule coverage and core/optional classification remain outstanding. Do not confuse complexity with power or competency difficulty. Full RD-003 remains controlling.

### R41 — Theater-of-the-mind positioning

**Disposition:** Reconcile.

**Source:** F11/F12 binding TotM amendment.

Use narrative positions, existing distance bands, reach, engagement and movement budgets. Declare relevant obstacles, access and protective positioning; resolve contested movement using existing actions. No grid, mandatory tokens or new interception reaction. Reaction changes reserved R42. Audit examples for consistent distance and action usage.

### R43 — Proportionate NPC records

**Disposition:** Existing design.

**Source:** RD-004; GM-05/F12C.

Retain full approved minor/supporting/major record specification. Reconcile existing novice/competent/expert capability tiers separately from documentation burden; expand records preserving state. No promotion of proposed group rules.

### R44 — Role-based adversaries

**Disposition:** Existing design.

**Source:** RD-004; NPCs GM-05A.

Retain nine descriptive roles and all approved examples; roles guide behavior, not bonuses, classes or action economy. Multiple roles and changes remain permissible. Integrate only after compatibility review.

### R45 — Grouped adversaries

**Disposition:** Existing design.

**Source:** RD-004; F12C.

Retain individual/coordinated/collective representation, shared record and individual exceptions. Splits and merges preserve injuries, resources and count. Existing group mechanics and approval statuses must be reconciled before implementation.

### R46 — Morale and surrender

**Disposition:** Existing design.

**Source:** RD-004; F14/F16/F12C.

Retain event-driven morale and five descriptive responses, no mandatory pool or repeated check. Use existing pressure and social procedures where uncertain; one group check when appropriate. No automatic penalties.

### R47 — Retreat and nonlethal defeat

**Disposition:** Existing design.

**Source:** RD-004; F12/F13/F11.

Retain defeat alternatives, contested withdrawal under existing movement, nonlethal intent not guaranteed, surrender distinct from capture. No new harm pool or free attack. Preserve state and existing pursuit rules.

### R48 — Encounter complications

**Disposition:** Existing design.

**Source:** RD-004; UPT §7; F24.

Retain nine complication categories and causal triggers; use existing danger or event records, no arbitrary escalation to negate success. Preserve secondary objectives and creative solutions. Phase 4 aids deferred.

### R49 — Threat assessment

**Disposition:** Existing design.

**Source:** RD-004; F12; GM-05.

Retain six threat dimensions and five contextual advisory levels, no challenge rating or mandatory scaling. Communicate discoverable warning signs under DP-04. Preserve full approved examples and counterplay guidance.

### R51 — Standardized ability specifications

**Disposition:** Existing design.

**Source:** RD-005; U05 templates.

Retain full 25-field ability specification, five activation classifications, interaction and termination requirements. Authoritative development record and compact reference are same ability. No new engine or cooldown. Template implementation deferred.

### R60 — Quantity versus condition

**Disposition:** Retain.

**Source:** F17 item/stock model; RDA terms.

Quantity and physical condition are distinct. Empty device remains owned; damaged full container retains stock unless causal loss. Record only relevant dimensions once; repair does not replenish and replenishment does not repair.

### R61 — Item lifecycle

**Disposition:** Reconcile.

**Source:** F17; F21; F18.

Use one item/lot identity across acquisition, identification, access, activation, use, maintenance, repair, transfer, loss and replacement. Apply only applicable stages; no mandatory lifecycle tracker. Transfer changes custody/ownership as appropriate without duplication. Repair targets existing instance; manufacture creates new lot.

### R63 — Crafting requirements

**Disposition:** Retain.

**Source:** F21 project contract; UPT §9.

Declare recipe/version, output, competencies, tools, workspace, materials, substitutions, labor, elapsed minimum, capacity, difficulty, quality, maintenance and waste. Existing routine Standard or one meaningful check applies. No UPT bypass of labor or materials; preserve workmanship thresholds.

### R64 — Component failure

**Disposition:** Reconcile.

**Source:** F17 condition; F21 repair; F22C.

Describe affected function and actual damage, distinguish impaired, unusable and destroyed where existing records support it. Track components only when decisions depend on them. Repair restores affected function under existing procedure, not automatic quality improvement. No new universal damage scale; numerical component effects require module review.

### R65 — Shared assets and ownership

**Disposition:** Reconcile.

**Source:** F17 item/stock; F22A–G.

Distinguish title, possession, recognized claim, permission, actual access and responsibility. Shared assets have one authoritative record; users reference it. Reservations cannot exceed capacity, transfer cannot duplicate stock, ownership does not guarantee usability. Preserve legal and faction authority rules.

### R66 — Optional abstract inventory

**Disposition:** Retain.

**Source:** F17 modes; F28.4; RDA.

Use existing grouped kits and applicable inventory detail presets. Track individual consequential items, aggregate ordinary supplies, optional RDA only for eligible reserves. Switching detail preserves actual stock, ownership and load; no free refill or second ledger.

### R69 — Exploration procedures

**Disposition:** Reconcile.

**Source:** F19D; F15; F11; GM OW-3.

Establish objective, route or area, activity, relevant access, time and exposure. Routine movement needs no per-distance check; meaningful search uses existing interval and resolution. Stop-consuming activities advance actual time. Record discoveries and changed state once; no mandatory exploration turn engine.

### R70 — Exploration events

**Disposition:** Reconcile.

**Source:** F19D; F24; GM-17.

Use causal events or existing declared independent chance procedures for encounters, signs, environmental change, discoveries, losses and quiet periods. No compulsory event roll every interval. Quiet time still advances clock and consumption where applicable. Record actual event once in owning record; preserve warning and response opportunity where feasible.

### R71 — Environmental hazard specifications

**Disposition:** Existing design.

**Source:** RD-006; F19C/F19C.1.

Retain full hazard classifications, 21-field specification, warning/detection/exposure/mitigation and recovery requirements. Existing hazard values and statuses remain; no new damage engine. Reconcile actual catalogue before implementation.

### R72 — Continuing hazards

**Disposition:** Existing design.

**Source:** RD-006; F19C; UPT §7; F24.

Retain immediate, recurring and developing hazard distinctions, actual exposure intervals, causal termination and persistent consequences. Reuse existing alert, condition or scheduled event rather than duplicate tracker. No automatic harm merely from tracker existence.

### R73 — Observation and visibility

**Disposition:** Reconcile.

**Source:** Resolution OD-32 sensory access; F15; F19.

Determine actual sensory access before check: light, obscuration, range, sense, equipment and barriers. Impossible perception cannot succeed by rolling; use existing modifiers for uncertain accessible information. Reveal what character can assess, not hidden stats. Nonhuman senses remain future module configuration.

### R74 — Travel pace and responsibilities

**Disposition:** Retain.

**Source:** F19 route model; F11; F20.

Declare route, distance, mode, terrain, weather, pace, load, supplies and responsibilities. Use actual elapsed time including stops and detours; no double charge of exertion or daily ration. Assign feasible observation/navigation duties without overlapping exclusive work. Existing travel calibration remains pending playtest.

### R75 — Essential needs and deprivation

**Disposition:** Retain.

**Source:** F20 current deprivation reference; F13.

Use existing food/water/rest/shelter requirements and selected accounting mode. Record actual unmet needs and recovery restrictions; preserve thresholds and four fully supplied days rule. No automatic HP loss or universal mortality countdown. Species-specific exceptions require approved module.

### R79 — Social plausibility

**Disposition:** Reconcile.

**Source:** F16 social resolution; GM-07.

Before checking establish request, willingness, capacity, motivation, authority, evidence, leverage and feasible concession. Impossible agreement cannot be compelled by ordinary success. Apply existing social outcomes and standing records; refusal or counteroffer may follow circumstances. No new universal persuasion points.

### R80 — Session Zero configuration

**Disposition:** Retain.

**Source:** Campaign Management GM-16; MI-034 CF-068/074.

Use existing optional Session Zero settings block for tone, expectations, safety, character constraints and applicable modules. Do not make Session Zero compulsory. Record selected configuration and boundaries; changes follow existing campaign procedure. U20 independent acceptance remains pending at reviewed index.

### R82 — Efficient adventure preparation

**Disposition:** Reconcile.

**Source:** F26 preparation; GM-14/17.

Prepare stakes, participants, relevant locations, evidence routes, foreseeable threats and consequences, not predetermined player actions. Use concise records and existing procedures; detail only consequential material. Retain player planning as play; no retrospective preparation assumption (R83). Introductory examples should teach actual selected mechanics.

### R85 — Shared campaign records

**Disposition:** Retain.

**Source:** F26 campaign records; GM-17 shared ledger; F24.

Maintain one authoritative record for each party asset, faction, settlement, project and event. Shared campaign ledger references changed record rather than copying it. Separate GM-only truth from player knowledge; preserve state at session close. No new mandatory master spreadsheet.

### R88 — Mechanical verification

**Disposition:** Reconcile.

**Source:** Mechanical Index; UPT/RDA verification references; F11 acceptance.

Maintain evidence matrix of owning rule/version, approval, boundary checks, interactions, arithmetic, paper examples, independent review and human playtest. Test ordinary and exceptional cases, zero/bounds, interruption, simultaneous events, module disabling and record continuity. Distinguish desk checks from actual play; unresolved findings remain open. No claim of final compatibility or release acceptance.

### Closure boundaries

All 62 automatic topics have a documented disposition. This pass examined owning-file content and selected evidence, not every individual rule, catalogue row or historical approval. No final compatibility audit, numerical calibration, independent verification or human playtest performed. Existing design records are not replaced. R04, R05, R26, R30, R36 and R41 specifically require careful rule-level reconciliation; any substantive conflict is escalated under DP-09. U20 implementation is visible in the current index but independent acceptance is pending there. Do not change authoritative mechanics until separately authorized.

## RD-008 — R24 — Overexertion

**Disposition:** Owner-approved design, awaiting scheduled implementation and numerical calibration.

**Source:** Injuries and Recovery, F13 — Stamina and fatigue. Zero Stamina prevents strenuous activity; depletion does not automatically cause HP loss; stress is separate; existing recovery requirements apply.

### Available approaches

| Option | Design approach |
| --- | --- |
| A — Hard endurance limit | Retain existing rules. Zero Stamina prevents further strenuous activity without exception. |
| B — Controlled emergency exertion | Preserve the existing default, but permit an optional, tightly restricted emergency exertion mechanic. |
| C — Health substitution | Allow characters to expend Health when insufficient Stamina remains. |

**My recommendation is B — Controlled emergency exertion.**

This would allow a game to support exceptional moments without making exhaustion meaningless.

For example, an exhausted character might attempt to pull an injured companion out of a burning building. That is very different from repeatedly exceeding their endurance to finish routine construction work faster.

I would establish the following design restrictions:

- Optional module, disabled by default.
- Reserved for immediate, consequential circumstances.
- Player voluntarily accepts the foreseeable risk.
- Existing D100 resolution and action costs apply.
- No guaranteed success.
- No automatic conversion of Health into Stamina.
- No bypassing incapacitation or physical impossibility.
- No additional resource pool or permanent tracking requirement.
- Consequences and recovery use existing mechanics.
- Numerical costs and usage limitations require calibration before implementation.

This would also give Blackbox Protocol and Avendria's Legacy the freedom to adopt different approaches to exceptional exertion without changing the universal baseline.

**Owner response:** b

### Implementation boundary

All ten restrictions above are approved. No new cost, frequency limit, harm value or exception to incapacitation is established. Reconcile F13, F11, F19/F20 and F14 before implementation; future extraordinary modules may use the interface only with explicit approved costs. No authoritative mechanics changed.

## RD-009 — R29 — Injury and Death Spirals

**Disposition:** Owner-approved controlled feedback; retain existing mechanics, pending compatibility audit and playtesting.

A death spiral occurs when injuries reduce a character's effectiveness, making further injuries increasingly likely and progressively reducing their ability to survive.

Some degree of this is desirable for realistic, consequential gameplay. Too much can make continued participation practically impossible after a single injury.

### Existing Foundation mechanics

F13 already establishes the following injury penalties:

| Injury severity | Penetrating harm | Penalty |
| --- | --- | --- |
| Minor | 1 | None |
| Moderate | 2–3 | −10 |
| Severe | 4–6 | −20 |
| Critical | 7+ | −30 or infeasible |

Only the highest applicable injury penalty applies. At zero Health, incapacitation and the existing deterioration procedures govern.

This is already a reasonable foundation for controlled injury feedback.

### Available approaches

| Option | Design approach |
| --- | --- |
| A — Minimal feedback | Reduce injury penalties to preserve character effectiveness. |
| B — Controlled feedback | Retain consequential injury penalties while preventing redundant and unjustified cumulative impairments. |
| C — Full cumulative feedback | Allow individual injuries and associated impairments to accumulate extensively. |

**My recommendation is B — Controlled feedback.**

I would retain the existing injury values without modification and establish the following integration principles:

- Only the highest relevant injury penalty applies.
- Independent conditions may combine under existing modifier rules.
- Multiple descriptions of the same impairment do not create additional penalties.
- Injury severity does not automatically escalate simply because a character continues acting.
- Further deterioration requires an established cause or existing mechanical trigger.
- Withdrawal, surrender, protection and medical assistance remain meaningful options.
- Recovery follows existing treatment, rest and reassessment requirements.
- Optional lingering injuries remain governed by F13A.
- No new injury pools, mandatory trackers or additional dice.
- Numerical balance is evaluated through playtesting rather than speculative adjustments.

This preserves the danger and tension we want in Blackbox and Avendria without creating an unnecessarily punitive universal system.

**Owner response:** b

### Implementation boundary

Preserve F13/F13A and existing R03 limits; reconcile R05/R26 research recommendations and R24 optional exertion before implementation. No numerical changes or new mechanics authorized by this decision.

## RD-010 — R32 — Starting Competence Presets

**Disposition:** Owner-approved configurable starting experience; numerical budgets and balance verification pending.

This concerns how we support campaigns where characters begin at different levels of experience without compromising our skill-based advancement system.

### Existing Foundation coverage

Our current character creation rules already provide:

- Three attribute generation methods.
- A standard final attribute budget of 350.
- Occupational skill and competency grants.
- Personal skill and competency budgets.
- Configurable creation profiles.
- Prerequisite and grant validation.

We therefore have most of the architecture needed.

### Available approaches

| Option | Design approach |
| --- | --- |
| A — Standard creation only | All characters begin with the same creation configuration, regardless of campaign experience level. |
| B — Configurable starting experience | Allow campaigns to select approved starting experience configurations using existing creation budgets and validation. |
| C — Direct competence presets | Assign predetermined skill ratings and competency levels based on an experience tier. |

**My recommendation is B — Configurable starting experience.**

Rather than creating another character generation system, we extend the existing configuration architecture.

Illustrative configurations could include:

| Starting experience | Intended character |
| --- | --- |
| Novice | Apprentice, recruit or inexperienced adventurer |
| Standard | Established occupational practitioner |
| Experienced | Veteran professional or seasoned adventurer |
| Expert | Highly accomplished specialist |

These are descriptive starting configurations, not character levels or advancement ranks.

### Recommended restrictions

- Standard character creation remains the default.
- Games may define additional approved starting configurations.
- Existing attribute generation methods remain available.
- Skill and competency grants use established creation procedures.
- Existing prerequisites and qualification requirements remain applicable.
- No duplicate grants or unrestricted maximum skill ratings.
- No automatic competency acquisition through an experience label.
- No second creation budget for existing characters.
- Subsequent advancement follows the normal Foundation rules.
- Pregenerated characters use the same validation requirements.
- Numerical budgets require separate approval and balance verification.

This would be particularly useful for one-shots, experienced-character campaigns, replacement characters and games where the narrative assumes an established professional background.

We would gain flexibility without introducing a level-based progression system.

**Owner response:** b

### Implementation boundary

F07/F07.1/F07.2, existing skills, competency prerequisites, advancement and profile validation remain authoritative. The four names are illustrative, not mandatory presets. No new budgets or grants approved.

## RD-011 — R42 — Action Timing and Reactions

**Disposition:** Owner-approved controlled action economy exceptions; implementation reconciliation and balance verification pending.

This decision is particularly important before we develop magic, extraordinary abilities, cybernetics and other modules that may interact with combat timing.

### Existing Foundation mechanics

I've checked F11 Time and Actions and F12 Combat. Our current action economy establishes:

| Action | Allowance per round |
| --- | --- |
| Main action | 1 |
| Movement allowance | 1 |
| Reaction | 1 |
| Incidental activity | Limited by feasibility |
| Round duration | 6 seconds |

A main action can become a second movement allowance, but cannot become an additional reaction. Unused actions cannot be banked.

We also have provisional advanced rules for Ready and Delay, so there is no need to reinvent those procedures.

### Available approaches

| Option | Design approach |
| --- | --- |
| A — Strict universal action economy | Every ability and module must operate within the existing action allowances without exception. |
| B — Controlled action economy exceptions | Preserve the universal action economy while allowing explicitly approved, narrowly defined exceptions. |
| C — Expanded action economy | Introduce additional action categories, bonus actions and more extensive reaction opportunities. |

**My recommendation is B — Controlled action economy exceptions.**

The existing action economy is straightforward enough for paper play. However, future modules may legitimately need to represent extraordinary speed, supernatural reflexes, protective abilities or technological enhancements.

We should accommodate those possibilities without expanding the action economy for everyone.

### Recommended governing rules

- F11 remains the authoritative owner of action timing and allowances.
- Existing action budgets remain the universal default.
- Every ability specifies its activation timing and action cost using the R51 ability specification standard.
- Additional actions or reactions require explicit mechanical approval.
- Reactive abilities must define their qualifying trigger.
- Triggered effects do not automatically grant additional actions.
- Interruptions must establish when they occur relative to the triggering event.
- Incidental activities cannot circumvent ordinary action costs.
- Reactions cannot recursively generate unlimited reactions.
- Sustained effects must specify their maintenance requirements.
- Action economy exceptions must define their restrictions, interactions and duration.
- No additional universal action categories, mandatory trackers or dice.
- Theater of the mind remains the standard.
- Existing Ready and Delay procedures retain their current provisional status.
- Exceptions require balance verification before adoption.

### Illustrative applications

These examples are not proposed abilities or approved mechanics.

| Ability | Potential integration |
| --- | --- |
| Magical shield | Uses the existing reaction allowance. |
| Sustained spell | Specifies maintenance requirements. |
| Enhanced reflexes | May introduce a narrowly restricted reaction exception. |
| Supernatural speed | May modify movement or provide an explicitly limited action exception. |
| Protective guardian | Responds to a defined trigger using an authorized reaction. |
| Automatic protective field | Resolves a defined triggered effect without granting another action. |

This gives us considerable design flexibility while protecting one of the most important foundations of combat balance.

**Owner response:** b

### Implementation boundary

No new action allowance, ability, reaction trigger or numerical exception is approved. F11/F12 and R51 remain the integration authorities. Preserve provisional status of Ready and Delay.

## RD-012 — R52 — Extraordinary Ability Balance

**Disposition:** Owner-approved Option B — Contextual balance.

This will establish the governing design principles for balancing extraordinary abilities across the Foundation, including:

- Magic and spellcasting.
- Psychic and psionic abilities.
- Supernatural species capabilities.
- Cybernetics and body augmentation.
- Advanced technological equipment.
- Divine abilities.
- Transformation and summoning.

I want to establish a common balance philosophy before we develop those individual modules.

### Available approaches

| Option | Design approach |
| --- | --- |
| A — Numerical equivalence | Extraordinary abilities must provide approximately equivalent benefits for equivalent costs. |
| B — Contextual balance | Balance abilities through their overall utility, requirements, costs, limitations, risks and counterplay. |
| C — Independent module balance | Each extraordinary ability system establishes its own balance standards without a shared Foundation framework. |

**My recommendation is B — Contextual balance.**

A healing spell, cybernetic arm and psychic perception ability accomplish fundamentally different things. Attempting to make them numerically equivalent would introduce unnecessary complexity and potentially undermine their identities.

However, they should all be evaluated using the same governing principles.

### Universal balance framework

I recommend twelve evaluation dimensions.

| Dimension | Evaluation |
| --- | --- |
| Access | Who can acquire the ability? |
| Investment | What training, advancement or acquisition is required? |
| Effectiveness | How reliably does it accomplish its purpose? |
| Magnitude | How substantial is its effect? |
| Versatility | How many different problems can it solve? |
| Action economy | What actions and time does it require? |
| Resource cost | What must be expended? |
| Sustainability | How frequently can it be used? |
| Risk | What adverse consequences can arise? |
| Restrictions | Under what circumstances is it unavailable? |
| Counterplay | How can opposition resist, mitigate or prevent it? |
| Opportunity cost | What alternatives must the character sacrifice? |

These are development evaluation criteria, not twelve additional statistics on a character sheet.

### Illustrative comparison

Three abilities, different balance mechanisms:

**Magical healing**

Restores another character's physical condition.

May be constrained by magical resources, training, casting time and treatment limitations.

**Cybernetic strength**

Provides enhanced physical capability.

May be constrained by installation, compatibility, maintenance and equipment condition.

**Psychic perception**

Provides access to otherwise unavailable information.

May be constrained by range, uncertainty, resistance and mental exertion.

None of these illustrative limitations establish approved mechanics. They demonstrate how different abilities can remain balanced without using identical resource systems.

### Recommended governing restrictions

- Ordinary characters must remain meaningful contributors.
- Extraordinary abilities must not automatically invalidate ordinary skills or competencies.
- Greater power may require greater investment, restrictions or meaningful trade-offs.
- Resource costs must be relevant to actual gameplay.
- Passive abilities require balance evaluation just as active abilities do.
- Ability combinations must be evaluated for unintended cumulative effects.
- No unrestricted action generation or resource recovery loops.
- Counterplay must be appropriate to the ability and setting.
- No mandatory universal extraordinary ability resource pool.
- No automatic character-level scaling.
- Balance must account for noncombat utility as well as combat effectiveness.
- Games may establish different power expectations through approved profiles.
- Numerical calibration and playtesting remain mandatory before final mechanical acceptance.

This provides a common development standard without forcing magic, technology and supernatural abilities to behave identically.

**Owner response:** b. carry on with the recommendations for the remaining

### Delegated decision boundary

The following five entries are newly authored detailed design recommendations under the owner's explicit delegation, not verbatim transcripts of earlier discussions. They establish design direction only. No authoritative mechanical implementation, numerical calibration, new ability catalogue or setting canon is authorized. Existing approved rules control until the applicable expansion package is reconciled, approved and implemented. Review against the full current baseline remains required.

## RD-013 — R53 — Configurable Magic Paradigms

**Disposition:** Adopt shared magical architecture with independently selectable paradigms; FEX-05–11 development dependency.

### Purpose and alternatives

A universal fixed spell list and resource model would impose setting assumptions on games that may have no magic or very different magical traditions. Fully independent engines would duplicate resolution, time, learning and effect handling. The recommended middle approach uses a shared effect contract and existing Foundation mechanics while allowing distinct acquisition, casting, limitations and fictional permissions.

### Design specification

1. Magic is optional. A game with no magical module has no magical character fields, resources, checks or additional GM obligations.
2. A game profile identifies which magical paradigms exist, who may access them, and which effects are permitted. The Foundation defines interfaces, not cosmology, schools, deities or setting-specific spells.
3. Illustrative paradigms include learned/formulaic casting, innate expression, granted or covenant-based power, ritual practice and improvisational magic. These are examples, not mandatory classes or a closed taxonomy. A game may combine them or define another approved paradigm.
4. Each paradigm specifies its fictional permission, acquisition route, applicable skills and competencies, prerequisites, learning and advancement, available effect categories, casting procedure, costs, recovery, failure consequences, maintenance, resistance and termination.
5. Learned magic uses existing training and qualification architecture where applicable. Innate access is not automatic mastery; granted access is not automatic competence. Any exception to learning or acquisition must be explicitly specified.
6. An effect uses the R51 authoritative ability specification, including action timing, target, range, area, duration, outcome, interactions and dependencies. A paradigm can supply common defaults by reference, without duplicating them in every ability.
7. Routine, impossible and uncertain magical tasks use the ordinary Foundation resolution distinctions. Where uncertainty requires a check, use the existing D100 framework unless an explicitly approved exception applies. Do not require an extra casting roll solely because an effect is magical.
8. Magical resource arrangements may be fixed pools, consumable materials, charges, time, fatigue, obligations or another approved limitation. None is a mandatory universal mana system. Resource tracking must be proportionate under DP07 and may reuse RDA only where appropriate.
9. Rituals, enchantment, sustained effects, counteracting, summoning and transformation reference their own approved procedures when selected. Their availability does not follow automatically from enabling basic spellcasting.
10. Multiple paradigms may coexist. Define whether they share skills, training credit, resource pools, effect compatibility or access restrictions. Never assume that two paradigms grant duplicate bonuses, interchangeable resources or free cross-training.
11. Improvisational magic, if selected, requires a bounded effect permission and cost procedure before play; it is not permission to invent unlimited effects during resolution. Explicit spells and improvisation may share effect contracts.
12. Balance each paradigm using R52, including noncombat utility, recovery, action economy and opportunity cost. The ordinary character remains a meaningful contributor.

### Paper play and examples

Record only the selected paradigm, applicable skills, available abilities and actual resources or restrictions on a character's sheet. Common rules belong in a single reference; an ability card is optional Phase 4 material. A learned ward and a granted ward may use the same defensive reaction and duration while having different acquisition and costs. An innate flame effect does not automatically confer fire resistance. A ritual requiring hours uses F11 and applicable extended-work rules rather than repeated combat rounds. These are illustrative, not approved spells.

### Verification and boundaries

Test a no-magic profile, a single paradigm, multiple paradigms with shared and separate resources, unauthorized effects, interrupted casting, cross-training, stacking, and the absence of extra bookkeeping for nonusers. Specific magical skills, costs, spell lists, acquisition rates, effect magnitudes and cosmologies remain deferred to FEX development and owner approval.

## RD-014 — R55 — Counteracting Effects

**Disposition:** Adopt compatibility-first, competence-based counteracting with explicitly defined effect potency; FEX-11 dependency.

### Purpose and alternatives

A single universal dispel roll against every effect would ignore differences between a spell, a poison, a machine and a physical barrier. A separate counteracting engine for each source would duplicate ordinary resolution. Use a shared decision procedure with effect-specific eligibility and resistance.

### Design specification

1. Counteracting means an authorized attempt to prevent, interrupt, suppress, remove or neutralize an effect. These outcomes are distinct: interruption prevents completion, suppression temporarily disables operation, removal ends an existing effect, and neutralization addresses its active cause where the effect permits.
2. An effect's R51 record identifies whether it can be counteracted, by what methods, at which stages, with what prerequisites, and what successful or unsuccessful counteraction does.
3. Establish compatibility before rolling. A mundane tool may interrupt a physical source but cannot automatically dispel a supernatural effect. A magical countermeasure does not automatically neutralize technology or poison.
4. Operator competence is the relevant skill, competency and applicable ordinary modifiers. Effect potency is the resistance or magnitude of the effect as defined by its approved specification. They are not interchangeable and do not create an automatic extra attribute or universal potency statistic.
5. If counteraction is routine and feasible, resolve it without a roll. If impossible, no roll. If uncertain, use ordinary D100 resolution. Active opposition uses the existing opposed procedure when the effect authorizes it; passive resistance uses the specified difficulty or other approved existing resistance procedure.
6. A source's competence is not automatically rolled again after an effect has been established. Use the effect's recorded resistance or authorized active maintenance defense. Do not count the same source competence as both an opposing check and a duplicate difficulty penalty.
7. Declare the target, intended outcome, method, timing, action cost and foreseeable consequences before resolving. Reactive counteraction consumes the authorized reaction; a main-action countermeasure does not become a free interrupt. R42 governs exceptions.
8. Resolve a successful counteraction according to the effect's outcome contract. Suppression retains the original duration unless expressly stated otherwise; it does not automatically pause time, refund resources or reset maintenance. Removal does not automatically reverse harm or other completed consequences.
9. A failed attempt consumes applicable time and resources; additional consequences require the ordinary resolution rules or an explicit effect contract. Repeated attempts require changed circumstances or authorized retry costs. No unlimited rerolls.
10. Multiple effects on a target remain distinct. Counteracting one does not remove unrelated conditions or sources. An area countermeasure may affect multiple compatible effects only when expressly defined.
11. A continuing physical cause, sustained effect or bound entity may require source removal rather than a check against its consequence. Existing treatment, repair, hazard mitigation and interruption rules remain authoritative.
12. No universal counterspell resource, potency ladder, automatic cancellation hierarchy or new dice system is adopted.

### Examples and verification

An active defensive ward may be interrupted during casting only by an eligible reaction. A completed ward might be suppressed by an authorized countermeasure, then resume for its remaining duration. Disconnecting power from a device stops operation only if its design permits; it does not undo prior damage. Treating poison follows F13/F20A rather than a generic magical dispel unless an approved ability specifically provides that treatment.

Verify incompatible methods, routine source removal, active opposed checks and ties, passive resistance, reaction exhaustion, multiple effects, suppression expiry, interrupted maintenance, completed harm, and retries. Numerical potency, resistance thresholds, costs and timing exceptions require FEX-11 approval.

## RD-015 — R56 — Summoning and Binding

**Disposition:** Adopt a shared entity lifecycle with distinct autonomy, control and persistence contracts; FEX-12 dependency.

### Purpose

Summoning creates or establishes an entity's presence; binding establishes an authorized constraint, obligation or control relationship. Neither automatically implies the other. A summoned ally may remain autonomous; a bound entity may already exist. Use the existing NPC, follower, action, resource and effect architecture rather than a separate universal minion engine.

### Design specification

1. Define the entity's identity or category, source, arrival method, location, feasible environment, duration, access prerequisites and resource costs. Distinguish calling an existing entity, manifesting a temporary entity and creating a persistent entity where a game supports those concepts.
2. Establish arrival success and failure under the R51 effect contract. An unsuccessful summoning does not automatically create a hostile entity or other complication unless specified.
3. Specify autonomy separately from control. Illustrative modes are independent cooperation, negotiated obligation, limited directed service and explicitly constrained control. These are descriptive design options, not universal states or mandatory categories.
4. Specify what commands are permitted, who may issue them, communication requirements, range, timing, conflicting instructions, refusal conditions and the consequences of lost contact. A summoned entity is not automatically omniscient or obedient.
5. Use existing NPC record tiers and group procedures (R43–45) where appropriate. Record identity, capabilities, condition, relevant resources, objective, control relationship and duration once. Use full records only where justified.
6. Each entity uses the applicable approved action economy. A summoner does not gain extra personal actions merely because another entity exists. Commanding, coordinating and controlling multiple entities must have explicitly defined costs or limitations where required. No unlimited free attacks or recursive summoning chains.
7. Specify whether the entity acts independently, on its own initiative or through an approved controlled procedure. Do not assume a free turn, shared reaction, or automatic initiative exception.
8. Distinguish one-time summoning costs, maintenance, binding costs and entity operating resources. Use existing time and resource procedures. Specify when upkeep is due, what happens when it is missed, and whether interruption ends control, presence or both.
9. Binding specifies scope, duration, obligations, restrictions, resistance, release conditions and whether consent or negotiation is required by the game. It does not automatically erase identity, knowledge, motivation or agency.
10. Persistence is explicit: temporary presence expires under its contract; persistent entities continue to exist according to their established nature. Ending control is not necessarily dismissal. Dismissal is not necessarily destruction.
11. Termination must address voluntary dismissal, duration expiry, failed maintenance, summoner incapacitation, loss of binding, entity incapacitation or destruction, and applicable counteraction. Resolve each under the effect contract rather than assuming a single outcome.
12. Specify what happens to equipment, carried objects, injuries, resources and obligations on departure or return. No automatic duplication, free resupply, healing or removal of persistent consequences through repeated summoning.
13. Existing follower/hireling, faction and morale rules apply when relevant to an autonomous or negotiated relationship; they are not automatically imposed on a mindless temporary manifestation.
14. Apply R52 to the total contribution of the entity, its duration, independent actions, utility, command burden and repeatability. Multiple-entity limits and costs require explicit calibration.

### Paper play and examples

A temporary guardian may have a compact NPC record and a single duration reference. An independent summoned guide may negotiate service and retain its own objectives. A binding might end while the entity remains present. These examples define no actual entities or powers. A group of interchangeable manifestations may use an approved collective record only if individual exceptions and resources remain traceable.

### Verification and boundaries

Test failed arrival, incompatible environment, autonomous refusal, conflicting commands, exhausted actions, multiple entities, recursive summoning attempts, upkeep interruption, loss of controller, dismissal versus release, persistent injury and equipment transfer. Specific summoning methods, entity statistics, control limits, duration, upkeep, consent rules and binding resistance remain for game profiles and FEX-12 approval. No universal entity catalogue or new action allowance is established.

## RD-016 — R57 — Transformation

**Disposition:** Adopt explicit capability substitution and continuous character state; FEX-13 dependency.

### Purpose

Transformation changes a character's form or functional capabilities without automatically creating a new character or resetting their history. A universal replacement sheet or blanket attribute swap would create duplication and exploit risks. Use an approved form specification and preserve the existing character record.

### Design specification

1. Define the transformation's source, prerequisites, eligible forms, activation, action and resource costs, duration, maintenance, interruption and reversion under R51.
2. Each form identifies retained, replaced, unavailable and newly granted capabilities. Do not assume all transformations alter every attribute, skill, sense or movement mode.
3. Preserve identity, memories, learned knowledge, relationships, advancement and qualifications unless a specific approved effect changes them. A retained competency does not guarantee physical ability to perform its task.
4. Physical attributes, senses, movement, natural attacks, size, manipulation, speech, respiration and other physiology change only as the form specifies. Derived values follow the authorized effective attributes and applicable existing formulas. Do not add both replaced and replacement values.
5. Distinguish form-specific capabilities from learned competence. A form may provide wings without granting trained aerial expertise. Existing skills apply where feasible; any granted competency or substitute resolution must be explicit.
6. Equipment disposition is defined: retained and usable, retained but unusable, removed, stored or otherwise handled by an approved effect. No duplicate equipment, automatic resizing or free retrieval without authorization. Track actual possession once.
7. Maintain injury, Health, Stamina, stress, conditions, resource expenditure and ongoing effects through transformation and reversion. A changed maximum does not automatically refill a resource. Existing clamp and recovery rules remain authoritative where applicable.
8. If physiology changes make a condition irrelevant, distinguish temporary nonapplication from removal. A condition resumes when applicable unless actually resolved. A form-specific immunity does not automatically cure an existing injury or disease.
9. Where forms use materially different Health or resource architectures, require an explicit continuity mapping before adoption. Do not invent a universal conversion ratio or assume separate refillable pools.
10. Specify whether an effect can be sustained, suppressed, counteracted or interrupted, and what occurs on incapacitation or death. Reversion does not automatically restore consciousness, stabilize injury or prevent mortality.
11. Reversion requires a feasible location and defined handling of environmental incompatibility, occupied space and equipment. Use theater-of-the-mind positioning; no mandatory grid. Resolve consequences through existing hazard and injury procedures where applicable.
12. Multiple transformations require explicit compatibility, precedence and termination rules. No stacking of mutually exclusive forms, repeated activation for resource gain, or indefinite duration extension unless approved.
13. Use existing F11 timing, F13/F14 state, F17 equipment, F19/F20 environment, R42 actions and R55 counteracting. FEX-02–04 and FEX-17 own applicable physiology, size and resistance interfaces.
14. Balance the complete capability package using R52, including mobility, infiltration, social access, utility, combat, duration, recovery and opportunity cost.

### Paper play and examples

Use a compact form reference containing only changed capabilities and applicable limitations; the original sheet remains authoritative for retained state. A flying form may replace movement and manipulation but retain learned knowledge. An injured character does not heal merely by changing form and reverting. A form unable to use a carried tool does not gain a duplicate tool on return. These are illustrative, not approved forms.

### Verification and boundaries

Test repeated transformation/reversion at reduced Health and Stamina, changed maxima, ongoing injury and disease, equipment retention, incompatible forms, interrupted maintenance, forced reversion, environmental exposure, unavailable manipulation and multiple effects. Specific form statistics, injury mapping across incompatible physiologies, duration, costs and exceptional recovery require FEX-13 approval.

## RD-017 — R83 — Optional Retrospective Preparation

**Disposition:** Adopt a narrowly bounded, opt-in retrospective preparation procedure; disabled by default.

### Purpose and alternatives

Strict prospective planning is suitable for survival and logistics-focused games but can bog down a session when players must enumerate every ordinary precaution. Unrestricted flashbacks can erase scarcity, contradict established events or remove consequences. The recommended approach permits plausible previously unrecorded preparation only where the campaign explicitly enables it.

### Design specification

1. Select the option at Session Zero using the existing campaign configuration. It is off by default. A game may exclude it entirely or limit it to particular campaign styles.
2. Retrospective preparation establishes an earlier plausible action that has not already been resolved or contradicted. It does not rewrite history, reverse a failed check, undo injury, erase a consumed resource or change an established fact.
3. A player states what was prepared, when, by whom, with what means, and why it was feasible at the time. The GM checks established knowledge, opportunity, location, time, equipment, resources, skills and access.
4. No preparation may depend on information the character did not possess or could not reasonably anticipate at the earlier time. Ordinary precautions may be plausible without specific foreknowledge.
5. Known inventory, stock, resource depletion, availability, ownership and prior transactions remain authoritative. Do not retrospectively create unavailable items, duplicate assets or spend resources already committed elsewhere.
6. The earlier action must fit the actual campaign clock and existing exclusive-work restrictions. It cannot insert hours of labor into a period already occupied by incompatible activity or advance the current clock a second time.
7. Resolve routine feasible preparation without a roll; impossible or contradictory preparation is denied. Uncertain preparation uses the ordinary relevant D100 check, prerequisites, time and costs. No dedicated flashback currency or automatic success.
8. Apply actual costs and consequences once. Where the earlier action would have changed already resolved events or required unresolved intermediate consequences, do not use retrospective preparation to bypass them. Use prospective play or an existing continuity correction process instead.
9. Preparation does not grant extra current-turn actions, movement or reactions. Using the prepared item or arrangement still follows its ordinary action cost.
10. The option cannot bypass training, crafting labor, travel, mandatory assessments, binding agreements, social consent or established scarcity. A claim that another person agreed to help requires established agreement or an authorized resolution that does not contradict prior events.
11. GM adjudication must be consistent and explain the reason for rejection. The option is not a means to penalize players for failing to predict every eventuality.
12. Record only the resulting actual item, expenditure, arrangement or relevant historical fact in its existing record. No separate flashback ledger or mandatory tracker.
13. The procedure does not authorize retrospective changes to campaign canon or GM-classified information. Existing established facts remain controlling.

### Examples

An investigator may have made a routine copy of a document they previously possessed, if access, time and materials were available and no established event contradicts it. A traveler cannot retrospectively purchase water from a settlement known to have none, or claim a supply already consumed. A character cannot retrospectively spend a reaction to prevent an injury that has already resolved. A party may establish an ordinary prior meeting arrangement only if the participants, communication and opportunity were plausible. These are examples, not automatic entitlements.

### Verification and boundaries

Test a disabled profile, plausible routine preparation, uncertain preparation, contradictory inventory, elapsed-time overlap, unavailable knowledge, previously failed action, already resolved harm, social consent, scarcity, and duplicate expenditure. Reconcile with F07, F11, F17, F24, F26, GM-16, RDA and UPT before implementation. No new currency, numerical limit or universal flashback subsystem is approved.

## RD-018 — R40 — Genre-specific Availability

**Disposition:** Adopt profile-controlled availability; FEX-01 dependency. Design direction approved under owner delegation; implementation deferred.

### Design specification

1. The Foundation is the universal master; a game selects applicable modules and catalogue entries through an approved profile. Excluding a module does not delete its Foundation source or require a separate rules engine.
2. Distinguish module enablement, catalogue inclusion, character eligibility, fictional access and current stock. A technology can exist in a setting without being available to a particular character or settlement. RDA governs actual scarcity, not whether a technology exists.
3. Each profile identifies Foundation version, enabled modules, dependencies, applicable skills and competencies, species, occupations, abilities, equipment and technology catalogues, approved configuration values and exceptions. Reuse existing stable identifiers and profile interfaces; do not create a competing registry.
4. Dependencies must resolve before a module is enabled. If an included ability requires an excluded skill, resource or module, explicitly provide an approved alternative or exclude the ability. Never silently grant competence or substitute an unrelated mechanic.
5. Disabled modules impose no mandatory fields, rolls, resource tracking or reference materials on players. Preserve existing core attribute and resolution architecture.
6. Character creation and advancement validate against the applicable profile and actual prerequisites. An unavailable entry cannot be acquired merely because it exists in the master catalogue.
7. Profile changes during a campaign preserve actual character history, earned qualifications, possessions and ongoing effects. Distinguish retained knowledge from present feasibility. No second creation budget, automatic loss of earned competence or free adaptation.
8. Game-specific additions use the Integration Guide reuse hierarchy and stable references. Universal changes require owner approval; game-specific content remains outside the authoritative universal catalogue unless deliberately adopted.
9. Record approved profile version and changes once. Player-facing references expose applicable options, not the entire master catalogue.

### Examples and verification

A contemporary nonmagical game excludes spellcasting and mana fields. A fantasy game includes magical abilities but excludes modern electronics. A disrupted modern setting may retain knowledge of advanced technology while restricting stock and operating supplies. These examples do not establish new setting canon.

Verify disabled-module isolation, missing dependencies, excluded acquisition, retained qualifications after transitions, catalogue identifiers, stock versus existence, profile versioning and printable sheet selection. FEX-01 owns implementation; no new catalogue entries or profile values approved here.

## RD-019 — R59 — Ability Access and Restrictions

**Disposition:** Adopt explicit eligibility and activation gates using R51; FEX-05 dependency.

### Design specification

1. Distinguish existence in the game profile, eligibility to acquire, actual acquisition, permission to activate and feasibility of the intended effect. Meeting one gate does not satisfy the others.
2. Each ability identifies its acquisition route, required skills or competencies, training, species or physiology, equipment, affiliation, permission or other applicable prerequisites. Unused fields are marked inapplicable in development records, omitted from compact player references.
3. Use existing character creation and advancement budgets, grant validation and training procedures. A class, species, occupation or affiliation provides only explicitly authorized grants; no implied competence.
4. Distinguish permanent acquisition prerequisites from continuing activation requirements. Losing access to a required tool may prevent use without deleting learned knowledge. A revoked grant or conditional power follows its explicit termination contract.
5. Activation validates awareness, action availability, resources, target, range, environmental conditions and other restrictions before resolution. Impossible actions do not become possible through a roll.
6. Specify whether a restriction applies to acquisition, activation, maintenance, target eligibility or effect operation. Do not duplicate the same limitation at several stages unless distinct consequences are justified.
7. Shared prerequisites and defaults may be referenced from the owning module. Exceptions must identify the rule overridden, scope, precedence and duration.
8. Cross-module access does not imply interchangeable resources, automatic cross-training, stacking or permission to ignore another module's limitations. R52 contextual balance and R42 action economy govern.
9. Preserve actual character state when eligibility changes. Temporary inability to activate is not automatic loss of an acquired ability. Recovery of access does not refund resources or reset duration.
10. Record acquisition and ongoing restrictions once on the character or relevant asset record. No separate universal eligibility score, permission currency or mandatory tracker.

### Examples and verification

A learned spell may require training to acquire and a focus to activate; losing the focus does not erase the training. A cybernetic ability may require compatible installed equipment and operating power. A species capability may be inherent without conferring every related learned skill.

Verify unauthorized grants, lost prerequisites, disabled modules, temporary restrictions, restored access, resource insufficiency, cross-module stacking and duplicate acquisition. Specific prerequisites, costs and grants remain for FEX-05 and applicable game approval.

## RD-020 — R54 — Collaborative Rituals

**Disposition:** Adopt a shared ritual contract using F11, UPT, existing assistance and R51; FEX-09 dependency.

### Design specification

1. A ritual is an effect with defined preparation, performance and completion requirements. It may be solitary or collaborative. Rituals are optional and do not automatically accompany every magical paradigm.
2. Specify purpose, permitted effect, lead practitioner requirements, assistant eligibility, participant roles, location, materials, tools, preparation, duration, intervals, costs, resolution, interruption, completion and consequences.
3. The lead practitioner owns the primary resolution unless the ritual explicitly requires distinct qualified tasks. Ordinary assistance uses existing R02 limits and eligibility; additional participants do not automatically provide cumulative bonuses.
4. Independent parallel work is permitted only when the ritual contains genuinely divisible tasks and sufficient resources and capacity. Use UPT's shared progress rules where applicable; no double contribution for one interval or participant.
5. Fixed required preparation, labor, materials, mandatory checks and qualifications remain mandatory. A progress tracker cannot bypass minimum elapsed time or substitute for required inputs.
6. Simple rituals use one ordinary resolution or routine completion where appropriate. Extended uncertain work uses existing UPT sizes, intervals and progress awards. Add a separate danger tracker only when a genuinely independent developing threat warrants one.
7. Reserve and consume resources at explicitly defined boundaries. Distinguish reusable tools, committed materials, consumed components and ongoing upkeep. Failed or interrupted work does not automatically refund or consume every resource; use the ritual contract and actual events.
8. F11 governs elapsed time and exclusive activity. Participants cannot receive simultaneous credit for incompatible work. Record actual attendance and meaningful contributions only when required.
9. Specify consequences of missing participants, loss of lead, environmental change, interruption and failed checks. Suspend or terminate according to the contract; preserve eligible completed work unless an established cause removes it.
10. Replacement practitioners must meet requirements and be able to continue the established work. No automatic restart, free completion or transfer of competence.
11. Completion occurs when all specified prerequisites and work are satisfied. UPT completion does not require an additional generic success roll; a distinct final check is permitted only if the approved ritual explicitly establishes a separate consequential task.
12. Apply the resulting effect once, using R51 duration, maintenance and termination. Do not award duplicate training or advancement credit.
13. Balance total participant effort, time, resources, effect magnitude, reliability and counterplay under R52. No mandatory ritual dice, ritual currency or universal backlash table.

### Examples and verification

A prepared ward may require one qualified lead and materials; eligible helpers assist under R02. A large ceremony may involve independent preparation tasks followed by a fixed performance interval. A threatened ceremony may use an independent danger tracker if opposition develops while work proceeds. None establishes an actual spell or numerical cost.

Verify solo and group work, helper limits, parallel tasks, required time, missing materials, interruption, replacement lead, resource accounting, completion and independent danger. Specific ritual designs and any specialized participation exceptions require FEX-09 approval.

## RD-021 — R58 — Maintenance and Interruption

**Disposition:** Adopt explicit effect lifecycle and existing time/action/resource interfaces; FEX-11 dependency.

### Design specification

1. Distinguish preparation, activation, effect onset, active duration, maintenance, suspension, termination and recovery. An ability need not use every stage.
2. Specify whether an effect is instantaneous, persists independently, requires continuous maintenance or operates until a defined event. These are descriptive contracts, not new action categories.
3. Define maintenance actor, required attention, action cost, resources, interval, range, equipment and other continuing prerequisites. A persistent effect does not automatically require maintenance.
4. F11 owns elapsed time and event boundaries; R42 owns action allowances. Maintenance cannot grant free actions or overlap incompatible exclusive activities.
5. Charge upkeep once at its defined boundary. Do not charge the same resource both as activation and maintenance unless both are explicitly distinct costs. No universal concentration pool or maintenance roll.
6. Define interruption triggers and whether they suspend operation, end maintenance, terminate the effect or prevent completion. Injury or distraction does not automatically interrupt every ability; use its explicit requirements and existing conditions.
7. When a maintenance check is genuinely required, use existing D100 resolution and applicable consequences. Routine maintenance does not require repetitive checks merely because time passes.
8. Suspended effects retain their recorded state and original expiry unless the contract explicitly pauses duration. Resumption must satisfy prerequisites and costs. No automatic reset or extension.
9. Specify effects of incapacitation, unconsciousness, loss of equipment, range separation, resource depletion, counteraction and voluntary cessation where relevant.
10. Multiple sustained effects require explicit compatibility and capacity rules; do not assume unlimited simultaneous maintenance or introduce a universal numerical limit without approval.
11. Termination removes only the continuing effect and its authorized modifiers. Completed harm, expenditure, obligations and independent consequences persist. Recovery or cooldown is distinct and must be specified if applicable.
12. Record start, expiry, next meaningful upkeep and current state only when needed. Reference the existing campaign clock or encounter round; no duplicate countdown for the same effect.

### Examples and verification

An instantaneous effect has no upkeep. A powered field may persist while its device has power. A sustained spell may end when its practitioner cannot meet a defined requirement. Suppression under R55 does not automatically undo prior consequences.

Verify activation versus upkeep, missed boundaries, concurrent effects, interruption, resumption, expiry, counteraction, incapacitation and duplicate charges. FEX-11 must approve any new maintenance limits, numerical costs or specialized concentration rules.

## RD-022 — R62 — Operator versus Equipment Resources

**Disposition:** Adopt distinct resource ownership and causal consumption; FEX-18–24 dependency.

### Design specification

1. Distinguish operator resources (personal endurance, stress or approved ability resources) from equipment resources (fuel, ammunition, charges, power, consumables and operating capacity).
2. A device may require both operator capability and its own operating resources. A successful operator check does not supply missing fuel or charges; a fully powered device does not confer training.
3. Each operating procedure identifies the actual resource owner, consumption trigger, quantity or approved abstract check, replenishment method and depletion consequence.
4. Use F17 inventory and RDA exact, fixed or abstract tracking as appropriate. Known quantities remain authoritative; no duplicate depletion check for the same consumption.
5. Shared power or fuel is recorded once at the supplying asset. Multiple devices draw from that source under its actual capacity and approved consumption rules; do not create duplicate copies of the reserve.
6. Multiple operators do not multiply device consumption unless their actual use causes additional consumption. One operator using several devices pays only distinct applicable personal costs.
7. Separate resource depletion from equipment condition, compatibility, maintenance and damage. A depleted device is not automatically broken; a damaged device is not automatically empty.
8. Distinguish device operating capacity from operator action capacity. Automation, assistance and remote operation require explicit procedures; no free extra actions or automatic skill substitution.
9. Replenishment, repair, replacement and transfer use existing inventory and crafting/repair procedures. Resource conversion or recharge requires a defined source and cost; no self-sustaining loops or automatic refill on transfer.
10. Record ownership, current quantity or die stage, condition and relevant dependencies on the actual asset or character record. No universal technology resource pool.
11. Define consequences when one prerequisite fails while others remain available. An operator may remain capable while equipment is disabled; a functioning autonomous device may continue only under its approved autonomy contract.
12. Evaluate combined operator and device contributions under R52 and action exceptions under R42.

### Examples and verification

A vehicle consumes its own fuel while its driver uses the applicable operation skill. A powered prosthesis may require compatible installation and a charge reserve distinct from personal Stamina. A shared generator supplies several devices from one actual reserve. These are interface examples, not new equipment rules.

Verify empty device, exhausted operator, shared reserve, multiple operators, transfers, recharge, damage without depletion, depletion without damage, automation and duplicate costs. FEX-18–24 own device-specific values and exceptions.

## RD-023 — R38 — Relationships and Obligations

**Disposition:** Adopt distinct descriptive relationship dimensions and existing social resolution; FEX-34 dependency.

### Design specification

1. Preserve existing character identity, affiliations, relationships, faction standing and obligations. A personal relationship is not identical to faction reputation or legal authority.
2. A significant connection may record identity, nature of relationship, strength or closeness, allegiance, actual capabilities and access, responsibilities, outstanding obligations and relevant history. Record only dimensions that matter in play.
3. Closeness does not guarantee loyalty, loyalty does not guarantee competence, and usefulness does not establish affection. Authority and willingness are distinct. No universal relationship bonus or numerical relationship score is introduced.
4. Distinguish mutual agreements, unilateral expectations, legal duties, employment, debts, favors and coercive constraints. Record the actual terms and relevant consequences, not merely a generic obligation label.
5. A connection grants only established access, assistance or permission. Resolve uncertain requests through existing social procedures, considering motivation, willingness, capacity, authority, evidence, leverage and alternatives. Routine agreements need no roll; impossible requests remain impossible.
6. No automatic success, free resources or compelled service through a relationship label. Existing hireling compensation, faction rules, ownership and actual availability remain controlling.
7. Change relationships and obligations when meaningful events justify it: fulfilled promises, betrayal, assistance, changed interests, loss, negotiation or other established causes. No compulsory weekly relationship checks or automatic deterioration.
8. Record reciprocal or shared obligations once with references from affected characters where useful. Separate personal and faction consequences; do not double count one event as duplicate modifiers.
9. Respect player agency and agreed campaign boundaries. A social relationship does not authorize overriding a player character's decisions.
10. Significant connections may be established at creation or developed through play under approved game procedures. No new creation budget, free contact grant or mandatory relationship quota.
11. Use compact narrative records for minor connections and fuller records only for consequential persistent relationships. Existing NPC record tiers apply where relevant.

### Examples and verification

A trusted friend may lack the resources to help. A paid specialist may provide reliable service without personal affection. A faction officer may have authority but refuse a request outside their remit. A fulfilled debt ends that obligation without automatically changing every other relationship.

Verify personal versus faction standing, willingness versus capacity, reciprocal obligations, changed allegiance, compensation, unavailable resources, duplicate benefits and player agency. FEX-34 owns any numerical ratings, creation grants or specialized connection procedures.

## RD-024 — R67 — Transport and Mount Records

**Disposition:** Adopt modular asset records extending F17/F19/F19E and applicable combat, animal and repair rules; FEX-25–30 dependencies.

### Design specification

1. Use one authoritative record for each significant vehicle, vessel, mount or transport asset. Interchangeable minor assets may use a group record where actual condition, capacity and exceptions remain traceable.
2. Common record fields: identity, category, ownership/access, location, operating environment, movement capability, carrying capacity, operating requirements, personnel or rider requirements, applicable skills, condition, resources, maintenance, relevant equipment and restrictions. Include only applicable fields.
3. Movement and journey procedures remain owned by F19/F19E and F11. Record actual elapsed time, route segments and relevant stops; do not require per-distance checks when no meaningful uncertainty exists.
4. Distinguish asset movement capability from operator competence and current environment. A capable vehicle cannot traverse an incompatible environment merely because its operator succeeds.
5. Capacity distinguishes passengers, cargo, crew, supplies and any applicable load restrictions. Actual shared capacity is recorded once. Do not count the same cargo as both carried and stored in a second inventory.
6. Operating requirements identify fuel, power, feed, water, tools, personnel or other relevant inputs. R62 governs resource ownership and RDA governs appropriate tracking. No mandatory fuel-like resource for every mount or transport.
7. Condition, damage, functional failures, exhaustion and maintenance use applicable existing procedures. A living mount uses approved physiology and animal care rules; a machine uses applicable equipment/repair rules. Do not impose one identical Health or repair model on both.
8. Specify operating roles, control transfer and required crew. Multiple personnel do not automatically grant extra vehicle actions. Existing F11/F12/F19E procedures control; specialized crew or large-vessel action exceptions require approval.
9. Record environmental limitations, protection, exposure and emergency procedures appropriate to the asset. Underwater, aerial, extraterrestrial and supernatural travel require their designated approved modules.
10. Equipment and passengers retain their own state. Damage to an asset does not automatically duplicate harm to occupants; resolve applicable existing collision, exposure and consequence procedures.
11. A transport record may reference installed components, shared reserves and crew records rather than reproducing them. Maintenance and repair record actual work once.
12. Use compact mount/vehicle cards for ordinary assets and expanded records for complex vessels only when their operational requirements justify them. Theater of the mind remains standard.

### Examples and verification

A riding animal records rider, load, relevant condition and care needs. A ground vehicle records operator requirements, fuel and Hull where applicable. A large vessel may require distinct crew stations and shared operating reserves. These are record examples, not new movement, damage or crew mechanics.

Verify ownership transfer, capacity, shared cargo, missing operator, exhausted mount, depleted vehicle, damaged components, environmental incompatibility, crew changes and continuity across journeys. FEX-25–30 own specialized values and procedures.

## RD-025 — R50 — Combat Reference Aids

**Disposition:** Adopt compact configurable combat references; Phase 4/R86 dependency.

### Design specification

1. Combat references are derived from authoritative F11/F12/F13 and applicable selected modules. They are not independent rules sources.
2. Provide a concise encounter sequence covering stakes and awareness, initiative, action allowances, movement, attack/defense, harm, conditions, recovery/stabilization and encounter termination. Preserve current approved versus provisional distinctions.
3. Include ordinary D100 outcome and opposed-check reminders, relevant D20 harm procedure, armor handling, modifier order and applicable restrictions. Do not omit critical exceptions that alter outcomes.
4. Present theater-of-the-mind positioning, engagement, range, cover and feasible movement without mandatory maps, grids or miniature measurements.
5. Separate frequently used combat procedures from specialized equipment, vehicles, extraordinary abilities and optional advanced rules. Include specialized sheets only when selected.
6. Provide condition references with actual effect, trigger, duration, termination and stacking rules; do not reduce conditions to names or incomplete penalties.
7. Include meaningful nonlethal outcomes, withdrawal, surrender, morale and stabilization references where applicable. Do not imply combat ends only with death.
8. Use one encounter record for initiative and spent actions/reactions when needed; avoid duplicating character Health, equipment and condition records.
9. Player references omit GM-only material; GM references may include threat, NPC and complication procedures. Distinguish illustrative examples from authoritative rules.
10. Every reference identifies source/version and relevant profile. Update derived references when owning mechanics change; stale aids must not silently override current rules.

### Deliverables and verification

Phase 4 should provide a compact player combat sheet, GM encounter reference, condition reference and optional specialized inserts, with layout determined through actual table use. Test an ordinary attack, opposed defense, no reaction, ties, cover, injury, incapacitation, withdrawal and optional rules against authoritative examples. No new combat mechanics or final layouts approved here.

## RD-026 — R81 — Progressive Onboarding

**Disposition:** Adopt staged learning and introductory play; Phase 4 publication dependency.

### Design specification

1. Introduce only the rules needed for the current activity, while preserving the complete authoritative rules for reference. Learning order does not change mechanical outcomes.
2. Begin with character intent, feasible actions, routine/impossible/uncertain tasks, D100 resolution and relevant character-sheet fields. Introduce D20 procedures when their actual use arises.
3. Follow with core time/action procedures, cooperation, consequences, resources, recovery and other frequently encountered mechanics. Add selected genre modules when relevant.
4. Provide a quick-start route using validated pregenerated characters and an introductory scenario. Offer full creation separately; do not require mastery of the complete catalogue before first play.
5. Teach through worked examples showing declaration, applicable rule, dice, result and recorded consequence. Include failure, partial success where applicable, routine action and impossible action; do not teach only favorable outcomes.
6. Introduce extended tasks, scarcity, detailed downtime and specialized abilities progressively. Do not impose optional complexity on a group that has not selected it.
7. Provide GM guidance on explaining choices and foreseeable risks without revealing GM-only information or prescribing player decisions.
8. Use consistent terminology, sheet labels and source references across quick-start, player handbook, GM manual and aids. Simplified explanations must not invent simplified mechanics.
9. Clearly distinguish an omitted rule from a disabled optional module. If a quick-start uses a deliberately restricted profile, identify it and explain how full play differs.
10. Validate pregenerated characters, example outcomes and introductory scenarios against current approved rules. No special unapproved beginner bonuses, automatic success or alternative advancement.

### Deliverables and verification

Phase 4 should establish a staged learning outline, quick-start reference, validated pregenerated characters, introductory scenario guidance and worked examples. Test whether new players can identify relevant sheet fields, resolve ordinary tasks, understand consequences and use selected modules without excessive rule searches. Human onboarding tests remain required.

## RD-027 — R84 — Point-of-use Information

**Disposition:** Adopt source-linked information at the place of use; Phase 4 dependency.

### Design specification

1. Place frequently needed values, procedures and reminders on the relevant character sheet, asset card, worksheet or reference insert. Do not force repeated searches through unrelated chapters.
2. Distinguish authoritative state from derived display. Record current resources, conditions, progress and ownership once; other aids reference them rather than create independent editable copies.
3. Include precomputed stable derived values where useful, with the owning formula and update trigger available. Temporary modifiers remain distinguishable from permanent values.
4. Present actionable rule summaries with prerequisites, cost, resolution, outcome and necessary restrictions. Do not omit a qualification merely to fit a card.
5. Organize information by table activity: character action, combat, travel, resource use, recovery, project work, NPC preparation or campaign administration.
6. Use stable names and identifiers, descriptive headings and direct source locators. Avoid cryptic IDs without titles.
7. Frequently used rules receive compact references; rare or complex procedures receive clear pointers to fuller instructions. Do not reproduce entire chapters on every aid.
8. Select content according to campaign profile and user role. Disabled modules and GM-only material do not appear on ordinary player aids.
9. Provide enough writing space for actual state and meaningful exceptions. Use existing UPT, RDA and campaign records rather than additional trackers for the same state.
10. Maintain a version relationship between derived aids and owning rules. Correct affected aids when mechanics change; preserve superseded versions for traceability.

### Examples and verification

A character sheet may display effective attributes and applicable skill values. A resource card may show its current die and depletion trigger. A project worksheet may show remaining work and prerequisites without duplicating training credit. An ability card may show action cost and duration while referencing its full contract.

Test retrieval time, source accuracy, state ownership, changes to derived values, optional-module filtering and paper usability. No new mechanical fields are approved merely because they would fit a reference sheet.

## RD-028 — R86 — Gamemaster Reference Toolkit

**Disposition:** Adopt configurable printable GM reference toolkit; retain Phase 4 parking-lot placement.

### Purpose and design specification

1. Provide a reusable collection of printable GM screen inserts and standalone reference sheets. The GM chooses what to display in a screen and what to keep as loose paper.
2. Preserve the owner's existing Master's Tome three-panel screen requirement: panels approximately 11.5 by 10 inches, accepting 8.5 by 11 inch inserts. Design for actual insert dimensions and verify fit/orientation against the physical screen before final publication. Do not assume panel exterior dimensions equal printable area.
3. Support a common core reference set and optional profile-specific inserts. No fixed requirement that every GM use the same three panels or all available sheets.
4. Candidate core content includes D100 resolution, action timing, combat, conditions, harm/recovery, UPT, NPC adjudication, social resolution and common time procedures. Prioritize actual frequency of use rather than attempting to fit every rule on the screen.
5. Candidate optional content includes resource depletion/availability, travel/exposure, hazards, factions, settlement/world events, rituals, extraordinary abilities and specialized transport. Include only applicable approved modules.
6. Provide standalone worksheets for encounter preparation, NPCs, independent progress/danger, regional availability, campaign events and other actual records where justified. Reuse existing templates and record ownership.
7. Distinguish reference-only inserts from writable trackers. A screen insert should not require the GM to duplicate persistent campaign state.
8. Use source-linked, versioned content derived from authoritative mechanics. Preserve approval classifications and GM-only material; no player-facing leakage.
9. Allow game-specific branding and catalogue substitutions without changing universal procedures. Paper-first output is mandatory; any future generator or companion software is a separate optional project, not a prerequisite for using the toolkit.
10. Provide print-ready page layouts and editable master sources during Phase 4. Evaluate letter-size fit, margins, orientation, legibility and practical handling; consider A4 variants if needed without changing mechanical content.
11. Keep artwork optional and separate from functional reference space. The GM may use outward-facing art and inward-facing references according to their screen.
12. Maintain a manifest of insert title, purpose, applicable modules, owning rules, version, page size and intended use. This is a development catalogue, not additional GM bookkeeping.

### Deliverables and verification

Phase 4 should produce the reference catalogue, core inserts, selected optional inserts, standalone sheets and print instructions. Verify actual physical fit, print at intended scale, legibility under ordinary lighting, rule accuracy, profile filtering and retrieval during a session. The exact final insert selection, visual design and any software implementation remain deferred. No printable files are created by this research decision.

## RD-029 — R87 — Accessible Paper Aids

**Disposition:** Adopt practical accessibility and print usability standards; Phase 4 dependency.

### Design specification

1. Paper aids must be usable without software, internet access, color printing or mandatory digital interaction. Optional digital versions may supplement but not replace paper play.
2. Use legible typography, adequate contrast, clear hierarchy, consistent terminology and sufficient writing space. Do not rely on color alone to communicate state, severity, eligibility or outcome.
3. Prefer descriptive labels and explicit units. Distinguish permanent, temporary and current values; make resource, condition and progress fields unambiguous.
4. Group related information and keep frequent actions near their relevant values. Avoid dense decorative layouts that obscure functional content.
5. Use checkboxes, segmented trackers or numerical fields where appropriate; offer equivalent representations only when they serve different accessibility needs, not simultaneous duplicate records.
6. Preserve actual mechanical qualifications and source references. Accessibility does not justify changing probabilities, action costs or other rules without approval.
7. Support selected module layouts and omit irrelevant fields where practical. A nonmagical character should not need to navigate compulsory spellcasting sections.
8. Provide print-friendly monochrome treatment and test actual grayscale output. Avoid heavy backgrounds, excessive ink use and artwork behind writing areas.
9. Ensure common marks can be made with pencil and erased or updated. Provide sufficient room for handwriting and meaningful exceptions; do not assume tiny digital text entry.
10. Consider larger-print or expanded-reference variants where needed. Such variants retain identical mechanics and state ownership.
11. Use standard page sizes and practical margins, with explicit printing instructions when scale matters. Verify screen inserts against actual hardware under R86.
12. Provide clear page titles, version identifiers and page order for multipage sheets. Separate GM-only and player-facing materials.
13. Test with actual users and physical prints, including readability, handwriting space, navigation, contrast, photocopying and repeated use. Do not claim universal accessibility compliance without evidence.

### Deliverables and verification

Phase 4 should apply these requirements to character sheets, pregenerated characters, GM inserts, ability cards, asset records, worksheets and quick-start references. Record usability findings and correct layout defects without altering authoritative mechanics. Specific fonts, sizes, final layouts and accessibility conformance claims require design and user testing.

## RD-030 — FEX-41 — Religion, Belief Systems and Religious Institutions

**Status:** Owner-approved expansion scope, 2026-12-24. Deferred mechanical development; not an additional SRD research topic. Owner response: "do it".

### Scope and governing decision

Create a dedicated modular Religion and Belief Systems ruleset, not an entirely new mechanical engine. Religion may exist independently of magic, and magic independently of religion. Religious authority does not automatically confer supernatural power; divine power does not automatically confer religious authority. Player beliefs and character agency remain protected. Mechanical tracking is required only when it serves a meaningful gameplay purpose.

Three independently configurable layers:
1. Belief and religious practice: doctrine, worship, ceremonies, traditions and personal beliefs.
2. Religious institutions: organizations, hierarchy, authority, property, membership and obligations.
3. Supernatural and divine systems: optional deities, granted abilities, miracles, supernatural intervention and divine restrictions.

### Required coverage

| Component | Required scope |
| --- | --- |
| Belief systems | Monotheistic, polytheistic, animistic, philosophical and other traditions, including nonbelief. |
| Deities and pantheons | Optional divine entities, domains, relationships and influence. |
| Religious institutions | Temples, churches, orders, sects and independent congregations. |
| Religious hierarchy | Clergy, leadership, ranks, responsibilities and authority. |
| Doctrine and tenets | Beliefs, teachings, obligations and prohibitions. |
| Worship and devotion | Prayer, observances, offerings and devotional practices. |
| Religious ceremonies | Initiation, marriage, funerals, blessings and consecration. |
| Sacred locations | Temples, shrines, pilgrimage destinations and sanctuaries. |
| Religious affiliation | Membership, conversion, departure and multiple affiliations. |
| Religious standing | Recognition, trust, institutional privileges and responsibilities. |
| Divine intervention | Optional supernatural intervention under explicitly defined conditions. |
| Divine abilities | Access to granted powers through extraordinary ability architecture. |
| Oaths and vows | Voluntary commitments, restrictions and consequences. |
| Religious calendars | Holy days, festivals and recurring observances using the calendar standard. |
| Religious conflict | Schisms, competing doctrines, institutional disputes and persecution. |
| Sacred objects | Relics, ceremonial equipment and optionally enchanted artifacts. |
| Religious knowledge | Theology, religious history, doctrine and ceremonial competencies. |

### Five required ruleset sections

**1. Belief and affiliation.** Establish how characters adopt, maintain, change or abandon religious affiliations. Support organized religion, personal spirituality, multiple affiliations and nonbelief. Belief itself should not require a dice roll.

**2. Religious institutions.** Define religious organizations, membership, hierarchy, authority, responsibilities, advancement and institutional privileges. Extend existing faction and follower mechanics rather than duplicate them. Religious standing uses existing relationship and faction mechanics; institutional rank is distinct from learned competence and supernatural ability.

**3. Religious practices and obligations.** Cover worship, ceremonies, pilgrimage, sacred observances, vows, prohibitions and religious duties. Routine worship requires no mechanical tracking. Checks or progress trackers are used only when meaningful uncertainty or consequential extended work exists. Religious knowledge uses existing skills and competencies; ceremonies use routine actions, skill checks or extended tasks as appropriate. Oaths, vows and obligations have defined requirements and consequences.

**4. Divine relationships and supernatural access.** Optional for settings where supernatural religious power exists. Define acquisition of divine abilities, continuing eligibility, religious or supernatural restrictions, loss/suspension/restoration of granted abilities, divine intervention, and divine favor only if explicitly enabled. Distinguish religious devotion from actual supernatural capability. A deeply religious character need not possess divine powers, and a character possessing divine powers need not belong to an organized religion. Divine spellcasting uses extraordinary ability and magic modules. Religious corruption or supernatural influence uses applicable optional supernatural modules.

**5. Religious consequences.** Define how religious decisions can produce institutional, social, personal or supernatural consequences. These arise from established doctrine, obligations, relationships and setting rules, not an arbitrary universal morality system. Sacred objects and relics use existing equipment and enchantment mechanics.

### Resource and progression decisions

| Potential mechanic | Approved design direction |
| --- | --- |
| Faith attribute | Do not introduce. |
| Universal morality score | Do not introduce. |
| Devotion points | Optional game-specific mechanic only, subject to approval. |
| Divine favor | Optional configurable mechanic, subject to approval. |
| Religious reputation | Reuse faction and relationship rules. |
| Divine casting resources | Reuse extraordinary ability architecture. |
| Religious advancement | Reuse training, qualifications and institutional progression. |

### Integration and authority

F23A/factions and followers own institutional and service relationships; existing social interaction owns uncertain requests and disputes; F11 calendar owns observances and elapsed time; F24 owns scheduled world events; R54 and FEX-09 own collaborative rituals; R51/R52/R59 and FEX-05–11 own ability contracts, balance and access; R38/FEX-34 own significant relationships and obligations; UPT owns applicable extended projects; F17/F21 and enchantment own objects and their creation. The existing Worldbuilding/Religion and Divine Powers directory and Templates/RELIGION-OR-DIVINE-TRADITION.md remain lore-only. The future approved mechanical ruleset belongs in Rules and Mechanics. Cross-reference rather than duplicate.

### Applicability and acceptance

A nonmagical game may use layers 1 and 2 without supernatural checks or resources. A fantasy game may use all three. Blackbox and Avendria examples are illustrative, not changes to either game's canon. Test no-religion and nonmagical profiles, affiliation changes, institutional authority versus ability access, ordinary worship, consequential ceremonies, voluntary obligations, calendar observances, loss/restoration of access, and absence of duplicate resource or reputation tracking. Specific divine intervention, favor, numerical thresholds, grants and exceptional consequences require separate design approval and calibration. No authoritative gameplay rules, new resource pool, or setting canon are introduced by this planning decision.


## RD-031 — Comprehensive modular Foundation expansion (twenty additional subject areas)

**Authority:** Jay, 2026-12-24; owner-approved scope and design directions under delegated recommendation authority. **Implementation:** deferred; no active rule, numerical calibration, release acceptance or phase advancement authorized by this research decision. This supplements RD-030 and RD-001–029 without replacing them.

### Owner direction (verbatim)

> i like all of that even the other specialized mechanical areas we still need those as even though they are mostly like fantasy they are needed and could be used in other genres look at Cyberpunk. Use existing mechanics where we can with links in it to those mechanics for reference, but i do want all these. I want this foundation to be comprehensive and exhaustive and we just plug into what we need when building the other genres. Now i am talking universal mostly with the expection of the above candidates and possibly a few others, we can build genre specific on top like modules. Go ahead and use your recommendation on all these and commit it to the repo

### Governing architecture and scope

The Foundation must be comprehensive in reusable capability, not compulsory in complexity. Four layers apply:

| Layer | Function | Boundary |
| --- | --- | --- |
| Universal core | Shared resolution, time, character, harm, and other common engines | Existing approved invariants remain controlling. |
| Selectable universal rulesets | Reusable procedures for subjects encountered in many genres | A campaign activates the relevant provisions and supplies its own records. |
| Optional specialized modules | Reusable mechanics for extraordinary, technological, supernatural, large-scale or particularly detailed play | Explicit activation and prerequisites; no effect on games that do not select them. |
| Derived-game extensions | Genre identity, lore, catalogue entries, individual abilities, cultures, laws, institutions, technologies and permissible configurations | A derived game selects the Foundation capabilities and adds only its own required content or approved extensions. |

Retain all twenty areas, even where an existing procedure already satisfies some or all of the need. Do not mistake overlap for a reason to omit coverage; consolidate authority by extending or linking the owning rule. A dedicated subject guide may orchestrate several established mechanics without becoming their second authority. In particular, fantasy-adjacent concepts such as identity transfer, extraordinary states, alchemy, rituals and transformation may have science-fiction, cyberpunk, horror or other interpretations. No genre is the default. The same engine must support both a single campaign profile and multiple independently configurable profiles.

**Common implementation contract for every area below.** Use [Campaign Profiles](../../Rules%20and%20Mechanics/Campaign%20Profiles.md), [Optional Rules](../../Rules%20and%20Mechanics/Optional%20Rules.md), [Resolution](../../Rules%20and%20Mechanics/Resolution.md), [Time and Actions](../../Rules%20and%20Mechanics/Time%20and%20Actions.md), [Universal Progress Tracking](../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md) (UPT) and [Catalogue Interfaces](../../Rules%20and%20Mechanics/Catalogue%20Interfaces.md) where applicable. Configuration must identify activation, applicable records, prerequisites, allowed actions, state owners, timing, inputs, consequence and exception handling, access and visibility. Routine actions do not demand a roll or a record merely because a subject is enabled. Resolve meaningful uncertainty through the existing D100 procedure, opposed checks only where applicable, and configured D20 circumstances only where the owning rule permits. Use UPT for genuinely extended work, not a second tracker for an existing project. Respect calendar/time continuity, current approved complexity selections, and the paper-first theater-of-the-mind requirement. Do not create mandatory grids, software, global scores, parallel currencies, new resource pools, extra advancement engines or automatic modifiers. Preserve player agency and GM-only information boundaries; fictional law, medicine, technology and hazardous activity are abstract game content, not real-world instructions.

Each heading below is a stable subsection of RD-031; its subject number is local to this decision, not a new FEX, E, U or mechanic identifier. Existing E01–E18 and FEX references are retained. Reconcile future work-package mapping against the development register and comparative research before assigning additional identifiers. The links identify existing authorities or working records, not certification that every provision in them is approved or complete. All existing Proposed and Provisional labels are preserved. Where a missing rule requires a new threshold, cost, probability, advancement benefit, supernatural exception, or conflict with approved mechanics, obtain a specific decision during implementation rather than invent a value.

### 1. Law, Justice and Governance

**Classification:** Selectable universal ruleset; extend existing F16/F16A/F16B and F23/F24, not a second legal system.

**Required coverage:** jurisdiction and overlapping authorities; citizenship, residency, permissions and legal status; civil claims, criminal allegations, investigation, evidence, detention, hearings, adjudication, sanctions, appeal, pardons and enforcement; governmental roles, succession and limits on delegated authority. Setting configuration defines institutions, rules of access, offenses, available sanctions, evidence requirements and jurisdiction; it does not establish universal real-world law.

**Procedure:** Identify jurisdiction, relevant rule, actor, actual authority and standing; distinguish accusation from established evidence. If an enforcer has both applicable jurisdiction and interest, use F16A's existing evidence, severity and consequence procedure; preserve its ladder, exceptions, defense, advisory assistance and limits exactly. Do not assume guilt, force escalation, or give every authority knowledge of an offense. A hearing or appeal uses the existing social, investigation and project rules for the meaningful disputed issues and an actual decision by an authorized fictional actor. Record only active legal obligations, scope, enforcement status, dated resolution and relevant custody or access changes. Civil disputes may resolve by consent, adjudication or abandonment. A pardon changes the specified sanction only; unrelated debts, harmed-party attitudes and property claims persist unless separately resolved.

**Links:** [Social Interaction](../../Rules%20and%20Mechanics/Social%20Interaction.md) (F16, F16A, F16B; authority, legal ladder, scoped notoriety), [Investigation](../../Rules%20and%20Mechanics/Investigation.md), [Factions and Followers](../../Rules%20and%20Mechanics/Factions%20and%20Followers.md), [Economics and Trade](../../Rules%20and%20Mechanics/Economics%20and%20Trade.md), [Property and Facilities](../../Rules%20and%20Mechanics/Property%20and%20Facilities.md), [World Simulation](../../Rules%20and%20Mechanics/World%20Simulation.md).

**Example and acceptance:** A port authority recognizes a license that another jurisdiction does not; access is checked against the actual territory and authority, not global reputation. Test accusation without evidence, contested jurisdiction, civil resolution, successful defense, partial pardon and no duplicated standing penalties. Preserve OD-29's governing F16A clarifications and all existing approved values.

### 2. Culture, Customs and Social Status

**Classification:** Selectable universal guidance/ruleset, with game-specific cultural records; extend F16 and F07B.

**Required coverage:** cultural familiarity, language, customary behavior, etiquette, ritual obligations, community membership, status, titles, privileges, exclusions and cultural adaptation. A culture may be a neighborhood, nation, profession, subculture, species-associated society or digital community; no mandatory culture score or stereotype.

**Procedure:** Define the relevant audience and custom, the source of character knowledge, actual privilege or restriction, and consequences of a consequential misunderstanding. Characters may learn customs through ordinary exposure, existing knowledge checks, language learning, or qualifying training. Routine etiquette requires no roll; a meaningful uncertain interaction uses the relevant skill or competency and F16, with actual information access respected. Status derives from documented office, recognition, affiliation or rights, not competence by itself. Social norms can differ within the same culture and do not dictate a player's character choices. A known breach generates only the justified local consequences, using standing or obligations where relevant. Record an actionable cultural affiliation, relevant qualification, legal status or relationship in its existing owner record; keep descriptive details in lore.

**Links:** [Social Interaction](../../Rules%20and%20Mechanics/Social%20Interaction.md), [Character Creation](../../Rules%20and%20Mechanics/Character%20Creation.md) (F07A/F07B), [Skills](../../Rules%20and%20Mechanics/Skills.md), [Advancement and Training](../../Rules%20and%20Mechanics/Advancement%20and%20Training.md), [Culture template](../../Templates/CULTURE.md), [Religion decision](#rd-030--fex-41--religion-belief-systems-and-religious-institutions).

**Example and acceptance:** A visitor knows a greeting but lacks a guild's recognized membership; familiarity allows appropriate conduct, not access. Test multiple affiliations, learned familiarity, interpreter assistance, disputed title and a setting without formal social ranks. No ancestry-based automatic behavioral or social penalty.

### 3. Family, Kinship and Inheritance

**Classification:** Selectable universal ruleset using character continuity, obligations, legal and property ownership.

**Required coverage:** chosen and biological family where meaningful, guardianship, dependents, domestic arrangements, household resources, marriage or partnership, adopted kin, succession, wills, trusts or equivalent agreements, estate disputes and transfer. Relationship types and eligible claimants are setting configuration; no compulsory genealogy, family structure or universal inheritance share.

**Procedure:** Record only significant relationships and obligations (party, scope, terms, responsible actor and due event), linking households and property to existing ledgers. Establish consent and authority for changed commitments. When succession or transfer is triggered by death, retirement, agreement or another recognized event, identify assets, current owners, liabilities, custody and governing written or customary provisions. Separate designated successor as a playable character from legal or customary heirs and institutional office. Resolve competing claims through F22E and F16A as applicable; transfer only verified rights after the applicable process, recording asset and obligation changes once. Keep unavailable, disputed or encumbered assets unavailable until their actual dispute or condition is resolved. No automatic inheritance windfall or bypass of creation rules. Dependents may be supported through existing household subsistence or lifestyle arrangements as applicable, not a second consumption ledger.

**Links:** [Character Creation](../../Rules%20and%20Mechanics/Character%20Creation.md) (F07A), [Property and Facilities](../../Rules%20and%20Mechanics/Property%20and%20Facilities.md) (F22E), [Economics and Trade](../../Rules%20and%20Mechanics/Economics%20and%20Trade.md), [Agriculture](../../Rules%20and%20Mechanics/Agriculture.md), [Factions and Followers](../../Rules%20and%20Mechanics/Factions%20and%20Followers.md), [Social Interaction](../../Rules%20and%20Mechanics/Social%20Interaction.md).

**Example and acceptance:** A retiring character leaves a workshop share but leases the building. The successor can inherit the share only through the applicable transfer; the lease and outstanding debt follow documented terms. Test contested heirs, debt, shared custody, voluntary succession, no-kin campaign and successor creation without extra points. Sensitive family subjects are optional and governed by Session Zero.

### 4. Organizations, Guilds and Membership

**Classification:** Selectable universal institutional ruleset; build on F23, F23A, F16, F10 and the religious institution layer in RD-030.

**Required coverage:** organizational purpose, admission, prerequisites, induction, dues, membership categories, rank, office, authority, privileges, access, duties, contracts, internal advancement, discipline, resignation, removal, succession, split, merger and dissolution. Supports trade guilds, companies, schools, military or civic bodies, unions, orders, clubs and networks.

**Procedure:** Establish organization ID, charter or equivalent, admission authority and actual criteria. A character applies or joins through the configured route; verify competence only through existing qualification procedures and resolve uncertainty only when meaningful. Record actual membership, role, authority scope, explicit benefits and active duties. A change in rank is an institutional decision, not an automatic skill increase or a standing threshold unless separately approved. Use F16 directional standing for attitudes; F23 holds leadership, projects, assets and territories; F18 holds actual payments and contracts; F24 schedules meetings and duties. Record departure or discipline and what rights and obligations actually end or remain. A member's access to one facility never automatically grants access to all.

**Links:** [Factions and Followers](../../Rules%20and%20Mechanics/Factions%20and%20Followers.md), [Social Interaction](../../Rules%20and%20Mechanics/Social%20Interaction.md), [Advancement and Training](../../Rules%20and%20Mechanics/Advancement%20and%20Training.md), [Occupations](../../Rules%20and%20Mechanics/Occupations.md), [Economics and Trade](../../Rules%20and%20Mechanics/Economics%20and%20Trade.md), [Organization or Faction template](../../Templates/ORGANIZATION-OR-FACTION.md).

**Example and acceptance:** A certified medic joins a mercenary cooperative but does not obtain command rights. Test declined admission, conflicting memberships, rank without competence, competence without rank, suspension, departure, leadership transfer and preservation of outstanding obligations. Reuse F23 succession and dissolution procedures; no second institutional reputation scale.

### 5. Education and Academic Institutions

**Classification:** Selectable universal application of F10/F10A, F08/F09 and F22F; do not build an alternate experience system.

**Required coverage:** independent learning, schools, academies, apprenticeships, mentors, admission, tuition, access, curriculum, study, supervised practice, examinations, certificates, licensing and recognition across institutions. Supports magical academies, technical institutes, guild apprenticeships, community schools and virtual instruction.

**Procedure:** Define the institution or learning source, relevant skill/competency, prerequisites, instructor or materials, duration, cost, available capacity, assessment and recognized credential. Resolve admission as an actual institutional decision, not a training roll. Record eligible training on the original F10 ledger, using existing CDR, methods, time, prerequisites, assessment and advancement rules. Use UPT only for a distinct qualifying extended task whose progress is not already accounted for by the training ledger. Examination resolution uses applicable assessment rules; award only the credential or competency actually earned. A degree or license is evidence of recognition, not a separate skill increase, and may be recognized by one authority but not another. Preserve interrupted study, completed work, fees and obligations under their respective rules.

**Links:** [Advancement and Training](../../Rules%20and%20Mechanics/Advancement%20and%20Training.md), [Competency Assessment Approval](../../Rules%20and%20Mechanics/Competency%20Assessment%20Approval.md), [Competencies](../../Rules%20and%20Mechanics/Competencies.md), [Occupations](../../Rules%20and%20Mechanics/Occupations.md), [Property and Facilities](../../Rules%20and%20Mechanics/Property%20and%20Facilities.md), [Time and Actions](../../Rules%20and%20Mechanics/Time%20and%20Actions.md).

**Example and acceptance:** A trainee studies through an academy, performs supervised field work and passes a qualifying assessment; record each legitimate training period once, with no separate education XP. Test self-study, denied access, full classrooms, interruption, failed assessment and cross-jurisdiction recognition. Preserve status of provisional credential procedures.

### 6. Diplomacy and Political Relations

**Classification:** Selectable universal application of F16, F19D extended negotiations, F23 and F24.

**Required coverage:** diplomatic actors, authority to negotiate and ratify, bilateral and multilateral relations, treaties, alliances, trade or movement agreements, diplomatic status, concessions, demands, mediation, arbitration, breach, withdrawal and expiry. Applies to nations, city-states, settlements, corporations, guilds and other organizations.

**Procedure:** Establish parties, objectives, existing agreements, negotiating authority, feasible terms and objections. Ordinary mutually accepted terms need no roll. For meaningful uncertain concessions use F16/F19D; opposed resolution only for genuinely opposed tasks and UPT for separable sustained preparation. A filled tracker cannot manufacture consent or grant terms beyond authority or capacity. Document accepted terms, signatories, effective date, conditions, obligations, review or expiry, and scope; keep disputed terms separate. Apply F23 standing changes once per evidenced event, one directional entry per affected relationship, and F24 for effective dates and breaches. An alliance does not automatically unify all allies' attitudes or assets. Breaking an agreement may produce consequences only via actual obligations and motivated actors.

**Links:** [Social Interaction](../../Rules%20and%20Mechanics/Social%20Interaction.md), [Travel and Environment](../../Rules%20and%20Mechanics/Travel%20and%20Environment.md) (F19D), [Factions and Followers](../../Rules%20and%20Mechanics/Factions%20and%20Followers.md), [World Simulation](../../Rules%20and%20Mechanics/World%20Simulation.md), [Economics and Trade](../../Rules%20and%20Mechanics/Economics%20and%20Trade.md).

**Example and acceptance:** Two settlements agree to shared water access but not mutual defense; only the water terms are effective. Test unauthorized negotiator, refusal despite successful preparation, partial agreement, third-party neutrality, treaty breach and expiry. No diplomacy points or automatic global political score.

### 7. Character Aging and Life Stages

**Classification:** Universal configurable coverage with optional detail; preserve F07A, E01 species physiology, F10 and F13.

**Required coverage:** chronological age, culturally and biologically defined life stages, starting age, maturity, ordinary aging, retirement, character continuity, different lifespans, synthetic or non-aging beings and optional exceptional life extension. A campaign defines which life stages are playable under its established creation and safety constraints, not a compulsory childhood simulation.

**Procedure:** Retain the approved F07A starting age rule and its total-neutral trade, attribute bounds, applicable skill allocation exception, one-time application and approved status. Do not silently apply human-age thresholds to species or entities with different lifespans; the species and campaign interface must define applicable configuration under authorization. Track age from the single campaign clock only when it matters; local calendars display time but do not accelerate mechanical aging. Use existing advancement for accumulated experience and existing health procedures for actual physiological changes. Aging review and any additional new age-related effects must preserve their statuses pending specific approval; do not enact Proposed material. Retirement or death invokes the approved successor rules; a character's historical experience is not free competencies.

**Links:** [Character Creation](../../Rules%20and%20Mechanics/Character%20Creation.md) (F07A), [Attributes](../../Rules%20and%20Mechanics/Attributes.md), [Advancement and Training](../../Rules%20and%20Mechanics/Advancement%20and%20Training.md), [Injuries and Recovery](../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md), [Time and Actions](../../Rules%20and%20Mechanics/Time%20and%20Actions.md), [Species template](../../Templates/SPECIES.md).

**Example and acceptance:** A long-lived species reaches a culturally recognized stage after many human generations; that fact does not itself change its attributes. Test human reference creation, alternate species profile, non-aging entity, calendar change, retirement and successor continuity. Specific lifespan/age band adaptation, physiological effects and balancing require explicit decisions.

### 8. Information and Communication Networks

**Classification:** Selectable universal ruleset extending F15, F24 U19-11 and F19; advanced communication technology is an E14 extension.

**Required coverage:** senders, intended recipients, channels, reach, transmission time, accessibility, cost, capacity where relevant, interruption, delayed or failed delivery, source authenticity, privacy and misinformation. Channels may be face-to-face, couriers, radio, networks, telepathy or otherwise configured; no default technology.

**Procedure:** Determine who knows the information, who is authorized or able to send and receive it, route or channel, and relevant delay or declared operating requirements. Routine reliable contact needs no roll. Where delivery, understanding, accuracy or access is meaningfully uncertain, use the appropriate existing check, defining what failure means before the roll. Schedule arrival, interruption or restoration in F24 if timing matters; one message/event record, with actual receipt distinct from dispatch. Use F15 observation, inference, rumor and verified labels; distinguish a lost transmission from altered content and from recipient interpretation. The GM discloses only what reaches the characters; a mistaken claim belongs to an in-world source. Essential clues retain independent accessible routes. Operator and equipment resources remain distinct, under their own records.

**Links:** [World Simulation](../../Rules%20and%20Mechanics/World%20Simulation.md) (U19-11), [Investigation](../../Rules%20and%20Mechanics/Investigation.md), [Travel and Environment](../../Rules%20and%20Mechanics/Travel%20and%20Environment.md), [Time and Actions](../../Rules%20and%20Mechanics/Time%20and%20Actions.md), [Inventory Rules](../../Rules%20and%20Mechanics/Inventory%20Rules.md), [Resource Depletion and Availability](../../Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md).

**Example and acceptance:** A courier delivers an outdated message after a bridge has been repaired; recipients know what the message says, not the current world state. Test instant and delayed channels, failed delivery, partial access, conflicting reports, hidden events and no duplicate charges. Any specialized communications capabilities use approved equipment or extraordinary ability contracts, not real-world interception guidance.

### 9. Reputation, Fame and Notoriety

**Classification:** Selectable presentation and integration of F16/F16B, F23 and F24; existing substantive procedures retained.

**Required coverage:** recognition, identity/alias, reputation, audience-specific attitude, fame, infamy, wanted status, reach, rumor, public credentials, disputed identification and legitimate changes of recognition. Separate whether someone is known from how they are regarded and whether they have authority.

**Procedure:** Identify the observer, relevant public or restricted information, audience/geographical scope and actual path by which news spread (F24). Use existing F16B recognition/notoriety procedure; only apply F16 or F23 standing when an evidenced event justifies a change for that holder. Retain the existing −10 to +10 directional standing scale, ±1/2/3 event guidance and all legal-specific clarifications; do not add fame to standing or duplicate an event because news spreads. An alias is an identity claim, not automatic immunity or global reputation reset; hidden connections remain GM-only until discovered. Wanted status derives from actual enforcer and jurisdiction, not hostility itself. Record only consequential recognition, scoped notoriety, standing and legal states in the appropriate owner.

**Links:** [Social Interaction](../../Rules%20and%20Mechanics/Social%20Interaction.md), [Factions and Followers](../../Rules%20and%20Mechanics/Factions%20and%20Followers.md), [World Simulation](../../Rules%20and%20Mechanics/World%20Simulation.md), [Investigation](../../Rules%20and%20Mechanics/Investigation.md), [Character Creation](../../Rules%20and%20Mechanics/Character%20Creation.md).

**Example and acceptance:** A famous champion receives publicity in their own city but is unknown in a distant colony with no relevant news route. Test recognition without approval, wanted status without general hostility, contradictory audience opinions, aliases, and one standing event despite multiple rumors. No universal fame meter.

### 10. Recreation and Competition

**Classification:** Selectable universal ruleset; extend F19D organized competitions and social gatherings; competitive subgames are optional.

**Required coverage:** sports, games, tournaments, races, artistic and professional competitions, recreation, exhibitions, fictional wagering where selected, criteria, qualification, team participation, prizes, tie handling and consequences. No mandatory gambling, combat or grid.

**Procedure:** Define event type, participants, legitimate capabilities and equipment, duration, entry conditions, judging, required performance thresholds versus relative position, ties, prizes and safety before play. Routine recreation is narrative. Resolve meaningful head-to-head uncertainty through existing opposed rules and genuinely relative-only competition through the declared relative procedure; required performance thresholds remain actual thresholds. Multiple rounds are justified only if meaningful results alter advancement in the competition, not to force extra rolling. Use existing action/time or travel procedures for significant durations and F13 for injuries only where warranted. Record final placements, prizes and any earned or evidenced consequences. A wager, when enabled, is a declared fictional obligation with agreed stakes under F18, not a new gambling currency, skill engine or real-world wagering advice.

**Links:** [Travel and Environment](../../Rules%20and%20Mechanics/Travel%20and%20Environment.md) (F19D §§6–7), [Resolution](../../Rules%20and%20Mechanics/Resolution.md), [Time and Actions](../../Rules%20and%20Mechanics/Time%20and%20Actions.md), [Economics and Trade](../../Rules%20and%20Mechanics/Economics%20and%20Trade.md), [Injuries and Recovery](../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md), [Social Interaction](../../Rules%20and%20Mechanics/Social%20Interaction.md).

**Example and acceptance:** Two competitors fail a required working-device demonstration; neither qualifies merely for failing less badly. Test relative race, absolute threshold, tie, team participation, withdrawal, prize settlement and recreation with no roll. More elaborate tournament formats are configuration; any new scoring mechanics require decision.

### 11. Disasters and Population Displacement

**Classification:** Selectable universal world and campaign ruleset; coordinate hazards, resources, movement, settlement and recovery.

**Required coverage:** fictional natural, technological, social and supernatural disasters; warnings, exposure, service failure, evacuation, displacement, reception, relief, shelter, recovery and return or resettlement. No mandatory disaster schedule or population-scale ledger.

**Procedure:** Establish affected areas, observable hazard, timing, actors, available routes/services and relevant severity using existing hazard and event rules. Schedule events and lasting conditions in F24. Resolve player choices through applicable travel, survival, harm, recovery and social procedures. Model settlement service needs and available capacity under F22 only when they matter; for relief, use actual stock, access, labor and obligations, not imaginary resources. Record displacement by affected group and destination or route only at the level needed for play. Update regional availability through the approved RDA refresh and event rules, distinguish market access from actual stock and never interrupt an ongoing shopping trip contrary to the approved procedure. Recovery projects use actual materials, work and prerequisites via F22/F21/UPT, not a generic disaster HP or automatic recovery clock. Describe humanitarian consequences without overriding player agency.

**Links:** [World Simulation](../../Rules%20and%20Mechanics/World%20Simulation.md), [Travel and Environment](../../Rules%20and%20Mechanics/Travel%20and%20Environment.md), [Survival](../../Rules%20and%20Mechanics/Survival.md), [Construction](../../Rules%20and%20Mechanics/Construction.md), [Property and Facilities](../../Rules%20and%20Mechanics/Property%20and%20Facilities.md), [Resource Depletion and Availability](../../Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md), [Factions and Followers](../../Rules%20and%20Mechanics/Factions%20and%20Followers.md).

**Example and acceptance:** A flood makes a route unavailable, displaces households and disrupts a clinic's water supply; use separate existing route, household and service records linked to one event. Test temporary vs lasting effect, receiving settlement shortage, time continuity, relief project, inaccessible routes and recovery without duplicated losses.

### 12. Research, Discovery and Innovation

**Classification:** Selectable universal application of F19D research, F15 investigation and UPT; extend E04/E05/E09/E14/E16 as appropriate for specialized discovery and inventions.

**Required coverage:** establish a question or design objective; sources, expertise, hypotheses, access, experiments, invention, feasibility, testing, verification, dissemination, setbacks and implementation. Separate knowledge discovery, prototype development, production approval and learned competence.

**Procedure:** Define objective, evidence criteria, available sources and access, capability, equipment/materials, constraints, deadline, interval and consequences. Routine reading yields available information; resolve meaningful uncertainty through the appropriate skill. Use the existing extended research procedure and one UPT tracker for qualifying multi-interval work, with separate questions only when genuinely independent. Preserve accessible evidence even if the research fails. A completed research tracker delivers the declared finding supported by evidence, not arbitrary certainty or an automatic functional object. A prototype uses F21 crafting and actual components; separate testing and acceptance criteria determine whether it works in the setting. Training credit only under F10 for qualifying learning. Communicate discoveries by actual access under F24; game-specific concept approval and mechanical balancing are required before a newly invented capability becomes a new playable rule.

**Links:** [Travel and Environment](../../Rules%20and%20Mechanics/Travel%20and%20Environment.md) (F19D §2), [Investigation](../../Rules%20and%20Mechanics/Investigation.md), [Universal Progress Tracking](../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md), [Crafting](../../Rules%20and%20Mechanics/Crafting.md), [Advancement and Training](../../Rules%20and%20Mechanics/Advancement%20and%20Training.md), [World Simulation](../../Rules%20and%20Mechanics/World%20Simulation.md).

**Example and acceptance:** A recovered diagram identifies an energy-storage concept, but a working prototype still requires components, crafting and fictional testing. Test unavailable sources, false hypothesis, failed test, interrupted project, independently supported finding and prevention of double-counted time or training. Do not supply real-world hazardous recipes or operational engineering.

### 13. Alchemy and Substance Preparation

**Classification:** Optional specialized module, E09 and U16/F21 application; usable for mundane medicines, industrial compounds, speculative biotechnology, fantasy alchemy or cyberpunk consumables.

**Required coverage:** fictional recipes, ingredients, preparation, facilities, tools, qualifications, output quantity and quality, storage, shelf life where meaningful, activation or administration, effects, duration, restrictions, interaction, failure, contamination, rarity and trade. Define whether a substance produces ordinary health/resource effects or extraordinary effects; no assumption of magic.

**Procedure:** A recipe record defines ingredients and units, eligible substitutions, equipment, skills/competencies, labor, time, approved output and quality/failure handling under F21. Consume/reserve actual ingredients using inventory; do not create duplicate reagent pools if stock serves the purpose. Apply existing crafting quality and complexity rules unchanged. Record the finished item once, with relevant dose/use unit and condition. At use, check access and action costs, apply the predeclared effect through F13, F14, F20 or the authorized extraordinary ability interface; distinguish item consumption from personal activation resources. Reuse RDA only for eligible abstract pools; do not charge both a depletion roll and exact stock for the same consumption. No real-world recipes, chemical dosages, synthesis instructions or invented treatment advice.

**Links:** [Crafting](../../Rules%20and%20Mechanics/Crafting.md) (U16/F21), [Inventory Rules](../../Rules%20and%20Mechanics/Inventory%20Rules.md), [Catalogue Interfaces](../../Rules%20and%20Mechanics/Catalogue%20Interfaces.md), [Injuries and Recovery](../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md), [Disease](../../Rules%20and%20Mechanics/Disease.md), [Psychology](../../Rules%20and%20Mechanics/Psychology.md), [Resource Depletion and Availability](../../Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md).

**Example and acceptance:** A fictional restorative compound requires a recipe, kit and material; its authorized effect may restore HP but cannot remove an injury unless expressly defined. Test no-magic profile, unavailable reagent, partial project, failure, stored item, one consumption and separate operator resource. Specific substance effects, potency, prices and balancing remain future approvals.

### 14. Death and Supernatural Existence

**Classification:** Optional specialized extension of U09/F13 and F07A; coordinate E01, E06, E08, E09, E14 and E15. Covers technological as well as supernatural persistence.

**Required coverage:** ordinary mortality as baseline; resurrection, reanimation, undead or nonliving existence, spirits, possession, reconstructed constructs, cloning, stored consciousness, identity transfer, continued or interrupted agency and permanent loss. Distinguish death from incapacitation, taken out, body destruction, loss of consciousness and continued existence where explicitly enabled.

**Procedure:** Resolve death and successor options through F13/F07A and configured mortality; do not change existing lethality. A restoration or continued-existence method must explicitly define eligible state, prerequisites, identity continuity, access, time, capabilities, costs, risks, restrictions, result and failure. Resolve through the governing approved supernatural/technology/ability procedure, not automatic success for a completed tracker. Decide who the participant controls with consent; record actual entity and body state, transfer or retention of abilities, equipment, wounds, conditions, debts and obligations according to the method's explicit contract. No automatic duplicate characters, inventory, resources or advancement; a backup or copy is not implicitly the same person or a playable successor. Possession cannot silently remove player agency. Relate summoning/binding and transformation to RD-015/016 rather than invent competing control rules.

**Links:** [Injuries and Recovery](../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md) (U09/F13), [Character Creation](../../Rules%20and%20Mechanics/Character%20Creation.md) (F07A), [Attributes](../../Rules%20and%20Mechanics/Attributes.md), [Psychology](../../Rules%20and%20Mechanics/Psychology.md), [Inventory Rules](../../Rules%20and%20Mechanics/Inventory%20Rules.md), [Optional Rules](../../Rules%20and%20Mechanics/Optional%20Rules.md), [RD-030](#rd-030--fex-41--religion-belief-systems-and-religious-institutions).

**Example and acceptance:** A cyberpunk setting permits consciousness reconstruction from a stored record; a fantasy setting might permit spirit return. Neither is available by default, neither duplicates possessions, and benefits and failures require defined methods. Test no-restoration profile, eligible and ineligible state, interruption, copy/identity conflict, existing mortality modes, agency and retained consequences. Identity models and numerical restoration limits require separate approval.

### 15. Dreams and Altered Consciousness

**Classification:** Optional specialized module linking F14, F13, E06/E07/E09/E14/E15 and extraordinary ability contracts; no compulsory dream mechanic.

**Required coverage:** ordinary dreams as narrative, visions, altered awareness, fictional dream worlds, simulated experiences, shared or induced states, entry, perception, time, agency, resistance, interaction, exit and persistent effects. Distinguish a subjective experience from objective information and an immersive simulation from physical reality.

**Procedure:** Declare type of state, entry and exit conditions, available senses and capabilities, relation to elapsed campaign time, contact with the external environment, risks and disclosure boundaries. Ordinary sleep/dreams do not create an automatic check. Where an authorized extraordinary ability or pressure is involved, use its governing activation/resistance and F14/F13 as applicable; no new universal mental HP or sanity track. Resolve interaction using appropriate existing action and check rules; keep one authoritative clock, including explicitly configured fictional time differences without free training, time or resource regeneration. Treat information as perception, inference or verified fact under F15, as relevant. Track only persistent effects that an approved contract or psychology/health rule actually establishes. Provide meaningful consent and safe exit options for sensitive content.

**Links:** [Psychology](../../Rules%20and%20Mechanics/Psychology.md), [Injuries and Recovery](../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md), [Optional Rules](../../Rules%20and%20Mechanics/Optional%20Rules.md) (F25), [Investigation](../../Rules%20and%20Mechanics/Investigation.md), [Time and Actions](../../Rules%20and%20Mechanics/Time%20and%20Actions.md), [World Simulation](../../Rules%20and%20Mechanics/World%20Simulation.md).

**Example and acceptance:** A virtual training session depicts a wound; it does not create physical harm unless the configured technology contract explicitly supplies that consequence. Test ordinary dreams, false vision, shared scene, interruption, safe exit, elapsed time and effect persistence; new persistence, conversion or resistance rules require approval.

### 16. Animal Husbandry and Domestication

**Classification:** Selectable universal husbandry ruleset, complements U17 livestock, F19A, F23A and E01/E10/E11. Specialized fantastic creatures remain configurable.

**Required coverage:** acquiring lawful custody or companionship, domestication versus taming an individual, housing, feeding, care, handling, training, breeding if selected, offspring, health, work, welfare, autonomy and sale/transfer. Use cohort records for herds where individual identity does not matter.

**Procedure:** Define species and fictional animal profile, current ownership/custody, capability, condition, space, feed/water, care, training, work limits and relevant reproduction configuration. Routine care may resolve at the existing operating interval; when uncertainty matters use the relevant handling or care skill. Training follows the authorized animal capability/companion procedure (do not treat an animal as automatically using player CDR). Breeding, if selected, requires declared eligible animals, conditions, duration and profile outcomes; no universal yield or real-world husbandry prescription. Use actual F20A livestock resources and F22 facilities, F19A for travel/load, F13 or species health interface for health, optional RDA only for compatible consumption. Track only distinct owned stock, individual important companions or cohorts; never count one animal as independent inventory and an extra herd member. Commands do not erase autonomy or physical limits.

**Links:** [Agriculture](../../Rules%20and%20Mechanics/Agriculture.md) (U17-18/F20A), [Travel and Environment](../../Rules%20and%20Mechanics/Travel%20and%20Environment.md) (F19A), [Factions and Followers](../../Rules%20and%20Mechanics/Factions%20and%20Followers.md), [Survival](../../Rules%20and%20Mechanics/Survival.md), [Property and Facilities](../../Rules%20and%20Mechanics/Property%20and%20Facilities.md), [Injuries and Recovery](../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md).

**Example and acceptance:** A settlement keeps a herd and the party owns a trained pack animal; use cohort production for the herd and an individual record for the pack animal. Test insufficient care, ownership transfer, exhausted mount, training not yet complete, optional breeding and non-animal transport profile. Biological and supernatural figures, training requirements and yields require approved data; preserve Proposed livestock values as such.

### 17. Siege Warfare

**Classification:** Optional specialized E13 extension; use F12/F12C, F22, F20, F23 and F24; abstract fictional conflict at theater-of-the-mind scale, not real-world tactical instructions.

**Required coverage:** fortified locations, their condition and access, fictional siege equipment and capabilities, containment/blockade, defenders and attackers as game entities, supply and endurance, relief, negotiations, evacuation, breach as an abstract state, surrender, withdrawal, restoration and aftermath. Applicable to ancient or fantasy strongholds, fortified settlements and science-fiction installations.

**Procedure:** Establish objectives, participating groups and relevant authority, accessible routes, fortification records and actual supplies. Choose the existing combat/group-conflict or project resolution scale appropriate to the scene. Keep strategic elapsed time on the shared clock; use existing F24 event handling and F23 projects for extended developments. Apply approved combat and harm/damage procedures to individual scenes; any new fortification-scale damage and group balance must be developed and calibrated under E13, not assumed from personal HP. Represent an abstract change to a fortification or service once in the authoritative property/construction record; use RDA and existing survival/economic rules for relevant supply disruptions with no duplicate consumption. Track only meaningful fronts, objectives and conditions in words and on existing trackers; players may negotiate, withdraw, assist relief or pursue other declared objectives. Surrender or blockade consequences derive from actual agreements, control and access, not automatic victory at a clock threshold.

**Links:** [Combat](../../Rules%20and%20Mechanics/Combat.md), [NPCs](../../Game%20Master/NPCs.md) (F12C existing group framework; preserve its status), [Construction](../../Rules%20and%20Mechanics/Construction.md), [Property and Facilities](../../Rules%20and%20Mechanics/Property%20and%20Facilities.md), [Survival](../../Rules%20and%20Mechanics/Survival.md), [Factions and Followers](../../Rules%20and%20Mechanics/Factions%20and%20Followers.md), [World Simulation](../../Rules%20and%20Mechanics/World%20Simulation.md).
 
**Example and acceptance:** A fictional station becomes cut off from deliveries; resolve the resulting scarcity and diplomatic response with existing procedures, while E13 supplies any authorized abstract group-conflict extension. Test no-grid resolution, noncombat alternatives, simultaneous events, shared resource ledger, damaged services and recovery. New mass-combat conversions, defenses, equipment and outcomes require approval.

### 18. Commercial Enterprises

**Classification:** Selectable universal ruleset integrating U17/F22A–G, F18, U16/F21, F23A and F24, rather than independent business simulation.

**Required coverage:** business ownership and rights, premises, personnel, labor, equipment, stock, production or service, demand, sales, contracts, revenue, operating costs, debt, taxation where configured, partnership, suspension, closure and transfer. Covers workshops, merchants, corporations, farms, clinics, transport operators and non-profit services with appropriate accounting.

**Procedure:** Establish actual ownership and rights, authorized manager, type of business, assets, capacity, staff, commitments and service/production requirements. For relevant operating intervals use F22 property review, actual staffing, condition and supplies; use F21 or F20A for production, F18 for sales and operating obligations, and the optional approved business demand procedure when configured. Use available cash and actual revenue, never theoretical production or expected income as money. Do not charge ordinary covered lifestyle or operational consumption again under a separate enterprise ledger. Distinguish stock, asset valuation, liabilities, cash, demand and realized revenue. When a constraint changes, revise only affected capacity and commitments; preserve accrued debts. Closure or transfer uses F22E/F18 and applicable legal and faction records.

**Links:** [Property and Facilities](../../Rules%20and%20Mechanics/Property%20and%20Facilities.md) (F22A–G), [Economics and Trade](../../Rules%20and%20Mechanics/Economics%20and%20Trade.md), [Crafting](../../Rules%20and%20Mechanics/Crafting.md), [Agriculture](../../Rules%20and%20Mechanics/Agriculture.md), [Inventory Rules](../../Rules%20and%20Mechanics/Inventory%20Rules.md), [Factions and Followers](../../Rules%20and%20Mechanics/Factions%20and%20Followers.md), [Resource Depletion and Availability](../../Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md).

**Example and acceptance:** A workshop lacks power and labor during a review period; assess actual service capacity and fulfillment under F22, not guaranteed profit. Test shared ownership, market/no-market profile, outstanding debt, outage, stock constraints, service revenue and closure. Preserve current approvals, proposed detailed valuations, and maintenance/utility limits exactly; any expanded economic calibration needs separate authority.

### 19. Infrastructure and Utilities

**Classification:** Selectable universal settlement/facility ruleset; extend U17 construction, U18 settlements, F22F utilities and U19 world events.

**Required coverage:** roads, paths, bridges, ports, conveyance networks, water, energy, sanitation, communications, waste and other services appropriate to the setting; ownership/access, installation, condition, staffing, supply, service capacity, outages, prioritization, maintenance, repair and recovery. Infrastructure may be mundane, magical or technological with configured interfaces; no default modern service.

**Procedure:** Establish a named asset or service and the actual users/locations served, authority, installed condition, supply connection, dependencies and applicable operating interval. Reuse F22 construction and maintenance stages and F22F's installed, staffed and supplied capacity, condition and utility status rules. A necessary unavailable utility may prevent a function even if other utilities are available; a portable stock is not automatically an installed service. Resolve affected travel, survival, business or communication through their existing rules, using the same recorded outage rather than a second regional penalty. For an extended repair use the actual project procedure and one tracker where applicable; restoring condition does not conjure fuel, water, labor or access. Record only service deficits that matter; use detailed networks only where the chosen complexity warrants. A game defines applicable technology, services and dependency topology.

**Links:** [Construction](../../Rules%20and%20Mechanics/Construction.md) (U17-08/F22), [Property and Facilities](../../Rules%20and%20Mechanics/Property%20and%20Facilities.md) (U17-28/F22F), [World Simulation](../../Rules%20and%20Mechanics/World%20Simulation.md), [Survival](../../Rules%20and%20Mechanics/Survival.md), [Travel and Environment](../../Rules%20and%20Mechanics/Travel%20and%20Environment.md), [Economics and Trade](../../Rules%20and%20Mechanics/Economics%20and%20Trade.md).

**Example and acceptance:** A clinic lacks its required water service while electricity is limited. Apply the existing F22F rule for actual function; a stored water lot only satisfies the use the existing rules permit. Test interdependent services, route closure, partial capacity, service restoration, no-power setting and multiple profiles. No duplicate infrastructure health track; new network capacity figures require approved profile data.

### 20. Political and Economic Sanctions

**Classification:** Selectable universal cross-system ruleset extending jurisdiction, authority, treaties, faction relationships, trade and availability. Distinct from individual legal sentencing in F16A, although both use common authority and consequence rules.

**Required coverage:** fictional embargoes, trade or travel restrictions, licensing exclusions, asset freezes, market access, institutional exclusion, enforcement, exceptions, humanitarian arrangements, review, expiry and repeal. Applicable between individuals, institutions, factions, settlements, states and corporations where authority permits.

**Procedure:** Establish imposing actor, legal or customary authority, target, enforceable scope, applicable categories, effective date, duration or termination, prohibited and permitted activity, exceptions and actual enforcement means. An authority may declare a restriction it cannot enforce; distinguish claim from effective access loss. Schedule activation/review/expiry via F24 and identify who knows. Apply trade access restrictions through F18/F22 and the approved RDA procedure: a restriction on access is not equivalent to zero global stock, a percentage is not a quantity, and a shop visit already in progress is not interrupted by ordinary availability refresh. Record actual obligations, penalties or confiscations under F16A/F18/F17 when applicable; use F23 standing only for evidenced affected relationships once per event. Relief exceptions and licenses apply only to their actual terms. Ending a sanction removes that restriction; it does not automatically replenish stock, cancel debt or repair reputation.

**Links:** [Social Interaction](../../Rules%20and%20Mechanics/Social%20Interaction.md), [Factions and Followers](../../Rules%20and%20Mechanics/Factions%20and%20Followers.md), [Economics and Trade](../../Rules%20and%20Mechanics/Economics%20and%20Trade.md), [Inventory Rules](../../Rules%20and%20Mechanics/Inventory%20Rules.md), [Resource Depletion and Availability](../../Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md), [World Simulation](../../Rules%20and%20Mechanics/World%20Simulation.md).

**Example and acceptance:** A fictional city blocks trade in one commodity from a rival region but permits relief deliveries under licenses. Other markets may still have stock; actual routes and permissions determine access. Test unenforceable declaration, narrow category, exemption, continuing shortage after repeal, time-gated availability and no double penalties. No predetermined global scarcity or new sanction score.

### Implementation sequencing and evidence requirements

| Integration group (not a new phase gate) | Subjects | Principal existing owners and dependencies |
| --- | --- | --- |
| Social and institutional | 1–6, 9, 20, FEX-41 | F16/F16A/F16B, F23/F23A, F07A/B, F10, F18, F22, F24 |
| Character and personal life | 3, 5, 7, 10 | F07/F07A, F10, F13, F19D; E01 for species and RD-030 for optional rites |
| Information, discovery and world activity | 8, 11, 12, 19 | F15, F19, F20, F21, F22, F24, UPT, RDA; E14/E16 where relevant |
| Specialist capabilities | 13, 14, 15, 16, 17 | U09/U10/U16/U17, F12/F12C, F14/F19A/F20A, F21/F23A; E01, E04–E15 as applicable |
| Enterprise and settlement operations | 11, 16, 18, 19, 20 | F17/F18, F20A, F21/F22A–G, F23, F24, RDA |

An area may appear in several groups because it has dependencies; its actual mechanical rule belongs to its single subject owner. This table is routing guidance, not an order to depart from the authorized Foundation roadmap. No extra phase gates, mandatory modules or new mechanical systems are approved by this document.

Before implementation, compare each subject against the latest active rules and the 88-topic decisions, RD-030, existing FEX references and E01–E18. Reuse complete provisions where already satisfied; for each real gap, record the owning file, inputs, procedures, all relevant constraints, outputs, exceptions, profile applicability, paper record and verification cases. Map all dependent changes once. Where the existing rules provide a controlling numeric value, preserve it and link to its authoritative rule; where not, mark the gap and seek only the specific necessary decision. No summaries of existing authoritative mechanics may replace those mechanics. Implement only after the separately authorized compatibility review and implementation assignment.

Acceptance of future integrated work requires: (a) every subject above has a complete, executable route when selected, including the stated tests and suitable configuration data; (b) disabling the subject introduces no mandatory records, dice, effects or hidden dependencies; (c) test one single-profile campaign, a multi-profile campaign and appropriate genre contrasts including nonmagical, fantasy and technological examples without canon changes; (d) one authoritative state per fact, project, obligation, resource and time event, with existing formulas and approved/proposed status intact; (e) all active references and identifiers resolve and no dependence on archived Blackbox setting data is required; (f) rule-level compatibility and desk verification recorded separately from independent verification, human playtesting and calibration; (g) printable aids and examples sufficient for paper play, with no software dependency and no hex or grid requirement. The approved breadth is a coverage requirement, not a claim that the Foundation is exhaustive or release-ready today. Further genuinely missing reusable subjects may be considered by the owner after this set is reconciled; no unnamed expansion is authorized here.

**Evidence and limitation:** Existing repository baseline inspected at `e2e772e95a1c4ce783aedfefe47410b9171a87a8` (2026-12-24); checked current subject files and relevant F16A, F07A, F19D, F22A, F23, F24, U09 provisions and roadmap identifiers. This is a design scope and targeted dependency review, not a comprehensive mechanical compatibility audit or implementation. All twenty subjects are retained. No changes to active rules, values, settings, phase status, or Claude's implementation/evidence files.
