# Phase 1 — Owner Approval Register

## Organizational decisions of 2026-12-22 (CF-001 to CF-022)

Approved by the owner on 2026-12-22 (organizational integration directive). **These decisions approve no mechanical rule, value, formula, table or package, and none of U01 to U17 is changed by them.** They are recorded here so that the Phase 1 approval chronology is complete; the [Decision Register](DECISION-REGISTER.md) is the authoritative location of the CF decisions, and this section repeats them without condensing.

| ID | Decision | Approval classification | Implemented in |
|---|---|---|---|
| CF-001 | Cindrix-ttrpg-foundation is the repository on which development proceeds and the authoritative source of universal mechanics. The earlier plan to transfer completed Cindrix mechanics into ttrpg-foundations at mechanical v1.0 is superseded by CF-002 | Approved (transfer direction Superseded by CF-002) | Whole repository |
| CF-002 | Organizational integration: the complete approved organizational framework of ttrpg-foundations v1.0 (source revision a168fa4, accepted baseline 9956584) is integrated into Cindrix-ttrpg-foundation, which becomes the single authoritative reusable Cindrix tabletop RPG development template. ttrpg-foundations remains unchanged as the accepted historical source. No two competing active sources. GitHub template status stays disabled until the owner accepts Foundation v1.0. Integration plan decisions D1 to D12 approved as amended by the directive | Approved | [Source manifest](../Archive/Template%20History/ttrpg-foundations%20v1.0/SOURCE-MANIFEST.md); AGENTS.md; Governance/ |
| CF-003 | Permanent repository directory structure, with these naming decisions: Worldbuilding (not World), Characters (not Character), Rules and Mechanics (not Rules), Game Master (no competing Gamemaster Resources), Equipment and Adventures as independent authoritative directories. All existing mechanical files keep their current paths | Approved | [Repository Standards](../Governance/REPOSITORY-STANDARDS.md) |
| CF-004 | Organizational ownership boundaries: each directory's owned subject, the rule that lore and mechanics are cross-referenced and never duplicated, and the rule that archived material is never mistaken for active rules or canon | Approved | [Repository Standards](../Governance/REPOSITORY-STANDARDS.md#subject-ownership) |
| CF-005 | Permanent development principle: "Build the foundation once. Build each game upon it." Every derived game inherits the organizational skeleton, the universal mechanical Foundation, the library of applicable optional modules, governance, documentation standards, source preservation requirements, owner approval procedures, decision and change management, registers and logs, templates, verification procedures, playtesting standards, publication standards and versioning and release procedures. The Foundation remains genre-neutral and tabletop-first | Approved | [AGENTS.md](../AGENTS.md) section 10 |
| CF-006 | Binding governance requirements: owner authority; complete documentation; source preservation; Anti-Hamster Protocol; change management; development continuity; five-question verification; no Codex or model switching without explicit owner authorization; no permanent default AI roles; implementation and independent verification are distinct | Approved | [AGENTS.md](../AGENTS.md); [Development Governance](../Governance/DEVELOPMENT-GOVERNANCE.md) |
| CF-007 | Two compatible lifecycles: the Foundation development lifecycle (the Roadmap) and the derived-game lifecycle (eight steps, with overlap permitted) | Approved | [Development Lifecycle](../Governance/DEVELOPMENT-LIFECYCLE.md) |
| CF-008 | Canon classification: mixed classifications within a file are supported; no blanket promotion to Approved; unresolved classifications are recorded as unresolved | Approved | [Canon Management](../Governance/CANON-MANAGEMENT.md); [Canon Register](CANON-REGISTER.md) |
| CF-009 | Exact source preservation: inherited historical records are preserved byte-for-byte; adapted copies are distinguished; source revision, path, blob and adaptation records are maintained; a modified file is never described as byte-for-byte identical | Approved | [Source manifest](../Archive/Template%20History/ttrpg-foundations%20v1.0/SOURCE-MANIFEST.md) |
| CF-010 | Standardized templates: all sixteen existing templates imported in full; independent organizational and worldbuilding templates completed (cosmology and mythology, cultures, religions and divine traditions); mechanically dependent templates remain outstanding; the template requirement is not fulfilled merely by importing sixteen | Approved | [Template Inventory](../Templates/TEMPLATE-INVENTORY.md) |
| CF-011 | Blackbox-derived material is preserved unchanged during the integration. Foundation acceptance must ensure Blackbox-specific setting material does not become active default content in derived games. Mechanical remediation, source recovery, catalogue restoration and reclassification are separate assignments | Approved | [Template Maintenance](../Governance/TEMPLATE-MAINTENANCE.md); [Issue Register](ISSUE-REGISTER.md) |
| CF-012 | Derived-game initialization: each derived game inherits the framework and Foundation, records the exact Foundation release and revision, preserves inherited Foundation records distinguishable from its own, and adopts later Foundation updates only through controlled impact assessment, approval, implementation and verification | Approved | [Project Initialization](../Governance/PROJECT-INITIALIZATION.md) |
| CF-013 | Versioning and release: four distinct identifiers (inherited framework version, Foundation version, ruleset revision date, derived-game versions); distinct milestones; Foundation v1.0 acceptance requires actual human playtesting and documented resolution or owner-approved disposition of material findings | Approved | [Template Maintenance](../Governance/TEMPLATE-MAINTENANCE.md) |
| CF-014 | Implementation workflow: four controlled commits on a feature branch, a pull request presented for the owner's final review and merge approval (integration plan decision D11), then an independent read-back of the merged revision. The Project Definition is drafted with any new substantive provision kept Proposed | Approved | Pull request |
| CF-015 | File movement authority. Moving or renaming authoritative mechanical files requires explicit owner approval. Routine movement of non-authoritative working documents within the approved directory architecture is permitted when necessary to complete an authorized assignment. Permanent directory architecture changes require explicit owner approval. All authorized movements must preserve complete content, provenance, stable identifiers, approval classifications and dependency integrity, and all affected links, registers and references must be updated and verified. The active governance documents were reconciled without modifying the archived original framework. Resolves OQ-4 | Approved | [Repository Standards](../Governance/REPOSITORY-STANDARDS.md#file-mobility-and-dependency-integrity); [AGENTS.md](../AGENTS.md) section 2 |
| CF-016 | Pre-generated characters. The 17 existing Blackbox-derived pre-generated characters are retained at their current locations within `Characters/Pregenerated/`. The permanent directory for derived-game pre-generated characters is `Characters/Pre-generated Characters/`. The existing characters are not relocated, duplicated, rewritten or deleted. Inherited reference characters are distinguished from game-specific characters. Any subsequent reclassification or archival relocation of Blackbox-derived characters belongs to separately authorized remediation. Resolves OQ-1 | Approved | [Characters README](../Characters/README.md); [Pre-generated Characters README](../Characters/Pre-generated%20Characters/README.md) |
| CF-017 | Additional standardized templates. Two complete, genre-neutral worldbuilding templates are authorized: Species (narrative and worldbuilding information only, with no mechanical attributes, modifiers, abilities, balancing values or other unapproved mechanics) and Kingdoms and Nations (supporting multiple genres, political systems and forms of government rather than assuming a medieval fantasy setting). Both must be substantively usable. All existing templates are preserved. Mechanically dependent templates remain outstanding until their governing mechanical packages are completed and approved. Resolves OQ-2 | Approved | [Species](../Templates/SPECIES.md); [Kingdoms and Nations](../Templates/KINGDOMS-AND-NATIONS.md); [Template Inventory](../Templates/TEMPLATE-INVENTORY.md) |
| CF-018 | Inherited Foundation Records. `Archive/Inherited Foundation Records/` is the permanent destination for inherited Foundation development records when initializing derived games. Active Cindrix Foundation development records are not relocated into that directory, and the directory is not created in the Foundation itself. Resolves OQ-3 | Approved | [Project Initialization](../Governance/PROJECT-INITIALIZATION.md); [Archive README](../Archive/README.md) |
| CF-019 | Scope of relocation protection: it applies to all authoritative mechanical documents and their controlling approval records regardless of directory location (owner's merge approval for pull request #1, 2026-12-22). Approves no mechanical rule | Approved | [Repository Standards](../Governance/REPOSITORY-STANDARDS.md) |
| CF-020 | Repository visibility: remains public during development; reconsidered before final Foundation release acceptance; no change authorized (owner's remediation directive, 2026-12-22). Approves no mechanical rule | Approved | [Decision Register](DECISION-REGISTER.md) |
| CF-021 | Mechanical remediation and universalization authorized (R1 to R3 and the acceptance clarifications); no new mechanical systems, U18, E-series, v1.0 certification or template activation (owner's remediation directive, 2026-12-22). Approves no mechanical rule or value | Approved | [Decision Register](DECISION-REGISTER.md) |

## U18 — Settlements, Factions and Followers (owner approval 2026-12-24)

The owner approved eight decisions from the [U18 Owner Decision Package](../Validation/Release%20Acceptance/U18%20Evidence/Owner%20Decision%20Package.md) on 2026-12-24 (CF-056). The complete provisions are in the owning documents; this index does not replace them.

| Decision | Approved answer | Owning rule | Status |
|---|---|---|---|
| U18-01 | A, replacing the recommended B: F23A is an owner-approved working procedure; its numbers are approved working defaults requiring playtesting and calibration | [F23A](../Rules%20and%20Mechanics/Factions%20and%20Followers.md#f23a--followers-allies-and-hirelings) | Owner approved; playtest and calibration required |
| U18-02 | A: no settlement scale categories; scale is the declared population and a GM label | [Settlement scale](../Rules%20and%20Mechanics/Construction.md#settlement-scale-u18-02) | Owner approved |
| U18-03 | A: recorded workers and a GM-declared labor pool, with no Foundation conversion from population; a campaign may configure one | [Available labor](../Rules%20and%20Mechanics/Construction.md#available-labor-u18-03) | Owner approved |
| U18-04 | a1 and b1: no new condition score; the review interval is a campaign or GM choice, with event-triggered reviews kept | [Settlement condition and review](../Rules%20and%20Mechanics/Construction.md#settlement-condition-and-review-u18-04) | Owner approved |
| U18-05 | A: territory is what the faction actually holds; no influence number | [Territory and influence](../Rules%20and%20Mechanics/Factions%20and%20Followers.md#territory-and-influence-u18-05) | Owner approved |
| U18-06 | A: a faction may hold standing toward another faction on the existing scale; a helper's loyalty to a character and to a faction are separate entries | [Standing](../Rules%20and%20Mechanics/Factions%20and%20Followers.md#standing) | Owner approved |
| U18-07 | A: evidenced milestones remain valid, and uncertain or routine project work may use Universal Progress Tracking | [Faction projects](../Rules%20and%20Mechanics/Factions%20and%20Followers.md#faction-projects-u18-07) | Owner approved |
| U18-08 | A: helpers are individuals run in scenes; a work crew is labor and does not count toward the command limit unless the individual joins a scene | [Helpers and work crews](../Rules%20and%20Mechanics/Factions%20and%20Followers.md#2a-helpers-and-work-crews-u18-08) | Owner approved |

**Owner's clarifications, all applied:** (1) F23A confirmed as an owner-approved working procedure, its existing numerical values preserved as approved working defaults requiring playtesting and calibration, contradictory classifications reconciled throughout the active documentation, and no optional module activated automatically in unrelated campaigns; (2) the faction-to-faction standing already in F23 preserved and consolidated, not duplicated; (3) faction influence accounts for actual assets, access, authority and relationships, and standing represents relationships, not a universal measure of faction power; (4) faction projects may use Universal Progress Tracking and existing evidenced milestones, the same accomplishment never awards progress twice, and existing prerequisites, costs, labor commitments and time requirements are preserved; (5) labor crews do not consume individual helper command capacity merely because they are employed, individual scene participation rules are preserved and duplicate labor contributions are prohibited; (6) minimal bookkeeping, genre neutrality, optional complexity and theater-of-the-mind operation are retained.

**Limits:** This approval does not calibrate or playtest any value, does not approve NPC archetype numbers, and does not authorize U19. Implementation was self-verified only. The F23 splits and mergers paragraph was outside this approval and was approved later the same day (closeout, below).

### U18 closeout — additional approvals and required corrections (owner directive 2026-12-24 14:03Z, CF-057)

The owner approved four further provisions. All eight decisions above stand unchanged.

| # | Approved provision | Owning rule | Status |
|---|---|---|---|
| 1 | Settlement, faction and property review intervals are configurable according to campaign requirements and in-game elapsed time. | [Settlement condition and review](../Rules%20and%20Mechanics/Construction.md#settlement-condition-and-review-u18-04) | Owner approved |
| 2 | Each evidenced faction project milestone contributes one progress step, provided the same accomplishment has not already received progress through another procedure. | [Faction projects](../Rules%20and%20Mechanics/Factions%20and%20Followers.md#faction-projects-u18-07) | Owner approved |
| 3 | Unused labor capacity expires at the applicable review boundary. Completed work and accumulated project progress are retained. Changing review intervals must not artificially alter available labor. | [Available labor](../Rules%20and%20Mechanics/Construction.md#available-labor-u18-03) | Owner approved |
| 4 | The existing F23 splits, mergers and disputed-assets procedure is approved, subject to the continuity clarification below. | [Succession, splits, mergers and dissolution](../Rules%20and%20Mechanics/Factions%20and%20Followers.md#succession-splits-mergers-and-dissolution) | Owner approved; playtest required |

Required corrections, as directed:

**Faction standing.** Reconcile the governing standing procedure with the Ferry Guild worked example. Standing is directional. Each party's attitude toward another is independently recorded. Standing changes apply to the correct relationship and audience according to the evidenced event. No reciprocal standing change is automatic and no other relationship scale is created.

**Organizational continuity.** Complete the existing succession, split, merger and dissolution provisions:

- Preserve asset ownership, custody, obligations, unfinished projects and historical records.
- Where no successor exists, establish the disposition of assets, obligations and projects through applicable ownership, agreement and authority procedures.
- Unresolved claims remain disputed until resolved.
- Dissolution does not automatically extinguish debts or duplicate assets.
- Preserve existing GM-only information boundaries.
- Record each transfer and consequence once.
- Do not introduce a separate insolvency, inheritance or organizational simulation subsystem.

**Classification.** The Proposed label on the now approved F23 provision is reconciled throughout the applicable documentation.

**Limits:** No new numerical mechanic, calibration or playtest result. U19 is not authorized. Human playtesting, calibration and paper-play usability requirements remain outstanding. The entire U18 package is not represented as independently verified; see the [closeout evidence](../Validation/Release%20Acceptance/U18%20Evidence/Closeout%20Corrections.md). Atlas's targeted independent verification at `602eab1` passed and confirmed four implementation readings (CF-058, [report](../Validation/Release%20Acceptance/U18%20Evidence/Atlas%20Independent%20Verification%20Report.md)).

### U18 — formal owner acceptance (2026-12-24, CF-059)

The owner formally accepts U18 — Settlements, Factions and Followers — as mechanically complete within its approved scope (owner directive 14:13Z).

Atlas additionally confirms, as reported by the owner, the existing [dissolution procedure where no successor exists](../Rules%20and%20Mechanics/Factions%20and%20Followers.md#succession-splits-mergers-and-dissolution), in this order of precedence:

1. Ownership.
2. Valid agreement.
3. Competent authority.
4. Disputed status until legitimately resolved.

No mechanical changes are required. Human playtesting, numerical calibration and paper-play usability requirements remain outstanding. Mechanical acceptance is not full Foundation release acceptance. U18 is not reopened, and U19 is not authorized.

## U19 — Persistent World Simulation and Events (owner approval 2026-12-24, CF-061)

The owner approved the recommended alternative A for all twelve decisions of the [U19 Owner Decision Package](../Validation/Release%20Acceptance/U19%20Evidence/Owner%20Decision%20Package.md) on 2026-12-24 (14:37Z) and directed: "Implement the complete approved alternatives, not merely the summaries above." The complete provisions are in the owning documents; this index does not replace them.

| Decision | Approved answer | Owning rule | Status |
|---|---|---|---|
| U19-01 | A: approve F24 as a working procedure | [World Simulation](../Rules%20and%20Mechanics/World%20Simulation.md#limits) | Owner approved; playtest required; 0–6 words provisional |
| U19-02 | A: one concise world list | [World Simulation](../Rules%20and%20Mechanics/World%20Simulation.md#the-world-list-u19-02) | Owner approved |
| U19-03 | A: three event timing types and four states | [World Simulation](../Rules%20and%20Mechanics/World%20Simulation.md#when-events-come-due-and-their-states-u19-03) | Owner approved |
| U19-04 | A: resolve competing events using existing mechanics | [World Simulation](../Rules%20and%20Mechanics/World%20Simulation.md#events-that-fall-together-or-compete-u19-04) | Owner approved, with the clarification on ties |
| U19-05 | A: consolidate bookkeeping while preserving outcomes | [World Simulation](../Rules%20and%20Mechanics/World%20Simulation.md#long-travel-downtime-and-absence-u19-05) | Owner approved, with the clarification on morale and intervals |
| U19-06 | A: descriptive lasting-condition records | [World Simulation](../Rules%20and%20Mechanics/World%20Simulation.md#lasting-conditions-u19-06) | Owner approved |
| U19-07 | A: optional, campaign-defined regional indicators | [World Simulation](../Rules%20and%20Mechanics/World%20Simulation.md#optional-regional-indicators-u19-07) | Owner approved |
| U19-08 | A: campaign-defined transition conditions | [World Simulation](../Rules%20and%20Mechanics/World%20Simulation.md#optional-campaign-transitions-u19-08) | Owner approved |
| U19-09 | A: archive setting-specific event tables | [World Simulation](../Rules%20and%20Mechanics/World%20Simulation.md#prompts-for-ideas-u19-09) | Owner approved |
| U19-10 | A: reuse F23 procedures for independent NPC activity | [World Simulation](../Rules%20and%20Mechanics/World%20Simulation.md#people-acting-on-their-own-u19-10) | Owner approved |
| U19-11 | A: fictionally plausible communication and disclosure | [World Simulation](../Rules%20and%20Mechanics/World%20Simulation.md#who-learns-and-when-u19-11) | Owner approved |
| U19-12 | A: one authoritative clock with configurable calendars | [World Simulation](../Rules%20and%20Mechanics/World%20Simulation.md#one-clock-many-calendars-u19-12) | Owner approved |

**Approved implementation clarifications (owner's text):**

1. *F24 classification.* Classify F24, including its Limits paragraph, as an owner-approved working procedure. Preserve provisional numerical classifications and outstanding playtesting requirements.
2. *Long absences and settlement morale.* Consolidated resolution must produce the same outcomes as resolving applicable events individually. Morale reaching zero does not automatically cause rebellion, abandonment, violence or settlement collapse. Such consequences require established causes and their applicable governing procedures. Review intervals must not be changed retroactively to avoid unfavorable outcomes. Preserve U18's labor, settlement, faction and review procedures.
3. *Competing events.* Use existing canonical opposed D100 resolution, including applicable tie procedures. Do not introduce a conflicting U19-specific tie rule. Do not repeat checks for uncertainty already resolved by another procedure. Resolve genuine conflicts between simultaneous outcomes only where established facts do not settle them.
4. *Regional indicators.* Regional indicators remain optional in every preset. Campaigns define their own indicators. Preserve the existing twelve modern indicators as a clearly labelled optional example. Do not introduce automatic indicator cascades or new numerical defaults. Descriptive lasting conditions remain the lightweight default.
5. *Campaign transitions and source preservation.* Preserve the complete Blackbox-specific transition thresholds, chronology, indicator dependencies, one-way progression and approval provenance in the archived Blackbox configuration. Verify that relocation does not invalidate or modify approved Blackbox mechanics. Do not modify the separate Blackbox Protocol repository. Foundation transitions remain optional, campaign-defined and subject to GM adjudication. Preserve character, asset, obligation, project and historical continuity.
6. *Calendars and time.* Maintain one authoritative campaign clock. Regional dates and local times are presentations of that clock, not independent clocks. Establish any proportional calendar conversions during campaign configuration. Apply conversions consistently and prospectively. Never retroactively alter completed work, consumed resources or accrued obligations. Preserve the existing 24-hour elapsed-time day and approved attribute checkpoint minimum.

**Limits:** Formal acceptance of U19 is not given; it follows independent verification. Implementation was self-verified only ([report](../Validation/Release%20Acceptance/U19%20Evidence/Implementation%20and%20Verification.md)). No value was calibrated or playtested. U20, U21 and E-series development are not authorized.

## U19 supplement — Calendar standard and GM time advancement (owner approval 2026-12-24, CF-062 to CF-065)

The owner approved the GM time authority rule and its publication requirement and recorded them on main in `c2c276af204ef11c8906f3610c9bc7759189bd70` and `2138c676d47168c8df3cc836171045819fceadf1`. The directive of 2026-12-24 (15:06Z) then approved the rest and authorized the complete implementation. The complete provisions are in the owning documents; this index does not replace them.

| Decision | Approved provision | Owning rule | Status |
|---|---|---|---|
| CF-062 | GM authority over time advancement; pace never changes a mechanical duration | [F11](../Rules%20and%20Mechanics/Time%20and%20Actions.md#gm-authority-over-time-advancement-owner-approved-2026-12-24); [Game Master Rules](../Game%20Master/Game%20Master%20Rules.md#gm-authority-over-time-advancement-owner-approved-2026-12-24) | Owner approved |
| CF-062 | **Mandatory:** every derived game's Gamemaster Manual includes it as an explicit rule | [Publication Standards](../Governance/PUBLICATION-STANDARDS.md#required-gamemaster-manual-content) | Owner approved |
| CF-063 | Mechanical time is universal, calendar time is setting-specific, real-world playing time is independent of both; standard units; one elapsed clock | [F11, Universal Calendar Standard](../Rules%20and%20Mechanics/Time%20and%20Actions.md#universal-calendar-standard-u19) | Owner approved |
| CF-063 | Any number of campaign calendars of any structure; reusable template | [Campaign Calendar Configuration](../Templates/CAMPAIGN-CALENDAR-CONFIGURATION.md) | Owner approved; template wording awaits review |
| CF-064 | A mechanical week defaults to seven elapsed mechanical days, irrespective of the local week; an explicitly authorized override may differ | [F11, Universal Calendar Standard](../Rules%20and%20Mechanics/Time%20and%20Actions.md#universal-calendar-standard-u19) | Owner approved |
| CF-065 | Blackbox only: the same qualifying indicators stay at or below the threshold for the whole consecutive duration; recovery resets that indicator; a replacement needs its own full duration | [Regional Transition Configuration](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Regional%20Transition%20Configuration.md#owner-approved-interpretation-consecutive-durations) | Owner-approved interpretation; not a Foundation rule |

**Retained:** U19-12 for months, seasons and years with prospective conversions; the thirty-day attribute checkpoint minimum; qualifying-activity requirements; configured review intervals and accounting periods.

**Limits:** Formal acceptance of U19 is not given. Atlas is to verify the original and the supplemental implementation. Self-verified only ([report](../Validation/Release%20Acceptance/U19%20Evidence/Calendar%20and%20Time%20Advancement%20Supplement.md)). No value was changed, calibrated or playtested. U20, U21 and the E-series are not authorized.

## U19 — Atlas review and targeted corrections (2026-12-24, CF-066)

The owner reported Atlas's independent review at `c787cfb` (74 of 74 archived source passages match; GM time authority rule verbatim; Gamemaster Manual requirement present) and authorized three corrections only: calendar conversion, resource availability wording, and the long-absence project example. They are implemented and self-verified ([record](../Validation/Release%20Acceptance/U19%20Evidence/Atlas%20Review%20and%20Targeted%20Corrections.md)). They are not represented as independently verified until Atlas confirms them.

**Limits:** No new mechanic. Approved durations, values and classifications are unchanged. Formal acceptance of U19 is not given. Human playtesting, calibration and paper-play usability remain outstanding. U20 is not authorized.

## U19 — formal owner acceptance (2026-12-24, CF-067)

The owner formally accepts U19 — Persistent World Simulation and Events, following Atlas's targeted independent verification at `f7b0cba50f0cf0fca388070b2b2246eacefe8e99` (owner directive 15:57Z). U19 is closed. The acceptance covers U19-01 to U19-12, the calendar and time supplement (CF-062 to CF-065), the three targeted corrections (CF-066) and [all nine implementation judgments](../Validation/Release%20Acceptance/U19%20Evidence/Atlas%20Verification%20and%20Owner%20Acceptance.md#the-nine-implementation-judgments), including the calendar template. It replaces the statements in the three U19 sections above that acceptance, Atlas's confirmation or template review is pending.

The [mandatory Gamemaster Manual rule](../Governance/PUBLICATION-STANDARDS.md#required-gamemaster-manual-content) on GM authority over time advancement stands.

**Limits:** No mechanical change. Human playtesting, numerical calibration and paper-play usability remain outstanding. Acceptance of U19 is not full Foundation release acceptance. U20, U21 and the E-series are not authorized.

## U20 — GM rules and campaign management: owner approval (2026-12-24, CF-068 to CF-076)

The owner approved all eight U20 decisions as revised by Atlas and authorized complete implementation (directive of 2026-12-24 16:13Z, project message `cmsg_013GfAGbJNecXdRpkYR5XX4y8jnb9BTiYrST9nqmdnHDqe`; reviewed baseline `bd173241a06527a267a95777b5636e318c27afff`).

| Decision | Approved | Register |
|---|---|---|
| U20-D01 | A: GM-02, GM-11, GM-12, GM-13, GM-14, GM-16, GM-17 and F26 as working guidance, as corrected | CF-068 |
| U20-D02 | A: one authoritative source for each mechanic, with the publication completeness safeguard | CF-069 |
| U20-D03 | A: the [Gamemaster and Player Authority](../Rules%20and%20Mechanics/Game%20Foundations.md#gamemaster-and-player-authority) statement, in full | CF-070 |
| U20-D04 | A: reward percentages on the campaign's own modest month | CF-071 |
| U20-D05 | B: [eight mandatory Gamemaster Manual subjects](../Governance/PUBLICATION-STANDARDS.md#required-gamemaster-manual-content), as a minimum | CF-072 |
| U20-D06 | A: twelve anomalies preserved; their relocation and any neutral example wait for U21 | CF-073 |
| U20-D07 | A: optional campaign settings block | CF-074 |
| U20-D08 | A: read-only recovery and comparison of later GM-02 and GM-15 | CF-075 |

**Limits:** "U20 is authorized for implementation, not formal acceptance." Implemented in `ecd43c971dc7554297dc8031d421a974ed31f6f7` and self-verified only ([report](../Validation/Release%20Acceptance/U20%20Evidence/Implementation%20and%20Verification.md)). The approval does not ratify unrelated Proposed mechanics, setting numbers, catalogue entries, financing percentages or research. Human playtesting, numerical calibration and paper-play usability remain outstanding. U21, the E-series and the Phase 4 toolkit are not authorized.

## U20 — formal owner acceptance (2026-12-24, CF-077 and CF-078)

The owner formally accepts U20 — GM Rules and Campaign Management, following Atlas's targeted independent verification at `52edc679b731643682aad52217f634482c0fc044` (owner directive 16:33Z). U20 is closed within its authorized scope. The acceptance covers U20-D01 to U20-D08, all 27 findings including the explicitly deferred portions, and [all twelve implementation judgments](../Validation/Release%20Acceptance/U20%20Evidence/Implementation%20and%20Verification.md#11-implementation-judgments). It replaces the statement in the section above that acceptance is pending.

Recovered GM-02 and GM-15 material: opponent durability guidance goes to E17, subject to evaluation and owner approval; the example of play, combat round sequence, copyable records and "decide whether and what to roll" table go to Phase 4 ([record](../Validation/Release%20Acceptance/U20%20Evidence/Atlas%20Verification%20and%20Owner%20Acceptance.md#3-recovered-material-where-each-piece-goes)). None is activated.

**Limits:** No mechanical change. Atlas verified the archived text but did not recompute all 118 SHA-256 checksums; Claude's 41 scripted checks remain self-verification. Human playtesting, numerical calibration and paper-play usability remain outstanding. Acceptance of U20 is not full Foundation release acceptance. U21 dependencies are preserved; U21 and the E-series are not authorized.

## U21 — Optional rules and complexity presets: owner approval (2026-12-24, CF-079 to CF-096)

The owner approved all seventeen U21 decisions, alternative A for each with Atlas's refinements, and authorized complete implementation (directive of 2026-12-24 16:52Z, project message `cmsg_013GfAGbJNecXdRpkYR5XX4yYK9tKuDR4wkNngV8ewftVw`; reviewed baseline `65730d2f9a3f14afee24973a51f93d49657cec2d`).

| Decision | Approved | Register |
|---|---|---|
| U21-D01 | A: **Stale approval statuses corrected.** Labels in Optional Rules and the owning files follow the owner decisions that already governed them. Proposed values stay Proposed. Animal travel (F19A) and undeveloped mounted combat (E12) are separate subjects. D100 and D20 are the only universally required dice; elected modules may need more | CF-079 |
| U21-D02 | A: **Regional Map Exploration is an approved optional working procedure.** Settles the difference between OD-29 and CF-025. No hex or square grids, grid movement, tactical positioning or mandatory maps | CF-080 |
| U21-D03 | A: **F19C and F19C.1 are conditional core procedures in all six presets.** Used when a hazard arises; no campaign must include hazards | CF-081 |
| U21-D04 | A: **The F20A illness case procedure is used when an illness is established in play.** No routine illness rolls. The epidemic clock is separately optional and off by default | CF-082 |
| U21-D05 | A: **Resource depletion and resource availability are each off by default and electable in any preset, without making a campaign Custom.** The stage and tally are the only record of a depletion pool; loaded ammunition and reserve are separate. Ordinary weekly restock applies only where no availability profile governs. All 320 reference values unchanged | CF-083 |
| U21-D06 | A: **What makes a campaign Custom.** "An independently selectable module does not change the campaign's complexity preset. A selection that overrides a preset-defined mechanical procedure, or is explicitly restricted to Custom, makes the configuration Custom." | CF-084 |
| U21-D07 | A: **Custom penalty cap.** Custom uses the −30 combined cap unless the campaign records "no penalty cap". Only those two treatments exist. The raw −40 feasibility test is unchanged | CF-085 |
| U21-D08 | A: **Approved rule differences between presets are named**, and detail that is on by default is distinguished from detail that is only offered | CF-086 |
| U21-D09 | A: **Tone activates nothing.** No tone, preset or lethality setting switches on anomalies, the circumstance die or any other module | CF-087 |
| U21-D10 | A: **Everyday actions.** Help, basic Take cover, Use item, Operate or interact, and joining combat are approved working procedures, playtest required. Aim, the dedicated Hide action, the special surprise procedure, Hunker down, Delay and Ready remain Proposed and unused. **Returned for review, since resolved by CF-097:** returning to an encounter in the same round, where the original text could be read as a second turn; F11 section 4 controls meanwhile | CF-088 |
| U21-D11 | A: **F18C status split.** Approved: the five price states with Unavailable, their factors, market-state reconciliation and the adjustable 75% merchant rate, only in a market the GM declares disrupted. Proposed: purchase and rationing limits, ×3 and ×10 crisis factors, state-change thresholds and anti-exploit rules | CF-089 |
| U21-D12 | A: **Whole-day to fractional shortage conversion.** B = max(0, D − 0.25 × R), food and water separately, after the current whole-day review. No refund, retroactive charge or second credit. Playtest required | CF-090 |
| U21-D13 | A: **One module configuration table** states every module's approval, default, needs, limits, dice, record and result when off. The matrices describe presets and approve nothing. Undeveloped subjects are listed as having no rule | CF-091 |
| U21-D14 | A: **Source-game configuration removed from active Optional Rules** and archived intact. The human-only statement is removed without adding species mechanics | CF-092 |
| U21-D15 | A: **The twelve source-game anomalies are relocated whole**, with their rulings, identifiers, checksums, GM-only classification and approval history. The universal F25 framework stays active. Completes the U21 part of CF-073 | CF-093 |
| U21-D16 | A: **The Bell That Rings Alone** is included as a complete, noncanonical example dossier using established rules only | CF-094 |
| U21-D17 | A: **One campaign configuration record,** kept in the campaign agreement, the GM-16 settings block or another existing record. GM-14 confirms and does not record. No Session Zero, GM-16 or worksheet is compulsory. GM-18 unchanged | CF-095 |

**Status:** implemented in `699988ffb4c31d3717b0dfe9255716cfc5f74dd2` and self-verified ([report](../Validation/Release%20Acceptance/U21%20Evidence/Implementation%20and%20Verification.md)), awaiting Atlas's independent verification and formal owner acceptance. Not closed.

**Limits:** The approval ratifies no Proposed value and no research recommendation. One joining case in F11 4.4 is returned for review (since resolved, CF-097). Human playtesting, numerical calibration and paper-play usability remain outstanding. E01 to E18, Phase 4, the recovered GM material and v1.0 certification are not authorized.

## U21 — combat timing correction (2026-12-24, CF-097 to CF-100)

Owner directive of 2026-12-24 17:12Z, project message `cmsg_013GfAGbJNecXdRpkYR5XX4y1wVBntnKBftn2JaVVsC4GB`. The owner approved Atlas's resolution of the re-entry conflict (CF-097), two timing clarifications (CF-098), all thirteen implementation judgments (CF-099) and the documented shortage conversion behavior (CF-100). This resolves the joining case that the section above returned for review.

> A participant's action budget belongs to the combat round, not to their continuous membership in the encounter. Leaving, returning, becoming aware or changing initiative position does not replenish an action budget within the same round.

**Status:** implemented in `0294f8f073c59f4e8a19d80f8eb723f6030f8cfa` and self-verified ([record](../Validation/Release%20Acceptance/U21%20Evidence/Combat%20Timing%20Correction.md)). U21 still awaits Atlas's independent verification and formal owner acceptance, and is not closed. Aim, the dedicated Hide action, the special surprise procedure, Hunker down, Delay and Ready remain Proposed.

## U21 — independent verification and final reconciliation (2026-12-24, CF-101 and CF-102)

Owner directive of 2026-12-24 17:22Z, project message `cmsg_013GfAGbJNecXdRpkYR5XX4y6G14pB487Lqkck2NJfw1k3`. Atlas completed targeted independent verification at `3c76dd44a9bcce7af6e87c25de99e188a5b3525b`, confirmed both combat timing interpretations and recommends acceptance once the editorial reconciliation is complete. The reconciliation is implemented in `f9767418cb0d24a5db4fb22f58934c2545398b0d` and self-verified ([record](../Validation/Release%20Acceptance/U21%20Evidence/Final%20Reconciliation%20and%20Independent%20Verification.md)).

**Status:** awaiting Atlas's read-back and formal owner acceptance. U21 is not closed. This replaces the statements in the two sections above that independent verification is pending. Human playtesting, numerical calibration and paper-play usability remain outstanding.

## U21 — formal owner acceptance (2026-12-24, CF-103 and CF-104)

The owner formally accepts U21 — Optional Rules and Complexity Presets in its entirety, following Atlas's completed independent verification at `b2c1fa5c3c609b8e1f40a8aa9c3a737debf8d53a` and recommendation for closure (owner directive 17:26Z, project message `cmsg_013GfAGbJNecXdRpkYR5XX4yEjZGLwTFRsKFvMDaY4Mbbv`). **U21 is closed.** The acceptance covers all seventeen decisions with Atlas's refinements, all 34 finding dispositions, all thirteen implementation judgments, the combat timing correction and both interpretations, the survival conversion behavior, the final editorial reconciliation and all additional editorial judgments ([record](../Validation/Release%20Acceptance/U21%20Evidence/Formal%20Owner%20Acceptance.md)). It replaces the statements in the three sections above that verification or acceptance is pending.

**U-series development packages: 21 of 21 completed.**

**Limits:** No mechanical change. Atlas did not recompute every SHA-256 checksum, rerun every scripted or desk check, or audit links across the repository. Human playtesting, numerical calibration and paper-play usability remain outstanding. This is not Foundation release acceptance: E01 to E18 are outstanding, Phase 4 is deferred, and v1.0 is not certified.

## U17 — Construction, Agriculture, Property and Facilities (owner approval 2026-12-20)

Jay approved the entire 33-decision U17 proposal in the current conversation with the explicit instruction: **“i approve and implement completely no summaries”**. The decision is to adopt the universal, modular Foundation system, preserve approved mechanics, reference figures, detailed source records and explicitly provisional/optional classifications, make method and setting profiles configurable, and correct conflicting references. This is a new owner-approved package after the supplied transcript's U16 boundary, not a claim that U17 was recovered from that older transcript. The complete binding rules (not summaries) are inserted directly in the owning documents. This index identifies all 33 full entries, with their formulas, tables, procedures, examples, constraints and prior decisions retained in those files. It is not a replacement for the owning rules.

| Decision | Full approved provision (owning rule) | Status |
|---|---|---|
| U17-01 | [Construction scale and competency requirements](../Rules%20and%20Mechanics/Construction.md#u17-01--construction-scale-and-competency-requirements) | Owner approved; individual source classifications retained |
| U17-02 | [Construction labor and facility templates](../Rules%20and%20Mechanics/Construction.md#u17-02--construction-labor-and-facility-templates) | Owner approved; individual source classifications retained |
| U17-03 | [Construction methods and site conditions](../Rules%20and%20Mechanics/Construction.md#u17-03--construction-methods-and-site-conditions) | Owner approved; individual source classifications retained |
| U17-04 | [Construction duration](../Rules%20and%20Mechanics/Construction.md#u17-04--construction-duration) | Owner approved; individual source classifications retained |
| U17-05 | [Construction checks and failure](../Rules%20and%20Mechanics/Construction.md#u17-05--construction-checks-and-failure) | Owner approved; individual source classifications retained |
| U17-06 | [Large construction projects](../Rules%20and%20Mechanics/Construction.md#u17-06--large-construction-projects) | Owner approved; individual source classifications retained |
| U17-07 | [Construction materials and procurement](../Rules%20and%20Mechanics/Construction.md#u17-07--construction-materials-and-procurement) | Owner approved; individual source classifications retained |
| U17-08 | [Infrastructure construction](../Rules%20and%20Mechanics/Construction.md#u17-08--infrastructure-construction) | Owner approved; individual source classifications retained |
| U17-09 | [Mixed construction crews](../Rules%20and%20Mechanics/Construction.md#u17-09--mixed-construction-crews) | Owner approved; individual source classifications retained |
| U17-10 | [Agricultural production framework](../Rules%20and%20Mechanics/Agriculture.md#u17-10--agricultural-production-framework) | Owner approved; individual source classifications retained |
| U17-11 | [Reference crop production](../Rules%20and%20Mechanics/Agriculture.md#u17-11--reference-crop-production) | Owner approved; individual source classifications retained |
| U17-12 | [Growing conditions](../Rules%20and%20Mechanics/Agriculture.md#u17-12--growing-conditions) | Owner approved; individual source classifications retained |
| U17-13 | [Agricultural methods](../Rules%20and%20Mechanics/Agriculture.md#u17-13--agricultural-methods) | Owner approved; individual source classifications retained |
| U17-14 | [Agricultural land and labor](../Rules%20and%20Mechanics/Agriculture.md#u17-14--agricultural-land-and-labor) | Owner approved; individual source classifications retained |
| U17-15 | [Seasonal agriculture](../Rules%20and%20Mechanics/Agriculture.md#u17-15--seasonal-agriculture) | Owner approved; individual source classifications retained |
| U17-16 | [Household production and storage](../Rules%20and%20Mechanics/Agriculture.md#u17-16--household-production-and-storage) | Owner approved; individual source classifications retained |
| U17-17 | [Agricultural tenancy](../Rules%20and%20Mechanics/Agriculture.md#u17-17--agricultural-tenancy) | Owner approved; individual source classifications retained |
| U17-18 | [Livestock](../Rules%20and%20Mechanics/Agriculture.md#u17-18--livestock) | Owner approved; individual source classifications retained |
| U17-19 | [Property holding categories](../Rules%20and%20Mechanics/Property%20and%20Facilities.md#u17-19--property-holding-categories) | Owner approved; individual source classifications retained |
| U17-20 | [Property acquisition](../Rules%20and%20Mechanics/Property%20and%20Facilities.md#u17-20--property-acquisition) | Owner approved; individual source classifications retained |
| U17-21 | [Starting accommodation](../Rules%20and%20Mechanics/Property%20and%20Facilities.md#u17-21--starting-accommodation) | Owner approved; individual source classifications retained |
| U17-22 | [Abandonment and disputed ownership](../Rules%20and%20Mechanics/Property%20and%20Facilities.md#u17-22--abandonment-and-disputed-ownership) | Owner approved; individual source classifications retained |
| U17-23 | [Property condition](../Rules%20and%20Mechanics/Property%20and%20Facilities.md#u17-23--property-condition) | Owner approved; individual source classifications retained |
| U17-24 | [Maintenance](../Rules%20and%20Mechanics/Property%20and%20Facilities.md#u17-24--maintenance) | Owner approved; individual source classifications retained |
| U17-25 | [Property repair and restoration](../Rules%20and%20Mechanics/Property%20and%20Facilities.md#u17-25--property-repair-and-restoration) | Owner approved; individual source classifications retained |
| U17-26 | [Property economics](../Rules%20and%20Mechanics/Property%20and%20Facilities.md#u17-26--property-economics) | Owner approved; individual source classifications retained |
| U17-27 | [Facility functions](../Rules%20and%20Mechanics/Property%20and%20Facilities.md#u17-27--facility-functions) | Owner approved; individual source classifications retained |
| U17-28 | [Utilities](../Rules%20and%20Mechanics/Property%20and%20Facilities.md#u17-28--utilities) | Owner approved; individual source classifications retained |
| U17-29 | [Detailed facility capacity](../Rules%20and%20Mechanics/Property%20and%20Facilities.md#u17-29--detailed-facility-capacity) | Owner approved; individual source classifications retained |
| U17-30 | [Economic demand](../Rules%20and%20Mechanics/Property%20and%20Facilities.md#u17-30--economic-demand) | Owner approved; individual source classifications retained |
| U17-31 | [Complexity levels](../Rules%20and%20Mechanics/Optional%20Rules.md#u17-31--complexity-levels) | Owner approved; individual source classifications retained |
| U17-32 | [Cross-system integration](../Rules%20and%20Mechanics/Optional%20Rules.md#u17-32--cross-system-integration) | Owner approved; individual source classifications retained |
| U17-33 | [Documentation corrections](../Rules%20and%20Mechanics/Optional%20Rules.md#u17-33--documentation-corrections) | Owner approved; individual source classifications retained |

**Scope of implementation:** All full U17-01–33 provisions, including the ten-scale and fourteen-facility tables, methods/site/waiting, constructed stage outcome, material/crew/infrastructure procedures, crop and seasonal reference profiles and labor shares, complete household procedure and tenancy, livestock framework, title/access/use and starting arrangements, abandonment, four conditions, optional annual upkeep with backlog and exemptions, building repair, utility states, detailed service units and demand, complexity and cross-system integration. Existing source sections, material forms, conversion tables, operational and valuation records, detailed examples and unresolved findings remain preserved. Historical F28.6 crew/staging, default rework and monthly upkeep text is explicitly retained but superseded. GM reference uses mandatory stages based on adjusted scale.

**Limits:** Approving U17 does not ratify individually Proposed rates, biological figures, quantitative service capacities/densities/staffing, detailed F20D overall model, claim ladder or other explicitly provisional processes as final, or establish new setting-specific magic/technology, wages, mortgages, currency, crop/species or facility data. Human playtest/calibration, historical archive and structured-data parity are not certified. U01–U17 are approved; U18–U21 and E01–E18 remain pending.

## U16 approval and complete owning-document implementation — 2026-12-20

Jay approved all 26 decisions in **U16 — Crafting and Manufacturing** in the follow-up conversation: “i approve document it in whole not summaries”. The complete original proposal (source text lines 9124–9755), including all twelve substantive sections, examples, formula, tables and approval-status restrictions, is now preserved in [Crafting.md](../Rules%20and%20Mechanics/Crafting.md). U16-09 is also implemented in the [Inventory Rules equipment-quality section](../Rules%20and%20Mechanics/Inventory%20Rules.md#7-equipment-quality), preserving the superseded U12 wording with a clear status marker. Earlier recovery status entries below are historical; U16 is no longer pending. At U16 approval, U01–U16 were owner-approved and U17–U21 remained unapproved; see the subsequent U17 approval above.

| ID | Owner-approved decision (original wording) |
| --- | --- |
| U16-01 | Retain the universal crafting project framework. |
| U16-02 | Preserve all seventeen existing crafting disciplines. |
| U16-03 | Support expandable game-specific disciplines. |
| U16-04 | Retain routine, important and major project resolution. |
| U16-05 | Retain canonical D100 roll-under crafting. |
| U16-06 | Retain the four approved workmanship classifications. |
| U16-07 | Retain existing workmanship thresholds. |
| U16-08 | Retain competency-based quality eligibility. |
| U16-09 | Reconcile U12 terminology with authoritative crafting rules. |
| U16-10 | Establish standardized recipe records. |
| U16-11 | Retain labor and elapsed-time distinctions. |
| U16-12 | Retain facility capacity and concurrent labor restrictions. |
| U16-13 | Retain equipment maintenance and repair procedures. |
| U16-14 | Retain salvage and material recovery procedures. |
| U16-15 | Preserve durability and repairability proposal classifications. |
| U16-16 | Retain material processing and production chains. |
| U16-17 | Maintain one authoritative inventory ledger. |
| U16-18 | Support alchemical crafting. |
| U16-19 | Support enchantment and magical artifact creation. |
| U16-20 | Support advanced technological manufacturing. |
| U16-21 | Retain commercial crafting and supplier contracts. |
| U16-22 | Support all six complexity configurations. |
| U16-23 | Preserve existing material, tool and recipe records. |
| U16-24 | Preserve source values and approval classifications. |
| U16-25 | Require explicit calibration of new crafting mechanics. |
| U16-26 | Maintain Theater of the Mind and tabletop independence. |

All 26 decisions are approved. Existing November 30 workmanship calibration is preserved, including human playtesting requirements. The 17 discipline definitions, 85 materials, 50 proposed recipes, and equipment/tool crosswalks retain their original status and require separate structured-data reconciliation; no proposed data or future genre module is promoted into operational canon. See [Phase 1 Source Recovery](Phase%201%20Source%20Recovery.md) for source coverage and scope.

The following earlier U01–U15 recovery and approval records remain intact for provenance.


## Recovery from supplied original discussion — 20 December 2026

The full textual design provisions for the fifteen owner-approved packages have been restored directly in the owning rules. See [Phase 1 Source Recovery](Phase%201%20Source%20Recovery.md) for exact source spans, approvals, owning-document paths and unresolved source limitations. Previous status entries below are retained as historical progress records; do not interpret earlier “pending documentation” as absence of the newly restored material. This recovery is not a certification of final mechanical integration, graphical source completeness, or playtesting. U16 remains unapproved and on hold.

- U01: [Game Foundations](../Rules%20and%20Mechanics/Game%20Foundations.md) (owner approval: source line 1187).
- U02: [Attributes](../Rules%20and%20Mechanics/Attributes.md) (owner approval: source line 1480).
- U03: [Resolution](../Rules%20and%20Mechanics/Resolution.md) (owner approval: source line 1782).
- U04: [Character Creation](../Rules%20and%20Mechanics/Character%20Creation.md) (owner approval: source line 2192).
- U05: [Skills](../Rules%20and%20Mechanics/Skills.md) · [Competencies](../Rules%20and%20Mechanics/Competencies.md) · [Occupations](../Rules%20and%20Mechanics/Occupations.md) (owner approval: source line 3143).
- U06: [Advancement and Training](../Rules%20and%20Mechanics/Advancement%20and%20Training.md) (owner approval: source line 3631).
- U07: [Time and Actions](../Rules%20and%20Mechanics/Time%20and%20Actions.md) (owner approval: source line 4155).
- U08: [Combat](../Rules%20and%20Mechanics/Combat.md) (owner approval: source line 4658).
- U09: [Injuries and Recovery](../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md) · [Disease](../Rules%20and%20Mechanics/Disease.md) (owner approval: source line 5262).
- U10: [Psychology](../Rules%20and%20Mechanics/Psychology.md) (owner approval: source line 5758).
- U11: [Investigation](../Rules%20and%20Mechanics/Investigation.md) · [Social Interaction](../Rules%20and%20Mechanics/Social%20Interaction.md) (owner approval: source line 6388).
- U12: [Inventory Rules](../Rules%20and%20Mechanics/Inventory%20Rules.md) (owner approval: source line 7057).
- U13: [Economics and Trade](../Rules%20and%20Mechanics/Economics%20and%20Trade.md) (owner approval: source line 7694).
- U14: [Travel and Environment](../Rules%20and%20Mechanics/Travel%20and%20Environment.md) (owner approval: source line 8353).
- U15: [Survival](../Rules%20and%20Mechanics/Survival.md) (owner approval: source line 9117).


Recorded 2026-12-20 from Jay's explicit approvals in the Foundation design conversation. Scope: Cindrix TTRPG Foundation only. All U01–U15 packages are owner-approved design direction; universal application sections committed in 19 owning rules files; full integration and substantive verification remain pending. This register is a consolidated decision record, not a verbatim transcript or replacement rules authority. Existing approved rules, source data, historical records, provisional classifications and playtest requirements must be preserved. New module provisions authorize development, not unreviewed numerical rules.

## Binding cross-package correction

Theater of the Mind is the universal gameplay standard. No hex grids, square grids, grid-based resolution, or tactical map/miniature/token requirements. Geographic maps and location illustrations are informational only. Apply this to U01, U07, U08 and U14; supersedes earlier U14-20 mapping-format proposal. No Codex or model switching without owner instruction. Implement and verify each approved package before proceeding; no changes to Blackbox.

## U01 — Game Identity and Design Principles

Owner approved; universal application documented in owning rules; full integration and substantive verification pending.

- U01-01: Universal identity.
- U01-02: tabletop independence.
- U01-03: D100/D20.
- U01-04: seven attributes.
- U01-05: skill-based development.
- U01-06: class/subclass/specialization/occupation/classless support.
- U01-07: modular mechanics.
- U01-08: six complexity configurations.
- U01-09: genre independence.
- U01-10: player agency.
- U01-11: GM authority.
- U01-12: persistent worlds.
- U01-13: accessibility.
- U01-14: homebrew.
- U01-15: single authority.
- U01-16: independent games.
- U01-17: independent worldbuilding.
- U01-18: configurable realism.
- U01-19: version stability.
- U01-20: controlled development.

**Concordance of U01 decisions to current identifiers and locations (CF-302, owner direction 2.1).** The decision identifiers above are original; the owning file [Game Foundations](../Rules%20and%20Mechanics/Game%20Foundations.md) lists the same twenty principles as FP-01 to FP-20 in its section 1 table, in the same order and with the same subjects (Phase 1 Source Recovery: "FP-01 to 20 are the twenty U01 principles"). Both identifiers stay valid. The FP table's column heading was "Proposed direction"; U01 is owner approved, and the controlling approval record, not the column name, determines status (the (P) convention, CF-301).

| U01 decision | Subject (as listed above) | Current identifier | Primary location | Supporting locations (topic match, not identifier evidence) |
|---|---|---|---|---|
| U01-01 | Universal identity | FP-01 | Game Foundations section 1 | Section 2 boundaries; F01.01 |
| U01-02 | Tabletop independence | FP-02 | Game Foundations section 1 | F01.03 |
| U01-03 | D100 and D20 | FP-03 | Game Foundations section 1 | Resolution |
| U01-04 | Seven attributes | FP-04 | Game Foundations section 1 | Attributes |
| U01-05 | Skill-based development | FP-05 | Game Foundations section 1 | Skills; Advancement and Training |
| U01-06 | Class, occupation, classless | FP-06 | Game Foundations section 1 | F01.04; Classes and Specializations |
| U01-07 | Modular mechanics | FP-07 | Game Foundations section 1 | F01.05, F01.06; Optional Rules |
| U01-08 | Six complexity configurations | FP-08 | Game Foundations section 1 | Optional Rules presets |
| U01-09 | Genre independence | FP-09 | Game Foundations section 1 | F01.05 |
| U01-10 | Player agency | FP-10 | Game Foundations section 1 | Gamemaster and Player Authority |
| U01-11 | GM authority | FP-11 | Game Foundations section 1 | Gamemaster and Player Authority |
| U01-12 | Persistent worlds | FP-12 | Game Foundations section 1 | World Simulation |
| U01-13 | Accessibility | FP-13 | Game Foundations section 1 | F01.08 |
| U01-14 | Homebrew | FP-14 | Game Foundations section 1 | F01.09 |
| U01-15 | Single authority | FP-15 | Game Foundations section 1 | Canon Register (one owner per subject) |
| U01-16 | Independent games | FP-16 | Game Foundations section 1 | Section 2 boundaries |
| U01-17 | Independent worldbuilding | FP-17 | Game Foundations section 1 | Section 2 boundaries |
| U01-18 | Configurable realism | FP-18 | Game Foundations section 1 | Optional Rules |
| U01-19 | Version stability | FP-19 | Game Foundations section 1 | F01.10 |
| U01-20 | Controlled development | FP-20 | Game Foundations section 1 | Section 3 (existing Blackbox material); section 5 |

## U02 — Attributes and Derived Statistics

Owner approved; universal application documented in owning rules; full integration and substantive verification pending.

- U02-01: Seven attributes.
- U02-02: three generation methods.
- U02-03: existing numerical defaults.
- U02-04: primary creation award generalized.
- U02-05: derived formulas retained.
- U02-06: explicit physiological exceptions.
- U02-07: species life stages.
- U02-08: Base/Modifier distinction.
- U02-09: natural ceiling 100.
- U02-10: Luck separate.

## U03 — Dice, Resolution and Difficulty

Owner approved; universal application documented in owning rules; full integration and substantive verification pending.

- U03-01: D100/D20.
- U03-02: success degrees.
- U03-03: difficulty.
- U03-04: checks.
- U03-05: opposed checks and assistance.
- U03-06: retries and push.
- U03-07: extended and combined checks.
- U03-08: chance and circumstances.
- U03-09: modifiers and complexity penalties.
- U03-10: shared engine unless approved exception.
- U03-11: neutral examples.
- U03-12: Condition Rating retired.

## U04 — Character Creation

Owner approved; universal application documented in owning rules; full integration and substantive verification pending.

- U04-01: Configurable creation sequence.
- U04-02: optional species and culture.
- U04-03: class/occupation/classless/hybrid pathways.
- U04-04: shared advancement.
- U04-05: existing attribute defaults.
- U04-06: background and personal allocations.
- U04-07: competency budgets configurable.
- U04-08: optional abilities and qualifications.
- U04-09: dossier.
- U04-10: setting-specific resources.
- U04-11: ownership distinctions.
- U04-12: validation.
- U04-13: version and exception records.

**U04 identifier collision and qualified identifiers (CF-302, owner direction 2.2).** The list above was recorded as a summary reconstruction; the table "Decisions requiring approval" in [Character Creation](../Rules%20and%20Mechanics/Character%20Creation.md) (section 7) uses the same identifiers U04-01 to U04-13 for differently ordered decisions. Both records are kept and neither is renumbered. **Qualified identifiers:** an identifier from this register is cited as `U04-nn[AR]` (Approval Register) and one from the Character Creation table as `U04-nn[CC]`. An unqualified `U04-nn` in an existing reference keeps the meaning of the file in which it appears (in Character Creation, `[CC]`; in this register, `[AR]`). The topic concordance below matches subjects only and is a reading aid, not a claim that the two lists are the same decisions.

| Register `[AR]` subject | Closest Character Creation `[CC]` entry (topic match) |
|---|---|
| U04-01[AR] Configurable creation sequence | U04-01[CC] Eighteen-stage creation framework |
| U04-02[AR] Optional species and culture | U04-06[CC] Optional species, ancestry, culture and origin modules |
| U04-03[AR] Class, occupation, classless, hybrid pathways | U04-02[CC] Class-based, occupation-based, classless and hybrid configurations |
| U04-04[AR] Shared advancement | U04-03[CC] Skill-based and training-based advancement across configurations |
| U04-05[AR] Existing attribute defaults | U04-04[CC] Existing numerical creation budgets as configurable defaults |
| U04-06[AR] Background and personal allocations | U04-05[CC] Primary and secondary background allocations |
| U04-07[AR] Competency budgets configurable | U04-04[CC] (budgets as configurable defaults) |
| U04-08[AR] Optional abilities and qualifications | U04-07[CC] Optional classes, subclasses, talents and abilities |
| U04-09[AR] Dossier | U04-08[CC] Universal narrative character dossier |
| U04-10[AR] Setting-specific resources | U04-09[CC] Starting resources and equipment allocation; U04-12[CC] historical archive |
| U04-11[AR] Ownership distinctions | No exact topic match in the CC table (covered in the ownership rules of Inventory Rules) |
| U04-12[AR] Validation | U04-10[CC] Character validation and dependency management |
| U04-13[AR] Version and exception records | U04-11[CC] Ruleset version and authorized exception recording |
| (no AR entry) | U04-13[CC] Overlapping grants without unauthorized stacking |

## U05 — Skills, Competencies and Occupations

Owner approved; universal application documented in owning rules; full integration and substantive verification pending.

- U05-01: Retain 30 skills.
- U05-02: selectable expandable catalogues.
- U05-03: formulas and attributes. Historical approval preserved; CF-308 (BAL-01 to BAL-03) supersedes exactly three default attribute assignments, while retaining the formulas and all other assignments.
- U05-04: competency levels and complexity.
- U05-05: bonuses costs prerequisites.
- U05-06: retain 550 competencies.
- U05-07: applicability classification.
- U05-08: training and assessment.
- U05-09: occupation framework.
- U05-10: retain 352 occupations.
- U05-11: expandable families.
- U05-12: classes distinct.
- U05-13: templates.
- U05-14: preserve IDs sources statuses.
- U05-15: open learning equivalency nonstacking.
- U05-16: distinguish skills competencies class abilities.
- U05-17: structured class pathways.
- U05-18: balanced class/occupation coexistence.
- U05-19: class ability eligibility without general skill locks.
- U05-20: classless without substitute class.

## U06 — Advancement and Training

Owner approved; universal application documented in owning rules; full integration and substantive verification pending.

- U06-01: Skill advancement.
- U06-02: attribute advancement.
- U06-03: competency training.
- U06-04: multipliers.
- U06-05: prerequisites assessment equivalency.
- U06-06: CDR and capacity.
- U06-07: no mandatory XP or levels.
- U06-08: class ability acquisition.
- U06-09: supernatural and technology training.
- U06-10: competency unlocks.
- U06-11: career/class evolution.
- U06-12: adaptation.
- U06-13: ledgers and downtime.
- U06-14: no duplicate credit.
- U06-15: preserve defaults status history.

## U07 — Time and Action Economy

Owner approved; universal application documented in owning rules; full integration and substantive verification pending.

- U07-01: One clock.
- U07-02: setting calendars.
- U07-03: six-second rounds.
- U07-04: action budget.
- U07-05: initiative.
- U07-06: baseline movement.
- U07-07: species movement.
- U07-08: standard action library.
- U07-09: magic and supernatural actions.
- U07-10: mounted vehicle technology actions.
- U07-11: concurrency and interruptions.
- U07-12: downtime training.
- U07-13: six configurations.
- U07-14: printable records.
- U07-15: preserve numbers and status.
- U07-16: authorized balanced exceptions.

## U08 — Combat and Defense

Owner approved; universal application documented in owning rules; full integration and substantive verification pending.

- U08-01: D100 combat.
- U08-02: opposed defense.
- U08-03: D20 harm.
- U08-04: four harm profiles.
- U08-05: success bonuses.
- U08-06: armor limits.
- U08-07: standardized equipment records.
- U08-08: harm types.
- U08-09: conditions.
- U08-10: area effects.
- U08-11: grappling restraint chase.
- U08-12: natural attacks.
- U08-13: magic.
- U08-14: technology.
- U08-15: mounted vehicle mass combat.
- U08-16: nonlethal outcomes.
- U08-17: preserve records values statuses.
- U08-18: balance exceptions.

## U09 — Injury, Recovery and Disease

Owner approved; universal application documented in owning rules; full integration and substantive verification pending.

- U09-01: HP.
- U09-02: injury severity.
- U09-03: incapacitation deterioration.
- U09-04: mortality options.
- U09-05: natural recovery.
- U09-06: stamina.
- U09-07: treatment framework.
- U09-08: distinct treatment outcomes.
- U09-09: species exceptions.
- U09-10: poison toxin exposure.
- U09-11: twelve disease profiles.
- U09-12: affliction records.
- U09-13: supernatural technological afflictions.
- U09-14: optional lingering injuries.
- U09-15: prosthetics regeneration.
- U09-16: optional resurrection restoration.
- U09-17: GM classifications.
- U09-18: numerical defaults statuses.
- U09-19: balance exceptions.

## U10 — Psychology, Stress and Fear

Owner approved; universal application documented in owning rules; full integration and substantive verification pending.

- U10-01: Independent health stamina stress.
- U10-02: stress 0–100.
- U10-03: resilience.
- U10-04: pressure intensities.
- U10-05: D100 WIL.
- U10-06: bands penalties.
- U10-07: recovery.
- U10-08: agency consent.
- U10-09: persistent conditions.
- U10-10: optional dependence.
- U10-11: genre pressure.
- U10-12: supernatural fear.
- U10-13: distinguish corruption.
- U10-14: psychic afflictions.
- U10-15: setting recovery.
- U10-16: no duplicate penalties.
- U10-17: no mandatory sanity pool.
- U10-18: six configurations.
- U10-19: preserve defaults sources statuses.

## U11 — Investigation and Social Interaction

Owner approved; universal application documented in owning rules; full integration and substantive verification pending.

- U11-01: Investigation evidence.
- U11-02: independent clue routes.
- U11-03: truth evidence interpretation.
- U11-04: security grades.
- U11-05: alert states.
- U11-06: optional operations.
- U11-07: magical barriers.
- U11-08: D100 social.
- U11-09: standing −10 to +10.
- U11-10: separate reputation trust relationships.
- U11-11: authority rank.
- U11-12: distinguish class occupation rank authority.
- U11-13: legal stages.
- U11-14: setting laws.
- U11-15: severity clocks.
- U11-16: recognition.
- U11-17: negotiation corruption.
- U11-18: questioning disguise fictional records.
- U11-19: magical investigation influence.
- U11-20: agency consent.
- U11-21: abstract security GM classifications.
- U11-22: preserve defaults statuses.

## U12 — Inventory and Equipment

Owner approved; universal application documented in owning rules; full integration and substantive verification pending.

- U12-01: Inventory accounting.
- U12-02: definitions versus inventory.
- U12-03: ownership custody access location.
- U12-04: categories.
- U12-05: records.
- U12-06: STR capacity.
- U12-07: Athletics bonus.
- U12-08: encumbrance.
- U12-09: movement thresholds.
- U12-10: species exceptions.
- U12-11: condition maintenance.
- U12-12: quality.
- U12-13: distinct quality condition rarity magic.
- U12-14: availability.
- U12-15: historical applicability.
- U12-16: technology region.
- U12-17: magic equipment.
- U12-18: advanced technology.
- U12-19: shared inventory conservation.
- U12-20: six configurations.
- U12-21: food energy versus mass.
- U12-22: preserve catalogue sources statuses.
- U12-23: balance exceptions.

## U13 — Economics and Trade

Owner approved; universal application documented in owning rules; full integration and substantive verification pending.

- U13-01: Transactions.
- U13-02: currencies.
- U13-03: barter services.
- U13-04: value price availability stock.
- U13-05: scarcity configurations.
- U13-06: market calibration.
- U13-07: game-specific starting wealth.
- U13-08: no duplicate wealth.
- U13-09: employment.
- U13-10: lifestyles.
- U13-11: income expense accounting.
- U13-12: accounting intervals.
- U13-13: competency labor.
- U13-14: separate costs.
- U13-15: banking.
- U13-16: credit debt finance.
- U13-17: resale.
- U13-18: businesses.
- U13-19: regional trade.
- U13-20: production settlement integration.
- U13-21: optional Means 0–6.
- U13-22: six configurations.
- U13-23: preserve economic values configurations.
- U13-24: GM classifications statuses.
- U13-25: calibrate economies.

## U14 — Travel and Exploration

Owner approved; universal application documented in owning rules; full integration and substantive verification pending.

- U14-01: Route segments.
- U14-02: distance speed time.
- U14-03: encounter versus travel.
- U14-04: foot calibration.
- U14-05: terrain weather.
- U14-06: paces.
- U14-07: stamina.
- U14-08: burden.
- U14-09: fractional accounting.
- U14-10: animal profiles.
- U14-11: horses-only setting restriction.
- U14-12: additional mounts.
- U14-13: vehicles.
- U14-14: naval aerial space.
- U14-15: magical dimensional.
- U14-16: transport records.
- U14-17: exploration activities.
- U14-18: structured locations.
- U14-19: geography versus knowledge.
- U14-20: Theater of the Mind only, no hex or square grids or tactical maps required or used for resolution.
- U14-21: extended exploration.
- U14-22: survival inventory time integration.
- U14-23: six configurations.
- U14-24: preserve values statuses.
- U14-25: calibrate transport.

## U15 — Survival and Environmental Hazards

Owner approved; universal application documented in owning rules; full integration and substantive verification pending.

- U15-01: Retain universal resource accounting.
- U15-02: Retain existing resource classifications.
- U15-03: Support supernatural resource classifications.
- U15-04: Retain abstract food and water rations.
- U15-05: Preserve existing ration conversion values.
- U15-06: Retain days-of-supply tracking.
- U15-07: Maintain one authoritative inventory ledger.
- U15-08: Retain existing deprivation thresholds.
- U15-09: Retain shortage stamina and recovery mechanics.
- U15-10: Preserve fractional and whole-day accounting procedures.
- U15-11: Retain existing environmental hazard mechanics.
- U15-12: Establish expandable hazard classifications.
- U15-13: Establish standardized hazard records.
- U15-14: Retain contextual shelter and protection.
- U15-15: Retain skill-based resource acquisition.
- U15-16: Retain sanitation and contamination mechanics.
- U15-17: Integrate disease injury and exposure systems.
- U15-18: Retain sustainable resource production accounting.
- U15-19: Support species-specific survival requirements.
- U15-20: Support supernatural environmental hazards.
- U15-21: Support magical and technological resource production.
- U15-22: Support all six complexity configurations.
- U15-23: Make survival tracking requirements setting-specific.
- U15-24: Preserve existing values source records and approval classifications.
- U15-25: Require explicit calibration of new survival mechanics.
- U15-26: Require Theater of the Mind for environmental adjudication.

Retain human reference one food and one water ration daily; 2,000 kcal food conversion and provisional one US quart water planning convention; water thresholds 2/3/5, food 4/7/21; five stamina per unmet category daily; Standard half ration counts supplied; four fully supplied days remove one counted day; fractional accounting in Advanced/Simulation. No automatic HP loss or mortality clock. Preserve source-specific subsistence decisions and deferred proposals. Full source and GM deprivation verification pending.

## Remaining work

**Current update (2026-12-24):** U01–U19 are approved and documented (U18 under CF-056, U19 under CF-061 to CF-066, formally accepted under CF-067). U20 is approved and implemented under CF-068 to CF-076 and formally accepted under CF-077. U21 is approved and implemented under CF-079 to CF-102 and formally accepted and closed under CF-103. The U-series packages are complete, 21 of 21 (CF-104). E01–E18 remain pending. The original pre-U16 remaining-work entry is retained below solely as a historical status record.

U16–U21 not approved in this sequence. Detailed source reconciliation and implementation verification required. U01 and U04 decision numbering in this consolidated record is a summary reconstruction; consult original approval conversation before implementation. U06 complexity 6/5 training-hour inversion remains flagged, not silently corrected. Preserve all source-specific defaults and unresolved items.

## Documentation implementation record

- 67a70400ed54330e3e0c88570ded34b107ada992: Document U15 universal application in Survival.md
- 3f9b3ffcdf19dcfa19e695fda027f0526f34fff5: Document U14 universal application in Travel and Environment.md
- fcf0d8489e772749114ca91b29aa3ba95d66fcea: Document U13 universal application in Economics and Trade.md
- 82e30b69aac26c02f4cdeca995e6670223e8ac5f: Document U12 universal application in Inventory Rules.md
- 35cde36b860ef4d27ee0c0fddebea7175c7617ad: Document U11 universal application in Social Interaction.md
- aa52f12503817ecbc259eda000e8142dce6f4b47: Document U11 universal application in Investigation.md
- 99934fda2fe4170248e5e17fb41d43b5832bac12: Document U10 universal application in Psychology.md
- 218f6286c3f50534c2af523ca18327df26c1284f: Document U09 universal application in Disease.md
- d9485d296c173e8d36a0d8b3b9574f1a2f620048: Document U09 universal application in Injuries and Recovery.md
- 3e06c572e753e5999e44b28a37e11fcf808ffc94: Document U08 universal application in Combat.md
- 08baeadf041641a23f9947792d771f8dc12c7f95: Document U07 universal application in Time and Actions.md
- 5bcb2da850fc2aa3df257e7df7827e83e2bd0f0d: Document U06 universal application in Advancement and Training.md
- 2d1f2f5a74b21240d45dcd275c7b96e173f71db2: Document U05 universal application in Occupations.md
- ba88bdbb0a6cc07be9aec6feec2888f3bb3d53ba: Document U05 universal application in Competencies.md
- bda11a1776779375e2c33ef102b0c22025fe2713: Document U05 universal application in Skills.md
- 78ddb4dd72071bf5fd2ab440887f460fb7820c72: Document U04 universal application
- 40a984e786840ba4f7d4bda38529762486e38a8c: Document U03 universal application
- 6aa80bbffa0510fe729d066d4987f30f9b12443b: Document U01 universal application
- c37d0997f1440186e3cfcbbc6959cf9a4772967d: Document U02 approved universal application in Attributes.md

Mandatory workflow: approval register and substantive owning-document updates are both required before advancing. Existing source text retained by additive edits. Full source parity, detailed integration, GM/reference synchronization and playtest validation are not certified.
