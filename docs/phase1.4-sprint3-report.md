# Phase 1.4 Sprint 3 Report: Isolated Text-Only Evaluation

Verdict: INSUFFICIENT EVIDENCE. The text-only isolation gate failed:
this OpenCode environment cannot reliably disable tools for a headless
run, so per specification Section 3 the pilot stopped before any scored
run. No SYS-01/02/03 text-only run was executed. This does not reuse or
upgrade the Sprint 2 (tool-enabled, non-comparable) SYS-01 pair.

## 1. Experiment objective

Establish whether the `roblox-game-systems` skill improves agent output
when baseline and treatment differ ONLY by skill instructions, under
identical text-only conditions (SF-EVAL-1.4, scenario SF14-SYS-01 first,
extension to SYS-02/SYS-03 only if SYS-01 passes the comparability gate).

## 2. Isolation design

Intended design (not achieved, see Section 4): a custom primary agent
with every tool disabled (`tools: false` for bash/edit/write/read/grep/
glob/list/todowrite/todoread/task/skill/webfetch/websearch/question/lsp),
identical for both conditions; identical model/provider/parameters,
prompt, system environment, and output constraints; treatment differs
only by the exact skill snapshot (SKILL.md SHA-256
`9CAE0266346F65BEE07BA2253A7E6AB0C87DA2EF2B3C92490AB0F0302F5496FA` plus
reference `91270F59...`) supplied as attached context, since the skill
tool itself would be a tool. Baseline receives no skill files. Fresh
`opencode run` session per run; existing capture procedure (Sprint 2
runner pattern, anti-overwrite, immutable raw) would have been reused
with new run IDs. No instruction-only suppression was used or accepted:
the specification explicitly forbids simulating disabled tools by asking
the model not to use tools that remain available.

## 3. Model/provider identity evidence

- Requested for every probe: model `opencode/muse-ember-1.1-free`,
  provider `opencode`, CLI OpenCode 1.19.6, flags
  `--pure --format json` (plus `--agent` where stated).
- The exact model string appears in the current `opencode models` list.
- Actual model identity: NOT VERIFIED. JSON event streams (Sprint 2 raw
  and Sprint 3 control probes) contain no model-ID field found by
  extraction; token counts are present but do not identify the model.
  Per Section 4, identity is therefore classified ASSUMPTION/NOT VERIFIED
  (requested configuration recorded; provider-level identity not proven
  from CLI argument alone). Both conditions would have used the identical
  requested configuration; no model change occurred between probes.

## 4. Preflight results

Controls (completed instantly, zero tool_use):
- Default agent, trivial prompt: completed ("DONE").
- Plain custom agent (no restrictions): completed ("DONE").

Isolation attempts (all hung until externally timed out, no output):
1. File agent `evaltext` (tools:false + permission "*": deny), tool-soliciting probe via subprocess: killed at 360 s.
2. Same agent tools-only, tool-soliciting probe: killed at 300 s.
3. Same agent tools-only, trivial prompt: killed at 240 s.
4. Config-based agent (workdir `opencode.json`, tools:false + permission deny), trivial prompt: killed at 180 s.
5. File agent permission-deny-only, trivial prompt: killed at 180 s.

`opencode debug agent evaltext` confirms the configuration parses
(deny entries resolve last; tools map false), so the failure is at
execution in this ECC-heavy global configuration, not authoring.
Full log: `evidence/phase1.4/logs/sprint3-preflight-isolation-20261209.log`.
Preserved probe agent definition:
`evidence/phase1.4/metadata/work-probe-textonly/.opencode/agents/evaltext.md`.

## 5. Run metadata

No scored runs. No new run IDs were allocated; Sprint 2 run IDs and
hashes are preserved untouched (baseline raw `8B5FFFBE...`,
treatment raw `149AA28A...`, re-verified prefixes at sprint end.)
SYS-01 BASELINE text-only: NOT EXECUTED.
SYS-01 TREATMENT text-only: NOT EXECUTED.
SYS-02 / SYS-03 (both conditions): NOT EXECUTED (extension rule not reached).

## 6. Raw evidence references

No Sprint 3 raw scored outputs exist. Preflight evidence preserved:
probe agent definition and isolation log above; Sprint 3 manifest
`evidence/phase1.4/manifests/sprint3-preflight-manifest.tsv`
(evaltext.md 459 B `E4D281DC...`, isolation log 1,885 B `F338F1E2...`).
Control probes ran in Windows Temp directories that were removed;
their results are recorded in the isolation log only (no scored claim
depends on them). Sprint 2 raw/normalized/scores remain the only
executed SYS-01 evidence and stay NON-COMPARABLE (tool-enabled).

## 7. Manifest verification

Sprint 3 preflight manifest written from actual disk contents and matches
the two preserved probe artifacts. Historical verification at sprint end:
scenario catalog `BAE97360...`, specification `418D9E6C...`, answer key
`33192EA7...`, Sprint 2 report `32D8D612...`, game-systems SKILL.md
`9CAE0266...`, Sprint 2 raw files `8B5FFFBE...` / `149AA28A...`; all
unchanged. No historical evidence modified.

## 8. Score breakdown

None. No text-only output exists to score; assigning scores to hung
probes (which produced no output) or reusing Sprint 2 tool-enabled
scores would fabricate a text-only result. Sprint 2 SYS-01 scores
(baseline 11, treatment 91) remain tool-enabled and non-comparable and
are not carried into this sprint.

## 9. Comparability decision

FAIL at the gate / pair NON-COMPARABLE by non-execution: identical tools
availability (none) could not be established for either condition, so
the Section 7 checklist cannot be satisfied (tool availability,
independent sessions with verified isolation, successful skill
availability in treatment under text-only constraints). No treatment
difference is calculated. Extension to SYS-02/SYS-03 not triggered.

## 10. Critical failures

None in Sprint 3 (no agent outputs were produced). The preflight hangs
are infrastructure failures of the evaluation environment, recorded as
such, not agent critical failures, and not hidden inside any score.

## 11. Limitations

- This environment (OpenCode 1.19.6 with a large global ECC/agent/skill/
  MCP configuration, even under `--pure`) hangs on every tested
  tools-disabled agent configuration. A clean/minimal OpenCode profile
  (isolated config directory without global agents, hooks, MCP servers,
  or the global skill library) was not available to test within Sprint 3
  constraints and must not be assumed equivalent.
- Model identity is NOT VERIFIED from event streams (Section 3); any
  future text-only cell must solve echo-verification or explicitly carry
  the ASSUMPTION label (comparability within a cell can still hold).
- Sprint 2's tool-enabled divergence stands: text-only results must
  never be pooled with it (Section 9 of the sprint brief).

## 12. Recommended next phase

Sprint 4 (environment-first, still no scoring until the gate passes):
1. Create an isolated OpenCode profile (dedicated config/data dirs with
   no global agents, plugins, MCP servers, or skill library) and prove,
   with a tool-soliciting probe, that a tools:false agent completes with
   zero tool_use events for both a trivial prompt and a task prompt.
2. Record verifiable model identity (provider/session metadata echoed
   by the server, or an explicit ASSUMPTION label accepted in advance).
3. Only then run the SYS-01 text-only pair with new run IDs, apply the
   comparability gate, and extend to SYS-02/SYS-03 if it passes.
4. Keep the tool-enabled question as a separate, later experiment with
   its own controls for permissions, filesystem, MCP, and runtime.
