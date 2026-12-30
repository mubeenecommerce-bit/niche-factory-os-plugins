# MASTER PROMPTING BIBLE (VEO Studio v9.5 — Full Agency Edition)

**Purpose:** Single living prompting reference for Antigravity, `new-niche-system-maker`, `faceless-agency-studio`, `faceless-prompt-studio`, and `visual-dna-forge`. Supersedes legacy 30-char dot-prefix and `@chr_` rules cleanly IN-PLACE.

---

## 1. FORGED VISUAL DNA LIBRARY (`AST_001..AST_013`)
Always preserve each channel's calibrated `AST_*` visual style lock (NEVER mix photoreal + 2D inside one sheet!).

| Channel | Slug | Locked Style Pack | Style Complexity | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `CH_001` | `the_opening` | `AST_006` | `photoreal` / meditative | `requires_character_sheets: false` (`LOCK SHEET` + `60+` B-roll bank) |
| `CH_002` | `born_in_lore` | `AST_004+005` | `comic_2d` | Fast-cut `2.2s/2.8s`, `6 BIL_*` overlays |
| `CH_003` | `forgotten_fleet` | `AST_007` | `photoreal` naval | Multi-angle empty vessel/deck plates, 4-palette rotation |
| `CH_004` | `beyond_the_blue` | `AST_008` | `dark_ocean` | `#07131d` slate diagrams, `max_consecutive_rov: 1` |
| `CH_005` | `fatally_curious` | `AST_009` | `doc_illustration` | Clean cutaway props (`W04` `locations: []`) |
| `CH_009` | `grim_history_2d` | `AST_010` | `sticky` (**2D LOCK**) | Zero `3d`/`photoreal`/`volumetric`/`unreal`/`octane`/`cgi` |
| `CH_010` | `lost_motors_archive` | `AST_011` | `archive_3d` | `#07131d` mechanical X-rays, `12 LMA_*`, blank dials |
| `CH_011` | `imaginary_survival_pov` | `AST_012` | `flat_vector` (**2D LOCK**) | `#1e242b` silhouette-head + dot-eyes; zero 3D buzzwords |
| `CH_012` | `iron_chronicle_3d` | `AST_003` | `matte_3d` | 5 Dark-3D aviation engines, `6 IC_*` |
| `CH_014` | `pov_science_explores` | `AST_013` | `simple_2d` (**2D LOCK**) | Unified Alex 2D + `#071726` cyan X-rays; zero 3D buzzwords |

---

## 2. UNIFIED VEO STUDIO v9.5 `Prompts.txt` SCHEMA
- **Line 1:** `STORY: <Exact Title>`
- **Body:** Bare standalone `{ ... }` JSON objects separated by one blank line (NO markdown code fences, NO `SC_001 |` labels, NO `...` dot `file_prefix`!).

```json
{
  "scene_meta": {
    "scene_id": "SC_001",
    "channel_id": "CH_012",
    "day_prefix": "d1",
    "world_id": "W01",
    "prompt_system_id": "PS_CH012_V95",
    "duration_seconds": 3.0,
    "aspect_ratio": "16:9",
    "render_mode": "HERO-VID"
  },
  "references": {
    "characters": ["d1chrPilot"],
    "locations": ["d1locFlightDeckWide"],
    "props": []
  },
  "visual_prompt": "Low-angle medium-wide d1locFlightDeckWide with d1chrPilot walking steadily toward the far fuselage frame, soft slate dusk light across matte deck plating, zero text. New camera angle from reference — do not copy flat reference framing.",
  "entity_dna_lock": {
    "d1chrPilot": "Adult test pilot in muted olive matte flight jacket, dark slate utility trousers, leather harness straps, calm stoic expression, closed mouth, short neatly parted dark brown hair, sturdy posture, crisp matte lighting, consistent proportions and muted wardrobe colors, zero logos, zero text.",
    "d1locFlightDeckWide": "Expansive weathered steel carrier deck under overcast slate-blue sky, low painted taxi lines without numbers, distant horizon mist, soft diffused dusk light, matte painted metal surface textures, balanced deep shadows, clean empty wide framing, zero aircraft, zero people, zero text."
  },
  "camera": {
    "shot_size": "Medium-Wide",
    "angle": "Low-Angle Three-Quarter",
    "movement": "Slow 4% push-in"
  },
  "visual_style": "Dark matte 3D documentary aviation render with controlled slate-blue shadows, subtle amber tungsten rim fill, clean film grain, zero bloom, zero glossy plastic.",
  "negative_prompt": "no UI, no 4-grid, no 2x2 grid, no split frame, no film border, no frame numbers, no sprocket holes, no text, no words, no logos, no watermark, no white-wash, no overexposed glow, no lens flare, no talking mouths, no lip-sync, no historical regime emblems, no extremist symbols, no banned insignia"
}
```

### `W04` Isolated Prop Macro Example
When `scene_meta.world_id` is `"W04"` and `references.props` is non-empty, set **`"locations": []`** and place the prop on a clean plain neutral studio backdrop:
```json
"references": {
  "characters": [],
  "locations": [],
  "props": ["d1prpBlackBox"]
}
```

---

## 3. THE 9 MANDATORY VEO STUDIO v9.5 RULES
1. **Single-Word Day-Prefixed camelCase Filenames (`d1`, `d2`, `d3`, `d4`...):** `d1chrFather`, `d1locBridgeWide`, `d1locBridgeSide`, `d1prpBlackBox`. ZERO spaces, dots, underscores (`_`), `@`, or `#`. Zero cross-day tag reuse!
2. **Zero Junk Headers in `Reference_Sheets.txt`:** Strictly `1 asset = 1 clean single-word filename line + 1 >=90w prompt line`.
3. **100% Empty Multi-Angle Location Plates:** Any location used `>10` scenes needs `2–3` angle plates (`Wide`, `Side`, `Low`). Every `d*loc*` prompt MUST end verbatim with: `Completely EMPTY environment plate: zero people, zero characters, zero pilots, zero hero objects, zero tools, zero foreground props, zero text.`
4. **100% Isolated Props (`d*prp*`):** 1 centered object on plain neutral solid backdrop. On `W04` macro scenes, `"locations": []`.
5. **DNA Length Split Law:** `Reference_Sheets.txt` & `03_Character_Sheets_and_Database_Index.md` = **`>= 90` words** (`95–150` rich words). Per-scene JSON `entity_dna_lock` = **`30–50` words** (strictly `25–55w`, hard max `58w`).
6. **Prompt Start + Anti-Copy Cue:** Start `visual_prompt` with `[Camera Angle] + [Exact Single-Word Tag(s)] + [Unique Action]`. On dynamic/action scenes include: `New camera angle from reference — do not copy flat reference framing.`
7. **Diversify Camera & Style:** Rotate **`>= 15–24` distinct** shot sizes, angles, and movements per episode. Single locked `AST_*` style per sheet. Zero `3D`/`photoreal`/`volumetric`/`unreal`/`octane`/`CGI` buzzwords on 2D channels (`CH_009`, `CH_011`, `CH_014`).
8. **One Unified Clean JSON Schema:** Line 1 `STORY: <Exact Title>`, bare `{ ... }` JSON objects separated by blank line, zero fences, zero `SC_001 |`, zero dot `file_prefix`.
9. **Dual Output + Pre-Flight Validator:** Both `faceless-agency-studio` and `faceless-prompt-studio` output VEO-ready `Reference_Sheets.txt`. Preserve `CH_001` (`requires_character_sheets: false`). Pass `veo_preflight_validator.py` with **0 errors**.

---

## 4. ANTI-WHITEWASH, SANITIZATION & TROUBLESHOOTING
| Symptom | Root Cause | v9.5 Patch |
| :--- | :--- | :--- |
| **VEO ref mismatch** | `@`, `#`, `_`, `.`, spaces, or missing `d<N>` prefix | Convert strictly to single-word `d1chrName` / `d1locNameWide` / `d1prpName` |
| **Characters baked into location plate** | Location prompt described people/props | End every `d*loc*` verbatim with `Completely EMPTY environment plate: ...` |
| **Stale identical framing** | Same location angle repeated `>10` times | Add 2–3 angle plates (`Wide`, `Side`, `Low`) + add anti-copy cue |
| **Prop melts into background** | `W04` macro scene attached a busy location | Set `"locations": []`, describe plain neutral solid studio backdrop |
| **2D channel drifts to 3D** | Buzzword leak on `CH_009/011/014` | Strip `3D`, `photoreal`, `volumetric`, `unreal`, `octane`, `CGI` |
| **Policy filter misfire** | Regime/hate keyword inside `negative_prompt` | Replace with `no historical regime emblems, no extremist symbols, no banned insignia` |
| **Meta-token baked on sky** | `POST-EDIT`, `TELEMETRY`, `OVERLAY`, `EDIT-ONLY` leaked | Strip completely; route all text/HUD to `faceless-editor-studio` HTML/SVG |
| **White-wash / blown glow** | Pure white highlights or bloom | Use matte midtones, warm muted cream/slate highlights, 60–75% shadow balance |
| **4-grid / split-frame leak** | Sheet layout bleeding into scenes | Keep `no 4-grid, no 2x2 grid, no split frame` in `negative_prompt` |
