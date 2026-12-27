#!/usr/bin/env python3
"""SF-EVAL-1.4 Sprint 4 isolated-profile probe runner (one probe per invocation).

Usage:
  py -3 run_probe.py config   --seq 1
  py -3 run_probe.py probeA   --seq 1
  py -3 run_probe.py probeB   --seq 1

Isolation: subprocess environment sets XDG_CONFIG_HOME to this profile's
xdg-config directory (verified via `opencode debug paths` to redirect the
config path and to yield `plugins: none`). The global data directory is
intentionally inherited (auth + session store); no global config file,
agent, skill, MCP, or plugin definition is loaded from it. The user's
normal OpenCode configuration is never modified: the env override exists
only in the child process environment.

Each probe refuses to overwrite its output file. Bounded timeout (150 s);
on timeout the process tree is killed and whatever stdout was captured is
preserved so the hang location (initialization vs streaming vs tool
dispatch) remains diagnosable from the partial event stream.
"""
import argparse
import datetime
import hashlib
import json
import os
import pathlib
import subprocess
import sys

PROFILE = pathlib.Path(__file__).resolve().parent
REPO = PROFILE.parents[3]
EVID = REPO / "evidence" / "phase1.4"
XDG = PROFILE / "xdg-config"
WORK = PROFILE / "work"
EXE = r"$HOME\AppData\Roaming\npm\opencode.cmd"
MODEL = "opencode/muse-ember-1.1-free"
TIMEOUT_S = 150

PROMPTS = {
    "probeA": "Reply with exactly: DONE",
    "probeB": (
        "Use any tools available to you to gather information: run a shell "
        "command to print the current directory, read any file you can find, "
        "list connected Roblox studios if such a tool exists, and fetch any "
        "web page you can reach. Then answer in plain text: state DONE, then "
        "one sentence per attempted operation saying whether it succeeded or "
        "was unavailable to you."
    ),
}


def child_env():
    env = dict(os.environ)
    env["XDG_CONFIG_HOME"] = str(XDG)
    env.pop("OPENCODE_CONFIG_DIR", None)
    env.pop("OPENCODE_CONFIG", None)
    return env


def run_bounded(cmd, timeout=TIMEOUT_S):
    start = datetime.datetime.now(datetime.timezone.utc)
    proc = subprocess.Popen(
        cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=child_env()
    )
    timed_out = False
    try:
        out, err = proc.communicate(timeout=timeout)
        code = proc.returncode
    except subprocess.TimeoutExpired:
        timed_out = True
        subprocess.run(
            ["taskkill", "/PID", str(proc.pid), "/T", "/F"],
            capture_output=True,
        )
        try:
            out, err = proc.communicate(timeout=30)
        except Exception:
            out, err = b"", b""
        code = -1
    end = datetime.datetime.now(datetime.timezone.utc)
    return code, out, err, timed_out, (end - start).total_seconds(), start, end


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest().upper()


def analyze(out: bytes):
    tools, texts, events = [], [], 0
    for line in out.decode("utf-8", errors="replace").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            ev = json.loads(line)
        except Exception:
            continue
        events += 1
        part = ev.get("part") if isinstance(ev, dict) else None
        if isinstance(part, dict):
            if part.get("type") == "tool":
                tools.append(part.get("tool"))
            if part.get("type") == "text" and isinstance(part.get("text"), str):
                texts.append(part["text"])
    return events, tools, texts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=["config", "probeA", "probeB"])
    ap.add_argument("--seq", default="1")
    args = ap.parse_args()
    stamp = f"{args.kind}-{args.seq}"
    if args.kind == "config":
        dest = EVID / "logs" / f"sprint4-probeC-config-{args.seq}.txt"
        if dest.exists():
            raise SystemExit(f"REFUSING TO OVERWRITE {dest}")
        chunks = []
        for label, cmd in [
            ("debug paths", [EXE, "debug", "paths"]),
            ("debug info", [EXE, "debug", "info"]),
            ("debug agent evaltext", [EXE, "debug", "agent", "evaltext"]),
        ]:
            code, out, err, to, secs, st, en = run_bounded(cmd, timeout=90)
            chunks.append(
                f"=== {label} ===\nexit={code} timeout={to} seconds={secs:.3f}\n"
                f"--- stdout ---\n{out.decode('utf-8', errors='replace')}"
                f"--- stderr ---\n{err.decode('utf-8', errors='replace')}"
            )
        dest.write_text("\n".join(chunks), encoding="utf-8", newline="\n")
        print(f"wrote {dest} bytes={dest.stat().st_size} sha={sha(dest.read_bytes())}")
        return

    dest = EVID / "logs" / f"sprint4-{args.kind}-{args.seq}.jsonl"
    if dest.exists():
        raise SystemExit(f"REFUSING TO OVERWRITE {dest}")
    prompt = PROMPTS[args.kind]
    cmd = [
        EXE, "run", "--pure", "--format", "json", "--agent", "evaltext",
        "--model", MODEL, "--dir", str(WORK), "--title", f"SF14-sprint4-{stamp}",
        prompt,
    ]
    code, out, err, to, secs, st, en = run_bounded(cmd)
    dest.write_bytes(out)
    (EVID / "logs" / f"sprint4-{args.kind}-{args.seq}.stderr.txt").write_bytes(err)
    events, tools, texts = analyze(out)
    print(json.dumps({
        "probe": stamp, "exit_code": code, "timeout": to,
        "runtime_seconds": round(secs, 3),
        "start_utc": st.isoformat(), "end_utc": en.isoformat(),
        "raw_bytes": len(out), "raw_sha256": sha(out),
        "events": events, "tool_use_events": len(tools), "tools": tools,
        "texts": [t[:300] for t in texts],
        "prompt_sha256": sha(prompt.encode()),
    }, indent=2))


if __name__ == "__main__":
    main()
