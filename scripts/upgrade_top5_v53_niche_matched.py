"""v5.3 TRUE NICHE-MATCHED UPGRADE for Top 5 Channels (CH_014, CH_011, CH_009, CH_010, CH_012).
Fixes over-realistic 3D/oil-painting drift -> locks TRUE competitor-matched stylized animation/doc DNA
with 20-30% upgraded lighting, outfits, backgrounds, Character Reference Sheets, and EXACT 15-scene
frame-by-frame starting sequences matching each competitor's real video (SC_001..SC_015)!
"""

from __future__ import annotations

import datetime
import json
from pathlib import Path
from typing import Any

NF_ROOT = Path(r"D:\Niche_Factory_Studio")
NICHES = NF_ROOT / "niches"
TODAY = datetime.date.today().isoformat()

NEG_BASE = (
    "no text, no letters, no numbers, no words, no subtitles, no speech bubbles, no watermarks, "
    "no UI elements, no video player UI, no 4-grid, no 2x2 grid, no split screen, no film border, "
    "no frame numbers, no sprocket holes, no pure white flat background, no blown highlights, "
    "no lens flare, no gore, no blood, no real brand logos, no license plate text"
)

def make_scene_json(sid: str, style_lock: str, neg: str, palette: str, cam: str, scene: str, mode: str = "STILL") -> dict[str, Any]:
    return {
        "scene_meta": {
            "scene_id": sid,
            "line_tag": f"l{sid.split('_')[1]}",
            "duration_seconds": 3.5,
            "raw_flow_seconds": 6.0,
            "editor_trim_tail_sec": 1.2,
            "aspect_ratio": "16:9",
            "render_mode": mode,
            "continuity_source": "CLEAN_SCENE_CUT",
        },
        "visual_style": {
            "style_lock": style_lock,
            "color_palette": palette,
            "lighting_shield": "Balanced matte-cel or natural overcast contrast, zero blown white blowout, subtle grain/dust/mist masking.",
        },
        "visual_prompt": f"{scene} {style_lock} Edge-to-edge single unified 16:9 frame, zero baked text.",
        "animation_motion": {
            "primary_motion": "slow 4% push-in" if mode == "HERO-VID" else "static clean composition",
            "ambient_motion": "subtle floating dust/snow/mist drift",
            "pace": "smooth controlled single motion, zero tearing, zero morphing",
        },
        "camera": {"framing": cam},
        "audio_and_voice_lock": {"dialogue": False, "lip_sync": False},
        "negative_prompt": neg,
    }


TOP5: list[dict[str, Any]] = [
    {
        "channel_id": "CH_014", "slug": "pov_science_explores", "name": "POV Science Explores",
        "ref_slug": "ref_01_raphexplores",
        "style_lock": (
            "clean stylized 2D-3D cartoon animation, expressive rounded-head cartoon character with bold uniform "
            "charcoal-black ink outlines, vibrant matte-cel shaded colors, rich detailed stylized 3D-lit background "
            "environments, soft cozy volumetric haze with tiny dust motes, playful science-adventure cartoon vibe, "
            "NOT photorealistic, NOT realistic human face, NOT Arcane, NOT anime"
        ),
        "neg": NEG_BASE + ", no photorealism, no realistic human skin, no realistic hair strands, no anime, no oil painting, no talking mouths",
        "palette": "cozy midnight indigo #1a2b4c, warm bedroom amber #e69f42, bright hoodie crimson #c0392b, backpack teal #16a085",
        "char_sheet": "alex_hero_v53: playful stylized rounded-head cartoon teen, crisp black ink outlines, crimson-red zip hoodie with rolled sleeves over cream tee, dark slate jeans, bright red sneakers, teal expedition backpack, expressive dot-oval cartoon eyes.",
        # Exact 1:1 shot-beat match to @RaphExplores 0:00–1:40!
        "scenes": [
            ("SC_001", "Close-up of stylized rounded-head cartoon teen boy sleeping peacefully under muted blue checkered quilt in cozy indigo night bedroom with soft cyan ceiling glow.", "Medium Close-Up"),
            ("SC_002", "Close-up of chunky cartoon twin-bell alarm clock on warm oak nightstand with completely blank matte cream dial face and soft night glow, zero digits.", "Close-Up"),
            ("SC_003", "Low-angle wide cartoon shot looking beneath wooden bedframe where a glowing tiny glass test tube rolls across plank floor surrounded by floating dust motes.", "Low Angle Wide"),
            ("SC_004", "High overhead cartoon shot of cozy checkered-quilt bedroom as soft vertical glowing cyan light shaft beams directly onto sleeping rounded-head teen.", "High Overhead Wide"),
            ("SC_005", "Medium cartoon shot of glowing cyan silhouette energy gently lifting sleeping teen two feet above bed while cartoon blanket floats softly in mid-air.", "Medium Wide"),
            ("SC_006", "Wide starry dusk cartoon shot looking out over calm amber wheat field and cozy suburban houses beneath glowing vertical blue beam rising into night sky.", "Wide Establishing"),
            ("SC_007", "Stylized cartoon interior looking past red striped bedroom curtains and brass telescope aimed toward distant glowing house across starry neighborhood.", "Wide Framed POV"),
            ("SC_008", "Stylized cartoon downward vertigo view looking straight down a glowing cyan energy tunnel descending deep beneath blue clouds, zero numbers.", "Top-Down Vertical"),
            ("SC_009", "Morning cartoon bedroom close-up of same rounded-head teen wearing cream sleep tee stretching dramatically to smack red button on blank twin-bell alarm clock.", "Medium Close-Up"),
            ("SC_010", "Macro close-up of shiny cartoon red snooze button smoking slightly between two silver clock bells on oak nightstand, warm sunlight dust beam.", "Macro Close-Up"),
            ("SC_011", "Stylized cartoon morning kitchen wide shot; teen wearing crimson-red zip hoodie over cream tee sitting at table beside younger sister in pink shirt while fluffy orange cat leaps comically across wooden table.", "Wide Interior"),
            ("SC_012", "Cartoon medium shot of crimson-hoodie teen happily holding thumbs-up at breakfast table beside blank yellow cereal box and tiny squirrel perched near window.", "Medium Eye-Level"),
            ("SC_013", "Side-view stylized cartoon running shot of crimson-hoodie teen with teal backpack and red sneakers sprinting energetically along sunlit road past golden wheat fields.", "Wide Side Track"),
            ("SC_014", "Wide cartoon road shot of crimson-hoodie teen with teal backpack slowing down next to wooden roadside bench and tilted blank yellow highway signpost.", "Medium Wide"),
            ("SC_015", "Playful cartoon over-the-shoulder shot from behind crimson-hoodie teen watching bright yellow school bus driving down straight country wheat-field road under puffy blue-sky clouds.", "Wide Back View"),
        ],
        "ref_frames": [1, 3, 5, 7, 11, 15, 25, 29, 35, 41, 43, 45, 47, 51, 55],
    },
    {
        "channel_id": "CH_011", "slug": "imaginary_survival_pov", "name": "Imaginary Survival POV",
        "ref_slug": "ref_02_yourimaginarylife",
        "style_lock": (
            "clean stylized 2D flat-vector survival animation, expressive minimalist rounded-head cartoon characters "
            "with uniform dark outlines, colored winter parkas and beanies, crisp matte cel-shaded environments with "
            "layered soft winter fog and falling snow flurries, cozy warm amber cabin glow vs cool slate-blue exterior, "
            "graphic-novel animated series look, NOT photorealistic, NOT 3D Unreal CGI"
        ),
        "neg": NEG_BASE + ", no photorealism, no gritty realistic 3D CGI, no realistic human faces, no oil painting, no talking mouths",
        "palette": "winter fog slate #52616b, armored charcoal #2c353d, RV stripe amber #e68a2e, cabin tungsten #f5b041",
        "char_sheet": "sam_rv_v53: minimalist stylized 2D survival hero in olive parka, dark grey beanie, scarf; 6-wheel boxy charcoal-and-amber armored camper RV with welded steel roof rack.",
        # Exact 1:1 shot-beat match to @YourImaginaryLifeYT 0:00–1:35!
        "scenes": [
            ("SC_001", "Wide stylized 2D winter yard shot outside corrugated grey shipping container fence; three minimalist cartoon guards hold a waving metal door panel amid falling snow.", "Wide Establishing"),
            ("SC_002", "Stylized 2D close-up through frosted chain-link gate with brass padlock as shadowy cartoon zombie silhouettes press hands against fogged wire mesh.", "Medium Close-Up"),
            ("SC_003", "Minimalist 2D dark-purple and cyan tactical fuel-tank graphic plate showing glowing amber bar gauge column on blank slate panel, zero text or numbers.", "Flat Graphic Plate"),
            ("SC_004", "Stylized 2D overhead dark-teal topographic mountain route map with winding glowing cyan path connecting snowy peaks and tiny depot silhouettes, zero text.", "Overhead Top-Down"),
            ("SC_005", "Side orthographic stylized 2D shot of long boxy 6-wheel charcoal-and-amber armored survival camper RV parked against deep snowy night sky, glowing tiny windows.", "Wide Side Profile"),
            ("SC_006", "Minimalist 2D snowy daylight yard shot showing small black quadcopter drone hovering steadily above open dark supply crate on pale fog-slate snowbank.", "Wide Eye-Level"),
            ("SC_007", "Crisp stylized 2D daytime side cutaway view of boxy charcoal-and-amber armored RV revealing cozy wood-paneled mini interior rooms and solar roof panels.", "Wide Cutaway"),
            ("SC_008", "Moody twilight 2D illustration of low rectangular concrete outpost bunker glowing warm amber from three small windows beneath cool slate-blue snow sky.", "Wide Eye-Level"),
            ("SC_009", "Atmospheric 2D wide fog scene across snowy chain-link compound gate as two cartoon guards in grey parkas stand alert holding tiny flashlights.", "Wide Foggy"),
            ("SC_010", "Stylized 2D hero shot of armored charcoal-and-amber RV parked outside snow-dusted brick depot beside giant blank circular clocktower moon backdrop.", "Wide Side-Hero"),
            ("SC_011", "Stylized 2D medium shot of rounded-head guard in slate uniform clutching locked chain-link gate panel as harsh blizzard gust bends metal sheet sideways.", "Medium Wide"),
            ("SC_012", "Stylized 2D cozy-dark bunker interior showing three distinct cartoon survivors in olive parka, teal beanie, and rust scarf conversing silently beside steel locker door.", "Medium Wide"),
            ("SC_013", "Stylized 2D dark-slate isometric architectural cutaway diagram showing fenced snowy compound perimeter glowing with subtle cyan and coral border lines, zero text.", "Isometric Graphic"),
            ("SC_014", "Cozy warm amber-lit 2D radio room interior; minimalist survivor wearing headphones sits at wooden desk turning dial on vintage reel-to-reel tape machine beside clipboard.", "Medium Interior"),
            ("SC_015", "Warm cozy 2D close-up over desk showing spinning dark tape reels, glowing muted green oscilloscope wave line, steaming mug, and snowfall outside small window.", "Close-Up Interior"),
        ],
        "ref_frames": [1, 3, 5, 7, 9, 11, 13, 15, 19, 21, 27, 47, 45, 51, 55],
    },
    {
        "channel_id": "CH_009", "slug": "grim_history_2d", "name": "Grim History 2D",
        "ref_slug": "ref_05_videoplayback_1",
        "style_lock": (
            "charming stylized 2D illustrated history-comedy animation, richly painted hand-inked matte historical "
            "backgrounds (warm terracotta, sandstone, muted wood, dusty parchment), bold uniform charcoal-black ink "
            "outlines, expressive stylized 2D full-body cartoon characters (rounded faces, simplified charming proportions, "
            "full colorful era tunics and hats — upgraded beyond stick limbs, zero mixed realistic bodies!), warm balanced "
            "daylight and lantern glow, witty graphic-novel storytelling look, NOT photorealistic, NOT oil-painting realism"
        ),
        "neg": NEG_BASE + ", no photorealism, no oil painting realism, no dark horror movie CGI, no plain white void background, no talking mouths, no anime",
        "palette": "warm terracotta #b4653d, parchment ochre #d8b47c, jade canal teal #3f7d7a, bold charcoal ink #1f1b18",
        "char_sheet": "grim_cast_v53: expressive stylized 2D illustrated characters (uniform ink line weight) — young girl in cream-indigo tunic with twin braids, father in blue-trimmed cotton robe, witty host Barnaby in ochre tricorne & glasses.",
        # Exact 1:1 shot-beat match to @BernardAnimationOfficial (Aztec 1480 CE!) 0:00–1:30!
        "scenes": [
            ("SC_001", "Wide stylized 2D hand-painted panorama of ancient stepped pyramid city rising out of calm blue-teal lake canals connected by stone causeways beneath warm overcast clouds.", "Extreme Wide Panorama"),
            ("SC_002", "Stylized 2D warm timber-and-adobe craftsman workshop interior; cheerful cartoon father in white-and-blue cotton robe working clay bowls on wooden bench with cozy baskets around.", "Wide Interior"),
            ("SC_003", "Stylized 2D interior shot of cozy adobe room featuring small carved stone altar with marigold petals and clay bowl while cartoon father stands respectfully beside it.", "Medium Wide"),
            ("SC_004", "Stylized 2D macro still-life of woven brown leather ancient sandals resting neatly on small carved wooden stool beside sunlit adobe wall and woven rug.", "Close-Up Still Life"),
            ("SC_005", "Stylized 2D warm weaving room filled with colorful patterned rugs hanging on wooden looms; smiling cartoon father stands cleanly centered holding cloth bolt.", "Medium Interior"),
            ("SC_006", "Close-up stylized 2D warm-lit portrait shot of proud smiling cartoon father in white-blue tunic against colorful woven terracotta tapestries.", "Medium Close-Up"),
            ("SC_007", "Warm cozy 2D cartoon interior of proud smiling father gently cradling swaddled baby bundle wrapped in cream woven blanket beside glowing earthen hearth.", "Medium Close-Up"),
            ("SC_008", "Stylized 2D warm adobe interior where kneeling cartoon father smiles fondly down at tiny expressive braided cartoon daughter standing on patterned woven mat.", "Wide Interior"),
            ("SC_009", "Cute stylized 2D close-up of young braided cartoon daughter sitting cheerfully on geometric terracotta floor rug holding one small blue blossom.", "Medium Close-Up"),
            ("SC_010", "Wide sunny-muted 2D outdoor landscape of lush green cornfield flanking winding blue irrigation canal while tiny braided cartoon girl walks along dirt path toward misty volcano.", "Wide Exterior"),
            ("SC_011", "Close-up stylized 2D shot of smiling young braided cartoon girl standing happily surrounded by towering emerald corn stalks with bold clean ink outlines.", "Medium Close-Up"),
            ("SC_012", "Vibrant matte-cel 2D market shot of young braided cartoon girl tucked cheerfully beside overflowing woven baskets of bright orange-gold marigold flowers.", "Medium Wide"),
            ("SC_013", "Stylized 2D bustling market corner showing older painted-face cartoon merchant woman in patterned shawl peering suspiciously toward cheerful young braided girl behind flower baskets.", "Medium Wide"),
            ("SC_014", "Stylized 2D cozy stone window view showing thoughtful young braided cartoon girl framed inside carved dark window overlooking bright misty green mountain jungle.", "Medium Framed"),
            ("SC_015", "Dramatic warm-dusk 2D adobe interior shot of stern cartoon father waving admonishing finger while worried young braided cartoon girl listens silently beside amber window light.", "Medium Two-Shot"),
        ],
        "ref_frames": [1, 5, 9, 13, 15, 17, 19, 21, 23, 25, 29, 31, 35, 39, 49],
    },
    {
        "channel_id": "CH_010", "slug": "lost_motors_archive", "name": "Lost Motors Archive",
        "ref_slug": "ref_03_britainslostcars",
        "style_lock": (
            "clean photoreal 35mm British vintage automotive documentary photography, natural overcast cloudy daylight, "
            "damp UK suburban brick street or quiet brick workshop bay, subtle authentic Kodak film grain, soft muted "
            "wet reflections with zero white glare, blank unreadable metal license plates, ZERO auction logos, ZERO faces, ZERO hands"
        ),
        "neg": NEG_BASE + ", no auction hall, no Mathewsons logo, no wall banners, no dealership signs, no faces, no hands, no glossy studio white sweep",
        "palette": "overcast slate #3d4852, British racing green #1d4035, harvest ochre #b08968, wet brick maroon #5c2a2e",
        "char_sheet": "car_lock_v53: 5-angle locked vehicle bible (front 3/4, rear 3/4, side profile, open hood engine bay, walnut dash macro) with strictly blank plates & gauges.",
        # Exact 1:1 shot-beat match to @BritainsLostCars1 0:00–1:35!
        "scenes": [
            ("SC_001", "Front three-quarter 35mm documentary shot of 1970s dark British racing green sleek coupe parked on damp overcast UK stone courtyard, blank metal plate, zero logos.", "Medium Wide Front 3/4"),
            ("SC_002", "Side-front 35mm shot of vintage silver 1990s European estate wagon parked cleanly on wet cobbled British street beside dark brick garden wall, blank plate.", "Medium Wide"),
            ("SC_003", "Cute boxy bright sky-blue 1990s tiny city hatchback parked beside damp brick kerb under overcast grey UK sky, pitted bumper, blank plate frame.", "Medium Wide Front 3/4"),
            ("SC_004", "Warm interior 35mm documentary shot through open driver door of 1970s sedan showing muted mustard-tan vinyl seats, wood trim door card, and blank faded gauges.", "Medium Interior"),
            ("SC_005", "Tight macro detail shot across worn lower chrome door sill and tan vinyl seat edge showing subtle age patina, soft cloudy natural light.", "Macro Close-Up"),
            ("SC_006", "Front three-quarter shot of boxy 1970s dark crimson compact sedan with hood propped fully open inside quiet damp brick garage lane, blank front plate.", "Medium Wide Open Hood"),
            ("SC_007", "High-angle macro close-up peering down into weathered mustard-yellow 1970s compact engine bay showing cast-iron block, hoses, and worn patina.", "High Macro Engine"),
            ("SC_008", "Tight macro close-up of classic inline-4 carburetor, metal valve cover, and braided rubber hoses bathed in calm overcast daylight.", "Macro Engine Detail"),
            ("SC_009", "Three-quarter rear-side shot of 1970s burgundy boxy estate wagon parked neatly along quiet overcast red-brick terraced UK street, blank rear plate.", "Medium Wide Rear 3/4"),
            ("SC_010", "Open-hood side-three-quarter documentary shot of faded brown-bronze 1970s coupe parked beside wet brick workshop doors with chrome engine bay exposed.", "Medium Wide"),
            ("SC_011", "Clean diagonal engine-bay macro of tidy classic twin-cam hoses and weathered brass fittings inside damp overcast workshop courtyard.", "Macro High Angle"),
            ("SC_012", "Bright open-door & open-hood side view of classic crimson boxy 1970s compact parked along damp overcast suburban asphalt lane, blank plate.", "Wide Side-Front"),
            ("SC_013", "Side-front 35mm shot of weathered faded charcoal-grey 2000s compact five-door city hatchback parked on empty damp overcast car park asphalt, blank plate.", "Wide Front 3/4"),
            ("SC_014", "Tight macro close-up across slightly faded slate-blue compact rear door handle and wet panel reflection catching soft overcast clouds.", "Macro Door Detail"),
            ("SC_015", "Clean dead-side profile of faded charcoal-grey compact hatchback parked before wet green hedges and moody cloudy UK sky, zero logos.", "Wide Side Profile"),
        ],
        "ref_frames": [1, 5, 9, 13, 15, 17, 21, 23, 25, 29, 31, 33, 41, 53, 57],
    },
    {
        "channel_id": "CH_012", "slug": "iron_chronicle_3d", "name": "Iron Chronicle 3D",
        "ref_slug": "ref_04_videoplayback",
        "style_lock": (
            "crisp stylized semi-realistic 3D historical military documentary animation (Unreal Engine cinematic look), "
            "matte painted olive-drab and slate-grey WWII aircraft, ships and heavy tanks with weathered rivets, "
            "moody overcast slate-and-amber cloud valleys and sea spray (zero blown pure-white skies!), hardware-first "
            "framing with distant silhouetted crew only, zero blood, zero gore, zero markings"
        ),
        "neg": NEG_BASE + ", no close-up deformed face, no blood, no gore, no bullet wounds, no Nazi swastika, no real flags, no pure-white cloud blowout",
        "palette": "bomber olive #4a5240, overcast slate #334155, flak amber #d97706, high-altitude teal #1e3a5f",
        "char_sheet": "hardware_v53: four-engine olive metal bomber, twin-jet swept-wing interceptor, slate steel destroyer, heavy tank hull — zero emblems/markings.",
        # Exact 1:1 shot-beat match to @Yarnhub (B-17 vs Me-262!) 0:00–1:35!
        "scenes": [
            ("SC_001", "Wide high-altitude stylized 3D shot of vintage olive four-engine bomber formation flying steady above shaded slate-blue cloud sea with faint distant flak puff.", "Wide Aerial"),
            ("SC_002", "Dramatic low-angle 3D aerial hero shot of weathered four-engine olive metal bomber flying slightly upward across moody blue-grey cloud deck, zero markings.", "Medium Wide Low"),
            ("SC_003", "Clean side orthographic 3D silhouette profile of vintage four-engine olive bomber cruising right-to-left above dark muted cloud ridge, crisp rivets.", "Side Profile Wide"),
            ("SC_004", "Wide combat-free aerial formation shot showing distant olive bombers weaving slowly across soft slate-grey sky dotted with tiny muted grey flak puffs.", "Extreme Wide Aerial"),
            ("SC_005", "Medium aerial 3D shot of four-engine bomber with orange-amber flame and trailing thick black smoke erupting from outer left wing engine nacelle, zero gore.", "Medium Wide Action"),
            ("SC_006", "Dim moody stylized 3D interior of ribbed aluminum bomber fuselage looking past open waist-gunner window slot over snowy cloud horizon, zero face close-up.", "Interior Back View"),
            ("SC_007", "Over-the-shoulder stylized 3D interior view of leather-jacketed airman silhouetted beside twin ammo belt facing icy high-altitude clouds outside fuselage slot.", "Over-the-Shoulder"),
            ("SC_008", "Wide aerial 3D formation showing three distant olive bombers soaring past high slate clouds while two tiny interceptors bank gently right.", "Extreme Wide"),
            ("SC_009", "Clean side orthographic 3D profile of sleek vintage twin-jet swept-wing dark-slate interceptor aircraft gliding cleanly left above shaded clouds, zero emblems.", "Side Profile"),
            ("SC_010", "Crisp dark-slate studio 3D cutaway illustration of a single tarnished brass-and-steel 30mm cannon shell floating neatly centered, zero text or labels.", "Macro Center Orthographic"),
            ("SC_011", "Medium rear three-quarter 3D close-up of tall matte olive aircraft tailfin rising above overcast cloud deck with sister bombers silhouetted far behind.", "Medium Close-Up Tail"),
            ("SC_012", "Rear cockpit glass 3D view showing silhouetted pilot inside riveted aluminum canopy banks steeply over distant bomber contrails in cool slate sky.", "Rear 3/4 Medium"),
            ("SC_013", "Dramatic wide rear 3D chase shot looking straight behind sleek swept-wing interceptor banking right toward moody blue-grey cloud horizon.", "Wide Chase Rear"),
            ("SC_014", "Wide 3D aerial view looking along bomber horizontal wingtip stretching toward distant glowing muted orange smoke trail below overcast cloud bank.", "Wingtip POV"),
            ("SC_015", "Hero rear three-quarter 3D aerial formation of two four-engine olive bombers flying steady side-by-side over shaded blue-grey cloud canyon, spinning props.", "Medium Wide Rear 3/4"),
        ],
        "ref_frames": [1, 3, 5, 7, 9, 13, 15, 21, 29, 31, 33, 47, 49, 51, 55],
    },
]


def main() -> None:
    out_batches = Path(r"C:\Users\user\.gemini\antigravity\brain\e0ab8ee6-585e-426a-9ed6-9597919e5071\scratch\v53_flow_batches")
    out_batches.mkdir(parents=True, exist_ok=True)
    for c in TOP5:
        d = NICHES / c["slug"]
        d.mkdir(parents=True, exist_ok=True)
        objs = [make_scene_json(sid, c["style_lock"], c["neg"], c["palette"], cam, sc, mode="HERO-VID" if i % 3 == 0 else "STILL") for i, (sid, sc, cam) in enumerate(c["scenes"])]

        # Save upgraded v5.3 prompting engine (15 pure JSON blocks + Master Style-Lock + Character Sheet)
        md = (
            f"# {c['name'].upper()} — 03_PROMPTING_ENGINE (v5.3 · TRUE NICHE-MATCHED STYLE)\n"
            f"**Channel:** `{c['channel_id']}` (`{c['slug']}`) | **Ref Match:** `{c['ref_slug']}` | **15 Exact Starting Beats (`SC_001`–`SC_015`)**\n\n"
            f"## MASTER CHARACTER / ASSET SHEET LOCK\n- {c['char_sheet']}\n\n"
            f"## MASTER STYLE-LOCK (TRUE COMPETITOR-MATCHED UPGRADE — ZERO GENRE DRIFT!)\n```text\n{c['style_lock']}\n```\n\n"
            f"## NEGATIVE PROMPT LOCK\n```text\n{c['neg']}\n```\n\n"
            "## 15 EXACT STARTING JSON PROMPTS (`SC_001`–`SC_015`)\n\n"
            + "\n\n".join(f"### `{o['scene_meta']['scene_id']}`\n```json\n{json.dumps(o, indent=2, ensure_ascii=False)}\n```" for o in objs)
            + "\n"
        )
        (d / "03_prompting_engine_v53.md").write_text(md, encoding="utf-8")

        # Save clean compact exact JSON-derived prompt list for Flow testing!
        flow_lines = [f"[{o['scene_meta']['scene_id']}]\n{o['visual_prompt']} Palette: {o['visual_style']['color_palette']}. Camera: {o['camera']['framing']}. Negative constraints: {o['negative_prompt']}." for o in objs]
        (out_batches / f"{c['channel_id']}_{c['slug']}_15.txt").write_text("\n\n".join(flow_lines), encoding="utf-8")

        # Update EDIT_BLUEPRINT.json + CHANNEL_MASTER_SPEC.json style_lock
        eb_p = d / "EDIT_BLUEPRINT.json"
        if eb_p.exists():
            eb = json.loads(eb_p.read_text(encoding="utf-8"))
            eb["schema_version"] = "5.3"
            eb["updated_at"] = TODAY
            eb["master_flow_style_lock"] = c["style_lock"]
            eb_p.write_text(json.dumps(eb, indent=2, ensure_ascii=False), encoding="utf-8")
        sp_p = d / "CHANNEL_MASTER_SPEC.json"
        if sp_p.exists():
            sp = json.loads(sp_p.read_text(encoding="utf-8"))
            sp["schema_version"] = "5.3"
            sp["updated_at"] = TODAY
            sp["files"]["prompting_engine_v53"] = "03_prompting_engine_v53.md"
            sp["prompting_rules"]["master_flow_style_lock"] = c["style_lock"]
            sp["prompting_rules"]["char_sheet_lock"] = c["char_sheet"]
            sp_p.write_text(json.dumps(sp, indent=2, ensure_ascii=False), encoding="utf-8")

        # Save ref frame mapping for exact 2-row comparison sheets
        (out_batches / f"{c['channel_id']}_ref_map.json").write_text(json.dumps({
            "channel_id": c["channel_id"], "name": c["name"], "slug": c["slug"],
            "ref_slug": c["ref_slug"], "ref_frames": c["ref_frames"],
        }, indent=2), encoding="utf-8")
        print(f"BUILT v5.3 {c['channel_id']} ({c['slug']}): 15 exact niche-matched JSON prompts!")


if __name__ == "__main__":
    main()
