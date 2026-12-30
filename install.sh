#!/usr/bin/env bash
# deployment-ready-system universal installer
# Developed by Rugved Jalit (Apache-2.0; see LICENSE and NOTICE)
# Links this canonical skill folder into any installed AI coding agent,
# or installs a copy/symlink into a project's .agents/skills/ directory.

set -euo pipefail

SKILL_NAME="deployment-ready-system"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

usage() {
  cat <<EOF
Usage: $0 [--global] [--project /path/to/repo]

Options:
  --global            Symlink into global skill folders for Antigravity/Gemini,
                      Claude Code, OpenCode, Codex, and Cursor (where parent exists,
                      plus ~/.agents/skills if not already canonical).
  --project <dir>     Symlink into <dir>/.agents/skills/${SKILL_NAME}
  -h, --help          Show this help message
EOF
}

link_target() {
  local dest="$1"
  local parent
  parent="$(dirname "$dest")"
  mkdir -p "$parent"
  if [ "$dest" = "$SCRIPT_DIR" ]; then
    echo "skip (canonical): $dest"
    return
  fi
  if [ -L "$dest" ]; then
    rm -f "$dest"
  elif [ -e "$dest" ]; then
    echo "WARN: existing non-symlink at $dest (move or remove it first)" >&2
    return
  fi
  ln -s "$SCRIPT_DIR" "$dest"
  echo "linked: $dest -> $SCRIPT_DIR"
}

if [ $# -eq 0 ]; then
  set -- --global
fi

while [ $# -gt 0 ]; do
  case "$1" in
    --global)
      link_target "${HOME}/.agents/skills/${SKILL_NAME}"
      link_target "${HOME}/.gemini/config/skills/${SKILL_NAME}"
      link_target "${HOME}/.claude/skills/${SKILL_NAME}"
      link_target "${HOME}/.config/opencode/skills/${SKILL_NAME}"
      for opt_dir in "${HOME}/.codex" "${HOME}/.cursor" "${HOME}/.windsurf"; do
        if [ -d "$opt_dir" ]; then
          link_target "${opt_dir}/skills/${SKILL_NAME}"
        fi
      done
      shift
      ;;
    --project)
      if [ $# -lt 2 ]; then
        echo "ERROR: --project requires a directory path" >&2
        exit 1
      fi
      link_target "${2}/.agents/skills/${SKILL_NAME}"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done
