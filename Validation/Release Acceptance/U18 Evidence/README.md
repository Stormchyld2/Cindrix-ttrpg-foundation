# U18 Evidence: Settlements, Factions and Followers

Baseline reconciliation for U18 under the owner's authorization of 2026-12-24 (CF-055). All checking here is **desk verification by the implementing agent (self-verification)**. It is not independent verification, human playtesting or calibration. **This document is the baseline as it stood before the decisions.** The owner approved all eight decisions on 2026-12-24 and they are implemented (CF-056); see [Implementation and Verification](Implementation%20and%20Verification.md). The later owner approvals and corrections (CF-057), including approval of the F23 splits and mergers provision listed below as Proposed, are in [Closeout Corrections](Closeout%20Corrections.md). Atlas's targeted independent verification (PASS, CF-058) is in the [Atlas report](Atlas%20Independent%20Verification%20Report.md). The owner formally accepted U18 as mechanically complete within its approved scope on 2026-12-24 (CF-059).

## 1. Checkpoint

Main was `db279eed3d1689ef100ee8a838073c8e323eb060` (CF-054) when work began, matching the last reported checkpoint. Governance read: AGENTS.md section 5 (Anti-Hamster Protocol), the Roadmap (U18 is "Settlements, factions and followers"), the Development Register (W-U18 outstanding, no implementation) and the Phase 1 Owner Approval Register.

## 2. Existing U18 mechanics (what exists)

| Area | Owning text | Status |
|---|---|---|
| Settlement record, capacity, operations | [Construction](../../../Rules%20and%20Mechanics/Construction.md) "F22 Construction and Settlements" | Delegated working foundation. Record fields (identity, location, population, leadership, housing, water, sanitation, food, energy, healthcare, workshops, storage, education, trade, labor, morale, infrastructure); operational capacity = min(installed, staffing-supported, input-supported); shortfall = max(0, demand - delivered); no automatic demographic rates; "no prescribed political system" |
| Facilities, service units and ratings (0 to 6), morale 0 to 6, utilities, demand, maintenance | [Property and Facilities](../../../Rules%20and%20Mechanics/Property%20and%20Facilities.md) U17-19 to U17-30, F22A to F22G; [Optional Rules](../../../Rules%20and%20Mechanics/Optional%20Rules.md) | Owner-approved under U17 (subject to listed provisional values) |
| Construction, agriculture, property | [Construction](../../../Rules%20and%20Mechanics/Construction.md), [Agriculture](../../../Rules%20and%20Mechanics/Agriculture.md), Property | Owner-approved under U17; untouched |
| Faction record, standing, independent actions, progress clocks, succession/split/merger/dissolution | [Factions and Followers](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md) F23 | Delegated working foundation; clocks already 4/6/8/12 and the same standard sizes as Universal Progress Tracking (CF-051); splits and mergers Proposed 2026-12-13 (D-P2-07) |
| Helpers: four kinds, command limit, cost ratios, loyalty as standing, acquiring and leaving | Same file, F23A | Header: owner-approved working procedure (OD-29, 2026-12-18), playtest required; numerical items marked (P) |
| Standing and authority (F16), law and consequence | [Social Interaction](../../../Rules%20and%20Mechanics/Social%20Interaction.md) | Owner-approved; reused unchanged |
| Time, labor, cooperation | [Time and Actions](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md), [Universal Progress Tracking](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md) (assisted and parallel work), R02 assistance | Approved; reused |
| Availability, stock, depletion | [Resource Depletion and Availability](../../../Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md) | Approved (CF-048 to CF-050); reused |
| World events | [World Simulation](../../../Rules%20and%20Mechanics/World%20Simulation.md) (F24) | Existing; U19 not developed |

## 3. Baseline findings

1. **Wage references (resolved, authorized).** The F23A cost rules named the Blackbox reference profiles (Signal Lost and Dead Zone goods pay at GM-10 scarcity prices; Core and Signal Lost daily reference wage; Dead Zone VU wage scale). Replaced by wording that uses the configurable economic framework (profile-supplied daily wage slot PT-14; agreed and recorded quote or no hire where none exists). Ratios 0.5x, 1x, 2x, hazard +50%, tiers, provisions and standing values are untouched. Originals archived intact: [Hireling Wage References](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Superseded%20Material/Hireling%20Wage%20References.md).
2. **Status conflict (decision U18-01).** F23A's header calls the helper procedure an owner-approved working procedure (OD-29), while the Optional Rules complexity table lists every F23A row as "Proposed" and "explicit playtest only", and sections 2 to 4 still carry (P) markers. The Source Decision Index records OD-29 only as a located source record, not an approval verdict.
3. **No settlement scale, labor-pool or condition procedure.** The settlement record lists fields and capacity formulas but gives no way to read available labor from population and no summary of condition; decisions U18-02 to U18-04.
4. **Settlement review cadence names Blackbox profiles.** Optional Rules gives settlement reviews "weekly (reference Signal Lost) or monthly (reference Dead Zone)". Decision U18-04.
5. **Faction influence, territory and faction-to-faction standing are undefined.** F23 states there is no global influence score and that standing is per audience, but does not say how territory is recorded or whether factions hold standing toward each other; decisions U18-05 and U18-06.
6. **Faction project resolution.** Clocks advance only on evidenced milestones (existing); whether a faction project may use Universal Progress Tracking advancement (check, assured routine work) is not stated; decision U18-07.
7. **Helper versus labor crew boundary.** F23A helpers act as individual NPCs in scenes under a command limit; hired labor in F21, F22D and Agriculture is counted in labor-hours. The boundary and how hired people join progress trackers is not stated; decision U18-08.
8. **Dissolution, merger, split and succession** are covered by the existing one-step transfer and disputed-asset provisions (F23) and by U17-22 (abandonment and disputed ownership). No gap requiring a decision; documented here as a consolidation.
9. **No U18 provision requires mandatory accounting.** F22 and F23 already carry Guided/Compact modes; no change.

## 4. Five-question audit within U18 (desk)

| Question | Result |
|---|---|
| Does it exist? | Settlement record and capacity (yes); faction record, standing, actions, change (yes); helpers (yes). Settlement scale, labor pool and condition summary; faction influence and territory; helper-versus-crew boundary (no) |
| Is it complete? | Not yet: findings 3 to 7 |
| Is it consistent? | One conflict (finding 2); one Blackbox-profile reference remaining outside the helper rules (finding 4) |
| Is it executable? | Existing capacity, standing and cost procedures execute at the table; the new subjects cannot until decided |
| Is it integrated? | Clocks, standing, availability and U17 are linked by reference. Helper pay now integrates through the configurable economic framework; the remaining integrations await decisions |

## 5. Verification performed (self-verification)

- Diff of `Rules and Mechanics/Factions and Followers.md` limited to lines 79 and 81; every numeric figure in section 3 (0.5x, 1x, 2x, +50%, one food and one water ration unit) unchanged.
- Archive entries reproduce the removed text; SHA-256 recomputed from the archive file for both entries.
- Links and anchors: zero broken in the active tree.
- No Blackbox profile name remains in the F23A or F23 text outside source-provenance links.

## 6. Retained requirements

Independent verification, human playtesting, calibration of all provisional values and paper-play usability remain outstanding. U19 is not developed. U18 is not declared complete.
