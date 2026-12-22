# Project Initialization

Operational procedure subordinate to Development Governance and Development Lifecycle; not a separate controlling authority.

1. Create the project from the accepted template; record the source version and revision. Verify the required directories and governance links using the acceptance checklist.
2. Establish the project repository, main branch, owner and authorized agents. No external repository access is implied.
3. Initialize fresh project-specific records. Template-maintenance entries are not carried into the derived project's active registers; retain their provenance through the source template revision and the preserved Foundation records (see the derived-game initialization procedure below). Never delete history from the source template.
4. Record the initialization checkpoint, repository identity, template provenance, register readiness and authority; obtain owner approval of phase 1.
5. During phase 2, complete Project Definition, assess Mechanical Index applicability, establish scope and exclusions, identify source permissions and obtain owner approval before substantive development. No software deliverables.
6. Continue the lifecycle. No repeated initialization absent a documented material change.

## Derived-game initialization procedure (Cindrix)

A derived game is created from the accepted Cindrix-ttrpg-foundation template (available as a GitHub template only after the owner accepts Foundation v1.0). The steps above remain the framework; for a game created from Cindrix they are carried out as follows.

1. **Create and record provenance.** Create the repository from the accepted template. Record in Project Definition and the Extraction Register the exact Foundation release and revision inherited, the inherited organizational framework version (v1.0), the ruleset revision date, and the derived game's own version (starting at the game's own numbering).
2. **Preserve the inherited Foundation records.** Move the Foundation's own registers and logs (Decision, Issue, Change, Development, Master, Canon, Terminology and Extraction registers, the Development Log, Mechanical Index and Project Definition) intact into `Archive/Inherited Foundation Records/` (the approved permanent destination, decision CF-018), distinguishable from active records. This directory is created in the derived game when it is initialized; it does not exist in the Foundation, and the Foundation's own active development records are never moved into it. The Foundation Development Roadmap, Phase 1 Owner Approval Register and Phase 1 Source Recovery remain in Development/ unchanged as inherited Foundation records, because the inherited rules cite them; Development/README.md marks them as inherited. The archived template history under Archive/Template History is left untouched.
3. **Start fresh active records** at the original paths: all registers, the Development Log, the Mechanical Index and the Project Definition. A derived game's decision numbering starts afresh in the CF namespace extended by the game, or in its own namespace recorded in its Decision Register; no inherited identifier is reused.
4. **Define the project** (lifecycle step 2): project definition, creative direction (Development/Creative Direction), scope, exclusions, acceptance criteria and owner approval. The Foundation must remain genre-neutral; the derived game establishes its own identity.
5. **Configure module applicability.** Assess every Foundation subsystem in the Mechanical Index as required, optional or not applicable, with rationale and approval. A game is not required to use every optional module or populate every subject directory; unused directories keep their README or are removed with a Change Register entry.
6. **Establish the game's own** setting and worldbuilding, owner decisions, game-specific mechanical extensions and publication plan in their owning directories.
7. **Do not carry Blackbox-specific setting material forward as default content.** Retain only universal mechanics and configurable reference material; Blackbox-specific content and historical source material stay in Archive or are removed with owner approval.
8. **Foundation updates** are never applied automatically and never overwrite game-specific adaptations. Adopting a later Foundation release requires controlled impact assessment, owner approval, implementation and verification (see Template Maintenance, Version adoption).
9. Obtain owner approval of the initialization checkpoint (lifecycle step 1) before substantive development.
