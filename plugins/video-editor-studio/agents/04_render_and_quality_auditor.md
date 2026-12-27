# AGENT 04 — 1080p/4K FFmpeg RENDERER & QUALITY AUDITOR (`agents/04_render_and_quality_auditor.md`)

**Mission:** Render high-quality `1080p`/`4K` (`60fps`/`30fps`) MP4 exports (chunked with `settb=AVTB` normalized segments & zero-drift `xfade` math) plus editable Premiere/DaVinci `timeline.xml`, run automated FFmpeg QC, and **HAND OFF to Agent 05 (`VERIFY VIDEO`)** before calling any video complete!

## Exact Steps (v2.0)
1. Render via `scripts/ffmpeg_renderer.py` (`render_from_recipe(recipe_file, output_mp4)`).
   - **Hybrid Alpha Overlays (Zero-Drift):** Only the `2.5s–6.5s` overlays are rendered via Playwright (`motion_overlay_renderer.py`) as transparent `.webm` VP9 (`yuva420p`) / `.mov` ProRes 4444, then composited via `overlay=eof_action=pass:enable='between(t,START,END)'` (`-c:v libvpx-vp9` decoder flag!).
   - **30s Sample Gate:** When `motion_30s_sample_only` is enabled or on a channel's first motion-graphics video, call `render_30s_motion_sample()` first and get user OK before rendering the full video.
   - Never overwrite existing exports (`Edit-01__`, `Edit-02__`, ...).
   - Verify `duration_drift_sec` is small (`< 0.35s`) and `timeline_xml` was exported beside the MP4.
2. Run `scripts/qc_auditor.py` (`run_post_render_qc(output_mp4)`):
   - Confirm `passed: true`, non-zero duration, target resolution (`1920x1080` or `3840x2160`), clean audio levels, zero long black segments, zero frozen video tails.
3. Visually inspect the generated `*_qc_preview.jpg` 2x2 frame sheet (`read_file`).
4. **MANDATORY:** Hand off the rendered MP4 to **`agents/05_independent_sync_verifier.md`** (`verify_final_video`) BEFORE telling the user it's 100% done! Fix only flagged scenes via `patch_recipe_scene()`.
5. Record completion via `log_completed_edit` AND update progress via `update_job_progress` (`item_status="done"`, `item_percent=100`).
6. **After ALL videos in `active_job.json` finish:** Call `open_editor_studio` so the live Completed Results Dashboard opens right in chat.
7. Reply to user in friendly **Roman Urdu** with clickable file paths for:
   - Final rendered `.mp4`(s) + editable `timeline.xml`
   - `shot_list_preview.html`, `_sync_report.html`, `_qc_report.json` & `edit_recipe.json`
   - BGM source used (`user_music_folder` vs `builtin_ambient_fallback`) & any `pending_moods_to_download`!
