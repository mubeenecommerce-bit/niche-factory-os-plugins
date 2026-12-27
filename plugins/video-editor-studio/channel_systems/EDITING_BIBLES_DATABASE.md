# VIDEO EDITOR STUDIO — MASTER 20-CHANNEL EDITING DATABASE (`v9.0`)

## Niche A: Slow English Channels (10 Presets — Audio-In-Clips Trim + Polish + BGM)
Worker supplies **raw Google Flow video clips** (dialogue + visuals already baked into clips). Editor cleans AI glitches, tightens pacing to competitor benchmarks, adds subtle motion/transitions/captions, ducks `Music_Slow_English` underneath dialogue, and adds gentle comic/emotional SFX.

| Key | Channel | Pool | Clip Len | Default Edit Rhythm | Default BGM Mood |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `robert` | **Robert Family** | Family/Emotional | `10s` | Warm smooth cut + `0.30s` dissolve, steady subtle zoom | warm_acoustic |
| `jack` | **Jack Family** | Family/Emotional | `10s` | Crisp sitcom rhythm + `0.25s` wipe/fade | warm_acoustic |
| `carter` | **Carter Family** | Family/Emotional | `10s` | Heartfelt coastal pacing + `0.35s` smooth fade | warm_piano |
| `andrew` | **Andrew Family** | Family/Emotional | `10s` | Energetic sibling challenge + `0.25s` slideleft | light_quirky |
| `tony_baby` | **Tony Baby** | Baby/Toddler | `6s` | Fast kid mischief cut (`0.20s`), punch-in zoom on reactions | playful_quirky |
| `miller_baby` | **Miller Baby** | Baby/Toddler | `6s` | Snappy near-miss cadence (`0.20s`), clean pop SFX on reveals | playful_quirky |
| `miller_gvb` | **Miller Good vs Bad** | Baby/Toddler | `10s` | Crisp A/B contrast cuts (`0.25s`), ding vs soft thud cues | cheerful_story |
| `passion` | **Passion (Watson)** | Baby/Toddler | `10s` | Expressive reaction pacing (`0.25s`), soft warmth | light_playful |
| `anna` | **Anna (Chen)** | Baby/Toddler | `10s` | Clean porcelain-bright A1 rhythm (`0.25s`), gentle chime | calm_warm |
| `husky` | **Husky Police** | Baby/Toddler | `10s` | Upbeat rescue rhythm (`0.25s`), cheerful synth/chime cues | upbeat_adventure |

## Niche B: 10 Active `v9.0` Faceless Channels (`AST_003..AST_013` + `SKILL_07` Niche Bending + `34` Zero-Credit MG Templates)
Worker supplies **Visual Clips Folder + Voiceover Audio File**. Editor runs 15-clip contact-sheet QC, ID-Locks `SC_XXX`↔`NAR_XXX`, enforces `SKILL_07` `METHOD_1..4` `0:00–0:30` hook rhythm, applies `v9.0` FFmpeg white-dot polish + `motion_templates/` overlays (`right:56px nowrap`), consults `workspace/visual_dna_index.json` (`13` styles `AST_001..AST_013`), and masters `Music_Faceless` (`-20.0 dB` duck) to **`-14.0 LUFS / -1.0 dBTP`**.

| ID | Key | Channel | Visual DNA | Hook / Body ASL | Motion Graphics Suite | Default BGM Mood |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| `CH_001` | `the_opening` | **The Opening** (`@theopeningproject`) | **`AST_006`** | `3.4s / 4.2s` | Universal (`FLOATING_SCRIM_TEXT`, `HIGHLIGHTED_RESEARCH_PDF`, `TIME_STAMP_BADGE`, `MAP_ROUTE`) | `minimal_solo_piano_ambient` |
| `CH_002` | `born_in_lore` | **Born in Lore** (`@Borninlore`) | **`AST_004+005`** | `2.2s / 2.8s` | **6 Custom `BIL_*`** (`motion_templates/born_in_lore/`) | `quirky_plucked_chamber_groove` |
| `CH_003` | `forgotten_fleet` | **Forgotten Fleet** (`@ForgottenFleet1`) | **`AST_007`** | `3.0s / 4.2s` | Universal (`ARCHIVAL_POLAROID`, `MAP_ROUTE`, `TIME_STAMP_BADGE`, `SHOCK_STAMP`, `DARK_SLATE_DIAGRAM`) | `deep_naval_brass_drone` |
| `CH_004` | `beyond_the_blue` | **Beyond the Blue** (`@OfficialBeyondTheBlue`) | **`AST_008`** | `3.8s / 5.5s` | Universal (`DEPTH_BADGE_SAFE right:56 nowrap`, `DARK_SLATE_DIAGRAM`, `MAP_ROUTE`, `FLOATING_SCRIM_TEXT`) | `sub_bass_ocean_pulse` |
| `CH_005` | `fatally_curious` | **Fatally Curious** (`@FatallyCurious`) | **`AST_009`** | `2.8s / 3.6s` | Universal (`MAP_ROUTE`, `SHOCK_STAMP`, `TIME_STAMP_BADGE`, `HIGHLIGHTED_RESEARCH_PDF`) | `tense_percussive_pulse` |
| `CH_009` | `grim_history_2d` | **Grim History 2D** (`@grim_history_2d`) | **`AST_010`** | `2.4s / 3.0s` | Universal (`COMIC_BUBBLE`, `TIME_STAMP_BADGE`, `FLOATING_SCRIM_TEXT`, `ARCHIVAL_POLAROID`, `SHOCK_STAMP`) | `dry_pizzicato_harpsichord` |
| `CH_010` | `lost_motors_archive` | **Lost Motors Archive** (`@lost_motors_archive`) | **`AST_011`** | `3.0s / 3.8s` | **12 Custom `LMA_*`** (`motion_templates/lost_motors/`) | `nostalgic_uk_strings_guitar` |
| `CH_011` | `imaginary_survival_pov` | **Imaginary Survival POV** (`@imaginary_survival_pov`) | **`AST_012`** | `2.8s / 3.8s` | Universal (`MAP_ROUTE`, `TIME_STAMP_BADGE`, `DARK_SLATE_DIAGRAM`, `FLOATING_SCRIM_TEXT`, `SHOCK_STAMP`) | `sparse_acoustic_wind_cello` |
| `CH_012` | `iron_chronicle_3d` | **Iron Chronicle Military Doc** (`@iron_chronicle_3d`) | **`AST_003`** | `2.2s / 2.9s` | **6 Custom `IC_*`** (`motion_templates/iron_chronicle/`) | `modern_tactical_string_tension` |
| `CH_014` | `pov_science_explores` | **POV Science Explores** (`@pov_science_explores`) | **`AST_013`** | `2.2s / 2.8s` | Universal (`DARK_SLATE_DIAGRAM`, `FLOATING_SCRIM_TEXT`, `TIME_STAMP_BADGE`, `COMIC_BUBBLE`, `SHOCK_STAMP`) | `crisp_scientific_synth_beat` |
