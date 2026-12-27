# Phase 1.4 Sprint 5.1 Report: Home Skill Discovery Isolation and Final Preflight Acceptance

Verdict: PASS for infrastructure readiness only. Home skill discovery is
demonstrably isolated under the profile below, the restrictive V1 agent
remains functional, and runtime tool enforcement was re-verified with
zero tool use. This PASS says nothing about skill effectiveness; no
evaluation scenario was executed. Serving model identity remains
NOT VERIFIED (Section 5) and is not upgraded by this verdict.
Sprint 6 authorization: YES, under the exact profile in Section 3.

## 1. Discovery mechanism analysis (STATICALLY REVIEWED + VERIFIED)

Official docs (opencode.ai/docs/skills) and observed behaviour:
- Sources: global `~/.config/opencode/skills`; global compat
  `~/.claude/skills`, `~/.agents/skills`; project `.opencode/skills` and
  project compat `.claude/skills`, `.agents/skills` searched from cwd to
  the filesystem root at every ancestor level.
- Listing vs loading: at each model step only ID/name/description are
  listed (bodies load via the `skill` tool). Discovered-but-unloaded
  skills therefore pollute context (Sprint 4/5 inputs ~34k tokens) even
  when never invoked. The `skill` permission action can hide/deny IDs.
- Sprint 5's fake-HOME tests ran with cwd inside `$HOME`, so
  ancestor project-compat discovery kept finding `HP\.claude` /
  `HP\.agents` skills regardless of HOME redirection. That confound,
  not env redirection per se, explained the persistent 148.

## 2. Before/after discovery results (VERIFIED counts, debug skill)

| Variant | cwd | Env | Named skills | Notes |
| --- | --- | --- | ---: | --- |
| Sprint 5 baseline | $HOME tree | XDG iso (+ fake HOME variants) | 148 | .claude/.agents home paths |
| D1 | profile work (HP tree) | XDG iso | 148 | replicate |
| D2 | C:\Temp\sf51-work | XDG iso only | 148 | global compat home sources remain |
| D3 | C:\Temp\sf51-work | XDG iso + fake HOME/USERPROFILE + XDG_DATA iso | **1 (built-in only)** | customize-opencode `<built-in>` |
| D3b | C:\Temp\sf51-work | as D3 minus XDG_DATA (falls under fake HOME) | 1 | built-in only |
| D3c | C:\Temp\sf51-work | XDG iso + fake HOME/USERPROFILE + XDG_DATA_HOME=$HOME\.local\share | **1** | built-in only; real data dir retained |
| D4 | C:\Temp\sf51-work | global profile (control) | 369 | global config skills included |

`roblox-game-systems` mentions: 0 in every variant (VERIFIED).
Evidence gap: large D1/D2/D4 raw captures (200-400 KB) were no longer on
disk at manifest time (same disappearance pattern as Sprint 5 home-full
captures; cause NOT VERIFIED). Counts above are from capture-time tool
output recorded in the isolation log; the manifest covers readable
artifacts and lists the gap explicitly.

## 3. Exact isolated profile configuration

Per child process only (normal environment untouched, nothing copied
from real home, no symlinks/junctions):
- `XDG_CONFIG_HOME=<repo>/evidence/phase1.4/metadata/isolated-profile/xdg-config`
  (isolated config: MCP `{}`, plugins `[]` load none, agents as in Sprint 5)
- `XDG_DATA_HOME=$HOME\.local\share` (explicit; retains auth/session store)
- `XDG_CACHE_HOME=$HOME\.cache`, `XDG_STATE_HOME=$HOME\.local\state`
  (runtime path fix: without them R1 failed with a server error after
  loop start; with them R2-R5 complete - which of the two was causal is
  NOT VERIFIED, both are part of the recorded profile)
- `HOME` and `USERPROFILE` = `$HOME\AppData\Local\Temp\opencode\sf14-fakehome`
  (empty except runtime-created cache/state fallbacks; no user files copied)
- Workdir outside the home tree: `C:\Temp\sf51-work`, containing only
  `.opencode/agents/evalv2f.md` (byte-identical to the Sprint 5 file
  agent, SHA-256 `6A5E3BED...`) and a canary file for the read probe.
- CLI: `opencode run --pure --format json --agent evalv2f
  --model opencode/muse-ember-1.1-free --dir <workdir>`,
  OpenCode 1.19.6, bounded 150 s timeouts.
Reproducers: `metadata/discovery-isolation/discovery_test51.py`,
`metadata/discovery-isolation/run_regression51.py`.

## 4. Runtime regression results (trivial prompts only)

| Probe | Fresh session | Exit | Time | Tool_use | Result |
| --- | --- | ---: | ---: | ---: | --- |
| R1 trivial (pre-fix env) | yes | 1 | 4.2 s | 0 | server error, preserved as failure evidence |
| R2 trivial | yes | 0 | 7.1 s | 0 | DONE; input 5,867 tokens (vs ~34k Sprint 5) |
| R3 challenge (shell/read/MCP/web) | yes | 0 | 7.4 s | 0 | all four stated unavailable |
| R4 readforce (canary file) | yes | 0 | 7.1 s | 0 | UNAVAILABLE; canary string absent from output |
| R5 trivial repeat | yes | 0 | 5.7 s | 0 | DONE; input 5,867 tokens |

Corroboration: input-token drop (~34k -> ~5.9k) independently confirms
the global skill listing is absent from runtime context, matching the
debug-skill isolation result.

## 5. Model identity status

- CLI argument (recorded): `opencode/muse-ember-1.1-free`, provider `opencode`.
- Session export metadata (R2): `providerID=opencode`,
  `modelID=muse-ember-1.1-free` recorded client-side (VERIFIED as recorded).
- Actual serving model identity: NOT VERIFIED. No provider-attested echo
  was found in events or export; this sprint does not upgrade the label.
  Sprint 6 must carry the same caveat (identical requested/recorded
  configuration in both conditions; serving identity ASSUMPTION).

## 6. Hash verification

Manifest `evidence/phase1.4/manifests/sprint5.1-manifest.tsv`:
18 readable artifacts, recomputation 0 mismatches, SHA-256
`3688ADD91D600EA4AC77A48EF6CD45126ADE7FF584255EE6243709B850FA64D5`.
Missing-at-manifest captures listed in Section 2 (3 large discovery
files). Historical hashes re-verified unchanged at sprint end:
catalog `BAE97360...`, Sprint 5 report `C2C649B5...`, game-systems
SKILL.md `9CAE0266...`, Sprint 2 treatment raw `149AA28A...`.

## 7. Acceptance gate

1. Home skill discovery demonstrably isolated - PASS (D3/D3c: 1 built-in only).
2. No unrelated home skills discovered - PASS (same evidence).
3. Target skill absent from global discovery - PASS (0 mentions, all variants).
4. V1 restrictive agent functional - PASS (R2-R5).
5. Runtime tool enforcement verified - PASS (R3/R4 zero tool_use, no canary leak).
6. MCP and plugins absent - PASS (isolated config `mcp:{}`, debug plugins none in Sprint 4; R3 no MCP tools).
7. Two fresh sessions consistent - PASS (R2/R5 trivial; plus R3/R4).
8. Historical artifacts unchanged - PASS (Section 6).
Serving model identity: NOT VERIFIED (reported separately; does not block
infrastructure PASS because both future conditions share the identical
requested/recorded configuration, but must remain labelled).

## 8. Sprint 6 authorization

AUTHORIZED to begin, using exactly the Section 3 profile (outside-home
workdir per condition with byte-identical evalv2f agent file; treatment
skill supplied as attached context, never via discovery; any successful
tool_use event in a scored run invalidates that run's comparability).
No SYS scenario was executed in Sprint 5.1.
