"""Windows PC drive/folder/file browser and direct desktop Explorer / file opener."""

from __future__ import annotations

import os
import string
import subprocess
import sys
from pathlib import Path
from typing import Any


def _windows_drives() -> list[dict[str, str]]:
    drives: list[dict[str, str]] = []
    for letter in string.ascii_uppercase:
        root = f"{letter}:\\"
        if os.path.exists(root):
            drives.append({"name": f"Drive ({letter}:)", "path": root})
    return drives


def _quick_places() -> list[dict[str, str]]:
    home = Path.home()
    places = [
        {"name": "Desktop", "path": str(home / "Desktop")},
        {"name": "Documents", "path": str(home / "Documents")},
        {"name": "Downloads", "path": str(home / "Downloads")},
        {"name": "User Home", "path": str(home)},
    ]
    return [p for p in places if os.path.isdir(p["path"])]


def list_pc_fs(target_path: str = "", include_files: bool = True) -> dict[str, Any]:
    drives = _windows_drives()
    quick = _quick_places()
    clean = (target_path or "").strip()
    if not clean or not os.path.isdir(clean):
        return {
            "current_path": "",
            "parent_path": "",
            "quick_places": quick,
            "drives": drives,
            "folders": [],
            "files": [],
        }

    p = Path(clean).resolve()
    folders: list[dict[str, str]] = []
    files: list[dict[str, Any]] = []
    try:
        for entry in sorted(p.iterdir(), key=lambda x: x.name.lower()):
            if entry.is_dir() and not entry.name.startswith("$"):
                folders.append({"name": entry.name, "path": str(entry)})
            elif include_files and entry.is_file():
                files.append({"name": entry.name, "path": str(entry), "ext": entry.suffix.lower()})
    except PermissionError:
        pass

    parent = str(p.parent) if p.parent != p else ""
    return {
        "current_path": str(p),
        "parent_path": parent,
        "quick_places": quick,
        "drives": drives,
        "folders": folders[:200],
        "files": files[:120],
    }


def create_folder(parent_path: str, folder_name: str) -> dict[str, Any]:
    clean_name = "".join(c for c in folder_name.strip() if c not in '<>:"/\\|?*')
    if not clean_name:
        return {"ok": False, "error": "Folder name empty or invalid."}
    base = Path(parent_path.strip())
    if not base.is_dir():
        return {"ok": False, "error": f"Parent folder does not exist: {parent_path}"}
    target = base / clean_name
    target.mkdir(parents=True, exist_ok=True)
    return {"ok": True, "path": str(target)}


def open_in_explorer(target_path: str) -> dict[str, Any]:
    p = Path((target_path or "").strip())
    if not p.exists():
        cur = p
        while cur.parent != cur and not cur.exists():
            cur = cur.parent
        p = cur
    if not p.exists():
        return {"ok": False, "error": f"Path not found: {target_path}"}
    try:
        if os.name == "nt":
            if p.is_file():
                subprocess.Popen(["explorer", "/select,", str(p)])
            else:
                os.startfile(str(p))
        else:
            subprocess.Popen(["xdg-open", str(p)])
        return {"ok": True, "opened": str(p)}
    except Exception as exc:
        return {"ok": False, "error": str(exc)}


def open_file_in_windows(file_path: str) -> dict[str, Any]:
    """Open any video clip, audio, image, JSON recipe, or folder directly in Windows default app."""
    p = Path((file_path or "").strip())
    if not p.exists():
        return {"ok": False, "error": f"File/folder not found: {file_path}"}
    try:
        if os.name == "nt":
            os.startfile(str(p))
        else:
            subprocess.Popen(["xdg-open", str(p)])
        return {"ok": True, "opened": str(p)}
    except Exception as exc:
        return {"ok": False, "error": str(exc)}


def pick_folder_dialog(title: str = "Select Folder", initial_dir: str = "") -> str:
    code = (
        "import tkinter as tk; from tkinter import filedialog; "
        "r = tk.Tk(); r.withdraw(); r.attributes('-topmost', True); "
        f"p = filedialog.askdirectory(title={title!r}, initialdir={initial_dir!r} or None); "
        "print(p or '')"
    )
    res = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=180)
    return (res.stdout or "").strip()


def pick_files_dialog(title: str = "Select Any File(s)", filetypes: str = "All Files") -> list[str]:
    ft = [("All Files (*.*)", "*.*"), ("Video & Audio", "*.mp4;*.mov;*.mkv;*.webm;*.mp3;*.wav;*.m4a;*.srt;*.json")]
    code = (
        "import json, tkinter as tk; from tkinter import filedialog; "
        "r = tk.Tk(); r.withdraw(); r.attributes('-topmost', True); "
        f"paths = filedialog.askopenfilenames(title={title!r}, filetypes={ft!r}); "
        "print(json.dumps(list(paths)))"
    )
    res = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=180)
    try:
        import json

        return json.loads((res.stdout or "[]").strip() or "[]")
    except Exception:
        return []
