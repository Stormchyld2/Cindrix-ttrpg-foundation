# Master Register

Chronological index of substantive changes. Specialist registers own detailed decisions, requirements and evidence. Use stable identifiers and relative links. Append corrections or supersessions; do not silently rewrite history. Routine specialist updates need not be duplicated. Record approval, implementation and verification separately.

| ID | Date | Phase | Summary | Status | Commit | Supporting references |
|---|---|---|---|---|---|---|
| MR-0001 | 2026-12-13 | Template development | Owner approved TF-001–TF-023, including tabletop-only scope and nonduplicative register references | Approved | — | [Decision Register](DECISION-REGISTER.md) |
| MR-0002 | 2026-12-13 | Template development | AGENTS.md scope, lifecycle and register reconciliation | Implemented | df4294ac79f80fc91b230a06352373c5f1cfe1a3 | [AGENTS.md](../AGENTS.md) |
| MR-0003 | 2026-12-13 | Template development | Lifecycle and decision baseline established | Implemented | 108759ae567117ac928de2a45495d1805afb2fe4 | [Decision Register](DECISION-REGISTER.md), [Lifecycle](../Governance/DEVELOPMENT-LIFECYCLE.md) |
| MR-0004 | 2026-12-13 | Template development | Governance documents and permanent directories established | Implemented | ced4c40d57ca6104ded9a2879a3a259e6203b404 | [Repository Standards](../Governance/REPOSITORY-STANDARDS.md) |
| MR-0005 | 2026-12-13 | Template development | Specialist records established | Implemented | 088aa5455878b658d05b8d5c27d26a8808c50771 | [Development index](README.md) |
| MR-0006 | 2026-12-13 | Template development | Sixteen reusable templates established | Implemented | cc397339868fff284a9d4b8a9a9ce7ea9811a082 | [Templates](../Templates/README.md) |
| MR-0007 | 2026-12-13 | Template development | Operational initialization, navigation and acceptance checklist established | Implemented | 1fea792526f1aa29fb6d2795bbac1b40785a5656 | [Initialization](../Governance/PROJECT-INITIALIZATION.md), [Acceptance checklist](../Validation/TEMPLATE-ACCEPTANCE-CHECKLIST.md) |
| MR-0008 | 2026-12-13 | Template development | Acceptance corrections and bounded desk verification | Verified | 4056b06aeaa149108c7786423a0a8eb32c33bf56 | [Acceptance report](../Validation/TEMPLATE-ACCEPTANCE-REPORT.md), [Issue Register](ISSUE-REGISTER.md) |
| MR-0009 | 2026-12-13 | Template development | FAT-001: restore approved TF-010 stage definitions and evidence mapping | Implemented | — | [Issue Register](ISSUE-REGISTER.md) |

## TF-010 approved seven-stage implementation sequence

Recovered from the owner-approved design sequence and confirmed for recording by the owner's FAT-001 correction instruction. This is the template construction sequence, not the six-phase game development lifecycle. The mapping records actual implementation evidence, including overlapping batches; it does not retroactively assert strictly serial execution.

| Stage | Approved activity | Implementation evidence |
|---|---|---|
| 1 | Governance reconciliation | MR-0002; AGENTS.md df4294ac79f80fc91b230a06352373c5f1cfe1a3 |
| 2 | Repository architecture | MR-0004; permanent directory baseline ced4c40d57ca6104ded9a2879a3a259e6203b404; [Repository Standards](../Governance/REPOSITORY-STANDARDS.md) |
| 3 | Controlling governance documents | MR-0003–0004; lifecycle 2611cad19b925ce8953b784fe546bb41315233fd; governance batch through 1069c89; [root governance index](../README.md) |
| 4 | Development records | MR-0001, MR-0003, MR-0005; specialist record baseline 088aa5455878b658d05b8d5c27d26a8808c50771; [record index](README.md) |
| 5 | Reusable document templates | MR-0006; sixteen templates cc397339868fff284a9d4b8a9a9ce7ea9811a082; [template index](../Templates/README.md) |
| 6 | Validation framework | MR-0007; audit protocol 4df141e; acceptance checklist 1fea792526f1aa29fb6d2795bbac1b40785a5656; [checklist](../Validation/TEMPLATE-ACCEPTANCE-CHECKLIST.md) |
| 7 | Final acceptance audit | MR-0008; desk acceptance 4056b06aeaa149108c7786423a0a8eb32c33bf56; independent practical test of 222c844e2ff4982297224a02d65ef7754e61d2c7 identified FAT-001; [acceptance report](../Validation/TEMPLATE-ACCEPTANCE-REPORT.md); independent targeted reverification passed at 9956584f3edf44a69e1d4964a5da7f4d3d4674f5 |

## MR-0010 — owner acceptance and closure

2026-12-13: owner explicitly approved version 1.0. Verified baseline 9956584f3edf44a69e1d4964a5da7f4d3d4674f5. All 23 packages and ten practical tests passed; FAT-001 and earlier findings closed. [Final acceptance evidence](../Validation/TEMPLATE-ACCEPTANCE-REPORT.md). No further development authorized absent specific evidence or new owner assignment.
