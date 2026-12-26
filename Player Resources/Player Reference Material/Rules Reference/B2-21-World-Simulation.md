# World Simulation (F24) — Rules Reference

```
Aid: World Simulation reference | Kind: reference sheet
Audience: Shared (hidden campaign records and GM-only events are not reproduced)
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-029#f24-persistent-world-simulation (U19-01 to U19-12, CF-061; Mixed) — [World Simulation](../../../Rules%20and%20Mechanics/World%20Simulation.md)
Modules required: F24 world activity is a conditional core item that "cannot be switched off" in the Optional Rules table (CAN-020#module-configuration-table); a game may use only the clock and its deadlines. Part F (regional indicators, F24-IND) and Part G (campaign transitions, F24-TRANS) are elective, off by default. Excluded when module disabled: F24-IND and F24-TRANS parts yes
Status classes shown: Approved | Provisional (marked)
This aid is derived. It is not rules authority.
```

Owner-approved working procedure (U19-01 to U19-12, CF-061, 2026-12-24); **playtest required**. The 0–6 indicator words are **[PROVISIONAL]** (D6). Paper and pencil only: no map grid, software, daily processing or separate world turn.

**In one paragraph.** The GM keeps one short list of things that could matter to the party. When time passes the GM reads down it in date order, settles what came due with the rules that already own it, writes a few words, and tells players only what their characters could notice.

## A. Authoritative state (CAN-029#authoritative-state)
F02 owns profile and chronology principles; F11 the clock; F17 and F20 stock; F18 markets; F22 settlements; F23 factions. The world list points to those records and never copies them. Keep actual world state separate from what characters know (GM-only, covered by RR-B3). No automatic profile transition; no universal collapse threshold.

## B. The world list (CAN-029#the-world-list-u19-02)
One list serves every preset.
- **Belongs on it:** something that could change a decision the players may face, a place they are likely to go, or a commitment they hold. Strike it when that stops being true.
- **A line needs:** what it is, when or on what condition it comes due, who may know. On resolving, add the date and a few words on the result.
- **Identity:** short name and date; add a number only if two could be confused; name the cause when it matters; a line marked done is never applied again.
- **Before and after** are written once, in the record that changed (stock, standing, settlement sheet, market), not again on the list.
- **Corrections:** strike through and add a dated line saying what is now true; never rewrite history silently.
- **Places not on the list** are not simulated; when one becomes relevant the GM decides what happened there, consistent with every recorded fact.
- A game may use only the clock and its deadlines. Advanced and Simulation add detail to the same list, never a second one.

## C. When events come due, and states (CAN-029#when-events-come-due-and-their-states-u19-03)
| The line says | Comes due |
|---|---|
| On a date | On that date |
| On a condition | When the condition becomes true (a reaction to someone's act is this kind) |
| Repeating | On its date; then move the date on the same line forward |
A **condition** makes an event come due; a **prerequisite** must also hold for it to succeed. States: **waiting** (ordinary, not written), **blocked**, **done**, **cancelled**. A delayed event is still waiting with a new date and a reason; an abandoned event is cancelled. A **blocked** event never completes silently: the GM names what would unblock it, gives it a new date, or cancels it. Money, stock and time already spent stay spent. A consequence arriving later is its own line naming its cause; one cause produces it once; an unchanged trigger does not fire again.

## D. Update cycle (CAN-029#update-cycle) and Limits (CAN-029#limits)
The GM authorizes the time that passes; real time between sessions moves nothing.
1. Go to the next meaningful event that comes due.
2. Check prerequisites against the situation as it stands then.
3. If the result is uncertain and matters, resolve it with the existing check, project or [GM chance roll](../../../Rules%20and%20Mechanics/Resolution.md#gm-chance-roll) that fits; otherwise the GM decides. Never resolve the same uncertainty twice.
4. Apply the whole effect once, in the record that owns it.
5. Mark the line; add any later consequence as a new line.
6. Tell the players what their characters could notice (Part I).
7. Continue with the time that remains.

**Limits** (U19-01; owner-approved, playtest required): an event resolves at most once in the same instant; a chain that would fire it again stops there and is **blocked** until the GM names what would unblock it, gives a later date or cancels it. Where regional indicators are used they stay within 0–6; a change past a limit is noted with no further effect.

## E. Events that fall together or compete (CAN-029#events-that-fall-together-or-compete-u19-04)
1. Check every event against the situation as it stood when they came due.
2. If they can all happen, they all happen.
3. If one would prevent another, or two efforts need the same thing, established facts decide (who was there first; who has authority, access or means).
4. Only if facts leave it truly in doubt: both are someone's effort → one ordinary opposed D100 check between the two leads under [Resolution R06](../../../Rules%20and%20Mechanics/Resolution.md#r06-probability-reference), including its existing tie and both-fail results (no tie rule added; more than two: settle contests one pair at a time); nobody's ability involved → GM chance roll; uncertainty already settled by another procedure (e.g. a project's own work check) → use that result, roll nothing.
5. The losing event is **blocked**; the GM chooses what becomes of it (Part C).
6. What the results cause comes afterward, each event once in that instant.
No fixed priority between nature, factions and people.

## F-0. Long travel, downtime and absence (CAN-029#long-travel-downtime-and-absence-u19-05)
Work through the list once, in date order. Repeating matters without meaningful change may be settled together in one line **provided the outcome equals settling each individually**; split the group where something would change the outcome.
| Matter | Counts |
|---|---|
| Settlement morale and review | Once per scheduled review date that passed ([Construction](../../../Rules%20and%20Mechanics/Construction.md#settlement-condition-and-review-u18-04)) |
| Projects | By work intervals that actually passed (Universal Progress Tracking) |
| Availability | At most one routine refresh per profile however long the absence, on preparation or arrival, only if the profile's refresh interval has elapsed since its last refresh; otherwise nothing. Never during a continuing shopping trip ([Refresh and continuity](../../../Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md#25-refresh-and-continuity)); direct stock changes and lasting causes follow [their own rules](../../../Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md#26-stock-events-and-transitions) |
| Income, lifestyle, debts | Each month or other accounting interval that came due (Economics and Trade) |
| Outbreaks | Each mechanical week of seven elapsed days (Disease Profiles) |
- Roll only where a result is uncertain and matters. Stop and return to players only for something their characters could notice and might act on.
- Review intervals are not changed after the fact to avoid an unwelcome result; a new interval applies from the next scheduled review.
- **Morale at zero is a description, not a trigger**: no rebellion, abandonment, violence or collapse without an established cause and the rule that governs it.

## G-0. Lasting conditions (CAN-029#lasting-conditions-u19-06)
A drought, siege, hard winter, occupation, solar storm or royal wedding is **one line**: what, where, since when, what would end it (date, event or "unknown"). No rating, no effect of its own; it acts only through choices existing rules already ask the GM to make (growing condition, a market's route answer, an availability transition, route access, a declared hazard); the owning rule applies each effect once. Daily weather stays descriptive. This is the ordinary way to describe a region's state.

## H. People acting on their own (CAN-029#people-acting-on-their-own-u19-10)
An NPC not acting for a faction follows the same steps as a faction's independent action, with their own means. Consider only NPCs with a line on the list. Choose a plausible goal; check what they have, reach, may decide and whom they can call on. Nothing in doubt → it happens at real time and cost. One uncertain act → one check with the NPC's own skill or archetype. Sustained work worth following → one Universal Progress Tracking tracker. An NPC acting for a faction is part of that faction's action, not a second one; one person's time is spent once. Standing moves only by ordinary F16 events; faction project tiers do not apply.

## I. Who learns, and when (CAN-029#who-learns-and-when-u19-11)
Ask who could notice the event there and then; only they know. Others learn when a person, message or visible effect could actually reach them (write the arrival as its own line if delay matters). News may be late, partial or wrong; use the evidence labels observation, inference, rumor, verified ([Investigation](../../../Rules%20and%20Mechanics/Investigation.md#evidence-and-puzzles)). Settle un-noticed events without announcing them; if they affect the characters, describe the effect, not the cause. Tell players how much time has passed and what they can see. Never state something false in the GM's own voice; a mistaken report belongs to its source. Essential clues keep their independent routes (F15). (GM-only event lines: GM-only, covered by RR-B3.)

## J. One clock, many calendars (CAN-029#one-clock-many-calendars-u19-12)
One authoritative clock (F11); regional dates and local hours only display it. Regions may have their own **event lists** as parts of the one world list. A mechanical day is 24 hours and a week seven such days regardless of local calendar ([Universal Calendar Standard](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#universal-calendar-standard-u19)). A repeating line may follow the clock ("every seven days") or a local calendar ("every market day"); write which when they differ. Any number of calendars, each recorded with the [Campaign Calendar Configuration](../../../Templates/CAMPAIGN-CALENDAR-CONFIGURATION.md); one event at one instant is one line. Rules saying month, season or year use the campaign's calendar with amounts as printed. A campaign whose months or years are materially longer or shorter may record **one proportional conversion when it configures its calendar** and apply it to every amount it covers; the Foundation supplies no number; it works forward only and never alters completed work, consumed resources or obligations already accrued. Daily needs follow 24 elapsed hours; the 30-day minimum for attribute checkpoints stays (F10).

## K. Detail by preset (CAN-029#detail-by-preset)
| Preset | World activity |
|---|---|
| Quick Start, Casual | Deadlines, or a very short list |
| Standard | The world list as above |
| Advanced | Same list, plus regional event lists or fuller dependencies where they help |
| Simulation | Same list, plus linked resource flows only where relevant |
No preset turns on regional indicators, requires irrelevant regions to be simulated, or changes an outcome.

## L. Optional regional indicators (CAN-029#optional-regional-indicators-u19-07; Mixed; F24-IND) — **off in every preset unless selected**
- The campaign names its own indicators, as few as it uses, and may mark some essential.
- **[PROVISIONAL] words** (D6; playtest required): 0 nonfunctional, 1 near failure, 2 critical, 3 severely degraded, 4 disrupted, 5 strained, 6 operational.
- An indicator moves only for a recorded cause, normally one step. Indicators never move each other automatically; a dependency is a prompt to ask whether a new event follows.
- An indicator describes a region; it is not a settlement's service rating, market state or availability category, and none is calculated from another (a clinic with its own power can stay open during a regional outage).
- Note value, date, cause and any local exception; add trend, dependencies or recovery projects only if used.
- Neutral examples (a starting point, not a required list): Food and water; Health; Order and safety; Authority; Routes and messages; Trade and production. Modern optional set: essential Electricity, Communications, Water, Government; others Food distribution, healthcare, Transportation, public order, Economy, industrial production, Population stability, emergency services.
- Supply availability (CF-048): a lasting condition or recorded indicator change may be cited as the cause of a transition of a persistent availability profile; the records need not move together.

## M. Optional campaign transitions (CAN-029#optional-campaign-transitions-u19-08; F24-TRANS; elective, off by default)
Moves a campaign or one region from one profile to another (see [B2-22](B2-22-Campaign-Profiles.md)); never required; a Session Zero choice.
1. The campaign **writes its own conditions in advance** (event, date, player choice, lasting condition or indicator test) and states whether the transition is reversible.
2. Meeting them makes a transition **possible, never automatic**; regions may differ; the GM decides and records date and region.
3. Where a condition must last, note the date it began and compare dates; if it stops, strike the date; if it returns, note a new one.
4. **Everything carries over** (characters, knowledge, assets, debts, projects, history); a transition grants nothing new and erases nothing (F10).
Source-game thresholds, chronology and forward-only order are in the archived Regional Transition Configuration and are **not Foundation defaults**.

## N. Prompts for ideas (CAN-029#prompts-for-ideas-u19-09)
No random event roll is ever required. A GM wanting ideas may use a prompt table (Game Master Rules GM-11) or the campaign's own D20 list during preparation; the result becomes a line only if it fits established facts. Optional anomaly events use the same list; no second clock; no GM-only truth revealed.

**Excluded from this aid:** the Alder Ford worked example (non-normative); source-file notes on historical parity.
