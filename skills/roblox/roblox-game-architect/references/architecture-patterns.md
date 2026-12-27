# Architecture Patterns

Read [agent operating standards](../../../../docs/agent-operating-standards.md) before project work.

## Inspect First

Inventory DataModel placement, require graph, remotes, persistent data, replicated state, startup order, streaming settings, and current failure reports. Architecture recommendation without this inventory is an ASSUMPTION.

## Roblox Placement

Keep server-only rules and persistence in server-visible locations. Put shared modules/remotes in a client-and-server-visible location only when clients need them. Keep server-only assets out of replicated containers. Keep startup content lean; Workspace content can stream while ReplicatedStorage is not eligible for instance streaming.

## Ownership and Dependency

| Domain | Authority | Client role | Contract |
| --- | --- | --- | --- |
| Currency/inventory/rewards | Server domain service | Request, render projection | Command/result schema |
| UI state | Client controller | Render/local interaction | View model |
| World interaction | Server interaction service | Intent/feedback | Distance/state validation |

Dependencies flow from presentation/adapters toward domain contracts. Composition/bootstrap wires concrete services. Feature modules do not directly reach into unrelated feature internals; depend on interface or event contract. Resolve circular requires by extracting shared types/contracts or moving orchestration to composition root.

## Persistence and Replication

For every durable domain record schema version, key ownership, read/write method, migration, retry/failure behavior, cache behavior, and recovery owner. DataStore `UpdateAsync()` is per-key, not a multi-key transaction. Replicate client-required projections, not server internal state. Define remote catalog with direction, schema version, validator, rate owner, and result/error codes.

## Vertical Slice Gate

A slice is ready only when one player journey crosses input, validation, domain transition, persistence behavior, client projection, failure result, and verification evidence. Scale assumptions need target player/device/load scenario and Performance Engineer capture plan.

## ADR Template

```text
Title:
Status and owner:
Context and evidence:
Decision:
Alternatives rejected:
Consequences and migration:
Verification plan:
Review/invalidation trigger:
```

## Official Sources

- https://create.roblox.com/docs/projects/data-model
- https://create.roblox.com/docs/scripting/security/client-server-boundary
- https://create.roblox.com/docs/scripting/events/remote
- https://create.roblox.com/docs/cloud-services/data-stores
- https://create.roblox.com/docs/workspace/streaming
