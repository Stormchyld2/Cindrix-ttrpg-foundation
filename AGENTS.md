# Cindrix TTRPG Foundation — AGENTS.md

Version 1.4 — 2026-12-26 (Foundation v2.1 promotion, CF-312); section 11 added 2026-12-24 (CF-166), extended 2026-12-24 (CF-171). Governing instructions for Cindrix-ttrpg-foundation, the single authoritative reusable tabletop RPG development template for all Cindrix Games tabletop RPG projects. It contains the complete organizational framework (inherited from ttrpg-foundations v1.0, accepted by the owner 2026-12-13, source revision a168fa4) and the universal mechanical Foundation (v2.1, mechanically frozen and owner-accepted; see section 10). Permanent principle: **Build the foundation once. Build each game upon it.** Creating a derived game, or developing any software, requires separate owner authorization. Adapt project-specific parameters with owner approval before applying this template to a game. Version 1.2 is preserved unchanged in `Archive/Template History/ttrpg-foundations v1.0/`.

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
- Source preservation: preserve original source material, approved historical text and superseded provisions. Do not delete material merely because it is no longer active. Superseded material may be relocated intact into an approved archive location (Archive/), with documented authority, provenance, replacement references and repaired links. Archived material is not active approved rules or setting canon. Owner decision CF-320 (2027-01-01) supersedes the prior requirement in CF-021 to keep duplicate game-specific source archives in the current master: preserve those complete records through immutable Git history and pinned source-repository references, not local copies. Preserve Foundation-owned history and superseded universal mechanics; never delete or rewrite Git history. CF-321 separately authorizes retirement of the twelve completed Development working/decision-package documents listed in the Development Register, retaining their full original contents at the immutable pre-retirement Git revision and repairing current references. No approved provisions, active authority registers or other documents are authorized for removal by CF-321. No source-game content is shipped as a Foundation archive. Copies described as exact must be byte-for-byte identical to their recorded source; an adapted copy is described as adapted.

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
- Report opening findings, existing closures, new unique findings, reopened findings and reasons, ending findings, net reduction and closure evidence. Reconcile counting units and explain corrections to baselines. Phase 2 mechanical development reports follow the narrower reporting list of section 11.
- Keep reports concise and actionable. Do not consume sessions producing repeated plans or oversized audit reports.

## 6. Phase completion and advancement
The authoritative lifecycles are defined in Governance/DEVELOPMENT-LIFECYCLE.md: the Foundation development lifecycle (the Foundation Development Roadmap) and the derived-game lifecycle. The former five-step completion sequence is a validation workflow within them, not a competing lifecycle. Formal phase closure and advancement require owner approval. Continue authorized work until completion or a genuine blocker; do not carry incomplete required mechanics forward.
Human playtesting, physical print/readability testing and human onboarding/accessibility trials must be distinguished from digital and agent verification. Never claim unperformed tests. Foundation acceptance (v1.0, carried into v2.1) excludes human playtesting, setting-specific calibration (CF-309), physical print/readability and human onboarding tests (CF-311); these are derived-game validation requirements. Retain digital layout, field coverage, accessibility/readability desk checks, applicable universal mechanical desk checks, independent verification and owner acceptance. Publication of a derived game requires its approved tabletop and production validation gate. Credit existing accepted verification and check only genuine outstanding requirements.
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
- Keep historical wording in Git history rather than retaining obsolete directives in the active file; where approved or superseded provisions must be preserved as source material, keep an intact copy in Archive/ with provenance (see Repository Standards), except source-game duplicates covered by CF-320 and the twelve completed development records specifically covered by CF-321, which retain immutable historical provenance outside the current checkout. Record the rationale and supporting evidence in the commit message or existing decision record as appropriate.
- Before committing, verify the revised document is internally consistent, unambiguous and actionable. After committing, verify the actual repository content. Do not create a separate audit process for routine maintenance.
- Do not copy game-specific canon, historical branch lists, sensitive data or obsolete exceptions into this file or into the universal Foundation documents. Future brainstorming and template expansion are permitted only when assigned; this file alone does not authorize starting a new project.

## 10. Cindrix template architecture
- Cindrix-ttrpg-foundation contains both the complete reusable organizational framework and the complete universal mechanical Foundation. It is the single authoritative source for both; there are no competing active sources. The original ttrpg-foundations repository is the accepted historical source of the framework and is not modified.
- Every derived Cindrix game inherits the organizational skeleton, the universal mechanical Foundation, the library of applicable optional modules, development governance, documentation standards, source preservation requirements, owner approval procedures, decision and change management, development registers and logs, standardized templates, mechanical verification procedures, playtesting standards, publication standards and versioning and release procedures. Each game establishes its own identity through worldbuilding, setting, species, cultures, character options, equipment, adventures and its selection or adaptation of modules.
- Four identifiers are kept distinct: the inherited organizational framework version (v1.0), the Cindrix mechanical Foundation version (v2.1: the owner-accepted, mechanically frozen v1.0 baseline incorporating the optional CWD v1.1 module, which keeps its own module designation), the approved ruleset revision date, and each derived game's own version. See Governance/TEMPLATE-MAINTENANCE.md.
- Cindrix-ttrpg-foundation is the owner-designated official reusable GitHub template repository for derived Cindrix games (CF-313; activation status in Consolidated Closing Checklist.md). Derived-game initialization is defined in Governance/PROJECT-INITIALIZATION.md.

## 11. Phase 2 accelerated development directive and simplified workflow (owner-approved 2026-12-24, CF-166)
The following is the owner's directive, recorded in full. It applies to the remaining Phase 2 mechanical development. It adds no governance framework and waives no existing requirement: sections 1 to 10 continue to govern, and where this section is narrower than section 5 on reporting, this section governs Phase 2 reports.

**Objective.** Accelerate substantive completion of the remaining Phase 2 mechanical development without compromising mechanical quality, source preservation, documentation completeness, integration integrity or owner authority. The owner wants forward progress, not repeated planning, administrative remediation or circular review.

**Mandatory operating requirements.**
1. Follow this AGENTS.md, the approved mechanical architecture, development governance and the Anti-Hamster Protocol.
2. Do not create additional governance frameworks, administrative procedures, audit systems or planning documents unless a demonstrated substantive blocker makes them necessary.
3. Apply previously approved Foundation principles and mechanical decisions directly. Do not repeatedly return established decisions to the owner for approval.
4. Consolidate genuinely unresolved mechanical decisions into a single decision package for each authorized development scope, with clear recommendations and consequences.
5. Once a mechanical package is authorized, implement it completely. Continue through all authorized independent work without stopping after individual files, commits or minor development steps.
6. Preserve all approved mechanics, source material, terminology, identifiers, numerical values, audience classifications and dependencies.
7. Document all approved mechanics in full: complete procedures, tables, exceptions, examples, prerequisites, outcomes and applicable cross-system relationships. Summaries must not replace authoritative mechanical content.
8. Update applicable existing registers, indexes, development records and cross-references during implementation. Do not create competing documentation systems.
9. Perform targeted dependency and compatibility checks. Do not repeat broad audits of accepted mechanics unless new evidence identifies a substantive problem.
10. Verify each completed package for substantive completeness, consistency, paper executability and cross-system integration. Successful automated tests or commits alone do not establish completion.
11. Submit completed packages for independent verification. Correct identified deficiencies through targeted remediation rather than restarting the entire development cycle.
12. Preserve all existing owner approval and phase acceptance gates. This directive does not independently authorize unresolved mechanics, override approved decisions or waive required verification.
13. Where compatible packages share dependencies, propose consolidated implementation and verification to reduce duplicated work.
14. Place unrelated ideas, optional improvements and nonblocking research in the existing parking lot ([Development Parking Lot](Development/Development%20Parking%20Lot.md)).

**Reporting requirements.** Report only: completed substantive work; decisions genuinely requiring owner approval; mechanical conflicts or blockers; verification results and supporting evidence; repository commits; remaining work; and the next authorized action. Do not repeatedly restate established principles, produce unnecessary readiness assessments or ask for permission to continue work already authorized.

**Completion standard.** A package is complete when its approved mechanical content is fully implemented, documented, committed, integrated, verified and accepted under the existing governance requirements. The objective is to finish the Foundation, not continually refine the process for finishing the Foundation.

**Simplified development workflow (governs the remaining Phase 2 development).**
1. **Discuss:** identify genuinely unresolved mechanical decisions, present recommendations and discuss them with the owner.
2. **Approve:** obtain owner approval of the decisions and implementation scope.
3. **Implement:** implement the entire approved scope, document everything in full, update existing registers and commit to main.
4. **Verify:** perform one consolidated verification of substantive completeness, accuracy and integration. Correct actual deficiencies through targeted remediation.
5. **Continue:** satisfy the existing acceptance gate and proceed to the next authorized development assignment.

**Binding operational clarifications.**
- Owner approval authorizes implementation, complete documentation, applicable register updates and commits unless the owner expressly restricts the authorization.
- Do not request separate approval to document an already approved decision.
- Previously approved mechanics, numerical values and principles do not require repeated approval.
- Routine implementation decisions concerning identifiers, file placement, formatting, cross-references and register maintenance are delegated within established repository standards.
- New mechanical rules, numerical values, mechanical exceptions and changes to approved mechanics require owner approval.
- Do not stop for individual files, intermediate commits, minor editorial corrections or routine implementation decisions.
- Consolidate compatible development assignments where the approved dependency sequence permits.
- Do not create multiple audits, readiness assessments or redundant administrative verification stages.
- Do not expand acceptance criteria without substantive justification.
- Distinguish substantive mechanical deficiencies from nonblocking editorial improvements.
- Human playtesting, setting-specific numerical calibration, physical print/readability and human onboarding tests belong to derived-game validation (CF-309, CF-311). Applicable universal mechanical checks and digital paper-play usability verification remain Foundation validation activities.
- Maintain existing owner authority, independent verification and acceptance requirements.

**Further acceleration (owner-approved 2026-12-24 23:12Z, CF-171).** The owner extended this directive with the following requirements. They narrow no earlier requirement and waive no gate.
1. Consolidate genuinely unresolved mechanical decisions across compatible development packages into a single owner approval cycle.
2. Apply previously approved mechanics directly without requesting approval again.
3. Complete authorized packages continuously in dependency order.
4. Consolidate implementation reports, independent verification and acceptance wherever dependencies permit.
5. Stop only for genuine unresolved mechanical decisions, mandatory dependency gates or substantive blockers.
6. Preserve complete authoritative documentation, source material, integration integrity and existing owner authority.
7. Prepare subsequent decision packages while authorized implementation is underway, without modifying mechanics prematurely.
8. Do not create additional administrative frameworks, readiness assessments or redundant audits.

The objective is substantive completion of Phase 2, not individual package administration. The approved dependency sequence and every owner approval and acceptance gate continue to apply: a consolidated cycle may include only packages whose dependencies are accepted.

**Operating principle: one approval cycle, one implementation cycle, one consolidated verification.**

Guiding principle: Build it right. Build it to last. Finish the game, not the process for building the game. Build the foundation once. Build each game upon it.

## 12. Adaptive Metacognitive Framework (AMF) — mandatory for AI builders

Owner-approved activation (2026-12-29). Apply the full AMF in every interaction, recommendation, decision and action. The authoritative protocol and correction register live in [Stormchyld2/adaptive-metacognitive-framework](https://github.com/Stormchyld2/adaptive-metacognitive-framework). AMF supplements, and does not replace, these project instructions, approved decisions, source authority, verification and acceptance gates.

- Before responding or acting, retrieve the current applicable project `AGENTS.md`, AMF repository `AGENTS.md`, `AMF.md`, applicable profile, `AMF-REGISTER.json`, and matching correction records (including recurrence history). Use an authorized, current local checkout when offline; otherwise use available authorized repository access. Record the revisions consulted in substantive work evidence.
- Perform all eight prospective behavioral scans: **A. Intent; B. Authority; C. Instructions and prerequisites; D. Experiential memory; E. Assumptions and bias; F. Capabilities and evidence; G. Consequences; H. Corrective compliance.** Apply the full questions in `AMF.md`, adjusting depth to task complexity without omitting applicable checks. Resolve deficiencies before the affected action; continue unaffected authorized work.
- Monitor execution, reapply relevant checks when circumstances change, and perform the full post-action verification before reporting completion. Verify actual results, scope, source preservation, prerequisites, applicable corrections, evidence, and unresolved deficiencies.
- For each consequential mistake, retrieve the relevant prior corrections and perform the complete seven-question analysis: (1) What did I do? (2) Why did I do it? (3) What assumption or behavioral tendency contributed to the mistake? (4) Was this a previously identified failure? (5) What underlying principle should govern my future behavior? (6) What concrete preventive action should I take? (7) How can we verify that the correction is being applied?
- Preserve the full correction analysis and evidence in the authorized AMF persistent register using its Markdown and JSON/JSONL conventions. Distinguish observed facts from inferred causes; mark unknown recurrence as unknown. Reopen recurring corrections, strengthen preventive actions, preserve history, and reintegrate them into future scans. Do not claim persistence, retrieval, compliance or effectiveness without supporting evidence.
- Operate silently by default; disclose consequential failures, unavailable prerequisites, unresolved deficiencies and unverified work. If retrieval is unavailable, apply available instructions and disclose the limitation when consequential; do not fabricate compliance or block unrelated authorized work. Respect owner authority, including scope, repository visibility, licensing, publication and release decisions.
- This is a development-agent behavioral protocol, not a new product feature, runtime internet requirement, administrative approval gate, or assertion of consciousness. Do not introduce an AMF runtime dependency, database or additional project governance process. AMF-Lite is reserved for the separately authorized LoreKeeper runtime profile; it does not replace the full builder protocol.
