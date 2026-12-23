# IS-006 desk verification (CF-044)

Desk verification by the implementing session on 2026-12-23, against Cindrix main at the revision stated in the verification report. It is **not** human playtesting and **not** independent verification (Atlas pending). The calculations are executed (not text comparisons): the formulas were encoded from the cited active rule text, run on the inputs below and compared with the rules' own stated examples, or with hand-derived expected values. Fixture campaigns are test inputs only; they are not Foundation content and supply no default.

## Scenario A: single-profile fantasy campaign (fixture)

One profile, one availability context, own currency (crowns), personal competency budget 12, training slot base 3, occupational scheme primary 100, guild-method construction factor 0.80, hand-method 1.00. Executed: competency purchases (cost c x [M(L) - M(O)], M(L) = 2^(L-1)), CDR = sum 100 x c x (2^L - 1), slots = base + extra slots from the CDR table, construction hours = baseline x method factor x site factor rounded once, ladder scale and crew, elapsed days = hours / (crew x 8), reference rent = value x (1/service life + owner return) + upkeep, purchase from funds in the profile currency. No Blackbox archive file was read by any step.

## Scenario B: simultaneous functioning, disrupted and barter economies in one setting (fixture)

Three markets of one setting and period: functioning (price quote), disrupted (F18C state Shortage x1.50; sale at 75% of the state price times condition) and barter (labor valued by level and hours, stock swap conserved). The same character (budget 12, base 3) trades in all three; no creation budget, capacity or technology value changed with the market (independence rule, Campaign Profiles). Executed: prices, sale value and labor valuation. Procedural trace only (no formula): the stock swap conserves total stock and a refused restricted-code purchase leaves balances unchanged.

## Scenario C: Blackbox configuration restored

The values of the [Blackbox configuration bundles](../../../Archive/Blackbox%20Reference/Configuration/Blackbox%20Configuration%20Bundles.md) were selected per domain and the rules' own worked examples recomputed: allocation schemes, creation examples B and C, the 18,400-CDR queue example, the 14 facility hour rows (28 values), family-house scale, crew and elapsed days for the three construction methods, the reference rent example, and blended crew wages. The 416 profile slots cited in active rules all have archived original values (285 table rows and 131 prices); the archived availability cells are 131 three-code and 17 two-code records, the latter under headers naming Signal Lost and Dead Zone (so codes are read against the contexts the header names).

## Results (43 checks, all passed)

| Result | Check | Computed | Expected / note |
|---|---|---|---|
| PASS | C1 Core scheme totals 100 | 100 expected 100 |  |
| PASS | C1 Core primary distribution = primary share | 100 expected 100 |  |
| PASS | C1 SL scheme totals 100 | 100 expected 100 |  |
| PASS | C1 SL primary distribution = primary share | 80 expected 80 |  |
| PASS | C1 DZ scheme totals 100 | 100 expected 100 |  |
| PASS | C1 DZ primary distribution = primary share | 60 expected 60 |  |
| PASS | C2 example B costs | [2, 2, 6] expected [2, 2, 6] |  |
| PASS | C2 example B total <= budget 10 | 10 expected 10 |  |
| PASS | C2 example B CDR | 1400 expected 1400 |  |
| PASS | C2 example B capacity (Core base 2, +0) | 2 expected 2 |  |
| PASS | C2 example C CDR25000 Core | 4 expected 4 |  |
| PASS | C2 example C CDR25000 Dead Zone | 6 expected 6 |  |
| PASS | C2 example C CDR24999 extra | 1 expected 1 |  |
| PASS | C2 MC-06 queue 18400 CDR Core slots | 3 expected 3 |  |
| PASS | C2 upgrade: c3 II->III costs 6, adds 1200 CDR | (6, 1200) expected (6, 1200) |  |
| PASS | C3 14 facilities: base x factor = archived Core and Signal Lost hours (28 values) | True expected True |  |
| PASS | C3 family house Core: scale/crew | (7, 6) expected (7, 6) |  |
| PASS | C3 family house Core: elapsed days to 0.1 | 17.1 expected 17.1 |  |
| PASS | C3 family house SL: scale/crew | (8, 8) expected (8, 8) |  |
| PASS | C3 family house SL: elapsed days to 0.1 | 21.9 expected 21.9 |  |
| PASS | C3 family house DZ: scale/crew | (8, 8) expected (8, 8) |  |
| PASS | C3 family house DZ: elapsed days to 0.1 | 31.25 expected 31.25 | stated 31.2; exact ratio 31.25, a pre-existing rounding-convention observation |
| PASS | C4 rent family house 1525 VU, life 40, return 2% | 68.625 expected 68.625 |  |
| PASS | C4 blended crew wage per worker-day, levels 1-5 (15% lead, 35% one level below with level I floor, 50% level 2) | [2.5, 2.65, 3.3, 4.45, 6.1] expected [2.5, 2.65, 3.3, 4.45, 6.1] |  |
| PASS | A1 single profile: scheme sums 100 | 100 expected 100 |  |
| PASS | A2 purchases cost | 8 expected 8 |  |
| PASS | A2 within budget 12 | True expected True |  |
| PASS | A2 CDR | 1300 expected 1300 |  |
| PASS | A2 slots (base 3 + extra 0) | 3 expected 3 |  |
| PASS | A3 small dwelling guild method 800x0.80 | 640 expected 640 |  |
| PASS | A3 scale/crew | (7, 6) expected (7, 6) |  |
| PASS | A3 elapsed days | 13.33 expected 13.33 |  |
| PASS | A3 hand method, difficult site 1.25 | 1000 expected 1000 |  |
| PASS | A4 rent: value 1000, timber life 40, return 2%, upkeep 0 | 45.0 expected 45.0 |  |
| PASS | A5 buy 3 at 40 from 500 (one context, code C) | 380 expected 380 |  |
| PASS | A6 code R refuses transfer: balance unchanged | 500 expected 500 |  |
| PASS | B1 functioning market price | 40 expected 40 |  |
| PASS | B1 disrupted market (Shortage x1.50) price | 60 expected 60 |  |
| PASS | B2 sale in disrupted market: 75% x state price 60 x condition 0.8 | 36 expected 36 |  |
| PASS | B3 barter market: 6 hours level III at 5/day | 3.75 expected 3.75 |  |
| PASS | B3 quarter rounding no-op | 3.75 expected 3.75 |  |
| PASS | B4 barter swap conserves stock | 10 expected 10 |  |
| PASS | B5 independence: budget/capacity do not change across markets | (12, 3) expected (12, 3) |  |

## Observations and limits

- Dead Zone family-house elapsed days: the exact ratio 2,000 / (8 x 8) is 31.25; the rules state 31.2. The rounding convention for exact halves is not stated in the rule text. This is a pre-existing observation, unchanged; it needs an owner statement only if a table requires one.
- The check covers the formulas named above, not every rule. It does not test balance, play experience or the prose of procedures; those need human playtesting.
- Text reconstruction (earlier evidence) shows the originals are recoverable; this document is the separate computation evidence. The Blackbox rent example and wage blends were recomputed; the stated family-house crew value 1,525 VU was not recomputed.
- Script and inputs: the check script is not stored in the repository; the results above are the record. Any reviewer can recompute each row from the cited formulas.
