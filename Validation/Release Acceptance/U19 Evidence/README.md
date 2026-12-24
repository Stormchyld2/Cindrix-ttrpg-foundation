# U19 Evidence: Persistent World Simulation and Events

> **U19 was formally accepted by the owner on 2026-12-24 (CF-067), after Atlas's independent verification at `f7b0cba`.** See [Atlas's Independent Verification and Formal Owner Acceptance](Atlas%20Verification%20and%20Owner%20Acceptance.md). Statements below that acceptance or Atlas's confirmation is pending describe the position before that.

> **Baseline record, kept as written.** The owner has since approved all twelve decisions (CF-061, 2026-12-24) and they are implemented; see [Implementation and Verification](Implementation%20and%20Verification.md). Later additions of the same day are in the [Calendar and Time Advancement Supplement](Calendar%20and%20Time%20Advancement%20Supplement.md). Atlas's targeted review and the corrections that followed are in [Atlas Review and Targeted Corrections](Atlas%20Review%20and%20Targeted%20Corrections.md). Statements below that nothing is implemented describe the position before that.

Baseline findings for U19 under the owner's authorization of 2026-12-24 (14:29Z, CF-060). All checking here is **desk verification by the implementing agent (self-verification)**. It is not independent verification, human playtesting or numerical calibration. No rule file was changed. The open decisions are in the [Owner Decision Package](Owner%20Decision%20Package.md); none is implemented. U19 is not complete.

## 1. Checkpoint

The owner named `52a5185` (CF-059) as the baseline. Main had moved five commits further, to `1c99e22c`: `a9ab779`, `1700a67`, `b3945a0`, `a04ee26` and `1c99e22`, all authored by the owner on 2026-12-24. They add the approved research decisions reference, the [Foundation Integration Guide](../../../Development/Foundation%20Integration%20Guide.md), an expanded [Mechanical Index](../../../Development/MECHANICAL-INDEX.md) and README links. No file in Rules and Mechanics or Game Master changed, so the mechanics at `52a5185` and `1c99e22` are the same. Work began from `1c99e22`. Line numbers below refer to it.

Governance read: AGENTS.md, Decision Management, Canon Management, Development Governance, Audit and Validation Protocols, the Roadmap, the Development, Decision and Canon Registers, the Phase 1 Owner Approval Register, the Integration Guide and the approved research decisions.

## 2. What already exists

"Approved" means an owner approval is on record in Cindrix. "Delegated" means inherited working text with no Cindrix package approval. The ratification of the Blackbox extraction baseline (CF-023) fixes where the text came from; it does not approve each rule in it.

| Area | Owning text | What it supplies | Status |
|---|---|---|---|
| Campaign clock, calendars, scales | [Time and Actions](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md) U07 and F11 §§1 to 3 (lines 247 to 253) | One clock; campaign calendars; stop at deadlines and at events that can alter a decision; apply due events once; no advance for real time | **Approved** (U07-01, 02, 11, 12, 14); F11 §3 calls event order and interruption "delegated procedural defaults" |
| Concurrent activity, downtime, interruption | F11 §§5 and 6 (line 285); [Campaign Management](../../../Game%20Master/Campaign%20Management.md) GM-18, Concurrent activities and Group play | Time advances by the union of intervals; no overlapping exclusive work; interruption affects only those concerned and keeps earned progress | **Approved** (U07-11, 12; GM-18 guidance 2026-12-01) |
| World state and update cycle | [World Simulation](../../../Rules%20and%20Mechanics/World%20Simulation.md) F24 (lines 12, 14, 25) | References to owning records, never copies; seven-step cycle; prerequisites; blocked events; single application; hidden and observable state | Direction approved (FP-12; foundation authorization 2026-11-24, "not untested mechanics"); procedure **delegated** |
| Same-instant limit and clamp | F24 "Limits" (line 15) | An event resolves once per instant; a repeating chain stops for the GM; indicators stay within 0 to 6 | **Proposed** (D-P2-07) |
| Regional indicators | F24 (lines 29 to 42); regional card in [Game Master Rules](../../../Game%20Master/Game%20Master%20Rules.md) | Twelve named indicators, four of them essential, rated 0 to 6 | Twelve confirmed for the source game; scale **provisional** (D6) |
| Transition thresholds | F24 (line 44); repeated in [Optional Rules](../../../Rules%20and%20Mechanics/Optional%20Rules.md) line 434 and Game Master Rules line 188 | Signal Lost and Dead Zone eligibility numbers | **Approved for the Blackbox reference profiles**; transitions optional and replaceable (CF-032) |
| Event tables | F24 (lines 53 to 66) | Three D20 lists for the Blackbox eras | Direction approved; tables **provisional**; game-specific |
| Event ledger | Game Master Rules, Shared campaign event ledger | One ledger for every scheduled consequence | GM template of the delegated procedure |
| Faction activity | [Factions and Followers](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md) F23 | Independent actions, projects, directional standing, continuity | Projects, influence, standing and continuity **approved** (U18); the independent-actions paragraph is delegated, with its review interval approved (U18-04) |
| Settlement operation and review | [Construction](../../../Rules%20and%20Mechanics/Construction.md) F22 | Capacity, labor, chosen review interval, morale, no overall score | **Approved** (U17, U18) |
| Supply and scarcity | [Resource Depletion and Availability](../../../Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md); [Economics and Trade](../../../Rules%20and%20Mechanics/Economics%20and%20Trade.md) F18C | Causal transitions; one refresh however long the absence; states change only when something happens; no scarcity effect twice | Availability **approved**, values provisional; F18C **Proposed** |
| Finite and renewable resources | [Survival](../../../Rules%20and%20Mechanics/Survival.md) F20 | Resource types; renewable flow limited by declared capacity; opening and closing balance | Resource-flow accounting **approved** (U15) |
| Environment | [Travel and Environment](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md) F19C; [Agriculture](../../../Rules%20and%20Mechanics/Agriculture.md) growing conditions | Scene hazards; four growing conditions "declared by the world-state indicators (F24)" | **Approved** (U14, U15, U17); the pointer to F24 is not supported there (finding F08) |
| Progress and threats | [Universal Progress Tracking](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md) | Sizes 4, 6, 8, 12; optional danger tracker; an F24 event is not duplicated as a danger tracker | **Approved** (CF-052) |
| Impersonal uncertainty | [Resolution](../../../Rules%20and%20Mechanics/Resolution.md) GM chance roll | One D20 when no ability or other procedure applies | Existing; reused unchanged |
| Outbreaks | [Disease Profiles](../../../Game%20Master/Disease%20Profiles.md) | Weekly outbreak and containment clocks, only one moving each week | Optional; provisional |
| Profiles and presets | [Campaign Profiles](../../../Rules%20and%20Mechanics/Campaign%20Profiles.md); Optional Rules F28 | Independent domains; six presets; Simulation "does not mandate autonomous world simulation" | **Approved** domains (CF-044); preset rows inherited |

**Conclusion.** F24 is a sound core and should be kept. It has no missing engine: checks, projects, standing, supply, stock, labor and time all have owners. What U19 lacks is a small set of table-level rulings on what to track, how little to write, how competing and long-delayed events are handled, and how to replace the remaining source-game assumptions.

## 3. Findings

Type: **C** contradiction, **G** gap, **S** setting-specific dependency, **A** approval status.

| ID | Type | Finding and evidence | Decision |
|---|---|---|---|
| F01 | A | The F24 update cycle and event adjudication are used by F11, F22, F23 and the GM rules, but no Cindrix package approval covers them. The Canon Register lists the file as "Mixed; unresolved" (CAN-029). The Limits paragraph is Proposed | U19-01 |
| F02 | C | F24 requires ID, time, before and after, source and visibility for every event. Game Master Rules (line 265) says that in Standard "a goal, next event and brief outcome suffice" | U19-02 |
| F03 | G | F24 excludes "irrelevant regions" but gives no test for relevance, says nothing about places not being tracked, and has no entry for a game that wants no world activity (F24 is missing from the F28.9 module table) | U19-02 |
| F04 | G | "Scheduled" and "triggered" events are named but not defined. Recurring, conditional and delayed events are not addressed | U19-03 |
| F05 | C | A failed prerequisite is to "mark blocked or reschedule explicitly" (line 14). A stopped chain is resolved later, rescheduled or cancelled (line 15). A blocked event needs a decision "to reschedule or abandon it" (line 25) | U19-03 |
| F06 | G | Same-time events are "adjudicated together" with no method: not which state prerequisites are read from, nor what to do when two efforts genuinely compete | U19-04 |
| F07 | G | Nothing says how to resolve a long absence with many due reviews and repeats. The result matters: see trial 1 below | U19-05 |
| F08 | C | Agriculture says growing conditions are declared "by the world-state indicators (F24)". None of the twelve indicators covers weather, season, soil or growing conditions. More broadly, no record exists for a lasting condition such as a drought, siege or festival season | U19-06 |
| F09 | S | The twelve indicators assume a modern infrastructure state (electricity, communications, industrial production, emergency services). Marking rows N/A is allowed, but a game cannot name its own | U19-07 |
| F10 | C | F24 gives Standard an event list and puts indicators in Advanced. The preset table gives Standard "Relevant indicators" | U19-07 |
| F11 | G | "Cascading deterioration and recovery" was approved as a direction, while F24 says each indicator stands alone. No text says whether one indicator moves another | U19-07 |
| F12 | S | Two Blackbox thresholds and a one-way timeline are stated in active rules in three files. They count "four of twelve" and "eight", so they fail for any other list. They also rely on consecutive days, which invites daily tracking. F24 separately says no universal collapse threshold exists | U19-08 |
| F13 | S | The three Blackbox event lists remain in World Simulation. The matching copy in Campaign Management was moved to the archive under CF-036. All three lists were compared and are already archived word for word, so nothing would be lost. How often to consult a table is not stated | U19-09 |
| F14 | G | Independent action is written for factions only. Individual NPCs are to have "independent plans" (GM-18 step 6) with no procedure | U19-10 |
| F15 | G | F24 discloses "observable consequences" but does not say to whom, when distant news arrives, or how to avoid revealing a hidden event by stopping the clock | U19-11 |
| F16 | C | "Regional clocks" appear in F24 and in the preset table. U07-01 allows one clock | U19-12 |
| F17 | G | Campaign calendars are free, but rules priced by the month, season or year were built on ordinary ones. Nothing says what happens when a campaign's year or month is very different | U19-12 |

**Housekeeping, no owner decision needed.** Two "copied reference" notes in Campaign Management give source line numbers that no longer match World Simulation. They can be corrected during implementation.

**Checked and found sufficient.** No decision is requested on: one clock and no double advance; concurrent and exclusive activity; deadlines; travel and downtime interruption; faction projects, standing and continuity; settlement capacity, labor and review; market, availability and stock changes; finite and renewable sources; chance rolls for impersonal events; outbreak clocks; preserving events when a module is switched off (F28.9); single application of consequences (F24, U18-07, U18-04 and the availability rules agree).

## 4. Five-question audit

| Area | 1 Exists | 2 Complete | 3 Consistent | 4 Executable on paper | 5 Integrated |
|---|---|---|---|---|---|
| Time and calendar | Yes | Mostly (F17) | One wording conflict (F16) | Yes | Yes |
| Persistent world state | Yes | No (F03, F08) | No (F10) | Partly: heavy record (F02) | Broken Agriculture pointer (F08) |
| Event management | Yes | No (F04, F06) | No (F05) | For single events, yes; for ties and long spans, by improvisation | Yes |
| Independent activity | Factions and settlements yes; NPCs no (F14) | No (F07, F14) | Yes | Factions yes | Yes, through U17 and U18 |
| Economic and resource change | Yes | Yes | Yes | Yes | Yes: causal and applied once |
| Environmental change | Scene hazards yes; lasting conditions no (F08) | No | No (F08) | Scenes yes | No |
| Indicators and transitions | Yes | For the source game only (F09, F12) | No (F10 to F12) | Only with the twelve modern indicators | Optional by CF-032 |
| Information visibility | Yes | No (F15) | Yes | Mostly | Yes, with F15 and F16 |
| Complexity options | Yes | No lightweight statement (F02, F03) | No (F02, F10) | Yes | Yes, with F28 |

## 5. Paper trials of the current rules

Fixtures only. They test the existing text, not the recommendations.

1. **Fantasy town, eight weeks away.** The town is reviewed weekly, water stays at rating 2 throughout and morale starts at 4. Approved text (U18-04) lets a lasting shortage count at each review, −1 each time. Eight weekly reviews take morale to 0, reached at the fourth. One review on the party's return gives 3. The rules do not say which applies (F07). The regional availability profile has no such problem: its own rule gives one variation roll however long the absence.
2. **Orbital station.** "Electricity", "water" and "government" can be read across. "Industrial production" and "emergency services" are a stretch, and air supply, the condition that matters most, cannot be recorded (F09). If the GM keeps six relevant indicators and marks the rest N/A, "eight indicators at 2 or lower" can never occur (F12).
3. **Historical port under siege.** The siege changes the F18C route answer, may justify an availability transition and stops deliveries. Each effect has an owner and is applied once. The siege itself, its start and what would end it, has no place to be written except as an already resolved event (F08).
4. **Contemporary city, two rival groups.** Both groups move for the same warehouse lease on the same day. F24 says to adjudicate them together and stops there. The GM must invent whether to roll, and what the loser keeps (F06).

## 6. Limits of this evidence

- Performed: reading of the owning texts; targeted text searches across active rules, GM files and registers; word-for-word comparison of the three event lists with their archived copy; the four trials above; link check of the changed documents.
- Not performed: independent verification, human playtesting, numerical calibration, physical paper-play timing.
- Scope kept: U01 to U18 not reopened; U20, U21 and the E-series not developed.
