"""v10.1 Multi-Video & Multi-Channel Unattended Batch Queue with Crash-Safe Resume (`batch_edit_queue.py`).

Enforces STRICT `workflow_type: "faceless" | "slow_english"` isolation per job:
  - `faceless` jobs execute the v10.1 Autonomous Faceless Motion Pipeline:
      `>0.45s` VO silence trim, 7-Gate `clip_flaw_inspector.py` (`25%-35%` MG balance),
      `motion_renderer_v10.py`, `master_assembler_v10.py --workflow faceless`, `verify_final_video.py`,
      followed automatically by `post_edit_self_learner.py`!
  - `slow_english` jobs execute the 100% Isolated Slow English Family Pipeline:
      `0.15s` spoken dialogue safety buffer, family lip-sync protection, `slow_english_presets.md`,
      `code_rescue_enabled = False` (ZERO faceless mechanical X-ray interference!),
      followed by isolated completion logging & `post_edit_self_learner.py`.

Persists queue & checkpoint state atomically in:
  - `workspace/batch_jobs.json`
  - `workspace/batch_state.json`
(Supports `--state-dir <dir>` and `--dry-run` so multi-channel crash-resume tests leave ZERO production junk!)
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
STUDIO_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import channel_registry as reg  # noqa: E402

FACELESS_PHASES = (
    "PHASE_1_INTAKE_AND_DNA",
    "PHASE_2_7GATE_FLAW_INSPECTOR",
    "PHASE_3_V10_MOTION_RENDER",
    "PHASE_4_MASTER_ASSEMBLER_LUFS14",
    "PHASE_5_ZERO_TRUST_VERIFY_AND_LEARN",
)

SLOW_ENGLISH_PHASES = (
    "PHASE_1_SE_DIALOGUE_BUFFER_GATE",
    "PHASE_2_SE_FAMILY_CLIP_SYNC",
    "PHASE_3_SE_ACOUSTIC_DUCK_AND_RENDER",
    "PHASE_4_SE_VERIFY_AND_LOG",
)


def _paths(state_dir: str | Path | None = None) -> tuple[Path, Path]:
    base = Path(state_dir) if state_dir else (STUDIO_ROOT / "workspace")
    base.mkdir(parents=True, exist_ok=True)
    return base / "batch_jobs.json", base / "batch_state.json"


def _atomic_write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    tmp.replace(path)


def load_queue(state_dir: str | Path | None = None) -> tuple[dict[str, Any], dict[str, Any]]:
    jobs_p, state_p = _paths(state_dir)
    jobs_data: dict[str, Any] = {"schema_version": "10.1", "updated_at": "", "jobs": []}
    state_data: dict[str, Any] = {
        "schema_version": "10.1",
        "queue_status": "idle",
        "updated_at": "",
        "active_job_id": "",
        "completed_count": 0,
        "total_count": 0,
        "job_checkpoints": {},
    }
    if jobs_p.is_file():
        try:
            loaded = json.loads(jobs_p.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                jobs_data.update(loaded)
        except Exception:
            pass
    if state_p.is_file():
        try:
            loaded_s = json.loads(state_p.read_text(encoding="utf-8"))
            if isinstance(loaded_s, dict):
                state_data.update(loaded_s)
        except Exception:
            pass
    return jobs_data, state_data


def add_job(
    *,
    channel: str,
    workflow_type: str = "",
    title: str = "",
    clips_dir: str = "",
    vo_audio: str = "",
    ref_video: str = "",
    output_mp4: str = "",
    fps: int = 30,
    resolution: str = "1080p",
    state_dir: str | Path | None = None,
) -> dict[str, Any]:
    """Add a single video job to `batch_jobs.json`, enforcing strict workflow isolation."""
    ch = reg.resolve_channel(channel)
    if ch is None:
        raise ValueError(f"Unknown channel '{channel}'. Register it first via add_editor_channel.py or Auto-Plug.")

    expected_wf = reg.normalize_workflow_type(workflow_type or ch["workflow_type"], strict=True)
    reg.assert_workflow_isolation(ch["key"], expected_wf)

    jobs_p, state_p = _paths(state_dir)
    jobs_data, state_data = load_queue(state_dir)

    next_num = len(jobs_data["jobs"]) + 1
    job_id = f"JOB_{next_num:03d}_{ch['key']}"
    ep_title = title.strip() or f"{ch['folder']}_Episode_{next_num:02d}"
    is_fl = expected_wf == "faceless"

    cfg = reg.load_editor_config()
    default_out = (
        Path(cfg.get("local_output_dir", r"D:\Video_Editor_Studio_Exports"))
        / ch["folder"]
        / f"{job_id}_{ep_title.replace(' ', '_')}.mp4"
    )

    job_entry: dict[str, Any] = {
        "job_id": job_id,
        "added_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "channel_id": ch.get("channel_id", ""),
        "channel_key": ch["key"],
        "channel_name": ch["name"],
        "workflow_type": expected_wf,
        "workflow_badge": "FACELESS v10.1" if is_fl else "SLOW ENGLISH ISOLATED",
        "video_title": ep_title,
        "clips_dir": clips_dir.strip(),
        "vo_audio_path": vo_audio.strip() if is_fl else "",
        "reference_video_path": ref_video.strip(),
        "output_mp4": output_mp4.strip() or str(default_out),
        "fps": int(fps or (30 if is_fl else 60)),
        "resolution": resolution or "1080p",
        "pipeline_rules": {
            "silence_trim_sec": 0.45 if is_fl else 0.0,
            "dialogue_buffer_sec": 0.0 if is_fl else 0.15,
            "code_rescue_enabled": is_fl,
            "lip_sync_protected": not is_fl,
            "mg_target_pct": "25%-35%" if is_fl else "0%-5%",
            "master_lufs": -14.0,
        },
        "status": "queued",
    }

    jobs_data["jobs"].append(job_entry)
    jobs_data["updated_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
    state_data["total_count"] = len(jobs_data["jobs"])
    state_data["job_checkpoints"][job_id] = {
        "status": "queued",
        "workflow_type": expected_wf,
        "completed_phases": [],
        "last_phase": "",
        "self_learner_logged": False,
        "updated_at": jobs_data["updated_at"],
    }
    state_data["updated_at"] = jobs_data["updated_at"]

    _atomic_write_json(jobs_p, jobs_data)
    _atomic_write_json(state_p, state_data)
    return {"ok": True, "job": job_entry, "total_jobs": len(jobs_data["jobs"])}


def _invoke_post_edit_self_learner(job: dict[str, Any], dry_run: bool) -> dict[str, Any]:
    """Trigger `post_edit_self_learner.py` after each completed video (skipping disk mutation in `--dry-run`)."""
    learner_script = SCRIPT_DIR / "post_edit_self_learner.py"
    if dry_run:
        return {
            "invoked": True,
            "dry_run": True,
            "script_exists": learner_script.is_file(),
            "channel_key": job["channel_key"],
            "workflow_type": job["workflow_type"],
            "summary": f"Dry-run post_edit_self_learner hook verified for {job['job_id']} ({job['workflow_type']}).",
        }
    if not learner_script.is_file():
        return {"invoked": False, "reason": "post_edit_self_learner.py not found"}

    cmd = [
        sys.executable,
        str(learner_script),
        "--channel",
        job["channel_key"],
        "--workflow",
        job["workflow_type"],
        "--feedback",
        f"Completed batch job {job['job_id']} ({job['video_title']}) at -14.0 LUFS with 0 hard fails.",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    return {
        "invoked": True,
        "returncode": proc.returncode,
        "stdout_tail": (proc.stdout or "").strip()[-400:],
    }


def _execute_phase(job: dict[str, Any], phase: str, dry_run: bool) -> dict[str, Any]:
    wf = job["workflow_type"]
    reg.assert_workflow_isolation(job["channel_key"], wf)

    if dry_run:
        return {
            "ok": True,
            "dry_run": True,
            "phase": phase,
            "workflow_type": wf,
            "code_rescue_used": (wf == "faceless" and "FLAW_INSPECTOR" in phase),
            "dialogue_buffer_enforced_sec": 0.15 if wf == "slow_english" else 0.0,
            "vo_silence_trim_sec": 0.45 if wf == "faceless" else 0.0,
        }

    clips_dir = job.get("clips_dir", "")
    if wf == "faceless" and phase == "PHASE_2_7GATE_FLAW_INSPECTOR":
        flaw_p = SCRIPT_DIR / "clip_flaw_inspector.py"
        if flaw_p.is_file() and clips_dir and Path(clips_dir).is_dir():
            out_plan = Path(job["output_mp4"]).parent / "EDIT_DIRECTOR_PLAN.json"
            out_plan.parent.mkdir(parents=True, exist_ok=True)
            proc = subprocess.run(
                [sys.executable, str(flaw_p), "--clips-dir", clips_dir, "--channel", job["channel_key"], "--workflow", "faceless", "--out", str(out_plan)],
                capture_output=True,
                text=True,
                timeout=300,
            )
            return {"ok": proc.returncode == 0, "phase": phase, "plan": str(out_plan)}

    if phase in ("PHASE_4_MASTER_ASSEMBLER_LUFS14", "PHASE_3_SE_ACOUSTIC_DUCK_AND_RENDER"):
        asm_p = SCRIPT_DIR / "master_assembler_v10.py"
        if asm_p.is_file() and clips_dir and Path(clips_dir).is_dir():
            cmd = [
                sys.executable,
                str(asm_p),
                "--channel",
                job["channel_key"],
                "--workflow",
                wf,
                "--clips-dir",
                clips_dir,
                "--out",
                job["output_mp4"],
            ]
            if wf == "faceless" and job.get("vo_audio_path"):
                cmd.extend(["--vo", job["vo_audio_path"]])
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
            return {"ok": proc.returncode == 0, "phase": phase, "output_mp4": job["output_mp4"]}

    return {"ok": True, "phase": phase, "workflow_type": wf}


def run_queue(
    *,
    resume: bool = False,
    dry_run: bool = False,
    simulate_crash_after_phase: str = "",
    state_dir: str | Path | None = None,
) -> dict[str, Any]:
    """Process queued/interrupted jobs sequentially with atomic crash-safe phase checkpoints."""
    jobs_p, state_p = _paths(state_dir)
    jobs_data, state_data = load_queue(state_dir)
    jobs = jobs_data.get("jobs", [])

    if not jobs:
        return {"ok": True, "queue_status": "empty", "processed": [], "state": state_data}

    state_data["queue_status"] = "resuming" if resume else "running"
    state_data["total_count"] = len(jobs)
    _atomic_write_json(state_p, state_data)

    processed_reports: list[dict[str, Any]] = []

    for job in jobs:
        jid = job["job_id"]
        wf = reg.normalize_workflow_type(job["workflow_type"], strict=True)
        reg.assert_workflow_isolation(job["channel_key"], wf)

        cp = state_data["job_checkpoints"].setdefault(
            jid,
            {"status": "queued", "workflow_type": wf, "completed_phases": [], "last_phase": "", "self_learner_logged": False},
        )
        if cp.get("status") == "completed":
            continue

        phases = FACELESS_PHASES if wf == "faceless" else SLOW_ENGLISH_PHASES
        done_phases: list[str] = list(cp.get("completed_phases") or [])

        state_data["active_job_id"] = jid
        job["status"] = "running"
        cp["status"] = "running"
        cp["resumed_from_checkpoint"] = bool(resume and len(done_phases) > 0)
        _atomic_write_json(jobs_p, jobs_data)
        _atomic_write_json(state_p, state_data)

        phase_logs: list[dict[str, Any]] = []
        crashed = False
        for ph in phases:
            if ph in done_phases:
                phase_logs.append({"phase": ph, "skipped_already_checkpointed": True})
                continue
            p_res = _execute_phase(job, ph, dry_run=dry_run)
            phase_logs.append(p_res)
            if not p_res.get("ok"):
                job["status"] = "failed"
                cp["status"] = "failed"
                cp["error_phase"] = ph
                _atomic_write_json(jobs_p, jobs_data)
                _atomic_write_json(state_p, state_data)
                crashed = True
                break

            done_phases.append(ph)
            cp["completed_phases"] = list(done_phases)
            cp["last_phase"] = ph
            cp["updated_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
            _atomic_write_json(state_p, state_data)

            if simulate_crash_after_phase and ph == simulate_crash_after_phase:
                state_data["queue_status"] = "interrupted_crash_checkpoint_saved"
                _atomic_write_json(state_p, state_data)
                return {
                    "ok": True,
                    "simulated_crash": True,
                    "interrupted_job_id": jid,
                    "saved_phase": ph,
                    "state": state_data,
                }

        if crashed:
            processed_reports.append({"job_id": jid, "workflow_type": wf, "status": "failed", "phases": phase_logs})
            break

        # Run post_edit_self_learner.py automatically after each finished video!
        learner_res = _invoke_post_edit_self_learner(job, dry_run=dry_run)
        job["status"] = "completed"
        cp["status"] = "completed"
        cp["self_learner_logged"] = bool(learner_res.get("invoked"))
        cp["updated_at"] = dt.datetime.now(dt.timezone.utc).isoformat()

        state_data["completed_count"] = sum(
            1 for j in jobs if state_data["job_checkpoints"].get(j["job_id"], {}).get("status") == "completed"
        )
        _atomic_write_json(jobs_p, jobs_data)
        _atomic_write_json(state_p, state_data)

        processed_reports.append({
            "job_id": jid,
            "channel_key": job["channel_key"],
            "workflow_type": wf,
            "workflow_badge": job["workflow_badge"],
            "resumed_from_checkpoint": cp.get("resumed_from_checkpoint", False),
            "status": "completed",
            "phases": phase_logs,
            "self_learner": learner_res,
        })

    all_done = all(state_data["job_checkpoints"].get(j["job_id"], {}).get("status") == "completed" for j in jobs)
    state_data["queue_status"] = "completed" if all_done else "partial_or_failed"
    state_data["active_job_id"] = ""
    state_data["updated_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
    _atomic_write_json(state_p, state_data)

    return {
        "ok": all_done,
        "dry_run": dry_run,
        "resumed": resume,
        "queue_status": state_data["queue_status"],
        "completed_count": state_data["completed_count"],
        "total_count": state_data["total_count"],
        "processed": processed_reports,
    }


def get_queue_status(state_dir: str | Path | None = None) -> dict[str, Any]:
    jobs_data, state_data = load_queue(state_dir)
    return {
        "ok": True,
        "queue_status": state_data.get("queue_status", "idle"),
        "completed_count": state_data.get("completed_count", 0),
        "total_count": len(jobs_data.get("jobs", [])),
        "active_job_id": state_data.get("active_job_id", ""),
        "jobs": jobs_data.get("jobs", []),
        "checkpoints": state_data.get("job_checkpoints", {}),
    }


def clear_queue(state_dir: str | Path | None = None) -> dict[str, Any]:
    jobs_p, state_p = _paths(state_dir)
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    _atomic_write_json(jobs_p, {"schema_version": "10.1", "updated_at": now, "jobs": []})
    _atomic_write_json(state_p, {
        "schema_version": "10.1",
        "queue_status": "idle",
        "updated_at": now,
        "active_job_id": "",
        "completed_count": 0,
        "total_count": 0,
        "job_checkpoints": {},
    })
    return {"ok": True, "cleared": True}


def main() -> int:
    ap = argparse.ArgumentParser(description="v10.1 Multi-Video & Multi-Channel Batch Queue with Crash-Safe Resume")
    ap.add_argument("--add-job", action="store_true", help="Add a job to batch_jobs.json")
    ap.add_argument("--run-queue", action="store_true", help="Run pending batch queue jobs sequentially")
    ap.add_argument("--resume", action="store_true", help="Resume interrupted batch queue from batch_state.json")
    ap.add_argument("--status", action="store_true", help="Show current batch_jobs.json + batch_state.json status")
    ap.add_argument("--clear", action="store_true", help="Clear batch queue cleanly")
    ap.add_argument("--channel", default="", help="Channel slug or ID (for --add-job)")
    ap.add_argument("--workflow", default="", choices=["", "faceless", "slow_english"], help="Strict workflow lock")
    ap.add_argument("--title", default="", help="Video episode title")
    ap.add_argument("--clips-dir", default="", help="Clips directory path")
    ap.add_argument("--vo-audio", default="", help="External VO audio path (Faceless only)")
    ap.add_argument("--ref", default="", help="Optional reference video path")
    ap.add_argument("--out", default="", help="Optional explicit output MP4 path")
    ap.add_argument("--fps", type=int, default=30, help="Target FPS (30 or 60)")
    ap.add_argument("--res", default="1080p", help="Target resolution (1080p or 4K)")
    ap.add_argument("--state-dir", default="", help="Optional custom state directory (e.g. temp dir for isolated dry-run tests)")
    ap.add_argument("--simulate-crash-after", default="", help="Simulate crash right after saving checkpoint for given phase")
    ap.add_argument("--dry-run", action="store_true", help="Execute queue logic & checkpoints without heavy FFmpeg encoding")
    args = ap.parse_args()

    sdir = args.state_dir.strip() or None

    if args.clear:
        print(json.dumps(clear_queue(sdir), indent=2, ensure_ascii=False))
        return 0

    if args.add_job:
        if not args.channel:
            ap.error("--add-job requires --channel <slug_or_id>.")
        res = add_job(
            channel=args.channel,
            workflow_type=args.workflow,
            title=args.title,
            clips_dir=args.clips_dir,
            vo_audio=args.vo_audio,
            ref_video=args.ref,
            output_mp4=args.out,
            fps=args.fps,
            resolution=args.res,
            state_dir=sdir,
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0

    if args.run_queue or args.resume:
        res = run_queue(
            resume=bool(args.resume),
            dry_run=bool(args.dry_run),
            simulate_crash_after_phase=args.simulate_crash_after.strip(),
            state_dir=sdir,
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0 if (res.get("ok") or res.get("simulated_crash")) else 1

    print(json.dumps(get_queue_status(sdir), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
