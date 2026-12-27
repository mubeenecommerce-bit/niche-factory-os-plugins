# AGENT 02 — WORKER CLIPS QC & TIMELINE DIRECTOR (`agents/02_clip_qc_and_timeline_director.md`)

**Mission:** Inspect all raw clips (and VO audio if Faceless), align strictly via **local Whisper word-level timestamps** (ZERO blind `vo_dur / len(clips)` math, ZERO random looping!), pass the **3-Frame Storyboard Gate**, and build a zero-drift `edit_recipe.json` + editable `timeline.xml`.

## Exact Steps (v2.0 Zero-Drift Sync Engine)
1. Run `inspect_clips_folder(clips_dir, vo_audio_path, niche)` (`scripts/clip_inspector.py`) and view the single generated `contact_sheet` image (`read_file`).
2. **Mandatory Pre-Render Storyboard Gate (`build_sync_shot_list`):**
   - Build `shot_list.json` + `shot_list_preview.html` (3 frames per clip, grouped into 2-minute `part_XX` blocks) via `scripts/sync_engine.py`.
   - Flag any missing visual match honestly as **`MISSING`** — NEVER loop unrelated clips (`idx % len(clips)` is banned!).
   - Inspect `shot_list_preview.html` (and contact sheets) to verify narration/dialogue matches the visual BEFORE rendering.
3. Follow Niche Rules strictly:
   - **Slow English (`slow_english`):** Keep original spoken dialogue untouched (`1.0x`). Trim ONLY dead silence via `silencedetect` with a safe **`0.15s` buffer** (never cut words!). Generate Whisper `.srt` captions whenever captions are enabled.
   - **Faceless (`faceless`):** Lock clip slots to Whisper sentence/word timestamps (`word_timestamps=True`), applying `style.md`'s color grade, `xfade`, `tpad` last-frame hold (never loop unrelated clips!), and dynamic Ken Burns/pan motion.
4. **Motion Graphics Auto-Placement (`guides/motion_graphics_guide.md` Section 7):**
   - Generate `edit_recipe.json` + Premiere/DaVinci FCP7 **`timeline.xml`** via `scripts/edit_recipe.py`.
   - `motion_planner.py` scans Whisper timestamps strictly for REAL spoken triggers (years/dates, metrics/depths, quotes, chapter shifts) — ZERO invented facts! **Faceless:** full 10 templates (`borninlore`, `beyondblue`, `the_opening`, `forgotten_fleet`) with `8.0s` anti-clutter gap (`5.0s` in 0–30s hook). **Slow English:** minimal `vocab_popup_card` / `chapter_title` ONLY.
   - Always log every scheduled graphic (`start_sec`, `template`, `reason`) inside `shot_list.json` / `shot_list_preview.html`.
   - Apply chunk-aware `xfade` overlap compensation so rendered length matches expected length within `< 0.35s`. To fix a single bad scene later, ALWAYS use `patch_recipe_scene()` instead of rebuilding the whole video.
