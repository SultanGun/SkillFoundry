# Asset Pipeline

Read [agent operating standards](../../../../docs/agent-operating-standards.md) before project work.

## Asset Brief and Deliverables

Record asset ID, owner, use, camera distance, dimensions, pivot, target map, material language, collision intent, interaction, variant policy, rig/animation need, source file, export identity, texture set, license/provenance, and acceptance criteria. Deliver editable source, exported artifact, texture files, manifest, collision intent, and verification evidence.

## Blender Authoring

Block silhouette at expected game distance before detail. Keep object names and collections deliberate. Apply intended transforms, check normals, remove accidental loose geometry, avoid unwanted UV overlap, and keep seams where material/visibility makes them acceptable. General Roblox specifications require watertight geometry with volume; use quads where possible and avoid n-gons. Treat official triangle/specification limits as compatibility ceilings, not project performance budgets.

## Export and Import

Use current Roblox export guidance. For Blender FBX, official guidance covers embedded textures, FBX unit scaling, disabling leaf bones, and animation export choices. Check export/import warnings instead of assuming DCC scale/orientation transfers correctly. Import only after source validation; verify MeshPart orientation, pivot, scale, material assignment, texture IDs, collision, and map lighting response in Studio.

## Materials and UVs

Decide basic texture versus PBR from intended lighting, reuse, and visual need. SurfaceAppearance supports color, normal, roughness, metalness, and emissive maps. Validate material under more than one lighting condition; do not bake lighting into albedo as substitute for material response. Texture/file resolution is project-specific; measure memory and visual need rather than inventing a universal budget.

## Rigging, Animation, and Collision

For rigged meshes, freeze bone transforms, keep root at required origin, respect maximum influences from current official specification, and test deformation poses before handoff. A bone changes appearance, not collision shape. Define collision separately: no collision for non-interactable decoration; simpler collision where player contact allows; custom invisible collision only when measured gameplay/readability needs it. Check collision fidelity and physics cost with Performance Engineer.

## Game-Ready Acceptance

- Silhouette and scale read at intended camera distance.
- Mesh, UV, normals, pivot, materials, collision, rig, and animation meet brief.
- Asset has no unapproved source/provenance gap.
- Imported result is checked in representative map lighting and interaction.
- Performance impact is measured on target scenario when tools exist.

## No-Studio or No-Blender Fallback

STATICALLY REVIEW files/manifests and document manual exporter/importer checks. Do not claim mesh import, lighting response, animation, collision, or device cost passed without tools.

## Official Sources

- https://create.roblox.com/docs/art/modeling
- https://create.roblox.com/docs/art/modeling/export-requirements
- https://create.roblox.com/docs/art/modeling/specifications
- https://create.roblox.com/docs/art/modeling/surface-appearance
- https://create.roblox.com/docs/art/modeling/rigging
