# Cindrix TTRPG Foundation

**Build the foundation once. Build each game upon it.**

Cindrix-ttrpg-foundation is the single authoritative reusable tabletop RPG development template for all Cindrix Games tabletop RPG projects. It contains the complete organizational framework and the universal mechanical Foundation. Both are inherited by every derived game.

## Status

| Identifier | Value |
|---|---|
| Inherited organizational framework | v1.0, accepted by the owner 2026-12-13 (ttrpg-foundations baseline 9956584f3edf44a69e1d4964a5da7f4d3d4674f5; source revision a168fa4 imported). [Source manifest](Archive/Template%20History/ttrpg-foundations%20v1.0/SOURCE-MANIFEST.md) |
| Cindrix mechanical Foundation | **v2.1**, the authoritative, mechanically frozen, owner-accepted baseline for all future Cindrix tabletop games (owner-directed versioning decision, 2026-12-26, CF-312). It is the complete Foundation v1.0 (owner-accepted and frozen 2026-12-25, `8128d22`, CF-309 to CF-311 and CL-01 to CL-10) incorporating the owner-accepted optional Chaos-Inspired World Dynamics module, which keeps its own designation v1.1 and remains disabled by default. U01 to U21, E01 to E18 and the supplementary track are complete and owner-accepted. Human playtesting, setting-specific calibration, physical print/readability and human onboarding are assigned to derived games (CF-309, CF-311) and have not been performed; they are not Foundation release blockers. Proposed and Provisional classifications are unchanged. Release history: [Consolidated Closing Checklist (v2.1 section)](Development/Consolidated%20Closing%20Checklist.md#foundation-v21-release-promotion--2026-12-26) |
| Approved ruleset revision date | Recorded in the owning rule documents |
| GitHub template status | Owner-approved official reusable template repository for future Cindrix tabletop games (CF-313). Activation status is recorded in the [Consolidated Closing Checklist (v2.1 section)](Development/Consolidated%20Closing%20Checklist.md#foundation-v21-release-promotion--2026-12-26) |

The organizational integration is not mechanical Foundation acceptance. The original [ttrpg-foundations](https://github.com/Stormchyld2/ttrpg-foundations) repository is the accepted historical source of the framework and is unchanged.

Independently playable paper tabletop RPGs. The Foundation is genre-neutral and tabletop-first; no software is a dependency of the rules.

## Start here
1. Read [AGENTS.md](AGENTS.md).
2. For Foundation development, read the [Development records](Development/README.md) and the [Foundation Development Roadmap](Development/Foundation%20Development%20Roadmap.md).
3. To start a game from this template, follow [Initialization](Governance/PROJECT-INITIALIZATION.md), complete the [Project Definition](Development/PROJECT-DEFINITION.md) and obtain owner approval.
4. Follow the [Development Lifecycle](Governance/DEVELOPMENT-LIFECYCLE.md).
5. Read the [Foundation Integration Guide](Development/Foundation%20Integration%20Guide.md) and consult the [Mechanical Index](Development/MECHANICAL-INDEX.md) before designing or extending any mechanic.

## Using the Foundation to build a game

Inherit the universal core and organizational framework; select optional modules according to the approved game definition. Assess each Mechanical Index entry for applicability and resolve its dependencies. Configure permitted [campaign profiles](Rules%20and%20Mechanics/Campaign%20Profiles.md), [catalogue interfaces](Rules%20and%20Mechanics/Catalogue%20Interfaces.md) and [optional rules](Rules%20and%20Mechanics/Optional%20Rules.md). Do not treat historical setting-specific reference data or proposed values as mandatory universal rules. As of CF-320 (2027-01-01), the current Foundation checkout excludes the separate Blackbox archive; source-game provenance points to its own repositories or the pre-cleanup Git revision. Existing version tags and mechanics are unchanged.

Before developing a game-specific mechanic, identify the gameplay requirement and consult the index: **reuse → configure → extend → propose a universal enhancement → create a genuinely game-specific mechanic**. Stop at the first adequate approach. Record dependencies and permitted configuration; obtain owner approval for substantive changes. The Foundation remains the universal master; derived games must not silently alter it. D100 primary resolution, D20 supporting mechanics, paper independence and Theater of the Mind remain binding.

Record the exact Foundation revision or accepted release version used by each game, separately from the organizational framework version, ruleset revision date and game version. Review dependencies and migration effects before updating. Maintain the index with every approved mechanical addition, change or retirement. The index is a living navigation reference, not a substitute for authoritative rules or evidence. See the Integration Guide for complexity assessments, extension procedures, version updates and verification requirements.

## Governance
- [DEVELOPMENT-GOVERNANCE](Governance/DEVELOPMENT-GOVERNANCE.md)
- [DEVELOPMENT-LIFECYCLE](Governance/DEVELOPMENT-LIFECYCLE.md)
- [REPOSITORY-STANDARDS](Governance/REPOSITORY-STANDARDS.md)
- [CANON-MANAGEMENT](Governance/CANON-MANAGEMENT.md)
- [RULES-DEVELOPMENT-STANDARDS](Governance/RULES-DEVELOPMENT-STANDARDS.md)
- [WORLDBUILDING-STANDARDS](Governance/WORLDBUILDING-STANDARDS.md)
- [DECISION-MANAGEMENT](Governance/DECISION-MANAGEMENT.md)
- [AUDIT-AND-VALIDATION-PROTOCOLS](Governance/AUDIT-AND-VALIDATION-PROTOCOLS.md)
- [PUBLICATION-STANDARDS](Governance/PUBLICATION-STANDARDS.md)
- [PROJECT-INITIALIZATION](Governance/PROJECT-INITIALIZATION.md)
- [TEMPLATE-MAINTENANCE](Governance/TEMPLATE-MAINTENANCE.md)
- [Controlled Extraction Protocols](Controlled%20Extraction%20Protocols.md): internal authorized extraction only.

## Repository directories
- Foundation mechanics: [Rules and Mechanics](Rules%20and%20Mechanics/README.md), [Characters](Characters/README.md), [Game Master](Game%20Master/README.md), [Equipment](Equipment/README.md).
- Setting and play resources (for derived games): [Worldbuilding](Worldbuilding/README.md), [Player Resources](Player%20Resources/README.md), [Adventures](Adventures/README.md).
- Production (for derived games): [Art and Branding](Art%20and%20Branding/README.md), [Publication](Publication/README.md).
- Development framework: [Development](Development/README.md), [Templates](Templates/README.md), [Validation](Validation/README.md).
- History: [Archive](Archive/README.md), including the preserved [ttrpg-foundations v1.0 history](Archive/Template%20History/ttrpg-foundations%20v1.0/README.md).

The subject-ownership rules for each directory are in [Repository Standards](Governance/REPOSITORY-STANDARDS.md).

## Inherited approvals
Approvals inherited from the organizational framework (TF-001 to TF-023) are template-maintenance decisions. They are not Cindrix mechanical approvals; mechanical approvals are recorded in the [Phase 1 Owner Approval Register](Development/Phase%201%20Owner%20Approval%20Register.md). Derived games initialize their own active records and must not mistake inherited approvals for game approvals.
