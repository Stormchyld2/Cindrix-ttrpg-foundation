# Controlled Extraction Protocols

Version 1.0 — 2026-12-13. Owner-authorized controlling document for future TTRPG foundation extraction. Read alongside AGENTS.md; reconcile any conflict before execution. This document establishes future procedure, not authorization to begin extraction.

**Status notice (2026-12-22):** the original text below is preserved unchanged. Section 6 records which provisions the owner's later decisions superseded; where it conflicts with sections 1 and 4, section 6 governs.

## 1. Repository responsibilities
- ttrpg-foundations: development governance, reusable templates and proven workflows.
- Blackbox-Protocol-Tabletop: complete original game, its mechanics, setting and canon.
- Cindrix-TTRPG-Foundation: intended reusable genre-independent tabletop mechanics.

## 2. Entry gate
Complete and obtain owner approval of the authoritative Blackbox Protocol tabletop baseline before extraction. Pin the approved source revision. Obtain explicit authorization for the extraction assignment, destination and permitted source access. Human playtesting remains a separate owner-led activity under AGENTS.md; do not misrepresent its status.

## 3. Controlled extraction
1. Inventory reusable mechanics by subject and identify their source authority, approval status, dependencies and genre assumptions.
2. Classify each subject as universal, configurable, genre-specific module or source-game-only content. Record ambiguous classifications for owner decision.
3. Copy authorized material into the agreed destination structure; never remove or modify original game content as part of extraction.
4. Preserve complete abstract tabletop procedures, tables, values, identifiers, dependencies and provenance. Do not transfer sensitive operational material or software implementation.
5. Separate universal mechanics from setting-specific assumptions. Parameterize only where justified; do not silently redesign, rebalance or change approved mechanics. Treat new generalizations as proposals until authorized.
6. Verify each extraction against its pinned source and record disposition in one extraction register. Resolve missing dependencies and contradictions before closure. Keep one authoritative location per subject.
7. Validate the extracted foundation independently as an executable paper ruleset. Verify that the original game remains unchanged.

## 4. Subsequent expansion
Only after extraction and reconciliation are complete, and with separate owner authorization, develop additional genre modules such as magic, fantasy and science fiction. Keep genre modules distinct from universal mechanics and verify their interfaces and dependencies. Do not require software for tabletop execution.

## 5. Acceptance and governance
Apply AGENTS.md phase gates, Anti-Hamster Protocol, five-question completeness audit and evidence requirements. Verify source fidelity separately from destination completeness. Preserve provisional classifications. Do not equate green tests or record counts with substantive completion. Obtain owner approval before declaring the foundation authoritative or beginning dependent game development.

The long-term objective is to enable creation of a new genre-specific tabletop game in approximately two to three days, with most effort devoted to setting, history and worldbuilding rather than rebuilding mechanics. This is a design target, not a demonstrated capability or guaranteed schedule.

Maintain this document as current controlling guidance: integrate proven improvements, remove superseded wording and reconcile conflicts immediately with AGENTS.md. Preserve history in Git. No extraction or Cindrix development is authorized by creation of this document.

## 6. Status under the owner's decisions of 2026-12-22

Added by the Cindrix organizational integration (decision CF-002). The text of sections 1 to 5 above is the original and is retained for provenance; this section states what has changed.

- **Section 1 (repository responsibilities) is superseded.** Cindrix-ttrpg-foundation is now the single authoritative reusable tabletop RPG development template and contains both the complete organizational framework and the universal mechanical Foundation. Stormchyld2/ttrpg-foundations remains the accepted historical source of the organizational framework (v1.0) and is unchanged. Blackbox-Protocol-Tabletop remains the origin of the extracted mechanics. The earlier direction of transferring completed Cindrix mechanics into ttrpg-foundations is superseded.
- **Section 4 (subsequent expansion) is superseded in sequencing.** Development of the Foundation follows the Foundation Development Roadmap (packages U01 to U21 and E01 to E18), as updated under the same decisions. Genre-specific modules remain distinct from universal mechanics.
- **Section 3, step 6 (one extraction register)** is satisfied by Development/EXTRACTION-REGISTER.md, which records the known extraction events and their source pins.
- **Section 2 (entry gate).** The extraction of 2026-12-16 is recorded in the Extraction Register. No record of the owner's approval of the pinned Blackbox baseline has been located in this repository; the question is treated as unresolved and is not assumed in the owner's favor. The organizational integration performed no extraction and did not read or modify any Blackbox Protocol repository.
- Sections 2, 3 and 5 otherwise remain controlling for any future extraction. Mechanical remediation and source recovery are separately authorized assignments.
