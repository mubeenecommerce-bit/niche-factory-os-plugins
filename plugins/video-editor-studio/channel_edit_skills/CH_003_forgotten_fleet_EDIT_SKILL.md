# CH_003 · Forgotten Fleet — Autonomous Motion & Human Craft Edit Skill (`v10.1`)

> **CRITICAL WORKFLOW ISOLATION LOCK:** `workflow_type: "faceless"`
> - **Channel ID / Slug:** `CH_003` / `forgotten_fleet`
> - **Linked Visual DNA Pack(s):** `AST_007`
> - **Reference Benchmark Studied:** `@ForgottenFleet1` (`reference_keyframes_plus_blueprint`, `0.0s` of real video timeline analyzed, `20` frames)
> - **MEASUREMENT BASIS:** `blueprint_calibrated_plus_reference_keyframes` — honesty ledger:
> - NO reference video could be decoded for this channel (no local MP4 and YouTube pull unavailable: YouTube anti-bot gate (Sign in to confirm you're not a bot) - not bypassed; falling back to local assets).
> - Hook/Body ASL, cuts/min, camera moves, transition mix and audio values are BLUEPRINT-CALIBRATED targets (EDIT_BLUEPRINT.json), NOT measured from video.
> - Color/luma/grain/vignette and graphics-zone stats are MEASURED from 20 still frames (competitor_reference_keyframes); cut-rhythm stats are null because stills carry no timing.
> - Competitor reference ASL from the VDF forensic dossier (earlier frame-gap study): 4.39s.
> - **Persona & Exclusive Voice Slot:** Chief Naval Archivist (measured maritime historian citing ship deck logs & drydock blueprints) (`EL_VOICE_03_FLEET_GRAVEL_DOC`)
> - **Zero Cross-Contamination Law:** Strictly isolated `FACELESS` pipeline — NEVER mixes with Slow English (`0.15s` family lip-sync channels) and NEVER leaks sister-channel voice slots or palettes.

---

## 1. BRAND PALETTE (2+1 ANTI-SLOP HEX LOCK) & TYPOGRAPHY

| Token | Locked Hex | Editorial Role | Anti-Slop Enforcement |
| :--- | :--- | :--- | :--- |
| **`--primary`** | `#0C2340` | Deep structural background / scrim / HUD slate | Zero `#000000` dead solid black walls; lifted matte floor |
| **`--secondary`** | `#B45309` | Primary warm/thematic callout rail, chart line & badge border | Inherited automatically by `motion_renderer_v10.py` |
| **`--accent`** | `#64748B` | High-salience focal highlight / fault vector / active stat | Strictly **2 Primary + 1 Accent** — ZERO rainbow math slop! |

- **Heading Typography (`--font-heading`):** `Oswald` (crisp tracking, zero cartoon bounce, `cubic-bezier(0.16, 1, 0.3, 1)` cinema easing)
- **Body & Telemetry Typography (`--font-body`):** `Source Sans 3` (`tabular-nums` for counters, timestamps, and rulers)
- **Measured Reference Pixel Hexes (Raw Video Sampling):** `#151E1C, #9B9C94, #535F58`
- **Baked AI Text Quota:** **`0%` HARD BAN** — 100% of dates, titles, rankings, labels, and captions are rendered in post via spell-checked `v10.1` HTML/SVG templates.

---

## 2. CALIBRATED REFERENCE PACING & CADENCE (HOOK vs BODY ASL)

| Metric | Calibrated Reference Value | Blueprint Target Lock | Production Assembler Rule (`master_assembler_v10.py`) |
| :--- | :--- | :--- | :--- |
| **Hook ASL (`0:00–0:30`)** | **`3.0s`** (`4.39s` competitor ASL from VDF forensic dossier) | `3.0s` | Rapid visual proof in opening 30s (`10` shots; Hook/Body ratio `0.71`) |
| **Body ASL (`0:30+`)** | **`4.2s`** | `4.2s` | Word-timestamp synced cuts; never blind-cut mid-clause |
| **Cuts Per Minute** | **`14.3 cuts/min`** | `14.3–20.0 cuts/min` | Rhythm std n/a (stills carry no timing) (CV n/a (stills carry no timing)) — organic human cadence, not robotic metronome |
| **Shot Range (`Min`..`Max`)** | n/a (stills carry no timing) .. 4.5s | Max clip `4.5s` | Median hold n/a (stills carry no timing); Eye-Lead Cut `0.10s` before key noun impact |
| **1-Clip-2-Cut + Tail-Trim** | `100.0%` punch-ins (`1.26x`) | `-1.0s` Flow tail trim | ENABLED (`1.00x` Wide -> `1.26x` Punch-In after `-1.0s` tail trim) |

---

## 3. NON-AI HUMAN EDITING CRAFT BREAKDOWN (REFERENCE-KEYFRAME FORENSICS + BLUEPRINT PRIORS)

Spatial rows (backdrop / spotlight / cards / diagrams / captions) are MEASURED on `20` reference stills; temporal rows (Ken Burns, punch-in, whip, cut mix) are EDIT_BLUEPRINT priors because no video could be decoded.

| Human Editing Craft Technique | Calibrated Frequency | How Our v10.1 Engine Replicates It |
| :--- | :--- | :--- |
| **Blurred Archival Backdrop + Sharp Focal Card** | **`30.0%`** of shots | `BG_FAMOUS_ARCHIVE_PARALLAX` (Gaussian-blurred slow zoom-out plate + crisp drop-shadowed foreground evidence/photo card) |
| **Dark Radial Vignette + Spotlight Ring Focus** | **`35.0%`** of shots | `BG_SPOTLIGHT_RING_FOCUS` (darkened periphery + animated circular/focal callout ring isolating key detail) |
| **Camera Micro-Zooms (Slow Ken Burns Push/Pull)** | **`6.0%`** of shots | Continuous `1.00x -> 1.06x` affine scale drift on static/slow AI plates so zero frames ever feel frozen |
| **1-Clip-2-Cut Axial Punch-In (`1.24x–1.28x`)** | **`100.0%`** (`1.26x` avg) | `SMART_1CLIP_2CUT_PUNCHIN` synced to narrator emphasis words without spending extra AI generation credits |
| **Subtle Handheld Documentary Drift** | **`0.0%`** of shots | `SUBTLE_HANDHELD_DOC_DRIFT` low-frequency organic camera sway (`0.5–2.5 px/frame`) |
| **Whip-Pan / Speed-Ramp & Flash/Rewind Stings** | **`15.0%`** whips · **`0`** stings | `70.0%` crisp hard cuts / `15.0%` dissolves + paired `-18 dB` whoosh/sting SFX |

### Forensic Director Takeaways (Beyond Raw AI Visuals)
- Pacing is BLUEPRINT-CALIBRATED (Hook 3.0s / Body 4.2s ASL); no reference video was decodable, so cut rhythm and camera-move frequencies are targets, not measurements.
- Camera/transition mix comes from EDIT_BLUEPRINT: 70.0% hard cuts, 15.0% whip/zoom, 15.0% dissolves, 6.0% Ken Burns, punch-in 1.26x.
- MEASURED from 20 reference stills: 30.0% blurred-backdrop frames, 35.0% vignette/spotlight-focus frames, 0.0% dark-slate technical/map frames, 30.0% document/polaroid-card frames.
- MEASURED filmic luma: 5th-percentile shadow floor 32.4/255, grain 0.6%, corner vignette 0.267.

---

## 4. COLOR, LUMA, SHADOW-LIFT & 35MM POLISH TELEMETRY

- **Channel LUT & Atmospheric Mask:** `forgotten_fleet_filmic_v51` + `sea_spray_grain`
- **Measured Average Luma (`0–255`):** `109.5` (95th-percentile highlight ceiling: `192.8`, contrast spread: `160.4`)
- **Measured 5th-Percentile Shadow Floor:** `32.4` -> **Enforced Minimum Shadow Lift:** `>= 18` (prevents crushed `#000` muddy AI blacks)
- **Measured Saturation & Multiplier:** `48.1/255` (`0.55x` measured vs `0.84x` filmic grade lock)
- **Organic 35mm Film Grain & Vignette:** `0.6%` high-frequency grain measured (`2.0%` applied in final FFmpeg pass) · Corner vignette `0.267`
- **Edge-Safety / White-Dot Rescue Crop:** `1.04x` overscan crop stripping left/right edge border artifacts & Flow corner watermarks/glitches.

---

## 5. ASSIGNED `v10.1` BROADCAST MOTION TEMPLATES (`25%–35%` EDITORIAL RESTRAINT)

- **Measured Reference Graphic Presence:** `95.0%` text/HUD presence (`0.0%` dark-slate technical/map frames, `30.0%` document/polaroid cards, dominant zone: `center_kinetic_quote_or_card`)
- **Locked `v10.1` Motion-Graphics Target:** **`34.0%`** (strictly inside the **`25.0%–35.0%` Editorial Restraint Band** — high authority, zero sensory fatigue!)

| # | `v10.1` Template ID | Render Mode | Palette & Audio Binding |
| :--- | :--- | :--- | :--- |
| `01` | `BG_SPOTLIGHT_RING_FOCUS` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#0C2340` / `#B45309` / `#64748B` · `-18.0 dB` micro-SFX |
| `02` | `BG_FAMOUS_ARCHIVE_PARALLAX` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#0C2340` / `#B45309` / `#64748B` · `-18.0 dB` micro-SFX |
| `03` | `ARCHIVAL_POLAROID_SLAM` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#0C2340` / `#B45309` / `#64748B` · `-18.0 dB` micro-SFX |
| `04` | `CODE_XRAY_CROSS_SECTION` | Full-Screen Code-Rescue (`1920x1080`) | Locked `#0C2340` / `#B45309` / `#64748B` · `-18.0 dB` micro-SFX |
| `05` | `CODE_PRESSURE_STRESS_SIM` | Full-Screen Code-Rescue (`1920x1080`) | Locked `#0C2340` / `#B45309` / `#64748B` · `-18.0 dB` micro-SFX |
| `06` | `NAUTICAL_SONAR_RADAR_SWEEP` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#0C2340` / `#B45309` / `#64748B` · `-18.0 dB` micro-SFX |
| `07` | `VOX_TACTICAL_MAP_ROUTE` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#0C2340` / `#B45309` / `#64748B` · `-18.0 dB` micro-SFX |
| `08` | `DUAL_SPEC_COMPARISON_BARS` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#0C2340` / `#B45309` / `#64748B` · `-18.0 dB` micro-SFX |
| `09` | `SHOCK_VERDICT_RUBBER_STAMP` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#0C2340` / `#B45309` / `#64748B` · `-18.0 dB` micro-SFX |
| `10` | `SAFE_ZONE_PILL_HUD` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#0C2340` / `#B45309` / `#64748B` · `-18.0 dB` micro-SFX |

---

## 6. GOOGLE FLOW FLAW -> 7-GATE CODE-RESCUE & TAIL-TRIM MATRIX

| Forensic Gate | Likely Flow AI Failure Point | Detection Trigger (`clip_flaw_inspector.py`) | Autonomous Rescue Action | Assigned `v10.1` Template |
| :--- | :--- | :--- | :--- | :--- |
| `G1_MECHANICS_ANATOMY_CHAOS` | Google Flow morphs internal gears, hull bulkheads, pressure valves, or anatomical/scientific cross-sections | High edge-chaos instability + technical process keywords in narration | RESCUE_WITH_CODE -> full-screen 1080p deterministic CODE_XRAY_CROSS_SECTION in locked 2+1 brand hexes | `CODE_XRAY_CROSS_SECTION` |
| `G2_BAKED_GIBBERISH_TEXT_OR_4GRID` | AI-hallucinated pseudo-text, fake HUD numbers, film-counter border leaks, or 2x2 split-grid output | OCR gibberish token detected OR border bar / quadrant seam symmetry > threshold | Strip border leaks via 1.04x edge-rescue crop, or replace baked text card with spell-checked HTML/SVG overlay | `BG_FAMOUS_ARCHIVE_PARALLAX` |
| `G3_FLOW_LOW_PRIORITY_TAIL_COLLAPSE` | Final 1.0s-1.3s of 8s Flow clip suffers frame melt, subject warp, or white-dot salt-and-pepper noise spike | Tail-second inter-frame warp or salt-pepper impulse spike > 1.8x clip baseline | TAIL_TRIM_2CUT: trim -1.0s off tail and split remaining clean 6.7-7.0s into Cut A (1.00x) + Cut B (1.26x punch-in) | `SMART_1CLIP_2CUT_PUNCHIN` |
| `G4_CONSECUTIVE_PHASH_MONOTONY` | 2+ adjacent AI clips share near-identical framing/pHash, stalling viewer retention | Hamming distance(pHash_i, pHash_i+1) <= 8 | ENHANCE_WITH_OVERLAY: inject spotlight ring focus or blurred archival parallax card to break visual repetition | `BG_SPOTLIGHT_RING_FOCUS` |
| `G6_NARRATIVE_PROCESS_MISMATCH` | VO explains geographic route, depth/elevation metric, timeline jump, or decay curve over a static generic wide shot | Transcript contains coordinates/depth/era/percentage proof beat while clip motion < threshold | Composite synchronized tactical map, depth/tier ladder, or timeline scrubber within 25%-35% MG budget | `VOX_TACTICAL_MAP_ROUTE` |

---

## 7. AUDIO MIX, SILENCE TIGHTENING & MICRO-SFX SYNC PROFILE

- **Narrator WPM (Blueprint prior / Voice Slot Target):** **`138 WPM`** (`138 WPM` blueprint target · `EL_VOICE_03_FLEET_GRAVEL_DOC` · source `blueprint_target_fallback`)
- **Dead-Air Silence Tightening (`faceless` lock):** Trim every VO silence gap **`> 0.45s`** (no reference audio decoded; threshold is the Faceless lock)
- **Sidechain Music Ducking (`deep_naval_brass_drone`):** **`-20.0 dB`** (blueprint prior, not measured) (locked target window: **`-18.0 to -22.0 dB`**, default `-20.0 dB` smooth sidechain release)
- **Micro-SFX Density:** **`6.0 hits/min`** (blueprint prior) (`-18.0 dB` gain-staged paper rustle, soft UI tick, sonar ping, or whip whoosh synced to template keyframes)
- **Broadcast Loudness Master:** **`-14.0 LUFS`** integrated / **`-1.0 dBTP`** true peak (no reference audio).

---

## 8. ANTI-SLOP CONSTITUTION & SAFE-ZONE LOCK

1. **Strict Broadcast Safe Zone:** Every badge, HUD pill, chart legend, and lower-third card MUST stay inside `top >= 44px; right >= 56px; bottom >= 72px; left >= 56px; white-space: nowrap;` (`x: 56..1864`, `y: 44..1008` verified via Playwright `getBoundingClientRect()`).
2. **Pre-Render Python Spell-Check Gate:** Zero typos, zero leaked internal prompt meta-words (`POST-EDIT`, `TELEMETRY`, `OVERLAY`, `EDIT-ONLY`, `AST_`), and zero AI-baked text allowed.
3. **Channel Signature Upgrade Deltas (`v9.0 -> v10.1`):**
- Killed legacy 12-sheet cap -> 26+ assets with hero_exterior_cooldown:3 & 4-palette rotation
- Every 4th shot delivers custom HTML/SVG engineering graphic or nautical chart
- 100% distinct voice, palette & map theme from CH_012 Iron Chronicle 3D

---

## LEARNED EPISODE REFINEMENTS (Auto-Updated Day-by-Day)

- `[2026-12-27] [BASELINE_FORENSICS_v10.1]` Calibrated `CH_003` (`forgotten_fleet`) — basis `blueprint_calibrated_plus_reference_keyframes` (`0.0s` of video analyzed): Hook ASL `3.0s`, Body ASL `4.2s`, MG quota `34.0%`, shadow floor `32.4`, tail-trim `-1.0s`, and locked 2+1 palette `#0C2340` / `#B45309` / `#64748B`.
