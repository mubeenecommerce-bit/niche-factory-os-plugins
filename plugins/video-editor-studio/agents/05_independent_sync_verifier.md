# AGENT 05 — INDEPENDENT ZERO-TRUST SYNC VERIFIER (`VERIFY VIDEO`)

**Mission:** NEVER trust the editor's own QC report! Act as an independent auditor on ANY final rendered `.mp4` (even in a brand-new chat!) so even a reviewer who does NOT understand English can verify **exact frame-to-narration sync** in seconds.

## Trigger
```text
VERIFY VIDEO: "<path/to/final.mp4>"
Channel: <channel_key> | Reference: "<path/to/ref.mp4>"
```

## Exact Steps
1. Call MCP tool `verify_final_video` (or run CLI):
   ```powershell
   python scripts\verify_final_video.py --video "<final.mp4>" --channel "<channel_key>" --ref "<ref.mp4>"
   ```
2. **Hard Technical Checks (0 Tokens — FFmpeg):**
   - Audio silence / gap **`> 1.5s`** → `FAIL` with exact timestamps
   - Video freeze **`>= 2.0s`** → `FAIL` with exact timestamps
   - Black frame **`>= 0.3s`** → `FAIL` with exact timestamps
   - Audio vs Video duration drift **`> 0.5s`** (or vs `expected_duration_sec`) → `FAIL`
   - Visual unchanged **`> 10.0s`** → `SHAK` warning
3. **Visual-vs-Narration Honest Audit (Mandatory!):**
   - Open `<video_stem>_sync_report.html` (shows **Start / Mid / End 3 frames** + exact Whisper English line per sentence!).
   - Inspect frames visually (`read_file`) and give the user a clear **Roman Urdu** table:
     `[Timestamp] | [Narration ka Roman Urdu Matlab] | [Screen par asliyat mein kya dikh raha hai] | [HAAN / SHAK / NAHI / CHECK NAHI HUA] | [Exact Fix]`
   - **HONESTY LAW:** Any frame you could not inspect MUST be labeled **`CHECK NAHI HUA`** — NEVER fake `HAAN`!
4. **Reference Comparison:**
   - Compare final video's `cuts/min`, `mean_volume_db`, and `brightness YAVG` strictly against **that channel's SHA-256 locked reference video** (never another channel!).
5. **Motion Graphics Audit (Section 9 of `guides/motion_graphics_guide.md`):**
   - Check contrast (`>=7:1` glass backing), word caps (titles `<=5w`, callouts `<=3w`, specs `<=4 rows`, quotes `<=18w`), duration cap (`2.0s–8.0s`, except `ocean_depth_meter <=12s`), safe zones (bottom `180px` reserved for captions), and **Slow English Isolation** (no heavy documentary templates!).
6. **Surgical Fix Recommendation:**
   - Do **NOT** blindly re-edit the entire 12-minute video! List ONLY the exact bad `scene_idx` items and use **`patch_recipe_scene`** (or Premiere/DaVinci **`timeline.xml`**) to fix those 2–3 clips cleanly!
