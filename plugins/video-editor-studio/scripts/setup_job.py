"""Single & Multi-Video Batch Job Builder + 4-Agent /swarm Prompt Generator for Video Editor Studio."""

from __future__ import annotations

import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

SCRIPT_DIR = Path(__file__).resolve().parent
STUDIO_ROOT = SCRIPT_DIR.parent
load_dotenv(STUDIO_ROOT / ".env")

if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import channel_registry as reg  # noqa: E402
import channel_style_store as cstore  # noqa: E402
import clip_inspector as ci  # noqa: E402


AUDIO_GATE_EXTS = {".mp3", ".wav", ".m4a", ".flac", ".ogg", ".aac"}


def check_compulsory_intake_gates(item: dict[str, Any], allow_fallback_override: bool = False) -> dict[str, Any]:
    """v2.2 Compulsory Asset Intake Gate — NEVER silently fall back to empty music or untrained channel!"""
    blockers: list[str] = []
    reminders: list[str] = []
    ch_key = str(item.get("channel_key") or "robert")
    niche = str(item.get("niche") or "slow_english")
    music_dir = Path(str(item.get("music_dir") or ""))
    has_music = music_dir.is_dir() and any(f.is_file() and f.suffix.lower() in AUDIO_GATE_EXTS for f in music_dir.iterdir())
    if not has_music:
        blockers.append(
            f"Compulsory Check: `{ch_key}` ke music folder (`{music_dir}`) mein 0 real BGM tracks hain. "
            "Pehle copyright-free tracks add karein (ya explicitly 'skip' / allow_fallback_override=True dein)."
        )
    if niche == "faceless":
        vo_p = str(item.get("vo_audio_path") or "").strip()
        clips_p = Path(str(item.get("clips_dir") or ""))
        vo_ok = bool(vo_p and Path(vo_p).is_file())
        if not vo_ok and clips_p.is_dir():
            vo_ok = any(f.is_file() and f.suffix.lower() in AUDIO_GATE_EXTS for f in clips_p.iterdir())
        if not vo_ok:
            blockers.append(f"Compulsory Check: Faceless channel `{ch_key}` ke liye external VO audio file (.mp3/.wav) missing hai.")

    mem = cstore.load_skill_memory(ch_key)
    ref_p = str(item.get("reference_video_path") or "").strip()
    comp_urls = item.get("competitor_urls") or []
    if len(mem.get("analyzed_refs", [])) == 0 and not (ref_p and Path(ref_p).is_file()) and not comp_urls:
        blockers.append(
            f"Compulsory Check: `{ch_key}` ki Mastery Level = 0 (abhi tak 1 bhi reference video study nahi hui). "
            "1 reference video ya competitor link dein taake base style lock ho."
        )

    fresh = cstore.check_freshness_clock(ch_key)
    if fresh.get("needs_refresh") and fresh.get("reminder_roman_urdu"):
        reminders.append(fresh["reminder_roman_urdu"])

    blocked = len(blockers) > 0 and not allow_fallback_override
    return {
        "ok": not blocked,
        "blocked": blocked,
        "channel_key": ch_key,
        "mastery_level": mem.get("mastery_level", 0),
        "mastery_label": mem.get("mastery_label", "Untrained"),
        "analyzed_refs_count": len(mem.get("analyzed_refs", [])),
        "blockers": blockers,
        "reminders": reminders,
    }


def _slug(text: str, fallback: str = "Video") -> str:
    words = re.findall(r"[A-Za-z0-9]+", text or "")
    return ("_".join(words[:4])[:28]) or fallback


def _next_unique_edit_folder(parent_dir: str, title_slug: str) -> tuple[int, str]:
    num = 1
    if os.path.isdir(parent_dir):
        found = [
            int(m.group(1))
            for name in os.listdir(parent_dir)
            if (m := re.match(r"^Edit-(\d+)__", name, re.IGNORECASE))
        ]
        if found:
            num = max(found) + 1
    return num, f"Edit-{num:02d}__{title_slug}"


def build_editor_swarm_prompt(job: dict[str, Any]) -> str:
    items = job.get("batch_items", [])
    use_swarm = bool(job.get("use_swarm", False))
    prefix = "/swarm " if use_swarm else ""
    exec_mode = "4-Agent Parallel /swarm" if use_swarm else "Hydrogen Medium Sequential Low-Token Orchestrator (NO /swarm)"
    lines = [
        f"{prefix}Use the `video-editor-os` skill ({exec_mode}).",
        "Talk to me in friendly Roman Urdu; keep JSON recipes, editing lessons, and logs in pure English.",
        f"VIDEO EDITING MISSION (v2.2.0): Process ALL {len(items)} video job(s) sequentially (`V01` -> `V{len(items):02d}`) using the 5-Agent Visual-First Pipeline (`agents/01` -> `05`) — ZERO /swarm token waste!",
        "Audio Protection Lock: Keep provided narration/dialogue AS-IS (never apply distortion/reverb/harsh cuts; smooth attack/release BGM ducking + -14 LUFS master).",
        "Visual-First Law: Inspect 15-clip batch contact sheets (`batch_01.jpg`...), pHash duplicates & Flow 3.1 glitches, then sync with ID-Lock + Semantic Auto-Heal (zero blind shift!).",
        "Self-Strengthening Rule: Check Compulsory Asset Gates, zero-token skill_memory.json cache, and log proof in proof_log.json after Agent 05.",
        "",
        "ACTIVE EDIT QUEUE:",
    ]
    for it in items:
        comp_str = ", ".join(it.get("competitor_urls", [])[:3]) or "(channel preset defaults)"
        lines.append(
            f"- **{it['item_id']}** | `{it['channel_name']}` (`{it['niche']}`) | `{it.get('resolution', '1080p')} @ {it.get('fps', 60)}fps` | Title: `{it['video_title']}`\n"
            f"  * Clips Folder: `{it['clips_dir']}`\n"
            f"  * VO Audio (Faceless): `{it['vo_audio_path'] or 'N/A (dialogue baked in clips)'}`\n"
            f"  * Reference Video (Optional): `{it['reference_video_path'] or 'None (run cleanly from YT/defaults)'}` | Competitors: `{comp_str}`\n"
            f"  * Music Folder: `{it['music_dir']}` | Captions: `{it['enable_captions']}`\n"
            f"  * Explicit Output Folder & MP4: `{it['output_mp4']}`"
        )
    lines.extend([
        "",
        "5-AGENT EXECUTION PIPELINE (SEQUENTIAL PER VIDEO + LIVE PROGRESS BAR):",
        "1. **Agent 01 (`agents/01_competitor_style_analyst.md`)**: Check Compulsory Gate + `skill_memory.json` zero-token cache (`style_profiler.resolve_style_profile` with SHA-256 Delta Merge + 14-day/10-video Freshness Clock). Call `update_job_progress` (`Agent 01`, `15%`).",
        "2. **Agent 02 (`agents/02_clip_qc_and_timeline_director.md`)**: Build 15-clip 3-frame `batch_*.jpg` + pHash/glitch checks (`clip_inspector.py`), inspect visually into `visual_manifest.json`, build ID-Lock + Semantic Auto-Heal `shot_list_preview.html` + Pre-Flight Human Mistake Report (`sync_engine.py`). Call `update_job_progress` (`Agent 02`, `35%`).",
        "3. **Agent 03 (`agents/03_music_sfx_sound_designer.md`)**: Scan niche music folder + 17 WAV SFX (`80Hz` high-pass), verify real BGM tracks, apply smooth attack/release ducking + `-14 LUFS` master target. Call `update_job_progress` (`Agent 03`, `55%`).",
        "4. **Agent 04 (`agents/04_render_and_quality_auditor.md`)**: Render via `ffmpeg_renderer.py` (no dead freezes — `setpts`/Ken Burns, `document.fonts.ready` + reused Chromium, `render_state.json` resume, `timeline.xml`). Call `update_job_progress` (`Agent 04`, `80%`).",
        "5. **Agent 05 (`agents/05_independent_sync_verifier.md`)**: Run `verify_final_video.py` (Zero-Trust hard checks + fresh Whisper + Roman Urdu `_sync_report.html` + `proof_log.json` Mastery Promotion!), patch single clips via `patch_recipe_scene` if flagged, log completion via `log_completed_edit` & `update_job_progress` (`done`, `100%`).",
        "6. **FINAL STEP:** Call `open_editor_studio` so the live Completed Results Dashboard opens in chat!",
    ])
    return "\n".join(lines)


def create_editor_job(
    items_input: list[dict[str, Any]],
    use_swarm: bool | None = None,
    month_name: str = "",
    local_root: str = "",
) -> dict[str, Any]:
    channels = reg.load_all_channels()
    cfg = reg.load_editor_config()
    loc_base = (local_root.strip() or cfg.get("local_output_dir") or r"D:\Video_Editor_Studio_Exports").rstrip("\\/")
    mo = month_name.strip() or datetime.now().strftime("%B_%Y")
    day_dir = datetime.now().strftime("%b-%d_%a")
    batch_id = f"EditBatch_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

    allocated: dict[str, int] = {}
    batch_items: list[dict[str, Any]] = []

    for idx, raw in enumerate(items_input, start=1):
        ch_key = raw.get("channel_key", "robert")
        ch = channels.get(ch_key, channels["robert"])
        niche = ch.get("niche", "slow_english")
        clips_p = (raw.get("clips_dir") or "").strip()
        vo_p = (raw.get("vo_audio_path") or "").strip()
        ref_p = (raw.get("reference_video_path") or "").strip()
        raw_title = (raw.get("video_title") or "").strip()
        if not raw_title or raw_title.lower() in ("video_01", "video_edit", "untitled", "new video"):
            meta = ci.suggest_job_metadata(clips_p, vo_p, ref_p)
            title = meta.get("suggested_title") or Path(clips_p or "Video").name or f"Video_{idx:02d}"
        else:
            title = raw_title
        slug = _slug(title, fallback=ch["folder"])
        parent_dir = os.path.join(loc_base, ch["folder"], mo, day_dir)
        if parent_dir not in allocated:
            base_no, _ = _next_unique_edit_folder(parent_dir, slug)
            allocated[parent_dir] = base_no
        else:
            allocated[parent_dir] += 1
        edit_no = allocated[parent_dir]
        edit_folder = f"Edit-{edit_no:02d}__{slug}"
        out_dir = Path(parent_dir) / edit_folder
        out_dir.mkdir(parents=True, exist_ok=True)

        music_dir = (
            raw.get("music_dir", "").strip()
            or (cfg.get("faceless_music_dir") if niche == "faceless" else cfg.get("slow_english_music_dir"))
        )
        sfx_dir = raw.get("sfx_dir", "").strip() or cfg.get("sfx_dir", r"D:\Video_Editor_Assets\SFX")

        comp_raw = raw.get("competitor_urls") or []
        if isinstance(comp_raw, str):
            comp_urls = [u.strip() for u in re.split(r"[\n,;]+", comp_raw) if u.strip()]
        else:
            comp_urls = [str(u).strip() for u in comp_raw if str(u).strip()]
        if not comp_urls:
            comp_urls = [c["url"] for c in ch.get("competitors", [])[:3]]

        out_mp4 = out_dir / f"Final_{edit_folder}.mp4"
        batch_items.append({
            "item_id": f"V{idx:02d}",
            "channel_key": ch["key"],
            "channel_name": ch["name"],
            "niche": niche,
            "bible_file": ch.get("bible_file", ""),
            "video_title": title,
            "clips_dir": (raw.get("clips_dir") or "").strip(),
            "vo_audio_path": (raw.get("vo_audio_path") or "").strip(),
            "reference_video_path": (raw.get("reference_video_path") or "").strip(),
            "competitor_urls": comp_urls,
            "music_dir": music_dir,
            "sfx_dir": sfx_dir,
            "enable_captions": bool(raw.get("enable_captions", False)),
            "enable_motion_graphics": bool(raw.get("enable_motion_graphics", True)),
            "motion_30s_sample_only": bool(raw.get("motion_30s_sample_only", False)),
            "motion_codec": str(raw.get("motion_codec") or "webm"),
            "fps": int(raw.get("fps") or 60),
            "resolution": str(raw.get("resolution") or "1080p"),
            "output_dir": str(out_dir),
            "output_mp4": str(out_mp4),
            "recipe_file": str(out_dir / "edit_recipe.json"),
        })

    if not batch_items:
        raise ValueError("Kam az kam 1 video editing item add karein!")

    # Low-Token Hydrogen Medium default: NEVER force /swarm (even on 7-video batches) unless user explicitly enables it
    effective_swarm = False if use_swarm is None else bool(use_swarm)
    job: dict[str, Any] = {
        "system_name": "Video Editor Studio",
        "version": "2.2.0",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "is_batch": len(batch_items) > 1,
        "batch_id": batch_id,
        "total_videos": len(batch_items),
        "use_swarm": effective_swarm,
        "local_root": loc_base,
        "month_name": mo,
        "intake_gates": [check_compulsory_intake_gates(it, allow_fallback_override=True) for it in batch_items],
        "batch_items": batch_items,
    }
    job["master_chat_prompt"] = build_editor_swarm_prompt(job)

    jp = STUDIO_ROOT / "workspace" / "active_job.json"
    jp.parent.mkdir(parents=True, exist_ok=True)
    jp.write_text(json.dumps(job, indent=2, ensure_ascii=False), encoding="utf-8")
    return job


AUDIO_EXTS = {".wav", ".mp3", ".m4a", ".aac", ".flac", ".ogg"}
VIDEO_EXTS = {".mp4", ".mov", ".mkv", ".webm", ".avi"}


def scan_multi_video_root(root_dir: str, default_channel_key: str = "robert") -> dict[str, Any]:
    """Scan a parent folder containing multiple video subfolders across ANY channels.

    For each subfolder:
      - Auto-detects channel_key & niche via suggest_job_metadata()
      - Auto-detects any VO audio file (.wav/.mp3/.m4a) inside the subfolder
      - Auto-detects optional reference video (name containing 'ref'/'sample')
      - Counts video clips so empty subfolders are skipped safely
    """
    rp = Path(root_dir)
    if not rp.is_dir():
        return {"ok": False, "error": f"Folder not found: {root_dir}", "items": []}

    channels = reg.load_all_channels()
    def_ch = channels.get(default_channel_key, channels["robert"])
    items: list[dict[str, Any]] = []

    def _inspect_one(folder: Path) -> dict[str, Any] | None:
        vids = [p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in VIDEO_EXTS]
        auds = [p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in AUDIO_EXTS]
        # Prefer clips subfolder if present
        clips_dir = folder
        if not vids and (folder / "clips").is_dir():
            sub_vids = [p for p in (folder / "clips").iterdir() if p.is_file() and p.suffix.lower() in VIDEO_EXTS]
            if sub_vids:
                vids = sub_vids
                clips_dir = folder / "clips"
        if not vids:
            return None
        ref_v = next((str(p) for p in vids if any(k in p.stem.lower() for k in ("ref", "reference", "sample"))), "")
        vo_p = next((str(p) for p in auds if any(k in p.stem.lower() for k in ("vo", "voice", "narration", "audio"))), str(auds[0]) if auds else "")
        meta = ci.suggest_job_metadata(str(clips_dir), vo_p, ref_v)
        ch_key = meta.get("detected_channel_key") or ""
        if not ch_key:
            # Also match collapsed CamelCase/underscore folder names (e.g. ForgottenFleet_Bismarck, BeyondTheBlue_Ep4)
            hay_compact = re.sub(r"[^a-z0-9]", "", f"{folder.name} {clips_dir.name} {Path(vo_p).stem if vo_p else ''}".lower())
            for k, cinfo in channels.items():
                tokens = [
                    re.sub(r"[^a-z0-9]", "", str(x).lower())
                    for x in (k, cinfo.get("name", ""), cinfo.get("folder", ""), cinfo.get("handle", ""))
                    if x
                ]
                if any(tok and len(tok) >= 4 and tok in hay_compact for tok in tokens):
                    ch_key = k
                    break
        ch = channels.get(ch_key or def_ch["key"], def_ch)
        return {
            "channel_key": ch["key"],
            "channel_name": ch["name"],
            "niche": ch.get("niche", "slow_english"),
            "video_title": meta.get("suggested_title") or folder.name,
            "clips_dir": str(clips_dir),
            "clips_count": len(vids),
            "vo_audio_path": vo_p,
            "reference_video_path": ref_v,
            "enable_captions": False,
            "enable_motion_graphics": True,
            "motion_30s_sample_only": False,
            "fps": 30 if ch.get("niche") == "faceless" else 60,
            "resolution": "1080p",
        }

    subdirs = sorted([d for d in rp.iterdir() if d.is_dir() and not d.name.startswith("_")], key=lambda x: x.name.lower())
    for sd in subdirs:
        it = _inspect_one(sd)
        if it:
            items.append(it)

    if not items:
        single = _inspect_one(rp)
        if single:
            items.append(single)

    return {"ok": True, "root_dir": str(rp), "found_count": len(items), "items": items}
