# Campaign Profiles — Rules Reference

```
Aid: Campaign Profiles reference | Kind: reference sheet
Audience: Shared
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-097#campaign-profiles (CF-027, CF-032, CF-041, CF-044; Approved) — [Campaign Profiles](../../../Rules%20and%20Mechanics/Campaign%20Profiles.md)
Modules required: none (configuration framework; Part F transitions are optional and need more than one profile, F24-TRANS). Excluded when module disabled: Part F only
Status classes shown: Approved
This aid is derived. It is not rules authority.
```

## A. Purpose (CAN-097#campaign-profiles)
A **campaign profile** is a named, configurable set of parameter values a campaign supplies to the Foundation's rules. The Foundation defines formulas, relationships, procedures and constraints. Where a rule needs a setting-dependent value (time period, technology, economy, scale) the table row shows a **profile slot** (`PS-nnn`) and the campaign profile supplies the value (CF-027, OQ-11).

## B. Rules for using profiles (CAN-097#rules-for-using-profiles)
1. A campaign uses **one or several** profiles; no required number, names or order; a derived game need not use three.
2. A profile gives a value for every slot the campaign actually uses; a rule never used may leave its slots undefined.
3. The GM records which profile applies to a region, scene, group or period. The Foundation does not otherwise define how or when a campaign changes profile.
4. The Foundation supplies **no default values** for slots. The source game's values are in the archived Blackbox reference configuration (historical reference, optional deliberate adoption).
5. Changing a slot value is campaign configuration, not a change to the Foundation; formulas and procedures stay as written.
6. **Optional descriptive labels (CF-041).** "market", "disrupted-market", "no-market" (and the Blackbox profiles Core, Signal Lost, Dead Zone as examples) are optional descriptions of economic behavior, not profile categories. A campaign need not define any; a profile may match one, several or none; a provision whose behavior no profile has is simply unused.

## C. Independent configuration domains (CAN-097#independent-configuration-domains-cf-044)
Each domain is selected independently; none is mandatory; none is inferred from another; the list adds no parameter.
| Domain | Existing parameters it holds | Used in |
|---|---|---|
| Character creation | occupational allocation scheme (primary share and distribution, number and size of secondary shares, always totaling the occupational points); personal competency budget; other creation budgets (PS-045 to PS-048) | Character Creation |
| Training capacity | training slot base; CDR threshold bonuses of CCDD-12 | Advancement and Training; Character Creation |
| Technology and supply | availability codes of each catalogue record per availability context; construction method factor; equipment catalogue and recipes | Inventory Rules (F17D), Construction, Crafting |
| Currency and value | currency or value unit, wages, prices, starting funds | Economics and Trade; Property and Facilities |
| Local economic condition | whether a market functions, is disrupted (F18C market state) or is run by barter, labor or custody | Economics and Trade |
| Chronology and transitions | one or more campaign calendars (any number or shape); optional dates; optional proportional conversion for materially longer or shorter months or years (Foundation supplies none); any explicitly authorized mechanical-duration override (none by default, never implied by a calendar); optional regional indicators named by the campaign; optional transitions with written conditions and reversibility | Time and Actions; World Simulation ([B2-21](B2-21-World-Simulation.md)); Game Foundations |
| Settlement and faction administration | review interval for settlements, factions and property, by campaign requirements and in-game elapsed time; optional population-to-labor conversion (Foundation supplies none) | Construction; Factions and Followers |

**Rules of use**
1. **Independence:** an economic condition never fixes a competency budget, a training capacity or a technology level; creation configuration, construction method, availability context and local economic condition do not determine one another.
2. **Scope:** a selection may attach to a profile, region, market, project, character or scene as recorded. One setting may contain several local economic conditions at once. A single profile is always sufficient.
3. **Availability contexts:** an availability record (F17D) holds one code per context the campaign defines, in the declared order; one context or any number. See Catalogue Interfaces.
4. **Bundling is optional;** the Blackbox reference bundles are the source game's bundles.
5. **Constants are not configuration:** the D100 primary resolution procedure (attribute, skill, attack, opposed checks; targets bounded 1 to 99); the approved D20 procedures (harm, initiative, chance rolls, random tables, optional circumstances); D100 and D20 the only universally required dice (elected modules may require additional approved dice); attribute derivations; competency cost M(L) and CDR formulas; construction hours formula (baseline hours × method factor × site factor, rounded once); lease, rent and value formulas; the F18C state procedure. Only the parameters above and the profile-slot values below are supplied by a campaign.
6. A rule naming an allocation scheme, budget, capacity, factor, availability context or economic condition means the campaign's selection; one naming Core, Signal Lost or Dead Zone states the source game's bundle as reference data.

## D. Currency and economic configuration (CAN-097#currency-and-economic-configuration-cf-032)
Currency names, units, economic configuration values and starting-wealth values are configurable game-specific content. The active rules write the base value unit as **VU** (the source game's BVU is Blackbox-specific, not a Foundation requirement). A campaign defines its own currency or value unit, or several. Quantities in VU, dollars or other source-game units elsewhere in the rules are the source game's configuration values, preserved as reference data. Pricing mechanics and relationships (price from the campaign's catalogue, rounding, exchange, labor valuation as a ratio to the profile's anchor) are unchanged.

## E. Price configuration (CAN-097#price-configuration)
In the Inventory Rules equipment tables the price cell of each row is a profile slot supplying a price or price range in the campaign's own currency (CF-033).

## F. Optional profile transitions (CAN-097#optional-profile-transitions-cf-032)
Optional. A single-profile game ignores them. Where more than one profile is defined, the campaign writes its conditions in advance, states reversibility, and follows World Simulation U19-08 ([B2-21 Part M](B2-21-World-Simulation.md)). Meeting conditions makes a transition possible; the GM decides. Characters, assets, debts, projects and history carry over. The source game's forward-only order, chronology and regional thresholds are its own configuration (archived). A transition is never required.

## G. Profile-slot tables (CAN-097#profile-slot-tables) — index only
Each table keeps its original structure with era-specific columns replaced by a single profile-slot column. This aid lists where each slot table lives; it supplies **no slot values** (the Foundation supplies none). Anchors CAN-097#pt-01 … #pt-27.
| Slot table | Owning section | Each slot supplies |
|---|---|---|
| PT-01 | Advancement and Training, Source table 2: Occupational career examples | value |
| PT-02 | Advancement and Training, Source table 1: Transitional Skill Deficit System | trained, unfamiliar |
| PT-03 | Character Creation, Creation budgets at a glance | value |
| PT-04 | Construction, Exact price lookup for §9 | Exact BVU per unit; per unit |
| PT-05 | Construction, 2. Forms, trade units and packages | BVU per unit; Availability |
| PT-06 | Construction, 6.5b Generic size classes | base hours; hours (scale, crew max. |
| PT-07 | Construction, 6.5a Source authority and generic size-class reconciliation | percent of generic; value |
| PT-08 | Construction, 6.4a Infrastructure rates | hours; severe site |
| PT-09 | Construction, 6.4 Infrastructure without floor area | Example hours; Mixed-crew BVU |
| PT-10 | Construction, 6.3 Era mechanization | hours; mixed-crew BVU; all-specialist BVU; elapsed days at max crew |
| PT-11 | Inventory Rules, Looking up a kit when the supporting EQ table has no row | product rows and overlay keys; legacy rows |
| PT-12 | Occupations, Family index | value |
| PT-13 | Property and Facilities, 4. Valuation and rental reference | labor value $; rent $/yr; rent with materials sensitivity; labor value BVU; rent BVU/yr; with materials sensitivity; rent in level III worker-days (share of usable days |
| PT-14 | Property and Facilities, 3. Wages used | $ per day; BVU per day; blended $; blended BVU |
| PT-15 | Property and Facilities, 2. The three procedures | value |
| PT-16 | Inventory Rules equipment table (original line 1208) | availability (three-part code in the source game); other cells of the row unchanged |
| PT-17 | Inventory Rules equipment table (original line 1227) | availability (three-part code in the source game); other cells of the row unchanged |
| PT-18 | Inventory Rules equipment table (original line 1244) | availability (three-part code in the source game); other cells of the row unchanged |
| PT-19 | Inventory Rules equipment table (original line 1256) | availability (three-part code in the source game); other cells of the row unchanged |
| PT-20 | Inventory Rules equipment table (original line 1281) | availability (three-part code in the source game); other cells of the row unchanged |
| PT-21 | Inventory Rules equipment table (original line 1300) | availability (three-part code in the source game); other cells of the row unchanged |
| PT-22 | Inventory Rules equipment table (original line 1329) | availability (three-part code in the source game); other cells of the row unchanged |
| PT-23 | Inventory Rules equipment table (original line 1343) | availability (three-part code in the source game); other cells of the row unchanged |
| PT-24 | Inventory Rules equipment table (original line 1361) | availability (three-part code in the source game); other cells of the row unchanged |
| PT-25 | Inventory Rules equipment table (original line 1378) | availability (three-part code in the source game); other cells of the row unchanged |
| PT-26 | Inventory Rules equipment table (original line 1394) | availability (three-part code in the source game); other cells of the row unchanged |
| PT-27 | Inventory Rules equipment table (original line 1430) | availability (three-part code in the source game); other cells of the row unchanged |

## H. Status of the conversion (CAN-097#status-of-the-conversion-updated-2026-12-23-cf-044; updated 2026-12-23, CF-044)
Rules prose of the listed active documents states parameters as campaign selections and names source-game values as Blackbox reference values (CF-036, CF-041 to CF-044). Remaining mentions of Core, Signal Lost or Dead Zone are provenance, cross-game discussion or quoted text. Per-profile values in the rules are the source game's reference configuration, **not Foundation defaults** (CF-027, CF-032).

**Excluded from this aid:** no section excluded; the slot tables are indexed rather than reproduced (they hold no values in the source).
