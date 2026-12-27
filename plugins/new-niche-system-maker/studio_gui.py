"""Lightweight Zero-API Launcher for Niche System Maker v5.1 GUI."""

from __future__ import annotations

import base64
import json
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ICON_PATH = ROOT / "assets" / "niche_system_maker_icon.png"
GUI_PATH = ROOT / "gui" / "niche_maker_gui.html"
NF_ROOT = Path(r"D:\Niche_Factory_Studio") if Path("D:\\").exists() else (Path.home() / "Niche_Factory_Studio")


def build_status_snapshot() -> dict:
    niche_dir = NF_ROOT / "niches"
    channels = []
    if niche_dir.exists():
        for d in sorted(niche_dir.iterdir()):
            if d.is_dir() and d.name not in {"_TEMPLATE", "__pycache__"}:
                spec_p = d / "CHANNEL_MASTER_SPEC.json"
                id_p = d / "CHANNEL_IDENTITY.json"
                eb_p = d / "EDIT_BLUEPRINT.json"
                if spec_p.exists() or id_p.exists():
                    meta = json.loads(spec_p.read_text(encoding="utf-8")) if spec_p.exists() else {}
                    ident = json.loads(id_p.read_text(encoding="utf-8")) if id_p.exists() else {}
                    channels.append({
                        "channel_id": meta.get("channel_id", ident.get("channel_id", "")),
                        "slug": d.name,
                        "name": meta.get("channel_name", ident.get("channel_name", d.name)),
                        "ypp_score": ident.get("ypp_score", 0),
                        "risk": ident.get("ypp_risk_level", "UNKNOWN"),
                        "has_blueprint": eb_p.exists(),
                    })
    icon_b64 = ""
    if ICON_PATH.exists():
        icon_b64 = "data:image/png;base64," + base64.b64encode(ICON_PATH.read_bytes()).decode("ascii")
    return {"channels": channels, "count": len(channels), "icon_b64": icon_b64}


def main() -> None:
    snap = build_status_snapshot()
    if GUI_PATH.exists():
        html = GUI_PATH.read_text(encoding="utf-8")
        if snap["icon_b64"] and "__ICON_B64__" in html:
            html = html.replace("__ICON_B64__", snap["icon_b64"])
        out = ROOT / "gui" / "niche_maker_live.html"
        html = html.replace("/*__CHANNELS_JSON__*/[]", json.dumps(snap["channels"], ensure_ascii=False))
        out.write_text(html, encoding="utf-8")
        print(f"Opened Niche System Maker v5.1 GUI ({snap['count']} channels): {out}")
        webbrowser.open(out.as_uri())
    else:
        print(f"GUI template missing: {GUI_PATH}")


if __name__ == "__main__":
    main()
