# SLOW ENGLISH EDITING PRESETS (`slow_english_presets.md`)

## 1. Core Workflow (Clips Already Contain Spoken Dialogue)
- Keep original spoken English voice crisp and intelligible (`-14 to -16 LUFS`).
- Trim AI video generation artifacts (`0.15s–0.30s` head/tail morph stabilization when clip > 4s).
- Never silence or speed-distort dialogue words (`1.0x` clean speech).
- Optional Whisper subtitles: clean A1–A2 bottom-center readable captions when enabled.

## 2. Competitor Benchmarks Included
### Pool A — Baby / Toddler Mischief (Tony Baby, Miller Baby, Miller GvB, Passion, Anna, Husky)
- `https://www.youtube.com/@CADailyEnglish/videos` — High stakes, crisp cut-on-action, lively SFX accents
- `https://www.youtube.com/@DGSlowEnglish/videos` — `Uh-Oh -> Freeze -> Phew` micro-suspense hold
- `https://www.youtube.com/@PaperSlowEnglish/videos` — Playful reverse-psychology timing
- `https://www.youtube.com/@LetsTalkEnglish888/videos` — Hazard proximity contrast
- `https://www.youtube.com/@MiloStoryEnglish888/videos` — Visual cause-and-effect reactions
- `https://www.youtube.com/@GraceDailyEnglish/videos` — Mute-readable first 25 seconds

### Pool B — Family & Sibling Emotional (Robert, Jack, Carter, Andrew)
- `https://www.youtube.com/@GraceDailyEnglish/videos` — Warm sibling dynamics & soft emotional beats
- `https://www.youtube.com/@FamilyStoryEnglish/videos` — Expressive reaction holds
- `https://www.youtube.com/@SlowEnglishStoriesFamily/videos` — ECU clue holds + smooth transitions
- `https://www.youtube.com/@LearnWithParkerFamily/videos` — Steady A2 listening pace
- `https://www.youtube.com/@AJFamilyEnglish/videos` — School & family comedy pacing
- `https://www.youtube.com/@K4UTalk-and-Learn/videos` — Clear phrase breathing gaps
- `https://www.youtube.com/@AnaDailyEnglishYT/videos` — Sister-brother bonding warmth
- `https://www.youtube.com/@Elisha-v2g/videos` — Natural domestic rhythm

## 3. Audio Mix Standard
- Dialogue Track: normalized `-14 LUFS`, gentle high-pass `80Hz` to clean rumble.
- Background Music (`SLOW_ENGLISH_MUSIC_DIR`): sidechain-ducked `-19 dB` relative to speech (`-26 dB` baseline during dialogue, softly blooming up in silent gaps).
- Light SFX (`SFX_DIR`): Pop/Chime on props/answers (`-18 dB`), never startling or distorted.
