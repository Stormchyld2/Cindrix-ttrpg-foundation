# Agriculture

**(P) marker (CF-301).** A (P) on an owner-approved working value or judgment call means **Provisional**, with playtesting or calibration outstanding. A genuinely unapproved mechanic marked (P) is **Proposed** and deferred outside v1.0. The marker alone establishes neither approval nor classification; the controlling owner decision determines the status. See the [glossary ruling](Game%20Foundations.md#block-3-glossary-supplement-p).

> **Catalogue interface (CF-031).** Keys of the form DZ-LOCAL, DZ-G, DZ-P, SL-G, SL-P and CO-BP cited in this file are keys into the campaign's catalogue, not Foundation values. Their records are supplied by the campaign; the source game's records are archived in the [Blackbox reference configuration](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Catalogues/README.md) and no rule here requires them to operate. See [Catalogue Interfaces](Catalogue%20Interfaces.md).

## U17 — Agriculture: full owner-approved provisions

**Authority:** Jay approved U17-01 through U17-33 on 2026-12-20 ("i approve and implement completely no summaries"). Agriculture is a selectable setting-independent Foundation module. The following implements the complete agriculture component, using F20A and F20D below as the detailed source procedures, tables, worksheets, scenarios and decision history. Values are fictional tabletop production references, not real-world dietary or farming guidance. Preserve the original approval classifications: F20A's adjustable reference parameters, conversion method, shortage handling and livestock framework are approved within their scope; independently unapproved food values, biological figures, and the overall detailed F20D Dead Zone household cycle retain their documented provisional/playtest status. The specific approved subrules of F20D remain approved. No requirement to use Blackbox era names, VU, or the entire detailed household procedure in every game.

### U17-10 — Agricultural production framework

Agriculture requires actual land availability and access; crop selection; growing conditions; labor; seasonal requirements; tools, equipment and working animals; harvest; storage; consumption and trade. Production is supported by actual resources and timely labor, not declared acreage alone, assumed workers or a free harvest. Record the plot and its holder, occupancy, acreage, crop profile, source of land access, required and completed work, method and resources, condition, resulting harvest, storage lots, applicable obligations and disposition. F20/F17 track ration units and physical stock; F11 records actual exclusive time; F18 owns transactions; F21/F22 own projects and facilities; F22E owns landholding rights. A game selects the agricultural profile appropriate to its setting and species, keeping the ledger and prerequisites intact. Zero actual land or credited required work means zero supported production.

### U17-11 — Reference crop production

Default human-powered normal-year reference, net after seed retention and normal storage/handling losses:

| Crop | Net rations per cultivated acre | Field worker-days per cultivated acre | Reference ration contribution |
|---|---:|---:|---:|
| Grain (wheat-type staple) | 547 | 7.0 | 60% |
| Potatoes (roots) | 756 | 23.8 | 20% |
| Beans (legumes) | 482 | 14.8 | 20% |

A ration is a fictional person-day supply unit (one ration/person/day under the default profile). Exact fractional quantities and the approved sale-unit conversions remain in F20A §§5a–5c-ii and Survival; where the model uses energy, its reference conversion is 2,000 kcal per production ration, not a player dietary requirement or a calorie-counting mechanic. Game-specific crop and species profiles may set other established needs and units.

The mix denotes shares of required **ration output**, not shares of acreage. For each crop, required acreage = required rations × crop contribution ÷ applicable net rations per acre. Compute labor for each resulting acreage using the crop's field worker-days/acre and applicable method. Total cultivated acreage is the sum; the reference holding is 1.5 times cultivated acreage, including fallow and rotation. Example: a hypothetical four-person household's annual game need is 1,460 rations. Under normal reference conditions grain contributes 876/547 ≈ 1.601 acres; potatoes 292/756 ≈ 0.386 acres; beans 292/482 ≈ 0.606 acres. Total ≈ 2.59 cultivated acres, holding ≈ 3.89 acres. This is the existing ration-share sizing basis; it does not promise sufficient plots or labor. Net yields already account for seed retention (10/15/8%) and storage/handling loss (10/15/5%); record them once, never deduct them again. F20A retains the source fictional dietary-mix abstraction, planning scenarios, losses, food conversions and their scoped approval status. New crop parameters, fictional food conversions or species-specific needs require appropriate setting calibration; no invented default.

### U17-12 — Growing conditions

| Growing conditions | Yield multiplier |
|---|---:|
| Favorable | ×1.25 |
| Normal | ×1.00 |
| Unfavorable | ×0.60 |
| Failed growing conditions | ×0.20 |

The setting's world state, recorded campaign events or applicable environmental mechanics establish conditions; there is no automatic crop condition roll. A condition may apply to a single crop. Apply the appropriate multiplier to net yield for the area actually supported by labor. Do not reduce both that acreage and per-acre yield for the same labor shortfall. Competency does not grant an automatic output bonus (RF-90); use skill checks only for applicable consequential tasks and existing resolution, not repeated rolls for every hour. No uncited productivity modifier is introduced.

### U17-13 — Agricultural methods

| Method | Field labor multiplier |
|---|---:|
| Manual (human-powered) | ×1.00 |
| Animal-assisted | ×0.65 |
| Mechanically assisted | ×0.33 |

Methods require available suitable tools and equipment. Animal assistance requires actual draft animals, land/forage, feed, water, care time and equipment; mechanization requires suitable machinery, fuel or power, operation and maintenance. The source draft-animal assumptions (one animal per eight cultivated acres and 0.25 care worker-day/day) remain adjustable reference assumptions, not universal species constants. Method multipliers change required field labor, not output yield, and do not create additional workers or stock. Record support labor and operating inputs separately from field labor; share the same time and inventory accounts.

### U17-14 — Agricultural land and labor

The reference calendar has 365 eating days and 266 usable worker-days/year for each eligible working member. A worker-day is eight active hours, not a calendar day. The detailed household model reserves 40% (106.4 days) of a working member's 266 days for household responsibilities, leaving 159.6 productive days. The household's additional 60 maintenance worker-days (building, tool and fence repair and trade trips in F20A/F20D) are assigned **once per household**, not per worker, from the productive budget when that detailed household procedure is selected. Non-working members contribute no worker-days and still have their established in-game ration requirements; household care is already within the 40% allocation, never charged twice. A working member can belong to only one household ledger. Use actual character availability and conditions.

The reference holding is cultivated area × 1.5. This is a planning basis, not a grant of land. Reserve actual plots, and record actual assigned days for farming, employment, construction, crafting, livestock, household maintenance and other work. The same worker-day cannot serve two activities and over-budget assignments are rejected. No 20% planning margin is mandatory: F20D RF-85 default extra margin is zero; any voluntary reserve target is a plan, not inventory. The source earlier 20% planning example is illustrative only.

### U17-15 — Seasonal agriculture

| Season / reference quarter | Activity window |
|---|---|
| Winter / Q1 | No field cultivation |
| Spring / Q2 | Planting and tending |
| Summer / Q3 | Tending and grain harvest |
| Autumn / Q4 | Potato and bean harvest and storage |

When the detailed seasonal/household procedure is used, retain the D-94A/D11 ledger. Before each quarter, declare each worker's paid, field and other productive days, with field activity, plot and work remaining. Each quarter ceiling is 39.78 productive days per working member; winter field days are zero. Four quarters total 159.12 days; record the separate annual 0.48-day residual for paid or other non-field work only, so the yearly productive maximum stays 159.6. No unused quarter days carry forward. No arbitrary 39.9 convention, no fixed spring/summer tending split and no invented sub-quarter deadlines. Record actual days completed in the applicable window: planting Q2; tending Q2–Q3 together; grain harvest Q3; roots and beans harvest Q4. Use the existing plant/tend/harvest shares and declared activity requirements in F20A and the F20D worksheet; do not create a new season split.

Under D-94A/RF-87, supported fraction = minimum of 1, timely credited/required labor across all established nonzero requirement windows, and peak-quarter supported fraction. Credit each row only to its actual activity in a valid window, up to the requirement; excess or late days do not count twice or satisfy a missed window. Supported area = planned area × supported fraction; output uses the F20A yield on supported acres only, with crop condition applied once. Example: half of each window completed on time supports half the planned acreage; planting performed only in Q4 supports zero under the existing Q2 planting requirement even if the annual total appears adequate. The annual-only fraction is the earlier planning approximation, not authoritative for timed play. Games may define setting-specific climates, calendars and growing windows instead of forcing the temperate reference quarters; no numerical recalibration of the existing profile.

### U17-16 — Household production and storage

The detailed household production framework is selectable, not universally mandatory; the existing ten-step cycle of the Blackbox reference Dead Zone profile remains below with approved subrules and overall provisional implementation status. When adopted, record members and individual in-game needs, land actually held, tenancy, opening stock and currency, actual available positions and time budgets, actual timely field labor, supported area and net harvest, tenant obligation, wages, purchases, allocated consumption, actual shortages and carry-forward. Respect the cycle in order:

1. Establish total in-game household need from member requirements over the interval.
2. Record actual held plots, opening stocks and established jobs; unknown availability contributes nothing.
3. Assign non-overlapping labor within the same time budgets.
4. Determine production from supported acreage and net yield with growing conditions and seasonal requirements.
5. Transfer any recorded harvest-based tenant share from the actual tenant-acre lot.
6. Credit only compensation for actual paid work within the recorded position's duration and terms.
7. Purchase only actual seller stock at a confirmed applicable price and with accepted payment; if stock or price is missing, no purchase occurs.
8. Allocate available food by declared household distribution; absent a valid declaration, share equally up to each member's requirement and redistribute any capped remainder. A declaration over available stock is invalid.
9. Record unmet in-game needs as shortages; use actual consumption/time and established Survival deprivation/recovery procedures, not a new automatic counter or harm from the annual shortage ledger alone.
10. Carry forward unallocated surplus after the existing 10% annual stored-surplus loss for this model, and any remaining confirmed money. No duplicate carry of previous cycle production or wages. Unmet need is a shortage, never negative stock or carried debt.

Record harvest and storage lots in the single inventory ledger. The annual carry loss is distinct from normal crop handling/storage loss already in net yields; apply only to surplus actually stored into the next year. Production primarily supports subsistence or actual intended use; no automatic income, seller, customer, wage, retail ration price, or conversion of yield into currency. Use existing F18 trade rules for actual sales; the source 1 VU reference ration value is not automatically a sale price or universal currency. B1 in-kind employment compensation remains deferred, separate from harvest-based tenancy.

### U17-17 — Agricultural tenancy

Retain the provisional adjustable F20D reference: tenant pays 25% of **actual net harvest from tenant-operated acreage only, in kind, at harvest**. No harvest means no harvest-share payment, fallow is not charged again, and net-loss deductions are not repeated. Transfer the recorded quantity from the tenant's lot into the landlord's lot; no stock is duplicated. A different agreed lease condition may be recorded using the game economy; the reference share is not mandatory outside the selected profile. Tenancy confers no ownership. The declared allocation authority determines access to each actual plot through the recorded fiction; one occupant per acre, record holder and conditions, no assumed available plots, priority, job or seller inventory (RF-81, RF-92, RF-76 and D10). Record competing claims with the appropriate owner/authority, requested acreage, ruling and date; undecided acres remain unallocated.

### U17-18 — Livestock

The universal livestock framework includes acquisition and holding rights; housing and land; feed and water; daily care and actual labor; condition and health; breeding; animal products; trade; losses. Track actual animal or herd identity/count, availability and holding, required shelter/land, feed and water stock, caretaker/time, condition, events and actual products or transfers. Integrate F20 survival/stock and F18 transactions. No automatic products, reproduction, survival or income without the corresponding established setting profile and resources. F20A §6 retains the complete source livestock reference tables, care and output examples and the limits of biological values remaining Proposed, except for explicitly separately approved scope (including applicable water references). Species-specific biological, mortality, reproduction and production values require separate approval; no new values are invented.

### Cross-system application

U17-31–32 configuration and integration are in [Optional Rules](Optional%20Rules.md#u17--construction-agriculture-property-and-facilities-configuration). Land ownership and facility operations are in [Property and Facilities](Property%20and%20Facilities.md); construction projects in [Construction](Construction.md); actual work, stock, survival, advancement/skills and exchange retain their owning mechanics. No automatic settlement governance, demographic or faction consequence is created. Preserve every detailed source section below, including the original food conversions, crop and household cases, wage and affordability checks, season worksheet and open findings; prior approved subrules and source-specific limits are not erased by universalization.

Original approval and playtest statuses retained. All numerical values are fictional tabletop references. Approved later rulings govern earlier working defaults. Historical analysis and unresolved findings are not new rules.

Source: [Rules/World-Systems/F20A-Agricultural-Production-Procedure.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Rules/World-Systems/F20A-Agricultural-Production-Procedure.md) · blob `19074376d9702107058725535cad8eaf343232d1`.

# F20A — Agricultural production procedure (reference parameters approved 2026-12-07; conversion method, shortage handling and livestock structure approved 2026-12-08; biological and food-energy values PROPOSED, revision 5)

Status: **See §5a for the nine staple references and §5c-i for the later C5 approvals. Section 6 biological figures remain proposed. Approved 2026-12-08: the conversion method (kcal per sale unit divided by 2,000, section 5a), the shortage handling mode clarification (section 5b) and the livestock structure with its documented limits (section 6). The reference parameters (2,000 kcal production ration, 266 usable worker-days, 40% household share, 1.25/1.00/0.60/0.20 condition multipliers, 10% annual carry loss, yields, seed, processing and storage losses, method multipliers, crop mix, 1.5 holding factor, household maintenance and draft-animal assumptions) were approved by the author on 2026-12-07 as adjustable reference defaults. The 20% planning margin is a planning assumption, not a rule. The dated decisions above supersede the earlier proposal labels within their stated scope.** Revision 2 (2026-12-07) replaces the first abstract draft, which the creator rejected as a baseline (a two-worker household of four consumed 364 of 365 labor days). Parameters now come from cited historical labor and yield data for human-powered farming where available, and from stated assumptions otherwise; each is tagged in F20A Revision For Approval 2026 12 07 (historical source file, not included in this edition). F20 owns food units and stock accounting, F17 physical stock, F21 and F22 production projects and facilities, F18 sales. No real-world farming instructions are given.

## 1. Units
- **Ration unit** (F20): one person-day of food, defined for this procedure as **2,000 kcal** from a balanced diet (assumption).
- **Field:** one acre (about 4,000 square meters) under one crop for one growing year. **Holding:** cultivated acres times 1.5, to allow fallow and rotation.
- **Worker-day:** 8 active hours. **A worker-day is not a calendar day.** A calendar year has 365 days; a worker has about **266 usable worker-days** (six days in seven, 15% lost to weather, illness and travel), of which about **40% go to household work** (cooking, water, fuel, childcare, repair), leaving about **160 productive worker-days** a year and about **40 field-days in each of the three growing quarters**.
- **Seasons:** four quarters of the campaign year. Winter has no field work; spring plants and tends; summer tends and harvests grain; autumn harvests potatoes and beans and stores.

## 2. Crops (normal year, human-powered, after seed retention and storage loss)
| Crop | Net rations per field | Field worker-days per field | Share of the balanced diet |
|---|---:|---:|---:|
| Grain (wheat-type staple) | 547 | 7.0 | 60% |
| Potatoes (roots) | 756 | 23.8 | 20% |
| Beans (legumes) | 482 | 14.8 | 20% |

Net rations already remove the seed kept for the next planting (10%, 15% and 8%) and storage and handling loss (10%, 15% and 5%); these losses are recorded once. A diet that gets less than 15% of its rations from legumes, animal products or vegetables counts as only 80% of its rations (dietary balance). Labor splits plant 30%, tend 20 to 30%, harvest 40 to 50%.

## 3. Growing conditions
Declared for the region by the GM from established circumstances, such as a [lasting condition](World%20Simulation.md#lasting-conditions-u19-06) (F24), never by a roll: **favorable ×1.25, normal ×1.00, unfavorable ×0.60, failure ×0.20**. A condition can apply to one crop (a root-crop blight is a failure for potatoes only).

## 4. Methods (field labor multiplier)
Human-powered ×1.00 (hand tools, EQ-120). Animal-assisted ×0.65 (a draft animal for each 8 cultivated acres, care 0.25 worker-day per day). Mechanically assisted ×0.33 needs a tractor (EQ-114, Rare in the Blackbox reference Dead Zone profile) and fuel, so it is an exception and is not part of ordinary farming in the reference Dead Zone profile.

## 5. Household, surplus and other work
A household needs 1 ration per person per day. The 2,000 kcal ration is a **production-modelling unit only**: play never requires counting calories. A cultivated area is chosen to cover need times a margin (the 20% margin is a planning assumption). Production above need is the **marketable surplus**, in rations. Each household also owes about 60 worker-days a year to building, tool and fence repair and trade trips. Labor left after field work and those obligations is spare for crafting, construction, livestock and trade.

**Ration anchor (approved):** 1 VU is the reference value of a standard adult daily food ration. Dead Zone values must not be derived from dollars.

## 5a. Production, ration and sale units (PROPOSED)

*Status (CF-305 reconciliation; the heading label is historical and kept so that links stay valid): the conversion method (kilocalories per sale unit divided by 2,000) was approved on 2026-12-08, and the nine staple interpretations and the verified conversions were approved on 2026-12-10 (C5, section 5c-i), as the F20A status line records. The 'PROPOSED' label does not describe those provisions. Section 6 biological figures remain proposed.*
Three units are kept apart. **Production rations** are what the field model yields. **Abstract ration units** are what F20 counts in stock. **Sale units** are what a catalogue item sells in (lb, dozen). A sale unit is **not** assumed to be a complete ration: a pound of grain is 0.750 of a ration by energy alone, and a complete daily ration needs a mix (F20A section 2 shares). To convert, use the table (kcal per sale unit divided by 2,000). A ration-equivalent is an energy equivalent only; it ignores protein and variety.

| Item | Catalogue id | Sale unit | Catalogue VU per unit | Ration-equivalents per unit | Catalogue VU per ration-equivalent |
|---|---|---|---|---|---|
| Grain | DZ-LOCAL-066 | lb | 1.00 | 0.750 | 1.33 |
| Wheat grain | DZ-LOCAL-162 | lb | 1.00 | 0.750 | 1.33 |
| Cornmeal | DZ-LOCAL-033 | lb | 1.00 | 0.750 | 1.33 |
| Flour | DZ-LOCAL-058 | lb | 1.25 | 0.750 | 1.67 |
| Oats | DZ-LOCAL-099 | lb | 1.00 | 0.750 | 1.33 |
| Potatoes | DZ-LOCAL-109 | lb | 0.75 | 0.175 | 4.29 |
| Dried beans | DZ-LOCAL-037 | lb | 1.25 | 0.775 | 1.61 |
| Dried peas | DZ-LOCAL-043 | lb | 1.25 | 0.775 | 1.61 |
| Eggs | DZ-LOCAL-046 | dozen | 2.00 | 0.420 | 4.76 |

The catalogue values are reported, not changed: potatoes (about 4.3 VU per ration-equivalent) and eggs cost much more per unit of energy than grain (about 1.3), because the catalogue prices them as foods, not as energy. For the other 26 records use §5c-i. Preserve the separate status of the §5a values.

## 5b. When production falls short (approved 2026-12-08 as a mode clarification; no new hunger system)
**In every complexity mode** unmet production rations are **recorded shortages**. A shortage is never negative inventory, never debt and never a repayment obligation: the household's store never goes below zero, and the shortage does not carry into the next year's need. No new hunger or deprivation subsystem is authorized. The agricultural production shortfall (rations the holding did not produce or acquire) and a character's accumulated deprivation (the F20 food counter) are **separate measurements**: the first belongs to the household, the second to each person, and neither is derived from the other by a new rule.

Which character-level effects follow is decided by F20 as it stands ([Survival](Survival.md) (historical §7.3) and the Standard lookup in 4.2C), with the thresholds, recovery rates and consequences unchanged: food counter deprived at 4, severely deprived at 7, critical at 21.
- **Standard mode:** the approved whole-day and half-ration lookup applies. A day on which a character eats half a ration or more counts as supplied, and four consecutive supplied days remove one counted day. **An evenly distributed agricultural shortage may therefore produce no increase in the deprivation counter** when each day's consumption meets the Standard threshold (for example 0.72 of a ration every day for a year leaves the counter at 0). This does not remove the production deficit and does not create any food: the 409 unmet rations of a poor year are still unmet and still need to be met by the household's choices (buying, trading, foraging, drawing on a store).
- **Advanced and Simulation modes:** the approved fractional counter applies. Each day adds the missing fraction of a ration; each fully supplied day removes 0.25; partial intake removes nothing. The same 0.72-ration year reaches deprived on day 15, severely deprived on day 25 and critical on day 75, and 84 fully supplied days clear a critical counter of 21.

Worked example: a poor year leaves 409 of 1,460 rations unmet, an average missing fraction of 0.28 a day. Two poor years in a row leave 409 unmet in each year (no carried debt). A store of 800 rations bridges a poor year and leaves 351.9 after the 10% carry loss; legitimate acquisition of the 409 missing rations leaves no shortage and a closing store of 0. A household with no stock and no production records 1,460 unmet rations and a store of 0, never a negative store. Food is only consumed from what exists: consumed is never more than available or more than need.

## 5c. Energy bases for the other 26 catalogue foods (see C5 below)
The author approved the conversion method on 2026-12-08 (kcal per sale unit divided by 2,000) and asked for the 26 remaining foods to be researched. The individually verified results are in the tables of this section. Each record gives the source record (USDA FoodData Central SR Legacy id where retrieved, otherwise the named mirror), kcal per 100 g, the sale unit and its mass, the edible yield, and the preparation state. Values are exact decimals and are not rounded.

Rules that apply to every row:
- A ration-equivalent is an **energy equivalent only**. It does not say that the food, alone or in any mix, is nutritionally adequate.
- Nothing here changes a food price, a VU valuation or a profile price.
- Where the catalogue item is a **lot of identified contents** (dried food, dried fruit) or covers many kinds (fresh fish, fresh vegetables), the lot converts by the identified ingredient's record. The table gives reference records that bracket the range and invents no average.
- Animal feed and hay are livestock fodder, not human rations: no human value applies.
- Four catalogue interpretations were approved on 2026-12-08 preceded the separate C5 record approvals: dried meat defaults to beef jerky (cured dried beef is a documented alternative variant, not interchangeable); a jar of jam is 16 oz (1 lb, 453.59237 g) of net edible contents, container weight excluded from nutrition and counted in inventory weight where applicable, a catalogue definition and not a USDA packaging specification; a hard bread cracker is 1.7 oz (48.1941893125 g), a standardized reference and not a universal historical weight; the shellfish sale unit is one pound of shucked edible meat, and shellfish sold in the shell needs a separately established edible-yield conversion that is never replaced by the shucked value.

| Group | Foods | Rations per sale unit (approx.) |
|---|---|---|
| Vegetables | carrots, onions 0.09 per lb; cabbage 0.057; tomatoes 0.041; pickled vegetables 0.025; fermented cabbage 0.043 | very low energy |
| Dried fruit | apples 0.55; apricots 0.55; prunes 0.54; sweetened blueberries 0.72 per lb | |
| Preserved fruit | canned fruit in extra heavy syrup 0.20 per lb | |
| Fish and shellfish | cod, dried and salted 0.66 per lb (dried fish and salted fish); smoked fish 0.27; fresh fish 0.19 (lean) to 0.41 (fatty); clam meat 0.20 | |
| Meat and dairy | dried meat 0.93 (beef jerky, default; cured dried beef 0.35 is a separate alternative variant); hard cheese 0.91 per lb; goat milk 0.34 per US quart | |
| Sweet, oil, bread | honey 0.69 per lb; jam 0.63 per 16 oz jar; hard bread 0.095 each (1.7 oz cracker; about 1,800 kcal for the historical 9 to 10 a day); cod liver oil 3.93 per US quart | |
| Seasoning | salt 0; vinegar 0.10 per US quart | |

Use §5c-ii for unidentified whole fish and in-shell mollusks. Record gross weight separately from edible weight and apply yield once.

## 5c-i. Approval of the verified energy conversions (author-approved 2026-12-10, C5)
The author approved the energy bases in 5c on condition that each record was verified individually. Each of the 23 conversions was checked for item identity, edible quantity, energy source (USDA FoodData Central SR Legacy, or a second independent mirror where the value was mirror-only), units, package quantity, arithmetic (kilocalories per sale unit = grams x kilocalories per 100 g / 100; ration units = kilocalories / 2,000) and edible versus non-edible treatment, and against the approved interpretations (nine staples, 2,000 kilocalorie basis, jerky default, 16 oz jam jar, 1.7 oz hard bread, shellfish by shucked meat). All passed and are approved.

**Paper lookup for C5.** Use the matching preparation and edible sale unit only. Preserve fractions. For mixed lots use identified amounts and applicable records without averaging. These are energy equivalents only. See F20 Block 5 item 8 for EQ-077 and EQ-078. Source blob `ec7cb4aceca631e18f6dbdf98043a6603b63d9d8`.

| Catalogue ID | Item | Sale unit | Ration units per sale unit by reference |
|---|---|---|---|
| *Catalogue records relocated intact to the Blackbox reference configuration (Dead Zone local ration records; CF-031). Records are supplied by the campaign's catalogue: see [Catalogue Interfaces](Catalogue%20Interfaces.md) and [archived originals](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Catalogues/Agriculture%20-%20Local%20Ration%20Records.md).* | | | |

## 5c-ii. R-02 — Additional food conversions (author-approved 2026-12-12)

These are fictional gameplay reference conventions under the existing 2,000 kcal energy-equivalent method. Keep exact fractions; the reference pound is 453.59237 g. No price or nutritional adequacy change.

| Catalogue ID | Reference | Ration equivalents |
|---|---|---|
| EXP-0017 | Five-pound net bag, dry long-grain white rice; 365 kcal/100 g standardized energy basis | 4.13903037625 per bag |
| *Catalogue records relocated intact to the Blackbox reference configuration (Dead Zone local ration records; CF-031). Records are supplied by the campaign's catalogue: see [Catalogue Interfaces](Catalogue%20Interfaces.md) and [archived originals](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Catalogues/Agriculture%20-%20Local%20Ration%20Records.md).* | | |

The rice energy basis and generic fish and mollusk values are adopted game reference assumptions. Identified species-specific approved edible-energy values supersede generic values when applicable; apply edible yield only once. The existing edible fish and shucked shellfish conversions remain unchanged. In-shell weight must be recorded; no default sale package size is created. Crustaceans need their own applicable reference. Cooking water contributes no energy. Use these quantities in the F18C purchase ceiling and F20 consumption ledger; no additional stock or nutrition benefit is created.

## 5d. Food price policy and comparison (approved 2026-12-08; the comparison table is PROPOSED)
**Policy.** All catalogue food prices and VU valuations are retained. The approved anchor is unchanged: **1 VU is the reference value of a standard adult daily food ration.** The anchor is not redefined around the market price of grain. Energy-ration equivalence, nutritional adequacy and market exchange value are three separate concepts. Grain (1.33 VU per energy-ration equivalent) serves as the **reference subsistence cost comparison**; it is not a nutritionally complete diet and not a mandatory pricing standard for other foods.

A food's exchange value may reflect production cost and labor, local availability and scarcity, processing and preservation, storage life and perishability, transportation and distribution, seasonal availability, dietary variety and nutritional characteristics, and local market demand. These are **permitted explanations, not documented causes**: the catalogue records no price rationale for any food (quote mode conditional reference, local trade channel), so no explanation is assigned to any individual price and none is invented to justify it.

**Observed comparisons (not approved target price bands).**

| Food | VU per energy-ration equivalent |
|---|---:|
| Grain | 1.33 |
| Potatoes | 4.29 |
| Eggs | 4.76 |

Level 1 labor earns 2 VU per eight-hour working day, so a level 1 worker's day buys 1.5 grain ration-equivalents, 0.47 potato ration-equivalents or 0.42 egg ration-equivalents.

**Comparing other foods.** For any converted food, VU per energy-ration equivalent is its catalogue VU price divided by its ration units per sale unit. Animal feed and hay are excluded as non-human foods. Dried food and shellfish sold in the shell stay **unresolved**, and salt is not applicable (no energy); no value is invented for them. All rows are Proposed.

**Settlement factors and seasons (Group 4 and RF-106, approved 2026-12-10).** A Dead Zone settlement factor for the item's pricing class multiplies the reference VU price once (F18, Dead Zone settlement price); the catalogue price and the 1 VU anchor are unchanged, and the percent reading remains provisional under DR-04. Planting stock, animal feed and hay are in the food pricing class but give no human ration units, and salt has no energy value. Seasons change what is available (production and stock quarters of sections 2 and 5), never the price: there is no seasonal price modifier. A shortage reduces availability, not the factor.

**Affordability.** Wages and prices do not support subsistence in every situation. This section does not claim the economy is balanced and changes no price, wage, production rate or anchor.

## 6. Livestock (structure approved 2026-12-08; biological figures PROPOSED)
**Approved framework:** U17-18 establishes the care, holding, stock and product framework; no automatic outputs. **Mixed reference table:** all figures below are Proposed and inactive except the separately approved species-specific water references (F19A §6a) and explicitly approved scope elsewhere. Livestock are a supplement, not the staple. Reference defaults per animal (the forage and hen feed values cite extension sources, the rest are ASSUMPTION):

| Animal | Forage acres | Care worker-days/yr | Water units/yr | Mortality/yr | Weaned young per female/yr | Usable rations/yr |
|---|---|---|---|---|---|---|
| draft animal | 1 | 91 | 16,060 for draft cattle only (other species use F19A §6a) | 0.02 | 0.42 | 0 |
| dairy cow | 2 | 68 | 36,500 while milking | 0.03 | 0.85 | 691 |
| goat | 0.2 | 23 | 2,920 | 0.05 | 1.20 | 165 |
| sheep | 0.2 | 11 | 2,190 | 0.05 | 1.02 | 22 |
| laying hen | 0 | 2 | 109.5 | 0.20 | 0.00 | 6 |

- **Feed and water:** forage acres come from the holding; the 60-ration annual grain amount per hen is Proposed and inactive (the feed obligation remains in the approved framework). Hens need bought or grown grain. Water is counted in units per year and is a care obligation (F20 water). The daily water per animal is the shared table in F19A section 6a (draft cattle 44, milking cow 100, goat 8, sheep 6, laying hen 0.3 US quarts a day, author-approved 2026-12-10); the annual figure is that value times 365 at reference conditions, exact and unrounded (draft cattle 16,060, milking cow 36,500, goat 2,920, sheep 2,190, laying hen 109.5), and conditions already counted day by day are not applied again. These are standardized gameplay references.
- **Proposed reference, inactive — Seasons:** the figures above are annual. Dairy and goats peak in spring and summer, sheep lamb in spring and hens lay mostly in spring and summer; no quarterly shares are set, so the GM may shift output within the year toward those peaks without changing the annual total. Winter needs stored feed; without it treat the animal as underfed.
- **Proposed reference, inactive — Underfeeding:** fed at least three quarters (three quarters exactly counts): full output. Below half: output 40%, no births that year, mortality doubled. From one half up to three quarters (one half exactly counts): output 75%.
- **Proposed reference, inactive — Losses:** annual mortality above, plus the 10% carry loss for stored products. Usable output is gross output less processing and spoilage.
- **Proposed reference, inactive — Herd growth:** a goat herd of ten grows to about 24.02 and 37.24 animals in years two and three if fed, which in practice the holding's forage caps.
- **Proposed reference, inactive — Calories:** only goats are energy-positive against the forage given up; dairy cow, sheep and hens are valued for protein, variety, traction, fertilizer and fibre.
- **Approved documentation of a limitation (not approval of the figures) — hens: feed-to-output imbalance (documented limitation, approved 2026-12-08).** A hen eats about 60 rations of grain a year (80 lb) and returns about 6 usable rations (209 eggs at 70 kcal, after spoilage and mortality): a net loss of 54 rations, a feed-to-output ratio of about 10 to 1. Keeping hens is not justified by energy. Their value is protein, variety, trade and the sale of eggs, and their feed competes with the household's grain. No figure is changed.
- **Approved documentation of a limitation (not approval of the forage assumption) — draft animals: forage requirement and carrying capacity (documented limitation, approved 2026-12-08).** Each draft animal needs 1 acre of forage in addition to the cultivated acres it serves (one animal per 8 cultivated acres, section 4). The cultivated acres in the animal-assisted scenarios of section 8 do not include that forage: the cooperative farm (15.56 cultivated acres, 2 animals) needs 2 more acres, so cultivated land is about 0.886 of the land used, and 8 acres served by 1 animal is 0.889 of 9. The 1 acre per head figure holds only on fertile non-irrigated land (USU Extension, for a horse); poorer or drier land carries fewer animals per acre, the procedure gives no figure for it, and winter needs stored hay. This is a limit on the model, not a new number: section 4 is unchanged.
- **Status of the biological figures (approved 2026-12-08):** every mortality, reproduction, weaning, milk, meat, spoilage and care figure above stays **Proposed** pending further validation. None may be rebalanced without approval.

## 7. Profiles
Every profile uses the same procedure (the Blackbox reference profiles are Core, Signal Lost and Dead Zone). Seed, tools and containers follow the catalogue codes of the cited items for the profile. In the reference Dead Zone profile, mechanical farming is exceptional and fuel-dependent.

## 8. Reference scenarios
| Scenario | Fields (cultivated) | Production vs need (rations) | Peak-quarter field-days vs capacity | Spare worker-days |
|---|---:|---|---|---:|
| Individual subsistence farmer | 0.65 | 365 vs 365 | 3 vs 40 | 92 |
| Two workers, household of four (20% margin) | 3.1 | 1,752 vs 1,460 | 15 vs 80 | 224 |
| Cooperative, 5 households, 20 people, animal-assisted | 15.6 | 8,760 vs 7,300 | 49 vs 398 | 999 |
| Commercial settlement farm, 12 workers feeding 30 | 58.4 | 32,850 vs 10,950 (surplus 21,900) | 185 vs 477 | 396 |
| Poor harvest, household of four, all crops unfavorable | 3.1 | 1,051 vs 1,460 (short 409) | n/a | n/a |
| Partial failure, potatoes only | 3.1 | 1,472 vs 1,460 | n/a | n/a |
| Recovery | 3.1 | a poor year leaves 409 rations unmet (shortfall, not debt); one normal year rebuilds a store of 263 after a 10% carry loss; two normal years cover a repeat poor year; a repeat after one normal year is short 146 | n/a | n/a |

## 9. What this shows, and does not show
Crop labor is a small share of a household's time (about 5% to 11% of productive days); the binding limits are **land, seed, tools, weather risk and storage**, not field labor, and a second poor year in a row starves a household that has only one normal year of surplus. That is the intended pressure: survival needs land, a margin and a store, and it is never trivial, but it is not a full-time grind either. The model proves the procedure is executable and internally consistent. It does not prove historical accuracy for any Dead Zone settlement or table balance, which needs playtesting.

## 9a. Output-to-wage comparison and what production means (approved 2026-12-09, RF-70 Option A)
Agricultural production primarily supports **household subsistence**. Access to productive land is controlled by established settlement and GM procedures. Paid employment provides compensation under the existing wage rules. Agricultural output is **not automatically converted into cash income**. Farm labor hired by another household is compensated under the applicable existing wage and employment procedures. The output-to-wage ratio (owner about 24.9 times, tenant about 18.7 times the level 1 daily wage) is a **production comparison, not an income comparison**: it sets the anchor value of physical output per field-day beside a daily wage, and it does not establish equivalent personal income, cash earnings or realized profit. Owning or holding land does not guarantee profit, and production cannot always be sold. Land, seed, tools and other resources limit production. Capital depreciation, operating costs, risk frequency and surplus-sale procedures remain unresolved dependencies, and no value in this document was changed.

## 10. Open decisions for the creator
The reference parameters are approved. Still open: review of the food values in the conversion table (5a), validation of the livestock biological figures (6); the proposed energy bases in 5c for the 26 other foods (author review of each value); whether the catalogue energy-price disparity (potatoes, eggs) should be revisited; and the dating of livestock availability in each era.


---

Source: [Rules/World-Systems/F20D-Dead-Zone-Household-Food-Production.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Rules/World-Systems/F20D-Dead-Zone-Household-Food-Production.md) · blob `8d6a8986fc81363d711979a6773dcef8a7e22a5d`.

# F20D Household Food Production Procedure (Blackbox reference Dead Zone)

Status: **Provisional (U17-16: approved subrules with overall provisional implementation status; rules approved by the author, DR-26C, 2026-12-09; owner decision D-2, 2026-12-25, CF-307: the documented file-level authority for DR-26C is accepted, and the source-recovery obligation for the original DR-26C decision stays open until the Blackbox records are next consulted), not canonical until verification and open dependencies below are settled.** The eight household-production rules are approved and implemented here as an ordered yearly cycle. The document stays Provisional because the dependencies in section 9 are unresolved and no human playtest has been run. The cycle composes existing mechanics (F20 ration, F20A crop rates, ration-share sizing, field labor by quarter, household share, maintenance days, the 5b shortage ledger and 10% carry loss, F20 food counters, the F18 catalogue price, the approved wage scale and the 25% landlord share). No yield, ration requirement, acreage multiplier, wage, price, share, rent or kit value is changed. B1 in-kind compensation is deferred. Dead Zone only.

## 1. Time period and units
The cycle is **one year** (365 eating days; F20A's 266 usable days a working member). Quantities are rations (F20: 1 ration a person a day) and VU. Calculations keep exact fractions; nothing is rounded for play. Opening resources come only from the previous cycle's carry-forward, so nothing is counted twice (section 4, step 10).

## 2. Records
- **Household record.** Members, which of them are **working members**, each member's ration requirement (default 1 a day), the store, money in VU, owned acres (a basis of holding under F22E), and any tenancy. A working member is one the household or its controlling player declares able to work under the existing character and condition rules; no age rule, competency modifier or productivity bonus exists here. **Everyone else is a non-working member (RF-83):** they eat their ration, add no days to any budget and need no other record; the care they need (childcare, nursing) is already inside the working members' 40% household share (F20A section 1) and is not charged again. A person is a member of one household record at a time, so their 266 days are never counted in two households, and an employed earner's paid days come out of the same 159.6 productive days as field work (the time budget below).
- **Settlement plot record (RF-81).** The GM records for each plot: settlement, cultivated acres, access or eligibility conditions, occupancy (which household holds how many acres) and the tenant obligation. **Default available plots: zero** unless the GM or established campaign data records them. One acre has one occupant: a request larger than the free acres is refused, so the same acreage is never allocated twice. Which household obtains a plot is decided by the landlord or the settlement authority under F22E and F18 negotiation; the record only enforces one occupant per acre (RF-92). No settlement-wide land supply is invented, and a tenant never owns or is given the plot.
- **Employment record (RF-76).** The GM records for each work source: employer, positions, wage a worker-day in VU, days of work, the dates it is available and when it expires, and the workers assigned. **Default paid work: zero.** F26 already says the GM establishes eligibility, duration and compensation for ordinary employment and F23A records a hire as an F18 obligation; a job board does not create Dead Zone jobs. No guaranteed job, automatic daily earnings or employment probability exists.
- **Time budget.** Each working member has 266 usable days. F20A charges 40% of them (106.4 days) to household tasks, leaving **159.6 productive days**, from which the household's 60 maintenance days, field work and paid work are all assigned. A member cannot be assigned more days than the budget: overlapping paid and agricultural time is refused (RF-83).

## 3. Rules approved in DR-26C and where they apply
1. **Tenant payment (RF-79).** A tenant delivers **25% of the net rations actually harvested** on the tenant acres, **in kind**, at harvest. The share is applied only after the net harvest is known; no harvest means no payment; fallow is not charged separately; seed retention and processing and storage loss are already deducted in the net rations and are not deducted again from the payment. The transfer is of the same food from the tenant's lot to the landlord's lot, and the tenant keeps the rest. The 25% is adjustable and provisional; the plot record may carry a different recorded share.
2. **Acreage basis (RF-80).** F20A's ration-share sizing is the single method (section 5).
3. **Plot availability (RF-81)** and **paid-work availability (RF-76):** the records above.
4. **Scarce food (RF-82).** The household or its controlling players declare how food is distributed. With no declaration, **available food is shared equally among members, each capped at their ration requirement**, and what a capped member leaves over is shared among the others. A declaration that exceeds the food available is refused and the equal share applies. The GM adjudicates the shortages that result under the existing F20 counters and condition rules; no new starvation, injury or recovery system exists.
5. **Household labor (RF-83).** Labor comes from the working members' time budgets. Required field-days are the F20A figures by quarter; completed work is the field-days actually assigned. Production is the yield of the area the completed work supports (section 4, step 4).
6. **Purchased food (RF-84).** A household buys at the settlement or retailer catalogue price; the 1 VU ration anchor stays a production and reference value and is **not** a retail price. A purchase needs a seller's recorded stock (F17 lot) and the currency or barter the seller accepts. If no catalogue price applies, the purchase is **not made** and the missing value is flagged.
7. **Planning margin (RF-85).** The default additional margin is **zero**. The cycle reports the actual surplus or deficit. A household may declare a reserve or planning target; it is a target, not food, and is compared with the physically carried store only.

## 4. The household cycle (in order)
1. **Members and needs.** need = sum of members' ration requirements for the year (a household of four needs 1,460).
2. **Land, stocks and employment.** Land: owned acres plus tenant acres allocated in the plot record. Stocks: the opening store. Employment: positions recorded and open. Anything not recorded is zero.
3. **Assign non-overlapping labor.** Per working member: household tasks, maintenance, field days and paid days within the budget. An assignment that exceeds the budget is rejected for that member.
4. **Production from completed work.** Use §§15–16 and the window worksheet below for timed play. The §13 annual fraction alone is an earlier approximation. Apply the RF-87 peak limit once, then use unchanged F20A yields on supported area only.
5. **Tenant obligations.** Step 1 of section 3 on the tenant acres' harvest only.
6. **Wages and other confirmed resources.** Days worked in a recorded position, inside its days and expiry, at its recorded wage. Days outside earn nothing.
7. **Purchases.** Money (opening money plus wages) buys rations at the applicable price, no more than the seller has.
8. **Allocate food** (rule 4).
9. **Existing consequences.** Each member's allocation spread evenly through the year gives a daily ration; the F20 food counters (Standard: deprived 4, severely deprived 7, critical 21 counted days; Advanced adds the missing fraction) apply unchanged.
10. **Carry forward.** The unallocated food keeps for next year after the 10% carry loss; money left over carries; **unmet food is a shortage, never a debt, and is not added to next year's need**. Production, wages and purchases belong to their own cycle only.

## 5. Acreage basis and the 1.84-acre verification
F20A sizes land by dividing each crop's **share of rations** by that crop's net usable rations per acre: 562.9 net rations an acre for the 60/20/20 diet shares. The 1.84-acre figure used the same weights as **shares of acres** (575.7 net rations, the basis of F22G section 5 and DR-13); that mixed two definitions of the diet weights, and the F20A procedure is the approved sizing, so it governs. Under the verification case's stated assumptions (a household of four, a level 1 earner paid **266 days** at 2 VU, grain at 1.3333 VU a ration, no margin, deficit 1061 rations) F20A sizing gives **1.88 acres**; the acre-share reading gives 1.84. The F22G land value of 144 VU is unchanged (RF-80 is recorded as closed for the procedure; the F22G figure keeps its basis). **That verification case is not feasible under the shared time budget** (RF-86): 266 paid days leave no time for household tasks. It stays as the stated-assumption reproduction.

## 6. Worked results (four persons: two working members, two others; rations a year)
| Case | Description | Production | Tenant gives | Wages VU / bought | Eaten | Unmet | Store carried |
|---|---|---:|---:|---|---:|---:|---:|
| 1 | Owner, 3.0 acres, 40 field days | 1688.6 | 0.0 | 0.0 / 0.0 | 1460.0 | 0.0 | 205.7 |
| 2 | Tenant, 4.0 acres of a 5-acre plot, 50 field days | 2251.5 | 562.9 | 0.0 / 0.0 | 1460.0 | 0.0 | 205.7 |
| 3 | Mixed: 2.2 owned acres, earner 150 paid days at level 1, grain 1.3333 | 1238.3 | 0.0 | 300.0 / 225.0 | 1460.0 | 0.0 | 3.0 |
| 4 | Landless, earner 150 paid days at level 1 | 0.0 | 0.0 | 300.0 / 225.0 | 225.0 | 1235.0 | 0.0 |
| 5 | Landless, no work, no plot | 0.0 | 0.0 | 0.0 / 0.0 | 0.0 | 1460.0 | 0.0 |
| 6 | Owner, poor year (every crop 0.60) | 1013.2 | 0.0 | 0.0 / 0.0 | 1013.2 | 446.8 | 0.0 |
| 7 | No available plots (allocation refused) | 0.0 | 0.0 | 0.0 / 0.0 | 0.0 | 1460.0 | 0.0 |
| 8 | Job expires on day 100 (150 days assigned) | 0.0 | 0.0 | 145.8 / 109.3 | 109.3 | 1350.7 | 0.0 |
| 9 | Owner 3.0 acres, 10 field days (inadequate labor) | 498.0 | 0.0 | 0.0 / 0.0 | 498.0 | 962.0 | 0.0 |
| 10 | Tenant 4.0 acres, crop failure (every crop 0.20) | 450.3 | 112.6 | 0.0 / 0.0 | 337.7 | 1122.3 | 0.0 |
| 10b | Tenant, no field work (no harvest) | 0.0 | 0.0 | 0.0 / 0.0 | 0.0 | 1460.0 | 0.0 |
| 12 | Overlapping assignment (406 days) rejected for one member | 996.0 | 0.0 | 0.0 / 0.0 | 996.0 | 464.0 | 0.0 |

- **Case 2 against 1:** the tenant works 4.0 acres to keep 1688.6 rations, the owner 3.0 acres for the same; the landlord receives 562.9. Case 10b: no harvest, **no payment**. Case 10: 25% of 450.3 is 112.6; the tenant keeps 337.7 and is 1122.3 short.
- **Case 4 and 5:** the landless household cannot feed itself (225.0 of 1,460 with work, 0 without). At 0.154 of a ration a person a day the counters reach deprived on day 4, severely deprived on day 7 and critical on day 21 in Standard (days 5, 9, 25 in Advanced). With no work and no land the thresholds are days 4, 7 and 21. No aid, free food or guaranteed employment exists, so these households do not succeed.
- **Case 7:** a plot request with no record is refused: `no such plot is recorded (default available plots: zero)`.
- **Case 8:** the position ends on day 100, so only 72.9 of 150 assigned days are paid (145.8 VU).
- **Case 11, competing households:** a 5-acre plot: the first household takes 4 acres; a second request for 4 acres is refused (1.00 acres free); the second household may take the remaining 1 acre; a third request is refused (0.00 free). The plot is never allocated twice.
- **Case 13, owned and tenant land together (1.0 owned acre, 2.0 tenant acres):** production 1688.6; the share is taken from the tenant acres' harvest only: 25% of 1125.7 is 281.4 rations, not 25% of the whole harvest.
- **Case 14, seller's stock limits a purchase:** the earner's 300 VU would buy 225 rations, but the seller holds 100, so 100 are bought, 166.7 VU is carried and 1,360 rations stay unmet.
- **Overlap (case 12):** one member assigned field and paid days beyond the 266-day budget is rejected; that member's work is not counted.
- **Explicit distribution:** with 844.3 rations available, a declared split (365, 365, 100, 0) is honored; the equal default gives 211.1 each.
- **Two cycles:** cycle 2 opens with cycle 1's closing store (205.7) and gets only its own production (1688.6); available 1894.4, store carried 390.9. Nothing is counted twice.
- **Reserve target:** case 1 declares a target of 300; the store carried is 205.7, so the target is not met; a target is never food.

Conservation holds in every case (opening store + production - tenant share + purchases = eaten + unallocated), and no store, unmet or money figure is negative.

## 7. Time-budget finding (RF-86)
The affordability analyses (DR-04, DR-26, DR-13) let a level 1 earner be paid for 266 days. F20A leaves a working member 159.6 productive days after the 40% household share. At that limit a level 1 earner is paid 319.2 VU, buying 239.4 rations, and the 266-day figures overstate by 1.67 times. The DR-13 comparison of a farm worker's year with a wage worker's 266 paid days is the same inconsistency: with the same 159.6 days the farm return is **24.2 times** the wage, not 14.5. This was recorded as a blocking finding when found; the affordability calculations were corrected in section 14 (2026-12-09). Section 11 verifies the meaning of 159.6 and the shared budget; section 12 reassesses RF-70.

## 8. Economic integration
Verified unchanged by the tests: the 1 VU ration anchor, wages of 2, 3, 5, 8 and 12 VU, crop yields, the F22G land value (144), the 25% share, construction labor costs, DR-11 rents, equipment and kit values. New data fields the cycle needs: the household record, the settlement plot record, the employment record, and a seller stock record for purchased food (RF-89).

## 9. Findings and remaining dependencies
**Closed by this procedure (verified for divisible rations):** RF-75, RF-76 (availability record), RF-77, RF-79, RF-80, RF-81, RF-82, RF-84, RF-85. **Retained:** RF-70 (closed 2026-12-09 as an accepted design decision; the disparity is a production comparison, not income), RF-83 (narrowed to RF-87 and RF-90), RF-78, RF-22 (since closed by D-P4-03, 2026-12-14) and the other affordability findings. **New:** RF-86 shared time budget against 266 paid days (blocking); RF-87 yield from incomplete labor; RF-88 indivisible units and rounding; RF-89 no settlement food stock record; RF-90 competencies not used by any rule for field work; RF-91 only the annual cycle is defined; RF-92 no priority between households competing for a plot. RF-89 and RF-92 were ruled on 2026-12-13 (section 17). *As first recorded:* the household-production mechanics were **not** complete then, because passing tests showed structure, not that landless, tenant or mixed households were playable. Sections 11 to 17 and the D11 quarter declaration later settled the procedural dependencies; the Proposed status and playtest requirement remain.

## 10. Approval questions
1. ~~Confirm the labor-supported-area reading in step 4 (RF-87).~~ **Approved 2026-12-09; see section 13.**
2. **RF-88 decided by owner, 2026-12-12.** For indivisible food or tenant shares, add the previous fractional balance to the exact share due between the same parties for the same unit. Transfer whole units and carry the remaining fraction forward. Record both parties, unit, opening balance, share due, actual delivery and closing balance. Only delivered units enter the recipient’s available food. Deduct them from the giver once. A balance is never stock. Keep divisible amounts exact.

   For example, at 25% of 11 indivisible units the tenant owes 2.75. Deliver 2 and carry 0.75. At the next harvest of 9 units the same parties add 2.25 to 0.75, deliver 3 and clear the balance. The recipient receives 5 of 20 units in total. No other household inherits the fraction.
3. ~~Whether a household's 40% household share is per working member (F20A) or per household~~ **Decided 2026-12-09 (RF-93): per working member, as F20A states; see section 11 (household work basis).**
4. A recorded stock of food for sale in settlements (RF-89). **Ruled 2026-12-13 (D10); see section 17.**
5. ~~Whether competencies G-011 to G-018 should affect field labor (RF-90)~~ **Decided 2026-12-09: only in GM-adjudicated agricultural tasks; see section 13.**

## 11. Shared annual labor budget (RF-86, verified 2026-12-09)
Proposed procedure and verification only; F20A is unchanged and no value, wage, yield or acreage was altered. 

**Meaning of 159.6.** F20A section 1 gives a working member about 266 usable worker-days a year, about 40% (106.4) to household work, and about 160 productive worker-days (159.6) for everything else. 159.6 is what is left for all productive work (field, paid, crafting, construction, livestock, trade). It is not a seasonal limit and not a paid-work allowance. The seasonal limit is separate: 39.8 field-days in each of three growing quarters (119.4 a year at most). F20A does not define paid-work days at all.

**Shared budget rule (already executed by the ten-step cycle).** Each working member has 266 days. Household work (106.4 a member) and the household's 60 maintenance days are charged first; field days, paid days and any other labor draw from the remainder; no member's total exceeds 266 and no day is counted twice. Wage income exists only for paid days actually assigned inside the budget (and the GM's availability record, section 3 and RF-76). Field production is the yield of the area completed field days support.

**Three separate quantities.**
- **A. Food-based acreage.** F20A ration-share sizing (562.9 net rations an acre) is unchanged. For a household of four (1,460 rations) it is 2.59 acres with no purchases, 2.17 acres if one earner is paid 159.6 days (239 rations bought), and 1.88 acres only if the earner is paid 266 days (399 rations bought).
- **B. Agricultural labor.** F20A defines it: field worker-days an acre of 7.0 (grain), 23.8 (potatoes) and 14.8 (beans), 11.30 on the 60/20/20 ration split. That is 21.2 field-days for 1.88 acres and 29.3 for 2.59 acres. Acreage can therefore be converted to field days with no new conversion. Not defined: yield from incomplete labor (RF-87), competency effects (RF-90), and whether household work is charged per worker or per household (RF-93).
- **C. Available household labor.** Each worker's own 266 days, less household work, with the seasonal field limit and condition multipliers (1.25 / 1.00 / 0.60 / 0.20). Nobody is invented.

**The 1.88-acre example is not executable as stated.** Paying the earner 266 days, charging two members' household work (212.8) and 60 maintenance days and 21.3 field days requires 560.1 days against 532 available (28.1 short), even if the other worker carried all the household work. The earlier conditional table (106.4 "remaining employment", 425.6 combined, 159.6 excess) is **not supported**: 106.4 is household work, not remaining paid employment, and 159.6 is productive days after household work, not agricultural labor. Source-based: one worker paid 266 days plus 21.2 field days is 287.2 days, 21.2 over the budget (127.6 over with household work).

**Five scenarios** (four persons, two working members; level 1 wage 2 VU; grain 1.3333 VU a ration):
1. One worker paid 266 days: no field time exists, household work (106.4) is left undone, wage 532 VU. Whole household, both paid: 259.2 paid days (159.6 and 99.6 after 60 maintenance), 518.4 VU, 388.8 rations, deficit 1,071, no production.
2. Full agricultural commitment, no paid jobs assumed: 2.59 acres, 29.3 field days, production 1,460, surplus 0, 229.9 days unallocated. One worker alone: field work for 1.88 acres is 21.2 days, leaving 138.4 days (78.4 after maintenance).
3. Mixed, non-overlapping: A paid 159.6 days (319.2 VU, 239.4 rations); B farms 2.17 acres (24.5 field days); production 1,220.6; 75.1 days unallocated; surplus 0. One worker doing both, 1.88 acres: paid 78.4 days, wages 156.7, food 1,176, deficit 284; 2.59 acres: paid 70.3 days, surplus 103.
4. Three workers, five persons (1,825 rations): A and B paid 159.6 days each (638.4 VU), C farms 2.39 acres (27.0 field days), 72.6 days unallocated.
5. Seasonal limit: six tenant acres, one farmer: 67.8 field days needed against 119.3 a year, peak quarter 4.87 days an acre against 39.8, so one farmer can work at most 8.17 acres by season (8.81 by annual budget). Production 3,377, tenant obligation 844.

**Answers.** 1.88 acres is a correct food requirement only under the unsupported assumption of 266 paid days; with 159.6 paid days it is 2.17 acres and with 1.88 acres the household is short 162 rations. It is feasible for one worker as farmer, is not feasible with 266 paid days, and is feasible alongside paid work only at 159.6 paid days or fewer. Multiple workers make it feasible provided each keeps their own budget. Executing the cycle needs no missing mechanic beyond RF-76 (GM availability record, implemented), RF-87, RF-90 and RF-93. The acreage, wages and yields were not changed.

**Household work basis (RF-93, approved 2026-12-09).** The 40% household-work share is applied **per working member** to that member's own 266 days (106.4 days), as F20A states. A household's capacity is the sum of independent member budgets (two members: 532 available, 212.8 household work, 319.2 productive; three: 798, 319.2, 478.8). The 40% is never applied a second time to a household total, and a day charged to household work cannot also be field or paid time. Preserved: 266 and 159.6 under the stated assumptions. No value changed. *As first recorded,* RF-86 stayed blocking until the shared labor model was executable end to end; section 14 and the D11 quarter declaration supersede that status.

## 12. RF-70 reassessment against the corrected time basis (2026-12-09)
Comparable measures (level 1 wage 2 VU a day, grain 1.3333 VU a ration, 25% landlord share, ration-share mix, 11.30 field days an acre): net rations per field day 49.8 (24.9 times the wage for the same day); tenant keeps 37.3 (18.7 times); landlord receives 12.4 (6.2 times). Same-budget year (159.6 days): owner farm net 5,943 against a 319.2 VU wage budget is 18.6 times; tenant 4,457 is 14.0 times. The earlier 14.5 times compared net output of 159.6 field days with 266 paid days (different periods); equal-days comparison is **24.2 to 24.9 times**. So correcting the time basis materially changes the ratio and **does not remove the disparity**; the cause is still unresolved because F20A does not allocate net product among labor, land, tools, capital and risk, and the price of marketable surplus is undefined. RF-70 was then **accepted 2026-12-09 as an economic design decision (Option A)**: the ratios are a production comparison, not an income comparison (F20A 9a, F20B 1); nothing is rescaled.

## 13. Partial labor and competencies (RF-87 and RF-90, approved 2026-12-09)
No yield, field-day figure, wage, price or capacity value is altered.

**Labor-supported-area rule (RF-87).** Agricultural production is limited to the acreage the completed field labor supports. Supported fraction = the least of 1, completed field-days divided by required field-days (F20A: 11.30 an acre on the 60/20/20 split), and 39.8 field-days a field worker divided by the peak-quarter requirement. Production is the unchanged F20A net yield of the supported acreage (562.9 net rations an acre on the ration-share mix, condition multipliers as declared). Yield per acre is **not** reduced a second time: incomplete labor reduces area, never yield per supported acre.
- **Worked example.** 2.59 acres need 29.3 field-days. With half completed (14.7 days) the supported fraction is 0.500, supported area 1.30 acres, production 730 rations against 1,460; a quarter of the labor supports 0.65 acres (365); no labor, no production. Ten acres, one farmer: 113.0 days required, but the peak-quarter capacity supports only 0.817 (8.17 acres, 4,598 rations); with two farmers all 10 acres are supported (5,629).
- **Rounding.** Supported acres are shown to 0.01 acre and production to 0.1 ration. Nothing is rounded inside the calculation; the cycle's existing rounding-down of food quantities is unchanged.
- **One day, one use.** A day assigned to one plot is not available to another plot, and a day assigned to a paid position is not a field day; a member whose assignments plus household work exceed 266 days is rejected for that member (a member assigned 150 field and 100 paid days is rejected and none of those days counts).
- **Seasonal precedence.** The annual example above cannot establish timely work. Apply D-94A in §16. Its examples take precedence when the same total days fall in different quarters.

**Competencies (RF-90).** Competencies G-011 to G-018, DZ-G-011 to DZ-G-014 and G-199 apply to GM-adjudicated agricultural tasks only (a specific difficult task, such as treating a blight or diagnosing soil), resolved with the existing competency mechanics and common I to V rubric. They give no automatic yield bonus, labor-speed multiplier, acreage increase or penalty, and the F20A reference production, field-day figures and this procedure stay competency-neutral.

## 14. Affordability on the shared labor budget (RF-86 correction, 2026-12-09)
No wage, yield, price, acreage productivity, annual labor budget, household-work percentage, land value, landlord share or construction cost was changed. The correction replaces the 266 paid days that earlier affordability tables allowed with the budget F20A already fixes.

**Rule.** For each working member, paid days + field days + other productive days <= **159.6** (266 usable days less 106.4 household work, charged once per member, RF-93). The household's 60 maintenance days are other productive days. No day is counted twice. Paid days exist only as the GM's employment record allows (default zero, section 2); the 159.6 is a ceiling, not a wage entitlement, and never proof that work exists.

**Root cause.** The affordability tools read the 266 usable days as the paid-day maximum, although 106.4 of them go to household work before any paid or field work. The same overstated figure (1.67 times) sat under the DR-04 grid, the F20B results, the F22G affordability table, the household production examples and the F20C worked examples.

**Tables corrected** (each now uses 159.6 paid days at most): DR-04 analysis; F20B sections 3 and 4; F22G affordability table and findings RF-59 and RF-60; household production examples A to E; F20C B1 and B2 figures; F22B lease validation shares and the F22G rent share (0.28 of productive days for the reference house rent). Level 1 earnings are 319.2 VU (not 532), 239.4 rations a year at grain 1.3333 VU; one level 1 earner covers 16.4% of a household of four's grain (27.3% at 266 days); a level 1 worker cannot feed even one person from paid work (152.5%); the closing acreage for the verification case is 2.17 (ration share; 2.12 acre share), not 1.88. Not changed, and why: the RF-70 comparison (section 12, a separate finding); a workshop's productive value in F22G (a station staffed by workers, not one worker's household budget).

**Eight scenarios** (four persons, level 1 wage 2 VU, grain 1.3333 VU, 25% tenant share in kind; days placed in quarters illustratively; employment records are illustrations, the default is zero):

| Scenario | Persons | Workers | Productive days each | Paid | Field | Other | Allocated | Acres available / cultivated | Supported production | Wage VU | Food needed | Produced (net of tenant share) | Purchased | Surplus or deficit |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| 1 one-worker paid-only household | 4 | 1 | 159.6 | 99.6 | 0.0 | 60.0 | 159.6 | 0.00 / 0.00 | 0.0 | 199.2 | 1460.0 | 0.0 | 149.4 | -1310.6 |
| 2 two-worker paid-only household | 4 | 2 | 159.6 | 259.2 | 0.0 | 60.0 | 319.2 | 0.00 / 0.00 | 0.0 | 518.4 | 1460.0 | 0.0 | 388.8 | -1071.2 |
| 3 farming-only household | 4 | 2 | 159.6 | 0.0 | 29.3 | 60.0 | 89.3 | 2.59 / 2.59 | 1460.0 | 0.0 | 1460.0 | 1460.0 | 0.0 | 0.0 |
| 4 mixed paid employment and farming | 4 | 2 | 159.6 | 159.6 | 24.5 | 60.0 | 244.1 | 2.17 / 2.17 | 1220.6 | 319.2 | 1460.0 | 1220.6 | 239.4 | 0.0 |
| 5 tenant farming household | 4 | 2 | 159.6 | 0.0 | 39.1 | 60.0 | 99.1 | 3.46 / 3.46 | 1946.7 | 0.0 | 1460.0 | 1460.0 | 0.0 | 0.0 |
| 6 household with insufficient available acreage | 4 | 2 | 159.6 | 0.0 | 17.0 | 60.0 | 77.0 | 1.50 / 1.50 | 844.3 | 0.0 | 1460.0 | 844.3 | 0.0 | -615.7 |
| 7 household with insufficient paid employment | 4 | 2 | 159.6 | 60.0 | 0.0 | 60.0 | 120.0 | 0.00 / 0.00 | 0.0 | 120.0 | 1460.0 | 0.0 | 90.0 | -1370.0 |
| 8 household with partially completed agricultural labor | 4 | 2 | 159.6 | 0.0 | 14.7 | 60.0 | 74.7 | 2.59 / 2.59 | 730.0 | 0.0 | 1460.0 | 730.0 | 0.0 | -730.0 |

Reading the rows: 1 and 2 are paid-only (maintenance comes out of the same 159.6, so one worker is paid 99.6 days); 3 farms 2.59 acres (29.3 field-days) and needs no purchase; 4 pays one worker 159.6 days and farms 2.17 acres; 5 needs 3.46 acres so the household keeps 1,460 after delivering 486.7 (supported production is the whole harvest, 1,946.7); 6 has 1.50 acres of the 2.59 needed (deficit 615.7, spare days unallocated, no employment recorded); 7 has 60 recorded paid days (deficit 1,370); 8 completes half the field work, supports 1.30 of 2.59 acres (RF-87) and produces 730. The food-required acreage (2.59 acres for 1,460 rations) and the labor-supported acreage (what completed days support) stay separate quantities; yields were not adjusted to make any household break even. Scenarios 1, 2, 6, 7 and 8 end in deficit, which is the result of the approved values; no scenario assumes unrecorded employment.

**RF-70 effect (accepted 2026-12-09 as a design decision).** Equal-day ratios stay 24.9 times (owner) and 18.7 times (tenant); the correction removes the period mismatch that produced the earlier 14.5 and 10.9 times (159.6 field-days against 266 paid days) but does not remove the disparity, which is accepted as consistent with the subsistence economy; the ratios are a production comparison, not income (F20A 9a).

## 15. Quarterly labor ledger (RF-94, 2026-12-09)
**Ledger.** One row per worker and quarter: the quarter ceiling (39.78, F20A's about 40 field-days; there is no 39.9 convention), paid days, field days, other productive days, the plot the field days serve, field work completed and field work remaining for that quarter. Check each line: no quarter exceeds 39.78 days; field days are zero in winter and at most 39.78 in a growing quarter (39.8 displayed); a worker's annual total is the sum of the quarters plus the residual line and at most 159.6; the **residual line** displays the 0.48 day (159.6 less four quarters of 39.78) that the quarter figure does not reach; it can hold paid or other productive days but no field days, is neither discarded nor added to capacity, and no rounding convention is created; household work is charged once (106.4); a declared annual total must equal the quarter sum plus the separate productive residual used; days cannot be assigned to two activities (the sum is the test); unused days do not carry between quarters; production above what the completed labor supports is refused.

**Seasonal requirements established by F20A.** Winter has no field work; spring plants and tends, summer tends and harvests grain, autumn harvests potatoes and beans (F20A 1); about 40 (39.8) field-days a member in each growing quarter; field days by crop (F20A 2) and the plant, tend and harvest shares. These give four **requirement windows**: planting (second quarter), tending (second and third quarters together; F20A states no split between them), grain harvest (third quarter), potato and bean harvest (fourth quarter). For 2.59 acres they are 8.80, 7.67, 5.61 and 7.24 field-days (29.3 in all). Winter has no window.

**Not defined (stated, not invented).** S1 deadlines inside a window and any penalty for missing one; S2 the effect of a missed window on the crop beyond the supported-area rule; S3 crop planting and harvest dates within a quarter; S4 how paid, maintenance and other days spread over quarters; S5 the difference between four quarters of 39.78 (159.12) and 159.6, shown as the 0.48 residual; S7 the seasonal allocation of tending between spring and summer (F20A gives no split, none is introduced); S6 whether unused days carry (the ledger allows no carry). None of these was assigned a value. **Later ruling:** for play, the [quarter declaration under D11](#seasonal-labor-timing-rf-94-d11) supplies the allocation (S4 and S7); no fixed split exists.

## 16. Seasonal labor decisions (D-94A, D-94B, D-94C; 2026-12-09)
**D-94A (approved with qualifications).** Field labor counts in the quarter in which it is performed. Labor completed in a later quarter does not satisfy an earlier requirement. Supported area is the least completion across the **established** windows above (a window needs a requirement F20A fixes; quarters with no requirement never reduce it), limited by the peak-quarter field capacity (RF-87). The RF-87 rule is preserved: supported acres limit production, yield per supported acre is unchanged, and no yield penalty is added for acreage the fraction excludes. No equal quarterly requirement, crop calendar, seasonal multiplier or new labor requirement was created. The ledger records field days by quarter and by activity (planting, tending, harvest). Each ledger row is credited only to a window of its own activity whose quarters include the quarter performed; days beyond a window's requirement or outside its quarters credit nothing. A household that gives only annual field-day totals cannot show timely completion; the ledger is the procedure that supplies the credited days to the ten-step cycle (the cycle's annual-only input is retained as the earlier approximation and is not changed here).

| Case (2.59 acres, 29.3 required field-days) | Supported fraction (D-94A) | Annual rule would give | Late days the annual rule would credit |
|---|---:|---:|---:|
| on time | 1.000 | 1.000 | 0.00 |
| half of every window on time | 0.500 | 0.500 | 0.00 |
| half planted and tended, grain harvest over-done, half of the autumn harvest | 0.500 | 0.698 | 3.00 |
| all work done late (autumn harvest days only) | 0.000 | 1.000 | 22.08 |
| planting done in the fourth quarter instead of the second | 0.000 | 1.000 | 8.80 |

The annual rule never gives less than the window rule. Where they differ, the difference is the late credit, which D-94A removes.

**D-94B (not approved, 2026-12-09).** F20A does not establish an equal spring and summer split of tending, and none, 50/50 or any other percentage, is introduced. No fixed split was added; the player's quarterly declaration under D11 supplies the allocation (S7). D-94A does not depend on it, because tending is one two-quarter window. Report actual days in each quarter. A peak example based on an assumed equal split cannot settle a disputed peak requirement.

**D-94C (not approved as a convention, 2026-12-09).** Kept as established: 159.6 annual productive days, about 40 (39.78, shown 39.8) field-days in a growing quarter, no carry of unused days. 39.9 days a quarter is not canonical and is removed; no rounding convention is created. A quarter holds at most 39.78 days, the 0.48 residual is displayed and reconciled as its own line, and quarterly allocations never exceed a worker's annual 159.6.

**RF-94 is closed for play** by the [D11 quarter declaration](#seasonal-labor-timing-rf-94-d11). S1, S2, S3, S5 and S6 add no rule: there are no sub-quarter deadlines, no extra penalty, no crop calendar and no carried days.

### 16a. Seasonal worksheet for the ten-step household cycle

Use the F20A Agriculture calendar wherever the production procedure applies. The F20D household settlement below is stated for the Blackbox reference Dead Zone profile. A season closes when the campaign calendar exits that quarter. No additional date inside the quarter is imposed.

**First, reserve time.** Use one row per worker per quarter, sharing the same dates with settlement projects and paid work. Start with 266 usable days less 106.4 household days per worker. Allocate the household's 60 maintenance days once across workers inside the remaining budget. Include qualifying home maintenance there. Do not charge it a second time. Record other settlement work, care, construction and wage commitments against the same available days. Reassign a conflict before crediting work. An absent worker or an unfilled position supplies no labor.

| Worker / quarter | Maintenance | Paid | Other incl. settlement | Plot / activity | Field days | Total used / 39.78 | Free |
|---|---:|---:|---:|---|---:|---:|---:|
| ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |

Keep a separate annual line for up to 0.48 paid or other nonfield productive days. Four full rows plus that line give 159.6. There is no field carry. Workers may cover shortages from real uncommitted capacity in the correct window, subject to access and §13. Credit each person's time once.

**Then, record each plot.** Name the crop, authorized area, method, tenant terms and required days. Use F20A §§2–4 for crop totals, method and regional conditions. Crop diet shares are ration shares. Use documented activity requirements. A crop's annual days alone cannot supply missing activity shares.

| Activity | Creditable window | Close | Required | Timely completed | Short | Fraction |
|---|---|---|---:|---:|---:|---:|
| Plant | Q2 spring | end Q2 | ___ | ___ | ___ | ___ |
| Tend | Q2 spring + Q3 summer combined | end Q3 | ___ | ___ + ___ | ___ | ___ |
| Harvest grain | Q3 summer | end Q3 | ___ | ___ | ___ | ___ |
| Harvest potatoes and beans | Q4 autumn | end Q4 | ___ | ___ | ___ | ___ |

Q1 winter has zero field days. At each close sum only matching activity and plot entries in the stated window. Cap credit at the requirement. Time actually spent late still consumes labor but earns no retroactive credit. For each applicable positive requirement divide credited by required. Omit inapplicable windows. An unknown required value is not an inapplicable window. Take the smallest applicable fraction, capped at one and by the established RF-87 peak capacity fraction. If a missing requirement or peak assumption could change the result, leave that result pending. Do not use the annual average or an equal tending split to fill a gap.

**Check by hand.** With the §15 example and sufficient peak capacity, spring planting of 4.40 against 8.80 and all other windows met supports half of the planned area. Another 4.40 of planting in summer changes nothing. A worker already committed to 35 paid days and 2 maintenance days in spring can supply only 2.78 more days that quarter. The other 1.62 of that 4.40 needs another eligible worker or a real reassignment before spring closes. The displayed window requirements total 29.32, shown as 29.3. Keep the original precision for settlement.

**Close the ledger.** Record actual harvest against the plot. Apply supported area and the declared crop condition once. Ordinary seed and storage deductions are already in net yields. Record the tenant share on tenant harvest only, carrying indivisible fractions under RF-88. Count only delivered stock. Reconcile harvest entries against the annual total rather than adding production again. Post actual wages and supported purchases, allocate food and use F20 for unmet needs. Apply the 10% carry loss only to unallocated stores carried forward. Do not post forecast food, turn shortages into debt or count annual allocations again during daily play.

### Seasonal continuation sheet · D-94A and F20D

Use one worker line per quarter across the whole household and settlement. Link each field entry to the existing plot and activity record. A paid assignment on another holding occupies the same worker’s time once. Preserve the annual household provision and the quarterly ceilings in §16.

| Worker and quarter | Paid days | Other productive days | Field days by plot | Total unique days | Remaining quarterly capacity |
|---|---|---|---|---|---|
| | | | | | |

| Plot and crop | Requirement source and window | Timely days / required | Supported area | Actual net harvest | Tenant share due and prior fraction | Delivered units and balance carried |
|---|---|---|---|---|---|---|
| | | | | | | |

**Carry example under RF-88.** For the same obligation and parties, a prior 0.6 unit plus 1.7 newly owed gives 2.3. If two whole units are delivered, debit two from the payer and credit two to the recipient. Carry 0.3. If nothing has been delivered, the recipient has no new food. These example amounts do not set a share rate.

Check a crop’s requirements before applying the supported-area calculation. If a packet count is known but viable quantity or area per viable quantity is missing, record the packets and the missing reference separately. Annual worker-days alone cannot supply a planting fraction. Keep unresolved area out of promised deliveries and post actual harvest only once under the closing procedure.

## 17. Author rulings (2026-12-13)

### RF-89 seller stock (D10)

Before a food sale, the GM records what the seller holds: item, unit, quantity and date. Only recorded stock can be sold. Each sale reduces the record. No record means no stock for sale until the GM makes one.

### RF-92 competing claims (D10)

1. The GM names the authority that allocates the plot (landlord or settlement body).
2. Each claimant states the acreage wanted.
3. The authority decides in the fiction and the GM records holder, acreage, conditions and date. No claim has automatic priority.
4. Acreage with no recorded decision stays unoccupied.

### Seasonal labor timing, RF-94 (D11)

Before each quarter starts, the player declares the days each activity takes in that quarter. The declared days must fit the existing quarterly ceiling, and D-94A still applies. Missed windows have their existing consequences; there is no new penalty. No fixed spring and summer split is introduced.

### Status of values

The values in this file flagged for review remain provisional playtest values (D10).
