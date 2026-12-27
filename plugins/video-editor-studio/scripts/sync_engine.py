"""Zero-Drift Word-Level Sync Engine, Pre-Render Storyboard Builder & Premiere/DaVinci XML Exporter.

Solves:
  - 1-2 minute audio-video drift (locks clips to EXACT Whisper sentence timestamps!)
  - Random clip looping (marks extra slots MISSING instead of looping clip 1!)
  - Slow English mid-word cuts (FFmpeg silencedetect with 0.15s safety buffer!)
  - Blind rendering without review (builds 3-frame-per-clip shot_list.json + HTML storyboard!)
  - Hard re-edits (exports editable FCP7 XML timeline for Premiere Pro / DaVinci Resolve!)
"""

from __future__ import annotations

import hashlib
import html
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any
from urllib.parse import quote
from xml.etree import ElementTree as ET

SCRIPT_DIR = Path(__file__).resolve().parent
STUDIO_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import media_tools as mt  # noqa: E402


def _sha256(path: str | Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _fmt_mmss(sec: float) -> str:
    sec = max(0.0, float(sec))
    m, s = divmod(int(round(sec)), 60)
    return f"{m:02d}:{s:02d}"


def _fmt_srt_ts(sec: float) -> str:
    ms = int(round(max(0.0, sec) * 1000))
    h, rem = divmod(ms, 3600000)
    m, rem = divmod(rem, 60000)
    s, ms_rem = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms_rem:03d}"


def transcribe_with_word_timestamps(
    media_path: str | Path,
    model_name: str = "base",
    language: str = "en",
    force: bool = False,
    initial_prompt: str = "",
) -> dict[str, Any]:
    """Run local faster-whisper (if installed) or openai-whisper with word_timestamps=True, cached by SHA-256."""
    p = Path(media_path)
    if not p.is_file():
        return {"ok": False, "error": f"Audio/video not found: {media_path}", "segments": [], "words": []}

    digest = _sha256(p)
    prompt_clean = (initial_prompt or "").strip()[:1200]
    p_tag = hashlib.sha256(prompt_clean.encode("utf-8")).hexdigest()[:6] if prompt_clean else "noprm"
    cache_dir = STUDIO_ROOT / "workspace" / "transcripts"
    cache_dir.mkdir(parents=True, exist_ok=True)
    cache_file = cache_dir / f"{digest[:16]}_{model_name}_{p_tag}.json"

    if cache_file.is_file() and not force:
        try:
            cached = json.loads(cache_file.read_text(encoding="utf-8"))
            if cached.get("file_sha256") == digest:
                cached["from_cache"] = True
                return cached
        except Exception:
            pass

    segments_out: list[dict[str, Any]] = []
    words_out: list[dict[str, Any]] = []
    engine_used = ""

    # 1. Prefer faster-whisper when available
    try:
        from faster_whisper import WhisperModel  # type: ignore
        wm = WhisperModel(model_name, device="cpu", compute_type="int8")
        fw_kwargs: dict[str, Any] = {"word_timestamps": True, "language": language or None}
        if prompt_clean:
            fw_kwargs["initial_prompt"] = prompt_clean
        raw_segs, _ = wm.transcribe(str(p), **fw_kwargs)
        engine_used = "faster_whisper"
        for seg in raw_segs:
            wlist = []
            for w in (seg.words or []):
                wd = {"word": str(w.word).strip(), "start": round(float(w.start), 3), "end": round(float(w.end), 3)}
                wlist.append(wd)
                words_out.append(wd)
            segments_out.append({
                "start": round(float(seg.start), 3),
                "end": round(float(seg.end), 3),
                "text": str(seg.text).strip(),
                "words": wlist,
            })
    except Exception:
        # 2. Fallback to openai-whisper (installed in this environment!)
        try:
            import whisper  # type: ignore
            model = whisper.load_model(model_name)
            kwargs: dict[str, Any] = {"word_timestamps": True, "fp16": False}
            if language:
                kwargs["language"] = language
            if prompt_clean:
                kwargs["initial_prompt"] = prompt_clean
            result = model.transcribe(str(p), **kwargs)
            engine_used = "openai_whisper"
            for seg in result.get("segments", []):
                wlist = []
                for w in (seg.get("words") or []):
                    wd = {
                        "word": str(w.get("word", "")).strip(),
                        "start": round(float(w.get("start", seg.get("start", 0.0))), 3),
                        "end": round(float(w.get("end", seg.get("end", 0.0))), 3),
                    }
                    wlist.append(wd)
                    words_out.append(wd)
                segments_out.append({
                    "start": round(float(seg.get("start", 0.0)), 3),
                    "end": round(float(seg.get("end", 0.0)), 3),
                    "text": str(seg.get("text", "")).strip(),
                    "words": wlist,
                })
        except Exception as exc:
            return {"ok": False, "error": f"Whisper unavailable: {exc}", "segments": [], "words": []}

    payload: dict[str, Any] = {
        "ok": True,
        "engine": engine_used,
        "model": model_name,
        "file_sha256": digest,
        "source_path": str(p),
        "segments_count": len(segments_out),
        "words_count": len(words_out),
        "segments": segments_out,
        "words": words_out,
        "from_cache": False,
        "cache_file": str(cache_file),
    }
    cache_file.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return payload


def write_srt_from_segments(segments: list[dict[str, Any]], out_srt: str | Path) -> str:
    if not segments:
        return ""
    lines: list[str] = []
    idx = 1
    for seg in segments:
        txt = str(seg.get("text", "")).strip()
        if not txt:
            continue
        lines.append(str(idx))
        lines.append(f"{_fmt_srt_ts(float(seg['start']))} --> {_fmt_srt_ts(float(seg['end']))}")
        lines.append(txt)
        lines.append("")
        idx += 1
    if not lines:
        return ""
    out_p = Path(out_srt)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_text("\n".join(lines), encoding="utf-8")
    return str(out_p)


def detect_safe_speech_bounds(
    clip_path: str | Path,
    duration: float,
    safety_buffer_sec: float = 0.15,
    noise_db: str = "-38dB",
    min_silence_sec: float = 0.30,
) -> dict[str, float]:
    """Use FFmpeg silencedetect to trim ONLY dead leading/trailing silence (keeping 0.15s safety buffer!)."""
    ffmpeg = mt.find_ffmpeg()
    dur = max(0.2, float(duration))
    cmd = [
        ffmpeg, "-i", str(clip_path),
        "-af", f"silencedetect=noise={noise_db}:d={min_silence_sec}",
        "-f", "null", "-",
    ]
    res = mt.run_proc(cmd, timeout=40)
    stderr = res.stderr or ""
    starts = [float(x) for x in re.findall(r"silence_start:\s*([0-9.]+)", stderr)]
    ends = [float(x) for x in re.findall(r"silence_end:\s*([0-9.]+)", stderr)]

    trim_start = 0.0
    trim_end = dur
    if starts and ends and starts[0] <= 0.15:
        trim_start = max(0.0, ends[0] - safety_buffer_sec)
    if starts and (not ends or len(starts) > len(ends) or ends[-1] >= dur - 0.15):
        tail_s = starts[-1]
        if tail_s > trim_start + 0.5:
            trim_end = min(dur, tail_s + safety_buffer_sec)

    if trim_end - trim_start < 0.6:
        trim_start, trim_end = 0.0, dur
    return {
        "trim_start": round(trim_start, 3),
        "trim_end": round(trim_end, 3),
        "keep_duration": round(trim_end - trim_start, 3),
    }


def _extract_three_frames(clip_path: str, duration: float, out_dir: Path, prefix: str, ffmpeg: str) -> list[str]:
    """Extract Start / Mid / End frames of a clip for honest visual matching."""
    out_dir.mkdir(parents=True, exist_ok=True)
    dur = max(float(duration), 0.5)
    pts = [
        ("start", min(0.25, dur * 0.15)),
        ("mid", dur * 0.50),
        ("end", max(0.2, dur * 0.85)),
    ]
    saved: list[str] = []
    for label, ts in pts:
        fp = out_dir / f"{prefix}_{label}.jpg"
        mt.run_proc([
            ffmpeg, "-y", "-ss", f"{ts:.2f}", "-i", clip_path,
            "-frames:v", "1", "-vf", "scale=320:180:force_original_aspect_ratio=decrease,pad=320:180:(ow-iw)/2:(oh-ih)/2",
            "-q:v", "4", str(fp),
        ], timeout=25)
        saved.append(str(fp) if fp.is_file() else "")
    return saved


_STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "into", "your", "have", "been",
    "were", "was", "are", "but", "not", "you", "they", "their", "then", "than", "when",
    "what", "where", "which", "will", "would", "could", "should", "about", "there", "just",
    "very", "some", "more", "over", "after", "before", "only", "also", "here", "does",
}


def _extract_id(name: str) -> str:
    stem = Path(str(name)).stem if ("/" in str(name) or "\\" in str(name) or "." in str(name)) else str(name)
    m = re.search(r"(?:^|[_\-\s])(?:sc|scene|nar|clip|shot|l)[_\-\s]?(\d{1,4})(?:[_\-\s\.]|$)", stem, re.IGNORECASE)
    if m:
        return f"{int(m.group(1)):03d}"
    m2 = re.match(r"^(\d{1,4})(?:[_\-\s]|$)", stem.strip())
    return f"{int(m2.group(1)):03d}" if m2 else ""


def _keywords(text: str) -> set[str]:
    toks = re.findall(r"[a-z0-9]{3,}", (text or "").lower())
    return {t for t in toks if t not in _STOPWORDS}


def _semantic_score(line_text: str, visual_desc: str) -> float:
    a = _keywords(line_text)
    b = _keywords(visual_desc)
    if not a or not b:
        return 0.0
    overlap = len(a & b)
    if overlap == 0:
        return 0.0
    return round(overlap / max(1.0, min(len(a), len(b))), 3)


def match_clips_id_and_semantic(
    segs: list[dict[str, Any]],
    clips: list[dict[str, Any]],
    visual_manifest: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Strict ID-Lock + Visual-First Semantic Sync with Auto-Heal Swaps & Zero Cascade Shift.

    Laws enforced:
      - Quarantines duplicates & Flow 3.1 glitches (WHITE_WASH, SOLID_BLACK, UNEXPECTED_4GRID) BEFORE matching.
      - Strict ID-Lock: SC_048 / l048 matches slot #48 (ID '048') — missing SC_047 leaves ONLY #47 MISSING (zero shift!).
      - Semantic Auto-Heal: If visual_manifest describes clips, auto-swaps misnamed/swapped clips when visual score clearly wins!
      - Flags SEMANTIC_MISMATCH when visual_manifest description clearly contradicts the spoken line.
    """
    manifest_map: dict[str, str] = {}
    for entry in (visual_manifest or {}).get("clips", []) or []:
        cname = str(entry.get("name") or entry.get("clip") or "").strip()
        desc = " ".join(str(entry.get(k, "")) for k in ("description", "visual_description", "subject", "action", "setting", "mood")).strip()
        if cname and desc:
            manifest_map[cname] = desc

    quarantined: list[dict[str, Any]] = []
    usable: list[dict[str, Any]] = []
    for c in clips:
        flags = list(c.get("glitch_flags") or [])
        if any(f in ("WHITE_WASH", "SOLID_BLACK", "UNEXPECTED_4GRID", "DUPLICATE", "FRAME_EXTRACT_FAIL") for f in flags):
            quarantined.append({"clip": c["name"], "flags": flags, "duplicate_of": c.get("duplicate_of", "")})
        else:
            usable.append(c)

    # Check if dataset uses ID-based naming (SC_001, l001, clip_001, etc.)
    by_id: dict[str, dict[str, Any]] = {}
    for c in usable:
        cid = c.get("clip_id") or _extract_id(c.get("name", ""))
        if cid and cid not in by_id:
            by_id[cid] = c
    id_lock_active = len(by_id) >= max(1, int(len(usable) * 0.5))

    assignments: dict[int, dict[str, Any] | None] = {}
    reasons: dict[int, str] = {}
    auto_swapped: list[dict[str, Any]] = []
    mismatches: list[dict[str, Any]] = []

    # Step 1: Assign via Strict ID-Lock (no cascade shift!) or sequential index
    used_names: set[str] = set()
    for idx, seg in enumerate(segs):
        slot_id = _extract_id(seg.get("scene_id", "")) or f"{idx + 1:03d}"
        if id_lock_active:
            cand = by_id.get(slot_id)
            if cand and cand["name"] not in used_names:
                assignments[idx] = cand
                used_names.add(cand["name"])
                reasons[idx] = f"ID-Lock match ({slot_id} -> {cand['name']})."
            else:
                assignments[idx] = None
                reasons[idx] = f"Slot {slot_id} clip MISSING (zero cascade shift — aglay scenes safe!)."
        else:
            if idx < len(usable):
                assignments[idx] = usable[idx]
                used_names.add(usable[idx]["name"])
                reasons[idx] = f"Sequential match ({usable[idx]['name']})."
            else:
                assignments[idx] = None
                reasons[idx] = "No matching clip available — NEVER auto-loop!"

    # Step 2: Semantic Auto-Heal Swap (only when visual_manifest descriptions exist!)
    if manifest_map:
        for i in range(len(segs)):
            ci_cur = assignments.get(i)
            line_i = str(segs[i].get("text", ""))
            cur_score = _semantic_score(line_i, manifest_map.get(ci_cur["name"], "")) if ci_cur else 0.0
            if cur_score >= 0.45:
                continue
            best_j = -1
            best_gain = 0.0
            for j in range(len(segs)):
                if j == i or not assignments.get(j):
                    continue
                cj = assignments[j]
                line_j = str(segs[j].get("text", ""))
                # Score of swapping i <-> j
                new_i = _semantic_score(line_i, manifest_map.get(cj["name"], ""))
                old_j = _semantic_score(line_j, manifest_map.get(cj["name"], ""))
                new_j = _semantic_score(line_j, manifest_map.get(ci_cur["name"], "")) if ci_cur else 0.0
                if new_i >= 0.45 and (new_i - cur_score) >= 0.35 and (new_i + new_j) > (cur_score + old_j + 0.30):
                    gain = (new_i + new_j) - (cur_score + old_j)
                    if gain > best_gain:
                        best_gain = gain
                        best_j = j
            if best_j >= 0:
                cj = assignments[best_j]
                assignments[i], assignments[best_j] = cj, ci_cur
                auto_swapped.append({
                    "slot_a": i + 1,
                    "slot_b": best_j + 1,
                    "clip_moved_to_a": cj["name"],
                    "clip_moved_to_b": ci_cur["name"] if ci_cur else "EMPTY",
                    "note": f"Clip {cj['name']} visually NAR_{i+1:03d} se match hoti thi, auto-swap kar diya.",
                })
                reasons[i] = f"AUTO-SWAPPED from slot #{best_j+1} ({cj['name']} visually matches narration!)."
                reasons[best_j] = f"AUTO-SWAPPED with slot #{i+1}."

        # Step 3: Check residual semantic mismatches after auto-heal
        for i, seg in enumerate(segs):
            ci_cur = assignments.get(i)
            if not ci_cur:
                continue
            desc = manifest_map.get(ci_cur["name"], "")
            if not desc:
                continue
            sc = _semantic_score(str(seg.get("text", "")), desc)
            if sc == 0.0 and len(_keywords(str(seg.get("text", "")))) >= 2:
                mismatches.append({
                    "slot": i + 1,
                    "clip": ci_cur["name"],
                    "spoken_line": str(seg.get("text", ""))[:90],
                    "visual_desc": desc[:90],
                })

    missing_slots = [i + 1 for i in range(len(segs)) if assignments.get(i) is None]
    ru_lines = [
        f"Pre-Flight Human Mistake Report:",
        f"- Clips Scanned: {len(clips)} | Usable: {len(usable)} | Narration Lines: {len(segs)} | Mode: {'ID-Lock' if id_lock_active else 'Sequential'} + {'Visual-Manifest' if manifest_map else 'No Vision Manifest yet'}",
        f"- Auto-Swapped / Fixed: {len(auto_swapped)}",
        f"- Duplicates/Glitches Quarantined: {len(quarantined)}",
        f"- Missing Slots (no cascade shift!): {missing_slots or 'None'}",
        f"- Semantic Mismatches (Red Flags): {len(mismatches)}",
    ]
    return {
        "id_lock_active": id_lock_active,
        "visual_manifest_used": bool(manifest_map),
        "assignments": assignments,
        "reasons": reasons,
        "preflight_report": {
            "clips_scanned": len(clips),
            "clips_usable": len(usable),
            "narration_lines": len(segs),
            "auto_swapped": auto_swapped,
            "quarantined": quarantined,
            "missing_slots": missing_slots,
            "semantic_mismatches": mismatches,
            "summary_roman_urdu": "\n".join(ru_lines),
        },
    }


def build_shot_list(
    channel_key: str,
    niche: str,
    clips_info: dict[str, Any],
    output_dir: str | Path,
    whisper_model: str = "base",
    chunk_minutes: float = 2.0,
    extract_frames: bool = True,
    initial_prompt: str = "",
    visual_manifest: dict[str, Any] | None = None,
    eye_lead_sec: float = 0.10,
    override_segments: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Build Pre-Render Zero-Drift shot_list.json + HTML Storyboard (ID-Lock + Semantic Auto-Heal + Eye-Lead!)."""
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    frames_dir = out_dir / "_shot_frames"
    ffmpeg = mt.find_ffmpeg()
    clips = [c for c in clips_info.get("clips", []) if c.get("has_video") and float(c.get("duration", 0)) > 0.15]
    vo_info = clips_info.get("vo_audio") or {}
    vo_path = vo_info.get("path", "") if isinstance(vo_info, dict) else ""

    shots: list[dict[str, Any]] = []
    transcript_info: dict[str, Any] = {"ok": False, "segments": []}
    missing_count = 0
    preflight_report: dict[str, Any] = {}

    if niche == "faceless" and (override_segments is not None or (vo_path and Path(vo_path).is_file())):
        if override_segments is not None:
            segs = [s for s in override_segments if str(s.get("text", "")).strip()]
            transcript_info = {"ok": True, "engine": "override_segments", "segments": segs}
        else:
            transcript_info = transcribe_with_word_timestamps(vo_path, model_name=whisper_model, initial_prompt=initial_prompt)
            segs = [s for s in transcript_info.get("segments", []) if str(s.get("text", "")).strip()]
        if not segs:
            segs = [{"start": 0.0, "end": float(vo_info.get("duration") or 10.0), "text": "[CHECK NAHI HUA — Whisper transcription empty]"}]

        match_res = match_clips_id_and_semantic(segs, clips, visual_manifest=visual_manifest)
        preflight_report = match_res["preflight_report"]
        mismatch_slots = {m["slot"] for m in preflight_report.get("semantic_mismatches", [])}
        manifest_lookup = {
            str(e.get("name") or e.get("clip") or ""): str(e.get("description") or e.get("visual_description") or "")
            for e in ((visual_manifest or {}).get("clips") or [])
        }
        lead = max(0.0, min(0.15, float(eye_lead_sec)))

        for idx, seg in enumerate(segs):
            st = float(seg["start"])
            en = float(seg["end"])
            next_st = float(segs[idx + 1]["start"]) if idx + 1 < len(segs) else float(vo_info.get("duration") or en)
            # Eye-Lead Cut Rule: cut visual 0.08-0.12s BEFORE spoken keyword (except slot 0)
            slot_start = 0.0 if idx == 0 else max(0.0, st - lead)
            slot_end = max(en, next_st if idx + 1 == len(segs) else max(en, next_st - lead))
            slot_dur = round(max(0.5, slot_end - slot_start), 3)
            part_no = int(slot_start // max(30.0, chunk_minutes * 60.0)) + 1
            clip = match_res["assignments"].get(idx)
            reason = match_res["reasons"].get(idx, "")

            if clip:
                f3 = _extract_three_frames(clip["path"], float(clip["duration"]), frames_dir, f"s{idx+1:03d}", ffmpeg) if (extract_frames and not clip.get("is_still_image")) else ([clip["path"]] if clip.get("is_still_image") else [])
                m_status = "NAHI" if (idx + 1 in mismatch_slots) else "PENDING_REVIEW"
                if m_status == "NAHI":
                    reason = "RED FLAG: Visual description contradicts spoken narration! " + reason
                shots.append({
                    "shot_idx": idx + 1,
                    "scene_id": _extract_id(seg.get("scene_id", "")) or f"{idx + 1:03d}",
                    "part": f"part_{part_no:02d}",
                    "start_sec": round(slot_start, 3),
                    "end_sec": round(slot_end, 3),
                    "duration": slot_dur,
                    "timecode": f"{_fmt_mmss(slot_start)}–{_fmt_mmss(slot_end)}",
                    "english_line": seg["text"],
                    "words": seg.get("words") or [],
                    "roman_urdu_meaning": "",
                    "clip_path": clip["path"],
                    "clip_name": clip["name"],
                    "is_still_image": bool(clip.get("is_still_image", False)),
                    "clip_raw_duration": round(float(clip["duration"]), 3),
                    "trim_start": 0.0,
                    "trim_end": round(min(float(clip["duration"]), slot_dur), 3),
                    "hold_tail_needed": slot_dur > float(clip["duration"]),
                    "frames_3": f3,
                    "clip_visual_summary": manifest_lookup.get(clip["name"], ""),
                    "match_status": m_status,
                    "reason": reason,
                })
            else:
                missing_count += 1
                shots.append({
                    "shot_idx": idx + 1,
                    "scene_id": _extract_id(seg.get("scene_id", "")) or f"{idx + 1:03d}",
                    "part": f"part_{part_no:02d}",
                    "start_sec": round(slot_start, 3),
                    "end_sec": round(slot_end, 3),
                    "duration": slot_dur,
                    "timecode": f"{_fmt_mmss(slot_start)}–{_fmt_mmss(slot_end)}",
                    "english_line": seg["text"],
                    "words": seg.get("words") or [],
                    "roman_urdu_meaning": "",
                    "clip_path": "",
                    "clip_name": "",
                    "is_still_image": False,
                    "clip_raw_duration": 0.0,
                    "trim_start": 0.0,
                    "trim_end": 0.0,
                    "hold_tail_needed": False,
                    "frames_3": [],
                    "clip_visual_summary": "",
                    "match_status": "MISSING",
                    "reason": reason or "No matching clip available — zero cascade shift!",
                })
    else:
        # Slow English mode: preserve every clip's natural speech + silencedetect safe trim (0.15s buffer!)
        cur_t = 0.0
        for idx, clip in enumerate(clips):
            dur = float(clip["duration"])
            bounds = detect_safe_speech_bounds(clip["path"], dur, safety_buffer_sec=0.15) if clip.get("has_audio") else {"trim_start": 0.0, "trim_end": dur, "keep_duration": dur}
            tr = transcribe_with_word_timestamps(clip["path"], model_name=whisper_model) if clip.get("has_audio") else {"ok": False, "segments": []}
            spoken = " ".join(str(s.get("text", "")).strip() for s in tr.get("segments", []) if s.get("text")).strip()
            keep_d = bounds["keep_duration"]
            part_no = int(cur_t // max(30.0, chunk_minutes * 60.0)) + 1
            f3 = _extract_three_frames(clip["path"], dur, frames_dir, f"s{idx+1:03d}", ffmpeg) if extract_frames else []
            shots.append({
                "shot_idx": idx + 1,
                "part": f"part_{part_no:02d}",
                "start_sec": round(cur_t, 3),
                "end_sec": round(cur_t + keep_d, 3),
                "duration": keep_d,
                "timecode": f"{_fmt_mmss(cur_t)}–{_fmt_mmss(cur_t + keep_d)}",
                "english_line": spoken or "[CHECK NAHI HUA — no transcript]",
                "roman_urdu_meaning": "",
                "clip_path": clip["path"],
                "clip_name": clip["name"],
                "clip_raw_duration": round(dur, 3),
                "trim_start": bounds["trim_start"],
                "trim_end": bounds["trim_end"],
                "hold_tail_needed": False,
                "frames_3": f3,
                "clip_visual_summary": "",
                "match_status": "PENDING_REVIEW",
                "reason": "Safe silence-trimmed (0.15s buffer). Confirm dialogue matches frames.",
            })
            cur_t += keep_d

    shot_list = {
        "schema_version": "2.2",
        "created_at": datetime.now().isoformat(),
        "channel_key": channel_key,
        "niche": niche,
        "vo_audio_path": vo_path,
        "approved": False,
        "total_shots": len(shots),
        "missing_clips_count": missing_count,
        "whisper_engine": transcript_info.get("engine", "per_clip"),
        "eye_lead_sec": eye_lead_sec,
        "preflight_report": preflight_report,
        "parts": sorted({s["part"] for s in shots}),
        "shots": shots,
    }
    json_path = out_dir / "shot_list.json"
    json_path.write_text(json.dumps(shot_list, indent=2, ensure_ascii=False), encoding="utf-8")
    html_path = _render_storyboard_html(shot_list, out_dir / "shot_list_preview.html")
    shot_list["shot_list_json"] = str(json_path)
    shot_list["storyboard_html"] = str(html_path)
    return shot_list


def _render_storyboard_html(shot_list: dict[str, Any], out_html: Path) -> Path:
    cards = []
    for s in shot_list.get("shots", []):
        st = s.get("match_status", "PENDING_REVIEW")
        color = "#059669" if st == "HAAN" else ("#DC2626" if st in ("NAHI", "MISSING") else "#D97706")
        bg = "#ECFDF5" if st == "HAAN" else ("#FEF2F2" if st in ("NAHI", "MISSING") else "#FFFBEB")
        imgs = ""
        for f in (s.get("frames_3") or []):
            if f and Path(f).is_file():
                uri = "file:///" + str(Path(f).resolve()).replace("\\", "/")
                imgs += f'<img src="{html.escape(uri)}" alt="frame" />'
            else:
                imgs += '<div class="noimg">NO FRAME</div>'
        if not imgs:
            imgs = '<div class="noimg">MISSING CLIP</div>'
        cards.append(f"""
        <div class="card" style="border-left:5px solid {color}">
          <div class="hd">
            <b>#{s['shot_idx']:03d} · {html.escape(s['timecode'])} ({html.escape(s['part'])})</b>
            <span class="badge" style="background:{bg};color:{color};border-color:{color}">{html.escape(st)}</span>
          </div>
          <div class="frames">{imgs}</div>
          <div class="line"><b>English:</b> {html.escape(s.get('english_line', ''))}</div>
          <div class="line"><b>Roman Urdu:</b> {html.escape(s.get('roman_urdu_meaning') or 'Agent/User fill karega')}</div>
          <div class="meta"><b>Clip:</b> {html.escape(s.get('clip_name') or 'MISSING')} · <b>Dur:</b> {s['duration']}s · {html.escape(s.get('reason', ''))}</div>
          {f'<div class="meta" style="color:#1D4ED8;margin-top:5px;"><b>🎬 Motion Graphic:</b> {html.escape(s["motion_graphic"])}</div>' if s.get("motion_graphic") else ''}
        </div>""")

    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Pre-Render Storyboard — {html.escape(shot_list.get('channel_key',''))}</title>
<style>
  body {{ font-family: "Segoe UI", system-ui, sans-serif; background:#FAF9F6; color:#1C1917; margin:0; padding:18px; }}
  h1 {{ margin:0 0 6px; font-size:20px; }}
  .sub {{ color:#57534E; font-size:13px; margin-bottom:16px; }}
  .card {{ background:#FFF; border:1px solid #E6E2D8; border-radius:12px; padding:12px 14px; margin-bottom:12px; box-shadow:0 2px 8px rgba(0,0,0,0.04); }}
  .hd {{ display:flex; justify-content:space-between; align-items:center; margin-bottom:8px; }}
  .badge {{ padding:3px 9px; border-radius:99px; font-size:11px; font-weight:800; border:1px solid; }}
  .frames {{ display:grid; grid-template-columns:repeat(3,1fr); gap:8px; margin-bottom:8px; }}
  .frames img {{ width:100%; border-radius:7px; border:1px solid #E6E2D8; display:block; }}
  .noimg {{ background:#F3F4F6; color:#6B7280; display:grid; place-items:center; min-height:90px; border-radius:7px; font-size:12px; font-weight:700; }}
  .line {{ font-size:13px; margin:3px 0; }}
  .meta {{ font-size:11.5px; color:#78716C; margin-top:4px; }}
</style></head><body>
<h1>Pre-Render Sync Storyboard — {html.escape(shot_list.get('channel_key',''))}</h1>
<div class="sub">Total Shots: <b>{shot_list.get('total_shots',0)}</b> · Missing Clips: <b>{shot_list.get('missing_clips_count',0)}</b> · Approved: <b>{shot_list.get('approved',False)}</b> · Zero random looping!</div>
{''.join(cards)}
</body></html>"""
    out_html.write_text(page, encoding="utf-8")
    return out_html


def export_fcpxml_v4(recipe: dict[str, Any], out_xml: str | Path) -> str:
    """Export lightweight Premiere Pro / DaVinci Resolve FCP7 XMEML v4 timeline right beside the MP4!"""
    fps = max(1, int(recipe.get("fps", 30)))
    width = int(recipe.get("width", 1920))
    height = int(recipe.get("height", 1080))
    scenes = recipe.get("scenes", [])
    total_frames = int(round(sum(max(0.1, float(s.get("duration", 1.0))) for s in scenes) * fps))

    xmeml = ET.Element("xmeml", version="4")
    seq = ET.SubElement(xmeml, "sequence")
    ET.SubElement(seq, "name").text = f"{recipe.get('channel_key', 'edit')}_timeline"
    ET.SubElement(seq, "duration").text = str(total_frames)
    rate = ET.SubElement(seq, "rate")
    ET.SubElement(rate, "timebase").text = str(fps)
    ET.SubElement(rate, "ntsc").text = "FALSE"

    media = ET.SubElement(seq, "media")
    video = ET.SubElement(media, "video")
    vfmt = ET.SubElement(video, "format")
    sc = ET.SubElement(vfmt, "samplecharacteristics")
    ET.SubElement(sc, "width").text = str(width)
    ET.SubElement(sc, "height").text = str(height)
    vtrack = ET.SubElement(video, "track")

    audio = ET.SubElement(media, "audio")
    atrack1 = ET.SubElement(audio, "track")

    def _file_url(p_str: str) -> str:
        resolved = str(Path(p_str).resolve()).replace("\\", "/")
        if len(resolved) >= 2 and resolved[1] == ":":
            resolved = resolved[0].upper() + resolved[1:]
        return "file://localhost/" + quote(resolved, safe=":/")

    cursor = 0
    for idx, s in enumerate(scenes, start=1):
        cpath = s.get("clip_path", "")
        if not cpath:
            continue
        dur_f = max(1, int(round(float(s.get("duration", 1.0)) * fps)))
        in_f = max(0, int(round(float(s.get("trim_start", 0.0)) * fps)))
        out_f = in_f + dur_f
        clip = ET.SubElement(vtrack, "clipitem", id=f"vclip-{idx}")
        ET.SubElement(clip, "name").text = Path(cpath).name
        ET.SubElement(clip, "duration").text = str(out_f)
        ET.SubElement(clip, "start").text = str(cursor)
        ET.SubElement(clip, "end").text = str(cursor + dur_f)
        ET.SubElement(clip, "in").text = str(in_f)
        ET.SubElement(clip, "out").text = str(out_f)
        fnode = ET.SubElement(clip, "file", id=f"file-{idx}")
        ET.SubElement(fnode, "name").text = Path(cpath).name
        ET.SubElement(fnode, "pathurl").text = _file_url(cpath)
        cursor += dur_f

    vo_path = recipe.get("vo_audio_path", "")
    if vo_path and Path(vo_path).is_file():
        aclip = ET.SubElement(atrack1, "clipitem", id="vo-1")
        ET.SubElement(aclip, "name").text = Path(vo_path).name
        ET.SubElement(aclip, "start").text = "0"
        ET.SubElement(aclip, "end").text = str(total_frames)
        ET.SubElement(aclip, "in").text = "0"
        ET.SubElement(aclip, "out").text = str(total_frames)
        af = ET.SubElement(aclip, "file", id="vo-file-1")
        ET.SubElement(af, "name").text = Path(vo_path).name
        ET.SubElement(af, "pathurl").text = _file_url(vo_path)

    out_p = Path(out_xml)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    xml_bytes = ET.tostring(xmeml, encoding="utf-8", xml_declaration=True)
    out_p.write_bytes(xml_bytes)
    return str(out_p)
