"""Unified 5-Plugin Auto-Sync Bridge (v5.1) — Master Hub -> ALL Agency Plugins.

Enforces Agent 00A (YPP Shield >=90/100, 0 collisions) + Agent 00B (EDIT_BLUEPRINT.json)
before syncing every channel into:
  1. Faceless Scene Breakdown Maker (custom_channels.json + v51_channels_index.json + mirrors)
  2. Video Editor Studio (auto-generated EDIT_BLUEPRINT section in faceless_presets.md + v51_blueprints_index.json)
  3. Prompting System / Prompting Maker (v51_channel_specs_index.json pointer manifest)
  4. YT Growth Strategist (v51_packaging_index.json pointer manifest)
  5. Mirrors updated plugins to D:\\Skills md design\\
"""

from __future__ import annotations

import argparse
import datetime
import json
import shutil
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import agency_channel_loader as loader  # noqa: E402

PLUGINS_ROOT = Path.home() / ".gemini" / "config" / "plugins"
FSBM_ROOT = PLUGINS_ROOT / "faceless-agency-studio"
VE_ROOT = PLUGINS_ROOT / "video-editor-studio"
FPS_ROOT = PLUGINS_ROOT / "faceless-prompt-studio"
PM_ROOT = PLUGINS_ROOT / "prompting-maker-system"
YT_ROOT = PLUGINS_ROOT / "yt-agency-intelligence"
NSM_ROOT = PLUGINS_ROOT / "new-niche-system-maker"
MIRROR_ROOT = Path(r"D:\Skills md design") if Path("D:\\").exists() else None

PRESET_KEYS = {
    "born_in_lore", "the_opening", "beyond_the_blue",
    "forgotten_fleet", "fatally_curious", "depth_theory", "deep_dive_2d_director",
}

V51_START = "<!-- V51_AUTO_BLUEPRINTS_START -->"
V51_END = "<!-- V51_AUTO_BLUEPRINTS_END -->"


def _write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def _update_ve_presets_md(channels: list[dict[str, Any]], now_iso: str) -> None:
    presets_p = VE_ROOT / "channel_systems" / "faceless_presets.md"
    if not presets_p.exists():
        return
    txt = presets_p.read_text(encoding="utf-8")
    if V51_START in txt and V51_END in txt:
        before = txt.split(V51_START)[0].rstrip()
        after = txt.split(V51_END)[1].lstrip()
    else:
        before = txt.rstrip()
        after = ""

    lines = [
        V51_START,
        f"\n## 4. v6.5 Unified Auto-Fetched Editing Fingerprints & Flow White-Dot Guards ({len(channels)} Channels · Synced `{now_iso[:10]}`)",
        "> **AUTO-GENERATED** by `sync_all_agency_plugins.py` from `D:\\Niche_Factory_Studio\\niches\\<slug>\\EDIT_BLUEPRINT.json`. Do NOT edit manually — update `EDIT_BLUEPRINT.json` and re-sync!\n",
        "| ID | Channel | Hook/Body ASL | Tail Trim | Grain | Font Pair | Chart/HUD Theme | Music Bed | YPP Score | Hash |",
        "| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- | :---: | :---: |",
    ]
    for ch in channels:
        bp = ch["edit_blueprint"]
        pac = bp.get("pacing", {})
        pol = bp.get("color_and_polish", {})
        typ = bp.get("typography", {})
        mg = bp.get("motion_graphics", {})
        aud = bp.get("audio_design", {})
        lines.append(
            f"| `{ch['channel_id']}` | **{ch['name']}** (`{ch['slug']}`) "
            f"| `{pac.get('hook_asl_sec')}s / {pac.get('body_asl_sec')}s` "
            f"| `-{pac.get('flow_tail_trim_sec')}s` "
            f"| `{pol.get('grain_pct')}%` "
            f"| {typ.get('heading_font')} + {typ.get('body_font')} "
            f"| `{mg.get('chart_hud_theme')}` "
            f"| `{aud.get('music_genre')}` "
            f"| `{ch['ypp_score']}/100` "
            f"| `{ch['blueprint_hash']}` |"
        )
    lines.append(V51_END)
    merged = before + "\n\n" + "\n".join(lines) + ("\n\n" + after if after else "\n")
    presets_p.write_text(merged, encoding="utf-8")


def _mirror_plugin(plugin_name: str) -> None:
    if not MIRROR_ROOT or not MIRROR_ROOT.exists():
        return
    src = PLUGINS_ROOT / plugin_name
    dst = MIRROR_ROOT / ("niche-system-maker" if plugin_name == "new-niche-system-maker" else plugin_name)
    if not src.exists():
        return
    dst.mkdir(parents=True, exist_ok=True)
    for rel in ["plugin.json", "studio_gui.py", "rules", "agents", "gui", "assets", "scripts", "skills", "channel_systems"]:
        sp = src / rel
        dp = dst / rel
        if sp.is_file():
            dp.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(sp, dp)
        elif sp.is_dir() and rel in {"rules", "agents", "gui", "assets"}:
            shutil.copytree(sp, dp, dirs_exist_ok=True)
    if plugin_name == "faceless-agency-studio":
        for sub in ["scripts/validate_faceless.py", "channel_systems/CHANNEL_DATABASE.md", "workspace/v51_channels_index.json"]:
            sp = src / sub
            dp = dst / sub
            if sp.is_file():
                dp.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(sp, dp)
    if plugin_name == "video-editor-studio":
        for sub in ["channel_systems/faceless_presets.md", "workspace/v51_blueprints_index.json"]:
            sp = src / sub
            dp = dst / sub
            if sp.is_file():
                dp.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(sp, dp)


def run_sync(strict: bool = True) -> dict[str, Any]:
    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()
    audit = loader.audit_collisions()
    if strict and not audit["passed"]:
        print(json.dumps({"synced": False, "reason": "AGENT_00A_00B_GATE_FAILED", "audit": audit}, indent=2))
        sys.exit(1)

    channels = loader.list_channels()

    # 1. Faceless Scene Breakdown Maker
    fas_index = {
        "schema_version": "5.1",
        "synced_at": now_iso,
        "total_channels": len(channels),
        "collision_free": audit["passed"],
        "channels": [
            {
                "channel_id": c["channel_id"],
                "slug": c["slug"],
                "name": c["name"],
                "ypp_score": c["ypp_score"],
                "ypp_risk_level": c["ypp_risk_level"],
                "blueprint_hash": c["blueprint_hash"],
                "master_spec_path": str(Path(c["dir"]) / "CHANNEL_MASTER_SPEC.json"),
                "structure_modes": c["spec"].get("act_and_script_rules", {}).get("structure_modes", []),
                "body_asl_sec": c["edit_blueprint"].get("pacing", {}).get("body_asl_sec", 3.5),
                "min_assets": c["spec"].get("breakdown_rules", {}).get("min_assets", {}),
            }
            for c in channels
        ],
    }
    _write_json(FSBM_ROOT / "workspace" / "v51_channels_index.json", fas_index)

    # Register any new non-preset channel automatically in custom_channels.json (without duplicating custom_<slug> entries!)
    custom_p = FSBM_ROOT / "workspace" / "custom_channels.json"
    custom = json.loads(custom_p.read_text(encoding="utf-8")) if custom_p.exists() else {}
    if not isinstance(custom, dict):
        custom = {}
    auto_added: list[str] = []
    for c in channels:
        slug = c["slug"]
        if slug in PRESET_KEYS:
            continue
        pref_key = f"custom_{slug}"
        target_key = pref_key if pref_key in custom else (slug if slug in custom else pref_key)
        # Drop any broken bare-slug duplicate missing 'name' when custom_<slug> already exists
        if pref_key in custom and slug in custom and "name" not in custom[slug]:
            del custom[slug]
        if target_key not in custom:
            body_asl = float(c["edit_blueprint"].get("pacing", {}).get("body_asl_sec", 3.5))
            custom[target_key] = {
                "key": target_key,
                "name": f"{c['name']} ({c['channel_id']})",
                "folder": c["name"],
                "handle": f"@{slug}",
                "default_minutes": 10.0,
                "scenes_per_min": round(60.0 / max(body_asl, 1.5), 1),
                "words_per_min": 145,
                "clip_seconds": max(2, int(round(body_asl))),
                "requires_section_d": True,
                "auto_linked_from_niche_factory": True,
                "channel_id": c["channel_id"],
                "ypp_score": c["ypp_score"],
                "skill_file": f"channel_systems/{slug}/SKILL.md",
                "bible_file": f"channel_systems/{slug}/system_bible.md",
                "phase0_file": f"channel_systems/{slug}/phase0_research.md",
                "keywords": [c["name"].lower(), slug.replace("_", " ")],
                "summary": f"Auto-linked from Niche Factory OS ({c['channel_id']} · YPP {c['ypp_score']}).",
                "source_niche_dir": str(c["dir"]),
            }
            auto_added.append(target_key)
        else:
            entry = custom[target_key]
            entry.setdefault("key", target_key)
            if "name" not in entry and "label" in entry:
                entry["name"] = f"{entry.pop('label')} ({c['channel_id']})"
            elif "name" not in entry:
                entry["name"] = f"{c['name']} ({c['channel_id']})"
            entry.setdefault("folder", c["name"])
            entry.setdefault("handle", f"@{slug}")
            entry.setdefault("words_per_min", 145)
            entry.setdefault("requires_section_d", True)
            entry.setdefault("skill_file", f"channel_systems/{slug}/SKILL.md")
            entry.setdefault("bible_file", f"channel_systems/{slug}/system_bible.md")
            entry.setdefault("phase0_file", f"channel_systems/{slug}/phase0_research.md")
            entry.setdefault("keywords", [c["name"].lower(), slug.replace("_", " ")])
            entry["ypp_score"] = c["ypp_score"]
            entry["channel_id"] = c["channel_id"]
    _write_json(custom_p, custom)

    # 2. Video Editor Studio
    ve_index = {
        "schema_version": "5.1",
        "synced_at": now_iso,
        "total_channels": len(channels),
        "blueprints": {
            c["slug"]: {
                "channel_id": c["channel_id"],
                "name": c["name"],
                "ypp_score": c["ypp_score"],
                "ypp_risk_level": c["ypp_risk_level"],
                "blueprint_path": str(Path(c["dir"]) / "EDIT_BLUEPRINT.json"),
                "blueprint_hash": c["blueprint_hash"],
                "pacing": c["edit_blueprint"].get("pacing", {}),
                "typography": c["edit_blueprint"].get("typography", {}),
                "color_and_polish": c["edit_blueprint"].get("color_and_polish", {}),
                "audio_design": c["edit_blueprint"].get("audio_design", {}),
            }
            for c in channels
        },
    }
    _write_json(VE_ROOT / "workspace" / "v51_blueprints_index.json", ve_index)
    _update_ve_presets_md(channels, now_iso)

    # 3. Prompting System & Prompting Maker
    prompt_index = {
        "schema_version": "5.1",
        "synced_at": now_iso,
        "total_channels": len(channels),
        "channels": {
            c["slug"]: {
                "channel_id": c["channel_id"],
                "name": c["name"],
                "master_spec_path": str(Path(c["dir"]) / "CHANNEL_MASTER_SPEC.json"),
                "prompting_engine_path": str(Path(c["dir"]) / "03_prompting_engine.txt"),
                "host": c["identity"].get("signature_host_or_persona", ""),
                "atmospheric_mask": c["identity"].get("visual_fingerprint", {}).get("atmospheric_mask", ""),
                "palette_hexes": c["palette_hexes"],
            }
            for c in channels
        },
    }
    if FPS_ROOT.exists():
        _write_json(FPS_ROOT / "workspace" / "v51_channel_specs_index.json", prompt_index)
    if PM_ROOT.exists():
        _write_json(PM_ROOT / "workspace" / "v51_channel_specs_index.json", prompt_index)

    # 4. YT Growth Strategist
    yt_index = {
        "schema_version": "5.1",
        "synced_at": now_iso,
        "total_channels": len(channels),
        "channels": {
            c["slug"]: {
                "channel_id": c["channel_id"],
                "name": c["name"],
                "ypp_score": c["ypp_score"],
                "ypp_risk_level": c["ypp_risk_level"],
                "master_spec_path": str(Path(c["dir"]) / "CHANNEL_MASTER_SPEC.json"),
                "packaging_rules": c["spec"].get("packaging_rules", {}),
                "value_angle": c["identity"].get("monetization_and_value_angle", ""),
                "structure_modes": c["spec"].get("act_and_script_rules", {}).get("structure_modes", []),
            }
            for c in channels
        },
    }
    if YT_ROOT.exists():
        _write_json(YT_ROOT / "workspace" / "v51_packaging_index.json", yt_index)

    # 5. Update Linked DB Status badge for FSBM GUI + Run Visual DNA Forge Auto-Bridge
    dna_bridge_summary: dict[str, Any] = {}
    try:
        import visual_dna_bridge as vdb
        dna_bridge_summary = vdb.sync_bridge()
    except Exception as exc:
        dna_bridge_summary = {"ok": False, "error": str(exc)}

    _write_json(FSBM_ROOT / "workspace" / "linked_db_status.json", {
        "version": "8.0.0",
        "synced_at": now_iso,
        "total_channels": len(channels),
        "collision_free": audit["passed"],
        "ypp_shield": "ACTIVE",
        "auto_added_channels": auto_added,
        "visual_dna_bridge": dna_bridge_summary,
    })

    for pname in ["new-niche-system-maker", "faceless-agency-studio", "video-editor-studio"]:
        _mirror_plugin(pname)

    # Also mirror v6.2 motion_templates & 01_SYSTEM_SKILLS into D:\Skills md design
    if MIRROR_ROOT and MIRROR_ROOT.exists():
        mt_src = VE_ROOT / "motion_templates"
        mt_dst = MIRROR_ROOT / "video-editor-studio" / "motion_templates"
        if mt_src.exists():
            shutil.copytree(mt_src, mt_dst, dirs_exist_ok=True)
        sk_src = NSM_ROOT / "skills"
        sk_dst = MIRROR_ROOT / "01_SYSTEM_SKILLS"
        if sk_src.exists():
            sk_dst.mkdir(parents=True, exist_ok=True)
            for f in sk_src.glob("SKILL_*.md"):
                shutil.copy2(f, sk_dst / f.name)

    return {
        "synced": True,
        "version": "6.5.0",
        "total_channels": len(channels),
        "auto_added_in_fsbm_dropdown": auto_added,
        "collision_free": audit["passed"],
        "targets": [
            "faceless-agency-studio",
            "video-editor-studio",
            "faceless-prompt-studio",
            "prompting-maker-system",
            "yt-agency-intelligence",
        ],
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Unified 5-Plugin Auto-Sync Bridge v5.1")
    ap.add_argument("--no-strict", action="store_true")
    args = ap.parse_args()
    res = run_sync(strict=not args.no_strict)
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
