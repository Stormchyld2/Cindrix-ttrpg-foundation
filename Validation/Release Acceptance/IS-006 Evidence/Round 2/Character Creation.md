# Character Creation: before-and-after evidence (IS-006, CF-036)

Self-verification by the implementing session. Not independent verification and not human playtesting. Base revision for 'before': Cindrix `dbadd10217030476d3278fd24fbb07ee2e60c392`. File: `Rules and Mechanics/Character Creation.md`.

## Summary

- Line-level wording changes: 2. Relocated ranges: 0 (0 lines archived intact).
- Exact text reconstruction (undo every recorded change, compare with the base revision): **identical**.
- Mechanical equivalence evidence: Wording-only rewrite: setting names and era words in rule sentences are replaced by profile terms or labelled as Blackbox reference profiles; catalogue keys (DZ-, SL-, CR-BP and similar) stay campaign-catalogue keys; archived originals remain under Archive/Blackbox Reference. No formula, threshold, value or procedure edited. Numeric-token check: 1074 numeric tokens in the base file; the multiset of every number is identical in the rewritten file (so no value, threshold or formula constant changed).
- Distinction: reconstruction shows the original text is recoverable; it is not proof that the rules execute equivalently.

## Classification of each changed provision

Every change is one of: (a) universal mechanic restated without a source-game name, (b) configurable value now attributed to the campaign profile with the Blackbox reference value kept as a labelled reference, (c) game-specific content archived intact, (d) historical provenance kept. Formulas, thresholds, constraints, exceptions and procedures are unchanged in every entry.

## Relocated ranges

## Wording changes (before and after)

### Base line 3

Before:

~~~~
> **Profile roles (CF-036, IS-006).** This file names campaign profiles by economic role: **market profile** (priced in the profile currency, markets work), **disrupted-market profile** (priced, but markets and utilities can fail) and **no-market profile** (labor, custody, barter and profile value units). Any number of profiles may fill these roles, one profile may fill several, and a campaign may define its own. The Blackbox reference configuration fills them with Core, Signal Lost and Dead Zone ([Campaign Profiles] (Campaign%20Profiles.md)). Dollar and VU amounts, wages and day counts are the Blackbox reference values in the profile currency; a campaign supplies its own through its profile and catalogue. No formula, threshold, procedure or value is changed by this wording.
~~~~

After:

~~~~
> **Profile role labels (CF-036, CF-041, IS-006).** In this file "market profile", "disrupted-market profile" and "no-market profile" are optional descriptive labels for the economic behavior of the Blackbox reference profiles (Core, Signal Lost, Dead Zone: [Campaign Profiles] (Campaign%20Profiles.md)). They are **not** campaign-profile categories: a campaign need not define any of them, any particular number of profiles or any transition, and a profile may match one description, several or none. Where a provision names a label it applies to a profile that has the behavior described (priced in the profile currency with working markets; priced but with markets and utilities that can fail; or labor, custody, barter and profile value units); a profile without that behavior simply does not use that provision. Dollar and VU amounts, wages and day counts are Blackbox reference values in the profile currency; a campaign supplies its own through its profile and catalogue. No formula, threshold, procedure or value is changed by this wording.
~~~~

### Base line 526

Before:

~~~~
Load the campaign's authorized starting-resource rules and applicable catalog. **Starting funds:** in Blackbox Protocol the default is **$2,500 total**, split by the player between physical cash and bank deposits (not $2,500 of each); the GM may override the amount. Disrupted-market profile starting funds are **$1,500** and no-market profile starting funds are **100 VU** (F18, decision D1); the no-market profile unspent-VU record is proposed for creator review. Occupational kits are never converted to cash. **Starting assets** (vehicles, property, debts) follow the three routes of F07.1 7.1.13: paid from starting funds, financed under F18B where executable (documented active employment required for established income; disrupted-market profile disabled unless the campaign configuration enables it), or a starting-resource configuration entry; title-owned property needs such an entry and real-property financing is not executable. Record each resource, quantity, ownership or access status, and source of entitlement. Apply canonical cost, availability and capacity restrictions where applicable. Distinguish owned, borrowed, shared and institutionally controlled items. Occupational experience alone does not confer equipment or access. Unavailable resources cannot be counted as possessed. Record any authorized exception explicitly.
~~~~

After:

~~~~
Load the campaign's authorized starting-resource rules and applicable catalog. **Starting funds:** in the Blackbox reference configuration the default is **$2,500 total**, split by the player between physical cash and bank deposits (not $2,500 of each); the GM may override the amount. Disrupted-market profile starting funds are **$1,500** and no-market profile starting funds are **100 VU** (F18, decision D1); the no-market profile unspent-VU record is proposed for creator review. Occupational kits are never converted to cash. **Starting assets** (vehicles, property, debts) follow the three routes of F07.1 7.1.13: paid from starting funds, financed under F18B where executable (documented active employment required for established income; disrupted-market profile disabled unless the campaign configuration enables it), or a starting-resource configuration entry; title-owned property needs such an entry and real-property financing is not executable. Record each resource, quantity, ownership or access status, and source of entitlement. Apply canonical cost, availability and capacity restrictions where applicable. Distinguish owned, borrowed, shared and institutionally controlled items. Occupational experience alone does not confer equipment or access. Unavailable resources cannot be counted as possessed. Record any authorized exception explicitly.
~~~~
