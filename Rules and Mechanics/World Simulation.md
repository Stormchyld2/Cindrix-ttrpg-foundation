# World Simulation

Source approval and playtest status retained. Hidden campaign records remain GM-controlled; no actual confidential setting dossiers included.

Source: [Rules/World-Systems/F24-Persistent-World-Simulation.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Rules/World-Systems/F24-Persistent-World-Simulation.md) · blob `156fba08aebee9a31ab755ccdbd997e30a6cb48b`.

# F24 Persistent World Simulation

This file is the tabletop authority for this subject (historical source: DESIGN-NOTES F24, not compared line by line; full source parity is not verified). Existing shared mechanics remain authoritative. **Status: owner-approved working procedure, including the [Limits](#limits) (U19-01 to U19-12, CF-061, 2026-12-24); playtest required.** The 0–6 indicator words remain provisional (D6). F36 tests causal consistency and workload. This is not final publication.

**In one paragraph.** The GM keeps one short list of things that could matter to the party. When time passes, the GM reads down the list in date order, settles what came due with the rules that already own it, writes a few words, and tells the players only what their characters could notice. Everything else in this file is there for the cases that need it. Paper and pencil are enough: no map grid, software, daily processing or separate world turn is used.

## Authoritative state

F02 owns profile and chronology principles; F11 the clock; F17 and F20 stock; F18 markets; F22 settlements; F23 factions. The world list points to those records and never copies them. Keep the actual state of the world separate from what characters know. There is no automatic profile transition and no universal collapse threshold.

## The world list (U19-02)

One list serves every preset.

- **What belongs on it.** Something that could change a decision the players may face, a place they are likely to go, or a commitment they hold. Strike it off when that stops being true.
- **What a line needs.** What it is, when or on what condition it comes due, and who may know. When it resolves, add the date and a few words on the result.
- **Identity.** The short name and date identify the event. Add a number only if two could be confused. The cause is named when it matters. A line marked done is never applied again.
- **Before and after.** Written once, in the record that changed (stock, standing, settlement sheet, market), not again on the list.
- **Corrections.** Strike the entry through and add a dated line saying what is now true. Do not rewrite history silently.
- **Places not on the list** are not simulated. When one becomes relevant, the GM decides what has happened there, consistent with every recorded fact.
- **Playing without world activity.** A game may use only the clock and its deadlines.
- **More detail.** Advanced and Simulation may add detail to the same list. They never keep a second one.

## When events come due, and their states (U19-03)

| The line says | It comes due | Example |
|---|---|---|
| **On a date** | On that date | "12 May: the council votes" |
| **On a condition** | When the condition becomes true. A reaction to someone's act is this kind | "If the bridge falls: the traders turn back" |
| **Repeating** | On its date; then move the date on the same line forward | "Every spring: the herds come down" |

A **condition** makes an event come due. A **prerequisite** is something that must also hold for it to succeed.

An event is **waiting** (the ordinary case, not written), **blocked**, **done** or **cancelled**. A delayed event is still waiting, with a new date and a reason. An abandoned event is cancelled.

**A blocked event** never completes silently. The GM does one of three things: names what would unblock it, gives it a new date, or cancels it. Money, stock and time already spent stay spent.

**A consequence that will arrive later** is its own line, naming its cause. One cause produces it once. A trigger that has not changed does not fire again.

## Update cycle

The GM authorizes the time that passes. Real time between sessions moves nothing.

1. Go to the next meaningful event that comes due.
2. Check its prerequisites against the situation as it stands then.
3. If the result is uncertain and matters, resolve it with the existing check, project, or [GM chance roll](Resolution.md#gm-chance-roll) that fits. If not, the GM decides. Never resolve the same uncertainty twice.
4. Apply the whole effect once, in the record that owns it.
5. Mark the line, and add any later consequence as a new line.
6. Tell the players what their characters could notice ([Who learns, and when](#who-learns-and-when-u19-11)).
7. Continue with the time that remains.

### Limits

*Owner-approved (U19-01; originally Proposed 2026-12-13, D-P2-07); playtest required.*

- An event resolves at most once in the same instant. A chain that would fire it again stops there and is **blocked** until the GM names what would unblock it, gives it a later date or cancels it.
- Where [regional indicators](#optional-regional-indicators-u19-07) are used, they stay within 0–6. A change past a limit is noted with no further effect.

## Events that fall together or compete (U19-04)

1. **Check** every event against the situation as it stood when they came due.
2. **If they can all happen, they all happen.**
3. **If one would prevent another, or two efforts need the same thing, established facts decide:** who was there first, who has the authority, access or means.
4. **Only if the facts leave it truly in doubt:**
   - Both are someone's effort: one ordinary opposed D100 check between the two leads, under [Resolution](Resolution.md#r06-probability-reference), including its existing tie and both-fail results. This file adds no tie rule. If more than two compete, settle whichever contests matter, one pair at a time.
   - Nobody's ability is involved: the GM chance roll.
   - The uncertainty was already settled by another procedure, such as a project's own work check: use that result and roll nothing.
5. **The losing event is blocked**, and the GM chooses what becomes of it as above.
6. **What these results cause comes afterward**, each event once in that instant.

There is no fixed order of priority between nature, factions and people.

## Long travel, downtime and absence (U19-05)

**Group the writing, keep the results.** Work through the list once, in date order.

- Matters that repeat without meaningful change may be settled together in one line, **provided the outcome is the same as settling each one individually**. If something along the way would change the outcome, split the group there.
- Each subsystem's own rule says how often it counts:

| Matter | Counts |
|---|---|
| Settlement morale and review | Once for each scheduled review date that passed ([Construction](Construction.md#settlement-condition-and-review-u18-04)) |
| Projects | By the work intervals that actually passed ([Universal Progress Tracking](Universal%20Progress%20Tracking.md)) |
| Availability | At most one routine refresh for each profile, however long the absence, made in preparation or on arrival, and only if the profile's refresh interval has elapsed since its last refresh. Otherwise nothing is refreshed. Never during a continuing shopping trip ([Refresh and continuity](Resource%20Depletion%20and%20Availability.md#25-refresh-and-continuity)). Direct stock changes and lasting causes follow [their own rules](Resource%20Depletion%20and%20Availability.md#26-stock-events-and-transitions) |
| Income, lifestyle and debts | Each month, or other accounting interval the game uses, that came due ([Economics and Trade](Economics%20and%20Trade.md)) |
| Outbreaks | Each mechanical week, seven elapsed days ([Disease Profiles](../Game%20Master/Disease%20Profiles.md)) |

- Roll only where a result is uncertain and matters.
- Stop and return to the players only for something their characters could notice and might act on.
- **Review intervals are not changed after the fact** to avoid an unwelcome result. A new interval applies from the next scheduled review onward.
- **Morale at zero is a description, not a trigger.** It does not by itself cause rebellion, abandonment, violence or settlement collapse. Any of those needs an established cause and follows the rule that governs it.

## Lasting conditions (U19-06)

A drought, a siege, a hard winter, an occupation, a solar storm or a royal wedding is **one line on the world list**: what, where, since when, and what would end it (a date, an event or "unknown").

It has no rating and no effect of its own. It acts only through choices that existing rules already ask the GM to make, such as the [growing condition](Agriculture.md#3-growing-conditions), a market's route answer, an [availability transition](Resource%20Depletion%20and%20Availability.md#26-stock-events-and-transitions), access to a route or a declared hazard. The rule that owns each effect applies it, once. Daily weather stays descriptive.

This is the ordinary way to describe the state of a region.

## People acting on their own (U19-10)

An NPC who is not acting for a faction uses the same steps as a [faction's independent action](Factions%20and%20Followers.md#independent-actions), with that person's own means.

- Consider only NPCs with a line on the world list.
- Choose a plausible goal. Check what the person has, can reach, may decide and whom they can call on.
- If nothing is in doubt, it happens in its real time and at its real cost. If one act is uncertain, make one check with the NPC's own skill or existing [archetype](../Game%20Master/NPCs.md). If it is sustained work worth following, use one [Universal Progress Tracking](Universal%20Progress%20Tracking.md) tracker.
- An NPC acting for a faction is part of that faction's action, not a second one. One person's time is spent once.
- Standing moves only by ordinary F16 events. The faction project tiers do not apply.

## Who learns, and when (U19-11)

- When an event resolves, ask who could notice it there and then. Only they know.
- Others learn when a person, a message or a visible effect could actually reach them. If the delay matters, write the arrival as its own line.
- News may be late, partial or wrong. Use the existing [evidence labels](Investigation.md#evidence-and-puzzles): observation, inference, rumor, verified.
- Settle an event the characters did not notice without announcing that anything happened. If it affects them, describe the effect and not its cause.
- Tell the players how much time has passed and what their characters can see. Never state something false in the GM's own voice; a mistaken report belongs to the person or source that gives it.
- Essential clues still need their independent routes (F15).

## One clock, many calendars (U19-12)

- The campaign has one authoritative clock (F11). Regional dates and local hours are ways of displaying it, never clocks of their own. Regions may have their own **event lists** as parts of the one world list.
- Mechanical days and weeks are 24 hours and seven such days, whatever the local calendar ([Universal Calendar Standard](Time%20and%20Actions.md#universal-calendar-standard-u19)). A repeating line may follow either the clock ("every seven days") or a local calendar ("every market day"); write which when they differ.
- A campaign may use any number of calendars. Each is recorded with the [Campaign Calendar Configuration](../Templates/CAMPAIGN-CALENDAR-CONFIGURATION.md). One event at one instant is one line, however many dates it has.
- Rules that say month, season or year use the campaign's calendar, and amounts stay as printed.
- A campaign whose months or years are materially longer or shorter may record **one proportional conversion when it configures its calendar**, and then applies it to every amount it covers. The Foundation supplies no number. A conversion works forward only: it never alters completed work, consumed resources or obligations already accrued.
- Daily needs follow 24 elapsed hours, whatever the local sunrise. The 30-day minimum for attribute checkpoints stays (F10).

## Detail by preset

| Preset | World activity |
|---|---|
| Quick Start, Casual | Deadlines, or a very short list |
| Standard | The world list as written above |
| Advanced | The same list, with regional event lists or fuller dependencies where they help |
| Simulation | The same list, with linked resource flows only where relevant |

No preset turns on regional indicators, requires irrelevant regions to be simulated or changes an outcome.

## Optional regional indicators (U19-07)

**Off in every preset unless the campaign selects them.** Lasting conditions are the ordinary tool.

- The campaign names its own indicators, as few as it will use, and may mark some as essential.
- **Provisional words** (D6; playtest required): 0 nonfunctional, 1 near failure, 2 critical, 3 severely degraded, 4 disrupted, 5 strained, 6 operational.
- An indicator moves only for a recorded cause, normally one step.
- Indicators never move each other automatically. A dependency is a prompt to ask whether a new event follows.
- An indicator describes a region. It is not a settlement's service rating, a market state or an availability category, and none of these is calculated from another. A clinic with its own power can stay open during a regional outage.
- Note the value, date, cause and any local exception. Add a trend, dependencies or recovery projects only if they will be used.

**Neutral example (a starting point, not a required list).**

| Example | In different settings it might mean |
|---|---|
| Food and water | Harvest and wells; hydroponics |
| Health | Healers and plague; medical bays |
| Order and safety | Watch and militia; station security |
| Authority | Crown, council, corporation |
| Routes and messages | Roads and couriers; docking and relays |
| Trade and production | Markets and guilds; reactors and yards |

**Modern example (optional).** The source game's twelve, kept for modern settings that want them:

| Essential | Other indicators |
|---|---|
| Electricity | Food distribution, healthcare |
| Communications | Transportation, public order |
| Water | Economy, industrial production |
| Government | Population stability, emergency services |

> **Supply availability (CF-048).** A lasting condition, or a recorded change in a regional indicator, may be cited as the cause of a transition of a persistent availability profile; see [Resource Depletion and Availability](Resource%20Depletion%20and%20Availability.md#26-stock-events-and-transitions). The records need not move together.

## Optional campaign transitions (U19-08)

A transition moves a campaign, or one region of it, from one [profile](Campaign%20Profiles.md#optional-profile-transitions-cf-032) to another. A game with a single profile ignores this section, and no rule ever requires a transition. Whether the group wants one at all is a Session Zero choice.

1. The campaign **writes its own conditions in advance**: an event, a date, a player choice, a lasting condition or an indicator test. It also states whether the transition can be reversed.
2. Meeting the conditions makes a transition **possible, never automatic**. Regions may differ. The GM decides, and records the date and region.
3. Where a condition must last for a time, note the date it began and compare dates. If it stops holding, strike the date; if it returns, note a new one. No daily entry is needed.
4. **Everything carries over:** characters, knowledge, assets, debts, projects and history. A transition grants nothing new and erases nothing ([F10](Advancement%20and%20Training.md#f10--advancement-and-career-evolution)).

The source game's thresholds, chronology and forward-only order are kept complete in its archived [Regional Transition Configuration](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Regional%20Transition%20Configuration.md). They are not Foundation defaults.

## Prompts for ideas (U19-09)

No random event roll is ever required. World activity comes from causes. A GM who wants an idea may use a prompt table ([Game Master Rules](../Game%20Master/Game%20Master%20Rules.md), GM-11) or the campaign's own D20 list during preparation. The result becomes a line only if it fits the established facts. Optional anomaly events use this same list; they add no second clock and reveal no GM-only truth. The source game's event lists are [archived](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Game%20Master%20Setting%20Content/Campaign%20Management%20-%20Setting%20Content.md).

## Example

The party leaves Alder Ford for three weeks. The list reads:

- *Bridge at Alder Ford repaired, 10 May. Needs the timber. Public.*
- *Market reopens, when the bridge is open. Needs stock. Public.*
- *Drought in the lower valley, since April, until the rains. Public.*
- *The miller is hoarding grain, until someone looks. GM only.*

On 10 May the timber is there, so the bridge opens: done. The market's condition is now met, but the grain has not arrived. It is blocked: "unblocks when the grain carts come". The drought changes nothing new. Nobody looked in the mill. When the party returns on 24 May, the GM says that three weeks have passed, the bridge carries carts again, the market stalls are still shut and people grumble that bread is hard to find. The GM does not mention the miller. Four lines were read and two were changed.
