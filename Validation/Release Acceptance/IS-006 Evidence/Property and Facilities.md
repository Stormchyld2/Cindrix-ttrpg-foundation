# Property and Facilities: before-and-after evidence (IS-006, CF-036)

Self-verification by the implementing session. Not independent verification and not human playtesting. Base revision for 'before': Cindrix `4da167b2368d8878032d30d93af79648b3652d19`. File: `Rules and Mechanics/Property and Facilities.md`.

## Summary

- Line-level wording changes: 113. Relocated ranges: 0 (0 lines archived intact).
- Exact text reconstruction (undo every recorded change, compare with the base revision): **identical**.
- Mechanical equivalence evidence: (1) Role-name rewriting only: Core, Signal Lost and Dead Zone become market, disrupted-market and no-market profile roles, with a note mapping them to the Blackbox reference profiles. (2) Every numeric token in the file (2,188 numbers: dollar amounts, VU amounts, wages, days, rates, percentages) is identical before and after, so no value or formula constant changed. (3) The F22G worked examples (family house $22,024 or 1525 VU, rents 68.63) depend on unchanged inputs and were not recomputed. (4) Catalogue keys (DZ-G, SL-G and so on) stay as campaign-catalogue keys per the interface rule. Numeric-token check: 2188 numeric tokens in the base file; the multiset of every number is identical in the rewritten file (so no value, threshold or formula constant changed).
- Distinction: reconstruction shows the original text is recoverable; it is not proof that the rules execute equivalently.

## Classification of each changed provision

Every change is one of: (a) universal mechanic restated without a source-game name, (b) configurable value now attributed to the campaign profile with the Blackbox reference value kept as a labelled reference, (c) game-specific content archived intact, (d) historical provenance kept. Formulas, thresholds, constraints, exceptions and procedures are unchanged in every entry.

## Relocated ranges

## Wording changes (before and after)

### Base line 31

Before:

~~~~
Each game's character creation and economy define appropriate starting accommodation from its campaign location, background, lifestyle or shelter arrangements. The original Blackbox profiles retain source Core lifestyle accommodation and free assigned basic shelter in Signal Lost/Dead Zone within their documented scope; these are examples, not universally mandated era categories. Assigned accommodation supplies use/access, not automatically transferable title, wealth, resale proceeds or a required purchase. Do not charge rent, routine utilities or another expense twice when already covered by lifestyle or an established starting arrangement. Exceptional property acquisition or obligations use actual documented terms and the game economy.
~~~~

After:

~~~~
Each game's character creation and economy define appropriate starting accommodation from its campaign location, background, lifestyle or shelter arrangements. The original Blackbox profiles retain source market profile lifestyle accommodation and free assigned basic shelter in disrupted-market profile/no-market profile within their documented scope; these are examples, not universally mandated era categories. Assigned accommodation supplies use/access, not automatically transferable title, wealth, resale proceeds or a required purchase. Do not charge rent, routine utilities or another expense twice when already covered by lifestyle or an established starting arrangement. Exceptional property acquisition or obligations use actual documented terms and the game economy.
~~~~

### Base line 149

Before:

~~~~
1. Identify the owner or custodian, right of use, authorized transfers and explicit obligations. Assigned accommodation in Signal Lost or Dead Zone gives no sale rights or standard rent. Core ordinary housing is covered by lifestyle. Record a voluntary lease or purchase once under its actual terms, with an actual counterparty. Use the era review interval for due obligations only.
~~~~

After:

~~~~
1. Identify the owner or custodian, right of use, authorized transfers and explicit obligations. Assigned accommodation in disrupted-market profile or no-market profile gives no sale rights or standard rent. market profile ordinary housing is covered by lifestyle. Record a voluntary lease or purchase once under its actual terms, with an actual counterparty. Use the profile review interval for due obligations only.
~~~~

### Base line 172

Before:

~~~~
In Signal Lost a leased office may lose utility service while the lease and ownership still exist; in Dead Zone a workshop may be held by local agreement and compensated in labor. Record the institution's authority and the actual arrangement; no automatic confiscation or transfer on era transition.
~~~~

After:

~~~~
In disrupted-market profile a leased office may lose utility service while the lease and ownership still exist; in no-market profile a workshop may be held by local agreement and compensated in labor. Record the institution's authority and the actual arrangement; no automatic confiscation or transfer on profile transition.
~~~~

### Base line 199

Before:

~~~~
Property record and rights (F22A); capacity = min(installed, staffing, input) and shortfall (F22); service units, 0 to 6 service rating, labor capacity of 40 hours a week for a full-time worker, upkeep of 10% of construction labor hours (per month in the approved text; **annual under F22C, approved**) and the capacity decay steps (the restated §8.4 rule; yearly assessment with backlog under F22C); review interval weekly in Signal Lost and monthly in Dead Zone; the optional demand table (expected multiplier 1.0); lifestyle covers ordinary housing (F18A); construction is an F21 project; stock lives in F17 and F20. Crafting workshops use CRD workspaces and the F21 recipes; agricultural land is the plot of F20A.
~~~~

After:

~~~~
Property record and rights (F22A); capacity = min(installed, staffing, input) and shortfall (F22); service units, 0 to 6 service rating, labor capacity of 40 hours a week for a full-time worker, upkeep of 10% of construction labor hours (per month in the approved text; **annual under F22C, approved**) and the capacity decay steps (the restated §8.4 rule; yearly assessment with backlog under F22C); review interval weekly in disrupted-market profile and monthly in no-market profile; the optional demand table (expected multiplier 1.0); lifestyle covers ordinary housing (F18A); construction is an F21 project; stock lives in F17 and F20. Crafting workshops use CRD workspaces and the F21 recipes; agricultural land is the plot of F20A.
~~~~

### Base line 202

Before:

~~~~
1. **Custody or agreement.** Use under a local agreement or employer access, with obligations recorded; no price. Valid in all eras; the only route in Dead Zone where no market for land exists.
~~~~

After:

~~~~
1. **Custody or agreement.** Use under a local agreement or employer access, with obligations recorded; no price. Valid in all profiles; the only route in no-market profile where no market for land exists.
~~~~

### Base line 203

Before:

~~~~
2. **Lease.** A recurring payment, no ownership. **The universal formula (monthly upkeep + purchase price / 120 months) was rejected by the author on 2026-12-07 and is withdrawn.** A lease or rent starts from the reference procedure in [F22G](#f22g--property-valuation-and-rental-reference-procedures-proposed); an agreed price or a recorded comparable governs. In Dead Zone leases are allowed and the payment is the payment is labor-days or goods at the approved VU labor wage, never converted from dollars.
~~~~

After:

~~~~
2. **Lease.** A recurring payment, no ownership. **The universal formula (monthly upkeep + purchase price / 120 months) was rejected by the author on 2026-12-07 and is withdrawn.** A lease or rent starts from the reference procedure in [F22G](#f22g--property-valuation-and-rental-reference-procedures-proposed); an agreed price or a recorded comparable governs. In no-market profile leases are allowed and the payment is the payment is labor-days or goods at the approved VU labor wage, never converted from dollars.
~~~~

### Base line 204

Before:

~~~~
3. **Purchase.** One payment of the **replacement cost** of the improvements, plus the recorded **land quote** where land is part of the sale (Core and Signal Lost, F22G section 11; a missing quote means the land cannot be sold): materials (F18 quotes or recorded lots) + construction labor hours at the occupation wage (Core and Signal Lost: the daily reference wage table of F22G 9a, not a universal salary; Signal Lost may use the wage the GM's employment record states) (labor day = 8 active hours). Existing buildings use the replacement cost times their condition factor (F18 condition factors 1.00 / 0.85 / 0.65 / 0.40 / 0.20).
~~~~

After:

~~~~
3. **Purchase.** One payment of the **replacement cost** of the improvements, plus the recorded **land quote** where land is part of the sale (market and disrupted-market profiles, F22G section 11; a missing quote means the land cannot be sold): materials (F18 quotes or recorded lots) + construction labor hours at the occupation wage (market and disrupted-market profiles: the daily reference wage table of F22G 9a, not a universal salary; disrupted-market profile may use the wage the GM's employment record states) (labor day = 8 active hours). Existing buildings use the replacement cost times their condition factor (F18 condition factors 1.00 / 0.85 / 0.65 / 0.40 / 0.20).
~~~~

### Base line 207

Before:

~~~~
Signal Lost values are quoted in dollars. F18 Block 4 governs acceptable payment; Dead Zone values are in VU with labor wages 2 / 3 / 5 / 8 / 12 per labor day; Core uses dollars; real property is never financed (F18B has no real-property category, section 6). No price is converted between systems.
~~~~

After:

~~~~
disrupted-market profile values are quoted in dollars. F18 Block 4 governs acceptable payment; no-market profile values are in VU with labor wages 2 / 3 / 5 / 8 / 12 per labor day; market profile uses dollars; real property is never financed (F18B has no real-property category, section 6). No price is converted between systems.
~~~~

### Base line 210

Before:

~~~~
Use F22C §6d first. Standard play has no scheduled upkeep charge. For optional detailed maintenance apply the annual rule in F22C §§2–5, including household coverage, vacancy and lease terms. A weekly or monthly review never creates a second annual requirement. Commit staffing hours once. Distinguish continuing utility service from consumed stock under F22F §8. Record ordinary Core housing within lifestyle and keep business receipts separate from personal pay.
~~~~

After:

~~~~
Use F22C §6d first. Standard play has no scheduled upkeep charge. For optional detailed maintenance apply the annual rule in F22C §§2–5, including household coverage, vacancy and lease terms. A weekly or monthly review never creates a second annual requirement. Commit staffing hours once. Distinguish continuing utility service from consumed stock under F22F §8. Record ordinary market profile housing within lifestyle and keep business receipts separate from personal pay.
~~~~

### Base line 213

Before:

~~~~
Core: dollars, leases and purchase for cash (no real-property financing, section 6), utilities assumed unless declared disrupted. Signal Lost: dollar quotes with locally accepted settlement under F18 Block 4, weekly review, utilities may fail by recorded event. Dead Zone: VU or labor, monthly review, custody and labor-paid agreements are the normal route; a purchase needs a seller with an actual recorded asset, never an automatic market. **Starting housing (Block 2):** in Signal Lost and Dead Zone every character begins with assigned housing or shelter that needs no purchase, rent or affordability calculation and confers no transferable ownership (F22G 16).
~~~~

After:

~~~~
market profile: dollars, leases and purchase for cash (no real-property financing, section 6), utilities assumed unless declared disrupted. disrupted-market profile: dollar quotes with locally accepted settlement under F18 Block 4, weekly review, utilities may fail by recorded event. no-market profile: VU or labor, monthly review, custody and labor-paid agreements are the normal route; a purchase needs a seller with an actual recorded asset, never an automatic market. **Starting housing (Block 2):** in disrupted-market and no-market profiles every character begins with assigned housing or shelter that needs no purchase, rent or affordability calculation and confers no transferable ownership (F22G 16).
~~~~

### Base line 216

Before:

~~~~
The lease formula is rejected (see F22G for the valuation and rental reference procedures, Proposed). Still open: the replacement-cost basis for purchase once material values exist, and the labor-days rule for Dead Zone leases. Construction labor hours per facility are in F22D; service capacity per facility is in F22F.
~~~~

After:

~~~~
The lease formula is rejected (see F22G for the valuation and rental reference procedures, Proposed). Still open: the replacement-cost basis for purchase once material values exist, and the labor-days rule for no-market profile leases. Construction labor hours per facility are in F22D; service capacity per facility is in F22F.
~~~~

### Base line 219

Before:

~~~~
**Real property is not financed in any era.** F18B has no real-property category and the author approved none (A-3), so no term, charge, down payment or limit exists for one. A property is bought **for cash** from funds the character holds, leased, or held in custody, possession or by recognized claim (F22E). Neither the starting-asset procedure (F07.1 7.1.13) nor a campaign configuration exception may finance real property. F22B no longer permits a financed Core purchase; every other F22B rule (land quote, starting assets, ownership and era restrictions) is unchanged. A later approval of an F18B real-property category would be a new author decision.
~~~~

After:

~~~~
**Real property is not financed in any profile.** F18B has no real-property category and the author approved none (A-3), so no term, charge, down payment or limit exists for one. A property is bought **for cash** from funds the character holds, leased, or held in custody, possession or by recognized claim (F22E). Neither the starting-asset procedure (F07.1 7.1.13) nor a campaign configuration exception may finance real property. F22B no longer permits a financed market profile purchase; every other F22B rule (land quote, starting assets, ownership and era restrictions) is unchanged. A later approval of an F18B real-property category would be a new author decision.
~~~~

### Base line 291

Before:

~~~~
An ordinary residence of a single household (no more than the family-house mapping of F22D) needs no separate F22C ledger **while an eligible single household occupies it as its home** (the household of F20A; RF-101, author direction 2026-12-09). Its routine upkeep is met by the household maintenance allowance already used in F20A (60 worker-days a year for building, tool and fence repair), counted once. If the household cannot commit those days, treat the shortfall against R with sections 3 and 4. In the Core era ordinary housing remains inside lifestyle (F18A) and nothing is charged twice. Multi-unit and shared residences use sections 2 to 4. **Vacant residence (RF-101, PROPOSED).** The exemption exists only because a household supplies the allowance, so it applies only for the period an eligible single household occupies the residence **and the residence is not unusable (section 4c)**. For any period it is unoccupied, sections 2 to 4 apply and the **owner or controlling organization** funds the requirement R: R (10% of the construction hours, section 2) is due pro rata, R × actual unoccupied days ÷ days in the maintenance year (author-confirmed 2026-12-09: no minimum threshold, grace period or rounding to whole hours, so a single empty day owes R ÷ 365; occupancy may change any number of times in a year and the unoccupied days are added; days covered by qualifying occupancy owe nothing; overdue hours are carried as backlog under section 4 and stay with the facility when a household returns). Actual maintenance labor is recorded as F21 hours from the F11 ledger of whoever does it (the owner, a hired crew, or the organization's workers; hired labor is paid at the era wage). Hours are credited, backlog carried and condition steps taken exactly as in sections 3 and 4; there is no new deterioration schedule, and **no household allowance is charged to an absent household**. Abandonment and title are unchanged (F22E: one full maintenance year without contact, occupation or maintenance gives grounds for a claim, never automatic loss). Family house R: Core 82 hours, Signal Lost 140, Dead Zone 200. Examples: a Core house vacant from day 183 owes 41.11 hours; a Signal Lost house empty for one day owes 0.38 hour; a Dead Zone house empty for the first 120 days owes 65.75 hours (40 hours done is 60.8%, so 25.75 hours carry as backlog); a Dead Zone house with 70 unoccupied days over three changes owes 38.36 hours. **Leased residence (N-2, 2026-12-09, PROPOSED).** The exemption does not create a rental market or a maintenance fee. Where such a residence is leased (an exceptional arrangement), the owner or lessor is responsible for its routine maintenance unless the lease records that the tenant supplies the maintenance labor; any such labor is counted once against the same 60-worker-day allowance and is never added to the rent. F22G section 12 applies the same rule to the reference rent, which therefore carries no separate upkeep term for these residences.
~~~~

After:

~~~~
An ordinary residence of a single household (no more than the family-house mapping of F22D) needs no separate F22C ledger **while an eligible single household occupies it as its home** (the household of F20A; RF-101, author direction 2026-12-09). Its routine upkeep is met by the household maintenance allowance already used in F20A (60 worker-days a year for building, tool and fence repair), counted once. If the household cannot commit those days, treat the shortfall against R with sections 3 and 4. In the market profile era ordinary housing remains inside lifestyle (F18A) and nothing is charged twice. Multi-unit and shared residences use sections 2 to 4. **Vacant residence (RF-101, PROPOSED).** The exemption exists only because a household supplies the allowance, so it applies only for the period an eligible single household occupies the residence **and the residence is not unusable (section 4c)**. For any period it is unoccupied, sections 2 to 4 apply and the **owner or controlling organization** funds the requirement R: R (10% of the construction hours, section 2) is due pro rata, R × actual unoccupied days ÷ days in the maintenance year (author-confirmed 2026-12-09: no minimum threshold, grace period or rounding to whole hours, so a single empty day owes R ÷ 365; occupancy may change any number of times in a year and the unoccupied days are added; days covered by qualifying occupancy owe nothing; overdue hours are carried as backlog under section 4 and stay with the facility when a household returns). Actual maintenance labor is recorded as F21 hours from the F11 ledger of whoever does it (the owner, a hired crew, or the organization's workers; hired labor is paid at the profile wage). Hours are credited, backlog carried and condition steps taken exactly as in sections 3 and 4; there is no new deterioration schedule, and **no household allowance is charged to an absent household**. Abandonment and title are unchanged (F22E: one full maintenance year without contact, occupation or maintenance gives grounds for a claim, never automatic loss). Family house R: market profile 82 hours, disrupted-market profile 140, no-market profile 200. Examples: a market profile house vacant from day 183 owes 41.11 hours; a disrupted-market profile house empty for one day owes 0.38 hour; a no-market profile house empty for the first 120 days owes 65.75 hours (40 hours done is 60.8%, so 25.75 hours carry as backlog); a no-market profile house with 70 unoccupied days over three changes owes 38.36 hours. **Leased residence (N-2, 2026-12-09, PROPOSED).** The exemption does not create a rental market or a maintenance fee. Where such a residence is leased (an exceptional arrangement), the owner or lessor is responsible for its routine maintenance unless the lease records that the tenant supplies the maintenance labor; any such labor is counted once against the same 60-worker-day allowance and is never added to the rent. F22G section 12 applies the same rule to the reference rent, which therefore carries no separate upkeep term for these residences.
~~~~

### Base line 299

Before:

~~~~
2. **Repair labor.** Degraded to usable: **25%** of the building's construction hours. Unusable to usable: **50%**. The hours are the era-adjusted construction hours of F22D. Damage on an already degraded building that the event states as unusable is repaired at the single 50% figure, never 25% plus 50%.
~~~~

After:

~~~~
2. **Repair labor.** Degraded to usable: **25%** of the building's construction hours. Unusable to usable: **50%**. The hours are the profile-adjusted construction hours of F22D. Damage on an already degraded building that the event states as unusable is repaired at the single 50% figure, never 25% plus 50%.
~~~~

### Base line 300

Before:

~~~~
3. **The repair is a project of its own size.** Place the repair hours on the F22D ladder: the scale gives the crew maximum (F22D 6.3), the competency level and the elapsed time (hours ÷ (crew × 8), plus curing only where the repair uses a curing material). Example, family house: Core degraded 205 hours (scale 6, crew 4, level IV, 6.4 days) and unusable 410 hours (scale 7, crew 6, level V, 8.5 days); Signal Lost 350 hours (10.9 days) and 700 hours (14.6 days); Dead Zone 500 hours (scale 7, crew 6, 10.4 days) and 1,000 hours (20.8 days).
~~~~

After:

~~~~
3. **The repair is a project of its own size.** Place the repair hours on the F22D ladder: the scale gives the crew maximum (F22D 6.3), the competency level and the elapsed time (hours ÷ (crew × 8), plus curing only where the repair uses a curing material). Example, family house: market profile degraded 205 hours (scale 6, crew 4, level IV, 6.4 days) and unusable 410 hours (scale 7, crew 6, level V, 8.5 days); disrupted-market profile 350 hours (10.9 days) and 700 hours (14.6 days); no-market profile 500 hours (scale 7, crew 6, 10.4 days) and 1,000 hours (20.8 days).
~~~~

### Base line 302

Before:

~~~~
5. **Destroyed.** A building the event records as destroyed cannot be repaired; it is rebuilt by the existing construction procedure at its full F22D hours (family house: Core 820 hours, 17.1 days; Signal Lost 1,400 hours, 21.9 days; Dead Zone 2,000 hours, 31.2 days). No recoverable materials are awarded automatically (section 6b, salvage).
~~~~

After:

~~~~
5. **Destroyed.** A building the event records as destroyed cannot be repaired; it is rebuilt by the existing construction procedure at its full F22D hours (family house: market profile 820 hours, 17.1 days; disrupted-market profile 1,400 hours, 21.9 days; no-market profile 2,000 hours, 31.2 days). No recoverable materials are awarded automatically (section 6b, salvage).
~~~~

### Base line 332

Before:

~~~~
Core and Signal Lost cost in dollars at F18 quotes; Dead Zone in labor-days at the approved wages or goods. Nothing converts between systems. Review intervals are unchanged (weekly in Signal Lost, monthly in Dead Zone); the annual assessment is tracked across them.
~~~~

After:

~~~~
market and disrupted-market profiles cost in dollars at F18 quotes; no-market profile in labor-days at the approved wages or goods. Nothing converts between systems. Review intervals are unchanged (weekly in disrupted-market profile, monthly in no-market profile); the annual assessment is tracked across them.
~~~~

### Base line 341

Before:

~~~~
Status: **Bases of holding and era procedures approved by the author (2026-12-07); amendments below are author-directed; the Dead Zone claim ladder details remain PROPOSED (P).** It extends the property record of F22A, adds no dice, no new prices and no new numbers, and reuses F16 attitudes and standing (-10 to +10), F16A consequences, F18 transactions, F22B routes and the F22C maintenance year. No property-law simulation.
~~~~

After:

~~~~
Status: **Bases of holding and era procedures approved by the author (2026-12-07); amendments below are author-directed; the no-market profile claim ladder details remain PROPOSED (P).** It extends the property record of F22A, adds no dice, no new prices and no new numbers, and reuses F16 attitudes and standing (-10 to +10), F16A consequences, F18 transactions, F22B routes and the F22C maintenance year. No property-law simulation.
~~~~

### Base line 355

Before:

~~~~
## 3. Dead Zone claim ladder
~~~~

After:

~~~~
## 3. no-market profile claim ladder
~~~~

### Base line 404

Before:

~~~~
| power | power unit = 1 kW installed for 8 operating hours (P) | 0 | 2 | electrical competency: G-071 Electrical fundamentals, SL-G-011 in Signal Lost temporary installations, DZ-G-047 in the Dead Zone (F22D 6.4b, decision D1) | fuel, sun or flow |
~~~~

After:

~~~~
| power | power unit = 1 kW installed for 8 operating hours (P) | 0 | 2 | electrical competency: G-071 Electrical fundamentals, SL-G-011 in disrupted-market profile temporary installations, DZ-G-047 in the no-market profile (F22D 6.4b, decision D1) | fuel, sun or flow |
~~~~

### Base line 492

Before:

~~~~
**Sanitation is a declared condition (D3).** A facility and the settlement record each state whether sanitation is **served** (a latrine pit and shelter, a septic or sanitation system of F22D 6.4, or an era-equivalent, serves them) or **not served**. No sanitation function or installed units are required. Where the GM or the players do record sanitation units (one unit meets one day's need of 10 people, the restated §8.4 rule), the sanitation service can be rated like the other services; where none are recorded it stays a declared condition. A medical or food function needs sanitation served (see the need table).
~~~~

After:

~~~~
**Sanitation is a declared condition (D3).** A facility and the settlement record each state whether sanitation is **served** (a latrine pit and shelter, a septic or sanitation system of F22D 6.4, or an profile-equivalent, serves them) or **not served**. No sanitation function or installed units are required. Where the GM or the players do record sanitation units (one unit meets one day's need of 10 people, the restated §8.4 rule), the sanitation service can be rated like the other services; where none are recorded it stays a declared condition. A medical or food function needs sanitation served (see the need table).
~~~~

### Base line 494

Before:

~~~~
**Closed utility list (D3).** Utilities are exactly **water, sanitation and power**. No other utility category exists. A **utility** is a continuing supply delivered by installed infrastructure (a well or water line, a sanitation system, a power installation, or an era-equivalent service such as the Core lifestyle supply of F18A). A **consumable** is stock that is used up (food, fuel, medical supplies, feed, materials, hauled water in containers) and is counted in the input-supported term of section 1. Water delivered by a well or line is a utility; water carried and stored is a consumable.
~~~~

After:

~~~~
**Closed utility list (D3).** Utilities are exactly **water, sanitation and power**. No other utility category exists. A **utility** is a continuing supply delivered by installed infrastructure (a well or water line, a sanitation system, a power installation, or an profile-equivalent service such as the Core lifestyle supply of F18A). A **consumable** is stock that is used up (food, fuel, medical supplies, feed, materials, hauled water in containers) and is counted in the input-supported term of section 1. Water delivered by a well or line is a utility; water carried and stored is a consumable.
~~~~

### Base line 496

Before:

~~~~
**Utility need table (D3, Proposed).** A function needs a utility when this table says so or when the facility record declares it. The zero-capacity rule in section 1 applies only to a utility a function needs and that is absent (Signal Lost utilities can fail by a recorded event, F22B 4; Dead Zone facilities have no utility unless the record declares one).
~~~~

After:

~~~~
**Utility need table (D3, Proposed).** A function needs a utility when this table says so or when the facility record declares it. The zero-capacity rule in section 1 applies only to a utility a function needs and that is absent (disrupted-market profile utilities can fail by a recorded event, F22B 4; no-market profile facilities have no utility unless the record declares one).
~~~~

### Base line 516

Before:

~~~~
**Standard play.** Each utility a facility needs is in one of three states, set once and changed only by events: **Available** (normal operation), **Limited** (restricted service or meaningful shortage: a function that needs it runs at half capacity, the degraded factor of F22C) and **Unavailable** (service failure or loss: a function that needs it stops). The utilities are the closed list of section 8: water, sanitation and power. Fuel is a consumable and communications are equipment and services under their existing rules; their importance is unchanged. Residential use is not tracked: a home needs no utility accounting, and a shortage there is handled by the F20 survival conditions and the story, not by a calculation. Core utilities are Available unless an event disrupts them (inside the F18A lifestyle); Signal Lost utilities are set by recorded events and may fail (F22B 4); Dead Zone utilities are whatever infrastructure actually exists (a well gives water Available, no well means Unavailable), so survival pressure stays.
~~~~

After:

~~~~
**Standard play.** Each utility a facility needs is in one of three states, set once and changed only by events: **Available** (normal operation), **Limited** (restricted service or meaningful shortage: a function that needs it runs at half capacity, the degraded factor of F22C) and **Unavailable** (service failure or loss: a function that needs it stops). The utilities are the closed list of section 8: water, sanitation and power. Fuel is a consumable and communications are equipment and services under their existing rules; their importance is unchanged. Residential use is not tracked: a home needs no utility accounting, and a shortage there is handled by the F20 survival conditions and the story, not by a calculation. market profile utilities are Available unless an event disrupts them (inside the F18A lifestyle); disrupted-market profile utilities are set by recorded events and may fail (F22B 4); no-market profile utilities are whatever infrastructure actually exists (a well gives water Available, no well means Unavailable), so survival pressure stays.
~~~~

### Base line 532

Before:

~~~~
Status: **Proposed (P), not canonical.** The Core wage mapping was approved as a provisional wage reference on 2026-12-09 (DR-12, Option B). The rent procedure was approved provisionally by the author on 2026-12-09 (DR-11, Option B): all values and formulas are preserved, it is not economically validated or balanced, and the findings in section 8 are unresolved. Developed under the author's decision of 2026-12-07 that rejected the universal lease formula (price / 120 months + upkeep) in F22B. It supplies standardized valuation and rental **reference procedures** for review, so that rent and value do not depend on arbitrary GM pricing. Parameters marked P are assumptions for approval. No dollar is converted to VU and no VU to dollars.
~~~~

After:

~~~~
Status: **Proposed (P), not canonical.** The market profile wage mapping was approved as a provisional wage reference on 2026-12-09 (DR-12, Option B). The rent procedure was approved provisionally by the author on 2026-12-09 (DR-11, Option B): all values and formulas are preserved, it is not economically validated or balanced, and the findings in section 8 are unresolved. Developed under the author's decision of 2026-12-07 that rejected the universal lease formula (price / 120 months + upkeep) in F22B. It supplies standardized valuation and rental **reference procedures** for review, so that rent and value do not depend on arbitrary GM pricing. Parameters marked P are assumptions for approval. No dollar is converted to VU and no VU to dollars.
~~~~

### Base line 535

Before:

~~~~
Purchase, rental, lease, custody, cooperative ownership, labor agreements and recognized claims all remain (F22B section 2, F22E). **Core** transactions are in dollars. **Signal Lost** uses dollars where a market works, and agreements, custody and emergency allocation where it does not. **Dead Zone** uses claims, custody, barter, labor, cooperative ownership and negotiated leases (leases are allowed). The procedures below give a **reference** the parties can start from or the GM can check a price against; any agreed price, a recorded sale or a settlement ruling takes precedence.
~~~~

After:

~~~~
Purchase, rental, lease, custody, cooperative ownership, labor agreements and recognized claims all remain (F22B section 2, F22E). **Core** transactions are in dollars. **disrupted-market profile** uses dollars where a market works, and agreements, custody and emergency allocation where it does not. **no-market profile** uses claims, custody, barter, labor, cooperative ownership and negotiated leases (leases are allowed). The procedures below give a **reference** the parties can start from or the GM can check a price against; any agreed price, a recorded sale or a settlement ruling takes precedence.
~~~~

### Base line 539

Before:

~~~~
- **Wage by era:** Dead Zone uses the approved VU scale 2, 3, 5, 8, 12 per 8-hour day. Core and Signal Lost use the reference wage table of section 9a (approved 2026-12-09), calibrated to the F18A net monthly income bands as a dollar wage (monthly income divided by 21.7 working days; the mapping of levels to bands is P: level 1 bottom of Entry, 2 Entry midpoint, 3 Skilled, 4 Experienced, 5 Senior midpoint). It is a net take-home reference; employer cost is not modelled.
~~~~

After:

~~~~
- **Wage by profile:** no-market profile uses the approved VU scale 2, 3, 5, 8, 12 per 8-hour day. market and disrupted-market profiles use the reference wage table of section 9a (approved 2026-12-09), calibrated to the F18A net monthly income bands as a dollar wage (monthly income divided by 21.7 working days; the mapping of levels to bands is P: level 1 bottom of Entry, 2 Entry midpoint, 3 Skilled, 4 Experienced, 5 Senior midpoint). It is a net take-home reference; employer cost is not modelled.
~~~~

### Base line 540

Before:

~~~~
- **Materials:** a separate term, quantity times unit value, from F18 quotes (Core, Signal Lost) or the approved Dead Zone framework (VU). Approved unit values for construction materials do not exist for most materials (F22H valuations are held, RF-07), so every value below is a **labor-only lower bound (floor)**; the sensitivity column that adds materials at 50% of labor is an **illustration, never a default** (section 13).
~~~~

After:

~~~~
- **Materials:** a separate term, quantity times unit value, from F18 quotes (market profile, disrupted-market profile) or the approved no-market profile framework (VU). Approved unit values for construction materials do not exist for most materials (F22H valuations are held, RF-07), so every value below is a **labor-only lower bound (floor)**; the sensitivity column that adds materials at 50% of labor is an **illustration, never a default** (section 13).
~~~~

### Base line 545

Before:

~~~~
- **Land:** Dead Zone cultivated land has a use value from yield (sections 5 and 10), used in Dead Zone only. Core and Signal Lost land is valued by the **recorded land quote** of section 11, a dollar amount in the property record; there is no reference price table.
~~~~

After:

~~~~
- **Land:** no-market profile cultivated land has a use value from yield (sections 5 and 10), used in no-market profile only. market and disrupted-market profiles land is valued by the **recorded land quote** of section 11, a dollar amount in the property record; there is no reference price table.
~~~~

### Base line 557

Before:

~~~~
**Replacement value** = (mixed-crew labor value + materials) × condition. **Cost rent per year** = (replacement value × (1 / service life + owner return) + annual upkeep) × market state, where annual upkeep is **zero for a qualifying single-household residence** (section 12) and the F22C amount for every other facility. Service life: timber frame 40 years, masonry or mortar 60, earthen 30, concrete 80 (P). Owner return 2% a year (P). **Reference rent** = the cost rent, limited for a productive facility to **25% of the annual productive value** of its installed capacity (stations × 266 usable days × the level III wage; P). Where that ceiling is below the cost rent, the facility cannot be leased on a commercial basis and the realistic arrangement is custody, cooperative ownership or a labor agreement. A purchase price is the replacement value of the improvements; a lease or rent is the reference rent of the improvements. Land is a separate term (section 11 for Core and Signal Lost, sections 5 and 10 for Dead Zone). No formula divides price by a fixed number of months.
~~~~

After:

~~~~
**Replacement value** = (mixed-crew labor value + materials) × condition. **Cost rent per year** = (replacement value × (1 / service life + owner return) + annual upkeep) × market state, where annual upkeep is **zero for a qualifying single-household residence** (section 12) and the F22C amount for every other facility. Service life: timber frame 40 years, masonry or mortar 60, earthen 30, concrete 80 (P). Owner return 2% a year (P). **Reference rent** = the cost rent, limited for a productive facility to **25% of the annual productive value** of its installed capacity (stations × 266 usable days × the level III wage; P). Where that ceiling is below the cost rent, the facility cannot be leased on a commercial basis and the realistic arrangement is custody, cooperative ownership or a labor agreement. A purchase price is the replacement value of the improvements; a lease or rent is the reference rent of the improvements. Land is a separate term (section 11 for market and disrupted-market profiles, sections 5 and 10 for no-market profile). No formula divides price by a fixed number of months.
~~~~

### Base line 569

Before:

~~~~
## 5. Dead Zone land use value
~~~~

After:

~~~~
## 5. no-market profile land use value
~~~~

### Base line 573

Before:

~~~~
1. Core labor-only rents are far below real-world market rents because land and materials are omitted. For Core and Signal Lost the reference is a **floor**; a quoted or comparable rent governs where one exists.
~~~~

After:

~~~~
1. market profile labor-only rents are far below real-world market rents because land and materials are omitted. For market and disrupted-market profiles the reference is a **floor**; a quoted or comparable rent governs where one exists.
~~~~

### Base line 574

Before:

~~~~
2. Dead Zone rent for a house is 13.8 level III worker-days a year (0.05 of the 266 usable days; 0.09 of the 159.6 productive days left after household work, RF-86) before land and materials (N-2; it was 44.2 worker-days with the separate upkeep charge).
~~~~

After:

~~~~
2. no-market profile rent for a house is 13.8 level III worker-days a year (0.05 of the 266 usable days; 0.09 of the 159.6 productive days left after household work, RF-86) before land and materials (N-2; it was 44.2 worker-days with the separate upkeep charge).
~~~~

### Base line 579

Before:

~~~~
Approve or change the service lives, the owner return, the 25% ceiling, the 25% landlord share and the Core wage mapping. (Core and Signal Lost land: decided, section 11.) Validation is on residential, commercial, agricultural and industrial examples above; the author's review is requested before anything is approved.
~~~~

After:

~~~~
Approve or change the service lives, the owner return, the 25% ceiling, the 25% landlord share and the market profile wage mapping. (market and disrupted-market profiles land: decided, section 11.) Validation is on residential, commercial, agricultural and industrial examples above; the author's review is requested before anything is approved.
~~~~

### Base line 584

Before:

~~~~
**Rent examples and the productive-value cap** (Core in dollars a year, Dead Zone in VU a year):
~~~~

After:

~~~~
**Rent examples and the productive-value cap** (market profile in dollars a year, no-market profile in VU a year):
~~~~

### Base line 590

Before:

~~~~
**Why the cap never binds.** Productive value is defined only for facilities with a workshop function (stations × 266 days × the level III wage). That is 3 of the 14 mapped facilities (workshop, office, industrial hall) and 2 of the 5 examples; for the family house, kitchen and barn it is not defined, so no cap is evaluated and the reference rent equals the cost rent. For the three facilities where it is defined the cap is 3.8 to 11.5 times the cost rent (cap to cost rent: workshop / Core 11.5; workshop / Dead Zone 4.8; office / Core 9.0; office / Dead Zone 3.8; industrial hall / Core 10.5; industrial hall / Dead Zone 4.4), and still at least 1.9 times at the highest F18C market state (x2). The cap would bind only if the installed worker-stations were fewer than the reciprocal of that ratio of the current count. The result therefore comes from the definition (a narrow productive value) and from the structure (rent per station is a small fraction of 25% of a full year's level III wage), not from one example input. The cap and its definition are not changed.
~~~~

After:

~~~~
**Why the cap never binds.** Productive value is defined only for facilities with a workshop function (stations × 266 days × the level III wage). That is 3 of the 14 mapped facilities (workshop, office, industrial hall) and 2 of the 5 examples; for the family house, kitchen and barn it is not defined, so no cap is evaluated and the reference rent equals the cost rent. For the three facilities where it is defined the cap is 3.8 to 11.5 times the cost rent (cap to cost rent: workshop / market profile 11.5; workshop / no-market profile 4.8; office / market profile 9.0; office / no-market profile 3.8; industrial hall / market profile 10.5; industrial hall / no-market profile 4.4), and still at least 1.9 times at the highest F18C market state (x2). The cap would bind only if the installed worker-stations were fewer than the reciprocal of that ratio of the current count. The result therefore comes from the definition (a narrow productive value) and from the structure (rent per station is a small fraction of 25% of a full year's level III wage), not from one example input. The cap and its definition are not changed.
~~~~

### Base line 592

Before:

~~~~
**Materials.** F22G adds materials at 50% of labor as a sensitivity only. F22H (Proposed, not approved) takes off the Dead Zone family house at 3050 VU of materials, or 1550 without building wire, which is 2.00 and 1.02 times the labor value of 1525 VU. Effect on the Dead Zone family house cost rent (labor-only 69 VU a year after N-2; 221 before it):
~~~~

After:

~~~~
**Materials.** F22G adds materials at 50% of labor as a sensitivity only. F22H (Proposed, not approved) takes off the no-market profile family house at 3050 VU of materials, or 1550 without building wire, which is 2.00 and 1.02 times the labor value of 1525 VU. Effect on the no-market profile family house cost rent (labor-only 69 VU a year after N-2; 221 before it):
~~~~

### Base line 600

Before:

~~~~
No F22H ratio is substituted: F22H is Proposed, its take-off exists only for the family house and only in Dead Zone VU, and Core has no dollar material prices (RF-07), so no Core comparison is possible. Labor-only rents are floors.
~~~~

After:

~~~~
No F22H ratio is substituted: F22H is Proposed, its take-off exists only for the family house and only in no-market profile VU, and market profile has no dollar material prices (RF-07), so no market profile comparison is possible. Labor-only rents are floors.
~~~~

### Base line 608

Before:

~~~~
**Affordability (Dead Zone, one level 1 worker, full employment).** Sources: wages 2, 3, 5, 8 and 12 VU a day (approved), at most 159.6 paid days a year (F20A: 266 usable days less the 40% household share; corrected from 266 on 2026-12-09, RF-86), rent of the family house 69 VU a year (section 4), grain 1.33 VU per ration at 365 rations per person per year (486.67 VU). Earnings, rent and grain are all annual figures, so the periods are compatible, and the worker is the same. The household is **not** the same: the rent is for the family house, which houses 5 persons, while the grain is for one person. For one level 1 worker the reported figures reproduce:
~~~~

After:

~~~~
**Affordability (no-market profile, one level 1 worker, full employment).** Sources: wages 2, 3, 5, 8 and 12 VU a day (approved), at most 159.6 paid days a year (F20A: 266 usable days less the 40% household share; corrected from 266 on 2026-12-09, RF-86), rent of the family house 69 VU a year (section 4), grain 1.33 VU per ration at 365 rations per person per year (486.67 VU). Earnings, rent and grain are all annual figures, so the periods are compatible, and the worker is the same. The household is **not** the same: the rent is for the family house, which houses 5 persons, while the grain is for one person. For one level 1 worker the reported figures reproduce:
~~~~

### Base line 620

Before:

~~~~
**Findings (RF-56 to RF-61, historical before §§13–17. RF-57 has a valuation rule with missing quantities. RF-58 is settled by D5 and RF-59/60 closed by Block 2. Retain RF-56/61 for review):** RF-56 the productive-value cap never binds and is defined for 3 of 14 facilities; RF-57 materials are understated and the F22H reconciliation is unresolved; RF-58 possible upkeep and depreciation overlap (up to 17.2% of the rent for the facilities that carry an upkeep term; 55.6% for the qualifying residence, which carries none); RF-59 Dead Zone housing rent is 21.6% of a level 1 worker's earnings at the 159.6-day paid ceiling (69.2% before N-2, ); RF-60 rent plus grain for one person is 174.1% of those earnings (221.7% before N-2, 133.0% at 266 days; a different household basis for rent and grain); RF-61 the Core wage mapping repeats the level 1 and 2 inversion (RF-32) in dollars.
~~~~

After:

~~~~
**Findings (RF-56 to RF-61, historical before §§13–17. RF-57 has a valuation rule with missing quantities. RF-58 is settled by D5 and RF-59/60 closed by Block 2. Retain RF-56/61 for review):** RF-56 the productive-value cap never binds and is defined for 3 of 14 facilities; RF-57 materials are understated and the F22H reconciliation is unresolved; RF-58 possible upkeep and depreciation overlap (up to 17.2% of the rent for the facilities that carry an upkeep term; 55.6% for the qualifying residence, which carries none); RF-59 no-market profile housing rent is 21.6% of a level 1 worker's earnings at the 159.6-day paid ceiling (69.2% before N-2, ); RF-60 rent plus grain for one person is 174.1% of those earnings (221.7% before N-2, 133.0% at 266 days; a different household basis for rent and grain); RF-61 the market profile wage mapping repeats the level 1 and 2 inversion (RF-32) in dollars.
~~~~

### Base line 622

Before:

~~~~
## 9. Author decision DR-12: Core wage mapping (2026-12-09)
~~~~

After:

~~~~
## 9. Author decision DR-12: market profile wage mapping (2026-12-09)
~~~~

### Base line 623

Before:

~~~~
**Decision (Option B).** The Core and Signal Lost daily reference wage stays **daily wage = F18A net monthly take-home income ÷ 21.7 working days**, with the F18A bands, the divisor, the level assignments, every wage value, the construction labor costs and the DR-11 rents unchanged. It is a **provisional wage reference**, not a validated occupational or competency-based compensation system.
~~~~

After:

~~~~
**Decision (Option B).** The market and disrupted-market profiles daily reference wage stays **daily wage = F18A net monthly take-home income ÷ 21.7 working days**, with the F18A bands, the divisor, the level assignments, every wage value, the construction labor costs and the DR-11 rents unchanged. It is a **provisional wage reference**, not a validated occupational or competency-based compensation system.
~~~~

### Base line 635

Before:

~~~~
Levels 1 and 2 share the Entry band: level 1 takes its bottom ($2,200) and level 2 its midpoint ($2,600), a premium of $18.44 a day (18.2%). Every monthly figure matches the stated rule against the F18A band (Skilled 3,000 to 4,500 gives 3,750; Experienced 4,500 to 7,000 gives 5,750; Senior 7,000 to 11,000 gives 9,000). **Rounding:** no source stated a convention when DR-12 was recorded; section 9a (2026-12-09) adopts cents, halves up. No value lies on a half-cent boundary, so no value changed. The blended Core wages (110.60, 113.37, 127.77, 160.14, 214.87) and the family house Core rent as of that decision (the value as of that decision was superseded; the current value is in section 12: 991) were unchanged by DR-12 itself.
~~~~

After:

~~~~
Levels 1 and 2 share the Entry band: level 1 takes its bottom ($2,200) and level 2 its midpoint ($2,600), a premium of $18.44 a day (18.2%). Every monthly figure matches the stated rule against the F18A band (Skilled 3,000 to 4,500 gives 3,750; Experienced 4,500 to 7,000 gives 5,750; Senior 7,000 to 11,000 gives 9,000). **Rounding:** no source stated a convention when DR-12 was recorded; section 9a (2026-12-09) adopts cents, halves up. No value lies on a half-cent boundary, so no value changed. The blended market profile wages (110.60, 113.37, 127.77, 160.14, 214.87) and the family house market profile rent as of that decision (the value as of that decision was superseded; the current value is in section 12: 991) were unchanged by DR-12 itself.
~~~~

### Base line 639

Before:

~~~~
**Signal Lost.** The earlier wage-source gap was settled by §9a. Use the inherited dollar reference for valuation, the actual employment record for earnings and F18 Block 4 for payment. Do not apply a scarcity multiplier to the wage table.
~~~~

After:

~~~~
**disrupted-market profile.** The earlier wage-source gap was settled by §9a. Use the inherited dollar reference for valuation, the actual employment record for earnings and F18 Block 4 for payment. Do not apply a scarcity multiplier to the wage table.
~~~~

### Base line 641

Before:

~~~~
**Working days.** The divisor of 21.7 days a month is 260.4 days a year (about a five-day week, 260 ÷ 12 = 21.67). The 266 usable days of F20A are 365 × 6/7 × 85% = 265.93, rounded to 266 (six working days in seven, 15% lost to weather, illness and travel), which is 22.1667 days a month. The difference is 5.6 days a year (2.15%). They are different assumptions made for different purposes (paid days implied by monthly pay, and usable agricultural days), not a reconciled pair. Effects: construction labor cost is hours ÷ 8 × the daily wage and does not use a day count, so replacement values and rents are unaffected. The F22G productive value multiplies the Core level III wage by 266 days, giving $45,967 a year against $45,000 implied by the monthly income (+2.15%); that ceiling never binds (RF-56). Neither divisor is replaced.
~~~~

After:

~~~~
**Working days.** The divisor of 21.7 days a month is 260.4 days a year (about a five-day week, 260 ÷ 12 = 21.67). The 266 usable days of F20A are 365 × 6/7 × 85% = 265.93, rounded to 266 (six working days in seven, 15% lost to weather, illness and travel), which is 22.1667 days a month. The difference is 5.6 days a year (2.15%). They are different assumptions made for different purposes (paid days implied by monthly pay, and usable agricultural days), not a reconciled pair. Effects: construction labor cost is hours ÷ 8 × the daily wage and does not use a day count, so replacement values and rents are unaffected. The F22G productive value multiplies the market profile level III wage by 266 days, giving $45,967 a year against $45,000 implied by the monthly income (+2.15%); that ceiling never binds (RF-56). Neither divisor is replaced.
~~~~

### Base line 643

Before:

~~~~
**Findings (RF-62 to RF-68, as first recorded; RF-62 and RF-64 were decided in section 9a. Follow section 9a for the separate day bases and half-up cent rounding. RF-65 and RF-67 remain tracked alongside RF-63/66/68):** RF-62 occupational income used as a competency-level wage with no conversion authority (blocking for wage-system validation); RF-63 levels 1 and 2 share one band and differ only by the bottom or midpoint rule; RF-64 Signal Lost wages have no independent source or adoption rule (blocking); RF-65 21.7 versus 266 working days; RF-66 the 21.7 divisor has no canonical source and F18A bands include part-time work; RF-67 no rounding convention is stated; RF-68 F18A bands are 2026 US single-adult levels adjusted by a GM local factor that F22G does not apply.
~~~~

After:

~~~~
**Findings (RF-62 to RF-68, as first recorded; RF-62 and RF-64 were decided in section 9a. Follow section 9a for the separate day bases and half-up cent rounding. RF-65 and RF-67 remain tracked alongside RF-63/66/68):** RF-62 occupational income used as a competency-level wage with no conversion authority (blocking for wage-system validation); RF-63 levels 1 and 2 share one band and differ only by the bottom or midpoint rule; RF-64 disrupted-market profile wages have no independent source or adoption rule (blocking); RF-65 21.7 versus 266 working days; RF-66 the 21.7 divisor has no canonical source and F18A bands include part-time work; RF-67 no rounding convention is stated; RF-68 F18A bands are 2026 US single-adult levels adjusted by a GM local factor that F22G does not apply.
~~~~

### Base line 645

Before:

~~~~
## 9a. Author decisions RF-62 and RF-64: reference wage table and Signal Lost inheritance (2026-12-09, Option B)
~~~~

After:

~~~~
## 9a. Author decisions RF-62 and RF-64: reference wage table and disrupted-market profile inheritance (2026-12-09, Option B)
~~~~

### Base line 646

Before:

~~~~
**Core daily reference wage table (approved reference figures; playtest pending).** The daily reference wage for work requiring competency level I to V is:
~~~~

After:

~~~~
**market profile daily reference wage table (approved reference figures; playtest pending).** The daily reference wage for work requiring competency level I to V is:
~~~~

### Base line 660

Before:

~~~~
- **Separate from the 266 days.** The 21.7 paid days a month convert monthly pay to a daily figure. The 266 usable agricultural days (F20A) are a separate allowance used for agricultural and Dead Zone time budgets. Neither replaces the other.
~~~~

After:

~~~~
- **Separate from the 266 days.** The 21.7 paid days a month convert monthly pay to a daily figure. The 266 usable agricultural days (F20A) are a separate allowance used for agricultural and no-market profile time budgets. Neither replaces the other.
~~~~

### Base line 661

Before:

~~~~
- **Dead Zone.** Unchanged: 2, 3, 5, 8 and 12 VU per labor day (F18). No dollar is converted to VU or the reverse.
~~~~

After:

~~~~
- **no-market profile.** Unchanged: 2, 3, 5, 8 and 12 VU per labor day (F18). No dollar is converted to VU or the reverse.
~~~~

### Base line 663

Before:

~~~~
**Signal Lost wages.** Signal Lost inherits the Core daily reference wage table in nominal dollars. Where the GM's employment record establishes a different wage for a position, the recorded wage takes precedence. There is no universal numerical cap on that discretion; the wage must be explicitly recorded. No wage is scaled automatically by scarcity, inflation, emergency conditions or F18C market-state factors. Falling purchasing power when prices rise is an accepted feature of Signal Lost. Employment availability, the wage agreed and whether it is actually paid are three separate matters: this section sets only a default wage; availability and payment reliability stay with the GM's employment record.
~~~~

After:

~~~~
**disrupted-market profile wages.** disrupted-market profile inherits the market profile daily reference wage table in nominal dollars. Where the GM's employment record establishes a different wage for a position, the recorded wage takes precedence. There is no universal numerical cap on that discretion; the wage must be explicitly recorded. No wage is scaled automatically by scarcity, inflation, emergency conditions or F18C market-state factors. Falling purchasing power when prices rise is an accepted feature of disrupted-market profile. Employment availability, the wage agreed and whether it is actually paid are three separate matters: this section sets only a default wage; availability and payment reliability stay with the GM's employment record.
~~~~

### Base line 665

Before:

~~~~
**What this resolves.** RF-62 (no conversion authority for the level wages) and RF-64 (no independent source or adoption rule for Signal Lost wages). RF-63, RF-65, RF-66, RF-67 and RF-68 remain separately tracked and are not closed by this decision.
~~~~

After:

~~~~
**What this resolves.** RF-62 (no conversion authority for the level wages) and RF-64 (no independent source or adoption rule for disrupted-market profile wages). RF-63, RF-65, RF-66, RF-67 and RF-68 remain separately tracked and are not closed by this decision.
~~~~

### Base line 667

Before:

~~~~
## 10. Author decision DR-13: Dead Zone land value (2026-12-09)
~~~~

After:

~~~~
## 10. Author decision DR-13: no-market profile land value (2026-12-09)
~~~~

### Base line 668

Before:

~~~~
**Decision (Option B).** The Dead Zone land use value stays **landlord share (25%) x net rations per cultivated acre x 1 VU per ration**, giving **144 VU per cultivated acre per year** and **96 VU per held acre** (1.5 held acres per cultivated acre). It is **provisionally approved, not validated or reconciled**. The 25% share is an **unsourced, adjustable gameplay assumption**, not a historically or economically validated standard. No share, yield, fallow, wage or food-price value is changed; every figure below derives from the canonical agriculture model.
~~~~

After:

~~~~
**Decision (Option B).** The no-market profile land use value stays **landlord share (25%) x net rations per cultivated acre x 1 VU per ration**, giving **144 VU per cultivated acre per year** and **96 VU per held acre** (1.5 held acres per cultivated acre). It is **provisionally approved, not validated or reconciled**. The 25% share is an **unsourced, adjustable gameplay assumption**, not a historically or economically validated standard. No share, yield, fallow, wage or food-price value is changed; every figure below derives from the canonical agriculture model.
~~~~

### Base line 705

Before:

~~~~
**Valuation basis.** Land is valued here at the ration anchor (1 VU per ration). At the Dead Zone catalogue's own prices per ration equivalent (grain 1.3333, beans 1.6129, potatoes 4.2857 VU) the same net acre is worth 1241 VU and a 25% share 310 VU, 2.2 times the anchor value; the two valuations are not reconciled and are part of DR-26. **Cultivated against held:** the 144 VU is per cultivated acre and the 96 VU per held acre; this section does not say which acreage a lease charges for, and the 1.5 fallow factor is an ASSUMPTION; forage land for draft animals is outside both.
~~~~

After:

~~~~
**Valuation basis.** Land is valued here at the ration anchor (1 VU per ration). At the no-market profile catalogue's own prices per ration equivalent (grain 1.3333, beans 1.6129, potatoes 4.2857 VU) the same net acre is worth 1241 VU and a 25% share 310 VU, 2.2 times the anchor value; the two valuations are not reconciled and are part of DR-26. **Cultivated against held:** the 144 VU is per cultivated acre and the 96 VU per held acre; this section does not say which acreage a lease charges for, and the 1.5 fallow factor is an ASSUMPTION; forage land for draft animals is outside both.
~~~~

### Base line 707

Before:

~~~~
**Findings (RF-69 to RF-74, all unresolved for final publication review):** RF-69 the 25% landlord share is unsourced; RF-70 farming returns are 18.1 to 24.2 times the level 1 wage per field-day (10.9 to 14.5 times per worker-year) at any share (blocking for economic-system validation); RF-71 gross, net, landlord and labor figures are different economic quantities and the model has no capital or cash cost; RF-72 cultivated against held acreage and the leased unit are undefined; RF-73 ration-anchor and catalogue-price valuations differ by 2.2 times; RF-74 "field laborer" at "3 VU" in section 5 is not mapped to a competency level and is the level 2 wage, not level 1. RF-06, RF-21, RF-23 and RF-24 (affordability; RF-22 closed by D-P4-03) and RF-08 (no Core or Signal Lost land procedure) stay as recorded. DR-11 rents and DR-12 wages are unchanged. DR-26 is the root-cause review.
~~~~

After:

~~~~
**Findings (RF-69 to RF-74, all unresolved for final publication review):** RF-69 the 25% landlord share is unsourced; RF-70 farming returns are 18.1 to 24.2 times the level 1 wage per field-day (10.9 to 14.5 times per worker-year) at any share (blocking for economic-system validation); RF-71 gross, net, landlord and labor figures are different economic quantities and the model has no capital or cash cost; RF-72 cultivated against held acreage and the leased unit are undefined; RF-73 ration-anchor and catalogue-price valuations differ by 2.2 times; RF-74 "field laborer" at "3 VU" in section 5 is not mapped to a competency level and is the level 2 wage, not level 1. RF-06, RF-21, RF-23 and RF-24 (affordability; RF-22 closed by D-P4-03) and RF-08 (no market profile or disrupted-market profile land procedure) stay as recorded. DR-11 rents and DR-12 wages are unchanged. DR-26 is the root-cause review.
~~~~

### Base line 709

Before:

~~~~
## 11. Author decision RF-08: Core and Signal Lost land quote (2026-12-09, Option A)
~~~~

After:

~~~~
## 11. Author decision RF-08: market and disrupted-market profiles land quote (2026-12-09, Option A)
~~~~

### Base line 710

Before:

~~~~
**Status: author-approved decision, Proposed procedure (no land values exist or are invented).** Core and Signal Lost land has no reference price. Its value is an explicit **land quote** recorded on the property record before any sale or lease that includes land. Dead Zone land (sections 5 and 10, VU, yield-based) is not used in Core or Signal Lost, and no quote is converted to VU.
~~~~

After:

~~~~
**Status: author-approved decision, Proposed procedure (no land values exist or are invented).** market and disrupted-market profiles land has no reference price. Its value is an explicit **land quote** recorded on the property record before any sale or lease that includes land. no-market profile land (sections 5 and 10, VU, yield-based) is not used in market profile or disrupted-market profile, and no quote is converted to VU.
~~~~

### Base line 712

Before:

~~~~
**The land quote field.** The property record (F22A) carries the land quote as two things together: a state, **recorded** or **absent**, and, when recorded, an amount in the era currency (dollars in Core and Signal Lost), its source, its date and the area. The accepted sources, in order of precedence, are an agreed price between the parties, a recorded comparable sale in the same campaign, and a ruling by the authority that issued the title. A recorded amount of **$0 is valid** when it is written with its source (for example a nominal conveyance); it is a recorded value, not an absent one. A blank or unwritten quote is absent and is never read as $0.
~~~~

After:

~~~~
**The land quote field.** The property record (F22A) carries the land quote as two things together: a state, **recorded** or **absent**, and, when recorded, an amount in the profile currency (dollars in market and disrupted-market profiles), its source, its date and the area. The accepted sources, in order of precedence, are an agreed price between the parties, a recorded comparable sale in the same campaign, and a ruling by the authority that issued the title. A recorded amount of **$0 is valid** when it is written with its source (for example a nominal conveyance); it is a recorded value, not an absent one. A blank or unwritten quote is absent and is never read as $0.
~~~~

### Base line 724

Before:

~~~~
**No second adjustment.** A recorded quote is already local: the F18A local factor is not applied to it again. In Signal Lost the F18C market state is applied once, when the quote is made. No appreciation, capitalization or land-tax formula exists.
~~~~

After:

~~~~
**No second adjustment.** A recorded quote is already local: the F18A local factor is not applied to it again. In disrupted-market profile the F18C market state is applied once, when the quote is made. No appreciation, capitalization or land-tax formula exists.
~~~~

### Base line 726

Before:

~~~~
**Worked example (labor-only improvements from section 4, quote supplied by the table's parties).** Core family house improvements $22,024 (condition 1.00). With a recorded land quote of Q the combined price is $22,024 + Q; at condition 0.65 it is $14,315.60 + Q (the quote is not discounted). Land only: price Q. A recorded Q of $0 gives $22,024. An absent Q gives no price at all. Q is never supplied by this document.
~~~~

After:

~~~~
**Worked example (labor-only improvements from section 4, quote supplied by the table's parties).** market profile family house improvements $22,024 (condition 1.00). With a recorded land quote of Q the combined price is $22,024 + Q; at condition 0.65 it is $14,315.60 + Q (the quote is not discounted). Land only: price Q. A recorded Q of $0 gives $22,024. An absent Q gives no price at all. Q is never supplied by this document.
~~~~

### Base line 737

Before:

~~~~
**Recalculation, Dead Zone family house** (value 1525 VU after condition 1.00, life 40, owner return 2%, market x1): before, (1525 × (1/40 + 0.02) + 152) = 68.63 + 152 = 220.6, reported 221; now 1525 × 0.045 = 68.625, reported 69 (the tool's unrounded value is 68.62; the 0.01 difference is the tool's rounding of the labor value and does not change the reported figure). Monthly equivalent 5.72 VU (reported 6). Core family house: before 22024 × 0.045 + 2202 = 3193, now 991 (991.08).
~~~~

After:

~~~~
**Recalculation, no-market profile family house** (value 1525 VU after condition 1.00, life 40, owner return 2%, market x1): before, (1525 × (1/40 + 0.02) + 152) = 68.63 + 152 = 220.6, reported 221; now 1525 × 0.045 = 68.625, reported 69 (the tool's unrounded value is 68.62; the 0.01 difference is the tool's rounding of the labor value and does not change the reported figure). Monthly equivalent 5.72 VU (reported 6). market profile family house: before 22024 × 0.045 + 2202 = 3193, now 991 (991.08).
~~~~

### Base line 739

Before:

~~~~
**Corrected baseline (Proposed, no finding resolved).** Dead Zone, level 1 worker, 159.6 paid days: rent share 21.6% (was 69.2%); with one person's grain 174.1% (221.7%); shortfall 74.1% (121.7%); residual -236.47 VU (-388.47). Level 2 116.1% (147.8%), level 3 69.6% (88.7%), level 4 43.5%, level 5 29.0%. Household of four, one earner: food plus rent 631.5% (679.1%). Materials sensitivity on the family house rent: +49.3% (103), +100.0% (138), +198.6% (206); the percentages are larger because the base no longer contains the upkeep term, and the material quantity assumptions remain unchanged; the glass unit valuation was subsequently corrected (RF-07). The previous figures remain reproducible with `charge_residence_upkeep=True` in `property_valuation.rent` for audit comparison only. RF-59 and RF-60 stay unresolved: the household basis (a five-person house against one person's grain) and the economic findings are unchanged.
~~~~

After:

~~~~
**Corrected baseline (Proposed, no finding resolved).** no-market profile, level 1 worker, 159.6 paid days: rent share 21.6% (was 69.2%); with one person's grain 174.1% (221.7%); shortfall 74.1% (121.7%); residual -236.47 VU (-388.47). Level 2 116.1% (147.8%), level 3 69.6% (88.7%), level 4 43.5%, level 5 29.0%. Household of four, one earner: food plus rent 631.5% (679.1%). Materials sensitivity on the family house rent: +49.3% (103), +100.0% (138), +198.6% (206); the percentages are larger because the base no longer contains the upkeep term, and the material quantity assumptions remain unchanged; the glass unit valuation was subsequently corrected (RF-07). The previous figures remain reproducible with `charge_residence_upkeep=True` in `property_valuation.rent` for audit comparison only. RF-59 and RF-60 stay unresolved: the household basis (a five-person house against one person's grain) and the economic findings are unchanged.
~~~~

### Base line 743

Before:

~~~~
**Worked example:** with no material list the Dead Zone family house is a floor of 1525 VU, Core $22,024, Signal Lost $37,602; a recorded line of 100 units at 2 VU gives 1725 VU; a list containing a line with no approved unit value gives the floor and names the missing line. No existing figure in this document changed: rents remain floors.
~~~~

After:

~~~~
**Worked example:** with no material list the no-market profile family house is a floor of 1525 VU, market profile $22,024, disrupted-market profile $37,602; a recorded line of 100 units at 2 VU gives 1725 VU; a list containing a line with no approved unit value gives the floor and names the missing line. No existing figure in this document changed: rents remain floors.
~~~~

### Base line 746

Before:

~~~~
## 14. Core lease accounting (RF-99, Option B, author direction 2026-12-09)
~~~~

After:

~~~~
## 14. market profile lease accounting (RF-99, Option B, author direction 2026-12-09)
~~~~

### Base line 747

Before:

~~~~
Ordinary Core housing, rent and utilities are already inside the F18A lifestyle expense. An ordinary residential lease is therefore **recorded in the property record (F22A) with no second rent charge**; the reference rent of this document does **not** become an additional lifestyle expense. Owner-occupied housing creates no duplicate expense. An exceptional housing obligation is recorded and charged only when explicit existing authority applies and it is not already included in the lifestyle (F22A), and then once. No lifestyle housing percentage exists, no mortgage or property-financing mechanic is added (F18B has no real-property category, RF-95), and Signal Lost and Dead Zone have no fixed lifestyle, so this rule does not apply to them: a Signal Lost lease is charged its actual rent in dollars and a Dead Zone lease is a negotiated reference in VU. Worked Core tenant (F18A): income $3,800, Modest lifestyle $2,600, car loan $300; the lease of any ordinary rent (reference $82.58 a month, or a quoted $1,200) leaves the remainder at **$900**, the same as without the lease. Charging the $1,200 on top of the lifestyle would give −$300, which F22A forbids.
~~~~

After:

~~~~
Ordinary market profile housing, rent and utilities are already inside the F18A lifestyle expense. An ordinary residential lease is therefore **recorded in the property record (F22A) with no second rent charge**; the reference rent of this document does **not** become an additional lifestyle expense. Owner-occupied housing creates no duplicate expense. An exceptional housing obligation is recorded and charged only when explicit existing authority applies and it is not already included in the lifestyle (F22A), and then once. No lifestyle housing percentage exists, no mortgage or property-financing mechanic is added (F18B has no real-property category, RF-95), and disrupted-market and no-market profiles have no fixed lifestyle, so this rule does not apply to them: a disrupted-market profile lease is charged its actual rent in dollars and a no-market profile lease is a negotiated reference in VU. Worked market profile tenant (F18A): income $3,800, Modest lifestyle $2,600, car loan $300; the lease of any ordinary rent (reference $82.58 a month, or a quoted $1,200) leaves the remainder at **$900**, the same as without the lease. Charging the $1,200 on top of the lifestyle would give −$300, which F22A forbids.
~~~~

### Base line 752

Before:

~~~~
**Reconciled examples (formula and values unchanged).** Dead Zone family house: value 1,525 VU, depreciation 38.1, owner return 30.5, upkeep 0 because the household maintenance allowance (F20A, N-2) funds its routine maintenance once, so the rent is 68.63. Dead Zone barn (life 40): depreciation 57.2 funds renovation or replacement, upkeep 229 funds routine maintenance, owner return 45.8; a roof renovation of the barn is a separate F22C project paid from depreciation or its own labor and parts and does not add to the 229. Core values follow the same split (barn depreciation 825.9, upkeep 3,304). No rent figure changes.
~~~~

After:

~~~~
**Reconciled examples (formula and values unchanged).** no-market profile family house: value 1,525 VU, depreciation 38.1, owner return 30.5, upkeep 0 because the household maintenance allowance (F20A, N-2) funds its routine maintenance once, so the rent is 68.63. no-market profile barn (life 40): depreciation 57.2 funds renovation or replacement, upkeep 229 funds routine maintenance, owner return 45.8; a roof renovation of the barn is a separate F22C project paid from depreciation or its own labor and parts and does not add to the 229. market profile values follow the same split (barn depreciation 825.9, upkeep 3,304). No rent figure changes.
~~~~

### Base line 757

Before:

~~~~
**Scope change.** In Signal Lost and Dead Zone a character begins with assigned housing, shelter or settlement accommodation that fits their circumstances and background. It needs no purchase, no rent, mortgage or household affordability calculation, and no routine expense tracking; basic shelter necessities are included. **Assigned housing does not confer transferable property ownership.** A character may still buy, build, expand, improve, lease or otherwise acquire property by choice through the existing procedures (F22B, F22D, F22E); that remains an ordinary voluntary campaign activity. Regional currency, barter, crafting, scavenging and trade are unchanged. Signal Lost quotes values in dollars and accepts payment under F18 Block 4; Dead Zone is never priced from dollars. Service disruption, displacement, shortage and property loss matter only when they affect play (F22A 4, F22C).
~~~~

After:

~~~~
**Scope change.** In disrupted-market and no-market profiles a character begins with assigned housing, shelter or settlement accommodation that fits their circumstances and background. It needs no purchase, no rent, mortgage or household affordability calculation, and no routine expense tracking; basic shelter necessities are included. **Assigned housing does not confer transferable property ownership.** A character may still buy, build, expand, improve, lease or otherwise acquire property by choice through the existing procedures (F22B, F22D, F22E); that remains an ordinary voluntary campaign activity. Regional currency, barter, crafting, scavenging and trade are unchanged. disrupted-market profile quotes values in dollars and accepts payment under F18 Block 4; no-market profile is never priced from dollars. Service disruption, displacement, shortage and property loss matter only when they affect play (F22A 4, F22C).
~~~~

### Base line 759

Before:

~~~~
**Obsolete as standard procedure.** The standardized Dead Zone residential rent reference (the residence rows of sections 4 and 8 and the family-house rent of sections 12 to 15) and the household affordability test of section 8 (rent share, rent plus grain, household of four) are no longer a mandatory or standard mechanic in any era. Their figures stay below as optional reference for a GM who wants an exceptional lease; no character needs them to begin play, and no source requires a lease or rent to be paid for basic housing. Non-residential and optional lease valuation is unchanged. Core housing is covered by the lifestyle (F18A section 0, section 14 here).
~~~~

After:

~~~~
**Obsolete as standard procedure.** The standardized no-market profile residential rent reference (the residence rows of sections 4 and 8 and the family-house rent of sections 12 to 15) and the household affordability test of section 8 (rent share, rent plus grain, household of four) are no longer a mandatory or standard mechanic in any profile. Their figures stay below as optional reference for a GM who wants an exceptional lease; no character needs them to begin play, and no source requires a lease or rent to be paid for basic housing. Non-residential and optional lease valuation is unchanged. market profile housing is covered by the lifestyle (F18A section 0, section 14 here).
~~~~

### Base line 761

Before:

~~~~
**Findings RF-59 and RF-60.** Both required that a Dead Zone household afford a standardized residential rent. That requirement no longer exists, so both findings are closed by this scope change (Block 2); the references that carried them are the ones named above, now marked optional.
~~~~

After:

~~~~
**Findings RF-59 and RF-60.** Both required that a no-market profile household afford a standardized residential rent. That requirement no longer exists, so both findings are closed by this scope change (Block 2); the references that carried them are the ones named above, now marked optional.
~~~~

### Base line 149

Before:

~~~~
1. Identify the owner or custodian, right of use, authorized transfers and explicit obligations. Assigned accommodation in disrupted-market profile or no-market profile gives no sale rights or standard rent. market profile ordinary housing is covered by lifestyle. Record a voluntary lease or purchase once under its actual terms, with an actual counterparty. Use the profile review interval for due obligations only.
~~~~

After:

~~~~
1. Identify the owner or custodian, right of use, authorized transfers and explicit obligations. Assigned accommodation in disrupted-market profile or no-market profile gives no sale rights or standard rent. Market profile ordinary housing is covered by lifestyle. Record a voluntary lease or purchase once under its actual terms, with an actual counterparty. Use the profile review interval for due obligations only.
~~~~

### Base line 207

Before:

~~~~
disrupted-market profile values are quoted in dollars. F18 Block 4 governs acceptable payment; no-market profile values are in VU with labor wages 2 / 3 / 5 / 8 / 12 per labor day; market profile uses dollars; real property is never financed (F18B has no real-property category, section 6). No price is converted between systems.
~~~~

After:

~~~~
Disrupted-market profile values are quoted in dollars. F18 Block 4 governs acceptable payment; no-market profile values are in VU with labor wages 2 / 3 / 5 / 8 / 12 per labor day; market profile uses dollars; real property is never financed (F18B has no real-property category, section 6). No price is converted between systems.
~~~~

### Base line 213

Before:

~~~~
market profile: dollars, leases and purchase for cash (no real-property financing, section 6), utilities assumed unless declared disrupted. disrupted-market profile: dollar quotes with locally accepted settlement under F18 Block 4, weekly review, utilities may fail by recorded event. no-market profile: VU or labor, monthly review, custody and labor-paid agreements are the normal route; a purchase needs a seller with an actual recorded asset, never an automatic market. **Starting housing (Block 2):** in disrupted-market and no-market profiles every character begins with assigned housing or shelter that needs no purchase, rent or affordability calculation and confers no transferable ownership (F22G 16).
~~~~

After:

~~~~
Market profile: dollars, leases and purchase for cash (no real-property financing, section 6), utilities assumed unless declared disrupted. Disrupted-market profile: dollar quotes with locally accepted settlement under F18 Block 4, weekly review, utilities may fail by recorded event. No-market profile: VU or labor, monthly review, custody and labor-paid agreements are the normal route; a purchase needs a seller with an actual recorded asset, never an automatic market. **Starting housing (Block 2):** in disrupted-market and no-market profiles every character begins with assigned housing or shelter that needs no purchase, rent or affordability calculation and confers no transferable ownership (F22G 16).
~~~~

### Base line 291

Before:

~~~~
An ordinary residence of a single household (no more than the family-house mapping of F22D) needs no separate F22C ledger **while an eligible single household occupies it as its home** (the household of F20A; RF-101, author direction 2026-12-09). Its routine upkeep is met by the household maintenance allowance already used in F20A (60 worker-days a year for building, tool and fence repair), counted once. If the household cannot commit those days, treat the shortfall against R with sections 3 and 4. In the market profile era ordinary housing remains inside lifestyle (F18A) and nothing is charged twice. Multi-unit and shared residences use sections 2 to 4. **Vacant residence (RF-101, PROPOSED).** The exemption exists only because a household supplies the allowance, so it applies only for the period an eligible single household occupies the residence **and the residence is not unusable (section 4c)**. For any period it is unoccupied, sections 2 to 4 apply and the **owner or controlling organization** funds the requirement R: R (10% of the construction hours, section 2) is due pro rata, R × actual unoccupied days ÷ days in the maintenance year (author-confirmed 2026-12-09: no minimum threshold, grace period or rounding to whole hours, so a single empty day owes R ÷ 365; occupancy may change any number of times in a year and the unoccupied days are added; days covered by qualifying occupancy owe nothing; overdue hours are carried as backlog under section 4 and stay with the facility when a household returns). Actual maintenance labor is recorded as F21 hours from the F11 ledger of whoever does it (the owner, a hired crew, or the organization's workers; hired labor is paid at the profile wage). Hours are credited, backlog carried and condition steps taken exactly as in sections 3 and 4; there is no new deterioration schedule, and **no household allowance is charged to an absent household**. Abandonment and title are unchanged (F22E: one full maintenance year without contact, occupation or maintenance gives grounds for a claim, never automatic loss). Family house R: market profile 82 hours, disrupted-market profile 140, no-market profile 200. Examples: a market profile house vacant from day 183 owes 41.11 hours; a disrupted-market profile house empty for one day owes 0.38 hour; a no-market profile house empty for the first 120 days owes 65.75 hours (40 hours done is 60.8%, so 25.75 hours carry as backlog); a no-market profile house with 70 unoccupied days over three changes owes 38.36 hours. **Leased residence (N-2, 2026-12-09, PROPOSED).** The exemption does not create a rental market or a maintenance fee. Where such a residence is leased (an exceptional arrangement), the owner or lessor is responsible for its routine maintenance unless the lease records that the tenant supplies the maintenance labor; any such labor is counted once against the same 60-worker-day allowance and is never added to the rent. F22G section 12 applies the same rule to the reference rent, which therefore carries no separate upkeep term for these residences.
~~~~

After:

~~~~
An ordinary residence of a single household (no more than the family-house mapping of F22D) needs no separate F22C ledger **while an eligible single household occupies it as its home** (the household of F20A; RF-101, author direction 2026-12-09). Its routine upkeep is met by the household maintenance allowance already used in F20A (60 worker-days a year for building, tool and fence repair), counted once. If the household cannot commit those days, treat the shortfall against R with sections 3 and 4. In the market profile era ordinary housing remains inside lifestyle (F18A) and nothing is charged twice. Multi-unit and shared residences use sections 2 to 4. **Vacant residence (RF-101, PROPOSED).** The exemption exists only because a household supplies the allowance, so it applies only for the period an eligible single household occupies the residence **and the residence is not unusable (section 4c)**. For any period it is unoccupied, sections 2 to 4 apply and the **owner or controlling organization** funds the requirement R: R (10% of the construction hours, section 2) is due pro rata, R × actual unoccupied days ÷ days in the maintenance year (author-confirmed 2026-12-09: no minimum threshold, grace period or rounding to whole hours, so a single empty day owes R ÷ 365; occupancy may change any number of times in a year and the unoccupied days are added; days covered by qualifying occupancy owe nothing; overdue hours are carried as backlog under section 4 and stay with the facility when a household returns). Actual maintenance labor is recorded as F21 hours from the F11 ledger of whoever does it (the owner, a hired crew, or the organization's workers; hired labor is paid at the profile wage). Hours are credited, backlog carried and condition steps taken exactly as in sections 3 and 4; there is no new deterioration schedule, and **no household allowance is charged to an absent household**. Abandonment and title are unchanged (F22E: one full maintenance year without contact, occupation or maintenance gives grounds for a claim, never automatic loss). Family house R: Market profile 82 hours, disrupted-market profile 140, no-market profile 200. Examples: a market profile house vacant from day 183 owes 41.11 hours; a disrupted-market profile house empty for one day owes 0.38 hour; a no-market profile house empty for the first 120 days owes 65.75 hours (40 hours done is 60.8%, so 25.75 hours carry as backlog); a no-market profile house with 70 unoccupied days over three changes owes 38.36 hours. **Leased residence (N-2, 2026-12-09, PROPOSED).** The exemption does not create a rental market or a maintenance fee. Where such a residence is leased (an exceptional arrangement), the owner or lessor is responsible for its routine maintenance unless the lease records that the tenant supplies the maintenance labor; any such labor is counted once against the same 60-worker-day allowance and is never added to the rent. F22G section 12 applies the same rule to the reference rent, which therefore carries no separate upkeep term for these residences.
~~~~

### Base line 300

Before:

~~~~
3. **The repair is a project of its own size.** Place the repair hours on the F22D ladder: the scale gives the crew maximum (F22D 6.3), the competency level and the elapsed time (hours ÷ (crew × 8), plus curing only where the repair uses a curing material). Example, family house: market profile degraded 205 hours (scale 6, crew 4, level IV, 6.4 days) and unusable 410 hours (scale 7, crew 6, level V, 8.5 days); disrupted-market profile 350 hours (10.9 days) and 700 hours (14.6 days); no-market profile 500 hours (scale 7, crew 6, 10.4 days) and 1,000 hours (20.8 days).
~~~~

After:

~~~~
3. **The repair is a project of its own size.** Place the repair hours on the F22D ladder: the scale gives the crew maximum (F22D 6.3), the competency level and the elapsed time (hours ÷ (crew × 8), plus curing only where the repair uses a curing material). Example, family house: Market profile degraded 205 hours (scale 6, crew 4, level IV, 6.4 days) and unusable 410 hours (scale 7, crew 6, level V, 8.5 days); disrupted-market profile 350 hours (10.9 days) and 700 hours (14.6 days); no-market profile 500 hours (scale 7, crew 6, 10.4 days) and 1,000 hours (20.8 days).
~~~~

### Base line 302

Before:

~~~~
5. **Destroyed.** A building the event records as destroyed cannot be repaired; it is rebuilt by the existing construction procedure at its full F22D hours (family house: market profile 820 hours, 17.1 days; disrupted-market profile 1,400 hours, 21.9 days; no-market profile 2,000 hours, 31.2 days). No recoverable materials are awarded automatically (section 6b, salvage).
~~~~

After:

~~~~
5. **Destroyed.** A building the event records as destroyed cannot be repaired; it is rebuilt by the existing construction procedure at its full F22D hours (family house: Market profile 820 hours, 17.1 days; disrupted-market profile 1,400 hours, 21.9 days; no-market profile 2,000 hours, 31.2 days). No recoverable materials are awarded automatically (section 6b, salvage).
~~~~

### Base line 355

Before:

~~~~
## 3. no-market profile claim ladder
~~~~

After:

~~~~
## 3. No-market profile claim ladder
~~~~

### Base line 516

Before:

~~~~
**Standard play.** Each utility a facility needs is in one of three states, set once and changed only by events: **Available** (normal operation), **Limited** (restricted service or meaningful shortage: a function that needs it runs at half capacity, the degraded factor of F22C) and **Unavailable** (service failure or loss: a function that needs it stops). The utilities are the closed list of section 8: water, sanitation and power. Fuel is a consumable and communications are equipment and services under their existing rules; their importance is unchanged. Residential use is not tracked: a home needs no utility accounting, and a shortage there is handled by the F20 survival conditions and the story, not by a calculation. market profile utilities are Available unless an event disrupts them (inside the F18A lifestyle); disrupted-market profile utilities are set by recorded events and may fail (F22B 4); no-market profile utilities are whatever infrastructure actually exists (a well gives water Available, no well means Unavailable), so survival pressure stays.
~~~~

After:

~~~~
**Standard play.** Each utility a facility needs is in one of three states, set once and changed only by events: **Available** (normal operation), **Limited** (restricted service or meaningful shortage: a function that needs it runs at half capacity, the degraded factor of F22C) and **Unavailable** (service failure or loss: a function that needs it stops). The utilities are the closed list of section 8: water, sanitation and power. Fuel is a consumable and communications are equipment and services under their existing rules; their importance is unchanged. Residential use is not tracked: a home needs no utility accounting, and a shortage there is handled by the F20 survival conditions and the story, not by a calculation. Market profile utilities are Available unless an event disrupts them (inside the F18A lifestyle); disrupted-market profile utilities are set by recorded events and may fail (F22B 4); no-market profile utilities are whatever infrastructure actually exists (a well gives water Available, no well means Unavailable), so survival pressure stays.
~~~~

### Base line 535

Before:

~~~~
Purchase, rental, lease, custody, cooperative ownership, labor agreements and recognized claims all remain (F22B section 2, F22E). **Core** transactions are in dollars. **disrupted-market profile** uses dollars where a market works, and agreements, custody and emergency allocation where it does not. **no-market profile** uses claims, custody, barter, labor, cooperative ownership and negotiated leases (leases are allowed). The procedures below give a **reference** the parties can start from or the GM can check a price against; any agreed price, a recorded sale or a settlement ruling takes precedence.
~~~~

After:

~~~~
Purchase, rental, lease, custody, cooperative ownership, labor agreements and recognized claims all remain (F22B section 2, F22E). **Core** transactions are in dollars. **Disrupted-market profile** uses dollars where a market works, and agreements, custody and emergency allocation where it does not. **No-market profile** uses claims, custody, barter, labor, cooperative ownership and negotiated leases (leases are allowed). The procedures below give a **reference** the parties can start from or the GM can check a price against; any agreed price, a recorded sale or a settlement ruling takes precedence.
~~~~

### Base line 539

Before:

~~~~
- **Wage by profile:** no-market profile uses the approved VU scale 2, 3, 5, 8, 12 per 8-hour day. market and disrupted-market profiles use the reference wage table of section 9a (approved 2026-12-09), calibrated to the F18A net monthly income bands as a dollar wage (monthly income divided by 21.7 working days; the mapping of levels to bands is P: level 1 bottom of Entry, 2 Entry midpoint, 3 Skilled, 4 Experienced, 5 Senior midpoint). It is a net take-home reference; employer cost is not modelled.
~~~~

After:

~~~~
- **Wage by profile:** No-market profile uses the approved VU scale 2, 3, 5, 8, 12 per 8-hour day. market and disrupted-market profiles use the reference wage table of section 9a (approved 2026-12-09), calibrated to the F18A net monthly income bands as a dollar wage (monthly income divided by 21.7 working days; the mapping of levels to bands is P: level 1 bottom of Entry, 2 Entry midpoint, 3 Skilled, 4 Experienced, 5 Senior midpoint). It is a net take-home reference; employer cost is not modelled.
~~~~

### Base line 545

Before:

~~~~
- **Land:** no-market profile cultivated land has a use value from yield (sections 5 and 10), used in no-market profile only. market and disrupted-market profiles land is valued by the **recorded land quote** of section 11, a dollar amount in the property record; there is no reference price table.
~~~~

After:

~~~~
- **Land:** No-market profile cultivated land has a use value from yield (sections 5 and 10), used in no-market profile only. market and disrupted-market profiles land is valued by the **recorded land quote** of section 11, a dollar amount in the property record; there is no reference price table.
~~~~

### Base line 569

Before:

~~~~
## 5. no-market profile land use value
~~~~

After:

~~~~
## 5. No-market profile land use value
~~~~

### Base line 573

Before:

~~~~
1. market profile labor-only rents are far below real-world market rents because land and materials are omitted. For market and disrupted-market profiles the reference is a **floor**; a quoted or comparable rent governs where one exists.
~~~~

After:

~~~~
1. Market profile labor-only rents are far below real-world market rents because land and materials are omitted. For market and disrupted-market profiles the reference is a **floor**; a quoted or comparable rent governs where one exists.
~~~~

### Base line 574

Before:

~~~~
2. no-market profile rent for a house is 13.8 level III worker-days a year (0.05 of the 266 usable days; 0.09 of the 159.6 productive days left after household work, RF-86) before land and materials (N-2; it was 44.2 worker-days with the separate upkeep charge).
~~~~

After:

~~~~
2. No-market profile rent for a house is 13.8 level III worker-days a year (0.05 of the 266 usable days; 0.09 of the 159.6 productive days left after household work, RF-86) before land and materials (N-2; it was 44.2 worker-days with the separate upkeep charge).
~~~~

### Base line 622

Before:

~~~~
## 9. Author decision DR-12: market profile wage mapping (2026-12-09)
~~~~

After:

~~~~
## 9. Author decision DR-12: Market profile wage mapping (2026-12-09)
~~~~

### Base line 639

Before:

~~~~
**disrupted-market profile.** The earlier wage-source gap was settled by §9a. Use the inherited dollar reference for valuation, the actual employment record for earnings and F18 Block 4 for payment. Do not apply a scarcity multiplier to the wage table.
~~~~

After:

~~~~
**Disrupted-market profile.** The earlier wage-source gap was settled by §9a. Use the inherited dollar reference for valuation, the actual employment record for earnings and F18 Block 4 for payment. Do not apply a scarcity multiplier to the wage table.
~~~~

### Base line 646

Before:

~~~~
**market profile daily reference wage table (approved reference figures; playtest pending).** The daily reference wage for work requiring competency level I to V is:
~~~~

After:

~~~~
**Market profile daily reference wage table (approved reference figures; playtest pending).** The daily reference wage for work requiring competency level I to V is:
~~~~

### Base line 661

Before:

~~~~
- **no-market profile.** Unchanged: 2, 3, 5, 8 and 12 VU per labor day (F18). No dollar is converted to VU or the reverse.
~~~~

After:

~~~~
- **No-market profile.** Unchanged: 2, 3, 5, 8 and 12 VU per labor day (F18). No dollar is converted to VU or the reverse.
~~~~

### Base line 663

Before:

~~~~
**disrupted-market profile wages.** disrupted-market profile inherits the market profile daily reference wage table in nominal dollars. Where the GM's employment record establishes a different wage for a position, the recorded wage takes precedence. There is no universal numerical cap on that discretion; the wage must be explicitly recorded. No wage is scaled automatically by scarcity, inflation, emergency conditions or F18C market-state factors. Falling purchasing power when prices rise is an accepted feature of disrupted-market profile. Employment availability, the wage agreed and whether it is actually paid are three separate matters: this section sets only a default wage; availability and payment reliability stay with the GM's employment record.
~~~~

After:

~~~~
**Disrupted-market profile wages.** Disrupted-market profile inherits the market profile daily reference wage table in nominal dollars. Where the GM's employment record establishes a different wage for a position, the recorded wage takes precedence. There is no universal numerical cap on that discretion; the wage must be explicitly recorded. No wage is scaled automatically by scarcity, inflation, emergency conditions or F18C market-state factors. Falling purchasing power when prices rise is an accepted feature of disrupted-market profile. Employment availability, the wage agreed and whether it is actually paid are three separate matters: this section sets only a default wage; availability and payment reliability stay with the GM's employment record.
~~~~

### Base line 667

Before:

~~~~
## 10. Author decision DR-13: no-market profile land value (2026-12-09)
~~~~

After:

~~~~
## 10. Author decision DR-13: No-market profile land value (2026-12-09)
~~~~

### Base line 710

Before:

~~~~
**Status: author-approved decision, Proposed procedure (no land values exist or are invented).** market and disrupted-market profiles land has no reference price. Its value is an explicit **land quote** recorded on the property record before any sale or lease that includes land. no-market profile land (sections 5 and 10, VU, yield-based) is not used in market profile or disrupted-market profile, and no quote is converted to VU.
~~~~

After:

~~~~
**Status: author-approved decision, Proposed procedure (no land values exist or are invented).** market and disrupted-market profiles land has no reference price. Its value is an explicit **land quote** recorded on the property record before any sale or lease that includes land. No-market profile land (sections 5 and 10, VU, yield-based) is not used in market profile or disrupted-market profile, and no quote is converted to VU.
~~~~

### Base line 726

Before:

~~~~
**Worked example (labor-only improvements from section 4, quote supplied by the table's parties).** market profile family house improvements $22,024 (condition 1.00). With a recorded land quote of Q the combined price is $22,024 + Q; at condition 0.65 it is $14,315.60 + Q (the quote is not discounted). Land only: price Q. A recorded Q of $0 gives $22,024. An absent Q gives no price at all. Q is never supplied by this document.
~~~~

After:

~~~~
**Worked example (labor-only improvements from section 4, quote supplied by the table's parties).** Market profile family house improvements $22,024 (condition 1.00). With a recorded land quote of Q the combined price is $22,024 + Q; at condition 0.65 it is $14,315.60 + Q (the quote is not discounted). Land only: price Q. A recorded Q of $0 gives $22,024. An absent Q gives no price at all. Q is never supplied by this document.
~~~~

### Base line 737

Before:

~~~~
**Recalculation, no-market profile family house** (value 1525 VU after condition 1.00, life 40, owner return 2%, market x1): before, (1525 × (1/40 + 0.02) + 152) = 68.63 + 152 = 220.6, reported 221; now 1525 × 0.045 = 68.625, reported 69 (the tool's unrounded value is 68.62; the 0.01 difference is the tool's rounding of the labor value and does not change the reported figure). Monthly equivalent 5.72 VU (reported 6). market profile family house: before 22024 × 0.045 + 2202 = 3193, now 991 (991.08).
~~~~

After:

~~~~
**Recalculation, no-market profile family house** (value 1525 VU after condition 1.00, life 40, owner return 2%, market x1): before, (1525 × (1/40 + 0.02) + 152) = 68.63 + 152 = 220.6, reported 221; now 1525 × 0.045 = 68.625, reported 69 (the tool's unrounded value is 68.62; the 0.01 difference is the tool's rounding of the labor value and does not change the reported figure). Monthly equivalent 5.72 VU (reported 6). Market profile family house: before 22024 × 0.045 + 2202 = 3193, now 991 (991.08).
~~~~

### Base line 739

Before:

~~~~
**Corrected baseline (Proposed, no finding resolved).** no-market profile, level 1 worker, 159.6 paid days: rent share 21.6% (was 69.2%); with one person's grain 174.1% (221.7%); shortfall 74.1% (121.7%); residual -236.47 VU (-388.47). Level 2 116.1% (147.8%), level 3 69.6% (88.7%), level 4 43.5%, level 5 29.0%. Household of four, one earner: food plus rent 631.5% (679.1%). Materials sensitivity on the family house rent: +49.3% (103), +100.0% (138), +198.6% (206); the percentages are larger because the base no longer contains the upkeep term, and the material quantity assumptions remain unchanged; the glass unit valuation was subsequently corrected (RF-07). The previous figures remain reproducible with `charge_residence_upkeep=True` in `property_valuation.rent` for audit comparison only. RF-59 and RF-60 stay unresolved: the household basis (a five-person house against one person's grain) and the economic findings are unchanged.
~~~~

After:

~~~~
**Corrected baseline (Proposed, no finding resolved).** No-market profile, level 1 worker, 159.6 paid days: rent share 21.6% (was 69.2%); with one person's grain 174.1% (221.7%); shortfall 74.1% (121.7%); residual -236.47 VU (-388.47). Level 2 116.1% (147.8%), level 3 69.6% (88.7%), level 4 43.5%, level 5 29.0%. Household of four, one earner: food plus rent 631.5% (679.1%). Materials sensitivity on the family house rent: +49.3% (103), +100.0% (138), +198.6% (206); the percentages are larger because the base no longer contains the upkeep term, and the material quantity assumptions remain unchanged; the glass unit valuation was subsequently corrected (RF-07). The previous figures remain reproducible with `charge_residence_upkeep=True` in `property_valuation.rent` for audit comparison only. RF-59 and RF-60 stay unresolved: the household basis (a five-person house against one person's grain) and the economic findings are unchanged.
~~~~

### Base line 746

Before:

~~~~
## 14. market profile lease accounting (RF-99, Option B, author direction 2026-12-09)
~~~~

After:

~~~~
## 14. Market profile lease accounting (RF-99, Option B, author direction 2026-12-09)
~~~~

### Base line 752

Before:

~~~~
**Reconciled examples (formula and values unchanged).** no-market profile family house: value 1,525 VU, depreciation 38.1, owner return 30.5, upkeep 0 because the household maintenance allowance (F20A, N-2) funds its routine maintenance once, so the rent is 68.63. no-market profile barn (life 40): depreciation 57.2 funds renovation or replacement, upkeep 229 funds routine maintenance, owner return 45.8; a roof renovation of the barn is a separate F22C project paid from depreciation or its own labor and parts and does not add to the 229. market profile values follow the same split (barn depreciation 825.9, upkeep 3,304). No rent figure changes.
~~~~

After:

~~~~
**Reconciled examples (formula and values unchanged).** No-market profile family house: value 1,525 VU, depreciation 38.1, owner return 30.5, upkeep 0 because the household maintenance allowance (F20A, N-2) funds its routine maintenance once, so the rent is 68.63. No-market profile barn (life 40): depreciation 57.2 funds renovation or replacement, upkeep 229 funds routine maintenance, owner return 45.8; a roof renovation of the barn is a separate F22C project paid from depreciation or its own labor and parts and does not add to the 229. Market profile values follow the same split (barn depreciation 825.9, upkeep 3,304). No rent figure changes.
~~~~

### Base line 757

Before:

~~~~
**Scope change.** In disrupted-market and no-market profiles a character begins with assigned housing, shelter or settlement accommodation that fits their circumstances and background. It needs no purchase, no rent, mortgage or household affordability calculation, and no routine expense tracking; basic shelter necessities are included. **Assigned housing does not confer transferable property ownership.** A character may still buy, build, expand, improve, lease or otherwise acquire property by choice through the existing procedures (F22B, F22D, F22E); that remains an ordinary voluntary campaign activity. Regional currency, barter, crafting, scavenging and trade are unchanged. disrupted-market profile quotes values in dollars and accepts payment under F18 Block 4; no-market profile is never priced from dollars. Service disruption, displacement, shortage and property loss matter only when they affect play (F22A 4, F22C).
~~~~

After:

~~~~
**Scope change.** In disrupted-market and no-market profiles a character begins with assigned housing, shelter or settlement accommodation that fits their circumstances and background. It needs no purchase, no rent, mortgage or household affordability calculation, and no routine expense tracking; basic shelter necessities are included. **Assigned housing does not confer transferable property ownership.** A character may still buy, build, expand, improve, lease or otherwise acquire property by choice through the existing procedures (F22B, F22D, F22E); that remains an ordinary voluntary campaign activity. Regional currency, barter, crafting, scavenging and trade are unchanged. Disrupted-market profile quotes values in dollars and accepts payment under F18 Block 4; no-market profile is never priced from dollars. Service disruption, displacement, shortage and property loss matter only when they affect play (F22A 4, F22C).
~~~~

### Base line 759

Before:

~~~~
**Obsolete as standard procedure.** The standardized no-market profile residential rent reference (the residence rows of sections 4 and 8 and the family-house rent of sections 12 to 15) and the household affordability test of section 8 (rent share, rent plus grain, household of four) are no longer a mandatory or standard mechanic in any profile. Their figures stay below as optional reference for a GM who wants an exceptional lease; no character needs them to begin play, and no source requires a lease or rent to be paid for basic housing. Non-residential and optional lease valuation is unchanged. market profile housing is covered by the lifestyle (F18A section 0, section 14 here).
~~~~

After:

~~~~
**Obsolete as standard procedure.** The standardized no-market profile residential rent reference (the residence rows of sections 4 and 8 and the family-house rent of sections 12 to 15) and the household affordability test of section 8 (rent share, rent plus grain, household of four) are no longer a mandatory or standard mechanic in any profile. Their figures stay below as optional reference for a GM who wants an exceptional lease; no character needs them to begin play, and no source requires a lease or rent to be paid for basic housing. Non-residential and optional lease valuation is unchanged. Market profile housing is covered by the lifestyle (F18A section 0, section 14 here).
~~~~

### Base line 496

Before:

~~~~
**Closed utility list (D3).** Utilities are exactly **water, sanitation and power**. No other utility category exists. A **utility** is a continuing supply delivered by installed infrastructure (a well or water line, a sanitation system, a power installation, or an profile-equivalent service such as the Core lifestyle supply of F18A). A **consumable** is stock that is used up (food, fuel, medical supplies, feed, materials, hauled water in containers) and is counted in the input-supported term of section 1. Water delivered by a well or line is a utility; water carried and stored is a consumable.
~~~~

After:

~~~~
**Closed utility list (D3).** Utilities are exactly **water, sanitation and power**. No other utility category exists. A **utility** is a continuing supply delivered by installed infrastructure (a well or water line, a sanitation system, a power installation, or an profile-equivalent service such as the market-profile lifestyle supply of F18A). A **consumable** is stock that is used up (food, fuel, medical supplies, feed, materials, hauled water in containers) and is counted in the input-supported term of section 1. Water delivered by a well or line is a utility; water carried and stored is a consumable.
~~~~

### Base line 537

Before:

~~~~
Purchase, rental, lease, custody, cooperative ownership, labor agreements and recognized claims all remain (F22B section 2, F22E). **Core** transactions are in dollars. **Disrupted-market profile** uses dollars where a market works, and agreements, custody and emergency allocation where it does not. **No-market profile** uses claims, custody, barter, labor, cooperative ownership and negotiated leases (leases are allowed). The procedures below give a **reference** the parties can start from or the GM can check a price against; any agreed price, a recorded sale or a settlement ruling takes precedence.
~~~~

After:

~~~~
Purchase, rental, lease, custody, cooperative ownership, labor agreements and recognized claims all remain (F22B section 2, F22E). **Market profile** transactions are in dollars. **Disrupted-market profile** uses dollars where a market works, and agreements, custody and emergency allocation where it does not. **No-market profile** uses claims, custody, barter, labor, cooperative ownership and negotiated leases (leases are allowed). The procedures below give a **reference** the parties can start from or the GM can check a price against; any agreed price, a recorded sale or a settlement ruling takes precedence.
~~~~

### Base line 33

Before:

~~~~
Each game's character creation and economy define appropriate starting accommodation from its campaign location, background, lifestyle or shelter arrangements. The original Blackbox profiles retain source market profile lifestyle accommodation and free assigned basic shelter in disrupted-market profile/no-market profile within their documented scope; these are examples, not universally mandated era categories. Assigned accommodation supplies use/access, not automatically transferable title, wealth, resale proceeds or a required purchase. Do not charge rent, routine utilities or another expense twice when already covered by lifestyle or an established starting arrangement. Exceptional property acquisition or obligations use actual documented terms and the game economy.
~~~~

After:

~~~~
Each game's character creation and economy define appropriate starting accommodation from its campaign location, background, lifestyle or shelter arrangements. The original Blackbox profiles retain source market profile lifestyle accommodation and free assigned basic shelter in disrupted-market profile/no-market profile within their documented scope; these are examples, not universally mandated profile categories. Assigned accommodation supplies use/access, not automatically transferable title, wealth, resale proceeds or a required purchase. Do not charge rent, routine utilities or another expense twice when already covered by lifestyle or an established starting arrangement. Exceptional property acquisition or obligations use actual documented terms and the game economy.
~~~~

### Base line 154

Before:

~~~~
4. Standard condition follows F22C §6d. For an optional detailed ledger, a 2,000-hour nonresidential workshop has R = 200. From zero backlog, 99 hours cause a step and no new backlog, 100 carry 100, and 200 carry none. With 100 already carried, another 100 completed reaches 200 outstanding, settling 200 by a step. With 100 carried and 230 completed, 30 pay backlog and 70 remain. Restoration from degraded takes 500 hours or from unusable 1,000 at this base. None of those hours pays R. Apply actual era hours and the applicable residential exemption before using these checks.
~~~~

After:

~~~~
4. Standard condition follows F22C §6d. For an optional detailed ledger, a 2,000-hour nonresidential workshop has R = 200. From zero backlog, 99 hours cause a step and no new backlog, 100 carry 100, and 200 carry none. With 100 already carried, another 100 completed reaches 200 outstanding, settling 200 by a step. With 100 carried and 230 completed, 30 pay backlog and 70 remain. Restoration from degraded takes 500 hours or from unusable 1,000 at this base. None of those hours pays R. Apply actual profile hours and the applicable residential exemption before using these checks.
~~~~

### Base line 221

Before:

~~~~
**Real property is not financed in any profile.** F18B has no real-property category and the author approved none (A-3), so no term, charge, down payment or limit exists for one. A property is bought **for cash** from funds the character holds, leased, or held in custody, possession or by recognized claim (F22E). Neither the starting-asset procedure (F07.1 7.1.13) nor a campaign configuration exception may finance real property. F22B no longer permits a financed market profile purchase; every other F22B rule (land quote, starting assets, ownership and era restrictions) is unchanged. A later approval of an F18B real-property category would be a new author decision.
~~~~

After:

~~~~
**Real property is not financed in any profile.** F18B has no real-property category and the author approved none (A-3), so no term, charge, down payment or limit exists for one. A property is bought **for cash** from funds the character holds, leased, or held in custody, possession or by recognized claim (F22E). Neither the starting-asset procedure (F07.1 7.1.13) nor a campaign configuration exception may finance real property. F22B no longer permits a financed market profile purchase; every other F22B rule (land quote, starting assets, ownership and profile restrictions) is unchanged. A later approval of an F18B real-property category would be a new author decision.
~~~~

### Base line 276

Before:

~~~~
1. **Labor.** Degraded to usable: **25%** of the building's era-adjusted construction hours (F22D). Unusable to usable: **50%**, one figure, never 25% plus 50%.
~~~~

After:

~~~~
1. **Labor.** Degraded to usable: **25%** of the building's profile-adjusted construction hours (F22D). Unusable to usable: **50%**, one figure, never 25% plus 50%.
~~~~

### Base line 293

Before:

~~~~
An ordinary residence of a single household (no more than the family-house mapping of F22D) needs no separate F22C ledger **while an eligible single household occupies it as its home** (the household of F20A; RF-101, author direction 2026-12-09). Its routine upkeep is met by the household maintenance allowance already used in F20A (60 worker-days a year for building, tool and fence repair), counted once. If the household cannot commit those days, treat the shortfall against R with sections 3 and 4. In the market profile era ordinary housing remains inside lifestyle (F18A) and nothing is charged twice. Multi-unit and shared residences use sections 2 to 4. **Vacant residence (RF-101, PROPOSED).** The exemption exists only because a household supplies the allowance, so it applies only for the period an eligible single household occupies the residence **and the residence is not unusable (section 4c)**. For any period it is unoccupied, sections 2 to 4 apply and the **owner or controlling organization** funds the requirement R: R (10% of the construction hours, section 2) is due pro rata, R × actual unoccupied days ÷ days in the maintenance year (author-confirmed 2026-12-09: no minimum threshold, grace period or rounding to whole hours, so a single empty day owes R ÷ 365; occupancy may change any number of times in a year and the unoccupied days are added; days covered by qualifying occupancy owe nothing; overdue hours are carried as backlog under section 4 and stay with the facility when a household returns). Actual maintenance labor is recorded as F21 hours from the F11 ledger of whoever does it (the owner, a hired crew, or the organization's workers; hired labor is paid at the profile wage). Hours are credited, backlog carried and condition steps taken exactly as in sections 3 and 4; there is no new deterioration schedule, and **no household allowance is charged to an absent household**. Abandonment and title are unchanged (F22E: one full maintenance year without contact, occupation or maintenance gives grounds for a claim, never automatic loss). Family house R: Market profile 82 hours, disrupted-market profile 140, no-market profile 200. Examples: a market profile house vacant from day 183 owes 41.11 hours; a disrupted-market profile house empty for one day owes 0.38 hour; a no-market profile house empty for the first 120 days owes 65.75 hours (40 hours done is 60.8%, so 25.75 hours carry as backlog); a no-market profile house with 70 unoccupied days over three changes owes 38.36 hours. **Leased residence (N-2, 2026-12-09, PROPOSED).** The exemption does not create a rental market or a maintenance fee. Where such a residence is leased (an exceptional arrangement), the owner or lessor is responsible for its routine maintenance unless the lease records that the tenant supplies the maintenance labor; any such labor is counted once against the same 60-worker-day allowance and is never added to the rent. F22G section 12 applies the same rule to the reference rent, which therefore carries no separate upkeep term for these residences.
~~~~

After:

~~~~
An ordinary residence of a single household (no more than the family-house mapping of F22D) needs no separate F22C ledger **while an eligible single household occupies it as its home** (the household of F20A; RF-101, author direction 2026-12-09). Its routine upkeep is met by the household maintenance allowance already used in F20A (60 worker-days a year for building, tool and fence repair), counted once. If the household cannot commit those days, treat the shortfall against R with sections 3 and 4. In the market profile profile ordinary housing remains inside lifestyle (F18A) and nothing is charged twice. Multi-unit and shared residences use sections 2 to 4. **Vacant residence (RF-101, PROPOSED).** The exemption exists only because a household supplies the allowance, so it applies only for the period an eligible single household occupies the residence **and the residence is not unusable (section 4c)**. For any period it is unoccupied, sections 2 to 4 apply and the **owner or controlling organization** funds the requirement R: R (10% of the construction hours, section 2) is due pro rata, R × actual unoccupied days ÷ days in the maintenance year (author-confirmed 2026-12-09: no minimum threshold, grace period or rounding to whole hours, so a single empty day owes R ÷ 365; occupancy may change any number of times in a year and the unoccupied days are added; days covered by qualifying occupancy owe nothing; overdue hours are carried as backlog under section 4 and stay with the facility when a household returns). Actual maintenance labor is recorded as F21 hours from the F11 ledger of whoever does it (the owner, a hired crew, or the organization's workers; hired labor is paid at the profile wage). Hours are credited, backlog carried and condition steps taken exactly as in sections 3 and 4; there is no new deterioration schedule, and **no household allowance is charged to an absent household**. Abandonment and title are unchanged (F22E: one full maintenance year without contact, occupation or maintenance gives grounds for a claim, never automatic loss). Family house R: Market profile 82 hours, disrupted-market profile 140, no-market profile 200. Examples: a market profile house vacant from day 183 owes 41.11 hours; a disrupted-market profile house empty for one day owes 0.38 hour; a no-market profile house empty for the first 120 days owes 65.75 hours (40 hours done is 60.8%, so 25.75 hours carry as backlog); a no-market profile house with 70 unoccupied days over three changes owes 38.36 hours. **Leased residence (N-2, 2026-12-09, PROPOSED).** The exemption does not create a rental market or a maintenance fee. Where such a residence is leased (an exceptional arrangement), the owner or lessor is responsible for its routine maintenance unless the lease records that the tenant supplies the maintenance labor; any such labor is counted once against the same 60-worker-day allowance and is never added to the rent. F22G section 12 applies the same rule to the reference rent, which therefore carries no separate upkeep term for these residences.
~~~~

### Base line 343

Before:

~~~~
Status: **Bases of holding and era procedures approved by the author (2026-12-07); amendments below are author-directed; the no-market profile claim ladder details remain PROPOSED (P).** It extends the property record of F22A, adds no dice, no new prices and no new numbers, and reuses F16 attitudes and standing (-10 to +10), F16A consequences, F18 transactions, F22B routes and the F22C maintenance year. No property-law simulation.
~~~~

After:

~~~~
Status: **Bases of holding and profile procedures approved by the author (2026-12-07); amendments below are author-directed; the no-market profile claim ladder details remain PROPOSED (P).** It extends the property record of F22A, adds no dice, no new prices and no new numbers, and reuses F16 attitudes and standing (-10 to +10), F16A consequences, F18 transactions, F22B routes and the F22C maintenance year. No property-law simulation.
~~~~

### Base line 345

Before:

~~~~
## 1. What is recorded (all eras)
~~~~

After:

~~~~
## 1. What is recorded (all profiles)
~~~~

### Base line 370

Before:

~~~~
No title-search, deed, tax or insurance mechanics; no automatic confiscation or transfer on an era change (F22A); no rule makes a claim succeed without the fiction supporting it. Falsifying records or taking property by force are scenes handled by F15C and F13 and carry F16A consequences.
~~~~

After:

~~~~
No title-search, deed, tax or insurance mechanics; no automatic confiscation or transfer on an profile change (F22A); no rule makes a claim succeed without the fiction supporting it. Falsifying records or taking property by force are scenes handled by F15C and F13 and carry F16A consequences.
~~~~

### Base line 373

Before:

~~~~
The claim ladder wording and evidence ordering await approval. Approved by the author: five bases of holding, separate title, access and use, era procedures, and the abandonment amendment above.
~~~~

After:

~~~~
The claim ladder wording and evidence ordering await approval. Approved by the author: five bases of holding, separate title, access and use, profile procedures, and the abandonment amendment above.
~~~~

### Base line 511

Before:

~~~~
Worked check (all eras): a settlement of 50 persons needs 5 water units, 5 sanitation units and 5 food units a day; 20 students enrolled need 4 education units; the clinic of section 5 (installed 10, staff-supported 6, input-supported 4) is operational 4 with water and sanitation served and **0** if its water is absent. A facility that declares no utility need is never reduced to 0 by a missing utility.
~~~~

After:

~~~~
Worked check (all profiles): a settlement of 50 persons needs 5 water units, 5 sanitation units and 5 food units a day; 20 students enrolled need 4 education units; the clinic of section 5 (installed 10, staff-supported 6, input-supported 4) is operational 4 with water and sanitation served and **0** if its water is absent. A facility that declares no utility need is never reduced to 0 by a missing utility.
~~~~

### Base line 540

Before:

~~~~
- **Labor:** hours from F22D (era-adjusted for mechanization), valued at the mixed crew wage (15% lead, 35% skilled, 50% general labor).
~~~~

After:

~~~~
- **Labor:** hours from F22D (profile-adjusted for mechanization), valued at the mixed crew wage (15% lead, 35% skilled, 50% general labor).
~~~~

### Base line 590

Before:

~~~~
| *Catalogue records relocated intact to the Blackbox reference configuration (era-labelled profile rows; CF-031). Records are supplied by the campaign's catalogue: see [Catalogue Interfaces](../../../Rules%20and%20Mechanics/Catalogue%20Interfaces.md) and [archived originals](../../../Archive/Blackbox%20Reference/Configuration/Catalogues/Profile%20Rows%20-%20Property%20and%20Facilities.md).* | | | | | | | |
~~~~

After:

~~~~
| *Catalogue records relocated intact to the Blackbox reference configuration (profile-labelled profile rows; CF-031). Records are supplied by the campaign's catalogue: see [Catalogue Interfaces](../../../Rules%20and%20Mechanics/Catalogue%20Interfaces.md) and [archived originals](../../../Archive/Blackbox%20Reference/Configuration/Catalogues/Profile%20Rows%20-%20Property%20and%20Facilities.md).* | | | | | | | |
~~~~

### Base line 608

Before:

~~~~
| *Catalogue records relocated intact to the Blackbox reference configuration (era-labelled profile rows; CF-031). Records are supplied by the campaign's catalogue: see [Catalogue Interfaces](../../../Rules%20and%20Mechanics/Catalogue%20Interfaces.md) and [archived originals](../../../Archive/Blackbox%20Reference/Configuration/Catalogues/Profile%20Rows%20-%20Property%20and%20Facilities.md).* | | | | | | | | |
~~~~

After:

~~~~
| *Catalogue records relocated intact to the Blackbox reference configuration (profile-labelled profile rows; CF-031). Records are supplied by the campaign's catalogue: see [Catalogue Interfaces](../../../Rules%20and%20Mechanics/Catalogue%20Interfaces.md) and [archived originals](../../../Archive/Blackbox%20Reference/Configuration/Catalogues/Profile%20Rows%20-%20Property%20and%20Facilities.md).* | | | | | | | | |
~~~~
