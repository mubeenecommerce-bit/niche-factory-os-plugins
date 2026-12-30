"""VEO Studio v9.5 Pre-Flight Validator.

Validates VEO-ready episode folders (`Reference_Sheets.txt` + `Prompts.txt`) and
full 40-video packs (10 channels x 4 days) against all 9 Mandatory VEO Studio v9.5 Rules.

CLI:
  python veo_preflight_validator.py --dir <channel_or_day_dir> [--json]
  python veo_preflight_validator.py --root <40_video_pack_root> [--json]

Exit codes:
  0 = PASS (0 errors)
  1 = FAIL (>=1 errors)
  2 = Usage / path error
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

VALIDATOR_VERSION = "9.5.0"

# Exact single-word camelCase Day-prefixed filename/tag format:
#   d1chrFather, d2locBridgeWide, d3prpBlackBox, d4vehSubmarine
TAG_PATTERN = re.compile(r"^d([1-9]\d*)(chr|loc|prp|veh|brl|env|obj|lck)([A-Za-z0-9]+)$")
BAD_TAG_CHARS_RE = re.compile(r"[@#_\.\s]")

DAY_FOLDER_RE = re.compile(r"(?:^|[^A-Za-z0-9])day[\s_\-]*0*([1-9]\d*)(?:[^0-9]|$)", re.IGNORECASE)
CH_ID_RE = re.compile(r"(CH_\d{3})", re.IGNORECASE)

EMPTY_LOC_CORE = "Completely EMPTY environment plate"
EMPTY_LOC_FULL = (
    "Completely EMPTY environment plate: zero people, zero characters, zero pilots, "
    "zero hero objects, zero tools, zero foreground props, zero text."
)

REQUIRED_TOP_KEYS = [
    "scene_meta",
    "references",
    "visual_prompt",
    "entity_dna_lock",
    "camera",
    "visual_style",
    "negative_prompt",
]
REQUIRED_SCENE_META_KEYS = [
    "scene_id",
    "channel_id",
    "day_prefix",
    "world_id",
    "prompt_system_id",
    "duration_seconds",
    "aspect_ratio",
    "render_mode",
]
REQUIRED_REF_KEYS = ["characters", "locations", "props"]
REQUIRED_CAMERA_KEYS = ["shot_size", "angle", "movement"]

TWO_D_CHANNELS = {"CH_009", "CH_011", "CH_014"}
NO_CHAR_SHEET_CHANNELS = {"CH_001"}

TWO_D_BUZZWORD_PATTERNS = [
    (r"\b3d\b", "3d"),
    (r"\bphotoreal(?:istic)?\b", "photoreal"),
    (r"\bvolumetric\b", "volumetric"),
    (r"\bunreal(?:\s+engine)?\b", "unreal"),
    (r"\boctane(?:\s+render)?\b", "octane"),
    (r"\bcgi\b", "cgi"),
]

REGIME_HATE_PATTERNS = [
    r"\bswastikas?\b",
    r"\bhakenkreuz\b",
    r"\bthird\s+reich\s+emblem(?:s)?\b",
    r"\bnazi\s+(?:emblem|flag|insignia|symbol|armband)(?:s)?\b",
    r"\bss\s+(?:bolts?|runes?)\b",
    r"\bku\s+klux\b",
]

WHITEWASH_TERMS = [
    "pure white background",
    "harsh white light",
    "overexposed glow",
    "bright lens flare",
    "blinding white",
]

META_TOKEN_PATTERNS = [
    (r"\bpost[\s\-_]?edit\b", "POST-EDIT"),
    (r"\btelemetry\b", "TELEMETRY"),
    (r"\boverlay\b", "OVERLAY"),
    (r"\bedit[\s\-_]?only\b", "EDIT-ONLY"),
    (r"\blower[\s\-_]?third\b", "LOWER-THIRD"),
]

ANGLE_SUFFIXES = (
    "Establishing",
    "Overhead",
    "Interior",
    "Exterior",
    "Reverse",
    "Closeup",
    "Medium",
    "Corner",
    "Master",
    "Detail",
    "Center",
    "Centre",
    "Angle1",
    "Angle2",
    "Angle3",
    "AngleA",
    "AngleB",
    "AngleC",
    "Front",
    "Back",
    "Rear",
    "Side",
    "Wide",
    "High",
    "Low",
    "Mid",
    "Top",
    "Left",
    "Right",
    "Alt",
    "Rev",
    "Close",
    "Tight",
    "Entry",
    "Exit",
    "Pan",
    "Pov",
    "POV",
    "Ots",
    "OTS",
    "Over",
    "Macro",
    "Iso",
    "ISO",
)


def _is_negated(text: str, start_idx: int) -> bool:
    prefix = text[max(0, start_idx - 32) : start_idx].lower()
    return bool(
        re.search(
            r"\b(?:no|not|zero|without|never|ban|banned|avoid|free\s+of|strip|strips|zero\-|non\-)\s*$",
            prefix,
        )
    )


def _word_count(text: str) -> int:
    return len(text.split()) if text else 0


def _infer_expected_day_prefix(day_dir: Path) -> str:
    m = DAY_FOLDER_RE.search(day_dir.name)
    if m:
        return f"d{int(m.group(1))}"
    return ""


def _infer_channel_id(path: Path) -> str:
    for part in reversed(path.parts):
        m = CH_ID_RE.search(part)
        if m:
            return m.group(1).upper()
    return ""


def _location_base_stem(tag: str) -> str:
    m = TAG_PATTERN.match(tag)
    if not m:
        return tag.lower()
    prefix = f"d{m.group(1)}{m.group(2)}"
    rest = m.group(3)
    # Strip trailing angle suffix(es) if stem remains non-empty
    changed = True
    while changed and rest:
        changed = False
        for suf in ANGLE_SUFFIXES:
            if rest.endswith(suf) and len(rest) > len(suf):
                rest = rest[: -len(suf)]
                changed = True
                break
        if not changed and len(rest) > 2 and rest[-1].isdigit() and rest[-2].isalpha():
            # e.g. d1locDeck1 / d1locDeck2
            rest = rest[:-1]
            changed = True
    return (prefix + rest).lower()


def _check_tag_syntax(tag: str, expected_day: str, where: str, errors: list[str]) -> bool:
    if not isinstance(tag, str) or not tag:
        errors.append(f"{where}: empty or non-string tag {tag!r}")
        return False
    if BAD_TAG_CHARS_RE.search(tag):
        errors.append(f"{where}: invalid character (@/#/underscore/dot/space) in tag '{tag}'")
        return False
    m = TAG_PATTERN.match(tag)
    if not m:
        errors.append(
            f"{where}: tag '{tag}' does not match VEO v9.5 camelCase format "
            "'d<N><chr|loc|prp|veh|brl|env|obj|lck><Name>'"
        )
        return False
    if expected_day and f"d{m.group(1)}" != expected_day:
        errors.append(
            f"{where}: tag '{tag}' has day prefix 'd{m.group(1)}' but folder expects '{expected_day}'"
        )
        return False
    return True


def _scan_regime_hate(text: str, where: str, errors: list[str]) -> None:
    for pat in REGIME_HATE_PATTERNS:
        m = re.search(pat, text, flags=re.IGNORECASE)
        if m:
            errors.append(
                f"{where}: unsafe regime/hate token '{m.group(0)}' (banned everywhere, even in negative_prompt)"
            )


def _scan_whitewash(text: str, where: str, errors: list[str]) -> None:
    low = text.lower()
    for term in WHITEWASH_TERMS:
        idx = low.find(term)
        if idx != -1 and not _is_negated(text, idx):
            errors.append(f"{where}: white-wash trigger '{term}'")


def _scan_meta_tokens(text: str, where: str, errors: list[str]) -> None:
    for pat, label in META_TOKEN_PATTERNS:
        for m in re.finditer(pat, text, flags=re.IGNORECASE):
            if not _is_negated(text, m.start()):
                errors.append(f"{where}: banned meta-token '{label}' (matched '{m.group(0)}')")


def _scan_2d_buzzwords(text: str, where: str, channel_id: str, errors: list[str]) -> None:
    if channel_id not in TWO_D_CHANNELS:
        return
    for pat, label in TWO_D_BUZZWORD_PATTERNS:
        for m in re.finditer(pat, text, flags=re.IGNORECASE):
            if not _is_negated(text, m.start()):
                errors.append(f"{where}: banned 2D buzzword '{label}' on {channel_id} (matched '{m.group(0)}')")


def parse_reference_sheets(
    path: Path,
    expected_day: str,
    channel_id: str,
) -> tuple[dict[str, str], list[str], list[str]]:
    """Parse Reference_Sheets.txt strictly as <tag>\\n<prompt>=90w pairs."""
    errors: list[str] = []
    warnings: list[str] = []
    assets: dict[str, str] = {}

    if not path.is_file():
        errors.append(f"Missing Reference_Sheets.txt at {path}")
        return assets, errors, warnings

    raw_lines = path.read_text(encoding="utf-8-sig").splitlines()
    lines: list[tuple[int, str]] = [(i + 1, ln.strip()) for i, ln in enumerate(raw_lines) if ln.strip()]

    if not lines:
        errors.append("Reference_Sheets.txt is empty")
        return assets, errors, warnings

    idx = 0
    while idx < len(lines):
        lineno, tag_line = lines[idx]

        # Reject junk header / rule lines / markdown / prose lines where a single-word tag is expected
        if not TAG_PATTERN.match(tag_line):
            # Give a crisp diagnostic for common junk patterns
            if (
                tag_line.startswith(("#", "-", "*", "`", "STORY:", "NOTE:", "RULE:", "All "))
                or " " in tag_line
                or BAD_TAG_CHARS_RE.search(tag_line)
            ):
                errors.append(
                    f"Reference_Sheets.txt:{lineno}: junk/invalid asset filename line '{tag_line[:80]}' "
                    "(must be exact single-word d<N><type><Name> tag; zero header/rule lines allowed)"
                )
            else:
                errors.append(
                    f"Reference_Sheets.txt:{lineno}: invalid tag '{tag_line[:80]}'"
                )
            # If the next line looks like a real tag, skip just this junk line;
            # if it looks like a prompt belonging to this bad tag, skip both to prevent cascading noise.
            if idx + 1 < len(lines) and _word_count(lines[idx + 1][1]) >= 20:
                idx += 2
            else:
                idx += 1
            continue

        tag = tag_line
        _check_tag_syntax(tag, expected_day, f"Reference_Sheets.txt:{lineno}", errors)

        if tag in assets:
            errors.append(f"Reference_Sheets.txt:{lineno}: duplicate asset tag '{tag}'")

        if idx + 1 >= len(lines):
            errors.append(f"Reference_Sheets.txt:{lineno}: tag '{tag}' has no prompt line following it")
            break

        p_lineno, prompt_line = lines[idx + 1]
        if TAG_PATTERN.match(prompt_line):
            errors.append(f"Reference_Sheets.txt:{lineno}: tag '{tag}' is missing its prompt line before '{prompt_line}'")
            idx += 1
            continue

        wc = _word_count(prompt_line)
        if wc < 90:
            errors.append(
                f"Reference_Sheets.txt:{p_lineno} ({tag}): prompt too short ({wc}w < required 90w)"
            )
        elif wc < 95:
            warnings.append(
                f"Reference_Sheets.txt:{p_lineno} ({tag}): prompt is {wc}w (recommended 95-150w)"
            )

        if re.match(r"^d\d+loc", tag):
            if EMPTY_LOC_CORE.lower() not in prompt_line.lower():
                errors.append(
                    f"Reference_Sheets.txt:{p_lineno} ({tag}): location plate missing required "
                    f"'{EMPTY_LOC_CORE}'"
                )
            elif not prompt_line.rstrip().endswith(EMPTY_LOC_FULL):
                warnings.append(
                    f"Reference_Sheets.txt:{p_lineno} ({tag}): location plate does not end verbatim with "
                    f"'{EMPTY_LOC_FULL}'"
                )

        _scan_regime_hate(prompt_line, f"Reference_Sheets.txt:{p_lineno} ({tag})", errors)
        _scan_whitewash(prompt_line, f"Reference_Sheets.txt:{p_lineno} ({tag})", errors)
        _scan_meta_tokens(prompt_line, f"Reference_Sheets.txt:{p_lineno} ({tag})", errors)
        _scan_2d_buzzwords(prompt_line, f"Reference_Sheets.txt:{p_lineno} ({tag})", channel_id, errors)

        assets[tag] = prompt_line
        idx += 2

    if channel_id in NO_CHAR_SHEET_CHANNELS:
        chr_tags = [t for t in assets if re.match(r"^d\d+chr", t)]
        if chr_tags:
            warnings.append(
                f"{channel_id} normally has requires_character_sheets=false, found {len(chr_tags)} chr tags: {chr_tags[:5]}"
            )

    return assets, errors, warnings


def parse_prompts_txt(path: Path) -> tuple[str, list[dict[str, Any]], list[str]]:
    """Parse Prompts.txt: Line 1 'STORY: <Title>', followed by bare standalone JSON objects."""
    errors: list[str] = []
    if not path.is_file():
        return "", [], [f"Missing Prompts.txt at {path}"]

    text = path.read_text(encoding="utf-8-sig")
    stripped_lines = text.splitlines()
    if not stripped_lines:
        return "", [], ["Prompts.txt is empty"]

    first_line = stripped_lines[0].strip()
    if not first_line.startswith("STORY:") or not first_line[6:].strip():
        errors.append(
            f"Prompts.txt:1: Line 1 must be 'STORY: <Exact Title>', got '{first_line[:80]}'"
        )
        title = ""
    else:
        title = first_line[6:].strip()

    body = "\n".join(stripped_lines[1:])

    if "```" in body:
        errors.append("Prompts.txt: markdown code fences (```) are forbidden; output bare standalone JSON objects")

    if re.search(r"^\s*SC_\d+\s*\|", body, flags=re.MULTILINE):
        errors.append("Prompts.txt: 'SC_001 |' prefix labels are forbidden; output bare standalone JSON objects")

    decoder = json.JSONDecoder()
    objs: list[dict[str, Any]] = []
    pos = 0
    n = len(body)
    while pos < n:
        while pos < n and body[pos].isspace():
            pos += 1
        if pos >= n:
            break
        if body[pos] != "{":
            # Find offending snippet
            line_num = body.count("\n", 0, pos) + 2
            snippet = body[pos : pos + 60].splitlines()[0]
            errors.append(
                f"Prompts.txt:{line_num}: expected bare standalone '{{' JSON object, found '{snippet}'"
            )
            next_brace = body.find("{", pos + 1)
            if next_brace == -1:
                break
            pos = next_brace
            continue
        try:
            obj, end = decoder.raw_decode(body, pos)
        except json.JSONDecodeError as exc:
            line_num = body.count("\n", 0, pos) + 2
            errors.append(f"Prompts.txt:{line_num}: invalid JSON object ({exc.msg})")
            next_brace = body.find("\n{", pos + 1)
            if next_brace == -1:
                break
            pos = next_brace + 1
            continue
        if not isinstance(obj, dict):
            line_num = body.count("\n", 0, pos) + 2
            errors.append(f"Prompts.txt:{line_num}: JSON entry must be an object, got {type(obj).__name__}")
        else:
            objs.append(obj)
        pos = end

    if not objs:
        errors.append("Prompts.txt: parsed 0 JSON scene objects")

    return title, objs, errors


def validate_day_dir(day_dir: Path) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    expected_day = _infer_expected_day_prefix(day_dir)
    channel_id = _infer_channel_id(day_dir)

    ref_path = day_dir / "Reference_Sheets.txt"
    prompts_path = day_dir / "Prompts.txt"

    assets, ref_errs, ref_warns = parse_reference_sheets(ref_path, expected_day, channel_id)
    errors.extend(ref_errs)
    warnings.extend(ref_warns)

    title, scenes, p_errs = parse_prompts_txt(prompts_path)
    errors.extend(p_errs)

    if not channel_id and scenes:
        sm0 = scenes[0].get("scene_meta", {})
        if isinstance(sm0, dict) and sm0.get("channel_id"):
            channel_id = str(sm0["channel_id"]).upper()

    loc_usage: Counter[str] = Counter()
    used_tags: set[str] = set()
    dna_word_counts: list[int] = []
    camera_angles: set[str] = set()
    ref_word_counts = [_word_count(v) for v in assets.values()]

    for i, obj in enumerate(scenes, start=1):
        meta = obj.get("scene_meta")
        sc_label = (
            str(meta.get("scene_id", f"scene#{i}"))
            if isinstance(meta, dict)
            else f"scene#{i}"
        )

        # Required top-level keys
        missing_top = [k for k in REQUIRED_TOP_KEYS if k not in obj]
        if missing_top:
            errors.append(f"{sc_label}: missing required top-level key(s): {missing_top}")

        # scene_meta checks
        world_id = ""
        if not isinstance(meta, dict):
            errors.append(f"{sc_label}: scene_meta must be a JSON object")
        else:
            missing_meta = [k for k in REQUIRED_SCENE_META_KEYS if k not in meta]
            if missing_meta:
                errors.append(f"{sc_label}: scene_meta missing key(s): {missing_meta}")
            if "file_prefix" in meta and "..." in str(meta.get("file_prefix", "")):
                errors.append(f"{sc_label}: scene_meta.file_prefix contains forbidden '...' dots")
            dp = str(meta.get("day_prefix", ""))
            if expected_day and dp and dp != expected_day:
                errors.append(
                    f"{sc_label}: scene_meta.day_prefix '{dp}' does not match folder '{expected_day}'"
                )
            sc_ch = str(meta.get("channel_id", "")).upper()
            if channel_id and sc_ch and sc_ch != channel_id:
                warnings.append(
                    f"{sc_label}: scene_meta.channel_id '{sc_ch}' differs from folder '{channel_id}'"
                )
            world_id = str(meta.get("world_id", "")).upper()

        # references checks
        refs = obj.get("references")
        active_tags: list[str] = []
        loc_refs: list[str] = []
        prop_refs: list[str] = []
        if not isinstance(refs, dict):
            errors.append(f"{sc_label}: references must be a JSON object")
        else:
            for rk in REQUIRED_REF_KEYS:
                if rk not in refs or not isinstance(refs[rk], list):
                    errors.append(f"{sc_label}: references.{rk} must be a list")
            char_refs = refs.get("characters", []) if isinstance(refs.get("characters"), list) else []
            loc_refs = refs.get("locations", []) if isinstance(refs.get("locations"), list) else []
            prop_refs = refs.get("props", []) if isinstance(refs.get("props"), list) else []

            for grp_name, grp in (("characters", char_refs), ("locations", loc_refs), ("props", prop_refs)):
                for tag in grp:
                    if _check_tag_syntax(tag, expected_day, f"{sc_label}.references.{grp_name}", errors):
                        used_tags.add(tag)
                        active_tags.append(tag)
                        if assets and tag not in assets:
                            errors.append(
                                f"{sc_label}.references.{grp_name}: tag '{tag}' missing from Reference_Sheets.txt"
                            )
                        if grp_name == "locations":
                            loc_usage[tag] += 1

        # W04 macro prop rule
        if "W04" in world_id and prop_refs and loc_refs:
            errors.append(
                f"{sc_label}: W04 macro prop scene with non-empty props {prop_refs} MUST have references.locations=[] "
                f"(found {loc_refs})"
            )

        # entity_dna_lock checks
        dna_lock = obj.get("entity_dna_lock")
        if not isinstance(dna_lock, dict):
            errors.append(f"{sc_label}: entity_dna_lock must be a JSON object")
        else:
            for tag, desc in dna_lock.items():
                _check_tag_syntax(tag, expected_day, f"{sc_label}.entity_dna_lock", errors)
                if assets and tag not in assets:
                    errors.append(
                        f"{sc_label}.entity_dna_lock: tag '{tag}' missing from Reference_Sheets.txt"
                    )
                if not isinstance(desc, str):
                    errors.append(f"{sc_label}.entity_dna_lock.{tag}: value must be a string")
                    continue
                wc = _word_count(desc)
                dna_word_counts.append(wc)
                if wc < 25:
                    errors.append(
                        f"{sc_label}.entity_dna_lock.{tag}: {wc}w < minimum 25w (target 30-50w)"
                    )
                elif wc > 58:
                    errors.append(
                        f"{sc_label}.entity_dna_lock.{tag}: {wc}w > hard max 58w (target 30-50w)"
                    )
                elif wc > 55:
                    warnings.append(
                        f"{sc_label}.entity_dna_lock.{tag}: {wc}w slightly above 55w target (keep 30-50w)"
                    )

        # camera checks
        cam = obj.get("camera")
        if not isinstance(cam, dict):
            errors.append(f"{sc_label}: camera must be a JSON object")
        else:
            for ck in REQUIRED_CAMERA_KEYS:
                if not str(cam.get(ck, "")).strip():
                    errors.append(f"{sc_label}: camera.{ck} missing or empty")
            ang = str(cam.get("angle", "")).strip()
            if ang:
                camera_angles.add(re.sub(r"\s+", " ", ang.lower()))

        # visual_prompt checks
        vp = obj.get("visual_prompt")
        if not isinstance(vp, str) or not vp.strip():
            errors.append(f"{sc_label}: visual_prompt missing or empty")
        else:
            vp_s = vp.strip()
            if re.match(r"^(?:SC_\d+|@|#|\.\.\.)", vp_s):
                errors.append(
                    f"{sc_label}: visual_prompt starts with forbidden prefix '{vp_s[:24]}'"
                )
            if active_tags:
                head = vp_s[:240]
                if not any(t in vp_s for t in active_tags):
                    errors.append(
                        f"{sc_label}: visual_prompt does not reference any active tag from {active_tags[:4]}"
                    )
                elif not any(t in head for t in active_tags):
                    warnings.append(
                        f"{sc_label}: active tag(s) do not appear in the opening 240 chars of visual_prompt"
                    )
            _scan_regime_hate(vp_s, f"{sc_label}.visual_prompt", errors)
            _scan_whitewash(vp_s, f"{sc_label}.visual_prompt", errors)
            _scan_meta_tokens(vp_s, f"{sc_label}.visual_prompt", errors)
            _scan_2d_buzzwords(vp_s, f"{sc_label}.visual_prompt", channel_id, errors)

        # visual_style checks
        vs = obj.get("visual_style")
        if not isinstance(vs, str) or not vs.strip():
            errors.append(f"{sc_label}: visual_style missing or empty")
        else:
            _scan_regime_hate(vs, f"{sc_label}.visual_style", errors)
            _scan_2d_buzzwords(vs, f"{sc_label}.visual_style", channel_id, errors)

        # negative_prompt checks (regime/hate banned EVEN here!)
        np_txt = obj.get("negative_prompt")
        if not isinstance(np_txt, str) or not np_txt.strip():
            errors.append(f"{sc_label}: negative_prompt missing or empty")
        else:
            _scan_regime_hate(np_txt, f"{sc_label}.negative_prompt", errors)

    # Multi-angle location coverage (>10 uses must have >=2 angle plates sharing base stem)
    stem_to_plates: dict[str, set[str]] = defaultdict(set)
    for t in assets:
        if re.match(r"^d\d+loc", t):
            stem_to_plates[_location_base_stem(t)].add(t)

    for loc_tag, count in loc_usage.items():
        if count > 10:
            stem = _location_base_stem(loc_tag)
            plates = stem_to_plates.get(stem, {loc_tag})
            if len(plates) < 2:
                errors.append(
                    f"Multi-angle location violation: '{loc_tag}' used {count}x (>10) with only 1 plate "
                    f"for stem '{stem}' (add >=2 angle plates, e.g. Wide + Side/Low!)"
                )

    # Camera diversity check (>=15 distinct angles for episodes >=50 scenes)
    if len(scenes) >= 50 and len(camera_angles) < 15:
        errors.append(
            f"Camera diversity violation: only {len(camera_angles)} distinct camera.angle values "
            f"across {len(scenes)} scenes (requires >=15!)"
        )

    all_day_tags = set(assets.keys()) | used_tags

    return {
        "path": str(day_dir),
        "channel_id": channel_id,
        "day_prefix": expected_day,
        "story_title": title,
        "passed": len(errors) == 0,
        "error_count": len(errors),
        "warning_count": len(warnings),
        "errors": errors,
        "warnings": warnings,
        "stats": {
            "scenes": len(scenes),
            "ref_assets": len(assets),
            "ref_chr": sum(1 for t in assets if re.match(r"^d\d+chr", t)),
            "ref_loc": sum(1 for t in assets if re.match(r"^d\d+loc", t)),
            "ref_prp": sum(1 for t in assets if re.match(r"^d\d+prp", t)),
            "ref_words_min": min(ref_word_counts) if ref_word_counts else 0,
            "ref_words_avg": round(sum(ref_word_counts) / len(ref_word_counts), 1) if ref_word_counts else 0,
            "dna_lock_count": len(dna_word_counts),
            "dna_words_min": min(dna_word_counts) if dna_word_counts else 0,
            "dna_words_max": max(dna_word_counts) if dna_word_counts else 0,
            "dna_words_avg": round(sum(dna_word_counts) / len(dna_word_counts), 1) if dna_word_counts else 0,
            "unique_camera_angles": len(camera_angles),
        },
        "_all_tags": sorted(all_day_tags),
    }


def validate_channel_dir(channel_dir: Path) -> dict[str, Any]:
    # Direct single-day dir check
    if (channel_dir / "Prompts.txt").is_file() or (channel_dir / "Reference_Sheets.txt").is_file():
        res = validate_day_dir(channel_dir)
        tags = res.pop("_all_tags", [])
        return {
            "mode": "single_day",
            "path": str(channel_dir),
            "passed": res["passed"],
            "days": [res],
            "cross_day_errors": [],
            "total_scenes": res["stats"]["scenes"],
            "total_errors": res["error_count"],
            "unique_tags": len(tags),
        }

    day_dirs = sorted(
        d for d in channel_dir.iterdir()
        if d.is_dir() and DAY_FOLDER_RE.search(d.name)
    )
    if not day_dirs:
        return {
            "mode": "channel",
            "path": str(channel_dir),
            "passed": False,
            "days": [],
            "cross_day_errors": [f"No Day_* folders or Prompts.txt found in {channel_dir}"],
            "total_scenes": 0,
            "total_errors": 1,
        }

    day_results: list[dict[str, Any]] = []
    tag_to_days: dict[str, list[str]] = defaultdict(list)
    total_scenes = 0
    total_errors = 0

    for dd in day_dirs:
        r = validate_day_dir(dd)
        tags = r.pop("_all_tags", [])
        for t in tags:
            tag_to_days[t].append(dd.name)
        total_scenes += r["stats"]["scenes"]
        total_errors += r["error_count"]
        day_results.append(r)

    cross_day_errors: list[str] = []
    for tag, days in sorted(tag_to_days.items()):
        if len(set(days)) > 1:
            cross_day_errors.append(
                f"Cross-day tag reuse in {channel_dir.name}: '{tag}' reused across {sorted(set(days))}"
            )
    total_errors += len(cross_day_errors)

    return {
        "mode": "channel",
        "path": str(channel_dir),
        "channel_id": _infer_channel_id(channel_dir),
        "passed": total_errors == 0,
        "days_checked": len(day_results),
        "days_passed": sum(1 for r in day_results if r["passed"]),
        "total_scenes": total_scenes,
        "total_errors": total_errors,
        "cross_day_errors": cross_day_errors,
        "days": day_results,
    }


def validate_root(root_dir: Path) -> dict[str, Any]:
    channel_dirs = sorted(
        d for d in root_dir.iterdir()
        if d.is_dir() and not d.name.startswith("_") and CH_ID_RE.search(d.name)
    )
    if not channel_dirs:
        return {
            "mode": "root",
            "path": str(root_dir),
            "validator_version": VALIDATOR_VERSION,
            "passed": False,
            "errors": [f"No CH_* channel directories found in {root_dir}"],
            "channels": [],
        }

    ch_results = [validate_channel_dir(cd) for cd in channel_dirs]
    total_days = sum(c.get("days_checked", len(c.get("days", []))) for c in ch_results)
    days_passed = sum(c.get("days_passed", sum(1 for d in c.get("days", []) if d["passed"])) for c in ch_results)
    total_scenes = sum(c.get("total_scenes", 0) for c in ch_results)
    total_errors = sum(c.get("total_errors", 0) for c in ch_results)

    return {
        "mode": "root",
        "path": str(root_dir),
        "validator_version": VALIDATOR_VERSION,
        "passed": total_errors == 0,
        "channels_checked": len(ch_results),
        "days_checked": total_days,
        "days_passed": days_passed,
        "total_scenes": total_scenes,
        "total_errors": total_errors,
        "channels": ch_results,
    }


def _print_human(report: dict[str, Any]) -> None:
    status = "PASS" if report["passed"] else "FAIL"
    print(f"=== VEO Studio v{VALIDATOR_VERSION} Pre-Flight Validator: {status} ===")
    print(f"Path: {report['path']}")
    if report["mode"] == "root":
        print(
            f"Summary: {report['channels_checked']} channels | "
            f"{report['days_passed']}/{report['days_checked']} videos PASS | "
            f"{report['total_scenes']} scenes | {report['total_errors']} errors"
        )
        for ch in report.get("channels", []):
            ch_flag = "PASS" if ch["passed"] else "FAIL"
            print(
                f"\n[{ch_flag}] {Path(ch['path']).name} "
                f"({ch.get('days_passed', 0)}/{ch.get('days_checked', 0)} videos, "
                f"{ch.get('total_scenes', 0)} scenes, {ch.get('total_errors', 0)} errors)"
            )
            for ce in ch.get("cross_day_errors", []):
                print(f"  [ERROR] {ce}")
            for d in ch.get("days", []):
                st = d["stats"]
                df = "PASS" if d["passed"] else "FAIL"
                print(
                    f"  [{df}] {Path(d['path']).name}: {st['scenes']} sc | "
                    f"{st['ref_assets']} refs (min={st['ref_words_min']}w avg={st['ref_words_avg']}w) | "
                    f"dna(min={st['dna_words_min']}w max={st['dna_words_max']}w avg={st['dna_words_avg']}w) | "
                    f"angles={st['unique_camera_angles']} | errs={d['error_count']} warns={d['warning_count']}"
                )
                for e in d["errors"][:15]:
                    print(f"      [ERROR] {e}")
                if len(d["errors"]) > 15:
                    print(f"      ... +{len(d['errors']) - 15} more errors")
    else:
        for ce in report.get("cross_day_errors", []):
            print(f"[ERROR] {ce}")
        for d in report.get("days", []):
            st = d["stats"]
            df = "PASS" if d["passed"] else "FAIL"
            print(
                f"[{df}] {Path(d['path']).name}: {st['scenes']} sc | "
                f"{st['ref_assets']} refs (min={st['ref_words_min']}w avg={st['ref_words_avg']}w) | "
                f"dna(min={st['dna_words_min']}w max={st['dna_words_max']}w avg={st['dna_words_avg']}w) | "
                f"angles={st['unique_camera_angles']} | errs={d['error_count']} warns={d['warning_count']}"
            )
            for e in d["errors"][:25]:
                print(f"  [ERROR] {e}")
            if len(d["errors"]) > 25:
                print(f"  ... +{len(d['errors']) - 25} more errors")
            for w in d["warnings"][:10]:
                print(f"  [WARN]  {w}")


def main() -> int:
    ap = argparse.ArgumentParser(description="VEO Studio v9.5 Pre-Flight Validator")
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--dir", help="Single episode Day_* dir OR single channel CH_* dir")
    group.add_argument("--root", help="40-video pack root containing CH_* channel dirs")
    ap.add_argument("--json", action="store_true", help="Output full JSON report")
    args = ap.parse_args()

    target = Path(args.dir if args.dir else args.root)
    if not target.exists():
        print(f"ERROR: Path does not exist: {target}", file=sys.stderr)
        return 2

    report = validate_channel_dir(target) if args.dir else validate_root(target)
    report["validator_version"] = VALIDATOR_VERSION

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        _print_human(report)

    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
