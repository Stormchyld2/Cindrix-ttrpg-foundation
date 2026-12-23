# Economics and Trade: before-and-after evidence (IS-006, CF-036)

Self-verification by the implementing session. Not independent verification and not human playtesting. Base revision for 'before': Cindrix `90717c0efa1fea640e8b0f03912e2d510fdc0597`. File: `Rules and Mechanics/Economics and Trade.md`.

## Summary

- Line-level wording changes: 9. Relocated ranges: 0 (0 lines archived intact).
- Exact text reconstruction (undo every recorded change, compare with the base revision): **identical**.
- Mechanical equivalence evidence: Wording-only change from profile names to the campaign's selections in the named configuration domains (creation, training capacity, method factor, availability context, local economic condition); Blackbox values kept as labelled reference values and in the archived bundles. No formula, threshold, value or procedure edited. Numeric-token check: 3315 numeric tokens in the base file; the multiset of every number is identical in the rewritten file (so no value, threshold or formula constant changed).
- Distinction: reconstruction shows the original text is recoverable; it is not proof that the rules execute equivalently.

## Classification of each changed provision

Every change is one of: (a) universal mechanic restated without a source-game name, (b) configurable value now attributed to the campaign profile with the Blackbox reference value kept as a labelled reference, (c) game-specific content archived intact, (d) historical provenance kept. Formulas, thresholds, constraints, exceptions and procedures are unchanged in every entry.

## Relocated ranges

## Wording changes (before and after)

### Base line 345

Before:

~~~~
| Lookup | How to read the retained inventory |
~~~~

After:

~~~~
| Lookup (the source game's retained catalogues; a campaign reads its own the same way) | How to read the retained inventory |
~~~~

### Base line 347

Before:

~~~~
| market and disrupted-market profiles | Match the product ID before consulting a listing. The shared retained set has 2,060 products and 2,146 listings (EQ-146 added 2026-12-13, D-P2-01). A second listing or an era-specific market reference does not create a second product. Apply the current era’s access and supply tests separately. |
~~~~

After:

~~~~
| market and disrupted-market profiles | Match the product ID before consulting a listing. The shared retained set has 2,060 products and 2,146 listings (EQ-146 added 2026-12-13, D-P2-01). A second listing or an era-specific market reference does not create a second product. Apply the current availability context's access and supply tests separately. |
~~~~

### Base line 358

Before:

~~~~
2. Apply one profile-behavior procedure below. Write the agreed consideration on each side, including any service obligation. Record actual money, stock, labor due and delivery separately. Close each obligation once. For a failed negotiation with no exchange, leave balances unchanged.
~~~~

After:

~~~~
2. Apply one procedure below, the one matching the local economic condition of the market concerned (functioning, disrupted or barter/labor); the condition belongs to the market, region or transaction, any number of conditions may exist in one setting and period at the same time, and it never fixes a competency budget, training capacity or technology level (Campaign Profiles, independent configuration domains). Write the agreed consideration on each side, including any service obligation. Record actual money, stock, labor due and delivery separately. Close each obligation once. For a failed negotiation with no exchange, leave balances unchanged.
~~~~

### Base line 443

Before:

~~~~
- **Profile behaviors stay distinct where a campaign's profiles differ.** Market profile: dollars, posted prices, restock normally full. Disrupted-market profile: market prices, limits and the F18C procedure are quoted in dollars, while payment may be any accepted currency, goods, services or an agreed combination where the local market accepts it (no universal barter valuation; compensation and starting funds as above); write one market state word per market and category (Surplus, Normal, Limited, Shortage, Critical, Unavailable) on the GM sheet and use its price factor; the category limits of F18C section 3 apply only when the state is Limited or worse. No-market profile: local barter or labor, both sides agreed, no universal valuation; VU is used only where a price is stated.
~~~~

After:

~~~~
- **Local economic conditions stay distinct where a campaign has more than one (they may coexist in one setting and period).** Market profile: dollars, posted prices, restock normally full. Disrupted-market profile: market prices, limits and the F18C procedure are quoted in dollars, while payment may be any accepted currency, goods, services or an agreed combination where the local market accepts it (no universal barter valuation; compensation and starting funds as above); write one market state word per market and category (Surplus, Normal, Limited, Shortage, Critical, Unavailable) on the GM sheet and use its price factor; the category limits of F18C section 3 apply only when the state is Limited or worse. No-market profile: local barter or labor, both sides agreed, no universal valuation; VU is used only where a price is stated.
~~~~

### Base line 588

Before:

~~~~
**Scope.** Disrupted-market profile only. Prices, funds, wages and purchases stay in dollars (cents) as in F18. Disrupted-market profile inherits the market profile daily reference wage table in nominal dollars (F22G 9a, 2026-12-09); the GM's recorded wage for a position overrides it, and no market state, scarcity or crisis factor changes a wage automatically. No-market profile's separate economy (D4/D13), its units and its merchant capacities never apply here. Availability codes and access stay in F17D; seller stock and weekly restock timing stay in F17. This procedure supplies what those documents left open: what a market's supply condition costs, how much a buying group may take, and what a market pays when it buys.
~~~~

After:

~~~~
**Scope.** A market whose local economic condition is disrupted (the source game's Signal Lost profile), whatever the profile, economy or technology around it. Prices, funds, wages and purchases stay in the profile currency (dollars, in cents, in the source game) as in F18. Such a market inherits the daily reference wage table of the functioning-market configuration in nominal dollars (F22G 9a, 2026-12-09); the GM's recorded wage for a position overrides it, and no market state, scarcity or crisis factor changes a wage automatically. The separate economy of a barter, labor or custody market (D4/D13), its units and its merchant capacities never apply here. Availability codes and access stay in F17D; seller stock and weekly restock timing stay in F17. This procedure supplies what those documents left open: what a market's supply condition costs, how much a buying group may take, and what a market pays when it buys.
~~~~

### Base line 1087

Before:

~~~~
These are the approved F18C states (DR-20, 2026-12-09) and apply to disrupted-market profile only; the earlier ×2–5 and ×5–20 ranges are superseded, and ×3 or ×10 are exceptional crisis options (F18C section 2). Market profile and no-market profile use explicit local quotes (F18). Confirm stock, accepted tender, access and agreement before transactions. In disrupted-market profile, currency works only where accepted. In no-market profile, barter, labor and local accounting are defaults; no universal exchange rate. Record both sides of barter.
~~~~

After:

~~~~
These are the approved F18C states (DR-20, 2026-12-09) and apply to markets in a disrupted condition only; the earlier ×2–5 and ×5–20 ranges are superseded, and ×3 or ×10 are exceptional crisis options (F18C section 2). Market profile and no-market profile use explicit local quotes (F18). Confirm stock, accepted tender, access and agreement before transactions. In disrupted-market profile, currency works only where accepted. In no-market profile, barter, labor and local accounting are defaults; no universal exchange rate. Record both sides of barter.
~~~~

### Base line 394

Before:

~~~~
Reference fixture only: 3 units at 400 cents each cost 1,200 cents; 2,000 cents becomes 800 cents. Existing fictional-product catalogue price tiers are not researched retail prices. Disrupted-market profile scarcity pricing follows the dollar-only market procedure in [F18C] (#f18c-signal-lost-market-procedure-and-gm-worksheet) (Proposed): market states Surplus ×0.75, Normal ×1.00, Limited ×1.25, Shortage ×1.50, Critical ×2.00, Unavailable = no ordinary purchase, set by events and never by the calendar; ×3 and ×10 are exceptional crisis pricing options only. Category purchase and rationing limits and the merchant rate are in F18C sections 3 and 4. F36 economic calibration remains pending.
~~~~

After:

~~~~
Reference fixture only: 3 units at 400 cents each cost 1,200 cents; 2,000 cents becomes 800 cents. Existing fictional-product catalogue price tiers are not researched retail prices. Disrupted-market profile scarcity pricing follows the dollar-only market procedure in [F18C] (#f18c-disrupted-market-profile-market-procedure-and-gm-worksheet) (Proposed): market states Surplus ×0.75, Normal ×1.00, Limited ×1.25, Shortage ×1.50, Critical ×2.00, Unavailable = no ordinary purchase, set by events and never by the calendar; ×3 and ×10 are exceptional crisis pricing options only. Category purchase and rationing limits and the merchant rate are in F18C sections 3 and 4. F36 economic calibration remains pending.
~~~~

### Base line 421

Before:

~~~~
Market profile supports resale marketplaces, disrupted-market profile restricted markets, no-market profile local trade/barter boards. Sellers specify owned items, quantities and asking price or desired exchange; buyers may accept, negotiate or counteroffer using currency, goods or combinations where canonical era and local market rules permit. Validate ownership, available stock, accepted currency, funds, access and consent before atomic F17/F18 settlement. No universal barter valuation, auction subsystem or new money pool. GM authorizes campaign settlement. Market profile listings follow [the procedure below] (#core-resale-listings-author-approved-2026-12-14-d-p4-02). Market profile jobs pay conventional currency (cash/direct deposit); disrupted-market profile currency, goods, services or combinations; no-market profile locally accepted currency, goods, services or barter. GM sets compensation from established era/location economy; no new fixed reward amounts. Use F11 time, F17 inventory and F18 money rules once. Paper play uses the same agreed exchange without software. See F26.
~~~~

After:

~~~~
Market profile supports resale marketplaces, disrupted-market profile restricted markets, no-market profile local trade/barter boards. Sellers specify owned items, quantities and asking price or desired exchange; buyers may accept, negotiate or counteroffer using currency, goods or combinations where canonical era and local market rules permit. Validate ownership, available stock, accepted currency, funds, access and consent before atomic F17/F18 settlement. No universal barter valuation, auction subsystem or new money pool. GM authorizes campaign settlement. Market profile listings follow [the procedure below] (#market-profile-resale-listings-author-approved-2026-12-14-d-p4-02). Market profile jobs pay conventional currency (cash/direct deposit); disrupted-market profile currency, goods, services or combinations; no-market profile locally accepted currency, goods, services or barter. GM sets compensation from established era/location economy; no new fixed reward amounts. Use F11 time, F17 inventory and F18 money rules once. Paper play uses the same agreed exchange without software. See F26.
~~~~

### Base line 519

Before:

~~~~
- **disrupted-market and no-market profiles.** There is no automatic grant and no fixed lifestyle cost. For disrupted-market profile the daily reference wage table of F22G 9a applies in nominal dollars (the GM's recorded wage overrides it), and prices use the market states and price factors in [F18C] (#f18c-signal-lost-market-procedure-and-gm-worksheet) on a local reference (dollars only); run no-market profile on barter and local accounting with the days-of-food comparison in the restated §7.2 rule. Characters begin with assigned housing or shelter and no routine household expense tracking (Block 2, F22G 16).
~~~~

After:

~~~~
- **disrupted-market and no-market profiles.** There is no automatic grant and no fixed lifestyle cost. For disrupted-market profile the daily reference wage table of F22G 9a applies in nominal dollars (the GM's recorded wage overrides it), and prices use the market states and price factors in [F18C] (#f18c-disrupted-market-profile-market-procedure-and-gm-worksheet) on a local reference (dollars only); run no-market profile on barter and local accounting with the days-of-food comparison in the restated §7.2 rule. Characters begin with assigned housing or shelter and no routine household expense tracking (Block 2, F22G 16).
~~~~
