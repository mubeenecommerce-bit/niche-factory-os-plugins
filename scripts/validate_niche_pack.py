"""Zero-API QA Validator for Niche Factory packs (30-char head, Anti-IP, Flow 3.1, Dual-Purpose JSON)."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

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

# Common trademarked/franchise/IP words that must NEVER appear inside asset tags, DNA, or prompts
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

# v4.0 Visual Audit (26 videos / 4,680 frames) — banned meta-tokens that AI paints literally on screen
META_TOKEN_PATTERNS = [
    r"\bpost[\s\-_]?edit\b",
    r"\bedit[\s\-_]?only\b",
    r"\boverlay\b",
    r"\blower[\s\-_]?third\b",
    r"\btelemetry\b",
    r"\bprp\s*news\b",
    r"\bthree[\s\-_]?quarter\s+view\b",
    r"\bmacro\s+detail\b",
]

# v4.0 Born in Lore W3 8-second pitch-black silhouette end-beat bug
SILHOUETTE_ENDBEAT_PATTERNS = [
    r"turns?\s+into\s+(?:a\s+)?dark\s+silhouette",
    r"shadow\s+cutout",
    r"mystery\s+blackout",
    r"fades?\s+to\s+black",
    r"black\s+silhouette\s+(?:ending|end[\s\-]?beat|fade)",
]

# v4.0 The Opening W3_V1 margin film-counter ("1000-34/35/38") & baked arrow leaks
ARTIFACT_LEAK_PATTERNS = [
    r"\bfilm\s+border\b",
    r"\bsprocket\s+holes?\b",
    r"\bframe\s+numbers?\b",
    r"\b(?:red|curved)\s+(?:hand[\s\-]?drawn\s+)?(?:pointer\s+)?arrows?\b",
    r"\bspeech\s+bubbles?\b",
]

# Per-channel v4.0 minimum clean borderless asset floors (prevent W3 collapse: FF 30->12, BB 30->7, BL 36->17)
MIN_ASSET_FLOORS = {
    "default": {"chr": 6, "loc": 10, "prp": 8},
    "forgotten_fleet": {"chr": 6, "loc": 10, "prp": 8},
    "beyond_the_blue": {"chr": 8, "loc": 12, "prp": 8},
    "born_in_lore": {"chr": 8, "loc": 10, "prp": 8},
    "the_opening": {"chr": 4, "loc": 12, "prp": 8},
}


def _scan_patterns(text: str, patterns: list[str], label: str, prefix: str) -> list[str]:
    errs: list[str] = []
    for pat in patterns:
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            errs.append(f"{prefix} in {label}: found banned token '{m.group(0)}'")
    return errs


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


def validate_assets_file(path: Path, channel: str = "default") -> dict[str, Any]:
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
        errors.extend(_scan_patterns(line, META_TOKEN_PATTERNS, f"assets line {i} ({tag})", "Meta-token leak"))
    errors.extend(_check_prefix_collisions(tags))
    if not tags:
        errors.append("No chr/loc/prp asset lines found in assets file.")
    chr_n = sum(1 for t in tags if t.startswith("chr"))
    loc_n = sum(1 for t in tags if t.startswith("loc"))
    prp_n = sum(1 for t in tags if t.startswith("prp"))
    floor = MIN_ASSET_FLOORS.get(channel.lower(), MIN_ASSET_FLOORS["default"])
    if chr_n < floor["chr"] or loc_n < floor["loc"] or prp_n < floor["prp"]:
        warnings.append(
            f"v4.0 Asset floor warning ({channel}): got {chr_n} chr / {loc_n} loc / {prp_n} prp "
            f"(recommended min {floor['chr']}/{floor['loc']}/{floor['prp']})."
        )
    return {
        "passed": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "stats": {
            "total_assets": len(tags),
            "chr": chr_n,
            "loc": loc_n,
            "prp": prp_n,
            "channel_floor": floor,
        },
    }


def validate_prompts_json(path: Path) -> dict[str, Any]:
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

        # Check key ordering: visual_style before entity_dna_lock / visual_prompt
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

        # Flow 3.1 Anti-Whitewash
        vp_low = vp.lower()
        for bad in WHITEWASH_TERMS:
            if bad in vp_low:
                errors.append(f"{label}: white-wash trigger '{bad}' found in visual_prompt.")

        # v4.0 Visual Audit Guards: meta-tokens, silhouette end-beat, film-border/baked-arrow/bubble leaks
        action_text = json.dumps({
            "visual_prompt": vp,
            "animation_motion": obj.get("animation_motion", {}),
            "camera": obj.get("camera", {}),
            "end_frame_handoff": obj.get("end_frame_handoff", ""),
        })
        errors.extend(_scan_patterns(action_text, META_TOKEN_PATTERNS, label, "v4.0 Meta-token leak"))
        errors.extend(_scan_patterns(action_text, SILHOUETTE_ENDBEAT_PATTERNS, label, "v4.0 Silhouette end-beat bug"))
        errors.extend(_scan_patterns(vp, ARTIFACT_LEAK_PATTERNS, label, "v4.0 Artifact leak"))

        # v4.0 Prop-on-Aerial-Wide check (prevents floating prpmedal PNG bug)
        refs = obj.get("references", {})
        cam = obj.get("camera", {})
        shot_txt = f"{cam.get('shot_size', '')} {cam.get('angle', '')}".lower()
        if isinstance(refs, dict) and refs.get("props") and any(w in shot_txt for w in ("aerial", "establishing", "extreme wide")):
            warnings.append(f"{label}: @prp* attached on '{shot_txt.strip()}' shot — ensure hands/desk anchor to prevent floating prop glitch.")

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

        # Anti-IP scan across entire serialized JSON block
        errors.extend(_scan_ip_leaks(json.dumps(obj), label))

    return {
        "passed": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "stats": {"scenes_checked": len(items)},
    }


def validate_niche_dir(niche_dir: Path) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    required_files = [
        "01_act_ideas.txt",
        "02_scene_breakdown_maker.txt",
        "03_prompting_engine.txt",
    ]
    for fname in required_files:
        fpath = niche_dir / fname
        if not fpath.exists():
            errors.append(f"Missing required production file: {fname}")
            continue
        text = fpath.read_text(encoding="utf-8-sig")
        if len(text.strip()) < 200:
            errors.append(f"{fname} looks empty or stubbed ({len(text)} chars).")
        if fname != "01_act_ideas.txt":
            # Scan 02 and 03 for Anti-IP leaks only inside example blocks warning-level
            leaks = _scan_ip_leaks(text, fname)
            warnings.extend(leaks)
    return {"passed": len(errors) == 0, "errors": errors, "warnings": warnings, "stats": {"dir": str(niche_dir)}}


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate Niche Factory assets, JSON prompts, or final 3-file folder")
    parser.add_argument("--assets", default="")
    parser.add_argument("--prompts", default="")
    parser.add_argument("--dir", default="")
    parser.add_argument("--channel", default="default", help="Channel slug for v4.0 MIN_ASSET_FLOORS check")
    args = parser.parse_args()

    results: dict[str, Any] = {}
    all_passed = True
    if args.assets:
        res = validate_assets_file(Path(args.assets), channel=args.channel)
        results["assets"] = res
        all_passed = all_passed and res["passed"]
    if args.prompts:
        res = validate_prompts_json(Path(args.prompts))
        results["prompts"] = res
        all_passed = all_passed and res["passed"]
    if args.dir:
        res = validate_niche_dir(Path(args.dir))
        results["niche_dir"] = res
        all_passed = all_passed and res["passed"]

    if not results:
        print("ERROR: Specify --assets, --prompts, or --dir.", file=sys.stderr)
        sys.exit(2)

    print(json.dumps({"passed": all_passed, "results": results}, indent=2))
    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()
