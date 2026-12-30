#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
SKILLS_SRC="${REPO_ROOT}/skills"
TARGET_BASE="${HOME}/.gemini/skills"
CONFIG_DIR="${HOME}/.gemini/config"
CONFIG_FILE="${CONFIG_DIR}/real-world-ref-scout.json"

mkdir -p "${TARGET_BASE}" "${CONFIG_DIR}"

installed=0
for skill_dir in "${SKILLS_SRC}"/*; do
  [[ -d "${skill_dir}" && -f "${skill_dir}/SKILL.md" ]] || continue
  skill_name="$(basename "${skill_dir}")"
  target_dir="${TARGET_BASE}/${skill_name}"

  rm -rf "${target_dir}"
  cp -R "${skill_dir}" "${target_dir}"
  echo "Synced to remote chat: ${skill_name} -> ${target_dir}"
  installed=$((installed + 1))
done

cat > "${CONFIG_FILE}" <<EOF
{
  "archive_repo": "${REPO_ROOT}"
}
EOF

echo ""
echo "Done: synced ${installed} skills into ${TARGET_BASE}."
echo "Configured Reference Archive repo: ${REPO_ROOT}"
