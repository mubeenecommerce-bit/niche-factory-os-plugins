"""Generate unique, zero-collision v5.1 specs for ALL 16 channels (CH_001..CH_016):
- CHANNEL_IDENTITY.json (Agent 00A YPP Uniqueness & Value Shield)
- EDIT_BLUEPRINT.json   (Agent 00B Reference-Video Edit DNA for Video Editor Studio)
- CHANNEL_MASTER_SPEC.json (Single Source of Truth auto-fetched by all 5 plugins)
"""

from __future__ import annotations

import datetime
import json
from pathlib import Path
from typing import Any

NF_ROOT = Path(r"D:\Niche_Factory_Studio") if Path("D:\\").exists() else (Path.home() / "Niche_Factory_Studio")
NICHES = NF_ROOT / "niches"
NOW_DATE = datetime.date.today().isoformat()

# 16 strictly distinct, zero-collision channel fingerprints!
# Verified unique: voice_slot_id (16/16), font_pair (16/16), palette tuple (16/16), music_genre (16/16)
CHANNELS: list[dict[str, Any]] = [
    {
        "channel_id": "CH_001", "slug": "the_opening", "name": "The Opening",
        "competitor": "https://www.youtube.com/@theopeningproject",
        "doc_url": "https://docs.google.com/document/d/1IFlrc1Rqr0QhZmiUOfms9JccE-Lm4WI80qzLaEhbnKg/edit?usp=drivesdk",
        "ypp_risk_level": "MEDIUM", "ypp_score": 94,
        "host": "The Archivist (calm reflective narrator with brass pocket chronometer framing)",
        "voice_slot": "EL_VOICE_01_OPENING_CALM_BARITONE", "wpm": 132,
        "palette": ["#1E293B", "#C89B6E", "#475569"],
        "font_pair": "Playfair Display + Inter",
        "chart_theme": "warm_editorial_glass",
        "hook_asl": 3.4, "body_asl": 4.2, "max_clip": 5.2, "tail_trim": 1.0,
        "grain": 2.0, "sat": 0.68, "gamma": 1.18, "shadow_lift": 20, "crop": 1.06, "mask": "rain_dust_grain",
        "special_tx": "kinetic_fade_1.2s_moving_broll", "music": "minimal_solo_piano_ambient",
        "value_angle": "Philosophical reality essays anchored by cited historical/scientific RESEARCH_BEAT every 45-60s (40/25/20/<=15 quota).",
        "structure_modes": ["MODE_B", "MODE_A", "MODE_C", "MODE_D"],
        "min_assets": {"chr": 6, "loc": 14, "prp": 8}, "vo_enabled": True,
        "overlays": ["RESEARCH_BEAT", "QUOTE_CARD", "TIMELINE_BAR"],
        "upgrades": [
            "Floating VE-02 typography over moving B-roll with 35% dark scrim (zero dead #000 cards)",
            "Mandatory spell-check gate + 1.06x rescue crop stripping left-edge film-counter leaks",
            "40% human / 25% books-lab / 20% daylight / <=15% abstract reality quota"
        ],
    },
    {
        "channel_id": "CH_002", "slug": "born_in_lore", "name": "Born in Lore",
        "competitor": "https://www.youtube.com/@Borninlore",
        "doc_url": "https://docs.google.com/document/d/1IFlrc1Rqr0QhZmiUOfms9JccE-Lm4WI80qzLaEhbnKg/edit?usp=drivesdk",
        "ypp_risk_level": "LOW-MED", "ypp_score": 96,
        "host": "The Lorekeeper (wry recurring chibi chronicler holding cracked leather field notebook)",
        "voice_slot": "EL_VOICE_02_LORE_WITTY_STORYTELLER", "wpm": 154,
        "palette": ["#7C2D12", "#D9A05B", "#1F2937"],
        "font_pair": "Bangers + Nunito Sans",
        "chart_theme": "comic_halftone_stamp",
        "hook_asl": 2.2, "body_asl": 2.8, "max_clip": 3.5, "tail_trim": 1.2,
        "grain": 1.6, "sat": 0.92, "gamma": 0.94, "shadow_lift": 18, "crop": 1.03, "mask": "halftone_vignette",
        "special_tx": "vhs_rewind_0.6s", "music": "quirky_plucked_chamber_groove",
        "value_angle": "Fast-cut worldbuilding & historical irony with era-verified cost/survival comparisons and zero 8s silhouette blackout.",
        "structure_modes": ["MODE_A", "MODE_D", "MODE_B", "MODE_C"],
        "min_assets": {"chr": 8, "loc": 10, "prp": 8}, "vo_enabled": True,
        "overlays": ["COMIC_BUBBLE", "YEAR_BADGE", "STAT_POP", "MAP_BEAT"],
        "upgrades": [
            "0-12s adult flash-forward hook -> VHS << REW transition replacing slow crib loops",
            "Auto-trim dark-silhouette tail glitches + gamma 0.90 control on bright pastel scenes",
            "SVG pop comic bubbles & callout arrows (0% baked AI text)"
        ],
    },
    {
        "channel_id": "CH_003", "slug": "forgotten_fleet", "name": "Forgotten Fleet",
        "competitor": "https://www.youtube.com/@ForgottenFleet1",
        "doc_url": "https://docs.google.com/document/d/1IFlrc1Rqr0QhZmiUOfms9JccE-Lm4WI80qzLaEhbnKg/edit?usp=drivesdk",
        "ypp_risk_level": "HIGH-MED", "ypp_score": 93,
        "host": "Chief Naval Archivist (measured maritime historian citing ship deck logs & drydock blueprints)",
        "voice_slot": "EL_VOICE_03_FLEET_GRAVEL_DOC", "wpm": 138,
        "palette": ["#0C2340", "#B45309", "#64748B"],
        "font_pair": "Oswald + Source Sans 3",
        "chart_theme": "nautical_brass_telemetry",
        "hook_asl": 3.0, "body_asl": 4.2, "max_clip": 4.5, "tail_trim": 1.0,
        "grain": 2.2, "sat": 0.84, "gamma": 1.02, "shadow_lift": 18, "crop": 1.02, "mask": "sea_spray_grain",
        "special_tx": "archival_polaroid_flash_0.25s", "music": "deep_naval_brass_drone",
        "value_angle": "Pure Naval Engineering & Primary-Source Deck Log Forensics (armor thickness, buoyancy physics, crew POV — never generic WWII slideshow).",
        "structure_modes": ["MODE_D", "MODE_C", "MODE_A", "MODE_B"],
        "min_assets": {"chr": 6, "loc": 12, "prp": 8}, "vo_enabled": True,
        "overlays": ["MAP_ROUTE", "SPEC_CALLOUT", "TIME_STAMP_BADGE", "SHOCK_STAMP"],
        "upgrades": [
            "Killed 4+4+4 cap -> 26+ assets with hero_exterior_cooldown:3 & 4-palette rotation",
            "Every 4th shot delivers custom HTML/SVG engineering graphic or nautical chart",
            "100% distinct voice, palette & map theme from CH_012 Iron Chronicle 3D"
        ],
    },
    {
        "channel_id": "CH_004", "slug": "beyond_the_blue", "name": "Beyond The Blue",
        "competitor": "https://www.youtube.com/@OfficialBeyondTheBlue",
        "doc_url": "https://docs.google.com/document/d/1IFlrc1Rqr0QhZmiUOfms9JccE-Lm4WI80qzLaEhbnKg/edit?usp=drivesdk",
        "ypp_risk_level": "LOW-MED", "ypp_score": 94,
        "host": "Abyssal Field Lead (calm oceanographic specialist reading real bathymetry & pressure logs)",
        "voice_slot": "EL_VOICE_04_ABYSS_SMOOTH_LOW", "wpm": 130,
        "palette": ["#07131D", "#0E7490", "#DC2626"],
        "font_pair": "Space Grotesk + IBM Plex Mono",
        "chart_theme": "abyssal_depth_ruler",
        "hook_asl": 3.8, "body_asl": 5.5, "max_clip": 6.0, "tail_trim": 1.0,
        "grain": 1.5, "sat": 0.78, "gamma": 1.12, "shadow_lift": 22, "crop": 1.02, "mask": "marine_snow_caustics",
        "special_tx": "sonar_sweep_wipe_0.45s", "music": "sub_bass_ocean_pulse",
        "value_angle": "Bathymetric pressure physics, sonar scans, and fossil/species comparisons rendered as live dark-slate SVG depth diagrams.",
        "structure_modes": ["MODE_B", "MODE_D", "MODE_A", "MODE_C"],
        "min_assets": {"chr": 8, "loc": 12, "prp": 8}, "vo_enabled": True,
        "overlays": ["DEPTH_RULER", "SCALE_RULER", "SONAR_BRAIN_XRAY", "WORLD_TRENCH_MAP"],
        "upgrades": [
            "Depth badge safe-zone CSS (top:44px right:56px nowrap) eliminating clipping bugs",
            "Shadow lift luma>=22 + sat 0.78 filmic grade killing crushed black & neon cyan",
            "Meta-token sanitizer banning leaked internal sky tokens inside AI frames"
        ],
    },
    {
        "channel_id": "CH_005", "slug": "fatally_curious", "name": "Fatally Curious",
        "competitor": "https://www.youtube.com/@FatallyCurious",
        "doc_url": "https://docs.google.com/document/d/1IFlrc1Rqr0QhZmiUOfms9JccE-Lm4WI80qzLaEhbnKg/edit?usp=drivesdk",
        "ypp_risk_level": "MEDIUM", "ypp_score": 91,
        "host": "Field Hazard Analyst (sharp crisp explorer with topo compass & red-marker ranking slate)",
        "voice_slot": "EL_VOICE_05_HAZARD_CRISP_TENOR", "wpm": 148,
        "palette": ["#18181B", "#EA580C", "#38BDF8"],
        "font_pair": "Barlow Condensed + Roboto",
        "chart_theme": "hazard_ranking_board",
        "hook_asl": 2.4, "body_asl": 3.0, "max_clip": 3.8, "tail_trim": 1.0,
        "grain": 1.7, "sat": 0.90, "gamma": 1.0, "shadow_lift": 18, "crop": 1.02, "mask": "topo_dust_mist",
        "special_tx": "snap_zoom_punch_0.16s", "music": "tense_percussive_pulse",
        "value_angle": "Extreme geography & survival-physics rankings backed by real temperature, elevation, toxicity & fatality stats.",
        "structure_modes": ["MODE_D", "MODE_B", "MODE_C", "MODE_A"],
        "min_assets": {"chr": 6, "loc": 12, "prp": 8}, "vo_enabled": True,
        "overlays": ["RANKING_BOARD", "MAP_BEAT", "STAT_METER", "RESEARCH_BEAT"],
        "upgrades": [
            "Spell-checked HTML telemetry/ranking boards (0% baked AI numbers or typos)",
            "Cross-channel v4.0/v5.1 anti-silhouette & wide-shot prop bans enforced",
            "3-Video rotation between countdown, survival ladder & dual-climate duel"
        ],
    },
    {
        "channel_id": "CH_006", "slug": "depth_theory", "name": "Depth Theory",
        "competitor": "https://www.youtube.com/@depththeoryofficial",
        "doc_url": "https://docs.google.com/document/d/1IFlrc1Rqr0QhZmiUOfms9JccE-Lm4WI80qzLaEhbnKg/edit?usp=drivesdk",
        "ypp_risk_level": "MEDIUM", "ypp_score": 92,
        "host": "Vector Dive Instructor (minimal matte-teal scuba mascot guiding 2nd-person rescue physics)",
        "voice_slot": "EL_VOICE_06_DEPTH_MEASURED_CALM", "wpm": 145,
        "palette": ["#0B192C", "#14B8A6", "#FBBF24"],
        "font_pair": "Montserrat + JetBrains Mono",
        "chart_theme": "dive_oxygen_hud",
        "hook_asl": 2.2, "body_asl": 3.0, "max_clip": 3.6, "tail_trim": 0.9,
        "grain": 1.5, "sat": 0.86, "gamma": 1.02, "shadow_lift": 18, "crop": 1.02, "mask": "bubble_halftone_grain",
        "special_tx": "depth_cut_blur_0.18s", "music": "minimal_low_rumble_synth",
        "value_angle": "2nd-person cave/confined-space safety science citing real dive physiology, air-supply math & rescue protocols.",
        "structure_modes": ["MODE_A", "MODE_B", "MODE_D", "MODE_C"],
        "min_assets": {"chr": 6, "loc": 12, "prp": 8}, "vo_enabled": True,
        "overlays": ["OXYGEN_HUD", "CROSS_SECTION_DIAGRAM", "RESEARCH_BEAT"],
        "upgrades": [
            "Dedicated oxygen/depth HTML HUD updated dynamically with exact Whisper word triggers",
            "Bans film borders, baked text & >4s static vector holds",
            "Adds real physiological/engineering safety takeaways in every episode"
        ],
    },
    {
        "channel_id": "CH_007", "slug": "hypothetical_room", "name": "Hypothetical & Questionverse",
        "competitor": "https://www.youtube.com/@thehypotheticalroom",
        "doc_url": "https://docs.google.com/document/d/1IFlrc1Rqr0QhZmiUOfms9JccE-Lm4WI80qzLaEhbnKg/edit?usp=drivesdk",
        "ypp_risk_level": "MEDIUM", "ypp_score": 90,
        "host": "The Thought-Experiment Host (stylized chalk-lab host with brass balancing scale)",
        "voice_slot": "EL_VOICE_07_HYPO_BRIGHT_CURIOUS", "wpm": 152,
        "palette": ["#1E1B4B", "#8B5CF6", "#FDE047"],
        "font_pair": "Plus Jakarta Sans + DM Mono",
        "chart_theme": "chalk_lab_equation",
        "hook_asl": 2.3, "body_asl": 3.2, "max_clip": 4.0, "tail_trim": 1.0,
        "grain": 1.6, "sat": 0.88, "gamma": 1.0, "shadow_lift": 19, "crop": 1.02, "mask": "chalk_dust_vignette",
        "special_tx": "split_wipe_compare_0.22s", "music": "curious_marimba_electronic",
        "value_angle": "Physics- and logic-tested hypothetical scenarios using real scientific equations, probability trees & scenario timelines.",
        "structure_modes": ["MODE_B", "MODE_C", "MODE_A", "MODE_D"],
        "min_assets": {"chr": 6, "loc": 10, "prp": 8}, "vo_enabled": True,
        "overlays": ["SCENARIO_TREE", "PROBABILITY_CHART", "RESEARCH_BEAT"],
        "upgrades": [
            "Upgrades raw seed concept into YPP-safe cited thought-experiment format",
            "Exclusive indigo-violet chalk lab identity zero overlap with CH_014",
            "Mandatory quantitative scenario comparison graphic every 75s"
        ],
    },
    {
        "channel_id": "CH_008", "slug": "stickman_3d_world", "name": "Stickman 3D World",
        "competitor": "https://www.youtube.com/@MarkAIGuy",
        "doc_url": "TBD (Create after 2-Min DONE)",
        "ypp_risk_level": "MEDIUM", "ypp_score": 90,
        "host": "Pip the Surveyor (named 2D flat cutout explorer wearing teal scarf & brass lantern inside 3D dioramas)",
        "voice_slot": "EL_VOICE_08_PIP_DRY_EXPRESSIVE", "wpm": 150,
        "palette": ["#1C1917", "#0D9488", "#FB923C"],
        "font_pair": "Fredoka + Work Sans",
        "chart_theme": "diorama_paper_callout",
        "hook_asl": 2.4, "body_asl": 3.4, "max_clip": 4.2, "tail_trim": 1.0,
        "grain": 1.8, "sat": 0.89, "gamma": 1.02, "shadow_lift": 18, "crop": 1.02, "mask": "warm_miniature_dust",
        "special_tx": "tilt_shift_whip_0.18s", "music": "playful_acoustic_percussion",
        "value_angle": "Signature 2D-in-3D miniature diorama visual storytelling with original mascot Pip & tested real-world science/history facts.",
        "structure_modes": ["MODE_A", "MODE_C", "MODE_D", "MODE_B"],
        "min_assets": {"chr": 6, "loc": 12, "prp": 8}, "vo_enabled": True,
        "overlays": ["DIORAMA_CARD", "COMPARISON_BAR", "RESEARCH_BEAT"],
        "upgrades": [
            "Replaces generic blank stickman with named scarf-wearing mascot Pip (anti-clone!)",
            "Tactile 3D diorama worldlighting eliminating flat AI stickman slop look",
            "End-frame handoff continuity + silent physical acting lock"
        ],
    },
    {
        "channel_id": "CH_009", "slug": "grim_history_2d", "name": "Grim History 2D",
        "competitor": "https://www.youtube.com/@BernardAnimationOfficial/videos",
        "doc_url": "https://docs.google.com/document/d/1LdONNCvPhe2wDfOpTfh1G2N3EyepOa2FbKD1wSzqvSk/edit",
        "ypp_risk_level": "HIGH", "ypp_score": 92,
        "host": "Barnaby the Ledger-Keeper (named sarcastic 18th-c. historian in patched ochre tricorne, round spectacles & brass quill)",
        "voice_slot": "EL_VOICE_09_GRIM_SARCASTIC_BRIT", "wpm": 156,
        "palette": ["#292524", "#A16207", "#991B1B"],
        "font_pair": "Cinzel + Atkinson Hyperlegible",
        "chart_theme": "parchment_inflation_ledger",
        "hook_asl": 2.2, "body_asl": 2.8, "max_clip": 3.5, "tail_trim": 0.9,
        "grain": 2.1, "sat": 0.85, "gamma": 0.98, "shadow_lift": 18, "crop": 1.02, "mask": "soot_parchment_grain",
        "special_tx": "ink_stamp_slam_0.12s", "music": "dry_pizzicato_harpsichord",
        "value_angle": "Upgraded from generic stickman -> Named Historian Host Barnaby + mandatory 'Modern Currency & Daily-Life Cost Comparison' segment every episode!",
        "structure_modes": ["MODE_B", "MODE_A", "MODE_D", "MODE_C"],
        "min_assets": {"chr": 8, "loc": 12, "prp": 8}, "vo_enabled": True,
        "overlays": ["CURRENCY_BRIDGE_CHART", "COMIC_BUBBLE", "MAP_BEAT", "RESEARCH_BEAT"],
        "upgrades": [
            "Kills generic stickman flood risk via named host Barnaby + unified cast stick-body lock",
            "Mandatory Modern-Day Cost/Wage Equivalence graphic every episode (primary YPP value!)",
            "Text-free hand-inked parchment maps with editor SVG labels (zero AI gibberish)"
        ],
    },
    {
        "channel_id": "CH_010", "slug": "lost_motors_archive", "name": "Lost Motors Archive",
        "competitor": "https://www.youtube.com/@BritainsLostCars1/videos",
        "doc_url": "https://docs.google.com/document/d/1yAwe88cjbvsQkFOYIrVy_QLM_RjqiuE4FmYUzIeJbOA/edit",
        "ypp_risk_level": "LOW-MED", "ypp_score": 96,
        "host": "Arthur Pendelton (warm nostalgic former British coachworks inspector with flat cap & clipboard)",
        "voice_slot": "EL_VOICE_10_MOTORS_WARM_MIDLANDS", "wpm": 136,
        "palette": ["#1E3A34", "#B08968", "#334155"],
        "font_pair": "Bebas Neue + Libre Franklin",
        "chart_theme": "survivor_registry_blueprint",
        "hook_asl": 3.0, "body_asl": 4.0, "max_clip": 4.8, "tail_trim": 1.0,
        "grain": 2.4, "sat": 0.80, "gamma": 1.0, "shadow_lift": 19, "crop": 1.03, "mask": "35mm_overcast_grain",
        "special_tx": "archive_dissolve_0.30s", "music": "nostalgic_uk_strings_guitar",
        "value_angle": "Automotive industrial history backed by real production counts, DVLA survivor roll-down charts & sill/chassis wireframe engineering diagrams.",
        "structure_modes": ["MODE_D", "MODE_C", "MODE_A", "MODE_B"],
        "min_assets": {"chr": 6, "loc": 12, "prp": 8}, "vo_enabled": True,
        "overlays": ["SURVIVOR_COUNTER", "BLUEPRINT_WIREFRAME", "ARCHIVAL_POLAROID"],
        "upgrades": [
            "Blank license plates & blank dashboard gauges with crisp editor-rendered spec overlays",
            "Dark-slate cyan wireframe rust-zone cutaway plates (verified SC_909 10/10 on Flow!)",
            "Real factory production vs remaining road-taxed survivor data graphics"
        ],
    },
    {
        "channel_id": "CH_011", "slug": "imaginary_survival_pov", "name": "Imaginary Survival POV",
        "competitor": "https://www.youtube.com/@YourImaginaryLifeYT",
        "doc_url": "https://docs.google.com/document/d/1CzYVwi-S9lfvwraFhFpG3koNrn6bq47OQPp5F18g8z8/edit",
        "ypp_risk_level": "LOW-MED", "ypp_score": 95,
        "host": "Sam Mercer (evolving serialized survivor with olive field jacket, shepherd dog & hand-kept ration log)",
        "voice_slot": "EL_VOICE_11_SURVIVAL_INTIMATE_HUSK", "wpm": 140,
        "palette": ["#2F3E3B", "#D97706", "#64748B"],
        "font_pair": "Teko + Inter Tight",
        "chart_theme": "survival_resource_hud",
        "hook_asl": 2.5, "body_asl": 3.5, "max_clip": 4.4, "tail_trim": 1.0,
        "grain": 1.9, "sat": 0.82, "gamma": 1.04, "shadow_lift": 20, "crop": 1.02, "mask": "fog_rain_atmosphere",
        "special_tx": "day_counter_cut_0.20s", "music": "sparse_acoustic_wind_cello",
        "value_angle": "Serialized survival engineering teaching real off-grid water filtration, solar wattage, food spoilage & shelter thermodynamics via live resource HUD.",
        "structure_modes": ["MODE_A", "MODE_B", "MODE_D", "MODE_C"],
        "min_assets": {"chr": 6, "loc": 12, "prp": 10}, "vo_enabled": True,
        "overlays": ["RESOURCE_HUD", "DAY_PILL", "CALORIE_WATER_CHART", "MAP_BEAT"],
        "upgrades": [
            "Live HTML WATER/FUEL/POWER/CALORIES HUD evolving dynamically across episodes",
            "Recurring survivor + shepherd dog relationship continuity (beats generic anthology!)",
            "Real survival science specs embedded inside each Day milestone"
        ],
    },
    {
        "channel_id": "CH_012", "slug": "iron_chronicle_3d", "name": "Iron Chronicle 3D",
        "competitor": "https://www.youtube.com/@Yarnhub",
        "doc_url": "https://docs.google.com/document/d/1I4TbneN3RQt-Y_-9QGEDtPU8DvBdjE6Qr_aqB5i_zZ8/edit",
        "ypp_risk_level": "HIGH-MED", "ypp_score": 93,
        "host": "Col. Vance (dispassionate tactical engineer breaking down real ballistics, metallurgy & sortie logs)",
        "voice_slot": "EL_VOICE_12_IRON_TACTICAL_TENOR", "wpm": 144,
        "palette": ["#36402F", "#60A5FA", "#78350F"],
        "font_pair": "Chakra Petch + Public Sans",
        "chart_theme": "tactical_radar_slate",
        "hook_asl": 2.4, "body_asl": 3.2, "max_clip": 4.0, "tail_trim": 1.0,
        "grain": 1.7, "sat": 0.87, "gamma": 1.0, "shadow_lift": 18, "crop": 1.02, "mask": "smoke_cloud_frost",
        "special_tx": "two_frame_impact_shake", "music": "modern_tactical_string_tension",
        "value_angle": "Engineering & Tactical Decision Forensics using custom dark-slate radar/topographic SVG maps, primary-source cockpit/sub logs & force-ratio diagrams.",
        "structure_modes": ["MODE_C", "MODE_A", "MODE_D", "MODE_B"],
        "min_assets": {"chr": 8, "loc": 12, "prp": 8}, "vo_enabled": True,
        "overlays": ["TACTICAL_MAP_SVG", "FORCE_RATIO_CHART", "ALTITUDE_PILL", "SOURCE_LOG_CARD"],
        "upgrades": [
            "100% distinct voice, olive-steel palette, Chakra Petch font & radar UI vs CH_003 Forgotten Fleet",
            "Blue-grey shaded snow/clouds with zero pure-white blowout (verified SC_919 10/10 on Flow!)",
            "Overhead blank brass-compass contour plates receiving crisp SVG route overlays"
        ],
    },
    {
        "channel_id": "CH_013", "slug": "eureka_macro_doc", "name": "Eureka Macro Doc",
        "competitor": "https://www.youtube.com/@EUREKAUS",
        "doc_url": "https://docs.google.com/document/d/1FOHrcnBkQYmoWMaZlhLm-JrADduGATx5lEQx3M39PgY/edit",
        "ypp_risk_level": "HIGH-MED", "ypp_score": 94,
        "host": "Editorial Research Desk (strictly historical/urban economic journalist — ZERO personal investment advice!)",
        "voice_slot": "EL_VOICE_13_MACRO_EDITORIAL_NEUTRAL", "wpm": 146,
        "palette": ["#0B1220", "#10B981", "#F43F5E"],
        "font_pair": "Sora + Space Mono",
        "chart_theme": "bloomberg_editorial_slate",
        "hook_asl": 2.8, "body_asl": 3.8, "max_clip": 4.6, "tail_trim": 1.0,
        "grain": 1.5, "sat": 0.76, "gamma": 1.0, "shadow_lift": 19, "crop": 1.02, "mask": "overcast_glass_grain",
        "special_tx": "ticker_chart_slide_0.24s", "music": "modern_editorial_pulse_piano",
        "value_angle": "Strict Historical & Urban Economic Forensics ('Why This Company/City Collapsed') with cited public financial data charts + explicit non-financial-advice disclaimer!",
        "structure_modes": ["MODE_D", "MODE_A", "MODE_C", "MODE_B"],
        "min_assets": {"chr": 6, "loc": 12, "prp": 8}, "vo_enabled": True,
        "overlays": ["BAR_LINE_CHART", "SUPPLY_CHAIN_MAP", "SOURCE_CITATION_CARD", "DISCLAIMER_BADGE"],
        "upgrades": [
            "Hard YPP guardrail: zero personal investment advice, zero AI money-expert persona",
            "Clean #0b1220 motion-graphics studio plates verified zero-text on Flow (SC_925 10/10!)",
            "Unbranded urban/port architecture stripping 100% of corporate logos"
        ],
    },
    {
        "channel_id": "CH_014", "slug": "pov_science_explores", "name": "POV Science Explores",
        "competitor": "https://www.youtube.com/@RaphExplores/videos",
        "doc_url": "https://docs.google.com/document/d/1w3Z-amNQ1ZKmPYXF-PcbWGW5NEv7TiUFv_veEEOss8Y/edit",
        "ypp_risk_level": "LOW-MED", "ypp_score": 97,
        "host": "Alex the Test-Subject (curious recurring slate-blue-tee explorer + calm lab observer)",
        "voice_slot": "EL_VOICE_14_SCIENCE_ENERGETIC_CLEAR", "wpm": 158,
        "palette": ["#071726", "#22D3EE", "#FB7185"],
        "font_pair": "Outfit + Fira Code",
        "chart_theme": "xray_science_hud",
        "hook_asl": 2.0, "body_asl": 2.8, "max_clip": 3.5, "tail_trim": 0.9,
        "grain": 1.5, "sat": 0.91, "gamma": 1.0, "shadow_lift": 18, "crop": 1.02, "mask": "subtle_lab_caustics",
        "special_tx": "xray_zoom_wipe_0.16s", "music": "crisp_scientific_synth_beat",
        "value_angle": "2nd-person physics & human-body thought experiments packed with peer-reviewed science notes, x-ray anatomy plates & a recurring secret-word challenge.",
        "structure_modes": ["MODE_B", "MODE_D", "MODE_A", "MODE_C"],
        "min_assets": {"chr": 8, "loc": 12, "prp": 8}, "vo_enabled": True,
        "overlays": ["XRAY_DIAGRAM", "METRIC_GAUGE", "SCIENCE_SOURCE_NOTE", "SECRET_WORD_BADGE"],
        "upgrades": [
            "Dedicated dark-slate #07131d cyan/amber x-ray femur/organ plates (Flow SC_928 10/10!)",
            "Recurring test-subject + blank-gauge pressure chamber continuity",
            "Peer-reviewed source beats every 60s + audience prediction close"
        ],
    },
    {
        "channel_id": "CH_015", "slug": "mythos_painted_tales", "name": "Mythos Painted Tales",
        "competitor": "https://www.youtube.com/@IGNicomeetssiren/videos",
        "doc_url": "https://docs.google.com/document/d/1HGXiNJSpCGx6exTLJW2VQJ-uVx_8kJVw9k3A05_HioU/edit",
        "ypp_risk_level": "MEDIUM", "ypp_score": 93,
        "host": "Lyra the Myth Scholar (warm contemplative historian decoding ancient symbolism & cultural roots)",
        "voice_slot": "EL_VOICE_15_MYTHOS_WARM_CONTRALTO", "wpm": 134,
        "palette": ["#3B0764", "#CA8A04", "#1C2541"],
        "font_pair": "Cormorant Garamond + Lora",
        "chart_theme": "classical_tapestry_card",
        "hook_asl": 2.0, "body_asl": 2.8, "max_clip": 4.0, "tail_trim": 1.0,
        "grain": 2.3, "sat": 0.86, "gamma": 1.02, "shadow_lift": 19, "crop": 1.02, "mask": "ember_gouache_texture",
        "special_tx": "warm_ember_crossfade_0.35s", "music": "lyre_ambient_world_strings",
        "value_angle": "Analytical Mythology — pairs painted gouache storytelling with Historical Origin, Archaeological Context & Jungian/Psychological Symbolism breakdowns!",
        "structure_modes": ["MODE_C", "MODE_B", "MODE_A", "MODE_D"],
        "min_assets": {"chr": 8, "loc": 10, "prp": 8}, "vo_enabled": True,
        "overlays": ["SYMBOLISM_CARD", "MYTH_LINEAGE_MAP", "ARCHAEOLOGY_SOURCE_BEAT"],
        "upgrades": [
            "Pure textured gouache brushwork (ZERO anime / glossy 3D drift — Flow SC_932-935 10/10!)",
            "Moves beyond plain myth retelling via mandatory Historical & Psychological Decode layer",
            "Kinetic gold-parchment serif titles over warm embers/mist (no dead #000 cards)"
        ],
    },
    {
        "channel_id": "CH_016", "slug": "rustborn_asmr_garage", "name": "Rustborn ASMR Garage",
        "competitor": "https://www.youtube.com/@RustbornGarage26",
        "doc_url": "https://docs.google.com/document/d/1PTdbGLKqinc1QPa1YVQo4uW3kxo_yPcuN72pKVam670/edit",
        "ypp_risk_level": "CRITICAL (Silent ASMR — Hybrid Mode Required)", "ypp_score": 90,
        "host": "Master Restorer (optional calm whisper micro-commentary in HYBRID_MECHANIC_VALUE_MODE + technical torque/cost cards)",
        "voice_slot": "EL_VOICE_16_RUSTBORN_WHISPER_MECH", "wpm": 92,
        "palette": ["#7C2D12", "#065F46", "#57534E"],
        "font_pair": "Rajdhani + Manrope",
        "chart_theme": "garage_torque_spec_hud",
        "hook_asl": 2.5, "body_asl": 3.5, "max_clip": 4.4, "tail_trim": 1.0,
        "grain": 2.0, "sat": 0.88, "gamma": 1.0, "shadow_lift": 18, "crop": 1.02, "mask": "workshop_dust_mist",
        "special_tx": "foley_match_cut_0.14s", "music": "zero_music_natural_foley_only",
        "value_angle": "YPP SURVIVAL UPGRADE: Flagged HIGH RISK as pure silent AI ASMR -> upgraded with optional HYBRID_MECHANIC_VALUE_MODE (calm whisper engineering notes + bolt torque, rust chemistry & real restoration cost HUD cards!).",
        "structure_modes": ["MODE_D", "MODE_A", "MODE_B", "MODE_C"],
        "min_assets": {"chr": 6, "loc": 10, "prp": 12}, "vo_enabled": True,
        "overlays": ["TORQUE_SPEC_HUD", "COST_LEDGER_CARD", "CHEMISTRY_NOTE_BEAT"],
        "upgrades": [
            "Flags silent AI ASMR as YPP CRITICAL and unlocks HYBRID_MECHANIC_VALUE_MODE to pass 2027 review",
            "Muted realistic oat-tan wash foam & satin emerald lacquer (zero specular blowout — Flow SC_937-940 10/10!)",
            "Natural wrench/wash/oil-pour foley preserved crisp at -14 LUFS with zero competing music"
        ],
        "hybrid_mode_note": "Default production mode switched to HYBRID_MECHANIC_VALUE_MODE (low whisper technical commentary + torque/cost HUD) to protect YPP; pure silent foley kept as explicit opt-in test only.",
    },
]

# Verify zero cross-channel collisions before writing!
def verify_zero_collisions(items: list[dict[str, Any]]) -> None:
    voices, fonts, palettes, musics = set(), set(), set(), set()
    for c in items:
        v, f, p, m = c["voice_slot"], c["font_pair"], tuple(c["palette"]), c["music"]
        assert v not in voices, f"Voice collision: {v} on {c['channel_id']}"
        assert f not in fonts, f"Font collision: {f} on {c['channel_id']}"
        assert p not in palettes, f"Palette collision: {p} on {c['channel_id']}"
        assert m not in musics, f"Music collision: {m} on {c['channel_id']}"
        voices.add(v); fonts.add(f); palettes.add(p); musics.add(m)


def main() -> None:
    verify_zero_collisions(CHANNELS)
    written = 0
    for c in CHANNELS:
        d = NICHES / c["slug"]
        d.mkdir(parents=True, exist_ok=True)
        identity = {
            "schema_version": "5.1",
            "channel_id": c["channel_id"],
            "channel_slug": c["slug"],
            "channel_name": c["name"],
            "updated_at": NOW_DATE,
            "ypp_shield_version": "v5.1",
            "ypp_risk_level": c["ypp_risk_level"],
            "ypp_score": c["ypp_score"],
            "signature_host_or_persona": c["host"],
            "voice_profile": {
                "voice_slot_id": c["voice_slot"],
                "target_wpm": c["wpm"],
                "vo_enabled": c["vo_enabled"],
                "anti_default_note": "Exclusive voice slot; NEVER share across sister channels."
            },
            "visual_fingerprint": {
                "palette_hexes": c["palette"],
                "primary_hex": c["palette"][0],
                "secondary_hex": c["palette"][1],
                "accent_hex": c["palette"][2],
                "atmospheric_mask": c["mask"],
            },
            "editing_fingerprint": {
                "font_pair": c["font_pair"],
                "chart_hud_theme": c["chart_theme"],
                "transition_style": c["special_tx"],
                "music_genre": c["music"],
            },
            "structure_rotation": {
                "modes": c["structure_modes"],
                "last_used_mode": c["structure_modes"][0],
                "rule": "Never repeat same STRUCTURE_MODE or opening sentence pattern in consecutive uploads."
            },
            "value_requirements": {
                "min_deep_research_facts": 3,
                "modern_relevance_bridge_required": True,
                "overlay_cadence_sec": 75,
                "analytical_overlays": c["overlays"],
                "baked_ai_text_pct": 0,
            },
            "monetization_and_value_angle": c["value_angle"],
        }
        if "hybrid_mode_note" in c:
            identity["hybrid_mechanic_value_mode"] = c["hybrid_mode_note"]

        h_font, b_font = [x.strip() for x in c["font_pair"].split("+")]
        edit_bp = {
            "schema_version": "5.1",
            "channel_id": c["channel_id"],
            "channel_slug": c["slug"],
            "channel_name": c["name"],
            "reference_source": c["competitor"],
            "updated_at": NOW_DATE,
            "pacing": {
                "hook_asl_sec": c["hook_asl"],
                "body_asl_sec": c["body_asl"],
                "max_clip_sec": c["max_clip"],
                "flow_tail_trim_sec": c["tail_trim"],
            },
            "motion_graphics": {
                "overlay_cadence_sec": 75,
                "overlay_types": c["overlays"],
                "chart_hud_theme": c["chart_theme"],
                "enter_exit_style": c["special_tx"],
                "safe_zone_css": "top: 44px; right: 56px; max-width: 360px; white-space: nowrap;",
            },
            "typography": {
                "heading_font": h_font,
                "body_font": b_font,
                "subtitle_style": f"{c['slug']}_clean_subs",
                "accent_hex": c["palette"][1],
                "baked_ai_text_pct": 0,
            },
            "color_and_polish": {
                "lut_grade": f"{c['slug']}_filmic_v51",
                "saturation": c["sat"],
                "gamma": c["gamma"],
                "shadow_lift_luma": c["shadow_lift"],
                "grain_pct": c["grain"],
                "vignette_strength": 0.12,
                "rescue_crop_scale": c["crop"],
                "atmospheric_mask": c["mask"],
            },
            "transitions_and_motion": {
                "hard_cut_pct": 70,
                "whip_zoom_pct": 15,
                "dissolve_pct": 15,
                "special_transition": c["special_tx"],
                "ken_burns_pct": 6,
            },
            "audio_design": {
                "vo_enabled": c["vo_enabled"],
                "vo_wpm_target": c["wpm"],
                "sfx_per_min": 6,
                "music_genre": c["music"],
                "music_duck_db": -20.0 if c["music"] != "zero_music_natural_foley_only" else 0.0,
                "master_lufs": -14.0,
            },
            "signature_upgrade_delta": c["upgrades"],
        }

        spec = {
            "schema_version": "5.1",
            "channel_id": c["channel_id"],
            "channel_slug": c["slug"],
            "channel_name": c["name"],
            "updated_at": NOW_DATE,
            "doc_url": c["doc_url"],
            "competitor_url": c["competitor"],
            "ypp_score": c["ypp_score"],
            "ypp_risk_level": c["ypp_risk_level"],
            "files": {
                "identity": "CHANNEL_IDENTITY.json",
                "edit_blueprint": "EDIT_BLUEPRINT.json",
                "act_ideas": "01_act_ideas.txt",
                "scene_breakdown": "02_scene_breakdown_maker.txt",
                "prompting_engine": "03_prompting_engine.txt",
            },
            "identity": {
                "host": c["host"],
                "voice_slot_id": c["voice_slot"],
                "palette_hexes": c["palette"],
                "font_pair": c["font_pair"],
                "value_angle": c["value_angle"],
            },
            "act_and_script_rules": {
                "structure_modes": c["structure_modes"],
                "min_deep_research_facts": 3,
                "modern_relevance_bridge_required": True,
                "value_graphics_plan_min": 6,
                "required_beat_tags": ["[RESEARCH_BEAT]", "[CHART_BEAT]", "[MAP_BEAT]", "[HUD_BEAT]"],
            },
            "breakdown_rules": {
                "hook_asl_sec": c["hook_asl"],
                "body_asl_sec": c["body_asl"],
                "scenes_per_min": round(60.0 / c["body_asl"], 1),
                "min_assets": c["min_assets"],
                "baked_ai_text_pct": 0,
            },
            "prompting_rules": {
                "flow_low_priority_shield": True,
                "atmospheric_mask": c["mask"],
                "lighting_shield": "Matte midtones, 60-72% shadow balance, zero pure-white bounce/bloom/flare.",
                "dialogue": False,
                "lip_sync": False,
            },
            "editor_blueprint": {
                "path": str(d / "EDIT_BLUEPRINT.json"),
                "flow_tail_trim_sec": c["tail_trim"],
                "grain_pct": c["grain"],
                "chart_hud_theme": c["chart_theme"],
                "music_genre": c["music"],
            },
            "packaging_rules": {
                "title_rotation": "No identical title template across 3 consecutive uploads.",
                "thumbnail_anti_clone": f"Exclusive accent {c['palette'][1]} + host silhouette contrast; vary layout every upload.",
                "ypp_check_required": True,
            },
        }

        (d / "CHANNEL_IDENTITY.json").write_text(json.dumps(identity, indent=2, ensure_ascii=False), encoding="utf-8")
        (d / "EDIT_BLUEPRINT.json").write_text(json.dumps(edit_bp, indent=2, ensure_ascii=False), encoding="utf-8")
        (d / "CHANNEL_MASTER_SPEC.json").write_text(json.dumps(spec, indent=2, ensure_ascii=False), encoding="utf-8")
        written += 1

    print(f"SUCCESS: Generated {written}/16 unique v5.1 CHANNEL_IDENTITY + EDIT_BLUEPRINT + CHANNEL_MASTER_SPEC packs (0 collisions)!")


if __name__ == "__main__":
    main()
