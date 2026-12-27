# CH_002 · Born in Lore — Autonomous Motion & Human Craft Edit Skill (`v10.1`)

> **CRITICAL WORKFLOW ISOLATION LOCK:** `workflow_type: "faceless"`
> - **Channel ID / Slug:** `CH_002` / `born_in_lore`
> - **Linked Visual DNA Pack(s):** `AST_004, AST_005`
> - **Reference Benchmark Studied:** `@Borninlore` (`local_mp4_directory`, `495.0s` of real video timeline analyzed, `165` frames)
> - **MEASUREMENT BASIS:** `real_video_frame_by_frame` — honesty ledger:
> - Cut cadence (Hook/Body ASL), camera craft, color/luma/grain, graphics zones and audio were MEASURED from 3 real video file(s) (local_mp4_directory).
> - **Persona & Exclusive Voice Slot:** The Lorekeeper (wry recurring chibi chronicler holding cracked leather field notebook) (`EL_VOICE_02_LORE_WITTY_STORYTELLER`)
> - **Zero Cross-Contamination Law:** Strictly isolated `FACELESS` pipeline — NEVER mixes with Slow English (`0.15s` family lip-sync channels) and NEVER leaks sister-channel voice slots or palettes.

---

## 1. BRAND PALETTE (2+1 ANTI-SLOP HEX LOCK) & TYPOGRAPHY

| Token | Locked Hex | Editorial Role | Anti-Slop Enforcement |
| :--- | :--- | :--- | :--- |
| **`--primary`** | `#7C2D12` | Deep structural background / scrim / HUD slate | Zero `#000000` dead solid black walls; lifted matte floor |
| **`--secondary`** | `#D9A05B` | Primary warm/thematic callout rail, chart line & badge border | Inherited automatically by `motion_renderer_v10.py` |
| **`--accent`** | `#1F2937` | High-salience focal highlight / fault vector / active stat | Strictly **2 Primary + 1 Accent** — ZERO rainbow math slop! |

- **Heading Typography (`--font-heading`):** `Bangers` (crisp tracking, zero cartoon bounce, `cubic-bezier(0.16, 1, 0.3, 1)` cinema easing)
- **Body & Telemetry Typography (`--font-body`):** `Nunito Sans` (`tabular-nums` for counters, timestamps, and rulers)
- **Measured Reference Pixel Hexes (Raw Video Sampling):** `#10100F, #463025, #765B48`
- **Baked AI Text Quota:** **`0%` HARD BAN** — 100% of dates, titles, rankings, labels, and captions are rendered in post via spell-checked `v10.1` HTML/SVG templates.

---

## 2. MEASURED REFERENCE PACING & CADENCE (HOOK vs BODY ASL)

| Metric | Measured Reference Value | Blueprint Target Lock | Production Assembler Rule (`master_assembler_v10.py`) |
| :--- | :--- | :--- | :--- |
| **Hook ASL (`0:00–0:30`)** | **`2.2s`** (measured) | `2.2s` | Rapid visual proof in opening 30s (`43` shots; Hook/Body ratio `0.59`) |
| **Body ASL (`0:30+`)** | **`3.71s`** | `2.8s` | Word-timestamp synced cuts; never blind-cut mid-clause |
| **Cuts Per Minute** | **`19.9 cuts/min`** | `16.2–27.3 cuts/min` | Rhythm std 2.63s (CV 0.75) — organic human cadence, not robotic metronome |
| **Shot Range (`Min`..`Max`)** | 0.5s .. 25.5s | Max clip `3.5s` | Median hold 2.42s; Eye-Lead Cut `0.10s` before key noun impact |
| **1-Clip-2-Cut + Tail-Trim** | `5.8%` punch-ins (`1.21x`) | `-1.2s` Flow tail trim | ENABLED (`1.00x` Wide -> `1.28x` Punch-In after `-1.2s` tail trim) |

---

## 3. NON-AI HUMAN EDITING CRAFT BREAKDOWN (FRAME-BY-FRAME VIDEO FORENSICS)

Measured directly across `165` sampled reference frames and optical-flow vectors (`ref_motion_forensics.py`):

| Human Editing Craft Technique | Measured Frequency | How Our v10.1 Engine Replicates It |
| :--- | :--- | :--- |
| **Blurred Archival Backdrop + Sharp Focal Card** | **`25.1%`** of shots | `BG_FAMOUS_ARCHIVE_PARALLAX` (Gaussian-blurred slow zoom-out plate + crisp drop-shadowed foreground evidence/photo card) |
| **Dark Radial Vignette + Spotlight Ring Focus** | **`43.433%`** of shots | `BG_SPOTLIGHT_RING_FOCUS` (darkened periphery + animated circular/focal callout ring isolating key detail) |
| **Camera Micro-Zooms (Slow Ken Burns Push/Pull)** | **`73.2%`** of shots | Continuous `1.00x -> 1.06x` affine scale drift on static/slow AI plates so zero frames ever feel frozen |
| **1-Clip-2-Cut Axial Punch-In (`1.24x–1.28x`)** | **`5.8%`** (`1.21x` avg) | `SMART_1CLIP_2CUT_PUNCHIN` synced to narrator emphasis words without spending extra AI generation credits |
| **Subtle Handheld Documentary Drift** | **`68.5%`** of shots | `SUBTLE_HANDHELD_DOC_DRIFT` low-frequency organic camera sway (`0.5–2.5 px/frame`) |
| **Whip-Pan / Speed-Ramp & Flash/Rewind Stings** | **`45.0%`** whips · **`8`** stings | `96.4%` crisp hard cuts / `3.6%` dissolves + paired `-18 dB` whoosh/sting SFX |

### Forensic Director Takeaways (Beyond Raw AI Visuals)
- Hook pacing (2.2s ASL in 0:00-0:30) vs Body pacing (3.71s ASL in 0:30+) delivers 19.9 cuts/min with CV=0.75 organic rhythm variance.
- Measured camera & compositing craft: 73.2% of shots carry active micro-zoom/Ken Burns motion, 68.5% carry subtle documentary drift, and 5.8% use axial punch-ins (~1.21x).
- Layered non-AI visual depth: 25.1% blurred archival backdrop cards, 43.433% radial vignette/spotlight ring focus, and 31.7% dark-slate technical/map beats.
- Filmic luma discipline: 5th-percentile shadow floor at 22.1/255 (zero crushed dead black), 0.63% organic grain texture, and 0.317 corner vignette falloff.

---

## 4. COLOR, LUMA, SHADOW-LIFT & 35MM POLISH TELEMETRY

- **Channel LUT & Atmospheric Mask:** `born_in_lore_netflix_v80` + `halftone_vignette`
- **Measured Average Luma (`0–255`):** `67.2` (95th-percentile highlight ceiling: `135.1`, contrast spread: `113.0`)
- **Measured 5th-Percentile Shadow Floor:** `22.1` -> **Enforced Minimum Shadow Lift:** `>= 32` (prevents crushed `#000` muddy AI blacks)
- **Measured Saturation & Multiplier:** `111.0/255` (`1.18x` measured vs `0.92x` filmic grade lock)
- **Organic 35mm Film Grain & Vignette:** `0.63%` high-frequency grain measured (`1.8%` applied in final FFmpeg pass) · Corner vignette `0.317`
- **Edge-Safety / White-Dot Rescue Crop:** `1.03x` overscan crop stripping left/right edge border artifacts & Flow corner watermarks/glitches.

---

## 5. ASSIGNED `v10.1` BROADCAST MOTION TEMPLATES (`25%–35%` EDITORIAL RESTRAINT)

- **Measured Reference Graphic Presence:** `86.1%` text/HUD presence (`31.7%` dark-slate technical/map frames, `7.3%` document/polaroid cards, dominant zone: `center_kinetic_quote_or_card`)
- **Locked `v10.1` Motion-Graphics Target:** **`34.0%`** (strictly inside the **`25.0%–35.0%` Editorial Restraint Band** — high authority, zero sensory fatigue!)

| # | `v10.1` Template ID | Render Mode | Palette & Audio Binding |
| :--- | :--- | :--- | :--- |
| `01` | `BG_SPOTLIGHT_RING_FOCUS` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#7C2D12` / `#D9A05B` / `#1F2937` · `-18.0 dB` micro-SFX |
| `02` | `BG_FAMOUS_ARCHIVE_PARALLAX` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#7C2D12` / `#D9A05B` / `#1F2937` · `-18.0 dB` micro-SFX |
| `03` | `FILM_BURN_OR_VHS_REW_STING` | Camera / Transition Rig | Locked `#7C2D12` / `#D9A05B` / `#1F2937` · `-18.0 dB` micro-SFX |
| `04` | `CRISP_SVG_COMIC_BUBBLE` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#7C2D12` / `#D9A05B` / `#1F2937` · `-18.0 dB` micro-SFX |
| `05` | `CHARACTER_STAT_CARD_SLIDE` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#7C2D12` / `#D9A05B` / `#1F2937` · `-18.0 dB` micro-SFX |
| `06` | `MORAL_CHOICE_VERDICT_METER` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#7C2D12` / `#D9A05B` / `#1F2937` · `-18.0 dB` micro-SFX |
| `07` | `MEMORY_FLASHBACK_FRAME` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#7C2D12` / `#D9A05B` / `#1F2937` · `-18.0 dB` micro-SFX |
| `08` | `TIMELINE_ERA_SCRUBBER` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#7C2D12` / `#D9A05B` / `#1F2937` · `-18.0 dB` micro-SFX |
| `09` | `SMART_1CLIP_2CUT_PUNCHIN` | Camera / Transition Rig | Locked `#7C2D12` / `#D9A05B` / `#1F2937` · `-18.0 dB` micro-SFX |
| `10` | `SAFE_ZONE_PILL_HUD` | Alpha Composite / Documentary HUD (`1920x1080`) | Locked `#7C2D12` / `#D9A05B` / `#1F2937` · `-18.0 dB` micro-SFX |

---

## 6. GOOGLE FLOW FLAW -> 7-GATE CODE-RESCUE & TAIL-TRIM MATRIX

| Forensic Gate | Likely Flow AI Failure Point | Detection Trigger (`clip_flaw_inspector.py`) | Autonomous Rescue Action | Assigned `v10.1` Template |
| :--- | :--- | :--- | :--- | :--- |
| `G1_MECHANICS_ANATOMY_CHAOS` | Google Flow morphs internal gears, hull bulkheads, pressure valves, or anatomical/scientific cross-sections | High edge-chaos instability + technical process keywords in narration | RESCUE_WITH_CODE -> full-screen 1080p deterministic CHARACTER_STAT_CARD_SLIDE in locked 2+1 brand hexes | `CHARACTER_STAT_CARD_SLIDE` |
| `G2_BAKED_GIBBERISH_TEXT_OR_4GRID` | AI-hallucinated pseudo-text, fake HUD numbers, film-counter border leaks, or 2x2 split-grid output | OCR gibberish token detected OR border bar / quadrant seam symmetry > threshold | Strip border leaks via 1.03x edge-rescue crop, or replace baked text card with spell-checked HTML/SVG overlay | `BG_FAMOUS_ARCHIVE_PARALLAX` |
| `G3_FLOW_LOW_PRIORITY_TAIL_COLLAPSE` | Final 1.0s-1.3s of 8s Flow clip suffers frame melt, subject warp, or white-dot salt-and-pepper noise spike | Tail-second inter-frame warp or salt-pepper impulse spike > 1.8x clip baseline | TAIL_TRIM_2CUT: trim -1.2s off tail and split remaining clean 6.7-7.0s into Cut A (1.00x) + Cut B (1.28x punch-in) | `SMART_1CLIP_2CUT_PUNCHIN` |
| `G4_CONSECUTIVE_PHASH_MONOTONY` | 2+ adjacent AI clips share near-identical framing/pHash, stalling viewer retention | Hamming distance(pHash_i, pHash_i+1) <= 8 | ENHANCE_WITH_OVERLAY: inject spotlight ring focus or blurred archival parallax card to break visual repetition | `BG_SPOTLIGHT_RING_FOCUS` |
| `G6_NARRATIVE_PROCESS_MISMATCH` | VO explains geographic route, depth/elevation metric, timeline jump, or decay curve over a static generic wide shot | Transcript contains coordinates/depth/era/percentage proof beat while clip motion < threshold | Composite synchronized tactical map, depth/tier ladder, or timeline scrubber within 25%-35% MG budget | `TIMELINE_ERA_SCRUBBER` |

---

## 7. AUDIO MIX, SILENCE TIGHTENING & MICRO-SFX SYNC PROFILE

- **Narrator WPM (Measured / Voice Slot Target):** **`121 WPM`** (`154 WPM` blueprint target · `EL_VOICE_02_LORE_WITTY_STORYTELLER` · source `acoustic_syllable_envelope`)
- **Dead-Air Silence Tightening (`faceless` lock):** Trim every VO silence gap **`> 0.45s`** (149 raw gaps detected in reference; median breath pause 0.2s preserved)
- **Sidechain Music Ducking (`quirky_plucked_chamber_groove`):** **`-20.5 dB`** measured under active speech (locked target window: **`-18.0 to -22.0 dB`**, default `-20.0 dB` smooth sidechain release)
- **Micro-SFX Density:** **`22.0 hits/min`** measured (`-18.0 dB` gain-staged paper rustle, soft UI tick, sonar ping, or whip whoosh synced to template keyframes)
- **Broadcast Loudness Master:** **`-14.0 LUFS`** integrated / **`-1.0 dBTP`** true peak (raw reference: -18.3 LUFS RMS-proxy, peak -1.7 dBFS).

---

## 8. ANTI-SLOP CONSTITUTION & SAFE-ZONE LOCK

1. **Strict Broadcast Safe Zone:** Every badge, HUD pill, chart legend, and lower-third card MUST stay inside `top >= 44px; right >= 56px; bottom >= 72px; left >= 56px; white-space: nowrap;` (`x: 56..1864`, `y: 44..1008` verified via Playwright `getBoundingClientRect()`).
2. **Pre-Render Python Spell-Check Gate:** Zero typos, zero leaked internal prompt meta-words (`POST-EDIT`, `TELEMETRY`, `OVERLAY`, `EDIT-ONLY`, `AST_`), and zero AI-baked text allowed.
3. **Channel Signature Upgrade Deltas (`v9.0 -> v10.1`):**
- AST_004 + AST_005 Netflix-grade 4-engine rotation (SYS_02 primary 55-60%, shadow luma >= 32)
- 0-12s adult flash-forward hook -> 0.6s BIL_VHS_REWIND_STING replacing slow crib loops
- 6 custom BIL_* zero-credit HTML/SVG templates (0% baked AI text, spell-checked)
- 60+ minimum Anti-IP asset bank (16 chr / 24 loc / 20 prp) + 12 >= 95w core DNA sheets

---

## LEARNED EPISODE REFINEMENTS (Auto-Updated Day-by-Day)

- `[2026-12-27] [BASELINE_FORENSICS_v10.1]` Calibrated `CH_002` (`born_in_lore`) — basis `real_video_frame_by_frame` (`495.0s` of video analyzed): Hook ASL `2.2s`, Body ASL `3.71s`, MG quota `34.0%`, shadow floor `22.1`, tail-trim `-1.2s`, and locked 2+1 palette `#7C2D12` / `#D9A05B` / `#1F2937`.
