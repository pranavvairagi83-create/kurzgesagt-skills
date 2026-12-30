---
name: ref-to-kurzgesagt
description: Converts any real-world reference image or object into a Kurzgesagt-style flat vector element or scene while preserving exact silhouettes and proportions.
---
# Ref-to-Kurzgesagt Converter

Convert real-world references (landscapes, architecture, transit, furniture, objects, or people) into cohesive, lineless flat vector illustrations.

## Conversion Rules
1. **Lock Real-World Structure:** Keep the exact silhouette, angle, key parts, and proportions from the reference. Do not distort anatomy or swap architectural layouts.
2. **Simplify to Vector Shapes:** Replace photographic textures, grain, and complex wrinkles with clean rounded rectangles, smooth curves, and flat color planes. Zero black outlines.
3. **Adaptive High-Contrast Color:**
   - **Environments:** Use layered atmospheric gradients (sky/mist/hills) with vibrant, clean daylight or sunset tones matching the scene.
   - **Isolated Props & Characters:** Anchor on deep navy/indigo (`#0B1026`–`#1A1446`) with soft edge glows and subtle sparkles/bloom where helpful.
4. **Lighting & Depth:** Use minimal linear/radial gradients for volume—no harsh shadows or 3D shading. Separate foreground, midground, and background clearly.

## Output Format
- **Subject Type:** Environment, Prop, or Character
- **Palette:** 4–5 hex codes adapted to the reference
- **Image Prompt:** Concise prompt specifying `lineless flat vector illustration in the style of Kurzgesagt`, exact reference subject/angle, simplified color blocks, and soft glow/depth.
- **Negative Prompt:** `black outlines, photorealism, gritty textures, 3D rendering, muddy colors, distorted proportions`.