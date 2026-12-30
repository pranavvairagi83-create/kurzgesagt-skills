---
name: kurzgesagt-motion
description: Global skill that directs true 2D element animation in the Kurzgesagt motion-graphics style—independent subject/object actions, layered parallax, secondary ambient motion, overshoot easing, and seamless transitions—for any video scene or generator pipeline (e.g., Omni/image-to-video). Prevents static Ken Burns zooms.
---
# Universal Kurzgesagt Motion Director

Every animated shot must contain **independent movement across multiple layers**—never a simple slow zoom or pan on a still image.

## Core Motion Rules
1. **No Ken Burns Only:** Camera movement alone is forbidden. Characters, hero props, and environmental elements must animate independently inside the frame.
2. **3-Layer Parallax:** Foreground, midground, and background planes must translate at distinct relative speeds to create crisp 2D depth.
3. **Snappy Overshoot Easing:** Appearing props, callouts, charts, and UI titles enter with `ease-out-back` (pop in, slight ~5–8% scale overshoot, clean settle).
4. **Living Secondary Motion:** Keep scenes alive even during calm narration beats using context-appropriate ambient movement (breathing/blinking, swaying hanging objects, moving weather strictly outside boundaries, drifting particles, flickering/pulsing lights, animating data bars or lines).
5. **Seamless Transitions:** Connect shots using directional whip-wipes, geometric shape-wipes, or continuous scale zoom-throughs into a focal object rather than accidental hard cuts.

## Per-Shot Motion Spec Format
- **Camera Move:** Direction, speed, and parallax behavior.
- **Primary Subject Action:** Exact body parts, mechanisms, or hero objects moving.
- **Secondary Ambient Motion:** 2–3 scene-appropriate background details moving independently.
- **UI / Kinetic Overlays:** Entry/exit animation and easing for any text, labels, or infographics.
- **Transition Out:** Specific handoff motion into the next shot.

## Negative Constraints (Append to Every Video Prompt)
`static image zoom, Ken Burns effect, slideshow pan, photorealistic motion blur, 3D melting/morphing, warping faces, wobbling shapes, low-FPS stutter`.