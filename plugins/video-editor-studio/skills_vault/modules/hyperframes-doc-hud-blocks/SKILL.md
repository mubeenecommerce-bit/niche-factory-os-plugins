---
name: hyperframes-doc-hud-blocks
version: 1.0.0
roi_score: 96
workflow_scope: faceless
source: hyperframes (local distilled HTML/CSS broadcast HUD architecture)
---

# HyperFrames Documentary HUD & Evidence Blocks (`hyperframes-doc-hud-blocks` · v10.1 Vault Module)

> **1-Line Progressive-Disclosure Trigger:** HUD pills, 35% scrim quotes, PDFs, cards.
> **STRICT FACELESS-ONLY SCOPE:** Load ONLY when `workflow_type == 'faceless'`. NEVER invoke inside `--workflow slow_english` jobs!

## 1. Needs-First Coverage & Mapped Channels
- **5-Gate Audit Score:** **`96 / 100` (5/5 Gates PASS)**
- **Mapped Channels:** `CH_001..004`, `CH_009..011`
- **Powered `v10` Broadcast Templates / Buses:** `SAFE_ZONE_PILL_HUD`, `FLOATING_SCRIM_KINETIC_QUOTE`, `HIGHLIGHTED_RESEARCH_PDF`, `ARCHIVAL_POLAROID_SLAM`, `NEWSPAPER_CLIPPING_HIGHLIGHT`, `INDUSTRIAL_CHAPTER_BADGE`

## 2. Operational Engineering Rules (100% Local / Anti-Slop Enforced)
1. Bind strictly to CSS root variables `--primary`, `--secondary`, `--accent`, `--bg-dark` (2+1 channel palette).
2. Enforce safe zone `top >= 44px; right >= 56px; bottom >= 72px; left >= 56px; white-space: nowrap; max-width: 420px` on corner pills.
3. Floating quote backgrounds MUST use `rgba(7, 19, 29, 0.35)` + `backdrop-filter: blur(8px)` over moving B-roll — NEVER solid `#000` black walls.
4. Wait for `await document.fonts.ready` before deterministic `window.seekTo(t)` frame capture.

## 3. Broadcast Safe-Zone & Brand Palette Contract
- **Palette Binding:** Inherit `--primary`, `--secondary`, `--accent`, and `--bg-dark` (`#07131d` / `#071726`) from the active channel's `CHANNEL_IDENTITY.json` / `AST_*` lock (strict `2 + 1` colors; **0 rainbow math slop**).
- **Safe-Zone Box:** Keep all `[data-safe='true']` text, badges, and chart labels inside `x >= 56, y >= 44, right <= 1864, bottom <= 1008` (`1920x1080`) with `white-space: nowrap` on pills.
- **Deterministic Clock:** Drive every visual state from `window.seekTo(t)` after `await document.fonts.ready`.
