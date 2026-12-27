---
name: remotion-timing-best-practices
version: 1.0.0
roi_score: 94
workflow_scope: both
source: remotion-dev/skills (pure JS critically-damped spring & bezier frame clock)
---

# Deterministic Frame-Stepped Spring & Cinema Timing (`remotion-timing-best-practices` · v10.1 Vault Module)

> **1-Line Progressive-Disclosure Trigger:** 30fps seekTo(t) springs & bezier easing.
> **DUAL-WORKFLOW ISOLATION SAFE (`both`):** Respects `--workflow faceless` (`>0.45s` VO trim, `25-35%` MG) AND `--workflow slow_english` (`0.15s` dialogue buffer, `0` X-rays).

## 1. Needs-First Coverage & Mapped Channels
- **5-Gate Audit Score:** **`94 / 100` (5/5 Gates PASS)**
- **Mapped Channels:** `ALL`, `SE`
- **Powered `v10` Broadcast Templates / Buses:** `ALL_V10_TEMPLATES`

## 2. Operational Engineering Rules (100% Local / Anti-Slop Enforced)
1. NEVER rely on wall-clock `requestAnimationFrame` or `setTimeout` during headless Playwright capture — compute all transforms strictly as a pure function of `t` inside `window.seekTo(t)`!
2. Default documentary entrance curve: `easeOutQuint(x) = 1 - Math.pow(1 - x, 5)` (`cubic-bezier(0.16, 1, 0.3, 1)`) over `0.38s–0.55s`.
3. Critically damped spring (`zeta = 1.0`, `omega = 14`): zero cartoon bounce overshoot (`overshoot <= 1.5%`).
4. Hold readable data states static or gently drifting for at least `1.6s` before smooth `0.28s` exit fade.

## 3. Broadcast Safe-Zone & Brand Palette Contract
- **Palette Binding:** Inherit `--primary`, `--secondary`, `--accent`, and `--bg-dark` (`#07131d` / `#071726`) from the active channel's `CHANNEL_IDENTITY.json` / `AST_*` lock (strict `2 + 1` colors; **0 rainbow math slop**).
- **Safe-Zone Box:** Keep all `[data-safe='true']` text, badges, and chart labels inside `x >= 56, y >= 44, right <= 1864, bottom <= 1008` (`1920x1080`) with `white-space: nowrap` on pills.
- **Deterministic Clock:** Drive every visual state from `window.seekTo(t)` after `await document.fonts.ready`.
