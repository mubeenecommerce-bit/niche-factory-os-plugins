"""Antigravity Sidebar & In-Chat MCP App Server for Video Editor Studio v10.1.

Preserves 100% backward compatibility with all existing MCP tool names while adding
v10.1 Dual-Mode Strict Isolation (`faceless` vs `slow_english`), Multi-Video Crash-Safe
Batch Queue (`batch_edit_queue.py`), Auto-Plug Channel Onboarding (`on_new_channel_added.py`),
5-Gate Missing-Skill Auto-Installer (`auto_skill_resolver.py`), Market-Proof Auto-Updater
(`market_proof_updater.py`), and `VIDEO_EDITOR_MASTER_DB` + `VIDEO_EDITOR_MASTER_BIBLE` telemetry.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from mcp.server.mcpserver import MCPServer
from mcp.types import CallToolResult, TextContent

SCRIPTS_DIR = Path(__file__).resolve().parent
STUDIO_ROOT = SCRIPTS_DIR.parent
GUI_DIR = STUDIO_ROOT / "gui"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import add_editor_channel as adder  # noqa: E402
import auto_skill_resolver as skill_res  # noqa: E402
import batch_edit_queue as bqueue  # noqa: E402
import channel_registry as reg  # noqa: E402
import channel_style_store as cstore  # noqa: E402
import clip_inspector as ci  # noqa: E402
import completed_tracker as tracker  # noqa: E402
import edit_recipe as er  # noqa: E402
import error_hub  # noqa: E402
import ffmpeg_renderer as renderer  # noqa: E402
import market_proof_updater as mpu  # noqa: E402
import media_tools as mt  # noqa: E402
import motion_overlay_renderer as mor  # noqa: E402
import on_new_channel_added as autoplug  # noqa: E402
import pc_browser  # noqa: E402
import qc_auditor as qc  # noqa: E402
import setup_job  # noqa: E402
import sfx_generator as sfx_gen  # noqa: E402
import style_profiler as sp  # noqa: E402
import sync_engine as se  # noqa: E402
import verify_final_video as vfv  # noqa: E402

APP_URI = "ui://video-editor/chat-studio.html"
INLINE_META = {"ui": {"resourceUri": APP_URI}}
PANE_META = {
    "ui": {"resourceUri": APP_URI},
    "com.google.antigravity/ui": {
        "entrypoints": [
            {"type": "aux_pane", "title": "Video Editor Studio v10.1"},
            {"type": "global", "title": "Video Editor Studio v10.1"},
        ]
    },
}
APP_ONLY_META = {"ui": {"visibility": ["app"]}}
BOTH_META = {"ui": {"visibility": ["model", "app"]}}

mcp = MCPServer("video-editor-studio")


def _tool_result(summary_text: str, data: dict[str, Any]) -> CallToolResult:
    return CallToolResult(
        content=[TextContent(type="text", text=summary_text)],
        structured_content=data,
    )


def _load_json_safe(path: Path, default: Any = None) -> Any:
    if path.is_file():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            pass
    return default


def _get_active_job() -> dict[str, Any] | None:
    jp = STUDIO_ROOT / "workspace" / "active_job.json"
    return _load_json_safe(jp, None)


def _collect_v10_vault_and_evolution() -> dict[str, Any]:
    edit_skills_dir = STUDIO_ROOT / "channel_edit_skills"
    edit_skills = []
    if edit_skills_dir.is_dir():
        for f in sorted(edit_skills_dir.glob("*_EDIT_SKILL.md")):
            edit_skills.append({
                "file": f.name,
                "path": str(f),
                "size_kb": round(f.stat().st_size / 1024, 1),
            })

    vault_raw = _load_json_safe(STUDIO_ROOT / "skills_vault" / "VAULT_INDEX.json", {}) or {}
    raw_sk = vault_raw.get("skills", [])
    vault_skills = (
        raw_sk if isinstance(raw_sk, list)
        else ([dict(v, skill_id=k) for k, v in raw_sk.items()] if isinstance(raw_sk, dict) else [])
    )

    cat_v10 = _load_json_safe(STUDIO_ROOT / "motion_templates_v10" / "CATALOG_40_TEMPLATES.json", {}) or {}
    raw_tp = cat_v10.get("templates", [])
    templates_v10 = (
        raw_tp if isinstance(raw_tp, list)
        else ([dict(v, template_id=k) for k, v in raw_tp.items()] if isinstance(raw_tp, dict) else [])
    )

    evo_p = STUDIO_ROOT / "memory" / "daily_editor_evolution_log.md"
    evo_tail = ""
    if evo_p.is_file():
        lines = evo_p.read_text(encoding="utf-8", errors="ignore").splitlines()
        evo_tail = "\n".join(lines[-28:])

    db_cfg = _load_json_safe(STUDIO_ROOT / "database" / "editor_db_config.json", {}) or {}
    return {
        "edit_skills": edit_skills,
        "vault_skills": vault_skills,
        "templates_v10": templates_v10,
        "templates_v10_count": len(templates_v10),
        "evolution_log_tail": evo_tail,
        "editor_db_config": db_cfg,
    }


def _get_studio_state() -> dict[str, Any]:
    job = _get_active_job()
    q_items = (job or {}).get("batch_items", [])
    all_channels = list(reg.load_all_channels().values())
    fl_channels = [c for c in all_channels if c.get("workflow_type") == "faceless"]
    se_channels = [c for c in all_channels if c.get("workflow_type") == "slow_english"]
    v10_meta = _collect_v10_vault_and_evolution()
    return {
        "version": "10.1.0",
        "studio_root": str(STUDIO_ROOT),
        "ffmpeg_path": mt.find_ffmpeg(),
        "ffprobe_path": mt.find_ffprobe(),
        "config": reg.load_editor_config(),
        "channels": all_channels,
        "faceless_channels": fl_channels,
        "slow_english_channels": se_channels,
        "competitor_pools": reg.COMPETITOR_POOLS,
        "active_job": job,
        "batch_queue": bqueue.get_queue_status(),
        "issues": error_hub.diagnose_studio_health(STUDIO_ROOT, q_items),
        "completed_summary": tracker.get_today_summary(STUDIO_ROOT),
        "job_progress": tracker.get_job_progress(STUDIO_ROOT),
        **v10_meta,
    }


@mcp.resource(
    APP_URI,
    name="Video Editor Studio v10.1",
    title="Video Editor Studio v10.1",
    description="Antigravity In-Chat & Sidebar Video Editor Studio v10.1 (Strict Dual-Mode: Faceless Autonomous Motion Studio vs Slow English Family Studio)",
    mime_type="text/html;profile=mcp-app",
    meta={"ui": {"prefersBorder": False}},
)
def app_html() -> str:
    return (GUI_DIR / "chat_studio.html").read_text(encoding="utf-8")


@mcp.tool(
    name="open_editor_studio",
    title="Open Video Editor Studio v10.1 (In-Chat)",
    description="Open the Video Editor Studio v10.1 GUI inline inside Antigravity chat (Strict Faceless vs Slow English Mode Switcher).",
    meta=INLINE_META,
)
def open_editor_studio() -> CallToolResult:
    return _tool_result(
        "Video Editor Studio v10.1 open ho gaya hai (Strict Mode Switcher: Faceless Autonomous Motion Studio v10.1 vs Slow English Family Studio · Batch Queue · Auto-Plug · Vault & Market-Proof Updater).",
        _get_studio_state(),
    )


@mcp.tool(
    name="open_editor_pane",
    title="Open Video Editor Studio v10.1",
    description="Open Video Editor Studio v10.1 inside Antigravity sidebar/aux pane.",
    meta=PANE_META,
)
def open_editor_pane() -> CallToolResult:
    return open_editor_studio()


@mcp.tool(name="get_studio_state", meta=APP_ONLY_META)
def get_studio_state() -> CallToolResult:
    return _tool_result("Loaded Video Editor Studio v10.1 state.", _get_studio_state())


@mcp.tool(name="set_workspace_mode", meta=APP_ONLY_META)
def set_workspace_mode(workflow_type: str = "faceless") -> CallToolResult:
    wf = reg.normalize_workflow_type(workflow_type, strict=True)
    cfg = reg.save_editor_config({"active_workspace_mode": wf})
    return _tool_result(f"Switched isolated workspace to {wf}.", {"active_workspace_mode": wf, "config": cfg, "state": _get_studio_state()})


@mcp.tool(name="save_editor_settings", meta=BOTH_META)
def save_editor_settings(
    local_output_dir: str = "",
    slow_english_music_dir: str = "",
    faceless_music_dir: str = "",
    sfx_dir: str = "",
) -> CallToolResult:
    updates = {
        k: v
        for k, v in {
            "local_output_dir": local_output_dir.strip(),
            "slow_english_music_dir": slow_english_music_dir.strip(),
            "faceless_music_dir": faceless_music_dir.strip(),
            "sfx_dir": sfx_dir.strip(),
        }.items()
        if v
    }
    cfg = reg.save_editor_config(updates)
    return _tool_result("Saved Video Editor folder configuration.", {"config": cfg, "state": _get_studio_state()})


@mcp.tool(name="list_pc_folders", meta=APP_ONLY_META)
def list_pc_folders(path: str = "", include_files: bool = True) -> CallToolResult:
    data = pc_browser.list_pc_fs(path, include_files=include_files)
    return _tool_result(data.get("current_path") or "PC Drives", data)


@mcp.tool(name="create_pc_folder", meta=APP_ONLY_META)
def create_pc_folder(parent_path: str, folder_name: str) -> CallToolResult:
    res = pc_browser.create_folder(parent_path, folder_name)
    return _tool_result(res.get("path") or res.get("error", "Error"), res)


@mcp.tool(name="open_pc_folder", meta=BOTH_META)
def open_pc_folder(path: str) -> CallToolResult:
    res = pc_browser.open_in_explorer(path)
    return _tool_result(res.get("opened") or res.get("error", "Error"), res)


@mcp.tool(name="open_pc_file", meta=BOTH_META)
def open_pc_file(path: str) -> CallToolResult:
    res = pc_browser.open_file_in_windows(path)
    return _tool_result(res.get("opened") or res.get("error", "Error"), res)


@mcp.tool(name="pick_windows_folder", meta=APP_ONLY_META)
def pick_windows_folder(title: str = "Select Folder", initial_dir: str = "") -> CallToolResult:
    chosen = pc_browser.pick_folder_dialog(title=title, initial_dir=initial_dir)
    return _tool_result(chosen or "Cancelled", {"path": chosen})


@mcp.tool(name="pick_windows_files", meta=APP_ONLY_META)
def pick_windows_files(title: str = "Select Media File(s)") -> CallToolResult:
    paths = pc_browser.pick_files_dialog(title=title)
    return _tool_result(f"Selected {len(paths)} file(s).", {"paths": paths})


@mcp.tool(
    name="suggest_video_name",
    description="Auto-read folder, clip filenames, .txt/.md scripts, and VO audio to suggest Video Title & Channel.",
    meta=BOTH_META,
)
def suggest_video_name(clips_dir: str = "", vo_audio_path: str = "", reference_video_path: str = "") -> CallToolResult:
    res = ci.suggest_job_metadata(clips_dir=clips_dir, vo_audio_path=vo_audio_path, reference_video_path=reference_video_path)
    return _tool_result(f"Suggested title: {res['suggested_title']}", res)


@mcp.tool(
    name="analyze_competitor",
    description="Analyze competitor style using Both (YT + local video), Either One, or Channel Defaults.",
    meta=BOTH_META,
)
def analyze_competitor(
    channel_key: str,
    video_path: str = "",
    competitor_urls: list[str] | None = None,
    force: bool = False,
) -> CallToolResult:
    res = sp.resolve_style_profile(
        channel_key=channel_key,
        reference_video_path=video_path,
        competitor_urls=competitor_urls,
        force=force,
    )
    return _tool_result(
        f"Style Profile ({res.get('source')}): {res.get('avg_cut_seconds')}s avg cut ({res.get('cuts_per_minute')} cuts/min)",
        res,
    )


@mcp.tool(
    name="inspect_clips",
    description="Inspect worker clips folder + optional Faceless VO audio and generate 1 JPEG contact sheet.",
    meta=BOTH_META,
)
def inspect_clips(clips_dir: str, vo_audio_path: str = "", niche: str = "slow_english") -> CallToolResult:
    wf = reg.normalize_workflow_type(niche, strict=False)
    res = ci.inspect_clips_folder(clips_dir=clips_dir, vo_audio_path=vo_audio_path, niche=wf, make_sheet=True)
    return _tool_result(
        f"Inspected {res.get('clips_count', 0)} clips ({res.get('total_clips_duration_sec', 0)}s). Issues: {len(res.get('issues', []))}"
        if res.get("ok") else res.get("error", "Error"),
        res,
    )


@mcp.tool(
    name="scan_music_library",
    description="Scan Slow English or Faceless BGM folder, auto-generate built-in SFX, and list pending BGM moods.",
    meta=BOTH_META,
)
def scan_music_library(music_dir: str = "", niche: str = "slow_english", sfx_dir: str = "") -> CallToolResult:
    wf = reg.normalize_workflow_type(niche, strict=False)
    cfg = reg.load_editor_config()
    target_music = music_dir.strip() or (cfg["faceless_music_dir"] if wf == "faceless" else cfg["slow_english_music_dir"])
    target_sfx = sfx_dir.strip() or cfg["sfx_dir"]
    res = ci.scan_music_folder(target_music, niche=wf, sfx_dir=target_sfx)
    return _tool_result(
        f"Scanned {res['tracks_count']} BGM tracks + {res['sfx_count']} built-in SFX. Pending moods: {', '.join(res['pending_moods_to_download']) or 'None'}",
        res,
    )


@mcp.tool(
    name="add_custom_channel",
    description="Add custom Slow English or Faceless editing channel preset with strict workflow_type isolation.",
    meta=BOTH_META,
)
def add_custom_channel(
    name: str,
    niche: str = "slow_english",
    handle: str = "",
    target_clip_seconds: float = 6.0,
    xfade: str = "dissolve",
    bgm_mood: str = "warm_acoustic",
    competitor_urls: list[str] | None = None,
    notes: str = "",
) -> CallToolResult:
    wf = reg.normalize_workflow_type(niche, strict=True)
    entry = reg.save_custom_channel(
        name=name,
        niche=wf,
        workflow_type=wf,
        handle=handle,
        target_clip_seconds=target_clip_seconds,
        xfade=xfade,
        bgm_mood=bgm_mood,
        competitor_urls=competitor_urls,
        notes=notes,
    )
    return _tool_result(f"Isolated {wf} channel '{name}' added.", {"channel": entry, "state": _get_studio_state()})


@mcp.tool(
    name="setup_editor_job",
    description="Lock 1 or more Slow English / Faceless videos into workspace/active_job.json (enforcing strict workflow_type per item).",
    meta=BOTH_META,
)
def setup_editor_job(
    items: list[dict[str, Any]],
    use_swarm: bool = False,
    month_name: str = "",
    local_root: str = "",
) -> CallToolResult:
    for it in items:
        ch_key = str(it.get("channel_key") or "robert")
        wf_hint = str(it.get("workflow_type") or it.get("niche") or "")
        if wf_hint:
            reg.assert_workflow_isolation(ch_key, wf_hint)
    job = setup_job.create_editor_job(items_input=items, use_swarm=use_swarm, month_name=month_name, local_root=local_root)
    tracker.init_job_progress(STUDIO_ROOT, job, status="running")
    return _tool_result(
        f"Locked {job['total_videos']} video edit job(s) -> {job['batch_id']}",
        {"job": job, "state": _get_studio_state()},
    )


@mcp.tool(
    name="render_active_job",
    description="Build Edit Recipe JSON, render 1080p/4K MP4 via FFmpeg, update live progress bar, and run post-render QC.",
    meta=BOTH_META,
)
def render_active_job(item_id: str = "") -> CallToolResult:
    job = _get_active_job()
    if not job:
        return _tool_result("No active_job.json found.", {"ok": False, "error": "No active job"})

    tracker.init_job_progress(STUDIO_ROOT, job, status="running")
    results: list[dict[str, Any]] = []
    for it in job.get("batch_items", []):
        if item_id and it["item_id"] != item_id:
            continue
        iid = it["item_id"]
        tracker.update_job_progress(STUDIO_ROOT, iid, "Agent 01: Competitor Style Profile", "running", 15, f"Analyzing style for {it['video_title']}...")
        style_prof = sp.resolve_style_profile(
            channel_key=it["channel_key"],
            reference_video_path=it.get("reference_video_path", ""),
            competitor_urls=it.get("competitor_urls", []),
        )
        tracker.update_job_progress(STUDIO_ROOT, iid, "Agent 02: Clips QC & Edit Recipe", "running", 35, f"Inspecting clips for {it['video_title']}...")
        clips_info = ci.inspect_clips_folder(it["clips_dir"], vo_audio_path=it.get("vo_audio_path", ""), niche=it["niche"], make_sheet=True)
        if not clips_info.get("ok"):
            err_msg = clips_info.get("error", "Clips error")
            error_hub.log_error(STUDIO_ROOT, err_msg, source="inspector")
            tracker.update_job_progress(STUDIO_ROOT, iid, "Error in Clips QC", "error", 100, err_msg)
            results.append({"item_id": iid, "ok": False, "error": err_msg})
            continue
        tracker.update_job_progress(STUDIO_ROOT, iid, "Agent 03: Story BGM & SFX Mix", "running", 55, f"Building story-flow BGM & recipe for {it['video_title']}...")
        music_scan = ci.scan_music_folder(it["music_dir"], niche=it["niche"], sfx_dir=it["sfx_dir"])
        recipe = er.build_edit_recipe(
            channel_key=it["channel_key"],
            clips_info=clips_info,
            output_dir=Path(it["output_dir"]),
            music_scan=music_scan,
            style_profile=style_prof,
            enable_captions=bool(it.get("enable_captions", False)),
            fps=int(it.get("fps") or 60),
            resolution=str(it.get("resolution") or "1080p"),
            enable_motion_graphics=bool(it.get("enable_motion_graphics", True)),
            motion_30s_sample_only=bool(it.get("motion_30s_sample_only", False)),
            motion_codec=str(it.get("motion_codec") or "webm"),
        )
        tracker.update_job_progress(STUDIO_ROOT, iid, "Agent 04: FFmpeg Render & QC", "running", 75, f"Rendering MP4 for {it['video_title']}...")
        rend = renderer.render_from_recipe(recipe, it["output_mp4"])
        qc_res = qc.run_post_render_qc(it["output_mp4"])
        tracker.record_completed_video(STUDIO_ROOT, it, rend, qc_res)
        tracker.update_job_progress(STUDIO_ROOT, iid, "Completed ✓", "done", 100, f"Finished {it['video_title']}!")
        results.append({
            "item_id": iid,
            "ok": True,
            "render": rend,
            "qc": qc_res,
            "pending_music_moods": music_scan.get("pending_moods_to_download", []),
        })

    return _tool_result(
        f"Rendered {sum(1 for r in results if r.get('ok'))}/{len(results)} video(s).",
        {"ok": True, "results": results, "state": _get_studio_state()},
    )


@mcp.tool(
    name="run_video_qc",
    description="Run FFmpeg black/freeze/loudness/sync QC audit on any rendered MP4.",
    meta=BOTH_META,
)
def run_video_qc(video_path: str) -> CallToolResult:
    res = qc.run_post_render_qc(video_path)
    return _tool_result("QC PASS" if res.get("passed") else "QC ISSUES FOUND", res)


@mcp.tool(
    name="add_editing_lesson",
    description="Append a permanent Error-to-Rule lesson into skills/video-editor-os/references/editing_lessons.md.",
    meta=BOTH_META,
)
def add_editing_lesson(lesson_text: str, section: str = "global") -> CallToolResult:
    res = qc.append_editing_lesson(lesson_text=lesson_text, section=section)
    return _tool_result(res.get("added") or res.get("error", "Error"), res)


@mcp.tool(name="save_channel_refs", meta=APP_ONLY_META)
def save_channel_refs(channel_key: str, custom_urls: list[str], reference_videos: list[str]) -> CallToolResult:
    cfg = reg.save_channel_references(channel_key, custom_urls, reference_videos)
    return _tool_result("Saved channel competitor links & reference videos.", {"config": cfg, "state": _get_studio_state()})


@mcp.tool(name="diagnose_issues", meta=BOTH_META)
def diagnose_issues(queue_items: list[dict[str, Any]] | None = None) -> CallToolResult:
    items = queue_items if queue_items is not None else ((_get_active_job() or {}).get("batch_items", []))
    issues = error_hub.diagnose_studio_health(STUDIO_ROOT, items)
    return _tool_result(f"Found {len(issues)} issue/notice(s).", {"issues": issues})


@mcp.tool(name="auto_fix_error", meta=APP_ONLY_META)
def auto_fix_error(error_id: str = "", code: str = "", target_path: str = "") -> CallToolResult:
    fix_res = error_hub.run_auto_fix(STUDIO_ROOT, code=code, target_path=target_path)
    if error_id:
        error_hub.resolve_error(STUDIO_ROOT, error_id=error_id)
    return _tool_result(fix_res.get("message", "Fixed."), {"fix": fix_res, "state": _get_studio_state()})


@mcp.tool(name="clear_errors", meta=APP_ONLY_META)
def clear_errors() -> CallToolResult:
    error_hub.clear_errors(STUDIO_ROOT)
    return _tool_result("Cleared error log.", {"state": _get_studio_state()})


@mcp.tool(name="get_today_completed", meta=BOTH_META)
def get_today_completed() -> CallToolResult:
    summary = tracker.get_today_summary(STUDIO_ROOT)
    return _tool_result(f"Completed today: {summary['today_count']} video(s).", summary)


@mcp.tool(
    name="log_completed_edit",
    description="Record a completed chat render into GUI Today's Completed Dashboard and update progress.",
    meta=BOTH_META,
)
def log_completed_edit(
    channel_name: str,
    video_title: str,
    output_mp4: str,
    output_dir: str = "",
    resolution: str = "1920x1080",
    fps: int = 60,
    qc_passed: bool = True,
    notes: str = "",
    item_id: str = "",
) -> CallToolResult:
    item = {"channel_name": channel_name, "video_title": video_title, "output_dir": output_dir or str(Path(output_mp4).parent), "output_mp4": output_mp4}
    rend = {"output_mp4": output_mp4, "resolution": resolution, "fps": fps}
    qc_res = {"passed": qc_passed}
    entry = tracker.record_completed_video(STUDIO_ROOT, item, rend, qc_res, notes=notes)
    if item_id:
        tracker.update_job_progress(STUDIO_ROOT, item_id, "Completed ✓", "done", 100, f"Completed {video_title}")
    return _tool_result(f"Logged completed video: {video_title}", {"entry": entry, "summary": tracker.get_today_summary(STUDIO_ROOT), "job_progress": tracker.get_job_progress(STUDIO_ROOT)})


@mcp.tool(
    name="update_job_progress",
    description="Update live Video Editor progress bar (percent, agent phase, per-video status) for GUI & Sidebar plugin.",
    meta=BOTH_META,
)
def update_job_progress(
    item_id: str = "",
    phase: str = "",
    item_status: str = "running",
    item_percent: int = 0,
    message: str = "",
    overall_status: str = "",
) -> CallToolResult:
    prog = tracker.update_job_progress(
        STUDIO_ROOT,
        item_id=item_id,
        phase=phase,
        item_status=item_status,
        item_percent=item_percent,
        message=message,
        overall_status=overall_status,
    )
    return _tool_result(f"Progress {prog['percent']}% ({prog['completed_videos']}/{prog['total_videos']})", {"job_progress": prog})


@mcp.tool(name="get_job_progress", description="Read live Video Editor job progress bar state.", meta=BOTH_META)
def get_job_progress() -> CallToolResult:
    prog = tracker.get_job_progress(STUDIO_ROOT)
    return _tool_result(f"{prog['status']} ({prog['percent']}%)", {"job_progress": prog})


@mcp.tool(
    name="get_channel_style",
    description="Read isolated per-channel channels/<key>/style.md & lessons.md (never mixes channels!).",
    meta=BOTH_META,
)
def get_channel_style(channel_key: str) -> CallToolResult:
    ch = reg.load_all_channels().get(channel_key, {})
    return _tool_result(f"Loaded isolated style for {channel_key}", cstore.read_channel_style(channel_key, ch))


@mcp.tool(
    name="save_channel_style",
    description="Update isolated per-channel channels/<key>/style.md.",
    meta=BOTH_META,
)
def save_channel_style(channel_key: str, style_md: str) -> CallToolResult:
    res = cstore.save_channel_style(channel_key, style_md)
    return _tool_result(f"Saved style.md for {channel_key}", res)


@mcp.tool(
    name="add_channel_lesson",
    description="Append a permanent correction strictly to channels/<key>/lessons.md (never bleeds to other channels!).",
    meta=BOTH_META,
)
def add_channel_lesson(channel_key: str, lesson_text: str) -> CallToolResult:
    res = cstore.append_channel_lesson(channel_key, lesson_text)
    return _tool_result(res.get("added") or res.get("error", "Error"), res)


@mcp.tool(
    name="build_sync_shot_list",
    description="Run local Whisper word-level sync + 3-frame clip extraction to generate Pre-Render shot_list.json & HTML storyboard (zero random looping!).",
    meta=BOTH_META,
)
def build_sync_shot_list(
    channel_key: str,
    clips_dir: str,
    output_dir: str,
    vo_audio_path: str = "",
    niche: str = "faceless",
    whisper_model: str = "base",
) -> CallToolResult:
    wf = reg.normalize_workflow_type(niche, strict=False)
    clips_info = ci.inspect_clips_folder(clips_dir=clips_dir, vo_audio_path=vo_audio_path, niche=wf, make_sheet=False)
    if not clips_info.get("ok"):
        return _tool_result(clips_info.get("error", "Clips error"), clips_info)
    sl = se.build_shot_list(
        channel_key=channel_key,
        niche=wf,
        clips_info=clips_info,
        output_dir=output_dir,
        whisper_model=whisper_model,
        extract_frames=True,
    )
    return _tool_result(
        f"Built shot_list: {sl['total_shots']} shots | MISSING: {sl['missing_clips_count']} | HTML: {sl['storyboard_html']}",
        sl,
    )


@mcp.tool(
    name="patch_recipe_scene",
    description="Surgically edit ONE clip/scene inside edit_recipe.json without touching the other 119 scenes, and refresh timeline.xml.",
    meta=BOTH_META,
)
def patch_recipe_scene(recipe_file: str, scene_idx: int, updates: dict[str, Any]) -> CallToolResult:
    res = er.patch_recipe_scene(recipe_file=recipe_file, scene_idx=scene_idx, updates=updates)
    return _tool_result(f"Patched scene #{scene_idx}" if res.get("ok") else res.get("error", "Error"), res)


@mcp.tool(
    name="export_timeline_xml",
    description="Export editable Premiere Pro / DaVinci Resolve FCP7 XMEML v4 timeline.xml from an edit_recipe.json.",
    meta=BOTH_META,
)
def export_timeline_xml(recipe_file: str, out_xml: str = "") -> CallToolResult:
    rp = Path(recipe_file)
    if not rp.is_file():
        return _tool_result("Recipe file not found.", {"ok": False, "error": "Recipe not found"})
    recipe = json.loads(rp.read_text(encoding="utf-8"))
    target = out_xml.strip() or str(rp.parent / "timeline.xml")
    saved = se.export_fcpxml_v4(recipe, target)
    return _tool_result(f"Exported XML: {saved}", {"ok": True, "timeline_xml": saved})


@mcp.tool(
    name="verify_final_video",
    description="Independent Zero-Trust Post-Edit QC & Sync Verifier (VERIFY VIDEO): hard checks (gaps>1.5s, black>=0.3s, freeze>=2s, A/V drift>0.5s, stuck>10s), fresh Whisper + 3 frames/sentence HTML report, and reference comparison.",
    meta=BOTH_META,
)
def verify_final_video_tool(
    video_path: str,
    channel_key: str = "",
    reference_video_path: str = "",
    expected_duration_sec: float = 0.0,
    whisper_model: str = "base",
    run_whisper: bool = True,
) -> CallToolResult:
    res = vfv.verify_video(
        video_path=video_path,
        channel_key=channel_key,
        reference_video_path=reference_video_path,
        expected_duration_sec=expected_duration_sec,
        whisper_model=whisper_model,
        run_whisper=run_whisper,
    )
    return _tool_result(
        f"VERIFY VIDEO: {res.get('verdict')} | Hard fails: {len(res.get('hard_fails', []))} | Report: {res.get('sync_report_html', '')}",
        res,
    )


@mcp.tool(
    name="scan_multi_video_root",
    description="Scan a parent folder containing multiple video subfolders across ANY channels; auto-detects channel, VO audio, clips count, and optional reference video.",
    meta=BOTH_META,
)
def scan_multi_video_root_tool(root_dir: str, default_channel_key: str = "robert") -> CallToolResult:
    res = setup_job.scan_multi_video_root(root_dir, default_channel_key=default_channel_key)
    return _tool_result(f"Found {res.get('found_count', 0)} video folder(s).", res)


@mcp.tool(
    name="list_motion_templates",
    description="List v10.1 40+ Broadcast Motion Templates (motion_templates_v10/CATALOG_40_TEMPLATES.json) + legacy v9 manifest.",
    meta=BOTH_META,
)
def list_motion_templates_tool() -> CallToolResult:
    mf = mor.load_manifest()
    v10 = _load_json_safe(STUDIO_ROOT / "motion_templates_v10" / "CATALOG_40_TEMPLATES.json", {}) or {}
    combined = {**mf, "v10_catalog": v10}
    v10_cnt = len(v10.get("templates", []))
    return _tool_result(f"Loaded {v10_cnt} v10.1 templates + {len(mf.get('templates', {}))} legacy templates.", combined)


@mcp.tool(
    name="render_motion_overlay",
    description="Render a single transparent alpha motion graphic clip (.webm VP9 yuva420p or .mov ProRes 4444) via Playwright + FFmpeg.",
    meta=BOTH_META,
)
def render_motion_overlay_tool(
    overlay_spec: dict[str, Any],
    output_path: str,
    fps: int = 30,
    codec: str = "webm",
    preview_png: str = "",
) -> CallToolResult:
    res = mor.render_overlay_clip(overlay_spec, output_path, fps=fps, codec=codec, preview_png=preview_png or None)
    return _tool_result(f"Rendered overlay: {res.get('overlay_path')}", res)


@mcp.tool(
    name="render_30s_motion_sample",
    description="Render mandatory 30-second sample preview with composited transparent motion overlays before full video render.",
    meta=BOTH_META,
)
def render_30s_motion_sample_tool(
    base_mp4: str,
    recipe_file: str,
    output_sample_mp4: str,
    sample_sec: float = 30.0,
    codec: str = "webm",
) -> CallToolResult:
    res = mor.render_30s_sample(base_mp4, recipe_file, output_sample_mp4, sample_sec=sample_sec, codec=codec)
    return _tool_result(f"30s Sample ready: {res.get('sample_mp4')} ({res.get('overlays_included')} overlays)", res)


@mcp.tool(
    name="check_channel_mastery",
    description="Inspect skill_memory.json, Mastery Level (0-3), proof_streak, analyzed_refs count, and 14-day/10-video Freshness Clock reminder for a channel.",
    meta=BOTH_META,
)
def check_channel_mastery_tool(channel_key: str) -> CallToolResult:
    fresh = cstore.check_freshness_clock(channel_key)
    mem = cstore.load_skill_memory(channel_key)
    data = {**fresh, "skill_memory": mem}
    msg = f"{channel_key}: Level {fresh['mastery_level']} ({fresh['mastery_label']}) | Refs: {fresh['analyzed_refs_count']} | Streak: {fresh['proof_streak']}"
    if fresh.get("reminder_roman_urdu"):
        msg += f" | {fresh['reminder_roman_urdu']}"
    return _tool_result(msg, data)


@mcp.tool(
    name="check_intake_gates",
    description="Run Compulsory Asset Intake Gate check (real BGM tracks, Faceless VO, first-time reference video) before starting an edit job.",
    meta=BOTH_META,
)
def check_intake_gates_tool(
    channel_key: str,
    clips_dir: str = "",
    vo_audio_path: str = "",
    reference_video_path: str = "",
    allow_fallback_override: bool = False,
) -> CallToolResult:
    ch = reg.load_all_channels().get(channel_key, {"key": channel_key, "niche": "slow_english", "workflow_type": "slow_english"})
    cfg = reg.load_editor_config()
    wf = ch.get("workflow_type") or ch.get("niche", "slow_english")
    music_dir = cfg.get("faceless_music_dir") if wf == "faceless" else cfg.get("slow_english_music_dir")
    res = setup_job.check_compulsory_intake_gates(
        {
            "channel_key": channel_key,
            "niche": wf,
            "clips_dir": clips_dir,
            "vo_audio_path": vo_audio_path,
            "reference_video_path": reference_video_path,
            "music_dir": music_dir,
        },
        allow_fallback_override=allow_fallback_override,
    )
    msg = "Intake gates PASSED." if res["ok"] else ("BLOCKED: " + " | ".join(res["blockers"]))
    return _tool_result(msg, res)


# =============================================================================
# v10.1 NEW AUTONOMOUS MODULES: AUTO-PLUG, 5-GATE SKILL RESOLVER, MARKET-PROOF & BATCH QUEUE
# =============================================================================
@mcp.tool(
    name="auto_plug_channel",
    description="v10.1 Module 1 Auto-Plug Hook: Run reference motion forensics, 5-Gate missing-skill check, generate _EDIT_SKILL.md, and sync to VIDEO_EDITOR_MASTER_DB & VIDEO_EDITOR_MASTER_BIBLE.",
    meta=BOTH_META,
)
def auto_plug_channel_tool(
    channel_slug: str,
    channel_name: str = "",
    workflow: str = "faceless",
    ref: str = "",
    channel_id: str = "",
    ast_style: str = "",
    palette: str = "",
    extra_needs: str = "",
    dry_run: bool = False,
) -> CallToolResult:
    extra = [x.strip() for x in extra_needs.split(",") if x.strip()]
    res = autoplug.run_auto_plug(
        channel_slug=channel_slug,
        channel_name=channel_name,
        workflow=workflow,
        ref=ref,
        channel_id=channel_id,
        ast_style=ast_style,
        palette=palette,
        extra_needs=extra,
        skip_cloud=dry_run,
        dry_run=dry_run,
    )
    return _tool_result(
        f"Auto-Plug {'(DRY-RUN) ' if dry_run else ''}complete for {res['channel_id']} ({res['workflow_type']}): Gaps={res['gap_summary']['missing_gap_count']}",
        {"auto_plug": res, "state": _get_studio_state()},
    )


@mcp.tool(
    name="resolve_missing_skill",
    description="v10.1 Module 2 5-Gate Missing-Skill Auto-Installer: Grade registry skills across Gates 1-5 and install or scaffold brand HTML/SVG template.",
    meta=BOTH_META,
)
def resolve_missing_skill_tool(
    need_query: str,
    channel_id: str = "CH_CUSTOM",
    workflow: str = "faceless",
    palette: str = "#0F172A,#334155,#D97706",
    dry_run: bool = False,
) -> CallToolResult:
    pal = [x.strip() for x in palette.split(",") if x.strip()]
    res = skill_res.resolve_missing_need(
        need_query=need_query,
        channel_id=channel_id,
        workflow_type=workflow,
        palette_hex=pal,
        dry_run=dry_run,
    )
    return _tool_result(f"Skill Resolver: {res.get('resolution')}", {"resolver": res, "state": _get_studio_state()})


@mcp.tool(
    name="run_market_proof_check",
    description="v10.1 Module 3 Market-Proof Auto-Updater: Run --check-only, --apply-safe (with pre-update backup snapshot & instant auto-rollback), or --weekly-market-scan.",
    meta=BOTH_META,
)
def run_market_proof_check_tool(
    mode: str = "check_only",
    skip_cloud: bool = False,
) -> CallToolResult:
    clean_mode = mode if mode in ("check_only", "apply_safe", "weekly_market_scan") else "check_only"
    res = mpu.run_updater(mode=clean_mode, skip_cloud=skip_cloud)
    return _tool_result(
        f"Market-Proof Updater ({clean_mode}): {res.get('status')}",
        {"updater": res, "state": _get_studio_state()},
    )


@mcp.tool(
    name="manage_batch_queue",
    description="v10.1 Crash-Safe Multi-Video Batch Queue (`batch_edit_queue.py`): action in [status, add, run, resume, clear] with strict workflow_type isolation per job.",
    meta=BOTH_META,
)
def manage_batch_queue_tool(
    action: str = "status",
    channel: str = "",
    workflow: str = "",
    title: str = "",
    clips_dir: str = "",
    vo_audio: str = "",
    ref_video: str = "",
    fps: int = 30,
    resolution: str = "1080p",
    dry_run: bool = False,
) -> CallToolResult:
    act = action.strip().lower()
    if act == "add":
        res = bqueue.add_job(
            channel=channel,
            workflow_type=workflow,
            title=title,
            clips_dir=clips_dir,
            vo_audio=vo_audio,
            ref_video=ref_video,
            fps=fps,
            resolution=resolution,
        )
        msg = f"Queued {res['job']['job_id']} [{res['job']['workflow_badge']}]"
    elif act in ("run", "resume"):
        res = bqueue.run_queue(resume=(act == "resume"), dry_run=dry_run)
        msg = f"Batch Queue {res.get('queue_status')}: {res.get('completed_count')}/{res.get('total_count')} complete"
    elif act == "clear":
        res = bqueue.clear_queue()
        msg = "Cleared batch queue."
    else:
        res = bqueue.get_queue_status()
        msg = f"Batch Queue: {res.get('total_count', 0)} job(s) ({res.get('queue_status')})"
    return _tool_result(msg, {"batch": res, "state": _get_studio_state()})


def main() -> None:
    cfg = reg.load_editor_config()
    sfx_dir = cfg.get("sfx_dir")
    if sfx_dir:
        try:
            sfx_gen.ensure_builtin_sfx(sfx_dir)
            sfx_gen.ensure_builtin_bgm_fallbacks(sfx_dir)
        except Exception:
            pass
    adder.register_extra_ast_channels(dry_run=False)
    parser = argparse.ArgumentParser()
    parser.add_argument("--data_dir", default="")
    parser.parse_args()
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
