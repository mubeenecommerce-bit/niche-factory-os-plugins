"""Extract first 2-minute (0:00-2:00) competitor keyframes via ffmpeg."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


def check_dependencies() -> dict[str, bool]:
    yt_dlp_ok = shutil.which("yt-dlp") is not None
    if not yt_dlp_ok:
        try:
            import yt_dlp  # noqa: F401
            yt_dlp_ok = True
        except Exception:
            yt_dlp_ok = False
    status = {
        "ffmpeg": shutil.which("ffmpeg") is not None,
        "ffprobe": shutil.which("ffprobe") is not None,
        "yt_dlp": yt_dlp_ok,
    }
    try:
        import faster_whisper  # noqa: F401
        status["faster_whisper"] = True
    except Exception:
        status["faster_whisper"] = False
    return status


def get_video_duration(video_path: Path) -> float:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration",
        "-of",
        "default=noprint_wrappers=1:nokey=1",
        str(video_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    try:
        return float(proc.stdout.strip())
    except ValueError:
        return 0.0


def extract_frames(video_path: Path, out_dir: Path, pace_seconds: float = 3.0, max_seconds: float = 120.0) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("comp_*.jpg"):
        old.unlink()

    pattern = out_dir / "comp_%03d.jpg"
    fps_expr = f"1/{pace_seconds}"
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(video_path),
        "-t",
        str(max_seconds),
        "-vf",
        f"fps={fps_expr},scale=960:-2",
        "-q:v",
        "3",
        str(pattern),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed:\n{proc.stderr[-800:]}")
    return sorted(out_dir.glob("comp_*.jpg"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract first 2-min competitor keyframes")
    parser.add_argument("--video", required=False, default="", help="Local reference video path")
    parser.add_argument("--out", required=False, default="", help="Output folder for competitor frames")
    parser.add_argument("--pace", type=float, default=3.0, help="Seconds per frame (3=40 frames, 6=20 frames)")
    parser.add_argument("--seconds", type=float, default=120.0, help="Duration to extract (default 120s)")
    parser.add_argument("--check", action="store_true", help="Only check installed media dependencies")
    args = parser.parse_args()

    deps = check_dependencies()
    if args.check:
        print(json.dumps(deps, indent=2))
        return

    if not args.video or not args.out:
        print("ERROR: Provide --video and --out (or use --check).", file=sys.stderr)
        sys.exit(2)

    if not deps["ffmpeg"]:
        print("ERROR: ffmpeg not found on PATH.", file=sys.stderr)
        sys.exit(1)

    video = Path(args.video)
    if not video.exists():
        print(f"ERROR: Video not found: {video}", file=sys.stderr)
        sys.exit(1)

    out_dir = Path(args.out)
    dur = get_video_duration(video)
    frames = extract_frames(video, out_dir, pace_seconds=args.pace, max_seconds=args.seconds)
    meta = {
        "video": str(video),
        "total_video_duration_sec": round(dur, 2),
        "extracted_window_sec": min(dur, args.seconds) if dur else args.seconds,
        "pace_seconds": args.pace,
        "frame_count": len(frames),
        "dependencies": deps,
    }
    (out_dir / "_forensics_meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(f"OK: Extracted {len(frames)} frames into {out_dir}")


if __name__ == "__main__":
    main()
