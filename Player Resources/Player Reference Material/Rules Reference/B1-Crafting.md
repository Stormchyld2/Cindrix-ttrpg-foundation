# Rules Reference B1 — Crafting and Manufacturing

```
Aid: Rules Reference B1 — Crafting and Manufacturing | Kind: reference sheet
Audience: Shared
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-009 Crafting (U16, F21, Block 4) — #u16--crafting-and-manufacturing-full-owner-approved-provisions, #f21-crafting-and-manufacturing, #approved-roll-under-workmanship-thresholds--2026-11-30, #block-4-ordinary-crafting-at-the-table-author-direction-2026-12-09
Modules required: Crafting and manufacturing (the module that selects the crafting project framework); Simulation-level detail (lots, reservations, capacity, scheduling) only when the GM elects it
Excluded when module disabled: yes (the whole sheet)
Status classes shown: Approved; Provisional ([PROVISIONAL]: workmanship thresholds and 35%/15% margins need human playtesting). Proposed, Superseded and Unresolved excluded.
This aid is derived. It is not rules authority.
```

Owning file: [Crafting](../../../Rules%20and%20Mechanics/Crafting.md). Related sheets: [Construction](B1-Construction.md), [Agriculture and Animal Husbandry](B1-Agriculture-Husbandry.md), [Economics and Trade](B1-Economics-Trade.md), [Survival](B1-Survival.md), [Equipment Design](B1-Equipment-Design-Catalogues.md).

All mechanics are fictional tabletop abstractions, not real-world fabrication guidance. Paper, pencil and the existing D100 suffice; Theater of the Mind throughout. The same framework serves every genre (a blacksmith, a mechanic, an engineer); games supply recipes, materials, tools and competencies. Keys of the form DZ-LOCAL, DZ-G, DZ-P, SL-G, SL-P and CO-BP are catalogue keys, not Foundation values; the campaign supplies those records.

## 1. Purpose and prerequisites
Crafting covers manufacturing, maintenance, repair and material processing. Use one inventory ledger and one time record: [Time and Actions](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md) governs time, [Inventory Rules](../../../Rules%20and%20Mechanics/Inventory%20Rules.md) governs stock, condition and custody; resources and production follow [Survival](B1-Survival.md) and [Agriculture](B1-Agriculture-Husbandry.md); facility capacity follows [Property and Facilities](B1-Property-Facilities.md); quotes and payment follow [Economics and Trade](B1-Economics-Trade.md). **No second stock ledger and no second progress tracker.** Labor hours, elapsed time and stages recorded here (and under Construction) are the authoritative progress record.

Required before work: the lead's competency and level, the tools, the materials, the workspace, and the time. A missing prerequisite blocks the start. Declare every requirement and every failure consequence before work begins.

## 2. The seventeen disciplines (a reusable library)
| ID | Discipline | ID | Discipline |
|---|---|---|---|
| CRD-01 | Carpentry and woodworking | CRD-10 | Brewing and fermentation |
| CRD-02 | Blacksmithing | CRD-11 | Agriculture and horticulture |
| CRD-03 | Metalworking and fabrication | CRD-12 | Animal husbandry |
| CRD-04 | Leatherworking | CRD-13 | Pottery and ceramics |
| CRD-05 | Sewing and textiles | CRD-14 | Soap and candle making |
| CRD-06 | Electronics | CRD-15 | Construction and masonry |
| CRD-07 | Mechanical repair | CRD-16 | Basketry and cordage |
| CRD-08 | Automotive repair | CRD-17 | General handicrafts |
| CRD-09 | Cooking and food production | | |

A game selects the disciplines it uses and may add its own. Candidate additions named for one game (alchemy, enchantment, rune inscription, scroll and tome creation, jewelry and gem cutting, magical artifact and construct creation, specialized weapon and armor crafting) are candidates only, not approved content; check existing competency coverage before adding one. Occupation routes and competency mapping for the disciplines are candidate routes, not competency IDs or automatic qualifications.

## 3. Universal procedure
| Step | Procedure | Action |
|---|---|---|
| 1 | Select project | Establish the intended item, repair or output. |
| 2 | Validate requirements | Check competencies, materials, tools and facilities. |
| 3 | Allocate resources | Commit materials, labor and available capacity. |
| 4 | Perform work | Advance the campaign clock and project progress. |
| 5 | Resolve outcome | Routine success or one meaningful D100 check. |
| 6 | Complete project | Record workmanship, consume inputs, update inventory. |

| Project type | Resolution |
|---|---|
| Routine | No roll when qualified and feasible |
| Important | One D100 check |
| Major | Staged project resolution |

No roll per hour and no roll per component.

**Project states:** planned, ready, active, paused or assessment, completed or abandoned. Reserve inputs and capacity, validate access, allocate exclusive labor once, record actual elapsed time. Inputs are consumed at the declared stages; cancellation releases only unconsumed reservations (spent material is not refunded). Progress = min(1, credited labor ÷ required labor), subject to the elapsed minimum and dependencies. Several workers contribute distinct hours only where the task allows; no speedup beyond capacity. At the meaningful uncertain completion use the existing D100 with one lead and helpers under rule R02; no extra check per hour. A worker's time is exclusive. Repair targets the existing item; manufacture creates a new lot.

## 4. Ordinary crafting at the table (Block 4)
Changes no approved value. Paper play needs only the recipe card, the inventory list and one D100.
1. **Routine work (no roll).** Competency, tools and materials in hand and nothing uncertain depends on the result: the work succeeds. Spend the listed time and materials and update the inventory once. No roll, reservation, staging or ledger.
2. **Important work (one D100).** A meaningful risk or quality choice exists (rare or specialized item, damaged or poor materials, a deadline, a repair that matters): roll once against the roll-under workmanship thresholds below, with one lead and the usual helpers. Success meets the specification; a strong result may improve one quality criterion named before work; failure means rework (declared extra time and materials, usable work kept) or a declared imperfect output; critical failure triggers the setback the GM named before work. No automatic catastrophe and no free extra output.
3. **Repair.** A repair restores the item one condition step; the player decides whether to repair, rebuild or replace. A routine repair with tools and parts needs no roll; a repair that matters is important work.
4. **Major projects.** For a named facility (the fourteen mapped in the construction rules), hours, crew, scale and stages come from [Construction](B1-Construction.md) (DR-09, 2026-12-09); the generic size classes apply only where no mapping exists. Staged construction and production chains keep their stages and checks. A failed construction stage with no announced consequence: spent time and materials stay spent, the stage is recorded Failed / Pending Rework and is not completed, redo allowed. Repairs keep the rework rule of item 2.
5. **Resources.** Valuable materials, specialized equipment and power are spent as listed; ordinary consumables covered by a lifestyle are not tracked.

Component lots, reservations, workshop capacity and scheduling are optional detail for a GM who wants them. The construction/crafting boundary: the F22D construction check and ladder govern buildings; the item-repair procedure here does not duplicate building restoration, and the routine-workmanship choice does not replace the specific construction check. Rework requires declared additional time and materials. Output posting is idempotent: record the output once. Substitutions must be approved in the recipe and validated for compatibility; example stages or repairs are not universal recipes or free condition upgrades.

## 5. Workmanship and quality [PROVISIONAL]
Four classifications (the earlier three-tier equipment-quality wording is superseded; Basic, Standard, Superior and Exceptional govern). Quality is distinct from current condition, rarity and magical power. Do not create a second workmanship scale.

| Workmanship | Minimum competency level |
|---|---|
| Basic | I |
| Standard | I |
| Superior | II |
| Exceptional | III |

Use the canonical D100 roll-under method (R01–R03 and the competency/difficulty bonuses). Let T be the canonical adjusted target (1–99), r the natural roll, M = T − r. Resolve canonical critical success and failure and success first. For a successful rolled project assign quality in this priority order:
1. **Exceptional** if competency level 3 or higher and r ≤ E, with E = 6 at level 3, 11 at level 4, 16 at level 5 (equivalent to M ≥ T − E). Chance is min(T, E)%, including natural 01. None below level 3.
2. **Superior** if level 2 or higher and M ≥ ceil(0.35 × T), unless already Exceptional.
3. **Standard** if M ≥ ceil(0.15 × T), unless already higher.
4. Otherwise **Basic**.

A level 1 crafter's best result is Standard; level 2's best is Superior. Natural 01 is a critical success but does not bypass the tier gate (apply canonical critical-success effects separately without granting a forbidden tier). Natural 100 is always critical failure and never Exceptional. Difficulty shifts T, not the roll or the Exceptional cutoffs. On a failed check use the recipe-declared rework or material consequences.

| Level | Exceptional roll |
|---|---|
| I, II | Ineligible |
| III | 01–06 |
| IV | 01–11 |
| V | 01–16 |

Worked reference at final adjusted target 60 (percent; each row totals 100; these are outcomes at the same final target, not typical targets by level):

| Level | Basic | Standard | Superior | Exceptional | Failure |
|---|---:|---:|---:|---:|---:|
| I | 9 | 51 | 0 | 0 | 40 |
| II | 9 | 12 | 39 | 0 | 40 |
| III | 9 | 12 | 33 | 6 | 40 |
| IV | 9 | 12 | 28 | 11 | 40 |
| V | 9 | 12 | 23 | 16 | 40 |

Example (target 60, level 3): rolls of 6, 7, 40 and 52 give Exceptional, Superior, Standard and Basic; a 61 fails.

**Qualified routine work** may take guaranteed Standard with no roll, or the player may opt into this one roll with the recipe-declared downside; materials, tools, labor and elapsed time are unchanged. Exceptional frequencies 6/11/16% are design calibration targets, not fixed probabilities at varying targets. **Caveats: approved 2026-11-30; human playtesting is required and nothing here is validated.** At very low T a large share of rare successes is Exceptional (never above min(T, E)%); at high T the Exceptional rates stay 6/11/16% rather than growing with skill.

## 6. Labor and elapsed time
Labor hours (active work) and minimum elapsed time are distinct and are mechanical time; narration pace and the local calendar change neither. Work split over several periods adds up without repeating materials or checks. More workers cannot reduce a project below its minimum elapsed time or exceed workshop capacity.

Example, 12 labor hours with a 6-hour minimum (parallel work permitted, capacity sufficient): one worker 12 h; two, three or four workers 6 h each total elapsed.

## 7. Recipe record fields
Every recipe supports: recipe ID and version; discipline; output (item, material or service); quantity; governing skill; required competencies and minimum levels; materials; substitutions (permitted alternatives); tools; facility; labor hours; minimum elapsed time; difficulty (the D100 modifier); quality criteria; failure consequences (rework, waste or setback); availability (historical and regional feasibility); source and status. Magical recipes may add magical knowledge, reagents, energy or specialized facilities. Also record capacity and the repair target where applicable. New materials need stable IDs; no free conversion of retail packages into ration units. No real-world hazardous fabrication instructions.

## 8. Repair, maintenance and salvage
Condition progression: Unusable → Degraded → Usable. An ordinary successful repair restores one condition step. Repair keeps the item's identity; manufacturing creates a new item; salvage consumes or retires its source and records recovered materials once. Maintenance does not improve original workmanship. The 1–5 durability and repairability ratings are retired (E16-M1-D01); use the condition states ([Equipment Design](B1-Equipment-Design-Catalogues.md)). Quality 1–5 and complexity 1–5 are not automatic bonuses. Repairability informs declared feasibility, tools, labor and parts; no universal repair discount; no automatic wear checks after every use.

## 9. Production chains and magical crafting
| Production stage | Examples |
|---|---|
| Raw resources | Ore, timber, fibers, harvested ingredients |
| Processed materials | Metal, lumber, textiles, prepared ingredients |
| Components | Fittings, handles, assemblies |
| Finished products | Tools, clothing, equipment |
| Maintenance and recycling | Repair, refurbishment, salvage |

Each stage needs its own inputs, time, competency and capacity. Routine crafting does not track the entire chain. Magical crafting (alchemy, enchantment, rune inscription, scroll, artifact, construct, ritual) extends the same framework; workmanship and magical effectiveness stay separate (an exceptional sword is not automatically enchanted). Magical crafting costs, prerequisites, failure effects and power limits are not established; no magical-crafting numbers exist in this rule.

## 10. Commercial crafting
Supports personal use, commissions, workshop businesses, merchant production, settlement industries and institutional contracts. No guaranteed buyer; no automatic sale at catalogue retail price; no duplicated materials or output; no guaranteed profit; payment and delivery recorded once. A supplier contract records contract ID, buyer, supplier, approved recipe/output, quantity, unit payment, minimum acceptance criteria, delivery location and deadline, materials responsibility, inspection, rejection and rework terms, payment timing and status. A project reserves materials and labor; delivery transfers accepted goods once; payment occurs once on agreed terms. Gross margin = accepted revenue − materials, freight, fees and other declared costs (labor opportunity cost and overhead recorded separately). Quotes, consent and integer currency follow [Economics and Trade](B1-Economics-Trade.md); a settlement contract needs a functioning local buyer. Means mode uses GM adjudication, not a cash ledger.

## 11. Complexity configurations
| Configuration | Crafting management |
|---|---|
| Quick Start | Essential repairs and simple projects |
| Casual | Materials, time and one check when necessary |
| Standard | Recipe cards and workmanship |
| Advanced | Components, substitutions and repair requirements |
| Simulation | Production chains, facilities and scheduling |
| Custom | Selected compatible procedures |

## 12. Package and inventory conventions (approved 2026-12-12 / D8 2026-12-13)
For a package turned into an inventory entry: confirm the actual lot, unit, usable quantity, condition and compatibility (a listing or quote proves neither stock nor yield); check lead competency, tools, workspace, power, capacity and time; resolve once with the existing D100 for both success and workmanship; check the destination before posting (repair updates the existing item; a stock transformation accounts for its source). Verified lot-specific net quantities supersede defaults; credit only compatible identified contents; record consumption once and never keep both a package and its consumed contents as stock. **Non-transferable hold:** a package whose count is unresolved stays one carried item (carry, store, trade or give it) and cannot be opened into counted stock, converted by mass or posted into a recipe or planting; a character needs a separately acquired lot whose count was recorded when obtained. Specific per-archetype default quantities are catalogue data: see the owning file's R-02 table (pointer-only).

## 13. Not shown
Excluded: all content under the Proposed headings (proposed crafting data; discipline competency and equipment tables and 85 material profiles; container and package crosswalk; material packages and specialty tool quotes; Core crafting projects, output definitions and recipes), specialist tool candidates CT-001–CT-016, the unresolved SKU package table (pointer-only), Blackbox profile recipe allocations and occupation IDs (reference-profile planning), and the superseded roll-high model and historical amendment record. Magical crafting numbers do not exist. GM-only: none in this file.
