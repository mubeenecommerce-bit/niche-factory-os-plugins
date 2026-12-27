# Agent Modes & Token Playbook (Hydrogen Medium Low-Token)

| Task | Best Mode | Why |
| :--- | :--- | :--- |
| Edit 1 Video OR 2–10 Video Batch | **Hydrogen Medium Sequential Orchestrator** (`NO /swarm`) | Zero `/swarm` coordination overhead or token waste: scripts run FFmpeg, clipping detection, story-flow BGM, and QC sequentially per video while updating the live GUI Progress Bar (`job_progress.json`). |
| Explicit User Batch Request | Optional `/swarm` (ONLY if explicitly asked) | Only use when user specifically invokes `/swarm`. |
| Quick Side Question | `/btw` | Avoids polluting main editing chat context. |
| Long Chat Slowing Down | `/compact` (keep paths, decisions, open errors) or Fresh Chat | Prevents context drift and double token re-reads. |

## Cost & Quality Discipline
- Keep static instructions short; volatile per-video paths live inside `workspace/active_job.json`.
- Never dump raw clip lists (>40 items) or raw video binaries into chat; ALWAYS inspect `contact_sheet.jpg` + `*_qc_preview.jpg` via `read_file`.
- Same error twice -> stop, surface exact error, propose 2 clean fixes, and append approved fix via `add_editing_lesson`.
