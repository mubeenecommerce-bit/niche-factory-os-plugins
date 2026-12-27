"""Zero-API QA Validator v8.0.0 for Niche Factory packs.

Checks:
  - 30-char G-Labs/Veo Studio head + tag prefix collisions
  - Anti-IP leaks + Sanitized Negative Lock guard (bans trigger words even in negatives)
  - Flow Low-Priority sanitizer + Medium-Lock Buzzword Blocker + Wide-Shot @prp* ban
  - v8.0 Hard Depth Floors: Act 5-6p (>=1,800w) | Breakdown 30-40p (>=10,500w) | Prompting 10-15p (>=3,800w)
  - v8.0 Anti-Append Banner Blocker (clean in-place edits only)
  - v8.0 MIN 60 Asset Bank floor (chr + loc + prp + veh; --soft-floor bypasses for legacy audits)
  - v8.0 MIN 90w DNA sheet word-count checker (--check-dna-min 90)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

VALIDATOR_VERSION = "8.0.0"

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

# v8.0 Sanitized Negative Lock Guard — banned EVEN inside negative_prompt
# so Flow/Veo safety filters do not misfire on explicit symbol/regime keywords.
UNSAFE_NEGATIVE_TRIGGER_PATTERNS = [
    r"\bswastikas?\b",
    r"\bhakenkreuz\b",
    r"\bthird\s+reich\s+emblem(?:s)?\b",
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

# v8.0 Hard Asset & DNA Constants
MIN_ASSET_TOTAL_V80 = 60
MIN_DNA_WORDS_V80 = 90

# v8.0 Hard Minimum Asset Floors (flagship 6 upgraded to total=60; --soft-floor bypasses for legacy checks)
MIN_ASSET_FLOORS = {
    "default": {"chr": 6, "loc": 10, "prp": 8, "total": 24},
    "forgotten_fleet": {"chr": 6, "loc": 12, "prp": 8, "total": 26},
    "beyond_the_blue": {"chr": 8, "loc": 12, "prp": 8, "total": 28},
    "the_opening": {"chr": 4, "loc": 16, "prp": 8, "total": 28},
    "born_in_lore": {"chr": 8, "loc": 10, "prp": 8, "total": 60},
    "grim_history_2d": {"chr": 8, "loc": 10, "prp": 8, "total": 60},
    "lost_motors_archive": {"chr": 6, "loc": 10, "prp": 8, "total": 60},
    "imaginary_survival_pov": {"chr": 6, "loc": 10, "prp": 8, "total": 60},
    "iron_chronicle_3d": {"chr": 6, "loc": 10, "prp": 8, "total": 60},
    "pov_science_explores": {"chr": 6, "loc": 10, "prp": 8, "total": 60},
}

# v8.0 Mandatory Depth Floors (~350 words/page):
# Act 5-6p (>=1,800w, target 2,100+) | Breakdown 30-40p (>=10,500w, target 11,000-14,000) | Prompting 10-15p (>=3,800w, target 4,200-5,200)
DEPTH_WORD_FLOORS = {
    "01_act_ideas.txt": 1800,
    "02_scene_breakdown_maker.txt": 10500,
    "03_prompting_engine.txt": 3800,
}

# Anti-Append Banner Blocker (bans lazy bottom-appended override patches!)
APPEND_BANNER_PATTERNS = [
    r"OVERRIDES\s+ANY\s+LEGACY",
    r"\[v\d+\.\d+\s+MASTER\s+UPGRADE\s+LOCK",
    r"\[W2\-vs\-W3\-vs\-REF\s+VISUAL\s+AUDIT\s+v4\.0",
    r"\[v4\.0\s+PROMPTING\s+ENGINE\s+LOCK",
    r"\[v4\.0\s+VISUAL\s+AUDIT\s+LOCK",
]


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


def _scan_unsafe_negative_triggers(text: str, label: str) -> list[str]:
    errs: list[str] = []
    for pat in UNSAFE_NEGATIVE_TRIGGER_PATTERNS:
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            errs.append(
                f"v8.0 Sanitized Negative violation in {label}: found trigger keyword '{m.group(0)}' "
                "(remove even from negative_prompt; use 'no historical regime emblems, no extremist symbols, no banned insignia'!)"
            )
    return errs


def _audit_asset_library_spec(spec: dict[str, Any], dna_min: int) -> dict[str, Any]:
    """Check DNA word counts across ASSET_LIBRARY_SPEC.json (sheets_100w, sheets_90w, sheets, assets, core_reusable_bank*)."""
    entries: list[tuple[str, str]] = []
    target_threshold = dna_min if dna_min > 0 else MIN_DNA_WORDS_V80

    def _extract_from_container(key: str, val: Any) -> None:
        if isinstance(val, list):
            for idx, item in enumerate(val, start=1):
                if isinstance(item, dict):
                    dna_txt = str(item.get("dna") or item.get("visual_dna") or item.get("description") or "").strip()
                    if dna_txt:
                        tag = str(item.get("tag") or item.get("id") or f"{key}[{idx}]")
                        entries.append((tag, dna_txt))
                elif isinstance(item, str) and item.strip():
                    entries.append((f"{key}[{idx}]", item.strip()))
        elif isinstance(val, dict):
            for sub_k, sub_v in val.items():
                if isinstance(sub_v, str) and sub_v.strip():
                    entries.append((f"{key}.{sub_k}", sub_v.strip()))
                elif isinstance(sub_v, dict):
                    dna_txt = str(sub_v.get("dna") or sub_v.get("visual_dna") or sub_v.get("description") or "").strip()
                    if dna_txt:
                        entries.append((f"{key}.{sub_k}", dna_txt))

    for k, v in spec.items():
        kl = k.lower()
        if (
            kl in {"sheets_100w", "sheets_90w", "sheets", "assets", "asset_sheets", "dna_sheets"}
            or kl.startswith("core_reusable_bank")
            or kl.startswith("episode_bank")
            or kl.startswith("vehicle_bank")
        ):
            _extract_from_container(k, v)

    short_items: list[dict[str, Any]] = []
    word_counts: list[int] = []
    for tag, txt in entries:
        wc = len(txt.split())
        word_counts.append(wc)
        if wc < target_threshold:
            short_items.append({"tag": tag, "words": wc, "required": target_threshold})

    declared_total = None
    ac = spec.get("asset_counts")
    if isinstance(ac, dict) and isinstance(ac.get("total"), (int, float)):
        declared_total = int(ac["total"])
    hq = spec.get("hybrid_quotas")
    if declared_total is None and isinstance(hq, dict) and isinstance(hq.get("total_min_assets"), (int, float)):
        declared_total = int(hq["total_min_assets"])

    return {
        "checked": len(entries),
        "threshold": target_threshold,
        "min_words_found": min(word_counts) if word_counts else None,
        "below_min_count": len(short_items),
        "sample_short": short_items[:10],
        "declared_total_assets": declared_total,
    }


def validate_assets_file(
    path: Path,
    channel: str = "default",
    strict_floor: bool = True,
    v80: bool = False,
    dna_min: int = 0,
) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    text = path.read_text(encoding="utf-8-sig")
    tags: list[str] = []
    short_dna: list[str] = []
    for i, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith("//"):
            continue
        m = TAG_RE.match(line)
        if not m:
            continue
        tag = m.group(1).lower()
        if not tag.startswith(("chr", "loc", "prp", "veh")):
            continue
        tags.append(tag)
        errors.extend(_check_30_char_head(line, i))
        errors.extend(_scan_ip_leaks(line, f"assets line {i} ({tag})"))
        errors.extend(_scan_unsafe_negative_triggers(line, f"assets line {i} ({tag})"))
        for iss in ps.detect_banned_prompt_tokens(line):
            errors.append(f"assets line {i} ({tag}): {iss}")
        if dna_min > 0:
            body = HEAD_RE.sub("", line, count=1).strip()
            wc = len(body.split())
            if wc < dna_min:
                short_dna.append(f"assets line {i} ({tag}): DNA {wc}w < required {dna_min}w")
    errors.extend(_check_prefix_collisions(tags))
    if not tags:
        errors.append("No chr/loc/prp/veh asset lines found in assets file.")
    chr_n = sum(1 for t in tags if t.startswith("chr"))
    loc_n = sum(1 for t in tags if t.startswith("loc"))
    prp_n = sum(1 for t in tags if t.startswith("prp"))
    veh_n = sum(1 for t in tags if t.startswith("veh"))
    total_n = chr_n + loc_n + prp_n + veh_n
    floor = dict(MIN_ASSET_FLOORS.get(channel.lower(), MIN_ASSET_FLOORS["default"]))
    if v80 and floor["total"] < MIN_ASSET_TOTAL_V80:
        floor["total"] = MIN_ASSET_TOTAL_V80
    if chr_n < floor["chr"] or loc_n < floor["loc"] or prp_n < floor["prp"] or total_n < floor["total"]:
        msg = (
            f"v8.0 Asset floor violation ({channel}): got {chr_n} chr / {loc_n} loc / {prp_n} prp / {veh_n} veh "
            f"(total {total_n}), requires min {floor['chr']}/{floor['loc']}/{floor['prp']} (total {floor['total']}+) — "
            "legacy small asset cap blocked!"
        )
        if strict_floor:
            errors.append(msg)
        else:
            warnings.append(msg)
    if short_dna:
        errors.extend(short_dna)
    return {
        "passed": len(errors) == 0,
        "validator_version": VALIDATOR_VERSION,
        "errors": errors,
        "warnings": warnings,
        "stats": {
            "total_assets": total_n,
            "chr": chr_n,
            "loc": loc_n,
            "prp": prp_n,
            "veh": veh_n,
            "channel_floor": floor,
            "min_asset_total_v80": MIN_ASSET_TOTAL_V80,
        },
    }


def validate_prompts_json(path: Path, style_complexity: str = "") -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    raw = json.loads(path.read_text(encoding="utf-8-sig"))
    items = raw if isinstance(raw, list) else [raw]
    if not items:
        return {"passed": False, "validator_version": VALIDATOR_VERSION, "errors": ["JSON prompt list is empty."], "warnings": [], "stats": {}}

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

        # Anti-Over-Engineering Buzzword Blocker for simple_2d / flat_vector / sticky
        for bz in ps.check_medium_lock_buzzwords(action_text, style_complexity):
            errors.append(f"{label}: {bz}")

        # Hard Wide-Shot @prp* Block (prevents floating PNG bug)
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

        serialized = json.dumps(obj)
        errors.extend(_scan_ip_leaks(serialized, label))
        errors.extend(_scan_unsafe_negative_triggers(serialized, label))

    return {
        "passed": len(errors) == 0,
        "validator_version": VALIDATOR_VERSION,
        "errors": errors,
        "warnings": warnings,
        "stats": {"scenes_checked": len(items), "style_complexity": style_complexity or "unspecified"},
    }


def validate_niche_dir(
    niche_dir: Path,
    check_depth: bool = False,
    dna_min: int = 0,
    v80: bool = False,
    strict_floor: bool = True,
) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    depth_report: dict[str, Any] = {}
    dna_report: dict[str, Any] = {}

    for fname in REQUIRED_V62_FILES:
        fpath = niche_dir / fname
        if not fpath.exists():
            if fname.endswith(".txt"):
                warnings.append(f"Optional local .txt missing in niche dir: {fname}")
            else:
                errors.append(f"Missing required spec file: {fname}")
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
                msg = (
                    f"v8.0 Depth Floor ({fname}): {wc}w (~{est_pages}p) < required "
                    f"{min_wc}w (~{round(min_wc / 350.0, 1)}p minimum)!"
                )
                if check_depth or v80:
                    errors.append(msg)
                else:
                    warnings.append(msg)
            # Anti-Append Banner Check
            for pat in APPEND_BANNER_PATTERNS:
                m = re.search(pat, text, flags=re.IGNORECASE)
                if m:
                    errors.append(
                        f"v8.0 Anti-Append Violation in {fname}: lazy override banner '{m.group(0)}' detected "
                        "(rewrite IN-PLACE cleanly!)."
                    )
        if fname.endswith(".json"):
            try:
                json.loads(text)
            except Exception as exc:
                errors.append(f"{fname} invalid JSON: {exc}")
        if fname in {"02_scene_breakdown_maker.txt", "03_prompting_engine.txt"}:
            warnings.extend(_scan_ip_leaks(text, fname))
        if fname == "03_prompting_engine.txt":
            errors.extend(_scan_unsafe_negative_triggers(text, fname))

    # v8.0 ASSET_LIBRARY_SPEC.json DNA word-count & MIN 60 total check
    als_p = niche_dir / "ASSET_LIBRARY_SPEC.json"
    if als_p.exists():
        try:
            als = json.loads(als_p.read_text(encoding="utf-8-sig"))
            dna_report = _audit_asset_library_spec(als, dna_min=dna_min)
            if dna_report["checked"] > 0 and dna_report["below_min_count"] > 0:
                d_msg = (
                    f"v8.0 DNA Floor (ASSET_LIBRARY_SPEC.json): {dna_report['below_min_count']}/{dna_report['checked']} "
                    f"DNA sheet(s) below {dna_report['threshold']} words (min found={dna_report['min_words_found']}w)!"
                )
                if dna_min > 0 or v80:
                    errors.append(d_msg)
                else:
                    warnings.append(d_msg)
            decl_tot = dna_report.get("declared_total_assets")
            if decl_tot is not None and decl_tot < MIN_ASSET_TOTAL_V80:
                a_msg = (
                    f"v8.0 Asset Bank Floor (ASSET_LIBRARY_SPEC.json): declared total={decl_tot} < "
                    f"v8.0 recommended MIN {MIN_ASSET_TOTAL_V80} (chr+loc+prp+veh)!"
                )
                if v80 and strict_floor:
                    errors.append(a_msg)
                else:
                    warnings.append(a_msg)
        except Exception:
            pass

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
                errors.append("FLOW_STRATEGY_LOCK.json missing required 'style_complexity' lock (activates Buzzword Blocker).")
        except Exception as exc:
            errors.append(f"FLOW_STRATEGY_LOCK.json invalid JSON: {exc}")

    spec_p = niche_dir / "CHANNEL_MASTER_SPEC.json"
    if spec_p.exists() and style_comp:
        try:
            sp = json.loads(spec_p.read_text(encoding="utf-8-sig"))
            m_lock = str(sp.get("prompting_rules", {}).get("master_flow_style_lock", ""))
            for bz in ps.check_medium_lock_buzzwords(m_lock, style_comp):
                errors.append(f"CHANNEL_MASTER_SPEC.json master_flow_style_lock: {bz}")
        except Exception:
            pass

    return {
        "passed": len(errors) == 0,
        "validator_version": VALIDATOR_VERSION,
        "errors": errors,
        "warnings": warnings,
        "stats": {
            "dir": str(niche_dir),
            "style_complexity": style_comp,
            "depth_report": depth_report,
            "dna_report": dna_report,
            "min_asset_total_v80": MIN_ASSET_TOTAL_V80,
            "min_dna_words_v80": MIN_DNA_WORDS_V80,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Validate Niche Factory v8.0 assets, JSON prompts, or channel folder "
            "(Act 5-6p>=1800w / Breakdown 30-40p>=10500w / Prompting 10-15p>=3800w / MIN 60 assets / MIN 90w DNA)"
        )
    )
    parser.add_argument("--assets", default="")
    parser.add_argument("--prompts", default="")
    parser.add_argument("--dir", default="")
    parser.add_argument("--channel", default="default")
    parser.add_argument("--style-complexity", default="")
    parser.add_argument("--soft-floor", action="store_true", help="Downgrade asset floor errors to warnings (legacy audits)")
    parser.add_argument("--check-depth", action="store_true", help="Hard-fail if .txt packs are below v8.0 floors (1800w/10500w/3800w)")
    parser.add_argument("--check-dna-min", type=int, default=0, help="Hard-fail DNA sheets below N words (recommended: 90)")
    parser.add_argument("--v80", action="store_true", help="Enforce full v8.0 strictness (depth floors + MIN 60 assets + MIN 90w DNA)")
    args = parser.parse_args()

    results: dict[str, Any] = {}
    all_passed = True
    if args.assets:
        res = validate_assets_file(
            Path(args.assets),
            channel=args.channel,
            strict_floor=not args.soft_floor,
            v80=args.v80,
            dna_min=args.check_dna_min if args.check_dna_min > 0 else (MIN_DNA_WORDS_V80 if args.v80 else 0),
        )
        results["assets"] = res
        all_passed = all_passed and res["passed"]
    if args.prompts:
        res = validate_prompts_json(Path(args.prompts), style_complexity=args.style_complexity)
        results["prompts"] = res
        all_passed = all_passed and res["passed"]
    if args.dir:
        res = validate_niche_dir(
            Path(args.dir),
            check_depth=args.check_depth,
            dna_min=args.check_dna_min,
            v80=args.v80,
            strict_floor=not args.soft_floor,
        )
        results["niche_dir"] = res
        all_passed = all_passed and res["passed"]

    if not results:
        print("ERROR: Specify --assets, --prompts, or --dir.", file=sys.stderr)
        sys.exit(2)

    print(json.dumps({"passed": all_passed, "validator_version": VALIDATOR_VERSION, "results": results}, indent=2))
    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()
