"""Permanent Visual DNA Forge <-> Niche Factory OS <-> 3-Studio Bridge (v9.0 — All 13 Forged Styles).

Scans D:\\Visual_DNA_Forge\\channels\\CH_V* and builds a single canonical registry:
  D:\\Niche_Factory_Studio\\config\\VISUAL_DNA_MASTER_INDEX.json
and mirrors linked JSON + Markdown guides into ALL connected plugins:
  - new-niche-system-maker
  - faceless-agency-studio (Scene Breakdown Maker)
  - faceless-prompt-studio (Prompting System)
  - prompting-maker-system
  - video-editor-studio (Video Editor Studio)
  - visual-dna-forge
  - D:\\Skills md design\\01_SYSTEM_SKILLS\\
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

VDF_ROOT = Path(r"D:\Visual_DNA_Forge\channels")
NF_ROOT = Path(r"D:\Niche_Factory_Studio")
OUT_JSON = NF_ROOT / "config" / "VISUAL_DNA_MASTER_INDEX.json"
OUT_MD = NF_ROOT / "config" / "VISUAL_DNA_LINKED_GUIDES.md"
PLUGINS_ROOT = Path.home() / ".gemini" / "config" / "plugins"
MIRROR_ROOT = Path(r"D:\Skills md design") if Path("D:\\").exists() else None

# Complete canonical v9.0 mapping of all 13 forged styles (AST_001..AST_013 across CH_V01..CH_V14)
# to all 10 active Niche Factory channels (+ 2 standalone anime reference packs).
CHANNEL_LINKS = {
    "AST_001": {"channel_id": "N/A_CUSTOM", "slug": "three_brothers_anime", "status": "STANDALONE_REFERENCE"},
    "AST_002": {"channel_id": "N/A_CUSTOM", "slug": "salman_farsi_anime", "status": "STANDALONE_REFERENCE"},
    "AST_003": {"channel_id": "CH_012", "slug": "iron_chronicle_3d", "status": "LINKED_PRIMARY_ACTIVE"},
    "AST_004": {"channel_id": "CH_002", "slug": "born_in_lore", "status": "LINKED_PRIMARY_ACTIVE"},
    "AST_005": {"channel_id": "CH_002", "slug": "born_in_lore", "status": "LINKED_PRIMARY_ACTIVE"},
    "AST_006": {"channel_id": "CH_001", "slug": "the_opening", "status": "LINKED_PRIMARY_ACTIVE"},
    "AST_007": {"channel_id": "CH_003", "slug": "forgotten_fleet", "status": "LINKED_PRIMARY_ACTIVE"},
    "AST_008": {"channel_id": "CH_004", "slug": "beyond_the_blue", "status": "LINKED_PRIMARY_ACTIVE"},
    "AST_009": {"channel_id": "CH_005", "slug": "fatally_curious", "status": "LINKED_PRIMARY_ACTIVE"},
    "AST_010": {"channel_id": "CH_009", "slug": "grim_history_2d", "status": "LINKED_PRIMARY_ACTIVE"},
    "AST_011": {"channel_id": "CH_010", "slug": "lost_motors_archive", "status": "LINKED_PRIMARY_ACTIVE"},
    "AST_012": {"channel_id": "CH_011", "slug": "imaginary_survival_pov", "status": "LINKED_PRIMARY_ACTIVE"},
    "AST_013": {"channel_id": "CH_014", "slug": "pov_science_explores", "status": "LINKED_PRIMARY_ACTIVE"},
}

TARGET_PLUGINS = [
    "new-niche-system-maker",
    "faceless-agency-studio",
    "faceless-prompt-studio",
    "prompting-maker-system",
    "video-editor-studio",
    "visual-dna-forge",
]


def _extract_engines(data: dict[str, Any]) -> list[dict[str, Any]]:
    engines: list[dict[str, Any]] = []
    systems = data.get("systems", {})
    if isinstance(systems, dict):
        for sid, sobj in systems.items():
            if not isinstance(sobj, dict):
                continue
            info = sobj.get("scene_info", {})
            vs = sobj.get("visual_style", {})
            engines.append({
                "engine_id": sid,
                "tier": info.get("selected_tier", ""),
                "score": info.get("score_out_of_100", ""),
                "mood_id": vs.get("mood_id", ""),
                "art_style_preview": str(vs.get("sub_tab_1_art_style", ""))[:180],
            })
    return engines


def scan_visual_dna() -> dict[str, Any]:
    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()
    packs: list[dict[str, Any]] = []
    if VDF_ROOT.exists():
        for d in sorted(VDF_ROOT.iterdir()):
            if not d.is_dir():
                continue
            fin = d / "06_final_deliverables"
            lock_files = sorted(fin.glob("LOCKED_TOP*.json")) if fin.exists() else []
            pdf_files = sorted(fin.glob("*.pdf")) if fin.exists() else []
            if not lock_files and not pdf_files:
                packs.append({
                    "folder": d.name,
                    "style_id": "PENDING",
                    "status": "ARCHIVED_FRAMES_ONLY",
                    "locked_json": "",
                    "pdf_path": "",
                    "pdf_size_mb": 0.0,
                    "engines": [],
                    "linked_channel_id": "",
                    "linked_slug": "",
                })
                continue
            lock_p = lock_files[0] if lock_files else None
            pdf_p = pdf_files[0] if pdf_files else None
            raw = {}
            if lock_p:
                try:
                    raw = json.loads(lock_p.read_text(encoding="utf-8-sig"))
                except Exception:
                    raw = {}
            style_id = str(raw.get("style_id") or "")
            if not style_id:
                m = re.search(r"CH_V(\d+)", d.name)
                if m:
                    style_id = f"AST_{int(m.group(1)):03d}"
            link = CHANNEL_LINKS.get(style_id, {})
            packs.append({
                "folder": d.name,
                "style_id": style_id,
                "status": link.get("status", "AVAILABLE_FOR_LINK"),
                "linked_channel_id": link.get("channel_id", ""),
                "linked_slug": link.get("slug", ""),
                "sister_channel": raw.get("sister_channel", ""),
                "animation_family": raw.get("animation_family", ""),
                "style_complexity": raw.get("style_complexity", ""),
                "palette_hex": raw.get("palette_hex", []),
                "rendered_total": raw.get("rendered_total", raw.get("total_flow_images", "")),
                "locked_json": str(lock_p) if lock_p else "",
                "pdf_path": str(pdf_p) if pdf_p else "",
                "pdf_size_mb": round(pdf_p.stat().st_size / 1048576, 2) if pdf_p else 0.0,
                "engines": _extract_engines(raw),
            })

    # Build quick lookup by channel slug for downstream studios
    by_channel: dict[str, list[str]] = {}
    for p in packs:
        slug = p.get("linked_slug")
        if slug and p.get("style_id") != "PENDING":
            by_channel.setdefault(slug, []).append(p["style_id"])

    return {
        "schema_version": "9.0",
        "synced_at": now_iso,
        "source_dir": str(VDF_ROOT),
        "total_folders": len(packs),
        "locked_styles_count": sum(1 for p in packs if p.get("locked_json")),
        "channel_to_styles": by_channel,
        "packs": packs,
    }


def render_md(index: dict[str, Any]) -> str:
    lines = [
        "# VISUAL DNA FORGE — AUTO-LINKED MASTER VISUAL GUIDES (v9.0 · 13 FORGED STYLES)",
        "",
        f"> **Auto-Generated:** `{index['synced_at']}` | **Source:** `{index['source_dir']}` | **Locked Styles:** `{index['locked_styles_count']}`",
        "> Anytime ANY visual style is created or updated in `Visual DNA Forge`, re-run `python D:\\Niche_Factory_Studio\\scripts\\visual_dna_bridge.py` (automatically invoked by `sync_all_agency_plugins.py`!) so **Prompting System**, **Scene Breakdown Maker**, **Video Editor Studio**, and **Niche System Maker** stay 100% connected!",
        "",
        "| Style ID | Folder | Linked Channel | Medium / Complexity | Engines | PDF Proof | Status |",
        "| :--- | :--- | :--- | :--- | :---: | :---: | :--- |",
    ]
    for p in index["packs"]:
        eng_ids = ", ".join(e["engine_id"] for e in p["engines"]) or "—"
        ch = f"`{p['linked_channel_id']}` (`{p['linked_slug']}`)" if p["linked_channel_id"] else "—"
        med = f"`{p.get('style_complexity') or p.get('animation_family') or '—'}`"
        pdf_lbl = f"`{p['pdf_size_mb']} MB`" if p["pdf_size_mb"] else "—"
        lines.append(f"| **`{p['style_id']}`** | `{p['folder']}` | {ch} | {med} | `{eng_ids}` | {pdf_lbl} | `{p['status']}` |")
    lines.append("")
    lines.append("## Engine Reference Details (Copy Verbatim When Updating Visuals)")
    for p in index["packs"]:
        if not p["engines"]:
            continue
        lines.append(f"\n### `{p['style_id']}` — `{p['folder']}` (`{p['linked_slug'] or 'standalone'}`)")
        lines.append(f"- **Locked JSON:** `{p['locked_json']}`")
        lines.append(f"- **PDF Proof:** `{p['pdf_path']}` (`{p['pdf_size_mb']} MB`)")
        for e in p["engines"]:
            lines.append(f"- **`{e['engine_id']}`** ({e['tier']} · `{e['score']}/100` · `{e['mood_id']}`): {e['art_style_preview']}...")
    return "\n".join(lines) + "\n"


def _trigger_ve_v10_style_autoplug(
    index: dict[str, Any],
    notify_slug: str = "",
    dry_run: bool = False,
) -> list[dict[str, Any]]:
    """Lightweight non-breaking v10.1 hook into Video Editor Studio `on_new_channel_added.py`.

    Runs AFTER all 6 plugins receive the byte-identical `visual_dna_index.json` so 6-plugin
    SHA-256 parity is 100% preserved!
    """
    ve_root = PLUGINS_ROOT / "video-editor-studio"
    hook_script = ve_root / "scripts" / "on_new_channel_added.py"
    if not hook_script.is_file():
        return []

    known_style_ids = set(CHANNEL_LINKS.keys())
    candidates: list[dict[str, Any]] = []
    for p in index.get("packs") or []:
        sid = str(p.get("style_id") or "")
        slug = str(p.get("linked_slug") or "").strip()
        if notify_slug and (slug == notify_slug or sid.lower() == notify_slug.lower()):
            candidates.append(p)
        elif p.get("locked_json") and sid.startswith("AST_") and sid not in known_style_ids:
            # Brand-new forged AST_014+ style detected!
            skill_dir = ve_root / "channel_edit_skills"
            already = skill_dir.is_dir() and any(sid in f.name for f in skill_dir.glob("*_EDIT_SKILL.md"))
            if not already:
                candidates.append(p)

    reports: list[dict[str, Any]] = []
    for p in candidates:
        sid = str(p.get("style_id") or "AST_NEW")
        slug = str(p.get("linked_slug") or p.get("folder") or sid.lower()).removeprefix("CH_V")
        slug = re.sub(r"^\d+_", "", slug)
        pal = ",".join(str(h) for h in (p.get("palette_hex") or [])[:3])
        cmd = [
            sys.executable,
            str(hook_script),
            "--channel",
            slug,
            "--name",
            slug.replace("_", " ").title(),
            "--workflow",
            "faceless",
            "--ast-style",
            sid,
            "--skip-cloud",
        ]
        if pal:
            cmd.extend(["--palette", pal])
        if dry_run:
            cmd.append("--dry-run")
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
            reports.append({"style_id": sid, "slug": slug, "ok": proc.returncode == 0, "returncode": proc.returncode})
        except Exception as exc:
            reports.append({"style_id": sid, "slug": slug, "ok": False, "error": str(exc)})
    return reports


def sync_bridge(notify_editor_slug: str = "", autoplug_dry_run: bool = False) -> dict[str, Any]:
    index = scan_visual_dna()
    md = render_md(index)
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(index, indent=2, ensure_ascii=False), encoding="utf-8")
    OUT_MD.write_text(md, encoding="utf-8")

    synced_plugins: list[str] = []
    for pname in TARGET_PLUGINS:
        pdir = PLUGINS_ROOT / pname
        if not pdir.exists():
            continue
        ws = pdir / "workspace"
        ws.mkdir(parents=True, exist_ok=True)
        (ws / "visual_dna_index.json").write_text(json.dumps(index, indent=2, ensure_ascii=False), encoding="utf-8")
        (ws / "VISUAL_DNA_LINKED_GUIDES.md").write_text(md, encoding="utf-8")
        synced_plugins.append(pname)

    if MIRROR_ROOT and MIRROR_ROOT.exists():
        dst = MIRROR_ROOT / "01_SYSTEM_SKILLS"
        dst.mkdir(parents=True, exist_ok=True)
        shutil.copy2(OUT_JSON, dst / "VISUAL_DNA_MASTER_INDEX.json")
        shutil.copy2(OUT_MD, dst / "VISUAL_DNA_LINKED_GUIDES.md")

    autoplug_reports = _trigger_ve_v10_style_autoplug(
        index,
        notify_slug=notify_editor_slug,
        dry_run=autoplug_dry_run,
    )

    return {
        "ok": True,
        "schema_version": index["schema_version"],
        "locked_styles_count": index["locked_styles_count"],
        "total_folders": index["total_folders"],
        "channel_to_styles": index["channel_to_styles"],
        "synced_plugins": synced_plugins,
        "ve_v10_autoplug_hook": autoplug_reports,
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Visual DNA Forge <-> 6-Plugin Bridge (v10.1 Auto-Plug Ready)")
    ap.add_argument("--notify-editor", default="", help="Optional slug/AST_ID to trigger VE v10.1 on_new_channel_added.py")
    ap.add_argument("--autoplug-dry-run", action="store_true", help="Run VE v10.1 hook in dry-run mode")
    cli_args = ap.parse_args()
    print(json.dumps(sync_bridge(notify_editor_slug=cli_args.notify_editor, autoplug_dry_run=cli_args.autoplug_dry_run), indent=2, ensure_ascii=False))
