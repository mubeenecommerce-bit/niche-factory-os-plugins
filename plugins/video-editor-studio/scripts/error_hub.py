"""Roman Urdu Issue Guider & 1-Click Auto-Resolver for Video Editor Studio."""

from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import channel_registry as reg  # noqa: E402
import media_tools as mt  # noqa: E402
import sfx_generator as sfx_gen  # noqa: E402

ISSUE_CATALOG: dict[str, dict[str, str]] = {
    "CLIPS_FOLDER_EMPTY": {
        "title": "Clips Folder Select Nahi Hua",
        "why": "Worker Clips folder khali hai ya disk par maujood nahi hai.",
        "fix": "Tab 1 mein 'Browse Folder' daba kar woh folder chunein jahan aap ki Flow/AI video clips (.mp4) rakhi hain.",
        "action": "pick_clips_folder",
        "action_label": "📂 Select Clips Folder",
    },
    "FACELESS_VO_MISSING": {
        "title": "Faceless Video Ke Liye Narration Audio Missing Hai",
        "why": "Faceless channel mein voiceover file (.mp3/.wav) zaroori hoti hai taake clips audio par sync ho sakein.",
        "fix": "Tab 1 mein 'Pick Any File' se apni Voiceover audio file chunein.",
        "action": "pick_vo_audio",
        "action_label": "🎙️ Select Voiceover File",
    },
    "MUSIC_FOLDER_EMPTY": {
        "title": "Music Folder Abhi Khali Hai (Ya Download Pending)",
        "why": "Active niche ke music folder mein abhi copyright-free background tracks maujood nahi hain.",
        "fix": "Built-in SFX pehle se ready hain; music folder khol kar apne safe BGM tracks wahan daalein.",
        "action": "open_music_folder",
        "action_label": "🎵 Open Music Folder + Init SFX",
    },
    "SFX_MISSING": {
        "title": "Built-in SFX Files Initialize Karni Hain",
        "why": "SFX folder mein procedural WAV files abhi create nahi huin.",
        "fix": "1-click se 6 clean WAV SFX (whoosh, pop, chime, tick, thud_soft, riser) khud generate ho jayengi.",
        "action": "init_builtin_sfx",
        "action_label": "✨ Auto-Generate 6 SFX",
    },
    "FFMPEG_MISSING": {
        "title": "FFmpeg / FFprobe Binary Nahi Mili",
        "why": "Video rendering aur QC ke liye FFmpeg zaroori hai.",
        "fix": "INSTALL_SYSTEM.bat chalayein taake winget ya imageio-ffmpeg se FFmpeg auto-lock ho jaye.",
        "action": "recheck_ffmpeg",
        "action_label": "🔧 Re-Detect FFmpeg",
    },
    "QC_OR_RENDER_ERROR": {
        "title": "Render Ya QC Warning / Error Mila",
        "why": "Kisi clip mein black frame, freeze, corrupt stream, ya volume spike aayi hai.",
        "fix": "Error detail dekhein aur isay permanent rule ke taur par editing_lessons.md mein save karein.",
        "action": "save_lesson_fix",
        "action_label": "📝 Save Fix Lesson",
    },
}


def _log_path(root_dir: str | Path) -> Path:
    return Path(root_dir) / "workspace" / "error_log.json"


def read_errors(root_dir: str | Path) -> list[dict[str, Any]]:
    p = _log_path(root_dir)
    if not p.exists():
        return []
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except Exception:
        return []


def log_error(root_dir: str | Path, raw_message: str, code: str = "", source: str = "studio") -> dict[str, Any]:
    low = (raw_message or "").lower()
    if code in ISSUE_CATALOG:
        resolved = code
    elif "clips" in low and ("empty" in low or "nahi mila" in low or "missing" in low):
        resolved = "CLIPS_FOLDER_EMPTY"
    elif "voiceover" in low or "vo audio" in low:
        resolved = "FACELESS_VO_MISSING"
    elif "music" in low and ("empty" in low or "0 track" in low):
        resolved = "MUSIC_FOLDER_EMPTY"
    elif "ffmpeg" in low:
        resolved = "FFMPEG_MISSING"
    else:
        resolved = "QC_OR_RENDER_ERROR"

    spec = ISSUE_CATALOG[resolved]
    entry = {
        "id": f"err_{int(datetime.now().timestamp() * 1000)}",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "code": resolved,
        "source": source,
        "title": spec["title"],
        "why": spec["why"],
        "fix": spec["fix"],
        "raw_message": (raw_message or "").strip(),
        "action": spec["action"],
        "action_label": spec["action_label"],
    }
    items = read_errors(root_dir)
    items.insert(0, entry)
    p = _log_path(root_dir)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(items[:30], indent=2, ensure_ascii=False), encoding="utf-8")
    return entry


def resolve_error(root_dir: str | Path, error_id: str = "", code: str = "") -> list[dict[str, Any]]:
    items = read_errors(root_dir)
    kept = [
        it for it in items
        if not ((error_id and it.get("id") == error_id) or (code and it.get("code") == code))
    ]
    p = _log_path(root_dir)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(kept, indent=2, ensure_ascii=False), encoding="utf-8")
    return kept


def clear_errors(root_dir: str | Path) -> None:
    p = _log_path(root_dir)
    if p.exists():
        p.write_text("[]", encoding="utf-8")


def diagnose_studio_health(
    root_dir: str | Path,
    queue_items: list[dict[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    """Run proactive live health checks and return clean Roman Urdu issue cards + auto-fixes."""
    issues: list[dict[str, Any]] = list(read_errors(root_dir))
    cfg = reg.load_editor_config()

    ff = mt.find_ffmpeg()
    if not ff or (ff == "ffmpeg" and not Path(ff).exists()):
        issues.append({"id": "live_ffmpeg", "code": "FFMPEG_MISSING", **ISSUE_CATALOG["FFMPEG_MISSING"], "raw_message": "ffmpeg executable missing"})

    sfx_dir = Path(cfg.get("sfx_dir", r"D:\Video_Editor_Assets\SFX"))
    if not sfx_dir.is_dir() or not list(sfx_dir.glob("*.wav")):
        issues.append({"id": "live_sfx", "code": "SFX_MISSING", **ISSUE_CATALOG["SFX_MISSING"], "raw_message": f"No WAV SFX in {sfx_dir}"})

    for key, label in (("slow_english_music_dir", "Slow English"), ("faceless_music_dir", "Faceless")):
        mdir = Path(cfg.get(key, ""))
        has_tracks = mdir.is_dir() and any(f.suffix.lower() in {".mp3", ".wav", ".m4a", ".flac", ".ogg"} for f in mdir.iterdir() if f.is_file())
        if not has_tracks:
            issues.append({
                "id": f"live_{key}",
                "code": "MUSIC_FOLDER_EMPTY",
                "title": f"{label} Music Folder Abhi Khali Hai",
                "why": f"{mdir} mein abhi koi BGM track nahi mila (system bina BGM ya download ke baad bhi chal sakta hai).",
                "fix": "Folder khol kar apna copyright-free music daalein (system aapko pending moods batata rahega).",
                "action": "open_music_folder",
                "action_label": f"📂 Open {label} Music Folder",
                "target_path": str(mdir),
                "raw_message": f"0 audio tracks in {mdir}",
            })

    for idx, q in enumerate(queue_items or [], start=1):
        cdir = (q.get("clips_dir") or "").strip()
        if not cdir or (not Path(cdir).is_dir() and not Path(cdir).is_file()):
            issues.append({
                "id": f"live_q_{idx}",
                "code": "CLIPS_FOLDER_EMPTY",
                "title": f"Video #{idx} ({q.get('video_title', '')}): Clips Folder Missing",
                "why": "Is video ke liye valid Clips folder nahi mila.",
                "fix": "Clips folder dubara select karein.",
                "action": "pick_clips_folder",
                "action_label": "📂 Fix Clips Folder",
                "raw_message": cdir or "empty",
            })
        if q.get("niche") == "faceless" and not (q.get("vo_audio_path") or "").strip():
            # Allow auto-detection if mp3/wav is inside clips folder
            has_in_dir = cdir and Path(cdir).is_dir() and any(
                f.suffix.lower() in {".mp3", ".wav", ".m4a"} for f in Path(cdir).iterdir() if f.is_file()
            )
            if not has_in_dir:
                issues.append({
                    "id": f"live_vo_{idx}",
                    "code": "FACELESS_VO_MISSING",
                    "title": f"Faceless Video #{idx}: Voiceover File Select Karein",
                    "why": "Faceless channel ke liye audio file zaroori hai.",
                    "fix": "Voiceover .mp3/.wav file select karein ya clips folder mein rakh dein.",
                    "action": "pick_vo_audio",
                    "action_label": "🎙️ Select VO Audio",
                    "raw_message": "vo_audio_path empty",
                })
    return issues


def run_auto_fix(root_dir: str | Path, code: str, target_path: str = "") -> dict[str, Any]:
    cfg = reg.load_editor_config()
    if code == "SFX_MISSING":
        files = sfx_gen.ensure_builtin_sfx(cfg.get("sfx_dir", r"D:\Video_Editor_Assets\SFX"))
        return {"ok": True, "message": f"Generated {len(files)} clean WAV SFX files!", "files": files}
    if code == "MUSIC_FOLDER_EMPTY":
        import pc_browser

        t = target_path or cfg.get("slow_english_music_dir", r"D:\Video_Editor_Assets\Music_Slow_English")
        Path(t).mkdir(parents=True, exist_ok=True)
        sfx_gen.ensure_builtin_sfx(cfg.get("sfx_dir", r"D:\Video_Editor_Assets\SFX"))
        pc_browser.open_in_explorer(t)
        return {"ok": True, "message": f"Music folder open kar diya gaya: {t}"}
    if code == "FFMPEG_MISSING":
        ff = mt.find_ffmpeg()
        return {"ok": Path(ff).is_file(), "message": f"FFmpeg detected at: {ff}"}
    resolve_error(root_dir, code=code)
    return {"ok": True, "message": "Issue resolved & cleared."}
