"""Hybrid Transparent Motion Overlay Renderer (Playwright + FFmpeg Alpha Channel).

Laws (guides/motion_graphics_guide.md):
  - NEVER render the full 12-20 min video in HTML.
  - Render ONLY the 2.5s-6.5s (or persistent ocean_depth_meter <=12s) overlays as
    transparent alpha-channel clips (.webm VP9 yuva420p default, or .mov ProRes 4444).
  - Supports deterministic frame-by-frame capture at 1920x1080 @ 30fps via window.__setTime(t).
  - Includes validate_motion_overlays() QC gate & render_30s_sample() approval preview!
"""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
STUDIO_ROOT = SCRIPT_DIR.parent
TEMPLATES_DIR = STUDIO_ROOT / "motion_templates"
MANIFEST_FILE = TEMPLATES_DIR / "manifest.json"
RENDERER_HTML = TEMPLATES_DIR / "renderer.html"

if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import media_tools as mt  # noqa: E402

CHANNEL_TO_THEME: dict[str, str] = {
    "born_in_lore": "borninlore",
    "deep_dive_2d": "borninlore",
    "beyond_the_blue": "beyondblue",
    "depth_theory": "beyondblue",
    "the_opening": "the_opening",
    "fatally_curious": "the_opening",
    "forgotten_fleet": "forgotten_fleet",
}


def load_manifest() -> dict[str, Any]:
    if MANIFEST_FILE.is_file():
        return json.loads(MANIFEST_FILE.read_text(encoding="utf-8"))
    return {"templates": {}}


def resolve_theme(channel_key: str, niche: str = "faceless") -> str:
    if niche == "slow_english":
        return "slow_english"
    return CHANNEL_TO_THEME.get(channel_key, "borninlore")


def validate_motion_overlays(overlays: list[dict[str, Any]], niche: str = "faceless") -> dict[str, Any]:
    """Check Section 9 QC caps: word-count, duration, density, and Slow English isolation."""
    manifest = load_manifest()
    tpls = manifest.get("templates", {})
    warnings: list[str] = []
    valid_items: list[dict[str, Any]] = []

    sorted_ov = sorted(overlays or [], key=lambda x: float(x.get("start_sec", 0.0)))
    last_end_t = -999.0
    last_start_t = -999.0

    for ov in sorted_ov:
        ov_id = str(ov.get("id") or f"mg_{len(valid_items)+1:02d}")
        tpl = str(ov.get("template") or "")
        spec = tpls.get(tpl)
        if not spec:
            warnings.append(f"{ov_id}: Unknown template '{tpl}' skipped.")
            continue

        if niche == "slow_english" and not spec.get("allowed_slow_english", False):
            warnings.append(f"{ov_id}: Template '{tpl}' blocked in slow_english niche (only vocab_popup_card/chapter_title allowed).")
            continue

        dur = float(ov.get("duration_sec") or spec.get("default_duration", 3.5))
        min_d = float(spec.get("min_duration", 2.0))
        max_d = float(spec.get("max_duration", 8.0))
        if dur < min_d:
            warnings.append(f"{ov_id}: Duration {dur}s < {min_d}s clamped to {min_d}s.")
            dur = min_d
        elif dur > max_d:
            warnings.append(f"{ov_id}: Duration {dur}s > {max_d}s clamped to {max_d}s.")
            dur = max_d

        start_s = max(0.0, float(ov.get("start_sec") or 0.0))
        in_hook = start_s < 30.0
        min_gap = 5.0 if in_hook else 8.0
        if start_s - last_start_t < min_gap:
            warnings.append(f"{ov_id}: Dropped due to anti-clutter cap ({start_s - last_start_t:.1f}s < {min_gap}s from previous overlay).")
            continue

        data = dict(ov.get("data") or {})
        # Enforce word-count caps
        if "title" in data and spec.get("max_title_words"):
            words = str(data["title"]).split()
            if len(words) > int(spec["max_title_words"]):
                warnings.append(f"{ov_id}: Title trimmed from {len(words)} to {spec['max_title_words']} words.")
                data["title"] = " ".join(words[: int(spec["max_title_words"])])
        if "label" in data and spec.get("max_label_words"):
            words = str(data["label"]).split()
            if len(words) > int(spec["max_label_words"]):
                data["label"] = " ".join(words[: int(spec["max_label_words"])])
        if "quote_text" in data and spec.get("max_quote_words"):
            words = str(data["quote_text"]).split()
            if len(words) > int(spec["max_quote_words"]):
                warnings.append(f"{ov_id}: Quote trimmed from {len(words)} to {spec['max_quote_words']} words.")
                data["quote_text"] = " ".join(words[: int(spec["max_quote_words"])])
        if "rows" in data and isinstance(data["rows"], list):
            max_r = int(spec.get("max_rows", 4))
            max_vw = int(spec.get("max_value_words", 4))
            data["rows"] = [
                {"k": str(r.get("k", ""))[:22], "v": " ".join(str(r.get("v", "")).split()[:max_vw])}
                for r in data["rows"][:max_r]
            ]

        clean_ov = {
            **ov,
            "id": ov_id,
            "template": tpl,
            "theme": str(ov.get("theme") or resolve_theme(ov.get("channel_key", ""), niche)),
            "start_sec": round(start_s, 3),
            "duration_sec": round(dur, 3),
            "sfx": str(ov.get("sfx") or spec.get("sfx", "")),
            "sfx_volume_db": float(ov.get("sfx_volume_db", spec.get("sfx_volume_db", -17.0))),
            "sfx_offset_sec": float(ov.get("sfx_offset_sec", spec.get("sfx_offset_sec", 0.0))),
            "data": data,
        }
        valid_items.append(clean_ov)
        last_start_t = start_s
        last_end_t = max(last_end_t, start_s + dur)

    return {
        "ok": True,
        "valid_overlays": valid_items,
        "dropped_or_adjusted": len(warnings),
        "warnings": warnings,
    }


def _launch_browser(pw: Any):
    """Prefer installed Chrome or Edge so zero extra browser download is needed."""
    for opts in (
        {"headless": True, "channel": "chrome", "args": ["--disable-gpu-sandbox", "--no-sandbox"]},
        {"headless": True, "channel": "msedge", "args": ["--disable-gpu-sandbox", "--no-sandbox"]},
        {"headless": True, "args": ["--disable-gpu-sandbox", "--no-sandbox"]},
    ):
        try:
            return pw.chromium.launch(**opts)
        except Exception:
            continue
    raise RuntimeError("No Chromium/Chrome/Edge browser found for Playwright motion overlay rendering.")


def _capture_overlay_frames(
    browser: Any,
    overlay_spec: dict[str, Any],
    frames_dir: Path,
    fps: int,
    width: int,
    height: int,
    preview_png: str | Path | None = None,
) -> int:
    """Render all frames for one overlay using a reused Chromium instance + document.fonts.ready lock."""
    dur = max(0.5, float(overlay_spec.get("duration_sec", 3.5)))
    total_frames = max(1, int(round(dur * fps)))
    file_url = RENDERER_HTML.resolve().as_uri()
    page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
    try:
        page.goto(file_url, wait_until="load")
        page.evaluate("(spec) => window.__loadOverlay(spec)", overlay_spec)
        # Flaw #5 Fix: ALWAYS wait for document.fonts.ready before capturing frame 0 (zero Arial/Times fallback!)
        page.evaluate("() => (document.fonts && document.fonts.ready) ? document.fonts.ready.then(() => true) : true")
        mid_idx = max(0, int(total_frames * 0.45))
        for i in range(total_frames):
            t_sec = i / float(fps)
            page.evaluate("(t) => window.__setTime(t)", t_sec)
            f_path = frames_dir / f"f_{i:05d}.png"
            page.screenshot(path=str(f_path), omit_background=True)
            if preview_png and i == mid_idx:
                Path(preview_png).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f_path, preview_png)
    finally:
        page.close()
    return total_frames


def render_overlay_clip(
    overlay_spec: dict[str, Any],
    output_path: str | Path,
    fps: int = 30,
    width: int = 1920,
    height: int = 1080,
    codec: str = "webm",
    preview_png: str | Path | None = None,
    _browser: Any = None,
) -> dict[str, Any]:
    """Render a single transparent alpha overlay clip (.webm VP9 yuva420p or .mov ProRes 4444)."""
    out_p = Path(output_path)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    dur = max(0.5, float(overlay_spec.get("duration_sec", 3.5)))
    ffmpeg = mt.find_ffmpeg()
    frames_dir = Path(tempfile.mkdtemp(prefix="ve_mg_"))

    try:
        if _browser is not None:
            total_frames = _capture_overlay_frames(_browser, overlay_spec, frames_dir, fps, width, height, preview_png)
        else:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as pw:
                browser = _launch_browser(pw)
                try:
                    total_frames = _capture_overlay_frames(browser, overlay_spec, frames_dir, fps, width, height, preview_png)
                finally:
                    browser.close()

        pattern = str(frames_dir / "f_%05d.png")
        if codec.lower() in ("mov", "prores"):
            cmd = [
                ffmpeg, "-y", "-framerate", str(fps), "-i", pattern,
                "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le",
                "-an", str(out_p),
            ]
        else:
            cmd = [
                ffmpeg, "-y", "-framerate", str(fps), "-i", pattern,
                "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "26",
                "-auto-alt-ref", "0", "-deadline", "good", "-cpu-used", "3",
                "-an", str(out_p),
            ]
        res = mt.run_proc(cmd, timeout=300)
        if res.returncode != 0 or not out_p.is_file():
            raise RuntimeError(f"FFmpeg alpha encode failed for {overlay_spec.get('id')}: {res.stderr[-500:]}")

        return {
            "ok": True,
            "id": overlay_spec.get("id", ""),
            "template": overlay_spec.get("template", ""),
            "overlay_path": str(out_p),
            "preview_png": str(preview_png) if preview_png else "",
            "frames": total_frames,
            "duration_sec": round(dur, 3),
            "fps": fps,
            "codec": codec,
            "fonts_ready_locked": True,
            "size_kb": round(out_p.stat().st_size / 1024.0, 1),
        }
    finally:
        shutil.rmtree(frames_dir, ignore_errors=True)


def render_recipe_overlays(
    recipe: dict[str, Any],
    overlays_dir: str | Path,
    fps: int = 30,
    codec: str = "webm",
    max_end_sec: float | None = None,
) -> list[dict[str, Any]]:
    """Render all overlays using a SINGLE reused Chromium instance (prevents RAM leak on 40-60 overlays!)."""
    out_dir = Path(overlays_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    ext = ".mov" if codec.lower() in ("mov", "prores") else ".webm"
    targets = [
        ov for ov in recipe.get("motion_overlays", [])
        if max_end_sec is None or float(ov.get("start_sec", 0.0)) < max_end_sec
    ]
    if not targets:
        return []
    from playwright.sync_api import sync_playwright
    rendered: list[dict[str, Any]] = []
    with sync_playwright() as pw:
        browser = _launch_browser(pw)
        try:
            for ov in targets:
                ov_id = str(ov.get("id") or f"mg_{len(rendered)+1:02d}")
                clip_p = out_dir / f"{ov_id}_{ov.get('template', 'ov')}{ext}"
                prev_p = out_dir / f"{ov_id}_preview.png"
                r = render_overlay_clip(ov, clip_p, fps=fps, codec=codec, preview_png=prev_p, _browser=browser)
                if r.get("ok"):
                    ov["rendered_path"] = str(clip_p)
                    ov["preview_png"] = str(prev_p)
                    rendered.append({**ov, **r})
        finally:
            browser.close()
    return rendered


def render_30s_sample(
    base_mp4: str | Path,
    recipe_or_path: dict[str, Any] | str | Path,
    output_sample_mp4: str | Path,
    sample_sec: float = 30.0,
    codec: str = "webm",
) -> dict[str, Any]:
    """Mandatory 30-second sample preview gate with composited transparent overlays & SFX."""
    if isinstance(recipe_or_path, (str, Path)):
        recipe = json.loads(Path(recipe_or_path).read_text(encoding="utf-8"))
    else:
        recipe = dict(recipe_or_path)

    base_p = Path(base_mp4)
    out_p = Path(output_sample_mp4)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    ov_dir = out_p.parent / f"_sample_mg_{out_p.stem}"
    ffmpeg = mt.find_ffmpeg()

    rendered = render_recipe_overlays(recipe, ov_dir, fps=30, codec=codec, max_end_sec=sample_sec)
    info = mt.probe_media_summary(base_p)
    dur = min(sample_sec, float(info.get("duration") or sample_sec))

    cmd = [ffmpeg, "-y", "-t", f"{dur:.3f}", "-i", str(base_p)]
    for ov in rendered:
        rp_ov = ov["rendered_path"]
        if str(rp_ov).lower().endswith(".webm"):
            cmd.extend(["-c:v", "libvpx-vp9"])
        cmd.extend(["-i", rp_ov])

    fc: list[str] = []
    cur_v = "0:v"
    for i, ov in enumerate(rendered, start=1):
        st = max(0.0, float(ov["start_sec"]))
        en = min(dur, st + float(ov["duration_sec"]))
        ov_lbl = f"ov{i}"
        out_lbl = f"mv{i}"
        fc.append(f"[{i}:v]setpts=PTS+{st:.3f}/TB[{ov_lbl}]")
        fc.append(f"[{cur_v}][{ov_lbl}]overlay=eof_action=pass:enable='between(t,{st:.3f},{en:.3f})'[{out_lbl}]")
        cur_v = out_lbl

    if rendered:
        cmd.extend(["-filter_complex", ";".join(fc), "-map", f"[{cur_v}]", "-map", "0:a?"])
        cmd.extend(["-c:v", "libx264", "-preset", "fast", "-crf", "18", "-c:a", "copy", "-movflags", "+faststart", str(out_p)])
    else:
        cmd.extend(["-c", "copy", str(out_p)])

    res = mt.run_proc(cmd, timeout=300)
    if res.returncode != 0 or not out_p.is_file():
        raise RuntimeError(f"30s sample composite failed: {res.stderr[-500:]}")

    return {
        "ok": True,
        "sample_mp4": str(out_p),
        "sample_duration_sec": round(dur, 2),
        "overlays_included": len(rendered),
        "previews": [r["preview_png"] for r in rendered if r.get("preview_png")],
    }
