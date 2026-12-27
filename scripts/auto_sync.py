"""Triple-Backup & Public GitHub Auto-Sync Engine v3.1 (Zero external dependencies).

Modes:
  --stage                  Stage + sanitize clean plugins/core/scripts into github_sync_repo/ + security audit.
  --zip <version>          Create timestamped ZIP backup in D:\\Niche_Factory_Studio\\backups\\.
  --push <ver> <note>      Stage, build SHA-256 manifest in version.json, audit, create ZIP, git commit + push.
  --verify-and-pull        Triple-Check Startup Verification (zero GitHub login required):
                             1) Remote vs Local version match
                             2) Per-file SHA-256 integrity match (CRLF-normalized for cross-platform safety)
                             3) Auto-download & repair/overwrite if outdated, missing, or tampered
  --pull                   Clean alias for --verify-and-pull.
  --audit                  Run strict public-repo secret/PII audit on github_sync_repo/.
"""

from __future__ import annotations

import argparse
import datetime
import getpass
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
import zipfile
from pathlib import Path

def _find_git() -> str | None:
    exe = shutil.which("git")
    if exe:
        return exe
    for cand in (
        r"C:\Program Files\Git\cmd\git.exe",
        r"C:\Program Files (x86)\Git\cmd\git.exe",
        os.path.expandvars(r"%LOCALAPPDATA%\Programs\Git\cmd\git.exe"),
    ):
        if Path(cand).is_file():
            return cand
    return None


def _default_studio_root() -> Path:
    if Path("D:\\").exists():
        return Path(r"D:\Niche_Factory_Studio")
    return Path.home() / "Niche_Factory_Studio"


STUDIO_ROOT = _default_studio_root()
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
    "WORKFLOW_ARCHITECT.md",
    "MASTER_PROMPTING_BIBLE.md",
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

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
GDOCS_URL_RE = re.compile(r"https://docs\.google\.com/(?:spreadsheets|document)/d/[A-Za-z0-9_\-]+[^\s\)\"`']*", re.I)
GDRIVE_URL_RE = re.compile(r"https://drive\.google\.com/drive/folders/[A-Za-z0-9_\-]+[^\s\)\"`']*", re.I)
PRIVATE_ID_LITERALS = [
    "1CqRSfgjJKZuFkxsX_T6JqCGEDPTIrqm1heZFNgjbUbI",
    "1YVX2G291NCDqMeKA_2_yF6KErM5hxZzY",
    "1agj04FOn88KK-D1Qz4IZxyuyHGngku5-",
    "1BS96h7qXTFUAym26bBzKmKlwgopkRR2f",
    "1b2oJ8Xns6HkqUWAL1Pef6GmrlLOuLJrVRTjthgw5jiw",
    "1IFlrc1Rqr0QhZmiUOfms9JccE-Lm4WI80qzLaEhbnKg",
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


def _norm_sha256_bytes(data: bytes, is_text: bool) -> str:
    if is_text:
        data = data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    return hashlib.sha256(data).hexdigest()


def _norm_sha256_file(path: Path) -> str:
    return _norm_sha256_bytes(path.read_bytes(), path.suffix.lower() in TEXT_EXTS)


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
        dst.write_text(clean, encoding="utf-8", newline="\n")
    else:
        shutil.copy2(src, dst)


def _rel_to_local_dest(rel: str) -> Path | None:
    if rel.startswith("plugins/"):
        return PLUGINS_ROOT / rel[len("plugins/") :]
    if rel.startswith("core/"):
        sub = rel[len("core/") :]
        return (STUDIO_ROOT / "niches" / sub) if sub.startswith("_TEMPLATE/") else (STUDIO_ROOT / sub)
    if rel.startswith("scripts/"):
        return STUDIO_ROOT / rel
    return None


def stage_clean_repo() -> dict:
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


def build_sha256_manifest() -> dict[str, str]:
    manifest: dict[str, str] = {}
    for sub in ("plugins", "core", "scripts"):
        base = REPO_DIR / sub
        if not base.exists():
            continue
        for p in sorted(base.rglob("*")):
            if p.is_file():
                rel = p.relative_to(REPO_DIR).as_posix()
                manifest[rel] = _norm_sha256_file(p)
    return manifest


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
    latest_zip = BACKUPS_DIR / "Niche_Factory_OS_LATEST.zip"
    for target in (zip_path, latest_zip):
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
            for p in sorted(REPO_DIR.rglob("*")):
                if ".git" in p.parts or not p.is_file():
                    continue
                zf.write(p, arcname=p.relative_to(REPO_DIR).as_posix())
    return zip_path


def _load_sync_config() -> dict:
    if SYNC_CONFIG_PATH.exists():
        return json.loads(SYNC_CONFIG_PATH.read_text(encoding="utf-8-sig"))
    return {}


def _is_owner_master_pc() -> bool:
    """Owner master PC keeps private live Drive/Sheet links locally inside SKILL.md/AGENTS.md."""
    return (CONFIG_DIR / "master_pillar_config.json").exists() and (REPO_DIR / ".git").exists()


IMPORTANT_TOKENS = (".py", "SKILL.md", "AGENTS.md", "MASTER_PROMPTING_BIBLE", "WORKFLOW_ARCHITECT", "agent_0", "plugin.json")


def check_important_changes() -> dict:
    stage_clean_repo()
    cur = build_sha256_manifest()
    base: dict[str, str] = {}
    if LOCAL_VERSION_PATH.is_file():
        try:
            base = json.loads(LOCAL_VERSION_PATH.read_text(encoding="utf-8-sig")).get("files_sha256", {})
        except Exception:
            base = {}
    changed = [rel for rel, h in cur.items() if base.get(rel) != h]
    important = [r for r in changed if any(tok in r for tok in IMPORTANT_TOKENS)]
    prompt_msg = ""
    if important:
        sample = ", ".join(Path(x).name for x in important[:5])
        prompt_msg = (
            f"🔔 Important fix detect hui hai ({sample}). "
            "Kya main isay GitHub + Google Drive (`01_SHARING_LATEST`) par push kar doon "
            "taake poori team ke paas auto-update chala jaye?"
        )
    return {"has_important_changes": len(important) > 0, "important_files": important, "prompt_roman_urdu": prompt_msg}


def push_update(version: str, summary: str, author: str = "") -> dict:
    author_name = (author or os.getenv("NF_AUTHOR") or getpass.getuser() or "Team").strip()
    git_exe = _find_git()
    rebase_msg = "skipped (no .git)"
    if git_exe and (REPO_DIR / ".git").exists():
        rem = subprocess.run([git_exe, "-C", str(REPO_DIR), "remote"], capture_output=True, text=True)
        if "origin" in (rem.stdout or ""):
            rb = subprocess.run([git_exe, "-C", str(REPO_DIR), "pull", "--rebase", "origin", "main"], capture_output=True, text=True)
            rebase_msg = "rebased OK" if rb.returncode == 0 else f"rebase note: {(rb.stderr or rb.stdout).strip()[:200]}"

    stage = stage_clean_repo()
    files_sha256 = build_sha256_manifest()
    ver_obj = {
        "repo_name": _load_sync_config().get("repo_name", "niche-factory-os-plugins"),
        "current_version": version,
        "updated_at": datetime.date.today().isoformat(),
        "updated_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "author": author_name,
        "changelog_roman_urdu": summary,
        "file_count": len(files_sha256),
        "files_sha256": files_sha256,
    }
    (REPO_DIR / "version.json").write_text(json.dumps(ver_obj, indent=2), encoding="utf-8", newline="\n")
    LOCAL_VERSION_PATH.write_text(json.dumps(ver_obj, indent=2), encoding="utf-8", newline="\n")

    audit = audit_public_repo()
    if not audit["passed"]:
        raise RuntimeError(f"SECURITY AUDIT BLOCKED PUSH: {audit['issues']}")

    zip_path = create_backup_zip(version)
    pushed = False
    git_msg = "git not installed or remote not configured yet"
    if git_exe and (REPO_DIR / ".git").exists():
        subprocess.run([git_exe, "-C", str(REPO_DIR), "add", "."], check=True)
        diff = subprocess.run([git_exe, "-C", str(REPO_DIR), "status", "--porcelain"], capture_output=True, text=True)
        if diff.stdout.strip():
            subprocess.run([git_exe, "-C", str(REPO_DIR), "commit", "-m", f"{version} ({author_name}): {summary}"], check=True)
        res = subprocess.run([git_exe, "-C", str(REPO_DIR), "push", "-u", "origin", "main"], capture_output=True, text=True)
        pushed = res.returncode == 0
        git_msg = "pushed to origin/main" if pushed else (res.stderr.strip() or res.stdout.strip())

    return {
        "author": author_name,
        "rebase_status": rebase_msg,
        "stage": stage,
        "audit": audit,
        "sha256_manifest_count": len(files_sha256),
        "backup_zip": str(zip_path),
        "latest_zip": str(BACKUPS_DIR / "Niche_Factory_OS_LATEST.zip"),
        "backup_zip_bytes": zip_path.stat().st_size,
        "git_pushed": pushed,
        "git_status": git_msg,
    }


def verify_and_pull() -> int:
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
    remote_manifest: dict[str, str] = remote.get("files_sha256", {})

    # Check 1: Version match
    version_match = (local_ver == remote_ver)

    # Check 2: Per-file SHA-256 integrity (owner PC checks sanitized staging copy so private local URLs aren't overwritten)
    is_owner = _is_owner_master_pc()
    mismatched: list[str] = []
    for rel, expected_sha in remote_manifest.items():
        if is_owner:
            target = REPO_DIR / rel
            if not target.exists() or _norm_sha256_file(target) != expected_sha:
                mismatched.append(rel)
        else:
            dest = _rel_to_local_dest(rel)
            if dest is None:
                continue
            if not dest.exists():
                mismatched.append(rel)
            else:
                local_bytes = dest.read_bytes()
                is_txt = dest.suffix.lower() in TEXT_EXTS
                if _norm_sha256_bytes(local_bytes, is_txt) != expected_sha:
                    mismatched.append(rel)

    total_files = len(remote_manifest)
    if version_match and not mismatched:
        print(f"OK: TRIPLE-CHECK PASSED ({remote_ver} | {total_files}/{total_files} files SHA-256 verified | Ready to work)")
        return 0

    # Check 3: Auto-repair / overwrite
    if is_owner:
        print(
            f"WARN: OWNER PC DRIFT DETECTED (local={local_ver}, remote={remote_ver}, mismatched={len(mismatched)}: {mismatched[:5]}). "
            "Run --push to publish latest local edits without overwriting private local URLs."
        )
        return 0

    with urllib.request.urlopen(zip_url, timeout=60) as resp:
        data = resp.read()
    updated_count = 0
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        root_prefix = zf.namelist()[0].split("/")[0] + "/"
        for member in zf.infolist():
            if member.is_dir():
                continue
            rel = member.filename[len(root_prefix) :] if member.filename.startswith(root_prefix) else member.filename
            if rel == "version.json":
                LOCAL_VERSION_PATH.write_bytes(zf.read(member))
                continue
            dest = _rel_to_local_dest(rel)
            if dest is None:
                continue
            if (not version_match) or (rel in mismatched) or (not dest.exists()):
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(zf.read(member))
                updated_count += 1

    print("=" * 72)
    print(f"AUTO-UPDATED: {local_ver} -> {remote_ver} ({updated_count} files updated/repaired from Master).")
    if changelog:
        print(f"Nayi Changes: {changelog}")
    print("Ab kaam shuru ho raha hai.")
    print("=" * 72)
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Triple-Backup & Public GitHub Auto-Sync Engine v3.1")
    parser.add_argument("--stage", action="store_true")
    parser.add_argument("--audit", action="store_true")
    parser.add_argument("--check-important", action="store_true")
    parser.add_argument("--zip", default="", metavar="VERSION")
    parser.add_argument("--push", nargs=2, metavar=("VERSION", "SUMMARY"))
    parser.add_argument("--author", default="", help="Author name for Two-Way Team Push")
    parser.add_argument("--pull", action="store_true")
    parser.add_argument("--verify-and-pull", action="store_true")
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
        if args.check_important:
            print(json.dumps(check_important_changes(), indent=2, ensure_ascii=False))
            return
        if args.zip:
            zp = create_backup_zip(args.zip)
            print(json.dumps({"backup_zip": str(zp), "bytes": zp.stat().st_size}, indent=2))
            return
        if args.push:
            res = push_update(args.push[0], args.push[1], author=args.author)
            print(json.dumps(res, indent=2))
            return
        if args.pull or args.verify_and_pull:
            sys.exit(verify_and_pull())
        parser.print_help()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
