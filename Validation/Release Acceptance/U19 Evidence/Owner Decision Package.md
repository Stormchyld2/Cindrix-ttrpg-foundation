# U19 Owner Decision Package

Consolidated owner decisions for U19 (Persistent World Simulation and Events). Prepared 2026-12-24 under CF-060. **Status: answered. On 2026-12-24 (14:37Z) the owner approved the recommended alternative A for all twelve decisions, with clarifications (CF-061). The package below is kept as it was presented; where a clarification differs from it, the clarification governs (for example, U19-04 uses the existing tie procedure). What was done is in [Implementation and Verification](Implementation%20and%20Verification.md).** Baseline and evidence: [README](README.md), where findings F01 to F17 are set out. Line numbers refer to `1c99e22`.

No recommendation adds a die, a score, a tracker type, a grid, software or a new numerical value. D100 stays the primary resolution mechanic. U17 and U18 are used as they stand.

## The recommendations in one view

| ID | Question | Recommended |
|---|---|---|
| U19-01 | Approve the inherited F24 procedure? | A: yes, as a working procedure |
| U19-02 | What is tracked, and how little may be written? | A: one short world list |
| U19-03 | What kinds and states of event exist? | A: three ways to say when, four states |
| U19-04 | How are competing same-time events settled? | A: short method, one opposed check at most |
| U19-05 | How is a long absence resolved? | A: group the writing, keep the results |
| U19-06 | How are lasting conditions recorded? | A: one line on the world list |
| U19-07 | What replaces the twelve modern indicators? | A: optional, and named by the campaign |
| U19-08 | What governs campaign transitions? | A: the campaign's own conditions |
| U19-09 | What becomes of the Blackbox event lists? | A: archive only; prompts optional |
| U19-10 | How do individual NPCs act off-screen? | A: the F23 steps |
| U19-11 | When do characters learn of events? | A: when word could reach them |
| U19-12 | How do unusual calendars and "regional clocks" work? | A: campaign calendar, recorded conversion, one clock |

**How it would play.** The GM keeps one list, often three to six lines, of things that could matter to the party. When time passes, the GM reads down the list in date order, settles what came due using the rules that already own it, writes a few words, and tells players only what their characters could notice. Everything else is optional.

---

## U19-01: Status of the inherited F24 procedure

- **Existing rule and authority.** World Simulation F24, "Authoritative state", "Update cycle" and "Adjudicating world events" (lines 12, 14, 25): delegated working text. "Limits" (line 15): Proposed, D-P2-07. The persistent-world principle (FP-12) and single clock (U07-01) are approved.
- **Gap.** Approved rules in F11, F22 and F23 rely on this procedure, but no Cindrix approval covers it (F01).
- **Question.** Is the F24 procedure, including the Limits paragraph, approved?
- **Alternatives.**
  - **(A)** Approve all four passages as an owner-approved working procedure, playtest required, as amended by the decisions below. The 0 to 6 scale stays provisional.
  - **(B)** Approve the core and leave the Limits paragraph Proposed.
  - **(C)** Leave everything as it is.
- **Recommendation: A.** The text is already in use and no conflict was found in its core. The Limits paragraph is the only protection against an event chain repeating within one instant.
- **Mechanical consequences.** None. Classification only.
- **Paper play and bookkeeping.** None.
- **Dependencies and affected documents.** Best answered with U19-02 to U19-05, which refine the same text. World Simulation, Optional Rules, Canon Register, Owner Approval Register.

## U19-02: What is tracked, and the lightweight default

- **Existing rule and authority.** F24 (delegated): record ID, time, before and after, source and visibility for each event; no simulation of irrelevant regions. Game Master Rules line 265 (GM guidance): in Standard, "a goal, next event and brief outcome suffice".
- **Contradiction and gap.** The two records differ (F02). "Relevant" is undefined, untracked places are not addressed, and there is no stated way to play without world activity (F03).
- **Question.** What belongs on the GM's world list, and what is the least that must be written?
- **Alternatives.**
  - **(A) One world list with a short line.** This is the default in every preset.
    - *Relevance:* list something only if it could change a decision the players may face, a place they are likely to go, or a commitment they hold. Strike it when that stops being true.
    - *A line needs:* what, when or on what condition, and who may know. When it resolves, add the date and a few words on the result.
    - *Identity:* the short name and date identify the event. Use a number only if two could be confused.
    - *Before and after* are written only in the record that changed (stock, standing, settlement sheet), not again on the list.
    - *Corrections:* strike through and add a dated line.
    - *Places not listed* are simply not simulated. When one becomes relevant, the GM decides what has happened there, consistent with recorded facts.
    - *Without world activity:* a game may use only the clock and its deadlines.
    - *Advanced and Simulation* may add detail to the same list, never a second list.
  - **(B)** Keep the full record for every event in every preset.
  - **(C)** Write two procedures, one light and one full.
- **Recommendation: A.** It resolves the conflict in favor of less writing and keeps one source for each fact. B is heavy for ordinary play. C creates two procedures to maintain.
- **Mechanical consequences.** No outcome changes. Protection against applying an event twice rests on the list line being marked done.
- **Paper play and bookkeeping.** One line per live matter. The existing ledger form still serves, with unused columns left blank.
- **Dependencies and affected documents.** Foundation for U19-03 to U19-06, 10 and 11. World Simulation, Game Master Rules (ledger), Optional Rules (F24 preset rows and a new row in the F28.9 module table), glossary.

## U19-03: Kinds and states of event

- **Existing rule and authority.** F24 (delegated; line 15 Proposed): GM-directed, scheduled and triggered events; failed prerequisites block or reschedule; unchanged triggers do not repeat.
- **Contradiction and gap.** Conditional, recurring and delayed events are undefined (F04). The ways out of a blocked event are listed in three different forms (F05).
- **Question.** Which kinds and states does the Foundation recognize?
- **Alternatives.**
  - **(A) Three ways to say when, and four states.**
    - *On a date:* it comes due then.
    - *On a condition* ("if the bridge falls", "when the party returns"): it comes due when the condition becomes true. An event that reacts to someone's action is this kind.
    - *Repeating* ("every spring"): keep one line and move its date forward each time.
    - A **condition** makes the event come due. A **prerequisite** must also hold for it to succeed.
    - States: **waiting** (the default, not written), **blocked**, **done**, **cancelled**. A delayed event is a waiting event with a new date and a reason. "Abandoned" means cancelled.
    - When an event is blocked, the GM does one of three things: name what would unblock it, give it a new date, or cancel it.
    - A consequence that will arrive later is its own line, naming its cause. The same cause produces it once.
  - **(B)** Give every kind and state its own label, including scheduled, conditional, recurring, reactive, delayed and overdue.
  - **(C)** Leave the wording as it is.
- **Recommendation: A.** It covers every kind of event in the U19 scope with ordinary words. B adds labels that change no outcome.
- **Mechanical consequences.** Clarifies existing behavior. Nothing completes silently, and money, stock or time already spent on a blocked or cancelled event stays spent.
- **Paper play and bookkeeping.** One word when an event is not simply waiting.
- **Dependencies and affected documents.** U19-02. World Simulation, Game Master Rules, Campaign Management (copied reference), Optional Rules.

## U19-04: Events that fall together or compete

- **Existing rule and authority.** F11 §3 (delegated default) and F24 (delegated): events at the same instant are adjudicated together, and conflicts go to the GM. GM-18: no automatic priority. Universal Progress Tracking §7 (approved): both outcomes apply unless one logically prevents the other.
- **Gap.** No method for doing so (F06).
- **Question.** How does the GM settle events that come due together?
- **Alternatives.**
  - **(A) A short method built from existing rules.**
    1. Check every event against the situation as it stood when they came due.
    2. If they can all happen, they all happen.
    3. If one would prevent another, or two efforts need the same thing, established facts decide: who was there first, who has authority, access or means.
    4. If the facts leave it truly in doubt and both are someone's effort, make **one opposed D100 check** between the two leads. On a tie nothing changes hands and neither succeeds yet. If more than two compete, the GM settles whichever contests matter, one pair at a time. If nobody's ability is involved, use the existing GM chance roll.
    5. The losing event is blocked (U19-03).
    6. Anything these results cause comes afterward, and each event resolves once in that instant.
  - **(B)** GM judgment alone, with no stated method.
  - **(C)** A fixed priority order, for example natural events, then factions, then individuals.
- **Recommendation: A.** It follows the approved simultaneous-completion rule and the ordinary opposed check. C would contradict GM-18.
- **Mechanical consequences.** At most one roll per contest. A project check already made for the same interval is not repeated: a project that completes is an event, and only a genuine clash between results is contested.
- **Paper play and bookkeeping.** None beyond the result.
- **Dependencies and affected documents.** U19-03. World Simulation, Time and Actions (reference only), Game Master Rules.

## U19-05: Long travel, downtime and absence

- **Existing rule and authority.** F11 and F24: stop at each meaningful due event. U18-04 (approved): each event counts at one review; a lasting shortage can count at each review. U18-07 (approved): resolve the work intervals that actually passed. Availability §2.5 (approved): one variation roll per refresh.
- **Gap.** No rule says whether reviews and repeats that fell due during a long absence count individually (F07). In trial 1, morale ends at 0 or at 3 depending on the reading.
- **Question.** How is a long interval resolved without processing every day?
- **Alternatives.**
  - **(A) Group the writing, keep the results.** Work through the world list once, in date order.
    - Matters that repeat without meaningful change may be settled together in one line, provided the result is the same as settling them one by one.
    - Each subsystem's own rule says how often it counts: morale at each scheduled review date that passed, a project by its work intervals, availability by its single refresh, money by the month, an outbreak by the week.
    - Roll only where a result is uncertain and matters. Otherwise the GM decides.
    - Stop and return to the players only for something their characters could notice and might act on.
  - **(B) One summary step.** One review and one roll for each active faction or settlement, however long the absence.
  - **(C)** Resolve every review and event separately.
- **Recommendation: A.** The players' absence, or the length of a scene cut, should not change the odds or soften a shortage. B is fastest but creates a second project rule beside U18-07 and changes results. C is what the owner's direction rules out.
- **Mechanical consequences.** In trial 1 the eight-week shortage takes morale to 0. A GM who finds that too harsh should choose a longer review interval, as U18-04 already advises.
- **Paper play and bookkeeping.** One pass down the list and one line for each thing that changed.
- **Dependencies and affected documents.** U19-02 and U19-03. World Simulation, Game Master Rules, Campaign Management (GM-18). U18 text is referred to, not changed.

## U19-06: Lasting conditions (environment and other)

- **Existing rule and authority.** Agriculture §3: growing conditions are declared by the F24 indicators. F19C (approved): hazards in a scene. F18C and Availability own supply.
- **Contradiction and gap.** No indicator covers growing conditions, and a drought, siege, hard winter or occupation has no record (F08).
- **Question.** How is a condition that lasts for days or months recorded?
- **Alternatives.**
  - **(A) A lasting condition is one line on the world list:** what, where, since when, and what would end it (a date, an event or "unknown"). It has no rating. It acts only through choices that existing rules already ask the GM to make, such as the growing condition, a market's route answer, an availability transition, route access or a declared hazard. Each effect is applied once, by its owner. The Agriculture pointer would name lasting conditions in place of indicators.
  - **(B)** Add environmental indicators on the 0 to 6 scale.
  - **(C)** Add no record and only repair the Agriculture sentence, so the GM declares the growing condition directly.
- **Recommendation: A.** It suits any setting (a drought, a plague of locusts, a solar storm, a royal wedding) and is the simplest neutral alternative to indicators. B needs calibration and would overlap existing hazard and supply rules.
- **Mechanical consequences.** None new. Growing-condition multipliers keep their approved values. Daily weather stays descriptive, with the optional RT-06 table as a prompt.
- **Paper play and bookkeeping.** One line while the condition lasts.
- **Dependencies and affected documents.** U19-02. World Simulation, Agriculture §3 (one sentence), Game Master Rules, Resource Depletion and Availability (reference).

## U19-07: Regional indicators

- **Existing rule and authority.** Twelve named indicators, confirmed for the source game (F02.05, F02.07). The 0 to 6 scale is provisional (D6). Cascading change was approved as a direction only (2026-11-24).
- **Contradiction and gap.** The list assumes modern infrastructure (F09). The presets disagree on whether Standard uses it (F10). Whether one indicator moves another is not stated (F11).
- **Question.** What form should regional indicators take in a genre-neutral Foundation?
- **Alternatives.**
  - **(A) Optional and named by the campaign.**
    - Off in every preset unless the campaign selects them. Lasting conditions (U19-06) are the ordinary tool.
    - A campaign that wants indicators names its own, as few as it will use, and may mark some essential.
    - The 0 to 6 words are kept as the provisional scale.
    - An indicator moves only for a recorded cause, normally one step.
    - Indicators never move each other automatically. A dependency is a prompt to ask whether a new event follows.
    - An indicator describes a region. It is not a settlement's service rating, a market state or an availability category, and none is calculated from another.
    - The twelve stay available as a labelled modern example. The table below is offered as a neutral starting point, not a required list.
  - **(B)** Replace the twelve with one fixed universal list.
  - **(C)** Keep the twelve and mark unsuitable rows N/A.
  - **(D)** Remove indicators and use lasting conditions only.
- **Recommendation: A.** It frees every genre without discarding approved material. B swaps one set of assumptions for another. C cannot add what a setting needs, such as breathable air or the strength of a ward. D is the lightest, but loses a tool that long regional campaigns may want.

| Neutral example | Covers from the original twelve | In another setting it might mean |
|---|---|---|
| Food and water | Water, food distribution | Harvest and wells; hydroponics |
| Health | Healthcare, population stability | Healers and plague; medical bays |
| Order and safety | Public order, emergency services | Watch and militia; station security |
| Authority | Government | Crown, council, corporation |
| Routes and messages | Transportation, communications | Roads and couriers; docking and relays |
| Trade and production | Economy, industrial production, electricity | Markets and guilds; reactors and yards |

- **Mechanical consequences.** No value changes. The twelve can still be used exactly as now.
- **Paper play and bookkeeping.** Nothing by default. If selected, one number and a cause for each indicator in use.
- **Dependencies and affected documents.** Affects U19-08. World Simulation, Game Master Rules (regional card), Optional Rules (preset rows), Campaign Profiles, Game Foundations (glossary and F02 notes).

## U19-08: Campaign transitions

- **Existing rule and authority.** Thresholds approved for the Blackbox profiles (F24 line 44; repeated in Optional Rules line 434 and Game Master Rules line 188). Transitions are optional and a game may replace the provisions (CF-032). Meeting a threshold gives eligibility only.
- **Setting dependency.** Source-game thresholds and its one-way timeline still stand in active rules. The counts work only with twelve indicators, and consecutive-day tests suggest daily tracking (F12).
- **Question.** What should the Foundation itself say about moving a campaign from one profile to another?
- **Alternatives.**
  - **(A) The Foundation keeps the procedure and the campaign supplies the conditions.**
    - A campaign that wants a transition writes its own conditions in advance: an event, a date, a player choice, a lasting condition or an indicator test.
    - Meeting them makes a transition possible, never automatic. The GM decides, as now, and records the date and region. Whether the group wants a transition at all stays a Session Zero choice.
    - The campaign states whether a transition can be reversed.
    - Characters, assets, debts, projects and history carry over unchanged, as now.
    - Where a condition must last for a time, note the date it began and compare dates. No daily entry is needed.
    - The Blackbox thresholds and one-way order move intact to the archived Blackbox configuration, where that game can adopt them unchanged.
  - **(B)** Keep the Blackbox numbers in the active rules as a labelled example.
  - **(C)** Keep them as the Foundation's default.
- **Recommendation: A.** It satisfies the owner's constraint against automatic collapse and compulsory transitions, and completes what CF-027 and CF-032 began.
- **Mechanical consequences.** None for a single-profile game. Blackbox plays the same once it adopts its archived configuration. This relocates approved numbers, so it needs the owner's explicit answer.
- **Paper play and bookkeeping.** None unless a transition is wanted; then a sentence and one start date.
- **Dependencies and affected documents.** U19-07. World Simulation, Optional Rules, Game Master Rules, Game Foundations (F02), Campaign Profiles, Campaign Management (overlay framework), Blackbox configuration archive.

## U19-09: World event tables

- **Existing rule and authority.** Three D20 lists for the Blackbox eras (F24 lines 53 to 66), provisional. The matching lists in Campaign Management were archived under CF-036. GM-11 tables RT-05 to RT-07 are Proposed GM aids.
- **Setting dependency and gap.** The active lists are game-specific and move the twelve indicators by name. Nothing says how often to consult a table (F13).
- **Question.** Should the Foundation carry world event tables, and is any random event roll expected?
- **Alternatives.**
  - **(A)** Remove the active copy, already archived word for word. Never require a random event roll. A GM who wants an idea may use a GM-11 table or the campaign's own D20 list during preparation; the result becomes an entry only if it fits.
  - **(B)** Write a new genre-neutral D20 world event table.
  - **(C)** Set a regular event roll, for example once per in-game month.
- **Recommendation: A.** World activity should come from causes, not from a schedule of accidents. B is new content that suits the later GM toolkit better. C adds compulsory processing.
- **Mechanical consequences.** None. The lists were optional.
- **Paper play and bookkeeping.** None.
- **Dependencies and affected documents.** U19-07. World Simulation, Campaign Management. GM-11 keeps its Proposed status.

## U19-10: Independent activity by individual NPCs

- **Existing rule and authority.** F23 "Independent actions" (delegated, with U18-04, 05 and 07 approved) covers factions. GM-18 step 6 asks for NPC "independent plans". F23A runs contacts off-screen.
- **Gap.** No procedure for an individual NPC (F14).
- **Question.** How does an NPC who is not acting for a faction pursue a goal off-screen?
- **Alternatives.**
  - **(A) Use the F23 steps for the person.** Choose a plausible goal. Check what the person has, can reach, may decide and whom they can call on. If nothing is in doubt, it happens in its real time and cost. If one act is uncertain, make one check with the NPC's own skill or existing archetype. If it is sustained work worth following, use one Universal Progress Tracking tracker.
    - An NPC acting for a faction is part of the faction's action, not a second one.
    - One person's time is spent once.
    - Standing moves only by ordinary F16 events. The faction project tiers do not apply.
    - Only NPCs on the world list are considered.
  - **(B)** GM decision alone, with no procedure.
  - **(C)** A separate NPC downtime system.
- **Recommendation: A.** It is the same question asked of a smaller party and needs no new record. B is workable, but leaves the U19 scope unanswered.
- **Mechanical consequences.** None new. Archetype numbers keep their present status.
- **Paper play and bookkeeping.** One line for each NPC with a live goal, usually none or a few.
- **Dependencies and affected documents.** U19-02. World Simulation, Factions and Followers (reference only), Game Master Rules, NPCs (reference).

## U19-11: Disclosure and news

- **Existing rule and authority.** F24: actual state is kept apart from character knowledge, and observable consequences are disclosed. F15: evidence is labelled as observation, inference, rumor or verified. GM-18: characters do not automatically know what happens elsewhere.
- **Gap.** Who learns, when word arrives, and how to avoid giving a hidden event away (F15).
- **Question.** When do characters learn of an event they did not see?
- **Alternatives.**
  - **(A) When word could actually reach them.**
    - On resolving an event, ask who could notice it there and then. Only they know.
    - Others learn when a person, message or visible effect could reach them. If the delay matters, write the arrival as its own line.
    - News may be late, partial or wrong. Use the existing evidence labels.
    - Settle an unnoticed event without announcing that anything happened. If it affects the characters, describe the effect and not its cause.
    - Tell players how much time has passed and what their characters can see. Never state something false in the GM's own voice.
  - **(B)** A table of news speeds by technology and distance.
  - **(C)** Leave it unstated.
- **Recommendation: A.** It relies on fiction the GM already knows and works for riders, telegraph or starships. B is new calibrated content.
- **Mechanical consequences.** None. Essential clues still need their independent routes.
- **Paper play and bookkeeping.** The existing visibility note, and an extra line only when a delay matters.
- **Dependencies and affected documents.** U19-02. World Simulation, Game Master Rules, Investigation (reference).

## U19-12: Unusual calendars, and "regional clocks"

- **Existing rule and authority.** U07-01 and U07-02 (approved): one clock, campaign calendars. F11: an elapsed-time day is 24 hours, and months follow the campaign calendar rather than a fixed 30 days. F24 and the preset table mention "regional clocks".
- **Contradiction and gap.** "Regional clocks" conflicts with one clock (F16). Monthly, seasonal and yearly amounts were built on ordinary calendars (F17).
- **Question.** (a) What does "regional clocks" mean? (b) How do month, season and year rules apply to a very different calendar?
- **Alternatives.**
  - **(A)** (a) Replace the phrase with "regional event lists". Regions share one clock; local dates and hours are only ways of displaying it. (b) Rules that say month, season or year use the campaign's calendar. Amounts stay as printed. A campaign whose months or years are materially longer or shorter may record one proportional conversion when it sets up its calendar. Daily needs stay tied to 24 elapsed hours, whatever the local sunrise. The 30-day minimum for attribute checkpoints stays.
  - **(B)** The same (a), but monthly and yearly rules always use 30 and 365 days whatever the calendar.
  - **(C)** Leave both as they are.
- **Recommendation: A.** B contradicts F11's rule on months. The conversion is a campaign setting, and the Foundation supplies no number.
- **Mechanical consequences.** None for ordinary calendars. On a world with a 600-day year, for example, the campaign decides once whether yearly maintenance is scaled up, and records it.
- **Paper play and bookkeeping.** At most one line in the campaign setup.
- **Dependencies and affected documents.** World Simulation, Optional Rules (preset rows), Time and Actions (one clarifying line), Campaign Profiles (chronology domain).

---

## Items that need no decision

These rules exist, agree with each other and would be reused unchanged: elapsed time and concurrent activity (F11, GM-18); faction projects, standing, influence and continuity (U18); settlement capacity, labor, review and morale (U17, U18); stock, availability, market states and causal scarcity; finite and renewable sources (F20); danger trackers; GM chance rolls; outbreak clocks; and event continuity when a module is switched off.

## Not proposed

A world turn, faction turn or daily simulation; population, war or economy formulas; news-speed, weather or migration tables; new indicators with calibrated effects; any U20, U21 or E-series work.

## If the recommendations are approved

Implementation would revise World Simulation as the owner of the procedure and make small matching edits in the documents named above. Changed lines would be archived intact with SHA-256, as for U18. It would include worked examples for fantasy, historical, contemporary and science-fiction play. Independent verification, human playtesting and calibration would still be outstanding.

## How to answer

Reply "all recommended", or list only the exceptions, for example "all recommended except U19-07 D". Approval implements only what is chosen. U19-08 A works with any answer to U19-07. If U19-06 C is chosen, U19-07 D would leave no regional record at all, so avoid that pairing.
