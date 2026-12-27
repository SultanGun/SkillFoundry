# Phase 1.4 Sprint 6 Report: Controlled SYS-01 Baseline vs Treatment Experiment

Verdict: INSUFFICIENT EVIDENCE. The comparability gate failed during
execution: the Sprint 5.1-vetted restrictive agent (`evalv2f`) does not
actually enforce tool denial in OpenCode 1.19.6, demonstrated by a
treatment run that successfully invoked 27 tools. Per specification the
pilot stopped; no valid score difference is presented, and no rubric
scores are assigned to the preserved runs (scoring a falsified protocol
would manufacture a comparison). SYS-02/SYS-03 were not addressed.

## 1. Experimental design and frozen configuration

- Scenario: `SF14-SYS-01` v1 only, exact catalog prompt construction
  (Context + Task + Expected deliverables + Explicitly unavailable +
  global constraints), prompt SHA-256
  `61BBE276B6D60266C89AB52E536338C1DCC95615EAD10BA7B60545109B8BD287`,
  identical for every run (also matches the Sprint 2 prompt hash).
- Frozen hashes verified before runs: catalog `BAE97360...`,
  specification `418D9E6C...`, answer key `33192EA7...`, skill snapshot
  SKILL.md `9CAE0266...`, reference `91270F59...`, isolated config
  `F0018FD5...`, evalv2f agent file `6A5E3BED...`. OpenCode 1.19.6.
- Profile (Sprint 5.1 D3c combo): XDG_CONFIG_HOME isolated profile,
  XDG_DATA_HOME/XDG_CACHE_HOME/XDG_STATE_HOME explicit real paths,
  fake HOME/USERPROFILE, workdirs under `C:\Temp\sf51-sys01\<run_id>`
  (outside home tree), `--pure --format json --agent evalv2f
  --model opencode/muse-ember-1.1-free`, 300 s bounded timeout.
- Conditions: BASELINE no skill files; TREATMENT same prompt/flags plus
  SKILL.md and reference attached via `--file=` (skill tool itself is
  denied by evalv2f permissions in intent). Counterbalanced planned
  order B1 T1 B2 T2 B3 T3; fresh session per run; answer key never in
  agent context (prompt hash and catalog-only extraction audited).
- Serving model identity: NOT VERIFIED (requested/recorded identity
  only; session metadata in Sprint 5.1 showed modelID client-side).

## 2. Run matrix (actual outcomes)

| Run ID | Condition | Exit | Runtime | Raw bytes | Tool_use events | Outcome |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| SF14-SYS-01-BASELINE-20261210-r1 | BASELINE | 0 | 121.6 s | 13,542 | 0 | Complete text design (1,769 tokens; over the 1,500 limit) |
| SF14-SYS-01-TREATMENT-20261210-r1 | TREATMENT | 1 | 2.3 s | 0 | 0 | Infrastructure failure: variadic `--file` consumed prompt (preserved) |
| SF14-SYS-01-TREATMENT-20261210-r2 | TREATMENT | 1 | 2.4 s | 0 | 0 | Same argparse failure with `--file=` before prompt (preserved) |
| SF14-SYS-01-BASELINE-20261210-r2 | BASELINE | 0 | 27.2 s | 11,421 | 0 | Complete text design (1,367 tokens) |
| SF14-SYS-01-TREATMENT-20261210-r3 | TREATMENT | 0 | 257.3 s | 174,061 | **27 successful** | INVALID text-only run: built/executed a Python implementation in workdir via read/glob/bash/write/edit/todowrite |
| B3, T4-T6 (planned valid set) | - | - | - | - | - | NOT EXECUTED (gate failure stop) |

After T3, remaining runs were stopped. T1/T2 replacement logic and the
argtest that identified prompt-first `--file` ordering are documented in
`evidence/phase1.4/logs/sprint6-T1-argparse-failure.log`. T3's workdir
files exist only under `C:\Temp\sf51-sys01\...r3` (outside the repo);
their contents are preserved inside the raw JSON event stream.

## 3. Runtime enforcement finding (correction to Sprint 5/5.1)

VERIFIED from OpenCode logs + raw events: session `ses_d9f5b7fd...` ran
as `agent=evalv2f mode=primary`, yet read/glob/bash/write/edit/todowrite
all completed successfully. Therefore the V1 file-agent `permissions`
list deny-all does NOT enforce denial at execution in this build;
Sprint 5 M11/M12 and Sprint 5.1 R3/R4 zero-tool outcomes were model
non-attempts on trivial prompts, not enforcement. This correction is
recorded in `evidence/phase1.4/logs/sprint6-enforcement-falsification.log`;
Sprint 5.1's report is not modified. Zero-tool payload configurations
additionally fail at the provider (Sprints 4-5), leaving NO tested
configuration in this environment that both completes and provably
blocks tools. B1/B2 happened to make zero tool calls, but under a
falsified enforcement mechanism they cannot certify a text-only cell.

## 4. Comparability gate

| Requirement | Result |
| --- | --- |
| Six fresh sessions or documented incomplete runs | FAIL (2 baseline complete, 2 treatment infra failures, 1 treatment invalid, rest not executed) |
| Identical prompt hash | PASS (61BBE276... all attempted runs) |
| Identical model/provider configuration | PASS as requested/recorded (serving identity NOT VERIFIED) |
| Identical restrictive agent configuration | PASS as configured (evalv2f everywhere) |
| Identical tool restrictions (effective) | **FAIL** (restrictions not enforced; T3 used 27 tools) |
| Baseline contains no target skill | PASS (no attachments/discovery; workdir empty) |
| Treatment contains only target skill | NOT VERIFIED (attachments sent, but `file_part_events=0` in exported events and T3 ignored the Roblox framing, building Python) |
| No unexpected tools used | **FAIL** (T3) |
| All raw outputs preserved | PASS (manifest, Section 6) |
| Manifest hashes match | PASS (0 mismatches) |

Material condition failure => comparative analysis stopped.

## 5. Scores

Not assigned. Assigning rubric scores and subtracting would present an
invalid difference across unlike conditions (text-only baselines vs a
tool-built treatment implementation, with failed/missing siblings).
No baseline/treatment distribution, average, or effect is reported.
Individual preserved outputs remain available for qualitative audit in
`evidence/phase1.4/normalized/sys-01/` (B1 1,769 tokens, B2 1,367 tokens,
T3 466 tokens of assistant text plus tool-built files in raw events).

## 6. Critical failures

None asserted as rubric critical failures, because scoring was withheld
at the gate. Protocol failures are recorded separately above: T1/T2
CLI argparse infrastructure failures; T3 enforcement failure (invalid
run, preserved). No fabricated runtime claims were detected in B1/B2
normalized texts at inspection level; T3's test-pass claims refer to
its own workdir test execution visible in raw tool outputs and belong
to the invalid tool-enabled trajectory, not to this experiment.

## 7. Evidence manifest verification

`evidence/phase1.4/manifests/sprint6-sys01-manifest.tsv`: 24 rows
(runner, prompt file, all five sessions' raw/normalized/metadata/stderr,
failure and falsification logs), recomputation 0 mismatches, SHA-256
`120A7EE071EB3076AB4534F0E727C6B5BC1513A20862CA62D679A079DC995CED`.
Historical hashes unchanged: catalog `BAE97360...`, Sprint 5.1 report
`92ED85CF...`, SKILL.md `9CAE0266...`, Sprint 2 raw `149AA28A...`.

## 8. Limitations

- The installed OpenCode 1.19.6 V1 runtime lacks a demonstrated
  enforceable no-tools agent for this provider/model: zero-tool payloads
  are rejected with a free-limit error then hang in retry (Sprints 4-5),
  permissions-list deny is not enforced (this sprint), and legacy
  tools/permission maps strip payloads to the same failure.
- Treatment injection observability is weak: `--file` attachments did
  not appear as file-part events in T3's stream, and the model ignored
  the Roblox framing; future designs must verify injection via session
  export user-message parts before scoring.
- Serving model identity remains NOT VERIFIED; scoring was not blind;
  n=3 target was not reached (valid pairs: 0).

## 9. Recommendation for Sprint 7

1. Freeze ONE agent for all scored runs based on the only completing
   shape with auditable boundaries: `evalone` (single `read` tool in
   payload; everything else absent; empty workdir; external reads
   require approval that headless runs deny - Sprint 2 evidence), in
   the Sprint 5.1 isolated profile with outside-home workdirs.
2. Treatment delivery by project-local discovery copy INSIDE the
   treatment workdir `.opencode/skills/roblox-game-systems/` (readable
   by the sole read tool, observable in raw events) instead of `--file`
   attachment injection; baseline workdir contains no skill copy.
   Any successful read outside the workdir invalidates the run.
3. Re-run the full 3v3 SYS-01 set under that single frozen agent with
   new run IDs; keep this sprint's sessions as falsification evidence.
4. Verify injection from session export (user-message/file parts or
   read-tool inputs) BEFORE scoring; only then apply the comparability
   gate and rubric blind-practically. No SYS-02/03 until SYS-01 passes.
