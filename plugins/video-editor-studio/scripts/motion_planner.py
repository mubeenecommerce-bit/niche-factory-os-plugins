"""Whisper-to-Motion Auto-Placement Planner (Section 7 of guides/motion_graphics_guide.md).

Rules:
  - ZERO hallucination: every number, year, depth, or quote MUST come strictly from spoken text.
  - Faceless: triggers years/dates, large numbers/metrics, quotes, and chapter shifts.
  - Slow English: heavy documentary templates DISABLED — only minimal chapter_title / vocab_popup_card.
  - Anti-clutter guardrail: >=8.0s gap (>=5.0s inside 0:00-0:30 Hook), max 1 per 12-18s average.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import motion_overlay_renderer as mor  # noqa: E402

_YEAR_RE = re.compile(r"\b(1[0-9]{3}|20[0-2][0-9])\b")
_METRIC_RE = re.compile(
    r"(\$?\s?\d[\d,]*(?:\.\d+)?)\s*(meters?|metres?|m\b|feet|ft\b|tons?|tonnes?|km\b|miles?|atmospheres?|atm\b|psi\b|billion|million|percent|%|degrees?|°c|years?|knots?)",
    re.IGNORECASE,
)
_QUOTE_RE = re.compile(r"[\"\u201c]([^\"\u201d]{12,110})[\"\u201d]")
_DEPTH_RE = re.compile(r"(\d[\d,]*)\s*(meters?|metres?)\s*(deep|below|under|depth)?", re.IGNORECASE)


def _zone_for_depth(depth_m: float) -> str:
    if depth_m < 200:
        return "SUNLIGHT ZONE"
    if depth_m < 1000:
        return "TWILIGHT ZONE"
    if depth_m < 4000:
        return "MIDNIGHT ZONE"
    if depth_m < 6000:
        return "ABYSSAL ZONE"
    return "HADAL ZONE"


def _word_start_for_match(seg: dict[str, Any], token_text: str, fallback: float) -> float:
    """Bind overlay trigger to exact Whisper word.start timestamp when available (LAW 3)."""
    words = seg.get("words") or []
    if not words or not token_text:
        return fallback
    tok_clean = re.sub(r"[^a-z0-9]", "", token_text.lower())
    if not tok_clean:
        return fallback
    for w in words:
        wc = re.sub(r"[^a-z0-9]", "", str(w.get("word", "")).lower())
        if wc and (tok_clean in wc or wc in tok_clean):
            return round(max(0.0, float(w.get("start", fallback))), 3)
    return fallback


def plan_motion_overlays(
    segments: list[dict[str, Any]],
    channel_key: str,
    niche: str = "faceless",
    explicit_overlays: list[dict[str, Any]] | None = None,
    vocab_hints: list[dict[str, str]] | None = None,
) -> dict[str, Any]:
    """Generate validated motion_overlays strictly grounded in Whisper/script segments."""
    theme = mor.resolve_theme(channel_key, niche)
    if explicit_overlays:
        val = mor.validate_motion_overlays(explicit_overlays, niche=niche)
        return {
            "theme": theme,
            "overlays": val["valid_overlays"],
            "warnings": val["warnings"],
        }

    candidates: list[dict[str, Any]] = []
    if niche == "slow_english":
        # Slow English Isolation Rule: minimal vocab_popup_card / chapter_title ONLY!
        for i, vh in enumerate(vocab_hints or []):
            w = str(vh.get("word", "")).strip()
            m = str(vh.get("meaning", "")).strip()
            t = float(vh.get("start_sec", 0.0))
            if w and m:
                candidates.append({
                    "id": f"mg_v{i+1:02d}",
                    "template": "vocab_popup_card",
                    "theme": "slow_english",
                    "channel_key": channel_key,
                    "start_sec": round(max(0.0, t), 3),
                    "duration_sec": 3.2,
                    "reason": f"Slow English key vocabulary word '{w}'.",
                    "data": {"word": w, "meaning": m},
                })
        val = mor.validate_motion_overlays(candidates, niche=niche)
        return {"theme": theme, "overlays": val["valid_overlays"], "warnings": val["warnings"]}

    # Faceless Mode: scan Whisper segments for exact spoken triggers
    prev_end = 0.0
    for idx, seg in enumerate(segments or []):
        text = str(seg.get("text") or "").strip()
        if not text:
            continue
        start_s = float(seg.get("start", 0.0))
        end_s = float(seg.get("end", start_s + 3.0))
        pause_before = start_s - prev_end
        prev_end = end_s

        # 1. Quoted log / diary / testimony -> doc_highlighter
        qm = _QUOTE_RE.search(text)
        if qm:
            q_txt = qm.group(1).strip()
            words = q_txt.split()
            hl = " ".join(words[: min(5, len(words))])
            candidates.append({
                "id": f"mg_q{idx+1:02d}",
                "priority": 4,
                "template": "doc_highlighter",
                "theme": theme,
                "channel_key": channel_key,
                "start_sec": round(start_s, 3),
                "duration_sec": 4.5,
                "reason": "Direct quote spoken in narration.",
                "data": {
                    "source_title": "RECORDED LOG",
                    "quote_text": " ".join(words[:18]),
                    "highlight_phrase": hl,
                },
            })
            continue

        # 2. Ocean depth trigger for BeyondBlue / DepthTheory
        if theme == "beyondblue":
            dm = _DEPTH_RE.search(text)
            if dm:
                val_m = int(dm.group(1).replace(",", ""))
                if val_m >= 50:
                    w_ts = _word_start_for_match(seg, dm.group(1), max(0.0, start_s - 0.12))
                    candidates.append({
                        "id": f"mg_d{idx+1:02d}",
                        "priority": 5,
                        "template": "ocean_depth_meter",
                        "theme": theme,
                        "channel_key": channel_key,
                        "start_sec": w_ts,
                        "duration_sec": 6.0,
                        "reason": f"Narration states depth {val_m:,}m.",
                        "data": {
                            "start_depth_m": max(0, int(val_m * 0.25)),
                            "end_depth_m": val_m,
                            "zone_name": _zone_for_depth(val_m),
                            "pressure_atm": max(1, round(val_m / 10)),
                        },
                    })
                    continue

        # 3. Large numbers / metrics -> stat_counter
        mm = _METRIC_RE.search(text)
        if mm:
            raw_num = mm.group(1).replace("$", "").replace(",", "").strip()
            unit = mm.group(2).strip()
            try:
                num_val = float(raw_num)
                if num_val >= 10:
                    prefix = "$" if "$" in mm.group(1) else ""
                    w_ts = _word_start_for_match(seg, raw_num, max(0.0, start_s - 0.10))
                    candidates.append({
                        "id": f"mg_m{idx+1:02d}",
                        "priority": 3,
                        "template": "stat_counter",
                        "theme": theme,
                        "channel_key": channel_key,
                        "start_sec": w_ts,
                        "duration_sec": 3.5,
                        "reason": f"Narration states metric '{mm.group(0).strip()}'.",
                        "data": {
                            "label": unit.upper(),
                            "start_val": 0,
                            "end_val": int(num_val) if num_val.is_integer() else num_val,
                            "prefix": prefix,
                            "suffix": f" {unit}" if unit not in ("%",) else "%",
                        },
                    })
                    continue
            except ValueError:
                pass

        # 4. Years / Dates -> location_date_stamp
        ym = _YEAR_RE.search(text)
        if ym:
            yr = ym.group(1)
            w_ts = _word_start_for_match(seg, yr, max(0.0, start_s - 0.12))
            candidates.append({
                "id": f"mg_y{idx+1:02d}",
                "priority": 3,
                "template": "location_date_stamp",
                "theme": theme,
                "channel_key": channel_key,
                "start_sec": w_ts,
                "duration_sec": 4.0,
                "reason": f"Narration mentions year {yr}.",
                "data": {
                    "location": "ARCHIVE DATE",
                    "date": yr,
                    "coords": "",
                },
            })
            continue

        # 5. Chapter shift after long narration pause (>0.8s)
        if idx > 0 and pause_before > 0.8 and len(text.split()) <= 8:
            short_title = " ".join(text.split()[:5]).upper().rstrip(".,!?")
            candidates.append({
                "id": f"mg_c{idx+1:02d}",
                "priority": 2,
                "template": "chapter_title",
                "theme": theme,
                "channel_key": channel_key,
                "start_sec": round(start_s, 3),
                "duration_sec": 3.5,
                "reason": f"Chapter pause ({pause_before:.2f}s) before '{short_title}'.",
                "data": {
                    "title": short_title,
                    "subtitle": "",
                },
            })

    # Prioritize stronger triggers when two collide inside 8s
    candidates_sorted = sorted(candidates, key=lambda x: (float(x["start_sec"]), -int(x.get("priority", 1))))
    val = mor.validate_motion_overlays(candidates_sorted, niche=niche)
    return {
        "theme": theme,
        "overlays": val["valid_overlays"],
        "warnings": val["warnings"],
    }
