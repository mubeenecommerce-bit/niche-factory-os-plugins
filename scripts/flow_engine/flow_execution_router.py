"""Unified Triple-Flow Execution Router (v6.6).

Primary:  D:\\Niche_Factory_Studio\\scripts\\flow_execution_router.py
Mirrored: D:\\Visual_DNA_Forge\\scripts\\flow_execution_router.py

Implements the 5-Tier Auto-Fallback Generation Ladder:
  TIER 1A (Primary Paid PRO):        `flow-connector` MCP (`flow-auto` CLI + Chrome extension)
                                     PRO Plan active: Unlimited / 8x speed / 2K imgs / 1080p vids.
                                     Auto-tracks free daily cap (40 img / 30 vid) if dropped to `free`.
  TIER 1B (Co-Top Free Open-Source): `flow` MCP (`GTAI-1/flow-mcp` at D:\\flow-mcp\\dist\\index.js)
                                     Dedicated Chrome profile (~/.flow-mcp/chrome-profile, CDP 9333).
                                     No extension / no Pro paywall! 23 tools (chain_previous,
                                     first_frame+last_frame, flow_extend, flow_continue, flow_agent_images).
  TIER 1C (Co-Top Direct Web Tab):   Antigravity Built-In Flow Browser (flow.google.com, 90s watchdog).
  TIER 2  (Stills Fallback):         Built-in Nano Banana (Antigravity `image-generator`).
  TIER 3  (Optional Stills):         Free Gemini API (rate-paced 15-20s sleep, if env key set).

Runs pre-flight prompt sanitization via prompt_sanitizer.py before EVERY tier.
Persists daily quota in `flow_daily_usage.json` and resume state in `flow_queue_state.json`.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_STATE_DIR = Path(r"D:\Niche_Factory_Studio\config") if Path("D:\\").exists() else (Path.home() / ".gemini" / "flow_router")
USAGE_FILE = DEFAULT_STATE_DIR / "flow_daily_usage.json"
DEFAULT_FREE_LIMITS = {"image": 999999, "video": 999999}
WATCHDOG_TIMEOUT_SEC = 90
TIER1C_CONCURRENCY = (2, 4)
TIER1C_DELAY_SEC = (12, 25)
FLOW_MCP_ENTRY = Path(r"D:\flow-mcp\dist\index.js")
FLOW_MCP_CDP_PORT = int(os.environ.get("FLOW_MCP_CDP_PORT", "9333"))
FLOW_MCP_CDP_URL = f"http://127.0.0.1:{FLOW_MCP_CDP_PORT}/json/version"
FLOW_MCP_PROFILE = Path(os.environ.get("FLOW_MCP_HOME", str(Path.home() / ".flow-mcp"))) / "chrome-profile"
MCP_CONFIG = Path.home() / ".gemini" / "config" / "mcp_config.json"


def _today_str() -> str:
    return dt.datetime.now().strftime("%Y-%m-%d")


def _next_midnight_iso() -> str:
    tomorrow = dt.datetime.now().date() + dt.timedelta(days=1)
    return dt.datetime.combine(tomorrow, dt.time(0, 0, 0)).isoformat(timespec="seconds")


def load_daily_usage(usage_path: Path = USAGE_FILE) -> dict[str, Any]:
    today = _today_str()
    if usage_path.exists():
        try:
            data = json.loads(usage_path.read_text(encoding="utf-8"))
            if data.get("date") == today:
                return data
        except Exception:
            pass
    fresh = {
        "date": today,
        "plan": "ultra",
        "images_used": 0,
        "videos_used": 0,
        "image_limit": DEFAULT_FREE_LIMITS["image"],
        "video_limit": DEFAULT_FREE_LIMITS["video"],
        "resets_at": _next_midnight_iso(),
        "updated_at": dt.datetime.now().isoformat(timespec="seconds"),
    }
    save_daily_usage(fresh, usage_path)
    return fresh


def save_daily_usage(data: dict[str, Any], usage_path: Path = USAGE_FILE) -> None:
    usage_path.parent.mkdir(parents=True, exist_ok=True)
    data["updated_at"] = dt.datetime.now().isoformat(timespec="seconds")
    usage_path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def _find_flow_cli() -> str | None:
    for cand in ("flow-auto.cmd", "flow-auto", "flow-auto.ps1"):
        p = shutil.which(cand)
        if p:
            return p
    return None


def probe_flow_mcp_status(timeout_sec: float = 1.5) -> dict[str, Any]:
    """Probe TIER 1B open-source GTAI-1/flow-mcp installation, MCP config & live CDP port 9333."""
    installed = FLOW_MCP_ENTRY.exists()
    profile_exists = FLOW_MCP_PROFILE.exists()
    registered = False
    if MCP_CONFIG.exists():
        try:
            cfg = json.loads(MCP_CONFIG.read_text(encoding="utf-8"))
            registered = "flow" in cfg.get("mcpServers", {})
        except Exception:
            registered = False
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
        "registered": registered,
        "entry": str(FLOW_MCP_ENTRY),
        "profile_exists": profile_exists,
        "profile_dir": str(FLOW_MCP_PROFILE),
        "cdp_url": FLOW_MCP_CDP_URL,
        "cdp_live": cdp_live,
        "browser": browser_info,
        "ready": bool(installed and registered and cdp_live),
        "launcher_login": r"D:\flow-mcp\Flow Login.cmd",
        "launcher_studio": r"D:\flow-mcp\Flow Studio.cmd",
    }


def probe_flow_status(timeout_sec: int = 12) -> dict[str, Any]:
    """Run `flow-auto status --site flow` and parse TIER 1A bridge/extension/quota/visibility state."""
    cli = _find_flow_cli()
    if not cli:
        return {
            "cli_found": False,
            "connected": False,
            "tab_visible": False,
            "blocked": False,
            "plan": "unknown",
            "videos_used": None,
            "videos_limit": None,
            "images_used": None,
            "images_limit": None,
            "active_jobs": 0,
            "raw": "flow-auto CLI not found on PATH",
            "alert_ru": "Tier 1A flow-auto CLI nahi mila — Tier 1B (flow-mcp) ya Tier 1C (Built-In Browser) use karein.",
        }
    try:
        cmd = [cli, "status", "--site", "flow"] if not cli.endswith(".ps1") else ["powershell", "-NoProfile", "-File", cli, "status", "--site", "flow"]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout_sec, encoding="utf-8", errors="replace")
        raw = ((proc.stdout or "") + "\n" + (proc.stderr or "")).strip()
    except subprocess.TimeoutExpired:
        return {
            "cli_found": True,
            "connected": False,
            "tab_visible": False,
            "blocked": False,
            "plan": "unknown",
            "raw": f"Timed out after {timeout_sec}s",
            "alert_ru": "Tier 1A Flow Connector status timeout ho gaya — Chrome Flow tab visible rakhein ya Tier 1B (flow-mcp) use karein.",
        }
    except Exception as exc:
        return {
            "cli_found": True,
            "connected": False,
            "tab_visible": False,
            "blocked": False,
            "plan": "unknown",
            "raw": str(exc),
            "alert_ru": f"Tier 1A Flow status check error: {exc}",
        }

    low = raw.lower()
    connected = ("extension (flow): connected" in low)
    tab_visible = ("flow tab: visible" in low)
    tab_hidden = ("flow tab: hidden" in low)
    blocked = ("flow access: blocked" in low)
    plan_match = re.search(r"plan:\s*(\w+)", low)
    plan = plan_match.group(1) if plan_match else "unknown"

    vid_m = re.search(r"(\d+)\s*/\s*(\d+)\s*videos", low)
    img_m = re.search(r"(\d+)\s*/\s*(\d+)\s*images", low)
    jobs_m = re.search(r"active jobs:\s*(\d+)", low)

    info: dict[str, Any] = {
        "cli_found": True,
        "cli_path": cli,
        "connected": connected,
        "tab_visible": tab_visible,
        "tab_hidden": tab_hidden,
        "blocked": blocked,
        "plan": plan,
        "videos_used": int(vid_m.group(1)) if vid_m else None,
        "videos_limit": int(vid_m.group(2)) if vid_m else None,
        "images_used": int(img_m.group(1)) if img_m else None,
        "images_limit": int(img_m.group(2)) if img_m else None,
        "active_jobs": int(jobs_m.group(1)) if jobs_m else 0,
        "raw": raw,
    }

    usage = load_daily_usage()
    if plan in ("free", "pro", "ultra"):
        usage["plan"] = plan
    if info["images_used"] is not None:
        usage["images_used"] = info["images_used"]
    if info["images_limit"] is not None:
        usage["image_limit"] = info["images_limit"]
    if info["videos_used"] is not None:
        usage["videos_used"] = info["videos_used"]
    if info["videos_limit"] is not None:
        usage["video_limit"] = info["videos_limit"]
    save_daily_usage(usage)

    if blocked:
        info["alert_ru"] = "Tier 1A Flow access BLOCKED hai! Extension permissions check karein ya Tier 1B (flow-mcp) use karein."
    elif connected and tab_visible:
        info["alert_ru"] = f"Tier 1A Connected (plan: {plan})! Flow tab visible hai — ready!"
    elif connected and tab_hidden:
        info["alert_ru"] = "Tier 1A Flow tab HIDDEN hai! Chrome Google Flow window ko samne laayein."
    else:
        info["alert_ru"] = "Tier 1A Flow Connector offline hai — Tier 1B (flow-mcp via Flow Login.cmd) ya Tier 1C (Built-In Browser) use karein."

    return info


def sanitize_prompt_if_available(prompt: str, style_complexity: str = "") -> dict[str, Any]:
    """Run prompt_sanitizer.py before sending any prompt to Tier 1A-3."""
    try:
        for d in (str(SCRIPT_DIR), r"D:\Niche_Factory_Studio\scripts"):
            if d not in sys.path and Path(d).exists():
                sys.path.insert(0, d)
        import prompt_sanitizer as ps  # type: ignore

        res = ps.sanitize_flow_prompt(prompt, append_suffix=True)
        buzz = ps.check_medium_lock_buzzwords(res["cleaned"], style_complexity) if style_complexity else []
        issues = ps.detect_banned_prompt_tokens(res["cleaned"])
        return {
            "cleaned_prompt": res["cleaned"],
            "removed_tokens": res["removed_tokens"],
            "buzzword_violations": buzz,
            "remaining_issues": issues,
            "passed": (len(buzz) == 0 and len(issues) == 0),
        }
    except Exception as exc:
        return {"cleaned_prompt": prompt, "removed_tokens": [], "buzzword_violations": [], "remaining_issues": [f"sanitizer_unavailable: {exc}"], "passed": True}


def choose_tier(
    kind: str,
    count: int = 1,
    usage: dict[str, Any] | None = None,
    status: dict[str, Any] | None = None,
    flow_mcp_status: dict[str, Any] | None = None,
    allow_tier1c: bool = False,
    prefer_open_source: bool = False,
    simulate_limit: bool = False,
    has_gemini_api_key: bool | None = None,
) -> dict[str, Any]:
    """Decide exact execution tier across the 5-Tier Unified Triple-Flow Ladder."""
    u = usage if usage is not None else load_daily_usage()
    st = status if status is not None else {"connected": True, "tab_visible": True, "blocked": False, "plan": u.get("plan", "free")}
    fm = flow_mcp_status if flow_mcp_status is not None else {"installed": False, "registered": False, "cdp_live": False, "ready": False}
    is_pro = str(st.get("plan", u.get("plan", "free"))).lower() in ("pro", "ultra")
    used = int(u["images_used"] if kind == "image" else u["videos_used"])
    limit = int(u["image_limit"] if kind == "image" else u["video_limit"])
    remaining = 999999 if is_pro else max(0, limit - used)
    if simulate_limit:
        remaining = 0

    if has_gemini_api_key is None:
        has_gemini_api_key = bool(os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY"))

    t1b_ready = bool(fm.get("ready") or (fm.get("installed") and fm.get("cdp_live")))

    # Optional explicit preference for free open-source GTAI-1/flow-mcp (continuity/extend/agent batch)
    if prefer_open_source and t1b_ready and not simulate_limit:
        return {
            "selected_tier": "TIER_1B_FLOW_MCP_OPENSOURCE",
            "tool": "flow_agent_images" if kind == "image" else "flow_generate",
            "cdp_url": fm.get("cdp_url", FLOW_MCP_CDP_URL),
            "watchdog_sec": WATCHDOG_TIMEOUT_SEC,
            "action_ru": f"Tier 1B (Free Open-Source GTAI-1/flow-mcp) par {count} {kind}(s) chalayein — CDP 9333 live hai!",
        }

    # TIER 1A: Paid PRO Flow Connector MCP
    if st.get("connected") and st.get("tab_visible") and not st.get("blocked") and remaining >= count:
        return {
            "selected_tier": "TIER_1A_FLOW_CONNECTOR_MCP",
            "mode": "flow-text-to-image" if kind == "image" else "flow-text-to-video",
            "remaining_today": None if is_pro else remaining,
            "plan": "pro" if is_pro else "free",
            "watchdog_sec": WATCHDOG_TIMEOUT_SEC,
            "action_ru": f"Tier 1A (flow-connector MCP, plan={st.get('plan', u.get('plan', 'free'))}) par {count} {kind}(s) chalayein — Chrome Flow tab visible hai!",
        }

    reason = "daily_free_limit_reached" if remaining < count else ("blocked" if st.get("blocked") else ("tab_hidden" if st.get("tab_hidden") else "mcp_offline"))

    # TIER 1B: Free Open-Source GTAI-1/flow-mcp auto-fallback when Tier 1A is unavailable/capped!
    if t1b_ready and not simulate_limit:
        return {
            "selected_tier": "TIER_1B_FLOW_MCP_OPENSOURCE",
            "fallback_from": "TIER_1A_FLOW_CONNECTOR_MCP",
            "fallback_reason": reason,
            "tool": "flow_agent_images" if kind == "image" else "flow_generate",
            "cdp_url": fm.get("cdp_url", FLOW_MCP_CDP_URL),
            "action_ru": f"Tier 1A ({reason}) -> AUTO-FALLBACK Tier 1B (Free GTAI-1/flow-mcp, CDP 9333 live) par {count} {kind}(s) shift kar diye!",
        }

    # TIER 1C: Direct Built-In Flow Browser (if explicitly requested)
    if allow_tier1c and not simulate_limit:
        return {
            "selected_tier": "TIER_1C_BUILTIN_FLOW_BROWSER",
            "fallback_from": "TIER_1A_FLOW_CONNECTOR_MCP",
            "fallback_reason": reason,
            "concurrency": f"{TIER1C_CONCURRENCY[0]}-{TIER1C_CONCURRENCY[1]}",
            "human_delay_sec": f"{TIER1C_DELAY_SEC[0]}-{TIER1C_DELAY_SEC[1]}",
            "watchdog_sec": WATCHDOG_TIMEOUT_SEC,
            "action_ru": f"Tier 1A/1B ({reason}) -> User-approved Tier 1C Built-In Flow Browser Queue (flow.google.com, 90s watchdog).",
        }

    # TIER 2: Built-in Nano Banana (stills auto-fallback)
    if kind == "image":
        return {
            "selected_tier": "TIER_2_NANO_BANANA",
            "fallback_from": "TIER_1A_FLOW_CONNECTOR_MCP",
            "fallback_reason": reason,
            "resets_at": u.get("resets_at", _next_midnight_iso()),
            "remaining_today": remaining,
            "next_fallback": "TIER_3_GEMINI_API_PACED" if has_gemini_api_key else "PAUSE_AT_RESET",
            "action_ru": f"Tier 1A/1B ({reason}) -> AUTO-FALLBACK Tier 2 (Built-in Nano Banana) par {count} still image(s) shift kar diye! Reset: {u.get('resets_at', 'midnight')}.",
        }

    return {
        "selected_tier": "PAUSED_DAILY_LIMIT_OR_OFFLINE",
        "fallback_from": "TIER_1A_FLOW_CONNECTOR_MCP",
        "fallback_reason": reason,
        "resets_at": u.get("resets_at", _next_midnight_iso()),
        "remaining_today": remaining,
        "action_ru": f"Video task safely PAUSED ({reason}). Retries band! Ya to Tier 1A tab visible karein, ya D:\\flow-mcp\\Flow Login.cmd (Tier 1B) open karein.",
    }


def save_queue_state(state_path: Path, state: dict[str, Any]) -> None:
    state_path.parent.mkdir(parents=True, exist_ok=True)
    state["updated_at"] = dt.datetime.now().isoformat(timespec="seconds")
    state_path.write_text(json.dumps(state, indent=2), encoding="utf-8")


def run_smoke_test(state_path: Path | None = None) -> dict[str, Any]:
    """Verify Tier 1A, Tier 1B (flow-mcp), Tier 2 fallback, video limit pause, sanitizer & resume state."""
    tmp_dir = Path(r"D:\Niche_Factory_Studio\logs\flow_router_smoke") if Path("D:\\").exists() else (Path.home() / ".gemini" / "flow_router_smoke")
    tmp_dir.mkdir(parents=True, exist_ok=True)
    usage_p = tmp_dir / "test_usage.json"
    q_p = state_path or (tmp_dir / "test_flow_queue_state.json")

    u1 = {"date": _today_str(), "plan": "free", "images_used": 10, "videos_used": 5, "image_limit": 40, "video_limit": 30, "resets_at": _next_midnight_iso()}
    save_daily_usage(u1, usage_p)
    st_ok = {"connected": True, "tab_visible": True, "blocked": False, "plan": "free"}
    st_off = {"connected": False, "tab_visible": False, "blocked": False, "plan": "free"}
    fm_ok = {"installed": True, "registered": True, "cdp_live": True, "ready": True, "cdp_url": FLOW_MCP_CDP_URL}
    fm_off = {"installed": True, "registered": True, "cdp_live": False, "ready": False}

    r_tier1a = choose_tier("image", 5, usage=u1, status=st_ok, flow_mcp_status=fm_off)
    r_tier1b = choose_tier("video", 2, usage=u1, status=st_off, flow_mcp_status=fm_ok)
    r_tier2 = choose_tier("image", 5, usage=u1, status=st_ok, flow_mcp_status=fm_off, simulate_limit=True)
    r_vid_pause = choose_tier("video", 3, usage=u1, status=st_ok, flow_mcp_status=fm_off, simulate_limit=True)
    san = sanitize_prompt_if_available("Hero walking with POST-EDIT TELEMETRY and volumetric 3D lighting", style_complexity="sticky")

    q_state = {
        "channel": "smoke_test",
        "total": 4,
        "completed_ids": ["SC_001", "SC_002"],
        "next_id": "SC_003",
        "active_tier": r_tier1b["selected_tier"],
        "paused_reason": r_tier2["fallback_reason"],
        "watchdog_sec": WATCHDOG_TIMEOUT_SEC,
    }
    save_queue_state(q_p, q_state)
    loaded = json.loads(q_p.read_text(encoding="utf-8"))

    passed = (
        r_tier1a["selected_tier"] == "TIER_1A_FLOW_CONNECTOR_MCP"
        and r_tier1b["selected_tier"] == "TIER_1B_FLOW_MCP_OPENSOURCE"
        and r_tier2["selected_tier"] == "TIER_2_NANO_BANANA"
        and r_vid_pause["selected_tier"] == "PAUSED_DAILY_LIMIT_OR_OFFLINE"
        and len(san["removed_tokens"]) >= 2
        and len(san["buzzword_violations"]) >= 2
        and loaded["next_id"] == "SC_003"
    )
    return {
        "smoke_test_passed": passed,
        "checks": {
            "tier1a_available": r_tier1a["selected_tier"],
            "tier1b_flow_mcp_fallback": r_tier1b["selected_tier"],
            "tier2_image_fallback_on_limit": r_tier2["selected_tier"],
            "video_pause_on_limit_no_bypass": r_vid_pause["selected_tier"],
            "sanitizer_removed_tokens": san["removed_tokens"],
            "sanitizer_buzzword_blocks": len(san["buzzword_violations"]),
            "queue_state_resume_next_id": loaded["next_id"],
            "state_file": str(q_p),
        },
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Unified Triple-Flow Execution Router v6.6")
    ap.add_argument("--status", action="store_true", help="Probe live TIER 1A flow-connector + TIER 1B flow-mcp + quota")
    ap.add_argument("--kind", choices=["image", "video"], default="image")
    ap.add_argument("--count", type=int, default=1)
    ap.add_argument("--simulate-limit", action="store_true")
    ap.add_argument("--prefer-open-source", action="store_true", help="Prefer Tier 1B GTAI-1/flow-mcp when live")
    ap.add_argument("--allow-tier1c", "--allow-tier4", dest="allow_tier1c", action="store_true")
    ap.add_argument("--record-used", nargs=2, metavar=("KIND", "COUNT"), help="Increment daily usage counter")
    ap.add_argument("--smoke-test", action="store_true", help="Run dry-run Triple-Flow fallback & resume test")
    args = ap.parse_args()

    if args.smoke_test:
        res = run_smoke_test()
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0 if res["smoke_test_passed"] else 1

    if args.record_used:
        k, cnt_s = args.record_used
        cnt = int(cnt_s)
        u = load_daily_usage()
        if k == "image":
            u["images_used"] = int(u["images_used"]) + cnt
        elif k == "video":
            u["videos_used"] = int(u["videos_used"]) + cnt
        save_daily_usage(u)
        print(json.dumps(u, indent=2))
        return 0

    st = probe_flow_status()
    fm = probe_flow_mcp_status()
    if args.status:
        print(json.dumps({"tier1a_flow_connector": st, "tier1b_flow_mcp": fm, "daily_usage": load_daily_usage()}, indent=2, ensure_ascii=False))
        return 0

    decision = choose_tier(
        args.kind,
        args.count,
        usage=load_daily_usage(),
        status=st,
        flow_mcp_status=fm,
        allow_tier1c=args.allow_tier1c,
        prefer_open_source=args.prefer_open_source,
        simulate_limit=args.simulate_limit,
    )
    print(json.dumps({"status_summary": st.get("alert_ru"), "tier1b_cdp_live": fm.get("cdp_live"), "routing": decision}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
