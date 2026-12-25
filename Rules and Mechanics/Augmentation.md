# Cybernetics and Augmentation

**Status of this file.** Part 1, cybernetics and augmentation (E15-M1), is **implemented and self-verified on 2026-12-25, independently verified by Atlas and formally accepted by the owner on 2026-12-25 (CF-290, accepted baseline `e0c5ca6`). Calibration, human playtesting, paper-play usability and final release acceptance remain outstanding.** Approval authority: owner decisions E15-M1-D01 to D03 (Option A each, CF-238 to CF-240) and binding clarification 21, within the Wave 5 approval CF-221 (2026-12-25). Dependencies met: E01-M1, E03-M1, E14-M1 and E16-M1 (accepted). Refinements of augmentation beyond the first version are **not** authorized by this approval.

**What this file is.** One optional module that says **how an augmentation is recorded, installed, powered, maintained, removed and failed**, and how it differs from a natural capability. It defines **no augmentation, no humanity or sanity score, no universal limit, no failure roll and no number.** The only numbers in this file are existing rules it cites.

**Classification.** Framework: owner-approved decisions. Calibration and human playtesting are **outstanding** and mandatory before final mechanical acceptance. Nothing here approves an augmentation, a limit or an exception.

**Fixed principles.** D100 and D20 remain the primary dice. Skills remain the core. Play stays theater of the mind. Bookkeeping stays minimal. Everything works on paper. The module adds **no die, humanity or sanity track, pool, attribute track, action category, extra action or software.**

---

## 1. Scope and ownership

E15-M1 owns: the **augmentation record**; the **four kinds of function** an augmentation may have; **installation** and **removal**; **upkeep and failure**; and the rule that an augmentation keeps **learned abilities** and **never heals or replenishes**. It does **not** own: species and physiology ([Species and Physiology](Species%20and%20Physiology.md)); the ability record ([Abilities and Talents](Abilities%20and%20Talents.md)); the item and design rules ([Inventory Rules](Inventory%20Rules.md), [Equipment Design](Equipment%20Design.md)); devices and power ([Technology](Technology.md)); injury and recovery ([Injuries and Recovery](Injuries%20and%20Recovery.md)); identity after transfer or copying ([Summoning and Transformation section 6](Summoning%20and%20Transformation.md#6-identity-restored-copied-or-transferred-e08-m1-d02)); or psychic consent ([Psychic Abilities](Psychic%20Abilities.md)).

## 2. Module status and switching

**Elective, off by default, available in every preset** (Optional Rules row **E15-AUG**). A game with no augmentation has no augmentation record. Disabling talents or disadvantages never disables it. The module works for **powered, unpowered, biological and magical** augmentation alike: one record (section 3), with the source label of Divine and Supernatural Abilities section 6.

## 3. The augmentation record (E15-M1-D02)

An augmentation is an **item record** (Inventory Rules section 3; the equipment record and its compatibility fields) whose **functions are E03 ability records** where a function does something beyond the ordinary use of the body or item. It uses the **existing Base and Modifier recording** of Attributes: **Base is permanent, Modifier is temporary, Effective is their sum**; an augmentation's effect on an attribute is a **temporary Modifier while it works** (a permanent change belongs to a species profile, not to an installed item), and **counts once** inside the stacking limits (Abilities and Talents section 9).

**One record for every kind.** A powered cybernetic, an unpowered prosthesis, a grafted biological part and a magical graft are all written the same way; the record's **source label** says which.

### 3.1 Four kinds of function (binding clarification 21)

Each function of an augmentation states **which of four kinds it is**, because each is checked differently:

| Kind | Meaning | What the record does |
|---|---|---|
| **Restored natural functionality** | The augmentation **restores a capability the character naturally had or would have** (a replacement limb, an eye, hearing) | **Adds nothing.** A restorative prosthesis **restores only the capabilities it explicitly replaces** and the record lists them; it grants no extra capability, and restoring a capability is not an enhancement |
| **Enhanced functionality** | A capability the character naturally has is **improved** | An **E03 ability record** (Modifier, access or stated use) that **passes the balance review** (Abilities and Talents section 13) |
| **Entirely new functionality** | A capability the character did not and could not have | An **E03 ability record** that **passes the balance review**, with the stated consequences for consent and counterplay |
| **Functionality dependent on power or maintenance** | Any of the above that **works only while powered, supplied or maintained** | The record **adds the power and maintenance entries** (section 6); the function exists only while they are met |

A function may be of more than one kind (a limb that restores the natural arm and adds a tool is two functions). **The record separates them** so the restoration is never counted as an enhancement and an enhancement is never hidden inside a restoration.

### 3.2 What the record states

The item record states **compatibility** (what it can be installed in or with), **limits on amount or legal status** as **game values**, its **condition** (Usable, Degraded, Unusable), and the **installation and removal** entries (sections 4 and 5). Each function's ability record states, in its existing fields, activation, effect, duration, resistance (Abilities and Talents section 10.5) if used on an unwilling target, and the **balance-review statement**. **Natural attacks and protection** an augmentation adds use the **four existing harm profiles** and stay **inside the cap of 3** (Equipment Design section 4); an augmentation **never gives an extra action or reaction** (Abilities and Talents section 6).

## 4. Installation (E15-M1-D01)

1. **Installation is a UPT project** under the **skill the record names** (surgery, engineering, a trade; whatever the game's profile states), **declared before work begins** ([Universal Progress Tracking](Universal%20Progress%20Tracking.md) section 4), with the size, work interval and completion conditions UPT sets. **No separate installation roll** is added; completion never allows a second roll.
2. **A recovery period follows**, under the **existing Injuries and Recovery rules**: installation that cuts, grafts or implants is treated by the record as the **injury or condition it causes** (stated in the record) and heals only by recovery or a healing effect. **Installation never heals** anything by itself and **never replenishes any resource** (binding clarification 21).
3. **Compatibility is stated in the item record.** An installation that is incompatible is **not feasible** (the fifth access gate, Abilities and Talents section 12.1).
4. **Limits on the amount** a character may carry or on **legal status** are **game values** written in the game's profile and approved there. **The Foundation approves no humanity, sanity or morality score** and **no universal augmentation limit**. A game that wants a limit writes it as a count, a compatibility or a legal status, **never as a score that changes how the character is played**.
5. **Consent.** A player character is augmented **only with the player's agreement**; an augmentation that affects the mind, perception or behavior follows the **psychic safeguards** (Psychic Abilities section 4; Summoning and Transformation section 14): **it never decides the player's actions or beliefs**, and any lasting burden is an **affliction record** (Psychology section 8). **One cause is charged once.**
6. **A non-player being** may be augmented as the GM states the fiction; the shared rules still apply.
7. **Cost and availability** are the item's reference value and availability (Inventory Rules; Campaign Profiles); the Foundation supplies no price.

## 5. Natural versus augmented, removal and replacement (E15-M1-D02, binding clarification 21)

1. **A prosthesis that restores a natural ability adds nothing.** The character with a restored limb has the capability the limb would give, no more, and the **Base attributes are the character's own**.
2. **Removal, replacement and failure preserve** the **applicable injuries, conditions, learned abilities and resource expenditure.** An injury or condition the character carries stays; a skill the character learned **stays learned** (**removal keeps learned skill**); a resource already spent stays spent.
3. **Installation and removal never provide automatic healing or resource replenishment** (binding clarification 21). A character whose augmentation is removed does not heal and does not lose anything the record does not state.
4. **Removal.** The record states what **removal** costs (a UPT project of a stated size under the skill it names, and its recovery as an injury or condition) and what it leaves: the original natural function **if one remains**, or **nothing** if the augmentation replaced a lost function. A removal that would leave the character **worse than before the augmentation** is stated in the record; it is **not decided at the table by surprise**.
5. **Replacement** is a removal and an installation; each follows this section and section 4, and **nothing is duplicated**: the old item leaves, the new one arrives, in the record's stated order.
6. **Learned abilities attached to an augmentation.** A character may have **learned** a skill through using the augmentation; that **skill is the character's own** (Skills; Advancement) and remains if the item goes. An ability the augmentation *itself* supplies (a function) goes with it. The record states which is which; **an unclassified grant is incomplete and unavailable** (the rule that applies to class grants, Classes and Specializations).
7. **Identity.** An augmentation does not change who the character is. **Transferring or copying a mind into a body or device** is an **identity method** and follows Summoning and Transformation section 6: **no method is on by default**, the four statements are made before play, and **a copy never doubles possessions, advancement or standing**.
8. **Attribute limits.** An augmentation's Modifiers **cannot raise a player character past the player-character attribute limit** (creation limits and the natural advancement ceiling of 100) unless the game's profile writes an **approved exception**; an attribute above 100 belongs only to a creature record (NPCs E10.10).

## 6. Power, upkeep and failure (E15-M1-D03)

1. **Condition uses the existing states** (Usable, Degraded, Unusable; Inventory Rules section 6). **Degraded** and **Unusable** have the effects the record states; **repair uses F21** (an ordinary successful repair restores one condition step; Equipment Design section 8).
2. **Power uses the E14-M1 records**: independent, replaceable or shared sources, recorded **at the actual supplying source** (Technology section 5). **Depleted is not broken, and damaged is not empty.** A function that depends on power **stops while the source is empty and resumes when it is supplied**; it never "loses charge" by being installed or removed. A **shared reserve** (an augmentation drawing from a vehicle, a field, an implant bank) is **one record**.
3. **Maintenance is the existing upkeep rule for equipment** (Inventory Rules; Crafting): upkeep is a recorded requirement; **missed maintenance** has the effect the record states (an entry in condition), never a hidden roll.
4. **Failure applies the record's stated effect.** There is **no automatic Health loss** and **no failure number**. A failure the record names (a limb that locks, a sense that dims) is a **condition or a stated restriction**; a **complication** is only the GM's offer for a stated trigger (Abilities and Talents section 19).
5. **No universal failure roll** is added. Where a function's use is uncertain, the **one governing resolution procedure** of its activation applies (Abilities and Talents section 5).
6. **An augmentation used against its owner** (hacking, jamming, a curse placed through it) is an **effect with its three resistance statements** (Abilities and Talents section 10.5) or an **affliction record** (Alchemy, Curses and Corruption section 8), **never a control of the player's decisions**.
7. **Operator and equipment resources stay distinct** (RD-022): the character's own checks never supply an empty source; a fully powered augmentation never confers training.

## 7. Records and sheets

The character's sheet carries, only where the module is used, the augmentations installed (by name), each with its **condition**, its **source of power** (by name) and any **maintenance due**. The [Augmentation record template](../Templates/AUGMENTATION.md) carries the record. A character with none carries nothing.

## 8. Examples (non-normative; they approve nothing)

*[game value] marks something a game would supply.*

1. **A replacement arm.** Restored natural functionality only: it restores grasp and strength as the original; it adds nothing. The record lists what it replaces. Installation is a UPT project; recovery as the injury the record states.
2. **A grafted tool in the same arm.** An enhancement or new function, a separate E03 record that passes the balance review; **separate from the restoration**; it needs power [game value].
3. **A powered eye.** Restored sight plus an entirely new function (low-light seeing) that depends on power; depleted, the new function stops, the restored sight stays.
4. **Removal.** The character keeps what they learned (a skill built using the arm); the function the arm supplied goes; no healing, no replenishment.
5. **Failure.** The arm becomes Degraded; the record says it locks until repaired; no Health is lost; no roll.
6. **Mind transfer into a body.** An identity method: not on by default; four statements made before play; a copy never doubles possessions.
7. **A limit.** A game writes a compatibility and a legal status [game values]; no score of humanity exists.

## 9. Scenario tests that must remain true

1. One record serves powered, unpowered, biological and magical augmentation; each function states one of the four kinds.
2. A restorative prosthesis restores only the capabilities it explicitly replaces and adds nothing.
3. An enhancement and an entirely new function each pass the balance review; neither exceeds the cap of 3 or gives an extra action.
4. Installation is a UPT project; recovery follows the Injuries rules; installation and removal never heal or replenish anything.
5. No humanity, sanity or morality score and no universal limit exist; limits are game values.
6. Removal, replacement and failure preserve injuries, conditions, learned abilities and resource expenditure; removal keeps learned skill.
7. Failure applies the record's stated effect; there is no automatic Health loss and no failure number.
8. Power uses the E14-M1 records; depleted is not broken; a shared reserve is one record.
9. A player is augmented only with agreement; no augmentation decides a player's actions or beliefs.

## 10. Open items

| # | Item | Owner |
|---|---|---|
| 1 | Every augmentation, limit, legal status, installation project and failure effect is written by a game and approved there | Games; owner |
| 2 | Calibration and playtesting | Closing calibration and playtest work (FEX-40) |
