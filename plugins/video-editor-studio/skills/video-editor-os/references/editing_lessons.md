# Editing Lessons (APPEND ONLY — Never Overwrite or Delete Old Rules)

## global
- L1 Provided narration and Slow English dialogue are kept AS-IS. Aggressive audio "cleaning" or heavy EQ/reverb made voices metallic/distorted. Never process voice beyond clean volume safety; only duck background music (`-18 dB` to `-22 dB`).
- L2 Always check microphone/source quality before blaming the edit if echo/hiss exists.
- L3 Never cut letters or half-words when trimming pauses; preserve safety margins (`>= 0.08s`).
- L4 If narration is re-recorded/replaced, re-sync existing clips to the new VO duration cleanly instead of regenerating assets.
- L5 Always explicitly lock target resolution (`1080p` vs `4K`) and FPS (`60fps` smooth motion vs `30fps`) in `edit_recipe.json`.
- L6 Vary motion styles subtly (`kenburns_in`, `kenburns_out`, `pan_left`, `pan_right`) so long videos never feel like choppy stop-motion.
- L7 Avoid clutter overlays (unwanted vignettes, corner info bars, tiny progress bars) unless required by the channel preset.
- L8 Subtitles (`.srt` burn-in) should only be enabled per user/channel preference (`enable_captions`).
- L9 Render large compilations (60–350 clips) in safe chunks (12 clips/chunk) to prevent RAM stalls, and never overwrite previous renders (`Edit-01`, `Edit-02`, ...).
- L10 Competitor Style Profiles are optional helpers: editing MUST work seamlessly with Both (YT + Local Ref), Either One alone, or Channel Defaults alone.
- [2026-12-06] L11 When clips_dir points to a single long (>120s) assembled .mp4 file instead of a clips folder, split it into sequential ~75-80s segments (concat -c copy, no xfade overlap) instead of rendering 1 giant segment (prevents 600s FFmpeg timeout) or looping 3.5s clips. Also use fast -ss seeking for 4-frame QC preview sheets on long 60fps videos.
