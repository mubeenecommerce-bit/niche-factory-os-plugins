---
name: agents-ffmpeg-loudnorm-mastering
version: 1.0.0
roi_score: 98
workflow_scope: both
source: iamaanahmad/agents-video-editing-skills (FFmpeg broadcast audio engineering)
---

# EBU R128 -14.0 LUFS Two-Pass Audio & Sidechain Mastering (`agents-ffmpeg-loudnorm-mastering` · v10.1 Vault Module)

> **1-Line Progressive-Disclosure Trigger:** -14 LUFS mastering, 80Hz HPF & ducking.
> **DUAL-WORKFLOW ISOLATION SAFE (`both`):** Respects `--workflow faceless` (`>0.45s` VO trim, `25-35%` MG) AND `--workflow slow_english` (`0.15s` dialogue buffer, `0` X-rays).

## 1. Needs-First Coverage & Mapped Channels
- **5-Gate Audit Score:** **`98 / 100` (5/5 Gates PASS)**
- **Mapped Channels:** `ALL`, `SE`
- **Powered `v10` Broadcast Templates / Buses:** `SUBTLE_AUDIO_WAVEFORM_TAPE`, `MASTER_AUDIO_BUS`

## 2. Operational Engineering Rules (100% Local / Anti-Slop Enforced)
1. Apply `highpass=f=80` on VO/dialogue and micro-SFX buses to eliminate low-end mud.
2. Workflow-isolated BGM ducking: Faceless (`FACELESS_MUSIC_DIR`) sidechain-ducks `-20.0 dB` under VO; Slow English (`SLOW_ENGLISH_MUSIC_DIR`) ducks `-19.0 dB` under native clip dialogue.
3. Micro-SFX hits (`sfx_cue`) sit cleanly at `-18.0 dB` — supportive texture, never startling.
4. Run two-pass `loudnorm=I=-14.0:TP=-1.0:LRA=11` and verify final integrated loudness within `[-14.5, -13.5] LUFS` via `ffprobe`/EBU R128 meter.

## 3. Broadcast Safe-Zone & Brand Palette Contract
- **Palette Binding:** Inherit `--primary`, `--secondary`, `--accent`, and `--bg-dark` (`#07131d` / `#071726`) from the active channel's `CHANNEL_IDENTITY.json` / `AST_*` lock (strict `2 + 1` colors; **0 rainbow math slop**).
- **Safe-Zone Box:** Keep all `[data-safe='true']` text, badges, and chart labels inside `x >= 56, y >= 44, right <= 1864, bottom <= 1008` (`1920x1080`) with `white-space: nowrap` on pills.
- **Deterministic Clock:** Drive every visual state from `window.seekTo(t)` after `await document.fonts.ready`.
