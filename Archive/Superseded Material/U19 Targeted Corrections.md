# U19 Superseded Passages: Targeted Corrections

Original lines changed when the owner's targeted corrections of 2026-12-24 (15:50Z) were made after Atlas's review (CF-066). They have **no active authority**. Each entry is a whole line. Text that was only added is listed in the [Change Register](../../Development/CHANGE-REGISTER.md) (CH-0034), not here. Earlier passages are in the archives of the [original implementation](U19%20Persistent%20World%20Simulation%20and%20Events.md) and the [supplement](U19%20Calendar%20and%20Time%20Supplement.md).

Provenance: each original is the verbatim text at Cindrix revision `9161656a6c71446ab9f6ceac61187868087fb930`, with its file, line, approval status at that revision, and the SHA-256 of the line (UTF-8, without the trailing newline).

---

## Entry 1: Rules and Mechanics/Time and Actions.md, line 282 (clarified)

- Controlling decision: CF-066
- Effect: Clarified
- Approval status at that revision: Supplement text implemented under CF-063; self-verified
- SHA-256 of the original: `bfbc1df3e25a345ccf6db1ed9e06da94e1bf80de885e03562e29eda05e5860df`
- Active replacement (verbatim):

~~~~~~
| Configured review interval | The interval the campaign chose, stated in elapsed time or by its calendar | Settlement, faction and property reviews |
~~~~~~

Original text (verbatim):

~~~~~~
| Configured review interval | The interval the campaign chose, stated in elapsed time or by its calendar | Settlement, faction and property reviews; an availability refresh |
~~~~~~

## Entry 2: Rules and Mechanics/World Simulation.md, line 90 (clarified)

- Controlling decision: CF-066
- Effect: Clarified
- Approval status at that revision: Owner-approved working procedure (CF-061)
- SHA-256 of the original: `5eb2036b3016ae75bdcb95200ab03b3ce279c87793cd764436d25c6589348cef`
- Active replacement (verbatim):

~~~~~~
| Availability | At most one routine refresh for each profile, however long the absence, made in preparation or on arrival, and only if the profile's refresh interval has elapsed since its last refresh. Otherwise nothing is refreshed. Never during a continuing shopping trip ([Refresh and continuity](Resource%20Depletion%20and%20Availability.md#25-refresh-and-continuity)). Direct stock changes and lasting causes follow [their own rules](Resource%20Depletion%20and%20Availability.md#26-stock-events-and-transitions) |
~~~~~~

Original text (verbatim):

~~~~~~
| Availability | One refresh, however long the absence ([Resource Depletion and Availability](Resource%20Depletion%20and%20Availability.md#25-refresh-and-continuity)) |
~~~~~~

## Entry 3: Templates/CAMPAIGN-CALENDAR-CONFIGURATION.md, line 24 (superseded)

- Controlling decision: CF-066
- Effect: Superseded: corrected
- Approval status at that revision: Template wording created under CF-063, awaiting owner review
- SHA-256 of the original: `45aa29c16b41365753d6887d7b7d4f8e0d0ff482b24d7421b782e1d2c4b024ce`
- Active replacement (verbatim):

~~~~~~
| **Anchor:** one instant written both ways | (this calendar's date and local time = campaign clock day and hour; it need not be the start of a day) |
~~~~~~

Original text (verbatim):

~~~~~~
| **Anchor:** one instant written both ways | (this calendar's date and hour = campaign clock day and hour) |
~~~~~~

## Entry 4: Templates/CAMPAIGN-CALENDAR-CONFIGURATION.md, line 78 (superseded)

- Controlling decision: CF-066
- Effect: Superseded: corrected
- Approval status at that revision: Template wording created under CF-063, awaiting owner review
- SHA-256 of the original: `fc3f18c21f213568422a6c744624a872929bd49bd7452e01c0bdbd8ab0efbb47`
- Active replacement (verbatim):

~~~~~~
1. Take the hours from the anchor to the instant, and add the anchor's local time.
~~~~~~

Original text (verbatim):

~~~~~~
1. Take the hours that have passed since the anchor.
~~~~~~

## Entry 5: Templates/CAMPAIGN-CALENDAR-CONFIGURATION.md, line 79 (superseded)

- Controlling decision: CF-066
- Effect: Superseded: corrected
- Approval status at that revision: Template wording created under CF-063, awaiting owner review
- SHA-256 of the original: `0f1b24b782d2ba9db291e164d2605ed26e873f089020c16ea32f5044e3616909`
- Active replacement (verbatim):

~~~~~~
2. Turn the total into whole local days and a remainder, using the local day length. If the total is below zero, add whole local days until it is zero or more. Each day added is one day to count back.
~~~~~~

Original text (verbatim):

~~~~~~
2. Divide by the local day length. Whole results are local days that have passed; what is left over is the local hour.
~~~~~~

## Entry 6: Templates/CAMPAIGN-CALENDAR-CONFIGURATION.md, line 80 (superseded)

- Controlling decision: CF-066
- Effect: Superseded: corrected
- Approval status at that revision: Template wording created under CF-063, awaiting owner review
- SHA-256 of the original: `1bb9a656d8faff7cf00e80c872c7f341dc38ca3030744caec6a2f3125baa9f61`
- Active replacement (verbatim):

~~~~~~
1. Take the hours from the anchor to the instant, and add the anchor's local time.
~~~~~~

Original text (verbatim):

~~~~~~
3. Count that many days forward from the anchor date through the months, stopping in any day outside a month, and through any leap day.
~~~~~~

## Entry 7: Templates/CAMPAIGN-CALENDAR-CONFIGURATION.md, line 82 (superseded)

- Controlling decision: CF-066
- Effect: Superseded: corrected
- Approval status at that revision: Template wording created under CF-063, awaiting owner review
- SHA-256 of the original: `e9674a314aea1839f3ca301f0393f951595d8a2d7c3b219f516d137cb453555f`
- Active replacement (verbatim):

~~~~~~
1. Count the local days from the anchor date to the date, in the same way. Days before the anchor are negative.
~~~~~~

Original text (verbatim):

~~~~~~
**From a date to elapsed time.** Count the local days between the anchor and the date in the same way, multiply by the local day length, then add the hours.
~~~~~~

## Entry 8: Templates/CAMPAIGN-CALENDAR-CONFIGURATION.md, line 84 (superseded)

- Controlling decision: CF-066
- Effect: Superseded: corrected
- Approval status at that revision: Template wording created under CF-063, awaiting owner review
- SHA-256 of the original: `1f6129c04c4b1662151c82052fe35dba38c8883c131ce45e0862d234d6b6ee07`
- Active replacement (verbatim):

~~~~~~
- *25 hours later:* 20 + 25 = 45, which is one local day and 15 hours. It is the 11th at hour 15.
~~~~~~

Original text (verbatim):

~~~~~~
Keep the elapsed figure exact. Only the date shown may be rounded. If a calendar's local day is 24 hours, simply count days.
~~~~~~

## Entry 9: Templates/CAMPAIGN-CALENDAR-CONFIGURATION.md, line 86 (superseded)

- Controlling decision: CF-066
- Effect: Superseded: corrected
- Approval status at that revision: Template wording created under CF-063, awaiting owner review
- SHA-256 of the original: `d52b30a6b9f0a444dd8642f2d328712d4289b00475bdcc862b01a9e36ab00af3`
- Active replacement (verbatim):

~~~~~~
Keep the elapsed figure exact. Only the date shown may be rounded. If local days last 24 hours and only whole days matter, simply count days.
~~~~~~

Original text (verbatim):

~~~~~~
**At a change of year or month,** every elapsed day has exactly one date in each calendar. A day outside the months is still a day: people eat, heal, work and travel in it.
~~~~~~

## Entry 10: Validation/Release Acceptance/U19 Evidence/Calendar and Time Advancement Supplement.md, line 72 (clarified)

- Controlling decision: CF-066
- Effect: Clarified
- Approval status at that revision: Self-verification evidence, not a rule
- SHA-256 of the original: `70a4ee29224e0b9f105cab5694606a2dd3e40419db09b471fcbd27232f3fabaa`
- Active replacement (verbatim):

~~~~~~
- **Calendar:** Gregorian-style: months of 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30 and 31 days, with a 29th of February every fourth year. Year 1 is ordinary and year 4 is a leap year. In year 1, noon on 20 February is clock hour 1,212 and the slab is ready at hour 1,884. Poured at noon on 20 February in an ordinary year, it is ready at noon on 20 March. In a leap year it is ready at noon on 19 March. Poured on 20 January, it is ready on 17 February.
~~~~~~

Original text (verbatim):

~~~~~~
- **Calendar:** Gregorian-style. Poured at noon on 20 February in an ordinary year, it is ready at noon on 20 March. In a leap year it is ready at noon on 19 March. Poured on 20 January, it is ready on 17 February.
~~~~~~

## Entry 11: Validation/Release Acceptance/U19 Evidence/Calendar and Time Advancement Supplement.md, line 83 (clarified)

- Controlling decision: CF-066
- Effect: Clarified
- Approval status at that revision: Self-verification evidence, not a rule
- SHA-256 of the original: `61a77ace7b1efa2179f6d16129f47f7755fc647c5081a51457d90aa7f1785664`
- Active replacement (verbatim):

~~~~~~
- **Calendar:** Ten months of 32 days and weeks of eight days, with no day outside them. The year has 320 days, or 40 local weeks. The 5th of Month 3 begins 68 days after the anchor. Thirty days later is day 98, the 3rd of Month 4.
~~~~~~

Original text (verbatim):

~~~~~~
- **Calendar:** The year has 320 days, or 40 local weeks. Thirty days after the 5th of Month 3 is the 3rd of Month 4.
~~~~~~

## Entry 12: Validation/Release Acceptance/U19 Evidence/Calendar and Time Advancement Supplement.md, line 94 (clarified)

- Controlling decision: CF-066
- Effect: Clarified
- Approval status at that revision: Self-verification evidence, not a rule
- SHA-256 of the original: `452d1f07d9d487443d5603b08f0b28c75a531091f36a19f9604f6731c4fffcec`
- Active replacement (verbatim):

~~~~~~
- **Calendar:** Local days of 30 hours. They leave on the 1st at hour 0, which is clock hour 0, and arrive on the 6th at hour 0. The first month has 21 local days, so no month ends on the way.
~~~~~~

Original text (verbatim):

~~~~~~
- **Calendar:** Day 1 to the start of day 6, as the locals count.
~~~~~~

## Entry 13: Validation/Release Acceptance/U19 Evidence/Calendar and Time Advancement Supplement.md, line 105 (clarified)

- Controlling decision: CF-066
- Effect: Clarified
- Approval status at that revision: Self-verification evidence, not a rule
- SHA-256 of the original: `c3051eaaa408be97da7db6e29ba952cfd9253a88477231ad35f56bd54b5ea3f9`
- Active replacement (verbatim):

~~~~~~
  | The temple | Thirteen months of 28 days, then one year day | 365 days | 8th of Month 2, year 2 |
~~~~~~

Original text (verbatim):

~~~~~~
- **Calendar:** Port officials write 5 February, year 2. Hill farmers write the 17th of Month 3, year 2 (ten months of 32 days). The temple writes the 8th of its second month, year 2 (thirteen months of 28 and a year day). Islanders with 30-hour days write the 10th of their sixth month, year 2.
~~~~~~

## Entry 14: Validation/Release Acceptance/U19 Evidence/Calendar and Time Advancement Supplement.md, line 112 (clarified)

- Controlling decision: CF-066
- Effect: Clarified
- Approval status at that revision: Self-verification evidence, not a rule
- SHA-256 of the original: `995146696a5b2d88c3c3c56b98f9158f5f78ae3e2f817f5f4fbf74296453b0af`
- Active replacement (verbatim):

~~~~~~
An outbreak begins at the opening of a market day. A market is held on the first day of every eight-day local week. Nobody acts against the sickness.
~~~~~~

Original text (verbatim):

~~~~~~
An outbreak begins on the same day that a new eight-day market cycle starts. Nobody acts against the sickness.
~~~~~~

## Entry 15: Validation/Release Acceptance/U19 Evidence/Calendar and Time Advancement Supplement.md, line 116 (clarified)

- Controlling decision: CF-066
- Effect: Clarified
- Approval status at that revision: Self-verification evidence, not a rule
- SHA-256 of the original: `dc5e456e6a872ea6364bdf926d6ce832f31ea9176c6a7b49b64731a369817898`
- Active replacement (verbatim):

~~~~~~
- **Calendar:** Eight-day local weeks. The outbreak begins on day 1 of a week at 00:00, which is counted here as hour 0.
~~~~~~

Original text (verbatim):

~~~~~~
- **Calendar:** Eight-day local weeks, with a market on the last day of each.
~~~~~~

## Entry 16: Validation/Release Acceptance/U19 Evidence/Calendar and Time Advancement Supplement.md, line 118 (clarified)

- Controlling decision: CF-066
- Effect: Clarified
- Approval status at that revision: Self-verification evidence, not a rule
- SHA-256 of the original: `bc9c64b60aec07b9f30a9e29be2a4474361d53bf681160d07f85096d213668d8`
- Active replacement (verbatim):

~~~~~~
- **Outcome:** The outbreak advances after 7, 14, 21, 28, 35 and 42 days, and the sixth step brings the crisis. The next markets open after 8, 16, 24, 32 and 40 days: five more. Neither moves the other.
~~~~~~

Original text (verbatim):

~~~~~~
- **Outcome:** The outbreak advances after 7, 14, 21, 28, 35 and 42 days, and the sixth step brings the crisis. The market opens after 8, 16, 24, 32 and 40 days: five times. Neither moves the other.
~~~~~~

## Entry 17: Validation/Release Acceptance/U19 Evidence/Calendar and Time Advancement Supplement.md, line 127 (clarified)

- Controlling decision: CF-066
- Effect: Clarified
- Approval status at that revision: Self-verification evidence, not a rule
- SHA-256 of the original: `3896aae9580333b24910c4dddee8ff3ac3c6d26a53679f32eab9fd54b3339b32`
- Active replacement (verbatim):

~~~~~~
- **Calendar:** An ordinary year has 365 days and year 4 has 366; the festival closes the year. Each festival day has its own name and is one ordinary elapsed day. From year 3 to year 4 the watch runs from day 1,087.5 to day 1,096.5 after the anchor. From year 4 to year 5 it runs from day 1,452.5 to day 1,462.5.
~~~~~~

Original text (verbatim):

~~~~~~
- **Calendar:** The festival days have their own names. Each is one ordinary elapsed day.
~~~~~~

## Entry 18: Validation/Release Acceptance/U19 Evidence/Calendar and Time Advancement Supplement.md, line 138 (clarified)

- Controlling decision: CF-066
- Effect: Clarified
- Approval status at that revision: Self-verification evidence, not a rule
- SHA-256 of the original: `031895bb836f47ef668cfc04e05854819483dd3d402b50172e20eda9f1961913`
- Active replacement (verbatim):

~~~~~~
- **Calendar:** The course starts at 00:00 on the first day of a local week. Where a week has three days, the course takes two local weeks and one day. Where a week has twelve, it ends on the seventh day of the same week.
~~~~~~

Original text (verbatim):

~~~~~~
- **Calendar:** Where a week has three days, the course takes two local weeks and one day. Where a week has twelve, it ends on the seventh day of the same week.
~~~~~~

## Entry 19: Validation/Release Acceptance/U19 Evidence/Calendar and Time Advancement Supplement.md, line 160 (clarified)

- Controlling decision: CF-066
- Effect: Clarified
- Approval status at that revision: Self-verification evidence, not a rule
- SHA-256 of the original: `87ac718ce11ef73f380c1370c1c6d38970da0b3c2c8f270843e1bee44f4224d4`
- Active replacement (verbatim):

~~~~~~
- **Calendar:** Months of 30 days, with rent due on the 1st. The stay runs from the 25th at 00:00 to the 9th of the next month at 00:00, so the rent date falls once.
~~~~~~

Original text (verbatim):

~~~~~~
- **Calendar:** The rent date falls once in this period.
~~~~~~

## Entry 20: Validation/Release Acceptance/U19 Evidence/Calendar and Time Advancement Supplement.md, line 171 (clarified)

- Controlling decision: CF-066
- Effect: Clarified
- Approval status at that revision: Self-verification evidence, not a rule
- SHA-256 of the original: `0edb77933d4b9d09579981bdd8b10f6409e00320cd23229d5c2aa481dc048a01`
- Active replacement (verbatim):

~~~~~~
- **Calendar:** The stay begins on local day 1 at 00:00, counted here as hour 0. The rider arrives on day 5 at 18:00.
~~~~~~

Original text (verbatim):

~~~~~~
- **Calendar:** Any.
~~~~~~

## Entry 21: Validation/Release Acceptance/U19 Evidence/Implementation and Verification.md, line 3 (clarified)

- Controlling decision: CF-066
- Effect: Clarified
- Approval status at that revision: Self-verification evidence, not a rule
- SHA-256 of the original: `93c626d0764a5cf0054531ebc4ae53e9dcf78d396e04ced77cd9a06e1cb9c875`
- Active replacement (verbatim):

~~~~~~
> **Supplement.** The text below is the original U19 evidence, kept as written. The two interpretations it lists as unresolved (section 3, points 5 and 6) were decided by the owner later on 2026-12-24 (CF-064, CF-065). See [Calendar and Time Advancement Supplement](Calendar%20and%20Time%20Advancement%20Supplement.md). The project in example 5 of section 5 was clarified after Atlas's review (CF-066): [Atlas Review and Targeted Corrections](Atlas%20Review%20and%20Targeted%20Corrections.md).
~~~~~~

Original text (verbatim):

~~~~~~
> **Supplement.** The text below is the original U19 evidence, kept as written. The two interpretations it lists as unresolved (section 3, points 5 and 6) were decided by the owner later on 2026-12-24 (CF-064, CF-065). See [Calendar and Time Advancement Supplement](Calendar%20and%20Time%20Advancement%20Supplement.md).
~~~~~~

## Entry 22: Validation/Release Acceptance/U19 Evidence/Implementation and Verification.md, line 100 (clarified)

- Controlling decision: CF-066
- Effect: Clarified
- Approval status at that revision: Self-verification evidence, not a rule
- SHA-256 of the original: `72f5f985f683c55a4c9dab4c7711a85df0b35d268c802120ebc991182d4aca27`
- Active replacement (verbatim):

~~~~~~
**5. Long absence, consolidated (U19-05).** The party is away for eight weeks. The town is reviewed weekly, water stays at rating 2, morale starts at 4. A pump project has a tracker of 4, two-week intervals and two kinds of prerequisite. *To do the work* (digging the well, laying pipe, building the pump house) it needs the crew, tools, pipe and timber, and all of these are on hand and paid for. *To be completed* it also needs the pump, which has been ordered. The party's household holds 300 rations and uses 5 a day.
~~~~~~

Original text (verbatim):

~~~~~~
**5. Long absence, consolidated (U19-05).** The party is away for eight weeks. The town is reviewed weekly, water stays at rating 2, morale starts at 4. A pump project has a tracker of 4, two-week intervals and the prerequisite "pump delivered". The party's household holds 300 rations and uses 5 a day.
~~~~~~

## Entry 23: Validation/Release Acceptance/U19 Evidence/Implementation and Verification.md, line 102 (clarified)

- Controlling decision: CF-066
- Effect: Clarified
- Approval status at that revision: Self-verification evidence, not a rule
- SHA-256 of the original: `fc9b1f01bfa77483d377802bf024670b469f70578cc0914ea5316faf265bdd0f`
- Active replacement (verbatim):

~~~~~~
- Four intervals passed. In each one the crew really did preparatory work, with its labor, costs and materials met, so each counts and has its check: success +1, failure 0, strong +1, exceptional +2: 4 of 4. The pump never came. The tracker is full but a completion prerequisite is missing, so the project waits, is not complete, and water stays at 2. No further check is made ([Faction projects](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md#faction-projects-u18-07)).
~~~~~~

Original text (verbatim):

~~~~~~
- Four intervals passed, so four checks: success +1, failure 0, strong +1, exceptional +2: 4 of 4. The pump never came, so the project is blocked, not complete, and water stays at 2.
~~~~~~
