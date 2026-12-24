# U18 Owner Decision Package

Consolidated owner decisions for U18 (Settlements, Factions and Followers). Prepared 2026-12-24 under CF-055. **Owner answers (2026-12-24, CF-056): U18-01 A (in place of the recommended B); U18-02 A; U18-03 A, with campaign-configured population-to-labor conversions allowed; U18-04 a1 and b1; U18-05 A; U18-06 A; U18-07 A; U18-08 A. All are implemented; see [Implementation and Verification](Implementation%20and%20Verification.md).** The text below is the package as presented, before implementation. Existing approvals are not re-asked; only genuine open decisions or conflicts appear. Baseline: [README](README.md). Every recommendation keeps D100 primary resolution, existing secondary dice, theater-of-the-mind play, paper-first operation and no mandatory accounting. None adds a die, track, grid or software requirement.

## U18-01: Classification of F23A helper provisions

- **Existing and approval status.** F23A header: owner-approved working procedure (OD-29), playtest required, (P) markers historical. Optional Rules complexity table: all four F23A rows "Proposed ... explicit playtest only". Source Decision Index: OD-29 located as a source record, not an approval verdict (CF-028 accepts located records as evidence, not automatic approvals).
- **Question.** Which classification governs: approved working procedure with provisional numbers, or Proposed?
- **Alternatives.** (A) Treat F23A as an approved working procedure and align the complexity table and (P) markers; all numbers stay provisional pending playtest. (B) Treat the numerical items (command limit, cost ratios, hazard surcharge, standing starts and thresholds) as Proposed and the structure (four kinds, standing as loyalty) as approved. (C) Treat all of F23A as Proposed until playtested.
- **Recommendation.** B.
- **Reasoning and consequences.** B matches the evidence: OD-29's text is located, and the numbers were always provisional; the structure reuses approved F16 standing and approved cooperation rules. No value changes under any option; only labels and table cells.
- **Paper-play and bookkeeping.** None.

## U18-02: Settlement identity, scale and organization

- **Existing.** F22 settlement record fields; no scale bands; "no prescribed political system"; Optional Rules modes Standard to Simulation.
- **Question.** Should the Foundation define settlement scale categories?
- **Alternatives.** (A) None: scale is the declared population and a GM label. (B) Optional four descriptive bands with no mechanical effect. (C) Mechanical bands driving capacity or labor.
- **Recommendation.** A.
- **Reasoning.** Capacity already comes from facilities and service units, not size; bands would be a parallel system and need calibration (C) or add decoration (B).
- **Paper-play.** One line on the settlement sheet; nothing new to track.

## U18-03: Population and available labor

- **Existing.** Population changes only on recorded events; labor is eligible workers' actual time, eight active hours per workday, never booked twice (U17, F21/F22D); 40-hour full-time reference; Blackbox household and usable-day figures are archived reference values.
- **Question.** How does a settlement's labor availability get read when workers are not individually named?
- **Alternatives.** (A) Only recorded workers and a GM-declared labor pool in labor-days per interval, no conversion from population. (B) An optional campaign-supplied fraction of population treated as available labor. (C) A fixed Foundation fraction.
- **Recommendation.** A, with B allowed as a campaign configuration the GM records.
- **Reasoning.** A reuses existing rules and invents no value; C would be an uncalibrated number; B is configuration, not a Foundation value.
- **Paper-play.** One number (labor-days available) per review; shared by projects so the existing no-double-booking rule applies.

## U18-04: Settlement condition, continuity and review cadence

- **Existing.** Service ratings 0 to 6 per service, morale 0 to 6 with listed -1/+1 triggers, market state (F18C), availability profile, F24 events. Optional Rules sets review cadence as weekly (reference Signal Lost) or monthly (reference Dead Zone); "no invented Core settlement cadence".
- **Question.** (a) Add a single settlement condition summary? (b) Make the review cadence configurable instead of naming Blackbox profiles?
- **Alternatives.** (a1) No new score; condition is read from existing ratings, morale and records. (a2) A derived summary number. (b1) Cadence is a campaign or GM choice (any interval, event-triggered reviews retained), the two Blackbox cadences moved to the archived reference configuration. (b2) Leave as is.
- **Recommendation.** a1 and b1.
- **Reasoning.** A summary would double-count services and morale. b1 matches approved configurable intervals (CF-049) and removes the remaining Blackbox profile reference without changing a number.
- **Paper-play.** One chosen interval; no new record.

## U18-05: Faction territory and influence

- **Existing.** F23 forbids a global influence score; assets via F17, facilities via F22, standing per audience via F16.
- **Question.** How are territory and influence recorded?
- **Alternatives.** (A) Territory is named places, facilities and access the faction actually holds; influence is the faction's recorded standing with each audience; no new numbers. (B) A scoped influence rating per region. (C) A territory map or control procedure.
- **Recommendation.** A.
- **Reasoning.** B duplicates standing; C needs grids or hexes, which are excluded.
- **Paper-play.** The faction sheet lists places, assets, audiences and standing.

## U18-06: Faction-to-faction standing

- **Existing.** Standing (-10 to +10, per named audience, events of 1, 2 or 3, extreme optional once) between characters and audiences; F23 relationships "recorded as standing toward a named audience".
- **Question.** May a faction hold standing toward another faction, and may a helper's loyalty to a character and to a faction be recorded separately?
- **Alternatives.** (A) Yes, the same scale and event rules; conflicts of loyalty are GM judgment. (B) Qualitative notes only. (C) A new faction relationship scale.
- **Recommendation.** A.
- **Reasoning.** Reuse with no new scale; B loses an approved tool; C is a parallel mechanic.
- **Paper-play.** One line per relationship the GM actually uses.

## U18-07: Faction project resolution

- **Existing.** F23 optional clocks (target steps 4, 6, 8, 12, advance on evidenced milestones, completion needs prerequisites); Universal Progress Tracking (advancement by check or assured routine work, assisted and parallel work, optional danger trackers); CF-051 note stating they are the same sizes and not a second system.
- **Question.** May an uncertain faction project advance by Universal Progress Tracking rules (a lead's D100 check, assured routine work, danger tracker) in addition to evidenced milestones?
- **Alternatives.** (A) Yes: milestones remain valid; uncertain progress and rivals' interference may use the UPT check and danger tracker; routine work with prerequisites met advances +1 per interval without a roll. (B) Milestones only. (C) A new faction action roll.
- **Recommendation.** A.
- **Reasoning.** One framework everywhere; no duplicate tracker; off-screen outcomes keep an ordinary D100 where uncertain. Duration effects are a calibration consideration, as for UPT.
- **Paper-play.** One tracker per project, as now.

## U18-08: Helper versus labor crew boundary

- **Existing.** F23A helpers: individual NPCs, own turns, command limit max(1, floor(PRE/25)), helpers' R02 assistance cap; hired labor in F21/F22D/Agriculture counted in labor-hours and crew limits; UPT parallel work needs declared parallel capacity and no double-booking.
- **Question.** Where does a hired group of workers stop being F23A helpers?
- **Alternatives.** (A) F23A helpers are individually run in scenes; a work crew assigned to a project is labor-hours under F21/F22D and UPT and does not count toward the command limit unless the individual joins a scene. (B) Every hired person counts as a helper. (C) A separate group-unit mechanic.
- **Recommendation.** A.
- **Reasoning.** Keeps the command limit about scene attention, avoids unusable limits for construction or farming crews, and C is outside U18 (mass or unit combat is not authorized).
- **Paper-play.** Crews appear as labor-hours on the project record; named helpers on the character sheet.

## Items that need no decision

- Splits, mergers, dissolution and succession: existing one-step transfer, disputed-asset and U17-22 provisions suffice.
- Helper pay beyond the cost ratios (interval, arrears, termination): set by the F18 contract; breach lowers standing under F23A section 4. No change.
- Provisions of one food and one water ration unit per day use the existing Survival ration units; unchanged.

## Not proposed

U19 world simulation, mass or unit combat, new mechanics beyond the above, new calibration values, mandatory settlement, faction or helper accounting.

## How to answer

Reply by number with the chosen alternative, for example "U18-01 B". Approval implements only the chosen item.
