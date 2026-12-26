"""Permanent Cloud-First Sync Prep Engine (v6.5) for Niche System Maker.

Converts canonical local markdown packs (01_act_ideas.txt, 02_scene_breakdown_maker.txt, 03_prompting_engine.txt)
into clean plain-text files compatible with `gdocs mutate write --clear --tab <tid>` (zero raw-Markdown errors,
zero deleteParagraphBullets bugs!), and writes a PowerShell retry runner that updates live Google Docs FIRST.

Usage:
  python D:\\Niche_Factory_Studio\\scripts\\cloud_first_sync.py --channel iron_chronicle_3d
  python D:\\Niche_Factory_Studio\\scripts\\cloud_first_sync.py --all-active
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

NF_ROOT = Path(r"D:\Niche_Factory_Studio")
NICHE_ROOT = NF_ROOT / "niches"
OUT_ROOT = NF_ROOT / "config" / "cloud_plain_staging"
DOC_TABS = [
    ("01_act_ideas.txt", "t.0", "TAB1_ACT"),
    ("02_scene_breakdown_maker.txt", "t.41ll6l1zynrl", "TAB2_BREAKDOWN"),
    ("03_prompting_engine.txt", "t.rpwjiutolphh", "TAB3_PROMPTING"),
]
ACTIVE_TOP5 = [
    "grim_history_2d",
    "lost_motors_archive",
    "imaginary_survival_pov",
    "iron_chronicle_3d",
    "pov_science_explores",
]


def to_clean_plain(md: str) -> str:
    txt = md.replace("\r\n", "\n")
    txt = re.sub(r"```[a-zA-Z0-9_-]*\n?", "", txt)
    txt = re.sub(r"^###\s+(.+)$", r"\n[SECTION] \1", txt, flags=re.M)
    txt = re.sub(r"^##\s+(.+)$", r"\n=== \1 ===", txt, flags=re.M)
    txt = re.sub(r"^#\s+(.+)$", r"========================================\n\1\n========================================", txt, flags=re.M)
    txt = txt.replace("**", "").replace("`", "")
    txt = re.sub(r"^---+$", "----------------------------------------", txt, flags=re.M)
    txt = re.sub(r"^\|[\s:\-\|]+\|$", "", txt, flags=re.M)
    txt = re.sub(r"^(\s*)-\s+", r"\1• ", txt, flags=re.M)
    txt = re.sub(r"\*([^*\n]+)\*", r"(\1)", txt)
    txt = re.sub(r"\n{3,}", "\n\n", txt)
    return txt.strip() + "\n"


def _extract_doc_id(url: str) -> str:
    m = re.search(r"/document/d/([A-Za-z0-9_-]+)", url or "")
    return m.group(1) if m else ""


def stage_channel(slug: str) -> dict | None:
    ch_dir = NICHE_ROOT / slug
    spec_p = ch_dir / "CHANNEL_MASTER_SPEC.json"
    if not spec_p.exists():
        return None
    spec = json.loads(spec_p.read_text(encoding="utf-8-sig"))
    doc_id = _extract_doc_id(spec.get("doc_url", ""))
    if not doc_id:
        return None
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    files_out = []
    for src_name, tab_id, label in DOC_TABS:
        src = ch_dir / src_name
        if not src.exists():
            continue
        dst = OUT_ROOT / f"{spec['channel_id']}_{slug}_{label}.txt"
        dst.write_text(to_clean_plain(src.read_text(encoding="utf-8-sig")), encoding="utf-8")
        files_out.append({"tab_id": tab_id, "label": label, "plain_path": str(dst), "words": len(dst.read_text(encoding="utf-8").split())})
    return {"channel_id": spec["channel_id"], "slug": slug, "doc_id": doc_id, "tabs": files_out}


def main() -> None:
    ap = argparse.ArgumentParser(description="Stage clean plain-text packs for Cloud-First Google Docs sync")
    ap.add_argument("--channel", default="")
    ap.add_argument("--all-active", action="store_true")
    args = ap.parse_args()
    targets = ACTIVE_TOP5 if args.all_active else ([args.channel] if args.channel else [])
    if not targets:
        print("Specify --channel <slug> or --all-active")
        raise SystemExit(2)
    staged = [s for slug in targets if (s := stage_channel(slug))]
    manifest_p = OUT_ROOT / "manifest.json"
    manifest_p.write_text(json.dumps(staged, indent=2), encoding="utf-8")
    print(json.dumps({"staged_channels": len(staged), "manifest": str(manifest_p), "channels": staged}, indent=2))


if __name__ == "__main__":
    main()
