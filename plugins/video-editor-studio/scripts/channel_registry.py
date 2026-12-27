"""Unified v10.1 Strict-Isolation Channel Registry (Faceless Autonomous Motion Studio vs Slow English Family Studio).

HARD ISOLATION LAW (USER RULE #1):
- Every channel carries explicit `workflow_type: "faceless" | "slow_english"` (and matching `niche`).
- `faceless` channels (CH_001..CH_016 + AST_001..AST_003 + custom faceless):
    * VO silence trim > 0.45s, AST_* LUTs, 25%-35% 40+ Broadcast Templates, 7-Gate Code-Rescue enabled.
    * NEVER lists or mixes with Tony Baby, Anna, Robert, Miller Baby, etc.
- `slow_english` channels (10 Family/Baby channels + custom slow_english):
    * Preserves 100% of 0.15s spoken dialogue safety buffer, family lip-sync protection, slow_english_presets.md.
    * Zero faceless mechanical X-ray / code-rescue interference (`code_rescue_enabled = False`).
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

STUDIO_ROOT = Path(__file__).resolve().parent.parent
CUSTOM_CHANNELS_FILE = STUDIO_ROOT / "workspace" / "custom_channels.json"
EDITOR_CONFIG_FILE = STUDIO_ROOT / "workspace" / "editor_config.json"

VALID_WORKFLOWS = ("faceless", "slow_english")


def normalize_workflow_type(value: str, strict: bool = True) -> str:
    raw = re.sub(r"[\s\-]+", "_", str(value or "").strip().lower())
    if raw in ("faceless", "fl", "faceless_v10", "autonomous_faceless"):
        return "faceless"
    if raw in ("slow_english", "se", "slowenglish", "family", "baby"):
        return "slow_english"
    if strict:
        raise ValueError(
            f"WORKFLOW_ISOLATION_VIOLATION: Invalid workflow_type '{value}'. "
            f"Must be one of {VALID_WORKFLOWS}."
        )
    return "faceless"


COMPETITOR_POOLS: dict[str, list[dict[str, Any]]] = {
    "baby": [
        {"name": "CA Daily English", "url": "https://www.youtube.com/@CADailyEnglish/videos", "style": "Fast stakes, lively prop SFX, instant hook"},
        {"name": "DG Slow English", "url": "https://www.youtube.com/@DGSlowEnglish/videos", "style": "Uh-Oh -> Freeze -> Phew micro-suspense holds"},
        {"name": "Paper Slow English", "url": "https://www.youtube.com/@PaperSlowEnglish/videos", "style": "Playful reverse-psychology timing"},
        {"name": "Let's Talk English", "url": "https://www.youtube.com/@LetsTalkEnglish888/videos", "style": "Physical hazard contrast + visual proof"},
        {"name": "Milo's Story English", "url": "https://www.youtube.com/@MiloStoryEnglish888/videos", "style": "Chain reaction + STEM visual demo pacing"},
        {"name": "Grace Daily English", "url": "https://www.youtube.com/@GraceDailyEnglish/videos", "style": "5-scene mute-readable cold open"},
    ],
    "fam": [
        {"name": "Grace Daily English", "url": "https://www.youtube.com/@GraceDailyEnglish/videos", "style": "Warm sibling pacing + reaction holds"},
        {"name": "Family Story English", "url": "https://www.youtube.com/@FamilyStoryEnglish/videos", "style": "Emotional clarity + ECU clue holds"},
        {"name": "Slow English Stories (Pip & Lily)", "url": "https://www.youtube.com/@SlowEnglishStoriesFamily/videos", "style": "Sibling tension, proof reveal, clear A2 pauses"},
        {"name": "Learn With Parker", "url": "https://www.youtube.com/@LearnWithParkerFamily/videos", "style": "Steady conversational listening cadence"},
        {"name": "AJ Family English", "url": "https://www.youtube.com/@AJFamilyEnglish/videos", "style": "School & family sitcom rhythm"},
        {"name": "K4U Talk & Learn", "url": "https://www.youtube.com/@K4UTalk-and-Learn/videos", "style": "Clean phrase breathing gaps"},
        {"name": "Ana Daily English", "url": "https://www.youtube.com/@AnaDailyEnglishYT/videos", "style": "Soft domestic drama timing"},
        {"name": "Elisha English", "url": "https://www.youtube.com/@Elisha-v2g/videos", "style": "Natural everyday pacing"},
    ],
    "faceless": [
        {"name": "Born in Lore", "url": "https://www.youtube.com/@Borninlore/videos", "style": "v10.1 AST_004+005 4-engine Netflix 2D fast cuts (2.2s/2.8s)", "recommended_for": ["born_in_lore", "deep_dive_2d", "three_brothers_anime", "salman_farsi_anime"]},
        {"name": "The Opening", "url": "https://www.youtube.com/@theopeningproject/videos", "style": "v10.1 AST_006 35mm atmospheric cinema (3.4s/4.2s ASL)", "recommended_for": ["the_opening"]},
        {"name": "Beyond the Blue", "url": "https://www.youtube.com/@OfficialBeyondTheBlue/videos", "style": "v10.1 AST_008 5-engine deep-sea doc (3.8s/5.5s ASL)", "recommended_for": ["beyond_the_blue"]},
        {"name": "Forgotten Fleet", "url": "https://www.youtube.com/@ForgottenFleet1/videos", "style": "v10.1 AST_007 5-engine naval archival doc (3.0s/4.2s ASL)", "recommended_for": ["forgotten_fleet"]},
        {"name": "Fatally Curious", "url": "https://www.youtube.com/@FatallyCurious/videos", "style": "v10.1 AST_009 5-engine hazard doc + risers (2.8s/3.6s ASL)", "recommended_for": ["fatally_curious"]},
        {"name": "Grim History 2D", "url": "https://www.youtube.com/@BernardAnimationOfficial/videos", "style": "v10.1 AST_010 Sticky 2D hand-inked history (2.4s/3.0s ASL)", "recommended_for": ["grim_history_2d"]},
        {"name": "Lost Motors Archive", "url": "https://www.youtube.com/@BritainsLostCars1/videos", "style": "v10.1 AST_011 Trans-Atlantic forensic auto + X-Ray (3.0s/3.8s ASL)", "recommended_for": ["lost_motors_archive"]},
        {"name": "Imaginary Survival POV", "url": "https://www.youtube.com/@YourImaginaryLifeYT/videos", "style": "v10.1 AST_012 Flat-vector 2D snow/cabin survival (2.8s/3.8s ASL)", "recommended_for": ["imaginary_survival_pov"]},
        {"name": "Iron Chronicle Military Doc", "url": "https://www.youtube.com/@Yarnhub/videos", "style": "v10.1 AST_003 5-engine Dark-3D aviation doc (2.2s/2.9s ASL)", "recommended_for": ["iron_chronicle_3d", "unreal_dark3d_aviation"]},
        {"name": "POV Science Explores", "url": "https://www.youtube.com/@RaphExplores/videos", "style": "v10.1 AST_013 Simple 2D cartoon science (2.2s/2.8s ASL)", "recommended_for": ["pov_science_explores"]},
        {"name": "Depth Theory", "url": "https://www.youtube.com/@depththeoryofficial/videos", "style": "Immersion survival cuts + danger holds (2.6s/3.2s)", "recommended_for": ["depth_theory"]},
        {"name": "Deep Dive 2D", "url": "https://www.youtube.com/@DeepDive2D/videos", "style": "Word-synced 3s vector docu cuts", "recommended_for": ["deep_dive_2d", "born_in_lore"]},
    ],
}


def _se(
    channel_id: str,
    key: str,
    name: str,
    folder: str,
    pool: str,
    clip_sec: float,
    xfade: str,
    xfade_dur: float,
    bgm_mood: str,
    motion: str,
    keywords: list[str],
    summary: str,
) -> dict[str, Any]:
    return {
        "channel_id": channel_id,
        "key": key,
        "name": name,
        "folder": folder,
        "niche": "slow_english",
        "workflow_type": "slow_english",
        "pool": pool,
        "handle": "",
        "ast_styles": [],
        "palette_hex": ["#1E3A8A", "#F8FAFC", "#F59E0B"],
        "requires_external_audio": False,
        "dialogue_buffer_sec": 0.15,
        "silence_trim_sec": 0.0,
        "lip_sync_protected": True,
        "code_rescue_enabled": False,
        "mg_target_pct": "0%-5% (Vocab Card / Clean A1-A2 Captions Only)",
        "hook_asl_sec": clip_sec,
        "target_clip_seconds": clip_sec,
        "head_trim_sec": 0.15,
        "tail_trim_sec": 0.15,
        "xfade": xfade,
        "xfade_dur": xfade_dur,
        "motion_style": motion,
        "color_grade": "warm_clean",
        "bgm_mood": bgm_mood,
        "bgm_duck_db": -19.0,
        "master_lufs": -14.0,
        "competitors": COMPETITOR_POOLS[pool],
        "bible_file": "channel_systems/slow_english_presets.md",
        "edit_skill_file": "channel_systems/slow_english_presets.md",
        "status": "ACTIVE_ISOLATED_SE",
        "keywords": keywords,
        "summary": summary,
    }


def _fl(
    channel_id: str,
    key: str,
    name: str,
    folder: str,
    handle: str,
    ast_styles: list[str],
    palette_hex: list[str],
    hook_sec: float,
    clip_sec: float,
    tail_trim_sec: float,
    xfade: str,
    xfade_dur: float,
    bgm_mood: str,
    motion: str,
    color_grade: str,
    keywords: list[str],
    summary: str,
    status: str = "ACTIVE_V10_FACELESS",
) -> dict[str, Any]:
    skill_prefix = channel_id if channel_id.startswith(("CH_", "AST_")) else f"CH_{key.upper()}"
    return {
        "channel_id": channel_id,
        "key": key,
        "name": name,
        "folder": folder,
        "niche": "faceless",
        "workflow_type": "faceless",
        "pool": "faceless",
        "handle": handle,
        "ast_styles": ast_styles,
        "palette_hex": palette_hex[:3] if len(palette_hex) >= 3 else ["#0F172A", "#334155", "#D97706"],
        "requires_external_audio": True,
        "dialogue_buffer_sec": 0.0,
        "silence_trim_sec": 0.45,
        "lip_sync_protected": False,
        "code_rescue_enabled": True,
        "mg_target_pct": "25%-35%",
        "hook_asl_sec": hook_sec,
        "target_clip_seconds": clip_sec,
        "head_trim_sec": 0.0,
        "tail_trim_sec": tail_trim_sec,
        "xfade": xfade,
        "xfade_dur": xfade_dur,
        "motion_style": motion,
        "color_grade": color_grade,
        "bgm_mood": bgm_mood,
        "bgm_duck_db": -20.0,
        "master_lufs": -14.0,
        "competitors": [c for c in COMPETITOR_POOLS["faceless"] if handle and handle.lower().lstrip("@") in c["url"].lower()] or COMPETITOR_POOLS["faceless"][:3],
        "bible_file": "channel_systems/faceless_presets.md",
        "edit_skill_file": f"channel_edit_skills/{skill_prefix}_{key}_EDIT_SKILL.md",
        "status": status,
        "keywords": keywords,
        "summary": summary,
    }


PRESET_CHANNELS: dict[str, dict[str, Any]] = {
    # =========================================================================
    # WORKSPACE B: 10 ISOLATED SLOW ENGLISH FAMILY CHANNELS (ZERO FACELESS MIX)
    # =========================================================================
    "robert": _se("SE_001", "robert", "Robert Family (Slow English)", "Robert", "fam", 9.5, "dissolve", 0.25, "warm_acoustic", "subtle_zoom", ["robert", "scarlett", "steve", "bruno"], "Family/Emotional 10s sitcom pacing, 0.15s dialogue buffer, warm dissolve & acoustic bed."),
    "jack": _se("SE_002", "jack", "Jack Family (Slow English)", "Jack_Family", "fam", 9.5, "smoothleft", 0.22, "warm_acoustic", "subtle_zoom", ["jack", "emma jack", "lily", "noah"], "Manhattan family emotional edit, 0.15s dialogue buffer, crisp cut-on-action."),
    "carter": _se("SE_003", "carter", "Carter Family (Slow English)", "Carter_Family", "fam", 9.5, "fade", 0.30, "warm_piano", "slow_push", ["carter", "michael", "isabella", "barnaby"], "Heartfelt Miami family rhythm, 0.15s dialogue buffer, soft piano BGM."),
    "andrew": _se("SE_004", "andrew", "Andrew Family (Slow English)", "Andrew_Family", "fam", 9.5, "slideleft", 0.22, "light_quirky", "subtle_zoom", ["andrew", "charlotte", "zoe", "team red"], "Sibling challenge & comedy pacing, lip-sync protected."),
    "tony_baby": _se("SE_005", "tony_baby", "Tony Baby (Slow English)", "Tony_Baby", "baby", 5.8, "dissolve", 0.18, "playful_quirky", "dynamic_kenburns", ["tony", "baby leo", "scarlet", "whiskers"], "Fast 6s toddler mischief edit + playful SFX, 0.15s speech buffer."),
    "miller_baby": _se("SE_006", "miller_baby", "Miller Baby (Slow English)", "Miller_Baby", "baby", 5.8, "dissolve", 0.18, "playful_quirky", "dynamic_kenburns", ["miller baby", "mr. waffles", "henry", "biscuit"], "Fast 6s near-miss toddler comedy + pop SFX, 0.15s speech buffer."),
    "miller_gvb": _se("SE_007", "miller_gvb", "Miller Good vs Bad (Slow English)", "Miller_Good_vs_Bad", "baby", 9.5, "wipeleft", 0.22, "cheerful_story", "subtle_zoom", ["good vs bad", "miller gvb"], "Crisp A/B contrast transitions, lip-sync protected."),
    "passion": _se("SE_008", "passion", "Passion Watson (Slow English)", "Passion_Watson", "baby", 9.5, "dissolve", 0.22, "light_playful", "subtle_zoom", ["passion", "watson", "charlie", "ben", "amy"], "Expressive toddler reaction holds, 0.15s dialogue buffer."),
    "anna": _se("SE_009", "anna", "Anna Chen / Naughty Daisy (Slow English)", "Anna_Chen", "baby", 9.5, "fade", 0.25, "calm_warm", "subtle_zoom", ["anna", "chen", "daisy", "naughty daisy", "sophie", "david"], "Porcelain-bright clean A1 pace + soft chimes, 0.15s dialogue buffer."),
    "husky": _se("SE_010", "husky", "Husky Police (Slow English)", "Husky_Police", "baby", 9.5, "slideleft", 0.22, "upbeat_adventure", "dynamic_kenburns", ["husky", "police", "k9"], "Upbeat K9 rescue rhythm, lip-sync protected."),

    # =========================================================================
    # WORKSPACE A: FACELESS AUTONOMOUS MOTION STUDIO (v10.1 — CH_001..016 + AST)
    # =========================================================================
    "the_opening": _fl("CH_001", "the_opening", "CH_001 · The Opening (@theopeningproject · AST_006)", "The_Opening", "@theopeningproject", ["AST_006"], ["#1A202C", "#4A5568", "#C89B6E"], 3.4, 4.2, 1.0, "fade", 0.45, "minimal_solo_piano_ambient", "slow_push", "the_opening_filmic_v51", ["the opening", "opening", "being born", "ast_006", "ch_001"], "v10.1 AST_006 Reality-First 35mm cinema (3.4s/4.2s ASL · NO char sheets · LOCK SHEET + 60+ B-Roll)."),
    "born_in_lore": _fl("CH_002", "born_in_lore", "CH_002 · Born in Lore (@Borninlore · AST_004+005)", "Born_In_Lore", "@Borninlore", ["AST_004", "AST_005"], ["#7C2D12", "#D9A05B", "#1F2937"], 2.2, 2.8, 1.2, "slideleft", 0.15, "quirky_plucked_chamber_groove", "punch_zoom", "born_in_lore_netflix_v80", ["born in lore", "borninlore", "ast_004", "ast_005", "joel", "trevor", "ch_002"], "v10.1 AST_004+005 4-engine Netflix 2D (2.2s/2.8s ASL · 6 BIL_* + 40+ v10 templates)."),
    "forgotten_fleet": _fl("CH_003", "forgotten_fleet", "CH_003 · Forgotten Fleet (@ForgottenFleet1 · AST_007)", "Forgotten_Fleet", "@ForgottenFleet1", ["AST_007"], ["#0F172A", "#334155", "#B45309"], 3.0, 4.2, 1.0, "dissolve", 0.25, "deep_naval_brass_drone", "slow_push", "forgotten_fleet_filmic_v51", ["forgotten fleet", "naval", "battleship", "destroyer", "ast_007", "ch_003"], "v10.1 AST_007 5-engine naval archival doc (3.0s/4.2s ASL · 4-palette cycle · radar/map overlays)."),
    "beyond_the_blue": _fl("CH_004", "beyond_the_blue", "CH_004 · Beyond the Blue (@OfficialBeyondTheBlue · AST_008)", "Beyond_The_Blue", "@OfficialBeyondTheBlue", ["AST_008"], ["#07131D", "#1E3A5F", "#0E7490"], 3.8, 5.5, 1.0, "dissolve", 0.25, "sub_bass_ocean_pulse", "dynamic_kenburns", "beyond_the_blue_filmic_v51", ["beyond the blue", "abyss", "ocean", "megalodon", "ast_008", "ch_004"], "v10.1 AST_008 5-engine ocean doc (3.8s/5.5s ASL · sat 0.78 · luma>=22 · DEPTH_BADGE_SAFE)."),
    "fatally_curious": _fl("CH_005", "fatally_curious", "CH_005 · Fatally Curious (@FatallyCurious · AST_009)", "Fatally_Curious", "@FatallyCurious", ["AST_009"], ["#18181B", "#3F3F46", "#EA580C"], 2.8, 3.6, 1.0, "fadefast", 0.20, "tense_percussive_pulse", "dynamic_kenburns", "fatally_curious_filmic_v51", ["fatally curious", "hazard", "everest", "disaster", "ast_009", "ch_005"], "v10.1 AST_009 5-engine extreme geography & hazards (2.8s/3.6s ASL · pressure/stress code rescue)."),
    "grim_history_2d": _fl("CH_009", "grim_history_2d", "CH_009 · Grim History 2D (@BernardAnimationOfficial · AST_010)", "Grim_History_2D", "@grim_history_2d", ["AST_010"], ["#292524", "#E7E5E4", "#A16207"], 2.4, 3.0, 1.2, "slideleft", 0.16, "dry_pizzicato_harpsichord", "punch_zoom", "grim_history_2d_filmic_v51", ["grim history 2d", "bernard", "parchment", "ast_010", "ch_009"], "v10.1 AST_010 Sticky 2D hand-inked history (2.4s/3.0s ASL · 1.28x 2-cut · spotlight/archival cards)."),
    "lost_motors_archive": _fl("CH_010", "lost_motors_archive", "CH_010 · Lost Motors Archive (@BritainsLostCars1 · AST_011)", "Lost_Motors_Archive", "@lost_motors_archive", ["AST_011"], ["#07131D", "#334155", "#D97706"], 3.0, 3.8, 1.3, "dissolve", 0.22, "nostalgic_uk_strings_guitar", "dynamic_kenburns", "lost_motors_v70_transatlantic_forensic", ["lost motors archive", "britainslostcars", "lma_", "ast_011", "ch_010"], "v10.1 AST_011 Trans-Atlantic forensic auto + Engine SVG Code-Rescue (3.0s/3.8s ASL · 12 LMA_* + v10)."),
    "imaginary_survival_pov": _fl("CH_011", "imaginary_survival_pov", "CH_011 · Imaginary Survival POV (@YourImaginaryLifeYT · AST_012)", "Imaginary_Survival_POV", "@imaginary_survival_pov", ["AST_012"], ["#1E242B", "#475569", "#D97706"], 2.8, 3.8, 1.2, "dissolve", 0.22, "sparse_acoustic_wind_cello", "dynamic_kenburns", "imaginary_survival_pov_filmic_v51", ["imaginary survival pov", "yourimaginarylife", "snow cabin", "ast_012", "ch_011"], "v10.1 AST_012 Flat-vector 2D snow/amber survival (2.8s/3.8s ASL · resource HUD & route maps)."),
    "iron_chronicle_3d": _fl("CH_012", "iron_chronicle_3d", "CH_012 · Iron Chronicle Military Doc (@Yarnhub · AST_003)", "Iron_Chronicle_3D", "@iron_chronicle_3d", ["AST_003"], ["#36402F", "#5E7A99", "#60A5FA"], 2.2, 2.9, 1.2, "fadefast", 0.16, "modern_tactical_string_tension", "punch_zoom", "iron_chronicle_v70_ast003", ["iron chronicle", "yarnhub", "ast_003", "ic_", "ch_012"], "v10.1 AST_003 5-engine Dark-3D aviation doc (2.2s/2.9s ASL · 6 IC_* + 3D wireframe/radar rescue)."),
    "pov_science_explores": _fl("CH_014", "pov_science_explores", "CH_014 · POV Science Explores (@RaphExplores · AST_013)", "POV_Science_Explores", "@pov_science_explores", ["AST_013"], ["#071726", "#E8E2D5", "#22D3EE"], 2.2, 2.8, 1.2, "slideleft", 0.15, "crisp_scientific_synth_beat", "punch_zoom", "pov_science_explores_filmic_v51", ["pov science explores", "raphexplores", "xray science", "ast_013", "ch_014"], "v10.1 AST_013 Simple 2D cartoon science (2.2s/2.8s ASL · CODE_BIO_ANATOMY_PULSE & cyan X-ray)."),

    # Extra Forged Downloads Visual DNA Channels (AST_001..AST_003)
    "three_brothers_anime": _fl("AST_001", "three_brothers_anime", "AST_001 · Three Brothers Historical Anime (Cel 2D)", "Three_Brothers_Anime", "@three_brothers_anime", ["AST_001"], ["#1C2D45", "#C98532", "#7D725E"], 2.4, 3.1, 1.1, "dissolve", 0.20, "historical_oud_strings_cinematic", "dynamic_kenburns", "cel_anime_sepia_v10", ["three brothers", "three_brothers_anime", "ast_001", "historical anime"], "v10.1 AST_001 Hand-drawn 2D historical cel anime (2.4s/3.1s ASL · ANIME_CINEMATIC_SUBTITLE_BAR)."),
    "salman_farsi_anime": _fl("AST_002", "salman_farsi_anime", "AST_002 · Salman Farsi Historical Anime (Theatrical 2D)", "Salman_Farsi_Anime", "@salman_farsi_anime", ["AST_002"], ["#1E324A", "#4D6778", "#D4882E"], 2.5, 3.2, 1.1, "dissolve", 0.22, "poetic_eastern_orchestral_drone", "slow_push", "theatrical_gold_anime_v10", ["salman farsi", "salman_farsi_anime", "ast_002", "theatrical anime"], "v10.1 AST_002 Feature-film 2D historical anime (2.5s/3.2s ASL · ANIME_CINEMATIC_SUBTITLE_BAR + map arcs)."),
    "unreal_dark3d_aviation": _fl("AST_003", "unreal_dark3d_aviation", "AST_003 · Unreal Dark-3D Aviation Doc (Kodachrome 35mm)", "Unreal_Dark3D_Aviation", "@Yarnhub", ["AST_003"], ["#36402F", "#5E7A99", "#B56A2C"], 2.2, 2.9, 1.2, "fadefast", 0.16, "modern_tactical_string_tension", "punch_zoom", "iron_chronicle_v70_ast003", ["unreal dark3d aviation", "unreal_dark3d_aviation", "ast_003", "aviation 3d"], "v10.1 AST_003 Kodachrome 35mm Dark-3D aviation doc (2.2s/2.9s ASL · tactical radar & ordnance cutaway)."),

    # Secondary / On-Hold Faceless Presets (kept backward-compatible under Faceless only)
    "depth_theory": _fl("CH_006", "depth_theory", "CH_006 · Depth Theory (@depththeoryofficial · On Hold)", "Depth_Theory", "@depththeoryofficial", [], ["#0F172A", "#1E293B", "#0EA5E9"], 2.6, 3.2, 1.0, "fadefast", 0.20, "minimal_low_rumble_synth", "tension_push", "moody_slate", ["depth theory", "survival", "broken rule", "ch_006"], "2nd-person survival tension pacing (2.6s/3.2s).", status="INACTIVE_ON_HOLD"),
    "deep_dive_2d": _fl("CH_017", "deep_dive_2d", "Deep Dive 2D Director (@DeepDive2D · Legacy Preset)", "Deep_Dive_2D", "@DeepDive2D", [], ["#1E293B", "#334155", "#38BDF8"], 2.4, 3.0, 1.0, "wipeleft", 0.18, "rhythmic_docu_bed", "punch_zoom", "vibrant_clean", ["deep dive", "2d director", "3s"], "Word-synced 3s vector docu cadence.", status="LEGACY_PRESET"),
}


def _enrich_channel_entry(k: str, ch: dict[str, Any], custom_comps: dict[str, Any], ref_videos: dict[str, Any]) -> dict[str, Any]:
    wf = normalize_workflow_type(ch.get("workflow_type") or ch.get("niche") or "slow_english", strict=False)
    ch["workflow_type"] = wf
    ch["niche"] = wf
    if wf == "faceless":
        ch.setdefault("channel_id", f"CUST_FL_{k.upper()[:12]}")
        ch.setdefault("requires_external_audio", True)
        ch["dialogue_buffer_sec"] = 0.0
        ch.setdefault("silence_trim_sec", 0.45)
        ch["lip_sync_protected"] = False
        ch.setdefault("code_rescue_enabled", True)
        ch.setdefault("mg_target_pct", "25%-35%")
        ch.setdefault("bible_file", "channel_systems/faceless_presets.md")
        ch.setdefault("edit_skill_file", f"channel_edit_skills/{ch['channel_id']}_{k}_EDIT_SKILL.md")
        pool_key = "faceless"
    else:
        ch.setdefault("channel_id", f"CUST_SE_{k.upper()[:12]}")
        ch["requires_external_audio"] = False
        ch["dialogue_buffer_sec"] = 0.15
        ch["silence_trim_sec"] = 0.0
        ch["lip_sync_protected"] = True
        ch["code_rescue_enabled"] = False
        ch["mg_target_pct"] = "0%-5% (Vocab Card / Clean A1-A2 Captions Only)"
        ch.setdefault("bible_file", "channel_systems/slow_english_presets.md")
        ch.setdefault("edit_skill_file", "channel_systems/slow_english_presets.md")
        pool_key = ch.get("pool") if ch.get("pool") in ("fam", "baby") else "fam"

    edit_skill_rel = ch.get("edit_skill_file", "")
    ch["edit_skill_exists"] = bool(edit_skill_rel and (STUDIO_ROOT / edit_skill_rel).is_file())

    pool_list = COMPETITOR_POOLS.get(pool_key, COMPETITOR_POOLS["fam"])
    if pool_key == "faceless":
        own = [
            c for c in pool_list
            if k in c.get("recommended_for", [])
            or (ch.get("handle") and ch["handle"].lower().lstrip("@") in c["url"].lower())
        ]
        peers = [c for c in pool_list if c not in own]
        top2 = (own + peers)[:2]
    else:
        top2 = list(pool_list[:2])
    ch["top_2_recommended"] = top2
    ch["all_competitors"] = pool_list
    ch["saved_custom_urls"] = custom_comps.get(k, [])
    ch["saved_reference_videos"] = ref_videos.get(k, [])
    return ch


def load_all_channels() -> dict[str, dict[str, Any]]:
    channels = {k: dict(v) for k, v in PRESET_CHANNELS.items()}
    cfg = load_editor_config()
    custom_comps = cfg.get("custom_competitors", {})
    ref_videos = cfg.get("reference_videos", {})

    if CUSTOM_CHANNELS_FILE.exists():
        try:
            custom = json.loads(CUSTOM_CHANNELS_FILE.read_text(encoding="utf-8"))
            if isinstance(custom, dict):
                for k, v in custom.items():
                    if not isinstance(v, dict):
                        continue
                    # Prevent a custom entry from ever silently flipping a preset channel's workflow_type!
                    if k in PRESET_CHANNELS:
                        preset_wf = PRESET_CHANNELS[k]["workflow_type"]
                        cand_wf = normalize_workflow_type(v.get("workflow_type") or v.get("niche") or preset_wf, strict=False)
                        if cand_wf != preset_wf:
                            continue
                        merged = dict(PRESET_CHANNELS[k])
                        merged.update(v)
                        merged["workflow_type"] = preset_wf
                        merged["niche"] = preset_wf
                        channels[k] = merged
                    else:
                        channels[k] = dict(v)
        except Exception:
            pass

    for k in list(channels.keys()):
        channels[k] = _enrich_channel_entry(k, channels[k], custom_comps, ref_videos)
    return channels


def get_channels_by_workflow(workflow_type: str) -> list[dict[str, Any]]:
    """Return channels strictly belonging to ONE isolated workspace (`faceless` OR `slow_english`)."""
    wf = normalize_workflow_type(workflow_type, strict=True)
    all_ch = load_all_channels()
    return [ch for ch in all_ch.values() if ch.get("workflow_type") == wf]


def resolve_channel(identifier: str) -> dict[str, Any] | None:
    """Resolve a channel by key/slug or channel_id (e.g. `born_in_lore`, `CH_002`, `AST_001`)."""
    ident = str(identifier or "").strip()
    if not ident:
        return None
    all_ch = load_all_channels()
    if ident in all_ch:
        return all_ch[ident]
    low = ident.lower()
    for k, ch in all_ch.items():
        if k.lower() == low or str(ch.get("channel_id", "")).lower() == low:
            return ch
    return None


def assert_workflow_isolation(channel_identifier: str, expected_workflow: str) -> dict[str, Any]:
    """Raise ValueError immediately if an operation attempts to cross Faceless <-> Slow English boundary."""
    wf = normalize_workflow_type(expected_workflow, strict=True)
    ch = resolve_channel(channel_identifier)
    if ch is None:
        raise ValueError(f"Unknown channel '{channel_identifier}' in Video Editor Studio registry.")
    actual = ch.get("workflow_type")
    if actual != wf:
        raise ValueError(
            f"WORKFLOW_ISOLATION_VIOLATION: Channel '{ch['key']}' ({ch.get('channel_id')}) belongs to "
            f"'{actual}' workspace and CANNOT be processed or mutated by a '{wf}' workflow!"
        )
    return ch


def save_channel_references(channel_key: str, custom_urls: list[str], reference_videos: list[str]) -> dict[str, Any]:
    cfg = load_editor_config()
    cc = dict(cfg.get("custom_competitors", {}))
    rv = dict(cfg.get("reference_videos", {}))
    cc[channel_key] = [u.strip() for u in custom_urls if str(u).strip()]
    rv[channel_key] = [p.strip() for p in reference_videos if str(p).strip()]
    return save_editor_config({"custom_competitors": cc, "reference_videos": rv})


def load_editor_config(env_defaults: dict[str, str] | None = None) -> dict[str, Any]:
    defaults = env_defaults or {}
    cfg: dict[str, Any] = {
        "local_output_dir": defaults.get("LOCAL_OUTPUT_DIR", r"D:\Video_Editor_Studio_Exports"),
        "slow_english_music_dir": defaults.get("SLOW_ENGLISH_MUSIC_DIR", r"D:\Video_Editor_Assets\Music_Slow_English"),
        "faceless_music_dir": defaults.get("FACELESS_MUSIC_DIR", r"D:\Video_Editor_Assets\Music_Faceless"),
        "sfx_dir": defaults.get("SFX_DIR", r"D:\Video_Editor_Assets\SFX"),
        "active_workspace_mode": "faceless",
        "custom_competitors": {},
        "reference_videos": {},
    }
    if EDITOR_CONFIG_FILE.exists():
        try:
            loaded = json.loads(EDITOR_CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                cfg.update(loaded)
        except Exception:
            pass
    return cfg


def save_editor_config(updates: dict[str, Any], env_defaults: dict[str, str] | None = None) -> dict[str, Any]:
    cfg = load_editor_config(env_defaults)
    cfg.update({k: v for k, v in updates.items() if v is not None})
    EDITOR_CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
    EDITOR_CONFIG_FILE.write_text(json.dumps(cfg, indent=2, ensure_ascii=False), encoding="utf-8")
    return cfg


def save_custom_channel(
    name: str,
    niche: str = "slow_english",
    handle: str = "",
    target_clip_seconds: float = 6.0,
    xfade: str = "dissolve",
    bgm_mood: str = "warm_acoustic",
    competitor_urls: list[str] | None = None,
    notes: str = "",
    *,
    key: str = "",
    channel_id: str = "",
    workflow_type: str = "",
    ast_styles: list[str] | None = None,
    palette_hex: list[str] | None = None,
    hook_asl_sec: float | None = None,
    tail_trim_sec: float | None = None,
    color_grade: str = "",
    edit_skill_file: str = "",
    dry_run: bool = False,
) -> dict[str, Any]:
    wf = normalize_workflow_type(workflow_type or niche or "slow_english", strict=True)
    is_faceless = wf == "faceless"

    raw_slug = re.sub(r"[^a-z0-9]+", "_", (key.strip() or name.strip()).lower()).strip("_") or "custom"
    resolved_key = key.strip().lower() if key.strip() else (
        f"custom_{raw_slug}" if not raw_slug.startswith(("custom_", "ast_", "ch_")) and raw_slug not in PRESET_CHANNELS else raw_slug
    )
    resolved_key = re.sub(r"[^a-z0-9_]+", "_", resolved_key).strip("_")

    # Enforce Zero Cross-Workflow Mutation!
    if resolved_key in PRESET_CHANNELS and PRESET_CHANNELS[resolved_key]["workflow_type"] != wf:
        raise ValueError(
            f"WORKFLOW_ISOLATION_VIOLATION: Cannot register '{resolved_key}' as '{wf}' because it is "
            f"already locked in '{PRESET_CHANNELS[resolved_key]['workflow_type']}' workspace!"
        )

    existing: dict[str, Any] = {}
    if CUSTOM_CHANNELS_FILE.exists():
        try:
            existing = json.loads(CUSTOM_CHANNELS_FILE.read_text(encoding="utf-8"))
            if not isinstance(existing, dict):
                existing = {}
        except Exception:
            existing = {}

    if resolved_key in existing:
        ex_wf = normalize_workflow_type(existing[resolved_key].get("workflow_type") or existing[resolved_key].get("niche") or wf, strict=False)
        if ex_wf != wf:
            raise ValueError(
                f"WORKFLOW_ISOLATION_VIOLATION: Custom channel '{resolved_key}' is locked to '{ex_wf}' "
                f"and cannot be overwritten by '{wf}'!"
            )

    folder = re.sub(r"[^A-Za-z0-9 _-]+", "", name.strip()).strip().replace(" ", "_") or "Custom_Channel"
    cid = channel_id.strip() or (
        PRESET_CHANNELS[resolved_key]["channel_id"]
        if resolved_key in PRESET_CHANNELS
        else (f"CUST_FL_{resolved_key.upper()[:10]}" if is_faceless else f"CUST_SE_{resolved_key.upper()[:10]}")
    )

    bible_rel = (
        f"channel_systems/custom/{resolved_key}.md"
        if resolved_key not in PRESET_CHANNELS
        else PRESET_CHANNELS[resolved_key]["bible_file"]
    )
    if not dry_run and resolved_key not in PRESET_CHANNELS:
        bible_path = STUDIO_ROOT / bible_rel
        bible_path.parent.mkdir(parents=True, exist_ok=True)
        bible_path.write_text(
            f"# {name} — Isolated {wf.upper()} Video Editing Profile (v10.1)\n"
            f"- **Channel ID:** `{cid}`\n"
            f"- **Workflow Isolation Lock:** `{wf}`\n"
            f"- **Target Clip Length:** `{target_clip_seconds}s`\n"
            f"- **Transition:** `{xfade}`\n"
            f"- **BGM Mood:** `{bgm_mood}`\n"
            f"- **Editing Notes:**\n{notes.strip() or 'Keep clean rhythm and strict workflow isolation.'}\n",
            encoding="utf-8",
        )

    comps = [
        {"name": f"Competitor {i + 1}", "url": u.strip(), "style": "Custom benchmark"}
        for i, u in enumerate(competitor_urls or [])
        if str(u).strip()
    ]
    pal = (palette_hex or (["#0F172A", "#334155", "#D97706"] if is_faceless else ["#1E3A8A", "#F8FAFC", "#F59E0B"]))[:3]
    skill_rel = edit_skill_file.strip() or (
        f"channel_edit_skills/{cid}_{resolved_key}_EDIT_SKILL.md"
        if is_faceless
        else "channel_systems/slow_english_presets.md"
    )

    entry: dict[str, Any] = {
        "channel_id": cid,
        "key": resolved_key,
        "name": name.strip(),
        "folder": folder,
        "niche": wf,
        "workflow_type": wf,
        "pool": "faceless" if is_faceless else "fam",
        "handle": handle.strip() or (f"@{resolved_key}" if is_faceless else ""),
        "ast_styles": list(ast_styles or []),
        "palette_hex": pal,
        "requires_external_audio": is_faceless,
        "dialogue_buffer_sec": 0.0 if is_faceless else 0.15,
        "silence_trim_sec": 0.45 if is_faceless else 0.0,
        "lip_sync_protected": not is_faceless,
        "code_rescue_enabled": is_faceless,
        "mg_target_pct": "25%-35%" if is_faceless else "0%-5% (Vocab Card / Clean A1-A2 Captions Only)",
        "hook_asl_sec": float(hook_asl_sec if hook_asl_sec is not None else (max(2.2, float(target_clip_seconds) * 0.78) if is_faceless else float(target_clip_seconds))),
        "target_clip_seconds": float(target_clip_seconds),
        "head_trim_sec": 0.0 if is_faceless else 0.15,
        "tail_trim_sec": float(tail_trim_sec if tail_trim_sec is not None else (1.1 if is_faceless else 0.15)),
        "xfade": xfade or ("dissolve" if not is_faceless else "fadefast"),
        "xfade_dur": 0.20 if is_faceless else 0.25,
        "motion_style": "dynamic_kenburns" if is_faceless else "subtle_zoom",
        "color_grade": color_grade.strip() or ("vibrant_clean" if is_faceless else "warm_clean"),
        "bgm_mood": bgm_mood or ("minimal_solo_piano_ambient" if is_faceless else "warm_acoustic"),
        "bgm_duck_db": -20.0 if is_faceless else -19.0,
        "master_lufs": -14.0,
        "competitors": comps or COMPETITOR_POOLS["faceless" if is_faceless else "fam"][:3],
        "bible_file": bible_rel,
        "edit_skill_file": skill_rel,
        "status": "ACTIVE_V10_FACELESS" if is_faceless else "ACTIVE_ISOLATED_SE",
        "keywords": list({name.strip().lower(), resolved_key.replace("_", " "), cid.lower()}),
        "summary": notes.strip() or f"v10.1 {wf} channel ({target_clip_seconds}s body ASL).",
    }

    if not dry_run:
        existing[resolved_key] = entry
        CUSTOM_CHANNELS_FILE.parent.mkdir(parents=True, exist_ok=True)
        CUSTOM_CHANNELS_FILE.write_text(json.dumps(existing, indent=2, ensure_ascii=False), encoding="utf-8")
    return entry
