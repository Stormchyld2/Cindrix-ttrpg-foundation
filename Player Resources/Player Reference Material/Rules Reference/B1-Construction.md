# Rules Reference B1 — Construction and Settlement Labor

```
Aid: Rules Reference B1 — Construction and Settlement Labor | Kind: reference sheet
Audience: Shared
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-008 Construction — #u17--construction-full-owner-approved-provisions, #f22-construction-and-settlements, #f22d--construction-scale-extension-and-facility-mapping-mixed-classified-by-provision-cf-297, #f22h--construction-materials-trade-units-and-equipment-mixed-classified-by-provision-cf-297
Modules required: Construction (selectable setting-independent module); Property and Facilities for facility operation
Excluded when module disabled: yes (the whole sheet)
Status classes shown: Approved; Provisional ([PROVISIONAL]: adjustable defaults with playtesting or calibration outstanding). Proposed, Superseded and Unresolved excluded.
This aid is derived. It is not rules authority.
```

Owning file: [Construction](../../../Rules%20and%20Mechanics/Construction.md). Related: [Crafting](B1-Crafting.md), [Property and Facilities](B1-Property-Facilities.md), [Economics and Trade](B1-Economics-Trade.md), [Survival](B1-Survival.md). Reference figures are fictional tabletop abstractions, not engineering estimates. Keys such as DZ-LOCAL, DZ-G, DZ-P, SL-G, SL-P and CO-BP are campaign catalogue keys, not Foundation values; the campaign supplies profile-supplied values (the `PS-` slots in [Campaign Profiles](../../../Rules%20and%20Mechanics/Campaign%20Profiles.md)).

## 1. Scale ladder (use the first scale whose ceiling covers the final adjusted labor hours)
The ceiling is not a minimum. The maximum crew and the competency are those of the **final** scale. Scales 1–7 are approved (provisional calibration, playtest required); scales 8–10 are approved adjustable defaults. [PROVISIONAL]

| Scale | Max labor hours | Max crew | Required competency |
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

A worker one competency level below the requirement may do qualified work only under qualified supervision with a −10 check modifier (established stacking rules apply). At scales 9–10 the supervising lead is mandatory and holds level V in the lead discipline. General laborers need not hold the same competency; owning tools or being paid confers no eligibility. Required supervision cannot be waived: if it lapses, pause affected work, retain progress, resume when valid supervision returns. A wage share or extra worker never confers eligibility. A lead or supervising lead is required before work can start; pricing a crew gives no permission. No scale 11 and no crew above 20 exist. The crew maximum follows the ladder; where an older printed crew (6, 12, 30) differs, the ladder crew applies.

## 2. Named facility labor hours [PROVISIONAL]
Baseline labor hours = floor area (sq ft) × 2.0 × complexity factor (low-mechanization base). Complexity: 0.75 simple shells, 1.00 ordinary enclosed buildings, 1.25 buildings with equipment or services, 1.50 service-loaded buildings. A named mapping supersedes any generic class; do not average competing estimates.

| Structure | Area (sq ft) | Factor | Baseline hours | Base scale | Crew max | Annual upkeep hours (10% of construction labor) |
|---|---:|---:|---:|---:|---:|---:|
| Shelter hut | 150 | 0.75 | 225 | 6 | 4 | 22.5 |
| Small dwelling | 400 | 1.00 | 800 | 7 | 6 | 80 |
| Family dwelling / house | 1,000 | 1.00 | 2,000 | 8 | 8 | 200 |
| Storage building or granary | 600 | 0.75 | 900 | 7 | 6 | 90 |
| Barn | 2,000 | 0.75 | 3,000 | 8 | 8 | 300 |
| Workshop | 800 | 1.25 | 2,000 | 8 | 8 | 200 |
| Office | 800 | 1.00 | 1,600 | 8 | 8 | 160 |
| Restaurant or kitchen | 1,200 | 1.50 | 3,600 | 9 | 12 | 360 |
| Clinic | 1,500 | 1.50 | 4,500 | 9 | 12 | 450 |
| School | 1,500 | 1.25 | 3,750 | 9 | 12 | 375 |
| Warehouse | 3,000 | 0.75 | 4,500 | 9 | 12 | 450 |
| Community hall or headquarters | 2,500 | 1.00 | 5,000 | 9 | 12 | 500 |
| Multi-unit residence (8 units) | 4,800 | 1.00 | 9,600 | 10 | 20 | 960 |
| Industrial hall | 6,000 | 1.50 | 18,000 | 10 | 20 | 1,800 |

Annual upkeep applies only in the optional property-maintenance detail (routine maintenance is annual, 10% of construction labor, labor only; see [Property and Facilities](B1-Property-Facilities.md)). **Unmapped structures** (precedence 3, after the named mapping and any structure-specific rule such as the infrastructure rates): generic classes Small 40, Medium 400, Large 2,000, Major 8,000+ baseline hours (the low-mechanization base). A shed is Small. For open-ended Major work (for example a defensive wall) declare one specific baseline of at least 8,000 hours once, before work, with the stage plan; every later figure refers to that declaration.

## 3. Method and site factors; final hours; duration [PROVISIONAL]
| Construction method | Labor multiplier | Site conditions | Labor multiplier |
|---|---:|---|---:|
| Highly mechanized | ×0.41 | Easy | ×0.90 |
| Partially mechanized | ×0.70 | Ordinary | ×1.00 |
| Low mechanization | ×1.00 | Difficult | ×1.25 |
| | | Severe | ×1.50 |

**Final labor hours = baseline hours × method multiplier × site multiplier, rounded once to a whole hour.** Baseline complexity is already included; do not apply it twice. No stacking cap; no automatic benefit for magic or technology. Read the scale, crew ceiling and competency from the final hours. Method and site factors are adjustable defaults; their evidence is unresolved. The method factor is a campaign configuration value (the Blackbox reference bundles supply 0.41, 0.70 and 1.00).

**Duration.** A worker-day is eight active hours. With a constant eligible crew: workdays = final labor hours ÷ (8 × actual eligible crew within the ceiling). Workdays are not automatically consecutive calendar days; record actual time. Changes in crew availability are reflected in credited hours. Halving the crew doubles only the work time.

| Waiting/curing (added once to elapsed time) | Days |
|---|---:|
| Timber | 0 |
| Masonry and mortar | 7 |
| Earthen construction | 14 |
| Concrete | 28 |

Waiting is elapsed 24-hour mechanical days, never labor hours, never paid as labor, not shortened by a larger crew; use it only when the method requires it. Worked: a 2,000-hour house with eight workers = 31.25 workdays; at ×0.41 it is 820 hours, scale 7, crew up to 6, 17.083 workdays at six; a 2,000-hour masonry workshop with eight workers is 31.25 workdays plus 7 days = 38.25 days. Five things stay separate: labor hours, elapsed time, crew availability (a ceiling, not a promise), equipment and materials (a missing one blocks the stage and adds no hours), and site and complexity.

## 4. Infrastructure labor rates [PROVISIONAL]
Unsourced adjustable gameplay defaults; hours = rate × quantity, then method and site adjustment, then the scale. Missing quantities, designs, equipment and unspecified infrastructure rates are not supplied automatically; quantities in examples are inputs only. Report a labor-only floor until requirements are known; a floor cannot clear a material shortage. Power installations above a few kW and large water systems are not mapped.

| Infrastructure | Unit | Hours per unit | Lead competency (D1 mapping) | Level |
|---|---|---:|---|---:|
| Lined well | foot of depth | 10 | G-043 or DZ-G-051 | 3 |
| Water line, trenched | foot of line | 0.60 | G-043 | 3 |
| Latrine or sanitary shelter | each | 24 | G-041 | 2 |
| Sanitation system | each | 80 | G-043 | 4 |
| Small power installation | kW | 40 | G-071, DZ-G-047 or SL-G-011 | 4 |
| Electrical wiring | foot | 0.10 | G-071, DZ-G-047 or SL-G-011 | 3 |
| Gravel road (10 ft wide) | foot | 0.60 | G-050 | 2 |
| Fence (post-and-rail) | foot | 0.30 | G-041 | 1 |

Excavation and grading (well shaft, latrine pit, trenches, grading) are general labor under the designated lead; the lead competency governs the check for the whole project and no excavation gate exists. G-0nn are Foundation competencies; DZ-/SL- keys are campaign catalogue competencies. The maintenance competencies of a low-mechanization profile (DZ-G-019, DZ-G-022, DZ-G-053) maintain, and do not lead construction.

## 5. Checks, stages and failure
Use the crafting project contract. Before starting declare: property permission and access, output and scope, dependencies, scale, competency, supervisor, labor, workers, required material quantities, tools, workspace, waiting, difficulty, check stages, failure consequences, inspection and handover. Missing eligibility or mandatory stock blocks the affected work. One D100 per meaningful declared uncertainty or stage; never per hour or per worker. **Small repair (scales 1–3): one check, no stages. Ordinary construction (scales 4–7): one check** (smaller projects may declare stages where crafting permits). **Scale 8 and above must use stages:** 1 site preparation and foundation; 2 structural construction; 3 enclosure; 4 installation of services; 5 finishing. No fixed labor percentages per stage. The qualified-routine crafting guarantee does not displace the construction check.

**Default for a failed stage** (only when no more specific rule or previously announced consequence applies; an announced consequence always wins): spent time and consumed material stay spent; record the stage **Failed / Pending Rework**; later independent stages may proceed if dependencies and prerequisites allow, without automatically repeating the failed check; the group may redo the stage as a new attempt paying its time and material costs again, retaining usable completed work; the stage is Unusable or Destroyed only when an authoritative rule requires it, it was announced beforehand, or on a natural 100 (critical failure). A Failed / Pending Rework stage is not a completed stage: the structure receives its intended function only when every required stage has succeeded; the GM may rule a dependent later stage cannot proceed. Stage status is not building condition: building condition (Degraded etc.) is classified only under the property-maintenance criteria. Inspection and handover establish the facility record, not automatic service.

## 6. Large projects
A project whose final adjusted hours exceed 20,000 is divided into independently executable subprojects, each at most 20,000 hours, each with its own ID, declared hours, stage plan, crew (at most 20), competency, materials, checks and completion record. Subprojects may be sequential or concurrent with genuinely separate eligible crews and stock (no double-booking). The whole project is finished only when all subprojects are. Example: a 30,000-hour wall is two 15,000-hour subprojects, each scale 10, at most 20 workers, 93.75 workdays at full crew before waiting.

## 7. Materials and procurement
One authoritative stock ledger; actual trade; project tracking. Determine each stage's material needs once before work (the GM records the quantities from the actual assembly before work starts; they apply to that project only and create no standard conversion). Record unit, condition, custody, source, quantity, stage and supplied/short/unknown. Check usable existing and recovered stock (count each lot once); reserve eligible delivered materials, not quotes or orders; buy permitted whole packages and keep leftovers; consume as work progresses; spent material stays spent on failure; release unused reservations at the end. Do not recompute the bill of materials on a detail change or duplicate purchases; a mandatory shortage or unverified requirement blocks the affected stage. A purchase debits funds once; a later issue from stock is use without second payment; an inclusive contract cannot also generate an itemized charge for the same supply. Standard play records needs in broad terms (covered, short, unknown); Advanced itemizes by catalogue ID, unit and quantity; Simulation also tracks orders, transit and lots. Paper line: stage, lead/supervisor, dependency, required, held, ordered, received, reserved, spent, remainder, labor credited, check/condition, next step.

**Forms and trade units (approved definitions only).** Seventeen material forms MAT-086 to MAT-102 are approved as forms with trade units and bulk/small package sizes: MAT-086 asphalt shingle (bundle, 40/1); MAT-087 clay roof tile (sq ft of coverage, 100/10); MAT-088 fibre batt insulation (roll, 10/1); MAT-089 loose-fill insulation (bag, 20/1); MAT-090 weather membrane (roll, 4/1); MAT-091 sealant cartridge (cartridge, 12/1); MAT-092 window glass sheet (sq ft, 102/6, reference pane 6 sq ft; bulk 17 panes); MAT-093 copper pipe and MAT-094 plastic pipe (1/2 inch, foot, 100/10); MAT-095 building wire (foot, 250/25); MAT-096 toilet fixture (each, 4/1); MAT-097 lavatory basin (each, 4/1); MAT-098 duct section (each, 20/1); MAT-099 louvred vent (each, 20/1); MAT-100 Portland cement and MAT-101 hydrated lime (bag, 40/1); MAT-102 structural steel angle (foot, 100/6). No universal mass conversion. Existing records get trade units: MAT-001 softwood board foot (bulk bundle of 1,000 board feet), MAT-003 plywood sheet (bulk bundle of 20 sheets), MAT-047 sand and MAT-048 gravel cubic yard (bulk 1 cubic yard). A form supplies no quantity or stock. Whole packages are paid in full; the remainder is stock. **Not approved and not shown:** every price and valuation, net and shipping masses, labor-content values, availability defaults and the six construction equipment records (all Proposed; see Not shown).

## 8. Crew valuation and the optional planning exercise [PROVISIONAL]
**Optional crew value (DR-06 adjustable default).** Standard crew mix by labor hours: 15% lead at the required level, 35% skilled one level below (floor level I), 50% general labor at level 2. Shares must be lead, skilled and labor, none negative, totalling 100%. Wage per worker-day = lead share × wage of the required level + skilled share × wage one level below + general share × wage of level 2; value = labor hours ÷ 8 × that wage. Pricing does not establish eligibility. Reference wage schedule (Blackbox reference profile values, supplied per campaign): levels I–V at 2, 3, 5, 8, 12 VU per 8-hour day, blended 2.50, 2.65, 3.30, 4.45, 6.10 VU at the default mix. Worked: a 2,000-hour level-V house is 1,525 VU at 15/35/50 (6.10/day), 1,800 VU at 30/30/40 (7.20/day), 3,000 VU at 100% lead, and 1,375 VU at 50/50 with no lead (a cost comparison only). Starting funds cannot buy it; labor value is not an offered price. Finding RF-32 (level-2 general labor wage exceeds some skilled and lead wages at levels 1–2) is unresolved; no wage change.

**Optional material planning exercise (R-03.3–4 and 7–10).** Provisional planning only; never needed for play and never a stock, labor or money conversion. Select the base scale before labor adjustments; scales 1–10 use 1, 2, 4, 8, 16, 32, 64, 128, 256 and 512 construction material units (CMUs). Faster labor never reduces materials (a house is 128 planning units at 820, 1,400 or 2,000 hours). Share of CMUs by category:

| Profile | Structural | Foundation | Enclosure | Fixtures and fittings | Utilities | Finishing | General consumables |
|---|---:|---:|---:|---:|---:|---:|---:|
| R residential | 30% | 15% | 25% | 10% | 10% | 5% | 5% |
| W workshop | 35% | 20% | 20% | 5% | 10% | 5% | 5% |
| A agricultural | 35% | 20% | 25% | 5% | 5% | 5% | 5% |
| I institutional | 25% | 15% | 20% | 10% | 20% | 5% | 5% |

Profile assignments are illustrative; per-structure CMU rows are pointer-only (owning file, section 7b). A category share is a planning share, never a count of panels or a price.

## 9. Settlement labor and review
**Settlement scale:** none defined; a settlement's scale is its declared population (labels are non-mechanical; capacity comes from facilities, staff and inputs). Population matters only where a rule reads it (for example water, sanitation and food demand at population ÷ 10 service units a day).

**Available labor.** A labor-day is eight active hours of one eligible worker. At each scheduled review the GM sets labor for the interval by recorded workers, a declared labor pool (one number of labor-days for unlisted workers), or both. (1) Everything draws on the same labor once; a listed worker is not also in the pool, and time already reserved elsewhere is not available again. (2) It is time, not stock: unused labor-days are gone when the interval ends; progress is kept; an event-prompted extra review does not end the interval. (3) It is not qualification: a pool never satisfies a competency, supervision, crew, tool or workspace requirement. (4) Shortfall: work waits or a facility runs at the capacity its remaining staff support. No Foundation conversion from population to labor; a campaign may configure one and record it. Labor scales with actual interval length (60 labor-days in four weeks is 30 in two, 120 in eight); never declare the same time twice. Example: pool 60 plus an engineer's 20; mill staffing takes 25, a cistern 30, leaving 5 in the pool; a 15-day repair does not fit; the 5 do not carry over.

**Settlement condition.** No overall score; read needs from service ratings 0–6 or simple utility states, morale 0–6, market state and availability profile, and events/facility condition/backlog/open projects/disputes. Never add, average or convert them into one number. The campaign or GM chooses the review interval (in elapsed time), writes it on the sheet; a change applies from the next scheduled review. At a review: post arrivals/departures/events; update services; apply morale triggers; set labor if a new interval begins; check projects and due events. Each event counts at one review only; a review does not itself advance a project or bring annual maintenance forward. A settlement keeps its identity through changes of leader, name or controlling faction.

**Settlement record and operations.** Stable ID, location/map, population, leadership, housing, water, sanitation, food, energy, healthcare, workshops, storage, education, trade, labor, morale, infrastructure; separate installed capacity, operational capacity, demand and actual service; no prescribed political system. Completed construction creates a facility record, not automatic service. Operational capacity = min(installed capacity, staffing-supported capacity, input-supported capacity) in consistent service units (an unavailable prerequisite can reduce it to 0); delivered = min(demand, operational capacity); shortfall = max(0, demand − delivered). Declare staffing and upkeep per interval; no double-booked workers or stock; no negative population. A shortfall is recorded and by itself causes no casualties, damage, population change, morale penalty or faction consequence. Example: clinic installed 10, staffing 6, supplies 4 delivers at most 4. The capacity abstraction is Provisional (calibration outstanding) [PROVISIONAL].

## 10. Not shown
Excluded: Proposed F22H material masses, shipping factors, valuations, labor-content values, availability defaults, price lookup tables, the six construction equipment records EQ-C01–C06, the proposed bulk lots (R-03.9), the construction quantity and valuation assumptions section (Proposed), and the proposed family-house take-off; unresolved findings RF-33 to RF-37 and RF-38 to RF-48 (recorded in the owning file); profile-supplied rows relocated to the campaign catalogue (pointer-only); catalogue alternative DZ-P-001 for the supervising lead (Proposed). Superseded: printed 7.4 crew sizes 6/12/30. GM-only: none in this file.
