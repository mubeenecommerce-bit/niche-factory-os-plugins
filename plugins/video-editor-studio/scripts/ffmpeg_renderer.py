"""Chunked High-Quality 1080p FFmpeg Render Engine (Filter-Script Safe, Zero Command-Limit Crashes)."""

from __future__ import annotations

import json
import os
import shutil
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import media_tools as mt  # noqa: E402
import motion_overlay_renderer as mor  # noqa: E402

COLOR_FILTERS: dict[str, str] = {
    "warm_clean": "eq=contrast=1.04:saturation=1.06:brightness=0.01,unsharp=3:3:0.35",
    "vibrant_clean": "eq=contrast=1.06:saturation=1.10,unsharp=3:3:0.45",
    "warm_low_calm": "eq=contrast=1.03:saturation=0.95:brightness=-0.01,unsharp=3:3:0.25",
    "cool_deep_blue": "eq=contrast=1.07:saturation=1.04,colorbalance=bs=0.05:bm=0.03",
    "archival_warm": "eq=contrast=1.05:saturation=0.88,colorbalance=rs=0.04:gs=0.02",
    "high_contrast": "eq=contrast=1.10:saturation=1.06,unsharp=3:3:0.45",
    "moody_slate": "eq=contrast=1.08:saturation=0.92:brightness=-0.02",
    # v6.0 Low-Priority Flow White-Dot Killer & Channel-Exact Filmic Grades
    "forgotten_fleet_v6": "scale=iw*1.04:ih*1.04,crop=1920:1080,eq=saturation=0.84:gamma=1.02,noise=alls=6:allf=t+u",
    "beyond_the_blue_v6": "eq=saturation=0.78:gamma=1.12,curves=all='0/0.086 0.5/0.52 1/1',noise=alls=5:allf=t+u",
    "born_in_lore_v6": "eq=contrast=1.08:gamma=0.90,vignette=PI/6,noise=alls=5:allf=t+u",
    "the_opening_v6": "scale=iw*1.06:ih*1.06,crop=1920:1080,eq=saturation=0.68:gamma=1.18:contrast=0.98,noise=alls=5:allf=t+u",
    "lost_motors_v6": "scale=iw*1.04:ih*1.04,crop=1920:1080,eq=saturation=0.82:contrast=1.05,noise=alls=6:allf=t+u",
    "grim_history_v6": "eq=saturation=0.92:contrast=1.04,noise=alls=4:allf=t+u",
}

CHANNEL_LOW_PRIORITY_POLISH: dict[str, dict[str, Any]] = {
    "forgotten_fleet": {"filter_key": "forgotten_fleet_v6", "tail_trim_sec": 1.0, "crop_scale": 1.04, "grain_pct": 2.0, "split_two_cuts": True, "target_cut_sec": 4.2},
    "beyond_the_blue": {"filter_key": "beyond_the_blue_v6", "tail_trim_sec": 1.0, "crop_scale": 1.02, "grain_pct": 2.0, "split_two_cuts": False, "target_cut_sec": 5.5, "min_shadow_luma": 22},
    "born_in_lore": {"filter_key": "born_in_lore_v6", "tail_trim_sec": 1.8, "crop_scale": 1.03, "grain_pct": 1.8, "split_two_cuts": True, "target_cut_sec": 2.8, "auto_bright_luma_cap": 130},
    "the_opening": {"filter_key": "the_opening_v6", "tail_trim_sec": 1.0, "crop_scale": 1.06, "grain_pct": 2.0, "split_two_cuts": True, "target_cut_sec": 4.2},
}


def split_clip_two_cuts(scene: dict[str, Any], tail_trim_sec: float = 1.5, target_cut_sec: float = 2.8, punch_scale: float = 1.28) -> list[dict[str, Any]]:
    """v6.0 Zero-Credit 1-Clip -> 2-Cut Smart Auto-Splitter (Cut A: 1.0x Wide, Cut B: 1.28x Punch-In)."""
    raw_dur = float(scene.get("clip_raw_duration") or scene.get("duration") or 6.0)
    clean_dur = max(2.2, raw_dur - max(0.0, tail_trim_sec))
    if clean_dur < 4.4:
        return [scene]
    cut_a_dur = round(min(target_cut_sec, clean_dur * 0.5), 3)
    cut_b_dur = round(min(target_cut_sec, clean_dur - cut_a_dur), 3)
    cut_a = {**scene, "duration": cut_a_dur, "trim_start": float(scene.get("trim_start", 0.0)), "cut_role": "A_WIDE_1.0x", "crop_scale": 1.0}
    cut_b = {**scene, "duration": cut_b_dur, "trim_start": float(scene.get("trim_start", 0.0)) + cut_a_dur, "cut_role": f"B_PUNCH_{punch_scale:.2f}x", "crop_scale": punch_scale, "motion": "punch_zoom"}
    return [cut_a, cut_b]


def _escape_ffmpeg_path(p: str) -> str:
    return p.replace("\\", "/").replace(":", "\\:")


def _render_normalized_segment(
    scene: dict[str, Any],
    out_mp4: Path,
    width: int,
    height: int,
    fps: int,
    color_grade: str,
    ffmpeg: str,
) -> None:
    dur = max(0.5, float(scene["duration"]))
    trim_s = float(scene.get("trim_start", 0.0))
    hold_pad = max(0.0, float(scene.get("hold_pad_sec", 0.0)))
    raw_d = float(scene.get("clip_raw_duration") or 0.0)
    is_still = bool(scene.get("is_still_image", False))
    grade = COLOR_FILTERS.get(color_grade, COLOR_FILTERS["warm_clean"])
    motion = scene.get("motion", "subtle_zoom")

    # LAW 4: BAN DEAD FREEZES! Replace static tpad freeze with:
    #   - Subtle setpts slowdown (capped at 1.12x max) for short silent video clips
    #   - Continuous gentle 2-3% Ken Burns push-in (zoompan) so padded tails & STILL images NEVER freeze!
    use_alive_tail = (hold_pad > 0.05 and not scene.get("has_audio")) or is_still
    slow_factor = 1.0
    rem_pad = hold_pad
    if not is_still and hold_pad > 0.05 and not scene.get("has_audio"):
        avail_d = max(0.25, raw_d - trim_s) if raw_d > 0.0 else max(0.25, dur - hold_pad)
        slow_factor = min(1.12, max(1.0, dur / avail_d))
        stretched_d = avail_d * slow_factor
        rem_pad = max(0.0, dur - stretched_d)

    setpts_prefix = f"setpts={slow_factor:.4f}*PTS," if slow_factor > 1.005 else ""
    pad_filter = f",tpad=stop_mode=clone:stop_duration={rem_pad:.3f}" if (not is_still and rem_pad > 0.03) else ""

    frames = max(15, int(round(dur * fps)))
    if use_alive_tail and motion not in ("kenburns_in", "kenburns_out", "punch_zoom", "tension_push", "slow_push"):
        motion = "kenburns_in"

    if is_still:
        # STILL image -> guaranteed smooth Ken Burns motion using monotonic `on` frame index
        z_step_s = round(0.08 / max(frames, 1), 6)
        if motion == "kenburns_out":
            z_expr = f"max(1.001,1.10-{z_step_s}*on)"
        else:
            z_expr = f"min(1.0+{z_step_s}*on,1.10)"
        vf = (
            f"scale={width*2}:{height*2}:force_original_aspect_ratio=increase,"
            f"crop={width*2}:{height*2},"
            f"zoompan=z='{z_expr}':d={frames}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps},"
            f"{grade},fps={fps},settb=AVTB,setpts=PTS-STARTPTS,format=yuv420p,setsar=1"
        )
    elif motion in ("kenburns_in", "punch_zoom", "tension_push", "slow_push"):
        # Use monotonic `on` frame index (NOT `zoom`, which resets every frame when d=1!) so tpad tails keep moving!
        z_gain = 0.12 if (hold_pad > 0.05 or motion == "punch_zoom") else 0.06
        z_step = round(z_gain / max(frames, 1), 6)
        vf = (
            f"{setpts_prefix}scale={width*2}:{height*2}:force_original_aspect_ratio=increase,"
            f"crop={width*2}:{height*2}{pad_filter},"
            f"zoompan=z='min(1.0+{z_step}*on,1.16)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps},"
            f"{grade},fps={fps},settb=AVTB,setpts=PTS-STARTPTS,format=yuv420p,setsar=1"
        )
    elif motion == "kenburns_out":
        z_gain = 0.12 if hold_pad > 0.05 else 0.06
        z_step = round(z_gain / max(frames, 1), 6)
        vf = (
            f"{setpts_prefix}scale={width*2}:{height*2}:force_original_aspect_ratio=increase,"
            f"crop={width*2}:{height*2}{pad_filter},"
            f"zoompan=z='max(1.001,1.14-{z_step}*on)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps},"
            f"{grade},fps={fps},settb=AVTB,setpts=PTS-STARTPTS,format=yuv420p,setsar=1"
        )
    elif motion == "pan_left":
        pan_w = int(round(width * 1.12))
        pan_h = int(round(height * 1.12))
        vf = (
            f"{setpts_prefix}scale={pan_w}:{pan_h}:force_original_aspect_ratio=increase,"
            f"crop={width}:{height}:x='(iw-{width})*(1-min(1,t/{dur:.3f}))':y='(ih-{height})/2',"
            f"fps={fps},{grade}{pad_filter},fps={fps},settb=AVTB,setpts=PTS-STARTPTS,format=yuv420p,setsar=1"
        )
    elif motion == "pan_right":
        pan_w = int(round(width * 1.12))
        pan_h = int(round(height * 1.12))
        vf = (
            f"{setpts_prefix}scale={pan_w}:{pan_h}:force_original_aspect_ratio=increase,"
            f"crop={width}:{height}:x='(iw-{width})*min(1,t/{dur:.3f})':y='(ih-{height})/2',"
            f"fps={fps},{grade}{pad_filter},fps={fps},settb=AVTB,setpts=PTS-STARTPTS,format=yuv420p,setsar=1"
        )
    else:
        vf = (
            f"{setpts_prefix}scale={width}:{height}:force_original_aspect_ratio=decrease,"
            f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,"
            f"fps={fps},{grade}{pad_filter},fps={fps},settb=AVTB,setpts=PTS-STARTPTS,format=yuv420p,setsar=1"
        )

    cmd = [ffmpeg, "-y"]
    if is_still:
        cmd.extend(["-loop", "1", "-t", f"{dur:.3f}", "-i", scene["clip_path"]])
    else:
        if scene.get("loop_if_shorter"):
            cmd.extend(["-stream_loop", "-1"])
        cmd.extend(["-ss", f"{trim_s:.3f}", "-t", f"{dur:.3f}", "-i", scene["clip_path"]])

    if scene.get("has_audio"):
        # Lesson L1: Audio Protection Lock — preserve clean dialogue AS-IS (zero harsh highpass/distortion; gentle limiter only if clipping)
        af = "aresample=48000,aformat=channel_layouts=stereo,alimiter=limit=0.95" if scene.get("needs_limiter") else "aresample=48000,aformat=channel_layouts=stereo"
        cmd.extend([
            "-vf", vf,
            "-af", af,
            "-ac", "2", "-ar", "48000",
            "-r", str(fps), "-video_track_timescale", "90000",
            "-c:v", "libx264", "-preset", "fast", "-crf", "17",
            "-c:a", "aac", "-b:a", "192k",
            "-t", f"{dur:.3f}",
            str(out_mp4),
        ])
    else:
        cmd.extend([
            "-f", "lavfi", "-t", f"{dur:.3f}", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
            "-map", "0:v:0", "-map", "1:a:0",
            "-vf", vf,
            "-r", str(fps), "-video_track_timescale", "90000",
            "-c:v", "libx264", "-preset", "fast", "-crf", "17",
            "-c:a", "aac", "-b:a", "192k",
            "-t", f"{dur:.3f}",
            str(out_mp4),
        ])

    res = mt.run_proc(cmd, timeout=max(600, int(dur * 6)))
    if res.returncode != 0 or not out_mp4.is_file():
        raise RuntimeError(f"FFmpeg segment render failed ({scene['clip_path']}): {res.stderr[-600:]}")


def _xfade_chunk(
    seg_paths: list[Path],
    seg_durs: list[float],
    xfade_style: str,
    xfade_dur: float,
    keep_audio: bool,
    out_mp4: Path,
    work_dir: Path,
    ffmpeg: str,
) -> float:
    if len(seg_paths) == 1:
        shutil.copy2(seg_paths[0], out_mp4)
        return seg_durs[0]

    lines: list[str] = []
    cur_v = "0:v"
    cur_a = "0:a"
    offset = max(0.1, seg_durs[0] - xfade_dur)
    total_dur = seg_durs[0]

    for i in range(1, len(seg_paths)):
        next_v = f"{i}:v"
        out_v = f"v{i}"
        lines.append(f"[{cur_v}][{next_v}]xfade=transition={xfade_style}:duration={xfade_dur:.3f}:offset={offset:.3f}[{out_v}]")
        cur_v = out_v

        if keep_audio:
            next_a = f"{i}:a"
            out_a = f"a{i}"
            lines.append(f"[{cur_a}][{next_a}]acrossfade=d={xfade_dur:.3f}[{out_a}]")
            cur_a = out_a

        step_gain = max(0.1, seg_durs[i] - xfade_dur)
        offset += step_gain
        total_dur += step_gain

    cmd = [ffmpeg, "-y"]
    for sp in seg_paths:
        cmd.extend(["-i", str(sp)])
    cmd.extend(["-filter_complex", ";".join(lines), "-map", f"[{cur_v}]"])
    if keep_audio:
        cmd.extend(["-map", f"[{cur_a}]", "-c:a", "aac", "-b:a", "192k"])
    else:
        cmd.append("-an")
    cmd.extend(["-c:v", "libx264", "-preset", "fast", "-crf", "17", str(out_mp4)])

    res = mt.run_proc(cmd, timeout=900)
    if res.returncode != 0 or not out_mp4.is_file():
        raise RuntimeError(f"FFmpeg xfade chunk failed: {res.stderr[-600:]}")
    return total_dur


def render_from_recipe(recipe_or_path: dict[str, Any] | str | Path, output_mp4: str | Path) -> dict[str, Any]:
    if isinstance(recipe_or_path, (str, Path)):
        recipe = json.loads(Path(recipe_or_path).read_text(encoding="utf-8"))
    else:
        recipe = recipe_or_path

    out_path = Path(output_mp4)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    work_dir = out_path.parent / f"_work_{out_path.stem}"
    work_dir.mkdir(parents=True, exist_ok=True)
    state_file = out_path.parent / "render_state.json"

    ffmpeg = mt.find_ffmpeg()
    width = int(recipe.get("width", 1920))
    height = int(recipe.get("height", 1080))
    fps = int(recipe.get("fps", 30))
    grade = recipe.get("color_grade", "warm_clean")
    scenes = recipe.get("scenes", [])
    niche = recipe.get("niche", "slow_english")
    keep_clip_audio = niche == "slow_english"
    target_lufs = float(recipe.get("target_lufs", -14.0))
    target_tp = float(recipe.get("target_tp", -1.0))

    # LAW 5: Crash-Proof Chunk Resume (workspace/render_state.json + per-job render_state.json)
    state: dict[str, Any] = {"output_mp4": str(out_path), "segments_done": [], "chunks_done": [], "status": "running"}
    if state_file.is_file():
        try:
            old_st = json.loads(state_file.read_text(encoding="utf-8"))
            if old_st.get("output_mp4") == str(out_path) and old_st.get("total_scenes") == len(scenes):
                state = old_st
                state["status"] = "resumed"
        except Exception:
            pass
    state["total_scenes"] = len(scenes)
    state_file.write_text(json.dumps(state, indent=2), encoding="utf-8")

    render_succeeded = False
    try:
        # 1. Normalize each clip segment cleanly (skip already-done segments on crash resume!)
        seg_paths: list[Path] = []
        seg_durs: list[float] = []
        segs_done_set = set(state.get("segments_done", []))
        resumed_segments = 0
        for idx, sc in enumerate(scenes, start=1):
            sp = work_dir / f"seg_{idx:04d}.mp4"
            if idx in segs_done_set and sp.is_file() and sp.stat().st_size > 1000:
                resumed_segments += 1
            else:
                _render_normalized_segment(sc, sp, width, height, fps, grade, ffmpeg)
                segs_done_set.add(idx)
                state["segments_done"] = sorted(segs_done_set)
                state_file.write_text(json.dumps(state, indent=2), encoding="utf-8")
            seg_paths.append(sp)
            actual_sd = float(mt.probe_media_summary(sp).get("duration") or sc["duration"])
            seg_durs.append(actual_sd)

        # 2. Render transitions in chunks of 12 (or direct lossless concat when xfade_after is empty)
        has_xfade = any(bool(s.get("xfade_after")) for s in scenes)
        merged_video = work_dir / "merged_base.mp4"
        if not has_xfade:
            if len(seg_paths) == 1:
                shutil.copy2(seg_paths[0], merged_video)
            else:
                concat_txt = work_dir / "concat.txt"
                concat_txt.write_text(
                    "\n".join(f"file '{str(sp).replace(chr(92), '/')}'" for sp in seg_paths),
                    encoding="utf-8",
                )
                cmd = [ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(merged_video)]
                res = mt.run_proc(cmd, timeout=600)
                if res.returncode != 0:
                    raise RuntimeError(f"FFmpeg direct concat failed: {res.stderr[-500:]}")
        else:
            chunk_size = 12
            chunks: list[Path] = []
            xf_style = next((s.get("xfade_after") for s in scenes if s.get("xfade_after")), "dissolve")
            xf_dur = float(next((s.get("xfade_dur") for s in scenes if s.get("xfade_dur")), 0.22))

            chunks_done_set = set(state.get("chunks_done", []))
            for ci in range(0, len(seg_paths), chunk_size):
                c_idx = ci // chunk_size
                c_paths = seg_paths[ci:ci + chunk_size]
                c_durs = seg_durs[ci:ci + chunk_size]
                c_out = work_dir / f"chunk_{c_idx:03d}.mp4"
                if c_idx in chunks_done_set and c_out.is_file() and c_out.stat().st_size > 1000:
                    chunks.append(c_out)
                    continue
                _xfade_chunk(c_paths, c_durs, xf_style, xf_dur, keep_clip_audio, c_out, work_dir, ffmpeg)
                chunks_done_set.add(c_idx)
                state["chunks_done"] = sorted(chunks_done_set)
                state_file.write_text(json.dumps(state, indent=2), encoding="utf-8")
                chunks.append(c_out)

            # 3. Concat chunks seamlessly
            if len(chunks) == 1:
                shutil.copy2(chunks[0], merged_video)
            else:
                concat_txt = work_dir / "concat.txt"
                concat_txt.write_text(
                    "\n".join(f"file '{str(ch).replace(chr(92), '/')}'" for ch in chunks),
                    encoding="utf-8",
                )
                cmd = [ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(merged_video)]
                res = mt.run_proc(cmd, timeout=600)
                if res.returncode != 0:
                    raise RuntimeError(f"FFmpeg chunk concat failed: {res.stderr[-500:]}")

        merged_info = mt.probe_media_summary(merged_video)
        vid_dur = max(1.0, float(merged_info["duration"]))

        # 4. Final Audio Mix (Dialogue/VO + Auto-Ducked Story-Flow BGM + SFX + Optional Subtitles)
        vo_path = recipe.get("vo_audio_path", "")
        bgm_path = recipe.get("bgm_path", "")
        bgm_segs = [s for s in recipe.get("bgm_segments", []) if s.get("path") and Path(s["path"]).is_file()]
        if len(bgm_segs) >= 2:
            # Build smooth crossfaded story-arc BGM track across Intro -> Rising -> Resolution
            flow_bgm = work_dir / "story_bgm_flow.wav"
            seg_wavs: list[Path] = []
            for bi, bs in enumerate(bgm_segs):
                bdur = max(2.0, float(bs.get("duration", 10.0)))
                bw = work_dir / f"bgm_part_{bi}.wav"
                bcmd = [
                    ffmpeg, "-y", "-stream_loop", "-1", "-i", bs["path"],
                    "-t", f"{bdur:.3f}",
                    "-af", f"aresample=48000,aformat=channel_layouts=stereo,afade=t=in:st=0:d=1.0,afade=t=out:st={max(0.0, bdur-1.0):.3f}:d=1.0",
                    str(bw),
                ]
                bres = mt.run_proc(bcmd, timeout=180)
                if bres.returncode == 0 and bw.is_file():
                    seg_wavs.append(bw)
            if len(seg_wavs) >= 2:
                bcat = work_dir / "bgm_concat.txt"
                bcat.write_text("\n".join(f"file '{str(w).replace(chr(92), '/')}'" for w in seg_wavs), encoding="utf-8")
                cres = mt.run_proc([ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(bcat), "-c", "copy", str(flow_bgm)], timeout=180)
                if cres.returncode == 0 and flow_bgm.is_file():
                    bgm_path = str(flow_bgm)

        srt_path = recipe.get("captions_srt", "")
        has_vo = bool(vo_path and Path(vo_path).is_file())
        has_bgm = bool(bgm_path and Path(bgm_path).is_file())

        # 3b. Render transparent Motion Graphics overlays (ONLY the 2.5s-6.5s clips, NEVER full video!)
        rendered_overlays: list[dict[str, Any]] = []
        if recipe.get("enable_motion_graphics", False) and recipe.get("motion_overlays"):
            mg_codec = str(recipe.get("motion_codec") or "webm")
            mg_dir = out_path.parent / f"_motion_overlays_{out_path.stem}"
            max_end = 30.0 if recipe.get("motion_30s_sample_only", False) else None
            # Reuse already-rendered paths if caller pre-rendered them
            pending = [ov for ov in recipe["motion_overlays"] if not (ov.get("rendered_path") and Path(ov["rendered_path"]).is_file())]
            if pending:
                mor.render_recipe_overlays(
                    {"motion_overlays": pending},
                    mg_dir,
                    fps=30,
                    codec=mg_codec,
                    max_end_sec=max_end,
                )
            for ov in recipe["motion_overlays"]:
                rp_ov = ov.get("rendered_path", "")
                st_ov = float(ov.get("start_sec", 0.0))
                if rp_ov and Path(rp_ov).is_file() and (max_end is None or st_ov < max_end):
                    rendered_overlays.append(ov)

        # Collect timed SFX cues (scene cues + paired motion overlay SFX with exact offset & relative dB!)
        sfx_inputs: list[tuple[int, str, float]] = []
        cur_t = 0.0
        for sc in scenes:
            cue = sc.get("sfx_cue", "")
            if cue and Path(cue).is_file() and cur_t < vid_dur - 0.3:
                sfx_inputs.append((int(round(cur_t * 1000)), cue, 0.35))
            cur_t += max(0.2, float(sc["duration"]) - float(sc.get("xfade_dur") or 0.0))

        for ov in rendered_overlays:
            sp_ov = ov.get("sfx_path", "")
            if not sp_ov or not Path(sp_ov).is_file():
                sfx_nm = str(ov.get("sfx") or "").strip()
                if sfx_nm:
                    cand = Path(recipe.get("sfx_dir", r"D:\Video_Editor_Assets\SFX")) / f"{sfx_nm}.wav"
                    if cand.is_file():
                        sp_ov = str(cand)
            if sp_ov and Path(sp_ov).is_file():
                t_ms = max(0, int(round((float(ov.get("start_sec", 0.0)) + float(ov.get("sfx_offset_sec", 0.0))) * 1000)))
                db_rel = float(ov.get("sfx_volume_db", -17.0))
                lin_gain = max(0.05, min(0.85, round(10.0 ** (db_rel / 20.0) * 1.6, 3)))
                if t_ms < int(vid_dur * 1000) - 100:
                    sfx_inputs.append((t_ms, sp_ov, lin_gain))
        sfx_inputs = sfx_inputs[:32]

        cmd = [ffmpeg, "-y", "-i", str(merged_video)]
        in_idx = 1
        vo_idx = None
        bgm_idx = None
        if has_vo:
            cmd.extend(["-i", vo_path])
            vo_idx = in_idx
            in_idx += 1
        elif not keep_clip_audio:
            cmd.extend(["-f", "lavfi", "-t", f"{vid_dur:.3f}", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000"])
            vo_idx = in_idx
            in_idx += 1

        if has_bgm:
            cmd.extend(["-stream_loop", "-1", "-i", bgm_path])
            bgm_idx = in_idx
            in_idx += 1

        sfx_indices: list[tuple[int, int, float]] = []
        for delay_ms, spath, vol_g in sfx_inputs:
            cmd.extend(["-i", spath])
            sfx_indices.append((delay_ms, in_idx, vol_g))
            in_idx += 1

        ov_indices: list[tuple[int, dict[str, Any]]] = []
        for ov in rendered_overlays:
            rp_ov = ov["rendered_path"]
            if str(rp_ov).lower().endswith(".webm"):
                cmd.extend(["-c:v", "libvpx-vp9"])
            cmd.extend(["-i", rp_ov])
            ov_indices.append((in_idx, ov))
            in_idx += 1

        fc_parts: list[str] = []
        voice_ref = f"{vo_idx}:a" if vo_idx is not None else "0:a"
        # Audio Protection Lock: keep clean narration untouched; never distort/reverb voice
        fc_parts.append(f"[{voice_ref}]aresample=48000,aformat=channel_layouts=stereo[v_clean]")

        mix_inputs = ["[v_clean]"]
        if bgm_idx is not None:
            duck_vol = 0.14 if float(recipe.get("bgm_duck_db", -19.0)) <= -18 else 0.20
            fc_parts.append(f"[v_clean]asplit=2[v_main][v_sc]")
            fc_parts.append(
                f"[{bgm_idx}:a]atrim=0:{vid_dur:.3f},aresample=48000,aformat=channel_layouts=stereo,"
                f"volume={duck_vol},afade=t=in:st=0:d=1.2,afade=t=out:st={max(0.0, vid_dur-1.8):.3f}:d=1.5[bgm_pre]"
            )
            fc_parts.append("[bgm_pre][v_sc]sidechaincompress=threshold=0.020:ratio=6:attack=15:release=380[bgm_ducked]")
            mix_inputs = ["[v_main]", "[bgm_ducked]"]

        for si, (delay_ms, idx_in, vol_g) in enumerate(sfx_indices):
            lbl = f"sfx{si}"
            fc_parts.append(f"[{idx_in}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol_g:.3f},adelay={delay_ms}|{delay_ms}[{lbl}]")
            mix_inputs.append(f"[{lbl}]")

        # LAW 4: YouTube Master Loudness (-14 LUFS, -1.0 dBTP true peak) without EQ/distortion on voice!
        master_af = f"loudnorm=I={target_lufs:.1f}:TP={target_tp:.1f}:LRA=11,alimiter=limit=0.89" if recipe.get("apply_loudnorm", True) else "alimiter=limit=0.95"
        if len(mix_inputs) == 1:
            fc_parts.append(f"[v_clean]{master_af}[a_out]")
        else:
            fc_parts.append(f"{''.join(mix_inputs)}amix=inputs={len(mix_inputs)}:duration=first:normalize=0,{master_af}[a_out]")

        # Zero-drift alpha video compositing: overlay=eof_action=pass:enable='between(t,START,END)'
        cur_v_lbl = "0:v"
        has_v_chain = False
        for oi, (idx_in, ov) in enumerate(ov_indices):
            st_ov = max(0.0, float(ov.get("start_sec", 0.0)))
            en_ov = min(vid_dur, st_ov + float(ov.get("duration_sec", 3.5)))
            ov_prep = f"mgp{oi}"
            ov_out = f"mgv{oi}"
            fc_parts.append(f"[{idx_in}:v]scale={width}:{height},setpts=PTS+{st_ov:.3f}/TB[{ov_prep}]")
            fc_parts.append(f"[{cur_v_lbl}][{ov_prep}]overlay=eof_action=pass:enable='between(t,{st_ov:.3f},{en_ov:.3f})'[{ov_out}]")
            cur_v_lbl = ov_out
            has_v_chain = True

        vf_final = ""
        if srt_path and Path(srt_path).is_file():
            esc = _escape_ffmpeg_path(srt_path)
            vf_final = f"subtitles='{esc}':force_style='FontName=Arial,FontSize=20,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,Outline=2,Alignment=2,MarginV=36'"
            if has_v_chain:
                fc_parts.append(f"[{cur_v_lbl}]{vf_final}[v_final]")
                cur_v_lbl = "v_final"

        v_map = f"[{cur_v_lbl}]" if has_v_chain else "0:v:0"
        cmd.extend(["-filter_complex", ";".join(fc_parts), "-map", v_map, "-map", "[a_out]"])
        if has_v_chain:
            cmd.extend(["-c:v", "libx264", "-preset", "medium", "-crf", os.getenv("TARGET_CRF", "18"), "-pix_fmt", "yuv420p"])
        elif vf_final:
            cmd.extend(["-vf", vf_final, "-c:v", "libx264", "-preset", "medium", "-crf", os.getenv("TARGET_CRF", "18")])
        else:
            cmd.extend(["-c:v", "copy"])
        cmd.extend(["-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", str(out_path)])

        res = mt.run_proc(cmd, timeout=1800)
        if res.returncode != 0 or not out_path.is_file():
            raise RuntimeError(f"FFmpeg final audio/subtitle mix failed: {res.stderr[-700:]}")

        final_info = mt.probe_media_summary(out_path)
        exp_dur = float(recipe.get("expected_duration_sec") or final_info["duration"])
        drift_sec = round(abs(float(final_info["duration"]) - exp_dur), 3)
        render_succeeded = True
        state["status"] = "completed"
        state_file.write_text(json.dumps(state, indent=2), encoding="utf-8")
        return {
            "ok": True,
            "output_mp4": str(out_path),
            "duration": final_info["duration"],
            "expected_duration_sec": exp_dur,
            "duration_drift_sec": drift_sec,
            "resumed_segments": resumed_segments,
            "target_lufs": target_lufs,
            "size_mb": final_info["size_mb"],
            "resolution": f"{final_info['width']}x{final_info['height']}",
            "fps": final_info["fps"],
            "scenes_rendered": len(scenes),
            "timeline_xml": recipe.get("timeline_xml", ""),
            "motion_overlays_applied": len(ov_indices),
            "bgm_used": (
                f"{Path(bgm_path).name} ({recipe.get('bgm_source', 'user')})"
                if has_bgm else "None (BGM folder empty)"
            ),
            "sfx_cues_applied": len(sfx_indices),
        }
    finally:
        # LAW 5: Keep finished chunks intact on crash/error so next run resumes cleanly!
        if render_succeeded:
            shutil.rmtree(work_dir, ignore_errors=True)
