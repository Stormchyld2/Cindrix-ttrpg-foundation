# Inventory Rules: before-and-after evidence (IS-006, CF-036)

Self-verification by the implementing session. Not independent verification and not human playtesting. Base revision for 'before': Cindrix `dbadd10217030476d3278fd24fbb07ee2e60c392`. File: `Rules and Mechanics/Inventory Rules.md`.

## Summary

- Line-level wording changes: 8. Relocated ranges: 0 (0 lines archived intact).
- Exact text reconstruction (undo every recorded change, compare with the base revision): **identical**.
- Mechanical equivalence evidence: Wording-only rewrite: setting names and era words in rule sentences are replaced by profile terms or labelled as Blackbox reference profiles; catalogue keys (DZ-, SL-, CR-BP and similar) stay campaign-catalogue keys; archived originals remain under Archive/Blackbox Reference. No formula, threshold, value or procedure edited. Numeric-token check: 2711 numeric tokens in the base file; the multiset of every number is identical in the rewritten file (so no value, threshold or formula constant changed).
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

### Base line 619

Before:

~~~~
**Interpretation by profile role:**
~~~~

After:

~~~~
**Interpretation by profile behavior:**
~~~~

### Base line 621

Before:

~~~~
| Profile role | Market authority and supply | Restricted stock | Currency and acquisition |
~~~~

After:

~~~~
| Profile behavior | Market authority and supply | Restricted stock | Currency and acquisition |
~~~~

### Base line 908

Before:

~~~~
Read the exact ID in [Blackbox reference: Core] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Core%20Inventory.md), the [Blackbox reference: Signal Lost overlay] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Signal%20Lost%20Inventory.md) or the separate [Blackbox reference: Dead Zone inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Dead%20Zone%20Inventory.md) as applicable. F17D access, GM review, date and local restrictions still govern. A shared ID does not carry current availability or price across eras.
~~~~

After:

~~~~
Read the exact ID in [Blackbox reference: Core] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Core%20Inventory.md), the [Blackbox reference: Signal Lost overlay] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Signal%20Lost%20Inventory.md) or the separate [Blackbox reference: Dead Zone inventory] (../Archive/Blackbox%20Reference/Source%20Recovery/Inventory/Dead%20Zone%20Inventory.md) as applicable. F17D access, GM review, date and local restrictions still govern. A shared ID does not carry current availability or price across profiles.
~~~~

### Base line 933

Before:

~~~~
- **DZ VU** — 5.62
~~~~

After:

~~~~
- **Profile VU** — 5.62
~~~~

### Base line 934

Before:

~~~~
- **DZ VU Method** — labor content: 9 hours at level 3 (5 VU per 8-hour day) = 5.625, shown to the cent; no dollar conversion
~~~~

After:

~~~~
- **Profile VU Method** — labor content: 9 hours at level 3 (5 VU per 8-hour day) = 5.625, shown to the cent; no dollar conversion
~~~~

### Base line 981

Before:

~~~~
- **DZ VU** — 8.12
~~~~

After:

~~~~
- **Profile VU** — 8.12
~~~~

### Base line 982

Before:

~~~~
- **DZ VU Method** — labor content: 13 hours at level 3 (5 VU per 8-hour day); no dollar conversion
~~~~

After:

~~~~
- **Profile VU Method** — labor content: 13 hours at level 3 (5 VU per 8-hour day); no dollar conversion
~~~~
