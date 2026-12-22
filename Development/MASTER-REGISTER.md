# Master Register

Chronological index of substantive changes. Specialist registers own detailed decisions, requirements and evidence. Use stable identifiers and relative links. Append corrections or supersessions; do not silently rewrite history. Routine specialist updates need not be duplicated. Record approval, implementation and verification separately.

Identifiers use the CM-#### series. The inherited template-maintenance entries MR-0001 to MR-0010 are preserved only in the [archived Master Register](../Archive/Template%20History/ttrpg-foundations%20v1.0/Source%20Snapshot/Development/MASTER-REGISTER.md); they are not Cindrix milestones.

## Reconstructed milestones (CM-0001 to CM-0008)

**These entries were reconstructed on 2026-12-22 from Git commit history and the existing Phase 1 records. They are not contemporaneous records.** Dates are commit dates. No approval evidence is created or backdated by this reconstruction: where an owner approval is cited, its authoritative record is the Phase 1 Owner Approval Register. The commit author field and any statements not stated in a commit message or Phase 1 record are not asserted.

| ID | Date | Phase | Summary | Status | Commit | Supporting references |
|---|---|---|---|---|---|---|
| CM-0001 | 2026-12-16 | Foundation creation | Repository initialized; rules files, GM and pregenerated character reference material copied from Blackbox-Protocol-Tabletop revision 83ab535 ("29 files preserved verbatim"; inventory catalogues deliberately excluded); pregenerated characters separated into individual files | Implemented (reconstructed); baseline authorization unresolved | 1abd82525a436cdefbd8f2edf95a6b864a0c1b6c, 7e0d4a483baf262593cee45c66691875b79c56ff, dd729b14a5635cfe50e37064db798c62e7b8c699, 53eedd22613b97e6e8686d0c9119aee127c52117 | [Extraction Register](EXTRACTION-REGISTER.md) EX-001 |
| CM-0002 | 2026-12-18 | Synchronization | Synchronizations of approved universal mechanics: Package 1 (cites tabletop OD-29), Package 2 (tabletop OD-30), Package 3 working procedures, OD-32 functional coverage | Implemented (reconstructed) | 696030355e735f897f65cefc0066eb7c68940b45, 7cd83921820914b3700ae44ddcd0c30f716c4784, b314b7e854c7cdcc5a836114c49277c01e67dcd5, d91b28933889406678b00299f2abb71864265a88 | [Extraction Register](EXTRACTION-REGISTER.md) EX-002 to EX-005 |
| CM-0003 | 2026-12-20 | Phase 1 | Owner approvals U01 to U14 and the Theater of the Mind directive recorded | Approved (record of the owner's approval); reconstructed entry | cf943c17f71110bbb101767294b236ca0f36c862 | [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md) |
| CM-0004 | 2026-12-20 | Phase 1 | Owner approval of U15 survival and environmental hazards recorded | Approved; reconstructed entry | d3142330f629727cfc0aff219c970a073bae7323 | [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md) |
| CM-0005 | 2026-12-20 | Phase 1 | Universal application of U01 to U15 documented in the owning rules; binding complete-documentation governance established; reconstructed provisions reconciled with existing rule authority; GM reference scope aligned | Implemented (reconstructed); full integration and verification not certified | 6aa80bbffa0510fe729d066d4987f30f9b12443b through f9d132d4614ec44a4c14b194b7bdcff00b0a6e09 (commit series; see Git history); binding documentation governance af55870c515e684cd20fb7b9ab2883a9c24376a9 | [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md) |
| CM-0006 | 2026-12-20 | Phase 1 | Full owner-approved U01 to U15 design provisions restored from the supplied discussion text | Implemented (reconstructed) | 4e0729426bec64a861892cd4586263080c46a8e9 | [Phase 1 Source Recovery](Phase%201%20Source%20Recovery.md) |
| CM-0007 | 2026-12-20 | Phase 1 | U16 crafting and manufacturing approved and documented | Approved; Implemented (reconstructed) | 706403eaa40cd6ee688f687c09773bec9683921c | [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md) |
| CM-0008 | 2026-12-20 | Phase 1 | U17 construction, agriculture, property and facilities approved and implemented | Approved; Implemented (reconstructed) | 7fbe1563263f6580c2113eaae271737b1a54692b | [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md) |

## Contemporaneous entries (2026-12-22)

| ID | Date | Phase | Summary | Status | Commit | Supporting references |
|---|---|---|---|---|---|---|
| CM-0009 | 2026-12-22 | Organizational integration | Cross-repository assessment of the two foundation repositories delivered for owner review (read-only; no repository change) | Delivered | — | [Assessment](https://claude.ai/artifact/C812yZTUvbncPGr7bN9C1y) |
| CM-0010 | 2026-12-22 | Organizational integration | Organizational template integration plan delivered | Delivered; owner approved decisions D1 to D12 as amended | — | [Plan](https://claude.ai/artifact/Uejfd3phCVgquSJPugzQGL); CF-002 |
| CM-0011 | 2026-12-22 | Organizational integration | Owner authorized the integration implementation and the permanent repository structure | Approved | — | CF-002 to CF-014 in the [Decision Register](DECISION-REGISTER.md) |
| CM-0012 | 2026-12-22 | Organizational integration | Integration implemented in four commits: source import and preservation; governance adaptation and directory structure; development records and templates; architecture and lifecycle documentation | Implemented, pending owner review and merge; verification: self-verification only | Commits 1 and 2: e94df922126540a3606bf42b262847822bc52942, 6f3cb1257a9082744099d24b6518dd6f2778393b; commits 3 and 4 and the merge revision are recorded in the Development Log after the owner's merge | [Change Register](CHANGE-REGISTER.md) CH-0001 to CH-0004 |

Verification status of the integration is recorded in the [verification report](../Validation/Release%20Acceptance/ORGANIZATIONAL-INTEGRATION-VERIFICATION.md).
