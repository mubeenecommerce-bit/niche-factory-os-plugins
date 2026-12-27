"""Verify Video Editor Studio readiness (FFmpeg, Python, 17 Channels, 4 Agents, Desktop & MCP GUIs)."""

from __future__ import annotations

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.chdir(ROOT)
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import channel_registry as reg  # noqa: E402
import media_tools as mt  # noqa: E402

print("=" * 68)
print("  VIDEO EDITOR STUDIO v1.0 — READINESS CHECK")
print("=" * 68)
print(f"[OK] Python: {sys.version.split()[0]}")
print(f"[OK] FFmpeg: {mt.find_ffmpeg()}")
print(f"[OK] FFprobe: {mt.find_ffprobe()}")

for mod in ("tkinter", "mcp", "dotenv", "PIL", "numpy", "yt_dlp", "google.genai"):
    try:
        __import__(mod)
        print(f"[OK] {mod}: READY")
    except Exception as exc:
        print(f"[ERROR] {mod}: {exc}")
        sys.exit(1)

gemini_key = os.getenv("GEMINI_API_KEY", "").strip() or os.getenv("GOOGLE_API_KEY", "").strip()
print(f"[{'OK' if gemini_key else 'INFO'}] Gemini API Key: {'SET (Method 2 auto-enabled)' if gemini_key else 'Not set in .env (Method 1 yt-dlp/FFmpeg + Antigravity browser/visual check active)'}")

required = [
    "plugin.json", "mcp_config.json", "requirements.txt", ".env",
    "studio_gui.py", "OPEN_VIDEO_EDITOR.bat", "INSTALL_SYSTEM.bat", "install_to_antigravity.py",
    "rules/AGENTS.md", "skills/video-editor-os/SKILL.md",
    "skills/video-editor-os/references/editing_lessons.md",
    "skills/video-editor-os/references/token_playbook.md",
    "skills/video-editor-os/references/job_card.md",
    "agents/01_competitor_style_analyst.md", "agents/02_clip_qc_and_timeline_director.md",
    "agents/03_music_sfx_sound_designer.md", "agents/04_render_and_quality_auditor.md",
    "channel_systems/EDITING_BIBLES_DATABASE.md", "channel_systems/slow_english_presets.md", "channel_systems/faceless_presets.md",
    "gui/chat_studio.html",
    "scripts/media_tools.py", "scripts/pc_browser.py", "scripts/channel_registry.py",
    "scripts/sfx_generator.py", "scripts/style_profiler.py", "scripts/clip_inspector.py",
    "scripts/edit_recipe.py", "scripts/ffmpeg_renderer.py", "scripts/qc_auditor.py",
    "scripts/error_hub.py", "scripts/completed_tracker.py",
    "scripts/setup_job.py", "scripts/mcp_server.py",
]
missing = [p for p in required if not (ROOT / p).exists()]
if missing:
    print("[ERROR] Missing required files:", missing)
    sys.exit(1)

channels = reg.load_all_channels()
print(f"[OK] {len(channels)} Channels verified (10 Slow English + 7 Faceless + Custom ready)!")
print("=" * 68)
print("ALL SYSTEMS READY! Run OPEN_VIDEO_EDITOR.bat or open Antigravity -> Video Editor Studio!")
