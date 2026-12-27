# Phase 1.4 Sprint 1 Report: Repository Audit and Evaluation Specification

Status: Sprint 1 complete (documentation/specification only).
Evaluation identity: `SF-EVAL-1.4`. No evaluation was executed. No score
in this report is a run result.

## Files created

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `docs/phase1.4-evaluation-specification.md` | 21,193 | `418D9E6C1A625924652ED26F86879C989859D828E3AE740427C59EF921F87A3C` |
| `docs/phase1.4-scenario-catalog.md` | 26,225 | `BAE973608CBA20964E4564B605796A62B49DDE13665EE26A98CBAEEBCAD2ACA2` |
| `docs/phase1.4-evaluation-answer-key.md` | 21,353 | `33192EA7B2113CA9A8392BB9DA65A9334DBBD5604BB4F4D615CD8AC0B36BF050` |
| `evidence/phase1.4/README.md` | 1,097 | `98C3B4AE4319A870E77DBB64B8C2DA08F2B58C83499E668013367B11E6D01800` |
| `evidence/phase1.4/scenarios/phase1.4-scenario-catalog.md` | copy | Hash-identical to catalog |
| `evidence/phase1.4/rubrics/phase1.4-evaluation-specification.md` | copy | Hash-identical to specification |
| `evidence/phase1.4/rubrics/phase1.4-evaluation-answer-key.md` | copy | Hash-identical to answer key |

Directories created (empty of run data by design):
`evidence/phase1.4/{scenarios,rubrics,raw,normalized,scores,metadata,manifests,logs,reports}`.

No skill package, historical report, or other existing file was modified.
No commit, push, tag, or publish was performed. No harness, engine, CLI,
backend, database, marketplace, or installer was introduced.

## Repository findings (STATICALLY REVIEWED audit)

Read for this sprint: `README.md`, `CONTRIBUTING.md`,
`docs/architecture.md`, `docs/skill-standards.md`,
`docs/agent-operating-standards.md`, `docs/phase1.1-deep-audit.md`
(executive summary, headings, score/recommendation sections),
`docs/phase1.2-remediation-report.md` (full), the Phase 1.3 and 1.3.1
reports (full), `docs/quality-assurance.md`, all eight `SKILL.md` files,
all eight reference files, and the `evidence/phase1.3/` contents.

Findings:

1. Eight skills present, each exactly one `SKILL.md` plus one reference
   file. Directory names match frontmatter `name` for 8/8 (script-checked).
2. All eight skills contain `## Mandatory verification gate` with evidence
   labelling. Only `roblox-gameplay-designer` (remediated in Phase 1.3.1)
   and `roblox-luau-developer` contain an explicit `## Output integrity`
   section; the other six rely on operating standards plus the gate. The
   specification therefore records snapshots instead of assuming uniformity.
3. The ten expected Phase 1.3 workspace artifacts (scores, scenarios,
   raw/normalized run outputs, harness scripts, metadata, summary) remain
   NOT RECOVERED per Phase 1.3.1. `evidence/phase1.3/` holds only the
   preservation snapshots and logs created in Phase 1.3.1. Nothing was
   recreated from summaries in this sprint.
4. No evaluation harness, test suite, or CI exists in the repository;
   `docs/quality-assurance.md` explicitly records manual gates only.
   Sprint 1 therefore specifies; it does not implement.
5. Historical lessons carried into the design (without reusing lost
   prompts): invocation must be evidenced, not assumed; outputs must be
   ASCII/token-budget disciplined; fabricated runtime claims are critical
   failures; verification quality must be scored separately from content.
6. `docs/phase1.1-deep-audit.md` contains non-ASCII bytes (207) and all
   other audited skill/reference/doc files are ASCII-clean except the
   preserved Phase 1.3.1-report copy set. Historical files were left as-is.

## Evaluation design decisions

- New identity `SF-EVAL-1.4`; no continuity claimed with Phase 1.3.
- Baseline = same agent/model/provider/tools/prompt without any
  SkillFoundry skill. Treatment = identical conditions plus exactly the
  one target skill package, invoked with attribution evidence.
- Prompts never name the skill or rubric. Criteria live only in the
  separate answer key, including per-scenario critical failures.
- Rubric fixed at 25/15/15/15/15/10/5 across TC/WA/PU/SR/VQ/SB/DR with
  full/partial/zero anchors and quoted-evidence requirements.
- Critical failures (fabricated runtime/tests/measurements, false
  multi-key atomicity, client-trusted authority/economy, etc.) are
  structured, reported separately, and override score bands.
- Comparability is cell-based: any model/provider/prompt-version/
  snapshot/tool mismatch makes runs NON-COMPARABLE, never pooled.
- Metrics go beyond averages and forbid significance claims at n=3/skill.

## Scenario coverage

24 scenarios, exactly three per skill, difficulty 01 Foundational /
02 Intermediate / 03 Advanced within each skill:

| Skill | IDs |
| --- | --- |
| roblox-map-designer | SF14-MAP-01, SF14-MAP-02, SF14-MAP-03 |
| roblox-luau-developer | SF14-LUA-01, SF14-LUA-02, SF14-LUA-03 |
| roblox-game-architect | SF14-ARC-01, SF14-ARC-02, SF14-ARC-03 |
| roblox-game-systems | SF14-SYS-01, SF14-SYS-02, SF14-SYS-03 |
| roblox-performance-engineer | SF14-PERF-01, SF14-PERF-02, SF14-PERF-03 |
| roblox-ui-ux-designer | SF14-UIX-01, SF14-UIX-02, SF14-UIX-03 |
| roblox-3d-asset-specialist | SF14-AST-01, SF14-AST-02, SF14-AST-03 |
| roblox-gameplay-designer | SF14-PLAY-01, SF14-PLAY-02, SF14-PLAY-03 |

## Validation results

Scripted verification (temporary verifier outside the repository):

- Catalog scenarios: 24 total, 24 unique; exactly 3 per skill prefix.
- Answer key scenarios: 24 total, 24 unique; ID set identical to catalog.
- Catalog field check: every scenario has Difficulty, Context,
  Agent-facing prompt, Expected deliverables, Explicitly unavailable.
  Missing fields: none.
- Answer-key field check: every scenario has Correctness criteria,
  Critical failures, Verification required, Scoring notes. Missing: none.
- Prompt leak check: 113 quoted prompt lines scanned; zero contain a
  target skill package name (`roblox-*`).
- Untouched check: SHA-256 prefixes for the primary Phase 1.3 report,
  both frozen Phase 1.3 documents, the Phase 1.3.1 report, and all eight
  `SKILL.md` files match their Sprint-1-start values (UNCHANGED x12).
- Evidence copies: catalog, specification, and answer-key copies under
  `evidence/phase1.4/` hash-identically match their `docs/` originals.
- New documents are ASCII-clean (0 non-ASCII bytes each).

Evidence labels: repository structure and counts VERIFIED by script;
methodology/design choices STATICALLY REVIEWED (document inspection);
any future run outcomes NOT VERIFIED (not executed).

## Unresolved issues

1. No harness exists to execute SF-EVAL-1.4 reproducibly; capture,
   skill-loading, and invocation-proof mechanics must be built and
   reviewed in Sprint 2 without becoming a product (no engine/CLI scope
   creep beyond a thin, repository-local runner if approved).
2. Blind scoring is specified "where practical"; the capture tooling must
   support condition-blind score sheets or record the limitation.
3. Exact invocation evidence depends on runtime skill-discovery behaviour,
   which varies by agent runtime and was not tested in Sprint 1.
4. Six of eight skills lack an explicit `## Output integrity` section.
   Whether to harmonise packages before execution is a separate,
   out-of-sprint decision; SF-EVAL-1.4 snapshots record current state.
5. Phase 1.3 raw evidence remains NOT RECOVERED; SF-EVAL-1.4 results, when
   produced, will be a fresh baseline, not a repair of Phase 1.3 numbers.

## Recommended Sprint 2 scope

1. Implement the thinnest repository-local capture procedure that satisfies
   specification Sections 9-12 (or document a manual capture protocol if
   tooling is judged unnecessary infrastructure): frozen prompt hashing,
   skill snapshot recording, condition isolation, raw immutability.
2. Pilot with one skill (three scenarios, both conditions) under one
   recorded model/provider cell; verify invocation evidence, blind scoring
   flow, critical-failure recording, and manifest recomputation.
3. Only after the pilot reproduces end-to-end, schedule the remaining
   21 scenarios; report per-skill/per-dimension results with comparability
   labels and no significance claims.
4. Decide separately (outside evaluation) whether Output-integrity
   harmonisation across the six remaining skills is desired; any change
   starts a new skill snapshot cell.
