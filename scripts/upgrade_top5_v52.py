"""Upgrade Top 5 MUST-GO Channels (CH_014, CH_011, CH_010, CH_009, CH_012) to v5.2
using REAL 5-minute (900-frame) FFmpeg forensics + Low-Priority Flow White-Dot Killer Rules
+ Deep 20+ Page Production Blueprints + 15 Upgraded JSON Stress Prompts per Channel (75 total!).
"""

from __future__ import annotations

import datetime
import json
from pathlib import Path
from typing import Any

NF_ROOT = Path(r"D:\Niche_Factory_Studio")
NICHES = NF_ROOT / "niches"
METRICS = json.loads((NF_ROOT / "ref_forensics_5min" / "forensics_metrics.json").read_text(encoding="utf-8"))
TODAY = datetime.date.today().isoformat()

GLOBAL_FLOW_RULES = """## PART A: GOOGLE AI FLOW (ULTRA LOW-PRIORITY MODEL) — WHITE DOTS & GLITCH KILLER LAW (v5.2)
1. **Atmospheric Masking Law (Turn White Dots into Cinema Texture):**
   - NEVER prompt flat white walls, clean bright empty skies, or plain solid backdrops where salt-pepper noise appears immediately.
   - ALWAYS inject natural suspended particles: `subtle floating dust motes`, `light falling snow flurries`, `soft misty rain`, `warm volumetric haze`, `ocean sea spray`, or `authentic 35mm film grain`.
2. **Dark-to-Midtone Contrast Lock:**
   - Replace harsh white daylight with moody amber tungsten, overcast British/Nordic daylight, candlelit chiaroscuro, or deep teal and warm orange shadows (`60–75%` controlled shadow balance).
3. **Zero Lip-Sync / Zero Micro-Hands Rule:**
   - 100% ElevenLabs Narration runs outside the AI video — NEVER animate talking mouths (`dialogue: false, lip_sync: false`).
   - Prefer back views, silhouettes, over-the-shoulder, wide establishing, dashboard/cockpit POV, and macro object close-ups to eliminate face/finger morphing.
4. **4.8-Second Trim Rule (Auto-Kill Last Second):**
   - 90% of Low-Priority Flow morphing and white-dot spikes happen at `5.0s–6.0s`. Every 6s clip is auto-trimmed by `-1.2s` in Video Editor Studio (`4.5–4.8s` sharp usable clip).
5. **Post-Production Adjustment Layer + YPP Monetization Shield:**
   - Apply global adjustment layer: **`2.0%` Subtle 35mm Film Grain + Light Vignette + Sharpness `-5`**.
   - **0% Baked AI Text!** ALL HUD counters, stat cards, tactical maps, rankings, era stamps, comic bubbles, and chapter titles are rendered as clean HTML/SVG overlays inside Video Editor Studio!
"""

NEG_UNIVERSAL = (
    "no text, no letters, no numbers, no words, no subtitles, no watermarks, no UI elements, "
    "no video player UI, no 4-grid, no 2x2 grid, no multi-panel sheet, no split screen, "
    "no film border, no frame numbers, no sprocket holes, no pure white background, no blown highlights, "
    "no harsh white-wash, no lens flare, no talking mouths, no lip-sync, no deformed hands, no extra fingers, "
    "no gore, no blood, no real brand logos, no license plate text"
)

def build_json_prompt(sid: str, style_lock: str, palette: str, cam: str, scene_desc: str, motion: str, sfx: str, mode: str = "HERO-VID", dur: float = 4.6) -> dict[str, Any]:
    return {
        "scene_meta": {
            "scene_id": sid,
            "line_tag": f"l{sid.split('_')[1]}",
            "duration_seconds": dur,
            "raw_flow_seconds": 6.0,
            "editor_trim_tail_sec": 1.2,
            "aspect_ratio": "16:9",
            "render_mode": mode,
            "continuity_source": "CLEAN_SCENE_CUT",
        },
        "visual_style": {
            "style_lock": style_lock,
            "color_palette": palette,
            "lighting_shield": "Dark-to-midtone contrast, 60-75% controlled shadow balance, zero pure-white flat background, atmospheric particles masking Low-Priority grain.",
        },
        "visual_prompt": f"{scene_desc} {style_lock} Edge-to-edge full frame, single unified 16:9 composition, zero baked text.",
        "animation_motion": {
            "primary_motion": motion,
            "ambient_motion": "subtle atmospheric dust/mist/snow/grain drift",
            "pace": "smooth, controlled, single motion only, zero erratic pans, zero tearing, zero morphing",
        },
        "camera": {"framing": cam, "movement": motion},
        "audio_and_voice_lock": {
            "dialogue": False,
            "lip_sync": False,
            "ambient_and_sfx": sfx,
            "audio_restriction": "Non-vocal environmental ambience and foley only. Zero speech, zero lip-sync, zero music.",
        },
        "negative_prompt": NEG_UNIVERSAL,
    }


SPECS: list[dict[str, Any]] = [
    {
        "channel_id": "CH_014", "slug": "pov_science_explores", "name": "POV Science Explores",
        "ref_key": "ref_01_raphexplores", "rpm": "$6–$12", "runtime": "15–18 Min (~180 Clips | 4.5–4.8s Trim)",
        "style_lock": "Stylized cinematic 3D animation, rich painterly textures, Arcane-meets-Pixar documentary look, moody volumetric lighting with subtle floating dust motes and soft depth of field, deep teal and warm amber contrast, slow dynamic camera push-in, 35mm film grain texture, zero text, zero watermark.",
        "palette": "deep teal #0d3b4c, warm amber #d97706, midnight navy #071726, soft bioluminescent cyan #22d3ee",
        "acts": [
            ("Act 1 — 'You...' Cold Open (0:00–0:45 | 8 Clips)", "Start with immediate 2nd-person shock ('You are one day old. Your heart beats 1,200 times a minute.'). Establish glowing particle beam hook matching ref_01 0:00–0:26."),
            ("Act 2 — Escalating Levels / Ages (0:45–5:30 | 55 Clips)", "Break into Level 1 → Level 12/14. Every level triggers 1 real scientific stat popup (`[CHART_BEAT]`) + 1 wild visual consequence."),
            ("Act 3 — Sidekick & Testing Ground (5:30–9:30 | 45 Clips)", "Introduce recurring friend sidekick ('Max') testing absurd physics alongside the protagonist — converts dry science into high-retention comedy-drama."),
            ("Act 4 — The Eerie Scientific Twist (9:30–13:00 | 40 Clips)", "Sudden mysterious clue (birds staring silently at the ocean / buried chamber beneath ice) with dark teal mood shift & x-ray scans."),
            ("Act 5 — Real Science Payoff & Ending (13:00–16:00 | 25 Clips)", "Resolve climax using verified biology/physics (`[RESEARCH_BEAT]`) + unforgettable final lingering reveal."),
            ("Act 6 — Secret Word Comment Trap (Last 20s | 4 Clips)", "Editor hides 6 tiny single letters at 6 timestamps (`SECRET [1/6]..[6/6]`). Closing line invites viewers to find all 6 letters and comment the secret word!"),
        ],
        "ideas": [
            "What If You Had Infinite IQ in Ancient Egypt? (14 Levels)",
            "What If You Were Born With the Superpowers of Every Ocean Creature?",
            "What Happens to a Single Coin Dropped Into the Mariana Trench?",
        ],
        "ref_sheets": [
            ("chr_alex_01", "Protagonist Alex (Back/3-4/Silhouette Priority)", "Young adult explorer, matte crimson-rust utility jacket over slate-blue tee, teal expedition backpack, tousled dark hair, zero lip-sync, consistent silhouette across Levels 1–14."),
            ("chr_max_02", "Sidekick Max (Comedic Tester)", "Slightly taller friend in warm ochre canvas overshirt, dark beanie, brass field stopwatch on wrist, expressive posture silhouettes."),
            ("chr_lab_03", "Observer / Scientist Silhouette", "Tall calm researcher viewed from behind circular glass porthole in matte grey insulated coat."),
            ("chr_hawk_04", "Bioluminescent Test Creature / Animal Rig", "Stylized crystalline teal avian/marine silhouette glowing faintly under deep water/dusk lighting."),
            ("loc_bed_01", "Moody Bedroom Hook Set (Upgraded from ref_01 0:00)", "Dim navy-teal night bedroom, floating dust motes catching single vertical cyan light shaft, muted patterned quilt, blank analog alarm clock."),
            ("loc_kitch_02", "Amber Morning Kitchen Lab", "Warm sandstone brick wall, scarred oak counter, soft diagonal window haze full of dust particles, blank ceramic mugs."),
            ("loc_ocean_03", "Abyssal Bioluminescent Trench", "Deep navy water void filled with glowing marine snow, rising micro-bubbles, dark basalt shelf, muted cyan bioluminescence."),
            ("loc_xray_04", "Dark-Slate X-Ray Science Void (#07131d)", "Clean matte dark-navy void ready for editor HTML labels — bone/organ/neural cross-sections in translucent cyan & warm amber core."),
            ("loc_desert_05", "Overcast Sandstone Egypt Canyon", "Moody dusty dusk sky, sandstone colonnades drifting with fine wind-blown sand motes, zero white sky glare."),
            ("loc_zerog_06", "Modular Zero-Gravity Chamber", "Padded matte-grey cylindrical hull, warm amber LED guide strips, circular rear glass viewport, floating water droplets."),
            ("loc_cliff_07", "Misty Coastal Cliff Lookout", "Stormy teal horizon, drifting sea spray mist, dark wet basalt rocks, lone hooded figure back view."),
            ("prp_clock_01", "Blank Analog Twin-Bell Clock", "Matte charcoal body, tarnished brass bells, completely blank cream-taupe dial (editor overlays `2:13`/`7:00`)."),
            ("prp_coin_02", "Weathered Bronze Test Coin", "Tarnished scratched metallic disc catching dim rim light without blinding glare."),
            ("prp_watch_03", "Dual-Zone Field Wristwatch", "Brushed steel bezel, matte dark blank face (editor renders dual time comparison like ref_01 1:56)."),
        ],
        "scenes": [
            ("SC_001", "Back view of young adult protagonist in dark navy bedroom waking beneath a soft cyan vertical light beam swirling with floating dust motes, muted blanket, deep teal shadows.", "Wide, Slightly High", "slow 4% push-in toward glowing figure", "deep low hum, soft shimmer"),
            ("SC_002", "Macro close-up of a blank twin-bell analog alarm clock on dark oak nightstand catching faint amber glow and swirling dust particles, zero printed digits on face.", "Macro, Eye-Level", "gentle slow push-in", "quiet mechanical tick"),
            ("SC_003", "Low-angle wide beneath bedframe as a glowing glass vial rolls slowly across scratched dark floorboards surrounded by drifting dust motes.", "Low Angle, Wide", "subtle right-to-left track", "glass roll on wood"),
            ("SC_004", "Overhead moody shot of cozy room bathed in soft vertical cyan shimmer, book pages fluttering softly inside swirling dust haze, dark wooden floor.", "Overhead Top-Down", "slow vertical pull-back", "soft page flutter"),
            ("SC_005", "Back-view silhouette of protagonist in crimson jacket and teal backpack pausing at a foggy wooden bench on a misty dusk country road flanked by dark amber wheat fields.", "Medium Wide, Back View", "slow forward dolly", "quiet wind through wheat"),
            ("SC_006", "Close-up macro of a weathered bronze coin sinking slowly through deep navy ocean water surrounded by rising micro-bubbles and glowing marine snow.", "Macro Underwater", "slow downward follow", "muffled deep water rush"),
            ("SC_007", "Razor-clean dark-slate #07131d anatomical x-ray cross-section of a human femur showing translucent cyan cortical wall and warm amber dense inner lattice, zero text.", "Front Orthographic", "slow 3% push-in", "soft sonar ping"),
            ("SC_008", "Medium shot inside padded matte-grey zero-gravity chamber with amber strips; protagonist viewed from three-quarter rear drifts calmly beside a floating clear-blue water sphere.", "Medium Wide", "gentle weightless drift", "soft hull hum"),
            ("SC_009", "Over-the-shoulder shot of sidekick in ochre overshirt raising a dark metal telemetry scope across misty amber canyon dunes filled with wind-blown dust.", "Over-the-Shoulder", "slow lateral drift", "desert wind gust"),
            ("SC_010", "Wide establishing view of an overcast sandstone temple plaza drifting with fine golden dust haze and dramatic amber torch shadows along massive columns.", "Extreme Wide", "slow crane rise", "distant wind & torch crackle"),
            ("SC_011", "Macro close-up of a single suspended brown coffee arc frozen mid-air beside a matte ceramic mug above dark oak kitchen table with warm morning dust shaft.", "Close-Up", "very slow orbit feel push-in", "deep time-stop whoosh"),
            ("SC_012", "Glowing bioluminescent deep-sea jellyfish silhouette ascending slowly through dark indigo abyss surrounded by drifting cyan marine snow particles.", "Wide Underwater", "slow tilt up", "sub-bass ocean swell"),
            ("SC_013", "Two silhouettes — protagonist and sidekick — standing at edge of misty basalt cliff looking out over calm stormy teal sea where dozens of dark birds hover silently.", "Wide Back View", "slow pull-back reveal", "distant gulls & surf"),
            ("SC_014", "Macro close-up of brushed-steel dual-zone field wristwatch lying on wet dark slate beside water droplets, blank dark dial face ready for editor time readout.", "Macro, High 45°", "static crisp hold with subtle light drift", "gentle rain tap"),
            ("SC_015", "Subsurface dark-ice cavern glowing softly with muted teal refraction through thick fractured frost wall, tiny falling ice crystals catching warm amber flare.", "Wide, Low Hero", "slow forward glide", "creaking glacial ice"),
        ],
    },
    {
        "channel_id": "CH_011", "slug": "imaginary_survival_pov", "name": "Imaginary Survival POV",
        "ref_key": "ref_02_yourimaginarylife", "rpm": "$8–$14", "runtime": "20–25 Min/Part (~250 Clips | 4.5–4.8s Trim)",
        "style_lock": "Atmospheric cinematic 3D survival animation, stylized realistic weathered textures, heavy falling snow flurries and cold blue mist outside, warm amber tungsten glow inside armored vehicle cabin, condensation on frost-covered windows, slow dolly camera movement, 35mm film grain, no text, no UI gibberish.",
        "palette": "freezing fog-slate #1b2a33, sage steel #2f3e3b, warm cabin amber #d97706, dark charcoal #0f171c",
        "acts": [
            ("Act 1 — The Dream Machine & Silence (Days 1–5 | ~45 Clips)", "Open with impossible mobile shelter (6-wheel solar RV / nuclear sub / armored train) + cold blue exterior blizzard vs glowing warm amber cabin. Radio goes static — world ends."),
            ("Act 2 — First Companion & Moral Choice (Days 6–12 | ~60 Clips)", "Loyal husky companion joins. First stranger knocks at perimeter fence (matching ref_02 0:40!). Editor shows 3-card choice graphic (`FUEL | WORKSHOP | TRAILER`)."),
            ("Act 3 — Mechanical Breakdown Crisis (Days 13–20 | ~75 Clips)", "Heater relay fails / diesel gels at -22°C / bridge cracks. Real thermodynamics & off-grid engineering fix (`[RESEARCH_BEAT]` + animated Fuel Shortfall comparison chart like ref_02 2:46!)."),
            ("Act 4 — The Distant Beacon & Part-2 Cliffhanger (Days 21–30 | ~70 Clips)", "Distant warm light flashes beyond misty ridge; Day 30 ends on eerie metallic sound outside door → 'Part 2 drops in 3 days — subscribe for Day 31!'"),
        ],
        "ideas": [
            "30 Days Inside a Nuclear Submarine After the Oceans Freeze (Part 1)",
            "30 Days in an Armored Train Crossing a Frozen Apocalypse (Part 1)",
            "30 Days on an Abandoned Oil Rig During a Never-Ending Storm (Part 1)",
        ],
        "ref_sheets": [
            ("veh_rv_01", "6-Wheel Armored Solar Expedition RV (Hero Base)", "Weathered sage-grey reinforced camper, welded steel window grilles, roof solar rack, heavy off-road tires, dual warm amber headlamps, matte soot patina."),
            ("veh_train_02", "Armored Frozen-World Locomotive", "Dark riveted steel snowplow engine with frosted slits, amber headlamp cone cutting heavy snow flurries."),
            ("chr_sam_01", "Protagonist Sam (Back/3-4 Priority)", "Olive insulated field jacket, dark charcoal beanie, leather mittens, canvas pack, zero lip-sync."),
            ("chr_dog_02", "Husky / Shepherd Companion", "Thick slate-and-brown winter coat, calm loyal posture curled by warm cabin bench or walking through deep snow."),
            ("chr_strang_03", "Perimeter Stranger (Silhouette/Back View)", "Dark weathered parka, hood raised, frost on shoulders, distant chain-link fence posture."),
            ("loc_cab_01", "Cozy Warm Armored RV Interior", "Dark walnut paneling, folding brass-lamp desk, frost-beaded steel-grated window looking out at cold blue snowstorm."),
            ("loc_brdg_02", "Fog-Wrapped Concrete River Bridge", "Cracked icy tarmac, rusted guardrails, swirling slate river mist below."),
            ("loc_gate_03", "Frozen Compound Chain-Link Fence", "Heavy corrugated metal shipping container wall, snow-drifted gravel yard, frosty floodlight haze."),
            ("loc_bay_04", "Industrial Diesel Depot / Maintenance Bay", "Dim concrete floor, blank metal fuel drums, hanging amber work lamp, drifting cold breath mist."),
            ("loc_twr_05", "Mountain Fire Lookout Tower", "Angled mullioned timber windows, wooden map desk, warm brass lantern vs endless fog-filled pine valley."),
            ("prp_rad_01", "Analog Emergency Shortwave Radio", "Brushed dark steel box, blank amber backlit dial window, coiled black cable."),
            ("prp_drum_02", "Frost-Coated Steel Diesel Jerrycan", "Muted olive matte steel canister with ice crust and brass cap, zero stenciled text."),
            ("prp_lntn_03", "Warm Brass Storm Lantern", "Tarnished bronze frame casting soft matte amber glow (zero blinding glare)."),
            ("prp_wrnch_04", "Heavy Frost-Dusted Socket Wrench", "Matte gunmetal steel with dark leather-glove contact anchor."),
        ],
        "scenes": [
            ("SC_001", "Wide low hero shot of weathered sage-grey 6-wheel armored RV with welded steel window grilles halted on a fog-wrapped concrete river bridge in heavy falling snow, warm amber headlamps cutting blue mist.", "Wide Low Hero", "slow 4% push-in", "howling winter wind"),
            ("SC_002", "Over-the-shoulder view inside cozy warm amber-lit RV cabin as hooded survivor adjusts blank analog shortwave radio beside frost-covered grated window showing cold blue snowstorm.", "Over-the-Shoulder", "gentle slow push-in", "radio static crackle & wind"),
            ("SC_003", "Warm sleeping shepherd dog curled peacefully on wool blanket inside dim wooden RV cabin beneath soft amber brass desk lamp while heavy snow streaks outside window.", "Medium Close-Up", "slow lateral drift", "quiet heater hum"),
            ("SC_004", "Wide foggy chain-link perimeter fence outside dark shipping containers during heavy blizzard; two distant silhouette figures stand motionless separated by frosted locked gate.", "Wide Atmospheric", "slow forward creep", "metallic fence rattle in wind"),
            ("SC_005", "POV dashboard view looking through frosted cracked armored windshield with twin wiper arcs revealing endless white-blue snow road lit faintly by muted amber headlamps.", "Cockpit POV", "steady slow forward glide", "wiper scrape & diesel idle"),
            ("SC_006", "Close-up macro of heavy gloved hands turning a frosted brass fuel valve inside dim diesel engine bay illuminated by one warm hanging bulb and floating cold mist.", "Macro Close-Up", "slow slight push-in", "metal valve creak"),
            ("SC_007", "Wide establishing shot of an abandoned oil rig battered by dark stormy Arctic swells and heavy freezing sea spray under slate overcast sky, tiny warm amber beacon on upper deck.", "Extreme Wide", "slow crane drift", "booming ocean surf & wind"),
            ("SC_008", "Back view of armored locomotive with massive steel snowplow slicing slowly through swirling heavy snowstorm canyon, warm glowing amber cabin windows.", "Wide Rear Three-Quarter", "smooth tracking glide", "heavy steel rail rumble"),
            ("SC_009", "Atmospheric wide interior of abandoned store aisle with bare steel shelves and blank cardboard boxes; lone survivor back-view holding dim warm flashlight cone through floating dust.", "Wide Low Angle", "slow forward dolly", "slow crunching boots on dust"),
            ("SC_010", "Mountain fire lookout tower interior looking past glowing warm brass storm lantern on wooden desk out through frosted angled windows over vast rolling dawn pine fog.", "Wide Eye-Level", "slow subtle pull-back", "soft ridge wind"),
            ("SC_011", "Macro close-up of frost-coated steel diesel jerrycan and coiled solar cable resting on snowy corrugated metal roof under cold blue twilight and falling snow flurries.", "Close-Up, 45°", "slow slight pan right", "soft ice wind"),
            ("SC_012", "Dark wet submarine bulkhead interior lit by low muted amber-red lamp, frost beading along cold steel pipes, steam hiss rising silently from pressure valve.", "Medium Wide", "slow creeping push-in", "deep hull groan & faint hiss"),
            ("SC_013", "Lone armored RV parked tiny on vast frozen lake basin at blue dusk; single warm glowing window dot illuminates drifting snow swirls around dark rubber tires.", "Drone High Wide", "slow pull-back isolation", "lonely Arctic wind"),
            ("SC_014", "Macro shot of frosted condensation droplets tracing slowly down interior glass windowpane reflecting warm cabin amber against distant blurry dark pine forest.", "Macro Shallow DOF", "static contemplative drift", "muffled snowfall & glass tick"),
            ("SC_015", "Suspenseful cliffhanger wide exterior looking from snowy dark trees toward lit back door of armored RV as one warm distant amber bunker light flickers faintly across misty horizon.", "Wide Telephoto", "slow push-in toward distant light", "low ominous sub-bass rumble"),
        ],
    },
    {
        "channel_id": "CH_010", "slug": "lost_motors_archive", "name": "Lost Motors Archive",
        "ref_key": "ref_03_britainslostcars", "rpm": "$10–$18+", "runtime": "10–12 Min (~110 Clips | 4.5–4.8s Trim | Daily!)",
        "style_lock": "Photorealistic 1980s vintage automotive documentary footage, parked on a damp overcast suburban street, wet asphalt reflections, light drizzle, soft natural cloudy daylight, authentic 35mm Kodak film grain, slow cinematic tracking pan across body lines, blurred unreadable license plate, zero faces, zero hands, no text.",
        "palette": "overcast slate #334155, deep British emerald #1e3a34, harvest ochre #b08968, wet brick charcoal #1f2933",
        "acts": [
            ("Hook — Sharp Shock Stat (0:00–0:25 | 5 Clips)", "'One stupid cooling flaw killed an entire factory... and #1 only has 9 cars left on the road today.' Immediate dark wet street hero shots."),
            ("#10 to #2 Countdown (55s Each | 10–11 Clips/Car)", "Clips 1–2 Glory Days (`BUILT: 420,000` badge) · Clips 3–5 Fatal Flaw (hood open, dusty workshop rust macro, `FLAW:` badge) · Clips 6–8 Extinction Stat (`LEFT ON ROAD: 38` roll-down) · Clips 9–10 Bridge Teaser."),
            ("#1 Reveal + Nostalgia Comment Magnet (Last 1.5m | 16 Clips)", "Most iconic forgotten machine + closing question: 'Did you or your dad ever own one of these? Tell us your story in the comments!'"),
        ],
        "ideas": [
            "10 Everyday 1980s American Cars That Are Now Almost Extinct",
            "10 Legendary British Cars KILLED by One Stupid Engineering Flaw",
            "10 Forgotten 1990s Japanese Cars You Never See on the Road Anymore",
        ],
        "ref_sheets": [
            ("veh_lock_01_f34", "CAR LOCK ANGLE A — Front 3/4 Hero Plate", "1970s faded teal-blue boxy compact sedan, exact rectangular chrome-bezel headlights, black horizontal slatted grille, pitted chrome bumper, completely blank metal license plate frame, matte wet overcast reflections (NO badges/text!)."),
            ("veh_lock_01_r34", "CAR LOCK ANGLE B — Rear 3/4 Departure Plate", "EXACT same 1970s faded teal-blue boxy compact sedan viewed rear three-quarter, matching roof drip rails, amber-red rectangular tail lamps, steel hubcap wheels, blank rear plate frame."),
            ("veh_lock_01_side", "CAR LOCK ANGLE C — Pure Side Orthographic Profile", "EXACT same faded teal-blue boxy sedan dead-flat side elevation, matching wheelbase proportions, slim C-pillar, black rubber side trim strip — locks silhouette across all 10–11 car clips!"),
            ("veh_lock_01_eng", "CAR LOCK ANGLE D — Open Hood Engine Bay Macro", "EXACT same car's faded teal inner fender apron, cast-iron inline-4 valve cover, weathered rubber hoses, tarnished aluminum radiator cap, light oil patina, overcast workshop light."),
            ("veh_lock_01_int", "CAR LOCK ANGLE E — Cracked Walnut Dash & Interior", "Cracked walnut veneer dashboard, completely blank faded circular gauges (zero numbers!), thin dark Bakelite steering wheel, muted tan vinyl seats."),
            ("veh_barn_02", "1960s British Racing Green Fastback Coupe", "Dark emerald weathered body half-draped in dusty oat-tan canvas sheet, wire-spoke wheels, timber barn dust shaft."),
            ("veh_wedge_03", "1970s Harvest-Ochre Wedge Saloon", "Distinctive angular wedge nose, slim wrap-around bumpers, blank plates, parked beside wet brick kerb."),
            ("veh_est_04", "1980s Burgundy Five-Door Estate Wagon", "Boxy practical rear tailgate, roof rails, slightly oxidized maroon lacquer, muted overcast reflections."),
            ("loc_uk_01", "Damp Overcast UK Terraced Brick Street", "Wet cobbled lane, Victorian red-brown brick terrace houses, puddle reflections, cloudy sky, zero shop signs or logos."),
            ("loc_barn_02", "Dusty Corrugated Timber Barn Interior", "Diagonal soft dust shaft piercing roof cracks, straw-strewn concrete floor, weathered wooden beams."),
            ("loc_shop_03", "Dim Brick Restoration Workshop Bay", "Oiled concrete floor, hanging overcast side-window light, vintage tool wall silhouettes, zero auction banners."),
            ("loc_fact_04", "Cavernous Abandoned Mid-Century Car Plant", "Desaturated sepia-charcoal hall, empty steel assembly rail tracks, diffused dusty clerestory haze."),
            ("loc_wire_05", "Dark-Slate Engineering Wireframe Void (#0f172a)", "Pure matte dark-slate plate with thin cyan sedan profile lines and subtle amber rust-zone highlight, zero text/arrows."),
            ("prp_key_01", "Tarnished Brass Ignition Key", "Worn notched brass blade resting cleanly on cracked walnut lip or dark garage oak."),
            ("prp_rust_02", "Corroded Sill Seam Steel Macro", "Peeling oxidized orange-brown primer beside damp underseal tar, dramatic soft side light."),
        ],
        "scenes": [
            ("SC_001", "Low-angle 35mm documentary shot of 1970s faded teal-blue boxy sedan parked along damp overcast UK brick terraced street, pitted chrome bumper, blank plate frame, light drizzle mist on wet cobbles.", "Medium Wide, Low Angle", "slow cinematic tracking pan left-to-right", "soft light drizzle"),
            ("SC_002", "Rear three-quarter shot of same faded teal-blue sedan parked beside wet kerb under gloomy slate clouds, amber-red rectangular taillights dimly glowing on glistening tarmac.", "Medium Wide, Rear 3/4", "slow gentle push-in", "distant damp street hum"),
            ("SC_003", "Pure side orthographic profile of vintage harvest-ochre wedge saloon parked before dark damp brick garden wall under soft overcast daylight, crisp 35mm Kodak film grain.", "Wide Side Profile", "slow smooth lateral dolly", "quiet suburban breeze"),
            ("SC_004", "Open-hood macro view inside dusty dim brick workshop looking down into weathered cast-iron 1970s engine bay with aged rubber hoses, tarnished radiator cap, soft overcast side light.", "Macro High Angle", "slow slight push-in", "soft distant clock tick"),
            ("SC_005", "Close-up macro of cracked walnut veneer dashboard with hairline lacquer fissures and completely blank faded circular gauges; tarnished brass ignition key rests neatly on wood lip.", "Macro Shallow DOF", "slow tiny slide right", "quiet wooden creak"),
            ("SC_006", "Dark-slate #0f172a technical wireframe side profile of a boxy 1970s four-door sedan rendered in thin muted cyan lines with subtle amber glow marking lower floorpan sill rust seam, zero text.", "Side Orthographic", "static crisp hold with gentle sheen", "soft blueprint hum"),
            ("SC_007", "Wide dusty timber barn interior with corrugated roof cracks; 1960s dark racing green fastback coupe half-draped in muted oat-tan canvas sheet catching golden volumetric dust shaft.", "Wide Eye-Level", "slow reverent push-in", "quiet barn timber creak"),
            ("SC_008", "Tight macro of oxidized orange-brown rust blistering along a vintage teal lower sill seam with damp rain droplets clinging to peeled lacquer, overcast documentary lighting.", "Macro Extreme Close-Up", "very slow lateral glide", "soft raindrop drip"),
            ("SC_009", "Desaturated vintage sepia-toned cavernous idle brick car factory hall with symmetrical empty steel assembly tracks stretching beneath soft dusty clerestory haze.", "Establishing Wide", "slow central forward dolly", "hollow factory echo"),
            ("SC_010", "Moody 1980s burgundy estate wagon parked under sodium-amber misty streetlamp beside rain-slick kerb and bare autumn hedge, soft wet puddle reflection, blank rear plate.", "Medium Wide, Night Dusk", "slow low tracking arc", "steady light evening rain"),
            ("SC_011", "Tight macro of vintage round chrome side mirror beaded with light drizzle reflecting empty overcast brick lane and dark silhouettes of parked vintage cars.", "Macro Close-Up", "slow subtle rack focus feel", "gentle drizzle patter"),
            ("SC_012", "Vintage wire-spoke wheel buried halfway in dry dusty straw on cracked concrete barn floor catching warm side shaft through floating dust motes.", "Low Close-Up", "slow slight tilt up", "soft dust stillness"),
            ("SC_013", "Overcast wet scrapyard lane lined symmetrically with faded unbranded oxidized steel shells stacked quietly in moody drizzle mist, muted desaturated colors, zero signage.", "Wide Telephoto", "slow push-in down row", "cold overcast wind"),
            ("SC_014", "Wide atmospheric angle of wet British coastal road at dusk with lone classic deep-emerald coupe driving slowly away into soft blue-grey sea mist, warm muted twin taillights.", "Wide Rear Distance", "slow hold tracking follow", "soft damp tire hum"),
            ("SC_015", "Showroom-quiet twilight tarmac shot of beautifully preserved 1980s boxy saloon displaying soft satin reflections on hood and brushed aluminum trim under overcast twilight clouds, zero glare.", "Wide Low Hero", "slow final pull-back", "calm twilight wind"),
        ],
    },
    {
        "channel_id": "CH_009", "slug": "grim_history_2d", "name": "Grim History 2D (Dark Oil-Painting Upgrade)",
        "ref_key": "ref_05_videoplayback_1", "rpm": "$7–$13", "runtime": "18–20 Min (~190 Clips | 4.5–4.8s Trim)",
        "style_lock": "Dark atmospheric historical oil-painting brought to life, stylized 3D diorama with rich painted brushwork, dim flickering candlelight and warm torchlight shadows, drifting dust motes in dark air, authentic historical architecture, slow cinematic push-in, subtle antique canvas grain, moody chiaroscuro lighting, no gore, no text.",
        "palette": "aged oil umber #2b1d14, flickering candle amber #a16207, brick crimson #991b1b, soot charcoal #16110d",
        "acts": [
            ("Act 1 — Wake Up in Hell (0:00–2:30 | 24 Clips)", "'It is 4:00 AM in 1350 AD. Your blanket is frozen stiff, and today could be your last...' Immediate oil-painting diorama dawn immersion."),
            ("Act 2 — The Absurd Morning Routine (2:30–7:00 | 45 Clips)", "Food, clothing, hygiene, absurd royal rules (real primary-source facts + **`Modern Currency/Wage Bridge`** ledger card!)."),
            ("Act 3 — The Impossible Job & Trap (7:00–12:30 | 55 Clips)", "Harsh patron/emperor rules, grueling labor, constant comedic tension & fear of error — ZERO gore/nudity, 100% YPP green-dollar safe!"),
            ("Act 4 — Historical Turning Point (12:30–16:30 | 40 Clips)", "Major crisis (famine, royal inspection, sudden palace decree) pushed with chiaroscuro torchlight escalation."),
            ("Act 5 — Ironic Finale & Modern Contrast (16:30–19:30 | 26 Clips)", "Historical outcome + dry witty punchline: 'Next time you hate Monday mornings, remember this guy.'"),
        ],
        "ideas": [
            "Why It Sucks to Be a Food Taster for a Paranoid Roman Emperor",
            "Why It Sucks to Be a Lonely Lighthouse Keeper in the 1800s",
            "Why It Sucks to Be a Royal Servant in the Ming Dynasty Palace",
        ],
        "ref_sheets": [
            ("chr_host_01", "Host Barnaby the Ledger-Keeper (Signature Identity!)", "Stylized sculpted oil-paint figurine: patched ochre tricorne hat, worn tweed coat, round brass spectacles, clutching weathered brass quill — back/3-4/profile consistency."),
            ("chr_tast_02", "Royal Food Taster / Protagonist", "Weathered wool-taupe tunic, wide hunched anxious posture viewed over-the-shoulder or three-quarter rear, dark soot smudge patina."),
            ("chr_emp_03", "Paranoid Ruler / Noble (Shadowed Majesty)", "Deep burgundy velvet mantle, heavy tarnished gold clasp, seated on tall carved throne partly shadowed by chiaroscuro torchlight."),
            ("chr_cook_04", "Palace Kitchen Overseer", "Stained linen apron, heavy iron ladle, stooped silhouette framed inside smoky stone kitchen archway."),
            ("chr_guard_05", "Iron-Helmed Night Watchman", "Weathered kettle helm, muted oil-paint mail tunic, holding warm flickering tallow lantern."),
            ("loc_banq_01", "Candlelit Royal Banquet Hall Diorama", "Massive dark oak table, muted oat-tan linen, six smoking low brass candles, drifting dust motes, arched soot-stained stone windows."),
            ("loc_kitch_02", "Smoky Stone Palace Hearth Kitchen", "Hanging cast-iron cauldrons, glowing amber ember grate, heavy oak prep block, warm rising smoke curls."),
            ("loc_alley_03", "Muddy Rain-Slick Medieval Alley", "Half-timbered overhanging eaves, dark wet cobblestones catching soft torch reflections, drifting light drizzle."),
            ("loc_lght_04", "1800s Storm-Lashed Stone Lighthouse", "Cramped spiral stone interior, brass whale-oil lens chamber, dark rain-beaten glass, rolling indigo storm swells."),
            ("loc_palc_05", "Ming-Era Painted Courtyard Corridor", "Muted crimson lacquered pillars, wet slate tiles, paper lanterns casting warm amber glow through twilight mist."),
            ("loc_map_06", "Aged Parchment Oil-Wash Map Plate", "Text-free antique hand-inked coastal peninsula, winding rivers, tiny tower sketches, tarnished compass rose."),
            ("prp_gobl_01", "Tarnished Pewter Goblet", "Dented dark metallic chalice catching faint candle flicker rim light."),
            ("prp_spoon_02", "Carved Dark-Oak Tasting Spoon", "Weathered grain wood spoon held in trembling silhouette grip."),
            ("prp_ledg_03", "Leather-Bound Tax/Ration Ledger", "Cracked dark oxblood binding, blank parchment pages (editor renders SVG currency comparison!)."),
        ],
        "scenes": [
            ("SC_001", "Dark atmospheric oil-painting diorama of a candlelit royal banquet hall; hunched food taster viewed from back-side holding carved wooden spoon above tarnished pewter goblet while drifting dust motes float in warm chiaroscuro shadows.", "Medium Wide, Slightly High", "slow 4% push-in", "quiet wooden creak & candle crackle"),
            ("SC_002", "Dim smoky medieval stone kitchen at 4 AM; massive hanging iron cauldron simmers over glowing muted embers as floating ash motes drift across rough timber prep table.", "Wide Atmospheric", "slow lateral dolly right", "hearth crackle & simmering pot"),
            ("SC_003", "Over-the-shoulder view of watchman in weathered iron kettle helm lifting warm flickering tallow lantern down muddy rain-slick cobblestone alley flanked by crooked timber houses.", "Over-the-Shoulder", "slow creeping push-in", "light drizzle & lantern creak"),
            ("SC_004", "Stylized dark oil-paint diorama of Host Barnaby in patched ochre tricorne and round spectacles standing beside ancient oak writing desk filled with blank parchment scrolls and brass quill.", "Medium Back/3-4", "gentle slow push-in", "soft quill scratch on parchment"),
            ("SC_005", "Cramped 1800s stone lighthouse lantern room battered by dark stormy indigo sea rain; glowing brass Fresnel lens casts warm amber beam across drifting mist and wet masonry.", "Wide Interior", "slow rotational feel push-in", "booming storm surf & wind howl"),
            ("SC_006", "Ming-era dark crimson lacquered palace corridor at twilight; rows of muted amber paper lanterns sway softly through drifting misty rain over wet dark slate tiles.", "Symmetrical Wide", "slow central forward glide", "distant rain & wooden chime"),
            ("SC_007", "Macro oil-painting still-life of cracked dark leather ledger book beside brass inkwell, dried wax seal, and tarnished bronze coins on scarred oak desk, zero text anywhere.", "Macro High 45°", "slow tiny slide left", "quiet room tone"),
            ("SC_008", "Vertical painted cross-section diorama showing clean overcast stone colonnade above thick earth strata and damp brick tunnel below lit by tiny flickering amber lantern.", "Front Orthographic Cutaway", "slow slight push-in", "distant dripping water"),
            ("SC_009", "Aged hand-inked antique parchment map showing coastal peninsula, five winding ink rivers, three tiny tower icons, and subtle compass star strictly without any letters or numbers.", "Overhead Top-Down", "slow subtle zoom-in", "soft parchment rustle"),
            ("SC_010", "Empty grim stone throne chamber at dawn; tall crimson tapestry sways dimly beside carved dark-oak chair bathed in single diagonal dusty window shaft.", "Wide Low Hero", "slow reverent pull-back", "hollow stone hall draft"),
            ("SC_011", "Macro close-up of tarnished pewter goblet steaming faintly with muted amber curls on dark oak table beside half-melted dripping beeswax candle, rich brushwork patina.", "Macro Close-Up", "very slow push-in", "tiny soft sizzle"),
            ("SC_012", "Snowy overcast medieval courtyard at pre-dawn; tiny wooden handcart sits beside frozen wooden well bucket under falling light snow flurries and glowing cottage window.", "Wide Establishing", "slow tracking drift left", "cold winter wind"),
            ("SC_013", "Dramatic low-angle silhouette of stooped servant carrying stacked blank wooden trays beneath towering arched stone colonnade filled with drifting incense smoke.", "Low Angle Wide", "slow forward dolly", "echoing slow footsteps"),
            ("SC_014", "Macro shot of ancient hanging brass balance scale resting unevenly beside small iron weights and scattered grain on dim oiled table catching soft amber candle rim.", "Macro Eye-Level", "gentle slow push-in", "tiny brass clink"),
            ("SC_015", "Poetic closing twilight shot of lone warm glowing window inside dark weathered stone manor perched above misty valley hills as gentle dusk rain falls, canvas-grain texture.", "Wide Telephoto", "slow final pull-back", "soft evening rain & owl"),
        ],
    },
    {
        "channel_id": "CH_012", "slug": "iron_chronicle_3d", "name": "Iron Chronicle 3D (Hardware-First Upgrade)",
        "ref_key": "ref_04_videoplayback", "rpm": "$6–$10", "runtime": "12–15 Min (~140 Clips | 4.5–4.8s Trim)",
        "style_lock": "Gritty cinematic WWII military documentary style, dark stormy ocean waves with freezing sea spray and mist, massive steel battleship or heavy tank silhouette cutting through thick cannon smoke and glowing orange tracer sparks, dramatic overcast slate-grey sky, low-angle telephoto lens, subtle 35mm war-reel film grain, no gore, no blood, no text.",
        "palette": "naval slate-steel #36402f, storm sky #1f2937, muted tracer amber #b45309, dark radar cyan #60a5fa",
        "acts": [
            ("Act 1 — Impossible Odds Hook (0:00–1:15 | 15 Clips)", "One tiny ship/tank vs giant enemy fleet (`Tactical Map SVG` + `Force Ratio Comparison Card`). Dark stormy horizon, thick smoke, zero gore."),
            ("Act 2 — Hidden Intel / Trap (1:15–4:00 | 32 Clips)", "Codebreaking, broken radar, freezing Arctic storm, ambush terrain (`[RESEARCH_BEAT]` + primary-source deck log quotes)."),
            ("Act 3 — First Contact & Mechanical Crisis (4:00–8:30 | 50 Clips)", "First distant salvo, jammed turret gear, flooded boiler room — pure engineering suspense using **85% hardware, radar & silhouettes** (zero close-up face morphs!)."),
            ("Act 4 — The Crazy Maneuver (8:30–12:00 | 30 Clips)", "Bold tactical flank or smoke-screen dash reversing impossible odds (animated SVG route overlay)."),
            ("Act 5 — Historical Legacy (12:00–14:30 | 13 Clips)", "Aftermath on calm misty dawn sea + archival engineering impact (`[CHART_BEAT]` specification card)."),
        ],
        "ideas": [
            "The Tiny Destroyer That Charged the World's Biggest Battleship (USS Johnston)",
            "How One Blind Submarine Escaped 30 Warships in Freezing Darkness",
            "The Single Tank That Blocked an Entire Army Division for 24 Hours",
        ],
        "ref_sheets": [
            ("hw_dest_01", "WWII Fletcher-Class Steel Destroyer (Zero Markings)", "Weathered matte slate-grey steel hull, twin forward gun turrets, tall tripod mast, billowing dark oil smoke, zero hull numbers/flags."),
            ("hw_bb_02", "Colossal Enemy Battleship Silhouette", "Towering dark-iron pagoda superstructure emerging dimly through heavy mist and distant gun flash glow."),
            ("hw_sub_03", "Weathered Steel Submarine Hull & Conning Tower", "Wet dark charcoal riveted conning tower, periscope mast cutting cold Arctic sea spray."),
            ("hw_tank_04", "Heavy Armored Tank (Zero Emblems)", "Mud-and-frost dusted olive steel hull, thick riveted turret, long gun barrel, parked hulled-down behind slate boulder."),
            ("hw_bomb_05", "Twin-Engine Matte Olive Bomber", "Dented aluminum cowling, spinning prop arcs, thin dark oil smoke ribbon streaming past slate overcast clouds."),
            ("chr_cmd_01", "Bridge Commander Silhouette (Back/Side Only)", "Heavy dark naval greatcoat, peaked cap, brass binoculars raised — strictly back/silhouette framing (ZERO face morphs!)."),
            ("loc_sea_01", "Stormy Arctic North Atlantic Swells", "Dark lead-grey rolling waves, freezing sea spray, low moody overcast ceiling, thick distant fog bank."),
            ("loc_subrm_02", "Wet Riveted Submarine Control Room", "Cramped pipe-lined steel interior, tarnished brass dive wheel, muted amber-red bulkhead lamp, zero readable dials."),
            ("loc_ridge_03", "Misty Alpine Pine Tank Ridge", "Blue-grey shaded snow drifts (zero pure-white blowout!), dark granite boulders, heavy swirling mist."),
            ("loc_map_04", "Dark-Slate Tactical Radar Table (#0f172a)", "Topographic coastal contour lines, brass edge frame, tarnished military compass — editor overlays SVG sortie routes!"),
            ("loc_cloud_05", "Moody Slate Cloud Valley", "Towering muted grey overcast cumulus banks with soft warm muted horizon break."),
            ("prp_rad_01", "Circular Green-Cyan Phosphor Radar Screen", "Recessed dark steel bezel with faint concentric sweep rings (editor adds dynamic blips/labels)."),
            ("prp_valve_02", "Tarnished Brass Dive Valve Wheel", "Wet dark steel piping with dripping condensation beads."),
            ("prp_shell_03", "Brass Artillery Shell Casing Macro", "Matte scratched brass cylinder resting on wet dark steel deck plate — zero blood/gore!"),
        ],
        "scenes": [
            ("SC_001", "Low-angle telephoto shot of a lone weathered steel destroyer charging straight into freezing dark ocean spray and thick rolling cannon smoke toward massive battleship silhouettes on stormy horizon.", "Wide Low Telephoto", "slow steady push-in", "booming ocean surf & distant salvo"),
            ("SC_002", "Back-view silhouette of naval commander in heavy dark greatcoat holding brass binoculars on rain-beaten open bridge wing overlooking misty grey fleet wakes.", "Medium Back View", "slow subtle track right", "cold gale wind & steel creak"),
            ("SC_003", "Tight atmospheric interior of cramped wet submarine control room lit by muted amber-red bulkhead lamp; silhouetted hands turn tarnished brass dive valve wheel cleanly.", "Medium Eye-Level", "slow creeping push-in", "heavy valve groan & hull ping"),
            ("SC_004", "Wide aerial shot of vintage twin-engine matte olive bomber banking smoothly between dark slate overcast cloud canyons with one thin dark oil smoke ribbon trailing left engine.", "Medium Wide Rear 3/4", "smooth parallel track", "deep radial prop drone"),
            ("SC_005", "Heavy olive armored tank with zero emblems hulled-down behind weathered slate boulder along snowy alpine ridge; all snow shaded blue-grey midtones with zero pure-white blowout.", "Wide Low Hero", "slow push-in along ridge", "cold mountain wind & faint engine idle"),
            ("SC_006", "Dark-slate #0f172a overhead tactical map table with blank coastal contour lines and tarnished brass compass near bottom edge under soft warm desk lamp cone, zero text or flags.", "Overhead Top-Down", "slow slight zoom-in", "soft room hum"),
            ("SC_007", "Macro close-up of recessed circular dark-steel naval radar console with subtle dim cyan sweep glow inside smoky darkened bridge, zero readable numbers.", "Macro Shallow DOF", "slow tiny push-in", "soft rhythmic sonar ping"),
            ("SC_008", "Wet dark submarine conning tower breaching slowly through icy slate-blue Arctic swells as freezing sea spray bursts around riveted iron hatch.", "Wide Sea-Level", "slow steady track", "crashing cold wave surge"),
            ("SC_009", "Macro close-up of heavy brass artillery shell casings rolling slightly across wet dark riveted steel gun deck amid faint cordite smoke wisps, strictly zero blood or gore.", "Macro Low Angle", "gentle lateral drift", "hollow brass clatter"),
            ("SC_010", "Wide telephoto shot of dense protective grey smoke screen billowing across choppy lead-grey ocean surface masking destroyer silhouette with faint warm orange horizon reflections.", "Extreme Wide", "slow tracking glide", "deep wind & turbine hum"),
            ("SC_011", "Misty twilight aerial looking down on steel convoy wake ribbons carving parallel dark-blue lines across flat overcast ocean stretching into thick fog bank.", "High Aerial Wide", "slow forward glide", "muffled wind"),
            ("SC_012", "Inside dimly lit armored turret breech; oiled dark steel gears and hydraulic cylinder illuminated by single warm amber inspection lamp drifting with faint grease mist.", "Medium Close-Up", "slow push-in on gear lock", "heavy metallic clank"),
            ("SC_013", "Tank tracks crushing through muddy frost-dusted pine forest road in thick morning fog, warm muted amber headlight sliver illuminating swirling breath mist.", "Low Ground Close-Up", "slow tracking follow", "heavy steel tread crunch"),
            ("SC_014", "Solitary weathered bronze ship bell glistening with cold rain droplets on deserted dawn forecastle overlooking calm steel-grey sea mist.", "Close-Up Eye-Level", "static reverent hold", "soft single bell resonance"),
            ("SC_015", "Wide closing dawn shot of quiet misty ocean horizon as soft muted amber light breaks under heavy slate clouds behind lone steel warship silhouette heading calmly home.", "Wide Telephoto", "slow final pull-back", "calm ocean swell & wind"),
        ],
    },
]


def render_act_md(s: dict[str, Any], m: dict[str, Any]) -> str:
    cuts = m["cuts"]
    col = m["color"]
    acts_txt = "\n".join(f"### {t}\n- {d}" for t, d in s["acts"])
    ideas_txt = "\n".join(f"{i}. **{x}**" for i, x in enumerate(s["ideas"], 1))
    return f"""# {s['name'].upper()} — 01_ACT_IDEAS (v5.2 · 5-MIN FORENSICS UPGRADE)
**Channel ID:** `{s['channel_id']}` | **Slug:** `{s['slug']}` | **Est. RPM:** `{s['rpm']}` | **Target Runtime:** `{s['runtime']}`
**Reference Analyzed:** `{m['source_file']}` (`{m['probe']['width']}x{m['probe']['height']}`, `{m['probe']['duration_sec']}s` total, **`180` frames / `0:00–5:00`** extracted)
**Measured Reference Metrics:** Cuts/5m: **`{cuts['total_cuts_5min']}`** (`{cuts['cuts_per_min']}/min`) · Hook ASL: **`{cuts['hook_asl_sec']}s`** · Body ASL: **`{cuts['body_asl_sec']}s`** · Luma: **`{col['mean_luma']}`** · Sat: **`{col['mean_sat_0_255']}`**

{GLOBAL_FLOW_RULES}

## PART B: COMPLETE ACT & STORY BLUEPRINT
{acts_txt}

## PART C: 3 READY-TO-PRODUCE VIRAL EPISODE IDEAS
{ideas_txt}

## PART D: MANDATORY YPP v5.1/v5.2 VALUE INJECTION CHECKLIST (EVERY EPISODE)
- **STRUCTURE_MODE Rotation:** Tag every episode `MODE_A | MODE_B | MODE_C | MODE_D` (never repeat previous 2 uploads!).
- **Deep Research Floor:** Minimum **3 non-surface verified facts** (dates, real engineering/physics specs, survival math, primary-source logs).
- **Modern Relevance Bridge:** At least 1 clear connection explaining *"Why this matters today"*.
- **Editor Analytical Graphics:** Minimum **1 custom HTML/SVG overlay every 60–90 seconds** (`0%` baked AI text!).
- **Zero Lip-Sync / Zero Micro-Hands:** 100% ElevenLabs Narration outside JSON; visuals stay back-view, silhouette, wide, POV, or macro!
"""


def render_breakdown_md(s: dict[str, Any], m: dict[str, Any]) -> str:
    cuts = m["cuts"]
    sheets_rows = "\n".join(f"| `{tag}` | **{title}** | {desc} | Borderless, Zero Text, Matte Midtones |" for tag, title, desc in s["ref_sheets"])
    sc_rows = "\n".join(
        f"| `{sid}` | `l{sid.split('_')[1]}` | `4.6s` (6s trim -1.2s) | `{cam}` | {desc} | `{mot}` | `{sfx}` |"
        for sid, desc, cam, mot, sfx in s["scenes"]
    )
    # Build extended beat-by-beat pacing matrix for full episode production (20+ page depth!)
    beat_blocks = []
    for act_idx, (act_title, act_desc) in enumerate(s["acts"], 1):
        beat_blocks.append(
            f"### Act {act_idx} Production Directive — {act_title}\n"
            f"- **Narrative Function:** {act_desc}\n"
            f"- **Flow Shot Mix:** `40%` Atmospheric Wide/Establishing · `30%` Back/Over-the-Shoulder/Silhouette · `20%` Macro Object/Hardware POV · `10%` Clean Editor Graphic Base Plate.\n"
            f"- **Transition Rule:** Hard cut on vocal punch (`0.08–0.12s` eye-lead), `4.8s` max raw clip (`-1.2s` tail trim kills Low-Priority morphing).\n"
            f"- **Mandatory Value Overlay:** Insert 1–2 spell-checked HTML/SVG cards (`[RESEARCH_BEAT]` / `[CHART_BEAT]` / `[HUD_BEAT]` / `[MAP_BEAT]`) per 60–90s.\n"
            f"- **Lighting & Particle Check:** Confirm dust motes / snow / rain / sea spray / candle haze present in EVERY shot — zero plain white flat walls!\n"
        )
    acts_deep = "\n".join(beat_blocks)

    return f"""# {s['name'].upper()} — 02_SCENE_BREAKDOWN_MAKER (v5.2 · DEEP MASTER BLUEPRINT)
**Channel ID:** `{s['channel_id']}` | **Slug:** `{s['slug']}` | **Reference:** `{m['source_file']}` (`180` frames audited @ `0:00–5:00`)
**Forensic Comparison:** Reference Body ASL = **`{cuts['body_asl_sec']}s`** (`{cuts['cuts_per_min']}/min`) → **Our Upgraded Target = `4.5–4.8s` Flow-trimmed (`~13/min` max stability, or `2.8–3.5s` split-angles where fast-cut needed!)**

{GLOBAL_FLOW_RULES}

## PART B: MASTER LOCKED REFERENCE SHEET DATABASE (ZERO GLITCH CONTINUITY)
> **CRITICAL LOCK:** Generate these sheets FIRST before generating episode scenes. Reject ANY sheet containing baked labels (`THREE-QUARTER VIEW`, `MACRO DETAIL`, `PRP NEWS`) or multi-panel grids!

| Coded Tag | Role / Lock Angle | Visual DNA Lock (Zero Real/IP/Brand Names) | Hygiene Gate |
| :--- | :--- | :--- | :--- |
{sheets_rows}

## PART C: ACT-BY-ACT DIRECTION & CAMERA CHOREOGRAPHY
{acts_deep}

## PART D: 15-SCENE UPGRADED PRODUCTION BREAKDOWN TABLE (FLOW 3.1 CALIBRATED)
| Scene ID | Line | Target Dur | Camera Framing | Pure Visual Action (Zero Lip-Sync / Zero Micro-Hands) | Single Motion | Foley / SFX |
| :--- | :---: | :---: | :--- | :--- | :--- | :--- |
{sc_rows}

## PART E: VIDEO EDITOR POST-PRODUCTION & ADJUSTMENT LAYER SPEC (AUTO-FETCHED)
- **Global Adjustment Layer:** `35mm Film Grain: 2.0%` + `Soft Vignette: 0.14` + `Sharpness: -5` (dissolves ~90% Low-Priority white dots!).
- **Auto Tail-Trim:** Cut final `1.2s` off every raw `6.0s` Flow clip (`4.5–4.8s` sharp window).
- **Safe-Zone CSS (Top-Right Pills):** `top: 44px; right: 56px; max-width: 360px; white-space: nowrap;`
- **Audio Master:** Clean ElevenLabs VO untouched + dynamic music ducking (`-20 dB`) + `-14.0 LUFS / -1.0 dBTP` final loudnorm.
- **Anti-IP & YPP Audit:** Zero real brands, zero license plate text, zero gore/blood, zero AI expert advice, zero silent no-VO slop.

## PART F: TRANSCRIPT & HOOK WRITING ARCHITECTURE (FOR WRITER AGENT 02)
1. **First 12 Seconds (Immediate Pattern Interrupt):** Drop viewer directly into the core impossible premise / crisis / shock statistic — zero channel intros, zero "Welcome back!" fluff.
2. **Sentence Rhythm:** Mix short 5–8 word punch lines with 14–18 word explanatory clauses (`~140–155 WPM`). Every 2 sentences MUST advance physical action OR deliver a concrete measurable fact.
3. **Micro-Cliffhanger Every 90 Seconds:** Plant an unresolved visual/data question right before each mid-roll window (*"What happened at 4:12 AM changed everything..."*).
4. **Comment Magnet Ending:** Tie closing question directly to the episode's core thesis, secret word (`CH_014`), moral gate choice (`CH_011`), personal car memory (`CH_010`), ironic modern contrast (`CH_009`), or tactical verdict (`CH_012`).
5. **Pre-Flight Check:** Pass `python scripts/validate_faceless.py --dir <staging> --channel {s['slug']} --expected <scenes>` (`8/8` v5.1 gates!) before packaging.
"""


def render_prompt_md(s: dict[str, Any]) -> str:
    blocks = []
    for sid, desc, cam, mot, sfx in s["scenes"]:
        obj = build_json_prompt(sid, s["style_lock"], s["palette"], cam, desc, mot, sfx, mode="HERO-VID" if int(sid.split("_")[1]) % 3 != 0 else "STILL")
        blocks.append(f"### `{sid}` ({cam})\n```json\n{json.dumps(obj, indent=2, ensure_ascii=False)}\n```")
    all_blocks = "\n\n".join(blocks)
    return f"""# {s['name'].upper()} — 03_PROMPTING_ENGINE (v5.2 · 15 UPGRADED FLOW PROMPTS)
**Channel ID:** `{s['channel_id']}` | **Slug:** `{s['slug']}` | **Model:** Google Flow Ultra Low-Priority (`6s` raw → `4.5–4.8s` editor trim)

## MASTER FLOW STYLE-LOCK PROMPT (APPEND TO EVERY SCENE)
```text
{s['style_lock']}
```

## MANDATORY NEGATIVE PROMPT LOCK
```text
{NEG_UNIVERSAL}
```

## 15 BATTLE-TESTED UPGRADED DUAL-PURPOSE JSON PROMPTS (`SC_001`–`SC_015`)
{all_blocks}
"""


def main() -> None:
    for s in SPECS:
        m = METRICS[s["ref_key"]]
        ch_dir = NICHES / s["slug"]
        ch_dir.mkdir(parents=True, exist_ok=True)

        # Write upgraded local deep master files (keep v5.2 upgraded copies + clean filenames)
        (ch_dir / "01_act_ideas_v52.md").write_text(render_act_md(s, m), encoding="utf-8")
        (ch_dir / "02_scene_breakdown_maker_v52.md").write_text(render_breakdown_md(s, m), encoding="utf-8")
        (ch_dir / "03_prompting_engine_v52.md").write_text(render_prompt_md(s), encoding="utf-8")

        # Update EDIT_BLUEPRINT.json with REAL measured 5-min reference metrics + 4.8s trim rule + sharpness -5!
        eb_p = ch_dir / "EDIT_BLUEPRINT.json"
        eb = json.loads(eb_p.read_text(encoding="utf-8")) if eb_p.exists() else {}
        eb["schema_version"] = "5.2"
        eb["updated_at"] = TODAY
        eb["reference_metrics_5min"] = {
            "source_file": m["source_file"],
            "frames_extracted": m["frames_extracted"],
            "resolution": f"{m['probe']['width']}x{m['probe']['height']}",
            "duration_sec": m["probe"]["duration_sec"],
            "measured_cuts_5min": m["cuts"]["total_cuts_5min"],
            "measured_cuts_per_min": m["cuts"]["cuts_per_min"],
            "measured_hook_asl_sec": m["cuts"]["hook_asl_sec"],
            "measured_body_asl_sec": m["cuts"]["body_asl_sec"],
            "measured_mean_luma": m["color"]["mean_luma"],
            "measured_mean_sat": m["color"]["mean_sat_0_255"],
        }
        eb.setdefault("pacing", {})
        eb["pacing"]["flow_tail_trim_sec"] = 1.2
        eb["pacing"]["max_clip_sec"] = 4.8
        eb.setdefault("color_and_polish", {})
        eb["color_and_polish"]["grain_pct"] = 2.0
        eb["color_and_polish"]["vignette_strength"] = 0.14
        eb["color_and_polish"]["sharpness"] = -5
        eb["master_flow_style_lock"] = s["style_lock"]
        eb_p.write_text(json.dumps(eb, indent=2, ensure_ascii=False), encoding="utf-8")

        # Also refresh CHANNEL_MASTER_SPEC.json updated_at + schema_version
        sp_p = ch_dir / "CHANNEL_MASTER_SPEC.json"
        if sp_p.exists():
            sp = json.loads(sp_p.read_text(encoding="utf-8"))
            sp["schema_version"] = "5.2"
            sp["updated_at"] = TODAY
            sp["files"]["act_ideas_v52"] = "01_act_ideas_v52.md"
            sp["files"]["scene_breakdown_v52"] = "02_scene_breakdown_maker_v52.md"
            sp["files"]["prompting_engine_v52"] = "03_prompting_engine_v52.md"
            sp["prompting_rules"]["master_flow_style_lock"] = s["style_lock"]
            sp["prompting_rules"]["editor_trim_rule"] = "Auto-trim last 1.2s of every 6s Flow clip (sharp 4.5-4.8s window)."
            sp_p.write_text(json.dumps(sp, indent=2, ensure_ascii=False), encoding="utf-8")

        print(f"UPGRADED {s['channel_id']} ({s['slug']}): 3 deep v5.2 packs (15 JSON prompts) + measured EDIT_BLUEPRINT.json")

    print("\nALL 5 TOP MUST-GO CHANNELS UPGRADED TO v5.2 (75 JSON PROMPTS + 900-FRAME FORENSICS)!")


if __name__ == "__main__":
    main()
