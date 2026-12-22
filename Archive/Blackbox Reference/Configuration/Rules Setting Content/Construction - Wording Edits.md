# Construction - Wording Edits

Part of the Blackbox reference configuration (CF-036). Original wording of the Construction lines rewritten for campaign-profile neutrality; the mechanical content is unchanged. Provenance: Cindrix `4da167b2368d8878032d30d93af79648b3652d19` (line numbers at that revision).

---

## Line 229 · SHA-256 `1456100749e8dea78b562f29ac11495afab3c1e2c6663e4b466b868b95601aea`

~~~~
The author approved scales 8, 9 and 10, supervising leads at 9 and 10, mandatory declared stages from scale 8, the 14 facility mappings, 2.0 hours per square foot (low mechanization) and the complexity factors as **adjustable defaults**. This section adds the pieces the author required. Crew shares, era factors, site factors, curing days and infrastructure rates began as assumptions subject to the decisions below (the Core factor is the BLS 1969 ratio, 0.82 / 2.0).
~~~~

---

## Line 234 · SHA-256 `a25413fb58b4a0e6ec0280db0dbf66891a1bf265b2576cff699c49a412a42b4a`

~~~~
### 6.2 Mixed-competency crew value (Dead Zone VU)
~~~~

---

## Line 244 · SHA-256 `4ff3b3e15cdc409e59ebc6ae2fbc8ea6ce194ccb4088280f8fa73dfc7c31172e`

~~~~
Hours in section 2 are the low-mechanization (Dead Zone) base. Multiply by the era factor: **Core 0.41** (powered tools, delivered materials, machine excavation (BLS 1969 mechanized house 0.82 h/sq ft)), **Signal Lost 0.70** (some powered tools and salvaged machinery, fuel and parts uncertain (ASSUMPTION)), **Dead Zone 1.00** (hand tools and draft animals; the 2.0 h/sq ft low-mechanization base). The ladder scale is read from the **era-adjusted** hours. **The crew maximum is that scale's own** (N-1, author direction 2026-12-09): an era factor that moves a project to a lower scale gives it that scale's smaller crew maximum, one that moves it to a higher scale the larger, and the same crew maximum is used for every scheduling and elapsed-time figure. Hours, the ladder and curing are unchanged. A Dead Zone community that regains machinery earns the Signal Lost factor for projects that use it, which is a campaign fact the table does not decide.
~~~~

---

## Line 264 · SHA-256 `2ea15b0cc1f0f95ca7e96843374cdeb1dcb297472788bb74550f6c97e2429e7a`

~~~~
**Decision (DR-07, 2026-12-08, Option B).** The era multipliers (Core 0.41, Signal Lost 0.70, Dead Zone 1.00), the site factors (easy 0.90, ordinary 1.00, difficult 1.25, severe 1.50), the curing durations (0, 7, 14, 28 days) and the stacking calculation (facility complexity already in the base hours, then era, then site, each multiplying, no cap) are **adjustable defaults**. They are not universally validated construction productivity rates. Approved with five unresolved findings (RF-33 to RF-37); not fully validated or publication-ready. No cap, revised multiplier or new mechanic is added.
~~~~

---

## Line 266 · SHA-256 `740e7c13a40cca3c6c79eae227c12f5452b47c03b95d2684a89342a17932ab38`

~~~~
**Labor hours and elapsed time stay separate.** Final labor hours = baseline hours × era factor × site factor (rounded once to a whole hour). Curing is calendar waiting. It is added to elapsed time only and is **never** added to labor hours, never paid as labor and never enters the VU crew value of DR-06. Elapsed time is given below only at the maximum crew of the ladder scale read from the final era-adjusted hours (F22D 6.3, N-1), the one crew size the existing rules state for that scale; crew availability is a ceiling, not a promise, and no other crew size is assumed. Earlier versions of this table used the base scale's crew (8 workers) for every era; the Core rows that changed are listed in 6.3b.
~~~~

---

## Line 278 · SHA-256 `78b335a59558af4ced6681d6e95634eb7854d7c1af18c5a23c9db1f1ae3ad2e1`

~~~~
### 6.3b N-1: crew maximum follows the era-read scale (author direction 2026-12-09)
~~~~

---

## Line 279 · SHA-256 `aeb4512e7ddd98fb0884dbc24db058ab8b4e5d4b017c6c9dc6b9d6f616e96606`

~~~~
**Direction.** F22D 6.3 reads the ladder scale from the era-adjusted hours; the elapsed-time tables had used the crew maximum of the base (Dead Zone) scale instead. They now use the crew maximum of the scale actually read. Hours, the ladder (scales 1 to 10), the worker-day rule (labor hours / (crew x 8)), curing and the era and site factors are unchanged; no crew size or multiplier is added.
~~~~

---

## Line 281 · SHA-256 `0cef9c815ac81ac46fb8c1f724e3a1eae479808e01744b0ec43fb3aef25be527`

~~~~
**Core family house.** 2,000 x 0.41 = 820 hours is scale 7 (1,200 hours, 6 workers): 820 / (6 x 8) = **17.1 days**, curing 0. The earlier 12.8 days was 820 / (8 x 8), the crew of scale 8. Signal Lost (1,400 hours, scale 8) and Dead Zone (2,000 hours, scale 8) are unchanged, 21.9 and 31.2 days. All 14 Dead Zone figures are unchanged (the era-read scale is the base scale); 17 of the 28 Core and Signal Lost figures change, listed here (only these):
~~~~

---

## Line 283 · SHA-256 `ba272666f3bceee08dab452d9770ff372553b04a792fe7d0be2f47d3ec49aad1`

~~~~
| Facility | Era | Era hours | Scale | Crew at scale | Previous elapsed days (base-scale crew) | Corrected elapsed days |
~~~~

---

## Line 324 · SHA-256 `920f27348b5078ea47fc778208154ffaa6ab8a9907d29380b8b81e13dbecd254`

~~~~
**Worked examples.** Each uses the existing formula: baseline hours = rate × quantity; era hours = baseline × era factor (Core 0.41, Signal Lost 0.70, Dead Zone 1.00), rounded to a whole hour; site factor ordinary 1.00 except the last column, which applies the severe site factor 1.50 to the Dead Zone figure. **The quantities are example inputs only, not canonical requirements.**
~~~~

---

## Line 386 · SHA-256 `7fe08020b4f9c2e454563a60c80b8abf2e18edce423e4634ee0ff01b86a83f2d`

~~~~
**Precedence.** 1. The approved F22D named-facility mapping. 2. Applicable approved structure-specific rules (the only one found is the F22D 6.4 infrastructure rates, provisional under DR-08). 3. The generic 7.4 size class when no authoritative mapping exists. A generic value remains appropriate for structures such as the cabin and shed that have no F22D row. **The shed is therefore mapped (RF-46):** generic Small class, 40 base hours, crew 2, with era hours and the ladder scale read from the 6.5b table (Small row) exactly as for any unmapped structure; no F22D row or new value is needed. F22D rows carry no separate identifier, so the row name is used below.
~~~~

---

## Line 388 · SHA-256 `31bc171776de003e57e7619e5af40db3a9af0f60a57c536c3d4bca19f9662e42`

~~~~
| Structure | F22D row | Generic class | Generic hours | F22D hours (Dead Zone base) | Difference | Percent of generic | Crew generic / F22D | Authority |
~~~~

---

## Line 406 · SHA-256 `79cda1794e24cfd53c54e262037c1db3bb6a13b7e4d74d60675268e5625547b0`

~~~~
**Era factors.** The generic classes state no era or mechanization level. F22D 6.3 says its hours are the low-mechanization (Dead Zone) base and multiplies them by the era factors (Core 0.41, Signal Lost 0.70, Dead Zone 1.00); F22G uses the era-adjusted F22D hours. No source says whether the generic class hours are era-neutral, a Dead Zone base or something else, and no factor is applied to them here. Applying the F22D factors does not reproduce the generic values in any single era:
~~~~

---

## Line 415 · SHA-256 `4c2078d8742ecbf207c80f4516d2bf280eb7377541eaa8d51463377906e0eba7`

~~~~
**Findings (all unresolved for final publication review; not downgraded because the calculations pass):** RF-44 the generic classes and the approved F22D values disagree for the named facilities above; RF-45 the application of era factors to the generic classes is undefined; RF-46 no F22D mapping for the shed; RF-47 no F22D mapping for the defensive wall, whose generic class is open-ended (8,000+ hours) with a crew of 30 against a ladder maximum of 20; RF-48 F21 and F22 do not point to F22D and a duplicate of the generic bullet in the gap register carries no pointer.
~~~~

---

## Line 418 · SHA-256 `018d25e76b98b3be311c2611cd15d1cf0d9490e01e48e4e8026a6138b7fb0efe`

~~~~
**Decision (D2, approved with consistency verification).** The generic hours in DESIGN-NOTES 7.4 (Small 40, Medium 400, Large 2,000, Major 8,000+) are the **Dead Zone low-mechanization base**, the same base as every F22D named-facility value. For an unmapped structure the era hours are the base hours times the approved era factor (Core 0.41, Signal Lost 0.70, Dead Zone 1.00; site factors as in 6.3a), rounded to a whole hour. The ladder scale and its crew maximum are then read from the era hours (6.3b). A named facility still follows precedence 1 in 6.5a (its F22D row), so the disagreement in 6.5a between a generic value and a named-facility value is settled by that precedence, not by averaging. No factor, hour or crew value is added.
~~~~

---

## Line 427 · SHA-256 `4d7f8ffab61c29370bcee3b641a4bc28726632c7e4cdf863c42ea64a6f3e0702`

~~~~
**Defensive wall and other open-ended Major projects.** The wall has no F22D row and no per-length rate. Its Dead Zone base hours are **declared once**, before work begins, in the project record (at least 8,000), with the stage plan required at scale 8 and above (section 1). This declaration is the only definition of the hours; every later procedure (era hours, scale, crew, elapsed days, cost in 6.2) refers to the declared figure and does not restate or re-derive it. The era hours then follow the rule above. The crew maximum is the ladder maximum of the scale read, which reaches 20 only at scale 10 (era hours above 8,000 up to 20,000); no crew above 20 exists.
~~~~

---

## Line 432 · SHA-256 `8c88299aac59e5eb8599e42ca95fa87a7effedabd00e0d1a9780b124972fa6e8`

~~~~
3. The ladder has no scale above 10. A wall whose era hours exceed 20,000 is outside the ladder, and no source says how it is staged or timed. Reported to the author; no rule is added.
~~~~

---

## Line 439 · SHA-256 `1519aa872c2197bf618041be1c79536dec58ff7abc81c00f11508e0ebbcf20d2`

~~~~
**Projects above scale 10.** A project whose era hours exceed 20,000 is **divided into independently executable subprojects**, each at most 20,000 era hours, each with its own declared hours (declared once, 6.5b), its own stage plan, its own crew of at most 20 and its own checks, using the existing procedure of section 7 unchanged. The whole is finished when every subproject is finished; subprojects may run one after another or at the same time with separate crews. No scale above 10, no crew above 20 and no productivity formula is added. Example: a defensive wall of 30,000 Dead Zone base hours is two subprojects of 15,000 hours (scale 10, crew 20, 93.8 days each at full crew).
~~~~

---

## Line 449 · SHA-256 `13db74369bc4f0a19c8dd27d3bb60e070ad866786f4a6b8f006bb3faecc2ecc2`

~~~~
4. **Time.** Use the era hours and crew ceiling in 6.3–6.3b, applying any site adjustment to baseline hours under DR-07. Record the final labor hours. Day estimates throughout these tables are for planning. Divide hours by eight times the actual crew within the ceiling. Halving the crew doubles only this work time. Add waiting and curing once (timber 0, masonry 7, earthen 14, concrete 28 days). At ordinary Dead Zone rates the hut needs 225 ÷ 32 = 7.03125 workdays. The house and workshop each need 2,000 ÷ 64 = 31.25 workdays. With seven days of curing the masonry workshop takes 38.25 days.
~~~~

---

## Line 567 · SHA-256 `495c215e8f8dfb795bdbc53ca4e1ac65e105f1c34b98bbb2305c69f05705a24b`

~~~~
| Id | Material | Trade unit | Net oz per unit | DZ VU per unit | Packages |
~~~~

---

## Line 580 · SHA-256 `a1c77d60d83ab109a84211d4d720f97df6e7cbeddfa15c65a4843b2ebb2d6f57`

~~~~
| Id | Item | Description | Weight oz | Lead competency | DZ VU | Availability | Note |
~~~~

---

## Line 643 · SHA-256 `686d47461401a484c872d23a0b89a6be4af21a24d07b6b3752b46d8dd2a63445`

~~~~
| ID | Mass Basis | Shipping Factor | Bulk Net Oz | Availability Category | Availability Basis | Note | DZ VUMethod | Material ID |
~~~~

---

## Line 645 · SHA-256 `a95ea1174290d7b03cdc3f23b9bd09d842def035c406ab9be8eef6188fcd521f`

~~~~
| MAT-086 | ASSUMPTION typical bundle mass | 1.05 | 41600 | durable_general | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | bulk = one pallet of 40 bundles | labor content: 6 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
~~~~

---

## Line 646 · SHA-256 `cd13035bb3ca0db4bf8b7ab9e4164cf467a2f971a88e2bd0f2a45ff822110b79`

~~~~
| MAT-087 | ASSUMPTION fired clay tile | — | 16000 | durable_general | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | fragile; shipping includes crating | labor content: 1.2 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

---

## Line 647 · SHA-256 `e0ecb1cb9f7ff14beea9eb8617686a37cbbc0d5220994b1c539b35df70999966`

~~~~
| MAT-088 | — | 1.05 | — | durable_general | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | compressed for shipping | labor content: 5 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
~~~~

---

## Line 648 · SHA-256 `39a20971bf4f84f1faf03f95f729ad830349b985dbcd451f41ccdb4b376934e5`

~~~~
| MAT-089 | ASSUMPTION typical bag | — | — | durable_general | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | natural fills (straw, DZ-LOCAL-149) use the straw record | labor content: 4 hours of production or recovery at level 1 (2 VU per 8-hour day) | — |
~~~~

---

## Line 649 · SHA-256 `f2e830d06d7bcdc9941fd71a09f9cb57b74642225c706e6aa76d16bfba22e86c`

~~~~
| MAT-090 | — | 1.05 | 768 | durable_general | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | in Dead Zone a tarpaulin (DZ-LOCAL-151) is the local analogue | labor content: 6 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
~~~~

---

## Line 650 · SHA-256 `29c123b370103ef62f78b6779ea535638dc16d1f39a40228652052d2e671ad4f`

~~~~
| MAT-091 | — | 1.10 | 173 | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | shelf life limited | labor content: 2 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
~~~~

---

## Line 651 · SHA-256 `d276b3dd379c46b8d3c2fbf6d9cd623b4028a1a42a36a23d4ff039f8af4e87c2`

~~~~
| MAT-092 | SOURCE computed: glass density about 2.5 g/cm3 x 3.2 mm | 1.30 | 2672 | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | approved 6 sq ft pane; bulk 17 panes, small 1 pane | existing catalogue valuation DZ-LOCAL-064 (15 points per pane); approved 6 sq ft per pane | — |
~~~~

---

## Line 652 · SHA-256 `5d1aff94f35eeb9263ace818671b36773c35cfd670eda0ef725d20b2700b575b`

~~~~
| MAT-093 | ASSUMPTION typical type L wall | 1.10 | 460 | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | salvage normal in Dead Zone; DZ-LOCAL-106 fittings are a separate lot | labor content: 0.4 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

---

## Line 653 · SHA-256 `b20bc1cf72db60a176e44c117de20e9b86584dc5af9f4cc7572812a40b06758a`

~~~~
| MAT-094 | — | 1.10 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | not produced locally in Dead Zone; salvage only | labor content: 0.3 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

---

## Line 654 · SHA-256 `c948e5444942665f8544fb1d401bc7041fc92e309035394b263f66baf6aa06d1`

~~~~
| MAT-095 | — | 1.05 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | DZ catalogue values copper wire per foot with no stated gauge: gauge and insulation must be declared | existing catalogue valuation DZ-LOCAL-031 (4 points per ft); trade unit mapping needs a declared size | — |
~~~~

---

## Line 655 · SHA-256 `7b757ea55ccc381333a297b94461a983c35ff8c2302f53788e9b9c9506b176bc`

~~~~
| MAT-096 | — | 1.15 | 4480 | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | needs pipe; counts as one fitting | labor content: 12 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

---

## Line 656 · SHA-256 `6656ff4dc1348ac897ec37f70ef65f575d4e6bf521ffd74148e2a62ca85bd318`

~~~~
| MAT-097 | — | 1.15 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | needs pipe | labor content: 8 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

---

## Line 657 · SHA-256 `ebefbdac88adbfadff50875ab08b2b1e186ed303dd22e3e16d8354ea8f5fdab4`

~~~~
| MAT-098 | — | 1.10 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | made from steel sheet MAT-007 | labor content: 3 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

---

## Line 658 · SHA-256 `026586e0d8f9fd26d77870b1be9effa29848d428473efd647fb6170426403698`

~~~~
| MAT-099 | — | 1.10 | — | durable_general | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | — | labor content: 2 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
~~~~

---

## Line 659 · SHA-256 `453749f2b9ade02bb5338c3229d5f1494475a62f1c2cf2b775b53350f235dc7f`

~~~~
| MAT-100 | SOURCE standard US bag | 1.03 | 60160 | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | kiln product; in Dead Zone only from salvage or a working kiln | labor content: 16 hours of production or recovery at level 4 (8 VU per 8-hour day) | — |
~~~~

---

## Line 660 · SHA-256 `fc2f6cf637acf586aec090e61247c7af9dd2dd5386d9de507423545b458deeb2`

~~~~
| MAT-101 | SOURCE standard US bag | 1.03 | 32000 | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | usable as mortar or render binder | labor content: 10 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

---

## Line 661 · SHA-256 `d1fb341588d2262a4726706e67e1f46a09aeee34fa0cf275a40abfa61cd2d4e5`

~~~~
| MAT-102 | SOURCE AISC shape table | — | 5100 | specialist_power | R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B | value follows scrap steel per lb (DZ-LOCAL-134) times 3.19 lb per foot | existing catalogue valuation DZ-LOCAL-134 (5 points per lb, 4 points = 1 VU) x 3.19 lb | — |
~~~~

---

## Line 26 · SHA-256 `8303374e394fe987a162fc6f864c6e8a10c717098fb26f36abf9b72255a04692`

~~~~
A worker one competency level below the requirement may perform qualified work only under appropriate qualified supervision with a −10 check modifier, subject to the established resolution and stacking rules. At scales 9–10 the supervising lead is mandatory and holds level V in the lead discipline; the source-specific DZ-P-001 alternative remains Proposed. General laborers do not need the same competency as qualified tradespeople; ownership of tools or payment of wages does not confer eligibility. Projects requiring supervision cannot begin without it. If supervision lapses, pause affected work, retain completed progress, and resume when valid supervision is restored. Independent work still needs its own prerequisites.
~~~~

---

## Line 53 · SHA-256 `9d4fa71bef06aa73dbba1bca0c8cb09103bb999d2e1af1bf2af4ab2f43eef68c`

~~~~
Replace mandatory Blackbox-era associations with configurable construction method profiles based on actual methods and resources. The original Core/Signal Lost/Dead Zone profiles remain available as setting-specific examples, not universal defaults.
~~~~

---

## Line 188 · SHA-256 `fd400566750d8192559a6edb4b1773d62bd72d78585152fac73ec33647f0bfc4`

~~~~
Scales 8 to 10 follow the existing rules unchanged: elapsed minimum = hours / crew (up to the maximum) plus curing; one D100 per declared stage; the competency gate and one level short under supervision at -10. A supervising lead (for scale 9 and above) holds competency V in the lead discipline or DZ-P-001 Reconstruction engineering practice (P). Stages are required at scale 8 and above (F21 already allows them from scale 5): site and foundation, structure, enclosure, services, finish. No percentages are fixed.
~~~~

---

## Line 192 · SHA-256 `e99d56a83db82172b089beac03359fbdef97fc7846cf05b24fba39479376c654`

~~~~
- Hours per square foot: **2.0 for low-mechanization hand building (ASSUMPTION within the 2 to 2.5 range reported for hand-built houses; Open Source Ecology, a secondary source)**. The mechanized figure is **0.82** (SOURCE: US Bureau of Labor Statistics 1969, 1,337 on-site man-hours for a 1,622 sq ft new house). The mechanized figure is shown for comparison only, because Dead Zone is low-mechanization.
~~~~

---

## Line 215 · SHA-256 `2ce7025fe5fd008ab01cf91236a2839e9881c6bfb40af8a6a99623760c839d8b`

~~~~
- **Competencies:** Carpentry G-041, Masonry G-042, Plumbing fundamentals G-043, Roofing G-044, Insulation and weatherproofing G-046, Building maintenance G-047 (the natural lead for F22C routine maintenance), Site measurement G-050, Earthen construction DZ-G-050, Dry stone construction DZ-G-051, Reconstruction engineering practice DZ-P-001. The governing skill is Construction (INT). Ownership of tools confers no competency.
~~~~

---

## Line 221 · SHA-256 `7a4ff1298bb012d246ef7411c80b9dcd46ca209460a494e2ad1f884e20d340f0`

~~~~
1. In Dead Zone the labor-only cost of a family house at the required level wage is up to 3,000 VU (2,000 hours at the competency V wage of 12 VU per 8-hour day; an upper bound because crews can be mixed), against starting funds of 100 VU. Ownership by purchase or building from funds is out of reach for starting characters; custody, shared construction and agreements are the realistic routes. This is a consequence, not a price anchor.
~~~~

---

## Line 244 · SHA-256 `88306fdae811b4e0efa5e16b216e5bd85821f1d0e0d5b0259abb11fd9d78f60b`

~~~~
Hours in section 2 are the low-mechanization base. Multiply by the profile factor: **Core 0.41** (powered tools, delivered materials, machine excavation (BLS 1969 mechanized house 0.82 h/sq ft)), **Signal Lost 0.70** (some powered tools and salvaged machinery, fuel and parts uncertain (ASSUMPTION)), **Dead Zone 1.00** (hand tools and draft animals; the 2.0 h/sq ft low-mechanization base). The ladder scale is read from the **profile-adjusted** hours. **The crew maximum is that scale's own** (N-1, author direction 2026-12-09): an profile factor that moves a project to a lower scale gives it that scale's smaller crew maximum, one that moves it to a higher scale the larger, and the same crew maximum is used for every scheduling and elapsed-time figure. Hours, the ladder and curing are unchanged. A Dead Zone community that regains machinery earns the Signal Lost factor for projects that use it, which is a campaign fact the table does not decide.
~~~~

---

## Line 244 · SHA-256 `ea02b598573700d0ec099ee38ad2223f62af4971d43b99179fac8d56058a4a9c`

~~~~
Hours in section 2 are the low-mechanization base. Multiply by the profile factor: the factor supplied by the campaign profile for its construction method (the Blackbox reference profiles supply **0.41** for powered tools, delivered materials and machine excavation (BLS 1969 mechanized house 0.82 h/sq ft), **0.70** for some powered tools and salvaged machinery with fuel and parts uncertain (ASSUMPTION), and **1.00** for hand tools and draft animals, the 2.0 h/sq ft low-mechanization base). The ladder scale is read from the **profile-adjusted** hours. **The crew maximum is that scale's own** (N-1, author direction 2026-12-09): an profile factor that moves a project to a lower scale gives it that scale's smaller crew maximum, one that moves it to a higher scale the larger, and the same crew maximum is used for every scheduling and elapsed-time figure. Hours, the ladder and curing are unchanged. A Dead Zone community that regains machinery earns the Signal Lost factor for projects that use it, which is a campaign fact the table does not decide.
~~~~

---

## Line 244 · SHA-256 `2d9d8fdf2eba3d43737e651fff50a9578bb4bb8d37f04694923bc068bc16e876`

~~~~
Hours in section 2 are the low-mechanization base. Multiply by the profile factor: the factor supplied by the campaign profile for its construction method (the Blackbox reference profiles supply **0.41** for powered tools, delivered materials and machine excavation (BLS 1969 mechanized house 0.82 h/sq ft), **0.70** for some powered tools and salvaged machinery with fuel and parts uncertain (ASSUMPTION), and **1.00** for hand tools and draft animals, the 2.0 h/sq ft low-mechanization base). The ladder scale is read from the **profile-adjusted** hours. **The crew maximum is that scale's own** (N-1, author direction 2026-12-09): a profile factor that moves a project to a lower scale gives it that scale's smaller crew maximum, one that moves it to a higher scale the larger, and the same crew maximum is used for every scheduling and elapsed-time figure. Hours, the ladder and curing are unchanged. A Dead Zone community that regains machinery earns the Signal Lost factor for projects that use it, which is a campaign fact the table does not decide.
~~~~

---

## Line 264 · SHA-256 `230b7b47366f8b8928454e7f8bae2d85124988ca3d9de3672db00464b8fe4a21`

~~~~
**Decision (DR-07, 2026-12-08, Option B).** The profile multipliers (the Blackbox reference profiles supply 0.41, 0.70 and 1.00), the site factors (easy 0.90, ordinary 1.00, difficult 1.25, severe 1.50), the curing durations (0, 7, 14, 28 days) and the stacking calculation (facility complexity already in the base hours, then era, then site, each multiplying, no cap) are **adjustable defaults**. They are not universally validated construction productivity rates. Approved with five unresolved findings (RF-33 to RF-37); not fully validated or publication-ready. No cap, revised multiplier or new mechanic is added.
~~~~

---

## Line 274 · SHA-256 `bbac160c2b3f63b5e997638ceaacae411c6d1908e8e702aa3a1d7d91fd409c45`

~~~~
Stacking is shown without any cap: on a 1,000-hour baseline the lowest combination (Core, easy) gives 369 hours and the highest (Dead Zone, severe) gives 1,500, a spread of about 4.07 times. The difficult factor 1.25 is applied the same way. Elapsed-time figures for the Dead Zone ordinary rows equal the section 6.3 table (31.2 and 38.2 days).
~~~~

---

## Line 274 · SHA-256 `6be2dcde15b0d290e8ded8d2284a1e0a55fb9f2571fe9c73c1908538d313d58c`

~~~~
Stacking is shown without any cap: on a 1,000-hour baseline the lowest combination (the lowest profile factor, easy) gives 369 hours and the highest (Dead Zone, severe) gives 1,500, a spread of about 4.07 times. The difficult factor 1.25 is applied the same way. Elapsed-time figures for the Dead Zone ordinary rows equal the section 6.3 table (31.2 and 38.2 days).
~~~~

---

## Line 274 · SHA-256 `f0c3765eacbf1065adcaef6ac867c72bdba5a7ea2aa19c3be8d94e5f536f6fce`

~~~~
Stacking is shown without any cap: on a 1,000-hour baseline the lowest combination (the lowest profile factor, easy) gives 369 hours and the highest (the highest profile factor, severe) gives 1,500, a spread of about 4.07 times. The difficult factor 1.25 is applied the same way. Elapsed-time figures for the Dead Zone ordinary rows equal the section 6.3 table (31.2 and 38.2 days).
~~~~

---

## Line 276 · SHA-256 `13cbf57cd8b59edd85bf5ddafab9ce027fc750ccc80492d1eecc88b48e4982cf`

~~~~
**Findings (all unresolved for final publication review; no evidence, explanation or justification is invented):** RF-33 limited evidentiary basis for Core 0.41 (one 1969 house figure, 0.82 h per sq ft against 2.0, not validated against broader data); RF-34 no source for Signal Lost 0.70; RF-35 no source for the site factors; RF-36 no source for the curing durations; RF-37 uncapped stacking of modifiers. The final comprehensive audit must evaluate the evidentiary basis, cross-era consistency, stacking behavior and practical gameplay consequences.
~~~~

---

## Line 276 · SHA-256 `0e449f2bf7bc5c1f240deefe9f4cfbf54652e8fa4d9f5662baae3e7d019c5ac7`

~~~~
**Findings (all unresolved for final publication review; no evidence, explanation or justification is invented):** RF-33 limited evidentiary basis for the 0.41 factor (one 1969 house figure, 0.82 h per sq ft against 2.0, not validated against broader data); RF-34 no source for Signal Lost 0.70; RF-35 no source for the site factors; RF-36 no source for the curing durations; RF-37 uncapped stacking of modifiers. The final comprehensive audit must evaluate the evidentiary basis, cross-era consistency, stacking behavior and practical gameplay consequences.
~~~~

---

## Line 276 · SHA-256 `7fd72df8ea30a06e35b88f9a254c89377d5c67ee312a7964b61da9e9b545de71`

~~~~
**Findings (all unresolved for final publication review; no evidence, explanation or justification is invented):** RF-33 limited evidentiary basis for the 0.41 factor (one 1969 house figure, 0.82 h per sq ft against 2.0, not validated against broader data); RF-34 no source for the 0.70 factor; RF-35 no source for the site factors; RF-36 no source for the curing durations; RF-37 uncapped stacking of modifiers. The final comprehensive audit must evaluate the evidentiary basis, cross-era consistency, stacking behavior and practical gameplay consequences.
~~~~

---

## Line 279 · SHA-256 `6d938dfba772362a1e2c98aee6674830ccebcc0703eef00313b6df889f126984`

~~~~
**Direction.** F22D 6.3 reads the ladder scale from the profile-adjusted hours; the elapsed-time tables had used the crew maximum of the base (Dead Zone) scale instead. They now use the crew maximum of the scale actually read. Hours, the ladder (scales 1 to 10), the worker-day rule (labor hours / (crew x 8)), curing and the era and site factors are unchanged; no crew size or multiplier is added.
~~~~

---

## Line 279 · SHA-256 `aacb69d20c5f819706f01b95702577919bec01a939c3f7ee62649b86e0cdc0b4`

~~~~
**Direction.** F22D 6.3 reads the ladder scale from the profile-adjusted hours; the elapsed-time tables had used the crew maximum of the base scale instead. They now use the crew maximum of the scale actually read. Hours, the ladder (scales 1 to 10), the worker-day rule (labor hours / (crew x 8)), curing and the era and site factors are unchanged; no crew size or multiplier is added.
~~~~

---

## Line 281 · SHA-256 `f0d0c153445d63396dc2bfb7ade4f044e26ce7102cb8255e86c718f1d75e1eb3`

~~~~
**Core family house.** 2,000 x 0.41 = 820 hours is scale 7 (1,200 hours, 6 workers): 820 / (6 x 8) = **17.1 days**, curing 0. The earlier 12.8 days was 820 / (8 x 8), the crew of scale 8. Signal Lost (1,400 hours, scale 8) and Dead Zone (2,000 hours, scale 8) are unchanged, 21.9 and 31.2 days. All 14 Dead Zone figures are unchanged (the profile-read scale is the base scale); 17 of the 28 Core and Signal Lost figures change, listed here (only these):
~~~~

---

## Line 281 · SHA-256 `b47bae46743a1ea36d838f137c772f4ed25209bb669a0b62a986210a71c6873b`

~~~~
**Family house at factor 0.41.** 2,000 x 0.41 = 820 hours is scale 7 (1,200 hours, 6 workers): 820 / (6 x 8) = **17.1 days**, curing 0. The earlier 12.8 days was 820 / (8 x 8), the crew of scale 8. Signal Lost (1,400 hours, scale 8) and Dead Zone (2,000 hours, scale 8) are unchanged, 21.9 and 31.2 days. All 14 Dead Zone figures are unchanged (the profile-read scale is the base scale); 17 of the 28 Core and Signal Lost figures change, listed here (only these):
~~~~

---

## Line 281 · SHA-256 `98ab169bd3c8d30c6497d176ce739b096b1742cf1a22013b0b0a674ab91dcee5`

~~~~
**Family house at factor 0.41.** 2,000 x 0.41 = 820 hours is scale 7 (1,200 hours, 6 workers): 820 / (6 x 8) = **17.1 days**, curing 0. The earlier 12.8 days was 820 / (8 x 8), the crew of scale 8. The 0.70 factor (1,400 hours, scale 8) and the 1.00 factor (2,000 hours, scale 8) are unchanged, 21.9 and 31.2 days. All 14 Dead Zone figures are unchanged (the profile-read scale is the base scale); 17 of the 28 Core and Signal Lost figures change, listed here (only these):
~~~~

---

## Line 281 · SHA-256 `117a818e5d35fe4b803fa13cd25b1e1dca3d7b2662b772d2824c67177debc02d`

~~~~
**Family house at factor 0.41.** 2,000 x 0.41 = 820 hours is scale 7 (1,200 hours, 6 workers): 820 / (6 x 8) = **17.1 days**, curing 0. The earlier 12.8 days was 820 / (8 x 8), the crew of scale 8. The 0.70 factor (1,400 hours, scale 8) and the 1.00 factor (2,000 hours, scale 8) are unchanged, 21.9 and 31.2 days. All 14 figures at factor 1.00 are unchanged (the profile-read scale is the base scale); 17 of the 28 Core and Signal Lost figures change, listed here (only these):
~~~~

---

## Line 303 · SHA-256 `f851da45faf36812b2bb22db90309960c14cda61f7af919a94b70c91788db7b0`

~~~~
The required competency level of a scale that changes with the era (for example the hut, scale 5 level III in Core and scale 6 level IV in Dead Zone) is not addressed here and is not changed.
~~~~

---

## Line 324 · SHA-256 `5b00cc553f4da54c4fc0ac9239ef0ed24187284b19260c883f71eb9d3ad17e7b`

~~~~
**Worked examples.** Each uses the existing formula: baseline hours = rate × quantity; profile hours = baseline × profile factor (the Blackbox reference profiles supply 0.41, 0.70 and 1.00), rounded to a whole hour; site factor ordinary 1.00 except the last column, which applies the severe site factor 1.50 to the Dead Zone figure. **The quantities are example inputs only, not canonical requirements.**
~~~~

---

## Line 370 · SHA-256 `da39ecd3d23b48e986a237fd8bd53ef9a919d7ed1b9dc90c4d5aa5d097690d38`

~~~~
**Decision (D1, approved).** Electrical work (small power installation, power wiring run) is led by an existing electrical competency by era: G-071 Electrical fundamentals (any era, the Core and Signal Lost default), SL-G-011 Temporary power distribution (Signal Lost temporary installations) and DZ-G-047 Low-power electrical distribution (Dead Zone). No competency is created. Required levels, hours, rates and mixed-crew values are unchanged.
~~~~

---

## Line 374 · SHA-256 `ab9bda5c67a8e1e3ba45c478ae3ce87c76fe43947806db1e780bc18525a56924`

~~~~
**Dead Zone maintenance note.** Once built, a Dead Zone well, latrine and track are kept up by the existing maintenance competencies: DZ-G-019 Manual well maintenance (well), DZ-G-022 Composting sanitation (latrine pit) and DZ-G-053 Community road maintenance (gravel track). They are maintenance competencies and do not lead construction.
~~~~

---

## Line 314 · SHA-256 `d302753a740bf37a6cbb45809e581751448dff80d6f9f00a6bed9e578a9eaa01`

~~~~
| small power installation | kW installed | 40 | 3 | PS-103 | G-071 or DZ-G-047 (Dead Zone) or SL-G-011 (Signal Lost, temporary power) | 4 |
~~~~

---

## Line 315 · SHA-256 `a4916d93d29c493b5605d9c39fccae15918b3491227d73c880b9fa1f44743aad`

~~~~
| power wiring run | foot of run | 0.10 | 300 | PS-104 | G-071 or DZ-G-047 (Dead Zone) or SL-G-011 (Signal Lost, temporary power) | 3 |
~~~~

---

## Line 347 · SHA-256 `1067b4c76bcb61e4fff828bffa7bd71019f8504366fe7f43a394fdf5131a8074`

~~~~
| small power installation | G-071 or DZ-G-047 (Dead Zone) or SL-G-011 (Signal Lost, temporary power) | remapped (D1) | D1 (2026-12-09) maps electrical work to G-071 Electrical fundamentals, DZ-G-047 Low-power electrical distribution (Dead Zone) and SL-G-011 Temporary power distribution (Signal Lost); G-043 no longer applies | G-071, DZ-G-047, SL-G-011, G-073, G-074 |
~~~~

---

## Line 348 · SHA-256 `6271dd90062930be6981c32882b163419ce999e5f209759d48a057958cbc8c3f`

~~~~
| power wiring run | G-071 or DZ-G-047 (Dead Zone) or SL-G-011 (Signal Lost, temporary power) | remapped (D1) | D1 (2026-12-09) maps electrical work to G-071 Electrical fundamentals, DZ-G-047 Low-power electrical distribution (Dead Zone) and SL-G-011 Temporary power distribution (Signal Lost); G-043 no longer applies | G-071, DZ-G-047, SL-G-011 |
~~~~

---

## Line 406 · SHA-256 `a3434138f10ccd626a9343a99b634de9d634ecc647450b09fa805e86c40b8567`

~~~~
**Profile factors.** The generic classes state no era or mechanization level. F22D 6.3 says its hours are the low-mechanization base and multiplies them by the profile factors (the Blackbox reference profiles supply 0.41, 0.70 and 1.00); F22G uses the profile-adjusted F22D hours. No source says whether the generic class hours are era-neutral, a Dead Zone base or something else, and no factor is applied to them here. Applying the F22D factors does not reproduce the generic values in any single era:
~~~~

---

## Line 418 · SHA-256 `a78cfc5c81ec1d4f66f3eb06a7ebafddbdd21839a778f8c9c29bec1bcb948960`

~~~~
**Decision (D2, approved with consistency verification).** The generic hours in DESIGN-NOTES 7.4 (Small 40, Medium 400, Large 2,000, Major 8,000+) are the **Dead Zone low-mechanization base**, the same base as every F22D named-facility value. For an unmapped structure the profile hours are the base hours times the approved profile factor (Core 0.41, Signal Lost 0.70, Dead Zone 1.00; site factors as in 6.3a), rounded to a whole hour. The ladder scale and its crew maximum are then read from the profile hours (6.3b). A named facility still follows precedence 1 in 6.5a (its F22D row), so the disagreement in 6.5a between a generic value and a named-facility value is settled by that precedence, not by averaging. No factor, hour or crew value is added.
~~~~

---

## Line 431 · SHA-256 `706343da6ff6301b6ccc20533db560fbff48e49a892c35f36e982ef2a196541a`

~~~~
2. DESIGN-NOTES 7.4 prints crew 6, 12 and 30 for Medium, Large and Major. Against the ladder at the Dead Zone base the crew maxima are 4, 8 and 12. The approved 7.4 text is not edited and this procedure does not use its printed crews; elapsed time follows 6.3b. Which crew governs is reported to the author for decision.
~~~~

---

## Line 449 · SHA-256 `d859ea48de680187539ce3251afa28bd4d48a574ad8737ef2ba10dfeb81eacba`

~~~~
4. **Time.** Use the profile hours and crew ceiling in 6.3–6.3b, applying any site adjustment to baseline hours under DR-07. Record the final labor hours. Day estimates throughout these tables are for planning. Divide hours by eight times the actual crew within the ceiling. Halving the crew doubles only this work time. Add waiting and curing once (timber 0, masonry 7, earthen 14, concrete 28 days). At ordinary Dead Zone rates the hut needs 225 ÷ 32 = 7.03125 workdays. The house and workshop each need 2,000 ÷ 64 = 31.25 workdays. With seven days of curing the masonry workshop takes 38.25 days.
~~~~

---

## Line 540 · SHA-256 `fe47e093db3d9366a7eff8a498410ad7ddc272c35b341463b16661bd716b827f`

~~~~
Existing records stay: softwood MAT-001, plywood MAT-003, sand MAT-047, gravel MAT-048, mild steel MAT-006, steel sheet MAT-007, nails MAT-016, mortar MAT-049, paint MAT-035. In Dead Zone the existing catalogue valuations are reused where an item exists: glass panes DZ-LOCAL-064, copper wire DZ-LOCAL-031, pipe fittings DZ-LOCAL-106, scrap steel DZ-LOCAL-134, tarpaulins DZ-LOCAL-151, planks and timber, straw, hand-forged and used nails, pulley wheels DZ-LOCAL-111. A crowbar already exists (SKU-EQ-034). Steel sections are a **form** of the steel family, not a new family. Seventeen forms are added (ids MAT-086 to MAT-102); no duplicate of an existing record is created.
~~~~

---

## Line 590 · SHA-256 `f7bc0676c72831bdc50c44dd53545360820660f6b81dd696bfd05a11c1417c06`

~~~~
Availability follows the approved R11 category defaults, applied as Proposed: durable general goods C/C (Signal Lost / Dead Zone), specialist and powered goods C/Ra. In Dead Zone the manufactured materials (cement, plastic pipe, fixtures, glass) are salvage or special-order; Dead Zone date eligibility for each remains with F17B. Core and Signal Lost actual transaction prices remain governed by F18 quotes; the approved derived reference valuations and explicit quote requirements are in section 9.
~~~~

---

## Line 593 · SHA-256 `d33b10439a4397f52e3c6d2f2ae97385e0a3b33d8f5980bb9fdb3c36319ba148`

~~~~
A one-thousand-square-foot Dead Zone house takes off at about 3050 VU of materials, or 1550 VU if the 1,500 feet of building wire (valued at the catalogue's 1 VU per foot) is left out, against 1525 VU of mixed-crew labor. Materials are therefore 1.02 times labor without wiring and 2.00 times with it. This is larger than the 50% sensitivity used in F22G, so F22G's labor-only rents are a floor and Dead Zone replacement values are materially higher; the wire valuation is the largest single line and is flagged for review.
~~~~

---

## Line 593 · SHA-256 `dbdbbe45dc46e346d90ca4d4e4520b953d14da9386dbf88f0bd2944384404ef0`

~~~~
In the source game's reference configuration a one-thousand-square-foot house takes off at about 3050 VU of materials, or 1550 VU if the 1,500 feet of building wire (valued at the catalogue's 1 VU per foot) is left out, against 1525 VU of mixed-crew labor. Materials are therefore 1.02 times labor without wiring and 2.00 times with it. This is larger than the 50% sensitivity used in F22G, so F22G's labor-only rents are a floor and Dead Zone replacement values are materially higher; the wire valuation is the largest single line and is flagged for review.
~~~~

---

## Line 599 · SHA-256 `6ed7c4e5c94e9c0e9a13f657d7736222f1447ffed1e228ed1a26e20705fdb561`

~~~~
The author approved the 17 material forms (MAT-086 to MAT-102), their trade-unit and measurement definitions, and their bulk and small-package definitions (section 2). **Held, not approved:** every price and valuation, including the Dead Zone VU per unit, the wire valuation and Core dollar package prices; net and shipping masses and labor hours remain ASSUMPTION; availability remains Proposed under the R11 defaults; the equipment records and Dead Zone date eligibility stay Proposed. The records stay in the separate proposed file (DR-22). No price was invented, and no existing material, price or construction cost changed. Verification: the 17 identifiers are contiguous and unused in the approved materials file; every form states a trade unit, a unit definition and both package sizes; no universal mass conversion is used.
~~~~

---

## Line 599 · SHA-256 `9f8be79ceb89f27669862f08fa00a23ba4f76bf6ed5b96e181ee0c1a605aee34`

~~~~
The author approved the 17 material forms (MAT-086 to MAT-102), their trade-unit and measurement definitions, and their bulk and small-package definitions (section 2). **Held, not approved:** every price and valuation, including the profile VU per unit, the wire valuation and the dollar package prices; net and shipping masses and labor hours remain ASSUMPTION; availability remains Proposed under the R11 defaults; the equipment records and Dead Zone date eligibility stay Proposed. The records stay in the separate proposed file (DR-22). No price was invented, and no existing material, price or construction cost changed. Verification: the 17 identifiers are contiguous and unused in the approved materials file; every form states a trade unit, a unit definition and both package sizes; no universal mass conversion is used.
~~~~

---

## Line 602 · SHA-256 `8ca816a2520e9ec92b068397c82d7a251329a082561afce2d8d6b2dead6a5a46`

~~~~
Construction materials are pricing class **materials** (RF-106): a Dead Zone purchase is the exact reference VU of the trade unit times the settlement's materials factor, applied once, rounded once to a quarter VU. Whole packages (bulk or small) are paid in full and the remainder is stock; a merchant- or GM-quoted item carries the quote with no factor. **Applied by existing authority:** building wire (MAT-095) is the catalogue copper wire, 4 base points a foot divided by K=4, 1 VU a foot, and structural steel angle (MAT-102) is scrap steel 5 points a pound divided by 4 times 3.19 lb a foot, 3.9875 VU a foot; RF-05 is closed because the wire value is that authority and its weight in the take-off comes from the assumed 1,500 ft quantity. **Applied by creator decision (RF-07 pricing slice):** the fourteen labor-content valuations use exact assumed hours divided by eight times the approved wage; these hours are economic assumptions, not crafting or installation durations. Displayed values in section 2 remain rounded reference displays. **Applied by creator decision (RF-07 second pricing slice):** glass has a six-square-foot reference pane, 3.75 VU per pane and 0.625 VU per square foot; whole-pane purchases round up before settlement adjustment. Small package: one pane (6 sq ft); bulk package: 17 panes (102 sq ft). These are purchase quantities, not changes to the proposed house's consumed area. Five Core/Signal Lost dollar references are approved derived material valuations, not retail prices; twelve remaining forms require explicit GM quotes. Missing quotes are not zero. The proposed family-house take-off is not approved by this pricing decision. Pricing details are in Rf05 Rf07 Construction Pricing 2026 12 10 (historical source file, not included in this edition) as one decision table, and the forms stay Proposed (RF-07 stays open).
~~~~

---

## Line 649 · SHA-256 `c59e10c816b9882b97c5993df8699a1554aa06fdc6781036df2ea9b34992ff3c`

~~~~
| MAT-090 | — | 1.05 | 768 | durable_general | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | in Dead Zone a tarpaulin (DZ-LOCAL-151) is the local analogue | labor content: 6 hours of production or recovery at level 2 (3 VU per 8-hour day) | — |
~~~~

---

## Line 652 · SHA-256 `0be997d52029d2a0bd6e777576268b3a73362ed6b73aba26911f1739622c2727`

~~~~
| MAT-093 | ASSUMPTION typical type L wall | 1.10 | 460 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | salvage normal in Dead Zone; DZ-LOCAL-106 fittings are a separate lot | labor content: 0.4 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

---

## Line 653 · SHA-256 `3b65e52927a5dd554b284ce8c0b8f7a5ed0bdd687b4ed501fd206976e87d01fa`

~~~~
| MAT-094 | — | 1.10 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | not produced locally in Dead Zone; salvage only | labor content: 0.3 hours of production or recovery at level 3 (5 VU per 8-hour day) | — |
~~~~

---

## Line 654 · SHA-256 `beede2bbe2f9e66c42b5f78d5a6804886e3bc4a2ab3c8d47ff33bb792ed45b78`

~~~~
| MAT-095 | — | 1.05 | — | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | DZ catalogue values copper wire per foot with no stated gauge: gauge and insulation must be declared | existing catalogue valuation DZ-LOCAL-031 (4 points per ft); trade unit mapping needs a declared size | — |
~~~~

---

## Line 659 · SHA-256 `0556c4d6dfa5f638090991d2123db726b64053b5617fedc239f0cf481a45d723`

~~~~
| MAT-100 | SOURCE standard US bag | 1.03 | 60160 | specialist_power | R11 category rule (approved defaults, applied as Proposed); campaign-date eligibility per F17B | kiln product; in Dead Zone only from salvage or a working kiln | labor content: 16 hours of production or recovery at level 4 (8 VU per 8-hour day) | — |
~~~~

---

## Line 283 · SHA-256 `0731ec13c58b49bab0b997ce0935aab1b469477c513ec4f76ebadc7b67a75184`

~~~~
| Facility | Era | Profile hours | Scale | Crew at scale | Previous elapsed days (base-scale crew) | Corrected elapsed days |
~~~~

---

## Line 560 · SHA-256 `1aa4748223bf097e08b47f9873de1a7d300481d4c468d4f8ecb834318db8c682`

~~~~
## 3. Dead Zone VU (approved framework only)
~~~~
