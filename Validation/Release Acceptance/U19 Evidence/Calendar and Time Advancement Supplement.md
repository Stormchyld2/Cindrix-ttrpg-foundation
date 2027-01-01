# U19 Supplement: Calendar Standard and GM Time Advancement

> **U19 was formally accepted by the owner on 2026-12-24 (CF-067), after Atlas's independent verification at `f7b0cba`.** See [Atlas's Independent Verification and Formal Owner Acceptance](Atlas%20Verification%20and%20Owner%20Acceptance.md). Statements below that acceptance or Atlas's confirmation is pending describe the position before that.

This is a supplement to U19. It records what the owner approved and authorized on 2026-12-24 (15:06Z): the GM time authority rule (CF-062), the Universal Calendar Standard (CF-063), the mechanical week (CF-064) and the Blackbox consecutive-duration interpretation (CF-065). The original U19 evidence is kept as written in [Implementation and Verification](Implementation%20and%20Verification.md). CF-064 and CF-065 settle the two interpretations left open in its section 3, points 5 and 6.

> **Corrected after Atlas's review (CF-066).** The template's conversion steps left out the anchor's time of day. The checks in section 7 used only anchors at the start of a day, so they did not show it. The steps are corrected, and examples 1 to 7, 9 and 10 now state the calendar they use. See [Atlas Review and Targeted Corrections](Atlas%20Review%20and%20Targeted%20Corrections.md).

| Kind of assurance | Status |
|---|---|
| Implementation of the supplement | Performed |
| Self-verification (scripts, reading and paper walkthroughs by the implementing agent) | Performed; this document |
| Atlas's independent verification of the original and the supplement | **Not performed** |
| Formal owner acceptance of U19 | **Not given** |
| Human playtesting | **Not performed** |
| Numerical calibration | **Not performed** |
| Paper-play usability with real players | **Not performed** |

## 1. Starting state

Work began from main at `2138c676d47168c8df3cc836171045819fceadf1`. The original U19 implementation is on main at `ddb3ed5447d4086c8db3739b888c92825fb1ca66`. Three owner commits followed it and are preserved: `aec3f5f` (research record), `c2c276af204ef11c8906f3610c9bc7759189bd70` and `2138c676d47168c8df3cc836171045819fceadf1` (GM time authority in F11 and in Game Master Rules, with the publication requirement). Every line those two added is still present, word for word; this supplement only adds text after them.

## 2. Coverage

| Approved requirement | Where it now stands | Effect on earlier text |
|---|---|---|
| Governing principle; one elapsed clock; standard units | [F11, Universal Calendar Standard](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#universal-calendar-standard-u19) | Supplements U07 and F11; one opening sentence clarified |
| Rules keep their own units; elapsed time alone does not complete work; overrides explicit and authorized | Same section; override table in the calendar template | Supplements |
| Six kinds of time told apart | Table in the same section | Supplements |
| GM authority over pace | [F11](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#gm-authority-over-time-advancement-owner-approved-2026-12-24) and [Game Master Rules](../../../Game%20Master/Game%20Master%20Rules.md#gm-authority-over-time-advancement-owner-approved-2026-12-24) (owner's text, kept), with short practical notes | Supplements |
| Four practical examples | [Game Master Rules](../../../Game%20Master/Game%20Master%20Rules.md#examples-of-advancing-time) | Supplements |
| Mandatory Gamemaster Manual rule | [Publication Standards](../../../Governance/PUBLICATION-STANDARDS.md#required-gamemaster-manual-content), [Publication Readiness Report](../../../Templates/PUBLICATION-READINESS-REPORT.md), [Manuscripts](../../../Publication/Manuscripts/README.md), [Gamemaster Guides](../../../Game%20Master/Gamemaster%20Guides/README.md), [Project Initialization](../../../Governance/PROJECT-INITIALIZATION.md) | Supplements the existing publication process; no second one |
| Calendar template | [Campaign Calendar Configuration](../../../Templates/CAMPAIGN-CALENDAR-CONFIGURATION.md), listed in the templates README and inventory | New |
| Mechanical week of seven mechanical days | F11 standard; short clarifications at the outbreak clock, recovery review, rumor review and labor week | Clarifies |
| Calendar events follow the calendar | F11 table; [F24, One clock, many calendars](../../../Rules%20and%20Mechanics/World%20Simulation.md#one-clock-many-calendars-u19-12) | Supplements U19-12 |
| Months, seasons, years, prospective conversion, 30-day checkpoint | U19-12 text unchanged | None |
| Blackbox interpretation | [Regional Transition Configuration, section 3](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Regional%20Transition%20Configuration.md#owner-approved-interpretation-consecutive-durations) | Clarifies the thresholds; supersedes the note that the question was open and the single start-date method |

**Preservation.** Every original line that was changed is archived whole, with revision, file, line, approval status and SHA-256, in [U19 Calendar and Time Supplement](../../../Archive/Superseded%20Material/U19%20Calendar%20and%20Time%20Supplement.md). The Blackbox thresholds and the verbatim source passages were not changed.

## 3. Weekly references

Every use of "week" in Rules and Mechanics, Game Master, Characters, Player Resources and Templates was read.

| Reference | Kind | Result |
|---|---|---|
| Outbreak and containment clocks (Disease Profiles; Disease; long-absence table) | Mechanical | Seven mechanical days, stated |
| Disease incubation in weeks | Mechanical | Seven mechanical days through F11 |
| Recovery review default (Psychology) | Mechanical default, chosen with table agreement | Seven mechanical days, stated |
| Rumor review, at most once a week (Social Interaction) | Mechanical | Seven mechanical days, stated |
| 40 labor hours a week (Property and Facilities; Optional Rules) | Mechanical | Stated once in Property and Facilities; F11 covers the rest |
| Weekly restock (Economics; Resource Depletion) | Mechanical | Seven mechanical days through F11; text unchanged |
| Rolling seven-day limits (Economics) | Already in days | Unchanged |
| Settlement, faction and property reviews; one-week intervals in examples | Configured review interval | Unchanged |
| Monthly accounts and seasonal or yearly upkeep | Accounting period | Unchanged (U19-12) |
| Attribute checkpoint, at least 30 days | Elapsed minimum | Unchanged |
| Weeks in examples and ordinary description | Narrative | Unchanged |

No number was changed.

## 4. What a calendar can be

Checked with six deliberately different calendars: Gregorian; ten months of 32 days with eight-day weeks; twelve months of 30 with five or six days outside them; thirteen months of 28 with one extra day; 30-hour days with eight unequal months; and 17.5-hour days with a single eleven-day month and no weeks. The template sets no limit on the number of calendars, day length, week length, number of months or their lengths, regional and cultural systems, or epochs. Every field the owner listed has a place. Part A alone is enough for a simple calendar.

## 5. Worked examples

These are illustrations. They define no setting and add no rule. Numbers described as "the campaign's" are invented for the example.

Unless an example says otherwise, local days last 24 hours and begin at midnight, and the anchor is the first day of the first month of year 1 at 00:00, which is clock hour 0.

### Example 1: unequal months

A concrete slab must wait 28 days.


- **Owning rule:** Construction, waiting and curing; F11.
- **Elapsed time:** 28 mechanical days.
- **Calendar:** Gregorian-style: months of 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30 and 31 days, with a 29th of February every fourth year. Year 1 is ordinary and year 4 is a leap year. In year 1, noon on 20 February is clock hour 1,212 and the slab is ready at hour 1,884. Poured at noon on 20 February in an ordinary year, it is ready at noon on 20 March. In a leap year it is ready at noon on 19 March. Poured on 20 January, it is ready on 17 February.
- **Activity needed:** None while it waits. Labor is counted separately.
- **Outcome:** The same wait each time. Only the date differs.
- **GM record:** One line: "Slab ready, 20 March, noon."

### Example 2: eight-day weeks and ten months of 32 days

A character makes an attribute checkpoint on the 5th of Month 3.

- **Owning rule:** Advancement, attribute checkpoint: at most once per in-world month and at least 30 days apart.
- **Elapsed time:** 30 mechanical days.
- **Calendar:** Ten months of 32 days and weeks of eight days, with no day outside them. The year has 320 days, or 40 local weeks. The 5th of Month 3 begins 68 days after the anchor. Thirty days later is day 98, the 3rd of Month 4.
- **Activity needed:** The usual evidence for the checkpoint.
- **Outcome:** The next checkpoint is possible from the 3rd of Month 4. It is a new month and 30 days have passed. The eight-day week plays no part.
- **GM record:** The date of the last checkpoint.

### Example 3: thirty-hour local days

Four travellers cross a land where the sun rises every 30 hours. They set out at a mechanical day boundary and walk for five local days.

- **Owning rule:** Survival, daily food and water; F11.
- **Elapsed time:** 5 × 30 = 150 hours, which is six mechanical days and 6 hours.
- **Calendar:** Local days of 30 hours. They leave on the 1st at hour 0, which is clock hour 0, and arrive on the 6th at hour 0. The first month has 21 local days, so no month ends on the way.
- **Activity needed:** None beyond travel under its own rules.
- **Outcome:** Six daily steps are due, so 24 food and 24 water are used. The odd 6 hours count toward the seventh. Counting local days would have charged only 20 of each.
- **GM record:** "Clock +150 h; food −24, water −24."

### Example 4: several calendars, one instant

A debt falls due 400 days after the campaign began.

- **Owning rule:** F24, one event is one line; F11.
- **Elapsed time:** 400 mechanical days (9,600 hours), all four calendars being anchored to the same first day.
- **Calendar:** Every calendar has its own first day of year 1, at hour 0, at clock hour 0.

  | Who | Calendar | Year 1 | The debt falls due |
  |---|---|---|---|
  | Port officials | The calendar of example 1 | 365 days | 5 February, year 2 |
  | Hill farmers | Ten months of 32 days | 320 days | 17th of Month 3, year 2 |
  | The temple | Thirteen months of 28 days, then one year day | 365 days | 8th of Month 2, year 2 |
  | Islanders | Local days of 30 hours; eight months of 21, 22, 23, 24, 25, 26, 27 and 28 local days | 196 local days | 10th of Month 6, year 2 |

- **Activity needed:** Payment, under the debt's own terms.
- **Outcome:** One debt, due once. Paying it at the port settles it on the island as well.
- **GM record:** One line, in whichever calendar the GM prefers.

### Example 5: a sickness and a market

An outbreak begins at the opening of a market day. A market is held on the first day of every eight-day local week. Nobody acts against the sickness.

- **Owning rule:** Disease Profiles, outbreak clock; the market follows the local calendar (F24).
- **Elapsed time:** 42 mechanical days.
- **Calendar:** Eight-day local weeks. The outbreak begins on day 1 of a week at 00:00, which is counted here as hour 0.
- **Activity needed:** None. A week with meaningful effort would advance containment instead.
- **Outcome:** The outbreak advances after 7, 14, 21, 28, 35 and 42 days, and the sixth step brings the crisis. The next markets open after 8, 16, 24, 32 and 40 days: five more. Neither moves the other.
- **GM record:** Two lines, each with its next date.

### Example 6: days outside the months

The local year has twelve months of 30 days, then a five-day festival that belongs to no month. Every fourth year the festival has a sixth day. Two guards are posted at noon on the 28th of Month 12, and relieved at noon on the 2nd of Month 1.

- **Owning rule:** F11; Survival for food and water.
- **Elapsed time:** Nine mechanical days in an ordinary year: two to the 30th, five festival days, then two more. Ten in a leap year.
- **Calendar:** An ordinary year has 365 days and year 4 has 366; the festival closes the year. Each festival day has its own name and is one ordinary elapsed day. From year 3 to year 4 the watch runs from day 1,087.5 to day 1,096.5 after the anchor. From year 4 to year 5 it runs from day 1,452.5 to day 1,462.5.
- **Activity needed:** The watch, as agreed.
- **Outcome:** The guards use 18 food and 18 water, or 20 of each in a leap year. No day is lost because it lies outside a month, and none is counted twice.
- **GM record:** "Relief due 2 Month 1"; the supply change.

### Example 7: seven days of training

An instructor's course lasts seven days and calls for four active hours each day, 28 in all (the campaign's own course).

- **Owning rule:** Advancement and Training, for credit and hours; F11, for the days.
- **Elapsed time:** Seven mechanical days.
- **Calendar:** The course starts at 00:00 on the first day of a local week. Where a week has three days, the course takes two local weeks and one day. Where a week has twelve, it ends on the seventh day of the same week.
- **Activity needed:** 28 active hours, the instructor and any resources.
- **Outcome:** Identical in both lands. A student who misses two days has 20 hours credited, and the course is not complete when the seventh day ends.
- **GM record:** Hours credited: 28, or 20 of 28.

### Example 8: a repair in three sittings

A pump needs six labor hours from one mender. The mender works two hours one evening, three the next and one on the third.

- **Owning rule:** Crafting, project contract and procedure.
- **Elapsed time:** Six hours of work, spread over three days that also hold other activity.
- **Calendar:** Any.
- **Activity needed:** Six qualifying hours, with tools and access each time.
- **Outcome:** 2 + 3 + 1 = 6, so the work is complete on the third evening. The parts are used once. If the result is uncertain there is one check, at completion, not one for each sitting.
- **GM record:** "Pump 2/6", "5/6", "done".

### Example 9: two weeks in a few minutes

Three characters stay in a village for 14 days. The GM resolves it in one conversation.

- **Owning rule:** GM authority over time advancement; then each matter's own rule.
- **Elapsed time:** 14 mechanical days.
- **Calendar:** Months of 30 days, with rent due on the 1st. The stay runs from the 25th at 00:00 to the 9th of the next month at 00:00, so the rent date falls once.
- **Activity needed:** Each activity's own requirements. No character can spend the same hour twice.
- **Outcome:** Food and water fall by 42 each. Asha practices a general skill for four nonroutine hours on ten days: 40 hours, one mark. Bram meant to do the same but had only 25 hours free: 25 hours carried forward, no mark. Corin has a Recovery Rating of 45 and eats and rests properly on all 14 days: up to 14 HP returns, and any injury penalty also waits for its own rest period. Rent is paid once. The world list is read once, in date order.
- **GM record:** One supply change, "Asha 1 mark", "Bram 25/40", Corin's HP, "rent paid", and the new date.

### Example 10: an interruption

Four characters begin a ten-day stay at midnight. One works eight hours a day, from 08:00 to 16:00, on a 60-hour project. The world list says a rider arrives on the fifth day at 18:00.

- **Owning rule:** F11, stop at an event that can change a decision; F24.
- **Elapsed time:** Four days and 18 hours (114 hours), not ten days.
- **Calendar:** The stay begins on local day 1 at 00:00, counted here as hour 0. The rider arrives on day 5 at 18:00.
- **Activity needed:** The hours really worked.
- **Outcome:** Four daily steps are complete: 16 food and 16 water. The project has 5 × 8 = 40 of its 60 hours. The players now choose. If they stay the remaining five days and 6 hours, the clock continues from here. The other six daily steps are applied then, for 40 of each in all, the same as an unbroken stay.
- **GM record:** The new date and hour, "project 40/60", the rider marked done.

### Example 11: Blackbox indicators that recover and are replaced

This uses the archived Blackbox configuration only.

- **Owning rule:** Regional Transition Configuration, owner-approved interpretation.
- **Elapsed time:** Counted for each indicator from the day it fell to the limit.
- **Calendar:** Ordinary days.
- **Requirement:** The same four indicators at 3 or lower for fourteen consecutive days.
- **Course of events:** Electricity, water, healthcare and transportation are at 3 from day 1. Economy falls to 3 on day 8. Healthcare recovers to 4 on days 10 and 11, then falls to 3 again on day 12. No essential falls to 2.
- **Outcome:** At the end of day 14, four indicators have been low on every single day, but only three of them for the whole period. The region is **not** eligible. Economy completes its own fourteen days at the end of day 21. With electricity, water and transportation that makes four, so the region becomes eligible then. Healthcare's new count would end on day 25.
- **The other tests work the same way.** If electricity is at 2 from day 1 and water is at 2 except on day 5, the two essentials qualify at the end of day 12. If eight indicators are at 2 or lower and one of them recovers on day 300, a ninth that has been low since day 200 completes its own 365 days at the end of day 564, not day 365. No outside restoration may be expected.
- **GM record:** One start date beside each low indicator. Eligibility never forces a transition.

## 6. Five-question audit

(1) Explicitly stated? (2) Reasonable GM reading? (3) Implementable consistently? (4) Unauthorized assumptions? (5) Contradictions with approved mechanics?

| Requirement | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| CF-062 GM authority over time | Yes, in F11 and Game Master Rules | Any pace; costs and requirements unchanged | Yes: advance, apply what is due once, stop at a decision | None | None; agrees with F11 §3 and F24 |
| CF-062 publication requirement | Yes, in Publication Standards | A manual lacks release readiness without it | Yes: one line in the readiness report | "At least one worked example" is the implementer's reading; see section 8 | None |
| CF-063 standard units and one clock | Yes, in F11 | Use the rule's own unit | Yes; same 86,400-second day as before | None | None; round, minute, hour and day match U07 |
| CF-063 calendars without limits | Yes, in F11 and the template | Any shape; fill in only what is used | Yes: examples 1 to 6 | None | None; U19-12 kept |
| CF-063 kinds of time | Yes, table in F11 | Ask what drives the event | Yes: examples 5, 7 and 8 | None | None; review and accounting text unchanged |
| CF-063 overrides | Yes, in F11 and template Part C | None unless written and authorized | Yes: a blank table means standard | None | None |
| CF-064 mechanical week | Yes, in F11 and at the main users | Seven elapsed days everywhere | Yes: example 5 | None | None; existing seven-day values unchanged |
| CF-065 consecutive durations | Yes, in the archived configuration | One start date for each indicator | Yes: example 11 | None | None; thresholds unchanged, not a Foundation rule |

## 7. Self-verification checks

| Check | Result |
|---|---|
| Archive: 15 of 15 entries match the original line and their SHA-256 | Pass |
| No other original line was removed or altered in 24 changed rule, GM, template, governance, publication and reference files | Pass |
| All five passages of the owner's two GM time commits still present word for word | Pass |
| Blackbox thresholds, chronology, indicators and the verbatim source passages identical to before | Pass |
| No duration in any changed rule or GM file removed or altered; 30-day checkpoint and every U19-12 line kept | Pass |
| No die added; no grid, map or software requirement added | Pass |
| Every calendar field listed in the directive has a place in the template | Pass |
| Six calendars: 24,000 instants converted to a date and back without change; 19,800 local days in sequence, none lost or repeated; the Gregorian one agrees with an independent date library | Pass |
| 2,000 instants: every calendar pair names the same instant | Pass |
| 5,000 long advances: splitting one at any points gives the same number of daily and weekly steps | Pass |
| Example arithmetic recomputed by script | Pass |
| 4,500 random indicator histories: one start date for each indicator gives the same day of eligibility as checking the whole period for each; "any four each day" would differ in 1,662 of them | Pass |
| Tables, and every link and anchor in or into the changed files | Pass |

Scripts show that the calendar method and the arithmetic are sound. They do not show how the rules feel in play. By reading: narration speed changes nothing mechanical; nothing new must be tracked, since a simple calendar is one short page and a long advance is one date; U17 labor, U18 reviews and the U19 world list work as before.

## 8. Implementation decisions made without explicit guidance

The owner or Atlas may correct any of these.

1. **Where the week rule lives.** It is stated once in F11, with short reminders at four rules that depend on it, instead of in every sentence that says "week".
2. **Construction waiting days.** Construction calls these a "reference calendar waiting period" and "calendar waiting days". A sentence now says they are elapsed mechanical days. No duration changed.
3. **The 40-hour labor week** is read as a mechanical week, since it measures labor.
4. **Reviews** may be set in elapsed time or by the campaign's calendar. F11 says so because existing rules already allow monthly and seasonal reviews.
5. **An anchor** (one instant written in both ways) is a required field of the calendar template. Without it, a date cannot be converted.
6. **Publication check.** The readiness report asks for the page of the rule and of one worked example. The owner's text already supplies an example.
7. **Names.** The template is called Campaign Calendar Configuration. The glossary gains Calendar (campaign), Mechanical day; mechanical week, Mechanical time and Qualifying time.
8. **Template inventory.** Three rows were out of date or became so (Historical Event, Setting or Region, Publication Readiness Report) and were corrected.
9. **Decision numbers.** The approvals are recorded as four entries, CF-062 to CF-065, so that each can be cited alone.

## 9. Outstanding

Atlas's independent verification of the original U19 implementation and of this supplement; the owner's decision on formal acceptance; human playtesting; numerical calibration; paper-play usability. No unresolved interpretation is known. U20, U21 and the E-series have not been started. The separate Blackbox Protocol repository was not touched.
