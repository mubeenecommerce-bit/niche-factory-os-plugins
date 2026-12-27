# SKILL 08: AUTONOMOUS MOTION & CODE-RESCUE VIDEO EDITOR OS (`v10.1` MASTER BRAIN)

> **Document Class:** Permanent Master Operational Brain (`16+ Pages` / `5,600+ Words`)
> **Primary Studio:** `C:\Users\user\.gemini\config\plugins\video-editor-studio\` (`v10.1.0`)
> **Mirrored Hubs:** `C:\Users\user\.gemini\config\plugins\new-niche-system-maker\skills\` & `D:\Skills md design\01_SYSTEM_SKILLS\`
> **Connected Upstream Systems:** `new-niche-system-maker v9.0` (`SKILL_07` Niche-Bending 100x Engine) · `visual-dna-forge v9.0` (`AST_001..AST_013`) · `faceless-agency-studio` · `faceless-prompt-studio` · `scene-breakdown-studio` (Slow English)
> **Security & MCP Integrity Law:** `Video Editor OS v10.1` runs **100% locally and zero-API** (Playwright Chromium + FFmpeg + `faster-whisper` + OpenCV/Pillow + Python). Never mutate global `mcp_config.json` (`flow-connector`, `flow`, and `google-workspace-persistent` remain untouched) and never commit `.env`, tokens, OAuth secrets, or raw MP4/WAV media!

---

## 1. Executive Architecture: Why `Video Editor OS v10.1` Exists

Raw AI video generators—even top-tier Google Flow PRO (`Tier 1A`), Open-Source `GTAI-1/flow-mcp` (`Tier 1B`), and `2K` Built-In Flow Browser (`Tier 1C`)—excel at atmospheric lighting, environments, and cinematic B-roll, yet predictably break down on **seven structural frontiers**:
1. **Mechanical & Scientific Process Collapse:** Ask an AI video generator to animate a 4-stroke internal combustion valve train, an interlocking transmission gear failure, hydrostatic pressure buckling a submarine bulkhead at `8,370 meters`, or neural signal propagation inside an inner-ear cochlea, and it outputs melting metal blobs and physically impossible geometry.
2. **Gibberish Typography & Hallucinated UI:** Any baked AI text, dial numbers, license plates, gauges, arrows, or speech bubbles mutate into alien lettering (`"PHYCICIAN YUR"`, `"1000-34/38"`).
3. **Final-Second Tail Degradation:** Low-Priority 6-to-8-second AI clips frequently suffer frame-melt, limb warping, or salt-and-pepper white-dot spikes during their final `1.0s–1.8s`.
4. **Visual Monotony & Static Camera Fatigue:** Raw AI clips lack real human documentary craft—such as radial dark-vignette spotlight rings isolating archival clues, slow-zooming blurred archival backdrops behind sharp foreground evidence cards, kinetic `1-Clip -> 2-Cut` punch-ins, and whip-pan speed ramps.
5. **Color & Luma Drift:** Raw generations swing between neon-cyan oversaturation (`Sat > 165`), crushed pitch-black abysses (`Luma < 10`), and blown snow/headlamp white-wash (`Luma > 235`).
6. **Workflow Contamination Risk:** Mixing high-velocity Faceless documentary rules (`>0.45s` VO silence stripping + `#07131d` mechanical X-ray code-rescue replacements) into spoken-dialogue **Slow English** family episodes would clip A1–A2 learner speech and inject jarring engineering schematics into toddler/family stories.
7. **Static Memory Stagnation:** Traditional editing scripts repeat the same mistakes episode after episode unless every completed render automatically records what worked, which rescue template scored highest, and what pacing delta improved retention.

**`Video Editor OS v10.1` solves all seven problems permanently** by combining:
- **Hard-Wall Dual-Workspace Isolation** (`🎬 Faceless Autonomous Motion Studio v10.1` vs `🗣️ Slow English Family Studio`)
- **Frame-by-Frame Competitor Motion Forensics (`ref_motion_forensics.py` + `REF_MOTION_DNA_*.json` + `_EDIT_SKILL.md`)**
- **A 7-Gate Autonomous Flaw & Code-Rescue Director (`clip_flaw_inspector.py`)**
- **42+ Parameterized Broadcast HTML/SVG/Canvas/WebGL Templates (`motion_templates_v10/`) Governed by the Anti-Slop Aesthetic Constitution**
- **A Needs-First, 5-Gate Filtered Progressive-Disclosure `skills_vault/` (`< 4 KB` `VAULT_INDEX.json` startup footprint)**
- **Self-Installing Auto-Plug Onboarding (`on_new_channel_added.py` + `auto_skill_resolver.py`) & Rollback-Safe `market_proof_updater.py`**
- **Unattended Multi-Video / Multi-Channel Batch Queue (`batch_edit_queue.py`) + Day-by-Day Self-Evolution (`post_edit_self_learner.py`)**
- **Hub-and-Spoke Cloud Persistence (`VIDEO_EDITOR_MASTER_DB` 4-Tab Sheet/Excel + Single Multi-Tab `VIDEO_EDITOR_MASTER_BIBLE` Google Doc linked cleanly to Parent `AGENCY_MASTER_PILLAR_SHEET`)**

---

## 2. Law #1: Strict Faceless vs Slow English Workflow Separation (Zero Cross-Contamination!)

The #1 architectural invariant across every GUI (`gui/chat_studio.html` & `gui/video_editor_v10_gui.html`), CLI (`channel_registry.py`, `clip_flaw_inspector.py`, `master_assembler_v10.py`, `batch_edit_queue.py`, `on_new_channel_added.py`), and database row is **`workflow_type: "faceless" | "slow_english"`**.

```text
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                     TOP-LEVEL STRICT MODE SWITCHER (GUI + CLI + DB)                    │
├───────────────────────────────────────────┬────────────────────────────────────────────┤
│  🎬 WORKSPACE A: FACELESS MOTION STUDIO   │  🗣️ WORKSPACE B: SLOW ENGLISH STUDIO       │
│  `--workflow faceless`                    │  `--workflow slow_english`                 │
├───────────────────────────────────────────┼────────────────────────────────────────────┤
│ • Channels: CH_001..005, CH_009..012,     │ • Channels: 10 Slow English Channels       │
│   CH_014 + AST_001..003 + Custom Faceless │   (Tony Baby, Anna/Daisy, Robert, Miller   │
│   (NEVER lists Tony Baby / Anna / etc.!)  │   Baby, Watson, Jack, Carter, Andrew,      │
│ • Audio Input: Standalone ElevenLabs VO   │   Miller Good vs Bad, Passion/Husky)       │
│   + Non-Vocal Clips + BGM + Micro-SFX     │   (NEVER lists Born in Lore / Motors!)     │
│ • Silence Trim: Aggressive `> 0.45s` dead │ • Audio Input: Native Spoken English       │
│   air tighten + `0.10s` Eye-Lead Cuts     │   Dialogue Embedded Inside Clips (`1.0x`)  │
│ • Code-Rescue (`RESCUE_WITH_CODE`): ON!   │ • Speech Protection: Mandatory `0.15s`     │
│   Replaces broken AI mechanics/anatomy/   │   head/tail dialogue buffer; ZERO word     │
│   physics with 1080p code-driven visuals  │   clipping, ZERO speed-pitch distortion!   │
│ • Motion Graphics Quota: `25%–35%` of     │ • Code-Rescue (`RESCUE_WITH_CODE`): OFF!   │
│   timeline across 42+ v10 Templates       │   ZERO faceless mechanical X-rays or       │
│ • Color & Grain: Per-channel `AST_*` LUT, │   dark-slate diagrams ever injected!       │
│   shadow lift `>=18–32`, `1.5–2.2%` grain │ • Anti-Freeze: Max `1.12x setpts` / gentle │
│ • Music Ducking: `-20.0 dB` under VO      │   Ken Burns + optional A1–A2 bottom subs   │
│ • Final Master: `-14.0 LUFS / -1.0 dBTP`  │ • Music Ducking: `-19.0 dB` -> `-14 LUFS`  │
└───────────────────────────────────────────┴────────────────────────────────────────────┘
```

### Non-Negotiable Isolation Rules for All Agents & Scripts
1. **Dropdown & Queue Filtering:** Switching the GUI mode to `Faceless` hides all Slow English channels, presets, and music folders (`FACELESS_MUSIC_DIR` only). Switching to `Slow English` hides all Faceless channels, X-ray templates, and aggressive silence-stripping flags (`SLOW_ENGLISH_MUSIC_DIR` + `slow_english_presets.md` only).
2. **Inspector Guard (`clip_flaw_inspector.py`):** When `--workflow slow_english` is passed, `RESCUE_WITH_CODE` is hard-disabled for all dialogue scenes (only missing-file placeholder recovery or gentle `0.15s–0.30s` head/tail morph trim on clips `> 4.0s` is permitted).
3. **Assembler Guard (`master_assembler_v10.py`):** When `--workflow slow_english` is passed, `master_assembler_v10.py` delegates exclusively to the dialogue-safe Slow English assembly pipeline—preserving `1.0x` native speech intelligibility, `0.15s` phrase breathing buffers, `80Hz` rumble high-pass, `-19 dB` gentle BGM ducking, and `-14.0 LUFS` loudness normalization.
4. **Vault Scope Tagging (`VAULT_INDEX.json`):** Every skill in `skills_vault/` carries `"workflow_scope": "faceless"` (never loaded during Slow English runs!) or `"workflow_scope": "both"` (safe universal utilities like EBU R128 loudness mastering, cinema easing math, dialogue-aware silence/buffer handling, and A1–A2 caption sync).

---

## 3. Progressive-Disclosure `skills_vault/` & The 5-Gate Harvester (`vault_harvester_and_grader.py`)

Dumping twenty thousand words of editing tutorials into every agent prompt wastes context tokens and confuses decision-making. `Video Editor OS v10.1` implements **Needs-First Progressive Disclosure**:

1. **Startup Cost `< 4 KB`:** At session or job startup, the agent reads **only** `skills_vault/VAULT_INDEX.json` (`< 4,000 bytes`), which exposes a single 1-line `trigger_when_1line` rule and `mapped_channels` list for each of the **15 elite installed skill modules**.
2. **On-Demand Deep Load:** The agent opens `skills_vault/modules/<skill_id>/SKILL.md` **ONLY** when the active channel's `CHANNEL_NEEDS_MATRIX.json` entry or `EDIT_DIRECTOR_PLAN.json` triggers that exact capability!

### The 5 Hard Selection Gates (Enforced by `vault_harvester_and_grader.py` & `auto_skill_resolver.py`)

No external or newly proposed editing skill may enter `skills_vault/` unless it passes **ALL FIVE** gates sequentially:

| Gate | Rule Name | Hard Acceptance Threshold | Immediate Rejection Triggers |
| :---: | :--- | :--- | :--- |
| **Gate 1** | **Channel Need Match** | **`ROI Score >= 85 / 100`** mapped to concrete needs in `config/CHANNEL_NEEDS_MATRIX.json` | Generic social-media fluff, talking-head webcam tips, or redundant wrappers (`< 85/100`). |
| **Gate 2** | **100% Free & Local** | Runs **100% offline/locally** on Python, FFmpeg, Playwright Chromium, SVG/Canvas/WebGL, Whisper | Any paid SaaS API key requirement, cloud render credit paywall, or watermarked trial SDK. |
| **Gate 3** | **Anti-Slop Aesthetic** | Enforces **2 primary + 1 accent brand hex**, cinema easing (`cubic-bezier(0.16, 1, 0.3, 1)`), safe zones | "Rainbow math calculation" colors, bouncy neon TikTok emoji captions, linear amateur slides. |
| **Gate 4** | **Zero Conflict / Isolation** | Cleanly scoped (`faceless` vs `both`), zero duplicate overlap with existing vault modules | Breaks Slow English `0.15s` speech buffer or duplicates an already installed higher-ROI module. |
| **Gate 5** | **Zero-Trust Security** | Pure auditable `.md`, `.js`, `.css`, `.html`, `.svg`, `.py`, `.json` text files; `0` secrets | Compiled `.exe`/`.dll`/`.so` binaries, obfuscated `eval()`/`base64` shell calls, telemetry beacons. |

### The 15 Installed Elite Skill Modules (`VAULT_INDEX.json` · All `>= 89/100`)

1. **`hyperframes-doc-hud-blocks` (`96/100` · `faceless`):** Broadcast documentary HUD pills, archival evidence cards, `35%` floating scrim quotes, and unclipped `right: 56px; white-space: nowrap` safe-zone layout primitives.
2. **`hyperframes-svg-dataviz` (`95/100` · `faceless`):** Brand-locked SVG survivor decay curves, rolling mechanical odometer cost tickers, dual-spec comparison bars, and 5-tier iceberg ladders.
3. **`remotion-tactical-maps` (`95/100` · `faceless`):** Animated dashed Vox-style map routes, transatlantic export arcs, nautical sonar sweeps, and vertical depth/altitude progress rails.
4. **`remotion-word-sync-captions` (`92/100` · `both`):** Frame-accurate `faster-whisper` word-emphasis callouts for Faceless quotes AND clean A1–A2 bottom-center readable subtitles for Slow English.
5. **`remotion-timing-best-practices` (`94/100` · `both`):** Critically damped spring physics, `cubic-bezier(0.16, 1, 0.3, 1)` cinema easing curves, and deterministic `window.seekTo(t)` Playwright frame stepping.
6. **`agents-ffmpeg-loudnorm-mastering` (`98/100` · `both`):** Two-pass EBU R128 `-14.0 LUFS / -1.0 dBTP` loudness mastering, `80Hz` rumble HPF, sidechain music ducking (`-20 dB` Faceless / `-19 dB` Slow English), and `-18 dB` micro-SFX mixing.
7. **`agents-svg-code-rescue` (`97/100` · `faceless`):** Parameterized 4-stroke engine piston/valve/ignition schematics, `#07131d` cyan X-ray cross-sections, and interlocking gear/torque failure rigs replacing broken Flow AI mechanics.
8. **`agents-threejs-mechanical-turntable` (`89/100` · `faceless`):** Zero-CDN procedural Canvas/WebGL 3D wireframe hull, airframe, and chassis turntable animations for `CH_003`, `CH_010`, `CH_012`, and `AST_003`.
9. **`agents-manim-clean-science-sim` (`93/100` · `faceless`):** Strict 2+1 brand-palette vector hydrostatic pressure/stress gauges and biological organ/vascular/neural pulse simulations for `CH_004`, `CH_005`, and `CH_014` (zero rainbow math slop!).
10. **`motionmaxxing-cinema-easing` (`91/100` · `faceless`):** `25%–35%` editorial motion-graphics restraint pacing, dark radial spotlight ring focus (`BG_SPOTLIGHT_RING_FOCUS`), and blurred slow-zooming archival parallax (`BG_FAMOUS_ARCHIVE_PARALLAX`).
11. **`grill-me-edit-plan-stress-test` (`90/100` · `both`):** Pre-render adversarial QA audit of `EDIT_DIRECTOR_PLAN.json` checking MG% caps, spell-check cleanliness, safe-zone bounding boxes, and workflow isolation.
12. **`ytb-edit-kit-retention-pacing` (`95/100` · `faceless`):** `0:00–0:30` Niche-Bent (`SKILL_07` `METHOD_1..4`) fast hook ASL enforcement, `1:30 / 4:00 / 8:00` re-hook stings, and Premiere/DaVinci/CapCut `timeline.xml` export rules.
13. **`video-shotcraft-camera-rigs` (`93/100` · `both`):** `1-Clip -> 2-Cut` (`1.0x` wide + `1.24x–1.28x` punch-in), `-1.0s..-1.3s` Flow tail-trim, subtle handheld documentary drift, and `1.12x setpts` / Ken Burns anti-freeze.
14. **`lemo-opuscar-silence-tightener` (`94/100` · `both`):** Dual-mode speech rhythm engine: tightens Faceless VO dead air `>0.45s` with `0.10s` Eye-Lead Cuts while strictly preserving `0.15s` dialogue buffers on Slow English.
15. **`animation-styles-2d-3d-lut-lock` (`96/100` · `faceless`):** Per-channel `AST_001..AST_013` FFmpeg `eq` color/luma/shadow-lift (`>=18–32`), `1.5%–2.2%` organic 35mm grain, `1.02x–1.06x` border-rescue crop, and 2D medium purity guards.

*(Full Gate 1–5 scores for both the 15 installed modules and the 10 rejected low-ROI/paid/slop candidates are logged in `skills_vault/SKILL_SELECTION_AUDIT_REPORT.md`.)*

---

## 4. Real Human Editing Forensics (`ref_motion_forensics.py` & `channel_edit_skills/`)

Before editing a single frame of any channel, `Video Editor OS v10.1` looks **beyond raw AI generation** and measures how real million-view human editors cut, composite, highlight, and pace reference videos:

### What `ref_motion_forensics.py` Extracts Into `REF_MOTION_DNA_<CH>.json`
1. **True Cut Cadence Telemetry:** Measures exact frame-difference scene cuts across the first `2.5–3.0 minutes` of real reference footage—separating **Hook ASL (`0:00–0:30`)** from **Body ASL (`0:30+`)**, cuts per minute, and cut-interval variance.
2. **Non-AI Human Compositing Craft:** Detects real editorial techniques that raw AI models cannot produce reliably:
   - **Radial Vignette Spotlight Rings (`BG_SPOTLIGHT_RING_FOCUS`):** Dimming 80% of an archival photograph or busy scene by `45%–60%` while drawing a soft or crisp brand-accent ring around the exact cracked valve, passenger face, or map coordinate mentioned in VO.
   - **Blurred Archival Parallax Backdrops (`BG_FAMOUS_ARCHIVE_PARALLAX`):** Running a slow `1.00x -> 1.08x` counter-zoom on a Gaussian-blurred historical photograph or technical blueprint behind a crisp foreground document, polaroid, or stat card.
   - **Micro-Zooms, `1-Clip -> 2-Cut` Splits & Handheld Drift:** Turning one static keyframe or trimmed 5-second AI clip into two distinct editorial shots (`1.0x` establishing -> instant `1.26x` focal cut on a spoken noun) with subtle organic camera breathing.
3. **Color, Luma & Grain Telemetry:** Measures mean luminance, shadow floor (`5th percentile luma`), saturation distribution, corner vignette falloff, and grain density so FFmpeg `eq` filters match the benchmark's exact optical mood.
4. **Graphic & Audio Density:** Quantifies overlay frequency (`25%–35%` sweet spot), VO words-per-minute, silence-gap distribution, music ducking depth (`-18 to -22 dB`), and micro-SFX hits per minute.

### Pre-Built `channel_edit_skills/<ID>_<slug>_EDIT_SKILL.md` Files
Every active Faceless channel (`CH_001..CH_005, CH_009, CH_010, CH_011, CH_012, CH_014`) plus standalone packs (`AST_001`, `AST_002`, `AST_003`) owns a dedicated `_EDIT_SKILL.md` combining:
- `EDIT_BLUEPRINT.json` + `CHANNEL_IDENTITY.json` (locked **2 primary + 1 accent hexes** & font pair)
- Forged `AST_001..AST_013` Visual DNA sub-engines (`SYS_01..SYS_05`)
- Real measured `REF_MOTION_DNA` Hook/Body ASL & non-AI compositing craft
- Exact assigned `v10` Code-Rescue & Overlay templates
- A living **`## LEARNED EPISODE REFINEMENTS (Auto-Updated Day-by-Day)`** section updated automatically by `post_edit_self_learner.py`!

---

## 5. The 7-Gate Autonomous Flaw & Code-Rescue Director (`clip_flaw_inspector.py`)

In `v10.1`, `clip_flaw_inspector.py` acts as an **Autonomous Post-Production Director** on `--workflow faceless` jobs. It inspects every incoming AI clip (`SC_001..SC_N`) alongside the aligned narration line (`NAR_001..NAR_N` / Whisper timestamps) across **7 Forensic Gates**:

| Gate | Forensic Check | Detection Mechanism | Autonomous Director Action (`EDIT_DIRECTOR_PLAN.json`) |
| :---: | :--- | :--- | :--- |
| **G1** | **Distorted Mechanics / Gears / Anatomy Risk** | High frame-to-frame edge-chaos / morph instability + technical process VO keywords (`piston`, `valve`, `gear`, `turbine`, `cochlea`, `artery`, `bulkhead`) | **`RESCUE_WITH_CODE`** -> Replaces broken AI clip with crisp `1920x1080` code animation (`CODE_ENGINE_WORKFLOW_SVG`, `CODE_GEAR_TRANSMISSION_RIG`, `CODE_BIO_ANATOMY_PULSE`, `CODE_3D_WIREFRAME_TURNTABLE`)! |
| **G2** | **Gibberish AI Text / Borders / 4-Grid Split** | `UNEXPECTED_4GRID` quadrant seams, outer sprocket/letterbox bars, or baked text artifacts | **`RESCUE_WITH_CODE`** (if 4-grid/ruined) OR `1.04x–1.06x` edge-rescue crop + clean HTML/SVG callout replacement! |
| **G3** | **Google Flow Final-Second Tail Collapse** | Frame-melt, dark-blob silhouette spike, or salt-pepper white-dot jump in final `1.0s–1.8s` | **`TAIL_TRIM_2CUT`** -> Trims `-1.0s..-1.3s` (`-1.8s` severe) and splits clean head into `1.0x` Wide + `1.26x–1.28x` Punch-In! |
| **G4** | **Visual Monotony (`pHash` Streak)** | Perceptual-hash near-duplicate streak across consecutive scenes or static angle fatigue | **`ENHANCE_WITH_OVERLAY`** (`BG_SPOTLIGHT_RING_FOCUS`, `BG_FAMOUS_ARCHIVE_PARALLAX`, `SPLIT_SCREEN_A_VS_B`) or `1.28x` focal re-frame! |
| **G5** | **Exposure Blowout / Crushed Black** | `WHITE_WASH` (`mean/peak luma > 235`) or `SOLID_BLACK` (`mean luma < 10`) | Clamps gamma/highlights + shadow lift (`>=18–32`), or triggers **`RESCUE_WITH_CODE`** (`#07131d` `CODE_XRAY_CROSS_SECTION`) if unrecoverable! |
| **G6** | **Narrative-Process Mismatch** | Script explains *HOW* a mechanism, pressure threshold, route, or decay curve works while clip is generic scenery | **`RESCUE_WITH_CODE`** or **`ENHANCE_WITH_OVERLAY`** (`CODE_PRESSURE_STRESS_SIM`, `VOX_TACTICAL_MAP_ROUTE`, `SURVIVOR_DECAY_CURVE`, `ODOMETER_COST_TICKER`)! |
| **G7** | **Missing Clip Slot (`SC_XXX` Absent)** | Expected scene file missing on disk (prevents silent cascade audio-visual shift!) | **`RESCUE_WITH_CODE`** -> Synthesizes brand-locked `BG_FAMOUS_ARCHIVE_PARALLAX` / `FLOATING_SCRIM_KINETIC_QUOTE` / schematic rescue for exact `NAR_XXX` duration! |

### Editorial Balance Law (`25%–35%` Motion Graphics Target Band)
`clip_flaw_inspector.py` never turns a documentary into a 100% chart slideshow and never leaves a dull 0% raw-clip dump:
- **Hard Target Band:** **`25% to 35%`** of total Faceless scenes carry `RESCUE_WITH_CODE` or `ENHANCE_WITH_OVERLAY` beats (with mandatory G1/G2/G5/G7 flaw rescues always prioritized first, followed by G6 high-value teaching beats at `0:00–0:30` hook and `1:30 / 4:00 / 8:00` re-hooks).
- **Clean Breathing Room (`65%–75%`):** Remaining scenes play as color-graded, tail-trimmed, grain-shielded `KEEP_CLEAN` or `TAIL_TRIM_2CUT` `AST_*` cinema plates so the viewer enjoys rich visual immersion.

---

## 6. 42+ Broadcast Templates (`motion_templates_v10/`) & The Anti-Slop Constitution

All `v10.1` motion graphics live in `motion_templates_v10/` (preserving legacy `motion_templates/` 100% intact for backward compatibility) and render through `v10_master_renderer.html` + `motion_renderer_v10.py` at **`1920x1080 @ 30fps`** via headless Playwright Chromium with **zero external CDN dependencies**.

### The 8 Broadcast Template Families (`CATALOG_40_TEMPLATES.json`)
1. **Family 1 — Archival & Cinematic Background Compositing (5):** `BG_SPOTLIGHT_RING_FOCUS`, `BG_FAMOUS_ARCHIVE_PARALLAX`, `ARCHIVAL_POLAROID_SLAM`, `NEWSPAPER_CLIPPING_HIGHLIGHT`, `EVIDENCE_BOARD_CONNECTOR`.
2. **Family 2 — Mechanical, Engineering & Science Code-Rescue Animations (6):** `CODE_ENGINE_WORKFLOW_SVG`, `CODE_XRAY_CROSS_SECTION`, `CODE_PRESSURE_STRESS_SIM`, `CODE_BIO_ANATOMY_PULSE`, `CODE_GEAR_TRANSMISSION_RIG`, `CODE_3D_WIREFRAME_TURNTABLE`.
3. **Family 3 — Maps, Routes & Geopolitical Motion (5):** `VOX_TACTICAL_MAP_ROUTE`, `TRANSATLANTIC_EXPORT_ARC`, `NAUTICAL_SONAR_RADAR_SWEEP`, `TERRITORY_HIGHLIGHT_ZOOM`, `VERTICAL_DEPTH_ALTITUDE_RAIL`.
4. **Family 4 — Data, Survivor & Financial Proof (6):** `SURVIVOR_DECAY_CURVE`, `ODOMETER_COST_TICKER`, `DUAL_SPEC_COMPARISON_BARS`, `ICEBERG_5_TIER_LADDER`, `COUNTDOWN_PROBABILITY_GAUGE`, `TIMELINE_ERA_SCRUBBER`.
5. **Family 5 — Editorial Typography & Stings (5):** `FLOATING_SCRIM_KINETIC_QUOTE` (`35%` soft scrim, zero `#000` dead black wall!), `SHOCK_VERDICT_RUBBER_STAMP`, `INDUSTRIAL_CHAPTER_BADGE`, `HIGHLIGHTED_RESEARCH_PDF`, `WHISPER_WORD_SYNC_EMPHASIS`.
6. **Family 6 — Camera Rigs, Splits & Transitions (5):** `SMART_1CLIP_2CUT_PUNCHIN`, `SMOOTH_SPEED_RAMP_WHIP`, `SPLIT_SCREEN_A_VS_B`, `SUBTLE_HANDHELD_DOC_DRIFT`, `FILM_BURN_OR_VHS_REW_STING`.
7. **Family 7 — 2D Lore & Storytelling Overlays (5):** `CRISP_SVG_COMIC_BUBBLE`, `ANIMATED_CALLOUT_ARROW`, `CHARACTER_STAT_CARD_SLIDE`, `MEMORY_FLASHBACK_FRAME`, `MORAL_CHOICE_VERDICT_METER`.
8. **Family 8 — Persistent HUDs & Polish (5):** `SAFE_ZONE_PILL_HUD`, `SURVIVAL_RESOURCE_BAR`, `SUBTLE_AUDIO_WAVEFORM_TAPE`, `FINAL_35MM_POLISH_SHIELD`, `ANIME_CINEMATIC_SUBTITLE_BAR` (`AST_001/002`).

### The 5 Non-Negotiable Anti-Slop Aesthetic Laws (`guides/anti_slop_constitution_v10.md`)
1. **Strict `2 + 1` Brand Palette Inheritance (ZERO Rainbow Math Slop!):** Every template reads `--primary`, `--secondary`, `--accent`, and `--bg-dark` directly from the active channel's `CHANNEL_IDENTITY.json` / `AST_*` lock. Multi-colored neon rainbow charts, random green/magenta/yellow math lines, and default Chart.js palettes are **permanently banned**.
2. **Cinema Easing Only:** All motion uses `cubic-bezier(0.16, 1, 0.3, 1)` quintic ease-out or critically damped spring math (`zeta = 1.0`). Linear robotic slides and bouncy cartoon overshoot are banned on documentary channels.
3. **Hard Broadcast Safe-Zone Bounding Box Gate:** Every foreground HUD, badge, label, card, and chart must stay strictly inside **`top >= 44px, right >= 56px, bottom >= 72px, left >= 56px`** (`x in [56, 1864]`, `y in [44, 1008]`) with `white-space: nowrap` on pills. `motion_renderer_v10.py` inspects `getBoundingClientRect()` in Chromium and fails/clamps any element that approaches frame edges!
4. **Pre-Render Python Spell-Check & Meta-Token Gate:** `motion_renderer_v10.py` validates 100% of text strings before rendering—blocking typos, gibberish tokens, and leaked meta-words (`POST-EDIT`, `TELEMETRY`, `OVERLAY`, `EDIT-ONLY`, `INSERT TEXT`).
5. **Paired Micro-SFX Restraint (`-18.0 dB`):** Every template entry in `CATALOG_40_TEMPLATES.json` specifies a subtle, non-startling acoustic cue (`sfx_cue`, `gain_db: -18.0`, `80Hz` HPF) mixed cleanly beneath the voiceover.

---

## 7. Master Assembly, Audio Mastering & NLE XML Export (`master_assembler_v10.py`)

Once `EDIT_DIRECTOR_PLAN.json` and rendered `v10` overlays/code-rescues are ready, `master_assembler_v10.py` executes the final broadcast build:

### Faceless Assembly Pipeline (`--workflow faceless`)
1. **Word-Level Whisper Sync & Silence Tightening:** Aligns `SC_001..SC_N` to `faster-whisper` word timestamps, trims dead VO pauses `> 0.45s` down to crisp natural breaths (`0.18s`), and applies `0.10s` Eye-Lead Cuts so visual changes land two to three frames before the stressed spoken noun.
2. **Hybrid Clip + Code-Rescue + Alpha Composite Stitching:** Combines `KEEP_CLEAN` plates, `TAIL_TRIM_2CUT` (`1.0x` + `1.26x–1.28x`) splits, full-screen `1920x1080` `RESCUE_WITH_CODE` animations, and transparent alpha `ENHANCE_WITH_OVERLAY` layers.
3. **Optical Grade, Edge-Rescue Crop & White-Dot Grain Shield:** Applies the channel's locked `AST_*` `eq` saturation/gamma/contrast curve, shadow lift (`>= 18–32`), `1.02x–1.06x` border-rescue crop, and `1.5%–2.2%` organic 35mm film grain.
4. **Sidechain Ducking & EBU R128 `-14.0 LUFS` Mastering:** Mixes real channel-matched BGM from `FACELESS_MUSIC_DIR` sidechain-ducked **`-20.0 dB`** under VO + paired `-18.0 dB` micro-SFX (`80Hz` high-pass), mastered via 2-pass FFmpeg `loudnorm` to **`-14.0 LUFS / -1.0 dBTP`**.
5. **NLE Timeline Export (`timeline.xml`):** Exports a clean Final Cut / Premiere Pro / DaVinci Resolve / CapCut-compatible XMEML `timeline.xml` alongside `FINAL_MASTER_1080p.mp4` so a human editor can tweak any cut in seconds if ever desired.

### Slow English Assembly Pipeline (`--workflow slow_english`)
- Delegates strictly to the isolated Slow English speech-safe renderer: preserves native clip dialogue at `1.0x`, enforces `0.15s` speech head/tail buffers, applies max `1.12x setpts` / gentle Ken Burns anti-freeze, ducks `SLOW_ENGLISH_MUSIC_DIR` at `-19.0 dB`, optionally burns clean A1–A2 bottom-center subtitles, and masters to `-14.0 LUFS / -1.0 dBTP` with **zero** Faceless code-rescue X-rays!

---

## 8. `v10.1` Autonomous Lifecycle Modules: Auto-Plug, 5-Gate Resolver, Market-Proof Updater, Batch Queue & Daily Self-Learner

### Module 1 — Zero-Friction New Channel Auto-Plug (`on_new_channel_added.py`)
Triggered automatically when a new channel is created in `new-niche-system-maker` or `visual-dna-forge`—or clicked directly inside GUI Tab `[3. ⚡ Auto-Plug / + Add New Channel]`:
```powershell
python C:\Users\user\.gemini\config\plugins\video-editor-studio\scripts\on_new_channel_added.py `
  --channel "<slug>" --name "<Channel Name>" --workflow faceless --ref "<local_mp4_or_yt_url>" [--dry-run]
```
- **Step 1:** Extracts brand DNA (`CHANNEL_IDENTITY.json` / `AST_*` 2+1 hex palette, fonts, voice WPM, medium lock) + runs `ref_motion_forensics.py` on the reference video -> outputs `EDITING_NEEDS_SPEC.json`.
- **Step 2:** Diffs `EDITING_NEEDS_SPEC.json` against `skills_vault/VAULT_INDEX.json` and `motion_templates_v10/CATALOG_40_TEMPLATES.json` -> tags every required capability `[ALREADY_COVERED]` or `[MISSING_GAP]`.
- **Step 3:** Whenever `[MISSING_GAP]` is detected, automatically invokes **Module 2 (`auto_skill_resolver.py`)**!
- **Step 4:** Generates `channel_edit_skills/<ID>_<slug>_EDIT_SKILL.md`, `EDIT_BLUEPRINT.json`, and `MOTION_DESIGN_BLUEPRINT.json`, updates `faceless_presets.md` (or `slow_english_presets.md` if `slow_english`), registers the channel in `channel_registry.py` / GUI / Batch Queue, and syncs a new row into `VIDEO_EDITOR_MASTER_DB` (`02_Channels_Edit_Specs`) + a new tab in `VIDEO_EDITOR_MASTER_BIBLE` Google Doc (skipping live cloud mutation cleanly during `--dry-run`).

### Module 2 — Missing-Skill 5-Gate Auto-Resolver (`auto_skill_resolver.py`)
Searches curated verified open-source skill registries (`hyperframes`, `remotion-dev/skills`, `iamaanahmad/agents-video-editing-skills`, security-graded `awesome-claude-video-skills`, `motionmaxxing`, `mattpocock/skills`, `Mohcen56/ytb-edit-kit`), grades candidates through **Gates 1–5** (`vault_harvester_and_grader.py`), installs passing `>= 85/100` free local modules into `skills_vault/modules/`, appends a 1-line trigger to `VAULT_INDEX.json`, or—if a channel requires a bespoke visual diagram no registry offers—auto-scaffolds a brand-colored parameterized HTML/SVG template inside `motion_templates_v10/`.

### Module 3 — Rollback-Safe Market-Proof Auto-Updater (`market_proof_updater.py`)
```powershell
python C:\Users\user\.gemini\config\plugins\video-editor-studio\scripts\market_proof_updater.py --check-only
python C:\Users\user\.gemini\config\plugins\video-editor-studio\scripts\market_proof_updater.py --apply-safe
```
- **Pre-Update Snapshot Law:** Always snapshots `skills_vault/`, `motion_templates_v10/`, and `channel_edit_skills/` into `video-editor-studio/backups/pre_update_<timestamp>/` **before** modifying a single byte.
- **Validation & Instant Auto-Rollback:** Runs Python compile check + Spell-Check Gate + Chromium Safe-Zone Bounding-Box render test on updated assets. If ANY check fails, restores the snapshot automatically in `< 2 seconds` and logs the rollback reason!

### Module 4 — Multi-Video & Multi-Channel Batch Queue (`batch_edit_queue.py`)
Queues `2 to 10+` unattended jobs across channels (`workspace/batch_jobs.json` + crash-resumable `workspace/batch_state.json`), preserving per-job `workflow_type` isolation so overnight batch runs recover seamlessly from the exact unfinished chunk if power or PC restarts.

### Module 5 — Day-by-Day Post-Edit Self-Learner (`post_edit_self_learner.py`)
Runs automatically after every completed video (and accepts operator notes via `--feedback "<note>"`):
1. Appends a structured summary to `memory/daily_editor_evolution_log.md`.
2. Updates rolling channel telemetry in `memory/CHANNEL_EDIT_MEMORY.json` (measured ASL, MG%, LUFS, flaw rates).
3. Updates Flow-flaw -> rescue-template win weights in `memory/RESCUE_PATTERNS_DB.json`.
4. Appends non-duplicate learned refinements under `## LEARNED EPISODE REFINEMENTS` in `channel_edit_skills/<CH>_EDIT_SKILL.md`.
5. Emits a clean record for `VIDEO_EDITOR_MASTER_DB` Tab `04_Jobs_Rescues_&_Evolution`.

---

## 9. Hub-and-Spoke Cloud Persistence (`VIDEO_EDITOR_MASTER_DB` & `VIDEO_EDITOR_MASTER_BIBLE`)

To prevent cluttering the CEO Parent Sheet while giving 1-click executive visibility, `Video Editor OS v10.1` uses a clean **Parent-Child Hub-and-Spoke Database Architecture** (`database/editor_db_config.json`):

1. **Dedicated 4-Tab Google Sheet + Local Excel Parity (`VIDEO_EDITOR_MASTER_DB`):**
   - `01_Editor_Hub`: Executive KPIs, Parent-vs-Child ownership law, 1-click links to `AGENCY_MASTER_PILLAR_SHEET` & `VIDEO_EDITOR_MASTER_BIBLE`, and Faceless vs Slow English isolation status.
   - `02_Channels_Edit_Specs`: All 10 active `v9.0` Faceless channels + `AST_001..003` + all 10 isolated `Slow_English` channels (color-coded emerald vs sky-blue badges, measured Hook/Body ASL, MG%, LUT/grain, LUFS, assigned templates, active vault skills, rescue rules, Doc tab links).
   - `03_Skills_&_Templates_Vault`: All 15 installed `skills_vault` modules + all 42+ `motion_templates_v10` templates + verified local MCP/toolchain connectors.
   - `04_Jobs_Rescues_&_Evolution`: Live log of batch renders, code-rescued clip counts, market-proof updates, and daily self-learned refinements.
2. **Single Multi-Tab Google Doc (`VIDEO_EDITOR_MASTER_BIBLE` — Zero Loose Doc Clutter!):**
   - `00_Master_Rules_&_Anti_Slop` + dedicated per-channel tabs (`CH_001..CH_005, CH_009..CH_012, CH_014`, `AST_001..003`, `Slow_English_Isolated_Bible`) + `Daily_Evolution_Log`.
3. **Parent CEO Sheet Link (`AGENCY_MASTER_PILLAR_SHEET`):**
   - Exposes 2 clean clickable master links (`VIDEO_EDITOR_MASTER_DB` Sheet + `VIDEO_EDITOR_MASTER_BIBLE` Doc) in `01_Executive_Dashboard` and `06_Systems_&_Plugins_Hub` while keeping `02_Channels_Master` (`A1:N17` & Column N `0 RED` visual audit) 100% untouched!

---

## 10. Complete Operator & Agent Quick-Command Playbook (`v10.1`)

```powershell
# 1. Audit & verify progressive-disclosure skills_vault (<4 KB index) + local toolchain/MCP health:
python C:\Users\user\.gemini\config\plugins\video-editor-studio\scripts\vault_harvester_and_grader.py --verify-vault

# 2. Extract real human editing craft & Hook/Body ASL from a reference video or YouTube URL:
python C:\Users\user\.gemini\config\plugins\video-editor-studio\scripts\ref_motion_forensics.py `
  --channel CH_010 --ref "<local_mp4_or_yt_url>" `
  --out-json "C:\Users\user\.gemini\config\plugins\video-editor-studio\forensics_data\group_b\REF_MOTION_DNA_CH_010.json" `
  --out-skill "C:\Users\user\.gemini\config\plugins\video-editor-studio\channel_edit_skills\CH_010_lost_motors_archive_EDIT_SKILL.md"

# 3. Run 7-Gate AI Flaw & Code-Rescue Director (strictly workflow-isolated!):
python C:\Users\user\.gemini\config\plugins\video-editor-studio\scripts\clip_flaw_inspector.py `
  --workflow faceless --channel lost_motors_archive --job-dir "<job_dir>"

# 4. Render a 1920x1080 broadcast template preview (Spell-Check + Safe-Zone Bounding-Box QA enforced!):
python C:\Users\user\.gemini\config\plugins\video-editor-studio\scripts\motion_renderer_v10.py `
  --template CODE_ENGINE_WORKFLOW_SVG --channel lost_motors_archive --time 1.5 --preview-png "<out.png>"

# 5. Assemble final -14.0 LUFS master MP4 + Premiere/DaVinci/CapCut timeline.xml:
python C:\Users\user\.gemini\config\plugins\video-editor-studio\scripts\master_assembler_v10.py `
  --workflow faceless --channel lost_motors_archive --job-dir "<job_dir>"

# 6. Auto-Plug a brand-new channel end-to-end (forensics -> gap diff -> 5-gate skill resolver -> DB sync):
python C:\Users\user\.gemini\config\plugins\video-editor-studio\scripts\on_new_channel_added.py `
  --channel "<new_slug>" --name "<New Channel>" --workflow faceless --ref "<mp4_or_url>" --dry-run

# 7. Run rollback-safe Market-Proof Update Check & Multi-Video Batch Queue status:
python C:\Users\user\.gemini\config\plugins\video-editor-studio\scripts\market_proof_updater.py --check-only
python C:\Users\user\.gemini\config\plugins\video-editor-studio\scripts\batch_edit_queue.py --status
```

---

## 11. Channel-by-Channel `v10.1` Autonomous Editing & Code-Rescue Blueprint (All 13 Faceless Packs + 10 Slow English Channels)

Every channel in `config/CHANNEL_NEEDS_MATRIX.json` inherits its **2 Primary + 1 Accent** brand palette, typography, measured Hook/Body ASL, optical grade, and exact Code-Rescue triggers automatically:

### 11.1 Active Faceless Production Channels (`--workflow faceless` · Code-Rescue ON · `25%–35%` MG Balance)

1. **`CH_001` — The Opening (`the_opening` · `AST_006` · `requires_character_sheets: false`):**
   - **Palette & Fonts:** `#1E293B` (primary twilight slate), `#475569` (secondary sage-slate), `#C89B6E` (antique brass tungsten accent) · `Playfair Display + Inter`.
   - **Measured Cadence & Trim:** Hook ASL `3.4s` (`0:00–0:30` daylight/lamp grounded reality) · Body ASL `4.2s` · Tail trim `-1.0s` · `1-Clip -> 2-Cut` punch-in `1.25x` · Edge-rescue crop `1.06x` (shaves 35mm frame-counter edge leaks).
   - **Optical Grade:** `eq=saturation=0.68:gamma=1.18:contrast=0.98`, shadow floor lift `>= 20`, `2.0%` organic 35mm grain, `-20.0 dB` `minimal_solo_piano_ambient` ducking -> `-14.0 LUFS`.
   - **Primary `v10` Templates & Rescue Rules:** `FLOATING_SCRIM_KINETIC_QUOTE` (`35%` soft scrim over moving blurred B-roll — NEVER dead `#000` cards!), `HIGHLIGHTED_RESEARCH_PDF` (every `45–60s` `[RESEARCH_BEAT]`), `BG_FAMOUS_ARCHIVE_PARALLAX`, `INDUSTRIAL_CHAPTER_BADGE` (`<= 1.2s`). Active Vault Skills: `hyperframes-doc-hud-blocks`, `motionmaxxing-cinema-easing`, `video-shotcraft-camera-rigs`, `lemo-opuscar-silence-tightener`, `agents-ffmpeg-loudnorm-mastering`, `animation-styles-2d-3d-lut-lock`, `ytb-edit-kit-retention-pacing`.

2. **`CH_002` — Born in Lore (`born_in_lore` · `AST_004 + AST_005` · `requires_character_sheets: true`):**
   - **Palette & Fonts:** `#1B1917` (charcoal ink), `#3F3A34` (warm umber), `#D9A05B` (burnished lore gold accent) · `Bangers + Nunito Sans`.
   - **Measured Cadence & Trim:** Hook ASL `2.2s` (`0:00–0:12` adult apex flash-forward -> `0:12–0:14` `FILM_BURN_OR_VHS_REW_STING` `<< REW` -> origin pivot!) · Body ASL `2.8s` (`21–23 cuts/min`) · Tail trim `-1.2s` (auto-cuts dark silhouette tail spikes) · `1-Clip -> 2-Cut` punch-in `1.28x` · Edge crop `1.03x`.
   - **Optical Grade:** `eq=saturation=0.92:gamma=0.90`, shadow floor lift `>= 32`, `1.8%` halftone-compatible grain -> `-14.0 LUFS`.
   - **Primary `v10` Templates & Rescue Rules:** `FILM_BURN_OR_VHS_REW_STING`, `CRISP_SVG_COMIC_BUBBLE` (replaces 100% of baked AI speech bubbles!), `CHARACTER_STAT_CARD_SLIDE`, `MORAL_CHOICE_VERDICT_METER`, `MEMORY_FLASHBACK_FRAME` + 6 custom `BIL_*` overlays.

3. **`CH_003` — Forgotten Fleet (`forgotten_fleet` · `AST_007` · `requires_character_sheets: true`):**
   - **Palette & Fonts:** `#0F172A` (North Atlantic navy), `#334155` (hull steel), `#B45309` (naval brass accent) · `Oswald + Source Sans 3`.
   - **Measured Cadence & Trim:** Hook ASL `3.0s` (`07:48` logbook coordinate strike + warm bridge human stakes) · Body ASL `4.2s` · Tail trim `-1.0s` · `1-Clip -> 2-Cut` `1.26x` · Edge crop `1.04x`.
   - **Optical Grade:** `eq=saturation=0.84:gamma=1.02`, shadow lift `>= 18`, `2.0%` sea-spray optical grain -> `-14.0 LUFS`.
   - **Primary `v10` Templates & Rescue Rules:** `NAUTICAL_SONAR_RADAR_SWEEP`, `CODE_XRAY_CROSS_SECTION` (bulkhead flooding / boiler failure schematics), `CODE_3D_WIREFRAME_TURNTABLE` (vessel hull geometry), `ARCHIVAL_POLAROID_SLAM`, `VOX_TACTICAL_MAP_ROUTE`, `SHOCK_VERDICT_RUBBER_STAMP`.

4. **`CH_004` — Beyond the Blue (`beyond_the_blue` · `AST_008` · `requires_character_sheets: true`):**
   - **Palette & Fonts:** `#07131D` (hadal slate), `#1E3A5F` (pelagic blue), `#0E7490` (bioluminescent teal-cyan accent) · `Space Grotesk + IBM Plex Mono`.
   - **Measured Cadence & Trim:** Hook ASL `3.8s` (sunlit deck-to-trench vertical scale drop) · Body ASL `5.5s` (fluid underwater pacing with warm deck/lab/vent color reset every 4th cut) · Tail trim `-1.0s` · Focal punch-in `1.24x` · Edge crop `1.02x`.
   - **Optical Grade:** `eq=saturation=0.78:gamma=1.12` (clamps neon cyan blowout), shadow lift `>= 22` (rescues crushed abyssal blacks!), `2.0%` grain -> `-14.0 LUFS`.
   - **Primary `v10` Templates & Rescue Rules:** `VERTICAL_DEPTH_ALTITUDE_RAIL` (strict `right: 56px; white-space: nowrap` — zero edge clipping!), `CODE_PRESSURE_STRESS_SIM` (`MPa` / `ATM` hydrostatic crush vectors), `NAUTICAL_SONAR_RADAR_SWEEP`, `CODE_XRAY_CROSS_SECTION`.

5. **`CH_005` — Fatally Curious (`fatally_curious` · `AST_009` · `requires_character_sheets: true`):**
   - **Palette & Fonts:** `#18181B` (basalt cave dark), `#3F3F46` (limestone grey), `#EA580C` (hazard rescue orange accent) · `Barlow Condensed + Roboto`.
   - **Measured Cadence & Trim:** Hook ASL `2.8s` (immediate `0:00–0:08` spatial/physiological trap paradox) · Body ASL `3.6s` · Tail trim `-1.0s` · `1-Clip -> 2-Cut` `1.26x` · Edge crop `1.04x`.
   - **Optical Grade:** `eq=saturation=0.85:gamma=1.04` (tames snow/headlamp blowout), shadow lift `>= 20`, `2.0%` grain -> `-14.0 LUFS`.
   - **Primary `v10` Templates & Rescue Rules:** `CODE_XRAY_CROSS_SECTION` (9-inch cave squeeze geometry), `CODE_BIO_ANATOMY_PULSE` (CO2 / inverted blood-pooling / nitrogen narcosis physiology), `COUNTDOWN_PROBABILITY_GAUGE`, `ICEBERG_5_TIER_LADDER`, `VOX_TACTICAL_MAP_ROUTE`.

6. **`CH_009` — Grim History 2D (`grim_history_2d` · `AST_010` · `sticky` 2D Lock):**
   - **Palette & Fonts:** `#292524` (charcoal stick-ink), `#57534E` (weathered stone), `#A16207` (aged parchment gold accent) · `Cinzel + Atkinson Hyperlegible`.
   - **Measured Cadence & Trim:** Hook ASL `2.4s` (2nd-person historical penny-wage/calorie contradiction) · Body ASL `3.0s` · Tail trim `-1.2s` · `1-Clip -> 2-Cut` `1.28x` · Edge crop `1.03x`.
   - **2D Medium Guard:** Quarantines any accidental 3D/CGI drift clip; `eq=saturation=0.90:gamma=1.02`, `1.8%` parchment grain -> `-14.0 LUFS`.
   - **Primary `v10` Templates & Rescue Rules:** `CRISP_SVG_COMIC_BUBBLE`, `ODOMETER_COST_TICKER` (penny wage vs calorie/rent inflation ledger), `BG_SPOTLIGHT_RING_FOCUS`, `NEWSPAPER_CLIPPING_HIGHLIGHT`, `SHOCK_VERDICT_RUBBER_STAMP`.

7. **`CH_010` — Lost Motors Archive (`lost_motors_archive` · `AST_011` · Trans-Atlantic Forensic Auto):**
   - **Palette & Fonts:** `#1E293B` (overcast wet tarmac), `#07131D` (blueprint X-ray slate), `#D97706` (warm tungsten workshop amber accent) · `Bebas Neue + Libre Franklin`.
   - **Measured Cadence & Trim:** Hook ASL `3.0s` (rainy tarmac hero -> `#07131d` mechanical flaw X-ray in `<18s`) · Body ASL `3.8s` · Tail trim `-1.3s` · `1-Clip -> 2-Cut` `1.26x` · Edge crop `1.05x`.
   - **Optical Grade:** `eq=saturation=0.82:contrast=1.06:gamma=0.96`, shadow lift `>= 22`, `2.0%` Kodak 35mm grain -> `-14.0 LUFS`.
   - **Primary `v10` Templates & Rescue Rules:** `CODE_ENGINE_WORKFLOW_SVG` (4-stroke piston/valve/ignition schematic rescuing distorted AI engines!), `CODE_GEAR_TRANSMISSION_RIG`, `CODE_XRAY_CROSS_SECTION`, `CODE_3D_WIREFRAME_TURNTABLE`, `SURVIVOR_DECAY_CURVE`, `ODOMETER_COST_TICKER`, `TRANSATLANTIC_EXPORT_ARC`, `ARCHIVAL_POLAROID_SLAM` + 12 custom `LMA_*` templates.

8. **`CH_011` — Imaginary Survival POV (`imaginary_survival_pov` · `AST_012` · `flat_vector` 2D Lock):**
   - **Palette & Fonts:** `#2F3E3B` (sub-zero pine slate), `#64748B` (frost steel), `#D97706` (wood-stove sanctuary amber accent) · `Teko + Inter Tight`.
   - **Measured Cadence & Trim:** Hook ASL `2.8s` (`DAY 01` starting inventory + storm threshold) · Body ASL `3.8s` · Tail trim `-1.2s` · `1-Clip -> 2-Cut` `1.26x` · Edge crop `1.03x`.
   - **Primary `v10` Templates & Rescue Rules:** `SURVIVAL_RESOURCE_BAR` (`DAY 47 | TEMP -34°C | POWER 38% | KCAL 1,420`), `CODE_XRAY_CROSS_SECTION` (bunker/RV thermal insulation schematic), `VOX_TACTICAL_MAP_ROUTE`, `MORAL_CHOICE_VERDICT_METER`, `BG_SPOTLIGHT_RING_FOCUS`.

9. **`CH_012` & `AST_003` — Iron Chronicle 3D / Unreal Dark-3D Aviation (`iron_chronicle_3d` · `AST_003`):**
   - **Palette & Fonts:** `#0F172A` (stratosphere slate), `#334155` (airframe duralumin), `#60A5FA` (tactical HUD sky-blue accent) · `Chakra Petch + Public Sans`.
   - **Measured Cadence & Trim:** Hook ASL `2.2s` (`>= 12` kinetic cuts in `0:00–0:30` mid-air crisis!) · Body ASL `2.9s` · Tail trim `-1.2s` · `1-Clip -> 2-Cut` `1.28x` · Edge crop `1.04x`.
   - **Optical Grade:** `eq=saturation=0.72:contrast=1.04:gamma=1.02`, shadow lift `>= 26`, `2.2%` Kodachrome grain -> `-14.0 LUFS`.
   - **Primary `v10` Templates & Rescue Rules:** `CODE_3D_WIREFRAME_TURNTABLE` (twin-tail bomber / severed rudder hydraulic line), `CODE_ENGINE_WORKFLOW_SVG` (radial/inline aero engine failure), `NAUTICAL_SONAR_RADAR_SWEEP`, `VERTICAL_DEPTH_ALTITUDE_RAIL`, `DUAL_SPEC_COMPARISON_BARS` + 6 custom `IC_*` templates.

10. **`CH_014` — POV Science Explores (`pov_science_explores` · `AST_013` · `simple_2d` Lock):**
    - **Palette & Fonts:** `#071726` (deep science X-ray navy), `#FB7185` (biological coral), `#22D3EE` (synapse cyan accent) · `Outfit + Fira Code`.
    - **Measured Cadence & Trim:** Hook ASL `2.2s` (`Second 1` wish-fulfillment perk -> `0:08` `#071726` X-ray physics catch!) · Body ASL `2.8s` · Tail trim `-1.2s` · `1-Clip -> 2-Cut` `1.28x` · Edge crop `1.03x`.
    - **Primary `v10` Templates & Rescue Rules:** `CODE_BIO_ANATOMY_PULSE` (organ, vascular, cochlear, and neural pulse vector sims!), `CODE_PRESSURE_STRESS_SIM`, `ICEBERG_5_TIER_LADDER` (14-level exponential scale tracker), `WHISPER_WORD_SYNC_EMPHASIS`, `CRISP_SVG_COMIC_BUBBLE`.

11. **`AST_001` (`three_brothers_anime`) & `AST_002` (`salman_farsi_anime`) — Theatrical Historical 2D Anime Packs:**
    - **Palette & Craft:** Warm amber/gold (`#F59E0B` / `#D97706`) on deep ink (`#1C1917` / `#1E1B18`), `Cinzel` headers, Hook ASL `2.6s–2.8s`, Body ASL `3.5s–3.8s`, `ANIME_CINEMATIC_SUBTITLE_BAR`, `SMOOTH_SPEED_RAMP_WHIP`, `VOX_TACTICAL_MAP_ROUTE` (desert/caravan journeys), `MEMORY_FLASHBACK_FRAME`, `1.5%` warm cel halation grain -> `-14.0 LUFS`.

### 11.2 Isolated Slow English Family Studio Channels (`--workflow slow_english` · Code-Rescue OFF!)
- **10 Isolated Channels (`SE_01..SE_10`):**
  - *Pool A — Toddler/Baby Mischief:* `Tony Baby`, `Anna / Naughty Daisy`, `Miller Baby`, `Miller Good vs Bad`, `Passion / Husky & Custom`.
  - *Pool B — Family & Sibling Emotional:* `Robert`, `Watson`, `Jack`, `Carter`, `Andrew`.
- **Hard Speech & Family Protection Rules:**
  - Native spoken English clip dialogue locked at `1.0x` natural pitch and tempo.
  - Mandatory `0.15s` pre-word and post-word dialogue safety buffer (never run `>0.45s` Faceless VO stripper!).
  - Head/tail AI morph stabilization (`0.15s–0.30s`) applied **only** on silent margin frames when clip duration `> 4.0s` and zero words overlap.
  - Max `1.12x setpts` + gentle `1.00x -> 1.04x` Ken Burns drift to prevent frozen holds; optional clean A1–A2 bottom-center subtitles (`remotion-word-sync-captions`); `-19.0 dB` `SLOW_ENGLISH_MUSIC_DIR` ducking; `-14.0 LUFS` master; **0% Faceless mechanical X-rays or dark-slate schematics**.

---

## 12. Exact Technical Contracts: Renderer Handshake, Safe-Zone Bounding Math & 2-Pass FFmpeg Bus

### 12.1 `v10_master_renderer.html` <-> `motion_renderer_v10.py` Deterministic JS Handshake
To guarantee zero network hangs, zero font-flash glitches, and pixel-identical frame stepping at `1920x1080 @ 30fps`, `motion_renderer_v10.py` drives `v10_master_renderer.html` using this exact 5-step protocol:
1. **Reuse Single Persistent Chromium Context:** Launch headless Chromium at viewport `1920x1080` (`device_scale_factor=1`) once per batch job—never relaunch a fresh browser process per frame!
2. **Inject Locked `2 + 1` Channel CSS Variables:** Set `--primary`, `--secondary`, `--accent`, `--bg-dark`, `--font-heading`, and `--font-body` on `document.documentElement` directly from `CHANNEL_IDENTITY.json` / `CHANNEL_NEEDS_MATRIX.json`.
3. **Load Payload & Await Fonts:** Call `window.loadTemplate(spec)` (with fallback alias `window.__loadOverlay(spec)`), where `spec` provides `{ template_id, mode, duration_sec, palette, fonts, params, data }`, then await `document.fonts.ready`.
4. **Deterministic Frame Clock (`window.seekTo(t)`):** Step `t = frame_idx / 30.0` (or preview timestamp `--time <sec>`). Every SVG stroke offset, Canvas 3D wireframe angle, odometer digit translation, and opacity curve inside `motion_templates_v10/` is computed as a **pure deterministic mathematical function of `t`**—never asynchronous `setTimeout` or uncontrolled CSS infinite animations!
5. **Automated Bounding-Box Safe-Zone Gate (`getBoundingClientRect()`):**
   - Full-bleed `1920x1080` background plates and radial vignettes carry `data-bleed="true"` (or `.bg-bleed`).
   - All foreground HUD pills, titles, cards, callout labels, and chart axes carry `data-safe="true"` and are verified in-browser against:
     `rect.left >= 56`, `rect.top >= 44`, `rect.right <= 1864` (`1920 - 56`), and `rect.bottom <= 1008` (`1080 - 72`).
   - Any element violating safe margins is auto-clamped or flagged before PNG/MP4 encoding!

### 12.2 Reference FFmpeg Optical Polish & EBU R128 Audio Filtergraph
- **Faceless Video Grade & White-Dot Shield (`1920x1080`, `30fps`):**
  ```text
  crop=iw/CROP:ih/CROP,scale=1920:1080:flags=lanczos,
  eq=saturation=SAT:gamma=GAMMA:contrast=CONTRAST,
  curves=m='0/SHADOW_FLOOR 0.5/0.5 1/0.98',
  noise=alls=GRAIN_STRENGTH:allf=t+u,format=yuv420p
  ```
- **Two-Pass Sidechain Ducking & `-14.0 LUFS` Broadcast Audio Bus:**
  1. High-pass VO (`highpass=f=80`) + tighten dead pauses (`>0.45s` Faceless ONLY; `0.15s` buffer on Slow English).
  2. Sidechain-compress BGM (`acompressor` / `sidechaincompress` targeting `-20.0 dB` under Faceless VO, `-19.0 dB` under Slow English speech) + mix `-18.0 dB` micro-SFX (`highpass=f=80`).
  3. Pass 1 `loudnorm=I=-14.0:TP=-1.0:LRA=11:print_format=json` -> measure `measured_I`, `measured_TP`, `measured_LRA`, `measured_thresh` -> Pass 2 linear `loudnorm` with measured parameters (`linear=true`) so loudness hits **`-14.0 LUFS +/- 0.3 LU`** without pumping!

---

## 13. The 11 Zero-Trust Verification Gates (Mandatory Release Checklist)

Before any `Video Editor OS v10.1` update, template pack, or channel onboarding is declared production-ready, verify all **11 Zero-Trust Gates**:

| Gate | Verification Target | Hard Pass Requirement |
| :---: | :--- | :--- |
| **Gate 1** | **Faceless vs Slow English Isolation** | Top-level GUI switcher + CLI `--workflow` hard-wall; `0` Faceless X-rays or `>0.45s` trims ever touch Slow English `0.15s` dialogue buffer. |
| **Gate 2** | **`skills_vault/` & `SKILL_08`** | `VAULT_INDEX.json < 4 KB` (`15` elite `>=89/100` local skills); `SKILL_SELECTION_AUDIT_REPORT.md` logs Installed vs Rejected; `mcp_connectors_status.json` confirms global MCPs untouched; `SKILL_08 >= 5,300w` (`15+p`) mirrored. |
| **Gate 3** | **`REF_MOTION_DNA` & `_EDIT_SKILL.md`** | Real measured Hook/Body ASL, non-AI compositing craft, `2+1` brand hexes, and `LEARNED EPISODE REFINEMENTS` across all 10 active `v9.0` channels + `AST_001..003`. |
| **Gate 4** | **`42+` Broadcast Templates & 6 Live 1080p PNGs** | `CATALOG_40_TEMPLATES.json` covers all 8 Families; live `1920x1080` renders of `CODE_ENGINE_WORKFLOW_SVG`, `CODE_BIO_ANATOMY_PULSE`, `BG_SPOTLIGHT_RING_FOCUS`, `BG_FAMOUS_ARCHIVE_PARALLAX`, `VOX_TACTICAL_MAP_ROUTE`, and `SURVIVOR_DECAY_CURVE` pass vision check (`0` rainbow slop, `0` typos, `0` edge clipping). |
| **Gate 5** | **`clip_flaw_inspector.py` 7-Gate Director** | Broken engine/anatomy/tail-melt/monotony clips route to accurate `RESCUE_WITH_CODE` / `TAIL_TRIM_2CUT` / `ENHANCE_WITH_OVERLAY` within `25%–35%` MG band. |
| **Gate 6** | **`batch_edit_queue.py` Multi-Job Resume** | Multi-channel queue persists `batch_state.json` and resumes cleanly from simulated mid-batch interruption without mixing workflows. |
| **Gate 7** | **`on_new_channel_added.py` Auto-Plug** | Simulated new channel with `[MISSING_GAP]` produces `EDITING_NEEDS_SPEC.json`, triggers `auto_skill_resolver.py`, and scaffolds `_EDIT_SKILL.md` cleanly (`0` dry-run junk left in production). |
| **Gate 8** | **`auto_skill_resolver.py` 5-Gate Filter** | Approves `>=85/100` free local module and blocks paid SaaS wrappers, rainbow math slop, Slow-English conflicts, and unsafe `.dll` binaries. |
| **Gate 9** | **`market_proof_updater.py` & Self-Learner** | Pre-update snapshot backup + validation/rollback works; `post_edit_self_learner.py` updates `daily_editor_evolution_log.md`, `CHANNEL_EDIT_MEMORY.json`, `RESCUE_PATTERNS_DB.json`, and `_EDIT_SKILL.md`. |
| **Gate 10** | **Hub-and-Spoke Cloud Sheet & Multi-Tab Doc** | Live 4-Tab `VIDEO_EDITOR_MASTER_DB` Sheet == local `.xlsx`; single Multi-Tab `VIDEO_EDITOR_MASTER_BIBLE` Doc populated; Parent `AGENCY_MASTER_PILLAR_SHEET` has 2 links + `RULE_028/029` + Col N `0 RED` preserved! |
| **Gate 11** | **`v9.0` Non-Regression, Drive ZIPs & GitHub** | `validate_niche_pack.py --v90` `10/10 PASS`; clean `Video_Editor_OS_LATEST.zip` & `ALL_AGENCY_PLUGINS_MASTER_LATEST.zip` (`0` secrets/`.env`/media) synced in-place to Drive + GitHub `v10.1` clean! |

---

## 14. Fast Troubleshooting Matrix (`Video Editor OS v10.1`)

| Symptom | Root Cause | Exact 1-Step Resolution |
| :--- | :--- | :--- |
| **Right-edge badge/depth numbers clipped** | Badge missing safe margin or wrapping across 2 lines | Anchor at `right: 56px; top: 44px; white-space: nowrap; max-width: 420px` and mark `data-safe="true"` so `motion_renderer_v10.py` enforces `right <= 1864`. |
| **Playwright template frame looks blank or wrong font** | Screenshot captured before webfonts or `seekTo(t)` finished | Always `await document.fonts.ready` after `window.loadTemplate(spec)` and call `window.seekTo(t)` synchronously before `page.screenshot()`. |
| **Slow English dialogue sounds clipped at word edges** | Job accidentally ran with `--workflow faceless` (`>0.45s` VO trim) | Pass `--workflow slow_english` (or switch GUI Top Mode Switcher to `🗣️ Slow English Family Studio`) to lock `0.15s` speech safety buffer. |
| **Dark underwater/night scene crushes to pure black** | Raw Flow clip shadow floor `< 12` without shadow lift | Apply channel `curves` shadow floor lift (`min_luma >= 18–32` per `CHANNEL_NEEDS_MATRIX.json`) + `2.0%` temporal 35mm grain. |
| **AI engine/gear/organ clip looks melted or rubbery** | Generative video model cannot simulate rigid kinematics | Let `clip_flaw_inspector.py` Gate G1/G6 assign `RESCUE_WITH_CODE` -> `CODE_ENGINE_WORKFLOW_SVG` / `CODE_GEAR_TRANSMISSION_RIG` / `CODE_BIO_ANATOMY_PULSE`. |
| **Market-Proof update fails safe-zone render test** | Upstream skill/template change introduced overflow or syntax bug | `market_proof_updater.py` automatically restores `backups/pre_update_<timestamp>/` and logs the failed check in `daily_editor_evolution_log.md`. |

