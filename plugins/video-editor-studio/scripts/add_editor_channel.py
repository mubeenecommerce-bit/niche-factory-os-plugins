"""v10.1 Isolated Channel Registrar for Video Editor Studio (`add_editor_channel.py`).

Enforces strict `workflow_type: "faceless" | "slow_english"` separation so a Faceless channel
can NEVER mutate or mix with a Slow English channel, and registers the 3 extra Forged Visual DNA
Downloads channels (`AST_001` `three_brothers_anime`, `AST_002` `salman_farsi_anime`,
`AST_003` `unreal_dark3d_aviation`) cleanly inside the Faceless channel list.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
STUDIO_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import channel_registry as reg  # noqa: E402


EXTRA_AST_DOWNLOADS_CHANNELS: list[dict[str, Any]] = [
    {
        "channel_id": "AST_001",
        "key": "three_brothers_anime",
        "name": "AST_001 · Three Brothers Historical Anime (Cel 2D)",
        "workflow_type": "faceless",
        "handle": "@three_brothers_anime",
        "ast_styles": ["AST_001"],
        "palette_hex": ["#1C2D45", "#C98532", "#7D725E"],
        "hook_asl_sec": 2.4,
        "target_clip_seconds": 3.1,
        "tail_trim_sec": 1.1,
        "xfade": "dissolve",
        "bgm_mood": "historical_oud_strings_cinematic",
        "color_grade": "cel_anime_sepia_v10",
        "competitor_urls": ["https://www.youtube.com/@Borninlore/videos"],
        "notes": "v10.1 AST_001 Hand-drawn 2D historical cel anime (2.4s/3.1s ASL · ANIME_CINEMATIC_SUBTITLE_BAR · 2+1 sepia-ochre lock).",
    },
    {
        "channel_id": "AST_002",
        "key": "salman_farsi_anime",
        "name": "AST_002 · Salman Farsi Historical Anime (Theatrical 2D)",
        "workflow_type": "faceless",
        "handle": "@salman_farsi_anime",
        "ast_styles": ["AST_002"],
        "palette_hex": ["#1E324A", "#4D6778", "#D4882E"],
        "hook_asl_sec": 2.5,
        "target_clip_seconds": 3.2,
        "tail_trim_sec": 1.1,
        "xfade": "dissolve",
        "bgm_mood": "poetic_eastern_orchestral_drone",
        "color_grade": "theatrical_gold_anime_v10",
        "competitor_urls": ["https://www.youtube.com/@Borninlore/videos"],
        "notes": "v10.1 AST_002 Theatrical 2D historical anime (2.5s/3.2s ASL · ANIME_CINEMATIC_SUBTITLE_BAR + geopolitical route arcs).",
    },
    {
        "channel_id": "AST_003",
        "key": "unreal_dark3d_aviation",
        "name": "AST_003 · Unreal Dark-3D Aviation Doc (Kodachrome 35mm)",
        "workflow_type": "faceless",
        "handle": "@Yarnhub",
        "ast_styles": ["AST_003"],
        "palette_hex": ["#36402F", "#5E7A99", "#B56A2C"],
        "hook_asl_sec": 2.2,
        "target_clip_seconds": 2.9,
        "tail_trim_sec": 1.2,
        "xfade": "fadefast",
        "bgm_mood": "modern_tactical_string_tension",
        "color_grade": "iron_chronicle_v70_ast003",
        "competitor_urls": ["https://www.youtube.com/@Yarnhub/videos"],
        "notes": "v10.1 AST_003 Kodachrome 35mm Dark-3D aviation doc (2.2s/2.9s ASL · tactical radar, altitude HUD & ordnance cutaway rescue).",
    },
]


def add_channel(
    *,
    key: str,
    name: str,
    workflow_type: str,
    channel_id: str = "",
    handle: str = "",
    ast_styles: list[str] | None = None,
    palette_hex: list[str] | None = None,
    hook_asl_sec: float | None = None,
    target_clip_seconds: float = 3.5,
    tail_trim_sec: float | None = None,
    xfade: str = "dissolve",
    bgm_mood: str = "",
    color_grade: str = "",
    competitor_urls: list[str] | None = None,
    reference_video: str = "",
    edit_skill_file: str = "",
    notes: str = "",
    dry_run: bool = False,
) -> dict[str, Any]:
    wf = reg.normalize_workflow_type(workflow_type, strict=True)
    entry = reg.save_custom_channel(
        name=name,
        niche=wf,
        workflow_type=wf,
        key=key,
        channel_id=channel_id,
        handle=handle,
        ast_styles=ast_styles,
        palette_hex=palette_hex,
        hook_asl_sec=hook_asl_sec,
        target_clip_seconds=target_clip_seconds,
        tail_trim_sec=tail_trim_sec,
        xfade=xfade,
        bgm_mood=bgm_mood or ("minimal_solo_piano_ambient" if wf == "faceless" else "warm_acoustic"),
        color_grade=color_grade,
        competitor_urls=competitor_urls,
        edit_skill_file=edit_skill_file,
        notes=notes,
        dry_run=dry_run,
    )
    if not dry_run and (competitor_urls or reference_video):
        refs = [reference_video.strip()] if reference_video.strip() else []
        reg.save_channel_references(entry["key"], competitor_urls or [], refs)
    return {
        "ok": True,
        "dry_run": dry_run,
        "workflow_type": wf,
        "channel": entry,
    }


def register_extra_ast_channels(dry_run: bool = False) -> dict[str, Any]:
    registered: list[dict[str, Any]] = []
    for spec in EXTRA_AST_DOWNLOADS_CHANNELS:
        res = add_channel(
            key=spec["key"],
            channel_id=spec["channel_id"],
            name=spec["name"],
            workflow_type=spec["workflow_type"],
            handle=spec["handle"],
            ast_styles=spec["ast_styles"],
            palette_hex=spec["palette_hex"],
            hook_asl_sec=spec["hook_asl_sec"],
            target_clip_seconds=spec["target_clip_seconds"],
            tail_trim_sec=spec["tail_trim_sec"],
            xfade=spec["xfade"],
            bgm_mood=spec["bgm_mood"],
            color_grade=spec["color_grade"],
            competitor_urls=spec["competitor_urls"],
            notes=spec["notes"],
            dry_run=dry_run,
        )
        registered.append(res["channel"])

    faceless_keys = [c["key"] for c in reg.get_channels_by_workflow("faceless")]
    slow_keys = [c["key"] for c in reg.get_channels_by_workflow("slow_english")]
    overlap = sorted(set(faceless_keys) & set(slow_keys))
    return {
        "ok": len(overlap) == 0,
        "dry_run": dry_run,
        "registered_extra_ast": [c["key"] for c in registered],
        "faceless_count": len(faceless_keys),
        "slow_english_count": len(slow_keys),
        "cross_workflow_overlap": overlap,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Register a Faceless or Slow English channel with strict workflow isolation.")
    ap.add_argument("--register-extra-ast", action="store_true", help="Register AST_001, AST_002, AST_003 inside Faceless list.")
    ap.add_argument("--list", choices=["all", "faceless", "slow_english"], default="", help="List isolated channels.")
    ap.add_argument("--key", "--slug", dest="key", default="", help="Channel slug/key (e.g. ocean_mysteries)")
    ap.add_argument("--id", dest="channel_id", default="", help="Channel ID (e.g. CH_018 or AST_001)")
    ap.add_argument("--name", default="", help="Display name")
    ap.add_argument("--workflow", default="faceless", help="Strictly 'faceless' or 'slow_english'")
    ap.add_argument("--handle", default="", help="YouTube handle")
    ap.add_argument("--ast-style", default="", help="Comma-separated AST style IDs")
    ap.add_argument("--palette", default="", help="Comma-separated 3 hex colors (#primary,#secondary,#accent)")
    ap.add_argument("--hook-asl", type=float, default=None, help="Hook ASL seconds (0:00-0:30)")
    ap.add_argument("--body-asl", type=float, default=3.5, help="Body target clip seconds")
    ap.add_argument("--tail-trim", type=float, default=None, help="Tail trim seconds")
    ap.add_argument("--xfade", default="dissolve", help="FFmpeg xfade transition")
    ap.add_argument("--bgm-mood", default="", help="BGM mood tag")
    ap.add_argument("--lut", default="", help="Color grade / LUT identifier")
    ap.add_argument("--ref", default="", help="Local reference video or YouTube URL")
    ap.add_argument("--notes", default="", help="Summary notes")
    ap.add_argument("--dry-run", action="store_true", help="Validate without mutating workspace files")
    args = ap.parse_args()

    if args.register_extra_ast:
        out = register_extra_ast_channels(dry_run=args.dry_run)
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0 if out["ok"] else 1

    if args.list:
        if args.list == "all":
            data = {
                "faceless": [c["key"] for c in reg.get_channels_by_workflow("faceless")],
                "slow_english": [c["key"] for c in reg.get_channels_by_workflow("slow_english")],
            }
        else:
            data = {
                "workflow_type": args.list,
                "channels": [
                    {"channel_id": c.get("channel_id"), "key": c["key"], "name": c["name"], "workflow_type": c["workflow_type"]}
                    for c in reg.get_channels_by_workflow(args.list)
                ],
            }
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0

    if not args.name and not args.key:
        ap.error("Provide --name (and optional --key) or --register-extra-ast or --list.")

    ast_list = [s.strip() for s in args.ast_style.split(",") if s.strip()]
    pal_list = [h.strip() for h in args.palette.split(",") if h.strip()]
    comp_urls = [args.ref.strip()] if args.ref.strip().startswith(("http://", "https://")) else []
    ref_vid = "" if comp_urls else args.ref.strip()

    res = add_channel(
        key=args.key or args.name,
        channel_id=args.channel_id,
        name=args.name or args.key.replace("_", " ").title(),
        workflow_type=args.workflow,
        handle=args.handle,
        ast_styles=ast_list,
        palette_hex=pal_list or None,
        hook_asl_sec=args.hook_asl,
        target_clip_seconds=args.body_asl,
        tail_trim_sec=args.tail_trim,
        xfade=args.xfade,
        bgm_mood=args.bgm_mood,
        color_grade=args.lut,
        competitor_urls=comp_urls,
        reference_video=ref_vid,
        notes=args.notes,
        dry_run=args.dry_run,
    )
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
