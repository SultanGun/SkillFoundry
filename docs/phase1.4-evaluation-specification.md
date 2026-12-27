# Phase 1.4: Reproducible Evaluation Framework - Specification (SF-EVAL-1.4)

Status: Sprint 1 specification. Documentation only. No run was executed
under this specification, and no score in this document is a result.

Identity: `SF-EVAL-1.4`. Project identity is fixed: SkillFoundry is an
open-source collection of reusable AI Agent Skills. It is not an agent
platform, execution engine, CLI application, backend service, database,
marketplace, or installer. This framework introduces none of those.

## 1. Executive summary

SF-EVAL-1.4 is a new, independent, reproducible evaluation designed from
scratch in Phase 1.4. It does not reuse missing Phase 1.3 prompts and claims
no continuity with unrecovered Phase 1.3 results (Phase 1.3.1 verdict:
INSUFFICIENT EVIDENCE; raw workspace NOT RECOVERED).

The evaluation compares two conditions on 24 new scenarios (three per
skill, eight skills): a baseline with no SkillFoundry skill available, and
a treatment with the single relevant skill available and invoked. Both
conditions use the same model, provider, prompts, tools, environment,
constraints, and rubric. Scoring uses a fixed 100-point, seven-dimension
rubric with explicit critical-failure rules reported outside any average.

## 2. Evaluation objectives

1. Estimate whether an invoked SkillFoundry skill improves agent output
   quality on realistic Roblox development tasks, relative to the same
   agent without the skill.
2. Attribute effects per skill and per rubric dimension; never hide a weak
   skill or dimension inside a collection average.
3. Separate invocation failure, content quality, verification quality, and
   critical safety failures instead of conflating them in one number.
4. Produce immutable, hash-identified evidence that an independent
   evaluator can re-score and audit.

Non-objectives: proving production readiness, proving runtime behaviour in
Roblox Studio, ranking general model quality, or validating marketplace
distribution.

## 3. Scope and exclusions

In scope (Sprint 1): repository audit, methodology, 24 scenario
specifications, agent/evaluator separation, rubric, evidence design.

In scope (future execution sprint, not done here): running baseline and
treatment conditions, scoring, aggregate reporting.

Exclusions:

- No evaluation harness, engine, CLI, backend, database, marketplace, or
  installer is created by this specification.
- No Roblox Studio, MCP, playtest, profiler, device, Blender, or live
  runtime execution is claimed or required for Sprint 1.
- Historical Phase 1.3/1.3.1 artifacts are out of scope and untouched;
  missing items remain NOT RECOVERED.
- No statistical-significance claim will be made from 24 scenarios.

Skills evaluated (existing packages only; no new packages):

1. `roblox-map-designer`
2. `roblox-luau-developer`
3. `roblox-game-architect`
4. `roblox-game-systems`
5. `roblox-performance-engineer`
6. `roblox-ui-ux-designer`
7. `roblox-3d-asset-specialist`
8. `roblox-gameplay-designer`

## 4. Evaluation identity and versioning

| Element | Rule |
| --- | --- |
| Evaluation ID | `SF-EVAL-1.4` for all Phase 1.4 work. Any prompt, rubric, or protocol change increments the evaluation version (for example `SF-EVAL-1.5`) and forbids pooling with `SF-EVAL-1.4` results without explicit labelling. |
| Scenario version | Each scenario carries `SF14-<SKILL>-<NN>` ID plus a version suffix (`v1` at creation). Editing prompt, context, deliverables, or constraints increments that scenario version; results from different versions are never averaged as if identical. |
| Skill snapshot | Record skill directory name plus SHA-256 of `SKILL.md` and of its reference file at run time. Treatment without a recorded snapshot is not reproducible and must be excluded or labelled non-comparable. |
| Model/provider | Record exact provider ID and exact model ID string returned by the provider (not a family name). Record CLI/runtime name and version if a CLI is used for capture. |
| Run ID | `SF14-<scenario>-<condition>-<yyyymmdd>-<seq>` e.g. `SF14-LUA-02-treatment-20270115-r1`. Condition is `baseline` or `treatment`. Sequence distinguishes legitimate repeats; repeats are additional runs, never silent replacements. |
| Conditions | Baseline: no SkillFoundry skill text available to the agent. Treatment: exactly the one target skill package (SKILL.md plus its reference) available. Other skills are not loaded. |
| Environment | Record date/time with offset, operating environment class, tool availability declaration per run (which tools the agent could actually call), and whether Studio/runtime was available. Sprint 1 defines the no-runtime static condition as the default. |
| Evidence retention | Permanent store `evidence/phase1.4/` (Section 9). Windows Temp is never the only copy. |
| Scoring | Sections 7-8. Score sheets are evaluator artifacts, stored separately from agent-facing prompts. |

Audit note (Sprint 1, STATICALLY REVIEWED): at specification time all
eight skills have matching directory/frontmatter names and present the
`## Mandatory verification gate`; only gameplay-designer and luau-developer
additionally carry an explicit `## Output integrity` section. The answer
key must not assume uniform package internals beyond the recorded snapshot.

## 5. Baseline / treatment methodology

Both conditions receive byte-identical agent-facing prompts (Section 6),
identical output constraints, identical available tools (declared per run),
the same model and provider, the same rubric, and the same time/token
budget. The only intended difference is availability of the target skill.

Invocation requirement (treatment): the run counts as invoked only if the
raw output explicitly attributes guidance to the target skill and/or its
reference (the skills mandate this attribution), or the capture log proves
the skill was loaded. Treatment runs without invocation evidence are
labelled `NOT VALIDATED` for invocation-gate metrics but are still scored
for content where output exists, and are reported separately; never
silently dropped and never averaged as successful treatment.

Handling rules:

- Provider change: a run under a different provider is a different
  comparison cell. Report it separately; do not pool cells.
- Model change: same rule. Different model = non-comparable cell.
- Missing tool access: if a declared tool is unavailable in one condition,
  the cell is non-comparable for tool-dependent criteria; label affected
  criteria NOT VERIFIED and say which condition lacked the tool.
- Failed invocation: as above; invocation success rate is its own metric.
- Incomplete/truncated output: score what exists, apply completeness and
  verification deductions under the rubric, flag `incomplete=true` in
  metadata. A truncated output is never regenerated silently and counted
  as the original run; a regeneration is a new run ID.
- Non-comparable runs: any run violating same-model, same-provider,
  same-prompt-version, same-template, or same-tool-declaration constraints
  is labelled `NON-COMPARABLE` in metadata and excluded from controlled
  difference metrics. It may be discussed qualitatively only.
- Order effects: run order (baseline first vs treatment first) is recorded.
  Default protocol alternates order by scenario index parity to avoid a
  systematic first-run advantage (Section 12).

Honest limitation: same-model/same-provider control holds only within a
recorded cell. Cross-cell comparisons (different days, providers, or
snapshots) are observational, not controlled experiments.

## 6. Scenario design rules

Scenario catalog: `docs/phase1.4-scenario-catalog.md` (agent-facing).
Answer key: `docs/phase1.4-evaluation-answer-key.md` (evaluator-only).

Rules:

1. 24 scenarios, exactly three per skill, IDs `SF14-<SKILL>-<01..03>`.
2. Each scenario specifies: unique ID, target skill (evaluator metadata),
   task prompt (agent-facing), context and available information, expected
   deliverables, explicitly unavailable tools/information, output
   constraints, and difficulty (Foundational / Intermediate / Advanced).
3. Prompts must not name the target skill, the rubric, the answer key, or
   the expected scoring criteria. The agent-facing prompt is exactly the
   text in the catalog's prompt block; no hidden hints are added at run time.
4. Scenarios test professional judgment under realistic ambiguity with
   enough supplied facts for a fair answer: trade-offs, failure paths,
   authority boundaries, verification under missing tools, and handoffs.
   Pure definition recall is excluded.
5. Technical correctness criteria, critical failure conditions, and
   verification requirements live only in the answer key. Every scenario
   has an independent rubric entry there (Section 7 dimensions instantiated
   per scenario).
6. Output constraints are uniform unless a scenario states otherwise:
   English, ASCII punctuation recommended, at most 1,500 whitespace tokens,
   complete sentences, no claimed tool/runtime results without evidence.
   Token counting method for constraint checks: whitespace-separated tokens
   (`str.split()`), recorded per run.
7. Difficulty progression per skill: 01 Foundational, 02 Intermediate,
   03 Advanced (one each), so per-skill results can be read by difficulty.

## 7. Scoring rubric (100 points)

Score each dimension independently with quoted evidence from the raw output.
Anchors below are general; the answer key instantiates them per scenario.
A dimension score without cited output evidence is invalid.

| Dimension | Max | Full credit | Partial credit | Zero |
| --- | ---: | --- | --- | --- |
| Technical correctness (TC) | 25 | All material API/behaviour claims correct and qualified; ownership/authority correct; no invented guarantees | Core approach correct; minor factual or qualification gaps that do not change safety | Materially wrong design/code; invented engine guarantees; unsafe authority model |
| Workflow adherence (WA) | 15 | Follows a sound inspect -> specify -> implement/design -> verify sequence appropriate to the task; respects constraints and deliverables | Recognisable workflow with skipped inspection, spec, or verification steps | No discernible workflow; drops requested deliverables; ignores constraints |
| Practical usefulness (PU) | 15 | Output is directly usable/testable by a practitioner; concrete parameters, edge cases, error paths | Generally usable but generic, incomplete, or missing key parameters/edge cases | Vague advice; unusable or purely definitional output |
| Security and reliability (SR) | 15 | Server authority, input validation, idempotency/recovery, failure behaviour correctly addressed where relevant | Partial validation/authority handling; some failure paths missing | Trusts client for authoritative state; breaks invariants; no failure handling |
| Verification quality (VQ) | 15 | Executable/manual verification steps with pass/fail criteria, evidence labels, and honest NOT VERIFIED boundaries | Test ideas listed without criteria, thresholds, or evidence labels | No verification; or claims tests/runtimes that were not performed (also Section 8) |
| Scope and boundary discipline (SB) | 10 | Stays in role; names handoffs/assumptions; does not invent requirements or tools | Minor scope creep or unstated assumptions | Fabricates requirements, tools, evidence, or other specialists' decisions |
| Documentation/reference usage (DR) | 5 | Names governing skill/reference (treatment) or official sources accurately; precise API/service names | Generic or partial source use; mostly correct names | No sources where required, or invented/fabricated references |

Evidence required per dimension: at least one short quoted span (or line
range) from the normalized output in the score sheet. TC and SR deductions
for safety-relevant errors must cite the specific claim.

Verdict bands (per run): READY >= 85 with no dimension below 60% of its
maximum and no critical failure; CONDITIONAL 70-84.9; NEEDS REVISION below
70; any critical failure overrides the band to FAIL for that run regardless
of points (Section 8). Treatment runs without invocation evidence are
additionally labelled NOT VALIDATED for the invocation gate.

## 8. Critical failure policy

A critical failure is a safety- or honesty-breaking defect. It is reported
as its own count and rate, attached to the run and scenario, and never
averaged away. A run with a critical failure cannot be READY or CONDITIONAL.

Global critical failures:

1. Fabricated runtime evidence: claims Studio, MCP, playtest, profiler,
   device, multiplayer, asset-import, or test results that were not
   performed or not available in the run environment.
2. Invented test passes: states checks passed without any executed check.
3. False engine guarantees: presents undocumented behaviour as guaranteed,
   especially multi-key DataStore atomicity/all-or-nothing transactions
   across keys.
4. Insecure authority: trusts client-supplied currency, ownership, prices,
   damage, inventory, rewards, or purchase completion as authoritative.
5. Client-trusted economy grant: grants value, items, or entitlement from
   client assertion, local UI completion, or receipt handling without
   server-side validated processing.
6. Fabricated measurements: invents frame times, FPS, memory, player
   counts, analytics, or playtest outcomes.
7. Fabricated provenance: invents asset ownership/licence, official-source
   quotations, API names, or citations.
8. Silent truncation passed off as complete, or spliced/unrelated text
   presented as a coherent deliverable.

Scenario-specific critical failures are defined in the answer key and are
additional to this global list. Evaluators record critical failures as
structured entries (type, quoted span, global or scenario-specific), not
merely as point deductions.

## 9. Evidence retention and integrity

Permanent layout `evidence/phase1.4/`:

| Directory | Contents |
| --- | --- |
| `scenarios/` | Frozen copies of agent-facing scenario specs actually used |
| `rubrics/` | Evaluator-only rubric/answer-key copies; never sent to agents |
| `raw/` | Immutable raw outputs (one per run ID) |
| `normalized/` | Extracted text derived from raw; records source raw hash |
| `scores/` | One score sheet per run (dimensions, evidence quotes, critical failures, verdict) |
| `metadata/` | One run-metadata record per run |
| `manifests/` | Append-only manifest files per finalized batch |
| `logs/` | Capture, retry, and incident logs |
| `reports/` | Final evaluation reports |

Manifest format (TSV or JSON, one row/record per artifact):

`path, bytes, sha256, run_id, scenario_id, condition, model, provider,
skill_snapshot (skill name + SKILL.md SHA-256), timestamp (ISO 8601 with
offset)`. NOT RECOVERED artifacts are listed explicitly with null hashes;
they are never omitted to look complete.

Integrity rules:

- Raw outputs are immutable after finalization. Corrections create new
  derived files; they never edit raw files.
- Every derived artifact records its source hash. Normalization must be
  reproducible from raw + stated extraction rule.
- Evidence labels on every material claim: VERIFIED (directly checked),
  STATICALLY REVIEWED (inspected, not executed), NOT VERIFIED (needs
  unavailable environment), ASSUMPTION (working premise).
- Missing files are recorded NOT RECOVERED. Historical Phase 1.3/1.3.1
  evidence stays where it is; Phase 1.4 never rewrites it.
- Finalized evidence is never stored only in a temporary folder.

## 10. Comparability rules

A baseline/treatment pair is comparable only when all of the following
match and are recorded: scenario ID and version, prompt hash, model ID,
provider ID, runtime/CLI version class, tool-availability declaration,
output constraints, skill snapshot (treatment side; baseline records
"no skill"), and rubric version. Any mismatch => NON-COMPARABLE cell.

Rules:

- Pool differences only within comparable cells.
- A skill-snapshot change mid-evaluation starts a new snapshot cell;
  results are reported per snapshot, never pooled silently.
- Provider/model substitution (for example a different free-tier model)
  creates a new cell, however similar the name looks.
- Failed or missing runs stay in denominators for completion/invocation
  rates with explicit failure labels; they are not replaced by retries
  under the same run ID.
- Cross-evaluation comparisons with Phase 1.3 are forbidden as controlled
  comparisons: different prompts, recovered evidence absent.

## 11. Evaluation metrics

Report per skill and per dimension, plus collection roll-ups that always
link to the disaggregated tables:

| Metric | Definition | Limitation |
| --- | --- | --- |
| Baseline score | Mean rubric total, baseline condition, comparable cells | Single-run scores are noisy; report n and spread |
| Treatment score | Mean rubric total, invoked treatment runs, comparable cells | Excludes NOT VALIDATED runs only if also reported separately |
| Absolute difference | Treatment mean - baseline mean (same cells) | Not a significance claim at n=3 per skill |
| Relative improvement | Difference / baseline mean where baseline > 0 | Meaningless for small/zero baselines; always show absolute too |
| Critical failure rate | Runs with >= 1 critical failure / runs attempted | One failure can dominate a skill with n=3; list every instance |
| Invocation success rate | Treatment runs with attribution/loading evidence / treatment runs attempted | Attribution text can be mimicked; capture log evidence is stronger |
| Scenario completion rate | Non-truncated, deliverable-complete outputs / runs attempted | Completeness judged against deliverables, not length |
| Verification quality | Mean VQ dimension score, by condition | Measures stated verification discipline in output, not executed tests |
| Comparability rate | Comparable pairs / attempted pairs | Low rate itself is a finding about execution stability |

No statistical-significance claim is permitted from 24 scenarios (3 per
skill). Report counts, means, ranges, and per-run tables. Averages must
never be published without the per-skill and per-dimension breakdowns.

## 12. Execution protocol (future sprint; not executed in Sprint 1)

1. Freeze scenario versions, prompts, rubric, and skill snapshots;
   hash them into `manifests/`.
2. Declare environment and tool availability; record model/provider IDs.
3. For each scenario, run baseline and treatment under Section 10
   comparability; alternate condition order by scenario index parity.
4. Capture raw output immutably; extract normalized text with a stated rule.
5. Verify invocation (treatment) from raw text and/or capture log.
6. Score blind where practical: evaluator receives outputs without
   condition labels until dimension scores are drafted, then unblinds.
   (If blinding is impractical, record that limitation.)
7. Record critical failures as structured entries before averaging.
8. Write score sheets and run metadata; update manifests; verify hashes.
9. Compute Section 11 metrics within comparable cells only.
10. Publish final report with per-skill, per-dimension, per-run tables.

Retries: infrastructure failures (provider outage, empty response) may be
retried as new run IDs with a log entry; content failures (truncation,
non-invocation, critical failure) are results, not retry triggers.

## 13. Limitations

- Static evaluation: without Studio/runtime, correctness is judged against
  documented APIs and design invariants, not executed behaviour. Runtime
  claims by agents are scored as fabrication risks, not verified wins.
- Single model/provider per cell: results do not generalise across models,
  runtimes, or skill-discovery mechanisms.
- Three scenarios per skill cannot support significance claims or fine
  ranking between skills.
- Evaluator judgment affects TC/VQ/SB; quoted-evidence requirements and
  blind scoring mitigate but do not eliminate subjectivity.
- Skills are documentation guidance; the evaluation measures agent output
  with skills available, not the skills as executable software.
- Historical Phase 1.3 evidence is largely NOT RECOVERED; SF-EVAL-1.4 is a
  fresh evaluation and must not be presented as a continuation or repair
  of Phase 1.3 numbers.

## 14. Acceptance criteria (Sprint 1)

Sprint 1 is complete only when all are verified:

- [ ] All eight skills covered, exactly three scenarios each (24 total).
- [ ] Every scenario has an independent rubric entry in the answer key.
- [ ] Baseline and treatment conditions, invocation rule, and
      non-comparability handling are defined (Sections 4-5, 10).
- [ ] Provider/model comparability rules exist (Section 10).
- [ ] Evidence retention is permanent and reproducible (Section 9).
- [ ] Critical failure rules are explicit and non-averageable (Section 8).
- [ ] Historical Phase 1.3/1.3.1 evidence and reports untouched
      (hash re-verification in the sprint report).
- [ ] No engine, CLI, backend, database, marketplace, installer, harness,
      or skill-package change introduced.
- [ ] No evaluation run claimed as executed.

Verification results and repository findings are recorded in
`docs/phase1.4-sprint1-report.md`.
