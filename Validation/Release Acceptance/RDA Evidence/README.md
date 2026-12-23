# RDA Evidence: Resource Depletion and Availability

Desk verification of [Resource Depletion and Availability](../../../Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md) (decision CF-048). **Self-verification by the implementing agent; not independent verification, not a playtest, not calibration.** The checks execute a reference implementation of the written procedure (the script is not kept in the repository), so they confirm that the text is internally consistent and computable, the arithmetic is right and boundaries behave as written. They do not show that the numerical values are balanced, which is why every value remains an open owner decision.

Result: 26 of 26 checks pass.

| ID | Check | Result | Detail |
|---|---|---|---|
| D-01 | Every stage and every roll value: drop exactly on 1..T, otherwise unchanged (T=2) | Pass | D4: rolls 1-2 drop to depleted; 2/4; D6: rolls 1-2 drop to D4; 2/6; D8: rolls 1-2 drop to D6; 2/8; D10: rolls 1-2 drop to D8; 2/10; D12: rolls 1-2 drop to D10; 2/12 |
| D-02 | D4 depletion yields stage 0 (exhausted); stage 0 is never checked or lowered | Pass | D4 roll 1,2 -> 0; roll 3 stays |
| D-03 | Probabilities 1/6,1/5,1/4,1/3,1/2 and expected checks 6,5,4,3,2; total 20 from D12 | Pass | total 20; sd 8.37 |
| D-04 | Longevity distribution from D12 at T=2 (exact): 10% exhausted by check 11, median 19, 90% by check 31 | Pass | 10th/50th/90th percentile of lifetime = 11/19/31 checks |
| D-05 | Monte Carlo of the written procedure agrees with the exact mean (20) | Pass | 200000 runs, mean 19.959 |
| D-06 | Alternative thresholds for the decision package: T=1 -> 40 checks, T=3 -> 40/3 (13.33) | Pass | T=1: 40; T=2: 20; T=3: 13.33 |
| D-07 | Shared pool checks = ceil(units/S): boundaries 0,1,S,S+1,2S,2S+2 | Pass | [(0, 4, 0), (1, 4, 1), (4, 4, 1), (5, 4, 2), (8, 4, 2), (10, 4, 3), (2, 1, 2), (3, 100, 1)] |
| D-08 | Replenishment boundaries: just under Q, exactly Q, remainder tally, tally carried, cap at stage 5 | Pass | [((0, 9, 0, 10), (0, 9)), ((0, 10, 0, 10), (1, 0)), ((0, 10, 0, 10), (1, 0)), ((3, 15, 0, 10), (4, 5)), ((4, 25, 0, 10), (5, 0)), ((2, 5, 5, 10), (3, 0)), ((5, 100, 0, 10), (5, 0)), ((1, 0, 7, 10), (1, 7))] |
| D-09 | Example 1: D10 roll 7 no change; roll 2 -> D8; +20 at Q=10 -> D12 | Pass |  |
| D-10 | Example 2: 8 consumers S=4 -> 2 checks; D8 rolls 5,1 -> D6; +15 at Q=10 -> D8 tally 5 | Pass |  |
| D-11 | Exact and reserve accounts: each expenditure charged once; zero exact count cannot be supplied by the die; reserve stage unaffected by exact use | Pass |  |
| A-01 | Five tables with D4,D6,D8,D10,D12 have 4+6+8+10+12 = 40 columns | Pass |  |
| A-02 | Illustrative D20 bands 1-4,5-8,9-12,13-16,17-20 partition the D20 exactly (4 results each; 20% per category) | Pass | [4, 4, 4, 4, 4] |
| A-03 | Fixture D6 table: 6 columns x 8 resource categories; a roll of 4 selects the fourth value in every category; every row non-decreasing | Pass | {'food': 30, 'water': 45, 'medicine': 20, 'fuel': 15, 'clothing': 55, 'tools': 30, 'construction materials': 25, 'ammunition': 20} |
| A-04 | Refresh logic: retained before the interval (day 2, 4, 6), retained mid-trip even at the interval (day 7 mid-trip), refreshed at the interval in preparation (day 7), D20 never rerolled | Pass | results [False, False, False, False, True]; later day 16 refresh again after 9 days: True |
| A-05 | At most one routine roll per profile per preparation: second preparation at the same in-game time rolls nothing | Pass |  |
| A-06 | Real-world session boundaries do not alter state: only in-game time and trip status are inputs; elapsed 5 < 14 -> unchanged | Pass |  |
| A-07 | Refresh never removes held stock, never exceeds the new level by restocking, never restocks above level (Example 5: held 25, level 20 -> keep 25, restock 0; held 5, level 20 -> restock 15) | Pass |  |
| A-08 | Transition requires a recorded cause; new category's die selects the column (D8 after a move from category 2 to 3); no D20 | Pass |  |
| A-09 | Every result of every secondary die maps to exactly one column (40 of 40) | Pass |  |
| A-10 | Example 4: D20=7 -> category 2 (D6); D6=4 -> column 4 percentages 30/45/20/15/30/25/20 for food,water,medicine,fuel,tools,construction,ammunition | Pass |  |
| C-01 | Existing F18C states and price factors still present and unmodified in text (x0.75, x1.00, x1.25, x1.50, x2.00, Unavailable) | Pass |  |
| C-02 | F17D codes C, R, Ra, U referenced and untouched (Block 4 availability outcomes present) | Pass |  |
| C-03 | The file requires no dice beyond D100/D20 unless elected; states paper-only, no grid/hex/software | Pass |  |
| C-04 | Genre neutrality: no setting names or game-specific canon in the rules file | Pass |  |
| C-05 | Every unresolved decision (OQ-13..OQ-24) is named in the file and none presented as approved | Pass |  |

## Depletion longevity (exact fractions, independent checks, no replenishment, start at D12)

| Threshold T | Stage probabilities D12, D10, D8, D6, D4 | Expected checks per stage | Total expected | Std. deviation |
|---|---|---|---|---|
| 1 | 1/12, 1/10, 1/8, 1/6, 1/4 | 12, 10, 8, 6, 4 | 40 | 17.89 |
| **2 (proposed standard, not approved)** | 1/6, 1/5, 1/4, 1/3, 1/2 | 6, 5, 4, 3, 2 | **20** | 8.37 |
| 3 | 1/4, 3/10, 3/8, 1/2, 3/4 | 4, 10/3, 8/3, 2, 4/3 | 13.33 | 5.16 |

At T = 2 the exact distribution of total lifetime has median 19 checks; there is a 10 percent chance the pool is exhausted by check 11 and a 10 percent chance it lasts beyond check 31. Survival from D12: after 10 checks 90.7 percent; after 20 checks 40.6 percent; after 30 checks 11.0 percent; after 40 checks 2.4 percent. These figures show the threshold's arithmetic matches the research reference (20) and the spread is wide; they do not approve it.

## Not verified

Human playtesting; balance of any table value; interval, replenishment and scaling values; paper usability at a real table (the record is a single line per profile and the pool record a single line per pool, judged by inspection only); interaction effects in a full campaign.
