---
name: ref-to-kurzgesagt
description: Reads actual saved reference images from the shared Google Drive repo (Antigravity_Refs/01_refs/), converts each into a Kurzgesagt-style lineless flat vector image asset, and uploads them into an isolated project-specific Drive folder (Antigravity_Projects/<active_project>/02_converted_assets/). Never accesses assets from other projects.
---

# Ref-to-Kurzgesagt Asset Converter (Google Drive, Project-Isolated)

Convert real-world images from the shared Drive repo (`Google Drive/Antigravity_Refs/01_refs/`) into story-specific styled assets uploaded exclusively to **the currently active project's Drive folder**:
`Google Drive/Antigravity_Projects/<active_project>/02_converted_assets/`

## Strict Project Isolation Rule
- Always lock to the single `<active_project>` folder name for the current chat/task (if none is specified, ask the user for the project name before creating or writing files).
- **Read/Write Boundary:** Only read styled assets from and upload new assets into `Google Drive/Antigravity_Projects/<active_project>/02_converted_assets/`.
- **Zero Cross-Project Leakage:** Never search, read, copy, or reference character sheets, props, locations, or `asset_manifest.md` from any other project folder in `Antigravity_Projects/` (e.g., if working on `project_a`, never touch `project_b` or `project_c`).

## Drive Folder & Story-Labeling Rules
```text
Google Drive/Antigravity_Projects/<active_project>/02_converted_assets/
├── asset_manifest.md
├── characters/
│   ├── <character_name>_1.png
│   ├── <character_name>_2.png
│   ├── <character_name>_3.png
│   └── <character_name>_4.png
├── locations/
│   └── <location_name>_1.png
└── props/
    └── <prop_name>_1.png
```