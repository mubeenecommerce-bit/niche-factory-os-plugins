#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Independent Zero-Trust Post-Edit Video QC & Visual Sync Verifier (verify_final_video.py).
NEVER trusts editor's own QC report!

Checks:
  1. Hard Checks (0 tokens — FFmpeg):
     - Silence/gap > 1.5s (exact start-end timestamps)
     - Freeze >= 2.0s (exact timestamps)
     - Black screen >= 0.3s (exact timestamps)
     - Audio vs Video stream duration drift > 0.5s (and vs expected_duration_sec if given)
     - Stuck visual > 10.0s (scene change gap > 10s)
  2. Fresh Local Whisper Transcription of FINAL rendered MP4 audio
  3. Extracts 3 frames (Start / Mid / End) per sentence -> crisp HTML Audit Report
     showing Time | 3 Frames | English Line | Roman Urdu slot | Verdict (HAAN/SHAK/NAHI/CHECK NAHI HUA)
  4. Reference Profile Comparison (cuts/min, loudness dB, brightness YAVG)

Usage:
  python verify_final_video.py --video "path/to/final.mp4" --channel robert --ref "path/to/ref.mp4"
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
STUDIO_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import channel_style_store as cstore  # noqa: E402
import media_tools as mt  # noqa: E402
import style_profiler as sp  # noqa: E402
import sync_engine as se  # noqa: E402


def _fmt_mmss(sec: float) -> str:
    sec = max(0.0, float(sec))
    m, s = divmod(int(round(sec)), 60)
    return f"{m:02d}:{s:02d}"


def _probe_stream_durations(video_path: Path) -> dict[str, float]:
    ffprobe = mt.find_ffprobe()
    res = mt.run_proc([
        ffprobe, "-v", "error", "-show_entries", "stream=codec_type,duration",
        "-show_entries", "format=duration", "-of", "json", str(video_path),
    ], timeout=30)
    out = {"format_dur": 0.0, "video_dur": 0.0, "audio_dur": 0.0}
    try:
        data = json.loads(res.stdout or "{}")
        out["format_dur"] = float((data.get("format") or {}).get("duration") or 0.0)
        for st in data.get("streams") or []:
            d = float(st.get("duration") or 0.0)
            if st.get("codec_type") == "video" and d > 0:
                out["video_dur"] = d
            elif st.get("codec_type") == "audio" and d > 0:
                out["audio_dur"] = d
    except Exception:
        pass
    if out["video_dur"] <= 0:
        out["video_dur"] = out["format_dur"]
    return out


def _detect_hard_issues(video_path: Path, ffmpeg: str, total_dur: float) -> dict[str, Any]:
    # 1. Black (>=0.3s) & Freeze (>=2.0s)
    res_vf = mt.run_proc([
        ffmpeg, "-i", str(video_path),
        "-vf", "blackdetect=d=0.3:pix_th=0.10,freezedetect=n=-60dB:d=2.0",
        "-an", "-f", "null", "-",
    ], timeout=600)
    blacks = [
        {"start": float(m.group(1)), "end": float(m.group(2)), "dur": float(m.group(3))}
        for m in re.finditer(r"black_start:([0-9.]+)\s+black_end:([0-9.]+)\s+black_duration:([0-9.]+)", res_vf.stderr or "")
    ]
    fz_starts = [float(x) for x in re.findall(r"freeze_start:\s*([0-9.]+)", res_vf.stderr or "")]
    fz_durs = [float(x) for x in re.findall(r"freeze_duration:\s*([0-9.]+)", res_vf.stderr or "")]
    freezes: list[dict[str, float]] = []
    for i, s_t in enumerate(fz_starts):
        if i < len(fz_durs):
            freezes.append({"start": round(s_t, 2), "dur": round(fz_durs[i], 2)})
        else:
            dur_t = max(0.0, total_dur - s_t)
            if dur_t >= 2.0:
                freezes.append({"start": round(s_t, 2), "dur": round(dur_t, 2)})

    # 2. Audio silence gaps (>1.5s) + loudness
    res_af = mt.run_proc([
        ffmpeg, "-i", str(video_path),
        "-af", "silencedetect=noise=-40dB:d=1.5,volumedetect",
        "-vn", "-f", "null", "-",
    ], timeout=600)
    sil_starts = [float(x) for x in re.findall(r"silence_start:\s*([0-9.]+)", res_af.stderr or "")]
    sil_ends = [
        (float(m.group(1)), float(m.group(2)))
        for m in re.finditer(r"silence_end:\s*([0-9.]+)\s*\|\s*silence_duration:\s*([0-9.]+)", res_af.stderr or "")
    ]
    gaps: list[dict[str, float]] = []
    for i, (e_t, dur_t) in enumerate(sil_ends):
        s_t = sil_starts[i] if i < len(sil_starts) else max(0.0, e_t - dur_t)
        gaps.append({"start": round(s_t, 2), "end": round(e_t, 2), "dur": round(dur_t, 2)})
    if len(sil_starts) > len(sil_ends):
        s_t = sil_starts[len(sil_ends)]
        dur_t = max(0.0, total_dur - s_t)
        if dur_t >= 1.5:
            gaps.append({"start": round(s_t, 2), "end": round(total_dur, 2), "dur": round(dur_t, 2)})
    mean_m = re.search(r"mean_volume:\s*(-?[0-9.]+)\s*dB", res_af.stderr or "")
    max_m = re.search(r"max_volume:\s*(-?[0-9.]+)\s*dB", res_af.stderr or "")

    # 3. Stuck visual > 10s (scene change interval check)
    res_sc = mt.run_proc([
        ffmpeg, "-i", str(video_path),
        "-vf", "select='gt(scene,0.22)',showinfo",
        "-an", "-f", "null", "-",
    ], timeout=600)
    cut_ts = [0.0]
    for m in re.finditer(r"pts_time:([0-9.]+)", res_sc.stderr or ""):
        t = float(m.group(1))
        if t - cut_ts[-1] >= 0.6:
            cut_ts.append(round(t, 2))
    cut_ts.append(round(total_dur, 2))
    stuck: list[dict[str, float]] = []
    for i in range(1, len(cut_ts)):
        gap = round(cut_ts[i] - cut_ts[i - 1], 2)
        if gap > 10.0:
            stuck.append({"start": cut_ts[i - 1], "end": cut_ts[i], "dur": gap})

    cuts_per_min = round(((len(cut_ts) - 2) / max(total_dur, 1.0)) * 60.0, 1) if len(cut_ts) > 2 else 0.0
    sig = sp._detect_signal_stats(str(video_path), ffmpeg, total_dur)

    return {
        "blacks": blacks,
        "freezes": freezes,
        "silence_gaps": gaps,
        "stuck_visuals_over_10s": stuck,
        "cuts_count": max(0, len(cut_ts) - 2),
        "cuts_per_minute": cuts_per_min,
        "mean_volume_db": float(mean_m.group(1)) if mean_m else -99.0,
        "max_volume_db": float(max_m.group(1)) if max_m else -99.0,
        "signal_stats": sig,
    }


def _overlaps(a0: float, a1: float, b0: float, b1: float) -> bool:
    return a0 < b1 and b0 < a1


def verify_video(
    video_path: str | Path,
    channel_key: str = "",
    reference_video_path: str = "",
    expected_duration_sec: float = 0.0,
    whisper_model: str = "base",
    run_whisper: bool = True,
    max_sentence_rows: int = 120,
    out_dir: str | Path | None = None,
) -> dict[str, Any]:
    vp = Path(video_path)
    if not vp.is_file():
        return {"ok": False, "verdict": "ERROR", "error": f"Final video not found: {video_path}"}

    ffmpeg = mt.find_ffmpeg()
    target_dir = Path(out_dir) if out_dir else vp.parent
    target_dir.mkdir(parents=True, exist_ok=True)
    frames_dir = target_dir / f"_verify_frames_{vp.stem[:20]}"

    sd = _probe_stream_durations(vp)
    total_dur = max(sd["format_dur"], sd["video_dur"], 0.1)
    av_drift = round(abs(sd["video_dur"] - sd["audio_dur"]), 3) if sd["audio_dur"] > 0 else 0.0
    exp_drift = round(abs(total_dur - float(expected_duration_sec)), 3) if expected_duration_sec > 0 else 0.0

    hard = _detect_hard_issues(vp, ffmpeg, total_dur)
    hard_fails: list[str] = []
    if sd["audio_dur"] <= 0.1:
        hard_fails.append("AUDIO_MISSING: Rendered video has no audio stream.")
    if av_drift > 0.5:
        hard_fails.append(f"AV_DRIFT: Video ({sd['video_dur']:.2f}s) vs Audio ({sd['audio_dur']:.2f}s) drift = {av_drift:.2f}s (> 0.5s limit)!")
    if expected_duration_sec > 0 and exp_drift > 0.5:
        hard_fails.append(f"EXPECTED_DRIFT: Actual ({total_dur:.2f}s) vs Expected ({expected_duration_sec:.2f}s) drift = {exp_drift:.2f}s (> 0.5s limit)!")
    if hard["silence_gaps"]:
        hard_fails.append(f"SILENCE_GAP: {len(hard['silence_gaps'])} gap(s) > 1.5s found!")
    if hard["blacks"]:
        hard_fails.append(f"BLACK_FRAME: {len(hard['blacks'])} black segment(s) >= 0.3s found!")
    if hard["freezes"]:
        hard_fails.append(f"FREEZE_FRAME: {len(hard['freezes'])} freeze segment(s) >= 2.0s found!")
    if hard["mean_volume_db"] < -42.0:
        hard_fails.append(f"NEAR_SILENT: mean_volume_db = {hard['mean_volume_db']} dB!")

    # Reference comparison (only against THIS channel's exact SHA-256 locked reference!)
    ref_cmp: dict[str, Any] = {"compared": False}
    if channel_key and reference_video_path and Path(reference_video_path).is_file():
        rprof = sp.resolve_style_profile(channel_key, reference_video_path=reference_video_path, write_channel_style=False)
        rcpm = float(rprof.get("cuts_per_minute", 0.0))
        ry = float((rprof.get("signal_stats") or {}).get("yavg", 0.0))
        rdb = float(rprof.get("audio_mean_db", -16.0))
        ref_cmp = {
            "compared": True,
            "reference_video": reference_video_path,
            "reference_sha256": rprof.get("reference_sha256", ""),
            "ref_cuts_per_min": rcpm,
            "actual_cuts_per_min": hard["cuts_per_minute"],
            "cuts_diff": round(hard["cuts_per_minute"] - rcpm, 1),
            "ref_mean_db": rdb,
            "actual_mean_db": hard["mean_volume_db"],
            "ref_brightness_yavg": ry,
            "actual_brightness_yavg": hard["signal_stats"].get("yavg", 0.0),
        }

    # Fresh Whisper transcript + 3 frames (start / mid / end) per sentence!
    rows: list[dict[str, Any]] = []
    if run_whisper and sd["audio_dur"] > 0.2:
        tr = se.transcribe_with_word_timestamps(vp, model_name=whisper_model)
        segs = tr.get("segments", [])[:max_sentence_rows]
    else:
        segs = []
        # Even without Whisper, extract 8-second interval visual check slots!
        step = 8.0
        t = 0.0
        while t < total_dur and len(segs) < max_sentence_rows:
            segs.append({"start": round(t, 2), "end": round(min(total_dur, t + step), 2), "text": "[CHECK NAHI HUA — Whisper skipped/silent]"})
            t += step

    if not segs:
        segs = [{"start": 0.0, "end": round(total_dur, 2), "text": "[CHECK NAHI HUA — no spoken speech detected]"}]

    for idx, seg in enumerate(segs, start=1):
        s0 = float(seg["start"])
        s1 = max(s0 + 0.4, float(seg["end"]))
        mid = (s0 + s1) / 2.0
        pts = [("start", min(total_dur - 0.1, s0 + 0.15)), ("mid", min(total_dur - 0.1, mid)), ("end", max(0.0, min(total_dur - 0.1, s1 - 0.15)))]
        fpaths: list[str] = []
        for lbl, ts in pts:
            fp = frames_dir / f"v_{idx:03d}_{lbl}.jpg"
            fp.parent.mkdir(parents=True, exist_ok=True)
            mt.run_proc([ffmpeg, "-y", "-ss", f"{max(0.0, ts):.2f}", "-i", str(vp), "-frames:v", "1", "-vf", "scale=320:180:force_original_aspect_ratio=decrease,pad=320:180:(ow-iw)/2:(oh-ih)/2", "-q:v", "4", str(fp)], timeout=25)
            fpaths.append(str(fp) if fp.is_file() else "")

        flags = []
        if any(_overlaps(s0, s1, b["start"], b["end"]) for b in hard["blacks"]):
            flags.append("BLACK")
        if any(_overlaps(s0, s1, f["start"], f["start"] + f["dur"]) for f in hard["freezes"]):
            flags.append("FREEZE")
        if any(_overlaps(s0, s1, g["start"], g["end"]) for g in hard["silence_gaps"]):
            flags.append("GAP>1.5s")
        if any(_overlaps(s0, s1, st["start"], st["end"]) for st in hard["stuck_visuals_over_10s"]):
            flags.append("STUCK>10s")

        if any(f in ("BLACK", "FREEZE", "GAP>1.5s") for f in flags):
            status = "NAHI"
            reason = "Hard defect detected: " + ", ".join(flags)
        elif not all(fpaths):
            status = "CHECK NAHI HUA"
            reason = "One or more frames could not be extracted."
        elif "STUCK>10s" in flags:
            status = "SHAK"
            reason = "Visual unchanged > 10s — check if clip feels static."
        else:
            status = "CHECK NAHI HUA"
            reason = "Technical OK — human/Agent must visually verify frames match English line!"

        rows.append({
            "idx": idx,
            "start_sec": round(s0, 2),
            "end_sec": round(s1, 2),
            "timecode": f"{_fmt_mmss(s0)}–{_fmt_mmss(s1)}",
            "english_line": str(seg.get("text", "")),
            "roman_urdu_meaning": "",
            "frames_3": fpaths,
            "flags": flags,
            "status": status,
            "reason": reason,
        })

    verdict = "RE-EDIT REQUIRED" if hard_fails else "NEEDS_VISUAL_CHECK"
    # v2.2 Self-Proofing Scorecard: record objective proof into channels/<channel_key>/proof_log.json
    proof_result: dict[str, Any] = {}
    if channel_key:
        proof_result = cstore.record_proof_result(
            channel_key=channel_key,
            video_name=vp.name,
            av_drift_sec=av_drift,
            freeze_count=len(hard["freezes"]),
            black_count=len(hard["blacks"]),
            semantic_mismatch_count=0,
            silence_gap_count=len(hard["silence_gaps"]),
            failure_notes=hard_fails,
        )

    report = {
        "ok": True,
        "verified_at": datetime.now().isoformat(),
        "video": str(vp),
        "channel_key": channel_key,
        "verdict": verdict,
        "hard_checks_passed": len(hard_fails) == 0,
        "hard_fails": hard_fails,
        "durations": sd,
        "av_drift_sec": av_drift,
        "expected_duration_sec": expected_duration_sec,
        "expected_drift_sec": exp_drift,
        "metrics": hard,
        "reference_comparison": ref_cmp,
        "proof_scorecard": proof_result,
        "rows_count": len(rows),
        "rows": rows,
    }

    html_path = _write_sync_report_html(report, target_dir / f"{vp.stem}_sync_report.html")
    json_path = target_dir / f"{vp.stem}_sync_verify.json"
    report["sync_report_html"] = str(html_path)
    report["sync_verify_json"] = str(json_path)
    json_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    return report


def _write_sync_report_html(rep: dict[str, Any], out_html: Path) -> Path:
    v_ok = rep.get("hard_checks_passed", False)
    banner_bg = "#ECFDF5" if v_ok else "#FEF2F2"
    banner_fg = "#065F46" if v_ok else "#991B1B"
    fails_html = "".join(f"<li>{html.escape(x)}</li>" for x in (rep.get("hard_fails") or [])) or "<li>Zero hard technical failures! Still inspect frames vs narration below before upload.</li>"

    rc = rep.get("reference_comparison") or {}
    ref_html = (
        f"<div class='ref'><b>Reference Comparison:</b> Cuts/min: Actual <b>{rc['actual_cuts_per_min']}</b> vs Ref <b>{rc['ref_cuts_per_min']}</b> | "
        f"Mean Vol: Actual <b>{rc['actual_mean_db']} dB</b> vs Ref <b>{rc['ref_mean_db']} dB</b> | "
        f"Brightness YAVG: Actual <b>{rc['actual_brightness_yavg']}</b> vs Ref <b>{rc['ref_brightness_yavg']}</b></div>"
        if rc.get("compared") else "<div class='ref'><b>Reference Comparison:</b> No reference video provided for comparison.</div>"
    )

    cards = []
    for r in rep.get("rows", []):
        st = r["status"]
        col = "#059669" if st == "HAAN" else ("#DC2626" if st == "NAHI" else "#B45309")
        bg = "#ECFDF5" if st == "HAAN" else ("#FEF2F2" if st == "NAHI" else "#FFFBEB")
        imgs = "".join(
            f'<img src="file:///{str(Path(f).resolve()).replace(chr(92), "/")}" alt="frame"/>' if (f and Path(f).is_file()) else '<div class="noimg">NO FRAME</div>'
            for f in r.get("frames_3", [])
        )
        cards.append(f"""
        <div class="card" style="border-left:5px solid {col}">
          <div class="hd">
            <b>#{r['idx']:03d} · {html.escape(r['timecode'])}</b>
            <span class="badge" style="background:{bg};color:{col};border-color:{col}">{html.escape(st)}</span>
          </div>
          <div class="frames">{imgs}</div>
          <div class="txt"><b>English Spoken:</b> {html.escape(r['english_line'])}</div>
          <div class="txt"><b>Roman Urdu Matlab:</b> {html.escape(r.get('roman_urdu_meaning') or 'Agent/Reviewer fill karega — frame dekh kar confirm karein!')}</div>
          <div class="meta">{html.escape(r['reason'])}</div>
        </div>""")

    m = rep.get("metrics", {})
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Independent Sync Verify — {html.escape(Path(rep['video']).name)}</title>
<style>
  body {{ font-family:"Segoe UI",system-ui,sans-serif; background:#FAF9F6; color:#1C1917; margin:0; padding:18px; }}
  .banner {{ background:{banner_bg}; color:{banner_fg}; border:2px solid {banner_fg}; border-radius:12px; padding:12px 16px; margin-bottom:12px; }}
  .pills {{ display:flex; flex-wrap:wrap; gap:8px; margin:10px 0; }}
  .pill {{ background:#FFF; border:1px solid #E6E2D8; padding:4px 10px; border-radius:99px; font-size:12px; font-weight:700; }}
  .ref {{ background:#FFFBEB; border:1px solid #FCD34D; border-radius:10px; padding:8px 12px; font-size:12.5px; margin-bottom:12px; }}
  .card {{ background:#FFF; border:1px solid #E6E2D8; border-radius:12px; padding:11px 13px; margin-bottom:10px; }}
  .hd {{ display:flex; justify-content:space-between; align-items:center; margin-bottom:7px; }}
  .badge {{ padding:2.5px 9px; border-radius:99px; font-size:11px; font-weight:800; border:1px solid; }}
  .frames {{ display:grid; grid-template-columns:repeat(3,1fr); gap:7px; margin-bottom:7px; }}
  .frames img {{ width:100%; border-radius:7px; border:1px solid #E6E2D8; }}
  .noimg {{ background:#F3F4F6; min-height:80px; display:grid; place-items:center; font-size:11px; color:#6B7280; border-radius:7px; }}
  .txt {{ font-size:13px; margin:3px 0; }}
  .meta {{ font-size:11.5px; color:#78716C; margin-top:4px; }}
</style></head><body>
<div class="banner">
  <h2 style="margin:0 0 4px;">Independent Zero-Trust Video QC: {html.escape(rep['verdict'])}</h2>
  <div><b>File:</b> {html.escape(rep['video'])}</div>
  <ul style="margin:6px 0 0 18px;font-size:13px;">{fails_html}</ul>
</div>
<div class="pills">
  <span class="pill">Duration: {rep['durations']['format_dur']:.2f}s</span>
  <span class="pill">A/V Drift: {rep['av_drift_sec']:.2f}s</span>
  <span class="pill">Silence Gaps &gt;1.5s: {len(m.get('silence_gaps', []))}</span>
  <span class="pill">Blacks &ge;0.3s: {len(m.get('blacks', []))}</span>
  <span class="pill">Freezes &ge;2.0s: {len(m.get('freezes', []))}</span>
  <span class="pill">Stuck &gt;10s: {len(m.get('stuck_visuals_over_10s', []))}</span>
  <span class="pill">Cuts/Min: {m.get('cuts_per_minute', 0)}</span>
  <span class="pill">Volume: {m.get('mean_volume_db', -99)} dB</span>
</div>
{ref_html}
{''.join(cards)}
</body></html>"""
    out_html.write_text(page, encoding="utf-8")
    return out_html


def main() -> None:
    ap = argparse.ArgumentParser(description="Independent Zero-Trust Final Video QC & Sync Verifier")
    ap.add_argument("--video", required=True, help="Path to rendered MP4")
    ap.add_argument("--channel", default="", help="Channel key (optional, for ref compare)")
    ap.add_argument("--ref", default="", help="Reference video path (optional)")
    ap.add_argument("--expected-dur", type=float, default=0.0, help="Expected duration seconds (optional)")
    ap.add_argument("--whisper-model", default="base", help="Whisper model name (tiny/base/small)")
    ap.add_argument("--no-whisper", action="store_true", help="Skip Whisper and sample every 8s")
    args = ap.parse_args()

    res = verify_video(
        video_path=args.video,
        channel_key=args.channel,
        reference_video_path=args.ref,
        expected_duration_sec=args.expected_dur,
        whisper_model=args.whisper_model,
        run_whisper=not args.no_whisper,
    )
    print(json.dumps({
        "verdict": res.get("verdict"),
        "hard_checks_passed": res.get("hard_checks_passed"),
        "hard_fails": res.get("hard_fails"),
        "av_drift_sec": res.get("av_drift_sec"),
        "sync_report_html": res.get("sync_report_html"),
        "sync_verify_json": res.get("sync_verify_json"),
    }, indent=2, ensure_ascii=False))
    sys.exit(0 if res.get("hard_checks_passed") else 1)


if __name__ == "__main__":
    main()
