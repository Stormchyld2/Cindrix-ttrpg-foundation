# Environment Profiles

**Status of this file.** Part 1, environment profiles for water, air, vacuum and zero gravity (E12-Mb), is **implemented and self-verified on 2026-12-25, independently verified by Atlas and formally accepted by the owner on 2026-12-25 (CF-290, accepted baseline `e0c5ca6`). Calibration, human playtesting, paper-play usability and final release acceptance remain outstanding.** Approval authority: owner decisions E12-Mb-D01 to D03 (Option A each, CF-231 to CF-233) and binding clarification 19, within the Wave 5 approval CF-221 (2026-12-25), and the accepted unified exposure procedure of F19C. Dependencies met: E01-M1 and E14-M1 (accepted). **Falling, mounted, aerial and naval combat and vehicle combat are not covered**: they belong to E12-Ma and are not authorized by this approval.

**What this file is.** One optional module that says **how an environment other than ordinary surface air is written as a profile**: how a character moves, breathes, is exposed, communicates and acts there, and what equipment it needs. It defines **no environment modifier, no depth or height scale, no oxygen or breath tracker and no number.** The only numbers in this file are existing rules it cites.

**Classification.** Framework: owner-approved decisions. Calibration and human playtesting are **outstanding** and mandatory before final mechanical acceptance. Nothing here approves a profile, a modifier or an exception.

**Fixed principles.** D100 and D20 remain the primary dice. Skills remain the core. Play stays theater of the mind (no grid, no measured distance). Bookkeeping stays minimal. Everything works on paper. The module adds **no die, pool, tracker, action category, extra action or software.**

---

## 1. Scope and ownership

E12-Mb owns: the **environment profile** (what it states, section 3); how **depth, height and distance** are recorded **in words** (section 4); **exposure, protection and breathing support** in such environments (sections 5 and 6). It does **not** own: the exposure procedure and hazard adjudication ([Travel and Environment F19C](Travel%20and%20Environment.md#f19c--core-environmental-hazards)); harm and protection ([Combat](Combat.md)); injury ([Injuries and Recovery](Injuries%20and%20Recovery.md)); supplies and consumption ([Survival](Survival.md); [Resource Depletion and Availability](Resource%20Depletion%20and%20Availability.md)); devices and power ([Technology](Technology.md)); falling and vehicle, mounted, aerial or naval combat (E12-Ma).

## 2. Module status and switching

**Elective, off by default, available in every preset** (Optional Rules row **E12-ENV**). F19C remains a conditional core procedure whether or not the module is used: a campaign that never leaves ordinary surroundings needs no profile. A game with no such environment has no profile record. Disabling talents or disadvantages never disables it.

## 3. The environment profile (E12-Mb-D01)

A profile for **water, air (flight, high altitude), vacuum or zero gravity**, or any other environment a game names, is a record that states, **in words and game values**:

| The profile states | Content |
|---|---|
| **Movement mode** | How a character moves (swims, flies, floats, pushes off surfaces, walks), what the movement allowance buys, and what cannot be done while moving this way |
| **Breathing and exposure** | Whether the character can breathe, what the exposure is, and the **declared exposure interval** (a game value stated before the exposure is resolved, F19C) |
| **Communication** | What can be heard, seen or signalled (speech, gesture, equipment) |
| **Actions affected** | Which actions are impossible, harder or unchanged, each as a **condition, a stated restriction or a profile Modifier** |
| **Equipment needed** | What a character needs to operate there: breathing support, isolation, a vehicle, a device (E14), and the compatibility of ordinary equipment |

1. **Effects use existing channels:** conditions, exposure (F13 and F19C), existing penalty channels (a temporary attribute Modifier or a difficulty step, counted once; Abilities and Talents section 9) and **the protection cap of 3** for harm. **No new channel** is created.
2. **Any modifier value is a game profile value approved by the owner.** **The Foundation supplies no environment modifier**, no per-environment table and no "typical" value.
3. **One profile per environment, reused.** A profile is written once and reused wherever the environment appears.
4. **Where the profile is silent, the ordinary rules apply**: an action the profile does not name is unchanged.

## 4. Depth, height and distance in words (E12-Mb-D02)

**Position is recorded in words**, using the existing **range bands (engaged, near, far, out of reach)** and **narrative positions** (Combat). There is **no measured distance, no depth or height scale and no grid.**

1. **Depth, altitude and height** are narrative: "at the surface", "among the wreckage", "above the canopy", "outside the hull, tethered". A GM states what a character can reach or see from there.
2. **Movement uses the existing budget:** one movement allowance per round, with the existing **main-to-movement conversion** (Time and Actions). A profile may state that a movement mode makes a band harder to cross, as a stated condition or an owner-approved Modifier; it never adds a second movement allowance.
3. **Attacks and cover work as in Combat.** Ranged attacks use the existing range bands and cover rules; a profile may state that a band is unavailable to an attack (nothing carries through vacuum, say) in words.
4. **Falling is not covered here** ([Mounted and Vehicle Combat](Mounted%20and%20Vehicle%20Combat.md) section 6, E12-Ma). A fall in any environment uses the existing falling rules (Injuries and Recovery, Travel and Environment F19C).
5. **Large or three-dimensional positions** (above, below, inside) are narrative and may be recorded on the encounter sheet as words.

## 5. Exposure, isolation and protection (binding clarification 19)

**Three different things are kept apart.** A profile and an equipment record say which of them a thing does:

| Thing | Meaning | Rule |
|---|---|---|
| **Prevention of exposure** | The character is **not exposed** at all: sealed suit, sealed hull, breathing apparatus, a pressurized space, a physiological adaptation that makes the exposure not happen | **Not harm protection and not subject to the cap of 3.** It is **ordinary environmental isolation, breathing support or physiological prevention of exposure**; it works while its record says it works |
| **Resistance to exposure** | The character is exposed but **resists**: the CON D100 check of the F13 exposure procedure, with the result bands of F19C (standard success halves environmental harm, failure takes it in full, critical failure causes a complication) | The existing procedure; the **interval is a game value declared before the exposure** (F19C) |
| **Mitigation of resulting harm** | Harm happens and **protection reduces it**: armor, shields, a protective field, natural protection | **Harm protection, inside the cap of 3** (Combat protection cap; Equipment Design section 4). Protection applies only where it genuinely covers the harm type |

1. **The cap of 3 does not apply to prevention of exposure.** A sealed environment suit that prevents the exposure is not "3 points of protection" and is not counted against the cap; a suit that also gives a protection value against impacts counts that value inside the cap like any armor.
2. **Environmental protection does not automatically grant unrelated harm immunity.** A breathing apparatus does not protect against fire; a pressure suit does not stop a blade; an isolation field that stops cold does not stop radiation unless its record says each. **Immunity is only what the record states**, and a record that states a general immunity needs an owner-approved exception.
3. **Gear gives no automatic immunity** unless its record says so. A **damaged or depleted item protects as its condition and its reserve allow**: a Degraded suit may isolate worse as its record states; an Unusable suit does not isolate; a **depleted reserve** stops the support but does not break the item (Technology section 5, rule 5: depleted is not broken, damaged is not empty).
4. **Charging the same event once.** Drowning and suffocation for one inability to breathe are **one event** (F19C); vacuum exposure and decompression for the same cause are charged once; a hazard is counted once whether it comes from the environment or an ability (Alchemy, Curses and Corruption section 9).
5. **The existing hazard record** is used for any exposure source; this module defines no hazard.

## 6. Breathing support and reserves (no oxygen tracker)

**There is no dedicated oxygen, air or breath tracker** and no per-breath count. Breathing support is an **item record** or an **E14 device** (Technology) and is **recorded like any supply**:

1. **A limited reserve** (a tank, a charge, an air supply) is a **consumable or a power source recorded at the supplying asset**, in the unit the game states; it is **depleted by the existing resource-depletion procedures where they fit** (Resource Depletion and Availability Part 1: stepped depletion with a depletion check at the declared interval) or by the existing exact, fixed or abstract inventory counting (F17). **No second procedure is introduced.**
2. **Expenditure is recorded against the actual supplying source** once; **sharing a reserve** (two characters on one supply) records one reserve drawn by both, never two copies; transfer, disconnection and reconnection never duplicate or replenish it (Technology section 5).
3. **Holding breath** is a character's own ability: where a profile needs it, the profile states the declared interval and the CON D100 exposure procedure applies when it ends; **no breath pool** is added.
4. **Replenishment** uses the existing supply rules (F17, F20, F21). A reserve refilled is refilled once at a stated source and cost.
5. **A character whose support fails** is exposed; the exposure interval then starts as declared, and the ordinary exposure procedure applies. The GM gives meaningful warning before the interval (F19C).

## 7. Water, air, vacuum and zero gravity: prompts, not values

**These prompts help a game write a profile. They approve no value.**

- **Water.** Movement by swimming; breathing is a barrier without support; communication changes; heavy gear and armor may restrict movement (equipment compatibility). Exposure: drowning (F19C). Cold and pressure are further hazards named by the profile.
- **Air (flight, altitude).** Movement by flight or glide; falling belongs to E12-Ma; thin air, cold and wind may be exposures named by the profile.
- **Vacuum.** Nothing is carried by air: sound and some effects may be unavailable; exposure and isolation as section 5; temperature and radiation are separate hazards named by the profile.
- **Zero gravity.** Movement by pushing off surfaces; no footing; carried weight does not restrain but mass and inertia still matter in words; actions that need a stable base are affected by a stated condition; rest, equipment securing and spills are narrative.

## 8. Records and sheets

The profile is a short record (the [Environment profile template](../Templates/ENVIRONMENT-PROFILE.md)). A character's sheet carries, only where the module is used, the support equipment and any reserve in the ordinary inventory. A character with no such environment carries nothing.

## 9. Examples (non-normative; they approve nothing)

*[game value] marks something a game would supply.*

1. **A sealed hull.** A pressurized compartment is prevention of exposure for its occupants as long as it is intact; it is not counted against the cap of 3.
2. **A breathing apparatus with a limited reserve.** An item record with a reserve recorded at the item, depleted by the existing stepped depletion at the declared interval [game value]; when depleted the support stops and the item is not broken.
3. **A shared supply.** Two characters draw on one reserve: one record, drawn by both.
4. **A pressure suit.** It prevents the exposure; a separate armored layer gives a protection of [game value] against impacts inside the cap of 3; the suit is not immune to fire unless its record says so.
5. **A swim to a wreck.** Position in words (near the wreck, far from the surface); the movement allowance; the exposure interval declared before the check; CON D100 at the interval's end; standard success halves environmental harm.
6. **Zero gravity.** A character pushes off a surface; an action that needs footing carries a stated condition; no extra movement.

## 10. Scenario tests that must remain true

1. A profile states movement mode, breathing and exposure, communication, actions affected and equipment needed; the Foundation supplies no environment modifier.
2. Depth, height and distance are in words using the existing bands; there is no measured distance or grid.
3. Prevention of exposure, resistance to exposure and mitigation of harm are kept apart; the cap of 3 applies only to harm protection.
4. Environmental protection grants no unrelated harm immunity; gear gives no automatic immunity.
5. A depleted reserve stops the support and does not break the item; damage and depletion are separate.
6. There is no oxygen, air or breath tracker; reserves use existing depletion or inventory procedures and are recorded once at the supplying asset.
7. The exposure interval is a game value declared before the exposure; one inability to breathe charges one event.
8. Falling and vehicle, mounted, aerial and naval combat are not covered.

## 11. Open items

| # | Item | Owner |
|---|---|---|
| 1 | Every environment profile, modifier value, interval and exception is written by a game and approved there | Games; owner |
| 2 | Falling, mounted, aerial, naval and vehicle combat | E12-Ma |
| 3 | Hazard definitions for exposure sources | The existing hazard record |
| 4 | Calibration and playtesting | Closing calibration and playtest work (FEX-40) |
