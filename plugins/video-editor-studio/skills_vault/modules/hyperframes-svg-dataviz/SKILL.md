---
name: hyperframes-svg-dataviz
version: 1.0.0
roi_score: 95
workflow_scope: faceless
source: hyperframes (offline SVG chart & odometer telemetry primitives)
---

# HyperFrames Brand-Locked SVG Data & Survivor Proof (`hyperframes-svg-dataviz` · v10.1 Vault Module)

> **1-Line Progressive-Disclosure Trigger:** SVG decay curves, odometers, bars, ladders.
> **STRICT FACELESS-ONLY SCOPE:** Load ONLY when `workflow_type == 'faceless'`. NEVER invoke inside `--workflow slow_english` jobs!

## 1. Needs-First Coverage & Mapped Channels
- **5-Gate Audit Score:** **`95 / 100` (5/5 Gates PASS)**
- **Mapped Channels:** `CH_004..014`
- **Powered `v10` Broadcast Templates / Buses:** `SURVIVOR_DECAY_CURVE`, `ODOMETER_COST_TICKER`, `DUAL_SPEC_COMPARISON_BARS`, `ICEBERG_5_TIER_LADDER`, `COUNTDOWN_PROBABILITY_GAUGE`, `TIMELINE_ERA_SCRUBBER`

## 2. Operational Engineering Rules (100% Local / Anti-Slop Enforced)
1. Animate SVG strokes deterministically via `stroke-dasharray` / `stroke-dashoffset = totalLen * (1 - easeOutQuint(p))`.
2. Color lock: primary data curve uses `--accent`, baseline comparison uses `--secondary`, grid uses `rgba(255,255,255,0.10)` — ZERO multi-color rainbow series.
3. Rolling odometer digits translate vertically (`translateY(-digit * 1.0em)`) with quintic ease-out (`cubic-bezier(0.16, 1, 0.3, 1)`).
4. Pair milestone reveals with subtle `-18.0 dB` mechanical tick or soft telemetry pulse (`80Hz` HPF).

## 3. Broadcast Safe-Zone & Brand Palette Contract
- **Palette Binding:** Inherit `--primary`, `--secondary`, `--accent`, and `--bg-dark` (`#07131d` / `#071726`) from the active channel's `CHANNEL_IDENTITY.json` / `AST_*` lock (strict `2 + 1` colors; **0 rainbow math slop**).
- **Safe-Zone Box:** Keep all `[data-safe='true']` text, badges, and chart labels inside `x >= 56, y >= 44, right <= 1864, bottom <= 1008` (`1920x1080`) with `white-space: nowrap` on pills.
- **Deterministic Clock:** Drive every visual state from `window.seekTo(t)` after `await document.fonts.ready`.
