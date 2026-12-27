#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Video Editor OS v10.1 — 7-Gate AI Clip Flaw Inspector & Autonomous Code-Rescue Director.

Scans AI clips (SC_001..SC_N MP4/MOV/PNG/JPG) + narration/Whisper transcript against 7 Forensic Gates:
  (G1) Distorted mechanics/engines/gears/anatomy risk (high edge-chaos / morph instability + technical keywords)
  (G2) Gibberish AI text / baked borders / 4-grid split (UNEXPECTED_4GRID / border bars / pseudo-text stroke bands)
  (G3) Google Flow Low-Priority tail collapse (-1.0s..-1.8s frame melt / salt-pepper white-dot spike in final second)
  (G4) Visual monotony (pHash duplicate <=5 / near-duplicate streak <=10 across consecutive scenes / frozen clip)
  (G5) Exposure blowout (WHITE_WASH luma > 235) or crushed black (SOLID_BLACK luma < 10)
  (G6) Narrative-Process Mismatch (script explains HOW an engine, organ, hull, pressure hull, route, or decay works/fails while clip is static/generic)
  (G7) Missing clip slot (SC_XXX absent -> zero cascade shift, instant auto-rescue!)

STRICT WORKFLOW ISOLATION:
  --workflow faceless     -> Outputs EDIT_DIRECTOR_PLAN.json assigning KEEP_CLEAN | TAIL_TRIM_2CUT (1.0x + 1.26x, -1.1s)
                             | RESCUE_WITH_CODE | ENHANCE_WITH_OVERLAY, strictly enforcing 25%-35% Motion Graphics balance!
  --workflow slow_english -> NEVER replaces family character dialogue scenes with faceless mechanical X-rays!
                             Disables RESCUE_WITH_CODE on dialogue clips and preserves 0.15s dialogue safety buffer.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import cv2
import numpy as np
from PIL import Image, ImageDraw

SCRIPT_DIR = Path(__file__).resolve().parent
STUDIO_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import channel_registry as reg  # noqa: E402
import clip_inspector as v9_ci  # noqa: E402
import media_tools as mt  # noqa: E402

CATALOG_V10_PATH = STUDIO_ROOT / "motion_templates_v10" / "CATALOG_40_TEMPLATES.json"
RESCUE_DB_PATH = STUDIO_ROOT / "memory" / "RESCUE_PATTERNS_DB.json"
NICHE_STUDIO_NICHES = Path(r"D:\Niche_Factory_Studio\niches")

VIDEO_EXTS = {".mp4", ".mov", ".mkv", ".webm", ".avi", ".m4v"}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}

SLOW_ENGLISH_KEYS = {
    "robert", "jack", "carter", "andrew", "tony_baby",
    "miller_baby", "miller_gvb", "passion", "anna", "husky",
}

CHANNEL_ID_TO_SLUG = {
    "CH_001": "the_opening",
    "CH_002": "born_in_lore",
    "CH_003": "forgotten_fleet",
    "CH_004": "beyond_the_blue",
    "CH_005": "fatally_curious",
    "CH_009": "grim_history_2d",
    "CH_010": "lost_motors_archive",
    "CH_011": "imaginary_survival_pov",
    "CH_012": "iron_chronicle_3d",
    "CH_014": "pov_science_explores",
    "AST_001": "three_brothers_anime",
    "AST_002": "salman_farsi_anime",
    "AST_003": "unreal_dark3d_aviation",
}

G1_MECH_BIO_KEYWORDS = {
    "engine", "piston", "cylinder", "valve", "camshaft", "crankshaft", "combustion",
    "gear", "gearbox", "transmission", "torque", "clutch", "differential", "turbine",
    "rotor", "carburetor", "hydraulic", "organ", "heart", "brain", "lung", "artery",
    "vascular", "blood", "neuron", "neural", "synapse", "anatomy", "skeleton", "cell",
    "boiler", "propeller", "turret", "suspension", "drivetrain",
}

G6_PROCESS_TRIGGERS = (
    "how the", "how a", "inside the", "within the", "works by", "fails when",
    "failure", "cross-section", "cutaway", "mechanism", "pressure", "crush depth",
    "hydrostatic", "stress", "fracture", "implosion", "hull", "bulkhead", "route",
    "trajectory", "crossed the", "voyage", "convoy", "survivor", "declined",
    "only", "remaining", "registered", "extinct", "inflation", "cost", "repair bill",
    "piston", "stroke", "exhaust", "ignition", "oxygen", "blood flow", "signal",
    "nervous system", "hypoxia", "gear", "torque",
)

BANNED_META_WORDS = {
    "POST-EDIT", "POST_EDIT", "TELEMETRY", "OVERLAY", "EDIT-ONLY", "EDIT_ONLY",
}

FALLBACK_V10_TEMPLATES: dict[str, dict[str, Any]] = {
    "CODE_ENGINE_WORKFLOW_SVG": {"family": "F2_MECHANICAL_SCIENCE_RESCUE", "mode": "full_rescue", "sfx_cue": "mechanical_ratchet_tick.wav", "gain_db": -18.0},
    "CODE_XRAY_CROSS_SECTION": {"family": "F2_MECHANICAL_SCIENCE_RESCUE", "mode": "full_rescue", "sfx_cue": "diagnostic_sonar_ping.wav", "gain_db": -18.0},
    "CODE_PRESSURE_STRESS_SIM": {"family": "F2_MECHANICAL_SCIENCE_RESCUE", "mode": "full_rescue", "sfx_cue": "sonar_ping_soft.wav", "gain_db": -18.0},
    "CODE_BIO_ANATOMY_PULSE": {"family": "F2_MECHANICAL_SCIENCE_RESCUE", "mode": "full_rescue", "sfx_cue": "sonar_ping_soft.wav", "gain_db": -18.0},
    "CODE_GEAR_TRANSMISSION_RIG": {"family": "F2_MECHANICAL_SCIENCE_RESCUE", "mode": "full_rescue", "sfx_cue": "mechanical_ratchet_tick.wav", "gain_db": -18.0},
    "CODE_3D_WIREFRAME_TURNTABLE": {"family": "F2_MECHANICAL_SCIENCE_RESCUE", "mode": "full_rescue", "sfx_cue": "hud_open_click.wav", "gain_db": -18.0},
    "BG_SPOTLIGHT_RING_FOCUS": {"family": "F1_ARCHIVAL_BACKGROUND", "mode": "overlay", "sfx_cue": "hud_open_click.wav", "gain_db": -18.0},
    "BG_FAMOUS_ARCHIVE_PARALLAX": {"family": "F1_ARCHIVAL_BACKGROUND", "mode": "overlay", "sfx_cue": "paper_slide.wav", "gain_db": -18.0},
    "ARCHIVAL_POLAROID_SLAM": {"family": "F1_ARCHIVAL_BACKGROUND", "mode": "overlay", "sfx_cue": "paper_slide.wav", "gain_db": -18.0},
    "HIGHLIGHTED_RESEARCH_PDF": {"family": "F5_EDITORIAL_TYPOGRAPHY", "mode": "full_rescue", "sfx_cue": "marker_swipe.wav", "gain_db": -18.0},
    "VOX_TACTICAL_MAP_ROUTE": {"family": "F3_MAPS_GEOPOLITICAL", "mode": "overlay", "sfx_cue": "hud_open_click.wav", "gain_db": -18.0},
    "TRANSATLANTIC_EXPORT_ARC": {"family": "F3_MAPS_GEOPOLITICAL", "mode": "overlay", "sfx_cue": "soft_whoosh_in.wav", "gain_db": -18.0},
    "NAUTICAL_SONAR_RADAR_SWEEP": {"family": "F3_MAPS_GEOPOLITICAL", "mode": "overlay", "sfx_cue": "sonar_ping_soft.wav", "gain_db": -18.0},
    "VERTICAL_DEPTH_ALTITUDE_RAIL": {"family": "F3_MAPS_GEOPOLITICAL", "mode": "overlay", "sfx_cue": "sonar_ping_soft.wav", "gain_db": -18.0},
    "SURVIVOR_DECAY_CURVE": {"family": "F4_DATA_FINANCIAL_PROOF", "mode": "overlay", "sfx_cue": "soft_whoosh_in.wav", "gain_db": -18.0},
    "ODOMETER_COST_TICKER": {"family": "F4_DATA_FINANCIAL_PROOF", "mode": "overlay", "sfx_cue": "tick_subtle.wav", "gain_db": -18.0},
    "DUAL_SPEC_COMPARISON_BARS": {"family": "F4_DATA_FINANCIAL_PROOF", "mode": "overlay", "sfx_cue": "soft_whoosh_in.wav", "gain_db": -18.0},
    "COUNTDOWN_PROBABILITY_GAUGE": {"family": "F4_DATA_FINANCIAL_PROOF", "mode": "overlay", "sfx_cue": "tick_subtle.wav", "gain_db": -18.0},
    "TIMELINE_ERA_SCRUBBER": {"family": "F4_DATA_FINANCIAL_PROOF", "mode": "overlay", "sfx_cue": "tick_subtle.wav", "gain_db": -18.0},
    "FLOATING_SCRIM_KINETIC_QUOTE": {"family": "F5_EDITORIAL_TYPOGRAPHY", "mode": "overlay", "sfx_cue": "soft_whoosh_in.wav", "gain_db": -18.0},
    "SAFE_ZONE_PILL_HUD": {"family": "F8_PERSISTENT_HUDS", "mode": "overlay", "sfx_cue": "hud_open_click.wav", "gain_db": -18.0},
    "CRISP_SVG_COMIC_BUBBLE": {"family": "F7_2D_LORE_OVERLAYS", "mode": "overlay", "sfx_cue": "pop.wav", "gain_db": -18.0},
    "CHARACTER_STAT_CARD_SLIDE": {"family": "F7_2D_LORE_OVERLAYS", "mode": "overlay", "sfx_cue": "soft_whoosh_in.wav", "gain_db": -18.0},
    "ANIME_CINEMATIC_SUBTITLE_BAR": {"family": "F8_PERSISTENT_HUDS", "mode": "overlay", "sfx_cue": "soft_whoosh_in.wav", "gain_db": -18.0},
}


class WorkflowIsolationError(ValueError):
    """Raised when a Faceless operation attempts to mutate or mix with a Slow English channel."""


def resolve_channel_and_workflow(
    channel_key: str,
    requested_workflow: str | None = None,
    allow_override: bool = False,
) -> tuple[str, str, dict[str, Any]]:
    raw_key = (channel_key or "lost_motors_archive").strip()
    slug = CHANNEL_ID_TO_SLUG.get(raw_key.upper(), raw_key.lower())
    channels = reg.load_all_channels()
    ch_meta = channels.get(slug, {})
    detected_niche = str(ch_meta.get("niche") or ("slow_english" if slug in SLOW_ENGLISH_KEYS else "faceless")).lower()

    wf = (requested_workflow or detected_niche).strip().lower()
    if wf not in ("faceless", "slow_english"):
        raise ValueError(f"Unsupported workflow '{wf}'. Expected 'faceless' or 'slow_english'.")

    if not allow_override:
        if detected_niche == "slow_english" and wf == "faceless":
            raise WorkflowIsolationError(
                f"STRICT WORKFLOW ISOLATION BLOCK: Channel '{slug}' belongs to 'slow_english' "
                f"and CANNOT run in 'faceless' Code-Rescue mode!"
            )
        if slug in CHANNEL_ID_TO_SLUG.values() and wf == "slow_english":
            raise WorkflowIsolationError(
                f"STRICT WORKFLOW ISOLATION BLOCK: Faceless channel '{slug}' CANNOT run in 'slow_english' mode!"
            )
    return slug, wf, ch_meta


def load_v10_catalog() -> dict[str, dict[str, Any]]:
    out = {k: dict(v, template_id=k) for k, v in FALLBACK_V10_TEMPLATES.items()}
    if CATALOG_V10_PATH.is_file():
        try:
            raw = json.loads(CATALOG_V10_PATH.read_text(encoding="utf-8"))
            by_id = raw.get("templates_by_id")
            if isinstance(by_id, dict):
                for tid, item in by_id.items():
                    if isinstance(item, dict):
                        out[tid] = item
            elif isinstance(raw.get("templates"), list):
                for item in raw["templates"]:
                    if isinstance(item, dict) and item.get("template_id"):
                        out[str(item["template_id"])] = item
            elif isinstance(raw.get("templates"), dict):
                for tid, item in raw["templates"].items():
                    if isinstance(item, dict):
                        out[tid] = dict(item, template_id=tid)
        except Exception:
            pass
    return out


def load_rescue_patterns_db() -> dict[str, Any]:
    if RESCUE_DB_PATH.is_file():
        try:
            return json.loads(RESCUE_DB_PATH.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"domain_rescue_matrix": {}, "gate_to_default_action": {}}


def load_channel_pacing(slug: str, ch_meta: dict[str, Any]) -> dict[str, Any]:
    bp_path = NICHE_STUDIO_NICHES / slug / "EDIT_BLUEPRINT.json"
    pacing = {
        "hook_asl_sec": 2.8,
        "body_asl_sec": float(ch_meta.get("target_clip_seconds") or 3.6),
        "flow_tail_trim_sec": 1.1,
        "punch_in_crop_scale": 1.26,
        "rescue_crop_scale": 1.05,
        "target_mg_pct": 30.0,
    }
    if bp_path.is_file():
        try:
            bp = json.loads(bp_path.read_text(encoding="utf-8"))
            p = bp.get("pacing") or {}
            pacing["hook_asl_sec"] = float(p.get("hook_asl_sec") or pacing["hook_asl_sec"])
            pacing["body_asl_sec"] = float(p.get("body_asl_sec") or pacing["body_asl_sec"])
            pacing["flow_tail_trim_sec"] = float(p.get("flow_tail_trim_sec") or 1.1)
            pacing["punch_in_crop_scale"] = float(p.get("punch_in_crop_scale") or 1.26)
        except Exception:
            pass
    return pacing


def _pil_to_bgr(img: Image.Image) -> np.ndarray:
    rgb = np.array(img.convert("RGB"), dtype=np.uint8)
    return cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)


def _extract_probe_frames(media_path: Path, duration: float, is_still: bool, ffmpeg: str) -> dict[str, Image.Image]:
    """Extract Start (15%), Mid (50%), Pre-Tail (-1.45s), and Tail (-0.20s) frames at 480x270 for fast forensic scan."""
    if is_still:
        with Image.open(media_path) as im:
            base = im.convert("RGB").resize((480, 270), Image.Resampling.BILINEAR)
        return {"start": base, "mid": base, "pre_tail": base, "tail": base}

    dur = max(0.4, float(duration))
    pts = {
        "start": min(0.25, dur * 0.15),
        "mid": dur * 0.50,
        "pre_tail": max(0.25, dur - 1.45) if dur >= 2.2 else dur * 0.65,
        "tail": max(0.30, dur - 0.20),
    }
    frames: dict[str, Image.Image] = {}
    tmp_dir = Path(tempfile.mkdtemp(prefix="ve_flaw_"))
    try:
        for key, ts in pts.items():
            out_jpg = tmp_dir / f"{key}.jpg"
            mt.run_proc([
                ffmpeg, "-y", "-ss", f"{ts:.3f}", "-i", str(media_path),
                "-frames:v", "1",
                "-vf", "scale=480:270:force_original_aspect_ratio=decrease,pad=480:270:(ow-iw)/2:(oh-ih)/2",
                "-q:v", "3", str(out_jpg),
            ], timeout=20)
            if out_jpg.is_file():
                with Image.open(out_jpg) as im:
                    frames[key] = im.convert("RGB").copy()
        if not frames:
            blank = Image.new("RGB", (480, 270), (0, 0, 0))
            return {"start": blank, "mid": blank, "pre_tail": blank, "tail": blank}
        fallback = next(iter(frames.values()))
        for k in ("start", "mid", "pre_tail", "tail"):
            frames.setdefault(k, fallback)
        return frames
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def _detect_baked_borders(gray: np.ndarray) -> bool:
    """Detect unintended dark/white baked letterbox or pillarbox bars (>= 8% frame thickness)."""
    h, w = gray.shape
    band_h = max(6, int(h * 0.08))
    band_w = max(8, int(w * 0.08))
    top, bot = gray[:band_h, :], gray[h - band_h :, :]
    left, right = gray[:, :band_w], gray[:, w - band_w :]
    center = gray[band_h : h - band_h, band_w : w - band_w]
    c_mean = float(np.mean(center))
    if 28.0 <= c_mean <= 215.0:
        if (np.std(top) < 4.5 and np.std(bot) < 4.5) and (
            (np.mean(top) < 14 and np.mean(bot) < 14) or (np.mean(top) > 242 and np.mean(bot) > 242)
        ):
            return True
        if (np.std(left) < 4.5 and np.std(right) < 4.5) and (
            (np.mean(left) < 14 and np.mean(right) < 14) or (np.mean(left) > 242 and np.mean(right) > 242)
        ):
            return True
    return False


def _detect_4grid_crossbar_480p(gray: np.ndarray) -> bool:
    """High-resolution 480x270 check for thin 2x2 4-grid split-frame crossbars (white or black center dividers)."""
    h, w = gray.shape
    mx, my = w // 2, h // 2
    v_strip = gray[:, max(0, mx - 2) : min(w, mx + 3)]
    h_strip = gray[max(0, my - 2) : min(h, my + 3), :]
    adj_v = gray[:, min(w - 1, mx + 12)]
    adj_h = gray[min(h - 1, my + 12), :]
    # White divider check
    v_max = np.max(v_strip, axis=1)
    h_max = np.max(h_strip, axis=0)
    if float(np.mean(v_max)) >= 230.0 and float(np.mean(h_max)) >= 230.0:
        if float(np.mean(v_max) - np.mean(adj_v)) >= 35.0 and float(np.mean(h_max) - np.mean(adj_h)) >= 35.0:
            return True
    # Black divider check
    v_min = np.min(v_strip, axis=1)
    h_min = np.min(h_strip, axis=0)
    if float(np.mean(v_min)) <= 24.0 and float(np.mean(h_min)) <= 24.0:
        if float(np.mean(adj_v) - np.mean(v_min)) >= 35.0 and float(np.mean(adj_h) - np.mean(h_min)) >= 35.0:
            return True
    return False


def _detect_gibberish_text_strokes(gray: np.ndarray) -> float:
    """Heuristic morphological stroke-cluster detector for baked AI gibberish pseudo-text."""
    h, w = gray.shape
    roi = gray[int(h * 0.08) : int(h * 0.92), int(w * 0.08) : int(w * 0.92)]
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (9, 3))
    blackhat = cv2.morphologyEx(roi, cv2.MORPH_BLACKHAT, kernel)
    tophat = cv2.morphologyEx(roi, cv2.MORPH_TOPHAT, kernel)
    comb = np.maximum(blackhat, tophat)
    _, bw = cv2.threshold(comb, 58, 255, cv2.THRESH_BINARY)
    bw = cv2.morphologyEx(bw, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_RECT, (5, 2)))
    num_labels, _, stats, _ = cv2.connectedComponentsWithStats(bw, connectivity=8)
    glyph_boxes = 0
    for i in range(1, num_labels):
        cw, ch, area = int(stats[i, cv2.CC_STAT_WIDTH]), int(stats[i, cv2.CC_STAT_HEIGHT]), int(stats[i, cv2.CC_STAT_AREA])
        if 8 <= cw <= 140 and 7 <= ch <= 38 and cw >= ch * 0.8 and area >= 35:
            glyph_boxes += 1
    return round(min(1.0, glyph_boxes / 26.0), 3)


def _measure_edge_chaos(start_gray: np.ndarray, mid_gray: np.ndarray) -> float:
    """Measure high-frequency Laplacian chaos + local gradient warp instability."""
    lap_mid = float(cv2.Laplacian(mid_gray, cv2.CV_64F).var())
    gx = cv2.Sobel(mid_gray, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(mid_gray, cv2.CV_32F, 0, 1, ksize=3)
    mag = np.sqrt(gx * gx + gy * gy)
    high_edge_pct = float(np.mean(mag > 95.0))
    frame_warp = float(np.mean(np.abs(mid_gray.astype(np.float32) - start_gray.astype(np.float32))))
    score = (min(1.0, lap_mid / 2400.0) * 0.45) + (min(1.0, high_edge_pct / 0.28) * 0.35) + (min(1.0, frame_warp / 55.0) * 0.20)
    return round(score, 3)


def _detect_flow_tail_collapse(mid_gray: np.ndarray, pre_tail_gray: np.ndarray, tail_gray: np.ndarray, is_still: bool, dur: float) -> dict[str, Any]:
    """Detect Google Flow Low-Priority final -1.0s..-1.8s salt-and-pepper white-dot spike or frame melt."""
    if is_still or dur < 2.0:
        return {"collapsed": False, "white_dot_ratio": 0.0, "tail_melt_delta": 0.0}

    med_tail = cv2.medianBlur(tail_gray, 3)
    med_mid = cv2.medianBlur(mid_gray, 3)
    tail_spikes = float(np.mean((tail_gray >= 236) & ((tail_gray.astype(np.int16) - med_tail.astype(np.int16)) >= 38)))
    mid_spikes = float(np.mean((mid_gray >= 236) & ((mid_gray.astype(np.int16) - med_mid.astype(np.int16)) >= 38)))

    pre_to_tail_diff = float(np.mean(np.abs(tail_gray.astype(np.float32) - pre_tail_gray.astype(np.float32))))
    mid_to_pre_diff = max(1.0, float(np.mean(np.abs(pre_tail_gray.astype(np.float32) - mid_gray.astype(np.float32)))))
    melt_jump = pre_to_tail_diff / mid_to_pre_diff

    collapsed = bool(
        (tail_spikes >= 0.0035 and tail_spikes >= max(0.002, mid_spikes * 2.4))
        or (pre_to_tail_diff >= 42.0 and melt_jump >= 2.6)
    )
    return {
        "collapsed": collapsed,
        "white_dot_ratio": round(tail_spikes, 5),
        "tail_melt_delta": round(pre_to_tail_diff, 2),
    }


def _best_domain(line_text: str, channel_slug: str, rescue_db: dict[str, Any]) -> tuple[str, int]:
    """Return (best_domain, keyword_hits) for narration against RESCUE_PATTERNS_DB domain keywords."""
    low = (line_text or "").lower()
    words = set(re.findall(r"[a-z0-9_]+", low))
    domain_order = [
        ("biology_anatomy_science", {"pov_science_explores"}),
        ("automotive_mechanics", {"lost_motors_archive"}),
        ("transmission_gears", {"lost_motors_archive"}),
        ("pressure_hull_structural", {"beyond_the_blue", "forgotten_fleet", "fatally_curious", "iron_chronicle_3d"}),
        ("maps_routes_geopolitics", {"forgotten_fleet", "iron_chronicle_3d", "unreal_dark3d_aviation", "fatally_curious", "imaginary_survival_pov"}),
        ("data_survivor_financial", {"lost_motors_archive", "the_opening", "born_in_lore"}),
        ("archival_editorial_general", set()),
    ]
    matrix = rescue_db.get("domain_rescue_matrix") or {}
    best_domain, best_hits = "archival_editorial_general", 0
    for dom_key, pref_channels in domain_order:
        kws = {str(k).lower() for k in ((matrix.get(dom_key) or {}).get("keywords") or [])}
        hits = sum(1 for kw in kws if (kw in words or (len(kw) >= 5 and kw in low)))
        if channel_slug in pref_channels and hits > 0:
            hits += 2
        if hits > best_hits:
            best_hits, best_domain = hits, dom_key
    return best_domain, best_hits


def _classify_domain_and_template(
    line_text: str,
    channel_slug: str,
    mode_needed: str,
    rescue_db: dict[str, Any],
    catalog: dict[str, dict[str, Any]],
    gate_triggers: list[str],
) -> tuple[str, str, float]:
    """Select the highest-weighted broadcast template from CATALOG_40_TEMPLATES & RESCUE_PATTERNS_DB."""
    low = (line_text or "").lower()
    words = set(re.findall(r"[a-z0-9_]+", low))

    domain_order = [
        ("biology_anatomy_science", {"pov_science_explores"}),
        ("automotive_mechanics", {"lost_motors_archive"}),
        ("transmission_gears", {"lost_motors_archive"}),
        ("pressure_hull_structural", {"beyond_the_blue", "forgotten_fleet", "fatally_curious", "iron_chronicle_3d"}),
        ("maps_routes_geopolitics", {"forgotten_fleet", "iron_chronicle_3d", "unreal_dark3d_aviation", "fatally_curious", "imaginary_survival_pov"}),
        ("data_survivor_financial", {"lost_motors_archive", "the_opening", "born_in_lore"}),
        ("archival_editorial_general", set()),
    ]

    matrix = rescue_db.get("domain_rescue_matrix") or {}
    best_domain, best_hits = _best_domain(line_text, channel_slug, rescue_db)

    if best_hits == 0:
        # NO narration keyword match -> NEVER force the channel's mechanical default onto unrelated narration.
        # Use generic archival/editorial templates (archive card, research PDF, quote) instead.
        best_domain = "archival_editorial_general"
        if channel_slug in ("three_brothers_anime", "salman_farsi_anime") and mode_needed == "overlay":
            if "ANIME_CINEMATIC_SUBTITLE_BAR" in catalog:
                return "ANIME_CINEMATIC_SUBTITLE_BAR", "soft_whoosh_in.wav", -18.0

    dom_spec = matrix.get(best_domain) or {}
    bucket_key = "full_rescue_templates" if mode_needed == "full_rescue" else "overlay_templates"
    candidates = list(dom_spec.get(bucket_key) or [])
    candidates.sort(key=lambda x: float(x.get("weight", 0.5)), reverse=True)

    for cand in candidates:
        tid = str(cand.get("template_id") or "")
        if tid in catalog:
            cat_item = catalog[tid]
            sfx_raw = cat_item.get("sfx_cue")
            if isinstance(sfx_raw, dict):
                sfx_wav = str(sfx_raw.get("wav_file") or cand.get("sfx_cue") or "hud_open_click.wav")
                gain_db = float(sfx_raw.get("gain_db", -18.0))
            else:
                sfx_wav = str(sfx_raw or cand.get("sfx_cue") or "hud_open_click.wav")
                gain_db = float(cat_item.get("gain_db", -18.0))
            return tid, sfx_wav, gain_db

    fallback_tid = "CODE_XRAY_CROSS_SECTION" if mode_needed == "full_rescue" else "BG_SPOTLIGHT_RING_FOCUS"
    return fallback_tid, "diagnostic_sonar_ping.wav" if mode_needed == "full_rescue" else "hud_open_click.wav", -18.0


def _sanitize_screen_text(text: str, max_words: int = 7) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9\s\-\.%:/$£°]", " ", str(text or "")).strip()
    tokens = [t for t in cleaned.split() if t.upper() not in BANNED_META_WORDS]
    return " ".join(tokens[:max_words]).strip() or "ARCHIVE ANALYSIS"


def _build_template_payload(template_id: str, line_text: str, scene_id: str, channel_slug: str) -> dict[str, Any]:
    """Generate clean, spell-safe, domain-accurate parameters for the selected v10 template."""
    clean_line = re.sub(r"\s+", " ", str(line_text or "")).strip()
    nums = re.findall(r"(?:[$£]?\d[\d,\.]*\s*(?:%|mph|km|m|ft|psi|bar|rpm|hp|years?|miles?)?)", clean_line, re.IGNORECASE)
    primary_metric = nums[0].strip() if nums else "STAGE 01"
    headline = _sanitize_screen_text(clean_line, max_words=5).upper()
    subline = _sanitize_screen_text(clean_line, max_words=10)

    payload: dict[str, Any] = {
        "title": headline,
        "subtitle": subline,
        "badge": f"SCENE {scene_id}",
        "primary_value": primary_metric,
        "channel_slug": channel_slug,
    }
    if template_id == "CODE_ENGINE_WORKFLOW_SVG":
        payload.update({
            "title": "FOUR-STROKE ENGINE CYCLE",
            "subtitle": subline[:58],
            "rpm_label": primary_metric if "rpm" in primary_metric.lower() else "4,200 RPM",
            "callouts": ["INTAKE VALVE SEAL", "COMBUSTION CHAMBER", "PISTON RING LOAD", "EXHAUST PORT FLOW"],
            "fault_label": "THERMAL SEAL BREAKDOWN",
        })
    elif template_id == "CODE_BIO_ANATOMY_PULSE":
        payload.update({
            "title": "BIOLOGICAL SIGNAL PATHWAY",
            "subtitle": subline[:58],
            "bpm_label": primary_metric if any(c.isdigit() for c in primary_metric) else "72 BPM",
            "callouts": ["VASCULAR INFLOW", "OXYGEN EXCHANGE", "NEURAL IMPULSE", "CELLULAR RESPONSE"],
        })
    elif template_id == "CODE_PRESSURE_STRESS_SIM":
        payload.update({
            "title": "HYDROSTATIC HULL STRESS",
            "subtitle": subline[:58],
            "pressure_value": primary_metric if any(c.isdigit() for c in primary_metric) else "380 BAR",
            "callouts": ["OUTER SHELL LOAD", "BULKHEAD COMPRESSION", "CRITICAL YIELD THRESHOLD"],
        })
    elif template_id == "CODE_XRAY_CROSS_SECTION":
        payload.update({
            "title": "INTERNAL STRUCTURAL CUTAWAY",
            "subtitle": subline[:58],
            "callouts": ["PRIMARY HOUSING", "INTERNAL FLOW PATH", "FRACTURE ORIGIN"],
        })
    elif template_id == "CODE_GEAR_TRANSMISSION_RIG":
        payload.update({
            "title": "TORQUE TRANSMISSION RIG",
            "subtitle": subline[:58],
            "callouts": ["DRIVE PINION", "LOAD TRANSFER GEAR", "SHEAR STRESS POINT"],
        })
    elif template_id == "VOX_TACTICAL_MAP_ROUTE":
        payload.update({
            "title": "TACTICAL ROUTE PROJECTION",
            "subtitle": subline[:58],
            "origin": "SECTOR ALPHA",
            "destination": "TARGET ZONE",
            "distance_label": primary_metric if any(c.isdigit() for c in primary_metric) else "1,420 KM",
        })
    elif template_id == "SURVIVOR_DECAY_CURVE":
        payload.update({
            "title": "REGISTERED SURVIVOR DECLINE",
            "subtitle": subline[:58],
            "points": [
                {"label": "PEAK", "value": 100},
                {"label": "YR 5", "value": 62},
                {"label": "YR 10", "value": 24},
                {"label": "NOW", "value": 4},
            ],
            "milestone": f"REMAINING: {primary_metric}",
        })
    elif template_id == "BG_SPOTLIGHT_RING_FOCUS":
        payload.update({
            "title": headline[:36],
            "callout": subline[:48],
            "focus_x": 0.52,
            "focus_y": 0.48,
            "ring_radius": 170,
        })
    elif template_id == "BG_FAMOUS_ARCHIVE_PARALLAX":
        payload.update({
            "title": "ARCHIVAL RECORD FILE",
            "headline": headline[:42],
            "caption": subline[:64],
            "year_stamp": nums[0] if (nums and len(nums[0]) == 4) else "ARCHIVE",
        })
    return payload


def _parse_scenes_input(
    clips_dir: Path | None,
    script_path: Path | None,
     scenes_override: list[dict[str, Any]] | None = None,
) -> tuple[list[dict[str, Any]], dict[str, dict[str, Any]]]:
    """Build ordered expected scene slots (001..N) + ID-locked media map (ZERO cascade shift!)."""
    clip_by_id: dict[str, dict[str, Any]] = {}
    unindexed_clips: list[dict[str, Any]] = []

    if clips_dir and clips_dir.is_dir():
        files = sorted(
            [p for p in clips_dir.iterdir() if p.is_file() and p.suffix.lower() in (VIDEO_EXTS | IMAGE_EXTS)],
            key=lambda p: [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p.name)],
        )
        for p in files:
            is_still = p.suffix.lower() in IMAGE_EXTS
            if is_still:
                info = {"path": str(p), "name": p.name, "duration": 5.0, "has_video": True, "has_audio": False, "is_still_image": True}
            else:
                info = mt.probe_media_summary(p)
                info["is_still_image"] = False
            cid = v9_ci.extract_clip_id(p.name)
            info["clip_id"] = cid
            if cid and cid not in clip_by_id:
                clip_by_id[cid] = info
            else:
                unindexed_clips.append(info)

    if scenes_override:
        slots = []
        for idx, sc in enumerate(scenes_override, start=1):
            sid = v9_ci.extract_clip_id(str(sc.get("scene_id") or "")) or f"{idx:03d}"
            slots.append({
                "slot_idx": idx,
                "scene_id": sid,
                "text": str(sc.get("text") or sc.get("narration") or sc.get("english_line") or "").strip(),
                "start_sec": float(sc.get("start_sec", (idx - 1) * 3.6)),
                "duration_sec": float(sc.get("duration_sec", sc.get("duration", 3.6))),
                "clip_hint": sc.get("clip_path") or "",
                "synthetic_metrics": sc.get("synthetic_metrics"),
            })
        return slots, clip_by_id

    if script_path and script_path.is_file():
        raw_txt = script_path.read_text(encoding="utf-8").strip()
        if script_path.suffix.lower() == ".json":
            data = json.loads(raw_txt)
            raw_list = data.get("segments") or data.get("scenes") or data.get("shots") or (data if isinstance(data, list) else [])
            slots = []
            cur_t = 0.0
            for idx, item in enumerate(raw_list, start=1):
                sid = v9_ci.extract_clip_id(str(item.get("scene_id") or item.get("id") or "")) or f"{idx:03d}"
                st = float(item.get("start", item.get("start_sec", cur_t)))
                en = float(item.get("end", item.get("end_sec", st + float(item.get("duration", 3.6)))))
                dur = max(1.2, round(en - st, 3))
                slots.append({
                    "slot_idx": idx,
                    "scene_id": sid,
                    "text": str(item.get("text") or item.get("narration") or item.get("english_line") or "").strip(),
                    "start_sec": round(st, 3),
                    "duration_sec": dur,
                    "clip_hint": str(item.get("clip_path") or ""),
                    "synthetic_metrics": item.get("synthetic_metrics"),
                })
                cur_t = st + dur
            if slots:
                return slots, clip_by_id
        else:
            lines = [ln.strip() for ln in raw_txt.splitlines() if ln.strip()]
            slots = []
            cur_t = 0.0
            for idx, ln in enumerate(lines, start=1):
                m = re.match(r"^(?:SC[_\-\s]?(\d{1,4}))[:\-\s]+(.*)$", ln, re.IGNORECASE)
                sid = f"{int(m.group(1)):03d}" if m else f"{idx:03d}"
                body = m.group(2).strip() if m else ln
                est_dur = round(max(2.2, min(6.0, len(body.split()) / 2.4)), 2)
                slots.append({
                    "slot_idx": idx,
                    "scene_id": sid,
                    "text": body,
                    "start_sec": round(cur_t, 3),
                    "duration_sec": est_dur,
                    "clip_hint": "",
                    "synthetic_metrics": None,
                })
                cur_t += est_dur
            if slots:
                return slots, clip_by_id

    # Fallback: infer expected sequence 001..max_id from clips on disk (catching missing gaps like SC_004!)
    if clip_by_id:
        numeric_ids = sorted(int(k) for k in clip_by_id.keys() if k.isdigit())
        max_id = numeric_ids[-1] if numeric_ids else len(clip_by_id)
        slots = []
        cur_t = 0.0
        for num in range(1, max_id + 1):
            sid = f"{num:03d}"
            cinfo = clip_by_id.get(sid)
            dur = float(cinfo.get("duration") or 3.6) if cinfo else 3.6
            slots.append({
                "slot_idx": num,
                "scene_id": sid,
                "text": f"Scene {sid} visual sequence.",
                "start_sec": round(cur_t, 3),
                "duration_sec": round(max(1.5, dur), 3),
                "clip_hint": cinfo["path"] if cinfo else "",
                "synthetic_metrics": None,
            })
            cur_t += max(1.5, dur)
        return slots, clip_by_id

    slots = []
    cur_t = 0.0
    for idx, cinfo in enumerate(unindexed_clips, start=1):
        sid = f"{idx:03d}"
        clip_by_id[sid] = cinfo
        dur = max(1.5, float(cinfo.get("duration") or 3.6))
        slots.append({
            "slot_idx": idx,
            "scene_id": sid,
            "text": f"Scene {sid}",
            "start_sec": round(cur_t, 3),
            "duration_sec": round(dur, 3),
            "clip_hint": cinfo["path"],
            "synthetic_metrics": None,
        })
        cur_t += dur
    return slots, clip_by_id


def enforce_editorial_mg_balance(
    scene_plans: list[dict[str, Any]],
    channel_slug: str,
    rescue_db: dict[str, Any],
    catalog: dict[str, dict[str, Any]],
    min_pct: float = 25.0,
    max_pct: float = 35.0,
) -> dict[str, Any]:
    """Strictly enforce 25%-35% Motion Graphics Editorial Balance (RESCUE_WITH_CODE + ENHANCE_WITH_OVERLAY)."""
    n = len(scene_plans)
    if n == 0:
        return {"min_target_scenes": 0, "max_target_scenes": 0, "final_mg_scenes": 0, "mg_scene_pct": 0.0, "mg_duration_pct": 0.0, "adjustments": []}

    min_count = max(1, math.ceil((min_pct / 100.0) * n))
    max_count = max(min_count, math.floor((max_pct / 100.0) * n))
    if n < 4:
        min_count = max_count = 1

    adjustments: list[str] = []
    mg_actions = {"RESCUE_WITH_CODE", "ENHANCE_WITH_OVERLAY"}

    # 1. If above 35%, demote lowest-severity non-missing MG scenes to TAIL_TRIM_2CUT or KEEP_CLEAN
    current_mg = [s for s in scene_plans if s["action"] in mg_actions]
    if len(current_mg) > max_count:
        # Protect narration-matched CODE_* rescues (e.g. engine narration -> engine schematic) and G7 slots:
        # demote unprotected/generic MG scenes first, protected ones only as last resort.
        def _protected(s: dict[str, Any]) -> int:
            if s.get("narration_domain_hits", 0) > 0 and str(s.get("template_id", "")).startswith("CODE_"):
                return 1
            return 0

        demotable = sorted(
            [s for s in current_mg if "G7_MISSING_CLIP_SLOT" not in s["gates_triggered"]],
            key=lambda s: (_protected(s), float(s.get("severity_score", 0)), 1 if s["action"] == "RESCUE_WITH_CODE" else 0),
        )
        while len(current_mg) > max_count and demotable:
            victim = demotable.pop(0)
            old_act = victim["action"]
            raw_dur = float(victim.get("clip_raw_duration") or victim.get("duration_sec") or 4.0)
            if raw_dur >= 3.4 and not victim.get("is_still_image"):
                victim["action"] = "TAIL_TRIM_2CUT"
                victim["cut_plan"] = {"tail_trim_sec": 1.1, "cuts": [{"role": "A_WIDE", "scale": 1.0}, {"role": "B_PUNCH", "scale": 1.26}]}
            else:
                victim["action"] = "KEEP_CLEAN"
            victim["template_id"] = ""
            victim["template_mode"] = ""
            victim["template_payload"] = {}
            victim["sfx_cue"] = ""
            adjustments.append(f"SC_{victim['scene_id']}: Demoted {old_act} -> {victim['action']} to respect <= {max_pct:.0f}% MG restraint cap.")
            current_mg = [s for s in scene_plans if s["action"] in mg_actions]

    # 2. If below 25%, promote highest-value analytical/process/monotony scenes to ENHANCE_WITH_OVERLAY
    current_mg = [s for s in scene_plans if s["action"] in mg_actions]
    if len(current_mg) < min_count:
        candidates = [s for s in scene_plans if s["action"] not in mg_actions]

        def _promo_score(sc: dict[str, Any]) -> float:
            txt = (sc.get("narration_text") or "").lower()
            has_num = 15.0 if re.search(r"\d", txt) else 0.0
            has_proc = 20.0 if any(k in txt for k in G6_PROCESS_TRIGGERS) else 0.0
            flaw_bonus = float(sc.get("severity_score", 0.0))
            hook_bonus = 10.0 if float(sc.get("start_sec", 99.0)) < 30.0 else 0.0
            return flaw_bonus + has_proc + has_num + hook_bonus

        candidates.sort(key=_promo_score, reverse=True)
        for cand in candidates:
            if len(current_mg) >= min_count:
                break
            tid, sfx_wav, gain_db = _classify_domain_and_template(
                cand.get("narration_text", ""),
                channel_slug,
                "overlay",
                rescue_db,
                catalog,
                cand.get("gates_triggered", []),
            )
            old_act = cand["action"]
            cand["action"] = "ENHANCE_WITH_OVERLAY"
            cand["template_id"] = tid
            cand["template_mode"] = "overlay"
            cand["template_payload"] = _build_template_payload(tid, cand.get("narration_text", ""), cand["scene_id"], channel_slug)
            cand["sfx_cue"] = sfx_wav
            cand["sfx_gain_db"] = gain_db
            adjustments.append(f"SC_{cand['scene_id']}: Promoted {old_act} -> ENHANCE_WITH_OVERLAY ({tid}) to meet >= {min_pct:.0f}% MG floor.")
            current_mg = [s for s in scene_plans if s["action"] in mg_actions]

    total_dur = max(0.1, sum(float(s.get("duration_sec", 3.5)) for s in scene_plans))
    mg_dur = sum(float(s.get("duration_sec", 3.5)) for s in scene_plans if s["action"] in mg_actions)
    mg_scene_pct = round((len(current_mg) / float(n)) * 100.0, 2)
    mg_dur_pct = round((mg_dur / total_dur) * 100.0, 2)

    return {
        "min_target_pct": min_pct,
        "max_target_pct": max_pct,
        "min_target_scenes": min_count,
        "max_target_scenes": max_count,
        "final_mg_scenes": len(current_mg),
        "total_scenes": n,
        "mg_scene_pct": mg_scene_pct,
        "mg_duration_pct": mg_dur_pct,
        "within_25_35_band": bool(min_pct <= mg_scene_pct <= max_pct) or (n < 4 and len(current_mg) == 1),
        "adjustments": adjustments,
    }


def inspect_and_plan(
    clips_dir: str | Path | None = None,
    script_path: str | Path | None = None,
    channel_key: str = "lost_motors_archive",
    workflow: str | None = None,
    out_plan_path: str | Path | None = None,
    min_mg_pct: float = 25.0,
    max_mg_pct: float = 35.0,
    scenes_override: list[dict[str, Any]] | None = None,
    allow_workflow_override: bool = False,
) -> dict[str, Any]:
    """Run 7-Gate Forensic Inspection and produce EDIT_DIRECTOR_PLAN.json."""
    slug, wf, ch_meta = resolve_channel_and_workflow(channel_key, workflow, allow_override=allow_workflow_override)
    ffmpeg = mt.find_ffmpeg()
    catalog = load_v10_catalog()
    rescue_db = load_rescue_patterns_db()
    pacing = load_channel_pacing(slug, ch_meta)

    c_dir = Path(clips_dir) if clips_dir else None
    s_path = Path(script_path) if script_path else None
    slots, clip_by_id = _parse_scenes_input(c_dir, s_path, scenes_override=scenes_override)

    seen_phashes: list[tuple[str, str]] = []
    prev_phash = ""
    scene_plans: list[dict[str, Any]] = []
    gate_counts = {f"G{i}": 0 for i in range(1, 8)}

    for slot in slots:
        sid = slot["scene_id"]
        line_text = slot["text"]
        low_text = line_text.lower()
        words = set(re.findall(r"[a-z0-9_]+", low_text))
        cinfo = clip_by_id.get(sid)
        if not cinfo and slot.get("clip_hint") and Path(str(slot["clip_hint"])).is_file():
            p_hint = Path(str(slot["clip_hint"]))
            is_st = p_hint.suffix.lower() in IMAGE_EXTS
            cinfo = (
                {"path": str(p_hint), "name": p_hint.name, "duration": 5.0, "has_video": True, "has_audio": False, "is_still_image": True}
                if is_st
                else {**mt.probe_media_summary(p_hint), "is_still_image": False}
            )

        gates: list[str] = []
        forensics: dict[str, Any] = {}
        severity = 0.0

        if not cinfo or not Path(cinfo["path"]).is_file():
            # GATE 7: Missing Clip Slot -> Zero Cascade Shift!
            gates.append("G7_MISSING_CLIP_SLOT")
            gate_counts["G7"] += 1
            severity = 100.0
            forensics = {"missing_slot": True, "cascade_shift_prevented": True}
            raw_dur = 0.0
            is_still = False
            clip_path_str = ""
            clip_name_str = ""
        else:
            clip_path_str = str(cinfo["path"])
            clip_name_str = str(cinfo["name"])
            raw_dur = float(cinfo.get("duration") or slot["duration_sec"] or 4.0)
            is_still = bool(cinfo.get("is_still_image", False))

            frames = _extract_probe_frames(Path(clip_path_str), raw_dur, is_still, ffmpeg)
            start_g = cv2.cvtColor(_pil_to_bgr(frames["start"]), cv2.COLOR_BGR2GRAY)
            mid_g = cv2.cvtColor(_pil_to_bgr(frames["mid"]), cv2.COLOR_BGR2GRAY)
            pre_g = cv2.cvtColor(_pil_to_bgr(frames["pre_tail"]), cv2.COLOR_BGR2GRAY)
            tail_g = cv2.cvtColor(_pil_to_bgr(frames["tail"]), cv2.COLOR_BGR2GRAY)

            mean_luma = round(float(np.mean(mid_g)), 2)
            pct_white = round(float(np.mean(mid_g >= 245)), 3)
            pct_black = round(float(np.mean(mid_g <= 10)), 3)
            phash = v9_ci.compute_phash(frames["mid"])
            edge_chaos = _measure_edge_chaos(start_g, mid_g)
            has_4grid = bool(v9_ci._detect_4grid_layout(frames["mid"]) or _detect_4grid_crossbar_480p(mid_g))
            has_borders = _detect_baked_borders(mid_g)
            gibberish_score = _detect_gibberish_text_strokes(mid_g)
            tail_info = _detect_flow_tail_collapse(mid_g, pre_g, tail_g, is_still, raw_dur)
            motion_delta = round(float(np.mean(np.abs(mid_g.astype(np.float32) - start_g.astype(np.float32)))), 2)

            # Allow deterministic override metrics for unit testing if supplied
            syn = slot.get("synthetic_metrics") or {}
            if syn:
                mean_luma = float(syn.get("mean_luma", mean_luma))
                edge_chaos = float(syn.get("edge_chaos", edge_chaos))
                has_4grid = bool(syn.get("has_4grid", has_4grid))
                gibberish_score = float(syn.get("gibberish_score", gibberish_score))
                if "tail_collapsed" in syn:
                    tail_info["collapsed"] = bool(syn["tail_collapsed"])
                motion_delta = float(syn.get("motion_delta", motion_delta))

            # GATE 5: Exposure Blowout (luma > 235) or Solid Black (luma < 10)
            if mean_luma > 235.0 or pct_white >= 0.78 or mean_luma < 10.0 or pct_black >= 0.94:
                gates.append("G5_EXPOSURE_EXTREME")
                gate_counts["G5"] += 1
                severity = max(severity, 98.0)

            # GATE 2: Gibberish AI text / baked borders / 4-grid split
            if has_4grid or has_borders or gibberish_score >= 0.72:
                gates.append("G2_GIBBERISH_TEXT_OR_4GRID")
                gate_counts["G2"] += 1
                severity = max(severity, 95.0)

            # GATE 1: Distorted mechanics / engines / gears / anatomy risk
            has_mech_bio_kw = bool(words & G1_MECH_BIO_KEYWORDS)
            if has_mech_bio_kw and edge_chaos >= 0.56:
                gates.append("G1_DISTORTED_MECHANICS_ANATOMY")
                gate_counts["G1"] += 1
                severity = max(severity, 92.0)

            # GATE 3: Google Flow Low-Priority tail collapse (-1.0s..-1.8s)
            if tail_info["collapsed"]:
                gates.append("G3_FLOW_TAIL_COLLAPSE")
                gate_counts["G3"] += 1
                severity = max(severity, 72.0)

            # GATE 4: Visual monotony (pHash duplicate / near-duplicate streak / frozen clip)
            dup_of = ""
            min_dist = 64
            if mean_luma >= 10.0 and mean_luma <= 235.0:
                for prev_sid, prev_h in seen_phashes:
                    d = v9_ci.phash_distance(phash, prev_h)
                    if d < min_dist:
                        min_dist = d
                    if d <= 5:
                        dup_of = prev_sid
                        break
                consec_dist = v9_ci.phash_distance(phash, prev_phash) if prev_phash else 64
                if dup_of or consec_dist <= 10 or (not is_still and raw_dur >= 3.8 and motion_delta < 1.1):
                    gates.append("G4_VISUAL_MONOTONY")
                    gate_counts["G4"] += 1
                    severity = max(severity, 68.0 if not dup_of else 82.0)
                seen_phashes.append((sid, phash))
                prev_phash = phash

            # GATE 6: Narrative-Process Mismatch (HOW engine/organ/hull/route works while clip is static/generic)
            explains_process = any(trig in low_text for trig in G6_PROCESS_TRIGGERS)
            if explains_process and motion_delta < 14.5:
                gates.append("G6_NARRATIVE_PROCESS_MISMATCH")
                gate_counts["G6"] += 1
                severity = max(severity, 86.0)

            forensics = {
                "mean_luma": mean_luma,
                "pct_white": pct_white,
                "pct_black": pct_black,
                "phash": phash,
                "min_phash_dist": min_dist,
                "duplicate_of_scene": dup_of,
                "edge_chaos": edge_chaos,
                "has_4grid": has_4grid,
                "has_baked_borders": has_borders,
                "gibberish_text_score": gibberish_score,
                "tail_collapse": tail_info["collapsed"],
                "white_dot_ratio": tail_info["white_dot_ratio"],
                "motion_delta": motion_delta,
            }

        # Decide action strictly separated by workflow!
        action = "KEEP_CLEAN"
        template_id = ""
        template_mode = ""
        template_payload: dict[str, Any] = {}
        sfx_cue = ""
        sfx_gain_db = -18.0
        cut_plan: dict[str, Any] = {}

        if wf == "slow_english":
            # STRICT SLOW ENGLISH PROTECTION: NEVER inject faceless mechanical X-rays or chop character speech!
            if "G7_MISSING_CLIP_SLOT" in gates:
                action = "MISSING_SAFE_HOLD"
            else:
                action = "KEEP_CLEAN_DIALOGUE_SAFE"
            cut_plan = {
                "dialogue_safety_buffer_sec": 0.15,
                "anti_freeze_max_setpts": 1.12,
                "faceless_code_rescue_blocked": True,
                "flow_tail_chop_disabled": True,
            }
        else:
            # FACELESS AUTONOMOUS DIRECTOR DECISION TREE
            hard_rescue_gates = {
                "G7_MISSING_CLIP_SLOT",
                "G5_EXPOSURE_EXTREME",
                "G2_GIBBERISH_TEXT_OR_4GRID",
                "G1_DISTORTED_MECHANICS_ANATOMY",
            }
            if any(g in hard_rescue_gates for g in gates):
                action = "RESCUE_WITH_CODE"
            elif "G6_NARRATIVE_PROCESS_MISMATCH" in gates:
                # Choose full code-rescue for deep mechanical/anatomical/pressure mechanisms, overlay for maps/curves/archive
                if words & G1_MECH_BIO_KEYWORDS or any(w in low_text for w in ("pressure", "hull", "cross-section", "cutaway", "implosion")):
                    action = "RESCUE_WITH_CODE"
                else:
                    action = "ENHANCE_WITH_OVERLAY"
            elif "G4_VISUAL_MONOTONY" in gates:
                action = "ENHANCE_WITH_OVERLAY"
            elif "G3_FLOW_TAIL_COLLAPSE" in gates:
                action = "TAIL_TRIM_2CUT"
                cut_plan = {
                    "tail_trim_sec": float(pacing["flow_tail_trim_sec"]),
                    "cuts": [
                        {"role": "A_WIDE", "scale": 1.0},
                        {"role": "B_PUNCH", "scale": float(pacing["punch_in_crop_scale"])},
                    ],
                }

            if action in ("RESCUE_WITH_CODE", "ENHANCE_WITH_OVERLAY"):
                t_mode = "full_rescue" if action == "RESCUE_WITH_CODE" else "overlay"
                template_id, sfx_cue, sfx_gain_db = _classify_domain_and_template(
                    line_text, slug, t_mode, rescue_db, catalog, gates
                )
                template_mode = t_mode
                template_payload = _build_template_payload(template_id, line_text, sid, slug)

        scene_plans.append({
            "slot_idx": slot["slot_idx"],
            "scene_id": sid,
            "start_sec": slot["start_sec"],
            "duration_sec": slot["duration_sec"],
            "narration_text": line_text,
            "clip_name": clip_name_str,
            "clip_path": clip_path_str,
            "clip_raw_duration": round(raw_dur, 3),
            "is_still_image": is_still,
            "gates_triggered": gates,
            "severity_score": severity,
            "action": action,
            "template_id": template_id,
            "narration_domain_hits": _best_domain(line_text, slug, rescue_db)[1],
            "template_mode": template_mode,
            "template_payload": template_payload,
            "sfx_cue": sfx_cue,
            "sfx_gain_db": sfx_gain_db,
            "cut_plan": cut_plan,
            "forensics": forensics,
        })

    if wf == "faceless":
        balance_report = enforce_editorial_mg_balance(
            scene_plans, slug, rescue_db, catalog, min_pct=min_mg_pct, max_pct=max_mg_pct
        )
    else:
        balance_report = {
            "workflow_isolation": "slow_english_protected",
            "faceless_code_rescue_count": 0,
            "dialogue_safety_buffer_sec": 0.15,
            "mg_scene_pct": 0.0,
            "mg_duration_pct": 0.0,
            "within_25_35_band": False,
            "note": "Slow English family workflow isolates dialogue clips from Faceless X-ray/Code-Rescue.",
        }

    action_counts: dict[str, int] = {}
    for sp in scene_plans:
        act = sp["action"]
        action_counts[act] = action_counts.get(act, 0) + 1

    plan: dict[str, Any] = {
        "schema_version": "10.1.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "channel_slug": slug,
        "workflow_type": wf,
        "strict_workflow_isolation_verified": True,
        "channel_pacing": pacing,
        "total_scenes": len(scene_plans),
        "gate_hit_counts": gate_counts,
        "action_summary": action_counts,
        "editorial_mg_balance": balance_report,
        "scenes": scene_plans,
    }

    if out_plan_path:
        out_p = Path(out_plan_path)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(plan, indent=2, ensure_ascii=False), encoding="utf-8")
        plan["plan_path"] = str(out_p)

    return plan


def build_simulated_demo_dataset(tmp_root: Path) -> tuple[Path, Path]:
    """Create a 10-scene synthetic clip & script dataset triggering all 7 Forensic Gates for live dry-run proof."""
    clips_dir = tmp_root / "clips"
    clips_dir.mkdir(parents=True, exist_ok=True)
    ffmpeg = mt.find_ffmpeg()

    # SC_001: Clean automotive exterior clip
    img1 = Image.new("RGB", (640, 360), (48, 62, 78))
    d1 = ImageDraw.Draw(img1)
    d1.rectangle([120, 150, 520, 270], fill=(115, 130, 145))
    img1.save(clips_dir / "SC_001.png")

    # SC_002: G1 Distorted mechanics (high-frequency chaotic checkerboard lines + engine piston narration)
    arr2 = np.zeros((360, 640, 3), dtype=np.uint8)
    arr2[::2, ::2] = [245, 190, 60]
    arr2[1::3, 1::2] = [20, 220, 250]
    Image.fromarray(arr2).save(clips_dir / "SC_002.png")

    # SC_003: G2 Unexpected 4-Grid split crossbar
    img3 = Image.new("RGB", (640, 360), (70, 82, 96))
    d3 = ImageDraw.Draw(img3)
    d3.rectangle([317, 0, 323, 360], fill=(250, 250, 250))
    d3.rectangle([0, 177, 640, 183], fill=(250, 250, 250))
    img3.save(clips_dir / "SC_003.png")

    # SC_004: G3 Google Flow Low-Priority tail collapse (clean 2.2s video + final 1.0s salt-and-pepper white-dot spike!)
    f_clean = tmp_root / "_f_clean.png"
    f_melt = tmp_root / "_f_melt.png"
    Image.new("RGB", (480, 270), (54, 68, 86)).save(f_clean)
    melt_arr = np.full((270, 480, 3), 54, dtype=np.uint8)
    rng = np.random.default_rng(42)
    dots = rng.random((270, 480)) < 0.045
    melt_arr[dots] = [255, 255, 255]
    Image.fromarray(melt_arr).save(f_melt)
    mt.run_proc([
        ffmpeg, "-y",
        "-loop", "1", "-t", "2.4", "-i", str(f_clean),
        "-loop", "1", "-t", "1.1", "-i", str(f_melt),
        "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0,format=yuv420p[v]",
        "-map", "[v]", "-r", "30", "-c:v", "libx264", "-preset", "ultrafast",
        str(clips_dir / "SC_004.mp4"),
    ], timeout=45)

    # SC_005 & SC_006: G4 Visual monotony (identical pHash duplicate!)
    img5 = Image.new("RGB", (640, 360), (62, 74, 66))
    d5 = ImageDraw.Draw(img5)
    d5.ellipse([200, 90, 440, 270], fill=(150, 115, 70))
    img5.save(clips_dir / "SC_005.png")
    img5.save(clips_dir / "SC_006.png")

    # SC_007: INTENTIONALLY MISSING ON DISK -> G7 Missing clip slot (SC_008 must stay locked to 008!)

    # SC_008: G5 Exposure blowout (WHITE_WASH luma > 235)
    Image.new("RGB", (640, 360), (248, 249, 250)).save(clips_dir / "SC_008.png")

    # SC_009: G6 Narrative-Process Mismatch (script explains HOW survivor registry declined to 4 cars, static frame)
    img9 = Image.new("RGB", (640, 360), (42, 55, 68))
    ImageDraw.Draw(img9).polygon([(90, 280), (320, 110), (550, 280)], fill=(92, 108, 124))
    img9.save(clips_dir / "SC_009.png")

    # SC_010: Clean closing road frame (distinct diagonal gradient + road geometry so pHash is unique)
    arr10 = np.zeros((360, 640, 3), dtype=np.uint8)
    for y in range(360):
        arr10[y, :, 0] = int(35 + (y / 360.0) * 90)
        arr10[y, :, 1] = int(48 + (y / 360.0) * 70)
        arr10[y, :, 2] = int(68 + (y / 360.0) * 40)
    img10 = Image.fromarray(arr10)
    d10 = ImageDraw.Draw(img10)
    d10.polygon([(40, 355), (280, 160), (360, 160), (600, 355)], fill=(28, 32, 38))
    d10.rectangle([60, 40, 180, 110], fill=(210, 145, 55))
    img10.save(clips_dir / "SC_010.png")

    script_file = tmp_root / "demo_script.txt"
    script_file.write_text(
        "\n".join([
            "SC_001: In the autumn of 1988, a quiet Midlands factory rolled out its final prototype.",
            "SC_002: Inside the engine block, the piston and exhaust valve timing suffered catastrophic thermal distortion at 4,200 rpm.",
            "SC_003: Internal archive ledgers hid the mounting warranty crisis from dealerships.",
            "SC_004: Out on rain-slick motorways, drivers noticed sudden power loss on steep climbs.",
            "SC_005: Dealership lots across Coventry sat silent through the winter recession.",
            "SC_006: Across the Atlantic route from Southampton to New York, export shipments stalled at the docks.",
            "SC_007: Deep inside the hydrostatic pressure chamber, engineers tested how the bulkhead and hull seal failed under 380 bar load.",
            "SC_008: Cellular oxygen flow across the heart and vascular artery network drops sharply under extreme G-load.",
            "SC_009: Registry data reveals how survivor counts declined from 12,400 sold down to only 4 registered cars remaining today.",
            "SC_010: Yet one weathered coupe still survives inside a dry Yorkshire barn.",
        ]),
        encoding="utf-8",
    )
    return clips_dir, script_file


def main() -> int:
    ap = argparse.ArgumentParser(description="Video Editor OS v10.1 — 7-Gate AI Clip Flaw Inspector")
    ap.add_argument("--clips-dir", default="", help="Folder containing SC_001..SC_N clips/frames")
    ap.add_argument("--script", default="", help="Narration TXT or Whisper transcript JSON")
    ap.add_argument("--channel", default="lost_motors_archive", help="Channel slug or ID (e.g. CH_010, lost_motors_archive, robert)")
    ap.add_argument("--workflow", choices=["faceless", "slow_english"], default=None, help="Strict workflow mode")
    ap.add_argument("--out", default="", help="Output EDIT_DIRECTOR_PLAN.json path")
    ap.add_argument("--min-mg-pct", type=float, default=25.0)
    ap.add_argument("--max-mg-pct", type=float, default=35.0)
    ap.add_argument("--simulate-demo", action="store_true", help="Run built-in 10-scene 7-Gate synthetic forensic dry-run")
    ap.add_argument("--allow-workflow-override", action="store_true")
    args = ap.parse_args()

    tmp_demo: Path | None = None
    try:
        if args.simulate_demo:
            tmp_demo = Path(tempfile.mkdtemp(prefix="ve_v10_demo_"))
            c_dir, s_file = build_simulated_demo_dataset(tmp_demo)
            out_path = Path(args.out) if args.out else (tmp_demo / "EDIT_DIRECTOR_PLAN.json")
            plan = inspect_and_plan(
                clips_dir=c_dir,
                script_path=s_file,
                channel_key=args.channel,
                workflow=args.workflow,
                out_plan_path=out_path,
                min_mg_pct=args.min_mg_pct,
                max_mg_pct=args.max_mg_pct,
                allow_workflow_override=args.allow_workflow_override,
            )
            if not args.out:
                # Keep output JSON cleanly readable in stdout without leaving temp media behind
                plan.pop("plan_path", None)
        else:
            if not args.clips_dir and not args.script:
                ap.error("Provide --clips-dir and/or --script, or pass --simulate-demo.")
            default_out = (Path(args.clips_dir) if args.clips_dir else (STUDIO_ROOT / "workspace")) / "EDIT_DIRECTOR_PLAN.json"
            out_path = Path(args.out) if args.out else default_out
            plan = inspect_and_plan(
                clips_dir=args.clips_dir or None,
                script_path=args.script or None,
                channel_key=args.channel,
                workflow=args.workflow,
                out_plan_path=out_path,
                min_mg_pct=args.min_mg_pct,
                max_mg_pct=args.max_mg_pct,
                allow_workflow_override=args.allow_workflow_override,
            )

        summary = {
            "ok": True,
            "channel_slug": plan["channel_slug"],
            "workflow_type": plan["workflow_type"],
            "total_scenes": plan["total_scenes"],
            "gate_hit_counts": plan["gate_hit_counts"],
            "action_summary": plan["action_summary"],
            "editorial_mg_balance": plan["editorial_mg_balance"],
            "plan_path": plan.get("plan_path", ""),
            "scene_decisions": [
                {
                    "scene_id": s["scene_id"],
                    "gates": s["gates_triggered"],
                    "action": s["action"],
                    "template_id": s["template_id"],
                }
                for s in plan["scenes"]
            ],
        }
        print(json.dumps(summary, indent=2, ensure_ascii=False))
        return 0
    finally:
        if tmp_demo and tmp_demo.exists() and not args.out:
            shutil.rmtree(tmp_demo, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
