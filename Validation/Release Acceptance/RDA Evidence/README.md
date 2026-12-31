# RDA Evidence: Resource Depletion and Availability

Desk verification of [Resource Depletion and Availability](../../../Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md) (decision CF-048). **These checks are self-verification by the implementing agent; they are not independent verification, a playtest or calibration.** Atlas's targeted independent verification of `c4306a7`, as reported by the owner, is recorded in [verification section 27](../ORGANIZATIONAL-INTEGRATION-VERIFICATION.md#27-atlass-targeted-verification-of-c4306a7-cf-050). The checks execute a reference implementation of the written procedure (the script is not kept in the repository), so they confirm that the text is internally consistent and computable, the arithmetic is right and boundaries behave as written. They do not show that the numerical values are balanced, which is why every value remains an open owner decision.

Result: 39 of 39 checks pass (rerun after the owner decisions of 2026-12-23 14:24Z, CF-049; the first run of 26 checks tested the pre-decision draft).

| ID | Check | Result | Detail |
|---|---|---|---|
| D-01 | Every stage and every roll value: drop exactly on 1-2, otherwise unchanged | Pass | D4: 2/4 drop; D6: 2/6 drop; D8: 2/8 drop; D10: 2/10 drop; D12: 2/12 drop |
| D-02 | D4 depletion yields stage 0; D4 roll 3 or 4 leaves D4 | Pass |  |
| D-03 | Threshold 1-2: probabilities 1/6,1/5,1/4,1/3,1/2; expected checks 6,5,4,3,2; total 20 from D12 | Pass | sd 8.37 |
| D-04 | Exact lifetime distribution (discrete): check 11 is the first check by which at least 10% of pools are exhausted (cumulative 13.28%; 9.29% by check 10); check 19 is the first by which at least 50% are (54.64%; 49.65% by check 18); check 31 is the first by which at least 90% are (90.51%; 89.01% by check 30) | Pass |  |
| D-05 | Monte Carlo of the written procedure agrees with the exact mean 20 | Pass | 200000 runs, mean 19.959 |
| D-06 | Alternative thresholds: T=1 gives 40 expected checks, T=3 gives 40/3 | Pass |  |
| D-07a | Carried tally, 3 units/day with S=4: checks 0,1,1,1 and tallies 3,2,1,0 (incomplete units carried, never rounded up) | Pass | [(0, 3), (1, 2), (1, 1), (1, 0)] |
| D-07b | Boundaries: 0 units->0 checks; S-1 units->0 (tally S-1); S units->1; 2S+1->2 (tally 1); 8 units S=4 -> 2 | Pass |  |
| D-07c | Conservation: over any run, checks x S + final tally = total units (no unit created or lost) | Pass |  |
| D-07d | Fuel driver: passengers do not change units (car with 4 people and car with 1 each give 1 unit/day, S=1 -> 1 check) | Pass |  |
| D-08 | Replenishment: below Q, exactly Q, remainder carried, cap reached, leftover kept as separate stock (never lost), at-cap acquisition fully preserved | Pass | 11 cases |
| D-08b | Conservation: acquired + old remainder = Q x stages gained + new remainder + separate stock in every case | Pass |  |
| D-09 | Example 1: D10 roll 7 no change; roll 2 -> D8; +20 (Q=10) -> D12 sep 0; +30 -> D12 with 10 separate stock | Pass |  |
| D-10 | Example 2: tally 3/6/5 -> checks 0,1,1; D8 roll 5 unchanged, roll 1 -> D6; tally 1; forage 15 (Q=10) -> D8 remainder 5 | Pass |  |
| D-11 | Exact + reserve accounts: each expenditure charged once; exact zero cannot be supplied by the die | Pass |  |
| A-01 | Five tables D4,D6,D8,D10,D12 have 4+6+8+10+12 = 40 columns | Pass |  |
| A-02 | Equal D20 bands 1-4,5-8,9-12,13-16,17-20 partition the D20 exactly (4 results, 20% each) | Pass | [4, 4, 4, 4, 4] |
| A-03 | Reference set complete: 5 tables x 8 resource categories; 40 columns each holding 8 percentages = 320 cells | Pass | 320 cells |
| A-04 | Every figure 0-100 and a multiple of 5 | Pass |  |
| A-05 | Within every table and resource, columns never decrease | Pass |  |
| A-06 | Between categories, first and last figures never decrease (a more favourable category is never worse at either end) | Pass |  |
| A-07 | Category 2 table equals the research's illustrative D6 table exactly; fourth column = 30/45/20/15/55/30/25/20 | Pass |  |
| A-08 | All 40 published table rows match the generated reference set (40 of 40 resource rows x 5 tables = 40 rows) | Pass | 1 file checked |
| A-09 | Blank templates exist for all five categories | Pass |  |
| A-10 | Available stock level = normal stock x percentage, rounded once half-up: 40x30%=12; 15x30%=4.5->5; 7x15%=1.05->1; 80x25%=20 | Pass |  |
| A-11 | Refresh: kept before the interval; kept mid-trip even at the interval; refreshed at the interval in preparation; D20 never rerolled; seven-day fallback used | Pass | [False, False, False, False, True] |
| A-12 | At most one routine roll per profile per refresh: a second preparation at the same in-game time rolls nothing | Pass |  |
| A-13 | Real-world session boundaries are not inputs: only in-game time and trip status; elapsed 5 < 14 -> unchanged | Pass |  |
| A-14 | Regional profile plus a settlement override are separate profiles, each refreshed at most once; no override -> regional profile applies | Pass |  |
| A-15 | Stock continuity: Example 5 numbers (normal 80, 50% level 40, held 25 after buying 15; refresh to 25% level 20 -> keep 25, restock 0; refresh to 75% level 60 -> restock up to 35, never above 60) | Pass |  |
| A-16 | Transition needs a recorded cause; ordinary = one step; exceptional larger; bounded to categories 1-5 | Pass |  |
| A-17 | A transition without a recorded cause is rejected | Pass |  |
| A-18 | Every result of every secondary die maps to exactly one column (40 of 40) | Pass |  |
| C-01 | Existing F18C states and price factors unchanged in text | Pass |  |
| C-02 | F17D access outcomes (Obtainable, Conditional, Not obtainable now) still present | Pass |  |
| C-03 | D100/D20 only unless elected; paper only; no grid, hex or software | Pass |  |
| C-04 | Genre neutrality: no setting names or game-specific canon in the module or the tables | Pass |  |
| C-05 | Owner decisions recorded: stock-fraction meaning, no per-item roll, carry-forward tally, 7-day fallback, one-step transition, separate stock, settlement override all present | Pass |  |
| C-06 | No unresolved owner decision remains in the module (no OQ-13..24 pending wording) | Pass |  |

## Depletion longevity (exact fractions, independent checks, no replenishment, start at D12)

| Threshold T | Stage probabilities D12, D10, D8, D6, D4 | Expected checks per stage | Total expected | Std. deviation |
|---|---|---|---|---|
| 1 | 1/12, 1/10, 1/8, 1/6, 1/4 | 12, 10, 8, 6, 4 | 40 | 17.89 |
| **2 (owner-adopted threshold 1 to 2, subject to playtesting; CF-049)** | 1/6, 1/5, 1/4, 1/3, 1/2 | 6, 5, 4, 3, 2 | **20** | 8.37 |
| 3 | 1/4, 3/10, 3/8, 1/2, 3/4 | 4, 10/3, 8/3, 2, 4/3 | 13.33 | 5.16 |

At T = 2 the exact distribution of total lifetime has median 19 checks; check 11 is the discrete tenth-percentile exhaustion point (the first check by which at least 10 percent of pools are exhausted; cumulative exhaustion is about 13.28 percent by check 11 and about 9.29 percent by check 10), and about 9.5 percent of pools last beyond check 31. Survival from D12: after 10 checks 90.7 percent; after 20 checks 40.6 percent; after 30 checks 11.0 percent; after 40 checks 2.4 percent. These figures show the threshold's arithmetic matches the research reference (20) and the spread is wide; they describe the owner-adopted threshold (CF-049, subject to playtesting) and do not establish balance.

## Not verified

Human playtesting; balance and calibration of every numerical value (the depletion threshold, the reference table figures, intervals, restoration quantities, S); the correctness of the reference table figures as a game economy (they are provisional working defaults); paper usability at a real table (the record is a single line per profile and the pool record a single line per pool, judged by inspection only); interaction effects in a full campaign.

## Adjacent category transition analysis — 2026-12-31

**CF-315, read-only mathematical check of the provisional reference tables at `28c08fc1aa3a1ba73e17e15ba6ba9c1c62acd32f`, not a change to those tables or a balance certification.** Enumerated each ordered old/new column pair independently and uniformly for the four adjacent improving category transitions; each column selects all eight resource rows together. In actual play the old column is already known; the conditional chance is the number of new columns lower than that specific old value divided by the new category's die size. Assignment or reweighted distributions are not covered by these probabilities.

| Resource | 1→2 (24) | 2→3 (48) | 3→4 (80) | 4→5 (120) |
|---|---:|---:|---:|---:|
| Food | 2/24 (8.33%) | 6/48 (12.50%) | 7/80 (8.75%) | 7/120 (5.83%) |
| Water | 1/24 (4.17%) | 7/48 (14.58%) | 4/80 (5.00%) | 10/120 (8.33%) |
| Medicine | 1/24 (4.17%) | 6/48 (12.50%) | 6/80 (7.50%) | 4/120 (3.33%) |
| Fuel and power | 1/24 (4.17%) | 3/48 (6.25%) | 3/80 (3.75%) | 1/120 (0.83%) |
| Clothing and textiles | 0/24 (0.00%) | 7/48 (14.58%) | 9/80 (11.25%) | 10/120 (8.33%) |
| Tools | 0/24 (0.00%) | 3/48 (6.25%) | 4/80 (5.00%) | 2/120 (1.67%) |
| Construction materials | 1/24 (4.17%) | 3/48 (6.25%) | 4/80 (5.00%) | 1/120 (0.83%) |
| Ammunition | 1/24 (4.17%) | 6/48 (12.50%) | 3/80 (3.75%) | 1/120 (0.83%) |

Food alone: mean availability percentages by category 10, 29.166666…, 50, 72.5, 90. Largest possible lower result on an improving transition respectively 10, 20, 15, 10 percentage points. From category 3 at food 70%, category 4's exact row is 55, 60, 65, 65, 70, 75, 80, 80, 85, 90, so **4 below, 1 equal, 5 above**. The unconditional chance is 7/80 = 8.75%. For a known old 70%, the conditional chance is 4/10 = 40%. (The ordered columns are explicitly listed to avoid conflating the conditional and unconditional cases.)

Because rows share the same roll, the number of pairs where at least one resource declines is 1→2: 2/24; 2→3: 7/48; 3→4: 9/80; 4→5: 10/120. Do not multiply the resource-specific probabilities as if independent.

**Continuity fixture:** normal food stock 100 abstract units; category 3 column 8 gives 70%; 50 remain after purchases. Category 4 column 1 gives 55% on the improvement transition: the new availability level is 55, not 70. If instead 60 are physically held, the lower 55 level is not a cause to remove 5 units. Actual recorded deliveries, losses and consumption govern stock; a routine refresh can restore toward its level only under RDA 2.5–2.6, never erase holdings or previous purchases, or create unexplained inventory. No extra roll is implied by this check. At the category level all eight resource rows improve in expectation for every adjacent transition; individual variation can be worse. Ordinary transitions require a recorded cause and move one category; availability percent represents normal-stock proportion, not a chance to find food. Current tables intentionally document monotonic endpoints, not non-overlapping ranges. No demonstrated contradiction and no automatic change recommended; if a derived game needs guaranteed monotonic recovery, that is a separately approved table-design choice. Keep one profile and one column, not a second ledger or a compensating roll. Human playtest/calibration remain derived-game work.
