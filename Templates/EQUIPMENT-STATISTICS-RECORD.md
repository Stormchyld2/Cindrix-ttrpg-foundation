# Equipment Statistics Record Template (Weapons, Armor and Shields)

Controlling standard: [Rules Development Standards](../Governance/RULES-DEVELOPMENT-STANDARDS.md); [Inventory Rules](../Rules%20and%20Mechanics/Inventory%20Rules.md) section 3 (`CAN-015`); [Combat](../Rules%20and%20Mechanics/Combat.md) sections 4 and 5 and F12A (`CAN-005`); [Catalogue Interfaces](../Rules%20and%20Mechanics/Catalogue%20Interfaces.md) section 3 and the five-part classification of CF-299 (`CAN-098`); [Equipment Design](../Rules%20and%20Mechanics/Equipment%20Design.md) (E16-M1, `CAN-062`). Follow [AGENTS.md](../AGENTS.md) and the [Phase 4 Production Standard](PHASE-4-PRODUCTION-STANDARD.md). **Structural template only. It supplies no weapon, armor or shield statistic and no catalogue entry.** Weights, price points, availability and harm values carried by an inherited archetype row are inherited game-specific reference values: configurable, authoritative for no derived game, and not approved by restoring a row (CF-299, Equipment Identifier Resolution). A derived game supplies its own rows and the owner approves them. The non-statistical record stays the [Equipment Category](EQUIPMENT-CATEGORY.md) template; a designed item also uses it for the design statements.

```
Aid: Equipment Statistics Record | Kind: template (printable record)
Audience: Shared (an item's GM-only properties go in a GM-only passage under paired markers)
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus Closing Package 2
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-015#3-standardized-equipment-records; CAN-005#4-universal-weapon-framework; CAN-005#5-universal-defense-and-armor; CAN-005#f12a--weapons-ranges-and-armor-combat-numbers-pack (Mixed: marked provisions Provisional); CAN-098#3-equipment-rows and CF-299; CAN-062#3-the-design-method; CAN-062#5-shields-e16-m1-d02-binding-clarification-9; CAN-015#6-equipment-condition-and-maintenance; CAN-015#8-equipment-availability
Modules required: none for the core record; Equipment Design (E16) for designed items; the module that owns any item property
Excluded when module disabled: the sections for a disabled module are not printed
Status classes shown: Approved (record structure, harm profiles Low to Extreme, protection 0 to 3 with cap 3, condition states, workmanship tiers) | Provisional (every statistic a game writes: F12A numbers are approved judgment calls with playtesting outstanding; mark them [PROVISIONAL])
This aid is derived. It is not rules authority.
```

- Record ID (catalogue key, unique within the campaign's catalogue):
- Owner / authority:
- Approval classification: <!-- Per value. A game's row is Proposed until its owner approves it. Mark an inherited F12A value that a game keeps as [PROVISIONAL]. -->
- Applicable revision:
- Related record references: <!-- Equipment Category record; E03 ability records for properties; catalogue row. -->
- Owner approval reference for any value or exception:

**How to fill this in.** Complete only the sections that apply to the item. A cooking pot does not need weapon fields (Inventory Rules section 3: not every item needs every field). Never copy another game's statistics as a default. Write the existing profile or rating and any value the game's profile supplies and the owner approves; the Foundation approves no catalogue value.

## 1. Common equipment record (Inventory Rules section 3; structure Approved)

| Field | Entry |
|---|---|
| Unique ID | |
| Name | |
| Category and subcategory | |
| Description | |
| Mass and bulk | <!-- Game value. Carrying and encumbrance follow Inventory Rules sections 4 and 5. --> |
| Quantity and unit | |
| Condition | <!-- Usable, Degraded or Unusable only (Inventory Rules section 6). Current state is recorded once, at the inventory record. --> |
| Durability | <!-- Refers to the applicable wear rules and the existing condition states. The 1 to 5 scale is retired (Equipment Design section 8). --> |
| Governing skill | |
| Competencies | |
| Requirements (physical, professional, supernatural) | |
| Compatibility | |
| Mechanical properties | <!-- Each special property is an item-borne E03 Ability record (use the Ability template); the Foundation supplies no property list. --> |
| Resource consumption | <!-- Name the resource owner (operator or equipment), the consumption trigger, the replenishment method and the depletion consequence (Equipment Design section 7, RD-022). Shared power is recorded once at the supplying asset. --> |
| Maintenance | |
| Reference value | <!-- The campaign's own currency or value unit; the Foundation supplies no price (Catalogue Interfaces rule 5). --> |
| Availability | <!-- One code per availability context the campaign defines: C Common, R Restricted, Ra Rare, U Unavailable (Inventory Rules section 8). Availability does not establish stock, price, legality or ownership. --> |
| Historical eligibility | |
| Provenance | |
| Rule references | |
| Workmanship | <!-- Basic, Standard, Superior or Exceptional (Crafting section 3); distinct from condition. No automatic combat bonus from quality. --> |

## 2. Weapon statistics (Combat section 4 and F12A; delete if not a weapon)

| Field | Entry |
|---|---|
| Identifier | |
| Weapon name | |
| Weapon category / class | <!-- The F12A class names the harm profile; a game states its own classes. --> |
| Governing skill | |
| Applicable competencies | |
| **Harm profile** | <!-- One of the four: Low, Moderate, High, Extreme (D20 harm profiles). No fifth profile; no extra harm by size alone. --> |
| Harm type (protection that applies) | <!-- A game names its harm types. The Combat section 6 classification list is a proposed library, not approved resistance or damage rules: do not treat it as a closed list. --> |
| Range | <!-- Existing abstract bands only: Engaged, Near, Far; no map, grid or measured distance. --> |
| Range-band modifier (Engaged / Near / Far) | <!-- A distinct modifier to the attack target, or "infeasible". Game value; do not add it to difficulty already chosen for the same circumstance. --> |
| Hands required | |
| Action requirements | <!-- Use and preparation costs expressed as the existing allowances (main action, movement, reaction, incidental). The item adds no action and no reaction. --> |
| Tags | <!-- Only tags the owning rules define (for example Press, Suppress, Heavy with its stated modifier, and a Heavy weapon's brace). Do not invent a tag. --> |
| Resource consumption | |
| Properties | <!-- E03 ability records. --> |
| Prerequisites | |

### 2.1 Ranged weapons only (Combat F12A ammunition and reload)

| Field | Entry |
|---|---|
| Loads or projectiles (capacity) | |
| Feed type | <!-- The reload cost follows the feed type in the owning table; a reload never exceeds capacity or the loads held. --> |
| Loads spent per action (ordinary / Press / Suppress) | |
| Tracked or abstract ammunition | <!-- The complexity setting decides (Standard: one abstract use per firing encounter; Advanced and Simulation: track loads). Record once, at the inventory record. --> |
| Jam or empty on a relevant critical failure | <!-- Not automatic breakage; clearing costs a main action. --> |

## 3. Armor statistics (Combat section 5 and F12A; delete if not armor)

| Field | Entry |
|---|---|
| Identifier / name | |
| **Protection rating (0 to 3)** | <!-- Applied once per hit and only to the kinds of harm the piece covers. Total protection against a kind of harm from every source is capped at 3. No rating above 3. --> |
| Kinds of harm covered | |
| Coverage (body area, in the fiction's terms) | <!-- Two pieces on the same area count only the higher where the game states that rule (F12A marks it (P)). No grid. --> |
| Exceptions (for example fall or collision harm) | <!-- Armor does not reduce fall or collision harm unless the entry says so. --> |
| Stacking with other sources | <!-- Magical barriers, natural armor, technological shields, shields and devices count inside the same cap of 3. --> |
| Requirements / encumbrance | |

## 4. Shield statements (Equipment Design section 5; delete if not a shield)

| Record states | Entry |
|---|---|
| Coverage | |
| Passive protection (0 to 3 against named harm, with no action or reaction) | |
| Active shield defense and activation requirements (held, readied, free hands, posture) | <!-- Active shield defense consumes the one existing reaction, declared before the roll; it never adds a reaction. For one attack, passive protection or active defense, not both. --> |
| Protection value | <!-- Supplied by the game profile within 0 to 3 and owner approved; the Foundation supplies none. --> |

## 5. Design statements (only for an item written with the design method; also on the Equipment Category template)

- **Nearest existing entry compared (method step 4) and any stated cost or restriction:**
- **Balance-review result (a statement, never a number):**
- **Item limits checked (section 4 of Equipment Design):** <!-- Four harm profiles; protection 0 to 3 with cap 3; no extra action or reaction; no automatic quality bonus; no unapproved value, pool or currency. An over-strong item is returned, not partly approved. -->

## Checks

- [ ] Harm profile is one of the four; protection is 0 to 3 and the sum from all sources stays inside 3.
- [ ] No extra action, reaction, die, pool or automatic quality bonus is given.
- [ ] Every statistic written is an owner-approved game value with a reference, or is left blank. None was copied from another game's catalogue as a default.
- [ ] Condition uses Usable, Degraded or Unusable; workmanship uses the four tiers and is not condition.
- [ ] Resource owner is named once; no duplicate depletion check.
