# Economics and Trade: before-and-after evidence (IS-006, CF-036)

Self-verification by the implementing session. Not independent verification and not human playtesting. Base revision for 'before': Cindrix `dbadd10217030476d3278fd24fbb07ee2e60c392`. File: `Rules and Mechanics/Economics and Trade.md`.

## Summary

- Line-level wording changes: 6. Relocated ranges: 0 (0 lines archived intact).
- Exact text reconstruction (undo every recorded change, compare with the base revision): **identical**.
- Mechanical equivalence evidence: Wording-only rewrite: setting names and era words in rule sentences are replaced by profile terms or labelled as Blackbox reference profiles; catalogue keys (DZ-, SL-, CR-BP and similar) stay campaign-catalogue keys; archived originals remain under Archive/Blackbox Reference. No formula, threshold, value or procedure edited. Numeric-token check: 3315 numeric tokens in the base file; the multiset of every number is identical in the rewritten file (so no value, threshold or formula constant changed).
- Distinction: reconstruction shows the original text is recoverable; it is not proof that the rules execute equivalently.

## Classification of each changed provision

Every change is one of: (a) universal mechanic restated without a source-game name, (b) configurable value now attributed to the campaign profile with the Blackbox reference value kept as a labelled reference, (c) game-specific content archived intact, (d) historical provenance kept. Formulas, thresholds, constraints, exceptions and procedures are unchanged in every entry.

## Relocated ranges

## Wording changes (before and after)

### Base line 5

Before:

~~~~
> **Profile roles (CF-036, IS-006).** This file names campaign profiles by economic role: **market profile** (priced in the profile currency, markets work), **disrupted-market profile** (priced, but markets and utilities can fail) and **no-market profile** (labor, custody, barter and profile value units). Any number of profiles may fill these roles, one profile may fill several, and a campaign may define its own. The Blackbox reference configuration fills them with Core, Signal Lost and Dead Zone ([Campaign Profiles] (Campaign%20Profiles.md)). Dollar and VU amounts, wages and day counts are the Blackbox reference values in the profile currency; a campaign supplies its own through its profile and catalogue. No formula, threshold, procedure or value is changed by this wording.
~~~~

After:

~~~~
> **Profile role labels (CF-036, CF-041, IS-006).** In this file "market profile", "disrupted-market profile" and "no-market profile" are optional descriptive labels for the economic behavior of the Blackbox reference profiles (Core, Signal Lost, Dead Zone: [Campaign Profiles] (Campaign%20Profiles.md)). They are **not** campaign-profile categories: a campaign need not define any of them, any particular number of profiles or any transition, and a profile may match one description, several or none. Where a provision names a label it applies to a profile that has the behavior described (priced in the profile currency with working markets; priced but with markets and utilities that can fail; or labor, custody, barter and profile value units); a profile without that behavior simply does not use that provision. Dollar and VU amounts, wages and day counts are Blackbox reference values in the profile currency; a campaign supplies its own through its profile and catalogue. No formula, threshold, procedure or value is changed by this wording.
~~~~

### Base line 343

Before:

~~~~
### Catalogue lookup across profile roles
~~~~

After:

~~~~
### Catalogue lookup across profile behaviors
~~~~

### Base line 358

Before:

~~~~
2. Apply one profile-role procedure below. Write the agreed consideration on each side, including any service obligation. Record actual money, stock, labor due and delivery separately. Close each obligation once. For a failed negotiation with no exchange, leave balances unchanged.
~~~~

After:

~~~~
2. Apply one profile-behavior procedure below. Write the agreed consideration on each side, including any service obligation. Record actual money, stock, labor due and delivery separately. Close each obligation once. For a failed negotiation with no exchange, leave balances unchanged.
~~~~

### Base line 443

Before:

~~~~
- **Profile roles stay distinct.** Market profile: dollars, posted prices, restock normally full. Disrupted-market profile: market prices, limits and the F18C procedure are quoted in dollars, while payment may be any accepted currency, goods, services or an agreed combination where the local market accepts it (no universal barter valuation; compensation and starting funds as above); write one market state word per market and category (Surplus, Normal, Limited, Shortage, Critical, Unavailable) on the GM sheet and use its price factor; the category limits of F18C section 3 apply only when the state is Limited or worse. No-market profile: local barter or labor, both sides agreed, no universal valuation; VU is used only where a price is stated.
~~~~

After:

~~~~
- **Profile behaviors stay distinct where a campaign's profiles differ.** Market profile: dollars, posted prices, restock normally full. Disrupted-market profile: market prices, limits and the F18C procedure are quoted in dollars, while payment may be any accepted currency, goods, services or an agreed combination where the local market accepts it (no universal barter valuation; compensation and starting funds as above); write one market state word per market and category (Surplus, Normal, Limited, Shortage, Critical, Unavailable) on the GM sheet and use its price factor; the category limits of F18C section 3 apply only when the state is Limited or worse. No-market profile: local barter or labor, both sides agreed, no universal valuation; VU is used only where a price is stated.
~~~~

### Base line 517

Before:

~~~~
## 4. Other profile roles and Means
~~~~

After:

~~~~
## 4. Other profile behaviors and Means
~~~~

### Base line 1145

Before:

~~~~
## Behavior by profile role
~~~~

After:

~~~~
## Behavior by profile behavior
~~~~
