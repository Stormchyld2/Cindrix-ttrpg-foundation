# Regional Transition Configuration (Blackbox reference)

The source game's complete configuration for moving a region or campaign from one of its profiles to the next: indicators, dependencies, thresholds, chronology and forward-only order. It was relocated from the active rules by owner decision U19-08 (CF-061, 2026-12-24). **Nothing in it was changed.** It has no active authority in the Foundation. The source game, or a derived game that wants it, adopts it deliberately. The active rule is that a campaign writes its own conditions ([World Simulation](../../../Rules%20and%20Mechanics/World%20Simulation.md#optional-campaign-transitions-u19-08)).

## 1. The configuration

**Order of profiles.** Blackbox Protocol (Core), then Signal Lost, then Dead Zone. Forward-only and optional. A campaign may start in any profile. Reconstruction and recovery do not reverse an established profile. Collapse is not inevitable.

**Default dated chronology** (historical §8.2, H04). Core 2026–2030; Signal Lost 2031–2045; Dead Zone begins in 2046. The GM may expressly choose other dates. Dates are not automatic triggers.

**Indicators** (F02.05, F02.07). Twelve, one record for each region, four of them essential:

| Essential | Other indicators |
|---|---|
| Electricity | Food distribution, healthcare |
| Communications | Transportation, public order |
| Water | Economy, industrial production |
| Government | Population stability, emergency services |

**Scale** (provisional, D6): 0 nonfunctional, 1 near failure, 2 critical, 3 severely degraded, 4 disrupted, 5 strained, 6 operational.

**Dependencies.** Each indicator stands alone, and its record names its dependencies, local exceptions and recovery projects. Cascading deterioration and recovery was approved as a direction (2026-11-24). No formula by which one indicator moves another was ever approved, and none is supplied here.

**Regional eligibility thresholds** (historical §8.1, approved 2026-11-25):

| To | Eligible when |
|---|---|
| Signal Lost | Four of twelve indicators at 3 or lower for fourteen consecutive days, **or** two of the four essentials (electricity, communications, water, government) at 2 or lower for seven consecutive days |
| Dead Zone | Eight indicators at 2 or lower for 365 consecutive days **and** no outside restoration expected |

**Effect.** Meeting a threshold establishes eligibility only. The GM decides the transition, regions may differ, and recovery does not reverse an established profile.

## 2. Approval provenance

| Item | Authority and status |
|---|---|
| Thresholds | Approved 2026-11-25 (historical DESIGN-NOTES §8.1); one of the user-approved numbers of World Simulation |
| Dated chronology | Historical DESIGN-NOTES §8.2, H04; approved default dates, alternatives allowed under F02.05 |
| Transition requirements | F02.05 Option D and its 25 principles, approved; reconciled 2026-11-27 |
| Twelve indicators | Confirmed (F02.05, F02.07) |
| 0–6 scale | Provisional, accepted for playtest 2026-12-13 (D6); not calibrated |
| Cascading change | Direction only (F02.07 to F02.10, foundation authorization 2026-11-24) |
| Optional and replaceable in the Foundation | CF-032 (2026-12-22) |
| Relocation | U19-08, CF-061 (2026-12-24) |
| Same indicators for the whole duration | Owner-approved interpretation, 2026-12-24 (CF-065); not part of the original approvals |

Earlier records: [F28 Reconciliation Record](../Source%20Recovery/Archive/Migration%20History/F28%20Reconciliation%20Record.md) (the F24 thresholds row and point 9) and [Migration Register](../Source%20Recovery/Archive/Migration%20History/Migration%20Register.md) (D6; the boundary checks for days 13 and 14, 6 and 7, 364 and 365). The original three-profile wording of the forward-only order is in [Game Foundations wording edits](Game%20Foundations%20Setting%20Content/Game%20Foundations%20-%20Wording%20Edits.md).

## 3. Adopting it unchanged

Under the active procedure, the campaign states: "We use the twelve indicators with their four essentials; our conditions are the table above; our transitions cannot be reversed." Consecutive days are counted for each indicator: note the date it fell to the limit and strike the date if it recovers above it. Everything else (GM decision, regional differences, continuity of characters and assets) is already the active rule.

### Owner-approved interpretation: consecutive durations

*Owner-approved interpretation of 2026-12-24 (CF-065), separate from the original approvals above and from the source passages below, which are unchanged. It applies to this Blackbox configuration only and is not a Foundation rule.*

The original wording does not say whether the same indicators must stay at or below the limit for the whole period. The owner has decided that **they must**. The same qualifying indicators remain at or below the limit throughout the entire required consecutive duration. This applies to all three tests:

| Test | What must be true |
|---|---|
| Signal Lost, first test | The same four indicators, each at 3 or lower for the full fourteen consecutive days |
| Signal Lost, second test | The same two essential indicators, each at 2 or lower for the full seven consecutive days |
| Dead Zone | The same eight indicators, each at 2 or lower for the full 365 consecutive days, and no outside restoration expected |

- An indicator that recovers above the limit resets its own duration. The others keep theirs.
- A replacement must complete a full duration of its own.
- Indicators that take turns cannot add up to the duration between them. The test is met only on a day when the required number have each completed it.

No limit, number of indicators, duration, dependency or other condition is changed. Meeting a test still makes a region eligible only; the GM decides.

## 4. Original passages (verbatim)

Verbatim text at Cindrix revision `f2f46405c6a9b8e10ead8d42041ad9940d2a62c1`. SHA-256 is of the text between the fences (UTF-8, lines joined by LF, without the trailing newline). Links inside the passages are kept as they were written for their original location.

### Source 1: Rules and Mechanics/World Simulation.md, lines 27 to 46 (regional record, indicators, essentials, scale, thresholds, eligibility and one-way rule)

SHA-256: `e15036013bf9a45302cb0379fe07a69d728b569aa73e625954477b79df8f779c`

~~~~~~
## Regional record (F02.07)

Use one row per indicator per region. Mark the four essentials separately when checking the seven-day threshold.

| Essential | Other indicators |
|---|---|
| Electricity | Food distribution, healthcare |
| Communications | Transportation, public order |
| Water | Economy, industrial production |
| Government | Population stability, emergency services |

> **Optional profile transitions (CF-032).** Provisions in this file about moving between the source game's three settings (eras) describe the source game's configuration of campaign-profile transitions. Transitions are optional; a game may operate with a single profile. See [Campaign Profiles](Campaign%20Profiles.md#optional-profile-transitions-cf-032).

> **Supply availability (CF-048).** A recorded change in a regional indicator may be cited as the cause of a transition of a persistent availability profile; see [Resource Depletion and Availability](Resource%20Depletion%20and%20Availability.md#26-stock-events-and-transitions). The two records need not move together.

Each indicator stands alone. **Provisional scale** (accepted 2026-12-13, D6; historical source §8.1) — 0 nonfunctional, 1 near failure, 2 critical, 3 severely degraded, 4 disrupted, 5 strained, 6 operational. Record trend, last update, cause, local exceptions, dependencies, recovery projects and who can see the information. A clinic with independent power can remain operational during a regional outage. Preserve local differences and adjudicate each consequence separately. Use the shared F24 timeline for consecutive days and retain the evidence for each threshold. The scale does not change the approved tests below.

**Approved §8.1 regional eligibility thresholds (stated for the Blackbox reference profiles):** Signal Lost: four of twelve indicators at 3 or lower for fourteen consecutive days, **or** two of the four essentials (electricity, communications, water, government) at 2 or lower for seven consecutive days. Dead Zone: eight indicators at 2 or lower for 365 consecutive days **and** no outside restoration expected. Use the named essential indicators.

Meeting a threshold establishes eligibility only. The GM decides the transition, regions may differ, and recovery does not reverse an established profile. Optional anomaly events use this same scheduler; they add no second clock and reveal no GM-only truth.
~~~~~~

### Source 2: Rules and Mechanics/World Simulation.md, line 21 (approval pointer to historical §8.1 and §8.2)

SHA-256: `0f4d29d9de82f5171cc517b3cf71c261e68211da062c59d86bc920c5b4e35609`

~~~~~~
The user-approved numbers stated in this file govern (historical source: DESIGN-NOTES, Outstanding work 8.1 (era thresholds) and 8.2 (Dead Zone timeframe)). Full source parity is not verified; a value stated neither here nor in another tabletop file is unresolved.
~~~~~~

### Source 3: Rules and Mechanics/World Simulation.md, line 18 (modes and approved directions)

SHA-256: `d7cef5f19f900f1207ed247237eb47ab6e4a2b268e089d7d89aeb1a102ae5b41`

~~~~~~
Standard relevant event list; Advanced regional clocks/indicators; Simulation linked resource flows only where relevant. GM-directed, scheduled and triggered events coexist. No real-world wall-clock advancement or simulation of irrelevant regions. Example transport restoration enables market reopening only when access and stock prerequisites hold. Snapshot and history preserve continuity; corrections audited. Maintain an event list and history. Era thresholds now approved in the restated §8.1 rule; three independent collapse scenario concepts and the modular overlay framework are approved directions; detailed scenario content remains production work, and no universal collapse cause is mandatory; F36 tests causal consistency and workload.
~~~~~~

### Source 4: Rules and Mechanics/Optional Rules.md, line 434 (thresholds, chronology and one-way rule restated)

SHA-256: `5e5bb1a77900127e3cc0e14a7c6f5748d15fa9cd99dac17f7d55e3ba3c25ac3c`

~~~~~~
- [World Simulation](World%20Simulation.md) (historical §8.1) approved eligibility: Signal Lost four of twelve indicators <=3 for 14 consecutive days OR two of electricity/communications/water/government <=2 for seven consecutive days. Dead Zone eight indicators <=2 for 365 days AND no outside restoration expected. Use canonical indicator IDs, not list positions. Eligibility not automatic transition; regional differences possible, GM adjudicates, recovery never reverses era. [Game Foundations](Game%20Foundations.md) (historical §8.2) H04 chronology Core 2026–2030, Signal Lost 2031–2045, Dead Zone begins 2046; alternate dates under F02.05 remain possible. No compulsory collapse or single cause; three independent scenario concepts and overlay direction approved, detailed scenario content remains production work.
~~~~~~

### Source 5: Rules and Mechanics/Optional Rules.md, line 540 (continuity restated)

SHA-256: `a83d448b81ff86a7a9b34210f18403cecdeac858e780d8ebcad77655952467df`

~~~~~~
7. **World continuity:** faction, settlement, regional and profile state use authoritative records. Eligibility does not force a transition; recovery does not reverse an established profile.
~~~~~~

### Source 6: Game Master/Game Master Rules.md, lines 104 to 123 (regional card: scale and the twelve indicators)

SHA-256: `1b42f356595075d63d910dd3a1e6d84336b3ed2dec0bcfa0151962232e19bc6f`

~~~~~~
Copy one card per region. It pre-fills nothing; the GM enters each value and its source. Use it only where F24 world simulation and the campaign configuration apply; regional simulation is not mandatory in campaigns that do not use it. It adds no mechanic, threshold, clock or calculation (F24). Provisional scale: 0 nonfunctional, 1 near failure, 2 critical, 3 severely degraded, 4 disrupted, 5 strained, 6 operational.

**Value entries (recordkeeping only).** Write a number from 0 to 6 once established. Write *Unknown* if not yet established. Write *N/A* if the indicator is not applicable under the selected rules configuration. A written 0 means an established value of zero, never unknown or not applicable. These distinctions change no value or calculation.

Region: ______ Profile and campaign date: ______ Visible to: players / GM only

| Indicator | Essential | Value (0–6, Unknown, N/A) | Source | Trend | Last update | Cause | Local exceptions | Dependencies | Recovery projects | Who can see it |
|---|---|---|---|---|---|---|---|---|---|---|
| Electricity | Yes | | | | | | | | | |
| Communications | Yes | | | | | | | | | |
| Water | Yes | | | | | | | | | |
| Government | Yes | | | | | | | | | |
| Food distribution | | | | | | | | | | |
| Healthcare | | | | | | | | | | |
| Transportation | | | | | | | | | | |
| Public order | | | | | | | | | | |
| Economy | | | | | | | | | | |
| Industrial production | | | | | | | | | | |
| Population stability | | | | | | | | | | |
| Emergency services | | | | | | | | | | |
~~~~~~

### Source 7: Game Master/Game Master Rules.md, line 188 (transition check)

SHA-256: `11c53f5ff4031846d676a9ca49280cdacc1c44af788bdc2eb77fcc24c07aa907`

~~~~~~
Use the existing campaign agreement, event ledger and adaptation tracker. Record old/new profile and date, local infrastructure and access, accepted tender and accessible balances, carried stock and obligations, training progress and contextual deficits, and next review. No new starting funds, equipment, CDR or creation budget; no automatic reset of HP, stress or time. Apply only the largest relevant adaptation deficit; each distinct accepted milestone removes up to 5. Regional eligibility (Design Notes §8.1): Signal Lost when four of twelve indicators are ≤3 for 14 days, or two of electricity, communications, water and government are ≤2 for seven days. Dead Zone when eight indicators are ≤2 for 365 days and no outside restoration is expected. GM adjudicates, not automatic transition. Recovery does not reverse an established era. Mode changes preserve history and earned progress.
~~~~~~

### Source 8: Game Master/Campaign Management.md, line 449 (forward-only progression)

SHA-256: `7e80eaad228bc2e921f9ddd2b44a35f4a184b9d2928d18fd7ab7e27e1f743388`

~~~~~~
The GM can run the same historical world and rules with different independently chosen causes of instability or collapse, years apart, producing distinct campaign histories. No universal collapse cause, mandatory storyline, inevitable threshold or compulsory transition. Actual era progression, if selected, remains forward-only. Core and Signal Lost describe warning signs and potential pressures; Dead Zone supplies a possible starting condition without a definitive origin story.
~~~~~~

### Source 9: Game Master/Campaign Management.md, line 474 (dated chronology and approval references)

SHA-256: `9dd3251b6fd0b07b02528670c30e13b59dddc4f7082ceda810e4fcc9cf11c511`

~~~~~~
Use existing publication scopes, particularly Signal Lost, Dead Zone, Transition Handbook and GM Handbook, without introducing a new mandatory purchase. HW-16 reviews earlier narratives as optional example histories rather than universal outcomes. HW-17 checks information firewalls and HW-18 checks dependencies and continuity. Consult existing rules before proposing procedures or numeric thresholds; avoid duplicate simulation engines. The GM decides whether and when a campaign changes eras. Canonical dated chronology is Core 2026–2030, Signal Lost 2031–2045, Dead Zone begins in 2046 ([Game Foundations](../Rules%20and%20Mechanics/Game%20Foundations.md) (historical §8.2), H04); alternate campaign dates require explicit GM selection. Dates are not automatic triggers. [World Simulation](../Rules%20and%20Mechanics/World%20Simulation.md) (historical §8.1) owns the approved regional eligibility thresholds and the twelve indicators on a provisional 0–6 scale. The GM controls transitions; a threshold is not an automatic trigger and recovery does not reverse an era. Existing three scenario concepts in 8.3 remain distinct from the four proposed showcase adventures below.
~~~~~~

### Source 10: Rules and Mechanics/Campaign Profiles.md, line 45 (transition procedure)

SHA-256: `58010aefa74d9b45bc2d8251e636bf1a5774b23b233532d71b15bdfe16f1b24a`

~~~~~~
Moving a campaign from one profile to another is **optional**. A game may operate with a single profile and then ignores every transition provision. Where a campaign defines more than one profile, the transition provisions in [Game Foundations](Game%20Foundations.md) and [World Simulation](World%20Simulation.md) (forward-only order in the source game, regional eligibility thresholds, Game Master control of every transition) apply as written; they are the source game's configuration of the transition procedure and may be replaced by a derived game's own provisions. A transition is never required by any rule.
~~~~~~

### Source 11: Rules and Mechanics/Game Foundations.md, line 289 (F02 status)

SHA-256: `03c054190b38abd88a56b455be7b9281fd80bf7a6da7a90f6e509e491c8d91da`

~~~~~~
**Status (reconciled 2026-11-27):** Approved setting principles. Some historical rules questions below were subsequently resolved in F07–F14 and Design Notes; for profile transitions, the 0–6 regional indicator scale is provisional, the regional eligibility thresholds are approved and the GM controls every transition. Consult the current rules rather than treating every original “pending” note as active.
~~~~~~

### Source 12: Rules and Mechanics/Game Foundations.md, line 294 (forward-only timeline)

SHA-256: `e6efc68e61c9f8b968fc83e13a41e1e12f6702340433049b24e1689a97cce97b`

~~~~~~
- Approved: where a campaign defines more than one profile, its settings may form a forward-only campaign timeline (the source game's order is archived in the Blackbox reference configuration); new campaigns may start in any profile; any decline or collapse remains optional for contemporary campaigns. Reconstruction does not reverse the timeline.
~~~~~~

### Source 13: Rules and Mechanics/Game Foundations.md, lines 321 to 323 (F02.05 transition requirements: 25 principles and twelve indicators)

SHA-256: `adfa3ea5b4e606945570a18cf0ca06354e87dc410a9e42b94e5319706958e329`

~~~~~~
- Approved Option D: conditional progression with GM authorization. World conditions inform eligibility; no automatic transitions.
- All 25 principles approved: GM authorization; world-state eligibility; no mandatory dates; independent infrastructure deterioration; duration distinguishes temporary and sustained collapse; regional variation; localized disasters do not automatically transition campaigns; preserve character records and knowledge; new competencies require learning; no replacement starting gear; wealth/resources may lose value; authority may diminish; relationships and affiliations evolve; introduce mechanics as relevant; native setting creation; dedicated transitional adaptation; reconstruction never reverses timeline; manual tracking; record transitions; GM may postpone; preparation through gameplay; individual/group/community transitions; Transition Handbook worked examples for both transitions.
- The twelve indicators are confirmed. [World Simulation](World%20Simulation.md) owns the provisional 0–6 regional indicator scale (playtest required) and the approved regional transition eligibility thresholds (2026-11-25; historical §8.1). The GM controls profile transitions: reaching a threshold does not transition a region, and recovery does not reverse an established profile. Detailed procedures and worksheets must follow the current owning rules.
~~~~~~

### Source 14: Rules and Mechanics/Game Foundations.md, line 327 (F02.06 to F02.10)

SHA-256: `85e88c53e7ddfba0ba9ad40184433d2202ce8e3180027990e2ebf69b9a8b27bd`

~~~~~~
Persistent native/transitional character paths, transferable learning, competency deficits, retained history, independent regional world state, persistent calendar, flexible time scales, reconstruction and independent or forward-only transitional campaigns.
~~~~~~

### Source 15: Rules and Mechanics/Game Foundations.md, line 332 (continuity note)

SHA-256: `26c9201c9c1adec3478a80f3665fabb54ab35a369e8c441ff5738446e694de27`

~~~~~~
- **Continuity:** A forward-only optional progression between a campaign's profiles remains available where the campaign defines more than one (CF-032). Starting directly in any profile is supported. The 0–6 regional indicator scale is provisional and the regional transition eligibility thresholds are approved, both in [World Simulation](World%20Simulation.md) (historical §8.1). The GM controls profile transitions; reaching a threshold causes no automatic transition and recovery no automatic reversal.
~~~~~~

### Source 16: Rules and Mechanics/Game Foundations.md, line 414 (foundation authorization, F02.07 to F02.10)

SHA-256: `5d8e5c11e28cc085cd73aa65b64322e4ee014eb29b65b5eab091893226355940`

~~~~~~
- F02.07–10: independent regional world-state indicators, cascading deterioration and recovery; persistent calendar and flexible time scales; sustainable reconstruction; independent and forward-only transitional campaigns.
~~~~~~

### Source 17: Rules and Mechanics/Game Foundations.md, line 453 (identity and profiles row)

SHA-256: `2a409c611750f18258a824b05904fae2fbc9ff1165b1f297f1adce1b374575b0`

~~~~~~
| Identity and profiles | [F01](#f01--game-identity-and-design-philosophy), [F02](#f02--setting-structure-and-timeline-continuity): approved philosophy, optional forward-only continuity between a campaign's profiles; provisional 0–6 indicator scale, approved regional eligibility thresholds, GM-controlled transitions with no automatic transition or reversal |
~~~~~~

### Source 18: Rules and Mechanics/Game Foundations.md, line 503 (glossary)

SHA-256: `12902267abefc8f84c589dcfe9d7dd951c266186d157e6b772639cfa6d3fcb16`

~~~~~~
| Indicator | One of twelve 0–6 world-state ratings. | F02.07, 8.1 |
~~~~~~
