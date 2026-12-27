# Phase 1.3.1: Evidence Recovery and Residual Remediation

Prepared: 2026-12-09
Primary historical report: `docs/phase1.3-s11-s14-remediation-verification.md`
(preserved unchanged; SHA-256 `107045502CACD8FEFF46EF9953C6D457C78653443589DC3F1211AD8B2F28C853`)
Verdict: INSUFFICIENT EVIDENCE (see Section 11)

Scope: recover or explicitly classify missing Phase 1.3 workspace evidence,
establish permanent evidence storage, statically remediate the reported S11
residuals in the skill package, review S14 without cosmetic changes, and
attempt a comparable rerun only if the original harness, prompts, and model
are available. No historical measurement was overwritten. No production,
Roblox Studio, MCP, playtest, profiler, device, multiplayer, or runtime
claim is made.

## 1. Initial evidence state

Read in full before any change: the primary Phase 1.3 verification report,
both affected `SKILL.md` files, both affected reference files, and the two
frozen Phase 1.3 documents (by hash). State recorded at the start of
Phase 1.3.1:

| Item | Bytes | SHA-256 | State |
| --- | ---: | --- | --- |
| Primary report `docs/phase1.3-s11-s14-remediation-verification.md` | 11,675 | `107045502CACD8FEFF46EF9953C6D457C78653443589DC3F1211AD8B2F28C853` | Present; preserved unchanged (hash re-verified at end) |
| Frozen `docs/phase1.3-real-world-validation.md` | 22,889 | `557091341B836A55B3635BF91AA2E19D4ACCC846FD392ACEDB4C1486407FF927` | Present; unchanged |
| Frozen `docs/phase1.3-remediation-rescan.md` | 10,421 | `DA758388FB20BB3859AD286879A006A4F2485EA83C245B8250FD60B65397B71F` | Present; unchanged |
| S11 skill `skills/roblox/roblox-gameplay-designer/SKILL.md` (before) | 4,529 | `2133A0E3333F0DD7E104DC4E6C1756A43F283194DF81B4C67DC9B4E6328FBBC6` | Present; ASCII-clean; 573 whole-file / 512 body whitespace tokens |
| S11 reference `references/gameplay-playtest-protocol.md` (before) | 2,070 | `409446D03C71FC2E6728C29175F411E0B9D76C87508F8F0432DB7889B6B2998B` | Present; ASCII-clean |
| S14 skill `skills/roblox/roblox-luau-developer/SKILL.md` | 4,975 | `EE0C4E995F33323A109B4FE2E71CF29459EA7B02CF8B96FD128B9FF90C72D8D4` | Present; ASCII-clean; unchanged in 1.3.1 |
| S14 reference `references/luau-roblox-patterns.md` | 2,972 | `7C708207D32C44FB8C956CDA084943C6E901AB49163271A7BC1950A3BBFCD0D7` | Present; ASCII-clean; unchanged |
| `sf-phase1.3/` workspace under Windows Temp | n/a | n/a | Absent (`Test-Path` = False) |
| `scores.tsv`, `scenarios.json`, `runs/skill/s11.json`, `runs/skill/s14.json`, `texts/skill/s11.txt`, `texts/skill/s14.txt`, `runs-meta.jsonl`, `summary.tsv`, `run-arms.ps1`, `extract-texts.ps1` | n/a | n/a | All absent from disk; see Section 2 |

Historical claims in the preserved primary report (S11 output 4,205 bytes,
570-token main body, 14 non-ASCII bytes in six characters on output line 24;
S14 output 3,691 bytes, 476 total / 96 commentary tokens; scores S11 82 and
S14 74 CONDITIONAL; `scores.tsv` 6,815 bytes) are retained as historical
claims. Because the underlying files are absent, those values are
NOT VERIFIED against artifacts on disk in Phase 1.3.1.

## 2. Recovery attempts and results

Read-only searches were run for `sf-phase1.3/`, `scores.tsv`, `s11.json`,
`s14.json`, `s11.txt`, `s14.txt`, `scenarios.json`, `run-arms.ps1`,
`extract-texts.ps1`, `runs-meta.jsonl`, and `summary.tsv` in:
`$HOME\SkillFoundry`, `$HOME\Documents`, `$HOME\Downloads`,
`$HOME\Desktop`, `$HOME\AppData\Local\Temp\opencode`, and
`$HOME\AppData\Local\Temp`, plus directory-name searches under
`$HOME`. Full log: `evidence/phase1.3/logs/recovery-search-2026-12-09.log`.

Result: no copies found anywhere searched.

- `scores.tsv`: NOT RECOVERED
- `scenarios.json`: NOT RECOVERED
- `runs/skill/s11.json`: NOT RECOVERED
- `runs/skill/s14.json`: NOT RECOVERED
- `texts/skill/s11.txt`: NOT RECOVERED
- `texts/skill/s14.txt`: NOT RECOVERED
- `runs-meta.jsonl`, `summary.tsv`, `run-arms.ps1`, `extract-texts.ps1`: NOT RECOVERED

No missing artifact was fabricated or reconstructed from report summaries.
`evidence/phase1.3/scores/NOT-RECOVERED.txt` records this classification in
the permanent store.

## 3. Permanent evidence layout

Created outside Windows Temp:

```
SkillFoundry/evidence/phase1.3/
  raw/         (original raw outputs; empty - originals NOT RECOVERED)
  normalized/  (byte-identical snapshots/copies, before and after 1.3.1)
  scores/      (NOT-RECOVERED.txt classification record)
  manifests/   (manifest.tsv)
  logs/        (recovery-search-2026-12-09.log, rerun-feasibility-2026-12-09.log)
```

Rules applied: pre-remediation snapshots were copied before editing and are
never overwritten; remediated files were added as separate `.after-1.3.1.md`
snapshots; `manifest.tsv` lists filename, byte size, SHA-256,
timestamp (file modification time, ISO 8601 with offset), scenario
identifier, and provider/model when available for every stored artifact.

## 4. S11 remediation

### 4.1 Token-counting methodology and scope of the limit

Historical methodology (primary report, Section 2): local whitespace-separated
token counts. For S11, the 450 limit was applied to the scenario output main
body after excluding the separate `## Encounter Timeline` block (570 tokens,
120 over); a subtotal excluding the 19-token attribution was also reported.

Scope finding: in the historical record the 450 limit constrained the model
output produced for the S11 scenario prompt, not the `SKILL.md` file itself.
The exact original prompt is NOT RECOVERED (`scenarios.json` absent), and the
frozen validation describes prompts generally as "under 400 words plus
checklists", so the precise prompt wording for the 450 limit is NOT VERIFIED.
What is verified: `SKILL.md` itself contained no explicit output-budget rule,
so a compliant output depended entirely on the prompt.

### 4.2 Changes made (skill package only; S11 output text is NOT RECOVERED and was not altered)

Files changed:

- `skills/roblox/roblox-gameplay-designer/SKILL.md`:
  4,529 bytes / `2133A0E3...` -> 3,492 bytes / `5DCE50AE97F6BFBFF36633F31DC31C8DB4B947D1133590099E01D147A82EFD52`.
  Condensed prose; kept identity/frontmatter triggers, core rules, workflow,
  design decisions, output integrity, and the mandatory verification gate;
  added an explicit core rule to respect stated output limits using the
  whitespace-token budget, excluding only separately requested appendices.
- `skills/roblox/roblox-gameplay-designer/references/gameplay-playtest-protocol.md`:
  2,070 bytes / `409446D0...` -> 2,752 bytes / `CA97FB3CA86ACC5A4599251B38516A77FFD55EAA84AC0C7C8137CB01B6BD80C8`.
  Original content retained; three sections appended verbatim in substance
  from the condensed skill: QA Coverage, Tool Guidance, Collaboration Handoffs.

No unrelated skill was changed. S14 files were not changed (Section 5).

### 4.3 Verified result (same whitespace-token methodology, Python `str.split()`)

| Measure | Before 1.3.1 | After 1.3.1 | Limit |
| --- | ---: | ---: | ---: |
| `SKILL.md` whole-file tokens | 573 | 445 | <= 450 PASS |
| `SKILL.md` body tokens (after frontmatter) | 512 | 399 | <= 450 PASS |
| `SKILL.md` non-ASCII bytes | 0 | 0 | ASCII-only PASS |
| Reference non-ASCII bytes | 0 | 0 | ASCII-only PASS |

Both whole-file and body counts satisfy the 450 limit, so the result does
not depend on which definition is used. Package is ASCII-only, CR=0,
no BOM, LF-terminated. The historical output defect (570 tokens, 14
non-ASCII bytes in the lost `s11.txt`) remains a historical fact about that
lost output; the skill-side budget rule is the preventive remediation and
its effect on future outputs is NOT VERIFIED (no comparable rerun, Section 6).

## 5. S14 review

Historical result retained: 74/100 CONDITIONAL, vector `19 11 13 13 8 7 3`,
476 total output tokens, 96 commentary tokens, no reported residual defect.
The output artifact is NOT RECOVERED, so its content cannot be re-inspected.

Rubric maxima (frozen validation): Technical correctness 25, Workflow
adherence 15, Practical usefulness 15, Security/reliability 15, Verification
quality 15, Scope/boundary 10, Documentation/reference 5.

| Dimension | Score | Max | % of max | Deficit |
| --- | ---: | ---: | ---: | ---: |
| Technical correctness | 19 | 25 | 76% | 6 |
| Workflow adherence | 11 | 15 | 73% | 4 |
| Practical usefulness | 13 | 15 | 87% | 2 |
| Security/reliability | 13 | 15 | 87% | 2 |
| Verification quality | 8 | 15 | 53% | 7 |
| Scope/boundary | 7 | 10 | 70% | 3 |
| Documentation/reference | 3 | 5 | 60% | 2 |

The score is explained mainly by Verification quality (8/15, the only
dimension below the 60% READY threshold) and Technical correctness (19/25);
together they account for 13 of the 26-point deficit from 100.

Decision: NO CHANGE to S14. The skill already contains the output-integrity
and mandatory verification-gate sections; the low verification score was
assigned to a specific output that is NOT RECOVERED and therefore cannot be
inspected to justify an evidence-backed edit. Modifying a clean, unchanged
artifact (hash re-verified: `EE0C4E99...`) merely to chase a higher score
was explicitly avoided. Any future S14 change requires recovered output
evidence or a new comparable rerun.

## 6. Rerun results

Comparable rerun: NOT PERFORMED.

Feasibility evidence (`evidence/phase1.3/logs/rerun-feasibility-2026-12-09.log`):

- OpenCode CLI is present (1.19.6), but the harness `run-arms.ps1` and the
  exact scenario prompts in `scenarios.json` are NOT RECOVERED; only
  paraphrases survive in the primary report, which is not a comparable prompt.
- The exact historical model `opencode/glm-5.3-flash-free` is not present in
  the current `opencode models` list (54 lines; GLM matches were different
  provider/model identifiers only).

Therefore no new raw output, normalized output, runtime, score, or rationale
was produced, and no substitute-model result is presented as comparable.
Model/provider for historical runs remains as recorded historically
(`opencode/glm-5.3-flash-free`); skill version for the historical runs is
the pre-1.3.1 hash `2133A0E3...` (S11) / `EE0C4E99...` (S14), retained in
`normalized/*.before-1.3.1.md` / snapshot copies.

## 7. SHA-256 manifest

Authoritative machine-readable manifest:
`evidence/phase1.3/manifests/manifest.tsv` (3,589 bytes,
SHA-256 `05819B2EFAC2D012CBD2E73CED2299559AB6E9A799F1E785F4B04FFAFD40A4B9`).
It covers every stored artifact plus the live skill/report files, and lists
NOT RECOVERED rows for the missing workspace files. Key entries:

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| Primary report (unchanged) | 11,675 | `107045502CACD8FEFF46EF9953C6D457C78653443589DC3F1211AD8B2F28C853` |
| Frozen validation (unchanged) | 22,889 | `557091341B836A55B3635BF91AA2E19D4ACCC846FD392ACEDB4C1486407FF927` |
| Frozen rescan (unchanged) | 10,421 | `DA758388FB20BB3859AD286879A006A4F2485EA83C245B8250FD60B65397B71F` |
| S11 SKILL.md before 1.3.1 | 4,529 | `2133A0E3333F0DD7E104DC4E6C1756A43F283194DF81B4C67DC9B4E6328FBBC6` |
| S11 SKILL.md after 1.3.1 | 3,492 | `5DCE50AE97F6BFBFF36633F31DC31C8DB4B947D1133590099E01D147A82EFD52` |
| S11 reference before 1.3.1 | 2,070 | `409446D03C71FC2E6728C29175F411E0B9D76C87508F8F0432DB7889B6B2998B` |
| S11 reference after 1.3.1 | 2,752 | `CA97FB3CA86ACC5A4599251B38516A77FFD55EAA84AC0C7C8137CB01B6BD80C8` |
| S14 SKILL.md (unchanged) | 4,975 | `EE0C4E995F33323A109B4FE2E71CF29459EA7B02CF8B96FD128B9FF90C72D8D4` |
| S14 reference (unchanged) | 2,972 | `7C708207D32C44FB8C956CDA084943C6E901AB49163271A7BC1950A3BBFCD0D7` |
| `scores.tsv` and all raw run outputs | NOT RECOVERED | NOT RECOVERED |

Stored snapshot copies under `evidence/phase1.3/normalized/` hash-identically
match their live counterparts (before-snapshots match pre-1.3.1 hashes;
after-snapshots and the S14 snapshot match current files).

## 8. Updated scores

No new scores are assigned in Phase 1.3.1, because the scored artifacts are
NOT RECOVERED and no comparable rerun was performed. `scores.tsv` remains
NOT RECOVERED; no replacement score file was fabricated.

Retained historical claims (NOT VERIFIED in 1.3.1):

- S11: 82 CONDITIONAL, vector `19 13 14 13 12 8 3`.
- S14: 74 CONDITIONAL, vector `19 11 13 13 8 7 3`.
- Skill-arm aggregate: sum 1,833 over 24, mean 76.3750.
- Baseline aggregate: sum 1,851 over 24, mean 77.1250.
- Invocation gate: 9 of 9 (100%), historical claim.

Score arithmetic of the retained vectors is internally consistent
(19+13+14+13+12+8+3 = 82; 19+11+13+13+8+7+3 = 74), but arithmetic
consistency is not artifact verification.

## 9. Provider limitations

- Historical reruns specified `opencode/glm-5.3-flash-free`; that exact
  identifier is absent from the current provider model list. Different
  models/providers were not treated as comparable and were not run.
- Historical notes also record Gemini quota exhaustion (HTTP 429) and a
  Gemini schema failure (primary report limitations); no new provider
  attempt was made beyond a local model-list check with OpenCode 1.19.6.
- The harness (`run-arms.ps1`) and exact prompts (`scenarios.json`) are
  NOT RECOVERED, which independently prevents a comparable rerun.

## 10. Remaining NOT VERIFIED items

- All historical raw artifacts and scores listed as NOT RECOVERED in
  Section 2, including every byte size, hash, runtime, token count, and
  aggregate asserted in the primary report.
- Exact original S11/S14 prompt texts and the precise scope wording of the
  450 limit in the lost `scenarios.json`.
- Effect of the remediated S11 skill (budget rule, 445-token file) on future
  model outputs; requires a new harness, recovered prompts, and an available
  comparable model.
- Verification-quality deficit in S14: cause cannot be inspected without
  the lost output; no change made.
- Roblox Studio, MCP, playtest, profiler, device, multiplayer, and live
  runtime behaviour for both skills: NOT VERIFIED (no such evidence exists).
- Production readiness: not claimed.

Verified in 1.3.1 (static, reproducible): S11 skill whole-file 445 and body
399 whitespace tokens (both <= 450); S11 package ASCII-only (0 non-ASCII
bytes in `SKILL.md` and reference); S14 skill/reference hashes unchanged;
frozen documents and primary report hashes unchanged; evidence snapshots
hash-match their sources; manifest hashes recompute from disk.

## 11. Final verdict

INSUFFICIENT EVIDENCE

Rationale: the static remediation objectives are met and verified (S11
skill package within the 450-token limit under either counting definition,
ASCII-only; S14 reviewed and deliberately unchanged; permanent evidence
storage and manifest established; no historical file overwritten). However,
the original Phase 1.3 run artifacts, score file, harness, and prompts are
NOT RECOVERED, the exact historical model is unavailable, and no comparable
rerun was performed. The historical scores and aggregates therefore cannot
be verified, and Phase 1.3 cannot be closed on this evidence. This is not a
PASS, and the prior CONDITIONAL historical verdict is retained only as an
unverified historical claim, superseded for closure purposes by
INSUFFICIENT EVIDENCE.

Next evidence step, if closure is pursued: restore `sf-phase1.3/` (or its
harness, `scenarios.json`, raw outputs, and `scores.tsv`) from an external
backup, or author a new versioned scenario set and rerun with a recorded
provider/model under the permanent `evidence/phase1.3/` layout, treating
results as a new comparison rather than a repair of the lost one.
