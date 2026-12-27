# SkillFoundry Phase 1.1 Deep Audit

**Audit date:** 2026-10-31  
**Scope:** Eight `SKILL.md` files and eight associated `references/` files under `skills/roblox/`.  
**Method:** Static document audit; official-source checks against Roblox Creator Hub and Luau documentation. No Roblox Studio, MCP, agent-runtime, game, performance, or live integration testing was performed.

## 1. Executive Summary

Phase 1 establishes a coherent, safe documentation skeleton. Every skill has valid intent, an operational sequence, a QA section, collaboration guidance, and an internal reference. Server authority, remote validation, profiling-before-optimization, and project-specific performance budgets are consistent collection-wide.

Collection is not yet a professional deep skill collection. Most skills are 51–60 lines and references are 19–34 lines. They state correct principles but rarely provide decision tables, Roblox-specific failure modes, implementation patterns, inspection procedure, acceptance criteria, or enough technical detail for an agent to execute complex work independently. They function as concise checklists, not deep specialist playbooks.

One material technical correction is required before calling Game Systems production-ready: “atomic trade exchange” suggests an all-or-nothing transaction across mutable player state and potentially multiple data-store keys. Roblox DataStoreService documents `UpdateAsync()` for one key; no cited documentation establishes a multi-key transaction. Replace this with an explicit server-side transaction-like workflow, idempotency keys, durable journal/compensation strategy, and defined recovery behavior.

Reference maintenance is weak. Three official URL citations returned 404 during audit. Existing technical content behind those sources is partly supported by current replacements, but broken URLs reduce agent usefulness and violate reference-quality goals.

## 2. Evidence Categories

### Verified Facts

- RemoteEvents are asynchronous and one-way; RemoteFunctions are synchronous and yield for responses. Roblox documents risks of `InvokeClient()` and recommends RemoteEvents for one-way server-to-client work.
- Roblox requires server validation for client-sent data, including permission/context, type/structure, values, rate, and abuse-sensitive state.
- DataStoreService persists data between sessions, server-side Scripts access it, and data-store network calls should use `pcall`.
- MemoryStoreService is for high-throughput, low-latency, ephemeral cross-server data; data stores hold durable data.
- MicroProfiler measures frame timing and engine task cost in Studio and client.
- Instance streaming dynamically loads/unloads Workspace content and needs streaming-aware content and code design.
- `UIListLayout`, `UIGridLayout`, `UIAspectRatioConstraint`, and `UISizeConstraint` are valid Roblox UI objects.

### Technical Recommendations

Recommendations below are audit conclusions. They are not claims that current collection implements them.

### Unverified Assumptions

- No skill was installed into an OpenCode discovery folder during this audit.
- No Studio workflow, profiler capture, remote abuse test, device layout test, asset import, or playtest was run.
- No real project was used to verify whether these documents guide an agent to good outcomes.

## 3. Individual Skill Assessments

### 3.1 `roblox-map-designer`

**Files examined:**
- `skills/roblox/roblox-map-designer/SKILL.md`
- `skills/roblox/roblox-map-designer/references/environment-workflow.md`

**Strengths**

- Clear lifecycle: concept through verification.
- Correct focus on greyboxing before decoration, route readability, landmarks, collision, streaming, and blind navigation tests.
- Good boundary calls to Gameplay, 3D Asset, UI/UX, and Performance skills.
- Reference correctly treats StreamingEnabled as an integration concern, not a visual-only setting.

**Depth and operational gaps**

- No spatial metrics or decision rubric for route width, sightline purpose, traversal timing, spawn safety, encounter capacity, or verticality. Fixed universal values are not required, but an agent needs project-derived measurement method.
- Terrain workflow lacks material selection, terrain water, terrain collision/pathfinding checks, erosion/readability tradeoffs, and rollback/version strategy.
- Lighting guidance lacks Studio-specific verification: Lighting technology choice, exposure/ambient interaction, atmosphere/fog readability, time-of-day policy, or graphics-quality fallback.
- No streaming-safe world-design guidance beyond “inspect transition.” Missing behavior when POIs, interactions, or scripts are not streamed; model streaming modes; streaming integrity; replication focus; runtime streaming debug view.
- No map optimization workflow for terrain, foliage, collision groups, model reuse, particles, lights, texture variety, or asset visibility.
- No existing-project inspection sequence. Agent is not told to inspect Workspace hierarchy, Lighting, Terrain, StreamingEnabled, spawn points, teleports, navigation scripts, or current metrics before proposing changes.

**Generic/non-actionable statements**

- “Preserve readable silhouette hierarchy.” Useful design goal; lacks observation method or acceptance gate.
- “Reduce repeated unique detail, costly visibility, unnecessary collision, or active parts.” Too broad to choose a safe fix without scene/profiler method.

**Scenario results**

| Scenario | Sufficiency | Evidence |
| --- | --- | --- |
| Design fantasy RPG environment | Partial | Supports zone/route/POI/blockout planning. Missing encounter-space templates, elevation/biome decisions, world scale, and asset-kit specification. |
| Improve navigation and POIs | Partial | Blind playtest and landmarks help. Missing diagnostic path: player trace, decision-point inventory, signage/contrast tests, and before/after success criteria. |
| Optimize large existing map | Insufficient | Says profile first and consult Performance Engineer. Does not provide a map-specific inspection and remediation protocol. |

**Score: 70/100 — Needs improvement**

| Criterion | Score | Evidence |
| --- | ---: | --- |
| Technical depth | 12/20 | Good sequence; shallow Studio/streaming/terrain detail. |
| Technical accuracy | 17/20 | No false engine claim found; streaming guidance is incomplete. |
| Workflow quality | 12/15 | Strong order, weak measurable gates. |
| AI agent usability | 10/15 | Actionable for greenfield blockout; lacks existing-project discovery. |
| Quality assurance | 7/10 | Useful traversal checks; no acceptance matrix. |
| Reference quality | 5/10 | One short useful reference; broad source URLs only. |
| Scope clarity | 7/10 | Clear primary scope; environment-performance boundary remains soft. |

### 3.2 `roblox-luau-developer`

**Files examined:**
- `skills/roblox/roblox-luau-developer/SKILL.md`
- `skills/roblox/roblox-luau-developer/references/luau-roblox-patterns.md`

**Strengths**

- Strongest technical foundation in collection.
- Correctly directs strict typing, module contracts, server authority, remote validation, DataStoreService error handling, MemoryStoreService durability distinction, CollectionService cleanup, and RunService lifecycle discipline.
- Correctly distinguishes RemoteEvent one-way behavior from RemoteFunction request/response behavior.
- Explicitly rejects client authority for currency, inventory, damage, teleport eligibility, and durable data.

**Depth and operational gaps**

- Strict typing guidance lacks exported type pattern, nominal/structural type caveats, optional values, discriminated unions, generics, type refinements, `any` containment, and type-checking migration strategy.
- Remote section omits `UnreliableRemoteEvent`, ordering/reliability guarantees, payload schema/versioning, server-to-client event trust boundary, and `InvokeClient()` risks.
- Input validation says validate `typeof` and structure but omits finite-number checks (`math.isfinite`), string/table size limits, UTF-8/DataStore serialization limits, and non-replicated Instance behavior. Official security docs specifically flag NaN/inf, oversized/malformed data, and instance spoofing.
- Persistence section omits `UpdateAsync()` versus `SetAsync()` concurrency behavior, cache staleness, data versioning/migration, shutdown saving limits, retry/backoff policy detail, and Studio test-data safety.
- MemoryStoreService appears only as a one-line classification. Missing TTL, quotas/throttling, errors, cleanup, sharding, and when not to use it.
- Async section has no `task.spawn`, `task.defer`, Promise policy, cancellation token pattern, event connection cleanup mechanism, or yield inventory.
- Missing test strategy: unit tests for pure modules, TestService/testing tools where applicable, test doubles for services, multiplayer test matrix.
- No actual code pattern. For implementation specialist, absence of one secure remote handler, typed module contract, and DataStore wrapper makes guidance less usable.

**Questionable/incomplete claim**

| File and section | Claim | Finding | Official support | Recommended correction |
| --- | --- | --- | --- | --- |
| `SKILL.md`, Core Rules | “RemoteFunction is request-response, not long-running work.” | Verified principle, but incomplete. RemoteFunctions yield; server-to-client `InvokeClient()` can error if client errors/disconnects or yield forever if no result. | [Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote#server-client-server) | Add explicit “avoid `InvokeClient()` except narrowly justified cases; never hold server-critical work on client response; use RemoteEvent for notifications.” |
| `references/luau-roblox-patterns.md`, Remote Validation | “Validate `typeof` and structure…” | Incomplete for numeric and payload attacks. | [Client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary#value-validation) | Require `math.isfinite` for client numbers, bounds/length/depth caps, expected Instance ancestry/class, and per-action server rate limits. |

**Scenario results**

| Scenario | Sufficiency | Evidence |
| --- | --- | --- |
| Implement secure inventory | Partial | Authority and validation principles strong. Missing DataStore schema/versioning, atomicity limits, remote schemas, grant idempotency implementation, and tests. |
| Debug client-server communication | Partial | Directs Output/debugger and boundary checks. Missing remote delivery/ordering details, handler lifecycle, payload inspection, and trace correlation. |
| Design reusable typed modules | Partial | Module contract exists. Missing concrete strict type conventions and dependency/test patterns. |

**Score: 77/100 — Needs improvement**

| Criterion | Score | Evidence |
| --- | ---: | --- |
| Technical depth | 15/20 | Broad relevant topics; shallow hard parts. |
| Technical accuracy | 18/20 | Core claims verified; missing material caveats. |
| Workflow quality | 12/15 | Good contract-first flow. |
| AI agent usability | 12/15 | Strong guardrails; lacks project inspection and code templates. |
| Quality assurance | 8/10 | Security and failure cases named. |
| Reference quality | 5/10 | One concise reference; current URLs mostly valid but shallow. |
| Scope clarity | 7/10 | Good implementation boundary; overlaps systems/architecture. |

### 3.3 `roblox-game-architect`

**Files examined:**
- `skills/roblox/roblox-game-architect/SKILL.md`
- `skills/roblox/roblox-game-architect/references/architecture-patterns.md`

**Strengths**

- Clear responsibility boundary: system shape rather than feature internals.
- Ownership table and ADR template are useful compact tools.
- Correct authority and dependency-direction principles.
- Good lifecycle coverage for trust boundaries, failure paths, remote contracts, migration, observability, and vertical slices.

**Depth and operational gaps**

- Architecture guidance is framework-neutral to point of vagueness. No Roblox DataModel placement guidance: ServerScriptService, ServerStorage, ReplicatedStorage, StarterPlayer, StarterGui, Workspace, and why visibility matters.
- No package/module dependency topology, composition root/bootstrap, service registration policy, lifecycle ownership, or circular dependency resolution beyond “avoid.”
- Networking architecture lacks contract versioning, event catalog, rate-limiting ownership, state synchronization strategies, replication boundaries, and streaming-aware design.
- Persistence architecture lacks schema versions, key design, migration, session locking/ownership, conflict handling, recovery, backup/audit decision, and cross-place/universe concerns.
- Scalability is asserted but not evaluated: no capacity assumptions, load scenarios, bottleneck ownership, or architecture review checklist.
- ADR template lacks status values, decision owner, evidence links, and invalidation conditions beyond a review trigger.
- No instructions to inspect existing DataModel, require graph, remotes, service calls, data stores, or deployment topology before suggesting refactor.

**Generic/non-actionable statements**

- “Dependencies point inward toward stable contracts.” Sound principle; no concrete allowed dependency graph or example module structure.
- “Stage implementation vertically.” No definition of vertical slice acceptance or rollout mechanism.

**Scenario results**

| Scenario | Sufficiency | Evidence |
| --- | --- | --- |
| Design scalable multiplayer RPG architecture | Partial | Ownership table and flow help. Missing subsystem topology, data migration, cross-server design, failure budgets, and capacity method. |
| Review module boundaries | Partial | Useful principles, no inventory procedure or decision rubric. |
| Evaluate persistence architecture | Insufficient | Mentions migration/persistence; lacks DataStore concurrency, caching, shutdown, and recovery practices. |

**Score: 72/100 — Needs improvement**

| Criterion | Score | Evidence |
| --- | ---: | --- |
| Technical depth | 12/20 | Strong principles, sparse Roblox architecture detail. |
| Technical accuracy | 17/20 | No false claims found. |
| Workflow quality | 12/15 | Ownership-first sequence useful. |
| AI agent usability | 10/15 | No discovery or architecture artifact templates beyond ADR. |
| Quality assurance | 7/10 | State/failure tracing useful. |
| Reference quality | 5/10 | 34-line reference is too thin for claimed scope. |
| Scope clarity | 9/10 | Best boundary definition in collection. |

### 3.4 `roblox-game-systems`

**Files examined:**
- `skills/roblox/roblox-game-systems/SKILL.md`
- `skills/roblox/roblox-game-systems/references/system-design-checklist.md`

**Strengths**

- Correctly frames systems as commands, validation, state transitions, and emitted results.
- Good invariant focus: authority, stable IDs, schema, idempotency, source/sink modeling, and adapter separation.
- Includes useful domain check list for inventory, combat, economy, quests, and progression.
- Debugging through command reconstruction is practical.

**Depth and operational gaps**

- Each promised system needs its own specification. Inventory lacks serialization, stack merge/split operations, slot/loadout model, item definition source, transfer rules, and migration. Combat lacks hit validation model, authoritative state, physics/network ownership interaction, lag tolerance, damage ordering, and respawn recovery. Quest lacks graph/cycle checks, daily reset/time-source strategy, and content version migration.
- Economy section lacks issuance policy, anti-inflation model, price authority, ledger/audit schema, sinks, marketplace/receipt integration, and live balancing guardrails.
- Trading section lacks locking/reservation, timeout state machine, idempotency token, disconnect/rejoin recovery, data-store write ordering, and compensation plan.
- No testable state-machine/table template beyond one sentence.
- No formal error/result taxonomy for UI and telemetry.
- No project inspection workflow for existing data schema, RemoteEvents, player data, rewards, MarketplaceService, or persistence adapters.

**Material technical accuracy finding**

| File and section | Original claim | Why incorrect or incomplete | Official support | Recommended correction |
| --- | --- | --- | --- | --- |
| `SKILL.md`, System Checks | “Economy: … atomic trade exchange …” | Roblox docs describe `UpdateAsync()` concurrency on a single key and warn about data-store manipulation/race conditions. No cited source establishes an atomic multi-player, multi-key transaction. Agents may falsely assume rollback is platform-provided. | [Data stores: Set vs update](https://create.roblox.com/docs/cloud-services/data-stores#set-vs-update); [Client-server boundary: data store manipulation](https://create.roblox.com/docs/scripting/security/client-server-boundary#data-store-manipulation) | Say “server-controlled transaction-like exchange.” Require reservation/lock state, immutable offer version, idempotency/grant IDs, durable transition journal or compensation procedure, ordered commits, retry/recovery, and disconnect handling. State no native multi-key datastore transaction assumption. |
| `references/system-design-checklist.md`, Trading | “Commit exchange as one controlled server transition.” | Correct as in-memory domain rule, incomplete if durable saves span player keys or servers. | Same sources above | Define scope: one in-memory server transition only. Add persistent commit/recovery pattern for cross-session value. |

**Scenario results**

| Scenario | Sufficiency | Evidence |
| --- | --- | --- |
| Design combat and progression | Partial | Good state-oriented starting point. Missing combat authority/lag/hit model and progression content/version model. |
| Implement quest dependencies | Partial | States prerequisites; lacks graph validation, reset, migration, and content authoring rules. |
| Review inventory/economy integration | Partial | Strong invariants. Missing ledger, transactions, persistent recovery, and monetization boundaries. |

**Score: 74/100 — Needs improvement**

| Criterion | Score | Evidence |
| --- | ---: | --- |
| Technical depth | 14/20 | Strong abstraction; insufficient per-system mechanics. |
| Technical accuracy | 15/20 | Core authority guidance correct; atomic trade wording risky. |
| Workflow quality | 12/15 | State/command progression is useful. |
| AI agent usability | 11/15 | Good general flow; needs schemas/templates. |
| Quality assurance | 8/10 | Strong adversarial test list. |
| Reference quality | 5/10 | Useful but extremely narrow. |
| Scope clarity | 9/10 | Good distinction from gameplay intent and adapters. |

### 3.5 `roblox-performance-engineer`

**Files examined:**
- `skills/roblox/roblox-performance-engineer/SKILL.md`
- `skills/roblox/roblox-performance-engineer/references/profiling-protocol.md`

**Strengths**

- Correct evidence-first posture. Avoids fabricated universal budgets.
- Capture card is useful and test conditions are appropriately explicit.
- Correctly separates script, rendering, physics, memory, asset, replication, and streaming concerns.
- Demands matched before/after scenario and player-visible verification.

**Depth and operational gaps**

- Does not explain how to read MicroProfiler: frame time graph, thread/task distinction, child task selection, CPU/GPU wait, capture save/diff, script labels, or server profiling.
- “Developer Console” and “Studio analysis” lack exact tool selection and interpretation method.
- Script profiling lacks `debug.profilebegin`/`debug.profileend`, Script Profiler flame graph workflow, memory allocation interpretation, and trace artifact handling.
- Rendering guidance lacks instance density, materials, texture memory, particle/light policy, LOD/SLIM, occlusion/visibility testing, and client graphics constraints.
- Network section lacks RemoteEvent delivery/reliability distinction, UnreliableRemoteEvent use cases, replication inspection, event payload measurement, and fan-out diagnosis.
- Physics section lacks ownership diagnosis, assemblies, constraints, collision simplification, and server/client simulation tradeoffs.
- Streaming section omits model streaming mode, persistent-model risk, runtime streaming panel, radius/focus tradeoffs, and `RequestStreamAroundAsync`/replication-focus decisions.
- No regression artifact format or CI/manual benchmark governance.

**Questionable/incomplete claim**

| File and section | Claim | Finding | Official support | Recommended correction |
| --- | --- | --- | --- | --- |
| `SKILL.md`, Focus Areas | “Streaming: test configured StreamingEnabled behavior and critical content availability.” | Correct but incomplete. Streaming applies only to Workspace; instances can stream out and client local property changes can be lost; configuration has model modes, integrity, focus, radius, and stream-out behavior. | [Instance streaming](https://create.roblox.com/docs/workspace/streaming) | Add a streaming-specific test: verify Workspace-only scope, stream-out-safe client code, model modes, runtime debug overlay, unloaded interactions, respawn/teleport destination, and configured integrity behavior. |

**Scenario results**

| Scenario | Sufficiency | Evidence |
| --- | --- | --- |
| Diagnose frame-rate issue | Partial | Baseline/hypothesis workflow strong. Missing MicroProfiler interpretation. |
| Review excessive instance usage | Partial | Instance count named. Missing scene inspection and instance-class remediation. |
| Evaluate replication cost | Insufficient | Replication volume named; no measurement, remote-delivery, or fan-out method. |

**Score: 73/100 — Needs improvement**

| Criterion | Score | Evidence |
| --- | ---: | --- |
| Technical depth | 13/20 | Correct categories; no tool interpretation playbook. |
| Technical accuracy | 18/20 | Core principles match MicroProfiler/streaming docs. |
| Workflow quality | 14/15 | Best audit loop in collection. |
| AI agent usability | 10/15 | No inspection commands/artifact reading guidance. |
| Quality assurance | 8/10 | Scenario discipline good. |
| Reference quality | 4/10 | Useful capture card; one cited Script Profiler URL is broken. |
| Scope clarity | 6/10 | Broad remit overlaps every specialty; escalation rules insufficient. |

### 3.6 `roblox-ui-ux-designer`

**Files examined:**
- `skills/roblox/roblox-ui-ux-designer/SKILL.md`
- `skills/roblox/roblox-ui-ux-designer/references/responsive-ui-checklist.md`

**Strengths**

- Strong task/state/feedback-first framing.
- Correctly promotes layouts and constraints over fixed coordinates.
- Addresses multiple input types, modal ownership, localization, clipping, focus, empty/error/loading states, and server-rejection UI.
- Appropriate caution against unsupported accessibility compliance claims.

**Depth and operational gaps**

- UI architecture lacks detailed ScreenGui placement/lifecycle, ResetOnSpawn policy, modal z-index policy, `GuiService` selected object behavior, focus restoration, input capture, and component state ownership.
- Responsive guidance lacks `AutomaticSize`, safe-area/inset behavior, reserved mobile zones, scrolling/list virtualization, text scaling/localization behavior, and size-modifier tradeoffs.
- Gamepad guidance has no selection graph, default selection, focus visual contract, action prompts, or fallback when no selectable object exists.
- Accessibility guidance lacks concrete contrast test method, text scaling/readability, reduced-motion preference strategy, colorblind-safe state differentiation examples, and audio/haptic feedback decisions.
- Animation guidance lacks TweenService policy, animation cancellation/state races, and performance constraints.
- Inventory interface task is named in description but not specified: grid selection, drag/drop policy, stack split, tooltips, comparison, equip feedback, controller/mobile variants.
- No existing-project audit sequence: inspect GUI hierarchy, input bindings, UI state source, viewport/device screenshots, and localization resources.

**Reference quality finding**

| File | Issue | Evidence | Recommended correction |
| --- | --- | --- | --- |
| `references/responsive-ui-checklist.md:18` | Broken official URL | `create.roblox.com/docs/ui/positioning-scaling` returned 404. | Use current [Position and size UI objects](https://create.roblox.com/docs/ui/position-and-size). |

**Scenario results**

| Scenario | Sufficiency | Evidence |
| --- | --- | --- |
| Design responsive inventory UI | Partial | Layout/input principles good; inventory interaction model missing. |
| Review mobile HUD usability | Partial | Device testing and touch spacing named; missing reserved zones/thumb-zone procedure. |
| Improve controller navigation | Insufficient | “Test controller navigation” exists; no focus graph or selection implementation/QA guidance. |

**Score: 71/100 — Needs improvement**

| Criterion | Score | Evidence |
| --- | ---: | --- |
| Technical depth | 12/20 | Broad UX coverage; shallow Roblox implementation detail. |
| Technical accuracy | 17/20 | UI/layout claims verified; stale citation. |
| Workflow quality | 12/15 | Sensible task-flow sequence. |
| AI agent usability | 10/15 | Good goals, inadequate inspection and component procedures. |
| Quality assurance | 8/10 | Strong state/device checklist. |
| Reference quality | 4/10 | Brief and one official source URL broken. |
| Scope clarity | 8/10 | Clear user-facing ownership. |

### 3.7 `roblox-3d-asset-specialist`

**Files examined:**
- `skills/roblox/roblox-3d-asset-specialist/SKILL.md`
- `skills/roblox/roblox-3d-asset-specialist/references/asset-pipeline.md`

**Strengths**

- Correct authoring-to-Studio validation boundary.
- Good emphasis on silhouette, intended camera distance, scale, transforms, UVs, collision, lighting response, and source/export separation.
- Correctly rejects universal triangle/texture budget claims without project measurement.
- Brief captures useful acceptance metadata.

**Depth and operational gaps**

- No current Roblox import requirements: supported formats, export configuration, mesh/texture limits, mesh splitting, scale/orientation, import warnings, asset IDs, moderation/ownership, or import failure diagnosis.
- PBR coverage is only a noun. Missing SurfaceAppearance maps, material/texture assignment, map authoring policy, lighting validation, and fallback strategy.
- Rigging/animation coverage lacks skinning/weight checks, bones, animation export/import, avatar versus NPC requirements, retargeting, and deformation test poses.
- Collision guidance lacks collision fidelity choices, `CollisionFidelity`, collision groups, player interaction behavior, and physics-cost checks.
- No LOD/SLIM/model streaming guidance despite performance-oriented role.
- No source-control/file naming/versioning convention beyond “version identity.”
- No explicit handoff artifact set: source blend file, export, textures, manifest, collision intent, validation screenshots, licensing provenance.
- No current Studio Importer inspection procedure.

**Reference quality finding**

| File | Issue | Evidence | Recommended correction |
| --- | --- | --- | --- |
| `references/asset-pipeline.md:19` | Broken official URL | `create.roblox.com/docs/art/modeling/3d-import` returned 404. | Link current [Custom 3D assets](https://create.roblox.com/docs/art/modeling), then direct to export requirements, general mesh specifications, texture specifications, rigging, and SurfaceAppearance subpages. |

**Scenario results**

| Scenario | Sufficiency | Evidence |
| --- | --- | --- |
| Define Blender-to-Roblox pipeline | Partial | Good macro phases; insufficient export/import specifications and required deliverables. |
| Review mesh import requirements | Insufficient | Mentions Studio validation, no requirements/checklist. |
| Evaluate game-ready asset quality | Partial | Good mesh/UV/lighting checks; lacks rubrics for materials, rigging, import warnings, and performance. |

**Score: 68/100 — Weak**

| Criterion | Score | Evidence |
| --- | ---: | --- |
| Technical depth | 10/20 | Asset-specialist scope vastly exceeds provided detail. |
| Technical accuracy | 16/20 | Principles sound; stale import link. |
| Workflow quality | 12/15 | Clear source-to-Studio sequence. |
| AI agent usability | 9/15 | No concrete importer or DCC checks. |
| Quality assurance | 7/10 | Good generic QA; missing specifications. |
| Reference quality | 4/10 | One short reference with broken URL. |
| Scope clarity | 10/10 | Scope is distinct and well framed. |

### 3.8 `roblox-gameplay-designer`

**Files examined:**
- `skills/roblox/roblox-gameplay-designer/SKILL.md`
- `skills/roblox/roblox-gameplay-designer/references/gameplay-playtest-protocol.md`

**Strengths**

- Strong design-first orientation: player promise, loop, verbs, decisions, failure, reward, progression, and testable hypothesis.
- Correctly separates understanding difficulty from execution, resource pressure, random variance, and social coordination.
- Playtest protocol encourages observation before tuning and controlled variable changes.
- Cross-skill collaboration is concise and accurate.

**Depth and operational gaps**

- No formal game design document or feature-spec template. “Specify mechanic rules” lacks state, controls, tuning variables, edge cases, telemetry, content dependencies, and acceptance criteria format.
- Core loop guidance lacks session-loop/meta-loop distinction, pacing, player segmentation, first-session funnel, social loop, and retention/live-ops relationship.
- Progression lacks currency/economy handoff model, unlock cadence, soft/hard gates, catch-up, reset/prestige, power creep, and content pacing.
- Balance lacks economy model, simulation/spreadsheet procedure, cohort analysis, causal caution, guardrails for live tuning, and treatment/control methodology.
- Multiplayer design lacks matchmaking/team composition, griefing/anti-collusion, asymmetric knowledge, host advantage, and loss/disconnect fairness.
- Onboarding is named in description but has no onboarding funnel, objective sequence, fail-state recovery, or first-time user test guide.
- “Approved analytics” is vague. No event design, metric definitions, privacy minimization, or decision threshold.
- No existing-project discovery: inspect live loop, current telemetry, tutorial, economy, content catalog, and player feedback before drafting changes.

**Scenario results**

| Scenario | Sufficiency | Evidence |
| --- | --- | --- |
| Design core gameplay loop | Partial | Excellent starting prompts; lacks artifact template and prototype acceptance details. |
| Evaluate progression balance | Insufficient | Says telemetry/observation; no balance model or analysis workflow. |
| Develop playtesting methodology | Partial | Hypothesis/observation card useful; lacks recruitment, scenario script, sample limitations, and synthesis method. |

**Score: 70/100 — Needs improvement**

| Criterion | Score | Evidence |
| --- | ---: | --- |
| Technical depth | 11/20 | Good design principles; weak systems/balance/onboarding depth. |
| Technical accuracy | 18/20 | No unsupported technical claims found. |
| Workflow quality | 13/15 | Clear hypothesis/prototype/retest sequence. |
| AI agent usability | 10/15 | Needs design artifacts and existing-project inspection. |
| Quality assurance | 8/10 | Strong playtest framing. |
| Reference quality | 4/10 | Reference too brief for broad specialty. |
| Scope clarity | 6/10 | Gameplay, systems, map, and UI boundaries named but not operationalized. |

## 4. Technical Accuracy Findings

### Verified Claims

| Area | Claim family | Finding | Source |
| --- | --- | --- | --- |
| Client-server security | Server validates client request type, structure, values, permissions, range, rate, and authority. | Verified. Roblox explicitly requires validation and documents NaN/inf, spoofed tables, rate limiting, and state checks. | [Client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) |
| Remotes | RemoteEvent one-way/non-yielding; RemoteFunction two-way/yielding. | Verified. | [Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote) |
| Data stores | Persistent data, server-only Script access, `pcall` around network calls. | Verified. | [Data stores](https://create.roblox.com/docs/cloud-services/data-stores) |
| Memory stores | Ephemeral cross-server data, not durable player source of truth. | Verified. | [Memory stores](https://create.roblox.com/docs/cloud-services/memory-stores) |
| Performance | Profile before optimizing; MicroProfiler frame/task evidence; project-specific goals. | Verified/reasonable. MicroProfiler docs support frame/task analysis; project-specific budget recommendation is sound engineering guidance. | [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler) |
| Streaming | Streaming dynamically loads/unloads Workspace content; test availability and transitions. | Verified but incomplete. | [Instance streaming](https://create.roblox.com/docs/workspace/streaming) |
| UI | Scale/offset, layouts, constraints, cross-device testing. | Verified. | [Position and size UI objects](https://create.roblox.com/docs/ui/position-and-size) |
| 3D assets | DCC authoring plus Studio validation, mesh/rig/PBR support. | Verified. | [Custom 3D assets](https://create.roblox.com/docs/art/modeling) |

### Required Corrections

1. **Game Systems trade atomicity:** See section 3.4. No native cross-key transaction should be implied.
2. **Remote security depth:** Add finite-number, payload-size, UTF-8/serialization, remote ordering, and `InvokeClient()` caveats. Existing claim is not false; current coverage is incomplete for “exploit-resistant design.”
3. **Streaming safety:** Current mentions do not tell agents that client-side objects may stream out and reappear, or that Workspace scope/model modes affect behavior. Add current streaming behavior guidance.

### Broken Official Citations

| File | URL | Audit result | Current confirmed replacement |
| --- | --- | --- | --- |
| `roblox-performance-engineer/references/profiling-protocol.md:23` | `create.roblox.com/docs/studio/script-profiler` | 404 | No replacement asserted here; locate current Script Profiler page through Creator Hub docs index before update. |
| `roblox-ui-ux-designer/references/responsive-ui-checklist.md:18` | `create.roblox.com/docs/ui/positioning-scaling` | 404 | [Position and size UI objects](https://create.roblox.com/docs/ui/position-and-size) |
| `roblox-3d-asset-specialist/references/asset-pipeline.md:19` | `create.roblox.com/docs/art/modeling/3d-import` | 404 | [Custom 3D assets](https://create.roblox.com/docs/art/modeling) and linked official specification pages |

## 5. Cross-Skill Boundary Audit

### Clear Boundaries

- **Map Designer / Gameplay Designer:** map skill owns spatial execution; gameplay skill owns player loop intent.
- **Game Architect / Luau Developer:** architect owns contracts and topology; developer owns implementation.
- **3D Asset Specialist / Map Designer:** asset skill owns individual asset readiness; map skill owns composition and placement.
- **UI/UX Designer / Game Systems:** UI owns presentation and interaction; systems own authoritative game state.

### Overlap Risks

| Pair | Overlap | Audit finding | Recommendation |
| --- | --- | --- | --- |
| Map Designer / Gameplay Designer | Encounters, POIs, routes, player purpose | Both discuss player goals and encounter intent; handoff has no shared artifact. | Use a spatial gameplay brief: player verb, encounter type, success/failure, visibility, traffic, reward, performance constraint. |
| Luau Developer / Game Architect | Modules, ownership, remotes, persistence | Both prescribe module boundaries and server ownership. | Architect defines contracts/data model/dependency graph; developer implements only against approved contract and reports code-level exceptions. |
| Game Architect / Game Systems | Domain state, persistence, transitions | Both own state flow. | Systems own rules/state machine; architect owns cross-system contracts, lifecycle, persistence topology, failure recovery. |
| Game Systems / Luau Developer | Remote validation, data, adapters | Correct principle appears in both, but actual ownership vague. | Systems specifies command schema/invariants/results; Luau developer owns transport validation and adapter implementation; both review security. |
| Performance Engineer / all | Every skill makes performance recommendations | Performance Engineer can become bottleneck/authority for all design. | Other skills declare measured hypothesis and local change; Performance Engineer owns trace interpretation, budget approval, and regression evidence. |
| UI/UX Designer / Game Systems | Inventory and state | Inventory mentioned by UI description and system checks without interface contract. | Systems publishes authoritative view model/result codes; UI owns rendering, optimistic state policy, reconciliation, and error presentation. |

### Missing Collaboration Guidance

- No escalation rule for incomplete user requirements.
- No shared artifact definitions: remote contract, UI view model, economy ledger, asset brief, map encounter brief, performance capture card.
- No collaboration decision when another skill is unavailable beyond generic “consult” language.
- No conflict rule when gameplay quality, performance, security, and visual fidelity disagree.

## 6. AI Agent Usability Audit

### Collection-Wide Strengths

- Every skill states role, rules, workflow, QA, tool guidance, collaboration, and references.
- Every skill avoids destructive action by default or cautions against unsupported claims.
- Most workflows are sequential and concise.
- Server-authoritative security posture is consistently useful.
- Performance guidance correctly requires measurement before changes.

### Collection-Wide Failures

1. **No inspection-first playbook per specialty.** Skills rarely tell agent what to read in existing project before design or change. This blocks safe use in real repositories.
2. **No requirement clarification contract.** Agents lack rule for incomplete brief: ask concise questions versus state assumptions and proceed with bounded artifact.
3. **No output contract.** Skills do not specify expected deliverables: design brief, system transition table, ADR, profiler report, UI flow, asset manifest, or test matrix.
4. **No fallback mode.** “Studio access recommended” is not enough. Need behavior when Studio, Roblox MCP, real device, analytics, or Blender are unavailable: static review only, explicit assumptions, commands not executed, verification deferred.
5. **No verification evidence format.** “Test” appears frequently, but report requirements vary and usually omit evidence location, test input, result, and remaining risk.
6. **No project safety protocol.** Other than terrain/external code/publish warnings, skills do not require read-only inspection first, user approval for publish/data migration/asset overwrite, or distinction between local Studio tests and production services.
7. **Too few executable specialist decisions.** Most rules are professional aspirations. An AI agent needs decision tables, schemas, checklists, examples, and stop conditions.

## 7. Reference Quality Audit

| Reference | Depth | Useful content | Problems | Result |
| --- | --- | --- | --- | --- |
| `environment-workflow.md` | Low | Planning sheet, blockout gates, streaming reminder. | No terrain/lighting/streaming mechanics; sources broad. | Keep, expand materially. |
| `luau-roblox-patterns.md` | Low-moderate | Contract, validation, persistence, async. | Missing advanced security, type patterns, datastore/memory-store specifics. | Highest priority expansion. |
| `architecture-patterns.md` | Low | Ownership table, flow, ADR shell. | No Roblox placement, dependency graph, lifecycle, persistence patterns. | Expand. |
| `system-design-checklist.md` | Low | Command record, trading/reward basics. | Atomicity/recovery omitted; little coverage of named systems. | Correct then expand. |
| `profiling-protocol.md` | Low | Capture card and re-test loop. | No profiler interpretation; broken Script Profiler URL. | Expand and repair source. |
| `responsive-ui-checklist.md` | Low | Layout objects and usability observation. | No controller/mobile/safe area/accessibility depth; broken URL. | Expand and repair source. |
| `asset-pipeline.md` | Low | Brief, DCC handoff, Studio validation. | No import requirements/PBR/rigging/collision details; broken URL. | Expand and repair source. |
| `gameplay-playtest-protocol.md` | Low | Hypothesis and observation card. | No onboarding/balance/analytics/live design method. | Expand. |

Progressive disclosure exists structurally: each `SKILL.md` links one reference. It is not effective enough substantively because references are too short to offload deep material. Do not add reference count for appearance; add decision-critical content only.

## 8. Practical Scenario Summary

| Skill | Scenario 1 | Scenario 2 | Scenario 3 | Overall practical result |
| --- | --- | --- | --- | --- |
| Map Designer | Fantasy RPG map: partial | Navigation/POIs: partial | Large map optimization: insufficient | Greenfield guide only. |
| Luau Developer | Secure inventory: partial | Remote debug: partial | Typed modules: partial | Strong safeguards, insufficient patterns. |
| Game Architect | Multiplayer RPG: partial | Module review: partial | Persistence review: insufficient | Good abstraction, insufficient topology. |
| Game Systems | Combat/progression: partial | Quest dependencies: partial | Inventory/economy review: partial | Best system thinking; persistence trade gap. |
| Performance Engineer | Frame-rate issue: partial | Instance review: partial | Replication cost: insufficient | Strong process, weak tool interpretation. |
| UI/UX Designer | Responsive inventory: partial | Mobile HUD: partial | Controller navigation: insufficient | Strong UX intent, weak platform implementation. |
| 3D Asset Specialist | Blender pipeline: partial | Import requirements: insufficient | Asset-quality review: partial | Scope far wider than reference depth. |
| Gameplay Designer | Core loop: partial | Progression balance: insufficient | Playtesting: partial | Good experimental framing, thin production design practice. |

No scenario passes “sufficient for professional independent execution” without an experienced agent supplying outside expertise or doing extra official documentation research.

## 9. Score Breakdown

| Skill | Depth /20 | Accuracy /20 | Workflow /15 | Agent usability /15 | QA /10 | References /10 | Scope /10 | Total | Classification |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Map Designer | 12 | 17 | 12 | 10 | 7 | 5 | 7 | 70 | Needs improvement |
| Luau Developer | 15 | 18 | 12 | 12 | 8 | 5 | 7 | 77 | Needs improvement |
| Game Architect | 12 | 17 | 12 | 10 | 7 | 5 | 9 | 72 | Needs improvement |
| Game Systems | 14 | 15 | 12 | 11 | 8 | 5 | 9 | 74 | Needs improvement |
| Performance Engineer | 13 | 18 | 14 | 10 | 8 | 4 | 6 | 73 | Needs improvement |
| UI/UX Designer | 12 | 17 | 12 | 10 | 8 | 4 | 8 | 71 | Needs improvement |
| 3D Asset Specialist | 10 | 16 | 12 | 9 | 7 | 4 | 10 | 68 | Weak |
| Gameplay Designer | 11 | 18 | 13 | 10 | 8 | 4 | 6 | 70 | Needs improvement |

**Collection arithmetic mean:** 71.9/100  
**Collection classification:** Needs improvement

## 10. Prioritized Recommendations

### P0 — Correct Before Production Claims

1. Correct Game Systems atomic-trade wording. Add durable cross-key recovery guidance and explicit non-guarantee of native multi-key transaction.
2. Repair broken official citations in Performance, UI/UX, and 3D Asset references.
3. Expand Luau security requirements with finite numbers, bounds, sizes, UTF-8/serialization, rate limiting, expected instance ancestry, remote ordering, and `InvokeClient()` risk.
4. Add mandatory inspection-first and verification-evidence instructions to every skill.

### P1 — Required For Professional Depth

1. Create deep, focused references for each skill’s hardest responsibilities, not generic topic lists.
2. Add current Roblox-specific patterns:
   - Luau: strict-type conventions; remote contract/versioning; DataStore/MemoryStore operations and failure recovery.
   - Architect: DataModel placement; dependency graph; composition/bootstrap; persistence and replication architecture.
   - Systems: state-machine templates; inventory/combat/quest/economy/trade specifications; idempotency and recovery.
   - Performance: MicroProfiler/Script Profiler reading; server/client/network/streaming investigation protocol.
   - UI: responsive layout, mobile safe zones, controller selection/focus, modal policy, inventory flow.
   - Assets: import/export requirements, PBR, collision, rigging, animation, asset manifest.
   - Map: terrain/lighting/streaming-safe environment workflow, playtest instrumentation.
   - Gameplay: GDD/feature specification, onboarding, progression/economy balancing, telemetry and playtest analysis.
3. Define shared handoff artifacts and decision rights in `docs/architecture.md`.

### P2 — Improve Agent Reliability

1. Add “when requirements incomplete” rule: ask only blocking questions; otherwise list assumptions, scope, and verification limits.
2. Add fallback mode for no Studio/MCP/Blender/analytics: static audit, no claim of runtime result, explicit deferred verification.
3. Add specialist output contracts: review report, implementation plan, acceptance criteria, test matrix, artifact links, residual risks.
4. Add scenario-driven acceptance criteria for each skill before releasing Phase 1.2.
5. Add an automated URL checker and frontmatter/link validator after repository Git/CI setup.

## 11. Overall Collection Assessment

SkillFoundry Phase 1 is a credible initial scaffold, not yet a deep professional skill collection. It has strong safety posture, readable workflows, and mostly accurate high-level Roblox guidance. It does not yet provide enough specialist knowledge for reliable independent AI-agent execution of complex Roblox work.

Highest near-term value: deepen Luau Developer, Game Systems, Performance Engineer, UI/UX Designer, and 3D Asset Specialist; correct transaction wording; repair source drift; define inspection/fallback/evidence protocol across all skills. After those changes, conduct scenario-based review against a real but non-production Roblox project and report observed results separately from static audit findings.
