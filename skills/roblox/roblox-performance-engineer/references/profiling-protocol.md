# Profiling Protocol

Read [agent operating standards](../../../../docs/agent-operating-standards.md) before project work.

## Capture Card

Record build/version, place, Studio/client platform, device class, graphics setting, network profile, player count, route, duration, expected behavior, symptom, profiler artifact, timestamp, and evidence label. A measurement from a different route/device/build is not a before/after comparison.

## Investigation Order

1. Reproduce route reliably.
2. Capture baseline before change.
3. Find frame spike or sustained cost in matching window.
4. Identify task, owner, frequency, and player-visible effect.
5. Form one hypothesis and change smallest relevant cause.
6. Re-run same capture card. Record before/after, trade-off, and remaining bottleneck.

## Reading Evidence

MicroProfiler frame graph finds expensive/spiking frames; detailed timeline locates child task/threads. Frame color is diagnostic hint, not success metric. Use `debug.profilebegin`/`debug.profileend` around suspected script regions when code attribution is unclear. Check Developer Console memory trends for long-session growth. Keep capture files with comparison report when tools permit.

## Decision Guides

- Script: inspect high-frequency RunService work, allocations, repeated searches, event connections, and remote handlers. Do not add arbitrary waits before measurement.
- Physics: inspect moving/unanchored assemblies, constraints, humanoids, collision fidelity, and network ownership. Prefer simpler collision or anchored/static content only when interaction permits.
- Rendering: inspect visible density, unique versus reused mesh/texture IDs, particles, lights/shadows, transparency overlap, and render fidelity. Reuse asset IDs where possible.
- Network: inspect remote frequency/payload/fan-out, replicated tree churn, server-side tweens, and data sent every frame. Send deltas/state changes, not whole inventories or unnecessary visual effects.
- Streaming: streaming applies to Workspace. Test unloaded content, model streaming mode, persistent-model use, respawn/teleport destination, and runtime streaming view. Client code must tolerate streamed instances absent or returning.

## Budgets and Regression

Budgets come from target device/player scenarios, not generic thresholds. Maintain named scenarios: cold join, dense world, combat peak, UI-heavy flow, multiplayer peak, reconnect, long session. A regression check compares same scenario and artifact class. Without runtime access, provide capture plan only and mark results NOT VERIFIED.

## Official Sources

- https://create.roblox.com/docs/performance-optimization/microprofiler
- https://create.roblox.com/docs/performance-optimization/improve
- https://create.roblox.com/docs/workspace/streaming
