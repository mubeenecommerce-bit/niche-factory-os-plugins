"""Simple Zero-GitHub Pull-Sync Checker against AGENCY_MASTER_DB.xlsx."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from openpyxl import load_workbook

DB_PATH = Path(r"D:\Niche_Factory_Studio\database\AGENCY_MASTER_DB.xlsx")


def _ver_tuple(v: str) -> tuple[int, ...]:
    nums = [int(p) for p in str(v or "0").lower().lstrip("v").split(".") if p.isdigit()]
    return tuple(nums) if nums else (0,)


def check_sync(db_path: Path = DB_PATH, plugin_filter: str = "") -> dict:
    if not db_path.exists():
        raise FileNotFoundError(f"Master Excel DB not found: {db_path}")

    wb = load_workbook(db_path, data_only=True)
    ws_rules = wb["Global_Rules_Changelog"]
    ws_plugins = wb["Plugin_Sync_Tracker"]

    rules = []
    for r in range(2, ws_rules.max_row + 1):
        rid = ws_rules.cell(r, 1).value
        if not rid:
            continue
        rules.append(
            {
                "rule_id": str(rid),
                "version": str(ws_rules.cell(r, 2).value or ""),
                "date": str(ws_rules.cell(r, 3).value or ""),
                "scope": str(ws_rules.cell(r, 4).value or ""),
                "summary": str(ws_rules.cell(r, 5).value or ""),
                "patch": str(ws_rules.cell(r, 6).value or ""),
            }
        )

    latest_ver = max((r["version"] for r in rules), key=_ver_tuple, default="v0.0")
    plugins = []
    for r in range(2, ws_plugins.max_row + 1):
        name = ws_plugins.cell(r, 1).value
        if not name:
            continue
        if plugin_filter and plugin_filter.lower() not in str(name).lower():
            continue
        inst_ver = str(ws_plugins.cell(r, 3).value or "v0.0")
        status = str(ws_plugins.cell(r, 5).value or "")
        needs_update = (_ver_tuple(inst_ver) < _ver_tuple(latest_ver)) or (status.lower() == "update pending")
        pending_rules = [
            ru
            for ru in rules
            if _ver_tuple(ru["version"]) > _ver_tuple(inst_ver) or status.lower() == "update pending"
        ]
        plugins.append(
            {
                "plugin": str(name),
                "path": str(ws_plugins.cell(r, 2).value or ""),
                "installed_version": inst_ver,
                "latest_global_version": latest_ver,
                "sync_status": status,
                "needs_update": needs_update,
                "pending_rules_count": len(pending_rules) if needs_update else 0,
            }
        )

    return {
        "db_path": str(db_path),
        "latest_global_version": latest_ver,
        "total_rules": len(rules),
        "plugins": plugins,
        "rules": rules,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Check plugin sync status vs AGENCY_MASTER_DB.xlsx")
    parser.add_argument("--db", default=str(DB_PATH))
    parser.add_argument("--plugin", default="", help="Optional plugin name filter")
    args = parser.parse_args()
    try:
        print(json.dumps(check_sync(Path(args.db), args.plugin), indent=2))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
