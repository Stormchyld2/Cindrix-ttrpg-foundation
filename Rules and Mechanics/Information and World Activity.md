# Information and World Activity

**Status of this file.** SUP-2a (information channels, disasters and return, infrastructure networks, research and innovation: the parts that rest on accepted rules) is **implemented and self-verified on 2026-12-25, independently verified by Atlas and formally accepted by the owner on 2026-12-25 (CF-290, accepted baseline `e0c5ca6`). Calibration, human playtesting, paper-play usability and final release acceptance remain outstanding.** Approval authority: owner decisions SUP2a-D01 to SUP2a-D04 (Option A each, CF-278 to CF-281) and binding clarifications 36 and 37 (CF-270). Research basis: RD-031 areas 8, 11, 12 and 19. **SUP-2b** (the technology and equipment parts of these areas) is **gated** on SUP-2a and E16-M2 acceptance and **is not written here**.

**What this file is.** Four optional sets of **paper records** on existing owners: how a message travels (section 3), how a disaster unfolds from event to return (section 4), how a network of services depends and fails (section 5), and how research moves from discovery to an accepted item (section 6). It defines **no capacity figure, severity scale, research currency, reliability roll, die, pool or number.** Numbers in this file are existing rules it cites.

**Classification.** Framework: owner-approved decisions. Calibration and human playtesting are **outstanding**. Fixed principles: D100 and D20; skills core; theater of the mind; minimal bookkeeping; paper only; no grid.

---

## 1. Scope and ownership

| Existing owner | Still owns |
|---|---|
| [Investigation](Investigation.md) (F15) | Evidence levels, verification of information, false records |
| [World Simulation](World%20Simulation.md) (F24) | The clock, due events, who learns what and when, lasting conditions |
| [Travel and Environment](Travel%20and%20Environment.md) (F19C hazards; F19D section 2 extended research) | Hazard events, exposure, research procedure, travel |
| [Survival](Survival.md) (F20) | Supply, shelter, deprivation |
| [Property and Facilities](Property%20and%20Facilities.md) (F22, F22F utilities) | Condition, utility states, capacity, repair stages |
| [Universal Progress Tracking](Universal%20Progress%20Tracking.md) (UPT) | Tracker sizes 4, 6, 8 and 12; one tracker per task |
| [Crafting](Crafting.md) (F21) | Prototype production and quality |
| [Advancement and Training](Advancement%20and%20Training.md) (F10) | Training credit |

The owner governs wherever this file differs.

## 2. Module status and switching

**Elective, off by default, available in every preset** (Optional Rules row **SUP2A-WORLD**). Each of sections 3 to 6 may be used alone. A game that does not select the module has no channel record, no disaster chain, no network record and no research record from this file; F15, F19C, F19D, F20, F22 and UPT work exactly as before. A message that is simply told, a storm that is simply narrated and a book that is simply read need **no record**.

## 3. The channel record (SUP2a-D01)

A **channel** is how information travels between people: a messenger, a letter, a signal fire, a radio link, a courier network, a town crier, a rumor path, a data link.

| Field | Content |
|---|---|
| **Channel and medium** | A name and what carries it |
| **Senders and receivers** | Who can send, who can receive, in what places |
| **Delay** | **A game value** stated by the game or the GM ahead of time (how long a message takes, as a duration on the F24 clock); where the route is a journey, the existing travel rules decide the time |
| **Reliability** | In **plain words** (dependable, patchy, watched, seasonal). **No number and no roll** |
| **Dependencies** | The service it needs (a road, a relay, power, a communications service of a network record, section 5) |
| **Who can read or alter it** | Who might intercept, copy, delay or change a message |

1. **Routine delivery needs no roll.** A message sent on a working channel arrives after its delay.
2. **A message that is lost, altered, delayed or misread has a cause the GM states** (a closed pass, a bribed courier, an outage in a network, a rushed copyist, a language gap) **before it happens or when discovered**, never "because the die said so". A cause that is also an event (a storm, an outage) is recorded once in its owner.
3. **Information reliability is distinct from channel reliability** (clarification 36). **Successful delivery does not make a message true.** What the message says is judged with **F15 evidence levels** (for example, a reported claim, a witnessed fact, a verified record); a dependable channel can carry a false report and a patchy one a true report.
4. **Who learns, and when,** follows F24 (who learns when). A message does not reach someone who has no route to it, and it reaches them **after** the delay.
5. **Interception and falsification** are F15 matters (false records, F15D) and F16 where persuasion is involved; the channel record only states who **could** do it.
6. **Communications are a service** a network record (section 5) may supply. When the service is Unavailable, the channel using it fails **through that dependency**, and **no second penalty** is charged.
7. **Secrecy and consent.** A player never has a character's private message read aloud without the owner's consent; GM-only facts (a hidden interceptor) stay GM-only until discovered.

**Worked example (a lost message).** A harbour master sends word to an inland fort by courier on a mountain road (channel: courier; delay: four days, a game value; reliability: seasonal; dependency: the pass). A landslide closes the pass (a hazard event, F19C, scheduled in F24). The courier is delayed: the **cause is stated**. The fort learns nothing for the duration; when a trader arrives with a rumor of the closure, the fort's commander weighs it at the evidence level of "reported by one source" (F15). The letter, if it arrives, reaches the fort **after its delay and not before**, and what it says is judged on its own evidence.

**Worked example (technological).** A research station's data link depends on a communications service of the station's network record. The service is Limited after a power fault, so the channel is patchy: messages arrive late; a garbled message is **misread** because a relay dropped part of it, a cause the GM states. Reliability words, not numbers.

## 4. The disaster chain (SUP2a-D02)

A **disaster** is a hazard event with wide effect on a place or group: a flood, a fire, a quake, a plague wave, a failure of a system, a monster attack, a supernatural catastrophe. It is written as **one chain of linked records**, each stage using an existing owner.

| Stage | Record | Owner |
|---|---|---|
| **1. Hazard event** | What happened, where, when, the observable hazard, who is warned and how | F19C (hazard), F24 (event and lasting condition) |
| **2. Evacuation** | Who leaves, by which routes, with what, how long it takes (**game values** the game or GM states) | Travel (F19), F20 (supply carried) |
| **3. Shelter and reception** | Where evacuees stay, who receives them, the capacity the receiving place states (a **game value**), what they are given | F22 (property), F20 (shelter, supply), F18 (costs, obligations) |
| **4. Return or resettlement** | When and whether people return, what is repaired first, what has been lost | F22 and UPT (repair), F24 (time), F23 (faction projects) |

1. **Shelter is counted once.** A person is sheltered in one place at a time and counted in one capacity; moving them between places changes the record, not the count.
2. **Durations and capacities are game values** stated by the game, the profile or the GM before they matter. **No disaster severity scale, schedule or population ledger** exists in the Foundation.
3. **Supply uses F20 and actual stock**: relief comes from stocks that exist, labor that exists and access that exists, **not from imaginary resources** (RDA availability distinguishes market access from stock; a shopping trip in progress is not interrupted by an ordinary refresh).
4. **Time is one clock** (F24). Evacuation, shelter and return use the same clock as everything else; nothing is regenerated, healed or paid free by elapsing time.
5. **Harm to characters** uses Injuries and Recovery and the existing exposure rules; evacuees' conditions are not a new track. Consequences are recorded once.
6. **Recovery projects use real materials, work and prerequisites** (F22, F21, UPT), **not a generic disaster health value** and not an automatic clock.
7. **Players keep agency.** They may lead, flee, help, refuse, loot or stay; the consequences follow from the actual facts, and descriptions of suffering respect the table's boundaries.
8. A **lasting condition** (a flooded district, a contaminated well) is an F24 lasting condition with its own end; it is not copied into every record that mentions it.

**Worked example (flood).** A river floods (stage 1: hazard event, F19C, scheduled on the F24 clock; lasting condition: the lower road is impassable). Stage 2: 40 households leave the lower district over two days by the upper road (values the GM states: two days). Stage 3: the upper village's meeting hall shelters them (an F22 record; capacity stated as "about forty households with crowding"; shared supply from the village's store: an F20 record that now shows the stock falling). Meanwhile a clinic's water supply is cut (a network record, section 5). Stage 4: when the water recedes, a UPT project repairs the lower road (size set by the GM); households return as the road reopens. Each household and the shelter are **counted once**; the relief grain is **spent once**.

## 5. The network record (SUP2a-D03)

A **network** is a set of services or links and what depends on what: power, water, sanitation, communications, a road system, a port and its quays, a courier chain, a magical conduit, any service the game states.

| Field | Content |
|---|---|
| **Network and owner** | Name, who runs it, who maintains it, who may use it |
| **Elements** | Each element (a pump, a relay, a bridge, a depot, a ward-stone) with its **F22 condition state** (the existing condition steps) and its **utility state** where it supplies a service (**Available, Limited or Unavailable**, as the existing F22F states) |
| **Depends on** | For each element, **what it depends on** (power for the pump, the pump for the clinic, the relay for communications) |
| **Served** | Who or what the network serves, by place and function |
| **Alternatives** | Redundancy, stores, backups, manual operation, isolation points (written plainly) |
| **Repair** | The repair project: a UPT tracker of one of the standard sizes, using existing repair stages |

1. **A failure follows its dependencies.** An element that fails (condition or utility state) makes **its dependents** Limited or Unavailable **only through the dependencies written in the record** (clarification 36). A failure never spreads by a general rule. **Redundancy, alternative supply and isolation may stop further failure** when the record states them.
2. **A required service that is Unavailable stops a function** even if other services are available; a clinic without its water supply does not operate because it still has power (F22F). **Stored stock is not an installed service**; it satisfies only the use the existing rules permit.
3. **Use the existing rules; do not duplicate them.** Utility states and function capacity are those of Property and Facilities. **No capacity figure** is supplied here; any capacity a game states is a **game profile value** the owner approves.
4. **One recorded outage, not two penalties.** A communications outage that blocks a channel, a power outage that stops a workshop and a road closure that stops a trade route are **the same recorded outage** used by each dependent; no regional penalty is added.
5. **Repair is a UPT project** (one tracker, standard sizes 4, 6, 8 or 12, stages for a large project). **Restoring condition does not create fuel, water, labor or access**; supply is separate.
6. **Record only what matters.** A small hamlet's single well needs one line, not a network.
7. **Communications as a service**: a network element supplying communications is the dependency a channel record (section 3) names.
8. A network of **mundane, magical or technological** services is described by the game; the Foundation supplies no default modern service.

**Worked example (a utility chain).** A district's water network: reservoir (condition: sound), pump station (depends on power), main (condition: worn), clinic and bakery (served). The power element fails (condition: damaged). The pump is Unavailable through its dependency; the clinic's water is Unavailable and it stops operating; the bakery has a **well** (an alternative stated in the record), so it is unaffected. A UPT project (size set by the GM) repairs the power element; restoring condition does not refill the reservoir, which is a separate F20 and supply matter.

## 6. Research and innovation (SUP2a-D04)

Three **stages** are kept apart (clarification 37): **discovery** (finding out something), **prototype** (building a thing from the discovery) and **accepted item** (a thing that works in the setting and the game accepts as available).

| Stage | What it is | Owner and procedure |
|---|---|---|
| **1. Discovery** | An objective, sources, access, hypotheses and what counts as evidence. Routine reading yields available information; a meaningful uncertainty is resolved by the appropriate skill | F19D section 2 (extended research), F15 (evidence levels), **one UPT tracker** for qualifying multi-interval work |
| **2. Prototype** | A working example built from components | F21 crafting with actual components; **each hour counted once** with the discovery's hours |
| **3. Accepted item** | The prototype passes its **stated fictional testing criteria**. If it operates **entirely within established approved mechanics**, it may enter ordinary play as an item. If it needs a **genuinely new mechanical capability, modifier, exception or profile value**, it stays an **experimental prototype** and is **mechanically unavailable** until the owner approves that capability | F21 acceptance steps; catalogue interfaces for any listing of an item within established mechanics |

1. **Research record fields:** objective; evidence criteria; sources and their access; capability and equipment; constraints and deadline; the work interval; the UPT tracker; findings and their **evidence levels**; stage; interruptions.
2. **Evidence is preserved even if the research fails.** A failed project leaves what it found; **interrupted projects keep progress** under UPT.
3. **A completed tracker delivers the declared finding supported by evidence, not certainty and not an object.** A discovery is **not** a safe, reliable, reproducible or commercially available prototype (clarification 37).
4. **Prototype to accepted item is separate, and four things are never the same:** (i) **fictional reliability** (the prototype met its stated testing criteria), (ii) **reproducibility** (it can be built again), (iii) **commercial availability** (it can be bought) and (iv) **mechanical authorization** (a new capability, modifier, exception or profile value approved by the owner). Stage 2 uses F21 and components; stage 3 follows testing and the stated acceptance criteria. **Successful fictional testing does not itself authorize a new mechanical capability, modifier, exception or profile value.** An **experimental prototype may be documented as such** (its construction, tests and the capability it claims) **without being represented as an approved equipment entry**. Failing a test returns work to stage 2 or 1 with what was learned.
5. **Time and training are counted once.** An hour is credited to the research tracker **or** to training under F10, not both. A qualifying learning outcome gives training credit only under F10.
6. **No automatic breakthrough and no research currency or track.** Research success never creates points, a pool or an unlock.
7. **A new capability is added to the game only by the owner, one capability at a time** (magic, a new technology, a new rule). A discovery **within established mechanics** (a better route, a recipe variant using existing rules, an item already in the catalogues, a new fact in the setting) is **ordinary play and needs no owner-level approval** (clarification 37).
8. **Dissemination follows actual access (F24).** A finding spreads through channels (section 3), not by existing.
9. **No real-world hazardous recipes** or operational engineering: research is fictional.

**Worked example A (an invention within established mechanics).** A scholar and a smith study a recovered diagram of a better hinged shutter lock (stage 1: objective; sources: the diagram and the scholar; a UPT tracker of size 6; evidence level "single source" until tested; the finding is the design). They build a prototype from ordinary components (stage 2: F21, the actual components, hours counted once with the tracker's hours). A fictional test shows it jams under load: back to stage 2 with that learning. A modified prototype passes its stated testing criteria. Because the lock **operates entirely within established mechanics** (an ordinary lock item with existing difficulty and condition rules), it **enters ordinary play** through the existing item and catalogue procedures with **no owner-level approval**. Testing established fictional reliability only; whether it is reproducible or sold is a separate matter (F21, F18).

**Worked example B (a new mechanical capability).** A recovered diagram suggests an energy-storage concept that no approved rule supports (stage 1 as above; the finding is the concept, supported by evidence). The group builds a prototype (stage 2) and a fictional test passes its stated criteria: the device does what the fiction says. **That success does not authorize a new mechanical capability, modifier, exception or profile value.** The prototype is documented as an **experimental prototype**, not as an approved equipment entry; the story may use it as a fictional object, but **its new capability is mechanically unavailable** (no rule, no modifier, no power source behaviour) **until the owner approves it, one capability at a time.** Nothing is lost: the research, the prototype and its test record remain, and no research currency, extra tracker or automatic breakthrough exists.

## 7. Interaction with other rules

Evidence and communication follow F15; time follows F24; costs and obligations follow F18; harm follows Injuries and Recovery; shelter, supply and deprivation follow F20; property and utility follow F22 and F22F; training follows F10. **No record in this file is a second ledger.** The technology and equipment parts of channels, networks and research (devices, power sources, advanced equipment) are **SUP-2b** and wait for their gate.

## 8. Exceptions

1. A network with **no dependencies** (one standalone well) is a single element.
2. A channel with **no delay** (speech in the same room) needs no record.
3. A **disaster that is a single event** (a fire in one building) needs only stage 1 and the property records.
4. A **research project with no tracker** (a simple lookup) is routine and needs no record.
5. Settings with **no communications service** simply have channels of messengers and rumor.

## 9. Judgment-call register

| # | Judgment | Where |
|---|---|---|
| J1 | Delay and capacity are "game values" the GM or game states in advance | Sections 3 and 4 |
| J2 | A service element's state uses the existing F22F three states | Section 5 |
| J3 | Discoveries within established mechanics need no owner approval; only new capabilities do | Section 6 |

## 10. Acceptance (RD-031 conditions, desk check)

(a) Complete route: sections 3 to 6 with fields, rules and examples; templates CHANNEL-RECORD and NETWORK-RECORD. (b) Disabled: no burden (section 2). (c) One profile and several; mundane, fantasy and technological contrasts (examples). (d) One authoritative state: shelter once, outage once, hour once. (e) References resolve (link check in the evidence file). (f) Desk checks recorded apart from independent verification and playtesting. (g) Paper only; no grid.

**Outstanding:** independent verification, human playtesting, calibration; SUP-2b gated. Nothing is accepted.
