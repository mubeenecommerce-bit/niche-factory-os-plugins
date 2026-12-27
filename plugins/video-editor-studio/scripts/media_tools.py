"""Portable FFmpeg / FFprobe discovery and safe UTF-8 subprocess helpers."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

SCRIPT_DIR = Path(__file__).resolve().parent
STUDIO_ROOT = SCRIPT_DIR.parent
load_dotenv(STUDIO_ROOT / ".env")


def _search_winget_ffmpeg(binary_name: str) -> str | None:
    winget_root = Path.home() / "AppData" / "Local" / "Microsoft" / "WinGet" / "Packages"
    if winget_root.is_dir():
        for match in winget_root.rglob(binary_name):
            if match.is_file():
                return str(match)
    for common in (Path(r"C:\ffmpeg\bin"), Path(r"C:\Program Files\ffmpeg\bin"), Path(r"D:\ffmpeg\bin")):
        cand = common / binary_name
        if cand.is_file():
            return str(cand)
    return None


def find_ffmpeg() -> str:
    env_bin = os.getenv("FFMPEG_PATH", "").strip()
    if env_bin and Path(env_bin).is_file():
        return env_bin
    in_path = shutil.which("ffmpeg")
    if in_path:
        return in_path
    wg = _search_winget_ffmpeg("ffmpeg.exe")
    if wg:
        return wg
    try:
        import imageio_ffmpeg  # type: ignore

        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return "ffmpeg"


def find_ffprobe() -> str:
    env_bin = os.getenv("FFPROBE_PATH", "").strip()
    if env_bin and Path(env_bin).is_file():
        return env_bin
    in_path = shutil.which("ffprobe")
    if in_path:
        return in_path
    ff = find_ffmpeg()
    if Path(ff).is_file():
        sib = Path(ff).with_name("ffprobe.exe" if os.name == "nt" else "ffprobe")
        if sib.is_file():
            return str(sib)
    wg = _search_winget_ffmpeg("ffprobe.exe")
    return wg or "ffprobe"


def run_proc(cmd: list[str], timeout: int = 1800) -> subprocess.CompletedProcess[str]:
    kwargs: dict[str, Any] = {
        "capture_output": True,
        "text": True,
        "encoding": "utf-8",
        "errors": "replace",
        "timeout": timeout,
    }
    if os.name == "nt":
        kwargs["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
    return subprocess.run(cmd, **kwargs)


def ffprobe_json(media_path: str | Path) -> dict[str, Any]:
    fp = find_ffprobe()
    cmd = [
        fp,
        "-v", "quiet",
        "-print_format", "json",
        "-show_format",
        "-show_streams",
        str(media_path),
    ]
    res = run_proc(cmd, timeout=60)
    if res.returncode != 0 or not res.stdout.strip():
        return {}
    try:
        return json.loads(res.stdout)
    except Exception:
        return {}


def probe_media_summary(media_path: str | Path) -> dict[str, Any]:
    p = Path(media_path)
    data = ffprobe_json(p)
    streams = data.get("streams", [])
    fmt = data.get("format", {})
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)

    dur = float(fmt.get("duration") or (v_stream or a_stream or {}).get("duration") or 0.0)
    fps = 30.0
    if v_stream and v_stream.get("r_frame_rate") and "/" in str(v_stream["r_frame_rate"]):
        num, den = str(v_stream["r_frame_rate"]).split("/", 1)
        try:
            fps = round(float(num) / max(1.0, float(den)), 2)
        except Exception:
            fps = 30.0

    return {
        "path": str(p),
        "name": p.name,
        "exists": p.is_file(),
        "size_mb": round(p.stat().st_size / (1024 * 1024), 2) if p.is_file() else 0.0,
        "duration": round(dur, 3),
        "has_video": v_stream is not None,
        "has_audio": a_stream is not None,
        "width": int(v_stream.get("width", 0)) if v_stream else 0,
        "height": int(v_stream.get("height", 0)) if v_stream else 0,
        "fps": fps,
        "video_codec": (v_stream or {}).get("codec_name", ""),
        "audio_codec": (a_stream or {}).get("codec_name", ""),
        "sample_rate": int((a_stream or {}).get("sample_rate") or 0),
    }
