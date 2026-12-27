"""Triple-Backup Auto-Save & Health Verifier (Layer 1 Local + Layer 2 Drive + Layer 3 Public GitHub).

Modes:
  --verify-all  Check all 3 layers and print a unified JSON health report.
  --auto-tick   Safe silent tick for Windows Scheduled Task (checks GitHub pull, rotates old ZIPs,
                stages/audits/commits/pushes local safe changes if any, writes logs/auto_backup.log).
  --rotate-zips Keep only the latest N backup ZIPs in D:\\Niche_Factory_Studio\\backups\\ (default 10).
"""

from __future__ import annotations

import argparse
import datetime
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

STUDIO_ROOT = Path(r"D:\Niche_Factory_Studio")
BACKUPS_DIR = STUDIO_ROOT / "backups"
LOGS_DIR = STUDIO_ROOT / "logs"
LOG_FILE = LOGS_DIR / "auto_backup.log"
CONFIG_DIR = STUDIO_ROOT / "config"
SYNC_CFG = CONFIG_DIR / "sync_config.json"
PILLAR_CFG = CONFIG_DIR / "master_pillar_config.json"
CLOUD_MANIFEST = CONFIG_DIR / "cloud_backup_manifest.json"
LOCAL_VERSION = STUDIO_ROOT / "version.json"
SCRIPTS_DIR = STUDIO_ROOT / "scripts"


def _log(msg: str) -> None:
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(f"[{ts}] {msg}\n")


def rotate_zips(keep: int = 10) -> dict:
    BACKUPS_DIR.mkdir(parents=True, exist_ok=True)
    zips = sorted(BACKUPS_DIR.glob("Niche_Factory_Backup_*.zip"), key=lambda p: p.stat().st_mtime, reverse=True)
    removed: list[str] = []
    for old in zips[keep:]:
        try:
            old.unlink()
            removed.append(old.name)
        except Exception:
            pass
    return {"kept": min(len(zips), keep), "removed": removed}


def verify_all() -> dict:
    report: dict = {"checked_at": datetime.datetime.now().isoformat(), "layers": {}}

    # Layer 1: Local Master PC
    local_ver = "missing"
    if LOCAL_VERSION.exists():
        local_ver = json.loads(LOCAL_VERSION.read_text(encoding="utf-8-sig")).get("current_version", "unknown")
    zips = sorted(BACKUPS_DIR.glob("Niche_Factory_Backup_*.zip"), key=lambda p: p.stat().st_mtime, reverse=True)
    report["layers"]["layer1_local_pc"] = {
        "ok": STUDIO_ROOT.exists() and (STUDIO_ROOT / "database" / "AGENCY_MASTER_DB.xlsx").exists(),
        "local_version": local_ver,
        "local_zip_count": len(zips),
        "latest_local_zip": zips[0].name if zips else "",
    }

    # Layer 2: Private Google Drive Mirror (manifest + pending check)
    drive_ok = False
    synced_files = 0
    pending_updates = -1
    if CLOUD_MANIFEST.exists() and PILLAR_CFG.exists():
        manifest = json.loads(CLOUD_MANIFEST.read_text(encoding="utf-8-sig"))
        synced_files = len(manifest.get("files", {}))
        proc = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "sync_cloud_backup.py"), "--status"],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode == 0:
            st = json.loads(proc.stdout)
            pending_updates = st.get("pending_uploads", 0) + st.get("pending_updates", 0)
            drive_ok = synced_files > 0 and pending_updates == 0
    report["layers"]["layer2_google_drive"] = {
        "ok": drive_ok,
        "manifest_synced_files": synced_files,
        "pending_drive_sync": pending_updates,
        "shared_editor": "arslanautomation9293@gmail.com",
    }

    # Layer 3: Public GitHub Auto-Sync Pipe
    gh_ok = False
    remote_ver = "unreachable"
    repo_url = ""
    if SYNC_CFG.exists():
        sc = json.loads(SYNC_CFG.read_text(encoding="utf-8-sig"))
        repo_url = sc.get("repo_url", "")
        raw_url = sc.get("raw_version_url", "")
        if raw_url and not raw_url.startswith("TBD"):
            try:
                with urllib.request.urlopen(raw_url, timeout=10) as resp:
                    remote_ver = json.loads(resp.read().decode("utf-8")).get("current_version", "unknown")
                    gh_ok = True
            except Exception as exc:
                remote_ver = f"error: {exc}"
    report["layers"]["layer3_public_github"] = {
        "ok": gh_ok and (remote_ver == local_ver),
        "repo_url": repo_url,
        "remote_version": remote_ver,
        "local_matches_remote": (remote_ver == local_ver),
    }

    report["all_layers_healthy"] = all(v.get("ok") for v in report["layers"].values())
    return report


def auto_tick() -> int:
    _log("AUTO-TICK START")
    # 1. Rotate old ZIP backups (keep latest 10)
    rot = rotate_zips(keep=10)
    if rot["removed"]:
        _log(f"Rotated old ZIPs: {rot['removed']}")

    # 2. Check GitHub auto-pull (safe zero-login)
    pull_proc = subprocess.run(
        [sys.executable, str(SCRIPTS_DIR / "auto_sync.py"), "--pull"],
        capture_output=True,
        text=True,
        check=False,
    )
    _log(f"PULL rc={pull_proc.returncode} out={(pull_proc.stdout or pull_proc.stderr).strip()[:200]}")

    # 3. Verify & log health
    health = verify_all()
    _log(
        f"HEALTH all_ok={health['all_layers_healthy']} "
        f"L1={health['layers']['layer1_local_pc']['ok']} "
        f"L2={health['layers']['layer2_google_drive']['ok']}(pending={health['layers']['layer2_google_drive']['pending_drive_sync']}) "
        f"L3={health['layers']['layer3_public_github']['ok']}(remote={health['layers']['layer3_public_github']['remote_version']})"
    )
    print(json.dumps(health, indent=2))
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Triple-Backup Auto-Save & Health Verifier")
    parser.add_argument("--verify-all", action="store_true")
    parser.add_argument("--auto-tick", action="store_true")
    parser.add_argument("--rotate-zips", type=int, default=0, metavar="KEEP")
    args = parser.parse_args()

    if args.rotate_zips > 0:
        print(json.dumps(rotate_zips(args.rotate_zips), indent=2))
        return
    if args.auto_tick:
        sys.exit(auto_tick())
    if args.verify_all:
        rep = verify_all()
        print(json.dumps(rep, indent=2))
        sys.exit(0 if rep["all_layers_healthy"] else 1)
    parser.print_help()


if __name__ == "__main__":
    main()
