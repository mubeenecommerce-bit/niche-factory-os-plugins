---
name: ytb-edit-kit-retention-pacing
version: 1.0.0
roi_score: 95
workflow_scope: faceless
source: Mohcen56/ytb-edit-kit (0:00-0:30 hook cadence, mid-roll re-hooks & XMEML timeline export)
---

# YouTube Retention Curve Pacing, Hook Velocity & NLE XML Bridge (`ytb-edit-kit-retention-pacing` · v10.1 Vault Module)

> **1-Line Progressive-Disclosure Trigger:** 0:00-0:30 hook ASL, re-hooks & XML export.
> **STRICT FACELESS-ONLY SCOPE:** Load ONLY when `workflow_type == 'faceless'`. NEVER invoke inside `--workflow slow_english` jobs!

## 1. Needs-First Coverage & Mapped Channels
- **5-Gate Audit Score:** **`95 / 100` (5/5 Gates PASS)**
- **Mapped Channels:** `CH_001..005`, `CH_012..014`
- **Powered `v10` Broadcast Templates / Buses:** `FILM_BURN_OR_VHS_REW_STING`, `SHOCK_VERDICT_RUBBER_STAMP`, `SPLIT_SCREEN_A_VS_B`

## 2. Operational Engineering Rules (100% Local / Anti-Slop Enforced)
1. Enforce faster Hook ASL (`0:00–0:30`, e.g., `2.2s` on `CH_002/012/014`, `2.8s–3.4s` on `CH_001/003/005/010/011`) matching `SKILL_07` `METHOD_1..4` before settling into Body ASL.
2. Place visual pattern-interrupt stings or `AST_*` sub-engine switches at `1:30`, `4:00`, and `8:00` retention seam valleys.
3. Export standards-compliant XMEML v4 `timeline.xml` preserving separate V1 (base clips/code-rescues), V2 (alpha overlays), A1 (VO), A2 (BGM), and A3 (micro-SFX) tracks.

## 3. Broadcast Safe-Zone & Brand Palette Contract
- **Palette Binding:** Inherit `--primary`, `--secondary`, `--accent`, and `--bg-dark` (`#07131d` / `#071726`) from the active channel's `CHANNEL_IDENTITY.json` / `AST_*` lock (strict `2 + 1` colors; **0 rainbow math slop**).
- **Safe-Zone Box:** Keep all `[data-safe='true']` text, badges, and chart labels inside `x >= 56, y >= 44, right <= 1864, bottom <= 1008` (`1920x1080`) with `white-space: nowrap` on pills.
- **Deterministic Clock:** Drive every visual state from `window.seekTo(t)` after `await document.fonts.ready`.
