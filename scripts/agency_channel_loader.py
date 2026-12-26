"""Unified Auto-Fetch Channel Loader (v5.1) — Single Source of Truth for ALL 5 Agency Plugins.

Reads live `CHANNEL_MASTER_SPEC.json`, `CHANNEL_IDENTITY.json`, and `EDIT_BLUEPRINT.json`
directly from `D:\\Niche_Factory_Studio\\niches\\<slug>\\` (or `%USERPROFILE%\\Niche_Factory_Studio\\`).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

NF_ROOT = Path(r"D:\Niche_Factory_Studio") if Path("D:\\").exists() else (Path.home() / "Niche_Factory_Studio")
NICHES_ROOT = NF_ROOT / "niches"
SKIP_DIRS = {"_TEMPLATE", "__pycache__"}


def _sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16] if p.exists() else ""


def list_channels() -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    if not NICHES_ROOT.exists():
        return items
    for d in sorted(NICHES_ROOT.iterdir()):
        if not d.is_dir() or d.name in SKIP_DIRS:
            continue
        spec_p = d / "CHANNEL_MASTER_SPEC.json"
        id_p = d / "CHANNEL_IDENTITY.json"
        bp_p = d / "EDIT_BLUEPRINT.json"
        if not spec_p.exists():
            continue
        spec = json.loads(spec_p.read_text(encoding="utf-8"))
        ident = json.loads(id_p.read_text(encoding="utf-8")) if id_p.exists() else {}
        bp = json.loads(bp_p.read_text(encoding="utf-8")) if bp_p.exists() else {}
        items.append({
            "channel_id": spec.get("channel_id", ""),
            "slug": spec.get("channel_slug", d.name),
            "name": spec.get("channel_name", d.name),
            "ypp_score": ident.get("ypp_score", spec.get("ypp_score", 0)),
            "ypp_risk_level": ident.get("ypp_risk_level", spec.get("ypp_risk_level", "UNKNOWN")),
            "has_identity": id_p.exists(),
            "has_blueprint": bp_p.exists(),
            "has_master_spec": spec_p.exists(),
            "blueprint_hash": _sha256_file(bp_p),
            "voice_slot_id": ident.get("voice_profile", {}).get("voice_slot_id", ""),
            "font_pair": ident.get("editing_fingerprint", {}).get("font_pair", ""),
            "palette_hexes": ident.get("visual_fingerprint", {}).get("palette_hexes", []),
            "music_genre": ident.get("editing_fingerprint", {}).get("music_genre", ""),
            "dir": str(d),
            "spec": spec,
            "identity": ident,
            "edit_blueprint": bp,
        })
    items.sort(key=lambda x: x["channel_id"] or x["slug"])
    return items


def get_channel(slug_or_id: str) -> dict[str, Any] | None:
    needle = slug_or_id.strip().lower()
    for ch in list_channels():
        if ch["slug"].lower() == needle or ch["channel_id"].lower() == needle:
            return ch
    return None


def audit_collisions() -> dict[str, Any]:
    channels = list_channels()
    seen_voice: dict[str, str] = {}
    seen_font: dict[str, str] = {}
    seen_pal: dict[tuple[str, ...], str] = {}
    seen_music: dict[str, str] = {}
    collisions: list[str] = []
    missing_files: list[str] = []
    low_scores: list[str] = []

    for ch in channels:
        cid = f"{ch['channel_id']}:{ch['slug']}"
        if not (ch["has_identity"] and ch["has_blueprint"] and ch["has_master_spec"]):
            missing_files.append(cid)
        if ch["ypp_score"] < 90:
            low_scores.append(f"{cid} ({ch['ypp_score']}/100)")

        v = ch["voice_slot_id"]
        if v:
            if v in seen_voice:
                collisions.append(f"VOICE collision: {v} ({seen_voice[v]} vs {cid})")
            seen_voice[v] = cid
        f = ch["font_pair"]
        if f:
            if f in seen_font:
                collisions.append(f"FONT collision: {f} ({seen_font[f]} vs {cid})")
            seen_font[f] = cid
        p = tuple(x.upper() for x in ch["palette_hexes"])
        if p:
            if p in seen_pal:
                collisions.append(f"PALETTE collision: {p} ({seen_pal[p]} vs {cid})")
            seen_pal[p] = cid
        m = ch["music_genre"]
        if m:
            if m in seen_music:
                collisions.append(f"MUSIC collision: {m} ({seen_music[m]} vs {cid})")
            seen_music[m] = cid

    passed = (len(collisions) == 0) and (len(missing_files) == 0) and (len(low_scores) == 0)
    return {
        "passed": passed,
        "total_channels": len(channels),
        "collisions": collisions,
        "missing_files": missing_files,
        "low_scores": low_scores,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Agency Unified Channel Loader v5.1")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--get", default="")
    ap.add_argument("--blueprint", default="")
    ap.add_argument("--audit-collisions", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if args.audit_collisions:
        res = audit_collisions()
        print(json.dumps(res, indent=2, ensure_ascii=False))
        sys.exit(0 if res["passed"] else 1)

    if args.get:
        ch = get_channel(args.get)
        if not ch:
            print(json.dumps({"error": f"Channel not found: {args.get}"}))
            sys.exit(1)
        print(json.dumps(ch, indent=2, ensure_ascii=False))
        return

    if args.blueprint:
        ch = get_channel(args.blueprint)
        if not ch:
            print(json.dumps({"error": f"Channel not found: {args.blueprint}"}))
            sys.exit(1)
        print(json.dumps(ch["edit_blueprint"], indent=2, ensure_ascii=False))
        return

    # Default: --list
    rows = [
        {k: v for k, v in ch.items() if k not in {"spec", "identity", "edit_blueprint"}}
        for ch in list_channels()
    ]
    print(json.dumps(rows, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
