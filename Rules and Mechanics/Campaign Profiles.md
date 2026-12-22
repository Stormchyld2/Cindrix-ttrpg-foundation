# Campaign Profiles

## Purpose

A **campaign profile** is a named, configurable set of parameter values that a campaign supplies to the Foundation's rules. The Foundation defines formulas, relationships, procedures and constraints. Where a rule needs a value that depends on the campaign's setting (time period, technology, economy, scale), the table row shows a **profile slot** (`PS-nnn`) instead of a value, and the campaign profile supplies the value. This implements owner decision CF-027 (OQ-11).

## Rules for using profiles

1. A campaign uses **one or several** profiles. There is no required number, no required names and no required order; a derived game is not required to use three.
2. A profile gives a value for every slot the campaign actually uses. A campaign that never uses a rule may leave that rule's slots undefined.
3. The Game Master records which profile applies to a given region, scene, group or period. Foundation rules do not otherwise define how or when a campaign changes profile.
4. The Foundation supplies **no default values** for slots. The values for the source game are held in the archived [Blackbox reference configuration](../Archive/Blackbox%20Reference/Configuration/Era%20Profile%20Configuration.md), for historical reference and optional deliberate adoption.
5. Changing a slot's value is a campaign configuration, not a change to the Foundation. Formulas and procedures in the rules stay as written.
6. **Optional descriptive labels (CF-041).** Some rules describe a provision as applying to a profile that is "market", "disrupted-market" or "no-market" (or name the Blackbox reference profiles Core, Signal Lost and Dead Zone as examples). These are optional descriptions of economic behavior, not campaign-profile categories. A campaign need not define any of them; a profile may match one description, several or none, and a provision whose described behavior no profile has is simply unused.

## Currency and economic configuration (CF-032)

Currency names, currency units, economic configuration values and starting-wealth values are configurable game-specific content. In the active rules the base value unit of a profile is written **VU**; the source game's profile names it BVU (Blackbox Value Unit), which is a Blackbox-specific unit and not a Foundation requirement. A campaign defines its own currency or value unit, or several. Quantities stated in VU, in dollars or in other source-game units elsewhere in the rules are the source game's configuration values, preserved as reference data. The originals of every line that changed are in the archived [currency record](../Archive/Blackbox%20Reference/Configuration/Currency%20Unit%20BVU.md). Pricing mechanics and relationships (price from the campaign's catalogue, rounding, exchange, labor valuation as a ratio to the profile's anchor) are unchanged.

## Optional profile transitions (CF-032)

Moving a campaign from one profile to another is **optional**. A game may operate with a single profile and then ignores every transition provision. Where a campaign defines more than one profile, the transition provisions in [Game Foundations](Game%20Foundations.md) and [World Simulation](World%20Simulation.md) (forward-only order in the source game, regional eligibility thresholds, Game Master control of every transition) apply as written; they are the source game's configuration of the transition procedure and may be replaced by a derived game's own provisions. A transition is never required by any rule.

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

In the Inventory Rules equipment tables the price cell of each row is a profile slot. Each slot supplies a price or price range in the campaign's own currency (CF-033). The Blackbox originals are in the [equipment price configuration](../Archive/Blackbox%20Reference/Configuration/Equipment%20Price%20Configuration.md).

## Not converted by this document

About 570 lines of the active Rules and Mechanics, Game Master and Characters files still mention the source game's eras or its name. They are: sentence-level era parameters inside rules text, concentrated in Construction (75 lines), Property and Facilities (65), Inventory Rules (49), Economics and Trade (45), Character Creation (30) and Game Foundations (27); the era-specific worked examples and explanatory sentences that sit beside the formulas those rules state; and provenance remarks and source links, which are permitted. They have not been converted to profile-neutral provisions. Where a rule states per-profile values, the rule text and the values are unchanged and the values are the source game's reference configuration, not Foundation defaults (CF-027, CF-032, CF-036). Each remaining sentence needs a reviewed sentence-level rewrite that preserves its formulas, thresholds and conditions; this is reported as unresolved in the Issue Register (IS-006).
