# Rules Reference B1 — Survival and Resources (U15, F20, GM-09 shared tables)

```
Aid: Rules Reference B1 — Survival and Resources | Kind: reference sheet
Audience: Shared (the GM ONLY block of the owning file — hazard and animal outline, horse travel, disease outline, Blocks 5–6 applications — is not reproduced; those passages are Proposed or GM-only, covered by RR-B3)
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-026 Survival (U15; F20) — #1-universal-resource-system through #12-survival-complexity-configurations, #resource-accounting, #production-and-losses, #current-deprivation-reference-2026-11-30-balance-revision, #block-5-survival-at-the-table-author-direction-2026-12-09, #daily-baseline-approved, #deprivation-quick-reference--approved-playtest-required, #b05, #environmental-hazard-quick-reference-f19c--owner-approved-2026-12-15-playtest-required, #equipment-and-load-desk-reference-f17
Modules required: survival and resources (Standard and above track supplies; Quick Start and Casual track essentials only); Advanced and Simulation methods flagged
Excluded when module disabled: yes
Status classes shown: Approved | Provisional (Proposed, Superseded and Unresolved excluded)
This aid is derived. It is not rules authority.
```

Owning file: [Survival](../../../Rules%20and%20Mechanics/Survival.md). All values are fictional gameplay units, not real-world physiological requirements. All numbers are playtest-required. Catalogue keys (DZ-, SL-, CO-BP) are keys into the campaign's catalogue, not Foundation values ([Catalogue Interfaces](../../../Rules%20and%20Mechanics/Catalogue%20Interfaces.md)). All exploration and environmental adjudication stays Theater of the Mind.

## 1. Resources and the one ledger
Source: [1. Universal resource system](../../../Rules%20and%20Mechanics/Survival.md#1-universal-resource-system); [Resource accounting](../../../Rules%20and%20Mechanics/Survival.md#resource-accounting).
- Classes: **finite** (minerals, fuel reserves), **renewable** (forests, freshwater), **recoverable** (salvaged materials, reusable equipment), **manufacturable** (medicine, tools, processed food), **environmental** (sunlight, wind, ambient energy). Supernatural resources need their own separately approved production and replenishment mechanics. Renewable is not unlimited; availability and replenishment follow world conditions; no infinite replenishment.
- **One ledger.** Physical stock is owned by the inventory record; survival records resource flows against the same ledger. Days of supply is a **derived view**, never a second inventory. A reservation lowers availability but not physical quantity; releasing it restores availability without creating stock. A transfer keeps quantity and needs matching units or an approved conversion. Check expiry and quality before consumption; the GM decides whether degraded goods are usable. Consume declared project inputs exactly once; failed or abandoned work releases only unused reservations.
- **Stock balance:** closing = opening + received + produced − consumed − lost − transferred out. Production needs declared inputs, labor, time, capacity, season and yield; no harvest before completion; record spoilage or contamination loss once. Example: opening 10 + production 4 − consumption 6 − loss 1 = 7.
- Utilities, shelter state and household shortage are not automatically a deprivation counter: apply these mechanics to actual character supply and time. Standard has no mandatory residential utility accounting. No automatic production or double stock debit ([U17 connection](../../../Rules%20and%20Mechanics/Survival.md#u17-connection--sustainable-production-property-and-utilities)).

## 2. Food and water
Source: [2. Food and water](../../../Rules%20and%20Mechanics/Survival.md#2-food-and-water); [Block 5](../../../Rules%20and%20Mechanics/Survival.md#block-5-survival-at-the-table-author-direction-2026-12-09); [Daily baseline](../../../Rules%20and%20Mechanics/Survival.md#daily-baseline-approved).
- Human reference: **1 food ration unit and 1 water ration unit per character per day.** The GM declares altered demand before the interval when conditions justify it (for example heat or exertion, cold or inadequate shelter). A ration unit is an abstract game ration; a retail package is not assumed to be one ration.
- Preserved conversion: **2,000 kcal per food ration.** Water planning convention (provisionally approved 2026-12-09) **[PROVISIONAL]**: one US quart of water = one water ration unit, used only to relate container capacity to ration units (a one-quart bottle holds 1, a 32 fl oz bottle 1, a 16 fl oz bottle one half, a five-gallon jug 20). In Advanced and Simulation carried load only, water counts a simplified **2.1 lb per US quart** plus the container's empty mass, once. Standard counts items, not pounds. Animals' daily water uses the same unit and the same stock, never a second ledger.
- **Packaged food:** a package is never assumed to be one ration unit. Ration units = the package's edible energy in kcal ÷ 2,000, using an approved conversion; keep fractions; a game's catalogue supplies the packages' energy values. A package with no approved conversion is added only by a conversion the owner has approved; the GM invents none. Add to stock once; a partly eaten package keeps its gross catalogue mass for load until empty. (Named product records are catalogue content: see the owning file and its reference-configuration records.)
- Species may need different food, water, respiration, temperature, rest, habitat or supernatural sustenance; they are declared in the species profile ([Species and Physiology 8](../../../Rules%20and%20Mechanics/Species%20and%20Physiology.md#8-physiological-needs-e01-d09-owner-clarification)). The Foundation sets no species bonus, immunity or requirement.

## 3. Days of supply and the daily step (Standard procedure)
Source: [Block 5](../../../Rules%20and%20Mechanics/Survival.md#block-5-survival-at-the-table-author-direction-2026-12-09); [3. Supply management](../../../Rules%20and%20Mechanics/Survival.md#3-supply-management).
1. **One number per resource:** the group's food and water as **days of supply** = stock ÷ people (limit = the first resource exhausted; example: 4 people, 28 food units = 7.0 days; 20 water units = 5.0 days; supply lasts 5.0 days). No meal or container record unless a shortage or decision depends on it.
2. **One daily step:** at each day boundary subtract one day of food and one of water. If both are covered, nothing else happens and nothing is rolled. If one falls short, run the deprivation lookup (section 4) once for that category and day.
3. **Hazards** act only when the fiction and declared conditions bring them in (shelter, sanitation or energy failure, weather, a contaminated source). Time passing alone causes no extra roll.
4. **Three kinds of action:** *Routine* (qualified, equipped, no meaningful uncertainty: no roll); *Consequential* (failure, time pressure, danger, scarcity or real uncertainty: one D100 procedure for that uncertainty); *Extended* (genuinely several stages or changing conditions: the existing staged procedure). Competency gates, difficulty and meaningful failure are unchanged.
5. **Tracking follows the campaign's supply conditions.** Where ordinary food, water, shelter and services are covered by lifestyle expenses and access is normal, no supply tracking is needed; track days of supply only when disruption, emergency, injury or an unusual trip makes access uncertain. Where access is disrupted or restricted, track wherever it is. Where supplies are scarce, track always and plan expeditions together with load and equipment condition. (The owning file states these triggers for three reference profiles; a campaign applies the same triggers to its own profiles.)
6. **Keeping the number:** days remaining derives from the authoritative stock; resupply and transfers change stock once, then re-read; a change in group size recalculates from the same stock; half a ration or more counts as supplied under Standard. Advanced and Simulation keep lots and fractional accounting; travel consumption stays a declared supply cost.
Other supply use (Standard): ammunition uses per encounter when fired; medical use per stabilization or daily care; repair use per project. Paper play needs only the days-of-supply line, the stamina and shortage fields, and dice.

## 4. Deprivation
Source: [4. Hunger, thirst and deprivation](../../../Rules%20and%20Mechanics/Survival.md#4-hunger-thirst-and-deprivation); [Current deprivation reference](../../../Rules%20and%20Mechanics/Survival.md#current-deprivation-reference-2026-11-30-balance-revision); [Deprivation quick reference](../../../Rules%20and%20Mechanics/Survival.md#deprivation-quick-reference--approved-playtest-required). Approved, playtest required.

| Resource | First threshold | Second | Third |
|---|---:|---:|---:|
| Water | 2 days | 3 days | 5 days |
| Food | 4 days | 7 days | 21 days |

| Condition | Water counter | Food counter | Effect |
|---|---:|---:|---|
| Deprived | 2+ | 4+ | −10 to physical tasks; no HP recovery |
| Severely deprived | 3+ | 7+ | −20 to physical and sustained-concentration tasks; no HP recovery or sleep-based stamina recovery; sleep does not qualify for stress recovery |
| Critical deprivation | 5+ | 21+ | −30 or infeasible; life-threatening only when the GM establishes and records the reason |

**Whole-day method** (Quick Start, Casual, Standard; Custom records which method it uses): count whole days a category went unsupplied; **half a ration or more counts as supplied**; **every four consecutive fully supplied days remove one counted day**; flat **5 stamina lost per unmet category per day**. Keep food and water separate; record each review once. Once both counters clear, ordinary recovery can restore protected shortage stamina loss; it is not automatically refunded.

**Fractional method** (Advanced, Simulation): each day add the missing fraction of declared demand to the counter; a fully met day subtracts **0.25** (minimum zero). A fully unmet category costs 5 stamina; a partial shortage costs ceil(5 × missing fraction). Shortage stamina stays unrecovered until both counters clear; no double charge for the same day.
- Penalties use the highest applicable injury-type penalty once; stress stays separate. The first severe deprivation event in an episode is a moderate pressure event (10 stress). No automatic HP loss, no mortality countdown, no independent dehydration death clock; actual injury and deterioration follow [Injuries and Recovery](B1-Injuries-Recovery-Disease.md). Ongoing shortage may block recovery where the fiction warrants. Shelter, sanitation or energy failures create declared contextual conditions or feasibility constraints, not universal daily damage; no duplicate penalty for the same effect. An approved fictional mechanic, not a physiology model.

**Changing method mid-campaign.**
- *Fractional to whole-day (B05):* at the agreed boundary check each character separately. If both shortage counters are zero, use Standard at once. Otherwise mark "fractional active, Standard pending": keep both counters exactly (never round), keep the next review, protected stamina loss and supply history; do not reassess a past day or charge for the switch. While either counter is above zero apply the fractional method to **both** categories including new shortages. When both reach zero, Standard activates; its first counted day is the next eligible review; earlier days do not count toward a Standard streak. Repeated switching changes nothing; returning to fractional cancels the pending switch.
- *Whole-day to fractional (U21-D12):* for each category separately, **B = max(0, D − 0.25 × R)** where D is the counted shortage days outstanding and R (0, 1, 2 or 3) is the fully supplied days in the current streak not yet used to remove a counted day (a day with at least half but less than a full ration is not fully supplied and resets R to 0). Keep B exactly. Finish the current day's review first; the first fractional review is the next daily review. Stamina lost, injuries and consequences stand; no charge, refund, recovery or new pressure check; write the converted streak as 0. Penalties are read from B from then on. Example: water D = 2, R = 3 gives B = 1.25; the whole-day count of 2 was Deprived; 1.25 is below 2, so that penalty ends. If the pending switch (above) is still pending, cancel it and keep the balances with no conversion. If the streak was never recorded, the GM establishes it with a note and assumes no number that favors either side.

## 5. Environmental hazards
Source: [5. Environmental hazards](../../../Rules%20and%20Mechanics/Survival.md#5-environmental-hazards); [6. Standardized hazard records](../../../Rules%20and%20Mechanics/Survival.md#6-standardized-hazard-records); [Environmental hazard quick reference (F19C)](../../../Rules%20and%20Mechanics/Survival.md#environmental-hazard-quick-reference-f19c--owner-approved-2026-12-15-playtest-required). Existing calibrated hazards keep their mechanics; additional categories need approved profiles.
- **Categories:** temperature (heat, cold, freezing); atmospheric (smoke, toxic air, insufficient oxygen); weather (storms, blizzards, severe winds); geological (earthquakes, unstable terrain, volcanic activity); aquatic (flooding, submersion, currents); biological (disease, parasites, contamination); chemical (toxic substances, corrosive environments); radiation (fictional); supernatural (cursed terrain, magical storms, spiritual contamination); extraterrestrial (vacuum, unusual gravity, alien environments).
- **Hazard record fields (where applicable):** hazard ID; classification; intensity; exposure trigger; susceptibility; exposure interval; resistance (attribute or skill); difficulty; consequences (harm, stress, fatigue, conditions); protection; mitigation; recovery; escalation.
- **Procedure (owner-approved 2026-12-15, playtest required):** declare the warning, the threatened character, feasible avoidance, the applicable harm profile and the next consequential exposure interval. Routine avoidance needs no roll. Use a relevant D100 check for uncertain avoidance, **or** the CON resistance procedure for ongoing internal exposure, not both for the same event. Area effects and Burning follow [B1-Combat](B1-Combat.md). Apply D20 environmental harm without degree bonuses, subtract genuinely applicable protection once, then classify injury ([B1-Injuries-Recovery-Disease](B1-Injuries-Recovery-Disease.md)). Stop the exposure when clear and record the next review on the campaign clock. Weather alone does not cause HP loss; exertion is owned by travel rules and ration demand by this sheet. Use stress only for a distinct pressure event.
- Hazard form: Hazard ID/profile ____ | Warning/avoidance ____ | Exposure interval ____ | Protection ____ | Harm/condition ____ | Next review ____.

## 6. Shelter, acquisition, sanitation and production
Source: [7](../../../Rules%20and%20Mechanics/Survival.md#7-shelter-and-protection), [8](../../../Rules%20and%20Mechanics/Survival.md#8-resource-acquisition), [9](../../../Rules%20and%20Mechanics/Survival.md#9-sanitation-and-contamination), [10](../../../Rules%20and%20Mechanics/Survival.md#10-sustainable-production).
- **Shelter** may protect against weather, temperature, contamination, hostile creatures and supernatural conditions; effectiveness depends on construction, condition, location, capacity and protective properties. It does **not** automatically restore health or remove every condition. (The cross-setting example list establishes no mechanics.)
- **Acquisition** by activity: hunting (Survival and applicable weapon skills); fishing (Survival and applicable competencies); foraging (Survival and botanical knowledge); scavenging (Search and Scavenging); water (Survival and environmental knowledge); agriculture ([Agriculture](B1-Agriculture-Husbandry.md)); animal production ([Animal Husbandry](B1-Agriculture-Husbandry.md)); extraction (relevant technical competencies); magical acquisition (supernatural modules only). **Resources must exist in the environment; success cannot create nonexistent resources.** Magical creation needs defined costs, limits and consequences.
- **Sanitation and contamination:** usable, degraded and contaminated resources are distinct. Sanitation failures and contamination may introduce disease exposure, environmental conditions or restrictions on usability. Treatment, purification and preservation need appropriate skills, equipment, time and resources. Magical or advanced technological treatment extends, not duplicates, the disease rules.
- **Sustainable production:** the stock balance of section 1; production depends on actual inputs, labor, time, facilities and conditions.

## 7. Complexity configurations
Source: [12. Survival complexity configurations](../../../Rules%20and%20Mechanics/Survival.md#12-survival-complexity-configurations).

| Configuration | Survival management |
|---|---|
| Quick Start | Essential hazards and supplies |
| Casual | Abstract supplies and significant shortages |
| Standard | Days of supply and deprivation |
| Advanced | Quantities, condition, expiry and exposure |
| Simulation | Detailed production, consumption and replenishment |
| Custom | Selected compatible procedures |

Ordinary food, water and shelter may be covered by lifestyle expenses when access is reliable. The campaign decides when detailed tracking becomes necessary.

## 8. Load (desk reference)
Source: [Equipment and load desk reference](../../../Rules%20and%20Mechanics/Survival.md#equipment-and-load-desk-reference-f17) (approved, playtest required; the GM-only lines of that section are not shown).
- Use the character's inventory or shared stores record; track one authoritative item or lot, owner or custodian, location, access, quantity, condition and relevant mass. Reserved stock reduces availability, not physical quantity; consumption or transfer changes stock once. Condition is usable, degraded or unusable; wear is recorded when established, not automatically each day.
- Travel load class by carried mass ÷ carrying reference: **Normal** up to 1; **Burdened** above 1 through 1.5; **Heavily burdened** above 1.5. Carrying reference uses effective capacity C′ (including its Athletics adjustment and ounce rounding); base capacity = effective STR × 1.10231 lb. Example: STR 50, no Athletics adjustment, gives 55 lb 1 oz; 60 lb carried is burdened. Include carried containers and contents once; exclude remote stock. The reference is not a hard maximum; adjudicate feasibility separately. Apply load consequences once, not as a second travel modifier. Encumbrance bands and movement restrictions are owned by the carrying-capacity rules in [Inventory Rules](../../../Rules%20and%20Mechanics/Inventory%20Rules.md).

## 9. Not shown (and why)
- **Proposed (excluded):** hazard and animal catalogue outline; Block 4 catalogue completion; F20C proposals B1 and B2 (B2 later approved as provisional household production in Agriculture; B1 deferred; neither's numbers authorized).
- **Reference configuration of a named setting (not universal; no derived game inherits it):** F20B subsistence economy analysis of a reference profile, affordability tables, findings RF-xx; named packaged-food records (EQ-077, EQ-078, variation candidates); food energy interpretations DZ-LOCAL-042, -083, -073, -140 and the records counts (CF-304 applicability note).
- **Superseded wording:** the earlier "abstract consumption" shortage shortcut is replaced by the current deprivation reference; where the owning file's two passages are worded differently on the flat 5-stamina figure, the Current deprivation reference governs (see Rules Reference Coverage B1, finding F-B1-01).
- **Not play rules:** decision lists U15-01 to U15-26, source-verification notes, GM daily ledger form (GM Tools and Tables).
- **GM-only, covered by RR-B3:** the GM ONLY block (hazard and animal outline; horse travel; disease outline; Blocks 5–6 applications).
