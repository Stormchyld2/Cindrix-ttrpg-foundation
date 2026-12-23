# Catalogue Interfaces: before-and-after evidence (IS-006, CF-036)

Self-verification by the implementing session. Not independent verification and not human playtesting. Base revision for 'before': Cindrix `90717c0efa1fea640e8b0f03912e2d510fdc0597`. File: `Rules and Mechanics/Catalogue Interfaces.md`.

## Summary

- Line-level wording changes: 4. Relocated ranges: 0 (0 lines archived intact).
- Exact text reconstruction (undo every recorded change, compare with the base revision): **identical**.
- Mechanical equivalence evidence: Wording-only change from profile names to the campaign's selections in the named configuration domains (creation, training capacity, method factor, availability context, local economic condition); Blackbox values kept as labelled reference values and in the archived bundles. No formula, threshold, value or procedure edited. Numeric-token check: 61 numeric tokens in the base file; the multiset of every number is identical in the rewritten file (so no value, threshold or formula constant changed).
- Distinction: reconstruction shows the original text is recoverable; it is not proof that the rules execute equivalently.

## Classification of each changed provision

Every change is one of: (a) universal mechanic restated without a source-game name, (b) configurable value now attributed to the campaign profile with the Blackbox reference value kept as a labelled reference, (c) game-specific content archived intact, (d) historical provenance kept. Formulas, thresholds, constraints, exceptions and procedures are unchanged in every entry.

## Relocated ranges

## Wording changes (before and after)

### Base line 27

Before:

~~~~
- **One profile:** define one set of profile slot values and one catalogue; ignore profile transitions (CF-032).
~~~~

After:

~~~~
- **One profile:** define one set of profile slot values, one availability context and one catalogue; ignore profile transitions (CF-032).
~~~~

### Base line 30

Before:

~~~~
- **Its own equipment catalogue:** supply equipment rows (key, item, notes, availability slot, weight, price slot). The universal equipment archetypes in [Inventory Rules] (Inventory%20Rules.md) stay as the Foundation's generic definitions.
~~~~

After:

~~~~
- **Its own equipment catalogue:** supply equipment rows (key, item, notes, availability codes per its availability contexts, weight, price slot). The universal equipment archetypes in [Inventory Rules] (Inventory%20Rules.md) stay as the Foundation's generic definitions.
~~~~

### Base line 54

Before:

~~~~
Required fields, as in each Inventory Rules table: id, item, gameplay notes, availability (profile slot), weight, price (profile slot), source. The pricing mechanics read the price from the row; the availability slot supplies the campaign's availability code. See [Campaign Profiles] (Campaign%20Profiles.md).
~~~~

After:

~~~~
Required fields, as in each Inventory Rules table: id, item, gameplay notes, availability (one code per availability context the campaign defines, in its declared order), weight, price (profile slot), source. The pricing mechanics read the price from the row; the availability field supplies the campaign's availability codes. See [Campaign Profiles] (Campaign%20Profiles.md).
~~~~

### Base line 54

Before:

~~~~
Required fields, as in each Inventory Rules table: id, item, gameplay notes, availability (one code per availability context the campaign defines, in its declared order), weight, price (profile slot), source. The pricing mechanics read the price from the row; the availability field supplies the campaign's availability codes. See [Campaign Profiles] (Campaign%20Profiles.md).
~~~~

After:

~~~~
Required fields, as in each Inventory Rules table: id, item, gameplay notes, availability (one code per availability context the campaign defines, in its declared order; a table header may name a subset), weight, price (profile slot), source. The pricing mechanics read the price from the row; the availability field supplies the campaign's availability codes. See [Campaign Profiles] (Campaign%20Profiles.md).
~~~~
