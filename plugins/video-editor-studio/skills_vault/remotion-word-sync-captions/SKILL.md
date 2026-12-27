---
name: remotion-word-sync-captions
version: 1.0.0
roi_score: 92
workflow_scope: both
source: remotion-dev/skills (local faster-whisper word-timestamp caption engine)
---

# Whisper Word-Sync Emphasis & A1-A2 Clean Subtitles (`remotion-word-sync-captions` · v10.1 Vault Module)

> **1-Line Progressive-Disclosure Trigger:** Whisper word-sync & A1-A2 bottom subs.
> **DUAL-WORKFLOW ISOLATION SAFE (`both`):** Respects `--workflow faceless` (`>0.45s` VO trim, `25-35%` MG) AND `--workflow slow_english` (`0.15s` dialogue buffer, `0` X-rays).

## 1. Needs-First Coverage & Mapped Channels
- **5-Gate Audit Score:** **`92 / 100` (5/5 Gates PASS)**
- **Mapped Channels:** `CH_014`, `AST_001..002`, `SE`
- **Powered `v10` Broadcast Templates / Buses:** `WHISPER_WORD_SYNC_EMPHASIS`, `ANIME_CINEMATIC_SUBTITLE_BAR`

## 2. Operational Engineering Rules (100% Local / Anti-Slop Enforced)
1. Consume word timestamps directly from local `faster-whisper` JSON (`word.start`, `word.end`, `word.word`).
2. Faceless mode: highlight ONLY key technical/shock nouns in `--accent` inside editorial quote cards (never plaster bouncing TikTok captions across 100% of documentary footage!).
3. Slow English & Anime mode: render calm, legible bottom-center phrase bars (`bottom: 76px`, soft `45%` dark pill, zero aggressive word bounce) preserving A1-A2 reading comfort.
4. Run Python Spell-Check Gate across every token before Chromium render.

## 3. Broadcast Safe-Zone & Brand Palette Contract
- **Palette Binding:** Inherit `--primary`, `--secondary`, `--accent`, and `--bg-dark` (`#07131d` / `#071726`) from the active channel's `CHANNEL_IDENTITY.json` / `AST_*` lock (strict `2 + 1` colors; **0 rainbow math slop**).
- **Safe-Zone Box:** Keep all `[data-safe='true']` text, badges, and chart labels inside `x >= 56, y >= 44, right <= 1864, bottom <= 1008` (`1920x1080`) with `white-space: nowrap` on pills.
- **Deterministic Clock:** Drive every visual state from `window.seekTo(t)` after `await document.fonts.ready`.
