# Crafting Recipe Template

Controlling standard: [Rules Development Standards](../Governance/RULES-DEVELOPMENT-STANDARDS.md); [Crafting](../Rules%20and%20Mechanics/Crafting.md) section 5 (standardized recipe records; U16, `CAN-009`) and sections 2, 3, 6, 7 and 8; [Catalogue Interfaces](../Rules%20and%20Mechanics/Catalogue%20Interfaces.md) section 4 (`CAN-098`, recipe and output-definition records); [Equipment Design](../Rules%20and%20Mechanics/Equipment%20Design.md) (E16). Follow [AGENTS.md](../AGENTS.md) and the [Phase 4 Production Standard](PHASE-4-PRODUCTION-STANDARD.md). **Structural template only. Recipe data is game content; the Foundation supplies none** (CF-299). A populated recipe is not an approved recipe: it is approved only through the game's approval route. No real-world hazardous fabrication instructions.

```
Aid: Crafting Recipe | Kind: template (printable record)
Audience: Shared (a recipe's secret or GM-only element goes in a GM-only passage under paired markers)
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus Closing Package 2
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-009#5-standardized-recipe-records; CAN-098#4-crafting-recipe-and-output-definition-records (Mixed: the source game's record-format defaults are Proposed); CAN-098#record-types; Crafting sections 2, 3, 6 to 9 (CAN-009)
Modules required: Crafting (U16); Equipment Design (E16) only for designed or advanced items; the magic, alchemy or ritual module only for a magical recipe
Excluded when module disabled: yes
Status classes shown: Approved (record structure; four workmanship classifications; one D100 for an important project; no roll for a routine one) | Provisional (any value a game writes; the source game's record-format defaults in Catalogue Interfaces section 4 are Proposed and are not active until the game adopts them)
This aid is derived. It is not rules authority.
```

- Record ID (recipe ID and version):
- Owner / authority:
- Approval classification:
- Applicable revision:
- Related record references: <!-- Output equipment record; competency records; facility record; UPT project record. -->

## Recipe record (the seventeen fields of Crafting section 5)

| Field | Entry |
|---|---|
| Recipe ID and version | |
| Discipline | <!-- The applicable crafting field of the game's discipline list. --> |
| Output | <!-- Item, material or service produced; the output-definition record: id, name, unit, quantity, status, mass and rule. --> |
| Quantity | |
| Governing skill | |
| Required competencies | <!-- Keys and minimum levels. Workmanship minimums: Basic I, Standard I, Superior II, Exceptional III. A rule that names a catalogue competency beside a universal one is satisfied by the universal one alone (Catalogue Interfaces rule 2). --> |
| Materials | <!-- Required inputs, with unit and quantity. New materials need stable IDs; no free conversion of retail packages into ration units. --> |
| Substitutions | <!-- Permitted alternatives; the GM validates the actual compatible grade, dimensions and revised cost before work starts. --> |
| Tools | |
| Facility | <!-- Workspace requirement; capacity follows the facility record (Property and Facilities), not this recipe. --> |
| Labor hours | <!-- Active work required; follows Crafting section 6. --> |
| Minimum elapsed time | <!-- For processes that require time. --> |
| Difficulty | <!-- The applicable D100 modifier, a distinct modifier on the Resolution R03 ladder. --> |
| Quality criteria | <!-- Workmanship effects; no automatic value or combat bonus. --> |
| Failure consequences | <!-- Rework, waste or setback. Declare any scenario-specific loss before resolution and debit it once. --> |
| Availability | <!-- Historical and regional feasibility; filtered by the campaign profile and world availability. --> |
| Source and status | <!-- Mechanical authority and approval classification. --> |

**Magical recipes** (Crafting section 9) may add magical knowledge, reagents, energy or specialized facilities. <!-- Use the Ability template for any ability the output carries and follow the owning magic or enchantment rule; add no creation check of its own. -->

## Procedure statement (copy of the rule's structure, not a new rule)

State only differences from the universal procedure of Crafting section 2 (select project; validate requirements; allocate resources; perform work; resolve outcome; complete project). Project resolution is **Routine** (no roll when qualified and feasible), **Important** (one D100 check) or **Major** (staged project resolution). No roll per hour or per component. Use the existing Universal Progress Tracking record for extended work.

| Item | Entry |
|---|---|
| Project type (Routine / Important / Major) | |
| Consumption stage | <!-- When inputs are reserved and when irreversible use is recorded. Spent stock stays spent. --> |
| Rework policy | <!-- Complete the declared extra labor and revalidate material availability before a retry; no free reroll and no automatic refund. --> |
| Price status | <!-- Planning estimate only; actual quotes govern (Economics and Trade). --> |
| Repair or salvage target (if applicable) | <!-- Repair restores one condition step; salvage retires its source and credits recovered materials once (Crafting section 7). --> |

## Checks

- [ ] All seventeen fields are present or marked inapplicable with a reason.
- [ ] No quantity, price, yield, time or difficulty was copied from another game as a default; every value is a game value with an approval reference.
- [ ] Stock, condition and payment are recorded at their owning records (Inventory, Economics and Trade, Property and Facilities, world availability), not duplicated here.
- [ ] No automatic quality bonus; workmanship is not condition.
