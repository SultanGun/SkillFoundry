# System Design Checklist

Read [agent operating standards](../../../../docs/agent-operating-standards.md) before project work.

## Inspect and Specify

Inspect current player schema, item definitions, remotes, datastore adapters, reward sources, Marketplace callbacks, UI projections, and existing migration/recovery logic. For each command document actor, transaction/grant ID, input schema, preconditions, server state read, transition, result/error code, persistence steps, projection, audit fields, timeout, and recovery owner.

## State-Machine Checks

Inventory: define item identity, stack/split/merge rule, capacity, unique ownership, equip constraints, transfer rule, and schema migration. Combat: define authoritative target/hit validation, cooldown, resource cost, damage order, death/respawn, and latency tolerance. Quest: validate prerequisite graph, reject cycles, define reset/time source, completion ID, content version, and reward rule. Economy: list every source/sink, issuance authority, price authority, audit record, and duplicate-grant defense.

## Trading Is Transaction-Like, Not Native Multi-Key Atomicity

`UpdateAsync()` provides concurrency-aware update behavior for one key. This is not a multi-key transaction. Roblox does not document native atomic transactions across multiple DataStore keys. Separate writes can partially succeed; success from one write proves nothing about later writes.

Use a server-authoritative workflow:

1. Create unique transaction ID and immutable offer version.
2. Validate both participants, assets, quantities, ownership, capacity, eligibility, distance/state, and latest offer revision on server.
3. Reserve affected items/currency in server state; block conflicting commands.
4. Create durable journal record when cross-session recovery matters. Journal states can include `prepared`, `committing`, `committed`, `compensating`, `cancelled`, and `reconciliation-required`.
5. Apply ordered per-key persistence updates with `pcall` and idempotent transaction ID checks in each player record.
6. Mark committed only after every required record confirms same transaction ID/version.
7. On timeout, duplicate request, disconnect, or partial failure, retry only safe idempotent step. Reconcile journal against both records. Compensate or hold items when state cannot be proven safe; never silently grant duplicates.
8. Clear reservations only after terminal state and verify inventory/currency invariants.

This is a project pattern, not an engine-provided transaction guarantee. Cross-server trade may need an ephemeral coordinator, but MemoryStoreService is not durable truth; journal and reconciliation still need durable design.

## Rewards and Purchases

Generate reward context and grant IDs on server. Repeated delivery must resolve to same grant result. Store enough audit data to diagnose without exposing private player data. For Marketplace purchases, use documented server receipt processing; do not treat client UI completion as proof of entitlement.

## Test Matrix

STATICALLY REVIEW state graph and invariants. With Studio/runtime, test valid transition, invalid ID, NaN/inf, duplicate command, simultaneous offers, participant disconnect, capacity failure, persistence error after first write, retry, timeout, and reconciliation. Verify no inventory duplication, currency imbalance, or orphan reservation.

## Official Sources

- https://create.roblox.com/docs/cloud-services/data-stores
- https://create.roblox.com/docs/cloud-services/memory-stores
- https://create.roblox.com/docs/scripting/security/client-server-boundary
- https://create.roblox.com/docs/production/monetization
