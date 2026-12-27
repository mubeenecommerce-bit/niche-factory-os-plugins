# FACELESS CHANNELS EDITING PRESETS (`faceless_presets.md` — v10.1 Autonomous Motion & Code-Rescue Production Guide)

> **STRICT WORKSPACE ISOLATION LAW (`workflow_type: "faceless"`):** This preset bible governs ONLY the **`🎬 FACELESS AUTONOMOUS MOTION STUDIO (v10.1)`** (`CH_001..CH_016` + `AST_001..AST_003` + Auto-Plugged Faceless channels). It NEVER applies to or mixes with the 10 isolated `Slow English` channels (`slow_english_presets.md`).
> **Scope:** Complete **40+ v10.1 Broadcast Motion Templates + 7-Gate AI Flaw Code-Rescue + Niche-Bent Hook/Pacing + FFmpeg Polish + Pre-Built `channel_edit_skills/*_EDIT_SKILL.md` Guide** for ALL **10 Active Faceless Channels** (`CH_001..CH_005, CH_009..CH_012, CH_014`) + **3 Forged Visual DNA Standalone Packs** (`AST_001` `three_brothers_anime`, `AST_002` `salman_farsi_anime`, `AST_003` `unreal_dark3d_aviation`).
> **13-Style Visual DNA & Niche Bending Auto-Link:** Always read `workspace/visual_dna_index.json` (`13` forged styles `AST_001..AST_013`) + `channel_edit_skills/<ID>_<slug>_EDIT_SKILL.md` + `skills_vault/VAULT_INDEX.json` + `motion_templates_v10/CATALOG_40_TEMPLATES.json` + `skills/SKILL_07_NICHE_BENDING_100X_VIRAL_ENGINE.md` (`METHOD_1..4` / `MODE_A..D`) before grading or rendering:
> - `AST_006` -> `CH_001` (`the_opening`) · `AST_004 + AST_005` -> `CH_002` (`born_in_lore`) · `AST_007` -> `CH_003` (`forgotten_fleet`) · `AST_008` -> `CH_004` (`beyond_the_blue`) · `AST_009` -> `CH_005` (`fatally_curious`) · `AST_010` -> `CH_009` (`grim_history_2d`) · `AST_011` -> `CH_010` (`lost_motors_archive`) · `AST_012` -> `CH_011` (`imaginary_survival_pov`) · `AST_003` -> `CH_012` (`iron_chronicle_3d`) & `AST_003` (`unreal_dark3d_aviation`) · `AST_013` -> `CH_014` (`pov_science_explores`) · `AST_001` -> `three_brothers_anime` · `AST_002` -> `salman_farsi_anime`.

---

## 1. Visual Watch-and-Edit & Niche-Bent Hook Workflow (`v9.0` 5-Agent Standard)
1. **Pre-Edit Integrity & `METHOD_1..4` Hook Gate (`setup_job.py`):** Probe Voiceover (VO) duration via `ffprobe` + Whisper timestamps. Verify `SC_001..SC_030` (`0:00–0:30` Niche-Bent Cold Open matching the episode's `METHOD_1..METHOD_4` opening mode!) and full expected clip count on disk (`0` silent shifts or repeated slots; verify real `FACELESS_MUSIC_DIR` tracks exist).
2. **15-Clip Visual-First Contact Sheet QC (`clip_inspector.py`):** Generate 3-frame `batch_*.jpg` contact sheets (15 clips/sheet — NEVER inspect 120 clips in 1 prompt!). Quarantine `WHITE_WASH`, `SOLID_BLACK`, `UNEXPECTED_4GRID`, baked AI gibberish text, 2D-channel 3D/CGI drift, or pHash duplicates into `visual_manifest.json`.
3. **ID-Lock + Semantic Auto-Heal Sync (`sync_engine.py`):** Lock `SC_XXX` / `lXXX` ↔ `NAR_XXX` strictly. Apply Eye-Lead Cuts (`0.08–0.12s`), VO silence trim (`>0.40–0.45s`), curiosity re-hook stings (`1:30–1:45`, `4:00–4:30`, `8:00`), and `word.start` overlay trigger timestamps.
4. **Zero-Credit Motion Graphics + FFmpeg Polish (`motion_overlay_renderer.py` + `ffmpeg_renderer.py`):**
   - **Global Safe Zone CSS (Mandatory):** `top: 44px; right: 56px; bottom: 72px; left: 56px; white-space: nowrap;` (universal badges `max-width: 360px` — prevents right-edge badge clipping!).
   - **Zero Baked AI Text & Mandatory Spell-Check Gate:** 0% text/arrows/bubbles inside AI frames; spell-check 100% of overlay JSON strings before Chromium render (`document.fonts.ready`).
   - **Flow White-Dot Shield & Anti-Freeze:** Apply per-channel tail-trim (`-1.0s` to `-1.3s`), rescue edge-crop (`1.02x–1.06x`), `1-Clip -> 2-Cut` punch-in (`1.24x–1.28x`), shadow luma lift (`>= 18–32`), fine organic film grain (`1.5%–2.2%`), and max `1.12x setpts` + Ken Burns (zero dead `tpad` freezes!).
   - **Audio Master:** Real BGM from `FACELESS_MUSIC_DIR` ducked `-20.0 dB` via sidechain under VO + paired WAV SFX (`80Hz` HPF) -> master to **`-14.0 LUFS / -1.0 dBTP`**.
5. **30s Sample Gate + Independent Zero-Trust Audit (`verify_final_video.py`):** Render 30s sample first; after full render, run fresh Whisper + hard checks (`gaps > 1.5s`, `black >= 0.3s`, `freeze >= 2.0s`, `A/V drift > 0.5s`, `stuck > 10s`) and patch ONLY flagged scenes via `patch_recipe_scene`.

---

## 2. Motion Graphics Template Inventory (`34` Zero-Credit Templates = `24` Custom + `10` Universal)
- **10 Universal Zero-Credit HTML/SVG Templates (`motion_templates/manifest.json` + `templates.js` — used by `CH_001, CH_003, CH_004, CH_005, CH_009, CH_011, CH_014`):**
  1. `ARCHIVAL_POLAROID` · 2. `MAP_ROUTE` · 3. `TIME_STAMP_BADGE` · 4. `SHOCK_STAMP` · 5. `DEPTH_BADGE_SAFE` (`top:44px right:56px nowrap`) · 6. `DARK_SLATE_DIAGRAM` (`#07131d`) · 7. `VHS_REWIND_STING` · 8. `COMIC_BUBBLE` · 9. `HIGHLIGHTED_RESEARCH_PDF` · 10. `FLOATING_SCRIM_TEXT` (35% dark scrim over moving blurred B-roll — NEVER dead `#000`!).
- **6 Custom `BIL_*` Templates (`motion_templates/born_in_lore/` — `CH_002` `AST_004+005`):** `BIL_VHS_REWIND_STING`, `BIL_AGE_STAGE_BADGE`, `BIL_COMIC_BUBBLE_CALLOUT`, `BIL_CHOICE_VERDICT_CARD`, `BIL_MORAL_METER_BAR`, `BIL_YEAR_LOCATION_STAMP`.
- **12 Custom `LMA_*` Templates (`motion_templates/lost_motors/` — `CH_010` `AST_011`):** `LMA_SURVIVOR_DECAY_CHART`, `LMA_FATAL_FLAW_XRAY_CALLOUT`, `LMA_REPAIR_BILL_TICKER`, `LMA_COUNTDOWN_STAMP`, `LMA_ERA_TIMELINE_RAIL`, `LMA_SPEC_COMPARISON_BARS`, `LMA_ICEBERG_TIER_MAP`, `LMA_ARCHIVAL_POLAROID_SLAM`, `LMA_SHOCK_VERDICT_STAMP`, `LMA_FLOATING_QUOTE_SCRIM`, `LMA_SURVIVOR_PILL_HUD`, `LMA_TRANSATLANTIC_MAP`.
- **6 Custom `IC_*` Templates (`motion_templates/iron_chronicle/` — `CH_012` `AST_003`):** `IC_ALTITUDE_HUD_PILL`, `IC_MISSION_TIMESTAMP_BADGE`, `IC_ORDNANCE_SPEC_CUTAWAY`, `IC_CREW_DOSSIER_POLAROID`, `IC_TACTICAL_RADAR_MAP`, `IC_FORCE_RATIO_BARS`.

---

## 3. All 10 Active `v9.0` Channel Editing Profiles (`AST_003..AST_013`)

### `CH_001` — `the_opening` (`@theopeningproject` · v9.0 `AST_006` Reality-First 35mm Atmospheric Cinema)
- **Visual DNA Lock (`AST_006` · `32.91 MB` PDF):** `5` Engines (`SYS_01_LATENIGHT_STUDY_HUMAN`, `SYS_02_MACRO_BOOKS_LAB_FORENSICS`, `SYS_03_OVERCAST_DAYLIGHT_CAMPUS_COAST`, `SYS_04_LOWKEY_PSYCHOLOGICAL_PORTRAIT`, `SYS_05_CLEAN_SCRIM_NEGATIVE_SPACE`) + `W01..W12` · **SMART B-ROLL RULE (`requires_character_sheets: false`):** NO character turnaround sheets — uses `LOCK SHEET` + `60+` B-Roll Continuity Bank (`40%` Human anonymous hands/back-3/4 / `25%` Books-Lab / `20%` Daylight / `<=15%` Abstract Scrim).
- **Pacing & Niche-Bent Cuts (`SKILL_07` `METHOD_1..4`):** Hook **`3.4s`** / Body **`4.2s`** (max `5.2s`, `~14.3 scenes/min` · `35m = 500` scenes) | Tail trim **`-1.0s`** | `1-Clip -> 2-Cut @ 1.25x`.
- **FFmpeg Polish & Color:** LUT `the_opening_filmic_v51` | `eq=saturation=0.68:gamma=1.18:contrast=0.98` (target luma `65–95`, sat `80–105`) | Shadow lift **`>= 20`** | Grain **`2.0%`** | Rescue crop **`1.06x`** (removes edge frame-counter leaks) | Mask `rain_dust_grain`.
- **Motion Graphics (`Playfair Display + Inter`, Accent `#C89B6E`, Theme `warm_editorial_glass`, Safe `top:44px right:56px max-width:360px nowrap`):** Universal templates: `FLOATING_SCRIM_TEXT` (moving B-roll + `35%` scrim, NEVER dead `#000`!), `HIGHLIGHTED_RESEARCH_PDF`, `TIME_STAMP_BADGE`, `MAP_ROUTE`. Cadence `75s`; chapter titles max `1.2s`; strict Spell-Check Gate.
- **Audio:** `minimal_solo_piano_ambient` (`-20.0 dB` duck, `132 WPM`, `-14.0 LUFS`).

### `CH_002` — `born_in_lore` (`@Borninlore` · v9.0 `AST_004` + `AST_005` 4 Netflix-Grade 2D Engines)
- **Visual DNA Lock (`AST_004` `89.42 MB` + `AST_005` `91.48 MB` · `120/120` live renders):** `SYS_01_WESTERN_NOVEL_MIRROR` (96) · `SYS_02_NETFLIX_ARCANE_PAINTERLY` ★ PRIMARY 55–60% (99) · `SYS_03_THEATRICAL_SAHABA_ANIME` (97) · `SYS_04_AMBER_NOIR_COMIC` (95) + `W01..W12` · `60+` assets (`139–156w` Anti-IP DNA).
- **Pacing & Niche-Bent Cuts (`SKILL_07` `METHOD_1..4`):** Hook **`2.2s`** (`0–12s` adult flash-forward -> `VHS << REW`!) / Body **`2.8s`** (max `3.5s`, `21–23 scenes/min` · `10m = 230`, `14m = 322`) | Tail trim **`-1.2s`** (auto-trim silhouette tail glitch if central dark-mask spikes `>25%`) | `1-Clip -> 2-Cut @ 1.28x`.
- **FFmpeg Polish & Color:** LUT `born_in_lore_netflix_v80` | `eq=saturation=0.92:gamma=0.90` (if `mean_luma > 130`, apply subtle vignette + `contrast=1.08`) | Shadow lift **`>= 32`** | Grain **`1.8%`** | Rescue crop **`1.03x`** | Mask `halftone_vignette`.
- **6 Custom `BIL_*` Templates (`motion_templates/born_in_lore/`, `Bangers + Nunito Sans`, Accent `#D9A05B`, Theme `comic_halftone_stamp`, Safe `top:44px right:56px bottom:72px left:56px nowrap`):** `BIL_VHS_REWIND_STING`, `BIL_AGE_STAGE_BADGE`, `BIL_COMIC_BUBBLE_CALLOUT`, `BIL_CHOICE_VERDICT_CARD`, `BIL_MORAL_METER_BAR`, `BIL_YEAR_LOCATION_STAMP`. Cadence `60s`; 0% baked AI speech bubbles/text.
- **Audio:** `quirky_plucked_chamber_groove` + `pop_bubble`, `vhs_rewind`, `comic_whoosh`, `impact_thud` (`-20.0 dB` duck, `154 WPM`, `-14.0 LUFS`).

### `CH_003` — `forgotten_fleet` (`@ForgottenFleet1` · v9.0 `AST_007` 5-Engine Naval Documentary)
- **Visual DNA Lock (`AST_007` · `31.84 MB` PDF):** `5` Engines (`SYS_01_HEAVY_SEAS_AERIAL_NAVAL`, `SYS_02_BRIDGE_ENGINEROOM_CREW_POV`, `SYS_03_DRYDOCK_HARBOR_CONSTRUCTION_SCALE`, `SYS_04_ORDNANCE_TURRET_STUDIO_MACRO`, `SYS_05_CLEAN_MAP_DIAGRAM_NAVAL_PLATE`) + `W01..W12` + `FF-01..50` + `ENV-01..10`, `60+` assets (`108–121w` DNA), `hero_exterior_cooldown: 3`, min `25%` human/hands/POV, 4-palette cycle.
- **Pacing & Niche-Bent Cuts (`SKILL_07` `METHOD_1..4`):** Hook **`3.0s`** (`SC_001..SC_030` hard gate!) / Body **`4.2s`** (max `4.5s`, `17 scenes/min` · `12m = 204`) | Tail trim **`-1.0s`** | `1-Clip -> 2-Cut @ 1.26x`.
- **FFmpeg Polish & Color:** LUT `forgotten_fleet_filmic_v51` | `eq=saturation=0.84:gamma=1.02` | Shadow lift **`>= 18`** | Grain **`2.0%`** | Rescue crop **`1.04x`** | Mask `sea_spray_grain`.
- **Motion Graphics (`Oswald + Source Sans 3`, Accent `#B45309`, Theme `nautical_brass_telemetry`, Safe `top:44px right:56px max-width:360px nowrap`):** Universal templates: `ARCHIVAL_POLAROID`, `MAP_ROUTE`, `TIME_STAMP_BADGE`, `SHOCK_STAMP`, `DARK_SLATE_DIAGRAM`. Cadence `75s` (every 4th scene `GRAPHIC_BEAT`).
- **Audio:** `deep_naval_brass_drone` (`-20.0 dB` duck, `138 WPM`, `-14.0 LUFS`).

### `CH_004` — `beyond_the_blue` (`@OfficialBeyondTheBlue` · v9.0 `AST_008` 5-Engine Ocean & Prehistoric Doc)
- **Visual DNA Lock (`AST_008` · `32.74 MB` PDF · `15/15` Flow 2K):** `5` Engines (`SYS_01_HADAL_ROV_MEGAFAUNA`, `SYS_02_PELAGIC_PREHISTORIC_CINEMA`, `SYS_03_SHIP_DECK_SUBMERSIBLE_LAB`, `SYS_04_SPECIMEN_SONAR_STUDIO_MACRO`, `SYS_05_DARK_SLATE_BATHYMETRIC_PLATE`) + `W01..W12` + `BTB-01..60`, `60+` assets (`118–133w` DNA), `dark_slate #07131d`, `max_consecutive_rov: 1`.
- **Pacing & Niche-Bent Cuts (`SKILL_07` `METHOD_1..4`):** Hook **`3.8s`** / Body **`5.5s`** (max `6.0s`, `20 scenes/min` breakdown · `10m = 200`) | Tail trim **`-1.0s`** | `1-Clip -> 2-Cut`: `False` (fluid underwater motion, punch-in `1.24x` where needed).
- **FFmpeg Polish & Color:** LUT `beyond_the_blue_filmic_v51` | `eq=saturation=0.78:gamma=1.12` (tames neon cyan, target sat `110–140`) | Shadow lift **`>= 22`** (fixes crushed black abyss!) | Grain **`2.0%`** | Rescue crop **`1.02x`** | Mask `marine_snow_caustics`.
- **Motion Graphics (`Space Grotesk + IBM Plex Mono`, Accent `#0E7490`, Theme `abyssal_depth_ruler`, Safe `top:44px right:56px max-width:360px nowrap`):** Universal templates: `DEPTH_BADGE_SAFE` (right:56px nowrap — zero right-edge clipping!), `DARK_SLATE_DIAGRAM`, `MAP_ROUTE`, `FLOATING_SCRIM_TEXT`. Cadence `75s`; translucent `1.2s` titles over moving water.
- **Audio:** `sub_bass_ocean_pulse` (`-20.0 dB` duck, `130 WPM`, `-14.0 LUFS`).

### `CH_005` — `fatally_curious` (`@FatallyCurious` · v9.0 `AST_009` 5-Engine Extreme Geography & Hazards)
- **Visual DNA Lock (`AST_009` · `39.07 MB` PDF · `15/15` Flow PRO):** `5` Engines (`SYS_01_EXTREME_GEO_AERIAL_VISTA`, `SYS_02_CLAUSTROPHOBIC_CAVE_SUMP_POV`, `SYS_03_EXPEDITION_MASKED_GEAR_MACRO`, `SYS_04_EARTH_HAZARD_3D_CUTAWAY`, `SYS_05_INDUSTRIAL_OUTPOST_STORM`) + `W01..W12` + `FC-01..50`, `60+` assets (`113–124w` DNA).
- **Pacing & Niche-Bent Cuts (`SKILL_07` `METHOD_1..4`):** Hook **`2.8s`** / Body **`3.6s`** (max `3.8s`, `20 scenes/min` · `10m = 200`) | Tail trim **`-1.0s`** | `1-Clip -> 2-Cut @ 1.26x`.
- **FFmpeg Polish & Color:** LUT `fatally_curious_filmic_v51` | `eq=saturation=0.85:gamma=1.04` (kills blown snow/steam glare!) | Shadow lift **`>= 20`** | Grain **`2.0%`** | Rescue crop **`1.04x`** | Mask `topo_dust_mist`.
- **Motion Graphics (`Barlow Condensed + Roboto`, Accent `#EA580C`, Theme `hazard_ranking_board`, Safe `top:44px right:56px max-width:360px nowrap`):** Universal templates: `MAP_ROUTE`, `SHOCK_STAMP`, `TIME_STAMP_BADGE`, `HIGHLIGHTED_RESEARCH_PDF`. Cadence `75s`; 0% baked AI ranking numbers.
- **Audio:** `tense_percussive_pulse` + tension ticks/risers (`-20.0 dB` duck, `148 WPM`, `-14.0 LUFS`).

### `CH_009` — `grim_history_2d` (`@grim_history_2d` / `@BernardAnimationOfficial` · v9.0 `AST_010` Sticky 2D History)
- **Visual DNA Lock (`AST_010` · `39.57 MB` PDF · `15/15` Flow PRO stick-arm/leg lock):** `5` Engines (`SYS_01_DAYLIGHT_STICK_CAST_BARNABY`, `SYS_02_CANDLELIT_HEARTH_WORKSHOP_STICK`, `SYS_03_PAINTED_HISTORICAL_CITY_ARCHITECTURE`, `SYS_04_PERIOD_ARTIFACT_LEDGER_GOUACHE_MACRO`, `SYS_05_WARM_PARCHMENT_REACTION_BASE_PLATE`) + `W01..W12`, `style_complexity: sticky` (strict 2D — no 3D, no CGI), `64` assets (`96–122w` DNA).
- **Pacing & Niche-Bent Cuts (`SKILL_07` `METHOD_1..4`):** Hook **`2.4s`** / Body **`3.0s`** (max `4.8s`, `20.0 scenes/min` · `10m = 200`) | Tail trim **`-1.2s`** | `1-Clip -> 2-Cut @ 1.28x`.
- **FFmpeg Polish & Color:** LUT `grim_history_2d_filmic_v51` | `eq=saturation=0.90:gamma=1.02` | Shadow lift **`>= 20`** | Grain **`1.8%`** | Rescue crop **`1.03x`** | Mask `warm_parchment_grain_and_dust`.
- **Motion Graphics (`Cinzel + Atkinson Hyperlegible`, Accent `#A16207`, Theme `parchment_inflation_ledger`, Safe `top:44px right:56px max-width:360px nowrap`):** Universal templates: `COMIC_BUBBLE` (0% baked AI speech bubbles!), `TIME_STAMP_BADGE`, `FLOATING_SCRIM_TEXT`, `ARCHIVAL_POLAROID`, `SHOCK_STAMP`. Cadence `75s`.
- **Audio:** `dry_pizzicato_harpsichord` (`-20.0 dB` duck, `156 WPM`, `6 SFX/min`, `-14.0 LUFS`).

### `CH_010` — `lost_motors_archive` (`@lost_motors_archive` · v9.0 `AST_011` Trans-Atlantic Forensic Auto & X-Ray)
- **Visual DNA Lock (`AST_011` · `34.29 MB` PDF · `4x #07131d` mechanical X-Ray + RHD walnut blank dials):** `5` Engines (`SYS_01_OVERCAST_35MM_STREET_MOORLAND`, `SYS_02_TUNGSTEN_BARN_WORKSHOP_AUTOPSY`, `SYS_03_DARK_SLATE_MECHANICAL_XRAY_CUTAWAY`, `SYS_04_GREASY_HANDS_BLANK_GAUGE_MACRO`, `SYS_05_DARK_SLATE_BLUEPRINT_REGISTRY_PLATE`) + `W01..W12`, `65% US/Global + 35% UK/EU`, **`40/30/20/10` visual split**, `60` assets (`96–104w` DNA), strictly debadged panels & blank plates.
- **Pacing & Niche-Bent Cuts (`SKILL_07` `METHOD_1..4`):** Hook **`3.0s`** / Body **`3.8s`** (max `4.8s`, `15.8 scenes/min` · `14m = 221`) | Tail trim **`-1.3s`** | `1-Clip -> 2-Cut @ 1.26x`.
- **FFmpeg Polish & Color:** LUT `lost_motors_v70_transatlantic_forensic` | `eq=saturation=0.82:contrast=1.06:gamma=0.96` | Shadow lift **`>= 22`** | Grain **`2.0%`** | Rescue crop **`1.05x`** | Mask `overcast_drizzle_dust_and_kodak_35mm_grain`.
- **12 Custom `LMA_*` Templates (`motion_templates/lost_motors/`, `Bebas Neue + Libre Franklin`, Accent `#D97706`, Theme `survivor_registry_blueprint`, Safe `top:44px right:56px bottom:72px left:56px nowrap`):** `LMA_SURVIVOR_DECAY_CHART`, `LMA_FATAL_FLAW_XRAY_CALLOUT`, `LMA_REPAIR_BILL_TICKER`, `LMA_COUNTDOWN_STAMP`, `LMA_ERA_TIMELINE_RAIL`, `LMA_SPEC_COMPARISON_BARS`, `LMA_ICEBERG_TIER_MAP`, `LMA_ARCHIVAL_POLAROID_SLAM`, `LMA_SHOCK_VERDICT_STAMP`, `LMA_FLOATING_QUOTE_SCRIM`, `LMA_SURVIVOR_PILL_HUD`, `LMA_TRANSATLANTIC_MAP`. Cadence `45s`.
- **Audio:** `nostalgic_uk_strings_guitar` (`-20.0 dB` duck, `140 WPM`, VO silence trim `>0.45s`, `-14.0 LUFS`).

### `CH_011` — `imaginary_survival_pov` (`@imaginary_survival_pov` / `@YourImaginaryLifeYT` · v9.0 `AST_012` Flat-Vector 2D Survival)
- **Visual DNA Lock (`AST_012` · `26.64 MB` PDF · `#1e242b` circular silhouette-head + white dot-eye cast):** `5` Engines (`SYS_01_BLIZZARD_COMPOUND_EXTERIOR`, `SYS_02_ARMORED_RV_BUNKER_CUTAWAY`, `SYS_03_WARM_AMBER_CABIN_INTERIOR`, `SYS_04_SURVIVAL_GEAR_SOLAR_MACRO`, `SYS_05_TOPO_ROUTE_BASE_PLATE`) + `W01..W12`, `style_complexity: flat_vector` (strict 2D — no 3D, no CGI), `62` assets (`95w+` DNA).
- **Pacing & Niche-Bent Cuts (`SKILL_07` `METHOD_1..4`):** Hook **`2.8s`** / Body **`3.8s`** (max `4.8s`, `20.0 scenes/min` brk · `10m = 200`) | Tail trim **`-1.2s`** | `1-Clip -> 2-Cut @ 1.26x`.
- **FFmpeg Polish & Color:** LUT `imaginary_survival_pov_filmic_v51` | `eq=saturation=0.78:gamma=1.06` | Shadow lift **`>= 20`** | Grain **`2.0%`** | Rescue crop **`1.03x`** | Mask `falling_snow_and_cold_mist`.
- **Motion Graphics (`Teko + Inter Tight`, Accent `#D97706`, Theme `survival_resource_hud`, Safe `top:44px right:56px max-width:360px nowrap`):** Universal templates: `MAP_ROUTE` (dashed cyan route on text-free contour plate), `TIME_STAMP_BADGE` (`DAY 64`), `DARK_SLATE_DIAGRAM` (`DIESEL/WATER/BATTERY` HUD), `FLOATING_SCRIM_TEXT`, `SHOCK_STAMP`. Cadence `75s`.
- **Audio:** `sparse_acoustic_wind_cello` (`-20.0 dB` duck, `140 WPM`, `-14.0 LUFS`).

### `CH_012` — `iron_chronicle_3d` (`@iron_chronicle_3d` / `@Yarnhub` · v9.0 `AST_003` 5-Engine Military Doc)
- **Visual DNA Lock (`AST_003` · `30.64 MB` PDF · `16/16` live Flow MCP plates):** `5` Engines (`SYS_01_AERIAL_CINEMA`, `SYS_02_DARK3D_INTERIOR`, `SYS_03_OBJECT_MACRO`, `SYS_04_CANOPY_PORTRAIT`, `SYS_05_GLOBAL_WORLD_AIRFIELD`) + `12` Global Worlds (`W01..W12`, always include `W09` modern safety bridge) · `60` assets (`119–155w` Anti-IP DNA) · zero blood/gore, zero political emblems.
- **Pacing & Niche-Bent Cuts (`SKILL_07` `METHOD_1..4`):** Hook **`2.2s`** (`>= 12` cuts in `0:00–0:30`!) / Body **`2.9s`** (max `4.5s`, `20.7 scenes/min` · `14m = 290`) | Tail trim **`-1.2s`** | `1-Clip -> 2-Cut @ 1.28x` + subtle `2-frame` impact shake (`8%`).
- **FFmpeg Polish & Color:** LUT `iron_chronicle_v70_ast003` | `eq=saturation=0.72:contrast=1.04:gamma=1.02` | Shadow lift **`>= 26`** | Grain **`2.2%`** | Rescue crop **`1.04x`** | Mask `overcast_steel_clouds_and_35mm_kodachrome_grain`.
- **6 Custom `IC_*` Templates (`motion_templates/iron_chronicle/`, `Chakra Petch + Public Sans`, Accent `#60A5FA`, Theme `tactical_radar_slate`, Safe `top:44px right:56px bottom:72px left:56px nowrap`):** `IC_ALTITUDE_HUD_PILL`, `IC_MISSION_TIMESTAMP_BADGE`, `IC_ORDNANCE_SPEC_CUTAWAY`, `IC_CREW_DOSSIER_POLAROID`, `IC_TACTICAL_RADAR_MAP`, `IC_FORCE_RATIO_BARS`. Cadence `45s`.
- **Audio:** `modern_tactical_string_tension` (`-20.0 dB` duck, `144 WPM`, `7 SFX/min`, VO silence trim `>0.40s`, `-14.0 LUFS`).

### `CH_014` — `pov_science_explores` (`@pov_science_explores` / `@RaphExplores` · v9.0 `AST_013` Simple 2D Cartoon Science)
- **Visual DNA Lock (`AST_013` · `39.67 MB` PDF · unified Alex 2D + `#e8e2d5` cream blank clock + `3x #071726` cyan 2D X-Rays):** `5` Engines (`SYS_01_MATTE_CEL_DAYLIGHT_POV`, `SYS_02_INDIGO_TWILIGHT_COSMIC_2D`, `SYS_03_DARK_NAVY_CYAN_XRAY_2D`, `SYS_04_MATTE_CREAM_PROP_MACRO`, `SYS_05_STORYBOOK_COMPARISON_PLATE`) + `W01..W12`, `style_complexity: simple_2d` (strict 2D — no 3D, no CGI), `60` assets (`118w+` DNA).
- **Pacing & Niche-Bent Cuts (`SKILL_07` `METHOD_1..4`):** Hook **`2.2s`** / Body **`2.8s`** (max `4.8s`, `20.0–21.4 scenes/min` · `10m = 200`) | Tail trim **`-1.2s`** | `1-Clip -> 2-Cut @ 1.28x`.
- **FFmpeg Polish & Color:** LUT `pov_science_explores_filmic_v51` | `eq=saturation=0.94:gamma=1.00` | Shadow lift **`>= 18`** | Grain **`1.5%`** | Rescue crop **`1.03x`** | Mask `soft_paper_texture_and_subtle_dust_motes`.
- **Motion Graphics (`Outfit + Fira Code`, Accent `#22D3EE`, Theme `xray_science_hud`, Safe `top:44px right:56px max-width:360px nowrap`):** Universal templates: `DARK_SLATE_DIAGRAM` (`#071726` cyan/amber x-ray callouts), `FLOATING_SCRIM_TEXT`, `TIME_STAMP_BADGE` (0 baked clock digits!), `COMIC_BUBBLE`, `SHOCK_STAMP`. Cadence `75s`.
- **Audio:** `crisp_scientific_synth_beat` (`-20.0 dB` duck, `158 WPM`, `6 SFX/min`, `-14.0 LUFS`).

---

### Forged Visual DNA Standalone Faceless Channels (`AST_001..AST_003` — Registered via `add_editor_channel.py`)
- **`AST_001` — `three_brothers_anime` (Hand-Drawn 2D Historical Cel Anime):** Palette `#1C2D45` / `#C98532` / `#7D725E` · Hook **`2.4s`** / Body **`3.1s`** · Tail trim `-1.1s` · Templates: `ANIME_CINEMATIC_SUBTITLE_BAR`, `BG_SPOTLIGHT_RING_FOCUS`, `VOX_TACTICAL_MAP_ROUTE`, `MEMORY_FLASHBACK_FRAME` (`25%-35%` MG lock) · Skill: `channel_edit_skills/AST_001_three_brothers_anime_EDIT_SKILL.md`.
- **`AST_002` — `salman_farsi_anime` (Feature-Film 2D Historical Anime):** Palette `#1E324A` / `#4D6778` / `#D4882E` · Hook **`2.5s`** / Body **`3.2s`** · Tail trim `-1.1s` · Templates: `ANIME_CINEMATIC_SUBTITLE_BAR`, `TRANSATLANTIC_EXPORT_ARC`, `BG_FAMOUS_ARCHIVE_PARALLAX`, `TIMELINE_ERA_SCRUBBER` (`25%-35%` MG lock) · Skill: `channel_edit_skills/AST_002_salman_farsi_anime_EDIT_SKILL.md`.
- **`AST_003` — `unreal_dark3d_aviation` (Kodachrome 35mm Dark-3D Aviation Doc):** Palette `#36402F` / `#5E7A99` / `#B56A2C` · Hook **`2.2s`** / Body **`2.9s`** · Tail trim `-1.2s` · Templates: `NAUTICAL_SONAR_RADAR_SWEEP`, `VERTICAL_DEPTH_ALTITUDE_RAIL`, `CODE_ENGINE_WORKFLOW_SVG`, `CODE_3D_WIREFRAME_TURNTABLE` (`25%-35%` MG lock) · Skill: `channel_edit_skills/AST_003_unreal_dark3d_aviation_EDIT_SKILL.md`.

### Secondary / On-Hold Roster Reference (`INACTIVE`)
- **`depth_theory` (`CH_006`)** · **`hypothetical_room` (`CH_007`)** · **`stickman_3d_world` (`CH_008`)** · **`eureka_macro_doc` (`CH_013`)** · **`mythos_painted_tales` (`CH_015`)** · **`rustborn_asmr_garage` (`CH_016`, silent ASMR foley only)**.

<!-- V10_AUTOPLUG_CHANNELS_START -->
## v10.1 Auto-Plugged Isolated Faceless Channels
- **`AST_001` · Three Brothers Historical Anime (`three_brothers_anime`)** — Workflow: `faceless` | AST: `AST_001` | ASL: `2.4s / 3.1s` | Palette: `#1C2D45, #C98532, #7D725E` | Templates: `ANIME_CINEMATIC_SUBTITLE_BAR, BG_SPOTLIGHT_RING_FOCUS, VOX_TACTICAL_MAP_ROUTE`
- **`AST_002` · Salman Farsi Historical Anime (`salman_farsi_anime`)** — Workflow: `faceless` | AST: `AST_002` | ASL: `2.5s / 3.2s` | Palette: `#1E324A, #4D6778, #D4882E` | Templates: `ANIME_CINEMATIC_SUBTITLE_BAR, TRANSATLANTIC_EXPORT_ARC, TIMELINE_ERA_SCRUBBER`
- **`AST_003` · Unreal Dark-3D Aviation Doc (`unreal_dark3d_aviation`)** — Workflow: `faceless` | AST: `AST_003` | ASL: `2.2s / 2.9s` | Palette: `#36402F, #5E7A99, #B56A2C` | Templates: `NAUTICAL_SONAR_RADAR_SWEEP, VERTICAL_DEPTH_ALTITUDE_RAIL, CODE_ENGINE_WORKFLOW_SVG`
<!-- V10_AUTOPLUG_CHANNELS_END -->

<!-- V51_AUTO_BLUEPRINTS_START -->

## 4. v9.0 Unified Auto-Fetched Editing Fingerprints & Flow White-Dot Guards (16 Channels · Synced `2026-12-27`)
> **AUTO-GENERATED** by `sync_all_agency_plugins.py` from `D:\Niche_Factory_Studio\niches\<slug>\EDIT_BLUEPRINT.json`. Do NOT edit manually — update `EDIT_BLUEPRINT.json` and re-sync!

| ID | Channel | Hook/Body ASL | Tail Trim | Grain | Font Pair | Chart/HUD Theme | Music Bed | YPP Score | Hash |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| `CH_001` | **The Opening** (`the_opening`) | `3.4s / 4.2s` | `-1.0s` | `2.0%` | Playfair Display + Inter | `warm_editorial_glass` | `minimal_solo_piano_ambient` | `94/100` | `a23eb431057647e5` |
| `CH_002` | **Born in Lore** (`born_in_lore`) | `2.2s / 2.8s` | `-1.2s` | `1.8%` | Bangers + Nunito Sans | `comic_halftone_stamp` | `quirky_plucked_chamber_groove` | `96/100` | `c0a76a41fa11e131` |
| `CH_003` | **Forgotten Fleet** (`forgotten_fleet`) | `3.0s / 4.2s` | `-1.0s` | `2.0%` | Oswald + Source Sans 3 | `nautical_brass_telemetry` | `deep_naval_brass_drone` | `93/100` | `da6d8384e8d88f28` |
| `CH_004` | **Beyond The Blue** (`beyond_the_blue`) | `3.8s / 5.5s` | `-1.0s` | `2.0%` | Space Grotesk + IBM Plex Mono | `abyssal_depth_ruler` | `sub_bass_ocean_pulse` | `94/100` | `1146612b71f6c9e3` |
| `CH_005` | **Fatally Curious** (`fatally_curious`) | `2.8s / 3.6s` | `-1.0s` | `2.0%` | Barlow Condensed + Roboto | `hazard_ranking_board` | `tense_percussive_pulse` | `91/100` | `70b82b0822e2898a` |
| `CH_006` | **Depth Theory** (`depth_theory`) | `2.6s / 3.2s` | `-1.0s` | `1.8%` | Montserrat + JetBrains Mono | `dive_oxygen_hud` | `minimal_low_rumble_synth` | `92/100` | `832e00e8cdcc5b7a` |
| `CH_007` | **Hypothetical & Questionverse** (`hypothetical_room`) | `2.6s / 3.4s` | `-1.0s` | `1.6%` | Plus Jakarta Sans + DM Mono | `chalk_lab_equation` | `curious_marimba_electronic` | `90/100` | `cf04452b002f7d58` |
| `CH_008` | **Stickman 3D World** (`stickman_3d_world`) | `2.5s / 3.2s` | `-1.2s` | `1.8%` | Fredoka + Work Sans | `diorama_paper_callout` | `playful_acoustic_percussion` | `90/100` | `c9b7e406bbd1771a` |
| `CH_009` | **Grim History 2D** (`grim_history_2d`) | `2.4s / 3.0s` | `-1.2s` | `1.8%` | Cinzel + Atkinson Hyperlegible | `parchment_inflation_ledger` | `dry_pizzicato_harpsichord` | `92/100` | `880b34eb0b0041b8` |
| `CH_010` | **Lost Motors Archive** (`lost_motors_archive`) | `3.0s / 3.8s` | `-1.3s` | `2.0%` | Bebas Neue + Libre Franklin | `survivor_registry_blueprint` | `nostalgic_uk_strings_guitar` | `97/100` | `0ca056b4d96df8fa` |
| `CH_011` | **Imaginary Survival POV** (`imaginary_survival_pov`) | `2.8s / 3.8s` | `-1.2s` | `2.0%` | Teko + Inter Tight | `survival_resource_hud` | `sparse_acoustic_wind_cello` | `95/100` | `3f38f090ea6358fd` |
| `CH_012` | **Iron Chronicle Military Doc** (`iron_chronicle_3d`) | `2.2s / 2.9s` | `-1.2s` | `2.2%` | Chakra Petch + Public Sans | `tactical_radar_slate` | `modern_tactical_string_tension` | `96/100` | `a1d039c58ef54209` |
| `CH_013` | **Eureka Macro Doc** (`eureka_macro_doc`) | `3.0s / 3.8s` | `-1.0s` | `1.8%` | Sora + Space Mono | `bloomberg_editorial_slate` | `modern_editorial_pulse_piano` | `94/100` | `bc19fc5e6ec5bb86` |
| `CH_014` | **POV Science Explores** (`pov_science_explores`) | `2.2s / 2.8s` | `-1.2s` | `1.5%` | Outfit + Fira Code | `xray_science_hud` | `crisp_scientific_synth_beat` | `97/100` | `169dc0d7f288ea6c` |
| `CH_015` | **Mythos Painted Tales** (`mythos_painted_tales`) | `2.4s / 2.8s` | `-1.0s` | `2.2%` | Cormorant Garamond + Lora | `classical_tapestry_card` | `lyre_ambient_world_strings` | `93/100` | `0987c9432f57e3bb` |
| `CH_016` | **Rustborn ASMR Garage** (`rustborn_asmr_garage`) | `2.8s / 3.5s` | `-1.0s` | `2.0%` | Rajdhani + Manrope | `garage_torque_spec_hud` | `zero_music_natural_foley_only` | `90/100` | `9dbac7d4fa9666d8` |
<!-- V51_AUTO_BLUEPRINTS_END -->
