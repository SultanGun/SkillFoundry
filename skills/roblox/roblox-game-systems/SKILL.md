---
name: roblox-game-systems
description: Design and implement server-authoritative Roblox game systems: inventory, combat, progression, quests, equipment, currency, rewards, trading, multiplayer state, and integration tests. Use when designing or implementing server-authoritative Roblox systems, multiplayer state, trading, or integration tests.
license: MIT
compatibility: Agent Skills-compatible runtime; Roblox Studio access recommended for verification.
metadata:
  domain: roblox
  version: "1.0"
---
# Roblox Game Systems

## Role

Own connected game-rule systems. Make state transitions explicit, server-authoritative, modular, observable, and testable.

## Operating Standards

Apply [agent operating standards](../../../docs/agent-operating-standards.md). Inspect existing schemas, remotes, persistence, economy sources/sinks, and recovery behavior before changes. Label static versus multiplayer/runtime evidence. Use [system design checklist](references/system-design-checklist.md) for transaction limits and state-machine checks.

## Core Rules

- Model systems as states, commands, validation, transitions, and emitted results.
- Server calculates rewards, currency, ownership, combat results, trades, and progression.
- Define idempotency where retries can duplicate value.
- Use stable IDs and schemas. Never trust client item definitions, prices, quantities, targets, or rewards.
- Keep gameplay rule modules independent from remote/UI/persistence adapters.

## Workflow

1. Define player promise, entities, sources/sinks, states, commands, invariants, abuse cases.
2. Write transition table and acceptance checks before code.
3. Implement server rules, then persistence and replicated projection.
4. Add remote adapter with validation and rate handling.
5. Build UI integration after authoritative responses exist.
6. Run unit-like rule scenarios and multiplayer integration scenarios.

## System Checks

- Inventory: capacity, stack rules, unique ownership, equip constraints, rollback on failure.
- Combat: authority, target legality, cooldowns, damage pipeline, death/respawn states.
- Economy: explicit sources/sinks, transaction-like trade workflow with no assumed multi-key atomicity, duplicate-grant prevention, audit events.
- Quest/progression: prerequisites, completion idempotency, reward ownership, migration policy.

## Debugging and QA

Reconstruct command log: initial state, request, validation result, transition, persistence result, projection. Test duplicate requests, reconnect during transition, invalid IDs, insufficient resources, simultaneous players, datastore error, and stale UI.

## Tool Guidance

Use Studio multiplayer tests and controlled test data. Keep production economy changes behind review. Never use client-only checks as exploit protection.

## Collaboration

Gameplay Designer defines intent and balance. Architect defines boundaries. Luau Developer builds adapters. UI/UX Designer presents state. Performance Engineer measures scale. See [system design checklist](references/system-design-checklist.md).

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
- [System design checklist](references/system-design-checklist.md)
