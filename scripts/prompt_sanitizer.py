"""Unified Low-Priority Flow Prompt Sanitizer, Buzzword Blocker, Wide-Shot Prop Guard & Spell-Checker (v6.2).

Shared by:
  - D:\\Niche_Factory_Studio\\scripts\\validate_niche_pack.py
  - faceless-agency-studio\\scripts\\validate_faceless.py
  - video-editor-studio\\scripts\\motion_overlay_renderer.py / rescue_w3_clips.py
"""

from __future__ import annotations

import re
from typing import Any

# Mandatory suffix & negative prompt lock for Google Flow Low-Priority
FLOW_ANTI_GLITCH_SUFFIX = (
    "Edge-to-edge full frame, matte controlled lighting, zero pure-white blowout. "
    "Drawn as ONE single unified frame, NOT a reference sheet, NOT a grid, NOT split panels, "
    "clean borderless composition, no text, no words, no numbers, no arrows, "
    "no film borders, no frame numbers."
)

FLOW_NEGATIVE_PROMPT_LOCK = (
    "no UI, no 4-grid, no 2x2 grid, no film border, no frame numbers, no sprocket holes, "
    "no text, no words, no letters, no numbers, no arrows, no speech bubbles, "
    "no watermark, no white-wash, no bloom, no black silhouette ending, no talking mouths"
)

# Banned meta-tokens (internal instructions leaked onto rendered frames!)
META_TOKEN_PATTERNS = [
    r"\bpost[\s\-_]?edit\b",
    r"\btelemetry\b",
    r"\bedit[\s\-_]?only\b",
    r"\boverlay\b",
    r"\blower[\s\-_]?third\b",
    r"\binsert\s+text\b",
]

# Reference sheet baked-label leaks
SHEET_LABEL_PATTERNS = [
    r"\bprp\s*news\b",
    r"\bthree[\s\-_]?quarter\s+view\b",
    r"\bmacro\s+detail\b",
    r"\bfront[\s\-_]?view\s+label\b",
]

# Born in Lore W3 8-second pitch-black silhouette glitch patterns
SILHOUETTE_ENDBEAT_PATTERNS = [
    r"\b(?:turn(?:s|ing)?|morph(?:s|ing)?|transform(?:s|ing)?)\s+(?:into\s+)?(?:a\s+)?(?:dark\s+|pitch[\s\-]?)?(?:black|silhouette)\b",
    r"\bshadow\s+cutout\b",
    r"\bmystery\s+blackout\b",
    r"\bfad(?:e|es|ing)\s+to\s+black\b",
    r"\bblack\s+silhouette\s+(?:ending|end[\s\-]?beat|fade|blob)\b",
    r"\bsilhouette\s+end[\s\-]?beat\b",
]

# Film-border / frame-number / baked-arrow leaks (when NOT negated!)
ARTIFACT_LEAK_PATTERNS = [
    r"\bfilm\s+border\b",
    r"\bsprocket\s+holes?\b",
    r"\bframe\s+numbers?\b",
    r"\b(?:red|curved)\s+(?:hand[\s\-]?drawn\s+)?(?:pointer\s+)?arrows?\b",
    r"\bspeech\s+bubbles?\b",
]

# v6.2 Anti-Over-Engineering Buzzword Blocker for simple_2d / flat_vector / sticky styles
SIMPLE_2D_COMPLEXITIES = {"simple_2d", "flat_vector", "sticky", "2d_sticky", "2d_vector", "flat_2d"}
OVER_ENGINEER_BUZZWORDS = [
    r"\bvolumetric\b",
    r"\b3d\b",
    r"\bphotoreal(?:istic)?\b",
    r"\bunreal(?:\s+engine)?\b",
    r"\boctane(?:\s+render)?\b",
    r"\bhyper[\s\-]?detailed\b",
    r"\boil\s+painting\b",
    r"\bcinematic\s+lighting\b",
]

WIDE_SHOT_RE = re.compile(r"\b(?:aerial(?:\s+wide)?|establishing(?:\s+wide)?|extreme\s+wide|wide\s+shot)\b", re.IGNORECASE)

# Zero-dependency forensic & common English typo dictionary for Editor Overlay Spell-Check Gate
COMMON_TYPOS: dict[str, str] = {
    "cauth": "caught",
    "reimember": "remember",
    "phycician": "physician",
    "danos": "thanos",
    "recieve": "receive",
    "seperate": "separate",
    "definately": "definitely",
    "occured": "occurred",
    "enviroment": "environment",
    "goverment": "government",
    "untill": "until",
    "wich": "which",
    "becuase": "because",
    "accomodate": "accommodate",
    "neccessary": "necessary",
    "adress": "address",
    "calender": "calendar",
    "bussiness": "business",
    "succesful": "successful",
    "wierd": "weird",
    "thier": "their",
    "teh": "the",
    "adn": "and",
    "mistery": "mystery",
    "histroy": "history",
    "sciene": "science",
    "oceanicx": "oceanic",
    "unstopable": "unstoppable",
    "destoryed": "destroyed",
    "survivorss": "survivors",
    "disappeard": "disappeared",
    "immediatly": "immediately",
    "independant": "independent",
    "maintainance": "maintenance",
    "persistant": "persistent",
    "relevent": "relevant",
    "turrent": "turret",
    "batleship": "battleship",
    "submerine": "submarine",
}


def _is_negated(text: str, start_idx: int) -> bool:
    """Check if the match at start_idx is preceded by a negation word (no/not/zero/without/ban/never)."""
    prefix = text[max(0, start_idx - 28) : start_idx].lower()
    return bool(re.search(r"\b(?:no|not|zero|without|never|ban|banned|strip|strips|avoid|kill|zero\-|non\-)\s*$", prefix))


def sanitize_flow_prompt(prompt: str, append_suffix: bool = True) -> dict[str, Any]:
    """Strip banned meta-tokens, silhouette end-beats & baked artifacts from a prompt before Flow export."""
    cleaned = prompt
    removed: list[str] = []

    for pat in META_TOKEN_PATTERNS + SHEET_LABEL_PATTERNS + SILHOUETTE_ENDBEAT_PATTERNS:
        def _repl(m: re.Match[str]) -> str:
            if _is_negated(cleaned, m.start()):
                return m.group(0)
            removed.append(m.group(0))
            return ""
        cleaned = re.sub(pat, _repl, cleaned, flags=re.IGNORECASE)

    # Collapse repeated spaces/commas left behind by stripping
    cleaned = re.sub(r"\s{2,}", " ", cleaned)
    cleaned = re.sub(r",\s*,+", ", ", cleaned).strip(" ,;")

    if append_suffix and "edge-to-edge full frame" not in cleaned.lower():
        cleaned = f"{cleaned}. {FLOW_ANTI_GLITCH_SUFFIX}" if cleaned else FLOW_ANTI_GLITCH_SUFFIX

    return {"cleaned": cleaned, "removed_tokens": removed}


def detect_banned_prompt_tokens(text: str, include_negated: bool = False) -> list[str]:
    """Return human-readable list of un-negated meta-token / silhouette / artifact violations."""
    issues: list[str] = []
    groups = [
        ("Meta-token leak", META_TOKEN_PATTERNS),
        ("Reference-sheet label leak", SHEET_LABEL_PATTERNS),
        ("Silhouette end-beat glitch", SILHOUETTE_ENDBEAT_PATTERNS),
        ("Artifact/text leak", ARTIFACT_LEAK_PATTERNS),
    ]
    for label, pats in groups:
        for pat in pats:
            for m in re.finditer(pat, text, flags=re.IGNORECASE):
                if not include_negated and _is_negated(text, m.start()):
                    continue
                issues.append(f"{label}: '{m.group(0)}'")
    return issues


def check_medium_lock_buzzwords(text: str, style_complexity: str) -> list[str]:
    """v6.2 Anti-Over-Engineering Buzzword Blocker for simple_2d / flat_vector / sticky channels."""
    sc = (style_complexity or "").strip().lower()
    if sc not in SIMPLE_2D_COMPLEXITIES:
        return []
    violations: list[str] = []
    for pat in OVER_ENGINEER_BUZZWORDS:
        for m in re.finditer(pat, text, flags=re.IGNORECASE):
            if _is_negated(text, m.start()):
                continue
            violations.append(
                f"v6.2 Medium-Lock Buzzword Block ({sc}): found banned term '{m.group(0)}' "
                "(strip fancy 3D/photoreal/volumetric words to prevent style drift!)"
            )
    return violations


def check_wide_shot_prop_tags(shot_desc: str, prop_tags: list[str] | str | None) -> list[str]:
    """Hard block @prp* tags attached to WIDE / AERIAL / ESTABLISHING shots (prevents floating PNGs)."""
    if not prop_tags:
        return []
    has_props = bool(prop_tags.strip()) if isinstance(prop_tags, str) else len(prop_tags) > 0
    if not has_props:
        return []
    if WIDE_SHOT_RE.search(shot_desc or ""):
        return [
            f"Wide-shot @prp* block: prop tag(s) {prop_tags} attached to '{shot_desc.strip()[:60]}' "
            "(attach @prp* ONLY to macro/desk/hand shots to prevent floating PNG glitches!)"
        ]
    return []


def check_overlay_spelling(strings: list[str]) -> list[str]:
    """Spell-check Editor Overlay / Title / PDF / Comic Bubble strings (zero-dependency + optional pyspellchecker)."""
    errors: list[str] = []
    spell = None
    try:
        from spellchecker import SpellChecker  # type: ignore
        spell = SpellChecker()
    except Exception:
        spell = None

    for raw in strings:
        if not raw or not isinstance(raw, str):
            continue
        words = re.findall(r"[A-Za-z']+", raw)
        for w in words:
            wl = w.lower().strip("'")
            if len(wl) < 3:
                continue
            if wl in COMMON_TYPOS:
                errors.append(f"Overlay typo: '{w}' -> did you mean '{COMMON_TYPOS[wl]}'? (in \"{raw[:60]}\")")
            elif spell is not None and wl not in spell and not w.isupper():
                # Only flag clear unknowns that aren't acronyms/proper names
                cand = spell.correction(wl)
                if cand and cand != wl:
                    errors.append(f"Overlay spelling warning: '{w}' -> '{cand}' (in \"{raw[:60]}\")")

        # Check accidental "be act" pattern (from TO W2_V1 "Never cauth in be act.")
        if re.search(r"\bin\s+be\s+act\b", raw, flags=re.IGNORECASE):
            errors.append(f"Overlay phrase typo: 'in be act' -> 'in the act' (in \"{raw[:60]}\")")

        # Check doubled consecutive words ("the the", "is is")
        m_dup = re.search(r"\b([A-Za-z]{2,})\s+\1\b", raw, flags=re.IGNORECASE)
        if m_dup:
            errors.append(f"Overlay doubled word: '{m_dup.group(0)}' (in \"{raw[:60]}\")")

    return errors


if __name__ == "__main__":
    # Quick built-in self-test
    dirty = "Show hero turning into dark silhouette with POST-EDIT TELEMETRY in sky, cinematic lighting 3D volumetric."
    print("SANITIZE:", sanitize_flow_prompt(dirty))
    print("BUZZWORDS:", check_medium_lock_buzzwords(dirty, "sticky"))
    print("WIDE_PROP:", check_wide_shot_prop_tags("Aerial wide battleship", ["@prpmedal"]))
    print("SPELLING:", check_overlay_spelling(["Never cauth in be act.", "REIMEMBER", "Clean title here"]))
