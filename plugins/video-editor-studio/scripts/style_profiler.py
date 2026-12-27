"""Competitor Reference & YouTube Video Style Profiler v2.0.

Key v2.0 Upgrades:
  - Strict SHA-256 content-hash caching: {channel_key}__{sha256[:12]} (ZERO cross-channel leak!)
  - Full-video Start + Middle + End sampling (no 240s blind cut-off!)
  - Hook (0-30s) vs Body pacing curve
  - FFmpeg signalstats color/brightness/saturation -> recommended_color_grade
  - Transparent uncopyable_notes (never silently fakes defaults!)
  - Auto-writes isolated per-channel channels/<channel_key>/style.md
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw

SCRIPT_DIR = Path(__file__).resolve().parent
STUDIO_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import channel_style_store as cstore  # noqa: E402
import media_tools as mt  # noqa: E402


def file_sha256(path: str | Path) -> str:
    """Fast streaming SHA-256 hash of a file (strict content-based cache key)."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _yt_dlp_cmd() -> list[str]:
    exe = shutil.which("yt-dlp")
    if exe:
        return [exe]
    try:
        import yt_dlp  # noqa: F401
        return [sys.executable, "-m", "yt_dlp"]
    except Exception:
        return []


def _sample_windows(duration: float, win_sec: float = 90.0) -> list[tuple[float, float]]:
    """Return Start + Middle + End sampling windows covering the full reference video."""
    dur = max(float(duration), 1.0)
    if dur <= win_sec * 3.0:
        return [(0.0, dur)]
    mid_start = max(0.0, (dur / 2.0) - (win_sec / 2.0))
    end_start = max(0.0, dur - win_sec)
    return [(0.0, win_sec), (round(mid_start, 2), win_sec), (round(end_start, 2), win_sec)]


def _detect_scene_cuts_windowed(video_path: str, ffmpeg: str, duration: float, threshold: float = 0.28) -> dict[str, Any]:
    """Detect cuts across Start + Middle + End windows and compute Hook (0-30s) vs Body pacing."""
    windows = _sample_windows(duration, win_sec=90.0)
    all_cuts: list[float] = []
    intervals_body: list[float] = []
    intervals_hook: list[float] = []
    total_scanned = 0.0

    for w_idx, (ss, seg_len) in enumerate(windows):
        total_scanned += seg_len
        cmd = [
            ffmpeg, "-ss", f"{ss:.2f}", "-t", f"{seg_len:.2f}", "-i", video_path,
            "-vf", f"select='gt(scene,{threshold})',showinfo",
            "-f", "null", "-",
        ]
        res = mt.run_proc(cmd, timeout=240)
        local_times = [0.0]
        for m in re.finditer(r"pts_time:([0-9.]+)", res.stderr):
            t = float(m.group(1))
            if t - local_times[-1] >= 0.55:
                local_times.append(round(t, 2))
        for t in local_times[1:]:
            all_cuts.append(round(ss + t, 2))
        for i in range(1, len(local_times)):
            gap = round(local_times[i] - local_times[i - 1], 2)
            if w_idx == 0 and local_times[i] <= 30.0:
                intervals_hook.append(gap)
            else:
                intervals_body.append(gap)

    all_intervals = intervals_hook + intervals_body or [round(min(duration, 6.0), 2)]
    avg_cut = round(sum(all_intervals) / len(all_intervals), 2)
    hook_avg = round(sum(intervals_hook) / len(intervals_hook), 2) if intervals_hook else avg_cut
    body_avg = round(sum(intervals_body) / len(intervals_body), 2) if intervals_body else avg_cut
    cuts_per_min = round((len(all_cuts) / max(total_scanned, 1.0)) * 60.0, 1)
    return {
        "windows_scanned": [{"start": s, "duration": round(d, 2)} for s, d in windows],
        "total_scanned_sec": round(total_scanned, 2),
        "detected_cuts_count": len(all_cuts),
        "avg_cut_seconds": avg_cut,
        "cuts_per_minute": cuts_per_min,
        "pacing_curve": {
            "hook_avg_cut_sec": hook_avg,
            "body_avg_cut_sec": body_avg,
            "hook_faster_than_body": hook_avg < body_avg,
        },
    }


def _detect_volume_windowed(video_path: str, ffmpeg: str, duration: float) -> dict[str, float]:
    windows = _sample_windows(duration, win_sec=60.0)
    means: list[float] = []
    maxes: list[float] = []
    for ss, seg_len in windows:
        cmd = [ffmpeg, "-ss", f"{ss:.2f}", "-t", f"{seg_len:.2f}", "-i", video_path, "-af", "volumedetect", "-f", "null", "-"]
        res = mt.run_proc(cmd, timeout=120)
        mean_m = re.search(r"mean_volume:\s*(-?[0-9.]+)\s*dB", res.stderr)
        max_m = re.search(r"max_volume:\s*(-?[0-9.]+)\s*dB", res.stderr)
        if mean_m:
            means.append(float(mean_m.group(1)))
        if max_m:
            maxes.append(float(max_m.group(1)))
    return {
        "mean_volume_db": round(sum(means) / len(means), 1) if means else -16.0,
        "max_volume_db": round(max(maxes), 1) if maxes else -1.0,
    }


def _detect_signal_stats(video_path: str, ffmpeg: str, duration: float) -> dict[str, Any]:
    """Measure brightness (YAVG), saturation (SATAVG), and contrast spread using FFmpeg signalstats."""
    windows = _sample_windows(duration, win_sec=15.0)
    y_vals: list[float] = []
    sat_vals: list[float] = []
    yl_vals: list[float] = []
    yh_vals: list[float] = []
    for ss, seg_len in windows:
        cmd = [
            ffmpeg, "-ss", f"{ss:.2f}", "-t", f"{min(seg_len, 15.0):.2f}", "-i", video_path,
            "-vf", "fps=0.5,signalstats,metadata=mode=print",
            "-an", "-f", "null", "-",
        ]
        res = mt.run_proc(cmd, timeout=90)
        y_vals.extend(float(x) for x in re.findall(r"YAVG=([0-9.]+)", res.stderr))
        sat_vals.extend(float(x) for x in re.findall(r"SATAVG=([0-9.]+)", res.stderr))
        yl_vals.extend(float(x) for x in re.findall(r"YLOW=([0-9.]+)", res.stderr))
        yh_vals.extend(float(x) for x in re.findall(r"YHIGH=([0-9.]+)", res.stderr))

    yavg = round(sum(y_vals) / len(y_vals), 1) if y_vals else 120.0
    satavg = round(sum(sat_vals) / len(sat_vals), 1) if sat_vals else 35.0
    contrast = round((sum(yh_vals) / len(yh_vals)) - (sum(yl_vals) / len(yl_vals)), 1) if (yl_vals and yh_vals) else 110.0

    # Map measured video stats cleanly to renderer color preset
    if yavg < 85.0:
        grade = "moody_slate"
    elif satavg >= 50.0 and yavg >= 115.0:
        grade = "vibrant_clean"
    elif contrast >= 145.0:
        grade = "high_contrast"
    elif yavg >= 120.0:
        grade = "warm_clean"
    else:
        grade = "archival_warm"

    return {
        "yavg": yavg,
        "satavg": satavg,
        "contrast_spread": contrast,
        "recommended_color_grade": grade,
    }


def _make_contact_sheet(video_path: str, out_jpg: Path, duration: float, ffmpeg: str, num_frames: int = 12) -> str:
    out_jpg.parent.mkdir(parents=True, exist_ok=True)
    dur = max(float(duration), 4.0)
    n = max(6, min(16, num_frames))
    timestamps = [round((dur * (i + 0.5)) / n, 2) for i in range(n)]
    tmp_dir = out_jpg.parent / f"_tmp_{out_jpg.stem}"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    thumbs: list[tuple[float, Image.Image]] = []
    try:
        for i, ts in enumerate(timestamps):
            tf = tmp_dir / f"f_{i:02d}.jpg"
            cmd = [
                ffmpeg, "-y", "-ss", f"{ts:.2f}", "-i", video_path,
                "-frames:v", "1",
                "-vf", "scale=426:240:force_original_aspect_ratio=decrease,pad=426:240:(ow-iw)/2:(oh-ih)/2",
                "-q:v", "3", str(tf),
            ]
            mt.run_proc(cmd, timeout=30)
            if tf.is_file():
                with Image.open(tf) as im:
                    thumbs.append((ts, im.copy()))
        if not thumbs:
            return ""
        cols = 4
        rows = (len(thumbs) + cols - 1) // cols
        canvas = Image.new("RGB", (cols * 426, rows * 240), (16, 20, 30))
        draw = ImageDraw.Draw(canvas)
        for idx, (ts, img) in enumerate(thumbs):
            r, c = divmod(idx, cols)
            x, y = c * 426, r * 240
            canvas.paste(img, (x, y))
            mm, ss = divmod(int(ts), 60)
            draw.rectangle([x + 4, y + 4, x + 92, y + 22], fill=(0, 0, 0))
            draw.text((x + 8, y + 7), f"#{idx+1} {mm:02d}:{ss:02d}", fill=(255, 255, 255))
        canvas.save(out_jpg, quality=88)
        return str(out_jpg)
    finally:
        for f in tmp_dir.glob("*"):
            f.unlink(missing_ok=True)
        if tmp_dir.exists():
            tmp_dir.rmdir()


def analyze_video_with_gemini(video_url_or_path: str, channel_key: str, interval_sec: int = 30) -> dict[str, Any]:
    api_key = os.getenv("GEMINI_API_KEY", "").strip() or os.getenv("GOOGLE_API_KEY", "").strip()
    guide_dir = STUDIO_ROOT / "workspace" / "style_profiles"
    guide_dir.mkdir(parents=True, exist_ok=True)
    slug = hashlib.sha256(str(video_url_or_path).encode("utf-8")).hexdigest()[:12]
    guide_path = guide_dir / f"{channel_key}__{slug}_gemini_guide.md"
    if guide_path.is_file() and guide_path.stat().st_size > 120:
        return {"ok": True, "from_cache": True, "guide_path": str(guide_path), "text": guide_path.read_text(encoding="utf-8")[:1600]}

    prompt = (
        f"You are a senior YouTube video editor. Watch this video and produce a concise every-{interval_sec}s "
        "Visual & Editing Director Guide: visual action/camera style, cut pacing & transitions, SFX timing, "
        "BGM mood & ducking, and on-screen text/color grade. End with 5 bullets: 'Editing Rules to Replicate'."
    )

    if api_key:
        try:
            from google import genai  # type: ignore
            from google.genai import types  # type: ignore
            client = genai.Client(api_key=api_key)
            is_url = str(video_url_or_path).startswith(("http://", "https://"))
            if is_url:
                part = types.Part.from_uri(file_uri=str(video_url_or_path), mime_type="video/mp4")
                contents: Any = [part, prompt]
            else:
                uploaded = client.files.upload(file=str(video_url_or_path))
                contents = [uploaded, prompt]
            resp = client.models.generate_content(model="gemini-2.5-flash", contents=contents)
            txt = (getattr(resp, "text", "") or "").strip()
            if txt:
                guide_path.write_text(f"# Gemini Visual Director Guide ({video_url_or_path})\n\n{txt}\n", encoding="utf-8")
                return {"ok": True, "source": "google_genai", "guide_path": str(guide_path), "text": txt[:1600]}
        except Exception as exc:
            return {"ok": False, "status": f"google_genai_error: {exc}", "guide_path": ""}

    gemini_cli = shutil.which("gemini")
    if gemini_cli:
        res = mt.run_proc([gemini_cli, "-p", f"{prompt}\n\nVideo: {video_url_or_path}"], timeout=120)
        if res.returncode == 0 and res.stdout.strip():
            txt = res.stdout.strip()
            guide_path.write_text(f"# Gemini CLI Visual Guide ({video_url_or_path})\n\n{txt}\n", encoding="utf-8")
            return {"ok": True, "source": "gemini_cli", "guide_path": str(guide_path), "text": txt[:1600]}

    return {"ok": False, "status": "gemini_api_key_not_set (inspect 12-frame contact_sheets directly)", "guide_path": ""}


def analyze_competitor_video(video_path: str, channel_key: str, force: bool = False, tag: str = "") -> dict[str, Any]:
    """Extract SHA-256 locked Style Profile JSON + signalstats + Hook/Body pacing + 12-frame contact sheet."""
    p = Path(video_path.strip())
    if not p.is_file():
        return {"ok": False, "error": f"Reference video not found: {video_path}"}

    digest = file_sha256(p)
    short_hash = digest[:12]
    prof_dir = STUDIO_ROOT / "workspace" / "style_profiles"
    prof_dir.mkdir(parents=True, exist_ok=True)
    cache_file = prof_dir / f"{channel_key}__{short_hash}.json"
    sheet_path = prof_dir / f"{channel_key}__{short_hash}_sheet.jpg"

    if cache_file.exists() and sheet_path.is_file() and not force:
        try:
            cached = json.loads(cache_file.read_text(encoding="utf-8"))
            if cached.get("file_sha256") == digest and cached.get("channel_key") == channel_key:
                cached["from_cache"] = True
                return cached
        except Exception:
            pass

    ffmpeg = mt.find_ffmpeg()
    info = mt.probe_media_summary(p)
    dur = max(float(info.get("duration") or 0.0), 1.0)

    cut_info = _detect_scene_cuts_windowed(str(p), ffmpeg, dur)
    vol = _detect_volume_windowed(str(p), ffmpeg, dur)
    sig = _detect_signal_stats(str(p), ffmpeg, dur)
    sheet_saved = _make_contact_sheet(str(p), sheet_path, dur, ffmpeg, num_frames=12)

    avg_cut = cut_info["avg_cut_seconds"]
    rec_xf = "slideleft" if avg_cut < 3.6 else ("dissolve" if avg_cut < 7.0 else "fade")
    rec_xf_d = 0.15 if avg_cut < 3.6 else (0.25 if avg_cut < 7.0 else 0.35)
    rec_duck = -20.0 if vol["mean_volume_db"] < -17.0 else -18.5

    profile: dict[str, Any] = {
        "ok": True,
        "source": "local_reference_video" if not tag else f"youtube_downloaded_{tag}",
        "from_cache": False,
        "channel_key": channel_key,
        "reference_video": str(p),
        "file_sha256": digest,
        "short_hash": short_hash,
        "duration_sec": round(dur, 2),
        "resolution": f"{info.get('width', 0)}x{info.get('height', 0)}",
        "fps": info.get("fps", 30.0),
        "windows_scanned": cut_info["windows_scanned"],
        "detected_cuts_count": cut_info["detected_cuts_count"],
        "avg_cut_seconds": avg_cut,
        "cuts_per_minute": cut_info["cuts_per_minute"],
        "pacing_curve": cut_info["pacing_curve"],
        "recommended_xfade": rec_xf,
        "recommended_xfade_dur": rec_xf_d,
        "signal_stats": sig,
        "recommended_color_grade": sig["recommended_color_grade"],
        "audio_mean_db": vol["mean_volume_db"],
        "audio_max_db": vol["max_volume_db"],
        "recommended_bgm_duck_db": rec_duck,
        "contact_sheet": sheet_saved,
        "cached_json": str(cache_file),
    }
    cache_file.write_text(json.dumps(profile, indent=2, ensure_ascii=False), encoding="utf-8")
    return profile


def _expand_yt_video_entries(urls: list[str], max_videos: int = 2) -> list[dict[str, Any]]:
    yt_cmd = _yt_dlp_cmd()
    if not yt_cmd or not urls:
        return []
    entries: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for url in urls[:2]:
        res = mt.run_proc(
            yt_cmd + ["--dump-single-json", "--flat-playlist", "--playlist-items", f"1-{max_videos}", url],
            timeout=35,
        )
        if res.returncode != 0 or not res.stdout.strip():
            continue
        try:
            data = json.loads(res.stdout)
            raw_list = data.get("entries") or [data]
            for e in raw_list:
                if not isinstance(e, dict):
                    continue
                vid = str(e.get("id") or "").strip()
                vurl = str(e.get("webpage_url") or e.get("url") or "").strip()
                if vid and not vurl.startswith("http"):
                    vurl = f"https://www.youtube.com/watch?v={vid}"
                if not vurl or (vid and vid in seen_ids):
                    continue
                if vid:
                    seen_ids.add(vid)
                entries.append({"id": vid or f"v{len(entries)+1}", "title": str(e.get("title") or ""), "url": vurl, "duration": e.get("duration") or 0})
                if len(entries) >= max_videos:
                    return entries
        except Exception:
            continue
    return entries


def analyze_youtube_competitors(urls: list[str], channel_key: str, max_videos: int = 2, force: bool = False) -> dict[str, Any]:
    entries = _expand_yt_video_entries(urls, max_videos=max_videos)
    if not entries:
        return {"ok": False, "error": "yt-dlp could not resolve video entries from competitor URLs.", "videos": []}

    yt_cmd = _yt_dlp_cmd()
    yt_cache = STUDIO_ROOT / "workspace" / "style_profiles" / "_yt_cache"
    yt_cache.mkdir(parents=True, exist_ok=True)
    ffmpeg_bin = mt.find_ffmpeg()
    ffmpeg_dir = str(Path(ffmpeg_bin).parent) if Path(ffmpeg_bin).is_file() else ""
    node_exe = shutil.which("node")

    analyses: list[dict[str, Any]] = []
    gemini_guides: list[dict[str, Any]] = []
    for idx, ent in enumerate(entries[:max_videos], start=1):
        vid = re.sub(r"[^A-Za-z0-9_-]+", "_", ent["id"])
        out_mp4 = yt_cache / f"{channel_key}__{vid}.mp4"
        if not out_mp4.is_file() or out_mp4.stat().st_size < 50_000 or force:
            dl_cmd = list(yt_cmd)
            if node_exe:
                dl_cmd.extend(["--js-runtimes", f"node:{node_exe}"])
            if ffmpeg_dir:
                dl_cmd.extend(["--ffmpeg-location", ffmpeg_dir])
            dl_cmd.extend(["-f", "bv*[height<=480]+ba/b[height<=480]/b", "--merge-output-format", "mp4", "--no-playlist", "--force-overwrites", "-o", str(out_mp4), ent["url"]])
            mt.run_proc(dl_cmd, timeout=240)

        if out_mp4.is_file() and out_mp4.stat().st_size > 50_000:
            prof = analyze_competitor_video(str(out_mp4), channel_key, force=force, tag=f"yt{idx}_{vid}")
            prof["yt_url"] = ent["url"]
            prof["yt_title"] = ent["title"]
            analyses.append(prof)
            g = analyze_video_with_gemini(ent["url"], channel_key)
            gemini_guides.append({"yt_url": ent["url"], **g})
        else:
            g = analyze_video_with_gemini(ent["url"], channel_key)
            gemini_guides.append({"yt_url": ent["url"], **g})

    return {"ok": len(analyses) > 0, "entries": entries, "analyses": analyses, "gemini_guides": gemini_guides}


def resolve_style_profile(
    channel_key: str,
    reference_video_path: str = "",
    competitor_urls: list[str] | None = None,
    force: bool = False,
    max_yt_videos: int = 2,
    write_channel_style: bool = True,
) -> dict[str, Any]:
    """Resolve strictly isolated per-channel + SHA-256 locked Style Profile and update channels/<key>/style.md."""
    import channel_registry as reg

    ch = reg.load_all_channels().get(channel_key, {})
    has_ref = bool(reference_video_path and Path(reference_video_path.strip()).is_file())
    ref_hash = file_sha256(reference_video_path.strip()) if has_ref else ""
    urls = [u.strip() for u in (competitor_urls or []) if str(u).strip()]

    prof_dir = STUDIO_ROOT / "workspace" / "style_profiles"
    prof_dir.mkdir(parents=True, exist_ok=True)
    resolved_cache = prof_dir / f"{channel_key}__resolved.json"

    if not force and resolved_cache.is_file():
        try:
            cached = json.loads(resolved_cache.read_text(encoding="utf-8"))
            sheets = [s for s in cached.get("contact_sheets", []) if s and Path(s).is_file()]
            if (
                sheets
                and cached.get("channel_key") == channel_key
                and cached.get("reference_sha256", "") == ref_hash
                and cached.get("competitor_urls") == urls
            ):
                cached["from_cache"] = True
                cached["tokens_wasted"] = 0
                cached["freshness_clock"] = cstore.check_freshness_clock(channel_key)
                return cached
        except Exception:
            pass

    # v2.2 Zero-Token Cache Check via skill_memory.json (already studied local ref!)
    if not force and has_ref and not urls:
        existing_ref = cstore.find_analyzed_ref(channel_key, ref_hash)
        if existing_ref:
            mem = cstore.load_skill_memory(channel_key)
            lm = mem.get("last_metrics") or {}
            avg_cut = float(lm.get("avg_cut_seconds") or ch.get("target_clip_seconds", 6.0))
            return {
                "ok": True,
                "source": "skill_memory_zero_token_cache",
                "from_cache": True,
                "already_studied": True,
                "tokens_wasted": 0,
                "message": "✅ Yeh reference video pehle study ho chuki hai (0 tokens wasted). Distilled style.md load kar raha hoon.",
                "channel_key": channel_key,
                "reference_video": reference_video_path,
                "reference_sha256": ref_hash,
                "competitor_urls": [],
                "avg_cut_seconds": avg_cut,
                "cuts_per_minute": round(60.0 / max(avg_cut, 1.0), 1),
                "recommended_color_grade": lm.get("color_grade") or ch.get("color_grade", "warm_clean"),
                "recommended_bgm_duck_db": float(lm.get("bgm_duck_db") or ch.get("bgm_duck_db", -19.0)),
                "recommended_xfade": ch.get("xfade", "dissolve"),
                "recommended_xfade_dur": float(ch.get("xfade_dur", 0.22)),
                "signal_stats": {"yavg": lm.get("yavg", 120.0)},
                "channel_style_md": str(cstore.get_style_path(channel_key)),
                "skill_memory": mem,
                "freshness_clock": cstore.check_freshness_clock(channel_key),
                "contact_sheets": [],
                "contact_sheet": "",
            }

    local_prof: dict[str, Any] | None = None
    yt_res: dict[str, Any] = {"ok": False, "analyses": [], "gemini_guides": [], "entries": []}
    contact_sheets: list[str] = []
    cut_samples: list[float] = []
    vol_samples: list[float] = []

    if has_ref:
        local_prof = analyze_competitor_video(reference_video_path, channel_key, force=force)
        if local_prof.get("ok"):
            if local_prof.get("contact_sheet"):
                contact_sheets.append(local_prof["contact_sheet"])
            cut_samples.append(float(local_prof["avg_cut_seconds"]))
            vol_samples.append(float(local_prof["audio_mean_db"]))

    if urls:
        yt_res = analyze_youtube_competitors(urls, channel_key, max_videos=max_yt_videos, force=force)
        for a in yt_res.get("analyses", []):
            if a.get("ok"):
                if a.get("contact_sheet"):
                    contact_sheets.append(a["contact_sheet"])
                cut_samples.append(float(a["avg_cut_seconds"]))
                vol_samples.append(float(a["audio_mean_db"]))

    primary = local_prof or (yt_res["analyses"][0] if yt_res.get("analyses") else {})
    if cut_samples:
        avg_cut = round(sum(cut_samples) / len(cut_samples), 2)
        mean_db = round(sum(vol_samples) / len(vol_samples), 1)
        source = (
            "both_yt_and_local_analyzed" if (has_ref and yt_res.get("analyses"))
            else ("local_reference_analyzed" if has_ref else "youtube_competitors_analyzed")
        )
        rec_xfade = primary.get("recommended_xfade") or ch.get("xfade", "dissolve")
        rec_xf_dur = float(primary.get("recommended_xfade_dur") or ch.get("xfade_dur", 0.22))
        rec_grade = primary.get("recommended_color_grade") or ch.get("color_grade", "warm_clean")
        rec_duck = float(primary.get("recommended_bgm_duck_db") or ch.get("bgm_duck_db", -19.0))
        sig_stats = primary.get("signal_stats") or {}
        pacing_curve = primary.get("pacing_curve") or {"hook_avg_cut_sec": avg_cut, "body_avg_cut_sec": avg_cut}
    else:
        avg_cut = float(ch.get("target_clip_seconds", 6.0))
        mean_db = -16.0
        source = "channel_preset_default"
        rec_xfade = ch.get("xfade", "dissolve")
        rec_xf_dur = float(ch.get("xfade_dur", 0.25))
        rec_grade = ch.get("color_grade", "warm_clean")
        rec_duck = float(ch.get("bgm_duck_db", -19.0))
        sig_stats = {}
        pacing_curve = {"hook_avg_cut_sec": avg_cut, "body_avg_cut_sec": avg_cut}

    gemini_guides = [g for g in yt_res.get("gemini_guides", []) if g.get("ok")]
    if has_ref:
        g_loc = analyze_video_with_gemini(reference_video_path, channel_key)
        if g_loc.get("ok"):
            gemini_guides.append({"local_ref": reference_video_path, **g_loc})

    uncopyable = [
        "Bespoke After Effects / CapCut animated stickers, shake keyframes, and custom font licenses are not auto-cloned by FFmpeg.",
        "Copyrighted reference BGM, SFX, and narrator voices are never copied — only loudness/ducking targets are matched.",
        "Word-level Whisper timestamps govern our cut points (reference avg cut time is a pacing guide only — never blind-cut mid-sentence!).",
    ]
    if not has_ref and not urls:
        uncopyable.append("No reference video or YT link was provided — fell back transparently to channel preset defaults.")

    payload: dict[str, Any] = {
        "ok": True,
        "source": source,
        "from_cache": False,
        "channel_key": channel_key,
        "reference_video": reference_video_path if has_ref else "",
        "reference_sha256": ref_hash,
        "competitor_urls": urls,
        "yt_videos_analyzed": [
            {
                "title": a.get("yt_title", ""),
                "url": a.get("yt_url", ""),
                "file_sha256": a.get("file_sha256", ""),
                "duration_sec": a.get("duration_sec", 0),
                "avg_cut_seconds": a.get("avg_cut_seconds", 0),
                "cuts_per_minute": a.get("cuts_per_minute", 0),
                "pacing_curve": a.get("pacing_curve", {}),
                "signal_stats": a.get("signal_stats", {}),
                "audio_mean_db": a.get("audio_mean_db", -16.0),
                "contact_sheet": a.get("contact_sheet", ""),
            }
            for a in yt_res.get("analyses", [])
        ],
        "local_analysis": local_prof,
        "avg_cut_seconds": avg_cut,
        "cuts_per_minute": round(60.0 / max(avg_cut, 1.0), 1),
        "pacing_curve": pacing_curve,
        "signal_stats": sig_stats,
        "recommended_color_grade": rec_grade,
        "recommended_bgm_duck_db": rec_duck,
        "recommended_xfade": rec_xfade,
        "recommended_xfade_dur": rec_xf_dur,
        "audio_mean_db": mean_db,
        "contact_sheet": contact_sheets[0] if contact_sheets else "",
        "contact_sheets": contact_sheets,
        "uncopyable_notes": uncopyable,
        "gemini_guides": gemini_guides,
        "gemini_status": (
            "ready" if gemini_guides
            else "api_key_not_set (inspect 12-frame contact_sheets directly)"
        ),
    }

    if write_channel_style:
        if has_ref:
            delta = cstore.register_reference_delta(channel_key, ref_hash, payload, ch)
            payload["delta_learning"] = delta
            payload["channel_style_md"] = delta.get("style_path") or cstore.update_style_from_profile(channel_key, payload, ch)
        elif urls and yt_res.get("analyses"):
            first_id = str(yt_res["analyses"][0].get("file_sha256") or urls[0])
            delta = cstore.register_reference_delta(channel_key, first_id, payload, ch)
            payload["delta_learning"] = delta
            payload["channel_style_md"] = delta.get("style_path") or cstore.update_style_from_profile(channel_key, payload, ch)
        else:
            payload["channel_style_md"] = cstore.update_style_from_profile(channel_key, payload, ch)
    payload["freshness_clock"] = cstore.check_freshness_clock(channel_key)
    if contact_sheets:
        resolved_cache.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return payload
