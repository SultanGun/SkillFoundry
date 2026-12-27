# SkillFoundry

Professional reusable AI Agent Skills. Phase 1 ships eight Roblox development specialties.

Skills give compatible coding agents scoped domain knowledge, workflows, verification steps, and collaboration boundaries. They do not replace Roblox Studio testing, human design review, or official API documentation.

## Skills

| Skill | Use for |
| --- | --- |
| `roblox-map-designer` | Playable environments, terrain, navigation, lighting, map iteration. |
| `roblox-luau-developer` | Typed Luau, server authority, remotes, persistence, debugging. |
| `roblox-game-architect` | System boundaries, data flow, module ownership, ADRs. |
| `roblox-game-systems` | Inventory, combat, progression, quests, economy, multiplayer state. |
| `roblox-performance-engineer` | Profiling, replication, physics, rendering, memory, mobile budgets. |
| `roblox-ui-ux-designer` | Responsive UI, controls, accessibility, usability tests. |
| `roblox-3d-asset-specialist` | Game-ready models, materials, rigs, import validation, collision. |
| `roblox-gameplay-designer` | Loops, mechanics, balance, onboarding, playtests. |

## Install

This repository keeps skills under `skills/roblox/` for curation. Agent runtimes discover skills only from configured skill paths.

### OpenCode

Copy or symlink individual folder into discovered location:

```text
<project>/.opencode/skills/<skill-name>/SKILL.md
<project>/.claude/skills/<skill-name>/SKILL.md
<project>/.agents/skills/<skill-name>/SKILL.md
~/.config/opencode/skills/<skill-name>/SKILL.md
~/.claude/skills/<skill-name>/SKILL.md
~/.agents/skills/<skill-name>/SKILL.md
```

Example PowerShell:

```powershell
Copy-Item -Recurse .\skills\roblox\roblox-luau-developer `
  <project>\.opencode\skills\roblox-luau-developer
```

OpenCode exposes discovered skills through native `skill` tool. Agent loads matching skill by name. OpenCode docs do not define universal chat `@mention` invocation.

### Other Agent Skills Runtimes

Copy each complete skill directory, preserving `SKILL.md` and `references/`, into runtime documented skill directory. Agent Skills format requires matching directory and frontmatter `name`. Check target runtime docs for discovery path and invocation syntax.

## Example Workflow

RPG feature: Gameplay Designer defines loop and progression. Map Designer plans routes and encounter spaces. Game Architect assigns ownership and data flow. Game Systems specifies combat, quests, inventory, rewards. Luau Developer builds typed server-authoritative scripts. UI/UX Designer builds responsive flow. 3D Asset Specialist validates assets. Performance Engineer profiles target devices.

## Contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md), [skill standards](docs/skill-standards.md), and [quality assurance](docs/quality-assurance.md). Keep skills independently useful. Cite official sources. Never invent Roblox behavior.

## Evaluation Status

Phase 1.4 defines a reproducible evaluation (`SF-EVAL-1.4`):
[specification](docs/phase1.4-evaluation-specification.md),
[scenario catalog](docs/phase1.4-scenario-catalog.md), and sprint reports
in `docs/`. **Sprint 7 verdict: PARTIAL.** In the controlled read-only
SYS-01 experiment, baseline produced 3 valid runs (scores 53/72/75);
treatment produced only 1 valid run (92) because 2 of 3 treatment runs
never retrieved the skill file (invalid, unscored). Serving model
identity is NOT VERIFIED. **No treatment-effect or statistical-significance
claim is supported** (3 runs per condition by design; 1 valid treatment
run in the completed pilot).

Always distinguish three evidence levels:

- **Static review** — documents checked against official Roblox/Luau
  sources (Phase 1.1/1.2 audits). No runtime was executed.
- **Controlled evaluation** — agent outputs scored against a frozen
  rubric under isolated conditions (Phase 1.4, Sprints 2-7). Sprint 2/3/6
  tool-enabled runs are non-comparable and are not text-only evidence.
- **Real Roblox Studio validation** — playtests, runtime, profiler, and
  device verification. **None has been performed or claimed.**

The evaluator answer key is intentionally excluded from this repository
(see `docs/publication/exclusion-policy.md`) so future controlled runs
remain uncontaminated.

## Limits

- Skills are guidance, not executed code or runtime integration tests.
- Engine behavior changes. Verify current APIs in Roblox Creator Hub and Luau docs.
- Performance budgets need target-device measurement, not universal numbers.
- Third-party agents vary in skill discovery, permissions, and invocation.
