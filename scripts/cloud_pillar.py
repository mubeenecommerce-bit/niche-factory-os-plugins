"""Cloud-First Helper: Sync/Read AGENCY_MASTER_PILLAR_SHEET & Clone Multi-Tab Channel Google Doc."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

CONFIG_PATH = Path(r"D:\Niche_Factory_Studio\config\master_pillar_config.json")


def load_config() -> dict:
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8-sig"))


def _run_cli(args: list[str]) -> str:
    proc = subprocess.run(args, capture_output=True, text=True, shell=False, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"CLI failed ({' '.join(args)}):\n{proc.stderr or proc.stdout}")
    return proc.stdout.strip()


def status_summary() -> dict:
    cfg = load_config()
    return {
        "master_sheet_url": cfg["master_google_sheet"]["url"],
        "master_sheet_id": cfg["master_google_sheet"]["spreadsheet_id"],
        "drive_root_url": cfg["google_drive"]["root_folder_url"],
        "channels_docs_url": cfg["google_drive"]["channels_docs_folder_url"],
        "template_doc_url": cfg["google_drive"]["template_channel_doc_url"],
        "flow_url": cfg["google_flow"]["url"],
        "flow_account": cfg["google_flow"]["verified_signed_in_account"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Cloud Pillar Helper for Niche Factory Studio v3.0")
    parser.add_argument("--status", action="store_true", help="Print verified Cloud Pillar URLs")
    parser.add_argument("--list-channels", action="store_true", help="Read live rows from AGENCY_MASTER_PILLAR_SHEET")
    args = parser.parse_args()

    cfg = load_config()
    if args.list_channels:
        sid = cfg["master_google_sheet"]["spreadsheet_id"]
        print(_run_cli(["gsheets", "readonly", "read", sid, "'02_Channels_Master'!A1:L100"]))
        return

    print(json.dumps(status_summary(), indent=2))


if __name__ == "__main__":
    main()
