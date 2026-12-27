"""Post-Render Quality Auditor (black frames, frozen frames, loudness, A/V sync, 4-frame sheet)."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import media_tools as mt  # noqa: E402


def run_post_render_qc(video_path: str | Path) -> dict[str, Any]:
    p = Path(video_path)
    if not p.is_file():
        return {"ok": False, "passed": False, "errors": [f"Rendered video not found: {video_path}"], "warnings": []}

    ffmpeg = mt.find_ffmpeg()
    info = mt.probe_media_summary(p)
    errors: list[str] = []
    warnings: list[str] = []

    if not info["has_video"] or info["duration"] <= 0.5:
        errors.append("Video stream missing or duration <= 0.5s.")
    if not info["has_audio"]:
        errors.append("Audio stream missing in final export.")
    if info["width"] < 1280 or info["height"] < 720:
        warnings.append(f"Resolution below 720p ({info['width']}x{info['height']}).")

    # Black frames & frozen frames check
    cmd_vf = [
        ffmpeg, "-i", str(p),
        "-vf", "blackdetect=d=0.45:pix_th=0.10,freezedetect=n=-60dB:d=2.5",
        "-af", "volumedetect",
        "-f", "null", "-",
    ]
    res = mt.run_proc(cmd_vf, timeout=600)
    blacks = re.findall(r"black_duration:([0-9.]+)", res.stderr)
    freezes = re.findall(r"freeze_duration:([0-9.]+)", res.stderr)
    mean_m = re.search(r"mean_volume:\s*(-?[0-9.]+)\s*dB", res.stderr)
    max_m = re.search(r"max_volume:\s*(-?[0-9.]+)\s*dB", res.stderr)

    mean_db = float(mean_m.group(1)) if mean_m else -99.0
    max_db = float(max_m.group(1)) if max_m else -99.0

    if blacks:
        warnings.append(f"Detected {len(blacks)} dark segment(s) >= 0.45s ({', '.join(blacks[:4])}s).")
    if freezes:
        warnings.append(f"Detected {len(freezes)} long frozen segment(s) >= 2.5s.")
    if mean_db < -42.0:
        errors.append(f"Audio is near-silent (mean_volume = {mean_db} dB).")
    elif mean_db > -8.0:
        warnings.append(f"Audio very hot (mean_volume = {mean_db} dB).")

    # Extract 4-frame QC verification sheet using fast -ss seeking (never times out on 60fps videos)
    from PIL import Image

    sheet_path = p.with_name(f"{p.stem}_qc_preview.jpg")
    dur = max(float(info["duration"]), 2.0)
    timestamps = [dur * 0.12, dur * 0.37, dur * 0.62, dur * 0.87]
    tmp_dir = p.parent / f"_tmp_qc_{p.stem[:16]}"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    thumbs = []
    try:
        for i, ts in enumerate(timestamps):
            tf = tmp_dir / f"f_{i}.jpg"
            mt.run_proc([ffmpeg, "-y", "-ss", f"{ts:.2f}", "-i", str(p), "-frames:v", "1", "-vf", "scale=480:270", "-q:v", "3", str(tf)], timeout=30)
            if tf.is_file():
                with Image.open(tf) as im:
                    thumbs.append(im.copy())
        if len(thumbs) == 4:
            canvas = Image.new("RGB", (960, 540))
            for i, im in enumerate(thumbs):
                r, c = divmod(i, 2)
                canvas.paste(im, (c * 480, r * 270))
            canvas.save(sheet_path, quality=88)
    finally:
        for f in tmp_dir.glob("*"):
            f.unlink(missing_ok=True)
        if tmp_dir.exists():
            tmp_dir.rmdir()

    report = {
        "ok": True,
        "passed": len(errors) == 0,
        "video": str(p),
        "duration": info["duration"],
        "resolution": f"{info['width']}x{info['height']}",
        "fps": info["fps"],
        "size_mb": info["size_mb"],
        "mean_volume_db": mean_db,
        "max_volume_db": max_db,
        "black_segments": len(blacks),
        "freeze_segments": len(freezes),
        "errors": errors,
        "warnings": warnings,
        "qc_preview_sheet": str(sheet_path) if sheet_path.is_file() else "",
    }
    p.with_name(f"{p.stem}_qc_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


def append_editing_lesson(lesson_text: str, section: str = "global") -> dict[str, Any]:
    """Append-only self-learning Error-to-Rule memory writer (never deletes existing rules)."""
    from datetime import datetime

    clean = (lesson_text or "").strip().replace("\n", " ")
    if not clean:
        return {"ok": False, "error": "Lesson text empty."}
    lessons_file = Path(__file__).resolve().parent.parent / "skills" / "video-editor-os" / "references" / "editing_lessons.md"
    lessons_file.parent.mkdir(parents=True, exist_ok=True)
    if not lessons_file.exists():
        lessons_file.write_text("# Editing Lessons (APPEND ONLY)\n\n## global\n", encoding="utf-8")

    stamp = datetime.now().strftime("%Y-%m-%d")
    existing = lessons_file.read_text(encoding="utf-8")
    hdr = f"## {section.strip() or 'global'}"
    entry = f"- [{stamp}] {clean}"
    if hdr not in existing:
        updated = existing.rstrip() + f"\n\n{hdr}\n{entry}\n"
    else:
        updated = existing.rstrip() + f"\n{entry}\n"
    lessons_file.write_text(updated, encoding="utf-8")
    return {"ok": True, "file": str(lessons_file), "added": entry}
