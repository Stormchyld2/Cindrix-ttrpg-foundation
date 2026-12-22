# Survival

> **Catalogue interface (CF-031).** Keys of the form DZ-LOCAL, DZ-G, DZ-P, SL-G, SL-P and CO-BP cited in this file are keys into the campaign's catalogue, not Foundation values. Their records are supplied by the campaign; the source game's records are archived in the [Blackbox reference configuration](../Archive/Blackbox%20Reference/Configuration/Catalogues/README.md) and no rule here requires them to operate. See [Catalogue Interfaces](Catalogue%20Interfaces.md).

## U17 connection — sustainable production, property and utilities

Use [Agriculture](Agriculture.md#u17--agriculture-full-owner-approved-provisions) for actual supported production, harvest, tenancy and storage and [Property and Facilities](Property%20and%20Facilities.md#u17--property-and-facilities-full-owner-approved-provisions) for actual utility states and shelter condition. The selected reference profiles retain their existing values and limitations; no automatic production or double stock debit. A household's reported shortage or a facility's missing utility is not automatically a deprivation counter: apply this file's existing mechanics to actual character supply and time. Standard has no mandatory residential utility accounting.

## U15 — Full recovered owner-approved design provisions

**Source:** Jay-supplied discussion text, 20 December 2026, lines 8513–9085; explicit owner approval at line 9117. This is the detailed approved package content, not an abbreviated approval-register entry. Original proposal wording, examples, and status qualifications are retained; proposal wording in a package approved as a whole does not promote individually provisional mechanics, illustrative examples, or future module requirements to executable rules. Existing calibrated procedures and later owner rulings remain authoritative for their scope.

The Foundation should provide a universal survival system that can be used in historical, fantasy, contemporary, post-apocalyptic and science-fiction settings.

The governing mechanics remain universal, while individual games determine their environmental conditions, available resources, species requirements and supernatural hazards.

### 1. Universal resource system

Retain the existing resource classifications and accounting procedures.

| Resource classification | Examples |
| --- | --- |
| Finite | Minerals, fuel reserves |
| Renewable | Forests, freshwater sources |
| Recoverable | Salvaged materials, reusable equipment |
| Manufacturable | Medicine, tools, processed food |
| Environmental | Sunlight, wind, ambient energy |
| Supernatural (new) | Magical energy, supernatural resources |

Resource availability, replenishment, extraction and consumption must follow established world conditions. Renewable resources are not automatically unlimited.

Supernatural resources would require their own approved production and replenishment mechanics.

### 2. Food and water

Retain the existing abstract ration system as the standard human reference configuration.

| Resource | Daily reference requirement |
| --- | --- |
| Food | 1 ration unit |
| Water | 1 ration unit |

These are fictional gameplay units, not real-world physiological requirements.

The existing food conversion of 2,000 kcal per ration and water planning convention of one US quart per ration remain preserved.

Individual species may have different requirements.

For Avendria, this could accommodate species that require less food, consume different substances or possess supernatural means of sustenance. These exceptions must be defined in their species profiles.

### 3. Supply management

Retain the existing days-of-supply procedure.

Party supply planner

Party members

4

Food ration units

28

Water ration units

20

Food supply

7.0 days

Water supply

5.0 days

Baseline supply estimate: 5.0 days before the first resource is exhausted. Assumes ordinary human reference requirements and no resupply.

Days of supply remain a derived value from the authoritative inventory. There is no second resource inventory.

### 4. Hunger, thirst and deprivation

Preserve the existing deprivation thresholds.

| Resource | First threshold | Second threshold | Third threshold |
| --- | --- | --- | --- |
| Water | 2 days | 3 days | 5 days |
| Food | 4 days | 7 days | 21 days |

Retain the existing rules:

Five stamina lost per unmet resource category per day.

Standard counts half a ration or more as supplied.

Four consecutive fully supplied days remove one counted deprivation day.

Advanced and Simulation retain fractional accounting.

Recovery may be restricted by continuing deprivation.

No automatic HP loss or universal mortality countdown.

Actual injury and deterioration remain governed by U09.

These thresholds are fictional reference mechanics and remain subject to existing playtest requirements.

### 5. Environmental hazards

Establish an expandable environmental hazard library.

| Hazard category | Potential hazards |
| --- | --- |
| Temperature | Extreme heat, cold, freezing |
| Atmospheric | Smoke, toxic air, insufficient oxygen |
| Weather | Storms, blizzards, severe winds |
| Geological | Earthquakes, unstable terrain, volcanic activity |
| Aquatic | Flooding, submersion, currents |
| Biological | Disease, parasites, contamination |
| Chemical | Toxic substances, corrosive environments |
| Radiation | Hazardous fictional radiation exposure |
| Supernatural | Cursed terrain, magical storms, spiritual contamination |
| Extraterrestrial | Vacuum, unusual gravity, alien environments |

Existing calibrated hazards retain their mechanics. Additional categories require approved profiles.

### 6. Standardized hazard records

Every environmental hazard should support the following fields where applicable.

| Field | Purpose |
| --- | --- |
| Hazard ID | Stable reference |
| Classification | Environmental or supernatural category |
| Intensity | Severity of exposure |
| Exposure trigger | When the hazard applies |
| Susceptibility | Affected species or entities |
| Exposure interval | Frequency of assessment |
| Resistance | Governing attribute or skill |
| Difficulty | Applicable check modifier |
| Consequences | Harm, stress, fatigue or conditions |
| Protection | Applicable equipment or abilities |
| Mitigation | Methods of reducing exposure |
| Recovery | Conditions for removing effects |
| Escalation | Defined worsening conditions |

This allows future games to introduce new hazards without creating an entirely separate resolution system.

### 7. Shelter and protection

Retain contextual shelter and environmental protection mechanics.

Shelter may provide protection from weather, temperature, contamination, hostile creatures and supernatural conditions.

Its effectiveness depends on its construction, condition, location, capacity and applicable protective properties.

| Blackbox Protocol | Avendria's Legacy | Science fiction |
| --- | --- | --- |
| Emergency tent | Wilderness campsite | Portable habitat |
| Insulated building | Stone cottage | Climate-controlled shelter |
| Reinforced bunker | Fortified keep | Protected research station |
| Filtered shelter | Enchanted sanctuary | Sealed environmental chamber |

Shelter does not automatically restore health or remove every environmental condition.

### 8. Resource acquisition

Retain the existing skill-based acquisition framework.

| Activity | Governing mechanics |
| --- | --- |
| Hunting | Survival and applicable weapon skills |
| Fishing | Survival and applicable competencies |
| Foraging | Survival and botanical knowledge |
| Scavenging | Search and Scavenging |
| Water acquisition | Survival and environmental knowledge |
| Agriculture | Agriculture |
| Animal production | Animal Husbandry |
| Resource extraction | Relevant technical competencies |
| Magical acquisition | Future supernatural modules |

Resources must actually exist within the environment. Successful checks cannot create nonexistent resources.

Magical creation of resources requires explicitly defined costs, limitations and consequences.

### 9. Sanitation and contamination

Retain the existing distinctions between usable, degraded and contaminated resources.

Sanitation failures and contamination may introduce disease exposure, environmental conditions or restrictions on resource usability.

Treatment, purification and preservation require appropriate skills, equipment, time and resources.

Magical purification and advanced technological treatment may be introduced through specialized modules without duplicating the existing disease system.

### 10. Sustainable production

Retain the resource-flow accounting model.

**Resource flow:** `S_closing = S_opening + R + P − C − L − T`.

Where:

R

R = received resources.

P

P = completed production.

C

C = consumption.

L

L = losses.

T

T = outgoing transfers.

Production remains dependent on actual inputs, labor, time, facilities and environmental conditions.

Detailed agriculture, livestock and construction mechanics will be addressed in U17.

### 11. Species-specific survival

The Foundation should accommodate different physiological requirements without replacing the universal survival system.

| Species property | Configurable requirement |
| --- | --- |
| Nutrition | Food type and quantity |
| Hydration | Water or alternative requirements |
| Respiration | Breathable environments |
| Temperature | Environmental tolerance |
| Rest | Sleep and recovery requirements |
| Disease | Susceptibility and resistance |
| Habitat | Environmental compatibility |
| Supernatural sustenance | Explicit magical requirements |

These provisions will be particularly important when developing Avendria's species.

No specific species bonuses, immunities or requirements are established by this package.

### 12. Survival complexity configurations

| Configuration | Survival management |
| --- | --- |
| Quick Start | Essential hazards and supplies |
| Casual | Abstract supplies and significant shortages |
| Standard | Days of supply and deprivation |
| Advanced | Quantities, condition, expiry and exposure |
| Simulation | Detailed production, consumption and replenishment |
| Custom | Selected compatible procedures |

Ordinary food, water and shelter may be covered by lifestyle expenses when access is reliable.

The individual game or campaign determines when detailed survival tracking becomes necessary. The existing Blackbox era-specific requirements remain preserved as setting configurations.

All exploration and environmental adjudication remains Theater of the Mind.

### 13. Decisions requiring approval

| ID | Proposed decision |
| --- | --- |
| U15-01 | Retain universal resource accounting. |
| U15-02 | Retain existing resource classifications. |
| U15-03 | Support supernatural resource classifications. |
| U15-04 | Retain abstract food and water rations. |
| U15-05 | Preserve existing ration conversion values. |
| U15-06 | Retain days-of-supply tracking. |
| U15-07 | Maintain one authoritative inventory ledger. |
| U15-08 | Retain existing deprivation thresholds. |
| U15-09 | Retain shortage stamina and recovery mechanics. |
| U15-10 | Preserve fractional and whole-day accounting procedures. |
| U15-11 | Retain existing environmental hazard mechanics. |
| U15-12 | Establish expandable hazard classifications. |
| U15-13 | Establish standardized hazard records. |
| U15-14 | Retain contextual shelter and protection. |
| U15-15 | Retain skill-based resource acquisition. |
| U15-16 | Retain sanitation and contamination mechanics. |
| U15-17 | Integrate disease, injury and exposure systems. |
| U15-18 | Retain sustainable resource production accounting. |
| U15-19 | Support species-specific survival requirements. |
| U15-20 | Support supernatural environmental hazards. |
| U15-21 | Support magical and technological resource production. |
| U15-22 | Support all six complexity configurations. |
| U15-23 | Make survival tracking requirements setting-specific. |
| U15-24 | Preserve existing values, source records and approval classifications. |
| U15-25 | Require explicit calibration of new survival mechanics. |
| U15-26 | Require Theater of the Mind for environmental adjudication. |

My recommendation is to approve all twenty-six decisions.

Source reviewed: Survival.md.

The source retrieval was partially truncated. Detailed packaged-food records and referenced GM deprivation procedures still require verification. Existing Dead Zone subsistence decisions, deferred compensation proposals and unresolved economic findings must be preserved without making them universal requirements.

No new numerical survival mechanics are proposed here.


> **Earlier repository material retained:** The following previously committed recovery summaries and original migrated rules are preserved without deletion. The detailed recovered provisions above supply the approved universalization scope. Existing approved detailed mechanics, later owner rulings and status qualifications continue to govern; where wording conflicts, retain both sources and refer to the [recovery reconciliation notes](../Development/Phase%201%20Source%20Recovery.md) rather than inventing a resolution.


## U15 — Complete approved design provisions (20 December 2026)

### Resource classifications
Finite (minerals, fuel reserves); renewable (forests, freshwater); recoverable (salvaged materials, reusable equipment); manufacturable (medicine, tools, processed food); environmental (sunlight, wind, ambient energy); supernatural (magical energy and supernatural resources). Availability, replenishment, extraction and consumption follow established world conditions. Renewable is not unlimited. Supernatural production and replenishment require separately approved mechanics.

### Food, water and supply
The fictional human reference is one food ration and one water ration per day. Preserve 2,000 kcal per food ration and the provisionally approved one US quart per water ration planning convention, not real-world physiological guidance. Species profiles define exceptions. Days of supply = available ration units divided by aggregate daily demand; the first exhausted resource limits supply duration. This is derived from authoritative inventory, not a second inventory.

| Resource | First deprivation threshold | Second | Third |
|---|---:|---:|---:|
| Water | 2 days | 3 days | 5 days |
| Food | 4 days | 7 days | 21 days |

Five stamina lost per unmet category per day. Standard counts half a ration or more as supplied. Four consecutive fully supplied days remove one counted deprivation day. Advanced and Simulation retain fractional accounting. Continuing deprivation may restrict recovery. No automatic HP loss or universal mortality countdown; injury and deterioration follow U09. Existing fictional calibration and playtest requirements remain.

### Environmental hazard library
Temperature (heat, cold, freezing); atmospheric (smoke, toxic air, insufficient oxygen); weather (storms, blizzards, severe winds); geological (earthquakes, unstable terrain, volcanic activity); aquatic (flooding, submersion, currents); biological (disease, parasites, contamination); chemical (toxic substances, corrosive environments); radiation; supernatural (cursed terrain, magical storms, spiritual contamination); extraterrestrial (vacuum, unusual gravity, alien environments). Existing calibrated hazards retain mechanics; additional categories require approved profiles.

| Hazard record field | Purpose |
|---|---|
| Hazard ID | Stable reference |
| Classification | Environmental or supernatural category |
| Intensity | Severity |
| Exposure trigger | When hazard applies |
| Susceptibility | Affected species/entities |
| Exposure interval | Assessment frequency |
| Resistance | Governing attribute/skill |
| Difficulty | Check modifier |
| Consequences | Harm, stress, fatigue or conditions |
| Protection | Equipment or abilities |
| Mitigation | Reduce exposure |
| Recovery | Remove effects |
| Escalation | Defined worsening conditions |

### Shelter and protection
Shelter may protect against weather, temperature, contamination, hostile creatures and supernatural conditions. Effectiveness depends on construction, condition, location, capacity and protective properties. Examples across settings: emergency tent/wilderness campsite/portable habitat; insulated building/stone cottage/climate-controlled shelter; reinforced bunker/fortified keep/protected research station; filtered shelter/enchanted sanctuary/sealed environmental chamber. These examples do not establish new mechanics. Shelter does not automatically restore health or remove every condition.

### Resource acquisition
| Activity | Governing mechanics |
|---|---|
| Hunting | Survival and applicable weapon skills |
| Fishing | Survival and applicable competencies |
| Foraging | Survival and botanical knowledge |
| Scavenging | Search and Scavenging |
| Water acquisition | Survival and environmental knowledge |
| Agriculture | Agriculture |
| Animal production | Animal Husbandry |
| Extraction | Relevant technical competencies |
| Magical acquisition | Future supernatural modules |

Resources must exist in the environment; success cannot create nonexistent resources. Magical creation requires defined costs, limitations and consequences.

### Sanitation and contamination
Retain usable, degraded and contaminated resource distinctions. Sanitation failures and contamination may introduce disease exposure, environmental conditions or usability restrictions. Treatment, purification and preservation require appropriate skills, equipment, time and resources. Magical and advanced technological treatment extends rather than duplicates disease mechanics.

### Sustainable production
Closing stock = opening stock + received resources + completed production − consumption − losses − outgoing transfers. Production requires actual inputs, labor, time, facilities and environmental conditions. Detailed agriculture, livestock and construction belong to U17.

### Species-specific survival
Species profiles specify nutrition (type/quantity), hydration (water or alternative), respiration (breathable environments), temperature tolerance, rest/sleep/recovery, disease susceptibility/resistance, habitat compatibility and supernatural sustenance. No species bonuses, immunities or requirements are established here.

### Complexity (Quick Start and Casual descriptions remain proposed)
| Configuration | Management |
|---|---|
| Quick Start | Essential hazards and supplies |
| Casual | Abstract supplies and significant shortages |
| Standard | Days of supply and deprivation |
| Advanced | Quantities, condition, expiry and exposure |
| Simulation | Detailed production, consumption and replenishment |
| Custom | Selected compatible procedures |

Ordinary food, water and shelter may be covered by lifestyle expenses when access is reliable. Game/campaign determines detailed tracking requirements; preserve Blackbox era-specific configurations as setting references. Theater of the Mind mandatory. No new numerical mechanics. Preserve packaged-food records, GM deprivation procedures, Dead Zone subsistence decisions, deferred compensation proposals and unresolved economic findings; complete source verification remains pending. All 26 decisions are recorded in the approval register.



## Owner-approved universal application — U15

Resource types finite, renewable, recoverable, manufacturable, environmental; supernatural requires approved profiles. One ledger, days of supply derived from demand. Human fictional reference one food and water ration daily; food2,000kcal conversion, provisional water one US quart planning convention, existing mass convention. Standard half ration supplied; water thresholds2/3/5, food4/7/21, five stamina per unmet category daily, four fully supplied days remove one counted day; Advanced/Simulation fractional. No automatic HP loss or mortality clock; protected recovery and harm rules govern. Hazard records ID/intensity/trigger/susceptibility/interval/resistance/difficulty/consequences/protection/mitigation/recovery/escalation. Shelter contextual; acquisition requires existing resources and skills; sanitation, contamination, disease and exposure integrated. Stock closing=opening+received+produced−consumed−lost−transferred; no duplicate travel consumption or infinite renewal. Species needs require profiles. Six configurations; setting determines tracking when lifestyle access reliable. Theater of the Mind. Preserve subsistence decisions, deferred proposals and GM deprivation references.

Existing detailed procedures and source statuses below remain authoritative; setting-specific content is reference configuration. New modules require explicit calibration. [Approval register](../Development/Phase%201%20Owner%20Approval%20Register.md).


**F20A lookup.** For food, household work and livestock use [Agriculture](Agriculture.md). For the D-01–D-12 illness profiles use [Disease](Disease.md).

Original approval and playtest statuses retained. All numerical values are fictional tabletop references. Approved later rulings govern earlier working defaults. Historical analysis and unresolved findings are not new rules.

Source: [Rules/World-Systems/F20-Survival-and-Resources.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Rules/World-Systems/F20-Survival-and-Resources.md) · blob `7fce02c0808e4b7cb5b484c8358f66b2d2feabf3`.

# F20 Survival and Resources

This file is the tabletop authority for this subject (historical source: DESIGN-NOTES F20, not compared line by line); existing F04–F14 mechanics remain authoritative. Delegated working foundation, not final publication or human-tested rules.

## Resource accounting
Track food, water, shelter, sanitation, agriculture, livestock, preservation, energy and sustainable production as fictional systems. Resource types finite, renewable, recoverable, manufacturable, environmental. Source/lot ID, location, unit, usable stock, reserved stock, quality, expiry, replenishment, consumption and loss. F17 owns physical inventory; F20 records resource flows referencing same ledger. F21/F22 own production projects and facilities. No four-slot inventory limit adopted.
## Abstract consumption (current deprivation reference below governs)
For immediate tabletop use, delegated fictional daily food and water demand each1 abstract ration unit per character per eligible day, not physical quantities or real survival guidance. GM declares altered demand before interval based on fictional conditions. Allocate available stock once; unmet demand records shortage, never negative stock. At each distinct daily shortage review use the current deprivation reference below and the restated §7.3 rule; the former flat five-stamina-per-unmet-category shortcut is superseded. Apply actual shortage loss within available stamina and retain protected recovery accounting; no automatic HP loss or mortality timetable. Ongoing shortage may block recovery where fiction warrants; F13 governs actual harm and care. Shelter/sanitation/energy failures create declared contextual conditions or feasibility constraints, not universal daily damage. No duplicate penalty for same effect. These new defaults require F36 calibration.
## Production and losses
Stock balance opening+received+produced−consumed−lost−transferred; reservations not consumption. Validate nonnegative and consistent units, atomic transfers. Production requires declared inputs, labor, time, capacity, season and yield; no harvest before completion. Spoilage/contamination flag unusable stock, record loss once; no real-world treatment instructions. Renewable flow limited by declared capacity; no infinite replenishment. Example opening10+production4−consumption6−loss1=7.
## Modes and records
Standard abstract rations and conditions; Advanced quantities, quality, expiry and seasonal needs; Simulation optional detailed yields, labor and supply balances. Resource tracker, seasonal calendar, production ledger and shortage event IDs. Research-backed physical quantities, yields, exposure and deprivation calibration remain production tasks; F36 tests resource pressure and agency.

## Approved calibration (2026-11-25)
The user-approved numbers stated in this file govern (historical source: DESIGN-NOTES, Outstanding work 7.3). Full source parity is not verified; a value stated neither here nor in another tabletop file is unresolved.

## Supplies, stock and other rules

F17 is the only physical stock record; supply records refer to its lots rather than keeping a second inventory. A reservation (F18) reduces what is available without reducing the physical quantity; releasing it restores availability without creating stock. A transfer keeps the quantity and needs matching units or an approved conversion. Check expiry and quality before consumption; the GM decides whether degraded goods are usable. Consume declared project inputs exactly once; failed or abandoned work releases only unused reservations. Record output only when requirements are met; a repair changes an existing item. Review the fictional daily demand (one food and one water unit) once per category per day, without charging the same ration again as a travel cost (F19). F11 sets day boundaries, F13 governs stamina and harm, and F21 and F22 govern projects and facilities. No automatic damage or mortality clock applies.

## Current deprivation reference (2026-11-30 balance revision)
the restated §7.3 rule governs daily deprivation and protected shortage stamina; it supersedes the earlier provisional shortage summary above. Standard uses the approved whole-day lookup in the restated §7.3 rule (and 4.2C): count whole days a category went unsupplied (half a ration or more counts as supplied); every four consecutive fully supplied days remove one counted day; thresholds water 2/3/5 days and food 4/7/21 days; flat 5 stamina per unmet category per day. Advanced/Simulation retain fractional accounting. See GM-09, including [B05](#b05) for a change to Standard. Playtest required.

## Block 5: survival at the table (author direction 2026-12-09)
Standard procedure. It uses the approved one ration of food and one of water per character per eligible day and the current deprivation lookup above; no value, threshold or consequence changes.

1. **One number per resource.** Write the group's food and water as **days of supply** (stock divided by people). No meal, container or household consumption record is kept unless a shortage or a decision depends on it.
2. **One daily step.** At each day boundary subtract one day of food and one of water. If both categories are covered, nothing else happens and nothing is rolled. If a category falls short, run the deprivation lookup above once for that category and day (shortage ticks, stamina cost, recovery blocked where the fiction warrants); consequences when supplies run out or conditions worsen are exactly as approved.
3. **Hazards.** Exposure, disease, exhaustion and environmental hazards act when the fiction and the declared conditions bring them in (shelter, sanitation or energy failure, weather, a contaminated source); time passing alone causes no extra roll.
4. **Three kinds of action.** *Routine*: the character is qualified, has the equipment and faces no meaningful uncertainty, so it is resolved with no roll. *Consequential*: failure, time pressure, danger, scarcity or real uncertainty exists, so use the established D100 procedure once for that uncertainty. *Extended*: the activity truly needs several stages or changing conditions, so keep the existing staged procedure (F19D, F21, F22D). Competency gates, difficulty and meaningful failure are unchanged; travel, expedition and survival competency requirements remain.
5. **Eras stay distinct.** *Core:* ordinary food, water, shelter and services are covered by the lifestyle (F18A section 0), so no supply tracking while access is normal; track days of supply only when a disruption, emergency, injury or unusual trip makes access uncertain. *Signal Lost:* track days of supply wherever access is disrupted or restricted; shortages, outages and restricted access follow F18C and F22B and persist until events change them. *Dead Zone:* days of food and water are always tracked and planned for any expedition together with load and equipment condition; scarce supplies, equipment degradation, isolation and failed resupply keep their full pressure.
6. **Keeping the days-of-supply number.** It is a derived view, never a second ledger: **physical stock is owned by F17**, and days of supply is that stock divided by the people it feeds. (a) Days remaining is derived from the authoritative F17 stock. (b) Resupply and transfers change the F17 stock once; then read the days-remaining line again. (c) A change in group size recalculates days remaining from the same stock and the new head count. (d) Under the approved Standard deprivation procedure (the restated §7.3 rule), half a ration or more counts as supplied. Advanced and Simulation keep their F17 lots and fractional accounting, and F19 travel consumption stays a declared supply cost that subtracts days as above.
7. **Water planning unit (provisionally approved 2026-12-09).** For Standard planning, **one US quart of water is one water ration unit.** It is a planning convention used only to relate container capacities to ration units (a one-quart bottle holds 1, a 32 fl oz bottle 1, a 16 fl oz bottle one half, a five-gallon jug 20); the ration stays an abstract daily need, not a claim about physiological requirement or real survival guidance. It changes no demand, doubling rule, deprivation threshold or consumption rule; its one mass use is the simplified gameplay mass of **2.1 lb per US quart** counted in Advanced and Simulation carried load only (author-approved 2026-12-10; a gameplay simplification, not a redefinition of the quart; the carry-capacity document section 7 item 3). Standard counts items, not pounds. The same unit is the water unit of F19A section 6 for animals (daily amounts are the F19A section 6a table).
8. **Packaged food (author-approved 2026-12-10, C1 and C2).** A package is never assumed to be one ration unit. A packaged food adds ration units to stock only through an approved conversion: ration units = the package's edible energy in kcal divided by 2,000 (F20A 5a), as recorded in the [F20A tables](Agriculture.md#5c-energy-bases-for-the-other-26-catalogue-foods-see-c5-below). The emergency food rations pack (EQ-077) is **1.8 ration units** (nine 400 kcal bars; the bars are servings, and the three-day label is an advertised duration, neither is a ration count). The canned food case (EQ-078, twelve cans) is **2.0655 ration units**, 0.172125 a can (the standardized kidney-bean reference, 344.25 kcal a can; representative cans range from 0.099 to 0.251, so the reference is a median, not an average); a specific product with established nutritional values may use its own conversion. A package with no approved row is added only by a conversion the author has approved; the GM invents none. Keep fractions: Standard still counts half a ration as supplied and Advanced and Simulation keep fractional accounting. Add the package to F17 stock once; days of supply is stock divided by people; each day removes one ration unit per person; a partly eaten package keeps its gross catalogue mass for load until it is empty.
Paper play needs only the group's days-of-supply line, the stamina and shortage fields of the sheet, and dice.


---

Source: [Rules/World-Systems/F20B-Dead-Zone-Subsistence-Economy-Intent.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Rules/World-Systems/F20B-Dead-Zone-Subsistence-Economy-Intent.md) · blob `77edc4f2b3f0a5218ecc94080ce03fd6edc3b9c3`.

# F20B Dead Zone Subsistence Economy: Design Intent and Affordability Reconciliation

Status: **Approved setting and design intent (2026-12-09, DR-26 Option A); no value changed.** The intent is the approved setting. The calculations below are an analysis of the existing reference values; they are **not** proof that those values are balanced, and findings RF-21, RF-23, RF-24 and RF-78 remain recorded observations (RF-22 is closed by D-P4-03 below; RF-75 to RF-77 by the household procedure; RF-70 is closed as an accepted design decision, below). Era: Dead Zone only; Core and Signal Lost wages are in dollars and are not covered.

**Crew provisions (RF-78).** Construction crew cost figures count wages only. Where a table uses the Proposed [helper rules](Factions%20and%20Followers.md#3-cost-p) for crew members, their food and water are a separate stock cost the hirer supplies, not part of the wage figure. No value changes.

**Later ruling.** The analysis below predates the [household food production procedure](Agriculture.md#f20d-dead-zone-household-food-production-procedure), which closed RF-75 (tenant sizing), RF-76 (availability of paid work) and RF-77 (land access). Where the analysis calls those open, that procedure governs. The other affordability findings remain as recorded.

**Author decision D-P4-03 (2026-12-14): household wages alone are not guaranteed to cover household expenses.** This is intentional setting hardship and resolves RF-22. No wage, price, rent or requirement changes to remove the gap. Households make it up, where the fiction and existing rules allow, through [household food production](Agriculture.md#f20d-dead-zone-household-food-production-procedure), further working members, [trade and barter](Economics%20and%20Trade.md), scavenging and agreed help. None is guaranteed, and an unmet need remains a shortage under the existing survival rules.

## 1. Economic design intent (approved setting)
The Dead Zone economy is primarily a **subsistence and mixed-production economy**.
- Many households produce some or most of their own food; farming, household labor, trade and barter are important sources of livelihood.
- Paid wage labor may **supplement** household production.
- **Landless workers and households need explicit consideration.** Nothing here says every household farms, and no rule guarantees a landless character access to land, a plot, tools or seed.
- Wage employment **alone** is not assumed to support an entire household under the existing reference values.

This records the setting. It does not claim the calculations are balanced, and it adds no mechanic.

**Output-to-wage ratios (RF-70, Option A approved 2026-12-09).** Agricultural production primarily supports household subsistence. Access to productive land is controlled by established settlement and GM procedures. Paid employment provides compensation under the existing wage rules. Agricultural output is not automatically converted into cash income, and farm labor hired by another household is compensated under the applicable existing wage and employment procedures. The ratios in F20A 9a (owner about 24.9 times, tenant about 18.7 times the level 1 daily wage) are a **production comparison, not an income comparison**; they do not show equivalent personal income, cash earnings or realized profit. Land ownership does not guarantee profit and production cannot always be sold. The disparity is accepted as consistent with this subsistence economy, where land, seed, tools and other resources constrain production. Findings on wages, rents, employment availability and household affordability stay open, as do capital depreciation, operating costs, risk frequency and surplus-sale procedures.

## 2. Values kept unchanged
The 1 BVU per ration anchor; Dead Zone wages of 2, 3, 5, 8 and 12 BVU a day; agricultural yields and land values; the 25% landlord share; construction labor costs; facility costs; rents; equipment and kit values; household food requirements.

## 3. Reproduced affordability results
Units: 1 BVU = one ration (anchor); grain 1.3333 BVU a ration at catalogue prices; level 1 wage 2 BVU a paid day, at most **159.6 paid days a year** (F20A: 266 usable days less the 40% household share; a year of 319.2 BVU; corrected from 266 paid days on 2026-12-09, RF-86); food is eaten on 365 days.

| Result | Value | Basis |
|---|---:|---|
| One level 1 worker, grain for one person | 486.67 of 319.20 BVU = **152.5%** (residual -167.47) | individual |
| Household of four, grain for four, one level 1 earner | 1946.67 BVU = **6.10 times** the level 1 earnings (609.9%) | household |
| Household of four, one earner at level 1, 2, 3, 4, 5: earnings as a share of grain cost | 16.4%, 24.6%, 41.0%, 65.6%, 98.4% | household |
| Wage needed a working day to feed four | 12.20 BVU (grain at catalogue price), 9.15 BVU (grain at the anchor) | household, 159.6 paid days against 365 eating days |
| Farm net output per worker-year against the level 1 annual wage | **14.5 times** (10.9 times after the 25% share) | DR-13 basis, recorded as made: it compares a farm worker's 159.6 field-days with 266 paid days; with equal days the ratio is 24.2 to 24.9 times (RF-70, F20D 12); not changed by RF-86 |
| Effect of the landlord share | none on the gap: total net output stays 24.2 times the wage per field-day at every share | DR-13 sensitivity |

**Individual against household.** The 91.5% result is one person's grain; the 3.7 times result is four people's. They are different bases and must not be compared with each other. **DR-11 housing example.** The 133.0% figure (rent 41.5% plus grain 91.5% at 266 paid days; 221.7% with rent 69.2% and grain 152.5% at 159.6 paid days before N-2; 174.1% with rent 21.6% after it) combines the rent of the **five-person** family house (69 BVU a year, 13.80 per person, after N-2 removed the separate upkeep charge; it was 221 and 44.20) with the grain of **one** person. It is an annual, same-worker comparison, but the household bases do not match. Like for like, five people's grain is 2433.33 BVU and rent plus that grain is 783.9% of one level 1 wage at 159.6 paid days (470.4% at 266 days; 831.6% and 498.9% before N-2). The 133.0% figure is retained as recorded (RF-61) and is not used to reach any conclusion here.

## 4. Gameplay scenarios (executable under existing rules?)
| Scenario | Result from existing data | Executable | Gaps recorded |
|---|---|---|---|
| 1. Landless level 1 worker | full employment (159.6 paid days) earns 319.20 BVU against 486.67 of grain (residual -167.47); half employment earns 159.60 (residual -327.07) | partly | no rule for how many paid days can be found; no shelter or non-food cost rule |
| 2. Landless household of four, one earner | needs 1946.67 BVU of grain a year, 6.10 times the level 1 earnings of 319.20; level 3 covers 41.0%, level 4 covers 65.6% | arithmetic only | no rule for dependants' labor, a second earner, gleaning or shared meals; wage-only shortfall is intended hardship (D-P4-03) |
| 3. Farming household with land | 2 workers, household of four, 3.11 cultivated acres: production 1752 against need 1460, spare days 224 (F20A section 8); on leased land at the 25% share the household keeps 1314 and is short 146 until it works about 4.15 acres | yes for an owner or custodian | tenant sizing undefined (RF-75); land access is not guaranteed (RF-77) |
| 4. Agriculture plus paid work | spare 224 days at level 1 earns 448 BVU and at level 2 672 BVU (F20A spare days; same basis as RF-24) | partly | availability, season and continuity of paid work undefined (RF-76) |
| 5. Food-production interruption | poor year: 1051 produced against 1,460 needed, unmet 409 rations (a shortage, not a debt); buying it costs 545.33 BVU at 1.3333 per ration against 448 BVU of level 1 spare-day wages; one normal year rebuilds a store of 263 | yes | no relief or credit procedure; no Dead Zone seasonal price rule (RF-28) |

## 5. Cross-system check
Agriculture, wages, food prices, property, construction and survival were checked for consistency: the units and the 266 and 365 day bases agree. The new inconsistencies are the tenant sizing (F20A assumes the household keeps the harvest, F22G takes 25%), and F23A's hirer provisions against F22D crew costs that count wages only.

## 6. Findings
Existing and unchanged: **RF-70 is closed as an accepted design decision (2026-12-09, Option A)**; RF-21, RF-23, RF-24 (affordability), RF-25 and RF-28 stand, and RF-22 is closed by D-P4-03; DR-11 (RF-56 to RF-61), DR-12 (RF-62 to RF-68) and DR-13 (RF-69 to RF-74) findings stand. Wage-only household shortfall was settled as intended hardship (D-P4-03). New in DR-26: RF-75 tenant sizing (F20A against F22G); RF-76 no rule for the availability and continuity of paid work (blocking for economic-system validation); RF-77 no rule for land or plot access for landless households; RF-78 F23A hirer provisions not reflected in F22D crew costs. Nothing is closed or downgraded because the design intent is now confirmed.

## 7. Supplemental mechanisms
Two unapproved mechanisms are compared in F20C. Neither is authorized.


---

Source: [Rules/World-Systems/F20C-Dead-Zone-Supplemental-Subsistence-Proposals.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Rules/World-Systems/F20C-Dead-Zone-Supplemental-Subsistence-Proposals.md) · blob `5d8cb525b9681e3ca2ff3627f9cc1e4d9370b448`.

# F20C Dead Zone Supplemental Subsistence Mechanisms: Proposals B1 and B2

Status: **Proposed (P), not canonical; not approved for play (DR-26 follow-up, 2026-12-09).** Both proposals are for the author's decision. They introduce no executable rule, no rate, no wage change and no ration entitlement. Every figure below comes from existing canonical data ; every assumption that would be needed is labeled **ASSUMPTION** and needs approval. Dead Zone only.

## 1. The problem both address
Wage employment alone does not support a household at the reference values (F20B): one level 1 earner, paid for at most 159.6 days (RF-86, 2026-12-09), covers 16.4% of the grain of a household of four . B1 adds food to hired work; B2 counts a household's own production. They are alternatives and can be combined.

## 2. Proposal B1: in-kind compensation
**Reusable mechanics.** F23A already says a hirer supplies one food and one water ration unit a day to a hireling, and that Dead Zone pay is usually goods or supply lots. F18 obligations record the hire. The F20 ration and the 1 BVU anchor give the valuation.

**Questions and what the data shows.**
- **Included or added.** If the ration is **included** in the existing wage, a level 1 worker's pay is unchanged in value: 319.2 BVU becomes about 159.6 cash plus 159.6 rations (the earlier 532, 266 and 266 assumed 266 paid days). Nothing is gained. If it is **added**, total pay is 478.8 BVU at the anchor.
- **Valuation.** At the anchor a ration is 1 BVU (159.6 BVU a year of work); at catalogue grain prices it is 1.3333 BVU (213). ASSUMPTION: which valuation applies.
- **Worker and household.** Cash alone buys 239 rations; with an added ration on each of 159.6 working days a household of four reaches 399 of 1,460 (27.3%, against 16.4% now). B1 alone does **not** feed a household; it feeds the worker for 159.6 of 365 days (205 days, 274 BVU, still bought).
- **Employers.** A farm employer nets 48.4 rations a field-day and can supply one easily. A non-farm employer buys at 1.3333 BVU a ration, 33.3% above the anchor, and no rule says how an employer holds a food stock.
- **Construction crews.** An added ration per crew-day raises crew cost by 40.0% (level 1 blended wage) down to 16.4% (level 5). For the 2,000-hour family house (1525 BVU labor, 250 crew-days) it adds 250 BVU (16.4%) at the anchor or 333 BVU (21.9%) at catalogue prices. Every construction, rent and facility figure built on crew cost would change if adopted.
- **Landless workers.** B1 helps only while employed; availability of paid work is undefined (RF-76).
- **Mandatory, optional or occupation-dependent.** No source decides. ASSUMPTION for approval: one of the three.

## 3. Proposal B2: household production
**Reusable mechanics.** F20A: the household ration and 60 worker-days of obligations; crop rates per acre and area-based sizing; the 5b shortage ledger (a shortage is never debt) and recovery; livestock; F20 deprivation (no new hunger system); F22E bases of holding; F22F agriculture and food capacities; F22G land use value.

**Questions and what the data shows.**
- **Household labor.** F20A counts workers and spare days (two workers: 224 spare days a year). A landless household's dependants have no recorded labor.
- **Land and equipment access.** No rule makes land available to a landless household (RF-77). Tools and seed follow the catalogue.
- **Production inputs and rates.** Only the existing F20A rates apply. A plot of 0.25, 0.5 and 1 cultivated acre gives 144, 288 and 576 net rations (9.9%, 19.7%, 39.4% of 1,460) for 3.0, 6.0 and 11.9 field-days. With one level 1 wage (159.6 paid days), a landless household of four needs about **2.12 cultivated acres** (acre-share basis; 2.17 on the ration-share basis) to close the gap.
- **Seasons.** The winter quarter has no field work; a plot's peak quarter is 35% of its field-days.
- **Storage and shortage.** The F20A 5b ledger applies unchanged.
- **Tenants.** On land leased at the 25% share the household keeps 1314 of the 1752 rations the F20A 3.11-acre farm makes, short 146 of 1,460; it needs about 4.15 acres (RF-75). ASSUMPTION: the share is paid in kind from the net harvest.
- **Households without farmland.** B2 does nothing for them unless a plot is available; gardens, livestock on common land or seasonal labor need separate land and labor assumptions.

## 4. Comparison
| | B1 in-kind compensation | B2 household production |
|---|---|---|
| Fixes | worker's own food while employed | a household's own food where land exists |
| Household of four, one level 1 earner | 27.3% of need | needs about 2.12 acres with the wage |
| Landless with no work and no plot | nothing | nothing |
| Existing values changed | crew costs, rents, facility costs, kits move if adopted | none |
| New numbers needed | which valuation; mandatory, optional or occupation-dependent | land access rule; tenant sizing |
| Reuses | F23A, F18 obligations, F20 ration | F20A, F20, F22E, F22F, F22G |
| Main risk | cost ripple through construction and rents | no land for the people who most need it |

## 5. Gaps both proposals leave
Availability of paid work (RF-76), land access (RF-77), tenant sizing (RF-75), crew provisions (RF-78), and the wage-only household problem itself (RF-22) were not resolved by either proposal, and neither was approved. Later: RF-75 to RF-77 closed by the household procedure, RF-22 by D-P4-03.

## 6. Decision DR-26B (2026-12-09)
**B2 household production is approved as the preferred supplemental subsistence direction; B1 in-kind compensation is deferred** and kept as a possible future employment-contract mechanic. Do not add daily rations to wages, change crew costs or change rental calculations. The B2 procedure is written as provisional documentation in F20D. Neither proposal's numbers are authorized.



---

## Packaged rations — product references

- **Decision** — C1 Option A and C2 (author, 2026-12-10): ration units = total edible energy in kcal / 2,000; EQ-077 = 1.8; EQ-078 standardized to the canned kidney-bean median, 0.172125 per can and 2.0655 per twelve-can case.
- **Method** — Ration units = total edible energy of the package in kcal divided by 2,000 (F20A 5a). A package weight, a serving count or an advertised survival duration never sets the ration quantity. Fractions are kept; Standard half-ration supply and Advanced fractional accounting apply unchanged; a partly consumed package keeps its gross catalogue mass until it is empty.

### Records

#### EQ-077 · Emergency food rations (pack)

- **Archetype** — EQ-077
- **Applies To** — SKU-EQ-077 · SKU-0305 · SKU-0306 · SKU-0307 · SKU-0308
- **Name** — Emergency food rations (pack)
- **Status** — approved
- **Approval** — Author authorization 2026-12-10 for correctly derived, sourced values (C1 Option A)
- **Catalogue Gross Mass Oz** — 32
- **Reference Product** — Emergency ration pack of nine 400 kcal bars (the 3,600 kcal size of the common 2,400/3,600 kcal emergency ration lines)
- **Bars Per Pack** — 9
- **kcal Per Bar** — 400
- **Total kcal** — 3600
- **Net Product Mass G** — 756
- **Net Product Mass Oz** — 26.67
- **Ration Units Per Package** — 1.8
- **Calculation** — 9 bars x 400 kcal = 3,600 kcal; 3,600 / 2,000 = 1.8 ration units
- **Not Ration Quantities** — The nine bars are servings, not ration units; the 72-hour or three-day label (3 bars, 1,200 kcal a day) is an advertised duration, not three ration units.
- **Variation** — Sizes of the same line: 1,200 kcal (0.6), 2,400 kcal (1.2), 3,600 kcal (1.8). The 3,600 kcal pack is the reference because its net mass (1.6 lb) fits the archetype's 2 lb gross catalogue mass; a 2,400 kcal pack nets about 1.07 lb.

#### EQ-078 · Canned food (case)

- **Archetype** — EQ-078
- **Applies To** — SKU-EQ-078 · SKU-0309 · SKU-0310 · SKU-0311 · SKU-0312
- **Name** — Canned food (case)
- **Status** — approved
- **Approval** — Author decision 2026-12-10 (C2): kidney-bean median is the standardized EQ-078 reference
- **Catalogue Gross Mass Oz** — 192
- **Cans** — 12
- **Gross Mass Per Can Oz** — 16
- **Reference Product** — Canned red kidney beans, solids and liquids, 15 oz (425 g) can (USDA FDC 175195, 81 kcal per 100 g)
- **kcal Per Can** — 344.25
- **Ration Units Per Can** — 0.172125
- **Total kcal** — 4131
- **Ration Units Per Package** — 2.0655
- **Calculation** — 425 g x 81 kcal/100 g = 344.25 kcal a can; 344.25 / 2,000 = 0.172125 ration units; x 12 cans = 4,131 kcal = 2.0655 ration units a case
- **Not Ration Quantities** — A can is not one ration unit and a case is not twelve; servings per can and label serving counts are not ration quantities.
- **Specific Products** — A product with established nutritional values may use its own canonical conversion (contents kcal / 2,000); the standardized reference applies when the catalogue item is a generic canned food case.
- **Selection Rationale** — Observed variation among representative cans is 0.09936 (chicken noodle soup) to 0.25075 (chili with beans) ration units a can, 2.5 times. The kidney-bean can is the median and rests on an authoritative nutrient database, so it is the standardized reference; the spread is documented, not averaged.

##### Variation Candidates

| Product | Contents G | kcal Per 100g | kcal Per Can | Ration Units Per Can | Per Case | Evidence |
|---|---|---|---|---|---|---|
| Campbell's Chunky Chicken Noodle Soup, 15.25 oz | 432 | 46 | 198.72 | 0.0993600 | 1.19232 | See register |
| Canned red kidney beans, solids and liquids, 15 oz (425 g) can | 425 | 81 | 344.25 | 0.172125 | 2.0655 | See register |
| Southgate Chili with Beans, 15 oz (425 g) | 425 | 118 | 501.5 | 0.25075 | 3.009 | See register |


---

## Dead Zone food energy reference

- **Decision** — DR-01 Option B with safeguards, 2026-12-08; follow-up interpretations approved 2026-12-08
- **Decision Note** — C5 (author, 2026-12-10): approval conditional on individual verification; all records passed: 23 with verified energy values, 2 not human food (no ration units), the remainder convert by identified contents. The four earlier interpretations are preserved.
- **Status** — Approved (author, 2026-12-10, C5) after individual verification; salt carries no caloric value; animal feed and hay give no ration units
- **Method** — rations per sale unit = kcal per sale unit / 2,000; energy equivalence only, not nutritional adequacy; values unrounded
- **No Price Change** — Yes

### Approved Interpretations

- **DZ-LOCAL-042** — beef jerky is the default reference (410 kcal per 100 g, 1 lb); cured dried beef is a documented alternative variant; the two are not interchangeable
- **DZ-LOCAL-083** — the standard catalogue jar is 16 oz (1 lb, 453.59237 g) of net edible contents, 278 kcal per 100 g; container weight is excluded from nutrition and counted in inventory weight where applicable; a catalogue sale-unit definition, not a USDA packaging specification
- **DZ-LOCAL-073** — 1.7 oz (48.1941893125 g) per cracker with the USDA matzo analog; a standardized catalogue reference, not a universal historical weight
- **DZ-LOCAL-140** — the standard sale unit is one pound of shucked edible shellfish meat; shellfish sold in the shell uses the applicable approved gross-weight conversion in [F20A §5c-ii](Agriculture.md#5c-ii-r-02--additional-food-conversions-author-approved-2026-12-12); the shucked value is never applied to gross in-shell weight

### Foods

#### DZ-LOCAL-001 · Animal feed

- **ID** — DZ-LOCAL-001
- **Name** — Animal feed
- **Sale Unit** — lb
- **Value Kind** — not human food
- **Variants** — None
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: not human food; gives no ration units
- **Ration Units** — none
- **Notes** — Fodder is not a human ration, so no human energy value applies. Livestock feeding uses the F20A grain row and the hen feed table, not this conversion.

#### DZ-LOCAL-018 · Carrots

- **ID** — DZ-LOCAL-018
- **Name** — Carrots
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — raw
- **Value Kind** — single
- **Notes** — Cooked or dried carrots are different records and are not covered.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| carrots, raw | Carrots, raw | USDA FoodData Central SR Legacy, FDC id 170393 | 41 | record lists no refuse figure in the retrieved portions; sale lb taken as edible weight | 185.9728717 | 0.09298643585 |

#### DZ-LOCAL-036 · Dried apples

- **ID** — DZ-LOCAL-036
- **Name** — Dried apples
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — dried, uncooked
- **Value Kind** — single
- **Notes** — Rehydrated or stewed apples are not covered.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| apples, dried, sulfured | Apples, dried, sulfured, uncooked | USDA FoodData Central SR Legacy, FDC id 171691 | 243 | refuse 0; edible yield 100% | 1102.2294591 | 0.55111472955 |

#### DZ-LOCAL-038 · Dried berries

- **ID** — DZ-LOCAL-038
- **Name** — Dried berries
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — dried, sweetened
- **Value Kind** — single
- **Notes** — Unsweetened or other berries differ; the value is for the sweetened blueberry record only.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| blueberries, dried, sweetened | Blueberries, dried, sweetened | USDA FoodData Central SR Legacy, FDC id 168158 | 317 | refuse 0; edible yield 100%; the record is sweetened | 1437.8878129 | 0.71894390645 |

#### DZ-LOCAL-039 · Dried fish

- **ID** — DZ-LOCAL-039
- **Name** — Dried fish
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — dried and salted, uncooked
- **Value Kind** — single
- **Notes** — Shares the Salted fish record; a lean white fish. Fattier dried fish holds more energy.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| cod, dried and salted | Fish, cod, Atlantic, dried and salted | USDA FoodData Central SR Legacy, FDC id 174190 | 290 | refuse 0; edible yield 100% | 1315.417873 | 0.6577089365 |

#### DZ-LOCAL-040 · Dried food

- **ID** — DZ-LOCAL-040
- **Name** — Dried food
- **Sale Unit** — lot of 1 lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — lot of 1 lb of identified dried edible food (catalogue lotDefinition)
- **Preparation State** — as identified
- **Value Kind** — by identified contents
- **Variants** — None
- **Notes** — No single value: the catalogue lot must record its ingredients, so it converts by the identified ingredient's record. A lot with no identified contents is not a valid lot under its own definition and has no conversion.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

#### DZ-LOCAL-041 · Dried fruit

- **ID** — DZ-LOCAL-041
- **Name** — Dried fruit
- **Sale Unit** — lot of 1 lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — lot of 1 lb of identified dried fruit (catalogue lotDefinition)
- **Preparation State** — dried, uncooked
- **Value Kind** — by identified contents
- **Notes** — Converts by the fruit the lot records. The four references bracket 240 to 317 kcal per 100 g; no mixed-fruit average is invented.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| apples, dried | Apples, dried, sulfured, uncooked | USDA FoodData Central SR Legacy, FDC id 171691 | 243 | refuse 0; edible yield 100% | 1102.2294591 | 0.55111472955 |
| apricots, dried | Apricots, dried, sulfured, uncooked | USDA FoodData Central SR Legacy, FDC id 173941 | 241 | refuse 0; edible yield 100% | 1093.1576117 | 0.54657880585 |
| prunes, dried | Plums, dried (prunes), uncooked | mirror: triagemethod.com page for USDA SR Legacy (FDC id not retrieved) | 240 | pitted weight as listed | 1088.621688 | 0.544310844 |
| blueberries, dried, sweetened | Blueberries, dried, sweetened | USDA FoodData Central SR Legacy, FDC id 168158 | 317 | refuse 0; edible yield 100%; the record is sweetened | 1437.8878129 | 0.71894390645 |

#### DZ-LOCAL-042 · Dried meat

- **ID** — DZ-LOCAL-042
- **Name** — Dried meat
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — dried
- **Value Kind** — single
- **Notes** — Beef jerky is the approved default reference. Cured dried beef (153 kcal per 100 g) is kept as a documented alternative variant. The two are different preparation methods and are not interchangeable.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment
- **Approved Interpretation** — beef jerky is the default reference (410 kcal per 100 g, 1 lb); cured dried beef is a documented alternative variant; the two are not interchangeable

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| beef jerky, chopped and formed (default reference) | Snacks, beef jerky, chopped and formed | USDA FoodData Central SR Legacy, FDC id 167536 | 410 | refuse 0; edible yield 100% | 1859.728717 | 0.9298643585 |
| beef, cured, dried (documented alternative variant) | Beef, cured, dried | USDA FoodData Central SR Legacy, FDC id 170604 | 153 | refuse 0; edible yield 100% | 693.9963261 | 0.34699816305 |

#### DZ-LOCAL-050 · Fermented cabbage

- **ID** — DZ-LOCAL-050
- **Name** — Fermented cabbage
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — fermented, solids and liquids
- **Value Kind** — single
- **Notes** — Very low energy per pound.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| sauerkraut, canned, solids and liquids | Sauerkraut, canned, solids and liquids | mirror: triagemethod.com page for USDA SR Legacy (FDC id not retrieved) | 19 | solids and liquids | 86.1825503 | 0.04309127515 |

#### DZ-LOCAL-053 · Fish oil

- **ID** — DZ-LOCAL-053
- **Name** — Fish oil
- **Sale Unit** — US qt
- **Grams Per Sale Unit** — 870.64476
- **Sale Unit Definition** — 1 US qt = 946.353 mL; density 0.92 g/mL (CAMEO states 0.918 to 0.927)
- **Preparation State** — oil
- **Value Kind** — single
- **Notes** — Density is from CAMEO (Museum of Fine Arts, Boston), not from the nutrient record. A quart is a large quantity: the energy is in oil, which is not a complete food.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| cod liver oil | Fish oil, cod liver | mirror: nutritionvalue.org page citing USDA SR Release 28 (FDC id not retrieved) | 902 | oil, no refuse | 7853.2157352 | 3.9266078676 |

#### DZ-LOCAL-059 · Fresh fish

- **ID** — DZ-LOCAL-059
- **Name** — Fresh fish
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g of fillet or flesh
- **Preparation State** — raw flesh
- **Value Kind** — by identified contents
- **Notes** — Use the applicable edible fish reference for edible flesh. For unidentified whole fish use the gross-pound entry in [Agriculture §5c-ii](Agriculture.md). Never apply both to the same lot.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| lean fish: Atlantic cod, raw | Fish, cod, Atlantic, raw | USDA FoodData Central SR Legacy, FDC id 171955 | 82 | refuse 0 in the record (fillet weight); whole-fish yield not retrieved | 371.9457434 | 0.1859728717 |
| fatty fish: chinook salmon, raw | Fish, salmon, chinook, raw | USDA FoodData Central SR Legacy, FDC id 173688 | 179 | refuse 0 in the record (fillet weight); whole-fish yield not retrieved | 811.9303423 | 0.40596517115 |

#### DZ-LOCAL-060 · Fresh vegetables

- **ID** — DZ-LOCAL-060
- **Name** — Fresh vegetables
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — raw
- **Value Kind** — by identified contents
- **Notes** — Converts by the vegetable; the references span 18 to 41 kcal per 100 g. Starchy vegetables (potatoes) are already in the approved table.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| carrots | Carrots, raw | USDA FoodData Central SR Legacy, FDC id 170393 | 41 | record lists no refuse figure in the retrieved portions; sale lb taken as edible weight | 185.9728717 | 0.09298643585 |
| onions | Onions, raw | USDA FoodData Central SR Legacy, FDC id 170000 | 40 | record lists no refuse figure in the retrieved portions; sale lb taken as edible weight | 181.436948 | 0.090718474 |
| cabbage | Cabbage, raw | USDA FoodData Central SR Legacy, FDC id 169975 | 25 | total refuse 0 in the record | 113.3980925 | 0.05669904625 |
| tomatoes | Tomatoes, red, ripe, raw, year round average | USDA FoodData Central SR Legacy, FDC id 170457 | 18 | total refuse 0 in the record | 81.6466266 | 0.0408233133 |

#### DZ-LOCAL-065 · Goat milk

- **ID** — DZ-LOCAL-065
- **Name** — Goat milk
- **Sale Unit** — US qt
- **Grams Per Sale Unit** — 976
- **Sale Unit Definition** — 1 US qt = 976 g (FDC portion weight)
- **Preparation State** — fluid
- **Value Kind** — single
- **Notes** — 
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| goat milk, fluid | Milk, goat, fluid, with added vitamin D | USDA FoodData Central SR Legacy, FDC id 171278 | 69 | fluid; 1 quart = 976 g in the record | 673.44 | 0.33672 |

#### DZ-LOCAL-073 · Hard bread

- **ID** — DZ-LOCAL-073
- **Name** — Hard bread
- **Sale Unit** — each
- **Grams Per Sale Unit** — 48.1941893125
- **Sale Unit Definition** — one hardtack cracker, 1.7 oz = 48.1941893125 g (historical reference weight from the 1.6 to 1.8 oz range, Civil War Monitor); a standardized catalogue reference, not a universal historical cracker weight
- **Preparation State** — baked, dry
- **Value Kind** — single
- **Notes** — USDA holds no hardtack record, so a flour-and-water cracker is used as an analog. Cross-check: the historical Union ration was 9 to 10 crackers a day, which is about 1,800 kcal at this value, close to one ration.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment
- **Approved Interpretation** — 1.7 oz (48.1941893125 g) per cracker with the USDA matzo analog; a standardized catalogue reference, not a universal historical weight

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| matzo, plain (analog) | Crackers, matzo, plain | USDA FoodData Central SR Legacy, FDC id 172740 | 395 | analog for a flour-and-water baked cracker; refuse 0 | 190.367047784375 | 0.0951835238921875 |

#### DZ-LOCAL-074 · Hard cheese

- **ID** — DZ-LOCAL-074
- **Name** — Hard cheese
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — hard, aged
- **Value Kind** — single
- **Notes** — Cheddar stands in for hard cheese in general.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| cheddar cheese (analog) | Cheese, cheddar | USDA FoodData Central SR Legacy, FDC id 173414 | 403 | analog for hard cheese; refuse 0 | 1827.9772511 | 0.91398862555 |

#### DZ-LOCAL-075 · Hay

- **ID** — DZ-LOCAL-075
- **Name** — Hay
- **Sale Unit** — lb
- **Value Kind** — not human food
- **Variants** — None
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: not human food; gives no ration units
- **Ration Units** — none
- **Notes** — Hay is livestock fodder. F20A counts it as forage acres and winter stored feed, not as human rations.

#### DZ-LOCAL-078 · Honey

- **ID** — DZ-LOCAL-078
- **Name** — Honey
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — liquid or crystallized
- **Value Kind** — single
- **Notes** — 
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| honey | Honey | USDA FoodData Central SR Legacy, FDC id 169640 | 304 | no refuse | 1378.9208048 | 0.6894604024 |

#### DZ-LOCAL-083 · Jam

- **ID** — DZ-LOCAL-083
- **Name** — Jam
- **Sale Unit** — each
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — standard catalogue jar: net edible contents 16 oz (1 lb) = 453.59237 g; container weight is excluded from nutrition and included in physical inventory weight where applicable; an approved catalogue sale-unit definition, not a USDA packaging specification
- **Preparation State** — preserved
- **Value Kind** — single
- **Notes** — Energy 278 kcal per 100 g (calculated, not analytical).
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment
- **Approved Interpretation** — the standard catalogue jar is 16 oz (1 lb, 453.59237 g) of net edible contents, 278 kcal per 100 g; container weight is excluded from nutrition and counted in inventory weight where applicable; a catalogue sale-unit definition, not a USDA packaging specification

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| jams and preserves | Jams and preserves | USDA FoodData Central SR Legacy, FDC id 169641 | 278 | calculated, not analytical; refuse 0 | 1260.9867886 | 0.6304933943 |

#### DZ-LOCAL-101 · Onions

- **ID** — DZ-LOCAL-101
- **Name** — Onions
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — raw
- **Value Kind** — single
- **Notes** — Cooked or dried onions are not covered.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| onions, raw | Onions, raw | USDA FoodData Central SR Legacy, FDC id 170000 | 40 | record lists no refuse figure in the retrieved portions; sale lb taken as edible weight | 181.436948 | 0.090718474 |

#### DZ-LOCAL-105 · Pickled vegetables

- **ID** — DZ-LOCAL-105
- **Name** — Pickled vegetables
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — pickled, drained
- **Value Kind** — single
- **Notes** — Other pickled vegetables vary; this is the cucumber record only.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| sour cucumber pickles | Pickles, cucumber, sour | USDA FoodData Central SR Legacy, FDC id 169379 | 11 | refuse 0; drained pickles | 49.8951607 | 0.02494758035 |

#### DZ-LOCAL-110 · Preserved fruit

- **ID** — DZ-LOCAL-110
- **Name** — Preserved fruit
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — canned in syrup, solids and liquids
- **Value Kind** — single
- **Notes** — A canned fruit record stands in for preserved fruit; the syrup strength varies.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| fruit cocktail, canned, extra heavy syrup | Fruit cocktail, canned, extra heavy syrup, solids and liquids | USDA FoodData Central SR Legacy, FDC id 173029 | 88 | solids and liquids; the record is extra heavy syrup | 399.1612856 | 0.1995806428 |

#### DZ-LOCAL-123 · Salt

- **ID** — DZ-LOCAL-123
- **Name** — Salt
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — dry
- **Value Kind** — single
- **Notes** — No energy; salt is a preservative and a seasoning, not a ration.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| table salt | Salt, table | USDA FoodData Central SR Legacy, FDC id 173468 | 0 | no energy | 0.00000 | 0.00000 |

#### DZ-LOCAL-124 · Salted fish

- **ID** — DZ-LOCAL-124
- **Name** — Salted fish
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — dried and salted, uncooked
- **Value Kind** — single
- **Notes** — Shares the Dried fish record.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| cod, dried and salted | Fish, cod, Atlantic, dried and salted | USDA FoodData Central SR Legacy, FDC id 174190 | 290 | refuse 0; edible yield 100% | 1315.417873 | 0.6577089365 |

#### DZ-LOCAL-140 · Shellfish (seasonal)

- **ID** — DZ-LOCAL-140
- **Name** — Shellfish (seasonal)
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — standard catalogue sale unit: one pound of shucked edible shellfish meat (453.59237 g)
- **Preparation State** — raw shucked meat
- **Value Kind** — single
- **Notes** — For unidentified in-shell mollusks use recorded gross pounds under [Agriculture §5c-ii](Agriculture.md). Use the shucked value only for edible meat. Crustaceans require a separate applicable reference.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment
- **Approved Interpretation** — the standard sale unit is one pound of shucked edible shellfish meat; shellfish sold in the shell uses the applicable approved gross-weight conversion in [F20A §5c-ii](Agriculture.md#5c-ii-r-02--additional-food-conversions-author-approved-2026-12-12); the shucked value is never applied to gross in-shell weight

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| clams, raw, edible meat | Mollusks, clam, mixed species, raw | mirror: triagemethod.com page for USDA SR Legacy (FDC id not retrieved) | 86 | edible meat; 1 lb in the shell yields 68 g meat (about 15%) | 390.0894382 | 0.1950447191 |

#### DZ-LOCAL-142 · Smoked fish

- **ID** — DZ-LOCAL-142
- **Name** — Smoked fish
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — smoked, regular
- **Value Kind** — single
- **Notes** — Lox is a mild-cure product; hot-smoked dry fish would hold more energy.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| chinook salmon, smoked (lox) | Fish, salmon, chinook, smoked (lox), regular | USDA FoodData Central SR Legacy, FDC id 171985 | 117 | refuse 0; edible yield 100% | 530.7030729 | 0.26535153645 |

#### DZ-LOCAL-155 · Vinegar

- **ID** — DZ-LOCAL-155
- **Name** — Vinegar
- **Sale Unit** — US qt
- **Grams Per Sale Unit** — 956
- **Sale Unit Definition** — 1 US qt = 4 cups of 239 g (FDC portion weight)
- **Preparation State** — liquid
- **Value Kind** — single
- **Notes** — Low energy; a condiment and preservative.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| cider vinegar | Vinegar, cider | USDA FoodData Central SR Legacy, FDC id 173469 | 21 | no refuse; 1 cup = 239 g in the record | 200.76 | 0.10038 |

### Counts

- **Records** — 26
- **With Energy Value** — 23
- **By Identified Contents** — 4
- **Not Human Food** — 2
- **Sale Unit Undefined** — 0


---

# GM-09 — Survival and Resource Reference
**Status:** Deprivation correction and Standard lookup approved 2026-11-30 (Block 2 decision sheet); human playtest required.

## Daily baseline (approved)
| Resource | Default demand |
|---|---|
| Food | **1 ration unit per character per day** |
| Water | **1 ration unit per character per day** |

GM declares altered demand before the interval when fictional conditions justify it (e.g. heat/exertion or cold/inadequate shelter). A unit is an **abstract game ration**, not a physical medical standard. Do not infer that a retail package equals one ration unit. **Water unit:** one US quart is one water ration unit (planning convention; F20 Block 5 item 7); in Advanced and Simulation load carried water counts 2.1 lb per quart plus the container's empty mass, once (the carry-capacity document section 7 item 3). **Animals:** the F19A section 6 units are subtracted from the same stock, never a second ledger. **Load (Advanced/Simulation):** a package counts once at its catalogue mass; no mass is derived from rations or days of supply (the carry-capacity document section 7 item 3).

## Daily GM resource ledger
| Day | People | Food demand / supplied | Water demand / supplied | Shelter/exposure | Resource change / note |
|---|---:|---|---|---|---|
| ____ | ____ | ____ / ____ | ____ / ____ | ____ | ____ |
| ____ | ____ | ____ / ____ | ____ / ____ | ____ | ____ |
| ____ | ____ | ____ / ____ | ____ / ____ | ____ | ____ |

Count inventory **once**: ownership in F17, consumption in F20, production/repair in F21–F22. Identify finite, renewable, recoverable, manufacturable and environmental sources. No automatic replenishment.

## Deprivation quick reference — approved, playtest required
Use the following thresholds in all modes; Standard uses the whole-day lookup (a category's counted days; half a ration or more counts as supplied; the restated §7.3 rule); Advanced/Simulation use fractional counters.

| Condition | Water shortage counter | Food shortage counter | Effect |
|---|---:|---:|---|
| Deprived | 2+ | 4+ | −10 to physical tasks; no HP recovery |
| Severely deprived | 3+ | 7+ | −20 physical/sustained concentration; no HP recovery or sleep-based stamina recovery; sleep does not qualify for stress recovery |
| Critical deprivation | 5+ | 21+ | −30 or infeasible; life-threatening condition only when GM establishes and records reason |

**Advanced/Simulation counter method:** Daily add missing fraction of declared demand; fully met day subtracts 0.25 from that category, minimum zero. A fully unmet category costs 5 stamina; partial shortage costs ceil(5 × missing fraction). Shortage stamina remains unrecovered until both counters clear; no double charge for the same day. This is an approved fictional mechanic, not a physiology model. Deprivation penalties use the highest applicable injury-type penalty once; stress remains separate. The first severe deprivation event in an episode is a moderate pressure event under §4.4 (10 stress).

**Other supply use (approved §7.3):** Standard ammunition uses per encounter when fired; medical use per stabilization/daily care; repair use per project.

**Standard shortage lookup:** Standard uses the approved whole-day lookup in the restated §7.3 rule (and 4.2C): count whole days a category went unsupplied (half a ration or more counts as supplied); every four consecutive fully supplied days remove one counted day; thresholds water 2/3/5 days and food 4/7/21 days; flat 5 stamina per unmet category per day. Keep food and water separate; apply the table above and existing shortage recovery limits. Once both counters clear, ordinary recovery can restore protected shortage stamina loss; it is not automatically refunded. Record each review once.

### B05

**Changing from Advanced or Simulation to Standard · Core, Signal Lost and Dead Zone.** At the agreed boundary, check each character separately. Other mechanics change normally. If both food and water shortage are zero, use Standard immediately. Otherwise mark **fractional active, Standard pending**. Keep both counters exactly, even whole values, and keep the next review, protected stamina loss and supply history. Never round a balance, reassess a past day or charge for the switch.

While either counter remains above zero, apply the Advanced/Simulation method to **both** categories, including new shortages. Resolve each daily review once, then test both balances together. Repeated preset changes do not restart recovery, change the balances or create another review. Returning to Advanced or Simulation cancels the pending switch. Re-selecting Standard repeats the same check.

When both balances reach zero with Standard selected, activate Standard at once. Its first counted day is the next eligible review. Do not reuse earlier days for a Standard streak. Outstanding stamina loss remains on the record for ordinary recovery, with no automatic refund.

Character ____ | Date ____ | Active method ____ | Pending method ____ | Food shortage ____ | Water shortage ____ | Fully supplied streaks ____ | Unrecovered shortage stamina ____ | Condition ____ | Next review ____.

**GM boundary:** Use existing injury, stress and environmental harm rules where applicable. No independent dehydration death clock or real-world treatment claims.

## Environmental hazard quick reference (F19C — source status: proposed, playtest required)
Declare the warning, threatened character, feasible avoidance, applicable harm profile and next consequential exposure interval. Routine avoidance needs no roll. Use a relevant D100 check for uncertain avoidance, or F13 resistance for ongoing internal exposure rather than both for the same event. F12B governs area effects and ongoing Burning. Apply D20 environmental harm without degree bonuses, subtract genuinely applicable protection once, then apply F13 injury severity. Stop the exposure when clear and record the next review on the campaign clock. Weather alone does not cause HP loss; F19B owns exertion and F20 owns ration demand. Use F14 only for a distinct pressure event.

Hazard ID/profile ____ | Warning/avoidance ____ | Exposure interval ____ | Protection ____ | Harm/condition ____ | Next review ____.

## Equipment and load desk reference (F17)
Use the existing character inventory or shared stores record; track one authoritative item or lot, owner/custodian, location, access, quantity, condition and relevant mass. Reserved stock reduces availability, not physical quantity; consumption or transfer changes stock once. Condition is usable, degraded or unusable; wear is recorded when established, not automatically each day. Use F21 for repair, GM-02/F12A for combat statistics and GM-08/F19B for travel effects.

| Travel load class (F17/F17A approved, playtest required) | Carried mass / carrying reference |
|---|---|
| Normal | Up to 1 |
| Burdened | Above 1 through 1.5 |
| Heavily burdened | Above 1.5 |

Carrying reference uses F17A effective capacity C′, including its Athletics adjustment and ounce rounding. Base capacity is effective STR × 1.10231 lb. Example STR 50 without Athletics adjustment gives 55 lb 1 oz; 60 lb carried is burdened. F17A also owns the four sheet encumbrance bands and movement restrictions. Include carried containers and contents once; exclude remote stock. Reference is not a hard maximum; adjudicate feasibility and zero reference separately. Apply load consequences once, not as a second travel modifier.


---

**GM ONLY — BEGIN**

## Hazard and animal catalogue outline (Proposed)
- Exposure and environmental dangers: introduce the F19C Core procedure by reference. Catalogue H-01–H-06 and H-13–H-18 for weather, terrain, fire, water and movement; H-07–H-12 and H-19–H-22 for contamination, infrastructure, machinery, disease and visibility. Each entry records signs, feasible avoidance, existing harm profile, interval declaration and mitigation. Include suffocation and radiation as F19C references, not new numbered catalogue entries or real-world exposure tables.
- Animals and livestock: reproduce AN-01–AN-12 as provisional fictional profiles, indexed by behavior and use. Which animals support riding is a campaign configuration with no universal restriction to horses (CF-024); F19A owns mounted, draft and pack travel. Other animals retain existing roles. No new wildlife.
- Cross-reference F13 exposure, F12B conditions, F20 consumption, F19B exertion and F14 pressure; do not repeat their arithmetic as competing rules. Keep research data separate from fictional game statistics.
- F36: test whether players can identify hazards and make meaningful choices, and whether catalogue lookup remains quick.

## Block 4 catalogue completion (Proposed)
### Horse travel, draft and pack transport
F19A owns gait, animal stamina, load, handling, feed and rest; F19B owns foot speed and exertion. The existing numerical mount profile is the horse's; the universal Foundation does not restrict mounts to horses (CF-024), and no other mount profile is approved (E11, E12). Cattle, dogs and goats/sheep keep their existing draft, pack and herd profiles. Organize entries by riding, pack, draft and herd travel, with a route record and cross-reference to F17 load and F20 supplies. F19A existing values are approved working calibration under OD-29; no new species or travel calibration.

### Disease and illness
Use the existing D-01–D-12 entries in [F20A (Disease)](Disease.md). Catalogue fields: fictional exposure route, potency, contagion difficulty, incubation, interval/count, effect, treatment, prevention and ends/reassessment. Refer to F13 for resistance/harm and recovery, F20 for resources, F24 for settlement events and F14 for stress. No medical guidance or new real-world statistics. The twelve disease profiles are owner-approved; unreviewed granular parameters remain proposed. Under the approved recovery reconciliation, normal F14 stress recovery applies whenever rest qualifies. Sleepless may prevent eligible rest; its proposed halved eight-hour stamina recovery is physical only, not a stress-recovery exception. F36 tests interval pacing, recovery and supply choices. No new diseases, thresholds or effects.

## Blocks 5–6 applications
Use F19D exploration and regional map guidance for unfamiliar terrain, F10A for work and learning during downtime, and F22A for homes, farms and workshops. F19/F20/F21/F22 retain travel, supplies, production and service ownership. Do not duplicate movement rates or introduce a new regional currency.

**GM ONLY — END**
