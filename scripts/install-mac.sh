#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
SKILLS_SRC="${REPO_ROOT}/skills"
TARGET_BASE="${HOME}/.gemini/config/skills"
CONFIG_FILE="${HOME}/.gemini/config/real-world-ref-scout.json"

MODE="symlink"

usage() {
  cat <<EOF
Usage: $(basename "$0") [--symlink | --copy | --uninstall]

Installs ALL Antigravity skills in ${SKILLS_SRC} globally on macOS
into ${TARGET_BASE} and links the Reference Archive config.

Options:
  --symlink    Symlink each skill directory (default; 'git pull' updates automatically)
  --copy       Copy each skill directory instead of symlinking
  --uninstall  Remove all skills managed by this repository
  -h, --help   Show this help message
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --symlink)   MODE="symlink"; shift ;;
    --copy)      MODE="copy"; shift ;;
    --uninstall) MODE="uninstall"; shift ;;
    -h|--help)   usage; exit 0 ;;
    *)           echo "Unknown option: $1" >&2; usage; exit 1 ;;
  esac
done

mkdir -p "${TARGET_BASE}"

installed=0
for skill_dir in "${SKILLS_SRC}"/*; do
  [[ -d "${skill_dir}" && -f "${skill_dir}/SKILL.md" ]] || continue
  skill_name="$(basename "${skill_dir}")"
  target_dir="${TARGET_BASE}/${skill_name}"

  if [[ "${MODE}" == "uninstall" ]]; then
    if [[ -L "${target_dir}" || -d "${target_dir}" ]]; then
      rm -rf "${target_dir}"
      echo "Removed: ${skill_name}"
    fi
    continue
  fi

  if [[ -L "${target_dir}" ]]; then
    rm -f "${target_dir}"
  elif [[ -d "${target_dir}" ]]; then
    backup_dir="${target_dir}.backup.$(date +%Y%m%d%H%M%S)"
    mv "${target_dir}" "${backup_dir}"
    echo "Backed up existing ${skill_name} -> ${backup_dir}"
  fi

  if [[ "${MODE}" == "symlink" ]]; then
    ln -s "${skill_dir}" "${target_dir}"
  else
    cp -R "${skill_dir}" "${target_dir}"
  fi
  echo "Installed (${MODE}): ${skill_name} -> ${target_dir}"
  installed=$((installed + 1))
done

if [[ "${MODE}" == "uninstall" ]]; then
  if [[ -f "${CONFIG_FILE}" ]]; then
    rm -f "${CONFIG_FILE}"
    echo "Removed archive config: ${CONFIG_FILE}"
  fi
  exit 0
fi

cat > "${CONFIG_FILE}" <<EOF
{
  "archive_repo": "${REPO_ROOT}"
}
EOF

echo ""
echo "Done: installed ${installed} skills globally into ${TARGET_BASE}."
echo "Configured Reference Archive repo: ${REPO_ROOT}"
echo "Tip: Run 'git pull && ./scripts/install-mac.sh' anytime to pick up new future skills."
