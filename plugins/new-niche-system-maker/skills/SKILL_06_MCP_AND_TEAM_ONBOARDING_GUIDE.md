# SKILL 06: MCP, PLUGINS & TEAM/WORKER AUTO-UPDATE ONBOARDING GUIDE (v8.2)

> **Operational Reference Skill (Mirrored Across All Active Agency Studio Plugins)**
> **Full Bilingual Setup Manual:** [MCP_AND_PLUGINS_MASTER_SETUP_GUIDE.md](file:///D:/Niche_Factory_Studio/MCP_AND_PLUGINS_MASTER_SETUP_GUIDE.md)
> **Security Rule:** NEVER copy, print, commit, or share real passwords, OAuth tokens (`token.json` / `client_secret.json`), API keys, personal emails, or private Drive/Sheet IDs!

---

## 1. When To Activate This Skill
Load this skill whenever:
- Onboarding a **new Owner PC or Team/Worker laptop**
- Configuring or debugging **Triple-Flow MCPs** (`flow-connector` Tier 1A, `GTAI-1/flow-mcp` Tier 1B, Built-In Flow Browser Tier 1C)
- Fixing **Google Drive / Sheets / Docs** disconnects after switching Antigravity login emails (`google-workspace-persistent`)
- Syncing plugins, Visual DNA styles, or running Owner `--push` / Worker `--verify-and-pull` updates

---

## 2. Core Agency Stack Map (Quick Reference)
- **Master Hub:** `new-niche-system-maker` (`v8.0.0`) -> feeds all downstream studios via `sync_all_agency_plugins.py`
- **3 Linked Production Studios:** `faceless-agency-studio` (Scene Breakdown Maker), `faceless-prompt-studio` + `prompting-maker-system` (Prompting System), `video-editor-studio` (Video Editor OS)
- **Visual DNA Auto-Link:** `visual-dna-forge` -> `visual_dna_bridge.py` (`AST_001..AST_005` -> `visual_dna_index.json` across 6 plugins)
- **Companion Studios & Monitors:** `scene-breakdown-studio` (Slow English), `yt-agency-intelligence` (YT Growth Strategist), `faceless-progress-reports`, `progress-report`, `progress-report-agency-faceless`, `agency-3layer-sync`
- **Marketplace Plugins (6 Core):** `gdrive`, `gdocs`, `gsheets`, `gemini-api`, `context7`, `chrome-devtools-plugin`
- **Plugin Install Root:** `%USERPROFILE%\.gemini\config\plugins\` (1-shot bundle in Drive `01_SHARING_LATEST/ALL_AGENCY_PLUGINS_MASTER_LATEST.zip`)

---

## 3. Required Global MCP Servers (`%USERPROFILE%\.gemini\config\mcp_config.json`)

| Server Key | Tier / Role | Exact Launch / Setup Summary |
| :--- | :--- | :--- |
| **`flow-connector`** | **Tier 1A — Paid PRO Flow** | `npm install -g flow-connector-cli` -> `command: "flow-auto-mcp"`, `timeoutSeconds: 600`. Chrome `flow.google.com` visible side-by-side. Profiles: `steady` (`batch 4 / speed 4`), `turbo` (`batch 6 / speed 5`), `safe` (`batch 2 / speed 2`). |
| **`flow`** | **Tier 1B — 100% Free Open-Source** | `git clone https://github.com/GTAI-1/flow-mcp.git D:\flow-mcp` -> `npm install && npm run build` -> `node D:\flow-mcp\dist\index.js`. Dedicated Chrome CDP **`9333`** via `D:\flow-mcp\Flow Login.cmd`, Studio UI at **`http://127.0.0.1:8787`** via `Flow Studio.cmd`. **23 tools** (`flow_agent_images`, `chain_previous`, `flow_extend`, `flow_continue`, etc.). |
| *(Built-In Browser)* | **Tier 1C — Direct Web Tab** | Antigravity signed-in `flow.google.com`. Enforce **4-image batch**, **`page.reload()` between batches**, **fresh project per batch**, and **zero CAPTCHA bypass**. |
| **`google-workspace-persistent`** | **Email-Switch-Proof Cloud** | `command: "<YOUR_PYTHON_EXE>"`, `args: ["D:\\Niche_Factory_Studio\\scripts\\gworkspace_persistent_mcp.py"]`, `timeoutSeconds: 600`. Option A Desktop OAuth (`client_secret.json` + OAuth app **"In Production"** + 1-time `auth_once.cmd` -> `token.json`). Avoid Service Account on personal Gmail (`403 storageQuotaExceeded`). |

*Restart Antigravity once after updating `mcp_config.json`!*

---

## 4. Essential Local CLI & Python Dependencies
```powershell
# Binaries: Python 3.11+, Node.js 22+, ffmpeg/ffprobe (Gyan.FFmpeg), git, gh
python -m pip install --upgrade pip yt-dlp faster-whisper playwright openpyxl google-api-python-client google-auth-oauthlib google-auth-httplib2 mcp
python -m playwright install chromium
```

---

## 5. Owner Auto-Push vs Worker Auto-Update Commands

### Worker / New Laptop (Zero GitHub Login Required for Pull!)
```powershell
# 1. First-time setup (inside extracted Niche_Factory_OS_LATEST / Agency_Tools):
.\TEAM_SETUP.bat

# 2. Mandatory Sign-In & Auto-Bootstrap (Drive/Sheets + auto-fetch config):
python D:\Agency_Tools\scripts\agency_sync.py --onboarding

# 3. Daily startup auto-update (run before every shift):
python D:\Niche_Factory_Studio\scripts\auto_sync.py --verify-and-pull
python D:\Agency_Tools\scripts\agency_sync.py --check-system video_editor
```

### Owner Master PC (Sync Locally -> Push 3-Layer Shield)
```powershell
# 1. Sync Master Hub -> 5 plugins + Visual DNA Bridge -> 6 plugins + D:\Skills md design\:
python D:\Niche_Factory_Studio\scripts\sync_all_agency_plugins.py
python D:\Niche_Factory_Studio\scripts\visual_dna_bridge.py

# 2. Push sanitized releases (GitHub + Drive 01_SHARING_LATEST + Master Sheet Audit Log):
python D:\Niche_Factory_Studio\scripts\auto_sync.py --push v8.2 "<changelog summary>"
python D:\Agency_Tools\scripts\agency_sync.py --push all v8.2 "<changelog summary>"
```

---

## 6. 10-Second Post-Install Health Check (Run After Setup!)
```powershell
python --version; node --version; ffmpeg -version | Select-Object -First 1; git --version; python -m yt_dlp --version
python D:\Niche_Factory_Studio\scripts\gworkspace_persistent_mcp.py --status
python D:\Niche_Factory_Studio\scripts\agency_preflight_check.py
python D:\Niche_Factory_Studio\scripts\flow_execution_router.py --status
python D:\Niche_Factory_Studio\scripts\auto_sync.py --verify-and-pull
python D:\Agency_Tools\scripts\agency_sync.py --whoami
```
*(If any check flags an issue, open the full troubleshooting matrix in [MCP_AND_PLUGINS_MASTER_SETUP_GUIDE.md](file:///D:/Niche_Factory_Studio/MCP_AND_PLUGINS_MASTER_SETUP_GUIDE.md).)*
