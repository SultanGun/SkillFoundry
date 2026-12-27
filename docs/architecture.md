# Collection Architecture

## Layout

`skills/roblox/` holds portable Agent Skills packages. Each package owns one professional discipline. `SKILL.md` holds decision rules and workflow. `references/` holds detail agents open when task needs it.

## Responsibility Matrix

| Need | Primary skill | Consult |
| --- | --- | --- |
| World layout, terrain, wayfinding | Map Designer | Gameplay Designer, Performance Engineer, 3D Asset Specialist |
| Script behavior, services, remotes | Luau Developer | Game Architect, Game Systems, Performance Engineer |
| Boundaries, dependencies, persistence topology | Game Architect | Luau Developer, Game Systems |
| Progression, inventory, combat, quests | Game Systems | Gameplay Designer, Luau Developer, UI/UX Designer |
| Frame, memory, network, physics bottlenecks | Performance Engineer | All implementation skills |
| Interface flow and responsive presentation | UI/UX Designer | Gameplay Designer, Luau Developer |
| Mesh, rig, texture, collision import | 3D Asset Specialist | Map Designer, Performance Engineer |
| Rules, loops, balance, onboarding | Gameplay Designer | Game Systems, UI/UX Designer, Map Designer |

## Shared Invariants

- Server decides durable player data, currency, damage, inventory ownership, and reward grants.
- Clients request intent and render local presentation. Validate remote input on server.
- Profile before performance changes. Measure target experience, device class, and scenario.
- Source of truth has one clear owner. Document replicated projections and cache invalidation.
- Skills advise independently when partners unavailable. They name handoffs, never require them.
- Gameplay Designer owns player intent; Map Designer owns spatial realization; Game Systems owns domain state machines; Game Architect owns cross-system contracts; Luau Developer owns implementation adapters; UI/UX owns presentation; 3D Asset Specialist owns asset readiness; Performance Engineer owns measurement interpretation and regression evidence.
- Use concrete shared artifacts from [agent operating standards](agent-operating-standards.md) when work crosses skill boundaries.
