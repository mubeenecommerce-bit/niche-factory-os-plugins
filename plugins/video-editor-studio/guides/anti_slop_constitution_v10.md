# HARD ANTI-SLOP AESTHETIC CONSTITUTION (`v10.1`)

**System:** `Video Editor OS v10.1` — Autonomous Motion & Broadcast Finishing Engine  
**Template Vault:** `motion_templates_v10/` (`44` Parameterized Templates across `8` Broadcast Families)  
**Master Renderer:** `motion_templates_v10/v10_master_renderer.html` (`1920x1080 @ 30fps`, Offline Zero-CDN Deterministic Engine)  
**Catalog:** `motion_templates_v10/CATALOG_40_TEMPLATES.json`

---

## 1. PURPOSE & ZERO-TOLERANCE MANDATE

Modern faceless and documentary viewers immediately abandon videos polluted by cheap "AI slop": rainbow neon borders, bouncy cartoon popups, baked-in misspelled AI text, clipped edge badges, dead `#000000` black walls, and generic linear animations.

Every template in `motion_templates_v10/` and every automated edit plan produced by `clip_flaw_inspector.py`, `motion_renderer_v10.py`, and `master_assembler_v10.py` MUST enforce the **8 Hard Anti-Slop Laws** below without exception.

---

## 2. THE 8 HARD ANTI-SLOP LAWS

### LAW 1 — ZERO "RAINBOW MATH CALCULATION SLOP" (`2 Primary + 1 Accent` DNA Lock)
- **Strict 3-Hex Channel Inheritance:** Every rendered template inherits strictly **2 Primary Neutral/Structural tones** (`--primary`, `--secondary` / `--bg-dark`) plus **1 High-Contrast Brand Accent** (`--accent`) directly from the channel's `CHANNEL_IDENTITY.json` or `workspace/visual_dna_index.json` (`AST_001..AST_013`).
- **Banned Visuals:**
  - Multi-stop rainbow gradients (`hue-rotate` loops, RGB gaming borders, 5-color pie charts).
  - Unmotivated neon `#00FF00` / `#FF00FF` cyber-spam on historical, naval, automotive, or literary channels.
  - Floating math equations or random matrix digits used as filler ("math calculation slop").
- **Semantic Alert Exception:** Only a single muted semantic crimson (`#DC2626` / `#991B1B`) is permitted when depicting a verified failure seam, extinction drop, or hazard stamp—never paired with rainbow hues.

### LAW 2 — CINEMA EASING & CRITICALLY DAMPED SPRING PHYSICS ONLY
- **Banned Motion Curves:**
  - `linear` translations or opacity fades (robotic PowerPoint feel).
  - Under-damped bouncy springs ($\zeta < 0.75$) or CSS `cubic-bezier` overshoots (`> 1.08`) that look like mobile game popups.
- **Mandated Broadcast Curves (`core/v10_physics_engine.js`):**
  - **Cinema Entrance (`easeOutCinema`):** `cubic-bezier(0.16, 1, 0.3, 1)` over `0.38s – 0.55s` (high initial velocity, silky asymptotic settle).
  - **Cinema Exit (`easeInCinema`):** `cubic-bezier(0.7, 0, 0.84, 0)` over `0.26s – 0.34s` (clean departure, never lingering half-faded).
  - **Critically Damped Mechanical Spring (`criticallyDampedSpring`):** Analytical $\zeta = 1.0$ solution $1 - (1 + \omega_0 t)e^{-\omega_0 t}$ ($\omega_0 \in [12, 18]$) for mechanical needles, rubber stamps, and odometer drums—snaps with mass and zero cartoon bounce.
  - **Micro-Ambient Hold Drift:** While held on screen, graphics breathe subtly (`1.000 -> 1.022` scale or `2.5px` slow sinusoidal float) so no frame ever looks dead-frozen.

### LAW 3 — `25%–35%` MOTION GRAPHICS EDITORIAL RESTRAINT RULE
- **Timeline Share:** Across any Faceless documentary episode, total motion-graphic & code-rescue coverage MUST remain inside the **`25%–35%` sweet spot**:
  - `< 20%` feels under-edited and leaves raw AI flaws exposed.
  - `> 35%` causes visual fatigue and turns cinema into a cluttered dashboard.
- **Cadence & Spacing:**
  - **Cold Open Hook (`0:00–0:30`):** Minimum `5.0s` start-to-start spacing (high retention velocity).
  - **Main Documentary Body (`0:30+`):** Minimum `8.0s–15.0s` spacing between non-persistent overlays.
  - **Concurrency Cap:** Maximum **2 simultaneous layers** on screen (e.g., 1 top-right `SAFE_ZONE_PILL_HUD` + 1 lower/center focal graphic or subtitle bar).

### LAW 4 — STRICT BROADCAST SAFE ZONE (`top:44px right:56px bottom:72px left:56px nowrap`)
- **Hard Pixel Envelope (`1920x1080` Canvas):**
  - `left >= 56px` (`x >= 56`)
  - `top >= 44px` (`y >= 44`)
  - `right >= 56px` (`x_right <= 1864`)
  - `bottom >= 72px` (`y_bottom <= 1008`) — and non-caption lower cards respect the `140px–180px` caption reserve band whenever burned-in subtitles are active.
- **Zero Badge Wrap / Clipping:** Every corner pill, timestamp, survivor counter, and HUD badge MUST enforce `white-space: nowrap; overflow: hidden; text-overflow: ellipsis;` and stay inside `x <= 1864px`.
- **Automated Bounding-Box Gate:** Full-bleed `1920x1080` background scrims/vignettes carry `data-bleed="true"`, while every foreground card, chart, SVG callout box, and HUD pill carries `data-safe="true"` and passes `window.checkSafeZone()` (`getBoundingClientRect()` audit in Playwright) with **0 pixel violations**.

### LAW 5 — DUAL COMPOSITING MODES & ZERO `#000000` SOLID BLACK WALLS
- **Zero `#000` Dead Walls:** Never cut to a flat `#000000` solid black rectangle behind quotes or diagrams.
  - **`overlay` Mode (Transparent Alpha `rgba(0,0,0,0)`):** Renders pure alpha transparency for FFmpeg VP9 `yuva420p` / ProRes 4444 `yuva444p10le` compositing over moving B-roll, using `35%` radial/linear soft scrims (`rgba(7, 19, 29, 0.35)`) or frosted dark-slate glass (`rgba(15, 23, 42, 0.90)`).
  - **`full_rescue` Mode (Full-Screen `1920x1080` Code-Rescue):** Completely replaces distorted AI mechanics, gibberish text clips, or missing scene slots with a rich `#07131D` / `--bg-dark` architectural slate plate featuring subtle `64px` drafting gridlines, radial ambient depth glow, and `2%` organic grain—never flat black.
  - **`transition` Mode:** Frame-accurate stings (`0.6s–1.4s`) such as `FILM_BURN_OR_VHS_REW_STING` and `SMOOTH_SPEED_RAMP_WHIP` bridging temporal jumps cleanly.

### LAW 6 — STRICT FACELESS vs. SLOW ENGLISH WORKFLOW ISOLATION
- **`faceless` Workflow:** Full access to all `44` broadcast templates, including Family 2 Mechanical/Science Code-Rescue (`CODE_ENGINE_WORKFLOW_SVG`, `CODE_XRAY_CROSS_SECTION`, `CODE_BIO_ANATOMY_PULSE`, etc.), `>0.45s` VO silence tightening, and `25%–35%` motion graphics density.
- **`slow_english` Workflow (100% Isolated):** Family character channels (Tony Baby, Anna, Robert, Miller Baby, Watson, Jack, Carter, Andrew, etc.) NEVER receive faceless X-ray cutaways, forensic rubber stamps, or aggressive silence cuts (`0.15s` dialogue buffer locked). Only explicitly whitelisted `allowed_slow_english: true` minimal templates may ever run in Slow English mode.

### LAW 7 — ZERO EXTERNAL CDN HANGS & SPELL-CHECKED GROUNDED TYPOGRAPHY
- **100% Offline Self-Contained Execution:** Zero `@import url('https://fonts.googleapis.com/...')`, zero `<script src="https://cdn.jsdelivr.net/...">`, and zero remote image URLs in `motion_templates_v10/`. Headless Playwright Chromium renders deterministically at `window.seekTo(t)` in `< 15ms/frame` even completely offline.
- **Zero Meta-Leakage & Spell-Check Gate:**
  - Never render internal pipeline tokens (`POST-EDIT`, `TELEMETRY`, `OVERLAY`, `EDIT-ONLY`, `PLACEHOLDER`, `TODO`, `LOREM`) on screen.
  - Every metric, year, name, and quote must originate strictly from the episode script/Whisper transcript (`0` hallucinated facts) and pass the pre-render spell-check gate.
  - All numeric counters, years, depths, and currencies MUST apply `font-variant-numeric: tabular-nums` to eliminate horizontal jitter during rolling animations.

### LAW 8 — PAIRED MICRO-SFX AUDIO DISCIPLINE (`-18.0 dB` Under VO)
- Every template in `CATALOG_40_TEMPLATES.json` specifies a paired local procedural WAV cue (`sfx_cue`, default `gain_db: -18.0`, `80Hz` high-pass filter except `deep_boom_sub`).
- Micro-SFX lead visual peak velocity by `-0.05s` to `-0.12s` (Eye-Lead synchronization) and sit cleanly beneath the `-14.0 LUFS / -1.0 dBTP` mastered voiceover without masking speech intelligibility.

---

## 3. CHANNEL VISUAL DNA PALETTE REGISTRY (`2 Primary + 1 Accent` Lock)

| Channel / Style ID | Slug | Primary (`--primary`) | Secondary (`--secondary`) | Accent (`--accent`) | Rescue Slate (`--bg-dark`) | Heading / Body Stack |
|---|---|---|---|---|---|---|
| `CH_001` (`AST_006`) | `the_opening` | `#1E293B` | `#475569` | `#C89B6E` | `#0B1017` | `Playfair Display, Georgia` / `Inter, Segoe UI` |
| `CH_002` (`AST_004+005`) | `born_in_lore` | `#1F2937` | `#7C2D12` | `#D9A05B` | `#0D1117` | `Bangers, Impact` / `Nunito Sans, Segoe UI` |
| `CH_003` (`AST_007`) | `forgotten_fleet` | `#0C2340` | `#64748B` | `#B45309` | `#071322` | `Oswald, Impact` / `Source Sans 3, Segoe UI` |
| `CH_004` (`AST_008`) | `beyond_the_blue` | `#07131D` | `#0E7490` | `#22D3EE` | `#040D15` | `Space Grotesk, Segoe UI` / `IBM Plex Mono, Consolas` |
| `CH_005` (`AST_009`) | `fatally_curious` | `#18181B` | `#3F3F46` | `#EA580C` | `#0B0C10` | `Barlow Condensed, Impact` / `Roboto, Segoe UI` |
| `CH_009` (`AST_010`) | `grim_history_2d` | `#292524` | `#57534E` | `#A16207` | `#151312` | `Cinzel, Georgia` / `Atkinson Hyperlegible, Segoe UI` |
| `CH_010` (`AST_011`) | `lost_motors_archive` | `#1E293B` | `#475569` | `#D97706` | `#07131D` | `Bebas Neue, Impact` / `Libre Franklin, Segoe UI` |
| `CH_011` (`AST_012`) | `imaginary_survival_pov` | `#2F3E3B` | `#64748B` | `#D97706` | `#0B1922` | `Teko, Impact` / `Inter Tight, Segoe UI` |
| `CH_012` (`AST_003`) | `iron_chronicle_3d` | `#1E293B` | `#5E7A99` | `#60A5FA` | `#09111A` | `Chakra Petch, Segoe UI` / `Public Sans, Segoe UI` |
| `CH_014` (`AST_013`) | `pov_science_explores` | `#071726` | `#334155` | `#22D3EE` | `#071726` | `Outfit, Segoe UI` / `Fira Code, Consolas` |
| `AST_001` | `three_brothers_anime` | `#1C2D45` | `#7D725E` | `#C98532` | `#0E1724` | `Cinzel, Georgia` / `Inter, Segoe UI` |
| `AST_002` | `salman_farsi_anime` | `#1E324A` | `#4D6778` | `#D4882E` | `#0F1A28` | `Cinzel, Georgia` / `Inter, Segoe UI` |
| `AST_003` | `unreal_dark3d_aviation` | `#1F2933` | `#5E7A99` | `#B56A2C` | `#09111A` | `Chakra Petch, Segoe UI` / `Public Sans, Segoe UI` |

---

## 4. COMPLETE 8-FAMILY / 44-TEMPLATE ARCHITECTURE

1. **Family 1 — Archival & Cinematic Background Compositing (`5`):**
   `BG_SPOTLIGHT_RING_FOCUS`, `BG_FAMOUS_ARCHIVE_PARALLAX`, `ARCHIVAL_POLAROID_SLAM`, `NEWSPAPER_CLIPPING_HIGHLIGHT`, `EVIDENCE_BOARD_CONNECTOR`
2. **Family 2 — Mechanical, Engineering & Science Code-Rescue Animations (`7`):**
   `CODE_ENGINE_WORKFLOW_SVG`, `CODE_XRAY_CROSS_SECTION`, `CODE_PRESSURE_STRESS_SIM`, `CODE_BIO_ANATOMY_PULSE`, `CODE_GEAR_TRANSMISSION_RIG`, `CODE_3D_WIREFRAME_TURNTABLE`, `CODE_THERMAL_HEATMAP_FLOW`
3. **Family 3 — Maps, Routes & Geopolitical Motion (`5`):**
   `VOX_TACTICAL_MAP_ROUTE`, `TRANSATLANTIC_EXPORT_ARC`, `NAUTICAL_SONAR_RADAR_SWEEP`, `TERRITORY_HIGHLIGHT_ZOOM`, `VERTICAL_DEPTH_ALTITUDE_RAIL`
4. **Family 4 — Data, Survivor & Financial Proof (`6`):**
   `SURVIVOR_DECAY_CURVE`, `ODOMETER_COST_TICKER`, `DUAL_SPEC_COMPARISON_BARS`, `ICEBERG_5_TIER_LADDER`, `COUNTDOWN_PROBABILITY_GAUGE`, `TIMELINE_ERA_SCRUBBER`
5. **Family 5 — Editorial Typography & Stings (`6`):**
   `FLOATING_SCRIM_KINETIC_QUOTE`, `SHOCK_VERDICT_RUBBER_STAMP`, `INDUSTRIAL_CHAPTER_BADGE`, `HIGHLIGHTED_RESEARCH_PDF`, `WHISPER_WORD_SYNC_EMPHASIS`, `REDACTED_DOCUMENT_DECLASSIFY`
6. **Family 6 — Camera Rigs, Splits & Transitions (`5`):**
   `SMART_1CLIP_2CUT_PUNCHIN`, `SMOOTH_SPEED_RAMP_WHIP`, `SPLIT_SCREEN_A_VS_B`, `SUBTLE_HANDHELD_DOC_DRIFT`, `FILM_BURN_OR_VHS_REW_STING`
7. **Family 7 — 2D Lore & Storytelling Overlays (`5`):**
   `CRISP_SVG_COMIC_BUBBLE`, `ANIMATED_CALLOUT_ARROW`, `CHARACTER_STAT_CARD_SLIDE`, `MEMORY_FLASHBACK_FRAME`, `MORAL_CHOICE_VERDICT_METER`
8. **Family 8 — Persistent HUDs & Polish (`5`):**
   `SAFE_ZONE_PILL_HUD`, `SURVIVAL_RESOURCE_BAR`, `SUBTLE_AUDIO_WAVEFORM_TAPE`, `FINAL_35MM_POLISH_SHIELD`, `ANIME_CINEMATIC_SUBTITLE_BAR`

---

## 5. DETERMINISTIC HEADLESS RENDERING CONTRACT

```javascript
// 1. Load & parameterize any of the 44 templates (0 external network calls)
window.loadTemplate({
  template_id: "CODE_ENGINE_WORKFLOW_SVG",
  mode: "full_rescue", // "overlay" | "full_rescue" | "transition"
  duration_sec: 4.5,
  channel_id: "CH_010",
  palette: {
    primary: "#1E293B",
    secondary: "#475569",
    accent: "#D97706",
    bg_dark: "#07131D"
  },
  fonts: {
    heading: "'Bebas Neue', 'Oswald', 'Impact', sans-serif",
    body: "'Libre Franklin', 'Inter', 'Segoe UI', sans-serif"
  },
  params: { /* episode-grounded values */ }
});

// 2. Step deterministically across frames t = 0 .. duration_sec
window.seekTo(1.65);

// 3. Verify 0 safe-zone violations (x>=56, y>=44, right<=1864, bottom<=1008)
const qa = window.checkSafeZone(); // { ok: true, checked: N, violations: [] }
```
