# Guide to Page 3: Equipment and Combat

```
Aid: Guide to Page 3 · Equipment and Combat | Kind: guide
Audience: Player
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-2 (2026-12-25)
Controlling rules: CAN-015 Inventory Rules (F17, F17A); CAN-005 Combat (F12, F12A, F12B); CAN-062 Equipment Design; CAN-098 Catalogue Interfaces
Modules required: none (the Companions and Species module sheets hold natural attacks, vehicles and animals when those modules are on)
Status classes shown: Approved | Provisional ([PROVISIONAL])
This aid is derived. It is not rules authority.
```

Page 3 records what the character carries, wields and wears, the supplies that drive decisions, carrying capacity and load, and the character's own combat records. [Back to the guide index](README.md).

**Rules that apply to the whole page.**
- Mass is recorded in **pounds and ounces** throughout. Convert only once: the kilogram expression in the capacity rule is the original definition, and item masses are not recorded in metric.
- An item is written **once, in one place, with one owner or custodian**. A duplicate entry is deleted, not reconciled. The occupation kit and everyday gear are **one entry** unless one piece matters (it is lost, damaged or needed).
- Shared stock (a group's stores) is **one authoritative ledger** kept on the [Party Record](11-Supporting-Records-Ledger-Party-Creation.md#party-record). It is not copied here.
- **Catalogue statistics come from the game's catalogue.** This sheet copies them and never defines them. Combat numbers such as per-class harm profiles, armor ratings and coverage are *configurable reference values* in the campaign catalogue; the Foundation's universal procedures (the D100 attack, the harm procedure, armor 0 to 3 once per hit, cap 3) are what the sheet uses. If your campaign's catalogue does not list a value, ask the GM; do not invent one.
- Printed sheets, notes and dice are enough; nothing else is required.
- *Rules.* [Inventory Rules, Block 4 and 5](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#block-4-what-to-track-on-paper-author-direction-2026-12-09) (`CAN-015#block-4-what-to-track-on-paper-author-direction-2026-12-09`); [item and stock model](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#item-and-stock-model) (`CAN-015#item-and-stock-model`); [Catalogue Interfaces](../../../Rules%20and%20Mechanics/Catalogue%20Interfaces.md#catalogue-interfaces) (`CAN-098#catalogue-interfaces`).

## A. Carried equipment

**Item and catalogue ID.** The item's name and its catalogue ID (the stable item definition). *Creation:* write the starting kit your occupation and campaign provide: **one entry for the occupation kit** and everyday gear, with no secondary kit and no transition refill. *In play:* add an entry only for things that drive decisions (see section D) or any piece that matters because it is lost, damaged or needed. *Mistake:* itemizing ordinary kit gear and routine consumables that a lifestyle covers. [Rules](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#block-4-what-to-track-on-paper-author-direction-2026-12-09) (`CAN-015#block-4-what-to-track-on-paper-author-direction-2026-12-09`).

**Instance or lot.** The ID of the specific item or lot (two identical items can differ in condition). *Creation and play:* write it when two copies need to be told apart; otherwise leave it blank.

**Qty and unit.** How many, and the unit. *In play:* change when you use, spend, gain or lose some; **consumption reduces stock once**. Do not mix units without an explicit conversion, and never write a negative quantity.

**Mass (lb oz), each and total.**
- *What it is.* Mass in pounds and ounces, per item and for the line. Standard counts items and uses and needs no mass; **Advanced adds mass, compatibility and maintenance**; Simulation adds component lots and reservations.
- *Calculation.* Total = quantity × mass each. Sum for section E, counting **containers and contents once**; a carried package counts once at its gross catalogue mass; a partly consumed package keeps its catalogue mass until it is empty. Remote stock is not counted. A carried item with no catalogue mass is a GM matter: the GM records its actual mass when you take it ([PROVISIONAL]).
- *In play.* Update when quantity changes; then judge whether load has moved enough to change the band (section E). Carried **water** counts at 2.1 lb per US quart (33.6 oz) in Advanced and Simulation; food mass comes from the record of the food itself; no mass is defined per ration unit and none is to be invented.
- *Example (rule's own arithmetic, illustrative items from the rule).* A 3 lb backpack and 15 lb of gear are two lines; the total is the sum, counted once.
- *Rules.* [Capability and load](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#capability-and-load) (`CAN-015#capability-and-load`); [F17A rulings (food, water and package mass)](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#7-rulings-2026-12-01) (`CAN-015#7-rulings-2026-12-01`).

**Location (worn, carried, stowed).** Where the item is. Remote stock is not counted in load. Ownership does not imply possession or usability.

**Condition: usable / degraded / unusable.** *Creation:* usable unless history says otherwise. *In play:* **changes only on an explicit wear event**; there is no universal degradation rate. Maintenance takes time, resources and the applicable skill. A device with depleted power remains owned but unavailable.

**Owner / custodian.** One owner or custodian per item. Shared stock is not duplicated into personal inventory.

**Notes (requirements, compatibility).** Requirements and compatibility the record states (tools, ammunition type, power), not explanations of rules.

## B. Weapons

Copy the catalogue record; **do not alter it**. The weapon record has twelve fields, split over two tables on the sheet: identifier, name, category, governing skill, applicable competencies, harm profile, harm type (first table); range, action requirements, resource consumption, properties, prerequisites (second table, with the weapon's name and ID repeated), plus condition.

**Weapon name and ID; Category.** Copied from the record. One entry per weapon.

**Governing skill (page 1 value).**
- *What it is.* The skill the record names for attack resolution. Write its **current underlying value** from page 1.
- *In play.* Refresh when the skill advances. The attack is a D100 check against the skill, plus the highest applicable competency bonus, difficulty and distinct modifiers; the target is clamped to 1 to 99; critical success on 01, critical failure on 100; exceptional ≤ floor(T ÷ 5), strong ≤ floor(T ÷ 2), standard ≤ T.
- *Rules.* [Combat, Resolution](../../../Rules%20and%20Mechanics/Combat.md#resolution) (`CAN-005#resolution`).

**Applicable competencies (page 2).** The competency IDs that apply (from page 2 section A). The **highest** relevant competency bonus is used once.

**Harm profile.**
- *What it is.* One of **Low, Moderate, High, Extreme**, adding **+0, +1, +2, +3** to the harm roll. The profile comes from the catalogue record.
- *Harm roll (the procedure that uses it).* On a successful harmful action roll **one D20**: 1 to 5 gives 1, 6 to 10 gives 2, 11 to 15 gives 3, 16 to 20 gives 4. Add the profile adjustment and the degree bonus (standard +0, strong +1, exceptional +2, critical +3), then subtract the **single capped armor total once**: penetrating harm = max(0, base harm + profile + degree − armor). There is no minimum harm and no armor roll.
- *Example (illustrative arithmetic from those formulas).* D20 12 gives base 3; a Moderate profile adds 1; a strong success adds 1; armor 2 subtracts 2: 3 + 1 + 1 − 2 = **3** penetrating harm (a moderate injury).
- *Rules.* [Combat, Harm and protection](../../../Rules%20and%20Mechanics/Combat.md#harm-and-protection) (`CAN-005#harm-and-protection`); [Combat quick reference](../../../Rules%20and%20Mechanics/Combat.md#combat-quick-reference) (`CAN-005#combat-quick-reference`); [weapon framework](../../../Rules%20and%20Mechanics/Combat.md#4-universal-weapon-framework) (`CAN-005#4-universal-weapon-framework`).

**Harm type.** The kind of harm (for matching armor coverage). Copied from the record.

**Range; Action requirements; Resource consumed; Properties; Prerequisites.** Copy each from the record: feasible engagement distance (the abstract bands engaged, near, far, out of reach), the preparation and use costs, ammunition or charges used, special characteristics, and explicit usage requirements. A prerequisite you do not meet means the weapon cannot be used as written.

**Condition.** As in section A.

*Natural attacks of a species or form* belong on the [Species Profile](08-Module-Sheets-Technology-Companions-Species.md#species-profile) or form record when those modules are on, not here.

## C. Armor and protection

**Piece and ID; Rating (0 to 3); Covers (harm types); Location worn; Condition; Source of protection.**
- *What it is.* Each protective item, its rating and the kinds of harm it covers. Source of protection says whether it is worn armor, a shield, an ability, or natural protection.
- *Creation.* Copy from the catalogue record. Never invent a rating.
- *Rules for the total.* A rating is applied **once per hit** and only to the harm types the piece covers. Worn pieces **add, capped at 3**. **Two pieces on the head count only the higher** [PROVISIONAL (P): approved working value, playtest required]. Armor does not reduce fall or collision harm unless the entry says so. **Shields, magical barriers and natural protection count inside the same cap of 3.** An active shield uses your one reaction.
- *Example (illustrative arithmetic).* Pieces rated 2 and 1 total 3. Pieces rated 2 and 2 total 4, capped at **3**. A head piece rated 1 and a second head piece rated 1 count as 1, not 2.
- *In play.* Update Condition on wear events. Recompute the total when a piece is put on, removed or becomes unusable.
- *Rules.* [Combat, universal defense and armor](../../../Rules%20and%20Mechanics/Combat.md#5-universal-defense-and-armor) (`CAN-005#5-universal-defense-and-armor`); [stacked armor](../../../Rules%20and%20Mechanics/Combat.md#harm-and-protection) (`CAN-005#harm-and-protection`); [F12A armor](../../../Rules%20and%20Mechanics/Combat.md#armor).

**Total protection (cap 3), per harm type.** Write the capped total for each harm type you may face. *Mistake:* writing one total for all harm types when pieces cover different types.

## D. Ammunition, medical supplies, fuel and power, valuable materials

These rows **summarize the entries above**; they are not separate ledgers (author decision 2026-12-13). Track only what drives decisions.

**Item and ID; Count or stage; Spent this session; Notes.**
- *Creation.* Copy your starting supplies' counts from sections A and B.
- *In play.* Write the current count (rounds, magazines, uses, fuel units, or the depletion stage), and what was spent this session. **A trauma kit is used up by each stabilization attempt, success or fail.** Where the campaign uses the optional [Resource Depletion and Availability](../../../Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md) module, the pool's stage and die are recorded **once, at the pool**; write a pointer here, not a second copy.
- *Row meanings.* Ammunition by count of rounds or magazines; medical supplies; fuel and power sources; valuable materials and resources; anything unique or hard to replace.
- *Rules.* [Block 4 and 5](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#block-4-what-to-track-on-paper-author-direction-2026-12-09) (`CAN-015#block-4-what-to-track-on-paper-author-direction-2026-12-09`); [Saving a fallen teammate](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#saving-a-fallen-teammate-existing-stabilization-rules) (`CAN-014#saving-a-fallen-teammate-existing-stabilization-rules`).

## E. Carrying capacity and load (Advanced and Simulation; Standard counts items) [PROVISIONAL]

In **Standard** nothing here is computed: the GM calls a load heavy only when it is plainly beyond what the character could carry. In **Advanced and Simulation** the rules for capacity are approved (2026-12-01) and the numbers need playtest [PROVISIONAL]. Recompute load only when you pick up, drop or gain something that could change the band, not every scene.

**Base capacity C (lb oz).**
- *Calculation.* Effective STR × 1.10231 lb, rounded **down** to the ounce.
- *Example (rule's own).* STR 30 gives 33 lb 1 oz; STR 50 gives 55 lb 1 oz; STR 80 gives 88 lb 2 oz.
- *In play.* Recompute only when effective STR changes. Read the base capacity on page 1; do not copy it into a second writable field.

**Athletics rating and capacity bonus A.**
- *What it is.* The bonus from your **underlying** Athletics (not the competency bonus and not temporary modifiers): 0 to 39 → +0%; 40 to 54 → +5%; 55 to 69 → +10%; 70 to 84 → +15%; 85 and over → +20% (cap). Competency levels never add capacity, and a temporary loss of Athletics does not lower capacity.
- *In play.* Update as Athletics advances.

**Total capacity C′ (lb oz).**
- *Calculation.* C′ = C × (1 + A), using the **unrounded** C, then rounded down to the ounce for the sheet.
- *Example (rule's own).* STR 50 with +20%: 50 × 1.10231 × 16 oz × 1.20 → 1,058 oz = **66 lb 2 oz**; that exact load is 100%, and at 1,059 oz the load exceeds capacity. With Athletics 70 (+15%) the capacity is 63 lb 6 oz.

**Current load L (lb oz).** The sum of carried mass, containers and contents once (section A). Standard counts items instead.

**Load class R = L ÷ C′.**
- *Calculation.* The percentage, **not rounded**. For a paper shortcut write the exact 50%, 75%, 100% (the recorded C′), 150% and 200% limits once when C′ changes. Compare actual load without rounding or dividing; preserve fractional ounces (including water or other fractional loads). Equality stays in the lower band. This changes no action, movement, time or tracking rule. Exactly 50%, 75% and 100% stay in the lower band; any excess enters the next band. Tick the band: Unencumbered (up to 50%, no penalty); Encumbered (over 50% through 75%: Stealth −10); Heavily Encumbered (over 75% through 100%: Stealth and Athletics −10; walk allowance −1 metre, minimum 1); Overloaded (over 100%: Stealth and Athletics −20, Close Combat and Firearms −10; walk allowance halved, rounded down, minimum 1; no sprint or run; foot travel ×0.75 up to 150%, ×0.5 over 150%). The listed penalties do not stack with each other: apply the single listed number per skill.
- *Beyond the bands.* Over 200% of C′ the character cannot move under their own power unaided; between 150% and 200% they may take one movement per round and no main action besides dropping load. Weight does not change armor value or harm.
- *Example (rule's own).* STR 50, Athletics 25, C′ = 55 lb 1 oz. Load 40 lb 1 oz gives R = 72.8% (shown as 72%): **Encumbered**, Stealth −10. With 20 lb more, L = 60 lb 1 oz, R = 109%: **Overloaded**. After training Athletics to 70 (+15%), C′ = 63 lb 6 oz and the same 60 lb 1 oz load is R = 94.8% (shown as 94%): **Heavily Encumbered**, with no travel penalty.
- *Zero capacity with a positive load.* The GM adjudicates; there is no division by zero.
- *Mistake.* Counting the water and food twice (a filled package counts once at its gross mass), or counting a mount's or vehicle's capacity here (those follow their own rules).
- *Rules.* [F17A](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#f17a-carry-capacity-weight-classes-and-encumbrance) (`CAN-015#f17a-carry-capacity-weight-classes-and-encumbrance`); [F17 capability and load](../../../Rules%20and%20Mechanics/Inventory%20Rules.md#capability-and-load) (`CAN-015#capability-and-load`).

## F. Character-specific combat records

General combat reference stays on the combat reference sheet, not here. This sheet keeps the character's own records.

**Combat-relevant standing conditions and who or what causes them.** Copy the condition's effect from [Combat, Conditions](../../../Rules%20and%20Mechanics/Combat.md#1-conditions) (`CAN-005#1-conditions`) and its source. A condition ends when its rule says so; remove the line then. Injury, Stress-band and condition penalties are cumulative, with the combined cap on page 1 (−30 in Quick Start, Casual and Standard).

**Defense reaction usually declared.** Your usual reaction: **DEX evasion** or the applicable **Close Combat defense**. An aware, eligible defender declares it **before the dice**; the attacker must succeed and **strictly win** on category then signed margin (a tie or both failing gives no hit). One reaction per round; an active shield uses it. *Mistake:* expecting a reaction to an attack you have not noticed. [Rules](../../../Rules%20and%20Mechanics/Combat.md#5-universal-defense-and-armor) (`CAN-005#5-universal-defense-and-armor`).

**Owned vehicle or animal.** One supplementary line each; use the [Companions and Mounts guide](08-Module-Sheets-Technology-Companions-Species.md#companions-and-mounts) when that module is on; see also [Mounted and Vehicle Combat](../../../Rules%20and%20Mechanics/Mounted%20and%20Vehicle%20Combat.md).

**Encounter record.** Use the [encounter record](10-Supporting-Records-Conditions.md#6-encounter-record): the original initiative die, adjustments and resulting order. Carry lasting harm, stress and uses back to pages 1 and 3. [Combat, Modes and records](../../../Rules%20and%20Mechanics/Combat.md#modes-and-records) (`CAN-005#modes-and-records`).
