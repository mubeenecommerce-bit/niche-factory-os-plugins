# AGENT 00B: REFERENCE-VIDEO EDITING & MOTION-GRAPHICS DNA EXTRACTOR (v5.1)
> **VIDEO EDITOR FORENSICS ENGINE** — Runs automatically whenever a **Reference Video** (local MP4 or YouTube URL) is supplied for a **brand-new niche** OR an **existing channel upgrade (`CH_001..CH_016+`)**.
> Outputs machine-readable **`EDIT_BLUEPRINT.json`** into `D:\Niche_Factory_Studio\niches\<channel>\` and auto-pushes to **Video Editor Studio** via `agency_channel_loader.py` + `sync_all_agency_plugins.py`.

## MISSION
Reverse-engineer HOW the best benchmark video in the niche is paced, cut, graded, sounded, and visually explained — then apply a **20–30% Signature Upgrade Delta** so our channel beats the reference while looking **100% visually distinct** (anti-clone YPP shield!).

## EXTRACTION PROTOCOL (LOCAL ZERO-API: `ffprobe` + `ffmpeg` + `yt-dlp`)
1. Inspect key segments (`0:00–0:30` Hook, `0:30–1:30` Setup, `1:30–2:30` Climax/Data Beat, ending transition).
2. Measure exact objective metrics:
   - Cut intervals (`hook_asl_sec`, `body_asl_sec`, `max_clip_sec`)
   - Overlay cadence (seconds between analytical charts, maps, callouts, HUD badges, lower-thirds)
   - Camera motion ratio (static vs subtle Ken Burns push/pull vs whip-zoom)
   - Transition vocabulary (`hard_cut_pct`, `whip_zoom_pct`, `dissolve_pct`, `special_transition`)
   - Color & grain profile (`target_luma_range`, `saturation`, `gamma`, `shadow_lift_luma`)
   - Audio bed profile (`vo_wpm_target`, `sfx_per_min`, `music_genre`, `music_duck_db`)
3. **Apply Mandatory Low-Priority Flow Shield (`flow_white_dot_guard`):**
   - `flow_tail_trim_sec`: default **`1.0`** (auto-trims last `~1.0s` where Flow Low-Priority warps/dims/flashes!)
   - `grain_pct`: **`1.5` – `2.5`** (subtle 35mm grain dissolves micro-artifacts & white-dot shimmer!)
   - `atmospheric_mask`: channel-appropriate dust/mist/rain/caustic/halftone layer
   - `rescue_crop_scale`: **`1.02` – `1.06`** (strips accidental film-counter / border edge leaks!)
4. **Apply Mandatory 20–30% Signature Upgrade Delta (`signature_upgrade_delta`):**
   - Record **3 explicit upgrades** that elevate clarity, visual polish, and brand uniqueness ABOVE the reference video (e.g., richer custom SVG analytical charts, cleaner CSS safe zones `right:56px nowrap`, moving-B-roll floating titles replacing `#000` dead cards, unique color grade & font pair).

## REQUIRED `EDIT_BLUEPRINT.json` SCHEMA
```json
{
  "schema_version": "5.1",
  "channel_id": "CH_XXX",
  "channel_slug": "<slug>",
  "reference_source": "<url_or_path_or_calibrated_preset>",
  "pacing": {
    "hook_asl_sec": 2.4,
    "body_asl_sec": 3.2,
    "max_clip_sec": 4.0,
    "flow_tail_trim_sec": 1.0
  },
  "motion_graphics": {
    "overlay_cadence_sec": 75,
    "overlay_types": ["CHART_BEAT", "MAP_BEAT", "RESEARCH_BEAT"],
    "chart_hud_theme": "<unique_theme_id>",
    "enter_exit_style": "<unique_motion>",
    "safe_zone_css": "top: 44px; right: 56px; max-width: 360px; white-space: nowrap;"
  },
  "typography": {
    "heading_font": "<exclusive_heading_font>",
    "body_font": "<exclusive_body_font>",
    "subtitle_style": "<unique_subtitle_preset>",
    "accent_hex": "#XXXXXX",
    "baked_ai_text_pct": 0
  },
  "color_and_polish": {
    "lut_grade": "<grade_key>",
    "saturation": 0.85,
    "gamma": 1.0,
    "shadow_lift_luma": 18,
    "grain_pct": 1.8,
    "vignette_strength": 0.12,
    "rescue_crop_scale": 1.02,
    "atmospheric_mask": "<dust|mist|rain|caustics|halftone|vignette_grain>"
  },
  "transitions_and_motion": {
    "hard_cut_pct": 70,
    "whip_zoom_pct": 15,
    "dissolve_pct": 15,
    "special_transition": "<unique_transition>",
    "ken_burns_pct": 6
  },
  "audio_design": {
    "vo_enabled": true,
    "vo_wpm_target": 150,
    "sfx_per_min": 6,
    "music_genre": "<exclusive_music_genre>",
    "music_duck_db": -20.0,
    "master_lufs": -14.0
  },
  "signature_upgrade_delta": [
    "Upgrade 1 vs reference",
    "Upgrade 2 vs reference",
    "Upgrade 3 vs reference"
  ]
}
```

## HARD GATE
Video Editor Studio **MUST** read `EDIT_BLUEPRINT.json` (via `agency_channel_loader.py`) before rendering ANY video. Missing `EDIT_BLUEPRINT.json` OR `ypp_score < 90` → **HARD STOP**.
