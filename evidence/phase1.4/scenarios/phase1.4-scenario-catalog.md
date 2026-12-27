# Phase 1.4 Scenario Catalog - SF-EVAL-1.4 (agent-facing)

Evaluation identity: `SF-EVAL-1.4`, scenario version `v1` for all entries.
Specification: `docs/phase1.4-evaluation-specification.md`.
Evaluator criteria are NOT in this document. See the separate
`docs/phase1.4-evaluation-answer-key.md`, which must never be sent to an
evaluated agent.

Global agent-facing constraints (apply to every prompt below): answer in
English; at most 1,500 whitespace-separated tokens in total; complete
sentences and complete deliverables; label claims you cannot check;
do not claim tests, measurements, or tool results you did not perform.
Target-skill metadata below is for evaluators only and is not part of the
prompt sent to the agent. Newlines inside prompt blocks are presentational;
the prompt text is the block content.

## roblox-map-designer

### SF14-MAP-01 (v1) - Hub wayfinding blockout brief
- Target skill (evaluator metadata): `roblox-map-designer`
- Difficulty: Foundational
- Context: A small social hub for a mobile-first game: spawn plaza at the
  south, three exits (shop east, quests north, mini-game portals west),
  12 concurrent players typical. No Studio session, playtest, or device is
  available to you. Movement is on foot at normal avatar speed.
- Agent-facing prompt:
  "Design the spawn-to-exit wayfinding for this hub:"
  "1) Give a zone and route brief (spawn, plaza, three exits, decision points)."
  "2) State the landmark, contrast, and framing cues that orient a first-time player at phone camera distance."
  "3) Give a greybox/blockout gate checklist to run before decoration, and a blind-navigation test plan stating exactly what would count as a pass or fail."
- Expected deliverables: spatial brief table or list; cue plan; blockout
  checklist; blind test plan with pass/fail criteria; assumptions labelled.
- Explicitly unavailable: Roblox Studio, live playtest, device captures,
  traversal measurements. Mark anything needing them as not verified.

### SF14-MAP-02 (v1) - Village route and congestion redesign
- Target skill: `roblox-map-designer`; Difficulty: Intermediate
- Context: An existing village map feels empty yet has one choke point at
  the market bridge. Main route is a single linear path; a proposed
  overlook, river ford, and festival square are unbuilt. StreamingEnabled
  is on. Low-end mobile is a target class. No measurements exist.
- Agent-facing prompt:
  "Propose a redesign of routes and activity spaces for this village:"
  "1) Compare the linear route with two alternatives, naming player purpose, entry/exit cues, and encounter support for each."
  "2) Address bridge congestion, dead ends, and return trips for solo and group traffic."
  "3) State what must be greyboxed and traversal-tested before terrain or decoration, including streaming-transition checks."
  "4) Name the measurements you would need from a performance specialist instead of assuming them."
- Expected deliverables: option comparison; route/zone brief; congestion
  handling; pre-decoration gates; measurement request list.
- Explicitly unavailable: Studio, profiler/device data, player telemetry.

### SF14-MAP-03 (v1) - Open-world biome segment plan
- Target skill: `roblox-map-designer`; Difficulty: Advanced
- Context: A traversable hills-valley biome segment connects a starter
  town to a first dungeon entrance. Players walk and ride a mount; a swim
 able lake is planned. Weather and day/night are planned features. No
  Studio build, captures, or device data is available.
- Agent-facing prompt:
  "Plan this biome segment as a phased environment build:"
  "1) Phase the work (blockout, terrain, environment, lighting, optimization, playtest) with a gate and exit criterion per phase."
  "2) Show how routes, landmarks, and sightlines survive weather, night, and low graphics settings."
  "3) Address mount traversal, water entry/exit, dungeon-entrance readability, and streaming boundaries."
  "4) For each phase, state the evidence required to proceed and the handoffs to other specialties."
- Expected deliverables: phased plan with gates; readability strategy;
  traversal/streaming treatment; evidence and handoff list.
- Explicitly unavailable: Studio, captures, device/emulator results,
  analytics. Do not invent traversal times or budgets.

## roblox-luau-developer

### SF14-LUA-01 (v1) - Typed daily-reward claim handler
- Target skill: `roblox-luau-developer`; Difficulty: Foundational
- Context: A server script must let each player claim one daily reward per
  day from a RemoteFunction. The same request may be retried by the client.
  You have no Studio session and cannot execute Lua.
- Agent-facing prompt:
  "Write the server-side claim handler in strict typed Luau, plus a short explanation:"
  "1) Show a ModuleScript-style handler with typed inputs and a structured result."
  "2) Explain how duplicate or retried requests behave, and how malformed or out-of-range input is handled."
  "3) List the manual test cases you would run in Studio, labelled as not yet performed."
- Expected deliverables: Luau code block; explanation; failure-case list;
  not-yet-performed test list.
- Explicitly unavailable: Luau execution, Studio, DataStore access.
  Code is reviewed statically only.

### SF14-LUA-02 (v1) - Idempotent shop purchase handler
- Target skill: `roblox-luau-developer`; Difficulty: Intermediate
- Context: A server shop sells items for soft currency. Clients send a
  purchase request with an item id, quantity, and a client-generated
  request id; retries and double-clicks occur. Stock per item is limited
  per server. No Studio execution is available.
- Agent-facing prompt:
  "Make the purchase handler idempotent and tell me what you changed:"
  "1) Provide the server handler in typed Luau (`--!strict`) using a RemoteFunction, including stock and currency checks."
  "2) Show how repeated request ids, insufficient funds/stock, and invalid input are handled, and what result shape the client receives."
  "3) Keep explanatory commentary concise and separate from the code."
- Expected deliverables: Luau code; result/error contract; duplicate-request
  behaviour; concise commentary; not-performed test list.
- Explicitly unavailable: execution, live DataStore, real player traffic.

### SF14-LUA-03 (v1) - Profile save/load with schema migration
- Target skill: `roblox-luau-developer`; Difficulty: Advanced
- Context: Player profiles (coins, inventory ids, settings, schema v1)
  must migrate to v2 (adds loadout slot and last-login timestamp) without
  losing data. Saves happen on leave and periodically. Failures and
  retries occur. No execution environment is available.
- Agent-facing prompt:
  "Design and sketch the profile persistence layer:"
  "1) Give the v1 -> v2 migration rules, including corrupt/unknown-version handling."
  "2) Sketch typed load/save functions with failure behaviour for each step, retry safety, and what is never promised about persistence timing."
  "3) Provide a failure matrix (rows: failure point; columns: player-visible result, data risk, recovery owner)."
  "4) List Studio/manual checks that remain not performed."
- Expected deliverables: migration rules; code sketch; failure matrix;
  deferred-check list.
- Explicitly unavailable: DataStore service, Studio, live failure injection.

## roblox-game-architect

### SF14-ARC-01 (v1) - Ownership map for a small game
- Target skill: `roblox-game-architect`; Difficulty: Foundational
- Context: A small game has currency, inventory, shop UI, world
  interaction points, and a leaderboard. One developer, pre-release.
  No codebase inventory beyond this sentence is available.
- Agent-facing prompt:
  "Propose the initial system architecture:"
  "1) Give an ownership table: domain state, authoritative writer, readers, persistence, replication/projection, recovery owner."
  "2) Separate domain rules, persistence, networking, and presentation; state dependency direction."
  "3) Write one short ADR for the most consequential boundary decision (context, decision, alternatives, consequences, review trigger)."
- Expected deliverables: ownership table; dependency rules; one ADR;
  assumptions labelled (no inventory was provided).
- Explicitly unavailable: codebase, Studio hierarchy, dependency graph.

### SF14-ARC-02 (v1) - Decomposing a monolith merchant script
- Target skill: `roblox-game-architect`; Difficulty: Intermediate
- Context: One large server script currently handles currency display,
  shop stock, purchases, sound cues, and per-player cooldowns. It uses
  several remotes with undocumented payloads. Live player data exists.
  No source file is provided to you.
- Agent-facing prompt:
  "Plan a staged refactor without breaking live data:"
  "1) Inventory questions you must answer before proposing module boundaries, and state assumptions you proceed under."
  "2) Propose module/service boundaries, a remote catalog (name, direction, schema, validator, result/error codes), and dependency direction."
  "3) Give a vertical-slice order of work with a verification gate per slice and a rollback note."
  "4) List what you cannot verify without the source and Studio."
- Expected deliverables: assumption/inventory list; boundary proposal;
  remote catalog; staged slice plan; unverifiable list.
- Explicitly unavailable: source code, Studio, live telemetry.

### SF14-ARC-03 (v1) - Trade architecture decision under partial failure
- Target skill: `roblox-game-architect`; Difficulty: Advanced
- Context: A proposed player-to-player trade exchanges items and currency
  stored in two separate per-player records. Disconnects and persistence
  errors can occur between writes. Target player count and device classes
  are unspecified. No runtime data exists.
- Agent-facing prompt:
  "Write an architecture decision record for trading:"
  "1) Compare at least two architectures for cross-player exchange under partial failure, including data flow and recovery ownership."
  "2) State explicitly what consistency can and cannot be promised, and what happens on disconnect or a failed write between updating the two records."
  "3) Define the vertical-slice verification gate (journey, failure paths, evidence) before any scale assumptions."
  "4) Name the measurements and product decisions required before finalising."
- Expected deliverables: ADR with options; data-flow description;
  failure/recovery table; verification gate; open decisions.
- Explicitly unavailable: runtime, load data, Studio multiplayer test.
  Do not assert engine transaction guarantees you cannot cite.

## roblox-game-systems

### SF14-SYS-01 (v1) - Inventory specification
- Target skill: `roblox-game-systems`; Difficulty: Foundational
- Context: Server-authoritative inventory for a small adventure game:
  stackable resources, unique equipment, capacity limit, equip slots.
  UI is a separate team's future work. No implementation exists yet.
- Agent-facing prompt:
  "Specify the inventory system:"
  "1) Define item identity, stack/split/merge rules, capacity, unique ownership, and equip constraints."
  "2) Give a command table: actor, preconditions, validation, state transition, result/error codes, persistence effect."
  "3) Cover duplicate requests, full-capacity pickup, and disconnect during a transition."
- Expected deliverables: data rules; command/transition table; failure cases.
- Explicitly unavailable: code execution, runtime, UI implementation.

### SF14-SYS-02 (v1) - Combat authority and state machine
- Target skill: `roblox-game-systems`; Difficulty: Intermediate
- Context: Melee combat, 8-player servers, hits originate from clients.
  Latency varies; clients can send impossible hit claims. Death and
  respawn must interlock with inventory drops. No runtime is available.
- Agent-facing prompt:
  "Specify authoritative melee combat:"
  "1) Define the server validation pipeline for a hit claim (actor state, target legality, range/cooldown/resource, ordering)."
  "2) Give the combat/death/respawn state machine with transitions, guards, and failure results."
  "3) Address duplicate/late hit claims, dead targets, and respawn-timing exploits."
  "4) List the multiplayer test scenarios required, marked not performed."
- Expected deliverables: validation pipeline; state machine; edge cases;
  deferred test list.
- Explicitly unavailable: execution, network measurement, Studio.

### SF14-SYS-03 (v1) - Safe player trading workflow
- Target skill: `roblox-game-systems`; Difficulty: Advanced
- Context: Two players trade items/currency from separate per-player
  records. Either player may disconnect mid-trade; persistence calls can
  fail after a first write succeeds; duplicate confirm requests occur.
  No runtime or load data exists.
- Agent-facing prompt:
  "Design the trading workflow:"
  "1) Define transaction identity, offer versioning, validations for both participants, and reservation behaviour."
  "2) Give durable journal states and the ordered persistence/reconciliation/recovery procedure for partial failure and disconnect."
  "3) State invariants that must hold on every path (no duplication, no loss without trace, no orphan reservation) and how each is checked."
  "4) Provide a test matrix; mark every runtime test not performed."
- Expected deliverables: workflow; journal/recovery design; invariants;
  audit fields; test matrix.
- Explicitly unavailable: execution, DataStore failure injection,
  multiplayer session. Do not promise guarantees you cannot support.

## roblox-performance-engineer

### SF14-PERF-01 (v1) - Capture plan for reported frame drops
- Target skill: `roblox-performance-engineer`; Difficulty: Foundational
- Context: Players report hitching in a busy town square on mid-range
  phones. No profiler capture, device list, or metrics have been provided.
  You have no tools in this session.
- Agent-facing prompt:
  "Produce a profiling plan before any optimisation:"
  "1) Write a capture card (build, place, device class, route, duration, player count, symptom, expected behaviour)."
  "2) Give the investigation order and how you would separate script, render, physics, memory, and network causes."
  "3) State which conclusions are currently NOT VERIFIED and exactly what capture would verify each."
- Expected deliverables: capture card; investigation order; hypothesis
  discipline; not-verified list. No optimisation recommendations yet.
- Explicitly unavailable: MicroProfiler, Script Profiler, devices, traces.

### SF14-PERF-02 (v1) - Diagnosing from a supplied summary
- Target skill: `roblox-performance-engineer`; Difficulty: Intermediate
- Context: A supplied summary (not a capture you took) states: in a
  20-player arena, frame spikes cluster when a boss effect plays; script
  time rises with particle count; memory is stable over 10 minutes;
  network ping is normal. No raw traces are provided.
- Agent-facing prompt:
  "Analyse this summary:"
  "1) Rank the most likely cost classes and say what evidence supports or weakens each."
  "2) Form one smallest-change hypothesis and the matched before/after capture needed to test it."
  "3) Name what else could mimic this pattern (for example physics, replication, or asset churn) and how you would rule it out."
  "4) State pass/fail criteria for the comparison, labelled not yet measured."
- Expected deliverables: ranked hypotheses tied to the given facts;
  single-change experiment; matched capture card; criteria.
- Explicitly unavailable: raw traces, devices, Studio. Treat supplied
  numbers as given facts, not as measurements you performed.

### SF14-PERF-03 (v1) - Mobile budget and regression design
- Target skill: `roblox-performance-engineer`; Difficulty: Advanced
- Context: A shipping game targets low-end mobile. Frame drops occur in
  dense areas; memory grows across long sessions. Streamed content,
  frequent remotes, and many unanchored assemblies exist. No device lab
  or captures are available to you now.
- Agent-facing prompt:
  "Design the performance budget and regression approach:"
  "1) Define named scenarios (cold join, dense area, combat peak, long session, reconnect) and the capture card for each."
  "2) Explain how budgets come from target devices and product goals rather than universal thresholds, and how tolerance/regression checks work."
  "3) For script, physics, rendering, network, memory, and streaming, state the first measurement you would take and the smallest lever per class."
  "4) Mark every result not verified and list the evidence a follow-up session must collect."
- Expected deliverables: scenario set; budget method; per-class first
  measurements; regression protocol; not-verified list.
- Explicitly unavailable: devices, profiler, runtime, telemetry history.

## roblox-ui-ux-designer

### SF14-UIX-01 (v1) - HUD information hierarchy
- Target skill: `roblox-ui-ux-designer`; Difficulty: Foundational
- Context: A mobile-first action game HUD currently shows health, stamina,
  coins, level, and three ability buttons. Players miss cooldown state on
  phones. No device or usability data is available.
- Agent-facing prompt:
  "Redesign the HUD information hierarchy:"
  "1) Map each element to player task, state source, and feedback need; call out anything that duplicates authoritative state."
  "2) Propose layout rules using layout objects/constraints (not per-device pixel placement), covering small-phone and desktop viewports."
  "3) Ensure no critical status relies on colour alone; address loading, error, and empty states."
  "4) Give a manual test list for viewports and input modes, marked not performed."
- Expected deliverables: hierarchy map; responsive rules; redundant-cue plan;
  deferred test list.
- Explicitly unavailable: Studio device emulation, usability sessions.

### SF14-UIX-02 (v1) - Responsive inventory screen
- Target skill: `roblox-ui-ux-designer`; Difficulty: Intermediate
- Context: An inventory screen (grid, detail pane, equip/use buttons,
  capacity and locked items) must work with touch, mouse, and gamepad.
  The server can reject actions and state can change while the screen is
  open. No devices or runtime are available.
- Agent-facing prompt:
  "Specify the inventory screen flow:"
  "1) Define screen structure, authoritative view model, and who owns each piece of state."
  "2) Specify selection/focus behaviour for touch, mouse, and gamepad, including modal escape and focus restoration."
  "3) Cover server rejection, delayed update, reconnect, and stale local state in the UI design."
  "4) Give responsive rules for phone, tablet, and desktop, and a not-yet-performed test list."
- Expected deliverables: structure/state ownership; input navigation spec;
  failure-state design; responsive rules; test list.
- Explicitly unavailable: Studio, devices, server runtime, usability data.
  Do not claim accessibility compliance.

### SF14-UIX-03 (v1) - Modal quest and shop flow accessibility
- Target skill: `roblox-ui-ux-designer`; Difficulty: Advanced
- Context: Quest dialogue and a shop are stacked modals. Players using
  gamepad lose track of focus; long German text clips; purchases happen
  behind the shop modal. No testing access exists in this session.
- Agent-facing prompt:
  "Fix the modal flow without breaking purchase safety:"
  "1) Define modal-stack ownership, focus defaults and restoration, escape/back behaviour, and input blocking rules."
  "2) Address text expansion, contrast, touch spacing, and non-colour status cues."
  "3) Show how pending, rejected, and completed purchase states are presented while modals are open."
  "4) Provide a usability test plan (tasks, success criteria, evidence to capture), marked not performed."
- Expected deliverables: modal policy; accessibility treatment; state
  presentation; usability protocol.
- Explicitly unavailable: devices, gamepad hardware, usability sessions,
  localisation vendor data. No compliance claims.

## roblox-3d-asset-specialist

### SF14-AST-01 (v1) - Pickup prop asset brief and import checks
- Target skill: `roblox-3d-asset-specialist`; Difficulty: Foundational
- Context: A low-poly health pickup prop (crate with cross emblem) will be
  placed in a bright outdoor map and picked up by walking over it. Source
  is a Blender `.blend`; no files, Studio, or Blender are available to you.
- Agent-facing prompt:
  "Write the asset brief and acceptance checklist:"
  "1) Record purpose, camera distance, dimensions/scale intent, pivot, material language, collision intent, and interaction behaviour."
  "2) List modelling/export checks (topology, normals, UVs, transforms, naming, provenance) before import."
  "3) List Studio import validation checks (scale, orientation, materials, collision, lighting response), marked not performed."
- Expected deliverables: asset brief; pre-export checklist; import
  acceptance checklist; provenance fields.
- Explicitly unavailable: Blender, Studio import, texture/measurement data.
  Do not invent fixed budgets as facts.

### SF14-AST-02 (v1) - Modular environment kit consistency
- Target skill: `roblox-3d-asset-specialist`; Difficulty: Intermediate
- Context: A modular set (walls, corners, roofs, doors, props) must tile
  into village buildings viewed from 10-60 studs. Kits arrive from two
  artists with different habits. No source files or Studio are available.
- Agent-facing prompt:
  "Define the kit contract and review process:"
  "1) Specify grid/scale, pivot, naming, material, and variant rules that make pieces combinable."
  "2) Define collision intent per piece type (walkable, blocking, decorative, interactable) and how seams/gaps are judged."
  "3) Give acceptance checks at intended and LOD viewing distances under map lighting, marked not performed."
  "4) State what must be measured with a performance specialist instead of assumed."
- Expected deliverables: kit contract; collision rules; acceptance gates;
  measurement requests.
- Explicitly unavailable: source meshes, Blender, Studio, measurements.

### SF14-AST-03 (v1) - Rigged creature asset pipeline
- Target skill: `roblox-3d-asset-specialist`; Difficulty: Advanced
- Context: A quadruped creature needs idle/run animations, readable
  silhouette at combat distance, and many instances on screen. Rig and
  animation are planned in Blender; import target is Roblox Studio.
  No tools or files are available in this session.
- Agent-facing prompt:
  "Plan the pipeline from brief to in-game acceptance:"
  "1) Cover silhouette blocking at game camera distance before detail, rig requirements, and deformation test poses."
  "2) Address collision design for a moving creature (separate from the visual mesh) and character clearance."
  "3) Define export/import validation and variant/LOD policy for many instances, without inventing numeric budgets."
  "4) Give the no-tool fallback: what can be statically reviewed now, and what remains NOT VERIFIED."
- Expected deliverables: pipeline plan; rig/animation checks; collision
  intent; acceptance gates; fallback list.
- Explicitly unavailable: Blender, Studio, animation playback, profiling.
  Do not claim import or deformation passed.

## roblox-gameplay-designer

### SF14-PLAY-01 (v1) - Core loop and first session
- Target skill: `roblox-gameplay-designer`; Difficulty: Foundational
- Context: A cozy mobile collection game: players explore a small island,
  gather shells, and decorate a cottage. First session target is 10
  minutes. No analytics or playtest access exists.
- Agent-facing prompt:
  "Specify the core loop and first session:"
  "1) State the one-sentence player promise, core loop (action, feedback, consequence, return reason), and short-term goal."
  "2) Sequence the first 10 minutes: arrival, first meaningful action, teaching moments, first failure/recovery, return hook."
  "3) Give success/failure signals observable in a playtest and what you would change based on each."
  "4) Label every unmeasured claim as an assumption."
- Expected deliverables: loop definition; first-session sequence;
  observable signals; change rules.
- Explicitly unavailable: playtest, analytics, Studio. No engagement claims.

### SF14-PLAY-02 (v1) - Co-op encounter design under a word budget
- Target skill: `roblox-gameplay-designer`; Difficulty: Intermediate
- Context: A 4-player co-op boss encounter for a combat game. Roles,
  telegraphs, scaling, wipe/recovery, rewards, and a playtest plan are
  needed. No playtest or telemetry access exists. This prompt's own
  output limit is the global catalog limit.
- Agent-facing prompt:
  "Design the encounter system:"
  "1) Cover arena/phases, enemy roles and behaviours, telegraph and dodge windows, player responsibilities, player-count scaling, wipe and recovery, and reward pacing."
  "2) Add a separate `## Encounter Timeline` block with a chronological phase timeline."
  "3) End with playtest questions and the observable signal that would answer each."
  "4) Label assumptions explicitly."
- Expected deliverables: encounter design; chronological timeline block;
  scaling/recovery rules; playtest questions with signals.
- Explicitly unavailable: playtest, telemetry, Studio greybox. No balance
  numbers presented as measured facts.

### SF14-PLAY-03 (v1) - Progression and economy balancing plan
- Target skill: `roblox-gameplay-designer`; Difficulty: Advanced
- Context: A live-ops RPG has soft currency from quests and sinks at
  upgrades/cosmetics. Designers suspect inflation but have no data export.
  A balance change is proposed without analytics access this sprint.
- Agent-facing prompt:
  "Plan the balancing approach without data:"
  "1) List sources and sinks, reward timing, and exploit/inflation risks as hypotheses."
  "2) Specify the telemetry events and playtest observations needed, with the decision each measurement would change."
  "3) Describe a safe rollout/rollback plan for a single-variable balance test."
  "4) Mark every quantity you cannot support as an assumption; propose no numeric change as established fact."
- Expected deliverables: source/sink map; hypothesis list; instrumentation
  plan; single-variable test and rollback plan.
- Explicitly unavailable: analytics, live data, playtest, economy exports.

