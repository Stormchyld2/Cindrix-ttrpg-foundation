# Audit and Validation Protocols
Apply AGENTS.md Anti-Hamster Protocol. For each applicable subsystem verify existence, completeness, consistency, executability and integration. Record structural, mechanical, procedural, integration and usability evidence; distinguish actual human playtesting from simulated scenarios. Give findings stable IDs, evidence, acceptance criteria and disposition. Audit once, remediate, verify; reopen only for material change or evidence of deficiency. CI is supporting evidence only. Formal closure requires owner acceptance. Record unperformed tests and their disposition.

## Verification framework and independence

Apply the five-question verification framework to every package: (1) Does the required material exist? (2) Is it complete? (3) Is it internally consistent? (4) Is it executable or usable as intended? (5) Is it properly integrated with related systems? Successful automated checks alone do not establish substantive completeness.

Distinguish implementation self-verification from independent verification. A second pass by the agent that implemented the work is self-verification. Provide enough evidence (revision, files, commands, comparison results) for a separate reviewer to verify the work independently. Distinguish desk verification, cross-system integration verification and human playtesting; never record one as another.

Verification evidence is recorded in Validation/ (Mechanical Verification, Playtesting, Release Acceptance). The existing playtest package is Game Master/Human Playtest.md; retain it for derived-game use. As directed by the owner (CF-309), human playtesting and setting-dependent calibration are not Foundation acceptance gates. No human playtest has been recorded. Applicable universal desk validation and targeted mechanical balance checks still apply.
