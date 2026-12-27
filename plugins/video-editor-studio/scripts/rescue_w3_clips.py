"""1-Click Week 3 Clip Rescue Engine (v5.2/v6.0) — Rescue Existing Raw Clips WITHOUT Regenerating!

Modes:
  - BL_RESCUE (Born in Lore):
      Detects dark-blob silhouette tail drop on 8s clips (mean luma collapse in final 2.0s),
      trims last 1.8s, and splits the remaining clean clip into 2 fast-cut beats:
        • Beat A: 1.0x Wide Frame (~2.8s)
        • Beat B: 1.28x Punch-In Crop (~2.8s)
      Turns slow 12.0s raw ASL straight into punchy ~2.8s ASL with ZERO extra Flow credits!

  - TO_RESCUE (The Opening):
      Applies 1.06x edge safety crop (kills left-edge "1000-34/38" film counter leaks) +
      filmic desaturation/gamma grade (eq=saturation=0.68:gamma=1.18:contrast=0.98) +
      2% subtle 35mm film grain (masks Low-Priority white dots!).
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

MEDIA_EXTS = {".mp4", ".mov", ".mkv", ".webm"}

BL_AUTO_GRADE = "eq=contrast=1.08:gamma=0.90,vignette=PI/6,noise=alls=5:allf=t+u"
TO_RESCUE_GRADE = (
    "scale=iw*1.06:ih*1.06,crop=1920:1080,"
    "eq=saturation=0.68:gamma=1.18:contrast=0.98,"
    "noise=alls=5:allf=t+u,format=yuv420p,setsar=1"
)
FF_RESCUE_GRADE = (
    "scale=iw*1.04:ih*1.04,crop=1920:1080,"
    "eq=saturation=0.84:gamma=1.02,"
    "noise=alls=6:allf=t+u,format=yuv420p,setsar=1"
)
BB_RESCUE_GRADE = (
    "eq=saturation=0.78:gamma=1.12,"
    "curves=all='0/0.086 0.5/0.52 1/1',"
    "noise=alls=5:allf=t+u,format=yuv420p,setsar=1"
)


def _probe_duration(path: Path) -> float:
    cmd = [
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path),
    ]
    try:
        out = subprocess.check_output(cmd, text=True, stderr=subprocess.DEVNULL, timeout=15).strip()
        return float(out)
    except Exception:
        return 0.0


def _detect_dark_blob_tail(path: Path, dur: float) -> dict[str, Any]:
    """Compare mean luma of middle body vs last 1.8s using OpenCV if installed."""
    result = {"detected_tail_drop": False, "body_luma": None, "tail_luma": None}
    if dur < 4.5:
        return result
    try:
        import cv2  # type: ignore
        cap = cv2.VideoCapture(str(path))
        fps = cap.get(cv2.CAP_PROP_FPS) or 24.0
        body_samples = []
        tail_samples = []
        for t in (dur * 0.3, dur * 0.5, max(0.5, dur - 2.4)):
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(t * fps))
            ok, frame = cap.read()
            if ok:
                body_samples.append(float(frame.mean()))
        for t in (max(0.5, dur - 1.5), max(0.5, dur - 0.8), max(0.5, dur - 0.25)):
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(t * fps))
            ok, frame = cap.read()
            if ok:
                tail_samples.append(float(frame.mean()))
        cap.release()
        if body_samples and tail_samples:
            b = sum(body_samples) / len(body_samples)
            tl = sum(tail_samples) / len(tail_samples)
            result["body_luma"] = round(b, 1)
            result["tail_luma"] = round(tl, 1)
            if tl < b * 0.58 or tl < 28.0:
                result["detected_tail_drop"] = True
    except Exception:
        pass
    return result


def build_plan(input_dir: Path, output_dir: Path, mode: str, tail_trim: float = 1.8, split_sec: float = 2.8) -> dict[str, Any]:
    clips = sorted(p for p in input_dir.iterdir() if p.is_file() and p.suffix.lower() in MEDIA_EXTS)
    actions: list[dict[str, Any]] = []
    for c in clips:
        dur = _probe_duration(c)
        if mode == "BL_RESCUE":
            clean_dur = max(2.0, round(dur - tail_trim, 3)) if dur > 0 else 5.6
            tail_info = _detect_dark_blob_tail(c, dur) if dur > 0 else {}
            grade = BL_AUTO_GRADE if (tail_info.get("body_luma") or 0) > 130 else "noise=alls=4:allf=t+u"
            b_start = min(split_sec, max(0.0, clean_dur - 1.5))
            b_dur = max(1.2, round(min(split_sec, clean_dur - b_start), 3))
            actions.append({
                "source": str(c),
                "source_dur_sec": round(dur, 2),
                "tail_trim_sec": tail_trim,
                "clean_dur_sec": clean_dur,
                "tail_blob_check": tail_info,
                "cut_a": {
                    "out": str(output_dir / f"{c.stem}_A_wide.mp4"),
                    "cmd": [
                        "ffmpeg", "-y", "-ss", "0", "-t", f"{min(split_sec, clean_dur):.3f}", "-i", str(c),
                        "-vf", f"scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,{grade},format=yuv420p,setsar=1",
                        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-an",
                        str(output_dir / f"{c.stem}_A_wide.mp4"),
                    ],
                },
                "cut_b": {
                    "out": str(output_dir / f"{c.stem}_B_punch128.mp4"),
                    "cmd": [
                        "ffmpeg", "-y", "-ss", f"{b_start:.3f}", "-t", f"{b_dur:.3f}", "-i", str(c),
                        "-vf", f"scale=2458:1382:force_original_aspect_ratio=increase,crop=1920:1080,{grade},format=yuv420p,setsar=1",
                        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-an",
                        str(output_dir / f"{c.stem}_B_punch128.mp4"),
                    ],
                },
            })
        elif mode == "TO_RESCUE":
            out = output_dir / f"{c.stem}_TO_rescued.mp4"
            actions.append({
                "source": str(c),
                "source_dur_sec": round(dur, 2),
                "out": str(out),
                "cmd": [
                    "ffmpeg", "-y", "-i", str(c),
                    "-vf", TO_RESCUE_GRADE,
                    "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-c:a", "copy",
                    str(out),
                ],
            })
        elif mode == "FF_RESCUE":
            out = output_dir / f"{c.stem}_FF_rescued.mp4"
            actions.append({
                "source": str(c),
                "source_dur_sec": round(dur, 2),
                "out": str(out),
                "cmd": [
                    "ffmpeg", "-y", "-i", str(c),
                    "-vf", FF_RESCUE_GRADE,
                    "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-c:a", "copy",
                    str(out),
                ],
            })
        elif mode == "BB_RESCUE":
            out = output_dir / f"{c.stem}_BB_rescued.mp4"
            actions.append({
                "source": str(c),
                "source_dur_sec": round(dur, 2),
                "out": str(out),
                "cmd": [
                    "ffmpeg", "-y", "-i", str(c),
                    "-vf", BB_RESCUE_GRADE,
                    "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-c:a", "copy",
                    str(out),
                ],
            })
    return {
        "mode": mode,
        "input_dir": str(input_dir),
        "output_dir": str(output_dir),
        "clips_found": len(clips),
        "tail_trim_sec": tail_trim if mode == "BL_RESCUE" else 0.0,
        "split_sec": split_sec if mode == "BL_RESCUE" else 0.0,
        "actions": actions,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="1-Click Week 3 Clip Rescue Script (Zero Extra Flow Credits)")
    ap.add_argument("--mode", required=True, choices=["BL_RESCUE", "TO_RESCUE", "FF_RESCUE", "BB_RESCUE"])
    ap.add_argument("--input-dir", required=True)
    ap.add_argument("--output-dir", required=True)
    ap.add_argument("--tail-trim", type=float, default=1.8)
    ap.add_argument("--split-sec", type=float, default=2.8)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    out_dir = Path(args.output_dir)
    if not in_dir.exists():
        print(json.dumps({"ok": False, "error": f"Input dir not found: {in_dir}"}))
        sys.exit(1)

    plan = build_plan(in_dir, out_dir, args.mode, args.tail_trim, args.split_sec)
    if args.dry_run:
        print(json.dumps({"ok": True, "dry_run": True, **plan}, indent=2))
        return

    out_dir.mkdir(parents=True, exist_ok=True)
    rendered = 0
    errors: list[str] = []
    for act in plan["actions"]:
        cmds = [act["cut_a"]["cmd"], act["cut_b"]["cmd"]] if args.mode == "BL_RESCUE" else [act["cmd"]]
        for cmd in cmds:
            proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
            if proc.returncode == 0:
                rendered += 1
            else:
                errors.append(proc.stderr[-300:])

    print(json.dumps({"ok": len(errors) == 0, "rendered_files": rendered, "errors": errors[:5], "mode": args.mode}, indent=2))
    sys.exit(0 if len(errors) == 0 else 1)


if __name__ == "__main__":
    main()
