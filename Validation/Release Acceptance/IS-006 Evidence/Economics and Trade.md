# Economics and Trade: before-and-after evidence (IS-006, CF-036)

Self-verification by the implementing session. Not independent verification and not human playtesting. Base revision for 'before': Cindrix `4da167b2368d8878032d30d93af79648b3652d19`. File: `Rules and Mechanics/Economics and Trade.md`.

## Summary

- Line-level wording changes: 89. Relocated ranges: 0 (0 lines archived intact).
- Exact text reconstruction (undo every recorded change, compare with the base revision): **identical**.
- Mechanical equivalence evidence: Role-name and wording rewrite only: Core, Signal Lost, Dead Zone and BP/SL/DZ become market, disrupted-market and no-market profile roles with a mapping note; era headings become profile-role headings; Cindrix Financial is labelled the reference configuration's fictional lender with the procedure applying to any lender (F18B remains Proposed). Starting funds ($2,500, $1,500, 100 VU), wage ladders, price factors, formulas and rounding are unchanged. The lookup table rows keep catalogue keys as campaign-catalogue keys. Numeric-token check: 3315 numeric tokens in the base file; the multiset of every number is identical in the rewritten file (so no value, threshold or formula constant changed).
- Distinction: reconstruction shows the original text is recoverable; it is not proof that the rules execute equivalently.

## Classification of each changed provision

Every change is one of: (a) universal mechanic restated without a source-game name, (b) configurable value now attributed to the campaign profile with the Blackbox reference value kept as a labelled reference, (c) game-specific content archived intact, (d) historical provenance kept. Formulas, thresholds, constraints, exceptions and procedures are unchanged in every entry.

## Relocated ranges

## Wording changes (before and after)

### Base line 184

Before:

~~~~
The existing Dead Zone configuration provides the following reference values.
~~~~

After:

~~~~
The existing no-market profile configuration provides the following reference values.
~~~~

### Base line 196

Before:

~~~~
Existing Dead Zone reference compensation per eight active labor hours.
~~~~

After:

~~~~
Existing no-market profile reference compensation per eight active labor hours.
~~~~

### Base line 327

Before:

~~~~
Market record ID/location/date/tender/stock/demand/quote/validity/access/parties. Integer smallest currency units, round once; no universal exchange rate. Validate consent/funds/stock/access, atomic transfer; reservation/dispatch/transit/delivery/consumption once, no negatives. Blackbox reference starting grants $2500/$1500/100BVU are setting-specific, one grant; VU quarter steps accounting not currency or extra goods, no dollar conversion or transition grant. Five lifestyles, monthly default income minus one lifestyle minus scheduled debt; routine covered, no duplicate remainder. Dead Zone labor I–V 2/3/5/8/12 VU per eight active hours based on required level, not worker highest; full precision then quarter rounding; separate materials/equipment/facility/transport, no labor added to finished catalogue price. Banking cash/bank owned vs accessible, no third wallet/overdraft/unagreed interest/automatic conversion; transfers not income. F18B proposed financing next monthly cycle, two outstanding suspends new financing, three on agreement discretionary repossession; retain proposal status. Resale reservation one campaign day default, no duplicate listing, social check once if uncertain. F18C approved scarcity factors Surplus .75/Normal1/Limited1.25/Shortage1.5/Critical2/Unavailable no purchase and adjustable 75% buyback baseline. Crisis ×3/10, category limits and thresholds remain provisional; buyback applies condition multiplier, no automatic calendar. DZ RF106 pricingClass water/food/materials/general separate from functional category; factor/100 once, K4 points/VU provisional factor data, no stacked scarcity/season/event, explicit merchant quote no factor, held values unresolved, quarter rounding halves up. No seasonal price modifier. Means0–6 alternative never second wallet. Preserve GM classifications, detailed merchant limits and source configurations; no new economy calibration.
~~~~

After:

~~~~
Market record ID/location/date/tender/stock/demand/quote/validity/access/parties. Integer smallest currency units, round once; no universal exchange rate. Validate consent/funds/stock/access, atomic transfer; reservation/dispatch/transit/delivery/consumption once, no negatives. Blackbox reference starting grants $2500/$1500/100BVU are setting-specific, one grant; VU quarter steps accounting not currency or extra goods, no dollar conversion or transition grant. Five lifestyles, monthly default income minus one lifestyle minus scheduled debt; routine covered, no duplicate remainder. no-market profile labor I–V 2/3/5/8/12 VU per eight active hours based on required level, not worker highest; full precision then quarter rounding; separate materials/equipment/facility/transport, no labor added to finished catalogue price. Banking cash/bank owned vs accessible, no third wallet/overdraft/unagreed interest/automatic conversion; transfers not income. F18B proposed financing next monthly cycle, two outstanding suspends new financing, three on agreement discretionary repossession; retain proposal status. Resale reservation one campaign day default, no duplicate listing, social check once if uncertain. F18C approved scarcity factors Surplus .75/Normal1/Limited1.25/Shortage1.5/Critical2/Unavailable no purchase and adjustable 75% buyback baseline. Crisis ×3/10, category limits and thresholds remain provisional; buyback applies condition multiplier, no automatic calendar. DZ RF106 pricingClass water/food/materials/general separate from functional category; factor/100 once, K4 points/VU provisional factor data, no stacked scarcity/season/event, explicit merchant quote no factor, held values unresolved, quarter rounding halves up. No seasonal price modifier. Means0–6 alternative never second wallet. Preserve GM classifications, detailed merchant limits and source configurations; no new economy calibration.
~~~~

### Base line 339

Before:

~~~~
Original approval and playtest statuses retained. Core, Signal Lost and Dead Zone retain their distinct economic procedures. The later dated rulings control conflicting earlier working defaults. All values are fictional game references. Historical validation notes are provenance, not a claim of completeness.
~~~~

After:

~~~~
Original approval and playtest statuses retained. market profile, disrupted-market and no-market profiles retain their distinct economic procedures. The later dated rulings control conflicting earlier working defaults. All values are fictional game references. Historical validation notes are provenance, not a claim of completeness.
~~~~

### Base line 345

Before:

~~~~
| Core and Signal Lost | Match the product ID before consulting a listing. The shared retained set has 2,060 products and 2,146 listings (EQ-146 added 2026-12-13, D-P2-01). A second listing or an era-specific market reference does not create a second product. Apply the current era’s access and supply tests separately. |
~~~~

After:

~~~~
| market and disrupted-market profiles | Match the product ID before consulting a listing. The shared retained set has 2,060 products and 2,146 listings (EQ-146 added 2026-12-13, D-P2-01). A second listing or an era-specific market reference does not create a second product. Apply the current era’s access and supply tests separately. |
~~~~

### Base line 346

Before:

~~~~
| Dead Zone legacy | Match the inherited ID in [Dead Zone Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Dead%20Zone%20Inventory.md) before consulting the supplier link. Apply the campaign date and local availability. The 450 records and 2,417 links do not establish a seller’s stock or a VU conversion. |
~~~~

After:

~~~~
| no-market profile legacy | Match the inherited ID in [Blackbox reference: Dead Zone Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Dead%20Zone%20Inventory.md) before consulting the supplier link. Apply the campaign date and local availability. The 450 records and 2,417 links do not establish a seller’s stock or a VU conversion. |
~~~~

### Base line 347

Before:

~~~~
| Dead Zone local | Of 176 provisional local identities, 173 have separate price entries. DZ-LOCAL-030, DZ-LOCAL-112 and DZ-LOCAL-147 are aliases. Follow the referenced identity without adding another price or counting stock twice. The 265 local links are separate from legacy links. |
~~~~

After:

~~~~
| no-market profile local | Of 176 provisional local identities, 173 have separate price entries. DZ-LOCAL-030, DZ-LOCAL-112 and DZ-LOCAL-147 are aliases. Follow the referenced identity without adding another price or counting stock twice. The 265 local links are separate from legacy links. |
~~~~

### Base line 349

Before:

~~~~
**Source limits.** The consolidated legacy reference cites Core ccd2f04 and its master cites 041afb6. The pinned comparison used blob 63b82a3. The twenty shared product fields agree in the retained comparison (Migration Register, 38cbd49). This does not settle revision authority. Check disclosure separately for each source. A price or a listing cannot release GM-only information. Leave conflicting visibility flags and held barter values unresolved.
~~~~

After:

~~~~
**Source limits.** The consolidated legacy reference cites market profile ccd2f04 and its master cites 041afb6. The pinned comparison used blob 63b82a3. The twenty shared product fields agree in the retained comparison (Migration Register, 38cbd49). This does not settle revision authority. Check disclosure separately for each source. A price or a listing cannot release GM-only information. Leave conflicting visibility flags and held barter values unresolved.
~~~~

### Base line 359

Before:

~~~~
**Core.** The ordinary posted price and seller terms apply. With $2,500 accessible and a $36.99 purchase from sufficient available cash, combined funds become $2,463.01. The monthly example of $3,800 less $2,600 lifestyle and $300 debt leaves $900 before discretionary purchases. Neither the included home nor a posted purchase is charged twice.
~~~~

After:

~~~~
**market profile.** The ordinary posted price and seller terms apply. With $2,500 accessible and a $36.99 purchase from sufficient available cash, combined funds become $2,463.01. The monthly example of $3,800 less $2,600 lifestyle and $300 debt leaves $900 before discretionary purchases. Neither the included home nor a posted purchase is charged twice.
~~~~

### Base line 361

Before:

~~~~
**Signal Lost.** Quote in dollars. Settle in locally accepted tender under Block 4. Use F18C §§1–4 for one market and category, checking access separately. At Shortage, three members each needing one food ration daily have a seven-day ceiling of 21 rations before previous purchases. If one EQ-077 pack counts against that ceiling, 19.2 remain. With no other purchases and adequate stock, four whole EXP-0017 bags fit (16.556121505 rations). Five exceed the remainder (20.69515188125). Check any separate allocation quota. For four bags at 649 cents × 1.50 the single transaction costs 3,894 cents, not four separately rounded prices. A single bag costs 974 cents. Keep a seven-day line for the group and market. Earlier purchases also constrain resale under §4.
~~~~

After:

~~~~
**disrupted-market profile.** Quote in dollars. Settle in locally accepted tender under Block 4. Use F18C §§1–4 for one market and category, checking access separately. At Shortage, three members each needing one food ration daily have a seven-day ceiling of 21 rations before previous purchases. If one EQ-077 pack counts against that ceiling, 19.2 remain. With no other purchases and adequate stock, four whole EXP-0017 bags fit (16.556121505 rations). Five exceed the remainder (20.69515188125). Check any separate allocation quota. For four bags at 649 cents × 1.50 the single transaction costs 3,894 cents, not four separately rounded prices. A single bag costs 974 cents. Keep a seven-day line for the group and market. Earlier purchases also constrain resale under §4.
~~~~

### Base line 363

Before:

~~~~
**Dead Zone.** Start native characters with the existing 100 VU representation. Do not add the same goods again as spendable value. Check F17B date, actual local supply, exact lot and condition. Use RF-106 only for eligible pricing records. An explicit negotiated quote receives no extra factor. Preserve the status of profile assumptions and negotiated barter holds. A held item has no reference VU value: the parties agree an explicit exchange for that lot, or no trade happens. A pricing class does not change a food or material conversion.
~~~~

After:

~~~~
**no-market profile.** Start native characters with the existing 100 VU representation. Do not add the same goods again as spendable value. Check F17B date, actual local supply, exact lot and condition. Use RF-106 only for eligible pricing records. An explicit negotiated quote receives no extra factor. Preserve the status of profile assumptions and negotiated barter holds. A held item has no reference VU value: the parties agree an explicit exchange for that lot, or no trade happens. A pricing class does not change a food or material conversion.
~~~~

### Base line 367

Before:

~~~~
For the [Dead Zone local references] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Dead%20Zone%20Inventory.md), follow DZ-LOCAL-030 to 131, 112 to 111 and 147 to 035 using the same prefix. Keep the original listing for provenance. Do not create stock or a new price at the alias. Check equipment, pricing and channel review separately. A No in one field never clears a Yes in another. A review flag alone does not determine publication audience. Verify the actual lot and honor all existing audience restrictions before revealing terms.
~~~~

After:

~~~~
For the [Blackbox reference: Dead Zone local references] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Dead%20Zone%20Inventory.md), follow DZ-LOCAL-030 to 131, 112 to 111 and 147 to 035 using the same prefix. Keep the original listing for provenance. Do not create stock or a new price at the alias. Check equipment, pricing and channel review separately. A No in one field never clears a Yes in another. A review flag alone does not determine publication audience. Verify the actual lot and honor all existing audience restrictions before revealing terms.
~~~~

### Base line 378

Before:

~~~~
Market ID, location, date, accepted currencies/units, stock, demand, price quote, validity, access and counterparties. Blackbox Protocol era uses actual local currency (2026 USD for the US baseline); Signal Lost permits mixed currency and exchange where accepted; Dead Zone defaults to local accounting/barter. There is no universal exchange rate. Prices are local explicit quotes, not inferred from era. Standard GM affordability and agreed exchange; Advanced quantities and regional quotes; Simulation production/labor/transport and trends. Currency ownership persists when acceptance disappears.
~~~~

After:

~~~~
Market ID, location, date, accepted currencies/units, stock, demand, price quote, validity, access and counterparties. market profile uses actual local currency (2026 USD for the US baseline); disrupted-market profile permits mixed currency and exchange where accepted; no-market profile defaults to local accounting/barter. There is no universal exchange rate. Prices are local explicit quotes, not inferred from era. Standard GM affordability and agreed exchange; Advanced quantities and regional quotes; Simulation production/labor/transport and trends. Currency ownership persists when acceptance disappears.
~~~~

### Base line 384

Before:

~~~~
**Starting funds by campaign profile (creator decision D1, 2026-12-06).** The profile supplies the total accessible funds. The source game's reference configuration: Blackbox Protocol **$2,500** total accessible funds (above); Signal Lost **$1,500** total accessible funds in the campaign's accepted currency, which the player divides between cash and any usable account the GM's setting allows; Dead Zone **100 VU** (one VU is one standard adult daily food ration; VU rules are in the Dead Zone economy record, D4/D13). Occupational starting kits are never deducted from starting funds in any profile. A character who changes profile (transitional character) receives **no** new starting allowance; they keep what they own, converted only by established in-fiction exchange. **Unspent VU (creator-approved accounting representation, 2026-12-06):** record unspent Dead Zone funds as one number of VU in quarter-VU steps on the finances record. It is an accounting representation of the character's tradeable wealth (goods, tokens and accepted local value), not a physical currency: it is never carried as coins, creates no purchasing power beyond the value it represents, has no dollar conversion, and gives no new allowance when a character changes era. There is no cash and bank split. Spending and receiving follow the D4 rounding rule (round once at the final transaction).
~~~~

After:

~~~~
**Starting funds by campaign profile (creator decision D1, 2026-12-06).** The profile supplies the total accessible funds. The source game's reference configuration: Blackbox Protocol **$2,500** total accessible funds (above); disrupted-market profile **$1,500** total accessible funds in the campaign's accepted currency, which the player divides between cash and any usable account the GM's setting allows; no-market profile **100 VU** (one VU is one standard adult daily food ration; VU rules are in the no-market profile economy record, D4/D13). Occupational starting kits are never deducted from starting funds in any profile. A character who changes profile (transitional character) receives **no** new starting allowance; they keep what they own, converted only by established in-fiction exchange. **Unspent VU (creator-approved accounting representation, 2026-12-06):** record unspent no-market profile funds as one number of VU in quarter-VU steps on the finances record. It is an accounting representation of the character's tradeable wealth (goods, tokens and accepted local value), not a physical currency: it is never carried as coins, creates no purchasing power beyond the value it represents, has no dollar conversion, and gives no new allowance when a character changes era. There is no cash and bank split. Spending and receiving follow the D4 rounding rule (round once at the final transaction).
~~~~

### Base line 386

Before:

~~~~
**Dead Zone labor valuation (creator-approved baselines, 2026-12-06; level mapping, eight-active-hour accounting unit and rounding approved 2026-12-07).** Dead Zone only; Blackbox Protocol and Signal Lost labor stays in dollars. Labor-only baselines in VU per labor day by the competency level (I–V) the work actually requires, not the worker's highest qualification: 2, 3, 5, 8 and 12. A labor day is eight labor hours of active work and is a valuation unit, not an entitlement to work (F11); hours are valued as one-eighth of a day and part-hours are allowed. Pay for one engagement is summed at full precision and rounded once under the D4 quarter-VU rule. Materials, consumables, equipment, facility use and transport are always separate charges, and labor is never added to the price of a finished catalogue item. The baselines are not market-multiplier goods: the GM adjusts them per settlement.
~~~~

After:

~~~~
**no-market profile labor valuation (creator-approved baselines, 2026-12-06; level mapping, eight-active-hour accounting unit and rounding approved 2026-12-07).** no-market profile only; Blackbox Protocol and disrupted-market profile labor stays in dollars. Labor-only baselines in VU per labor day by the competency level (I–V) the work actually requires, not the worker's highest qualification: 2, 3, 5, 8 and 12. A labor day is eight labor hours of active work and is a valuation unit, not an entitlement to work (F11); hours are valued as one-eighth of a day and part-hours are allowed. Pay for one engagement is summed at full precision and rounded once under the D4 quarter-VU rule. Materials, consumables, equipment, facility use and transport are always separate charges, and labor is never added to the price of a finished catalogue item. The baselines are not market-multiplier goods: the GM adjusts them per settlement.
~~~~

### Base line 390

Before:

~~~~
GM adjustments for unusually costly locations, other campaign years, shared households, dependents or financial hardship are **guidance, not mandatory calculations**. Advanced/Simulation may optionally track individual bills, interest, taxes and business activity. Do not create a separate hardship mechanic: apply existing survival, health and psychological consequences only when actual circumstances warrant them. In Signal Lost and Dead Zone, use locally accepted currency, market scarcity, barter, labor and surviving assets as infrastructure changes; there is no automatic replacement $2,500 grant. The existing optional Means 0–6 system remains an **alternative** to cash tracking, never simultaneous for the same character.
~~~~

After:

~~~~
GM adjustments for unusually costly locations, other campaign years, shared households, dependents or financial hardship are **guidance, not mandatory calculations**. Advanced/Simulation may optionally track individual bills, interest, taxes and business activity. Do not create a separate hardship mechanic: apply existing survival, health and psychological consequences only when actual circumstances warrant them. In disrupted-market and no-market profiles, use locally accepted currency, market scarcity, barter, labor and surviving assets as infrastructure changes; there is no automatic replacement $2,500 grant. The existing optional Means 0–6 system remains an **alternative** to cash tracking, never simultaneous for the same character.
~~~~

### Base line 392

Before:

~~~~
Reference fixture only: 3 units at 400 cents each cost 1,200 cents; 2,000 cents becomes 800 cents. Existing fictional-product catalogue price tiers are not researched retail prices. Signal Lost scarcity pricing follows the dollar-only market procedure in [F18C] (#f18c-signal-lost-market-procedure-and-gm-worksheet) (Proposed): market states Surplus ×0.75, Normal ×1.00, Limited ×1.25, Shortage ×1.50, Critical ×2.00, Unavailable = no ordinary purchase, set by events and never by the calendar; ×3 and ×10 are exceptional crisis pricing options only. Category purchase and rationing limits and the merchant rate are in F18C sections 3 and 4. F36 economic calibration remains pending.
~~~~

After:

~~~~
Reference fixture only: 3 units at 400 cents each cost 1,200 cents; 2,000 cents becomes 800 cents. Existing fictional-product catalogue price tiers are not researched retail prices. disrupted-market profile scarcity pricing follows the dollar-only market procedure in [F18C] (#f18c-signal-lost-market-procedure-and-gm-worksheet) (Proposed): market states Surplus ×0.75, Normal ×1.00, Limited ×1.25, Shortage ×1.50, Critical ×2.00, Unavailable = no ordinary purchase, set by events and never by the calendar; ×3 and ×10 are exceptional crisis pricing options only. Category purchase and rationing limits and the merchant rate are in F18C sections 3 and 4. F36 economic calibration remains pending.
~~~~

### Base line 402

Before:

~~~~
Cindrix Financial provides cross-retailer purchase financing as a standard Core cash-economy feature. See [F18B] (#f18b--cindrix-financial-and-purchase-financing) for eligibility, proposed working numerical defaults, monthly expense procedure and era rules. Existing debt-payment totals include financing exactly once; no separate mandatory character-sheet section. Means remains alternative.
~~~~

After:

~~~~
Cindrix Financial provides cross-retailer purchase financing as a standard market profile cash-economy feature. See [F18B] (#f18b--cindrix-financial-and-purchase-financing) for eligibility, proposed working numerical defaults, monthly expense procedure and era rules. Existing debt-payment totals include financing exactly once; no separate mandatory character-sheet section. Means remains alternative.
~~~~

### Base line 405

Before:

~~~~
Standard Core cash accounting uses existing physical cash and bank balance only. Cindrix Financial represents that bank balance as a current account; no new money pool or starting grant. Existing monthly income already functions as direct deposit under F18A; never credit it twice. Deposits move physical cash to bank; withdrawals move bank funds to physical cash; character-to-character bank transfers debit sender and credit recipient within the same campaign atomically, with sender authorization and GM oversight. Debit purchases use bank funds where accepted; cash purchases use physical cash. Recurring lifestyle, debt and financing expenses use existing monthly accounting. Record each actual movement once in transaction history. Validate positive amount, funds, currency, access, consent and recipient; reject unauthorized, duplicate, cross-campaign or insufficient-funds transactions. No automatic currency conversion or negative balances. No new dice checks, savings accounts, interest on deposits, overdrafts, credit cards, banking fees or investment subsystem. Core requires functioning local services; GM controls surviving services in Signal Lost; conventional banking offline by default in Dead Zone. Preserve ownership when funds become inaccessible. Means remains alternative.
~~~~

After:

~~~~
Standard market profile cash accounting uses existing physical cash and bank balance only. Cindrix Financial represents that bank balance as a current account; no new money pool or starting grant. Existing monthly income already functions as direct deposit under F18A; never credit it twice. Deposits move physical cash to bank; withdrawals move bank funds to physical cash; character-to-character bank transfers debit sender and credit recipient within the same campaign atomically, with sender authorization and GM oversight. Debit purchases use bank funds where accepted; cash purchases use physical cash. Recurring lifestyle, debt and financing expenses use existing monthly accounting. Record each actual movement once in transaction history. Validate positive amount, funds, currency, access, consent and recipient; reject unauthorized, duplicate, cross-campaign or insufficient-funds transactions. No automatic currency conversion or negative balances. No new dice checks, savings accounts, interest on deposits, overdrafts, credit cards, banking fees or investment subsystem. market profile requires functioning local services; GM controls surviving services in disrupted-market profile; conventional banking offline by default in no-market profile. Preserve ownership when funds become inaccessible. Means remains alternative.
~~~~

### Base line 419

Before:

~~~~
Core supports resale marketplaces, Signal Lost restricted markets, Dead Zone local trade/barter boards. Sellers specify owned items, quantities and asking price or desired exchange; buyers may accept, negotiate or counteroffer using currency, goods or combinations where canonical era and local market rules permit. Validate ownership, available stock, accepted currency, funds, access and consent before atomic F17/F18 settlement. No universal barter valuation, auction subsystem or new money pool. GM authorizes campaign settlement. Core listings follow [the procedure below] (#core-resale-listings-author-approved-2026-12-14-d-p4-02). Core jobs pay conventional currency (cash/direct deposit); Signal Lost currency, goods, services or combinations; Dead Zone locally accepted currency, goods, services or barter. GM sets compensation from established era/location economy; no new fixed reward amounts. Use F11 time, F17 inventory and F18 money rules once. Paper play uses the same agreed exchange without software. See F26.
~~~~

After:

~~~~
market profile supports resale marketplaces, disrupted-market profile restricted markets, no-market profile local trade/barter boards. Sellers specify owned items, quantities and asking price or desired exchange; buyers may accept, negotiate or counteroffer using currency, goods or combinations where canonical era and local market rules permit. Validate ownership, available stock, accepted currency, funds, access and consent before atomic F17/F18 settlement. No universal barter valuation, auction subsystem or new money pool. GM authorizes campaign settlement. market profile listings follow [the procedure below] (#core-resale-listings-author-approved-2026-12-14-d-p4-02). market profile jobs pay conventional currency (cash/direct deposit); disrupted-market profile currency, goods, services or combinations; no-market profile locally accepted currency, goods, services or barter. GM sets compensation from established era/location economy; no new fixed reward amounts. Use F11 time, F17 inventory and F18 money rules once. Paper play uses the same agreed exchange without software. See F26.
~~~~

### Base line 421

Before:

~~~~
### Core resale listings (author-approved 2026-12-14, D-P4-02)
~~~~

After:

~~~~
### market profile resale listings (author-approved 2026-12-14, D-P4-02)
~~~~

### Base line 423

Before:

~~~~
The default for a character or NPC selling something they own through a Core resale marketplace. It uses the existing prices, availability codes, inventory and money rules; there is no separate market system, listing fee or new resale rate. The GM settles circumstances (who is around, how long it takes, whether a route or meeting is possible) from those rules and the fiction.
~~~~

After:

~~~~
The default for a character or NPC selling something they own through a market profile resale marketplace. It uses the existing prices, availability codes, inventory and money rules; there is no separate market system, listing fee or new resale rate. The GM settles circumstances (who is around, how long it takes, whether a route or meeting is possible) from those rules and the fiction.
~~~~

### Base line 437

Before:

~~~~
- **Buying.** An item at a posted price is bought by paying that price: no roll and no quote bookkeeping. Common (C) items are simply available; Restricted (R) and Rare (Ra) items use the one access step of the availability codes (the licence, credential, contact or seller), recorded once. Routine purchases already covered by a Core lifestyle (F18A section 0) are not tracked; record only exceptional purchases.
~~~~

After:

~~~~
- **Buying.** An item at a posted price is bought by paying that price: no roll and no quote bookkeeping. Common (C) items are simply available; Restricted (R) and Rare (Ra) items use the one access step of the availability codes (the licence, credential, contact or seller), recorded once. Routine purchases already covered by a market profile lifestyle (F18A section 0) are not tracked; record only exceptional purchases.
~~~~

### Base line 439

Before:

~~~~
- **Signal Lost Code R.** In Signal Lost the controlling organization or seller sets the Restricted condition and the GM decides it through existing GM authority from campaign facts; no roll or permission statistic is used. Access, once recorded, holds for that **seller and that item category**; it is not access to every seller or every category. It lasts until the controlling organization changes or revokes the authorization, or an existing rule imposes a narrower restriction (for example the category guardrails for automatic and support weapons in the Availability Codes and Era Access document).
~~~~

After:

~~~~
- **disrupted-market profile Code R.** In disrupted-market profile the controlling organization or seller sets the Restricted condition and the GM decides it through existing GM authority from campaign facts; no roll or permission statistic is used. Access, once recorded, holds for that **seller and that item category**; it is not access to every seller or every category. It lasts until the controlling organization changes or revokes the authorization, or an existing rule imposes a narrower restriction (for example the category guardrails for automatic and support weapons in the Availability Codes and Era Access document).
~~~~

### Base line 440

Before:

~~~~
- **Selling.** The seller states a price or an exchange and the buyer agrees; no auction or appraisal roll. Signal Lost markets buy at 75% of the state price times condition (F18C section 4).
~~~~

After:

~~~~
- **Selling.** The seller states a price or an exchange and the buyer agrees; no auction or appraisal roll. disrupted-market profile markets buy at 75% of the state price times condition (F18C section 4).
~~~~

### Base line 441

Before:

~~~~
- **Eras stay distinct.** Core: dollars, posted prices, restock normally full. Signal Lost: market prices, limits and the F18C procedure are quoted in dollars, while payment may be any accepted currency, goods, services or an agreed combination where the local market accepts it (no universal barter valuation; compensation and starting funds as above); write one market state word per market and category (Surplus, Normal, Limited, Shortage, Critical, Unavailable) on the GM sheet and use its price factor; the category limits of F18C section 3 apply only when the state is Limited or worse. Dead Zone: local barter or labor, both sides agreed, no universal valuation; VU is used only where a price is stated.
~~~~

After:

~~~~
- **Eras stay distinct.** market profile: dollars, posted prices, restock normally full. disrupted-market profile: market prices, limits and the F18C procedure are quoted in dollars, while payment may be any accepted currency, goods, services or an agreed combination where the local market accepts it (no universal barter valuation; compensation and starting funds as above); write one market state word per market and category (Surplus, Normal, Limited, Shortage, Critical, Unavailable) on the GM sheet and use its price factor; the category limits of F18C section 3 apply only when the state is Limited or worse. no-market profile: local barter or labor, both sides agreed, no universal valuation; VU is used only where a price is stated.
~~~~

### Base line 443

Before:

~~~~
- **Dead Zone settlement price (author-approved 2026-12-10: Group 4 A1 and RF-106 P1 to P4; the factor values, the percent reading and the points-to-VU reading stay provisional under DR-04, and the settlement data stays Proposed).** Every priced Dead Zone item has one **pricingClass**: water, food, materials or general. It is the only classification used to choose a settlement factor; the functional `category` field is unchanged and keeps its other uses (nutrition, agricultural reconciliation, retailer inventory, crafting). Test the item as sold, in this order, first match wins: (1) **water**: drinkable water sold by volume; (2) **food**: things people eat or drink, including salt, vinegar and edible oil, plus planting stock, animal feed and hay; (3) **materials**: unworked or bulk wood, metal or fuel stock and bulk mineral filter media, sold by weight, length, board or lot; (4) **general**: everything else, including finished articles, containers, tools, filters, gear, cordage and cloth. A water barrel is a container (general), fishing line is gear (general), seed is food, a small lot of fuel is materials, and a non-edible oil is a separate product. The class is an economic label only: it decides nothing about human consumption, rations, crafting, equipment use or production (seed, feed and hay give no human ration units, and salt has no energy value). **Price.** For an item with a reference price (quote mode conditional reference), the settlement price is the reference VU price times (the settlement's factor for the item's class divided by 100), applied **once**: 10 VU at factor 85 is 8.50 VU and at factor 115 is 11.50 VU. The reference VU price is the established VU price where one exists (food prices and approved anchors are never overwritten); otherwise it is the catalogue base points divided by 4 (K=4). Price each line at full precision, add the lines of a purchase, and **round once at the final transaction** under the D4 quarter-VU rule (halves up). A merchant-quoted item (exceptional or defined-lot GM quote) carries the merchant's price and takes **no** factor, and an item with no pricing record uses its catalogue price. The factor is a standing local price level: never stack a scarcity, seasonal or event multiplier on it, and Signal Lost market states, crisis multipliers, buyback and merchant limits are not used in the Dead Zone. No profile means the catalogue price stands, and Core and Signal Lost prices are untouched.
~~~~

After:

~~~~
- **no-market profile settlement price (author-approved 2026-12-10: Group 4 A1 and RF-106 P1 to P4; the factor values, the percent reading and the points-to-VU reading stay provisional under DR-04, and the settlement data stays Proposed).** Every priced no-market profile item has one **pricingClass**: water, food, materials or general. It is the only classification used to choose a settlement factor; the functional `category` field is unchanged and keeps its other uses (nutrition, agricultural reconciliation, retailer inventory, crafting). Test the item as sold, in this order, first match wins: (1) **water**: drinkable water sold by volume; (2) **food**: things people eat or drink, including salt, vinegar and edible oil, plus planting stock, animal feed and hay; (3) **materials**: unworked or bulk wood, metal or fuel stock and bulk mineral filter media, sold by weight, length, board or lot; (4) **general**: everything else, including finished articles, containers, tools, filters, gear, cordage and cloth. A water barrel is a container (general), fishing line is gear (general), seed is food, a small lot of fuel is materials, and a non-edible oil is a separate product. The class is an economic label only: it decides nothing about human consumption, rations, crafting, equipment use or production (seed, feed and hay give no human ration units, and salt has no energy value). **Price.** For an item with a reference price (quote mode conditional reference), the settlement price is the reference VU price times (the settlement's factor for the item's class divided by 100), applied **once**: 10 VU at factor 85 is 8.50 VU and at factor 115 is 11.50 VU. The reference VU price is the established VU price where one exists (food prices and approved anchors are never overwritten); otherwise it is the catalogue base points divided by 4 (K=4). Price each line at full precision, add the lines of a purchase, and **round once at the final transaction** under the D4 quarter-VU rule (halves up). A merchant-quoted item (exceptional or defined-lot GM quote) carries the merchant's price and takes **no** factor, and an item with no pricing record uses its catalogue price. The factor is a standing local price level: never stack a scarcity, seasonal or event multiplier on it, and disrupted-market profile market states, crisis multipliers, buyback and merchant limits are not used in the no-market profile. No profile means the catalogue price stands, and market and disrupted-market profiles prices are untouched.
~~~~

### Base line 444

Before:

~~~~
- **Dead Zone seasons and prices (author-approved 2026-12-10, Group 4 B1).** There is no seasonal price modifier. Seasons act on availability through the F20A production and stock quarters, and a GM event may create or end a shortage (next bullet), which affects availability only and automatically adds no price multiplier. No seasonal table or seasonal bookkeeping exists.
~~~~

After:

~~~~
- **no-market profile seasons and prices (author-approved 2026-12-10, Group 4 B1).** There is no seasonal price modifier. Seasons act on availability through the F20A production and stock quarters, and a GM event may create or end a shortage (next bullet), which affects availability only and automatically adds no price multiplier. No seasonal table or seasonal bookkeeping exists.
~~~~

### Base line 445

Before:

~~~~
- **Resupply.** A seven-day restock is a GM note, not a calculation: Core restocks, Signal Lost and Dead Zone shortages come from events and persist until an event changes them. Group food and water are counted in days (F20), not as itemized purchases.
~~~~

After:

~~~~
- **Resupply.** A seven-day restock is a GM note, not a calculation: market profile restocks, disrupted-market and no-market profiles shortages come from events and persist until an event changes them. Group food and water are counted in days (F20), not as itemized purchases.
~~~~

### Base line 460

Before:

~~~~
This section is the default Core procedure and overrides any reading below that asks for itemized or recurring bookkeeping. It adds no number: every figure is in sections 1 and 2.
~~~~

After:

~~~~
This section is the default market profile procedure and overrides any reading below that asks for itemized or recurring bookkeeping. It adds no number: every figure is in sections 1 and 2.
~~~~

### Base line 469

Before:

~~~~
Sections 1 to 3 below are the reference behind this model and the optional detail; a table that wants more detail may use them, but nothing here makes the detail mandatory. Housing rent, utilities and the F22G reference rent are not extra expenses for a Core character.
~~~~

After:

~~~~
Sections 1 to 3 below are the reference behind this model and the optional detail; a table that wants more detail may use them, but nothing here makes the detail mandatory. Housing rent, utilities and the F22G reference rent are not extra expenses for a market profile character.
~~~~

### Base line 517

Before:

~~~~
- **Signal Lost and Dead Zone.** There is no automatic grant and no fixed lifestyle cost. For Signal Lost the daily reference wage table of F22G 9a applies in nominal dollars (the GM's recorded wage overrides it), and prices use the market states and price factors in [F18C] (#f18c-signal-lost-market-procedure-and-gm-worksheet) on a local reference (dollars only); run Dead Zone on barter and local accounting with the days-of-food comparison in the restated §7.2 rule. Characters begin with assigned housing or shelter and no routine household expense tracking (Block 2, F22G 16).
~~~~

After:

~~~~
- **disrupted-market and no-market profiles.** There is no automatic grant and no fixed lifestyle cost. For disrupted-market profile the daily reference wage table of F22G 9a applies in nominal dollars (the GM's recorded wage overrides it), and prices use the market states and price factors in [F18C] (#f18c-signal-lost-market-procedure-and-gm-worksheet) on a local reference (dollars only); run no-market profile on barter and local accounting with the days-of-food comparison in the restated §7.2 rule. Characters begin with assigned housing or shelter and no routine household expense tracking (Block 2, F22G 16).
~~~~

### Base line 545

Before:

~~~~
Status: Owner-directed Core financial feature, 2026-12-03. Design direction approved; numerical defaults below are proposed working defaults pending explicit numerical ratification and playtest. No actual banking, payments, or credit scoring. F18 and F18A govern income, lifestyle and money; F17 governs assets and delivery.
~~~~

After:

~~~~
Status: Owner-directed market profile financial feature, 2026-12-03. Design direction approved; numerical defaults below are proposed working defaults pending explicit numerical ratification and playtest. No actual banking, payments, or credit scoring. F18 and F18A govern income, lifestyle and money; F17 governs assets and delivery.
~~~~

### Base line 548

Before:

~~~~
Cindrix Financial is a global leader in banking and finance in the Blackbox universe, providing banking, lending and insurance. Its purchase financing is available across all retailers, irrespective of ownership, where the seller, product and local service are eligible. This is a normal Core cash-economy feature, not a separate advanced banking simulation. Means 0–6 remains an alternative; use GM adjudication rather than a parallel cash loan ledger. No credit score, new skill, real-world integration, compound interest, fees for late payment, or mandatory character-sheet loan section.
~~~~

After:

~~~~
Cindrix Financial is a global leader in banking and finance in the Blackbox universe, providing banking, lending and insurance. Its purchase financing is available across all retailers, irrespective of ownership, where the seller, product and local service are eligible. This is a normal market profile cash-economy feature, not a separate advanced banking simulation. Means 0–6 remains an alternative; use GM adjudication rather than a parallel cash loan ledger. No credit score, new skill, real-world integration, compound interest, fees for late payment, or mandatory character-sheet loan section.
~~~~

### Base line 560

Before:

~~~~
At confirmation atomically validate and record down payment, lender-funded portion, agreement and stock/order reservation using the existing F18 checkout transaction. Transfer ownership/custody only on delivery or collection per F17; cancellation before dispatch unwinds agreement and applicable payments once; later returns/refunds require GM adjudication against agreement and actual amounts. No free wallet cash or duplicate inventory. Core: services normally available subject to local access; Signal Lost: existing obligations persist, GM controls surviving banking, payment and collection service; Dead Zone: conventional financing and automatic collection disabled by default, surviving obligations remain historical records, local credit/barter at GM discretion. No new era grant, no automatic USD/barter conversion.
~~~~

After:

~~~~
At confirmation atomically validate and record down payment, lender-funded portion, agreement and stock/order reservation using the existing F18 checkout transaction. Transfer ownership/custody only on delivery or collection per F17; cancellation before dispatch unwinds agreement and applicable payments once; later returns/refunds require GM adjudication against agreement and actual amounts. No free wallet cash or duplicate inventory. market profile: services normally available subject to local access; disrupted-market profile: existing obligations persist, GM controls surviving banking, payment and collection service; no-market profile: conventional financing and automatic collection disabled by default, surviving obligations remain historical records, local credit/barter at GM discretion. No new era grant, no automatic USD/barter conversion.
~~~~

### Base line 563

Before:

~~~~
A starting asset may be financed under this document only when its category is eligible here and the character has **documented active employment**; occupation selection alone does not establish established income. Down payment comes from the starting funds (never loan-funded). Every limit in sections 2 and 3 applies unchanged. Signal Lost: disabled by default, enabled only by a starting-resource configuration entry (F07.1 7.1.13), and no lender is guaranteed. Dead Zone: disabled by default (section 5). **Real property has no category in this document and cannot be financed** (F22B section 6, RF-95).
~~~~

After:

~~~~
A starting asset may be financed under this document only when its category is eligible here and the character has **documented active employment**; occupation selection alone does not establish established income. Down payment comes from the starting funds (never loan-funded). Every limit in sections 2 and 3 applies unchanged. disrupted-market profile: disabled by default, enabled only by a starting-resource configuration entry (F07.1 7.1.13), and no lender is guaranteed. no-market profile: disabled by default (section 5). **Real property has no category in this document and cannot be financed** (F22B section 6, RF-95).
~~~~

### Base line 582

Before:

~~~~
# F18C Signal Lost market procedure and GM worksheet
~~~~

After:

~~~~
# F18C disrupted-market profile market procedure and GM worksheet
~~~~

### Base line 586

Before:

~~~~
**Scope.** Signal Lost only. Prices, funds, wages and purchases stay in dollars (cents) as in F18. Signal Lost inherits the Core daily reference wage table in nominal dollars (F22G 9a, 2026-12-09); the GM's recorded wage for a position overrides it, and no market state, scarcity or crisis factor changes a wage automatically. Dead Zone's separate economy (D4/D13), its units and its merchant capacities never apply here. Availability codes and access stay in F17D; seller stock and weekly restock timing stay in F17. This procedure supplies what those documents left open: what a market's supply condition costs, how much a buying group may take, and what a market pays when it buys.
~~~~

After:

~~~~
**Scope.** disrupted-market profile only. Prices, funds, wages and purchases stay in dollars (cents) as in F18. disrupted-market profile inherits the market profile daily reference wage table in nominal dollars (F22G 9a, 2026-12-09); the GM's recorded wage for a position overrides it, and no market state, scarcity or crisis factor changes a wage automatically. no-market profile's separate economy (D4/D13), its units and its merchant capacities never apply here. Availability codes and access stay in F17D; seller stock and weekly restock timing stay in F17. This procedure supplies what those documents left open: what a market's supply condition costs, how much a buying group may take, and what a market pays when it buys.
~~~~

### Base line 606

Before:

~~~~
**What changes a state.** A state changes only when an answer changes because of something that happened: a delivery failure, an infrastructure disruption, a change in local supply or recovery after one. Weekly review (F17) does not change a state, create stock or change a price; it only restocks within F17's own rules. A state belongs to one market and one category and is never an era-wide multiplier, so F17D's rule that Signal Lost has no blanket scarcity multiplier still holds.
~~~~

After:

~~~~
**What changes a state.** A state changes only when an answer changes because of something that happened: a delivery failure, an infrastructure disruption, a change in local supply or recovery after one. Weekly review (F17) does not change a state, create stock or change a price; it only restocks within F17's own rules. A state belongs to one market and one category and is never an era-wide multiplier, so F17D's rule that disrupted-market profile has no blanket scarcity multiplier still holds.
~~~~

### Base line 621

Before:

~~~~
**Exceptional crisis pricing.** The GM may, for a named crisis event, replace a Critical market's factor with ×3 or ×10 for the affected category. These are exceptional options inside the earlier F18 Signal Lost ranges, not market states: no cell of the table produces them. Record the event and the factor in the worksheet and tell the players when the change is visible to them. It ends when the event ends or when the state improves. Unavailable remains no ordinary purchase; scenario provenance can still introduce an item (F17D).
~~~~

After:

~~~~
**Exceptional crisis pricing.** The GM may, for a named crisis event, replace a Critical market's factor with ×3 or ×10 for the affected category. These are exceptional options inside the earlier F18 disrupted-market profile ranges, not market states: no cell of the table produces them. Record the event and the factor in the worksheet and tell the players when the change is visible to them. It ends when the event ends or when the state improves. Unavailable remains no ordinary purchase; scenario provenance can still introduce an item (F17D).
~~~~

### Base line 694

Before:

~~~~
| *Catalogue records relocated intact to the Blackbox reference configuration (Dead Zone local excluded-food records; CF-031). Records are supplied by the campaign's catalogue: see [Catalogue Interfaces] (Catalogue%20Interfaces.md) and [archived originals] (../Archive/Blackbox%20Reference/Configuration/Catalogues/Economics%20and%20Trade%20-%20Excluded%20Local%20Records.md).* | | |
~~~~

After:

~~~~
| *Catalogue records relocated intact to the Blackbox reference configuration (no-market profile local excluded-food records; CF-031). Records are supplied by the campaign's catalogue: see [Catalogue Interfaces] (Catalogue%20Interfaces.md) and [archived originals] (../Archive/Blackbox%20Reference/Configuration/Catalogues/Economics%20and%20Trade%20-%20Excluded%20Local%20Records.md).* | | |
~~~~

### Base line 705

Before:

~~~~
*Catalogue records relocated intact to the Blackbox reference configuration (Dead Zone local food price entries; CF-031). Records are supplied by the campaign's catalogue: see [Catalogue Interfaces] (Catalogue%20Interfaces.md) and [archived originals] (../Archive/Blackbox%20Reference/Configuration/Catalogues/Economics%20and%20Trade%20-%20Local%20Food%20Entries.md).*
~~~~

After:

~~~~
*Catalogue records relocated intact to the Blackbox reference configuration (no-market profile local food price entries; CF-031). Records are supplied by the campaign's catalogue: see [Catalogue Interfaces] (Catalogue%20Interfaces.md) and [archived originals] (../Archive/Blackbox%20Reference/Configuration/Catalogues/Economics%20and%20Trade%20-%20Local%20Food%20Entries.md).*
~~~~

### Base line 731

Before:

~~~~
- **Caveats** — paid work is never assumed continuous · non-food living expenses are undefined for the Dead Zone, so every residual is an upper bound · employment shares, baskets and market multipliers are analysis parameters, not rules · food price factors read as percent of base points is an ASSUMPTION (catalogue does not document the reading)
~~~~

After:

~~~~
- **Caveats** — paid work is never assumed continuous · non-food living expenses are undefined for the no-market profile, so every residual is an upper bound · employment shares, baskets and market multipliers are analysis parameters, not rules · food price factors read as percent of base points is an ASSUMPTION (catalogue does not document the reading)
~~~~

### Base line 1076

Before:

~~~~
| Signal Lost market state | Price factor |
~~~~

After:

~~~~
| disrupted-market profile market state | Price factor |
~~~~

### Base line 1085

Before:

~~~~
These are the approved F18C states (DR-20, 2026-12-09) and apply to Signal Lost only; the earlier ×2–5 and ×5–20 ranges are superseded, and ×3 or ×10 are exceptional crisis options (F18C section 2). Core and Dead Zone use explicit local quotes (F18). Confirm stock, accepted tender, access and agreement before transactions. In Signal Lost, currency works only where accepted. In Dead Zone, barter, labor and local accounting are defaults; no universal exchange rate. Record both sides of barter.
~~~~

After:

~~~~
These are the approved F18C states (DR-20, 2026-12-09) and apply to disrupted-market profile only; the earlier ×2–5 and ×5–20 ranges are superseded, and ×3 or ×10 are exceptional crisis options (F18C section 2). market profile and no-market profile use explicit local quotes (F18). Confirm stock, accepted tender, access and agreement before transactions. In disrupted-market profile, currency works only where accepted. In no-market profile, barter, labor and local accounting are defaults; no universal exchange rate. Record both sides of barter.
~~~~

### Base line 1104

Before:

~~~~
Cindrix Financial is available across eligible retailers in Core. Proposed working defaults, pending explicit numerical ratification and playtest: 10% minimum down, 25% combined debt-to-net-income cap, 10% flat financed charge; affordability after lifestyle and debts required. Add payment once to monthly expenses; remove at payoff. Paper note: asset / payment / remaining installments. No credit score or additional character-sheet section. Notice at one overdue payment, suspend new financing at two, default at three with GM discretion; no automatic seizure or extra interest. See F18B for terms and era rules.
~~~~

After:

~~~~
Cindrix Financial is available across eligible retailers in market profile. Proposed working defaults, pending explicit numerical ratification and playtest: 10% minimum down, 25% combined debt-to-net-income cap, 10% flat financed charge; affordability after lifestyle and debts required. Add payment once to monthly expenses; remove at payoff. Paper note: asset / payment / remaining installments. No credit score or additional character-sheet section. Notice at one overdue payment, suspend new financing at two, default at three with GM discretion; no automatic seizure or extra interest. See F18B for terms and era rules.
~~~~

### Base line 1148

Before:

~~~~
F17: catalogue ounces convert to kilograms at 0.028349523125 kg/oz for existing STR×0.5 kg reference; packaging is shipping mass only, unless retained and carried. Commercial condition (new/used/salvaged) is separate from functional condition (usable/degraded/unusable). F18: Means and cash are mutually exclusive; Means purchases require GM adjudication and do not debit a cash wallet. Local quotes override reference prices; Signal Lost prices use the F18C market states, set by the GM from events. DZ barter has no universal USD conversion. Starting occupational kits are not charged to wallets; no duplicate secondary kit. F20: retail package is not a ration/use conversion; require explicit GM or approved resource mapping before consumption, no implicit replenishment. F21: purchase supplies into F17 ledger once; reserve/consume only at declared project stages; no automatic recipe from product name. F22: purchased facility equipment is stock, not installed capacity; require construction, handover, staffing and inputs. No automatic resale at retail price or profitable purchase/resale loop; local quote and consent required. Tax and shipping defaults remain configurable and untested.
~~~~

After:

~~~~
F17: catalogue ounces convert to kilograms at 0.028349523125 kg/oz for existing STR×0.5 kg reference; packaging is shipping mass only, unless retained and carried. Commercial condition (new/used/salvaged) is separate from functional condition (usable/degraded/unusable). F18: Means and cash are mutually exclusive; Means purchases require GM adjudication and do not debit a cash wallet. Local quotes override reference prices; disrupted-market profile prices use the F18C market states, set by the GM from events. DZ barter has no universal USD conversion. Starting occupational kits are not charged to wallets; no duplicate secondary kit. F20: retail package is not a ration/use conversion; require explicit GM or approved resource mapping before consumption, no implicit replenishment. F21: purchase supplies into F17 ledger once; reserve/consume only at declared project stages; no automatic recipe from product name. F22: purchased facility equipment is stock, not installed capacity; require construction, handover, staffing and inputs. No automatic resale at retail price or profitable purchase/resale loop; local quote and consent required. Tax and shipping defaults remain configurable and untested.
~~~~

### Base line 327

Before:

~~~~
Market record ID/location/date/tender/stock/demand/quote/validity/access/parties. Integer smallest currency units, round once; no universal exchange rate. Validate consent/funds/stock/access, atomic transfer; reservation/dispatch/transit/delivery/consumption once, no negatives. Blackbox reference starting grants $2500/$1500/100BVU are setting-specific, one grant; VU quarter steps accounting not currency or extra goods, no dollar conversion or transition grant. Five lifestyles, monthly default income minus one lifestyle minus scheduled debt; routine covered, no duplicate remainder. no-market profile labor I–V 2/3/5/8/12 VU per eight active hours based on required level, not worker highest; full precision then quarter rounding; separate materials/equipment/facility/transport, no labor added to finished catalogue price. Banking cash/bank owned vs accessible, no third wallet/overdraft/unagreed interest/automatic conversion; transfers not income. F18B proposed financing next monthly cycle, two outstanding suspends new financing, three on agreement discretionary repossession; retain proposal status. Resale reservation one campaign day default, no duplicate listing, social check once if uncertain. F18C approved scarcity factors Surplus .75/Normal1/Limited1.25/Shortage1.5/Critical2/Unavailable no purchase and adjustable 75% buyback baseline. Crisis ×3/10, category limits and thresholds remain provisional; buyback applies condition multiplier, no automatic calendar. DZ RF106 pricingClass water/food/materials/general separate from functional category; factor/100 once, K4 points/VU provisional factor data, no stacked scarcity/season/event, explicit merchant quote no factor, held values unresolved, quarter rounding halves up. No seasonal price modifier. Means0–6 alternative never second wallet. Preserve GM classifications, detailed merchant limits and source configurations; no new economy calibration.
~~~~

After:

~~~~
Market record ID/location/date/tender/stock/demand/quote/validity/access/parties. Integer smallest currency units, round once; no universal exchange rate. Validate consent/funds/stock/access, atomic transfer; reservation/dispatch/transit/delivery/consumption once, no negatives. Blackbox reference starting grants $2500/$1500/100BVU are setting-specific, one grant; VU quarter steps accounting not currency or extra goods, no dollar conversion or transition grant. Five lifestyles, monthly default income minus one lifestyle minus scheduled debt; routine covered, no duplicate remainder. No-market profile labor I–V 2/3/5/8/12 VU per eight active hours based on required level, not worker highest; full precision then quarter rounding; separate materials/equipment/facility/transport, no labor added to finished catalogue price. Banking cash/bank owned vs accessible, no third wallet/overdraft/unagreed interest/automatic conversion; transfers not income. F18B proposed financing next monthly cycle, two outstanding suspends new financing, three on agreement discretionary repossession; retain proposal status. Resale reservation one campaign day default, no duplicate listing, social check once if uncertain. F18C approved scarcity factors Surplus .75/Normal1/Limited1.25/Shortage1.5/Critical2/Unavailable no purchase and adjustable 75% buyback baseline. Crisis ×3/10, category limits and thresholds remain provisional; buyback applies condition multiplier, no automatic calendar. DZ RF106 pricingClass water/food/materials/general separate from functional category; factor/100 once, K4 points/VU provisional factor data, no stacked scarcity/season/event, explicit merchant quote no factor, held values unresolved, quarter rounding halves up. No seasonal price modifier. Means0–6 alternative never second wallet. Preserve GM classifications, detailed merchant limits and source configurations; no new economy calibration.
~~~~

### Base line 339

Before:

~~~~
Original approval and playtest statuses retained. market profile, disrupted-market and no-market profiles retain their distinct economic procedures. The later dated rulings control conflicting earlier working defaults. All values are fictional game references. Historical validation notes are provenance, not a claim of completeness.
~~~~

After:

~~~~
Original approval and playtest statuses retained. Market profile, disrupted-market and no-market profiles retain their distinct economic procedures. The later dated rulings control conflicting earlier working defaults. All values are fictional game references. Historical validation notes are provenance, not a claim of completeness.
~~~~

### Base line 346

Before:

~~~~
| no-market profile legacy | Match the inherited ID in [Blackbox reference: Dead Zone Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Dead%20Zone%20Inventory.md) before consulting the supplier link. Apply the campaign date and local availability. The 450 records and 2,417 links do not establish a seller’s stock or a VU conversion. |
~~~~

After:

~~~~
| No-market profile legacy | Match the inherited ID in [Blackbox reference: Dead Zone Inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Dead%20Zone%20Inventory.md) before consulting the supplier link. Apply the campaign date and local availability. The 450 records and 2,417 links do not establish a seller’s stock or a VU conversion. |
~~~~

### Base line 347

Before:

~~~~
| no-market profile local | Of 176 provisional local identities, 173 have separate price entries. DZ-LOCAL-030, DZ-LOCAL-112 and DZ-LOCAL-147 are aliases. Follow the referenced identity without adding another price or counting stock twice. The 265 local links are separate from legacy links. |
~~~~

After:

~~~~
| No-market profile local | Of 176 provisional local identities, 173 have separate price entries. DZ-LOCAL-030, DZ-LOCAL-112 and DZ-LOCAL-147 are aliases. Follow the referenced identity without adding another price or counting stock twice. The 265 local links are separate from legacy links. |
~~~~

### Base line 359

Before:

~~~~
**market profile.** The ordinary posted price and seller terms apply. With $2,500 accessible and a $36.99 purchase from sufficient available cash, combined funds become $2,463.01. The monthly example of $3,800 less $2,600 lifestyle and $300 debt leaves $900 before discretionary purchases. Neither the included home nor a posted purchase is charged twice.
~~~~

After:

~~~~
**Market profile.** The ordinary posted price and seller terms apply. With $2,500 accessible and a $36.99 purchase from sufficient available cash, combined funds become $2,463.01. The monthly example of $3,800 less $2,600 lifestyle and $300 debt leaves $900 before discretionary purchases. Neither the included home nor a posted purchase is charged twice.
~~~~

### Base line 361

Before:

~~~~
**disrupted-market profile.** Quote in dollars. Settle in locally accepted tender under Block 4. Use F18C §§1–4 for one market and category, checking access separately. At Shortage, three members each needing one food ration daily have a seven-day ceiling of 21 rations before previous purchases. If one EQ-077 pack counts against that ceiling, 19.2 remain. With no other purchases and adequate stock, four whole EXP-0017 bags fit (16.556121505 rations). Five exceed the remainder (20.69515188125). Check any separate allocation quota. For four bags at 649 cents × 1.50 the single transaction costs 3,894 cents, not four separately rounded prices. A single bag costs 974 cents. Keep a seven-day line for the group and market. Earlier purchases also constrain resale under §4.
~~~~

After:

~~~~
**Disrupted-market profile.** Quote in dollars. Settle in locally accepted tender under Block 4. Use F18C §§1–4 for one market and category, checking access separately. At Shortage, three members each needing one food ration daily have a seven-day ceiling of 21 rations before previous purchases. If one EQ-077 pack counts against that ceiling, 19.2 remain. With no other purchases and adequate stock, four whole EXP-0017 bags fit (16.556121505 rations). Five exceed the remainder (20.69515188125). Check any separate allocation quota. For four bags at 649 cents × 1.50 the single transaction costs 3,894 cents, not four separately rounded prices. A single bag costs 974 cents. Keep a seven-day line for the group and market. Earlier purchases also constrain resale under §4.
~~~~

### Base line 363

Before:

~~~~
**no-market profile.** Start native characters with the existing 100 VU representation. Do not add the same goods again as spendable value. Check F17B date, actual local supply, exact lot and condition. Use RF-106 only for eligible pricing records. An explicit negotiated quote receives no extra factor. Preserve the status of profile assumptions and negotiated barter holds. A held item has no reference VU value: the parties agree an explicit exchange for that lot, or no trade happens. A pricing class does not change a food or material conversion.
~~~~

After:

~~~~
**No-market profile.** Start native characters with the existing 100 VU representation. Do not add the same goods again as spendable value. Check F17B date, actual local supply, exact lot and condition. Use RF-106 only for eligible pricing records. An explicit negotiated quote receives no extra factor. Preserve the status of profile assumptions and negotiated barter holds. A held item has no reference VU value: the parties agree an explicit exchange for that lot, or no trade happens. A pricing class does not change a food or material conversion.
~~~~

### Base line 378

Before:

~~~~
Market ID, location, date, accepted currencies/units, stock, demand, price quote, validity, access and counterparties. market profile uses actual local currency (2026 USD for the US baseline); disrupted-market profile permits mixed currency and exchange where accepted; no-market profile defaults to local accounting/barter. There is no universal exchange rate. Prices are local explicit quotes, not inferred from era. Standard GM affordability and agreed exchange; Advanced quantities and regional quotes; Simulation production/labor/transport and trends. Currency ownership persists when acceptance disappears.
~~~~

After:

~~~~
Market ID, location, date, accepted currencies/units, stock, demand, price quote, validity, access and counterparties. Market profile uses actual local currency (2026 USD for the US baseline); disrupted-market profile permits mixed currency and exchange where accepted; no-market profile defaults to local accounting/barter. There is no universal exchange rate. Prices are local explicit quotes, not inferred from era. Standard GM affordability and agreed exchange; Advanced quantities and regional quotes; Simulation production/labor/transport and trends. Currency ownership persists when acceptance disappears.
~~~~

### Base line 386

Before:

~~~~
**no-market profile labor valuation (creator-approved baselines, 2026-12-06; level mapping, eight-active-hour accounting unit and rounding approved 2026-12-07).** no-market profile only; Blackbox Protocol and disrupted-market profile labor stays in dollars. Labor-only baselines in VU per labor day by the competency level (I–V) the work actually requires, not the worker's highest qualification: 2, 3, 5, 8 and 12. A labor day is eight labor hours of active work and is a valuation unit, not an entitlement to work (F11); hours are valued as one-eighth of a day and part-hours are allowed. Pay for one engagement is summed at full precision and rounded once under the D4 quarter-VU rule. Materials, consumables, equipment, facility use and transport are always separate charges, and labor is never added to the price of a finished catalogue item. The baselines are not market-multiplier goods: the GM adjusts them per settlement.
~~~~

After:

~~~~
**No-market profile labor valuation (creator-approved baselines, 2026-12-06; level mapping, eight-active-hour accounting unit and rounding approved 2026-12-07).** No-market profile only; Blackbox Protocol and disrupted-market profile labor stays in dollars. Labor-only baselines in VU per labor day by the competency level (I–V) the work actually requires, not the worker's highest qualification: 2, 3, 5, 8 and 12. A labor day is eight labor hours of active work and is a valuation unit, not an entitlement to work (F11); hours are valued as one-eighth of a day and part-hours are allowed. Pay for one engagement is summed at full precision and rounded once under the D4 quarter-VU rule. Materials, consumables, equipment, facility use and transport are always separate charges, and labor is never added to the price of a finished catalogue item. The baselines are not market-multiplier goods: the GM adjusts them per settlement.
~~~~

### Base line 392

Before:

~~~~
Reference fixture only: 3 units at 400 cents each cost 1,200 cents; 2,000 cents becomes 800 cents. Existing fictional-product catalogue price tiers are not researched retail prices. disrupted-market profile scarcity pricing follows the dollar-only market procedure in [F18C] (#f18c-signal-lost-market-procedure-and-gm-worksheet) (Proposed): market states Surplus ×0.75, Normal ×1.00, Limited ×1.25, Shortage ×1.50, Critical ×2.00, Unavailable = no ordinary purchase, set by events and never by the calendar; ×3 and ×10 are exceptional crisis pricing options only. Category purchase and rationing limits and the merchant rate are in F18C sections 3 and 4. F36 economic calibration remains pending.
~~~~

After:

~~~~
Reference fixture only: 3 units at 400 cents each cost 1,200 cents; 2,000 cents becomes 800 cents. Existing fictional-product catalogue price tiers are not researched retail prices. Disrupted-market profile scarcity pricing follows the dollar-only market procedure in [F18C] (#f18c-signal-lost-market-procedure-and-gm-worksheet) (Proposed): market states Surplus ×0.75, Normal ×1.00, Limited ×1.25, Shortage ×1.50, Critical ×2.00, Unavailable = no ordinary purchase, set by events and never by the calendar; ×3 and ×10 are exceptional crisis pricing options only. Category purchase and rationing limits and the merchant rate are in F18C sections 3 and 4. F36 economic calibration remains pending.
~~~~

### Base line 405

Before:

~~~~
Standard market profile cash accounting uses existing physical cash and bank balance only. Cindrix Financial represents that bank balance as a current account; no new money pool or starting grant. Existing monthly income already functions as direct deposit under F18A; never credit it twice. Deposits move physical cash to bank; withdrawals move bank funds to physical cash; character-to-character bank transfers debit sender and credit recipient within the same campaign atomically, with sender authorization and GM oversight. Debit purchases use bank funds where accepted; cash purchases use physical cash. Recurring lifestyle, debt and financing expenses use existing monthly accounting. Record each actual movement once in transaction history. Validate positive amount, funds, currency, access, consent and recipient; reject unauthorized, duplicate, cross-campaign or insufficient-funds transactions. No automatic currency conversion or negative balances. No new dice checks, savings accounts, interest on deposits, overdrafts, credit cards, banking fees or investment subsystem. market profile requires functioning local services; GM controls surviving services in disrupted-market profile; conventional banking offline by default in no-market profile. Preserve ownership when funds become inaccessible. Means remains alternative.
~~~~

After:

~~~~
Standard market profile cash accounting uses existing physical cash and bank balance only. Cindrix Financial represents that bank balance as a current account; no new money pool or starting grant. Existing monthly income already functions as direct deposit under F18A; never credit it twice. Deposits move physical cash to bank; withdrawals move bank funds to physical cash; character-to-character bank transfers debit sender and credit recipient within the same campaign atomically, with sender authorization and GM oversight. Debit purchases use bank funds where accepted; cash purchases use physical cash. Recurring lifestyle, debt and financing expenses use existing monthly accounting. Record each actual movement once in transaction history. Validate positive amount, funds, currency, access, consent and recipient; reject unauthorized, duplicate, cross-campaign or insufficient-funds transactions. No automatic currency conversion or negative balances. No new dice checks, savings accounts, interest on deposits, overdrafts, credit cards, banking fees or investment subsystem. Market profile requires functioning local services; GM controls surviving services in disrupted-market profile; conventional banking offline by default in no-market profile. Preserve ownership when funds become inaccessible. Means remains alternative.
~~~~

### Base line 419

Before:

~~~~
market profile supports resale marketplaces, disrupted-market profile restricted markets, no-market profile local trade/barter boards. Sellers specify owned items, quantities and asking price or desired exchange; buyers may accept, negotiate or counteroffer using currency, goods or combinations where canonical era and local market rules permit. Validate ownership, available stock, accepted currency, funds, access and consent before atomic F17/F18 settlement. No universal barter valuation, auction subsystem or new money pool. GM authorizes campaign settlement. market profile listings follow [the procedure below] (#core-resale-listings-author-approved-2026-12-14-d-p4-02). market profile jobs pay conventional currency (cash/direct deposit); disrupted-market profile currency, goods, services or combinations; no-market profile locally accepted currency, goods, services or barter. GM sets compensation from established era/location economy; no new fixed reward amounts. Use F11 time, F17 inventory and F18 money rules once. Paper play uses the same agreed exchange without software. See F26.
~~~~

After:

~~~~
Market profile supports resale marketplaces, disrupted-market profile restricted markets, no-market profile local trade/barter boards. Sellers specify owned items, quantities and asking price or desired exchange; buyers may accept, negotiate or counteroffer using currency, goods or combinations where canonical era and local market rules permit. Validate ownership, available stock, accepted currency, funds, access and consent before atomic F17/F18 settlement. No universal barter valuation, auction subsystem or new money pool. GM authorizes campaign settlement. Market profile listings follow [the procedure below] (#core-resale-listings-author-approved-2026-12-14-d-p4-02). Market profile jobs pay conventional currency (cash/direct deposit); disrupted-market profile currency, goods, services or combinations; no-market profile locally accepted currency, goods, services or barter. GM sets compensation from established era/location economy; no new fixed reward amounts. Use F11 time, F17 inventory and F18 money rules once. Paper play uses the same agreed exchange without software. See F26.
~~~~

### Base line 421

Before:

~~~~
### market profile resale listings (author-approved 2026-12-14, D-P4-02)
~~~~

After:

~~~~
### Market profile resale listings (author-approved 2026-12-14, D-P4-02)
~~~~

### Base line 439

Before:

~~~~
- **disrupted-market profile Code R.** In disrupted-market profile the controlling organization or seller sets the Restricted condition and the GM decides it through existing GM authority from campaign facts; no roll or permission statistic is used. Access, once recorded, holds for that **seller and that item category**; it is not access to every seller or every category. It lasts until the controlling organization changes or revokes the authorization, or an existing rule imposes a narrower restriction (for example the category guardrails for automatic and support weapons in the Availability Codes and Era Access document).
~~~~

After:

~~~~
- **Disrupted-market profile Code R.** In disrupted-market profile the controlling organization or seller sets the Restricted condition and the GM decides it through existing GM authority from campaign facts; no roll or permission statistic is used. Access, once recorded, holds for that **seller and that item category**; it is not access to every seller or every category. It lasts until the controlling organization changes or revokes the authorization, or an existing rule imposes a narrower restriction (for example the category guardrails for automatic and support weapons in the Availability Codes and Era Access document).
~~~~

### Base line 440

Before:

~~~~
- **Selling.** The seller states a price or an exchange and the buyer agrees; no auction or appraisal roll. disrupted-market profile markets buy at 75% of the state price times condition (F18C section 4).
~~~~

After:

~~~~
- **Selling.** The seller states a price or an exchange and the buyer agrees; no auction or appraisal roll. Disrupted-market profile markets buy at 75% of the state price times condition (F18C section 4).
~~~~

### Base line 441

Before:

~~~~
- **Eras stay distinct.** market profile: dollars, posted prices, restock normally full. disrupted-market profile: market prices, limits and the F18C procedure are quoted in dollars, while payment may be any accepted currency, goods, services or an agreed combination where the local market accepts it (no universal barter valuation; compensation and starting funds as above); write one market state word per market and category (Surplus, Normal, Limited, Shortage, Critical, Unavailable) on the GM sheet and use its price factor; the category limits of F18C section 3 apply only when the state is Limited or worse. no-market profile: local barter or labor, both sides agreed, no universal valuation; VU is used only where a price is stated.
~~~~

After:

~~~~
- **Eras stay distinct.** Market profile: dollars, posted prices, restock normally full. Disrupted-market profile: market prices, limits and the F18C procedure are quoted in dollars, while payment may be any accepted currency, goods, services or an agreed combination where the local market accepts it (no universal barter valuation; compensation and starting funds as above); write one market state word per market and category (Surplus, Normal, Limited, Shortage, Critical, Unavailable) on the GM sheet and use its price factor; the category limits of F18C section 3 apply only when the state is Limited or worse. No-market profile: local barter or labor, both sides agreed, no universal valuation; VU is used only where a price is stated.
~~~~

### Base line 443

Before:

~~~~
- **no-market profile settlement price (author-approved 2026-12-10: Group 4 A1 and RF-106 P1 to P4; the factor values, the percent reading and the points-to-VU reading stay provisional under DR-04, and the settlement data stays Proposed).** Every priced no-market profile item has one **pricingClass**: water, food, materials or general. It is the only classification used to choose a settlement factor; the functional `category` field is unchanged and keeps its other uses (nutrition, agricultural reconciliation, retailer inventory, crafting). Test the item as sold, in this order, first match wins: (1) **water**: drinkable water sold by volume; (2) **food**: things people eat or drink, including salt, vinegar and edible oil, plus planting stock, animal feed and hay; (3) **materials**: unworked or bulk wood, metal or fuel stock and bulk mineral filter media, sold by weight, length, board or lot; (4) **general**: everything else, including finished articles, containers, tools, filters, gear, cordage and cloth. A water barrel is a container (general), fishing line is gear (general), seed is food, a small lot of fuel is materials, and a non-edible oil is a separate product. The class is an economic label only: it decides nothing about human consumption, rations, crafting, equipment use or production (seed, feed and hay give no human ration units, and salt has no energy value). **Price.** For an item with a reference price (quote mode conditional reference), the settlement price is the reference VU price times (the settlement's factor for the item's class divided by 100), applied **once**: 10 VU at factor 85 is 8.50 VU and at factor 115 is 11.50 VU. The reference VU price is the established VU price where one exists (food prices and approved anchors are never overwritten); otherwise it is the catalogue base points divided by 4 (K=4). Price each line at full precision, add the lines of a purchase, and **round once at the final transaction** under the D4 quarter-VU rule (halves up). A merchant-quoted item (exceptional or defined-lot GM quote) carries the merchant's price and takes **no** factor, and an item with no pricing record uses its catalogue price. The factor is a standing local price level: never stack a scarcity, seasonal or event multiplier on it, and disrupted-market profile market states, crisis multipliers, buyback and merchant limits are not used in the no-market profile. No profile means the catalogue price stands, and market and disrupted-market profiles prices are untouched.
~~~~

After:

~~~~
- **No-market profile settlement price (author-approved 2026-12-10: Group 4 A1 and RF-106 P1 to P4; the factor values, the percent reading and the points-to-VU reading stay provisional under DR-04, and the settlement data stays Proposed).** Every priced no-market profile item has one **pricingClass**: water, food, materials or general. It is the only classification used to choose a settlement factor; the functional `category` field is unchanged and keeps its other uses (nutrition, agricultural reconciliation, retailer inventory, crafting). Test the item as sold, in this order, first match wins: (1) **water**: drinkable water sold by volume; (2) **food**: things people eat or drink, including salt, vinegar and edible oil, plus planting stock, animal feed and hay; (3) **materials**: unworked or bulk wood, metal or fuel stock and bulk mineral filter media, sold by weight, length, board or lot; (4) **general**: everything else, including finished articles, containers, tools, filters, gear, cordage and cloth. A water barrel is a container (general), fishing line is gear (general), seed is food, a small lot of fuel is materials, and a non-edible oil is a separate product. The class is an economic label only: it decides nothing about human consumption, rations, crafting, equipment use or production (seed, feed and hay give no human ration units, and salt has no energy value). **Price.** For an item with a reference price (quote mode conditional reference), the settlement price is the reference VU price times (the settlement's factor for the item's class divided by 100), applied **once**: 10 VU at factor 85 is 8.50 VU and at factor 115 is 11.50 VU. The reference VU price is the established VU price where one exists (food prices and approved anchors are never overwritten); otherwise it is the catalogue base points divided by 4 (K=4). Price each line at full precision, add the lines of a purchase, and **round once at the final transaction** under the D4 quarter-VU rule (halves up). A merchant-quoted item (exceptional or defined-lot GM quote) carries the merchant's price and takes **no** factor, and an item with no pricing record uses its catalogue price. The factor is a standing local price level: never stack a scarcity, seasonal or event multiplier on it, and disrupted-market profile market states, crisis multipliers, buyback and merchant limits are not used in the no-market profile. No profile means the catalogue price stands, and market and disrupted-market profiles prices are untouched.
~~~~

### Base line 444

Before:

~~~~
- **no-market profile seasons and prices (author-approved 2026-12-10, Group 4 B1).** There is no seasonal price modifier. Seasons act on availability through the F20A production and stock quarters, and a GM event may create or end a shortage (next bullet), which affects availability only and automatically adds no price multiplier. No seasonal table or seasonal bookkeeping exists.
~~~~

After:

~~~~
- **No-market profile seasons and prices (author-approved 2026-12-10, Group 4 B1).** There is no seasonal price modifier. Seasons act on availability through the F20A production and stock quarters, and a GM event may create or end a shortage (next bullet), which affects availability only and automatically adds no price multiplier. No seasonal table or seasonal bookkeeping exists.
~~~~

### Base line 445

Before:

~~~~
- **Resupply.** A seven-day restock is a GM note, not a calculation: market profile restocks, disrupted-market and no-market profiles shortages come from events and persist until an event changes them. Group food and water are counted in days (F20), not as itemized purchases.
~~~~

After:

~~~~
- **Resupply.** A seven-day restock is a GM note, not a calculation: Market profile restocks, disrupted-market and no-market profiles shortages come from events and persist until an event changes them. Group food and water are counted in days (F20), not as itemized purchases.
~~~~

### Base line 560

Before:

~~~~
At confirmation atomically validate and record down payment, lender-funded portion, agreement and stock/order reservation using the existing F18 checkout transaction. Transfer ownership/custody only on delivery or collection per F17; cancellation before dispatch unwinds agreement and applicable payments once; later returns/refunds require GM adjudication against agreement and actual amounts. No free wallet cash or duplicate inventory. market profile: services normally available subject to local access; disrupted-market profile: existing obligations persist, GM controls surviving banking, payment and collection service; no-market profile: conventional financing and automatic collection disabled by default, surviving obligations remain historical records, local credit/barter at GM discretion. No new era grant, no automatic USD/barter conversion.
~~~~

After:

~~~~
At confirmation atomically validate and record down payment, lender-funded portion, agreement and stock/order reservation using the existing F18 checkout transaction. Transfer ownership/custody only on delivery or collection per F17; cancellation before dispatch unwinds agreement and applicable payments once; later returns/refunds require GM adjudication against agreement and actual amounts. No free wallet cash or duplicate inventory. Market profile: services normally available subject to local access; disrupted-market profile: existing obligations persist, GM controls surviving banking, payment and collection service; no-market profile: conventional financing and automatic collection disabled by default, surviving obligations remain historical records, local credit/barter at GM discretion. No new era grant, no automatic USD/barter conversion.
~~~~

### Base line 563

Before:

~~~~
A starting asset may be financed under this document only when its category is eligible here and the character has **documented active employment**; occupation selection alone does not establish established income. Down payment comes from the starting funds (never loan-funded). Every limit in sections 2 and 3 applies unchanged. disrupted-market profile: disabled by default, enabled only by a starting-resource configuration entry (F07.1 7.1.13), and no lender is guaranteed. no-market profile: disabled by default (section 5). **Real property has no category in this document and cannot be financed** (F22B section 6, RF-95).
~~~~

After:

~~~~
A starting asset may be financed under this document only when its category is eligible here and the character has **documented active employment**; occupation selection alone does not establish established income. Down payment comes from the starting funds (never loan-funded). Every limit in sections 2 and 3 applies unchanged. Disrupted-market profile: disabled by default, enabled only by a starting-resource configuration entry (F07.1 7.1.13), and no lender is guaranteed. No-market profile: disabled by default (section 5). **Real property has no category in this document and cannot be financed** (F22B section 6, RF-95).
~~~~

### Base line 586

Before:

~~~~
**Scope.** disrupted-market profile only. Prices, funds, wages and purchases stay in dollars (cents) as in F18. disrupted-market profile inherits the market profile daily reference wage table in nominal dollars (F22G 9a, 2026-12-09); the GM's recorded wage for a position overrides it, and no market state, scarcity or crisis factor changes a wage automatically. no-market profile's separate economy (D4/D13), its units and its merchant capacities never apply here. Availability codes and access stay in F17D; seller stock and weekly restock timing stay in F17. This procedure supplies what those documents left open: what a market's supply condition costs, how much a buying group may take, and what a market pays when it buys.
~~~~

After:

~~~~
**Scope.** Disrupted-market profile only. Prices, funds, wages and purchases stay in dollars (cents) as in F18. Disrupted-market profile inherits the market profile daily reference wage table in nominal dollars (F22G 9a, 2026-12-09); the GM's recorded wage for a position overrides it, and no market state, scarcity or crisis factor changes a wage automatically. No-market profile's separate economy (D4/D13), its units and its merchant capacities never apply here. Availability codes and access stay in F17D; seller stock and weekly restock timing stay in F17. This procedure supplies what those documents left open: what a market's supply condition costs, how much a buying group may take, and what a market pays when it buys.
~~~~

### Base line 1076

Before:

~~~~
| disrupted-market profile market state | Price factor |
~~~~

After:

~~~~
| Disrupted-market profile market state | Price factor |
~~~~

### Base line 1085

Before:

~~~~
These are the approved F18C states (DR-20, 2026-12-09) and apply to disrupted-market profile only; the earlier ×2–5 and ×5–20 ranges are superseded, and ×3 or ×10 are exceptional crisis options (F18C section 2). market profile and no-market profile use explicit local quotes (F18). Confirm stock, accepted tender, access and agreement before transactions. In disrupted-market profile, currency works only where accepted. In no-market profile, barter, labor and local accounting are defaults; no universal exchange rate. Record both sides of barter.
~~~~

After:

~~~~
These are the approved F18C states (DR-20, 2026-12-09) and apply to disrupted-market profile only; the earlier ×2–5 and ×5–20 ranges are superseded, and ×3 or ×10 are exceptional crisis options (F18C section 2). Market profile and no-market profile use explicit local quotes (F18). Confirm stock, accepted tender, access and agreement before transactions. In disrupted-market profile, currency works only where accepted. In no-market profile, barter, labor and local accounting are defaults; no universal exchange rate. Record both sides of barter.
~~~~

### Base line 343

Before:

~~~~
### Catalogue lookup across eras
~~~~

After:

~~~~
### Catalogue lookup across profile roles
~~~~

### Base line 355

Before:

~~~~
Use the exact catalogue ID, package, era and date first. Retain the last approved rule for each field. A newer proposal, alias, supplier link or historical example cannot establish authority, available stock or permission to disclose. Where approved sources still disagree, record the disputed field separately and use only independently supported terms.
~~~~

After:

~~~~
Use the exact catalogue ID, package, profile and date first. Retain the last approved rule for each field. A newer proposal, alias, supplier link or historical example cannot establish authority, available stock or permission to disclose. Where approved sources still disagree, record the disputed field separately and use only independently supported terms.
~~~~

### Base line 358

Before:

~~~~
2. Apply one era procedure below. Write the agreed consideration on each side, including any service obligation. Record actual money, stock, labor due and delivery separately. Close each obligation once. For a failed negotiation with no exchange, leave balances unchanged.
~~~~

After:

~~~~
2. Apply one profile-role procedure below. Write the agreed consideration on each side, including any service obligation. Record actual money, stock, labor due and delivery separately. Close each obligation once. For a failed negotiation with no exchange, leave balances unchanged.
~~~~

### Base line 380

Before:

~~~~
Market ID, location, date, accepted currencies/units, stock, demand, price quote, validity, access and counterparties. Market profile uses actual local currency (2026 USD for the US baseline); disrupted-market profile permits mixed currency and exchange where accepted; no-market profile defaults to local accounting/barter. There is no universal exchange rate. Prices are local explicit quotes, not inferred from era. Standard GM affordability and agreed exchange; Advanced quantities and regional quotes; Simulation production/labor/transport and trends. Currency ownership persists when acceptance disappears.
~~~~

After:

~~~~
Market ID, location, date, accepted currencies/units, stock, demand, price quote, validity, access and counterparties. Market profile uses actual local currency (2026 USD for the US baseline); disrupted-market profile permits mixed currency and exchange where accepted; no-market profile defaults to local accounting/barter. There is no universal exchange rate. Prices are local explicit quotes, not inferred from the profile. Standard GM affordability and agreed exchange; Advanced quantities and regional quotes; Simulation production/labor/transport and trends. Currency ownership persists when acceptance disappears.
~~~~

### Base line 388

Before:

~~~~
**No-market profile labor valuation (creator-approved baselines, 2026-12-06; level mapping, eight-active-hour accounting unit and rounding approved 2026-12-07).** No-market profile only; Blackbox Protocol and disrupted-market profile labor stays in dollars. Labor-only baselines in VU per labor day by the competency level (I–V) the work actually requires, not the worker's highest qualification: 2, 3, 5, 8 and 12. A labor day is eight labor hours of active work and is a valuation unit, not an entitlement to work (F11); hours are valued as one-eighth of a day and part-hours are allowed. Pay for one engagement is summed at full precision and rounded once under the D4 quarter-VU rule. Materials, consumables, equipment, facility use and transport are always separate charges, and labor is never added to the price of a finished catalogue item. The baselines are not market-multiplier goods: the GM adjusts them per settlement.
~~~~

After:

~~~~
**No-market profile labor valuation (creator-approved baselines, 2026-12-06; level mapping, eight-active-hour accounting unit and rounding approved 2026-12-07).** No-market profile only; market and disrupted-market profile labor stays in the profile currency (dollars in the Blackbox reference configuration). Labor-only baselines in VU per labor day by the competency level (I–V) the work actually requires, not the worker's highest qualification: 2, 3, 5, 8 and 12. A labor day is eight labor hours of active work and is a valuation unit, not an entitlement to work (F11); hours are valued as one-eighth of a day and part-hours are allowed. Pay for one engagement is summed at full precision and rounded once under the D4 quarter-VU rule. Materials, consumables, equipment, facility use and transport are always separate charges, and labor is never added to the price of a finished catalogue item. The baselines are not market-multiplier goods: the GM adjusts them per settlement.
~~~~

### Base line 440

Before:

~~~~
- **Availability outcome (summary of the six-step determination in the Availability Codes and Era Access document, which stays authoritative).** Before price, ask once whether this character can obtain this item from this market. There are three outcomes. *Obtainable*: the item's era code allows it, the market has stock, and any access step (R or Ra) is met; go on to price and payment. *Conditional*: the stock exists but the access step is not yet met; record what is needed (the licence, credential, contact or seller) and nothing is bought or spent. *Not obtainable now*: no stock, code U, or access refused; record a non-transaction (no funds deducted, no goods created, no confiscation). No additional roll, procedure, wealth statistic or value is added, and no further roll is made when availability is already established.
~~~~

After:

~~~~
- **Availability outcome (summary of the six-step determination in the Availability Codes and Profile Access document (F17D), which stays authoritative).** Before price, ask once whether this character can obtain this item from this market. There are three outcomes. *Obtainable*: the item's era code allows it, the market has stock, and any access step (R or Ra) is met; go on to price and payment. *Conditional*: the stock exists but the access step is not yet met; record what is needed (the licence, credential, contact or seller) and nothing is bought or spent. *Not obtainable now*: no stock, code U, or access refused; record a non-transaction (no funds deducted, no goods created, no confiscation). No additional roll, procedure, wealth statistic or value is added, and no further roll is made when availability is already established.
~~~~

### Base line 441

Before:

~~~~
- **Disrupted-market profile Code R.** In disrupted-market profile the controlling organization or seller sets the Restricted condition and the GM decides it through existing GM authority from campaign facts; no roll or permission statistic is used. Access, once recorded, holds for that **seller and that item category**; it is not access to every seller or every category. It lasts until the controlling organization changes or revokes the authorization, or an existing rule imposes a narrower restriction (for example the category guardrails for automatic and support weapons in the Availability Codes and Era Access document).
~~~~

After:

~~~~
- **Disrupted-market profile Code R.** In disrupted-market profile the controlling organization or seller sets the Restricted condition and the GM decides it through existing GM authority from campaign facts; no roll or permission statistic is used. Access, once recorded, holds for that **seller and that item category**; it is not access to every seller or every category. It lasts until the controlling organization changes or revokes the authorization, or an existing rule imposes a narrower restriction (for example the category guardrails for automatic and support weapons in the Availability Codes and Profile Access document (F17D)).
~~~~

### Base line 443

Before:

~~~~
- **Eras stay distinct.** Market profile: dollars, posted prices, restock normally full. Disrupted-market profile: market prices, limits and the F18C procedure are quoted in dollars, while payment may be any accepted currency, goods, services or an agreed combination where the local market accepts it (no universal barter valuation; compensation and starting funds as above); write one market state word per market and category (Surplus, Normal, Limited, Shortage, Critical, Unavailable) on the GM sheet and use its price factor; the category limits of F18C section 3 apply only when the state is Limited or worse. No-market profile: local barter or labor, both sides agreed, no universal valuation; VU is used only where a price is stated.
~~~~

After:

~~~~
- **Profile roles stay distinct.** Market profile: dollars, posted prices, restock normally full. Disrupted-market profile: market prices, limits and the F18C procedure are quoted in dollars, while payment may be any accepted currency, goods, services or an agreed combination where the local market accepts it (no universal barter valuation; compensation and starting funds as above); write one market state word per market and category (Surplus, Normal, Limited, Shortage, Critical, Unavailable) on the GM sheet and use its price factor; the category limits of F18C section 3 apply only when the state is Limited or worse. No-market profile: local barter or labor, both sides agreed, no universal valuation; VU is used only where a price is stated.
~~~~

### Base line 517

Before:

~~~~
## 4. Other eras and Means
~~~~

After:

~~~~
## 4. Other profile roles and Means
~~~~

### Base line 550

Before:

~~~~
Cindrix Financial is a global leader in banking and finance in the Blackbox universe, providing banking, lending and insurance. Its purchase financing is available across all retailers, irrespective of ownership, where the seller, product and local service are eligible. This is a normal market profile cash-economy feature, not a separate advanced banking simulation. Means 0–6 remains an alternative; use GM adjudication rather than a parallel cash loan ledger. No credit score, new skill, real-world integration, compound interest, fees for late payment, or mandatory character-sheet loan section.
~~~~

After:

~~~~
Cindrix Financial is the Blackbox reference configuration's fictional lender (a campaign names its own lender; the procedure applies to any lender) providing banking, lending and insurance. Its purchase financing is available across all retailers, irrespective of ownership, where the seller, product and local service are eligible. This is a normal market profile cash-economy feature, not a separate advanced banking simulation. Means 0–6 remains an alternative; use GM adjudication rather than a parallel cash loan ledger. No credit score, new skill, real-world integration, compound interest, fees for late payment, or mandatory character-sheet loan section.
~~~~

### Base line 561

Before:

~~~~
## 5. Purchases and era
~~~~

After:

~~~~
## 5. Purchases and profile
~~~~

### Base line 608

Before:

~~~~
**What changes a state.** A state changes only when an answer changes because of something that happened: a delivery failure, an infrastructure disruption, a change in local supply or recovery after one. Weekly review (F17) does not change a state, create stock or change a price; it only restocks within F17's own rules. A state belongs to one market and one category and is never an era-wide multiplier, so F17D's rule that disrupted-market profile has no blanket scarcity multiplier still holds.
~~~~

After:

~~~~
**What changes a state.** A state changes only when an answer changes because of something that happened: a delivery failure, an infrastructure disruption, a change in local supply or recovery after one. Weekly review (F17) does not change a state, create stock or change a price; it only restocks within F17's own rules. A state belongs to one market and one category and is never a profile-wide multiplier, so F17D's rule that disrupted-market profile has no blanket scarcity multiplier still holds.
~~~~

### Base line 1053

Before:

~~~~
| SL / DZ transition | No new $2,500 grant; retain only actual accessible assets |
~~~~

After:

~~~~
| Transition to a disrupted-market or no-market profile | No new $2,500 grant; retain only actual accessible assets |
~~~~

### Base line 1103

Before:

~~~~
Market ____ | Era/date ____ | Accepted tender ____ | Item ____ | Stock ____ | Market state ____ | Quote ____ | Access ____ | Counterparty ____ | Trade result ____.
~~~~

After:

~~~~
Market ____ | Profile/date ____ | Accepted tender ____ | Item ____ | Stock ____ | Market state ____ | Quote ____ | Access ____ | Counterparty ____ | Trade result ____.
~~~~

### Base line 1145

Before:

~~~~
## Era behavior
~~~~

After:

~~~~
## Behavior by profile role
~~~~

### Base line 1146

Before:

~~~~
BP: normal service unless scenario overrides. SL: GM enables only surviving regions, facilities, payment methods and routes; use explicit local quotes, revised stock and delivery estimates. No automatic universal inflation or guaranteed shipping. DZ: storefronts offline by default; browse archived catalogue for reference, not live orders. Local trade uses F18 accepted units and barter; no automatic USD conversion. Existing orders and currency ownership persist as records even when fulfillment or acceptance fails.
~~~~

After:

~~~~
Market profile: normal service unless scenario overrides. Disrupted-market profile: GM enables only surviving regions, facilities, payment methods and routes; use explicit local quotes, revised stock and delivery estimates. No automatic universal inflation or guaranteed shipping. No-market profile: storefronts offline by default; browse archived catalogue for reference, not live orders. Local trade uses F18 accepted units and barter; no automatic USD conversion. Existing orders and currency ownership persist as records even when fulfillment or acceptance fails.
~~~~

### Base line 440

Before:

~~~~
- **Availability outcome (summary of the six-step determination in the Availability Codes and Profile Access document (F17D), which stays authoritative).** Before price, ask once whether this character can obtain this item from this market. There are three outcomes. *Obtainable*: the item's era code allows it, the market has stock, and any access step (R or Ra) is met; go on to price and payment. *Conditional*: the stock exists but the access step is not yet met; record what is needed (the licence, credential, contact or seller) and nothing is bought or spent. *Not obtainable now*: no stock, code U, or access refused; record a non-transaction (no funds deducted, no goods created, no confiscation). No additional roll, procedure, wealth statistic or value is added, and no further roll is made when availability is already established.
~~~~

After:

~~~~
- **Availability outcome (summary of the six-step determination in the Availability Codes and Profile Access document, which stays authoritative).** Before price, ask once whether this character can obtain this item from this market. There are three outcomes. *Obtainable*: the item's era code allows it, the market has stock, and any access step (R or Ra) is met; go on to price and payment. *Conditional*: the stock exists but the access step is not yet met; record what is needed (the licence, credential, contact or seller) and nothing is bought or spent. *Not obtainable now*: no stock, code U, or access refused; record a non-transaction (no funds deducted, no goods created, no confiscation). No additional roll, procedure, wealth statistic or value is added, and no further roll is made when availability is already established.
~~~~

### Base line 441

Before:

~~~~
- **Disrupted-market profile Code R.** In disrupted-market profile the controlling organization or seller sets the Restricted condition and the GM decides it through existing GM authority from campaign facts; no roll or permission statistic is used. Access, once recorded, holds for that **seller and that item category**; it is not access to every seller or every category. It lasts until the controlling organization changes or revokes the authorization, or an existing rule imposes a narrower restriction (for example the category guardrails for automatic and support weapons in the Availability Codes and Profile Access document (F17D)).
~~~~

After:

~~~~
- **Disrupted-market profile Code R.** In disrupted-market profile the controlling organization or seller sets the Restricted condition and the GM decides it through existing GM authority from campaign facts; no roll or permission statistic is used. Access, once recorded, holds for that **seller and that item category**; it is not access to every seller or every category. It lasts until the controlling organization changes or revokes the authorization, or an existing rule imposes a narrower restriction (for example the category guardrails for automatic and support weapons in the Availability Codes and Profile Access document).
~~~~
