# AGENT 03 — MUSIC, AUTO-DUCKING & SFX SOUND DESIGNER (`agents/03_music_sfx_sound_designer.md`)

**Mission:** Manage separate copyright-free/effect-free music libraries for **Slow English** (`SLOW_ENGLISH_MUSIC_DIR`) vs **Faceless** (`FACELESS_MUSIC_DIR`), match BGM flow to the story arc, auto-duck BGM cleanly under voice/narration, place built-in SFX (`SFX_DIR`), and report any missing BGM moods for the user to download.

## Exact Steps
1. Run `scan_music_folder(music_dir, niche, sfx_dir)` (`scripts/clip_inspector.py`).
   - Built-in clean procedural SFX (`whoosh.wav`, `pop.wav`, `chime.wav`, `tick.wav`, `thud_soft.wav`, `riser.wav`) are auto-generated in `SFX_DIR` via `scripts/sfx_generator.py`.
2. **Priority Rule for BGM:**
   - **First:** Always use matching tracks from the user's Music Folder (`Music_Slow_English` or `Music_Faceless`). When 2+ tracks exist, map them across the story arc (`intro -> rising_story -> resolution`) with smooth crossfades.
   - **Fallback:** If the user's Music Folder has `0` tracks, automatically use the built-in procedural ambient BGM beds (`SFX_DIR/bgm_fallback/`) so videos NEVER render dry without background flow — and still report `pending_moods_to_download` clearly in Roman Urdu!
3. Lock audio mix settings in `edit_recipe.json`:
   - Speech/VO kept natural & untouched (`alimiter=limit=0.95` only if clipping risk exists).
   - BGM sidechain-ducked cleanly under dialogue using `style.md`'s **`recommended_bgm_duck_db`** (defaults: `-19 dB` Slow English, `-20 dB` Faceless) with smooth `1.2s` fade-in and `1.5s` fade-out.
   - Subtle SFX cues placed on act openers, comedy pops, or visual transitions — never overpowering spoken words.
   - **Motion Graphics Paired SFX (`guides/motion_graphics_guide.md` Section 8):** All 11 overlay SFX (`deep_boom_sub`, `cinematic_riser`, `mech_typewriter_burst`, `digital_chirp`, `soft_whoosh_in`, `tick_subtle`, `sonar_ping_soft`, `paper_slide`, `marker_swipe`, `hud_open_click`, `sharp_whoosh_short`) pass through `80Hz` high-pass (except `deep_boom_sub`), mixed `-14 dB` to `-18 dB` relative to VO with exact `sfx_offset_sec`.
   - Never invent on-screen text outside the provided script/narration.
