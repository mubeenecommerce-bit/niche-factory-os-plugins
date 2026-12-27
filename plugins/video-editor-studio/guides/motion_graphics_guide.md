# MASTER MOTION GRAPHICS GUIDE (`motion_graphics_guide.md`)

**Target System:** `video-editor-studio` (Hybrid HTML/Remotion Transparent Overlay + FFmpeg Compositor)  
**Target Channels:** `@Borninlore` | `@OfficialBeyondTheBlue` (`DepthTheory`) | `@theopeningproject` | `@ForgottenFleet1`  
**Resolution & Frame Rate:** `1920x1080 @ 30fps` (16:9 Landscape)

---

## 1. CORE ARCHITECTURE & RENDERING LAWS (NON-NEGOTIABLE)

- **Hybrid Overlay Pipeline (Zero-Drift Law):**
  - Never render the full 12–20 minute video inside HTML/Remotion.
  - Render only the `2.5s–6.0s` motion graphic overlays as transparent alpha-channel clips (`.mov` with `prores_ks -pix_fmt yuva444p10le` or `.webm` with `libvpx-vp9 -pix_fmt yuva420p`).
  - Composite overlays onto the main FFmpeg timeline using `overlay=eof_action=pass:enable='between(t,START,END)'`.
  - Overlays must never alter clip lengths or shift audio timestamps (`0.00s` drift tolerance).
- **Global Safe Zones (`1920×1080`):**
  - **Outer Margin:** Minimum `96px` left/right, `64px` top/bottom.
  - **Subtitle Reserve Zone:** Bottom `180px` (`y: 900–1080`) is strictly reserved for captions. Never place lower-thirds or stat cards inside this band unless captions are temporarily suppressed.
- **Motion Physics (No Amateur "Pop" Effects):**
  - **Banned:** Linear movement, generic bounce, cheap PowerPoint fade-ins.
  - **Standard Easing:**
    - Entrance (Snappy Deceleration): `cubic-bezier(0.16, 1, 0.3, 1)` (`0.35s – 0.55s`)
    - Exit (Clean Acceleration): `cubic-bezier(0.7, 0, 0.84, 0)` (`0.25s – 0.35s`)
    - Ambient Drift (Micro-motion while on screen): Slow `1.00 → 1.03` scale or `4px` vertical float so no graphic ever looks frozen.
- **Density Cap:**
  - Maximum **1 motion graphic every 12–18 seconds** (except during the `0:00–0:30` Hook, where 1 every `5–8` seconds is allowed).
  - Maximum **2 concurrent visual elements** on screen at once (e.g., 1 HUD + 1 Caption).

---

## 2. CHANNEL PROFILE 01: BORNINLORE (Dark Lore, Mythology & Mystery)

### Visual Identity
- **Vibe:** Ancient grimoire meets modern dark cinema. Moody, atmospheric, high-contrast, slightly weathered.
- **Color Palette:**
  - Primary Background/Glass: `#0A0B0E` (85% opacity)
  - Primary Text: `#F2EDE4` (Warm Parchment White)
  - Accent Gold/Amber: `#D4A359` (Ancient Gold)
  - Danger/Crimson Accent: `#9E2A2B` (Blood Rust)
  - Border/Hairline: `1px solid rgba(212, 163, 89, 0.35)`
- **Typography:**
  - Display/Headers: `Cinzel` or `Cormorant Garamond` (Uppercase, wide letter-spacing `0.15em`)
  - Body/Labels: `Inter` or `DM Sans` (Regular/Medium)

### Signature Motion Elements
- **Lore Title Card (`lore_chapter_card`):**
  - Centered serif title with a horizontal gold hairline expanding from center (`scaleX: 0 → 1`) + subtle dust/ember vignette.
  - Slight Gaussian blur-to-sharp reveal (`blur(8px) → blur(0px)` over `0.5s`).
- **Parchment Quote / Manuscript Highlight (`lore_quote_card`):**
  - Dark aged card sliding in from left/right (`translateX(40px) → 0`), with key phrases highlighted in translucent amber (`rgba(212, 163, 89, 0.25)`).
- **Entity / Faction Tag (`lore_entity_tag`):**
  - Top-left or mid-left minimal badge showing character/creature/era name + 1-line subtitle (e.g., `THE WATCHERS // CIRCA 1400 BCE`).
- **Atmospheric Treatment:**
  - Subtle 3% film grain overlay + slow vignette pulse on dramatic reveals.

---

## 3. CHANNEL PROFILE 02: BEYONDBLUE / DEPTHTHEORY (Deep Sea, Thalassophobia & Ocean Telemetry)

### Visual Identity
- **Vibe:** Submersible cockpit HUD, sonar telemetry, claustrophobic deep-ocean science. Cold, precise, eerie.
- **Color Palette:**
  - Primary HUD Glass: `#04101C` (80% opacity, `backdrop-filter: blur(6px)`)
  - Primary Text: `#E0F4FF` (Ice Cyan White)
  - Telemetry Cyan: `#00E5FF` (Sonar Active)
  - Depth Warning Red: `#FF3B30` (Crush Depth / Anomaly)
  - Grid/Tick Lines: `rgba(0, 229, 255, 0.22)`
- **Typography:**
  - Numbers/Telemetry/Headers: `JetBrains Mono` or `Space Mono` (Tabular numerals `font-variant-numeric: tabular-nums`)
  - Secondary Labels: `Rajdhani` or `Inter` (Uppercase, `0.12em` tracking)

### Signature Motion Elements
- **Live Depth Meter HUD (`ocean_depth_meter`):**
  - Vertical ruler pinned to the right edge (`x: 1760–1860`).
  - Animated numeric depth counter (`0m → 3,800m → 10,984m`) with zone labels (`SUNLIGHT ZONE`, `TWILIGHT ZONE`, `MIDNIGHT ZONE`, `HADAL ZONE`) and ambient pressure (PSI / ATM).
  - Color shifts from `#00E5FF` (shallow) to `#FF3B30` (extreme depth/danger).
- **Sonar Ping / Anomaly Locator (`ocean_sonar_ping`):**
  - Concentric expanding rings (`scale: 0.2 → 2.0`, `opacity: 0.9 → 0`) anchored to a target coordinate with a thin callout line and mono label (`SIGNAL DETECTED // 4,200M`).
- **Telemetry Spec Box (`ocean_telemetry_box`):**
  - Corner-bracketed technical box (`┌ ┐ └ ┘`) displaying 2–3 live stats (e.g., `TEMP: 1.8°C`, `LIGHT: 0%`, `PRESSURE: 1,100 ATM`) typed in via fast character-reveal (`0.02s/char`).
- **CRT / Scanline Micro-Overlay:**
  - Ultra-subtle horizontal scanlines (4% opacity) strictly inside HUD boxes, never obscuring the main footage.

---

## 4. CHANNEL PROFILE 03: THE OPENING (Sleek Investigative, Documentary & Cinematic Openings)

### Visual Identity
- **Vibe:** Netflix documentary meets minimalist editorial design. Razor-sharp typography, clean spatial grids, deliberate negative space.
- **Color Palette:**
  - Primary Surface: `#111111` (Matte Charcoal) or `#F7F6F2` (Editorial Paper — for document cards)
  - Primary Text: `#FFFFFF` (on dark) / `#111111` (on paper)
  - Highlight Accent: `#FFE600` (Editorial Highlighter Yellow) or `#E63946` (Investigative Red)
  - Muted Meta Text: `#8E8E93`
- **Typography:**
  - Headlines/Kinetic Text: `Montserrat ExtraBold` or `Syne` / `Neue Haas Grotesk`
  - Timestamps/Case Files: `IBM Plex Mono`

### Signature Motion Elements
- **Masked Kinetic Headline (`opening_kinetic_title`):**
  - Words slide up cleanly from behind an invisible horizontal mask (`overflow: hidden; translateY(110%) → 0%`) staggered by `0.08s` per word.
- **Document / News Clipping Highlighter (`opening_doc_highlight`):**
  - Tilted (`-1.5deg`) paper/article card with a real-time yellow marker sweep (`width: 0% → 100%`) behind the exact phrase being spoken in the VO.
- **Redacted-to-Reveal Bar (`opening_redacted_reveal`):**
  - Black censor bar covering a key name/date that slides away right as the narrator says the word.
- **Clean Timeline Scrubber (`opening_timeline_bar`):**
  - Minimal horizontal line across the upper-third with year nodes (`1998 → 2004 → 2019`), active node glowing and expanding smoothly.

---

## 5. CHANNEL PROFILE 04: FORGOTTEN FLEET (Naval, Maritime & Military Engineering History)

### Visual Identity
- **Vibe:** Classified naval blueprint, radar room, historical war-room archive. Industrial, metallic, authoritative.
- **Color Palette:**
  - Blueprint Navy: `#0B192C` (90% opacity)
  - Radar/Tactical Amber: `#F4A261` or Radar Green `#2EC4B6`
  - Steel White: `#E8EEF2`
  - Alert Crimson: `#D62828`
  - Blueprint Grid: `rgba(232, 238, 242, 0.12)`
- **Typography:**
  - Ship Names/Headers: `Oswald` or `Bebas Neue` (Bold, condensed, military stencil feel)
  - Technical Specs/Coordinates: `Share Tech Mono` or `JetBrains Mono`

### Signature Motion Elements
- **Vessel Spec Card (`fleet_ship_spec`):**
  - Left-aligned translucent navy blueprint card with thin grid lines.
  - Displays: `CLASS`, `DISPLACEMENT`, `ARMAMENT`, `SPEED`, `STATUS` (`SUNK / SCRAPPED / MISSING`) with animated bar meters.
- **Tactical Coordinate & Date Stamp (`fleet_location_stamp`):**
  - Top-left typewriter stamp: `NORTH ATLANTIC // 41°43'N 49°56'W` + `MAY 24, 1941`.
- **Comparison / Scale Bar (`fleet_stat_compare`):**
  - Dual horizontal animated bars comparing two ships or engineering specs (e.g., `HMS HOOD: 47,430 TONS` vs `BISMARCK: 50,300 TONS`).
- **Target Reticle / Callout Pointer (`fleet_callout_pin`):**
  - Animated crosshair locking onto a part of a ship/diagram with a 45-degree elbow line leading to a crisp 2-word label (`406MM TURRET`, `BOILER ROOM`).

---

## 6. MASTER LIBRARY OF 10 REUSABLE TEMPLATES (`motion_templates/`)

Every template accepts a standardized JSON payload from `edit_recipe.json`. Agent 02 never writes raw CSS/HTML from scratch; it only populates these JSON blocks.

| # | Template ID | Best Channels | Default Duration | Required JSON Fields |
|---|---|---|---|---|
| 1 | `chapter_title` | All 4 | `3.5s` | `title`, `subtitle`, `theme` |
| 2 | `location_date_stamp` | Fleet, Opening, Lore | `4.0s` | `location`, `date`, `coords` (opt), `theme` |
| 3 | `stat_counter` | All 4 | `3.5s` | `label`, `start_val`, `end_val`, `prefix`, `suffix`, `theme` |
| 4 | `ocean_depth_meter` | BeyondBlue | `5.0s – 12.0s` | `start_depth_m`, `end_depth_m`, `zone_name`, `pressure_atm` |
| 5 | `sonar_ping_callout` | BeyondBlue, Fleet | `3.5s` | `x_pct`, `y_pct`, `label`, `sublabel`, `color` |
| 6 | `doc_highlighter` | Opening, Lore | `4.5s` | `source_title`, `quote_text`, `highlight_phrase`, `theme` |
| 7 | `entity_spec_card` | Fleet, BeyondBlue, Lore | `5.0s` | `header`, `badge`, `rows: [{k, v}]`, `theme` |
| 8 | `timeline_progress` | Opening, Fleet, Lore | `4.5s` | `nodes: [{year, label}]`, `active_index`, `theme` |
| 9 | `kinetic_hook_text` | Opening, BeyondBlue | `2.5s – 3.5s` | `lines: [str]`, `accent_word`, `theme` |
| 10 | `dual_bar_compare` | Fleet, BeyondBlue, Opening | `4.5s` | `title`, `item_a: {label, val}`, `item_b: {label, val}`, `unit` |

*(Plus Slow English minimal-mode template: `vocab_popup_card` — word + simple meaning, never blocking faces.)*

### Standard `edit_recipe.json` Overlay Schema
```json
"motion_overlays": [
  {
    "id": "mg_01",
    "template": "ocean_depth_meter",
    "theme": "beyondblue",
    "start_sec": 14.20,
    "duration_sec": 6.50,
    "sfx": "sonar_ping_soft",
    "sfx_offset_sec": -0.08,
    "reason": "Narration mentions descending to 3,800 meters (Midnight Zone).",
    "data": {
      "start_depth_m": 1000,
      "end_depth_m": 3800,
      "zone_name": "MIDNIGHT ZONE",
      "pressure_atm": 380
    }
  }
]
```

---

## 7. WHISPER-TO-MOTION TRIGGER RULES (AGENT 02 AUTO-PLACEMENT)

Agent 02 scans the Whisper word-timestamp JSON and automatically schedules overlays based on exact spoken triggers:

- **Years / Dates** (`"1941"`, `"in 1966"`, `"May 24th"`) → Trigger `location_date_stamp` or `timeline_progress` exactly `0.15s` before the word is spoken.
- **Large Numbers / Metrics** (`"3,800 meters"`, `"50,000 tons"`, `"1,100 atmospheres"`, `"$2 billion"`) → Trigger `stat_counter` or `ocean_depth_meter`.
- **Named Entities / Ships / Creatures** (First mention of a ship, submarine, ancient god, or deep-sea creature) → Trigger `entity_spec_card` (max 1 per 45 seconds).
- **Direct Quotes / Logs / Notes** (`"the diary read..."`, `"the captain logged..."`) → Trigger `doc_highlighter`.
- **Chapter Shifts / Major Twists** (Detected by `>0.8s` narration pause + new act header) → Trigger `chapter_title`.

**Anti-Clutter Guardrail:** If two triggers occur within `8.0s` of each other (outside the `0:00–0:30` hook), drop the lower-priority trigger.

---

## 8. AUDIO & SFX SYNCHRONIZATION MATRIX (AGENT 03)

Every overlay in `motion_overlays` must pair with a subtle, non-fatiguing SFX mixed cleanly under the voiceover:

| Template Type | Assigned SFX | Volume (Relative to VO) | Timing Offset |
|---|---|---|---|
| `chapter_title` | `deep_boom_sub` or `cinematic_riser` | `-14 dB` | `-0.15s` (leads visual) |
| `location_date_stamp` | `mech_typewriter_burst` or `digital_chirp` | `-18 dB` | `0.00s` |
| `stat_counter` / `dual_bar_compare` | `soft_whoosh_in` + `tick_subtle` | `-17 dB` | `-0.10s` |
| `ocean_depth_meter` / `sonar_ping` | `sonar_ping_soft` | `-16 dB` | `0.00s` |
| `doc_highlighter` | `paper_slide` + `marker_swipe` | `-16 dB` | `0.00s` |
| `entity_spec_card` | `hud_open_click` | `-18 dB` | `-0.08s` |
| `kinetic_hook_text` | `sharp_whoosh_short` | `-15 dB` | `-0.10s` |

All SFX must pass through a high-pass filter (`80Hz`, except `deep_boom_sub`) so they never muddy the narrator's voice.

---

## 9. QUALITY CONTROL & ANTI-GLITCH RULES (AGENT 04 & VERIFIER)

Before final export passes QC:

- **Readability Check:** Every text element must have a contrast ratio of at least `7:1` against its backdrop card (use dark glass backing if raw video footage behind it is bright).
- **Word-Count Cap:**
  - Titles: Max `5` words
  - Callout Labels: Max `3` words
  - Spec Cards: Max `4` rows, `4` words per value
  - Quote Cards: Max `18` words
- **Duration Cap:** No overlay shorter than `2.0s` (unreadable) or longer than `8.0s` (stale), except persistent HUDs like `ocean_depth_meter`.
- **Slow English Isolation Rule:** If `channel_niche == "slow_english"`, disable all heavy documentary templates. Only allow `vocab_popup_card`, `chapter_title`, and clean word-highlighted subtitles.

---

## 10. MANDATORY GROUNDING, 30s SAMPLE GATE & TOOL-INSTALL RULES (ADDENDUM)

1. **Zero-Hallucination Facts:** Names, numbers, dates, coordinates, and quotes MUST come strictly from the provided script/VO/Whisper transcript. NEVER invent missing stats or coordinates.
2. **Place / Date / Number / Name / Comparison / Key Word Only:** Only schedule a graphic when the narration actually contains one of these triggers; keep text concise and clear of faces/main subjects.
3. **Opening Density & Duration:** Around 1 graphic every `15–20s` (or `5–8s` max inside the `0:00–0:30` hook per Section 1), lasting `2–4s` (or `5–12s` for persistent `ocean_depth_meter`).
4. **Channel Visual Consistency:** Each channel keeps its own font pair, 2–3 core colors, and consistent easing curve.
5. **No Unapproved Installs:** Ask the user BEFORE installing Remotion, HyperFrames, or any new npm/pip package. (Local Python `playwright` + Chromium + FFmpeg are already available locally.)
6. **Shot List Logging:** Every scheduled graphic is written into `shot_list.json` & `shot_list_preview.html` with exact `start_sec`, `template`, and `reason` (why it is triggered).
7. **30-Second Sample Gate:** Before rendering a full 12–20 min video with motion graphics, render a **`30s` sample preview** first for user OK, then composite the full timeline after approval.
8. **Original Assets Only (No Clipping Competitor Graphics):** Study competitor screenshots/clips only for style (font feel, palette, pacing, layout) — build 100% original overlays in `motion_templates/`.
