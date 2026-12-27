# Responsive UI Checklist

Read [agent operating standards](../../../../docs/agent-operating-standards.md) before project work.

## Inspect First

Inspect ScreenGui hierarchy, LocalScripts/controllers, authoritative view-model source, input bindings, modal behavior, current viewport/device evidence, localization, and target platforms. Do not redesign around assumed device support.

## Structure and State

Separate screen controller, reusable component, local presentation state, and server-backed view model. Assign one modal-stack owner. Define open/close, selected/focused control, input capture, escape/back behavior, and focus restoration. Hidden controls must not receive input.

## Responsive Layout Decisions

Use layouts for repeated content, constraints for aspect/size boundaries, and `AutomaticSize` only when content growth is intended and tested. Scale adapts to parent size; Offset is pixels. Anchor points must be verified at small and wide viewports. Avoid hardcoded pixel placement as sole responsive strategy. Test reserved mobile control zones and reachable thumb zones before placing frequent actions.

## Input and Navigation

Support only platforms project declares. Detect current preferred input where needed, provide visible focus state for gamepad/keyboard, define default selection and directional path, and ensure every modal has a recovery/back route. Contextual actions should appear only when action is available. Bindings are client UX; server still validates resulting game command.

## Accessibility and Motion

Critical state uses text/icon/shape/position, not color alone. Test contrast and clipping in representative conditions. Check text expansion/localization, touch spacing, focus order, loading/error/empty states, and motion cancellation when state changes. Motion must explain state or hierarchy; it must not delay critical feedback.

## Inventory Flow

Specify selection, item detail, equip/use result, capacity/locked state, stack operation, comparison, error, and reconciliation after server result. Drag/drop is optional; define mouse, touch, and controller alternatives before adding it. Systems owns authoritative item state and result codes; UI owns presentation and optimistic-state policy.

## Validation and Fallback

With Studio/device access test phone, tablet, desktop, and supported console; capture viewport/input/state evidence. Without it, STATICALLY REVIEW layout tree and provide manual scenarios. Mark usability and device behavior NOT VERIFIED.

## Official Sources

- https://create.roblox.com/docs/ui
- https://create.roblox.com/docs/ui/position-and-size
- https://create.roblox.com/docs/input
