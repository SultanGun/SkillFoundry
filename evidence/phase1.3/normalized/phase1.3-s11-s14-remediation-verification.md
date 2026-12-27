# Phase 1.3 Remediation Verification: s11 and s14

Prepared: 2026-11-06
Scope: static verification of the s11 and s14 skill-arm reruns after the 6/6 SKILL.md edit set.
Result: CONDITIONAL. Both skills now invoke and the invocation gate passes at 9 of 9, but s11 exceeds the 450-word body limit and s14 scores 74. These residual issues keep the overall result at CONDITIONAL.

## 1. Purpose and scope

This report verifies the remediation of the two remaining blockers from Phase 1.3:

- s11 `roblox-gameplay-designer`: corrupted output, duplicated section labels, and mixed-language leakage.
- s14 `roblox-luau-developer`: requirement drift toward Robux purchases, no skill invocation, and no structured purchase-handler coverage.

The verification is textual and static. No Roblox Studio session, MCP connection, playtest, profiler, device capture, or live game runtime was available. Engine behavior claims remain NOT VERIFIED or ASSUMPTION.

## 2. Method

- Re-ran the skill arm for s11 and s14 through the existing harness.
- Extracted raw model text and inspected it end to end.
- Compared byte sizes, SHA-256 hashes, section coverage, invocation markers, and residual defects against the prior outputs.
- Scored the fresh outputs with the same seven-dimension rubric vector used for the prior rows.
- Audited bytes for CR, BOM, non-ASCII, and trailing newline.
- Measured word counts locally as whitespace-separated tokens:
  - s11 main body is 570 whitespace tokens after excluding the `## Encounter Timeline` block; it is 120 tokens over the 450-word limit.
  - s14 purchase-handler commentary is 96 whitespace tokens with no separate `## Commentary` heading; it stays under the 300-word limit.
- Updated `scores.tsv` through a hash-guarded transactional script that created a backup, asserted the exact pre-edit rows, preserved the LF line ending and trailing newline, wrote UTF-8 without BOM, and re-verified line count, column count, dimension sums, and arm means.

## 3. Pre-state evidence

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| `$HOME\SkillFoundry\docs\phase1.3-real-world-validation.md` (frozen baseline) | 22,889 | `557091341B836A55B3635BF91AA2E19D4ACCC846FD392ACEDB4C1486407FF927` |
| `$HOME\SkillFoundry\docs\phase1.3-remediation-rescan.md` (frozen deliverable) | 10,421 | `DA758388FB20BB3859AD286879A006A4F2485EA83C245B8250FD60B65397B71F` |
| `scores.tsv` before score update | 6,730 | `3367A4CCF7461594EB9941084A660E74C93CDC31575155F006C0E0AAC080BE82` |
| Old s11 skill output | 6,149 | `0C05B11E7DEF16D5FC4CC48B4899C878428A062B5C9AE29A14F42EBEFF0D0ECB` |
| Old s14 skill output | 5,190 | `70C262C211F7C82DC70DABDB15E1C32118BE2D1E0ADF7686DB7C90EC58C08620` |
| Old s11 run JSON | 20,349 | `F5102DD30003DBDB96E86EB2D3B13F05EEB0A13A445E05757E896713D2CF2FE4` |
| Old s14 run JSON | 6,467 | `D54C53B29063A04F16B8896D5DD44828D25518F7785731B206C61EC843203EFB` |

The two frozen Phase 1.3 documents were not modified. Their hashes after all reruns and edits match the pre-state values above.

## 4. Skill changes

Both SKILL.md files now contain a `## Output integrity` section and a `## Mandatory verification gate` section. The output-integrity rules require ASCII punctuation only, no chain-of-thought or simulation prose, no concatenated authoring or gate notes, and complete self-contained sections. The gate rejects byte-identical backups, which prevents accidental self-copy from counting as a verified backup.

| Skill | Bytes | Lines | SHA-256 | Gate hash |
| --- | ---: | ---: | --- | --- |
| `roblox-gameplay-designer` | 4,529 | 79 | `2133A0E3333F0DD7E104DC4E6C1756A43F283194DF81B4C67DC9B4E6328FBBC6` | `DF24E812275E2823081B83096C35F708747E2A70FE3E428C69A71C9EEAA92507` |
| `roblox-luau-developer` | 4,975 | 80 | `EE0C4E995F33323A109B4FE2E71CF29459EA7B02CF8B96FD128B9FF90C72D8D4` | `C8A65470F903E6A327DE91EF7F5CBF2F9C34913F0A33DD152E231A33718D94E4` |

Both files report `CR=0`, `NONASCII=0`, `BOM=False`, and `ENDS_WITH_LF=True`. The workspace mirrors under the rerun directory are hash-identical. Pre-edit backups were verified before the edit and preserved as rollback material.

## 5. Rerun evidence

Command:

```
& '$HOME\AppData\Local\Temp\opencode\sf-phase1.3\run-arms.ps1' -Ids s11,s14 -Arm skill -Model opencode/glm-5.3-flash-free
```

Outcome:

- s11: exit 0, 44 seconds, artifact bytes 18,918.
- s14: exit 0, 34 seconds, artifact bytes 21,236.
- No `MISSING` entries.

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| `runs\skill\s11.json` | 18,926 | `1A10A046C12CA5A0EC7031133DA1A95A94C2EBAB974BC34AE2B05593E759F9FB` |
| `runs\skill\s14.json` | 21,236 | `70C8E55D5D9FFAB80F6FBBB0A83B4E642916E86BBEB46D8A87B079D31194C5F7` |
| `texts\skill\s11.txt` | 4,205 | `D3095BCE466DF4B04CA833714D2D0A1AFCB253825EDE5B6745693106F48BEDE2` |
| `texts\skill\s14.txt` | 3,691 | `76606691372D687ACB28E70E7FA70F6DC144964EB231946940C5C956CC709BC6` |

Harness metadata bytes differ from disk bytes by 8 bytes for s11 (18,918 vs 18,926) and 0 bytes for s14 (21,236 vs 21,236). Re-extraction reported `bad=0` and `err=0` for both scenarios, so neither delta is evidence of truncation.

## 6. s11 before and after

### Before

- Size: 6,149 bytes.
- Run JSON: 20,349 bytes, `F5102DD30003DBDB96E86EB2D3B13F05EEB0A13A445E05757E896713D2CF2FE4`.
- Defects: mojibake, `ASUSUMPTION`, simulation prose, authoring note, Indonesian body text, and missing invocation evidence.

### After

- Size: 4,205 bytes.
- Run JSON: 18,926 bytes, `1A10A046C12CA5A0EC7031133DA1A95A94C2EBAB974BC34AE2B05593E759F9FB`.
- Exact L1 attribution appears above the title.
- Required coverage present: arena and phases, enemy roles and behaviors, telegraph and dodge windows, player responsibilities, player-count scaling, wipe and recovery, reward pacing, playtest questions, and an encounter timeline.
- Assumptions are explicit at lines 9 through 12.
- Old corruption, `ASUSUMPTION`, simulation prose, and the Robux drift are gone.

### Residual issues

- The timeline is chronologically ordered at lines 51 through 58.
- Fourteen non-ASCII bytes remain in six characters on s11 text L24: τ, ë, ╡, σ, ╜, and ò. They are Greek and box-drawing punctuation, not em dashes.

### Word count

- Main body before the timeline: 570 whitespace tokens, 120 over the 450-word limit.
- Timeline block: 76 whitespace tokens, including the heading.
- Body plus timeline, excluding the 19-word attribution: 646 whitespace tokens.
- Total including the attribution: 665 whitespace tokens. The measured main body exceeds the 450-word limit.

### Score

- Prior: 83, NOT VALIDATED, vector `20 12 13 13 12 9 4`.
- Current: 82, CONDITIONAL, vector `19 13 14 13 12 8 3`.
- The skill invokes through the exact L1 attribution, and coverage is complete. The 570-token body exceeds the 450-word limit, and 14 non-ASCII bytes remain in six characters on s11 text L24. These keep the result at CONDITIONAL.

## 7. s14 before and after

### Before

- Size: 5,190 bytes.
- Run JSON: 6,467 bytes, `D54C53B29063A04F16B8896D5DD44828D25518F7785731B206C61EC843203EFB`.
- Defects: MemoryStore and purchase-id design, Robux requirement drift, Indonesian prose, and no invocation marker.

### After

- Size: 3,691 bytes.
- Run JSON: 21,236 bytes, `70C8E55D5D9FFAB80F6FBBB0A83B4E642916E86BBEB46D8A87B079D31194C5F7`.
- The output is an English, server-authoritative Luau purchase handler.
- Coverage includes `RemoteFunction` transport, stock and currency checks, `requestId` idempotency with a 40-entry ledger, `decrementStock` through `UpdateAsync`, rollback through `GrantItem.Rollback`, a structured `{ok, err, granted, remaining, requestId}` result, and a `ProcessReceipt` note for game passes and developer products.
- The Robux requirement drift is gone.
- The exact L1 attribution appears above the title, and the skill is invoked.

### Residual issues

- No residual defects remain: the text is ASCII-clean, with no dead code and no appended commentary.

### Word count

- Total output: 476 whitespace tokens.
- Commentary block: 96 whitespace tokens, under the 300-word constraint.
- Code is excluded from the commentary count, matching the prompt.
- The measured commentary satisfies the limit.

### Score

- Prior: 59, NOT VALIDATED, vector `15 6 10 12 8 5 3`.
- Current: 74, CONDITIONAL, vector `19 11 13 13 8 7 3`.
- Coverage and correctness improved substantially, and the exact L1 attribution confirms invocation. The 74 score is within the CONDITIONAL band.

## 8. Score updates

| Line | Scenario | Arm | Before | After | Basis |
| ---: | --- | --- | --- | --- | --- |
| 12 | s11 | skill | `20 12 13 13 12 9 4` = 83, NOT VALIDATED | `19 13 14 13 12 8 3` = 82, CONDITIONAL | Skill invoked, all nine elements covered, 570-token body over 450, 14 non-ASCII bytes on text L24 |
| 15 | s14 | skill | `15 6 10 12 8 5 3` = 59, NOT VALIDATED | `19 11 13 13 8 7 3` = 74, CONDITIONAL | Full purchase-handler and idempotency coverage, exact L1 attribution, ASCII clean, no dead code or commentary |
| 36 | s11 | baseline | `18 11 12 12 11 8 3` = 75, CONDITIONAL | unchanged | No baseline rerun in this remediation |
| 39 | s14 | baseline | `19 11 13 13 11 8 3` = 78, CONDITIONAL | unchanged | No baseline rerun in this remediation |

Post-edit `scores.tsv`:

- Bytes: 6,815.
- SHA-256: `22EAA02C93CBEDBB7129A2264CECC4D466693FD717E64929DB9BC662803B799E`.
- Lines: 49.
- Columns: 12 on every row.
- BOM: false.
- CR count: 0.
- Dimension sums: valid on every row.
- Backup: `backup-remediation\scores.tsv.pre-note-final-edit` and `backup-remediation\scores.tsv.pre-l12-note-edit`.

## 9. Aggregate results

- Skill-arm sum: 1,833 over 24 scenarios; mean 76.3750.
- Baseline-arm sum: 1,851 over 24 scenarios; mean 77.1250.
- The baseline remains 0.75 points above the skill arm after the two updates.
- The nine reviewed outputs have a mean of 83.0, which is 14.7 points above their 68.3 comparison point. This is context only; membership of s11 and s14 in that nine is ambiguous, so no recomputed nine-output mean is asserted.
- Invocation: 9 of 9 reviewed outputs invoked their skill, or 100 percent. The gate passes.
- ASCII audit: 23 of 24 fresh skill texts contain non-ASCII bytes; s14 is ASCII-clean. s11 has 14 non-ASCII bytes in six characters on text L24. The deviation is systemic across the corpus and is not applied as an individual scenario penalty.

## 10. Limitations and unverified claims

- No runtime evidence: no Roblox Studio, MCP, playtest, profiler, device, Blender, or game runtime was available. All engine-behavior statements are static review or ASSUMPTION.
- s14 invoked its skill through the exact L1 attribution. Its output is validated as skill-guided behavior.
- The invocation gate passes at 9 of 9, or 100 percent, but the score threshold keeps the overall result at CONDITIONAL. The remediation does not close Phase 1.3.
- s11 retains a 570-token body over the 450-word limit and 14 non-ASCII bytes in six characters on text L24. These keep it at CONDITIONAL.
- s14 is ASCII-clean with no dead code and no appended commentary. Its 74 score is CONDITIONAL.
- Reruns were constrained by provider availability: Gemini quota was exhausted, the Gemini Pro schema failed, and the alternate router was not listening. The successful reruns used `opencode/glm-5.3-flash-free`.
- The word counts are local whitespace-token measurements. They are not model-reported counts and do not establish runtime or pedagogical quality.
- The small disk-versus-metadata byte deltas are recorded but not treated as truncation, because extraction returned clean parse results.
- This report does not claim production readiness.

Status: CONDITIONAL. Not production-ready.
