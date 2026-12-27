# SF-EVAL-1.4 evidence store

Status: Sprint 1 specification plus Sprint 2 pilot (stopped at the
comparability gate; see `docs/phase1.4-sprint2-report.md`). Two runs were
executed under SF14-SYS-01 (one BASELINE, one TREATMENT); SF14-SYS-02 and
SF14-SYS-03 were NOT EXECUTED. Pilot verdict: INSUFFICIENT EVIDENCE for a
controlled treatment effect.

Pilot evidence (verify independently):
- Raw: `raw/SF14-SYS-01-baseline-20261209-r1.jsonl`,
  `raw/SF14-SYS-01-treatment-20261209-r1.jsonl`
- Normalized: same run IDs under `normalized/` (assistant text parts only)
- Metadata: same run IDs under `metadata/` (JSON); prompts under
  `metadata/prompts/`; capture runner `metadata/run_pilot.py`;
  treatment workdir under `metadata/work/<run_id>/`
- Scores: `scores/<run_id>.score.md`
- Manifest: `manifests/pilot-manifest.tsv` (recompute SHA-256 of each row's
  file and compare; NOT EXECUTED scenarios have no rows)
- Logs: `logs/capture-script-fix-20261209.log`,
  `logs/normalization-correction-20261209.log`,
  `logs/pilot-stop-gate-20261209.log`

Layout:

- `scenarios/` - copies of agent-facing scenario specifications (SF-EVAL-1.4)
- `rubrics/` - evaluator-only rubric and answer key; never sent to agents
- `raw/` - immutable raw model outputs, one file per run and condition
- `normalized/` - extracted/normalized text derived from raw, hash-linked
- `scores/` - per-run score sheets (one per scenario, condition, run)
- `metadata/` - run metadata records (model, provider, skill snapshot, timestamps)
- `manifests/` - append-only SHA-256 manifests for finalized runs
- `logs/` - execution and recovery logs
- `reports/` - final evaluation reports

Rules: see `docs/phase1.4-evaluation-specification.md` Sections 9-12.
Raw artifacts are immutable after finalization. Missing artifacts are
recorded as NOT RECOVERED, never fabricated. Windows Temp must never be
the only storage location for finalized evidence.
