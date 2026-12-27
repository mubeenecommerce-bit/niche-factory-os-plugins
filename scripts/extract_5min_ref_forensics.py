"""Extract 180 frames (0:00-5:00) + FFmpeg cut/luma/sat forensics + labeled contact sheets
for all 5 reference MP4s in C:\\Users\\user\\Downloads\\facesl cahenls refern videos.
"""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SRC_DIR = Path(r"C:\Users\user\Downloads\facesl cahenls refern videos")
OUT_ROOT = Path(r"D:\Niche_Factory_Studio\ref_forensics_5min")
OUT_ROOT.mkdir(parents=True, exist_ok=True)


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def probe_video(mp4: Path) -> dict:
    r = run([
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration,size:stream=codec_type,width,height,r_frame_rate",
        "-of", "json", str(mp4),
    ])
    data = json.loads(r.stdout or "{}")
    dur = float(data.get("format", {}).get("duration", 0) or 0)
    size_mb = round(int(data.get("format", {}).get("size", 0) or 0) / (1024 * 1024), 2)
    vstream = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), {})
    fps_raw = vstream.get("r_frame_rate", "30/1")
    num, den = (fps_raw.split("/") + ["1"])[:2]
    fps = round(float(num) / max(float(den), 1.0), 2)
    return {
        "duration_sec": round(dur, 2),
        "size_mb": size_mb,
        "width": int(vstream.get("width", 0) or 0),
        "height": int(vstream.get("height", 0) or 0),
        "fps": fps,
    }


def detect_cuts(mp4: Path, window_sec: float = 300.0, threshold: float = 0.28) -> dict:
    r = run([
        "ffmpeg", "-hide_banner", "-t", str(window_sec), "-i", str(mp4),
        "-vf", f"scale=320:-2,select='gt(scene,{threshold})',showinfo",
        "-f", "null", "-",
    ])
    pts = [float(m.group(1)) for m in re.finditer(r"pts_time:([0-9.]+)", r.stderr)]
    pts = sorted({round(t, 2) for t in pts if 0.2 < t < window_sec})
    hook_cuts = [t for t in pts if t <= 30.0]
    body_cuts = [t for t in pts if t > 30.0]
    body_dur = max(window_sec - 30.0, 1.0)
    # Shot durations across window
    bounds = [0.0] + pts + [window_sec]
    shots = [round(bounds[i + 1] - bounds[i], 2) for i in range(len(bounds) - 1)]
    return {
        "threshold": threshold,
        "total_cuts_5min": len(pts),
        "cuts_per_min": round(len(pts) / (window_sec / 60.0), 2),
        "hook_0_30_cuts": len(hook_cuts),
        "hook_asl_sec": round(30.0 / max(len(hook_cuts) + 1, 1), 2),
        "body_30_300_cuts": len(body_cuts),
        "body_asl_sec": round(body_dur / max(len(body_cuts) + 1, 1), 2),
        "median_shot_sec": round(sorted(shots)[len(shots) // 2], 2) if shots else 0.0,
        "max_shot_sec": max(shots) if shots else 0.0,
        "sample_cut_timestamps": pts[:25],
    }


def extract_180_frames(mp4: Path, frames_dir: Path, window_sec: float = 300.0) -> list[Path]:
    frames_dir.mkdir(parents=True, exist_ok=True)
    # Clear old frames if re-running
    for old in frames_dir.glob("*.jpg"):
        old.unlink()
    fps = 180.0 / max(window_sec, 1.0)  # 0.6 fps -> 180 frames across 300s
    run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-t", str(window_sec), "-i", str(mp4),
        "-vf", f"fps={fps:.4f},scale=480:270:force_original_aspect_ratio=decrease,pad=480:270:(ow-iw)/2:(oh-ih)/2",
        "-q:v", "4", "-frames:v", "180",
        str(frames_dir / "f_%03d.jpg"),
    ])
    return sorted(frames_dir.glob("f_*.jpg"))


def measure_color_stats(frames: list[Path]) -> dict:
    # Sample every 3rd frame (60 frames) using pure PIL (super fast, zero cv2 hang)
    sample = frames[::3] if len(frames) >= 60 else frames
    lumas, sats, dark_pcts, bright_pcts = [], [], [], []
    for p in sample:
        im = Image.open(p).convert("RGB").resize((160, 90))
        hsv = im.convert("HSV")
        gray = im.convert("L")
        g_bytes = list(gray.getdata())
        h_bytes = list(hsv.getdata())
        n = len(g_bytes)
        lumas.append(sum(g_bytes) / n)
        sats.append(sum(px[1] for px in h_bytes) / n)
        dark_pcts.append(100.0 * sum(1 for v in g_bytes if v < 22) / n)
        bright_pcts.append(100.0 * sum(1 for v in g_bytes if v > 225) / n)
    m = lambda arr: round(sum(arr) / max(len(arr), 1), 2)
    return {
        "sampled_frames": len(sample),
        "mean_luma": m(lumas),
        "mean_sat_0_255": m(sats),
        "dark_pct_under_22": m(dark_pcts),
        "bright_pct_over_225": m(bright_pcts),
    }


def make_sheet(frames: list[Path], out_path: Path, title: str, sec_per_frame: float, start_idx: int) -> None:
    # 6 cols x 5 rows = 30 tiles per sheet (cover 30 evenly spaced frames per segment!)
    COLS, ROWS = 6, 5
    TW, TH = 320, 180
    PAD, HDR, LBL = 8, 44, 20
    canvas = Image.new("RGB", (COLS * TW + (COLS + 1) * PAD, HDR + ROWS * (TH + LBL + PAD) + PAD), (10, 16, 28))
    d = ImageDraw.Draw(canvas)
    try:
        fh = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 20)
        fl = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 12)
    except Exception:
        fh = fl = ImageFont.load_default()
    d.text((PAD, 10), title, fill=(241, 245, 249), font=fh)
    # Pick 30 evenly spaced frames from slice
    count = len(frames)
    if count == 0:
        return
    step = max(count / 30.0, 1.0)
    picks = [min(int(i * step), count - 1) for i in range(min(30, count))]
    for pos, rel_i in enumerate(picks):
        r, c = divmod(pos, COLS)
        x = PAD + c * (TW + PAD)
        y = HDR + r * (TH + LBL + PAD)
        im = Image.open(frames[rel_i]).convert("RGB").resize((TW, TH), Image.Resampling.LANCZOS)
        canvas.paste(im, (x, y))
        t_sec = int((start_idx + rel_i) * sec_per_frame)
        ts = f"{t_sec // 60:02d}:{t_sec % 60:02d}"
        d.rectangle([x, y + TH, x + TW, y + TH + LBL], fill=(15, 23, 42))
        d.text((x + 6, y + TH + 3), f"#{start_idx + rel_i + 1:03d}  {ts}", fill=(125, 211, 252), font=fl)
    canvas.save(out_path, quality=88)


def slug_for(mp4: Path) -> str:
    n = mp4.name.lower()
    if "every-superpower" in n:
        return "ref_01_raphexplores"
    if "100 days" in n or "rv" in n:
        return "ref_02_yourimaginarylife"
    if "british-cars" in n or "fatal-flaw" in n:
        return "ref_03_britainslostcars"
    if "(1)" in n:
        return "ref_05_videoplayback_1"
    return "ref_04_videoplayback"


def main() -> None:
    mp4s = sorted(SRC_DIR.glob("*.mp4"))
    print(f"Found {len(mp4s)} MP4 reference videos.")
    all_metrics = {}
    for mp4 in mp4s:
        key = slug_for(mp4)
        vdir = OUT_ROOT / key
        fdir = vdir / "frames"
        print(f"\n=== Processing {key}: {mp4.name} ===")
        info = probe_video(mp4)
        win = min(info["duration_sec"], 300.0) if info["duration_sec"] > 0 else 300.0
        cuts = detect_cuts(mp4, window_sec=win, threshold=0.28)
        frames = extract_180_frames(mp4, fdir, window_sec=win)
        color = measure_color_stats(frames)
        spf = win / max(len(frames), 1)
        # Build 3 contact sheets covering 0-100s, 100-200s, 200-300s (each 60 extracted frames -> 30 tiles)
        make_sheet(frames[:60], vdir / "sheet_1_hook_0_100s.jpg", f"{key} | 0:00–1:40 (Hook+Setup) | {cuts['cuts_per_min']} cuts/min | ASL {cuts['body_asl_sec']}s", spf, 0)
        make_sheet(frames[60:120], vdir / "sheet_2_mid_100_200s.jpg", f"{key} | 1:40–3:20 (Escalation & Graphics)", spf, 60)
        make_sheet(frames[120:180], vdir / "sheet_3_late_200_300s.jpg", f"{key} | 3:20–5:00 (Mid Body & Transitions)", spf, 120)
        all_metrics[key] = {
            "source_file": mp4.name,
            "frames_extracted": len(frames),
            "window_analyzed_sec": round(win, 2),
            "probe": info,
            "cuts": cuts,
            "color": color,
            "sheets": [
                str(vdir / "sheet_1_hook_0_100s.jpg"),
                str(vdir / "sheet_2_mid_100_200s.jpg"),
                str(vdir / "sheet_3_late_200_300s.jpg"),
            ],
        }
        print(f"  Frames: {len(frames)} | Dur: {info['duration_sec']}s ({info['width']}x{info['height']}) | Cuts/5m: {cuts['total_cuts_5min']} (Hook ASL {cuts['hook_asl_sec']}s, Body ASL {cuts['body_asl_sec']}s) | Luma: {color['mean_luma']} Sat: {color['mean_sat_0_255']}")

    out_json = OUT_ROOT / "forensics_metrics.json"
    out_json.write_text(json.dumps(all_metrics, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nALL DONE! Metrics saved to {out_json}")


if __name__ == "__main__":
    main()
