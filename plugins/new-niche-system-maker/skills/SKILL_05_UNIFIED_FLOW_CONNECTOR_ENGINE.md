# SKILL 05: UNIFIED TRIPLE-FLOW ENGINE — PRO MCP + FREE OPEN-SOURCE MCP + BROWSER (v6.6)

> **PERMANENT GLOBAL LAW (ALL 6 FLOW PLUGINS — TOP PRIORITY):**
> Applies to `visual-dna-forge`, `new-niche-system-maker`, `faceless-prompt-studio`, `prompting-maker-system`, `faceless-agency-studio`, and `video-editor-studio`.
> **TRIPLE-FLOW TOP:**
> - **🥇 TIER 1A (Primary Paid PRO):** `flow-connector` MCP (`flow-auto-mcp` / `flow-auto` CLI + Chrome extension) — **PRO active (until Jan 26, 2027): Unlimited · 8× faster · 2K imgs · 1080p vids · NO side-panel requirement!**
> - **🥇 TIER 1B (Co-Top 100% Free Open-Source MCP):** `flow` (`GTAI-1/flow-mcp` at `D:\flow-mcp\dist\index.js`) — **0 extension · 0 Pro paywall · 23 MCP tools · dedicated Chrome profile (`~/.flow-mcp/chrome-profile`, CDP `9333`)** with `chain_previous`, `first_frame`+`last_frame`, `reference_images`, `flow_extend`, `flow_continue`, `flow_agent_images`, `flow_character`, `flow_assemble`, `flow_captions`, `flow_narrate`!
> - **🥇 TIER 1C (Co-Top Direct Web Tab):** Signed-In Built-In Flow Browser (`flow.google.com` in Antigravity browser subagent).
> - **🥈 TIER 2 (Stills Fallback):** Built-in Nano Banana (`image-generator`).
> - **🥉 TIER 3 (Optional Stills):** Free Gemini API (rate-paced `15–20s`, only if local env key set).
> **NON-BLOCKING CLOUD RULE:** If Google Drive / Sheets / Docs are not signed in yet, NEVER block local Flow generation — stage cloud updates cleanly in `D:\Niche_Factory_Studio\config\cloud_pending_sync_queue.json` and flush once the user signs in!

---

## 0. MANDATORY PRE-FLIGHT SIGN-IN & EMAIL-SWITCH GATE (`RULE_022`)
Because the operator switches Google accounts/emails when tokens run low, **NEVER assume yesterday's sign-in is still active**:
1. Run **`python D:\Niche_Factory_Studio\scripts\agency_preflight_check.py`** before starting ANY Flow / Visual DNA / Niche build:
   - Checks BOTH **`flow-connector`** AND **`flow`** (`GTAI-1/flow-mcp`) in `C:\Users\user\.gemini\config\mcp_config.json`
   - Probes `flow-auto status --site flow` (`connected`, `tab: visible`, `plan`, quota)
   - Probes `GTAI-1/flow-mcp` (`D:\flow-mcp\dist\index.js` + live CDP `http://127.0.0.1:9333/json/version`)
   - Checks `SKILL_05` SHA-256 parity across all 6 Flow plugins + `D:\Niche_Factory_Studio` + `D:\Skills md design` mirrors
   - Checks optional Tier-3 `GEMINI_API_KEY` (boolean ONLY — zero secrets printed!)
   - Reports pending cloud queue (`cloud_pending_sync_queue.json`)
2. Call **`list_plugin_accounts`** to check `gdrive`, `gsheets`, `gdocs` sign-in status:
   - If signed in → use Cloud-First normally (and flush `cloud_pending_sync_queue.json` first!).
   - If NOT signed in → remind the user clearly in Roman Urdu (without blocking local Flow work!) and stage updates locally until sign-in.
3. Confirm the active **Google Flow account** & visible tab (Tier 1A Chrome tab OR Tier 1B `Flow Login.cmd` dedicated Chrome window OR Tier 1C Built-In Browser) before batch runs!

---

## 1. TOP-PRIORITY 5-TIER UNIFIED FLOW LADDER (MCP + OPEN-SOURCE + BROWSER FIRST!)

| Priority | Engine | Where It Runs | Plan / Limits / Best For |
| :---: | :--- | :--- | :--- |
| **🥇 TIER 1A (Primary Paid PRO)** | **`flow-connector` MCP** (`flow-auto-mcp` / `flow-auto`) | Real logged-in **Chrome** `https://flow.google.com` tab (side-by-side VISIBLE; NO side panel needed on Pro!) | **PRO active (until Jan 26, 2027):** Unlimited images & videos, **8× faster** async waves (`--batch 4–6`), **2K images**, **1080p videos**, `--index` locked filenames! *(Auto-enforces 40 img / 30 vid daily cap + side panel ONLY if account drops back to `free`.)* |
| **🥇 TIER 1B (Co-Top Open-Source Free)** | **`flow` MCP (`GTAI-1/flow-mcp`)** (`D:\flow-mcp\dist\index.js`) | Dedicated Chrome profile `C:\Users\user\.flow-mcp\chrome-profile` (CDP `127.0.0.1:9333`, **no extension / no Pro paywall!**) | **23 tools · Free Flow credits (50/day free, more on paid AI plans):** Best for **continuity shots** (`chain_previous`, `first_frame`+`last_frame`, `reference_images`), `flow_extend`, `flow_continue` (start frame + character!), `flow_agent_images` (0-credit parallel batch up to 50 stills!), `flow_character`/`_edit`, `flow_download`, `flow_trash`, `flow_narrate`, `flow_captions`, `flow_assemble` + GUI [Flow Studio.cmd](file:///D:/flow-mcp/Flow%20Studio.cmd) (`http://127.0.0.1:8787`) & [Flow Login.cmd](file:///D:/flow-mcp/Flow%20Login.cmd). |
| **🥇 TIER 1C (Co-Top Direct Web Tab)** | **Signed-In Built-In Flow Browser** (`flow.google.com`) | **Antigravity Built-In Browser** logged into user's Google Flow account | Visual backup whenever switching email in built-in browser or controlling Flow UI directly (`4–5` parallel queue, `12–25s` human delay, **90s stall watchdog**, `flow_queue_state.json` resume, instant CAPTCHA pause!). |
| **🥈 TIER 2 (Stills Fallback)** | **Built-in Nano Banana** (`image-generator`) | Native Antigravity tool (zero extra sign-in!) | Automatically catches calibration frames, 2-image tests, reference sheets & stills when Tier 1A/1B/1C are offline, capped, or cooling down. |
| **🥉 TIER 3 (Optional Stills)** | **Free Gemini API (Rate-Paced)** | Local env key ONLY (if user sets `GEMINI_API_KEY`) | Safe `15–20s` sleep pacing between still requests — zero browser freeze. |

### Tier 1A — Verified `flow-auto` CLI Modes & Speed Profiles (`v1.0.21+`)
- **Images:** `flow-text-to-image` (`--model nano-banana-pro|nano-banana-3|nano-banana-2|nano-banana-2-lite`, 2K on Pro), `flow-image-to-image` (`--image`, max 10)
- **Videos:** `flow-text-to-video` (`--duration 3-15 --model omni-flash|veo-3.1-lite|veo-3.1-lite-lower-priority|veo-3.1-fast|veo-3.1-quality`, 1080p on Pro), `flow-frame-to-video` (max 2), `flow-ingredients-to-video` (max 7 omni-flash / 3 Veo Lite-Fast), `flow-video-to-video` (3–10s, `omni-flash`), `flow-extend-video`
- **Zero-Credit Ops:** `flow-upload-assets`, `flow-create-character`, `flow-rename-asset`, `flow-set-voice`
- **Utilities:** `flow-auto status --site flow`, `flow-auto doctor --site flow`, `flow-auto stop`, `flow-auto reload-extension`, `flow-auto merge`, `flow-auto clean`

| Pro Speed Profile (`run_flow_fast_parallel.py`) | Use Case | Flags |
| :--- | :--- | :--- |
| **🚀 `turbo` (Default Lab)** | 10–30 image Visual DNA / test labs | `--batch 6 --wave-size 6 --speed 5 --delay 3-6 --image-delay 1-2` |
| **⚡ `steady` (Big Production)** | 50–300 scene full episodes | `--batch 4 --wave-size 4 --speed 4 --delay 5-8 --image-delay 1-2` |
| **🛡️ `safe` (Post-Warning)** | Right after any cooldown / warning | `--batch 2 --wave-size 2 --speed 2 --delay 12-18 --image-delay 3-5` |

> **NEVER submit 1 image and block with `--wait` one-by-one on Tier 1A Pro!** Always queue the whole wave asynchronously (`3–6` jobs back-to-back) and wait concurrently via `D:\Visual_DNA_Forge\scripts\run_flow_fast_parallel.py v2.0.0`.

### Tier 1B — Verified `GTAI-1/flow-mcp` (`flow`) Key Tools & Launchers
- **Paths:** Repo `D:\flow-mcp` · Entry `D:\flow-mcp\dist\index.js` · Profile `C:\Users\user\.flow-mcp\chrome-profile` · Output `~/flow-mcp-out/<project>/scene-NN.ext` · CDP `http://127.0.0.1:9333`
- **1-Click Launchers:** `D:\flow-mcp\Flow Login.cmd` (open dedicated Chrome to sign in / keep a Flow project open) · `D:\flow-mcp\Flow Studio.cmd` (local control panel at `http://127.0.0.1:8787`)
- **23 MCP Tools:** `flow_status`, `flow_generate`, `flow_wait`, `flow_cancel`, `flow_retry`, `flow_assets`, `flow_download`, `flow_trash`, `flow_agent_images`, `flow_edit`, `flow_extend`, `flow_continue`, `flow_character`, `flow_character_edit`, `flow_characters`, `flow_new_project`, `flow_presenter`, `flow_techniques` (39 camera presets), `flow_narrate` (Kokoro local / Gemini TTS), `flow_voices`, `flow_captions` (whisper.cpp local), `flow_transcribe`, `flow_assemble` (FFmpeg).
- **Credit Safety:** Reads Flow's credit quote before spending and enforces `max_credits` (default 25). Random 25–70s human pacing between generations.

---

## 2. Stability & Anti-Bot Laws (ZERO Bypass!)
1. **Tier 1A Chrome Visibility:** Keep Chrome `https://flow.google.com` OPEN & VISIBLE side-by-side. On Free Plan, keep the Flow Connect side panel open.
2. **Tier 1B Dedicated Chrome Window:** Open via `D:\flow-mcp\Flow Login.cmd` (signed into Google + a Flow project open) and keep it awake while `flow` MCP generates.
3. **Antigravity Settings:** Security Preset → **Turbo**, Plan Review → **Always Proceed**, Queued Messages → **Send Immediately**.
4. **Hard Limit / CAPTCHA Rule (ZERO Bypass!):**
   - If Tier 1A hits `free` daily cap or is offline → check **Tier 1B (`flow` MCP)** if open, then **Tier 1C (Built-In Browser)**, then **Tier 2 (Nano Banana)** for stills (pause videos cleanly until reset/upgrade).
   - If CAPTCHA / unusual activity appears → save exact queue index in `flow_queue_state.json`, alert user in Roman Urdu, wait for user clear, and step down to `--profile safe`.

---

## 3. Mandatory Pre-Flight Prompt Sanitizer (Runs Before EVERY Tier 1A–3!)
1. Pass `D:\Niche_Factory_Studio\scripts\prompt_sanitizer.py`:
   - 0% baked AI text, words, numbers, arrows, speech bubbles, UI, film borders, frame numbers
   - 0 meta-tokens (`POST-EDIT`, `TELEMETRY`, `EDIT-ONLY`, `OVERLAY`, `LOWER-THIRD`, `INSERT TEXT`)
   - 0 silhouette blackout endings (`turns into dark silhouette`, `fades to black`, `shadow cutout`)
   - 0 `@prp*` on `WIDE`/`AERIAL`/`ESTABLISHING` shots
   - v6.2 Medium-Lock Buzzword Blocker (`volumetric`, `3D`, `photoreal`, `unreal`, `octane`, `hyper-detailed`, `oil painting`, `cinematic lighting` banned on `simple_2d`/`flat_vector`/`sticky`)
   - Borderless single-frame suffix enforced!
2. Visual DNA Forge 400-word JSONs also pass `D:\Visual_DNA_Forge\scripts\validate_400w_json.py`.

---

## 4. Batch Naming, Resume State & Integrity Handoff
- Production renders: `SC_001.png` / `SC_001.mp4` .. `SC_N` (locked via `--index` on Tier 1A; `scene-NN.ext` mapped to `SC_XXX` on Tier 1B!)
- Visual DNA Calibration: `03_calibration_2img\<SYS_ID>_REF_01.png`, `<SYS_ID>_REF_05.png`
- Visual DNA Proof: `04_flow_15x_renders\<S1_EXACT_MATCH|S2_UPGRADED|S3_VARIETY>\OUR_S2_01.png`
- Daily quota log: `D:\Niche_Factory_Studio\config\flow_daily_usage.json`
- Resumable queue state: `<job_or_channel_dir>\flow_queue_state.json`
- Run disk clip-integrity check (`SC_001..SC_030` complete, >0 bytes) + optional `flow-auto clean` before handing off to `Video Editor Studio`.

---

## 5. Router & Pre-Flight CLI
```powershell
python D:\Niche_Factory_Studio\scripts\agency_preflight_check.py
python D:\Niche_Factory_Studio\scripts\flow_execution_router.py --status
python D:\Niche_Factory_Studio\scripts\flow_execution_router.py --kind image --count 10
python D:\Niche_Factory_Studio\scripts\flow_execution_router.py --smoke-test
# Fast Tier 1A Pro async image wave:
python D:\Visual_DNA_Forge\scripts\run_flow_fast_parallel.py --queue "<queue.json>" --folder "VDF_<CH>" --profile turbo --model nano-banana-pro
```

---

## 6. Wired Across ALL 6 Flow Plugins (v6.6 Triple-Flow)
1. **`visual-dna-forge`:** `agents/03_flow_parallel_operator.md`, `flow_batch_helper.py`, `flow_execution_router.py`, `agency_preflight_check.py`, `run_flow_fast_parallel.py`, `rules/AGENTS.md`, `SKILL.md`
2. **`new-niche-system-maker`:** `rules/AGENTS.md`, `SKILL.md`, `agents/agent_03_prompting.md`
3. **`faceless-prompt-studio`:** `rules/AGENTS.md`, `skills/launch-studio/SKILL.md`
4. **`prompting-maker-system`:** `rules/AGENTS.md`, `skills/prompting-maker-os/SKILL.md`
5. **`faceless-agency-studio`:** `rules/AGENTS.md`, `skills/faceless-agency-os/SKILL.md`
6. **`video-editor-studio`:** `rules/AGENTS.md`, `skills/video-editor-os/SKILL.md`
