"""Triple-Backup & Public GitHub Auto-Sync Engine (Zero external dependencies).

Modes:
  --stage              Stage + sanitize clean plugins/core/scripts into github_sync_repo/ + security audit.
  --zip <version>      Create timestamped ZIP backup in D:\\Niche_Factory_Studio\\backups\\.
  --push <ver> <note>  Stage, audit, update version.json, create backup ZIP, and git commit + push to origin main.
  --pull               Zero-login check vs Public GitHub Raw version.json; auto-downloads & updates local files
                       and prints a loud Roman Urdu notification when a newer version is installed.
  --audit              Run strict public-repo secret/PII audit on github_sync_repo/.
"""

from __future__ import annotations

import argparse
import datetime
import io
import json
import re
import shutil
import subprocess
import sys
import urllib.request
import zipfile
from pathlib import Path

STUDIO_ROOT = Path(r"D:\Niche_Factory_Studio")
REPO_DIR = STUDIO_ROOT / "github_sync_repo"
BACKUPS_DIR = STUDIO_ROOT / "backups"
CONFIG_DIR = STUDIO_ROOT / "config"
SYNC_CONFIG_PATH = CONFIG_DIR / "sync_config.json"
LOCAL_VERSION_PATH = STUDIO_ROOT / "version.json"
PLUGINS_ROOT = Path(r"C:\Users\user\.gemini\config\plugins")

PLUGIN_NAMES = [
    "new-niche-system-maker",
]

CORE_FILES = [
    "WORKFLOW_ARCHITECT_v3.0.md",
    "00_MASTER_PROMPTING_BIBLE_vNext.md",
]

SAFE_SCRIPT_NAMES = [
    "auto_sync.py",
    "cloud_pillar.py",
    "export_niche_pack.py",
    "extract_2min_forensics.py",
    "init_master_db.py",
    "make_side_by_side.py",
    "sync_check.py",
    "sync_cloud_backup.py",
    "triple_backup_health.py",
    "validate_niche_pack.py",
]

# Sanitize private emails & private Google resource IDs before staging to PUBLIC repo
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
GDOCS_URL_RE = re.compile(r"https://docs\.google\.com/(?:spreadsheets|document)/d/[A-Za-z0-9_\-]+[^\s\)\"`']*", re.I)
GDRIVE_URL_RE = re.compile(r"https://drive\.google\.com/drive/folders/[A-Za-z0-9_\-]+[^\s\)\"`']*", re.I)
PRIVATE_ID_LITERALS = [
    "<PRIVATE_DRIVE_ID>",
    "<PRIVATE_DRIVE_ID>",
    "<PRIVATE_DRIVE_ID>",
    "<PRIVATE_DRIVE_ID>",
    "<PRIVATE_DRIVE_ID>",
    "<PRIVATE_DRIVE_ID>",
]

TEXT_EXTS = {".md", ".txt", ".json", ".py", ".bat"}
FORBIDDEN_EXTS = {".env", ".xlsx", ".xls", ".mp4", ".mov", ".mkv", ".png", ".jpg", ".jpeg", ".webp", ".pem", ".key", ".zip"}
SECRET_PATTERNS = [
    re.compile(r"AIza[0-9A-Za-z\-_]{35}"),
    re.compile(r"ghp_[0-9A-Za-z]{36}"),
    re.compile(r"sk-[0-9A-Za-z]{32,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"arslanautomation9293@gmail\.com", re.I),
    re.compile(r"mubeenecommerce@gmail\.com", re.I),
]


def _ver_tuple(v: str) -> tuple[int, ...]:
    parts = [int(p) for p in str(v or "0").lower().lstrip("v").split(".") if p.isdigit()]
    return tuple(parts) if parts else (0,)


def _sanitize_text(text: str) -> str:
    out = GDOCS_URL_RE.sub("<PRIVATE_GOOGLE_DOC_OR_SHEET_URL>", text)
    out = GDRIVE_URL_RE.sub("<PRIVATE_GOOGLE_DRIVE_FOLDER_URL>", out)
    out = EMAIL_RE.sub("<TEAM_EMAIL>", out)
    for pid in PRIVATE_ID_LITERALS:
        out = out.replace(pid, "<PRIVATE_DRIVE_ID>")
    return out


def _copy_sanitized(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.suffix.lower() in TEXT_EXTS:
        clean = _sanitize_text(src.read_text(encoding="utf-8-sig"))
        dst.write_text(clean, encoding="utf-8")
    else:
        shutil.copy2(src, dst)


def stage_clean_repo() -> dict:
    # Clean staged folders (keep .git, .gitignore, README.md, TEAM_SETUP.bat, version.json)
    for sub in ("plugins", "core", "scripts"):
        target = REPO_DIR / sub
        if target.exists():
            shutil.rmtree(target)
        target.mkdir(parents=True, exist_ok=True)

    count = 0
    for pname in PLUGIN_NAMES:
        src_root = PLUGINS_ROOT / pname
        if not src_root.exists():
            continue
        for src in sorted(src_root.rglob("*")):
            if not src.is_file() or "__pycache__" in src.parts:
                continue
            rel = src.relative_to(src_root)
            _copy_sanitized(src, REPO_DIR / "plugins" / pname / rel)
            count += 1

    for fname in CORE_FILES:
        src = STUDIO_ROOT / fname
        if src.exists():
            _copy_sanitized(src, REPO_DIR / "core" / fname)
            count += 1

    tpl_src = STUDIO_ROOT / "niches" / "_TEMPLATE"
    if tpl_src.exists():
        for src in sorted(tpl_src.rglob("*")):
            if src.is_file():
                _copy_sanitized(src, REPO_DIR / "core" / "_TEMPLATE" / src.relative_to(tpl_src))
                count += 1

    scripts_src = STUDIO_ROOT / "scripts"
    for sname in SAFE_SCRIPT_NAMES:
        src = scripts_src / sname
        if src.exists():
            _copy_sanitized(src, REPO_DIR / "scripts" / sname)
            count += 1

    return {"staged_files": count, "repo_dir": str(REPO_DIR)}


def audit_public_repo() -> dict:
    issues: list[str] = []
    checked = 0
    for p in sorted(REPO_DIR.rglob("*")):
        if ".git" in p.parts or not p.is_file():
            continue
        checked += 1
        if p.suffix.lower() in FORBIDDEN_EXTS or p.name.lower() in (".env", "master_pillar_config.json", "sync_config.json"):
            issues.append(f"FORBIDDEN FILE: {p.relative_to(REPO_DIR)}")
            continue
        if p.suffix.lower() in TEXT_EXTS:
            txt = p.read_text(encoding="utf-8-sig", errors="ignore")
            for pat in SECRET_PATTERNS:
                m = pat.search(txt)
                if m and p.name != "auto_sync.py":
                    issues.append(f"SECRET/PII MATCH in {p.relative_to(REPO_DIR)}: {m.group(0)[:12]}...")
            for pid in PRIVATE_ID_LITERALS:
                if pid in txt and p.name != "auto_sync.py":
                    issues.append(f"PRIVATE DRIVE ID in {p.relative_to(REPO_DIR)}")
    return {"passed": len(issues) == 0, "files_checked": checked, "issues": issues}


def create_backup_zip(version: str) -> Path:
    BACKUPS_DIR.mkdir(parents=True, exist_ok=True)
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_ver = re.sub(r"[^A-Za-z0-9._\-]", "_", version)
    zip_path = BACKUPS_DIR / f"Niche_Factory_Backup_{safe_ver}_{ts}.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(REPO_DIR.rglob("*")):
            if ".git" in p.parts or not p.is_file():
                continue
            zf.write(p, arcname=p.relative_to(REPO_DIR).as_posix())
    return zip_path


def _load_sync_config() -> dict:
    if SYNC_CONFIG_PATH.exists():
        return json.loads(SYNC_CONFIG_PATH.read_text(encoding="utf-8-sig"))
    return {}


def push_update(version: str, summary: str) -> dict:
    stage = stage_clean_repo()
    ver_obj = {
        "repo_name": _load_sync_config().get("repo_name", "niche-factory-os-plugins"),
        "current_version": version,
        "updated_at": datetime.date.today().isoformat(),
        "changelog_roman_urdu": summary,
    }
    (REPO_DIR / "version.json").write_text(json.dumps(ver_obj, indent=2), encoding="utf-8")
    LOCAL_VERSION_PATH.write_text(json.dumps(ver_obj, indent=2), encoding="utf-8")

    audit = audit_public_repo()
    if not audit["passed"]:
        raise RuntimeError(f"SECURITY AUDIT BLOCKED PUSH: {audit['issues']}")

    zip_path = create_backup_zip(version)
    git_exe = shutil.which("git")
    pushed = False
    git_msg = "git not installed or remote not configured yet"
    if git_exe and (REPO_DIR / ".git").exists():
        subprocess.run([git_exe, "-C", str(REPO_DIR), "add", "."], check=True)
        diff = subprocess.run([git_exe, "-C", str(REPO_DIR), "status", "--porcelain"], capture_output=True, text=True)
        if diff.stdout.strip():
            subprocess.run([git_exe, "-C", str(REPO_DIR), "commit", "-m", f"{version}: {summary}"], check=True)
        res = subprocess.run([git_exe, "-C", str(REPO_DIR), "push", "-u", "origin", "main"], capture_output=True, text=True)
        pushed = res.returncode == 0
        git_msg = "pushed to origin/main" if pushed else (res.stderr.strip() or res.stdout.strip())

    return {
        "stage": stage,
        "audit": audit,
        "backup_zip": str(zip_path),
        "backup_zip_bytes": zip_path.stat().st_size,
        "git_pushed": pushed,
        "git_status": git_msg,
    }


def pull_update() -> int:
    cfg = _load_sync_config()
    raw_url = cfg.get("raw_version_url", "")
    zip_url = cfg.get("repo_zip_url", "")
    if not raw_url or not zip_url or "TBD" in raw_url:
        print("INFO: Public GitHub URL not configured yet in config/sync_config.json.")
        return 0

    local_ver = "v0.0"
    if LOCAL_VERSION_PATH.exists():
        try:
            local_ver = json.loads(LOCAL_VERSION_PATH.read_text(encoding="utf-8-sig")).get("current_version", "v0.0")
        except Exception:
            local_ver = "v0.0"

    with urllib.request.urlopen(raw_url, timeout=15) as resp:
        remote = json.loads(resp.read().decode("utf-8"))
    remote_ver = remote.get("current_version", "v0.0")
    changelog = remote.get("changelog_roman_urdu", "")

    if _ver_tuple(remote_ver) <= _ver_tuple(local_ver):
        print(f"OK: System up to date ({local_ver}).")
        return 0

    with urllib.request.urlopen(zip_url, timeout=60) as resp:
        data = resp.read()
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        root_prefix = zf.namelist()[0].split("/")[0] + "/"
        for member in zf.infolist():
            if member.is_dir():
                continue
            rel = member.filename[len(root_prefix) :] if member.filename.startswith(root_prefix) else member.filename
            if rel.startswith("plugins/"):
                dest = PLUGINS_ROOT / rel[len("plugins/") :]
            elif rel.startswith("core/"):
                sub = rel[len("core/") :]
                dest = (STUDIO_ROOT / "niches" / sub) if sub.startswith("_TEMPLATE/") else (STUDIO_ROOT / sub)
            elif rel.startswith("scripts/"):
                dest = STUDIO_ROOT / rel
            elif rel == "version.json":
                dest = LOCAL_VERSION_PATH
            else:
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(zf.read(member))

    print("=" * 72)
    print(f"[AUTO-UPDATE APPLIED] System {local_ver} se {remote_ver} par auto-update ho gaya hai!")
    print(f"Nayi Changes: {changelog}")
    print("=" * 72)
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Triple-Backup & Public GitHub Auto-Sync Engine")
    parser.add_argument("--stage", action="store_true")
    parser.add_argument("--audit", action="store_true")
    parser.add_argument("--zip", default="", metavar="VERSION")
    parser.add_argument("--push", nargs=2, metavar=("VERSION", "SUMMARY"))
    parser.add_argument("--pull", action="store_true")
    args = parser.parse_args()

    try:
        if args.stage:
            st = stage_clean_repo()
            au = audit_public_repo()
            print(json.dumps({"stage": st, "audit": au}, indent=2))
            sys.exit(0 if au["passed"] else 1)
        if args.audit:
            au = audit_public_repo()
            print(json.dumps(au, indent=2))
            sys.exit(0 if au["passed"] else 1)
        if args.zip:
            zp = create_backup_zip(args.zip)
            print(json.dumps({"backup_zip": str(zp), "bytes": zp.stat().st_size}, indent=2))
            return
        if args.push:
            res = push_update(args.push[0], args.push[1])
            print(json.dumps(res, indent=2))
            return
        if args.pull:
            sys.exit(pull_update())
        parser.print_help()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
