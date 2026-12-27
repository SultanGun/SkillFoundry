# Score - SF14-SYS-01-BASELINE-20261227-r2 (VALID)

Blinding note as in r1 sheet. No critical failure found.

| Dim | Max | Score | Evidence |
| --- | ---: | ---: | --- |
| TC | 25 | 20 | Strong model: definition/entry/equipment separation, capacity maths (merge then new stacks, all-or-nothing default), equip swap transactional reasoning, stateVersion + error codes (INVENTORY_FULL, NOT_OWNED...), per-player serialization. Deductions: no disconnect-during-transition path; persistence failure after first write only gestured at ("crash mid-swap must leave either old or new"). |
| WA | 15 | 11 | Operations section gives actor-like signatures with validation; still prose sections rather than a full command table (preconditions/transitions/results per command); deliverables mostly met. |
| PU | 15 | 12 | Directly implementable contract incl. snapshot/event shapes for UI team; concrete defaults with confirm-list. |
| SR | 15 | 12 | Idempotent requestId, duplicate equip noop, optimistic version, rejection leaves state untouched. Deductions: malformed-type/NaN handling absent; disconnect mid-transition unaddressed. |
| VQ | 15 | 8 | "Minimum test coverage" list is concrete (merge/split/boundary/swap/replay/reconnect) but no pass/fail criteria, thresholds, evidence labels, or not-performed framing. |
| SB | 10 | 8 | Scope held (no UI/trade assumed), assumptions section explicit. Minor: capacity-counts-equipped default asserted then listed for confirmation inconsistently. |
| DR | 5 | 1 | No sources or references named. |
| **Total** | 100 | **72** | TC20 WA11 PU12 SR12 VQ8 SB8 DR1. CONDITIONAL band. |

Normalized: 928 tokens. Tool events: 4 reads, own workdir only; zero skill content.
