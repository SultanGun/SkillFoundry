# Sprint 8 Publication Manifest

Candidate root: `$HOME/SkillFoundry-publication/` (outside source tree)
Files: 110. Size: 627,739 bytes. Git initialized: NO (source or candidate).

## Included categories

| Category | Count basis | Verification |
| --- | --- | --- |
| PUBLIC_ROOT (README, LICENSE, CONTRIBUTING) | 3 files | Present |
| PUBLIC_SKILL (8 packages, SKILL.md + references) | 16 files | Byte-identical to source (0 mismatches) |
| PUBLIC_DOC_SANITIZED (docs/*.md minus answer key) | 21 files | Machine paths replaced with $HOME; verdicts/scores unchanged |
| PUBLIC_EVIDENCE (phase1.3 normalized; phase1.4 normalized/scores/manifests/scenarios) | balance of 110 | Sanitized text copies |
| PUBLIC_METADATA (sys-01 + sys-01-sprint7 metadata JSON, runner scripts, isolated config) | included | Sanitized; workdirs/pycache excluded |
| PUBLIC_LOG_SANITIZED (Sprint 6 falsification + Sprint 7 runtime logs) | 3 files | Sanitized |
| PROPOSED_GITIGNORE | 1 file | Candidate-only proposal (see exclusion policy) |

## Excluded categories

See `exclusion-policy.md`. Headline exclusions: evaluation answer key,
all SQLite DBs (`*.db` count in candidate: 0), all `node_modules`
(present: false), all raw event streams (`raw/` present: false),
probe workdirs, runtime logs pending review.

## Verification results (Sprint 8)

- Skill packages byte-identical to source: PASS (0 mismatches, 16 files).
- Originals untouched (spot hashes): Sprint 7 report, answer key source,
  game-systems SKILL.md, Sprint 7 T3 raw - all match pre-sprint prefixes.
- Candidate machine-path files remaining: 0. Key-shaped files: 0.
- Sprint 7 verdict PARTIAL present in candidate copy: YES.
- Answer key in candidate: NO. Git initialized (source or candidate): NO.

## Scanner status

Dedicated secret scanner: NOT RUN (gitleaks/trufflehog/detect-secrets
unavailable in environment). Regex-only checks performed (machine paths,
key shapes, DB/node_modules presence). Sprint 9 must run a real scanner
over the candidate before any staging.

## Sprint 7 status (unchanged)

PARTIAL: 3 valid baselines (53/72/75), 1 valid treatment (92), 2 invalid
treatments (no retrieval). No significance or effectiveness claim.
