# Repository Standards
Permanent directories: see the architecture below. Root AGENTS.md and README.md provide instructions and navigation. Existing root Controlled Extraction Protocols.md remains authoritative as amended by its status section. One subject has one authoritative location; use stable IDs and relative links. Prefer main and minimal branches; no restructuring without owner approval. Directories without content use README files that state their purpose, ownership and boundaries. No software directories or deliverables. Preserve concurrent changes and verify intended branch.

## File mobility and dependency integrity

The permanent directory architecture is stable. **Authority to move files (decision CF-015):** moving or renaming authoritative mechanical files requires explicit owner approval; routine movement of non-authoritative working documents within the approved directory architecture is permitted when necessary to complete an authorized assignment; permanent directory architecture changes require explicit owner approval. Authoritative mechanical files are the files that own approved mechanics or the approvals and provenance for them: the files in Rules and Mechanics, the existing Game Master mechanical files, the existing character records in Characters, and the Phase 1 Owner Approval Register, Phase 1 Source Recovery and Foundation Development Roadmap. The protection applies to every authoritative mechanical document and its controlling approval records regardless of directory location (decision CF-019). Every authorized movement must preserve complete content, provenance, stable identifiers, approval classifications and dependency integrity, and all affected links, registers and references must be updated and verified. Preserve stable subject and record IDs, canonical status, content, provenance and audience. Paths are locators, not identities. Use the Canon Register or applicable specialist register to resolve stable IDs to current authoritative locations. Relative links are navigation aids and must be maintained.

Before moving a file, identify inbound and outbound links, register locators, anchors, references and any path-dependent checks. Move the document and update affected references in the same coherent change; preserve history and avoid duplicate active copies. Verify that old active locators are removed or intentionally redirected, new links resolve, and dependencies still identify the same content. Record substantive moves in the Change Register with evidence. Historical commit references remain unchanged. CF-321 authorizes removal from the current checkout of only the twelve completed Development working documents identified in the Development Register; preserve the full approved decision packages and reports at the immutable parent, repair live links, retain verbatim historical quotations and keep current authoritative registers and owning rule files local. If a move cannot preserve integrity, defer it until the dependency can be resolved. Architecture changes still require owner approval.

## Permanent directory architecture (Cindrix)

Approved 2026-12-22 (decision CF-003). Existing Foundation mechanical files keep their current paths.

```
Cindrix-ttrpg-foundation/
├── .github/
├── AGENTS.md, README.md, Controlled Extraction Protocols.md
├── Archive/            Original Source Material, Superseded Material, Template History, Migration History
├── Art and Branding/   Artwork and Illustrations, Book Cover Designs, Visual Identity and Branding
├── Development/        Creative Direction, Proposed Material, registers, log, roadmap and Phase 1 records
├── Governance/         eleven governance documents
├── Rules and Mechanics/  existing universal files, optional modules, Game-specific mechanical extensions
├── Characters/         existing files, Character Sheets, Pre-generated Characters
├── Equipment/
├── Player Resources/   Player Guides, Player Reference Material
├── Game Master/        existing GM files, Gamemaster Guides, GM Tools and Tables, Secret History
├── Adventures/         Introductory Adventures, Standalone Adventures, Campaigns
├── Worldbuilding/      fourteen subject directories
├── Publication/        Manuscripts, Publication Assets, Publication Planning, Finished Publications
├── Templates/
└── Validation/         Mechanical Verification, Playtesting, Release Acceptance
```

Naming decisions: Worldbuilding (not World); Characters (not Character); Rules and Mechanics (not Rules); Game Master (no competing Gamemaster Resources directory); Equipment and Adventures are independent authoritative directories. "Optional mechanical modules" are rules documents within Rules and Mechanics, not a separate directory. Directories created by the approved architecture but not yet used keep a README explaining their purpose; the Archive subdirectories retain Foundation-owned source and superseded universal material. CF-320 removes the separate source-game reference subtree from the current master; source-game records belong to the source-game repository or immutable historical Git revision, not a duplicated Foundation archive.

## Subject ownership

| Directory | Owns |
|---|---|
| Rules and Mechanics | Authoritative universal mechanical rules, resolution procedures, calculations, mechanical subsystems, optional modules and approved game-specific mechanical extensions |
| Worldbuilding | Setting-specific lore, history, chronology, geography, cultures, organizations, cosmology, mythology, religion and other fictional setting information |
| Characters | Character records, character sheets, pregenerated characters and related resources. Universal character creation mechanics remain authoritative in Rules and Mechanics |
| Equipment | Game-specific equipment catalogues and equipment records. Universal inventory, equipment quality, load, crafting and equipment resolution mechanics remain in Rules and Mechanics |
| Player Resources | Player-facing reference material, guides and other player resources. They must reference authoritative mechanics, not create competing rules |
| Game Master | GM-specific procedures, GM reference material, GM tools, classified information and secret history |
| Adventures | Adventures, scenarios, campaigns and associated adventure-specific material |
| Art and Branding | Original visual identity, illustrations, artwork and cover design resources |
| Publication | Publication planning, manuscripts, publication-specific assets and finished publication products. Manuscripts are derived products and must not silently supersede authoritative mechanical or worldbuilding documents |
| Development and Governance | Project direction, owner decisions, development records, standards, verification requirements and controlled development procedures |
| Archive | Preserved source material, superseded material, historical records and migration evidence. Archived material must not be mistaken for active approved rules or setting canon |

Where a subject has both lore and mechanical components, maintain the authoritative information in the appropriate owning documents and cross-reference them. Do not create duplicate authoritative sources.

## Preservation of existing mechanical paths

The Phase 1 records, the Canon Register and many rule files cite the existing paths of Rules and Mechanics, Characters and Game Master files. The organizational integration relocated none of them. Any later relocation of these authoritative mechanical files requires explicit owner approval (CF-015) and follows the file mobility procedure above, in the same coherent change as the repair of every affected reference.
