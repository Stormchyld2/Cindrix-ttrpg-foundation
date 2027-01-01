# Equipment Identifier Resolution

Records the disposition of the equipment archetype identifiers (EQ) that the active rules cite but that lacked a row in the Inventory Rules tables (IS-002). Created under the mechanical remediation of 2026-12-22.

- **Cited by active rule, Game Master and Character files:** 139 distinct EQ identifiers. 128 had a row in Inventory Rules; **11 did not** (EQ-032, EQ-034, EQ-049, EQ-097 to EQ-102, EQ-104, EQ-118), matching the finding.
- **Definition source:** the authoritative supporting equipment reference of the source game (Blackbox-Protocol `c7802a998b21f92d883dadb69f96e56fb7d1db89`, `World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md`), preserved unaltered in [Source Recovery](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md). It defines 146 archetypes; all 11 are defined there.
- **Resolution:** the 11 rows are restored verbatim in [Inventory Rules](../Rules%20and%20Mechanics/Inventory%20Rules.md) (section "Restored archetype rows"). Seven further archetypes (EQ-028, EQ-031, EQ-103, EQ-105, EQ-106, EQ-107, EQ-136) are in the source catalogue but absent from Inventory Rules and cited nowhere in the active tree; they are recorded here and not restored, so no uncited game-specific equipment (for example a firearm) becomes active content.
- **Catalogues.** The three product catalogues cited by Inventory Rules, Economics and Trade and Campaign Management (Core, Signal Lost, Dead Zone) are recovered unaltered from `83ab535` into [Source Recovery](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/tree/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Source%20Recovery/Inventory) and classified as **game-specific reference material** (retailer, era and product catalogues of the source game). They are not active Foundation content and are excluded from derived-game initialization; the links now point at the original pinned source or the historical archive revision, rather than copies in the current Foundation (CF-320). A derived game supplies its own catalogue.
- Restoration of a row does not approve any price, weight, availability or harm value for the Foundation; the values keep the source's status.

| ID | Item | Disposition | Definition | SKU rows in recovered catalogues | Cited in active files (count) |
|---|---|---|---|---|---|
| EQ-032 | Felling axe | restored to Inventory Rules | upstream catalogue line 79 | Core 4945, Core 4946, Core 4947, Core 4948, Dead Zone 2233, Dead Zone 2234, Dead Zone 2235, Dead Zone 2236, Dead Zone 2789 | Rules and Mechanics/Combat.md (1) |
| EQ-034 | Crowbar | restored to Inventory Rules | upstream catalogue line 81 | no SKU row | Rules and Mechanics/Construction.md (1) |
| EQ-049 | Machete (existing) | restored to Inventory Rules | upstream catalogue line 568 | no SKU row | Rules and Mechanics/Combat.md (1) |
| EQ-097 | Protective suit (chemical) | restored to Inventory Rules | upstream catalogue line 163 | Core 5220, Core 5221, Core 5222, Core 5223 | Rules and Mechanics/Combat.md (1) |
| EQ-098 | Improvised weapon | restored to Inventory Rules | upstream catalogue line 170 | no SKU row | Rules and Mechanics/Combat.md (2) |
| EQ-099 | Baton or club | restored to Inventory Rules | upstream catalogue line 171 | no SKU row | Rules and Mechanics/Combat.md (1) |
| EQ-100 | Heavy hand weapon | restored to Inventory Rules | upstream catalogue line 172 | no SKU row | Rules and Mechanics/Combat.md (2) |
| EQ-101 | Bow | restored to Inventory Rules | upstream catalogue line 173 | Core 5224, Core 5225, Core 5226, Core 5227 | Rules and Mechanics/Combat.md (1) |
| EQ-102 | Crossbow | restored to Inventory Rules | upstream catalogue line 174 | no SKU row | Rules and Mechanics/Combat.md (1) |
| EQ-104 | Long gun (hunting) | restored to Inventory Rules | upstream catalogue line 176 | no SKU row | Rules and Mechanics/Combat.md (1) |
| EQ-118 | Hand cart or wheelbarrow | restored to Inventory Rules | upstream catalogue line 196 | no SKU row | Rules and Mechanics/Character Creation.md (30) |
| EQ-028 | Chemical light sticks | not restored (not cited) | upstream catalogue line 69 | no SKU row | none (not cited by active files) |
| EQ-031 | Hatchet | not restored (not cited) | upstream catalogue line 78 | no SKU row | none (not cited by active files) |
| EQ-103 | Handgun | not restored (not cited) | upstream catalogue line 175 | no SKU row | none (not cited by active files) |
| EQ-105 | Ammunition box | not restored (not cited) | upstream catalogue line 177 | no SKU row | none (not cited by active files) |
| EQ-106 | Weapon maintenance kit | not restored (not cited) | upstream catalogue line 178 | no SKU row | none (not cited by active files) |
| EQ-107 | Holster or sling | not restored (not cited) | upstream catalogue line 179 | no SKU row | none (not cited by active files) |
| EQ-136 | Fingerprint kit | not restored (not cited) | upstream catalogue line 226 | no SKU row | none (not cited by active files) |
