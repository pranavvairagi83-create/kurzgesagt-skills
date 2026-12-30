---
name: render-qa-verifier
description: Global quality-control gatekeeper that audits rendered frames and video clips against real-world object dimensions, human-to-environment scale ratios, contact grounding, boundary masking, lighting clarity, motion continuity, and AI-slop red flags (UI collisions, render artifacts, style drift, spoiler timing, dead frames). Blocks delivery until fixed.
---

# Universal Render QA & Anti-Slop Verifier

Run this gate on every rendered image or video clip **before** delivering it to the user.

## Mandatory Audit Checklist
1. **Real-World Scale & Proportion Ratio Audit:**
   - Identify every foreground hero prop, character, vehicle, and structural anchor in the shot.
   - Verify rendered proportions against real-world measurements (flag any deviation roughly **>±15%** relative to adjacent anchors).
2. **Contact Grounding (Zero Floating Assets):**
   - Every resting object, foot, wheel, or seated character must sit **flush** on its supporting surface with a subtle contact shadow/ambient occlusion right at the seam. Any visible gap is a **CRITICAL FAIL**.
3. **Cutouts & Anatomy Continuity:**
   - Check that limbs, torsos, and connected parts attach naturally to seats, floors, handles, or joints. Flag flat horizontal cutoffs, sticker-like pasting, or missing lower bodies where they should be visible.
4. **Boundary Masking & Scene Logic:**
   - Exterior effects (rain, snow, dust, passing scenery, headlight glare) must be strictly clipped behind glass panes, window frames, or doorways—never bleeding across interior walls, furniture, or characters.
5. **Lighting & Hero Readability:**
   - Light beams, glows, and bloom must originate cleanly from their source and **never wash out** essential details on hero props, faces, gauges, dials, or text.
6. **Motion, Transitions & Sync:**
   - Confirm independent element motion (reject static zoom-only shots), zero flickering/warping/morphing, clean bridge transitions (no accidental hard cuts), and subtitles/labels synced accurately to the exact frame new visuals appear.

## AI-Slop Red Flags (Immediate FAIL)
- **UI Collision:** Any banner, caption, or overlay overlapping an in-world sign, face, or focal object during a zoom or pan.
- **Render Artifacts:** Stray horizontal lines, glitch bars, broken scanlines, or flickering pixels that do not belong to the art style.
- **Style Drift:** Abrupt shifts in visual language, line weight, or detail density between consecutive shots (e.g., flat storybook illustration cutting to a dense GIS map).
- **Spoiler Timing:** Data cards, logs, or lists revealing final conclusions on frame 1 before the graphic finishes animating.
- **Dead End / Freeze:** Any shot holding completely frozen for more than **0.5 seconds** at the end.

## Output Format
- **Status:** `PASS` or `FAIL — NEEDS TARGETED FIX`
- **Proportion Audit Table:**
  | Subject / Prop | Rendered Ratio vs. Anchor | Real-World Reference Ratio | Pass / Fail |
  | :--- | :--- | :--- | :--- |
- **Flaw & Anti-Slop Report (Timestamped):** List only failed items with exact timestamp, issue category, and targeted fix inside Bloodshot so only the broken shot is patched.

## Guardrail
If any **critical fail** or **AI-Slop Red Flag** is found, **block delivery** and loop the targeted shot back for repair before handing the output to the user.