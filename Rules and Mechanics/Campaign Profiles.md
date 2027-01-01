# Campaign Profiles

## Purpose

A **campaign profile** is a named, configurable set of parameter values that a campaign supplies to the Foundation's rules. The Foundation defines formulas, relationships, procedures and constraints. Where a rule needs a value that depends on the campaign's setting (time period, technology, economy, scale), the table row shows a **profile slot** (`PS-nnn`) instead of a value, and the campaign profile supplies the value. This implements owner decision CF-027 (OQ-11).

## Rules for using profiles

1. A campaign uses **one or several** profiles. There is no required number, no required names and no required order; a derived game is not required to use three.
2. A profile gives a value for every slot the campaign actually uses. A campaign that never uses a rule may leave that rule's slots undefined.
3. The Game Master records which profile applies to a given region, scene, group or period. Foundation rules do not otherwise define how or when a campaign changes profile.
4. The Foundation supplies **no default values** for slots. The values for the source game are held in the archived [Blackbox reference configuration](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Era%20Profile%20Configuration.md), for historical reference and optional deliberate adoption.
5. Changing a slot's value is a campaign configuration, not a change to the Foundation. Formulas and procedures in the rules stay as written.
6. **Optional descriptive labels (CF-041).** Some rules describe a provision as applying to a profile that is "market", "disrupted-market" or "no-market" (or name the Blackbox reference profiles Core, Signal Lost and Dead Zone as examples). These are optional descriptions of economic behavior, not campaign-profile categories. A campaign need not define any of them; a profile may match one description, several or none, and a provision whose described behavior no profile has is simply unused.

## Independent configuration domains (CF-044)

A campaign profile (above) is a **named bundle** of choices. The Foundation's configurable parameters belong to separate **configuration domains**, and each domain is selected independently. No domain is mandatory, no domain's value is inferred from another, and no list below adds a parameter: each row names parameters that already exist in the rules.

| Domain | Existing parameters it holds | Where they are used |
|---|---|---|
| Character creation | occupational allocation scheme (primary share and primary distribution, number and size of secondary shares, always totaling the occupational points); personal competency budget; the other creation budgets (PS-045 to PS-048) | [Character Creation](Character%20Creation.md) |
| Training capacity | training slot base and the CDR threshold bonuses of CCDD-12 | [Advancement and Training](Advancement%20and%20Training.md), [Character Creation](Character%20Creation.md) |
| Technology and supply | availability codes of each catalogue record, per availability context; construction method factor; equipment catalogue and recipes | [Inventory Rules](Inventory%20Rules.md) (F17D), [Construction](Construction.md), [Crafting](Crafting.md) |
| Currency and value | currency or value unit, wages, prices, starting funds | [Economics and Trade](Economics%20and%20Trade.md), [Property and Facilities](Property%20and%20Facilities.md) |
| Local economic condition | whether a market functions, is disrupted (F18C market state) or is run by barter, labor or custody | [Economics and Trade](Economics%20and%20Trade.md) |
| Chronology and transitions | one or more campaign calendars, without limit of number or shape ([template](../Templates/CAMPAIGN-CALENDAR-CONFIGURATION.md)), and optional dates; an optional proportional conversion for materially longer or shorter months or years (the Foundation supplies none); any explicitly authorized mechanical-duration override (none by default, and never implied by a calendar); optional regional indicators, named by the campaign; optional transitions, with their written conditions and whether they can be reversed | [Time and Actions](Time%20and%20Actions.md), [World Simulation](World%20Simulation.md), [Game Foundations](Game%20Foundations.md) |
| Settlement and faction administration | review interval for settlements, factions and property, by campaign requirements and in-game elapsed time; an optional population-to-labor conversion (the Foundation supplies none) | [Construction](Construction.md#settlement-condition-and-review-u18-04), [Factions and Followers](Factions%20and%20Followers.md) |

Rules of use:

1. **Independence.** A domain's selection is made on its own. A character's creation configuration, a construction method, an availability context and a local economic condition do not determine one another. In particular an economic condition never fixes a competency budget, a training capacity or a technology level.
2. **Scope of a selection.** A selection may attach to a profile, a region, a market, a project, a character or a scene, as the campaign records. One setting and period may therefore contain several local economic conditions at once (functioning markets, disrupted markets and barter economies together). A single profile is always sufficient.
3. **Availability contexts.** An availability record (F17D) holds one code for each availability context the campaign defines, in the order the campaign declares them. A campaign may define one context or any number. See [Catalogue Interfaces](Catalogue%20Interfaces.md).
4. **Bundling is optional.** A campaign may bundle domain selections under a profile name for convenience. The [Blackbox reference bundles](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Blackbox%20Configuration%20Bundles.md) are the source game's bundles; restoring them reproduces its approved procedures.
5. **Constants are not configuration.** Formulas, thresholds and procedures stay as written and are not configurable. In particular: the D100 primary resolution procedure (attribute, skill, attack and opposed checks, with targets bounded 1 to 99) and the approved D20 procedures (harm, initiative, chance rolls, random tables and optional circumstances), D100 and D20 being the only universally required dice (elected modules may require additional approved dice); the attribute derivations; the competency cost M(L) and CDR formulas; the construction hours formula (baseline hours x method factor x site factor, rounded once); the lease, rent and value formulas; the F18C state procedure. Only the parameters in the table above (and the profile-slot values of the tables below) are supplied by a campaign.
6. Where a rule's text names an allocation scheme, budget, capacity, factor, availability context or economic condition, it means the campaign's selection in that domain. Where it names the Blackbox reference profiles (Core, Signal Lost, Dead Zone), it is stating the source game's bundle as reference data.

## Currency and economic configuration (CF-032)

Currency names, currency units, economic configuration values and starting-wealth values are configurable game-specific content. In the active rules the base value unit of a profile is written **VU**; the source game's profile names it BVU (Blackbox Value Unit), which is a Blackbox-specific unit and not a Foundation requirement. A campaign defines its own currency or value unit, or several. Quantities stated in VU, in dollars or in other source-game units elsewhere in the rules are the source game's configuration values, preserved as reference data. The originals of every line that changed are in the archived [currency record](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Currency%20Unit%20BVU.md). Pricing mechanics and relationships (price from the campaign's catalogue, rounding, exchange, labor valuation as a ratio to the profile's anchor) are unchanged.

## Optional profile transitions (CF-032)

Moving a campaign from one profile to another is **optional**. A game may operate with a single profile and then ignores every transition provision. Where a campaign defines more than one profile, it writes its own conditions in advance, states whether a transition can be reversed, and follows the procedure in [World Simulation](World%20Simulation.md#optional-campaign-transitions-u19-08) (U19-08). Meeting the conditions makes a transition possible; the Game Master decides. Characters, assets, debts, projects and history carry over. The source game's forward-only order, chronology and regional thresholds are its own configuration, kept in the archived [Regional Transition Configuration](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Regional%20Transition%20Configuration.md). A transition is never required by any rule.

## Profile-slot tables

Each table below keeps its original structure with the era-specific columns replaced by a single profile-slot column. The line under each heading names the kinds of value each slot supplies, taken from the original column headings with the era names removed.

### PT-01

Advancement and Training, section "Source table 2: Occupational career examples — manuscript reference". Each slot supplies: value.

### PT-02

Advancement and Training, section "Source table 1: Transitional Skill Deficit System — delegated extension to 1.7". Each slot supplies: trained, unfamiliar.

### PT-03

Character Creation, section "Creation budgets at a glance". Each slot supplies: value.

### PT-04

Construction, section "Exact price lookup for §9". Each slot supplies: Exact BVU per unit; per unit.

### PT-05

Construction, section "2. Forms, trade units and packages". Each slot supplies: BVU per unit; Availability.

### PT-06

Construction, section "6.5b Generic size classes: base, eras and the wall (author decision D2, 2026-12-09)". Each slot supplies: base hours; hours (scale, crew max.

### PT-07

Construction, section "6.5a Source authority and generic size-class reconciliation (author decision DR-09, 2026-12-09)". Each slot supplies: percent of generic; value.

### PT-08

Construction, section "6.4a Infrastructure rates: author decision DR-08, worked examples and findings". Each slot supplies: hours; severe site.

### PT-09

Construction, section "6.4 Infrastructure without floor area". Each slot supplies: Example hours; Mixed-crew BVU.

### PT-10

Construction, section "6.3 Era mechanization". Each slot supplies: hours; mixed-crew BVU; all-specialist BVU; elapsed days at max crew.

### PT-11

Inventory Rules, section "Looking up a kit when the supporting EQ table has no row". Each slot supplies: product rows and overlay keys; legacy rows.

### PT-12

Occupations, section "Family index". Each slot supplies: value.

### PT-13

Property and Facilities, section "4. Valuation and rental reference". Each slot supplies: labor value $; rent $/yr; rent with materials sensitivity; labor value BVU; rent BVU/yr; with materials sensitivity; rent in level III worker-days (share of usable days.

### PT-14

Property and Facilities, section "3. Wages used". Each slot supplies: $ per day; BVU per day; blended $; blended BVU.

### PT-15

Property and Facilities, section "2. The three procedures". Each slot supplies: value.

### PT-16

Inventory Rules, equipment table beginning at original line 1208. Each slot supplies: availability (a three-part availability code in the source game). Other cells of the row are unchanged.

### PT-17

Inventory Rules, equipment table beginning at original line 1227. Each slot supplies: availability (a three-part availability code in the source game). Other cells of the row are unchanged.

### PT-18

Inventory Rules, equipment table beginning at original line 1244. Each slot supplies: availability (a three-part availability code in the source game). Other cells of the row are unchanged.

### PT-19

Inventory Rules, equipment table beginning at original line 1256. Each slot supplies: availability (a three-part availability code in the source game). Other cells of the row are unchanged.

### PT-20

Inventory Rules, equipment table beginning at original line 1281. Each slot supplies: availability (a three-part availability code in the source game). Other cells of the row are unchanged.

### PT-21

Inventory Rules, equipment table beginning at original line 1300. Each slot supplies: availability (a three-part availability code in the source game). Other cells of the row are unchanged.

### PT-22

Inventory Rules, equipment table beginning at original line 1329. Each slot supplies: availability (a three-part availability code in the source game). Other cells of the row are unchanged.

### PT-23

Inventory Rules, equipment table beginning at original line 1343. Each slot supplies: availability (a three-part availability code in the source game). Other cells of the row are unchanged.

### PT-24

Inventory Rules, equipment table beginning at original line 1361. Each slot supplies: availability (a three-part availability code in the source game). Other cells of the row are unchanged.

### PT-25

Inventory Rules, equipment table beginning at original line 1378. Each slot supplies: availability (a three-part availability code in the source game). Other cells of the row are unchanged.

### PT-26

Inventory Rules, equipment table beginning at original line 1394. Each slot supplies: availability (a three-part availability code in the source game). Other cells of the row are unchanged.

### PT-27

Inventory Rules, equipment table beginning at original line 1430. Each slot supplies: availability (a three-part availability code in the source game). Other cells of the row are unchanged.

### Price configuration

In the Inventory Rules equipment tables the price cell of each row is a profile slot. Each slot supplies a price or price range in the campaign's own currency (CF-033). The Blackbox originals are in the [equipment price configuration](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Equipment%20Price%20Configuration.md).

## Status of the conversion (updated 2026-12-23, CF-044)

The rules prose of Construction, Property and Facilities, Inventory Rules, Economics and Trade, Character Creation, Game Foundations, Crafting and Survival, and equivalent wording in other active mechanical documents, now states parameters as campaign selections and names the source game's values as Blackbox reference values (CF-036, CF-041 to CF-044). Where a sentence still names Core, Signal Lost or Dead Zone, it labels them as the Blackbox reference profiles or as source-game catalogue keys. Remaining mentions of the source game are provenance, cross-game design discussion, or quoted earlier text, which are permitted. The per-profile values in the rules are the source game's reference configuration, not Foundation defaults (CF-027, CF-032). Status of the finding is in the Issue Register (IS-006).
