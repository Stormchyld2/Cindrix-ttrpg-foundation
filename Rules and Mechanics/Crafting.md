# Crafting

## U17 connection — construction projects and building repair

The full approved [U17 Construction](Construction.md#u17--construction-full-owner-approved-provisions) and [Property and Facilities](Property%20and%20Facilities.md#u17--property-and-facilities-full-owner-approved-provisions) procedures use the F21 contract, actual materials and actual time, but F22D owns the ten-scale construction ladder, required stages at scale 8+, failure/rework and handover. The routine-workmanship choice does not replace the specific construction check, and the F21 item-repair procedure does not duplicate F22C building restoration. Apply the U17 owner procedures when the relevant module is selected. U16 remains authoritative for manufacturing/workmanship.

## U16 — Crafting and Manufacturing: full owner-approved provisions

**Status:** Owner approved 2026-12-20 (Jay: “i approve document it in whole not summaries”). **Source:** Jay-supplied discussion `Pasted text(20261220-175251).txt`, lines 9124–9755, presented as a proposal in that discussion and subsequently approved in full. All 26 decisions and complete textual design provisions follow. Original proposal wording, figures, examples, restrictions and status qualifications are retained. Tables and the split formula from the extraction have been reformatted without changing values. The target-60 calculator has been restored as a table using the existing approved reference example, not a new calibration. Separate module proposals, proposed recipe/material data and future numerical calibrations remain non-operational until specifically approved; nothing in this approval automatically activates them. All mechanics are fictional tabletop abstractions, not real-world fabrication guidance.

The Foundation should support crafting, manufacturing, maintenance, repair and material processing across all genres.

A blacksmith in Avendria's Legacy, a mechanic in Blackbox Protocol and an engineer in a science-fiction setting should use the same underlying production framework, with different recipes, materials, tools and competencies.

### 1. Universal crafting disciplines

Retain all seventeen existing crafting disciplines as a reusable content library.

| ID | Discipline |
| --- | --- |
| CRD-01 | Carpentry and woodworking |
| CRD-02 | Blacksmithing |
| CRD-03 | Metalworking and fabrication |
| CRD-04 | Leatherworking |
| CRD-05 | Sewing and textiles |
| CRD-06 | Electronics |
| CRD-07 | Mechanical repair |
| CRD-08 | Automotive repair |
| CRD-09 | Cooking and food production |
| CRD-10 | Brewing and fermentation |
| CRD-11 | Agriculture and horticulture |
| CRD-12 | Animal husbandry |
| CRD-13 | Pottery and ceramics |
| CRD-14 | Soap and candle making |
| CRD-15 | Construction and masonry |
| CRD-16 | Basketry and cordage |
| CRD-17 | General handicrafts |

Individual games select applicable disciplines and introduce additional ones as necessary.

For Avendria, potential additions include:

Alchemy and potion making.

Enchantment.

Rune inscription.

Scroll and tome creation.

Jewelry and gem cutting.

Magical artifact creation.

Magical construct creation.

Specialized weapon and armor crafting.

These are candidate disciplines, not yet approved Avendrian content. Existing competency coverage should be checked before introducing new skills.

### 2. Universal crafting procedure

| Step | Procedure | Action |
| --- | --- | --- |
| 1 | Select project | Establish the intended item, repair or output. |
| 2 | Validate requirements | Check competencies, materials, tools and facilities. |
| 3 | Allocate resources | Commit materials, labor and available capacity. |
| 4 | Perform work | Advance the campaign clock and project progress. |
| 5 | Resolve outcome | Routine success or one meaningful D100 check. |
| 6 | Complete project | Record workmanship, consume inputs and update inventory. |

Retain the three existing approaches:

| Project type | Resolution |
| --- | --- |
| Routine | No roll when qualified and feasible |
| Important | One D100 check |
| Major | Staged project resolution |

No unnecessary crafting rolls per hour or per individual component.

### 3. Workmanship and quality

The current Foundation source establishes four workmanship classifications, rather than the three summarized during U12.

| Workmanship | Minimum competency level |
| --- | --- |
| Basic | I |
| Standard | I |
| Superior | II |
| Exceptional | III |

The existing approved D100 roll-under workmanship system remains authoritative.

For a successful check, let `T` represent the adjusted target and `r` the natural roll.

**Success margin:** `M = T − r`.

| Quality | Requirement |
| --- | --- |
| Exceptional | Roll within the competency's exceptional threshold |
| Superior | Margin ≥ 35% of target, rounded up |
| Standard | Margin ≥ 15% of target, rounded up |
| Basic | Successful check below Standard threshold |

Apply quality classifications from highest to lowest, respecting competency eligibility.

### 4. Exceptional workmanship

Retain the existing exceptional-quality thresholds.

| Competency | Exceptional roll |
| --- | --- |
| I | Ineligible |
| II | Ineligible |
| III | 01–06 |
| IV | 01–11 |
| V | 01–16 |

A natural 01 does not bypass competency eligibility.

**Crafting workmanship probabilities — adjusted D100 target 60**

The original extracted calculator lists competency levels I–V and the Basic, Standard, Superior, Exceptional and Failure outcomes. The extracted chart values for the illustrated profile are Basic 9%, Standard 12%, Superior 33%, Exceptional 6% and Failure 40%. The full approved target-60 reference example in the existing canonical F21 rule below provides all five rows (each row totals 100%; no new thresholds):

| Competency level | Basic | Standard | Superior | Exceptional | Failure |
| --- | ---: | ---: | ---: | ---: | ---: |
| I | 9% | 51% | 0% | 0% | 40% |
| II | 9% | 12% | 39% | 0% | 40% |
| III | 9% | 12% | 33% | 6% | 40% |
| IV | 9% | 12% | 28% | 11% | 40% |
| V | 9% | 12% | 23% | 16% | 40% |

These are values at the same final adjusted target, not typical targets by competency level. The original interactive calculator/graphic is not present in the text extraction; its readable values and the existing approved reference example are preserved here.

Existing approved November 30 roll-under calibration. Human playtesting remains required.

Qualified routine work may instead produce guaranteed Standard workmanship without a roll.

U12 reconciliation required: the earlier three-tier equipment quality summary must not overwrite this approved four-tier crafting system. I recommend preserving the source-authoritative terminology and documenting the correction.

**Owner-approved U16-09 implementation:** The authoritative craftsmanship terminology is Basic, Standard, Superior and Exceptional; the earlier U12 three-tier equipment-quality wording is superseded. [Inventory Rules](Inventory%20Rules.md#7-equipment-quality) documents the correction and retains the original U12 wording for provenance. Quality remains distinct from current equipment condition, rarity and magical power. Do not establish a second workmanship scale or modify any approved thresholds.

### 5. Standardized recipe records

Every recipe should support the following information.

| Field | Purpose |
| --- | --- |
| Recipe ID and version | Stable reference |
| Discipline | Applicable crafting field |
| Output | Item, material or service produced |
| Quantity | Completed output |
| Governing skill | Resolution |
| Required competencies | Eligibility |
| Materials | Required inputs |
| Substitutions | Permitted alternatives |
| Tools | Necessary equipment |
| Facility | Workspace requirements |
| Labor hours | Active work required |
| Minimum elapsed time | Processes requiring time |
| Difficulty | Applicable D100 modifier |
| Quality criteria | Workmanship effects |
| Failure consequences | Rework, waste or setback |
| Availability | Historical and regional feasibility |
| Source and status | Mechanical authority |

Magical recipes may include additional requirements such as magical knowledge, reagents, energy or specialized facilities.

### 6. Labor and project duration

Retain the distinction between labor hours and elapsed time.

For example, a project requiring twelve labor hours and a minimum of six elapsed hours could be completed by two qualified workers contributing six hours each.

Adding more workers cannot reduce the project below its minimum elapsed duration or exceed workshop capacity.

Example: 12 labor hours, 6-hour minimum

| Workers | Elapsed time |
| --- | --- |
| One worker | 12 hrs |
| Two workers | 6 hrs |
| Three workers | 6 hrs |
| Four workers | 6 hrs |

Assumes parallel work is permitted and sufficient facility capacity exists.

### 7. Repair, maintenance and salvage

Retain the existing equipment condition system.

**Condition progression:** Unusable → Degraded → Usable.

An ordinary successful repair restores one condition step under the existing procedure.

Repair retains the original item's identity. Manufacturing creates a new item. Salvage consumes or retires its source and records recovered materials once.

Maintenance does not automatically improve original workmanship.

The proposed durability and repairability ratings of 1–5 remain proposed until separately calibrated and approved.

### 8. Material processing and manufacturing

Support interconnected production chains using the existing project framework.

| Production stage | Examples |
| --- | --- |
| Raw resources | Ore, timber, fibers, harvested ingredients |
| Processed materials | Metal, lumber, textiles, prepared ingredients |
| Components | Fittings, handles, assemblies |
| Finished products | Tools, clothing, equipment |
| Maintenance and recycling | Repair, refurbishment, salvage |

Each production stage requires its own applicable inputs, time, competency and capacity.

Routine crafting does not require players to track the entire production chain. Detailed manufacturing remains available when the campaign warrants it.

### 9. Magical crafting and alchemy

Future magical crafting modules should extend the same framework.

| Discipline | Potential output |
| --- | --- |
| Alchemy | Potions, elixirs, remedies |
| Enchantment | Equipment with magical properties |
| Rune inscription | Objects bearing magical effects |
| Scroll creation | Stored spell effects |
| Artifact creation | Specialized supernatural items |
| Construct creation | Magical entities or animated objects |
| Ritual crafting | Objects requiring ritual preparation |

Workmanship and magical effectiveness remain separate.

An exceptionally crafted sword is not automatically enchanted, and a powerful enchanted sword does not necessarily possess exceptional physical workmanship.

Magical crafting costs, prerequisites, failure effects and power limitations will be established during Phase 2.

### 10. Commercial crafting

Retain existing supplier contracts and commercial production procedures.

Crafting should support personal use, commissioned work, workshop businesses, merchant production, settlement industries and institutional contracts.

The existing economic restrictions remain:

No guaranteed buyer.

No automatic sale at catalogue retail price.

No duplicated materials or output.

No guaranteed profit.

Payment and delivery recorded once.

Characters can develop careers as professional artisans without needing to belong to a particular adventuring class.

### 11. Crafting complexity configurations

| Configuration | Crafting management |
| --- | --- |
| Quick Start | Essential repairs and simple projects |
| Casual | Materials, time and one check when necessary |
| Standard | Recipe cards and workmanship |
| Advanced | Components, substitutions and repair requirements |
| Simulation | Production chains, facilities and scheduling |
| Custom | Selected compatible procedures |

All configurations remain playable entirely through Theater of the Mind, paper records and the existing dice system.

### 12. Owner-approved decisions

| ID | Approved decision (original wording) |
| --- | --- |
| U16-01 | Retain the universal crafting project framework. |
| U16-02 | Preserve all seventeen existing crafting disciplines. |
| U16-03 | Support expandable game-specific disciplines. |
| U16-04 | Retain routine, important and major project resolution. |
| U16-05 | Retain canonical D100 roll-under crafting. |
| U16-06 | Retain the four approved workmanship classifications. |
| U16-07 | Retain existing workmanship thresholds. |
| U16-08 | Retain competency-based quality eligibility. |
| U16-09 | Reconcile U12 terminology with authoritative crafting rules. |
| U16-10 | Establish standardized recipe records. |
| U16-11 | Retain labor and elapsed-time distinctions. |
| U16-12 | Retain facility capacity and concurrent labor restrictions. |
| U16-13 | Retain equipment maintenance and repair procedures. |
| U16-14 | Retain salvage and material recovery procedures. |
| U16-15 | Preserve durability and repairability proposal classifications. |
| U16-16 | Retain material processing and production chains. |
| U16-17 | Maintain one authoritative inventory ledger. |
| U16-18 | Support alchemical crafting. |
| U16-19 | Support enchantment and magical artifact creation. |
| U16-20 | Support advanced technological manufacturing. |
| U16-21 | Retain commercial crafting and supplier contracts. |
| U16-22 | Support all six complexity configurations. |
| U16-23 | Preserve existing material, tool and recipe records. |
| U16-24 | Preserve source values and approval classifications. |
| U16-25 | Require explicit calibration of new crafting mechanics. |
| U16-26 | Maintain Theater of the Mind and tabletop independence. |

> Original recommendation: My recommendation is to approve all twenty-six decisions.
>
> **Owner decision:** Jay explicitly approved all twenty-six U16 decisions on 2026-12-20 and directed that they be documented in whole, not summaries.

Source reviewed: Crafting.md.

The source explicitly identifies outstanding structured-data reconciliation involving seventeen disciplines, eighty-five materials, fifty proposed recipes and equipment cross-references. These records must be preserved, but their completeness cannot yet be certified. The source retrieval was also partially truncated.

No new numerical crafting mechanics are being established in this package.

### Source authority and cross-system application

The original F21 rule and its later owner-approved amendments below remain the detailed procedure authority. The November 30 roll-under workmanship threshold calibration and its playtesting caveat are unchanged. Apply canonical R01–R03 resolution and CCDD-20, one lead and authorized helpers, predeclared recipe consequences, and existing prerequisites. Natural 01/100 follow canonical success/failure handling; neither creates a workmanship tier beyond the competency gate. In routine qualified work, the player can accept guaranteed Standard workmanship or opt into one quality-risk roll with the recipe-declared downside, as already approved in F21. The full retained F21 discipline map, material records, tool/package crosswalks, recipe records and status labels remain below; U16 does not certify the outstanding structured-data reconciliation or promote proposed content.

- Time, exclusive labor, and elapsed minimums: [Time and Actions](Time%20and%20Actions.md).
- Eligibility and training: [Skills](Skills.md), [Competencies](Competencies.md), and [Advancement and Training](Advancement%20and%20Training.md).
- Stock, repair identity, and custody: [Inventory Rules](Inventory%20Rules.md); resources/production: [Survival](Survival.md), [Agriculture](Agriculture.md), and [Construction](Construction.md), with applicable facility rules in [Property and Facilities](Property%20and%20Facilities.md). No new stock ledger.
- Purchases, supplier agreements, quotes and accepted payments: [Economics and Trade](Economics%20and%20Trade.md). Workmanship, pricing, actual demand, and consent are distinct.
- Complexity configuration: [Optional Rules](Optional%20Rules.md); GM adjudication: [Game Master Rules](../Game%20Master/Game%20Master%20Rules.md). At U16 approval, U17 onward and E01–E18 remained pending. U17 was subsequently approved; this package establishes no new numerical crafting mechanics.

> **Retained F21 source and approved procedures:** The complete existing file follows unchanged. Its original detailed mechanics, calibration, data tables, setting-reference material, and proposed-status classifications are preserved. U16 universalizes the framework without reclassifying or deleting any original records.


Original approval and playtest statuses retained. All values are fictional tabletop references. Later approved rulings govern earlier working defaults. Historical analysis does not establish gameplay completeness. The 17 discipline definitions, 85 material records, 50 proposed recipes and purchase/package crosswalks remain pending structured-data reconciliation; this file is not a complete crafting reference.

Source: [Mechanics/Crafting-and-Construction/F21-Crafting-and-Manufacturing.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Mechanics/Crafting-and-Construction/F21-Crafting-and-Manufacturing.md) · blob `878a88301acb092b7d95ad1e2a8634604f9027ba`.

# F21 Crafting and Manufacturing

This file is the tabletop authority for this subject (historical source: DESIGN-NOTES F21, not compared line by line); delegated working foundation, not final publication. Existing shared mechanics remain authoritative.

## Project contract
Use F11 time and F17/F20 stock ledgers, not a separate inventory. Recipe/project ID, version, output/unit, prerequisites, competency, tools, workspace, input quantities, substitutions, labor hours, elapsed minimum, capacity, difficulty, quality criteria, maintenance and waste. Repair targets existing instance; manufacture creates new lot. Declare all requirements and failure consequences before work. No real-world hazardous fabrication instructions.
## Procedure
Planned → ready → active → paused/assessment → completed or abandoned. Reserve inputs and capacity, validate access, allocate exclusive labor once, record actual elapsed time. Inputs consumed at declared stages, reservations released on cancellation; consumed material not magically refunded. Work progress=min(1,credited labor/required labor), subject to elapsed minimum and dependencies. Multiple workers contribute distinct hours only where task allows; no automatic speedup beyond capacity. At meaningful uncertain completion use existing D100, one lead and R02 helpers; no extra check per hour. Routine feasible work succeeds without roll. Impossible missing prerequisite blocks start.
## Quality and failure
Delegated qualitative outcomes: ordinary success meets specification, strong or better may improve a predeclared quality criterion, failure yields incomplete/rework or declared imperfect output, critical failure invokes predeclared fictional setback. No automatic catastrophe or free extra output. Rework requires declared additional time/materials; preserve usable work. Output transaction idempotent; maintenance updates condition not duplicate ownership. Substitution explicitly validated for compatibility and revised requirements.
## Modes and deliverables
Standard recipe card and completion block; Advanced components, substitutions and repair quality; Simulation production chain, workshop capacity and scheduling. Example fictional project requires 12 labor hours and 6 elapsed hours, two eligible workers each contribute6; completion possible after6h, not3h. F22 uses same project schema; F36 calibrates recipe times, quality and costs. Catalogue recipe data remains production work.

## Approved calibration (2026-11-25)
The user-approved numbers stated in this file govern (historical source: DESIGN-NOTES, Outstanding work 7.4). Full source parity is not verified; a value stated neither here nor in another tabletop file is unresolved.

## Progressive crafting expansion
User-approved direction 2026-11-25: specialist-oriented small Core crafting system and corporate supplier opportunities, expanded Signal Lost crafting, comprehensive post-collapse Dead Zone crafting. Discipline mapping and projects are in the sections below. Existing F21 project contract remains authoritative; proposed ratings and recipe allocations are not final mechanics.

## Amendment history (moved)

The superseded roll-high calibration model (2026-11-25) and the canonical D100 reconciliation audit (2026-11-25) were moved verbatim to F21 Crafting Amendment History 2026 11 25 (historical source file, not included in this edition). They are historical record only; the roll-under sections below govern.

## User decision — canonical roll-under quality resolution (2026-11-25)

The user explicitly selected canonical R01–R03 **D100 roll-under** for crafting, with workmanship determined from the **margin of success on that same roll**. This supersedes the earlier operational roll-high quality table. Natural 01 remains critical success and natural 100 remains critical failure; difficulty and competency modifiers come only from canonical R03 and CCDD-20. Routine qualified work may be accepted at guaranteed Standard quality, or the player may opt into one uncertain roll to seek higher quality with the recipe-declared downside. Nonroutine uncertain projects roll as usual. Tier access: level 1 up to Standard, level 2 up to Superior, level 3+ up to Exceptional; prerequisites still apply. Exceptional frequencies of 6%, 11%, 16% for levels 3, 4, 5 are *design calibration targets*, not automatic fixed probabilities under varying skill targets. The thresholds below were subsequently approved on 2026-11-30; playtest validation remains required. Recipe-specific failure costs and F18 sale/quote constraints remain in effect.

## Approved roll-under workmanship thresholds — 2026-11-30

**Approved by Jason 2026-11-30 (Block 2 ruling 3), playtest required; formerly candidate only.** Let T be the canonical adjusted D100 target (1–99), r the natural die result, and margin M=T-r. Resolve canonical critical success/failure and success first. For a successful rolled project, assign quality in this priority order:

1. Exceptional if competency level 3+ and r <= E, where E=6 at level 3, 11 at level 4, 16 at level 5. This is equivalent to M >= T-E, preserving margin-of-success resolution. The chance is min(T,E)% for ordinary targets, including the natural 01 critical success. No Exceptional below level 3.
2. Superior if level 2+ and M >= ceil(0.35*T), unless already Exceptional.
3. Standard if M >= ceil(0.15*T), unless already higher.
4. Otherwise Basic. A level 1 crafter's best result is Standard; a level 2 crafter's best is Superior. Natural 01 is a critical success but **does not bypass the tier gate**; apply any canonical critical-success effects separately without upgrading the prohibited workmanship tier.

On a failed check, use recipe-declared rework/material consequences. Natural 100 is always critical failure and never Exceptional. For routine qualified projects the player may take guaranteed Standard with no roll or opt into this one-roll procedure. Required materials, tools, labor and elapsed time are unchanged. The original roll-high table is historical, not operational.

**Example T=60 (standard difficulty, illustrative final target):** L1 Basic 9, Standard 51, Superior 0, Exceptional 0, Failure 40; L2 Basic 9, Standard 12, Superior 39, Exceptional 0, Failure 40; L3 Basic 9, Standard 12, Superior 33, Exceptional 6, Failure 40; L4 Basic 9, Standard 12, Superior 28, Exceptional 11, Failure 40; L5 Basic 9, Standard 12, Superior 23, Exceptional 16, Failure 40. Each row sums to 100. These outcomes are for the same *final target*, not typical target by competency; actual targets include CCDD-20 bonuses.

**Known design caveat:** At very low T, natural 01 and the fixed Exceptional low-roll band make a large share of rare successes Exceptional; the absolute chance still cannot exceed min(T,E)%. At high T the absolute Exceptional rates remain 6/11/16%, rather than growing with skill. The 35% and 15% margin boundaries were owner-approved on 2026-11-30 and require playtesting. Canonical R03 difficulty shifts T, not the roll or the Exceptional cutoffs. Do not present this as fully validated.

## Crafting and other rules

Use the canonical R01–R03 roll-under method. Workmanship does not replace target computation or critical effects. A worker's time is exclusive, materials are consumed by stage, and cancellation returns only unconsumed reserved inputs; spent materials are not restored. A repair keeps the item's identity and creates nothing new. Substitutions must be approved in the recipe, and example stages or repairs are not universal recipes or free condition upgrades. F11 governs time, F17 and F20 materials, F22 facility capacity and F18 quality-sensitive value.

## Proposed crafting data
The material packages, tool quotes, container crosswalk and projects later in this file are proposed content, not new rules or approved catalogue items.

## Block 4: ordinary crafting at the table (author direction 2026-12-09)
This is the standard procedure; it changes no approved value and the sections above are the detail behind it. Competencies, materials, quality, specialized equipment and the consequences of failure are unchanged.

1. **Routine work (no roll).** If the crafter has the competency, the tools and the materials, and nothing uncertain depends on the result, the work succeeds. Spend the listed time and materials and update the inventory once. No roll, reservation, staging or ledger.
2. **Important work (one D100).** If a meaningful risk or a quality choice exists (a rare or specialized item, damaged or poor materials, a deadline, a repair that matters), roll once against the approved roll-under workmanship thresholds with one lead and the usual helpers. Success meets the specification; a strong result may improve one quality criterion named before work; failure means rework (declared extra time and materials, usable work kept) or a declared imperfect output; critical failure triggers the setback the GM named before work. No roll per hour.
3. **Repair decisions.** A repair restores the item one condition step; the player decides whether to repair, rebuild or replace. A routine repair with tools and parts needs no roll; a repair that matters is important work.
4. **Major projects.** **Named facilities.** For a named facility (the 14 mapped in F22D), the hours, crew, scale and stages come from [Construction](Construction.md#1-extension-of-the-approved-ladder) (F22D) (author decision DR-09, 2026-12-09); the generic size classes in the restated §7.4 rule apply only where F22D has no mapping. Staged construction and production chains follow F22D section 7 and keep their stages and checks; a failed construction stage without an announced consequence follows the F22D 7 default (spent time and materials stay spent, stage recorded Failed / Pending Rework and not completed, redo allowed). Repairs keep the rework rule of item 2.
5. **Resources.** Valuable materials, specialized equipment and power are spent as listed; ordinary consumables covered by a lifestyle are not tracked.

Component lots, reservations, workshop capacity and scheduling are optional detail for a GM who wants them. Paper play needs only the recipe card, the inventory list and one D100.


---

Source: [Mechanics/Crafting-and-Construction/PROGRESSIVE-CRAFTING-PLAN.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Mechanics/Crafting-and-Construction/PROGRESSIVE-CRAFTING-PLAN.md) · blob `2c53c146f9be662e456e68306ab1b24b41b619ed`.

# Progressive Crafting, Repair and Manufacturing — mapping plan

Status: user-approved direction 2026-11-25; detailed numerical mechanics and recipe content are working proposals. Extends F21, not a new engine. F11, F17–F22, CCDD and existing resolution remain authoritative.

## Discipline map
Occupation IDs below verified against the starting inventory packages for occupation names and lead skills; these are candidate occupational routes, not competency IDs or automatic qualifications. Generalist and adjacent occupations require specific competency verification. Agriculture and husbandry remain F20 production; construction remains F22; F21 handles applicable processing and projects without duplicating ledgers.

| Discipline ID | Discipline | Candidate governing skills | Occupation references | Product scope | Potential buyer | Cumulative recipe allocation BP / SL / DZ |
|---|---|---|---|---|---|---|
| CRD-01 | Carpentry and woodworking | Construction / Crafting | O-145, O-161, O-167 | Crates, handles, shelving | Ironfield; Cindrix | 5 / 12 / 32 |
| CRD-02 | Blacksmithing | Crafting / Mechanics | O-154, O-166 | Hooks, hinges, hand tools | Ironfield | 4 / 10 / 35 |
| CRD-03 | Metalworking and fabrication | Mechanics / Crafting | O-150, O-164, O-169 | Brackets, frames, hardware | Ironfield | 4 / 12 / 30 |
| CRD-04 | Leatherworking | Crafting | O-157, O-173 | Belts, pouches, straps | Ridgeline; Sentinel | 3 / 8 / 24 |
| CRD-05 | Sewing and textiles | Crafting / Construction | O-156, O-165 | Bags, clothing, patches | Cindrix; Ridgeline; Sentinel | 4 / 12 / 30 |
| CRD-06 | Electronics | Electronics | O-109, O-117, O-120 | Cable organizers, cases, device repair | CircuitPoint | 3 / 10 / 20 |
| CRD-07 | Mechanical repair | Mechanics | O-149, O-159, O-160, O-163, O-176 | Tool servicing, replacement assemblies | Ironfield | 3 / 12 / 28 |
| CRD-08 | Automotive repair | Mechanics | O-148 | Vehicle servicing, component restoration | Ironfield | 2 / 8 / 20 |
| CRD-09 | Cooking and food production | Crafting | O-291, O-292, O-293, O-318, O-319, O-329, O-330, O-331, O-332 | Meals, baked goods, preserved foods | Harvest; Cindrix Fresh | 5 / 14 / 36 |
| CRD-10 | Brewing and fermentation | Crafting / Science | O-291, O-319, O-332 | Fermented foods and beverages | Harvest; Cindrix Fresh | 2 / 5 / 15 |
| CRD-11 | Agriculture and horticulture | Agriculture | O-201, O-205, O-212, O-218, O-219 | Seeds, seedlings, produce | Harvest | 4 / 10 / 30 |
| CRD-12 | Animal husbandry | Animal Husbandry | O-202, O-204, O-213, O-220, O-222 | Animal products, livestock care | Harvest | 2 / 6 / 22 |
| CRD-13 | Pottery and ceramics | Crafting | O-172 | Containers, dishes, tiles | Cindrix; Harvest | 2 / 5 / 18 |
| CRD-14 | Soap and candle making | Crafting | O-344 | Hygiene goods, candles | Cindrix; Harvest | 2 / 6 / 16 |
| CRD-15 | Construction and masonry | Construction | O-152, O-168 | Bricks, building components | Ironfield | 3 / 8 / 24 |
| CRD-16 | Basketry and cordage | Crafting | O-344 | Baskets, woven goods, cordage | Harvest; Ridgeline | 2 / 6 / 12 |
| CRD-17 | General handicrafts | Crafting | O-344 | Household accessories | Cindrix | 0 / 6 / 8 |

Targets: 50 contemporary, 150 Signal Lost, 400 Dead Zone cumulative recipe records; 100 and 250 additional records respectively. Era feasibility is contextual, not automatic inheritance of modern supply chains. Allocations are editorial planning estimates, not quotas for new skills.

## Era progression
- Core: small specialist-oriented chapter; ordinary tools/materials, time, competency and one uncertain completion check. Personal crafting, maintenance, repair, commissions and supplier contracts. Routine feasible work needs no roll. No detailed production chains required.
- Signal Lost: salvage, shortages, substitute materials, refurbishment, local workshops and disrupted corporate contracts; existing F18 local quotes and F20 stock constraints.
- Dead Zone: full post-collapse crafting supplement, traditional and low-power workshops, material processing, apprenticeships, production chains, settlement industries and regional merchant trade. Corporate survival remains undecided per corporate guide.

## Equipment and repair mapping
Candidate durability and repairability ratings 1–5 for applicable durable items; separate current functional condition, commercial condition and performance. Durability only affects explicit significant wear events, not routine skill bonuses. Repairability informs declared project feasibility, tools, labor and parts; no universal repair discount. Quality 1–5 and complexity 1–5 are optional proposed descriptors, not automatic bonuses. Consumables may have null ratings. Existing usable/degraded/unusable rules preserved. Numerical reliability target and modifier proposal require explicit calibration; no automatic wear checks after every use. Repair updates existing instance; salvage consumes or retires source once and credits declared recovered materials once.

## Supplier contracts
Potential buyers are proposals, not guaranteed buyers. Corporate supplier portal is future standalone marketplace feature. Contract ID, buyer, supplier, approved recipe/output, quantity, unit payment, minimum acceptance criteria, delivery location/deadline, materials responsibility, inspection, rejection/rework terms, payment timing and status. Use F18 quotes, consent and integer currency; no guaranteed demand or automatic retail-price resale. F21 project reserves materials and labor; delivery transfers accepted goods once; payment occurs once on agreed terms. Means mode uses GM adjudication instead of cash ledger. Gross margin = accepted revenue minus materials, freight, fees and other declared costs; labor opportunity cost and overhead separately recorded. SL contracts require functioning local buyer; DZ local barter or scrip, no universal USD rate.

## Recipe record and dependencies
Stable recipe ID/version, discipline, era feasibility, output EQ/SKU or material ID and quantity/unit, competency IDs and minimum levels, tools, workspace, input lots/quantities, substitutions, labor hours, minimum elapsed time, capacity, difficulty, quality criteria, failure/rework and waste, repair target if applicable. Use F21 project state machine. No real-world hazardous fabrication instructions. New materials require stable IDs; no free conversion of retail packages into ration units. F17 owns stock and condition; F18 owns quotes/payment; F20 owns resources; F22 owns facility capacity; F24 owns world availability; F36 owns tests. 

## Work sequence
1. Resolve actual competency IDs and prerequisite/qualification gates for all 17 disciplines; audit adjacent occupation routes and missing coverage before adding any competency.
2. Define material/component schema and map existing EQ records; identify missing safe household goods and workshop inputs without duplicating SKUs.
3. Calibrate durability/repairability and repair project requirements; classify all applicable equipment and reconcile product variants.
4. Author 50 Core recipes and supplier acceptance profiles; validate input/output units, costs, labor and non-guaranteed margins.
5. Add 100 SL recipes and 250 DZ recipes; check era feasibility, substitutions, salvage yields and facility constraints.
6. Validate cross-system transactions, project interruptions, repair identity, stock conservation, supplier rejection and settlement capacity; record Claude-assisted tests separately from human playtests.
7. Integrate Core, Signal Lost, Dead Zone and Equipment/Survival compendiums; publication integration remains pending.

Open decisions: exact competency mappings, durability calibration, material catalogue, actual recipes and prices, supplier acceptance thresholds, corporate survival, and publication chapter placement. No recipes or new mechanical bonuses are authorized by this mapping alone.


---

## Crafting disciplines and material lots — Proposed

- **Status** — proposed content; no new mechanics or prices

### Units

- **Oz** — mass ounce; 16 oz = 1 lb
- **Fl oz** — US fluid ounce; never convert to mass without explicit supported conversion
- **Count** — whole item; package conversion must be explicit

### Disciplines

#### CRD-01 · Carpentry and woodworking

- **ID** — CRD-01
- **Name** — Carpentry and woodworking
- **Scope** — Product woodworking distinct from structural assembly.

##### Competencies

| ID | Name |
|---|---|
| G-055 | Woodworking |
| G-041 | Carpentry |
| G-048 | Hand tool use |
| G-058 | Adhesives and fastening |
| DZ-G-091 | Manual sawmilling |

##### Equipment refs

| ID | Name |
|---|---|
| TL-0014 | Hardline Tools 25 ft tape measure |
| TL-0016 | Hardline Tools 12-inch combination square |
| TL-0017 | Hardline Tools 24-inch bar clamp |
| TL-0020 | Hardline Tools 1-inch wood chisel set |
| TL-0022 | Hardline Tools 18-inch hand saw |
| EQ-029 | Claw hammer |
| EQ-030 | Hand saw |

#### CRD-02 · Blacksmithing

- **ID** — CRD-02
- **Name** — Blacksmithing
- **Scope** — Forge and suitable supervised facility required separately; nonweapon scope.

##### Competencies

| ID | Name |
|---|---|
| G-052 | Blacksmithing fundamentals |
| G-051 | Metalworking fundamentals |
| G-060 | Workshop safety |
| DZ-G-029 | Hand tool manufacturing |

##### Equipment refs

| ID | Name |
|---|---|
| TL-0003 | Hardline Tools 16 oz ball-peen hammer |
| TL-0018 | Hardline Tools 6-inch bench vise |
| TL-0019 | Hardline Tools 12-inch flat file |

#### CRD-03 · Metalworking and fabrication

- **ID** — CRD-03
- **Name** — Metalworking and fabrication
- **Scope** — Welding only when appropriate facility and qualification established; no operational instructions.

##### Competencies

| ID | Name |
|---|---|
| G-051 | Metalworking fundamentals |
| G-054 | Sheet metal fabrication |
| G-053 | Welding fundamentals |
| G-060 | Workshop safety |

##### Equipment refs

| ID | Name |
|---|---|
| TL-0018 | Hardline Tools 6-inch bench vise |
| TL-0019 | Hardline Tools 12-inch flat file |
| TL-0023 | Hardline Tools 12-inch hacksaw frame |
| TL-0034 | Forgewell portable welding machine |
| TL-0035 | Forgewell welding helmet |
| TL-0036 | Forgewell steel welding clamp set |

#### CRD-04 · Leatherworking

- **ID** — CRD-04
- **Name** — Leatherworking
- **Scope** — Leather-specific hand tools/patterns not established by field sewing kit alone.

##### Competencies

| ID | Name |
|---|---|
| G-057 | Leatherworking |
| DZ-G-037 | Traditional tanning |
| DZ-G-016 | Working animal harness maintenance |

##### Equipment refs

| ID | Name |
|---|---|
| TL-0074 | Trailforge field sewing repair kit |
| TL-0024 | Hardline Tools 6-inch utility knife |

#### CRD-05 · Sewing and textiles

- **ID** — CRD-05
- **Name** — Sewing and textiles
- **Scope** — Core repair scope; garment manufacture needs appropriate specialty.

##### Competencies

| ID | Name |
|---|---|
| G-056 | Sewing and textile repair |
| DZ-G-034 | Hand spinning |
| DZ-G-035 | Hand weaving |
| DZ-G-038 | Clothing manufacture |

##### Equipment refs

| ID | Name |
|---|---|
| TL-0074 | Trailforge field sewing repair kit |
| TL-0024 | Hardline Tools 6-inch utility knife |

#### CRD-06 · Electronics

- **ID** — CRD-06
- **Name** — Electronics
- **Scope** — Low-risk external accessory or de-energized service only; conceptual knowledge not repair qualification.

##### Competencies

| ID | Name |
|---|---|
| G-071 | Electrical fundamentals |
| G-075 | Electrical troubleshooting fundamentals |
| G-072 | Battery systems |

##### Equipment refs

| ID | Name |
|---|---|
| TL-0079 | Voltaris Technologies 32-bit precision driver kit |
| TL-0080 | Voltaris Technologies plastic spudger set |
| TL-0083 | Voltaris Technologies digital multimeter |
| TL-0088 | Voltaris Technologies 24-inch ESD work mat |
| TL-0092 | Voltaris Technologies precision tweezer set |

#### CRD-07 · Mechanical repair

- **ID** — CRD-07
- **Name** — Mechanical repair
- **Scope** — Select actual fault/task specialty; inventory skill not repair qualification.

##### Competencies

| ID | Name |
|---|---|
| G-064 | Mechanical troubleshooting |
| G-067 | Lubrication and bearings |
| G-059 | Small appliance repair |
| G-062 | Small engine maintenance |
| G-068 | Bicycle maintenance |
| G-070 | Spare parts management |
| G-197 | Consumer product repair |

##### Equipment refs

| ID | Name |
|---|---|
| EQ-053 | Toolbox (full set) |
| TL-0011 | Hardline Tools 14-piece combination wrench set |
| TL-0012 | Hardline Tools 40-piece socket and ratchet set |
| TL-0018 | Hardline Tools 6-inch bench vise |

#### CRD-08 · Automotive repair

- **ID** — CRD-08
- **Name** — Automotive repair
- **Scope** — Routine servicing and non-safety-critical tasks; vehicle-specific parts and authorized facility.

##### Competencies

| ID | Name |
|---|---|
| G-061 | Automotive maintenance |
| G-064 | Mechanical troubleshooting |
| G-067 | Lubrication and bearings |

##### Equipment refs

| ID | Name |
|---|---|
| TL-0012 | Hardline Tools 40-piece socket and ratchet set |
| TL-0013 | Hardline Tools 1/2-inch torque wrench |
| TL-0046 | Axleford OBD-II diagnostic scanner |
| TL-0048 | Axleford oil filter wrench set |

#### CRD-09 · Cooking and food production

- **ID** — CRD-09
- **Name** — Cooking and food production
- **Scope** — Food safety gate where appropriate; fictional resource results not preservation instructions.

##### Competencies

| ID | Name |
|---|---|
| G-001 | Culinary fundamentals |
| G-002 | Baking |
| G-003 | Food safety |
| G-005 | Food preservation |
| G-006 | Butchery and meat preparation |
| G-008 | Bulk meal preparation |
| DZ-G-085 | Food dehydration systems |
| DZ-G-012 | Traditional dairying |

##### Equipment refs

| ID | Name |
|---|---|
| EQ-076 | Cookset |
| EQ-126 | Food dehydrator |
| EQ-127 | Canning and preserving kit |
| TL-0065 | Hearthroot canning jar lifter and funnel kit |

#### CRD-10 · Brewing and fermentation

- **ID** — CRD-10
- **Name** — Brewing and fermentation
- **Scope** — Use food fermentation only; G-005 supports preservation, not automatic fermentation proficiency.

##### Competencies

| ID | Name |
|---|---|
| DZ-G-007 | Traditional fermentation |
| G-003 | Food safety |
| G-005 | Food preservation |

##### Equipment refs

| ID | Name |
|---|---|
| EQ-127 | Canning and preserving kit |

#### CRD-11 · Agriculture and horticulture

- **ID** — CRD-11
- **Name** — Agriculture and horticulture
- **Scope** — F20 crop production, F21 only applicable processing; seeds are inputs, not instant harvest.

##### Competencies

| ID | Name |
|---|---|
| G-011 | Vegetable gardening |
| G-012 | Field crop cultivation |
| G-013 | Soil management |
| G-014 | Plant propagation |
| G-015 | Plant pest management |
| G-016 | Orchard management |
| G-017 | Greenhouse cultivation |
| G-199 | Community gardening |
| DZ-G-001 | Seed saving and seed banking |
| DZ-G-002 | Crop rotation and intercropping |

##### Equipment refs

| ID | Name |
|---|---|
| EQ-089 | Seed packet set |
| EQ-120 | Hand tool set (garden) |
| TL-0051 | Hearthroot round-point shovel |
| TL-0053 | Hearthroot garden hoe |
| TL-0056 | Hearthroot 8-inch pruning shears |
| TL-0062 | Hearthroot soil moisture and pH tester |

#### CRD-12 · Animal husbandry

- **ID** — CRD-12
- **Name** — Animal husbandry
- **Scope** — F20 animal production; species-specific feed, actual animals, time; no universal yield.

##### Competencies

| ID | Name |
|---|---|
| G-018 | Poultry keeping |
| G-019 | Livestock care |
| G-020 | Beekeeping |
| DZ-G-009 | Livestock breeding management |
| DZ-G-010 | Pasture and forage management |
| DZ-G-012 | Traditional dairying |
| DZ-G-013 | Small-scale hatchery management |
| DZ-G-014 | Animal feed production |
| DZ-G-015 | Herd health observation |

##### Equipment refs

| ID | Name |
|---|---|
| EQ-124 | Livestock feed (bag) |
| TL-0066 | Hearthroot 12-inch livestock hoof trimmer |

#### CRD-13 · Pottery and ceramics

- **ID** — CRD-13
- **Name** — Pottery and ceramics
- **Scope** — Workbench insufficient without proper pottery tools and facility.

##### Competencies

| ID | Name |
|---|---|
| DZ-G-027 | Ceramics and pottery |
| DZ-G-093 | Clay resource assessment |
| DZ-G-028 | Brick and tile making |

##### Equipment refs

| ID | Name |
|---|---|
| TL-0037 | Forgewell 48-inch portable workbench |

#### CRD-14 · Soap and candle making

- **ID** — CRD-14
- **Name** — Soap and candle making
- **Scope** — Soap specialty DZ-G-096 also governs prepared-wax candle work (D10, 2026-12-07, proposed); G-003 is not soap/candle qualification; only safe prepared-base project proposals.

##### Competencies

| ID | Name |
|---|---|
| DZ-G-096 | Traditional soap making |
| G-060 | Workshop safety |

##### Equipment refs

| ID | Name |
|---|---|
| TL-0037 | Forgewell 48-inch portable workbench |

#### CRD-15 · Construction and masonry

- **ID** — CRD-15
- **Name** — Construction and masonry
- **Scope** — F22 construction authority; F21 component projects only.

##### Competencies

| ID | Name |
|---|---|
| G-041 | Carpentry |
| G-042 | Masonry |
| G-045 | Painting and finishing |
| G-046 | Insulation and weatherproofing |
| G-050 | Site measurement |
| DZ-G-028 | Brick and tile making |
| DZ-G-050 | Earthen construction |
| DZ-G-051 | Dry stone construction |

##### Equipment refs

| ID | Name |
|---|---|
| TL-0002 | Hardline Tools 24 oz framing hammer |
| TL-0014 | Hardline Tools 25 ft tape measure |
| TL-0015 | Hardline Tools 48-inch box level |
| TL-0016 | Hardline Tools 12-inch combination square |

#### CRD-16 · Basketry and cordage

- **ID** — CRD-16
- **Name** — Basketry and cordage
- **Scope** — Rope repair and assembly distinct from manufacture; no safety rating inferred.

##### Competencies

| ID | Name |
|---|---|
| DZ-G-031 | Basketry |
| DZ-G-030 | Traditional rope making |
| DZ-G-094 | Natural fiber cordage production |
| SL-G-003 | Ropework and knotcraft |

##### Equipment refs

| ID | Name |
|---|---|
| EQ-045 | Rope 15 m |
| TL-0075 | Trailforge camp cordage repair kit |

#### CRD-17 · General handicrafts

- **ID** — CRD-17
- **Name** — General handicrafts
- **Scope** — Task-specific competency, no blanket craft permission.

##### Competencies

| ID | Name |
|---|---|
| G-048 | Hand tool use |
| G-055 | Woodworking |
| G-057 | Leatherworking |
| G-056 | Sewing and textile repair |
| G-058 | Adhesives and fastening |
| DZ-G-039 | Paper making |

##### Equipment refs

| ID | Name |
|---|---|
| TL-0017 | Hardline Tools 24-inch bar clamp |
| TL-0024 | Hardline Tools 6-inch utility knife |
| TL-0074 | Trailforge field sewing repair kit |

### Materials

| ID | Name | Family | Unit | Status | Availability | Lot required | Availability category | Availability basis |
|---|---|---|---|---|---|---|---|---|
| MAT-001 | Untreated softwood stock | Wood | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-002 | Untreated hardwood stock | Wood | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-003 | Plywood stock | Wood | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-004 | Wood offcuts | Wood | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-005 | Wood dowel stock | Wood | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-006 | Mild steel stock | Metal | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-007 | Steel sheet stock | Metal | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-008 | Aluminum stock | Metal | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-009 | Aluminum sheet stock | Metal | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-010 | Copper stock | Metal | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-011 | Compatible sorted metal scrap | Metal | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-012 | Wood screw | Hardware | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-013 | Machine screw | Hardware | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-014 | Nut | Hardware | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-015 | Washer | Hardware | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-016 | Nail | Hardware | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-017 | Rivet | Hardware | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-018 | Hinge | Hardware | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-019 | Bracket | Hardware | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-020 | Compatible bearing | Hardware | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-021 | Compatible replacement fastener | Hardware | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-022 | Woven cotton cloth | Textile and leather | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-023 | Heavy canvas cloth | Textile and leather | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-024 | Wool fabric | Textile and leather | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-025 | Synthetic fabric | Textile and leather | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-026 | Prepared leather stock | Textile and leather | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-027 | Textile offcuts | Textile and leather | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-028 | Sewing thread | Textile and leather | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-029 | Prepared natural fiber | Textile and leather | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-030 | Yarn | Textile and leather | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-031 | Prepared basketry reed | Textile and leather | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-032 | Compatible prepared wood adhesive | Adhesives and finish | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-033 | Compatible prepared general adhesive | Adhesives and finish | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-034 | Prepared surface finish | Adhesives and finish | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-035 | Prepared paint | Adhesives and finish | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-036 | Prepared soap base | Adhesives and finish | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-037 | Prepared candle wax | Adhesives and finish | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-038 | Compatible external enclosure | Electronics and service parts | count | proposed | C/Ra | Yes | specialist_power | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-039 | Compatible replacement connector | Electronics and service parts | count | proposed | C/Ra | Yes | specialist_power | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-040 | Compatible detachable cable | Electronics and service parts | count | proposed | C/Ra | Yes | specialist_power | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-041 | Compatible service replacement module | Electronics and service parts | count | proposed | C/Ra | Yes | specialist_power | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-042 | Compatible filter element | Electronics and service parts | count | proposed | C/Ra | Yes | specialist_power | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-043 | Compatible gasket | Electronics and service parts | count | proposed | C/Ra | Yes | specialist_power | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-044 | Compatible drive belt | Electronics and service parts | count | proposed | C/Ra | Yes | specialist_power | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-045 | Compatible noncritical replacement part | Electronics and service parts | count | proposed | C/Ra | Yes | specialist_power | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-046 | Prepared clay stock | Masonry and ceramics | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-047 | Sand stock | Masonry and ceramics | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-048 | Gravel stock | Masonry and ceramics | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-049 | Prepared mortar material | Masonry and ceramics | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-050 | Stone stock | Masonry and ceramics | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-051 | Prepared ceramic glaze | Masonry and ceramics | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-052 | Grain | Food and processing | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-053 | Flour | Food and processing | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-054 | Dried beans | Food and processing | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-055 | Fresh produce | Food and processing | oz | proposed | C/Ra | Yes | cold_chain | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-056 | Prepared food ingredient | Food and processing | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-057 | Food-grade salt | Food and processing | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-058 | Food-grade sugar | Food and processing | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-059 | Cooking oil | Food and processing | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-060 | Milk | Food and processing | oz | proposed | C/Ra | Yes | cold_chain | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-061 | Egg contents | Food and processing | oz | proposed | C/Ra | Yes | cold_chain | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-062 | Prepared food fermentation starter | Food and processing | oz | proposed | C/Ra | Yes | cold_chain | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-063 | Food-grade empty container | Food and garden containers | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-064 | Compatible container lid | Food and garden containers | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-065 | Planting pot | Food and garden containers | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-066 | Seedling tray cell | Food and garden containers | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-067 | Seed packet | Food and garden containers | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-068 | Viable seed | Food and garden containers | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-069 | Seedling | Food and garden containers | count | proposed | C/Ra | Yes | cold_chain | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-070 | Growing medium | Agriculture and husbandry | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-071 | Mature compost | Agriculture and husbandry | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-072 | Mulch | Agriculture and husbandry | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-073 | Suitable animal feed | Agriculture and husbandry | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-074 | Suitable animal bedding | Agriculture and husbandry | oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-075 | Harvested forage | Agriculture and husbandry | oz | proposed | C/Ra | Yes | cold_chain | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-076 | Potable water | Water and liquid service inputs | fl_oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-077 | Nonpotable process water | Water and liquid service inputs | fl_oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-078 | Compatible service lubricant | Water and liquid service inputs | fl_oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-079 | Compatible cleaning solution | Water and liquid service inputs | fl_oz | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-080 | Compatible abrasive sheet | Miscellaneous workshop | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-081 | Compatible sanding pad | Miscellaneous workshop | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-082 | Compatible cleaning cloth | Miscellaneous workshop | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-083 | Compatible replacement tool handle | Miscellaneous workshop | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-084 | Prepared wick | Miscellaneous workshop | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |
| MAT-085 | Paper sheet | Miscellaneous workshop | count | proposed | C/C | Yes | durable_general | R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock' |


---

## From a package to an inventory entry

Use Block 4 for ordinary work. The proposed crosswalk below and the proposed Core projects do not authorize new conversions or inventory entries.

1. **Confirm feasibility.** Check the actual lot, unit, usable quantity, condition and compatibility. A listing or a supplier quote alone proves neither stock nor yield. For an unresolved package, leave that conversion pending. For example, SKU-0353 and SKU-0354 give no verified seed count. Keep the original packet on the inventory until there is a supported transaction. No skill roll supplies missing data.
2. **Check the project.** Confirm the lead’s competency, level and prerequisites, then tools, workspace, power, capacity and available time. Use routine handling where Block 4 allows it. When detailed reservations apply, keep reserved stock unavailable for other work, post actual consumption once and release only unspent quantities. Record labor separately from minimum elapsed time.
3. **Resolve once.** For uncertain work use the existing D100 result for both success and workmanship. At target 60, level 3, rolls of 6, 7, 40 and 52 give Exceptional, Superior, Standard and Basic respectively. A 61 fails. Retain spent work, apply the declared consequence and recheck inputs before any allowed rework.
4. **Check the destination before posting.** Repair updates the existing item. A stock transformation must account for its source stock. For manufacture, check the corresponding definition, unit, quantity and approval separately. CR-BP-045 lists two units, but CO-BP-045 blocks inventory use. Leave both unposted. No successful roll releases a D8 hold or establishes a sale price.

## Container and package crosswalk — Proposed

- **Status** — proposed crosswalk; no inventory or price changes
- **Source count** — 945
- **Unmapped policy** — All other listings remain existing equipment/products; no automatic material conversion. A verified quantity, unit, condition, actual lot and compatibility are required before transfer or consumption. No duplicate stock, no gross package mass as net ingredient mass.
- **Unconditional consumable conversions** — None

### Conditional container references

| Sku | Archetype | Material | Quantity | Unit | Status | Condition | Price cents | Price scope |
|---|---|---|---|---|---|---|---|---|
| SKU-0285 | EQ-072 | MAT-063 | 1 | count | conditional | verify actual food-contact suitability, clean condition and compatible intended use; reusable equipment remains the same F17 instance; no extra lot created | 1299 | existing whole container quote, not a new generic material price |
| SKU-0286 | EQ-072 | MAT-063 | 1 | count | conditional | verify actual food-contact suitability, clean condition and compatible intended use; reusable equipment remains the same F17 instance; no extra lot created | 1899 | existing whole container quote, not a new generic material price |
| SKU-0287 | EQ-072 | MAT-063 | 1 | count | conditional | verify actual food-contact suitability, clean condition and compatible intended use; reusable equipment remains the same F17 instance; no extra lot created | 2599 | existing whole container quote, not a new generic material price |
| SKU-0288 | EQ-072 | MAT-063 | 1 | count | conditional | verify actual food-contact suitability, clean condition and compatible intended use; reusable equipment remains the same F17 instance; no extra lot created | 3199 | existing whole container quote, not a new generic material price |
| SKU-0289 | EQ-073 | MAT-063 | 1 | count | conditional | verify actual food-contact suitability, clean condition and compatible intended use; reusable equipment remains the same F17 instance; no extra lot created | 1699 | existing whole container quote, not a new generic material price |
| SKU-0290 | EQ-073 | MAT-063 | 1 | count | conditional | verify actual food-contact suitability, clean condition and compatible intended use; reusable equipment remains the same F17 instance; no extra lot created | 2199 | existing whole container quote, not a new generic material price |
| SKU-0291 | EQ-073 | MAT-063 | 1 | count | conditional | verify actual food-contact suitability, clean condition and compatible intended use; reusable equipment remains the same F17 instance; no extra lot created | 2799 | existing whole container quote, not a new generic material price |
| SKU-0292 | EQ-073 | MAT-063 | 1 | count | conditional | verify actual food-contact suitability, clean condition and compatible intended use; reusable equipment remains the same F17 instance; no extra lot created | 3299 | existing whole container quote, not a new generic material price |
| SKU-EQ-072 | EQ-072 | MAT-063 | 1 | count | conditional | verify actual food-contact suitability, clean condition and compatible intended use; reusable equipment remains the same F17 instance; no extra lot created | 2250 | existing whole container quote, not a new generic material price |
| SKU-EQ-073 | EQ-073 | MAT-063 | 1 | count | conditional | verify actual food-contact suitability, clean condition and compatible intended use; reusable equipment remains the same F17 instance; no extra lot created | 2500 | existing whole container quote, not a new generic material price |

### R-02 package accounting clarification — author-approved 2026-12-12

The following fictional inventory conventions govern the listed generic packages. Verified lot-specific net quantities supersede defaults. Only compatible, identified contents may be credited to an otherwise eligible approved recipe. No price, recipe output or new material authorization is established. Record consumption once; do not retain both a complete package and its consumed or separated contents as additional stock.

| Archetype | Reference accounting |
|---|---|
| EQ-078 | Twelve cans; default usable food 12 oz per can (144 oz per case), only for compatible ingredients. Existing ration equivalents unchanged. |
| EQ-077 | Nine bars; default usable food 3 oz per bar (27 oz per pack). Existing ration equivalents unchanged. |
| EQ-089 | Four identified packets per generic set. Viable seed count and crop-specific planting capacity remain separate requirements. |
| EQ-124 | 800 oz net usable feed per identified compatible 50 lb bag; no human ration credit. |
| EQ-129 | 640 oz net mature compost per identified 40 lb compost bag; fertilizer does not qualify as compost. |
| EQ-143 | Identified compatible contents only; no automatic component count from package mass. |
| EQ-046 | One roll and separately recorded consumable contents; no automatic count or interchangeability. |
| EQ-008 | One equipment kit; only identified eligible contents are recorded separately, without duplicate credit. |
| EQ-071 | One installed functional element; no automatic spare. Record verified compatible replacements separately. |

The legacy unresolved SKU table below retains original provenance. The fixed conventions above supersede only the corresponding generic quantity gaps. Any item-specific uncertainty, unknown contents, missing compatibility evidence, viable seed counts and recipe requirements remain unresolved until independently established. These conventions are not real-world product specifications.

#### Using the approved package decisions with the proposed projects

Match the exact product and actual contents first. Apply the generic convention only to a matching package. These checks isolate one input at a time. They do not authorize a project, grant stock or promise output. Use the full project row for the other inputs and gates. A missing required quantity leaves that reservation pending.

| Listings in the historical crosswalk | Current input check |
|---|---|
| SKU-0353, SKU-0354, SKU-0355, SKU-0356, SKU-EQ-089 | Four MAT-067 packets. CR-BP-038 assesses one packet. Three remain unopened after one is taken. No automatic MAT-068 yield. |
| SKU-0491, SKU-0492, SKU-0493, SKU-0494, SKU-EQ-124 | 800 oz compatible MAT-073 gives 25 portions of 32 oz for CR-BP-040. A portion repackages existing feed. |
| SKU-0511, SKU-0512, SKU-0513, SKU-0514, SKU-EQ-129 | 640 oz identified mature compost supplies 40 lots of 16 oz MAT-071 for CR-BP-036, each also requiring 64 oz MAT-070. Fertilizer alone supplies none. |
| SKU-0566, SKU-0567, SKU-0568, SKU-0569, SKU-EQ-143 | Count only identified MAT-045 parts, one each for CR-BP-025 or 026 with 1 fl oz MAT-078 per project. Count eligible MAT-021 separately for 028. |
| SKU-0181, SKU-0182, SKU-0183, SKU-0184, SKU-EQ-046 | Record the roll separately. CR-BP-028 requires six compatible MAT-021 fasteners. An unspecified number of ties cannot satisfy that check. |
| SKU-0309, SKU-0310, SKU-0311, SKU-0312, SKU-EQ-078 | 144 oz per compatible case covers four 32 oz MAT-056 inputs for CR-BP-033 with 16 oz left. Record opened portions. |
| SKU-0305, SKU-0306, SKU-0307, SKU-0308, SKU-EQ-077 | A compatible pack has 27 oz, leaving a 5 oz deficit for one 32 oz MAT-056 input to CR-BP-033. |
| SKU-0029, SKU-0030, SKU-0031, SKU-0032, SKU-EQ-008 | CR-BP-022 needs one compatible detachable MAT-040. Record what remains of the kit after removal. |
| SKU-0281, SKU-0282, SKU-0283, SKU-0284, SKU-EQ-071 | One installed element gives zero spares. CR-BP-027 requires a compatible vehicle cabin filter (MAT-042). A water filter listing cannot establish that match. |

For CR-BP-033 also check 32 oz each of MAT-052 and MAT-055 and 64 fl oz MAT-076. Deduct the actual inputs once from F17 and refresh F20 from the remaining contents. Ingredient mass does not confer extra rations. Do not keep a consumed package available as food.

For CR-BP-038 write the crop, lot, packets opened, verified usable seed count and source. CM-068 quotes 25 by count for a separate **proposed** package. Never multiply an EQ-089 set by 25. If an authorized rate for the same crop and area unit is documented, compare the verified count with the count needed for that area. Leave unsupported planting capacity unknown. Agricultural seed retention is already in F20A net yield and supplies no seeds-per-area rate.

### Unresolved package references

**Non-transferable hold (author decision D8, 2026-12-13).** No canonical package data was found in the authorized sources. Each package below stays a single carried item. It can be carried, stored, traded or given as that item, but it cannot be opened into counted stock, converted by mass, or posted into a recipe or planting. **Effect on play:** recipes and sowing that need a count from these packages cannot use them; a character needs a separately acquired lot whose count was recorded when it was obtained. The output CO-BP-045 is held the same way: its check may be narrated, but no output is posted and no inputs are consumed.

| Sku | Archetype | Candidate materials | Status | Reason |
|---|---|---|---|---|
| SKU-0353 | EQ-089 | MAT-067 · MAT-068 | unresolved | Assorted seed packets: packet count and viable seed count unspecified; no mass-to-seed conversion. |
| SKU-0354 | EQ-089 | MAT-067 · MAT-068 | unresolved | Assorted seed packets: packet count and viable seed count unspecified; no mass-to-seed conversion. |
| SKU-0355 | EQ-089 | MAT-067 · MAT-068 | unresolved | Assorted seed packets: packet count and viable seed count unspecified; no mass-to-seed conversion. |
| SKU-0356 | EQ-089 | MAT-067 · MAT-068 | unresolved | Assorted seed packets: packet count and viable seed count unspecified; no mass-to-seed conversion. |
| SKU-EQ-089 | EQ-089 | MAT-067 · MAT-068 | unresolved | Assorted seed packets: packet count and viable seed count unspecified; no mass-to-seed conversion. |
| SKU-0491 | EQ-124 | MAT-073 | unresolved | One bag of livestock feed; listed package weight 800 oz does not establish net edible feed quantity or species suitability. |
| SKU-0492 | EQ-124 | MAT-073 | unresolved | One bag of livestock feed; listed package weight 800 oz does not establish net edible feed quantity or species suitability. |
| SKU-0493 | EQ-124 | MAT-073 | unresolved | One bag of livestock feed; listed package weight 800 oz does not establish net edible feed quantity or species suitability. |
| SKU-0494 | EQ-124 | MAT-073 | unresolved | One bag of livestock feed; listed package weight 800 oz does not establish net edible feed quantity or species suitability. |
| SKU-EQ-124 | EQ-124 | MAT-073 | unresolved | One bag of livestock feed; listed package weight 800 oz does not establish net edible feed quantity or species suitability. |
| SKU-0511 | EQ-129 | MAT-071 | unresolved | Bag of soil amendment; fertilizer is not interchangeable with mature compost; verify composition and net contents. |
| SKU-0512 | EQ-129 | MAT-071 | unresolved | Bag of soil amendment; fertilizer is not interchangeable with mature compost; verify composition and net contents. |
| SKU-0513 | EQ-129 | MAT-071 | unresolved | Bag of soil amendment; fertilizer is not interchangeable with mature compost; verify composition and net contents. |
| SKU-0514 | EQ-129 | MAT-071 | unresolved | Bag of soil amendment; fertilizer is not interchangeable with mature compost; verify composition and net contents. |
| SKU-EQ-129 | EQ-129 | MAT-071 | unresolved | Bag of soil amendment; fertilizer is not interchangeable with mature compost; verify composition and net contents. |
| SKU-0566 | EQ-143 | MAT-045 · MAT-021 | unresolved | Assorted repair supplies: verify contents, compatibility and quantity before allocation. |
| SKU-0567 | EQ-143 | MAT-045 · MAT-021 | unresolved | Assorted repair supplies: verify contents, compatibility and quantity before allocation. |
| SKU-0568 | EQ-143 | MAT-045 · MAT-021 | unresolved | Assorted repair supplies: verify contents, compatibility and quantity before allocation. |
| SKU-0569 | EQ-143 | MAT-045 · MAT-021 | unresolved | Assorted repair supplies: verify contents, compatibility and quantity before allocation. |
| SKU-EQ-143 | EQ-143 | MAT-045 · MAT-021 | unresolved | Assorted repair supplies: verify contents, compatibility and quantity before allocation. |
| SKU-0181 | EQ-046 | MAT-021 | unresolved | Tape roll and assorted ties; ties are not interchangeable with arbitrary fasteners; count and type unspecified. |
| SKU-0182 | EQ-046 | MAT-021 | unresolved | Tape roll and assorted ties; ties are not interchangeable with arbitrary fasteners; count and type unspecified. |
| SKU-0183 | EQ-046 | MAT-021 | unresolved | Tape roll and assorted ties; ties are not interchangeable with arbitrary fasteners; count and type unspecified. |
| SKU-0184 | EQ-046 | MAT-021 | unresolved | Tape roll and assorted ties; ties are not interchangeable with arbitrary fasteners; count and type unspecified. |
| SKU-EQ-046 | EQ-046 | MAT-021 | unresolved | Tape roll and assorted ties; ties are not interchangeable with arbitrary fasteners; count and type unspecified. |
| SKU-0309 | EQ-078 | MAT-056 | unresolved | F20 Block 5 item 8 approves 2.0655 ration units per twelve-can reference case (0.172125 per can). Verify actual contents, net oz and recipe suitability for MAT-056. Sealed cans are not empty containers. |
| SKU-0310 | EQ-078 | MAT-056 | unresolved | F20 Block 5 item 8 approves 2.0655 ration units per twelve-can reference case (0.172125 per can). Verify actual contents, net oz and recipe suitability for MAT-056. Sealed cans are not empty containers. |
| SKU-0311 | EQ-078 | MAT-056 | unresolved | F20 Block 5 item 8 approves 2.0655 ration units per twelve-can reference case (0.172125 per can). Verify actual contents, net oz and recipe suitability for MAT-056. Sealed cans are not empty containers. |
| SKU-0312 | EQ-078 | MAT-056 | unresolved | F20 Block 5 item 8 approves 2.0655 ration units per twelve-can reference case (0.172125 per can). Verify actual contents, net oz and recipe suitability for MAT-056. Sealed cans are not empty containers. |
| SKU-EQ-078 | EQ-078 | MAT-056 | unresolved | F20 Block 5 item 8 approves 2.0655 ration units per twelve-can reference case (0.172125 per can). Verify actual contents, net oz and recipe suitability for MAT-056. Sealed cans are not empty containers. |
| SKU-0305 | EQ-077 | MAT-056 | unresolved | F20 Block 5 item 8 approves 1.8 ration units per nine-bar pack. MAT-056 ingredient suitability and net oz remain unresolved. |
| SKU-0306 | EQ-077 | MAT-056 | unresolved | F20 Block 5 item 8 approves 1.8 ration units per nine-bar pack. MAT-056 ingredient suitability and net oz remain unresolved. |
| SKU-0307 | EQ-077 | MAT-056 | unresolved | F20 Block 5 item 8 approves 1.8 ration units per nine-bar pack. MAT-056 ingredient suitability and net oz remain unresolved. |
| SKU-0308 | EQ-077 | MAT-056 | unresolved | F20 Block 5 item 8 approves 1.8 ration units per nine-bar pack. MAT-056 ingredient suitability and net oz remain unresolved. |
| SKU-EQ-077 | EQ-077 | MAT-056 | unresolved | F20 Block 5 item 8 approves 1.8 ration units per nine-bar pack. MAT-056 ingredient suitability and net oz remain unresolved. |
| SKU-0029 | EQ-008 | MAT-040 | unresolved | Antenna and cable kit; detachable cable type/count and suitability require verification; do not duplicate kit. |
| SKU-0030 | EQ-008 | MAT-040 | unresolved | Antenna and cable kit; detachable cable type/count and suitability require verification; do not duplicate kit. |
| SKU-0031 | EQ-008 | MAT-040 | unresolved | Antenna and cable kit; detachable cable type/count and suitability require verification; do not duplicate kit. |
| SKU-0032 | EQ-008 | MAT-040 | unresolved | Antenna and cable kit; detachable cable type/count and suitability require verification; do not duplicate kit. |
| SKU-EQ-008 | EQ-008 | MAT-040 | unresolved | Antenna and cable kit; detachable cable type/count and suitability require verification; do not duplicate kit. |
| SKU-0281 | EQ-071 | MAT-042 | unresolved | Filter device is not a replacement filter element; compatibility and removable contents require verification. |
| SKU-0282 | EQ-071 | MAT-042 | unresolved | Filter device is not a replacement filter element; compatibility and removable contents require verification. |
| SKU-0283 | EQ-071 | MAT-042 | unresolved | Filter device is not a replacement filter element; compatibility and removable contents require verification. |
| SKU-0284 | EQ-071 | MAT-042 | unresolved | Filter device is not a replacement filter element; compatibility and removable contents require verification. |
| SKU-EQ-071 | EQ-071 | MAT-042 | unresolved | Filter device is not a replacement filter element; compatibility and removable contents require verification. |


---

## Material packages and specialty tool quotes — Proposed

- **Status** — proposed quote reference; 85 material profiles, 15 retained specialty tool candidates, one retired duplicate; not active SKU additions
- **Currency** — integer USD cents, estimated fictional 2026 reference
- **Policy** — CM IDs identify proposed generic purchase profiles, not SKU or owned inventory. CT IDs are candidates pending semantic comparison and approval. Existing SKU quotes take precedence where equivalent; do not double count. Net contents separate from package/shipping mass. Some profiles overlap current equipment and food/feed retail categories and require listing-level review. No sale, stock or new recipe output guaranteed.
- **Cost policy** — F18 actual agreed quote controls. For planning, proportional consumed-material cost is package price times consumed quantity divided by net package quantity; report cents rounded only on aggregate estimate. Whole packages purchased are paid in full, unused contents remain stock; no fractional package purchase unless seller agrees. No salvage resale guarantee.

### Material packages

#### CM-001 · Untreated softwood stock — reference package

- **ID** — CM-001
- **Material id** — MAT-001
- **Name** — Untreated softwood stock — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 160
- **Unit** — oz
- **Price cents** — 1499
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-002 · Untreated hardwood stock — reference package

- **ID** — CM-002
- **Material id** — MAT-002
- **Name** — Untreated hardwood stock — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 80
- **Unit** — oz
- **Price cents** — 1799
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-003 · Plywood stock — reference package

- **ID** — CM-003
- **Material id** — MAT-003
- **Name** — Plywood stock — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 160
- **Unit** — oz
- **Price cents** — 1999
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-004 · Wood offcuts — reference package

- **ID** — CM-004
- **Material id** — MAT-004
- **Name** — Wood offcuts — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 80
- **Unit** — oz
- **Price cents** — 499
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-005 · Wood dowel stock — reference package

- **ID** — CM-005
- **Material id** — MAT-005
- **Name** — Wood dowel stock — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 16
- **Unit** — oz
- **Price cents** — 699
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-006 · Mild steel stock — reference package

- **ID** — CM-006
- **Material id** — MAT-006
- **Name** — Mild steel stock — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 80
- **Unit** — oz
- **Price cents** — 1899
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-007 · Steel sheet stock — reference package

- **ID** — CM-007
- **Material id** — MAT-007
- **Name** — Steel sheet stock — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 48
- **Unit** — oz
- **Price cents** — 1599
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-008 · Aluminum stock — reference package

- **ID** — CM-008
- **Material id** — MAT-008
- **Name** — Aluminum stock — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 32
- **Unit** — oz
- **Price cents** — 1899
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-009 · Aluminum sheet stock — reference package

- **ID** — CM-009
- **Material id** — MAT-009
- **Name** — Aluminum sheet stock — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 32
- **Unit** — oz
- **Price cents** — 1699
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-010 · Copper stock — reference package

- **ID** — CM-010
- **Material id** — MAT-010
- **Name** — Copper stock — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 16
- **Unit** — oz
- **Price cents** — 1499
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-011 · Compatible sorted metal scrap — reference package

- **ID** — CM-011
- **Material id** — MAT-011
- **Name** — Compatible sorted metal scrap — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 80
- **Unit** — oz
- **Price cents** — 699
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-012 · Wood screw — reference package

- **ID** — CM-012
- **Material id** — MAT-012
- **Name** — Wood screw — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 50
- **Unit** — count
- **Price cents** — 599
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-013 · Machine screw — reference package

- **ID** — CM-013
- **Material id** — MAT-013
- **Name** — Machine screw — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 25
- **Unit** — count
- **Price cents** — 499
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-014 · Nut — reference package

- **ID** — CM-014
- **Material id** — MAT-014
- **Name** — Nut — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 25
- **Unit** — count
- **Price cents** — 399
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-015 · Washer — reference package

- **ID** — CM-015
- **Material id** — MAT-015
- **Name** — Washer — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 50
- **Unit** — count
- **Price cents** — 399
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-016 · Nail — reference package

- **ID** — CM-016
- **Material id** — MAT-016
- **Name** — Nail — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 100
- **Unit** — count
- **Price cents** — 599
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-017 · Rivet — reference package

- **ID** — CM-017
- **Material id** — MAT-017
- **Name** — Rivet — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 25
- **Unit** — count
- **Price cents** — 599
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-018 · Hinge — reference package

- **ID** — CM-018
- **Material id** — MAT-018
- **Name** — Hinge — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 2
- **Unit** — count
- **Price cents** — 799
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-019 · Bracket — reference package

- **ID** — CM-019
- **Material id** — MAT-019
- **Name** — Bracket — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 4
- **Unit** — count
- **Price cents** — 899
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-020 · Compatible bearing — reference package

- **ID** — CM-020
- **Material id** — MAT-020
- **Name** — Compatible bearing — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 1
- **Unit** — count
- **Price cents** — 1299
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-021 · Compatible replacement fastener — reference package

- **ID** — CM-021
- **Material id** — MAT-021
- **Name** — Compatible replacement fastener — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 10
- **Unit** — count
- **Price cents** — 499
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — EQ-046 · EQ-143
- **Market disposition** — conditional overlap; use existing verified compatible lot or distinct net-content quote, never both
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-022 · Woven cotton cloth — reference package

- **ID** — CM-022
- **Material id** — MAT-022
- **Name** — Woven cotton cloth — reference package
- **Retailer** — Cindrix Market
- **Net quantity** — 16
- **Unit** — oz
- **Price cents** — 999
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-023 · Heavy canvas cloth — reference package

- **ID** — CM-023
- **Material id** — MAT-023
- **Name** — Heavy canvas cloth — reference package
- **Retailer** — Cindrix Market
- **Net quantity** — 32
- **Unit** — oz
- **Price cents** — 1799
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-024 · Wool fabric — reference package

- **ID** — CM-024
- **Material id** — MAT-024
- **Name** — Wool fabric — reference package
- **Retailer** — Cindrix Market
- **Net quantity** — 16
- **Unit** — oz
- **Price cents** — 1699
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-025 · Synthetic fabric — reference package

- **ID** — CM-025
- **Material id** — MAT-025
- **Name** — Synthetic fabric — reference package
- **Retailer** — Cindrix Market
- **Net quantity** — 16
- **Unit** — oz
- **Price cents** — 899
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-026 · Prepared leather stock — reference package

- **ID** — CM-026
- **Material id** — MAT-026
- **Name** — Prepared leather stock — reference package
- **Retailer** — Cindrix Market
- **Net quantity** — 16
- **Unit** — oz
- **Price cents** — 2499
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-027 · Textile offcuts — reference package

- **ID** — CM-027
- **Material id** — MAT-027
- **Name** — Textile offcuts — reference package
- **Retailer** — Cindrix Market
- **Net quantity** — 16
- **Unit** — oz
- **Price cents** — 499
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-028 · Sewing thread — reference package

- **ID** — CM-028
- **Material id** — MAT-028
- **Name** — Sewing thread — reference package
- **Retailer** — Cindrix Market
- **Net quantity** — 2
- **Unit** — oz
- **Price cents** — 399
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-029 · Prepared natural fiber — reference package

- **ID** — CM-029
- **Material id** — MAT-029
- **Name** — Prepared natural fiber — reference package
- **Retailer** — Cindrix Market
- **Net quantity** — 16
- **Unit** — oz
- **Price cents** — 799
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-030 · Yarn — reference package

- **ID** — CM-030
- **Material id** — MAT-030
- **Name** — Yarn — reference package
- **Retailer** — Cindrix Market
- **Net quantity** — 8
- **Unit** — oz
- **Price cents** — 699
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-031 · Prepared basketry reed — reference package

- **ID** — CM-031
- **Material id** — MAT-031
- **Name** — Prepared basketry reed — reference package
- **Retailer** — Cindrix Market
- **Net quantity** — 16
- **Unit** — oz
- **Price cents** — 899
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-032 · Compatible prepared wood adhesive — reference package

- **ID** — CM-032
- **Material id** — MAT-032
- **Name** — Compatible prepared wood adhesive — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 8
- **Unit** — oz
- **Price cents** — 599
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-033 · Compatible prepared general adhesive — reference package

- **ID** — CM-033
- **Material id** — MAT-033
- **Name** — Compatible prepared general adhesive — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 4
- **Unit** — oz
- **Price cents** — 699
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-034 · Prepared surface finish — reference package

- **ID** — CM-034
- **Material id** — MAT-034
- **Name** — Prepared surface finish — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 8
- **Unit** — oz
- **Price cents** — 899
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-035 · Prepared paint — reference package

- **ID** — CM-035
- **Material id** — MAT-035
- **Name** — Prepared paint — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 16
- **Unit** — oz
- **Price cents** — 999
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-036 · Prepared soap base — reference package

- **ID** — CM-036
- **Material id** — MAT-036
- **Name** — Prepared soap base — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 32
- **Unit** — oz
- **Price cents** — 1299
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-037 · Prepared candle wax — reference package

- **ID** — CM-037
- **Material id** — MAT-037
- **Name** — Prepared candle wax — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 32
- **Unit** — oz
- **Price cents** — 1199
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-038 · Compatible external enclosure — reference package

- **ID** — CM-038
- **Material id** — MAT-038
- **Name** — Compatible external enclosure — reference package
- **Retailer** — CircuitPoint
- **Net quantity** — 1
- **Unit** — count
- **Price cents** — 899
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/Ra
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — specialist_power
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-039 · Compatible replacement connector — reference package

- **ID** — CM-039
- **Material id** — MAT-039
- **Name** — Compatible replacement connector — reference package
- **Retailer** — CircuitPoint
- **Net quantity** — 1
- **Unit** — count
- **Price cents** — 399
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/Ra
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — specialist_power
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-040 · Compatible detachable cable — reference package

- **ID** — CM-040
- **Material id** — MAT-040
- **Name** — Compatible detachable cable — reference package
- **Retailer** — CircuitPoint
- **Net quantity** — 1
- **Unit** — count
- **Price cents** — 699
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/Ra
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — EQ-008
- **Market disposition** — conditional overlap; use existing verified compatible lot or distinct net-content quote, never both
- **Availability category** — specialist_power
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-041 · Compatible service replacement module — reference package

- **ID** — CM-041
- **Material id** — MAT-041
- **Name** — Compatible service replacement module — reference package
- **Retailer** — CircuitPoint
- **Net quantity** — 1
- **Unit** — count
- **Price cents** — 2499
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/Ra
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — specialist_power
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-042 · Compatible filter element — reference package

- **ID** — CM-042
- **Material id** — MAT-042
- **Name** — Compatible filter element — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 1
- **Unit** — count
- **Price cents** — 1299
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/Ra
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — EQ-071
- **Market disposition** — conditional overlap; use existing verified compatible lot or distinct net-content quote, never both
- **Availability category** — specialist_power
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-043 · Compatible gasket — reference package

- **ID** — CM-043
- **Material id** — MAT-043
- **Name** — Compatible gasket — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 1
- **Unit** — count
- **Price cents** — 499
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/Ra
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — specialist_power
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-044 · Compatible drive belt — reference package

- **ID** — CM-044
- **Material id** — MAT-044
- **Name** — Compatible drive belt — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 1
- **Unit** — count
- **Price cents** — 1599
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/Ra
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — specialist_power
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-045 · Compatible noncritical replacement part — reference package

- **ID** — CM-045
- **Material id** — MAT-045
- **Name** — Compatible noncritical replacement part — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 1
- **Unit** — count
- **Price cents** — 799
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/Ra
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — EQ-143
- **Market disposition** — conditional overlap; use existing verified compatible lot or distinct net-content quote, never both
- **Availability category** — specialist_power
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-046 · Prepared clay stock — reference package

- **ID** — CM-046
- **Material id** — MAT-046
- **Name** — Prepared clay stock — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 80
- **Unit** — oz
- **Price cents** — 1299
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-047 · Sand stock — reference package

- **ID** — CM-047
- **Material id** — MAT-047
- **Name** — Sand stock — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 320
- **Unit** — oz
- **Price cents** — 599
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-048 · Gravel stock — reference package

- **ID** — CM-048
- **Material id** — MAT-048
- **Name** — Gravel stock — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 320
- **Unit** — oz
- **Price cents** — 699
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-049 · Prepared mortar material — reference package

- **ID** — CM-049
- **Material id** — MAT-049
- **Name** — Prepared mortar material — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 320
- **Unit** — oz
- **Price cents** — 999
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-050 · Stone stock — reference package

- **ID** — CM-050
- **Material id** — MAT-050
- **Name** — Stone stock — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 160
- **Unit** — oz
- **Price cents** — 799
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-051 · Prepared ceramic glaze — reference package

- **ID** — CM-051
- **Material id** — MAT-051
- **Name** — Prepared ceramic glaze — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 16
- **Unit** — oz
- **Price cents** — 1299
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-052 · Grain — reference package

- **ID** — CM-052
- **Material id** — MAT-052
- **Name** — Grain — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 80
- **Unit** — oz
- **Price cents** — 899
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-053 · Flour — reference package

- **ID** — CM-053
- **Material id** — MAT-053
- **Name** — Flour — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 80
- **Unit** — oz
- **Price cents** — 499
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-054 · Dried beans — reference package

- **ID** — CM-054
- **Material id** — MAT-054
- **Name** — Dried beans — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 32
- **Unit** — oz
- **Price cents** — 399
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-055 · Fresh produce — reference package

- **ID** — CM-055
- **Material id** — MAT-055
- **Name** — Fresh produce — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 16
- **Unit** — oz
- **Price cents** — 399
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/Ra
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — cold_chain
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-056 · Prepared food ingredient — reference package

- **ID** — CM-056
- **Material id** — MAT-056
- **Name** — Prepared food ingredient — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 16
- **Unit** — oz
- **Price cents** — 599
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions Specify actual ingredient; price applies only to declared illustrative grade, not every ingredient.
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — EQ-077 · EQ-078
- **Market disposition** — conditional overlap; use existing verified compatible lot or distinct net-content quote, never both
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-057 · Food-grade salt — reference package

- **ID** — CM-057
- **Material id** — MAT-057
- **Name** — Food-grade salt — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 26
- **Unit** — oz
- **Price cents** — 199
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — EQ-141
- **Market disposition** — conditional overlap; use existing verified compatible lot or distinct net-content quote, never both
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-058 · Food-grade sugar — reference package

- **ID** — CM-058
- **Material id** — MAT-058
- **Name** — Food-grade sugar — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 64
- **Unit** — oz
- **Price cents** — 499
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-059 · Cooking oil — reference package

- **ID** — CM-059
- **Material id** — MAT-059
- **Name** — Cooking oil — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 16
- **Unit** — oz
- **Price cents** — 499
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-060 · Milk — reference package

- **ID** — CM-060
- **Material id** — MAT-060
- **Name** — Milk — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 32
- **Unit** — oz
- **Price cents** — 399
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/Ra
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — cold_chain
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-061 · Egg contents — reference package

- **ID** — CM-061
- **Material id** — MAT-061
- **Name** — Egg contents — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 16
- **Unit** — oz
- **Price cents** — 499
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/Ra
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — cold_chain
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-062 · Prepared food fermentation starter — reference package

- **ID** — CM-062
- **Material id** — MAT-062
- **Name** — Prepared food fermentation starter — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 2
- **Unit** — oz
- **Price cents** — 499
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/Ra
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — cold_chain
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-063 · Food-grade empty container — reference package

- **ID** — CM-063
- **Material id** — MAT-063
- **Name** — Food-grade empty container — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 6
- **Unit** — count
- **Price cents** — 899
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions Define container capacity and closure; reusable vessel is equipment, not consumed unless actual disposition changes.
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — EQ-072 · EQ-073
- **Market disposition** — conditional overlap; use existing verified compatible lot or distinct net-content quote, never both
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-064 · Compatible container lid — reference package

- **ID** — CM-064
- **Material id** — MAT-064
- **Name** — Compatible container lid — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 6
- **Unit** — count
- **Price cents** — 399
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-065 · Planting pot — reference package

- **ID** — CM-065
- **Material id** — MAT-065
- **Name** — Planting pot — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 6
- **Unit** — count
- **Price cents** — 599
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-066 · Seedling tray cell — reference package

- **ID** — CM-066
- **Material id** — MAT-066
- **Name** — Seedling tray cell — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 12
- **Unit** — count
- **Price cents** — 499
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-067 · Seed packet — reference package

- **ID** — CM-067
- **Material id** — MAT-067
- **Name** — Seed packet — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 1
- **Unit** — count
- **Price cents** — 299
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — EQ-089
- **Market disposition** — conditional overlap; use existing verified compatible lot or distinct net-content quote, never both
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-068 · Viable seed — reference package

- **ID** — CM-068
- **Material id** — MAT-068
- **Name** — Viable seed — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 25
- **Unit** — count
- **Price cents** — 299
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions Specify species and verified seed count; cannot assume viability from sealed packet.
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — EQ-089
- **Market disposition** — conditional overlap; use existing verified compatible lot or distinct net-content quote, never both
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-069 · Seedling — reference package

- **ID** — CM-069
- **Material id** — MAT-069
- **Name** — Seedling — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 1
- **Unit** — count
- **Price cents** — 349
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/Ra
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — cold_chain
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-070 · Growing medium — reference package

- **ID** — CM-070
- **Material id** — MAT-070
- **Name** — Growing medium — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 160
- **Unit** — oz
- **Price cents** — 799
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-071 · Mature compost — reference package

- **ID** — CM-071
- **Material id** — MAT-071
- **Name** — Mature compost — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 320
- **Unit** — oz
- **Price cents** — 699
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — EQ-129
- **Market disposition** — conditional overlap; use existing verified compatible lot or distinct net-content quote, never both
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-072 · Mulch — reference package

- **ID** — CM-072
- **Material id** — MAT-072
- **Name** — Mulch — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 160
- **Unit** — oz
- **Price cents** — 599
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-073 · Suitable animal feed — reference package

- **ID** — CM-073
- **Material id** — MAT-073
- **Name** — Suitable animal feed — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 320
- **Unit** — oz
- **Price cents** — 1199
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — EQ-124
- **Market disposition** — conditional overlap; use existing verified compatible lot or distinct net-content quote, never both
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-074 · Suitable animal bedding — reference package

- **ID** — CM-074
- **Material id** — MAT-074
- **Name** — Suitable animal bedding — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 160
- **Unit** — oz
- **Price cents** — 999
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-075 · Harvested forage — reference package

- **ID** — CM-075
- **Material id** — MAT-075
- **Name** — Harvested forage — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 160
- **Unit** — oz
- **Price cents** — 799
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/Ra
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — cold_chain
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-076 · Potable water — reference package

- **ID** — CM-076
- **Material id** — MAT-076
- **Name** — Potable water — reference package
- **Retailer** — Harvest & Homestead
- **Net quantity** — 128
- **Unit** — fl_oz
- **Price cents** — 199
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-077 · Nonpotable process water — reference package

- **ID** — CM-077
- **Material id** — MAT-077
- **Name** — Nonpotable process water — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 128
- **Unit** — fl_oz
- **Price cents** — 149
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-078 · Compatible service lubricant — reference package

- **ID** — CM-078
- **Material id** — MAT-078
- **Name** — Compatible service lubricant — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 8
- **Unit** — fl_oz
- **Price cents** — 799
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-079 · Compatible cleaning solution — reference package

- **ID** — CM-079
- **Material id** — MAT-079
- **Name** — Compatible cleaning solution — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 16
- **Unit** — fl_oz
- **Price cents** — 499
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-080 · Compatible abrasive sheet — reference package

- **ID** — CM-080
- **Material id** — MAT-080
- **Name** — Compatible abrasive sheet — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 5
- **Unit** — count
- **Price cents** — 499
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-081 · Compatible sanding pad — reference package

- **ID** — CM-081
- **Material id** — MAT-081
- **Name** — Compatible sanding pad — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 5
- **Unit** — count
- **Price cents** — 699
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-082 · Compatible cleaning cloth — reference package

- **ID** — CM-082
- **Material id** — MAT-082
- **Name** — Compatible cleaning cloth — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 5
- **Unit** — count
- **Price cents** — 499
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-083 · Compatible replacement tool handle — reference package

- **ID** — CM-083
- **Material id** — MAT-083
- **Name** — Compatible replacement tool handle — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 1
- **Unit** — count
- **Price cents** — 899
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-084 · Prepared wick — reference package

- **ID** — CM-084
- **Material id** — MAT-084
- **Name** — Prepared wick — reference package
- **Retailer** — Ironfield Supply
- **Net quantity** — 10
- **Unit** — count
- **Price cents** — 499
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

#### CM-085 · Paper sheet — reference package

- **ID** — CM-085
- **Material id** — MAT-085
- **Name** — Paper sheet — reference package
- **Retailer** — Cindrix Market
- **Net quantity** — 100
- **Unit** — count
- **Price cents** — 399
- **Price basis** — fictional 2026 USD game estimate per package; not live or researched retail price
- **Shipping mass oz** — —
- **Availability** — C/C
- **Status** — proposed
- **Qualification** — actual material grade, species, dimensions, food suitability, compatibility and condition must be established where relevant; no automatic substitutions
- **Fulfillment** — no stock grant; F18 quote and F17/F20 actual lot
- **Existing archetype overlap** — None
- **Market disposition** — generic quote reference only; not active SKU
- **Availability category** — durable_general
- **Availability basis** — R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'

### Specialist tool candidates

#### CT-001 · Leatherworking hand tool set

- **ID** — CT-001
- **Name** — Leatherworking hand tool set
- **Retailer** — Cindrix Market
- **Weight oz** — 24
- **Price cents** — 3999
- **Discipline id** — CRD-04
- **Scope** — Hand tools suited to nonhazardous leather goods; patterns and stock separate
- **Status** — proposed
- **Package** — one named tool or set; no separate component stock
- **Availability** — see the Core inventory specialty tool records
- **Price basis** — fictional estimate
- **Inventory kind** — equipment
- **Mechanics** — existing F21 tool adequacy only
- **Market disposition** — added to the Core catalogue section specialistCraftingTools as Proposed (D11, 2026-12-07)
- **Overlap review** — TL-0074 field sewing kit is a separate limited repair kit, not equivalent to these specialty tools; verify contents
- **Disposition** — added
- **Canonical ids** — CT-001

#### CT-002 · Textile shears and measuring set

- **ID** — CT-002
- **Name** — Textile shears and measuring set
- **Retailer** — Cindrix Market
- **Weight oz** — 16
- **Price cents** — 2499
- **Discipline id** — CRD-05
- **Scope** — Dedicated fabric cutting and measuring tools
- **Status** — proposed
- **Package** — one named tool or set; no separate component stock
- **Availability** — see the Core inventory specialty tool records
- **Price basis** — fictional estimate
- **Inventory kind** — equipment
- **Mechanics** — existing F21 tool adequacy only
- **Market disposition** — added to the Core catalogue section specialistCraftingTools as Proposed (D11, 2026-12-07)
- **Overlap review** — TL-0074 field sewing kit is a separate limited repair kit, not equivalent to these specialty tools; verify contents
- **Disposition** — added
- **Canonical ids** — CT-002

#### CT-003 · Household sewing machine

- **ID** — CT-003
- **Name** — Household sewing machine
- **Retailer** — Cindrix Market
- **Weight oz** — 192
- **Price cents** — 15999
- **Discipline id** — CRD-05
- **Scope** — Requires compatible power and needles; no automatic bonus
- **Status** — proposed
- **Package** — one named tool or set; no separate component stock
- **Availability** — see the Core inventory specialty tool records
- **Price basis** — fictional estimate
- **Inventory kind** — equipment
- **Mechanics** — existing F21 tool adequacy only
- **Market disposition** — added to the Core catalogue section specialistCraftingTools as Proposed (D11, 2026-12-07)
- **Overlap review** — TL-0074 field sewing kit is a separate limited repair kit, not equivalent to these specialty tools; verify contents
- **Disposition** — added
- **Canonical ids** — CT-003

#### CT-004 · Manual weaving frame

- **ID** — CT-004
- **Name** — Manual weaving frame
- **Retailer** — Cindrix Market
- **Weight oz** — 48
- **Price cents** — 3999
- **Discipline id** — CRD-05
- **Scope** — Appropriate yarn and pattern separate
- **Status** — proposed
- **Package** — one named tool or set; no separate component stock
- **Availability** — see the Core inventory specialty tool records
- **Price basis** — fictional estimate
- **Inventory kind** — equipment
- **Mechanics** — existing F21 tool adequacy only
- **Market disposition** — added to the Core catalogue section specialistCraftingTools as Proposed (D11, 2026-12-07)
- **Disposition** — added
- **Canonical ids** — CT-004

#### CT-005 · Pottery hand tool set

- **ID** — CT-005
- **Name** — Pottery hand tool set
- **Retailer** — Cindrix Market
- **Weight oz** — 12
- **Price cents** — 2499
- **Discipline id** — CRD-13
- **Scope** — Clay working tools only; kiln and suitable facility separate
- **Status** — proposed
- **Package** — one named tool or set; no separate component stock
- **Availability** — see the Core inventory specialty tool records
- **Price basis** — fictional estimate
- **Inventory kind** — equipment
- **Mechanics** — existing F21 tool adequacy only
- **Market disposition** — added to the Core catalogue section specialistCraftingTools as Proposed (D11, 2026-12-07)
- **Disposition** — added
- **Canonical ids** — CT-005

#### CT-006 · Pottery wheel

- **ID** — CT-006
- **Name** — Pottery wheel
- **Retailer** — Cindrix Market
- **Weight oz** — 640
- **Price cents** — 34999
- **Discipline id** — CRD-13
- **Scope** — Facility, power where required and supervision separate
- **Status** — proposed
- **Package** — one named tool or set; no separate component stock
- **Availability** — see the Core inventory specialty tool records
- **Price basis** — fictional estimate
- **Inventory kind** — equipment
- **Mechanics** — existing F21 tool adequacy only
- **Market disposition** — added to the Core catalogue section specialistCraftingTools as Proposed (D11, 2026-12-07)
- **Disposition** — added
- **Canonical ids** — CT-006

#### CT-007 · Basket weaving tool set

- **ID** — CT-007
- **Name** — Basket weaving tool set
- **Retailer** — Harvest & Homestead
- **Weight oz** — 16
- **Price cents** — 2999
- **Discipline id** — CRD-16
- **Scope** — Prepared reed and suitable workspace separate
- **Status** — proposed
- **Package** — one named tool or set; no separate component stock
- **Availability** — see the Core inventory specialty tool records
- **Price basis** — fictional estimate
- **Inventory kind** — equipment
- **Mechanics** — existing F21 tool adequacy only
- **Market disposition** — added to the Core catalogue section specialistCraftingTools as Proposed (D11, 2026-12-07)
- **Disposition** — added
- **Canonical ids** — CT-007

#### CT-008 · Manual grain mill

- **ID** — CT-008
- **Name** — Manual grain mill
- **Retailer** — Harvest & Homestead
- **Weight oz** — 96
- **Price cents** — 8999
- **Discipline id** — CRD-09
- **Scope** — Compatible grain and appropriate food-contact condition required
- **Status** — proposed
- **Package** — one named tool or set; no separate component stock
- **Availability** — see canonical ids
- **Price basis** — fictional estimate
- **Inventory kind** — equipment
- **Mechanics** — existing F21 tool adequacy only
- **Market disposition** — consolidated into catalogued equipment (D11, 2026-12-07): duplicate of the catalogued hand grain mill (EQ-128); same purpose, one canonical id
- **Existing refs** — EQ-128 · SKU-0507 · SKU-0508 · SKU-0509 · SKU-0510 · SKU-EQ-128
- **Disposition** — consolidated
- **Canonical ids** — EQ-128

#### CT-009 · Food preparation scale

- **ID** — CT-009
- **Name** — Food preparation scale
- **Retailer** — Harvest & Homestead
- **Weight oz** — 24
- **Price cents** — 2499
- **Discipline id** — CRD-09
- **Scope** — Mass measurement; no automatic food safety
- **Status** — proposed
- **Package** — one named tool or set; no separate component stock
- **Availability** — see canonical ids
- **Price basis** — fictional estimate
- **Inventory kind** — equipment
- **Mechanics** — existing F21 tool adequacy only
- **Market disposition** — consolidated into catalogued equipment (D11, 2026-12-07): functional equivalent: the catalogued commercial digital portion scale measures food mass for preparation; EXP-1052 (shipping scale) is an acceptable alternate
- **Disposition** — consolidated
- **Canonical ids** — EXP-1376

#### CT-010 · Food fermentation vessel set

- **ID** — CT-010
- **Name** — Food fermentation vessel set
- **Retailer** — Harvest & Homestead
- **Weight oz** — 48
- **Price cents** — 3999
- **Discipline id** — CRD-10
- **Scope** — Suitable food-grade equipment; no real-world preservation procedure
- **Status** — proposed
- **Package** — one named tool or set; no separate component stock
- **Availability** — see the Core inventory specialty tool records
- **Price basis** — fictional estimate
- **Inventory kind** — equipment
- **Mechanics** — existing F21 tool adequacy only
- **Market disposition** — added to the Core catalogue section specialistCraftingTools as Proposed (D11, 2026-12-07)
- **Overlap review** — EQ-127 preserving kit may overlap; confirm actual vessel before purchase
- **Disposition** — added
- **Canonical ids** — CT-010

#### CT-011 · Seedling propagation tray set

- **ID** — CT-011
- **Name** — Seedling propagation tray set
- **Retailer** — Harvest & Homestead
- **Weight oz** — 24
- **Price cents** — 1999
- **Discipline id** — CRD-11
- **Scope** — Reusable trays; seeds and medium separate
- **Status** — proposed
- **Package** — one named tool or set; no separate component stock
- **Availability** — see the Core inventory specialty tool records
- **Price basis** — fictional estimate
- **Inventory kind** — equipment
- **Mechanics** — existing F21 tool adequacy only
- **Market disposition** — added to the Core catalogue section specialistCraftingTools as Proposed (D11, 2026-12-07)
- **Disposition** — added
- **Canonical ids** — CT-011

#### CT-012 · Manual soil sieve

- **ID** — CT-012
- **Name** — Manual soil sieve
- **Retailer** — Harvest & Homestead
- **Weight oz** — 32
- **Price cents** — 2499
- **Discipline id** — CRD-11
- **Scope** — Material suitability remains a prerequisite
- **Status** — proposed
- **Package** — one named tool or set; no separate component stock
- **Availability** — see the Core inventory specialty tool records
- **Price basis** — fictional estimate
- **Inventory kind** — equipment
- **Mechanics** — existing F21 tool adequacy only
- **Market disposition** — added to the Core catalogue section specialistCraftingTools as Proposed (D11, 2026-12-07)
- **Disposition** — added
- **Canonical ids** — CT-012

#### CT-013 · Animal feed scoop and measuring pail

- **ID** — CT-013
- **Name** — Animal feed scoop and measuring pail
- **Retailer** — Harvest & Homestead
- **Weight oz** — 32
- **Price cents** — 2499
- **Discipline id** — CRD-12
- **Scope** — Species-appropriate feed and animal access required
- **Status** — proposed
- **Package** — one named tool or set; no separate component stock
- **Availability** — see canonical ids
- **Price basis** — fictional estimate
- **Inventory kind** — equipment
- **Mechanics** — existing F21 tool adequacy only
- **Market disposition** — consolidated into catalogued equipment (D11, 2026-12-07): set decomposed into catalogued items: manual grain scoop (TL-0064) and food-grade 5 gal bucket (EXP-1430)
- **Overlap review** — TL-0064 grain scoop may be suitable for some tasks; do not require a second scoop if compatible
- **Disposition** — consolidated
- **Canonical ids** — TL-0064 · EXP-1430

#### CT-014 · Nonstructural masonry hand tool set

- **ID** — CT-014
- **Name** — Nonstructural masonry hand tool set
- **Retailer** — Ironfield Supply
- **Weight oz** — 64
- **Price cents** — 4999
- **Discipline id** — CRD-15
- **Scope** — Suitable site and material separate
- **Status** — proposed
- **Package** — one named tool or set; no separate component stock
- **Availability** — see the Core inventory specialty tool records
- **Price basis** — fictional estimate
- **Inventory kind** — equipment
- **Mechanics** — existing F21 tool adequacy only
- **Market disposition** — added to the Core catalogue section specialistCraftingTools as Proposed (D11, 2026-12-07)
- **Disposition** — added
- **Canonical ids** — CT-014

#### CT-015 · Prepared-base craft mold set

- **ID** — CT-015
- **Name** — Prepared-base craft mold set
- **Retailer** — Cindrix Market
- **Weight oz** — 16
- **Price cents** — 1999
- **Discipline id** — CRD-14
- **Scope** — Nonhazardous craft use; soap or candle competency remains task-specific
- **Status** — proposed
- **Package** — one named tool or set; no separate component stock
- **Availability** — see the Core inventory specialty tool records
- **Price basis** — fictional estimate
- **Inventory kind** — equipment
- **Mechanics** — existing F21 tool adequacy only
- **Market disposition** — added to the Core catalogue section specialistCraftingTools as Proposed (D11, 2026-12-07)
- **Disposition** — added
- **Canonical ids** — CT-015

#### CT-016 · Workshop bench anvil

- **ID** — CT-016
- **Name** — Workshop bench anvil
- **Retailer** — Ironfield Supply
- **Weight oz** — 800
- **Price cents** — 19999
- **Discipline id** — CRD-02
- **Scope** — Suitable supervised workshop and other prerequisites separate
- **Status** — proposed
- **Package** — one named tool or set; no separate component stock
- **Availability** — see the Core inventory specialty tool records
- **Price basis** — fictional estimate
- **Inventory kind** — equipment
- **Mechanics** — existing F21 tool adequacy only
- **Market disposition** — added to the Core catalogue section specialistCraftingTools as Proposed (D11, 2026-12-07)
- **Disposition** — added
- **Canonical ids** — CT-016


---

## Core crafting projects and output definitions — Proposed

- **Status** — proposed Core recipe draft; 50 proposed (CR-BP-045 mapped to DZ-G-096 in D10/D11, no recipe blocked on structure); no new mechanics; not production or playtest certified; recipe approval (D8) pending
- **Authority** — F11 · F17 · F18 · F20 · F21 · F22 · R01-R03 · CCDD-20
- **Allocation** — 5 · 4 · 4 · 3 · 4 · 3 · 3 · 2 · 5 · 2 · 4 · 2 · 2 · 2 · 3 · 2 · 0
- **Recipe count** — 50

### Output definitions

| ID | Name | Unit | Quantity | Status | Mass oz | Rule |
|---|---|---|---|---|---|---|
| CO-BP-001 | Small storage crate | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-002 | Desktop organizer | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-003 | Low shelf | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-004 | Drawer pull | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-005 | Document tray | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-006 | Decorative hook | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-007 | Decorative ring | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-008 | Cabinet pull | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-009 | Nameplate blank | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-010 | Cabinet bracket | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-011 | Cable guide | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-012 | Parts tray | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-013 | Label plate | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-014 | Document sleeve | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-015 | Accessory pouch | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-016 | Luggage tag | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-020 | Fabric pouch | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-029 | Prepared grain meal batch | batch | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating A batch is one labeled project lot; contents and actual measured quantity must be declared before start. No fixed ration credit. |
| CO-BP-030 | Bread batch | batch | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating A batch is one labeled project lot; contents and actual measured quantity must be declared before start. No fixed ration credit. |
| CO-BP-031 | Bean and vegetable meal batch | batch | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating A batch is one labeled project lot; contents and actual measured quantity must be declared before start. No fixed ration credit. |
| CO-BP-032 | Vegetable meal batch | batch | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating A batch is one labeled project lot; contents and actual measured quantity must be declared before start. No fixed ration credit. |
| CO-BP-033 | Bulk meal batch | batch | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating A batch is one labeled project lot; contents and actual measured quantity must be declared before start. No fixed ration credit. |
| CO-BP-034 | Fermented vegetable batch | batch | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating A batch is one labeled project lot; contents and actual measured quantity must be declared before start. No fixed ration credit. |
| CO-BP-035 | Fermented dairy batch | batch | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating A batch is one labeled project lot; contents and actual measured quantity must be declared before start. No fixed ration credit. |
| CO-BP-042 | Decorative clay dish | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-043 | Ceramic planter | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-044 | Prepared-base soap batch | count | 4 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-045 | Two decorative candles | count | 2 | blocked; not available as inventory definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-046 | Spacer set | count | 4 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-047 | Masonry sample | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-048 | Decorative edging sample | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-049 | Storage basket | count | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating |
| CO-BP-050 | Decorative cord bundle | batch | 1 | proposed output definition | — | actual measured mass and quantity contents required where tracked; no automatic ration, combat, structural, sale or durability rating A batch is one labeled project lot; contents and actual measured quantity must be declared before start. No fixed ration credit. |

### Recipes

#### CR-BP-001 · Small wooden storage crate

- **ID** — CR-BP-001
- **Version** — 1
- **Name** — Small wooden storage crate
- **Discipline id** — CRD-01
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0022 · TL-0014 · TL-0017 · EQ-029 · TL-0005
- **Workspace** — Woodworking bench
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 120
- **Minimum elapsed minutes** — 120
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Stable joints, no exposed sharp fasteners
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 641
- **Estimated full package cost cents** — 2098
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-055
- **Name** — Woodworking
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — G-048 Hand tool use (I/I/II/III/IV by target level)

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-001 | 48 | oz |
| MAT-012 | 16 | count |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-001
- **Quantity** — 1
- **Unit** — count
- **Description** — Small storage crate

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 30
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-002 · Desktop organizer

- **ID** — CR-BP-002
- **Version** — 1
- **Name** — Desktop organizer
- **Discipline id** — CRD-01
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0022 · TL-0016 · TL-0017
- **Workspace** — Woodworking bench
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 90
- **Minimum elapsed minutes** — 360
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Square compartments; adhesive cured per actual product
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 350
- **Estimated full package cost cents** — 2598
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-055
- **Name** — Woodworking
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — G-048 Hand tool use (I/I/II/III/IV by target level)

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-003 | 16 | oz |
| MAT-032 | 2 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-002
- **Quantity** — 1
- **Unit** — count
- **Description** — Desktop organizer

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 30
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-003 · Freestanding low shelf

- **ID** — CR-BP-003
- **Version** — 1
- **Name** — Freestanding low shelf
- **Discipline id** — CRD-01
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0022 · TL-0014 · TL-0017 · TL-0005
- **Workspace** — Woodworking bench
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 180
- **Minimum elapsed minutes** — 180
- **Difficulty modifier** — -10
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Stable on level surface, intended light storage only
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 1187
- **Estimated full package cost cents** — 2098
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-055
- **Name** — Woodworking
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — G-048 Hand tool use (I/I/II/III/IV by target level)

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-001 | 96 | oz |
| MAT-012 | 24 | count |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-003
- **Quantity** — 1
- **Unit** — count
- **Description** — Low shelf

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 45
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-004 · Replacement non-load-rated drawer pull

- **ID** — CR-BP-004
- **Version** — 1
- **Name** — Replacement non-load-rated drawer pull
- **Discipline id** — CRD-01
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0020 · TL-0017 · TL-0005
- **Workspace** — Woodworking bench
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 45
- **Minimum elapsed minutes** — 45
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Fits declared drawer; smooth grip
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 114
- **Estimated full package cost cents** — 2398
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-055
- **Name** — Woodworking
- **Min level** — 1
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — G-048 Hand tool use (I/I/II/III/IV by target level)

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-002 | 4 | oz |
| MAT-012 | 2 | count |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-004
- **Quantity** — 1
- **Unit** — count
- **Description** — Drawer pull

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-005 · Wooden document tray

- **ID** — CR-BP-005
- **Version** — 1
- **Name** — Wooden document tray
- **Discipline id** — CRD-01
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0022 · TL-0016 · TL-0017
- **Workspace** — Woodworking bench
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 90
- **Minimum elapsed minutes** — 360
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Flat base and smooth edges
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 450
- **Estimated full package cost cents** — 2598
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-055
- **Name** — Woodworking
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — G-048 Hand tool use (I/I/II/III/IV by target level)

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-003 | 24 | oz |
| MAT-032 | 2 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-005
- **Quantity** — 1
- **Unit** — count
- **Description** — Document tray

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 30
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-006 · Decorative wall hook

- **ID** — CR-BP-006
- **Version** — 1
- **Name** — Decorative wall hook
- **Discipline id** — CRD-02
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0003 · TL-0018 · CT-016
- **Workspace** — Qualified forge; PPE
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 60
- **Minimum elapsed minutes** — 90
- **Difficulty modifier** — -10
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — No cracks or sharp edges; no load rating
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 95
- **Estimated full package cost cents** — 1899
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-052
- **Name** — Blacksmithing fundamentals
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — G-051 Metalworking fundamentals; G-060 Workshop safety (I/I/II/III/IV by target level)

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-006 | 4 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-006
- **Quantity** — 1
- **Unit** — count
- **Description** — Decorative hook

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-007 · Decorative metal ring

- **ID** — CR-BP-007
- **Version** — 1
- **Name** — Decorative metal ring
- **Discipline id** — CRD-02
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0003 · CT-016
- **Workspace** — Qualified forge; PPE
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 60
- **Minimum elapsed minutes** — 90
- **Difficulty modifier** — -10
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Closed shape; non-load-bearing use
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 71
- **Estimated full package cost cents** — 1899
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-052
- **Name** — Blacksmithing fundamentals
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — G-051 Metalworking fundamentals; G-060 Workshop safety (I/I/II/III/IV by target level)

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-006 | 3 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-007
- **Quantity** — 1
- **Unit** — count
- **Description** — Decorative ring

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-008 · Decorative forged cabinet pull

- **ID** — CR-BP-008
- **Version** — 1
- **Name** — Decorative forged cabinet pull
- **Discipline id** — CRD-02
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0003 · CT-016
- **Workspace** — Qualified forge; PPE
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 90
- **Minimum elapsed minutes** — 120
- **Difficulty modifier** — -10
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Smooth grip; fits specified furniture
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 119
- **Estimated full package cost cents** — 1899
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-052
- **Name** — Blacksmithing fundamentals
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — G-051 Metalworking fundamentals; G-060 Workshop safety (I/I/II/III/IV by target level)

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-006 | 5 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-008
- **Quantity** — 1
- **Unit** — count
- **Description** — Cabinet pull

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 30
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-009 · Decorative forged nameplate blank

- **ID** — CR-BP-009
- **Version** — 1
- **Name** — Decorative forged nameplate blank
- **Discipline id** — CRD-02
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0003 · CT-016
- **Workspace** — Qualified forge; PPE
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 90
- **Minimum elapsed minutes** — 120
- **Difficulty modifier** — -10
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Flat decorative surface; edges finished
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 142
- **Estimated full package cost cents** — 1899
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-052
- **Name** — Blacksmithing fundamentals
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — G-051 Metalworking fundamentals; G-060 Workshop safety (I/I/II/III/IV by target level)

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-006 | 6 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-009
- **Quantity** — 1
- **Unit** — count
- **Description** — Nameplate blank

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 30
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-010 · Light-duty cabinet bracket

- **ID** — CR-BP-010
- **Version** — 1
- **Name** — Light-duty cabinet bracket
- **Discipline id** — CRD-03
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0018 · TL-0019 · TL-0023
- **Workspace** — Metalworking bench; PPE
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 60
- **Minimum elapsed minutes** — 60
- **Difficulty modifier** — -10
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Fits nonstructural cabinet; edges deburred
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 200
- **Estimated full package cost cents** — 1599
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-054
- **Name** — Sheet metal fabrication
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — G-051 Metalworking fundamentals (I/I/II/III/IV by target level)

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-007 | 6 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-010
- **Quantity** — 1
- **Unit** — count
- **Description** — Cabinet bracket

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-011 · Desk cable guide

- **ID** — CR-BP-011
- **Version** — 1
- **Name** — Desk cable guide
- **Discipline id** — CRD-03
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0018 · TL-0019
- **Workspace** — Metalworking bench; PPE
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 45
- **Minimum elapsed minutes** — 45
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Smooth edges and no cable pinch
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 159
- **Estimated full package cost cents** — 1699
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-054
- **Name** — Sheet metal fabrication
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — G-051 Metalworking fundamentals (I/I/II/III/IV by target level)

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-009 | 3 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-011
- **Quantity** — 1
- **Unit** — count
- **Description** — Cable guide

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-012 · Metal parts sorting tray

- **ID** — CR-BP-012
- **Version** — 1
- **Name** — Metal parts sorting tray
- **Discipline id** — CRD-03
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0018 · TL-0019
- **Workspace** — Metalworking bench; PPE
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 90
- **Minimum elapsed minutes** — 90
- **Difficulty modifier** — -10
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Stable base; safe edges
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 400
- **Estimated full package cost cents** — 1599
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-054
- **Name** — Sheet metal fabrication
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — G-051 Metalworking fundamentals (I/I/II/III/IV by target level)

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-007 | 12 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-012
- **Quantity** — 1
- **Unit** — count
- **Description** — Parts tray

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 30
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-013 · Decorative aluminum label plate

- **ID** — CR-BP-013
- **Version** — 1
- **Name** — Decorative aluminum label plate
- **Discipline id** — CRD-03
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0018 · TL-0019
- **Workspace** — Metalworking bench; PPE
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 30
- **Minimum elapsed minutes** — 30
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Legible marked surface; safe edges
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 119
- **Estimated full package cost cents** — 1899
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-051
- **Name** — Metalworking fundamentals
- **Min level** — 1
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-008 | 2 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-013
- **Quantity** — 1
- **Unit** — count
- **Description** — Label plate

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-014 · Leather document sleeve

- **ID** — CR-BP-014
- **Version** — 1
- **Name** — Leather document sleeve
- **Discipline id** — CRD-04
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — CT-001 · TL-0014
- **Workspace** — Leatherworking bench
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 120
- **Minimum elapsed minutes** — 120
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Secure seams; fits intended documents
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 1137
- **Estimated full package cost cents** — 2898
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-057
- **Name** — Leatherworking
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-026 | 6 | oz |
| MAT-028 | 1 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-014
- **Quantity** — 1
- **Unit** — count
- **Description** — Document sleeve

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 30
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-015 · Leather accessory pouch

- **ID** — CR-BP-015
- **Version** — 1
- **Name** — Leather accessory pouch
- **Discipline id** — CRD-04
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — CT-001
- **Workspace** — Leatherworking bench
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 90
- **Minimum elapsed minutes** — 90
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Secure seams and closure; nonprotective
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 980
- **Estimated full package cost cents** — 2898
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-057
- **Name** — Leatherworking
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-026 | 5 | oz |
| MAT-028 | 1 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-015
- **Quantity** — 1
- **Unit** — count
- **Description** — Accessory pouch

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 30
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-016 · Leather luggage tag

- **ID** — CR-BP-016
- **Version** — 1
- **Name** — Leather luggage tag
- **Discipline id** — CRD-04
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — CT-001
- **Workspace** — Leatherworking bench
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 45
- **Minimum elapsed minutes** — 45
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Secure tag attachment; legible identification
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 512
- **Estimated full package cost cents** — 2898
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-057
- **Name** — Leatherworking
- **Min level** — 1
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-026 | 2 | oz |
| MAT-028 | 1 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-016
- **Quantity** — 1
- **Unit** — count
- **Description** — Luggage tag

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-017 · Patch a torn canvas bag

- **ID** — CR-BP-017
- **Version** — 1
- **Name** — Patch a torn canvas bag
- **Discipline id** — CRD-05
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0074 · CT-002
- **Workspace** — Clean sewing bench
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 45
- **Minimum elapsed minutes** — 45
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Tear closed; non-load-bearing seam; original item retained
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 368
- **Estimated full package cost cents** — 2198
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-056
- **Name** — Sewing and textile repair
- **Min level** — 1
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-023 | 3 | oz |
| MAT-028 | 1 | oz |

##### Output

- **Mode** — repair
- **Description** — Existing canvas bag
- **Identity policy** — update exact preexisting instance; no new instance

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-018 · Replace a worn clothing patch

- **ID** — CR-BP-018
- **Version** — 1
- **Name** — Replace a worn clothing patch
- **Discipline id** — CRD-05
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0074 · CT-002
- **Workspace** — Clean sewing bench
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 30
- **Minimum elapsed minutes** — 30
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Patch secure; no protective rating claimed
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 324
- **Estimated full package cost cents** — 1398
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-056
- **Name** — Sewing and textile repair
- **Min level** — 1
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-022 | 2 | oz |
| MAT-028 | 1 | oz |

##### Output

- **Mode** — repair
- **Description** — Existing ordinary garment
- **Identity policy** — update exact preexisting instance; no new instance

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-019 · Repair a blanket seam

- **ID** — CR-BP-019
- **Version** — 1
- **Name** — Repair a blanket seam
- **Discipline id** — CRD-05
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0074
- **Workspace** — Clean sewing bench
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 30
- **Minimum elapsed minutes** — 30
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Seam closed without fabric distortion
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 200
- **Estimated full package cost cents** — 399
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-056
- **Name** — Sewing and textile repair
- **Min level** — 1
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-028 | 1 | oz |

##### Output

- **Mode** — repair
- **Description** — Existing blanket
- **Identity policy** — update exact preexisting instance; no new instance

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-020 · Simple fabric storage pouch

- **ID** — CR-BP-020
- **Version** — 1
- **Name** — Simple fabric storage pouch
- **Discipline id** — CRD-05
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — CT-002 · CT-003
- **Workspace** — Sewing workspace; power if required
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 60
- **Minimum elapsed minutes** — 60
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Seams and closure hold ordinary light contents
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 512
- **Estimated full package cost cents** — 1398
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — DZ-G-038
- **Name** — Clothing manufacture
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — G-056 Sewing and textile repair (I/I/II/III/IV by target level)

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-022 | 5 | oz |
| MAT-028 | 1 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-020
- **Quantity** — 1
- **Unit** — count
- **Description** — Fabric pouch

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-021 · Replace external device enclosure

- **ID** — CR-BP-021
- **Version** — 1
- **Name** — Replace external device enclosure
- **Discipline id** — CRD-06
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0079 · TL-0088
- **Workspace** — De-energized electronics bench
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 45
- **Minimum elapsed minutes** — 45
- **Difficulty modifier** — -10
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Enclosure fits; external operation verified; no energized work
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 899
- **Estimated full package cost cents** — 899
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-075
- **Name** — Electrical troubleshooting fundamentals
- **Min level** — 2
- **Governing skill** — Electronics (INT)
- **Canonical supporting prerequisites** — G-071 Electrical fundamentals (I/I/II/III/IV by target level)

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-038 | 1 | count |

##### Output

- **Mode** — repair
- **Description** — Existing compatible low-voltage device
- **Identity policy** — update exact preexisting instance; no new instance

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-022 · Replace detachable device cable

- **ID** — CR-BP-022
- **Version** — 1
- **Name** — Replace detachable device cable
- **Discipline id** — CRD-06
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0091
- **Workspace** — Safe external accessory workspace
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 15
- **Minimum elapsed minutes** — 15
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Approved detachable cable fits; ordinary function restored
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 699
- **Estimated full package cost cents** — 699
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-071
- **Name** — Electrical fundamentals
- **Min level** — 1
- **Governing skill** — Electronics (INT)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-040 | 1 | count |

##### Output

- **Mode** — repair
- **Description** — Existing compatible device
- **Identity policy** — update exact preexisting instance; no new instance

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-023 · Replace compatible external service module

- **ID** — CR-BP-023
- **Version** — 1
- **Name** — Replace compatible external service module
- **Discipline id** — CRD-06
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0079 · TL-0088
- **Workspace** — De-energized electronics bench
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 60
- **Minimum elapsed minutes** — 60
- **Difficulty modifier** — -10
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Manufacturer-compatible external module; function checked
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 2499
- **Estimated full package cost cents** — 2499
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-075
- **Name** — Electrical troubleshooting fundamentals
- **Min level** — 2
- **Governing skill** — Electronics (INT)
- **Canonical supporting prerequisites** — G-071 Electrical fundamentals (I/I/II/III/IV by target level)

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-041 | 1 | count |

##### Output

- **Mode** — repair
- **Description** — Existing serviceable low-voltage device
- **Identity policy** — update exact preexisting instance; no new instance

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-024 · Replace noncritical tool handle

- **ID** — CR-BP-024
- **Version** — 1
- **Name** — Replace noncritical tool handle
- **Discipline id** — CRD-07
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — EQ-053 · TL-0018
- **Workspace** — Workshop bench
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 45
- **Minimum elapsed minutes** — 45
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Handle secure; non-impact, non-load-rated scope
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 899
- **Estimated full package cost cents** — 899
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-197
- **Name** — Consumer product repair
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-083 | 1 | count |

##### Output

- **Mode** — repair
- **Description** — Existing nonpowered household tool
- **Identity policy** — update exact preexisting instance; no new instance

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-025 · Service manual drawer mechanism

- **ID** — CR-BP-025
- **Version** — 1
- **Name** — Service manual drawer mechanism
- **Discipline id** — CRD-07
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — EQ-053 · TL-0011
- **Workspace** — Workshop bench
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 45
- **Minimum elapsed minutes** — 45
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Smooth ordinary movement; compatible component
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 899
- **Estimated full package cost cents** — 1598
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-197
- **Name** — Consumer product repair
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-045 | 1 | count |
| MAT-078 | 1 | fl_oz |

##### Output

- **Mode** — repair
- **Description** — Existing furniture drawer mechanism
- **Identity policy** — update exact preexisting instance; no new instance

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-026 · Restore noncritical hand-crank appliance

- **ID** — CR-BP-026
- **Version** — 1
- **Name** — Restore noncritical hand-crank appliance
- **Discipline id** — CRD-07
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — EQ-053 · TL-0012
- **Workspace** — Workshop bench
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 90
- **Minimum elapsed minutes** — 90
- **Difficulty modifier** — -10
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Ordinary function restored; no safety-critical application
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 899
- **Estimated full package cost cents** — 1598
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-064
- **Name** — Mechanical troubleshooting
- **Min level** — 2
- **Governing skill** — Mechanics (INT)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-045 | 1 | count |
| MAT-078 | 1 | fl_oz |

##### Output

- **Mode** — repair
- **Description** — Existing nonpowered appliance
- **Identity policy** — update exact preexisting instance; no new instance

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 30
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-027 · Replace vehicle cabin filter

- **ID** — CR-BP-027
- **Version** — 1
- **Name** — Replace vehicle cabin filter
- **Discipline id** — CRD-08
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — EQ-053
- **Workspace** — Safe parked vehicle; service reference
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 30
- **Minimum elapsed minutes** — 30
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Compatible filter installed; no safety-critical system altered
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 1299
- **Estimated full package cost cents** — 1299
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-061
- **Name** — Automotive maintenance
- **Min level** — 1
- **Governing skill** — Mechanics (INT)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-042 | 1 | count |

##### Output

- **Mode** — repair
- **Description** — Existing vehicle cabin filtration
- **Identity policy** — update exact preexisting instance; no new instance

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-028 · Replace noncritical vehicle interior trim fasteners

- **ID** — CR-BP-028
- **Version** — 1
- **Name** — Replace noncritical vehicle interior trim fasteners
- **Discipline id** — CRD-08
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — EQ-053
- **Workspace** — Safe parked vehicle; service reference
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 45
- **Minimum elapsed minutes** — 45
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Trim secure; no airbag, control or restraint involvement
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 299
- **Estimated full package cost cents** — 499
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-061
- **Name** — Automotive maintenance
- **Min level** — 1
- **Governing skill** — Mechanics (INT)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-021 | 6 | count |

##### Output

- **Mode** — repair
- **Description** — Existing cosmetic trim
- **Identity policy** — update exact preexisting instance; no new instance

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-029 · Prepared grain meal batch

- **ID** — CR-BP-029
- **Version** — 1
- **Name** — Prepared grain meal batch
- **Discipline id** — CRD-09
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Tools** — EQ-076 · EXP-1376
- **Workspace** — Suitable kitchen; potable water; energy
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 45
- **Minimum elapsed minutes** — 60
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Declared portions; GM verifies fictional food suitability
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 230
- **Estimated full package cost cents** — 1098
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-001
- **Name** — Culinary fundamentals
- **Min level** — 1
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — none proposed

##### Additional gates

| ID | Min level | Reason |
|---|---|---|
| G-003 | 1 | Food safety gate |

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-052 | 16 | oz |
| MAT-076 | 32 | fl_oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-029
- **Quantity** — 1
- **Unit** — batch
- **Description** — Prepared grain meal batch

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-030 · Bread batch

- **ID** — CR-BP-030
- **Version** — 1
- **Name** — Bread batch
- **Discipline id** — CRD-09
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Tools** — EXP-1376 · EQ-076
- **Workspace** — Suitable baking kitchen; energy
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 60
- **Minimum elapsed minutes** — 180
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Declared edible batch; no automatic ration conversion Appropriate bread starter must be identified; generic fermentation starter not automatically suitable.
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 376
- **Estimated full package cost cents** — 1396
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-002
- **Name** — Baking
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — G-001 Culinary fundamentals (I/I/II/III/IV by target level)

##### Additional gates

| ID | Min level | Reason |
|---|---|---|
| G-003 | 1 | Food safety gate |

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-053 | 16 | oz |
| MAT-057 | 1 | oz |
| MAT-062 | 1 | oz |
| MAT-076 | 12 | fl_oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-030
- **Quantity** — 1
- **Unit** — batch
- **Description** — Bread batch

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-031 · Bean and vegetable meal batch

- **ID** — CR-BP-031
- **Version** — 1
- **Name** — Bean and vegetable meal batch
- **Discipline id** — CRD-09
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Tools** — EQ-076 · EXP-1376
- **Workspace** — Suitable kitchen; energy
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 60
- **Minimum elapsed minutes** — 120
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Declared edible batch; suitable food handling
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 673
- **Estimated full package cost cents** — 997
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-001
- **Name** — Culinary fundamentals
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — none proposed

##### Additional gates

| ID | Min level | Reason |
|---|---|---|
| G-003 | 1 | Food safety gate |

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-054 | 16 | oz |
| MAT-055 | 16 | oz |
| MAT-076 | 48 | fl_oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-031
- **Quantity** — 1
- **Unit** — batch
- **Description** — Bean and vegetable meal batch

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-032 · Fresh vegetable meal batch

- **ID** — CR-BP-032
- **Version** — 1
- **Name** — Fresh vegetable meal batch
- **Discipline id** — CRD-09
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Tools** — EQ-076 · EXP-1376
- **Workspace** — Suitable kitchen; energy
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 30
- **Minimum elapsed minutes** — 30
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Declared edible batch; no shelf-life guarantee
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 661
- **Estimated full package cost cents** — 1297
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-001
- **Name** — Culinary fundamentals
- **Min level** — 1
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — none proposed

##### Additional gates

| ID | Min level | Reason |
|---|---|---|
| G-003 | 1 | Food safety gate |

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-055 | 24 | oz |
| MAT-059 | 2 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-032
- **Quantity** — 1
- **Unit** — batch
- **Description** — Vegetable meal batch

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-033 · Bulk prepared meal batch

- **ID** — CR-BP-033
- **Version** — 1
- **Name** — Bulk prepared meal batch
- **Discipline id** — CRD-09
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Tools** — EQ-076 · EXP-1376
- **Workspace** — Suitable bulk kitchen; adequate capacity and energy
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 120
- **Minimum elapsed minutes** — 120
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Declared edible portions; suitable storage and handling
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 2455
- **Estimated full package cost cents** — 3094
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-008
- **Name** — Bulk meal preparation
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — G-001 Culinary fundamentals; G-003 Food safety (I/I/II/III/IV by target level)

##### Additional gates

| ID | Min level | Reason |
|---|---|---|
| G-003 | 1 | Food safety gate |

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-052 | 32 | oz |
| MAT-055 | 32 | oz |
| MAT-056 | 32 | oz |
| MAT-076 | 64 | fl_oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-033
- **Quantity** — 1
- **Unit** — batch
- **Description** — Bulk meal batch

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 30
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-034 · Fermented vegetable batch

- **ID** — CR-BP-034
- **Version** — 1
- **Name** — Fermented vegetable batch
- **Discipline id** — CRD-10
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Tools** — CT-010 · EXP-1376
- **Workspace** — Suitable food-production workspace; validated process
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 45
- **Minimum elapsed minutes** — 10080
- **Difficulty modifier** — -10
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Fictional process acceptance; qualified food safety; no real preservation directions
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 419
- **Estimated full package cost cents** — 797
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — DZ-G-007
- **Name** — Traditional fermentation
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — G-005 Food preservation (I/I/II/III/IV by target level)

##### Additional gates

| ID | Min level | Reason |
|---|---|---|
| G-003 | 1 | Food safety gate |

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-055 | 16 | oz |
| MAT-057 | 1 | oz |
| MAT-076 | 8 | fl_oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-034
- **Quantity** — 1
- **Unit** — batch
- **Description** — Fermented vegetable batch

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-035 · Fermented dairy batch

- **ID** — CR-BP-035
- **Version** — 1
- **Name** — Fermented dairy batch
- **Discipline id** — CRD-10
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Tools** — CT-010 · EXP-1376
- **Workspace** — Suitable dairy workspace; validated process and storage
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 45
- **Minimum elapsed minutes** — 1440
- **Difficulty modifier** — -10
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Fictional food safety acceptance; no real preservation directions
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 649
- **Estimated full package cost cents** — 898
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — DZ-G-007
- **Name** — Traditional fermentation
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — G-005 Food preservation (I/I/II/III/IV by target level)

##### Additional gates

| ID | Min level | Reason |
|---|---|---|
| G-003 | 1 | Food safety gate |

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-060 | 32 | oz |
| MAT-062 | 1 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-035
- **Quantity** — 1
- **Unit** — batch
- **Description** — Fermented dairy batch

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-036 · Prepare container growing medium

- **ID** — CR-BP-036
- **Version** — 1
- **Name** — Prepare container growing medium
- **Discipline id** — CRD-11
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — EQ-120 · CT-012
- **Workspace** — Garden workspace
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 30
- **Minimum elapsed minutes** — 30
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Compatible medium for selected plants
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 355
- **Estimated full package cost cents** — 1498
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Input value is referenced stock value; actual transaction determines expense.

##### Lead competency

- **ID** — G-011
- **Name** — Vegetable gardening
- **Min level** — 1
- **Governing skill** — Agriculture (INT)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-070 | 64 | oz |
| MAT-071 | 16 | oz |

##### Output

- **Mode** — existing_stock_transform
- **Quantity** — 80
- **Unit** — oz
- **Description** — One prepared medium lot, up to 80 oz of usable combined stock; actual usable mass and waste recorded
- **Quantity policy** — maximum before actual loss, not guaranteed
- **Identity policy** — transform two actual input lots once into a linked output lot; no duplicate source stock

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-037 · Prepare seedling containers

- **ID** — CR-BP-037
- **Version** — 1
- **Name** — Prepare seedling containers
- **Discipline id** — CRD-11
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — EQ-120
- **Workspace** — Garden workspace
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 30
- **Minimum elapsed minutes** — 30
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Usable containers; no crop yield granted
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 559
- **Estimated full package cost cents** — 1398
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-014
- **Name** — Plant propagation
- **Min level** — 2
- **Governing skill** — Agriculture (INT)
- **Canonical supporting prerequisites** — G-011 Vegetable gardening (I/I/II/III/IV by target level)

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-065 | 4 | count |
| MAT-070 | 32 | oz |

##### Output

- **Mode** — existing_stock_transform
- **Quantity** — 4
- **Unit** — count
- **Description** — Four prepared planting pots
- **Identity policy** — retain four existing pot instances and allocate actual medium to each; no new pot instances

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-038 · Sort seed lot for planting

- **ID** — CR-BP-038
- **Version** — 1
- **Name** — Sort seed lot for planting
- **Discipline id** — CRD-11
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — EQ-120
- **Workspace** — Clean dry seed workspace
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 30
- **Minimum elapsed minutes** — 30
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Actual verified seed quantity only; no assumed viability
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 299
- **Estimated full package cost cents** — 299
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — F17/F20 source identity/quantity retained; no production or yield counted.
- **Cost status note** — Input value is referenced stock value, not necessarily a consumed expense; charge only actual consumption or purchase.

##### Lead competency

- **ID** — DZ-G-001
- **Name** — Seed saving and seed banking
- **Min level** — 2
- **Governing skill** — Agriculture (INT)
- **Canonical supporting prerequisites** — G-014 Plant propagation (I/I/II/III/IV by target level)

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-067 | 1 | count |

##### Output

- **Mode** — existing_stock_transform
- **Description** — Assessed seed lot
- **Identity policy** — Assess actual packet and document verified seed counts. Do not consume packet stock and also retain it as unopened; no automatic seed yield.

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-039 · Pot up existing seedlings

- **ID** — CR-BP-039
- **Version** — 1
- **Name** — Pot up existing seedlings
- **Discipline id** — CRD-11
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — EQ-120
- **Workspace** — Garden workspace
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 45
- **Minimum elapsed minutes** — 45
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Existing plants transferred; no extra seedlings or harvest
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 1955
- **Estimated full package cost cents** — 2794
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — F17/F20 source identity/quantity retained; no production or yield counted.
- **Cost status note** — Input value is referenced stock value, not necessarily a consumed expense; charge only actual consumption or purchase.

##### Lead competency

- **ID** — G-014
- **Name** — Plant propagation
- **Min level** — 2
- **Governing skill** — Agriculture (INT)
- **Canonical supporting prerequisites** — G-011 Vegetable gardening (I/I/II/III/IV by target level)

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-069 | 4 | count |
| MAT-065 | 4 | count |
| MAT-070 | 32 | oz |

##### Output

- **Mode** — existing_stock_transform
- **Description** — Four potted existing seedlings
- **Identity policy** — Retain four existing plants and four pot identities; transfer actual medium into their associated stock; no new plants.

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-040 · Prepare livestock feed portion lot

- **ID** — CR-BP-040
- **Version** — 1
- **Name** — Prepare livestock feed portion lot
- **Discipline id** — CRD-12
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0064 · EXP-1430
- **Workspace** — Clean feed workspace
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 15
- **Minimum elapsed minutes** — 15
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Species suitability verified; no new feed created
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 120
- **Estimated full package cost cents** — 1199
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — F17/F20 source identity/quantity retained; no production or yield counted.
- **Cost status note** — Input value is referenced stock value, not necessarily a consumed expense; charge only actual consumption or purchase.

##### Lead competency

- **ID** — G-019
- **Name** — Livestock care
- **Min level** — 1
- **Governing skill** — Animal Husbandry (INT)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-073 | 32 | oz |

##### Output

- **Mode** — existing_stock_transform
- **Description** — Measured feed lot
- **Identity policy** — Split or relabel exactly 32 oz from actual input stock; do not create additional feed or bedding.

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-041 · Prepare poultry bedding lot

- **ID** — CR-BP-041
- **Version** — 1
- **Name** — Prepare poultry bedding lot
- **Discipline id** — CRD-12
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0064 · EXP-1430
- **Workspace** — Clean husbandry workspace
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 20
- **Minimum elapsed minutes** — 20
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Appropriate bedding; no automatic animal production
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 200
- **Estimated full package cost cents** — 999
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — F17/F20 source identity/quantity retained; no production or yield counted.
- **Cost status note** — Input value is referenced stock value, not necessarily a consumed expense; charge only actual consumption or purchase.

##### Lead competency

- **ID** — G-018
- **Name** — Poultry keeping
- **Min level** — 1
- **Governing skill** — Animal Husbandry (INT)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-074 | 32 | oz |

##### Output

- **Mode** — existing_stock_transform
- **Description** — Measured bedding lot
- **Identity policy** — Split or relabel exactly 32 oz from actual input stock; do not create additional feed or bedding.

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-042 · Decorative clay dish

- **ID** — CR-BP-042
- **Version** — 1
- **Name** — Decorative clay dish
- **Discipline id** — CRD-13
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — CT-005
- **Workspace** — Qualified ceramics workspace; kiln and PPE
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 90
- **Minimum elapsed minutes** — 2880
- **Difficulty modifier** — -10
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Stable shape; decorative only, no food-contact claim
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 195
- **Estimated full package cost cents** — 1299
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — DZ-G-027
- **Name** — Ceramics and pottery
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-046 | 12 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-042
- **Quantity** — 1
- **Unit** — count
- **Description** — Decorative clay dish

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 30
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-043 · Small ceramic planter

- **ID** — CR-BP-043
- **Version** — 1
- **Name** — Small ceramic planter
- **Discipline id** — CRD-13
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — CT-005
- **Workspace** — Qualified ceramics workspace; kiln and PPE
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 120
- **Minimum elapsed minutes** — 4320
- **Difficulty modifier** — -10
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Stable vessel; intended planting use
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 390
- **Estimated full package cost cents** — 1299
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — DZ-G-027
- **Name** — Ceramics and pottery
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-046 | 24 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-043
- **Quantity** — 1
- **Unit** — count
- **Description** — Ceramic planter

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 30
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-044 · Prepared-base soap bar batch

- **ID** — CR-BP-044
- **Version** — 1
- **Name** — Prepared-base soap bar batch
- **Discipline id** — CRD-14
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — CT-015
- **Workspace** — Suitable supervised craft workspace; prepared base only
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 45
- **Minimum elapsed minutes** — 240
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Fictional usable hygiene product; no chemical process directions
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 650
- **Estimated full package cost cents** — 1299
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — DZ-G-096
- **Name** — Traditional soap making
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-036 | 16 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-044
- **Quantity** — 4
- **Unit** — count
- **Description** — Prepared-base soap batch

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-045 · Prepared-wax candle batch

- **ID** — CR-BP-045
- **Version** — 1
- **Name** — Prepared-wax candle batch
- **Discipline id** — CRD-14
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — CT-015
- **Workspace** — Suitable supervised craft workspace; prepared wax only
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 45
- **Minimum elapsed minutes** — 240
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Fictional usable decorative candles from prepared wax; no chemical process directions
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 400
- **Estimated full package cost cents** — 1698
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — Candle making is retained. Governing competency DZ-G-096 (CRD-14 pairs soap and candle making; prepared-wax work shares the mold, melt and set procedure of the prepared-base soap recipe CR-BP-044). No new competency; workshop safety G-060 remains a safety prerequisite, not the qualification. Proposed. No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — DZ-G-096
- **Name** — Traditional soap making
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-037 | 8 | oz |
| MAT-084 | 2 | count |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-045
- **Quantity** — 2
- **Unit** — count
- **Description** — Two decorative candles

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-046 · Nonstructural wooden spacer set

- **ID** — CR-BP-046
- **Version** — 1
- **Name** — Nonstructural wooden spacer set
- **Discipline id** — CRD-15
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0014 · TL-0022 · TL-0016
- **Workspace** — Construction bench; no installed facility
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 45
- **Minimum elapsed minutes** — 45
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Specified dimensions; no structural rating
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 150
- **Estimated full package cost cents** — 1499
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-041
- **Name** — Carpentry
- **Min level** — 1
- **Governing skill** — Construction (INT)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-001 | 16 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-046
- **Quantity** — 4
- **Unit** — count
- **Description** — Spacer set

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-047 · Decorative masonry sample

- **ID** — CR-BP-047
- **Version** — 1
- **Name** — Decorative masonry sample
- **Discipline id** — CRD-15
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — CT-014 · TL-0015
- **Workspace** — Suitable masonry workspace; PPE
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 45
- **Minimum elapsed minutes** — 1440
- **Difficulty modifier** — -10
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Stable decorative specimen; no structural use
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 109
- **Estimated full package cost cents** — 1148
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-042
- **Name** — Masonry
- **Min level** — 2
- **Governing skill** — Construction (INT)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-049 | 32 | oz |
| MAT-077 | 8 | fl_oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-047
- **Quantity** — 1
- **Unit** — count
- **Description** — Masonry sample

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-048 · Nonstructural stone edging sample

- **ID** — CR-BP-048
- **Version** — 1
- **Name** — Nonstructural stone edging sample
- **Discipline id** — CRD-15
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — CT-014 · TL-0015
- **Workspace** — Suitable masonry workspace; PPE
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 60
- **Minimum elapsed minutes** — 1440
- **Difficulty modifier** — -10
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Matches declared dimensions; no facility activation
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 294
- **Estimated full package cost cents** — 1947
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — G-042
- **Name** — Masonry
- **Min level** — 2
- **Governing skill** — Construction (INT)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-050 | 48 | oz |
| MAT-049 | 16 | oz |
| MAT-077 | 4 | fl_oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-048
- **Quantity** — 1
- **Unit** — count
- **Description** — Decorative edging sample

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-049 · Small woven storage basket

- **ID** — CR-BP-049
- **Version** — 1
- **Name** — Small woven storage basket
- **Discipline id** — CRD-16
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — CT-007
- **Workspace** — Basketry workspace
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 120
- **Minimum elapsed minutes** — 120
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Stable weave; ordinary light storage
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 450
- **Estimated full package cost cents** — 899
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — DZ-G-031
- **Name** — Basketry
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-031 | 8 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-049
- **Quantity** — 1
- **Unit** — count
- **Description** — Storage basket

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 30
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.

#### CR-BP-050 · Decorative cord bundle

- **ID** — CR-BP-050
- **Version** — 1
- **Name** — Decorative cord bundle
- **Discipline id** — CRD-16
- **Status** — proposed
- **Publication** — Core
- **Era feasibility** — Core where actual materials, competency access, workspace and resources exist; later eras contextual
- **Additional gates** — None
- **Tools** — TL-0075
- **Workspace** — Cordage workspace
- **Consumption stage** — Reserve all inputs before start; record irreversible material use at actual work stages as declared by GM before start. On success consume only still-unspent required inputs; on failure or cancellation retain/release only unspent reservations. Spent stock remains spent. No universal recovery rate.
- **Labor minutes** — 60
- **Minimum elapsed minutes** — 60
- **Difficulty modifier** — 0
- **Resolution** — F21 canonical; routine only when GM establishes qualified feasible routine; otherwise one D100; no separate quality roll
- **Quality acceptance** — Consistent finished stock; no load or life-safety rating
- **Quality policy** — F21 tier cap; Basic only if usable within declared acceptance; no automatic value or stats bonus
- **Substitutions** — GM validates actual compatible grade, dimensions, use and revised cost before start; no automatic equivalence
- **Estimated consumed cost cents** — 400
- **Estimated full package cost cents** — 799
- **Price status** — planning estimates only; actual F18 quotes govern
- **Supplier** — potential only; acceptance specification and actual buyer required; no automatic sale
- **Notes** — No real-world fabrication instructions; numerical content proposed.
- **Cost status note** — Estimate excludes labor, utilities, freight, tax, overhead and facility cost.

##### Lead competency

- **ID** — DZ-G-094
- **Name** — Natural fiber cordage production
- **Min level** — 2
- **Governing skill** — Crafting (DEX)
- **Canonical supporting prerequisites** — none proposed

##### Capacity

- **Max workers** — 1
- **Stations** — 1

##### Inputs

| Material id | Quantity | Unit |
|---|---|---|
| MAT-029 | 8 | oz |

##### Output

- **Mode** — manufacture
- **Definition id** — CO-BP-050
- **Quantity** — 1
- **Unit** — batch
- **Description** — Decorative cord bundle

##### Failure

- **Ordinary** — pause incomplete; no completed output; retain unconsumed reservations; actual spent labor retained
- **Critical** — pause incomplete; inspection required; no automatic destruction or injury
- **Rework minutes** — 15
- **Additional materials** — None
- **Waste** — no automatic material loss in this proposed recipe; any scenario-specific loss must be declared before resolution and debited once
- **Rework policy** — Before retry, complete declared extra labor and revalidate material availability; use existing F21 adjudication, no free reroll or automatic material refund.
