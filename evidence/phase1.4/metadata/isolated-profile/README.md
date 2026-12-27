# SF-EVAL-1.4 Sprint 4 isolated profile

Purpose: minimal OpenCode profile for future text-only evaluation.
Status: profile isolation partially established; tools-disabled execution
hangs (see `docs/phase1.4-sprint4-report.md`). Do not use for scored runs
until a future sprint passes the probe suite.

## Exact configuration

- Environment (child process only, set by `run_probe.py`):
  - `XDG_CONFIG_HOME=<repo>/evidence/phase1.4/metadata/isolated-profile/xdg-config`
    (verified via `opencode debug paths`: config path redirects there;
    `opencode debug info` then reports `plugins: none`).
  - `OPENCODE_CONFIG_DIR` and `OPENCODE_CONFIG` are removed from child env.
  - Data directory is intentionally NOT redirected: it remains
    `$HOME\.local\share\opencode` (auth + session store). No global
    config file is modified by any probe.
- Config file: `xdg-config/opencode/opencode.json`
  (`mcp: {}`, `plugin: []`, agents `evaltext` (tools:false),
  `evalplain` (diagnostic, unrestricted), `evalperm` (diagnostic,
  permission deny); evalplain/evalperm were added as single-variable
  diagnostic variants during hang diagnosis).
- Workdir: `work/` (empty; no project skills/agents).
- CLI template:
  `opencode run --pure --format json --agent <agent> --model opencode/muse-ember-1.1-free --dir <work> --title <id> <prompt>`
  Bounded timeout 150 s in `run_probe.py` (tree kill + partial capture).

## Known limitations (verified observations)

- Restrictive agents (evaltext/evalperm) hang at provider streaming after
  an AI_APICallError free-limit response (see hang diagnosis log).
- Skill discovery still scans home skill directories
  (`~/.claude/skills`, `~/.agents/skills`) during isolated runs
  (duplicate-skill warnings in session logs); full discovery isolation
  is NOT VERIFIED.
- Model identity in events: NOT VERIFIED (no model-ID field found).
- Unmodified user environment: no global config, skill, or historical
  evidence file is written by probes (sessions/logs go to the global
  data dir's log/session store, outputs to evidence/).
