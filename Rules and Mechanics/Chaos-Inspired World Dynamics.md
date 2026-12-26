# Chaos-Inspired World Dynamics

Optional v1.1 integration module — owner authorized 2026-12-25. Independent verification PASS (Atlas, 2026-12-26); **formally accepted by the owner 2026-12-26 (CF-312) and the CWD development package closed.** Incorporated into Foundation v2.1; retains its module designation v1.1. Optional and disabled by default. No change to the frozen mechanical baseline.

## Purpose and selection

Use existing world procedures deliberately to represent path dependence, reinforcing and balancing feedback, conditional escalation and emergent consequences. This is chaos-inspired modeling, not a formal deterministic chaos simulation. Select this guide only when desired; it does not activate any other optional module automatically. F24 is required; other procedures apply only when already selected and relevant. No new dice, statistics, thresholds, clocks, rolls, modifiers, or records.

## Applying the existing rules

1. Establish relevant starting facts in their existing owning records: actual stock, access, service dependencies, alternatives, faction commitments and lasting conditions. Use the F24 world list for relevant dated or conditional events.
2. Follow the [F24 update cycle](World%20Simulation.md#update-cycle), including competing events, prerequisites, existing resolution and disclosure. Resolve uncertainty once, apply each effect once in its owner and mark the event.
3. When considering consequences under F24, examine actual dependencies and alternatives. A consequence that reinforces its cause is positive feedback; one that reduces it is negative feedback. Neither label supplies an effect. Record a later consequence as its own F24 line with its cause. Where SUP2A-WORLD is selected, use its written network dependencies and existing utility states; alternatives may stop propagation. Regional indicators never automatically move each other.
4. Use only existing conditional triggers and thresholds. For example, RDA permits exceptional recorded developments to justify larger category changes at GM discretion; F24 campaign transition conditions are configured in advance and meeting them permits, but never forces, transition. No universal collapse threshold or automatic morale-zero event.
5. Stop or defer chains using F24 limits: unchanged triggers do not fire again, done events are not repeated, same-instant recurrence is blocked until unblocked, rescheduled or cancelled. Remove irrelevant lines under F24. Use the owning subsystem's actual interval; no extra world turn.
6. Recovery follows the same causal rules: actual resources, access, labor and completed projects; time alone grants nothing. Player interventions may change prerequisites or alternatives. Report only what characters could know.

## Interfaces

| Existing owner | Application |
|---|---|
| [World Simulation](World%20Simulation.md) F24 | One clock, conditional events, lasting conditions, causal links, limits, optional indicators and transitions |
| [Information and World Activity](Information%20and%20World%20Activity.md) sections 4–5 | If elected, disaster chains and written network dependencies, redundancy and repair |
| [Property and Facilities](Property%20and%20Facilities.md) F22F | Existing utility states and function availability |
| [Resource Depletion and Availability](Resource%20Depletion%20and%20Availability.md) sections 2.5–2.7 | If elected, causal category transitions and actual stock; no mid-shopping routine refresh or duplicate scarcity |
| [Economics and Trade](Economics%20and%20Trade.md) F18 | Existing market and cost rules |
| [Factions and Followers](Factions%20and%20Followers.md) F23 | Independent actions with actual means |
| [Construction](Construction.md), [Universal Progress Tracking](Universal%20Progress%20Tracking.md) | Existing repair and project prerequisites, work and outcomes |
| [Travel and Environment](Travel%20and%20Environment.md), [Survival](Survival.md) | Existing hazards, access and actual supply |

## Worked examples (fictional fixtures, not defaults)

**Sensitivity and branching.** Two otherwise identical districts have a pump dependent on a power source, serving a clinic. District B alone has an established alternative water service that meets the clinic's requirements. The power source fails in both. Under SUP2a-D03 and F22F the pump becomes Unavailable; A's clinic stops operating, while B's alternative preserves its function. In A, a faction may undertake a relief action if it has the means, and repair becomes a UPT project if relevant. In B that particular relief need does not arise. The different initial dependency yields different later events without an extra roll or modifier. Restoring power does not create water or stock. This illustrates conditional sensitivity, not proof of mathematical chaos.

**Reinforcing and balancing feedback.** A route closure blocks a delivery under F24. A settlement's actual repair materials are on that delivery; the repair project cannot proceed without them. The route remains closed, so subsequent relevant deliveries remain blocked. This is reinforcing feedback through actual prerequisites, not an automatic penalty or repeated same-instant event. A faction with an established alternative route and sufficient means can bring materials through it using existing F23 and travel procedures. Once materials arrive, the existing UPT repair can proceed; completion may reopen the route and unblock waiting deliveries. This is balancing feedback. If no alternative exists, the GM records the blocked event's unblocking condition, later date or cancellation. No stock is invented.

**Conditional escalation and recovery.** A region using RDA has category 3. A lasting route disruption justifies an ordinary one-step transition to category 2; the existing D6 selects its column. If a separate exceptional development justifies a larger change, RDA 2.6 already permits it with a recorded cause and bounds 1–5. No automatic link to regional indicators or extra market penalty is applied. A later restored route can justify recovery under the same procedure. Existing stock and continuing shopping trips retain their governing protections. A campaign with prewritten transition conditions may consider a profile transition when those conditions are met; the GM decides under F24. Without RDA or campaign transitions elected, those procedures are omitted.

## Targeted desk checks

The examples exercise written dependency propagation, an alternative stopping propagation, blocked prerequisites, causal repair, ordinary and exceptional transitions, and optional-module isolation. F24 limits prevent same-instant recurrence; RDA category bounds and continuity remain unchanged. No new numerical defaults or mandatory bookkeeping introduced. These are source-based worked checks, not human playtesting, calibration, independent verification or a formal chaos demonstration.

## Independent verification — Atlas, 2026-12-26

**Result: PASS within the authorized integration scope; owner acceptance given 2026-12-26 (CF-312).** Source review performed independently of the implementing agent at `bc24a93906c6ca22a0cae86c39e0cbe4fd829afa`, against the frozen v1.0 baseline `8128d2266be6ebb75db09b56a898f85b6ea56b6c` and CWD implementation `29d6dea3cb174b25edba203d0aed86cf4f07da43`.

- All twelve governing rule files (World Simulation, Information and World Activity, Property and Facilities, Resource Depletion and Availability, Economics and Trade, Factions and Followers, Construction, Universal Progress Tracking, Travel and Environment, Survival, Time and Actions, and Resolution) retain identical Git blob SHAs at the frozen baseline and reviewed revision. The integration introduces no new mechanic, value, record, modifier, die, clock, roll, threshold or automatic module activation.
- All eleven guide links resolve, including the F24 update-cycle anchor. The optional-rule entry is Elective, Off in all six presets; F24 is required and other procedures apply only when elected and relevant. The mechanical index points to existing owning rules.
- All twenty targeted consistency assertions pass. F24 retains a single chronological update cycle, due-event prerequisites, one governing check where meaningful uncertainty exists, one owning-record consequence, completed-event tracking, causal scheduling and protection against recurrence without a changed trigger. Indicator changes and profile transitions are not automatic.
- Sensitivity example: the clinic stops for a required water outage; an established alternative meeting its water requirement prevents that outage-induced stop, provided all other governing prerequisites (sanitation, required power, staffing and supplies) remain satisfied. SUP-2a dependencies permit isolation and alternatives; outages do not create extra penalties or stock.
- Feedback example: closure can prevent deliveries and unavailable prerequisites suspend repair. An established alternate delivery route may restore the means to repair; reopening follows actual completion. Existing labor-hour or other owning repair procedures take precedence; UPT applies only if no existing progress measure governs. Never track the same work twice.
- Escalation example: RDA changes only for an evidenced cause, ordinarily one bounded category step; exceptional larger shifts require GM judgment under its existing procedure. No event grants a new availability roll, erases prior purchases, duplicates a scarcity consequence or automatically changes a world profile. Existing scheduled recovery, replenishment and event rules remain valid; CWD does not grant additional recovery merely because time passes.

No substantive conflict requiring remediation found. This review establishes documentary integration and paper executability, not numerical calibration, human playtesting, or a formal mathematical chaos/stability demonstration. Those limitations do not change the frozen, owner-accepted v1.0 mechanics or transfer any new requirement to v1.0.
