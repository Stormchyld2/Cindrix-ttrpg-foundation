# U19: Atlas Review and Targeted Corrections

> **U19 was formally accepted by the owner on 2026-12-24 (CF-067), after Atlas's independent verification at `f7b0cba`.** See [Atlas's Independent Verification and Formal Owner Acceptance](Atlas%20Verification%20and%20Owner%20Acceptance.md). Statements below that acceptance or Atlas's confirmation is pending describe the position before that.

Recorded 2026-12-24 (CF-066) under the owner's directive of 15:50Z. Section 1 records Atlas's review as the owner reported it. Sections 2 to 5 are the implementing agent's account of the corrections.

| Kind of assurance | Status |
|---|---|
| Atlas's targeted independent verification at `c787cfb` | Performed by Atlas, as reported by the owner |
| The three corrections below | Implemented and self-verified |
| Atlas's confirmation of the corrections | **Not yet given** |
| Formal owner acceptance of U19 | **Not given** |
| Human playtesting, calibration, paper-play usability | **Not performed** |

## 1. Atlas's targeted independent verification

- **Revision reviewed:** `c787cfb2efa567b5f564208d7bc994286bd58259`.
- **Scope:** the original U19 implementation and the calendar and time supplement.
- **Findings, in the owner's words:** "Atlas independently reviewed the original U19 implementation and calendar supplement. All 74 archived source passages matched their pinned originals exactly. The GM time authority rule is preserved verbatim, and the mandatory Gamemaster Manual requirement is present."
- **Corrections identified:** three, in sections 2 to 4.

Atlas's own report text was not supplied, so nothing further is attributed to Atlas here. The figure of 74 agrees with the repository: 41 passages in the U19 archive, 18 in the Blackbox transition configuration and 15 in the supplement's archive.

## 2. Calendar conversion

**What was wrong.** The [template](../../../Templates/CAMPAIGN-CALENDAR-CONFIGURATION.md) asked for the anchor's hour but then left it out of the steps. A conversion was right only when the anchor fell at the start of a local day. The steps also described counting forward only. The template said that every elapsed day has exactly one date, which is untrue when local days are not 24 hours or start at another moment. The implementing agent's earlier checks used only anchors at the start of a day and did not find this.

**What it says now.** Both directions account for the anchor's local time. Both work before and after the anchor, across days, months, years, leap days and days outside months. It is every *instant* that has one date and time in each calendar.

**Worked cases.** Hours are counted from the start of the local day.

| Calendar | Anchor | Elapsed | Working | Result |
|---|---|---|---|---|
| Gregorian-style, 24-hour days | 1 January, year 5, hour 6 | 7 hours earlier | 6 − 7 = −1; one day added gives 23 | 31 December, year 4, hour 23 |
| Gregorian-style, leap year 4 | 28 February, hour 15 | 40 hours later | 15 + 40 = 55 = 2 days and 7 hours | 1 March, hour 7 (through 29 February) |
| Twelve months of 30, then a festival of five days, or six in year 4; 20-hour days | 30th of Month 12, year 4, hour 15 | 10 hours later | 15 + 10 = 25 = 1 day and 5 hours | Festival day 1, hour 5 |
| The same | 1st of Month 1, year 5, hour 5 | 30 hours earlier | 5 − 30 = −25; two days added gives 15 | Festival day 5, year 4, hour 15 |
| Eight months of 21 to 28 local days; 30-hour days | 1st of Month 1, year 2, hour 25 | 26 hours earlier | 25 − 26 = −1; one day added gives 29 | 28th of Month 8, year 1, hour 29 |

Going back from the last date: one day before the anchor is −30, plus 29, minus 25, which is −26 hours.

**Script check.** The written steps were followed literally for 18,000 random cases in six calendars, with local days of 9, 17.5, 24, 30 and 50 hours. Every anchor was away from the start of its day, and about half the instants lay before it. Each result matched an independent count of absolute days, and converting back returned the exact elapsed time.

**Worked examples.** Examples 1 to 7, 9 and 10 of the [supplement](Calendar%20and%20Time%20Advancement%20Supplement.md) now give the day length, months, anchor or starting point needed to reproduce them. Example 8 does not depend on a calendar. Example 11 counts its days from its own day 1. Example 5 said that the market fell on the last day of the week but counted it from the first. It now says the first; the times are unchanged. No other result changed.

## 3. Resource availability

**What was wrong.** F11 listed an availability refresh among reviews that may follow a calendar. F24 said "One refresh, however long the absence", which could be read as a refresh that always happens.

**What they say now.** Both defer to [Refresh and continuity](../../../Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md#25-refresh-and-continuity), which was not changed.

| Requirement | Where it is now reflected |
|---|---|
| No refresh by calendar date or session boundary | F11, sentence under the table of kinds of time |
| Only when the configured elapsed interval is met | F11; F24 long-absence table |
| At most one eligible routine refresh, in preparation or on arrival after an absence | F24 long-absence table |
| None during a continuing shopping trip | F24 long-absence table |
| Direct stock changes and lasting causes keep their own rules | F24 long-absence table, linking section 2.6 |

## 4. Long-absence project example

Example 5 of the [original evidence](Implementation%20and%20Verification.md) let a project gain progress while its one prerequisite was missing. It now separates what is needed to do the work from what is needed to finish. The crew, tools, pipe and timber were on hand and paid for, so the preparatory work counted. The pump was needed only for completion, so the full tracker waits. An interval without the crew, materials or money for its work would have earned nothing.

This is how [Faction projects](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md#faction-projects-u18-07) (U18-07) and [Universal Progress Tracking](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md) already work. Neither was changed.

## 5. Preservation

Every replaced line is archived whole with its SHA-256 in [U19 Targeted Corrections](../../../Archive/Superseded%20Material/U19%20Targeted%20Corrections.md). No mechanical duration, value or classification changed. No mechanic was added.
