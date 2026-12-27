#!/usr/bin/env python3
"""SF-EVAL-1.4 Sprint 5.1 discovery isolation experiments (debug skill only, no model calls).

Variants (one factor at a time):
  D1 cwd=isolated-profile/work (inside C:\\Users\\HP tree), XDG_CONFIG_HOME=isolated profile
  D2 cwd=C:\\Temp\\sf51-work (outside home tree),           XDG_CONFIG_HOME=isolated profile
  D3 cwd=C:\\Temp\\sf51-work, XDG_CONFIG_HOME + fake HOME/USERPROFILE/XDG_DATA_HOME
  D4 cwd=C:\\Temp\\sf51-work, no env changes (global profile control)

Each run: `opencode debug paths` + `opencode debug skill` in that cwd/env.
Refuses to overwrite prior outputs. Prints counts only; raw saved to logs/.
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
OUTSIDE = pathlib.Path(r"C:\Temp\sf51-work")


def run(label, cwd, env_extra):
    dest = OUT / f"sprint5.1-discovery-{label}.txt"
    if dest.exists():
        raise SystemExit(f"REFUSING TO OVERWRITE {dest}")
    env = dict(os.environ)
    env.pop("OPENCODE_CONFIG_DIR", None)
    env.pop("OPENCODE_CONFIG", None)
    env.update(env_extra)
    chunks = [f"variant={label} cwd={cwd} env_extra={env_extra}"]
    for cmdlabel, cmd in [("debug paths", [EXE, "debug", "paths"]), ("debug skill", [EXE, "debug", "skill"])]:
        p = subprocess.run(cmd, capture_output=True, timeout=120, env=env, cwd=str(cwd))
        text = p.stdout.decode("utf-8", errors="replace")
        chunks.append(f"=== {cmdlabel} exit={p.returncode} bytes={len(p.stdout)} ===")
        chunks.append(text[:400000])
        if cmdlabel == "debug skill":
            chunks.append(
                f"COUNTS name_occurrences={text.count(chr(34)+'name'+chr(34))} "
                f"roblox_game_systems_mentions={text.count('roblox-game-systems')} "
                f"claude_path_mentions={text.count('.claude')} "
                f"agents_path_mentions={text.count('.agents')} "
                f"config_skills_mentions={text.count('opencode\\\\skills') + text.count('opencode/skills')}"
            )
    dest.write_text("\n".join(chunks), encoding="utf-8", newline="\n")
    counts = [l for l in dest.read_text(encoding="utf-8").splitlines() if "COUNTS" in l]
    print(label, dest.stat().st_size, hashlib.sha256(dest.read_bytes()).hexdigest().upper()[:16], counts)


run("D1-inside-xdg", PROFILE / "work", {"XDG_CONFIG_HOME": str(PROFILE / "xdg-config")})
run("D2-outside-xdg", OUTSIDE, {"XDG_CONFIG_HOME": str(PROFILE / "xdg-config")})
run("D3-outside-fullfake", OUTSIDE, {
    "XDG_CONFIG_HOME": str(PROFILE / "xdg-config"),
    "XDG_DATA_HOME": str(PROFILE / "xdg-data"),
    "HOME": str(FAKEHOME),
    "USERPROFILE": str(FAKEHOME),
})
run("D4-outside-global", OUTSIDE, {})
