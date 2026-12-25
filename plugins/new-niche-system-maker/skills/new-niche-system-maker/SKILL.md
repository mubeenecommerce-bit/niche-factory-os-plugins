---
name: new-niche-system-maker
description: Autonomous Niche Factory Architect (v3.0) for Google Flow 3.1 (Lower-Priority) & G-Labs / Veo Studio. Accepts ONE input (YouTube channel link, reference video, or screenshots), replicates and verifies the first 2 minutes (20-40 frames) side-by-side via Google Flow, waits for explicit DONE/VERIFIED approval, and only then outputs 01_act_ideas.txt, 02_scene_breakdown_maker.txt (30-40 pages), 03_prompting_engine.txt (10-15 pages), 3-in-1 .docx backup, and updates AGENCY_MASTER_DB.xlsx.
---

# NEW NICHE SYSTEM MAKER (v3.0 — 2-Minute Perfection Gate + Excel DB)

> **SYNC RULE (TRIPLE-CHECK AUTO-UPDATE + CLOUD PILLAR):** Before starting ANY task, run `python D:\Niche_Factory_Studio\scripts\auto_sync.py --verify-and-pull` (checks version + SHA-256 of EVERY plugin/core/script file + auto-repairs any outdated/tampered file and prints the Roman Urdu verification badge). Whenever the user says *"Main Excel database check karo aur khud ko update kar lo"*, open `D:\Niche_Factory_Studio\database\AGENCY_MASTER_DB.xlsx` (or live `AGENCY_MASTER_PILLAR_SHEET`), apply newer global rules safely, update sync status, and report changes in Roman Urdu.

## 3 SPECIALIST AGENTS (READ THE ACTIVE PHASE'S AGENT FIRST — NO `/swarm`)
- **Phase 0 (`01_act_ideas.txt`):** `agents/agent_01_act_ideas.md` (Anti-Repetition DB check + 7-Day Outliers + Top 2 Picks)
- **Phase 1 (`02_scene_breakdown_maker.txt`):** `agents/agent_02_scene_breakdown.md` (Proper-Noun Stripper + 50–70+ Assets + Chunked 40-scene batches)
- **Phase 2 (`03_prompting_engine.txt`):** `agents/agent_03_prompting.md` (Fixed Dual-Purpose JSON Body + Adaptive Niche Visual Brain)

## SINGLE SOURCE OF TRUTH (CLOUD-FIRST PILLAR + LOCAL MIRROR)
- **Live Master Google Sheet (5 Tabs, 100-Channel Scale):** `<PRIVATE_GOOGLE_DOC_OR_SHEET_URL>` (`AGENCY_MASTER_PILLAR_SHEET`)
- **Drive Root Folder:** `00_FACELESS_AGENCY_MASTER` (`<PRIVATE_GOOGLE_DRIVE_FOLDER_URL>`, shared Editor with `<TEAM_EMAIL>`)
- **System Backup Mirror:** `System_Backup_Mirror` (`<PRIVATE_GOOGLE_DRIVE_FOLDER_URL>`) — auto-synced via `python D:\Niche_Factory_Studio\scripts\sync_cloud_backup.py --push` (and restorable with `--pull`) after EVERY change to `SKILL.md`, rules, scripts, or niche files!
- **Channels Docs Folder:** `Channels_Docs` (`<PRIVATE_GOOGLE_DRIVE_FOLDER_URL>`)
- **Legacy Existing Channels Master Doc (EDIT IN-PLACE — DO NOT FORK!):** `<PRIVATE_GOOGLE_DOC_OR_SHEET_URL>` (`new faceless chanells` — contains existing full-depth tabs for `the opening`, `Born in Lore`, `Forgotten Fleet`, `OfficialBeyondTheBlue`, `FatallyCurious`, `depth thoery`). Backup first (`_backup_original/`), **cleanly rewrite/integrate battle-tested fixes directly into the right sections IN-PLACE** (zero messy append-only blobs, zero contradictions!), and preserve fixed full-depth targets (**Scene Breakdown: 30–40p · Prompting: 10–15p · `new_word_count >= original_word_count`**)!
- **Multi-Tab Template Doc:** `<PRIVATE_GOOGLE_DOC_OR_SHEET_URL>` (`01_Act_Ideas`, `02_Scene_Breakdown`, `03_Prompting_Engine`, `04_Work_Log_Updates`) — for **BRAND-NEW** channels only!
- **Cloud Config JSON:** `D:\Niche_Factory_Studio\config\master_pillar_config.json`
- **Studio Root (Local Mirror):** `D:\Niche_Factory_Studio\` *(fallback: `%USERPROFILE%\Niche_Factory_Studio\` on PCs without `D:\`)*
- **Workflow Guide:** `WORKFLOW_ARCHITECT.md`
- **Local Excel Mirror:** `database\AGENCY_MASTER_DB.xlsx`
- **Direct Sheet-to-Doc Edit Engine:** For any future edit on an existing channel, read `Master Doc Link` from `02_Channels_Master` in `AGENCY_MASTER_PILLAR_SHEET`, edit the exact Google Doc tab, log it in `04_Work_Log_Updates`, update `02_Channels_Master` (+ `04_Global_Changelog` if global), and mirror locally.
- **Mandatory Pre-Flight References (read ONLY active phase files):**
  1. `references/MASTER_PROMPTING_BIBLE.md` (Dual-Purpose JSON Schema + 6 Non-Negotiable Rules)
  2. `references/glabs_veo_rules.md` (Inherited exact G-Labs 30-char head & `@tag` collision rules)

## STRICT 6-STEP PIPELINE (ZERO SKIP)

### Step 1 — Intake & First 2-Minute Forensics
- Accept **YouTube channel link**, **local reference video**, or **screenshots**.
- Extract first `0:00–2:00` transcript (using local captions / `yt-dlp` / `faster-whisper` if installed; otherwise ask user for transcript/video file).
- Run:
  `python D:\Niche_Factory_Studio\scripts\extract_2min_forensics.py --video "<path>" --out "D:\Niche_Factory_Studio\niches\<slug>\test_2min\competitor_frames" --pace <3|6>`
  (`3` = fast-cut 40 frames; `6` = 20 frames).
- Document Hook Formula (`0:00–0:30`), Pacing, Visual Engines, Color Palette, Lighting Profile, and Audio/SFX rhythm. Choose a clean brandable **Channel Name** and **`<channel_slug>`**.

### Step 2 — 2-Minute Mini-System Build
- Build `assets_2min.txt` with exact **G-Labs 30-char head** (`<tag>: <dots> `, `dots = 28 - len(tag)`) and **Silent Anti-IP coded tags** (`@chr001`, `@loc001`, `@prp001`). ZERO real/celebrity/trademark names anywhere!
- Build 20–40 scene breakdown + standalone **Dual-Purpose JSON** prompts (`prompts_2min.json`) following `references/00_MASTER_PROMPTING_BIBLE_vNext.md`.
- Validate cleanly:
  `python D:\Niche_Factory_Studio\scripts\validate_niche_pack.py --prompts "...\prompts_2min.json" --assets "...\assets_2min.txt"`
  Fix every error before Step 3.

### Step 3 — Autonomous Generation on Google Flow (With Resume Checkpoint!)
- Delegate to the `browser` subagent to open the user's pre-configured Google Flow browser session (NEVER ask for or store passwords; pause for manual login if needed).
- Maintain **`test_2min/progress.json`** (`{"total_frames": N, "completed": ["01.png", ...], "failed": [], "last_frame": "01.png"}`). **Always check `progress.json` first and resume from the exact next missing frame** — never restart from Frame 1!
- Generate Master Reference Sheets (`@chr001`, `@loc001`, `@prp001`) first, then all **20–40 test frames** saved to `niches\<slug>\test_2min\our_frames\`.
- **Self-Correction Loop:** If any frame shows white-wash, 4-grid/2x2 leak, UI bars, deformed anatomy, or style mismatch vs `competitor_frames\`, patch the JSON and regenerate that frame until clean.

### Step 4 — Side-by-Side Screenshot Verification Gate (HARD STOP)
- Run:
  `python D:\Niche_Factory_Studio\scripts\make_side_by_side.py --comp "...\competitor_frames" --ours "...\our_frames" --out "...\comparison" --title "<Channel Name> — 2-Min Verification"`
- Show the contact-sheet PNGs (and link `verification_report.html`) to the user in Roman Urdu.
- **STOP and WAIT** for explicit **"DONE"** or **"VERIFIED"** before proceeding to Step 5.

### Step 5 — Final 3-File Production Folder (ONLY After DONE/VERIFIED)
Create `D:\Niche_Factory_Studio\niches\<slug>\`:
1. `01_act_ideas.txt` *(3–5 Pages)* — Competitor links, `[MY_CHANNEL_LINK: TBD]`, 7-Day Outlier vs Evergreen audit, 5 Weekly Viral Topics template with Top 2 Priority Picks + Phase 1 Intake block.
2. `02_scene_breakdown_maker.txt` *(30–40 Pages Deep Blueprint)* — G-Labs/Veo Studio rules, 30-char head math, pasted competitor transcript & Hook forensics, **Step 1: Narration-First Fast-Cut Engine (3–4s cuts, 300–500+ lines for 20–30 min)**, **Step 2: 50–70+ Pre-Locked Anti-IP Asset Index** (`@chr001`+, `@loc001`+, `@prp001`+), **Step 3: 7-Column Scene Breakdown Table** (`HERO-VID` / `STILL`, Silent Physical Acting, End-Frame Handoff, Audio/SFX), Director Trigger Matrix, and Silent QA Audit.
3. `03_prompting_engine.txt` *(10–15 Pages Battle-Tested JSON Engine)* — Verified Dual-Purpose JSON Schema, Flow 3.1 Anti-Whitewash/Anti-Tear rules, Anti-UI/4-Grid negative lock, Silent Anti-IP Sanitizer, 5 Golden Worked JSON Examples (from verified Step 3 frames), Troubleshooting Table, and 15-Point QA Audit.
- Run `python D:\Niche_Factory_Studio\scripts\validate_niche_pack.py --dir "D:\Niche_Factory_Studio\niches\<slug>"` until 0 errors.

### Step 6 — Cloud-First Multi-Tab Google Doc + Live Sheet Update (+ Local Mirror)
- Run local mirror export:
  `python D:\Niche_Factory_Studio\scripts\export_niche_pack.py --slug "<slug>" --name "<Channel Name>" --style "<Visual Style>" --competitor "<Competitor URL>" --status "Active"`
- Clone `TEMPLATE - [Channel Name]` (`<PRIVATE_DRIVE_ID>`) into `Channels_Docs` (`<PRIVATE_DRIVE_ID>`) as `[CH_ID] - [Channel Name]`, fill Tabs `01_Act_Ideas`, `02_Scene_Breakdown`, `03_Prompting_Engine`, and log creation in `04_Work_Log_Updates`.
- Update live `AGENCY_MASTER_PILLAR_SHEET` (`<PRIVATE_DRIVE_ID>`) tabs `02_Channels_Master` (with live Doc URL, `Flow 3.1 Verified = YES`) & `03_Production_Work_Tracker` (and `04_Global_Changelog` if a new global rule was added).
- Deliver a concise Roman Urdu summary with live URLs, local paths, and verified frame count.
