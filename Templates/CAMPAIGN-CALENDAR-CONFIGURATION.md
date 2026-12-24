# Campaign Calendar Configuration Template

Controlling standard: [Time and Actions, Universal Calendar Standard](../Rules%20and%20Mechanics/Time%20and%20Actions.md#universal-calendar-standard-u19). Follow [AGENTS.md](../AGENTS.md). Replace prompts with subject-specific content. Do not treat a populated template as verified work. This template defines what to write down, not the creative content; it introduces no mechanics.

**Fill in only what this calendar uses. Delete the rest.** An everyday calendar needs Part A and nothing else. Use one copy for each calendar. A campaign may have any number of calendars, and no field has a minimum, a maximum or a standard value. Every calendar describes the same elapsed time, so none keeps a clock of its own.

- Record ID:
- Owner / authority:
- Approval classification:
- Applicable revision:
- Related record references:

## Part A: The basic calendar

| Field | Entry |
|---|---|
| Calendar name and identifier | |
| Who uses it, and where | |
| Epoch (what year 1, or year 0, counts from) and how years are numbered, including years before it | |
| Local day length, in hours | (24 unless stated) |
| Days in a calendar week, and weekday names in order | (write "none" if there are no weeks) |
| Months in order, with the length of each | (list them; lengths may differ) |
| Ordinary year length, in local days | (the months plus any days outside them) |
| **Anchor:** one instant written both ways | (this calendar's date and local time = campaign clock day and hour; it need not be the start of a day) |

| Month | Name | Local days |
|---|---|---|
| 1 | | |
| 2 | | |

## Part B: Only if this calendar has them

**Leap years.** Which years, how many days are added or removed, and where.

**Days outside the ordinary pattern.** Intercalary days or periods, and days that belong to no month or no week.

| Name | Falls after | Length | Counts as part of a month? | Does the weekday count continue through it? |
|---|---|---|---|---|
| | | | | |

**Cycle.** Length of the annual cycle, if the calendar year and the seasons do not match.

**Seasons.** Where each begins and ends. Give a separate line for each region that differs.

| Region | Season | Begins | Ends |
|---|---|---|---|
| | | | |

**Holidays, festivals and recurring observances.**

| Name | When (date, weekday or rule) | Who keeps it |
|---|---|---|
| | | |

**Moons and other sky cycles (optional).** Name, length of the cycle in elapsed days, and one dated instant to count from.

**Historical epochs or reforms.** Earlier year-counts still in use, and the date one replaced another.

**Several calendars.** List the other calendars of this campaign. Give each its own copy of Part A. All of them are anchored to the same campaign clock, so a date can always be passed from one to another through the clock.

## Part C: Only if separately authorized

**Proportional calendar conversion (U19-12).** For months or years that are materially longer or shorter. Set it when the calendar is configured. It works forward only and covers months, seasons and years. It never changes an amount stated in hours, days or mechanical weeks.

| Amounts covered | Conversion | Rounding (use the owning rule's, or the Foundation's) | In force from | Authority |
|---|---|---|---|---|
| | | | | |

**Mechanical-duration override.** A calendar never changes a mechanical duration. If the campaign has decided to change one, name it here. A blank table means that every mechanical duration is standard.

| Mechanic and owning rule | Standard duration | This campaign | Reason | Authority and date | In force from |
|---|---|---|---|---|---|
| | | | | | |

## How to use it at the table

The anchor may be at any time of day. Count local times in ordinary hours since the local day began. If an instant lies before the anchor, its elapsed hours are negative.

**From elapsed time to a date.**
1. Take the hours from the anchor to the instant, and add the anchor's local time.
2. Turn the total into whole local days and a remainder, using the local day length. If the total is below zero, add whole local days until it is zero or more. Each day added is one day to count back.
3. The remainder is the local time. It is always less than one local day.
4. From the anchor date, count that many local days forward or back. Count every day in its place, including leap days and days outside a month. Before the first day of a month comes the last day of whatever precedes it, and before the first day of a year comes the last day of the year before.

**From a date to elapsed time.**
1. Count the local days from the anchor date to the date, in the same way. Days before the anchor are negative.
2. Multiply by the local day length, add the local time of the instant, and take away the anchor's local time.
3. The result is the hours since the anchor. Add it to the campaign clock reading at the anchor.

**Example.** Local days last 30 hours. The anchor is the 10th at hour 20.
- *25 hours later:* 20 + 25 = 45, which is one local day and 15 hours. It is the 11th at hour 15.
- *50 hours earlier:* 20 − 50 = −30. Adding one local day gives 0. It is the 9th at hour 0. To check: one day back is −30, plus 0, minus 20, which is −50 hours.

Keep the elapsed figure exact. Only the date shown may be rounded. If local days last 24 hours and only whole days matter, simply count days.

**Every instant has exactly one date and time in each calendar.** A mechanical day need not match one local date. It can run across two or more when local days are shorter or begin at another moment, and one long local day can hold parts of several mechanical days. Whatever the dates say, food, healing, work and travel follow the clock, in days outside the months as in any other.

## Continuity, sources and disclosure

<!-- Where dates of past events are recorded, permissions for any borrowed calendar, and which dates or cycles are GM-only. -->
