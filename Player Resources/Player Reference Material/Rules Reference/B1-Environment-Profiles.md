# Rules Reference B1 — Environment Profiles (E12-Mb)

```
Aid: Rules Reference B1 — Environment Profiles | Kind: reference sheet
Audience: Shared
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-075 Environment Profiles (E12-Mb-D01 to D03, binding clarification 19; CF-231 to CF-233; accepted CF-290)
Modules required: optional module "Environment profiles" (Optional Rules row E12-ENV; elective, off by default, available in every preset)
Excluded when module disabled: yes
Status classes shown: Approved (framework). The Foundation supplies no profile, modifier, interval or exception. Calibration and playtesting outstanding.
This aid is derived. It is not rules authority.
```

Owning file: [Environment Profiles](../../../Rules%20and%20Mechanics/Environment%20Profiles.md). The module defines **no environment modifier, no depth or height scale, no oxygen or breath tracker and no number**; the only numbers are existing rules it cites. It adds no die, pool, tracker, action category, extra action or software. Calibration, human playtesting and paper-play usability are outstanding. Blank record: [Environment profile template](../../../Templates/ENVIRONMENT-PROFILE.md).

## 1. Status
Elective, off by default, available in every preset. The core exposure procedure ([B1-Travel-Environment section 5](B1-Travel-Environment.md#5-environmental-hazards-f19c-f19c1)) remains a conditional core procedure whether or not the module is used: a campaign that never leaves ordinary surroundings needs no profile. A game with no such environment has no profile record. Disabling talents or disadvantages never disables the module. **Falling, mounted, aerial, naval and vehicle combat are not covered here** (see [B1-Mounted-Vehicle-Vessels-Mass](B1-Mounted-Vehicle-Vessels-Mass.md) and [B1-Injuries-Recovery-Disease section 5](B1-Injuries-Recovery-Disease.md#5-falls-and-environmental-harm)).

## 2. The environment profile (E12-Mb-D01)
A profile for water, air (flight, high altitude), vacuum, zero gravity or any other environment a game names states, in words and game values:

| The profile states | Content |
|---|---|
| Movement mode | How a character moves (swims, flies, floats, pushes off surfaces, walks), what the movement allowance buys, what cannot be done while moving this way |
| Breathing and exposure | Whether the character can breathe, what the exposure is, and the **declared exposure interval** (a game value stated before the exposure is resolved) |
| Communication | What can be heard, seen or signalled (speech, gesture, equipment) |
| Actions affected | Which actions are impossible, harder or unchanged, each as a condition, a stated restriction or a profile Modifier |
| Equipment needed | What a character needs to operate there: breathing support, isolation, a vehicle, a device, and the compatibility of ordinary equipment |

1. Effects use **existing channels only**: conditions, exposure, existing penalty channels (a temporary attribute Modifier or a difficulty step, counted once) and the protection cap of 3 for harm. No new channel.
2. Any modifier value is a game profile value approved by the owner. **The Foundation supplies no environment modifier**, no per-environment table and no "typical" value.
3. One profile per environment, written once and reused wherever the environment appears.
4. Where the profile is silent, the ordinary rules apply: an action the profile does not name is unchanged.

## 3. Depth, height and distance in words (E12-Mb-D02)
Position is recorded **in words**, using the range bands (engaged, near, far, out of reach) and narrative positions. **No measured distance, no depth or height scale and no grid.**
1. Depth, altitude and height are narrative ("at the surface", "among the wreckage", "above the canopy", "outside the hull, tethered"). The GM states what a character can reach or see from there.
2. Movement uses the existing budget: one movement allowance per round with the existing main-to-movement conversion. A profile may state that a movement mode makes a band harder to cross (a stated condition or an owner-approved Modifier); it never adds a second movement allowance.
3. Attacks and cover work as in combat; a profile may state in words that a band is unavailable to an attack (nothing carries through vacuum, say).
4. A fall in any environment uses the existing falling rules.
5. Large or three-dimensional positions (above, below, inside) are narrative and may be written on the encounter sheet as words.

## 4. Exposure, isolation and protection (binding clarification 19)
Three different things are kept apart; a profile and an equipment record say which of them a thing does.

| Thing | Meaning | Rule |
|---|---|---|
| **Prevention of exposure** | The character is **not exposed** at all: sealed suit, sealed hull, breathing apparatus, pressurized space, a physiological adaptation | **Not harm protection and not subject to the cap of 3.** Ordinary environmental isolation, breathing support or physiological prevention; it works while its record says it works |
| **Resistance to exposure** | Exposed but resists: the CON D100 check of the exposure procedure (standard success halves environmental harm, failure takes it in full, critical failure causes a complication) | The existing procedure; the **interval is a game value declared before the exposure** |
| **Mitigation of resulting harm** | Harm happens and protection reduces it: armor, shields, protective field, natural protection | **Harm protection, inside the cap of 3.** Applies only where it genuinely covers the harm type |

1. The cap of 3 does **not** apply to prevention of exposure. A sealed suit that prevents exposure is not "3 points of protection"; a suit that also gives a protection value against impacts counts that value inside the cap like any armor.
2. Environmental protection does **not** automatically grant unrelated harm immunity: a breathing apparatus does not protect against fire; a pressure suit does not stop a blade; an isolation field that stops cold does not stop radiation unless its record says each. Immunity is only what the record states; a record stating a general immunity needs an owner-approved exception.
3. Gear gives no automatic immunity unless its record says so. A damaged or depleted item protects as its condition and reserve allow: a Degraded suit may isolate worse as its record states; an Unusable suit does not isolate; a **depleted reserve stops the support but does not break the item** (depleted is not broken, damaged is not empty).
4. **Charge the same event once.** Drowning and suffocation for one inability to breathe are one event; vacuum exposure and decompression for the same cause are charged once; a hazard is counted once whether from the environment or an ability.
5. The existing hazard record is used for any exposure source; this module defines no hazard.

## 5. Breathing support and reserves (no oxygen tracker)
There is **no dedicated oxygen, air or breath tracker** and no per-breath count. Breathing support is an item record or a device record, recorded like any supply:
1. A limited reserve (a tank, a charge, an air supply) is a consumable or power source **recorded at the supplying asset** in the unit the game states, and is depleted by the existing resource-depletion procedures where they fit ([B1-Resource-Depletion-Availability](B1-Resource-Depletion-Availability.md): stepped depletion at the declared interval) or by existing exact, fixed or abstract inventory counting. **No second procedure.**
2. Expenditure is recorded against the actual supplying source once. **Sharing a reserve** (two characters on one supply) records one reserve drawn by both, never two copies; transfer, disconnection and reconnection never duplicate or replenish it.
3. **Holding breath** is the character's own ability: where a profile needs it, the profile states the declared interval and the CON D100 exposure procedure applies when it ends; no breath pool.
4. Replenishment uses the existing supply rules; a refilled reserve is refilled once at a stated source and cost.
5. A character whose support fails is exposed; the interval then starts as declared and the ordinary exposure procedure applies. The GM gives meaningful warning before the interval.

## 6. Prompts for writing a profile (approve no value)
- **Water:** movement by swimming; breathing is a barrier without support; communication changes; heavy gear and armor may restrict movement; exposure: drowning; cold and pressure are further hazards the profile names.
- **Air (flight, altitude):** movement by flight or glide; falling is separate; thin air, cold and wind may be named exposures.
- **Vacuum:** nothing is carried by air (sound and some effects may be unavailable); exposure and isolation as section 4; temperature and radiation are separate named hazards.
- **Zero gravity:** movement by pushing off surfaces; no footing; carried weight does not restrain but mass and inertia matter in words; actions needing a stable base carry a stated condition; rest, securing equipment and spills are narrative.

## 7. Not shown (and why)
- Non-normative examples (sealed hull, shared supply, pressure suit, swim to a wreck, zero gravity push-off) and the scenario tests: examples approve nothing; their principles are in sections 2 to 5.
- Open items: every profile, modifier, interval and exception is written and approved by a game; falling and vehicle combat are separate; calibration and playtesting outstanding.
