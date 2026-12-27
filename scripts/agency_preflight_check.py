"""Agency Mandatory Pre-Flight Requirements & Sign-In Gate (v6.6 — Triple-Flow + RULE_022).

Primary:  D:\\Niche_Factory_Studio\\scripts\\agency_preflight_check.py
Mirrored: D:\\Visual_DNA_Forge\\scripts\\agency_preflight_check.py

Run BEFORE starting any heavy Flow / Visual DNA / Niche Factory / Cloud Sync task
(especially after switching Google accounts / emails!). Checks:
  1. TIER 1A — Flow Connector MCP (`flow-connector` / `flow-auto status --site flow`)
  2. TIER 1B — Open-Source Free Flow MCP (`flow` / `GTAI-1/flow-mcp`, `D:\\flow-mcp\\dist\\index.js`, CDP 9333)
  3. User-level MCP config (`C:\\Users\\user\\.gemini\\config\\mcp_config.json`) — checks BOTH `flow-connector` & `flow`
  4. Tier 1C Built-in Flow Browser + Tier 2 Nano Banana reminders
  5. Tier 3 optional Gemini API key presence (boolean ONLY — zero secrets printed!)
  6. Pending Cloud Sync Queue (`cloud_pending_sync_queue.json`)
  7. `SKILL_05` SHA-256 parity across all 6 Flow plugins + all 3 D:\\ mirrors (9 copies total)
  8. Google Docs / Drive / Sheets note (reminds agent to call `list_plugin_accounts`!)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys
import urllib.request
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

MCP_CONFIG = Path.home() / ".gemini" / "config" / "mcp_config.json"
PENDING_QUEUE = Path(r"D:\Niche_Factory_Studio\config\cloud_pending_sync_queue.json")
FLOW_MCP_ENTRY = Path(r"D:\flow-mcp\dist\index.js")
FLOW_MCP_CDP_URL = f"http://127.0.0.1:{os.environ.get('FLOW_MCP_CDP_PORT', '9333')}/json/version"
FLOW_MCP_PROFILE = Path(os.environ.get("FLOW_MCP_HOME", str(Path.home() / ".flow-mcp"))) / "chrome-profile"

SKILL_05_PATHS = [
    Path.home() / ".gemini" / "config" / "plugins" / "new-niche-system-maker" / "skills" / "SKILL_05_UNIFIED_FLOW_CONNECTOR_ENGINE.md",
    Path.home() / ".gemini" / "config" / "plugins" / "visual-dna-forge" / "skills" / "SKILL_05_UNIFIED_FLOW_CONNECTOR_ENGINE.md",
    Path.home() / ".gemini" / "config" / "plugins" / "faceless-prompt-studio" / "skills" / "SKILL_05_UNIFIED_FLOW_CONNECTOR_ENGINE.md",
    Path.home() / ".gemini" / "config" / "plugins" / "faceless-agency-studio" / "skills" / "SKILL_05_UNIFIED_FLOW_CONNECTOR_ENGINE.md",
    Path.home() / ".gemini" / "config" / "plugins" / "prompting-maker-system" / "skills" / "SKILL_05_UNIFIED_FLOW_CONNECTOR_ENGINE.md",
    Path.home() / ".gemini" / "config" / "plugins" / "video-editor-studio" / "skills" / "SKILL_05_UNIFIED_FLOW_CONNECTOR_ENGINE.md",
    Path(r"D:\Niche_Factory_Studio\config\system_skills\SKILL_05_UNIFIED_FLOW_CONNECTOR_ENGINE.md"),
    Path(r"D:\Skills md design\01_SYSTEM_SKILLS\SKILL_05_UNIFIED_FLOW_CONNECTOR_ENGINE.md"),
    Path(r"D:\Skills md design\visual-dna-forge\skills\SKILL_05_UNIFIED_FLOW_CONNECTOR_ENGINE.md"),
]


def _sha12(path: Path) -> str | None:
    if not path.exists():
        return None
    return hashlib.sha256(path.read_bytes()).hexdigest()[:12]


def _probe_flow_mcp(timeout_sec: float = 1.5) -> dict[str, Any]:
    installed = FLOW_MCP_ENTRY.exists()
    profile_exists = FLOW_MCP_PROFILE.exists()
    cdp_live = False
    browser_info = None
    try:
        with urllib.request.urlopen(FLOW_MCP_CDP_URL, timeout=timeout_sec) as resp:
            if resp.status == 200:
                cdp_live = True
                data = json.loads(resp.read().decode("utf-8", errors="replace"))
                browser_info = data.get("Browser")
    except Exception:
        cdp_live = False
    return {
        "installed": installed,
        "entry": str(FLOW_MCP_ENTRY),
        "profile_exists": profile_exists,
        "profile_dir": str(FLOW_MCP_PROFILE),
        "cdp_url": FLOW_MCP_CDP_URL,
        "cdp_live": cdp_live,
        "browser": browser_info,
        "ready": bool(installed and cdp_live),
    }


def run_preflight() -> dict[str, Any]:
    alerts_ru: list[str] = []

    # 1. MCP config check (flow-connector, flow, AND google-workspace-persistent!)
    mcp_fc_ok = False
    mcp_fm_ok = False
    mcp_gws_ok = False
    mcp_gws_timeout_ok = False
    mcp_fc_timeout_ok = False
    mcp_detail = "MISSING"
    if MCP_CONFIG.exists():
        try:
            cfg = json.loads(MCP_CONFIG.read_text(encoding="utf-8"))
            servers = cfg.get("mcpServers", {})
            mcp_fc_ok = "flow-connector" in servers
            mcp_fm_ok = "flow" in servers
            mcp_gws_ok = "google-workspace-persistent" in servers
            mcp_fc_timeout_ok = servers.get("flow-connector", {}).get("timeoutSeconds", 0) >= 600
            mcp_gws_timeout_ok = servers.get("google-workspace-persistent", {}).get("timeoutSeconds", 0) >= 600
            parts = []
            if mcp_fc_ok:
                parts.append("flow-connector")
            if mcp_fm_ok:
                parts.append("flow")
            if mcp_gws_ok:
                parts.append("google-workspace-persistent")
            mcp_detail = f"OK ({', '.join(parts)})" if parts else "MCP servers missing"
        except Exception as exc:
            mcp_detail = f"Invalid JSON: {exc}"
    if not mcp_fc_ok or not mcp_fm_ok or not mcp_gws_ok:
        alerts_ru.append(f"User-level MCP config check zaroori hai: {MCP_CONFIG} ({mcp_detail})")

    # 1B. Persistent Google Workspace auth check (Option A — email-switch proof!)
    gws_dir = Path.home() / ".gemini" / "google_workspace_persistent"
    gws_status: dict[str, Any] = {
        "auth_dir": str(gws_dir),
        "client_secret_present": (gws_dir / "client_secret.json").exists(),
        "token_present": (gws_dir / "token.json").exists(),
        "service_account_present": (gws_dir / "service_account.json").exists(),
        "ready": False,
        "mode": "unconfigured",
    }
    if gws_status["token_present"]:
        gws_status["ready"] = True
        gws_status["mode"] = "oauth_token"
    elif gws_status["client_secret_present"]:
        gws_status["mode"] = "awaiting_one_time_auth"
        alerts_ru.append(
            "google-workspace-persistent: client_secret.json ready hai, lekin token.json abhi banana hai "
            "(1-time auth_once.cmd chalayein)."
        )
    elif gws_status["service_account_present"]:
        gws_status["ready"] = True
        gws_status["mode"] = "service_account"
        alerts_ru.append(
            "Warning: Option B Service Account personal @gmail.com par 403 storageQuotaExceeded de sakta hai — Option A OAuth prefer karein!"
        )

    # 2. Live Flow Connector status (TIER 1A) + Open-Source flow-mcp status (TIER 1B)
    try:
        import flow_execution_router as router  # type: ignore

        flow_st = router.probe_flow_status()
        usage = router.load_daily_usage()
        flow_mcp_st = router.probe_flow_mcp_status()
    except Exception as exc:
        flow_st = {"connected": False, "tab_visible": False, "blocked": False, "plan": "unknown", "raw": str(exc)}
        usage = {}
        flow_mcp_st = _probe_flow_mcp()

    if not flow_st.get("connected") and not flow_mcp_st.get("cdp_live"):
        alerts_ru.append(
            "Tier 1A (flow-connector) aur Tier 1B (flow-mcp) dono abhi offline hain — "
            "ya to Chrome Flow tab visible karein (Pro), ya D:\\flow-mcp\\Flow Login.cmd chalayein (Free MCP), "
            "ya Tier 1C Built-In Flow Browser use karein."
        )
    elif flow_st.get("tab_hidden"):
        alerts_ru.append("Tier 1A Flow tab HIDDEN hai! Chrome Google Flow window ko samne side-by-side laayein.")
    elif flow_st.get("blocked"):
        alerts_ru.append("Tier 1A Flow access BLOCKED hai! Edge/Chrome extension permissions unblock karein.")

    # 3. SKILL_05 parity across all 6 plugins + 3 mirrors
    hashes = {str(p): _sha12(p) for p in SKILL_05_PATHS}
    unique_hashes = {h for h in hashes.values() if h}
    missing_skills = [p for p, h in hashes.items() if h is None]
    skill_parity_ok = (len(missing_skills) == 0 and len(unique_hashes) == 1)
    if not skill_parity_ok:
        alerts_ru.append(f"SKILL_05 sync mismatch/missing: missing={len(missing_skills)}, unique_hashes={len(unique_hashes)}")

    # 4. Optional Tier-3 Gemini API key (boolean ONLY — zero secret leak!)
    has_gemini_key = bool(os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY"))

    # 5. CLI tools presence (Google CLIs + gh + flow-auto + node)
    clis = {name: bool(shutil.which(name)) for name in ("gdocs", "gdrive", "gsheets", "gh", "flow-auto", "node")}

    # 6. Pending cloud sync queue
    pending_cloud = PENDING_QUEUE.exists()
    if pending_cloud:
        try:
            pending_info = json.loads(PENDING_QUEUE.read_text(encoding="utf-8"))
            rule_lbl = ", ".join(pending_info.get("rules", [])) or pending_info.get("rule_id", "UPDATE")
            alerts_ru.append(
                f"Cloud sync queue pending hai ({rule_lbl}): "
                "gdrive/gsheets sign-in hotay hi auto-push hoga!"
            )
        except Exception:
            pass

    t1a_ready = bool(flow_st.get("connected") and flow_st.get("tab_visible") and not flow_st.get("blocked") and mcp_fc_ok)
    t1b_ready = bool(flow_mcp_st.get("installed") and flow_mcp_st.get("cdp_live") and mcp_fm_ok)

    return {
        "preflight_version": "6.6",
        "ready_for_flow_tier1a": t1a_ready,
        "ready_for_flow_tier1b": t1b_ready,
        "ready_for_flow_tier1": bool(t1a_ready or t1b_ready),
        "mcp_config": {
            "path": str(MCP_CONFIG),
            "flow_connector_registered": mcp_fc_ok,
            "flow_connector_timeout_600": mcp_fc_timeout_ok,
            "flow_mcp_registered": mcp_fm_ok,
            "google_workspace_persistent_registered": mcp_gws_ok,
            "google_workspace_persistent_timeout_600": mcp_gws_timeout_ok,
            "ok": bool(mcp_fc_ok and mcp_fm_ok and mcp_gws_ok),
            "detail": mcp_detail,
        },
        "google_workspace_persistent": gws_status,
        "tier1a_flow_connector": {
            "connected": flow_st.get("connected", False),
            "tab_visible": flow_st.get("tab_visible", False),
            "blocked": flow_st.get("blocked", False),
            "plan": flow_st.get("plan", "unknown"),
            "images_used": flow_st.get("images_used"),
            "images_limit": flow_st.get("images_limit"),
            "videos_used": flow_st.get("videos_used"),
            "videos_limit": flow_st.get("videos_limit"),
            "active_jobs": flow_st.get("active_jobs", 0),
        },
        "tier1b_flow_mcp_opensource": flow_mcp_st,
        "tier1c_builtin_browser": "Antigravity Built-In Browser (flow.google.com) — co-top direct web fallback",
        "daily_usage_file": usage,
        "tier2_nano_banana": "built-in Antigravity image-generator (zero extra sign-in required)",
        "tier3_gemini_api_key_set": has_gemini_key,
        "cli_tools_found": clis,
        "skill_05_parity": {
            "ok": skill_parity_ok,
            "checked_count": len(SKILL_05_PATHS),
            "hash": next(iter(unique_hashes), None),
            "missing_count": len(missing_skills),
        },
        "pending_cloud_sync": bool(pending_cloud),
        "mandatory_agent_note": (
            "USE `google-workspace-persistent` MCP FIRST (`workspace_auth_status`, `drive_*`, `sheets_*`, `docs_*`)! "
            "Do NOT ask the user to sign in to `gdrive`/`gsheets`/`gdocs` plugins when `google_workspace_persistent.ready` is True — "
            "those built-in plugins disconnect on every Antigravity email switch by design, whereas `google-workspace-persistent` stays permanently logged in."
        ),
        "alerts_ru": alerts_ru,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Mandatory Pre-Flight Account & Triple-Flow Gate v6.6")
    ap.parse_args()
    print(json.dumps(run_preflight(), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
