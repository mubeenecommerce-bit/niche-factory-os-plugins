"""Visual DNA Forge v2.0.0 PRO — Ultra-Fast Parallel Flow MCP Runner (IMAGE ONLY).

Supports Pro Plan (`turbo` = batch 6, speed 5, delay 3-6s, image-delay 1-2s;
`steady` = batch 4, speed 4, delay 5-8s; `safe` = batch 2, speed 2, delay 12-18s).
Submits waves asynchronously back-to-back and waits concurrently via threads!
Auto-backs down to `safe` if an anti-bot warning / cooldown appears.
Strictly IMAGE ONLY (`flow-text-to-image` — zero video!).
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import shutil
import subprocess
import time
from pathlib import Path

FLOW_AUTO_CMD = r"C:\Users\user\AppData\Roaming\npm\flow-auto.cmd"

PROFILES = {
    "turbo":  {"wave": 6, "batch": 6, "speed": "5", "delay": "3-6",  "img_delay": "1-2"},
    "fast5":  {"wave": 5, "batch": 5, "speed": "4", "delay": "4-7",  "img_delay": "1-2"},
    "steady": {"wave": 4, "batch": 4, "speed": "4", "delay": "5-8",  "img_delay": "1-2"},
    "safe":   {"wave": 2, "batch": 2, "speed": "2", "delay": "12-18", "img_delay": "3-5"},
}


def _extract_path(entry) -> str:
    if isinstance(entry, str):
        return entry
    if isinstance(entry, dict):
        return str(entry.get("path") or entry.get("file") or entry.get("localPath") or entry.get("filename") or "")
    return ""


def _submit_one(it: dict, folder: str, idx: int, model: str, prof: dict, new_project: bool) -> dict:
    cmd = [
        FLOW_AUTO_CMD, "generate", "create", "flow-text-to-image",
        "--aspect-ratio", "16:9",
        "--model", model,
        "--outputs", "1",
        "--batch", str(prof["batch"]),
        "--speed", prof["speed"],
        "--delay", prof["delay"],
        "--image-delay", prof["img_delay"],
        "--folder", folder,
        "--index", str(idx),
        "--json",
    ]
    if new_project:
        cmd.append("--new-project")
    res = subprocess.run(cmd, input=it["prompt"], capture_output=True, text=True, encoding="utf-8")
    out = (res.stdout or "").strip()
    err = (res.stderr or "").strip()
    if res.returncode != 0:
        return {"ok": False, "item": it, "err": (out + " " + err).strip()[:300]}
    job_id = ""
    try:
        data = json.loads(out)
        job_id = str(data.get("id") or data.get("jobId") or (data.get("job") or {}).get("id") or "")
    except Exception:
        for line in out.splitlines():
            if line.strip().startswith("{"):
                try:
                    data = json.loads(line)
                    job_id = str(data.get("id") or data.get("jobId") or (data.get("job") or {}).get("id") or "")
                    break
                except Exception:
                    pass
    if not job_id:
        return {"ok": False, "item": it, "err": f"No job_id in: {out[:200]}"}
    return {"ok": True, "item": it, "job_id": job_id}


def _wait_and_save(sub: dict) -> dict:
    it = sub["item"]
    jid = sub["job_id"]
    out_p = Path(it["target_output"])
    out_p.parent.mkdir(parents=True, exist_ok=True)
    res = subprocess.run(
        [FLOW_AUTO_CMD, "generate", "wait", jid, "--timeout", "10", "--json"],
        capture_output=True, text=True, encoding="utf-8",
    )
    raw = (res.stdout or "").strip()
    if res.returncode != 0:
        return {"ok": False, "queue_id": it["queue_id"], "job_id": jid, "err": (raw + " " + (res.stderr or "")).strip()[:280]}
    files = []
    try:
        data = json.loads(raw)
        files = data.get("files") or data.get("paths") or (data.get("job") or {}).get("files") or []
    except Exception:
        for line in reversed(raw.splitlines()):
            if line.strip().startswith("{"):
                try:
                    data = json.loads(line)
                    files = data.get("files") or data.get("paths") or (data.get("job") or {}).get("files") or []
                    break
                except Exception:
                    pass
    paths = [_extract_path(x) for x in files if _extract_path(x)]
    if paths and Path(paths[0]).exists():
        src = Path(paths[0])
        dest = out_p.with_suffix(src.suffix.lower())
        shutil.copy2(src, dest)
        return {"ok": True, "queue_id": it["queue_id"], "job_id": jid, "path": str(dest), "bytes": dest.stat().st_size}
    return {"ok": False, "queue_id": it["queue_id"], "job_id": jid, "err": f"No file: {raw[:220]}"}


def run_fast(queue_path: Path, folder: str, profile: str = "turbo", model: str = "nano-banana-pro", max_items: int = 100) -> dict:
    prof = PROFILES[profile]
    q = json.loads(queue_path.read_text(encoding="utf-8"))
    items = []
    for it in q["items"]:
        out_p = Path(it["target_output"])
        if not any((out_p.parent / f"{out_p.stem}{e}").exists() for e in (".jpg", ".png", ".jpeg", ".webp")):
            items.append(it)
    items = items[:max_items]

    t0 = time.time()
    all_done, all_fail = [], []
    first_global = True
    w_size = prof["wave"]
    for w_start in range(0, len(items), w_size):
        wave = items[w_start : w_start + w_size]
        w_num = (w_start // w_size) + 1
        print(f"=== WAVE {w_num} [{profile.upper()}]: Submitting {len(wave)} IMAGES async ===", flush=True)
        subs = []
        stop_flag = False
        for offset, it in enumerate(wave):
            idx = w_start + offset + 1
            sub = _submit_one(it, folder, idx, model, prof, new_project=first_global)
            first_global = False
            if sub["ok"]:
                print(f"  QUEUED [{idx}] {it['queue_id']} -> {sub['job_id']}", flush=True)
                subs.append(sub)
            else:
                print(f"  SUBMIT FAIL [{idx}] {it['queue_id']}: {sub['err']}", flush=True)
                all_fail.append({"queue_id": it["queue_id"], "err": sub["err"]})
                if any(k in sub["err"].lower() for k in ["limit", "paused", "blocked", "captcha", "cooldown"]):
                    stop_flag = True
                    break
            time.sleep(0.4)

        if subs:
            print(f"  Waiting concurrently for {len(subs)} jobs...", flush=True)
            with cf.ThreadPoolExecutor(max_workers=len(subs)) as ex:
                for res in ex.map(_wait_and_save, subs):
                    if res["ok"]:
                        print(f"  SAVED {res['queue_id']} -> {Path(res['path']).name} ({res['bytes']} B)", flush=True)
                        all_done.append(res)
                    else:
                        print(f"  WAIT FAIL {res['queue_id']}: {res['err']}", flush=True)
                        all_fail.append(res)
                        if any(k in res["err"].lower() for k in ["limit", "unusual", "captcha", "cooldown"]):
                            # Auto-step down from turbo -> safe if warning encountered
                            if profile == "turbo":
                                print("  AUTO-STEPDOWN: Switching to SAFE profile after warning.", flush=True)
                                prof = PROFILES["safe"]
                            else:
                                stop_flag = True
        if stop_flag:
            print("STOPPING cleanly on block/captcha/cooldown (zero bypass).", flush=True)
            break

    elapsed = round(time.time() - t0, 1)
    return {
        "status": "DONE",
        "profile_used": profile,
        "generated": len(all_done),
        "failed": len(all_fail),
        "elapsed_sec": elapsed,
        "sec_per_image": round(elapsed / max(1, len(all_done)), 1),
        "done_items": all_done,
        "failed_items": all_fail,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Visual DNA Forge v2.0.0 PRO — Ultra-Fast Parallel Flow MCP Runner")
    ap.add_argument("--queue", required=True)
    ap.add_argument("--folder", required=True)
    ap.add_argument("--profile", choices=["turbo", "fast5", "steady", "safe"], default="fast5")
    ap.add_argument("--max-items", type=int, default=100)
    ap.add_argument("--model", default="nano-banana-pro")
    args = ap.parse_args()
    res = run_fast(Path(args.queue), args.folder, args.profile, args.model, args.max_items)
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
