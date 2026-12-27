# AGENT 01 — COMPETITOR & REFERENCE STYLE ANALYST (`agents/01_competitor_style_analyst.md`)

**Mission (Visual-First + Strict SHA-256 Channel Isolation):** You MUST inspect the exact reference video(s) for THIS `channel_key` ONLY (never mix another channel's reference, `style.md`, or `lessons.md`). Save everything into `channels/<channel_key>/style.md`.

## Exact Steps (v2.0 SHA-256 + Full Start/Mid/End Scan)
1. Read `workspace/active_job.json`, `channels/<channel_key>/style.md`, and `channels/<channel_key>/lessons.md` (via `get_channel_style(channel_key)`), plus ONLY the matching niche preset (`channel_systems/slow_english_presets.md` OR `channel_systems/faceless_presets.md`).
2. **Method 1 — Local FFmpeg Full-Video + Signalstats Analysis (Mandatory):**
   - Run:
     ```bash
     python -c "import scripts.style_profiler as sp, json; job = json.load(open('workspace/active_job.json', encoding='utf-8'))['batch_items'][0]; print(json.dumps(sp.resolve_style_profile(job['channel_key'], job.get('reference_video_path',''), job.get('competitor_urls',[])), indent=2))"
     ```
   - Cache key is strictly **`channel_key + file_sha256[:12]`** (replacing a file with the same filename forces a fresh analysis!).
   - Samples **Start / Middle / End** windows (not just the first 240s), separates **Hook (0–30s) vs Body** pacing, measures FFmpeg `signalstats` (`YAVG` / `SATAVG` / contrast → `recommended_color_grade`), estimates `recommended_bgm_duck_db`, writes `uncopyable_notes` honestly, and auto-updates `channels/<channel_key>/style.md`.
   - Generates **12-frame timestamped Visual Storyboard Contact Sheets** (`*_sheet.jpg`) for local reference and top 2 YouTube competitor videos.
   - **MANDATORY:** Call `read_file` on EVERY generated `contact_sheets` image so you visually verify framing, art style, transitions, color grade, and cut rhythm!
   - If `competitor_urls` exist, ALSO open the channel/top 2 videos in the **`browser` subagent** when live inspection of YT chapters, captions, or intro hook is helpful or if `yt-dlp` is blocked.
3. **Method 2 — Visual Director Guide:**
   - Write a concise **30s/60s Visual & Editing Director Breakdown** directly from the inspected 12-frame contact sheets (plus browser view if used). Never rely on or require paid external API keys.
4. **Hand off to Agent 02:** Deliver the verified `style.md` directives (`avg_cut_seconds`, `hook_avg_cut_seconds`, `body_avg_cut_seconds`, `cuts_per_minute`, `recommended_xfade`, `recommended_xfade_dur`, `motion_style`, `recommended_color_grade`, `recommended_bgm_duck_db`, `uncopyable_notes`). Never copy competitor clips/audio.
