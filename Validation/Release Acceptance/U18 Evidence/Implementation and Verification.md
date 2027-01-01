# U18 Implementation and Verification

> **Record of the CF-056 implementation, kept as written.** The later closeout (CF-057) decided readings 1, 2 and 5 in section 2, corrected the direction of standing and approved and completed the provision named in section 7. See [Closeout Corrections](Closeout%20Corrections.md). Atlas's targeted independent verification, performed later at `602eab1`, is in the [Atlas report](Atlas%20Independent%20Verification%20Report.md) (CF-058); the status table below shows the position before it.

Implementation of owner decisions U18-01 to U18-08 (CF-056, 2026-12-24) on baseline `63df9f22c7e7fd3ed5ade6035ef2db63eeea7851`, which was current main when work began.

| Kind of verification | Status |
|---|---|
| Self-verification (desk checks and paper walkthroughs by the implementing agent) | Performed; this document |
| Independent verification | **Not performed** |
| Numerical calibration | **Not performed**; no value was tuned or tested for balance |
| Human playtesting and paper usability at a table | **Not performed** |

## 1. Implementation coverage

| Decision | Approved answer | Owning text | Also updated |
|---|---|---|---|
| U18-01 | A: F23A is an approved working procedure; numbers are approved working defaults needing playtesting and calibration | [F23A](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md#f23a--followers-allies-and-hirelings) status, sections 2 to 4 and the publication reference | Optional Rules (12 places), Game Foundations glossary, Survival RF-78, Game Master Rules |
| U18-02 | A: no scale categories | [Settlement scale](../../../Rules%20and%20Mechanics/Construction.md#settlement-scale-u18-02) | Settlement sheet, Setting or Region template |
| U18-03 | A, with campaign-configured population-to-labor conversion allowed | [Available labor](../../../Rules%20and%20Mechanics/Construction.md#available-labor-u18-03) | Optional Rules matrix, Campaign Profiles, glossary, settlement sheet, GM review procedure, Setting or Region template |
| U18-04 | a1: no condition score; b1: configurable review interval | [Settlement condition and review](../../../Rules%20and%20Mechanics/Construction.md#settlement-condition-and-review-u18-04) | Optional Rules (settlement and faction review), Property and Facilities (4 places), Factions and Followers, Campaign Profiles, settlement sheet, GM review procedure, archived [Review Cadence Configuration](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Review%20Cadence%20Configuration.md) |
| U18-05 | A, with the owner's clarification that influence accounts for assets, access, authority and relationships | [Territory and influence](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md#territory-and-influence-u18-05) | Optional Rules, glossary, faction record, GM procedure, Organization or Faction template |
| U18-06 | A: the existing F23 faction-to-faction provision consolidated, not duplicated; helper loyalty to a character and to a faction kept as separate entries | [Standing](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md#standing) | F23A section 4, Optional Rules, helper record guidance, Organization or Faction template |
| U18-07 | A: milestones and Universal Progress Tracking together, each accomplishment credited once | [Faction projects](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md#faction-projects-u18-07) | Universal Progress Tracking section 9, Optional Rules, faction record, GM procedure |
| U18-08 | A: work crews are labor and do not use the command limit | [Helpers and work crews](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md#2a-helpers-and-work-crews-u18-08) | Universal Progress Tracking section 5, Optional Rules, glossary, Game Master Rules, Survival RF-78 |

All 45 changed lines are archived whole, with SHA-256, in [U18 Settlements Factions and Followers](../../../Archive/Superseded%20Material/U18%20Settlements%20Factions%20and%20Followers.md).

## 2. Implementation readings

These follow from the approved text or existing rules, and are listed so the owner can correct any of them.

1. **Faction and property review intervals follow U18-04 too.** The decision package named only the settlement cadence. The same source rule also set faction reviews (monthly, weekly, monthly) and property reviews by source-game profile, and F23 already said there is no fixed interval. Leaving them would have kept two conflicting rules.
2. **One evidenced milestone is one step.** The earlier text said the tracker advances on milestones without stating the amount.
3. **When an interval's own work achieves a milestone, the interval's result is what is recorded.** This is how "the same accomplishment must not award progress twice" is applied.
4. **The F23A fallback wage paragraph** (no earning to compare) was labelled Proposed inside F23A. It is covered by the confirmation of F23A as a whole.
5. **Unused labor-days lapse at the next review,** because they are worker time, not stock.

## 3. Five-question audit

| Decision | Exists? | Complete? | Consistent? | Executable? | Integrated? |
|---|---|---|---|---|---|
| U18-01 | Yes | Yes: status, every value and every restatement | Yes: no active text calls F23A Proposed (V-04, V-05); values unchanged (V-03) | Yes: example F | Presets, module closure table, glossary, Survival |
| U18-02 | Yes | Yes | Yes: no size category anywhere in F22 | Yes: a number and a label | Settlement sheet, template |
| U18-03 | Yes | Yes: sources, limits, shortage, conversion | Yes: uses the existing eight-hour worker-day and the no-double-booking rule | Yes: examples B and the F22 example | Projects, staffing, upkeep, Agriculture, Campaign Profiles |
| U18-04 | Yes | Yes: where to read condition, interval, review steps, continuity | Yes: no profile-named cadence remains (V-04) | Yes: the GM example and V-12, V-13 | Morale, services, market state, availability, F24, maintenance |
| U18-05 | Yes | Yes: territory list, four records, three steps | Yes: agrees with "no global influence score" and F16 "not a score of worth" | Yes: example E and the F23 example | F16, F17, F18, F22, F22E, faction record |
| U18-06 | Yes | Yes | Yes: one rule, one scale (V-17) | Yes: example C | F16, F23A section 4, helper record |
| U18-07 | Yes | Yes: declaration, three ways to advance, credit once, opposition, completion | Yes: sizes, standing tiers and prerequisites unchanged (V-18) | Yes: example A, V-07 to V-09 | Universal Progress Tracking, F21, F22D, F10, F24 |
| U18-08 | Yes | Yes | Yes: command limit formula unchanged (V-10) | Yes: example D and the F23A example | F21, F22D, Agriculture, F11A and R02, F18 |

## 4. Worked paper-play examples

Walked through by hand from the written rules, with only what would be on the table: a sheet, a pencil and D100. Fixtures, not canon or defaults. Each ends with everything that had to be written down.

**A. Fantasy: a faction project under pressure (U18-06, U18-07).** Thornwatch wants the river clans' support. Before work: target 4 (minor), one-week interval, lead's Persuasion 55 at standard difficulty, gifts worth 40 silver, prerequisites "gifts delivered" and "clan-mother's consent". The Salt Court is spreading rumors, so the GM declares a danger tracker of 4 that gains one box each week its agents work the market; when full, the clans refuse all talks.
- Week 1: roll 34, a standard success, +1 (1/4).
- Week 2: roll 08, at or under 11 (one fifth of 55), exceptional, +2 (3/4). The agents are active: danger 1/4.
- Week 3: roll 71, failure, 0 (3/4). Danger 2/4. The failed check does not itself advance danger.
- Then Thornwatch returns a stolen heirloom and the clan-mother gives her consent. No interval credited that, so it is a milestone: 1 step (4/4).
- The gifts were delivered in week 2, so both prerequisites hold and the project completes. The clans' standing toward Thornwatch moves +1 once (minor project). The danger tracker is dropped at 2/4 with no effect.
- Had the consent come out of a successful week 3 check instead, that check's result would have been the only progress.
- *Written:* one project line, one danger line, one standing entry.

**B. Science fiction: labor on a station (U18-02 to U18-04).** Corrigan Ring, population 400, label "orbital town". The campaign, not the Foundation, sets one labor-day a day per 10 residents, reviewed every 7 days. Pool: 40 x 7 = 280. Life support takes 140, hydroponics 90, a hull repair 50: total 280, nothing left. A 60-day docking project waits. The hull repair also needs a qualified welder; the pool does not supply one, but a listed resident qualifies. On day 4, 50 evacuees arrive. The GM records the event; the pool is set again at the next review, at 45 x 7 = 315.
- *Written:* the conversion once, one pool number, three commitments, one event.

**C. Any setting: two loyalties (U18-06).** Sister Vell is Ana's follower (standing toward Ana +4) and serves an order (standing toward the order +6). Ana publicly exposes the order's abbot. The GM judges the event for each side: Vell toward Ana, minor and painful, -1 (+3); Vell toward the order, significant, -2 (+4); the order toward Ana, major, -3 (from 0 to -3). Three separate entries, one move each. The order now asks Vell to leave Ana. Nothing is rolled and neither number wins; the GM weighs both, Vell's goals and her promises, and decides that she stays but will not testify.
- *Written:* three numbers and one event line.

**D. Modern: crew and command limit (U18-08).** Dex (PRE 30, command limit 1) employs twelve dock workers and one bodyguard. Clearing a wreck has no labor-hour figure, so the GM uses a tracker of 8 with half-day intervals and room for three workers at once. The work is routine: three workers give +3 an interval, so 3, 6, then 8 (the ninth point is lost). The other nine cannot add progress and give the check no bonus. When thugs arrive, Dex directs the bodyguard. That uses the limit of 1; the twelve employees use none of it. A worker who fights takes their own turn, run by the GM, and that worker's time in the fight does not count for the wreck.
- *Written:* one tracker line and the crew's agreed pay.

**E. Fantasy: influence that falls short (U18-05).** The merchant house of Orsay wants the harbor closed to a rival. Assets: large. Access: warehouses on the quay. Relationships: the harbormaster likes them (+5). Authority: none; only the harbormaster may close the port. The goal needs authority, so money and goodwill do not close the harbor. Orsay's next objective is to persuade the harbormaster, an ordinary social matter that can fail or be refused.
- *Written:* nothing beyond the faction's existing lines and its new objective.

**F. Any setting: hiring under the confirmed defaults (U18-01).** Kei earns 100 a day for comparable work and hires a Competent guide for three days through dangerous country: 100 x 1 x 1.5 x 3 = 450, plus three food and three water ration units. A Novice would cost 225 and an Expert 900. The guide starts at standing +1. These are the same figures as before the confirmation.
- *Written:* one agreement line and one standing.

**Bookkeeping.** No example needed a grid, a calculator, a new die or more than a few lines. Whether that holds for real players is a playtest question.

## 5. Desk checks

A reference implementation of the written procedures and text comparison against the baseline. 19 of 19 pass.

| ID | Check | Result |
|---|---|---|
| V-01 | 45 archive entries: every SHA-256 recomputes and every original equals its stated line at the base revision | Pass |
| V-02 | Undo check: restoring the archived originals reproduces every base line in order in all touched files; the only other difference is 155 inserted lines (no unrecorded change or deletion) | Pass |
| V-03 | F23A numerical values: the multiset of every number in F23A outside the new section 2a is identical before and after | Pass |
| V-04 | Scan of 89 active files for 14 stale phrasings (F23A as Proposed; profile-named review cadences; milestones-only): none  | Pass |
| V-05 | No Proposed label or (P) value marker remains on an F23A provision | Pass |
| V-06 | Every table in the touched rules and GM files keeps the column count it needs (no new malformed row) | Pass |
| V-07 | Faction project example reproduces 1, 3, 4, 4, 5, 6 of 6; the landing stage earns no second credit; full tracker waits for the second boat, then completes | Pass |
| V-08 | 5 targets x 1,024 five-interval sequences: progress equals the capped sum of credited results; no accomplishment credited by an interval ever scores again as a milestone | Pass |
| V-09 | An interval whose time, cost, labor or prerequisite was not real earns 0, whatever the result | Pass |
| V-10 | Command limit for PRE 1 to 100 is unchanged (1 to 49: 1; 50 to 74: 2; 75 to 99: 3; 100: 4); section 2a states that employment does not use it | Pass |
| V-11 | Labor example: 60 - 25 - 30 = 5 left; a 15-day job does not fit; the engineer's 20 days stay separate; the next interval starts from its own declaration, not 65 | Pass |
| V-12 | Review example: population 120 gives water demand 12; 9 delivered is 75%, rating 4; no service at 2 or lower; one settled dispute moves morale 3 to 4 | Pass |
| V-13 | The same dated events give the same morale at the end of 28 days with reviews every 1, 2, 4, 7, 14 or 28 days (each event counted at one review) | Pass |
| V-14 | Faction-to-faction standing: two independent entries, one event moves each once, all moves clamp at -10 and +10 | Pass |
| V-15 | Helper price unchanged: 100 a day earning, Competent, 3 days, dangerous = 100 x 1 x 1.5 x 3 = 450; Novice 225; Expert 900 | Pass |
| V-16 | Inserted active text names no source-game profile and adds no die, grid or software | Pass |
| V-17 | Each new subject has exactly one owning section; F23 states faction-to-faction standing in one rule | Pass |
| V-18 | Disease and legal clocks and Universal Progress Tracking values are untouched (Disease and Social Interaction byte-identical; UPT sizes and progress tables unchanged) | Pass |
| V-19 | Relative links and anchors in the active tree and the archive files touched: 2146 links 0 broken | Pass |

## 6. Playtesting and calibration still needed

- Every F23A number: command limit, price ratios, hazard surcharge, provisions, starting standings and thresholds.
- **Morale and short review intervals.** Dated events give the same morale at any interval (V-13). A lasting shortage does not: the trigger for an essential service at 2 or lower reads the current state at each review, so weekly reviews can lower morale about four times as fast as monthly ones. This was already true of the source game's weekly and monthly cadences. The rule now warns the GM; no modifier was added.
- **Faction project speed.** Checks, routine intervals and milestones together can finish a project sooner than milestones alone. No modifier was added.
- Whether labor numbers, faction records and the crew boundary stay light enough at a real table.

## 7. Remaining classification not covered by these decisions

The F23 paragraph on splits, mergers and disputed assets is still labelled Proposed (2026-12-13, retained under D-P2-07). It is outside F23A, and the decision package only stated that no new decision was needed on its substance, so its label was not changed.
