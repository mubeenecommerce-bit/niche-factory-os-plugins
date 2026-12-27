---
name: video-shotcraft-camera-rigs
version: 1.0.0
roi_score: 93
workflow_scope: both
source: awesome-claude-video-skills (documentary camera motion & AI tail-degradation rescue)
---

# Shotcraft 1-Clip-to-2-Cut Splits, Tail-Trim & Organic Camera Rigs (`video-shotcraft-camera-rigs` · v10.1 Vault Module)

> **1-Line Progressive-Disclosure Trigger:** Tail-trim, 1->2 punch-in & Ken Burns rig.
> **DUAL-WORKFLOW ISOLATION SAFE (`both`):** Respects `--workflow faceless` (`>0.45s` VO trim, `25-35%` MG) AND `--workflow slow_english` (`0.15s` dialogue buffer, `0` X-rays).

## 1. Needs-First Coverage & Mapped Channels
- **5-Gate Audit Score:** **`93 / 100` (5/5 Gates PASS)**
- **Mapped Channels:** `ALL`, `SE`
- **Powered `v10` Broadcast Templates / Buses:** `SMART_1CLIP_2CUT_PUNCHIN`, `SMOOTH_SPEED_RAMP_WHIP`, `SUBTLE_HANDHELD_DOC_DRIFT`

## 2. Operational Engineering Rules (100% Local / Anti-Slop Enforced)
1. Trim degraded final `1.0s–1.3s` (`-1.8s` severe) off Google Flow Low-Priority clips before assembly (`faceless` mode).
2. Double visual cut velocity for zero extra Flow credits via `1-Clip -> 2-Cut`: Shot A plays `1.00x` full composition, Shot B cuts cleanly on a spoken noun to `1.24x–1.28x` rule-of-thirds focal crop.
3. NEVER pad short clips with dead static `tpad` freeze-frames — use max `1.12x setpts` + gentle `1.00x -> 1.05x` Ken Burns / handheld drift (`0.6%` smooth sine sway).

## 3. Broadcast Safe-Zone & Brand Palette Contract
- **Palette Binding:** Inherit `--primary`, `--secondary`, `--accent`, and `--bg-dark` (`#07131d` / `#071726`) from the active channel's `CHANNEL_IDENTITY.json` / `AST_*` lock (strict `2 + 1` colors; **0 rainbow math slop**).
- **Safe-Zone Box:** Keep all `[data-safe='true']` text, badges, and chart labels inside `x >= 56, y >= 44, right <= 1864, bottom <= 1008` (`1920x1080`) with `white-space: nowrap` on pills.
- **Deterministic Clock:** Drive every visual state from `window.seekTo(t)` after `await document.fonts.ready`.
