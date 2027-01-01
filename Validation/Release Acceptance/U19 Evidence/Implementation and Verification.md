# U19 Implementation and Verification

> **U19 was formally accepted by the owner on 2026-12-24 (CF-067), after Atlas's independent verification at `f7b0cba`.** See [Atlas's Independent Verification and Formal Owner Acceptance](Atlas%20Verification%20and%20Owner%20Acceptance.md). Statements below that acceptance or Atlas's confirmation is pending describe the position before that.

> **Supplement.** The text below is the original U19 evidence, kept as written. The two interpretations it lists as unresolved (section 3, points 5 and 6) were decided by the owner later on 2026-12-24 (CF-064, CF-065). See [Calendar and Time Advancement Supplement](Calendar%20and%20Time%20Advancement%20Supplement.md). The project in example 5 of section 5 was clarified after Atlas's review (CF-066): [Atlas Review and Targeted Corrections](Atlas%20Review%20and%20Targeted%20Corrections.md).

Implementation of owner decisions U19-01 to U19-12 (CF-061, 2026-12-24), all alternative A, with the owner's seven groups of clarifications. The owner named `c50f690` as the baseline. Main had moved two commits further, to `f2f46405c6a9b8e10ead8d42041ad9940d2a62c1`. Both are the owner's own changes to `.github/README.md` and `.github/CONFIGURATION.md`. No rule, Game Master, template or register file differs between the two, so work began from `f2f4640`. A third owner commit, `af4c6ab`, arrived during the work and was merged unchanged. It adds the NPC and encounter design package (R43–R49) to the approved research decisions, "awaiting scheduled reconciliation and implementation". It alters no rule and nothing from it is implemented here. Line numbers below refer to it.

| Kind of assurance | Status |
|---|---|
| Implementation of the twelve approved alternatives | Performed |
| Self-verification (desk checks and paper walkthroughs by the implementing agent) | Performed; this document |
| Atlas's independent verification | **Not performed** |
| Formal owner acceptance | **Not given** |
| Human playtesting | **Not performed** |
| Numerical calibration | **Not performed**; no value was tuned or tested for balance |
| Paper-play usability with real players | **Not performed** |

## 1. Implementation coverage

World Simulation below means [the owning file](../../../Rules%20and%20Mechanics/World%20Simulation.md).

| Decision | What now stands | Owning text | Also updated |
|---|---|---|---|
| U19-01 | F24, including Limits, is an owner-approved working procedure, playtest required; 0–6 words stay provisional | [Status and Limits](../../../Rules%20and%20Mechanics/World%20Simulation.md#limits) | Optional Rules invariant |
| U19-02 | One world list: relevance test, short line, name and date as identity, balances only in the owning record, dated corrections, unlisted places not simulated | [The world list](../../../Rules%20and%20Mechanics/World%20Simulation.md#the-world-list-u19-02) | Optional Rules (preset rows, module table), Game Master Rules ledger, Campaign Management (2 places), Time and Actions (2 places), glossary |
| U19-03 | On a date, on a condition, repeating; waiting, blocked, done, cancelled; three ways out of a block; one consequence for one cause | [When events come due](../../../Rules%20and%20Mechanics/World%20Simulation.md#when-events-come-due-and-their-states-u19-03) | Optional Rules, ledger columns and example, Campaign Management copy replaced by a pointer |
| U19-04 | Compatible events all happen; facts decide; only real doubt is rolled, with existing opposed D100 or GM chance roll | [Events that fall together](../../../Rules%20and%20Mechanics/World%20Simulation.md#events-that-fall-together-or-compete-u19-04) | Time and Actions F11 §3, Factions and Followers, ledger |
| U19-05 | One pass in date order; grouping only where the outcome is identical; each subsystem's own count; morale and interval clarifications | [Long travel, downtime and absence](../../../Rules%20and%20Mechanics/World%20Simulation.md#long-travel-downtime-and-absence-u19-05) | Optional Rules, ledger, Campaign Management loop |
| U19-06 | An unrated line that acts only through existing owners | [Lasting conditions](../../../Rules%20and%20Mechanics/World%20Simulation.md#lasting-conditions-u19-06) | Agriculture §3, Resource Depletion and Availability §2.6, preset row, settlement sheet, glossary, Setting or Region and Historical Event templates |
| U19-07 | Off in every preset; campaign-named; no cascade; neutral example; the twelve kept as a labelled modern example | [Optional regional indicators](../../../Rules%20and%20Mechanics/World%20Simulation.md#optional-regional-indicators-u19-07) | Optional Rules, regional card, Campaign Profiles, Game Foundations F02 and glossary |
| U19-08 | Campaign writes its conditions and says whether they reverse; never automatic; continuity kept | [Optional campaign transitions](../../../Rules%20and%20Mechanics/World%20Simulation.md#optional-campaign-transitions-u19-08) | Optional Rules, Game Master Rules, Campaign Management (4 places), Campaign Profiles, Game Foundations F02, archived [Regional Transition Configuration](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Regional%20Transition%20Configuration.md) |
| U19-09 | Active Blackbox lists removed; no required event roll | [Prompts for ideas](../../../Rules%20and%20Mechanics/World%20Simulation.md#prompts-for-ideas-u19-09) | Campaign Management; GM-11 tables unchanged and still Proposed |
| U19-10 | An individual uses the F23 steps with their own means | [People acting on their own](../../../Rules%20and%20Mechanics/World%20Simulation.md#people-acting-on-their-own-u19-10) | References in Factions and Followers and NPCs |
| U19-11 | Characters learn when word could reach them; no false statement in the GM's voice | [Who learns, and when](../../../Rules%20and%20Mechanics/World%20Simulation.md#who-learns-and-when-u19-11) | Reference in Investigation, ledger |
| U19-12 | One clock; "regional clocks" gone; optional forward-only conversion set at configuration | [One clock, many calendars](../../../Rules%20and%20Mechanics/World%20Simulation.md#one-clock-many-calendars-u19-12) | Time and Actions F11 §1, Optional Rules, Campaign Profiles, Setting or Region template |

### The owner's clarifications

| Clarification | Where it is applied |
|---|---|
| F24 and Limits classified; provisional numbers and playtesting kept | Status line and Limits |
| Consolidation gives the same outcomes; morale zero triggers nothing by itself; intervals not changed after the fact; U18 preserved | Long travel, downtime and absence. Construction is unchanged; Factions and Followers only gained a reference |
| Existing opposed check and tie procedure; no U19 tie rule; no repeated checks; facts first | Events that fall together or compete, step 4. The package's own sentence about ties was deliberately not carried into the rules |
| Indicators optional everywhere; own names; twelve as example; no cascade or new default; lasting conditions the default | Optional regional indicators; Optional Rules |
| Blackbox thresholds, chronology, dependencies, one-way order and provenance preserved | Regional Transition Configuration. The separate Blackbox Protocol repository was not touched |
| One clock; conversions at configuration, consistent and prospective; 24-hour day and 30-day checkpoint kept | One clock, many calendars; F11 §1 |

## 2. Source preservation

- [U19 Superseded Passages](../../../Archive/Superseded%20Material/U19%20Persistent%20World%20Simulation%20and%20Events.md): 41 entries. Each has the original revision, file, line, approval status, SHA-256 and complete text. The former World Simulation procedure is kept as one unbroken passage.
- [Regional Transition Configuration](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Regional%20Transition%20Configuration.md): the usable Blackbox configuration, its approval provenance and 18 verbatim source passages with SHA-256.
- The three Blackbox event lists were already archived. They were compared word for word again before the active copy was removed (V-05).

## 3. Implementation readings and unresolved interpretations

The owner or Atlas may correct any of these.

1. **Ties and double failures.** Resolution says a tie preserves the status quo and that when both fail neither achieves the action. World Simulation refers to that text. In effect neither effort has succeeded, so both lines are blocked until something changes.
2. **Forward-only wording in F02.** Game Foundations recorded "reconstruction never reverses timeline" among approved F02.05 principles. Because U19-08 lets each campaign decide, the active sentence now says so, and the original is archived in both places.
3. **Growing conditions.** Agriculture now says the GM declares them "from established circumstances, such as a lasting condition". The approved package said to name lasting conditions in place of indicators. The slightly wider wording lets an ordinary good or poor year be declared without a list entry.
4. **Record wording in F11 and GM-18.** Four phrases that required event or source IDs were changed to match U19-02. No timing rule changed.
5. **Unresolved: weeks.** U19-12 covers month, season and year. Rules that count in weeks (the outbreak clock, for example) do not say whether a world with a ten-day week uses its own week. Nothing was decided here. Settlement, faction and property reviews are unaffected, since their interval is chosen in elapsed time.
6. **Unresolved, inherited from Blackbox.** "Four of twelve indicators" does not say whether the same four must stay low for the whole period. This is noted, not decided, in the archived configuration.

## 4. Five-question audit

| Decision | Exists? | Complete? | Consistent? | Executable? | Integrated? |
|---|---|---|---|---|---|
| U19-01 | Yes | Yes: all four passages and Limits | Yes: values unchanged | Yes: seven numbered steps | Optional Rules, registers |
| U19-02 | Yes | Yes: every point of the approved alternative | Yes: the old full record for each event no longer stands anywhere active (V-06) | Yes: examples 1 to 12 | Ledger, presets, F11, GM-18, glossary |
| U19-03 | Yes | Yes: three timings, four states, three ways out | Yes: one list of ways out everywhere | Yes: examples 5 and 7 | Ledger, Optional Rules |
| U19-04 | Yes | Yes: six steps | Yes: Resolution unchanged and referred to; no fixed priority, as in GM-18 | Yes: example 6 | F11, F23, Universal Progress Tracking §7 |
| U19-05 | Yes | Yes: counts named for each subsystem | Yes: matches U18-04, U18-07 and Availability §2.5 | Yes: example 5, V-12 | Construction, projects, supply, money, outbreaks |
| U19-06 | Yes | Yes | Yes: no rating, no second effect | Yes: examples 1 and 4 | Agriculture, Availability, templates |
| U19-07 | Yes | Yes: rules, scale, two examples | Yes: "off" in every preset row; not calculated from other ratings | Yes: example 10 | Card, presets, Campaign Profiles, glossary |
| U19-08 | Yes | Yes: procedure active, source configuration archived | Yes: no threshold or one-way order left active (V-06) | Yes: example 11, V-13 | F02, F10, F28, overlays |
| U19-09 | Yes | Yes | Yes: no active text expects a roll | Yes: a prompt becomes a line only if it fits | GM-11, Campaign Management |
| U19-10 | Yes | Yes | Yes: F23 unchanged; one person's time spent once | Yes: example 9 | F16, F23, NPCs, Universal Progress Tracking |
| U19-11 | Yes | Yes | Yes: F15 labels and independent routes unchanged | Yes: example 8 | F15, ledger |
| U19-12 | Yes | Yes, except weeks (reading 5) | Yes: agrees with U07-01, U07-02 and F11 | Yes: example 12 | F11, presets, Campaign Profiles |

## 5. Worked paper-play examples

Walked through by hand with only a list, a pencil and dice. Fixtures, not canon or defaults.

**1. Fantasy: a drought (U19-06).** List: *Drought in the Vale, since the spring moon, until the rains.*
- The party's farm would have brought in 1,000 net rations. The GM declares the growing condition unfavorable: 1,000 × 0.60 = 600. Applied once, by Agriculture.
- The Vale's grain supply is a separate matter: the GM cites the drought as the recorded cause of an ordinary availability transition, one step down. That changes what markets can supply, not the party's 600 rations.
- No indicator is used. When the rains come, the line is marked done. Supply recovers only through its own causes.
- *Written:* one list line, one harvest figure, one availability line.

**2. Historical: a siege (U19-06, U19-02).** List: *Port blockaded, since 3 March, until the fleet leaves.* The market's route answer changes under F18C. A merchant's shipment due 10 March has the prerequisite "sea lane open", so it is blocked: *unblocks when the blockade ends*. The silver paid for it stays paid. On 2 April the fleet sails: blockade done, shipment given a new date, 9 April. It arrives once.
- *Written:* two lines, each amended once.

**3. Contemporary: a very small list (U19-02).** A campaign about a family restaurant lists: *Rent due, repeating, the 1st. Health inspection, 14 May. Cousin Lena decides about the job, when the wedding is over.* Nothing else in the city is simulated. In June the group visits a district never mentioned before; the GM decides what is there, consistent with what has been recorded.
- *Written:* three lines.

**4. Science fiction: a solar storm (U19-06, U19-04).** List: *Solar storm, day 40 to day 44. Supply shuttle, day 42; needs safe docking.* On day 42 the storm still holds, so docking is unsafe and the shuttle is blocked until day 45. The station uses 30 oxygen units a day and holds 150. Days 42, 43 and 44 use 90, leaving 60. The shuttle docks on day 45 and its 200 units are added once: 60 + 200 = 260, before that day's use.
- *Written:* two lines and one stock figure.

**5. Long absence, consolidated (U19-05).** The party is away for eight weeks. The town is reviewed weekly, water stays at rating 2, morale starts at 4. A pump project has a tracker of 4, two-week intervals and two kinds of prerequisite. *To do the work* (digging the well, laying pipe, building the pump house) it needs the crew, tools, pipe and timber, and all of these are on hand and paid for. *To be completed* it also needs the pump, which has been ordered. The party's household holds 300 rations and uses 5 a day.
- *Individually:* reviews give 3, 2, 1, 0, 0, 0, 0, 0. *Grouped:* "eight weekly reviews, water still at 2: morale 4 to 0 at the fourth". Same result.
- Four intervals passed. In each one the crew really did preparatory work, with its labor, costs and materials met, so each counts and has its check: success +1, failure 0, strong +1, exceptional +2: 4 of 4. The pump never came. The tracker is full but a completion prerequisite is missing, so the project waits, is not complete, and water stays at 2. No further check is made ([Faction projects](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md#faction-projects-u18-07)).
- An interval in which the crew, pipe or money for the work had been missing would have counted for nothing: no check and no progress, and the work would be suspended ([Universal Progress Tracking](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md)).
- Stock: 300 − (5 × 56) = 20.
- Morale 0 causes nothing by itself. A riot would need its own cause and the rules that govern it.
- The GM would have preferred monthly reviews. They may start from the next scheduled review. The eight already due stand.
- Had the water been repaired after week 2, the group would be split there: two reviews at −1, then the rest without that trigger.
- *Written:* one line each for reviews, project and stock.

**6. Simultaneous competing events (U19-04).** On the same morning, two salvage crews each expect the harbor's only crane, and a storm warning is issued.
- The warning is compatible with everything, so it happens.
- Facts first: had one crew held a signed booking, it would have the crane and nothing would be rolled. Here neither has one, and both arrive together.
- One opposed check between the leads. Ana, target 60, rolls 24: strong. Ruiz, target 55, rolls 41: standard. Ana's crew has the crane. Ruiz's job is blocked: *unblocks when the crane is free*.
- Had Ana rolled 25 and Ruiz 20, both would be strong with a margin of 35. Under Resolution a tie preserves the status quo, so nobody takes the crane. Had both rolled 80, neither achieves it. World Simulation adds nothing to either result.
- Ruiz's own hull repair had a work check for this interval. It is not rolled again.
- *Written:* two lines.

**7. Recurring and blocked (U19-03).** *Every spring: the herds come down. Needs the pass open.* This year a landslide has closed the pass. The line is blocked for this spring: *unblocks when the pass is cleared*. In June the pass is cleared and the herds come: done for this year, and the same line's date moves to next spring. They came once, not twice. A second landslide on the same day would be a new cause and its own line.
- *Written:* one line, amended twice.

**8. Hidden events and delayed news (U19-11).** On 3 March a ship sinks off the cape. GM only. Nobody ashore saw it.
- The GM adds: *News of the wreck reaches the port, 21 March, with the coastal mail.*
- On 10 March the party asks after the ship. The GM says: "It is four days overdue, and the harbormaster has heard nothing." This is true and does not hint at the wreck.
- On 15 March a sailor swears the ship was seen in another harbor. The GM gives this as the sailor's words, a rumor. It is wrong, and the GM has not said it is true.
- On 21 March the mail arrives with a survivor's letter. The characters now know. The cargo was lost once, on 3 March, not again on 21 March.
- *Written:* two lines.

**9. Independent NPC (U19-10).** Mara wants to buy the old mill before the party can. She is not acting for any faction. She has savings of 900, knows the owner and may sign for herself.
- The price is 800, but the owner is unsure about selling. One act is in doubt, so one check: Persuasion 50, roll 22, strong. He agrees.
- 800 leaves her purse once: 100 left. It takes her three days, during which she does no other work.
- The party had promised the owner to restore the mill. Whether his standing toward them moves is an ordinary F16 question about what happened between them. Mara's success moves nothing by itself.
- *Written:* one line, one price in the property record.

**10. Optional indicators (U19-07).** A fantasy campaign selects three and names them: Harvest 5, Roads 4, Wards 6 (essential).
- A ward-stone is broken: Wards 6 to 5, cause and date noted. Roads and Harvest do not move.
- The GM asks whether anything follows, and decides that the night roads are now unsafe, so an event is added: *Caravans stop traveling after dark*. When it resolves, Roads goes from 4 to 3 for that recorded cause.
- The town's own water service stays at rating 5 throughout. Nothing is calculated from Wards.
- A later change that would take Wards below 0 leaves it at 0.
- *Written:* three numbers, each with a cause when it moves.

**11. Campaign transition (U19-08).** At Session Zero the group agrees that the kingdom may fall into civil war. The campaign writes: *possible if the northern lords refuse the crown's summons for a full season; can be reversed if they swear again.*
- The refusal begins on the first day of autumn. The GM notes that date. On the 20th they attend, so it is struck. They refuse again on the first day of winter: a new date. On the first day of spring a full season has passed.
- The transition is now possible. The GM lets one more session pass, then makes it in the north only, and records date and region.
- Every character keeps skills, gear, a 40-silver debt and a tracker at 3 of 6. Nobody receives new starting goods.
- *Written:* the condition once, two dates, one transition line.

**12. Unusual calendar (U19-12).** On Tarn the year is 730 elapsed days and local daylight comes every 30 hours. When configuring its calendar, the campaign records one conversion: *yearly amounts × 2.*
- A workshop built with 400 labor hours needs 10% a year: 40 hours, so 80 for each Tarn year.
- A stay of four local days is 4 × 30 = 120 elapsed hours, so five days of food, not four.
- An attribute checkpoint still needs at least 30 elapsed days.
- Two regions show different local hours. The council vote is one event at one instant of the one clock.
- If the group later corrects the factor, last year's maintenance and debts stay as they were.
- *Written:* one line in the campaign setup.

### What the examples were checked for

| Property | Examples | Result |
|---|---|---|
| Event identity | 2, 7, 8 | Each event is found by name and date and applied once |
| Causal continuity | 1, 2, 10, 11 | Every change names its cause; nothing cascades by itself |
| Resource conservation | 1, 2, 4, 5, 9, 12 | Opening, use, receipts and closing agree; spent stays spent |
| Elapsed-time integrity | 4, 5, 9, 12 | One clock; each person's time spent once |
| Information boundaries | 8 | True statements only; the hidden event is not announced |
| No duplicate consequence | 2, 5, 6, 8 | Late arrival, grouping and news never apply the effect again |
| Bookkeeping | All | No example needed more than three list lines or figures |

Whether this holds for real players at a table is a playtest question.

## 6. Desk checks

Text comparison against `f2f4640` and a small reference implementation of the written procedures. 15 of 15 pass.

| ID | Check | Result |
|---|---|---|
| V-01 | 41 archive entries: every SHA-256 recomputes and every original equals its stated lines at the base revision | Pass |
| V-02 | Undo check: in all 14 changed rule, Game Master and template files, every non-blank line changed or removed is archived | Pass |
| V-03 | 18 passages in the Blackbox configuration equal their stated lines; every SHA-256 recomputes | Pass |
| V-04 | The configuration's threshold clauses, essentials table and one-way rule match the original words; the three chronology dates match | Pass |
| V-05 | The three D20 event lists equal their archived copy word for word | Pass |
| V-06 | Scan of 89 active files for 20 stale phrases (regional clocks, reschedule or abandon, thresholds, chronology, twelve as fixed, replay protection and others): none | Pass |
| V-07 | New text names no die except D100 and D20 | Pass |
| V-08 | New rule text has no new numerical default. Figures that did not appear in the replaced lines (24 hours, 30 days, 86400 seconds, D100) are existing rules; indicator words are unchanged | Pass |
| V-09 | Growing-condition multipliers unchanged. Resolution, Construction, Universal Progress Tracking, Economics, Property, Survival, Combat and Advancement are untouched; no line of Factions and Followers was altered, only added to | Pass |
| V-10 | Every changed table row has its table's column count | Pass |
| V-11 | Every link and heading anchor in changed files, and every link from elsewhere into them, resolves (archived verbatim passages excepted) | Pass |
| V-12 | Grouping: 45,927 cases (7 starting morale values, every sequence of 8 reviews at −1, 0 or +1) give the same result as separate settlement. A single net adjustment would differ in 9,668 of them, which is why a group must be split where something changes | Pass |
| V-13 | A noted start date gives the same first qualifying day as a daily tally for 7, 14 and 365 days, in 9,000 random sequences and at the boundaries | Pass |
| V-14 | Example 6's three results follow Resolution's degrees, signed margin and tie rule | Pass |
| V-15 | New text adds no grid, software, compulsory tracker, world turn or required roll | Pass |

**Limits of these checks.** They show that the text says what was approved, that nothing was lost and that the arithmetic holds. They do not show that the rules are balanced, fast or enjoyable at a table.

## 7. Outstanding validation

- Atlas's independent verification of this implementation.
- Formal owner acceptance.
- Human playtesting: list length and upkeep over several sessions; long absences; news and secrecy; whether GMs can apply the same-time method without rereading it.
- Calibration of the provisional 0–6 words, and of the existing morale, availability and project values used here.
- Paper-play usability of the revised list form and regional card.

U20, U21 and the E-series were not started.
