"""Zero-API QA Validator v9.0.0 for Niche Factory packs.

Checks:
  - 30-char G-Labs/Veo Studio head + tag prefix collisions
  - Anti-IP leaks + Sanitized Negative Lock guard (bans trigger words even in negatives)
  - Flow Low-Priority sanitizer + Medium-Lock Buzzword Blocker + Wide-Shot @prp* ban
  - v9.0 Final Master Depth Floors:
      * 01_act_ideas.txt          >= 2,800 words (6-8+ pages)
      * 02_scene_breakdown_maker  >= 14,000 words (40+ pages PURE HOW-TO)
      * 03_prompting_engine.txt   >= 5,250 words (15+ pages)
  - v9.0 Anti-Append Banner Blocker (clean in-place edits only)
  - v9.0 Smart Character-Sheet & MIN 60 Continuity Bank Checker:
      * If `requires_character_sheets: false` in CHANNEL_MASTER_SPEC.json or ASSET_LIBRARY_SPEC.json
        (e.g., CH_001 `the_opening` B-Roll Lock-Sheet cinema), validates its 60+ B-Roll environment/prop
        continuity lock bank (>= 90w lock descriptions) WITHOUT failing on missing `chr*` turnaround sheets!
      * On all other active channels (`requires_character_sheets: true`), strictly enforces MIN 60 total
        assets (chr + loc + prp + veh), character sheet presence, and MIN 90w Anti-IP DNA per sheet!
  - Supports `--v90` (primary) and `--v80` (backwards-compatible alias).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

VALIDATOR_VERSION = "9.5.0"

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import prompt_sanitizer as ps  # noqa: E402

REQUIRED_JSON_KEYS = [
    "scene_meta",
    "references",
    "visual_prompt",
    "entity_dna_lock",
    "camera",
    "visual_style",
    "negative_prompt",
]
VEO_TAG_RE = re.compile(r"^d[1-9]\d*(?:chr|loc|prp|veh|brl|env|obj|lck)[A-Za-z0-9]+$")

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

# Sanitized Negative Lock Guard — banned EVEN inside negative_prompt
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

# v9.0 Hard Asset & DNA Constants
MIN_ASSET_TOTAL_V90 = 60
MIN_DNA_WORDS_V90 = 90
MIN_ASSET_TOTAL_V80 = MIN_ASSET_TOTAL_V90
MIN_DNA_WORDS_V80 = MIN_DNA_WORDS_V90

# v9.0 Hard Minimum Asset Floors (all 10 active channels enforce total=60; the_opening allows chr=0 when B-Roll locked)
MIN_ASSET_FLOORS = {
    "default": {"chr": 6, "loc": 10, "prp": 8, "total": 24},
    "the_opening": {"chr": 0, "loc": 16, "prp": 8, "total": 60},
    "born_in_lore": {"chr": 8, "loc": 10, "prp": 8, "total": 60},
    "forgotten_fleet": {"chr": 6, "loc": 12, "prp": 8, "total": 60},
    "beyond_the_blue": {"chr": 8, "loc": 12, "prp": 8, "total": 60},
    "fatally_curious": {"chr": 6, "loc": 10, "prp": 8, "total": 60},
    "grim_history_2d": {"chr": 8, "loc": 10, "prp": 8, "total": 60},
    "lost_motors_archive": {"chr": 6, "loc": 10, "prp": 8, "total": 60},
    "imaginary_survival_pov": {"chr": 6, "loc": 10, "prp": 8, "total": 60},
    "iron_chronicle_3d": {"chr": 6, "loc": 10, "prp": 8, "total": 60},
    "pov_science_explores": {"chr": 6, "loc": 10, "prp": 8, "total": 60},
}

# v9.0 Final Master Depth Floors (~350 words/page):
# Act 6-8+p (>=2,800w) | Breakdown 40+p (>=14,000w) | Prompting 15+p (>=5,250w)
DEPTH_WORD_FLOORS = {
    "01_act_ideas.txt": 2800,
    "02_scene_breakdown_maker.txt": 14000,
    "03_prompting_engine.txt": 5250,
}

# Anti-Append Banner Blocker (bans lazy bottom-appended override patches!)
APPEND_BANNER_PATTERNS = [
    r"OVERRIDES\s+ANY\s+LEGACY",
    r"\[v\d+\.\d+\s+MASTER\s+UPGRADE\s+LOCK",
    r"\[W2\-vs\-W3\-vs\-REF\s+VISUAL\s+AUDIT\s+v4\.0",
    r"\[v4\.0\s+PROMPTING\s+ENGINE\s+LOCK",
    r"\[v4\.0\s+VISUAL\s+AUDIT\s+LOCK",
]


def _as_bool_or_none(val: Any) -> bool | None:
    if isinstance(val, bool):
        return val
    if isinstance(val, str) and val.strip().lower() in {"true", "false"}:
        return val.strip().lower() == "true"
    return None


def _detect_requires_character_sheets(
    niche_dir: Path | None = None,
    als: dict[str, Any] | None = None,
    cms: dict[str, Any] | None = None,
) -> bool:
    """Smart v9.0 Character-Sheet Rule detector:
    Returns False ONLY when CHANNEL_MASTER_SPEC.json or ASSET_LIBRARY_SPEC.json explicitly sets
    `requires_character_sheets: false` (e.g. CH_001 `the_opening` B-Roll Lock-Sheet cinema).
    Defaults to True for all character/crew/creature/vehicle channels.
    """
    if als is None and niche_dir and (niche_dir / "ASSET_LIBRARY_SPEC.json").is_file():
        try:
            als = json.loads((niche_dir / "ASSET_LIBRARY_SPEC.json").read_text(encoding="utf-8-sig"))
        except Exception:
            als = None
    if cms is None and niche_dir and (niche_dir / "CHANNEL_MASTER_SPEC.json").is_file():
        try:
            cms = json.loads((niche_dir / "CHANNEL_MASTER_SPEC.json").read_text(encoding="utf-8-sig"))
        except Exception:
            cms = None

    candidates: list[Any] = []
    if isinstance(als, dict):
        candidates.append(als.get("requires_character_sheets"))
        if isinstance(als.get("breakdown_rules"), dict):
            candidates.append(als["breakdown_rules"].get("requires_character_sheets"))
    if isinstance(cms, dict):
        candidates.append(cms.get("requires_character_sheets"))
        if isinstance(cms.get("breakdown_rules"), dict):
            candidates.append(cms["breakdown_rules"].get("requires_character_sheets"))
        if isinstance(cms.get("asset_rules"), dict):
            candidates.append(cms["asset_rules"].get("requires_character_sheets"))

    for c in candidates:
        b = _as_bool_or_none(c)
        if b is False:
            return False
    for c in candidates:
        b = _as_bool_or_none(c)
        if b is True:
            return True
    return True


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
                f"v9.0 Sanitized Negative violation in {label}: found trigger keyword '{m.group(0)}' "
                "(remove even from negative_prompt; use 'no historical regime emblems, no extremist symbols, no banned insignia'!)"
            )
    return errs


def _audit_asset_library_spec(
    spec: dict[str, Any],
    dna_min: int,
    requires_character_sheets: bool = True,
) -> dict[str, Any]:
    """Check DNA / B-Roll lock word counts & 60+ bank totals across ASSET_LIBRARY_SPEC.json."""
    entries: list[tuple[str, str]] = []
    target_threshold = dna_min if dna_min > 0 else MIN_DNA_WORDS_V90

    DNA_FIELD_KEYS = (
        "dna",
        "visual_dna",
        "description",
        "lock_description",
        "visual_lock",
        "broll_lock",
        "continuity_lock",
        "prompt_dna",
    )

    def _extract_from_container(key: str, val: Any) -> None:
        if isinstance(val, list):
            for idx, item in enumerate(val, start=1):
                if isinstance(item, dict):
                    dna_txt = ""
                    for dk in DNA_FIELD_KEYS:
                        if item.get(dk):
                            dna_txt = str(item[dk]).strip()
                            break
                    if dna_txt:
                        tag = str(item.get("tag") or item.get("id") or f"{key}[{idx}]")
                        entries.append((tag, dna_txt))
                elif isinstance(item, str) and len(item.split()) >= 20:
                    entries.append((f"{key}[{idx}]", item.strip()))
        elif isinstance(val, dict):
            for sub_k, sub_v in val.items():
                if isinstance(sub_v, str) and sub_v.strip():
                    entries.append((f"{key}.{sub_k}", sub_v.strip()))
                elif isinstance(sub_v, dict):
                    dna_txt = ""
                    for dk in DNA_FIELD_KEYS:
                        if sub_v.get(dk):
                            dna_txt = str(sub_v[dk]).strip()
                            break
                    if dna_txt:
                        entries.append((f"{key}.{sub_k}", dna_txt))
                elif isinstance(sub_v, list):
                    _extract_from_container(f"{key}.{sub_k}", sub_v)

    CONTAINER_EXACT = {
        "sheets_100w",
        "sheets_90w",
        "sheets",
        "assets",
        "asset_sheets",
        "dna_sheets",
        "broll_lock_sheets",
        "broll_locks_90w",
        "lock_sheets",
        "lock_sheets_90w",
        "continuity_bank",
        "environment_bank",
        "b_roll_bank",
        "broll_bank",
        "prop_bank",
        "object_bank",
    }
    CONTAINER_PREFIXES = (
        "core_reusable_bank",
        "episode_bank",
        "vehicle_bank",
        "broll_continuity",
        "environment_continuity",
    )

    for k, v in spec.items():
        kl = k.lower()
        if kl in CONTAINER_EXACT or kl.startswith(CONTAINER_PREFIXES):
            _extract_from_container(k, v)

    short_items: list[dict[str, Any]] = []
    word_counts: list[int] = []
    chr_entries_found = 0
    for tag, txt in entries:
        leaf = tag.split(".")[-1].lower().lstrip("@")
        if leaf.startswith("chr"):
            chr_entries_found += 1
        wc = len(txt.split())
        word_counts.append(wc)
        if wc < target_threshold:
            short_items.append({"tag": tag, "words": wc, "required": target_threshold})

    declared_total: int | None = None
    declared_chr: int | None = None
    ac = spec.get("asset_counts")
    if isinstance(ac, dict):
        if isinstance(ac.get("chr"), (int, float)):
            declared_chr = int(ac["chr"])
        if isinstance(ac.get("total"), (int, float)):
            declared_total = int(ac["total"])
        else:
            numeric_vals = [int(v) for k, v in ac.items() if k != "total" and isinstance(v, (int, float))]
            if numeric_vals:
                declared_total = sum(numeric_vals)
    if declared_total is None and isinstance(spec.get("min_assets_total"), (int, float)):
        declared_total = int(spec["min_assets_total"])
    hq = spec.get("hybrid_quotas")
    if declared_total is None and isinstance(hq, dict) and isinstance(hq.get("total_min_assets"), (int, float)):
        declared_total = int(hq["total_min_assets"])
    if declared_total is None and len(entries) >= MIN_ASSET_TOTAL_V90:
        declared_total = len(entries)

    return {
        "checked": len(entries),
        "threshold": target_threshold,
        "min_words_found": min(word_counts) if word_counts else None,
        "below_min_count": len(short_items),
        "sample_short": short_items[:10],
        "declared_total_assets": declared_total,
        "declared_chr_assets": declared_chr,
        "chr_entries_found": chr_entries_found,
        "requires_character_sheets": requires_character_sheets,
    }


def validate_assets_file(
    path: Path,
    channel: str = "default",
    strict_floor: bool = True,
    v90: bool = False,
    dna_min: int = 0,
    no_char_sheets: bool = False,
) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    text = path.read_text(encoding="utf-8-sig")
    req_char = False if no_char_sheets else _detect_requires_character_sheets(path.parent)
    valid_prefixes = ("chr", "loc", "prp", "veh", "brl", "env", "obj", "lck") if not req_char else ("chr", "loc", "prp", "veh")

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
        if not tag.startswith(valid_prefixes):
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
        errors.append("No valid continuity/asset lines found in assets file.")

    chr_n = sum(1 for t in tags if t.startswith("chr"))
    loc_n = sum(1 for t in tags if t.startswith(("loc", "brl", "env", "lck")))
    prp_n = sum(1 for t in tags if t.startswith(("prp", "obj")))
    veh_n = sum(1 for t in tags if t.startswith("veh"))
    total_n = len(tags)

    floor = dict(MIN_ASSET_FLOORS.get(channel.lower(), MIN_ASSET_FLOORS["default"]))
    if not req_char:
        floor["chr"] = 0
    if v90 and floor["total"] < MIN_ASSET_TOTAL_V90:
        floor["total"] = MIN_ASSET_TOTAL_V90

    if chr_n < floor["chr"] or loc_n < floor["loc"] or prp_n < floor["prp"] or total_n < floor["total"]:
        msg = (
            f"v9.0 Asset floor violation ({channel}, requires_character_sheets={req_char}): "
            f"got {chr_n} chr / {loc_n} loc / {prp_n} prp / {veh_n} veh (total {total_n}), "
            f"requires min {floor['chr']}/{floor['loc']}/{floor['prp']} (total {floor['total']}+)!"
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
            "requires_character_sheets": req_char,
            "channel_floor": floor,
            "min_asset_total_v90": MIN_ASSET_TOTAL_V90,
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
        if prefix:
            if "..." in prefix:
                errors.append(f"{label}: legacy dot file_prefix '{prefix}' forbidden in VEO v9.5 schema.")
            elif not vp.startswith(prefix):
                errors.append(f"{label}: visual_prompt must start with exact file_prefix.")
        # VEO v9.5 tag hygiene check when references use lists of strings
        refs_obj = obj.get("references", {})
        if isinstance(refs_obj, dict):
            for rk in ("characters", "locations", "props"):
                rv = refs_obj.get(rk, [])
                if isinstance(rv, list):
                    for item in rv:
                        if isinstance(item, str) and not VEO_TAG_RE.match(item):
                            errors.append(f"{label}.references.{rk}: tag '{item}' violates VEO v9.5 single-word Day-prefixed camelCase rule.")
        # W04 macro prop check
        world_id = str(meta.get("world_id", "")).upper() if isinstance(meta, dict) else ""
        if "W04" in world_id and isinstance(refs_obj, dict) and refs_obj.get("props") and refs_obj.get("locations"):
            errors.append(f"{label}: W04 macro prop scene must set references.locations=[].")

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

        # Audio / Dialogue lock (optional in unified VEO v9.5 schema)
        audio = obj.get("audio_and_voice_lock")
        if isinstance(audio, dict):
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
    v90: bool = False,
    strict_floor: bool = True,
) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    depth_report: dict[str, Any] = {}
    dna_report: dict[str, Any] = {}

    als_obj: dict[str, Any] | None = None
    cms_obj: dict[str, Any] | None = None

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
                    f"v9.0 Depth Floor ({fname}): {wc}w (~{est_pages}p) < required "
                    f"{min_wc}w (~{round(min_wc / 350.0, 1)}p minimum)!"
                )
                if check_depth or v90:
                    errors.append(msg)
                else:
                    warnings.append(msg)
            # Anti-Append Banner Check
            for pat in APPEND_BANNER_PATTERNS:
                m = re.search(pat, text, flags=re.IGNORECASE)
                if m:
                    errors.append(
                        f"v9.0 Anti-Append Violation in {fname}: lazy override banner '{m.group(0)}' detected "
                        "(rewrite IN-PLACE cleanly!)."
                    )
        if fname.endswith(".json"):
            try:
                parsed = json.loads(text)
                if fname == "ASSET_LIBRARY_SPEC.json" and isinstance(parsed, dict):
                    als_obj = parsed
                elif fname == "CHANNEL_MASTER_SPEC.json" and isinstance(parsed, dict):
                    cms_obj = parsed
            except Exception as exc:
                errors.append(f"{fname} invalid JSON: {exc}")
        if fname in {"02_scene_breakdown_maker.txt", "03_prompting_engine.txt"}:
            warnings.extend(_scan_ip_leaks(text, fname))
        if fname == "03_prompting_engine.txt":
            errors.extend(_scan_unsafe_negative_triggers(text, fname))

    req_char_sheets = _detect_requires_character_sheets(niche_dir, als=als_obj, cms=cms_obj)

    # v9.0 Smart ASSET_LIBRARY_SPEC.json DNA/Lock word-count & MIN 60 total check
    if isinstance(als_obj, dict):
        dna_report = _audit_asset_library_spec(
            als_obj,
            dna_min=dna_min,
            requires_character_sheets=req_char_sheets,
        )
        if dna_report["checked"] == 0 and (dna_min > 0 or v90):
            errors.append(
                "v9.0 Continuity/DNA Bank (ASSET_LIBRARY_SPEC.json): 0 DNA or B-Roll lock descriptions found!"
            )
        elif dna_report["checked"] > 0 and dna_report["below_min_count"] > 0:
            d_msg = (
                f"v9.0 DNA/Lock Floor (ASSET_LIBRARY_SPEC.json): {dna_report['below_min_count']}/{dna_report['checked']} "
                f"sheet/lock description(s) below {dna_report['threshold']} words (min found={dna_report['min_words_found']}w)!"
            )
            if dna_min > 0 or v90:
                errors.append(d_msg)
            else:
                warnings.append(d_msg)

        decl_tot = dna_report.get("declared_total_assets")
        if decl_tot is not None and decl_tot < MIN_ASSET_TOTAL_V90:
            a_msg = (
                f"v9.0 Asset/Continuity Bank Floor (ASSET_LIBRARY_SPEC.json): declared total={decl_tot} < "
                f"v9.0 MIN {MIN_ASSET_TOTAL_V90}!"
            )
            if v90 and strict_floor:
                errors.append(a_msg)
            else:
                warnings.append(a_msg)

        # Smart character-sheet enforcement:
        # - If requires_character_sheets is False (e.g. CH_001 the_opening), chr==0 / missing chr* sheets is 100% VALID!
        # - If requires_character_sheets is True (other 9 active channels), chr count (if declared) must be > 0.
        if req_char_sheets and v90 and strict_floor:
            decl_chr = dna_report.get("declared_chr_assets")
            if decl_chr is not None and decl_chr <= 0:
                errors.append(
                    "v9.0 Character Sheet Law: requires_character_sheets=true, so asset_counts.chr must be > 0!"
                )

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

    if isinstance(cms_obj, dict) and style_comp:
        m_lock = str(cms_obj.get("prompting_rules", {}).get("master_flow_style_lock", ""))
        for bz in ps.check_medium_lock_buzzwords(m_lock, style_comp):
            errors.append(f"CHANNEL_MASTER_SPEC.json master_flow_style_lock: {bz}")
        # Also run Medium-Lock Buzzword Blocker on 03_prompting_engine.txt for strict 2D modes when v90 is active
        pe_p = niche_dir / "03_prompting_engine.txt"
        if v90 and pe_p.is_file() and style_comp in {"sticky", "flat_vector", "simple_2d"}:
            pe_txt = pe_p.read_text(encoding="utf-8-sig")
            # Strip negative_prompt lines and instructional warning lines mentioning banned buzzwords
            for j_m in re.finditer(r"\"visual_prompt\"\s*:\s*\"((?:[^\"\\]|\\.)*)\"", pe_txt):
                for bz in ps.check_medium_lock_buzzwords(j_m.group(1), style_comp):
                    errors.append(f"03_prompting_engine.txt visual_prompt: {bz}")

    return {
        "passed": len(errors) == 0,
        "validator_version": VALIDATOR_VERSION,
        "errors": errors,
        "warnings": warnings,
        "stats": {
            "dir": str(niche_dir),
            "style_complexity": style_comp,
            "requires_character_sheets": req_char_sheets,
            "depth_report": depth_report,
            "dna_report": dna_report,
            "min_asset_total_v90": MIN_ASSET_TOTAL_V90,
            "min_dna_words_v90": MIN_DNA_WORDS_V90,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Validate Niche Factory v9.0 assets, JSON prompts, or channel folder "
            "(Act 6-8+p>=2800w / Breakdown 40+p>=14000w / Prompting 15+p>=5250w / Smart Char-Sheet + MIN 60 assets / MIN 90w DNA)"
        )
    )
    parser.add_argument("--assets", default="")
    parser.add_argument("--prompts", default="")
    parser.add_argument("--dir", default="")
    parser.add_argument("--channel", default="default")
    parser.add_argument("--style-complexity", default="")
    parser.add_argument("--soft-floor", action="store_true", help="Downgrade asset floor errors to warnings (legacy audits)")
    parser.add_argument("--no-char-sheets", action="store_true", help="Allow 0 chr* sheets for B-Roll Lock-Sheet channels")
    parser.add_argument("--check-depth", action="store_true", help="Hard-fail if .txt packs are below v9.0 floors (2800w/14000w/5250w)")
    parser.add_argument("--check-dna-min", type=int, default=0, help="Hard-fail DNA/lock sheets below N words (recommended: 90)")
    parser.add_argument("--v95", action="store_true", help="Enforce full v9.5/v9.0 strictness (depth floors + smart char-sheet + MIN 60 + MIN 90w DNA + VEO v9.5 hygiene)")
    parser.add_argument("--v90", action="store_true", help="Alias for --v95 strictness")
    parser.add_argument("--v80", action="store_true", help="Backwards-compatible alias for --v95 strictness")
    args = parser.parse_args()

    strict_v90 = bool(args.v95 or args.v90 or args.v80)

    results: dict[str, Any] = {}
    all_passed = True
    if args.assets:
        res = validate_assets_file(
            Path(args.assets),
            channel=args.channel,
            strict_floor=not args.soft_floor,
            v90=strict_v90,
            dna_min=args.check_dna_min if args.check_dna_min > 0 else (MIN_DNA_WORDS_V90 if strict_v90 else 0),
            no_char_sheets=args.no_char_sheets,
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
            v90=strict_v90,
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
