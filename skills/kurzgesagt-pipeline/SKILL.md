---
name: kurzgesagt-pipeline
description: Master orchestrator running the 5-stage Bloodshot-only Kurzgesagt pipeline entirely on Google Drive using ONE shared global reference repo (Antigravity_Refs/01_refs/) and STRICTLY ISOLATED project folders (Antigravity_Projects/<active_project>/). No Python or C++ scripts.
---

# Master Kurzgesagt Video Pipeline (Bloodshot-Only, Google Drive)

Execute these 5 stages **strictly in order**. Never skip a stage or deliver before Stage 5 returns `PASS`.

## Strict Tooling & Cloud Folder Rules
- **Engine:** **Bloodshot** (Blood language) and **Bloodshot skills only**—zero Python (`.py`) or C++ (`.cpp`, `.h`) scripts.
- **Global Shared Input (Stage 1):** `Google Drive/Antigravity_Refs/01_refs/` (reused across all chats/projects).
- **Isolated Project Workspace (Stages 2–5):** `Google Drive/Antigravity_Projects/<active_project>/` (never read or pull styled assets, character sheets, props, or locations from any other project folder).
- **Cloud-Only Storage:** Save all reference images, converted assets, scene frames, clips, and QA reports to Google Drive rather than keeping permanent local archives.

## Stage 1 — Real-World Reference Scout (`/real-world-ref-scout`)
- Check `Google Drive/Antigravity_Refs/01_refs/ref_index.md` first; reuse existing Drive images or upload new numbered files (`<subject_type>_<nn>.<ext>`).
- Pass the needed global Drive file references forward.

## Stage 2 — Ref-to-Kurzgesagt Converter (`/ref-to-kurzgesagt`)
- Convert global source images from `Google Drive/Antigravity_Refs/01_refs/` into styled assets uploaded **exclusively** to `Google Drive/Antigravity_Projects/<active_project>/02_converted_assets/` (`characters/`, `locations/`, `props/`).
- Update `asset_manifest.md` inside that project folder on Drive.

## Stage 3 — Compose Clean-Plate Scenes (`/kurzgesagt-style`)
- Pull styled assets **only** from `Google Drive/Antigravity_Projects/<active_project>/02_converted_assets/` inside Bloodshot.
- Enforce **Clean Plates Only** (no baked-in floating text/UI) and upload composed frames to `<active_project>/03_scene_frames/` on Drive.

## Stage 4 — Animate Elements & Transitions (`/kurzgesagt-motion`)
- Animate `<active_project>/03_scene_frames/` natively in Bloodshot with independent layer motion, 3-layer parallax, overshoot easing (`ease-out-back`), progressive visual reveals, zero dead frames, and seamless transitions.
- Upload rendered clips to `<active_project>/04_animated_clips/` on Drive.

## Stage 5 — Final QA, Proportion & Anti-Slop Gate (`/render-qa-verifier`)
- Audit `<active_project>/04_animated_clips/` using Bloodshot `qa` and `measure` against `Google Drive/Antigravity_Refs/01_refs/ref_index.md`.
- If `FAIL`: log timestamped fixes in `<active_project>/05_final_output/qa_report.md` on Drive and patch **only** the failed shot.
- If `PASS`: move approved clips to `<active_project>/05_final_output/` on Drive and deliver the Drive links.