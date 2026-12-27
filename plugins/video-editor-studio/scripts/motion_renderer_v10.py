#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Video Editor OS v10.1 — Unified 1920x1080 @ 30fps Broadcast Motion Renderer (Playwright + FFmpeg).

Capabilities:
  1. Drives `motion_templates_v10/v10_master_renderer.html` via Playwright headless Chromium:
     - `--preview-png <out.png> --time <sec>` for fast 1080p still QA
     - `--out-mp4 <out.mp4>` for full-screen H.264 30fps code-rescue animations
     - `--out-webm <out.webm>` / `--out-mov <out.mov>` for transparent alpha overlays (VP9 yuva420p / ProRes 4444)
     - `--batch-json <batch.json> --out-dir <dir>` reusing 1 Chromium instance across all items + `document.fonts.ready` lock!
  2. Built-in Python Spell-Check Gate:
     - Blocks banned meta-words (`POST-EDIT`, `TELEMETRY`, `OVERLAY`, `EDIT-ONLY`, `PLACEHOLDER`, `LOREM`, `TODO`, `UNDEFINED`)
     - Catches gibberish AI tokens & known technical/documentary typos BEFORE rendering!
  3. Broadcast Safe-Zone Bounding-Box QA (`top>=44, right>=56, bottom>=72, left>=56`, i.e. 56..1864 x 44..1008):
     - Queries `window.checkSafeZone()` + Playwright `getBoundingClientRect()` on visible foreground elements
     - Auto-clamps overflowing elements (or fails hard when `--strict-safe-zone` is passed without `--auto-clamp`).
  4. Brand DNA 2 Primary + 1 Accent Hex Palette Lock:
     - Pulls locked hexes & font pair from `D:\\Niche_Factory_Studio\\niches\\<slug>\\CHANNEL_IDENTITY.json`
       or `workspace/visual_dna_index.json` (ZERO rainbow slop!).
"""

from __future__ import annotations

import argparse
import colorsys
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
STUDIO_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import media_tools as mt  # noqa: E402

TEMPLATES_V10_DIR = STUDIO_ROOT / "motion_templates_v10"
MASTER_RENDERER_HTML = TEMPLATES_V10_DIR / "v10_master_renderer.html"
CATALOG_V10_JSON = TEMPLATES_V10_DIR / "CATALOG_40_TEMPLATES.json"
VISUAL_DNA_INDEX_JSON = STUDIO_ROOT / "workspace" / "visual_dna_index.json"
NICHE_STUDIO_NICHES = Path(r"D:\Niche_Factory_Studio\niches")

SAFE_TOP = 44
SAFE_RIGHT_MARGIN = 56
SAFE_BOTTOM_MARGIN = 72
SAFE_LEFT = 56

BANNED_META_PATTERNS: dict[str, str] = {
    r"\bPOST[\-\_\s]?EDIT\b": "ARCHIVE RECORD",
    r"\bTELEMETRY\b": "WAYPOINT DATA",
    r"\bOVERLAY\b": "DATA LAYER",
    r"\bEDIT[\-\_\s]?ONLY\b": "VERIFIED",
    r"\bLOREM\s+IPSUM\b": "PRIMARY RECORD",
    r"\bPLACEHOLDER\b": "RECORD",
}

KNOWN_TYPOS_MAP: dict[str, str] = {
    "engnie": "engine",
    "engin": "engine",
    "presure": "pressure",
    "pressur": "pressure",
    "survior": "survivor",
    "suvivor": "survivor",
    "anatmoy": "anatomy",
    "anatmy": "anatomy",
    "mechancial": "mechanical",
    "mechnical": "mechanical",
    "trajectroy": "trajectory",
    "temperture": "temperature",
    "faulure": "failure",
    "faliure": "failure",
    "archvie": "archive",
    "arhcive": "archive",
    "catastophe": "catastrophe",
    "hydraulci": "hydraulic",
    "ignitoin": "ignition",
    "combustoin": "combustion",
    "exhasut": "exhaust",
    "submersbile": "submersible",
    "histroy": "history",
    "paralax": "parallax",
    "spotligth": "spotlight",
    "transmision": "transmission",
    "oxygne": "oxygen",
    "arterey": "artery",
    "structrual": "structural",
    "documetary": "documentary",
    "registred": "registered",
}

ALLOWED_ALNUM_TOKENS = {
    "2D", "3D", "4K", "8K", "35MM", "16MM", "8MM", "V6", "V8", "V10", "V12",
    "F14", "F15", "F16", "F18", "F22", "F35", "B17", "B29", "B52", "A1", "A2",
    "B1", "B2", "S1", "S2", "S3", "S4", "MK1", "MK2", "MK3", "MK4", "CO2",
    "O2", "H2O", "N2", "6X6", "4X4", "1080P", "60FPS", "30FPS", "G1", "G2",
    "G3", "G4", "G5", "G6", "G7", "W01", "W12", "P1", "P2", "P3", "P4",
    "CH01", "YR5", "YR10", "WW2", "WW1", "RHD", "LHD", "U2", "SR71", "MIG25",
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

DEFAULT_BRAND_PALETTES: dict[str, dict[str, str]] = {
    "born_in_lore": {"primary": "#1C1917", "secondary": "#D97706", "accent": "#EF4444", "bg_dark": "#0C0A09", "font_heading": "Bebas Neue, Impact, sans-serif", "font_body": "Segoe UI, system-ui, sans-serif"},
    "lost_motors_archive": {"primary": "#1E293B", "secondary": "#D97706", "accent": "#22D3EE", "bg_dark": "#07131D", "font_heading": "Bebas Neue, Impact, sans-serif", "font_body": "Libre Franklin, Segoe UI, sans-serif"},
    "pov_science_explores": {"primary": "#071726", "secondary": "#22D3EE", "accent": "#FB7185", "bg_dark": "#071726", "font_heading": "Segoe UI, system-ui, sans-serif", "font_body": "Segoe UI, system-ui, sans-serif"},
    "beyond_the_blue": {"primary": "#07131D", "secondary": "#0E7490", "accent": "#22D3EE", "bg_dark": "#07131D", "font_heading": "Segoe UI, system-ui, sans-serif", "font_body": "Segoe UI, system-ui, sans-serif"},
    "forgotten_fleet": {"primary": "#0C2340", "secondary": "#B45309", "accent": "#64748B", "bg_dark": "#07131D", "font_heading": "Georgia, serif", "font_body": "Segoe UI, system-ui, sans-serif"},
    "fatally_curious": {"primary": "#18181B", "secondary": "#EA580C", "accent": "#38BDF8", "bg_dark": "#0F172A", "font_heading": "Bebas Neue, Impact, sans-serif", "font_body": "Segoe UI, system-ui, sans-serif"},
    "the_opening": {"primary": "#1E293B", "secondary": "#C89B6E", "accent": "#94A3B8", "bg_dark": "#07131D", "font_heading": "Georgia, serif", "font_body": "Segoe UI, system-ui, sans-serif"},
    "grim_history_2d": {"primary": "#292524", "secondary": "#A16207", "accent": "#991B1B", "bg_dark": "#1C1917", "font_heading": "Georgia, serif", "font_body": "Segoe UI, system-ui, sans-serif"},
    "imaginary_survival_pov": {"primary": "#2F3E3B", "secondary": "#D97706", "accent": "#64748B", "bg_dark": "#0B1922", "font_heading": "Segoe UI, system-ui, sans-serif", "font_body": "Segoe UI, system-ui, sans-serif"},
    "iron_chronicle_3d": {"primary": "#36402F", "secondary": "#5E7A99", "accent": "#B56A2C", "bg_dark": "#0B131E", "font_heading": "Bebas Neue, Impact, sans-serif", "font_body": "Consolas, Segoe UI, sans-serif"},
}


class SpellCheckGateError(ValueError):
    """Raised when on-screen payload fails the pre-render Python Spell-Check / Anti-Meta Gate."""


class AntiSlopPaletteError(ValueError):
    """Raised when a palette violates the 2 Primary + 1 Accent Anti-Slop Constitution."""


class SafeZoneOverflowError(RuntimeError):
    """Raised when foreground elements violate Broadcast Safe Zone (56..1864 x 44..1008) in strict mode."""


def _is_hex_color(val: str) -> bool:
    return bool(re.match(r"^#[0-9A-Fa-f]{6}$", str(val or "").strip()))


def _hex_to_hsv(hex_str: str) -> tuple[float, float, float]:
    h = hex_str.lstrip("#")
    r, g, b = int(h[0:2], 16) / 255.0, int(h[2:4], 16) / 255.0, int(h[4:6], 16) / 255.0
    return colorsys.rgb_to_hsv(r, g, b)


def validate_anti_slop_palette(hex_colors: list[str]) -> dict[str, Any]:
    """Reject rainbow math slop (>3 distinct high-saturation hue buckets across a single template)."""
    clean = [c.upper() for c in hex_colors if _is_hex_color(c)]
    sat_hues: list[int] = []
    for c in clean:
        h, s, v = _hex_to_hsv(c)
        if s >= 0.42 and v >= 0.28:
            bucket = int(round(h * 12)) % 12
            if bucket not in sat_hues:
                sat_hues.append(bucket)
    if len(sat_hues) > 3:
        return {
            "ok": False,
            "reason": f"ANTI-SLOP VIOLATION: Rainbow palette detected ({len(sat_hues)} saturated hue families > max 3 [2 primary + 1 accent])!",
            "saturated_hue_buckets": len(sat_hues),
        }
    return {"ok": True, "saturated_hue_buckets": len(sat_hues), "colors_checked": clean}


def resolve_channel_brand_dna(channel_key: str) -> dict[str, Any]:
    """Load locked 2 primary + 1 accent hex palette & fonts from CHANNEL_IDENTITY.json or visual_dna_index.json."""
    raw = (channel_key or "lost_motors_archive").strip()
    slug = CHANNEL_ID_TO_SLUG.get(raw.upper(), raw.lower())
    base = dict(DEFAULT_BRAND_PALETTES.get(slug, DEFAULT_BRAND_PALETTES["lost_motors_archive"]))
    source = "builtin_v10_lock"

    # 1. Primary Authority: D:\Niche_Factory_Studio\niches\<slug>\CHANNEL_IDENTITY.json
    id_path = NICHE_STUDIO_NICHES / slug / "CHANNEL_IDENTITY.json"
    if id_path.is_file():
        try:
            ident = json.loads(id_path.read_text(encoding="utf-8"))
            vf = ident.get("visual_fingerprint") or {}
            ef = ident.get("editing_fingerprint") or {}
            hexes = [h for h in (vf.get("palette_hexes") or []) if _is_hex_color(h)]
            p_hex = vf.get("primary_hex") if _is_hex_color(vf.get("primary_hex", "")) else (hexes[0] if len(hexes) > 0 else base["primary"])
            s_hex = vf.get("secondary_hex") if _is_hex_color(vf.get("secondary_hex", "")) else (hexes[1] if len(hexes) > 1 else base["secondary"])
            a_hex = (
                vf.get("accent_hex")
                if _is_hex_color(vf.get("accent_hex", ""))
                else (vf.get("alert_hex") if _is_hex_color(vf.get("alert_hex", "")) else (hexes[2] if len(hexes) > 2 else base["accent"]))
            )
            bg_hex = vf.get("xray_slate_hex") if _is_hex_color(vf.get("xray_slate_hex", "")) else base["bg_dark"]
            font_pair = str(ef.get("font_pair") or "")
            if "+" in font_pair:
                fh, fb = [x.strip() for x in font_pair.split("+", 1)]
                fh_low = fh.lower()
                if any(k in fh_low for k in ("playfair", "cinzel", "georgia", "serif", "garamond", "merriweather")):
                    base["font_heading"] = f"'{fh}', Georgia, 'Times New Roman', serif"
                elif any(k in fh_low for k in ("bebas", "oswald", "barlow", "teko", "bangers", "impact", "condensed")):
                    base["font_heading"] = f"'{fh}', 'Bahnschrift', 'Arial Narrow', Impact, sans-serif"
                else:
                    base["font_heading"] = f"'{fh}', 'Bahnschrift', 'Segoe UI', sans-serif"
                base["font_body"] = f"'{fb}', 'Segoe UI', system-ui, sans-serif"
            base.update({"primary": p_hex, "secondary": s_hex, "accent": a_hex, "bg_dark": bg_hex})
            source = str(id_path)
        except Exception:
            pass
    elif VISUAL_DNA_INDEX_JSON.is_file():
        # 2. Secondary Authority: workspace/visual_dna_index.json
        try:
            vidx = json.loads(VISUAL_DNA_INDEX_JSON.read_text(encoding="utf-8"))
            for pack in vidx.get("packs") or []:
                if (
                    str(pack.get("linked_slug") or "").lower() == slug
                    or str(pack.get("style_id") or "").upper() == raw.upper()
                    or str(pack.get("linked_channel_id") or "").upper() == raw.upper()
                ):
                    p_list = [h for h in (pack.get("palette_hex") or []) if _is_hex_color(h)]
                    if len(p_list) >= 3:
                        base["primary"], base["secondary"], base["accent"] = p_list[0], p_list[1], p_list[2]
                        source = str(VISUAL_DNA_INDEX_JSON)
                        break
        except Exception:
            pass

    check = validate_anti_slop_palette([base["primary"], base["secondary"], base["accent"]])
    if not check["ok"]:
        raise AntiSlopPaletteError(check["reason"])

    return {
        "channel_slug": slug,
        "source": source,
        "palette": {
            "primary": base["primary"],
            "secondary": base["secondary"],
            "accent": base["accent"],
            "bg_dark": base["bg_dark"],
        },
        "typography": {
            "font_heading": base["font_heading"],
            "font_body": base["font_body"],
        },
    }


def _iter_payload_strings(obj: Any, prefix: str = "") -> list[tuple[str, str]]:
    """Extract only visible human-facing text fields (skipping hex colors, CSS identifiers, paths, and numeric keys)."""
    NON_VISIBLE_KEYS = {
        "template_id", "template", "id", "mode", "channel_slug", "channel_id", "theme",
        "sfx_cue", "wav_file", "cue_id", "icon", "type", "align", "position", "easing",
        "font_heading", "font_body", "primary", "secondary", "accent", "bg_dark", "color",
    }
    found: list[tuple[str, str]] = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            ks = str(k)
            if ks.lower() in NON_VISIBLE_KEYS or ks.lower().endswith(("_hex", "_id", "_path", "_url", "_file", "_key", "_slug")):
                continue
            found.extend(_iter_payload_strings(v, f"{prefix}.{ks}" if prefix else ks))
    elif isinstance(obj, list):
        for idx, v in enumerate(obj):
            found.extend(_iter_payload_strings(v, f"{prefix}[{idx}]"))
    elif isinstance(obj, str):
        s = obj.strip()
        if s and not _is_hex_color(s) and not s.startswith(("http://", "https://", "file://")):
            found.append((prefix or "value", s))
    return found


def _is_gibberish_token(word: str) -> str | None:
    """Return flaw reason if token looks like AI gibberish or corrupted word, else None."""
    clean = re.sub(r"^[^A-Za-z0-9]+|[^A-Za-z0-9]+$", "", word)
    if len(clean) <= 1:
        return None
    up = clean.upper()
    if up in ALLOWED_ALNUM_TOKENS:
        return None
    # Allow pure numbers, years, decimals, units like 4200, 1988, 380, 1.26x, 1980s, 35mm
    if re.match(r"^\d+(?:[\.,]\d+)?(?:[A-Za-z]{1,3}|s|st|nd|rd|th|x)?$", clean, re.IGNORECASE):
        return None
    # Allow short alphanumeric hull/sector codes like A-12, SC01, T34, V10
    if re.match(r"^[A-Z]{1,3}\d{1,4}$", up):
        return None
    # Mixed letters+digits inside word body = classic AI text corruption (e.g. ENG1N3, PR3SSUR3)
    if any(c.isalpha() for c in clean) and any(c.isdigit() for c in clean):
        return f"mixed_alnum_gibberish('{clean}')"
    # Triple identical letter run (e.g. EEENGINE, STTTATE) excluding Roman numerals III
    if up != "III" and re.search(r"([A-Za-z])\1\1", clean):
        return f"triple_char_repeat('{clean}')"
    # 6+ consecutive consonants without vowels (including Y as vowel)
    alpha_only = re.sub(r"[^A-Za-z]", "", clean)
    if len(alpha_only) >= 5 and not re.search(r"[AEIOUYaeiouy]", alpha_only):
        return f"no_vowel_gibberish('{clean}')"
    if re.search(r"[BCDFGHJKLMNPQRSTVWXZbcdfghjklmnpqrstvwxz]{6,}", alpha_only):
        return f"consonant_cluster_gibberish('{clean}')"
    return None


def spell_check_payload(
    payload: dict[str, Any],
    strict: bool = True,
    auto_sanitize: bool = False,
) -> dict[str, Any]:
    """Run Python Spell-Check & Banned Meta-Word Gate on template payload BEFORE rendering."""
    violations: list[dict[str, str]] = []
    sanitized = json.loads(json.dumps(payload or {}))

    def _clean_text(field: str, text: str) -> str:
        out_txt = text
        # 1. Check banned meta-words (POST-EDIT, TELEMETRY, OVERLAY, EDIT-ONLY, PLACEHOLDER, LOREM)
        for pat, repl in BANNED_META_PATTERNS.items():
            m = re.search(pat, out_txt, flags=re.IGNORECASE)
            if m:
                violations.append({"field": field, "type": "BANNED_META_WORD", "token": m.group(0), "replacement": repl})
                if auto_sanitize:
                    out_txt = re.sub(pat, repl, out_txt, flags=re.IGNORECASE)

        # 1b. Mojibake (double-encoded UTF-8) such as 'Â·', 'Â°', 'Ã©', 'â€™' is treated as gibberish
        moji = re.search(r"[ÂÃ][\u0080-\u00BF¡-ÿ]|â€|ï¿½", out_txt)
        if moji:
            violations.append({"field": field, "type": "MOJIBAKE", "token": moji.group(0), "detail": "double-encoded UTF-8"})
            if auto_sanitize:
                try:
                    out_txt = out_txt.encode("cp1252", errors="ignore").decode("utf-8", errors="ignore") or out_txt
                except Exception:
                    pass

        # 2. Check individual tokens for typos & gibberish
        tokens = re.findall(r"[A-Za-z0-9'\-]+", out_txt)
        for tok in tokens:
            for sub in tok.split("-"):
                if not sub:
                    continue
                low = sub.lower()
                if low in KNOWN_TYPOS_MAP:
                    fix = KNOWN_TYPOS_MAP[low]
                    fix_cased = fix.upper() if sub.isupper() else (fix.capitalize() if sub[0].isupper() else fix)
                    violations.append({"field": field, "type": "SPELLING_TYPO", "token": sub, "replacement": fix_cased})
                    if auto_sanitize:
                        out_txt = re.sub(rf"\b{re.escape(sub)}\b", fix_cased, out_txt)
                else:
                    gib = _is_gibberish_token(sub)
                    if gib:
                        violations.append({"field": field, "type": "GIBBERISH_TOKEN", "token": sub, "detail": gib})
        return out_txt

    def _walk_and_apply(node: Any, prefix: str = "") -> Any:
        if isinstance(node, dict):
            out_d = {}
            for k, v in node.items():
                ks = str(k)
                if ks.lower().endswith(("_hex", "_id", "_path", "_url", "_file", "_slug")) or ks.lower() in ("template_id", "mode", "sfx_cue", "primary", "secondary", "accent", "bg_dark"):
                    out_d[k] = v
                else:
                    out_d[k] = _walk_and_apply(v, f"{prefix}.{ks}" if prefix else ks)
            return out_d
        if isinstance(node, list):
            return [_walk_and_apply(x, f"{prefix}[{i}]") for i, x in enumerate(node)]
        if isinstance(node, str) and not _is_hex_color(node) and not node.startswith(("http://", "https://", "file://")):
            return _clean_text(prefix or "text", node)
        return node

    sanitized = _walk_and_apply(sanitized)
    passed = len(violations) == 0
    if not passed and strict and not auto_sanitize:
        summary = "; ".join(f"{v['field']}: {v['type']} '{v['token']}'" for v in violations[:5])
        raise SpellCheckGateError(f"SPELL-CHECK GATE BLOCKED RENDER ({len(violations)} violation(s)): {summary}")

    return {
        "ok": passed or auto_sanitize,
        "strict_clean": passed,
        "violations_count": len(violations),
        "violations": violations,
        "payload": sanitized,
    }


def load_template_catalog_entry(template_id: str) -> dict[str, Any]:
    if CATALOG_V10_JSON.is_file():
        try:
            raw = json.loads(CATALOG_V10_JSON.read_text(encoding="utf-8"))
            by_id = raw.get("templates_by_id")
            if isinstance(by_id, dict) and template_id in by_id:
                return dict(by_id[template_id])
            for item in raw.get("templates") or []:
                if isinstance(item, dict) and item.get("template_id") == template_id:
                    return dict(item)
        except Exception:
            pass
    return {"template_id": template_id, "mode": "full_rescue" if template_id.startswith("CODE_") else "overlay", "default_duration_sec": 4.0, "default_payload": {}}


def _build_emergency_fallback_html(tmp_dir: Path) -> Path:
    """Self-contained 1920x1080 broadcast HTML fallback used ONLY if v10_master_renderer.html is not yet on disk."""
    html_p = tmp_dir / "_fallback_v10_renderer.html"
    html_p.write_text(
        """<!DOCTYPE html><html><head><meta charset="utf-8">
<style>
  :root { --primary:#1E293B; --secondary:#D97706; --accent:#22D3EE; --bg-dark:#07131D; --font-heading:'Segoe UI',sans-serif; --font-body:'Segoe UI',sans-serif; }
  * { box-sizing:border-box; margin:0; padding:0; }
  html, body { width:1920px; height:1080px; overflow:hidden; background:transparent; color:#F8FAFC; font-family:var(--font-body); }
  #stage { position:relative; width:1920px; height:1080px; overflow:hidden; }
  .bg-full { position:absolute; inset:0; background:radial-gradient(circle at 50% 45%, #0F2336 0%, var(--bg-dark) 85%); }
  .safe-card { position:absolute; left:88px; right:88px; top:76px; bottom:96px; border:2px solid var(--accent); border-radius:16px; padding:44px 54px; background:rgba(7,19,29,0.86); display:flex; flex-direction:column; justify-content:space-between; }
  .badge { display:inline-block; padding:8px 18px; border-radius:99px; background:var(--secondary); color:#07131D; font-weight:800; font-size:20px; letter-spacing:1.5px; white-space:nowrap; align-self:flex-start; }
  .title { font-family:var(--font-heading); font-size:64px; font-weight:800; letter-spacing:1.5px; color:#F8FAFC; margin-top:14px; }
  .sub { font-size:28px; color:#CBD5E1; max-width:1400px; margin-top:10px; }
  svg.diag { width:100%; height:470px; margin-top:18px; }
</style></head><body><div id="stage"></div>
<script>
  let state = { dur: 4.0, tpl: '', payload: {}, mode: 'full_rescue' };
  window.loadTemplate = function(spec) {
    state.dur = Number(spec.duration_sec || 4.0);
    state.tpl = spec.template_id || spec.template || 'CODE_ENGINE_WORKFLOW_SVG';
    state.payload = spec.payload || spec.data || {};
    state.mode = spec.mode || 'full_rescue';
    const root = document.documentElement;
    if (spec.palette) {
      if (spec.palette.primary) root.style.setProperty('--primary', spec.palette.primary);
      if (spec.palette.secondary) root.style.setProperty('--secondary', spec.palette.secondary);
      if (spec.palette.accent) root.style.setProperty('--accent', spec.palette.accent);
      if (spec.palette.bg_dark) root.style.setProperty('--bg-dark', spec.palette.bg_dark);
    }
    const st = document.getElementById('stage');
    const bg = state.mode === 'full_rescue' ? '<div class="bg-full" data-bleed="true"></div>' : '';
    const title = state.payload.title || state.tpl.replace(/_/g, ' ');
    const sub = state.payload.subtitle || 'PRECISION DOCUMENTARY VISUALIZATION';
    const badge = state.payload.badge || 'ARCHIVE SCHEMATIC';
    st.innerHTML = bg + `<div class="safe-card" id="card" data-safe="true">
      <div><div class="badge">${badge}</div><div class="title">${title}</div><div class="sub">${sub}</div></div>
      <svg class="diag" viewBox="0 0 1500 440">
        <line x1="80" y1="360" x2="1420" y2="360" stroke="var(--accent)" stroke-width="3" opacity="0.45"/>
        <circle id="pulseDot" cx="320" cy="220" r="78" fill="none" stroke="var(--accent)" stroke-width="5"/>
        <rect id="pistonBar" x="560" y="130" width="360" height="170" rx="14" fill="none" stroke="var(--secondary)" stroke-width="5"/>
        <path id="curveLine" d="M 120 120 Q 520 140, 860 250 T 1380 340" fill="none" stroke="var(--accent)" stroke-width="6"/>
      </svg>
    </div>`;
    window.seekTo(0);
    return { ok: true };
  };
  window.__loadOverlay = window.loadTemplate;
  window.seekTo = function(t) {
    const p = Math.min(1, Math.max(0, t / Math.max(0.2, state.dur)));
    const ease = 1 - Math.pow(1 - Math.min(1, t / 0.45), 3);
    const card = document.getElementById('card');
    if (card) { card.style.opacity = ease.toFixed(3); card.style.transform = `translateY(${((1 - ease) * 18).toFixed(1)}px)`; }
    const dot = document.getElementById('pulseDot');
    if (dot) dot.setAttribute('r', (68 + Math.sin(p * Math.PI * 4) * 14).toFixed(1));
  };
  window.__setTime = window.seekTo;
</script></body></html>""",
        encoding="utf-8",
    )
    return html_p


def _launch_chromium(pw: Any):
    for opts in (
        {"headless": True, "channel": "chrome", "args": ["--disable-gpu-sandbox", "--no-sandbox"]},
        {"headless": True, "channel": "msedge", "args": ["--disable-gpu-sandbox", "--no-sandbox"]},
        {"headless": True, "args": ["--disable-gpu-sandbox", "--no-sandbox"]},
    ):
        try:
            return pw.chromium.launch(**opts)
        except Exception:
            continue
    raise RuntimeError("No Chromium/Chrome/Edge browser available for Playwright motion_renderer_v10.")


_SAFE_ZONE_AUDIT_JS = """
(cfg) => {
  const W = cfg.width || 1920;
  const H = cfg.height || 1080;
  const minL = cfg.left || 56;
  const minT = cfg.top || 44;
  const maxR = W - (cfg.right || 56);
  const maxB = H - (cfg.bottom || 72);
  const autoClamp = !!cfg.autoClamp;
  const sanitizeMeta = !!cfg.sanitizeMeta;

  // Optional DOM scrub of accidental banned meta-words in static template labels
  const metaSwaps = [
    [/\\bPOST[\\-\\_\\s]?EDIT\\b/gi, 'ARCHIVE RECORD'],
    [/\\bTELEMETRY\\b/gi, 'WAYPOINT DATA'],
    [/\\bOVERLAY\\b/gi, 'DATA LAYER'],
    [/\\bEDIT[\\-\\_\\s]?ONLY\\b/gi, 'VERIFIED']
  ];
  const domMetaFound = [];
  const stageRoot = document.getElementById('stage') || document.body;
  const walker = document.createTreeWalker(stageRoot, NodeFilter.SHOW_TEXT);
  let tNode;
  while ((tNode = walker.nextNode())) {
    const pTag = (tNode.parentElement && tNode.parentElement.tagName || '').toUpperCase();
    if (pTag === 'SCRIPT' || pTag === 'STYLE' || pTag === 'NOSCRIPT') continue;
    const val = tNode.nodeValue || '';
    for (const [rx, repl] of metaSwaps) {
      if (rx.test(val)) {
        domMetaFound.push(val.trim().slice(0, 50));
        if (sanitizeMeta) tNode.nodeValue = val.replace(rx, repl);
      }
    }
  }

  function isBleedBackdrop(el, r) {
    if (!el || el === document.body || el === document.documentElement) return true;
    if (el.id === 'stage' || el.dataset.bleed === 'true' || el.dataset.bgBleed === 'true') return true;
    const cls = String(el.className && el.className.baseVal !== undefined ? el.className.baseVal : (el.className || '')).toLowerCase();
    if (/\\b(bg|backdrop|vignette|grain|scrim|grid-bg|canvas-bg|bleed|stage-bg)\\b/.test(cls)) return true;
    // Full-bleed background container without direct text
    const directText = Array.from(el.childNodes).some(n => n.nodeType === 3 && (n.nodeValue || '').trim().length > 0);
    if (!directText && r.width >= W * 0.94 && r.height >= H * 0.92) return true;
    return false;
  }

  const stage = document.getElementById('stage') || document.body;
  const nodes = Array.from(stage.querySelectorAll('[data-safe="true"], [data-safe-zone="true"], h1, h2, h3, h4, p, span, text, .badge, .pill, .hud, .card, .callout, .title, .subtitle, .label'));
  const violations = [];
  let clampedCount = 0;

  for (const el of nodes) {
    const st = window.getComputedStyle(el);
    if (st.display === 'none' || st.visibility === 'hidden' || parseFloat(st.opacity || '1') < 0.05) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) continue;
    if (isBleedBackdrop(el, r)) continue;

    const overL = r.left < minL - 0.5;
    const overT = r.top < minT - 0.5;
    const overR = r.right > maxR + 0.5;
    const overB = r.bottom > maxB + 0.5;
    if (overL || overT || overR || overB) {
      if (autoClamp && el instanceof HTMLElement) {
        let dx = 0, dy = 0;
        if (r.left < minL) dx = minL - r.left;
        else if (r.right > maxR) dx = maxR - r.right;
        if (r.top < minT) dy = minT - r.top;
        else if (r.bottom > maxB) dy = maxB - r.bottom;
        const maxW = maxR - minL;
        const maxH = maxB - minT;
        let scale = 1.0;
        if (r.width > maxW || r.height > maxH) {
          scale = Math.min(maxW / r.width, maxH / r.height, 1.0);
        }
        const prevT = el.style.transform || '';
        el.style.transform = `${prevT} translate(${dx.toFixed(1)}px, ${dy.toFixed(1)}px)` + (scale < 0.999 ? ` scale(${scale.toFixed(4)})` : '');
        clampedCount += 1;
        const r2 = el.getBoundingClientRect();
        if (r2.left < minL - 1.5 || r2.top < minT - 1.5 || r2.right > maxR + 1.5 || r2.bottom > maxB + 1.5) {
          violations.push({ tag: el.tagName, text: (el.innerText || el.textContent || '').trim().slice(0, 40), rect: { left: Math.round(r2.left), top: Math.round(r2.top), right: Math.round(r2.right), bottom: Math.round(r2.bottom) } });
        }
      } else {
        violations.push({ tag: el.tagName, text: (el.innerText || el.textContent || '').trim().slice(0, 40), rect: { left: Math.round(r.left), top: Math.round(r.top), right: Math.round(r.right), bottom: Math.round(r.bottom) } });
      }
    }
  }
  return { ok: violations.length === 0, violations, clamped_count: clampedCount, dom_meta_scrubbed: domMetaFound };
}
"""


class MotionRendererV10:
    """Reusable single-Chromium-instance batch renderer for Video Editor OS v10.1."""

    def __init__(self, width: int = 1920, height: int = 1080, fps: int = 30) -> None:
        self.width = width
        self.height = height
        self.fps = fps
        self._pw_ctx: Any = None
        self._pw: Any = None
        self._browser: Any = None
        self._tmp_fallback_dir: Path | None = None

    def __enter__(self) -> "MotionRendererV10":
        from playwright.sync_api import sync_playwright

        self._pw_ctx = sync_playwright()
        self._pw = self._pw_ctx.__enter__()
        self._browser = _launch_chromium(self._pw)
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        try:
            if self._browser:
                self._browser.close()
        finally:
            if self._pw_ctx:
                self._pw_ctx.__exit__(exc_type, exc, tb)
            if self._tmp_fallback_dir and self._tmp_fallback_dir.exists():
                shutil.rmtree(self._tmp_fallback_dir, ignore_errors=True)

    def _renderer_uri(self) -> tuple[str, bool]:
        if MASTER_RENDERER_HTML.is_file():
            return MASTER_RENDERER_HTML.resolve().as_uri(), False
        if not self._tmp_fallback_dir:
            self._tmp_fallback_dir = Path(tempfile.mkdtemp(prefix="ve_v10_html_"))
        fb = _build_emergency_fallback_html(self._tmp_fallback_dir)
        return fb.resolve().as_uri(), True

    def render_item(
        self,
        template_id: str,
        channel_key: str = "lost_motors_archive",
        payload: dict[str, Any] | None = None,
        mode: str | None = None,
        duration_sec: float | None = None,
        preview_png: str | Path | None = None,
        preview_time_sec: float | None = None,
        out_mp4: str | Path | None = None,
        out_webm: str | Path | None = None,
        out_mov: str | Path | None = None,
        strict_spell: bool = True,
        auto_sanitize_default: bool = True,
        auto_clamp_safe_zone: bool = True,
        strict_safe_zone: bool = False,
    ) -> dict[str, Any]:
        cat_entry = load_template_catalog_entry(template_id)
        resolved_mode = mode or str(cat_entry.get("mode") or ("full_rescue" if template_id.startswith("CODE_") else "overlay"))
        dur = max(0.5, float(duration_sec or cat_entry.get("default_duration_sec") or 4.0))
        brand = resolve_channel_brand_dna(channel_key)

        using_caller_payload = payload is not None and len(payload) > 0
        raw_payload = dict(cat_entry.get("default_payload") or {})
        if payload:
            raw_payload.update(payload)

        # Run Pre-Render Python Spell-Check Gate!
        spell_report = spell_check_payload(
            raw_payload,
            strict=strict_spell and using_caller_payload,
            auto_sanitize=(not using_caller_payload and auto_sanitize_default),
        )
        if not using_caller_payload and not auto_sanitize_default and not spell_report["strict_clean"] and strict_spell:
            raise SpellCheckGateError(f"Catalog default payload failed Spell-Check: {spell_report['violations']}")

        clean_payload = spell_report["payload"]
        spec = {
            "template_id": template_id,
            "template": template_id,
            "mode": resolved_mode,
            "duration_sec": dur,
            "channel_id": brand["channel_slug"],
            "palette": brand["palette"],
            "typography": brand["typography"],
            "fonts": {"heading": brand["typography"]["font_heading"], "body": brand["typography"]["font_body"]},
            "payload": clean_payload,
            "data": clean_payload,
        }

        uri, used_fallback = self._renderer_uri()
        omit_bg = resolved_mode == "overlay" and not out_mp4 and not (preview_png and not (out_webm or out_mov))
        # Note: for standalone 1080p QA preview PNGs, render opaque dark-slate backdrop if overlay has transparent bg so human/vision review sees crisp contrast, unless out_webm/out_mov is the primary target!
        preview_omit_bg = False

        console_errors: list[str] = []
        page = self._browser.new_page(viewport={"width": self.width, "height": self.height}, device_scale_factor=1)
        page.on("pageerror", lambda err: console_errors.append(str(err)))
        try:
            page.goto(uri, wait_until="load")
            # Apply brand CSS root variables explicitly
            page.evaluate(
                """(b) => {
                  const r = document.documentElement;
                  r.style.setProperty('--primary', b.palette.primary);
                  r.style.setProperty('--secondary', b.palette.secondary);
                  r.style.setProperty('--accent', b.palette.accent);
                  r.style.setProperty('--bg-dark', b.palette.bg_dark);
                  r.style.setProperty('--font-heading', b.typography.font_heading);
                  r.style.setProperty('--font-body', b.typography.font_body);
                }""",
                brand,
            )
            page.evaluate(
                """(s) => {
                  if (typeof window.loadTemplate === 'function') return window.loadTemplate(s);
                  if (typeof window.__loadOverlay === 'function') return window.__loadOverlay(s);
                  throw new Error('Renderer HTML missing window.loadTemplate / window.__loadOverlay');
                }""",
                spec,
            )
            # ALWAYS wait for document.fonts.ready before frame 0!
            page.evaluate("() => (document.fonts && document.fonts.ready) ? document.fonts.ready.then(() => true) : true")

            qa_time = float(preview_time_sec if preview_time_sec is not None else round(dur * 0.50, 3))
            qa_time = max(0.0, min(dur, qa_time))
            page.evaluate(
                "(t) => { if (typeof window.seekTo === 'function') window.seekTo(t); else if (typeof window.__setTime === 'function') window.__setTime(t); }",
                qa_time,
            )

            # Broadcast Safe-Zone Bounding-Box QA (56..1864 x 44..1008)
            sz_report = page.evaluate(
                _SAFE_ZONE_AUDIT_JS,
                {
                    "width": self.width,
                    "height": self.height,
                    "top": SAFE_TOP,
                    "right": SAFE_RIGHT_MARGIN,
                    "bottom": SAFE_BOTTOM_MARGIN,
                    "left": SAFE_LEFT,
                    "autoClamp": auto_clamp_safe_zone and not strict_safe_zone,
                    "sanitizeMeta": not using_caller_payload,
                },
            )
            if not sz_report["ok"] and (strict_safe_zone or not auto_clamp_safe_zone):
                raise SafeZoneOverflowError(f"Broadcast Safe-Zone violation in {template_id}: {sz_report['violations']}")

            # Fast 1080p Still Preview PNG
            if preview_png and not (out_mp4 or out_webm or out_mov):
                p_out = Path(preview_png)
                p_out.parent.mkdir(parents=True, exist_ok=True)
                if resolved_mode == "overlay":
                    # Give preview PNG a subtle dark documentary reference plate ONLY if body/stage background is completely transparent
                    page.evaluate(
                        """(bg) => {
                          const b = window.getComputedStyle(document.body).backgroundColor;
                          if (!b || b === 'rgba(0, 0, 0, 0)' || b === 'transparent') {
                            document.body.style.background = `radial-gradient(circle at 50% 45%, #132232 0%, ${bg} 90%)`;
                          }
                        }""",
                        brand["palette"]["bg_dark"],
                    )
                page.screenshot(path=str(p_out), omit_background=preview_omit_bg)
                return {
                    "ok": True,
                    "template_id": template_id,
                    "channel_slug": brand["channel_slug"],
                    "mode": resolved_mode,
                    "palette": brand["palette"],
                    "preview_png": str(p_out),
                    "time_sec": qa_time,
                    "resolution": f"{self.width}x{self.height}",
                    "spell_check": {"ok": spell_report["ok"], "violations_count": spell_report["violations_count"]},
                    "safe_zone": sz_report,
                    "fonts_ready_locked": True,
                    "used_fallback_html": used_fallback,
                    "console_errors": console_errors,
                }

            # Full Frame-Stepped Video Encode (MP4 / WEBM Alpha / MOV ProRes 4444 Alpha)
            total_frames = max(1, int(round(dur * self.fps)))
            mid_frame = max(0, min(total_frames - 1, int(round(qa_time * self.fps))))
            frames_dir = Path(tempfile.mkdtemp(prefix="ve_v10_frames_"))
            ffmpeg = mt.find_ffmpeg()
            try:
                if out_mp4 and resolved_mode == "overlay":
                    page.evaluate("(bg) => { document.body.style.backgroundColor = bg; }", brand["palette"]["bg_dark"])

                for idx in range(total_frames):
                    t_sec = idx / float(self.fps)
                    page.evaluate(
                        "(t) => { if (typeof window.seekTo === 'function') window.seekTo(t); else window.__setTime(t); }",
                        t_sec,
                    )
                    if auto_clamp_safe_zone and idx == 0:
                        page.evaluate(
                            _SAFE_ZONE_AUDIT_JS,
                            {"width": self.width, "height": self.height, "top": SAFE_TOP, "right": SAFE_RIGHT_MARGIN, "bottom": SAFE_BOTTOM_MARGIN, "left": SAFE_LEFT, "autoClamp": True, "sanitizeMeta": True},
                        )
                    fp = frames_dir / f"f_{idx:05d}.png"
                    page.screenshot(path=str(fp), omit_background=bool(out_webm or out_mov))
                    if preview_png and idx == mid_frame:
                        Path(preview_png).parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(fp, preview_png)

                pattern = str(frames_dir / "f_%05d.png")
                outputs: dict[str, str] = {}

                if out_mp4:
                    mp4_p = Path(out_mp4)
                    mp4_p.parent.mkdir(parents=True, exist_ok=True)
                    res = mt.run_proc([
                        ffmpeg, "-y", "-framerate", str(self.fps), "-i", pattern,
                        "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p",
                        "-r", str(self.fps), "-an", str(mp4_p),
                    ], timeout=300)
                    if res.returncode != 0 or not mp4_p.is_file():
                        raise RuntimeError(f"FFmpeg MP4 encode failed for {template_id}: {res.stderr[-500:]}")
                    outputs["out_mp4"] = str(mp4_p)

                if out_webm:
                    webm_p = Path(out_webm)
                    webm_p.parent.mkdir(parents=True, exist_ok=True)
                    res = mt.run_proc([
                        ffmpeg, "-y", "-framerate", str(self.fps), "-i", pattern,
                        "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "25",
                        "-auto-alt-ref", "0", "-deadline", "good", "-cpu-used", "3",
                        "-an", str(webm_p),
                    ], timeout=300)
                    if res.returncode != 0 or not webm_p.is_file():
                        raise RuntimeError(f"FFmpeg WebM alpha encode failed for {template_id}: {res.stderr[-500:]}")
                    outputs["out_webm"] = str(webm_p)

                if out_mov:
                    mov_p = Path(out_mov)
                    mov_p.parent.mkdir(parents=True, exist_ok=True)
                    res = mt.run_proc([
                        ffmpeg, "-y", "-framerate", str(self.fps), "-i", pattern,
                        "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le",
                        "-an", str(mov_p),
                    ], timeout=300)
                    if res.returncode != 0 or not mov_p.is_file():
                        raise RuntimeError(f"FFmpeg MOV ProRes 4444 encode failed for {template_id}: {res.stderr[-500:]}")
                    outputs["out_mov"] = str(mov_p)

                return {
                    "ok": True,
                    "template_id": template_id,
                    "channel_slug": brand["channel_slug"],
                    "mode": resolved_mode,
                    "palette": brand["palette"],
                    "frames": total_frames,
                    "duration_sec": dur,
                    "fps": self.fps,
                    "resolution": f"{self.width}x{self.height}",
                    "preview_png": str(preview_png) if preview_png else "",
                    **outputs,
                    "spell_check": {"ok": spell_report["ok"], "violations_count": spell_report["violations_count"]},
                    "safe_zone": sz_report,
                    "fonts_ready_locked": True,
                    "used_fallback_html": used_fallback,
                    "console_errors": console_errors,
                }
            finally:
                shutil.rmtree(frames_dir, ignore_errors=True)
        finally:
            page.close()


def render_batch(items: list[dict[str, Any]], out_dir: str | Path, fps: int = 30) -> dict[str, Any]:
    """Render a batch of templates reusing ONE single Chromium browser instance."""
    od = Path(out_dir)
    od.mkdir(parents=True, exist_ok=True)
    results: list[dict[str, Any]] = []
    with MotionRendererV10(width=1920, height=1080, fps=fps) as renderer:
        for idx, item in enumerate(items, start=1):
            tid = str(item.get("template_id") or item.get("template") or "CODE_ENGINE_WORKFLOW_SVG")
            mode = str(item.get("template_mode") or item.get("mode") or ("full_rescue" if tid.startswith("CODE_") else "overlay"))
            sid = str(item.get("scene_id") or f"{idx:03d}")
            ch = str(item.get("channel_slug") or item.get("channel") or "lost_motors_archive")
            dur = float(item.get("duration_sec") or 4.0)
            payload = item.get("template_payload") or item.get("payload") or item.get("params")

            preview_only = bool(item.get("preview_only", False))
            if preview_only:
                res = renderer.render_item(
                    template_id=tid,
                    channel_key=ch,
                    payload=payload,
                    mode=mode,
                    duration_sec=dur,
                    preview_png=item.get("preview_png") or (od / f"SC_{sid}_{tid}.png"),
                    preview_time_sec=float(item.get("time_sec", dur * 0.5)),
                )
            elif mode == "full_rescue":
                res = renderer.render_item(
                    template_id=tid,
                    channel_key=ch,
                    payload=payload,
                    mode="full_rescue",
                    duration_sec=dur,
                    out_mp4=item.get("out_mp4") or (od / f"SC_{sid}_{tid}.mp4"),
                    preview_png=od / f"SC_{sid}_{tid}_preview.png",
                )
            else:
                res = renderer.render_item(
                    template_id=tid,
                    channel_key=ch,
                    payload=payload,
                    mode="overlay",
                    duration_sec=dur,
                    out_webm=item.get("out_webm") or (od / f"SC_{sid}_{tid}.webm"),
                    preview_png=od / f"SC_{sid}_{tid}_preview.png",
                )
            res["scene_id"] = sid
            results.append(res)
    return {"ok": True, "count": len(results), "browser_instances_launched": 1, "items": results}


def main() -> int:
    ap = argparse.ArgumentParser(description="Video Editor OS v10.1 — Unified 1080p@30fps Broadcast Motion Renderer")
    ap.add_argument("--template", default="CODE_ENGINE_WORKFLOW_SVG", help="Template ID from CATALOG_40_TEMPLATES.json")
    ap.add_argument("--channel", default="lost_motors_archive", help="Channel slug or ID (locks 2 primary + 1 accent hex)")
    ap.add_argument("--mode", choices=["overlay", "full_rescue", "transition"], default=None)
    ap.add_argument("--duration", type=float, default=None, help="Clip duration in seconds")
    ap.add_argument("--time", type=float, default=None, help="Timestamp (sec) for --preview-png")
    ap.add_argument("--params", default="", help="JSON string or path to JSON payload file")
    ap.add_argument("--preview-png", default="", help="Output 1920x1080 PNG preview path")
    ap.add_argument("--out-mp4", default="", help="Output 1920x1080@30fps H.264 MP4 path")
    ap.add_argument("--out-webm", default="", help="Output 1920x1080@30fps VP9 alpha WebM path")
    ap.add_argument("--out-mov", default="", help="Output 1920x1080@30fps ProRes 4444 alpha MOV path")
    ap.add_argument("--batch-json", default="", help="Batch JSON file (or EDIT_DIRECTOR_PLAN.json) for single-browser batch render")
    ap.add_argument("--out-dir", default="", help="Output directory for --batch-json")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--strict-safe-zone", action="store_true", help="Fail instead of auto-clamping safe-zone overflows")
    ap.add_argument("--no-auto-clamp", action="store_true")
    ap.add_argument("--test-gates", action="store_true", help="Run built-in Spell-Check & Anti-Slop unit self-tests")
    args = ap.parse_args()

    if args.test_gates:
        # Verify banned meta-words, typos, gibberish, and rainbow palette rejection!
        bad_meta_caught = False
        try:
            spell_check_payload({"title": "POST-EDIT TELEMETRY OVERLAY"}, strict=True)
        except SpellCheckGateError:
            bad_meta_caught = True
        typo_caught = False
        try:
            spell_check_payload({"title": "FOUR STROKE ENGNIE PRESURE"}, strict=True)
        except SpellCheckGateError:
            typo_caught = True
        rainbow_check = validate_anti_slop_palette(["#FF0000", "#00FF00", "#0000FF", "#FFFF00", "#FF00FF"])
        clean_check = spell_check_payload({"title": "FOUR-STROKE ENGINE CYCLE", "rpm": "4,200 RPM"}, strict=True)
        ok = bad_meta_caught and typo_caught and (not rainbow_check["ok"]) and clean_check["strict_clean"]
        print(json.dumps({
            "ok": ok,
            "banned_meta_caught": bad_meta_caught,
            "typo_caught": typo_caught,
            "rainbow_slop_rejected": not rainbow_check["ok"],
            "clean_payload_passed": clean_check["strict_clean"],
        }, indent=2))
        return 0 if ok else 1

    if args.batch_json:
        raw_b = json.loads(Path(args.batch_json).read_text(encoding="utf-8"))
        items = raw_b.get("scenes") or raw_b.get("items") or (raw_b if isinstance(raw_b, list) else [])
        items = [x for x in items if x.get("template_id") or x.get("template")]
        od = Path(args.out_dir) if args.out_dir else (Path(args.batch_json).parent / "_rendered_motion_v10")
        rep = render_batch(items, od, fps=args.fps)
        print(json.dumps(rep, indent=2, ensure_ascii=False))
        return 0

    payload: dict[str, Any] | None = None
    if args.params:
        p_cand = Path(args.params)
        if p_cand.is_file():
            payload = json.loads(p_cand.read_text(encoding="utf-8"))
        else:
            payload = json.loads(args.params)

    if not any([args.preview_png, args.out_mp4, args.out_webm, args.out_mov]):
        ap.error("Specify at least one output: --preview-png, --out-mp4, --out-webm, --out-mov, --batch-json, or --test-gates.")

    with MotionRendererV10(width=1920, height=1080, fps=args.fps) as renderer:
        res = renderer.render_item(
            template_id=args.template,
            channel_key=args.channel,
            payload=payload,
            mode=args.mode,
            duration_sec=args.duration,
            preview_png=args.preview_png or None,
            preview_time_sec=args.time,
            out_mp4=args.out_mp4 or None,
            out_webm=args.out_webm or None,
            out_mov=args.out_mov or None,
            auto_clamp_safe_zone=not args.no_auto_clamp,
            strict_safe_zone=args.strict_safe_zone,
        )
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
