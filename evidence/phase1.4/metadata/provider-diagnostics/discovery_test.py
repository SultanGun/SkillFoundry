#!/usr/bin/env python3
"""SF-EVAL-1.4 Sprint 5 skill-discovery isolation test (local debug only, no model call).

Runs `opencode debug paths` and `opencode debug skill` under env variants and
records resolved paths + discovered-skill counts. Raw outputs are preserved
under evidence/phase1.4/logs/sprint5-discovery-<variant>.txt.
"""
import os
import pathlib
import subprocess
import hashlib

REPO = pathlib.Path(r"$HOME\SkillFoundry")
PROFILE = REPO / "evidence" / "phase1.4" / "metadata" / "isolated-profile"
OUT = REPO / "evidence" / "phase1.4" / "logs"
EXE = r"$HOME\AppData\Roaming\npm\opencode.cmd"
FAKEHOME = pathlib.Path(r"$HOME\AppData\Local\Temp\opencode\sf14-fakehome")


def run(env_extra, label):
    env = dict(os.environ)
    env.pop("OPENCODE_CONFIG_DIR", None)
    env.update(env_extra)
    chunks = [f"variant={label} env_extra={env_extra}"]
    for cmdlabel, cmd in [("debug paths", [EXE, "debug", "paths"]), ("debug skill", [EXE, "debug", "skill"])]:
        p = subprocess.run(cmd, capture_output=True, timeout=120, env=env)
        text = p.stdout.decode("utf-8", errors="replace")
        chunks.append(f"=== {cmdlabel} exit={p.returncode} bytes={len(p.stdout)} ===")
        chunks.append(text[:200000])
        if cmdlabel == "debug skill":
            chunks.append(
                f"COUNTS name_occurrences={text.count(chr(34) + 'name' + chr(34))} "
                f"roblox_game_systems_mentions={text.count('roblox-game-systems')} "
                f"claude_skills_path_mentions={text.count('.claude')} "
                f"agents_skills_path_mentions={text.count('.agents')}"
            )
    dest = OUT / f"sprint5-discovery-{label}.txt"
    dest.write_text("\n".join(chunks), encoding="utf-8", newline="\n")
    print(label, "wrote", dest.name, dest.stat().st_size,
          hashlib.sha256(dest.read_bytes()).hexdigest().upper()[:16])


FAKEHOME.mkdir(parents=True, exist_ok=True)
(PROFILE / "xdg-data").mkdir(parents=True, exist_ok=True)
run({"XDG_CONFIG_HOME": str(PROFILE / "xdg-config")}, "iso-xdg-only")
run({
    "XDG_CONFIG_HOME": str(PROFILE / "xdg-config"),
    "XDG_DATA_HOME": str(PROFILE / "xdg-data"),
    "HOME": str(FAKEHOME),
    "USERPROFILE": str(FAKEHOME),
}, "iso-home-full")
