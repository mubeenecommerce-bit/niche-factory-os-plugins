"""Per-Channel Isolated Style System (channels/<channel_key>/style.md & lessons.md).

Prevents cross-channel style/reference/lesson leaks (e.g., Slow English rules never bleed into Faceless).
"""

from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any

STUDIO_ROOT = Path(__file__).resolve().parent.parent
CHANNELS_DIR = STUDIO_ROOT / "channels"


def _safe_key(channel_key: str) -> str:
    clean = re.sub(r"[^a-zA-Z0-9_-]+", "_", (channel_key or "default").strip().lower()).strip("_-")
    return clean or "default"


def get_channel_dir(channel_key: str) -> Path:
    d = CHANNELS_DIR / _safe_key(channel_key)
    d.mkdir(parents=True, exist_ok=True)
    return d


def get_style_path(channel_key: str) -> Path:
    return get_channel_dir(channel_key) / "style.md"


def get_lessons_path(channel_key: str) -> Path:
    return get_channel_dir(channel_key) / "lessons.md"


def ensure_channel_files(channel_key: str, channel_meta: dict[str, Any] | None = None) -> dict[str, str]:
    ck = _safe_key(channel_key)
    cdir = get_channel_dir(ck)
    style_p = cdir / "style.md"
    lessons_p = cdir / "lessons.md"
    meta = channel_meta or {}
    cname = meta.get("name") or ck.replace("_", " ").title()
    niche = meta.get("niche") or "slow_english"

    if not style_p.exists():
        style_p.write_text(
            f"# Style System — {cname} (`{ck}`)\n\n"
            f"- **Niche:** `{niche}`\n"
            f"- **Strict Isolation:** Rules in this file apply ONLY to `{ck}`. Never mix with other channels!\n"
            f"- **Reference Hash Lock:** *(not yet locked from reference video)*\n"
            f"- **Target Resolution / FPS:** `1920x1080` · `{60 if niche == 'slow_english' else 30}fps`\n"
            f"- **Cut Pacing (Hook 0–30s / Body):** Hook `{meta.get('target_clip_seconds', 6.0)}s` | Body `{meta.get('target_clip_seconds', 6.0)}s`\n"
            f"- **Transition:** `{meta.get('xfade', 'dissolve')}` (`{meta.get('xfade_dur', 0.22)}s`)\n"
            f"- **Color Grade:** `{meta.get('color_grade', 'warm_clean')}`\n"
            f"- **Motion Style:** `{meta.get('motion_style', 'subtle_zoom')}`\n"
            f"- **BGM Mood & Ducking:** `{meta.get('bgm_mood', 'warm_acoustic')}` (`{meta.get('bgm_duck_db', -19.0)} dB`)\n"
            f"- **Captions:** Whisper SRT optional — NEVER invent text outside provided script/narration!\n\n"
            f"## Uncopyable / Manual Reference Notes\n"
            f"- *(Auto-updated when analyzing this channel's reference video.)*\n\n"
            f"## Custom Brand Rules\n"
            f"- Keep narration/dialogue clean and untouched (gentle limiter only if clipping).\n",
            encoding="utf-8",
        )

    if not lessons_p.exists():
        lessons_p.write_text(
            f"# Channel Lessons — {cname} (`{ck}`)\n\n"
            f"> APPEND-ONLY corrections for **`{ck}` ONLY** (never leaks to other channels!).\n\n"
            f"- Initialized isolated lesson log on {datetime.now().strftime('%Y-%m-%d')}.\n",
            encoding="utf-8",
        )

    return {"channel_key": ck, "style_path": str(style_p), "lessons_path": str(lessons_p)}


def update_style_from_profile(channel_key: str, profile: dict[str, Any], channel_meta: dict[str, Any] | None = None) -> str:
    """Persist SHA-256 locked reference metrics strictly inside this channel's own style.md."""
    paths = ensure_channel_files(channel_key, channel_meta)
    style_p = Path(paths["style_path"])
    ck = paths["channel_key"]
    meta = channel_meta or {}
    cname = meta.get("name") or ck.replace("_", " ").title()
    niche = meta.get("niche") or "slow_english"

    local = profile.get("local_analysis") or {}
    sig = local.get("signal_stats") or profile.get("signal_stats") or {}
    pacing = profile.get("pacing_curve") or local.get("pacing_curve") or {}
    uncopyable = profile.get("uncopyable_notes") or [
        "Exact bespoke After Effects/CapCut keyframe curves & custom animated stickers cannot be auto-cloned by FFmpeg alone.",
        "Copyrighted music/SFX/voiceovers from reference videos are never copied (measured loudness/mood only).",
    ]

    ref_hash = profile.get("reference_sha256") or local.get("file_sha256") or "none"
    ref_path = profile.get("reference_video") or "YT/Preset"
    lines = [
        f"# Style System — {cname} (`{ck}`)",
        "",
        f"- **Updated:** `{datetime.now().strftime('%Y-%m-%d %H:%M')}`",
        f"- **Niche:** `{niche}`",
        f"- **Strict Isolation:** Applies **ONLY** to `{ck}`. NEVER leak to any other channel!",
        f"- **Locked Source:** `{profile.get('source', 'preset')}`",
        f"- **Reference File:** `{ref_path}`",
        f"- **Reference SHA-256:** `{ref_hash}`",
        f"- **Pacing Curve:** Hook (0–30s) `{pacing.get('hook_avg_cut_sec', profile.get('avg_cut_seconds', 6.0))}s/cut` | "
        f"Body `{pacing.get('body_avg_cut_sec', profile.get('avg_cut_seconds', 6.0))}s/cut` | "
        f"Overall `{profile.get('avg_cut_seconds', 6.0)}s/cut` (`{profile.get('cuts_per_minute', 10.0)}` cuts/min)",
        f"- **Transition:** `{profile.get('recommended_xfade', 'dissolve')}` (`{profile.get('recommended_xfade_dur', 0.22)}s`)",
        f"- **Color & Brightness (`signalstats`):** YAVG=`{sig.get('yavg', 'n/a')}` | SATAVG=`{sig.get('satavg', 'n/a')}` | "
        f"Contrast=`{sig.get('contrast_spread', 'n/a')}` → Grade: **`{profile.get('recommended_color_grade', meta.get('color_grade', 'warm_clean'))}`**",
        f"- **Audio Reference:** Mean=`{profile.get('audio_mean_db', -16.0)} dB` | Duck Target=`{profile.get('recommended_bgm_duck_db', meta.get('bgm_duck_db', -19.0))} dB`",
        f"- **Contact Sheets:** `{', '.join(profile.get('contact_sheets', [])) or 'none'}`",
        "",
        "## What Could NOT Be Auto-Copied (Transparent Log)",
    ]
    for u in uncopyable:
        lines.append(f"- {u}")
    lines.extend([
        "",
        "## Sync & Guardrail Rules",
        "- Word-level Whisper timestamps govern clip cuts (reference average cut time is a GUIDE only — never blind-cut mid-sentence!).",
        "- Never insert random/unmatched clips when a scene is missing; mark `MISSING` and ask user.",
        "- Never invent on-screen text outside the provided script/narration.",
        "",
    ])

    # Preserve existing Custom Brand Rules if user added any
    if style_p.exists():
        old = style_p.read_text(encoding="utf-8")
        if "## Custom Brand Rules" in old:
            tail = old.split("## Custom Brand Rules", 1)[1].strip()
            if tail:
                lines.append("## Custom Brand Rules")
                lines.append(tail)
                lines.append("")

    style_p.write_text("\n".join(lines), encoding="utf-8")
    return str(style_p)


def read_channel_style(channel_key: str, channel_meta: dict[str, Any] | None = None) -> dict[str, Any]:
    paths = ensure_channel_files(channel_key, channel_meta)
    return {
        "channel_key": paths["channel_key"],
        "style_path": paths["style_path"],
        "style_md": Path(paths["style_path"]).read_text(encoding="utf-8"),
        "lessons_path": paths["lessons_path"],
        "lessons_md": Path(paths["lessons_path"]).read_text(encoding="utf-8"),
    }


def save_channel_style(channel_key: str, style_md: str) -> dict[str, Any]:
    paths = ensure_channel_files(channel_key)
    Path(paths["style_path"]).write_text(style_md, encoding="utf-8")
    return {"ok": True, "channel_key": paths["channel_key"], "style_path": paths["style_path"]}


def append_channel_lesson(channel_key: str, lesson_text: str) -> dict[str, Any]:
    clean = (lesson_text or "").strip().replace("\n", " ")
    if not clean:
        return {"ok": False, "error": "Lesson text empty."}
    paths = ensure_channel_files(channel_key)
    lp = Path(paths["lessons_path"])
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(lp, "a", encoding="utf-8") as f:
        f.write(f"- [{stamp}] {clean}\n")
    return {"ok": True, "channel_key": paths["channel_key"], "lessons_path": str(lp), "added": clean}


# ---------------------------------------------------------------------------
# v2.2 Self-Strengthening Skill Memory, Delta Learning & Proof-Based Promotion
# ---------------------------------------------------------------------------

MASTERY_LABELS = {0: "Untrained", 1: "Learner", 2: "Consistent", 3: "Mastered (Proven)"}


def get_skill_memory_path(channel_key: str) -> Path:
    return get_channel_dir(channel_key) / "skill_memory.json"


def get_proof_log_path(channel_key: str) -> Path:
    return get_channel_dir(channel_key) / "proof_log.json"


def load_skill_memory(channel_key: str) -> dict[str, Any]:
    p = get_skill_memory_path(channel_key)
    if p.is_file():
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
        except Exception:
            pass
    return {
        "schema_version": "2.2",
        "channel_key": _safe_key(channel_key),
        "mastery_level": 0,
        "mastery_label": MASTERY_LABELS[0],
        "analyzed_refs": [],
        "last_ref_analyzed_date": "",
        "videos_edited_since_last_ref": 0,
        "proof_streak": 0,
        "total_clean_passes": 0,
        "total_failures": 0,
        "last_metrics": {},
    }


def save_skill_memory(channel_key: str, mem: dict[str, Any]) -> str:
    mem["channel_key"] = _safe_key(channel_key)
    lvl = int(mem.get("mastery_level", 0))
    mem["mastery_label"] = MASTERY_LABELS.get(lvl, MASTERY_LABELS[0])
    p = get_skill_memory_path(channel_key)
    p.write_text(json.dumps(mem, indent=2, ensure_ascii=False), encoding="utf-8")
    return str(p)


def find_analyzed_ref(channel_key: str, ref_id: str) -> dict[str, Any] | None:
    """Return existing entry if sha256 or YouTube video ID was already studied (0 tokens!)."""
    rid = (ref_id or "").strip().lower()
    if not rid:
        return None
    mem = load_skill_memory(channel_key)
    for entry in mem.get("analyzed_refs", []):
        eid = str(entry.get("sha256_or_url") or "").strip().lower()
        if eid and (eid == rid or (len(rid) >= 12 and eid.startswith(rid[:12])) or (len(eid) >= 12 and rid.startswith(eid[:12]))):
            return entry
    return None


def _recompute_mastery_level(mem: dict[str, Any]) -> int:
    n_refs = len(mem.get("analyzed_refs", []))
    clean_total = int(mem.get("total_clean_passes", 0))
    streak = int(mem.get("proof_streak", 0))
    if n_refs >= 3 and streak >= 3:
        return 3
    if n_refs >= 2 and clean_total >= 1:
        return 2
    if n_refs >= 1:
        return 1
    return 0


def register_reference_delta(
    channel_key: str,
    ref_id: str,
    profile: dict[str, Any],
    channel_meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Zero-token cache check OR Delta Merge of a NEW reference video into style.md + skill_memory.json."""
    existing = find_analyzed_ref(channel_key, ref_id)
    if existing:
        return {
            "already_studied": True,
            "tokens_wasted": 0,
            "message": "✅ Yeh reference video pehle study ho chuki hai (0 tokens wasted). Distilled style.md load kar raha hoon.",
            "existing_entry": existing,
            "skill_memory": load_skill_memory(channel_key),
        }

    mem = load_skill_memory(channel_key)
    prev = mem.get("last_metrics") or {}
    new_cut = float(profile.get("avg_cut_seconds", 0.0) or 0.0)
    new_duck = float(profile.get("recommended_bgm_duck_db", -19.0) or -19.0)
    new_grade = str(profile.get("recommended_color_grade", ""))
    new_yavg = float((profile.get("signal_stats") or {}).get("yavg", 0.0) or 0.0)

    deltas: list[str] = []
    if prev:
        if prev.get("avg_cut_seconds"):
            dc = round(new_cut - float(prev["avg_cut_seconds"]), 2)
            if abs(dc) >= 0.4:
                deltas.append(f"Pacing shift: {prev['avg_cut_seconds']}s -> {new_cut}s ({dc:+.2f}s/cut)")
        if prev.get("color_grade") and new_grade and prev["color_grade"] != new_grade:
            deltas.append(f"Color grade refined: {prev['color_grade']} -> {new_grade}")
        if prev.get("bgm_duck_db") is not None and abs(new_duck - float(prev["bgm_duck_db"])) >= 0.8:
            deltas.append(f"BGM ducking refined: {prev['bgm_duck_db']} dB -> {new_duck} dB")
        if prev.get("yavg") and abs(new_yavg - float(prev["yavg"])) >= 12.0:
            deltas.append(f"Brightness YAVG updated: {prev['yavg']} -> {new_yavg}")
    else:
        deltas.append(f"Base style locked: {new_cut}s/cut | grade={new_grade} | duck={new_duck} dB")

    summary = "; ".join(deltas) if deltas else "Confirmed existing patterns (consistency strengthened!)."
    today = datetime.now().strftime("%Y-%m-%d")
    entry = {
        "sha256_or_url": ref_id,
        "date": today,
        "avg_cut_seconds": new_cut,
        "color_grade": new_grade,
        "bgm_duck_db": new_duck,
        "summary": summary,
    }
    mem.setdefault("analyzed_refs", []).append(entry)
    mem["last_ref_analyzed_date"] = today
    mem["videos_edited_since_last_ref"] = 0
    mem["last_metrics"] = {
        "avg_cut_seconds": new_cut,
        "color_grade": new_grade,
        "bgm_duck_db": new_duck,
        "yavg": new_yavg,
    }
    mem["mastery_level"] = _recompute_mastery_level(mem)
    mem_path = save_skill_memory(channel_key, mem)

    # Update style.md and append delta history cleanly (never deletes proven rules!)
    style_path = update_style_from_profile(channel_key, profile, channel_meta)
    append_channel_lesson(channel_key, f"DELTA REF #{len(mem['analyzed_refs'])} ({ref_id[:12]}): {summary}")
    return {
        "already_studied": False,
        "tokens_wasted": 0,
        "delta_summary": summary,
        "deltas": deltas,
        "mastery_level": mem["mastery_level"],
        "mastery_label": mem["mastery_label"],
        "style_path": style_path,
        "skill_memory_path": mem_path,
        "skill_memory": mem,
    }


def check_freshness_clock(channel_key: str, max_days: int = 14, max_videos: int = 10) -> dict[str, Any]:
    """Return non-blocking Roman Urdu refresh reminder when >=14 days or >=10 videos since last ref."""
    mem = load_skill_memory(channel_key)
    last_dt_str = str(mem.get("last_ref_analyzed_date") or "").strip()
    vids_since = int(mem.get("videos_edited_since_last_ref", 0))
    days_since = -1
    if last_dt_str:
        try:
            dt = datetime.strptime(last_dt_str[:10], "%Y-%m-%d")
            days_since = max(0, (datetime.now() - dt).days)
        except Exception:
            days_since = -1
    needs_refresh = (days_since >= max_days) or (vids_since >= max_videos)
    reminder = ""
    if needs_refresh:
        d_txt = f"{days_since} din" if days_since >= 0 else "kafi arsa"
        reminder = (
            f"🕒 Skill Refresh Reminder: `{channel_key}` ko {d_txt} / {vids_since} videos ho gayi hain. "
            "Koi 1 latest competitor video de dein taake main apni skill fresh upgrade kar loon (ya current skill par continue karein)."
        )
    return {
        "channel_key": _safe_key(channel_key),
        "needs_refresh": needs_refresh,
        "days_since_last_ref": days_since,
        "videos_edited_since_last_ref": vids_since,
        "analyzed_refs_count": len(mem.get("analyzed_refs", [])),
        "mastery_level": mem.get("mastery_level", 0),
        "mastery_label": mem.get("mastery_label", MASTERY_LABELS[0]),
        "proof_streak": mem.get("proof_streak", 0),
        "reminder_roman_urdu": reminder,
    }


def record_proof_result(
    channel_key: str,
    video_name: str,
    av_drift_sec: float,
    freeze_count: int,
    black_count: int,
    semantic_mismatch_count: int = 0,
    silence_gap_count: int = 0,
    failure_notes: list[str] | None = None,
) -> dict[str, Any]:
    """Log objective Agent 05 verification proof to proof_log.json and update Mastery Level."""
    ck = _safe_key(channel_key)
    first_pass_clean = (
        abs(float(av_drift_sec)) <= 0.15
        and int(freeze_count) == 0
        and int(black_count) == 0
        and int(semantic_mismatch_count) == 0
        and int(silence_gap_count) == 0
    )
    entry = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "video_name": video_name,
        "av_drift_sec": round(float(av_drift_sec), 3),
        "freeze_count": int(freeze_count),
        "black_count": int(black_count),
        "silence_gap_count": int(silence_gap_count),
        "semantic_mismatch_count": int(semantic_mismatch_count),
        "first_pass_clean": first_pass_clean,
    }
    plp = get_proof_log_path(ck)
    logs: list[dict[str, Any]] = []
    if plp.is_file():
        try:
            loaded = json.loads(plp.read_text(encoding="utf-8"))
            if isinstance(loaded, list):
                logs = loaded
        except Exception:
            logs = []
    logs.append(entry)
    plp.write_text(json.dumps(logs, indent=2, ensure_ascii=False), encoding="utf-8")

    mem = load_skill_memory(ck)
    old_lvl = int(mem.get("mastery_level", 0))
    mem["videos_edited_since_last_ref"] = int(mem.get("videos_edited_since_last_ref", 0)) + 1
    if first_pass_clean:
        mem["proof_streak"] = int(mem.get("proof_streak", 0)) + 1
        mem["total_clean_passes"] = int(mem.get("total_clean_passes", 0)) + 1
    else:
        mem["proof_streak"] = 0
        mem["total_failures"] = int(mem.get("total_failures", 0)) + 1
        reason = "; ".join(failure_notes or []) or f"drift={av_drift_sec}s freeze={freeze_count} black={black_count} mismatch={semantic_mismatch_count}"
        append_channel_lesson(ck, f"AGENT 05 FAIL ({video_name}): {reason} — proof_streak reset to 0.")

    mem["mastery_level"] = _recompute_mastery_level(mem)
    save_skill_memory(ck, mem)
    return {
        "ok": True,
        "channel_key": ck,
        "first_pass_clean": first_pass_clean,
        "proof_entry": entry,
        "proof_log_path": str(plp),
        "old_mastery_level": old_lvl,
        "new_mastery_level": mem["mastery_level"],
        "mastery_label": mem["mastery_label"],
        "proof_streak": mem["proof_streak"],
        "analyzed_refs_count": len(mem.get("analyzed_refs", [])),
    }
