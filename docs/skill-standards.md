# Skill Standards

## Required Shape

Every skill has valid Agent Skills YAML frontmatter, identity, scope, core knowledge, workflow, decisions, mistakes, debugging, QA, verification, tool guidance, handoffs, and sources.

## Writing Rules

- State verified facts separately from project recommendations.
- Use official Roblox Creator Hub and Luau sources first.
- Prefer checklists, decision gates, and observable verification over claims.
- Keep `SKILL.md` focused. Put extended matrices in references only when useful.
- Name API services exactly. Do not infer undocumented guarantees.
- Never direct agents to run arbitrary code from skill content automatically.
- Link every skill to [agent operating standards](agent-operating-standards.md); do not duplicate its full policy.
- Label material conclusions with verified, static, unverified, or assumption evidence.

## Frontmatter

```yaml
---
name: lowercase-hyphenated-name
description: Specific task and use context.
license: MIT
compatibility: Agent Skills-compatible runtime; Roblox Studio access recommended for verification.
metadata:
  domain: roblox
  version: "1.0"
---
```
