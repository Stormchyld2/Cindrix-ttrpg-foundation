# Development Register

Current checkpoint: phase, verified revision, active assignments, next authorized action and blockers. Update during work and at handoff; do not reconstruct completed audits.

## Current checkpoint

| Item | Value |
|---|---|
| Repository revision | Starting revision 7fbe1563263f6580c2113eaae271737b1a54692b (main). Integration commits 1 to 4: e94df922126540a3606bf42b262847822bc52942, 6f3cb1257a9082744099d24b6518dd6f2778393b, bcc46f34d4df7046caf5a0b97c09960c9f529bad, e6bf508992ea779e2609e57cf9e528d228fe387b; pre-merge corrections commit recorded in the [Development Log](DEVELOPMENT-LOG.md) (DL-0009). No merge has occurred; the final integration revision after the owner's merge is recorded in the Development Log by the post-merge read-back |
| Active assignment | Organizational template integration (CF-002 to CF-018); implemented, corrected under the owner's pre-merge directive, and presented for owner review. Pull request #1 is open and unmerged. No other assignment is active |
| Completed work | Source import and preservation (52 files); governance adaptation; permanent directory structure; development record initialization; templates; architecture and lifecycle documentation; pre-merge corrections (details in the [Change Register](CHANGE-REGISTER.md)) |
| Outstanding work | Owner review and merge of the integration (pull request #1); independent verification of the integration; post-merge read-back; mechanical remediation (IS-001 to IS-010); U18 to U21; E01 to E18; outstanding templates; Foundation validation, human playtesting and release acceptance |
| Open findings | IS-001 to IS-010, all Open ([Issue Register](ISSUE-REGISTER.md)) |
| Applicable owner approvals | CF-001 to CF-018 ([Decision Register](DECISION-REGISTER.md)); U01 to U17 ([Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md)) |
| Blockers | Remediation is blocked on owner decisions R1 to R12 of the remediation proposal, including baseline authorization evidence (OQ-5) and read access to Blackbox sources. U18 is not authorized to resume |
| Next authorized action | Owner review of the integration pull request. Nothing further is authorized until the owner decides |

## Foundation versions

Inherited organizational framework: v1.0. Cindrix mechanical Foundation: in development, no accepted version. Approved ruleset revision date: recorded in the owning rule documents. Organizational integration completion is **not** mechanical Foundation acceptance.

## Work register

| Work ID | Phase | Objective | Owner | Dependencies | Status | Evidence / next action |
|---|---|---|---|---|---|---|
| W-U01 | 1 | U01: Game identity and design principles | Owner | Phase 1 source recovery | Implemented (documented in owning rules) | Approval classification: Approved (owner, 2026-12-20; see [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md)). Verification: **not verified**; the approval register states full source parity, detailed integration, GM/reference synchronization and playtest validation are not certified |
| W-U02 | 1 | U02: Attributes and derived statistics | Owner | Phase 1 source recovery | Implemented (documented in owning rules) | Approval classification: Approved (owner, 2026-12-20; see [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md)). Verification: **not verified**; the approval register states full source parity, detailed integration, GM/reference synchronization and playtest validation are not certified |
| W-U03 | 1 | U03: Dice, resolution and difficulty | Owner | Phase 1 source recovery | Implemented (documented in owning rules) | Approval classification: Approved (owner, 2026-12-20; see [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md)). Verification: **not verified**; the approval register states full source parity, detailed integration, GM/reference synchronization and playtest validation are not certified |
| W-U04 | 1 | U04: Character creation | Owner | Phase 1 source recovery | Implemented (documented in owning rules) | Approval classification: Approved (owner, 2026-12-20; see [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md)). Verification: **not verified**; the approval register states full source parity, detailed integration, GM/reference synchronization and playtest validation are not certified |
| W-U05 | 1 | U05: Skills, competencies and occupations | Owner | Phase 1 source recovery | Implemented (documented in owning rules) | Approval classification: Approved (owner, 2026-12-20; see [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md)). Verification: **not verified**; the approval register states full source parity, detailed integration, GM/reference synchronization and playtest validation are not certified |
| W-U06 | 1 | U06: Advancement and training | Owner | Phase 1 source recovery | Implemented (documented in owning rules) | Approval classification: Approved (owner, 2026-12-20; see [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md)). Verification: **not verified**; the approval register states full source parity, detailed integration, GM/reference synchronization and playtest validation are not certified |
| W-U07 | 1 | U07: Time and action economy | Owner | Phase 1 source recovery | Implemented (documented in owning rules) | Approval classification: Approved (owner, 2026-12-20; see [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md)). Verification: **not verified**; the approval register states full source parity, detailed integration, GM/reference synchronization and playtest validation are not certified |
| W-U08 | 1 | U08: Combat and defense | Owner | Phase 1 source recovery | Implemented (documented in owning rules) | Approval classification: Approved (owner, 2026-12-20; see [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md)). Verification: **not verified**; the approval register states full source parity, detailed integration, GM/reference synchronization and playtest validation are not certified |
| W-U09 | 1 | U09: Injury, recovery and disease | Owner | Phase 1 source recovery | Implemented (documented in owning rules) | Approval classification: Approved (owner, 2026-12-20; see [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md)). Verification: **not verified**; the approval register states full source parity, detailed integration, GM/reference synchronization and playtest validation are not certified |
| W-U10 | 1 | U10: Psychology, stress and fear | Owner | Phase 1 source recovery | Implemented (documented in owning rules) | Approval classification: Approved (owner, 2026-12-20; see [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md)). Verification: **not verified**; the approval register states full source parity, detailed integration, GM/reference synchronization and playtest validation are not certified |
| W-U11 | 1 | U11: Investigation and social interaction | Owner | Phase 1 source recovery | Implemented (documented in owning rules) | Approval classification: Approved (owner, 2026-12-20; see [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md)). Verification: **not verified**; the approval register states full source parity, detailed integration, GM/reference synchronization and playtest validation are not certified |
| W-U12 | 1 | U12: Inventory and equipment | Owner | Phase 1 source recovery | Implemented (documented in owning rules) | Approval classification: Approved (owner, 2026-12-20; see [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md)). Verification: **not verified**; the approval register states full source parity, detailed integration, GM/reference synchronization and playtest validation are not certified |
| W-U13 | 1 | U13: Economics and trade | Owner | Phase 1 source recovery | Implemented (documented in owning rules) | Approval classification: Approved (owner, 2026-12-20; see [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md)). Verification: **not verified**; the approval register states full source parity, detailed integration, GM/reference synchronization and playtest validation are not certified |
| W-U14 | 1 | U14: Travel and exploration | Owner | Phase 1 source recovery | Implemented (documented in owning rules) | Approval classification: Approved (owner, 2026-12-20; see [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md)). Verification: **not verified**; the approval register states full source parity, detailed integration, GM/reference synchronization and playtest validation are not certified |
| W-U15 | 1 | U15: Survival and environmental hazards | Owner | Phase 1 source recovery | Implemented (documented in owning rules) | Approval classification: Approved (owner, 2026-12-20; see [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md)). Verification: **not verified**; the approval register states full source parity, detailed integration, GM/reference synchronization and playtest validation are not certified |
| W-U16 | 1 | U16: Crafting and manufacturing | Owner | Phase 1 source recovery | Implemented (documented in owning rules) | Approval classification: Approved (owner, 2026-12-20; see [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md)). Verification: **not verified**; the approval register states full source parity, detailed integration, GM/reference synchronization and playtest validation are not certified |
| W-U17 | 1 | U17: Construction, agriculture, property and facilities | Owner | Phase 1 source recovery | Implemented (documented in owning rules) | Approval classification: Approved (owner, 2026-12-20; see [Phase 1 Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md)). Verification: **not verified**; the approval register states full source parity, detailed integration, GM/reference synchronization and playtest validation are not certified |
| W-U18 | 1 | U18: Settlements, factions and followers | Owner | U01 to U17 | Proposed | **Outstanding.** Not approved in the Phase 1 sequence; no implementation. Not started by the integration |
| W-U19 | 1 | U19: World simulation | Owner | U01 to U17 | Proposed | **Outstanding.** Not approved in the Phase 1 sequence; no implementation. Not started by the integration |
| W-U20 | 1 | U20: GM rules and campaign management | Owner | U01 to U17 | Proposed | **Outstanding.** Not approved in the Phase 1 sequence; no implementation. Not started by the integration |
| W-U21 | 1 | U21: Optional rules and complexity presets | Owner | U01 to U17 | Proposed | **Outstanding.** Not approved in the Phase 1 sequence; no implementation. Not started by the integration |
| W-E01 | 2 | E01: Species, ancestry and physiology | Owner | Phase 1 completion | Proposed | **Outstanding.** Pending in the Roadmap; no implementation |
| W-E02 | 2 | E02: Classes, subclasses and specializations | Owner | Phase 1 completion | Proposed | **Outstanding.** Pending in the Roadmap; no implementation |
| W-E03 | 2 | E03: Talents, traits, advantages and disadvantages | Owner | Phase 1 completion | Proposed | **Outstanding.** Pending in the Roadmap; no implementation |
| W-E04 | 2 | E04: Magic and spellcasting | Owner | Phase 1 completion | Proposed | **Outstanding.** Pending in the Roadmap; no implementation |
| W-E05 | 2 | E05: Rituals and enchantment | Owner | Phase 1 completion | Proposed | **Outstanding.** Pending in the Roadmap; no implementation |
| W-E06 | 2 | E06: Divine and supernatural abilities | Owner | Phase 1 completion | Proposed | **Outstanding.** Pending in the Roadmap; no implementation |
| W-E07 | 2 | E07: Psychic abilities | Owner | Phase 1 completion | Proposed | **Outstanding.** Pending in the Roadmap; no implementation |
| W-E08 | 2 | E08: Summoning and transformation | Owner | Phase 1 completion | Proposed | **Outstanding.** Pending in the Roadmap; no implementation |
| W-E09 | 2 | E09: Alchemy, curses and corruption | Owner | Phase 1 completion | Proposed | **Outstanding.** Pending in the Roadmap; no implementation |
| W-E10 | 2 | E10: Creature and adversary creation | Owner | Phase 1 completion | Proposed | **Outstanding.** Pending in the Roadmap; no implementation |
| W-E11 | 2 | E11: Mounts, familiars and companions | Owner | Phase 1 completion | Proposed | **Outstanding.** Pending in the Roadmap; no implementation |
| W-E12 | 2 | E12: Mounted, aerial, naval and vehicle combat | Owner | Phase 1 completion | Proposed | **Outstanding.** Pending in the Roadmap; no implementation |
| W-E13 | 2 | E13: Mass combat and siege warfare | Owner | Phase 1 completion | Proposed | **Outstanding.** Pending in the Roadmap; no implementation |
| W-E14 | 2 | E14: Technology levels and advanced technology | Owner | Phase 1 completion | Proposed | **Outstanding.** Pending in the Roadmap; no implementation |
| W-E15 | 2 | E15: Cybernetics and augmentation | Owner | Phase 1 completion | Proposed | **Outstanding.** Pending in the Roadmap; no implementation |
| W-E16 | 2 | E16: Equipment creation and balancing | Owner | Phase 1 completion | Proposed | **Outstanding.** Pending in the Roadmap; no implementation |
| W-E17 | 2 | E17: Encounter generation and threat assessment | Owner | Phase 1 completion | Proposed | **Outstanding.** Pending in the Roadmap; no implementation |
| W-E18 | 2 | E18: Adventure, dungeon and campaign design | Owner | Phase 1 completion | Proposed | **Outstanding.** Pending in the Roadmap; no implementation |
| W-INT | Organizational integration | Integrate the ttrpg-foundations v1.0 framework and establish the permanent structure (CF-002 to CF-014) | Owner | Source a168fa4 | Implemented, pending owner review and merge | Self-verification only; independent verification pending. See the [verification report](../Validation/Release%20Acceptance/ORGANIZATIONAL-INTEGRATION-VERIFICATION.md) |
| W-REM | Remediation | Mechanical remediation of the open findings IS-001 to IS-010 | Owner | Owner decisions R1 to R12 of the remediation proposal | Proposed | Separately authorized assignment; **not begun** |
| W-TPL | 4 | Complete the standardized development templates | Owner | Mechanics of E-series packages for dependent templates | In Development | Sixteen imported, five new independent templates (cosmology, culture, religion, species, kingdoms and nations); eight outstanding or partial (6 mechanically dependent, 2 partially covered). See [Template Inventory](../Templates/TEMPLATE-INVENTORY.md) |

Statuses: Proposed, Approved, In Development, Implemented, Verified, Closed, Blocked, Superseded, Not Applicable. These describe progress, not canonical approval. Closure requires evidence and owner acceptance. Approval classification (Approved, Proposed, Provisional, Superseded) is recorded in the Canon Register and Phase 1 records and is separate from this status.

## Milestones (distinct; none is represented as complete unless stated)

| Milestone | State |
|---|---|
| Organizational integration completion | Implemented; pending owner review, independent verification and merge |
| Mechanical implementation completion | Not complete (U18 to U21, E01 to E18 outstanding; remediation open) |
| Mechanical desk verification | Not performed for the Foundation |
| Cross-system integration verification | Not performed |
| Human playtesting | Not performed; no evidence exists |
| Mechanical calibration and balancing | Not performed |
| Final owner release acceptance | Not given; GitHub template status remains disabled |
