# Technology

**Status of this file.** Part 1, technology levels, the device record and power (E14-M1), is **implemented and self-verified on 2026-12-24; independent verification and the owner's formal acceptance are outstanding. It is not accepted and not closed.** Approval authority: owner decisions E14-M1-D01 and D02 (Option A each, CF-213 and CF-214), binding clarification 13, within the Wave 4 approval CF-195, released 2026-12-24 (CF-218), and the approved research decision RD-022 (operator versus equipment resources). Dependencies met: E01-M1 and E16-M1 (accepted). **Part 2, robots and AI as records, virtual scenes, protective fields and device-assisted checks (E14-M2), is not developed** and is not authorized by this approval.

**What this file is.** One optional module that says **what a technology level is, how a device is recorded, and how power is supplied and spent**. It defines **no technology, device, level scale, energy unit, catalogue or number.** The only numbers in this file are existing rules it cites.

**Classification.** Framework: owner-approved decisions. Calibration and human playtesting are **outstanding** and mandatory before final mechanical acceptance. Nothing here approves a device, a power value or an exception.

**Fixed principles.** D100 and D20 remain the primary dice. Skills remain the core. Play stays theater of the mind. Bookkeeping stays minimal. Everything works on paper and **no software is ever required.** The module adds **no die, universal power unit, currency, level, track, action category or software.**

---

# Part 1. Technology levels, devices and power (E14-M1)

## 1. Scope and ownership

E14-M1 owns: the meaning of a **technology level**; the **device record**; the **power source record**; and the **shared-power rules**. It does **not** own: the equipment, inventory and crafting records ([Inventory Rules](Inventory%20Rules.md), [Crafting](Crafting.md)), the item design method and shields ([Equipment Design](Equipment%20Design.md)), the ability record ([Abilities and Talents](Abilities%20and%20Talents.md)), availability, economy and supply settings ([Campaign Profiles](Campaign%20Profiles.md), CF-027, CF-044) or robots, AI, virtual scenes, protective fields and device-assisted checks (E14-M2).

## 2. Module status and switching

**Elective, off by default, available in every preset** (Optional Rules row **E14-TECH**). A game with no advanced technology uses its ordinary equipment and has no device, power or level field. Disabling talents or disadvantages never disables this module.

## 3. What a technology level is (E14-M1-D01)

**A technology level is a descriptive profile label** for what exists in a setting (for example "pre-industrial", "industrial", "orbital", or a game's own word). **A game may use no level, one level or mixed levels by region.**

- **A level never overrides availability, economy or supply settings** (CF-044): whether an item is available, what it costs and how it is supplied are separate, independent domain selections (Campaign Profiles).
- **The Foundation supplies no numbered scale** and no list of what each level contains; a game states its levels and what each contains.
- A level label is a note on a setting, region or item; it grants no modifier and no ability.

## 4. The device record (E14-M1-D02)

**A device is an item record whose function is an E03 ability record** where it does something beyond ordinary use. **Ordinary equipment remains an ordinary item record where no ability record is needed** (binding clarification 13): a lamp, a tool or a radio whose use is the ordinary rules needs no ability record and no device record.

| Record | Carries |
|---|---|
| **Item record** ([Inventory Rules section 3](Inventory%20Rules.md)) | Identity, category, mass, condition (Usable, Degraded, Unusable), requirements, compatibility, **resource consumption**, maintenance, reference value, availability |
| **Ability record** (E03) | What the device does: activation, action cost, effect, duration, resistance statements, interactions, restrictions |
| **Technology level (optional)** | A descriptive label (section 3) |

The method for writing a new device is the item-design method of [Equipment Design](Equipment%20Design.md): compare with the nearest existing entry, stay inside existing limits (protection 0 to 3 and the cap of 3, four harm profiles), no extra action or reaction. **A device never gives an extra action; operator and device actions stay distinct** (RD-022 item 8).

## 5. The power source record (E14-M1-D02, binding clarification 13)

A **power source** is a **record** that states **its capacity and who draws on it.** It is held **at the supplying asset**. **The Foundation approves no universal energy unit:** amounts are **game values** in units the game states.

**Three kinds of power arrangement are supported:**

| Arrangement | Rule |
|---|---|
| **Independent** | A device carries its own source (a charge, a cell, a fuel tank). Expenditure is recorded at that source |
| **Replaceable** | A source may be removed and replaced (a cell swapped, a tank refilled). The new source has **its own** capacity and current quantity; **removing a source does not carry its charge to another** |
| **Shared** | One source supplies several devices (a generator feeding three devices is **one reserve, recorded once**). Each device draws against that **one actual reserve** |

**Rules for every arrangement.**

1. **Expenditure is recorded against the actual supplying source** (RD-022 items 4 and 5): no device keeps a private copy of the reserve, and **no duplicate depletion check** is made for the same consumption.
2. **Transfer, disconnection and reconnection never duplicate or replenish resources.** Moving a source to another device moves what it has; disconnecting does not refill it; reconnecting does not restore what was spent; copying a record does not copy the charge.
3. **Several operators do not multiply consumption** unless their actual use causes it. One operator using several devices pays only distinct applicable personal costs.
4. **Operator and equipment resources stay distinct** (RD-022 items 1 and 2): a successful operator check does not supply missing power; a fully powered device does not confer training.
5. **Depleted is not broken, and damaged is not empty** (RD-022 item 7): depletion and condition are separate. A depleted device is simply unpowered until resupplied; a damaged device keeps its charge.
6. **Replenishment, repair, replacement and transfer use existing inventory and crafting procedures** (F17, F21). **No self-sustaining loops:** a recharge needs a defined source and cost, and there is no automatic refill on transfer.
7. **When one prerequisite fails while others remain**, the record states the consequence: an operator may remain capable while the equipment is disabled; a device functions only while its power, its condition and its operator requirement are met.
8. **Reuse the existing accounting.** Use F17 inventory and RDA exact, fixed or abstract tracking as appropriate and proportionate (RD-022 item 4); reserve and consume at the boundaries the record states.

## 6. Records and sheets

The sheet carries a device as an inventory line, with its source (by name) and the **current** quantity at the **supplying asset**; a shared reserve is written **once** at the asset that supplies it. A character with no devices carries nothing. The [Device template](../Templates/DEVICE.md) carries the record.

## 7. Examples (non-normative; they approve nothing)

*[game value] marks something a game would supply.*

1. **No levels.** A game states none; ordinary equipment is ordinary.
2. **Mixed levels by region.** Region A's label is "industrial", region B's "orbital"; availability and prices are set separately.
3. **Independent power.** A handheld device with its own cell: spending is recorded at the cell. The operator's check does not supply a missing charge.
4. **Shared power.** One generator feeds a pump, a lamp and a lock: one reserve at the generator. Two operators using the lamp do not double its draw.
5. **Replaceable power.** The cell from the lamp is moved to the lock: it brings only what it has. Reconnecting the old one does not restore anything.
6. **Depleted, not broken.** A device with an empty source works again when a source is supplied; a damaged device with a full source is Degraded.
7. **Ordinary equipment.** A rope, a knife or a candle: item records only, no ability record.

## 8. Scenario tests that must remain true

1. A technology level never changes availability, economy or supply.
2. No universal energy unit and no numbered scale exist.
3. A shared reserve is one record; no duplicate copy exists.
4. Transfer, disconnection and reconnection never duplicate or replenish anything.
5. Depleted is not broken and damaged is not empty.
6. Operator resources and equipment resources are distinct.
7. A device gives no extra action; ordinary equipment needs no ability record.

## 9. Open items

| # | Item | Owner |
|---|---|---|
| 1 | Every technology level, device, power source and amount is written by a game and approved there | Games; owner |
| 2 | **Part 2, robots and AI as records, virtual scenes, protective fields and device-assisted checks (E14-M2)** | E14-M2 |
| 3 | Cybernetics and augmentation (E15) uses these records | E15 |
| 4 | Calibration and playtesting | Closing calibration and playtest work (FEX-40) |
