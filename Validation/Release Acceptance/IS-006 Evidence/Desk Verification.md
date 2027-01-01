# IS-006 desk verification (CF-044)

Desk verification by the implementing session on 2026-12-23, against Cindrix main at the revision stated in the verification report. It is **not** human playtesting and **not** independent verification (Atlas pending). The calculations are executed (not text comparisons): the formulas were encoded from the cited active rule text, run on the inputs below and compared with the rules' own stated examples, or with hand-derived expected values. Fixture campaigns are test inputs only; they are not Foundation content and supply no default.

## Scenario A: single-profile fantasy campaign (fixture)

One profile, one availability context, own currency (crowns), personal competency budget 12, training slot base 3, occupational scheme primary 100, guild-method construction factor 0.80, hand-method 1.00. Executed: competency purchases (cost c x [M(L) - M(O)], M(L) = 2^(L-1)), CDR = sum 100 x c x (2^L - 1), slots = base + extra slots from the CDR table, construction hours = baseline x method factor x site factor rounded once, ladder scale and crew, elapsed days = hours / (crew x 8), reference rent = value x (1/service life + owner return) + upkeep, purchase from funds in the profile currency. No Blackbox archive file was read by any step.

## Scenario B: simultaneous functioning, disrupted and barter economies in one setting (fixture)

Three markets of one setting and period: functioning (price quote), disrupted (F18C state Shortage x1.50; sale at 75% of the state price times an existing F18C section 4 condition multiplier, here Good 0.85, so 0.75 x 60 x 0.85 = 38.25 rounded once to 38; an earlier version of this fixture used 0.8, which is not an authorized multiplier, and was corrected) and barter (labor valued by level and hours, stock swap conserved). The same character (budget 12, base 3) trades in all three; no creation budget, capacity or technology value changed with the market (independence rule, Campaign Profiles). Executed: prices, sale value and labor valuation. Procedural trace only (no formula): the stock swap conserves total stock and a refused restricted-code purchase leaves balances unchanged.

## Scenario C: Blackbox configuration restored

The values of the [Blackbox configuration bundles](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Blackbox%20Configuration%20Bundles.md) were selected per domain and the rules' own worked examples recomputed: allocation schemes, creation examples B and C, the 18,400-CDR queue example, the 14 facility hour rows (28 values), family-house scale, crew and elapsed days for the three construction methods, the reference rent example, and blended crew wages. The 416 profile slots cited in active rules all have archived original values (285 table rows and 131 prices); the archived availability cells are 131 three-code and 17 two-code records, the latter under headers naming Signal Lost and Dead Zone (so codes are read against the contexts the header names).

## Results (54 checks, all passed)

**Counting method (corrected 2026-12-23).** The script counted 54 checks: 43 executed computation or trace checks and 11 text-anchor checks (each confirms that a constant used by the computations appears in the active rule text; they are source checks, not calculations). The first version of this document listed only the 43 rows printed before the text-anchor step, while the summary line counted all 54; that is the source of the 54 versus 43 discrepancy. All 54 rows are listed below.

| Result | Check | Computed | Expected / note |
|---|---|---|---|
| PASS | C1 Core scheme totals 100 | 100 | 100 |
| PASS | C1 Core primary distribution = primary share | 100 | 100 |
| PASS | C1 SL scheme totals 100 | 100 | 100 |
| PASS | C1 SL primary distribution = primary share | 80 | 80 |
| PASS | C1 DZ scheme totals 100 | 100 | 100 |
| PASS | C1 DZ primary distribution = primary share | 60 | 60 |
| PASS | C2 example B costs | [2, 2, 6] | [2, 2, 6] |
| PASS | C2 example B total <= budget 10 | 10 | 10 |
| PASS | C2 example B CDR | 1400 | 1400 |
| PASS | C2 example B capacity (Core base 2, +0) | 2 | 2 |
| PASS | C2 example C CDR25000 Core | 4 | 4 |
| PASS | C2 example C CDR25000 Dead Zone | 6 | 6 |
| PASS | C2 example C CDR24999 extra | 1 | 1 |
| PASS | C2 MC-06 queue 18400 CDR Core slots | 3 | 3 |
| PASS | C2 upgrade: c3 II->III costs 6, adds 1200 CDR | (6, 1200) | (6, 1200) |
| PASS | C3 14 facilities: base x factor = archived Core and Signal Lost hours (28 values) | True | True |
| PASS | C3 family house Core: scale/crew | (7, 6) | (7, 6) |
| PASS | C3 family house Core: elapsed days to 0.1 | 17.1 | 17.1 |
| PASS | C3 family house SL: scale/crew | (8, 8) | (8, 8) |
| PASS | C3 family house SL: elapsed days to 0.1 | 21.9 | 21.9 |
| PASS | C3 family house DZ: scale/crew | (8, 8) | (8, 8) |
| PASS | C3 family house DZ: elapsed days to 0.1 | 31.3 | 31.3 ; exact ratio 31.25 shown half-up to one decimal under the CF-045 convention; the exact figure 31.25 is kept |
| PASS | C4 rent family house 1525 VU, life 40, return 2% | 68.625 | 68.625 |
| PASS | C4 blended crew wage per worker-day, levels 1-5 (15% lead, 35% one level below with level I floor, 50% level 2) | [2.5, 2.65, 3.3, 4.45, 6.1] | [2.5, 2.65, 3.3, 4.45, 6.1] |
| PASS | A1 single profile: scheme sums 100 | 100 | 100 |
| PASS | A2 purchases cost | 8 | 8 |
| PASS | A2 within budget 12 | True | True |
| PASS | A2 CDR | 1300 | 1300 |
| PASS | A2 slots (base 3 + extra 0) | 3 | 3 |
| PASS | A3 small dwelling guild method 800x0.80 | 640 | 640 |
| PASS | A3 scale/crew | (7, 6) | (7, 6) |
| PASS | A3 elapsed days | 13.33 | 13.33 |
| PASS | A3 hand method, difficult site 1.25 | 1000 | 1000 |
| PASS | A4 rent: value 1000, timber life 40, return 2%, upkeep 0 | 45.0 | 45.0 |
| PASS | A5 buy 3 at 40 from 500 (one context, code C) | 380 | 380 |
| PASS | A6 code R refuses transfer: balance unchanged | 500 | 500 |
| PASS | B1 functioning market price | 40 | 40 |
| PASS | B1 disrupted market (Shortage x1.50) price | 60 | 60 |
| PASS | B2 sale in disrupted market: 75% x state price 60 x condition Good 0.85 (F18C section 4: New 1.00, Good 0.85, Fair 0.65, Poor 0.40, Damaged but Repairable 0.20), exactly 38.25 rounded once | 38 | 38 |
| PASS | B3 barter market: 6 hours level III at 5/day | 3.75 | 3.75 |
| PASS | B3 quarter rounding no-op | 3.75 | 3.75 |
| PASS | B4 barter swap conserves stock | 10 | 10 |
| PASS | B5 independence: budget/capacity do not change across markets | (12, 3) | (12, 3) |
| PASS | TEXT Construction.md: \| 7 \| 1,200 \| 6 \| V \| | True | True |
| PASS | TEXT Construction.md: \| 8 \| 3,000 \| 8 \| V \| | True | True |
| PASS | TEXT Construction.md: \| 9 \| 8,000 \| 12 | True | True |
| PASS | TEXT Advancement and Training.md: \| 10000 \| 1 \| | True | True |
| PASS | TEXT Advancement and Training.md: \| 25000 \| 2 \| | True | True |
| PASS | TEXT Character Creation.md: M(L)=2^(L-1) | True | True |
| PASS | TEXT Character Creation.md: CDR=sum(100×c×(2^L−1)) | True | True |
| PASS | TEXT Economics and Trade.md: \| Shortage \| ×1.50 \| | True | True |
| PASS | TEXT Economics and Trade.md: \| Normal \| ×1.00 \| | True | True |
| PASS | TEXT Economics and Trade.md: 75%** of the current state price, times  | True | True |
| PASS | TEXT Property and Facilities.md: timber frame 40 years | True | True |

## Observations and limits

- Dead Zone family-house elapsed days: the exact ratio 2,000 / (8 x 8) is 31.25, now displayed as 31.3 to one decimal under the Foundation-wide rounding convention (CF-045); the exact figure is kept and the rules' tables were reconciled.
- The check covers the formulas named above, not every rule. It does not test balance, play experience or the prose of procedures; those need human playtesting.
- Text reconstruction (earlier evidence) shows the originals are recoverable; this document is the separate computation evidence. The Blackbox rent example and wage blends were recomputed; the stated family-house crew value 1,525 VU was not recomputed.
- Script and inputs: the check script is not stored in the repository; the results above are the record. Any reviewer can recompute each row from the cited formulas.
