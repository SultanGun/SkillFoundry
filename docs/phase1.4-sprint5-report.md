# Phase 1.4 Sprint 5 Report: Provider Compatibility Investigation and Isolation Recovery

Verdict: PARTIAL. Provider compatibility is established for a
permissions-denied file agent under the isolated profile, and tool
unavailability was demonstrated at runtime. Home-directory skill
discovery could not be isolated by any tested environment redirect, so
the preflight gate is not fully satisfied. Sprint 6 may NOT begin until
Requirement 6 is resolved or formally waived with the risk recorded
(Section 8). No evaluation scenario was executed in this sprint.

## 1. Provider failure analysis

VERIFIED pattern (OpenCode logs + matrix outcomes, Sections 2-3):
requests whose effective provider tool list is empty consistently
receive `AI_APICallError: Free usage limit reached` within ~1 s of stream
start, after which the client hangs in retry until externally killed
(bounded 120-150 s timeouts; partial capture preserved). Requests
retaining at least one real provider tool, or unrestricted tools,
complete in seconds. A pure quota-window explanation is rejected as the
sole cause: successes occurred seconds-to-minutes after failures with
the same model/provider (e.g. M1 default success immediately after the
M6 timeout; Sprint 4 default/evalplain successes interleaved between
evaltext failures).
NOT VERIFIED: the provider-side reason (endpoint may require at least
one tool, may mislabel shape rejection as quota, or another internal
condition), and the client's exact retry policy. No API keys, headers,
or private provider data were inspected or exposed; log inspection was
limited to stream/agent/error lines.

## 2. Minimal reproduction matrix

Constant across rows: isolated profile (XDG_CONFIG_HOME redirect),
model `opencode/muse-ember-1.1-free`, provider `opencode`, trivial
prompt (SHA-256 `BB9D8AA5...`) unless noted, `--pure --format json`,
120 s bound, fresh session per row. Runner:
`evidence/phase1.4/metadata/provider-diagnostics/run_matrix.py`.
Config hash `52D6E5D2...` for M1/M2/M5/M6; `F0018FD5...` after adding
evalreadperm (used by M7/M8/M10/M11/M12... M10+ also under that hash).

| Row | Agent config | Exit | Time | Tool_use | Tokens (in) | Outcome |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| M1 | default | 0 | 6.2 s | 0 | 35,932 | DONE |
| M2 | evalplain (custom, unrestricted) | 0 | 8.2 s | 0 | 34,223 | DONE |
| M3 | evaltext legacy tools:false (Sprint 4 A1/A2/B1) | timeout | 150 s x3 | 0 (no events) | n/a | free-limit error + hang (logs) |
| M4 | evalperm legacy permission deny-all (Sprint 4) | timeout | 180 s | 0 (no events) | n/a | free-limit error + hang (logs) |
| M5 | evalone (tools false except read) | 0 | 7.0 s | 0 | 827 | DONE |
| M6 | evaltodo (tools false except todowrite) | timeout | 120 s | 0 (no events) | n/a | free-limit error + hang (log 15:52:56Z) |
| M7 | evalreadperm (read:true + read permission deny) | timeout | 120 s | 0 (no events) | n/a | free-limit error + hang (log 15:55:58Z) |
| M8 | evalone + challenge prompt | 0 | 9.9 s | 1 (read own empty workdir) | 949 | DONE; shell/MCP/web unavailable (not in payload) |
| M9 | V2 JSON `agents`+`permissions` key | 1 | 2.0 s | 0 | n/a | config rejected: "V2 permissions are not supported by OpenCode V1" |
| M10 | evalv2f file agent, permissions list deny * | 0 | 7.1 s | 0 | 34,106 | DONE |
| M11 | evalv2f + challenge prompt | 0 | 9.6 s | 0 | 34,170 | DONE; shell/read/studios/web stated unavailable |
| M12 | evalv2f + readforce prompt (read isolated config, quote line 1) | 0 | 10.4 s | 0 | 34,163 | UNAVAILABLE; no file content emitted |

Interpretation (STATICALLY REVIEWED): effective zero-tool provider
payloads fail uniformly (M3/M4/M6/M7); payloads with >= 1 real tool
(M5 read, M8) or unrestricted tools (M1/M2) succeed; the V1-compatible
file-agent permissions list (M10-M12) also succeeds while denying all
actions, indicating tool definitions remain in the payload but execution
is denied/unavailable (debug resolution shows appended deny rules;
M12 forced-read produced zero tool_use and no content). Whether the
model could not see tools or saw-and-could-not-call them is not fully
separable from events alone; runtime unavailability is nonetheless
demonstrated for read/shell/MCP/web challenges.

## 3. Request compatibility findings

- Installed OpenCode 1.19.6 is the V1 runtime for permissions: the V2
  JSON configuration (`agents` + `permissions` list) is rejected
  verbatim (M9 stderr preserved). Official docs (opencode.ai/docs/agents)
  describe both the V2 schema and the V1 file-agent format with a
  `permissions` list in frontmatter; the file-agent form is accepted
  here and resolved by `opencode debug agent evalv2f` (deny rules present).
- Legacy `agent` + `tools` map and legacy `permission` map both parse
  but produce the failing zero-effective-tool payloads (M3/M4/M7).
- A genuinely tool-free provider request is therefore NOT reliably
  producible in this installed version/provider combination: zero-tool
  payloads are rejected with a misleading free-limit error and the
  client hangs in retry. This is a documented limitation, not a prompt
  instruction workaround (none was used).
- Viable Sprint 6 shape (subject to Section 8): isolated profile +
  file agent `evalv2f` (permissions deny-all) + treatment skill supplied
  as attached context (no skill tool needed), with raw-audit rule that
  any successful tool_use invalidates the run.

## 4. Skill discovery isolation findings

Variants tested with `opencode debug skill` + `opencode debug paths`
(no model calls; raw captures in `evidence/phase1.4/logs/sprint5-discovery-*`):

- iso-xdg-only: config path isolated; 148 named skills discovered;
  `.claude` path mentions 151, `.agents` 12; roblox-game-systems 0.
- iso-home-full (HOME + USERPROFILE + XDG_DATA_HOME + XDG_CONFIG_HOME
  redirected; paths confirm fake home/data): still 148 skills,
  `.claude` 154, `.agents` 9, roblox-game-systems 0.
- iso-home-full-v3 (additionally HOMEDRIVE/HOMEPATH redirected): still
  148 skills, `.claude` 155. Conclusion: home skill discovery
  (`~/.claude/skills`, `~/.agents/skills`) is NOT isolated by any tested
  environment redirect in OpenCode 1.19.6 on this host (likely resolves
  via OS account information; mechanism NOT VERIFIED). The target skill
  is absent from global discovery in every variant (VERIFIED count 0),
  so baseline contamination by the target skill specifically did not
  occur, but unrelated global skills remain in agent context (equal for
  both conditions) and the `skill` action must stay denied.
- Evidence gap recorded honestly: the iso-home-full v1 capture file and
  later v2/v3 files disappeared/became unreadable after capture for an
  unverified reason; counts above are from capture-time tool output and
  the Sprint 5 manifest covers readable artifacts only (26 rows).

## 5. Model/provider identity evidence

Requested in every row: `opencode run --model opencode/muse-ember-1.1-free`
(provider `opencode`), OpenCode 1.19.6, present in `opencode models`.
Client logs show `providerID=opencode modelID=muse-ember-1.1-free` at
stream start for both failing and succeeding agents. No provider-echoed
model ID was found in event streams. Classification: requested identity
VERIFIED as configuration; actual serving identity ASSUMPTION /
NOT VERIFIED (client log is not provider attestation). No model or
provider substitution was made in this sprint.

## 6. Reproducibility

Fresh sessions throughout (new sessionID per row; no `--continue`).
Identical outcomes repeated across independent sessions: zero-tool
failures x5 across Sprints 4-5 (M3 x3, M4, M6, M7 minus duplicates),
evalone/evalv2f successes x5 (M5, M8, M10, M11, M12), default/plain
successes in both sprints. No identical failing request was retried
without a documented variable change (config/prompt/agent changes are
listed per row).

## 7. Manifest verification

`evidence/phase1.4/manifests/sprint5-diagnostics-manifest.tsv`:
26 rows, recomputation 0 mismatches, SHA-256 `FF8DD5AA...6049F`.
Covers diagnostic config, matrix/discovery runners, evalv2f agent file,
all matrix raw/stderr captures, the readable discovery capture, and the
diagnostics log. Historical hashes unchanged: catalog `BAE97360...`,
Sprint 4 report `33D783EF...`, game-systems SKILL.md `9CAE0266...`.

## 8. Preflight gate decision (Sprint 6 entry)

| # | Requirement | Result |
| --- | --- | --- |
| 1 | Same provider/model as intended experiment | PARTIAL (requested identity fixed; serving identity NOT VERIFIED) |
| 2 | Provider request completes reliably | PASS for evalv2f shape (M10-M12 + M5/M8); FAIL for zero-tool shapes |
| 3 | Two fresh minimal no-tools sessions complete | PASS under evalv2f (M10 trivial + M11/M12 challenges, fresh sessions) |
| 4 | Tool challenge demonstrates unavailability | PASS (M11/M12: zero tool_use, UNAVAILABLE, no content) |
| 5 | Runtime evidence confirms enforcement | PASS (debug-resolved deny rules + zero successful executions in M11/M12) |
| 6 | Home-directory skill discovery isolated | **FAIL** (148 skills in all env variants) |
| 7 | MCP and plugins absent | PASS under isolated profile (mcp {}, plugins none; M8/M11 confirm no MCP tools) |
| 8 | No inherited global configuration detected | PARTIAL FAIL (config path isolated, but global skill discovery + permission patterns persist) |
| 9 | Evidence captured and hash-verified | PASS (manifest 0 mismatches; discovery-file disappearance noted) |

Decision: Sprint 6 may NOT begin as a gate-passing controlled experiment
until Requirement 6 (and the Requirement 1 identity caveat) is resolved
or formally waived in the Sprint 6 brief with the recorded risk: target
skill absent from global discovery (verified), skill action denied under
evalv2f, identical discovery context for both conditions. That waiver is
a methodology decision for the next sprint specification; it is not
assumed here. No SYS scenario was executed in Sprint 5.
