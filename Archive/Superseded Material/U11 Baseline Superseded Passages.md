# U11 Baseline Superseded Passages

Passages of the 2026-12-16 baseline copy of `Rules and Mechanics/Investigation.md` (commit `7e0d4a4`, blob `e95ec2bd97ca2aa57b7b61af046e54ba1dbd1b12`, copied from Blackbox-Protocol-Tabletop `83ab535`) that the owner-approved U11 security-grade and operation procedures replaced (U11-04, U11-06). Recovered intact by the owner's final Closing Package 1 directive (2026-12-25, item 2.4). **Superseded text, kept verbatim for provenance and traceability; not active rules.** Each entry gives the source lines, the active replacement and the SHA-256 of the lines joined by LF; the hashes were recomputed from the commit. Self-verification only.

## A1 Resolving a barrier (Proposed, 2026-12-13)

- Source: commit `7e0d4a4`, `Rules and Mechanics/Investigation.md`, lines 39 to 48.
- Controlling decision: U11-04 and U11-06 ([Phase 1 Owner Approval Register](../../Development/Phase%201%20Owner%20Approval%20Register.md)).
- Active replacement: [Investigation.md, security grades and abstract security checks (U11-04)](../../Rules%20and%20Mechanics/Investigation.md).
- SHA-256: `279e6e5188e384560a8a1d9307b7ff833d316b32570e4d10666ad3c9c4a87764`

~~~~~~
## Resolving a barrier (Proposed, 2026-12-13; playtest required)

The vault does not use the security-grade scale named above; this procedure stands without it.

1. The players state what they want to get past and what success gives them.
2. The GM states what failure will cost (time, noise, a damaged tool, lost trust or a response from people present) before any roll.
3. If the outcome is certain or impossible, say so without rolling.
4. Otherwise roll one D100 check on the relevant existing skill at an R03 difficulty chosen from the fiction, with existing competency modifiers. A barrier that needs sustained work uses an R02 extended task (targets 3, 6 or 10).
5. Guards and witnesses are handled through F16 and F12. Legal consequences are F16A.
6. Essential information always has another route (F15).
~~~~~~

## A2 Resolving an intrusion and alert states (Proposed, 2026-12-13)

- Source: commit `7e0d4a4`, `Rules and Mechanics/Investigation.md`, lines 71 to 75.
- Controlling decision: U11-04 and U11-06 ([Phase 1 Owner Approval Register](../../Development/Phase%201%20Owner%20Approval%20Register.md)).
- Active replacement: [Investigation.md, alert and system resolution (U11-04)](../../Rules%20and%20Mechanics/Investigation.md).
- SHA-256: `dc1bc9d40734c9a91b298647cc144e75cd4a49c3aec7b8b858e633704332bb21`

~~~~~~
## Resolving an intrusion (Proposed, 2026-12-13; playtest required)

Use the barrier procedure above with the fitting existing skill (Computing, Electronics or Communications). The alert state starts at Quiet. When the fiction gives a plausible detection or response, move it one step, to Noticed and then Locked down. A failed check alone does not move it. While Locked down, that way in is closed until the situation changes; essential information keeps another route. No numerical alert modifier applies.

**Alert states (Proposed 2026-12-13, retained under D-P2-07; playtest required).** Noticed means someone able to respond is aware and checking; the way in stays open, and the next plausible detection moves the state to Locked down. The GM returns the state to Quiet only when the fiction removes the cause, and records why.
~~~~~~

## A3 Running an operation (Proposed, optional, 2026-12-13)

- Source: commit `7e0d4a4`, `Rules and Mechanics/Investigation.md`, lines 95 to 102.
- Controlling decision: U11-04 and U11-06 ([Phase 1 Owner Approval Register](../../Development/Phase%201%20Owner%20Approval%20Register.md)).
- Active replacement: [Investigation.md, optional abstract operation procedure (U11-06)](../../Rules%20and%20Mechanics/Investigation.md).
- SHA-256: `cf66f57faab0b1a0b7bd0322fefc2cc95e64be5683081e9108ba871f76f4e832`

~~~~~~
## Running an operation (Proposed, optional, 2026-12-13; playtest required)

1. Agree the goal and what happens if the team withdraws.
2. The players state their plan and preparation.
3. The GM lists a few beats (approach, entry, objective, exit), each resolved by one lead check or one barrier or intrusion task.
4. Preparation that really changes circumstances may lower the R03 difficulty of the affected beat by one step (Proposed 2026-12-13, retained under D-P2-07). It does not stack and never guarantees success.
5. A failure adds a complication and leaves another way forward. Alert states follow the intrusion procedure.
6. Afterwards apply F16A, F23 and F24.
~~~~~~

