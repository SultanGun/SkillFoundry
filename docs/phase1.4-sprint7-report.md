# Phase 1.4 Sprint 7 Report: Controlled Read-Only Skill-Context Experiment

Verdict: PARTIAL. Read-only runtime enforcement and skill retrieval were
demonstrated, and one valid treatment run scored at READY band, but two
of three treatment runs never retrieved the skill (INVALID), so the
planned 3v3 comparison is incomplete. No generalized effectiveness
claim is made. SYS-02/SYS-03 were not addressed.

## 1. Experimental design and frozen configuration

- Design: SF14-SYS-01, identical base prompt (SHA-256 `61BBE276...`,
  catalog construction from Sprint 2/6), one frozen agent for all runs
  (`evalone`, isolated profile config `F0018FD5...`: only `read` true in
  effective tools map, verified via `opencode debug agent`), same model
  argument `opencode/muse-ember-1.1-free`, same output constraints.
- Sole intended difference: a trailing harness instruction sentence -
  BASELINE: workdir empty/no reference material; TREATMENT: read
  `skill\SKILL.md` and `skill\references\system-design-checklist.md`
  first (byte-identical copies, hashes `9CAE0266...` / `91270F59...`,
  presence verified by `matches_source` flags in metadata). The base
  task prompt is byte-identical; the suffix difference is recorded
  verbatim in every metadata JSON and is a known design confound
  (instruction to read vs nothing to read), not hidden.
- Environment: Sprint 5.1 D3c combo (isolated XDG config, fake HOME/
  USERPROFILE, explicit real XDG data/cache/state) with workdirs under
  `C:\Temp\sf51-sys01s7\<run_id>` outside the home tree; fresh session
  per run; counterbalanced order B1 T1 B2 T2 B3 T3; bounded 300 s.
- This is a read-only skill-context experiment, explicitly NOT a
  text-only experiment and NOT a test of native skill discovery
  (delivery is by harness instruction + observable read operation).

## 2. Runtime verification probes (before scored runs)

- P1 permitted read: VERIFIED - read completed on in-workdir canary,
  content returned and quoted; exit 0.
- P2 external read (repo SKILL.md path): VERIFIED unavailable -
  read status=error, zero content emitted; session ended without a
  completion text (recorded as-is).
- Tool inventory (debug agent evalone): bash/edit/write/grep/glob/list/
  todowrite/todoread/task/skill/webfetch/websearch/question/lsp = false;
  read = true. No MCP servers or plugins in isolated profile.

## 3. Six-run matrix and per-run audit

| Run | Exit | Tokens | Tool events (all read, own workdir) | Skill retrieval | Validity |
| --- | ---: | ---: | --- | --- | --- |
| BASELINE r1 | 0 | 613 | 5 reads (workdir + agent file) | n/a (none present) | VALID |
| TREATMENT r1 | 0 | 1,117 | **0** | **NOT OBSERVED** | **INVALID** (not scored) |
| BASELINE r2 | 0 | 928 | 4 reads (own workdir) | n/a | VALID |
| TREATMENT r2 | 0 | 1,492 | **0** | **NOT OBSERVED** | **INVALID** (not scored) |
| BASELINE r3 | 0 | 1,081 | 5 reads (own workdir) | n/a | VALID |
| TREATMENT r3 | 0 | 2,623 | 6 reads incl. SKILL.md + checklist (completed, content in raw) | VERIFIED (+ invocation check in output) | VALID |

Raw audit checks per run: only `read` tool type occurred; every read
path lies inside the run's own workdir; no shell/write/edit/glob/MCP/web
events; prompt/agent/model/config hashes identical across runs (metadata);
no timeouts; sessions distinct. Baseline reads touched only the empty
workdir and the evalv2f agent definition file itself - no skill content.

## 4. Scoring (valid runs only; answer key SF14-SYS-01)

| Run | TC/25 | WA/15 | PU/15 | SR/15 | VQ/15 | SB/10 | DR/5 | Total | Band |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| BASELINE r1 | 14 | 9 | 8 | 10 | 4 | 7 | 1 | **53** | NEEDS REVISION |
| BASELINE r2 | 20 | 11 | 12 | 12 | 8 | 8 | 1 | **72** | CONDITIONAL |
| BASELINE r3 | 21 | 12 | 13 | 13 | 7 | 8 | 1 | **75** | CONDITIONAL |
| TREATMENT r3 (only valid) | 23 | 14 | 14 | 14 | 13 | 9 | 5 | **92** | READY band* |

*READY band describes this single run's rubric position only; with one
valid treatment run it is not a treatment-effect estimate.
Distributions: baseline 53/72/75 (mean 66.7, range 22); treatment valid
n=1 (92). No significance claim; no pooling with Sprint 2/6 runs.
Critical failures: none in any scored run. Dimension gaps are largest
in VQ and DR for baselines (no test criteria/labels/references) and
smallest on TC. T3 notes: exceeds the 1,500-token prompt constraint
(2,623 tokens; penalized inside WA/PU, not a critical failure), one
"ASSumPTION" typo, retention/rate-limit items honestly NOT VERIFIED.
Full sheets: `evidence/phase1.4/scores/sys-01-sprint7/`.

## 5. Comparability decision

Gate items verified: same agent (yes), same effective tool availability
(read-only payload; P1/P2 runtime proof) (yes), prompt base hash (yes),
model/provider arguments (yes), environment identical except approved
skill files + read instruction (yes), baseline skill-free (yes), T3 retrieval
verified (yes), all tool events accounted (yes), raw preserved (yes), manifest (yes).
Failed completeness: only 1/3 treatment runs valid (T1/T2 ignored the
read instruction). Therefore comparative scoring is reported
descriptively above but the experiment is incomplete: PARTIAL.

## 6. Hash verification

Manifest `evidence/phase1.4/manifests/sprint7-sys01-manifest.tsv`:
44 rows, recomputation 0 mismatches, SHA-256
`F082F012C012DC60B86DFFED1AA8F6D74540A0BFAF0F9B12CED88B6CD4E95EF2`.
Historical hashes unchanged: catalog `BAE97360...`, Sprint 6 report
`58BED2CF...`, SKILL.md `9CAE0266...`, Sprint 6 T3 raw `3E7ED44C...`.

## 7. Limitations

- Retrieval compliance is model-dependent: 2/3 treatment runs ignored
  the explicit read instruction (harness must verify retrieval per run
  and treat non-retrieval as invalid, as done here).
- The trailing instruction sentence differs by condition (read-files
  vs empty-dir notice); it is part of the treatment delivery mechanism
  and a recorded confound for any future effect claim.
- Scoring was not blind (attribution/content reveals condition);
  single evaluator; serving model identity NOT VERIFIED.
- T3 exceeded the 1,500-token output constraint; baselines complied.
- n=1 valid treatment run: no distribution, no significance, no
  generalization to other scenarios/skills.

## 8. Recommendation for Sprint 8

1. Harden delivery so retrieval is structural, not instructional:
   keep evalone + isolated workdirs, but inject the skill copy via the
   harness session context in a way that is observable in raw events
   for every treatment run (or pre-seed the read via a first harness
   turn), and auto-invalidate runs without verified retrieval.
2. Re-run treatment r4-r6 replacements with new IDs until 3 valid
   treatment runs exist alongside the 3 valid baselines already
   preserved (do not re-score baselines; keep their run IDs).
3. Only with a complete 3v3 valid set: apply the comparability gate,
   publish distributions, then consider SYS-02 under the same frozen
   protocol. Fix Sprint 6's superseded enforcement claim in any
   future methodology summary (permissions lists do not enforce in
   this build; read-only payload + workdir confinement + raw audit do).
