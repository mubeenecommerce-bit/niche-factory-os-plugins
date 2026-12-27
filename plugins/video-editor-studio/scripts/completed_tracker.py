"""Tracks completed edits & live multi-video progress bar (Today count, specs, QC status, Explorer links)."""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any


def _history_path(root_dir: str | Path) -> Path:
    return Path(root_dir) / "workspace" / "completed_history.json"


def _progress_path(root_dir: str | Path) -> Path:
    return Path(root_dir) / "workspace" / "job_progress.json"


def read_history(root_dir: str | Path) -> list[dict[str, Any]]:
    p = _history_path(root_dir)
    if not p.exists():
        return []
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except Exception:
        return []


def get_job_progress(root_dir: str | Path) -> dict[str, Any]:
    p = _progress_path(root_dir)
    if p.is_file():
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
        except Exception:
            pass
    return {
        "status": "idle",
        "batch_id": "",
        "total_videos": 0,
        "completed_videos": 0,
        "percent": 0,
        "current_item_id": "",
        "current_phase": "Idle",
        "message": "Ready — select clips & click Lock & Start in Chat.",
        "updated_at": "",
        "items": [],
    }


def init_job_progress(root_dir: str | Path, job: dict[str, Any], status: str = "queued") -> dict[str, Any]:
    items = []
    for it in job.get("batch_items", []):
        items.append({
            "item_id": it.get("item_id", ""),
            "video_title": it.get("video_title", ""),
            "channel_name": it.get("channel_name", ""),
            "status": "pending",
            "phase": "Queued",
            "percent": 0,
            "output_dir": it.get("output_dir", ""),
            "output_mp4": it.get("output_mp4", ""),
        })
    payload: dict[str, Any] = {
        "status": status,
        "batch_id": job.get("batch_id", ""),
        "total_videos": len(items),
        "completed_videos": 0,
        "percent": 0,
        "current_item_id": items[0]["item_id"] if items else "",
        "current_phase": "Locked in Hydrogen Medium Orchestrator",
        "message": f"Locked {len(items)} video(s) — waiting for Agent 01 start.",
        "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "items": items,
    }
    p = _progress_path(root_dir)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return payload


def update_job_progress(
    root_dir: str | Path,
    item_id: str = "",
    phase: str = "",
    item_status: str = "",
    item_percent: int | None = None,
    message: str = "",
    overall_status: str = "",
) -> dict[str, Any]:
    prog = get_job_progress(root_dir)
    items = prog.get("items", [])
    if item_id:
        prog["current_item_id"] = item_id
        for it in items:
            if it.get("item_id") == item_id:
                if phase:
                    it["phase"] = phase
                if item_status:
                    it["status"] = item_status
                if item_percent is not None:
                    it["percent"] = max(0, min(100, int(item_percent)))
                break
    if phase:
        prog["current_phase"] = phase
    if message:
        prog["message"] = message

    total = max(1, len(items)) if items else max(1, int(prog.get("total_videos", 0)))
    done_cnt = sum(1 for it in items if it.get("status") == "done")
    err_cnt = sum(1 for it in items if it.get("status") == "error")
    pct = int(round(sum(int(it.get("percent", 0)) for it in items) / total)) if items else (100 if overall_status == "completed" else 0)

    prog["completed_videos"] = done_cnt
    prog["percent"] = max(0, min(100, pct))
    if overall_status:
        prog["status"] = overall_status
    elif items and (done_cnt + err_cnt) >= len(items):
        prog["status"] = "completed" if err_cnt == 0 else "completed_with_errors"
        prog["percent"] = 100
    elif item_status == "running":
        prog["status"] = "running"

    prog["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    p = _progress_path(root_dir)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(prog, indent=2, ensure_ascii=False), encoding="utf-8")
    return prog


def record_completed_video(
    root_dir: str | Path,
    item: dict[str, Any],
    render_res: dict[str, Any],
    qc_res: dict[str, Any],
    notes: str = "",
) -> dict[str, Any]:
    today = datetime.now().strftime("%Y-%m-%d")
    entry = {
        "id": f"done_{int(datetime.now().timestamp() * 1000)}",
        "date": today,
        "completed_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "channel_key": item.get("channel_key", ""),
        "channel_name": item.get("channel_name", ""),
        "niche": item.get("niche", ""),
        "video_title": item.get("video_title", ""),
        "output_dir": item.get("output_dir", ""),
        "output_mp4": render_res.get("output_mp4") or item.get("output_mp4", ""),
        "duration": render_res.get("duration", 0),
        "resolution": render_res.get("resolution", "1920x1080"),
        "fps": render_res.get("fps", 60),
        "size_mb": render_res.get("size_mb", 0),
        "bgm_used": render_res.get("bgm_used", ""),
        "qc_passed": bool(qc_res.get("passed", False)),
        "mean_volume_db": qc_res.get("mean_volume_db", -16.0),
        "qc_preview_sheet": qc_res.get("qc_preview_sheet", ""),
        "notes": notes or f"Rendered {render_res.get('scenes_rendered', 0)} scenes clean.",
    }
    items = read_history(root_dir)
    items.insert(0, entry)
    p = _history_path(root_dir)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(items[:200], indent=2, ensure_ascii=False), encoding="utf-8")
    return entry


def get_today_summary(root_dir: str | Path) -> dict[str, Any]:
    today = datetime.now().strftime("%Y-%m-%d")
    all_items = read_history(root_dir)
    today_items = [x for x in all_items if x.get("date") == today]
    by_channel: dict[str, int] = {}
    for x in today_items:
        cn = x.get("channel_name") or x.get("channel_key") or "Unknown"
        by_channel[cn] = by_channel.get(cn, 0) + 1
    return {
        "today_date": today,
        "today_count": len(today_items),
        "total_all_time": len(all_items),
        "by_channel_today": [{"channel": k, "count": v} for k, v in by_channel.items()],
        "today_items": today_items,
        "recent_items": all_items[:25],
    }
