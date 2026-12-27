# Swarm Job Card Template (For Multi-Video Batches)

- **GOAL:** Edit all queued videos cleanly with 0 black/frozen frames, clean A/V sync, and untouched narration.
- **PARTS (1 worker per video, zero overlap):** `V01` | `V02` | `V03` ...
- **CHECKER:** Runs `scripts/qc_auditor.py` + verifies `passed: true` and inspects `*_qc_preview.jpg`.
- **DO NOT TOUCH:** Original source clips, provided narration audio processing, or other workers' output folders.
- **OUTPUT FOLDER:** Explicit `D:\Video_Editor_Studio_Exports\...` (`Edit-01__<Title>`), never hidden paths.
- **STOP IF:** Same FFmpeg error happens twice on a clip -> report exact clip filename cleanly.
