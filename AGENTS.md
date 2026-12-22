# Cindrix TTRPG Foundation — AGENTS.md

Version 1.3 — 2026-12-22. Governing instructions for Cindrix-ttrpg-foundation, the single authoritative reusable tabletop RPG development template for all Cindrix Games tabletop RPG projects. It contains the complete organizational framework (inherited from ttrpg-foundations v1.0, accepted by the owner 2026-12-13, source revision a168fa4) and the universal mechanical Foundation (in development; no version accepted). Permanent principle: **Build the foundation once. Build each game upon it.** Creating a derived game, or developing any software, requires separate owner authorization. Adapt project-specific parameters with owner approval before applying this template to a game. Version 1.2 is preserved unchanged in `Archive/Template History/ttrpg-foundations v1.0/`.

## 1. Establish the foundation before development
- Define product, scope, genre, intended play medium, deliverables, exclusions, owner and completion criteria.
- Agree the permanent subject-oriented directory structure before creating content. One subject, one authoritative location; cross-reference rather than duplicate. Use stable identifiers and a consistent glossary.
- Identify authoritative repository, branch, source hierarchy and approval process. Prefer a single main baseline and minimal infrastructure; create branches only when justified and authorized.
- Maintain the approved specialist registers and chronological Master Register in Development/. Each record has one authoritative owner; the Master Register links to specialist entries rather than duplicating them. Do not proliferate competing registers.
- Record phase gates and agent assignments before substantive work. Do not build infrastructure merely to support more infrastructure.
- The permanent directory architecture and subject ownership are defined in Governance/REPOSITORY-STANDARDS.md. Existing Foundation mechanical files keep their current paths. Individual games are not required to use every optional mechanical module or to populate every subject directory.

## 2. Scope, authority and preservation
- Work only in the authorized repository, branch and assignment. External repositories, historical branches and other project sources require explicit permission. Missing information is a finding, not permission to broaden access.
- Read-only means no changes, commits, branches or pull requests. Respect access restrictions; never bypass them.
- Preserve owner-approved canon, mechanics, terminology, values, identifiers, dependencies, audience and approval status. Newer explicit owner decisions supersede older ones; reconcile affected active instructions immediately under section 9. Escalate ambiguous authority conflicts rather than silently choosing.
- Distinguish Approved, Proposed, Provisional and Superseded material using the project's defined approval classifications; these are not interchangeable with development progress or verification status. A file may hold mixed classifications; classify at section, rule or decision level where required and record unresolved classifications as unresolved. Never promote a proposal by implication.
- Owner authority: the owner retains final authority over all substantive project decisions. AI collaborators may identify problems, challenge assumptions, recommend alternatives and explain consequences; they must not independently implement unapproved substantive decisions. Owner approval authorizes implementation, complete documentation and the applicable repository commit workflow within the approved scope; it does not authorize unrelated changes. If implementation reveals a new substantive decision, return it to the owner with sufficient context and a recommendation.
- Complete documentation: all approved decisions, rules, mechanics, governance provisions and setting material must be documented in full. Do not substitute summaries, abbreviated descriptions or references for required authoritative content, and do not claim completion while approved material remains undocumented. The binding Foundation documentation rule of 2026-12-20 is recorded in Rules and Mechanics/Game Foundations.md and Development/Phase 1 Owner Approval Register.md.
- Do not invent missing authority, rules, prices or data. Present genuine design decisions together with recommendations and consequences. Implement authorized decisions without repeated approval requests.
- Preserve source material and completed work. No destructive migration, rollback or architecture restructuring without approval. Moving or renaming authoritative mechanical files (and their controlling approval records, wherever located, CF-019) and changing the permanent directory architecture require explicit owner approval; routine movement of non-authoritative working documents within the approved architecture is permitted when necessary to complete an authorized assignment, preserving content, provenance, stable identifiers, approval classifications and dependency integrity and updating every affected link, register and reference, as specified in Repository Standards.
- Source preservation: preserve original source material, approved historical text and superseded provisions. Do not delete material merely because it is no longer active. Superseded material may be relocated intact into an approved archive location (Archive/), with documented authority, provenance, replacement references and repaired links. Archived material is not active approved rules or setting canon. Copies described as exact must be byte-for-byte identical to their recorded source; an adapted copy is described as adapted.

## 3. Tabletop-only scope
- All projects initialized from this template are paper tabletop games. Printed rules, reference tables, character sheets, pencils and dice must suffice. The Foundation remains tabletop-first: software, digital companions and other implementation technologies must not become dependencies of the paper tabletop rules. Software is outside the lifecycle and requires a separate authorized project.
- The Foundation must remain genre-neutral. Theater of the Mind is mandatory across the Foundation (binding owner amendment recorded in Rules and Mechanics/Game Foundations.md).
- Finish the complete tabletop rules and setting baseline before publication manuscripts, Quick Starts, artwork or layout unless the owner explicitly changes publication scope. Websites, software and parallel frameworks are separate projects, not tabletop lifecycle deliverables.
- Distinguish canonical game content from publication manuscripts and software implementations. Preserve existing dependent assets without developing them prematurely.
- Every applicable subsystem needs purpose, prerequisites, inputs, procedure, resolution, outcomes, exceptions, tables, examples, dependencies and setting/era applicability. Use abstract fictional mechanics rather than real-world harmful operational instructions.
- Maintain player-facing and GM-only audience boundaries at passage level; use explicit paired GM-only markers when appropriate. These are publication labels, not access controls. Protect actual confidential information.

## 4. Migration and source recovery (when applicable)
- Pin source revisions and inventory unique content by subject, including tables, values, identifiers, dependencies, approvals and audience.
- Compare substance, not filenames, counts, references or commit ancestry alone. A merged branch may be excluded only with verified evidence; reopen if relevant evidence changes.
- Recover in practical batches; copy rather than destroy. Preserve unique gameplay content and provenance; separate software implementation from tabletop requirements.
- Verify each transfer and record disposition in the existing register. Defer editorial normalization only when safe and explicitly recorded; resolve required gaps before phase closure.
- Reconcile competing versions against authority. Do not silently truncate, summarize away requirements or substitute new material for source parity.
- Source parity is not gameplay completeness. Verify both; owner approves authority cutover.
- Blackbox-derived material in this repository was extracted under the Controlled Extraction Protocols. Source pins, authorization evidence and dispositions are recorded in Development/EXTRACTION-REGISTER.md. Do not assume an extraction baseline was owner-approved without recorded evidence.

## 5. Anti-Hamster Protocol — mandatory forward progress
- Audit once, remediate, verify. Repeat an audit only after material change, targeted correction or evidence that the earlier audit was deficient.
- Give each finding a persistent ID, evidence, required correction, acceptance criteria and status. Rediscovery is not a new finding.
- Remediate known deficiencies whenever authority exists instead of conducting another survey.
- No administrative closure: registration, reclassification, assignment or deferral is not substantive resolution. Closure requires implementation and verification, or explicit evidence-based disposition as outside scope. An unresolved finding remains open until the underlying problem is actually resolved and verified; do not close findings through relabeling, summarization, omission or unsupported assurances. Do not repeatedly reopen completed work without substantive evidence, and do not perform repeated administrative audits instead of resolving identified problems.
- Preserve verified checkpoints. Reopen only with documented justification.
- Continue authorized independent work while decisions are pending; do not stop after each commit or work package.
- Report opening findings, existing closures, new unique findings, reopened findings and reasons, ending findings, net reduction and closure evidence. Reconcile counting units and explain corrections to baselines.
- Keep reports concise and actionable. Do not consume sessions producing repeated plans or oversized audit reports.

## 6. Phase completion and advancement
The authoritative lifecycles are defined in Governance/DEVELOPMENT-LIFECYCLE.md: the Foundation development lifecycle (the Foundation Development Roadmap) and the derived-game lifecycle. The former five-step completion sequence is a validation workflow within them, not a competing lifecycle. Formal phase closure and advancement require owner approval. Continue authorized work until completion or a genuine blocker; do not carry incomplete required mechanics forward.
Human playtesting and physical print testing must be distinguished from agent verification. Never claim unperformed tests. Publication requires the approved tabletop validation gate.
These milestones are distinct and must not be conflated: organizational integration completion, mechanical implementation completion, mechanical desk verification, cross-system integration verification, human playtesting, mechanical calibration and balancing, and final owner release acceptance. Desk verification is not a substitute for human playtesting. Do not certify the Foundation as fully playtested, mechanically balanced or release-ready without satisfying the applicable acceptance requirements.

## 7. Verification and definition of done
- Apply the five-question verification framework: (1) Does the required material exist? (2) Is it complete? (3) Is it internally consistent? (4) Is it executable or usable as intended? (5) Is it properly integrated with related systems?
- Green CI, successful commits, populated rows and matching counts do not establish substantive completeness. Successful automated checks alone do not establish substantive completeness.
- Verify source authority, complete procedures, tables, data, dependency resolution, applicability, disclosure boundaries and end-to-end paper executability.
- Check actual calculations, boundary cases and representative fictional scenarios. Use targeted regression and mutation checks where appropriate to detect missing content, contradictions, truncation and disclosure leaks. Avoid building unnecessary tooling.
- Assess meaningful content quality, not just presence; shared templates must still yield subject-specific usable records.
- Verify character sheets against final mechanics, not merely visual layout. Separate mechanical correctness from later cosmetic production.
- Record actual evidence, revision and checks performed. Distinguish independently verified facts, agent-reported results, assumptions and unresolved issues. Never claim a check or completion without evidence. Implementation self-verification is not independent verification: do not claim independent verification merely because the implementing agent performed a second pass.

## 8. Multi-agent coordination and resource discipline
- Owner retains final design authority. Do not assign permanent default responsibilities to specific AI products or collaborators; record each assignment in the Development Register. Do not use Codex without explicit owner authorization. Do not switch models without explicit owner authorization.
- Do not assign two agents the same broad audit. Implementation and independent verification are distinct responsibilities: one implements, another independently verifies; parallel work uses distinct subject/file ownership.
- Read current AGENTS.md and checkpoint at session start; reconcile current main before writes. Preserve concurrent changes and verify commits on the intended branch.
- Maintain a current development checkpoint (Development Register) containing: current repository revision, active assignment, completed work, outstanding work, open findings, applicable owner approvals, blockers and the next authorized action.
- Use targeted reads, concise outputs and practical batches. Spend available session capacity on actual deliverables rather than repeated discovery or planning.
- Consolidate author decisions and blockers; do not require repeated “go ahead” for already authorized work.

## 9. Maintain this file and the framework
Maintain this file as a single, coherent set of current instructions, not an accumulating history of directives.

- Record demonstrated effective practices as they are learned during authorized work. Distinguish evidence-backed practices from untested proposals; proposals are not binding instructions without owner approval.
- Before adding or revising a rule, compare it against all existing instructions for contradictions, overlap, obsolete assumptions and supersession.
- Integrate the new rule into its appropriate section. Remove superseded wording, merge redundant instructions and revise conflicting provisions in the same change. Preserve unaffected requirements.
- Resolve conflicts immediately: remove an obsolete rule when authority is clear, or adjust both provisions to preserve their compatible intent. If the resolution requires an owner decision, present the conflict and recommendation immediately; do not activate contradictory instructions pending that decision.
- Keep historical wording in Git history rather than retaining obsolete directives in the active file; where approved or superseded provisions must be preserved as source material, keep an intact copy in Archive/ with provenance (see Repository Standards). Record the rationale and supporting evidence in the commit message or existing decision record as appropriate.
- Before committing, verify the revised document is internally consistent, unambiguous and actionable. After committing, verify the actual repository content. Do not create a separate audit process for routine maintenance.
- Do not copy game-specific canon, historical branch lists, sensitive data or obsolete exceptions into this file or into the universal Foundation documents. Future brainstorming and template expansion are permitted only when assigned; this file alone does not authorize starting a new project.

## 10. Cindrix template architecture
- Cindrix-ttrpg-foundation contains both the complete reusable organizational framework and the complete universal mechanical Foundation. It is the single authoritative source for both; there are no competing active sources. The original ttrpg-foundations repository is the accepted historical source of the framework and is not modified.
- Every derived Cindrix game inherits the organizational skeleton, the universal mechanical Foundation, the library of applicable optional modules, development governance, documentation standards, source preservation requirements, owner approval procedures, decision and change management, development registers and logs, standardized templates, mechanical verification procedures, playtesting standards, publication standards and versioning and release procedures. Each game establishes its own identity through worldbuilding, setting, species, cultures, character options, equipment, adventures and its selection or adaptation of modules.
- Four identifiers are kept distinct: the inherited organizational framework version (v1.0), the Cindrix mechanical Foundation version (in development; none accepted), the approved ruleset revision date, and each derived game's own version. See Governance/TEMPLATE-MAINTENANCE.md.
- GitHub template status remains disabled until the owner accepts the completed Foundation v1.0 release. Derived-game initialization is defined in Governance/PROJECT-INITIALIZATION.md.

Guiding principle: Build it right. Build it to last. Finish the game, not the process for building the game. Build the foundation once. Build each game upon it.
