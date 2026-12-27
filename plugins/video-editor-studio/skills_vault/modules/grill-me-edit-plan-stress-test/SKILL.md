---
name: grill-me-edit-plan-stress-test
version: 1.0.0
roi_score: 90
workflow_scope: both
source: mattpocock/skills (grill-me adversarial verification adapted for video edit plans)
---

# Pre-Render Adversarial Edit-Plan, Safe-Zone & Spell-Check Gate (`grill-me-edit-plan-stress-test` · v10.1 Vault Module)

> **1-Line Progressive-Disclosure Trigger:** Pre-render QA of edit plan & safe-zones.
> **DUAL-WORKFLOW ISOLATION SAFE (`both`):** Respects `--workflow faceless` (`>0.45s` VO trim, `25-35%` MG) AND `--workflow slow_english` (`0.15s` dialogue buffer, `0` X-rays).

## 1. Needs-First Coverage & Mapped Channels
- **5-Gate Audit Score:** **`90 / 100` (5/5 Gates PASS)**
- **Mapped Channels:** `ALL`, `SE`
- **Powered `v10` Broadcast Templates / Buses:** `QA_PREFLIGHT_GATE`

## 2. Operational Engineering Rules (100% Local / Anti-Slop Enforced)
1. Verify `workflow_type` isolation: `0` code-rescue X-ray scenes permitted if `workflow_type == 'slow_english'`.
2. Verify Faceless MG density sits inside `[0.25, 0.35]` (auto-promote or demote borderline `ENHANCE_WITH_OVERLAY` beats if outside band).
3. Reject or strip any overlay payload containing meta-tokens (`POST-EDIT`, `TELEMETRY`, `OVERLAY`, `EDIT-ONLY`) or misspelled words.
4. Verify Playwright `getBoundingClientRect()` keeps all `[data-safe='true']` foreground nodes within `x >= 56, y >= 44, right <= 1864, bottom <= 1008`.

## 3. Broadcast Safe-Zone & Brand Palette Contract
- **Palette Binding:** Inherit `--primary`, `--secondary`, `--accent`, and `--bg-dark` (`#07131d` / `#071726`) from the active channel's `CHANNEL_IDENTITY.json` / `AST_*` lock (strict `2 + 1` colors; **0 rainbow math slop**).
- **Safe-Zone Box:** Keep all `[data-safe='true']` text, badges, and chart labels inside `x >= 56, y >= 44, right <= 1864, bottom <= 1008` (`1920x1080`) with `white-space: nowrap` on pills.
- **Deterministic Clock:** Drive every visual state from `window.seekTo(t)` after `await document.fonts.ready`.
