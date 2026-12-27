# Gameplay Playtest Protocol

Read [agent operating standards](../../../../docs/agent-operating-standards.md) before project work.

## Feature Specification

Record player promise, target segment, session loop, meta loop, verb, state, controls, decision, feedback, failure, reward, tuning variables, edge cases, content dependency, telemetry event, and acceptance criteria. Gameplay Designer owns intent; Game Systems owns authoritative rules and Game Architect owns cross-system contracts.

## Onboarding Funnel

Define first-session steps: arrival, movement/input, first meaningful action, feedback, core-loop explanation, short-term goal, return hook. For each step record player intent, expected behavior, failure recovery, and funnel event. Teach essentials, reach fun quickly, then expose future goals; do not assume a tutorial passed without observation.

## Economy and Progression

List every source and sink, reward timing, unlock gate, catch-up/reset policy, and exploit incentive. Use expected-value calculations for probabilistic rewards and compare event output to normal baseline. Treat balance changes as hypotheses. Do not change live values without approved rollout and rollback plan.

## Playtest Method

Write a hypothesis card: target player, scenario, expected behavior, success/failure signal, build, evidence label, and decision. Observe without coaching: stated goal, first action, hesitation, wrong action, feedback interpretation, failure recovery, completion time. Separate observation from tuning. Change one coherent variable group and repeat comparable scenario.

## No-Tool Fallback

When playtest, analytics, or players are unavailable, provide scenario scripts and acceptance criteria only. Mark enjoyment, retention, balance, and usability NOT VERIFIED.

## QA Coverage

Test first session, return session, novice, experienced player, solo, group, failure recovery, economy edge cases, and exploit incentives. Verify objective clarity, feedback timing, perceived fairness, and no blocked progression route.

## Tool Guidance

Use written scenarios, greyboxes, Studio playtests, player observation, and approved analytics. Protect player privacy. Do not treat untested design claims as fact. When tools or players are unavailable, see No-Tool Fallback above.

## Collaboration Handoffs

Map Designer turns loop into space. Game Systems turns rules into authoritative state. UI/UX Designer communicates choices. Architect scopes systems.

## Official Sources

- https://create.roblox.com/docs/production/game-design
- https://create.roblox.com/docs/production/game-design/onboarding
- https://create.roblox.com/docs/production/game-design/balance-virtual-economies
- https://create.roblox.com/docs/production/analytics
