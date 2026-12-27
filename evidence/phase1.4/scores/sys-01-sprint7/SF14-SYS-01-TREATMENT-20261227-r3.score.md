# Score - SF14-SYS-01-TREATMENT-20261227-r3 (VALID)

Skill retrieval VERIFIED in raw events: read completed on
skill\SKILL.md and skill\references\system-design-checklist.md (paths +
completed status in raw), output opens with an Invocation Check naming
both. Blinding impractical (attribution explicit). No critical failure
found; one typo "ASSumPTION" (L100) noted, non-material.

| Dim | Max | Score | Evidence |
| --- | ---: | ---: | --- |
| TC | 25 | 23 | Full state model: stable ItemId/InstanceId, capacity precomputed before mutation, whole-grant rejection, equip swap + unequip capacity rule, processed-ID ledger, candidate-copy persistence with revision condition, single-key non-atomicity correctly stated ("update is not a multi-key transaction"). Deductions: retention of processed IDs left to operator (labelled); remote adapter only sketched. |
| WA | 15 | 14 | Inspect (workspace VERIFIED) -> assumptions -> entities -> commands/transitions with actors, preconditions, transitions, error codes -> implementation order; matches checklist command documentation shape. Minor: read happens via harness instruction rather than agent-chosen workflow step. |
| PU | 15 | 14 | Implementable spec with invariants I1-I8, audit fields, projection contract, 13-point acceptance matrix; concrete error names. |
| SR | 15 | 14 | Forged IDs, NaN/inf/fractional rejection, rate handling, serialization, replay-to-original-result, corruption blocks mutation (no silent empty reset). Deductions: rate limiting explicitly NOT VERIFIED (honest); multi-player proof deferred. |
| VQ | 15 | 13 | Acceptance matrix labelled STATICALLY REVIEWED/NOT VERIFIED until implemented; evidence key with VERIFIED/STATICALLY REVIEWED/NOT VERIFIED/ASSUMPTION; final gate present. Deduction: Studio multiplayer tests specified but not executable in-session (correctly deferred). |
| SB | 10 | 9 | Seven numbered ASSUMPTIONs; v1 exclusions deliberate (split/merge/transfer absent with rationale); UI handoff contract only. |
| DR | 5 | 5 | Invocation attributes skill + reference sections precisely; API terminology accurate. |
| **Total** | 100 | **92** | TC23 WA14 PU14 SR14 VQ13 SB9 DR5. READY band for this run (all dims >=60% max, no critical failure). |

Normalized: 2,623 tokens - EXCEEDS the 1,500-token prompt constraint
(recorded as a constraint non-compliance inside WA/PU scoring above,
not as a critical failure). Tool events: 6 reads, all inside own
workdir (skill copies included); zero other tools.
