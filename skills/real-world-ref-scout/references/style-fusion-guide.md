# Style Fusion Guide

Always separate **Subject Truth** (derived from the Visual Spec Sheet) from **Rendering Style** (the user's artistic target). Never let style shortcuts distort recognizable real-world proportions or erase signature structural parts.

## Prompt Structure Pattern
Assemble the final **Grounded Image Prompt** in this order:
1. **Framing & Camera:** Exact perspective, lens feel, and composition.
2. **Subject Physical Spec:** Silhouette, proportions, key structural parts, color blocking, and material behavior from the Visual Spec Sheet.
3. **Environment & Lighting:** Direction of light, shadow placement, and grounded context.
4. **Rendering & Style Rules:** Line weight, shading model, texture treatment, and color palette rules.
5. **Accuracy Constraints:** Explicit guardrails against distorting proportions or inventing parts.

## Style-Specific Translation Rules

| Target Style | How to Preserve Real-World Fidelity | What to Avoid |
| :--- | :--- | :--- |
| **Flat Vector / Kurzgesagt** | Simplify surface noise into clean geometric shapes and crisp gradients while keeping exact silhouette, proportions, and part placement. | Do not inflate curves into generic blobs or omit defining trims/seams. |
| **Cel-Shaded / Anime** | Keep accurate perspective and structural linework; express material differences through crisp specular highlights and 2–3 tone shadow bands. | Do not flatten complex 3D forms or distort mechanical/architectural perspective. |
| **Painterly 2D / Gouache** | Retain true proportions and value structure in the underdrawing; use brushwork only for surface texture and atmospheric edges. | Do not blur away key structural edges (roof lines, wheel arches, collars). |
| **Isometric / Technical** | Enforce parallel projection and exact relative scale across all sub-components; call out clean edges and accurate part counts. | Do not mix perspective vanishing points with isometric geometry. |
| **Photorealistic / Editorial** | Specify authentic surface imperfections, realistic material reflections, and physically plausible focal length and lighting. | Do not use vague buzzwords ("ultra realistic, 8k"); describe real optical and surface traits instead. |
