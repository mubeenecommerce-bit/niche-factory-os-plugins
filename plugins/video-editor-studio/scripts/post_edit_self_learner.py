#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Video Editor OS v10.1 — Autonomous Post-Edit Self-Learner & Day-by-Day Memory Engine.

Runs automatically at the end of every edit job (and supports `--feedback "<note>"` CLI):
  1. Appends dated entry to `memory/daily_editor_evolution_log.md`
  2. Updates `memory/CHANNEL_EDIT_MEMORY.json` (rolling avg Hook/Body ASL, MG%, LUFS, template win rates, flaw counts)
  3. Updates `memory/RESCUE_PATTERNS_DB.json` (Flow flaw -> winning rescue template weights)
  4. Appends concise bullet under `## LEARNED EPISODE REFINEMENTS` inside `channel_edit_skills/<CH>_EDIT_SKILL.md`
     (with strict deduplication so existing bullets are never repeated)
  5. Exposes structured 12-column row & JSON hook ready for `VIDEO_EDITOR_MASTER_DB` Tab `04_Jobs_Rescues_&_Evolution`!
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
STUDIO_ROOT = SCRIPT_DIR.parent
MEMORY_DIR = STUDIO_ROOT / "memory"
SKILLS_DIR = STUDIO_ROOT / "channel_edit_skills"

EVOLUTION_LOG_MD = MEMORY_DIR / "daily_editor_evolution_log.md"
CHANNEL_MEMORY_JSON = MEMORY_DIR / "CHANNEL_EDIT_MEMORY.json"
RESCUE_PATTERNS_JSON = MEMORY_DIR / "RESCUE_PATTERNS_DB.json"

SLUG_TO_CHANNEL_ID = {
    "the_opening": "CH_001",
    "born_in_lore": "CH_002",
    "forgotten_fleet": "CH_003",
    "beyond_the_blue": "CH_004",
    "fatally_curious": "CH_005",
    "grim_history_2d": "CH_009",
    "lost_motors_archive": "CH_010",
    "imaginary_survival_pov": "CH_011",
    "iron_chronicle_3d": "CH_012",
    "pov_science_explores": "CH_014",
    "three_brothers_anime": "AST_001",
    "salman_farsi_anime": "AST_002",
    "unreal_dark3d_aviation": "AST_003",
}
CHANNEL_ID_TO_SLUG = {v: k for k, v in SLUG_TO_CHANNEL_ID.items()}

TAB04_COLUMNS = [
    "Log_ID",
    "Date",
    "Event_Type",
    "Channel_ID",
    "Workflow_Type",
    "Total_Clips",
    "Code_Rescued",
    "Final_ASL_&_MG%",
    "Measured_LUFS",
    "QA_Result",
    "What_Changed_Or_Learned",
    "Rollback_Backup",
]


def _load_json(path: Path, default: dict[str, Any]) -> dict[str, Any]:
    if path.is_file():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            pass
    return json.loads(json.dumps(default))


def _rolling(old_val: float, new_val: float, prev_count: int) -> float:
    if prev_count <= 0:
        return round(new_val, 2)
    weight_new = min(0.5, max(0.18, 1.0 / float(prev_count + 1)))
    return round(old_val * (1.0 - weight_new) + new_val * weight_new, 2)


def find_channel_edit_skill_md(channel_slug: str, channel_id: str) -> Path | None:
    """Locate `channel_edit_skills/<ID>_<slug>_EDIT_SKILL.md` or `<slug>_EDIT_SKILL.md` if present."""
    if not SKILLS_DIR.is_dir():
        return None
    candidates = [
        SKILLS_DIR / f"{channel_id}_{channel_slug}_EDIT_SKILL.md",
        SKILLS_DIR / f"{channel_slug}_EDIT_SKILL.md",
        SKILLS_DIR / f"{channel_id}_EDIT_SKILL.md",
    ]
    for c in candidates:
        if c.is_file():
            return c
    for md in sorted(SKILLS_DIR.glob("*_EDIT_SKILL.md")):
        low = md.name.lower()
        if channel_slug.lower() in low or (channel_id and channel_id.lower() in low):
            return md
    return None


def append_skill_refinement_bullet(skill_md_path: Path, bullet_text: str, dry_run: bool = False) -> dict[str, Any]:
    """Append a concise bullet under `## LEARNED EPISODE REFINEMENTS` without duplicating existing bullets."""
    if not skill_md_path.is_file():
        return {"updated": False, "reason": "skill_file_not_found", "path": str(skill_md_path)}

    content = skill_md_path.read_text(encoding="utf-8")
    clean_bullet = bullet_text.strip().lstrip("-*").strip()
    # Normalize without leading date bracket for duplicate check so same lesson isn't spammed
    norm_core = re.sub(r"^\[?\d{4}-\d{2}-\d{2}\]?\s*[:\-·]?\s*", "", clean_bullet).strip().lower()
    norm_core = re.sub(r"\s+", " ", norm_core)

    for existing_line in content.splitlines():
        s_line = existing_line.strip()
        if s_line.startswith(("-", "*")):
            ex_core = re.sub(r"^[\-\*]\s*\[?\d{4}-\d{2}-\d{2}\]?\s*[:\-·]?\s*", "", s_line).strip().lower()
            ex_core = re.sub(r"\s+", " ", ex_core)
            if ex_core == norm_core:
                return {"updated": False, "reason": "duplicate_skipped", "path": str(skill_md_path)}

    formatted_bullet = f"- {clean_bullet}"
    heading_rx = re.compile(r"^(##\s+LEARNED EPISODE REFINEMENTS[^\n]*)$", re.IGNORECASE | re.MULTILINE)
    m = heading_rx.search(content)
    if m:
        insert_pos = m.end()
        # Find end of the LEARNED EPISODE REFINEMENTS section (before next `## ` heading or EOF)
        next_h = re.search(r"^##\s+", content[insert_pos:], flags=re.MULTILINE)
        if next_h:
            sec_end = insert_pos + next_h.start()
            sec_body = content[insert_pos:sec_end].rstrip()
            new_content = content[:insert_pos] + sec_body + "\n" + formatted_bullet + "\n\n" + content[sec_end:]
        else:
            new_content = content.rstrip() + "\n" + formatted_bullet + "\n"
    else:
        new_content = (
            content.rstrip()
            + "\n\n## LEARNED EPISODE REFINEMENTS (Auto-Updated Day-by-Day)\n\n"
            + formatted_bullet
            + "\n"
        )

    if not dry_run:
        skill_md_path.write_text(new_content, encoding="utf-8")
    return {"updated": True, "path": str(skill_md_path), "bullet": formatted_bullet, "dry_run": dry_run}


def build_tab04_evolution_row(
    log_id: str,
    date_str: str,
    event_type: str,
    channel_id: str,
    workflow_type: str,
    total_clips: int,
    code_rescued: int,
    hook_asl: float,
    body_asl: float,
    mg_pct: float,
    measured_lufs: float,
    qa_result: str,
    learned_note: str,
    rollback_backup: str = "N/A",
) -> dict[str, Any]:
    """Return exact 12-column dict + ordered row values for VIDEO_EDITOR_MASTER_DB Tab `04_Jobs_Rescues_&_Evolution`."""
    row_dict = {
        "Log_ID": log_id,
        "Date": date_str,
        "Event_Type": event_type,
        "Channel_ID": channel_id,
        "Workflow_Type": workflow_type,
        "Total_Clips": int(total_clips),
        "Code_Rescued": int(code_rescued),
        "Final_ASL_&_MG%": f"{hook_asl:.1f}s Hook / {body_asl:.1f}s Body | {mg_pct:.1f}% MG",
        "Measured_LUFS": f"{measured_lufs:.1f} LUFS / -1.0 dBTP",
        "QA_Result": qa_result,
        "What_Changed_Or_Learned": learned_note,
        "Rollback_Backup": rollback_backup,
    }
    return {
        "columns": TAB04_COLUMNS,
        "dict": row_dict,
        "values": [row_dict[col] for col in TAB04_COLUMNS],
    }


def record_completed_job(
    channel_key: str,
    workflow_type: str = "faceless",
    total_clips: int = 10,
    code_rescued: int = 2,
    overlays_applied: int = 1,
    hook_asl_sec: float = 2.8,
    body_asl_sec: float = 3.6,
    mg_pct: float = 30.0,
    measured_lufs: float = -14.0,
    qa_result: str = "PASS",
    gate_hits: dict[str, int] | None = None,
    templates_used: list[str] | None = None,
    feedback_note: str = "",
    event_type: str = "AUTONOMOUS_EDIT_JOB",
    rollback_backup: str = "N/A",
    skill_file_override: str | Path | None = None,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Execute full post-edit self-learning cycle across all 3 memory stores + channel skill MD + Tab 04 hook."""
    raw_ch = (channel_key or "lost_motors_archive").strip()
    slug = CHANNEL_ID_TO_SLUG.get(raw_ch.upper(), raw_ch.lower())
    ch_id = SLUG_TO_CHANNEL_ID.get(slug, raw_ch.upper() if raw_ch.upper().startswith(("CH_", "AST_")) else f"CUSTOM_{slug.upper()}")
    wf = (workflow_type or "faceless").strip().lower()

    now = datetime.now(timezone.utc)
    date_str = now.strftime("%Y-%m-%d")
    ts_compact = now.strftime("%Y%m%d_%H%M%S")
    log_id = f"EVO_{ts_compact}_{ch_id}"

    MEMORY_DIR.mkdir(parents=True, exist_ok=True)
    mem_data = _load_json(CHANNEL_MEMORY_JSON, {"schema_version": "10.1.0", "strict_workflow_isolation": True, "channels": {}, "tab04_evolution_feed": []})
    rescue_db = _load_json(RESCUE_PATTERNS_JSON, {"schema_version": "10.1.0", "domain_rescue_matrix": {}})

    # 1. Update CHANNEL_EDIT_MEMORY.json
    channels_map = mem_data.setdefault("channels", {})
    ch_entry = channels_map.get(slug) or {
        "channel_id": ch_id,
        "workflow_type": wf,
        "linked_ast": ch_id if ch_id.startswith("AST_") else "CUSTOM",
        "jobs_completed": 0,
        "rolling_avg_hook_asl_sec": hook_asl_sec,
        "rolling_avg_body_asl_sec": body_asl_sec,
        "rolling_avg_mg_pct": mg_pct if wf == "faceless" else 0.0,
        "rolling_avg_lufs": measured_lufs,
        "total_clips_inspected": 0,
        "total_code_rescued": 0,
        "total_overlays_applied": 0,
        "flaw_counts_by_gate": {f"G{i}": 0 for i in range(1, 8)},
        "template_win_rates": {},
        "recent_feedback_notes": [],
    }
    prev_jobs = int(ch_entry.get("jobs_completed", 0))
    ch_entry["workflow_type"] = wf
    ch_entry["jobs_completed"] = prev_jobs + 1
    ch_entry["rolling_avg_hook_asl_sec"] = _rolling(float(ch_entry.get("rolling_avg_hook_asl_sec", hook_asl_sec)), hook_asl_sec, prev_jobs)
    ch_entry["rolling_avg_body_asl_sec"] = _rolling(float(ch_entry.get("rolling_avg_body_asl_sec", body_asl_sec)), body_asl_sec, prev_jobs)
    ch_entry["rolling_avg_mg_pct"] = _rolling(float(ch_entry.get("rolling_avg_mg_pct", mg_pct)), mg_pct if wf == "faceless" else 0.0, prev_jobs)
    ch_entry["rolling_avg_lufs"] = _rolling(float(ch_entry.get("rolling_avg_lufs", measured_lufs)), measured_lufs, prev_jobs)
    ch_entry["total_clips_inspected"] = int(ch_entry.get("total_clips_inspected", 0)) + int(total_clips)
    ch_entry["total_code_rescued"] = int(ch_entry.get("total_code_rescued", 0)) + (int(code_rescued) if wf == "faceless" else 0)
    ch_entry["total_overlays_applied"] = int(ch_entry.get("total_overlays_applied", 0)) + (int(overlays_applied) if wf == "faceless" else 0)

    flaw_map = ch_entry.setdefault("flaw_counts_by_gate", {f"G{i}": 0 for i in range(1, 8)})
    for gk, gv in (gate_hits or {}).items():
        short_g = gk.split("_")[0]
        if short_g in flaw_map:
            flaw_map[short_g] = int(flaw_map.get(short_g, 0)) + int(gv)

    qa_passed = "PASS" in qa_result.upper()
    win_rates = ch_entry.setdefault("template_win_rates", {})
    used_tpls = [t for t in (templates_used or []) if t]
    for tid in used_tpls:
        old_wr = float(win_rates.get(tid, 0.92))
        win_rates[tid] = round(min(1.0, max(0.1, old_wr * 0.8 + (1.0 if qa_passed else 0.4) * 0.2)), 3)

    learned_summary = (
        feedback_note.strip()
        if feedback_note.strip()
        else (
            f"Completed {wf} edit ({total_clips} scenes, {code_rescued} code-rescues, {overlays_applied} overlays, "
            f"{mg_pct:.1f}% MG, {measured_lufs:.1f} LUFS -> {qa_result})."
            + (f" Winning templates: {', '.join(sorted(set(used_tpls))[:4])}." if used_tpls else "")
        )
    )

    notes_list = list(ch_entry.get("recent_feedback_notes") or [])
    dated_note = f"[{date_str}] {learned_summary}"
    if dated_note not in notes_list:
        notes_list.append(dated_note)
    ch_entry["recent_feedback_notes"] = notes_list[-12:]
    ch_entry["last_updated"] = now.isoformat()
    channels_map[slug] = ch_entry

    # 2. Update RESCUE_PATTERNS_DB.json template weights based on QA outcome & feedback
    patterns_updated = 0
    if wf == "faceless" and used_tpls:
        delta = 0.01 if qa_passed else -0.03
        for dom_spec in (rescue_db.get("domain_rescue_matrix") or {}).values():
            for bucket in ("full_rescue_templates", "overlay_templates"):
                for item in dom_spec.get(bucket) or []:
                    if item.get("template_id") in used_tpls:
                        item["uses"] = int(item.get("uses", 0)) + 1
                        if qa_passed:
                            item["wins"] = int(item.get("wins", 0)) + 1
                        item["weight"] = round(min(0.99, max(0.30, float(item.get("weight", 0.90)) + delta)), 3)
                        patterns_updated += 1
        rescue_db["updated_at"] = now.isoformat()

    # 3. Build Tab 04 row for VIDEO_EDITOR_MASTER_DB (`04_Jobs_Rescues_&_Evolution`)
    if feedback_note.strip() and event_type == "AUTONOMOUS_EDIT_JOB":
        event_type = "OPERATOR_FEEDBACK_REFINEMENT"
    tab04 = build_tab04_evolution_row(
        log_id=log_id,
        date_str=date_str,
        event_type=event_type,
        channel_id=ch_id,
        workflow_type=wf,
        total_clips=total_clips,
        code_rescued=code_rescued if wf == "faceless" else 0,
        hook_asl=hook_asl_sec,
        body_asl=body_asl_sec,
        mg_pct=mg_pct if wf == "faceless" else 0.0,
        measured_lufs=measured_lufs,
        qa_result=qa_result,
        learned_note=learned_summary,
        rollback_backup=rollback_backup,
    )
    feed = list(mem_data.get("tab04_evolution_feed") or [])
    feed.append(tab04["dict"])
    mem_data["tab04_evolution_feed"] = feed[-200:]
    mem_data["updated_at"] = now.isoformat()

    # 4. Append dated entry to memory/daily_editor_evolution_log.md
    md_entry = (
        f"\n## [{date_str}] `{log_id}` · `{event_type}` · `{ch_id}` (`{slug}` · `{wf}`)\n"
        f"- **Telemetry:** `{total_clips}` scenes | `{code_rescued if wf == 'faceless' else 0}` code-rescued | "
        f"`{overlays_applied if wf == 'faceless' else 0}` overlays | `{hook_asl_sec:.1f}s / {body_asl_sec:.1f}s` ASL | "
        f"`{mg_pct if wf == 'faceless' else 0.0:.1f}%` MG | `{measured_lufs:.1f} LUFS` | **QA:** `{qa_result}`\n"
        f"- **Learned Refinement:** {learned_summary}\n"
    )

    if not dry_run:
        CHANNEL_MEMORY_JSON.write_text(json.dumps(mem_data, indent=2, ensure_ascii=False), encoding="utf-8")
        RESCUE_PATTERNS_JSON.write_text(json.dumps(rescue_db, indent=2, ensure_ascii=False), encoding="utf-8")
        if EVOLUTION_LOG_MD.is_file():
            existing_md = EVOLUTION_LOG_MD.read_text(encoding="utf-8")
        else:
            existing_md = "# Video Editor OS v10.1 — Daily Autonomous Evolution & Self-Learning Log\n"
        EVOLUTION_LOG_MD.write_text(existing_md.rstrip() + "\n" + md_entry, encoding="utf-8")

    # 5. Append deduplicated bullet under `## LEARNED EPISODE REFINEMENTS` in `channel_edit_skills/<CH>_EDIT_SKILL.md`
    skill_path = Path(skill_file_override) if skill_file_override else find_channel_edit_skill_md(slug, ch_id)
    bullet_str = f"[{date_str}] {learned_summary}"
    if skill_path and skill_path.is_file():
        skill_update = append_skill_refinement_bullet(skill_path, bullet_str, dry_run=dry_run)
    else:
        skill_update = {"updated": False, "reason": "skill_md_not_present_yet", "expected_slug": slug}

    return {
        "ok": True,
        "dry_run": dry_run,
        "log_id": log_id,
        "channel_id": ch_id,
        "channel_slug": slug,
        "workflow_type": wf,
        "evolution_log_path": str(EVOLUTION_LOG_MD),
        "channel_memory_path": str(CHANNEL_MEMORY_JSON),
        "rescue_patterns_path": str(RESCUE_PATTERNS_JSON),
        "rescue_weights_updated": patterns_updated,
        "skill_md_update": skill_update,
        "master_db_tab04_row": tab04,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Video Editor OS v10.1 — Post-Edit Autonomous Self-Learner")
    ap.add_argument("--channel", default="lost_motors_archive", help="Channel slug or ID")
    ap.add_argument("--workflow", choices=["faceless", "slow_english"], default="faceless")
    ap.add_argument("--plan-json", default="", help="Optional EDIT_DIRECTOR_PLAN.json to extract metrics automatically")
    ap.add_argument("--job-json", default="", help="Optional master_assembler_v10 output JSON")
    ap.add_argument("--total-clips", type=int, default=10)
    ap.add_argument("--code-rescued", type=int, default=2)
    ap.add_argument("--overlays", type=int, default=1)
    ap.add_argument("--hook-asl", type=float, default=2.8)
    ap.add_argument("--body-asl", type=float, default=3.6)
    ap.add_argument("--mg-pct", type=float, default=30.0)
    ap.add_argument("--lufs", type=float, default=-14.0)
    ap.add_argument("--qa-result", default="PASS")
    ap.add_argument("--feedback", default="", help="Operator feedback or learned episode refinement note")
    ap.add_argument("--event-type", default="AUTONOMOUS_EDIT_JOB")
    ap.add_argument("--skill-file", default="", help="Optional explicit _EDIT_SKILL.md path")
    ap.add_argument("--dry-run", action="store_true", help="Compute Tab 04 row & diff without mutating files")
    args = ap.parse_args()

    total_clips = args.total_clips
    code_rescued = args.code_rescued
    overlays = args.overlays
    hook_asl = args.hook_asl
    body_asl = args.body_asl
    mg_pct = args.mg_pct
    lufs = args.lufs
    qa_res = args.qa_result
    gate_hits: dict[str, int] = {}
    templates_used: list[str] = []
    channel = args.channel
    workflow = args.workflow

    if args.plan_json and Path(args.plan_json).is_file():
        plan = json.loads(Path(args.plan_json).read_text(encoding="utf-8"))
        channel = str(plan.get("channel_slug") or channel)
        workflow = str(plan.get("workflow_type") or workflow)
        total_clips = int(plan.get("total_scenes") or total_clips)
        act = plan.get("action_summary") or {}
        code_rescued = int(act.get("RESCUE_WITH_CODE", 0))
        overlays = int(act.get("ENHANCE_WITH_OVERLAY", 0))
        bal = plan.get("editorial_mg_balance") or {}
        mg_pct = float(bal.get("mg_scene_pct", mg_pct))
        pac = plan.get("channel_pacing") or {}
        hook_asl = float(pac.get("hook_asl_sec", hook_asl))
        body_asl = float(pac.get("body_asl_sec", body_asl))
        gate_hits = dict(plan.get("gate_hit_counts") or {})
        templates_used = [str(s.get("template_id")) for s in (plan.get("scenes") or []) if s.get("template_id")]

    if args.job_json and Path(args.job_json).is_file():
        job = json.loads(Path(args.job_json).read_text(encoding="utf-8"))
        lufs = float(job.get("measured_lufs", lufs))
        qa_res = str(job.get("qa_result", qa_res))

    res = record_completed_job(
        channel_key=channel,
        workflow_type=workflow,
        total_clips=total_clips,
        code_rescued=code_rescued,
        overlays_applied=overlays,
        hook_asl_sec=hook_asl,
        body_asl_sec=body_asl,
        mg_pct=mg_pct,
        measured_lufs=lufs,
        qa_result=qa_res,
        gate_hits=gate_hits,
        templates_used=templates_used,
        feedback_note=args.feedback,
        event_type=args.event_type,
        skill_file_override=args.skill_file or None,
        dry_run=args.dry_run,
    )
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
