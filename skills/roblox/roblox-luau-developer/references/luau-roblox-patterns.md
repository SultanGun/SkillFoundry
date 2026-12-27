# Luau and Roblox Patterns

Read [agent operating standards](../../../../docs/agent-operating-standards.md) before project work.

## Inspection and Module Contract

Inspect service locations, require graph, remotes, state owners, existing types, lifecycle cleanup, and tests before adding modules. Each module declares public API, exported types, authority boundary, state owner, errors/results, yielding behavior, and cleanup. Keep `any` at external boundaries; refine to explicit types immediately. Use discriminated result tables for expected outcomes rather than ambiguous booleans.

## Remote Contract and Validation

Define remote name, direction, schema/version, authority, rate policy, result/error codes, and observability fields. RemoteEvents are one-way; RemoteFunctions yield. Avoid `InvokeClient()` for server-critical work: client error/disconnect can error server call and absent result can yield indefinitely. Use RemoteEvent for notifications. Use UnreliableRemoteEvent only when loss/order do not affect game state.

Server validates every request: player state/permission, `typeof`, class and expected Instance ancestry, finite numbers with `math.isfinite`, numeric ranges, string length/UTF-8, table depth/keys, cooldown/rate, ownership, distance, and current server state. Client validation improves UX only. Do not trust client item definitions, currency, targets, rewards, or purchase completion.

## Persistence and Memory Stores

DataStoreService is server-only. Wrap network calls in `pcall`. `SetAsync()` can create inconsistency when servers write same key; use `UpdateAsync()` for concurrency-aware changes to one key. `UpdateAsync()` callback cannot yield. Design schema version, migration, default state, bounded retry/backoff, save failure behavior, and test-data isolation. Do not claim immediate save or multi-key atomicity.

MemoryStoreService holds ephemeral cross-server data. Set expiry, handle throttling/errors, delete processed entries, and shard hot data when measured. Keep durable player truth in DataStoreService.

## Async and Cleanup

List yielding calls in contract. Do not put network/data-store work in render/input paths. Tie delayed callbacks and connections to player, character, GUI, or instance lifetime. Clear tables and disconnect connections on teardown. Use RunService phases only for matching work; profile frame callbacks before optimizing.

## Verification

Static review: trace authority and schemas. Studio test when available: valid request, malformed type, NaN/inf, oversized payload, stale/duplicate request, rate limit, reconnect, datastore failure, concurrent update. Record evidence label and result.

## Official Sources

- https://create.roblox.com/docs/scripting/security/client-server-boundary
- https://create.roblox.com/docs/scripting/events/remote
- https://create.roblox.com/docs/cloud-services/data-stores
- https://create.roblox.com/docs/cloud-services/memory-stores
- https://luau.org/types
