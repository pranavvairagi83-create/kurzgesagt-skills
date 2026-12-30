---
name: kurzgesagt-motion
description: Global skill that directs true 2D element animation in the Kurzgesagt motion-graphics style—independent subject/object actions, layered parallax, secondary ambient motion, progressive reveals, overshoot easing, and seamless transitions. Prevents static Ken Burns zooms, dead frames, and AI-slop pacing.
---

# Universal Kurzgesagt Motion Director

Every animated shot must contain **independent movement across multiple layers**—never a simple slow zoom or pan on a still image.

## Core Motion Rules
1. **No Ken Burns Only:** Camera movement alone is forbidden. Characters, hero props, and environmental elements must animate independently inside the frame.
2. **3-Layer Parallax:** Foreground, midground, and background planes must translate at distinct relative speeds to create crisp 2D depth.
3. **Snappy Overshoot Easing:** Appearing props, callouts, charts, and UI titles enter with `ease-out-back` (pop in, slight ~5–8% scale overshoot, clean settle).
4. **Living Secondary Motion:** Keep scenes alive even during calm narration beats using context-appropriate ambient movement (breathing/blinking, swaying hanging objects, moving weather strictly outside boundaries, drifting particles, flickering/pulsing lights, animating data bars or lines).
5. **Seamless Transitions:** Connect shots using directional whip-wipes, geometric shape-wipes, or continuous scale zoom-throughs into a focal object rather than accidental hard cuts.

## Anti-Slop Motion Rules (Mandatory)
- **Zero Dead Frames:** Maintain subtle living motion (ambient particles, breathing, blinking, gentle camera drift, or pulsing rings) right up to the final frame—never freeze on the last beat.
- **Progressive Reveal (No Spoilers):** Any log, data panel, list, or timeline must animate **line-by-line in sync with the story beat**. Never display the ending/conclusion on frame 1 while the graphic is still building.
- **No Unmotivated Background Flips:** Background signals, lights, or props must not change state randomly unless the script calls for it and the character/scene reacts to it.
- **No UI Collision During Camera Moves:** As the camera pushes in or pans, keep titles and banners locked inside safe zones or fade them out cleanly before they cross any in-world sign or face.

## Per-Shot Motion Spec Format
- **Camera Move:** Direction, speed, and parallax behavior.
- **Primary Subject Action:** Exact body parts, mechanisms, or hero objects moving.
- **Secondary Ambient Motion:** 2–3 scene-appropriate background details moving independently.
- **UI / Kinetic Overlays & Reveal Timing:** Line-by-line entry timing, safe-zone lock, and easing.
- **Transition Out:** Specific bridge motion (zoom-through / wipe) into the next shot.

## Negative Constraints (Append to Every Video Prompt)
`static image zoom, Ken Burns effect, slideshow pan, photorealistic motion blur, 3D melting/morphing, warping faces, wobbling shapes, low-FPS stutter, frozen final frame, abrupt hard cut, unmotivated flicker`.