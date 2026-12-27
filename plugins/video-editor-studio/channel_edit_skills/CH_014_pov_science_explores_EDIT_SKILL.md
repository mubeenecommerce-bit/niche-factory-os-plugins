# CH_014 · POV Science Explores — Autonomous Motion & Human Craft Edit Skill (`v10.1`)

> **CRITICAL WORKFLOW ISOLATION LOCK:** `workflow_type: "faceless"`
> - **Channel ID / Slug:** `CH_014` / `pov_science_explores`
> - **Linked Visual DNA Pack(s):** `AST_013`
> - **Reference Benchmark Studied:** `@RaphExplores` (`local_mp4`, `165.0s` real timeline analyzed)
> - **Persona & Exclusive Voice Slot:** Alex the Test-Subject (curious recurring slate-blue-tee explorer + calm lab observer) (`EL_VOICE_14_SCIENCE_ENERGETIC_CLEAR`)
> - **Zero Cross-Contamination Law:** Strictly isolated `FACELESS` pipeline — NEVER mixes with Slow English (`0.15s` family lip-sync channels) and NEVER leaks sister-channel voice slots or palettes.

---

## 1. BRAND PALETTE (2+1 ANTI-SLOP HEX LOCK) & TYPOGRAPHY

| Token | Locked Hex | Editorial Role | Anti-Slop Enforcement |
| :--- | :--- | :--- | :--- |
| **`--primary`** | `#071726` | Deep structural background / scrim / HUD slate | Zero `#000000` dead solid black walls; lifted matte floor |
| **`--secondary`** | `#22D3EE` | Primary warm/thematic callout rail, chart line & badge border | Inherited automatically by `motion_renderer_v10.py` |
| **`--accent`** | `#FB7185` | High-salience focal highlight / fault vector / active stat | Strictly **2 Primary + 1 Accent** — ZERO rainbow math slop! |

- **Heading Typography (`--font-heading`):** `Outfit` (crisp tracking, zero cartoon bounce, `cubic-bezier(0.16, 1, 0.3, 1)` cinema easing)
- **Body & Telemetry Typography (`--font-body`):** `Fira Code` (`tabular-nums` for counters, timestamps, and rulers)
- **Measured Reference Pixel Hexes (Raw Video Sampling):** `#5E7FAD, #2B283B, #C7BCC1`
- **Baked AI Text Quota:** **`0%` HARD BAN** — 100% of dates, titles, rankings, labels, and captions are rendered in post via spell-checked `v10.1` HTML/SVG templates.

---

## 2. MEASURED REFERENCE PACING & CADENCE (HOOK vs BODY ASL)

| Metric | Measured Reference Value | Blueprint Target Lock | Production Assembler Rule (`master_assembler_v10.py`) |
| :--- | :--- | :--- | :--- |
| **Hook ASL (`0:00–0:30`)** | **`2.52s`** | `2.2s` | Rapid visual proof in opening 30s (`12` shots measured; Hook/Body ratio `1.42`) |
| **Body ASL (`0:30+`)** | **`1.77s`** | `2.8s` | Word-timestamp synced cuts; never blind-cut mid-clause |
| **Cuts Per Minute** | **`32.0 cuts/min`** | `33.9–23.8 cuts/min` | Rhythm std `1.06s` (CV `0.56`) — organic human cadence, not robotic metronome |
| **Shot Range (`Min`..`Max`)** | `0.5s` .. `6.38s` | Max clip `4.8s` | Median hold `1.88s`; Eye-Lead Cut `0.10s` before key noun impact |
| **1-Clip-2-Cut + Tail-Trim** | `1.1%` punch-ins (`1.2x`) | `-1.2s` Flow tail trim | ENABLED (`1.00x` Wide -> `1.28x` Punch-In after `-1.2s` tail trim) |

---

## 3. REAL NON-AI HUMAN EDITING CRAFT BREAKDOWN (FRAME-BY-FRAME FORENSICS)

Measured directly across `182+` high-resolution reference frames & dense optical-flow vectors (`ref_motion_forensics.py`):

| Human Editing Craft Technique | Measured Frequency | How Our v10.1 Engine Replicates It |
| :--- | :--- | :--- |
| **Blurred Archival Backdrop + Sharp Focal Card** | **`49.1%`** of shots | `BG_FAMOUS_ARCHIVE_PARALLAX` (Gaussian-blurred slow zoom-out plate + crisp drop-shadowed foreground evidence/photo card) |
| **Dark Radial Vignette + Spotlight Ring Focus** | **`15.8%`** of shots | `BG_SPOTLIGHT_RING_FOCUS` (darkened periphery + animated circular/focal callout ring isolating key detail) |
| **Camera Micro-Zooms (Slow Ken Burns Push/Pull)** | **`65.3%`** of shots | Continuous `1.00x -> 1.06x` affine scale drift on static/slow AI plates so zero frames ever feel frozen |
| **1-Clip-2-Cut Axial Punch-In (`1.24x–1.28x`)** | **`1.1%`** (`1.2x` avg) | `SMART_1CLIP_2CUT_PUNCHIN` synced to narrator emphasis words without spending extra AI generation credits |
| **Subtle Handheld Documentary Drift** | **`62.7%`** of shots | `SUBTLE_HANDHELD_DOC_DRIFT` low-frequency organic camera sway (`0.5–2.5 px/frame`) |
| **Whip-Pan / Speed-Ramp & Flash/Rewind Stings** | **`45.0%`** whips · **`8`** stings | `96.6%` crisp hard cuts / `3.4%` dissolves + paired `-18 dB` whoosh/sting SFX |

### Forensic Director Takeaways (Beyond Raw AI Visuals)
- Hook pacing (2.52s ASL in 0:00-0:30) vs Body pacing (1.77s ASL in 0:30+) delivers 32.0 cuts/min with CV=0.56 organic rhythm variance.
- Real camera & compositing craft: 65.3% of shots carry active micro-zoom/Ken Burns motion, 62.7% carry subtle documentary drift, and 1.1% use axial punch-ins (~1.2x).
- Layered non-AI visual depth: 49.1% blurred archival backdrop cards, 15.8% radial vignette/spotlight ring focus, and 10.3% dark-slate technical/map beats.
- Filmic luma discipline: 5th-percentile shadow floor at 48.4/255 (zero crushed dead black), 0.6% organic grain texture, and 0.151 corner vignette falloff.

---

## 4. COLOR, LUMA, SHADOW-LIFT & 35MM POLISH TELEMETRY

- **Channel LUT & Atmospheric Mask:** `pov_science_explores_filmic_v51` + `soft_paper_texture_and_subtle_dust_motes`
- **Measured Average Luma (`0–255`):** `121.2` (95th-percentile highlight ceiling: `192.8`, contrast spread: `144.4`)
- **Measured 5th-Percentile Shadow Floor:** `48.4` -> **Enforced Minimum Shadow Lift:** `>= 18` (prevents crushed `#000` muddy AI blacks)
- **Measured Saturation & Multiplier:** `123.1/255` (`1.25x` measured vs `0.94x` filmic grade lock)
- **Organic 35mm Film Grain & Vignette:** `0.6%` high-frequency grain measured (`1.5%` applied in final FFmpeg pass) · Corner vignette `0.151`
- **Edge-Safety / White-Dot Rescue Crop:** `1.03x` overscan crop stripping left/right edge border artifacts & Flow corner watermarks/glitches.

---

## 5. ASSIGNED `v10.1` BROADCAST MOTION TEMPLATES (`25%–35%` EDITORIAL RESTRAINT)

> [!NOTE]
> Spotlight/vignette % counts every centre-bright frame (radial luma test), so it is an upper bound. On hand-inked 2D line art the stroke-based text/HUD detector over-triggers, so text_or_caption_presence_pct and estimated_motion_graphics_pct are upper bounds, not true graphic share.

- **Measured Reference Graphic Presence:** `95.0%` text/HUD presence (`10.3%` dark-slate technical/map frames, `13.9%` document/polaroid cards, dominant zone: `center_kinetic_quote_or_card`)
- **Locked `v10.1` Motion-Graphics Target:** **`34.0%`** (strictly inside the **`25.0%–35.0%` Editorial Restraint Band** — high authority, zero sensory fatigue!)

| # | `v10.1` Template ID | Render Mode | Palette & Audio Binding |
| :--- | :--- | :--- | :--- |
| `01` | `CODE_BIO_ANATOMY_PULSE` | Full-Screen Code-Rescue (`1920x1080`) | Locked `#071726` / `#22D3EE` / `#FB7185` · `-18.0 dB` micro-SFX |
| `02` | `CODE_PRESSURE_STRESS_SIM` | Full-Screen Code-Rescue (`1920x1080`) | Locked `#071726` / `#22D3EE` / `#FB7185` · `-18.0 dB` micro-SFX |
| `03` | `CODE_XRAY_CROSS_SECTION` | Full-Screen Code-Rescue (`1920x1080`) | Locked `#071726` / `#22D3EE` / `#FB7185` · `-18.0 dB` micro-SFX |
| `04` | `BG_SPOTLIGHT_RING_FOCUS` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#071726` / `#22D3EE` / `#FB7185` · `-18.0 dB` micro-SFX |
| `05` | `HIGHLIGHTED_RESEARCH_PDF` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#071726` / `#22D3EE` / `#FB7185` · `-18.0 dB` micro-SFX |
| `06` | `COUNTDOWN_PROBABILITY_GAUGE` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#071726` / `#22D3EE` / `#FB7185` · `-18.0 dB` micro-SFX |
| `07` | `SPLIT_SCREEN_A_VS_B` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#071726` / `#22D3EE` / `#FB7185` · `-18.0 dB` micro-SFX |
| `08` | `CRISP_SVG_COMIC_BUBBLE` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#071726` / `#22D3EE` / `#FB7185` · `-18.0 dB` micro-SFX |
| `09` | `ANIMATED_CALLOUT_ARROW` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#071726` / `#22D3EE` / `#FB7185` · `-18.0 dB` micro-SFX |
| `10` | `SMART_1CLIP_2CUT_PUNCHIN` | Camera / Transition Rig | Locked `#071726` / `#22D3EE` / `#FB7185` · `-18.0 dB` micro-SFX |
| `11` | `SAFE_ZONE_PILL_HUD` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#071726` / `#22D3EE` / `#FB7185` · `-18.0 dB` micro-SFX |

---

## 6. GOOGLE FLOW FLAW -> 7-GATE CODE-RESCUE & TAIL-TRIM MATRIX

| Forensic Gate | Likely Flow AI Failure Point | Detection Trigger (`clip_flaw_inspector.py`) | Autonomous Rescue Action | Assigned `v10.1` Template |
| :--- | :--- | :--- | :--- | :--- |
| `G1_ANATOMY_OR_3D_CGI_DRIFT` | Flow drifts from flat 2D charcoal-ink cartoon into glossy 3D CGI organs, wristwatch renders, or deformed hands | Specular 3D shading gradient OR anatomical morph chaos detected on simple_2d channel | RESCUE_WITH_CODE -> #071726 glowing #22D3EE cyan & #FB7185 coral vector CODE_BIO_ANATOMY_PULSE diagram | `CODE_BIO_ANATOMY_PULSE` |
| `G5_PURE_WHITE_DIAL_BLOWOUT` | Alarm clock face, lab coat, or paper page exceeds 8.0% pure #FFFFFF pixels (v65 OUR_02 9.38% blowout risk) | Blown white pixel ratio (>248 luma) > 8.0% | Clamp highlights to matte oatmeal-cream #E8E2D5 or rescue with peer-reviewed HIGHLIGHTED_RESEARCH_PDF citation card | `HIGHLIGHTED_RESEARCH_PDF` |
| `G6_PHYSIOLOGY_PRESSURE_THOUGHT_EXPERIMENT` | 2nd-person VO explains cellular ATP overload, neural firing speed, or G-force pressure over static Alex pose | Biological/physics mechanism clause paired with static character frame | RESCUE_WITH_CODE -> animated CODE_PRESSURE_STRESS_SIM or Normal-vs-Anomaly SPLIT_SCREEN_A_VS_B | `CODE_PRESSURE_STRESS_SIM` |
| `G3_FLOW_LOW_PRIORITY_TAIL_COLLAPSE` | 2D charcoal ink outlines boil orbaked clock numbers appear in final 1.2s | Tail-second contour jitter > 1.8x baseline | TAIL_TRIM_2CUT: trim -1.2s tail + split into Cut A (1.00x) + Cut B (1.28x punch-in) with 0.16s X-ray zoom wipe | `SMART_1CLIP_2CUT_PUNCHIN` |

---

## 7. AUDIO MIX, SILENCE TIGHTENING & MICRO-SFX SYNC PROFILE

- **Narrator WPM (Measured / Voice Slot Target):** **`119 WPM`** measured (`158 WPM` blueprint target · `EL_VOICE_14_SCIENCE_ENERGETIC_CLEAR`)
- **Dead-Air Silence Tightening (`faceless` lock):** Trim every VO silence gap **`> 0.45s`** (`57` raw gaps `>0.45s` detected; median natural breath pause `0.2s` preserved)
- **Sidechain Music Ducking (`crisp_scientific_synth_beat`):** **`-18.9 dB`** measured under active speech (locked target window: **`-18.0 to -22.0 dB`**, default `-20.0 dB` smooth sidechain release)
- **Micro-SFX Density:** **`22.0 hits/min`** measured (`-18.0 dB` gain-staged paper rustle, soft UI tick, sonar ping, or whip whoosh synced to template keyframes)
- **Broadcast Loudness Master:** **`-14.0 LUFS`** integrated / **`-1.0 dBTP`** true peak (measured raw reference: `-18.7 LUFS`, peak `-1.6 dBFS`).

---

## 8. ANTI-SLOP CONSTITUTION & SAFE-ZONE LOCK

1. **Strict Broadcast Safe Zone:** Every badge, HUD pill, chart legend, and lower-third card MUST stay inside `top >= 44px; right >= 56px; bottom >= 72px; left >= 56px; white-space: nowrap;` (`x: 56..1864`, `y: 44..1008` verified via Playwright `getBoundingClientRect()`).
2. **Pre-Render Python Spell-Check Gate:** Zero typos, zero leaked internal prompt meta-words (`POST-EDIT`, `TELEMETRY`, `OVERLAY`, `EDIT-ONLY`, `AST_`), and zero AI-baked text allowed.
3. **Channel Signature Upgrade Deltas (`v9.0 -> v10.1`):**
- Dedicated dark-slate #07131d cyan/amber x-ray femur/organ plates (Flow SC_928 10/10!)
- Recurring test-subject + blank-gauge pressure chamber continuity
- Peer-reviewed source beats every 60s + audience prediction close

---

## 9. VISUAL DNA ENGINE -> EDIT TREATMENT MAP (`AST_013`)

- **Medium / Style Lock:** `simple_2d` cartoon science — uniform charcoal ink outlines, flat matte-cel, `#071726` cyan/coral 2D X-ray plates, matte-cream `#E8E2D5` props (NO 3D, NO CGI, NO pure-white dials)
- **Visual DNA Source:** `D:\Visual_DNA_Forge\channels\CH_V14_pov_science_explores` (`02_prompt_systems` verified on disk)
- **Rule:** the assembler reads each clip's `SYS_xx` engine tag from the scene breakdown and applies the matching grade + template below. Never grade two engines identically back-to-back.

| Visual DNA Engine | Edit Role | Grade / Camera Treatment | Preferred `v10.1` Template |
| :--- | :--- | :--- | :--- |
| `SYS_01_MATTE_CEL_DAYLIGHT_POV` | Everyday 2nd-person POV beats | sat 0.94 · gamma 1.00 · luma 105-130 | SMART_1CLIP_2CUT_PUNCHIN + CRISP_SVG_COMIC_BUBBLE |
| `SYS_02_INDIGO_TWILIGHT_COSMIC_2D` | Anomaly / superpower escalation | lift >= 18 · vignette 0.18 | `BG_SPOTLIGHT_RING_FOCUS` |
| `SYS_03_DARK_NAVY_CYAN_XRAY_2D` | Body/physics mechanism | native #071726 | CODE_BIO_ANATOMY_PULSE / CODE_XRAY_CROSS_SECTION |
| `SYS_04_MATTE_CREAM_PROP_MACRO` | Clock/flask/notebook props | highlight clamp -> #E8E2D5 (blowout < 8%) | `COUNTDOWN_PROBABILITY_GAUGE` |
| `SYS_05_STORYBOOK_COMPARISON_PLATE` | Normal vs anomaly comparisons | native | SPLIT_SCREEN_A_VS_B + HIGHLIGHTED_RESEARCH_PDF |

---

## 10. MEASURED-vs-BLUEPRINT CALIBRATION VERDICT (`CH_014`)

| Dimension | Measured Reference | `v10.1` Production Lock | Delta / Decision |
| :--- | :--- | :--- | :--- |
| Hook ASL (`0:00-0:30`) | `2.52s` (12 shots) | `2.2s` | `-13%` — competitor hook is NOT faster than body — our cold open beats it with a hard 0:00-0:30 acceleration |
| Body ASL (`0:30+`) | `1.77s` (76 shots) | `2.8s` | `+58%` — word-synced, never blind-cut mid-clause |
| Cuts / min | `32.0` | `21.4` body · `27.3` hook | Organic CV `0.56` preserved (no metronome cutting) |
| Motion-graphics share | `65.0%` est. | `34.0%` | Locked inside `25%-35%` editorial restraint band |
| Shadow floor (P05 luma) | `48.4` | `>= 18` | competitor shadow floor 48.4 already clears >= 18; keep lift, do not crush |
| Highlight ceiling (P95 luma) | `192.8` | clamp `<= 228` | within broadcast range |
| Saturation | `123.1/255` | `0.94x` grade | AST palette fidelity over raw competitor saturation |
| Film grain | `0.6%` | `1.5%` | Uniform organic grain masks Flow seams |
| VO pace | `119 WPM` (acoustic_syllable_envelope) | `158 WPM` | Silence > `0.45s` trimmed; breaths kept |
| Music duck / loudness | `-18.9 dB` / `-14.2 LUFS` (EBU R128, LRA 4.9 LU, TP -1.5 dBTP) | `-20.0 dB` / `-14.0 LUFS`, `-1.0 dBTP` | Sidechain duck + loudnorm 2-pass |
| Detector ceilings | sfx_hits_per_min=22.0 is the detector ceiling (read as >= 22/min dense SFX/music transients); whip_pan_pct=45.0 is the detector ceiling (read as >= 45% fast-motion transitions); integrated_lufs_est is an RMS proxy; use integrated_lufs_ebur128 (true EBU R128) for loudness decisions | — | Interpret capped values as lower bounds |

---

## 11. SIGNATURE CODE-RESCUE & OVERLAY RECIPES (ready for `motion_renderer_v10.py` / `window.loadTemplate(spec)`)

All payloads inherit ONLY the locked 2+1 palette (`#071726` / `#22D3EE` / `#FB7185`), cinema easing `cubic-bezier(0.16, 1, 0.3, 1)`, safe zone `x 56..1864 / y 44..1008`, and pass the pre-render spell-check gate (no `POST-EDIT` / `TELEMETRY` / `OVERLAY` / `EDIT-ONLY` words on screen).

**Anatomy Signal Pulse** (`CODE_BIO_ANATOMY_PULSE`)

```json
{
  "template_id": "CODE_BIO_ANATOMY_PULSE",
  "channel_id": "CH_014",
  "palette": {
    "primary": "#071726",
    "secondary": "#22D3EE",
    "accent": "#FB7185"
  },
  "typography": {
    "font_heading": "Outfit",
    "font_body": "Fira Code"
  },
  "payload": {
    "system": "cardiovascular",
    "pulse_bpm": 148,
    "primary": "#22D3EE",
    "alert": "#FB7185",
    "bg": "#071726"
  },
  "sfx_cue": {
    "gain_db": -18.0
  }
}
```

**G-Force Pressure Sim** (`CODE_PRESSURE_STRESS_SIM`)

```json
{
  "template_id": "CODE_PRESSURE_STRESS_SIM",
  "channel_id": "CH_014",
  "palette": {
    "primary": "#071726",
    "secondary": "#22D3EE",
    "accent": "#FB7185"
  },
  "typography": {
    "font_heading": "Outfit",
    "font_body": "Fira Code"
  },
  "payload": {
    "gauge_label": "BLOOD PRESSURE LOAD",
    "load_from": 0.35,
    "load_to": 0.94,
    "unit": "G"
  },
  "sfx_cue": {
    "gain_db": -18.0
  }
}
```

**Peer-Reviewed Source Card** (`HIGHLIGHTED_RESEARCH_PDF`)

```json
{
  "template_id": "HIGHLIGHTED_RESEARCH_PDF",
  "channel_id": "CH_014",
  "palette": {
    "primary": "#071726",
    "secondary": "#22D3EE",
    "accent": "#FB7185"
  },
  "typography": {
    "font_heading": "Outfit",
    "font_body": "Fira Code"
  },
  "payload": {
    "journal": "Journal of Applied Physiology",
    "year": 2019,
    "highlight": "sustained 9 G exposure"
  },
  "sfx_cue": {
    "gain_db": -18.0
  }
}
```

**Normal vs Superhuman Split** (`SPLIT_SCREEN_A_VS_B`)

```json
{
  "template_id": "SPLIT_SCREEN_A_VS_B",
  "channel_id": "CH_014",
  "palette": {
    "primary": "#071726",
    "secondary": "#22D3EE",
    "accent": "#FB7185"
  },
  "typography": {
    "font_heading": "Outfit",
    "font_body": "Fira Code"
  },
  "payload": {
    "a_label": "NORMAL HUMAN",
    "b_label": "YOU, TODAY",
    "divider_color": "#22D3EE"
  },
  "sfx_cue": {
    "gain_db": -18.0
  }
}
```

---

## 12. WORKFLOW ISOLATION & PRE-RENDER QA CHECKLIST (`CH_014`)

- [ ] `workflow_type == "faceless"` on job, batch row (`batch_edit_queue.py`) and `EDIT_DIRECTOR_PLAN.json` — Slow English presets, `0.15s` dialogue buffer and family lip-sync rules are NEVER loaded for this channel.
- [ ] `clip_flaw_inspector.py --workflow faceless` run on all `SC_001..SC_N`; every `RESCUE_WITH_CODE` maps to a template in section 6 / 11.
- [ ] Tail trim `-1.2s` + `1.03x` edge crop applied before any punch-in.
- [ ] Motion graphics share measured on final timeline is between `25%` and `35%`.
- [ ] Safe-zone bounding boxes pass (`top>=44, right>=56, bottom>=72, left>=56`), zero typos, zero baked AI text.
- [ ] Final master `-14.0 LUFS / -1.0 dBTP`; `verify_final_video.py` clean (no gaps > 1.5s, black >= 0.3s, freeze >= 2.0s).
- [ ] `post_edit_self_learner.py` appended today's bullet below.

---

## LEARNED EPISODE REFINEMENTS (Auto-Updated Day-by-Day)

- `[2026-12-27] [BASELINE_FORENSICS_v10.1]` Calibrated `CH_014` (`pov_science_explores`) from real reference forensics (`165.0s` analyzed): Hook ASL `2.52s`, Body ASL `1.77s`, MG quota `34.0%`, shadow floor `48.4`, tail-trim `-1.2s`, and locked 2+1 palette `#071726` / `#22D3EE` / `#FB7185`.
