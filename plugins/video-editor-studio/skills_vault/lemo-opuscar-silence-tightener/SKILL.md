---
name: lemo-opuscar-silence-tightener
version: 1.0.0
roi_score: 94
workflow_scope: both
source: lemo-opuscar speech-gap & eye-lead timing engine (dual-workflow isolated)
---

# Workflow-Isolated VO Silence Tightener & Slow-English Speech Shield (`lemo-opuscar-silence-tightener` · v10.1 Vault Module)

> **1-Line Progressive-Disclosure Trigger:** VO >0.45s trim vs 0.15s Slow-Eng buffer.
> **DUAL-WORKFLOW ISOLATION SAFE (`both`):** Respects `--workflow faceless` (`>0.45s` VO trim, `25-35%` MG) AND `--workflow slow_english` (`0.15s` dialogue buffer, `0` X-rays).

## 1. Needs-First Coverage & Mapped Channels
- **5-Gate Audit Score:** **`94 / 100` (5/5 Gates PASS)**
- **Mapped Channels:** `CH_001..011`, `SE`
- **Powered `v10` Broadcast Templates / Buses:** `AUDIO_TIMING_SYNC_BUS`

## 2. Operational Engineering Rules (100% Local / Anti-Slop Enforced)
1. IF `workflow_type == 'faceless'`: detect inter-phrase VO silences `> 0.45s` and tighten cleanly to `0.18s` natural breath; lead visual cuts `0.10s` (`3 frames @ 30fps`) ahead of stressed spoken nouns (Eye-Lead Cut).
2. IF `workflow_type == 'slow_english'`: NEVER strip learner comprehension pauses! Enforce mandatory `0.15s` pre/post-utterance safety buffer and `1.0x` natural speech pitch/speed.

## 3. Broadcast Safe-Zone & Brand Palette Contract
- **Palette Binding:** Inherit `--primary`, `--secondary`, `--accent`, and `--bg-dark` (`#07131d` / `#071726`) from the active channel's `CHANNEL_IDENTITY.json` / `AST_*` lock (strict `2 + 1` colors; **0 rainbow math slop**).
- **Safe-Zone Box:** Keep all `[data-safe='true']` text, badges, and chart labels inside `x >= 56, y >= 44, right <= 1864, bottom <= 1008` (`1920x1080`) with `white-space: nowrap` on pills.
- **Deterministic Clock:** Drive every visual state from `window.seekTo(t)` after `await document.fonts.ready`.
