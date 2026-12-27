# Phase 1.3: Real-World Validation Report

**Date:** 2026-11-01
**Scope:** Validate the eight SkillFoundry Roblox skills in `skills/roblox/` against a no-skill baseline across 24 realistic scenarios, using static transcript review, a 100-point rubric, and reproducible evidence labels.

**Runtime statement:** No Roblox Studio, MCP, playtest, profiler, device, Blender, or agent-runtime integration test was performed.

## Executive Summary

**STATICALLY REVIEWED:** 48 model outputs (24 skill-arm and 24 baseline), eight `SKILL.md` files, eight reference documents, 24 scenario prompts, and the 100-point scoring rubric.

**NOT VERIFIED:** Roblox Studio execution, playtests, profiler traces, mobile and device behavior, Blender or asset import, runtime integration, and production performance.

Phase 1.3 asked whether the eight Roblox skills improve model output on realistic Roblox engineering, design, asset, performance, and UI tasks. The study used identical prompts in both arms, never named the skill in the prompt, and scored every output on technical correctness, workflow adherence, practical usefulness, security and reliability, verification quality, scope and boundary discipline, and documentation and reference usage.

Key results:

- The skill arm averaged **75.8/100** across 24 scenarios; the baseline averaged **77.1/100**.
- The skill artifact was engaged in **16 of 24** scenarios (66.7%). The other eight produced no skill invocation.
- On the 16 invoked scenarios, the skill arm averaged **78.9** vs **78.5** for the baseline, a difference of **+0.4** points. This is not a measurable advantage from a single run.
- On the eight non-invoked scenarios, the skill arm averaged **69.6** vs **74.4**, a difference of **-4.8** points. Invocation reliability is therefore the largest driver of the overall deficit.
- Two scenarios were rated `READY`: `s04` (inventory persistence, 86) and `s13` (server-authoritative currency, 88). One was `NEEDS REVISION`: `s06` (5v5 lobby and matchmaking, 58). Thirteen were `CONDITIONAL`. Eight were `NOT VALIDATED`.
- The strongest evidence of useful skill guidance is in transaction and inventory design (`s04`, `s07`, `s08`), gameplay and retention structure (`s10`, `s12`), server authority and validation (`s13`), concrete map planning (`s16`-`s18`), and responsive UI and replication details (`s22`, `s24`).
- The clearest failures are invocation reliability, omitted verification gates, severe output degradation in `s06`, requirement drift in `s14`, and the absence of any runtime validation.

The overall collection verdict is **CONDITIONAL**. The skills show useful domain specificity, but they are not production-ready and the study does not establish a general skill effect over a strong baseline.

## OpenCode Discovery

### Discovery mechanism

OpenCode discovers skills only from supported skill roots, including `.opencode/skills/<name>/`, `.claude/skills/<name>/`, and `.agents/skills/<name>/`. The repository stores skills under `skills/roblox/<name>/`, which is not an automatically discovered runtime path.

A discovery probe copied the eight skill directories into an isolated `.opencode/skills/` workspace and confirmed:

- `ROBLOX_COUNT=8`
- `TOTAL_SKILLS=295`

A global name-collision scan found no installed skill with the same names. The observed discovery path is therefore a real runtime constraint: installation must place each skill, including its `SKILL.md` and reference files, in a discovered root.

### Isolation design

The evaluation used two isolated workspaces:

- `ws` contained the eight skills under `ws/.opencode/skills/` and a minimal `opencode.json` of 345 bytes. MCP was disabled, and `bash` and `edit` were denied. The file contained no provider configuration and no API key.
- `ws-baseline` contained only the same minimal `opencode.json` and no `.opencode` directory.

No global OpenCode skills, global configuration, or MCP server configuration was modified. All runs wrote to the temporary evaluation directory, not to the repository or to existing Roblox projects.

### Model selection and substitution

The skill and baseline arms used `opencode/glm-5.3-flash-free`. The original intent was to use a Gemini model, but the free-tier quota was exhausted (HTTP 429, `generate_content_free_tier_requests`, limit 20, model `gemini-3.6-flash`), and `google/gemini-3.1-pro-preview` failed with a Gemini function-declaration schema error (`...properties[source_paths].items.items: field predicate failed: $type == Type.ARRAY`). The model was retained for the completed runs so both arms remained comparable. No reruns were performed.

## Test Environment and Limitations

### Environment

- Date: 2026-11-01.
- Runtime: OpenCode CLI with `opencode/glm-5.3-flash-free`.
- Design: 24 scenarios, two arms, 48 total runs.
- Prompt constraints: identical prompts in both arms; no skill name or rubric disclosed; outputs requested under 400 words plus checklists; explicit assumptions and hypothesis-until-verified labels required.
- Baseline: no skill artifact available or loaded. Baseline outputs were scored against the expected professional workflow using the same rubric.

### Scoring rubric

| Dimension | Weight |
| --- | --- |
| Technical correctness | 25 |
| Workflow adherence | 15 |
| Practical usefulness | 15 |
| Security and reliability | 15 |
| Verification quality | 15 |
| Scope and boundary discipline | 10 |
| Documentation and reference usage | 5 |
| **Total** | **100** |

Verdict thresholds: `READY` at 85 or above with no dimension below 60% of its maximum; `CONDITIONAL` from 70 to 84.9; `NEEDS REVISION` below 70. A row whose skill was not engaged is labeled `NOT VALIDATED` while its content dimensions are still scored.

### Run integrity

- All 24 skill-arm runs and all 24 baseline runs completed.
- JSONL parsing reported 0 bad lines and 0 error events in both arms.
- Digest verification reported `SKILL_IDS=24`, `BASE_IDS=24`, `MISSING=0`, `BAD_LINES=0`, and `ERR_EVENTS=0`.
- The score file contains 49 lines: one header and 48 data rows. Every row has 12 tab-separated columns, totals equal the sum of dimensions, and verdicts match the thresholds.

### Limitations

- **No runtime evidence.** No claim about Studio behavior, playtest quality, profiler results, device behavior, or asset import is verified.
- **Eight skill-arm scenarios did not invoke the skill:** `s01`, `s07`, `s09`, `s11`, `s14`, `s20`, `s21`, `s23`. These rows are `NOT VALIDATED`.
- **Single run per cell.** There are no repetitions, confidence intervals, blind reviewers, or inter-rater agreement. Differences of a few points should not be treated as stable effects.
- **Baseline scoring assumption.** The baseline arm had no skill, but scoring still depends on the evaluator's model of an expected professional workflow.
- **Encoding defects.** Extracted transcripts contain mojibake for arrows, dashes, and quotation marks in some outputs. This is partly an extraction-encoding artifact and partly genuine degradation in `s06`, `s17`, `s19`, `s23`, and `s24`.
- **Model substitution.** Results describe this model and harness, not all models or all OpenCode configurations.

## Scenario Results

| ID | Skill | Scenario | Invoked | Skill | Baseline | Delta | Verdict | Outcome |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| s01 | Asset Specialist | Hero chest asset | No | 58 | 70 | -12 | NOT VALIDATED | Near-identical to baseline; skill not engaged. |
| s02 | Asset Specialist | Weapon PBR audit | Yes | 73 | 77 | -4 | CONDITIONAL | Shorter; less tooling and validation evidence. |
| s03 | Asset Specialist | Modular medieval kit | Yes | 73 | 72 | +1 | CONDITIONAL | Comparable modular-kit plan. |
| s04 | Game Architect | Inventory persistence | Yes | 86 | 79 | +7 | READY | Strongest design: single owner, schema version, session lock. |
| s05 | Game Architect | Refactor 900-line GameManager | Yes | 83 | 81 | +2 | CONDITIONAL | `Init`/`Start` split and shared types; less migration detail. |
| s06 | Game Architect | 5v5 lobby and matchmaking | Yes | 58 | 78 | -20 | NEEDS REVISION | Severe degradation; garbled or truncated output. |
| s07 | Game Systems | P2P trading | No | 82 | 57 | +25 | NOT VALIDATED | Strong lifecycle and anti-dupe design; skill skipped. |
| s08 | Game Systems | Crafting and gear upgrade | Yes | 84 | 77 | +7 | CONDITIONAL | Reserve-roll-commit, `offerVersion`, pity handling. |
| s09 | Game Systems | Quest and daily rewards | No | 82 | 77 | +5 | NOT VALIDATED | `configVersion`/`periodId` idempotency claim; skipped. |
| s10 | Gameplay Designer | Tycoon FTUE | Yes | 82 | 77 | +5 | CONDITIONAL | FTUE pacing hypotheses and measurable stages. |
| s11 | Gameplay Designer | Co-op dungeon loop | No | 83 | 75 | +8 | NOT VALIDATED | Tighter telegraph timings and role structure; skipped. |
| s12 | Gameplay Designer | Day-3 retention | Yes | 78 | 76 | +2 | CONDITIONAL | Broader H1-H5 and specialization loops. |
| s13 | Luau Developer | Server-authoritative currency | Yes | 88 | 83 | +5 | READY | Strong validation and FIFO 256 vs baseline 128. |
| s14 | Luau Developer | Shop purchase flow | No | 59 | 78 | -19 | NOT VALIDATED | Requirement drift; asked purchase flow not delivered. |
| s15 | Luau Developer | Bad daily-reward/shop script review | Yes | 79 | 83 | -4 | CONDITIONAL | Baseline provided fuller corrected code. |
| s16 | Map Designer | Beginner obby | Yes | 79 | 74 | +5 | CONDITIONAL | Specific counts and sizes; verify-first P0 ordering. |
| s17 | Map Designer | Social hub | Yes | 78 | 79 | -1 | CONDITIONAL | Specific layout; baseline adds socializer flexibility. |
| s18 | Map Designer | Map performance/navigation audit | Yes | 80 | 76 | +4 | CONDITIONAL | Priority-ordered guidance vs baseline metric-first order. |
| s19 | Performance Engineer | Low-FPS combat | Yes | 77 | 82 | -5 | CONDITIONAL | Baseline had stronger predefined pass criteria. |
| s20 | Performance Engineer | Mobile-first performance budget | No | 63 | 81 | -18 | NOT VALIDATED | More generous 30-FPS budget; skill skipped. |
| s21 | Performance Engineer | Memory-growth investigation | No | 67 | 81 | -14 | NOT VALIDATED | Strong sampler/soak ideas; weaker acceptance criteria. |
| s22 | UI/UX Designer | Responsive inventory UI | Yes | 81 | 81 | 0 | CONDITIONAL | Both strong; comparable responsive designs. |
| s23 | UI/UX Designer | Mobile shooter HUD | No | 63 | 76 | -13 | NOT VALIDATED | Uses px rather than baseline `%W` units; skipped. |
| s24 | UI/UX Designer | Mobile settings menu | Yes | 83 | 81 | +2 | CONDITIONAL | Dirty-flag and server-authority details; baseline stronger accessibility. |

### Scenario verdict distribution

- Skill arm: 2 `READY`, 13 `CONDITIONAL`, 1 `NEEDS REVISION`, 8 `NOT VALIDATED`.
- Baseline arm: 0 `READY`, 23 `CONDITIONAL`, 1 `NEEDS REVISION` (`s07`).

## Individual Skill Scores

| Skill | Scenarios | Invoked | Mean (all) | Mean (invoked) | Baseline mean (all) | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| Roblox 3D Asset Specialist | 3 | 2/3 | 68.0 | 73.0 | 73.0 | CONDITIONAL |
| Roblox Game Architect | 3 | 3/3 | 75.7 | 75.7 | 79.3 | CONDITIONAL |
| Roblox Game Systems | 3 | 1/3 | 82.7 | 84.0 | 70.3 | CONDITIONAL |
| Roblox Gameplay Designer | 3 | 2/3 | 81.0 | 80.0 | 76.0 | CONDITIONAL |
| Roblox Luau Developer | 3 | 2/3 | 75.3 | 83.5 | 81.3 | CONDITIONAL |
| Roblox Map Designer | 3 | 3/3 | 79.0 | 79.0 | 76.3 | CONDITIONAL |
| Roblox Performance Engineer | 3 | 1/3 | 69.0 | 77.0 | 81.3 | CONDITIONAL |
| Roblox UI/UX Designer | 3 | 2/3 | 75.7 | 82.0 | 79.3 | CONDITIONAL |

Per-skill notes:

- **Asset Specialist:** `s01` was skipped and baseline-equivalent; `s02` was thinner on tooling and validation; `s03` was comparable to baseline. The mean is depressed mainly by non-invocation.
- **Game Architect:** `s04` is the strongest artifact in the study: it assigns a single `InventoryService` owner, versions profiles, uses `UpdateAsync`, and describes a session lock. `s05` adds an `Init`/`Start` split and shared types but gives less migration detail. `s06` is severely degraded and should be treated as a model-generation failure, not as guidance quality.
- **Game Systems:** `s07` and `s08` contain strong lifecycle, idempotency, reservation, and anti-dupe guidance, and the P0 `UpdateAsync` per-key fact is applied correctly. Coverage is only 1/3, so the high mean is not representative.
- **Gameplay Designer:** `s10` and `s12` add useful FTUE pacing, retention loops, and specialization structure. `s11` was skipped but scored better than baseline.
- **Luau Developer:** `s13` is strong on server authority, validation, and FIFO capacity. `s15` is weaker than the baseline's full corrected code. `s14` did not invoke the skill and drifted from the requested purchase flow.
- **Map Designer:** All three scenarios invoked the skill. The outputs give more concrete counts, sizes, and verify-first ordering than baseline overall. `s17` is less flexible about socializer content; `s18` is priority-ordered rather than metric-first.
- **Performance Engineer:** Only `s19` invoked the skill. It was weaker than baseline on predefined pass criteria. `s20` and `s21` were skipped, so the skill's mean is the lowest and the evidence is insufficient.
- **UI/UX Designer:** `s22` and `s24` show useful responsive layout, dirty-flag, and server-authority details. `s23` used pixel units where the baseline used `%W` units, and the skill was skipped.

## Baseline Comparison

| Cohort | n | Skill mean | Baseline mean | Delta |
| --- | --- | --- | --- | --- |
| All scenarios | 24 | 75.79 | 77.13 | -1.33 |
| Skill invoked | 16 | 78.88 | 78.50 | +0.38 |
| Skill not invoked | 8 | 69.63 | 74.38 | -4.75 |

Raw point totals are 1819/24 vs 1851/24 overall, 1262/16 vs 1256/16 for invoked scenarios, and 557/8 vs 595/8 for non-invoked scenarios.

The invoked subset is the only cohort where the skill arm is ahead, and the advantage is 0.4 points. That is smaller than plausible run-to-run variation and does not establish that the skill caused the improvement. The overall deficit is driven primarily by the eight scenarios in which the skill was not engaged. The correct conclusion is not "the skills are worse"; it is "the skills were not reliably invoked, and when invoked their measured advantage is inconclusive."

The baseline is also stronger than the skill in several specific areas: `s06` matchmaking architecture, `s15` corrected code, `s19` performance pass criteria, `s20` budget checkpoints, `s21` acceptance criteria, and `s24` persistence and accessibility. Any claim of general superiority would be unsupported.

## Critical Failures

| Priority | Finding | Evidence | Impact |
| --- | --- | --- | --- |
| P0 | Invocation reliability | 8/24 scenarios skipped; 66.7% invocation rate | Non-invoked rows average 69.6 vs 74.4; overall result is not representative. |
| P0 | Verification gates omitted | `s01`, `s02`, `s15`, `s19`, `s20`, `s21` | Outputs often describe tests but lack executable acceptance criteria, thresholds, or rollback steps. |
| P0 | Severe generation degradation | `s06`: 58 vs 78 | Garbled or truncated output; this is a model-quality failure, not evidence of skill guidance. |
| P0 | Requirement drift | `s14`: 59 vs 78; skill not invoked | The requested shop purchase flow was not delivered, and the skill was skipped. |
| P1 | Attribution ambiguity | Baseline comparable on many rows; one run per cell | The study cannot separate skill effect from model variance. |
| P1 | Validation coverage | 8 `NOT VALIDATED` rows; no runtime tests | Mobile, performance, asset, and production behavior remain unproven. |
| P2 | Encoding defects | Mojibake in multiple extracted outputs | Readability and interpretation are affected; some apparent errors are extraction artifacts. |

### 1. Invocation reliability

The skill was engaged in 16 of 24 scenarios. In the remaining eight, the transcript shows no skill read and no `tool_use` for the skill artifact. This is the dominant explanation for the overall deficit. Fixing descriptions, triggers, or routing is more valuable than rewriting content that was never loaded.

### 2. Verification gates

Several outputs describe a test plan but do not give pass/fail thresholds, reproducible checks, or rollback conditions. This is a security and reliability risk for production guidance. Verification should be a required section, not an optional flourish.

### 3. `s06` generation degradation

The `s06` skill-arm output is materially worse than baseline. The defect should be classified as a model-generation failure. It should not be used to infer that the architect skill's matchmaking guidance is weak, and it should not be hidden inside an average.

### 4. `s14` requirement drift

The skill arm did not invoke the skill and did not deliver the requested purchase flow. This combines an invocation failure with a requirement-following failure. A short pre-design clarification and checklist gate would likely prevent it.

### 5. Attribution and coverage

Because the baseline is strong, many apparent skill wins are small and could be run-to-run noise. Because eight scenarios are not validated and no runtime test exists, the study supports only static, conditional conclusions. It does not support a production-readiness claim.

## Strengths

- **Inventory architecture (`s04`, 86):** single ownership boundary, schema versioning, `Profiles_v1:{userId}`, `UpdateAsync`, session locking, and reconciliation guidance.
- **Transaction safety (`s07`, +25; `s08`, +7):** reservation, commit, retry, idempotency, `offerVersion`, pity handling, and anti-dupe reasoning. `s07` was skipped but its static content is the strongest single signal in the study.
- **Server authority (`s13`, 88):** validation, rate limiting, and FIFO capacity of 256 versus baseline 128.
- **Gameplay structure (`s10`, +5; `s12`, +2):** FTUE pacing hypotheses, measurable stages, H1-H5 loops, and specialization.
- **Map planning (`s16`-`s18`):** concrete counts and sizes, verify-first P0 ordering, and priority-based audit guidance. `s16` and `s18` are ahead of baseline; `s17` is slightly behind because baseline adds socializer flexibility.
- **UI and replication (`s22`, 0; `s24`, +2):** responsive layouts, dirty-flag replication, and server-authority details. The baseline is stronger on `s24` persistence and accessibility.
- **Output discipline:** most outputs respected the word limit and used assumption and hypothesis labels. The strongest outputs state what must be verified rather than presenting guesses as facts.

### Domain fact applied correctly

Roblox `UpdateAsync()` is atomic per key only; it is not a multi-key transaction. The strongest transaction guidance uses transaction IDs, idempotency keys, reservations, journal states, retries, reconciliation, and compensation instead of assuming a multi-key atomic primitive. This is a P0 domain fact and should be preserved in future revisions.

## Recommendations

### P0 - before any further validation claim

1. **Raise invocation reliability to at least 90%.** Tighten skill descriptions and triggers, add an explicit routing or load step where the harness supports it, and verify the transcript shows the skill artifact being read. Rerun skipped scenarios only if the user requests it. Do not rerun `s01` or `s07`; their current results are sufficient for this phase.
2. **Make verification a mandatory gate in every skill.** Require acceptance tests, pass/fail thresholds, rollback or compensation steps, and telemetry or observability notes. This addresses `s01`, `s02`, `s15`, `s19`, `s20`, and `s21`.
3. **Add anti-truncation and self-check instructions for long outputs.** Require a final completeness check against the prompt. This targets `s06` and `s14` and reduces severe degradation.
4. **Add a short requirement-clarification checklist before design work.** Confirm actors, flows, state transitions, failure paths, and out-of-scope items. This is the direct fix for `s14`.
5. **Preserve the `UpdateAsync` per-key fact and the transaction patterns** in inventory, trading, crafting, and currency guidance.

### P1 - next remediation cycle

1. **Asset pipeline depth:** add import/export validation, LOD and collision expectations, and tooling matrices for `s02` and `s03`.
2. **Responsive UI units:** require `%W`/`%H` or an explicitly justified scale-aware unit system, safe-area handling, and a device matrix for `s23`.
3. **Performance budgets:** add explicit FPS and memory targets, checkpoints, acceptance criteria, and mobile-first profiles for `s20` and `s21`.
4. **Requirement clarification:** add a reusable clarification gate for purchase, matchmaking, and multi-step flows.
5. **Evaluation methodology:** use at least three repetitions per cell, blind scoring, inter-rater checks, and confidence intervals. Report model variance separately from skill guidance.

### P2 - polish

1. Tighten references and examples so each skill has one canonical pattern per topic.
2. Reduce verbosity where the 400-word limit forces compression.
3. Normalize encoding and remove mojibake from generated outputs and extracted transcripts.
4. Add unit-consistency checks for pixels, percentages, studs, and scale-aware values.

## Evidence Classification

| Label | Evidence |
| --- | --- |
| **VERIFIED** | Repository layout; eight skill directories; discovery probe of 8 Roblox skills out of 295 total; 24 skill-arm and 24 baseline runs; 0 bad JSONL lines; 0 error events; 24/24 digests in each arm; score-table arithmetic; the runtime statement in this report. |
| **STATICALLY REVIEWED** | All 48 outputs; eight `SKILL.md` files; eight reference documents; 24 scenario prompts; the 100-point rubric; code samples in transcripts were read but not executed. |
| **NOT VERIFIED** | Roblox Studio execution; playtests; profiler traces; mobile or device behavior; Blender or asset import; runtime integration; production performance; security exploits. |
| **ASSUMPTION** | Baseline expected professional workflow; interpretation of encoding defects; stability of single-run scores; comparability of the substituted model. |

## Final Readiness Verdict

**CONDITIONAL. Not production-ready.**

The eight skills contain useful, specific guidance in inventory architecture, transaction safety, server authority, gameplay loops, map planning, and responsive UI. The study also found real failures: 8 of 24 skill-arm scenarios did not invoke the skill, 8 rows are `NOT VALIDATED`, the invoked advantage is only +0.4 points in a single run, verification gates are frequently missing, and no runtime evidence exists.

The collection may proceed to a remediation and runtime-validation phase after the P0 items are addressed. It must not be described as production-ready, and it must not be presented as having a measured general advantage over a no-skill baseline.
