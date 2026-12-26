# Rules Reference B1 — Travel, Exploration and Environmental Hazards (F19 to F19E, F19C.1)

```
Aid: Rules Reference B1 — Travel, Exploration and Environmental Hazards | Kind: reference sheet
Audience: Shared (the GM ONLY vehicle record format and the GM-08 heading are GM-audience; the shared GM-08 tables are shown as the owning index classifies them Shared)
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-028 Travel and Environment (U14; F19, F19A, F19B, F19C, F19C.1, F19D, F19E; Core Travel and Transportation; GM-08 shared tables)
Modules required: travel and exploration (Standard and above); animal travel, expanded vehicles and regional map exploration are separate and optional; burden rules only where active
Excluded when module disabled: yes
Status classes shown: Approved | Provisional (Proposed, Superseded and Unresolved excluded)
This aid is derived. It is not rules authority.
```

Owning file: [Travel and Environment](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md). All figures are fictional tabletop abstractions, playtest required. Speeds and animal values are reference-configuration planning defaults; a derived game supplies or confirms its own profiles. Theater of the Mind: geographic maps are informational, with no hex or square grids, grid movement or tactical positioning.

## 1. Route model and travel time
Source: [F19 Route model](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md#route-model), [Gameplay procedure](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md#gameplay-procedure--f19b-calibration-approved-2026-11-30-playtest-required), [Travel and other rules](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md#travel-and-other-rules), CAN-028#route-model; [U14 1](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md#1-universal-travel-framework).
- Every meaningful journey records route segments: distance, mode, terrain, access, weather, declared speed or duration, supplies, load and hazard events. Actual geography (GM) is separate from character knowledge: maps may be incomplete, outdated or inaccurate; successful navigation does not reveal every nearby location.
- **Travel time = distance ÷ effective speed**, rounded once upward to integer seconds for exact accounting, **plus explicit stops, delays and detours** added to actual elapsed time. Zero speed means blocked, not infinite time. Standard may declare approximate travel blocks. Example: 12 units at 4 units/hour = 3 h; plus a 1 h detour = 4 h.
- Routine travel needs no repeated skill checks. Encounter movement (combat) is **not** sustained travel speed. Combat movement allowance: movement index M = floor((STR + DEX + CON) / 3); level unobstructed 6-second allowance max(1, floor(M / 5)) metres; never multiply this into a daily travel rate.
- A completed segment charges only its declared cost; an interrupted or blocked segment does not charge in advance; completed distance is retained and the remaining route recalculated. Daily food and water are **not** charged again as a travel expense. Exertion can drop stamina to zero but never becomes HP damage. A weather label alone causes no damage. Resolve each segment and hazard once.
- A single mode and terrain are selected per segment; do not stack speeds.

## 2. Foot travel (F19B)
Source: [F19B 1 to 3](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md#1-foot-speed-v), CAN-028#1-foot-speed-v, #2-pace-and-exertion, #3-a-days-journey. Approved 2026-11-30; items marked (P) in the rule are **[PROVISIONAL]**.
- **Base speed v = 4 km/h [PROVISIONAL]** for an ordinary healthy traveler on a good road at Steady pace. **Travel day = 8 hours of movement [PROVISIONAL].**

| Terrain | Multiplier [PROVISIONAL] | Examples |
|---|---:|---|
| Road or clear pavement | ×1 | Intact roads, rail beds, corridors |
| Trail or rough road | ×0.75 | Footpaths, cracked or debris-strewn roads |
| Open rough ground | ×0.5 | Fields, scrub, rubble, snow to the ankle |
| Difficult | ×0.25 | Dense woods, steep slopes, deep mud, wading, snow to the knee |
| Blocked | zero | The GM says what clears it |

Weather and darkness add no second multiplier: if conditions warrant, move the segment down **one** terrain row, once.

| Pace | Speed | Stamina per hour [PROVISIONAL] | Limit |
|---|---:|---:|---|
| Easy | ×0.75 | 1 | None |
| Steady | ×1 | 2 | None |
| Hard | ×1.25 | 5 | Not more than 4 hours in a day without rest |
| Forced | ×1.5 | 10 | Not more than 2 hours in a day |

- **Burden** (only when burden is in use: load classes on in Advanced, Simulation or a Custom table that selects them, or a Standard or Custom table declares a burden before departure; otherwise no load class, no speed reduction and no burden multiplier; Quick Start and Casual use feasibility only): burdened speed ×0.75, heavily burdened ×0.5, normal ×1 (apply the load band once); burdened pays **double** stamina, heavily burdened **triple** [PROVISIONAL]. Heat or cold that doubles water demand doubles exertion once [PROVISIONAL]. The foot-burden factor does not apply to vehicle travel.
- **Rest:** an eligible quiet hour restores max(1, floor(Smax / 4)) stamina (see [Injuries and Recovery](B1-Injuries-Recovery-Disease.md)). At zero stamina strenuous activity stops.

| Segment (Steady, 8 h) | v km/h | Distance | Stamina for the day |
|---|---:|---:|---:|
| Road | 4 | 32 km | 16 |
| Trail | 3 | 24 km | 16 |
| Open rough | 2 | 16 km | 16 |
| Difficult | 1 | 8 km | 16 |
| Road, burdened | 3 | 24 km | 32 |
| Road, heavily burdened | 2 | 16 km | 48 |

Same route both ways (9 km trail, Steady): encumbrance off 3 km/h, 3 h, 6 stamina each; burdened 2.25 km/h, 4 h, 16 stamina each.

**Fractional-hour accounting (owner-approved 2026-11-30).** Stamina stays integer. For continuous travel accumulate exact movement time × the stamina/hour rate (including burden and weather modifiers before rounding); at each checkpoint charge only ceil(cumulative exact expenditure) − expenditure already charged for that activity; finalize once at the end. Segmentation alone never restarts rounding; a genuine end of travel and a new activity begins a new interval. Stops are not movement. Four 15-minute Steady segments cost 2, not 4.

| Movement minutes | Steady | Hard | Forced |
|---:|---:|---:|---:|
| 15 | 1 | 2 | 3 |
| 30 | 1 | 3 | 5 |
| 45 | 2 | 4 | 8 |
| 60 | 2 | 5 | 10 |

(Unburdened cumulative costs, not additive per row.)

## 3. Other modes of travel
Source: [F19B 4](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md#4-other-modes-speeds-as-multiples-of-v-or-fixed), CAN-028#4-other-modes-speeds-as-multiples-of-v-or-fixed; [Core Travel and Transportation](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md#core-travel-and-transportation--approved-working-rules). Vehicle speeds are **travel speeds, not combat movement.** A blocked or ruined road uses the terrain row the GM declares.

| Mode [PROVISIONAL speeds] | Speed | Exertion |
|---|---|---|
| Mounted | multiples of v (section 4) | Animal pays; rider 1 per hour at a trot |
| Bicycle (electric bicycles use this row) | 15 km/h road, 7 trail, 3 open rough; cannot do difficult | 2 stamina/h at Steady; load as foot bands, speed only |
| Motor vehicle (car, pickup, van, motorcycle, all-terrain) | 90 km/h intact highway, 60 intact ordinary road, 30 trail or damaged road, 10 open rough; difficult only with off-road suitability, at 5 | none beyond fatigue notes for the driver |
| Boat, rowed | 4 km/h calm water | 3 per hour; current adds or subtracts the GM's declared amount |
| Boat, engine | 15 km/h calm water | none |
| Farm tractor | 20 km/h any road, 10 on trail, damaged road or open rough | none |

- Intact highway is a maintained limited-access or trunk route; intact ordinary road is any other sound paved or graded road including streets; add traffic as delay, not another speed. Highway = 1.5 × ordinary. Weather moves a segment down one row, once (highway to ordinary road, ordinary to damaged road, damaged road to open rough). Highways do not change foot, mount or bicycle speed. The burden multiplier applies to foot, mounts and bicycles, not to a motor vehicle loaded within capacity (author decision D-P2-03; playtest required). The collision speed classes of combat are a separate scale.
- **Other planning averages (km/h; units: kilometres, 1 mile ≈ 1.6 km):** passenger train 100; high-speed train 240; freight train 55; helicopter 190; small propeller aircraft 210; commercial passenger jet 800; cargo aircraft 640; sailboat 9; cargo ship 33; passenger cruise ship 37; ferry 22; river barge 11. A bus or coach uses the motor vehicle row. These are planning defaults, not maximum speeds or specifications; current, wind and sea state alter speed over ground. Moving time = distance ÷ speed, then add access, loading, boarding, stops, transfers, delays, rest and preparations; a vehicle cannot cross impassable infrastructure because it has a speed rating; speeds never permit ignoring laws, hazards, route access or equipment limits. Calculate multi-leg trips per leg.
- Examples of moving time: 20 km on foot at 4 km/h = 5 h; 120 km at 60 km/h = 2 h; 180 km highway at 90 km/h = 2 h; 60 km damaged road at 30 km/h = 2 h. Further quick-reference journey times are in the owning file.
- Transport records should reference mode, representative vehicle class, route, condition, infrastructure, fuel or power, crew requirements, maintenance, cargo capacity and loading time. Fuel, cargo and maintenance come from their own systems, not from speed alone. New transportation methods (naval, aerial, space, magical, dimensional) require their own approved profiles.

### Vehicle cargo capacity (author decision D-P2-11; fictional values; playtest required)
Capacity = mass of goods in addition to the listed people and what they wear and carry.

| Category | People | Cargo (lb) |
|---|---:|---:|
| Bicycle, electric bicycle | 1 | 50 |
| Motorcycle | 2 | 100 |
| All-terrain vehicle | 2 | 200 |
| Passenger car | 5 | 800 |
| Pickup truck | 3 | 1,500 |
| Cargo van | 3 | 2,500 |
| Farm tractor | 1 | 500 |
| Rowboat or canoe | 2 | 300 |
| Utility trailer (towed) | 0 | 1,000 |

Record each item once with the vehicle as its location (counts against capacity, not anyone's carried load; taking it out returns it to the carrier's load; a trailer's goods count against the trailer). Total item masses (16 oz = 1 lb); an item of unknown mass needs a GM-assigned recorded mass. Goods beyond capacity are not carried. The GM may approve a different figure for an unusual vehicle and records vehicle, figure and reason. If encumbrance is off the table is a guide only. Pack and riding animals and wagons use section 4. (Catalogue entry identifiers are in the owning file.)

## 4. Mounts and animal travel (F19A) — Modules required: animal travel
Source: [F19A](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md#f19a--mounts-and-animal-travel), CAN-028#f19a--mounts-and-animal-travel. Approved working procedure (OD-29, playtest required). **The existing numerical profile is the horse's; the Foundation does not restrict riding animals to horses (CF-024).** No other mount profile is approved here; further mounts and companions use [Mounts and Companions](../../../Rules%20and%20Mechanics/Mounts%20and%20Companions.md) (E11-M1). Animal numbers are fictional statistics.
- **Speed** is a multiple of v (terrain- and weather-adjusted unburdened Steady foot reference). Apply the animal's own load factor once, not the rider's foot burden again.

| Gait | Speed | Animal stamina cost [PROVISIONAL] | Notes |
|---|---:|---|---|
| Walk | 1.25 × v | 2 per hour | Sustainable all day on good footing |
| Trot | 2 × v | 5 per hour | The usual hard-travel gait; fatigues the rider |
| Gallop | 4 × v | 4 per 10 minutes | Only on open, firm ground; a short burst, not a travel gait |

- **Broken terrain** (steep, rubble, dense woods, deep mud): mounted speed capped at 1 × v; gallop infeasible. For accounting only, convert the gallop rate to 24 per movement hour; use cumulative fractional accounting for continuous movement.
- **Animal stamina [PROVISIONAL]** = floor(CON / 2) (horse CON 60: 30; cattle CON 65: 32; working dog CON 40: 20). Rest restores max(1, floor(Smax / 4)) per quiet hour; a night's rest restores the rest if feed and water are adequate. At 0 the animal stops until rested at least one hour **and** recovered at least one quarter of its maximum (integer threshold rounded up). No automatic HP loss; pushing an exhausted animal on is a GM decision with consequences (lame animal, lost mount). Example: a fresh horse (30), eight hours of walk costs 16, leaving 14; four hours of trot costs 20.
- **Load [PROVISIONAL]:** carrying reference = STR × 1.1 lb × quadruped load factor **3** for pack and riding animals (horse STR 70: about 231 lb); load bands as foot (normal ×1; burdened speed ×0.75 and double stamina; heavily burdened ×0.5 and triple). Cattle drawing a cart or sledge use the same figures doubled on smooth surface. The rider counts toward the load.
- **Riding and handling:** Animal Husbandry (PER default, CF-308) unless a riding specialization exists (a distinct R03 modifier; highest relevant competency once); Vehicle Operation for wheeled carts. Walking a known animal on good ground is routine. Trot standard on good footing, challenging (−10) on rough ground or at night. Gallop challenging (−10) on firm ground, difficult (−20) on rough ground or in a crowd; a failure slows the animal to a walk and ends the burst; a critical failure throws the rider (Low environmental harm) and the mount runs off unless bonded or tied. A flighty animal may bolt; the GM calls an Animal Husbandry check when it matters (challenging untrained, standard trained); a bolt ends a chase turn like a failed move. **Mounted combat:** −10 at a gallop, none at a walk or trot; the mount is a large target (attacks against it +10). Mounting or dismounting costs the movement allowance.

| Animal | Walk | Trot | Gallop | Stamina | Pack and draft notes |
|---|---:|---:|---:|---:|---|
| Dog (working) | 1 × v | 1.5 × v | 3 × v | 20 | Light pack up to STR × 1.1 lb × 1 (about 38 lb); no rider |
| Horse | 1.25 × v | 2 × v | 4 × v | 30 | Rider or pack |
| Cattle | 0.75 × v | none | none | 32 | Draft only: pulls load doubled; no riders |
| Goat or sheep | 1 × v | 1.5 × v | none | 22 | A very light pack up to STR × 1.1 lb × 1; herd travel at their pace |
| Wagon with a team | 0.75 × v | 1.25 × v | none | the team's | Needs a road or firm ground; Vehicle Operation for the rig |

Other animals are not travel animals; taming a wild animal does not make it a supported mount.
- **Feed, water and care [PROVISIONAL]:** a mount or draft animal needs **4 food ration units per day**; a dog 1; a goat or sheep 1. Where forage is available the GM may waive the food cost for a day. Heat, cold and heavy work double the day's water and food need, **once** however many apply. An animal without feed loses its stamina recovery that day; one without water at day's end will not travel the next until watered. Care (grooming, hoof and tack checks) is a daily Animal Husbandry maintenance task, routine with time; skipping it for days is a story complication, not an automatic penalty. Animals' units are a declared supply cost subtracted from the same stock and days-of-supply number as the party's (see [Survival](B1-Survival.md)); never a separate animal ledger.

| Animal daily water (US quarts, author-approved 2026-12-10; standardized gameplay references, not physiological requirements) | |
|---|---:|
| Horse | 36 |
| Draft cattle | 44 |
| Milking cow | 100 |
| Dog | 1.5 |
| Goat | 8 |
| Sheep | 6 |
| Laying hen | 0.3 |

One US quart = one water ration unit and counts 2.1 lb when carried (Advanced and Simulation only). Fractions are kept (ten hens = 3). The table is what an animal drinks, not transport: only water actually loaded counts for load, once, plus the container's empty mass. An animal that drinks at a source reached through ordinary resource-access takes nothing from carried stock that day. One animal-day is charged once, to whichever procedure supplies it (the party's stock while travelling, or the farm or settlement while housed there). Heat, cold and heavy work double the day once; production, lactation and workload are already inside the reference value. Only these animals have approved values.

## 5. Environmental hazards (F19C, F19C.1)
Source: [F19C](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md#f19c--core-environmental-hazards), CAN-028#f19c--core-environmental-hazards, #procedure; [F19C.1](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md#f19c1--hidden-obstacles-and-persistent-scene-hazards-od-32), CAN-028#f19c1--hidden-obstacles-and-persistent-scene-hazards-od-32. Approved 2026-12-15 (F19C) and OD-32 (F19C.1), playtest required. A **conditional core procedure in all six presets**: used whenever a hazard arises, never elected as a module, and no campaign has to include hazards (U21-D03).
- Before resolution the GM describes a **warning**, the **threatened character**, a **feasible way to avoid** the hazard, its **harm profile** and the **next consequential exposure interval**; the GM must declare that interval before resolving and may not shorten it afterwards.
- **Routine avoidance needs no roll.** If an uncertain attempt can prevent exposure, resolve the ordinary D100 skill check; failure leaves the character exposed. For ongoing internal exposure use the CON resistance procedure ([B1-Injuries-Recovery-Disease section 6](B1-Injuries-Recovery-Disease.md#6-poison-toxins-and-exposure)) instead of a second avoidance check for the same event. For an area effect use the area-effect rule ([B1-Combat section 6](B1-Combat.md#6-area-effects-f12b-2--one-rule)), not a roll against each source. Record the event and next review on the campaign clock. End exposure checks when the character is clear. Never charge the same exposure twice.

| Hazard | Core adjudication |
|---|---|
| Fire | The declared profile for contact; if Burning, the Burning condition owns recurring harm and ending ([B1-Combat section 5](B1-Combat.md#5-conditions-f12b-1)); do not count the same burning event twice |
| Drowning | Moderate or High profile for a consequential water exposure; Athletics or Survival for feasible avoidance; ongoing inability to breathe uses exposure |
| Suffocation | Exposure rule with a Moderate or High profile selected and declared from the fiction; no separate drowning event for the same inability to breathe |
| Electricity | The hazard's declared profile; the area-effect rule only when the source is an area effect |
| Radiation | Exposure and illness framework with a declared Moderate or High profile; no real doses, thresholds or universal schedule; delayed effects need an established exposure record |
| Heat and cold | Moderate harm profile when actual harmful exposure occurs; ration demand and travel exertion change per Survival and section 2; weather alone never causes HP loss |

- Protection applies only where the gear genuinely covers the harm type. Direct environmental harm has **no degree bonus.** Classify injury from penetrating harm; no automatic death and no stamina-to-HP conversion. Stress only for a distinct pressure event. Example: avoidance fails against a Moderate hazard; D20 12 = base 3, Moderate +1, protection 1 = 3 penetrating harm (moderate injury). As an ongoing exposure with a standard-success result: floor(4 / 2) − 1 = 1.
- **Hidden obstacles and persistent hazards (F19C.1):** before the scene record the hazard's location or area, observable cues, the activating event, consequence, duration or next interval, feasible avoidance, and whether and how it can stop; do not invent them after a roll; a hidden hazard never justifies withholding an observable warning. If interaction is uncertain and a character can perceive the cues, use one appropriate Search or raw PER check (obvious cues need no roll; unavailable sensory information cannot be revealed by chance); success reveals actionable information, failure may cost time or leave uncertainty but does not automatically trigger the hazard; a necessary clue is never gated behind this single roll. If the character avoids the area or takes another feasible route, resolve routinely; otherwise one ordinary check for uncertain avoidance or mitigation with stakes, difficulty and time declared; an uncertain attempt to render it inactive uses the obstacle procedure of the investigation rules. When triggered, resolve harm, condition or resource consequence once; a single event never generates both an avoidance check and a resistance check for the same exposure; record active, inactive or ended; recurring hazards need a declared interval and genuine continued exposure, never an automatic reroll per turn.

## 6. Exploration and extended activities (F19D, U14 8 to 11)
Source: [F19D](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md#f19d--exploration-and-extended-activities), CAN-028#f19d--exploration-and-extended-activities (sections 1 to 4, 6, 7, 8 approved; section 5 is an optional module); [U14 8 to 11](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md#8-universal-exploration-activities).
- **Activities, not roles.** Before a meaningful route segment or site visit, players say what each character is doing; the GM establishes pace, access, duration, supplies and uncertainty. An activity is a description, not a permanent role or extra action; it can change at a meaningful boundary. Routine activity: no roll; uncertain consequence: the relevant skill once for that uncertainty. If the activity requires stopping, record that time; never charge both travel and work for an impossible overlap.

| Activity | Common governing skill | Outcome |
|---|---|---|
| Navigate or survey | Navigation, Search | Known route, landmark, uncertainty resolved |
| Observe or scout | Search, Surveillance | Visible condition or relevant warning |
| Search a location | Search | Accessible evidence or discovered optional detail |
| Gather usable supplies | Survival, Scavenging, Agriculture | Actual local resource lot, if present and accessible |
| Document or communicate | Research, Communications | Usable notes, report or contact |
| Watch over companions | Search, Leadership, Medicine | Assistance, warning or ordinary support |
| Tend equipment or animals | Mechanics, Animal Husbandry | Existing care or maintenance task, declared time |

- No guaranteed resource on success if none exists. Essential clues stay accessible without a successful roll. Do not roll repeatedly for unchanged facts on arrival.
- **Extended research:** set a concrete question, sources and access, governing skill, answer criteria, interval, deadline and consequences. Essential facts need independent accessible routes. Use the extended-task framework (Universal Progress Tracking) only when the work truly spans intervals; one lead and eligible helpers; never duplicate progress from the same evidence or time. Inaccessible records need permission or an alternative source, not a lucky roll. Example: target 6, one hour per interval; strong = 2, exceptional = 3, standard = 1, failure = 0; four hours with 6 progress resolves it.
- **Extended negotiations:** identify participants, authority, feasible terms, objections, interests, evidence, deadlines and fallback. A simple decision uses the social rules; no roll for a routine agreement. Resolve each separable meaningful uncertainty with the governing skill once; opposition only where genuine; the extended-task framework only for sustained non-opposed preparatory work. Repeated persuasion against unchanged refusal is not progress. A contract needs actual consent, not a filled meter. Record accepted and unresolved terms, authority and due dates. No new influence score or automatic standing bonus.
- **Team assistance:** a guide may lead a route check when their expertise is decisive and others can follow; **+5 per relevant helper, maximum two helpers (+10)**, helpers must contribute materially. The lead's success settles the shared uncertainty, not each traveler's individual hazard; a separate individual hazard is resolved once under its owner and is not the same assistance. No skill transfer or free training credit. Example: Navigation 55, two helpers (+10), difficult −20 = target 45; roll 35 is standard success.
- **Organized competitions:** set rules, participants, judging, equipment, prizes, time, safety and ties beforehand. One uncertain head-to-head stage uses ordinary opposed resolution (category, then margin; tie status quo); a relative-only contest may compare failed rolls only when declared so; a required threshold remains a threshold. Several rounds only if each changes a meaningful standing. Results are fictional event records, not a score system. Routine professional demonstrations need no roll.
- **Social and professional gatherings:** frame by purpose, time, participants, goals, restrictions and opportunities; players choose whom to approach; ordinary introductions need no roll; a meaningful uncertain request uses the social rules with opposition only where warranted; record contacts, permissions, verified information, commitments and unresolved questions; larger negotiation uses the paragraph above; NPCs act independently; no universal influence meter, mandatory turn order or automatic reputation.
- **Dungeon and location exploration (U14 9):** locations record entrances, connected areas, access restrictions, observable features, concealed discoveries, hazards, inhabitants and environmental conditions, using narrative connections and the existing time and action economy, with no grid and no mandatory additional exploration turn system.
- **Extended expeditions (U14 11):** use existing extended-task resolution, progress targets, time accounting, resource consumption, assistance and evidence rules; no separate exploration experience-point system.
- **Regional map exploration** is an optional working procedure (OD-29; U21-D02), **off unless elected**, any preset; no map is ever required and no grids. Use a real or fictional regional map with unknown locations distinguished from GM truth; map scales and boundaries are informational; choose any scale; track current position, known routes, landmarks, unresolved areas, actual route distance and conditions; players choose a destination or area; the GM establishes segment costs, meaningful hazards and what can be seen; resolve only meaningful uncertainty; retain unfinished routes; no roll per cell, movement-point currency or guaranteed encounter. Report unverified information as reported until verified.
- **At the table:** declare intent, meaningful stakes, owner, duration and cost; no roll for routine work and one existing check for one uncertainty; record the outcome. No separate exploration or social action economy.

## 7. Expanded vehicle classes and journeys (F19E) — Modules required: expanded vehicle classes
Source: [F19E](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md#f19e--expanded-vehicle-classes-and-journeys-od-30), CAN-028#f19e--expanded-vehicle-classes-and-journeys-od-30. Owner-approved fictional working calibration (OD-30); playtest required. Generic classes, not model specifications. Capacity is additional to listed people and their worn or carried gear. Planning speeds come from section 3. Larger vessels and spacecraft: [B1-Mounted-Vehicle-Vessels-Mass](B1-Mounted-Vehicle-Vessels-Mass.md).

| Class | People incl. crew | Min crew | Cargo lb | Planning km/h | Hull | Armor | Top class | Cover |
|---|---:|---:|---:|---:|---:|---:|---|---|
| Light fixed-wing | 4 | 1 | 300 | 210 | 10 | 0 | Highway | Enclosed |
| Light rotary-wing | 5 | 1 | 500 | 190 | 12 | 0 | Highway | Enclosed |
| Passenger transport aircraft | 100 | 2 | 4,000 | 800 | 20 | 0 | Highway | Enclosed |
| Cargo transport aircraft | 6 | 2 | 20,000 | 640 | 20 | 0 | Highway | Enclosed |
| Sailing vessel | 8 | 2 | 1,500 | 9 | 12 | 0 | Urban | Open |
| River barge | 8 | 2 | 40,000 | 11 | 18 | 1 | Urban | Open |
| Ferry | 60 | 3 | 20,000 | 22 | 20 | 1 | Road | Enclosed |
| Cargo ship | 20 | 4 | 100,000 | 33 | 20 | 2 | Road | Enclosed |
| Passenger ship | 200 | 6 | 20,000 | 37 | 20 | 1 | Road | Enclosed |

- Commercial large vehicles use a representative scene-scale Hull capped at 20; not structural engineering. The GM declares exceptional capacity or availability before play and records the reason. Vehicle Operation for consequential piloting; Navigation for route finding; Mechanics for qualified repairs. Skill cannot substitute for missing authorization, crew or equipment.
- **Supply and crew:** before departure record feasible crew, qualifications, route, capacity, usable condition and a scenario-defined resource allowance for planned moving hours (generic default: one game travel-use per moving hour; no real volume). Record actual fractional moving time and charge the difference between ceil(cumulative eligible moving hours) and uses already charged; splitting never charges twice. A sail-only leg has no propulsion fuel cost (normal provisions apply). No departure without feasible resources; planned hours spend nothing until used.
- Check only on a consequential uncertainty (poor conditions, obstruction, unavailable infrastructure, fault): declare feasible outcome, difficulty, time, mitigation and consequence before the single eligible check. Failure: declared delay, diversion, lost resource or existing damage if the fiction supports it; critical failure: declared complication, **never an automatic crash**. Infeasible route stops travel.
- **Hull and vehicle combat integration:** Hull armor and the half-Hull and zero-Hull states apply as in [B1-Combat section 9](B1-Combat.md#9-vehicle-combat-f12b-4--modules-required-vehicle-combat); for aircraft airborne and vessels afloat the ground-vehicle "coasts to a stop" clause is replaced by the fiction (a feasible safe interruption or threatened emergency; one consequential Vehicle Operation check only if plausible control remains, otherwise a declared incident and existing collision or exposure once); no automatic occupant harm merely for Hull loss. Collision uses the actual feasible class; no cross-domain speed comparison; chase only where both can contest the same fictional route. Example: ferry 44 km at 22 km/h = 2 moving hours plus stops; two generic propulsion uses.

## 8. Travel complexity and the travel worksheet
Source: [U14 12](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md#12-travel-and-exploration-complexity); [GM-08 Travel resolution and Route worksheet](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md#travel-resolution) (shared tables).

| Configuration | Travel procedure |
|---|---|
| Quick Start | Narrative travel and essential hazards |
| Casual | Declared journey duration and major events |
| Standard | Reference travel blocks, supplies and exertion |
| Advanced | Route segments, terrain, pace and load |
| Simulation | Detailed schedules, maintenance and logistics |
| Custom | Selected compatible procedures |

Quick Start and Casual keep feasibility adjudication without mandatory encumbrance calculations. Six travel resolution steps: (1) route (origin, destination, distance, known or unknown, alternatives); (2) access (roads, bridges, permissions, terrain, infrastructure, profile); (3) conditions (weather, shelter, exposure, load, transport condition); (4) resources (time, fuel, food, water, equipment, safe stops); (5) hazard — roll **only** when the outcome is uncertain and consequential; (6) consequence — advance actual time; record spent resources, discovered information and changed access. Route worksheet columns: leg, distance and terrain, travel mode, access and weather, time estimate, fuel and supplies, hazard or change.

## 9. Not shown (and why)
- **GM ONLY:** vehicle record format (GM-only block); GM-08 heading wrapper (GM audience; its Shared tables are shown above); covered by RR-B3.
- **Reference configuration of a named setting (not universal):** the horses-only restriction (archived, CF-024); per-profile application notes for the Blackbox reference profiles; catalogue identifiers for vehicles.
- **Not play rules:** U14 decision list, map illustration note, judgment-call registers, acceptance notes, the "Travel planning calculator" illustration, the superseded pre-amendment U14-20 wording (Superseded, archived).
- **Proposed or not yet developed:** dungeon-generation procedures, magical, dimensional and space transportation (need approved profiles; supernatural travel is an ability effect in Magic section 17).
