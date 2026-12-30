---
name: kurzgesagt-pipeline
description: 'Master orchestrator that runs the full 5-stage Kurzgesagt video production pipeline strictly using Bloodshot and Bloodshot skills (no Python or C++ scripts): (1) real-world-ref-scout -> (2) ref-to-kurzgesagt -> (3) kurzgesagt-style -> (4) kurzgesagt-motion -> (5) render-qa-verifier.'
---
# Master Kurzgesagt Video Pipeline (Bloodshot-Only)

Execute these 5 stages **strictly in order**. Never skip a stage or deliver an output before Stage 5 returns `PASS`.

## Strict Tooling Constraint (Non-Negotiable)
- **Allowed Execution Engine:** **Bloodshot** (Blood language) and **Bloodshot skills only** for building, inspecting (`catalog`), adjusting (`--still --at`, `--pick`, `--set`), rendering, and verifying (`qa`, `measure`).
- **Forbidden Tools:** **Zero Python scripts (`.py`) and zero C++ scripts (`.cpp`, `.h`)** may be created, invoked, or used anywhere in this workflow. All procedural scenes, conversions, animations, renders, and checks run natively inside Bloodshot.

## Stage 1 — Gather Real-World References (`/real-world-ref-scout`)
- Audit every character, prop, vehicle, garment, and environment in the script/shot list.
- Inspect any user-supplied references or search for real-world photos and standard dimensions.
- **Output & Save:** Save reference details and verified real-world ratios to `01_refs/visual_spec.md` (and any reference images to `01_refs/`).
- **Handoff Gate:** Confirm every hero object and environment has a verified silhouette and scale ratio before moving to Stage 2.

## Stage 2 — Convert & Save Style Assets (`/ref-to-kurzgesagt`)
- Using Bloodshot skills only, translate each reference from `01_refs/` into a clean, lineless Kurzgesagt-style flat vector asset (isolated props, characters, and background plates).
- Preserve exact real-world silhouettes, angles, and key structural parts.
- **Output & Save:** Build and save each converted asset into `02_converted_assets/` with clear names (e.g., `char_protagonist`, `prop_main`, `bg_exterior`).
- **Handoff Gate:** Verify all required assets exist in `02_converted_assets/` before composing scenes.

## Stage 3 — Compose Cohesive Scenes (`/kurzgesagt-style`)
- Pull the saved assets from `02_converted_assets/` inside Bloodshot to assemble each full 16:9 (or 9:16) scene.
- Apply a unified adaptive color palette, soft glow/bloom on actual light sources, and 3-plane depth separation (foreground, midground, background).
- **Output & Save:** Save final composed scene frames and Bloodshot scene specs to `03_scene_frames/`.

## Stage 4 — Animate Elements & Transitions (`/kurzgesagt-motion`)
- Animate each composed scene from `03_scene_frames/` natively in Bloodshot with independent layer motion:
  - Primary character/object action
  - 2–3 living secondary/ambient motions (clipped cleanly behind windows/boundaries)
  - 3-layer parallax camera move (no Ken Burns-only zooms)
  - Overshoot-and-settle (`ease-out-back`) UI/title pop-ins
  - Seamless transition out (zoom-through or directional wipe)
- Use Bloodshot frame controls (`--still --at`, `--pick`, `--set`) to fine-tune poses and placement—no Python or C++ helpers.
- **Output & Save:** Render and save shot clips to `04_animated_clips/`.

## Stage 5 — Final QA & Proportion Gate (`/render-qa-verifier`)
- Run Bloodshot's built-in `qa` and `measure` checks alongside the visual audit on every clip in `04_animated_clips/`:
  1. Real-world scale ratios from `01_refs/visual_spec.md` (flag >±15% drift)
  2. Contact grounding (zero floating props; flush base shadows)
  3. Cutouts & anatomy continuity
  4. Boundary masking (weather/FX strictly outside glass/frames)
  5. Lighting & hero prop readability
  6. Independent motion, smooth transitions, and subtitle/prop sync
- **If `FAIL`:** Do **not** regenerate the whole video. Log exact timestamped flaws in `05_final_output/qa_report.md` and patch **only** the failed shot inside Bloodshot (looping back to Stage 2, 3, or 4).
- **If `PASS`:** Move the approved clips into `05_final_output/` and present the final result to the user.