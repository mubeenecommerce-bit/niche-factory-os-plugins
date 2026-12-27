"""Low-token Worker Clip Inspector + Contact Sheet Builder + Music Library Tagger."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw

SCRIPT_DIR = Path(__file__).resolve().parent
STUDIO_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import media_tools as mt  # noqa: E402
import sfx_generator as sfx_gen  # noqa: E402

VIDEO_EXTS = {".mp4", ".mov", ".mkv", ".webm", ".avi", ".m4v"}
AUDIO_EXTS = {".mp3", ".wav", ".m4a", ".flac", ".ogg", ".aac"}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}

_SCENE_ID_RE = re.compile(r"(?:^|[_\-\s])(?:sc|scene|nar|clip|shot|l)[_\-\s]?(\d{1,4})(?:[_\-\s\.]|$)", re.IGNORECASE)


def extract_clip_id(name_or_text: str) -> str:
    """Extract canonical numeric ID (e.g. 'SC_048' / 'l048' / 'clip_48.mp4' -> '048'), or '' if none."""
    stem = Path(str(name_or_text)).stem if ("/" in str(name_or_text) or "\\" in str(name_or_text) or "." in str(name_or_text)) else str(name_or_text)
    m = _SCENE_ID_RE.search(stem)
    if m:
        return f"{int(m.group(1)):03d}"
    m2 = re.match(r"^(\d{1,4})(?:[_\-\s]|$)", stem.strip())
    if m2:
        return f"{int(m2.group(1)):03d}"
    return ""


def compute_phash(img: Image.Image) -> str:
    """Pure-PIL 64-bit perceptual difference hash (dHash) returned as 16-char hex string."""
    gray = img.convert("L").resize((9, 8), Image.Resampling.BILINEAR)
    px = list(gray.getdata())
    bits = 0
    for row in range(8):
        base = row * 9
        for col in range(8):
            bits = (bits << 1) | (1 if px[base + col] > px[base + col + 1] else 0)
    return f"{bits:016x}"


def phash_distance(h1: str, h2: str) -> int:
    if not h1 or not h2 or len(h1) != len(h2):
        return 64
    return (int(h1, 16) ^ int(h2, 16)).bit_count()


def _detect_4grid_layout(img: Image.Image) -> bool:
    """Heuristic check for Flow 3.1 accidental 2x2 4-grid split-frame crossbars (solid white/black center lines)."""
    gray = img.convert("L").resize((160, 90), Image.Resampling.BILINEAR)
    w, h = gray.size
    px = gray.load()
    mid_x = w // 2
    mid_y = h // 2
    col_vals = [px[mid_x, y] for y in range(h)]
    row_vals = [px[x, mid_y] for x in range(w)]
    # Compare center divider vs adjacent offset bands
    adj_col = [px[min(w - 1, mid_x + 6), y] for y in range(h)]
    adj_row = [px[x, min(h - 1, mid_y + 6)] for x in range(w)]
    col_mean, col_adj = sum(col_vals) / len(col_vals), sum(adj_col) / len(adj_col)
    row_mean, row_adj = sum(row_vals) / len(row_vals), sum(adj_row) / len(adj_row)
    col_std = (sum((v - col_mean) ** 2 for v in col_vals) / len(col_vals)) ** 0.5
    row_std = (sum((v - row_mean) ** 2 for v in row_vals) / len(row_vals)) ** 0.5
    flat_lines = col_std < 12.0 and row_std < 12.0
    contrast_v = abs(col_mean - col_adj) >= 35.0
    contrast_h = abs(row_mean - row_adj) >= 35.0
    extreme_line = (col_mean <= 24 or col_mean >= 232) and (row_mean <= 24 or row_mean >= 232)
    return bool(flat_lines and extreme_line and contrast_v and contrast_h)


def detect_frame_glitches(img: Image.Image) -> dict[str, Any]:
    """Check a PIL frame for Flow 3.1 white-wash, solid black, or accidental 4-grid split glitches."""
    gray = img.convert("L").resize((160, 90), Image.Resampling.BILINEAR)
    px = list(gray.getdata())
    yavg = sum(px) / max(1, len(px))
    pct_white = sum(1 for v in px if v >= 245) / max(1, len(px))
    pct_black = sum(1 for v in px if v <= 12) / max(1, len(px))
    flags: list[str] = []
    if yavg >= 225.0 or pct_white >= 0.72:
        flags.append("WHITE_WASH")
    if yavg <= 16.0 or pct_black >= 0.92:
        flags.append("SOLID_BLACK")
    if _detect_4grid_layout(img):
        flags.append("UNEXPECTED_4GRID")
    return {"yavg": round(yavg, 1), "pct_white": round(pct_white, 3), "pct_black": round(pct_black, 3), "flags": flags}


def build_batch_contact_sheets(
    clips: list[dict[str, Any]],
    out_dir: str | Path,
    ffmpeg: str,
    batch_size: int = 15,
) -> dict[str, Any]:
    """Extract 3 keyframes (Start/Mid/End) per clip and pack into 15-clip Contact Sheets (batch_01.jpg...).

    Also computes pHash on the mid frame (duplicate detection) and Flow 3.1 glitch flags!
    """
    od = Path(out_dir)
    od.mkdir(parents=True, exist_ok=True)
    tmp_dir = od / "_tmp_3f"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    sheets: list[str] = []
    per_clip: dict[str, dict[str, Any]] = {}
    seen_hashes: list[tuple[str, str]] = []
    duplicates: list[dict[str, Any]] = []
    glitches: list[dict[str, Any]] = []

    valid = [c for c in clips if c.get("has_video") and float(c.get("duration", 0)) > 0.15]
    tw, th, hdr_h = 240, 135, 22
    strip_w = tw * 3
    strip_h = th + hdr_h

    try:
        for b_start in range(0, len(valid), max(1, batch_size)):
            batch = valid[b_start:b_start + batch_size]
            batch_no = (b_start // max(1, batch_size)) + 1
            canvas = Image.new("RGB", (strip_w, strip_h * max(1, len(batch))), (17, 20, 29))
            draw = ImageDraw.Draw(canvas)

            for row_i, c in enumerate(batch):
                dur = max(0.3, float(c.get("duration", 1.0)))
                pts = [min(0.25, dur * 0.15), dur * 0.50, max(0.2, dur * 0.85)]
                y0 = row_i * strip_h
                imgs_row: list[Image.Image] = []
                mid_hash = ""
                clip_flags: list[str] = []

                for fi, ts in enumerate(pts):
                    tf = tmp_dir / f"b{batch_no}_{row_i}_{fi}.jpg"
                    if c.get("is_still_image"):
                        try:
                            with Image.open(c["path"]) as im_s:
                                im_s.convert("RGB").resize((tw, th), Image.Resampling.BILINEAR).save(tf, quality=85)
                        except Exception:
                            pass
                    else:
                        mt.run_proc([
                            ffmpeg, "-y", "-ss", f"{ts:.2f}", "-i", c["path"],
                            "-frames:v", "1",
                            "-vf", f"scale={tw}:{th}:force_original_aspect_ratio=decrease,pad={tw}:{th}:(ow-iw)/2:(oh-ih)/2",
                            "-q:v", "4", str(tf),
                        ], timeout=25)
                    if tf.is_file():
                        with Image.open(tf) as im:
                            cp = im.copy()
                        imgs_row.append(cp)
                        if fi == 1:
                            mid_hash = compute_phash(cp)
                            g = detect_frame_glitches(cp)
                            clip_flags.extend(g["flags"])
                    else:
                        imgs_row.append(Image.new("RGB", (tw, th), (40, 40, 48)))
                        if fi == 1:
                            clip_flags.append("FRAME_EXTRACT_FAIL")

                # Duplicate check via pHash Hamming distance <= 5
                dup_of = ""
                if mid_hash and "SOLID_BLACK" not in clip_flags:
                    for prev_name, prev_h in seen_hashes:
                        if phash_distance(mid_hash, prev_h) <= 5:
                            dup_of = prev_name
                            clip_flags.append("DUPLICATE")
                            duplicates.append({"clip": c["name"], "duplicate_of": prev_name, "phash": mid_hash, "distance": phash_distance(mid_hash, prev_h)})
                            break
                    seen_hashes.append((c["name"], mid_hash))

                if any(f in ("WHITE_WASH", "SOLID_BLACK", "UNEXPECTED_4GRID", "FRAME_EXTRACT_FAIL") for f in clip_flags):
                    glitches.append({"clip": c["name"], "path": c["path"], "flags": sorted(set(clip_flags))})

                cid = extract_clip_id(c["name"])
                c["clip_id"] = cid
                c["phash"] = mid_hash
                c["glitch_flags"] = sorted(set(clip_flags))
                c["duplicate_of"] = dup_of
                per_clip[c["name"]] = {"clip_id": cid, "phash": mid_hash, "glitch_flags": c["glitch_flags"], "duplicate_of": dup_of}

                # Render header strip + 3 frames
                badge = f" [{','.join(c['glitch_flags'])}]" if c["glitch_flags"] else ""
                hdr_bg = (127, 29, 29) if c["glitch_flags"] else (30, 41, 59)
                draw.rectangle([0, y0, strip_w, y0 + hdr_h], fill=hdr_bg)
                draw.text((8, y0 + 5), f"#{b_start + row_i + 1:03d} | {c['name'][:42]} ({dur:.1f}s) ID={cid or '-'}{badge}", fill=(248, 250, 252))
                for fi, im_f in enumerate(imgs_row):
                    canvas.paste(im_f, (fi * tw, y0 + hdr_h))

            sp = od / f"batch_{batch_no:02d}.jpg"
            canvas.save(sp, quality=84)
            sheets.append(str(sp))
    finally:
        for f in tmp_dir.glob("*"):
            f.unlink(missing_ok=True)
        if tmp_dir.exists():
            tmp_dir.rmdir()

    return {"batch_sheets": sheets, "per_clip": per_clip, "duplicates": duplicates, "glitches": glitches}


def save_visual_manifest(manifest_path: str | Path, entries: list[dict[str, Any]], meta: dict[str, Any] | None = None) -> str:
    """Persist vision-inspected clip descriptions (15-clip batch results) to visual_manifest.json."""
    mp = Path(manifest_path)
    mp.parent.mkdir(parents=True, exist_ok=True)
    payload = {"schema_version": "2.2", "meta": meta or {}, "clips": entries}
    mp.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return str(mp)


def load_visual_manifest(manifest_path: str | Path) -> dict[str, Any]:
    mp = Path(manifest_path)
    if not mp.is_file():
        return {"clips": []}
    try:
        return json.loads(mp.read_text(encoding="utf-8"))
    except Exception:
        return {"clips": []}


def _natural_key(path: Path) -> list[Any]:
    return [int(tok) if tok.isdigit() else tok.lower() for tok in re.split(r"(\d+)", path.name)]


def _build_clips_contact_sheet(clips: list[dict[str, Any]], out_jpg: Path, ffmpeg: str) -> str:
    """Create one compact JPEG grid (max 24 sampled thumbnails) so Agent 02 checks all clips in 1 image."""
    valid = [c for c in clips if c.get("has_video") and c.get("duration", 0) > 0.2]
    if not valid:
        return ""
    thumbs: list[tuple[str, Image.Image]] = []
    tmp_dir = out_jpg.parent / "_tmp_thumbs"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    try:
        if len(valid) == 1 and float(valid[0]["duration"]) > 20.0:
            c = valid[0]
            dur = float(c["duration"])
            n_samples = 12
            for idx in range(1, n_samples + 1):
                t_mid = round((dur * (idx - 0.5)) / n_samples, 2)
                t_file = tmp_dir / f"t_{idx:03d}.jpg"
                cmd = [
                    ffmpeg, "-y", "-ss", f"{t_mid:.2f}", "-i", c["path"],
                    "-frames:v", "1", "-vf", "scale=320:180:force_original_aspect_ratio=decrease,pad=320:180:(ow-iw)/2:(oh-ih)/2",
                    "-q:v", "4", str(t_file),
                ]
                mt.run_proc(cmd, timeout=25)
                if t_file.is_file():
                    mm, ss = divmod(int(t_mid), 60)
                    with Image.open(t_file) as im:
                        thumbs.append((f"{mm:02d}:{ss:02d} {c['name'][:14]}", im.copy()))
        else:
            step = max(1, len(valid) // 24)
            sampled = valid[::step][:24]
            for idx, c in enumerate(sampled, start=1):
                t_mid = min(max(c["duration"] * 0.4, 0.2), max(c["duration"] - 0.1, 0.2))
                t_file = tmp_dir / f"t_{idx:03d}.jpg"
                cmd = [
                    ffmpeg, "-y", "-ss", f"{t_mid:.2f}", "-i", c["path"],
                    "-frames:v", "1", "-vf", "scale=320:180:force_original_aspect_ratio=decrease,pad=320:180:(ow-iw)/2:(oh-ih)/2",
                    "-q:v", "4", str(t_file),
                ]
                mt.run_proc(cmd, timeout=25)
                if t_file.is_file():
                    with Image.open(t_file) as im:
                        thumbs.append((c["name"][:22], im.copy()))
        if not thumbs:
            return ""
        cols = 4
        rows = (len(thumbs) + cols - 1) // cols
        canvas = Image.new("RGB", (cols * 320, rows * 180), (18, 22, 33))
        draw = ImageDraw.Draw(canvas)
        for idx, (label, img) in enumerate(thumbs):
            r, c = divmod(idx, cols)
            x, y = c * 320, r * 180
            canvas.paste(img, (x, y))
            draw.rectangle([x + 4, y + 4, x + 175, y + 22], fill=(0, 0, 0))
            draw.text((x + 8, y + 7), f"#{idx+1} {label}", fill=(255, 255, 255))
        out_jpg.parent.mkdir(parents=True, exist_ok=True)
        canvas.save(out_jpg, quality=85)
        return str(out_jpg)
    finally:
        for f in tmp_dir.glob("*"):
            f.unlink(missing_ok=True)
        tmp_dir.rmdir()


def inspect_clips_folder(
    clips_dir: str,
    vo_audio_path: str = "",
    niche: str = "slow_english",
    make_sheet: bool = True,
    make_batch_sheets: bool = False,
    batch_size: int = 15,
    batch_out_dir: str = "",
) -> dict[str, Any]:
    """Scan clips folder (or single assembled video file / STILL images) + optional Faceless VO audio.

    v2.2 Visual-First upgrades:
      - Extracts canonical clip_id (SC_048 / l048 -> '048') for ID-Lock sync!
      - Supports STILL images (.png/.jpg/.webp) alongside video clips!
      - Optional 15-clip 3-frame batch contact sheets (batch_01.jpg...) with pHash duplicate & Flow 3.1 glitch checks!
    """
    cdir = Path((clips_dir or "").strip())
    if cdir.is_file() and cdir.suffix.lower() in VIDEO_EXTS:
        files = [cdir]
        search_dir = cdir.parent
    elif cdir.is_dir():
        files = sorted(
            [p for p in cdir.iterdir() if p.is_file() and p.suffix.lower() in (VIDEO_EXTS | IMAGE_EXTS)],
            key=_natural_key,
        )
        search_dir = cdir
    else:
        return {"ok": False, "error": f"Clips folder/file nahi mila: {clips_dir}"}

    if not files:
        return {"ok": False, "error": f"Is path mein koi video/image clip nahi mila: {clips_dir}"}

    clips: list[dict[str, Any]] = []
    issues: list[str] = []
    total_dur = 0.0
    for f in files:
        if f.suffix.lower() in IMAGE_EXTS:
            try:
                with Image.open(f) as im_s:
                    w, h = im_s.size
                info = {
                    "name": f.name, "path": str(f), "has_video": True, "has_audio": False,
                    "is_still_image": True, "duration": 6.0, "width": w, "height": h, "fps": 30.0,
                    "size_mb": round(f.stat().st_size / (1024 * 1024), 2),
                }
            except Exception:
                info = {"name": f.name, "path": str(f), "has_video": False, "has_audio": False, "is_still_image": True, "duration": 0.0}
        else:
            info = mt.probe_media_summary(f)
            info["is_still_image"] = False
        info["clip_id"] = extract_clip_id(f.name)
        info["glitch_flags"] = []
        info["duplicate_of"] = ""
        if not info["has_video"] or info["duration"] <= 0.15:
            issues.append(f"Corrupt or empty clip: {f.name} ({info['duration']}s)")
        elif niche == "slow_english" and not info["is_still_image"] and not info["has_audio"]:
            issues.append(f"Slow English clip missing baked audio track: {f.name}")
        elif niche == "slow_english" and info["has_audio"]:
            ffmpeg_bin = mt.find_ffmpeg()
            ares = mt.run_proc([ffmpeg_bin, "-i", str(f), "-af", "volumedetect", "-f", "null", "-"], timeout=25)
            max_m = re.search(r"max_volume:\s*(-?[0-9.]+)\s*dB", ares.stderr)
            mean_m = re.search(r"mean_volume:\s*(-?[0-9.]+)\s*dB", ares.stderr)
            max_db = float(max_m.group(1)) if max_m else -3.0
            mean_db = float(mean_m.group(1)) if mean_m else -18.0
            info["max_volume_db"] = max_db
            info["mean_volume_db"] = mean_db
            info["needs_limiter"] = max_db > -0.8
            if max_db > -0.5:
                issues.append(f"Audio clipping risk in {f.name} (peak {max_db} dB) — auto-limiter enabled.")
        total_dur += float(info["duration"] or 0.0)
        clips.append(info)

    vo_info: dict[str, Any] | None = None
    if vo_audio_path and Path(vo_audio_path).is_file():
        vo_info = mt.probe_media_summary(vo_audio_path)
    elif niche == "faceless":
        audio_cands = sorted([p for p in search_dir.iterdir() if p.is_file() and p.suffix.lower() in AUDIO_EXTS])
        if audio_cands:
            vo_info = mt.probe_media_summary(audio_cands[0])

    if niche == "faceless" and not vo_info:
        issues.append("Faceless mode ke liye Voiceover audio file (.mp3/.wav) zaroori hai — abhi select nahi hui.")

    sheet_path = ""
    if make_sheet:
        out_jpg = STUDIO_ROOT / "workspace" / "inspections" / f"{re.sub(r'[^A-Za-z0-9_]+', '_', cdir.name)[:28]}_sheet.jpg"
        sheet_path = _build_clips_contact_sheet(clips, out_jpg, mt.find_ffmpeg())

    batch_res: dict[str, Any] = {"batch_sheets": [], "duplicates": [], "glitches": []}
    if make_batch_sheets:
        bdir = Path(batch_out_dir) if batch_out_dir else (STUDIO_ROOT / "workspace" / "inspections" / f"{re.sub(r'[^A-Za-z0-9_]+', '_', cdir.name)[:28]}_batches")
        batch_res = build_batch_contact_sheets(clips, bdir, mt.find_ffmpeg(), batch_size=batch_size)
        for d in batch_res["duplicates"]:
            issues.append(f"DUPLICATE clip detected (pHash): {d['clip']} matches {d['duplicate_of']} (dist={d['distance']})")
        for g in batch_res["glitches"]:
            issues.append(f"GLITCH clip quarantined ({', '.join(g['flags'])}): {g['clip']}")

    return {
        "ok": True,
        "clips_dir": str(cdir),
        "niche": niche,
        "clips_count": len(clips),
        "total_clips_duration_sec": round(total_dur, 2),
        "vo_audio": vo_info,
        "issues": issues,
        "contact_sheet": sheet_path,
        "batch_sheets": batch_res["batch_sheets"],
        "duplicates": batch_res["duplicates"],
        "glitches": batch_res["glitches"],
        "clips": clips,
    }


def _guess_mood(name: str, mean_db: float) -> str:
    low = name.lower()
    for tag in ("calm", "warm", "acoustic", "piano", "playful", "quirky", "funny", "tense", "dark", "suspense", "epic", "orchestral", "sad", "ambient", "upbeat", "happy"):
        if tag in low:
            return tag
    if mean_db < -22.0:
        return "ambient_calm"
    if mean_db > -13.0:
        return "upbeat_energetic"
    return "warm_neutral"


def scan_music_folder(folder_path: str, niche: str = "slow_english", sfx_dir: str = "") -> dict[str, Any]:
    """Index safe/effect-free BGM tracks + SFX pack and report any missing mood gaps."""
    p = Path((folder_path or "").strip())
    p.mkdir(parents=True, exist_ok=True)
    readme = p / "PUT_YOUR_MUSIC_HERE.txt"
    if not readme.exists():
        readme.write_text(
            f"Drop copyright-free, clean {niche.upper()} background music tracks (.mp3 / .wav) inside this folder.\n"
            "Name tracks with mood words if possible (e.g. calm_piano.mp3, playful_ukulele.mp3, dark_tension.mp3).\n",
            encoding="utf-8",
        )

    audio_files = sorted([f for f in p.iterdir() if f.is_file() and f.suffix.lower() in AUDIO_EXTS], key=_natural_key)
    tracks: list[dict[str, Any]] = []
    ffmpeg = mt.find_ffmpeg()
    for af in audio_files:
        info = mt.probe_media_summary(af)
        cmd = [ffmpeg, "-i", str(af), "-t", "20", "-af", "volumedetect", "-f", "null", "-"]
        res = mt.run_proc(cmd, timeout=30)
        mean_m = re.search(r"mean_volume:\s*(-?[0-9.]+)\s*dB", res.stderr)
        mean_db = float(mean_m.group(1)) if mean_m else -16.0
        tracks.append({
            "name": af.name,
            "path": str(af),
            "duration": info["duration"],
            "mean_db": mean_db,
            "mood": _guess_mood(af.stem, mean_db),
        })

    sfx_list = sfx_gen.ensure_builtin_sfx(sfx_dir) if sfx_dir else []
    fallback_bgm = sfx_gen.ensure_builtin_bgm_fallbacks(sfx_dir) if (sfx_dir and len(tracks) == 0) else []
    needed = (
        ["calm_warm", "playful_quirky", "emotional_piano", "upbeat_story"]
        if niche == "slow_english"
        else ["ambient_minimal", "dark_tension", "solemn_orchestral", "quirky_synth"]
    )
    found_moods = " ".join(t["mood"] for t in tracks)
    pending_moods = [m for m in needed if not any(tok in found_moods for tok in m.split("_"))]

    idx_path = STUDIO_ROOT / "workspace" / f"music_index_{niche}.json"
    idx_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "ok": True,
        "niche": niche,
        "folder": str(p),
        "tracks_count": len(tracks),
        "tracks": tracks,
        "fallback_bgm_files": fallback_bgm,
        "using_builtin_fallback_bgm": len(tracks) == 0 and len(fallback_bgm) > 0,
        "sfx_count": len(sfx_list),
        "sfx_files": sfx_list,
        "pending_moods_to_download": pending_moods,
    }
    idx_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return payload


def _clean_title_words(raw: str) -> str:
    txt = re.sub(r"[_\-.]+", " ", raw or "")
    # Strip noise tokens like SC_001, clip01, final, flow, v1, 1080p, dates
    txt = re.sub(r"\b(?:sc|clip|scene|vid|video|part|v|ep|take)[_\s#-]*\d+\b", " ", txt, flags=re.IGNORECASE)
    txt = re.sub(r"\b(?:1080p|4k|60fps|30fps|final|raw|export|edit|new folder|clips|audio|vo|narration)\b", " ", txt, flags=re.IGNORECASE)
    txt = re.sub(r"\s+", " ", txt).strip(" -_")
    if not txt:
        return ""
    return " ".join(w.capitalize() if not w.isupper() or len(w) <= 2 else w for w in txt.split())[:55]


def suggest_job_metadata(
    clips_dir: str = "",
    vo_audio_path: str = "",
    reference_video_path: str = "",
) -> dict[str, Any]:
    """Read folder name, clip stems, .txt/.md title lines, and audio filename to auto-name & auto-match channel."""
    import channel_registry as reg

    candidates: list[str] = []
    search_blob_parts: list[str] = []

    cdir = Path(clips_dir.strip()) if clips_dir.strip() else None
    if cdir and cdir.is_dir():
        search_blob_parts.extend([cdir.name, cdir.parent.name])
        # 1. Check for any .txt / .md script note inside folder or parent with TITLE: / first line
        for txt_file in sorted(list(cdir.glob("*.txt")) + list(cdir.glob("*.md")))[:4]:
            try:
                head = txt_file.read_text(encoding="utf-8", errors="ignore")[:800]
                search_blob_parts.append(head)
                m = re.search(r"(?im)^\s*(?:#+\s*)?(?:title|topic)\s*:\s*(.+)$", head)
                cand = _clean_title_words(m.group(1) if m else txt_file.stem)
                if cand and cand not in candidates:
                    candidates.append(cand)
            except Exception:
                pass

        # 2. Check folder name + parent folder if folder is generic like "Day 1"
        dir_cand = _clean_title_words(cdir.name)
        if dir_cand and dir_cand.lower() not in ("day 1", "day 2", "clips"):
            if dir_cand not in candidates:
                candidates.append(dir_cand)
        elif cdir.parent.name:
            combo = _clean_title_words(f"{cdir.parent.name} {cdir.name}")
            if combo and combo not in candidates:
                candidates.append(combo)

        # 3. Inspect first few video clip filenames (e.g. Doom_Slayer_SC01.mp4 -> "Doom Slayer")
        vid_files = sorted([p for p in cdir.iterdir() if p.is_file() and p.suffix.lower() in VIDEO_EXTS], key=_natural_key)
        for vf in vid_files[:5]:
            search_blob_parts.append(vf.stem)
            vc = _clean_title_words(vf.stem)
            if vc and vc not in candidates and len(vc) >= 4:
                candidates.append(vc)
    elif clips_dir.strip():
        c = _clean_title_words(Path(clips_dir.strip()).name)
        if c:
            candidates.append(c)
        search_blob_parts.append(clips_dir)

    if vo_audio_path.strip():
        vp = Path(vo_audio_path.strip())
        search_blob_parts.extend([vp.stem, vp.parent.name])
        vc = _clean_title_words(vp.stem)
        if vc and vc not in candidates:
            candidates.append(vc)

    if reference_video_path.strip():
        rp = Path(reference_video_path.strip())
        search_blob_parts.append(rp.stem)

    # Smart Channel Auto-Detection across all 17+ channels
    blob = " ".join(search_blob_parts).lower()
    channels = reg.load_all_channels()
    best_ch: dict[str, Any] | None = None
    best_score = 0
    for ch in channels.values():
        score = sum(blob.count(kw.lower()) for kw in ch.get("keywords", []) if kw)
        if ch.get("handle") and ch["handle"].lower() in blob:
            score += 3
        if score > best_score:
            best_score = score
            best_ch = ch

    suggested_title = candidates[0] if candidates else "Untitled_Edit"
    return {
        "ok": True,
        "suggested_title": suggested_title,
        "suggestions": candidates[:4],
        "detected_channel_key": best_ch["key"] if (best_ch and best_score > 0) else "",
        "detected_channel_name": best_ch["name"] if (best_ch and best_score > 0) else "",
        "detected_niche": best_ch["niche"] if (best_ch and best_score > 0) else "",
        "confidence": "high" if best_score >= 2 else ("medium" if best_score == 1 else "fallback"),
    }
