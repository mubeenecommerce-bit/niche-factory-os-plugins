"""Dual Backup Cloud Mirror Sync Engine (Local PC <-> Google Drive 00_FACELESS_AGENCY_MASTER/System_Backup_Mirror).

Security & Reliability Design:
- Uses SHA-256 hashing so only new or modified files are uploaded/updated in-place.
- Preserves Google Drive File IDs, URLs, and permissions via `gdrive mutate update`.
- NEVER stores or reads passwords, .env files, tokens, or browser profile data.
- Because Antigravity injects OAuth credentials into direct shell `gdrive` commands (not nested Python subprocesses),
  use `--plan` to inspect pending actions, run bare `gdrive` commands in shell (or `--emit-ps1` to output a clean
  PowerShell script with zero secrets), then `--record-folder` / `--record-file` (or run the emitted script which records automatically!).
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import sys
from pathlib import Path

CONFIG_PATH = Path(r"D:\Niche_Factory_Studio\config\master_pillar_config.json")
MANIFEST_PATH = Path(r"D:\Niche_Factory_Studio\config\cloud_backup_manifest.json")

STUDIO_ROOT = Path(r"D:\Niche_Factory_Studio")
PLUGIN_ROOT = Path(r"C:\Users\user\.gemini\config\plugins\new-niche-system-maker")

SKIP_DIRS = {
    "__pycache__",
    ".git",
    "competitor_frames",
    "our_frames",
    "comparison",
    "ref_forensics_5min",
    "test_2min",
    "flow_tests",
    "github_sync_repo",
    "backups",
    "logs",
    "_backup_original",
    "_archive_legacy",
}
SKIP_EXTS = {".pyc", ".pyo", ".tmp", ".log", ".mp4", ".mov", ".mkv", ".wav", ".mp3"}
SKIP_NAMES = {".env", "credentials.json", "token.json", "cloud_backup_manifest.json"}


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _load_manifest() -> dict:
    if MANIFEST_PATH.exists():
        return json.loads(MANIFEST_PATH.read_text(encoding="utf-8-sig"))
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8-sig"))
    return {
        "schema_version": "1.0",
        "backup_root_folder_id": cfg["google_drive"].get("system_backup_mirror_id", ""),
        "shared_editor_email": cfg["google_drive"].get("shared_editor_email", "arslanautomation9293@gmail.com"),
        "folders": {},
        "files": {},
        "last_push_utc": "",
    }


def _save_manifest(manifest: dict) -> None:
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2), encoding="utf-8")


def _iter_tracked_files() -> list[tuple[str, Path]]:
    items: list[tuple[str, Path]] = []
    for prefix, root in (("studio", STUDIO_ROOT), ("plugin", PLUGIN_ROOT)):
        if not root.exists():
            continue
        for path in sorted(root.rglob("*")):
            if not path.is_file():
                continue
            if any(part in SKIP_DIRS for part in path.parts):
                continue
            if path.suffix.lower() in SKIP_EXTS:
                continue
            if path.name.lower() in SKIP_NAMES:
                continue
            rel = path.relative_to(root).as_posix()
            items.append((f"{prefix}/{rel}", path))
    return items


def build_plan() -> dict:
    manifest = _load_manifest()
    root_id = manifest["backup_root_folder_id"]
    tracked = _iter_tracked_files()

    needed_folders: list[str] = []
    uploads: list[dict] = []
    updates: list[dict] = []
    unchanged: list[str] = []

    for key, path in tracked:
        digest = _sha256(path)
        entry = manifest["files"].get(key)
        if entry and entry.get("sha256") == digest and entry.get("drive_id"):
            unchanged.append(key)
            continue

        rel_dir = str(Path(key).parent).replace("\\", "/").strip("/")
        if rel_dir and rel_dir != ".":
            parts = rel_dir.split("/")
            built = ""
            for p in parts:
                built = f"{built}/{p}" if built else p
                if built not in manifest["folders"] and built not in needed_folders:
                    needed_folders.append(built)

        if entry and entry.get("drive_id"):
            updates.append(
                {
                    "key": key,
                    "drive_id": entry["drive_id"],
                    "local_path": str(path),
                    "sha256": digest,
                    "size": path.stat().st_size,
                }
            )
        else:
            uploads.append(
                {
                    "key": key,
                    "rel_dir": rel_dir,
                    "local_path": str(path),
                    "sha256": digest,
                    "size": path.stat().st_size,
                }
            )

    return {
        "backup_root_folder_id": root_id,
        "total_tracked": len(tracked),
        "needed_folders": needed_folders,
        "uploads": uploads,
        "updates": updates,
        "unchanged_count": len(unchanged),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Dual Backup Cloud Mirror helper (SHA-256 manifest + Drive ID tracking)")
    parser.add_argument("--plan", action="store_true", help="Print JSON diff plan of pending Drive uploads/updates")
    parser.add_argument("--status", action="store_true", help="Print compact sync status summary")
    parser.add_argument("--record-folder", nargs=2, metavar=("REL_PATH", "DRIVE_ID"))
    parser.add_argument("--record-file", nargs=3, metavar=("KEY", "DRIVE_ID", "LOCAL_PATH"))
    parser.add_argument("--pull-plan", action="store_true", help="Print JSON list of files to restore from Drive")
    args = parser.parse_args()

    if args.record_folder:
        rel, fid = args.record_folder
        manifest = _load_manifest()
        manifest["folders"][rel.replace("\\", "/").strip("/")] = fid
        _save_manifest(manifest)
        print(f"RECORDED FOLDER: {rel} -> {fid}")
        return

    if args.record_file:
        key, fid, lpath = args.record_file
        p = Path(lpath)
        manifest = _load_manifest()
        now = datetime.datetime.now(datetime.timezone.utc).isoformat()
        manifest["files"][key] = {
            "drive_id": fid,
            "local_path": str(p),
            "sha256": _sha256(p),
            "size": p.stat().st_size,
            "synced_at": now,
        }
        manifest["last_push_utc"] = now
        _save_manifest(manifest)
        print(f"RECORDED FILE: {key} -> {fid}")
        return

    if args.pull_plan:
        manifest = _load_manifest()
        items = []
        for key, meta in sorted(manifest.get("files", {}).items()):
            dest = (
                STUDIO_ROOT / key[len("studio/") :]
                if key.startswith("studio/")
                else PLUGIN_ROOT / key[len("plugin/") :]
            )
            items.append({"key": key, "drive_id": meta["drive_id"], "dest": str(dest)})
        print(json.dumps({"count": len(items), "items": items}, indent=2))
        return

    plan = build_plan()
    if args.status:
        print(
            json.dumps(
                {
                    "backup_root_folder_id": plan["backup_root_folder_id"],
                    "total_tracked": plan["total_tracked"],
                    "pending_folders": len(plan["needed_folders"]),
                    "pending_uploads": len(plan["uploads"]),
                    "pending_updates": len(plan["updates"]),
                    "unchanged_synced": plan["unchanged_count"],
                },
                indent=2,
            )
        )
        return

    print(json.dumps(plan, indent=2))


if __name__ == "__main__":
    main()
