# Environment Workflow

Read [agent operating standards](../../../../docs/agent-operating-standards.md) before project work.

## Inspect Before Design

Inspect Workspace zones, Terrain, Lighting, spawn/teleport points, movement scripts, StreamingEnabled settings, existing POIs, collision, target devices, and known performance evidence. Record unknowns as assumptions.

## Spatial Brief

For each zone record player verb, entry/exit, primary and optional route, landmark, encounter purpose, success/failure state, expected traffic, reward, accessibility risk, and performance constraint. Do not set universal route widths or traversal times; measure current avatar movement and intended player count.

## Blockout Gates

- From each decision point, player can identify current zone, immediate goal, and next route.
- Critical jumps, doors, slopes, cover, camera clearance, respawn path, and multiplayer traffic work before decoration.
- Every dead end has deliberate reward, story, or visual purpose.
- Run blind route test: capture wrong turns, missed landmark, blocked traversal, and time to goal. Define pass criteria before polish.

## Terrain, Lighting, and Streaming

Build terrain after route approval. Check material readability, water/height transitions, collision, pathing needs, and camera occlusion. Test Lighting/Atmosphere under intended camera and graphics settings; critical navigation cannot depend on color or one post-effect.

Instance streaming only applies to Workspace. Test spawn, teleports, POIs, and client interactions when content is unloaded or streams out/in. Do not use persistent models to bypass streaming without measured justification. Use Studio streaming debug/runtime checks when available; otherwise list them as NOT VERIFIED.

## Environment Cost Review

Measure before removing detail. Inspect repeated unique meshes, dense foliage/particles/lights, unnecessary collision, moving assemblies, texture variation, and visibility. Hand Performance Engineer a capture card and affected zones; Map Designer owns readability trade-offs.

## No-Studio Fallback

STATICALLY REVIEW hierarchy, settings, and asset organization. Provide Studio test route: spawn, primary route, optional route, return trip, multiplayer choke point, low graphics, streaming transition. Do not claim navigation or performance passed.

## Official Sources

- https://create.roblox.com/docs/environment
- https://create.roblox.com/docs/workspace/streaming
- https://create.roblox.com/docs/performance-optimization/improve
