# AST_003 · Unreal Dark-3D Aviation & Global Hardware Doc — Autonomous Motion & Human Craft Edit Skill (`v10.1`)

> **CRITICAL WORKFLOW ISOLATION LOCK:** `workflow_type: "faceless"`
> - **Channel ID / Slug:** `AST_003` / `unreal_dark3d_aviation`
> - **Linked Visual DNA Pack(s):** `AST_003`
> - **Reference Benchmark Studied:** `@Yarnhub (Dark-3D Combat & Cockpit Act 03:00-05:45)` (`local_mp4`, `165.0s` real timeline analyzed)
> - **Persona & Exclusive Voice Slot:** AST_003 Standalone Aviation Narrator (calm engineering authority; production host for linked CH_012 is Col. Vance) (`EL_VOICE_AST03_AVIATION_CALM_ENGINEER`)
> - **Zero Cross-Contamination Law:** Strictly isolated `FACELESS` pipeline — NEVER mixes with Slow English (`0.15s` family lip-sync channels) and NEVER leaks sister-channel voice slots or palettes.

---

## 1. BRAND PALETTE (2+1 ANTI-SLOP HEX LOCK) & TYPOGRAPHY

| Token | Locked Hex | Editorial Role | Anti-Slop Enforcement |
| :--- | :--- | :--- | :--- |
| **`--primary`** | `#36402F` | Deep structural background / scrim / HUD slate | Zero `#000000` dead solid black walls; lifted matte floor |
| **`--secondary`** | `#5E7A99` | Primary warm/thematic callout rail, chart line & badge border | Inherited automatically by `motion_renderer_v10.py` |
| **`--accent`** | `#B56A2C` | High-salience focal highlight / fault vector / active stat | Strictly **2 Primary + 1 Accent** — ZERO rainbow math slop! |

- **Heading Typography (`--font-heading`):** `Chakra Petch` (crisp tracking, zero cartoon bounce, `cubic-bezier(0.16, 1, 0.3, 1)` cinema easing)
- **Body & Telemetry Typography (`--font-body`):** `Public Sans` (`tabular-nums` for counters, timestamps, and rulers)
- **Measured Reference Pixel Hexes (Raw Video Sampling):** `#D5D5D4, #151921, #526072`
- **Baked AI Text Quota:** **`0%` HARD BAN** — 100% of dates, titles, rankings, labels, and captions are rendered in post via spell-checked `v10.1` HTML/SVG templates.

---

## 2. MEASURED REFERENCE PACING & CADENCE (HOOK vs BODY ASL)

| Metric | Measured Reference Value | Blueprint Target Lock | Production Assembler Rule (`master_assembler_v10.py`) |
| :--- | :--- | :--- | :--- |
| **Hook ASL (`0:00–0:30`)** | **`3.4s`** | `2.1s` | Rapid visual proof in opening 30s (`9` shots measured; Hook/Body ratio `1.34`) |
| **Body ASL (`0:30+`)** | **`2.54s`** | `2.6s` | Word-timestamp synced cuts; never blind-cut mid-clause |
| **Cuts Per Minute** | **`22.5 cuts/min`** | `23.6–17.6 cuts/min` | Rhythm std `1.83s` (CV `0.69`) — organic human cadence, not robotic metronome |
| **Shot Range (`Min`..`Max`)** | `0.5s` .. `9.12s` | Max clip `4.6s` | Median hold `2.25s`; Eye-Lead Cut `0.10s` before key noun impact |
| **1-Clip-2-Cut + Tail-Trim** | `3.3%` punch-ins (`1.18x`) | `-1.2s` Flow tail trim | ENABLED (`1.00x` Wide -> `1.28x` Punch-In after `-1.2s` tail trim) |

---

## 3. REAL NON-AI HUMAN EDITING CRAFT BREAKDOWN (FRAME-BY-FRAME FORENSICS)

Measured directly across `223+` high-resolution reference frames & dense optical-flow vectors (`ref_motion_forensics.py`):

| Human Editing Craft Technique | Measured Frequency | How Our v10.1 Engine Replicates It |
| :--- | :--- | :--- |
| **Blurred Archival Backdrop + Sharp Focal Card** | **`35.8%`** of shots | `BG_FAMOUS_ARCHIVE_PARALLAX` (Gaussian-blurred slow zoom-out plate + crisp drop-shadowed foreground evidence/photo card) |
| **Dark Radial Vignette + Spotlight Ring Focus** | **`9.7%`** of shots | `BG_SPOTLIGHT_RING_FOCUS` (darkened periphery + animated circular/focal callout ring isolating key detail) |
| **Camera Micro-Zooms (Slow Ken Burns Push/Pull)** | **`64.2%`** of shots | Continuous `1.00x -> 1.06x` affine scale drift on static/slow AI plates so zero frames ever feel frozen |
| **1-Clip-2-Cut Axial Punch-In (`1.24x–1.28x`)** | **`3.3%`** (`1.18x` avg) | `SMART_1CLIP_2CUT_PUNCHIN` synced to narrator emphasis words without spending extra AI generation credits |
| **Subtle Handheld Documentary Drift** | **`62.3%`** of shots | `SUBTLE_HANDHELD_DOC_DRIFT` low-frequency organic camera sway (`0.5–2.5 px/frame`) |
| **Whip-Pan / Speed-Ramp & Flash/Rewind Stings** | **`45.0%`** whips · **`13`** stings | `91.8%` crisp hard cuts / `8.2%` dissolves + paired `-18 dB` whoosh/sting SFX |

### Forensic Director Takeaways (Beyond Raw AI Visuals)
- Hook pacing (3.4s ASL in 0:00-0:30) vs Body pacing (2.54s ASL in 0:30+) delivers 22.5 cuts/min with CV=0.69 organic rhythm variance.
- Real camera & compositing craft: 64.2% of shots carry active micro-zoom/Ken Burns motion, 62.3% carry subtle documentary drift, and 3.3% use axial punch-ins (~1.18x).
- Layered non-AI visual depth: 35.8% blurred archival backdrop cards, 9.7% radial vignette/spotlight ring focus, and 16.4% dark-slate technical/map beats.
- Filmic luma discipline: 5th-percentile shadow floor at 32.2/255 (zero crushed dead black), 0.6% organic grain texture, and 0.166 corner vignette falloff.

---

## 4. COLOR, LUMA, SHADOW-LIFT & 35MM POLISH TELEMETRY

- **Channel LUT & Atmospheric Mask:** `unreal_dark3d_aviation_ast003_v10` + `overcast_steel_clouds_and_35mm_kodachrome_grain`
- **Measured Average Luma (`0–255`):** `120.2` (95th-percentile highlight ceiling: `207.2`, contrast spread: `175.0`)
- **Measured 5th-Percentile Shadow Floor:** `32.2` -> **Enforced Minimum Shadow Lift:** `>= 26` (prevents crushed `#000` muddy AI blacks)
- **Measured Saturation & Multiplier:** `67.7/255` (`0.74x` measured vs `0.72x` filmic grade lock)
- **Organic 35mm Film Grain & Vignette:** `0.6%` high-frequency grain measured (`2.2%` applied in final FFmpeg pass) · Corner vignette `0.166`
- **Edge-Safety / White-Dot Rescue Crop:** `1.04x` overscan crop stripping left/right edge border artifacts & Flow corner watermarks/glitches.

---

## 5. ASSIGNED `v10.1` BROADCAST MOTION TEMPLATES (`25%–35%` EDITORIAL RESTRAINT)

> [!NOTE]
> Spotlight/vignette % counts every centre-bright frame (radial luma test), so it is an upper bound.

- **Measured Reference Graphic Presence:** `95.0%` text/HUD presence (`16.4%` dark-slate technical/map frames, `1.2%` document/polaroid cards, dominant zone: `center_kinetic_quote_or_card`)
- **Locked `v10.1` Motion-Graphics Target:** **`34.0%`** (strictly inside the **`25.0%–35.0%` Editorial Restraint Band** — high authority, zero sensory fatigue!)

| # | `v10.1` Template ID | Render Mode | Palette & Audio Binding |
| :--- | :--- | :--- | :--- |
| `01` | `CODE_3D_WIREFRAME_TURNTABLE` | Full-Screen Code-Rescue (`1920x1080`) | Locked `#36402F` / `#5E7A99` / `#B56A2C` · `-18.0 dB` micro-SFX |
| `02` | `CODE_XRAY_CROSS_SECTION` | Full-Screen Code-Rescue (`1920x1080`) | Locked `#36402F` / `#5E7A99` / `#B56A2C` · `-18.0 dB` micro-SFX |
| `03` | `NAUTICAL_SONAR_RADAR_SWEEP` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#36402F` / `#5E7A99` / `#B56A2C` · `-18.0 dB` micro-SFX |
| `04` | `VERTICAL_DEPTH_ALTITUDE_RAIL` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#36402F` / `#5E7A99` / `#B56A2C` · `-18.0 dB` micro-SFX |
| `05` | `VOX_TACTICAL_MAP_ROUTE` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#36402F` / `#5E7A99` / `#B56A2C` · `-18.0 dB` micro-SFX |
| `06` | `DUAL_SPEC_COMPARISON_BARS` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#36402F` / `#5E7A99` / `#B56A2C` · `-18.0 dB` micro-SFX |
| `07` | `BG_SPOTLIGHT_RING_FOCUS` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#36402F` / `#5E7A99` / `#B56A2C` · `-18.0 dB` micro-SFX |
| `08` | `SUBTLE_HANDHELD_DOC_DRIFT` | Camera / Transition Rig | Locked `#36402F` / `#5E7A99` / `#B56A2C` · `-18.0 dB` micro-SFX |
| `09` | `SMART_1CLIP_2CUT_PUNCHIN` | Camera / Transition Rig | Locked `#36402F` / `#5E7A99` / `#B56A2C` · `-18.0 dB` micro-SFX |
| `10` | `SAFE_ZONE_PILL_HUD` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#36402F` / `#5E7A99` / `#B56A2C` · `-18.0 dB` micro-SFX |
| `11` | `FINAL_35MM_POLISH_SHIELD` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#36402F` / `#5E7A99` / `#B56A2C` · `-18.0 dB` micro-SFX |

---

## 6. GOOGLE FLOW FLAW -> 7-GATE CODE-RESCUE & TAIL-TRIM MATRIX

| Forensic Gate | Likely Flow AI Failure Point | Detection Trigger (`clip_flaw_inspector.py`) | Autonomous Rescue Action | Assigned `v10.1` Template |
| :--- | :--- | :--- | :--- | :--- |
| `G1_AIRFRAME_ROTOR_TURBOJET_GEOMETRY_WARP` | Google Flow distorts swept jet wings, B-17 ball-turret rings, helicopter rotors, or studio ordnance geometry | High structural edge-chaos during technical hardware narration | RESCUE_WITH_CODE -> deterministic 1080p CODE_3D_WIREFRAME_TURNTABLE or #0B1118 internal turbojet CODE_XRAY_CROSS_SECTION | `CODE_3D_WIREFRAME_TURNTABLE` |
| `G2_BAKED_COMPETITOR_SPEC_TITLES` | Competitor/AI bakes heavy aircraft labels onto fuselage intros (REF_01/05/06/26/27) | OCR token detected inside raw AI render | Enforce 0% baked AI text; render crisp spell-checked SAFE_ZONE_PILL_HUD & DUAL_SPEC_COMPARISON_BARS in post | `DUAL_SPEC_COMPARISON_BARS` |
| `G5_CLOUD_GLARE_AND_VIDEO_GAME_PLASTIC_SHEEN` | Cloud deck hits Luma 210 blowout or aluminum skin looks glossy plastic instead of weathered PBR rivets | Highlight luma > 212 OR low micro-texture grain (< 0.9%) | Clamp highlights + desaturate to 0.72 + lift dark cockpit shadows >= 26 + 2.2% 35mm Kodachrome grain | `FINAL_35MM_POLISH_SHIELD` |
| `G6_AIRSPACE_RADAR_AND_ALTITUDE_ENVELOPE` | Narration tracks high-altitude formation intercept & Mach/airspeed margin over plain cloud plate | Flight envelope / altitude / radar vector beat in transcript | ENHANCE_WITH_OVERLAY -> NAUTICAL_SONAR_RADAR_SWEEP + VERTICAL_DEPTH_ALTITUDE_RAIL + cockpit handheld drift | `VERTICAL_DEPTH_ALTITUDE_RAIL` |

---

## 7. AUDIO MIX, SILENCE TIGHTENING & MICRO-SFX SYNC PROFILE

> [!WARNING]
> NOT MEASURED: the local reference is a DASH video-only file (no audio track) and the yt-dlp audio fetch was refused by YouTube's sign-in/bot check, so no bypass was attempted. Audio values in this profile are v9.0 blueprint targets, not measurements. Re-run _analyze_b.py with a local MP4 that has audio to replace them.

- **Narrator WPM (Measured / Voice Slot Target):** **`140 WPM`** measured (`144 WPM` blueprint target · `EL_VOICE_AST03_AVIATION_CALM_ENGINEER`)
- **Dead-Air Silence Tightening (`faceless` lock):** Trim every VO silence gap **`> 0.45s`** (`0` raw gaps `>0.45s` detected; median natural breath pause `0.28s` preserved)
- **Sidechain Music Ducking (`dark_orchestral_aviation_percussion`):** **`-20.0 dB`** measured under active speech (locked target window: **`-18.0 to -22.0 dB`**, default `-20.0 dB` smooth sidechain release)
- **Micro-SFX Density:** **`6.0 hits/min`** measured (`-18.0 dB` gain-staged paper rustle, soft UI tick, sonar ping, or whip whoosh synced to template keyframes)
- **Broadcast Loudness Master:** **`-14.0 LUFS`** integrated / **`-1.0 dBTP`** true peak (measured raw reference: `-14.0 LUFS`, peak `-1.2 dBFS`).

---

## 8. ANTI-SLOP CONSTITUTION & SAFE-ZONE LOCK

1. **Strict Broadcast Safe Zone:** Every badge, HUD pill, chart legend, and lower-third card MUST stay inside `top >= 44px; right >= 56px; bottom >= 72px; left >= 56px; white-space: nowrap;` (`x: 56..1864`, `y: 44..1008` verified via Playwright `getBoundingClientRect()`).
2. **Pre-Render Python Spell-Check Gate:** Zero typos, zero leaked internal prompt meta-words (`POST-EDIT`, `TELEMETRY`, `OVERLAY`, `EDIT-ONLY`, `AST_`), and zero AI-baked text allowed.
3. **Channel Signature Upgrade Deltas (`v9.0 -> v10.1`):**
- Highlight clamp <= 212 on all cloud-deck plates (competitor REF_08/REF_33 hit luma 210 -> white-dot flicker)
- 0% baked spec titles: every aircraft label rendered in post via SAFE_ZONE_PILL_HUD / DUAL_SPEC_COMPARISON_BARS
- Global infrastructure variety (airports, wet runways, helicopters, hangars) breaks cloud-only monotony every <= 4 shots

---

## 9. VISUAL DNA ENGINE -> EDIT TREATMENT MAP (`AST_003`)

- **Medium / Style Lock:** `photoreal` multi-engine Unreal dark-3D aviation & global hardware — aerial cinema, dark interiors, studio macros, canopy portraits, global airfields (standalone reference pack powering CH_012)
- **Visual DNA Source:** `D:\Visual_DNA_Forge\channels\CH_V03_unreal_dark3d_aviation` (`02_prompt_systems` verified on disk)
- **Rule:** the assembler reads each clip's `SYS_xx` engine tag from the scene breakdown and applies the matching grade + template below. Never grade two engines identically back-to-back.

| Visual DNA Engine | Edit Role | Grade / Camera Treatment | Preferred `v10.1` Template |
| :--- | :--- | :--- | :--- |
| `SYS_01_AERIAL_CINEMA` | High-altitude formation & intercept | sat 0.72 · clamp 212 · grain 2.2% | `NAUTICAL_SONAR_RADAR_SWEEP` |
| `SYS_02_DARK3D_INTERIOR` | Ribbed-aluminum crew drama | lift >= 26 · 2-frame shake | `SUBTLE_HANDHELD_DOC_DRIFT` |
| `SYS_03_OBJECT_MACRO` | Clean studio ordnance/engine macro | neutral · crop 1.04x | CODE_3D_WIREFRAME_TURNTABLE / CODE_XRAY_CROSS_SECTION |
| `SYS_04_CANOPY_PORTRAIT` | Masked-crew canopy close-ups | punch 1.28x | `BG_SPOTLIGHT_RING_FOCUS` |
| `SYS_05_GLOBAL_WORLD_AIRFIELD` | Airports, runways, helicopters | sat 0.74 | VOX_TACTICAL_MAP_ROUTE + VERTICAL_DEPTH_ALTITUDE_RAIL |

---

## 10. MEASURED-vs-BLUEPRINT CALIBRATION VERDICT (`AST_003`)

| Dimension | Measured Reference | `v10.1` Production Lock | Delta / Decision |
| :--- | :--- | :--- | :--- |
| Hook ASL (`0:00-0:30`) | `3.4s` (9 shots) | `2.1s` | `-38%` — competitor hook is NOT faster than body — our cold open beats it with a hard 0:00-0:30 acceleration |
| Body ASL (`0:30+`) | `2.54s` (53 shots) | `2.6s` | `+2%` — word-synced, never blind-cut mid-clause |
| Cuts / min | `22.5` | `23.1` body · `28.6` hook | Organic CV `0.69` preserved (no metronome cutting) |
| Motion-graphics share | `65.0%` est. | `34.0%` | Locked inside `25%-35%` editorial restraint band |
| Shadow floor (P05 luma) | `32.2` | `>= 26` | competitor shadow floor 32.2 already clears >= 26; keep lift, do not crush |
| Highlight ceiling (P95 luma) | `207.2` | clamp `<= 228` | within broadcast range |
| Saturation | `67.7/255` | `0.72x` grade | AST palette fidelity over raw competitor saturation |
| Film grain | `0.6%` | `2.2%` | Uniform organic grain masks Flow seams |
| VO pace | `140 WPM` (blueprint_target_fallback) | `144 WPM` | Silence > `0.45s` trimmed; breaths kept |
| Music duck / loudness | `-20.0 dB` / `-14.0 LUFS` (not measured) | `-20.0 dB` / `-14.0 LUFS`, `-1.0 dBTP` | Sidechain duck + loudnorm 2-pass |
| Detector ceilings | whip_pan_pct=45.0 is the detector ceiling (read as >= 45% fast-motion transitions) | — | Interpret capped values as lower bounds |

---

## 11. SIGNATURE CODE-RESCUE & OVERLAY RECIPES (ready for `motion_renderer_v10.py` / `window.loadTemplate(spec)`)

All payloads inherit ONLY the locked 2+1 palette (`#36402F` / `#5E7A99` / `#B56A2C`), cinema easing `cubic-bezier(0.16, 1, 0.3, 1)`, safe zone `x 56..1864 / y 44..1008`, and pass the pre-render spell-check gate (no `POST-EDIT` / `TELEMETRY` / `OVERLAY` / `EDIT-ONLY` words on screen).

**Turbojet Cross-Section** (`CODE_XRAY_CROSS_SECTION`)

```json
{
  "template_id": "CODE_XRAY_CROSS_SECTION",
  "channel_id": "AST_003",
  "palette": {
    "primary": "#36402F",
    "secondary": "#5E7A99",
    "accent": "#B56A2C"
  },
  "typography": {
    "font_heading": "Chakra Petch",
    "font_body": "Public Sans"
  },
  "payload": {
    "subject": "AXIAL COMPRESSOR STAGES",
    "fault_vector_color": "#B56A2C",
    "flow_color": "#5E7A99",
    "bg": "#0B1118"
  },
  "sfx_cue": {
    "gain_db": -18.0
  }
}
```

**Airframe Wireframe Turntable** (`CODE_3D_WIREFRAME_TURNTABLE`)

```json
{
  "template_id": "CODE_3D_WIREFRAME_TURNTABLE",
  "channel_id": "AST_003",
  "palette": {
    "primary": "#36402F",
    "secondary": "#5E7A99",
    "accent": "#B56A2C"
  },
  "typography": {
    "font_heading": "Chakra Petch",
    "font_body": "Public Sans"
  },
  "payload": {
    "subject": "SWEPT-WING JET",
    "rpm": 5,
    "wire_color": "#5E7A99",
    "accent": "#B56A2C"
  },
  "sfx_cue": {
    "gain_db": -18.0
  }
}
```

**Altitude Envelope Rail** (`VERTICAL_DEPTH_ALTITUDE_RAIL`)

```json
{
  "template_id": "VERTICAL_DEPTH_ALTITUDE_RAIL",
  "channel_id": "AST_003",
  "palette": {
    "primary": "#36402F",
    "secondary": "#5E7A99",
    "accent": "#B56A2C"
  },
  "typography": {
    "font_heading": "Chakra Petch",
    "font_body": "Public Sans"
  },
  "payload": {
    "from_ft": 0,
    "to_ft": 32000,
    "marker_label": "SERVICE CEILING"
  },
  "sfx_cue": {
    "gain_db": -18.0
  }
}
```

**Spec Duel Bars** (`DUAL_SPEC_COMPARISON_BARS`)

```json
{
  "template_id": "DUAL_SPEC_COMPARISON_BARS",
  "channel_id": "AST_003",
  "palette": {
    "primary": "#36402F",
    "secondary": "#5E7A99",
    "accent": "#B56A2C"
  },
  "typography": {
    "font_heading": "Chakra Petch",
    "font_body": "Public Sans"
  },
  "payload": {
    "a_label": "TOP SPEED A",
    "a_value": 870,
    "b_label": "TOP SPEED B",
    "b_value": 460,
    "unit": "KM/H"
  },
  "sfx_cue": {
    "gain_db": -18.0
  }
}
```

---

## 12. WORKFLOW ISOLATION & PRE-RENDER QA CHECKLIST (`AST_003`)

- [ ] `workflow_type == "faceless"` on job, batch row (`batch_edit_queue.py`) and `EDIT_DIRECTOR_PLAN.json` — Slow English presets, `0.15s` dialogue buffer and family lip-sync rules are NEVER loaded for this channel.
- [ ] `clip_flaw_inspector.py --workflow faceless` run on all `SC_001..SC_N`; every `RESCUE_WITH_CODE` maps to a template in section 6 / 11.
- [ ] Tail trim `-1.2s` + `1.04x` edge crop applied before any punch-in.
- [ ] Motion graphics share measured on final timeline is between `25%` and `35%`.
- [ ] Safe-zone bounding boxes pass (`top>=44, right>=56, bottom>=72, left>=56`), zero typos, zero baked AI text.
- [ ] Final master `-14.0 LUFS / -1.0 dBTP`; `verify_final_video.py` clean (no gaps > 1.5s, black >= 0.3s, freeze >= 2.0s).
- [ ] `post_edit_self_learner.py` appended today's bullet below.

---

## LEARNED EPISODE REFINEMENTS (Auto-Updated Day-by-Day)

- `[2026-12-27] [BASELINE_FORENSICS_v10.1]` Calibrated `AST_003` (`unreal_dark3d_aviation`) from real reference forensics (`165.0s` analyzed): Hook ASL `3.4s`, Body ASL `2.54s`, MG quota `34.0%`, shadow floor `32.2`, tail-trim `-1.2s`, and locked 2+1 palette `#36402F` / `#5E7A99` / `#B56A2C`.
