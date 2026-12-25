# Mounted and Vehicle Combat

**Status of this file.** E12-Ma (mounted, aerial, naval and vehicle combat, falling) is **implemented and self-verified on 2026-12-25, independently verified by Atlas and formally accepted by the owner on 2026-12-25 (CF-291, accepted baseline `4357b84`). Calibration, human playtesting, paper-play usability and final release acceptance remain outstanding.** Approval authority: owner decisions E12-Ma-D01 to D07 (Option A each, CF-245 to CF-251) and binding clarifications 23 to 27 (CF-244), within the Wave 6 approval (CF-244) and its release by the owner's acceptance of E11-M1, E12-Mb and E05-M2 (CF-290). Development Plan Decision 15 is resolved as approved: **the existing F19A mounted combat values are preserved as working starting values subject to playtesting and calibration, in effect since E12-Ma acceptance (CF-291)** (section 3). **E12-Mc (large vessels and spacecraft) is a separate part, written in [Large Vessels and Spacecraft](Large%20Vessels%20and%20Spacecraft.md) and accepted (CF-292); it is not written in this file.**

**What this file is.** One optional module that says **how a rider and a mount share a turn, how a vehicle with a crew fights, how a thrown rider or a fall is resolved, how boarding and pursuit work, and what happens when a vehicle is disabled.** It supplies **no new die, no action allowance, no action exception, no charge bonus, no fall table, no boarding roll, no countdown tracker and no map or grid.** The only numbers in this file are existing rules it cites by name.

**Classification.** Framework: owner-approved decisions. Calibration and human playtesting are **outstanding** and mandatory before final mechanical acceptance. Nothing here approves a mount, a vehicle, a weapon or a value.

**Fixed principles.** D100 and D20 remain the primary dice. Skills remain the core. Play stays theater of the mind: position is in words and in the existing range bands (engaged, near, far, out of reach); there is no grid or measured distance. Bookkeeping stays minimal. Everything works on paper. The module adds **no die, pool, tracker, action category, extra action or software.**

---

## 1. Scope and ownership

E12-Ma owns: how **rider and mount** share a turn (section 4); the **mounted charge** ruling (section 5); **thrown riders and falls** from mounts, aircraft and other platforms (section 6); **crews and stations** (section 7); **boarding and pursuit** (section 8); **disabled vehicles and occupants** (section 9); and the **vehicle record's** additional fields (section 10).

It does **not** own, and never replaces:

| Existing owner | Still owns |
|---|---|
| [Combat](Combat.md) (F12, F12A, F12B, F12C) | The action economy, range bands, Hull, Hull armor 0 to 3, speed classes, driving, ramming, the single D20 collision roll, the chase subsystem, grappling, the one reaction, the protection cap of 3 |
| [Travel and Environment](Travel%20and%20Environment.md) (F19A, F19C, F19E) | Animal travel values and riding (F19A section 4), hazards (F19C), expanded vehicle classes and speed classes (F19E) |
| [Mounts and Companions](Mounts%20and%20Companions.md) (E11-M1) | The mount record, training, the companion rule |
| [Environment Profiles](Environment%20Profiles.md) (E12-Mb) | Water, air, vacuum and zero-gravity profiles; prevention of exposure |
| [Summoning and Transformation](Summoning%20and%20Transformation.md) (E08-M1) | The shared command limit and the entity contract |
| [Technology](Technology.md) (E14-M2) | Autonomous entities, robots and AI |
| [Injuries and Recovery](Injuries%20and%20Recovery.md) | Falls and environmental harm (height bands), exposure, recovery |
| NPCs ([E10](../Game%20Master/NPCs.md)) | Groups, morale, splitting and combining |

Where this file and an owner differ, **the owner governs**, and the difference is a defect to report. **Vehicles beyond Hull 20 (collectives of sections), spacecraft and vessel weapons are written in [Large Vessels and Spacecraft](Large%20Vessels%20and%20Spacecraft.md) (E12-Mc); automated vessels follow Technology section 11**; this file does not write them.

## 2. Module status and switching

**Elective, off by default, available in every preset** (Optional Rules row **E12-COMBAT**). With the module off, the existing F19A text, F12B vehicle combat and the chase subsystem work exactly as before; **F19A section 4 is not changed by this file.** A game with no mounts and no vehicles has no record from this module. Disabling talents or disadvantages never disables it.

## 3. The mounted combat starting values (E12-Ma-D01, Development Plan Decision 15)

F19A section 4 states the existing mounted combat values: **the rider attacks at the usual F12A modifiers with −10 at a gallop and no extra penalty at a walk or trot, and attacks against a mount are favorable (+10).**

1. **E12-Ma takes these values as its starting values and states them here with the same wording:** *the rider attacks at the usual F12A modifiers with **−10** at a gallop and no extra penalty at a walk or trot, as for shooting from a moving vehicle; the mount is a large target and attacks against it are favorable (**+10**).* They are **working values, playtest required.**
2. **They are in force as working starting values** since the owner accepted E12-Ma (CF-291, Decision 15 effective), **subject to playtesting and calibration.** **Horse travel values (F19A: gaits, stamina, load, gallop infeasible on broken terrain) are unchanged**, and F19A section 4 keeps its existing text.
3. A game's profile may change them **only with the owner's approval**; the Foundation supplies no other mounted value.

## 4. Rider and mount in one turn (E12-Ma-D02, binding clarification 23)

**Rider and mount are two individuals, never one combatant.**

1. **The rider keeps the rider's own main action, movement and reaction.** A **ridden mount supplies the movement**: the rider's movement action moves **both**. **Movement while mounted is accounted for once** (clarification 23): the mount's own turn **never gives the rider a second mounted movement allowance**.
2. **A trained mount that also acts** (an attack by its natural weapons, for example) takes **its own turn under its own record**. Its reaction belongs to the mount's record. Neither being gains an extra action.
3. **The shared command limit** (max(1, floor(PRE/25)); Summoning and Transformation section 3) counts **a mount under effective player tactical control regardless of whether it attacks, carries its rider or performs another directed activity** (clarification 23). **Directing gives no free action.** A mount acting from its own motives under the GM does not count.
4. **Mounting and dismounting** cost the movement allowance (F19A). **Spooking and bolting** use the existing F19A procedure.
5. **Active defense uses the one existing reaction of the being who defends.** The rider's reaction is the rider's; the mount's is the mount's. **Passive and active protection** follow the existing cap of 3 and are not shared between rider and mount.

**Example.** A rider on a trained riding animal moves the pair with the rider's movement action and attacks with a lance as the rider's main action. The animal, directed by the player, also bites an adjacent opponent on its own turn: that costs one place in the command limit and the animal's own main action, and gives the rider no second movement.

## 5. The mounted charge (E12-Ma-D03)

**There is no mounted charge bonus.** A charge is a **described use of the existing movement and attack actions.** It gives **no bonus, no harm step and no action.** A game may attach a bonus to an **E03 ability record** or to a **lance property**, valued in its profile and approved by the owner; the Foundation supplies none.

## 6. Falls, thrown riders and frightened mounts (E12-Ma-D04, binding clarification 24)

1. **A thrown rider.** A critical failure of the F19A gallop check throws the rider: **environmental harm at the Low profile** (F19A section 4; F13). **Ordinary thrown-rider incidents use that existing profile and no other.**
2. **Other falls** (from an elevated mount, an aircraft, a tower, a cliff, any platform) use the **existing environmental harm procedures, including the approved height-based fall bands of [Injuries and Recovery](Injuries%20and%20Recovery.md) (Falls and environmental harm) where they apply.** The GM accounts for the **actual circumstances** (the height of the platform, where it is and what is below) and states the profile in words. **This file creates no mounted fall table, supersedes no height band and replaces no existing fall procedure.** Where a fall passes through an environment profile (E12-Mb), prevention of exposure and falling remain separate.
3. **A frightened or wounded mount resolves morale on its own, as an individual** (clarification 7: morale per group or individual using the group's Willpower; no morale statistic). It may **run, balk or stay**, as its record says. Where it is under effective player tactical control, the command limit applies as in section 4.
4. **Harm is applied once.** A rider's harm from the fall and the mount's own harm are separate events from the actual cause; neither is counted twice.

## 7. Crews and stations (E12-Ma-D05, binding clarification 25)

A **vehicle record** may list **stations** (driver, gunner, navigator, lookout, engineer, or any the game names).

1. **Each crew member acts on their own turn** with their own main action, movement and reaction. **The driver's main action** maneuvers in a consequential situation (F12B). A **weapon station is worked by one crew member's main action.** Passengers have no station.
2. **The vehicle itself has no actions, no reaction and no separate turn**, and **extra crew never multiply vehicle actions.** A vehicle receives **no independent action allowance merely because it has additional crew** (clarification 25).
3. **Several crew may operate distinct available stations**, each with their individual allowances. **Changing operators or adding crew never bypasses a station's existing operating restrictions, firing cadence, reload requirements, resource consumption or action costs.** A station worked this round by one operator is not worked again by another in the same round unless its own record allows it.
4. **Autonomous vehicles** follow the approved autonomous entity architecture ([Technology](Technology.md) section 11): the vehicle is a record with its own motives or controller, and counts toward the command limit where the player directs it.
5. **Shooting from a vehicle, attacking a vehicle, ramming and collisions** are F12B, unchanged. **Hull, Hull armor 0 to 3, speed classes and the single D20 collision roll are unchanged.**
6. **Protection and defense:** a vehicle's Hull armor is separate from occupants' armor; the **cap of 3** applies to harm protection of a being, and **one reaction** per being.

## 8. Boarding and pursuit (E12-Ma-D06, binding clarification 26)

1. **Establish fictional feasibility first** (clarification 26). Before anyone boards, the GM states whether boarding by **ordinary movement** is **routine, uncertain or infeasible**, judged from **relative speed, separation, accessibility, environmental conditions and the available means** (a rope, a ramp, a ladder, a flight). **Being within engaged range does not automatically make boarding possible.**
2. **Routine** boarding is **ordinary movement into engaged range with the vehicle**; **infeasible** boarding cannot be done by that means. Where **genuine uncertainty** exists, use **the existing governing skill or hazard procedure** (Athletics, Vehicle Operation, Animal Husbandry or the applicable hazard under F19C). **There is no mandatory boarding check and no dedicated boarding roll.**
3. **After boarding**, the existing **grapple, restraint or attack procedures** apply at engaged range (Combat: Grappling and restraint), with **the vehicle's relative state stated in words** (moving, drifting, anchored).
4. **Pursuit by mount, aircraft or ship** uses the **existing F12 chase procedure** (one D100 opposed check per round, vehicle pursuit timing as stated there) and the **F19E speed classes**; a vehicle two or more speed classes faster keeps or breaks contact without rolling (F12B). **Environment effects come from the E12-Mb profile.** A chase causes no automatic damage. **No map and no grid.**

## 9. Disabled vehicles and occupants (E12-Ma-D07, binding clarification 27)

1. **At zero Hull the vehicle is disabled under F12B.** **Disablement alone never causes the automatic death of an occupant** (clarification 27).
2. **A crash, sinking or fall is a hazard of its own** under F19C, **stated by the GM in words**, and its harm is **separate from harm to Hull** (F12B: no double counting). **Immediate collision or impact harm resolves normally** under the existing procedure.
3. **Response opportunity (clarification 27).** **Immediate collision, impact and destruction harm resolves normally** under the existing procedure. **Disablement alone never causes automatic occupant death.** **Surviving occupants receive at least one round to respond before a subsequent developing sinking, crash or comparable hazard completes**; the fiction may not be used to remove that round from a hazard that is still developing. **The opportunity grants no immunity** from immediate harm, existing injury or exposure consequences, and it adds **no new countdown, action or tracker**.
4. **Escape, rescue and recovery** use the existing exposure, injury and recovery rules (E12-Mb for water, air and vacuum). **Repair of a disabled vehicle** uses F21 and the existing repair rules; **Hull recovers only through repair.**

## 10. The vehicle record (additional fields)

The F12B vehicle record (Hull, Hull armor, speed class, enclosed or open) is unchanged. A vehicle that uses this module may also record, in words: **stations** (each with what it does and its own restrictions, cadence, reload and resource use); **crew present**; **environment profiles it can use** (E12-Mb) and what it needs to use them; **the controller** (a crew driver, a mount's rider, an autonomous system); and **relative state** while boarding or pursuing. The [Vehicle Record template](../Templates/VEHICLE-RECORD.md) carries it. An animal is a creature record (E10, E11-M1) and **is not given Hull**.

## 11. Examples (non-normative; they approve nothing)

*[game value] marks something a game would supply.*

1. **A car chase (unchanged).** Two vehicles pursue under F12 and F12B exactly as before; this module adds nothing.
2. **A mounted charge.** A rider moves with the movement action and attacks with the main action: no bonus, no harm step, no action. A lance ability the game approved is an E03 record, not a rule here.
3. **An aerial pursuit.** A flying mount pursues a flier under the F12 chase using the E12-Mb air profile for breathing, exposure and movement; speed classes from F19E; no map.
4. **Boarding a ship from a boat.** The GM states feasibility: alongside in calm water, with a ladder, boarding is routine movement; in a heavy swell it is uncertain and uses the governing skill or hazard procedure; two vessels at far range cannot be boarded by walking. Engaged range alone does not make it possible.
5. **A sinking boat without automatic deaths.** A boat reaches zero Hull and begins to sink. The GM states the sinking as a hazard in words. Surviving occupants receive at least one round to act (swim, grab a line, free a passenger) before the developing sinking completes; any immediate impact harm, existing injuries and exposure follow the existing rules and are not removed by that round; nobody dies merely because the Hull reached zero.
6. **A crew that never multiplies actions.** A wagon with a driver, a lookout and a bow gunner: the driver maneuvers (main action), the gunner works the weapon (main action), the lookout watches (own action). The wagon takes no action of its own. Swapping the gunner for a second crew member in the same round does not let the weapon fire twice.
7. **A thrown rider.** A critical failure at a gallop throws the rider: Low profile, once. The mount runs off unless bonded or tied (F19A).
8. **A fall from a tower platform.** The GM applies the existing height band for the actual drop; no mounted table.
9. **A map-free pursuit.** Bands are named in words; no distance measured.

## 12. Scenario tests that must remain true

1. A car chase, ramming and the single D20 collision roll are unchanged; Hull, Hull armor and speed classes are unchanged.
2. A mounted charge gives no bonus, no harm step and no action.
3. Movement while mounted is counted once; the mount's turn never gives the rider a second movement allowance.
4. A mount under effective player tactical control counts toward the command limit whether or not it attacks.
5. Boarding requires fictional feasibility; engaged range alone never makes it possible; no mandatory boarding check exists.
6. A disabled vehicle never kills occupants automatically; immediate collision, impact and destruction harm resolves normally; surviving occupants receive at least one round before a subsequent developing hazard completes, with no immunity from existing harm and no countdown, action or tracker; harm to Hull and to occupants are separate and counted once.
7. A crew never multiplies vehicle actions, and changing operators never bypasses station restrictions, cadence, reload or cost.
8. No map, grid or measured distance is required.
9. Thrown-rider harm is the existing Low profile; other falls use the existing procedures and height bands; no mounted fall table exists.
10. The F19A mounted values are unchanged text; as E12-Ma starting values they are working values, effective on acceptance.

## 13. Interfaces

| Rule | Interface |
|---|---|
| Combat (F12, F12A, F12B, F12C) | Action economy, range bands, vehicle record, chases, grappling, the one reaction, the cap of 3 |
| Travel and Environment (F19A, F19C, F19E) | Riding, gaits, hazards, speed classes |
| Mounts and Companions (E11-M1) | Mount record, training, command limit |
| Environment Profiles (E12-Mb) | Water, air, vacuum, zero gravity |
| Large Vessels and Spacecraft (E12-Mc) | Sections of large vessels, spacecraft, vessel weapons, voyages |
| Summoning and Transformation (E08-M1) | Shared command limit |
| Technology (E14-M2) | Autonomous entities |
| Injuries and Recovery | Falls and height bands, exposure, recovery |
| NPCs (E10) | Morale, groups, splitting and combining |
| Equipment Design (E16) | Items borne by vehicles and mounts |
| Crafting (F21) | Vehicle repair |

## 14. Exceptions

1. A **vehicle with no crew** (an autonomous or unmanned vehicle) has no station crew; its controller acts under section 7 rule 4.
2. A **mount that is also a vehicle** (a ridden construct) uses both records only as the game states; nothing is counted twice.
3. A **creature too large to board** is not a vehicle; a vehicle beyond Hull 20 is a collective of sections under [Large Vessels and Spacecraft](Large%20Vessels%20and%20Spacecraft.md) (E12-Mc), which applies section 9 to each disabled section.
4. A vehicle **destroyed outright by an event** takes the immediate collision, impact and destruction harm of section 9 rule 2 normally. **That is immediate harm, not a developing hazard**, so it is resolved under the existing procedure; **it is never a reason to withhold the response round from a hazard that is still developing** (a boat that is sinking, a craft that is still falling), and **disablement alone causes no automatic death**.

## 15. Judgment-call register

| # | Judgment | Where |
|---|---|---|
| J1 | The F19A values are restated as starting values and become working values on acceptance; F19A text is untouched | Section 3 |
| J2 | A directed mount counts toward the command limit even when it only carries its rider | Section 4 rule 3 (clarification 23) |
| J3 | Feasibility of boarding is stated by the GM before any roll | Section 8 |
| J4 | "At least one round" before a developing hazard completes | Section 9 |

## 16. Acceptance (RD-031-style desk check; not verification or playtest)

(a) Every decision has a complete rule (sections 3 to 9), template and examples. (b) With the module off nothing changes (section 2). (c) One profile and several; nonmagical, fantasy and technological vehicles and mounts are covered by the same rules. (d) One authoritative state: movement once, harm once, one reaction per being, Hull separate from occupants. (e) References resolve. (f) Desk checks recorded apart from independent verification and playtesting (Wave 6 evidence). (g) Paper only; no grid.

**Outstanding:** independent verification, owner acceptance, calibration and human playtesting. E12-Ma is accepted (CF-291) and Decision 15 has taken effect; calibration, human playtesting and paper-play usability remain outstanding.
