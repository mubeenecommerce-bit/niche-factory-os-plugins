# CH_010 · Lost Motors Archive — Autonomous Motion & Human Craft Edit Skill (`v10.1`)

> **CRITICAL WORKFLOW ISOLATION LOCK:** `workflow_type: "faceless"`
> - **Channel ID / Slug:** `CH_010` / `lost_motors_archive`
> - **Linked Visual DNA Pack(s):** `AST_011`
> - **Reference Benchmark Studied:** `@BritainsLostCars1 / @ThisOldCarChannel / @EdsAutoReviews` (`local_mp4`, `165.0s` real timeline analyzed)
> - **Persona & Exclusive Voice Slot:** Arthur Pendelton (Trans-Atlantic Auto Investigator, dry honest-first authority, silhouette max 1/120s) (`EL_VOICE_10_MOTORS_WARM_MIDLANDS`)
> - **Zero Cross-Contamination Law:** Strictly isolated `FACELESS` pipeline — NEVER mixes with Slow English (`0.15s` family lip-sync channels) and NEVER leaks sister-channel voice slots or palettes.

---

## 1. BRAND PALETTE (2+1 ANTI-SLOP HEX LOCK) & TYPOGRAPHY

| Token | Locked Hex | Editorial Role | Anti-Slop Enforcement |
| :--- | :--- | :--- | :--- |
| **`--primary`** | `#1E293B` | Deep structural background / scrim / HUD slate | Zero `#000000` dead solid black walls; lifted matte floor |
| **`--secondary`** | `#D97706` | Primary warm/thematic callout rail, chart line & badge border | Inherited automatically by `motion_renderer_v10.py` |
| **`--accent`** | `#22D3EE` | High-salience focal highlight / fault vector / active stat | Strictly **2 Primary + 1 Accent** — ZERO rainbow math slop! |

- **Heading Typography (`--font-heading`):** `Bebas Neue` (crisp tracking, zero cartoon bounce, `cubic-bezier(0.16, 1, 0.3, 1)` cinema easing)
- **Body & Telemetry Typography (`--font-body`):** `Libre Franklin` (`tabular-nums` for counters, timestamps, and rulers)
- **Measured Reference Pixel Hexes (Raw Video Sampling):** `#58514F, #8C8579, #27201D`
- **Baked AI Text Quota:** **`0%` HARD BAN** — 100% of dates, titles, rankings, labels, and captions are rendered in post via spell-checked `v10.1` HTML/SVG templates.

---

## 2. MEASURED REFERENCE PACING & CADENCE (HOOK vs BODY ASL)

| Metric | Measured Reference Value | Blueprint Target Lock | Production Assembler Rule (`master_assembler_v10.py`) |
| :--- | :--- | :--- | :--- |
| **Hook ASL (`0:00–0:30`)** | **`2.99s`** | `3.0s` | Rapid visual proof in opening 30s (`10` shots measured; Hook/Body ratio `0.86`) |
| **Body ASL (`0:30+`)** | **`3.46s`** | `3.8s` | Word-timestamp synced cuts; never blind-cut mid-clause |
| **Cuts Per Minute** | **`17.8 cuts/min`** | `17.3–20.1 cuts/min` | Rhythm std `2.41s` (CV `0.72`) — organic human cadence, not robotic metronome |
| **Shot Range (`Min`..`Max`)** | `0.5s` .. `6.88s` | Max clip `4.8s` | Median hold `2.0s`; Eye-Lead Cut `0.10s` before key noun impact |
| **1-Clip-2-Cut + Tail-Trim** | `0.0%` punch-ins (`1.25x`) | `-1.3s` Flow tail trim | ENABLED (`1.00x` Wide -> `1.26x` Punch-In after `-1.3s` tail trim) |

---

## 3. REAL NON-AI HUMAN EDITING CRAFT BREAKDOWN (FRAME-BY-FRAME FORENSICS)

Measured directly across `197+` high-resolution reference frames & dense optical-flow vectors (`ref_motion_forensics.py`):

| Human Editing Craft Technique | Measured Frequency | How Our v10.1 Engine Replicates It |
| :--- | :--- | :--- |
| **Blurred Archival Backdrop + Sharp Focal Card** | **`6.7%`** of shots | `BG_FAMOUS_ARCHIVE_PARALLAX` (Gaussian-blurred slow zoom-out plate + crisp drop-shadowed foreground evidence/photo card) |
| **Dark Radial Vignette + Spotlight Ring Focus** | **`0.0%`** of shots | `BG_SPOTLIGHT_RING_FOCUS` (darkened periphery + animated circular/focal callout ring isolating key detail) |
| **Camera Micro-Zooms (Slow Ken Burns Push/Pull)** | **`75.0%`** of shots | Continuous `1.00x -> 1.06x` affine scale drift on static/slow AI plates so zero frames ever feel frozen |
| **1-Clip-2-Cut Axial Punch-In (`1.24x–1.28x`)** | **`0.0%`** (`1.25x` avg) | `SMART_1CLIP_2CUT_PUNCHIN` synced to narrator emphasis words without spending extra AI generation credits |
| **Subtle Handheld Documentary Drift** | **`47.9%`** of shots | `SUBTLE_HANDHELD_DOC_DRIFT` low-frequency organic camera sway (`0.5–2.5 px/frame`) |
| **Whip-Pan / Speed-Ramp & Flash/Rewind Stings** | **`45.0%`** whips · **`0`** stings | `56.2%` crisp hard cuts / `43.8%` dissolves + paired `-18 dB` whoosh/sting SFX |

### Forensic Director Takeaways (Beyond Raw AI Visuals)
- Hook pacing (2.99s ASL in 0:00-0:30) vs Body pacing (3.46s ASL in 0:30+) delivers 17.8 cuts/min with CV=0.72 organic rhythm variance.
- Real camera & compositing craft: 75.0% of shots carry active micro-zoom/Ken Burns motion, 47.9% carry subtle documentary drift, and 0.0% use axial punch-ins (~1.25x).
- Layered non-AI visual depth: 6.7% blurred archival backdrop cards, 0.0% radial vignette/spotlight ring focus, and 0.0% dark-slate technical/map beats.
- Filmic luma discipline: 5th-percentile shadow floor at 22.0/255 (zero crushed dead black), 1.19% organic grain texture, and 0.018 corner vignette falloff.

---

## 4. COLOR, LUMA, SHADOW-LIFT & 35MM POLISH TELEMETRY

- **Channel LUT & Atmospheric Mask:** `lost_motors_v70_transatlantic_forensic` + `overcast_drizzle_dust_and_kodak_35mm_grain`
- **Measured Average Luma (`0–255`):** `114.8` (95th-percentile highlight ceiling: `216.6`, contrast spread: `194.6`)
- **Measured 5th-Percentile Shadow Floor:** `22.0` -> **Enforced Minimum Shadow Lift:** `>= 22` (prevents crushed `#000` muddy AI blacks)
- **Measured Saturation & Multiplier:** `64.9/255` (`0.71x` measured vs `0.82x` filmic grade lock)
- **Organic 35mm Film Grain & Vignette:** `1.19%` high-frequency grain measured (`2.0%` applied in final FFmpeg pass) · Corner vignette `0.018`
- **Edge-Safety / White-Dot Rescue Crop:** `1.05x` overscan crop stripping left/right edge border artifacts & Flow corner watermarks/glitches.

---

## 5. ASSIGNED `v10.1` BROADCAST MOTION TEMPLATES (`25%–35%` EDITORIAL RESTRAINT)

> [!NOTE]
> Spotlight/vignette % counts every centre-bright frame (radial luma test), so it is an upper bound.

- **Measured Reference Graphic Presence:** `95.0%` text/HUD presence (`0.0%` dark-slate technical/map frames, `22.4%` document/polaroid cards, dominant zone: `lower_third_scrim`)
- **Locked `v10.1` Motion-Graphics Target:** **`34.0%`** (strictly inside the **`25.0%–35.0%` Editorial Restraint Band** — high authority, zero sensory fatigue!)

| # | `v10.1` Template ID | Render Mode | Palette & Audio Binding |
| :--- | :--- | :--- | :--- |
| `01` | `CODE_ENGINE_WORKFLOW_SVG` | Full-Screen Code-Rescue (`1920x1080`) | Locked `#1E293B` / `#D97706` / `#22D3EE` · `-18.0 dB` micro-SFX |
| `02` | `CODE_XRAY_CROSS_SECTION` | Full-Screen Code-Rescue (`1920x1080`) | Locked `#1E293B` / `#D97706` / `#22D3EE` · `-18.0 dB` micro-SFX |
| `03` | `CODE_GEAR_TRANSMISSION_RIG` | Full-Screen Code-Rescue (`1920x1080`) | Locked `#1E293B` / `#D97706` / `#22D3EE` · `-18.0 dB` micro-SFX |
| `04` | `SURVIVOR_DECAY_CURVE` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#1E293B` / `#D97706` / `#22D3EE` · `-18.0 dB` micro-SFX |
| `05` | `ODOMETER_COST_TICKER` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#1E293B` / `#D97706` / `#22D3EE` · `-18.0 dB` micro-SFX |
| `06` | `DUAL_SPEC_COMPARISON_BARS` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#1E293B` / `#D97706` / `#22D3EE` · `-18.0 dB` micro-SFX |
| `07` | `TRANSATLANTIC_EXPORT_ARC` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#1E293B` / `#D97706` / `#22D3EE` · `-18.0 dB` micro-SFX |
| `08` | `BG_FAMOUS_ARCHIVE_PARALLAX` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#1E293B` / `#D97706` / `#22D3EE` · `-18.0 dB` micro-SFX |
| `09` | `BG_SPOTLIGHT_RING_FOCUS` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#1E293B` / `#D97706` / `#22D3EE` · `-18.0 dB` micro-SFX |
| `10` | `ARCHIVAL_POLAROID_SLAM` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#1E293B` / `#D97706` / `#22D3EE` · `-18.0 dB` micro-SFX |
| `11` | `SAFE_ZONE_PILL_HUD` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#1E293B` / `#D97706` / `#22D3EE` · `-18.0 dB` micro-SFX |
| `12` | `FINAL_35MM_POLISH_SHIELD` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#1E293B` / `#D97706` / `#22D3EE` · `-18.0 dB` micro-SFX |

---

## 6. GOOGLE FLOW FLAW -> 7-GATE CODE-RESCUE & TAIL-TRIM MATRIX

| Forensic Gate | Likely Flow AI Failure Point | Detection Trigger (`clip_flaw_inspector.py`) | Autonomous Rescue Action | Assigned `v10.1` Template |
| :--- | :--- | :--- | :--- | :--- |
| `G1_MECHANICS_ENGINE_GEAR_MORPH` | Google Flow melts camshaft lobes, timing chains, valves, pistons, or RHD walnut gauge binnacles | High edge-chaos instability + mechanical/engine keywords in narration | RESCUE_WITH_CODE -> full-screen 1080p deterministic CODE_ENGINE_WORKFLOW_SVG or CODE_GEAR_TRANSMISSION_RIG in #07131D slate | `CODE_ENGINE_WORKFLOW_SVG` |
| `G6_FATAL_FLAW_INTERNAL_AUTOPSY` | Script explains head-gasket thermal cracking, coolant starvation, or sub-frame corrosion over static exterior car B-roll | Engineering failure mechanism clause paired with static exterior clip | RESCUE_WITH_CODE -> #07131D blueprint cutaway with pulsing #D97706/#22D3EE fault vector + sonar ping (-18 dB) | `CODE_XRAY_CROSS_SECTION` |
| `G4_PARKED_ALLEY_MONOTONY_STREAK` | 2+ consecutive overcast wet-street 3/4 car walkaround shots | Hamming distance(pHash_i, pHash_i+1) <= 8 | ENHANCE_WITH_OVERLAY -> DVLA/DOT registered survivor decay curve or blurred workshop archive parallax card | `SURVIVOR_DECAY_CURVE` |
| `G2_DEBADGED_GRILLE_OR_PLATE_HALLUCINATION` | AI hallucinates garbled bumper license plate characters or crooked grille badges | OCR gibberish token detected on bumper/hood region | Apply 1.05x rescue crop + BG_SPOTLIGHT_RING_FOCUS isolating clean mechanical assembly or archival polaroid slam | `ARCHIVAL_POLAROID_SLAM` |
| `G3_FLOW_LOW_PRIORITY_TAIL_COLLAPSE` | Final 1.3s suffers rain-bead white-dot shimmer or wheel-arch warp | Tail-second salt-pepper noise > 1.8x baseline | TAIL_TRIM_2CUT: trim -1.3s tail + split into Cut A (1.00x) + Cut B (1.26x punch-in) + 2.0% Kodak 35mm grain | `SMART_1CLIP_2CUT_PUNCHIN` |

---

## 7. AUDIO MIX, SILENCE TIGHTENING & MICRO-SFX SYNC PROFILE

- **Narrator WPM (Measured / Voice Slot Target):** **`125 WPM`** measured (`145 WPM` blueprint target · `EL_VOICE_10_MOTORS_WARM_MIDLANDS`)
- **Dead-Air Silence Tightening (`faceless` lock):** Trim every VO silence gap **`> 0.45s`** (`23` raw gaps `>0.45s` detected; median natural breath pause `0.12s` preserved)
- **Sidechain Music Ducking (`nostalgic_uk_strings_guitar`):** **`-17.6 dB`** measured under active speech (locked target window: **`-18.0 to -22.0 dB`**, default `-20.0 dB` smooth sidechain release)
- **Micro-SFX Density:** **`22.0 hits/min`** measured (`-18.0 dB` gain-staged paper rustle, soft UI tick, sonar ping, or whip whoosh synced to template keyframes)
- **Broadcast Loudness Master:** **`-14.0 LUFS`** integrated / **`-1.0 dBTP`** true peak (measured raw reference: `-28.0 LUFS`, peak `-9.6 dBFS`).

---

## 8. ANTI-SLOP CONSTITUTION & SAFE-ZONE LOCK

1. **Strict Broadcast Safe Zone:** Every badge, HUD pill, chart legend, and lower-third card MUST stay inside `top >= 44px; right >= 56px; bottom >= 72px; left >= 56px; white-space: nowrap;` (`x: 56..1864`, `y: 44..1008` verified via Playwright `getBoundingClientRect()`).
2. **Pre-Render Python Spell-Check Gate:** Zero typos, zero leaked internal prompt meta-words (`POST-EDIT`, `TELEMETRY`, `OVERLAY`, `EDIT-ONLY`, `AST_`), and zero AI-baked text allowed.
3. **Channel Signature Upgrade Deltas (`v9.0 -> v10.1`):**
- 40/30/20/10 split: 40% Flow 35mm mood · 30% LMA_*/v10 MG · 20% `#07131D` code X-ray · 10% tactile hands/blank gauges
- Every P2_FATAL_FLAW_XRAY beat MUST be explained by a deterministic CODE_ENGINE_WORKFLOW_SVG / CODE_XRAY_CROSS_SECTION (never a warped AI engine)
- DVLA/DOT survivor count + 2026 inflation-adjusted repair bill shown on-screen at least twice per episode

---

## 9. VISUAL DNA ENGINE -> EDIT TREATMENT MAP (`AST_011`)

- **Medium / Style Lock:** `photoreal_35mm` — late-1980s/90s Kodak overcast car cinema + tungsten barn autopsy + `#07131D` mechanical X-ray cutaways (debadged grilles, blank plates)
- **Visual DNA Source:** `D:\Visual_DNA_Forge\channels\CH_V12_lost_motors_archive` (`02_prompt_systems` verified on disk)
- **Rule:** the assembler reads each clip's `SYS_xx` engine tag from the scene breakdown and applies the matching grade + template below. Never grade two engines identically back-to-back.

| Visual DNA Engine | Edit Role | Grade / Camera Treatment | Preferred `v10.1` Template |
| :--- | :--- | :--- | :--- |
| `SYS_01_OVERCAST_35MM_STREET_MOORLAND` | Hero walkaround / era establishing | sat 0.82 · contrast 1.06 · gamma 0.96 · grain 2.0% | SUBTLE_HANDHELD_DOC_DRIFT + SAFE_ZONE_PILL_HUD |
| `SYS_02_TUNGSTEN_BARN_WORKSHOP_AUTOPSY` | Barn-find & lift autopsy | lift >= 22 · warm #D97706 bias | `BG_SPOTLIGHT_RING_FOCUS on failed part` |
| `SYS_03_DARK_SLATE_MECHANICAL_XRAY_CUTAWAY` | Fatal-flaw mechanism | no grade — native #07131D | CODE_XRAY_CROSS_SECTION / CODE_ENGINE_WORKFLOW_SVG |
| `SYS_04_GREASY_HANDS_BLANK_GAUGE_MACRO` | Tactile proof beats | crop 1.05x · 1.26x punch-in | SMART_1CLIP_2CUT_PUNCHIN + ODOMETER_COST_TICKER |
| `SYS_05_DARK_SLATE_BLUEPRINT_REGISTRY_PLATE` | Base plate for data/registry | native slate | SURVIVOR_DECAY_CURVE / DUAL_SPEC_COMPARISON_BARS |

---

## 10. MEASURED-vs-BLUEPRINT CALIBRATION VERDICT (`CH_010`)

| Dimension | Measured Reference | `v10.1` Production Lock | Delta / Decision |
| :--- | :--- | :--- | :--- |
| Hook ASL (`0:00-0:30`) | `2.99s` (10 shots) | `3.0s` | `+0%` — competitor already front-loads its hook |
| Body ASL (`0:30+`) | `3.46s` (39 shots) | `3.8s` | `+10%` — word-synced, never blind-cut mid-clause |
| Cuts / min | `17.8` | `15.8` body · `20.0` hook | Organic CV `0.72` preserved (no metronome cutting) |
| Motion-graphics share | `57.8%` est. | `34.0%` | Locked inside `25%-35%` editorial restraint band |
| Shadow floor (P05 luma) | `22.0` | `>= 22` | competitor shadow floor 22.0 already clears >= 22; keep lift, do not crush |
| Highlight ceiling (P95 luma) | `216.6` | clamp `<= 228` | within broadcast range |
| Saturation | `64.9/255` | `0.82x` grade | AST palette fidelity over raw competitor saturation |
| Film grain | `1.19%` | `2.0%` | Uniform organic grain masks Flow seams |
| VO pace | `125 WPM` (acoustic_syllable_envelope) | `145 WPM` | Silence > `0.45s` trimmed; breaths kept |
| Music duck / loudness | `-17.6 dB` / `-27.4 LUFS` (EBU R128, LRA 3.7 LU, TP -9.6 dBTP) | `-20.0 dB` / `-14.0 LUFS`, `-1.0 dBTP` | Sidechain duck + loudnorm 2-pass |
| Detector ceilings | sfx_hits_per_min=22.0 is the detector ceiling (read as >= 22/min dense SFX/music transients); whip_pan_pct=45.0 is the detector ceiling (read as >= 45% fast-motion transitions); integrated_lufs_est is an RMS proxy; use integrated_lufs_ebur128 (true EBU R128) for loudness decisions | — | Interpret capped values as lower bounds |

---

## 11. SIGNATURE CODE-RESCUE & OVERLAY RECIPES (ready for `motion_renderer_v10.py` / `window.loadTemplate(spec)`)

All payloads inherit ONLY the locked 2+1 palette (`#1E293B` / `#D97706` / `#22D3EE`), cinema easing `cubic-bezier(0.16, 1, 0.3, 1)`, safe zone `x 56..1864 / y 44..1008`, and pass the pre-render spell-check gate (no `POST-EDIT` / `TELEMETRY` / `OVERLAY` / `EDIT-ONLY` words on screen).

**4-Stroke Engine Failure Schematic** (`CODE_ENGINE_WORKFLOW_SVG`)

```json
{
  "template_id": "CODE_ENGINE_WORKFLOW_SVG",
  "channel_id": "CH_010",
  "palette": {
    "primary": "#1E293B",
    "secondary": "#D97706",
    "accent": "#22D3EE"
  },
  "typography": {
    "font_heading": "Bebas Neue",
    "font_body": "Libre Franklin"
  },
  "payload": {
    "cycle_rpm_visual": 40,
    "fault_stage": "compression",
    "fault_label": "HEAD GASKET BREACH",
    "callout_side": "right",
    "bg": "#07131D"
  },
  "sfx_cue": {
    "gain_db": -18.0
  }
}
```

**Fatal-Flaw X-Ray Cutaway** (`CODE_XRAY_CROSS_SECTION`)

```json
{
  "template_id": "CODE_XRAY_CROSS_SECTION",
  "channel_id": "CH_010",
  "palette": {
    "primary": "#1E293B",
    "secondary": "#D97706",
    "accent": "#22D3EE"
  },
  "typography": {
    "font_heading": "Bebas Neue",
    "font_body": "Libre Franklin"
  },
  "payload": {
    "subject": "SUBFRAME RUST PATH",
    "fault_vector_color": "#D97706",
    "flow_color": "#22D3EE",
    "pulse_sec": 0.9
  },
  "sfx_cue": {
    "gain_db": -18.0
  }
}
```

**Survivor Decay Curve** (`SURVIVOR_DECAY_CURVE`)

```json
{
  "template_id": "SURVIVOR_DECAY_CURVE",
  "channel_id": "CH_010",
  "palette": {
    "primary": "#1E293B",
    "secondary": "#D97706",
    "accent": "#22D3EE"
  },
  "typography": {
    "font_heading": "Bebas Neue",
    "font_body": "Libre Franklin"
  },
  "payload": {
    "series": [
      [
        1984,
        41200
      ],
      [
        1994,
        9800
      ],
      [
        2004,
        1350
      ],
      [
        2026,
        212
      ]
    ],
    "milestone_label": "212 LEFT ON THE ROAD"
  },
  "sfx_cue": {
    "gain_db": -18.0
  }
}
```

**2026 Repair Bill Ticker** (`ODOMETER_COST_TICKER`)

```json
{
  "template_id": "ODOMETER_COST_TICKER",
  "channel_id": "CH_010",
  "palette": {
    "primary": "#1E293B",
    "secondary": "#D97706",
    "accent": "#22D3EE"
  },
  "typography": {
    "font_heading": "Bebas Neue",
    "font_body": "Libre Franklin"
  },
  "payload": {
    "label": "2026 REPAIR BILL",
    "from_value": 0,
    "to_value": 4850,
    "prefix": "$"
  },
  "sfx_cue": {
    "gain_db": -18.0
  }
}
```

---

## 12. WORKFLOW ISOLATION & PRE-RENDER QA CHECKLIST (`CH_010`)

- [ ] `workflow_type == "faceless"` on job, batch row (`batch_edit_queue.py`) and `EDIT_DIRECTOR_PLAN.json` — Slow English presets, `0.15s` dialogue buffer and family lip-sync rules are NEVER loaded for this channel.
- [ ] `clip_flaw_inspector.py --workflow faceless` run on all `SC_001..SC_N`; every `RESCUE_WITH_CODE` maps to a template in section 6 / 11.
- [ ] Tail trim `-1.3s` + `1.05x` edge crop applied before any punch-in.
- [ ] Motion graphics share measured on final timeline is between `25%` and `35%`.
- [ ] Safe-zone bounding boxes pass (`top>=44, right>=56, bottom>=72, left>=56`), zero typos, zero baked AI text.
- [ ] Final master `-14.0 LUFS / -1.0 dBTP`; `verify_final_video.py` clean (no gaps > 1.5s, black >= 0.3s, freeze >= 2.0s).
- [ ] `post_edit_self_learner.py` appended today's bullet below.

---

## LEARNED EPISODE REFINEMENTS (Auto-Updated Day-by-Day)

- `[2026-12-27] [BASELINE_FORENSICS_v10.1]` Calibrated `CH_010` (`lost_motors_archive`) from real reference forensics (`165.0s` analyzed): Hook ASL `2.99s`, Body ASL `3.46s`, MG quota `34.0%`, shadow floor `22.0`, tail-trim `-1.3s`, and locked 2+1 palette `#1E293B` / `#D97706` / `#22D3EE`.
