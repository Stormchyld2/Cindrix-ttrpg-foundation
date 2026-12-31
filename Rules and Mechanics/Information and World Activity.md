# Information and World Activity

**Status of this file.** SUP-2a (information channels, disasters and return, infrastructure networks, research and innovation: the parts that rest on accepted rules) is **implemented and self-verified on 2026-12-25, independently verified by Atlas and formally accepted by the owner on 2026-12-25 (CF-290, accepted baseline `e0c5ca6`). Calibration, human playtesting, paper-play usability and final release acceptance remain outstanding.** Approval authority: owner decisions SUP2a-D01 to SUP2a-D04 (Option A each, CF-278 to CF-281) and binding clarifications 36 and 37 (CF-270). Research basis: RD-031 areas 8, 11, 12 and 19. **SUP-2b** (the technology and equipment parts of these areas: communications technology, advanced networks and utilities, prototypes of advanced items and enterprise references, Part 2, sections 11 to 23) is **implemented and self-verified on 2026-12-25** under owner decision SUP2b-D01 (Option A, CF-282) and binding clarifications 36 and 37 (CF-270), after the formal acceptance of SUP-2a and E16-M2 (CF-290, CF-291); **Part 2 was independently verified by Atlas and formally accepted by the owner on 2026-12-25 (CF-293, accepted baseline `cda09f0`); calibration, human playtesting, paper-play usability and final release acceptance remain outstanding.** Dependencies met: E14-M1, E14-M2, E16-M1 and E16-M2 (accepted).

**What this file is.** Four optional sets of **paper records** on existing owners: how a message travels (section 3), how a disaster unfolds from event to return (section 4), how a network of services depends and fails (section 5), and how research moves from discovery to an accepted item (section 6). It defines **no capacity figure, severity scale, research currency, reliability roll, die, pool or number.** Numbers in this file are existing rules it cites. **Part 2 (SUP-2b)** adds how these records join the device, power and advanced-equipment records of Technology and Equipment Design: a technology label, device, power and service references, prototypes valued and reviewed once, and enterprise references. It adds **no technology level number, research currency, capacity table or mechanical capability** beyond the owner's approved decisions.

**Classification.** Framework: owner-approved decisions. Calibration and human playtesting are **outstanding**. Fixed principles: D100 and D20; skills core; theater of the mind; minimal bookkeeping; paper only; no grid.

---

# Part 1. Channels, disasters, networks and research (SUP-2a)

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

**Part 2 (SUP-2b)** is a separate elective module row, **SUP2B-TECH**, off by default, available in every preset. It needs Part 1 (row SUP2A-WORLD). Where the game does not select Technology (E14-TECH) or Equipment Design (E16-EQUIP), the Part 2 references name ordinary item and property records only, and the technology label is plain words. A game that does not select SUP2B-TECH has **no technology label, no device, power or service reference and no research record from Part 2**; Part 1, Technology and Equipment Design work exactly as before.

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

**Worked example (flood).** A river floods (stage 1: hazard event, F19C, scheduled on the F24 clock; lasting condition: the lower road is impassable). Stage 2: 40 households leave the lower district over two days by the upper road (values the GM states: two days). Stage 3: the upper village's meeting hall shelters them (an F22 record; capacity stated as "about forty households with crowding"; shared supply from the village's store: an F20 record that now shows the stock falling). Meanwhile a clinic's water supply is cut (a network record, section 5). Stage 4: when the water recedes, a repair project follows the owning F22/F21 procedure; in this example, assume no existing progress measure governs and the sustained work uses a UPT tracker (size set by the GM); households return as the road reopens. Each household and the shelter are **counted once**; the relief grain is **spent once**.

## 5. The network record (SUP2a-D03)

A **network** is a set of services or links and what depends on what: power, water, sanitation, communications, a road system, a port and its quays, a courier chain, a magical conduit, any service the game states.

| Field | Content |
|---|---|
| **Network and owner** | Name, who runs it, who maintains it, who may use it |
| **Elements** | Each element (a pump, a relay, a bridge, a depot, a ward-stone) with its **F22 condition state** (the existing condition steps) and its **utility state** where it supplies a service (**Available, Limited or Unavailable**, as the existing F22F states) |
| **Depends on** | For each element, **what it depends on** (power for the pump, the pump for the clinic, the relay for communications) |
| **Served** | Who or what the network serves, by place and function |
| **Alternatives** | Redundancy, stores, backups, manual operation, isolation points (written plainly) |
| **Repair** | Reference the owning repair procedure and its progress record. Use a UPT tracker of a standard size only for qualifying extended repair work not already measured by an owning rule (see rule 5 below). |

1. **A failure follows its dependencies.** An element that fails (condition or utility state) makes **its dependents** Limited or Unavailable **only through the dependencies written in the record** (clarification 36). A failure never spreads by a general rule. **Redundancy, alternative supply and isolation may stop further failure** when the record states them.
2. **A required service that is Unavailable stops a function** even if other services are available; a clinic without its water supply does not operate because it still has power (F22F). **Stored stock is not an installed service**; it satisfies only the use the existing rules permit.
3. **Use the existing rules; do not duplicate them.** Utility states and function capacity are those of Property and Facilities. **No capacity figure** is supplied here; any capacity a game states is a **game profile value** the owner approves.
4. **One recorded outage, not two penalties.** A communications outage that blocks a channel, a power outage that stops a workshop and a road closure that stops a trade route are **the same recorded outage** used by each dependent; no regional penalty is added.
5. **Repair follows its owning rule first.** Use the applicable F21/F22 repair procedure, its required labor hours, stages, materials, qualifications, checks and existing progress record. Routine repairs and single uncertain acts use their existing procedure without a tracker. Use [Universal Progress Tracking](Universal%20Progress%20Tracking.md) only for qualifying extended repair work whose progress is not already recorded by an authoritative measure (UPT sections 1 and 9): one tracker, standard sizes 4, 6, 8 or 12, stages for a large project. Never add a UPT tracker for work already measured by labor hours, stages or another governing progress record. Reference that record in the network; do not copy it. **Restoring condition does not create fuel, water, labor or access**; supply is separate.
6. **Record only what matters.** A small hamlet's single well needs one line, not a network.
7. **Communications as a service**: a network element supplying communications is the dependency a channel record (section 3) names.
8. A network of **mundane, magical or technological** services is described by the game; the Foundation supplies no default modern service.

**Worked example (a utility chain).** A district's water network: reservoir (condition: sound), pump station (depends on power), main (condition: worn), clinic and bakery (served). The power element fails (condition: damaged). The pump is Unavailable through its dependency; the clinic's water is Unavailable and it stops operating; the bakery has a **well** (an alternative stated in the record), so it is unaffected. A repair project follows the owning procedure for the power element; in this example, assume qualifying extended work without an existing progress measure, so one UPT tracker (size set by the GM) is used; restoring condition does not refill the reservoir, which is a separate F20 and supply matter.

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

Evidence and communication follow F15; time follows F24; costs and obligations follow F18; harm follows Injuries and Recovery; shelter, supply and deprivation follow F20; property and utility follow F22 and F22F; training follows F10. **No record in this file is a second ledger.** **The technology and equipment parts of channels, networks and research (devices, power sources, advanced equipment) are Part 2 (SUP-2b, sections 11 to 23) and use the Technology and Equipment Design records without copying them.**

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

**Outstanding:** human playtesting, calibration and paper-play usability. Part 1 is accepted (CF-290) and Part 2 (SUP-2b) is accepted (CF-293).

---

# Part 2. Advanced infrastructure, utilities, communications and research (SUP-2b)

## 11. Scope and ownership (Part 2)

SUP-2b (decision SUP2b-D01, Option A, CF-282; binding clarifications 36 and 37, CF-270) joins the four SUP-2a record sets of Part 1 to the **device and power records** of [Technology](Technology.md) (E14-M1, E14-M2) and to the **valuation and collective balance review** of [Equipment Design](Equipment%20Design.md) (E16-M1, E16-M2). It owns only: the **technology label** on a channel, network or research record (section 13); how a **communications channel** names the devices and power it depends on (section 14); how an **advanced network or utility** names the device and power records its elements are (section 15); how a **prototype of an advanced item** reaches an accepted item (section 16); and how an **enterprise** refers to all of these (section 17).

It does **not** own, and creates **no second record of**: the device record, the power source record, the technology label's parent profile label (Technology section 3), the item valuation, the collective balance review, the enchantment record, the substance record, the recipe record, condition and repair, the enterprise record (Enterprise and Trade, SUP-3) or the research stages (Part 1 section 6). Where this part and an owner differ, **the owner governs**.

It adds **no technology level number, no research currency, no capacity table, no device table, no reliability roll, no new die, pool, tier, rarity score, price or number, and no mechanical capability that an owner has not approved.** The only numbers in this part are existing rules it cites.

## 12. Fixed principles (Part 2)

1. **One authoritative record per resource and per dependency.** A charge, a reserve, a condition, a delay, a dependency and an outage are each written **once**, at the record that owns them. Every other record **refers** to that record by name and never copies its value.
2. **Information reliability is distinct from channel reliability** (clarification 36). Whether the means works is not whether the message is true.
3. **Failure follows established dependencies only** (clarification 36). A failure never spreads by a general rule; redundancy, an alternative supply and an isolation point may stop it where the record states them.
4. **Discovery, prototype and approved capability stay distinct** (clarification 37). Research success does not make a prototype safe, reliable, reproducible or available.
5. **An ordinary invention within established mechanics needs no owner approval** (clarification 37); a genuinely new mechanical capability, modifier, exception or profile value is added only by the owner, one capability at a time.
6. **Depleted is not broken; damaged is not empty** (Technology section 5 rule 5). Power, condition and operator requirement stay separate.
7. **No numbers are invented.** Delays, capacities, durations and amounts are **game values** a game or the GM states in advance, in units the game states.

## 13. The technology label (SUP2b-D01)

A **technology label** is **one or two descriptive words** on a channel, network element, device reference or research record that say what kind of technology it is in the setting: "courier and signal flag", "wired telegraph", "relay tower", "orbital relay", "ward-stone chain", "mechanical clockwork", or a game's own word.

1. **A technology label is a note, not a rating.** It is **not a technology level number** and not a scale (Technology section 3, E14-M1-D01). Where the game also uses a Technology section 3 level label for the region, the technology label may repeat it or refine it; neither carries a number.
2. **A label grants no modifier, ability, capacity, speed, range, bonus or reliability.** Everything a communications or utility technology actually does is stated by the record's own fields (delay, reliability words, dependencies) or by an approved device record.
3. **A label never changes availability, price, supply or economy** (CF-044). Those are separate domain selections of [Campaign Profiles](Campaign%20Profiles.md).
4. **A label is optional.** A record with no label is exactly as valid as before. The Foundation supplies **no list of labels**; a game writes its own.
5. **Comparisons across labels** (for example a wired link and a courier) follow the stated fields: the shorter stated delay arrives first; the dependency that fails first fails first. **No label outranks another.**

## 14. Communications technology (SUP2b-D01, clarification 36)

A communications technology is written as a **channel record** ([Part 1 section 3](#3-the-channel-record-sup2a-d01)) with a **technology label** (section 13). It adds only **references**, in the existing Dependencies field.

| Reference | What it points to | Where the state lives |
|---|---|---|
| **Device reference** | The **device record** (Technology section 4) of each sending or receiving instrument, or the **ordinary item record** where the instrument is ordinary equipment needing no ability record (a signal lamp, a flag set, a handset whose use is ordinary) | The device or item record: its condition (Usable, Degraded, Unusable) and its operator requirement |
| **Power reference** | The **power source record** (Technology section 5) that supplies the instrument: independent, replaceable or shared | The power source record, **at the supplying asset**: capacity, current quantity, who draws on it |
| **Service reference** | The **communications service** of a network record (Part 1 section 5, or section 15 below) the channel rides on | The network record's element and its utility state |

1. **The channel record states no charge, no condition and no capacity.** It names the device, the power source and the service. Their values are read from their own records. **A copy of a reserve, a condition or an outage inside the channel record is an error.**
2. **Routine delivery needs no roll** (Part 1 section 3 rule 1), including on a technological channel. The delay is a **game value** stated in advance on the F24 clock; the technology label does not alter it.
3. **A failure follows the references.** If the sending instrument is Unusable, if its power source is depleted or if the communications service is Unavailable, the channel is **unavailable through that one dependency**. **No second penalty** is charged to the channel, to the message or to the people who use it. **Depleted is not broken**: a channel whose instrument has an empty source resumes when a source is supplied, and a damaged instrument that still holds charge is Degraded, not empty.
4. **Shared power is recorded once.** Several instruments drawing on one generator are **one reserve at the generator** (Technology section 5, Shared). Two channels that use the same relay share **one** relay record and **one** outage.
5. **Information reliability stays separate** (clarification 36). A working technological channel can carry a false report and a failing one a true report. What the message says is judged with **F15 evidence levels**; **a recorded or machine-delivered message is not more true because the means is advanced**, and a forged or altered message is an F15 false-record matter. The channel record states only who could read, delay, copy or alter a message.
6. **Operating an instrument** follows Technology section 14. An instrument designed for ordinary untrained operation (a plain handset button) may be operated by an untrained character where that operation has no established prerequisite; an operation that carries one (encoding, repairing a relay, aiming a directional link) still needs that skill, training or competency. **An instrument never waives a prerequisite, gives no extra action and carries no bonus table.** A situational modifier on an instrument is a game profile value the owner approves, inside the stacking limits and counted once.
7. **Interception and counter-measures are devices.** A device that listens, jams or blocks is a device record like any other, with its own power source and condition. **What it can achieve is stated in plain words** (for example "blocks the relay while powered") and uses the channel's own dependencies; it is **not** a new roll against channel reliability. Any effect that is not already within established mechanics is a **new capability** (section 16 rule 7).
8. **Automated relays and intelligent routers.** An automatic relay is an item or device record with no turn. A communications intelligence that chooses its own actions is a creature or NPC record under Technology Part 2 (E14-M2) and Summoning and Transformation, with its own entity contract; it is **not described here**.
9. **Magical and mixed channels** (a scrying link, a bound messenger) use the same record. A magical channel's source is its **enchantment record** (Rituals and Enchantment) or its **ability record**; a game may mix a device and a ritual in one channel, each referenced at its own record. **Charges stay at the enchantment record; power stays at the power source record.**
10. **No capacity figure.** No bandwidth, range or traffic number exists. A channel that cannot carry a message of a kind says so in words ("cannot carry images").

## 15. Advanced networks and utilities (SUP2b-D01, clarification 36)

A **network record** (Part 1 section 5) may name elements that are **devices or power sources**: a pump powered by a generator, a relay tower on a battery bank, a ward-stone supplied by a spring of power. Part 1's rules apply unchanged. This section adds only **how an element refers to its authoritative records**.

| Element is | The network record refers to | Where the state lives |
|---|---|---|
| A **power source** (generator, cell bank, fuel store, spring of power) | The **power source record** (Technology section 5) | Capacity, current quantity, who draws on it: **at the source only** |
| A **device** (pump, relay, switch, lock, controller) | The **device record** (Technology section 4), or an ordinary item or asset record | Condition; operator requirement; the device's own source |
| A **structure, line or channel** (a main, a road, a cable run) | The F22 property record | F22 condition state and utility state |
| A **magical conduit or ward** | The **enchantment** or ability record | Charges, host-damage statement, persistence (Rituals and Enchantment) |
| An **automated controller that chooses its own actions** | The creature or NPC and entity records (Technology Part 2) | Its own record; it is **not** a network element's condition |

1. **The network record holds dependencies and the one current outage; it holds no values of its own.** **Depends on** names what an element needs; **Alternatives** names redundancy, stores and manual operation. The charge, the condition and the capacity are at the owning record. A network record that copies them is in error.
2. **Power draws are recorded once, at the supplying source** (Technology section 5 rule 1). A generator that feeds a pump, a lamp and a lock is **one reserve**; the three dependents are listed in the network record's **Depends on** and the quantity is spent at the generator. **No device keeps a private copy** and no duplicate depletion check is made.
3. **Utility state and condition stay two things.** An element is Unavailable because **its power source is empty** (state at the source; the element is intact) or because **the element is Unusable** (condition at the element). Either cause is **one recorded outage**, used by every dependent, with **no second penalty**.
4. **Replacing, moving and reconnecting a source** follow Technology section 5: a replacement has its own capacity and quantity; disconnection does not refill; reconnection does not restore what was spent; copying a record does not copy the charge. **Restoring condition does not create fuel, water, labor, charge or access** (Part 1 section 5 rule 5); supply is a separate F20, F17 and F21 matter.
5. **Repair follows Part 1 section 5 rule 5:** the owning F21/F22 repair procedure and its existing progress measure take precedence. Use UPT only for qualifying extended work without an existing governing progress measure (one tracker of standard size 4, 6, 8 or 12). Never keep both for the same work. **Repairing a device is one condition step**; repairing a network may need several projects, each counted once. Recharging a source needs a **defined source and cost** (Technology section 5 rule 6).
6. **Isolation and redundancy** stop a failure **only where the record writes them** (Part 1 section 5 rule 1): a second pump on a separate source, a hand pump, a shut-off point, a stored reserve. A stored reserve satisfies only the use the existing rules permit and **is not an installed service**.
7. **Advanced utilities have no capacity table.** What a service can supply is stated in words or as a **game value** the game or GM states in advance; a figure a game states is a game profile value the owner approves (Part 1 section 5 rule 3).
8. **A network of a mixed technology** (a mundane aqueduct, a magical ward, a powered pump) is one record; each element refers to its own record and its own label (section 13).
9. **Small is small.** One standalone powered device with a cell needs a device record and a power source record, **not** a network (Part 1 section 5 rule 6).
10. **Autonomous management** of a network by a robot or an AI is not part of the network record. Where one exists it is an entity record under Technology Part 2, and it counts toward the command limit only where the existing rules say so.

## 16. Prototypes and accepted advanced items (SUP2b-D01, clarification 37)

Research moves through the three stages of Part 1 section 6. **This section says what happens when the thing built is an advanced item**: an item carrying one or more **advanced properties** (an enchantment, a device function, a power source) as defined in Equipment Design section 16. It joins the stages to the **E16 valuation method and the collective balance review**; it adds **no gate beyond the existing ones** and does not restate the stage 3 capability rule as a second test.

**Four things are never the same, and a prototype is only the second** (clarification 37 and Part 1 section 6 rule 4):

| Thing | Meaning | Established by |
|---|---|---|
| **Discovery** | A finding supported by evidence | Stage 1: F19D section 2, F15, one UPT tracker |
| **Prototype** | A working example, possibly one-off, possibly unsafe | Stage 2: F21 with actual components; each hour counted once |
| **Accepted item** | An item the game accepts as available for play | Stage 3 and the E16 review below |
| **Approved capability** | A new mechanical capability, modifier, exception or profile value | **The owner only**, one capability at a time |

**Procedure for an advanced prototype.**

1. **Record each property at its own source.** The prototype's enchantment is an enchantment record; its device function is a device record whose function is an E03 ability record; its power is a power source record; its communications or utility role is a channel or network element (sections 14 and 15). The research record names them and **holds none of their values**.
2. **Capability check.** If the prototype needs only **established approved mechanics**, go to step 3. If it needs a **genuinely new mechanical capability, modifier, exception or profile value**, it stays an **experimental prototype** that is **mechanically unavailable** until the owner approves that capability (Part 1 section 6 stage 3). Its construction, tests and claimed capability **may be documented** without being represented as an equipment entry. The fiction may use it as an object; **no rule, modifier or power behaviour** is used.
3. **Valuation.** Each advanced property is valued **separately by the E16-M1 method** (Equipment Design section 3): concept, one of the four harm profiles or a protection rating, the property as an E03 ability record, comparison with the nearest existing entry, resources, record (Equipment Design section 16 rule 1).
4. **Collective balance review.** The **whole prototype passes one collective balance review** under the E03 balance review (Equipment Design section 16 rule 2) **before it is an accepted item**: the cap of 3, the one reaction, action cost, resource ownership, opportunity cost and the 12 questions as they apply. **There is no tier, rarity score, power budget or total-power number** and no partial approval.
5. **Result.** **Passes:** the prototype is an **accepted item** and enters play through the existing item procedures. **Fails:** the item is **not available for play** until the owner approves an exception (Equipment Design section 15), and the prototype stays a documented prototype. A failed review returns the work to stage 2 (redesign, rebuilt as a modification, Equipment Design section 17) or stage 1, **with what was learned; the evidence and the hours already spent are kept** (Part 1 section 6 rule 2).
6. **A prototype that passes fictional testing and the balance review is not thereby safe, reliable, reproducible or commercially available.** These are separate statements of fact in the fiction:
   - **Safe or reliable:** the prototype met its **stated testing criteria**. A hazard in a prototype is a **cause the GM states** (for example, an unshielded cell overheating under sustained draw) and is resolved by the **existing** harm, condition and exposure rules. **No failure roll or failure table is created.**
   - **Reproducible:** another unit can be built. Reproduction is **F21 production** under a recipe record; it is not automatic and does not follow from the prototype's success.
   - **Commercially available:** a matter of Economics and Trade and Resource Depletion and Availability; an accepted item is not on sale merely because it exists.
7. **A genuinely new capability** is added **only by the owner, one capability at a time** (clarification 37, Part 1 section 6 rule 7). **An ordinary discovery or invention within established mechanics** (a better hinge, a recipe variant, a new route for a message, an item already in the catalogues, a new fact in the setting) is **ordinary play and needs no owner-level approval**. An ordinary invention that carries **no advanced property** (Equipment Design section 16) needs **no valuation and no review**; it is an ordinary item or recipe record.
8. **Modification** of an accepted advanced item follows Equipment Design section 17 (a crafting or UPT project that produces a changed record valued again). It never resets condition, repairs damage, replenishes charges or power, or removes a curse.
9. **A prototype of a communications or utility technology** (a new relay, a new pump) is valued the same way where it carries an advanced property, and otherwise is a device or item record with a technology label (section 13). Its **channel or network consequences use section 14 or 15**; they are **not** a second review.
10. **No research currency, pool, track, unlock or automatic breakthrough** exists (Part 1 section 6 rule 6). **A completed tracker delivers the declared finding, not certainty and not an object.** An hour is credited to research **or** to training under F10, never both.
11. **Dissemination** of a discovery follows actual access (F24) through channels (Part 1 section 3).
12. **No real-world hazardous recipes** or operational engineering. All research is fictional.

**Reading the research record.** The record carries the Part 1 section 6 fields plus: **Technology label** (optional); **Property records referenced**; **Capability check result**; **Review result**; and **Reproduction status**, each written once. See the [Research Record template](../Templates/RESEARCH-RECORD.md).

## 17. Enterprise and ledger references (clarification 36)

An **enterprise** that operates a channel, a utility network or a research programme (Enterprise and Trade, the [Enterprise Record template](../Templates/ENTERPRISE-RECORD.md), F22A to F22G, F18) **refers** to the channel, network, device, power source and research records; it **does not keep a second ledger** of them.

1. **Assets** are the device, power source, property and network records themselves. **Fuel, charges and stores** are the power source or inventory record (F17). **Staff** are the personnel records. **Costs, wages and obligations** are F18. **Revenue** uses the comparable recorded earnings the SUP-3 rule uses. **Each flow is counted once** and **no new economic number** is created.
2. **An outage that stops the enterprise** is the **one recorded outage** of the network or channel record; the enterprise record points to it and **charges no second loss**.
3. **A research programme's hours and spending** are the research record's tracker and the F18 and F21 records; the enterprise record refers to them.
4. **Sale of an accepted item** needs the item to be reproducible and available (section 16 rule 6); **an enterprise's possession of a prototype does not create stock.**

## 18. Records and sheets (Part 2)

Use the [Channel Record](../Templates/CHANNEL-RECORD.md) (technology label, device, power and service references), the [Network Record](../Templates/NETWORK-RECORD.md) (technology label and per-element references), the new [Research Record](../Templates/RESEARCH-RECORD.md), and the existing [Device](../Templates/DEVICE.md), [Advanced Item](../Templates/ADVANCED-ITEM.md) and [Enterprise Record](../Templates/ENTERPRISE-RECORD.md) templates. A character with none carries nothing; a small setting records only what matters.

## 19. Examples (non-normative; Part 2 approves nothing)

*[game value] marks something a game would supply.*

1. **A communications technology channel.** A frontier outpost keeps a wired telegraph to a district town (channel; **technology label: "wired telegraph"**; senders: the outpost key and the town office; delay: [game value] for a transmitted message on the F24 clock; reliability: patchy in winter). **Dependencies by reference:** the key and sounder are ordinary item records; the line is an F22 property record (a run of cable and poles); the office's lamp and relay draw on a battery bank, which is **one power source record** at the office. A storm brings down a section of the line (a hazard event, recorded once). The channel is unavailable **through that one dependency**; **no second penalty** is charged to the message or the operators. A garbled message that arrives is judged at its F15 evidence level; the delivery means being advanced does not make it true.
2. **A utility network with a power element.** A town's water network: reservoir (F22 sound), pump (a device record: condition Degraded; operator requirement: none established), generator (a **power source record, shared**, with its quantity at the generator), main (worn), clinic and bakery served. The generator's fuel runs out. The pump is Unavailable **through its power dependency; the pump is intact** (condition at the pump, quantity at the generator: two records, two facts). The clinic loses water and stops operating; the bakery's own well (**an alternative written in the record**) keeps it working. Refuelling is a separate F17 and F18 matter and **does not repair the pump**; repairing the pump would be one F21 condition step and **would not refuel the generator**. The outage is **one recorded outage** used by both dependents.
3. **A prototype failing the collective balance review.** A smith and a scholar research (stage 1, one UPT tracker of size 6, evidence "single source" until tested) a belt that projects a protective field and cushions falls. Stage 2: a prototype with an enchantment record (a fall-cushioning effect with charges), a device record (a field projector whose function is an E03 ability record) and a power source record (a replaceable cell). The capability check finds nothing new beyond established mechanics. Each property is valued separately by the E16-M1 method. The collective balance review finds that the belt's field **together with the armor the wearer already wears would exceed the cap of 3**. The prototype **is not an accepted item and is not available for play** until the owner approves an exception; the documented prototype, the tests and the hours remain; the smith redesigns the field's rating and the belt is **valued again** as a modification (Equipment Design section 17). Passing fictional testing did not make it available.
4. **A prototype that passes.** The redesigned belt's field keeps the total inside 3. The collective review passes; it becomes an **accepted item**. It is **not thereby reproducible or on sale**: building a second belt is an F21 project under a recipe record, and any seller needs the economics procedures.
5. **An ordinary invention.** A clerk works out a better way to route messages through two existing relays (stage 1 only; no device built). The finding is a **new fact within established mechanics**; it needs **no owner approval**, no valuation and no review.
6. **A new capability.** A recovered diagram suggests a communications device that sends messages without delay across any distance. No approved rule supports it. The prototype is documented as **experimental**; the story may treat it as an object; its **new capability is mechanically unavailable** until the owner approves it, **one capability at a time**. No research currency, extra tracker or automatic breakthrough exists, and the channel record keeps the ordinary stated delay.
7. **An enterprise referring to ledgers.** A water company's enterprise record names the pump station, the generator's power source record and the reservoir; the fuel is spent **once**, at the generator; an outage is the network's **one** recorded outage; wages are F18. No second ledger exists.
8. **A magical channel.** A temple's ward-stone chain carries messages between three shrines (channel; **technology label: "ward-stone chain"**). Each stone's charges are at its enchantment record. One stone's host is damaged: the record states whether the effect is suspended, destroyed or recoverable (Rituals and Enchantment), and the channel is unavailable through that dependency, once.

## 20. Scenario tests that must remain true (Part 2)

1. No technology level number, research currency, capacity table, device table or reliability roll exists; a technology label is descriptive and grants nothing.
2. A channel record refers to its device, power source and service records and **holds none of their values**; a copy is an error.
3. Delivery on a working technological channel needs no roll; delay is a game value on the F24 clock.
4. A failed instrument, an empty power source or an unavailable communications service makes a channel unavailable through **one** dependency, with no second penalty; depleted is not broken; damaged is not empty.
5. A shared source is **one reserve recorded once**; two channels using one relay share one relay record and one outage.
6. Information reliability is distinct from channel reliability; an advanced means does not make a message true.
7. A network element's charge is at its power source record, its condition at its device or property record, and the network record holds dependencies and the one current outage only.
8. Failure follows written dependencies only; redundancy, an alternative supply and an isolation point stop it where written; restoring condition does not create fuel, charge, water, labor or access.
9. Transfer, disconnection and reconnection never duplicate or replenish a source.
10. An advanced prototype is valued by property and passes **one** collective balance review before it is an accepted item; failing it makes it unavailable for play until the owner approves an exception.
11. The stage 3 capability rule and the balance review are the **existing** tests applied once each; no second gate is created.
12. Research success never makes a prototype safe, reliable, reproducible or available; reproduction is F21 and sale is the economic rules.
13. An ordinary invention within established mechanics needs no owner approval; a new capability is added only by the owner, one at a time.
14. An enterprise refers to existing ledgers; each flow is counted once.
15. A game that does not select the module has no Part 2 burden; Part 1, Technology and Equipment Design work as before.

## 21. Interfaces (Part 2)

| Rule | Interface |
|---|---|
| Technology (E14-M1, E14-M2) | Technology label versus level (section 3); device record (section 4); power source record (section 5); device-assisted checks (section 14); robots and AI as entity records |
| Equipment Design (E16-M1, E16-M2) | Valuation method (section 3); collective balance review (section 16); modification (section 17); the "not available for play" rule (section 15) |
| Rituals and Enchantment | Enchantment record, charges, host damage, persistence |
| Information and World Activity Part 1 | Channel record (section 3), network record (section 5), research stages (section 6) |
| Crafting (F21); Universal Progress Tracking | Prototype production, reproduction, modification, repair |
| Inventory Rules (F17) | Equipment record, condition states, resource tracking |
| Investigation (F15) | Evidence levels, false records |
| World Simulation (F24) | The clock, who learns what and when, lasting conditions |
| Property and Facilities (F22, F22F) | Condition and utility states |
| Enterprise and Trade (SUP-3) | The enterprise record refers to these records |
| Economics and Trade; Resource Depletion and Availability | Price and availability of accepted items |
| Campaign Profiles | Availability, economy and supply selections (CF-044) |

## 22. Judgment-call register (Part 2)

| # | Judgment | Where |
|---|---|---|
| J4 | A technology label is descriptive and may repeat the profile's Technology section 3 label; it is never a number | Section 13 |
| J5 | A channel or network record refers to the owning device, power and property records and holds no value of its own | Sections 14 and 15 |
| J6 | An invention carrying no advanced property needs no valuation and no review | Section 16 rule 7 |
| J7 | The capability check precedes the collective balance review, each an existing test applied once | Section 16 |
| J8 | Safety of a prototype is a cause the GM states under existing harm rules; no failure table | Section 16 rule 6 |

## 23. Acceptance and open items (Part 2)

Desk check (not verification or playtest): (a) SUP2b-D01 and clarifications 36 and 37 have complete rules, templates, examples and tests (sections 13 to 20; the Research Record, Channel Record and Network Record templates); (b) a game that does not select the module has no burden (section 2 and section 20 test 15); (c) one profile and several, mundane, fantasy and technological (examples 1, 2 and 8); (d) one authoritative record per resource and dependency (section 12 rule 1); (e) references resolve (evidence file); (f) desk checks recorded apart from independent verification and playtesting; (g) paper only.

| # | Open item | Owner |
|---|---|---|
| 1 | Every technology label, device, power source, channel, network and amount is written by a game and approved there | Games; owner |
| 2 | Independent verification, owner acceptance, human playtesting, calibration and paper-play usability of Part 2 | Atlas; owner; closing calibration (FEX-40) |
