# Quality Assurance

## Phase 1 Validation

Validation performed after file creation:

- Eight required skill directories present.
- Every `SKILL.md` has YAML frontmatter, matching valid name, description, and MIT license.
- Required root docs and empty `examples/` directory present.
- Internal Markdown links checked against local files.
- References checked for official Creator Hub, Luau, Agent Skills, or OpenCode URLs.
- Cross-skill ownership checked against `architecture.md`.
- No executable scripts, destructive commands, or claimed runtime tests included.

## Manual Review Gates

Before release, reviewer must:

1. Recheck official URLs and Roblox API names.
2. Confirm references reflect current Creator Hub behavior.
3. Install one skill in an OpenCode project path and confirm discovery.
4. Test one complete Roblox Studio workflow per affected skill.
5. Review wording for duplicated responsibility and unsupported thresholds.

## Known Gap

Phase 1 validates package structure and links locally. It does not test behavior inside Roblox Studio or every Agent Skills-compatible runtime.
