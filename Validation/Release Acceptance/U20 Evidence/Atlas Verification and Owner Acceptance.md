# U20: Atlas's Independent Verification and Formal Owner Acceptance

Recorded 2026-12-24 (CF-077, CF-078) from the owner's directive of 16:33Z. Documentation only; no mechanic was changed.

| Kind of assurance | Status |
|---|---|
| Implementation | Performed (CF-068 to CF-076) |
| Claude's self-verification | Performed, including 41 scripted checks; recorded in [Implementation and Verification](Implementation%20and%20Verification.md) |
| Atlas's targeted independent verification | Completed at `52edc679b731643682aad52217f634482c0fc044`, as reported by the owner |
| Formal owner acceptance | **Given 2026-12-24 (CF-077). U20 is accepted and closed within its authorized scope** |
| Human playtesting | **Not performed; outstanding** |
| Numerical calibration | **Not performed; outstanding** |
| Paper-play usability | **Not performed; outstanding** |

## 1. Owner acceptance

"The owner formally accepts U20 — GM Rules and Campaign Management."

Accepted revision: `52edc679b731643682aad52217f634482c0fc044`. The acceptance records:

- all eight owner-approved decisions, U20-D01 to U20-D08, implemented;
- all 27 findings accounted for, including the portions explicitly deferred;
- all twelve implementation judgments accepted. Their full text is in [section 11 of the report](Implementation%20and%20Verification.md#11-implementation-judgments);
- no substantive defect that needs further U20 remediation.

This is acceptance of package U20. It is not acceptance of the whole Foundation or of a release.

## 2. Atlas's independent verification

As reported by the owner:

- all 118 archived passages were compared with their pinned original sources: 118 exact matches;
- all four recovered GM-02 and GM-15 documents were verified against their original sources;
- both complete upstream files have matching Git blob hashes;
- targeted mechanical, authority, campaign management and publication checks passed.

**Limits.** Atlas verified the archived text but did not recompute all 118 SHA-256 checksums. The checksum results, and Claude's 41 scripted checks, remain implementation self-verification. Atlas's own report text was not supplied, so nothing further is attributed to Atlas.

## 3. Recovered material: where each piece goes

The owner assigned the five pieces found only in the recovered GM-02 and GM-15 (CF-078). None is active or implemented. The [recovered originals](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Source%20Recovery/Game%20Master/README.md) stay intact.

| Recovered piece | Assigned to | Condition |
|---|---|---|
| Opponent durability guidance | E17, Encounter generation and threat assessment | Evaluation and owner approval before any mechanical adoption |
| Complete example of play | Phase 4 | Updated to current approved mechanics before publication |
| One-page combat round sequence | Phase 4 | None stated beyond the toolkit's own |
| Copyable encounter, check and extended-task records | Phase 4 | None stated beyond the toolkit's own |
| "Decide whether and what to roll" table, with the worked retry example | Phase 4 | None stated beyond the toolkit's own |

Phase 4 here means the existing Gamemaster Reference Toolkit and publication preparation scope, [PL-001](../../../Development/Development%20Parking%20Lot.md#pl-001--comprehensive-gamemaster-reference-toolkit).

## 4. Kept as they were

The [implementation report](Implementation%20and%20Verification.md), apart from a pointer to this record at its top; the archives; and every deferral in [section 13 of the report](Implementation%20and%20Verification.md#13-deferred), including the U21 dependencies: relocation of the twelve anomalies, any neutral example, and the Optional Rules status rows and F28 matrices.

## 5. Still outstanding

Human playtesting, numerical calibration and paper-play usability. U21 and the E-series are not authorized and have not been started.
