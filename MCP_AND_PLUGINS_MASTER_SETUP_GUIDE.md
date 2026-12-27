# AGENCY OS — COMPLETE OWNER & TEAM/WORKER MCP, PLUGINS & AUTO-UPDATE MASTER SETUP GUIDE (v8.2)

> **Roman Urdu Quick-Start Tip:** Yeh aik hi complete master guide hai jisay follow kar ke koi bhi naya laptop (**Owner Master PC** ya **Team/Worker PC**) bina kisi confusion ke poora Agency Stack — **3-Tier Google Flow Engine (Paid PRO + Free Open-Source + Built-In Browser)**, **Email-Switch-Proof Google Workspace MCP**, **tamam 12 Agency Plugins + 6 Marketplace Plugins**, aur **1-Click Auto-Update** — 15 minute mein ready kar sakta hai!
>
> **SECURITY LOCK (ZERO SECRETS):** This guide contains **ZERO passwords, ZERO OAuth tokens, ZERO API keys, ZERO personal emails, and ZERO private Google Drive/Sheet IDs**. Never paste your local `client_secret.json`, `token.json`, `.env`, or API keys into chat or GitHub!

---

## Table of Contents
1. [Architecture Overview (Owner PC vs Team/Worker PC)](#1-architecture-overview-owner-pc-vs-teamworker-pc)
2. [Every Required MCP Server (Exact Install & Setup — Zero Secrets)](#2-every-required-mcp-server-exact-install--setup--zero-secrets)
3. [Required Local CLI Tools & Python Packages](#3-required-local-cli-tools--python-packages)
4. [Complete Installed Agency Plugins Checklist & Drive ZIP Drop Map](#4-complete-installed-agency-plugins-checklist--drive-zip-drop-map)
5. [Owner Auto-Push vs Worker Auto-Update Workflow](#5-owner-auto-push-vs-worker-auto-update-workflow)
6. [10-Second Post-Install Health Check & Quick Troubleshooting](#6-10-second-post-install-health-check--quick-troubleshooting)

---

## 1. Architecture Overview (Owner PC vs Team/Worker PC)

Our agency runs a unified **Hub-and-Spoke Production OS** where one Master Hub feeds all production studios and automatically stays in sync across laptops via the **3-Layer Sync Shield**.

```text
                       ┌───────────────────────────────────────────────┐
                       │    MASTER HUB: new-niche-system-maker v8.0    │
                       │  (10 Active v8.0 Channels + EDIT_BLUEPRINTs)  │
                       └───────────────────────┬───────────────────────┘
                                               │ sync_all_agency_plugins.py
                 ┌─────────────────────────────┼─────────────────────────────┐
                 ▼                             ▼                             ▼
┌────────────────────────────────┐ ┌───────────────────────────┐ ┌─────────────────────────────┐
│  STUDIO 1: Scene Breakdown     │ │  STUDIO 2: Prompting Sys  │ │  STUDIO 3: Video Editor     │
│  `faceless-agency-studio`      │ │  `faceless-prompt-studio` │ │  `video-editor-studio`      │
│  (Acts, Stories, 60+ Assets)   │ │  `prompting-maker-system` │ │  (Watch-Edit, HTML/SVG,     │
└────────────────────────────────┘ └───────────────────────────┘ │   FFmpeg Polish, -14 LUFS)  │
                 ▲                             ▲                 └─────────────────────────────┘
                 └─────────────────────────────┼─────────────────────────────┘
                                               │ visual_dna_bridge.py (AST_001..AST_005)
                       ┌───────────────────────┴───────────────────────┐
                       │     VISUAL DNA FORGE (`visual-dna-forge`)     │
                       │  Auto-Linked Styles -> visual_dna_index.json  │
                       └───────────────────────────────────────────────┘

  Companion Studios:
   • Slow English Studio      -> `scene-breakdown-studio` (isolated to `D:\scene brekadwon sysetm\`)
   • YT Growth Strategist     -> `yt-agency-intelligence` (local yt-dlp + FFmpeg + Whisper audits)
   • Progress & Copy Desks    -> `faceless-progress-reports`, `progress-report`, `progress-report-agency-faceless`

  3-Layer Sync Shield (`agency-3layer-sync` + `auto_sync.py` + `agency_sync.py`):
   • Layer 1: Local Staging + Strict Secret/Media Audit + SHA-256 Manifest
   • Layer 2: Public GitHub Hubs (`niche-factory-os-plugins` & `agency-tools`)
   • Layer 3: Google Drive (`01_SHARING_LATEST/` + `System_Backup_Mirror/`) + Master Sheet (`AGENCY_MASTER_PILLAR_SHEET`)
```

### Owner Master PC vs Team/Worker PC — What Is Different?

| Capability / Component | Owner Master PC | Team / Worker Laptop |
| :--- | :--- | :--- |
| **Core Folder Root** | `D:\Niche_Factory_Studio` + `D:\Agency_Tools` | `D:\Niche_Factory_Studio` (or `%USERPROFILE%\Niche_Factory_Studio` if no `D:\` drive) |
| **Plugins Folder** | `%USERPROFILE%\.gemini\config\plugins\` | `%USERPROFILE%\.gemini\config\plugins\` (identical!) |
| **GitHub Login (`gh`)** | **Required** (pushes sanitized updates to `origin/main`) | **Optional** (`--verify-and-pull` works with **ZERO GitHub login**; Drive Inbox fallback handles pushes!) |
| **Google Workspace MCP** | `google-workspace-persistent` signed into Owner's Main Google account | `google-workspace-persistent` (recommended) OR Antigravity Marketplace `gdrive`/`gsheets`/`gdocs` signed into Worker's shared Editor email |
| **Flow Engine** | Tier 1A Paid PRO (`flow-connector`) + Tier 1B Free (`flow-mcp`) + Tier 1C Built-In Browser | Tier 1B **100% Free Open-Source** (`flow-mcp`) + Tier 1C Built-In Browser (or Tier 1A if Worker also has Flow Connector PRO) |
| **Sync Direction** | Edits master specs -> `sync_all_agency_plugins.py` -> `--push` to GitHub + Drive + Master Sheet | Starts session -> `--verify-and-pull` / `--check-system` auto-downloads latest brain files in seconds |
| **Private Master Locks** | Keeps `config/master_pillar_config.json` & `config/owner_lock.json` locally (never pushed!) | Auto-fetches sanitized `agency_sync_config.json` from Drive `00_BOOTSTRAP_CONFIG` during `--onboarding` |

> **Roman Urdu Tip:** Worker PC ko GitHub account banane ya manual Sheet IDs copy karne ki zaroorat nahi! Sirf `TEAM_SETUP.bat` chalayein, Google Drive/Sheets sign-in karein, aur `--onboarding` / `--verify-and-pull` khud sab latest files le aayega.

---

## 2. Every Required MCP Server (Exact Install & Setup — Zero Secrets)

Our agency uses a **Triple-Flow Generation Ladder** at the top so image/video generation NEVER stalls, paired with an **Email-Switch-Proof Google Workspace MCP** so changing Antigravity login emails NEVER breaks Google Drive, Sheets, or Docs!

### 2.1 Flow Engine Tier 1A — Paid PRO (`flow-connector` / `flow-auto-mcp`)
Best for **high-speed unlimited batch production** (2K stills, 1080p videos, 8x faster async waves, no side-panel required on PRO).

1. **Install the global CLI & MCP server (requires Node.js 22+):**
   ```powershell
   npm install -g flow-connector-cli
   ```
   This installs both `flow-auto` (CLI) and `flow-auto-mcp` (MCP stdio server) onto your PATH.
2. **Install & connect the Chrome Extension:**
   - Install the **Flow Connector** extension in Google Chrome.
   - Open `https://flow.google.com` in Chrome and sign into your Google Flow account.
   - Keep the Chrome window **OPEN & VISIBLE** side-by-side (never minimized/hidden). *(On Free plan only, keep the Flow Connect side panel open; on PRO, no side panel is required.)*
3. **Verify live connection:**
   ```powershell
   flow-auto status --site flow
   flow-auto doctor --site flow
   ```
4. **Approved Speed Profiles (`run_flow_fast_parallel.py`):**

   | Profile | Best For | Exact Flags |
   | :--- | :--- | :--- |
   | **`steady`** | **50–300 scene full episodes (Recommended Production)** | `--batch 4 --wave-size 4 --speed 4 --delay 5-8 --image-delay 1-2` |
   | **`turbo`** | **10–30 image Visual DNA / calibration labs** | `--batch 6 --wave-size 6 --speed 5 --delay 3-6 --image-delay 1-2` |
   | **`safe`** | **Post-warning / cooldown recovery** | `--batch 2 --wave-size 2 --speed 2 --delay 12-18 --image-delay 3-5` |

   > **Async Wave Rule:** Never block 1 image at a time with `--wait` on PRO! Queue waves asynchronously with `run_flow_fast_parallel.py` and keep `prompt_sanitizer.py` active before every run.

---

### 2.2 Flow Engine Tier 1B — 100% Free Open-Source (`flow` / `GTAI-1/flow-mcp` at `D:\flow-mcp`)
Best for **Team/Worker PCs without a Paid PRO subscription**, AND for **continuity-critical shots** on any PC! **Zero browser extension, zero Pro paywall, 23 built-in MCP tools!**

1. **Clone & build into `D:\flow-mcp` (keep out of OneDrive-synced Desktop/Documents!):**
   ```powershell
   git clone https://github.com/GTAI-1/flow-mcp.git D:\flow-mcp
   cd D:\flow-mcp
   npm install
   npm run build
   ```
   Verify compiled entry point exists: `D:\flow-mcp\dist\index.js`.
2. **One-Time Dedicated Chrome Login (CDP Port `9333`):**
   - Double-click **`D:\flow-mcp\Flow Login.cmd`** (or run `npm run login` inside `D:\flow-mcp`).
   - This launches a **dedicated Chrome profile** at `%USERPROFILE%\.flow-mcp\chrome-profile` with `--remote-debugging-port=9333` pointing to `https://flow.google.com/?hl=en`.
   - Sign into your Google account manually in that Chrome window, open or create a Flow project, and **leave the window open and awake** while generating!
3. **Optional Visual Control Panel (`http://127.0.0.1:8787`):**
   - Double-click **`D:\flow-mcp\Flow Studio.cmd`** (or run `npm run studio`) and open **`http://127.0.0.1:8787`** in your browser for Cast, Frames, Shots, Voice (free local Kokoro 28 voices), Restyle, Cut, Captions, and Library tabs!
4. **All 23 Included MCP Tools (`flow` server):**
   - **Session & Queue:** `flow_status`, `flow_generate`, `flow_wait`, `flow_cancel`, `flow_retry`, `flow_new_project`
   - **High-Speed Free Stills & Assets:** `flow_agent_images` (0-credit parallel batch up to 50 stills!), `flow_assets`, `flow_download`, `flow_trash`
   - **Continuity & Video Mastery:** `chain_previous` (in `flow_generate`), `first_frame` + `last_frame`, `reference_images`, `flow_extend` (3–10s seamless clip extension), `flow_continue` (last frame + attached character!), `flow_edit` (video-to-video restyle)
   - **Characters & Camera Presets:** `flow_character`, `flow_character_edit`, `flow_characters`, `flow_presenter`, `flow_techniques` (39 camera presets)
   - **Local Free Post-Production:** `flow_narrate` (local Kokoro TTS), `flow_voices`, `flow_captions` (local `whisper.cpp`), `flow_transcribe`, `flow_assemble` (local FFmpeg)
   - **Built-in Credit Guard:** Reads Flow's credit quote before spending and enforces `max_credits` (default `25`) + random `25–70s` human pacing. Output saves to `%USERPROFILE%\flow-mcp-out\<project>\scene-NN.ext`.

> **Roman Urdu Tip:** Agar Worker ke paas Paid Flow Connector nahi hai to sirf `D:\flow-mcp\Flow Login.cmd` double-click karein, Gmail login karein, aur 100% free 23 MCP tools + `http://127.0.0.1:8787` Studio panel use karein!

---

### 2.3 Flow Engine Tier 1C — Built-In Signed-In Flow Browser (`flow.google.com`)
Zero extra installs required! Uses Antigravity's own built-in browser logged into `https://flow.google.com` as an instant co-top backup whenever Chrome CDP or extensions are offline.

**Mandatory Tier 1C Stability Laws:**
1. **4-Image Batch Rule:** Queue **4 images per batch** (`2–4` parallel jobs max) with human pacing (`12–25s` delay between prompts) and a **90-second stall watchdog**.
2. **`page.reload()` Rule:** Execute a clean `page.reload()` on the Flow project page **between batches** to clear React/DOM memory leaks and prevent stalled spinners before queueing the next 4-image wave.
3. **Fresh Project Rule:** Always create a **brand-new Flow project** for each new channel test or episode batch so old generations never clutter the project library or slow down page loads.
4. **Resume & Zero-Bypass Rule:** Track every completed scene in `flow_queue_state.json`. If a CAPTCHA or unusual-activity prompt appears, **NEVER bypass it** — pause cleanly, notify the operator to resolve manually in the visible browser, and resume at `safe` pacing.

*(Automatic Stills Fallbacks: **Tier 2** Built-In Nano Banana `image-generator` -> **Tier 3** Optional rate-paced `15–20s` Free Gemini API if a local `GEMINI_API_KEY` env var is set.)*

---

### 2.4 Persistent Cloud MCP (`google-workspace-persistent`) — Email-Switch Proof!

> **Roman Urdu Tip:** Antigravity mein jab tokens khatam hon aur aap Gmail switch karein, to aam plugins disconnect ho jaate hain. `google-workspace-persistent` 100% ALAG local OAuth folder use karta hai — aap Antigravity mein 50 emails badlein, Google Drive, Sheets aur Docs hamesha aap ke **1 MAIN account** par chalte rahenge!

**Option A — Personal Gmail Desktop OAuth (RECOMMENDED — Full Storage & Zero 403 Error):**
1. Open Google Cloud Console (`https://console.cloud.google.com/`) logged into your **MAIN Google Drive account** and create or select your project (`<YOUR_GCP_PROJECT_ID>`).
2. Go to **APIs & Services -> Library** and **ENABLE** all 3 APIs:
   - **Google Drive API**
   - **Google Sheets API**
   - **Google Docs API**
3. Go to **Google Auth Platform / OAuth Consent Screen -> Audience**:
   - Select **External**
   - Click **PUBLISH APP ("In Production")** — **MANDATORY!** If left in "Testing", Google expires your refresh token after 7 days!
4. Go to **Clients -> Create OAuth Client ID -> Desktop app** -> Download JSON -> Save as:
   `%USERPROFILE%\.gemini\google_workspace_persistent\client_secret.json`
5. Double-click **`%USERPROFILE%\.gemini\google_workspace_persistent\auth_once.cmd`** (or run):
   ```powershell
   python D:\Niche_Factory_Studio\scripts\gworkspace_persistent_mcp.py --auth
   ```
   Sign into your MAIN Google account (if "Google hasn't verified this app" appears -> **Advanced -> Continue -> Allow**). This saves `%USERPROFILE%\.gemini\google_workspace_persistent\token.json`, which auto-refreshes permanently in the background!
6. **WARNING — Avoid Option B (`service_account.json`) on personal `@gmail` accounts:** Service Accounts have **0 GB personal Drive quota** and trigger `403 storageQuotaExceeded` when creating new Google Docs or uploading ZIPs. Always use Option A OAuth!

---

### 2.5 Sanitized `mcp_config.json` Template Block (Copy-Paste Ready — Zero Secrets!)

Open **`%USERPROFILE%\.gemini\config\mcp_config.json`** (on Windows: `C:\Users\<YOUR_USER>\.gemini\config\mcp_config.json`) — or open via Antigravity **... -> Manage MCP Servers -> View raw config** — and merge this exact clean template (replace `<YOUR_PYTHON_EXE>` with your real Python path from `where.exe python`, e.g., `C:\\Python314\\python.exe`):

```json
{
  "mcpServers": {
    "flow-connector": {
      "command": "flow-auto-mcp",
      "timeoutSeconds": 600
    },
    "flow": {
      "command": "node",
      "args": [
        "D:\\flow-mcp\\dist\\index.js"
      ]
    },
    "google-workspace-persistent": {
      "command": "<YOUR_PYTHON_EXE>",
      "args": [
        "D:\\Niche_Factory_Studio\\scripts\\gworkspace_persistent_mcp.py"
      ],
      "timeoutSeconds": 600
    }
  }
}
```

> **IMPORTANT:**
> - **Restart Antigravity once** after saving `mcp_config.json` so all 3 global MCP servers load!
> - If a Worker PC does not have Flow Connector PRO installed yet, they can keep `"flow"` + `"google-workspace-persistent"` active (or leave `"flow-connector"` installed in free mode).

---

### 2.6 Antigravity Marketplace Plugins (Install via Antigravity Plugins Manager)

Open **Antigravity -> Plugins Manager** and install these **6 essential Marketplace plugins** (plus 1 optional UI plugin):

| Plugin ID | Purpose in Agency Stack | Sign-In Needed? |
| :--- | :--- | :--- |
| **`gdrive`** | Google Drive CLI (`gdrive`) & search/upload/download/share (used by `agency_sync.py`) | Yes (Shared Agency Google Account) |
| **`gdocs`** | Read, draft, and edit Google Docs (`gdocs`) | Yes (Same Google Account) |
| **`gsheets`** | Read, write, and format `AGENCY_MASTER_PILLAR_SHEET` (`gsheets`) | Yes (Same Google Account) |
| **`gemini-api`** | Gemini Interactions / Live / Media / CLI workflows | Optional (Only for Tier 3 API) |
| **`context7`** | Pulls up-to-date library docs directly into agent context | No |
| **`chrome-devtools-plugin`** | Reliable Chrome debugging, DOM inspection & Puppeteer automation | No |
| **`mobbin`** *(Optional)* | Real app screen UI references for studio GUIs | Optional |

---

## 3. Required Local CLI Tools & Python Packages

Every Owner and Team/Worker Windows laptop MUST have these core CLI tools installed on `PATH`.

### Step A — System Binaries (PowerShell via `winget`)
```powershell
winget install Python.Python.3.14
winget install OpenJS.NodeJS.LTS
winget install Gyan.FFmpeg
winget install Git.Git
winget install GitHub.cli
```
*(Python **3.11+** and Node.js **22+** are required. Close and reopen PowerShell after installing so `PATH` refreshes!)*

### Step B — Core Python Packages (1-Line Copy-Paste)
```powershell
python -m pip install --upgrade pip yt-dlp faster-whisper playwright openpyxl google-api-python-client google-auth-oauthlib google-auth-httplib2 mcp
python -m playwright install chromium
```

### Step C — Flow MCP Node Tools
```powershell
# Tier 1A (Paid PRO / Free CLI + MCP):
npm install -g flow-connector-cli

# Tier 1B (100% Free Open-Source 23-tool Flow MCP):
git clone https://github.com/GTAI-1/flow-mcp.git D:\flow-mcp
cd D:\flow-mcp; npm install; npm run build
```

### Quick Tool Reference Matrix

| Tool / Package | Required By | Notes |
| :--- | :--- | :--- |
| **Python 3.11+** | All agency scripts, MCP server, sync & validation | Verified on Python 3.14 |
| **Node.js 22+ & npm** | `flow-connector-cli` (Tier 1A) & `GTAI-1/flow-mcp` (Tier 1B) | `node --version` must be `>= v22` |
| **`ffmpeg` & `ffprobe`** | Video Editor Studio, YT Growth Strategist, `flow_assemble` | Install via `Gyan.FFmpeg` |
| **`yt-dlp`** | Reference forensics, YT Growth Strategist, 5-min video analysis | Invoke via `yt-dlp` or `python -m yt_dlp` |
| **`faster-whisper`** | Offline transcription & script timing | Zero API cost |
| **`playwright` + `chromium`** | Video Editor Studio HTML/SVG motion graphics rendering | Must run `python -m playwright install chromium` |
| **`openpyxl`** | Reading/writing `AGENCY_MASTER_DB.xlsx` | Exact parity with Google Sheets |
| **`google-api-python-client`** (+ `google-auth-oauthlib`, `google-auth-httplib2`, `mcp`) | `google-workspace-persistent` MCP server & Cloud backup scripts | Powers email-switch-proof Drive/Sheets/Docs |
| **`git`** | `auto_sync.py`, `agency_sync.py`, cloning `flow-mcp` | Required on all PCs |
| **`gh` (GitHub CLI)** | Owner / Collaborator `--push` authentication (`gh auth login`) | Optional on Worker read-only PCs |

---

## 4. Complete Installed Agency Plugins Checklist & Drive ZIP Drop Map

All Antigravity plugins live inside **`%USERPROFILE%\.gemini\config\plugins\`** (Windows: `C:\Users\<YOUR_USER>\.gemini\config\plugins\`).

### 4.1 Complete Agency Custom Plugins (12 Active Plugins)

| # | Plugin Folder Name | Version | Role / Studio |
| :---: | :--- | :---: | :--- |
| 1 | **`new-niche-system-maker`** | `v8.0.0` | **Master Hub** — Niche Factory OS, 10 Active `v8.0` Channels, YPP Shield, Skills `01–06` |
| 2 | **`faceless-agency-studio`** | `v5.1.0` | **Scene Breakdown Maker** — 5-Agent In-Chat Faceless Scene Breakdowns |
| 3 | **`faceless-prompt-studio`** | `v2.2.0` | **Prompting System** — Unified White GUI + 10 Active `v8.0` Prompt Engines |
| 4 | **`prompting-maker-system`** | `v4.0.0` | **Prompting Maker OS** — 2-GUI Day Saver + Veo Studio Queue |
| 5 | **`video-editor-studio`** | `v2.2.0` | **Video Editor Studio** — Visual-First Watch-Edit, 24+ Motion Templates, `-14 LUFS` |
| 6 | **`visual-dna-forge`** | `v1.0.0` | **Visual DNA Forge** — 400w JSON Style DNA, Calibration Lab & `AST_*` Auto-Link |
| 7 | **`scene-breakdown-studio`** | `v1.1.0` | **Slow English Studio** — 5-Agent Slow English Breakdowns (`D:\scene brekadwon sysetm\`) |
| 8 | **`yt-agency-intelligence`** | `v3.0.0` | **YT Growth Strategist** — Offline HTML Audit Dashboards + Comment Forensics |
| 9 | **`agency-3layer-sync`** | `v1.0.0` | **3-Layer Sync Shield** — Pre-Sync Gate, GitHub + Drive + Master Sheet Audit Log |
| 10 | **`faceless-progress-reports`** | `v2.2.0` | **Copy Desk & Reports** — 2-GUI Zero-Edit Copy Desk (Live/Today/Weekly Reports) |
| 11 | **`progress-report`** | `v1.0.0` | **Prompting Progress Monitor** — Live Multi-Chat Tracker for Prompting Maker |
| 12 | **`progress-report-agency-faceless`** | `v1.0.0` | **Faceless Progress Monitor** — Live Agent `01–05` Tracker for Faceless Agency |

*(Plus the 6 Marketplace plugins from Section 2.6: `gdrive`, `gdocs`, `gsheets`, `gemini-api`, `context7`, `chrome-devtools-plugin` — and optional `mobbin`.)*

### 4.2 Where to Drop ZIPs from Google Drive `01_SHARING_LATEST/`

Open the shared Google Drive folder **`00_FACELESS_AGENCY_MASTER/01_SHARING_LATEST/`** and extract cleanly (never leave old duplicate ZIPs inside `%USERPROFILE%\.gemini\config\plugins\`!):

| Drive ZIP File (`01_SHARING_LATEST/`) | Exact Destination on New Laptop | Recommended For |
| :--- | :--- | :--- |
| **`ALL_AGENCY_PLUGINS_MASTER_LATEST.zip`** | Extract all 12 plugin folders directly into `%USERPROFILE%\.gemini\config\plugins\` (and keep `MCP_AND_PLUGINS_MASTER_SETUP_GUIDE.md` in `D:\Niche_Factory_Studio\`) | **Brand-New Laptop (1-Shot Full Install — BEST!)** |
| **`Niche_Factory_OS_LATEST.zip`** | Extract to temp folder & double-click **`TEAM_SETUP.bat`** (auto-installs `D:\Niche_Factory_Studio\` + `new-niche-system-maker` + logon auto-sync!) | Master Hub & Niche Factory updates |
| **`Faceless_Scene_Breakdown_Maker_LATEST.zip`** | Extract into `%USERPROFILE%\.gemini\config\plugins\faceless-agency-studio\` | Scene Breakdown Maker standalone update |
| **`Prompting_System_LATEST.zip`** | Extract into `%USERPROFILE%\.gemini\config\plugins\faceless-prompt-studio\` | Prompting System standalone update |
| **`Video_Editor_OS_LATEST.zip`** | Extract into `%USERPROFILE%\.gemini\config\plugins\video-editor-studio\` | Video Editor Studio standalone update |

> **Roman Urdu Tip:** Naye laptop par sab se aasan tareeqa yeh hai ke Drive `01_SHARING_LATEST/` se **`ALL_AGENCY_PLUGINS_MASTER_LATEST.zip`** download karein, 12 plugins ko `%USERPROFILE%\.gemini\config\plugins\` mein extract karein, aur **`TEAM_SETUP.bat`** chalayein — bas!

---

## 5. Owner Auto-Push vs Worker Auto-Update Workflow

### 5.1 Team / Worker Laptop — First-Time Onboarding & Daily Auto-Update

1. **First-Time 1-Click Setup (`TEAM_SETUP.bat`):**
   - Double-click **`TEAM_SETUP.bat`** inside the extracted `Niche_Factory_OS_LATEST` (or `Agency_Tools`) folder.
   - Automatically creates `D:\Niche_Factory_Studio\` (or `%USERPROFILE%\Niche_Factory_Studio\`), copies scripts & templates, configures `sync_config.json`, and registers the Windows Logon auto-sync task (`NicheFactoryAutoSync` / `AgencyToolsAutoSync`).
2. **Mandatory Agency Onboarding (Sign-In Gate + Zero-Paste Bootstrap):**
   ```powershell
   python D:\Agency_Tools\scripts\agency_sync.py --onboarding
   python D:\Agency_Tools\scripts\agency_sync.py --whoami
   ```
   *(Checks `gdrive` + `gsheets` sign-in, auto-downloads `agency_sync_config.json` from Drive `00_BOOTSTRAP_CONFIG`, and saves your local `user_profile.json` — ZERO manual ID pasting!)*
3. **Daily Startup Auto-Pull (Run Before Every Shift — Zero GitHub Login Needed!):**
   ```powershell
   # Pull latest Niche Factory OS + Master Hub brain (SHA-256 triple-check):
   python D:\Niche_Factory_Studio\scripts\auto_sync.py --verify-and-pull

   # Pull latest Unified Agency Tools + Drive Team Inbox + print recent Master Sheet changes:
   python D:\Agency_Tools\scripts\agency_sync.py --check-system video_editor
   # (Replace `video_editor` with `niche_factory`, `slow_english`, `yt_growth`, or `all`)
   ```
4. **Refresh Local Cross-Plugin & Visual DNA Links Anytime:**
   ```powershell
   python D:\Niche_Factory_Studio\scripts\sync_all_agency_plugins.py
   python D:\Niche_Factory_Studio\scripts\visual_dna_bridge.py
   ```
   *(Note: `sync_all_agency_plugins.py` automatically invokes `visual_dna_bridge.py` and mirrors updated system skills into `D:\Skills md design\`!)*

---

### 5.2 Owner Master PC — Local Sync & 3-Layer Release Push

Whenever the Owner upgrades channel bibles, skills, scripts, or Visual DNA styles:

```powershell
# 1. Sync Master Hub -> all 5 production plugins + Visual DNA Bridge -> 6 plugins + D:\Skills md design\:
python D:\Niche_Factory_Studio\scripts\sync_all_agency_plugins.py

# 2. (Optional) Standalone Visual DNA Bridge refresh after locking a new AST_* style:
python D:\Niche_Factory_Studio\scripts\visual_dna_bridge.py

# 3. Check if important brain files changed (Niche Factory OS):
python D:\Niche_Factory_Studio\scripts\auto_sync.py --check-important

# 4. Push sanitized Niche Factory OS release (auto-audits secrets, builds SHA-256 manifest, ZIPs, commits & pushes):
python D:\Niche_Factory_Studio\scripts\auto_sync.py --push v8.2 "Short changelog summary"

# 5. Push Unified 3-Layer Sync Shield (GitHub agency-tools + Drive 01_SHARING_LATEST ZIP + Master Sheet Audit Log):
python D:\Agency_Tools\scripts\agency_sync.py --push all v8.2 "Short changelog summary"
# Or target one system: niche_factory | video_editor | slow_english | yt_growth
```

> **Teammate Push Without GitHub Access (Drive Inbox Fallback):** If a Worker runs `agency_sync.py --push` without GitHub write permissions, the engine automatically uploads a sanitized update ZIP into Drive **`05_TEAM_INBOX_UPDATES/`** and logs the exact author + summary in Master Sheet tab **`07_Team_Change_Audit_Log`** so the Owner's PC detects and applies it automatically!

---

## 6. 10-Second Post-Install Health Check & Quick Troubleshooting

Copy and paste this **10-Second Verification Block** into PowerShell on ANY new Owner or Worker laptop right after setup:

```powershell
Write-Output "=== 1. CORE CLI VERSIONS ==="
python --version; node --version; git --version; gh --version | Select-Object -First 1
ffmpeg -version | Select-Object -First 1; ffprobe -version | Select-Object -First 1
python -m yt_dlp --version

Write-Output "`n=== 2. REQUIRED PYTHON PACKAGES ==="
python -c "import importlib.metadata as m; d={x.metadata['Name'].lower(): x.version for x in m.distributions()}; req=['faster-whisper','playwright','openpyxl','google-api-python-client','google-auth-oauthlib','google-auth-httplib2','mcp','yt-dlp']; print({k: d.get(k,'MISSING') for k in req})"

Write-Output "`n=== 3. PERSISTENT GOOGLE WORKSPACE MCP (ZERO SECRETS) ==="
python D:\Niche_Factory_Studio\scripts\gworkspace_persistent_mcp.py --status
python D:\Niche_Factory_Studio\scripts\gworkspace_persistent_mcp.py --self-test

Write-Output "`n=== 4. UNIFIED AGENCY PRE-FLIGHT & TRIPLE-FLOW CHECK ==="
python D:\Niche_Factory_Studio\scripts\agency_preflight_check.py
python D:\Niche_Factory_Studio\scripts\flow_execution_router.py --status

Write-Output "`n=== 5. FLOW TIER 1A (PRO) & TIER 1B (CDP 9333) LIVE PROBE ==="
if (Get-Command flow-auto -ErrorAction SilentlyContinue) { flow-auto status --site flow } else { Write-Output "Tier 1A flow-auto not installed (OK if using Tier 1B/1C)" }
try { (Invoke-RestMethod http://127.0.0.1:9333/json/version -TimeoutSec 2).Browser } catch { Write-Output "Tier 1B CDP 9333 offline -> launch D:\flow-mcp\Flow Login.cmd when ready" }

Write-Output "`n=== 6. AUTO-SYNC & IDENTITY CHECK ==="
python D:\Niche_Factory_Studio\scripts\auto_sync.py --verify-and-pull
if (Test-Path D:\Agency_Tools\scripts\agency_sync.py) { python D:\Agency_Tools\scripts\agency_sync.py --whoami }
```

### Quick Troubleshooting Matrix (English + Roman Urdu)

| Symptom / Error | Exact Root Cause | 1-Step Fix |
| :--- | :--- | :--- |
| **`403 storageQuotaExceeded`** when creating Docs/ZIPs | Using a `service_account.json` on personal `@gmail` Drive (0 GB quota) | Remove `service_account.json`, switch to **Option A Desktop OAuth** (`client_secret.json` + `auth_once.cmd`) |
| **OAuth `token.json` expires after 7 days** | Google Cloud OAuth Consent Screen left in **"Testing"** mode | Set OAuth Audience to **External -> Publish App ("In Production")**, then re-run `auth_once.cmd` once |
| **MCP servers not showing in Antigravity** | Edited `mcp_config.json` without restarting Antigravity, or wrong Python path | Verify `where.exe python` matches `mcp_config.json`, validate JSON syntax, and **restart Antigravity** |
| **Tier 1A `Flow tab: hidden` / offline** | Chrome Flow tab is minimized or extension disconnected | Bring Chrome `https://flow.google.com` side-by-side visible; run `flow-auto reload-extension` |
| **Tier 1B CDP `127.0.0.1:9333` refused** | Dedicated `flow-mcp` Chrome window is closed | Double-click **`D:\flow-mcp\Flow Login.cmd`**, sign in, open a Flow project, keep window open |
| **`yt-dlp` not recognized in PowerShell** | Python `Scripts\` folder not on system `PATH` | Use **`python -m yt_dlp`** (works identically!) or add Python `Scripts\` to `PATH` |
