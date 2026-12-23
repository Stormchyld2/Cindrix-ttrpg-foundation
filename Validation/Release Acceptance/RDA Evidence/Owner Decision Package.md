# RDA Owner Decision Package

One consolidated package for [Resource Depletion and Availability](../../../Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md). **Status: all twelve decisions were resolved by the owner on 2026-12-23 14:24Z (CF-049); the resolutions are in the Decision Register and are implemented in the module. This document is kept as the record of the questions, alternatives and recommendations as they were presented.** Where the owner's decision differs from the recommendation below (OQ-14 and OQ-15 as recommended; OQ-13 stock fraction only, no probability option; OQ-18 separate stock instead of losing excess; OQ-19 carried tally instead of ceiling; OQ-20 seven-day optional fallback; OQ-22 one step with larger exceptional changes; OQ-23 and OQ-24 a populated reference set plus blank templates) the decision governs. Each item gave the question, the existing Foundation provisions, alternatives, a recommendation and reasoning including paper-play consequences. Registered as OQ-13 to OQ-24.

## OQ-13. What does an availability percentage mean?
- **Existing provisions.** F17D codes say whether a buyer may obtain an item; F17 says what a seller holds; F18C limits what a group may buy per week. None expresses a regional share.
- **Alternatives.** (a) Fraction of normal stock a seller holds. (b) Probability that a sought item is present. (c) A purchase restriction (fraction of what the buyer wants that may be bought). (d) Stock fraction as primary with an optional presence probability for unusual items.
- **Recommendation.** (d), with (a) as the only mandatory reading.
- **Reasoning.** (a) needs no roll at the table and suits tracked stock; (b) forces rolls per item and invites rerolling, which the owner direction prohibits; (c) duplicates F18C limits. Paper play: the GM multiplies a normal stock list once per refresh and writes the result down.

## OQ-14. D20 severity boundaries and weighting
- **Existing.** None. F18C derives its states from a route and local-supply table, with no dice.
- **Alternatives.** Equal bands (4 results each); bell-weighted (wider middle); skewed toward favourable.
- **Recommendation.** Equal bands as the Foundation illustration, each game may reweight and records it.
- **Reasoning.** Equal bands are verified to partition the D20 exactly; any other weighting encodes a setting's economy. GM assignment already covers cases where chance is inappropriate.

## OQ-15. Profile scope: region or settlement
- **Existing.** F18C states belong to one market and one category; F24 records are per region.
- **Alternatives.** Region only; settlement only; region default with settlement profiles where circumstances differ.
- **Recommendation.** Region default, settlement profile where circumstances materially differ, one roll per profile.
- **Reasoning.** Fewest rolls and records; matches F24. The multi-location single-roll question the research left open is answered by one roll per profile, never one roll across profiles.

## OQ-16. Final depletion threshold
- **Existing.** None.
- **Alternatives.** T = 1 (expected 40 checks from D12, sd 17.9), T = 2 (20, sd 8.4), T = 3 (13.3, sd 5.2). Per-stage evidence in the RDA Evidence README.
- **Recommendation.** T = 2. (Adopted by the owner, subject to playtesting; CF-049.)
- **Reasoning.** Gives the research's reference lifetime and keeps stage durations in a usable ratio (6 to 2 checks); T = 1 outlasts most campaigns, T = 3 depletes quickly. The spread is wide (10 percent exhausted by check 11), which suits uncertain reserves. Requires playtesting.

## OQ-17. Resource-specific consumption intervals
- **Existing.** F20 counts food and water in days; F11 owns the clock; Inventory counts uses.
- **Alternatives.** Foundation sets defaults per resource type; game declares each interval; Foundation provides non-binding examples only.
- **Recommendation.** Game declares each interval; examples only.
- **Reasoning.** Intervals depend on pacing and genre. A default would become de facto canon.

## OQ-18. Replenishment conversions
- **Existing.** F20A ration-equivalent lookups convert packaged food to ration units; F17 purchases count units.
- **Alternatives.** Fixed fraction per acquisition; restoration quantity Q per stage per resource (as drafted); full restoration on any resupply.
- **Recommendation.** Q per resource, remainder tally carried, no tally at the cap.
- **Reasoning.** Ties restoration to supplies actually acquired, as directed, and uses one subtraction. Q equals what a game considers one stage of that supply.

## OQ-19. Shared-pool consumption scaling
- **Existing.** F20 divides stock by people.
- **Alternatives.** One check per interval regardless of group; ceil(consumer units ÷ S) checks (as drafted); widen the threshold with group size.
- **Recommendation.** Checks = ceil(units ÷ S), S declared per resource, with S = 4 as a suggested starting point to calibrate.
- **Reasoning.** One check ignores group size, widening the threshold changes probabilities and breaks the verified table. The ceiling keeps one division per interval.

## OQ-20. Refresh interval defaults
- **Existing.** Block 4 states a seven-day restock as a GM note.
- **Alternatives.** Foundation gives defaults by place type (the research's ranges: major centre 1 to 3 days, town 3 to 7, rural 7 to 14, remote 14 to 30); game declares; one universal default.
- **Recommendation.** Game declares per profile; the research ranges stay illustrative; seven days remains the fallback only for games that adopt this file and declare nothing.
- **Reasoning.** Preserves the existing weekly convention without making the ranges law.

## OQ-21. Relation of a profile to F18C market states
- **Existing.** F18C: route × local supply gives six states with price factors and limits.
- **Alternatives.** Independent (a game uses one or the other); profile category informs the F18C local-supply answer; profile replaces F18C for games that adopt it.
- **Recommendation.** Independent by default, optional mapping a game may declare; never both penalties for one shortage.
- **Reasoning.** Preserves approved F18C unchanged and avoids duplicate modifiers.

## OQ-22. Persistent transition triggers and step size
- **Existing.** F24 events change regional indicators; F18C states change only with events.
- **Alternatives.** GM declares on a recorded cause (as drafted); one category step per qualifying cause; tie to F24 indicator thresholds.
- **Recommendation.** Recorded cause, one step per qualifying cause, F24 indicator changes citable as cause.
- **Reasoning.** Simple, causal, no clock. Step size prevents jumps.

## OQ-23. Table values and resource categories
- **Existing.** F17 and F18C categories (food and water, medical, fuel and power, durable equipment, vehicles, allocations) exist for limits.
- **Alternatives.** Foundation ships no values; ships one illustrative table; ships a calibrated set.
- **Recommendation.** No values in the Foundation; each game authors its 40 columns; the F18C category list is a convenient starting vocabulary.
- **Reasoning.** Calibration needs a setting and playtests (obligation preserved).

## OQ-24. Calibrated reference table or empty structure
- **Recommendation.** Empty structure; the Foundation's fixture stays in worked examples marked not-a-default.
- **Reasoning.** Same as OQ-23; this closes any ambiguity about shipped defaults.
