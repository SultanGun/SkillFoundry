# Sprint 8 Report: Repository Sanitization and Publication Boundary

Verdict: PARTIAL. A clean, minimal publication candidate now exists
outside the source tree and passes all local verification, but the
sprint's dedicated secret scan could not run (no scanner available),
so publication still requires the Sprint 9 scanner gate. No git
command was run; the source tree is untouched.

## Fresh inventory (Phase A, VERIFIED)

- Root `$HOME/SkillFoundry`; not a git repository (`.git` absent).
- 8 skill packages present; docs 22 files.
- Evidence: 11,229 files total in tree; 11,004 under `node_modules`
  (159.7 MB); 225 non-node_modules files (2.07 MB).
- Exactly 1 SQLite DB: `evidence/phase1.4/metadata/isolated-profile/xdg-data/opencode/opencode.db` (249,856 B).
  Its contents and session logs were not inspected (category-based exclusion).
- Runtime dirs present: isolated-profile xdg-data, `.opencode/` probe dirs,
  `__pycache__` (x3). Current `.gitignore` (109 B) covers none of these.
- Machine-path hits (absolute home paths): 31 files outside node_modules
  (5 publishable docs + 26 evidence/log/script files).

## Publication boundary (Phase B)

Categories and verification status are defined in
`docs/publication/publication-manifest.md` and rules in
`docs/publication/exclusion-policy.md`. PUBLIC: 8 skills, root docs,
standards/architecture/QA/compatibility, evaluation specification +
scenario catalog, sanitized historical reports, selected normalized
evidence/scores/manifests. EXCLUDED: answer key, SQLite DBs, runtime
logs (PENDING_REVIEW), node_modules, probe workdirs, bytecode caches,
unreviewed raw event streams, credentials (none present by construction).

## Sanitization (Phase C)

Candidate built at `$HOME/SkillFoundry-publication/` (110 files,
627,739 bytes) by copy-only transforms: skills byte-identical; text
copies replace absolute home paths with `$HOME`. No score,
verdict, hash, or finding was altered; Sprint 5.1/Sprint 6 correction
history and Sprint 7 PARTIAL (3/3 valid baselines 53/72/75, 1/3 valid
treatment 92, 2 invalid treatments) are preserved verbatim.
Originals untouched (spot hashes verified). Files that could not be
sanitized without meaning change (raw streams, probe logs) are
EXCLUDED_PENDING_REVIEW rather than edited.

## Gitignore proposal (Phase D)

Candidate `.gitignore` (proposal only; source `.gitignore` unchanged)
excludes: `**/node_modules/`, `**/xdg-data/`, `**/xdg-cache/`,
`**/xdg-state/`, `*.db`, `*.sqlite`, `*.sqlite3`, `**/__pycache__/`,
`**/.opencode/`, `**/work*/`, `*.log`, `evidence/phase1.4/logs/*.stderr.txt`,
temp/editor files. Approved evidence remains publishable because the
ignore rules target runtime state, not the selected evidence paths.

## Secret and privacy scanning (Phase E)

Dedicated scanners available: none (gitleaks, trufflehog,
detect-secrets all NOT FOUND) -> status NOT RUN. Regex-only checks over
the candidate (machine paths, key shapes, DB/node_modules presence)
found 0 hits, reported as categories only with no values printed.
This is explicitly NOT a successful secret scan.

## Verification (Phase F)

- Skills byte-identical source vs candidate: PASS (0 mismatches / 16 files).
- Originals untouched: PASS (Sprint 7 report, answer key source,
  game-systems SKILL.md, Sprint 7 T3 raw prefixes unchanged).
- Candidate machine-path files: 0. DB files: 0. node_modules: absent.
  Answer key: absent. Raw streams: absent.
- Sprint 7 PARTIAL present in candidate: PASS.
- Git initialized (source or candidate): NO.

## Remaining blockers for Sprint 9

1. Run a real secret scanner (gitleaks/trufflehog) over the candidate;
   remediate any findings before staging.
2. Decide answer-key visibility (private vs public-with-retirement).
3. Decide raw-stream posture (keep excluded, or per-file manual review).
4. Add `.gitattributes` (LF policy for manifests/skills), README
   evaluation-status section, SECURITY.md; normalize the
   `phase-1.4-` filename.
5. Only then: `git init` in the candidate, staged-file audit line by
   line, first commit. Sprint 8 deliberately stops before all of this.
