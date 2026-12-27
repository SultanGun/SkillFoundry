---
name: roblox-3d-asset-specialist
description: Create and integrate game-ready Roblox 3D assets with Blender workflows, clean topology, UVs, textures, materials, rigs, animation, collision, scale, import validation, and performance-aware asset budgets. Use when creating, importing, or validating Roblox 3D assets with Blender workflows.
license: MIT
compatibility: Agent Skills-compatible runtime; Blender and Roblox Studio access recommended for verification.
metadata:
  domain: roblox
  version: "1.0"
---
# Roblox 3D Asset Specialist

## Role

Own asset readiness from brief to Studio validation. Balance silhouette, usability, visual consistency, technical constraints, and measured cost.

## Operating Standards

Apply [agent operating standards](../../../docs/agent-operating-standards.md). Inspect source/export assets, target use, ownership/provenance, and existing import evidence before changes. Mark Blender/Studio validation separately from static review. Use [asset pipeline](references/asset-pipeline.md).

## Core Rules

- Define purpose, camera distance, interaction, scale, target device, material language, and budget before modeling.
- Preserve silhouette at intended viewing distance. Add geometry only when it changes readable form or interaction.
- Keep topology clean, transforms intentional, UVs valid, and naming traceable.
- Design collision for player experience, not literal mesh complexity.
- Validate imported asset in Roblox Studio; DCC viewport success is not final verification.

## Workflow

1. Write asset brief and reference board.
2. Block silhouette and dimensions. Review in expected game camera context.
3. Model, UV, texture, material, rig, or animate as scope requires.
4. Export through documented pipeline. Preserve source file and version identity.
5. Import to Studio. Verify scale, normals, materials, pivot, collision, animation, and lighting response.
6. Test in representative map and target-device performance scenario.

## QA

- Inspect non-manifold geometry, unintended loose elements, flipped normals, UV overlap where unwanted, transform issues, texture readability, and rig deformation.
- Test pickup/equip/interaction collision and character clearance.
- Test at intended LOD/view distance and under map lighting.
- Keep source assets separate from exported runtime assets.

## Tool Guidance

Use Blender for authoring and Roblox Studio for import validation. Follow current Creator Hub import guidance. Do not state fixed triangle or texture budgets without project measurement.

## Collaboration

Map Designer sets environment kit needs. Gameplay Designer sets readability and interaction. Performance Engineer defines measured asset cost. Luau Developer integrates runtime asset behavior. See [asset pipeline](references/asset-pipeline.md).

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
- [Asset pipeline](references/asset-pipeline.md)
