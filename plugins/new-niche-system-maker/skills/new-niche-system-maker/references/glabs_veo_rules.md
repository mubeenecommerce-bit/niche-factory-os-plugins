# G-LABS / VEO STUDIO RULES (Inherited Verbatim From `faceless-agency-studio`)

These exact rules are inherited from the user's existing `faceless-agency-studio` plugin (`born_in_lore/system_bible.md` & `scripts/validate_faceless.py`) so every newly built niche stays 100% compatible with G-Labs / Veo Studio automation.

---

## 1. The `@tag` System
Reference tools locate master images by **tag**: filename = `tag`, and writing `@tag` inside a scene prompt attaches that master image as a reference.

| Type | Prefix | Coded Anti-IP Example | Master ID (Phase 2 JSON) |
| :--- | :--- | :--- | :--- |
| Character | `chr` | `@chr001`, `@chr002`, `@chrbaby001` | `REF_CHR_001_MASTER` |
| Location | `loc` | `@loc001`, `@loc002` | `REF_LOC_001_MASTER` |
| Prop | `prp` | `@prp001`, `@prp002` | `REF_PRP_001_MASTER` |
| Scene line | `l` + 2 or 3 digits | `l001`..`l400` (3 digits if >99 scenes!) | `(file_prefix)` |

### Hard Tag Rules
1. **Strictly lowercase**, prefix + alphanumeric slug, zero spaces or symbols.
2. **NO prefix collisions:** No tag may be the start of another tag (e.g., never `chr01` + `chr01b`, never `chrking` + `chrkingdom`). Use fixed zero-padded width: `chr001..chr099`, `loc001..loc099`, `prp001..prp099`.
3. **Avoid English word collisions:** Do not use words starting with `chr`, `loc`, or `prp` (like `"chrome"`, `"location"`) if they collide with a tag prefix used in the project.
4. **Stage variants:** Put the stage word before the code when a character ages (e.g., `chrbaby001`, `chrteen001`, `chradult001`) — never use a bare generic `chrbaby` if `chrbaby001` exists.
5. **Fixed-width line tags:** Use 3-digit line tags (`l001..l999`) for all 20–30 min fast-cut videos (>99 scenes). Match `NAR_001` = `SC_001` = `l001`.
6. **Master ID Formula:** Remove prefix, uppercase the rest → `REF_CHR_<CODE>_MASTER`, `REF_LOC_<CODE>_MASTER`, `REF_PRP_<CODE>_MASTER`.

---

## 2. The Exact 30-Character Head Formula
Every image prompt (Master Reference Sheet or Scene) begins with:
```text
<tag>: <dots> <remaining prompt>
```
- **Formula:** `dots_count = 28 - len(tag)` (`@` is NOT included in `tag`).
- **Verification:** `len(f"{tag}: {'.' * dots_count}") == 30`, followed by exactly **1 space**.

| Tag | `len(tag)` | `dots` | Exact 30-Char Head |
| :--- | :---: | :---: | :--- |
| `l01` | 3 | 25 | `l01: .........................` |
| `l001` | 4 | 24 | `l001: ........................` |
| `chr001` | 6 | 22 | `chr001: ......................` |
| `chrbaby001` | 10 | 18 | `chrbaby001: ..................` |
| `loc001` | 6 | 22 | `loc001: ......................` |
| `prp001` | 6 | 22 | `prp001: ......................` |

**Why this matters:** G-Labs / Veo Studio names the output file using the first 30 characters. Dots are stripped from the filename, leaving only the clean tag (`chr001.png`, `l001.png`). If the head length is wrong, style words leak into the filename and corrupt auto-referencing.

---

## 3. Master Reference Sheet Formats (Flow 3.1 Anti-Whitewash Upgraded)
- **Characters (`chr*`):** Plain **warm muted matte cream / soft stone** background (NOT blown pure `#FFFFFF`), ONE image split into a clean **2×2 grid**, exactly ONE figure per panel, drawn large: **front view, side profile, back view, key emotion pose**. Zero text, zero letters.
- **Locations (`loc*`):** **Empty Plate** (zero characters in frame), calibrated style & lighting lock, 16:9, no text, no letters.
- **Props (`prp*`):** Plain **warm muted matte cream / soft stone** background, ONE image split into a clean **2×2 grid**, ONE object per panel, no hands holding it: **front view, side view, three-quarter view, close-up key detail**. Zero text, zero letters.
- **Important Flow 3.1 Anti-Grid Rule:** Inside **scene prompts** (`l001..N`), always forbid 2×2/4-grid bleed so Flow outputs ONE unified single frame!

---

## 4. Tag Parity & Pure Separation
- Every `@chr*`, `@loc*`, `@prp*` used in the Scene Breakdown MUST have a matching Master Sheet definition (`<tag>: ...`), and zero unused orphan sheets.
- Print `TAG COUNT: characters X | locations Y | props Z | total T` (Target `T >= 50–70` for full 20–30 min production consistency!).
- Keep **Phase 1 (`02_scene_breakdown_maker.txt`)** free of Phase 2 JSON blocks — all Dual-Purpose JSON lives cleanly in **Phase 2 (`03_prompting_engine.txt`)**.
