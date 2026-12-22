# Decision Register

Records explicit owner decisions about this repository and its organization, with stable IDs, scope and implementation references. Approval classification is recorded separately from implementation and verification status. **Approval is not implementation or verification.**

Mechanical Foundation approvals (packages U01 to U17 and their decisions) are **not duplicated here**; their authoritative location is the [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md). Identifier namespaces are defined in [Decision Management](../Governance/DECISION-MANAGEMENT.md#identifier-namespaces-cindrix). Every existing namespace (TF, U, OD, DR, RF, D-P) is preserved and no identifier is reused.

## Cindrix repository and organizational decisions (CF)

All entries below were approved by the owner on 2026-12-22. Evidence of authorization: the owner's implementation directive "Authorized Organizational Integration and Permanent Repository Establishment", 2026-12-22 (project thread), and the owner's earlier messages of the same day recorded in the project thread. CF-015 to CF-018 were approved by the owner's directive "Authorized Pre-Merge Corrections" for pull request #1, 2026-12-22 (project thread). CF-019 was approved in the owner's merge approval for pull request #1, 2026-12-22 (project thread). Implementation status for all entries: implemented in the organizational integration pull request (#1), pending the owner's review and merge; verification status: implementation self-verification only, independent verification pending (see the [Development Register](DEVELOPMENT-REGISTER.md)).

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
| CF-019 | Scope of the protection against relocation. The owner confirmed, in the merge approval for pull request #1 (2026-12-22, project thread), that protection against unauthorized relocation applies to all authoritative mechanical documents and their controlling approval records, regardless of directory location. The definition in CF-015 is therefore a floor, not a boundary: any document that owns approved mechanics or the approval of them is protected wherever it lives | Approved | [Repository Standards](../Governance/REPOSITORY-STANDARDS.md) |

### Mapping of the integration plan decisions to CF entries

D1 integration scope: CF-002. D2 folder names: CF-003. D3 archive of template history and superseded text: CF-003, CF-009. D4 lifecycle: CF-007. D5 identifier namespaces and approval/work-status distinction: [Decision Management](../Governance/DECISION-MANAGEMENT.md), [Development Governance](../Governance/DEVELOPMENT-GOVERNANCE.md). D6 record seeding: [Master Register](MASTER-REGISTER.md) (reconstructed entries labelled as such). D7 derived-game records: CF-012. D8 release gate and versions: CF-013. D9 Project Definition draft: CF-014. D10 templates: CF-010. D11 process: CF-014. D12 repository settings: CF-002. The pre-merge corrections of 2026-12-22 are recorded as CF-015 to CF-018; the merge approval added CF-019.

## Inherited framework provenance (TF) — not Cindrix mechanical approvals

The following are the template-maintenance approvals of the organizational framework ttrpg-foundations v1.0, approved by the owner on 2026-12-13 and accepted as v1.0 on the same date. They are shown **only as inherited provenance**. They approve the framework's governance and structure, never any Cindrix mechanic, and they are not mechanical approvals. Their full original text and traceability table are preserved byte-for-byte in the [archived Decision Register](../Archive/Template%20History/ttrpg-foundations%20v1.0/Source%20Snapshot/Development/DECISION-REGISTER.md). CF-002 adopts the framework as the basis of this repository.

| ID | Subject | Framework status | Where it is now |
|---|---|---|---|
| TF-001 | Six-phase tabletop-only lifecycle | Approved (2026-12-13); extended by CF-007 | [Development Lifecycle](../Governance/DEVELOPMENT-LIFECYCLE.md) |
| TF-002 | Preserve existing governance | Approved | [AGENTS.md](../AGENTS.md) |
| TF-003 | Permanent repository architecture (with its 2026-12-13 file-mobility clarification) | Approved; architecture amended by CF-003 | [Repository Standards](../Governance/REPOSITORY-STANDARDS.md) |
| TF-004 | Twelve controlling documents | Approved | [README](../README.md) |
| TF-005 | Document authority hierarchy | Approved | [Canon Management](../Governance/CANON-MANAGEMENT.md) |
| TF-006 | Standard development records | Approved | [Development README](README.md) |
| TF-007 | Sixteen document templates | Approved | [Templates](../Templates/README.md) |
| TF-008 | Five-question audit | Approved | [Audit and Validation Protocols](../Governance/AUDIT-AND-VALIDATION-PROTOCOLS.md) |
| TF-009 | Permanent safeguards | Approved | [AGENTS.md](../AGENTS.md) |
| TF-010 | Seven-stage implementation sequence (template construction) | Approved; historical | [Archived Master Register](../Archive/Template%20History/ttrpg-foundations%20v1.0/Source%20Snapshot/Development/MASTER-REGISTER.md) |
| TF-011 | Master Register with references, not duplication | Approved | [Master Register](MASTER-REGISTER.md) |
| TF-012 | Project initialization | Approved; extended by CF-012 | [Project Initialization](../Governance/PROJECT-INITIALIZATION.md) |
| TF-013 | Definition of Done and development statuses | Approved | [Development Governance](../Governance/DEVELOPMENT-GOVERNANCE.md) |
| TF-014 | Requirements traceability | Approved | this register |
| TF-015 | Change impact assessment | Approved | [Change Register](CHANGE-REGISTER.md) |
| TF-016 | Continuity and handoff | Approved | [Development Register](DEVELOPMENT-REGISTER.md) |
| TF-017 | Canonical preservation | Approved | [Canon Management](../Governance/CANON-MANAGEMENT.md) |
| TF-018 | Mechanical coverage and applicability | Approved | [Mechanical Index](MECHANICAL-INDEX.md) |
| TF-019 | Usability and playtesting | Approved | [Playtest Report template](../Templates/PLAYTEST-REPORT.md) |
| TF-020 | Release and freeze | Approved | [Publication Standards](../Governance/PUBLICATION-STANDARDS.md) |
| TF-021 | Template versioning and inheritance | Approved; extended by CF-013 | [Template Maintenance](../Governance/TEMPLATE-MAINTENANCE.md) |
| TF-022 | Intellectual property and provenance | Approved | [Canon Management](../Governance/CANON-MANAGEMENT.md) |
| TF-023 | Template acceptance testing | Approved | [Acceptance checklist](../Validation/TEMPLATE-ACCEPTANCE-CHECKLIST.md) |

The framework's template-maintenance issues (TA-001 to TA-010, FAT-001; all closed) and master entries (MR-0001 to MR-0010) are preserved only in the archive; they are not Cindrix issues or milestones.

## Open owner questions arising from implementation

OQ-1 to OQ-4 are resolved (see below); OQ-5 to OQ-7 remain open. These are not decisions. Each needs an owner answer; none has been decided by the implementation, and the conservative reading used meanwhile is stated.

| ID | Question | Conservative reading used meanwhile |
|---|---|---|
| OQ-5 | Evidence that the owner approved Blackbox-Protocol-Tabletop revision 83ab535 as the authoritative extraction baseline (see EX-001 in the [Extraction Register](EXTRACTION-REGISTER.md)) | Treated as unresolved; not assumed |
| OQ-6 | Repository visibility (both repositories are public) | Separate owner decision; not changed |
| OQ-7 | The ruleset revision date in Character Creation still reads 2026-12-18 although approved rules changed on 2026-12-20 (IS-010). Updating it is a mechanical document edit | Not edited; recorded in the Issue Register |

### Resolved owner questions

Answered by the owner on 2026-12-22 (the owner's directive "Authorized Pre-Merge Corrections" for pull request #1, 2026-12-22 (project thread)). The original question text is preserved.

| ID | Question (as originally recorded) | Resolution |
|---|---|---|
| OQ-1 | The approved structure names `Characters/Pre-generated Characters/`, but the existing 17 pregenerated characters are at `Characters/Pregenerated/` (path to be retained). Should the existing files ever consolidate under the approved name, or is the new directory for derived games only? | Resolved by CF-016 |
| OQ-2 | Roadmap Phase 4 lists species and kingdoms-and-nations templates whose content is independent of mechanics. Should they be created now beyond the three authorized (cosmology and mythology, cultures, religions)? | Resolved by CF-017 |
| OQ-3 | The derived-game procedure preserves inherited Foundation registers in `Archive/Inherited Foundation Records/`. Confirm that name | Resolved by CF-018 |
| OQ-4 | The Foundation's existing mechanical files may be relocated under the file-mobility rule without further approval, but the integration states that relocation needs the owner's approval because the Phase 1 records cite the paths. Confirm | Resolved by CF-015 |
