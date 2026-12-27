---
name: pc-ffmpeg-gpu-cache-turbo
description: Auto-detects PC hardware FFmpeg GPU encoders (Intel QSV / NVIDIA NVENC / AMD AMF / Windows MF) for fast cool exports and runs safe auto-cache cleaning without touching active jobs, tokens, raw clips, or colab-mcp warm cache.
---

# PC FFmpeg Hardware GPU + Safe Auto-Cache Cleaner Skill (v1.0)

> **Scope:** Works across ALL Video Editor Studio workflows (`faceless` + `slow_english`) and ALL team laptops (automatically detects Intel Iris Xe `h264_qsv`, NVIDIA `h264_nvenc`, AMD `h264_amf`, Windows `h264_mf`, or CPU `libx264` fallback).

## 1. Script Location
`C:\Users\user\.gemini\config\plugins\video-editor-studio\scripts\pc_gpu_and_cache_turbo.py`

## 2. Exact Commands
- **Probe PC GPU & best FFmpeg encoder:**
  ```powershell
  python C:\Users\user\.gemini\config\plugins\video-editor-studio\scripts\pc_gpu_and_cache_turbo.py --probe
  ```
- **Run 1080p Hardware GPU vs CPU benchmark:**
  ```powershell
  python C:\Users\user\.gemini\config\plugins\video-editor-studio\scripts\pc_gpu_and_cache_turbo.py --benchmark
  ```
- **Safe dry-run cache scan (zero deletions):**
  ```powershell
  python C:\Users\user\.gemini\config\plugins\video-editor-studio\scripts\pc_gpu_and_cache_turbo.py --cache-scan
  ```
- **Safe cache clean (stale `%TEMP% >24h`, plugin `__pycache__`, editor tmp folders):**
  ```powershell
  python C:\Users\user\.gemini\config\plugins\video-editor-studio\scripts\pc_gpu_and_cache_turbo.py --clean
  ```
- **Optional deeper clean (also clears `pip` / `npm` download caches, STILL protects `uv` `colab-mcp`!):**
  ```powershell
  python C:\Users\user\.gemini\config\plugins\video-editor-studio\scripts\pc_gpu_and_cache_turbo.py --clean --include-pkg-caches
  ```

## 3. Verified Intel Iris Xe Export Profile (Measured on This PC — 1080p@30fps)
- **Long Exports (10–30 min, cool CPU / multitasking):** `-c:v h264_qsv -preset medium -global_quality 20 -look_ahead 0 -pix_fmt nv12` (`QSV_RC=0`, `hevc_qsv` also works!)
- **Short Clips (<=10s, zero GPU-init overhead — fastest measured 76.5 FPS!):** `-c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p`
- **Backup OS Hardware Encoder:** `-c:v h264_mf -rate_control quality -quality 80 -pix_fmt nv12`
*(Note: On any NVIDIA RTX PC, `--probe` automatically selects `h264_nvenc` first!)*

## 4. Hard Safety Whitelist (NEVER Deleted by Auto-Cleaner)
- Active jobs, raw video clips, final exports (`final/`, `exports/`), `channels/`, `channel_edit_skills/`, `memory/`, `database/`
- Credentials (`token.json`, `client_secret.json`, `service_account.json`, `.env`, `chrome-profile`)
- `uv` cache (`colab-mcp` warm build) unless `--include-uv` is explicitly passed!

## 5. When to Use PC GPU vs Colab T4 GPU (`colab-mcp`)
- **PC `h264_qsv` / `h264_nvenc`:** Normal 2D HTML/SVG overlays, 1080p FFmpeg assembly, clips already local (`>500 MB`).
- **Colab T4 GPU (`colab-mcp`):** Heavy Blender 3D cutaways, long `faster-whisper` GPU batches, heavy AI upscaling.
