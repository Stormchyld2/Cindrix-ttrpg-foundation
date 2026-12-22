# Construction: before-and-after evidence (IS-006, CF-036)

Self-verification by the implementing session. Not independent verification and not human playtesting. Base revision for 'before': Cindrix `4da167b2368d8878032d30d93af79648b3652d19`. File: `Rules and Mechanics/Construction.md`.

## Summary

- Line-level wording changes: 87. Relocated ranges: 2 (40 lines archived intact).
- Exact text reconstruction (undo every recorded change, compare with the base revision): **identical**.
- Mechanical equivalence evidence: (1) For the 14 facilities of the F22D table, archived Core hours equal base hours x 0.41 and archived Signal Lost hours equal base hours x 0.70, rounded to a whole hour (14 of 14); this confirms the relation profile hours = base hours x profile factor that the rewritten text states. (2) The factor values 0.41, 0.70 and 1.00 remain stated in the rule text as the Blackbox reference profiles. (3) The relocated profile rows and calibration records are archived; no formula or threshold was edited. No full recomputation of every Construction table was run.
- Distinction: reconstruction shows the original text is recoverable; it is not proof that the rules execute equivalently.

## Classification of each changed provision

Every change is one of: (a) universal mechanic restated without a source-game name, (b) configurable value now attributed to the campaign profile with the Blackbox reference value kept as a labelled reference, (c) game-specific content archived intact, (d) historical provenance kept. Formulas, thresholds, constraints, exceptions and procedures are unchanged in every entry.

## Relocated ranges

### Lines 676 to 698 at the base revision: Blackbox calibration records (plank, timber piece, glass pane, tarpaulin)

- SHA-256: `cae5d2cc068be26989c49b8b6a50b20b8346fe5163ffdc204dbe6845d797bfa2`; archive: `Construction - Setting Content`; decision CF-036; class (c).
- Replacement in the active file:

~~~~
*The source game's four calibration records (plank, timber piece, glass pane, tarpaulin: value in VU and implied hours at level 2) are relocated intact to the [Blackbox reference configuration](../../../Archive/Blackbox%20Reference/Configuration/Rules%20Setting%20Content/Construction%20-%20Setting%20Content.md) (CF-036). A campaign supplies its own calibration records in the same fields (key, value in the profile's value unit, implied hours at level 2).*
~~~~

### Lines 285 to 301 at the base revision: Blackbox profile rows: corrected elapsed days for the 0.41 and 0.70 profile factors

- SHA-256: `5ab109015d4421d789aa32c448c1696e61e95d79bd23b37a803693444f749602`; archive: `Construction - Setting Content`; decision CF-036; class (c).
- Replacement in the active file:

~~~~
| *Rows for the source game's 0.41 and 0.70 profile factors (profile hours, scale, crew, previous and corrected elapsed days) are relocated intact to the [Blackbox reference configuration](../../../Archive/Blackbox%20Reference/Configuration/Rules%20Setting%20Content/Construction%20-%20Setting%20Content.md) (CF-036). The rows at factor 1.00 are unchanged by the correction.* | | | | | | |
~~~~

## Wording changes (before and after)

### Base line 229

Before:

~~~~
The author approved scales 8, 9 and 10, supervising leads at 9 and 10, mandatory declared stages from scale 8, the 14 facility mappings, 2.0 hours per square foot (low mechanization) and the complexity factors as **adjustable defaults**. This section adds the pieces the author required. Crew shares, era factors, site factors, curing days and infrastructure rates began as assumptions subject to the decisions below (the Core factor is the BLS 1969 ratio, 0.82 / 2.0).
~~~~

After:

~~~~
The author approved scales 8, 9 and 10, supervising leads at 9 and 10, mandatory declared stages from scale 8, the 14 facility mappings, 2.0 hours per square foot (low mechanization) and the complexity factors as **adjustable defaults**. This section adds the pieces the author required. Crew shares, profile factors, site factors, curing days and infrastructure rates began as assumptions subject to the decisions below (the Core factor is the BLS 1969 ratio, 0.82 / 2.0).
~~~~

### Base line 234

Before:

~~~~
### 6.2 Mixed-competency crew value (Dead Zone VU)
~~~~

After:

~~~~
### 6.2 Mixed-competency crew value (profile value unit)
~~~~

### Base line 244

Before:

~~~~
Hours in section 2 are the low-mechanization (Dead Zone) base. Multiply by the era factor: **Core 0.41** (powered tools, delivered materials, machine excavation (BLS 1969 mechanized house 0.82 h/sq ft)), **Signal Lost 0.70** (some powered tools and salvaged machinery, fuel and parts uncertain (ASSUMPTION)), **Dead Zone 1.00** (hand tools and draft animals; the 2.0 h/sq ft low-mechanization base). The ladder scale is read from the **era-adjusted** hours. **The crew maximum is that scale's own** (N-1, author direction 2026-12-09): an era factor that moves a project to a lower scale gives it that scale's smaller crew maximum, one that moves it to a higher scale the larger, and the same crew maximum is used for every scheduling and elapsed-time figure. Hours, the ladder and curing are unchanged. A Dead Zone community that regains machinery earns the Signal Lost factor for projects that use it, which is a campaign fact the table does not decide.
~~~~

After:

~~~~
Hours in section 2 are the low-mechanization base. Multiply by the profile factor: **Core 0.41** (powered tools, delivered materials, machine excavation (BLS 1969 mechanized house 0.82 h/sq ft)), **Signal Lost 0.70** (some powered tools and salvaged machinery, fuel and parts uncertain (ASSUMPTION)), **Dead Zone 1.00** (hand tools and draft animals; the 2.0 h/sq ft low-mechanization base). The ladder scale is read from the **profile-adjusted** hours. **The crew maximum is that scale's own** (N-1, author direction 2026-12-09): an profile factor that moves a project to a lower scale gives it that scale's smaller crew maximum, one that moves it to a higher scale the larger, and the same crew maximum is used for every scheduling and elapsed-time figure. Hours, the ladder and curing are unchanged. A Dead Zone community that regains machinery earns the Signal Lost factor for projects that use it, which is a campaign fact the table does not decide.
~~~~

### Base line 264

Before:

~~~~
**Decision (DR-07, 2026-12-08, Option B).** The era multipliers (Core 0.41, Signal Lost 0.70, Dead Zone 1.00), the site factors (easy 0.90, ordinary 1.00, difficult 1.25, severe 1.50), the curing durations (0, 7, 14, 28 days) and the stacking calculation (facility complexity already in the base hours, then era, then site, each multiplying, no cap) are **adjustable defaults**. They are not universally validated construction productivity rates. Approved with five unresolved findings (RF-33 to RF-37); not fully validated or publication-ready. No cap, revised multiplier or new mechanic is added.
~~~~

After:

~~~~
**Decision (DR-07, 2026-12-08, Option B).** The profile multipliers (the Blackbox reference profiles supply 0.41, 0.70 and 1.00), the site factors (easy 0.90, ordinary 1.00, difficult 1.25, severe 1.50), the curing durations (0, 7, 14, 28 days) and the stacking calculation (facility complexity already in the base hours, then era, then site, each multiplying, no cap) are **adjustable defaults**. They are not universally validated construction productivity rates. Approved with five unresolved findings (RF-33 to RF-37); not fully validated or publication-ready. No cap, revised multiplier or new mechanic is added.
~~~~

### Base line 266

Before:

~~~~
**Labor hours and elapsed time stay separate.** Final labor hours = baseline hours × era factor × site factor (rounded once to a whole hour). Curing is calendar waiting. It is added to elapsed time only and is **never** added to labor hours, never paid as labor and never enters the VU crew value of DR-06. Elapsed time is given below only at the maximum crew of the ladder scale read from the final era-adjusted hours (F22D 6.3, N-1), the one crew size the existing rules state for that scale; crew availability is a ceiling, not a promise, and no other crew size is assumed. Earlier versions of this table used the base scale's crew (8 workers) for every era; the Core rows that changed are listed in 6.3b.
~~~~

After:

~~~~
**Labor hours and elapsed time stay separate.** Final labor hours = baseline hours × profile factor × site factor (rounded once to a whole hour). Curing is calendar waiting. It is added to elapsed time only and is **never** added to labor hours, never paid as labor and never enters the VU crew value of DR-06. Elapsed time is given below only at the maximum crew of the ladder scale read from the final profile-adjusted hours (F22D 6.3, N-1), the one crew size the existing rules state for that scale; crew availability is a ceiling, not a promise, and no other crew size is assumed. Earlier versions of this table used the base scale's crew (8 workers) for every era; the Core rows that changed are listed in 6.3b.
~~~~

### Base line 278

Before:

~~~~
### 6.3b N-1: crew maximum follows the era-read scale (author direction 2026-12-09)
~~~~

After:

~~~~
### 6.3b N-1: crew maximum follows the profile-read scale (author direction 2026-12-09)
~~~~

### Base line 279

Before:

~~~~
**Direction.** F22D 6.3 reads the ladder scale from the era-adjusted hours; the elapsed-time tables had used the crew maximum of the base (Dead Zone) scale instead. They now use the crew maximum of the scale actually read. Hours, the ladder (scales 1 to 10), the worker-day rule (labor hours / (crew x 8)), curing and the era and site factors are unchanged; no crew size or multiplier is added.
~~~~

After:

~~~~
**Direction.** F22D 6.3 reads the ladder scale from the profile-adjusted hours; the elapsed-time tables had used the crew maximum of the base (Dead Zone) scale instead. They now use the crew maximum of the scale actually read. Hours, the ladder (scales 1 to 10), the worker-day rule (labor hours / (crew x 8)), curing and the era and site factors are unchanged; no crew size or multiplier is added.
~~~~

### Base line 281

Before:

~~~~
**Core family house.** 2,000 x 0.41 = 820 hours is scale 7 (1,200 hours, 6 workers): 820 / (6 x 8) = **17.1 days**, curing 0. The earlier 12.8 days was 820 / (8 x 8), the crew of scale 8. Signal Lost (1,400 hours, scale 8) and Dead Zone (2,000 hours, scale 8) are unchanged, 21.9 and 31.2 days. All 14 Dead Zone figures are unchanged (the era-read scale is the base scale); 17 of the 28 Core and Signal Lost figures change, listed here (only these):
~~~~

After:

~~~~
**Core family house.** 2,000 x 0.41 = 820 hours is scale 7 (1,200 hours, 6 workers): 820 / (6 x 8) = **17.1 days**, curing 0. The earlier 12.8 days was 820 / (8 x 8), the crew of scale 8. Signal Lost (1,400 hours, scale 8) and Dead Zone (2,000 hours, scale 8) are unchanged, 21.9 and 31.2 days. All 14 Dead Zone figures are unchanged (the profile-read scale is the base scale); 17 of the 28 Core and Signal Lost figures change, listed here (only these):
~~~~

### Base line 283

Before:

~~~~
| Facility | Era | Era hours | Scale | Crew at scale | Previous elapsed days (base-scale crew) | Corrected elapsed days |
~~~~

After:

~~~~
| Facility | Era | Profile hours | Scale | Crew at scale | Previous elapsed days (base-scale crew) | Corrected elapsed days |
~~~~

### Base line 324

Before:

~~~~
**Worked examples.** Each uses the existing formula: baseline hours = rate × quantity; era hours = baseline × era factor (Core 0.41, Signal Lost 0.70, Dead Zone 1.00), rounded to a whole hour; site factor ordinary 1.00 except the last column, which applies the severe site factor 1.50 to the Dead Zone figure. **The quantities are example inputs only, not canonical requirements.**
~~~~

After:

~~~~
**Worked examples.** Each uses the existing formula: baseline hours = rate × quantity; profile hours = baseline × profile factor (the Blackbox reference profiles supply 0.41, 0.70 and 1.00), rounded to a whole hour; site factor ordinary 1.00 except the last column, which applies the severe site factor 1.50 to the Dead Zone figure. **The quantities are example inputs only, not canonical requirements.**
~~~~

### Base line 386

Before:

~~~~
**Precedence.** 1. The approved F22D named-facility mapping. 2. Applicable approved structure-specific rules (the only one found is the F22D 6.4 infrastructure rates, provisional under DR-08). 3. The generic 7.4 size class when no authoritative mapping exists. A generic value remains appropriate for structures such as the cabin and shed that have no F22D row. **The shed is therefore mapped (RF-46):** generic Small class, 40 base hours, crew 2, with era hours and the ladder scale read from the 6.5b table (Small row) exactly as for any unmapped structure; no F22D row or new value is needed. F22D rows carry no separate identifier, so the row name is used below.
~~~~

After:

~~~~
**Precedence.** 1. The approved F22D named-facility mapping. 2. Applicable approved structure-specific rules (the only one found is the F22D 6.4 infrastructure rates, provisional under DR-08). 3. The generic 7.4 size class when no authoritative mapping exists. A generic value remains appropriate for structures such as the cabin and shed that have no F22D row. **The shed is therefore mapped (RF-46):** generic Small class, 40 base hours, crew 2, with profile hours and the ladder scale read from the 6.5b table (Small row) exactly as for any unmapped structure; no F22D row or new value is needed. F22D rows carry no separate identifier, so the row name is used below.
~~~~

### Base line 388

Before:

~~~~
| Structure | F22D row | Generic class | Generic hours | F22D hours (Dead Zone base) | Difference | Percent of generic | Crew generic / F22D | Authority |
~~~~

After:

~~~~
| Structure | F22D row | Generic class | Generic hours | F22D hours (low-mechanization base) | Difference | Percent of generic | Crew generic / F22D | Authority |
~~~~

### Base line 406

Before:

~~~~
**Era factors.** The generic classes state no era or mechanization level. F22D 6.3 says its hours are the low-mechanization (Dead Zone) base and multiplies them by the era factors (Core 0.41, Signal Lost 0.70, Dead Zone 1.00); F22G uses the era-adjusted F22D hours. No source says whether the generic class hours are era-neutral, a Dead Zone base or something else, and no factor is applied to them here. Applying the F22D factors does not reproduce the generic values in any single era:
~~~~

After:

~~~~
**Profile factors.** The generic classes state no era or mechanization level. F22D 6.3 says its hours are the low-mechanization base and multiplies them by the profile factors (the Blackbox reference profiles supply 0.41, 0.70 and 1.00); F22G uses the profile-adjusted F22D hours. No source says whether the generic class hours are era-neutral, a Dead Zone base or something else, and no factor is applied to them here. Applying the F22D factors does not reproduce the generic values in any single era:
~~~~

### Base line 415

Before:

~~~~
**Findings (all unresolved for final publication review; not downgraded because the calculations pass):** RF-44 the generic classes and the approved F22D values disagree for the named facilities above; RF-45 the application of era factors to the generic classes is undefined; RF-46 no F22D mapping for the shed; RF-47 no F22D mapping for the defensive wall, whose generic class is open-ended (8,000+ hours) with a crew of 30 against a ladder maximum of 20; RF-48 F21 and F22 do not point to F22D and a duplicate of the generic bullet in the gap register carries no pointer.
~~~~

After:

~~~~
**Findings (all unresolved for final publication review; not downgraded because the calculations pass):** RF-44 the generic classes and the approved F22D values disagree for the named facilities above; RF-45 the application of profile factors to the generic classes is undefined; RF-46 no F22D mapping for the shed; RF-47 no F22D mapping for the defensive wall, whose generic class is open-ended (8,000+ hours) with a crew of 30 against a ladder maximum of 20; RF-48 F21 and F22 do not point to F22D and a duplicate of the generic bullet in the gap register carries no pointer.
~~~~

### Base line 418

Before:

~~~~
**Decision (D2, approved with consistency verification).** The generic hours in DESIGN-NOTES 7.4 (Small 40, Medium 400, Large 2,000, Major 8,000+) are the **Dead Zone low-mechanization base**, the same base as every F22D named-facility value. For an unmapped structure the era hours are the base hours times the approved era factor (Core 0.41, Signal Lost 0.70, Dead Zone 1.00; site factors as in 6.3a), rounded to a whole hour. The ladder scale and its crew maximum are then read from the era hours (6.3b). A named facility still follows precedence 1 in 6.5a (its F22D row), so the disagreement in 6.5a between a generic value and a named-facility value is settled by that precedence, not by averaging. No factor, hour or crew value is added.
~~~~

After:

~~~~
**Decision (D2, approved with consistency verification).** The generic hours in DESIGN-NOTES 7.4 (Small 40, Medium 400, Large 2,000, Major 8,000+) are the **Dead Zone low-mechanization base**, the same base as every F22D named-facility value. For an unmapped structure the profile hours are the base hours times the approved profile factor (Core 0.41, Signal Lost 0.70, Dead Zone 1.00; site factors as in 6.3a), rounded to a whole hour. The ladder scale and its crew maximum are then read from the profile hours (6.3b). A named facility still follows precedence 1 in 6.5a (its F22D row), so the disagreement in 6.5a between a generic value and a named-facility value is settled by that precedence, not by averaging. No factor, hour or crew value is added.
~~~~

### Base line 427

Before:

~~~~
**Defensive wall and other open-ended Major projects.** The wall has no F22D row and no per-length rate. Its Dead Zone base hours are **declared once**, before work begins, in the project record (at least 8,000), with the stage plan required at scale 8 and above (section 1). This declaration is the only definition of the hours; every later procedure (era hours, scale, crew, elapsed days, cost in 6.2) refers to the declared figure and does not restate or re-derive it. The era hours then follow the rule above. The crew maximum is the ladder maximum of the scale read, which reaches 20 only at scale 10 (era hours above 8,000 up to 20,000); no crew above 20 exists.
~~~~

After:

~~~~
**Defensive wall and other open-ended Major projects.** The wall has no F22D row and no per-length rate. Its base hours are **declared once**, before work begins, in the project record (at least 8,000), with the stage plan required at scale 8 and above (section 1). This declaration is the only definition of the hours; every later procedure (profile hours, scale, crew, elapsed days, cost in 6.2) refers to the declared figure and does not restate or re-derive it. The profile hours then follow the rule above. The crew maximum is the ladder maximum of the scale read, which reaches 20 only at scale 10 (profile hours above 8,000 up to 20,000); no crew above 20 exists.
~~~~

### Base line 432

Before:

~~~~
3. The ladder has no scale above 10. A wall whose era hours exceed 20,000 is outside the ladder, and no source says how it is staged or timed. Reported to the author; no rule is added.
~~~~

After:

~~~~
3. The ladder has no scale above 10. A wall whose profile hours exceed 20,000 is outside the ladder, and no source says how it is staged or timed. Reported to the author; no rule is added.
~~~~

### Base line 439

Before:

~~~~
**Projects above scale 10.** A project whose era hours exceed 20,000 is **divided into independently executable subprojects**, each at most 20,000 era hours, each with its own declared hours (declared once, 6.5b), its own stage plan, its own crew of at most 20 and its own checks, using the existing procedure of section 7 unchanged. The whole is finished when every subproject is finished; subprojects may run one after another or at the same time with separate crews. No scale above 10, no crew above 20 and no productivity formula is added. Example: a defensive wall of 30,000 Dead Zone base hours is two subprojects of 15,000 hours (scale 10, crew 20, 93.8 days each at full crew).
~~~~

After:

~~~~
**Projects above scale 10.** A project whose profile hours exceed 20,000 is **divided into independently executable subprojects**, each at most 20,000 profile hours, each with its own declared hours (declared once, 6.5b), its own stage plan, its own crew of at most 20 and its own checks, using the existing procedure of section 7 unchanged. The whole is finished when every subproject is finished; subprojects may run one after another or at the same time with separate crews. No scale above 10, no crew above 20 and no productivity formula is added. Example: a defensive wall of 30,000 base hours is two subprojects of 15,000 hours (scale 10, crew 20, 93.8 days each at full crew).
~~~~

### Base line 449

Before:

~~~~
4. **Time.** Use the era hours and crew ceiling in 6.3–6.3b, applying any site adjustment to baseline hours under DR-07. Record the final labor hours. Day estimates throughout these tables are for planning. Divide hours by eight times the actual crew within the ceiling. Halving the crew doubles only this work time. Add waiting and curing once (timber 0, masonry 7, earthen 14, concrete 28 days). At ordinary Dead Zone rates the hut needs 225 ÷ 32 = 7.03125 workdays. The house and workshop each need 2,000 ÷ 64 = 31.25 workdays. With seven days of curing the masonry workshop takes 38.25 days.
~~~~

After:

~~~~
4. **Time.** Use the profile hours and crew ceiling in 6.3–6.3b, applying any site adjustment to baseline hours under DR-07. Record the final labor hours. Day estimates throughout these tables are for planning. Divide hours by eight times the actual crew within the ceiling. Halving the crew doubles only this work time. Add waiting and curing once (timber 0, masonry 7, earthen 14, concrete 28 days). At ordinary Dead Zone rates the hut needs 225 ÷ 32 = 7.03125 workdays. The house and workshop each need 2,000 ÷ 64 = 31.25 workdays. With seven days of curing the masonry workshop takes 38.25 days.
~~~~

### Base line 567

Before:

~~~~
| Id | Material | Trade unit | Net oz per unit | DZ VU per unit | Packages |
~~~~

After:

~~~~
| Id | Material | Trade unit | Net oz per unit | Profile VU per unit | Packages |
~~~~

### Base line 580

Before:

~~~~
| Id | Item | Description | Weight oz | Lead competency | DZ VU | Availability | Note |
~~~~

After:

~~~~
| Id | Item | Description | Weight oz | Lead competency | Profile VU | Availability | Note |
~~~~

### Base line 643

Before:

~~~~
| ID | Mass Basis | Shipping Factor | Bulk Net Oz | Availability Category | Availability Basis | Note | DZ VUMethod | Material ID |
~~~~

After:

~~~~
| ID | Mass Basis | Shipping Factor | Bulk Net Oz | Availability Category | Availability Basis | Note | Profile VU method | Material ID |
~~~~

### Base line 645

Before:

~~~~
| MAT-086 | ASSUMPTION typical bundle mass | 1.05 | 41600 | durable_general | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | bulk = one pallet of 40 bundles | labor content: 6 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
~~~~

After:

~~~~
| MAT-086 | ASSUMPTION typical bundle mass | 1.05 | 41600 | durable_general | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | bulk = one pallet of 40 bundles | labor content: 6 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
~~~~

### Base line 646

Before:

~~~~
| MAT-087 | ASSUMPTION fired clay tile | — | 16000 | durable_general | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | fragile; shipping includes crating | labor content: 1.2 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

After:

~~~~
| MAT-087 | ASSUMPTION fired clay tile | — | 16000 | durable_general | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | fragile; shipping includes crating | labor content: 1.2 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

### Base line 647

Before:

~~~~
| MAT-088 | — | 1.05 | — | durable_general | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | compressed for shipping | labor content: 5 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
~~~~

After:

~~~~
| MAT-088 | — | 1.05 | — | durable_general | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | compressed for shipping | labor content: 5 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
~~~~

### Base line 648

Before:

~~~~
| MAT-089 | ASSUMPTION typical bag | — | — | durable_general | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | natural fills (straw, DZ-LOCAL-149) use the straw record | labor content: 4 hours of production or recovery at level 1 (2 VU per 8-hour day) | — |
~~~~

After:

~~~~
| MAT-089 | ASSUMPTION typical bag | — | — | durable_general | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | natural fills (straw, DZ-LOCAL-149) use the straw record | labor content: 4 hours of production or recovery at level 1 (2 VU per 8-hour day) | — |
~~~~

### Base line 649

Before:

~~~~
| MAT-090 | — | 1.05 | 768 | durable_general | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | in Dead Zone a tarpaulin (DZ-LOCAL-151) is the local analogue | labor content: 6 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
~~~~

After:

~~~~
| MAT-090 | — | 1.05 | 768 | durable_general | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | in Dead Zone a tarpaulin (DZ-LOCAL-151) is the local analogue | labor content: 6 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
~~~~

### Base line 650

Before:

~~~~
| MAT-091 | — | 1.10 | 173 | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | shelf life limited | labor content: 2 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
~~~~

After:

~~~~
| MAT-091 | — | 1.10 | 173 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | shelf life limited | labor content: 2 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
~~~~

### Base line 651

Before:

~~~~
| MAT-092 | SOURCE computed: glass density about 2.5 g/cm3 x 3.2 mm | 1.30 | 2672 | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | approved 6 sq ft pane; bulk 17 panes, small 1 pane | existing catalogue valuation DZ-LOCAL-064 (15 points per pane); approved 6 sq ft per pane | — |
~~~~

After:

~~~~
| MAT-092 | SOURCE computed: glass density about 2.5 g/cm3 x 3.2 mm | 1.30 | 2672 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | approved 6 sq ft pane; bulk 17 panes, small 1 pane | existing catalogue valuation DZ-LOCAL-064 (15 points per pane); approved 6 sq ft per pane | — |
~~~~

### Base line 652

Before:

~~~~
| MAT-093 | ASSUMPTION typical type L wall | 1.10 | 460 | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | salvage normal in Dead Zone; DZ-LOCAL-106 fittings are a separate lot | labor content: 0.4 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

After:

~~~~
| MAT-093 | ASSUMPTION typical type L wall | 1.10 | 460 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | salvage normal in Dead Zone; DZ-LOCAL-106 fittings are a separate lot | labor content: 0.4 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

### Base line 653

Before:

~~~~
| MAT-094 | — | 1.10 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | not produced locally in Dead Zone; salvage only | labor content: 0.3 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

After:

~~~~
| MAT-094 | — | 1.10 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | not produced locally in Dead Zone; salvage only | labor content: 0.3 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

### Base line 654

Before:

~~~~
| MAT-095 | — | 1.05 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | DZ catalogue values copper wire per foot with no stated gauge: gauge and insulation must be declared | existing catalogue valuation DZ-LOCAL-031 (4 points per ft); trade unit mapping needs a declared size | — |
~~~~

After:

~~~~
| MAT-095 | — | 1.05 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | DZ catalogue values copper wire per foot with no stated gauge: gauge and insulation must be declared | existing catalogue valuation DZ-LOCAL-031 (4 points per ft); trade unit mapping needs a declared size | — |
~~~~

### Base line 655

Before:

~~~~
| MAT-096 | — | 1.15 | 4480 | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | needs pipe; counts as one fitting | labor content: 12 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

After:

~~~~
| MAT-096 | — | 1.15 | 4480 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | needs pipe; counts as one fitting | labor content: 12 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

### Base line 656

Before:

~~~~
| MAT-097 | — | 1.15 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | needs pipe | labor content: 8 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

After:

~~~~
| MAT-097 | — | 1.15 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | needs pipe | labor content: 8 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

### Base line 657

Before:

~~~~
| MAT-098 | — | 1.10 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | made from steel sheet MAT-007 | labor content: 3 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

After:

~~~~
| MAT-098 | — | 1.10 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | made from steel sheet MAT-007 | labor content: 3 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

### Base line 658

Before:

~~~~
| MAT-099 | — | 1.10 | — | durable_general | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | — | labor content: 2 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
~~~~

After:

~~~~
| MAT-099 | — | 1.10 | — | durable_general | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | — | labor content: 2 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
~~~~

### Base line 659

Before:

~~~~
| MAT-100 | SOURCE standard US bag | 1.03 | 60160 | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | kiln product; in Dead Zone only from salvage or a working kiln | labor content: 16 hours of production or recovery at level 4 (8 VU per 8-hour day) | — |
~~~~

After:

~~~~
| MAT-100 | SOURCE standard US bag | 1.03 | 60160 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | kiln product; in Dead Zone only from salvage or a working kiln | labor content: 16 hours of production or recovery at level 4 (8 VU per 8-hour day) | — |
~~~~

### Base line 660

Before:

~~~~
| MAT-101 | SOURCE standard US bag | 1.03 | 32000 | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | usable as mortar or render binder | labor content: 10 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

After:

~~~~
| MAT-101 | SOURCE standard US bag | 1.03 | 32000 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | usable as mortar or render binder | labor content: 10 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

### Base line 661

Before:

~~~~
| MAT-102 | SOURCE AISC shape table | — | 5100 | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | value follows scrap steel per lb (DZ-LOCAL-134) times 3.19 lb per foot | existing catalogue valuation DZ-LOCAL-134 (5 points per lb, 4 points = 1 VU) x 3.19 lb | — |
~~~~

After:

~~~~
| MAT-102 | SOURCE AISC shape table | — | 5100 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | value follows scrap steel per lb (DZ-LOCAL-134) times 3.19 lb per foot | existing catalogue valuation DZ-LOCAL-134 (5 points per lb, 4 points = 1 VU) x 3.19 lb | — |
~~~~

### Base line 26

Before:

~~~~
A worker one competency level below the requirement may perform qualified work only under appropriate qualified supervision with a −10 check modifier, subject to the established resolution and stacking rules. At scales 9–10 the supervising lead is mandatory and holds level V in the lead discipline; the source-specific DZ-P-001 alternative remains Proposed. General laborers do not need the same competency as qualified tradespeople; ownership of tools or payment of wages does not confer eligibility. Projects requiring supervision cannot begin without it. If supervision lapses, pause affected work, retain completed progress, and resume when valid supervision is restored. Independent work still needs its own prerequisites.
~~~~

After:

~~~~
A worker one competency level below the requirement may perform qualified work only under appropriate qualified supervision with a −10 check modifier, subject to the established resolution and stacking rules. At scales 9–10 the supervising lead is mandatory and holds level V in the lead discipline; the source game's catalogue alternative (DZ-P-001) remains Proposed. General laborers do not need the same competency as qualified tradespeople; ownership of tools or payment of wages does not confer eligibility. Projects requiring supervision cannot begin without it. If supervision lapses, pause affected work, retain completed progress, and resume when valid supervision is restored. Independent work still needs its own prerequisites.
~~~~

### Base line 53

Before:

~~~~
Replace mandatory Blackbox-era associations with configurable construction method profiles based on actual methods and resources. The original Core/Signal Lost/Dead Zone profiles remain available as setting-specific examples, not universal defaults.
~~~~

After:

~~~~
Replace mandatory Blackbox-era associations with configurable construction method profiles based on actual methods and resources. The source game's three profiles are archived in the Blackbox reference configuration as setting-specific examples, not universal defaults.
~~~~

### Base line 188

Before:

~~~~
Scales 8 to 10 follow the existing rules unchanged: elapsed minimum = hours / crew (up to the maximum) plus curing; one D100 per declared stage; the competency gate and one level short under supervision at -10. A supervising lead (for scale 9 and above) holds competency V in the lead discipline or DZ-P-001 Reconstruction engineering practice (P). Stages are required at scale 8 and above (F21 already allows them from scale 5): site and foundation, structure, enclosure, services, finish. No percentages are fixed.
~~~~

After:

~~~~
Scales 8 to 10 follow the existing rules unchanged: elapsed minimum = hours / crew (up to the maximum) plus curing; one D100 per declared stage; the competency gate and one level short under supervision at -10. A supervising lead (for scale 9 and above) holds competency V in the lead discipline or the source game's catalogue competency DZ-P-001 Reconstruction engineering practice (P). Stages are required at scale 8 and above (F21 already allows them from scale 5): site and foundation, structure, enclosure, services, finish. No percentages are fixed.
~~~~

### Base line 192

Before:

~~~~
- Hours per square foot: **2.0 for low-mechanization hand building (ASSUMPTION within the 2 to 2.5 range reported for hand-built houses; Open Source Ecology, a secondary source)**. The mechanized figure is **0.82** (SOURCE: US Bureau of Labor Statistics 1969, 1,337 on-site man-hours for a 1,622 sq ft new house). The mechanized figure is shown for comparison only, because Dead Zone is low-mechanization.
~~~~

After:

~~~~
- Hours per square foot: **2.0 for low-mechanization hand building (ASSUMPTION within the 2 to 2.5 range reported for hand-built houses; Open Source Ecology, a secondary source)**. The mechanized figure is **0.82** (SOURCE: US Bureau of Labor Statistics 1969, 1,337 on-site man-hours for a 1,622 sq ft new house). The mechanized figure is shown for comparison only, because the base is the low-mechanization base.
~~~~

### Base line 215

Before:

~~~~
- **Competencies:** Carpentry G-041, Masonry G-042, Plumbing fundamentals G-043, Roofing G-044, Insulation and weatherproofing G-046, Building maintenance G-047 (the natural lead for F22C routine maintenance), Site measurement G-050, Earthen construction DZ-G-050, Dry stone construction DZ-G-051, Reconstruction engineering practice DZ-P-001. The governing skill is Construction (INT). Ownership of tools confers no competency.
~~~~

After:

~~~~
- **Competencies:** Carpentry G-041, Masonry G-042, Plumbing fundamentals G-043, Roofing G-044, Insulation and weatherproofing G-046, Building maintenance G-047 (the natural lead for F22C routine maintenance), Site measurement G-050, and the source game's catalogue competencies (see Catalogue Interfaces) Earthen construction DZ-G-050, Dry stone construction DZ-G-051 and Reconstruction engineering practice DZ-P-001. The governing skill is Construction (INT). Ownership of tools confers no competency.
~~~~

### Base line 221

Before:

~~~~
1. In Dead Zone the labor-only cost of a family house at the required level wage is up to 3,000 VU (2,000 hours at the competency V wage of 12 VU per 8-hour day; an upper bound because crews can be mixed), against starting funds of 100 VU. Ownership by purchase or building from funds is out of reach for starting characters; custody, shared construction and agreements are the realistic routes. This is a consequence, not a price anchor.
~~~~

After:

~~~~
1. In the source game's reference configuration the labor-only cost of a family house at the required level wage is up to 3,000 VU (2,000 hours at the competency V wage of 12 VU per 8-hour day; an upper bound because crews can be mixed), against starting funds of 100 VU. Ownership by purchase or building from funds is out of reach for starting characters; custody, shared construction and agreements are the realistic routes. This is a consequence, not a price anchor.
~~~~

### Base line 244

Before:

~~~~
Hours in section 2 are the low-mechanization base. Multiply by the profile factor: **Core 0.41** (powered tools, delivered materials, machine excavation (BLS 1969 mechanized house 0.82 h/sq ft)), **Signal Lost 0.70** (some powered tools and salvaged machinery, fuel and parts uncertain (ASSUMPTION)), **Dead Zone 1.00** (hand tools and draft animals; the 2.0 h/sq ft low-mechanization base). The ladder scale is read from the **profile-adjusted** hours. **The crew maximum is that scale's own** (N-1, author direction 2026-12-09): an profile factor that moves a project to a lower scale gives it that scale's smaller crew maximum, one that moves it to a higher scale the larger, and the same crew maximum is used for every scheduling and elapsed-time figure. Hours, the ladder and curing are unchanged. A Dead Zone community that regains machinery earns the Signal Lost factor for projects that use it, which is a campaign fact the table does not decide.
~~~~

After:

~~~~
Hours in section 2 are the low-mechanization base. Multiply by the profile factor: the factor supplied by the campaign profile for its construction method (the Blackbox reference profiles supply **0.41** for powered tools, delivered materials and machine excavation (BLS 1969 mechanized house 0.82 h/sq ft), **0.70** for some powered tools and salvaged machinery with fuel and parts uncertain (ASSUMPTION), and **1.00** for hand tools and draft animals, the 2.0 h/sq ft low-mechanization base). The ladder scale is read from the **profile-adjusted** hours. **The crew maximum is that scale's own** (N-1, author direction 2026-12-09): an profile factor that moves a project to a lower scale gives it that scale's smaller crew maximum, one that moves it to a higher scale the larger, and the same crew maximum is used for every scheduling and elapsed-time figure. Hours, the ladder and curing are unchanged. A Dead Zone community that regains machinery earns the Signal Lost factor for projects that use it, which is a campaign fact the table does not decide.
~~~~

### Base line 244

Before:

~~~~
Hours in section 2 are the low-mechanization base. Multiply by the profile factor: the factor supplied by the campaign profile for its construction method (the Blackbox reference profiles supply **0.41** for powered tools, delivered materials and machine excavation (BLS 1969 mechanized house 0.82 h/sq ft), **0.70** for some powered tools and salvaged machinery with fuel and parts uncertain (ASSUMPTION), and **1.00** for hand tools and draft animals, the 2.0 h/sq ft low-mechanization base). The ladder scale is read from the **profile-adjusted** hours. **The crew maximum is that scale's own** (N-1, author direction 2026-12-09): an profile factor that moves a project to a lower scale gives it that scale's smaller crew maximum, one that moves it to a higher scale the larger, and the same crew maximum is used for every scheduling and elapsed-time figure. Hours, the ladder and curing are unchanged. A Dead Zone community that regains machinery earns the Signal Lost factor for projects that use it, which is a campaign fact the table does not decide.
~~~~

After:

~~~~
Hours in section 2 are the low-mechanization base. Multiply by the profile factor: the factor supplied by the campaign profile for its construction method (the Blackbox reference profiles supply **0.41** for powered tools, delivered materials and machine excavation (BLS 1969 mechanized house 0.82 h/sq ft), **0.70** for some powered tools and salvaged machinery with fuel and parts uncertain (ASSUMPTION), and **1.00** for hand tools and draft animals, the 2.0 h/sq ft low-mechanization base). The ladder scale is read from the **profile-adjusted** hours. **The crew maximum is that scale's own** (N-1, author direction 2026-12-09): a profile factor that moves a project to a lower scale gives it that scale's smaller crew maximum, one that moves it to a higher scale the larger, and the same crew maximum is used for every scheduling and elapsed-time figure. Hours, the ladder and curing are unchanged. A Dead Zone community that regains machinery earns the Signal Lost factor for projects that use it, which is a campaign fact the table does not decide.
~~~~

### Base line 244

Before:

~~~~
Hours in section 2 are the low-mechanization base. Multiply by the profile factor: the factor supplied by the campaign profile for its construction method (the Blackbox reference profiles supply **0.41** for powered tools, delivered materials and machine excavation (BLS 1969 mechanized house 0.82 h/sq ft), **0.70** for some powered tools and salvaged machinery with fuel and parts uncertain (ASSUMPTION), and **1.00** for hand tools and draft animals, the 2.0 h/sq ft low-mechanization base). The ladder scale is read from the **profile-adjusted** hours. **The crew maximum is that scale's own** (N-1, author direction 2026-12-09): a profile factor that moves a project to a lower scale gives it that scale's smaller crew maximum, one that moves it to a higher scale the larger, and the same crew maximum is used for every scheduling and elapsed-time figure. Hours, the ladder and curing are unchanged. A Dead Zone community that regains machinery earns the Signal Lost factor for projects that use it, which is a campaign fact the table does not decide.
~~~~

After:

~~~~
Hours in section 2 are the low-mechanization base. Multiply by the profile factor: the factor supplied by the campaign profile for its construction method (the Blackbox reference profiles supply **0.41** for powered tools, delivered materials and machine excavation (BLS 1969 mechanized house 0.82 h/sq ft), **0.70** for some powered tools and salvaged machinery with fuel and parts uncertain (ASSUMPTION), and **1.00** for hand tools and draft animals, the 2.0 h/sq ft low-mechanization base). The ladder scale is read from the **profile-adjusted** hours. **The crew maximum is that scale's own** (N-1, author direction 2026-12-09): a profile factor that moves a project to a lower scale gives it that scale's smaller crew maximum, one that moves it to a higher scale the larger, and the same crew maximum is used for every scheduling and elapsed-time figure. Hours, the ladder and curing are unchanged. A community that regains machinery earns the factor of the more mechanized profile for projects that use it (0.70 in the Blackbox reference profiles), which is a campaign fact the table does not decide.
~~~~

### Base line 264

Before:

~~~~
**Decision (DR-07, 2026-12-08, Option B).** The profile multipliers (the Blackbox reference profiles supply 0.41, 0.70 and 1.00), the site factors (easy 0.90, ordinary 1.00, difficult 1.25, severe 1.50), the curing durations (0, 7, 14, 28 days) and the stacking calculation (facility complexity already in the base hours, then era, then site, each multiplying, no cap) are **adjustable defaults**. They are not universally validated construction productivity rates. Approved with five unresolved findings (RF-33 to RF-37); not fully validated or publication-ready. No cap, revised multiplier or new mechanic is added.
~~~~

After:

~~~~
**Decision (DR-07, 2026-12-08, Option B).** The profile multipliers (the Blackbox reference profiles supply 0.41, 0.70 and 1.00), the site factors (easy 0.90, ordinary 1.00, difficult 1.25, severe 1.50), the curing durations (0, 7, 14, 28 days) and the stacking calculation (facility complexity already in the base hours, then profile, then site, each multiplying, no cap) are **adjustable defaults**. They are not universally validated construction productivity rates. Approved with five unresolved findings (RF-33 to RF-37); not fully validated or publication-ready. No cap, revised multiplier or new mechanic is added.
~~~~

### Base line 274

Before:

~~~~
Stacking is shown without any cap: on a 1,000-hour baseline the lowest combination (Core, easy) gives 369 hours and the highest (Dead Zone, severe) gives 1,500, a spread of about 4.07 times. The difficult factor 1.25 is applied the same way. Elapsed-time figures for the Dead Zone ordinary rows equal the section 6.3 table (31.2 and 38.2 days).
~~~~

After:

~~~~
Stacking is shown without any cap: on a 1,000-hour baseline the lowest combination (the lowest profile factor, easy) gives 369 hours and the highest (Dead Zone, severe) gives 1,500, a spread of about 4.07 times. The difficult factor 1.25 is applied the same way. Elapsed-time figures for the Dead Zone ordinary rows equal the section 6.3 table (31.2 and 38.2 days).
~~~~

### Base line 274

Before:

~~~~
Stacking is shown without any cap: on a 1,000-hour baseline the lowest combination (the lowest profile factor, easy) gives 369 hours and the highest (Dead Zone, severe) gives 1,500, a spread of about 4.07 times. The difficult factor 1.25 is applied the same way. Elapsed-time figures for the Dead Zone ordinary rows equal the section 6.3 table (31.2 and 38.2 days).
~~~~

After:

~~~~
Stacking is shown without any cap: on a 1,000-hour baseline the lowest combination (the lowest profile factor, easy) gives 369 hours and the highest (the highest profile factor, severe) gives 1,500, a spread of about 4.07 times. The difficult factor 1.25 is applied the same way. Elapsed-time figures for the Dead Zone ordinary rows equal the section 6.3 table (31.2 and 38.2 days).
~~~~

### Base line 274

Before:

~~~~
Stacking is shown without any cap: on a 1,000-hour baseline the lowest combination (the lowest profile factor, easy) gives 369 hours and the highest (the highest profile factor, severe) gives 1,500, a spread of about 4.07 times. The difficult factor 1.25 is applied the same way. Elapsed-time figures for the Dead Zone ordinary rows equal the section 6.3 table (31.2 and 38.2 days).
~~~~

After:

~~~~
Stacking is shown without any cap: on a 1,000-hour baseline the lowest combination (the lowest profile factor, easy) gives 369 hours and the highest (the highest profile factor, severe) gives 1,500, a spread of about 4.07 times. The difficult factor 1.25 is applied the same way. Elapsed-time figures for the factor 1.00 ordinary rows equal the section 6.3 table (31.2 and 38.2 days).
~~~~

### Base line 276

Before:

~~~~
**Findings (all unresolved for final publication review; no evidence, explanation or justification is invented):** RF-33 limited evidentiary basis for Core 0.41 (one 1969 house figure, 0.82 h per sq ft against 2.0, not validated against broader data); RF-34 no source for Signal Lost 0.70; RF-35 no source for the site factors; RF-36 no source for the curing durations; RF-37 uncapped stacking of modifiers. The final comprehensive audit must evaluate the evidentiary basis, cross-era consistency, stacking behavior and practical gameplay consequences.
~~~~

After:

~~~~
**Findings (all unresolved for final publication review; no evidence, explanation or justification is invented):** RF-33 limited evidentiary basis for the 0.41 factor (one 1969 house figure, 0.82 h per sq ft against 2.0, not validated against broader data); RF-34 no source for Signal Lost 0.70; RF-35 no source for the site factors; RF-36 no source for the curing durations; RF-37 uncapped stacking of modifiers. The final comprehensive audit must evaluate the evidentiary basis, cross-era consistency, stacking behavior and practical gameplay consequences.
~~~~

### Base line 276

Before:

~~~~
**Findings (all unresolved for final publication review; no evidence, explanation or justification is invented):** RF-33 limited evidentiary basis for the 0.41 factor (one 1969 house figure, 0.82 h per sq ft against 2.0, not validated against broader data); RF-34 no source for Signal Lost 0.70; RF-35 no source for the site factors; RF-36 no source for the curing durations; RF-37 uncapped stacking of modifiers. The final comprehensive audit must evaluate the evidentiary basis, cross-era consistency, stacking behavior and practical gameplay consequences.
~~~~

After:

~~~~
**Findings (all unresolved for final publication review; no evidence, explanation or justification is invented):** RF-33 limited evidentiary basis for the 0.41 factor (one 1969 house figure, 0.82 h per sq ft against 2.0, not validated against broader data); RF-34 no source for the 0.70 factor; RF-35 no source for the site factors; RF-36 no source for the curing durations; RF-37 uncapped stacking of modifiers. The final comprehensive audit must evaluate the evidentiary basis, cross-era consistency, stacking behavior and practical gameplay consequences.
~~~~

### Base line 276

Before:

~~~~
**Findings (all unresolved for final publication review; no evidence, explanation or justification is invented):** RF-33 limited evidentiary basis for the 0.41 factor (one 1969 house figure, 0.82 h per sq ft against 2.0, not validated against broader data); RF-34 no source for the 0.70 factor; RF-35 no source for the site factors; RF-36 no source for the curing durations; RF-37 uncapped stacking of modifiers. The final comprehensive audit must evaluate the evidentiary basis, cross-era consistency, stacking behavior and practical gameplay consequences.
~~~~

After:

~~~~
**Findings (all unresolved for final publication review; no evidence, explanation or justification is invented):** RF-33 limited evidentiary basis for the 0.41 factor (one 1969 house figure, 0.82 h per sq ft against 2.0, not validated against broader data); RF-34 no source for the 0.70 factor; RF-35 no source for the site factors; RF-36 no source for the curing durations; RF-37 uncapped stacking of modifiers. The final comprehensive audit must evaluate the evidentiary basis, cross-profile consistency, stacking behavior and practical gameplay consequences.
~~~~

### Base line 279

Before:

~~~~
**Direction.** F22D 6.3 reads the ladder scale from the profile-adjusted hours; the elapsed-time tables had used the crew maximum of the base (Dead Zone) scale instead. They now use the crew maximum of the scale actually read. Hours, the ladder (scales 1 to 10), the worker-day rule (labor hours / (crew x 8)), curing and the era and site factors are unchanged; no crew size or multiplier is added.
~~~~

After:

~~~~
**Direction.** F22D 6.3 reads the ladder scale from the profile-adjusted hours; the elapsed-time tables had used the crew maximum of the base scale instead. They now use the crew maximum of the scale actually read. Hours, the ladder (scales 1 to 10), the worker-day rule (labor hours / (crew x 8)), curing and the era and site factors are unchanged; no crew size or multiplier is added.
~~~~

### Base line 279

Before:

~~~~
**Direction.** F22D 6.3 reads the ladder scale from the profile-adjusted hours; the elapsed-time tables had used the crew maximum of the base scale instead. They now use the crew maximum of the scale actually read. Hours, the ladder (scales 1 to 10), the worker-day rule (labor hours / (crew x 8)), curing and the era and site factors are unchanged; no crew size or multiplier is added.
~~~~

After:

~~~~
**Direction.** F22D 6.3 reads the ladder scale from the profile-adjusted hours; the elapsed-time tables had used the crew maximum of the base scale instead. They now use the crew maximum of the scale actually read. Hours, the ladder (scales 1 to 10), the worker-day rule (labor hours / (crew x 8)), curing and the profile and site factors are unchanged; no crew size or multiplier is added.
~~~~

### Base line 281

Before:

~~~~
**Core family house.** 2,000 x 0.41 = 820 hours is scale 7 (1,200 hours, 6 workers): 820 / (6 x 8) = **17.1 days**, curing 0. The earlier 12.8 days was 820 / (8 x 8), the crew of scale 8. Signal Lost (1,400 hours, scale 8) and Dead Zone (2,000 hours, scale 8) are unchanged, 21.9 and 31.2 days. All 14 Dead Zone figures are unchanged (the profile-read scale is the base scale); 17 of the 28 Core and Signal Lost figures change, listed here (only these):
~~~~

After:

~~~~
**Family house at factor 0.41.** 2,000 x 0.41 = 820 hours is scale 7 (1,200 hours, 6 workers): 820 / (6 x 8) = **17.1 days**, curing 0. The earlier 12.8 days was 820 / (8 x 8), the crew of scale 8. Signal Lost (1,400 hours, scale 8) and Dead Zone (2,000 hours, scale 8) are unchanged, 21.9 and 31.2 days. All 14 Dead Zone figures are unchanged (the profile-read scale is the base scale); 17 of the 28 Core and Signal Lost figures change, listed here (only these):
~~~~

### Base line 281

Before:

~~~~
**Family house at factor 0.41.** 2,000 x 0.41 = 820 hours is scale 7 (1,200 hours, 6 workers): 820 / (6 x 8) = **17.1 days**, curing 0. The earlier 12.8 days was 820 / (8 x 8), the crew of scale 8. Signal Lost (1,400 hours, scale 8) and Dead Zone (2,000 hours, scale 8) are unchanged, 21.9 and 31.2 days. All 14 Dead Zone figures are unchanged (the profile-read scale is the base scale); 17 of the 28 Core and Signal Lost figures change, listed here (only these):
~~~~

After:

~~~~
**Family house at factor 0.41.** 2,000 x 0.41 = 820 hours is scale 7 (1,200 hours, 6 workers): 820 / (6 x 8) = **17.1 days**, curing 0. The earlier 12.8 days was 820 / (8 x 8), the crew of scale 8. The 0.70 factor (1,400 hours, scale 8) and the 1.00 factor (2,000 hours, scale 8) are unchanged, 21.9 and 31.2 days. All 14 Dead Zone figures are unchanged (the profile-read scale is the base scale); 17 of the 28 Core and Signal Lost figures change, listed here (only these):
~~~~

### Base line 281

Before:

~~~~
**Family house at factor 0.41.** 2,000 x 0.41 = 820 hours is scale 7 (1,200 hours, 6 workers): 820 / (6 x 8) = **17.1 days**, curing 0. The earlier 12.8 days was 820 / (8 x 8), the crew of scale 8. The 0.70 factor (1,400 hours, scale 8) and the 1.00 factor (2,000 hours, scale 8) are unchanged, 21.9 and 31.2 days. All 14 Dead Zone figures are unchanged (the profile-read scale is the base scale); 17 of the 28 Core and Signal Lost figures change, listed here (only these):
~~~~

After:

~~~~
**Family house at factor 0.41.** 2,000 x 0.41 = 820 hours is scale 7 (1,200 hours, 6 workers): 820 / (6 x 8) = **17.1 days**, curing 0. The earlier 12.8 days was 820 / (8 x 8), the crew of scale 8. The 0.70 factor (1,400 hours, scale 8) and the 1.00 factor (2,000 hours, scale 8) are unchanged, 21.9 and 31.2 days. All 14 figures at factor 1.00 are unchanged (the profile-read scale is the base scale); 17 of the 28 Core and Signal Lost figures change, listed here (only these):
~~~~

### Base line 281

Before:

~~~~
**Family house at factor 0.41.** 2,000 x 0.41 = 820 hours is scale 7 (1,200 hours, 6 workers): 820 / (6 x 8) = **17.1 days**, curing 0. The earlier 12.8 days was 820 / (8 x 8), the crew of scale 8. The 0.70 factor (1,400 hours, scale 8) and the 1.00 factor (2,000 hours, scale 8) are unchanged, 21.9 and 31.2 days. All 14 figures at factor 1.00 are unchanged (the profile-read scale is the base scale); 17 of the 28 Core and Signal Lost figures change, listed here (only these):
~~~~

After:

~~~~
**Family house at factor 0.41.** 2,000 x 0.41 = 820 hours is scale 7 (1,200 hours, 6 workers): 820 / (6 x 8) = **17.1 days**, curing 0. The earlier 12.8 days was 820 / (8 x 8), the crew of scale 8. The 0.70 factor (1,400 hours, scale 8) and the 1.00 factor (2,000 hours, scale 8) are unchanged, 21.9 and 31.2 days. All 14 figures at factor 1.00 are unchanged (the profile-read scale is the base scale); 17 of the 28 figures at factors 0.41 and 0.70 change, listed here (only these):
~~~~

### Base line 303

Before:

~~~~
The required competency level of a scale that changes with the era (for example the hut, scale 5 level III in Core and scale 6 level IV in Dead Zone) is not addressed here and is not changed.
~~~~

After:

~~~~
The required competency level of a scale that changes with the profile (for example the hut: scale 5 level III at factor 0.41 and scale 6 level IV at factor 1.00) is not addressed here and is not changed.
~~~~

### Base line 324

Before:

~~~~
**Worked examples.** Each uses the existing formula: baseline hours = rate × quantity; profile hours = baseline × profile factor (the Blackbox reference profiles supply 0.41, 0.70 and 1.00), rounded to a whole hour; site factor ordinary 1.00 except the last column, which applies the severe site factor 1.50 to the Dead Zone figure. **The quantities are example inputs only, not canonical requirements.**
~~~~

After:

~~~~
**Worked examples.** Each uses the existing formula: baseline hours = rate × quantity; profile hours = baseline × profile factor (the Blackbox reference profiles supply 0.41, 0.70 and 1.00), rounded to a whole hour; site factor ordinary 1.00 except the last column, which applies the severe site factor 1.50 to the factor 1.00 figure. **The quantities are example inputs only, not canonical requirements.**
~~~~

### Base line 370

Before:

~~~~
**Decision (D1, approved).** Electrical work (small power installation, power wiring run) is led by an existing electrical competency by era: G-071 Electrical fundamentals (any era, the Core and Signal Lost default), SL-G-011 Temporary power distribution (Signal Lost temporary installations) and DZ-G-047 Low-power electrical distribution (Dead Zone). No competency is created. Required levels, hours, rates and mixed-crew values are unchanged.
~~~~

After:

~~~~
**Decision (D1, approved).** Electrical work (small power installation, power wiring run) is led by an existing electrical competency by profile: G-071 Electrical fundamentals (any profile; the default for the 0.41 and 0.70 factors), the source game's catalogue competency SL-G-011 Temporary power distribution (temporary installations) and the source game's catalogue competency DZ-G-047 Low-power electrical distribution (low-mechanization profile). No competency is created. Required levels, hours, rates and mixed-crew values are unchanged.
~~~~

### Base line 374

Before:

~~~~
**Dead Zone maintenance note.** Once built, a Dead Zone well, latrine and track are kept up by the existing maintenance competencies: DZ-G-019 Manual well maintenance (well), DZ-G-022 Composting sanitation (latrine pit) and DZ-G-053 Community road maintenance (gravel track). They are maintenance competencies and do not lead construction.
~~~~

After:

~~~~
**Low-mechanization maintenance note.** Once built, a well, latrine and track in a low-mechanization profile are kept up by the existing maintenance competencies (source game's catalogue keys): DZ-G-019 Manual well maintenance (well), DZ-G-022 Composting sanitation (latrine pit) and DZ-G-053 Community road maintenance (gravel track). They are maintenance competencies and do not lead construction.
~~~~

### Base line 314

Before:

~~~~
| small power installation | kW installed | 40 | 3 | PS-103 | G-071 or DZ-G-047 (Dead Zone) or SL-G-011 (Signal Lost, temporary power) | 4 |
~~~~

After:

~~~~
| small power installation | kW installed | 40 | 3 | PS-103 | G-071 or the source game's catalogue competencies DZ-G-047 (low-mechanization profile) or SL-G-011 (temporary power) | 4 |
~~~~

### Base line 315

Before:

~~~~
| power wiring run | foot of run | 0.10 | 300 | PS-104 | G-071 or DZ-G-047 (Dead Zone) or SL-G-011 (Signal Lost, temporary power) | 3 |
~~~~

After:

~~~~
| power wiring run | foot of run | 0.10 | 300 | PS-104 | G-071 or the source game's catalogue competencies DZ-G-047 (low-mechanization profile) or SL-G-011 (temporary power) | 3 |
~~~~

### Base line 347

Before:

~~~~
| small power installation | G-071 or DZ-G-047 (Dead Zone) or SL-G-011 (Signal Lost, temporary power) | remapped (D1) | D1 (2026-12-09) maps electrical work to G-071 Electrical fundamentals, DZ-G-047 Low-power electrical distribution (Dead Zone) and SL-G-011 Temporary power distribution (Signal Lost); G-043 no longer applies | G-071, DZ-G-047, SL-G-011, G-073, G-074 |
~~~~

After:

~~~~
| small power installation | G-071 or the source game's catalogue competencies DZ-G-047 (low-mechanization profile) or SL-G-011 (temporary power) | remapped (D1) | D1 (2026-12-09) maps electrical work to G-071 Electrical fundamentals, DZ-G-047 Low-power electrical distribution (low-mechanization profile) and SL-G-011 Temporary power distribution (temporary installations), both source-game catalogue competencies; G-043 no longer applies | G-071, DZ-G-047, SL-G-011, G-073, G-074 |
~~~~

### Base line 348

Before:

~~~~
| power wiring run | G-071 or DZ-G-047 (Dead Zone) or SL-G-011 (Signal Lost, temporary power) | remapped (D1) | D1 (2026-12-09) maps electrical work to G-071 Electrical fundamentals, DZ-G-047 Low-power electrical distribution (Dead Zone) and SL-G-011 Temporary power distribution (Signal Lost); G-043 no longer applies | G-071, DZ-G-047, SL-G-011 |
~~~~

After:

~~~~
| power wiring run | G-071 or the source game's catalogue competencies DZ-G-047 (low-mechanization profile) or SL-G-011 (temporary power) | remapped (D1) | D1 (2026-12-09) maps electrical work to G-071 Electrical fundamentals, DZ-G-047 Low-power electrical distribution (low-mechanization profile) and SL-G-011 Temporary power distribution (temporary installations), both source-game catalogue competencies; G-043 no longer applies | G-071, DZ-G-047, SL-G-011 |
~~~~

### Base line 406

Before:

~~~~
**Profile factors.** The generic classes state no era or mechanization level. F22D 6.3 says its hours are the low-mechanization base and multiplies them by the profile factors (the Blackbox reference profiles supply 0.41, 0.70 and 1.00); F22G uses the profile-adjusted F22D hours. No source says whether the generic class hours are era-neutral, a Dead Zone base or something else, and no factor is applied to them here. Applying the F22D factors does not reproduce the generic values in any single era:
~~~~

After:

~~~~
**Profile factors.** The generic classes state no profile or mechanization level. F22D 6.3 says its hours are the low-mechanization base and multiplies them by the profile factors (the Blackbox reference profiles supply 0.41, 0.70 and 1.00); F22G uses the profile-adjusted F22D hours. No source says whether the generic class hours are profile-neutral, the low-mechanization base or something else, and no factor is applied to them here. Applying the F22D factors does not reproduce the generic values in any single profile:
~~~~

### Base line 418

Before:

~~~~
**Decision (D2, approved with consistency verification).** The generic hours in DESIGN-NOTES 7.4 (Small 40, Medium 400, Large 2,000, Major 8,000+) are the **Dead Zone low-mechanization base**, the same base as every F22D named-facility value. For an unmapped structure the profile hours are the base hours times the approved profile factor (Core 0.41, Signal Lost 0.70, Dead Zone 1.00; site factors as in 6.3a), rounded to a whole hour. The ladder scale and its crew maximum are then read from the profile hours (6.3b). A named facility still follows precedence 1 in 6.5a (its F22D row), so the disagreement in 6.5a between a generic value and a named-facility value is settled by that precedence, not by averaging. No factor, hour or crew value is added.
~~~~

After:

~~~~
**Decision (D2, approved with consistency verification).** The generic hours in DESIGN-NOTES 7.4 (Small 40, Medium 400, Large 2,000, Major 8,000+) are the **low-mechanization base**, the same base as every F22D named-facility value. For an unmapped structure the profile hours are the base hours times the approved profile factor (the Blackbox reference profiles supply 0.41, 0.70 and 1.00; site factors as in 6.3a), rounded to a whole hour. The ladder scale and its crew maximum are then read from the profile hours (6.3b). A named facility still follows precedence 1 in 6.5a (its F22D row), so the disagreement in 6.5a between a generic value and a named-facility value is settled by that precedence, not by averaging. No factor, hour or crew value is added.
~~~~

### Base line 431

Before:

~~~~
2. DESIGN-NOTES 7.4 prints crew 6, 12 and 30 for Medium, Large and Major. Against the ladder at the Dead Zone base the crew maxima are 4, 8 and 12. The approved 7.4 text is not edited and this procedure does not use its printed crews; elapsed time follows 6.3b. Which crew governs is reported to the author for decision.
~~~~

After:

~~~~
2. DESIGN-NOTES 7.4 prints crew 6, 12 and 30 for Medium, Large and Major. Against the ladder at the base the crew maxima are 4, 8 and 12. The approved 7.4 text is not edited and this procedure does not use its printed crews; elapsed time follows 6.3b. Which crew governs is reported to the author for decision.
~~~~

### Base line 449

Before:

~~~~
4. **Time.** Use the profile hours and crew ceiling in 6.3–6.3b, applying any site adjustment to baseline hours under DR-07. Record the final labor hours. Day estimates throughout these tables are for planning. Divide hours by eight times the actual crew within the ceiling. Halving the crew doubles only this work time. Add waiting and curing once (timber 0, masonry 7, earthen 14, concrete 28 days). At ordinary Dead Zone rates the hut needs 225 ÷ 32 = 7.03125 workdays. The house and workshop each need 2,000 ÷ 64 = 31.25 workdays. With seven days of curing the masonry workshop takes 38.25 days.
~~~~

After:

~~~~
4. **Time.** Use the profile hours and crew ceiling in 6.3–6.3b, applying any site adjustment to baseline hours under DR-07. Record the final labor hours. Day estimates throughout these tables are for planning. Divide hours by eight times the actual crew within the ceiling. Halving the crew doubles only this work time. Add waiting and curing once (timber 0, masonry 7, earthen 14, concrete 28 days). At ordinary rates at factor 1.00 the hut needs 225 ÷ 32 = 7.03125 workdays. The house and workshop each need 2,000 ÷ 64 = 31.25 workdays. With seven days of curing the masonry workshop takes 38.25 days.
~~~~

### Base line 540

Before:

~~~~
Existing records stay: softwood MAT-001, plywood MAT-003, sand MAT-047, gravel MAT-048, mild steel MAT-006, steel sheet MAT-007, nails MAT-016, mortar MAT-049, paint MAT-035. In Dead Zone the existing catalogue valuations are reused where an item exists: glass panes DZ-LOCAL-064, copper wire DZ-LOCAL-031, pipe fittings DZ-LOCAL-106, scrap steel DZ-LOCAL-134, tarpaulins DZ-LOCAL-151, planks and timber, straw, hand-forged and used nails, pulley wheels DZ-LOCAL-111. A crowbar already exists (SKU-EQ-034). Steel sections are a **form** of the steel family, not a new family. Seventeen forms are added (ids MAT-086 to MAT-102); no duplicate of an existing record is created.
~~~~

After:

~~~~
Existing records stay: softwood MAT-001, plywood MAT-003, sand MAT-047, gravel MAT-048, mild steel MAT-006, steel sheet MAT-007, nails MAT-016, mortar MAT-049, paint MAT-035. In the source game's reference configuration the existing catalogue valuations are reused where an item exists: glass panes DZ-LOCAL-064, copper wire DZ-LOCAL-031, pipe fittings DZ-LOCAL-106, scrap steel DZ-LOCAL-134, tarpaulins DZ-LOCAL-151, planks and timber, straw, hand-forged and used nails, pulley wheels DZ-LOCAL-111. A crowbar already exists (SKU-EQ-034). Steel sections are a **form** of the steel family, not a new family. Seventeen forms are added (ids MAT-086 to MAT-102); no duplicate of an existing record is created.
~~~~

### Base line 590

Before:

~~~~
Availability follows the approved R11 category defaults, applied as Proposed: durable general goods C/C (Signal Lost / Dead Zone), specialist and powered goods C/Ra. In Dead Zone the manufactured materials (cement, plastic pipe, fixtures, glass) are salvage or special-order; Dead Zone date eligibility for each remains with F17B. Core and Signal Lost actual transaction prices remain governed by F18 quotes; the approved derived reference valuations and explicit quote requirements are in section 9.
~~~~

After:

~~~~
Availability follows the approved R11 category defaults, applied as Proposed: durable general goods C/C and specialist and powered goods C/Ra (availability codes of the source game's later two profiles). Where a profile lacks industrial supply the manufactured materials (cement, plastic pipe, fixtures, glass) are salvage or special-order; campaign-date eligibility for each remains with F17B. Actual transaction prices in profiles with functioning markets remain governed by F18 quotes; the approved derived reference valuations and explicit quote requirements are in section 9.
~~~~

### Base line 593

Before:

~~~~
A one-thousand-square-foot Dead Zone house takes off at about 3050 VU of materials, or 1550 VU if the 1,500 feet of building wire (valued at the catalogue's 1 VU per foot) is left out, against 1525 VU of mixed-crew labor. Materials are therefore 1.02 times labor without wiring and 2.00 times with it. This is larger than the 50% sensitivity used in F22G, so F22G's labor-only rents are a floor and Dead Zone replacement values are materially higher; the wire valuation is the largest single line and is flagged for review.
~~~~

After:

~~~~
In the source game's reference configuration a one-thousand-square-foot house takes off at about 3050 VU of materials, or 1550 VU if the 1,500 feet of building wire (valued at the catalogue's 1 VU per foot) is left out, against 1525 VU of mixed-crew labor. Materials are therefore 1.02 times labor without wiring and 2.00 times with it. This is larger than the 50% sensitivity used in F22G, so F22G's labor-only rents are a floor and Dead Zone replacement values are materially higher; the wire valuation is the largest single line and is flagged for review.
~~~~

### Base line 593

Before:

~~~~
In the source game's reference configuration a one-thousand-square-foot house takes off at about 3050 VU of materials, or 1550 VU if the 1,500 feet of building wire (valued at the catalogue's 1 VU per foot) is left out, against 1525 VU of mixed-crew labor. Materials are therefore 1.02 times labor without wiring and 2.00 times with it. This is larger than the 50% sensitivity used in F22G, so F22G's labor-only rents are a floor and Dead Zone replacement values are materially higher; the wire valuation is the largest single line and is flagged for review.
~~~~

After:

~~~~
In the source game's reference configuration a one-thousand-square-foot house takes off at about 3050 VU of materials, or 1550 VU if the 1,500 feet of building wire (valued at the catalogue's 1 VU per foot) is left out, against 1525 VU of mixed-crew labor. Materials are therefore 1.02 times labor without wiring and 2.00 times with it. This is larger than the 50% sensitivity used in F22G, so F22G's labor-only rents are a floor and replacement values in that configuration are materially higher; the wire valuation is the largest single line and is flagged for review.
~~~~

### Base line 599

Before:

~~~~
The author approved the 17 material forms (MAT-086 to MAT-102), their trade-unit and measurement definitions, and their bulk and small-package definitions (section 2). **Held, not approved:** every price and valuation, including the Dead Zone VU per unit, the wire valuation and Core dollar package prices; net and shipping masses and labor hours remain ASSUMPTION; availability remains Proposed under the R11 defaults; the equipment records and Dead Zone date eligibility stay Proposed. The records stay in the separate proposed file (DR-22). No price was invented, and no existing material, price or construction cost changed. Verification: the 17 identifiers are contiguous and unused in the approved materials file; every form states a trade unit, a unit definition and both package sizes; no universal mass conversion is used.
~~~~

After:

~~~~
The author approved the 17 material forms (MAT-086 to MAT-102), their trade-unit and measurement definitions, and their bulk and small-package definitions (section 2). **Held, not approved:** every price and valuation, including the profile VU per unit, the wire valuation and the dollar package prices; net and shipping masses and labor hours remain ASSUMPTION; availability remains Proposed under the R11 defaults; the equipment records and Dead Zone date eligibility stay Proposed. The records stay in the separate proposed file (DR-22). No price was invented, and no existing material, price or construction cost changed. Verification: the 17 identifiers are contiguous and unused in the approved materials file; every form states a trade unit, a unit definition and both package sizes; no universal mass conversion is used.
~~~~

### Base line 599

Before:

~~~~
The author approved the 17 material forms (MAT-086 to MAT-102), their trade-unit and measurement definitions, and their bulk and small-package definitions (section 2). **Held, not approved:** every price and valuation, including the profile VU per unit, the wire valuation and the dollar package prices; net and shipping masses and labor hours remain ASSUMPTION; availability remains Proposed under the R11 defaults; the equipment records and Dead Zone date eligibility stay Proposed. The records stay in the separate proposed file (DR-22). No price was invented, and no existing material, price or construction cost changed. Verification: the 17 identifiers are contiguous and unused in the approved materials file; every form states a trade unit, a unit definition and both package sizes; no universal mass conversion is used.
~~~~

After:

~~~~
The author approved the 17 material forms (MAT-086 to MAT-102), their trade-unit and measurement definitions, and their bulk and small-package definitions (section 2). **Held, not approved:** every price and valuation, including the profile VU per unit, the wire valuation and the dollar package prices; net and shipping masses and labor hours remain ASSUMPTION; availability remains Proposed under the R11 defaults; the equipment records and campaign-date eligibility stay Proposed. The records stay in the separate proposed file (DR-22). No price was invented, and no existing material, price or construction cost changed. Verification: the 17 identifiers are contiguous and unused in the approved materials file; every form states a trade unit, a unit definition and both package sizes; no universal mass conversion is used.
~~~~

### Base line 602

Before:

~~~~
Construction materials are pricing class **materials** (RF-106): a Dead Zone purchase is the exact reference VU of the trade unit times the settlement's materials factor, applied once, rounded once to a quarter VU. Whole packages (bulk or small) are paid in full and the remainder is stock; a merchant- or GM-quoted item carries the quote with no factor. **Applied by existing authority:** building wire (MAT-095) is the catalogue copper wire, 4 base points a foot divided by K=4, 1 VU a foot, and structural steel angle (MAT-102) is scrap steel 5 points a pound divided by 4 times 3.19 lb a foot, 3.9875 VU a foot; RF-05 is closed because the wire value is that authority and its weight in the take-off comes from the assumed 1,500 ft quantity. **Applied by creator decision (RF-07 pricing slice):** the fourteen labor-content valuations use exact assumed hours divided by eight times the approved wage; these hours are economic assumptions, not crafting or installation durations. Displayed values in section 2 remain rounded reference displays. **Applied by creator decision (RF-07 second pricing slice):** glass has a six-square-foot reference pane, 3.75 VU per pane and 0.625 VU per square foot; whole-pane purchases round up before settlement adjustment. Small package: one pane (6 sq ft); bulk package: 17 panes (102 sq ft). These are purchase quantities, not changes to the proposed house's consumed area. Five Core/Signal Lost dollar references are approved derived material valuations, not retail prices; twelve remaining forms require explicit GM quotes. Missing quotes are not zero. The proposed family-house take-off is not approved by this pricing decision. Pricing details are in Rf05 Rf07 Construction Pricing 2026 12 10 (historical source file, not included in this edition) as one decision table, and the forms stay Proposed (RF-07 stays open).
~~~~

After:

~~~~
Construction materials are pricing class **materials** (RF-106): a purchase in a profile priced in VU is the exact reference VU of the trade unit times the settlement's materials factor, applied once, rounded once to a quarter VU. Whole packages (bulk or small) are paid in full and the remainder is stock; a merchant- or GM-quoted item carries the quote with no factor. **Applied by existing authority:** building wire (MAT-095) is the catalogue copper wire, 4 base points a foot divided by K=4, 1 VU a foot, and structural steel angle (MAT-102) is scrap steel 5 points a pound divided by 4 times 3.19 lb a foot, 3.9875 VU a foot; RF-05 is closed because the wire value is that authority and its weight in the take-off comes from the assumed 1,500 ft quantity. **Applied by creator decision (RF-07 pricing slice):** the fourteen labor-content valuations use exact assumed hours divided by eight times the approved wage; these hours are economic assumptions, not crafting or installation durations. Displayed values in section 2 remain rounded reference displays. **Applied by creator decision (RF-07 second pricing slice):** glass has a six-square-foot reference pane, 3.75 VU per pane and 0.625 VU per square foot; whole-pane purchases round up before settlement adjustment. Small package: one pane (6 sq ft); bulk package: 17 panes (102 sq ft). These are purchase quantities, not changes to the proposed house's consumed area. Five Core/Signal Lost dollar references are approved derived material valuations, not retail prices; twelve remaining forms require explicit GM quotes. Missing quotes are not zero. The proposed family-house take-off is not approved by this pricing decision. Pricing details are in Rf05 Rf07 Construction Pricing 2026 12 10 (historical source file, not included in this edition) as one decision table, and the forms stay Proposed (RF-07 stays open).
~~~~

### Base line 649

Before:

~~~~
| MAT-090 | — | 1.05 | 768 | durable_general | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | in Dead Zone a tarpaulin (DZ-LOCAL-151) is the local analogue | labor content: 6 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
~~~~

After:

~~~~
| MAT-090 | — | 1.05 | 768 | durable_general | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | in a low-mechanization profile a tarpaulin (DZ-LOCAL-151) is the local analogue | labor content: 6 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
~~~~

### Base line 652

Before:

~~~~
| MAT-093 | ASSUMPTION typical type L wall | 1.10 | 460 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | salvage normal in Dead Zone; DZ-LOCAL-106 fittings are a separate lot | labor content: 0.4 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

After:

~~~~
| MAT-093 | ASSUMPTION typical type L wall | 1.10 | 460 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | salvage normal in a low-mechanization profile; DZ-LOCAL-106 fittings are a separate lot | labor content: 0.4 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

### Base line 653

Before:

~~~~
| MAT-094 | — | 1.10 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | not produced locally in Dead Zone; salvage only | labor content: 0.3 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

After:

~~~~
| MAT-094 | — | 1.10 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | not produced locally in a low-mechanization profile; salvage only | labor content: 0.3 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

### Base line 654

Before:

~~~~
| MAT-095 | — | 1.05 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | DZ catalogue values copper wire per foot with no stated gauge: gauge and insulation must be declared | existing catalogue valuation DZ-LOCAL-031 (4 points per ft); trade unit mapping needs a declared size | — |
~~~~

After:

~~~~
| MAT-095 | — | 1.05 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | the source game's catalogue values copper wire per foot with no stated gauge: gauge and insulation must be declared | existing catalogue valuation DZ-LOCAL-031 (4 points per ft); trade unit mapping needs a declared size | — |
~~~~

### Base line 659

Before:

~~~~
| MAT-100 | SOURCE standard US bag | 1.03 | 60160 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | kiln product; in Dead Zone only from salvage or a working kiln | labor content: 16 hours of production or recovery at level 4 (8 VU per 8-hour day) | — |
~~~~

After:

~~~~
| MAT-100 | SOURCE standard US bag | 1.03 | 60160 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | kiln product; in a low-mechanization profile only from salvage or a working kiln | labor content: 16 hours of production or recovery at level 4 (8 VU per 8-hour day) | — |
~~~~

### Base line 283

Before:

~~~~
| Facility | Era | Profile hours | Scale | Crew at scale | Previous elapsed days (base-scale crew) | Corrected elapsed days |
~~~~

After:

~~~~
| Facility | Profile | Profile hours | Scale | Crew at scale | Previous elapsed days (base-scale crew) | Corrected elapsed days |
~~~~

### Base line 560

Before:

~~~~
## 3. Dead Zone VU (approved framework only)
~~~~

After:

~~~~
## 3. Profile VU (approved framework only)
~~~~
