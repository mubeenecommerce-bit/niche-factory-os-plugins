"""PC Hardware GPU FFmpeg Encoder Selector & Safe Auto-Cache Cleaner.

Works on ANY Windows/team PC (Intel QuickSync QSV, NVIDIA NVENC, AMD AMF,
Windows MediaFoundation, or CPU libx264 fallback).

Safety Rules (STRICT):
  - Default mode scans safely (dry-run). Deletion ONLY runs with --clean.
  - NEVER touches: raw clips, final exports, channel packs, memory/, token.json,
    client_secret.json, .env, flow-mcp profiles, OR uv's warm colab-mcp cache
    unless --include-uv is explicitly supplied.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

# Candidate hardware encoders ordered by typical quality/speed ROI on PCs
ENCODER_CANDIDATES: list[dict[str, Any]] = [
    {
        "name": "h264_nvenc",
        "label": "NVIDIA NVENC (Hardware H.264)",
        "ff_args": ["-c:v", "h264_nvenc", "-preset", "p4", "-rc", "vbr", "-cq", "20", "-b:v", "0", "-pix_fmt", "yuv420p"],
        "test_args": ["-c:v", "h264_nvenc", "-preset", "p4"],
    },
    {
        "name": "h264_qsv",
        "label": "Intel QuickSync QSV (Hardware H.264)",
        "ff_args": ["-c:v", "h264_qsv", "-preset", "medium", "-global_quality", "20", "-look_ahead", "0", "-pix_fmt", "nv12"],
        "test_args": ["-c:v", "h264_qsv", "-preset", "fast"],
    },
    {
        "name": "h264_amf",
        "label": "AMD AMF (Hardware H.264)",
        "ff_args": ["-c:v", "h264_amf", "-quality", "balanced", "-rc", "cqp", "-qp_i", "20", "-qp_p", "22", "-pix_fmt", "nv12"],
        "test_args": ["-c:v", "h264_amf", "-quality", "speed"],
    },
    {
        "name": "h264_mf",
        "label": "Windows MediaFoundation (Hardware/OS H.264)",
        "ff_args": ["-c:v", "h264_mf", "-rate_control", "quality", "-quality", "80", "-pix_fmt", "nv12"],
        "test_args": ["-c:v", "h264_mf"],
    },
    {
        "name": "libx264",
        "label": "CPU libx264 (Universal Fallback)",
        "ff_args": ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p"],
        "test_args": ["-c:v", "libx264", "-preset", "ultrafast"],
    },
]

EDITOR_ROOT = Path.home() / ".gemini" / "config" / "plugins" / "video-editor-studio"
CACHE_PROTECTED_SUBSTRINGS = (
    "token.json",
    "client_secret.json",
    "service_account.json",
    ".env",
    "chrome-profile",
    "channel_edit_skills",
    "channels",
    "memory",
    "database",
    "final",
    "exports",
)


def _detect_gpu_names() -> list[str]:
    try:
        r = subprocess.run(
            ["powershell", "-NoProfile", "-Command", "(Get-CimInstance Win32_VideoController).Name"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        if r.returncode == 0:
            return [ln.strip() for ln in r.stdout.splitlines() if ln.strip()]
    except Exception:
        pass
    return []


def _test_encoder(enc: dict[str, Any], duration: float = 1.0, size: str = "1280x720") -> dict[str, Any]:
    cmd = [
        "ffmpeg", "-hide_banner", "-loglevel", "error",
        "-f", "lavfi", "-i", f"testsrc2=duration={duration}:size={size}:rate=30",
        *enc["test_args"],
        "-f", "null", "-",
    ]
    t0 = time.perf_counter()
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=25)
        elapsed = max(time.perf_counter() - t0, 0.001)
        ok = r.returncode == 0
        fps = round((duration * 30.0) / elapsed, 1) if ok else 0.0
        return {
            "name": enc["name"],
            "label": enc["label"],
            "working": ok,
            "elapsed_sec": round(elapsed, 3),
            "approx_fps": fps,
            "ff_args": enc["ff_args"],
            "stderr_tail": (r.stderr or "").strip()[-240:] if not ok else "",
        }
    except Exception as exc:
        return {
            "name": enc["name"],
            "label": enc["label"],
            "working": False,
            "elapsed_sec": 0.0,
            "approx_fps": 0.0,
            "ff_args": enc["ff_args"],
            "stderr_tail": str(exc),
        }


def probe_encoders(size: str = "1280x720", duration: float = 1.0) -> dict[str, Any]:
    gpus = _detect_gpu_names()
    results = [_test_encoder(enc, duration=duration, size=size) for enc in ENCODER_CANDIDATES]
    best = next((r for r in results if r["working"] and r["name"] != "libx264"), None)
    if best is None:
        best = next((r for r in results if r["working"]), results[-1])
    return {
        "gpus": gpus,
        "test_spec": f"{size}@30fps for {duration}s",
        "best_encoder": best["name"],
        "best_label": best["label"],
        "recommended_ffmpeg_args": best["ff_args"],
        "results": results,
    }


def benchmark_best_vs_cpu(duration: float = 4.0, size: str = "1920x1080") -> dict[str, Any]:
    info = probe_encoders(size="1280x720", duration=1.0)
    best_cfg = next(e for e in ENCODER_CANDIDATES if e["name"] == info["best_encoder"])
    cpu_cfg = next(e for e in ENCODER_CANDIDATES if e["name"] == "libx264")
    hw = _test_encoder(best_cfg, duration=duration, size=size)
    cpu = _test_encoder(cpu_cfg, duration=duration, size=size)
    speedup = round(cpu["elapsed_sec"] / max(hw["elapsed_sec"], 0.001), 2) if hw["working"] and cpu["working"] else None
    return {
        "gpus": info["gpus"],
        "benchmark_spec": f"{size}@30fps for {duration}s ({int(duration*30)} frames)",
        "hardware_winner": hw,
        "cpu_baseline": cpu,
        "speedup_vs_cpu": f"{speedup}x" if speedup else "N/A",
    }


def _is_protected(path: Path) -> bool:
    low = str(path).lower()
    return any(tok in low for tok in CACHE_PROTECTED_SUBSTRINGS)


def _gather_clean_targets(
    temp_age_hours: float = 24.0,
    include_pkg_caches: bool = False,
    include_uv: bool = False,
) -> list[dict[str, Any]]:
    now = time.time()
    cutoff_temp = now - temp_age_hours * 3600.0
    local_app = Path(os.environ.get("LOCALAPPDATA", str(Path.home() / "AppData" / "Local")))
    targets: list[tuple[str, Path, float]] = [
        ("windows_temp_stale", Path(os.environ.get("TEMP", "")), cutoff_temp),
    ]
    # Editor temp / stale overlays (ONLY known temp subfolders, never final outputs!)
    ws = EDITOR_ROOT / "workspace"
    if ws.exists():
        for name in ("tmp", "temp", "cache", "overlays_tmp", "contact_sheets_tmp"):
            sub = ws / name
            if sub.exists():
                targets.append((f"editor_{name}", sub, cutoff_temp))
    # Safe Python __pycache__ inside agency plugins
    plugins_dir = Path.home() / ".gemini" / "config" / "plugins"
    if plugins_dir.exists():
        for pc in plugins_dir.rglob("__pycache__"):
            targets.append(("plugin_pycache", pc, 0.0))

    if include_pkg_caches:
        for label, p in (
            ("pip_cache", local_app / "pip" / "cache"),
            ("npm_cache", local_app / "npm-cache"),
        ):
            if p.exists():
                targets.append((label, p, 0.0))
    if include_uv:
        uv_cache = local_app / "uv" / "cache"
        if uv_cache.exists():
            targets.append(("uv_cache_warning_colab", uv_cache, 0.0))

    summary: list[dict[str, Any]] = []
    for label, base, cutoff in targets:
        if not base or not base.exists() or _is_protected(base):
            continue
        files_to_delete: list[str] = []
        total_bytes = 0
        for root, _, files in os.walk(base):
            rp = Path(root)
            if _is_protected(rp):
                continue
            for fn in files:
                fp = rp / fn
                if _is_protected(fp):
                    continue
                try:
                    st = fp.stat()
                except OSError:
                    continue
                if cutoff == 0.0 or st.st_mtime < cutoff:
                    files_to_delete.append(str(fp))
                    total_bytes += st.st_size
        summary.append({
            "category": label,
            "path": str(base),
            "file_count": len(files_to_delete),
            "size_mb": round(total_bytes / (1024 * 1024), 2),
            "files": files_to_delete,
        })
    return summary


def _disk_free_gb() -> dict[str, float]:
    out: dict[str, float] = {}
    for drv in ("C:\\", "D:\\"):
        p = Path(drv)
        if p.exists():
            usage = shutil.disk_usage(p)
            out[drv[0]] = round(usage.free / (1024 ** 3), 2)
    return out


def run_cache(
    do_clean: bool = False,
    temp_age_hours: float = 24.0,
    include_pkg_caches: bool = False,
    include_uv: bool = False,
) -> dict[str, Any]:
    before_free = _disk_free_gb()
    buckets = _gather_clean_targets(
        temp_age_hours=temp_age_hours,
        include_pkg_caches=include_pkg_caches,
        include_uv=include_uv,
    )
    deleted_files = 0
    deleted_bytes = 0
    skipped_locked = 0

    report_buckets = []
    for b in buckets:
        cat_del_files = 0
        cat_del_bytes = 0
        if do_clean:
            for fstr in b["files"]:
                fp = Path(fstr)
                try:
                    sz = fp.stat().st_size
                    fp.unlink()
                    cat_del_files += 1
                    cat_del_bytes += sz
                except OSError:
                    skipped_locked += 1
            # Remove empty __pycache__ dirs cleanly
            if b["category"] == "plugin_pycache":
                try:
                    shutil.rmtree(b["path"], ignore_errors=True)
                except OSError:
                    pass
        deleted_files += cat_del_files
        deleted_bytes += cat_del_bytes
        report_buckets.append({
            "category": b["category"],
            "path": b["path"],
            "candidates": b["file_count"],
            "candidate_mb": b["size_mb"],
            "deleted_files": cat_del_files if do_clean else 0,
            "deleted_mb": round(cat_del_bytes / (1024 * 1024), 2) if do_clean else 0.0,
        })

    after_free = _disk_free_gb()
    total_candidate_mb = round(sum(x["candidate_mb"] for x in report_buckets), 2)
    return {
        "mode": "CLEANED" if do_clean else "DRY_RUN_SCAN",
        "temp_age_hours": temp_age_hours,
        "include_pkg_caches": include_pkg_caches,
        "include_uv": include_uv,
        "disk_free_gb_before": before_free,
        "disk_free_gb_after": after_free,
        "total_candidate_mb": total_candidate_mb,
        "total_deleted_files": deleted_files,
        "total_deleted_mb": round(deleted_bytes / (1024 * 1024), 2),
        "skipped_in_use_or_locked": skipped_locked,
        "buckets": report_buckets,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="PC FFmpeg Hardware GPU + Safe Auto-Cache Cleaner")
    ap.add_argument("--probe", action="store_true", help="Detect GPU & test live FFmpeg hardware encoders")
    ap.add_argument("--benchmark", action="store_true", help="Run 1080p hardware GPU vs CPU speed benchmark")
    ap.add_argument("--cache-scan", action="store_true", help="Dry-run scan of safe-to-clean caches")
    ap.add_argument("--clean", action="store_true", help="Actually delete safe stale caches (default is dry-run)")
    ap.add_argument("--temp-age-hours", type=float, default=24.0, help="Only delete TEMP files older than N hours")
    ap.add_argument("--include-pkg-caches", action="store_true", help="Also scan/clean pip & npm download caches")
    ap.add_argument("--include-uv", action="store_true", help="Also clean uv cache (warning: forces colab-mcp re-download)")
    args = ap.parse_args()

    out: dict[str, Any] = {}
    if args.probe:
        out["gpu_probe"] = probe_encoders()
    if args.benchmark:
        out["benchmark"] = benchmark_best_vs_cpu()
    if args.cache_scan or args.clean or not (args.probe or args.benchmark):
        out["cache"] = run_cache(
            do_clean=args.clean,
            temp_age_hours=args.temp_age_hours,
            include_pkg_caches=args.include_pkg_caches,
            include_uv=args.include_uv,
        )
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
