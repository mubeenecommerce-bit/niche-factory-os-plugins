---
name: animation-styles-2d-3d-lut-lock
version: 1.0.0
roi_score: 96
workflow_scope: faceless
source: Visual DNA Forge v9.0 <-> Video Editor OS v10.1 optical finishing bridge
---

# AST_001..013 Optical LUT, Shadow-Lift, 35mm Grain & Edge-Crop Shield (`animation-styles-2d-3d-lut-lock` · v10.1 Vault Module)

> **1-Line Progressive-Disclosure Trigger:** AST_* eq LUT, shadow lift, grain & crop.
> **STRICT FACELESS-ONLY SCOPE:** Load ONLY when `workflow_type == 'faceless'`. NEVER invoke inside `--workflow slow_english` jobs!

## 1. Needs-First Coverage & Mapped Channels
- **5-Gate Audit Score:** **`96 / 100` (5/5 Gates PASS)**
- **Mapped Channels:** `ALL`
- **Powered `v10` Broadcast Templates / Buses:** `FINAL_35MM_POLISH_SHIELD`

## 2. Operational Engineering Rules (100% Local / Anti-Slop Enforced)
1. Apply per-channel `eq=saturation:gamma:contrast` + shadow floor lift (`min_luma >= 18–32`) so dark ocean/aviation scenes never crush to dead black and bright snow/sky never white-washes.
2. Apply `1.02x–1.06x` center safety crop (`1.06x` on `CH_001`, `1.05x` on `CH_010`) to shave off Flow left-edge film-counter leaks.
3. Overlay `1.5%–2.2%` fine temporal 35mm organic grain (`noise=alls=6:allf=t+u`) to mask Low-Priority AI salt-pepper shimmer.
4. Quarantine any 3D/photoreal drift clip appearing inside strict 2D channels (`CH_009` `sticky`, `CH_011` `flat_vector`, `CH_014` `simple_2d`).

## 3. Broadcast Safe-Zone & Brand Palette Contract
- **Palette Binding:** Inherit `--primary`, `--secondary`, `--accent`, and `--bg-dark` (`#07131d` / `#071726`) from the active channel's `CHANNEL_IDENTITY.json` / `AST_*` lock (strict `2 + 1` colors; **0 rainbow math slop**).
- **Safe-Zone Box:** Keep all `[data-safe='true']` text, badges, and chart labels inside `x >= 56, y >= 44, right <= 1864, bottom <= 1008` (`1920x1080`) with `white-space: nowrap` on pills.
- **Deterministic Clock:** Drive every visual state from `window.seekTo(t)` after `await document.fonts.ready`.
