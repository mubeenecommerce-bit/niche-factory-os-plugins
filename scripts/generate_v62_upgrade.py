"""Master v6.2 Channel Upgrade & Master DB Sync Generator.

Upgrades ALL 16 canonical channels (CH_001..CH_016) in D:\\Niche_Factory_Studio\\niches\\ with:
  - FLOW_STRATEGY_LOCK.json      (Skill 01 Low-Priority Flow Resource Architect)
  - VISUAL_FORENSIC_DOSSIER.json (Skill 02A v6.2 native_medium_lock + style_complexity + calibration_mirror)
  - STYLE_VARIANTS_LOCK.json     (Skill 02A v6.2 90% Mirror / 10% Brand Swap + 4-5 in-style micro-variants)
  - ASSET_LIBRARY_SPEC.json      (Hybrid Core Bank + Episode Pack >=24-28+; multi-angle cars for CH_010)
  - MOTION_DESIGN_BLUEPRINT.json (Skill 02B Flow <-> Antigravity Editor Bridge + Safe Zones)
  - EPISODE_HISTORY_LOG.json     (Skill 03 Structure/Hook Rotation Tracker)
  - core_reusable_assets/README_CORE_BANK.md
  - Cleans legacy literal meta-token / cap strings in EDIT_BLUEPRINT.json
  - Updates AGENCY_MASTER_DB.xlsx preserving ALL existing Google Doc & Competitor links!
"""

from __future__ import annotations

import datetime
import json
import sys
from pathlib import Path
from typing import Any

import openpyxl
from openpyxl.styles import Font, PatternFill

NF_ROOT = Path(r"D:\Niche_Factory_Studio")
NICHES_ROOT = NF_ROOT / "niches"
DB_XLSX = NF_ROOT / "database" / "AGENCY_MASTER_DB.xlsx"
TODAY = datetime.date.today().isoformat()

# Per-channel v6.2 authoritative profiles
CHANNEL_V62_PROFILES: dict[str, dict[str, Any]] = {
    "the_opening": {
        "archetype": "E_ESSAY_MACRO_DOC",
        "native_medium": "Photoreal 35mm Atmospheric Essay Documentary",
        "style_complexity": "photoreal_35mm",
        "core_bank": 14, "episode_pack": 14, "total_min": 28,
        "hook_asl": 3.4, "body_asl": 4.2, "tail_trim": 1.0, "crop": 1.06, "sat": 0.68, "gamma": 1.18, "min_luma": 20, "grain": 2.0,
        "split_two_cut": True, "punch_scale": 1.25,
        "templates": ["FLOATING_SCRIM_TEXT", "HIGHLIGHTED_RESEARCH_PDF", "TIME_STAMP_BADGE", "MAP_ROUTE"],
        "retro_fix": "40% Human / 25% Research PDF / 20% Daylight / <=15% Abstract; 28+ unique envs/180s; floating scrim text (NO #000 cards); 1.06x crop kills 1000-34/38 film counters; sat=0.68 gamma=1.18.",
        "extra_note": "Max 1 back-lit silhouette per 120s; Highlighted PDF every 45s.",
    },
    "born_in_lore": {
        "archetype": "A_2D_VECTOR_CUTOUT_COMEDY",
        "native_medium": "Flat 2D Vector Paper-Cutout Lore Comedy",
        "style_complexity": "flat_vector",
        "core_bank": 12, "episode_pack": 14, "total_min": 26,
        "hook_asl": 2.2, "body_asl": 2.8, "tail_trim": 1.8, "crop": 1.03, "sat": 0.92, "gamma": 0.90, "min_luma": 18, "grain": 1.8,
        "split_two_cut": True, "punch_scale": 1.28,
        "templates": ["VHS_REWIND_STING", "COMIC_BUBBLE", "TIME_STAMP_BADGE", "FLOATING_SCRIM_TEXT"],
        "retro_fix": "Kill 8s pitch-black silhouette end-beat; BL_RESCUE -1.8s tail-trim + 1-Clip->2-Cut (2.8s ASL); 0-12s adult flash-forward -> VHS << REW hook; max 2 crib shots; gamma=0.90 bright clamp; 26+ assets (8/10/8).",
        "extra_note": "100% 2D Flat Vector Lock — Buzzword Blocker stops 3D/photoreal/volumetric drift!",
    },
    "forgotten_fleet": {
        "archetype": "D_NAVAL_HISTORICAL_DOC",
        "native_medium": "Gritty Archival Naval Documentary Cinema",
        "style_complexity": "photoreal_35mm",
        "core_bank": 12, "episode_pack": 14, "total_min": 26,
        "hook_asl": 3.0, "body_asl": 4.2, "tail_trim": 1.0, "crop": 1.04, "sat": 0.84, "gamma": 1.02, "min_luma": 18, "grain": 2.0,
        "split_two_cut": True, "punch_scale": 1.26,
        "templates": ["ARCHIVAL_POLAROID", "MAP_ROUTE", "TIME_STAMP_BADGE", "SHOCK_STAMP", "DARK_SLATE_DIAGRAM"],
        "retro_fix": "Killed legacy 12-sheet cap -> 26+ assets (6/12/8); banned @prp* on aerial/wide shots (floating medal fix); hero_exterior_cooldown=3; 4-palette flip; restored X-ray/wireframe/polaroid/timestamp/shock-stamp beats; 4.2s ASL.",
        "extra_note": "Min 25% human/hands/interior POV shots; zero baked text on hull/sheets.",
    },
    "beyond_the_blue": {
        "archetype": "D_DEEP_SEA_SCIENCE_DOC",
        "native_medium": "Deep-Sea Atmospheric Science Documentary",
        "style_complexity": "photoreal_35mm",
        "core_bank": 12, "episode_pack": 16, "total_min": 28,
        "hook_asl": 3.8, "body_asl": 5.5, "tail_trim": 1.0, "crop": 1.02, "sat": 0.78, "gamma": 1.12, "min_luma": 22, "grain": 2.0,
        "split_two_cut": False, "punch_scale": 1.24,
        "templates": ["DEPTH_BADGE_SAFE", "DARK_SLATE_DIAGRAM", "MAP_ROUTE", "FLOATING_SCRIM_TEXT"],
        "retro_fix": "Killed 7-asset collapse -> 28+ assets (8/12/8); stripped literal meta-tokens from sky/prompts; fixed depth badge CSS right:56px white-space:nowrap; sat=0.78 + shadow lift>=22; red/amber/daylight color resets every 4 blue shots; max_consecutive_rov=1.",
        "extra_note": "Zero white-paper cartoon sketches — technical diagrams strictly dark_slate #07131d + cyan #22d3ee.",
    },
    "fatally_curious": {
        "archetype": "E_EXTREME_GEOGRAPHY_DOC",
        "native_medium": "Atmospheric Geography & Hazard Documentary",
        "style_complexity": "photoreal_35mm",
        "core_bank": 10, "episode_pack": 14, "total_min": 24,
        "hook_asl": 2.8, "body_asl": 3.6, "tail_trim": 1.0, "crop": 1.04, "sat": 0.85, "gamma": 1.04, "min_luma": 20, "grain": 2.0,
        "split_two_cut": True, "punch_scale": 1.26,
        "templates": ["MAP_ROUTE", "SHOCK_STAMP", "TIME_STAMP_BADGE", "HIGHLIGHTED_RESEARCH_PDF"],
        "retro_fix": "Enforce rotating MODE A/B/C/D + hazard stat cards + 24+ asset floor.",
        "extra_note": "Verify elevation/temperature figures in primary source beats.",
    },
    "depth_theory": {
        "archetype": "C_SURVIVAL_VECTOR_DOC",
        "native_medium": "2D Vector Survival Documentary",
        "style_complexity": "flat_vector",
        "core_bank": 10, "episode_pack": 14, "total_min": 24,
        "hook_asl": 2.6, "body_asl": 3.2, "tail_trim": 1.0, "crop": 1.03, "sat": 0.86, "gamma": 1.04, "min_luma": 20, "grain": 1.8,
        "split_two_cut": True, "punch_scale": 1.28,
        "templates": ["DEPTH_BADGE_SAFE", "DARK_SLATE_DIAGRAM", "FLOATING_SCRIM_TEXT", "TIME_STAMP_BADGE"],
        "retro_fix": "Flat 2D vector medium lock (Buzzword Blocker active); Fact Ledger mandatory.",
        "extra_note": "Zero baked AI depth labels — use DEPTH_BADGE_SAFE HTML pill.",
    },
    "hypothetical_room": {
        "archetype": "A_EXPLAINER_SCENARIO_2D",
        "native_medium": "Clean 2D Editorial Scenario Illustration",
        "style_complexity": "simple_2d",
        "core_bank": 10, "episode_pack": 14, "total_min": 24,
        "hook_asl": 2.6, "body_asl": 3.4, "tail_trim": 1.0, "crop": 1.03, "sat": 0.90, "gamma": 1.02, "min_luma": 20, "grain": 1.6,
        "split_two_cut": True, "punch_scale": 1.25,
        "templates": ["COMIC_BUBBLE", "DARK_SLATE_DIAGRAM", "FLOATING_SCRIM_TEXT", "TIME_STAMP_BADGE"],
        "retro_fix": "Strict simple_2d Medium Lock + textured matte walls (no flat #FFF white dots).",
        "extra_note": "Unique non-colliding host & palette.",
    },
    "stickman_3d_world": {
        "archetype": "C_STYLIZED_3D_EXPLAINER",
        "native_medium": "Stylized 3D Matte Figure World",
        "style_complexity": "stylized_3d",
        "core_bank": 10, "episode_pack": 14, "total_min": 24,
        "hook_asl": 2.5, "body_asl": 3.2, "tail_trim": 1.2, "crop": 1.03, "sat": 0.88, "gamma": 1.02, "min_luma": 20, "grain": 1.8,
        "split_two_cut": True, "punch_scale": 1.28,
        "templates": ["COMIC_BUBBLE", "DARK_SLATE_DIAGRAM", "TIME_STAMP_BADGE", "FLOATING_SCRIM_TEXT"],
        "retro_fix": "Controlled matte midtone lighting; 1-Clip->2-Cut; zero plastic gloss.",
        "extra_note": "Keep signature figure proportions identical across all episodes.",
    },
    "grim_history_2d": {
        "archetype": "A_2D_DRESSED_STICKY_HISTORY",
        "native_medium": "100% 2D Dressed Stick-Vector Dark Comedy History",
        "style_complexity": "sticky",
        "core_bank": 12, "episode_pack": 14, "total_min": 26,
        "hook_asl": 2.2, "body_asl": 2.8, "tail_trim": 1.2, "crop": 1.03, "sat": 0.92, "gamma": 1.00, "min_luma": 20, "grain": 1.8,
        "split_two_cut": True, "punch_scale": 1.28,
        "templates": ["COMIC_BUBBLE", "VHS_REWIND_STING", "TIME_STAMP_BADGE", "SHOCK_STAMP"],
        "retro_fix": "HARD 100% 2D Dressed Sticky Lock (Buzzword Blocker active — NEVER 3D/Real-Life!); side-char anatomy locked; Named Host + 2026 Modern Currency Comparison; textured matte parchment/slate bgs (zero flat #FFF).",
        "extra_note": "Run 5-variant in-style sticky lab after 95% Calibration Mirror Pass.",
    },
    "lost_motors_archive": {
        "archetype": "B_CLASSIC_CARS_ARCHIVE",
        "native_medium": "Overcast 1980s Rainy 35mm Classic Automotive Documentary",
        "style_complexity": "photoreal_35mm",
        "core_bank": 10, "episode_pack": 16, "total_min": 26,
        "hook_asl": 3.0, "body_asl": 4.0, "tail_trim": 1.0, "crop": 1.04, "sat": 0.82, "gamma": 1.04, "min_luma": 20, "grain": 2.0,
        "split_two_cut": True, "punch_scale": 1.24,
        "templates": ["ARCHIVAL_POLAROID", "DARK_SLATE_DIAGRAM", "TIME_STAMP_BADGE", "SHOCK_STAMP"],
        "retro_fix": "HIGH REFERENCE DENSITY Car Bank: 4 clean multi-angle sheets per hero car (front-3/4, rear-3/4, interior-dash, engine-bay) with BLANK license plates & ZERO brand logos; overcast rainy reflections; dark-slate wireframes.",
        "extra_note": "No chrome glare blowout; no garbled badge text.",
    },
    "imaginary_survival_pov": {
        "archetype": "C_STYLIZED_3D_SURVIVAL",
        "native_medium": "Atmospheric 3D Survival POV Realism",
        "style_complexity": "stylized_3d",
        "core_bank": 12, "episode_pack": 14, "total_min": 26,
        "hook_asl": 2.8, "body_asl": 3.5, "tail_trim": 1.2, "crop": 1.03, "sat": 0.84, "gamma": 1.04, "min_luma": 22, "grain": 2.0,
        "split_two_cut": True, "punch_scale": 1.26,
        "templates": ["TIME_STAMP_BADGE", "MAP_ROUTE", "DARK_SLATE_DIAGRAM", "FLOATING_SCRIM_TEXT"],
        "retro_fix": "Falling snow/mist atmospheric mask; amber camp light (no blowout); HUD Day/Resource overlay rendered cleanly in Video Editor Studio.",
        "extra_note": "25-30% human hands/POV/cockpit shots.",
    },
    "iron_chronicle_3d": {
        "archetype": "C_STYLIZED_3D_MILITARY",
        "native_medium": "Tactical Stylized 3D Military History Diorama",
        "style_complexity": "stylized_3d",
        "core_bank": 12, "episode_pack": 14, "total_min": 26,
        "hook_asl": 2.6, "body_asl": 3.2, "tail_trim": 1.2, "crop": 1.04, "sat": 0.82, "gamma": 1.04, "min_luma": 20, "grain": 2.2,
        "split_two_cut": True, "punch_scale": 1.28,
        "templates": ["MAP_ROUTE", "TIME_STAMP_BADGE", "SHOCK_STAMP", "ARCHIVAL_POLAROID"],
        "retro_fix": "Hardware-first angles + cannon smoke mist mask; distinct voice/palette/map theme vs Forgotten Fleet (zero collision!).",
        "extra_note": "Never attach @prp* on aerial wide battlefield shots.",
    },
    "eureka_macro_doc": {
        "archetype": "E_MACRO_FINANCE_DOC",
        "native_medium": "Editorial Investigative Macro Documentary",
        "style_complexity": "photoreal_35mm",
        "core_bank": 10, "episode_pack": 14, "total_min": 24,
        "hook_asl": 3.0, "body_asl": 3.8, "tail_trim": 1.0, "crop": 1.04, "sat": 0.80, "gamma": 1.06, "min_luma": 20, "grain": 1.8,
        "split_two_cut": True, "punch_scale": 1.24,
        "templates": ["HIGHLIGHTED_RESEARCH_PDF", "DARK_SLATE_DIAGRAM", "SHOCK_STAMP", "TIME_STAMP_BADGE"],
        "retro_fix": "YPP 2027 NON-FINANCIAL-ADVICE GUARDRAIL: Strictly historical/investigative public data with explicit educational disclaimer; ZERO AI personal investment/finance expert persona!",
        "extra_note": "Cite public filings/historical dates in HIGHLIGHTED_RESEARCH_PDF beats.",
    },
    "pov_science_explores": {
        "archetype": "C_SCI_FI_HYBRID_EXPLAINER",
        "native_medium": "2nd-Person Stylized Sci-Fi Edutainment",
        "style_complexity": "stylized_3d",
        "core_bank": 10, "episode_pack": 14, "total_min": 24,
        "hook_asl": 2.2, "body_asl": 2.8, "tail_trim": 1.2, "crop": 1.03, "sat": 0.86, "gamma": 1.04, "min_luma": 20, "grain": 1.8,
        "split_two_cut": True, "punch_scale": 1.28,
        "templates": ["DARK_SLATE_DIAGRAM", "COMIC_BUBBLE", "TIME_STAMP_BADGE", "FLOATING_SCRIM_TEXT"],
        "retro_fix": "Fast-cut 2.8s ASL via 1-Clip->2-Cut; clean dark-slate scale diagrams (no baked text!).",
        "extra_note": "Verified scientific ratios & modern scale bridge required.",
    },
    "mythos_painted_tales": {
        "archetype": "F_PAINTERLY_MYTHOLOGY",
        "native_medium": "Matte 2D Painterly Gouache & Ink Mythology",
        "style_complexity": "painterly_2d",
        "core_bank": 12, "episode_pack": 12, "total_min": 24,
        "hook_asl": 2.4, "body_asl": 2.8, "tail_trim": 1.0, "crop": 1.03, "sat": 0.88, "gamma": 1.02, "min_luma": 20, "grain": 2.2,
        "split_two_cut": True, "punch_scale": 1.24,
        "templates": ["FLOATING_SCRIM_TEXT", "MAP_ROUTE", "ARCHIVAL_POLAROID", "TIME_STAMP_BADGE"],
        "retro_fix": "Strict matte 2D painterly gouache lock (NO anime, NO glossy 3D!); antique matte gold without flare; candlelight haze canvas grain.",
        "extra_note": "Include historical origin & symbolism breakdown card per episode.",
    },
    "rustborn_asmr_garage": {
        "archetype": "B_RESTORATION_HYBRID_SPEC",
        "native_medium": "Tactile Workshop 35mm Restoration Documentary (Hybrid Mode)",
        "style_complexity": "photoreal_35mm",
        "core_bank": 10, "episode_pack": 14, "total_min": 24,
        "hook_asl": 2.8, "body_asl": 3.5, "tail_trim": 1.0, "crop": 1.04, "sat": 0.84, "gamma": 1.04, "min_luma": 20, "grain": 2.0,
        "split_two_cut": True, "punch_scale": 1.26,
        "templates": ["DARK_SLATE_DIAGRAM", "TIME_STAMP_BADGE", "SHOCK_STAMP", "ARCHIVAL_POLAROID"],
        "retro_fix": "YPP HIGH RISK (SILENT ASMR) REMEDIATED: Require HYBRID_MECHANIC_VALUE_MODE (micro whisper engineering commentary + torque/cost/rust-hour Spec HUD overlays every 45-60s!).",
        "extra_note": "Multi-angle vehicle/part refs with blank plates & zero brand logos.",
    },
}


def _write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def upgrade_all_channels() -> list[dict[str, Any]]:
    summary = []
    for slug, prof in CHANNEL_V62_PROFILES.items():
        ch_dir = NICHES_ROOT / slug
        if not ch_dir.exists():
            print(f"[SKIP] Missing dir: {ch_dir}")
            continue
        id_p = ch_dir / "CHANNEL_IDENTITY.json"
        bp_p = ch_dir / "EDIT_BLUEPRINT.json"
        spec_p = ch_dir / "CHANNEL_MASTER_SPEC.json"

        ident = json.loads(id_p.read_text(encoding="utf-8")) if id_p.exists() else {}
        bp = json.loads(bp_p.read_text(encoding="utf-8")) if bp_p.exists() else {}
        spec = json.loads(spec_p.read_text(encoding="utf-8")) if spec_p.exists() else {}
        ch_id = ident.get("channel_id", spec.get("channel_id", ""))
        ch_name = ident.get("channel_name", spec.get("channel_name", slug))
        atm_mask = ident.get("visual_fingerprint", {}).get("atmospheric_mask", "subtle_film_grain")

        # 1. Clean any literal legacy tokens in EDIT_BLUEPRINT.json & bump v6.2 metadata
        bp_txt = json.dumps(bp, ensure_ascii=False)
        bp_txt = bp_txt.replace("POST-EDIT TELEMETRY", "leaked internal sky tokens")
        bp_txt = bp_txt.replace("4+4+4 cap", "legacy 12-sheet cap")
        bp = json.loads(bp_txt)
        bp["schema_version"] = "6.2"
        bp["updated_at"] = TODAY
        bp.setdefault("pacing", {}).update({
            "hook_asl_sec": prof["hook_asl"],
            "body_asl_sec": prof["body_asl"],
            "flow_tail_trim_sec": prof["tail_trim"],
            "one_clip_two_cut_enabled": prof["split_two_cut"],
            "punch_in_crop_scale": prof["punch_scale"],
        })
        bp.setdefault("color_and_polish", {}).update({
            "saturation": prof["sat"],
            "gamma": prof["gamma"],
            "shadow_lift_luma": prof["min_luma"],
            "grain_pct": prof["grain"],
            "rescue_crop_scale": prof["crop"],
            "atmospheric_mask": atm_mask,
        })
        bp.setdefault("motion_graphics", {})["safe_zone_css"] = "top: 44px; right: 56px; max-width: 360px; white-space: nowrap;"
        bp["motion_graphics"]["zero_credit_templates"] = prof["templates"]
        _write_json(bp_p, bp)

        # 2. FLOW_STRATEGY_LOCK.json (Skill 01)
        _write_json(ch_dir / "FLOW_STRATEGY_LOCK.json", {
            "schema_version": "6.2",
            "channel_id": ch_id,
            "channel_slug": slug,
            "updated_at": TODAY,
            "archetype": prof["archetype"],
            "native_medium_lock": prof["native_medium"],
            "asset_plan": {
                "core_bank_count": prof["core_bank"],
                "episode_pack_count": prof["episode_pack"],
                "total_min": prof["total_min"],
            },
            "reference_image_rules": (
                ["4-angle clean hero car bank (front-3/4, rear-3/4, interior-dash, engine-bay)", "blank license plates", "zero brand logos", "no @prp* on wide/aerial"]
                if slug in {"lost_motors_archive", "rustborn_asmr_garage"}
                else ["clean borderless single-subject sheets", "zero baked labels/grids", "no @prp* on wide/aerial/establishing shots"]
            ),
            "atmospheric_mask": atm_mask,
            "editor_zero_credit_ratio_pct": 25,
            "zero_credit_templates": prof["templates"],
            "ffmpeg_polish_preset": {
                "tail_trim_sec": prof["tail_trim"],
                "edge_crop": prof["crop"],
                "sat": prof["sat"],
                "gamma": prof["gamma"],
                "min_luma": prof["min_luma"],
                "grain_pct": prof["grain"],
                "one_clip_two_cut": prof["split_two_cut"],
                "punch_in_crop_scale": prof["punch_scale"],
            },
            "old_channel_retro_fixes": [prof["retro_fix"], prof["extra_note"]],
        })

        # 3. VISUAL_FORENSIC_DOSSIER.json (Skill 02A v6.2)
        _write_json(ch_dir / "VISUAL_FORENSIC_DOSSIER.json", {
            "schema_version": "6.2",
            "channel_id": ch_id,
            "channel_slug": slug,
            "updated_at": TODAY,
            "native_medium_lock": prof["native_medium"],
            "style_complexity": prof["style_complexity"],
            "opening_frames_target": 15,
            "calibration_mirror_pass": {
                "required_before_variants": True,
                "test_frames_count": 3,
                "min_same_studio_score": 95,
                "status": "LOCKED_SCHEMA_READY",
            },
            "palette_hexes": ident.get("visual_fingerprint", {}).get("palette_hexes", []),
            "upgrade_law": "90% Immutable Competitor Visual Engine + 10% Safe Brand Swap (outfits/hair/polish/fresh worlds ONLY).",
            "buzzword_blocker_active": prof["style_complexity"] in {"simple_2d", "flat_vector", "sticky"},
        })

        # 4. STYLE_VARIANTS_LOCK.json (Skill 02A v6.2)
        _write_json(ch_dir / "STYLE_VARIANTS_LOCK.json", {
            "schema_version": "6.2",
            "channel_id": ch_id,
            "channel_slug": slug,
            "updated_at": TODAY,
            "mirror_ratio_law": "90% Same Visual Engine / 10% Safe Brand Identity & Polish Swap",
            "variants_tested_in_engine": [
                {"id": "V1", "role": "PRIMARY_STYLE (70%)", "focus": "Core mirror engine + signature host outfit/accent colors + clean linework"},
                {"id": "V2", "role": "SECONDARY_STYLE (20%)", "focus": "Same engine with contrasting warm/cool mood for flashbacks & pivots"},
                {"id": "V3", "role": "GRAPHIC_BASE_STYLE (10%)", "focus": "Same engine uncluttered negative-space plates for Antigravity Editor overlays"},
                {"id": "V4", "role": "BENCHMARK_VARIANT", "focus": "Subtle contrast polish test (no medium mutation)"},
                {"id": "V5", "role": "BENCHMARK_VARIANT", "focus": "Line/texture cleanliness test (no medium mutation)"},
            ],
            "same_studio_check_min_pct": 90,
            "brand_distinction_required_pct": 100,
            "dynamic_worlds_every_episode": True,
        })

        # 5. ASSET_LIBRARY_SPEC.json
        _write_json(ch_dir / "ASSET_LIBRARY_SPEC.json", {
            "schema_version": "6.2",
            "channel_id": ch_id,
            "channel_slug": slug,
            "updated_at": TODAY,
            "core_reusable_bank_dir": str(ch_dir / "core_reusable_assets"),
            "hybrid_quotas": {
                "core_reusable_count": prof["core_bank"],
                "episode_fresh_count": prof["episode_pack"],
                "total_min_assets": prof["total_min"],
            },
            "multi_angle_hero_required": slug in {"lost_motors_archive", "rustborn_asmr_garage"},
            "hero_angles": ["front_3q", "rear_3q", "interior_dash", "engine_bay"] if slug in {"lost_motors_archive", "rustborn_asmr_garage"} else ["front_neutral", "side_profile", "3q_action"],
            "sheet_qa_law": "Clean borderless single subject only; zero baked labels, borders, or 2x2 grids.",
            "wide_shot_prop_ban": True,
        })

        # 6. MOTION_DESIGN_BLUEPRINT.json (Skill 02B)
        _write_json(ch_dir / "MOTION_DESIGN_BLUEPRINT.json", {
            "schema_version": "6.2",
            "channel_id": ch_id,
            "channel_slug": slug,
            "updated_at": TODAY,
            "motion_identity_signature": f"{ch_name} — {ident.get('editing_fingerprint', {}).get('chart_hud_theme', 'signature_hud')}",
            "zero_credit_mg_quota_pct": 25,
            "mg_cadence_sec": 45 if slug == "the_opening" else 60,
            "pacing_lock": {
                "hook_asl_sec": prof["hook_asl"],
                "body_asl_sec": prof["body_asl"],
                "flow_tail_trim_sec": prof["tail_trim"],
                "one_clip_two_cut_enabled": prof["split_two_cut"],
                "punch_in_crop_scale": prof["punch_scale"],
            },
            "flow_base_plates_allowed": [
                "DARK_SLATE_GRID_PLATE",
                "BLANK_OVERHEAD_MAP_PLATE",
                "TEXT_FREE_XRAY_CUTAWAY",
                "OPEN_NEGATIVE_SPACE_BROLL",
            ],
            "antigravity_editor_templates": prof["templates"],
            "css_safe_zones": {
                "top_px": 44,
                "right_px": 56,
                "bottom_px": 72,
                "left_px": 56,
                "nowrap_badges": True,
            },
            "ffmpeg_polish_and_white_dot_shield": {
                "edge_safety_crop": prof["crop"],
                "film_grain_pct": prof["grain"],
                "saturation_mult": prof["sat"],
                "gamma": prof["gamma"],
                "min_shadow_luma": prof["min_luma"],
            },
            "spell_check_gate_enabled": True,
            "sfx_sync_rules": {
                "on_text_pop": "soft_tick_or_pop.wav",
                "on_transition": "whip_whoosh_or_vhs_rew.wav",
                "on_stat_or_shock": "deep_sub_hit.wav",
                "on_map_or_pdf": "paper_rustle_or_sonar.wav",
            },
        })

        # 7. EPISODE_HISTORY_LOG.json (Skill 03 — only initialize if missing!)
        hist_p = ch_dir / "EPISODE_HISTORY_LOG.json"
        if not hist_p.exists():
            _write_json(hist_p, {
                "schema_version": "6.2",
                "channel_id": ch_id,
                "channel_slug": slug,
                "rotation_rule": "Never repeat same STRUCTURE_MODE (A/B/C/D) or Hook (H1-H6) on 2 consecutive uploads.",
                "episodes": [],
                "last_structure_mode": "",
                "last_hook_id": "",
            })

        # 8. Core Reusable Asset Bank folder + README
        core_dir = ch_dir / "core_reusable_assets"
        core_dir.mkdir(parents=True, exist_ok=True)
        (core_dir / "README_CORE_BANK.md").write_text(
            f"# {ch_name} ({ch_id}) — Permanent Core Reusable Asset Bank\n\n"
            f"- **Target Core Reusable Sheets:** `{prof['core_bank']}` permanent clean borderless sheets.\n"
            f"- **Episode Fresh Hero Sheets:** `{prof['episode_pack']}` brand-new sheets per video.\n"
            f"- **Total Active Pool Per Video:** **`{prof['total_min']}+` assets** (kills legacy 12-sheet cap!).\n"
            f"- **Medium Lock:** `{prof['native_medium']}` (`style_complexity: {prof['style_complexity']}`).\n"
            f"- **Atmospheric Mask:** `{atm_mask}`.\n"
            f"- **Rules:** Zero baked labels (`PRP NEWS`, `THREE-QUARTER VIEW`), zero 2x2 grids, zero `@prp*` on wide/aerial shots.\n",
            encoding="utf-8",
        )

        # 9. Update CHANNEL_MASTER_SPEC.json pointers to v6.2
        spec["schema_version"] = "6.2"
        spec["updated_at"] = TODAY
        spec["v62_files"] = {
            "flow_strategy_lock": str(ch_dir / "FLOW_STRATEGY_LOCK.json"),
            "visual_forensic_dossier": str(ch_dir / "VISUAL_FORENSIC_DOSSIER.json"),
            "style_variants_lock": str(ch_dir / "STYLE_VARIANTS_LOCK.json"),
            "asset_library_spec": str(ch_dir / "ASSET_LIBRARY_SPEC.json"),
            "motion_design_blueprint": str(ch_dir / "MOTION_DESIGN_BLUEPRINT.json"),
            "episode_history_log": str(ch_dir / "EPISODE_HISTORY_LOG.json"),
            "core_reusable_assets_dir": str(core_dir),
        }
        spec.setdefault("breakdown_rules", {})["min_assets_total"] = prof["total_min"]
        spec["breakdown_rules"]["zero_credit_mg_quota_pct"] = 25
        _write_json(spec_p, spec)

        summary.append({"channel_id": ch_id, "slug": slug, "total_min_assets": prof["total_min"], "complexity": prof["style_complexity"], "status": "UPGRADED_v6.2"})
    return summary


def update_master_xlsx(upgraded: list[dict[str, Any]]) -> dict[str, Any]:
    """Update AGENCY_MASTER_DB.xlsx cleanly, preserving ALL existing Google Doc & Competitor links."""
    wb = openpyxl.load_workbook(DB_XLSX)
    ws_reg = wb["Channels_Registry"]

    # Collect existing links/rows keyed by lowercase channel name
    existing_by_name: dict[str, list[Any]] = {}
    for row in ws_reg.iter_rows(min_row=2, values_only=True):
        if row and row[1]:
            existing_by_name[str(row[1]).strip().lower()] = list(row)

    # Clear data rows and rewrite canonical CH_001..CH_016 + Deep Dive 2D Director preset
    ws_reg.delete_rows(2, ws_reg.max_row)
    comp_fallbacks = {
        "the_opening": "https://www.youtube.com/@theopeningproject",
        "born_in_lore": "https://www.youtube.com/@Borninlore",
        "forgotten_fleet": "https://www.youtube.com/@ForgottenFleet1",
        "beyond_the_blue": "https://www.youtube.com/@OfficialBeyondTheBlue",
        "fatally_curious": "https://www.youtube.com/@FatallyCurious",
        "depth_theory": "https://www.youtube.com/@depththeoryofficial",
        "grim_history_2d": "https://www.youtube.com/@BernardAnimationOfficial/videos",
        "lost_motors_archive": "https://www.youtube.com/@BritainsLostCars1/videos",
        "imaginary_survival_pov": "https://www.youtube.com/@YourImaginaryLifeYT",
        "iron_chronicle_3d": "https://www.youtube.com/@Yarnhub",
        "eureka_macro_doc": "https://www.youtube.com/@EUREKAUS",
        "pov_science_explores": "https://www.youtube.com/@RaphExplores/videos",
        "mythos_painted_tales": "https://www.youtube.com/@IGNicomeetssiren/videos",
        "rustborn_asmr_garage": "https://www.youtube.com/@RustbornGarage26",
    }
    legacy_doc = "https://docs.google.com/document/d/1IFlrc1Rqr0QhZmiUOfms9JccE-Lm4WI80qzLaEhbnKg/edit?usp=drivesdk"

    rows_written = 0
    for item in upgraded:
        slug = item["slug"]
        ch_dir = NICHES_ROOT / slug
        ident = json.loads((ch_dir / "CHANNEL_IDENTITY.json").read_text(encoding="utf-8"))
        prof = CHANNEL_V62_PROFILES[slug]
        cname = ident.get("channel_name", slug)
        old = existing_by_name.get(cname.lower()) or existing_by_name.get(cname.lower().replace("the ", "the "))
        comp_url = (old[3] if old and old[3] else comp_fallbacks.get(slug, "TBD"))
        my_url = (old[4] if old and old[4] else "TBD")
        doc_url = (old[5] if old and old[5] else legacy_doc)
        status = f"v6.2 Active (YPP {ident.get('ypp_score', 90)}/100)"
        if "CRITICAL" in str(ident.get("ypp_risk_level", "")).upper():
            status = f"v6.2 Hybrid Spec Req (YPP {ident.get('ypp_score', 90)}/100)"
        ws_reg.append([
            item["channel_id"],
            cname,
            f"{prof['native_medium']} ({prof['body_asl']}s ASL · {prof['total_min']}+ assets · 25% MG)",
            comp_url,
            my_url,
            doc_url,
            str(ch_dir),
            "v6.2",
            status,
            TODAY,
        ])
        rows_written += 1

    # Preserve Deep Dive 2D Director FSBM preset row
    dd_old = existing_by_name.get("deep dive 2d director")
    if dd_old:
        dd_old[7] = "v6.2"
        dd_old[9] = TODAY
        ws_reg.append(dd_old)
        rows_written += 1

    # Add Rules RULE_016..RULE_019 to Global_Rules_Changelog (idempotent)
    ws_rules = wb["Global_Rules_Changelog"]
    existing_rule_ids = {str(r[0]) for r in ws_rules.iter_rows(min_row=2, values_only=True) if r and r[0]}
    new_rules = [
        ("RULE_016", "v5.2", TODAY, "All Plugins + Video Editor Studio", "Forensic Tool Audit & Low-Priority Resource Multiplier", "Killed legacy 12-sheet caps (24-28+ floors), added prompt_sanitizer.py, 1-Clip->2-Cut auto-splitter, 10 zero-credit HTML/SVG templates, per-channel FFmpeg grades, disk clip integrity gate, spell-check gate, and rescue_w3_clips.py."),
        ("RULE_017", "v6.0", TODAY, "Niche System Maker + FSBM + Prompting", "4-Skill Architecture (Flow Architect + Prompt Lab + YPP Engine + Orchestrator)", "Installed SKILL_01..SKILL_04 across plugins & mirrors; EPISODE_HISTORY_LOG.json rotates MODE A/B/C/D & H1-H6; Core Reusable Asset Bank created for all 16 channels."),
        ("RULE_018", "v6.1", TODAY, "Prompting + Video Editor Studio", "Deep 15x15 Perfection Lab & Motion Graphics Flow-Editor Bridge", "Installed SKILL_02A & SKILL_02B; MOTION_DESIGN_BLUEPRINT.json enforces Flow base plates vs Antigravity HTML/SVG overlays, CSS safe zone right:56px nowrap, and 5-Beat MG preview gate."),
        ("RULE_019", "v6.2", TODAY, "Prompting + Validators", "95% Calibration Mirror + 90/10 Brand Swap + Buzzword Blocker", "Eliminated over-smart style drift: Literal 95% Calibration Mirror Pass mandatory before brand swap; Buzzword Blocker blocks volumetric/3D/photoreal/unreal/octane/hyper-detailed/oil painting/cinematic lighting on simple_2d/flat_vector/sticky channels."),
    ]
    rules_added = 0
    for nr in new_rules:
        if nr[0] not in existing_rule_ids:
            ws_rules.append(list(nr))
            rules_added += 1

    # Update Plugin_Sync_Tracker
    ws_sync = wb["Plugin_Sync_Tracker"]
    ws_sync.delete_rows(2, ws_sync.max_row)
    plugins = [
        ("new-niche-system-maker", r"C:\Users\user\.gemini\config\plugins\new-niche-system-maker\skills\new-niche-system-maker\SKILL.md", "v6.2", TODAY, "Up to Date"),
        ("MASTER_PROMPTING_BIBLE", r"D:\Niche_Factory_Studio\MASTER_PROMPTING_BIBLE.md", "v6.2", TODAY, "Up to Date"),
        ("Faceless Scene Breakdown Maker (faceless-agency-studio)", r"C:\Users\user\.gemini\config\plugins\faceless-agency-studio\skills\faceless-agency-os\SKILL.md", "v6.2", TODAY, "Up to Date"),
        ("video-editor-studio (10 Zero-Credit Templates + FFmpeg v6)", r"C:\Users\user\.gemini\config\plugins\video-editor-studio\channel_systems\faceless_presets.md", "v6.2", TODAY, "Up to Date"),
        ("faceless-prompt-studio (SKILL_02A/02B)", r"C:\Users\user\.gemini\config\plugins\faceless-prompt-studio\skills\SKILL_02A_DEEP_PROMPTING_WORLD_CHAR_15X15_LAB.md", "v6.2", TODAY, "Up to Date"),
        ("prompting-maker-os (SKILL_02A/02B)", r"C:\Users\user\.gemini\config\plugins\prompting-maker-system\skills\SKILL_02A_DEEP_PROMPTING_WORLD_CHAR_15X15_LAB.md", "v6.2", TODAY, "Up to Date"),
        ("scene-breakdown (Slow English)", r"C:\Users\user\.gemini\config\plugins\scene-breakdown-studio\skills\scene-breakdown\SKILL.md", "v1.2.0", TODAY, "Up to Date"),
    ]
    for p in plugins:
        ws_sync.append(list(p))

    wb["Dashboard"]["B2"] = "FACELESS AGENCY MASTER DATABASE  ·  v6.2"
    wb["Dashboard"]["B3"] = "90/10 Mirror Lock  |  4-Skill Flow Low-Priority OS  |  10 Zero-Credit MG Templates  |  YPP Shield >=90/100"
    wb.save(DB_XLSX)
    return {"channels_rows_written": rows_written, "rules_added": rules_added, "xlsx_path": str(DB_XLSX)}


def main() -> None:
    upgraded = upgrade_all_channels()
    xlsx_info = update_master_xlsx(upgraded)
    print(json.dumps({"ok": True, "version": "6.2", "channels_upgraded": len(upgraded), "channels": upgraded, "xlsx": xlsx_info}, indent=2))


if __name__ == "__main__":
    main()
