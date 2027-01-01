# Equipment Design

**Status of this file.** The E16 milestone E16-M1 (equipment creation method, item limits, shields and records, part 1) is **implemented and self-verified on 2026-12-24, independently verified by Atlas (corrections at `c246b0e`) and formally accepted by the owner (CF-218). Calibration, human playtesting, paper-play usability and final release acceptance remain outstanding.** Approval authority: owner decisions E16-M1-D01 to D03 (Option A each) of the [Wave 3 package](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/fd8cd9e03aa3b44dbf8cf020bae993791631c2ba/Development/E04-E10-E16-Wave-3-Consolidated-Owner-Decision-Package.md), binding clarification 9, and the approved research decision RD-022 (operator versus equipment resources), approved 2026-12-24 23:20Z and recorded as CF-172. Dependencies met: E01-M1 (accepted). **Part 2 (E16-M2: advanced equipment and enchantment integration, sections 14 to 25 below) is implemented and self-verified on 2026-12-25** under owner decisions E16-M2-D01 to D04 (Option A each, CF-252 to CF-255) and binding clarifications 13, 16, 23 to 28 where they apply (CF-244), after the owner accepted E05-M2 (CF-290); **it was independently verified by Atlas and formally accepted by the owner on 2026-12-25 (CF-291, accepted baseline `4357b84`); calibration, human playtesting, paper-play usability and final release acceptance remain outstanding.** SUP-2b is released by that acceptance.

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
| 2 | Enchantment integration and advanced equipment | Part 2 below (E16-M2, accepted CF-291) |
| 3 | Technology device records and protective fields | E14 |
| 4 | Calibration and playtesting | Closing calibration and playtest work (FEX-40) |

---

# Part 2. Advanced equipment and enchantment integration (E16-M2)

## 14. Scope and ownership (Part 2)

E16-M2 owns: the **valuation of an item that carries several advanced properties** (section 16); **modification of an item** (section 17); **materials** (section 18); and **applied substances and coatings** (section 19). It adds **no item, no catalogue, no property list, no material list, no tier, rarity score, power budget, value table, price or number.** The only numbers here are existing rules it cites.

It does **not** own: the enchantment record and its persistence ([Rituals and Enchantment](Rituals%20and%20Enchantment.md) Part 2), the device and power record ([Technology](Technology.md)), the substance record ([Alchemy, Curses and Corruption](Alchemy%20Curses%20and%20Corruption.md)), the recipe record ([Crafting](Crafting.md)), conditions and repair ([Inventory Rules](Inventory%20Rules.md)), or the cap of 3 and the one reaction ([Combat](Combat.md)). **Where this part and an owner differ, the owner governs.** The Part 1 method, limits and shield rules (sections 3 to 5) are unchanged.

**Switching.** Part 2 belongs to the same elective module row **E16-EQUIP**. A game that never designs an item with more than one advanced property needs no record from it.

## 15. Fixed principles (Part 2)

No item may exceed the Part 1 limits (section 4): four harm profiles, protection 0 to 3 with a total cap of 3 against a kind of harm from every source, no extra action or reaction, no automatic quality bonus, no unapproved number, pool or currency. **An item that fails any limit or the balance review is not available for play until the owner approves an exception.**

## 16. An item with several advanced properties (E16-M2-D01)

An item may carry several **advanced properties**: an **enchantment** (E05-M2), a **device function** (E14-M1 and E14-M2) and a **power source** (E14-M1), alongside ordinary properties.

1. **Value each property separately by the E16-M1 method** (section 3): concept, one of the four harm profiles or a protection rating, the property as an E03 ability record, comparison with the nearest existing entry, resources, record. **Record each property against its own source**: the enchantment on its enchantment record, the device on its device record, the power on its power source record.
2. **Then the whole item passes one collective balance review** under the E03 balance review ([Abilities and Talents section 13](Abilities%20and%20Talents.md#13-balance-review-e03-d14-rd-012)), looking at all its properties together: the cap of 3, the one reaction, action cost, resource ownership, opportunity cost and the 12 questions as they apply.
3. **Nothing stacks past the existing limits**, including the cap of 3 on harm protection and the stacking limits of Abilities and Talents section 9. **There is no item tier, rarity score or total-power number**, and no "power budget" is created.
4. **An item that fails the collective review is not available for play** until the owner approves an exception. There is no partial approval.
5. **Resources stay with their owners** (section 7): a charge belongs to the enchantment record, a power quantity to the power source, and **a depleted source is not a broken item**.

## 17. Modifying an item (E16-M2-D02)

1. **A modification is a crafting or UPT project** under the **existing F21 recipe record** ([Crafting](Crafting.md); [Universal Progress Tracking](Universal%20Progress%20Tracking.md)), producing a **changed record** that is **valued again by the same method** (sections 3 and 16).
2. **A modification never resets condition, repairs damage, replenishes charges or power, or removes a curse.** Repair is a separate F21 step (one condition step); replenishment is separate inventory and crafting procedure; **a curse is removed only by its own record** (Alchemy, Curses and Corruption section 8).
3. **Workmanship is kept** unless the record says otherwise; it gives no automatic bonus.
4. **An enchantment transferred or added** follows binding clarification 16 (Rituals and Enchantment sections 15 and 16: the record states whether the effect is suspended, destroyed or recoverable when the host is damaged or destroyed; transfer preserves charges, duration, restrictions and expenditure and never replenishes). **A power source or device added or changed** follows binding clarification 13 (Technology: independent, replaceable or shared; expenditure recorded at the supplying source; transfer and reconnection never replenish).
5. **No modification table** with fixed effects exists. Time and resources are the project's: the modifier's real hours and materials are recorded once.

## 18. Materials (E16-M2-D03)

1. **Materials are descriptive**: what the item is made of and how it is worked, in words.
2. **A material gives no automatic bonus**, to harm, protection, condition or anything else (section 4 rule 3).
3. **Any mechanical effect of a material is an E03 ability record** valued by the E16-M1 method (section 16 rule 1), approved like any other property.
4. **The Foundation supplies no material list, rarity or value table.** A game's materials are its own and the owner's approval.
5. Availability, price and scarcity are the owning economic rules' (Economics and Trade; Resource Depletion and Availability), not this file's.

## 19. Applied substances and coatings (E16-M2-D04, binding clarification 28)

1. **An applied substance or coating** (a poison on a blade, an oil on armor, a treated edge) gives the item a **temporary property from a consumed E09-M1 substance record**, **with the record's own duration and use**, **consumed once** and never recovered.
2. **Delivery is distinct from effect** (clarification 28). A **poisoned weapon delivers its ordinary weapon harm** under its own profile and may introduce a **separate exposure** governed by the existing poison procedures of the substance record. **The weapon's harm profile does not determine the poison's potency**, and the poison's effect does not change the weapon's harm profile.
3. **A new substance of the same kind replaces the earlier application** and **never stacks**; **the consumed substance is not recovered**. **Different effects** remain subject to the existing ability interaction, resistance and stacking rules.
4. **Enchantments and coatings are not automatically incompatible**: both may be present, each valued and recorded separately, together inside the limits of section 15.
5. **A cursed substance is an E09-M2 affliction record**; it is not a property of the item, and removal follows its own record.
6. **Harm.** The **ordinary weapon harm uses the weapon's existing profile** and the existing protection rules (cap of 3). **A separately delivered substance effect uses its own approved substance record and its governing exposure, resistance and harm procedures** (Alchemy, Curses and Corruption). **The weapon's harm profile does not determine the substance's potency.** Existing protection and stacking limits, single consumption, replacement of a same-kind application and compatibility with enchantments (rules 1 to 4) are unchanged. **No harm profile and no numerical value is introduced.**

## 20. Records and sheets (Part 2)

Use the existing equipment, weapon, recipe, enchantment, device, power source and substance records, and the [Advanced Item template](../Templates/ADVANCED-ITEM.md), which carries the statements of sections 16 to 19. Only what is relevant is recorded; an ordinary item carries nothing from this part.

## 21. Examples (non-normative; Part 2 approves nothing)

*[game value] marks something a game would supply.*

1. **An enchanted, powered blade.** A sword (an F12A entry), an enchantment (its record: charges, host-damage statement) and a device function (power from a replaceable source). Each is valued separately and recorded at its source; the whole is reviewed once; protection and harm stay inside the limits; no tier or number is created.
2. **An over-strong combination rejected.** An enchanted shield and a device field each give protection; together with armor they would exceed 3. The collective review rejects it until the owner approves an exception.
3. **Modifying an item.** A smith adds a device function to a helmet as a UPT project of a stated size, using the F21 recipe record. The helmet's condition, its charges and its curse (if any) are unchanged by the work; its new record is valued again.
4. **Material.** A blade "folded from river iron" has no bonus. A game that wants the folding to matter writes an E03 record and has it approved.
5. **A poisoned weapon.** The blade delivers its ordinary harm; the poison's exposure is separate and uses the substance record. A second application of the same poison replaces the first; the first is not recovered.
6. **An enchanted and coated item.** A coated enchanted blade works with both, inside the limits, each recorded once.

## 22. Scenario tests that must remain true

1. Each advanced property is valued separately by the E16-M1 method and recorded at its own source; the item passes one collective balance review.
2. Nothing stacks past the existing limits; the cap of 3 holds; there is no tier, rarity or power number.
3. An item that fails review is unavailable for play until the owner approves an exception.
4. A modification never resets condition, repairs damage, replenishes charges or power, or removes a curse.
5. A material gives no automatic bonus; any effect is an approved E03 record.
6. An applied substance is consumed once, replaces an earlier application of the same kind and does not stack; delivery and effect are separate.
7. Enchantments and coatings are not automatically incompatible.
8. Workmanship gives no automatic bonus; depleted is not broken; damaged is not empty.
9. A game with no designer module uses its existing records unchanged.

## 23. Interfaces (Part 2)

| Rule | Interface |
|---|---|
| Rituals and Enchantment (E05-M2) | Enchantment record, charges, host damage, transfer (clarification 16) |
| Technology (E14-M1, E14-M2) | Device and power source records (clarification 13); device-assisted checks |
| Information and World Activity Part 2 (SUP-2b) | Prototype of an advanced item: valuation and collective balance review before acceptance |
| Alchemy, Curses and Corruption (E09) | Substance and curse records |
| Crafting; Universal Progress Tracking | Modification as a project; repair |
| Combat | Cap of 3, one reaction, harm profiles |
| Abilities and Talents | Ability records, stacking (section 9), balance review (section 13) |
| Inventory Rules | Equipment record, condition states |
| Economics and Trade; Resource Depletion and Availability | Price, availability |

## 24. Judgment-call register (Part 2)

| # | Judgment | Where |
|---|---|---|
| J1 | The collective balance review is the E03 balance review applied to the whole item | Section 16 |
| J2 | A modification that adds an advanced property is re-valued from scratch | Section 17 |
| J3 | Delivery and effect of a coating are recorded as separate statements | Section 19 |

## 25. Acceptance and open items (Part 2)

Desk check (not verification or playtest): (a) every decision E16-M2-D01 to D04 has complete rules, a template, examples and tests; (b) a game that does not use the module has no burden; (c) one profile and several, any genre; (d) one authoritative state per property, resource and substance; (e) references resolve; (f) desk checks recorded in the Wave 6 evidence; (g) paper only.

| # | Open item | Owner |
|---|---|---|
| 1 | Item catalogues, property values, material lists, prices | Games; owner |
| 2 | Calibration, human playtesting and paper-play usability of Part 2 (verification and acceptance complete, CF-291) | Owner; closing calibration (FEX-40) |

