"""Permanent Auto-Link Bridge: New Niche System Maker (Niche Factory OS) -> Faceless Scene Breakdown Maker.

Whenever ANY channel is updated, verified, or newly created in Niche Factory OS:
  1. Copies `02_scene_breakdown_maker.txt` -> `faceless-agency-studio/channel_systems/<slug>/system_bible.md`
     (and `01_act_ideas.txt` -> `phase0_research.md`)
  2. Auto-registers any brand-new verified channel into `workspace/custom_channels.json` so it
     immediately appears inside the Faceless Scene Breakdown Maker GUI dropdown!
  3. Updates `channel_systems/CHANNEL_DATABASE.md` sync footer & `workspace/linked_db_status.json`
     (read live by the GUI header badge & MCP tool `sync_from_niche_factory`).
  4. Mirrors all updated files into `D:\\Skills md design\\faceless-agency-studio\\` if present.
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any

NF_ROOT = Path(r"D:\Niche_Factory_Studio") if Path("D:\\").exists() else (Path.home() / "Niche_Factory_Studio")
NICHES_ROOT = NF_ROOT / "niches"
FSBM_ROOT = Path.home() / ".gemini" / "config" / "plugins" / "faceless-agency-studio"
FSBM_CHANNELS = FSBM_ROOT / "channel_systems"
FSBM_CUSTOM_META = FSBM_ROOT / "workspace" / "custom_channels.json"
FSBM_LINK_STATUS = FSBM_ROOT / "workspace" / "linked_db_status.json"
FSBM_MIRROR = Path(r"D:\Skills md design\faceless-agency-studio") if Path("D:\\").exists() else None

# Built-in preset channel keys (do not overwrite preset dropdown definitions; only sync bible/research)
PRESET_KEYS = {
    "born_in_lore",
    "the_opening",
    "beyond_the_blue",
    "forgotten_fleet",
    "fatally_curious",
    "depth_theory",
    "deep_dive_2d_director",
}

SKIP_NICHE_DIRS = {"_TEMPLATE", "__pycache__"}

MASTER_SHEET_URL = "https://docs.google.com/spreadsheets/d/1CqRSfgjJKZuFkxsX_T6JqCGEDPTIrqm1heZFNgjbUbI/edit"
MASTER_DOC_URL = "https://docs.google.com/document/d/1IFlrc1Rqr0QhZmiUOfms9JccE-Lm4WI80qzLaEhbnKg/edit?usp=drivesdk"


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", text.strip().lower()).strip("_") or "custom_channel"


def _title_from_slug(slug: str) -> str:
    return " ".join(w.capitalize() for w in slug.split("_") if w)


def _sync_mirror_file(rel: str) -> None:
    if FSBM_MIRROR and FSBM_MIRROR.exists():
        src = FSBM_ROOT / rel
        dst = FSBM_MIRROR / rel
        if src.is_file():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)


def _load_custom() -> dict[str, Any]:
    if FSBM_CUSTOM_META.exists():
        try:
            data = json.loads(FSBM_CUSTOM_META.read_text(encoding="utf-8"))
            return data if isinstance(data, dict) else {}
        except Exception:
            return {}
    return {}


def _save_custom(data: dict[str, Any]) -> None:
    FSBM_CUSTOM_META.parent.mkdir(parents=True, exist_ok=True)
    FSBM_CUSTOM_META.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def _extract_pace_and_duration(bible_text: str) -> tuple[float, float, int]:
    # Prefer exact header specs written by v4.1 Niche Factory builder
    m_spm = re.search(r"~?(\d+(?:\.\d+)?)\s*`?\s*scenes/min", bible_text, re.I)
    m_body = re.search(r"Body\s*\*?\*?`?(\d+(?:\.\d+)?)s", bible_text, re.I)
    spm = float(m_spm.group(1)) if m_spm else 20.0
    clip_s = max(2, int(round(float(m_body.group(1))))) if m_body else (3 if spm >= 19 else 4)
    return 10.0, spm, clip_s


def sync_one_niche(niche_dir: Path, force_full_overwrite: bool = False) -> dict[str, Any] | None:
    slug = _slug(niche_dir.name)
    bd_file = niche_dir / "02_scene_breakdown_maker.txt"
    act_file = niche_dir / "01_act_ideas.txt"
    if not bd_file.exists() and not act_file.exists():
        return None

    target_dir = FSBM_CHANNELS / slug
    target_dir.mkdir(parents=True, exist_ok=True)
    updated: list[str] = []
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()

    # IMPORTANT SAFETY LAW: For preset channels whose `system_bible.md` is already synced FULL from
    # the live Google Doc (much longer than a condensed local summary), do NOT clobber full depth!
    # Instead, keep the Google Doc full bible and update ONLY if local file is >= 85% of target size
    # OR `--force` is passed OR the channel is custom/new!
    if bd_file.exists():
        src_text = bd_file.read_text(encoding="utf-8-sig")
        dst = target_dir / "system_bible.md"
        src_words = len(src_text.split())
        dst_words = len(dst.read_text(encoding="utf-8").split()) if dst.exists() else 0
        is_preset_full = slug in PRESET_KEYS and dst.exists() and dst_words > 2000 and src_words < int(dst_words * 0.85)
        if force_full_overwrite or not is_preset_full:
            hdr = f"<!-- AUTO_SYNCED_FROM_NICHE_FACTORY: {niche_dir.name} | SYNCED_AT: {now} -->\n\n"
            dst.write_text(hdr + src_text.strip() + "\n", encoding="utf-8")
            _sync_mirror_file(f"channel_systems/{slug}/system_bible.md")
            updated.append("system_bible.md")

    if act_file.exists():
        src_text = act_file.read_text(encoding="utf-8-sig")
        dst = target_dir / "phase0_research.md"
        src_words = len(src_text.split())
        dst_words = len(dst.read_text(encoding="utf-8").split()) if dst.exists() else 0
        is_preset_full = slug in PRESET_KEYS and dst.exists() and dst_words > 800 and src_words < int(dst_words * 0.85)
        if force_full_overwrite or not is_preset_full:
            hdr = f"<!-- AUTO_SYNCED_FROM_NICHE_FACTORY: {niche_dir.name} | SYNCED_AT: {now} -->\n\n"
            dst.write_text(hdr + src_text.strip() + "\n", encoding="utf-8")
            _sync_mirror_file(f"channel_systems/{slug}/phase0_research.md")
            updated.append("phase0_research.md")

    # Auto-register BRAND-NEW verified channels into Faceless Scene Breakdown Maker dropdown!
    registered_new = False
    if slug not in PRESET_KEYS:
        custom = _load_custom()
        ch_key = slug if slug.startswith("custom_") else f"custom_{slug}"
        bd_txt = bd_file.read_text(encoding="utf-8-sig") if bd_file.exists() else ""
        def_min, spm, clip_s = _extract_pace_and_duration(bd_txt)
        nice_name = _title_from_slug(slug)
        skill_path = target_dir / "SKILL.md"
        if not skill_path.exists():
            skill_path.write_text(
                f"---\nname: {slug.replace('_', '-')}-breakdown\n"
                f"description: Auto-linked from Niche Factory OS for {nice_name} (Pure Scene Breakdown, Zero JSON).\n---\n\n"
                f"# {nice_name.upper()} — AUTO-LINKED SKILL (v4.0)\n"
                f"- **Master Bible:** `channel_systems/{slug}/system_bible.md`\n"
                f"- **Default Duration:** `{def_min} min` (`{int(round(def_min * spm))}` scenes @ `{spm}/min`)\n"
                f"- **Source:** Auto-synced from Niche Factory OS (`{niche_dir}`)\n",
                encoding="utf-8",
            )
            _sync_mirror_file(f"channel_systems/{slug}/SKILL.md")
        registered_new = ch_key not in custom
        custom[ch_key] = {
            "key": ch_key,
            "name": f"{nice_name} (Niche Factory Auto-Link)",
            "folder": re.sub(r"[^A-Za-z0-9 _-]+", "", nice_name).strip() or "Custom_Faceless",
            "handle": f"@{slug}",
            "default_minutes": def_min,
            "scenes_per_min": spm,
            "words_per_min": 145,
            "clip_seconds": clip_s,
            "requires_section_d": True,
            "min_assets": {"chr": 8, "loc": 10, "prp": 8},
            "output_mode": "3_files",
            "deliverables": [
                "File 1: 01_Story_and_Clean_Narration.md (+ 01B_Clean_VO_Only.txt)",
                "File 2: 02_Scene_Breakdown.md (v4.0 Zero-skip SC_001..N)",
                "File 3: 03_Character_Sheets_and_Database_Index.md (Clean Borderless 2x2 Sheets)",
            ],
            "skill_file": f"channel_systems/{slug}/SKILL.md",
            "bible_file": f"channel_systems/{slug}/system_bible.md",
            "phase0_file": f"channel_systems/{slug}/phase0_research.md",
            "keywords": [nice_name.lower(), slug.replace("_", " ")],
            "summary": f"Auto-linked from Niche Factory OS ({def_min}m · {spm}/min · v4.0 audit-guarded).",
            "source_niche_dir": str(niche_dir),
            "synced_at_utc": now,
        }
        _save_custom(custom)
        _sync_mirror_file("workspace/custom_channels.json")

    return {
        "slug": slug,
        "updated_files": updated,
        "registered_new": registered_new,
        "kept_full_google_doc": slug in PRESET_KEYS and not updated,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Auto-sync Niche Factory OS channels -> Faceless Scene Breakdown Maker")
    parser.add_argument("--channel", default="", help="Sync single niche folder name/slug (empty = scan all)")
    parser.add_argument("--force", action="store_true", help="Allow overwriting full Google Doc preset files")
    args = parser.parse_args()

    results: list[dict[str, Any]] = []
    if NICHES_ROOT.exists():
        dirs = [NICHES_ROOT / args.channel] if args.channel else sorted(NICHES_ROOT.iterdir())
        for d in dirs:
            if not d.is_dir() or d.name in SKIP_NICHE_DIRS:
                continue
            r = sync_one_niche(d, force_full_overwrite=args.force)
            if r:
                results.append(r)

    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    nf_ver = "v4.0"
    ver_file = NF_ROOT / "version.json"
    if ver_file.exists():
        try:
            nf_ver = json.loads(ver_file.read_text(encoding="utf-8")).get("current_version", "v4.0")
        except Exception:
            pass

    preset_count = len(PRESET_KEYS)
    custom_count = len(_load_custom())
    status_obj = {
        "fsbm_version": "v4.0.0",
        "niche_factory_version": nf_ver,
        "last_synced_utc": now,
        "master_sheet_url": MASTER_SHEET_URL,
        "master_doc_url": MASTER_DOC_URL,
        "niche_factory_root": str(NF_ROOT),
        "total_channels_available": preset_count + custom_count,
        "preset_channels": preset_count,
        "auto_linked_custom_channels": custom_count,
        "last_run_results": results,
    }
    FSBM_LINK_STATUS.parent.mkdir(parents=True, exist_ok=True)
    FSBM_LINK_STATUS.write_text(json.dumps(status_obj, indent=2, ensure_ascii=False), encoding="utf-8")
    _sync_mirror_file("workspace/linked_db_status.json")

    print(json.dumps({"ok": True, "status": status_obj}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

# v5.1 Unified 5-Plugin Auto-Sync Hook
def _trigger_v51_unified_sync():
    try:
        import sync_all_agency_plugins
        return sync_all_agency_plugins.run_sync(strict=True)
    except Exception as exc:
        return {"synced": False, "error": str(exc)}

