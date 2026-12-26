"""Build <Channel_Name>_MASTER_BACKUP.docx (3-in-1 Google Docs backup) and update AGENCY_MASTER_DB.xlsx."""

from __future__ import annotations

import argparse
import datetime
import re
import sys
from pathlib import Path

from docx import Document
from docx.shared import Pt, RGBColor
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

DB_PATH = Path(r"D:\Niche_Factory_Studio\database\AGENCY_MASTER_DB.xlsx")
NICHES_ROOT = Path(r"D:\Niche_Factory_Studio\niches")

THIN_BORDER = Border(
    left=Side(style="thin", color="CBD5E1"),
    right=Side(style="thin", color="CBD5E1"),
    top=Side(style="thin", color="CBD5E1"),
    bottom=Side(style="thin", color="CBD5E1"),
)


def _safe_filename(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9_]+", "_", name.strip()).strip("_") or "Channel"


def build_master_docx(niche_dir: Path, channel_name: str) -> Path:
    doc = Document()
    title = doc.add_heading(f"{channel_name} — Master Production System (v3.0)", level=0)
    for run in title.runs:
        run.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    p = doc.add_paragraph(
        f"Generated: {datetime.date.today().isoformat()}  |  Target: Google Flow 3.1 Lower-Priority  |  Zero-API / G-Labs Compatible"
    )
    p.runs[0].font.size = Pt(10)

    sections = [
        ("FILE 1: ACT IDEAS (01_act_ideas.txt)", niche_dir / "01_act_ideas.txt"),
        ("FILE 2: SCENE BREAKDOWN MAKER (02_scene_breakdown_maker.txt)", niche_dir / "02_scene_breakdown_maker.txt"),
        ("FILE 3: PROMPTING ENGINE (03_prompting_engine.txt)", niche_dir / "03_prompting_engine.txt"),
    ]
    for heading, fpath in sections:
        doc.add_page_break()
        doc.add_heading(heading, level=1)
        if not fpath.exists():
            doc.add_paragraph(f"[MISSING FILE: {fpath.name}]")
            continue
        content = fpath.read_text(encoding="utf-8-sig")
        for line in content.splitlines():
            para = doc.add_paragraph(line)
            para.paragraph_format.space_after = Pt(2)
            for run in para.runs:
                run.font.name = "Consolas"
                run.font.size = Pt(8.5)

    out_path = niche_dir / f"{_safe_filename(channel_name)}_MASTER_BACKUP.docx"
    doc.save(out_path)
    return out_path


def upsert_channel_row(
    db_path: Path,
    channel_name: str,
    visual_style: str,
    competitor_link: str,
    my_channel_link: str,
    doc_link: str,
    local_folder: str,
    version: str,
    status: str,
) -> str:
    wb = load_workbook(db_path)
    ws = wb["Channels_Registry"]
    today = datetime.date.today().isoformat()

    target_row = None
    max_num = 0
    for r in range(2, ws.max_row + 1):
        cid = str(ws.cell(r, 1).value or "").strip()
        cname = str(ws.cell(r, 2).value or "").strip()
        m = re.search(r"(\d+)", cid)
        if m:
            max_num = max(max_num, int(m.group(1)))
        if cname.lower() == channel_name.lower():
            target_row = r
            break

    if target_row is None:
        target_row = ws.max_row + 1
        channel_id = f"CH_{max_num + 1:03d}"
    else:
        channel_id = str(ws.cell(target_row, 1).value or f"CH_{max_num + 1:03d}")

    values = [
        channel_id,
        channel_name,
        visual_style,
        competitor_link,
        my_channel_link,
        doc_link,
        local_folder,
        version,
        status,
        today,
    ]
    fill = PatternFill("solid", fgColor="F8FAFC" if target_row % 2 == 0 else "FFFFFF")
    ws.row_dimensions[target_row].height = 24
    for c_idx, val in enumerate(values, start=1):
        cell = ws.cell(target_row, c_idx, val)
        cell.border = THIN_BORDER
        cell.fill = fill
        cell.font = Font(name="Segoe UI", size=10, color="0F172A")
        cell.alignment = Alignment(
            horizontal="center" if c_idx in (1, 8, 9, 10) else "left",
            vertical="center",
            wrap_text=c_idx in (3, 7),
        )
        if c_idx in (4, 5, 6) and str(val).startswith(("http://", "https://")):
            cell.hyperlink = str(val)
            cell.font = Font(name="Segoe UI", size=10, color="1D4ED8", underline="single")
        if c_idx == 9:
            low = str(val).lower()
            if low == "active":
                cell.fill = PatternFill("solid", fgColor="DCFCE7")
                cell.font = Font(name="Segoe UI", size=10, bold=True, color="166534")
            elif low == "testing 2-min":
                cell.fill = PatternFill("solid", fgColor="FEF9C3")
                cell.font = Font(name="Segoe UI", size=10, bold=True, color="854D0E")
            else:
                cell.fill = PatternFill("solid", fgColor="FEE2E2")
                cell.font = Font(name="Segoe UI", size=10, bold=True, color="991B1B")

    ws.auto_filter.ref = f"A1:J{ws.max_row}"
    wb.save(db_path)
    return channel_id


def main() -> None:
    parser = argparse.ArgumentParser(description="Build 3-in-1 .docx backup and register channel in AGENCY_MASTER_DB.xlsx")
    parser.add_argument("--slug", required=True)
    parser.add_argument("--name", required=True)
    parser.add_argument("--style", required=True)
    parser.add_argument("--competitor", default="TBD")
    parser.add_argument("--my-channel", default="TBD")
    parser.add_argument("--doc-link", default="TBD")
    parser.add_argument("--version", default="v3.0")
    parser.add_argument("--status", default="Active")
    parser.add_argument("--db", default=str(DB_PATH))
    args = parser.parse_args()

    niche_dir = NICHES_ROOT / args.slug
    if not niche_dir.exists():
        print(f"ERROR: Niche folder not found: {niche_dir}", file=sys.stderr)
        sys.exit(1)

    docx_path = build_master_docx(niche_dir, args.name)
    cid = upsert_channel_row(
        Path(args.db),
        args.name,
        args.style,
        args.competitor,
        args.my_channel,
        args.doc_link,
        str(niche_dir),
        args.version,
        args.status,
    )
    print(f"OK: Backup={docx_path} | Registered={cid} ({args.name}) in {args.db}")
    # Auto-link bridge: automatically update & register channel inside Faceless Scene Breakdown Maker!
    bridge = Path(r"D:\Niche_Factory_Studio\scripts\sync_to_faceless_maker.py")
    if bridge.is_file():
        import subprocess
        res = subprocess.run([sys.executable, str(bridge), "--channel", args.slug], capture_output=True, text=True)
        print(f"AUTO-LINK FSBM (rc={res.returncode}): synced {args.slug} -> Faceless Scene Breakdown Maker")


if __name__ == "__main__":
    main()
