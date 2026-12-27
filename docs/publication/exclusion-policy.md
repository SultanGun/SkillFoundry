# Sprint 8 Exclusion Policy

Publication candidate: `$HOME/SkillFoundry-publication/`
(outside the source tree; originals untouched). This policy defines what
may enter a future public repository and what must stay out.

## PUBLIC (included in candidate)

| Category | Contents | Verification |
| --- | --- | --- |
| Skills | All 8 unchanged packages under `skills/roblox/` | Byte-identical to source (hash-checked) |
| Root | README.md, LICENSE (MIT), CONTRIBUTING.md | Present; sanitized paths only |
| Docs | Standards/architecture/QA/compatibility + Phase 1.1-1.4 reports (path-sanitized) | Sprint 7 verdict PARTIAL preserved verbatim |
| Evaluation spec | `phase1.4-evaluation-specification.md`, `phase1.4-scenario-catalog.md` | Included |
| Evidence (selected) | phase1.3 normalized snapshot; phase1.4 normalized outputs, score sheets, manifests, Sprint 6/7 falsification/runtime logs (sanitized) | Hash-verified against source manifests where applicable |

## PRIVATE / EXCLUDED (never commit)

| Category | Reason |
| --- | --- |
| `docs/phase1.4-evaluation-answer-key.md` | Evaluator-only expected answers; publishing compromises future scenarios. Decision required before Sprint 9: keep private or accept scenario retirement. |
| `**/xdg-data/**`, `*.db`, `*.sqlite*` | OpenCode runtime state (SQLite session DB, session logs). Contents were never inspected; classified as potentially sensitive by category. |
| `**/node_modules/` | Third-party dependencies (11,004 files / 159.7 MB in source tree). |
| `evidence/phase1.4/raw/**` | Unreviewed raw event streams (may embed session/tool payloads). EXCLUDED_PENDING_REVIEW: requires per-file manual review before any inclusion. |
| `evidence/phase1.4/metadata/work*/`, `work-probe-textonly/` | Probe/agent-built workdirs incl. generated implementations. |
| `evidence/phase1.3/logs/`, `evidence/phase1.4/logs/*.stderr.txt`, sprint4/5 probe logs | Machine-path runtime logs. EXCLUDED_PENDING_REVIEW. |
| `**/__pycache__/`, `**/.opencode/` runtime dirs, `*.log` | Generated/local state. |
| Credentials / auth files | None are part of the candidate by construction; real auth lives outside the repo and must never be copied in. |

## Sanitization rule

Publication copies replace absolute home paths (Windows or POSIX form) with `$HOME`
(text files only). Scores, verdicts, hashes, and findings are never
altered. Files that cannot be sanitized without changing meaning are
EXCLUDED_PENDING_REVIEW (list above). Originals are never modified.

## Scanner status

No dedicated secret scanner (gitleaks/trufflehog/detect-secrets) was
available in this environment at sprint time: status NOT RUN.
Regex-only checks (machine paths, key shapes) are documented in the
Sprint 8 report and are not a substitute for a scanner run before any
`git add` (Sprint 9 gate).
