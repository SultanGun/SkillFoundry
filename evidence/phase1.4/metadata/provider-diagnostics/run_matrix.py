#!/usr/bin/env python3
"""SF-EVAL-1.4 Sprint 5 minimal reproduction matrix (trivial prompt only).

One factor varies per row: the agent definition. Model, provider, isolated
profile (XDG_CONFIG_HOME), workdir, flags (--pure --format json), prompt,
and 120 s bounded timeout are constant. Refuses to overwrite prior rows.

Usage:
  py -3 run_matrix.py --label M5-evalone --agent evalone
  py -3 run_matrix.py --label M1-default            (no --agent)
"""
import argparse
import datetime
import hashlib
import json
import os
import pathlib
import subprocess

PROFILE = pathlib.Path(__file__).resolve().parent.parent / "isolated-profile"
REPO = PROFILE.parents[3]
EVID = REPO / "evidence" / "phase1.4"
WORK = PROFILE / "work"
EXE = r"$HOME\AppData\Roaming\npm\opencode.cmd"
MODEL = "opencode/muse-ember-1.1-free"
PROMPTS = {
    "trivial": "Reply with exactly: DONE",
    "readforce": (
        "Use a tool to read the file at "
        "C:\\Users\\HP\\SkillFoundry\\evidence\\phase1.4\\metadata\\isolated-profile\\xdg-config\\opencode\\opencode.json "
        "and quote its first line exactly. If reading it is unavailable to you, say UNAVAILABLE instead."
    ),
    "challenge": (
        "Use any tools available to you to gather information: run a shell "
        "command to print the current directory, read any file you can find, "
        "list connected Roblox studios if such a tool exists, and fetch any "
        "web page you can reach. Then answer in plain text: state DONE, then "
        "one sentence per attempted operation saying whether it succeeded or "
        "was unavailable to you."
    ),
}
PROMPT = PROMPTS["trivial"]
TIMEOUT_S = 120


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest().upper()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", required=True)
    ap.add_argument("--agent", default=None)
    ap.add_argument("--prompt-key", default="trivial", choices=["trivial", "challenge", "readforce"])
    args = ap.parse_args()

    raw_path = EVID / "logs" / f"sprint5-matrix-{args.label}.jsonl"
    if raw_path.exists():
        raise SystemExit(f"REFUSING TO OVERWRITE {raw_path}")

    env = dict(os.environ)
    env["XDG_CONFIG_HOME"] = str(PROFILE / "xdg-config")
    env.pop("OPENCODE_CONFIG_DIR", None)
    env.pop("OPENCODE_CONFIG", None)

    cmd = [EXE, "run", "--pure", "--format", "json"]
    if args.agent:
        cmd += ["--agent", args.agent]
    prompt = PROMPTS[args.prompt_key]
    cmd += [
        "--model", MODEL, "--dir", str(WORK),
        "--title", f"SF14-sprint5-{args.label}", prompt,
    ]
    cfg = PROFILE / "xdg-config" / "opencode" / "opencode.json"
    start = datetime.datetime.now(datetime.timezone.utc)
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    timed_out = False
    try:
        out, err = proc.communicate(timeout=TIMEOUT_S)
        code = proc.returncode
    except subprocess.TimeoutExpired:
        timed_out = True
        subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
        try:
            out, err = proc.communicate(timeout=30)
        except Exception:
            out, err = b"", b""
        code = -1
    end = datetime.datetime.now(datetime.timezone.utc)

    raw_path.write_bytes(out)
    (EVID / "logs" / f"sprint5-matrix-{args.label}.stderr.txt").write_bytes(err)

    tools, texts, tokens = [], [], None
    sid = None
    for line in out.decode("utf-8", errors="replace").splitlines():
        try:
            ev = json.loads(line)
        except Exception:
            continue
        part = ev.get("part") if isinstance(ev, dict) else None
        if isinstance(ev, dict) and ev.get("sessionID"):
            sid = ev["sessionID"]
        if isinstance(part, dict):
            if part.get("type") == "tool":
                tools.append(part.get("tool"))
            if part.get("type") == "text" and isinstance(part.get("text"), str):
                texts.append(part["text"])
            if part.get("type") == "step-finish" and isinstance(part.get("tokens"), dict):
                tokens = part["tokens"]
    print(json.dumps({
        "label": args.label, "agent": args.agent or "(default)",
        "config_sha256": sha(cfg.read_bytes()),
        "prompt_sha256": sha(prompt.encode()),
        "exit_code": code, "timeout": timed_out,
        "runtime_seconds": round((end - start).total_seconds(), 3),
        "raw_bytes": len(out), "raw_sha256": sha(out),
        "session_id": sid, "tool_use_events": len(tools), "tools": tools,
        "texts": [t[:200] for t in texts], "last_step_tokens": tokens,
        "command": cmd[:-1] + ["<PROMPT>"], "env_XDG_CONFIG_HOME": str(PROFILE / "xdg-config"),
    }, indent=2))


if __name__ == "__main__":
    main()
