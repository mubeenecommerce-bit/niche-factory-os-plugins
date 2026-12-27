"""Portable Global Installer for Video Editor Studio -> Antigravity Plugins + FFmpeg Lock."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

SOURCE_DIR = Path(__file__).resolve().parent
PLUGIN_TARGET = Path.home() / ".gemini" / "config" / "plugins" / "video-editor-studio"

COPY_ITEMS = [
    "plugin.json",
    "mcp_config.json",
    "requirements.txt",
    ".env",
    "studio_gui.py",
    "OPEN_VIDEO_EDITOR.bat",
    "INSTALL_SYSTEM.bat",
    "install_to_antigravity.py",
    "README_ROMAN_URDU_GUIDE.md",
    "COMMANDS.txt",
    "rules",
    "skills",
    "agents",
    "channel_systems",
    "gui",
    "scripts",
]


def _sync_tree() -> None:
    # Preserve user's append-only editing_lessons.md across re-installs!
    lessons_rel = Path("skills") / "video-editor-os" / "references" / "editing_lessons.md"
    existing_lessons = ""
    target_lessons = PLUGIN_TARGET / lessons_rel
    if target_lessons.is_file():
        existing_lessons = target_lessons.read_text(encoding="utf-8")

    PLUGIN_TARGET.mkdir(parents=True, exist_ok=True)
    for item in COPY_ITEMS:
        src = SOURCE_DIR / item
        dst = PLUGIN_TARGET / item
        if not src.exists():
            continue
        if src.is_dir():
            if dst.exists():
                shutil.rmtree(dst)
            shutil.copytree(src, dst)
        else:
            shutil.copy2(src, dst)
        print(f"[SYNC] {item} -> {dst}")

    if existing_lessons and target_lessons.is_file():
        cur_src = target_lessons.read_text(encoding="utf-8")
        # Merge any newly learned lines without dropping existing ones
        extra_lines = [ln for ln in existing_lessons.splitlines() if ln.strip() and ln not in cur_src]
        if extra_lines:
            target_lessons.write_text(cur_src.rstrip() + "\n" + "\n".join(extra_lines) + "\n", encoding="utf-8")

    mcp_cfg = PLUGIN_TARGET / "mcp_config.json"
    if mcp_cfg.is_file():
        cfg = json.loads(mcp_cfg.read_text(encoding="utf-8"))
        if "mcpServers" in cfg and "ve" in cfg["mcpServers"]:
            cfg["mcpServers"]["ve"]["command"] = sys.executable
            mcp_cfg.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
            print(f"[LOCK] MCP Python -> {sys.executable}")

    sys.path.insert(0, str(PLUGIN_TARGET / "scripts"))
    import channel_registry as reg  # noqa: E402
    import media_tools as mt  # noqa: E402
    import sfx_generator as sfx_gen  # noqa: E402

    ff = mt.find_ffmpeg()
    fp = mt.find_ffprobe()
    for env_path in (SOURCE_DIR / ".env", PLUGIN_TARGET / ".env"):
        txt = env_path.read_text(encoding="utf-8")
        lines = [ln for ln in txt.splitlines() if not ln.startswith(("FFMPEG_PATH=", "FFPROBE_PATH="))]
        if Path(ff).is_file():
            lines.append(f"FFMPEG_PATH={ff}")
        if Path(fp).is_file():
            lines.append(f"FFPROBE_PATH={fp}")
        env_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    ec = reg.load_editor_config()
    for k in ("local_output_dir", "slow_english_music_dir", "faceless_music_dir", "sfx_dir"):
        Path(ec[k]).mkdir(parents=True, exist_ok=True)
    sfx_gen.ensure_builtin_sfx(ec["sfx_dir"])
    sfx_gen.ensure_builtin_bgm_fallbacks(ec["sfx_dir"])
    print(f"[SFX+BGM] Built-in clean WAV SFX + Ambient BGM fallbacks initialized in {ec['sfx_dir']}")


def main() -> None:
    print("=" * 68)
    print("  VIDEO EDITOR STUDIO v1.0 — GLOBAL ANTIGRAVITY INSTALLER")
    print("=" * 68)
    _sync_tree()
    print("\n[CHECK] Running readiness check...")
    subprocess.run([sys.executable, str(PLUGIN_TARGET / "scripts" / "check_setup.py")], check=True)
    print("\n[DONE] Installed globally at:", PLUGIN_TARGET)


if __name__ == "__main__":
    main()
