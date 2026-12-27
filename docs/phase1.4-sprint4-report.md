# Phase 1.4 Sprint 4 Report: Isolated OpenCode Profile and Tool-Isolation Preflight

Verdict: INSUFFICIENT EVIDENCE. The isolated profile itself starts and
parses correctly, and unrestricted agents complete under it, but
tool-unavailability could not be demonstrated: every tools-disabled or
permission-denied agent variant hangs at provider streaming. No
evaluation scenario was executed in this sprint, by design.

## 1. Environment and audit

- OpenCode 1.19.6 (`opencode.cmd`, Windows NT 10.0.26300 x64).
- Normal paths (`opencode debug paths`): config
  `$HOME\.config\opencode`, data `$HOME\.local\share\opencode`,
  state/cache under home. `XDG_CONFIG_HOME=$HOME\.config` is set in
  the inherited environment.
- Normal profile loads 5 global plugins (debug info), many global custom
  agents, MCP servers (blender, robloxstudio-mcp in Sprint 2 evidence),
  and global skill libraries under config, `.claude`, and `.agents` dirs.
- Sprint 2/3 evidence re-checked: Sprint 2 raw hashes unchanged
  (baseline `8B5FFFBE...`, treatment `149AA28A...`); Sprint 3 established
  that tools-disabled variants hang in the global profile.
- Auth material exists in the global data dir (`auth.json` present;
  contents never inspected). Secrets were not copied into the repository.

## 2. Isolated profile configuration

Repository-local profile at `evidence/phase1.4/metadata/isolated-profile/`:

- `xdg-config/opencode/opencode.json`: `mcp: {}`, `plugin: []`, agents
  `evaltext` (all tools false), plus two diagnostic single-variable
  variants added during hang diagnosis: `evalplain` (unrestricted) and
  `evalperm` (permission deny-all).
- `work/` empty probe workdir (no project skills or agents).
- `run_probe.py`: bounded-timeout (150 s) probe runner; refuses overwrite;
  preserves partial stdout on timeout; see its docstring for the exact
  protocol. Exact env/CLI template is documented in the profile README.
- Isolation variable (verified, not assumed): child-process env
  `XDG_CONFIG_HOME=<profile>/xdg-config` redirects the resolved config
  path (`debug paths` line 10 of Probe C capture) and yields
  `plugins: none` (`debug info`). `OPENCODE_CONFIG_DIR`/`OPENCODE_CONFIG`
  are removed in the child env. The global data dir is intentionally
  inherited (auth/session store); no global config file is modified.
- Model requested in all probes: `opencode/muse-ember-1.1-free`
  (provider `opencode`), unchanged across probes. Model identity in
  event streams: NOT VERIFIED (no model-ID field found; see Sprint 3).

## 3. Probe results

Probe C (runtime configuration inspection), seq 1 - COMPLETED:
- Resolved config path is the isolated profile path; `plugins: none`.
- Agent `evaltext` resolves with every listed tool false
  (bash/read/glob/grep/edit/write/task/webfetch/todowrite/websearch/skill).
- Zero mentions of robloxstudio/blender MCP tooling in the capture.
- Caveat: the resolved permission list still begins with allow-* and
  contains inherited global skill-path patterns. Configuration parsing
  is therefore documented separately from runtime enforcement below
  (STATICALLY REVIEWED parsing; enforcement NOT VERIFIED).

Probe A (minimal execution), agent `evaltext`:
- seq 1: TIMEOUT at 150 s, 0 bytes / 0 events captured.
- seq 2 (fresh session): TIMEOUT at 150 s, 0 bytes / 0 events.
- Controls in the same isolated profile: default agent and `evalplain`
  completed instantly ("DONE", 0 tool_use; ~34-36k input tokens vs
  ~148k in the global profile from Sprint 2).

Probe B (tool availability challenge), agent `evaltext`, seq 1:
- Prompt explicitly requested shell, file read, Roblox studio listing,
  and web fetch. TIMEOUT at 150 s, 0 bytes / 0 events. seq 2 was not run:
  no documented variable had changed and identical timeouts already
  reproduce the failure. A timeout is NOT successful isolation.

Hang diagnosis (one documented variable at a time):
- Log evidence (global OpenCode log, timestamps UTC): evaltext and
  evalperm streams start (`agent=evaltext|evalperm mode=primary`,
  `modelID=muse-ember-1.1-free`), then within ~1 s return
  `AI_APICallError: Free usage limit reached...`, after which the process
  hangs without further events until externally killed. Phase: provider
  streaming, before any tool dispatch. Debug commands complete in 1-2 s,
  so initialization/config parsing is not the hang phase.
- Discriminating controls: unrestricted agents (default, evalplain)
  succeed minutes apart in the same profile; Sprint 3 showed the same
  split in the global profile across five restrictive attempts.
- VERIFIED: restrictive configurations consistently receive the
  free-limit API error at stream start in both profiles while
  unrestricted configurations succeed. NOT VERIFIED: why the provider
  rejects restrictive request shapes, and why the client retries/hangs
  instead of exiting. Full record:
  `evidence/phase1.4/logs/sprint4-hang-diagnosis.log`.

## 4. Comparability gate decision

| # | Requirement | Result |
| --- | --- | --- |
| 1 | Isolated profile starts reliably | PASS for config/debug and unrestricted runs; FAIL for restrictive agents (hang) |
| 2 | Minimal execution completes | FAIL under evaltext/evalperm (Probe A timeouts); PASS only for unrestricted controls |
| 3 | Tool challenge proves tools unavailable | FAIL (Probe B timeout before dispatch; no enforcement evidence) |
| 4 | Runtime evidence supports isolation claim | PARTIAL: parsing isolated (paths/plugins/tools map), enforcement unverified |
| 5 | No inherited integrations detected | PARTIAL: plugins none, MCP empty in config; but home skill dirs still scanned (duplicate-skill warnings) and global permission patterns persist in resolved agent output |
| 6 | Reproducible across 2 fresh sessions | FAIL for isolation (both sessions timeout identically); controls reproducible |
| 7 | No global config / historical evidence modified | PASS (hashes re-verified; env override is per-process only) |

## 5. Manifest verification

`evidence/phase1.4/manifests/sprint4-preflight-manifest.tsv` (11 rows:
profile config, runner, profile README, Probe C capture, Probe A/B raw
and stderr captures - all zero-byte on timeout - and hang diagnosis log):
recomputation from disk: 0 mismatches. Manifest SHA-256
`F72DD36FF140B26062D4CBAB24F64BD7E5011824505E0A8D3B681082FAA903E4`.
Historical hashes re-verified unchanged: specification `418D9E6C...`,
catalog `BAE97360...`, answer key `33192EA7...`, Sprint 2 report
`32D8D612...`, Sprint 3 report `CCDE7E0C...`, game-systems SKILL.md
`9CAE0266...`, Sprint 2 treatment raw `149AA28A...`.

## 6. Limitations and unresolved questions

- Why restrictive request shapes receive free-limit errors is unknown
  (NOT VERIFIED); quota may be shape-, burst-, or account-state-dependent.
  Unrestricted successes minutes apart make a pure global-quota explanation
  insufficient on its own, but do not prove the shape hypothesis either.
- Client retry behaviour after streaming API errors converts a fast API
  failure into an indefinite hang; bounded external timeouts are mandatory
  for any future probe design.
- Skill discovery from home directories (`~/.claude/skills`,
  `~/.agents/skills`) persists under XDG isolation; a future profile must
  also redirect HOME/XDG_DATA_HOME or prove discovery is inert for eval
  agents. Data-dir sharing (auth/sessions) is a deliberate, documented
  compromise that Sprint 5 must revisit (e.g. ephemeral copied auth is a
  secrets-handling decision, not assumed safe).
- Model identity remains NOT VERIFIED from event streams.
- No SYS scenario was run; no treatment effect is claimed or implied.

## 7. Recommendation for Sprint 5

Do not start scoring runs until the gate passes. Sprint 5 should:
1. Obtain a provider configuration where a no-tools (or permission-denied)
   request is accepted (for example a non-free model tier, or provider
   support confirming the free-limit error is unrelated to request shape),
   recording the exact model argument and any echoed model metadata.
2. Harden the profile: redirect HOME-level discovery sources, keep the
   bounded-timeout runner with partial capture, and re-run Probes A/B/C.
3. Pass criteria for Sprint 5 entry: Probe A completes twice with zero
   tool_use; Probe B completes with denied/unavailable results and zero
   successful external executions; Probe C shows no inherited integrations.
4. Only then execute the SYS-01 text-only pair with new run IDs under the
   Sprint 2 capture protocol, and extend to SYS-02/SYS-03 if comparable.
