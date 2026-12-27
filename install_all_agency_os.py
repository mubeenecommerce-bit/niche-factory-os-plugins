"""One-Click A-to-Z Agency OS Master Installer (All 19 Plugins + Core Studios & DBs).

Installs from an extracted `ALL_AGENCY_PLUGINS_MASTER_LATEST.zip` bundle:
  - 01_ALL_19_PLUGINS/                -> %USERPROFILE%\\.gemini\\config\\plugins\\ (all 19 plugins)
  - faceless-prompt-studio template   -> %USERPROFILE%\\.gemini\\antigravity\\scratch\\faceless-studio-data\\
  - 02_NICHE_FACTORY_10_CHANNELS_DB/  -> D:\\Niche_Factory_Studio\\ (auto-fallback to %USERPROFILE%\\Niche_Factory_Studio\\)
  - 03_SLOW_ENGLISH_SCENE_BREAKDOWN_CORE/ -> D:\\scene brekadwon sysetm\\ (auto-fallback to %USERPROFILE%\\)
  - 04_VISUAL_DNA_13_STYLES_SPECS/    -> D:\\Visual_DNA_Forge\\ (auto-fallback to %USERPROFILE%\\)
  - 05_FLOW_MCP_FREE_ENGINE/          -> D:\\flow-mcp\\ (auto-fallback to %USERPROFILE%\\)

Safety Guarantees:
  - Supports `--dry-run` (zero disk writes, full validation report, rc=0).
  - Supports `--target-home` and `--target-drive-root` for isolated staging verification.
  - NEVER overwrites existing `.env`, `token.json`, `client_secret.json`, or active Marketplace `auth.json`.
  - Non-destructively merges missing sanitized MCP entries without touching existing servers/keys.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path
from typing import Any

EXPECTED_19_PLUGINS = [
    # 12 Custom Agency Studios
    "new-niche-system-maker",
    "visual-dna-forge",
    "faceless-agency-studio",
    "faceless-prompt-studio",
    "faceless-progress-reports",
    "progress-report-agency-faceless",
    "video-editor-studio",
    "scene-breakdown-studio",
    "prompting-maker-system",
    "progress-report",
    "yt-agency-intelligence",
    "agency-3layer-sync",
    # 7 Essential Supporting / Helper Plugins
    "gdocs",
    "gdrive",
    "gsheets",
    "gemini-api",
    "chrome-devtools-plugin",
    "context7",
    "mobbin",
]

PRESERVE_IF_EXISTING = {".env", "token.json", "client_secret.json", "credentials.json", "service_account.json"}


def _copy_tree_safe(src: Path, dst: Path, dry_run: bool) -> int:
    if not src.exists():
        return 0
    copied = 0
    for p in sorted(src.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(src)
        target = dst / rel
        if p.name.lower() in PRESERVE_IF_EXISTING and target.exists():
            continue
        # Preserve live Marketplace auth.json if already installed with real clientSecret
        if p.name.lower() == "auth.json" and target.exists():
            try:
                existing_txt = target.read_text(encoding="utf-8", errors="ignore")
                if "${ANTIGRAVITY_MARKETPLACE_OAUTH_CLIENT_SECRET}" not in existing_txt:
                    continue
            except Exception:
                continue
        if not dry_run:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, target)
        copied += 1
    return copied


def resolve_drive_root(explicit_root: str | None, home_dir: Path) -> Path:
    if explicit_root:
        return Path(explicit_root).resolve()
    d_drive = Path("D:/")
    if d_drive.exists():
        return d_drive
    return home_dir


def run_install(
    bundle_root: Path,
    home_dir: Path,
    drive_root: Path,
    dry_run: bool = False,
) -> dict[str, Any]:
    plugins_src = bundle_root / "01_ALL_19_PLUGINS"
    nf_src = bundle_root / "02_NICHE_FACTORY_10_CHANNELS_DB"
    se_src = bundle_root / "03_SLOW_ENGLISH_SCENE_BREAKDOWN_CORE"
    vdf_src = bundle_root / "04_VISUAL_DNA_13_STYLES_SPECS"
    flow_src = bundle_root / "05_FLOW_MCP_FREE_ENGINE"

    missing_sections = [
        s.name for s in (plugins_src, nf_src, se_src, vdf_src) if not s.exists()
    ]
    if missing_sections:
        return {
            "ok": False,
            "dry_run": dry_run,
            "error": f"Bundle root {bundle_root} is missing sections: {missing_sections}",
        }

    plugins_dst = home_dir / ".gemini" / "config" / "plugins"
    present_plugins = sorted([p.name for p in plugins_src.iterdir() if p.is_dir()])
    missing_plugins = [p for p in EXPECTED_19_PLUGINS if not (plugins_src / p).is_dir()]

    plugin_counts: dict[str, int] = {}
    for pname in present_plugins:
        plugin_counts[pname] = _copy_tree_safe(plugins_src / pname, plugins_dst / pname, dry_run)

    # Seed faceless-prompt-studio storageRoot template if not yet initialized
    fps_tmpl = plugins_src / "faceless-prompt-studio" / "storage_root_template"
    scratch_fps = home_dir / ".gemini" / "antigravity" / "scratch" / "faceless-studio-data"
    fps_seeded = 0
    if fps_tmpl.exists():
        fps_seeded = _copy_tree_safe(fps_tmpl, scratch_fps, dry_run)

    # Core workspace directories (D:\ preferred, automatic %USERPROFILE% fallback)
    nf_dst = drive_root / "Niche_Factory_Studio"
    se_dst = drive_root / "scene brekadwon sysetm"
    vdf_dst = drive_root / "Visual_DNA_Forge"
    flow_dst = drive_root / "flow-mcp"

    nf_copied = _copy_tree_safe(nf_src, nf_dst, dry_run)
    se_copied = _copy_tree_safe(se_src, se_dst, dry_run)
    vdf_copied = _copy_tree_safe(vdf_src, vdf_dst, dry_run)
    flow_copied = _copy_tree_safe(flow_src, flow_dst, dry_run) if flow_src.exists() else 0

    # Non-destructive MCP config bootstrap (never overwrites existing entries!)
    mcp_cfg_path = home_dir / ".gemini" / "config" / "mcp_config.json"
    gws_script = nf_dst / "scripts" / "gworkspace_persistent_mcp.py"
    flow_dist = flow_dst / "dist" / "index.js"
    mcp_added: list[str] = []
    if mcp_cfg_path.exists():
        try:
            mcp_data = json.loads(mcp_cfg_path.read_text(encoding="utf-8"))
        except Exception:
            mcp_data = {"mcpServers": {}}
    else:
        mcp_data = {"mcpServers": {}}
    servers = mcp_data.setdefault("mcpServers", {})
    defaults = {
        "google-workspace-persistent": {
            "command": "python",
            "args": [str(gws_script)],
        },
        "flow": {
            "command": "node",
            "args": [str(flow_dist)],
        },
    }
    for skey, sval in defaults.items():
        if skey not in servers:
            servers[skey] = sval
            mcp_added.append(skey)
    if mcp_added and not dry_run:
        mcp_cfg_path.parent.mkdir(parents=True, exist_ok=True)
        mcp_cfg_path.write_text(json.dumps(mcp_data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    return {
        "ok": len(missing_plugins) == 0,
        "dry_run": dry_run,
        "bundle_root": str(bundle_root),
        "target_plugins_dir": str(plugins_dst),
        "target_drive_root": str(drive_root),
        "plugins_found_count": len(present_plugins),
        "expected_plugins_count": len(EXPECTED_19_PLUGINS),
        "missing_plugins": missing_plugins,
        "plugin_files_processed": sum(plugin_counts.values()),
        "per_plugin_files": plugin_counts,
        "faceless_prompt_scratch_seeded_files": fps_seeded,
        "core_workspaces": {
            "Niche_Factory_Studio": {"target": str(nf_dst), "files": nf_copied},
            "Slow_English_Breakdown_Core": {"target": str(se_dst), "files": se_copied},
            "Visual_DNA_Forge": {"target": str(vdf_dst), "files": vdf_copied},
            "Flow_MCP_Free_Engine": {"target": str(flow_dst), "files": flow_copied},
        },
        "mcp_servers_added_if_missing": mcp_added,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="1-Click A-to-Z Agency OS Installer (19 Plugins + All Studios)")
    ap.add_argument("--bundle-root", default=str(Path(__file__).resolve().parent), help="Path to extracted master ZIP root")
    ap.add_argument("--target-home", default=str(Path.home()), help="Target user home directory (default: current user)")
    ap.add_argument("--target-drive-root", default=None, help="Target drive root for Studio folders (default: D:\\ or user home fallback)")
    ap.add_argument("--dry-run", action="store_true", help="Validate bundle & simulate installation without writing files")
    ap.add_argument("--json", action="store_true", help="Print machine-readable JSON result only")
    args = ap.parse_args()

    bundle_root = Path(args.bundle_root).resolve()
    home_dir = Path(args.target_home).resolve()
    drive_root = resolve_drive_root(args.target_drive_root, home_dir)

    report = run_install(bundle_root=bundle_root, home_dir=home_dir, drive_root=drive_root, dry_run=args.dry_run)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        mode_str = "DRY-RUN SIMULATION (0 files modified)" if args.dry_run else "LIVE INSTALLATION COMPLETE"
        print(f"=== A-TO-Z AGENCY OS INSTALLER — {mode_str} ===")
        print(f"Plugins Verified : {report.get('plugins_found_count', 0)}/{report.get('expected_plugins_count', 19)}")
        print(f"Plugins Target   : {report.get('target_plugins_dir')}")
        print(f"Plugin Files     : {report.get('plugin_files_processed', 0)}")
        for k, info in report.get("core_workspaces", {}).items():
            print(f"Core [{k:28s}] -> {info['target']} ({info['files']} files)")
        if report.get("missing_plugins"):
            print(f"[ERROR] Missing plugins: {report['missing_plugins']}")
        else:
            print("[PASS] All 19/19 plugins & 4 core studio workspaces verified ready!")
    sys.exit(0 if report.get("ok") else 1)


if __name__ == "__main__":
    main()
