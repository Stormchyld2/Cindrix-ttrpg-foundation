# U21 Combat Timing Correction

> **U21 was formally accepted by the owner and closed on 2026-12-24 (CF-103), after Atlas's independent verification at `b2c1fa5`.** See [Final Independent Verification and Formal Owner Acceptance](Formal%20Owner%20Acceptance.md). Statements below that verification or acceptance is pending describe the position before that.

> **Later the same day:** Atlas completed independent verification at `3c76dd4` and confirmed both readings in section 4 (CF-102). See [Final Reconciliation and Independent Verification](Final%20Reconciliation%20and%20Independent%20Verification.md). The text below records the position before that.

## 1. Status

The owner's directive of 2026-12-24 (17:12Z) resolves the joining conflict that U21 returned for review, adds two timing clarifications, and accepts the thirteen implementation judgments and the shortage conversion as implemented. Records: CF-097 to CF-100, CH-0039, DL-0050, CM-0026.

**U21 remains implemented and self-verified, awaiting Atlas's independent verification and formal owner acceptance. It is not closed.** The checks below are self-verification by the implementing agent, not independent verification or human playtesting.

Starting revision: `e2e772e95a1c4ce783aedfefe47410b9171a87a8`. No owner commit had landed since.

## 2. The original conflict

F11 4.4 said that a returning participant should "roll again as a joiner", and that a joiner acts "with a full action budget". Read literally, someone could act, leave, return in the same round on a lower score and take a second full turn. F11 section 4 allows one main action, one movement allowance and one reaction per round. The [first U21 report](Implementation%20and%20Verification.md#5-the-d10-actions-and-joining) kept the wording, marked it as under review and let section 4 control.

## 3. Approved wording now in force

[Time and Actions, F11 4.4](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#44-joining-and-leaving-mid-encounter), complete:

> *Approved working procedure, playtest required (U21-D10, CF-088; completed by CF-097 and CF-098).*
>
> **The round owns the budget.** A participant's action budget belongs to the combat round, not to their continuous membership in the encounter. Leaving, returning, becoming aware or changing initiative position does not replenish an action budget within the same round.
>
> **Joining for the first time.** A participant who is not yet in the initiative order and arrives, becomes aware or is drawn in **rolls initiative when they join**: D20 + IM (4.1).
>
> - If their position has not passed, they act in that position this round.
> - If it has passed, their first turn comes in the next round.
> - Ties are settled by 4.1.
>
> **Leaving.** A participant who leaves or is removed is dropped from the order. A participant who is unable to act skips their turn but has not left.
>
> **Returning.** A participant who left rolls initiative again, as a joiner. A participant who never left keeps their original score.
>
> - They keep only the **unused** part of this round's budget. Whatever they spent before leaving stays spent.
> - If they have already taken their turn this round, they get no other turn this round. A turn during which they left counts as taken.
> - If they have not taken their turn, they may act in the new position if it has not passed, using what remains of their budget.
> - If no eligible position remains, they wait for the next round.
>
> Returning in the same round never gives a second turn, or an extra main action, movement allowance or reaction, however often someone leaves and comes back. The budget renews only at the normal round boundary (section 4). Nobody acts retrospectively.
>
> **Reacting before the first turn.** A participant who has just joined or returned may use an existing reaction before their turn if all of these are true:
>
> - they are aware of what triggers it;
> - they meet that reaction's own requirements;
> - the governing rules otherwise allow it;
> - they have not already used their reaction this round.
>
> It is the round's one reaction. Taking their turn does not restore it. Joining or returning never grants a reaction by itself.
>
> **Becoming aware when already in the order.** The participant keeps their initiative score. Becoming aware gives no new roll, no extra turn, no restored action or reaction and no retrospective action, and it does not bring the Proposed surprise procedure (4.2) into play. From then on they may use whatever eligible actions and reaction they have left, at the usual times. Until they are aware, they cannot react.
>
> *Example.* Mara acts on 15, runs out of the room and comes back in the same round, rolling 6. She has had her turn, so she does not act on 6. If her reaction is unspent, she can still dodge. Next round she acts on 6 with a full budget.

## 4. How the three timing issues are settled

| Issue | Settled as | Record |
|---|---|---|
| Returning in the same round | The budget belongs to the round. Only its unused part remains, and nobody takes a second turn | CF-097 |
| Reacting before the first turn | Allowed with the round's one reaction, if the participant is aware and the reaction's own requirements are met. The first turn does not restore it | CF-098 |
| Becoming aware when already in the order | The score stays. No new roll, turn, restored action or retrospective action | CF-098 |

**Classification.** Joining and returning to combat is an approved working procedure, playtest required; the under-review mark is gone. Help, basic Take cover, Use item, and Operate or interact stay approved. Aim, the dedicated Hide action, the special surprise procedure, Hunker down, Delay and Ready stay Proposed and unused.

**Two readings to check.** The directive does not say these in so many words:

1. A turn during which the participant left counts as taken. Otherwise leaving halfway through a turn would create a second one. Any main action they had not used then has no turn left to be used in, and it expires as usual.
2. A participant who returns before their turn may also react, on the same conditions as a new arrival.

## 5. Accepted implementation judgments (CF-099)

The owner accepts all thirteen as implemented:

1. One authoritative 71-row module configuration table.
2. Module agreement without a mandatory formal Session Zero.
3. Persistent pressure conditions independently elective in any preset.
4. Ammunition accounting overrides require Custom where they override a preset-defined procedure.
5. Functional objectives and skill disuse overrides follow the same Custom classification.
6. Obsolete fallbacks archived where approved conditional procedures now govern.
7. Ordinary awareness clarified using existing approved mechanics.
8. Misleading active surprise references corrected.
9. Two more stale approval classifications corrected (Disease and Travel).
10. Duplicate Survival preset table archived.
11. Genre-neutral tone wording.
12. Existing actual-stock and agreed-quote rules used as the F18C fallback.
13. Quick Start and Casual use the Standard whole-day shortage method.

## 6. Accepted shortage conversion (CF-100)

The owner accepts the D12 conversion as documented in [Survival](../../../Rules%20and%20Mechanics/Survival.md#b05-reverse): B = max(0, D − 0.25 × R), food and water separate. Remaining recovery time is preserved, while ongoing penalties may differ under the new method. The example of two outstanding water shortage days and three eligible recovery days becoming 1.25 is accepted. Stamina losses, injuries and consequences already incurred stand. Survival was not changed by this correction.

## 7. Archived source

[U21 Combat Timing Correction](../../../Archive/Superseded%20Material/U21%20Combat%20Timing%20Correction.md) holds 6 passages (10 lines) from the starting revision: the complete joining wording (Time and Actions, lines 338 to 342) and five status or label lines. All 6 match their source and checksums. The first U21 archives are unchanged.

## 8. Worked examples

Numbers are initiative positions; the highest acts first.

| # | Situation | Result | Check |
|---|---|---|---|
| 1 | First arrival. Current turn 12, rolls 8 | Acts on 8 this round, one turn, full budget | Pass |
| 2 | First arrival. Current turn 12, rolls 16 | No turn this round; first turn on 16 next round | Pass |
| 3 | Acts on 15 (main and movement), leaves, returns on 6 | No second turn; reaction still available if unspent | Pass |
| 4 | Score 9, carried out at 14 before acting, returns on 7 | Acts once on 7 with the full unspent budget | Pass |
| 5 | Leaves before acting; returns on 11 when the current turn is 5 | No turn this round; acts on 11 next round. Unused actions expire | Pass |
| 6 | Acts and leaves in round 1; returns in round 2 at 13, rolls 10 | Acts on 10 in round 2 with the round 2 budget | Pass |
| 7 | Acts on 18, then leaves and returns three times, rolling 12, 8 and 3 | One turn in total; nothing renews | Pass |
| 8 | (a) Uses only movement on 15 to run out, returns on 4. (b) Movement already spent before a turn that has not come, returns on 7 | (a) The turn is taken, so the unused main action has no turn left and expires. (b) Acts on 7 with a main action only; converting it to movement is still allowed | Pass |
| 9 | Dodges at 14, leaves, returns on 7 | Takes its turn on 7; no reaction before or after it this round | Pass |
| 10 | New arrival, aware, attacked before its turn on 8 | May dodge, then takes its turn on 8 | Pass |
| 11 | The same arrival is attacked again after its turn | No second reaction; the turn did not restore it | Pass |
| 12 | In the order on 10, becomes aware at 14, or later at 4 | Keeps 10 with no new roll. At 14 the turn is still to come. At 4 it has passed: no replacement turn, only an unspent reaction | Pass |
| 13 | Unaware and attacked; then aware and attacked again | Cannot react to the first; may react to the second with the unspent reaction | Pass |
| 14 | Score 13, away from 16 until 6, returns on 9 | Nothing that passed is made up; next turn is next round | Pass |
| 15 | Everything spent in round 1, back on 6; round 2 begins | One main action, movement and reaction at the boundary, not before; acts on 6 | Pass |
| 16 | An arrival tries to hold its action, or attacks someone unaware | No Delay or Ready. No lost turn, free round or automatic hit; the target simply cannot react to what it has not noticed | Pass |
| 17 | 20,000 random rounds of leaving, returning and reacting | Never more than one turn or one reaction in a round | Pass |

Rows 1 to 16 are the cases the owner listed. Row 17 is an added stress check. The results come from a small script that models the written rule, plus a text check for row 16. They show that the rule respects the action economy, not how it plays.

## 9. Other checks

- The 31 desk examples and 21 targeted checks from the first report pass again.
- No rules line changed except the archived ones and their replacements. No approved, provisional or Proposed number changed.
- No new broken link or anchor. The section heading and its inbound links are unchanged.
- The module table still has 71 rows, and the Proposed actions keep their status.

## 10. Outstanding

- Atlas's independent verification and formal owner acceptance of U21.
- Human playtesting and calibration, including joining, returning and early reactions at the table, and everything listed in the [first report](Implementation%20and%20Verification.md#13-outstanding).
