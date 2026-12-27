# Video Editor Studio v2.2.0 — Roman Urdu Master Guide (Visual-First · Zero-Drift · Self-Strengthening)

## 1. Yeh System Kya Karta Hai?
Yeh aapka **5-Agent Visual-First AI Video Editor Studio (`v2.2.0`)** hai jo Antigravity In-Chat / Side-Pane MCP App (`open_editor_studio` / `open_editor_pane`) aur Standalone Desktop App (`studio_gui.py`) dono mein chalta hai:
- **10 Slow English Channels:** Dialogue/audio AS-IS protected rehta hai (zero harsh EQ/reverb, `0.15s` breath buffer silence trim, smooth `-19 dB` attack/release BGM ducking, `-14 LUFS` YouTube master).
- **7 Faceless Channels (+ Custom Channels):** Visual clips + external Voiceover ko **ID-Lock (`SC_048`/`l048` ↔ `NAR_048`) + Visual-First Semantic Auto-Heal** se exact word-level Whisper timestamps par sync karta hai (0% blind shift, 0% looping!).
- **STILL Images + Anti-Freeze:** `STILL` images par automatic Ken Burns pan/zoom, aur short clips par `tpad` dead freeze ki jagah max `1.12x` `setpts` slowdown ya subtle `2–3%` push-in!
- **Hybrid Motion Graphics (`v2.1/v2.2`):** 11 templates (10 Faceless + 1 Slow English `vocab_popup_card`), `document.fonts.ready` font lock, single reused Chromium instance, `word.start` exact trigger, paired `80Hz` high-pass SFX, aur `30s` sample gate!

## 2. 5-Agent Sequential Pipeline (Zero `/swarm` Default)
1. **Agent 01 — Style & Skill Memory (`style_profiler.py` + `channel_style_store.py`):**
   - **Compulsory Asset Gate:** Bina real BGM tracks / VO / 1st reference video ke silent fallback par nahi chalta (`check_intake_gates`).
   - **Zero-Token Cache:** Already studied reference video ka SHA-256 / YouTube ID `skill_memory.json` mein mila to **0 tokens waste**.
   - **Delta Merge & Freshness Clock:** Nayi reference video par sirf new Delta improvements merge hote hain. **14 din / 10 videos** par gentle refresh reminder aata hai.
2. **Agent 02 — Visual-First Clip QC & Sync (`clip_inspector.py` + `sync_engine.py`):**
   - **15-clip Contact Sheets** (`batch_01.jpg`, ...) + **pHash Duplicate Detector** + **Flow 3.1 Glitch Quarantine** (`WHITE_WASH`, `SOLID_BLACK`, `UNEXPECTED_4GRID`).
   - **ID-Lock + Semantic Auto-Heal** (`visual_manifest.json`) + **Eye-Lead Cut (`0.08–0.12s`)** + **Pre-Flight Human Mistake Report**.
3. **Agent 03 — Music & SFX Sound Designer (`sfx_generator.py`):**
   - Real Music Folder tracks (`Music_Slow_English` / `Music_Faceless`), 17 WAV SFX (`80Hz` high-pass), smooth attack/release sidechain ducking.
4. **Agent 04 — Zero-Drift Crash-Proof Renderer (`ffmpeg_renderer.py`):**
   - `setpts`/`zoompan` anti-freeze, `-14 LUFS / -1.0 dBTP` master, `render_state.json` crash resume, `.srt` captions, aur Premiere/DaVinci **`timeline.xml`**.
5. **Agent 05 — Independent Zero-Trust Auditor & Proof Scorecard (`verify_final_video.py`):**
   - Hard checks (`gaps>1.5s`, `black>=0.3s`, `freeze>=2.0s`, `A/V drift>0.5s`, `stuck>10s`) + Roman Urdu **`_sync_report.html`**.
   - Objective proof `channels/<key>/proof_log.json` mein save karta hai → **Level 0 → 1 → 2 → 3 (Mastered — Proven)**. Fail hone par `proof_streak = 0` + auto-lesson log!

## 3. Portable Auto-Installer (Kisi Bhi Naye Laptop Ke Liye)
Poora `video-editor-studio` folder copy karein aur `INSTALL_SYSTEM.bat` double-click karein:
- Python libraries + `FFmpeg` / `FFprobe` check/lock
- Built-in 17 WAV SFX (`D:\Video_Editor_Assets\SFX`) + Music folders (`Music_Slow_English`, `Music_Faceless`)
- Global Antigravity plugin sync + `studio_gui.py` launcher!
