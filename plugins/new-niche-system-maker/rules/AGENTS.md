# New Niche System Maker — Lightweight Rules (Pointer-Only)

> Load **ONLY 1** specialist agent file per phase (`agents/agent_01_*` | `agent_02_*` | `agent_03_*`) to keep context sharp during 40-scene batches.

1. **Language:** Chat in **Roman Urdu**; write `.txt` systems, JSON prompts, and DB entries in **Technical English**.
2. **Engine:** Sequential in-chat only. **Zero `/swarm` · Zero external APIs.**
3. **2-Min Flow Gate (HARD STOP):** Never write final 3 `.txt` files until 20–40 Flow frames pass side-by-side check + user says **`DONE` / `VERIFIED`**. Always resume from `test_2min/progress.json` if interrupted.
4. **Flow Account Safety:** Use the persistent signed-in Flow session (`browser` subagent). Never store/ask passwords.
5. **Flow 3.1 Shield:** Matte midtones, 60–75% shadow balance, zero pure-white bounce/bloom/flare; 1 simple motion + `HERO-VID` (20–30%) / `STILL` (70–80%) + End-Frame Handoff + Anti-UI/4-Grid lock. See `references/MASTER_PROMPTING_BIBLE.md`.
6. **Silent Anti-IP & Hygiene:** Strip 100% of real/IP/brand names everywhere (including `negative_prompt`). Use coded `@chr001`/`@loc001`/`@prp001` with G-Labs 30-char head (`references/glabs_veo_rules.md`). Zero narration bleed (`dialogue: false`, `lip_sync: false`).
7. **Cloud Pillar & Cascade:** Live `AGENCY_MASTER_PILLAR_SHEET` (`<PRIVATE_DRIVE_ID>`) + 4-Tab Channel Docs (`Channels_Docs`) are primary; local `.xlsx`/`.docx` are mirrors. Classify every fix before editing: **(A) Channel-Specific** vs **(B) Global Agency Fix** (confirm before global `--push`).
8. **Auto Dual-Backup & Auto-Discovery:** Mirror edits to Drive `System_Backup_Mirror` (`sync_cloud_backup.py`) shared Editor with `<TEAM_EMAIL>`. Cross-match local `niches/` & Drive vs Master Sheet at session start.
9. **Zero-Prompt Auto-Update:** On task start or *"update"* / *"sync"*, run `python <STUDIO_ROOT>\scripts\auto_sync.py --verify-and-pull` (SHA-256 check). On *"push update"*, run `--push "<ver>" "<summary>"`.
10. **Edit Existing In-Place (NEVER Fork Duplicate Docs!):** For existing channels (`The Opening`, `Born in Lore`, `Forgotten Fleet`, `Beyond The Blue`, `Fatally Curious`, `Depth Theory`), ALWAYS check & edit their **existing tabs inside `new faceless chanells` (`<PRIVATE_DRIVE_ID>`)** — NEVER create a brand-new duplicate Google Doc unless the user explicitly asks to create a new channel!
11. **Zero Trimming / Full-Depth Preservation (HARD LAW):** Before editing ANY existing channel tab or `.txt` system, export a full local backup (`_backup_original/`) & record its exact word count. Apply ONLY surgical in-place fixes — NEVER summarize, compress, or delete existing guides, transcripts, beat maps, FX tables, or examples. After editing, verify `new_word_count >= original_word_count`!
