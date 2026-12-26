"""Zero-API QA Validator v6.2 for Niche Factory packs (30-char head, Anti-IP, Flow 3.1, Sanitizer, Medium-Lock Buzzword Blocker, Asset Floors, Spell-Check)."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import prompt_sanitizer as ps  # noqa: E402

REQUIRED_JSON_KEYS = [
    "scene_meta",
    "visual_style",
    "references",
    "entity_dna_lock",
    "visual_prompt",
    "animation_motion",
    "camera",
    "end_frame_handoff",
    "audio_and_voice_lock",
    "negative_prompt",
]

REQUIRED_V62_FILES = [
    "01_act_ideas.txt",
    "02_scene_breakdown_maker.txt",
    "03_prompting_engine.txt",
    "CHANNEL_IDENTITY.json",
    "EDIT_BLUEPRINT.json",
    "CHANNEL_MASTER_SPEC.json",
    "FLOW_STRATEGY_LOCK.json",
    "VISUAL_FORENSIC_DOSSIER.json",
    "STYLE_VARIANTS_LOCK.json",
    "ASSET_LIBRARY_SPEC.json",
    "MOTION_DESIGN_BLUEPRINT.json",
    "EPISODE_HISTORY_LOG.json",
]

IP_BLOCKLIST_PATTERNS = [
    r"\biron\s*man\b",
    r"\btony\s*stark\b",
    r"\bdoctor\s*doom\b",
    r"\bspider[\s\-]?man\b",
    r"\bbatman\b",
    r"\bbruce\s*wayne\b",
    r"\bsuperman\b",
    r"\btommy\s*vercetti\b",
    r"\bjohn\s*marston\b",
    r"\barthur\s*morgan\b",
    r"\bkratos\b",
    r"\bmaster\s*chief\b",
    r"\bavengers\b",
    r"\bmarvel\b",
    r"\bdc\s*comics\b",
    r"\bleon\s*s\.?\s*kennedy\b",
    r"\bpaul\s*atreides\b",
]

HEAD_RE = re.compile(r"^([a-z0-9_]+):\s*(\.+)\s", re.IGNORECASE)
TAG_RE = re.compile(r"^([a-z][a-z0-9_]+):", re.IGNORECASE)
WHITEWASH_TERMS = [
    "pure white background",
    "harsh white light",
    "overexposed glow",
    "bright lens flare",
    "blinding white",
]

# v5.2/v6.0 Hard Minimum Asset Floors (Kills W3 4+4+4 and 7-asset collapse forever!)
MIN_ASSET_FLOORS = {
    "default": {"chr": 6, "loc": 10, "prp": 8, "total": 24},
    "forgotten_fleet": {"chr": 6, "loc": 12, "prp": 8, "total": 26},
    "beyond_the_blue": {"chr": 8, "loc": 12, "prp": 8, "total": 28},
    "born_in_lore": {"chr": 8, "loc": 10, "prp": 8, "total": 26},
    "the_opening": {"chr": 4, "loc": 16, "prp": 8, "total": 28},
    "lost_motors_archive": {"chr": 6, "loc": 10, "prp": 8, "total": 24},
    "grim_history_2d": {"chr": 8, "loc": 10, "prp": 8, "total": 26},
}


def _check_30_char_head(line: str, lineno: int) -> list[str]:
    errs: list[str] = []
    m = HEAD_RE.match(line)
    if not m:
        return [f"Line {lineno}: missing 30-char head format '<tag>: <dots> '"]
    tag, dots = m.group(1), m.group(2)
    head = f"{tag}: {dots}"
    expected_dots = 28 - len(tag)
    if len(head) != 30 or len(dots) != expected_dots:
        errs.append(
            f"Line {lineno} ({tag}): head length={len(head)} (expected 30), dots={len(dots)} (expected {expected_dots})"
        )
    return errs


def _check_prefix_collisions(tags: list[str]) -> list[str]:
    errs: list[str] = []
    uniq = sorted(set(t.lower() for t in tags))
    for i, a in enumerate(uniq):
        for b in uniq[i + 1 :]:
            if b.startswith(a):
                errs.append(f"Tag prefix collision: '{a}' is a prefix of '{b}' (breaks G-Labs matching!)")
    return errs


def _scan_ip_leaks(text: str, label: str) -> list[str]:
    errs: list[str] = []
    for pat in IP_BLOCKLIST_PATTERNS:
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            errs.append(f"Anti-IP violation in {label}: found banned term '{m.group(0)}'")
    return errs


def validate_assets_file(path: Path, channel: str = "default", strict_floor: bool = True) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    text = path.read_text(encoding="utf-8-sig")
    tags: list[str] = []
    for i, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith("//"):
            continue
        m = TAG_RE.match(line)
        if not m:
            continue
        tag = m.group(1).lower()
        if not tag.startswith(("chr", "loc", "prp")):
            continue
        tags.append(tag)
        errors.extend(_check_30_char_head(line, i))
        errors.extend(_scan_ip_leaks(line, f"assets line {i} ({tag})"))
        for iss in ps.detect_banned_prompt_tokens(line):
            errors.append(f"assets line {i} ({tag}): {iss}")
    errors.extend(_check_prefix_collisions(tags))
    if not tags:
        errors.append("No chr/loc/prp asset lines found in assets file.")
    chr_n = sum(1 for t in tags if t.startswith("chr"))
    loc_n = sum(1 for t in tags if t.startswith("loc"))
    prp_n = sum(1 for t in tags if t.startswith("prp"))
    total_n = chr_n + loc_n + prp_n
    floor = MIN_ASSET_FLOORS.get(channel.lower(), MIN_ASSET_FLOORS["default"])
    if chr_n < floor["chr"] or loc_n < floor["loc"] or prp_n < floor["prp"] or total_n < floor["total"]:
        msg = (
            f"v6.2 Asset floor violation ({channel}): got {chr_n} chr / {loc_n} loc / {prp_n} prp (total {total_n}), "
            f"requires min {floor['chr']}/{floor['loc']}/{floor['prp']} (total {floor['total']}+) — 4+4+4 cap blocked!"
        )
        if strict_floor:
            errors.append(msg)
        else:
            warnings.append(msg)
    return {
        "passed": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "stats": {"total_assets": total_n, "chr": chr_n, "loc": loc_n, "prp": prp_n, "channel_floor": floor},
    }


def validate_prompts_json(path: Path, style_complexity: str = "") -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    raw = json.loads(path.read_text(encoding="utf-8-sig"))
    items = raw if isinstance(raw, list) else [raw]
    if not items:
        return {"passed": False, "errors": ["JSON prompt list is empty."], "warnings": [], "stats": {}}

    for idx, obj in enumerate(items, start=1):
        label = f"scene#{idx}"
        if not isinstance(obj, dict):
            errors.append(f"{label}: expected JSON object.")
            continue
        meta = obj.get("scene_meta", {})
        if isinstance(meta, dict):
            label = meta.get("scene_id", label)

        missing = [k for k in REQUIRED_JSON_KEYS if k not in obj]
        if missing:
            errors.append(f"{label}: missing required keys: {', '.join(missing)}")

        keys = list(obj.keys())
        if "visual_style" in keys and "visual_prompt" in keys:
            if keys.index("visual_style") > keys.index("visual_prompt"):
                warnings.append(f"{label}: visual_style should appear BEFORE visual_prompt.")

        prefix = str(meta.get("file_prefix", ""))
        vp = str(obj.get("visual_prompt", ""))
        if prefix and not vp.startswith(prefix):
            errors.append(f"{label}: visual_prompt must start with exact 30-char file_prefix.")
        if prefix:
            errors.extend(_check_30_char_head(prefix + "X", idx))

        vp_low = vp.lower()
        for bad in WHITEWASH_TERMS:
            if bad in vp_low:
                errors.append(f"{label}: white-wash trigger '{bad}' found in visual_prompt.")

        action_text = json.dumps({
            "visual_prompt": vp,
            "visual_style": obj.get("visual_style", ""),
            "animation_motion": obj.get("animation_motion", {}),
            "camera": obj.get("camera", {}),
            "end_frame_handoff": obj.get("end_frame_handoff", ""),
        })
        for iss in ps.detect_banned_prompt_tokens(action_text):
            errors.append(f"{label}: {iss}")

        # v6.2 Anti-Over-Engineering Buzzword Blocker for simple_2d / flat_vector / sticky
        for bz in ps.check_medium_lock_buzzwords(action_text, style_complexity):
            errors.append(f"{label}: {bz}")

        # v5.2 Hard Wide-Shot @prp* Block (prevents floating prpmedal PNG bug)
        refs = obj.get("references", {})
        cam = obj.get("camera", {})
        shot_txt = f"{cam.get('shot_size', '')} {cam.get('angle', '')}"
        if isinstance(refs, dict) and refs.get("props"):
            errors.extend(f"{label}: {e}" for e in ps.check_wide_shot_prop_tags(shot_txt, refs.get("props")))

        # Anti-Grid / Anti-UI negative lock
        neg = str(obj.get("negative_prompt", "")).lower()
        for req_neg in ("no ui", "4-grid", "2x2 grid", "white-wash"):
            if req_neg not in neg:
                warnings.append(f"{label}: negative_prompt missing recommended lock '{req_neg}'.")

        # Audio / Dialogue lock
        audio = obj.get("audio_and_voice_lock", {})
        if audio.get("dialogue") is not False:
            errors.append(f"{label}: audio_and_voice_lock.dialogue must be false.")
        if audio.get("lip_sync") is not False:
            errors.append(f"{label}: audio_and_voice_lock.lip_sync must be false.")

        errors.extend(_scan_ip_leaks(json.dumps(obj), label))

    return {
        "passed": len(errors) == 0,
        "validator_version": "6.2.0",
        "errors": errors,
        "warnings": warnings,
        "stats": {"scenes_checked": len(items), "style_complexity": style_complexity or "unspecified"},
    }


# v6.3 Mandatory Depth Floors (~350 words/page): Act 3-4p | Breakdown 20-30p | Prompting 10-12p
DEPTH_WORD_FLOORS = {
    "01_act_ideas.txt": 1100,              # ~3-4 pages min
    "02_scene_breakdown_maker.txt": 7000,  # ~20-30 pages min
    "03_prompting_engine.txt": 3500,       # ~10-12 pages min
}

# v6.3 Anti-Append Banner Blocker (Bans lazy bottom-appended override patches!)
APPEND_BANNER_PATTERNS = [
    r"OVERRIDES\s+ANY\s+LEGACY",
    r"\[v\d+\.\d+\s+MASTER\s+UPGRADE\s+LOCK",
    r"\[W2\-vs\-W3\-vs\-REF\s+VISUAL\s+AUDIT\s+v4\.0",
    r"\[v4\.0\s+PROMPTING\s+ENGINE\s+LOCK",
    r"\[v4\.0\s+VISUAL\s+AUDIT\s+LOCK",
]


def validate_niche_dir(niche_dir: Path, check_depth: bool = False) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    depth_report: dict[str, Any] = {}
    for fname in REQUIRED_V62_FILES:
        fpath = niche_dir / fname
        if not fpath.exists():
            if fname.endswith(".txt"):
                warnings.append(f"Optional local .txt missing in niche dir: {fname}")
            else:
                errors.append(f"Missing required v6.2 spec file: {fname}")
            continue
        text = fpath.read_text(encoding="utf-8-sig")
        if fname.endswith(".txt"):
            wc = len(text.split())
            min_wc = DEPTH_WORD_FLOORS.get(fname, 200)
            est_pages = round(wc / 350.0, 1)
            depth_report[fname] = {"words": wc, "est_pages": est_pages, "min_words": min_wc, "meets_floor": wc >= min_wc}
            if wc < 100:
                errors.append(f"{fname} looks empty or stubbed ({wc} words).")
            elif wc < min_wc:
                msg = f"v6.3 Depth Floor ({fname}): {wc}w (~{est_pages}p) < required {min_wc}w (~{round(min_wc/350.0,1)}p minimum)!"
                if check_depth:
                    errors.append(msg)
                else:
                    warnings.append(msg)
            # v6.3 Anti-Append Banner Check
            for pat in APPEND_BANNER_PATTERNS:
                m = re.search(pat, text, flags=re.IGNORECASE)
                if m:
                    errors.append(f"v6.3 Anti-Append Violation in {fname}: lazy override banner '{m.group(0)}' detected (rewrite IN-PLACE cleanly!).")
        if fname.endswith(".json"):
            try:
                json.loads(text)
            except Exception as exc:
                errors.append(f"{fname} invalid JSON: {exc}")
        if fname in {"02_scene_breakdown_maker.txt", "03_prompting_engine.txt"}:
            warnings.extend(_scan_ip_leaks(text, fname))

    mb_p = niche_dir / "MOTION_DESIGN_BLUEPRINT.json"
    if mb_p.exists():
        try:
            mb = json.loads(mb_p.read_text(encoding="utf-8-sig"))
            sz = mb.get("css_safe_zones", {})
            if int(sz.get("right_px", 0)) < 56 or not sz.get("nowrap_badges", False):
                errors.append("MOTION_DESIGN_BLUEPRINT.json css_safe_zones must enforce right_px >= 56 and nowrap_badges=true.")
        except Exception:
            pass

    fsl_p = niche_dir / "FLOW_STRATEGY_LOCK.json"
    style_comp = ""
    if fsl_p.exists():
        try:
            fsl = json.loads(fsl_p.read_text(encoding="utf-8-sig"))
            style_comp = str(fsl.get("style_complexity") or "").strip().lower()
            if not style_comp:
                errors.append("FLOW_STRATEGY_LOCK.json missing required 'style_complexity' lock (activates v6.2 Buzzword Blocker).")
        except Exception as exc:
            errors.append(f"FLOW_STRATEGY_LOCK.json invalid JSON: {exc}")

    # Auto-check active prompt lock inside CHANNEL_MASTER_SPEC.json against v6.2 Buzzword Blocker
    spec_p = niche_dir / "CHANNEL_MASTER_SPEC.json"
    if spec_p.exists() and style_comp:
        try:
            sp = json.loads(spec_p.read_text(encoding="utf-8-sig"))
            m_lock = str(sp.get("prompting_rules", {}).get("master_flow_style_lock", ""))
            for bz in ps.check_medium_lock_buzzwords(m_lock, style_comp):
                errors.append(f"CHANNEL_MASTER_SPEC.json master_flow_style_lock: {bz}")
        except Exception:
            pass

    return {"passed": len(errors) == 0, "validator_version": "6.3.0", "errors": errors, "warnings": warnings, "stats": {"dir": str(niche_dir), "style_complexity": style_comp, "depth_report": depth_report}}


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate Niche Factory v6.2 assets, JSON prompts, or channel folder")
    parser.add_argument("--assets", default="")
    parser.add_argument("--prompts", default="")
    parser.add_argument("--dir", default="")
    parser.add_argument("--channel", default="default")
    parser.add_argument("--style-complexity", default="")
    parser.add_argument("--soft-floor", action="store_true")
    parser.add_argument("--check-depth", action="store_true", help="Hard-fail if .txt packs are below v6.3 page floors (3-4p/20-30p/10-12p)")
    args = parser.parse_args()

    results: dict[str, Any] = {}
    all_passed = True
    if args.assets:
        res = validate_assets_file(Path(args.assets), channel=args.channel, strict_floor=not args.soft_floor)
        results["assets"] = res
        all_passed = all_passed and res["passed"]
    if args.prompts:
        res = validate_prompts_json(Path(args.prompts), style_complexity=args.style_complexity)
        results["prompts"] = res
        all_passed = all_passed and res["passed"]
    if args.dir:
        res = validate_niche_dir(Path(args.dir), check_depth=args.check_depth)
        results["niche_dir"] = res
        all_passed = all_passed and res["passed"]

    if not results:
        print("ERROR: Specify --assets, --prompts, or --dir.", file=sys.stderr)
        sys.exit(2)

    print(json.dumps({"passed": all_passed, "validator_version": "6.3.0", "results": results}, indent=2))
    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()
