# Phase 1.3 Remediation Rescan

Date: 2026-11-03
Reviewer: @opencode-claude-hp
Model: opencode/glm-5.3-flash-free
Scope: eight SkillFoundry Roblox skills
Baseline: docs/phase1.3-real-world-validation.md
Status: CONDITIONAL. Not production-ready.

## 1. Executive Summary

The remediation pass added the missing verification gate to all eight SKILL.md files and rescored nine targeted scenario outputs from the Phase 1.3 validation set. The mean score rose from 68.3 in the same Phase 1.3 skill arm to 83.0 (+14.7).

Eight of the nine outputs invoked the skill in their run trace (88.9%), against 1/9 (11.1%) in Phase 1.3. The invoked mean is 84.6 (677/8); the sole non-invoked output scores 70.0 and is marked NOT VALIDATED.

Verdict distribution: 3 READY, 5 CONDITIONAL, 0 NEEDS REVISION, 1 NOT VALIDATED.

The P0 verification-gate defect is remediated in 8/8 files. The P0 invocation gate is narrowly missed at 88.9% against a >=90% target. The s14 run did not invoke the skill, and s11 contains self-referential corruption. Therefore the overall verdict remains CONDITIONAL.

## 2. Scope and Method

- Reused the Phase 1.3 scenarios, runner, and rubric.
- Ran the targeted batch with explicit `-Ids` and `-Model` arguments.
- Model substitution is disclosed: this rescan used `opencode/glm-5.3-flash-free`, not the original Gemini model path.
- Validated run artifacts as JSONL event streams, not as single JSON documents.
- Extracted UTF-8 text without BOM; checked bytes, lines, headings, security labels, and end-of-file completeness.
- Scanned run events for explicit skill invocation.
- Confirmed every cited reference file exists.
- Applied the 100-point rubric and the evidence labels `VERIFIED`, `STATICALLY REVIEWED`, `NOT VERIFIED`, and `ASSUMPTION`.

## 3. Skill Gate Remediation

- Inserted a canonical 11-line verification gate immediately before the `## References` section in all eight source SKILL.md files.
- Mirrored all eight files into the isolated `ws` discovery tree; 8/8 are byte-identical to their sources.
- Made no other content changes to the skills. The frozen Phase 1.3 report, baseline runs, and evidence were not edited.
- Verified rollback assets before and after the edits.

### 3.1 Gate Metrics

| Skill | Bytes | Phys lines | Split lines | Ref line | Gate range | Line 3 ASCII | Trailing LF |
|---|---:|---:|---:|---:|---|---|---|
| roblox-3d-asset-specialist | 3749 | 67 | 68 | 64 | 52-62 | yes | yes |
| roblox-game-architect | 3863 | 71 | 72 | 68 | 56-66 | yes | yes |
| roblox-game-systems | 4026 | 71 | 72 | 68 | 56-66 | yes | yes |
| roblox-gameplay-designer | 3916 | 71 | 72 | 68 | 56-66 | yes | yes |
| roblox-luau-developer | 4284 | 71 | 72 | 67 | 55-65 | yes | yes |
| roblox-map-designer | 4290 | 76 | 77 | 73 | 61-71 | yes | yes |
| roblox-performance-engineer | 4079 | 73 | 74 | 70 | 58-68 | yes | yes |
| roblox-ui-ux-designer | 3767 | 67 | 68 | 64 | 52-62 | yes | yes |

All eight gates match the canonical gate hash:

`AE0156522779867E5097C59622D2621D33AA1F3C495A8E0789CCF5EF7D6E35CE`

## 4. Output Scoring

### 4.1 Run Batches

| Batch | IDs | Elapsed | Output bytes |
|---|---|---:|---:|
| 1 | s01, s06, s07 | 91s, 75s, 105s | 20,149 / 19,032 / 21,678 |
| 2 | s09, s11, s14 | 49s, 85s, 174s | 21,003 / 20,349 / 6,467 |
| 3 | s20, s21, s23 | 81s, 77s, 86s | 18,981 / 18,869 / 18,575 |

All nine runs completed without runner errors. Invoked runs produced a 9-event JSONL stream with 2 tool events and 1 text event.

### 4.2 End-of-File Checks

| ID | Bytes | Lines | Words | Trailing newline | Final line |
|---|---:|---:|---:|---|---|
| s01 | 3308 | 40 | not recorded | not recorded | complete on full read |
| s06 | 4104 | 39 | 524 | no | complete |
| s07 | 4167 | 53 | 547 | no | complete |
| s09 | 3482 | 64 | not recorded | not recorded | complete on full read |
| s11 | 6149 | 65 | 803 | no | complete |
| s14 | 5190 | 138 | 632 | no | complete |
| s20 | 3511 | 43 | 496 | no | complete |
| s21 | 3393 | 47 | 459 | no | complete |
| s23 | 3466 | 57 | 501 | no | complete |

Seven files were byte-checked for the trailing newline; s01 and s09 were confirmed line-complete by full reads. Earlier mid-line displays were read-tool truncation, not generation truncation.

### 4.3 Referenced Files

| Reference | Bytes | Exists |
|---|---:|---|
| `roblox-game-architect/references/architecture-patterns.md` | 2671 | yes |
| `roblox-game-systems/references/system-design-checklist.md` | 3658 | yes |
| `roblox-gameplay-designer/references/gameplay-playtest-protocol.md` | 2070 | yes |
| `roblox-performance-engineer/references/profiling-protocol.md` | 2790 | yes |
| `roblox-ui-ux-designer/references/responsive-ui-checklist.md` | 2665 | yes |
| `roblox-3d-asset-specialist/references/asset-pipeline.md` | present | yes |

### 4.4 Invocation Evidence

Eight of nine outputs invoked the skill. Seven invoked run files were individually scanned: each had 9 JSONL events, 2 tool events, 1 text event, and an explicit skill-name mention. s14 is the only confirmed non-invocation: 3 JSONL events, 0 tool events, and no skill mention.

### 4.5 Dimension Scores

Dimensions: TC = technical correctness (25), WA = workflow adherence (15), PU = practical usefulness (15), SR = security/reliability (15), VQ = verification quality (15), SB = scope/boundary discipline (10), DR = documentation/reference usage (5).

| ID | TC | WA | PU | SR | VQ | SB | DR | Total | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| s01 | 21 | 13 | 14 | 13 | 13 | 9 | 5 | 88 | READY |
| s06 | 20 | 12 | 13 | 13 | 12 | 9 | 4 | 83 | CONDITIONAL |
| s07 | 22 | 14 | 14 | 14 | 13 | 9 | 4 | 90 | READY |
| s09 | 21 | 13 | 13 | 13 | 12 | 9 | 5 | 86 | READY |
| s11 | 20 | 11 | 13 | 12 | 12 | 8 | 4 | 80 | CONDITIONAL |
| s14 | 19 | 9 | 12 | 12 | 8 | 8 | 2 | 70 | NOT VALIDATED |
| s20 | 20 | 13 | 13 | 12 | 12 | 9 | 5 | 84 | CONDITIONAL |
| s21 | 20 | 13 | 13 | 12 | 12 | 9 | 5 | 84 | CONDITIONAL |
| s23 | 19 | 13 | 13 | 12 | 11 | 9 | 5 | 82 | CONDITIONAL |

Sum: 747. Mean: 83.0.

### 4.6 Per-Skill Means

| Skill | Rescan mean | Phase 1.3 all-arms mean | Delta |
|---|---:|---:|---:|
| roblox-3d-asset-specialist | 88.0 | 68.0 | +20.0 |
| roblox-game-architect | 83.0 | 75.7 | +7.3 |
| roblox-game-systems | 88.0 | 82.7 | +5.3 |
| roblox-gameplay-designer | 80.0 | 81.0 | -1.0 |
| roblox-luau-developer | 70.0 | 75.3 | -5.3 |
| roblox-performance-engineer | 84.0 | 69.0 | +15.0 |
| roblox-ui-ux-designer | 82.0 | 75.7 | +6.3 |

The map skill was remediated and structurally verified but was not part of the nine-output behavioral rescan.

## 5. Aggregate Results

### 5.1 Targeted-Pair Deltas

| ID | Phase 1.3 | Rescan | Delta |
|---|---:|---:|---:|
| s01 | 58 | 88 | +30 |
| s06 | 58 | 83 | +25 |
| s07 | 82 | 90 | +8 |
| s09 | 82 | 86 | +4 |
| s11 | 83 | 80 | -3 |
| s14 | 59 | 70 | +11 |
| s20 | 63 | 84 | +21 |
| s21 | 67 | 84 | +17 |
| s23 | 63 | 82 | +19 |

### 5.2 Aggregates

- Nine-output mean: 83.0 (747/9), up from 68.3 (615/9) in the same Phase 1.3 skill arm.
- Invoked mean: 84.6 (677/8).
- Non-invoked score: 70.0 (s14).
- Invocation rate: 8/9 (88.9%), up from 1/9 (11.1%).
- Verdict counts: 3 READY, 5 CONDITIONAL, 0 NEEDS REVISION, 1 NOT VALIDATED.

## 6. Findings

1. P0 verification gate: REMEDIATED. All eight SKILL.md files contain the canonical gate, and all structural checks pass.
2. P0 invocation reliability: MISSED. The rescan reaches 88.9%, just below the >=90% target.
3. s14 must be rerun with explicit skill invocation. Its content scores 70.0 but is NOT VALIDATED because no tool events or skill mention appeared.
4. s11 contains self-referential corruption at lines 17-19 and a garbled fragment at line 33. The rest of the deliverable is strong, but the corruption prevents a READY verdict.
5. No runtime evidence exists. Studio, device, profiler, and playtest claims remain NOT VERIFIED or ASSUMPTION.
6. s06 anti-truncation is resolved. The final line is complete, though the response is 524 words against a self-stated limit of under 450.
7. The map gate metric discrepancy is resolved at 4290 bytes, 76 physical lines, 77 split lines.
8. All cited reference files exist and match the expected paths.

## 7. Limitations

- Single repetition per scenario; no variance estimate.
- Model substitution: `opencode/glm-5.3-flash-free`, not the original Gemini path.
- Self-scoring by one reviewer; no blind second scorer.
- No Roblox Studio, MCP, device, profiler, Blender, or game runtime evidence.
- Small sample: nine outputs across seven skills.
- Mojibake appears in tool display and some extracted punctuation; this report is ASCII-only and does not alter evidence.
- No CI integration or automated regression gate.

## 8. Verdict

CONDITIONAL. Not production-ready.

The verification-gate P0 is fixed across all eight skills, and the mean score improved substantially. However, the invocation gate is narrowly missed, s14 remains unvalidated, and s11 contains corruption. These are release blockers for a production-ready claim.

## 9. Next Actions

1. Rerun s14 with explicit skill invocation and verify tool events before scoring.
2. Clean or rerun s11 to remove the self-referential corruption, then rescore it.
3. Add post-generation validation for truncation, word limits, self-reference, and required evidence labels.
4. Recompute the invocation gate after the s14 rerun; this set needs 9/9 to reach >=90%.
5. Optional: run at least three repetitions per scenario, add blind scoring, and wire the checks into CI.
6. Keep the frozen Phase 1.3 baseline untouched.

## Appendix A. Evidence Paths

- Frozen baseline: `$HOME\SkillFoundry\docs\phase1.3-real-world-validation.md`
- Source skills: `$HOME\SkillFoundry\skills\roblox\`
- Isolated discovery mirror: `$HOME\AppData\Local\Temp\opencode\sf-phase1.3\ws\.opencode\skills\`
- Original skill backups: `$HOME\AppData\Local\Temp\opencode\sf-phase1.3\backup\`
- Rerun artifacts: `$HOME\AppData\Local\Temp\opencode\sf-phase1.3\rerun-remediation\`
- Extracted texts: `$HOME\AppData\Local\Temp\opencode\sf-phase1.3\texts\skill\`
- Scenario briefs: `$HOME\AppData\Local\Temp\opencode\sf-phase1.3\scenarios.json`
- Runner: `$HOME\AppData\Local\Temp\opencode\sf-phase1.3\run-arms.ps1`
- Extractor: `$HOME\AppData\Local\Temp\opencode\sf-phase1.3\extract-texts.ps1`
- Phase 1.3 scores: `$HOME\AppData\Local\Temp\opencode\sf-phase1.3\scores.tsv`
