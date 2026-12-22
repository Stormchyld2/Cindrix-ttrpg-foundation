# Crafting - Era Recipe Records

Part of the Blackbox reference configuration (owner decision CF-031, resolving the catalogue part of IS-006). Original catalogue records relocated intact from the active rules: **Blackbox Protocol era crafting recipe records**. They have no active authority and no active rule requires them to operate; a campaign supplies its own catalogue (see [Catalogue Interfaces](../../../../Rules%20and%20Mechanics/Catalogue%20Interfaces.md)). To apply the Blackbox configuration, restore the run below at its stub in the stated file.

Provenance: verbatim from Cindrix revision `ad33cab762c401ce2e95bf29e9c1cc76a3bb1b44` (the revision immediately before this relocation; the text at that revision already carries the CF-032 unit notation VU for the source game's BVU, restorable from the [currency record](../Currency%20Unit%20BVU.md)); the records' own source is the Blackbox-Protocol-Tabletop baseline `83ab535bed0596561356a465d32ea745d43029d5` (EX-001, ratified CF-023). Nothing was reworded.

---

## Run: Rules and Mechanics/Crafting.md, lines 3120 to 6308 at that revision (3189 lines)

- SHA-256 of the original text (lines joined by LF): `309129aea4ebcecec534c138fa60964f3a4f87f730fffb6b04e9edff2859f305`

Original text (verbatim):

~~~~~~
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
~~~~~~
