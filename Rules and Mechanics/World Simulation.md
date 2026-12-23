# World Simulation

Source approval and playtest status retained. Hidden campaign records remain GM-controlled; no actual confidential setting dossiers included.

Source: [Rules/World-Systems/F24-Persistent-World-Simulation.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Rules/World-Systems/F24-Persistent-World-Simulation.md) · blob `156fba08aebee9a31ab755ccdbd997e30a6cb48b`.

# F24 Persistent World Simulation

This file is the tabletop authority for this subject (historical source: DESIGN-NOTES F24, not compared line by line); delegated working foundation, not final publication. Existing shared mechanics remain authoritative.

## Authoritative state
F02 owns era/calendar principles; F11 owns clock; F17/F20 stock; F22 settlements; F23 factions. World record references those entities, not copies. Track actual state separately from character knowledge, regional indicators, dependencies, trends, scheduled events and immutable history. No automatic profile transition or universal collapse threshold introduced.
## Update cycle
GM authorizes elapsed interval; stop at next meaningful due event; evaluate prerequisites against current state; resolve uncertainty with existing dice; apply each approved effect completely; record event ID, time, before/after, source and visibility; expose observable consequences; continue remaining interval. Same-time events adjudicated together; conflicting effects require GM resolution. Triggered events use unique IDs and causal links; repeated unchanged trigger cannot duplicate outcome. Failed prerequisites mark blocked or reschedule explicitly; no silent completion. Prevent infinite same-instant cycles by requiring GM review of recurring trigger chain.
**Limits (Proposed 2026-12-13, retained under D-P2-07; playtest required).** Indicator changes are clamped to 0–6; a change past a limit is recorded with no further effect. An event ID resolves at most once in the same instant. A trigger chain that would fire it again stops there and is marked blocked until the GM decides to resolve it at a later time, reschedule it or cancel it, and records which.

## Modes and continuity
Standard relevant event list; Advanced regional clocks/indicators; Simulation linked resource flows only where relevant. GM-directed, scheduled and triggered events coexist. No real-world wall-clock advancement or simulation of irrelevant regions. Example transport restoration enables market reopening only when access and stock prerequisites hold. Snapshot and history preserve continuity; corrections audited. Maintain an event list and history. Era thresholds now approved in the restated §8.1 rule; three independent collapse scenario concepts and the modular overlay framework are approved directions; detailed scenario content remains production work, and no universal collapse cause is mandatory; F36 tests causal consistency and workload.

## Approved calibration (2026-11-25)
The user-approved numbers stated in this file govern (historical source: DESIGN-NOTES, Outstanding work 8.1 (era thresholds) and 8.2 (Dead Zone timeframe)). Full source parity is not verified; a value stated neither here nor in another tabletop file is unresolved.

## Adjudicating world events

Resolve due events in order, check their prerequisites, adjudicate simultaneous events together and give each event one identifier, cause and visibility. F11 owns the campaign clock; F17, F20, F22 and F23 own their records, and events change those records rather than copies. A blocked event needs an explicit decision to reschedule or abandon it. Hidden events give players no GM-only knowledge.

## Regional record (F02.07)

Use one row per indicator per region. Mark the four essentials separately when checking the seven-day threshold.

| Essential | Other indicators |
|---|---|
| Electricity | Food distribution, healthcare |
| Communications | Transportation, public order |
| Water | Economy, industrial production |
| Government | Population stability, emergency services |

> **Optional profile transitions (CF-032).** Provisions in this file about moving between the source game's three settings (eras) describe the source game's configuration of campaign-profile transitions. Transitions are optional; a game may operate with a single profile. See [Campaign Profiles](Campaign%20Profiles.md#optional-profile-transitions-cf-032).

> **Supply availability (CF-048).** A recorded change in a regional indicator may be cited as the cause of a transition of a persistent availability profile; see [Resource Depletion and Availability](Resource%20Depletion%20and%20Availability.md#25-stock-events-and-transitions). The two records need not move together.

Each indicator stands alone. **Provisional scale** (accepted 2026-12-13, D6; historical source §8.1) — 0 nonfunctional, 1 near failure, 2 critical, 3 severely degraded, 4 disrupted, 5 strained, 6 operational. Record trend, last update, cause, local exceptions, dependencies, recovery projects and who can see the information. A clinic with independent power can remain operational during a regional outage. Preserve local differences and adjudicate each consequence separately. Use the shared F24 timeline for consecutive days and retain the evidence for each threshold. The scale does not change the approved tests below.

**Approved §8.1 regional eligibility thresholds (stated for the Blackbox reference profiles):** Signal Lost: four of twelve indicators at 3 or lower for fourteen consecutive days, **or** two of the four essentials (electricity, communications, water, government) at 2 or lower for seven consecutive days. Dead Zone: eight indicators at 2 or lower for 365 consecutive days **and** no outside restoration expected. Use the named essential indicators.

Meeting a threshold establishes eligibility only. The GM decides the transition, regions may differ, and recovery does not reverse an established profile. Optional anomaly events use this same scheduler; they add no second clock and reveal no GM-only truth.


---

**GM ONLY — BEGIN**

## Event tables (F24, optional)
Roll a D20 or choose. Each entry lists an indicator effect (F02.07, 0–6). The GM applies it only if it fits the region's state (the restated §8.1 rule) and records the event (F24). Effects are one step unless stated.

**Blackbox reference profile: Blackbox Protocol era**
1 Local power outage (grid −1 for a day) · 2 Heavy storm warning · 3 Road closure for repairs · 4 Hospital capacity alert (healthcare −1) · 5 Phone or network outage (communications −1) · 6 Water main break (water −1) · 7 Contract dispute at a utility · 8 Election or council fight · 9 Factory layoff (economy −1) · 10 Rumor of a data breach · 11 Fire at a warehouse · 12 Volunteer drive · 13 Fuel price spike · 14 Freight delay (food distribution −1) · 15 Missing person report · 16 Public safety campaign · 17 Heat wave or cold snap · 18 Opportunity: a new training grant · 19 Local festival boosts trade · 20 Quiet week.

**Blackbox reference profile: Signal Lost**
1 Rolling blackout (grid −1) · 2 Fuel convoy delayed (transport −1) · 3 Water pressure drops (water −1) · 4 Clinic runs out of a key supply (healthcare −1) · 5 Radio net restored (communications +1) · 6 Evacuee arrival (population stability −1 locally) · 7 Looting rumor (public order −1) · 8 Shared shelter formed (population stability +1) · 9 Market opens on barter · 10 Rumor of outside aid · 11 Official orders conflict · 12 Generator breaks down · 13 Food hoarding dispute · 14 Volunteer team formed (emergency services +1) · 15 Bridge or road washed out · 16 Insurance or bank limit announced (economy −1) · 17 Neighbor town asks for help · 18 Opportunity: a depot with spare parts · 19 Quiet, tense night · 20 Short-lived return of power.

**Blackbox reference profile: Dead Zone**
1 Harvest comes in light (food −1) · 2 Harvest comes in strong (food +1) · 3 Water source fouled (water −1) · 4 Source repaired (water +1) · 5 Salvage find: a warehouse · 6 Trader caravan arrives (economy +1) · 7 Disease cluster (healthcare strain) · 8 Raider sighting on the road (public order −1) · 9 Settlement dispute over labor hours · 10 Tool or part failure in a key workshop · 11 New arrivals ask to join (population stability ±) · 12 Council election or leadership change · 13 Winter stores run short · 14 School or clinic opens (relevant service +1) · 15 Radio contact with another settlement (communications +1) · 16 Fire in the settlement · 17 Animal sickness · 18 Opportunity: a skilled stranger offers training · 19 Quiet season · 20 Old-world cache discovered (GM decides content).


Approved direction, 2026-11-25. Optional tables remain provisional.

**GM ONLY — END**
