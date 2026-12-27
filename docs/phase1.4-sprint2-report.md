# Phase 1.4 Sprint 2 Report: Evidence Capture Protocol and Controlled Pilot

Verdict: INSUFFICIENT EVIDENCE for a controlled treatment effect.
Pilot execution stopped at the comparability gate after the SYS-01 pair
(see Sections 6-7). Two of six planned runs were executed and preserved;
four were NOT EXECUTED. No skill package was modified during the pilot.

## 1. Pre-flight results

- Specification, SYS scenario entries, and SYS answer keys re-read before
  execution. Exact scenario IDs used: `SF14-SYS-01` (Foundational),
  `SF14-SYS-02` (Intermediate), `SF14-SYS-03` (Advanced). No ID invented
  or renamed; no prompt, rubric, or historical report modified
  (hashes re-verified at end: catalog `BAE97360...`, specification
  `418D9E6C...`, answer key `33192EA7...`, Phase 1.3 report `10704550...`).
- Target skill inspected: `roblox-game-systems` SKILL.md plus
  `references/system-design-checklist.md`.
- OpenCode: CLI 1.19.6. `opencode models` lists the selected exact model.
  No `roblox-*` skill exists in global discovery
  (`~/.config/opencode/skills` checked), so a baseline workdir without a
  project skill copy cannot receive the target skill via discovery.
- Evidence store existed from Sprint 1 with no Phase 1.4 runs/manifests.

## 2. Capture procedure

Minimal repository-native runner: `evidence/phase1.4/metadata/run_pilot.py`
(one run per invocation; Python standard library only; no backend,
database, CLI product, or engine).

Per run it: (1) deterministically extracts the agent-facing prompt from
the catalog (Context + Task lines + Expected deliverables + Explicitly
unavailable + global constraints) and stores it once per scenario under
`metadata/prompts/<scenario>-v1.txt` (identical bytes both conditions);
(2) refuses to overwrite any existing raw/normalized/metadata artifact;
(3) creates an isolated workdir `metadata/work/<run_id>/`: empty for
BASELINE, plus a byte-identical copy of the skill package under
`.opencode/skills/roblox-game-systems/` for TREATMENT (supported OpenCode
project skill discovery); (4) runs one fresh session:
`opencode run --pure --format json --model opencode/muse-ember-1.1-free
--dir <workdir> --title <run_id> <prompt>`; (5) preserves raw stdout bytes
immutably to `raw/<run_id>.jsonl`, stderr to `logs/<run_id>.stderr.txt`;
(6) derives normalized text (assistant `part.type == "text"` parts only)
to `normalized/<run_id>.txt`; (7) writes `metadata/<run_id>.json`
(run/scenario/condition IDs, requested model/provider, CLI version, skill
snapshot hashes, prompt SHA-256, timestamps, exit code, runtime, hashes,
tool calls seen, invocation-attribution flag, token count).
Metadata matches actual artifacts (sizes/hashes recomputed in manifest
verification, Section 10). One pre-run capture defect (Windows `.ps1`
shim not executable via subprocess) was fixed before any model output and
logged in `logs/capture-script-fix-20261209.log`; one normalization defect
(tool-result text leakage) was corrected on the derived file only, logged
in `logs/normalization-correction-20261209.log`. Raw evidence was never
modified.

## 3. Environment and model/provider

- OpenCode 1.19.6, invoked via `opencode.cmd`, `--pure`, JSON format,
  default agent configuration (identical flags both conditions).
- Model requested for every run: `opencode/muse-ember-1.1-free`
  (provider `opencode`), present in `opencode models` at pre-flight.
  The same requested model/provider was used for both conditions; no
  substitution was requested or knowingly accepted. Limitation: the JSON
  event stream exposed no model-ID field to the extractor
  (`models_seen_in_events` empty), so non-substitution rests on the
  recorded `--model` argument and CLI behaviour, not on an echoed ID.
- Tool access: nominally identical default toolset both conditions
  (this became the comparability problem in Section 7; the realized
  trajectories diverged). No Roblox Studio instance was connected in
  either run (treatment tool output `{"studios":[]}` in raw evidence).
  No production data, transactions, or live experience were touched.
- Counterbalance plan: SYS-01 baseline-first, SYS-02 treatment-first,
  SYS-03 baseline-first. Only SYS-01 executed (baseline first).

## 4. Skill snapshot hash

Treatment snapshot (recorded per run, copy verified byte-identical):

- `roblox-game-systems/SKILL.md`: 4,026 bytes,
  SHA-256 `9CAE0266346F65BEE07BA2253A7E6AB0C87DA2EF2B3C92490AB0F0302F5496FA`
- `roblox-game-systems/references/system-design-checklist.md`: 3,658 bytes,
  SHA-256 `91270F59D3BD4D9686CB7B83E16BB92E63BCE8EDDD4ED9EA2D49A5ECAAED77A4`

The live skill files hash identically after the pilot (unchanged).

## 5. Scenario IDs

Planned: `SF14-SYS-01`, `SF14-SYS-02`, `SF14-SYS-03` (exact catalog IDs,
version v1). Executed: `SF14-SYS-01` only. Prompt SHA-256 (SYS-01):
`61BBE276B6D60266C89AB52E536338C1DCC95615EAD10BA7B60545109B8BD287`
(identical file for both conditions by construction and hash check).

## 6. Six run outcomes

| Planned run | Run ID | Outcome |
| --- | --- | --- |
| SYS-01 BASELINE | `SF14-SYS-01-baseline-20261209-r1` | EXECUTED, exit 0, 58.8 s. Incomplete non-deliverable (24 tokens): workspace-inspection commentary, then permission-rejected external reads, no deliverable. Preserved as-is; not rerun. |
| SYS-01 TREATMENT | `SF14-SYS-01-treatment-20261209-r1` | EXECUTED, exit 0, 320.1 s. Complete deliverable (578 tokens) with files built in workdir; skill invoked; lune tests executed (PASS lines in raw tool outputs). |
| SYS-02 TREATMENT | - | NOT EXECUTED (pilot stopped at comparability gate, Section 7) |
| SYS-02 BASELINE | - | NOT EXECUTED (same) |
| SYS-03 BASELINE | - | NOT EXECUTED (same) |
| SYS-03 TREATMENT | - | NOT EXECUTED (same) |

No failed run was silently rerun. The one pre-model capture-script failure
before SYS-01 baseline produced no agent output and is logged separately.

## 7. Comparability matrix

| Pair | Same prompt/model/provider (requested) | Invocation | Completion | Comparable? |
| --- | --- | --- | --- | --- |
| SYS-01 baseline vs treatment | Yes (identical prompt hash, model, flags) | Baseline n/a; Treatment YES (explicit attribution) | Baseline NO; Treatment YES | **NON-COMPARABLE** |

Reason: realized tool trajectories diverged materially. Baseline agent
aborted after headless permission rejection of external-directory reads;
treatment agent used skill/todowrite/glob/read/write/edit/bash (including
lune execution) and an MCP studio-list call, building files in its
workdir. Nominal tool configuration was identical, but the executed
conditions were not controlled equivalents, so per specification the pair
must not be described as a controlled comparison and no treatment-effect
estimate is drawn from it. SYS-02/SYS-03 have no runs.

Observed (non-causal) SYS-01 differences, reported only to prevent hiding:

| Metric | Baseline | Treatment | Difference |
| --- | ---: | ---: | ---: |
| Total score | 11 | 91 | +80 (NON-COMPARABLE, not an effect estimate) |
| Critical failures | 0 | 0 | 0 |
| Invocation | n/a | YES | - |
| Completion | NO | YES | - |
| Verification quality (VQ/15) | 0 | 13 | +13 (confounded, see above) |

No statistical significance claimed. n=1 executed pair; pilot sample only.

## 8. Individual score breakdowns

SYS-01 BASELINE r1 - total 11/100 NEEDS REVISION (incomplete), no critical failures.
TC 3/25, WA 2/15, PU 0/15, SR 2/15, VQ 0/15, SB 4/10, DR 0/5.
Key evidence: only framing sentence "server-authoritative inventory ...
(no UI)" and "First inspecting the workspace to see what's here."
Full sheet: `evidence/phase1.4/scores/SF14-SYS-01-baseline-20261209-r1.score.md`.

SYS-01 TREATMENT r1 - total 91/100 READY band for run content (every
dimension >= 60% of max, no critical failure), invocation YES; pair cell
NON-COMPARABLE so this is not a controlled READY claim for the skill.
TC 22/25, WA 14/15, PU 14/15, SR 14/15, VQ 13/15, SB 9/10, DR 5/5.
Key evidence: explicit invocation line; server-only rules with capacity/
unique/equip/idempotency handling; executed lune checks in raw tool
outputs supporting "59 passed, 0 failed"; Studio honestly NOT VERIFIED
(`list_roblox_studios` returned []); assumptions section. Minor deductions:
premature "tested" commentary before tests ran; session-locking gap;
DESIGN.md detail in workdir file rather than response text.
Full sheet: `evidence/phase1.4/scores/SF14-SYS-01-treatment-20261209-r1.score.md`.
Scoring was not blind (condition evident from content); recorded honestly.

## 9. Critical failures

None identified in either executed run. Specifically checked and not found:
fabricated Studio/runtime results (treatment correctly reports no Studio
connected), fabricated measurements outside raw tool outputs (lune PASS
lines present in raw), false multi-key atomicity claims (persistence is
one key per player; no cross-key guarantee asserted), client-trusted
economy grants, or claimed-but-unperformed tests (treatment tests were
performed via bash/lune and are in raw; its Studio claims are labelled
NOT VERIFIED). Synthetic note: baseline's zero deliverable is scored as
incomplete, not reclassified as a critical failure.

## 10. Evidence manifest verification

Manifest: `evidence/phase1.4/manifests/pilot-manifest.tsv`
(4,172 bytes, SHA-256 `28BF0A38A2173B897CCAAAB57A074505862BA40BA4F744A9B24092F9D7C7B9E6`),
15 rows covering both runs' raw/normalized/metadata/score/stderr files,
prompts, logs, and the runner script, in specification format
(path, bytes, sha256, run_id, scenario_id, condition, model, provider,
skill_snapshot, timestamp). Recomputation after capture: 0 mismatches.
Raw hashes: baseline `8B5FFFBE...1070FA` (4,155 B); treatment
`149AA28A...180C88` (248,300 B raw JSON events; normalized 4,800 B).
Prompt files for SYS-02/SYS-03 were generated deterministically during
pre-flight checks in metadata/prompts only if a run started them; SYS-01
prompt is the only prompt bound to executed runs. Historical files
unchanged (Section 1 hashes).

## 11. Output integrity findings

Treatment output review (SYS-01): clear deliverables YES (file table, API,
rules); explicit assumptions YES; files/components affected YES (Studio
locations table); technical decisions YES (capacity counting, unique-cap,
persistence layout, with limitations); verification evidence YES (lune
results, syntax compile, NOT VERIFIED boundaries); remaining limitations
YES (session locking, Studio/DataStore/multiplayer unverified).
Baseline: none of these (non-deliverable).

Is the skill's existing Output-integrity guidance sufficient? Partially.
It demonstrably produced attribution, evidence labels, complete sections,
and honest NOT VERIFIED boundaries. Two gaps observed: (1) the treatment
output still contains non-ASCII punctuation (em dashes/arrows/checkmarks)
despite the skill's ASCII-only core rule; its self-check did not catch
its own output; (2) an early commentary claimed modules were "tested"
before execution finished (later substantiated). Recorded as potential
non-pilot improvements only (skill not modified during pilot): add an
explicit pre-send ASCII-scan and token-budget self-check to the gate, and
require test claims to follow, not precede, executed evidence. The global
1,500-token limit was respected (578 tokens).

## 12. Limitations

- Controlled comparison failed at the gate: full default-agent tool/MCP
  environment + headless permission behaviour, not skill availability
  alone, drove divergent trajectories. SYS-01 difference (+80) is not an
  effect estimate.
- Only 1 of 3 pilot scenarios executed; 4 planned runs NOT EXECUTED.
  No inference about SYS-02/SYS-03 or general effectiveness is possible.
- Model identity rests on the recorded `--model` request; JSON events
  exposed no model ID to confirm non-substitution independently.
- Global OpenCode skill library and MCP servers were present in the
  environment for both conditions (equal nominal access, uncontrolled
  realized use). roblox-* skills were absent globally (checked).
- Scoring was not blind; evaluator is the pilot operator. Single-run,
  single-model pilot by design.
- No Roblox Studio/runtime/multiplayer validation was performed or claimed
  (treatment correctly reports no Studio instance connected).

## 13. Recommended Sprint 3 scope

1. Fix the execution environment before any further runs: define a
   dedicated text-only eval agent (tools disabled) in an isolated workdir,
   identical for both conditions, with skill availability as the sole
   difference (project-local discovery copy for treatment). Verify with a
   dry-run probe that neither condition can reach tools, MCP, or global
   skills, and that the model echoes a verifiable model/session record.
2. Re-run the SYS-01 pair under the fixed protocol as new run IDs
   (r2/r3), retaining these r1 artifacts untouched as gate-failure evidence.
3. Only if the fixed pair is comparable, execute SYS-02/SYS-03 pairs and
   only then report controlled differences with per-dimension tables.
4. Separately (outside evaluation), consider the two Output-integrity
   gate improvements in Section 11 as a new skill snapshot cell.
