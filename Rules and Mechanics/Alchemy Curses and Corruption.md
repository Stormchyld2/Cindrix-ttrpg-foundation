# Alchemy, Curses and Corruption

**Status of this file.** The E09 milestones E09-M1 (alchemy) and E09-M2 (curses and corruption) are **implemented on 2026-12-24, independently verified by Atlas (including three targeted corrections at `72f1857`) and formally accepted by the owner on 2026-12-25 (CF-220), both milestones. Calibration, human playtesting, paper-play usability and final release acceptance remain outstanding.** Approval authority: owner decisions E09-M1-D01, E09-M2-D01 and E09-M2-D02 (Option A each, CF-208 to CF-210) within the Wave 4 approval CF-195, released 2026-12-24 (CF-218). Dependencies met: E03-M1 (accepted), E16-M1 (accepted) for E09-M1; E03-M1 and E04-M1 (accepted) for E09-M2.

**What this file is.** Two optional modules in one file: **alchemical substances** as item records whose effects are ability records (Part 1), and **curses and corruption** as affliction records (Part 2). It defines **no substance, recipe, curse, corruption, shelf-life value, rating or number.** The only numbers in this file are existing rules it cites.

**Classification.** Framework: owner-approved decisions. Calibration and human playtesting are **outstanding** and mandatory before final mechanical acceptance. Nothing here approves a substance, a curse, a number or an exception.

**Fixed principles.** D100 and D20 remain the primary dice. Skills remain the core. Play stays theater of the mind. Bookkeeping stays minimal. Everything works on paper. **No universal shelf-life or potency scale, no curse rating, no corruption meter, no sanity pool, no morality score.** The modules add no die, pool, level, track, action category or software.

---

## 1. Scope and ownership

E09 owns: the **substance record** and its use (Part 1); the **curse record**, **removal** and the treatment of **corruption** (Part 2). It does **not** own: the item and stock rules ([Inventory Rules](Inventory%20Rules.md)), crafting and workmanship ([Crafting](Crafting.md)), the ability record ([Abilities and Talents](Abilities%20and%20Talents.md)), the affliction record format ([Disease section 8](Disease.md)), ordinary stress and persistent conditions ([Psychology](Psychology.md)), or any catalogue or recipe.

## 2. Module status and switching

**Two elective modules, off by default, available in every preset** (Optional Rules rows **E09-ALCHEMY** and **E09-CURSE**). A game with neither has no substance record, no curse and no corruption. The modules are independent. Disabling talents or disadvantages disables neither.

---

# Part 1. Alchemy (E09-M1)

## 3. The substance record (E09-M1-D01)

An alchemical substance is an **item**: an **F17 or F21 item record** (equipment record, [Inventory Rules section 3](Inventory%20Rules.md); crafting and recipe records, [Crafting](Crafting.md)), whose **effect is an E03 ability record** ([Abilities and Talents](Abilities%20and%20Talents.md)). No new kind of record exists.

| Where | What |
|---|---|
| **Item record (F17/F21)** | Identity, category (a consumable), quantity and unit, availability, reference value, provenance, **condition** and the **shelf life** entry below |
| **Ability record (E03)** | The effect, activation (consumption), duration, resistance statements (Abilities and Talents section 10.5), interactions, stacking, restrictions, recovery |

The method for **writing a new substance** is the item-design method of [Equipment Design section 3](Equipment%20Design.md) (the effect is a property compared with the nearest existing entry and kept inside existing limits).

## 4. Using and consuming a substance

1. **A dose is consumed once.** A dose consumed, applied or thrown is spent when used; it is never both consumed and kept. Stock is counted under the existing inventory rules (exact, fixed or abstract). **No duplicate depletion check for the same consumption.**
2. **Consumable and condition states.** Use the existing consumable rules and the three condition states (Usable, Degraded, Unusable; Inventory Rules section 6).
3. **Shelf life is a stated record entry as a game value**, not a new decay clock. The record says how long a substance stays Usable and what Degraded and Unusable mean for it, **or says it does not spoil.** No universal shelf-life scale, no mandatory decay roll and no new clock exist.
4. **Healing stays HP only.** A substance that heals restores HP and **an injury remains** (Magic section 9; Injuries and Recovery). A game that wants a substance to treat injury writes an **owner-approved exception** in its profile.
5. **Quality follows F21 workmanship** (Basic, Standard, Superior, Exceptional; [Crafting](Crafting.md)) and gives **no automatic bonus**; workmanship, condition, rarity and effect are distinct.
6. **Resistance and protection.** A substance imposing a non-harm effect on an unwilling target states the three statements of the shared resistance procedure; harm it causes uses the existing harm rules and protection stays inside the cap of 3. A poison or toxic substance uses the disease and exposure rules (Disease section 7).
7. **Operator and equipment resources stay distinct** (RD-022): a successful brewing check does not supply missing ingredients, and a stocked kit does not confer training. Ingredients are consumed at the boundaries the record states.
8. **Preparation** (brewing, distilling, compounding) is crafting: it uses the existing crafting rules and, where the work is extended, UPT. **Alchemy adds no creation check of its own.**

## 5. Records and sheets (Part 1)

A substance is an item line on the inventory sheet; its effect is an ability record. The existing equipment record and the [Ability template](../Templates/ABILITY.md) carry them.

## 6. Examples and tests (non-normative; Part 1)

*[game value] marks something a game would supply.*

1. **A restorative draught.** Item record: consumable, [game value] shelf life. Ability record: consumed; restores HP only; the character's injury remains.
2. **A stored draught.** Shelf life lapses to Degraded then Unusable as the record states; no decay roll.
3. **A thrown irritant.** Consumed once on use; its non-harm effect on an unwilling target states the three resistance statements.

**Tests that must remain true.** A dose is consumed once. A healing substance leaves the injury. Quality gives no bonus. No shelf-life scale exists. A game with no alchemy has no substance record.

---

# Part 2. Curses and corruption (E09-M2)

## 7. What this part covers

Part 2 covers **a supernatural condition that restricts or burdens a character over time**: a **curse** (placed on a target by an effect or source) and **corruption** (a lasting change from exposure to a supernatural influence). **Neither is ordinary mental illness**; neither introduces a sanity pool or a morality score. A supernatural affliction **may use the affliction framework where appropriate**, but not every curse is a biological disease (Disease section 8).

## 8. The curse record (E09-M2-D01)

A curse is an **E03 ability record plus the existing affliction record** (Disease section 8). The ability record names the source, the acquisition (how it is placed), the effect, duration, maintenance and termination; the **affliction record** is written with the existing fields, used as follows:

| Affliction field | Use for a curse |
|---|---|
| Identifier and name | Stable reference |
| Classification | **Supernatural** |
| Susceptibility | Who can and cannot be affected (a species profile names what cannot) |
| Exposure route | How the curse is placed (a spoken word, a touch, a broken oath, a site) |
| **Resistance** | **The three statements** of Abilities and Talents section 10.5 (procedure, governing attribute, outcome determination); not interchangeable at the GM's discretion |
| Incubation | Delay, if any |
| Potency | The applicable harm profile, **only where the curse causes harm** |
| Intervals | Frequency and duration of effects |
| Symptoms and conditions | The effect, **using existing conditions where one fits** |
| Treatment | What may ease it |
| Prevention | Protection |
| **Removal conditions** | **The curse's own terms**, or **an effect that names its source** (Divine and Supernatural Abilities section 6). **A curse with no removal condition is incomplete and unavailable** |
| Complications | Explicit additional consequences |

**Limits.**

1. **A curse never forces a player's choices.** It may impose a condition, a restriction or a complication within the existing rules; it never decides what the player has the character do or believe. Control of a character's actions needs an explicit owner-approved profile negotiated under the Psychology rules.
2. **A curse never charges the same cause twice.** One event charges stress **or** an affliction, never both; a curse and a persistent condition for the same event are one record.
3. **No curse rating, no removal roll type** and no universal curse resistance exist.
4. **Removal by source.** An effect that removes a curse **names the source it affects**; a removal effect aimed at one source does not remove another's curse. The curse is removed **by its own terms** (a task completed, a debt paid, an oath released) **or** by such an effect.

## 9. Corruption (E09-M2-D02)

**No universal corruption meter.** Corruption is a **profile-defined affliction record**: its **cause**, its **effect**, **stages if the game wants any**, and **how it ends**.

- A game that wants a **progress track** uses an **existing UPT track** (sizes 4, 6, 8 or 12 as UPT sets them) and **approves its size**; the Foundation approves none.
- Corruption **never forces a player's choices** and **never substitutes for stress**: ordinary pressure stays Psychology, and supernatural exposure is a separate affliction that does not automatically duplicate penalties (Psychology section 7).
- **No sanity pool, no morality score and no Faith attribute** exist.
- **Exposure is counted once**: exposure to the same cause charges one affliction record and one set of effects, whether it arrives through a hazard (the hazard record) or an ability.

## 10. Interfaces

| Rule | Interface |
|---|---|
| [Disease](Disease.md) section 8 | The affliction record fields used for curses and corruption |
| [Psychology](Psychology.md) sections 7 and 8 | Supernatural fear kept apart from stress; persistent conditions are agreed |
| [Divine and Supernatural Abilities](Divine%20and%20Supernatural%20Abilities.md) | Source labels and counteracting by source |
| [Universal Progress Tracking](Universal%20Progress%20Tracking.md) | The only progress mechanic, if a game wants stages |
| [Abilities and Talents](Abilities%20and%20Talents.md) | The curse's ability record; resistance 10.5 |

## 11. Records and sheets (Part 2)

A character's sheet carries an active curse or corruption as an affliction record line: its source, effect, review or removal condition. A character with none carries nothing.

## 12. Examples (non-normative; Part 2 approves nothing)

*[game value] marks something a game would supply.*

1. **A curse placed by a broken oath.** Source: a stated oath; effect: the existing condition [game value] applies in a named place; removal: the oath released **or** an effect that names that source.
2. **Corruption from a site.** Cause: lingering exposure; stages: none; effect: one stated restriction; it ends when the character leaves and a stated rite is performed. No meter.
3. **A game that wants three stages.** An existing UPT track of an approved size; each stage is a stated condition; it never decides a player's actions.
4. **A disease and a curse from one event.** Two records only if their causes differ; the same cause is charged once.

## 13. Scenario tests that must remain true

1. A curse is an ability record plus one affliction record with removal conditions; without them it is unavailable.
2. A curse never forces a player's choices and never charges stress and an affliction for one event.
3. Removal by an effect requires the effect to name the source.
4. No universal corruption meter, sanity pool or morality score exists.
5. A UPT track for corruption exists only where a game approves its size.
6. A game with no curses and no corruption has no such record.

## 14. Open items

| # | Item | Owner |
|---|---|---|
| 1 | Every substance, curse, corruption, shelf-life value and removal condition is written by a game and approved there | Games; owner |
| 2 | Hazard definitions for exposure sources | The existing hazard record |
| 3 | Calibration and playtesting | Closing calibration and playtest work (FEX-40) |
