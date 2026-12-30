---
name: render-qa-verifier
description: Global quality-control gatekeeper that audits rendered frames and video clips against real-world object dimensions, human-to-environment scale ratios, contact grounding (zero floating objects), boundary masking (no weather/FX leaking inside interiors), lighting clarity, motion continuity, and caption/prop sync. Blocks final delivery and flags timestamped targeted fixes for any topic or scene.
---
# Universal Render QA & Proportion Verifier

Run this gate on every rendered image or video clip **before** delivering it to the user.

## Mandatory Audit Checklist
1. **Real-World Scale & Proportion Ratio Audit:**
   - Identify every foreground hero prop, character, vehicle, and structural anchor in the shot.
   - Verify rendered proportions against real-world measurements (search or reference standard dimensions for the specific subject if not already provided).
   - Flag any object or character that deviates noticeably (roughly **>±15%**) from realistic scale relative to adjacent anchors (e.g., hand vs. tool, head vs. handheld prop, seated/standing human vs. doorway/ceiling/furniture/vehicle).
2. **Contact Grounding (Zero Floating Assets):**
   - Every resting object, foot, wheel, or seated character must sit **flush** on its supporting surface with a subtle contact shadow/ambient occlusion right at the seam.
   - Any visible gap, hover, or missing base shadow is a **CRITICAL FAIL**.
3. **Cutouts & Anatomy Continuity:**
   - Check that limbs, torsos, and connected parts attach naturally to seats, floors, handles, or joints. Flag flat horizontal cutoffs, sticker-like pasting, or missing lower bodies where they should be visible.
4. **Boundary Masking & Scene Logic:**
   - Exterior effects (rain, snow, dust, passing scenery, headlight glare) must be strictly clipped behind glass panes, window frames, or doorways—never bleeding across interior walls, furniture, or characters.
   - Verify reflections, occlusions, and z-order layering match physical space.
5. **Lighting & Hero Readability:**
   - Light beams, glows, and bloom must originate cleanly from their source and **never wash out** essential details on hero props, faces, gauges, dials, or text.
6. **Motion, Transitions & Sync:**
   - Confirm independent element motion (reject static zoom-only shots), zero flickering/warping/morphing, clean transitions (no accidental hard cuts), and subtitles/labels synced accurately to the exact frame new visuals appear.

## Output Format
- **Status:** `PASS` or `FAIL — NEEDS TARGETED FIX`
- **Proportion Audit Table:**
  | Subject / Prop | Rendered Ratio vs. Anchor | Real-World Reference Ratio | Pass / Fail |
  | :--- | :--- | :--- | :--- |
- **Flaw Report (Timestamped):** List only failed items with exact timestamp, issue category, and targeted fix prompt/layer instruction so only the broken shot is regenerated.

## Guardrail
If any **critical fail** occurs (floating prop, scale mismatch >±15%, boundary/masking leak, blown-out hero detail, or static zoom-only motion), **block delivery** and trigger targeted repair before handing the output to the user.