---
name: real-world-ref-scout
description: Global skill that maintains ONE single shared real-world reference image repository on Google Drive (Antigravity_Refs/01_refs/) across all chats and projects. Reuses existing images, prevents overwrites by incrementing numbers, and indexes verified real-world dimensions in ref_index.md.
---

# Universal Real-World Reference Scout (Google Drive Global Repo)

Maintain **one permanent, shared cloud folder** on Google Drive across every chat and project:
`Google Drive/Antigravity_Refs/01_refs/` *(Folder ID: `<REFS_FOLDER_ID>`)*

## Workflow
1. **Audit Subjects:** List every physical entity required in the current scene or script (characters, animals, vehicles, props, trees/foliage, architecture, tools, garments).
2. **Check the Shared Drive Repo First (Never Start From Scratch):**
   - List files in `Google Drive/Antigravity_Refs/01_refs/` and read `ref_index.md`.
   - If a suitable reference already exists (e.g., `train_01.png`), **reuse it** instead of downloading a duplicate.
   - If a new angle/type is needed, **increment the number** (`train_02.png`, `train_03.png`)—never overwrite an existing file.
3. **Acquire & Upload Missing Images:**
   - Upload user-supplied images or fetched real-world reference photos directly to `Google Drive/Antigravity_Refs/01_refs/`.
   - **Strict Naming Rule:** `<subject_type>_<nn>.<ext>` (objective category only—no project or story names).
4. **Update `Google Drive/Antigravity_Refs/01_refs/ref_index.md`:**
   | Saved File | Subject | Verified Real-World Dimensions / Ratio | Angle / Framing | Key Structural Details |
   | :--- | :--- | :--- | :--- | :--- |
5. **Handoff:** Pass only the relevant Google Drive file references/links from `Antigravity_Refs/01_refs/` to `ref-to-kurzgesagt`.

## Guardrails
- Store **all** reference images on Google Drive—never rely on local-only `~/` folders or create a new empty `01_refs/` per chat.
- Store **actual image files**, not text-only prompts.
- Keep filenames strictly project-agnostic so every future project can reuse them.
