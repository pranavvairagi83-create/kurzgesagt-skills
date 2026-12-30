# kurzgesagt-skills

Unified repository containing all **Kurzgesagt Bloodshot Video Pipeline** Antigravity skills, a shared **Reference Archive**, and one-command installers for both **macOS** and **Antigravity remote chats**.

## Included Skills (`skills/`)

| Skill | Role |
| :--- | :--- |
| `kurzgesagt-pipeline` | Master orchestrator running all 5 stages strictly in Bloodshot (no Python/C++) |
| `real-world-ref-scout` | Stage 1 — Real-world reference scout & Visual Spec Sheet (+ bundled `archive-ref.py` CLI) |
| `ref-to-kurzgesagt` | Stage 2 — Real-world reference to lineless Kurzgesagt flat-vector converter |
| `kurzgesagt-style` | Stage 3 — Cohesive Kurzgesagt scene style & adaptive palette director |
| `kurzgesagt-motion` | Stage 4 — 2D multi-layer motion, 3-layer parallax, overshoot easing & transitions |
| `render-qa-verifier` | Stage 5 — Universal pre-delivery scale, grounding, masking, lighting & sync QA gate |

## 1. Use in Any Antigravity Chat (Including Older Chats)

Share this repository URL in any Antigravity chat and tell the agent:

> *"Clone `https://github.com/pranavvairagi83-create/kurzgesagt-skills.git` and run `./scripts/install-remote.sh` (or save every skill in `skills/` using `save_skill`)."*

Any future skills added under `skills/` are automatically picked up by both installers.

## 2. Install Globally on Your MacBook

```bash
git clone https://github.com/pranavvairagi83-create/kurzgesagt-skills.git
cd kurzgesagt-skills
chmod +x scripts/install-mac.sh
./scripts/install-mac.sh
```

- Symlinks every skill in `skills/` into `~/.gemini/config/skills/`
- Links `~/.gemini/config/real-world-ref-scout.json` to this repo's `archive/`
- Pull anytime to get new skills and archived references:
  ```bash
  git pull && ./scripts/install-mac.sh
  ```

## 3. Shared Reference Archive (`archive/`)

```bash
# Check archive before searching the web
python3 skills/real-world-ref-scout/scripts/archive-ref.py search "premier padmini"

# Save & organize a new reference and push to GitHub
python3 skills/real-world-ref-scout/scripts/archive-ref.py save \
  --category vehicles \
  --subject "Mumbai Premier Padmini Taxi" \
  --tags "taxi,mumbai,kaali-peeli,sedan" \
  --angles "3-4-front" \
  --spec-file /path/to/spec.md \
  --image /path/to/photo.jpg \
  --push
```
