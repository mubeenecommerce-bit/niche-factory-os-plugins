# G-LABS / VEO STUDIO v9.5 RULES (Unified Full-Agency Specification)

These rules govern ALL 10 active Faceless channels, ALL 6 archived/inactive niches, `new-niche-system-maker`, `faceless-agency-studio`, `faceless-prompt-studio`, and `visual-dna-forge`.

---

## 1. Exact Single-Word Day-Prefixed Filename & Tag System
Every asset filename inside `Reference_Sheets.txt` and every tag inside `Prompts.txt` uses **ONE exact single-word camelCase identifier** with a **mandatory Day prefix** (`d1`, `d2`, `d3`, `d4`, ... matching the episode folder `Day_01` → `d1`, `Day_02` → `d2`, etc.).

| Asset Type | Prefix Pattern | Valid VEO v9.5 Examples | Invalid (REJECTED!) |
| :--- | :--- | :--- | :--- |
| Character | `d<N>chr<Name>` | `d1chrFather`, `d2chrCaptain`, `d3chrBabyHero` | `@chr001`, `chr_father`, `d1_chr_father`, `d1chr.father` |
| Location (Multi-Angle) | `d<N>loc<Name><Angle>` | `d1locBridgeWide`, `d1locBridgeSide`, `d1locBridgeLow` | `@loc001`, `loc_bridge`, `d1locDeck` (if used >10x alone) |
| Prop (Isolated) | `d<N>prp<Name>` | `d1prpBlackBox`, `d2prpBrassCompass`, `d3prpLedger` | `@prp001`, `prp_box`, `d1prp.box` |
| Vehicle / Special | `d<N>veh<Name>` / `brl` / `env` / `obj` / `lck` | `d1vehSubmarine`, `d1brlClockwork`, `d1envForestWide` | `@veh001`, `veh_sub`, `d1 veh sub` |

### Hard Tag Hygiene Rules
1. **Strictly letters + numbers camelCase ONLY (`^d[1-9]\d*(chr|loc|prp|veh|brl|env|obj|lck)[A-Za-z0-9]+$`).**
2. **ZERO** spaces, dots (`.`), underscores (`_`), `@`, `#`, colons (`:`), or dot-padding (`...`).
3. **Mandatory Day Prefix Matching:** Every tag inside `Day_01_*` MUST start with `d1`, `Day_02_*` with `d2`, `Day_03_*` with `d3`, `Day_04_*` with `d4`, etc.
4. **Zero Cross-Day Tag Reuse:** Days 1–4 of the same channel MUST have completely disjoint asset tag namespaces (zero shared tags between days!).
5. **No Prefix Collisions:** Keep descriptive camelCase nouns unique within each episode so VEO Studio reference auto-matching never collides.

---

## 2. `Reference_Sheets.txt` Clean Format (Zero Junk Headers!)
Both `faceless-agency-studio` (Scene Breakdown) and `faceless-prompt-studio` (Prompting System) output a clean VEO-ready `Reference_Sheets.txt`:
```text
d1chrFather
<Single-line rich visual description >= 90 words (recommended 95-150w), single centered character turnaround/identity in locked AST_* style, plain warm neutral matte backdrop, zero text, zero watermarks, zero labels.>

d1locBridgeWide
<Single-line rich environment description >= 90 words (recommended 95-150w), wide framing in locked AST_* style, controlled matte lighting. Completely EMPTY environment plate: zero people, zero characters, zero pilots, zero hero objects, zero tools, zero foreground props, zero text.>

d1locBridgeSide
<Single-line rich alternate side-angle environment description >= 90 words (recommended 95-150w), side framing matching d1locBridgeWide architecture/palette. Completely EMPTY environment plate: zero people, zero characters, zero pilots, zero hero objects, zero tools, zero foreground props, zero text.>

d1prpBlackBox
<Single-line rich isolated prop description >= 90 words (recommended 95-150w), 1 single centered object resting on a plain neutral solid matte studio backdrop, zero hands, zero background clutter, zero text.>
```

### Hard `Reference_Sheets.txt` Rules
- **ZERO junk header lines!** Never write rule sentences (`All location plates render as...`), `STORY:`, markdown headings (`#`), bullets, or code fences.
- **Strictly `1 asset = 1 single-word tag line + 1 >=90w prompt line`** separated by one blank line.
- **100% Empty Location Plates:** EVERY `d*loc*` prompt MUST end verbatim with:
  `Completely EMPTY environment plate: zero people, zero characters, zero pilots, zero hero objects, zero tools, zero foreground props, zero text.`
- **Multi-Angle Location Coverage:** ANY location used in **`> 10` scenes** MUST have **`2–3` distinct angle plates** sharing the same base stem (e.g., `d1locDeckWide`, `d1locDeckSide`, `d1locDeckLow`).
- **100% Isolated Props:** EVERY `d*prp*` sheet renders **1 single centered object on a plain neutral solid backdrop**.
- **CH_001 `The Opening` Exception (`requires_character_sheets: false`):** Do NOT generate `d*chr*` turnaround sheets! Output the `LOCK SHEET` (in `01_Story_LockSheet_and_Clean_Narration.md`) + `60+` B-roll/environment/prop bank (`d*loc*`, `d*prp*`, `d*brl*`, `d*env*`, `d*obj*`, `d*lck*`).

---

## 3. `Prompts.txt` Unified Clean JSON Format
- **Line 1:** `STORY: <Exact Title>`
- **Body:** Bare standalone `{ ... }` JSON objects separated by one blank line. **ZERO** markdown code fences, **ZERO** `SC_001 |` prefix lines, **ZERO** `...` dot `file_prefix` strings!
- **Top-Level Keys:** `scene_meta`, `references`, `visual_prompt`, `entity_dna_lock`, `camera`, `visual_style`, `negative_prompt`.
- **`entity_dna_lock` Length Law:** Concise **`30–50` words** (strictly `25–55w`, hard max `58w`) per active entity key — NEVER duplicate 150w ref sheets inside every JSON!
- **Prompt Start Law:** Begin `visual_prompt` with `[Camera Angle] + [Exact Single-Word Tag(s)] + [Unique Action]`. On dynamic/action scenes, include: `New camera angle from reference — do not copy flat reference framing.`
- **`W04` Macro Prop Law:** When `scene_meta.world_id` is `W04` (isolated prop macro / cutaway) and `references.props` is non-empty, set `"locations": []` and describe a clean plain studio backdrop in `visual_prompt`.
- **Camera Diversity Law:** Rotate **`>= 15–24` distinct** `camera.angle` values per episode (`>= 50` scenes).

---

## 4. Pre-Flight Validation Gate
ALWAYS run before handing off to VEO Studio:
```powershell
python D:\Niche_Factory_Studio\scripts\veo_preflight_validator.py --dir "<channel_or_day_dir>"
python D:\Niche_Factory_Studio\scripts\veo_preflight_validator.py --root "<40_video_pack_root>"
```
Exit code `0` with **0 errors** is mandatory!
