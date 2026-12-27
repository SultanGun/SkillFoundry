# Compatibility

## Format

All packages follow Agent Skills specification: `SKILL.md`, YAML frontmatter, matching folder and `name`, optional `references/`.

## OpenCode

Verified docs paths:

- Project: `.opencode/skills/<name>/`, `.claude/skills/<name>/`, `.agents/skills/<name>/`
- Global: `~/.config/opencode/skills/<name>/`, `~/.claude/skills/<name>/`, `~/.agents/skills/<name>/`

OpenCode discovers skills and loads full instructions through native `skill` tool. Permission policy can allow, deny, or ask per skill pattern. This collection does not provide `opencode.json`; projects control their policy.

## Other Runtimes

Agent Skills spec standardizes package format, not discovery folder, automatic selection, tool permissions, or chat invocation. Copy skill folder into target documented path. Preserve reference files. Do not assume slash commands or `@mention` syntax.

## Verification Status

Format reviewed against Agent Skills and OpenCode documentation. Phase 1
included no live agent integration test shipped as a compatibility test.

Phase 1.4 (Sprints 2-7, see `phase1.4-sprint*-report.md`) later ran
ad-hoc, isolated-profile agent experiments (OpenCode 1.19.6, one recorded
model argument) to test evaluation methodology. Those experiments are
research evidence about evaluation control, not a shipped compatibility
guarantee: tool restrictions that appear in configuration were shown to
be unreliable in this build (Sprint 6-7 reports), serving model identity
remains NOT VERIFIED, and no universal compatibility across agent
runtimes, versions, or providers is claimed. Test in your own runtime
before relying on discovery or invocation behaviour.
