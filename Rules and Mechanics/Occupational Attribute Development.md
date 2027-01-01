# Occupational Attribute Development

Approved 2026-12-12 for Core, Signal Lost and Dead Zone. This rule supersedes the former unrestricted allocation of 140 points. The [author’s original CSV](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/83ab535bed0596561356a465d32ea745d43029d5/Rules%20and%20Mechanics/Occupational_Attribute_Allocations_Rebalanced_Proposed.csv) is the exclusive allocation source for all 352 [occupations](Occupations.md). Its filename and status column preserve the supplied labels. Use the seven numeric attribute columns in full. The sequence column has no separate mechanical effect.

## Choose one row

Establish the primary and any permitted secondary backgrounds before spending points. Look up the primary by O-ID. Record its full row. Each primary contributes five points, with at most three to any one attribute. Secondary occupations contribute zero attribute points, regardless of their number. Keep their existing skills, qualifications, competencies and other benefits subject to the usual evidence and eligibility rules.

For a custom primary, the GM selects the one canonical O-ID closest to the documented professional demands. Record the reference ID and reason beside the custom occupation. Use that row solely for attributes. Keep the custom occupation’s independently approved skills, competencies, qualifications and benefits. Never combine rows, optimize the choice for bonuses or change values to fit a build. If no suitable reference exists, keep the custom occupation pending approval.

## Fill in the sheet

1. Use one [F07.2 method](Attributes.md) for a subtotal of 345. Point allocation alone uses 210 + 135 and reclamation. For Standard Array or Random Generation, assign each generated entry once.
2. Reserve room for each award. For point allocation, move discretionary points elsewhere before adding the row if necessary to stay within 80. The array and random scores already leave room. Never clip, reclaim, transfer or reroute reserved points. Add the five to permanent **Base** once. **Modifier** remains the net temporary adjustment.
3. Validate 350 and the limits below, apply any permitted [starting age trade](Character%20Creation.md) and validate again. A score of 18 including +3 cannot donate any points. A score of 21 including +3 can donate at most three, subject to age direction, the five-point trade limit and recipient capacity.

| Primary award | Allowed before award | Allowed after award and after starting age trade |
|---:|---:|---:|
| 0 | 15–80 | 15–80 |
| 1 | 15–79 | 16–80 |
| 2 | 15–78 | 17–80 |
| 3 | 15–77 | 18–80 |

4. Calculate derived statistics using effective attributes (Base + Modifier). Calculate each underlying [skill](Skills.md) base as floor(governing Base / 2). Apply occupational then personal skill points under existing budgets and ceilings. Resolve competencies, specializations and qualifications with normal prerequisites and assessment rules. Legitimate improvements stand without compensating penalties.
5. Verify the allocation record and mark the award used. If the primary changes during drafting, remove the old row, restore the recorded 345 subtotal and revalidate the new row and all dependencies. Never stack rows. Printed pregens already include the award.

The award itself provides no competency levels, prerequisite waivers, cost reductions, training credit, assessment passes, CDR or extra slots. Existing grants, bonus progression, evidence requirements and slot thresholds stand. Retired global CDR gates remain retired.

## After finalization

The allocation is a one-time part of native creation. Retain permanent Base on a career change, retraining, later secondary background, new qualification, additional competency or profile transition. Never replace or repeat the award, even when moving to another profile’s occupational profile. Follow [normal advancement](Advancement%20and%20Training.md) with natural ceiling 100. Keep creation records separate from subsequent development.

## Primary allocations by O-ID

> **Relocated game-specific content (IS-006, 2026-12-22).** Lines 33 to 391 of this file at the pre-remediation revision (`2f84827`) held primary attribute allocations by occupation id of the source game. That material is game-specific, not universal Foundation mechanics, and is preserved complete and unaltered as part 1 in [Occupational Attribute Allocations by O-ID.md](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Occupation%20Catalogue/Occupational%20Attribute%20Allocations%20by%20O-ID.md) together with its provenance and SHA-256. A derived game supplies its own data using the schema and procedures that remain in this file. See [Blackbox Reference](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/README.md).