# Large Vessels and Spacecraft

**Status of this file.** E12-Mc (large vessels and spacecraft) is **implemented and self-verified on 2026-12-25, independently verified by Atlas and formally accepted by the owner on 2026-12-25 (CF-292, accepted baseline `2b464e4`, including judgments J1 to J3). Calibration, human playtesting, paper-play usability and final release acceptance remain outstanding.** Approval authority: owner decisions E12-Mc-D01 to D04 (Option A each, CF-257 to CF-260) and binding clarification 29 (CF-256), released by the owner's acceptance of E12-Ma, E12-Mb, E14-M1 and E14-M2 (CF-290, CF-291).

**What this file is.** An **optional module, off by default**, that lets a game record a **large vessel as a collective of sections**, a **spacecraft as a vessel record in an existing environment profile**, **vessel weapons as ordinary item records**, and **voyages by the existing supply and crew rule**. **It adds no section list, no spacecraft class, speed, orbital mechanic or drive type, no ship-scale harm band, no vessel-wide Hull pool and no number.** The only numbers here are the existing rules it cites.

**Classification.** Framework: owner-approved decisions. Calibration and human playtesting are **outstanding**. Nothing here approves a vessel, a section, a weapon or a value.

**Fixed principles.** D100 roll-under and D20 harm remain the primary dice; skills remain the core; **theater of the mind (range bands, no grid)**; minimal bookkeeping; paper only; **one authoritative record per mechanical state**.

---

## 1. Scope and ownership

E12-Mc owns: the **section record** and the **collective of sections** (section 3); the **spacecraft vessel record** (section 4); **vessel weapons** (section 5); and **voyages** (section 6). It does **not** own, and never replaces:

| Existing owner | Still owns |
|---|---|
| [Combat](Combat.md) F12B | The vehicle record, **Hull** (cap **20**), **Hull armor 0 to 3**, the half-Hull damaged state, zero-Hull disabled, collisions and the single D20 collision roll, chases |
| [Travel and Environment](Travel%20and%20Environment.md) F19, F19E | Journey time, vehicle classes (an undivided vessel stays valid), crew minimums, the supply and crew rule |
| [Mounted and Vehicle Combat](Mounted%20and%20Vehicle%20Combat.md) E12-Ma | Crews and stations (section 7), boarding (section 8), **disabled vehicles and the response opportunity (section 9)** |
| [Environment Profiles](Environment%20Profiles.md) E12-Mb | Vacuum and zero-gravity profiles, exposure and breathing support |
| [Technology](Technology.md) E14-M1, E14-M2 | Device and **power source** records; **autonomous entities** (sections 4, 5, 11) |
| [Equipment Design](Equipment%20Design.md) E16 | Weapons as item records, harm profiles, the **cap of 3** on protection |
| [Injuries and Recovery](Injuries%20and%20Recovery.md) | Exposure, falls, recovery |
| [Universal Progress Tracking](Universal%20Progress%20Tracking.md); [Crafting](Crafting.md) | Repair as a project |
| [NPCs](../Game%20Master/NPCs.md) E10 | Collective continuity |

Where this file and an owner differ, **the owner governs.**

## 2. Module status and switching

**Elective, off by default, available in every preset** (Optional Rules row **E12-VESSEL**; the row E12-COMBAT governs E12-Ma). A game that does not select it has **no section, spacecraft or vessel-weapon rule beyond F12B and F19E**: a vessel is one record with one Hull of up to 20, exactly as before. Disabling the module never removes a vessel, a Hull value or a record.

## 3. Large vessels as collectives of sections (E12-Mc-D01, binding clarification 29)

1. **The Hull cap of 20 stays.** **A vessel larger than one Hull-20 record is a collective of sections.** **Each section is a separate record** using the F12B vehicle record fields, **with Hull up to 20 and Hull armor 0 to 3.** **There is no vessel-wide Hull pool** and no total Hull figure.
2. **A section is a meaningful structural or functional area** (clarification 29): an engine space, a bridge, a cargo hold, a flight deck, a weapons battery. **A section adds no durability and no action allowance.** **No section is created to multiply Hull, protection, crew, actions or any effect.**
3. **There is no universal section count.** A game states how many sections each vessel has, and **no number of sections is supplied**. An **undivided vessel** (for example the F19E classes: cargo ship Hull 20, Armor 2, and the others) **stays valid as one record**; **dividing it into sections is optional, never turns one Hull-20 vessel into several Hull-20 vessels, and never raises its total capacity** to resist harm.
4. **The scene is in a section.** Characters are in **one section at a time**; **range bands** (engaged, near, far, out of reach) apply between sections and between vessels as for any record. **Harm to a section is harm to that section** under F12B.
5. **No automatic cascade.** **Damage does not spread to another section unless the fiction does it** (a fire that actually spreads, a breach that actually floods a connected space), **and then it is resolved once** under the existing exposure and hazard rules, not by a rule of this file.
6. **Relationships and critical dependencies are set before an encounter** (clarification 29). The vessel record **lists, for each section, which other sections or functions depend on it** and **what disablement of that section does** (an engine section disabled disables propulsion; a bridge disabled disables steering from that station; a reactor space disabled disables a power source). **Written before the encounter, never invented during it.** **An engine section may disable propulsion without destroying the vessel**, and **a disabled section never destroys the vessel unless the record or the fiction says its loss does**.
7. **Disablement consequences.** A section at **zero Hull is disabled** (F12B). **A disabled section follows E12-Ma section 9 for its occupants**: **immediate impact and destruction harm resolves normally; disablement alone never causes automatic occupant death; surviving occupants receive at least one round before a subsequent developing hazard completes**, with no immunity and no countdown tracker, **per occurrence**. **At half Hull a section is damaged** (F12B) and the half-Hull penalty applies to what that section's station does.
8. **Splitting and combining preserve damage** (clarification 8). A vessel that splits into separate vessels, or that docks and combines, **keeps each section's damage, conditions, charges and expenditure**; **splitting never repairs and combining never adds Hull**.
9. **One state, once.** A section's **utility or power dependency** may already be a **network record** (Information and World Activity) or an **E14-M1 power source record**: **the section record references it and does not hold a second ledger.**
10. **Collisions.** F12B compares Hulls. **When a vessel collides, the Hull of the section that actually takes the collision is the Hull compared** with the other party's Hull (or Hull of its struck section); **no new formula exists.** The single D20 collision roll and F12B's rules are unchanged. Registered as a judgment call (J1).
11. **Repair** of a section follows F21 and the existing repair rules; **Hull recovers only through repair** (E12-Ma section 9 rule 4).
12. **Crew and stations** follow E12-Ma section 7: a character holds one station at a time; **a section's stations gain no action** from the vessel's size; **the vessel's crew does not multiply** because it has sections.

## 4. Spacecraft (E12-Mc-D02)

1. **A spacecraft is a vessel record** (one Hull record, or sections under section 3) **operating in an E12-Mb vacuum or zero-gravity profile.** **It adds no new record form.**
2. **Power** comes from **E14-M1 power source records** (independent, replaceable or shared, expenditure recorded once at the supplying source; transfer and reconnection never replenish). **Depleted is not broken; damaged is not empty.**
3. **Crew and stations** follow E12-Ma section 7. **Exposure, breathing support and protection** follow the E12-Mb profile and Injuries and Recovery; **a breach is an existing exposure event, resolved once.**
4. **Journey time is the F19 rule: distance divided by a planning speed that is a game value** (plus stops). **The Foundation supplies no spacecraft class, speed, orbital mechanic, propulsion or drive type, and no distance scale.** A game that wants a planning speed writes it as its own approved profile value.
5. **Autonomous or automated vessels** follow the autonomous entity architecture (Technology section 11) and the device-assisted check rules; **the entity is a record, never a free action.**
6. **Travel inside a profile** uses the profile's stated exposures; **no gravity, thrust or velocity calculation exists**.

## 5. Vessel weapons (E12-Mc-D03)

1. **A vessel weapon is an E16 item record** (Equipment Design Part 1 and Part 2). It uses **one of the four existing harm profiles** (Combat) **against Hull** under F12B.
2. **There is no ship-scale harm band.** Harm beyond the Extreme profile, or an action exception, **needs an owner exception** (E10-M2-D02) and is **not available for play** until approved.
3. **Weapon stations obey E12-Ma section 7** (clarification 25): one operator holds one station and **adds no action**; **a section's weapon is used by the station that holds it**.
4. **Breach, fire and loss of power** use the existing conditions, exposure rules and E14-M1 records; **no new hazard** is defined here, and each is resolved once.
5. **An item carried on a vessel counts once**, at its own record; **protection stays inside the cap of 3**; a shield, field or armor follows Equipment Design and Technology section 13.
6. **An advanced weapon** (enchanted, powered) follows the Equipment Design Part 2 valuation; **its collective balance review** applies before it is available.

## 6. Voyages (E12-Mc-D04)

1. **Voyages use the F19E supply and crew rule**: before departure record **feasible crew, qualifications, route, capacity, usable condition** and **a scenario-defined resource allowance** per moving hour. **The allowance is a game value; the Foundation supplies none.**
2. **Routine navigation needs no roll.** An **uncertain, consequential leg** uses the **existing governing skill or hazard procedure** (F19C, F19C.1) once, with stakes and difficulty declared before the roll.
3. **Crew minimums** are F19E's for an undivided vessel; for a vessel of sections, a game states the crew its record needs (a game value) **and no crew number is supplied**.
4. **Automated vessels** follow Technology section 11: the controller is a record, qualifications are recorded, **no free action** is added.
5. **Time** runs on the F11 clock; **a voyage gives no free rest** and **no resource appears or vanishes**: fuel, power and supplies are recorded once at their owners.

## 7. Records and sheets

Use the [Vehicle Record template](../Templates/VEHICLE-RECORD.md) (its **sections block**) and the [Vessel Section template](../Templates/VESSEL-SECTION.md) for one section record (Hull, Hull armor, station, dependencies, disablement consequence, power and utility references). Only what the scene needs is recorded; an undivided vessel needs no section record.

## 8. Examples (non-normative; they approve nothing)

*[game value] marks something a game would supply.*

1. **An undivided ferry.** The F19E ferry (Hull 20, Armor 1) is one record. A game with the module may leave it undivided; nothing changes.
2. **A large freighter.** A game states [game value] sections: an engine space, a bridge, a hold. Each is a section record with Hull up to 20. The record lists, before play, that a disabled engine space disables propulsion without destroying the freighter, and that a disabled bridge disables steering from that station. An attack breaks the engine space (zero Hull): immediate impact harm to those inside resolves; the survivors get one round before the developing flooding completes; no one dies merely because the section is disabled.
3. **Damage that does not spread.** A hit disables the cargo hold. Nothing else is damaged, because the fiction does not spread it; the GM does not invent a cascade.
4. **Splitting.** A tug detaches the aft section. Its damage and charges go with it; detaching repairs nothing.
5. **A spacecraft.** A vessel record in the vacuum profile has a power source record (replaceable) and a crew in stations. A breach exposes the section to the profile's exposures once; a repair is a UPT project; the journey time is distance over [game value] planning speed; routine navigation needs no roll.
6. **A vessel weapon.** A section's battery is an item record using the High profile against Hull; the operator holds the station and gains no extra action. A game that wants harm beyond the existing profiles asks the owner for an exception.
7. **A voyage.** A crew qualified under F19E sails a [game value] number of hours with a scenario-defined allowance; one uncertain leg through a storm uses one hazard check.

## 9. Scenario tests that must remain true

1. The Hull cap of 20 and Hull armor 0 to 3 hold per section; there is no vessel-wide Hull pool.
2. A section adds no durability and no action; no section is created to multiply an effect; there is no universal section count.
3. Relationships, critical dependencies and disablement consequences are written before the encounter; an engine section may disable propulsion without destroying the vessel.
4. Damage does not spread unless the fiction spreads it; no automatic cascade.
5. A disabled section never causes automatic occupant death; immediate harm resolves normally; surviving occupants get at least one round before a subsequent developing hazard completes; no tracker.
6. Splitting and combining preserve damage and expenditure; splitting repairs nothing.
7. An undivided F19E vessel stays valid; dividing it never raises its capacity.
8. A power or utility dependency is referenced, never copied.
9. A spacecraft is a vessel record in an existing profile with E14-M1 power sources; no class, speed, orbital mechanic or drive type is supplied.
10. A vessel weapon uses one of the four existing profiles against Hull; no ship-scale band; harm beyond Extreme or an action exception needs an owner exception.
11. Routine navigation needs no roll; an uncertain consequential leg uses one existing procedure.
12. With the module off, vessels are F12B and F19E records unchanged.

## 10. Interfaces

| Rule | Interface |
|---|---|
| Combat (F12B) | Vehicle record, Hull, collisions, damaged and disabled states |
| Travel and Environment (F19, F19C, F19E) | Journey time, classes, crew, supply, hazards |
| Mounted and Vehicle Combat (E12-Ma) | Stations, boarding, disabled vehicles |
| Environment Profiles (E12-Mb) | Vacuum, zero gravity, exposure |
| Technology (E14-M1, E14-M2) | Power sources, autonomous entities, protective fields |
| Equipment Design (E16) | Weapon records, valuation, the cap of 3 |
| Information and World Activity (SUP-2a) | Network and utility records referenced by a section |
| Injuries and Recovery; Universal Progress Tracking; Crafting | Exposure, recovery, repair |
| NPCs (E10) | Collective continuity |

## 11. Exceptions

1. A vessel of **one section** is an ordinary record; the section rules add nothing.
2. A **creature or structure too large to board** is not a vessel; a game treats it as a location or a creature record.
3. A section **shared by two vessels** (docked) is recorded once, at the vessel that owns it, and referenced by the other.
4. A **destroyed section** (at zero Hull and declared destroyed by the fiction or the record) is removed from the collective; **the vessel survives unless the record says its loss ends it.**
5. A game that wants a Hull above 20 per section, a vessel-wide Hull or a ship-scale band needs an **owner exception**.

## 12. Judgment-call register

| # | Judgment | Where |
|---|---|---|
| J1 | A collision compares the Hull of the section that takes it | Section 3 rule 10 |
| J2 | The response round applies per occurrence and per disabled section | Section 3 rule 7 |
| J3 | A game states a vessel's crew when it has sections; none is supplied | Section 6 rule 3 |

## 13. Acceptance (desk check; not verification or playtest)

(a) Every decision E12-Mc-D01 to D04 and clarification 29 has complete rules, a template, examples and tests; (b) off means nothing changes; (c) one profile and several, any genre; (d) one authoritative state per Hull, resource and dependency; (e) references resolve; (f) desk checks recorded in the Wave 7 evidence; (g) paper only, no grid.

E12-Mc is accepted (CF-292). **Outstanding:** calibration, human playtesting and paper-play usability.
