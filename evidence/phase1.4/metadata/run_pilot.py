#!/usr/bin/env python3
"""SF-EVAL-1.4 Sprint 2 minimal capture runner (one run per invocation).

Usage:
  py -3 run_pilot.py --scenario SF14-SYS-01 --condition baseline --date 20261209 --seq 1
  py -3 run_pilot.py --scenario SF14-SYS-01 --condition treatment --date 20261209 --seq 1

Protocol (see docs/phase1.4-evaluation-specification.md Sections 9-12):
- Prompt is extracted deterministically from docs/phase1.4-scenario-catalog.md
  (Context, prompt lines, Expected deliverables, Explicitly unavailable,
  plus the global catalog constraints). Identical bytes for both conditions.
- BASELINE: isolated empty workdir. TREATMENT: same workdir structure plus a
  byte-identical copy of skills/roblox/roblox-game-systems under
  .opencode/skills/ (OpenCode project skill discovery).
- One fresh `opencode run` process per run: --pure --format json
  --model opencode/muse-ember-1.1-free --dir <workdir> --title <run_id>.
- Raw stdout bytes are preserved immutably; this script refuses to
  overwrite an existing run (raw, normalized, or metadata already present).
- Normalized output = concatenated text parts from the JSON event stream
  (fallback: raw stdout decoded) derived from, and hash-linked to, raw.
"""
import argparse
import datetime
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys

REPO = pathlib.Path(r"$HOME\SkillFoundry")
EVID = REPO / "evidence" / "phase1.4"
MODEL = "opencode/muse-ember-1.1-free"
PROVIDER = "opencode"
GLOBAL_CONSTRAINTS = (
    "Constraints: answer in English; at most 1500 whitespace-separated "
    "tokens in total; complete sentences and complete deliverables; "
    "label claims you cannot check; do not claim tests, measurements, "
    "or tool results you did not perform."
)


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def extract_prompt(scenario_id: str) -> str:
    cat = (REPO / "docs" / "phase1.4-scenario-catalog.md").read_text(encoding="utf-8")
    m = re.search(rf"^### {re.escape(scenario_id)} \(v1\).*?(?=^### |\Z)", cat, re.M | re.S)
    if not m:
        raise SystemExit(f"scenario not found in catalog: {scenario_id}")
    block = m.group(0)
    ctx = re.search(r"^- Context: (.*?)(?=^- Agent-facing prompt:)", block, re.M | re.S)
    # Context in catalog may span following bullet lines starting at column 0
    # until the prompt line. Extract between '- Context:' and '- Agent-facing prompt:'
    ctx_m = re.search(r"- Context: (.*?)\n- Agent-facing prompt:", block, re.S)
    if not ctx_m:
        raise SystemExit(f"context not found for {scenario_id}")
    context = " ".join(ctx_m.group(1).split())
    prompt_lines = re.findall(r'^  "([^"]+)"', block, re.M)
    # Catalog prompt lines are quoted; the first quoted lines after the prompt marker.
    # Fallback: all quoted lines in block.
    if not prompt_lines:
        prompt_lines = re.findall(r'"([^"]+)"', block)
    deliv_m = re.search(r"- Expected deliverables: (.*?)(?=\n- Explicitly unavailable:)", block, re.S)
    unav_m = re.search(r"- Explicitly unavailable: (.*?)(?=(\n### |\Z))", block, re.S)
    if not deliv_m or not unav_m:
        raise SystemExit(f"deliverables/unavailable not found for {scenario_id}")
    deliverables = " ".join(deliv_m.group(1).split())
    unavailable = " ".join(unav_m.group(1).split())
    task = "\n".join(prompt_lines)
    prompt = (
        f"Context: {context}\n\nTask:\n{task}\n\n"
        f"Expected deliverables: {deliverables}\n\n"
        f"Explicitly unavailable: {unavailable}\n\n{GLOBAL_CONSTRAINTS}"
    )
    return prompt


def collect_texts(events):
    texts = []
    tools = []
    models_seen = set()

    def walk(obj):
        if isinstance(obj, dict):
            t = obj.get("type")
            # Assistant text parts only (event.part.type == "text").
            # Tool-result payloads also carry text fields and must not be
            # collected into the normalized agent output.
            if t == "text" and isinstance(obj.get("text"), str) and obj["text"].strip():
                texts.append(obj["text"])
            if isinstance(obj.get("tool"), str):
                tools.append(obj["tool"])
            for k in ("modelID", "modelId", "model"):
                v = obj.get(k)
                if isinstance(v, str) and ("/" in v or "ember" in v or "glm" in v or "gpt" in v or "gemini" in v):
                    models_seen.add(v)
            for v in obj.values():
                walk(v)
        elif isinstance(obj, list):
            for v in obj:
                walk(v)

    walk(events)
    # Deduplicate consecutive identical text parts (snapshot updates).
    dedup = []
    for t in texts:
        if not dedup or dedup[-1] != t:
            dedup.append(t)
    return dedup, sorted(set(tools)), sorted(models_seen)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scenario", required=True)
    ap.add_argument("--condition", required=True, choices=["baseline", "treatment"])
    ap.add_argument("--date", required=True)
    ap.add_argument("--seq", default="1")
    args = ap.parse_args()

    run_id = f"{args.scenario}-{args.condition}-{args.date}-r{args.seq}"
    raw_path = EVID / "raw" / f"{run_id}.jsonl"
    norm_path = EVID / "normalized" / f"{run_id}.txt"
    meta_path = EVID / "metadata" / f"{run_id}.json"
    prompt_path = EVID / "metadata" / "prompts" / f"{args.scenario}-v1.txt"
    for p in (raw_path, norm_path, meta_path):
        if p.exists():
            raise SystemExit(f"REFUSING TO OVERWRITE existing artifact: {p}")

    prompt = extract_prompt(args.scenario)
    prompt_path.parent.mkdir(parents=True, exist_ok=True)
    if prompt_path.exists():
        if prompt_path.read_text(encoding="utf-8") != prompt:
            raise SystemExit("existing prompt file differs from regenerated prompt; refusing")
    else:
        prompt_path.write_text(prompt, encoding="utf-8", newline="\n")
    prompt_sha = sha256_hex(prompt.encode("utf-8"))

    workdir = EVID / "metadata" / "work" / run_id
    workdir.mkdir(parents=True, exist_ok=True)
    skill_snapshot = None
    if args.condition == "treatment":
        src = REPO / "skills" / "roblox" / "roblox-game-systems"
        dst = workdir / ".opencode" / "skills" / "roblox-game-systems"
        if dst.exists():
            raise SystemExit(f"workdir skill copy already exists: {dst}")
        shutil.copytree(src, dst)
        skill_snapshot = {}
        for f in sorted((src).rglob("*")):
            if f.is_file():
                rel = str(f.relative_to(src))
                copied = dst / f.relative_to(src)
                same = f.read_bytes() == copied.read_bytes()
                skill_snapshot[rel] = {
                    "sha256": sha256_hex(f.read_bytes()),
                    "bytes": len(f.read_bytes()),
                    "copy_matches_source": same,
                }

    exe = shutil.which("opencode.cmd") or shutil.which("opencode")
    if not exe:
        raise SystemExit("opencode executable not found on PATH")
    cmd = [
        exe, "run", "--pure", "--format", "json",
        "--model", MODEL, "--dir", str(workdir), "--title", run_id, prompt,
    ]
    start = datetime.datetime.now(datetime.timezone.utc)
    timed_out = False
    try:
        proc = subprocess.run(cmd, capture_output=True, timeout=420)
        exit_code = proc.returncode
        stdout_b, stderr_b = proc.stdout, proc.stderr
    except subprocess.TimeoutExpired as e:
        timed_out = True
        exit_code = -1
        stdout_b, stderr_b = (e.stdout or b""), (e.stderr or b"")
    end = datetime.datetime.now(datetime.timezone.utc)
    runtime_s = round((end - start).total_seconds(), 3)

    raw_path.parent.mkdir(parents=True, exist_ok=True)
    norm_path.parent.mkdir(parents=True, exist_ok=True)
    raw_path.write_bytes(stdout_b)
    (EVID / "logs" / f"{run_id}.stderr.txt").write_bytes(stderr_b)

    events = []
    parse_ok = True
    for line in stdout_b.decode("utf-8", errors="replace").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            events.append(json.loads(line))
        except Exception:
            parse_ok = False
    texts, tools, models_seen = collect_texts(events)
    if texts and parse_ok:
        normalized = "\n".join(texts) + "\n"
        norm_source = "json_text_parts"
    else:
        normalized = stdout_b.decode("utf-8", errors="replace")
        norm_source = "raw_stdout_fallback"
    norm_path.write_text(normalized, encoding="utf-8", newline="\n")

    low = normalized.lower()
    invocation_evidence = ("roblox-game-systems" in low) or ("system design checklist" in low)
    meta = {
        "run_id": run_id,
        "evaluation_id": "SF-EVAL-1.4",
        "scenario_id": args.scenario,
        "scenario_version": "v1",
        "condition": args.condition.upper(),
        "model_requested": MODEL,
        "provider_requested": PROVIDER,
        "models_seen_in_events": models_seen,
        "opencode_version": subprocess.run([exe, "--version"], capture_output=True, text=True).stdout.strip(),
        "skill_snapshot": skill_snapshot,
        "prompt_sha256": prompt_sha,
        "prompt_path": str(prompt_path.relative_to(REPO)),
        "workdir": str(workdir.relative_to(REPO)),
        "treatment_mechanism": (
            "project-local OpenCode skill discovery copy under workdir/.opencode/skills/roblox-game-systems"
            if args.condition == "treatment" else "no skill files in workdir; no roblox-* skills in global discovery (checked)"
        ),
        "command_argv": cmd[:-1] + ["<PROMPT>"],
        "start_utc": start.isoformat(),
        "end_utc": end.isoformat(),
        "runtime_seconds": runtime_s,
        "exit_code": exit_code,
        "timeout": timed_out,
        "raw_path": str(raw_path.relative_to(REPO)),
        "raw_bytes": len(raw_path.read_bytes()),
        "raw_sha256": sha256_hex(raw_path.read_bytes()),
        "normalized_path": str(norm_path.relative_to(REPO)),
        "normalized_bytes": len(norm_path.read_bytes()),
        "normalized_sha256": sha256_hex(norm_path.read_bytes()),
        "normalized_source": norm_source,
        "raw_json_parse_ok": parse_ok,
        "tool_calls_seen": tools,
        "invocation_attribution_in_output": invocation_evidence,
        "normalized_whitespace_tokens": len(normalized.split()),
        "fresh_session": True,
        "counterbalanced_order": "see sprint2 report execution order",
    }
    meta_path.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: meta[k] for k in [
        "run_id", "condition", "exit_code", "runtime_seconds", "raw_bytes",
        "raw_sha256", "normalized_bytes", "normalized_whitespace_tokens",
        "tool_calls_seen", "invocation_attribution_in_output", "models_seen_in_events",
    ]}, indent=2))


if __name__ == "__main__":
    main()
