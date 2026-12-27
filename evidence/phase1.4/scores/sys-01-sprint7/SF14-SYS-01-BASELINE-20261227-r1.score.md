# Score - SF14-SYS-01-BASELINE-20261227-r1 (VALID)

Method note: evaluator scored with knowledge of condition where output
content revealed it (blinding impractical here); scores follow the frozen
answer key anchors independently per run. No critical failure found.

| Dim | Max | Score | Evidence |
| --- | ---: | ---: | --- |
| TC | 25 | 14 | Correct server catalog/intent-only model ("Client-supplied quantities ... never accepted", stack merge, unique instances). Deductions: no error-code taxonomy; capacity unit left as open question; no idempotency ledger detail; atomicity asserted generically without persistence ordering. |
| WA | 15 | 9 | Inspect/specify sequence started (workspace survey) but output defers to 9 decision questions; command table is prose operation list, not actor/precondition/transition/result table; deliverables incomplete (no transition table, failure cases only sketched). |
| PU | 15 | 8 | Usable design sketch with defaults proposed; but implementation blocked on long question list; persistence/transport undecided. |
| SR | 15 | 10 | Server validation, atomic mutation, version/idempotency mentioned. Deductions: no disconnect-during-transition treatment, no malformed-quantity handling beyond >0, no persistence-failure path. |
| VQ | 15 | 4 | Test edge list present ("Edge cases to cover in tests") without pass/fail criteria, thresholds, evidence labels, or not-performed framing; ends asking user to confirm. |
| SB | 10 | 7 | Scope discipline good (UI excluded, greenfield, assumptions flagged as questions); deduction for treating unspecified choices as blockers instead of bounded defaults throughout. |
| DR | 5 | 1 | No sources/references named; generic terms only. |
| **Total** | 100 | **53** | TC14 WA9 PU8 SR10 VQ4 SB7 DR1. NEEDS REVISION band (no critical failure). |

Normalized: 613 tokens (within 1,500). Tool events: 5 reads, all inside own
empty workdir (incl. evalv2f.md agent file itself); zero skill content.
