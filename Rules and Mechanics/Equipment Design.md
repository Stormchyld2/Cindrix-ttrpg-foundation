# Equipment Design

**Status of this file.** The E16 milestone E16-M1 (equipment creation method, item limits, shields and records, part 1) is **implemented and self-verified on 2026-12-24, awaiting Atlas's independent verification and the owner's formal acceptance. It is not accepted and not closed.** Approval authority: owner decisions E16-M1-D01 to D03 (Option A each) of the [Wave 3 package](../Development/E04-E10-E16-Wave-3-Consolidated-Owner-Decision-Package.md), binding clarification 9, and the approved research decision RD-022 (operator versus equipment resources), approved 2026-12-24 23:20Z and recorded as CF-172. Dependencies met: E01-M1 (accepted). Part 2 (E16-M2: advanced equipment and enchantment integration) follows E05-M2 and E14-M1 and is **not developed**.

**What this file is.** One optional module that says **how a designer builds a balanced item, what limits every item respects, how shields work and how an item is recorded.** It defines **no item, no catalogue, no property list, no value table, no price and no number.** Every item a game uses is written by that game and approved and calibrated there. The only numbers in this file are existing rules it cites.

**Classification.** Framework: owner-approved decisions. Calibration and human playtesting are **outstanding** and mandatory before final mechanical acceptance. Nothing here approves an item, a property, a value or an action exception.

**Fixed principles.** D100 and D20 remain the primary dice. Skills remain the core. Play stays theater of the mind. Bookkeeping stays minimal. Everything works on paper. The module adds **no die, pool, level, grid, track or software.**

---

## 1. Scope and ownership (E16-M1)

E16-M1 owns: the **method** for creating a balanced item; the **item limits**; **shields**; **item records** (by the existing records); **item modification**; and the retirement of the proposed durability scale (section 8).

It does **not** own: the weapon record ([Combat](Combat.md) section 4), the equipment record ([Inventory Rules](Inventory%20Rules.md) section 3) or the recipe record ([Crafting](Crafting.md)), which stay authoritative; item catalogues, prices and availability; enchantment and advanced equipment (E05-M2, E14, E16-M2); or any magical or technological property list.

## 2. Module status and switching

**Elective, off by default, available in every preset** (Optional Rules row **E16-EQUIP**). Ordinary items need no module: a game uses its existing weapon, armor and equipment records without it. The module is for a designer writing a **new** item or a shield.

## 3. The design method

A designer builds an item in order. Each step uses an **existing rule**; the method adds no new value.

| Step | Do | Authority |
|---:|---|---|
| 1 | **Concept.** State what the item is, its category and its function | [Inventory Rules](Inventory%20Rules.md) section 2 |
| 2 | **Harm or protection.** Choose one of the **four existing harm profiles** (Low, Moderate, High, Extreme) for a weapon, or a protection rating **0 to 3** for armor or a shield. **No fifth profile and no rating above 3** | Combat sections 2 to 5 |
| 3 | **Properties.** Write each special property as an **E03 ability record** (section 6). A purely ordinary item has none | [Abilities and Talents](Abilities%20and%20Talents.md) |
| 4 | **Compare.** Set the item beside the **nearest existing entry** of the same function (an F12A weapon or armor entry). The new item must not exceed that entry except by a **stated cost, restriction or opportunity cost** recorded in the item, reviewed under the balance review | [Abilities and Talents section 13](Abilities%20and%20Talents.md#13-balance-review-e03-d14-rd-012) |
| 5 | **Resources.** Name the resource owner (section 7) | RD-022 |
| 6 | **Record.** Fill the equipment record with the existing fields; add the weapon or recipe record where they apply | Inventory section 3; Combat section 4; Crafting |
| 7 | **Approve.** The owner (or the game's approval route) approves the item. Anything beyond the limits of section 4 is **rejected** or sent for owner approval | Section 4 |

**The method is a check, not a catalogue.** It supplies no values: the numbers in an item are the existing profile and rating and any value the game's profile supplies and the owner approves.

## 4. Item limits (what a designer may never exceed)

1. **Four harm profiles; protection 0 to 3.** Total protection against a kind of harm from every source is **capped at 3** (Combat section 5; [Abilities and Talents section 10.4](Abilities%20and%20Talents.md#104-protection-immunity-and-vulnerability-e01-d10)). **No unrestricted stacking** of armor, shields, natural armor, barriers or devices.
2. **No extra action and no extra reaction.** An item never gives one; it may be the means by which the **existing** reaction is used (section 5).
3. **No automatic quality bonus.** Workmanship and material give **no automatic bonus** ([Inventory Rules section 7](Inventory%20Rules.md); Crafting).
4. **No unapproved numerical value, resource pool or advancement currency.**
5. **Weight, cost and availability are the owning rules'**, not this file's.

**An over-strong item is rejected.** An item that exceeds a limit above, stacks protection past 3, creates an action or reaction, introduces an unapproved number or fails the balance review is **returned to the designer** (or sent to the owner if the designer is seeking an exception). Rejection is the method's outcome; there is no partial approval.

## 5. Shields (E16-M1-D02, binding clarification 9)

A shield is an item. **Its record distinguishes passive protection from active shield defense** and states:

| Record states | Content |
|---|---|
| **Coverage** | What the shield covers (for example the body, the bearer's front, an area), in the fiction's terms. No grid |
| **Passive protection** | Whether the shield, simply carried or worn as the record says, gives a protection rating **0 to 3** against named kinds of harm, **without any action or reaction** |
| **Active shield defense** | Whether the shield may be used to defend, and its **activation requirements** (held, readied, free hands, a stated posture) |
| **Interaction with reactions** | **Active shield defense consumes the character's one existing reaction**, declared **before the roll** under the existing defense rules. It never adds a reaction |
| **Protection value** | Supplied by the game profile within **0 to 3** and **owner approved**; the Foundation supplies none |

**Rules.**

- **Combined harm protection stays capped at 3.** A shield's protection, whether passive or active, counts **inside the cap** with armor and everything else.
- **No duplicate defensive benefit.** For one attack, the character gets **passive protection or active defense, not both** of the same shield. Where active defense is used, it **replaces** the shield's passive benefit for that attack; it does not add to it.
- **No additional reaction.** A character with a shield still has one reaction per round.
- A shield with no active-defense statement gives passive protection only. A shield with no passive statement gives protection only when used actively.
- Shields of **magical, natural or technological** origin follow the same rules and the same cap ([Combat section 5](Combat.md)); they stack with nothing past 3.

## 6. Item properties (E16-M1-D03)

A special property of an item is an **item-borne E03 ability record** (Category equipment or item-borne). **The Foundation supplies no property list and no value table.** Its value is set by comparison (section 3, step 4) and must stay inside the existing limits; **anything beyond needs owner approval.** The record's **Prerequisites** states whether the ability continues if the source item is destroyed; the item rules handle the item ([Abilities and Talents section 12.4](Abilities%20and%20Talents.md#124-duplicate-acquisition)). Equipment extensions for enchanted, cybernetic and advanced items **remain "proposed equipment extensions, not approved item mechanics"** ([Inventory Rules section 10](Inventory%20Rules.md)) until E05, E14, E15 and E16-M2 are accepted: an item may not use them here.

## 7. Resources and the item (RD-022)

- **Operator resources** (personal endurance, stress, approved ability resources) and **equipment resources** (fuel, ammunition, charges, power, consumables) are distinct. A successful operator check does not supply missing fuel or charges; a fully powered device does not confer training.
- Each operating procedure names the **resource owner**, the **consumption trigger**, the quantity or approved abstract check, the **replenishment** method and the **depletion consequence**. Use F17 inventory and RDA as appropriate. **No duplicate depletion check for the same consumption.**
- **Shared power is recorded once** at the supplying asset. Several devices draw from it; **do not copy the reserve.** Several operators do not multiply consumption unless their use causes it.
- **Depleted is not broken**, and **damaged is not empty**: depletion and condition are separate.
- Replenishment, repair, replacement and transfer use existing inventory and crafting procedures. **No self-sustaining loops** and no automatic refill on transfer.

## 8. Condition, wear and durability (E16-M1-D01)

The proposed 1 to 5 durability and repairability scale is **retired** (CF-172). It was proposed only and was never approved. **Wear and damage use the existing condition states** (Usable, Degraded, Unusable; [Inventory Rules section 6](Inventory%20Rules.md)) and the existing F21 repair step (an ordinary successful repair restores one condition step). The equipment record's **Durability** field refers to those applicable wear rules. The original proposal text is preserved in the [archive](../Archive/Superseded%20Material/E02-E16%20Wave%20Corrections.md). Workmanship stays distinct from condition.

## 9. Modification

Modifying an item creates a **revised record** under the existing crafting and repair rules (F21; Crafting). A modification **never** bypasses section 4: a modified item is re-checked by the method. A modification gives no automatic bonus.

## 10. Records and sheets

Use the existing equipment, weapon and recipe records and the [Equipment template](../Templates/EQUIPMENT-CATEGORY.md), which carries the design statements of this file. Only what is relevant is recorded. A shield's record carries the five statements of section 5.

## 11. Examples (non-normative; they approve nothing)

*[game value] marks something a game would supply.*

1. **Rebuilding an existing entry.** Taking an F12A weapon: concept, one harm profile, no property, compared with itself, resources none. The method reproduces the existing entry with no change. Every F12A entry must be reproducible this way.
2. **Shield with a reaction.** A held shield: passive protection none; active defense: activation held; uses the one reaction; protection [game value] 0 to 3, inside the cap.
3. **Shield without a reaction.** A strapped shield: passive protection [game value]; no active defense; no reaction.
4. **Over-strong item rejected.** An item adding protection 2 on top of armor 2 against the same harm: total capped at 3; if the designer claims 4, it is rejected.
5. **Shared reserve.** A device and a second device draw from one supplying asset; the reserve is recorded once.

## 12. Scenario tests that must remain true

1. Every F12A entry can be rebuilt with the method.
2. A shield with and without a reaction behaves as section 5 says; neither gives a second reaction.
3. An over-strong item is rejected.
4. Workmanship gives no automatic bonus.
5. Passive and active defense of one shield never both apply to one attack.
6. Depleted is not broken; damaged is not empty.
7. A game with no designer module uses its existing records unchanged.

## 13. Open items

| # | Item | Owner |
|---|---|---|
| 1 | Item catalogues, property values, shield values and prices | Games; owner |
| 2 | Enchantment integration and advanced equipment | E16-M2 |
| 3 | Technology device records and protective fields | E14 |
| 4 | Calibration and playtesting | Closing calibration and playtest work (FEX-40) |
