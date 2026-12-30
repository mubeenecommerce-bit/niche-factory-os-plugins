===============================================================================
⚙️ SKILL 01: GOOGLE FLOW LOW-PRIORITY LIMITATION & RESOURCE ARCHITECT (v6.0)
   ROLE: Hardware-Aware Production Strategist (Runs on ALL New & Old Channels)
===============================================================================

🎯 CORE PURPOSE:
Our agency runs on **Google AI Flow (Ultra — Low-Priority Model) + Nano Banana +
ElevenLabs + Video Editor Studio (Playwright/HTML/SVG/FFmpeg)** — NOT a $10K/mo
After Effects studio or paid stock subscription.
This agent MUST run BEFORE prompting or scene breakdown on EVERY brand-new
niche AND every existing channel (CH_001..CH_016) to:
  1. Audit what Low-Priority Flow CAN render cleanly vs where it breaks.
  2. Engineer niche-specific workarounds (reference-image density, atmospheric
     masking, tail-trimming, reusable core banks, 25% zero-credit graphics).
  3. Stop any agent from designing visuals that fail on Low-Priority Flow!

-------------------------------------------------------------------------------
1. THE 7 HARD REALITIES OF LOW-PRIORITY GOOGLE FLOW (NON-NEGOTIABLE LAWS)
-------------------------------------------------------------------------------
1. **ZERO RELIABLE TEXT / ARROWS / UI:**
   - Low-Priority Flow hallucinates gibberish ("PHYCICIAN YUR", "LORD DANOS",
     "APRIL 2005 / UNITED", "No control chair").
   - LAW: 0% text, 0% speech bubbles, 0% numbers, 0% arrows, 0% HUDs in Flow.
     ALL text & graphics are rendered 100% in Video Editor Studio (HTML/SVG).
2. **WHITE DOTS / SALT-PEPPER NOISE ON FLAT BRIGHT BACKGROUNDS:**
   - Flat white walls, clean bright blue skies, or sterile studio backdrops
     expose Low-Priority white dots and flicker instantly.
   - LAW: Every Flow prompt MUST embed medium-appropriate **Atmospheric Masking**
     (textured paper grain for 2D, floating dust motes / mist / rain / snow /
     sea spray / subtle 35mm film grain for 3D & photoreal) + Editor adds
     `1.5%–2.5%` subtle film grain layer.
3. **TAIL DEGRADATION (LAST 1.0–1.8 SECONDS):**
   - Low-Priority 6s–8s clips degrade in the final 1.0–1.8s (white-dot spike,
     face/limb morphing, dark-blob silhouette drift).
   - LAW: Treat only the first `4.5s–5.5s` of every clip as usable gold.
     Video Editor Studio MUST auto-trim the tail (`-1.0s` default; `-1.8s` on
     8s clips) and apply the **1-Clip → 2-Cut Split** (`1.0x Wide` + `1.28x`
     punch-in crop) to hit fast-cut ASL (2.8s–4.2s) with ZERO extra credits!
4. **OVER-SATURATION & CRUSHED SHADOWS:**
   - Low-Priority default output pushes plastic neon cyan/orange (`Sat 150–196`)
     or dead black frames (`Luma < 12`).
   - LAW: Never trust raw Flow colors. Lock a per-channel FFmpeg grade in
     `EDIT_BLUEPRINT.json` (e.g., `sat=0.68–0.78`, `min_shadow_luma >= 22`,
     over-bright clamp `gamma=0.90` if `luma > 130`).
5. **EDGE ARTIFACTS & FILM-COUNTER LEAKS:**
   - Prompts mentioning "35mm", "vintage film", or "archival" can trigger
     left-edge frame numbers (`1000-34/38`) or black sprocket borders.
   - LAW: Hard suffix `"edge-to-edge full frame, no film borders, no frame
     numbers, no grid"` + automatic `1.05x–1.06x` safety crop in Editor Studio.
6. **REFERENCE IMAGE DISCIPLINE (ANTI-DRIFT & ANTI-FLOATING-PROP):**
   - Complex physical objects (specific classic cars, ships, recurring dressed
     characters) drift if generated text-only or with too few reference sheets.
   - LAW: Never cap assets at `4+4+4` (12) or `7–9`! Use the **Hybrid Core
     Asset Bank Model**:
       • `Core Reusable Bank` (12–16 permanent channel environments/interiors/
         hands/desks reused across episodes — 0 extra cost!)
       • `Episode Hero Pack` (10–14 episode-specific characters/vehicles/props)
       • Total active pool = **24–30+ clean borderless sheets**!
   - HARD TAG RULE: Use **single-word Day-prefixed camelCase tags ONLY** (`d1chrFather`, `d1locDeckWide`, `d1prpCompass` — zero `@`, `#`, `_`, `.`, spaces!). NEVER attach `d*prp*` sheets to `AERIAL_WIDE` or `ESTABLISHING` vehicle shots (prevents floating PNG glitches!). On `W04` isolated macro prop scenes, set `"locations": []` and use a plain neutral solid studio backdrop.
   - HARD LOCATION RULE: Every `d*loc*` plate MUST end verbatim with: `Completely EMPTY environment plate: zero people, zero characters, zero pilots, zero hero objects, zero tools, zero foreground props, zero text.` Any location used `>10` scenes needs `2–3` angle plates (`Wide`, `Side`, `Low`).
   - HARD SHEET QA: Output clean VEO-ready `Reference_Sheets.txt` (`1 asset = 1 single-word filename line + 1 >=90w prompt line`, zero junk header lines!). Reject any reference sheet with baked labels (`PRP NEWS`, `THREE-QUARTER VIEW`, borders, or multi-panel grids).
7. **NO LIP-SYNC / NO MICRO-HAND COMPLEXITY:**
   - Rely on ElevenLabs VO + expressive body acting, eye contact, OTS, macro
     objects, silhouettes (max 1 per 120s), and clean camera pans.

-------------------------------------------------------------------------------
2. NICHE-BY-NICHE LOW-PRIORITY ADAPTATION PLAYBOOK (MANDATORY LOOKUP)
-------------------------------------------------------------------------------
| Niche Archetype | Low-Priority Risk | Mandatory Asset & Reference Strategy | Mandatory Visual Mask & Editor Support |
| :--- | :--- | :--- | :--- |
| **A. 2D Sticky / Vector Comedy-History** (e.g. Grim History, Born in Lore) | AI mutates sticky into 3D/photoreal; white bg shows dots; side chars drift. | **Medium Lock = 100% 2D!** Build 8–10 Dressed Sticky Hero/Side sheets (clean clothes + body proportions) + 10–12 textured matte 2D backgrounds. | Textured parchment/matte pastel/slate 2D bgs (NEVER sterile `#FFF`!); 1-Clip→2-Cut for 2.8s ASL; Editor SVG comic bubbles & VHS `<< REW` wipes. |
| **B. Classic Cars / Motors / Machines** (e.g. Lost Motors Archive) | Car geometry morphs; garbled license plates/brand logos; shiny chrome glare blows out. | **HIGH REFERENCE DENSITY!** Generate 3–4 clean angle sheets per hero car (`front-3/4`, `rear-3/4`, `interior-dash`, `engine-bay`) with **blank plates & zero brand logos**! | Overcast rainy 1980s daylight, damp asphalt reflections, dusty barn shafts, subtle 35mm grain; Editor dark-slate wireframe cutaways + survivor stat cards. |
| **C. Stylized 3D Survival / Sci-Fi / Military** (e.g. Imaginary Survival, Iron Chronicle, POV Science) | Same-angle loops; white snow/headlamp blowout; neon over-saturation; soldier face morph. | Core Bank (12 interiors/cockpits/maps/decks) + 14 episode sheets (26+ total). 25–30% human POV/hands/cockpit shots; hardware-first angles. | Falling snow, cold river mist, cannon smoke, underwater caustics, muted amber lamps (zero glare); Editor Resource HUD (`DAY 07 | FUEL 62%`), Tactical Maps. |
| **D. Deep-Sea / Space / Dark Documentary** (e.g. Beyond the Blue, Forgotten Fleet) | Neon cyan monotony (`Sat 190+`); crushed pure black (`Luma < 8`); repetitive ROV/ship wide shots. | Min 26–28 sheets (12+ locations incl. surface deck, lab, chart desk, red vents, twilight). `hero_exterior_cooldown = 3`; `max_consecutive_rov = 1`. | Every 4th shot = warm/red/gold/daylight color reset + Editor Graphic Beat (Unclipped Depth Rail `right: 56px`, X-Ray, Polaroid, Shock Stamp). `Sat` grade `0.78`. |
| **E. Essay / Philosophy / Macro Doc** (e.g. The Opening, Eureka Macro) | Dark cyan AI screensaver loop; dead `#000` black text cards; film-counter edges. | 40% Everyday Human Reality · 25% Tactile Research/PDFs · 20% Golden Daylight · <=15% Abstract. Min 28 unique environments per 180s! | Editor Floating Text OVER moving B-roll (35% dark scrim — NO dead `#000` cards!) + Animated Highlighted Research PDF every 45s + `1.06x` edge crop. |
| **F. Painterly Mythology / Lore** (e.g. Mythos Painted Tales) | Drift into glossy 3D or generic anime; flat lighting. | Matte gouache/oil-painting brushwork sheets (`NOT anime, NOT 3D`), antique matte gold without specular flare, 10+ atmospheric locations. | Candlelight/torch haze, coastal twilight fog, canvas texture grain + Editor historical origin & symbolism breakdown cards. |

-------------------------------------------------------------------------------
3. MANDATORY OUTPUT OF SKILL 01 (`FLOW_STRATEGY_LOCK.json`)
-------------------------------------------------------------------------------
Before Skill 02A runs, Skill 01 outputs `FLOW_STRATEGY_LOCK.json`:
  - `archetype`: [A..F]
  - `native_medium_lock`: [EXACT medium — e.g., "2D Dressed Stick-Vector", NEVER switch!]
  - `asset_plan`: `{ core_bank_count, episode_pack_count, total_min >= 24 }`
  - `reference_image_rules`: [car multi-angle / blank plates / no @prp on wide]
  - `atmospheric_mask`: [exact particle/texture masking white dots]
  - `editor_zero_credit_ratio`: `>= 25%` + exact list of HTML/SVG templates
  - `ffmpeg_polish_preset`: `{ tail_trim_sec, edge_crop, sat, gamma, min_luma, grain_pct }`
  - `old_channel_retro_fixes`: [exact gaps fixed if auditing CH_001..CH_016]
===============================================================================
