"""Flagship Standalone Desktop & Web Broadcast GUI for Video Editor Studio OS v10.1.

Enforces USER RULE #1 — TOP-LEVEL STRICT MODE SWITCHER with TWO COMPLETELY ISOLATED WORKSPACES:
  1. `🎬 FACELESS AUTONOMOUS MOTION STUDIO (v10.1)` — lists ONLY Faceless channels
     (CH_001..CH_016 + AST_001..003 + custom Faceless; NEVER lists Tony Baby, Anna, Robert, etc.)
  2. `🗣️ SLOW ENGLISH FAMILY STUDIO (Isolated)` — lists ONLY the 10 Slow English channels
     (Tony Baby, Anna/Naughty Daisy, Robert, Miller Baby, Watson, Jack, Carter, Andrew, Miller GvB, Husky;
      NEVER lists Born in Lore, Lost Motors, or Faceless X-Ray Code-Rescue rules!)

Also hosts an embedded local HTTP REST server serving `gui/video_editor_v10_gui.html`
so the user can work in EITHER the Native Windows Dark Broadcast App OR the Web Broadcast Studio!
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import threading
import tkinter as tk
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tkinter import filedialog, messagebox, scrolledtext, ttk
from typing import Any

STUDIO_ROOT = Path(__file__).resolve().parent
SCRIPTS_DIR = STUDIO_ROOT / "scripts"
GUI_HTML_PATH = STUDIO_ROOT / "gui" / "video_editor_v10_gui.html"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import add_editor_channel as adder  # noqa: E402
import batch_edit_queue as bqueue  # noqa: E402
import channel_registry as reg  # noqa: E402
import completed_tracker as tracker  # noqa: E402
import market_proof_updater as mpu  # noqa: E402
import media_tools as mt  # noqa: E402
import on_new_channel_added as autoplug  # noqa: E402
import pc_browser  # noqa: E402
import setup_job  # noqa: E402


def build_studio_state() -> dict[str, Any]:
    adder.register_extra_ast_channels(dry_run=False)
    all_ch = list(reg.load_all_channels().values())
    fl_ch = [c for c in all_ch if c.get("workflow_type") == "faceless"]
    se_ch = [c for c in all_ch if c.get("workflow_type") == "slow_english"]

    skills_dir = STUDIO_ROOT / "channel_edit_skills"
    edit_skills = [
        {"file": f.name, "path": str(f), "size_kb": round(f.stat().st_size / 1024, 1)}
        for f in (sorted(skills_dir.glob("*_EDIT_SKILL.md")) if skills_dir.is_dir() else [])
    ]

    def _j(p: Path) -> Any:
        if p.is_file():
            try:
                return json.loads(p.read_text(encoding="utf-8"))
            except Exception:
                pass
        return {}

    vault_raw = _j(STUDIO_ROOT / "skills_vault" / "VAULT_INDEX.json")
    raw_sk = vault_raw.get("skills", []) if isinstance(vault_raw, dict) else []
    vault_skills = raw_sk if isinstance(raw_sk, list) else [dict(v, skill_id=k) for k, v in raw_sk.items()]

    cat_raw = _j(STUDIO_ROOT / "motion_templates_v10" / "CATALOG_40_TEMPLATES.json")
    raw_tp = cat_raw.get("templates", []) if isinstance(cat_raw, dict) else []
    templates_v10 = raw_tp if isinstance(raw_tp, list) else [dict(v, template_id=k) for k, v in raw_tp.items()]

    evo_p = STUDIO_ROOT / "memory" / "daily_editor_evolution_log.md"
    evo_tail = "\n".join(evo_p.read_text(encoding="utf-8", errors="ignore").splitlines()[-25:]) if evo_p.is_file() else ""
    db_cfg = _j(STUDIO_ROOT / "database" / "editor_db_config.json")

    return {
        "version": "10.1.0",
        "studio_root": str(STUDIO_ROOT),
        "ffmpeg_path": mt.find_ffmpeg(),
        "config": reg.load_editor_config(),
        "channels": all_ch,
        "faceless_channels": fl_ch,
        "slow_english_channels": se_ch,
        "batch_queue": bqueue.get_queue_status(),
        "edit_skills": edit_skills,
        "vault_skills": vault_skills,
        "templates_v10": templates_v10,
        "evolution_log_tail": evo_tail,
        "editor_db_config": db_cfg,
        "completed_summary": tracker.get_today_summary(STUDIO_ROOT),
    }


class _BroadcastRestHandler(BaseHTTPRequestHandler):
    def log_message(self, fmt: str, *args: Any) -> None:
        return

    def _send_json(self, data: dict[str, Any], status: int = 200) -> None:
        raw = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:
        if self.path in ("/", "/index.html", "/video_editor_v10_gui.html"):
            html = GUI_HTML_PATH.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html)))
            self.end_headers()
            self.wfile.write(html)
            return
        if self.path == "/api/state":
            self._send_json(build_studio_state())
            return
        self._send_json({"error": "Not found"}, 404)

    def do_POST(self) -> None:
        length = int(self.headers.get("Content-Length") or 0)
        body = json.loads(self.rfile.read(length).decode("utf-8") or "{}") if length else {}
        try:
            if self.path == "/api/pick-folder":
                chosen = pc_browser.pick_folder_dialog(initial_dir=body.get("initial_dir", ""))
                self._send_json({"path": chosen})
                return
            if self.path == "/api/pick-file":
                paths = pc_browser.pick_files_dialog()
                self._send_json({"path": paths[0] if paths else ""})
                return
            if self.path == "/api/mcp-tool":
                tname = str(body.get("name") or "")
                targs = body.get("arguments") or {}
                if tname == "get_studio_state":
                    self._send_json(build_studio_state())
                elif tname == "set_workspace_mode":
                    wf = reg.normalize_workflow_type(targs.get("workflow_type", "faceless"), strict=True)
                    cfg = reg.save_editor_config({"active_workspace_mode": wf})
                    self._send_json({"active_workspace_mode": wf, "config": cfg, "state": build_studio_state()})
                elif tname == "pick_windows_folder":
                    chosen = pc_browser.pick_folder_dialog(title=targs.get("title", "Select Folder"), initial_dir=targs.get("initial_dir", ""))
                    self._send_json({"path": chosen})
                elif tname == "pick_windows_files":
                    paths = pc_browser.pick_files_dialog(title=targs.get("title", "Select File"))
                    self._send_json({"paths": paths})
                elif tname == "open_pc_folder":
                    self._send_json(pc_browser.open_in_explorer(targs.get("path", "")))
                elif tname == "open_pc_file":
                    self._send_json(pc_browser.open_file_in_windows(targs.get("path", "")))
                elif tname == "scan_multi_video_root":
                    self._send_json(setup_job.scan_multi_video_root(targs.get("root_dir", ""), default_channel_key=targs.get("default_channel_key", "born_in_lore")))
                elif tname == "save_editor_settings":
                    updates = {k: v for k, v in targs.items() if v}
                    cfg = reg.save_editor_config(updates)
                    self._send_json({"config": cfg, "state": build_studio_state()})
                elif tname == "setup_editor_job":
                    items = targs.get("items") or []
                    for it in items:
                        reg.assert_workflow_isolation(it.get("channel_key", "robert"), it.get("workflow_type") or it.get("niche", "faceless"))
                    job = setup_job.create_editor_job(items, use_swarm=bool(targs.get("use_swarm", False)), local_root=targs.get("local_root", ""))
                    self._send_json({"job": job, "state": build_studio_state()})
                elif tname == "manage_batch_queue":
                    act = str(targs.get("action") or "status").lower()
                    if act == "add":
                        res = bqueue.add_job(
                            channel=targs.get("channel", ""),
                            workflow_type=targs.get("workflow", ""),
                            title=targs.get("title", ""),
                            clips_dir=targs.get("clips_dir", ""),
                            vo_audio=targs.get("vo_audio", ""),
                            ref_video=targs.get("ref_video", ""),
                            fps=int(targs.get("fps") or 30),
                            resolution=targs.get("resolution", "1080p"),
                        )
                    elif act in ("run", "resume"):
                        res = bqueue.run_queue(resume=(act == "resume"), dry_run=bool(targs.get("dry_run", False)))
                    elif act == "clear":
                        res = bqueue.clear_queue()
                    else:
                        res = bqueue.get_queue_status()
                    self._send_json({"batch": res, "state": build_studio_state()})
                elif tname == "auto_plug_channel":
                    extra = [x.strip() for x in str(targs.get("extra_needs") or "").split(",") if x.strip()]
                    dry = bool(targs.get("dry_run", False))
                    res = autoplug.run_auto_plug(
                        channel_slug=targs.get("channel_slug", ""),
                        channel_name=targs.get("channel_name", ""),
                        workflow=targs.get("workflow", "faceless"),
                        ref=targs.get("ref", ""),
                        extra_needs=extra,
                        skip_cloud=dry,
                        dry_run=dry,
                    )
                    self._send_json({"auto_plug": res, "state": build_studio_state()})
                elif tname == "run_market_proof_check":
                    res = mpu.run_updater(mode=targs.get("mode", "check_only"))
                    self._send_json({"updater": res, "state": build_studio_state()})
                else:
                    self._send_json({"error": f"Unsupported tool {tname}"}, 400)
                return
            if self.path == "/api/setup-job":
                items = body.get("items") or ([body["item"]] if body.get("item") else [])
                for it in items:
                    reg.assert_workflow_isolation(it.get("channel_key", "robert"), it.get("workflow_type") or it.get("niche", "faceless"))
                job = setup_job.create_editor_job(items, use_swarm=False)
                self._send_json({"ok": True, "job": job, "state": build_studio_state()})
                return
            if self.path == "/api/batch":
                act = str(body.get("action") or "status").lower()
                if act == "add":
                    res = bqueue.add_job(
                        channel=body.get("channel", ""),
                        workflow_type=body.get("workflow", ""),
                        title=body.get("title", ""),
                        clips_dir=body.get("clips_dir", ""),
                        vo_audio=body.get("vo_audio", ""),
                        ref_video=body.get("ref_video", ""),
                        fps=int(body.get("fps") or 30),
                        resolution=body.get("resolution", "1080p"),
                    )
                elif act in ("run", "resume"):
                    res = bqueue.run_queue(resume=(act == "resume"), dry_run=bool(body.get("dry_run", False)))
                elif act == "clear":
                    res = bqueue.clear_queue()
                else:
                    res = bqueue.get_queue_status()
                self._send_json({"ok": True, "batch": res, "state": build_studio_state()})
                return
            if self.path == "/api/autoplug":
                extra = [x.strip() for x in str(body.get("extra_needs") or "").split(",") if x.strip()]
                dry = bool(body.get("dry_run", False))
                res = autoplug.run_auto_plug(
                    channel_slug=body.get("channel_slug", ""),
                    channel_name=body.get("channel_name", ""),
                    workflow=body.get("workflow", "faceless"),
                    ref=body.get("ref", ""),
                    ast_style=body.get("ast_style", ""),
                    palette=body.get("palette", ""),
                    extra_needs=extra,
                    skip_cloud=dry,
                    dry_run=dry,
                )
                self._send_json({"ok": True, "auto_plug": res, "state": build_studio_state()})
                return
            if self.path == "/api/market-proof":
                mode = str(body.get("mode") or "check_only")
                res = mpu.run_updater(mode=mode)
                self._send_json({"ok": True, "updater": res, "state": build_studio_state()})
                return
            self._send_json({"error": f"Unknown endpoint {self.path}"}, 404)
        except Exception as exc:
            self._send_json({"ok": False, "error": str(exc)}, 400)


def start_local_web_bridge(port: int = 0) -> tuple[ThreadingHTTPServer, str]:
    srv = ThreadingHTTPServer(("127.0.0.1", port), _BroadcastRestHandler)
    actual_port = srv.server_address[1]
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    return srv, f"http://127.0.0.1:{actual_port}/"


class VideoEditorV10DesktopApp:
    def __init__(self, root: tk.Tk, web_url: str) -> None:
        self.root = root
        self.web_url = web_url
        self.root.title("Video Editor Studio OS v10.1 — Strict Dual-Mode Autonomous Broadcast Studio")
        self.root.geometry("1320x860")
        self.root.minsize(1080, 720)
        self.root.configure(bg="#070b14")

        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass
        style.configure("TFrame", background="#0f172a")
        style.configure("Card.TFrame", background="#131c31", relief="solid", borderwidth=1)
        style.configure("TLabel", background="#131c31", foreground="#f8fafc", font=("Segoe UI", 10))
        style.configure("Section.TLabel", background="#131c31", foreground="#34d399", font=("Segoe UI", 10, "bold"))
        style.configure("TButton", font=("Segoe UI", 9, "bold"), padding=6)
        style.configure("TNotebook", background="#070b14", borderwidth=0)
        style.configure("TNotebook.Tab", background="#1e293b", foreground="#cbd5e1", padding=(14, 7), font=("Segoe UI", 10, "bold"))
        style.map("TNotebook.Tab", background=[("selected", "#10b981")], foreground=[("selected", "#04130e")])

        self.state_data = build_studio_state()
        self.active_mode = tk.StringVar(value="faceless")
        self.var_channel = tk.StringVar()
        self.var_title = tk.StringVar(value="Episode_01")
        self.var_clips = tk.StringVar()
        self.var_vo = tk.StringVar()
        self.var_ref = tk.StringVar()
        self.var_res = tk.StringVar(value="1080p")
        self.var_fps = tk.StringVar(value="30")
        self.var_ap_wf = tk.StringVar(value="faceless")
        self.var_ap_name = tk.StringVar()
        self.var_ap_slug = tk.StringVar()
        self.var_ap_ref = tk.StringVar()
        self.var_ap_palette = tk.StringVar(value="#0F172A,#334155,#D97706")
        self.var_ap_needs = tk.StringVar()
        self.var_status = tk.StringVar(value=f"v10.1 Ready | Live Web Studio: {self.web_url}")
        self._filtered_channels: list[dict[str, Any]] = []

        self._build_layout()
        self._switch_mode("faceless")

    def _build_layout(self) -> None:
        hdr = tk.Frame(self.root, bg="#0f172a", padx=16, pady=10)
        hdr.pack(fill="x")
        tk.Label(hdr, text="🎬 Video Editor Studio OS v10.1 — Autonomous Motion & Self-Evolving Broadcast Studio", bg="#0f172a", fg="#f8fafc", font=("Segoe UI", 14, "bold")).pack(side="left")
        tk.Button(hdr, text="🌐 Open Full Broadcast HTML GUI", bg="#10b981", fg="#04130e", font=("Segoe UI", 9, "bold"), relief="flat", padx=12, pady=5, command=lambda: webbrowser.open(self.web_url)).pack(side="right")

        # TOP-LEVEL STRICT MODE SWITCHER
        sw = tk.Frame(self.root, bg="#131c31", padx=14, pady=10, highlightbackground="#10b981", highlightthickness=1)
        sw.pack(fill="x", padx=12, pady=(8, 4))
        tk.Label(sw, text="🛡️ TOP-LEVEL STRICT WORKSPACE SWITCHER (ZERO CROSS-CHANNEL MIXING):", bg="#131c31", fg="#94a3b8", font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 6))
        btn_row = tk.Frame(sw, bg="#131c31")
        btn_row.pack(fill="x")
        self.btn_fl = tk.Button(
            btn_row,
            text="🎬 FACELESS AUTONOMOUS MOTION STUDIO (v10.1) — CH_001..014 + AST_001..003 ONLY",
            font=("Segoe UI", 10, "bold"),
            padx=14,
            pady=7,
            relief="flat",
            command=lambda: self._switch_mode("faceless"),
        )
        self.btn_fl.pack(side="left", expand=True, fill="x", padx=(0, 6))
        self.btn_se = tk.Button(
            btn_row,
            text="🗣️ SLOW ENGLISH FAMILY STUDIO (Isolated) — 10 Family/Baby Channels ONLY (0.15s Buffer)",
            font=("Segoe UI", 10, "bold"),
            padx=14,
            pady=7,
            relief="flat",
            command=lambda: self._switch_mode("slow_english"),
        )
        self.btn_se.pack(side="left", expand=True, fill="x")
        self.lbl_law = tk.Label(sw, text="", bg="#131c31", fg="#34d399", font=("Segoe UI", 9, "bold"), anchor="w")
        self.lbl_law.pack(fill="x", pady=(6, 0))

        self.nb = ttk.Notebook(self.root)
        self.nb.pack(fill="both", expand=True, padx=12, pady=6)
        self.t1 = ttk.Frame(self.nb, padding=12)
        self.t2 = ttk.Frame(self.nb, padding=12)
        self.t3 = ttk.Frame(self.nb, padding=12)
        self.t4 = ttk.Frame(self.nb, padding=12)
        self.nb.add(self.t1, text="[1. Single Video Edit]")
        self.nb.add(self.t2, text="[2. Multi-Video Batch Queue]")
        self.nb.add(self.t3, text="[3. ⚡ Auto-Plug / + Add New Channel]")
        self.nb.add(self.t4, text="[4. Channels, Vault & Daily Evolution]")

        self._build_t1()
        self._build_t2()
        self._build_t3()
        self._build_t4()

        sbar = tk.Frame(self.root, bg="#0f172a", padx=14, pady=5)
        sbar.pack(fill="x", side="bottom")
        tk.Label(sbar, textvariable=self.var_status, bg="#0f172a", fg="#cbd5e1", font=("Segoe UI", 9)).pack(side="left")

    def _build_t1(self) -> None:
        card = ttk.Frame(self.t1, style="Card.TFrame", padding=14)
        card.pack(fill="both", expand=True)
        self.lbl_t1_hdr = ttk.Label(card, text="SINGLE VIDEO EDIT", style="Section.TLabel")
        self.lbl_t1_hdr.pack(anchor="w", pady=(0, 8))

        ttk.Label(card, text="Isolated Workspace Channel:").pack(anchor="w")
        self.cb_ch = ttk.Combobox(card, textvariable=self.var_channel, state="readonly", font=("Segoe UI", 10))
        self.cb_ch.pack(fill="x", pady=4)

        ttk.Label(card, text="Episode / Video Title:").pack(anchor="w")
        ttk.Entry(card, textvariable=self.var_title).pack(fill="x", pady=4)

        ttk.Label(card, text="Worker Clips Folder * (SC_001..SC_N):").pack(anchor="w")
        r_cl = ttk.Frame(card, style="Card.TFrame")
        r_cl.pack(fill="x", pady=3)
        ttk.Entry(r_cl, textvariable=self.var_clips).pack(side="left", fill="x", expand=True, padx=(0, 6))
        ttk.Button(r_cl, text="Browse Folder", command=lambda: self._pick_dir(self.var_clips)).pack(side="left")

        self.vo_frame = ttk.Frame(card, style="Card.TFrame")
        self.vo_frame.pack(fill="x", pady=4)
        ttk.Label(self.vo_frame, text="External Voiceover Audio (Faceless >0.45s Silence Trim):").pack(anchor="w")
        r_vo = ttk.Frame(self.vo_frame, style="Card.TFrame")
        r_vo.pack(fill="x")
        ttk.Entry(r_vo, textvariable=self.var_vo).pack(side="left", fill="x", expand=True, padx=(0, 6))
        ttk.Button(r_vo, text="Browse VO", command=lambda: self._pick_file(self.var_vo)).pack(side="left")

        btns = ttk.Frame(card, style="Card.TFrame")
        btns.pack(fill="x", pady=10)
        ttk.Button(btns, text="⚡ Lock active_job.json & Copy Chat Prompt", command=self._lock_single).pack(side="left", padx=(0, 8))
        ttk.Button(btns, text="➕ Send to Multi-Video Batch Queue", command=self._send_to_batch).pack(side="left")

        self.txt_t1 = scrolledtext.ScrolledText(card, height=11, bg="#050811", fg="#cbd5e1", font=("Consolas", 9))
        self.txt_t1.pack(fill="both", expand=True)

    def _build_t2(self) -> None:
        card = ttk.Frame(self.t2, style="Card.TFrame", padding=14)
        card.pack(fill="both", expand=True)
        ttk.Label(card, text="MULTI-VIDEO CRASH-SAFE BATCH QUEUE (batch_edit_queue.py)", style="Section.TLabel").pack(anchor="w")
        btns = ttk.Frame(card, style="Card.TFrame")
        btns.pack(fill="x", pady=8)
        ttk.Button(btns, text="▶ Run Queue", command=lambda: self._batch_op("run", False)).pack(side="left", padx=(0, 6))
        ttk.Button(btns, text="🔄 Crash-Safe Resume", command=lambda: self._batch_op("resume", False)).pack(side="left", padx=(0, 6))
        ttk.Button(btns, text="🧪 Dry-Run Verify", command=lambda: self._batch_op("run", True)).pack(side="left", padx=(0, 6))
        ttk.Button(btns, text="🗑 Clear Queue", command=lambda: self._batch_op("clear", False)).pack(side="left")

        self.tree_batch = ttk.Treeview(card, columns=("id", "channel", "badge", "title", "status"), show="headings", height=9)
        for col, w in (("id", 130), ("channel", 250), ("badge", 170), ("title", 200), ("status", 120)):
            self.tree_batch.heading(col, text=col.upper())
            self.tree_batch.column(col, width=w)
        self.tree_batch.pack(fill="x", pady=6)
        self.txt_t2 = scrolledtext.ScrolledText(card, height=9, bg="#050811", fg="#cbd5e1", font=("Consolas", 9))
        self.txt_t2.pack(fill="both", expand=True)

    def _build_t3(self) -> None:
        card = ttk.Frame(self.t3, style="Card.TFrame", padding=14)
        card.pack(fill="both", expand=True)
        ttk.Label(card, text="⚡ AUTO-PLUG NEW CHANNEL (on_new_channel_added.py + 5-Gate auto_skill_resolver.py)", style="Section.TLabel").pack(anchor="w")
        ttk.Label(card, text="Target Isolated Workflow (faceless / slow_english):").pack(anchor="w", pady=(6, 2))
        ttk.Combobox(card, textvariable=self.var_ap_wf, values=["faceless", "slow_english"], state="readonly").pack(fill="x")
        ttk.Label(card, text="New Channel Name:").pack(anchor="w", pady=(6, 2))
        ttk.Entry(card, textvariable=self.var_ap_name).pack(fill="x")
        ttk.Label(card, text="Channel Slug (--channel):").pack(anchor="w", pady=(6, 2))
        ttk.Entry(card, textvariable=self.var_ap_slug).pack(fill="x")
        ttk.Label(card, text="Reference MP4 or YouTube URL (--ref):").pack(anchor="w", pady=(6, 2))
        r_ref = ttk.Frame(card, style="Card.TFrame")
        r_ref.pack(fill="x")
        ttk.Entry(r_ref, textvariable=self.var_ap_ref).pack(side="left", fill="x", expand=True, padx=(0, 6))
        ttk.Button(r_ref, text="Pick MP4", command=lambda: self._pick_file(self.var_ap_ref)).pack(side="left")
        ttk.Label(card, text="2+1 Brand Hex Palette (#primary,#secondary,#accent):").pack(anchor="w", pady=(6, 2))
        ttk.Entry(card, textvariable=self.var_ap_palette).pack(fill="x")
        ttk.Label(card, text="Optional Extra Graphic/Editing Capabilities (--extra-needs):").pack(anchor="w", pady=(6, 2))
        ttk.Entry(card, textvariable=self.var_ap_needs).pack(fill="x")

        btns = ttk.Frame(card, style="Card.TFrame")
        btns.pack(fill="x", pady=10)
        ttk.Button(btns, text="🧪 Dry-Run 5-Gate Preview (--dry-run)", command=lambda: self._run_autoplug(True)).pack(side="left", padx=(0, 8))
        ttk.Button(btns, text="⚡ Auto-Plug & Sync to VIDEO_EDITOR_MASTER_DB", command=lambda: self._run_autoplug(False)).pack(side="left")

        self.txt_t3 = scrolledtext.ScrolledText(card, height=10, bg="#050811", fg="#cbd5e1", font=("Consolas", 9))
        self.txt_t3.pack(fill="both", expand=True)

    def _build_t4(self) -> None:
        card = ttk.Frame(self.t4, style="Card.TFrame", padding=14)
        card.pack(fill="both", expand=True)
        ttk.Label(card, text="CHANNELS, 5-GATE VAULT, 40+ TEMPLATES & MARKET-PROOF AUTO-UPDATER", style="Section.TLabel").pack(anchor="w")
        btns = ttk.Frame(card, style="Card.TFrame")
        btns.pack(fill="x", pady=8)
        ttk.Button(btns, text="🌐 Market-Proof Update Check (--check-only)", command=lambda: self._run_updater("check_only")).pack(side="left", padx=(0, 6))
        ttk.Button(btns, text="🛡️ Apply Safe Update (Snapshot + Rollback)", command=lambda: self._run_updater("apply_safe")).pack(side="left", padx=(0, 6))
        ttk.Button(btns, text="📊 Open VIDEO_EDITOR_MASTER_DB Sheet", command=self._open_cloud_sheet).pack(side="left", padx=(0, 6))
        ttk.Button(btns, text="📘 Open VIDEO_EDITOR_MASTER_BIBLE Doc", command=self._open_cloud_doc).pack(side="left")

        self.txt_t4 = scrolledtext.ScrolledText(card, height=22, bg="#050811", fg="#cbd5e1", font=("Consolas", 9))
        self.txt_t4.pack(fill="both", expand=True)
        self._refresh_t4_summary()

    def _switch_mode(self, mode: str) -> None:
        wf = "slow_english" if mode == "slow_english" else "faceless"
        self.active_mode.set(wf)
        self.var_ap_wf.set(wf)
        is_fl = wf == "faceless"
        self.btn_fl.configure(bg="#10b981" if is_fl else "#1e293b", fg="#04130e" if is_fl else "#cbd5e1")
        self.btn_se.configure(bg="#0ea5e9" if not is_fl else "#1e293b", fg="#031525" if not is_fl else "#cbd5e1")
        self.lbl_law.configure(
            text=(
                "🔒 Faceless v10.1 Active: Lists ONLY Faceless channels. >0.45s VO trim, AST_* LUTs, 25-35% 40+ Templates & 7-Gate Code-Rescue ON."
                if is_fl
                else "🛡️ Slow English Isolated Active: Lists ONLY 10 Slow English channels. 0.15s Dialogue Buffer & Family Lip-Sync Protected. 0% Faceless X-Ray."
            ),
            fg="#34d399" if is_fl else "#38bdf8",
        )
        self.lbl_t1_hdr.configure(
            text="🎬 SINGLE VIDEO EDIT — FACELESS AUTONOMOUS MOTION STUDIO (v10.1)" if is_fl else "🗣️ SINGLE VIDEO EDIT — SLOW ENGLISH FAMILY STUDIO (ISOLATED)"
        )
        if is_fl:
            self.vo_frame.pack(fill="x", pady=4)
        else:
            self.vo_frame.pack_forget()

        self.state_data = build_studio_state()
        self._filtered_channels = self.state_data["faceless_channels"] if is_fl else self.state_data["slow_english_channels"]
        self.cb_ch["values"] = [c["name"] for c in self._filtered_channels]
        if self._filtered_channels:
            self.cb_ch.current(0)
        self._refresh_batch_tree()

    def _current_ch(self) -> dict[str, Any]:
        idx = self.cb_ch.current()
        return self._filtered_channels[idx] if 0 <= idx < len(self._filtered_channels) else self._filtered_channels[0]

    def _pick_dir(self, var: tk.StringVar) -> None:
        p = filedialog.askdirectory(initialdir=var.get() or None)
        if p:
            var.set(p)

    def _pick_file(self, var: tk.StringVar) -> None:
        p = filedialog.askopenfilename()
        if p:
            var.set(p)

    def _lock_single(self) -> None:
        ch = self._current_ch()
        clips = self.var_clips.get().strip()
        if not clips:
            messagebox.showerror("Clips Folder Required", "Select a valid Worker Clips folder first.")
            return
        wf = self.active_mode.get()
        reg.assert_workflow_isolation(ch["key"], wf)
        job = setup_job.create_editor_job([{
            "channel_key": ch["key"],
            "workflow_type": wf,
            "niche": wf,
            "video_title": self.var_title.get().strip() or "Episode_01",
            "clips_dir": clips,
            "vo_audio_path": self.var_vo.get().strip() if wf == "faceless" else "",
            "reference_video_path": self.var_ref.get().strip(),
            "fps": int(self.var_fps.get() or 30),
            "resolution": self.var_res.get(),
        }])
        self.root.clipboard_clear()
        self.root.clipboard_append(job["master_chat_prompt"])
        self.txt_t1.delete("1.0", "end")
        self.txt_t1.insert("1.0", job["master_chat_prompt"])
        messagebox.showinfo("Job Locked", "active_job.json locked & chat command copied to clipboard!")

    def _send_to_batch(self) -> None:
        ch = self._current_ch()
        wf = self.active_mode.get()
        res = bqueue.add_job(
            channel=ch["key"],
            workflow_type=wf,
            title=self.var_title.get().strip() or "Episode_01",
            clips_dir=self.var_clips.get().strip(),
            vo_audio=self.var_vo.get().strip() if wf == "faceless" else "",
            fps=int(self.var_fps.get() or 30),
            resolution=self.var_res.get(),
        )
        self._refresh_batch_tree()
        self.nb.select(1)
        self.txt_t2.delete("1.0", "end")
        self.txt_t2.insert("1.0", json.dumps(res, indent=2))

    def _refresh_batch_tree(self) -> None:
        bq = bqueue.get_queue_status()
        for row in self.tree_batch.get_children():
            self.tree_batch.delete(row)
        for j in bq.get("jobs", []):
            cp = (bq.get("checkpoints") or {}).get(j["job_id"], {})
            self.tree_batch.insert("", "end", values=(j["job_id"], j["channel_name"], j["workflow_badge"], j["video_title"], cp.get("status", j["status"])))

    def _batch_op(self, action: str, dry: bool) -> None:
        if action == "clear":
            res = bqueue.clear_queue()
        else:
            res = bqueue.run_queue(resume=(action == "resume"), dry_run=dry)
        self._refresh_batch_tree()
        self.txt_t2.delete("1.0", "end")
        self.txt_t2.insert("1.0", json.dumps(res, indent=2))

    def _run_autoplug(self, dry: bool) -> None:
        name = self.var_ap_name.get().strip()
        slug = self.var_ap_slug.get().strip() or name
        if not slug:
            messagebox.showerror("Channel Name Required", "Enter a channel name or slug.")
            return
        extra = [x.strip() for x in self.var_ap_needs.get().split(",") if x.strip()]
        res = autoplug.run_auto_plug(
            channel_slug=slug,
            channel_name=name or slug,
            workflow=self.var_ap_wf.get(),
            ref=self.var_ap_ref.get().strip(),
            palette=self.var_ap_palette.get().strip(),
            extra_needs=extra,
            skip_cloud=dry,
            dry_run=dry,
        )
        self.txt_t3.delete("1.0", "end")
        self.txt_t3.insert("1.0", json.dumps(res, indent=2))
        if not dry:
            self._switch_mode(self.active_mode.get())
            self._refresh_t4_summary()

    def _run_updater(self, mode: str) -> None:
        res = mpu.run_updater(mode=mode)
        self.txt_t4.delete("1.0", "end")
        self.txt_t4.insert("1.0", json.dumps(res, indent=2))

    def _refresh_t4_summary(self) -> None:
        s = build_studio_state()
        summary = {
            "version": s["version"],
            "faceless_channels_count": len(s["faceless_channels"]),
            "slow_english_channels_count": len(s["slow_english_channels"]),
            "edit_skills_md_count": len(s["edit_skills"]),
            "vault_skills_count": len(s["vault_skills"]),
            "templates_v10_count": len(s["templates_v10"]),
            "video_editor_master_sheet": (s["editor_db_config"].get("video_editor_master_sheet") or {}).get("url"),
            "video_editor_master_bible_doc": (s["editor_db_config"].get("video_editor_master_bible_doc") or {}).get("url"),
        }
        self.txt_t4.delete("1.0", "end")
        self.txt_t4.insert("1.0", json.dumps(summary, indent=2) + "\n\n=== DAILY EVOLUTION LOG ===\n" + (s["evolution_log_tail"] or "(Ready)"))

    def _open_cloud_sheet(self) -> None:
        url = ((self.state_data.get("editor_db_config") or {}).get("video_editor_master_sheet") or {}).get(
            "url", "https://docs.google.com/spreadsheets/d/1IHxjdex4POFsbPDDnEEXLmyQdcJ9k_8zd0PmAUnEgVk/edit"
        )
        webbrowser.open(url)

    def _open_cloud_doc(self) -> None:
        url = ((self.state_data.get("editor_db_config") or {}).get("video_editor_master_bible_doc") or {}).get(
            "url", "https://docs.google.com/document/d/1XX0VcsdPSSGYRQWB0Z6PA0mOEe0pLpjb_AP7TX2rC7w/edit"
        )
        webbrowser.open(url)


def main() -> int:
    ap = argparse.ArgumentParser(description="Video Editor Studio OS v10.1 Desktop & Broadcast Web GUI")
    ap.add_argument("--dump-state", action="store_true", help="Print isolated v10.1 JSON state and exit")
    ap.add_argument("--web-only", action="store_true", help="Serve gui/video_editor_v10_gui.html on localhost and open browser")
    ap.add_argument("--port", type=int, default=0, help="Optional port for local broadcast web bridge")
    args = ap.parse_args()

    if args.dump_state:
        st = build_studio_state()
        print(json.dumps({
            "version": st["version"],
            "faceless_keys": [c["key"] for c in st["faceless_channels"]],
            "slow_english_keys": [c["key"] for c in st["slow_english_channels"]],
            "overlap": sorted({c["key"] for c in st["faceless_channels"]} & {c["key"] for c in st["slow_english_channels"]}),
            "edit_skills_count": len(st["edit_skills"]),
            "vault_skills_count": len(st["vault_skills"]),
            "templates_v10_count": len(st["templates_v10"]),
            "sheet_url": (st["editor_db_config"].get("video_editor_master_sheet") or {}).get("url"),
            "bible_doc_url": (st["editor_db_config"].get("video_editor_master_bible_doc") or {}).get("url"),
        }, indent=2))
        return 0

    srv, url = start_local_web_bridge(port=args.port)
    if args.web_only:
        print(f"Serving Video Editor Studio v10.1 Web GUI at {url} (Ctrl+C to stop)")
        webbrowser.open(url)
        try:
            threading.Event().wait()
        except KeyboardInterrupt:
            srv.shutdown()
        return 0

    root = tk.Tk()
    VideoEditorV10DesktopApp(root, web_url=url)
    root.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
