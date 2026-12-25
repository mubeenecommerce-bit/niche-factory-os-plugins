"""Create or upgrade D:\\Niche_Factory_Studio\\database\\AGENCY_MASTER_DB.xlsx (4 clean tabs)."""

from __future__ import annotations

import datetime
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

DB_PATH = Path(r"D:\Niche_Factory_Studio\database\AGENCY_MASTER_DB.xlsx")
TODAY = datetime.date.today().isoformat()

FONT_FAMILY = "Segoe UI"
NAVY = "1E293B"
NAVY_LIGHT = "334155"
SLATE_BG = "F8FAFC"
WHITE = "FFFFFF"
BORDER_COLOR = "CBD5E1"
CARD_BG = "F1F5F9"
ACCENT = "0F766E"
GREEN_BG = "DCFCE7"
GREEN_FG = "166534"
YELLOW_BG = "FEF9C3"
YELLOW_FG = "854D0E"
RED_BG = "FEE2E2"
RED_FG = "991B1B"
LINK_BLUE = "1D4ED8"

thin_side = Side(style="thin", color=BORDER_COLOR)
med_navy = Side(style="medium", color=NAVY)
DATA_BORDER = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)
HEADER_BORDER = Border(left=thin_side, right=thin_side, top=med_navy, bottom=med_navy)

HEADER_FILL = PatternFill("solid", fgColor=NAVY)
ALT_FILL = PatternFill("solid", fgColor=SLATE_BG)
WHITE_FILL = PatternFill("solid", fgColor=WHITE)
CARD_FILL = PatternFill("solid", fgColor=CARD_BG)
BANNER_FILL = PatternFill("solid", fgColor=NAVY)
ACCENT_FILL = PatternFill("solid", fgColor=ACCENT)

BASELINE_RULES = [
    (
        "RULE_001",
        "v3.0",
        TODAY,
        "All Plugins",
        "Flow 3.1 Lower-Priority Anti-Whitewash & Anti-Tear Shield",
        "Lock matte midtones, 60-75% controlled shadow balance, warm muted cream/slate highlights, zero pure-white bounce/bloom/lens flare. Restrict clips to ONE simple physics-safe motion + HERO-VID (20-30%) / STILL (70-80%) split.",
    ),
    (
        "RULE_002",
        "v3.0",
        TODAY,
        "All Plugins",
        "Silent Anti-IP & Anti-Celebrity Anonymizer (Policy-Safe)",
        "Strip 100% of real celebrity, trademark, game, movie, and brand names from tags, DNA, prompts, AND negative_prompt. Use neutral coded tags (@chr001, @loc001, @prp001) + pure physical/outfit visual DNA.",
    ),
    (
        "RULE_003",
        "v3.0",
        TODAY,
        "Scene Breakdown Maker",
        "Fast-Cut 3-4s Market Pacing & Narration-First Engine",
        "Generate complete standalone Narration Lines FIRST sized for 20-30 min runtime (300-500+ lines at 3-4s cuts per scene), BEFORE building Asset Index or Scene Breakdown table.",
    ),
    (
        "RULE_004",
        "v3.0",
        TODAY,
        "Scene Breakdown Maker",
        "50-70+ Pre-Locked Asset Consistency Index (30-Char Head)",
        "Build World + Locations (20-25+) + Props (15-25+) + Characters/Variants (15-20+) = minimum 50-70 assets with exact G-Labs 30-char heads (dots = 28 - len(tag)) before Scene Breakdown starts.",
    ),
    (
        "RULE_005",
        "v3.0",
        TODAY,
        "Prompting Bible",
        "Dual-Purpose JSON Schema + End-Frame Handoff + Anti-UI/4-Grid",
        "Use standalone Dual-Purpose JSON with visual_style FIRST, End-Frame Handoff for continuous clips (Mark AI Guy style), dialogue=false / lip_sync=false, ZERO narration bleed in visual_prompt, and 'no UI elements, no 4-grid, no 2x2 grid' at start of negative_prompt.",
    ),
    (
        "RULE_006",
        "v3.0",
        TODAY,
        "new-niche-system-maker",
        "Mandatory 2-Minute Flow Verification Gate (20-40 Frames)",
        "Before writing final 01_act_ideas.txt, 02_scene_breakdown_maker.txt, or 03_prompting_engine.txt, generate the first 2 minutes (20-40 frames) on Google Flow, build Left-vs-Right side-by-side screenshots, and WAIT for explicit user DONE/VERIFIED approval.",
    ),
]

BASELINE_PLUGINS = [
    (
        "new-niche-system-maker",
        r"C:\Users\user\.gemini\config\plugins\new-niche-system-maker\skills\new-niche-system-maker\SKILL.md",
        "v3.0",
        TODAY,
        "Up to Date",
    ),
    (
        "00_MASTER_PROMPTING_BIBLE_vNext",
        r"D:\Niche_Factory_Studio\00_MASTER_PROMPTING_BIBLE_vNext.md",
        "v3.0",
        TODAY,
        "Up to Date",
    ),
    (
        "faceless-agency-os",
        r"C:\Users\user\.gemini\config\plugins\faceless-agency-studio\skills\faceless-agency-os\SKILL.md",
        "v3.0",
        TODAY,
        "Update Pending",
    ),
    (
        "scene-breakdown",
        r"C:\Users\user\.gemini\config\plugins\scene-breakdown-studio\skills\scene-breakdown\SKILL.md",
        "v1.0",
        TODAY,
        "Update Pending",
    ),
    (
        "prompting-maker-os",
        r"C:\Users\user\.gemini\config\plugins\prompting-maker-system\skills\prompting-maker-os\SKILL.md",
        "v4.0",
        TODAY,
        "Update Pending",
    ),
]

LEGACY_REFERENCE_CHANNELS = [
    (
        "CH_001",
        "Born in Lore",
        "2D Flat Cutout (Chibi/Adult)",
        "https://www.youtube.com/@Borninlore",
        "TBD",
        "TBD",
        r"C:\Users\user\.gemini\config\plugins\faceless-agency-studio\channel_systems\born_in_lore",
        "v2.0",
        "Needs Upgrade",
        TODAY,
    ),
    (
        "CH_002",
        "The Opening",
        "Meditative Dark Cinema (35mm)",
        "https://www.youtube.com/@theopeningproject",
        "TBD",
        "TBD",
        r"C:\Users\user\.gemini\config\plugins\faceless-agency-studio\channel_systems\the_opening",
        "v2.0",
        "Needs Upgrade",
        TODAY,
    ),
    (
        "CH_003",
        "Beyond the Blue",
        "Dark-Mode Ocean Science + HUD",
        "https://www.youtube.com/@OfficialBeyondTheBlue",
        "TBD",
        "TBD",
        r"C:\Users\user\.gemini\config\plugins\faceless-agency-studio\channel_systems\beyond_the_blue",
        "v2.0",
        "Needs Upgrade",
        TODAY,
    ),
    (
        "CH_004",
        "Forgotten Fleet",
        "Photoreal Naval Documentary",
        "https://www.youtube.com/@ForgottenFleet1",
        "TBD",
        "TBD",
        r"C:\Users\user\.gemini\config\plugins\faceless-agency-studio\channel_systems\forgotten_fleet",
        "v2.0",
        "Needs Upgrade",
        TODAY,
    ),
    (
        "CH_005",
        "Fatally Curious",
        "Fast-Cut Science + Ranking Boards",
        "https://www.youtube.com/@FatallyCurious",
        "TBD",
        "TBD",
        r"C:\Users\user\.gemini\config\plugins\faceless-agency-studio\channel_systems\fatally_curious",
        "v2.0",
        "Needs Upgrade",
        TODAY,
    ),
]


def _style_table_header(ws, headers: list[str], widths: list[int]) -> None:
    ws.row_dimensions[1].height = 28
    for idx, (title, width) in enumerate(zip(headers, widths), start=1):
        cell = ws.cell(row=1, column=idx, value=title)
        cell.font = Font(name=FONT_FAMILY, size=11, bold=True, color=WHITE)
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)
        cell.border = HEADER_BORDER
        ws.column_dimensions[get_column_letter(idx)].width = width
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}1"


def _apply_status_badge(cell, value: str) -> None:
    val = str(value).strip().lower()
    if val in ("active", "up to date"):
        cell.fill = PatternFill("solid", fgColor=GREEN_BG)
        cell.font = Font(name=FONT_FAMILY, size=10, bold=True, color=GREEN_FG)
    elif val in ("testing 2-min", "in progress"):
        cell.fill = PatternFill("solid", fgColor=YELLOW_BG)
        cell.font = Font(name=FONT_FAMILY, size=10, bold=True, color=YELLOW_FG)
    elif val in ("needs upgrade", "update pending"):
        cell.fill = PatternFill("solid", fgColor=RED_BG)
        cell.font = Font(name=FONT_FAMILY, size=10, bold=True, color=RED_FG)
    cell.alignment = Alignment(horizontal="center", vertical="center")


def _write_hyperlink_if_url(cell, value: str) -> None:
    s = str(value or "").strip()
    cell.value = s
    if s.startswith("http://") or s.startswith("https://"):
        cell.hyperlink = s
        cell.font = Font(name=FONT_FAMILY, size=10, color=LINK_BLUE, underline="single")
    else:
        cell.font = Font(name=FONT_FAMILY, size=10, color="334155")


def build_dashboard(ws) -> None:
    ws.views.sheetView[0].showGridLines = False
    ws.column_dimensions["A"].width = 4
    ws.column_dimensions["B"].width = 30
    ws.column_dimensions["C"].width = 24
    ws.column_dimensions["D"].width = 4
    ws.column_dimensions["E"].width = 30
    ws.column_dimensions["F"].width = 24
    ws.column_dimensions["G"].width = 4

    ws.merge_cells("B2:F2")
    banner = ws["B2"]
    banner.value = "FACELESS AGENCY MASTER DATABASE  ·  v3.0"
    banner.font = Font(name=FONT_FAMILY, size=18, bold=True, color=WHITE)
    banner.fill = BANNER_FILL
    banner.alignment = Alignment(horizontal="left", vertical="center", indent=2)
    ws.row_dimensions[2].height = 46

    ws.merge_cells("B3:F3")
    sub = ws["B3"]
    sub.value = "Single Source of Truth  |  Zero GitHub  |  Zero External APIs  |  Google Flow 3.1 Lower-Priority OS"
    sub.font = Font(name=FONT_FAMILY, size=10, italic=True, color=WHITE)
    sub.fill = ACCENT_FILL
    sub.alignment = Alignment(horizontal="left", vertical="center", indent=2)
    ws.row_dimensions[3].height = 24

    cards = [
        (5, "B", "C", "TOTAL CHANNELS BUILT", "=COUNTA(Channels_Registry!A2:A500)"),
        (5, "E", "F", "ACTIVE CHANNELS (v3.0 READY)", '=COUNTIF(Channels_Registry!I2:I500,"Active")'),
        (8, "B", "C", "IN 2-MIN FLOW TESTING", '=COUNTIF(Channels_Registry!I2:I500,"Testing 2-Min")'),
        (8, "E", "F", "LEGACY CHANNELS TO UPGRADE", '=COUNTIF(Channels_Registry!I2:I500,"Needs Upgrade")'),
        (11, "B", "C", "LATEST GLOBAL SYSTEM VERSION", "=INDEX(Global_Rules_Changelog!B2:B500,COUNTA(Global_Rules_Changelog!B2:B500))"),
        (11, "E", "F", "LAST UPDATED DATE", "=INDEX(Global_Rules_Changelog!C2:C500,COUNTA(Global_Rules_Changelog!C2:C500))"),
    ]
    for row, c1, c2, label, formula in cards:
        ws.merge_cells(f"{c1}{row}:{c2}{row}")
        ws.merge_cells(f"{c1}{row+1}:{c2}{row+1}")
        lbl = ws[f"{c1}{row}"]
        lbl.value = label
        lbl.font = Font(name=FONT_FAMILY, size=9, bold=True, color="475569")
        lbl.fill = CARD_FILL
        lbl.alignment = Alignment(horizontal="center", vertical="center")
        val = ws[f"{c1}{row+1}"]
        val.value = formula
        val.font = Font(name=FONT_FAMILY, size=20, bold=True, color=NAVY)
        val.fill = WHITE_FILL
        val.alignment = Alignment(horizontal="center", vertical="center")
        for r in (row, row + 1):
            for col in (c1, c2):
                ws[f"{col}{r}"].border = DATA_BORDER
        ws.row_dimensions[row].height = 20
        ws.row_dimensions[row + 1].height = 38
        ws.row_dimensions[row + 2].height = 10

    ws.merge_cells("B14:F14")
    sec = ws["B14"]
    sec.value = "HOW TO SYNC ANY PLUGIN (ZERO GITHUB PULL WORKFLOW)"
    sec.font = Font(name=FONT_FAMILY, size=11, bold=True, color=WHITE)
    sec.fill = PatternFill("solid", fgColor=NAVY_LIGHT)
    sec.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[14].height = 26

    notes = [
        "1. New Channel: Run new-niche-system-maker -> verify 20-40 Flow frames -> reply DONE -> export_niche_pack.py logs it in Tab 2.",
        "2. Weekly Upgrade: Log new Flow 3.1 or prompting fixes in Tab 3 (Global_Rules_Changelog) and bump Global_Version.",
        '3. Sync Any Plugin: Say "Main Excel database check karo aur khud ko update kar lo" (or run scripts/sync_check.py).',
        "4. Google Docs Backup: Upload <Channel_Name>_MASTER_BACKUP.docx to Google Drive and paste the link into Tab 2 Column F.",
    ]
    for i, text in enumerate(notes, start=15):
        ws.merge_cells(f"B{i}:F{i}")
        c = ws[f"B{i}"]
        c.value = text
        c.font = Font(name=FONT_FAMILY, size=10, color="1E293B")
        c.fill = ALT_FILL if i % 2 == 0 else WHITE_FILL
        c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)
        for col in ("B", "C", "D", "E", "F"):
            ws[f"{col}{i}"].border = DATA_BORDER
        ws.row_dimensions[i].height = 24


def create_or_init_db(db_path: Path = DB_PATH, force: bool = False) -> Path:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    if db_path.exists() and not force:
        return db_path

    wb = Workbook()
    ws_dash = wb.active
    ws_dash.title = "Dashboard"
    build_dashboard(ws_dash)

    # TAB 2: Channels_Registry
    ws_ch = wb.create_sheet("Channels_Registry")
    ch_headers = [
        "Channel_ID",
        "Channel_Name",
        "Niche_Visual_Style",
        "Competitor_Link",
        "My_Channel_Link",
        "Master_Google_Doc_Link",
        "Local_Folder_Path",
        "System_Version",
        "Status",
        "Last_Updated",
    ]
    ch_widths = [12, 24, 28, 36, 26, 36, 38, 15, 16, 15]
    _style_table_header(ws_ch, ch_headers, ch_widths)
    for r_idx, row in enumerate(LEGACY_REFERENCE_CHANNELS, start=2):
        fill = ALT_FILL if r_idx % 2 == 0 else WHITE_FILL
        ws_ch.row_dimensions[r_idx].height = 24
        for c_idx, val in enumerate(row, start=1):
            cell = ws_ch.cell(row=r_idx, column=c_idx, value=val)
            cell.border = DATA_BORDER
            cell.fill = fill
            cell.font = Font(name=FONT_FAMILY, size=10, color="0F172A")
            cell.alignment = Alignment(vertical="center", wrap_text=c_idx in (3, 7))
            if c_idx in (4, 5, 6):
                _write_hyperlink_if_url(cell, val)
            if c_idx == 9:
                _apply_status_badge(cell, val)
            if c_idx in (1, 8, 10):
                cell.alignment = Alignment(horizontal="center", vertical="center")
    dv_status = DataValidation(type="list", formula1='"Testing 2-Min,Active,Needs Upgrade"', allow_blank=True)
    ws_ch.add_data_validation(dv_status)
    dv_status.add("I2:I500")
    ws_ch.auto_filter.ref = f"A1:J{max(2, len(LEGACY_REFERENCE_CHANNELS) + 1)}"

    # TAB 3: Global_Rules_Changelog
    ws_rl = wb.create_sheet("Global_Rules_Changelog")
    rl_headers = [
        "Rule_ID",
        "Global_Version",
        "Date",
        "Target_Scope",
        "Improvement_Summary",
        "Exact_Patch_Instruction",
    ]
    rl_widths = [12, 15, 14, 24, 38, 68]
    _style_table_header(ws_rl, rl_headers, rl_widths)
    for r_idx, row in enumerate(BASELINE_RULES, start=2):
        fill = ALT_FILL if r_idx % 2 == 0 else WHITE_FILL
        ws_rl.row_dimensions[r_idx].height = 46
        for c_idx, val in enumerate(row, start=1):
            cell = ws_rl.cell(row=r_idx, column=c_idx, value=val)
            cell.border = DATA_BORDER
            cell.fill = fill
            cell.font = Font(name=FONT_FAMILY, size=10, bold=(c_idx in (1, 2)), color="0F172A")
            cell.alignment = Alignment(
                horizontal="center" if c_idx in (1, 2, 3) else "left",
                vertical="center",
                wrap_text=True,
            )
    ws_rl.auto_filter.ref = f"A1:F{max(2, len(BASELINE_RULES) + 1)}"

    # TAB 4: Plugin_Sync_Tracker
    ws_pl = wb.create_sheet("Plugin_Sync_Tracker")
    pl_headers = ["Plugin_Name", "Local_File_Path", "Installed_Version", "Last_Synced_Date", "Sync_Status"]
    pl_widths = [30, 62, 18, 17, 18]
    _style_table_header(ws_pl, pl_headers, pl_widths)
    for r_idx, row in enumerate(BASELINE_PLUGINS, start=2):
        fill = ALT_FILL if r_idx % 2 == 0 else WHITE_FILL
        ws_pl.row_dimensions[r_idx].height = 24
        for c_idx, val in enumerate(row, start=1):
            cell = ws_pl.cell(row=r_idx, column=c_idx, value=val)
            cell.border = DATA_BORDER
            cell.fill = fill
            cell.font = Font(name=FONT_FAMILY, size=10, bold=(c_idx == 1), color="0F172A")
            cell.alignment = Alignment(
                horizontal="center" if c_idx in (3, 4) else "left",
                vertical="center",
                wrap_text=(c_idx == 2),
            )
            if c_idx == 5:
                _apply_status_badge(cell, val)
    dv_sync = DataValidation(type="list", formula1='"Up to Date,Update Pending"', allow_blank=True)
    ws_pl.add_data_validation(dv_sync)
    dv_sync.add("E2:E200")
    ws_pl.auto_filter.ref = f"A1:E{max(2, len(BASELINE_PLUGINS) + 1)}"

    wb.save(db_path)
    return db_path


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Create/init AGENCY_MASTER_DB.xlsx")
    parser.add_argument("--path", default=str(DB_PATH))
    parser.add_argument("--force", action="store_true", help="Rebuild workbook from scratch")
    args = parser.parse_args()
    out = create_or_init_db(Path(args.path), force=args.force)
    print(f"OK: {out}")
