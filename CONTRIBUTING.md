# Contributing

## Scope

Contribute professional reusable Agent Skills. Do not add apps, services, package managers, generated code, or unverified API claims.

## Skill Requirements

1. Directory name equals frontmatter `name`.
2. Use lowercase letters, numbers, single hyphens. Keep name under 64 characters.
3. Add non-empty `description` under 1024 characters. State task and trigger context.
4. Keep `SKILL.md` operational. Put deep checklists and source notes in `references/`.
5. Define scope, workflow, verification, handoffs, mistakes, and official references.
6. Link only repository files or stable public documentation.
7. Do not state unsupported engine behavior as fact.
8. Follow [agent operating standards](docs/agent-operating-standards.md) and use its evidence labels.

## Review Checklist

- Read skill alone. Confirm agent can act without hidden context.
- Check frontmatter and internal links.
- Remove duplicated ownership across skills.
- Prefer Creator Hub and Luau documentation.
- Confirm no tool commands execute user code without explicit request.
- Update `docs/quality-assurance.md` validation record.
