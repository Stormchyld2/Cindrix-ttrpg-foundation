# Construction

**(P) marker (CF-301).** A (P) on an owner-approved working value or judgment call means **Provisional**, with playtesting or calibration outstanding. A genuinely unapproved mechanic marked (P) is **Proposed** and deferred outside v1.0. The marker alone establishes neither approval nor classification; the controlling owner decision determines the status. See the [glossary ruling](Game%20Foundations.md#block-3-glossary-supplement-p).

> **Catalogue interface (CF-031).** Keys of the form DZ-LOCAL, DZ-G, DZ-P, SL-G, SL-P and CO-BP cited in this file are keys into the campaign's catalogue, not Foundation values. Their records are supplied by the campaign; the source game's records are archived in the [Blackbox reference configuration](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Catalogues/README.md) and no rule here requires them to operate. See [Catalogue Interfaces](Catalogue%20Interfaces.md).

## U17 — Construction: full owner-approved provisions

**Authority:** Jay approved U17-01 through U17-33 on 2026-12-20 ("i approve and implement completely no summaries"). The following is the complete construction component of that approval. F22, F22D and F22H below retain the full source tables, examples, traceable decisions, materials, competencies, project worksheets, and individual approval/provisional classifications. Later approved rulings govern earlier working defaults. Construction is a selectable setting-independent Foundation module, not a compulsory system in every game. Reference figures are fictional tabletop abstractions and require playtesting, not real-world engineering estimates.

### U17-01 — Construction scale and competency requirements

Use the first scale whose ceiling covers the final adjusted labor requirement; the ceiling is not a minimum. The maximum crew and competency required are those of that **final** scale, not the unadjusted facility's scale.

| Scale | Maximum labor hours | Maximum crew | Required competency |
|---:|---:|---:|---|
| 1 | 2 | 1 | None |
| 2 | 6 | 1 | I |
| 3 | 16 | 2 | II |
| 4 | 40 | 2 | III |
| 5 | 120 | 3 | III |
| 6 | 400 | 4 | IV |
| 7 | 1,200 | 6 | V |
| 8 | 3,000 | 8 | V |
| 9 | 8,000 | 12 | V + supervising lead |
| 10 | 20,000 | 20 | V + supervising lead |

A worker one competency level below the requirement may perform qualified work only under appropriate qualified supervision with a −10 check modifier, subject to the established resolution and stacking rules. At scales 9–10 the supervising lead is mandatory and holds level V in the lead discipline; the source game's catalogue alternative (DZ-P-001) remains Proposed. General laborers do not need the same competency as qualified tradespeople; ownership of tools or payment of wages does not confer eligibility. Projects requiring supervision cannot begin without it. If supervision lapses, pause affected work, retain completed progress, and resume when valid supervision is restored. Independent work still needs its own prerequisites.

### U17-02 — Construction labor and facility templates

Use named facility templates before specific infrastructure mappings and generic size classes. All hours below are low-mechanization reference values. The general area-based formula is baseline labor hours = floor area in square feet × 2.0 × complexity factor. Complexity 0.75 applies to simple shells; 1.00 ordinary enclosed buildings; 1.25 buildings with equipment or services; 1.50 service-loaded buildings, with the following named defaults.

| Structure | Reference area (ft²) | Complexity | Baseline labor hours |
|---|---:|---:|---:|
| Shelter hut | 150 | 0.75 | 225 |
| Storage building or granary | 600 | 0.75 | 900 |
| Small dwelling | 400 | 1.00 | 800 |
| Family dwelling | 1,000 | 1.00 | 2,000 |
| Barn | 2,000 | 0.75 | 3,000 |
| Workshop | 800 | 1.25 | 2,000 |
| Office | 800 | 1.00 | 1,600 |
| Restaurant or kitchen | 1,200 | 1.50 | 3,600 |
| Clinic | 1,500 | 1.50 | 4,500 |
| School | 1,500 | 1.25 | 3,750 |
| Warehouse | 3,000 | 0.75 | 4,500 |
| Community hall or headquarters | 2,500 | 1.00 | 5,000 |
| Multi-unit residence (8 units) | 4,800 | 1.00 | 9,600 |
| Industrial hall | 6,000 | 1.50 | 18,000 |

Unmapped structures use the source generic classes: Small 40, Medium 400, Large 2,000, Major 8,000+ baseline hours. For open-ended Major work declare a specific baseline of at least 8,000 hours once, before work, with the required stage plan. A named mapping supersedes any generic example. Do not average competing estimates or attach the superseded generic crew limits to these classes. The full comparison, specialized competency mappings and planning findings remain below in F22D §§1–6.5c.

### U17-03 — Construction methods and site conditions

Replace mandatory Blackbox-era associations with configurable construction method profiles based on actual methods and resources. The source game's three profiles are archived in the Blackbox reference configuration as setting-specific examples, not universal defaults.

| Construction method | Labor multiplier |
|---|---:|
| Highly mechanized | ×0.41 |
| Partially mechanized | ×0.70 |
| Low mechanization | ×1.00 |

| Site conditions | Labor multiplier |
|---|---:|
| Easy | ×0.90 |
| Ordinary | ×1.00 |
| Difficult | ×1.25 |
| Severe | ×1.50 |

Final labor hours = baseline hours × method multiplier × site multiplier, rounded once to a whole hour. Baseline complexity is already included; do not apply it twice. Use the actual adjusted hours to read the scale, crew ceiling and competency. Method and site factors are adjustable defaults (DR-07); the original RF-33–37 evidence and calibration findings remain unresolved. There is no newly imposed stacking cap or automatic benefit for magic or technology. Individual games may support magic, machinery and specialized construction methods through separately approved modules and actual access to their prerequisites.

### U17-04 — Construction duration

An active worker-day is eight hours. With a constant eligible crew, workdays = final labor hours ÷ (8 × actual eligible crew). Actual time and labor are recorded in the F11 time system; workdays are not automatically consecutive calendar days. Changes in crew availability are reflected by actual credited hours rather than assumed maximum staffing.

| Material or method | Reference calendar waiting period |
|---|---:|
| Timber | 0 days |
| Masonry and mortar | 7 days |
| Earthen construction | 14 days |
| Concrete | 28 days |

Add applicable waiting or curing once to elapsed time; never include it in labor hours, pay it as labor, or reduce it because the crew is larger. Use waiting only when the chosen construction or repair method requires it. For example, a 2,000-hour family house at eight eligible workers requires 31.25 workdays before any waiting. At ×0.41 it requires 820 hours, scale 7, at most six workers, or 17.083 workdays with six. A 2,000-hour masonry workshop at eight workers requires 31.25 workdays plus seven calendar waiting days. These are planning references; use actual schedules.

**Which days?** Waiting and curing days are elapsed mechanical days of 24 hours ([F11](Time%20and%20Actions.md#universal-calendar-standard-u19)). "Calendar waiting" here means time that passes without labor. It does not follow a setting's own day or week.

### U17-05 — Construction checks and failure

Use the F21 project contract and standard F22D §7 procedure: declare property permission/access, output and scope, dependencies, applicable scale, competency, supervisor, labor, workers, required material quantities, tools, workspace, waiting, difficulty, check stages, failure consequences, inspection and handover before starting. Missing eligibility or mandatory stock blocks affected work. Use D100 canonical resolution once per meaningful declared completion uncertainty or stage, not per hour or worker. A small repair (scales 1–3) normally has one check; ordinary construction (scales 4–7) normally has one check. Appropriate smaller projects may declare stages where F21 permits them; scale 8 and above must use stages:

1. Site preparation and foundation.
2. Structural construction.
3. Enclosure.
4. Installation of services.
5. Finishing.

Do not impose fixed labor percentages across these stages. The qualified routine crafting guarantee does not displace the specific ordinary construction check procedure. Default failed stage, absent a more specific established or previously announced consequence: spent time and consumed material stay spent; record Failed / Pending Rework; independent later stages may proceed only when dependencies and prerequisites allow. Retry the failed stage as a new attempt with its applicable labor and additional required material; retain usable completed work where appropriate. Every required stage must succeed before the structure receives its intended function. A failed check is not automatic destruction; use the applicable declared consequences or canonical critical-failure rule (natural 100). Stage status is not building condition: classify property condition only under F22C event/deterioration criteria. Inspection and handover establish the facility record, not automatic delivered service.

### U17-06 — Large construction projects

Final adjusted projects exceeding 20,000 hours must be divided into independently executable subprojects, each at most 20,000 hours, with separate IDs/declared hours, stage plans, crews (at most 20 each), competency, materials/reservations, checks, dependencies and completion records. Work may proceed sequentially or concurrently with genuinely separate eligible resources, never double-booked crews or stock. The whole project is finished only after all required subprojects complete. Source example: a 30,000-hour wall can have two 15,000-hour subprojects, each scale 10 and at most 20 workers, 93.75 workdays each at full crew before waiting. No scale 11 or crew above 20 exists.

### U17-07 — Construction materials and procurement

Use one authoritative stock ledger (F17/F20), F18 actual trade, and F21 project tracking. Determine each stage's material requirements once before work (GM establishes missing required quantities, for that project only, under D9); record the unit, condition, custody, source, quantity, stage and whether supplied, short or unknown. Check usable existing and recovered stock; count each lot only once. Reserve eligible delivered materials, not quotes or unfulfilled orders. Obtain shortfalls via actual allowed transactions; use catalogue packages and retain leftovers. Consume as work progresses; record lost or spent material even on failure; release unused reservations when the project ends. Do not recompute the bill of materials on a detail change or duplicate purchases or allocations; an unverified requirement or mandatory shortage blocks the affected stage. Source F22H retains all 17 material forms MAT-086–102, four existing conversions MAT-001/003/047/048, approved form/trade-unit/package definitions (DR-14), scoped RF-05/RF-07 price approvals, and six equipment records. No new physical quantities, stock, equipment approval, eligibility, mass or value is implied by a definition; all unapproved specifications and inventory/price reconciliation retain their original status. Preserve the project worksheet and material planning exercise below as detailed source procedures without activating provisional quantities.

### U17-08 — Infrastructure construction

The following provisional adjustable gameplay rates remain available for game-specific adoption; F22D §6.4a and §6.4b retain all reference examples, competency mappings, findings and the individual scope of their prior approvals. Use the applicable reference basis once before method/site adjustment and scale determination.

| Infrastructure | Reference labor |
|---|---:|
| Lined well | 10 hours/ft |
| Water line | 0.60 hours/ft |
| Latrine or sanitary shelter | 24 hours each |
| Sanitation system | 80 hours each |
| Small power installation | 40 hours/kW |
| Electrical wiring | 0.10 hours/ft |
| Gravel road (10 ft wide) | 0.60 hours/ft |
| Fence | 0.30 hours/ft |

These are game abstractions; missing quantities, designs, equipment and unspecified infrastructure rates are not supplied automatically.

### U17-09 — Mixed construction crews

Retain optional DR-06 reference composition for valuing a mixed crew: 15% qualified lead labor, 35% skilled labor, 50% general labor. Under the original source profile the skilled band is one competency level below the lead, with level I floor, and the general band uses its source level-II valuation; the detailed source example, qualifications and availability limitations are below in §6.2. A wage share is not a competency exemption or a guarantee of crew availability. For valuation only, multiply weighted worker-day wages by actual labor hours ÷ 8; curing is not labor and required supplies or hirer provisions are separate stock/obligations. Preserve existing Blackbox wage references 2/3/5/8/12 VU and RF-32 playtest finding, rather than establishing universal wages or currencies. Each game determines wage schedules and transactions under its economy. With a level-V mixed crew at 6.10 VU/day, the reference 2,000-hour house has 1,525 VU in labor, not an automatically offered price.

### Cross-system application

U17-31 and U17-32 are documented in [Optional Rules](Optional%20Rules.md#u17--construction-agriculture-property-and-facilities-configuration): project time, competencies, inventory, crafting, survival, economy and hirelings retain their owning rules; facility operation and condition are in [Property and Facilities](Property%20and%20Facilities.md). Settlement governance, population and factions are outside this approval. See U17-33 in Optional Rules for reconciliation of historical conflicting references. Preserve all original source texts and status qualifications below; this approval is not a numerical recalibration, mandatory era profile, or certificate of final human playtest/balance.

Original approval and playtest statuses retained. All values are fictional tabletop references. Later approved rulings govern earlier working defaults. Historical analysis does not establish gameplay completeness. The 17 material forms, four existing conversions, six equipment records and their pricing dependencies remain pending structured-data reconciliation with the three era inventories.

Source: [Mechanics/Crafting-and-Construction/F22-Construction-and-Settlements.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Mechanics/Crafting-and-Construction/F22-Construction-and-Settlements.md) · blob `37ac516f202282d4e9e65955cac39a3eb9680fc1`.

# F22 Construction and Settlements

This file is the tabletop authority for this subject (historical source: DESIGN-NOTES F22, not compared line by line); delegated working foundation, not final publication. Existing shared mechanics remain authoritative.

## Settlement record
Stable ID, location/map, population, leadership, housing, water, sanitation, food, energy, healthcare, workshops, storage, education, trade, labor, morale and infrastructure. Separate installed capacity, operational capacity, demand and actual service. Ownership/access and stock reference F17/F20. No prescribed political system.

## Settlement scale (U18-02)

The Foundation defines no settlement size categories. A settlement's scale is its declared population, plus any label the GM finds useful ("hamlet", "station", "ward"). The label has no mechanical effect. Capacity comes from facilities, staff and inputs. Population matters only where a rule already reads it, such as water, sanitation and food demand at population ÷ 10 service units a day.

## Available labor (U18-03)

A **labor-day** is eight active hours of one eligible worker. At each scheduled review the GM establishes the labor available for the interval until the next one, by either or both of:

- **Recorded workers:** the actual available time of named or listed workers.
- **A declared labor pool:** one number of labor-days for workers who are not listed.

Then:

1. **Everything draws on the same labor.** Projects, facility staffing, upkeep, farming and other work each take their labor once. A listed worker is not also inside the pool number, and time already reserved elsewhere (for example a household's own work under [Agriculture](Agriculture.md)) is not available again.
2. **It is time, not stock.** Labor-days still unused when their interval ends are gone. Completed work and accumulated project progress are kept. An extra review prompted by an event does not end the interval: continue with what is left, changed only for workers who actually arrived, left or became unavailable.
3. **It is not qualification.** A pool never satisfies a competency, supervision, crew maximum, tool or workspace requirement. Where a job needs a qualified worker, establish that one exists.
4. **When labor runs short,** work beyond it waits, or a facility runs at the capacity its remaining staff support. Nothing further happens automatically.

**Population and labor.** The Foundation supplies no conversion from population to labor. A campaign may configure one, such as a fraction of the population counted as available workers. The GM records the conversion, what it covers and its interval before using it. It is that campaign's value, not a Foundation default. It only produces the pool number; the four rules above still apply.

**Changing the interval.** Available labor depends on who can work and how much in-game time passes, never on how often reviews are held. Declare each interval's labor for its actual length: workers who supply 60 labor-days in four weeks supply 30 in two weeks and 120 in eight. Never declare labor for the same stretch of time twice.

Keep a labor number only where labor is a real constraint. Otherwise skip it.

**Example.** At Stillwater's four-week review the GM declares a pool of 60 labor-days and lists one named engineer with 20 of her own. The mill's staffing takes 25 from the pool and a new cistern takes 30, leaving 5. The cistern's qualified lead is the engineer, whose 20 days are counted separately. A proposed 15-day fence repair does not fit; the players choose to delay it. The 5 spare days do not carry into the next interval.

## Settlement condition and review (U18-04)

**There is no overall condition score.** Read a settlement's condition from the records it already has, and say it in a sentence:

| Question | Existing record |
|---|---|
| Are needs being met? | Service ratings 0 to 6, or the simple utility states ([Property and Facilities](Property%20and%20Facilities.md#u17-29--detailed-facility-capacity)) |
| How are people taking it? | Morale 0 to 6 ([Optional Rules, F28.6](Optional%20Rules.md#invariants-and-approved-calibration)) |
| Can goods be had? | Market state (F18C) and, where used, the [availability profile](Resource%20Depletion%20and%20Availability.md) |
| What is wrong or pending? | F24 events, facility condition and backlog, open projects and disputes |

Never add, average or convert these into one number. Use only the records the campaign keeps.

**Review interval.** The campaign or the GM chooses how often a settlement is reviewed, to suit the campaign's requirements, and measures the interval in in-game elapsed time (F11). Faction and property review intervals are chosen the same way and may differ. Any interval is allowed, settlements may differ, and a major event may prompt a review at any time. Write the interval on the settlement sheet. A change of interval applies from the next scheduled review onward and does not change the labor available for time already declared.

**At a review:** post arrivals, departures and other events since the last review; update the services in use; apply the morale triggers; set the labor available if a new interval begins; then check projects and due events. Each event is counted at one review only, however often reviews happen. If nothing meaningful changed, there is nothing to record. A review does not itself advance a project, complete a work interval or bring forward annual maintenance. The morale trigger for an essential service at 2 or lower reads the current state, so a lasting shortage can count at each review; with a short interval morale falls faster. Choose the interval with that in mind.

**Continuity.** The settlement keeps its identity, records and history through a change of leader, name or controlling faction. Abandonment and disputed ownership follow [U17-22](Property%20and%20Facilities.md#u17-22--abandonment-and-disputed-ownership).

## Construction and operations
**Named facilities.** For a named facility (the 14 mapped in F22D), the hours, crew, scale and stages come from [Construction](#1-extension-of-the-approved-ladder) (F22D) (author decision DR-09, 2026-12-09); the generic size classes in the restated §7.4 rule apply only where F22D has no mapping.
Use F21 project contract with land/access, dependencies, labor, materials, tools, elapsed minimum, inspection and handover. Completed construction creates facility record, not automatic service. Operational capacity=min(installed capacity, staffing-supported capacity, input-supported capacity) in consistent service units; unavailable prerequisite can reduce to0. Demand shortfall=max(0,demand−delivered), delivered=min(demand,operational capacity). Declare staffing and upkeep per interval; no double-booked workers or stock. Maintenance/repair uses F21. Population changes through recorded arrivals, departures and other fictional events; no negative population, no automatic demographic rates.
## Governance and modes
Leadership/authority F16, factions F23, markets F18, world events F24. Standard summary and project queue; Advanced capacity, labor and upkeep; Simulation linked production and population trends. Example clinic installed capacity10, staffing6, supplies4 delivers at most4 service units; construction alone does not create care. Settlement sheet, map, facility and population tracker. Provisional capacity abstraction requires F36 calibration; actual construction and service tables remain production content.

## Approved calibration (2026-11-25)
The user-approved numbers stated in this file govern (historical source: DESIGN-NOTES, Outstanding work 7.4 (construction)). Full source parity is not verified; a value stated neither here nor in another tabletop file is unresolved.

## Construction, facilities and other rules

F21 governs project requirements, labor and completion. F22 records the resulting facility and assesses its operating service separately; a completed facility keeps its identity during disruption and is configured separately for operation. F17 and F20 govern materials and supplies. Never book a worker twice across a project and a facility, or charge upkeep twice. F11 governs time, F13 harm, F16 authority, F18 trade and F23 factions. A service shortfall is recorded; it does not by itself cause casualties, damage, population change, morale penalties, faction consequences or political control. F23 may use a recorded facility service without debiting facility resources again. F22A applies these capacity and project records to individual and shared premises.

## Current calibration pointer (2026-11-30 reconciliation)
[Property and Facilities](Property%20and%20Facilities.md) contains the owner-approved working service-unit, service-rating, labor and upkeep defaults; the morale triggers are in [Optional Rules, F28.6](Optional%20Rules.md#invariants-and-approved-calibration) and the review interval is chosen by the campaign or GM (U18-04, above). Use them where applicable rather than assuming generic unit conversion or upkeep is absent. These are fictional abstractions, playtest required; specialized facility inputs, detailed yields and scenario-specific service data remain production work. No changes to the numerical defaults. A service shortfall alone does not automatically create casualties, hostility or population change; apply the recorded review rules and actual fictional events.

## Maintenance interval pointer (2026-12-07)
Routine maintenance is annual, 10% of construction labor hours, labor only, with the backlog and recovery procedure of Rules/World-Systems/F22C-Property-Maintenance-and-Deterioration.md. DESIGN-NOTES 8.4 was amended to match by author decision.


---

Source: [Mechanics/Crafting-and-Construction/F22D-Construction-Scale-Extension-and-Facility-Mapping.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Mechanics/Crafting-and-Construction/F22D-Construction-Scale-Extension-and-Facility-Mapping.md) · blob `aade12c70f20e24630f66c8acb4b0bfbe70781e5`.

<a id="f22d--construction-scale-extension-and-facility-mapping-proposed-d7"></a>
# F22D — Construction scale extension and facility mapping (Mixed, classified by provision; CF-297)

Status: **Mixed; classified by provision (CF-297). Approved by the author on 2026-12-07 as adjustable defaults (values calibrated under FEX-35): scales 8 to 10, supervising leads, mandatory stages from scale 8, the 14 facility mappings, 2.0 hours per square foot and the complexity factors. Section 6 is Provisional within its located decisions (author Option B, adjustable defaults with documented findings): the crew mix (DR-06), the profile, site and curing factors and the stacking calculation (DR-07), the infrastructure rates (DR-08, provisional) and the source-authority and size-class precedence (DR-09). Any part of section 6 that no located decision approves remains Proposed.** Developed under the author's decision of 2026-12-07 ("approved to develop, not automatically approved as final mechanics"). DESIGN-NOTES 7.4 is not edited. Every typical area and complexity factor is an ASSUMPTION for approval; facilities are illustrative sizes, not canon.

## 1. Extension of the approved ladder
**OD-29 — owner-directed source recovery.** The original scales 1–7 are restored exactly from [DESIGN-NOTES §7.4](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Development/DESIGN-NOTES.md#74-crafting-and-construction-math-approved-2026-11-25--user-decision-provisional-calibration-playtest-required), blob `e6530996cc1ce96d8a65fa3802650baa477e73e5` (approved 2026-11-25; provisional calibration). The later approved scales 8–10, actual era/site-adjusted hours, crew maxima, competency and mandatory major-stage rules remain controlling. Use the first scale whose labor-hour ceiling covers final labor hours; the ceiling is not a requirement to spend that many hours. The superseded source generic crew sizes and older repair/quality wording are not reactivated.

| Scale | Labor-hour ceiling | Max workers | Required competency level |
|---:|---:|---:|---|
| 1 | 2 | 1 | None |
| 2 | 6 | 1 | I |
| 3 | 16 | 2 | II |
| 4 | 40 | 2 | III |
| 5 | 120 | 3 | III |
| 6 | 400 | 4 | IV |
| 7 | 1,200 | 6 | V |

The approved adjustable extension follows; its Labor hours column is likewise a ceiling.

Source: [owner-approved tabletop OD-29](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/commit/2098e1e8971a0068089db2eefc2a8a04bd32610d), adopted in Cindrix Foundations by owner direction 2026-12-18; playtest required.

| Scale | Labor hours | Max workers | Competency | Example |
|---:|---:|---:|---|---|
| 8 | 3,000 | 8 | V | family house, barn, workshop, office |
| 9 | 8,000 | 12 | V, plus a supervising lead | clinic, school, kitchen or restaurant, hall, warehouse |
| 10 | 20,000 | 20 | V, plus a supervising lead | multi-unit residence, industrial hall |
Scales 8 to 10 follow the existing rules unchanged: elapsed minimum = hours / crew (up to the maximum) plus curing; one D100 per declared stage; the competency gate and one level short under supervision at -10. A supervising lead (for scale 9 and above) holds competency V in the lead discipline or the source game's catalogue competency DZ-P-001 Reconstruction engineering practice (P). Stages are required at scale 8 and above (F21 already allows them from scale 5): site and foundation, structure, enclosure, services, finish. No percentages are fixed.

## 2. Hours per facility
Labor hours = typical floor area x hours per square foot x complexity factor.
- Hours per square foot: **2.0 for low-mechanization hand building (ASSUMPTION within the 2 to 2.5 range reported for hand-built houses; Open Source Ecology, a secondary source)**. The mechanized figure is **0.82** (SOURCE: US Bureau of Labor Statistics 1969, 1,337 on-site man-hours for a 1,622 sq ft new house). The mechanized figure is shown for comparison only, because the base is the low-mechanization base.
- Complexity factor (ASSUMPTION): 0.75 simple shells (hut, storage, barn, warehouse), 1.00 ordinary enclosed buildings, 1.25 buildings with equipment or services (workshop, school), 1.50 service-loaded buildings (kitchen, clinic, industrial hall).

| Facility | Typical area (sq ft) | Factor | Labor hours | Mechanized comparison | Scale | Crew max | Full-crew workdays (exact ratio and estimate) | Annual upkeep hours (F22C) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Shelter hut | 150 | 0.75 | 225 | 92 | 6 | 4 | 225 / 32 ≈ 7.0 | 22.5 |
| Small dwelling | 400 | 1.00 | 800 | 328 | 7 | 6 | 800 / 48 ≈ 16.7 | 80 |
| Family house | 1,000 | 1.00 | 2,000 | 820 | 8 | 8 | 2000 / 64 ≈ 31.3 (exactly 31.25) | 200 |
| Granary or storage | 600 | 0.75 | 900 | 369 | 7 | 6 | 900 / 48 ≈ 18.8 | 90 |
| Barn | 2,000 | 0.75 | 3,000 | 1,230 | 8 | 8 | 3000 / 64 ≈ 46.9 | 300 |
| Workshop | 800 | 1.25 | 2,000 | 820 | 8 | 8 | 2000 / 64 ≈ 31.3 (exactly 31.25) | 200 |
| Office | 800 | 1.00 | 1,600 | 656 | 8 | 8 | 1600 / 64 ≈ 25.0 | 160 |
| Kitchen or restaurant | 1,200 | 1.50 | 3,600 | 1,476 | 9 | 12 | 3600 / 96 ≈ 37.5 | 360 |
| Clinic | 1,500 | 1.50 | 4,500 | 1,845 | 9 | 12 | 4500 / 96 ≈ 46.9 | 450 |
| School | 1,500 | 1.25 | 3,750 | 1,538 | 9 | 12 | 3750 / 96 ≈ 39.1 | 375 |
| Warehouse | 3,000 | 0.75 | 4,500 | 1,845 | 9 | 12 | 4500 / 96 ≈ 46.9 | 450 |
| Community hall or headquarters | 2,500 | 1.00 | 5,000 | 2,050 | 9 | 12 | 5000 / 96 ≈ 52.1 | 500 |
| Multi-unit residence (8 units) | 4,800 | 1.00 | 9,600 | 3,936 | 10 | 20 | 9600 / 160 ≈ 60.0 | 960 |
| Industrial hall | 6,000 | 1.50 | 18,000 | 7,380 | 10 | 20 | 18000 / 160 ≈ 112.5 | 1,800 |

Eleven of the fourteen exceed the original scale 7 ceiling of 1,200 hours. Infrastructure without floor area has its own labor basis in section 6.4.

## 3. Competencies, materials and equipment (existing records only)
- **Competencies:** Carpentry G-041, Masonry G-042, Plumbing fundamentals G-043, Roofing G-044, Insulation and weatherproofing G-046, Building maintenance G-047 (the natural lead for F22C routine maintenance), Site measurement G-050, and the source game's catalogue competencies (see Catalogue Interfaces) Earthen construction DZ-G-050, Dry stone construction DZ-G-051 and Reconstruction engineering practice DZ-P-001. The governing skill is Construction (INT). Ownership of tools confers no competency.
- **Materials already catalogued:** softwood MAT-001, hardwood MAT-002, plywood MAT-003, wood screw MAT-012, nail MAT-016, hinge MAT-018, mild steel stock MAT-006, prepared paint MAT-035, prepared clay MAT-046, sand MAT-047, gravel MAT-048, prepared mortar material MAT-049, stone stock MAT-050, process water MAT-077. No quantities are proposed here; they belong to the construction materials reconciliation block.
- **Later F22H reconciliation.** The earlier gaps in roofing, insulation, glazing, plumbing, power, binders, fixtures, structural sections and ventilation now have forms MAT-086–102. See F22H §§8–9 for the limits of approval. Forms alone supply neither quantities nor stock.
- **Equipment already catalogued:** 25 ft tape measure TL-0014, 48-inch box level TL-0015, 12-inch combination square TL-0016, 18-inch hand saw TL-0022, nonstructural masonry hand tool set CT-014 (Proposed), plus hammer, shovel, wheelbarrow, ladder, axe and chisel entries in the market tools file. **Absent:** scaffolding, hoist, formwork, crowbar, mattock, trowel, plane. The 13 specialist crafting tools remain Proposed and are not used here.

## 4. Consequences for the author
1. In the source game's reference configuration the labor-only cost of a family house at the required level wage is up to 3,000 VU (2,000 hours at the competency V wage of 12 VU per 8-hour day; an upper bound because crews can be mixed), against starting funds of 100 VU. Ownership by purchase or building from funds is out of reach for starting characters; custody, shared construction and agreements are the realistic routes. This is a consequence, not a price anchor.
2. A 2,000-hour house has a 200-hour annual reference only in optional F22C detail, before the household exemption. Standard uses §6d without an annual ledger.
3. Use [Property and Facilities](Property%20and%20Facilities.md) F22F §§8–10 for utility needs, operation and function-specific capacities.

## 5. Open decisions
Approved: scales, the 2.0 hours per square foot, complexity factors, typical areas, supervising leads. See DR-06 for crew mix, DR-07 for profile, site and curing defaults and DR-08 for provisional infrastructure rates. The service-unit rule is replaced by the function-specific capacities of block D.

<a id="6-crew-valuation-profile-mechanization-and-infrastructure-proposed-added-2026-12-07"></a>
## 6. Crew valuation, profile mechanization and infrastructure (Provisional adjustable defaults, DR-06 to DR-09; added 2026-12-07)
The author approved scales 8, 9 and 10, supervising leads at 9 and 10, mandatory declared stages from scale 8, the 14 facility mappings, 2.0 hours per square foot (low mechanization) and the complexity factors as **adjustable defaults**. This section adds the pieces the author required. Crew shares, profile factors, site factors, curing days and infrastructure rates began as assumptions subject to the decisions below (the Core factor is the BLS 1969 ratio, 0.82 / 2.0).

### 6.1 Five things kept apart
**Labor hours** (work content), **elapsed time** (labor hours divided by crew, at 8 hours per worker-day, plus curing and waiting that more workers cannot shorten), **crew availability** (the ladder maximum is a ceiling, not a promise), **equipment and materials** (needed before a stage starts; a missing one blocks the stage, it does not add hours), and **site conditions and complexity** (multiply labor hours: easy 0.90, ordinary 1.00, difficult 1.25, severe 1.50, on top of the facility complexity factor). Curing defaults: timber frame 0 days, masonry or mortar 7, earthen 14, concrete 28.

### 6.2 Mixed-competency crew value (profile value unit)
Valuing every hour at the specialist wage overstates cost. Standard crew mix by labor hours: **15% lead at the required level, 35% skilled one level below, 50% general labor at level 2**. With wages 2, 3, 5, 8, 12 VU per 8-hour day the blended wage per worker-day is level 1: 2.50, level 2: 2.65, level 3: 3.30, level 4: 4.45, level 5: 6.10 VU. A family house (2,000 hours) is 1525 VU at this mix against 3000 VU if every hour were paid at level 5. Starting funds (100 VU) still cannot buy it, so custody, shared construction and agreements remain the realistic routes. The mix is an **adjustable default** (author decision DR-06, 2026-12-08), not a mandatory distribution. A crew with a different composition uses its own shares with the same approved wage table: wage per worker-day = lead share × wage of the required level + skilled share × wage one level below (never below level 1) + general-labor share × wage of level 2; value = labor hours ÷ 8 × that wage. Shares must be exactly lead, skilled and labor, none negative, totalling 100%.

Pricing does not establish crew eligibility. Check the competency gate and supervision separately, including the supervising lead at scales 9 and 10. A zero lead share in a valuation supplies no permission to bypass those requirements.

Worked example, family house (2,000 hours, 250 worker-days, required level 5; wages 12, 8 and 3 VU for lead, skilled and general labor): the default 15/35/50 gives 1.8 + 2.8 + 1.5 = 6.10 VU a day and **1,525 VU**. A non-default 30/30/40 gives 3.6 + 2.4 + 1.2 = 7.20 VU a day and **1,800 VU**. Boundaries: 100% lead gives 12.00 a day and 3,000 VU (the all-specialist upper bound); 50% skilled and 50% general labor with no lead gives 5.50 a day and 1,375 VU. That last figure is a cost comparison only. Under R-03.1 a gated stage cannot proceed without its required qualified lead and supervision.

**Recorded finding RF-32 (unresolved; not a decision that the table is wrong).** In the approved wage table general labor (level 2, 3 VU a day) is paid more than the lead and skilled roles at required level 1 (lead 2, skilled 2), and more than the skilled role at required level 2 (lead 3, skilled 2). Blended wages for levels 1 and 2 (2.50 and 2.65) include this effect. No economic explanation is assumed and it is not assumed to be intentional. No wage floor, new wage or balancing change is made. The final comprehensive audit must determine whether the inversion is intentional, economically justified, or caused by inconsistent source tables.

### 6.3 Profile mechanization
Hours in section 2 are the low-mechanization base. Multiply by the profile factor: the **method factor** of the construction method the campaign selects for the project (a technology configuration value, independent of currency, economy and character development; the Blackbox reference bundles supply **0.41** for powered tools, delivered materials and machine excavation (BLS 1969 mechanized house 0.82 h/sq ft), **0.70** for some powered tools and salvaged machinery with fuel and parts uncertain (ASSUMPTION), and **1.00** for hand tools and draft animals, the 2.0 h/sq ft low-mechanization base). The ladder scale is read from the **profile-adjusted** hours. **The crew maximum is that scale's own** (N-1, author direction 2026-12-09): a profile factor that moves a project to a lower scale gives it that scale's smaller crew maximum, one that moves it to a higher scale the larger, and the same crew maximum is used for every scheduling and elapsed-time figure. Hours, the ladder and curing are unchanged. A community that regains machinery earns the factor of the more mechanized profile for projects that use it (0.70 in the Blackbox reference profiles), which is a campaign fact the table does not decide.

| Facility | Scale (base) | Profile-supplied values (slot; see [Campaign Profiles](Campaign%20Profiles.md#pt-10)) |
|---|---|---|
| shelter hut | 6 | PS-107 |
| small dwelling | 7 | PS-108 |
| family house | 8 | PS-109 |
| granary or storage | 7 | PS-110 |
| barn | 8 | PS-111 |
| workshop | 8 | PS-112 |
| office | 8 | PS-113 |
| kitchen or restaurant | 9 | PS-114 |
| clinic | 9 | PS-115 |
| school | 9 | PS-116 |
| warehouse | 9 | PS-117 |
| community hall or headquarters | 9 | PS-118 |
| multi-unit residence | 10 | PS-119 |
| industrial hall | 10 | PS-120 |

### 6.3a Profile and site factors: author decision DR-07 and worked comparison
**Decision (DR-07, 2026-12-08, Option B).** The profile multipliers (the Blackbox reference profiles supply 0.41, 0.70 and 1.00), the site factors (easy 0.90, ordinary 1.00, difficult 1.25, severe 1.50), the curing durations (0, 7, 14, 28 days) and the stacking calculation (facility complexity already in the base hours, then profile, then site, each multiplying, no cap) are **adjustable defaults**. They are not universally validated construction productivity rates. Approved with five unresolved findings (RF-33 to RF-37); not fully validated or publication-ready. No cap, revised multiplier or new mechanic is added.

**Labor hours and elapsed time stay separate.** Final labor hours = baseline hours × profile factor × site factor (rounded once to a whole hour). Curing is calendar waiting. It is added to elapsed time only and is **never** added to labor hours, never paid as labor and never enters the VU crew value of DR-06. Elapsed time is given below only at the maximum crew of the ladder scale read from the final profile-adjusted hours (F22D 6.3, N-1), the one crew size the existing rules state for that scale; crew availability is a ceiling, not a promise, and no other crew size is assumed. Earlier versions of this table used the base scale's crew (8 workers) for every era; the Core rows that changed are listed in 6.3b.

Same baseline project, 2,000 hours (family house, timber frame, curing 0 days; and workshop, masonry or mortar, curing 7 days):

| Profile (factor) | Site (factor) | Final labor hours | Crew at scale | Labor days at that crew | Elapsed, family house | Elapsed, workshop |
|---|---|---:|---|---:|---:|---:|
| *Catalogue records relocated intact to the Blackbox reference configuration (era-labelled profile rows; CF-031). Records are supplied by the campaign's catalogue: see [Catalogue Interfaces](Catalogue%20Interfaces.md) and [archived originals](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Catalogues/Profile%20Rows%20-%20Construction.md).* | | | | | | |

Stacking is shown without any cap: on a 1,000-hour baseline the lowest combination (the lowest profile factor, easy) gives 369 hours and the highest (the highest profile factor, severe) gives 1,500, a spread of about 4.07 times. The difficult factor 1.25 is applied the same way. Elapsed-time figures for the factor 1.00 ordinary rows equal the section 6.3 table (31.2 and 38.2 days).

**Findings (all unresolved for final publication review; no evidence, explanation or justification is invented):** RF-33 limited evidentiary basis for the 0.41 factor (one 1969 house figure, 0.82 h per sq ft against 2.0, not validated against broader data); RF-34 no source for the 0.70 factor; RF-35 no source for the site factors; RF-36 no source for the curing durations; RF-37 uncapped stacking of modifiers. The final comprehensive audit must evaluate the evidentiary basis, cross-profile consistency, stacking behavior and practical gameplay consequences.

### 6.3b N-1: crew maximum follows the profile-read scale (author direction 2026-12-09)
**Direction.** F22D 6.3 reads the ladder scale from the profile-adjusted hours; the elapsed-time tables had used the crew maximum of the base scale instead. They now use the crew maximum of the scale actually read. Hours, the ladder (scales 1 to 10), the worker-day rule (labor hours / (crew x 8)), curing and the profile and site factors are unchanged; no crew size or multiplier is added.

**Family house at factor 0.41.** 2,000 x 0.41 = 820 hours is scale 7 (1,200 hours, 6 workers): 820 / (6 x 8) = **17.1 days**, curing 0. The earlier 12.8 days was 820 / (8 x 8), the crew of scale 8. The 0.70 factor (1,400 hours, scale 8) and the 1.00 factor (2,000 hours, scale 8) are unchanged, 21.9 and 31.3 days (31.25 exactly, shown to one decimal). All 14 figures at factor 1.00 are unchanged (the profile-read scale is the base scale); 17 of the 28 figures at factors 0.41 and 0.70 change, listed here (only these):

| Facility | Profile | Profile hours | Scale | Crew at scale | Previous elapsed days (base-scale crew) | Corrected elapsed days |
|---|---|---:|---:|---:|---:|---:|
| *Rows for the source game's 0.41 and 0.70 profile factors (profile hours, scale, crew, previous and corrected elapsed days) are relocated intact to the [Blackbox reference configuration](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Rules%20Setting%20Content/Construction%20-%20Setting%20Content.md) (CF-036). The rows at factor 1.00 are unchanged by the correction.* | | | | | | |

The required competency level of a scale that changes with the profile (for example the hut: scale 5 level III at factor 0.41 and scale 6 level IV at factor 1.00) is not addressed here and is not changed.

### 6.4 Infrastructure without floor area
Infrastructure is measured in its own unit with low-mechanization hours per unit (ASSUMPTION), then adjusted by profile and site like any facility. Examples use a stated quantity.

| Item | Unit | Hours per unit | Example quantity | Profile-supplied values (slot; see [Campaign Profiles](Campaign%20Profiles.md#pt-09)) | Lead competency | Level |
|---|---|---|---|---|---|---|
| hand-dug well, lined | foot of depth | 10 | 40 | PS-099 | G-043 or DZ-G-051 | 3 |
| water distribution, trenched | foot of line | 0.60 | 500 | PS-100 | G-043 | 3 |
| latrine pit and shelter | each | 24 | 1 | PS-101 | G-041 | 2 |
| septic or sanitation system | each | 80 | 1 | PS-102 | G-043 | 4 |
| small power installation | kW installed | 40 | 3 | PS-103 | G-071 or the source game's catalogue competencies DZ-G-047 (low-mechanization profile) or SL-G-011 (temporary power) | 4 |
| power wiring run | foot of run | 0.10 | 300 | PS-104 | G-071 or the source game's catalogue competencies DZ-G-047 (low-mechanization profile) or SL-G-011 (temporary power) | 3 |
| gravel track or road | foot of length at 10 ft width | 0.60 | 500 | PS-105 | G-050 | 2 |
| post-and-rail fence | foot of length | 0.30 | 1000 | PS-106 | G-041 | 1 |

F22H §§8–9 now identify pipe, building wire and sanitary forms and the applicable pricing rules. The labor rates do not specify required quantities. Report a labor-only floor until all required quantities and valuations are known. That floor cannot clear a material shortage. Power installations above a few kW and large water systems are not mapped.

### 6.4a Infrastructure rates: author decision DR-08, worked examples and findings
**Decision (DR-08, 2026-12-08, Option B; provisional).** All eight rates in 6.4 are retained without modification as **unsourced, adjustable gameplay defaults**. They are not verified engineering or construction standards. No rate, modifier, multiplier or mechanic is added. The infrastructure subsystem is **not** declared reconciled, gameplay-complete or publication-ready.

**Worked examples.** Each uses the existing formula: baseline hours = rate × quantity; profile hours = baseline × profile factor (the Blackbox reference profiles supply 0.41, 0.70 and 1.00), rounded to a whole hour; site factor ordinary 1.00 except the last column, which applies the severe site factor 1.50 to the factor 1.00 figure. **The quantities are example inputs only, not canonical requirements.**

| Item | Unit | Example input quantity | Hours per unit | Baseline hours | Profile-supplied values (slot; see [Campaign Profiles](Campaign%20Profiles.md#pt-08)) |
|---|---|---|---|---|---|
| hand-dug well, lined | foot of depth | 40 | 10 | 400 | PS-091 |
| water distribution, trenched | foot of line | 500 | 0.60 | 300 | PS-092 |
| latrine pit and shelter | each | 1 | 24 | 24 | PS-093 |
| septic or sanitation system | each | 1 | 80 | 80 | PS-094 |
| small power installation | kW installed | 3 | 40 | 120 | PS-095 |
| power wiring run | foot of run | 300 | 0.10 | 30 | PS-096 |
| gravel track or road | foot of length at 10 ft width | 500 | 0.60 | 300 | PS-097 |
| post-and-rail fence | foot of length | 1000 | 0.30 | 300 | PS-098 |

Values in VU at the DR-06 default crew mix are in the 6.4 table and are unchanged.

**Competency mapping review.** Read the original coverage notes below with §6.4b. The D1 assignments govern. Related IDs are not substitutes.

| Item | Mapped lead competency | Assessment | Registry note | Related ids in the registry |
|---|---|---|---|---|
| hand-dug well, lined | G-043, DZ-G-051 | mismatch in part | G-043 is Plumbing fundamentals (not excavation); DZ-G-051 Dry stone construction fits the lining only | DZ-G-019 |
| water distribution, trenched | G-043 | consistent | G-043 Plumbing fundamentals fits pipe laying | none |
| latrine pit and shelter | G-041 | partial | G-041 Carpentry fits the screen and shelter, not the pit or lining | DZ-G-022 |
| septic or sanitation system | G-043 | consistent in part | G-043 Plumbing fundamentals fits tank connections and field piping; sanitation competencies also exist | DZ-G-021 |
| small power installation | G-071 or the source game's catalogue competencies DZ-G-047 (low-mechanization profile) or SL-G-011 (temporary power) | remapped (D1) | D1 (2026-12-09) maps electrical work to G-071 Electrical fundamentals, DZ-G-047 Low-power electrical distribution (low-mechanization profile) and SL-G-011 Temporary power distribution (temporary installations), both source-game catalogue competencies; G-043 no longer applies | G-071, DZ-G-047, SL-G-011, G-073, G-074 |
| power wiring run | G-071 or the source game's catalogue competencies DZ-G-047 (low-mechanization profile) or SL-G-011 (temporary power) | remapped (D1) | D1 (2026-12-09) maps electrical work to G-071 Electrical fundamentals, DZ-G-047 Low-power electrical distribution (low-mechanization profile) and SL-G-011 Temporary power distribution (temporary installations), both source-game catalogue competencies; G-043 no longer applies | G-071, DZ-G-047, SL-G-011 |
| gravel track or road | G-050 | partial | G-050 is Site measurement (measuring, not grading or surfacing) | DZ-G-053 |
| post-and-rail fence | G-041 | consistent | G-041 Carpentry fits posts, rails and fixing | none |

**Material dependencies (reference only; no quantity, price or record is created or duplicated).**

For detailed procurement, leave undefined quantities open. The provisional labor rates do not establish material quantities or approve proposed stock. DR-14 approves forms and unit definitions only within its scope. Use §9 for later pricing decisions.

| Item | Materials already named in existing or Proposed records, and what is undefined |
|---|---|
| hand-dug well, lined | lining stone MAT-050 and mortar MAT-049 exist; binder MAT-100 is a DR-14 form; quantity per foot undefined |
| water distribution, trenched | pipe MAT-093 and MAT-094 have approved forms under DR-14; quantity per foot of line undefined |
| latrine pit and shelter | timber MAT-001 and nail MAT-016 exist; no lining or fixture requirement stated; MAT-096 is a DR-14 fixture form |
| septic or sanitation system | no tank record; MAT-093 and MAT-094 pipe and MAT-096 fixture have approved forms; no quantities |
| small power installation | building wire MAT-095 has a DR-14 form. The power source, battery and control equipment appear only in market catalogues and F22D does not say whether they are part of the installation |
| power wiring run | building wire MAT-095 has a reference of 1 VU per foot under RF-05; quantity per foot of run undefined |
| gravel track or road | gravel MAT-048 exists (trade unit cubic yard in F22H); depth of surfacing undefined, so volume cannot be computed |
| post-and-rail fence | timber MAT-001 (board foot is a Proposed trade unit) and nail MAT-016 exist; posts and rails per foot undefined; no fence wire record |

**Historical findings (RF-38 to RF-43), before D1, DR-14 and RF-05/07.** D1 settles RF-39/40. For RF-41 the forms and applicable pricing decisions above supersede the original status. RF-42 quantities and RF-43 method applicability remain separate. Original review follows. RF-38 the eight labor rates are unsourced. RF-39 the electrical items (small power installation, power wiring run) are mapped to G-043 Plumbing fundamentals and no electrical competency is mapped although electrical competencies exist in the registry; this is blocking for gameplay completeness and publication readiness but does not block the provisional approval of the rate table. RF-40 the well, latrine and gravel track mappings cover only part of the work. RF-41 pipe, building wire and sanitary materials exist only as Proposed F22H records and are not approved. RF-42 no per-unit material quantities are defined for any of the eight items. RF-43 the era and site factors are applied to infrastructure as if it were a facility, though some rates are method-specific (a hand-dug well has no machine-dug alternative in Core).

### 6.4b Competency mapping: author decision D1 (2026-12-09)
**Decision (D1, approved).** Electrical work (small power installation, power wiring run) is led by an existing electrical competency by profile: G-071 Electrical fundamentals (any profile; the default for the 0.41 and 0.70 factors), the source game's catalogue competency SL-G-011 Temporary power distribution (temporary installations) and the source game's catalogue competency DZ-G-047 Low-power electrical distribution (low-mechanization profile). No competency is created. Required levels, hours, rates and mixed-crew values are unchanged.

**Excavation and grading are general labor under the designated lead.** Digging the well shaft, the latrine pit and trenches, and grading a gravel track need no competency of their own; they are done by the general-labor share of the crew (6.2) under the lead competency in the 6.4 table (well: G-043 or DZ-G-051; latrine pit: G-041; gravel track: G-050). The lead competency governs the check for the whole project, and no excavation gate is added.

**Low-mechanization maintenance note.** Once built, a well, latrine and track in a low-mechanization profile are kept up by the existing maintenance competencies (source game's catalogue keys): DZ-G-019 Manual well maintenance (well), DZ-G-022 Composting sanitation (latrine pit) and DZ-G-053 Community road maintenance (gravel track). They are maintenance competencies and do not lead construction.

Findings RF-39 and RF-40 are closed by this decision.

### 6.5 DESIGN-NOTES 7.4 reconciliation
After verification, DESIGN-NOTES 7.4 carries a pointer that the 1,200-hour ceiling is the **approved ladder**, and that scales 8 to 10 and the crew, profile and infrastructure procedures here extend it as author-approved defaults. The approved rows and the rule text are unchanged.

### 6.5a Source authority and generic size-class reconciliation (author decision DR-09, 2026-12-09)
**Decision (DR-09, Option B).** F22D is confirmed as the authoritative source for named-facility construction requirements. The generic classes in DESIGN-NOTES 7.4 remain rough defaults for structures without an applicable approved mapping. Approved F22D values and the 7.4 values are both unchanged; no value is replaced, no formula added. Approved with documented unresolved findings (RF-44 to RF-48); not fully reconciled or publication-ready.

**Precedence note.** F22D governs a named facility. DR-09 approves named-facility precedence; section 6 is mixed, not blanket Proposed or blanket Provisional. DR-06 crew mix, DR-07 profile/site/curing and DR-08 infrastructure rates retain their scoped provisional status, subject to later U17 decisions; all other unapproved portions stay Proposed. Historical examples of crew counts are reference only where superseded by U17. The precedence applies to the approved named mappings and applicable scoped provisions.

**Precedence.** 1. The approved F22D named-facility mapping. 2. Applicable approved structure-specific rules (the only one found is the F22D 6.4 infrastructure rates, provisional under DR-08). 3. The generic 7.4 size class when no authoritative mapping exists. A generic value remains appropriate for structures such as the cabin and shed that have no F22D row. **The shed is therefore mapped (RF-46):** generic Small class, 40 base hours, crew 2, with profile hours and the ladder scale read from the 6.5b table (Small row) exactly as for any unmapped structure; no F22D row or new value is needed. F22D rows carry no separate identifier, so the row name is used below.

| Structure | F22D row | Generic class | Generic hours | F22D hours (low-mechanization base) | Difference | Percent of generic | Crew generic / F22D | Authority |
|---|---|---|---:|---:|---:|---:|---|---|
| latrine | F22D 6.4 item: latrine pit and shelter | Small | 40 | 24 | −16 | −40.0% | 2 / not stated | F22D 6.4 item (rate provisional under DR-08; example quantity one) |
| workshop | workshop | Medium | 400 | 2,000 | +1,600 | +400.0% | 6 / 8 | approved F22D named-facility mapping |
| clinic | clinic | Large | 2,000 | 4,500 | +2,500 | +125.0% | 12 / 12 | approved F22D named-facility mapping |
| barn | barn | Large | 2,000 | 3,000 | +1,000 | +50.0% | 12 / 8 | approved F22D named-facility mapping |

Percent is (F22D − generic) ÷ generic. The latrine comparison uses the F22D 6.4 rate for one unit (provisional, example quantity of one).

**Not comparable or unmapped.** Section 7.4 names the shed and the defensive wall; F22D has no mapping for either, so the generic default applies by precedence 3.

| Structure | Generic class | Generic hours | Generic crew | Why no comparison |
|---|---|---:|---:|---|
| shed | Small | 40 | 2 | no F22D row or item named shed |
| cabin | Medium | 400 | 6 | no F22D row named cabin (small dwelling and shelter hut are not declared equivalents) |
| water system | Major | 8,000+ | 30 | F22D 6.4 has per-unit items only (well, line, septic); comparison needs a quantity that no source states |
| defensive wall | Major | 8,000+ | 30 | no F22D row or per-length item for a defensive wall (the post-and-rail fence is not one) |

**Profile factors.** The generic classes state no profile or mechanization level. F22D 6.3 says its hours are the low-mechanization base and multiplies them by the profile factors (the Blackbox reference profiles supply 0.41, 0.70 and 1.00); F22G uses the profile-adjusted F22D hours. No source says whether the generic class hours are profile-neutral, the low-mechanization base or something else, and no factor is applied to them here. Applying the F22D factors does not reproduce the generic values in any single profile:

| Structure | Generic hours | Profile-supplied values (slot; see [Campaign Profiles](Campaign%20Profiles.md#pt-07)) |
|---|---|---|
| latrine | 40 | PS-087 |
| workshop | 400 | PS-088 |
| clinic | 2,000 | PS-089 |
| barn | 2,000 | PS-090 |

**Findings (all unresolved for final publication review; not downgraded because the calculations pass):** RF-44 the generic classes and the approved F22D values disagree for the named facilities above; RF-45 the application of profile factors to the generic classes is undefined; RF-46 no F22D mapping for the shed; RF-47 no F22D mapping for the defensive wall, whose generic class is open-ended (8,000+ hours) with a crew of 30 against a ladder maximum of 20; RF-48 F21 and F22 do not point to F22D and a duplicate of the generic bullet in the gap register carries no pointer.

### 6.5b Generic size classes: base, profiles and the wall (author decision D2, 2026-12-09)
**Decision (D2, approved with consistency verification).** The generic hours in DESIGN-NOTES 7.4 (Small 40, Medium 400, Large 2,000, Major 8,000+) are the **low-mechanization base**, the same base as every F22D named-facility value. For an unmapped structure the profile hours are the base hours times the approved profile factor (the Blackbox reference profiles supply 0.41, 0.70 and 1.00; site factors as in 6.3a), rounded to a whole hour. The ladder scale and its crew maximum are then read from the profile hours (6.3b). A named facility still follows precedence 1 in 6.5a (its F22D row), so the disagreement in 6.5a between a generic value and a named-facility value is settled by that precedence, not by averaging. No factor, hour or crew value is added.

| Generic class | Profile-supplied values (slot; see [Campaign Profiles](Campaign%20Profiles.md#pt-06)) |
|---|---|
| Small (shed, latrine) | PS-083 |
| Medium (cabin, workshop) | PS-084 |
| Large (clinic, barn) | PS-085 |
| Major (water system, defensive wall) | PS-086 |

**Defensive wall and other open-ended Major projects.** The wall has no F22D row and no per-length rate. Its base hours are **declared once**, before work begins, in the project record (at least 8,000), with the stage plan required at scale 8 and above (section 1). This declaration is the only definition of the hours; every later procedure (profile hours, scale, crew, elapsed days, cost in 6.2) refers to the declared figure and does not restate or re-derive it. The profile hours then follow the rule above. The crew maximum is the ladder maximum of the scale read, which reaches 20 only at scale 10 (profile hours above 8,000 up to 20,000); no crew above 20 exists.

**Consistency verification and reported conflicts (not changed here).**
1. The crew of 20 is consistent with the approved crew model: it is the scale 10 maximum of 6.3b and section 1, and the unmapped Major example (8,000 hours, scale 9) has a crew maximum of 12, not 20.
2. DESIGN-NOTES 7.4 prints crew 6, 12 and 30 for Medium, Large and Major. Against the ladder at the base the crew maxima are 4, 8 and 12. The approved 7.4 text is not edited and this procedure does not use its printed crews; elapsed time follows 6.3b. Which crew governs is reported to the author for decision.
3. The ladder has no scale above 10. A wall whose profile hours exceed 20,000 is outside the ladder, and no source says how it is staged or timed. Reported to the author; no rule is added.

Findings RF-44 and RF-45 are closed by this decision. RF-47 remains open for the reported conflicts above.

### 6.5c Ladder governs crews; projects above scale 10 are divided (author decision 2026-12-09, RF-47)
**Decision.** The F22D ladder (section 1 and 6.3b) governs crew size for every structure. Where DESIGN-NOTES 7.4 prints a different crew (6, 12 and 30 for Medium, Large and Major), **the ladder crew applies and the 7.4 figure is superseded**; the 7.4 text is not edited. The standard maximum crew is **20** (scale 10).

**Projects above scale 10.** A project whose profile hours exceed 20,000 is **divided into independently executable subprojects**, each at most 20,000 profile hours, each with its own declared hours (declared once, 6.5b), its own stage plan, its own crew of at most 20 and its own checks, using the existing procedure of section 7 unchanged. The whole is finished when every subproject is finished; subprojects may run one after another or at the same time with separate crews. No scale above 10, no crew above 20 and no productivity formula is added. Example: a defensive wall of 30,000 base hours is two subprojects of 15,000 hours (scale 10, crew 20, 93.8 days each at full crew).

Findings RF-47 is closed by this decision (the printed crews are superseded and the open-ended case is divided).

## 7. Block 3: ordinary construction at the table (author direction 2026-12-09)
This section is the standard procedure. It changes no value; sections 1 to 6 are the lookups and the optional detail behind it.

1. **What.** Name the structure: one of the 14 facilities of section 2, an infrastructure item of 6.4, or an unmapped structure (a generic class, 6.5b).
2. **Materials.** Gather the structure's recorded materials (F22H and the catalogue records of section 3). Where no quantity is recorded, the GM records the list once before work starts; it is never recomputed. Use the stage record below. A recorded requirement does not mean it has been supplied.
3. **Competency.** The lead competency at the listed level (section 2, 6.4, 6.4b). One level short is allowed under supervision at -10; ownership of tools confers no competency. Check R-03.1 before crediting hours.
4. **Time.** Use the profile hours and crew ceiling in 6.3–6.3b, applying any site adjustment to baseline hours under DR-07. Record the final labor hours. Day estimates throughout these tables are for planning. Divide hours by eight times the actual crew within the ceiling. Halving the crew doubles only this work time. Add waiting and curing once (timber 0, masonry 7, earthen 14, concrete 28 days). At ordinary rates at factor 1.00 the hut needs 225 ÷ 32 = 7.03125 workdays. The house and workshop each need 2,000 ÷ 64 = 31.25 workdays. With seven days of curing the masonry workshop takes 38.25 days.
5. **Checks and result.** One D100 per stage; stages are required only for major projects (scale 8 and above: site and foundation, structure, enclosure, services, finish), because each stage is a real decision about what to build first and what to leave unfinished. Success gives a usable structure with its function (F22F); a failed stage costs time or materials as the GM rules; quality or condition is recorded as usable, degraded, unusable or destroyed (F22C).
   **Default for a failed stage** (used only when no more specific established rule or previously announced consequence applies; an announced consequence always wins): (1) time and materials already spent remain spent; (2) the stage is recorded **Failed / Pending Rework**; (3) work may continue to later stages without automatically repeating the failed check, subject to existing completion requirements and prerequisites (competency, structural dependence of later stages); (4) the group may **redo that stage** as a new attempt, paying its applicable time and material costs again; (5) the stage is **unusable** or **destroyed** only when an existing authoritative rule requires it, when that result was announced beforehand, or on a natural 100 under the critical-failure rule. **A Failed / Pending Rework stage does not count as a successfully completed stage.** The structure receives the function of F22F only when every required stage has succeeded, so a project with a Failed / Pending Rework stage is not complete until that stage is redone and succeeds; meanwhile the GM may rule that a later stage cannot proceed where it structurally depends on the failed one. The default adds no number and bypasses no competency gate.
   *Stage status and building condition are different records.* "Failed / Pending Rework" is the status of a construction stage. **Degraded** is reserved for the F22C building-condition classification (enclosure or services damaged or lost, foundation and structure sound; half capacity), and F22C's Unusable and Destroyed classifications are unchanged. A stage status never sets a building condition by itself; the building condition is classified only by the F22C criteria.

**Three sizes.** A *small repair* (scale 1 to 3) is one check with no stages. *Ordinary construction* (scale 4 to 7) is one check. A *major project* (scale 8 and above, including a fortified compound, a workshop complex or infrastructure) is staged and keeps the full lookup depth above.

**Optional detail, not required for play.** The mixed-crew VU valuation (6.2), profile and site factor arithmetic (6.3a), crew-maximum productivity (6.3b), the generic class table (6.5b) and the infrastructure labor rates (6.4a) remain for a GM who wants to price or plan a project; the standard procedure never needs them.

### 7a. Crew and stage record (R-03.1, 2, 5 and 6)

**Before work.** Record property and permission, task, applicable scale, stage or single check, prerequisite stages, approved time, workers, qualified lead and required supervisor. For gated work the lead must be appropriately qualified. Preserve the one-level-short option under qualified supervision at −10. At scales 9–10 a supervising lead remains mandatory. Do not impose a new competency on general labor. If required supervision lapses, pause the affected work, retain completed progress and record when valid supervision resumes. Independent work still needs its own prerequisites. A wage share or an extra worker cannot confer eligibility.

**Materials.** Use one list across modes. Standard records what each stage needs in broad terms, where it comes from and whether it is covered, short or unknown. For example, a household supplies the frame stock but still lacks the agreed roofing lot. Record the frame against structure and the shortage against enclosure. Advanced itemizes the same list by catalogue ID, unit and quantity. Simulation also tracks orders, transit, delivery and lot consumption. On changing detail, match earlier receipts and spent material to the same stage before any new purchase.

1. Write the mandatory needs once using §7. Assign each need to one stage. Split shared lots by actual allocations. For a major project use site and foundation, structure, enclosure, services and finish. The material categories below never add rolls.
2. Check usable stock and D13 recoveries by condition, suitability and custody. Count a recovered lot once. If restoration is needed, use the existing time, parts and checks before crediting the restored result. A condition discount gives no physical yield.
3. Obtain the shortfall through F18. Separate ordered from delivered. Buy permitted whole packages, keep the remainder in F17, and reserve only eligible stock. A mandatory shortage or unverified requirement blocks the affected stage. Never treat a quote, plan or provisional CMU as delivered stock.
4. Record actual time and consumed material once. Subtract spent amounts from reservations, retain unused stock and apply §7 on failure. On rework carry forward usable work and obtain the required new time and inputs. Release unspent reservations when work ends. Check function, utilities and condition under F22F/C before offering service.

### Paper continuation for §7a · one project, one material account

Copy the headings needed for the selected detail level. Keep the project and stage identifiers on each line. In Standard use the coverage states in §7a without requiring a bill of quantities. When tracking quantities, keep units identical within each balance.

| Stage and prior stage | Required lead and supervision | Actual crew hours credited / remaining | Check and disposition | Work retained or paused |
|---|---|---|---|---|
| | | | | |

| Need and source | Coverage or verified quantity | Order outstanding | Delivered lot and condition | Reserved | Consumed | Released |
|---|---|---|---|---|---|---|
| | | | | | | |

**Reservation check.** Suppose a qualifying lot contains 10 units. Reserve 6 for a stage. Four remain free. Issue 4 from the reservation. Physical stock now equals 6, including the 2 still reserved, so free stock is still 4. Release those 2 when work ends and all 6 are free. A delivery or compatible recovery already in that lot receives no second credit. These example quantities demonstrate bookkeeping only.

If the required supervisor leaves after the issue, retain completed progress and the issued quantity. Pause affected work. On resumption verify authority, remaining inputs and prior results before the next entry. Refer operating eligibility to [Property and Facilities](Property%20and%20Facilities.md). A completed shell alone does not establish an operating service.
5. Keep labor, consumed materials, reusable equipment and property acquisition separate. A purchase debits funds once. A later issue from stock records use without a second payment. An inclusive contract cannot also generate an itemized charge for the same supply.

**Paper line** — Stage ___ • lead / supervisor ___ • dependency ___ • required ___ • held ___ • ordered ___ • received ___ • reserved ___ • spent ___ • remainder ___ • labor credited ___ • check / condition ___ • pause or next step ___.

### 7b. Optional material planning exercise (provisional R-03.3–4 and 7–10)

Use this worksheet only for provisional planning. The approved ordinary procedure above works without it. Select the **base** scale before labor adjustments. Scales 1 through 10 use 1, 2, 4, 8, 16, 32, 64, 128, 256 and 512 construction material units (CMUs) for comparison. The labor scale still controls crew and checks. Faster labor alone cannot reduce the materials. For instance, the same house still has 128 planning units at 820, 1,400 or 2,000 ordinary-site hours.

Read all seven entries in order. Keep fractions on the plan, never as authorization to split a seller's package.

| Profile | Structural | Foundation | Enclosure | Fixtures and fittings | Utilities | Finishing | General consumables |
|---|---:|---:|---:|---:|---:|---:|---:|
| R residential | 30% | 15% | 25% | 10% | 10% | 5% | 5% |
| W workshop | 35% | 20% | 20% | 5% | 10% | 5% | 5% |
| A agricultural | 35% | 20% | 25% | 5% | 5% | 5% | 5% |
| I institutional | 25% | 15% | 20% | 10% | 20% | 5% | 5% |

Profile assignments are illustrative. Shed and cabin areas are proposed. Their hours follow the generic classes. Named facilities retain §2 priority, including the 800 sq ft workshop.

| Structure | Sq ft | Base hours | Base scale | Profile | CMUs | Seven shares in column order above |
|---|---:|---:|---:|---|---:|---|
| Shed | 80 | 40 | 4 | A | 8 | 2.8 / 1.6 / 2 / 0.4 / 0.4 / 0.4 / 0.4 |
| Cabin | 300 | 400 | 6 | R | 32 | 9.6 / 4.8 / 8 / 3.2 / 3.2 / 1.6 / 1.6 |
| Shelter hut | 150 | 225 | 6 | R | 32 | 9.6 / 4.8 / 8 / 3.2 / 3.2 / 1.6 / 1.6 |
| Small dwelling | 400 | 800 | 7 | R | 64 | 19.2 / 9.6 / 16 / 6.4 / 6.4 / 3.2 / 3.2 |
| Family house | 1,000 | 2,000 | 8 | R | 128 | 38.4 / 19.2 / 32 / 12.8 / 12.8 / 6.4 / 6.4 |
| Granary or storage | 600 | 900 | 7 | A | 64 | 22.4 / 12.8 / 16 / 3.2 / 3.2 / 3.2 / 3.2 |
| Barn | 2,000 | 3,000 | 8 | A | 128 | 44.8 / 25.6 / 32 / 6.4 / 6.4 / 6.4 / 6.4 |
| Workshop | 800 | 2,000 | 8 | W | 128 | 44.8 / 25.6 / 25.6 / 6.4 / 12.8 / 6.4 / 6.4 |
| Office | 800 | 1,600 | 8 | W | 128 | 44.8 / 25.6 / 25.6 / 6.4 / 12.8 / 6.4 / 6.4 |
| Kitchen or restaurant | 1,200 | 3,600 | 9 | I | 256 | 64 / 38.4 / 51.2 / 25.6 / 51.2 / 12.8 / 12.8 |
| Clinic | 1,500 | 4,500 | 9 | I | 256 | 64 / 38.4 / 51.2 / 25.6 / 51.2 / 12.8 / 12.8 |
| School | 1,500 | 3,750 | 9 | I | 256 | 64 / 38.4 / 51.2 / 25.6 / 51.2 / 12.8 / 12.8 |
| Warehouse | 3,000 | 4,500 | 9 | I | 256 | 64 / 38.4 / 51.2 / 25.6 / 51.2 / 12.8 / 12.8 |
| Community hall or headquarters | 2,500 | 5,000 | 9 | I | 256 | 64 / 38.4 / 51.2 / 25.6 / 51.2 / 12.8 / 12.8 |
| Multi-unit residence (8 units) | 4,800 | 9,600 | 10 | R | 512 | 153.6 / 76.8 / 128 / 51.2 / 51.2 / 25.6 / 25.6 |
| Industrial hall | 6,000 | 18,000 | 10 | W | 512 | 179.2 / 102.4 / 102.4 / 25.6 / 51.2 / 25.6 / 25.6 |

**Reading the budget.** For each category write the share beside its actual requirements, marking the covered scope and outstanding needs. Use project evidence for quantities. A 32-unit house enclosure is a planning share, never 32 panels or 32 VU. Use the same categories to compare like projects only. No conversion from a category total to stock, labor or money is approved.

- Structural and foundation candidates include MAT-001–003, 006, 046–050, 100–102. Enclosure can use 086–092. Check the precise form and dimensions first.
- For doors, stalls, partitions, shelving and counters check actual assemblies or their recorded components (such as MAT-001, 003, 012, 016, 018 and 019). A hinge is not a door. No standard complete assembly quantity follows. Use MAT-093–099 for matching services and fittings, 034–035 for finishes and 077 for process water. Assign a fastener or consumable to one line only.
- The infrastructure list in §6.4 still needs project quantities for lining, pipe, tanks, wire and fencing. No matching tank or standard complete assembly is established by these forms. Record a project-specific need under §7 or leave detailed procurement pending. Do not issue a new MAT identifier by analogy.

**Proposed bulk lots (R-03.9).** MAT-001, 002, 003 and 050 each 100 lb (1,600 oz). MAT-046–049 each 50 lb (800 oz). MAT-012 and 016 each 100 count. MAT-018 ten count. MAT-035 80 oz by weight. MAT-077 five US gallons (640 fl oz). Preserve existing sale units. In particular the proposed 100 lb plywood lot is not a whole number of 1,120 oz reference sheets. Do not substitute weight lots for boards, sheets or volume lots without an established equivalent and seller terms.


---

Source: [Mechanics/Crafting-and-Construction/F22H-Construction-Materials-and-Equipment.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Mechanics/Crafting-and-Construction/F22H-Construction-Materials-and-Equipment.md) · blob `6fd00453923ab255df8018c922ba75c17c44ba48`.

<a id="f22h--construction-materials-trade-units-and-equipment-proposed"></a>
# F22H — Construction materials, trade units and equipment (Mixed, classified by provision; CF-297)

**Mixed status (classified by provision, CF-297).** The 17 forms (MAT-086 to MAT-102), their trade-unit and measurement definitions and their bulk and small-package definitions are **Approved** (DR-14), with every price held. DR-14 held all prices at that date; the exact scoped RF-05/RF-07 valuations in §9 are approved for valuation only. Net and shipping mass, labor-hour figures as performance data, availability defaults and equipment records remain **Proposed** (section 8). Apply §8 to the 17 forms and their package definitions, then §9 to exact unit pricing. Net and shipping mass estimates are separate from authorized unit definitions. The table below rounds some prices for display. Use §9 for calculations.

## 1. Reuse before adding
Existing records stay: softwood MAT-001, plywood MAT-003, sand MAT-047, gravel MAT-048, mild steel MAT-006, steel sheet MAT-007, nails MAT-016, mortar MAT-049, paint MAT-035. In the source game's reference configuration the existing catalogue valuations are reused where an item exists: glass panes DZ-LOCAL-064, copper wire DZ-LOCAL-031, pipe fittings DZ-LOCAL-106, scrap steel DZ-LOCAL-134, tarpaulins DZ-LOCAL-151, planks and timber, straw, hand-forged and used nails, pulley wheels DZ-LOCAL-111. A crowbar already exists (SKU-EQ-034). Steel sections are a **form** of the steel family, not a new family. Seventeen forms are added (ids MAT-086 to MAT-102); no duplicate of an existing record is created.

## 2. Forms, trade units and packages
**Mixed columns:** the 17 form, trade-unit and package definitions are Approved (DR-14); mass and shipping estimates, existing-record conversion assumptions and all unapproved availability/price data stay Proposed. Apply the later exact valuation slice (§9) only in its approved scope. Each trade unit has a stated dimension basis and its own mass, so **no universal mass conversion** is used. **Net** quantity is the mass of the material; **shipping** mass adds crating, pallet or packaging (the shipping factor). A **bulk package** is a number of trade units sold as a lot (a pallet, a bundle); a **small crafting package** is the smallest purchase for a repair or craft.

| Id | Family | Form | Trade unit | Net oz per unit | Shipping oz per unit | Bulk / small (units) | Profile-supplied values (slot; see [Campaign Profiles](Campaign%20Profiles.md#pt-05)) |
|---|---|---|---|---|---|---|---|
| MAT-086 | Roofing | Asphalt shingle | bundle (one bundle covering about 33 square feet) | 1040.0 | 1092.0 | 40 / 1 | PS-066 |
| MAT-087 | Roofing | Clay roof tile | square foot of coverage (one square foot of finished roof) | 160.0 | 200.0 | 100 / 10 | PS-067 |
| MAT-088 | Insulation | Fibre batt insulation | roll (one roll covering about 40 square feet) | 160.0 | 168.0 | 10 / 1 | PS-068 |
| MAT-089 | Insulation | Loose-fill insulation | bag (one bag of 25 lb net) | 400.0 | 408.0 | 20 / 1 | PS-069 |
| MAT-090 | Weatherproofing | Weather membrane | roll (one roll covering 150 square feet) | 192.0 | 201.6 | 4 / 1 | PS-070 |
| MAT-091 | Weatherproofing | Sealant cartridge | cartridge (one 10 fl oz cartridge) | 14.4 | 15.8 | 12 / 1 | PS-071 |
| MAT-092 | Glazing | Window glass sheet | square foot (one square foot of 1/8 inch sheet) | 26.2 | 34.1 | 102 / 6 | PS-072 |
| MAT-093 | Pipe | Copper pipe, 1/2 inch | foot (one foot of 1/2 inch nominal pipe) | 4.6 | 5.1 | 100 / 10 | PS-073 |
| MAT-094 | Pipe | Plastic pipe, 1/2 inch | foot (one foot of 1/2 inch nominal pipe) | 2.6 | 2.9 | 100 / 10 | PS-074 |
| MAT-095 | Building wire | Building wire, 12 AWG cable | foot (one foot of insulated twelve-gauge cable) | 0.5 | 0.5 | 250 / 25 | PS-075 |
| MAT-096 | Sanitary fittings | Toilet fixture | each (one complete fixture) | 1120.0 | 1288.0 | 4 / 1 | PS-076 |
| MAT-097 | Sanitary fittings | Lavatory basin | each (one basin with fittings) | 480.0 | 552.0 | 4 / 1 | PS-077 |
| MAT-098 | Ventilation | Duct section | each (one 6 inch by 5 foot sheet-metal duct) | 64.0 | 70.4 | 20 / 1 | PS-078 |
| MAT-099 | Ventilation | Louvred vent | each (one wall or roof vent) | 48.0 | 52.8 | 20 / 1 | PS-079 |
| MAT-100 | Binder | Portland cement | bag (one 94 lb bag) | 1504.0 | 1549.1 | 40 / 1 | PS-080 |
| MAT-101 | Binder | Hydrated lime | bag (one 50 lb bag) | 800.0 | 824.0 | 40 / 1 | PS-081 |
| MAT-102 | Structural steel | Structural steel angle, 2 x 2 x 1/4 inch | foot (one foot of angle) | 51.0 | 52.0 | 100 / 6 | PS-082 |

Existing records get trade-unit conversions by dimension and density:

| Id | Material | Trade unit | Net oz per unit | Profile VU per unit | Packages |
|---|---|---|---:|---:|---|
| MAT-001 | Untreated softwood stock | board foot (144 cubic inches) | 35 | 0.056 | bulk = bundle of 1,000 board feet; small = existing 160 oz reference package (4.5 board feet) |
| MAT-003 | Plywood stock | sheet (4 ft x 8 ft x 3/4 in) | 1120 | 2.500 | bulk = bundle of 20 sheets |
| MAT-047 | Sand stock | cubic yard (27 cubic feet) | 43200 | 1.000 | bulk = 1 cubic yard |
| MAT-048 | Gravel stock | cubic yard (27 cubic feet) | 43200 | 1.500 | bulk = 1 cubic yard |

The 160 oz reference package of softwood is 4.5 board feet, so a house frame of about 15,000 board feet is 15 bulk bundles, not 3,450 small packages.

## 3. Profile VU (approved framework only)
Where the catalogue already values an item, that valuation is used (4 points = 1 VU). Otherwise the value is a **labor-content value**: hours of production or recovery at the approved wage of the work's level (2, 3, 5, 8, 12 VU per 8-hour day). No dollar price is converted. The scale matches the approved catalogue: plank 2.5 VU = 6.7 h; timber piece 3 VU = 8.0 h; glass pane 3.75 VU = 10.0 h; tarpaulin 7 VU = 18.7 h. Glass panes now have an approved six-square-foot reference; the building-wire catalogue mapping remains as established in section 9.

## 4. Equipment
| Id | Item | Description | Weight oz | Lead competency | Profile VU | Availability | Note |
|---|---|---|---:|---|---:|---|---|
| EQ-C01 | Scaffold section | one 6 ft bay with planks and braces | 1920 | G-041 | 10.00 | C/Ra | needed for work above 8 ft |
| EQ-C02 | Block and tackle hoist | pulley set with 50 ft rope | 400 | G-041 | 3.75 | C/Ra | DZ-LOCAL-111 pulley wheels supply the sheaves; rope DZ-LOCAL-120 |
| EQ-C03 | Formwork panel set | reusable panels for 20 square feet of concrete or earth form | 1280 | G-042 | 9.00 | C/C | form qualifier for wall and slab work |
| EQ-C04 | Mattock | digging and grubbing tool | 96 | G-041 | 1.50 | C/C | hand excavation; infrastructure labor basis in F22D section 6.4 |
| EQ-C05 | Masonry trowel | hand trowel | 16 | G-042 | 0.75 | C/C | complements CT-014 masonry tool set; do not duplicate its content |
| EQ-C06 | Hand plane | smoothing plane | 48 | G-041 | 5.00 | C/C | carpentry finish |
**Status: all six equipment records above are Proposed and inactive (DR-14); no inventory, availability, weight, price, tool requirement or competency is approved by these records.**
## 5. Historical eligibility and availability
**Proposed, inactive availability and eligibility:** Availability follows the approved R11 category defaults, applied as Proposed: durable general goods C/C and specialist and powered goods C/Ra (availability codes of the source game's later two profiles). Where a profile lacks industrial supply the manufactured materials (cement, plastic pipe, fixtures, glass) are salvage or special-order; campaign-date eligibility for each remains with F17B. Actual transaction prices in profiles with functioning markets remain governed by F18 quotes; the approved derived reference valuations and explicit quote requirements are in section 9.

## 6. Check against the property model
**Proposed take-off illustration; not an approved bill of materials:** In the source game's reference configuration a one-thousand-square-foot house takes off at about 3050 VU of materials, or 1550 VU if the 1,500 feet of building wire (valued at the catalogue's 1 VU per foot) is left out, against 1525 VU of mixed-crew labor. Materials are therefore 1.02 times labor without wiring and 2.00 times with it. This is larger than the 50% sensitivity used in F22G, so F22G's labor-only rents are a floor and replacement values in that configuration are materially higher; the wire valuation is the largest single line and is flagged for review.

## 7. Decision history
The original questions covered forms, masses, packages, hours, valuation, date eligibility and merger. Apply §§8–9 in date order. Unapproved takeoffs, shipping assumptions, availability and eligibility remain separate from price decisions.

## 8. Decision of 2026-12-09 (DR-14)
The author approved the 17 material forms (MAT-086 to MAT-102), their trade-unit and measurement definitions, and their bulk and small-package definitions (section 2). **Held, not approved:** every price and valuation, including the profile VU per unit, the wire valuation and the dollar package prices; net and shipping masses and labor hours remain ASSUMPTION; availability remains Proposed under the R11 defaults; the equipment records and campaign-date eligibility stay Proposed. The records stay in the separate proposed file (DR-22). No price was invented, and no existing material, price or construction cost changed. Verification: the 17 identifiers are contiguous and unused in the approved materials file; every form states a trade unit, a unit definition and both package sizes; no universal mass conversion is used.

## 9. Pricing completion (author directive 2026-12-10, RF-05 and RF-07)
Construction materials are pricing class **materials** (RF-106): a purchase in a profile priced in VU is the exact reference VU of the trade unit times the settlement's materials factor, applied once, rounded once to a quarter VU. Whole packages (bulk or small) are paid in full and the remainder is stock; a merchant- or GM-quoted item carries the quote with no factor. **Applied by existing authority:** building wire (MAT-095) is the catalogue copper wire, 4 base points a foot divided by K=4, 1 VU a foot, and structural steel angle (MAT-102) is scrap steel 5 points a pound divided by 4 times 3.19 lb a foot, 3.9875 VU a foot; RF-05 is closed because the wire value is that authority and its weight in the take-off comes from the assumed 1,500 ft quantity. **Applied by creator decision (RF-07 pricing slice):** the fourteen labor-content valuations use exact assumed hours divided by eight times the approved wage; these hours are economic assumptions, not crafting or installation durations. Displayed values in section 2 remain rounded reference displays. **Applied by creator decision (RF-07 second pricing slice):** glass has a six-square-foot reference pane, 3.75 VU per pane and 0.625 VU per square foot; whole-pane purchases round up before settlement adjustment. Small package: one pane (6 sq ft); bulk package: 17 panes (102 sq ft). These are purchase quantities, not changes to the proposed house's consumed area. Five Core/Signal Lost dollar references are approved derived material valuations, not retail prices; twelve remaining forms require explicit GM quotes. Missing quotes are not zero. The proposed family-house take-off is not approved by this pricing decision. Pricing details are in Rf05 Rf07 Construction Pricing 2026 12 10 (historical source file, not included in this edition) as one decision table, and the unapproved specifications/availability and take-off stay Proposed (RF-07 stays open); DR-14's form, trade-unit and package approvals stand.

### Exact price lookup for §9

Pinned RF05-RF07-CONSTRUCTION-PRICING-2026-12-10, blob 62d3f8e. Read the price decision after the earlier holds. Use §2 for forms, §5 for era restrictions and F18 for the transaction. The dollar column is a valuation reference only. Quote requires an explicit amount. Package counts are in the row's trade unit.

| ID | Form | Trade unit | Bulk / small | Profile-supplied values (slot; see [Campaign Profiles](Campaign%20Profiles.md#pt-04)) |
|---|---|---|---|---|
| MAT-086 | Asphalt shingle | bundle | 40 / 1 | PS-049 |
| MAT-087 | Clay roof tile | square foot of coverage | 100 / 10 | PS-050 |
| MAT-088 | Fibre batt insulation | roll | 10 / 1 | PS-051 |
| MAT-089 | Loose-fill insulation | bag | 20 / 1 | PS-052 |
| MAT-090 | Weather membrane | roll | 4 / 1 | PS-053 |
| MAT-091 | Sealant cartridge | cartridge | 12 / 1 | PS-054 |
| MAT-092 | Window glass sheet | square foot | 102 / 6 | PS-055 |
| MAT-093 | Copper pipe, 1/2 inch | foot | 100 / 10 | PS-056 |
| MAT-094 | Plastic pipe, 1/2 inch | foot | 100 / 10 | PS-057 |
| MAT-095 | Building wire, 12 AWG cable | foot | 250 / 25 | PS-058 |
| MAT-096 | Toilet fixture | each | 4 / 1 | PS-059 |
| MAT-097 | Lavatory basin | each | 4 / 1 | PS-060 |
| MAT-098 | Duct section | each | 20 / 1 | PS-061 |
| MAT-099 | Louvred vent | each | 20 / 1 | PS-062 |
| MAT-100 | Portland cement | bag | 40 / 1 | PS-063 |
| MAT-101 | Hydrated lime | bag | 40 / 1 | PS-064 |
| MAT-102 | Structural steel angle, 2 x 2 x 1/4 inch | foot | 100 / 6 | PS-065 |

For example, a recorded seven square feet of glazing needs two small panes if purchased from zero stock. Twelve square feet purchased at the reference gives 7.50 VU before any applicable settlement adjustment. Five square feet remain if usable. The seven consumed square feet have a reference value of 4.375 VU before adjustment. Do not charge both figures.

### Calibration limits

The proposed family-house comparison in §6 is a sensitivity check only. Pinned construction families blob afcd9d7 reports 1,550 VU without wire and 3,050 with it against 1,525 labor. Its displayed material lines actually sum to 1,551 and 3,051 respectively. Keep the one-VU discrepancy visible pending unrounded quantities and costs. Do not interpret those line values as physical counts. The assumed 1,500-foot wire line accounts for 1,500 VU at reference despite an unchanged 128-CMU plan. A workshop has the same planning total but a different mix. Similarly the shed and cabin have an eightfold difference in CMUs against a tenfold labor difference. Neither labor nor area establishes material yield. Compare actual recorded lists at like market conditions before adopting a curve. No universal rate or approved takeoff follows.


---

## Construction quantity and valuation assumptions — Proposed

- **Status** — Proposed; author-authorized development 2026-12-07

### Reference Details
**Mixed reference columns (DR-14; RF-05/RF-07):** form/package definitions already approved by §8 remain approved; exact §9 valuations and economic labor-content assumptions are usable for valuation only. Mass, shipping, availability, eligibility, equipment and unapproved conversion assumptions are Proposed, inactive. The equipment rows are not authorized inventory or labor specifications.
| ID | Mass Basis | Shipping Factor | Bulk Net Oz | Availability Category | Availability Basis | Note | Profile VU method | Material ID |
|---|---|---|---|---|---|---|---|---|
| MAT-086 | ASSUMPTION typical bundle mass | 1.05 | 41600 | durable_general | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | bulk = one pallet of 40 bundles | labor content: 6 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
| MAT-087 | ASSUMPTION fired clay tile | — | 16000 | durable_general | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | fragile; shipping includes crating | labor content: 1.2 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
| MAT-088 | — | 1.05 | — | durable_general | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | compressed for shipping | labor content: 5 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
| MAT-089 | ASSUMPTION typical bag | — | — | durable_general | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | natural fills (straw, DZ-LOCAL-149) use the straw record | labor content: 4 hours of production or recovery at level 1 (2 VU per 8-hour day) | — |
| MAT-090 | — | 1.05 | 768 | durable_general | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | in a low-mechanization profile a tarpaulin (DZ-LOCAL-151) is the local analogue | labor content: 6 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
| MAT-091 | — | 1.10 | 173 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | shelf life limited | labor content: 2 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
| MAT-092 | SOURCE computed: glass density about 2.5 g/cm3 x 3.2 mm | 1.30 | 2672 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | approved 6 sq ft pane; bulk 17 panes, small 1 pane | existing catalogue valuation DZ-LOCAL-064 (15 points per pane); approved 6 sq ft per pane | — |
| MAT-093 | ASSUMPTION typical type L wall | 1.10 | 460 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | salvage normal in a low-mechanization profile; DZ-LOCAL-106 fittings are a separate lot | labor content: 0.4 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
| MAT-094 | — | 1.10 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | not produced locally in a low-mechanization profile; salvage only | labor content: 0.3 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
| MAT-095 | — | 1.05 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | the source game's catalogue values copper wire per foot with no stated gauge: gauge and insulation must be declared | existing catalogue valuation DZ-LOCAL-031 (4 points per ft); trade unit mapping needs a declared size | — |
| MAT-096 | — | 1.15 | 4480 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | needs pipe; counts as one fitting | labor content: 12 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
| MAT-097 | — | 1.15 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | needs pipe | labor content: 8 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
| MAT-098 | — | 1.10 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | made from steel sheet MAT-007 | labor content: 3 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
| MAT-099 | — | 1.10 | — | durable_general | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | — | labor content: 2 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
| MAT-100 | SOURCE standard US bag | 1.03 | 60160 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | kiln product; in a low-mechanization profile only from salvage or a working kiln | labor content: 16 hours of production or recovery at level 4 (8 VU per 8-hour day) | — |
| MAT-101 | SOURCE standard US bag | 1.03 | 32000 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | usable as mortar or render binder | labor content: 10 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
| MAT-102 | SOURCE AISC shape table | — | 5100 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | value follows scrap steel per lb (DZ-LOCAL-134) times 3.19 lb per foot | existing catalogue valuation DZ-LOCAL-134 (5 points per lb, 4 points = 1 VU) x 3.19 lb | — |
| — | ASSUMPTION species-dependent: about 26 lb per cubic foot | — | — | — | — | — | labor content: 0.15 hours at level 2 | MAT-001 |
| — | ASSUMPTION about 2.2 lb per square foot | — | — | — | — | — | labor content: 4 hours at level 3 | MAT-003 |
| — | ASSUMPTION loose dry sand | — | — | — | — | — | labor content: 4 hours at level 1 | MAT-047 |
| — | ASSUMPTION loose crushed gravel | — | — | — | — | — | labor content: 6 hours at level 1 | MAT-048 |
| EQ-C01 | — | — | — | specialist_power | — | — | labor content: 16 hours at level 3 | — |
| EQ-C02 | — | — | — | specialist_power | — | — | labor content: 6 hours at level 3 | — |
| EQ-C03 | — | — | — | durable_general | — | — | labor content: 24 hours at level 2 | — |
| EQ-C04 | — | — | — | durable_general | — | — | labor content: 4 hours at level 2 | — |
| EQ-C05 | — | — | — | durable_general | — | — | labor content: 2 hours at level 2 | — |
| EQ-C06 | — | — | — | durable_general | — | — | labor content: 8 hours at level 3 | — |

### Calibration


*The source game's four calibration records (plank, timber piece, glass pane, tarpaulin: value in VU and implied hours at level 2) are relocated intact to the [Blackbox reference configuration](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Rules%20Setting%20Content/Construction%20-%20Setting%20Content.md) (CF-036). A campaign supplies its own calibration records in the same fields (key, value in the profile's value unit, implied hours at level 2).*

## Author rulings D9 (2026-12-13)

- **No qualifying lead:** work that requires a lead or supervising lead cannot start until one is present. Pricing a crew gives no permission.
- **Missing bill of materials:** the GM sets the quantities from the actual assembly before work starts and records them on the project. Those quantities apply to that project only; they create no standard conversion.
