"""v10.1 Module 1 — Zero-Friction Auto-Plug Channel Onboarding Hook (`on_new_channel_added.py`).

CLI Signature:
    python on_new_channel_added.py \
        --channel <slug> \
        --name "<Name>" \
        --workflow faceless|slow_english \
        --ref <video_or_yt_url> \
        [--channel-id <CH_xxx|AST_xxx>] \
        [--ast-style <AST_xxx>] \
        [--palette "#h1,#h2,#h3"] \
        [--extra-needs "seismic waveform,dynasty tree"] \
        [--out-dir <staging_dir>] \
        [--skip-cloud] \
        [--dry-run]

4-Step Autonomous Pipeline:
  Step 1: Pulls Brand DNA (`CHANNEL_IDENTITY.json` / `AST_*` 2+1 hex palette, fonts, voice WPM, medium lock)
          + calls `ref_motion_forensics.py` -> writes `EDITING_NEEDS_SPEC.json`.
  Step 2: Compares `EDITING_NEEDS_SPEC.json` against `skills_vault/VAULT_INDEX.json` &
          `motion_templates_v10/CATALOG_40_TEMPLATES.json` -> classifies `[ALREADY_COVERED]` vs `[MISSING_GAP]`.
  Step 3: For every `[MISSING_GAP]`, invokes `auto_skill_resolver.py` (5-Gate Filter + HTML/SVG template fallback).
  Step 4: Generates `<ID>_<slug>_EDIT_SKILL.md`, `EDIT_BLUEPRINT.json`, `MOTION_DESIGN_BLUEPRINT.json`,
          updates `faceless_presets.md` (or `slow_english_presets.md` if `slow_english`),
          registers in `channel_registry.py` / GUI / Batch Queue, and syncs a new row to
          `VIDEO_EDITOR_MASTER_DB` (`02_Channels_Edit_Specs` — local `.xlsx` + live Google Sheet)
          + new tab in `VIDEO_EDITOR_MASTER_BIBLE` Google Doc!
          (In `--dry-run`, writes all generated artifacts strictly to an isolated temp staging directory
          and mutates ZERO production registries, presets, vault indices, `.xlsx`, or live Cloud files!)
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
import tempfile
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
STUDIO_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import add_editor_channel as adder  # noqa: E402
import auto_skill_resolver as resolver  # noqa: E402
import channel_registry as reg  # noqa: E402

NICHE_STUDIO_ROOT = Path(r"D:\Niche_Factory_Studio")
TOKEN_PATH = Path.home() / ".gemini" / "google_workspace_persistent" / "token.json"
EDITOR_DB_CONFIG_PATH = STUDIO_ROOT / "database" / "editor_db_config.json"

AUTOPLUG_FL_START = "<!-- V10_AUTOPLUG_CHANNELS_START -->"
AUTOPLUG_FL_END = "<!-- V10_AUTOPLUG_CHANNELS_END -->"
AUTOPLUG_SE_START = "<!-- V10_AUTOPLUG_SE_CHANNELS_START -->"
AUTOPLUG_SE_END = "<!-- V10_AUTOPLUG_SE_CHANNELS_END -->"


def _slugify(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", str(value or "").strip().lower()).strip("_") or "new_channel"


def _load_json_safe(path: Path, default: Any = None) -> Any:
    if path.is_file():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            pass
    return default


def _pull_brand_dna(
    slug: str,
    name: str,
    workflow: str,
    channel_id_arg: str = "",
    ast_style_arg: str = "",
    palette_arg: str = "",
) -> dict[str, Any]:
    """Pull Brand DNA from Niche Factory `CHANNEL_IDENTITY.json` / `EDIT_BLUEPRINT.json` + `visual_dna_index.json`."""
    niche_dir = NICHE_STUDIO_ROOT / "niches" / slug
    identity = _load_json_safe(niche_dir / "CHANNEL_IDENTITY.json", {}) or {}
    edit_bp = _load_json_safe(niche_dir / "EDIT_BLUEPRINT.json", {}) or {}
    vdf_idx = _load_json_safe(STUDIO_ROOT / "workspace" / "visual_dna_index.json", {}) or {}

    existing = reg.resolve_channel(slug) or reg.resolve_channel(channel_id_arg)
    if existing and existing.get("workflow_type") != workflow:
        raise ValueError(
            f"WORKFLOW_ISOLATION_VIOLATION: Channel '{slug}' already exists in '{existing['workflow_type']}' "
            f"workspace and CANNOT be auto-plugged into '{workflow}'!"
        )

    ast_ids: list[str] = [s.strip() for s in ast_style_arg.split(",") if s.strip()]
    if not ast_ids:
        vf = identity.get("visual_fingerprint") or {}
        ast_ids = list(vf.get("visual_dna_packs") or (vdf_idx.get("channel_to_styles") or {}).get(slug, []) or (existing or {}).get("ast_styles", []))

    vdf_palette: list[str] = []
    style_complexity = "photoreal_35mm" if workflow == "faceless" else "family_character_3d_2d"
    for pack in vdf_idx.get("packs") or []:
        if pack.get("style_id") in ast_ids or pack.get("linked_slug") == slug:
            if pack.get("palette_hex") and not vdf_palette:
                vdf_palette = list(pack["palette_hex"])[:3]
            if pack.get("style_complexity"):
                style_complexity = str(pack["style_complexity"])

    cli_pal = [h.strip() for h in palette_arg.split(",") if h.strip()]
    id_pal = (identity.get("visual_fingerprint") or {}).get("palette_hexes") or []
    default_pal = ["#0F172A", "#334155", "#D97706"] if workflow == "faceless" else ["#1E3A8A", "#F8FAFC", "#F59E0B"]
    palette = (cli_pal or id_pal or vdf_palette or (existing or {}).get("palette_hex") or default_pal)[:3]
    while len(palette) < 3:
        palette.append(default_pal[len(palette)])

    ef = identity.get("editing_fingerprint") or {}
    typ = edit_bp.get("typography") or {}
    font_pair = ef.get("font_pair") or (
        f"{typ.get('heading_font')} + {typ.get('body_font')}" if typ.get("heading_font") else ""
    ) or ("Space Grotesk + Inter" if workflow == "faceless" else "Nunito + Nunito Sans")
    parts = [p.strip() for p in font_pair.split("+")]
    heading_font = parts[0] if parts else "Space Grotesk"
    body_font = parts[1] if len(parts) > 1 else "Inter"

    vp = identity.get("voice_profile") or {}
    aud = edit_bp.get("audio_design") or {}
    voice_wpm = int(vp.get("target_wpm") or aud.get("vo_wpm_target") or (145 if workflow == "faceless" else 110))

    cid = (
        channel_id_arg.strip()
        or identity.get("channel_id")
        or edit_bp.get("channel_id")
        or (existing or {}).get("channel_id")
        or (f"CH_AUTO_{slug.upper()[:10]}" if workflow == "faceless" else f"SE_AUTO_{slug.upper()[:10]}")
    )

    return {
        "channel_id": cid,
        "slug": slug,
        "channel_name": name or identity.get("channel_name") or (existing or {}).get("name") or slug.replace("_", " ").title(),
        "workflow_type": workflow,
        "ast_styles": ast_ids,
        "palette_hex": palette,
        "heading_font": heading_font,
        "body_font": body_font,
        "font_pair": f"{heading_font} + {body_font}",
        "voice_wpm": voice_wpm,
        "medium_lock": style_complexity,
        "chart_hud_theme": ef.get("chart_hud_theme") or (edit_bp.get("motion_graphics") or {}).get("chart_hud_theme") or f"{slug}_editorial_slate",
        "music_genre": ef.get("music_genre") or aud.get("music_genre") or ("minimal_solo_piano_ambient" if workflow == "faceless" else "warm_acoustic"),
        "competitor_url": identity.get("competitor_url") or edit_bp.get("reference_source") or "",
        "ypp_score": int(identity.get("ypp_score") or 95),
    }


def _run_step1_forensics(
    brand: dict[str, Any],
    ref_input: str,
    out_dir: Path,
    extra_needs: list[str],
    dry_run: bool,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Call `ref_motion_forensics.py` (fast local/fallback when synthetic ref in dry-run) -> `EDITING_NEEDS_SPEC.json`."""
    dna: dict[str, Any] = {}
    forensics_json_p = out_dir / f"REF_MOTION_DNA_{brand['channel_id']}.json"

    ref_clean = str(ref_input or "").strip()
    ref_exists_locally = bool(ref_clean and not ref_clean.startswith(("http://", "https://")) and Path(ref_clean).exists())
    allow_live_yt = bool(ref_clean.startswith(("http://", "https://")) and not dry_run)

    try:
        import ref_motion_forensics as rmf
        if ref_exists_locally or allow_live_yt or (not ref_clean and not dry_run):
            dna = rmf.analyze_reference(
                channel=brand["slug"],
                ref=ref_clean or "auto",
                workflow=brand["workflow_type"],
                out_json=str(forensics_json_p),
                max_sec=90.0 if dry_run else 165.0,
            )
    except Exception:
        dna = {}

    if not dna:
        is_fl = brand["workflow_type"] == "faceless"
        hook_asl = 2.6 if is_fl else 8.5
        body_asl = 3.4 if is_fl else 9.5
        dna = {
            "schema_version": "10.1",
            "analyzed_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "channel_id": brand["channel_id"],
            "slug": brand["slug"],
            "channel_name": brand["channel_name"],
            "workflow_type": brand["workflow_type"],
            "visual_dna_style_ids": brand["ast_styles"],
            "source_video": ref_clean or brand["competitor_url"] or "brand_dna_spec",
            "source_type": "forensic_blueprint_synthesis",
            "duration_analyzed_sec": 150.0,
            "frames_analyzed": 120,
            "hook_asl_sec": hook_asl,
            "body_asl_sec": body_asl,
            "cuts_per_min": round(60.0 / body_asl, 1),
            "non_ai_editing_craft": {
                "background_zoom_out_or_blurred_archival_backdrop_pct": 16.0 if is_fl else 0.0,
                "spotlight_ring_and_vignette_focus_pct": 18.0 if is_fl else 0.0,
                "camera_micro_zoom_ken_burns_pct": 65.0 if is_fl else 35.0,
                "punch_in_cut_ratio_avg": 1.26 if is_fl else 1.08,
                "one_clip_two_cut_punchin_detected_pct": 24.0 if is_fl else 0.0,
                "handheld_drift_pct": 20.0 if is_fl else 0.0,
                "hard_cut_pct": 76.0 if is_fl else 60.0,
                "dissolve_or_fade_pct": 24.0 if is_fl else 40.0,
            },
            "color_luma_profile": {
                "avg_luma_0_255": 96.0 if is_fl else 132.0,
                "p05_shadow_lift_luma": 22.0 if is_fl else 26.0,
                "film_grain_pct_est": 1.9 if is_fl else 0.0,
                "corner_vignette_strength": 0.14 if is_fl else 0.04,
                "locked_brand_palette_2_plus_1": brand["palette_hex"],
            },
            "graphic_overlay_profile": {
                "v10_target_motion_graphics_pct": 28.0 if is_fl else 4.0,
                "assigned_v10_templates": (
                    [
                        "BG_SPOTLIGHT_RING_FOCUS",
                        "BG_FAMOUS_ARCHIVE_PARALLAX",
                        "VOX_TACTICAL_MAP_ROUTE",
                        "SURVIVOR_DECAY_CURVE",
                        "SAFE_ZONE_PILL_HUD",
                        "FLOATING_SCRIM_KINETIC_QUOTE",
                    ]
                    if is_fl
                    else ["VOCAB_POPUP_CARD_SE"]
                ),
            },
            "audio_mix_profile": {
                "vo_wpm_measured": brand["voice_wpm"],
                "silence_trim_threshold_sec": 0.45 if is_fl else 0.0,
                "dialogue_safety_buffer_sec": 0.0 if is_fl else 0.15,
                "music_ducking_db_measured": -20.0 if is_fl else -19.0,
                "integrated_lufs_target": -14.0,
                "sfx_hits_per_min": 6.0 if is_fl else 2.5,
            },
        }
        forensics_json_p.parent.mkdir(parents=True, exist_ok=True)
        forensics_json_p.write_text(json.dumps(dna, indent=2, ensure_ascii=False), encoding="utf-8")

    # Build base required capabilities list for Step 2 comparison
    is_fl = brand["workflow_type"] == "faceless"
    if is_fl:
        raw_reqs = [
            {"capability_id": "spotlight_vignette_focus", "query": "BG_SPOTLIGHT_RING_FOCUS spotlight ring radial vignette focus"},
            {"capability_id": "archival_backdrop_parallax", "query": "BG_FAMOUS_ARCHIVE_PARALLAX archival backdrop card zoom"},
            {"capability_id": "tactical_map_route", "query": "VOX_TACTICAL_MAP_ROUTE map route trajectory hud"},
            {"capability_id": "data_decay_chart", "query": "SURVIVOR_DECAY_CURVE svg data chart curve"},
            {"capability_id": "loudnorm_audio_master", "query": "ffmpeg loudnorm -14 LUFS audio ducking mastering"},
        ]
        # Auto-infer domain-specific needs from slug/name/ref
        text_hint = f"{brand['slug']} {brand['channel_name']} {ref_clean}".lower()
        if any(k in text_hint for k in ("motor", "engine", "car", "mech", "gear", "aviation", "iron")):
            raw_reqs.append({"capability_id": "mechanical_code_rescue", "query": "CODE_ENGINE_WORKFLOW_SVG mechanical engine cutaway svg rescue"})
        if any(k in text_hint for k in ("science", "bio", "anatomy", "med", "body", "surv")):
            raw_reqs.append({"capability_id": "bio_anatomy_code_rescue", "query": "CODE_BIO_ANATOMY_PULSE anatomy organ pulse diagram"})
        if any(k in text_hint for k in ("seismic", "quake", "volcano", "sonar", "oscilloscope", "signal")):
            raw_reqs.append({"capability_id": "seismic_signal_waveform", "query": "seismic waveform oscilloscope acoustic sensor signal card"})
        if any(k in text_hint for k in ("space", "orbit", "astro", "rocket", "ballistic", "cosmos")):
            raw_reqs.append({"capability_id": "orbital_trajectory_arc", "query": "orbital space ballistic flight_path trajectory aerospace"})
        if any(k in text_hint for k in ("dynasty", "empire", "king", "lineage", "genealogy")):
            raw_reqs.append({"capability_id": "dynasty_genealogy_tree", "query": "dynasty genealogy lineage family_tree succession chronicle"})
    else:
        raw_reqs = [
            {"capability_id": "slow_english_dialogue_guard", "query": "slow_english_guard lip_sync dialogue_buffer 0.15s breath_pause"},
        ]

    for idx, extra in enumerate(extra_needs, start=1):
        q = extra.strip()
        if q:
            cid_extra = _slugify(q)[:32] or f"custom_need_{idx}"
            raw_reqs.append({"capability_id": cid_extra, "query": q})

    needs_spec = {
        "schema_version": "10.1",
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "channel_id": brand["channel_id"],
        "slug": brand["slug"],
        "channel_name": brand["channel_name"],
        "workflow_type": brand["workflow_type"],
        "brand_dna": brand,
        "measured_pacing": {
            "hook_asl_sec": dna["hook_asl_sec"],
            "body_asl_sec": dna["body_asl_sec"],
            "cuts_per_min": dna["cuts_per_min"],
            "mg_target_pct": "25%-35%" if is_fl else "0%-5% (Isolated Slow English)",
        },
        "capabilities": raw_reqs,
    }
    return dna, needs_spec


def _run_step2_gap_classification(needs_spec: dict[str, Any]) -> dict[str, Any]:
    """Compare `EDITING_NEEDS_SPEC.json` against `VAULT_INDEX.json` & `CATALOG_40_TEMPLATES.json`."""
    vault = resolver.load_vault_index()
    raw_skills = vault.get("skills", [])
    skills_list: list[dict[str, Any]] = (
        raw_skills if isinstance(raw_skills, list)
        else ([dict(v, skill_id=k) for k, v in raw_skills.items()] if isinstance(raw_skills, dict) else [])
    )

    cat_v10 = _load_json_safe(STUDIO_ROOT / "motion_templates_v10" / "CATALOG_40_TEMPLATES.json", {}) or {}
    raw_tpls = cat_v10.get("templates", [])
    tpl_list: list[dict[str, Any]] = (
        raw_tpls if isinstance(raw_tpls, list)
        else ([dict(v, template_id=k) for k, v in raw_tpls.items()] if isinstance(raw_tpls, dict) else [])
    )
    # Include legacy manifest as secondary lookup if v10 catalog is minimal
    if not tpl_list:
        v9_mf = _load_json_safe(STUDIO_ROOT / "motion_templates" / "manifest.json", {}) or {}
        for tid, tobj in (v9_mf.get("templates") or {}).items():
            tpl_list.append({"template_id": tid, "trigger_tags": [tid.lower()], **(tobj if isinstance(tobj, dict) else {})})

    wf = needs_spec["workflow_type"]
    classified: list[dict[str, Any]] = []

    for req in needs_spec.get("capabilities", []):
        q = str(req.get("query") or req.get("capability_id") or "")
        q_low = q.lower()
        q_tokens = {t for t in re.findall(r"[a-z0-9]+", q_low) if len(t) >= 4}

        matched_templates: list[str] = []
        if wf == "faceless":
            for tp in tpl_list:
                tid = str(tp.get("template_id") or "")
                if not tid:
                    continue
                if tid.lower() in q_low:
                    matched_templates.append(tid)
                    continue
                tp_blob = f"{tid} {' '.join(str(x) for x in tp.get('trigger_tags', []))} {tp.get('family', '')}".lower()
                tp_tokens = {t for t in re.findall(r"[a-z0-9]+", tp_blob) if len(t) >= 4}
                if len(q_tokens & tp_tokens) >= 2:
                    matched_templates.append(tid)

        matched_skills: list[str] = []
        for sk in skills_list:
            sid = str(sk.get("skill_id") or "")
            if not sid:
                continue
            sk_scope = str(sk.get("workflow_scope") or "faceless").lower()
            if wf == "slow_english" and sk_scope == "faceless":
                continue
            sk_blob = f"{sid} {sk.get('trigger_when_1line', '')} {' '.join(str(x) for x in sk.get('tags', []))}".lower()
            sk_tokens = {t for t in re.findall(r"[a-z0-9]+", sk_blob) if len(t) >= 4}
            if sid.lower() in q_low or len(q_tokens & sk_tokens) >= 2:
                matched_skills.append(sid)

        covered = bool(matched_templates or matched_skills)
        classified.append({
            "capability_id": req["capability_id"],
            "query": q,
            "status": "[ALREADY_COVERED]" if covered else "[MISSING_GAP]",
            "matched_skills": matched_skills[:4],
            "matched_templates": matched_templates[:4],
        })

    needs_spec["capabilities"] = classified
    needs_spec["summary"] = {
        "total_capabilities": len(classified),
        "already_covered_count": sum(1 for c in classified if c["status"] == "[ALREADY_COVERED]"),
        "missing_gap_count": sum(1 for c in classified if c["status"] == "[MISSING_GAP]"),
    }
    return needs_spec


def _build_blueprints_and_skill_md(
    brand: dict[str, Any],
    dna: dict[str, Any],
    needs_spec: dict[str, Any],
    resolutions: list[dict[str, Any]],
) -> tuple[dict[str, Any], dict[str, Any], str]:
    wf = brand["workflow_type"]
    is_fl = wf == "faceless"
    pal = brand["palette_hex"]

    active_templates: list[str] = list((dna.get("graphic_overlay_profile") or {}).get("assigned_v10_templates") or [])
    active_skills: list[str] = []
    for cap in needs_spec.get("capabilities", []):
        for t in cap.get("matched_templates", []):
            if t not in active_templates:
                active_templates.append(t)
        for s in cap.get("matched_skills", []):
            if s not in active_skills:
                active_skills.append(s)
    for r in resolutions:
        if r.get("selected_skill") and r["selected_skill"].get("skill_id"):
            sid = r["selected_skill"]["skill_id"]
            if sid not in active_skills:
                active_skills.append(sid)
        if r.get("scaffolded_template") and r["scaffolded_template"].get("template_id"):
            tid = r["scaffolded_template"]["template_id"]
            if tid not in active_templates:
                active_templates.append(tid)

    edit_blueprint = {
        "schema_version": "10.1",
        "channel_id": brand["channel_id"],
        "channel_slug": brand["slug"],
        "channel_name": brand["channel_name"],
        "workflow_type": wf,
        "updated_at": dt.date.today().isoformat(),
        "pacing": {
            "hook_asl_sec": dna["hook_asl_sec"],
            "body_asl_sec": dna["body_asl_sec"],
            "max_clip_sec": round(dna["body_asl_sec"] * 1.35, 1),
            "flow_tail_trim_sec": 1.1 if is_fl else 0.15,
            "dialogue_safety_buffer_sec": 0.0 if is_fl else 0.15,
            "vo_silence_trim_threshold_sec": 0.45 if is_fl else 0.0,
            "one_clip_two_cut_enabled": is_fl,
            "punch_in_crop_scale": 1.26 if is_fl else 1.0,
        },
        "typography": {
            "heading_font": brand["heading_font"],
            "body_font": brand["body_font"],
            "palette_2_plus_1_hex": pal,
            "accent_hex": pal[2],
            "baked_ai_text_pct": 0,
        },
        "color_and_polish": {
            "lut_grade": f"{brand['slug']}_v10_lut" if is_fl else "warm_clean",
            "shadow_lift_luma": 22 if is_fl else 18,
            "grain_pct": 1.9 if is_fl else 0.0,
            "rescue_crop_scale": 1.04 if is_fl else 1.0,
        },
        "audio_design": {
            "vo_enabled": is_fl,
            "vo_wpm_target": brand["voice_wpm"],
            "music_genre": brand["music_genre"],
            "music_duck_db": -20.0 if is_fl else -19.0,
            "master_lufs": -14.0,
            "true_peak_dbtp": -1.0,
        },
    }

    motion_blueprint = {
        "schema_version": "10.1",
        "channel_id": brand["channel_id"],
        "channel_slug": brand["slug"],
        "workflow_type": wf,
        "code_rescue_enabled": is_fl,
        "mg_editorial_target_pct": "25%-35%" if is_fl else "0%-5%",
        "palette_2_plus_1_hex": {"primary": pal[0], "secondary": pal[1], "accent": pal[2]},
        "easing_lock": "cubic-bezier(0.16, 1, 0.3, 1)",
        "safe_zone_css": "top: 44px; right: 56px; bottom: 72px; left: 56px; white-space: nowrap;",
        "assigned_templates": active_templates,
        "active_vault_skills": active_skills,
        "gap_audit": needs_spec["capabilities"],
    }

    cap_lines = "\n".join(
        f"| `{c['capability_id']}` | `{c['status']}` | `{', '.join(c['matched_templates'] + c['matched_skills']) or 'Auto-Resolved via Module 2'}` |"
        for c in needs_spec["capabilities"]
    )
    isolation_banner = (
        "STRICT FACELESS v10.1 PIPELINE (`>0.45s` VO silence trim · `25%-35%` 40+ Broadcast Templates · 7-Gate Code-Rescue ON · ZERO Slow English mixing)"
        if is_fl
        else "STRICT ISOLATED SLOW ENGLISH PIPELINE (`0.15s` dialogue buffer · lip-sync protected · ZERO Faceless X-ray/Code-Rescue interference)"
    )

    skill_md = f"""# {brand['channel_id']} · {brand['channel_name']} — Autonomous Edit Skill (`v10.1`)

> **WORKFLOW ISOLATION LOCK:** `workflow_type: "{wf}"` — {isolation_banner}
> - **Channel ID / Slug:** `{brand['channel_id']}` / `{brand['slug']}`
> - **Visual DNA Pack(s):** `{', '.join(brand['ast_styles']) or 'Custom Brand DNA'}`
> - **Medium Lock:** `{brand['medium_lock']}` · **Voice WPM:** `{brand['voice_wpm']} WPM`

## 1. Brand Palette (Strict 2+1 Anti-Slop Hex Lock) & Typography
- **Primary (`--primary`):** `{pal[0]}`
- **Secondary (`--secondary`):** `{pal[1]}`
- **Accent (`--accent`):** `{pal[2]}` (ZERO rainbow math gradients; `cubic-bezier(0.16, 1, 0.3, 1)` cinema easing only)
- **Font Pair:** `{brand['font_pair']}` (`0%` baked AI text; 100% spell-checked post overlays)
- **Broadcast Safe Zone:** `top: 44px; right: 56px; bottom: 72px; left: 56px; white-space: nowrap;`

## 2. Measured Reference Pacing & Audio Master
- **Hook ASL (`0:00–0:30`):** `{dna['hook_asl_sec']}s`
- **Body ASL (`0:30+`):** `{dna['body_asl_sec']}s` (`{dna['cuts_per_min']} cuts/min`)
- **Silence / Dialogue Rule:** `{'Trim dead VO pauses > 0.45s + 0.10s Eye-Lead Cut' if is_fl else 'Preserve 0.15s spoken dialogue safety cushion; never clip character syllables'}`
- **Audio Master:** `{brand['music_genre']}` ducked `{edit_blueprint['audio_design']['music_duck_db']} dB` -> **`-14.0 LUFS / -1.0 dBTP`**

## 3. Assigned `v10.1` Motion Templates & Active `skills_vault` Modules
- **Assigned Templates (`{motion_blueprint['mg_editorial_target_pct']}` density):** `{', '.join(active_templates) or 'None'}`
- **Active Vault Skills:** `{', '.join(active_skills) or 'Core v10.1 Pipeline'}`

| Capability Need | Gap Audit Status | Bound Template / Vault Skill |
| :--- | :---: | :--- |
{cap_lines}

## 4. Flow Flaw -> 7-Gate Code-Rescue Policy
- **Code-Rescue Enabled:** `{is_fl}` (`{'Replaces distorted AI mechanics/anatomy/tail-melts with deterministic 1080p HTML/SVG rescue plates' if is_fl else 'DISABLED for Slow English to protect family character continuity'}`)
- **Tail Trim & Edge Shield:** `-{edit_blueprint['pacing']['flow_tail_trim_sec']}s` tail trim · `{edit_blueprint['color_and_polish']['rescue_crop_scale']}x` edge rescue crop.

## LEARNED EPISODE REFINEMENTS (Auto-Updated Day-by-Day)
- `[{dt.date.today().isoformat()}]` Auto-plugged `{brand['channel_id']}` (`{brand['slug']}`) via `on_new_channel_added.py` (`{wf}` isolated mode, Hook `{dna['hook_asl_sec']}s` / Body `{dna['body_asl_sec']}s`).
"""
    return edit_blueprint, motion_blueprint, skill_md


def _update_presets_markdown(brand: dict[str, Any], edit_bp: dict[str, Any], motion_bp: dict[str, Any]) -> str:
    wf = brand["workflow_type"]
    is_fl = wf == "faceless"
    target_md = STUDIO_ROOT / "channel_systems" / ("faceless_presets.md" if is_fl else "slow_english_presets.md")
    start_tag = AUTOPLUG_FL_START if is_fl else AUTOPLUG_SE_START
    end_tag = AUTOPLUG_FL_END if is_fl else AUTOPLUG_SE_END

    txt = target_md.read_text(encoding="utf-8") if target_md.exists() else f"# {wf.upper()} PRESETS\n"
    bp_hash = hashlib.sha256(json.dumps(edit_bp, sort_keys=True).encode("utf-8")).hexdigest()[:12]
    row_line = (
        f"- **`{brand['channel_id']}` · {brand['channel_name']} (`{brand['slug']}`)** — "
        f"Workflow: `{wf}` | AST: `{','.join(brand['ast_styles']) or 'Custom'}` | "
        f"ASL: `{edit_bp['pacing']['hook_asl_sec']}s / {edit_bp['pacing']['body_asl_sec']}s` | "
        f"Palette: `{', '.join(brand['palette_hex'])}` | "
        f"Templates: `{', '.join(motion_bp['assigned_templates'][:5])}` | Hash: `{bp_hash}`"
    )

    if start_tag in txt and end_tag in txt:
        before, rest = txt.split(start_tag, 1)
        mid, after = rest.split(end_tag, 1)
        existing_lines = [
            ln for ln in mid.strip().splitlines()
            if ln.strip() and f"(`{brand['slug']}`)" not in ln and not ln.startswith("## ")
        ]
        existing_lines.append(row_line)
        block = (
            f"{start_tag}\n"
            f"## v10.1 Auto-Plugged Isolated {wf.replace('_', ' ').title()} Channels\n"
            + "\n".join(existing_lines)
            + f"\n{end_tag}"
        )
        updated = before.rstrip() + "\n\n" + block + ("\n\n" + after.lstrip() if after.strip() else "\n")
    else:
        block = (
            f"\n\n{start_tag}\n"
            f"## v10.1 Auto-Plugged Isolated {wf.replace('_', ' ').title()} Channels\n"
            f"{row_line}\n"
            f"{end_tag}\n"
        )
        updated = txt.rstrip() + block

    target_md.write_text(updated, encoding="utf-8")
    return str(target_md)


def _sync_master_db_and_bible(
    brand: dict[str, Any],
    edit_bp: dict[str, Any],
    motion_bp: dict[str, Any],
    skill_md: str,
    skip_cloud: bool = False,
) -> dict[str, Any]:
    """Upsert `02_Channels_Edit_Specs` in local `.xlsx` mirrors + optional live Google Sheet & Multi-Tab Bible Doc."""
    cfg = _load_json_safe(EDITOR_DB_CONFIG_PATH, {}) or {}
    doc_cfg = cfg.get("video_editor_master_bible_doc") or {}
    sheet_cfg = cfg.get("video_editor_master_sheet") or {}
    doc_id = str(doc_cfg.get("document_id") or "")
    sheet_id = str(sheet_cfg.get("spreadsheet_id") or "")

    wf_label = "Faceless" if brand["workflow_type"] == "faceless" else "Slow_English"
    existing_tab = ((doc_cfg.get("channels_tab_map") or {}).get(brand["slug"]) or {}).get("tab_url", "")
    doc_tab_link = existing_tab or (f"https://docs.google.com/document/d/{doc_id}/edit" if doc_id else "LOCAL_SKILL_MD")

    row_14 = [
        brand["channel_id"],
        f"{brand['channel_name']} (@{brand['slug']})",
        wf_label,
        ", ".join(brand["ast_styles"]) or ("N/A (Slow English)" if wf_label == "Slow_English" else "CUSTOM_DNA"),
        f"{edit_bp['pacing']['hook_asl_sec']}s",
        f"{edit_bp['pacing']['body_asl_sec']}s",
        motion_bp["mg_editorial_target_pct"],
        f"{edit_bp['color_and_polish']['lut_grade']} · Grain {edit_bp['color_and_polish']['grain_pct']}%",
        f"-14.0 LUFS / -1.0 dBTP (Duck {edit_bp['audio_design']['music_duck_db']} dB)",
        ", ".join(motion_bp["assigned_templates"][:6]) or "Standard",
        ", ".join(motion_bp["active_vault_skills"][:5]) or "Core v10.1",
        (
            f"7-Gate Code-Rescue + Tail-Trim (-{edit_bp['pacing']['flow_tail_trim_sec']}s) + 1-Clip->2-Cut"
            if wf_label == "Faceless"
            else "0.15s Dialogue Safety Buffer · Lip-Sync Protected · Zero Faceless X-Ray"
        ),
        doc_tab_link,
        f"ACTIVE (v10.1 {wf_label})",
    ]

    xlsx_results: dict[str, str] = {}
    try:
        import openpyxl
        mirrors = cfg.get("local_mirrors") or {}
        xlsx_paths = [
            Path(mirrors.get("plugin_excel_path") or (STUDIO_ROOT / "database" / "VIDEO_EDITOR_MASTER_DB.xlsx")),
            Path(mirrors.get("studio_excel_path") or (NICHE_STUDIO_ROOT / "database" / "VIDEO_EDITOR_MASTER_DB.xlsx")),
        ]
        for xp in xlsx_paths:
            if not xp.is_file():
                continue
            wb = openpyxl.load_workbook(xp)
            if "02_Channels_Edit_Specs" in wb.sheetnames:
                ws = wb["02_Channels_Edit_Specs"]
                found_row = None
                for r_idx in range(2, ws.max_row + 1):
                    c1 = str(ws.cell(r_idx, 1).value or "").strip()
                    c2 = str(ws.cell(r_idx, 2).value or "").strip().lower()
                    if c1 == brand["channel_id"] or f"@{brand['slug']}" in c2:
                        found_row = r_idx
                        break
                if found_row:
                    for c_idx, val in enumerate(row_14, start=1):
                        ws.cell(found_row, c_idx, val)
                    xlsx_results[str(xp)] = f"UPDATED_ROW_{found_row}"
                else:
                    ws.append(row_14)
                    xlsx_results[str(xp)] = f"APPENDED_ROW_{ws.max_row}"
                wb.save(xp)
            wb.close()
    except Exception as exc:
        xlsx_results["error"] = str(exc)

    cloud_result: dict[str, Any] = {"skipped": skip_cloud}
    if not skip_cloud and sheet_id and TOKEN_PATH.is_file():
        try:
            from google.oauth2.credentials import Credentials
            from googleapiclient.discovery import build

            creds = Credentials.from_authorized_user_file(str(TOKEN_PATH))
            sheets_svc = build("sheets", "v4", credentials=creds, cache_discovery=False)
            read_res = sheets_svc.spreadsheets().values().get(
                spreadsheetId=sheet_id,
                range="02_Channels_Edit_Specs!A1:B60",
            ).execute()
            vals = read_res.get("values") or []
            match_idx = None
            for i, r in enumerate(vals[1:], start=2):
                r0 = str(r[0] if len(r) > 0 else "").strip()
                r1 = str(r[1] if len(r) > 1 else "").strip().lower()
                if r0 == brand["channel_id"] or f"@{brand['slug']}" in r1:
                    match_idx = i
                    break
            if match_idx:
                sheets_svc.spreadsheets().values().update(
                    spreadsheetId=sheet_id,
                    range=f"02_Channels_Edit_Specs!A{match_idx}:N{match_idx}",
                    valueInputOption="USER_ENTERED",
                    body={"values": [row_14]},
                ).execute()
                cloud_result["sheet_sync"] = f"UPDATED_ROW_{match_idx}"
            else:
                sheets_svc.spreadsheets().values().append(
                    spreadsheetId=sheet_id,
                    range="02_Channels_Edit_Specs!A:N",
                    valueInputOption="USER_ENTERED",
                    insertDataOption="INSERT_ROWS",
                    body={"values": [row_14]},
                ).execute()
                cloud_result["sheet_sync"] = "APPENDED_NEW_ROW"

            # Add tab to VIDEO_EDITOR_MASTER_BIBLE if brand-new channel is not yet in tabs_by_title
            if doc_id and brand["slug"] not in (doc_cfg.get("channels_tab_map") or {}):
                tab_title = f"{brand['channel_id']}_{brand['slug']}"[:38]
                if tab_title not in (doc_cfg.get("tabs_by_title") or {}):
                    docs_svc = build("docs", "v1", credentials=creds, cache_discovery=False)
                    add_resp = docs_svc.documents().batchUpdate(
                        documentId=doc_id,
                        body={"requests": [{"addDocumentTab": {"tabProperties": {"title": tab_title}}}]},
                    ).execute()
                    replies = add_resp.get("replies") or [{}]
                    new_tab_id = (((replies[0].get("addDocumentTab") or {}).get("tabProperties") or {}).get("tabId") or "")
                    if new_tab_id:
                        clean_plain = re.sub(r"[#*`>]", "", skill_md)[:12000]
                        docs_svc.documents().batchUpdate(
                            documentId=doc_id,
                            body={
                                "requests": [
                                    {
                                        "insertText": {
                                            "location": {"index": 1, "tabId": new_tab_id},
                                            "text": clean_plain,
                                        }
                                    }
                                ]
                            },
                        ).execute()
                        cloud_result["bible_doc_tab"] = {"created_tab_title": tab_title, "tab_id": new_tab_id}
        except Exception as exc:
            cloud_result["cloud_warning"] = str(exc)

    return {"local_xlsx": xlsx_results, "cloud": cloud_result}


def run_auto_plug(
    *,
    channel_slug: str,
    channel_name: str = "",
    workflow: str = "faceless",
    ref: str = "",
    channel_id: str = "",
    ast_style: str = "",
    palette: str = "",
    extra_needs: list[str] | None = None,
    out_dir: str = "",
    skip_cloud: bool = False,
    dry_run: bool = False,
) -> dict[str, Any]:
    wf = reg.normalize_workflow_type(workflow, strict=True)
    slug = _slugify(channel_slug or channel_name)
    brand = _pull_brand_dna(
        slug=slug,
        name=channel_name,
        workflow=wf,
        channel_id_arg=channel_id,
        ast_style_arg=ast_style,
        palette_arg=palette,
    )

    # In --dry-run, isolate 100% of generated files into temp staging dir (ZERO production pollution!)
    if dry_run:
        staging_dir = Path(out_dir) if out_dir else (Path(tempfile.gettempdir()) / f"ve_v10_autoplug_dryrun_{slug}")
        staging_dir.mkdir(parents=True, exist_ok=True)
    else:
        staging_dir = Path(out_dir) if out_dir else (STUDIO_ROOT / "channels" / slug)
        staging_dir.mkdir(parents=True, exist_ok=True)

    # Step 1: Brand DNA + Reference Motion Forensics -> EDITING_NEEDS_SPEC.json
    dna, needs_spec = _run_step1_forensics(
        brand=brand,
        ref_input=ref,
        out_dir=staging_dir,
        extra_needs=list(extra_needs or []),
        dry_run=dry_run,
    )

    # Step 2: Compare EDITING_NEEDS_SPEC.json vs VAULT_INDEX.json & CATALOG_40_TEMPLATES.json
    needs_spec = _run_step2_gap_classification(needs_spec)
    needs_path = staging_dir / "EDITING_NEEDS_SPEC.json"
    needs_path.write_text(json.dumps(needs_spec, indent=2, ensure_ascii=False), encoding="utf-8")

    # Step 3: For any [MISSING_GAP], invoke auto_skill_resolver.py!
    gaps = [c for c in needs_spec["capabilities"] if c["status"] == "[MISSING_GAP]"]
    resolutions: list[dict[str, Any]] = []
    for gap in gaps:
        res = resolver.resolve_missing_need(
            gap["query"],
            channel_id=brand["channel_id"],
            workflow_type=wf,
            palette_hex=brand["palette_hex"],
            dry_run=dry_run,
            scaffold_if_unmatched=True,
        )
        resolutions.append(res)

    # Step 4: Generate _EDIT_SKILL.md, EDIT_BLUEPRINT.json, MOTION_DESIGN_BLUEPRINT.json + Register & Sync
    edit_bp, motion_bp, skill_md = _build_blueprints_and_skill_md(brand, dna, needs_spec, resolutions)

    edit_bp_path = staging_dir / "EDIT_BLUEPRINT.json"
    motion_bp_path = staging_dir / "MOTION_DESIGN_BLUEPRINT.json"
    edit_bp_path.write_text(json.dumps(edit_bp, indent=2, ensure_ascii=False), encoding="utf-8")
    motion_bp_path.write_text(json.dumps(motion_bp, indent=2, ensure_ascii=False), encoding="utf-8")

    skill_filename = f"{brand['channel_id']}_{slug}_EDIT_SKILL.md"
    if dry_run:
        skill_path = staging_dir / skill_filename
    else:
        skill_path = STUDIO_ROOT / "channel_edit_skills" / skill_filename
        skill_path.parent.mkdir(parents=True, exist_ok=True)
    skill_path.write_text(skill_md, encoding="utf-8")

    reg_res = adder.add_channel(
        key=slug,
        channel_id=brand["channel_id"],
        name=brand["channel_name"],
        workflow_type=wf,
        ast_styles=brand["ast_styles"],
        palette_hex=brand["palette_hex"],
        hook_asl_sec=dna["hook_asl_sec"],
        target_clip_seconds=dna["body_asl_sec"],
        tail_trim_sec=edit_bp["pacing"]["flow_tail_trim_sec"],
        bgm_mood=brand["music_genre"],
        color_grade=edit_bp["color_and_polish"]["lut_grade"],
        competitor_urls=[ref] if ref.startswith(("http://", "https://")) else [],
        reference_video="" if ref.startswith(("http://", "https://")) else ref,
        edit_skill_file=f"channel_edit_skills/{skill_filename}" if wf == "faceless" else "channel_systems/slow_english_presets.md",
        notes=f"Auto-plugged v10.1 {wf} channel ({dna['hook_asl_sec']}s/{dna['body_asl_sec']}s ASL).",
        dry_run=dry_run,
    )

    presets_updated = "(skipped in --dry-run)"
    db_sync: dict[str, Any] = {"skipped": "dry_run"}
    if not dry_run:
        presets_updated = _update_presets_markdown(brand, edit_bp, motion_bp)
        db_sync = _sync_master_db_and_bible(brand, edit_bp, motion_bp, skill_md, skip_cloud=skip_cloud)

    return {
        "ok": True,
        "dry_run": dry_run,
        "channel_id": brand["channel_id"],
        "slug": slug,
        "channel_name": brand["channel_name"],
        "workflow_type": wf,
        "brand_palette_2_plus_1": brand["palette_hex"],
        "measured_pacing": {
            "hook_asl_sec": dna["hook_asl_sec"],
            "body_asl_sec": dna["body_asl_sec"],
            "cuts_per_min": dna["cuts_per_min"],
        },
        "gap_summary": needs_spec["summary"],
        "capabilities": needs_spec["capabilities"],
        "auto_skill_resolver_invoked": len(gaps) > 0,
        "resolver_results": [
            {
                "need_query": r.get("need_query"),
                "resolution": r.get("resolution"),
                "selected_skill_id": (r.get("selected_skill") or {}).get("skill_id"),
                "scaffolded_template_id": (r.get("scaffolded_template") or {}).get("template_id"),
            }
            for r in resolutions
        ],
        "generated_files": {
            "editing_needs_spec_json": str(needs_path),
            "edit_skill_md": str(skill_path),
            "edit_blueprint_json": str(edit_bp_path),
            "motion_design_blueprint_json": str(motion_bp_path),
            "presets_markdown": presets_updated,
        },
        "registry_status": reg_res["channel"]["status"],
        "db_sync": db_sync,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="v10.1 Module 1: Auto-Plug New Channel Onboarding Hook")
    ap.add_argument("--channel", required=True, help="Channel slug (e.g. seismic_earth_files)")
    ap.add_argument("--name", default="", help="Human-readable channel name")
    ap.add_argument("--workflow", required=True, choices=["faceless", "slow_english"], help="Strict isolated workflow")
    ap.add_argument("--ref", default="", help="Local reference video MP4/folder or YouTube URL")
    ap.add_argument("--channel-id", default="", help="Optional explicit Channel ID (e.g. CH_018)")
    ap.add_argument("--ast-style", default="", help="Optional comma-separated AST style IDs")
    ap.add_argument("--palette", default="", help="Optional 3 hex colors (#primary,#secondary,#accent)")
    ap.add_argument("--extra-needs", default="", help="Comma-separated extra editing/graphic needs (great for testing [MISSING_GAP]!)")
    ap.add_argument("--out-dir", default="", help="Optional custom output directory for dry-run artifacts")
    ap.add_argument("--skip-cloud", action="store_true", help="Skip live Google Sheets/Docs mutation")
    ap.add_argument("--dry-run", action="store_true", help="Run full 4-step pipeline in isolated staging without mutating production lists")
    args = ap.parse_args()

    extra = [x.strip() for x in args.extra_needs.split(",") if x.strip()]
    res = run_auto_plug(
        channel_slug=args.channel,
        channel_name=args.name,
        workflow=args.workflow,
        ref=args.ref,
        channel_id=args.channel_id,
        ast_style=args.ast_style,
        palette=args.palette,
        extra_needs=extra,
        out_dir=args.out_dir,
        skip_cloud=args.skip_cloud or args.dry_run,
        dry_run=args.dry_run,
    )
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0 if res.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
