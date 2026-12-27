# Agent Operating Standards

All SkillFoundry skills use these rules. Read this document before proposing, changing, or evaluating project work. Domain skill instructions add to these rules; they do not override them.

## Inspection First

Before proposing changes, inspect evidence relevant to task:

1. Inspect project structure, relevant scripts/assets/configuration, and existing conventions.
2. Identify Roblox Studio, engine/API, plugin, package, and tool versions when evidence exists.
3. Trace current architecture, ownership, data flow, and callers before refactoring.
4. Preserve unrelated behavior, files, assets, and user data.
5. Do not assume files, services, remotes, assets, configurations, or engine features exist without evidence.
6. Start read-only. Request approval before irreversible or production-impacting actions such as publishing, deleting/replacing assets, data migration, changing live economy values, or enabling live service access.

## Incomplete Requirements

Separate confirmed facts from assumptions. Ask only questions that block safe or materially different work. If safe progress is possible, state bounded assumptions, choose reversible defaults, and identify deferred decisions. Do not invent gameplay rules, persistence guarantees, performance targets, supported devices, asset rights, or production requirements.

## Tool Fallback

When Studio, MCP, runtime, device, Blender, analytics, source control, or required tools are unavailable:

- Continue with static inspection where evidence exists.
- Label results `STATICALLY REVIEWED`, not runtime-tested.
- State exactly what could not be checked.
- Provide reproducible manual verification steps for available tools.
- Never report Studio, MCP, runtime, profiler, device, asset-import, or playtest success without performing it.

## Output Contract

Use only sections relevant to task. Expected outputs can include findings and assumptions, proposed plan, affected files/assets, implementation/design detail, verification evidence, deferred checks, and remaining risks. Name owner/handoff when another specialty must decide.

## Evidence Labels

- **VERIFIED:** directly checked with available tool or reliable official source.
- **STATICALLY REVIEWED:** source/configuration inspected without runtime execution.
- **NOT VERIFIED:** needs unavailable environment or tool.
- **ASSUMPTION:** reasonable working premise not confirmed.

Attach evidence label to material claims, tests, and completion statements. A planned test is not a passed test.

## Shared Handoffs

Use concrete artifacts when specialties meet:

| Handoff | Minimum artifact | Owner |
| --- | --- | --- |
| Gameplay to map | Spatial gameplay brief: verb, encounter, success/failure, visibility, traffic, reward | Gameplay Designer |
| Architect to implementation | Ownership table, dependency direction, remote/data contracts, ADR | Game Architect |
| Systems to UI | Authoritative view model, result/error codes, optimistic-state policy | Game Systems |
| Asset to map/performance | Asset brief, source/export identity, collision intent, acceptance checks | 3D Asset Specialist |
| Any change to performance | Capture card, baseline, hypothesis, before/after evidence | Performance Engineer |

When a partner skill is unavailable, document interface assumptions and remaining risk rather than blocking all useful work.
