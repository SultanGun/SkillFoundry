# GitHub Publication Metadata (proposal - nothing executed)

Prepared in Sprint 9. No repository, remote, release, or tag exists yet.

## Recommended repository description

Reusable, portable AI Agent Skills for Roblox development (8 specialties).
Documentation-only collection; not a platform, runtime, or installer.

## Recommended topics

`agent-skills`, `ai-agents`, `roblox`, `roblox-development`, `luau`,
`game-development`, `developer-tools`, `documentation`, `evaluation`

## Suggested initial release naming

- First public snapshot: `v0.1.0` (skills collection + evaluation spec),
  explicitly labelled documentation-only; evaluation verdicts are not
  release claims. Use tags only after the Sprint 9 scanner gate is
  re-confirmed on the exact commit being tagged.

## Suggested CHANGELOG structure

```markdown
# Changelog

## [Unreleased]
### Added
- ...
### Changed
- ...
### Fixed
- ...
### Security
- ...

## [0.1.0] - YYYY-MM-DD
### Added
- Eight Roblox Agent Skills packages ...
- Phase 1.4 evaluation specification (SF-EVAL-1.4) ...
### Notes
- No runtime/Studio validation is claimed. See README Evaluation Status.
```

Rules: never rewrite a tagged entry; evaluation-status changes require a
new dated entry citing the sprint report, not an edit to history.

## Minimal CI design proposal (not added in Sprint 9)

Documentation/structure checks only; no runtime or Studio implication:

1. Frontmatter validation: every `skills/roblox/*/SKILL.md` has matching
   directory `name`, non-empty `description`, `license: MIT`.
2. Reference-file presence: every skill links an existing reference file.
3. Internal relative Markdown links resolve.
4. ASCII check on `SKILL.md` files.
5. Secret scan (gitleaks) on the candidate tree.
6. Explicitly NOT included: Roblox Studio execution, playtests, profiler
   or device claims, model-quality benchmarks, status badges implying
   runtime correctness.

No badges are proposed at this time.
