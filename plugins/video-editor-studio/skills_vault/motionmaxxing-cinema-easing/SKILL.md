---
name: motionmaxxing-cinema-easing
version: 1.0.0
roi_score: 91
workflow_scope: faceless
source: motionmaxxing (documentary visual restraint & focal compositing craft)
---

# Editorial Restraint (25-35% MG), Spotlight Rings & Archival Parallax (`motionmaxxing-cinema-easing` · v10.1 Vault Module)

> **1-Line Progressive-Disclosure Trigger:** 25-35% MG cap, spotlight ring & parallax.
> **STRICT FACELESS-ONLY SCOPE:** Load ONLY when `workflow_type == 'faceless'`. NEVER invoke inside `--workflow slow_english` jobs!

## 1. Needs-First Coverage & Mapped Channels
- **5-Gate Audit Score:** **`91 / 100` (5/5 Gates PASS)**
- **Mapped Channels:** `CH_001..011`, `AST_001..002`
- **Powered `v10` Broadcast Templates / Buses:** `BG_SPOTLIGHT_RING_FOCUS`, `BG_FAMOUS_ARCHIVE_PARALLAX`, `EVIDENCE_BOARD_CONNECTOR`, `CRISP_SVG_COMIC_BUBBLE`, `MORAL_CHOICE_VERDICT_METER`

## 2. Operational Engineering Rules (100% Local / Anti-Slop Enforced)
1. Enforce the `25%–35%` Motion Graphics Editorial Balance: never overload >35% of scenes with heavy overlays, and never drop below 25% on Faceless documentaries.
2. Spotlight Ring (`BG_SPOTLIGHT_RING_FOCUS`): dim outer background by `50%` radial vignette while smoothly tightening a `--accent` ring around target `(cx, cy, r)` focal evidence.
3. Archival Parallax (`BG_FAMOUS_ARCHIVE_PARALLAX`): apply `blur(14px) brightness(0.52)` + slow `1.07x -> 1.00x` zoom-out on background plate while floating sharp foreground evidence at `1.00x -> 1.03x`.

## 3. Broadcast Safe-Zone & Brand Palette Contract
- **Palette Binding:** Inherit `--primary`, `--secondary`, `--accent`, and `--bg-dark` (`#07131d` / `#071726`) from the active channel's `CHANNEL_IDENTITY.json` / `AST_*` lock (strict `2 + 1` colors; **0 rainbow math slop**).
- **Safe-Zone Box:** Keep all `[data-safe='true']` text, badges, and chart labels inside `x >= 56, y >= 44, right <= 1864, bottom <= 1008` (`1920x1080`) with `white-space: nowrap` on pills.
- **Deterministic Clock:** Drive every visual state from `window.seekTo(t)` after `await document.fonts.ready`.
