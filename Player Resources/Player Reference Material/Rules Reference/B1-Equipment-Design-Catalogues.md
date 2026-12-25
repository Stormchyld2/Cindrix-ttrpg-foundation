# Rules Reference B1 — Equipment Design and Catalogue Interfaces (E16, CF-031)

```
Aid: Rules Reference B1 — Equipment Design and Catalogue Interfaces | Kind: reference sheet
Audience: Shared
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-062 Equipment Design (E16-M1 sections 1 to 10; E16-M2 sections 14 to 19; RD-022); CAN-098 Catalogue Interfaces (CF-031 to CF-036; CF-297, CF-299)
Modules required: optional module "Equipment design" (Optional Rules row E16-EQUIP; elective, off by default, every preset); catalogue interface rules apply to every game that uses catalogues
Excluded when module disabled: yes (Equipment design); catalogue interface section is always applicable
Status classes shown: Approved (framework decisions). The Foundation supplies no item, catalogue, property list, value table, price or number. Calibration and playtesting outstanding.
This aid is derived. It is not rules authority.
```

Owning files: [Equipment Design](../../../Rules%20and%20Mechanics/Equipment%20Design.md), [Catalogue Interfaces](../../../Rules%20and%20Mechanics/Catalogue%20Interfaces.md). The module defines **no item, no catalogue, no property list, no value table, no price and no number**; every item a game uses is written and approved by that game. It adds no die, pool, level, grid or track.

## 1. Catalogue interface (what the Foundation supplies and a campaign supplies)
Source: [Interface rules](../../../Rules%20and%20Mechanics/Catalogue%20Interfaces.md#interface-rules), CAN-098#interface-rules; [Required fields](../../../Rules%20and%20Mechanics/Catalogue%20Interfaces.md#required-fields-and-executable-procedures-cf-036-usability-check).
- The Foundation defines the **record types, the fields and the rules that consume them. A campaign supplies the records.** No Foundation rule requires the records of the source game.
1. Records are identified by a **key** unique within the campaign's catalogue. A rule citing a key means the record the active catalogue supplies under it. Cited keys are those of the source game's catalogue; a derived game maps each cited function to a record in its own catalogue, or applies the rule without the optional alternative.
2. A rule that offers alternatives (a universal competency *or* a catalogue competency for the same task) is satisfied by the universal alternative alone; the catalogue alternative is available only where the campaign's catalogue supplies it.
3. Approved formulas, relationships, constraints and procedures are unchanged; only the data they read comes from the catalogue. **The Foundation supplies no catalogue values, prices or yields.**
4. A catalogue may be single-profile or multi-profile (records may carry the profile(s) under which they apply); a one-profile game needs no profile field.
5. **Currency is a profile choice.** Prices are stated in the campaign's own currency or value unit; rules that compute from price relationships use the relationships.
- **Operating without the source game's archive:** one profile: one set of profile slot values, one availability context, one catalogue, ignore transitions; several profiles: slot values per profile and optionally tag records by profile; own currency; own equipment catalogue (key, item, notes, availability codes per its availability contexts, weight, price slot).
- **Equipment archetypes are classified in five parts (CF-299):** (1) archetype identity and function (key, item, category, function) are the Foundation's generic definitions; (2) weights, price points, availability and harm values carried by an archetype row are inherited **game-specific reference values**, configurable and authoritative for no derived game; (3) approved universal mechanical procedures (condition states, the protection cap, the harm profile procedure) stay authoritative wherever a row cites them; (4) approved universal numerical relationships stay authoritative within their approved scope and are not downgraded because they appear in an inherited row; (5) game-specific profile assignments belong to the derived game.
- **Required fields by record type:** food and local-supply entries: key; item and sale unit; price per sale unit in the profile's value unit; ration units per sale unit (an energy equivalent only); role (reference food, or livestock fodder with no human ration credit). Competency records: key, name, governing skill, level or complexity as the owning table states, supporting prerequisites, assessment focus and additional requirement where the owning table has them. Equipment rows: id, item, gameplay notes, availability (one code per availability context the campaign defines, in its declared order), weight, price (profile slot), source. Crafting recipe records: the recipe fields in [B1-Crafting](B1-Crafting.md) (the source game's recipe-record policy defaults are **Proposed** and not shown). Era-labelled profile rows: the campaign adds rows with the fields named in the owning table header.
- Limits: restoring archived text is exact text reconstruction, not proof of mechanical equivalence; no full recomputation and no human playtest has been run.

## 2. Equipment design (optional module)
Source: [Equipment Design](../../../Rules%20and%20Mechanics/Equipment%20Design.md), CAN-062. Ordinary items need no module: a game uses its existing weapon, armor and equipment records. The module is for a designer writing a **new** item or a shield. It does not own the weapon record, the equipment record or the recipe record, item catalogues, prices or availability, or any magical or technological property list.

### 2.1 The design method (a check, not a catalogue)
| Step | Do | Authority |
|---:|---|---|
| 1 | **Concept**: what the item is, its category and function | Inventory rules |
| 2 | **Harm or protection**: one of the **four existing harm profiles** (Low, Moderate, High, Extreme) for a weapon, or protection **0 to 3** for armor or shield. No fifth profile, no rating above 3 | Combat |
| 3 | **Properties**: each special property is an ability record; an ordinary item has none | Abilities and Talents |
| 4 | **Compare** with the nearest existing entry of the same function; the new item must not exceed it except by a **stated cost, restriction or opportunity cost** recorded in the item and reviewed under the balance review | Abilities and Talents balance review |
| 5 | **Resources**: name the resource owner (2.4) | RD-022 |
| 6 | **Record** with the existing equipment record fields; add the weapon or recipe record where they apply | Inventory, Combat, Crafting |
| 7 | **Approve**: the owner (or the game's approval route). Anything beyond the limits is rejected or sent for owner approval | 2.2 |

### 2.2 Item limits (what a designer may never exceed)
1. Four harm profiles; protection 0 to 3. Total protection against a kind of harm from every source is **capped at 3.** No unrestricted stacking of armor, shields, natural armor, barriers or devices.
2. **No extra action and no extra reaction.** An item may be the means by which the existing reaction is used.
3. **No automatic quality bonus**; workmanship and material give none.
4. No unapproved numerical value, resource pool or advancement currency.
5. Weight, cost and availability belong to the owning rules.
An item that exceeds a limit, stacks protection past 3, creates an action or reaction, introduces an unapproved number or fails the balance review is **rejected** (returned to the designer or sent to the owner for an exception); there is no partial approval.

### 2.3 Shields
A shield is an item whose record distinguishes passive protection from active shield defense and states: **coverage** (in the fiction's terms; no grid); **passive protection** (whether carried or worn as the record says it gives protection 0 to 3 against named kinds of harm without any action or reaction); **active shield defense** (whether it may be used to defend and its activation requirements: held, readied, free hands, posture); **interaction with reactions**; **protection value** (supplied by the game profile within 0 to 3 and owner approved; the Foundation supplies none).
- **Active shield defense consumes the one existing reaction**, declared before the roll under the defense rules; it never adds a reaction.
- A shield's protection, passive or active, counts **inside the cap of 3** with armor and everything else.
- **No duplicate defensive benefit:** for one attack the character gets passive protection **or** active defense from the same shield, not both; active defense replaces the passive benefit for that attack.
- A shield with no active-defense statement gives passive protection only; a shield with no passive statement protects only when used actively.
- Magical, natural or technological shields follow the same rules and cap.

### 2.4 Properties, resources, condition, modification
- A **special property** is an item-borne ability record. The Foundation supplies no property list or value table; value is set by comparison (step 4) inside the limits; anything beyond needs owner approval. The record states whether the ability continues if the source item is destroyed. Enchanted, cybernetic and advanced equipment extensions are used only under their accepted modules.
- **Resources (RD-022):** operator resources (personal endurance, stress, ability resources) and equipment resources (fuel, ammunition, charges, power, consumables) are distinct; a successful operator check does not supply missing fuel or charges, and a fully powered device confers no training. Each operating procedure names the resource owner, consumption trigger, quantity or approved abstract check, replenishment method and depletion consequence; no duplicate depletion check for the same consumption. **Shared power is recorded once** at the supplying asset; do not copy the reserve; several operators do not multiply consumption unless their use causes it. **Depleted is not broken; damaged is not empty.** No self-sustaining loops, no automatic refill on transfer.
- **Condition and wear:** the proposed 1 to 5 durability scale is **retired** (never approved; Superseded). Wear and damage use the condition states **Usable, Degraded, Unusable** and the existing repair step (an ordinary successful repair restores one condition step). Workmanship is distinct from condition.
- **Modification** creates a revised record under existing crafting and repair rules and never bypasses the limits; the modified item is re-checked; no automatic bonus.
- **Records and sheets (sections 10 and 20):** use the existing equipment, weapon and recipe records and the [Equipment template](../../../Templates/EQUIPMENT-CATEGORY.md) (carries the design statements); for Part 2 also the enchantment, device, power source and substance records and the [Advanced Item template](../../../Templates/ADVANCED-ITEM.md) (carries the statements of sections 16 to 19). Only what is relevant is recorded; a shield's record carries the five statements of section 2.3; an ordinary item carries nothing from Part 2. ([Equipment Design 10](../../../Rules%20and%20Mechanics/Equipment%20Design.md#10-records-and-sheets), [20](../../../Rules%20and%20Mechanics/Equipment%20Design.md#20-records-and-sheets-part-2))

## 3. Advanced equipment (Part 2, E16-M2) — same module row
Source: [Part 2](../../../Rules%20and%20Mechanics/Equipment%20Design.md#part-2-advanced-equipment-and-enchantment-integration-e16-m2), CAN-062#part-2-advanced-equipment-and-enchantment-integration-e16-m2. Adds no item, catalogue, property or material list, tier, rarity score, power budget, value table or price. Where this part and an owning record differ, the owner governs.
- **Several advanced properties (D01):** an item may carry an enchantment, a device function and a power source alongside ordinary properties. **Value each separately** by the section 2.1 method and **record each against its own source** (enchantment record, device record, power source record). Then the **whole item passes one collective balance review** (the cap of 3, the one reaction, action cost, resource ownership, opportunity cost, the review questions). **Nothing stacks past the limits**; no tier, rarity score or total-power number. An item that fails review is **not available for play** until the owner approves an exception. A charge belongs to the enchantment record, power to the power source; a depleted source is not a broken item.
- **Modifying an item (D02):** a crafting or progress-tracking **project** under the existing recipe record that produces a **changed record valued again by the same method**. A modification **never** resets condition, repairs damage, replenishes charges or power, or removes a curse (repair is a separate step; replenishment is separate; a curse is removed only by its own record). Workmanship is kept unless the record says otherwise. A transferred or added enchantment follows the enchantment record's statement of host damage and preserves charges, duration, restrictions and expenditure and never replenishes; an added or changed power source or device is independent, replaceable or shared, expenditure is recorded at the supplying source, and transfer or reconnection never replenishes. No modification table with fixed effects exists; real hours and materials are recorded once.
- **Materials (D03):** descriptive only; **no automatic bonus**; any mechanical effect is an ability record valued by the method and approved like any property; the Foundation supplies no material list, rarity or value table; availability and price belong to the economic rules.
- **Applied substances and coatings (D04, clarification 28):** an applied substance or coating gives the item a **temporary property from a consumed substance record**, with the record's own duration and use, **consumed once and never recovered**. **Delivery is distinct from effect:** a poisoned weapon delivers its ordinary weapon harm under its own profile and may introduce a **separate exposure** under the substance record; the weapon's harm profile does not determine the poison's potency and vice versa. A new substance of the same kind **replaces** the earlier application and never stacks; different effects stay subject to existing ability interaction, resistance and stacking rules. Enchantments and coatings are not automatically incompatible (each valued and recorded separately inside the limits). A cursed substance is an affliction record, not an item property; removal follows its own record. No harm profile or numerical value is introduced.

## 4. Not shown (and why)
- **Examples, scenario tests, judgment registers, interface tables, open items, desk-check notes:** non-normative or administrative; they approve nothing.
- **Proposed (excluded):** the source game's recipe-record policy defaults (consumption stage, quality policy, substitutions, price status, supplier, failure and waste and rework policies) are stated "Proposed, not approved" in Catalogue Interfaces section 4.
- **Reference-configuration content:** archived DZ-LOCAL, DZ-G, DZ-P, SL-G, SL-P, CR-BP and CO-BP records, their field headers and consuming-citation counts; the 39-entry consistency check numbers.
- **Superseded:** the 1 to 5 durability and repairability scale (archived).
- The Index marks sections 4, 6, 8 and 15 of Equipment Design "Mixed" because they contain the words "unapproved" or "proposed" in prohibitions and retirements; no active provision in them is a Proposed mechanic (see Rules Reference Coverage B1, note N-B1-02).
