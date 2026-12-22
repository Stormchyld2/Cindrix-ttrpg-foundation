# Decision Management
Record explicit owner decisions with stable IDs, rationale, scope, affected documents and implementation references. Assess impact proportionally before changes: dependencies, approvals and targeted verification. Trace requirements from approval to implementation, evidence and closure. Remove superseded active wording in the same change; retain history through Git and linked records. Master Register is chronological, not a duplicate of specialist records.

## Proportional change procedure
1. Identify decision or requirement ID, scope, authority and current revision.
2. Identify affected content, inbound and outbound dependencies, audience, approvals, terminology, records and publication assets. Classify impact as administrative, local editorial, cross-document, or substantive design/authority change. A local edit needs only affected checks; cross-document changes require dependency reconciliation; substantive design changes require explicit owner authority and relevant mechanical or setting verification.
3. Record expected acceptance criteria and unresolved dependencies in Change Register before substantive edits. Implement authorized changes together with dependent corrections; preserve unrelated content.
4. Verify actual changed content and affected references, record owner authorization, implementation evidence, revision and verification results, and update statuses. Reopen only affected verified work when evidence warrants. Escalate unauthorized scope or ambiguous authority; continue independent work.

## Identifier namespaces (Cindrix)

Each existing namespace is preserved and no identifier is ever reused:

| Namespace | Meaning | Where recorded |
|---|---|---|
| TF-### | Template-maintenance approvals of the inherited organizational framework v1.0 (not Cindrix mechanical approvals) | Decision Register, inherited provenance section; originals in the archived Template History |
| U##-## (package U##) | Owner-approved Foundation mechanical packages and decisions | Phase 1 Owner Approval Register |
| OD, DR, RF, D-P | Decision identifiers cited from the Blackbox Protocol source records | Cited in rule files; only those with their own entry are recorded in Phase 1 records |
| CF-### | Cindrix repository and organizational decisions | Decision Register |
| IS-### | Issue Register findings | Issue Register |
| CM-#### | Cindrix Master Register entries (MR-0001 to MR-0010 are the preserved template-maintenance entries and are not reused) | Master Register |
| OQ-# | Open owner questions awaiting an owner answer; not decisions | Decision Register |
| CH-####, DL-####, EX-###, CAN-###, TM-### | Change Register, Development Log, Extraction Register, Canon Register and Terminology Register entries | The named register |

Approval classification (Approved, Proposed, Provisional, Superseded) is distinct from implementation status and verification status; the three are recorded separately.
