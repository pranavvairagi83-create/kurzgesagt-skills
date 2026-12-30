# Reference Archive Protocol

The Reference Archive lives in the `archive/` folder of the `real-world-ref-scout` GitHub repository so both your MacBook and Antigravity remote workspaces share the exact same growing library of verified real-world references.

## Directory & Naming Rules

```text
archive/
├── index.json                       # Machine-readable index (auto-maintained)
├── README.md                        # Human-readable catalog table (auto-maintained)
└── <category>/                      # vehicles | architecture | clothing | props | nature | other
    └── <slug>/                      # lowercase kebab-case subject name (e.g. mumbai-premier-padmini-taxi)
        ├── spec.md                  # YAML frontmatter + Visual Spec Sheet
        └── images/
            └── <slug>__<angle>__<tag1>-<tag2>__01.jpg
```

### Naming Conventions
- **Category:** Strictly one of `vehicles`, `architecture`, `clothing`, `props`, `nature`, `other`.
- **Subject Slug:** Lowercase ASCII kebab-case including era/location/variant when helpful (e.g., `1967-shelby-gt500-fastback`, `kyoto-machiya-townhouse`, `indian-railway-wap7-locomotive`).
- **Tags:** 4–8 concise lowercase kebab-case tags covering type, region/era, signature color, and key parts (e.g., `taxi,sedan,mumbai,kaali-peeli,chrome-grille,vintage`).
- **Angles:** Standardized lowercase labels such as `front`, `3-4-front`, `side`, `rear`, `3-4-rear`, `top-down`, `isometric`, `low-angle`, `detail-closeup`.
- **Image Filenames:** Automatically renamed by `archive-ref.py` to:
  `<slug>__<angle>__<up-to-3-tags>__<NN>.<ext>`

## Archive-First Workflow Commands

### 1. Check Archive Before Searching the Web
```bash
python3 ./scripts/archive-ref.py search "premier padmini taxi"
python3 ./scripts/archive-ref.py search --category vehicles --tag mumbai
python3 ./scripts/archive-ref.py list --category architecture
```
- Exit code `0` = **ARCHIVE HIT** (prints matching `spec.md` and `images/` paths).
- Exit code `1` = **ARCHIVE MISS** (proceed to web/local reference gathering).

### 2. Save & Organize a Newly Acquired Reference
```bash
python3 ./scripts/archive-ref.py save \
  --category vehicles \
  --subject "Mumbai Premier Padmini Taxi (Kaali-Peeli)" \
  --tags "taxi,sedan,mumbai,kaali-peeli,fiat-1100d,vintage-car" \
  --angles "3-4-front" \
  --spec-file /tmp/spec.md \
  --image /tmp/downloaded_ref.jpg \
  --image-angle "3-4-front" \
  --image-tags "kaali-peeli,chrome-grille" \
  --source "https://example.com/reference" \
  --push
```

### 3. Sync Archive Across MacBook & Remote via GitHub
```bash
python3 ./scripts/archive-ref.py sync -m "archive: sync latest references"
```

## Archive Location Resolution
`archive-ref.py` locates the repository's `archive/` directory automatically in this order:
1. `--archive-dir <path>` CLI flag
2. `REF_ARCHIVE_DIR` environment variable
3. Repo root resolved from the symlinked skill path (automatic on MacBook after `./scripts/install-mac.sh`)
4. `~/.gemini/config/real-world-ref-scout.json` (`{"archive_repo": "/path/to/real-world-ref-scout"}`)
5. Current working directory (`./archive`)
