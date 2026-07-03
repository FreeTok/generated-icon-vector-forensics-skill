#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
skill_name="generated-icon-vector-forensics"
source_dir="$repo_root/skills/$skill_name"
target_root="${CODEX_HOME:-$HOME/.codex}/skills"
target_dir="$target_root/$skill_name"

if [[ ! -f "$source_dir/SKILL.md" ]]; then
  echo "Missing skill source: $source_dir/SKILL.md" >&2
  exit 1
fi

mkdir -p "$target_root"

if [[ -e "$target_dir" ]]; then
  if [[ "${UPDATE:-0}" != "1" ]]; then
    echo "Skill already exists: $target_dir" >&2
    echo "Run UPDATE=1 ./install.sh to replace it." >&2
    exit 1
  fi
  rm -rf "$target_dir"
fi

cp -R "$source_dir" "$target_dir"

echo "Installed $skill_name to $target_dir"
echo "Restart Codex so the skill list refreshes."
