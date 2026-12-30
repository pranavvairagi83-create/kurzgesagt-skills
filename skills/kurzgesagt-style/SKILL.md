---
name: kurzgesagt-style
description: Global skill that applies the Kurzgesagt (In a Nutshell) lineless flat vector aesthetic to any scene, topic, era, or subject. Converts Visual Spec Sheets into high-contrast, geometric, glowing flat-vector image prompts while preserving real-world proportions.
---
# Universal Kurzgesagt Style Director

Adapt any topic (science, history, daily life, crime/thriller, biology, architecture, space, or fiction) into a cohesive, lineless flat vector visual language.

## Core Visual Rules
1. **Lineless Vector Geometry:**
   - Zero black outlines, sketch lines, or gritty photographic noise.
   - Construct all forms from clean geometric primitives (rounded rectangles, circles, capsules, crisp curves).
2. **Adaptive High-Contrast Color Palettes:**
   - Choose **1 deep anchor tone** (dark navy, deep indigo, charcoal, slate teal, or warm dusk—matching the scene's mood and era), **1–2 midtone surfaces**, and **2–3 saturated focal accents** (cyan, magenta, coral, amber/yellow, mint, etc.).
   - Never default to outer-space colors unless the scene is set in space.
3. **Lighting & Layered Depth:**
   - Use subtle linear and radial gradients within flat shapes instead of realistic shading.
   - Add soft outer glow/bloom strictly on actual light sources, screens, energy, or focal highlights.
   - Maintain crisp 3-plane depth separation: foreground framing, midground hero/action, background atmosphere.
4. **Proportional Simplification:**
   - Simplify surface clutter while keeping real-world silhouettes, scale ratios, and recognizable parts from `real-world-ref-scout` intact.

## Output Format
- **Scene Palette:** 4–5 hex codes tailored to the scene's setting/mood.
- **Image Prompt:** Single ready-to-run prompt specifying `16:9` (or requested aspect ratio), `lineless flat vector illustration`, exact subject layout, lighting direction, and depth planes.
- **Negative Constraints:** `black outlines, comic ink strokes, realistic textures, 3D rendering, photographic blur, muddy colors, harsh shadows, distorted proportions`.