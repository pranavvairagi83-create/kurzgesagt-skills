---
name: real-world-ref-scout
description: Global skill that gathers real-world visual references and verified dimensions for any object, character, vehicle, garment, prop, or environment before image generation. Outputs a structured Visual Spec Sheet so generated assets match real-world silhouettes, parts, and proportions regardless of topic or art style.
---

# Universal Real-World Reference Scout

Before calling any image or video generator, ground every physical subject in real-world visual accuracy.

## Workflow
1. **Audit Subjects:** List every physical entity in the scene (characters, props, vehicles, architecture, foliage, tools, signage).
2. **Gather Reference:**
   - If the user supplies local reference images or turnaround sheets, inspect them directly and lock to those details.
   - Otherwise, search for real-world photographs and standard dimensions of each subject from the requested camera angle.
3. **Build the Visual Spec Sheet:**
   - **Silhouette & Proportions:** Aspect ratios, height-to-width balance, posture, and scale relative to adjacent anchors (e.g., human height vs. doorway, prop size vs. hand/head).
   - **Structural Components:** Exact visible parts, joints, seams, trims, fasteners, or architectural features.
   - **Color Blocking & Materials:** Primary/secondary/accent colors, surface finish (matte, brushed metal, woven fabric, glass, wood, stone), and natural light response.
   - **Angle & Framing:** Camera perspective (eye-level, low-angle, isometric, 3/4 view, wide, close-up).
4. **Handoff:** Pass the Visual Spec Sheet cleanly to the active style skill without letting stylization distort the real-world silhouette or proportions.

## Guardrails
- Never invent or hallucinate structural parts that were not verified.
- Keep *what the object is* (real-world geometry and scale) separate from *how it is rendered* (art style).
