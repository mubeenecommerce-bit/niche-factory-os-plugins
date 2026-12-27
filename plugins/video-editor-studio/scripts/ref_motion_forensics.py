"""Reference Motion & Human Editing Craft Forensics Engine (Video Editor OS v10.1).

Measures REAL human non-AI editing craft frame-by-frame and audio-window-by-window
from local reference MP4s or YouTube reference sections (first 2.5-2.75 mins via yt-dlp
temp cache with automatic cleanup), fused with local Visual DNA reference frames and
Niche Factory Studio channel blueprints.

CLI Usage:
    python ref_motion_forensics.py \
        --channel <slug_or_id> \
        --ref <local_video_or_yt_url_or_dir> \
        --out-json <path> \
        --out-skill <path>
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

import cv2
import numpy as np
from PIL import Image

SCRIPT_DIR = Path(__file__).resolve().parent
STUDIO_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

try:
    import media_tools as mt
except Exception:  # pragma: no cover - standalone fallback
    mt = None  # type: ignore[assignment]


NICHE_STUDIO_ROOT = Path(r"D:\Niche_Factory_Studio")
VDF_ROOT = Path(r"D:\Visual_DNA_Forge")
DOWNLOADS_ROOT = Path(r"C:\Users\user\Downloads")

SLOW_ENGLISH_SLUGS = {
    "tony_baby",
    "anna_naughty_daisy",
    "naughty_daisy",
    "robert",
    "miller_baby",
    "watson",
    "jack",
    "carter",
    "andrew",
    "miller_good_vs_bad",
    "slow_english",
}

# Known Agency v9.0 + AST packs lookup table for fast deterministic resolution
KNOWN_CHANNELS: dict[str, dict[str, Any]] = {
    "CH_001": {
        "channel_id": "CH_001",
        "slug": "the_opening",
        "channel_name": "The Opening",
        "ast_ids": ["AST_006"],
        "vdf_dirs": ["CH_V07_the_opening", "VDF_CH_V07_the_opening"],
        "competitor_handle": "@theopeningproject",
        "fallback_yt_urls": [
            "https://www.youtube.com/watch?v=KJg1-FCweWI",
            "https://www.youtube.com/@theopeningproject/videos",
        ],
        "workflow_type": "faceless",
    },
    "CH_002": {
        "channel_id": "CH_002",
        "slug": "born_in_lore",
        "channel_name": "Born in Lore",
        "ast_ids": ["AST_004", "AST_005"],
        "vdf_dirs": [
            "CH_V04_bil_joel_miller",
            "CH_V05_bil_trevor_philips",
            "CH_V06_bil_demetrian_titus",
            "VDF_CH_V04_bil_joel_miller",
            "VDF_CH_V04_bil_joel_miller_FIX",
            "VDF_CH_V05_bil_trevor_philips",
        ],
        "local_video_dirs": [str(DOWNLOADS_ROOT / "Born IN Lore")],
        "competitor_handle": "@Borninlore",
        "fallback_yt_urls": ["https://www.youtube.com/@Borninlore/videos"],
        "workflow_type": "faceless",
    },
    "CH_003": {
        "channel_id": "CH_003",
        "slug": "forgotten_fleet",
        "channel_name": "Forgotten Fleet",
        "ast_ids": ["AST_007"],
        "vdf_dirs": ["CH_V08_forgotten_fleet", "VDF_CH_V08_forgotten_fleet"],
        "competitor_handle": "@ForgottenFleet1",
        "fallback_yt_urls": ["https://www.youtube.com/@ForgottenFleet1/videos"],
        "workflow_type": "faceless",
    },
    "CH_004": {
        "channel_id": "CH_004",
        "slug": "beyond_the_blue",
        "channel_name": "Beyond The Blue",
        "ast_ids": ["AST_008"],
        "vdf_dirs": ["CH_V09_beyond_the_blue"],
        "competitor_handle": "@OfficialBeyondTheBlue",
        "fallback_yt_urls": [
            "https://www.youtube.com/watch?v=E8y7bRsy29g",
            "https://www.youtube.com/@OfficialBeyondTheBlue/videos",
        ],
        "workflow_type": "faceless",
    },
    "CH_005": {
        "channel_id": "CH_005",
        "slug": "fatally_curious",
        "channel_name": "Fatally Curious",
        "ast_ids": ["AST_009"],
        "vdf_dirs": ["CH_V10_fatally_curious", "VDF_CH_V10_fatally_curious"],
        "competitor_handle": "@FatallyCurious",
        "fallback_yt_urls": [
            "https://www.youtube.com/watch?v=xYZVTBb_WDc",
            "https://www.youtube.com/@FatallyCurious/videos",
        ],
        "workflow_type": "faceless",
    },
    "CH_009": {
        "channel_id": "CH_009",
        "slug": "grim_history_2d",
        "channel_name": "Grim History 2D",
        "ast_ids": ["AST_010"],
        "vdf_dirs": ["CH_V11_grim_history_2d", "VDF_CH_V11_grim_history_2d"],
        "competitor_handle": "@BernardAnimationOfficial",
        "fallback_yt_urls": ["https://www.youtube.com/@BernardAnimationOfficial/videos"],
        "workflow_type": "faceless",
    },
    "CH_010": {
        "channel_id": "CH_010",
        "slug": "lost_motors_archive",
        "channel_name": "Lost Motors Archive",
        "ast_ids": ["AST_011"],
        "vdf_dirs": ["CH_V12_lost_motors_archive", "VDF_CH_V12_lost_motors_archive"],
        "competitor_handle": "@BritainsLostCars1",
        "fallback_yt_urls": ["https://www.youtube.com/@BritainsLostCars1/videos"],
        "workflow_type": "faceless",
    },
    "CH_011": {
        "channel_id": "CH_011",
        "slug": "imaginary_survival_pov",
        "channel_name": "Imaginary Survival POV",
        "ast_ids": ["AST_012"],
        "vdf_dirs": ["CH_V13_imaginary_survival_pov"],
        "competitor_handle": "@YourImaginaryLifeYT",
        "fallback_yt_urls": ["https://www.youtube.com/@YourImaginaryLifeYT/videos"],
        "workflow_type": "faceless",
    },
    "CH_012": {
        "channel_id": "CH_012",
        "slug": "iron_chronicle_3d",
        "channel_name": "Iron Chronicle 3D",
        "ast_ids": ["AST_003"],
        "vdf_dirs": ["CH_V03_unreal_dark3d_aviation", "VDF_CH_V03_unreal_dark3d_aviation"],
        "competitor_handle": "@Yarnhub",
        "fallback_yt_urls": ["https://www.youtube.com/@Yarnhub/videos"],
        "workflow_type": "faceless",
    },
    "CH_014": {
        "channel_id": "CH_014",
        "slug": "pov_science_explores",
        "channel_name": "POV Science Explores",
        "ast_ids": ["AST_013"],
        "vdf_dirs": ["CH_V14_pov_science_explores"],
        "competitor_handle": "@RaphExplores",
        "fallback_yt_urls": ["https://www.youtube.com/@RaphExplores/videos"],
        "workflow_type": "faceless",
    },
    "AST_001": {
        "channel_id": "AST_001",
        "slug": "three_brothers_anime",
        "channel_name": "Three Brothers Anime",
        "ast_ids": ["AST_001"],
        "vdf_dirs": ["CH_V01_three_brothers_anime", "VDF_CH_V01_three_brothers_anime"],
        "competitor_handle": "@ThreeBrothersAnime",
        "fallback_yt_urls": [],
        "workflow_type": "faceless",
    },
    "AST_002": {
        "channel_id": "AST_002",
        "slug": "salman_farsi_anime",
        "channel_name": "Salman Al-Farsi Anime",
        "ast_ids": ["AST_002"],
        "vdf_dirs": ["CH_V02_salman_farsi_anime", "VDF_CH_V02_salman_farsi_anime"],
        "competitor_handle": "@SalmanFarsiAnime",
        "fallback_yt_urls": [],
        "workflow_type": "faceless",
    },
    "AST_003": {
        "channel_id": "AST_003",
        "slug": "unreal_dark3d_aviation",
        "channel_name": "Unreal Dark-3D Aviation",
        "ast_ids": ["AST_003"],
        "vdf_dirs": ["CH_V03_unreal_dark3d_aviation", "VDF_CH_V03_unreal_dark3d_aviation"],
        "competitor_handle": "@Yarnhub",
        "fallback_yt_urls": ["https://www.youtube.com/@Yarnhub/videos"],
        "workflow_type": "faceless",
    },
}

VIDEO_EXTS = {".mp4", ".mkv", ".mov", ".webm", ".m4v", ".avi"}
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp"}


def _find_ffmpeg() -> str:
    if mt is not None:
        return mt.find_ffmpeg()
    return shutil.which("ffmpeg") or "ffmpeg"


def _find_ffprobe() -> str:
    if mt is not None:
        return mt.find_ffprobe()
    return shutil.which("ffprobe") or "ffprobe"


def _run_proc(cmd: list[str], timeout: int = 300) -> subprocess.CompletedProcess[str]:
    if mt is not None:
        return mt.run_proc(cmd, timeout=timeout)
    kwargs: dict[str, Any] = {
        "capture_output": True,
        "text": True,
        "encoding": "utf-8",
        "errors": "replace",
        "timeout": timeout,
    }
    if os.name == "nt":
        kwargs["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
    return subprocess.run(cmd, **kwargs)


def _yt_dlp_cmd() -> list[str]:
    exe = shutil.which("yt-dlp")
    if exe:
        return [exe]
    try:
        import yt_dlp  # noqa: F401

        return [sys.executable, "-m", "yt_dlp"]
    except Exception:
        return []


def _file_sha256_prefix(path: Path, max_bytes: int = 16 * 1024 * 1024) -> str:
    h = hashlib.sha256()
    read_total = 0
    with open(path, "rb") as f:
        while read_total < max_bytes:
            chunk = f.read(min(1024 * 1024, max_bytes - read_total))
            if not chunk:
                break
            h.update(chunk)
            read_total += len(chunk)
    h.update(str(path.stat().st_size).encode("utf-8"))
    return h.hexdigest()[:16]


def _rgb_to_hex(rgb: tuple[int, int, int] | np.ndarray) -> str:
    r, g, b = int(rgb[0]), int(rgb[1]), int(rgb[2])
    return f"#{max(0, min(255, r)):02X}{max(0, min(255, g)):02X}{max(0, min(255, b)):02X}"


def _read_json_safe(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}


def resolve_channel_metadata(channel: str, workflow: str = "") -> dict[str, Any]:
    """Resolve channel ID, slug, Niche Factory blueprints, Visual DNA forensics, and YT links."""
    raw = channel.strip()
    norm = raw.lower().replace("-", "_").replace(" ", "_")

    matched_key = ""
    if raw.upper() in KNOWN_CHANNELS:
        matched_key = raw.upper()
    else:
        for k, info in KNOWN_CHANNELS.items():
            if norm in (k.lower(), info["slug"].lower(), f"{k.lower()}_{info['slug'].lower()}"):
                matched_key = k
                break
            if norm in [a.lower() for a in info.get("ast_ids", [])]:
                matched_key = k
                break

    base = dict(KNOWN_CHANNELS.get(matched_key, {}))
    slug = base.get("slug") or re.sub(r"^ch_\d+_", "", norm)
    channel_id = base.get("channel_id") or (raw.upper() if re.match(r"^(CH|AST)_\d+$", raw.upper()) else f"CH_CUSTOM_{slug.upper()[:12]}")
    wf = (workflow or base.get("workflow_type") or ("slow_english" if slug in SLOW_ENGLISH_SLUGS else "faceless")).lower()
    if wf not in ("faceless", "slow_english"):
        wf = "faceless"

    niche_dir = NICHE_STUDIO_ROOT / "niches" / slug
    master_spec = _read_json_safe(niche_dir / "CHANNEL_MASTER_SPEC.json")
    identity = _read_json_safe(niche_dir / "CHANNEL_IDENTITY.json")
    edit_bp = _read_json_safe(niche_dir / "EDIT_BLUEPRINT.json")
    motion_bp = _read_json_safe(niche_dir / "MOTION_DESIGN_BLUEPRINT.json")

    if master_spec.get("channel_id"):
        channel_id = str(master_spec["channel_id"])
    channel_name = (
        identity.get("channel_name")
        or master_spec.get("channel_name")
        or edit_bp.get("channel_name")
        or base.get("channel_name")
        or slug.replace("_", " ").title()
    )

    ast_ids: list[str] = list(base.get("ast_ids") or [])
    if master_spec.get("visual_dna_style_ids"):
        for a in master_spec["visual_dna_style_ids"]:
            if a not in ast_ids:
                ast_ids.append(str(a))
    if master_spec.get("visual_dna_style_id") and str(master_spec["visual_dna_style_id"]) not in ast_ids:
        ast_ids.append(str(master_spec["visual_dna_style_id"]))

    # Gather local reference frame folders & VDF forensics JSONs
    # ref_frame_dirs = REAL competitor reference keyframes (00_ref_frames); render_frame_dirs = our own generated Visual DNA renders
    frame_dirs: list[str] = []
    ref_frame_dirs: list[str] = []
    render_frame_dirs: list[str] = []
    dossier: dict[str, Any] = {}
    vdf_forensics: list[dict[str, Any]] = []
    candidate_vdf_names = list(base.get("vdf_dirs") or [])
    for d_root in (VDF_ROOT / "channels", DOWNLOADS_ROOT):
        if not d_root.is_dir():
            continue
        for sub in d_root.iterdir():
            if not sub.is_dir():
                continue
            if sub.name in candidate_vdf_names or slug in sub.name.lower():
                ref_f = sub / "00_ref_frames"
                if ref_f.is_dir() and any(x.suffix.lower() in IMAGE_EXTS for x in ref_f.iterdir()):
                    frame_dirs.append(str(ref_f))
                    ref_frame_dirs.append(str(ref_f))
                elif any(x.suffix.lower() in IMAGE_EXTS for x in sub.iterdir() if x.is_file()):
                    frame_dirs.append(str(sub))
                    render_frame_dirs.append(str(sub))
                for_dir = sub / "01_forensics"
                if for_dir.is_dir():
                    for jf in for_dir.glob("*.json"):
                        parsed = _read_json_safe(jf)
                        if parsed:
                            vdf_forensics.append(parsed)
                            ems = parsed.get("editing_and_motion_notes") or {}
                            if ems.get("competitor_measured_asl_sec") and not dossier.get("competitor_asl_sec"):
                                dossier["competitor_asl_sec"] = float(ems["competitor_measured_asl_sec"])
                            lcp = ((parsed.get("world_and_environment_audit") or {}).get("lighting_and_color_profile") or {})
                            if lcp.get("avg_luma") and not dossier.get("avg_luma"):
                                dossier["avg_luma"] = float(lcp["avg_luma"])
                                dossier["avg_saturation"] = float(lcp.get("avg_saturation") or 0.0)
                    for md_f in for_dir.glob("*.md"):
                        try:
                            txt = md_f.read_text(encoding="utf-8", errors="replace")
                        except Exception:
                            continue
                        m_asl = re.search(r"measured(?: sluggish)? `([0-9.]+)s` ASL", txt)
                        if m_asl and not dossier.get("competitor_asl_sec"):
                            dossier["competitor_asl_sec"] = float(m_asl.group(1))
                        m_cpm = re.search(r"\(`([0-9.]+)` cuts/min", txt)
                        if m_cpm and not dossier.get("competitor_cuts_per_min"):
                            dossier["competitor_cuts_per_min"] = float(m_cpm.group(1))
                        m_l = re.search(r"`([0-9.]+)` avg Luma", txt)
                        m_s = re.search(r"`([0-9.]+)` avg Saturation", txt)
                        if m_l and not dossier.get("avg_luma"):
                            dossier["avg_luma"] = float(m_l.group(1))
                            dossier["avg_saturation"] = float(m_s.group(1)) if m_s else 0.0
                        dossier["dossier_notes_file"] = str(md_f)

    # Candidate YouTube URLs (specific video URLs first, then channel /videos tabs)
    yt_urls: list[str] = []
    for vf in vdf_forensics:
        src = str(vf.get("source_reference") or "")
        for m in re.findall(r"https?://[^\s)\"']+", src):
            if "youtube.com" in m or "youtu.be" in m:
                yt_urls.append(m.rstrip(".,;)"))
        for m in re.findall(r"\b([A-Za-z0-9_-]{11})\b", src):
            # Pick explicit 11-char YT IDs mentioned in forensic dossiers
            if any(ch.isdigit() for ch in m) and any(ch.isupper() for ch in m) and any(ch.islower() for ch in m):
                cand = f"https://www.youtube.com/watch?v={m}"
                if cand not in yt_urls:
                    yt_urls.append(cand)

    for u in base.get("fallback_yt_urls") or []:
        if u not in yt_urls:
            yt_urls.append(u)

    for spec_obj in (master_spec, identity, edit_bp):
        for key in ("competitor_url", "reference_source"):
            val = str(spec_obj.get(key) or "").strip()
            if val.startswith("http"):
                if "/@" in val and not val.endswith("/videos"):
                    if f"{val.rstrip('/')}/videos" not in yt_urls:
                        yt_urls.append(f"{val.rstrip('/')}/videos")
                if val not in yt_urls:
                    yt_urls.append(val)

    # Also scan AGENCY_MASTER_DB.xlsx if still missing YT URL or palette
    excel_palette: list[str] = []
    db_xlsx = NICHE_STUDIO_ROOT / "database" / "AGENCY_MASTER_DB.xlsx"
    if db_xlsx.is_file():
        try:
            import openpyxl

            wb = openpyxl.load_workbook(db_xlsx, data_only=True, read_only=True)
            if "Channels_Registry" in wb.sheetnames:
                for row in wb["Channels_Registry"].iter_rows(values_only=True):
                    if row and str(row[0] or "").strip().upper() == channel_id.upper():
                        comp = str(row[3] or "").strip()
                        if comp.startswith("http") and comp not in yt_urls:
                            yt_urls.append(f"{comp.rstrip('/')}/videos" if "/@" in comp and not comp.endswith("/videos") else comp)
            if "Animation_Styles_DB" in wb.sheetnames and ast_ids:
                for row in wb["Animation_Styles_DB"].iter_rows(values_only=True):
                    if row and str(row[0] or "").strip().upper() in [a.upper() for a in ast_ids]:
                        hexes = re.findall(r"#[0-9A-Fa-f]{6}", str(row[7] or ""))
                        for hx in hexes:
                            if hx.upper() not in excel_palette:
                                excel_palette.append(hx.upper())
            wb.close()
        except Exception:
            pass

    vf_ident = identity.get("visual_fingerprint") or {}
    palette = [h.upper() for h in (vf_ident.get("palette_hexes") or []) if isinstance(h, str) and h.startswith("#")]
    if len(palette) < 3:
        for h in excel_palette:
            if h not in palette:
                palette.append(h)
    while len(palette) < 3:
        defaults = ["#1E293B", "#D97706", "#38BDF8"]
        palette.append(defaults[len(palette)])

    typo = edit_bp.get("typography") or {}
    ef_ident = identity.get("editing_fingerprint") or {}
    font_pair = str(ef_ident.get("font_pair") or "")
    heading_font = str(typo.get("heading_font") or (font_pair.split("+")[0].strip() if "+" in font_pair else "Space Grotesk"))
    body_font = str(typo.get("body_font") or (font_pair.split("+")[1].strip() if "+" in font_pair else "Inter"))

    return {
        "channel_id": channel_id,
        "slug": slug,
        "channel_name": channel_name,
        "workflow_type": wf,
        "ast_ids": ast_ids or ["AST_CUSTOM"],
        "competitor_handle": base.get("competitor_handle") or master_spec.get("competitor_url") or "",
        "palette_2_plus_1": palette[:3],
        "heading_font": heading_font,
        "body_font": body_font,
        "niche_dir": str(niche_dir) if niche_dir.is_dir() else "",
        "master_spec": master_spec,
        "identity": identity,
        "edit_blueprint": edit_bp,
        "motion_blueprint": motion_bp,
        "vdf_forensics": vdf_forensics,
        "local_frame_dirs": frame_dirs,
        "ref_frame_dirs": ref_frame_dirs,
        "render_frame_dirs": render_frame_dirs,
        "dossier": dossier,
        "local_video_dirs": list(base.get("local_video_dirs") or []),
        "candidate_yt_urls": yt_urls,
    }


YT_STATUS: dict[str, Any] = {"attempted": False, "blocked": False, "reason": ""}
_YT_BLOCK_MARKERS = ("not a bot", "sign in to confirm", "cookies-from-browser", "http error 429", "captcha")


def _run_yt(cmd: list[str], timeout: int) -> subprocess.CompletedProcess[str]:
    """Run a yt-dlp command; never raises. Records anti-bot gating in YT_STATUS and NEVER retries with browser cookies."""
    YT_STATUS["attempted"] = True
    try:
        res = _run_proc(cmd, timeout=timeout)
    except subprocess.TimeoutExpired:
        YT_STATUS["reason"] = f"yt-dlp timed out after {timeout}s"
        return subprocess.CompletedProcess(cmd, 124, "", "timeout")
    except Exception as exc:  # pragma: no cover
        YT_STATUS["reason"] = f"yt-dlp error: {exc}"
        return subprocess.CompletedProcess(cmd, 1, "", str(exc))
    low = (res.stderr or "").lower()
    if res.returncode != 0 and any(m in low for m in _YT_BLOCK_MARKERS):
        YT_STATUS["blocked"] = True
        YT_STATUS["reason"] = "YouTube anti-bot gate (Sign in to confirm you're not a bot) - not bypassed; falling back to local assets"
    return res


def _resolve_yt_watch_url(url: str) -> tuple[str, str]:
    """Resolve a YouTube watch URL or @Channel/videos URL into (watch_url, title)."""
    if "watch?v=" in url or "youtu.be/" in url:
        return (url, "")

    yt_cmd = _yt_dlp_cmd()
    if not yt_cmd:
        return ("", "")

    node_exe = shutil.which("node")
    extra: list[str] = ["--js-runtimes", f"node:{node_exe}"] if node_exe else []
    target = f"{url.rstrip('/')}/videos" if "/@" in url and not url.rstrip("/").endswith(("/videos", "/shorts", "/streams")) else url
    res = _run_yt(
        yt_cmd
        + extra
        + [
            "--flat-playlist",
            "--playlist-items",
            "1-5",
            "--print",
            "%(id)s\t%(duration)s\t%(title)s",
            target,
        ],
        timeout=50,
    )
    if res.returncode != 0 or not res.stdout.strip():
        return ("", "")
    best_url = ""
    best_title = ""
    for line in res.stdout.splitlines():
        parts = line.strip().split("\t", 2)
        if not parts or len(parts[0]) != 11:
            continue
        vid = parts[0]
        try:
            dur = float(parts[1]) if len(parts) > 1 and parts[1] not in ("NA", "None", "") else 0.0
        except Exception:
            dur = 0.0
        title = parts[2] if len(parts) > 2 else vid
        vurl = f"https://www.youtube.com/watch?v={vid}"
        if dur >= 90.0:
            return (vurl, title)
        if not best_url:
            best_url, best_title = vurl, title
    return (best_url, best_title)


def _download_yt_section_temp(urls: list[str], temp_dir: Path, max_sec: int = 165) -> tuple[Path | None, str, str]:
    """Download first 00:00-02:45 of the first reachable YouTube URL into temp_dir."""
    yt_cmd = _yt_dlp_cmd()
    if not yt_cmd:
        return (None, "", "")

    ffmpeg_bin = _find_ffmpeg()
    ffmpeg_dir = str(Path(ffmpeg_bin).parent) if Path(ffmpeg_bin).is_file() else ""
    node_exe = shutil.which("node")
    mm, ss = divmod(max(60, int(max_sec)), 60)
    section_arg = f"*00:00-{mm:02d}:{ss:02d}"

    # Prioritize @Channel/videos URLs right after explicit verified watch URLs
    tried: set[str] = set()
    for raw_url in urls:
        if YT_STATUS["blocked"]:
            break
        if not raw_url or raw_url in tried:
            continue
        tried.add(raw_url)
        watch_url, title = _resolve_yt_watch_url(raw_url)
        if not watch_url:
            continue
        if watch_url in tried and watch_url != raw_url:
            continue
        tried.add(watch_url)

        out_tmpl = str(temp_dir / "ref_section.%(ext)s")
        title_file = temp_dir / "video_title.txt"
        for fmt in (
            "b[height<=480][ext=mp4]/bv*[height<=480]+ba/b[height<=720]/b",
            "bv*[height<=480]+ba/b",
        ):
            for f in temp_dir.glob("ref_section*"):
                f.unlink(missing_ok=True)
            title_file.unlink(missing_ok=True)
            cmd = list(yt_cmd)
            if node_exe:
                cmd.extend(["--js-runtimes", f"node:{node_exe}"])
            if ffmpeg_dir:
                cmd.extend(["--ffmpeg-location", ffmpeg_dir])
            cmd.extend(
                [
                    "-f",
                    fmt,
                    "--download-sections",
                    section_arg,
                    "--merge-output-format",
                    "mp4",
                    "--no-playlist",
                    "--force-overwrites",
                    "--print-to-file",
                    "%(title)s",
                    str(title_file),
                    "-o",
                    out_tmpl,
                    watch_url,
                ]
            )
            _run_yt(cmd, timeout=210)
            if YT_STATUS["blocked"]:
                break
            candidates = [p for p in temp_dir.glob("ref_section*") if p.suffix.lower() in VIDEO_EXTS and p.stat().st_size > 40_000]
            if candidates:
                if not title and title_file.is_file():
                    title = title_file.read_text(encoding="utf-8", errors="replace").splitlines()[0].strip()
                return (candidates[0], watch_url, title or watch_url)
    return (None, "", "")


def _analyze_frame_craft_batch(frames_bgr: list[np.ndarray]) -> dict[str, Any]:
    """Compute color, luma, shadow-lift, film grain, vignette, backdrop blur, spotlight, and graphic zones."""
    if not frames_bgr:
        return {}

    lumas: list[float] = []
    p05s: list[float] = []
    p95s: list[float] = []
    rms_contrasts: list[float] = []
    sats: list[float] = []
    grains: list[float] = []
    vignettes: list[float] = []

    blurred_backdrop_hits = 0
    spotlight_ring_hits = 0
    top_hud_hits = 0
    center_graphic_hits = 0
    lower_caption_hits = 0
    dark_slate_diagram_hits = 0
    polaroid_card_hits = 0

    sampled_pixels_rgb: list[np.ndarray] = []

    h0, w0 = frames_bgr[0].shape[:2]
    yy, xx = np.ogrid[:h0, :w0]
    cy, cx = h0 / 2.0, w0 / 2.0
    norm_r = np.sqrt(((xx - cx) / max(cx, 1.0)) ** 2 + ((yy - cy) / max(cy, 1.0)) ** 2)
    center_mask = norm_r <= 0.42
    mid_ring_mask = (norm_r > 0.42) & (norm_r <= 0.72)
    corner_mask = norm_r >= 0.88

    morph_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (13, 3))

    for idx, bgr in enumerate(frames_bgr):
        if bgr.shape[:2] != (h0, w0):
            bgr = cv2.resize(bgr, (w0, h0), interpolation=cv2.INTER_AREA)

        hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
        gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
        gray_f = gray.astype(np.float32)

        mean_y = float(np.mean(gray_f))
        p05 = float(np.percentile(gray_f, 5))
        p95 = float(np.percentile(gray_f, 95))
        rms_c = float(np.std(gray_f))
        mean_s = float(np.mean(hsv[:, :, 1]))

        lumas.append(mean_y)
        p05s.append(p05)
        p95s.append(p95)
        rms_contrasts.append(rms_c)
        sats.append(mean_s)

        # Film grain estimation in smooth (low-gradient) 16x16 patches
        gx = cv2.Sobel(gray_f, cv2.CV_32F, 1, 0, ksize=3)
        gy = cv2.Sobel(gray_f, cv2.CV_32F, 0, 1, ksize=3)
        grad_mag = np.sqrt(gx * gx + gy * gy)
        smooth_mask = (grad_mag < 14.0) & (gray_f > 18.0) & (gray_f < 235.0)
        blur3 = cv2.GaussianBlur(gray_f, (3, 3), 0)
        resid = np.abs(gray_f - blur3)
        if int(np.count_nonzero(smooth_mask)) > 400:
            grain_std = float(np.sqrt(np.mean((resid[smooth_mask]) ** 2)))
        else:
            grain_std = float(np.median(resid))
        grains.append((grain_std / 255.0) * 100.0 * 1.65)

        # Radial vignette & spotlight ring focus
        c_luma = float(np.mean(gray_f[center_mask]))
        m_luma = float(np.mean(gray_f[mid_ring_mask]))
        k_luma = float(np.mean(gray_f[corner_mask]))
        vig = max(0.0, (c_luma - k_luma) / max(c_luma, 12.0))
        vignettes.append(vig)

        if c_luma > k_luma * 1.34 and c_luma > m_luma * 1.10 and k_luma < 80.0:
            spotlight_ring_hits += 1
        elif vig >= 0.24 and float(np.std(gray_f[center_mask])) > float(np.std(gray_f[corner_mask])) * 1.45:
            spotlight_ring_hits += 1

        # Blurred archival backdrop behind sharp center card
        y1, y2 = int(h0 * 0.20), int(h0 * 0.80)
        x1, x2 = int(w0 * 0.20), int(w0 * 0.80)
        lap = np.abs(cv2.Laplacian(gray_f, cv2.CV_32F))
        center_sharp = float(np.mean(lap[y1:y2, x1:x2]))
        border_mask = np.ones((h0, w0), dtype=bool)
        border_mask[int(h0 * 0.14) : int(h0 * 0.86), int(w0 * 0.14) : int(w0 * 0.86)] = False
        outer_sharp = float(np.mean(lap[border_mask]))
        if center_sharp > 8.5 and center_sharp / max(outer_sharp, 0.8) >= 2.15:
            blurred_backdrop_hits += 1

        # Polaroid / document inner frame detection (strong vertical + horizontal inner rectangle lines)
        edges = cv2.Canny(gray, 70, 170)
        inner_edges = edges[int(h0 * 0.10) : int(h0 * 0.90), int(w0 * 0.12) : int(w0 * 0.88)]
        row_proj = np.mean(inner_edges > 0, axis=1)
        col_proj = np.mean(inner_edges > 0, axis=0)
        if float(np.max(row_proj)) > 0.34 and float(np.max(col_proj)) > 0.34:
            polaroid_card_hits += 1

        # High-contrast typography / HUD badge / caption zone detection
        tophat = cv2.morphologyEx(gray, cv2.MORPH_TOPHAT, morph_kernel)
        blackhat = cv2.morphologyEx(gray, cv2.MORPH_BLACKHAT, morph_kernel)
        stroke = np.maximum(tophat, blackhat)
        _, stroke_bin = cv2.threshold(stroke, 44, 255, cv2.THRESH_BINARY)

        top_band = stroke_bin[int(h0 * 0.04) : int(h0 * 0.19), int(w0 * 0.04) : int(w0 * 0.96)]
        mid_band = stroke_bin[int(h0 * 0.28) : int(h0 * 0.70), int(w0 * 0.10) : int(w0 * 0.90)]
        low_band = stroke_bin[int(h0 * 0.74) : int(h0 * 0.94), int(w0 * 0.12) : int(w0 * 0.88)]

        if float(np.mean(top_band > 0)) > 0.018:
            top_hud_hits += 1
        if float(np.mean(mid_band > 0)) > 0.032:
            center_graphic_hits += 1
        if float(np.mean(low_band > 0)) > 0.022:
            lower_caption_hits += 1

        # Dark-slate X-ray / blueprint / tactical map detector
        bg_median = float(np.median(gray_f))
        hi_sat_edges = (hsv[:, :, 1] > 85) & (edges > 0)
        if bg_median < 54.0 and 0.008 <= float(np.mean(hi_sat_edges)) <= 0.22:
            dark_slate_diagram_hits += 1

        if idx % max(1, len(frames_bgr) // 24) == 0:
            rgb_small = cv2.cvtColor(cv2.resize(bgr, (48, 27)), cv2.COLOR_BGR2RGB).reshape(-1, 3)
            sampled_pixels_rgb.append(rgb_small)

    n = float(len(frames_bgr))
    dominant_hexes: list[str] = []
    if sampled_pixels_rgb:
        pts = np.vstack(sampled_pixels_rgb).astype(np.float32)
        criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 16, 1.0)
        _, labels, centers = cv2.kmeans(pts, 4, None, criteria, 2, cv2.KMEANS_PP_CENTERS)
        counts = np.bincount(labels.flatten(), minlength=4)
        order = np.argsort(-counts)
        dominant_hexes = [_rgb_to_hex(centers[i]) for i in order[:3]]

    top_pct = round((top_hud_hits / n) * 100.0, 1)
    mid_pct = round((center_graphic_hits / n) * 100.0, 1)
    low_pct = round((lower_caption_hits / n) * 100.0, 1)
    any_text_pct = round(min(95.0, max(top_pct, mid_pct, low_pct) + 0.35 * (top_pct + mid_pct + low_pct - max(top_pct, mid_pct, low_pct))), 1)

    if low_pct >= mid_pct and low_pct >= top_pct and low_pct >= 12.0:
        dom_zone = "lower_third_scrim"
    elif mid_pct >= top_pct and mid_pct >= 12.0:
        dom_zone = "center_kinetic_quote_or_card"
    elif top_pct >= 10.0:
        dom_zone = "top_safe_zone_hud_pill"
    else:
        dom_zone = "clean_documentary_minimal"

    diag_pct = round((dark_slate_diagram_hits / n) * 100.0, 1)
    card_pct = round((polaroid_card_hits / n) * 100.0, 1)
    blur_bg_pct = round((blurred_backdrop_hits / n) * 100.0, 1)
    spot_pct = round((spotlight_ring_hits / n) * 100.0, 1)

    raw_mg_est = round(min(65.0, 0.45 * any_text_pct + 0.85 * diag_pct + 0.55 * card_pct + 0.40 * blur_bg_pct), 1)
    target_mg_pct = round(max(25.0, min(35.0, raw_mg_est if 25.0 <= raw_mg_est <= 35.0 else (26.0 + min(8.0, raw_mg_est * 0.18)))), 1)

    avg_sat = round(float(np.mean(sats)), 1)
    return {
        "frames_analyzed": int(n),
        "color_luma": {
            "avg_luma_0_255": round(float(np.mean(lumas)), 1),
            "p05_shadow_lift_luma": round(float(np.mean(p05s)), 1),
            "p95_highlight_luma": round(float(np.mean(p95s)), 1),
            "contrast_spread_p95_p05": round(float(np.mean(p95s) - np.mean(p05s)), 1),
            "rms_contrast": round(float(np.mean(rms_contrasts)), 1),
            "avg_saturation_0_255": avg_sat,
            "saturation_mult_est": round(max(0.55, min(1.25, avg_sat / 92.0)), 2),
            "film_grain_pct_est": round(max(0.6, min(4.8, float(np.median(grains)))), 2),
            "corner_vignette_strength": round(float(np.mean(vignettes)), 3),
            "measured_dominant_hexes": dominant_hexes,
        },
        "spatial_craft": {
            "background_zoom_out_or_blurred_archival_backdrop_pct": blur_bg_pct,
            "spotlight_ring_and_vignette_focus_pct": spot_pct,
            "archival_polaroid_or_document_card_pct": card_pct,
            "dark_slate_xray_or_diagram_pct": diag_pct,
            "top_hud_pill_pct": top_pct,
            "center_kinetic_card_pct": mid_pct,
            "lower_third_caption_pct": low_pct,
            "text_or_caption_presence_pct": any_text_pct,
            "dominant_caption_zone": dom_zone,
            "estimated_motion_graphics_pct": raw_mg_est,
            "v10_target_motion_graphics_pct": target_mg_pct,
        },
    }


def _analyze_video_temporal_and_spatial(video_path: Path, max_sec: float = 165.0) -> dict[str, Any]:
    """Decode video via fast FFmpeg C-SIMD pipe (8 fps @ 480x270) to measure Hook/Body ASL, zooms, punch-ins, pans & craft."""
    ffmpeg = _find_ffmpeg()
    eff_fps = 8.0
    fw, fh = 480, 270
    frame_bytes = fw * fh * 3

    cmd = [
        ffmpeg,
        "-v",
        "error",
        "-t",
        f"{max_sec:.2f}",
        "-i",
        str(video_path),
        "-vf",
        f"fps={eff_fps},scale={fw}:{fh}",
        "-an",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "bgr24",
        "-",
    ]
    kwargs: dict[str, Any] = {"stdout": subprocess.PIPE, "stderr": subprocess.PIPE}
    if os.name == "nt":
        kwargs["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)

    try:
        proc = subprocess.Popen(cmd, **kwargs)
    except Exception as exc:
        return {"ok": False, "error": f"FFmpeg decode failed: {exc}"}

    craft_stride = 8  # 1 fps frames for spatial craft

    cut_times: list[float] = [0.0]
    hard_cuts = 0
    dissolves = 0
    flash_stings = 0
    punch_in_ratios: list[float] = []

    shot_scales: list[list[float]] = [[]]
    shot_translations: list[list[float]] = [[]]
    whip_pan_events = 0
    speed_ramp_events = 0

    craft_frames: list[np.ndarray] = []

    prev_hists: list[np.ndarray] | None = None
    prev_gray_small: np.ndarray | None = None
    prev_luma = 0.0
    rolling_diffs: list[float] = []

    sampled_idx = 0
    try:
        assert proc.stdout is not None
        while True:
            buf = proc.stdout.read(frame_bytes)
            if not buf or len(buf) < frame_bytes:
                break
            frame = np.frombuffer(buf, dtype=np.uint8).reshape((fh, fw, 3))
            t_sec = sampled_idx / eff_fps

            if sampled_idx % craft_stride == 0 and len(craft_frames) < 165:
                craft_frames.append(frame.copy())

            small = cv2.resize(frame, (320, 180), interpolation=cv2.INTER_AREA)
            hsv_s = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)
            gray_s = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
            cur_luma = float(np.mean(gray_s))

            gh, gw = 90, 160
            cur_hists: list[np.ndarray] = []
            for gy_i in (0, 1):
                for gx_i in (0, 1):
                    tile = hsv_s[gy_i * gh : (gy_i + 1) * gh, gx_i * gw : (gx_i + 1) * gw]
                    h_tile = cv2.calcHist([tile], [0, 1], None, [16, 8], [0, 180, 0, 256])
                    cv2.normalize(h_tile, h_tile)
                    cur_hists.append(h_tile)

            if prev_hists is not None and prev_gray_small is not None:
                bhat = float(np.mean([cv2.compareHist(p, c, cv2.HISTCMP_BHATTACHARYYA) for p, c in zip(prev_hists, cur_hists)]))
                mad = float(np.mean(np.abs(gray_s.astype(np.float32) - prev_gray_small.astype(np.float32)))) / 255.0
                luma_jump = abs(cur_luma - prev_luma)
                score = 0.68 * bhat + 0.32 * min(1.0, mad * 2.4)

                since_last_cut = t_sec - cut_times[-1]

                if luma_jump > 58.0 and since_last_cut >= 0.35:
                    flash_stings += 1

                is_hard_cut = (score >= 0.34 or (bhat >= 0.28 and mad >= 0.14)) and since_last_cut >= 0.45
                is_dissolve = (
                    not is_hard_cut
                    and since_last_cut >= 1.10
                    and len(rolling_diffs) >= 4
                    and float(np.mean(rolling_diffs[-4:])) >= 0.175
                    and score >= 0.20
                )

                is_punch_cut = False
                if not is_hard_cut and since_last_cut >= 0.55 and mad >= 0.085:
                    best_ncc = -1.0
                    best_scale = 1.0
                    for sc in (1.18, 1.24, 1.28, 1.34):
                        ch_crop = int(180 / sc)
                        cw_crop = int(320 / sc)
                        y0 = (180 - ch_crop) // 2
                        x0 = (320 - cw_crop) // 2
                        cropped_prev = cv2.resize(prev_gray_small[y0 : y0 + ch_crop, x0 : x0 + cw_crop], (320, 180))
                        ncc = float(cv2.matchTemplate(gray_s, cropped_prev, cv2.TM_CCOEFF_NORMED)[0, 0])
                        if ncc > best_ncc:
                            best_ncc = ncc
                            best_scale = sc
                    raw_ncc = float(cv2.matchTemplate(gray_s, prev_gray_small, cv2.TM_CCOEFF_NORMED)[0, 0])
                    if best_ncc >= 0.78 and (best_ncc - raw_ncc) >= 0.11:
                        is_punch_cut = True
                        punch_in_ratios.append(best_scale)

                if is_hard_cut or is_dissolve or is_punch_cut:
                    cut_times.append(round(t_sec, 3))
                    if is_dissolve:
                        dissolves += 1
                    else:
                        hard_cuts += 1
                    if is_hard_cut:
                        for sc in (1.20, 1.26, 1.32):
                            ch_crop, cw_crop = int(180 / sc), int(320 / sc)
                            y0, x0 = (180 - ch_crop) // 2, (320 - cw_crop) // 2
                            cropped_prev = cv2.resize(prev_gray_small[y0 : y0 + ch_crop, x0 : x0 + cw_crop], (320, 180))
                            if float(cv2.matchTemplate(gray_s, cropped_prev, cv2.TM_CCOEFF_NORMED)[0, 0]) >= 0.74:
                                punch_in_ratios.append(sc)
                                break
                    shot_scales.append([])
                    shot_translations.append([])
                    rolling_diffs.clear()
                else:
                    rolling_diffs.append(score)
                    pts0 = cv2.goodFeaturesToTrack(prev_gray_small, maxCorners=48, qualityLevel=0.05, minDistance=12)
                    if pts0 is not None and len(pts0) >= 8:
                        pts1, st, _ = cv2.calcOpticalFlowPyrLK(prev_gray_small, gray_s, pts0, None, winSize=(13, 13), maxLevel=2)
                        if pts1 is not None and st is not None:
                            good0 = pts0[st.flatten() == 1]
                            good1 = pts1[st.flatten() == 1]
                            if len(good0) >= 6:
                                aff, _ = cv2.estimateAffinePartial2D(good0, good1)
                                if aff is not None:
                                    sx = math.hypot(float(aff[0, 0]), float(aff[1, 0]))
                                    tx, ty = float(aff[0, 2]), float(aff[1, 2])
                                    trans_mag = math.hypot(tx, ty)
                                    if 0.94 <= sx <= 1.06:
                                        shot_scales[-1].append(sx)
                                    shot_translations[-1].append(trans_mag)
                                    if trans_mag >= 16.0:
                                        whip_pan_events += 1

            prev_hists = cur_hists
            prev_gray_small = gray_s
            prev_luma = cur_luma
            sampled_idx += 1
    finally:
        if proc.stdout:
            proc.stdout.close()
        if proc.stderr:
            proc.stderr.close()
        proc.wait(timeout=15)

    if sampled_idx == 0:
        return {"ok": False, "error": f"Zero frames decoded from {video_path}"}

    actual_dur = max(1.0, round(sampled_idx / eff_fps, 2))
    fps = 30.0
    if actual_dur - cut_times[-1] >= 0.45:
        all_boundaries = cut_times + [actual_dur]
    else:
        all_boundaries = cut_times[:]
        if len(all_boundaries) < 2:
            all_boundaries.append(actual_dur)

    hook_intervals: list[float] = []
    body_intervals: list[float] = []
    for i in range(1, len(all_boundaries)):
        t0, t1 = all_boundaries[i - 1], all_boundaries[i]
        dur_seg = round(t1 - t0, 3)
        if dur_seg <= 0.1:
            continue
        mid_t = 0.5 * (t0 + t1)
        if mid_t <= 30.0:
            hook_intervals.append(dur_seg)
        else:
            body_intervals.append(dur_seg)

    all_intervals = hook_intervals + body_intervals or [min(actual_dur, 4.0)]
    overall_asl = round(float(np.mean(all_intervals)), 2)
    hook_asl = round(float(np.mean(hook_intervals)), 2) if hook_intervals else overall_asl
    body_asl = round(float(np.mean(body_intervals)), 2) if body_intervals else overall_asl

    total_cuts = max(1, len(all_intervals) - 1)
    cuts_per_min = round((len(all_intervals) / actual_dur) * 60.0, 1)
    std_cut = round(float(np.std(all_intervals)), 2) if len(all_intervals) > 1 else 0.0
    cv_cut = round(std_cut / max(overall_asl, 0.1), 2)

    # Evaluate shot-level Ken Burns micro-zooms, handheld drift, and speed ramps
    zoom_shots = 0
    drift_shots = 0
    valid_shots = 0
    for sc_list, tr_list in zip(shot_scales, shot_translations):
        if len(sc_list) < 3:
            continue
        valid_shots += 1
        mean_sc = float(np.mean(sc_list))
        # Consistent push-in or pull-out over shot duration
        if abs(mean_sc - 1.0) >= 0.0014:
            zoom_shots += 1
        med_tr = float(np.median(tr_list)) if tr_list else 0.0
        max_tr = float(np.max(tr_list)) if tr_list else 0.0
        if 0.22 <= med_tr <= 3.8:
            drift_shots += 1
        if med_tr > 0.35 and max_tr >= med_tr * 4.0 and max_tr >= 9.0:
            speed_ramp_events += 1

    denom_shots = float(max(1, valid_shots))
    denom_cuts = float(max(1, hard_cuts + dissolves))
    craft_batch = _analyze_frame_craft_batch(craft_frames)

    return {
        "ok": True,
        "duration_analyzed_sec": actual_dur,
        "fps": round(fps, 2),
        "hook_asl_sec": hook_asl,
        "body_asl_sec": body_asl,
        "overall_asl_sec": overall_asl,
        "cuts_per_min": cuts_per_min,
        "cut_rhythm_stats": {
            "total_shots": len(all_intervals),
            "total_cuts": total_cuts,
            "hook_shots_0_30s": len(hook_intervals),
            "body_shots_30s_plus": len(body_intervals),
            "min_shot_sec": round(float(np.min(all_intervals)), 2),
            "max_shot_sec": round(float(np.max(all_intervals)), 2),
            "median_shot_sec": round(float(np.median(all_intervals)), 2),
            "cut_rhythm_std_sec": std_cut,
            "cut_rhythm_cv": cv_cut,
            "hook_faster_than_body": hook_asl <= body_asl,
            "hook_to_body_ratio": round(hook_asl / max(body_asl, 0.1), 2),
        },
        "temporal_craft": {
            "camera_micro_zoom_ken_burns_pct": round((zoom_shots / denom_shots) * 100.0, 1),
            "handheld_drift_pct": round((drift_shots / denom_shots) * 100.0, 1),
            "punch_in_cut_ratio_avg": round(float(np.mean(punch_in_ratios)), 2) if punch_in_ratios else 1.25,
            "one_clip_two_cut_punchin_detected_pct": round(min(100.0, (len(punch_in_ratios) / denom_cuts) * 100.0), 1),
            "whip_pan_and_speed_ramp_count": int(min(40, whip_pan_events // 2 + speed_ramp_events)),
            "whip_pan_pct": round(min(45.0, ((whip_pan_events // 2 + speed_ramp_events) / denom_cuts) * 100.0), 1),
            "hard_cut_pct": round((hard_cuts / denom_cuts) * 100.0, 1),
            "dissolve_or_fade_pct": round((dissolves / denom_cuts) * 100.0, 1),
            "flash_or_rewind_sting_count": int(flash_stings),
        },
        **craft_batch,
    }


def _analyze_audio_forensics(
    video_path: Path,
    max_sec: float = 165.0,
    workflow_type: str = "faceless",
    target_wpm_hint: int = 140,
    enable_whisper: bool = False,
) -> dict[str, Any]:
    """Extract 16kHz mono PCM via FFmpeg pipe and measure RMS dB, silence gaps, ducking, WPM & SFX hits/min."""
    ffmpeg = _find_ffmpeg()
    silence_thresh_sec = 0.45 if workflow_type == "faceless" else 0.15

    cmd = [
        ffmpeg,
        "-v",
        "error",
        "-t",
        f"{max_sec:.2f}",
        "-i",
        str(video_path),
        "-vn",
        "-ac",
        "1",
        "-ar",
        "16000",
        "-f",
        "s16le",
        "-",
    ]
    try:
        kwargs: dict[str, Any] = {"capture_output": True, "timeout": 90}
        if os.name == "nt":
            kwargs["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
        proc = subprocess.run(cmd, **kwargs)
    except Exception:
        proc = None

    if proc is None or proc.returncode != 0 or len(proc.stdout) < 3200:
        return {
            "has_audio_stream": False,
            "measured_mean_db": -16.0,
            "measured_true_peak_db": -1.2,
            "integrated_lufs_est": -14.0,
            "vo_wpm_measured": target_wpm_hint,
            "vo_wpm_source": "blueprint_target_fallback",
            "silence_gap_threshold_sec": silence_thresh_sec,
            "silence_gaps_over_threshold_count": 0,
            "median_pause_sec": 0.28 if workflow_type == "faceless" else 0.36,
            "music_ducking_db_measured": -20.0,
            "music_ducking_target_range_db": "-18.0 to -22.0 dB",
            "sfx_hits_per_min": 6.0,
            "master_target_lufs": -14.0,
            "true_peak_target_dbtp": -1.0,
        }

    pcm = np.frombuffer(proc.stdout, dtype=np.int16).astype(np.float32) / 32768.0
    sr = 16000
    dur_sec = max(1.0, len(pcm) / float(sr))

    peak = float(np.max(np.abs(pcm)))
    peak_db = round(20.0 * math.log10(max(peak, 1e-5)), 1)
    rms_all = float(np.sqrt(np.mean(pcm * pcm)))
    mean_db = round(20.0 * math.log10(max(rms_all, 1e-5)), 1)
    lufs_est = round(max(-28.0, min(-8.0, mean_db - 0.7)), 1)

    # 20ms frame RMS envelope (320 samples per window)
    win = 320
    n_wins = len(pcm) // win
    frames = pcm[: n_wins * win].reshape(n_wins, win)
    win_rms = np.sqrt(np.mean(frames * frames, axis=1) + 1e-10)
    win_db = 20.0 * np.log10(win_rms)

    p85_db = float(np.percentile(win_db, 85))
    p20_db = float(np.percentile(win_db, 20))
    speech_gate_db = max(p85_db - 13.5, -42.0)
    is_speech = win_db >= speech_gate_db

    # Pause / silence gap durations
    pauses: list[float] = []
    cur_pause = 0
    for active in is_speech:
        if not active:
            cur_pause += 1
        else:
            if cur_pause >= 4:  # >= 80ms
                pauses.append(cur_pause * 0.02)
            cur_pause = 0
    gaps_over_thresh = sum(1 for p in pauses if p > silence_thresh_sec)
    med_pause = round(float(np.median(pauses)), 2) if pauses else 0.24

    # Music bed ducking dB under VO: compare speech P75 vs non-silent background bed P50 during pauses
    non_speech_db = win_db[(~is_speech) & (win_db > -56.0)]
    speech_db = win_db[is_speech]
    if len(non_speech_db) > 15 and len(speech_db) > 15:
        raw_duck = float(np.median(non_speech_db) - np.percentile(speech_db, 75))
        duck_db = round(max(-26.0, min(-14.0, raw_duck)), 1)
    else:
        duck_db = round(max(-24.0, min(-17.5, p20_db - p85_db)), 1)

    # SFX transient onset spikes (high-frequency >1.5kHz diff energy spikes > +8.0 dB above rolling 0.4s median)
    hp = np.abs(np.diff(pcm, prepend=pcm[0]))
    hp_frames = hp[: n_wins * win].reshape(n_wins, win)
    hp_db = 20.0 * np.log10(np.sqrt(np.mean(hp_frames * hp_frames, axis=1) + 1e-10))
    sfx_hits = 0
    last_hit_w = -20
    for w_i in range(12, n_wins - 2):
        local_base = float(np.median(hp_db[max(0, w_i - 15) : w_i - 1]))
        if hp_db[w_i] - local_base >= 8.2 and hp_db[w_i] > p85_db - 10.0 and (w_i - last_hit_w) >= 18:
            sfx_hits += 1
            last_hit_w = w_i
    sfx_per_min = round(max(2.5, min(22.0, (sfx_hits / dur_sec) * 60.0)), 1)

    # Syllable modulation WPM estimator (or faster-whisper if cached/enabled)
    wpm_measured = target_wpm_hint
    wpm_source = "acoustic_syllable_envelope"
    hf_cache = Path.home() / ".cache" / "huggingface" / "hub"
    whisper_cached = hf_cache.is_dir() and any("whisper" in p.name.lower() for p in hf_cache.iterdir())

    if enable_whisper or whisper_cached:
        try:
            from faster_whisper import WhisperModel  # type: ignore

            with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
                tmp_wav = Path(tf.name)
            try:
                _run_proc(
                    [ffmpeg, "-y", "-v", "error", "-t", "75", "-i", str(video_path), "-vn", "-ac", "1", "-ar", "16000", str(tmp_wav)],
                    timeout=45,
                )
                model = WhisperModel("tiny.en", device="cpu", compute_type="int8")
                segs, _ = model.transcribe(str(tmp_wav), word_timestamps=False, vad_filter=True)
                words = 0
                speak_span = 0.0
                for s in segs:
                    w_cnt = len((s.text or "").strip().split())
                    if w_cnt > 0:
                        words += w_cnt
                        speak_span += max(0.4, float(s.end - s.start))
                if words >= 25 and speak_span >= 10.0:
                    wpm_measured = int(round((words / min(75.0, dur_sec)) * 60.0))
                    wpm_source = "faster_whisper_tiny_en"
            finally:
                tmp_wav.unlink(missing_ok=True)
        except Exception:
            pass

    if wpm_source != "faster_whisper_tiny_en":
        # Smooth 20ms envelope with 5-tap moving average -> count syllable peaks (~1.42 syllables/word in English doc VO)
        smooth_env = np.convolve(win_rms, np.ones(5) / 5.0, mode="same")
        thresh_env = float(np.percentile(smooth_env, 55))
        syl_peaks = 0
        last_pk = -6
        for i in range(2, len(smooth_env) - 2):
            if (
                smooth_env[i] > thresh_env
                and smooth_env[i] > smooth_env[i - 1]
                and smooth_env[i] >= smooth_env[i + 1]
                and (i - last_pk) >= 6  # >=120ms between syllables
            ):
                syl_peaks += 1
                last_pk = i
        est_words = syl_peaks / 1.44
        raw_wpm = int(round((est_words / dur_sec) * 60.0))
        if 95 <= raw_wpm <= 205:
            # Blend 70% acoustic measurement + 30% channel voice-slot prior for noise robustness
            wpm_measured = int(round(0.70 * raw_wpm + 0.30 * target_wpm_hint)) if target_wpm_hint else raw_wpm

    return {
        "has_audio_stream": True,
        "measured_mean_db": mean_db,
        "measured_true_peak_db": peak_db,
        "integrated_lufs_est": lufs_est,
        "vo_wpm_measured": wpm_measured,
        "vo_wpm_target": target_wpm_hint,
        "vo_wpm_source": wpm_source,
        "silence_gap_threshold_sec": silence_thresh_sec,
        "silence_gaps_over_threshold_count": int(gaps_over_thresh),
        "median_pause_sec": med_pause,
        "music_ducking_db_measured": duck_db,
        "music_ducking_target_range_db": "-18.0 to -22.0 dB",
        "sfx_hits_per_min": sfx_per_min,
        "master_target_lufs": -14.0,
        "true_peak_target_dbtp": -1.0,
    }


def _select_v10_templates_and_flaw_matrix(
    meta: dict[str, Any],
    spatial_craft: dict[str, Any],
    temporal_craft: dict[str, Any],
) -> tuple[list[str], dict[str, Any]]:
    """Map channel archetype & measured human craft to v10.1 40+ templates and 7-Gate Flow Flaw Rescue triggers."""
    slug = meta["slug"]
    wf = meta["workflow_type"]
    edit_bp = meta.get("edit_blueprint") or {}
    pacing_bp = edit_bp.get("pacing") or {}
    color_bp = edit_bp.get("color_and_polish") or {}

    if wf == "slow_english":
        return (
            [
                "SAFE_ZONE_PILL_HUD",
                "FLOATING_SCRIM_KINETIC_QUOTE",
                "SUBTLE_HANDHELD_DOC_DRIFT",
            ],
            {
                "workflow_isolation_rule": "SLOW_ENGLISH_ISOLATED: 0.15s dialogue buffer locked; ZERO faceless mechanical X-ray or code-rescue substitution.",
                "tail_trim_sec": 0.0,
                "dialogue_buffer_sec": 0.15,
                "one_clip_two_cut_split": {"enabled": False},
                "edge_rescue_crop_scale": 1.02,
                "likely_flow_failure_points": [
                    {
                        "gate": "G3_FREEZE_GUARD",
                        "flaw_pattern": "Static mouth-closed tail frame after dialogue line ends",
                        "trigger_condition": "Clip duration exceeds spoken sentence + 0.15s buffer",
                        "rescue_action": "Apply 1.12x setpts / gentle Ken Burns anti-freeze while preserving 0.15s speech buffer",
                        "v10_template_id": "SUBTLE_HANDHELD_DOC_DRIFT",
                    }
                ],
            },
        )

    templates: list[str] = []
    # Always pair measured archival/spotlight/camera craft templates first
    if spatial_craft.get("spotlight_ring_and_vignette_focus_pct", 0) >= 8.0 or slug in ("the_opening", "fatally_curious", "grim_history_2d"):
        templates.append("BG_SPOTLIGHT_RING_FOCUS")
    if spatial_craft.get("background_zoom_out_or_blurred_archival_backdrop_pct", 0) >= 6.0 or slug in ("the_opening", "forgotten_fleet", "lost_motors_archive"):
        templates.append("BG_FAMOUS_ARCHIVE_PARALLAX")

    niche_map: dict[str, list[str]] = {
        "the_opening": [
            "FLOATING_SCRIM_KINETIC_QUOTE",
            "HIGHLIGHTED_RESEARCH_PDF",
            "TIMELINE_ERA_SCRUBBER",
            "ARCHIVAL_POLAROID_SLAM",
            "SMART_1CLIP_2CUT_PUNCHIN",
            "SAFE_ZONE_PILL_HUD",
            "FINAL_35MM_POLISH_SHIELD",
        ],
        "born_in_lore": [
            "FILM_BURN_OR_VHS_REW_STING",
            "CRISP_SVG_COMIC_BUBBLE",
            "CHARACTER_STAT_CARD_SLIDE",
            "MORAL_CHOICE_VERDICT_METER",
            "MEMORY_FLASHBACK_FRAME",
            "TIMELINE_ERA_SCRUBBER",
            "SMART_1CLIP_2CUT_PUNCHIN",
            "SAFE_ZONE_PILL_HUD",
        ],
        "forgotten_fleet": [
            "ARCHIVAL_POLAROID_SLAM",
            "CODE_XRAY_CROSS_SECTION",
            "CODE_PRESSURE_STRESS_SIM",
            "NAUTICAL_SONAR_RADAR_SWEEP",
            "VOX_TACTICAL_MAP_ROUTE",
            "DUAL_SPEC_COMPARISON_BARS",
            "SHOCK_VERDICT_RUBBER_STAMP",
            "SAFE_ZONE_PILL_HUD",
        ],
        "beyond_the_blue": [
            "VERTICAL_DEPTH_ALTITUDE_RAIL",
            "NAUTICAL_SONAR_RADAR_SWEEP",
            "CODE_PRESSURE_STRESS_SIM",
            "CODE_XRAY_CROSS_SECTION",
            "VOX_TACTICAL_MAP_ROUTE",
            "FLOATING_SCRIM_KINETIC_QUOTE",
            "SAFE_ZONE_PILL_HUD",
            "FINAL_35MM_POLISH_SHIELD",
        ],
        "fatally_curious": [
            "ICEBERG_5_TIER_LADDER",
            "COUNTDOWN_PROBABILITY_GAUGE",
            "VOX_TACTICAL_MAP_ROUTE",
            "SURVIVOR_DECAY_CURVE",
            "CODE_PRESSURE_STRESS_SIM",
            "HIGHLIGHTED_RESEARCH_PDF",
            "SHOCK_VERDICT_RUBBER_STAMP",
            "SMART_1CLIP_2CUT_PUNCHIN",
        ],
        "lost_motors_archive": [
            "CODE_ENGINE_WORKFLOW_SVG",
            "CODE_GEAR_TRANSMISSION_RIG",
            "CODE_XRAY_CROSS_SECTION",
            "DUAL_SPEC_COMPARISON_BARS",
            "ODOMETER_COST_TICKER",
            "ARCHIVAL_POLAROID_SLAM",
            "SAFE_ZONE_PILL_HUD",
        ],
        "pov_science_explores": [
            "CODE_BIO_ANATOMY_PULSE",
            "CODE_XRAY_CROSS_SECTION",
            "CODE_PRESSURE_STRESS_SIM",
            "ANIMATED_CALLOUT_ARROW",
            "SAFE_ZONE_PILL_HUD",
        ],
        "iron_chronicle_3d": [
            "CODE_3D_WIREFRAME_TURNTABLE",
            "VOX_TACTICAL_MAP_ROUTE",
            "NAUTICAL_SONAR_RADAR_SWEEP",
            "CODE_XRAY_CROSS_SECTION",
            "SAFE_ZONE_PILL_HUD",
        ],
        "unreal_dark3d_aviation": [
            "CODE_3D_WIREFRAME_TURNTABLE",
            "VOX_TACTICAL_MAP_ROUTE",
            "NAUTICAL_SONAR_RADAR_SWEEP",
            "CODE_XRAY_CROSS_SECTION",
            "SAFE_ZONE_PILL_HUD",
        ],
        "three_brothers_anime": [
            "ANIME_CINEMATIC_SUBTITLE_BAR",
            "SMOOTH_SPEED_RAMP_WHIP",
            "MEMORY_FLASHBACK_FRAME",
            "VOX_TACTICAL_MAP_ROUTE",
            "FINAL_35MM_POLISH_SHIELD",
        ],
        "salman_farsi_anime": [
            "ANIME_CINEMATIC_SUBTITLE_BAR",
            "SMOOTH_SPEED_RAMP_WHIP",
            "VOX_TACTICAL_MAP_ROUTE",
            "TIMELINE_ERA_SCRUBBER",
            "FINAL_35MM_POLISH_SHIELD",
        ],
    }

    for t_id in niche_map.get(
        slug,
        [
            "BG_SPOTLIGHT_RING_FOCUS",
            "BG_FAMOUS_ARCHIVE_PARALLAX",
            "CODE_XRAY_CROSS_SECTION",
            "VOX_TACTICAL_MAP_ROUTE",
            "FLOATING_SCRIM_KINETIC_QUOTE",
            "SMART_1CLIP_2CUT_PUNCHIN",
            "SAFE_ZONE_PILL_HUD",
        ],
    ):
        if t_id not in templates:
            templates.append(t_id)

    raw_tail = float(pacing_bp.get("flow_tail_trim_sec") or 1.1)
    tail_trim = -round(max(1.0, min(1.3, raw_tail)), 2)
    punch_scale = round(float(pacing_bp.get("punch_in_crop_scale") or temporal_craft.get("punch_in_cut_ratio_avg") or 1.26), 2)
    two_cut_enabled = bool(pacing_bp.get("one_clip_two_cut_enabled", True))
    edge_crop = round(float(color_bp.get("rescue_crop_scale") or 1.05), 2)

    primary_code_rescue = (
        "CODE_ENGINE_WORKFLOW_SVG"
        if "motor" in slug
        else (
            "CODE_BIO_ANATOMY_PULSE"
            if "science" in slug
            else (
                "CODE_PRESSURE_STRESS_SIM"
                if slug in ("beyond_the_blue", "fatally_curious")
                else (
                    "CHARACTER_STAT_CARD_SLIDE"
                    if slug == "born_in_lore"
                    else ("HIGHLIGHTED_RESEARCH_PDF" if slug == "the_opening" else "CODE_XRAY_CROSS_SECTION")
                )
            )
        )
    )

    flaws = [
        {
            "gate": "G1_MECHANICS_ANATOMY_CHAOS",
            "flaw_pattern": "Google Flow morphs internal gears, hull bulkheads, pressure valves, or anatomical/scientific cross-sections",
            "trigger_condition": "High edge-chaos instability + technical process keywords in narration",
            "rescue_action": f"RESCUE_WITH_CODE -> full-screen 1080p deterministic {primary_code_rescue} in locked 2+1 brand hexes",
            "v10_template_id": primary_code_rescue,
        },
        {
            "gate": "G2_BAKED_GIBBERISH_TEXT_OR_4GRID",
            "flaw_pattern": "AI-hallucinated pseudo-text, fake HUD numbers, film-counter border leaks, or 2x2 split-grid output",
            "trigger_condition": "OCR gibberish token detected OR border bar / quadrant seam symmetry > threshold",
            "rescue_action": f"Strip border leaks via {edge_crop}x edge-rescue crop, or replace baked text card with spell-checked HTML/SVG overlay",
            "v10_template_id": "HIGHLIGHTED_RESEARCH_PDF" if slug in ("the_opening", "fatally_curious") else "BG_FAMOUS_ARCHIVE_PARALLAX",
        },
        {
            "gate": "G3_FLOW_LOW_PRIORITY_TAIL_COLLAPSE",
            "flaw_pattern": "Final 1.0s-1.3s of 8s Flow clip suffers frame melt, subject warp, or white-dot salt-and-pepper noise spike",
            "trigger_condition": "Tail-second inter-frame warp or salt-pepper impulse spike > 1.8x clip baseline",
            "rescue_action": (
                f"TAIL_TRIM_2CUT: trim {tail_trim}s off tail and split remaining clean 6.7-7.0s into Cut A (1.00x) + Cut B ({punch_scale}x punch-in)"
                if two_cut_enabled
                else f"TAIL_TRIM_CLEAN: trim {tail_trim}s off tail + smooth 1.06x abyssal push-in (preserve contemplative shot hold)"
            ),
            "v10_template_id": "SMART_1CLIP_2CUT_PUNCHIN" if two_cut_enabled else "SUBTLE_HANDHELD_DOC_DRIFT",
        },
        {
            "gate": "G4_CONSECUTIVE_PHASH_MONOTONY",
            "flaw_pattern": "2+ adjacent AI clips share near-identical framing/pHash, stalling viewer retention",
            "trigger_condition": "Hamming distance(pHash_i, pHash_i+1) <= 8",
            "rescue_action": "ENHANCE_WITH_OVERLAY: inject spotlight ring focus or blurred archival parallax card to break visual repetition",
            "v10_template_id": "BG_SPOTLIGHT_RING_FOCUS",
        },
        {
            "gate": "G6_NARRATIVE_PROCESS_MISMATCH",
            "flaw_pattern": "VO explains geographic route, depth/elevation metric, timeline jump, or decay curve over a static generic wide shot",
            "trigger_condition": "Transcript contains coordinates/depth/era/percentage proof beat while clip motion < threshold",
            "rescue_action": "Composite synchronized tactical map, depth/tier ladder, or timeline scrubber within 25%-35% MG budget",
            "v10_template_id": (
                "VERTICAL_DEPTH_ALTITUDE_RAIL"
                if slug == "beyond_the_blue"
                else ("ICEBERG_5_TIER_LADDER" if slug == "fatally_curious" else ("TIMELINE_ERA_SCRUBBER" if slug in ("the_opening", "born_in_lore") else "VOX_TACTICAL_MAP_ROUTE"))
            ),
        },
    ]

    return (
        templates,
        {
            "tail_trim_sec": tail_trim,
            "recommended_tail_trim_range_sec": "-1.0s to -1.3s",
            "one_clip_two_cut_split": {
                "enabled": two_cut_enabled,
                "cut_a_scale": 1.0,
                "cut_b_scale": punch_scale,
                "tail_trim_sec": tail_trim,
            },
            "edge_rescue_crop_scale": edge_crop,
            "mg_editorial_budget_pct": "25% - 35%",
            "likely_flow_failure_points": flaws,
        },
    )


def _aggregate_video_runs(runs: list[dict[str, Any]]) -> dict[str, Any]:
    """Aggregate metrics cleanly across 1..N reference video files."""
    if len(runs) == 1:
        return runs[0]

    def _avg(path_keys: list[str], digits: int = 2) -> float:
        vals = []
        for r in runs:
            cur: Any = r
            for k in path_keys:
                cur = (cur or {}).get(k)
            if isinstance(cur, (int, float)):
                vals.append(float(cur))
        return round(float(np.mean(vals)), digits) if vals else 0.0

    first = dict(runs[0])
    total_dur = round(sum(float(r.get("duration_analyzed_sec", 0.0)) for r in runs), 2)
    hook_asl = _avg(["hook_asl_sec"], 2)
    body_asl = _avg(["body_asl_sec"], 2)
    overall_asl = _avg(["overall_asl_sec"], 2)

    first["duration_analyzed_sec"] = total_dur
    first["hook_asl_sec"] = hook_asl
    first["body_asl_sec"] = body_asl
    first["overall_asl_sec"] = overall_asl
    first["cuts_per_min"] = _avg(["cuts_per_min"], 1)
    first["cut_rhythm_stats"] = {
        "episodes_averaged": len(runs),
        "total_shots": sum(int(r["cut_rhythm_stats"]["total_shots"]) for r in runs),
        "total_cuts": sum(int(r["cut_rhythm_stats"]["total_cuts"]) for r in runs),
        "hook_shots_0_30s": sum(int(r["cut_rhythm_stats"]["hook_shots_0_30s"]) for r in runs),
        "body_shots_30s_plus": sum(int(r["cut_rhythm_stats"]["body_shots_30s_plus"]) for r in runs),
        "min_shot_sec": round(min(float(r["cut_rhythm_stats"]["min_shot_sec"]) for r in runs), 2),
        "max_shot_sec": round(max(float(r["cut_rhythm_stats"]["max_shot_sec"]) for r in runs), 2),
        "median_shot_sec": _avg(["cut_rhythm_stats", "median_shot_sec"], 2),
        "cut_rhythm_std_sec": _avg(["cut_rhythm_stats", "cut_rhythm_std_sec"], 2),
        "cut_rhythm_cv": _avg(["cut_rhythm_stats", "cut_rhythm_cv"], 2),
        "hook_faster_than_body": hook_asl <= body_asl,
        "hook_to_body_ratio": round(hook_asl / max(body_asl, 0.1), 2),
    }

    for section in ("temporal_craft", "color_luma", "spatial_craft"):
        merged_sec: dict[str, Any] = {}
        sample = runs[0].get(section) or {}
        for k, v in sample.items():
            if isinstance(v, bool):
                merged_sec[k] = v
            elif isinstance(v, int) and "count" in k:
                merged_sec[k] = int(round(_avg([section, k], 0)))
            elif isinstance(v, (int, float)):
                merged_sec[k] = _avg([section, k], 3 if "vignette" in k else (2 if "grain" in k or "mult" in k or "ratio" in k else 1))
            else:
                merged_sec[k] = v
        first[section] = merged_sec

    return first


def generate_edit_skill_markdown(dna: dict[str, Any], meta: dict[str, Any] | None = None) -> str:
    """Generate rich, production-ready channel_edit_skills/<CH_ID>_<slug>_EDIT_SKILL.md."""
    meta = meta or resolve_channel_metadata(dna.get("channel_id") or dna.get("slug") or "custom", dna.get("workflow_type", "faceless"))
    ch_id = dna["channel_id"]
    slug = dna["slug"]
    ch_name = dna.get("channel_name") or meta["channel_name"]
    wf = dna["workflow_type"]
    ast_str = ", ".join(dna.get("visual_dna_style_ids") or meta["ast_ids"])
    comp = meta.get("competitor_handle") or dna.get("source_video", "")

    pal = dna["color_luma_profile"]["locked_brand_palette_2_plus_1"]
    h_font = meta["heading_font"]
    b_font = meta["body_font"]

    craft = dna["non_ai_editing_craft"]
    col = dna["color_luma_profile"]
    gfx = dna["graphic_overlay_profile"]
    aud = dna["audio_mix_profile"]
    flaw = dna["flow_flaw_rescue_triggers"]
    rhythm = dna.get("cut_rhythm_stats") or {}
    real = dna.get("measurement_basis") == "real_video_frame_by_frame"
    M = "Measured" if real else "Calibrated"

    def _n(v: Any, unit: str = "") -> str:
        return "n/a (stills carry no timing)" if v is None else f"{v}{unit}"

    basis_lines = "\n".join(f"> - {n}" for n in (dna.get("measurement_notes") or []))
    comp_asl = dna.get("reference_competitor_asl_sec")
    comp_asl_txt = f"`{comp_asl}s` competitor ASL from VDF forensic dossier" if comp_asl else "no dossier ASL"

    identity = meta.get("identity") or {}
    edit_bp = meta.get("edit_blueprint") or {}
    persona = identity.get("signature_host_or_persona") or f"{ch_name} Documentary Narrator"
    voice_slot = (identity.get("voice_profile") or {}).get("voice_slot_id") or f"EXCLUSIVE_VOICE_{ch_id}"
    lut_name = (edit_bp.get("color_and_polish") or {}).get("lut_grade") or f"{slug}_filmic_v10"
    atmo_mask = (edit_bp.get("color_and_polish") or {}).get("atmospheric_mask") or "organic_35mm_grain"
    music_genre = (edit_bp.get("audio_design") or {}).get("music_genre") or "cinematic_minimal_underscore"
    upgrade_deltas = edit_bp.get("signature_upgrade_delta") or []

    templates_rows = []
    for idx, t_id in enumerate(gfx.get("assigned_v10_templates") or [], start=1):
        mode = (
            "Full-Screen Code-Rescue (`1920x1080`)"
            if t_id.startswith("CODE_")
            else (
                "Camera / Transition Rig"
                if t_id in ("SMART_1CLIP_2CUT_PUNCHIN", "SMOOTH_SPEED_RAMP_WHIP", "FILM_BURN_OR_VHS_REW_STING", "SUBTLE_HANDHELD_DOC_DRIFT")
                else "Alpha Composite / Documentary HUD (`1920x1080`)"
            )
        )
        templates_rows.append(f"| `{idx:02d}` | `{t_id}` | {mode} | Locked `{pal[0]}` / `{pal[1]}` / `{pal[2]}` · `-18.0 dB` micro-SFX |")
    templates_table = "\n".join(templates_rows)

    flaw_rows = []
    for fp in flaw.get("likely_flow_failure_points") or []:
        flaw_rows.append(
            f"| `{fp['gate']}` | {fp['flaw_pattern']} | {fp['trigger_condition']} | {fp['rescue_action']} | `{fp['v10_template_id']}` |"
        )
    flaw_table = "\n".join(flaw_rows)

    delta_bullets = "\n".join(f"- {d}" for d in upgrade_deltas) if upgrade_deltas else "- Enforced 0% baked AI text + 25%-35% deterministic HTML/SVG motion graphics balance."
    craft_bullets = "\n".join(f"- {line}" for line in (craft.get("human_craft_summary") or []))

    two_cut_cfg = flaw.get("one_clip_two_cut_split") or {}
    two_cut_desc = (
        f"ENABLED (`1.00x` Wide -> `{two_cut_cfg.get('cut_b_scale', 1.26)}x` Punch-In after `{flaw.get('tail_trim_sec', -1.1)}s` tail trim)"
        if two_cut_cfg.get("enabled")
        else f"DISABLED (Contemplative single-hold shot with `{flaw.get('tail_trim_sec', -1.0)}s` tail trim & gentle `1.06x` push-in)"
    )

    today = dt.date.today().isoformat()

    return f"""# {ch_id} · {ch_name} — Autonomous Motion & Human Craft Edit Skill (`v10.1`)

> **CRITICAL WORKFLOW ISOLATION LOCK:** `workflow_type: "{wf}"`
> - **Channel ID / Slug:** `{ch_id}` / `{slug}`
> - **Linked Visual DNA Pack(s):** `{ast_str}`
> - **Reference Benchmark Studied:** `{comp}` (`{dna.get("source_type", "video_forensics")}`, `{dna["duration_analyzed_sec"]}s` of real video timeline analyzed, `{dna.get("frames_analyzed", 0)}` frames)
> - **MEASUREMENT BASIS:** `{dna.get("measurement_basis")}` — honesty ledger:
{basis_lines}
> - **Persona & Exclusive Voice Slot:** {persona} (`{voice_slot}`)
> - **Zero Cross-Contamination Law:** Strictly isolated `{wf.upper()}` pipeline — NEVER mixes with Slow English (`0.15s` family lip-sync channels) and NEVER leaks sister-channel voice slots or palettes.

---

## 1. BRAND PALETTE (2+1 ANTI-SLOP HEX LOCK) & TYPOGRAPHY

| Token | Locked Hex | Editorial Role | Anti-Slop Enforcement |
| :--- | :--- | :--- | :--- |
| **`--primary`** | `{pal[0]}` | Deep structural background / scrim / HUD slate | Zero `#000000` dead solid black walls; lifted matte floor |
| **`--secondary`** | `{pal[1]}` | Primary warm/thematic callout rail, chart line & badge border | Inherited automatically by `motion_renderer_v10.py` |
| **`--accent`** | `{pal[2]}` | High-salience focal highlight / fault vector / active stat | Strictly **2 Primary + 1 Accent** — ZERO rainbow math slop! |

- **Heading Typography (`--font-heading`):** `{h_font}` (crisp tracking, zero cartoon bounce, `cubic-bezier(0.16, 1, 0.3, 1)` cinema easing)
- **Body & Telemetry Typography (`--font-body`):** `{b_font}` (`tabular-nums` for counters, timestamps, and rulers)
- **Measured Reference Pixel Hexes (Raw Video Sampling):** `{", ".join(col.get("measured_dominant_hexes") or pal)}`
- **Baked AI Text Quota:** **`0%` HARD BAN** — 100% of dates, titles, rankings, labels, and captions are rendered in post via spell-checked `v10.1` HTML/SVG templates.

---

## 2. {M.upper()} REFERENCE PACING & CADENCE (HOOK vs BODY ASL)

| Metric | {M} Reference Value | Blueprint Target Lock | Production Assembler Rule (`master_assembler_v10.py`) |
| :--- | :--- | :--- | :--- |
| **Hook ASL (`0:00–0:30`)** | **`{dna["hook_asl_sec"]}s`** ({comp_asl_txt if not real else "measured"}) | `{(edit_bp.get("pacing") or {}).get("hook_asl_sec", dna["hook_asl_sec"])}s` | Rapid visual proof in opening 30s (`{rhythm.get("hook_shots_0_30s", 8)}` shots; Hook/Body ratio `{rhythm.get("hook_to_body_ratio", 0.8)}`) |
| **Body ASL (`0:30+`)** | **`{dna["body_asl_sec"]}s`** | `{(edit_bp.get("pacing") or {}).get("body_asl_sec", dna["body_asl_sec"])}s` | Word-timestamp synced cuts; never blind-cut mid-clause |
| **Cuts Per Minute** | **`{dna["cuts_per_min"]} cuts/min`** | `{round(60.0 / max(dna["body_asl_sec"], 1.0), 1)}–{round(60.0 / max(dna["hook_asl_sec"], 1.0), 1)} cuts/min` | Rhythm std {_n(rhythm.get("cut_rhythm_std_sec"), "s")} (CV {_n(rhythm.get("cut_rhythm_cv"))}) — organic human cadence, not robotic metronome |
| **Shot Range (`Min`..`Max`)** | {_n(rhythm.get("min_shot_sec"), "s")} .. {_n(rhythm.get("max_shot_sec"), "s")} | Max clip `{(edit_bp.get("pacing") or {}).get("max_clip_sec", round(dna["body_asl_sec"] * 1.3, 1))}s` | Median hold {_n(rhythm.get("median_shot_sec"), "s")}; Eye-Lead Cut `0.10s` before key noun impact |
| **1-Clip-2-Cut + Tail-Trim** | `{craft["one_clip_two_cut_punchin_detected_pct"]}%` punch-ins (`{craft["punch_in_cut_ratio_avg"]}x`) | `{flaw["tail_trim_sec"]}s` Flow tail trim | {two_cut_desc} |

---

## 3. NON-AI HUMAN EDITING CRAFT BREAKDOWN ({"FRAME-BY-FRAME VIDEO FORENSICS" if real else "REFERENCE-KEYFRAME FORENSICS + BLUEPRINT PRIORS"})

{("Measured directly across `" + str(dna.get("frames_analyzed", 0)) + "` sampled reference frames and optical-flow vectors (`ref_motion_forensics.py`):") if real else ("Spatial rows (backdrop / spotlight / cards / diagrams / captions) are MEASURED on `" + str(dna.get("frames_analyzed", 0)) + "` reference stills; temporal rows (Ken Burns, punch-in, whip, cut mix) are EDIT_BLUEPRINT priors because no video could be decoded.")}

| Human Editing Craft Technique | {M} Frequency | How Our v10.1 Engine Replicates It |
| :--- | :--- | :--- |
| **Blurred Archival Backdrop + Sharp Focal Card** | **`{craft["background_zoom_out_or_blurred_archival_backdrop_pct"]}%`** of shots | `BG_FAMOUS_ARCHIVE_PARALLAX` (Gaussian-blurred slow zoom-out plate + crisp drop-shadowed foreground evidence/photo card) |
| **Dark Radial Vignette + Spotlight Ring Focus** | **`{craft["spotlight_ring_and_vignette_focus_pct"]}%`** of shots | `BG_SPOTLIGHT_RING_FOCUS` (darkened periphery + animated circular/focal callout ring isolating key detail) |
| **Camera Micro-Zooms (Slow Ken Burns Push/Pull)** | **`{craft["camera_micro_zoom_ken_burns_pct"]}%`** of shots | Continuous `1.00x -> 1.06x` affine scale drift on static/slow AI plates so zero frames ever feel frozen |
| **1-Clip-2-Cut Axial Punch-In (`1.24x–1.28x`)** | **`{craft["one_clip_two_cut_punchin_detected_pct"]}%`** (`{craft["punch_in_cut_ratio_avg"]}x` avg) | `SMART_1CLIP_2CUT_PUNCHIN` synced to narrator emphasis words without spending extra AI generation credits |
| **Subtle Handheld Documentary Drift** | **`{craft["handheld_drift_pct"]}%`** of shots | `SUBTLE_HANDHELD_DOC_DRIFT` low-frequency organic camera sway (`0.5–2.5 px/frame`) |
| **Whip-Pan / Speed-Ramp & Flash/Rewind Stings** | **`{craft["whip_pan_pct"]}%`** whips · **`{craft["flash_or_rewind_sting_count"]}`** stings | `{craft["hard_cut_pct"]}%` crisp hard cuts / `{craft["dissolve_or_fade_pct"]}%` dissolves + paired `-18 dB` whoosh/sting SFX |

### Forensic Director Takeaways (Beyond Raw AI Visuals)
{craft_bullets}

---

## 4. COLOR, LUMA, SHADOW-LIFT & 35MM POLISH TELEMETRY

- **Channel LUT & Atmospheric Mask:** `{lut_name}` + `{atmo_mask}`
- **Measured Average Luma (`0–255`):** `{col["avg_luma_0_255"]}` (95th-percentile highlight ceiling: `{col["p95_highlight_luma"]}`, contrast spread: `{col["contrast_spread_p95_p05"]}`)
- **Measured 5th-Percentile Shadow Floor:** `{col["p05_shadow_lift_luma"]}` -> **Enforced Minimum Shadow Lift:** `>= {(edit_bp.get("color_and_polish") or {}).get("shadow_lift_luma", max(18, int(round(col["p05_shadow_lift_luma"]))))}` (prevents crushed `#000` muddy AI blacks)
- **Measured Saturation & Multiplier:** `{col["avg_saturation_0_255"]}/255` (`{col["saturation_mult_est"]}x` measured vs `{(edit_bp.get("color_and_polish") or {}).get("saturation", col["saturation_mult_est"])}x` filmic grade lock)
- **Organic 35mm Film Grain & Vignette:** `{col["film_grain_pct_est"]}%` high-frequency grain measured (`{(edit_bp.get("color_and_polish") or {}).get("grain_pct", 2.0)}%` applied in final FFmpeg pass) · Corner vignette `{col["corner_vignette_strength"]}`
- **Edge-Safety / White-Dot Rescue Crop:** `{flaw["edge_rescue_crop_scale"]}x` overscan crop stripping left/right edge border artifacts & Flow corner watermarks/glitches.

---

## 5. ASSIGNED `v10.1` BROADCAST MOTION TEMPLATES (`25%–35%` EDITORIAL RESTRAINT)

- **Measured Reference Graphic Presence:** `{gfx["text_or_caption_presence_pct"]}%` text/HUD presence (`{gfx["dark_slate_xray_or_diagram_pct"]}%` dark-slate technical/map frames, `{gfx["archival_polaroid_or_document_card_pct"]}%` document/polaroid cards, dominant zone: `{gfx["dominant_caption_zone"]}`)
- **Locked `v10.1` Motion-Graphics Target:** **`{gfx["v10_target_motion_graphics_pct"]}%`** (strictly inside the **`25.0%–35.0%` Editorial Restraint Band** — high authority, zero sensory fatigue!)

| # | `v10.1` Template ID | Render Mode | Palette & Audio Binding |
| :--- | :--- | :--- | :--- |
{templates_table}

---

## 6. GOOGLE FLOW FLAW -> 7-GATE CODE-RESCUE & TAIL-TRIM MATRIX

| Forensic Gate | Likely Flow AI Failure Point | Detection Trigger (`clip_flaw_inspector.py`) | Autonomous Rescue Action | Assigned `v10.1` Template |
| :--- | :--- | :--- | :--- | :--- |
{flaw_table}

---

## 7. AUDIO MIX, SILENCE TIGHTENING & MICRO-SFX SYNC PROFILE

- **Narrator WPM ({"Measured" if aud.get("has_audio_stream") else "Blueprint prior"} / Voice Slot Target):** **`{aud["vo_wpm_measured"]} WPM`** (`{aud.get("vo_wpm_target", aud["vo_wpm_measured"])} WPM` blueprint target · `{voice_slot}` · source `{aud.get("vo_wpm_source", "n/a")}`)
- **Dead-Air Silence Tightening (`faceless` lock):** Trim every VO silence gap **`> {aud["silence_gap_threshold_sec"]}s`** ({(str(aud["silence_gaps_over_threshold_count"]) + " raw gaps detected in reference; median breath pause " + str(aud["median_pause_sec"]) + "s preserved") if aud.get("has_audio_stream") else "no reference audio decoded; threshold is the Faceless lock"})
- **Sidechain Music Ducking (`{music_genre}`):** **`{aud["music_ducking_db_measured"]} dB`** {"measured under active speech" if aud.get("has_audio_stream") else "(blueprint prior, not measured)"} (locked target window: **`-18.0 to -22.0 dB`**, default `-20.0 dB` smooth sidechain release)
- **Micro-SFX Density:** **`{aud["sfx_hits_per_min"]} hits/min`** {"measured" if aud.get("has_audio_stream") else "(blueprint prior)"} (`-18.0 dB` gain-staged paper rustle, soft UI tick, sonar ping, or whip whoosh synced to template keyframes)
- **Broadcast Loudness Master:** **`-14.0 LUFS`** integrated / **`-1.0 dBTP`** true peak ({"raw reference: " + str(aud["integrated_lufs_est"]) + " LUFS RMS-proxy, peak " + str(aud["measured_true_peak_db"]) + " dBFS" if aud.get("has_audio_stream") else "no reference audio"}).

---

## 8. ANTI-SLOP CONSTITUTION & SAFE-ZONE LOCK

1. **Strict Broadcast Safe Zone:** Every badge, HUD pill, chart legend, and lower-third card MUST stay inside `top >= 44px; right >= 56px; bottom >= 72px; left >= 56px; white-space: nowrap;` (`x: 56..1864`, `y: 44..1008` verified via Playwright `getBoundingClientRect()`).
2. **Pre-Render Python Spell-Check Gate:** Zero typos, zero leaked internal prompt meta-words (`POST-EDIT`, `TELEMETRY`, `OVERLAY`, `EDIT-ONLY`, `AST_`), and zero AI-baked text allowed.
3. **Channel Signature Upgrade Deltas (`v9.0 -> v10.1`):**
{delta_bullets}

---

## LEARNED EPISODE REFINEMENTS (Auto-Updated Day-by-Day)

- `[{today}] [BASELINE_FORENSICS_v10.1]` Calibrated `{ch_id}` (`{slug}`) — basis `{dna.get("measurement_basis")}` (`{dna["duration_analyzed_sec"]}s` of video analyzed): Hook ASL `{dna["hook_asl_sec"]}s`, Body ASL `{dna["body_asl_sec"]}s`, MG quota `{gfx["v10_target_motion_graphics_pct"]}%`, shadow floor `{col["p05_shadow_lift_luma"]}`, tail-trim `{flaw["tail_trim_sec"]}s`, and locked 2+1 palette `{pal[0]}` / `{pal[1]}` / `{pal[2]}`.
"""


def extract_editing_needs_spec(dna: dict[str, Any], meta: dict[str, Any] | None = None) -> dict[str, Any]:
    """Build EDITING_NEEDS_SPEC-compatible dictionary for Auto-Plug Module 1 (on_new_channel_added.py)."""
    meta = meta or resolve_channel_metadata(dna["channel_id"], dna["workflow_type"])
    gfx = dna["graphic_overlay_profile"]
    return {
        "schema_version": "10.1",
        "channel_id": dna["channel_id"],
        "slug": dna["slug"],
        "channel_name": dna.get("channel_name") or meta["channel_name"],
        "workflow_type": dna["workflow_type"],
        "visual_dna_style_ids": dna.get("visual_dna_style_ids") or meta["ast_ids"],
        "palette_2_plus_1": dna["color_luma_profile"]["locked_brand_palette_2_plus_1"],
        "fonts": {"heading": meta["heading_font"], "body": meta["body_font"]},
        "hook_asl_sec": dna["hook_asl_sec"],
        "body_asl_sec": dna["body_asl_sec"],
        "target_motion_graphics_pct": gfx["v10_target_motion_graphics_pct"],
        "required_templates": gfx["assigned_v10_templates"],
        "silence_gap_threshold_sec": dna["audio_mix_profile"]["silence_gap_threshold_sec"],
        "tail_trim_sec": dna["flow_flaw_rescue_triggers"]["tail_trim_sec"],
    }


def analyze_reference(
    channel: str,
    ref: str = "",
    workflow: str = "",
    out_json: str | Path | None = None,
    out_skill: str | Path | None = None,
    out_needs: str | Path | None = None,
    max_sec: float = 165.0,
    enable_whisper: bool = False,
    keep_temp: bool = False,
) -> dict[str, Any]:
    """Main importable entrypoint: analyze local MP4(s), YT section, or local frames -> REF_MOTION_DNA dict."""
    meta = resolve_channel_metadata(channel, workflow=workflow)
    wf = meta["workflow_type"]
    edit_bp = meta.get("edit_blueprint") or {}
    vo_target_wpm = int(
        ((meta.get("identity") or {}).get("voice_profile") or {}).get("target_wpm")
        or (edit_bp.get("audio_design") or {}).get("vo_wpm_target")
        or (115 if wf == "slow_english" else 140)
    )

    temp_dir = Path(tempfile.mkdtemp(prefix=f"ve_forensics_{meta['slug']}_"))
    local_videos: list[Path] = []
    extra_image_files: list[Path] = []
    source_video_label = ""
    source_type = "local_mp4"
    video_title = ""

    try:
        ref_clean = (ref or "").strip()
        if ref_clean and ref_clean.lower() != "auto":
            if ref_clean.startswith(("http://", "https://")):
                dl_mp4, resolved_url, title = _download_yt_section_temp([ref_clean] + meta["candidate_yt_urls"], temp_dir, int(max_sec))
                if dl_mp4 is not None:
                    local_videos = [dl_mp4]
                    source_video_label = resolved_url
                    source_type = "yt_dlp_section_00_00_to_02_45"
                    video_title = title
            else:
                p_ref = Path(ref_clean)
                if p_ref.is_file() and p_ref.suffix.lower() in VIDEO_EXTS:
                    local_videos = [p_ref]
                    source_video_label = str(p_ref)
                    source_type = "local_mp4"
                    video_title = p_ref.stem
                elif p_ref.is_dir():
                    vids = sorted([x for x in p_ref.rglob("*") if x.is_file() and x.suffix.lower() in VIDEO_EXTS])
                    imgs = sorted([x for x in p_ref.rglob("*") if x.is_file() and x.suffix.lower() in IMAGE_EXTS])
                    extra_image_files.extend(imgs[:60])
                    if vids:
                        local_videos = vids[:3]
                        source_video_label = "; ".join(str(v) for v in local_videos)
                        source_type = "local_mp4_directory" if len(local_videos) > 1 else "local_mp4"
                        video_title = local_videos[0].stem

        # Auto-discover local MP4s for channel if none provided yet
        if not local_videos:
            for vdir in meta.get("local_video_dirs") or []:
                vp = Path(vdir)
                if vp.is_dir():
                    vids = sorted([x for x in vp.iterdir() if x.is_file() and x.suffix.lower() in VIDEO_EXTS])
                    if vids:
                        local_videos = vids[:3]
                        source_video_label = "; ".join(str(v) for v in local_videos)
                        source_type = "local_mp4_multi_episode" if len(local_videos) > 1 else "local_mp4"
                        video_title = local_videos[0].stem
                        break

        # Gather local reference frame images: REAL competitor keyframes first; our own generated renders only as last resort
        frames_scan_dirs = list(meta.get("ref_frame_dirs") or []) or list(meta.get("render_frame_dirs") or [])
        frame_source_kind = (
            "competitor_reference_keyframes" if meta.get("ref_frame_dirs") else ("visual_dna_generated_renders" if meta.get("render_frame_dirs") else "none")
        )
        for fdir in frames_scan_dirs:
            fp = Path(fdir)
            if fp.is_dir():
                for img_p in sorted(fp.iterdir()):
                    if img_p.is_file() and img_p.suffix.lower() in IMAGE_EXTS and len(extra_image_files) < 80 and "contact" not in img_p.stem.lower() and "sheet" not in img_p.stem.lower():
                        extra_image_files.append(img_p)

        # If still no local MP4 video, pull first 2m45s via yt-dlp from channel's real YouTube URL!
        if not local_videos and meta["candidate_yt_urls"]:
            dl_mp4, resolved_url, title = _download_yt_section_temp(meta["candidate_yt_urls"], temp_dir, int(max_sec))
            if dl_mp4 is not None:
                local_videos = [dl_mp4]
                source_video_label = resolved_url
                source_type = "yt_dlp_section_00_00_to_02_45"
                video_title = title

        video_runs: list[dict[str, Any]] = []
        audio_runs: list[dict[str, Any]] = []
        video_hashes: list[str] = []

        for vp in local_videos:
            v_res = _analyze_video_temporal_and_spatial(vp, max_sec=max_sec)
            if v_res.get("ok"):
                video_runs.append(v_res)
                video_hashes.append(_file_sha256_prefix(vp))
                a_res = _analyze_audio_forensics(
                    vp,
                    max_sec=max_sec,
                    workflow_type=wf,
                    target_wpm_hint=vo_target_wpm,
                    enable_whisper=enable_whisper,
                )
                audio_runs.append(a_res)

        if video_runs:
            agg = _aggregate_video_runs(video_runs)
            aud_primary = audio_runs[0]
            if len(audio_runs) > 1:
                aud_primary = dict(audio_runs[0])
                for k in ("measured_mean_db", "integrated_lufs_est", "music_ducking_db_measured", "sfx_hits_per_min", "median_pause_sec"):
                    aud_primary[k] = round(float(np.mean([float(a.get(k, 0.0)) for a in audio_runs])), 2 if k == "median_pause_sec" else 1)
                aud_primary["vo_wpm_measured"] = int(round(float(np.mean([int(a.get("vo_wpm_measured", vo_target_wpm)) for a in audio_runs]))))
                aud_primary["silence_gaps_over_threshold_count"] = int(sum(int(a.get("silence_gaps_over_threshold_count", 0)) for a in audio_runs))
        else:
            # Pure local-frames fallback when offline & zero MP4s exist (e.g. anime frame packs AST_001/002)
            source_type = "reference_keyframes_plus_blueprint" if frame_source_kind == "competitor_reference_keyframes" else ("visual_dna_renders_plus_blueprint" if frame_source_kind == "visual_dna_generated_renders" else "blueprint_only")
            source_video_label = source_video_label or (frames_scan_dirs[0] if frames_scan_dirs else "blueprint_spec")
            loaded_bgrs: list[np.ndarray] = []
            for im_p in extra_image_files[:60]:
                try:
                    with Image.open(im_p) as pil_im:
                        rgb = np.array(pil_im.convert("RGB"))
                        loaded_bgrs.append(cv2.resize(cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR), (640, 360)))
                except Exception:
                    continue
            frame_stats = _analyze_frame_craft_batch(loaded_bgrs) if loaded_bgrs else {}
            dossier = meta.get("dossier") or {}
            if not frame_stats:
                # No frames at all: neutral blueprint-prior stats, clearly flagged (never presented as measured)
                cb = edit_bp.get("color_and_polish") or {}
                frame_stats = {
                    "frames_analyzed": 0,
                    "color_luma": {
                        "avg_luma_0_255": float(dossier.get("avg_luma") or 90.0),
                        "p05_shadow_lift_luma": float(cb.get("shadow_lift_luma") or 20),
                        "p95_highlight_luma": 200.0,
                        "contrast_spread_p95_p05": 180.0,
                        "rms_contrast": 45.0,
                        "avg_saturation_0_255": float(dossier.get("avg_saturation") or 85.0),
                        "saturation_mult_est": float(cb.get("saturation") or 0.85),
                        "film_grain_pct_est": float(cb.get("grain_pct") or 2.0),
                        "corner_vignette_strength": float(cb.get("vignette_strength") or 0.12),
                        "measured_dominant_hexes": meta["palette_2_plus_1"],
                    },
                    "spatial_craft": {
                        "background_zoom_out_or_blurred_archival_backdrop_pct": 0.0,
                        "spotlight_ring_and_vignette_focus_pct": 0.0,
                        "archival_polaroid_or_document_card_pct": 0.0,
                        "dark_slate_xray_or_diagram_pct": 0.0,
                        "top_hud_pill_pct": 0.0,
                        "center_kinetic_card_pct": 0.0,
                        "lower_third_caption_pct": 0.0,
                        "text_or_caption_presence_pct": 0.0,
                        "dominant_caption_zone": "unknown_no_frames",
                        "estimated_motion_graphics_pct": 0.0,
                        "v10_target_motion_graphics_pct": 28.0,
                    },
                }
            elif frame_source_kind == "visual_dna_generated_renders" and dossier.get("avg_luma"):
                # Our own renders are not the competitor: trust the dossier's measured competitor luma/sat instead
                frame_stats["color_luma"]["avg_luma_0_255"] = float(dossier["avg_luma"])
                if dossier.get("avg_saturation"):
                    frame_stats["color_luma"]["avg_saturation_0_255"] = float(dossier["avg_saturation"])
            p_bp = edit_bp.get("pacing") or {}
            tm_bp = edit_bp.get("transitions_and_motion") or {}
            h_asl = float(p_bp.get("hook_asl_sec") or 2.8)
            b_asl = float(p_bp.get("body_asl_sec") or 3.8)
            cpm = round(60.0 / max(b_asl, 1.0), 1)
            agg = {
                "duration_analyzed_sec": 0.0,
                "hook_asl_sec": h_asl,
                "body_asl_sec": b_asl,
                "overall_asl_sec": b_asl,
                "cuts_per_min": cpm,
                "cut_rhythm_stats": {
                    "total_shots": None,
                    "total_cuts": None,
                    "hook_shots_0_30s": int(round(30.0 / max(h_asl, 1.0))),
                    "body_shots_30s_plus": None,
                    "min_shot_sec": None,
                    "max_shot_sec": float(p_bp.get("max_clip_sec") or round(b_asl * 1.3, 1)),
                    "median_shot_sec": None,
                    "cut_rhythm_std_sec": None,
                    "cut_rhythm_cv": None,
                    "hook_faster_than_body": h_asl <= b_asl,
                    "hook_to_body_ratio": round(h_asl / max(b_asl, 0.1), 2),
                },
                "temporal_craft": {
                    "camera_micro_zoom_ken_burns_pct": float(tm_bp.get("ken_burns_pct") or 0.0),
                    "handheld_drift_pct": 0.0,
                    "punch_in_cut_ratio_avg": float(p_bp.get("punch_in_crop_scale") or 1.25),
                    "one_clip_two_cut_punchin_detected_pct": 100.0 if p_bp.get("one_clip_two_cut_enabled", True) else 0.0,
                    "whip_pan_and_speed_ramp_count": 0,
                    "whip_pan_pct": float(tm_bp.get("whip_zoom_pct") or 0.0),
                    "hard_cut_pct": float(tm_bp.get("hard_cut_pct") or 70.0),
                    "dissolve_or_fade_pct": float(tm_bp.get("dissolve_pct") or 15.0),
                    "flash_or_rewind_sting_count": 0,
                },
                **frame_stats,
            }
            aud_primary = _analyze_audio_forensics(Path("__nonexistent__"), workflow_type=wf, target_wpm_hint=vo_target_wpm)
            aud_primary["measurement_basis"] = "blueprint_prior_no_audio_source"

        measured_from_video = bool(video_runs)
        vdf_frame_count = len(loaded_bgrs) if not measured_from_video else 0
        dossier_used = meta.get("dossier") or {}
        if measured_from_video:
            measurement_basis = "real_video_frame_by_frame"
            measurement_notes = [
                f"Cut cadence (Hook/Body ASL), camera craft, color/luma/grain, graphics zones and audio were MEASURED from {len(video_runs)} real video file(s) ({source_type})."
            ]
        else:
            measurement_basis = "blueprint_calibrated_plus_reference_keyframes"
            measurement_notes = [
                "NO reference video could be decoded for this channel (no local MP4 and YouTube pull unavailable: "
                + (YT_STATUS.get("reason") or "no candidate URL")
                + ").",
                f"Hook/Body ASL, cuts/min, camera moves, transition mix and audio values are BLUEPRINT-CALIBRATED targets (EDIT_BLUEPRINT.json), NOT measured from video.",
                f"Color/luma/grain/vignette and graphics-zone stats are MEASURED from {vdf_frame_count} still frames ({frame_source_kind}); cut-rhythm stats are null because stills carry no timing.",
            ]
            if frame_source_kind == "visual_dna_generated_renders":
                measurement_notes.append(
                    "WARNING: the only stills available are OUR OWN generated Visual DNA renders (no competitor keyframes); avg luma/saturation are taken from the VDF dossier's measured competitor values, but spatial-craft % are style-fidelity indicators of our renders, NOT competitor editing craft."
                )
            if dossier_used.get("competitor_asl_sec"):
                measurement_notes.append(
                    f"Competitor reference ASL from the VDF forensic dossier (earlier frame-gap study): {dossier_used['competitor_asl_sec']}s"
                    + (f" ({dossier_used['competitor_cuts_per_min']} cuts/min)" if dossier_used.get("competitor_cuts_per_min") else "")
                    + "."
                )
        t_craft = agg["temporal_craft"]
        s_craft = agg["spatial_craft"]
        c_luma = agg["color_luma"]

        assigned_templates, flaw_triggers = _select_v10_templates_and_flaw_matrix(meta, s_craft, t_craft)

        cv_txt = agg["cut_rhythm_stats"].get("cut_rhythm_cv")
        if measured_from_video:
            human_summary = [
                f"Hook pacing ({agg['hook_asl_sec']}s ASL in 0:00-0:30) vs Body pacing ({agg['body_asl_sec']}s ASL in 0:30+) delivers {agg['cuts_per_min']} cuts/min with CV={cv_txt} organic rhythm variance.",
                f"Measured camera & compositing craft: {t_craft['camera_micro_zoom_ken_burns_pct']}% of shots carry active micro-zoom/Ken Burns motion, {t_craft['handheld_drift_pct']}% carry subtle documentary drift, and {t_craft['one_clip_two_cut_punchin_detected_pct']}% use axial punch-ins (~{t_craft['punch_in_cut_ratio_avg']}x).",
                f"Layered non-AI visual depth: {s_craft['background_zoom_out_or_blurred_archival_backdrop_pct']}% blurred archival backdrop cards, {s_craft['spotlight_ring_and_vignette_focus_pct']}% radial vignette/spotlight ring focus, and {s_craft['dark_slate_xray_or_diagram_pct']}% dark-slate technical/map beats.",
                f"Filmic luma discipline: 5th-percentile shadow floor at {c_luma['p05_shadow_lift_luma']}/255 (zero crushed dead black), {c_luma['film_grain_pct_est']}% organic grain texture, and {c_luma['corner_vignette_strength']} corner vignette falloff.",
            ]
        else:
            human_summary = [
                f"Pacing is BLUEPRINT-CALIBRATED (Hook {agg['hook_asl_sec']}s / Body {agg['body_asl_sec']}s ASL); no reference video was decodable, so cut rhythm and camera-move frequencies are targets, not measurements.",
                f"Camera/transition mix comes from EDIT_BLUEPRINT: {t_craft['hard_cut_pct']}% hard cuts, {t_craft['whip_pan_pct']}% whip/zoom, {t_craft['dissolve_or_fade_pct']}% dissolves, {t_craft['camera_micro_zoom_ken_burns_pct']}% Ken Burns, punch-in {t_craft['punch_in_cut_ratio_avg']}x.",
                f"MEASURED from {vdf_frame_count} reference stills: {s_craft['background_zoom_out_or_blurred_archival_backdrop_pct']}% blurred-backdrop frames, {s_craft['spotlight_ring_and_vignette_focus_pct']}% vignette/spotlight-focus frames, {s_craft['dark_slate_xray_or_diagram_pct']}% dark-slate technical/map frames, {s_craft['archival_polaroid_or_document_card_pct']}% document/polaroid-card frames.",
                f"MEASURED filmic luma: 5th-percentile shadow floor {c_luma['p05_shadow_lift_luma']}/255, grain {c_luma['film_grain_pct_est']}%, corner vignette {c_luma['corner_vignette_strength']}.",
            ]

        dna: dict[str, Any] = {
            "schema_version": "10.1",
            "analyzed_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "channel_id": meta["channel_id"],
            "slug": meta["slug"],
            "channel_name": meta["channel_name"],
            "workflow_type": wf,
            "visual_dna_style_ids": meta["ast_ids"],
            "source_video": source_video_label,
            "source_type": source_type,
            "source_video_title": video_title,
            "source_content_hashes": video_hashes,
            "measurement_basis": measurement_basis,
            "measurement_notes": measurement_notes,
            "yt_dlp_status": dict(YT_STATUS),
            "frame_source_kind": "real_video_frames" if measured_from_video else frame_source_kind,
            "reference_competitor_asl_sec": dossier_used.get("competitor_asl_sec"),
            "reference_competitor_cuts_per_min": dossier_used.get("competitor_cuts_per_min"),
            "local_vdf_ref_frames_scanned": vdf_frame_count,
            "local_frame_dirs": meta["local_frame_dirs"],
            "duration_analyzed_sec": agg["duration_analyzed_sec"],
            "frames_analyzed": int(agg.get("frames_analyzed", 0)) + (0 if measured_from_video else 0),
            "hook_asl_sec": agg["hook_asl_sec"],
            "body_asl_sec": agg["body_asl_sec"],
            "cuts_per_min": agg["cuts_per_min"],
            "cut_rhythm_stats": agg["cut_rhythm_stats"],
            "non_ai_editing_craft": {
                "background_zoom_out_or_blurred_archival_backdrop_pct": s_craft["background_zoom_out_or_blurred_archival_backdrop_pct"],
                "spotlight_ring_and_vignette_focus_pct": s_craft["spotlight_ring_and_vignette_focus_pct"],
                "camera_micro_zoom_ken_burns_pct": t_craft["camera_micro_zoom_ken_burns_pct"],
                "punch_in_cut_ratio_avg": t_craft["punch_in_cut_ratio_avg"],
                "one_clip_two_cut_punchin_detected_pct": t_craft["one_clip_two_cut_punchin_detected_pct"],
                "handheld_drift_pct": t_craft["handheld_drift_pct"],
                "whip_pan_and_speed_ramp_count": t_craft["whip_pan_and_speed_ramp_count"],
                "whip_pan_pct": t_craft["whip_pan_pct"],
                "hard_cut_pct": t_craft["hard_cut_pct"],
                "dissolve_or_fade_pct": t_craft["dissolve_or_fade_pct"],
                "flash_or_rewind_sting_count": t_craft["flash_or_rewind_sting_count"],
                "human_craft_summary": human_summary,
            },
            "color_luma_profile": {
                **c_luma,
                "locked_brand_palette_2_plus_1": meta["palette_2_plus_1"],
            },
            "graphic_overlay_profile": {
                "text_or_caption_presence_pct": s_craft["text_or_caption_presence_pct"],
                "dominant_caption_zone": s_craft["dominant_caption_zone"],
                "top_hud_pill_pct": s_craft["top_hud_pill_pct"],
                "center_kinetic_card_pct": s_craft["center_kinetic_card_pct"],
                "lower_third_caption_pct": s_craft["lower_third_caption_pct"],
                "kinetic_typography_avg_hold_sec": round(min(4.8, max(1.6, agg["body_asl_sec"] * 0.78)), 2),
                "archival_polaroid_or_document_card_pct": s_craft["archival_polaroid_or_document_card_pct"],
                "dark_slate_xray_or_diagram_pct": s_craft["dark_slate_xray_or_diagram_pct"],
                "estimated_motion_graphics_pct": s_craft["estimated_motion_graphics_pct"],
                "v10_target_motion_graphics_pct": s_craft["v10_target_motion_graphics_pct"],
                "assigned_v10_templates": assigned_templates,
            },
            "audio_mix_profile": aud_primary,
            "flow_flaw_rescue_triggers": flaw_triggers,
        }

        if out_json:
            out_j = Path(out_json)
            out_j.parent.mkdir(parents=True, exist_ok=True)
            out_j.write_text(json.dumps(dna, indent=2, ensure_ascii=False), encoding="utf-8")

        if out_needs:
            out_n = Path(out_needs)
            out_n.parent.mkdir(parents=True, exist_ok=True)
            needs = extract_editing_needs_spec(dna, meta)
            out_n.write_text(json.dumps(needs, indent=2, ensure_ascii=False), encoding="utf-8")

        if out_skill:
            out_s = Path(out_skill)
            out_s.parent.mkdir(parents=True, exist_ok=True)
            md = generate_edit_skill_markdown(dna, meta)
            # Preserve LEARNED bullets already appended by post_edit_self_learner.py (never wipe day-by-day memory)
            marker = "## LEARNED EPISODE REFINEMENTS (Auto-Updated Day-by-Day)"
            if out_s.is_file():
                try:
                    old = out_s.read_text(encoding="utf-8")
                    if marker in old:
                        old_bullets = [ln for ln in old.split(marker, 1)[1].splitlines() if ln.strip().startswith("- ") and "[BASELINE_FORENSICS_v10.1]" not in ln]
                        if old_bullets:
                            md = md.rstrip("\n") + "\n" + "\n".join(old_bullets) + "\n"
                except Exception:
                    pass
            out_s.write_text(md, encoding="utf-8")

        return dna
    finally:
        if not keep_temp and temp_dir.exists():
            shutil.rmtree(temp_dir, ignore_errors=True)


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="ref_motion_forensics.py",
        description="Video Editor OS v10.1 — Frame-by-Frame Human Editing Craft & Motion Forensics Profiler.",
    )
    p.add_argument("--channel", required=True, help="Channel ID or slug (e.g., CH_001, the_opening, born_in_lore)")
    p.add_argument(
        "--ref",
        default="auto",
        help="Local MP4 file, folder of MP4s/frames, YouTube watch/channel URL, or 'auto'",
    )
    p.add_argument("--out-json", default="", help="Output path for REF_MOTION_DNA_<CH>.json")
    p.add_argument("--out-skill", default="", help="Output path for <CH_ID>_<slug>_EDIT_SKILL.md")
    p.add_argument("--out-needs", default="", help="Optional output path for EDITING_NEEDS_SPEC.json (Auto-Plug hook)")
    p.add_argument("--workflow", default="", choices=["", "faceless", "slow_english"], help="Optional workflow isolation override")
    p.add_argument("--max-sec", type=float, default=165.0, help="Max duration (sec) per video to analyze (default: 165s / 2m45s)")
    p.add_argument("--whisper", action="store_true", help="Force faster-whisper transcription WPM check on first 75s")
    p.add_argument("--keep-temp", action="store_true", help="Keep temporary yt-dlp section cache for debugging")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_arg_parser().parse_args(argv)
    dna = analyze_reference(
        channel=args.channel,
        ref=args.ref,
        workflow=args.workflow,
        out_json=args.out_json or None,
        out_skill=args.out_skill or None,
        out_needs=args.out_needs or None,
        max_sec=args.max_sec,
        enable_whisper=args.whisper,
        keep_temp=args.keep_temp,
    )
    summary = {
        "ok": True,
        "channel_id": dna["channel_id"],
        "slug": dna["slug"],
        "workflow_type": dna["workflow_type"],
        "source_type": dna["source_type"],
        "source_video": dna["source_video"],
        "duration_analyzed_sec": dna["duration_analyzed_sec"],
        "hook_asl_sec": dna["hook_asl_sec"],
        "body_asl_sec": dna["body_asl_sec"],
        "cuts_per_min": dna["cuts_per_min"],
        "target_mg_pct": dna["graphic_overlay_profile"]["v10_target_motion_graphics_pct"],
        "out_json": str(args.out_json) if args.out_json else "",
        "out_skill": str(args.out_skill) if args.out_skill else "",
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
