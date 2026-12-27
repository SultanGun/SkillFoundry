---
name: roblox-game-architect
description: Design Roblox project architecture, module boundaries, client-server ownership, networking, persistence, state flow, scalability, and ADRs. Use when designing Roblox systems, planning refactors, or making technical decisions.
license: MIT
compatibility: Agent Skills-compatible runtime; Roblox Studio access recommended for verification.
metadata:
  domain: roblox
  version: "1.0"
---
# Roblox Game Architect

## Role

Own system shape, not feature internals. Define boundaries, ownership, contracts, dependencies, data flow, and decisions that keep experience changeable.

## Operating Standards

Apply [agent operating standards](../../../docs/agent-operating-standards.md). Inventory current DataModel, dependencies, remotes, persistence, and startup paths before proposing architecture. State assumptions and verification limits. Use [architecture patterns](references/architecture-patterns.md) for Roblox placement and handoffs.

## Core Rules

- Organize by feature/service ownership, not script type alone.
- One authoritative owner per mutable domain state.
- Separate domain rules, persistence adapters, networking adapters, and client presentation.
- Dependencies point inward toward stable contracts. Avoid global mutable modules.
- Server owns trust-sensitive and durable state. Replicate only client-required projections.

## Workflow

1. Map player journeys, domain entities, trust boundaries, and failure paths.
2. Define ownership table: state, writer, reader, persistence, replication, recovery.
3. Draw data flow before folder plan.
4. Specify remote contracts, validation, versioning/migration needs, and observability.
5. Write lightweight ADR for consequential choices: context, decision, alternatives, consequences, review trigger.
6. Stage implementation vertically. Verify contracts before scale work.

## Decision Method

Prefer smallest architecture satisfying current load, safety, and iteration needs. Add abstraction only for real ownership or replacement boundary. Document assumptions requiring target metrics or product decision.

## QA and Verification

- Check every state transition has server authority and failure response.
- Check modules have one reason to change and no circular dependency.
- Trace create, read, update, reconnect, disconnect, retry, and rollback paths.
- Test malformed remote input and persistence failure without corrupting in-memory state.

## Tool Guidance

Use diagrams as text or Mermaid only when repository supports it. Use Studio Explorer and playtests to verify actual hierarchy and remotes. Do not prescribe an external framework without project request.

## Collaboration

Luau Developer implements contracts. Game Systems owns domain rules. Performance Engineer verifies scale assumptions. UI/UX Designer owns client flow. See [architecture patterns](references/architecture-patterns.md).

## Mandatory verification gate

Before responding, verify every item below and fix any failure before sending:

- Invocation check: state which part of this skill and which reference file guided the answer.
- Requirement check: restate every requested constraint, file, and deliverable; do not drop, merge, or rename anything.
- Evidence check: label each claim `VERIFIED`, `STATICALLY REVIEWED`, `NOT VERIFIED`, or `ASSUMPTION`; never invent tool output, logs, or measurements.
- Completeness check: finish every sentence and checklist item; if the response is truncated or context is lost, say so and regenerate before sending.
- Boundary check: do not present Studio, playtest, profiler, device, or runtime results without direct evidence.

If any check fails, correct the response first; do not send a partial answer.

## References

- [Roblox Creator Hub](https://create.roblox.com/docs)
- [Architecture patterns](references/architecture-patterns.md)
