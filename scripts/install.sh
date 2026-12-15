#!/usr/bin/env bash
set -euo pipefail

SKILL_DIR="${SKILL_DIR:-$HOME/.dsh/skills/android-designkit}"
TEMPLATE_DIR="${TEMPLATE_DIR:-$HOME/designkit}"
WITH_TEMPLATE=0
SKIP_TEMPLATE=0

for arg in "$@"; do
  case "$arg" in
    --with-template) WITH_TEMPLATE=1 ;;
    --skip-template) SKIP_TEMPLATE=1 ;;
    -h|--help)
      echo "usage: $0 [--with-template] [--skip-template]"
      exit 0
      ;;
    *) echo "unknown argument: $arg" >&2; exit 2 ;;
  esac
done

SOURCE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
if [[ ! -f "$SOURCE/SKILL.md" ]]; then
  echo "SKILL.md not found under $SOURCE" >&2
  exit 1
fi

mkdir -p "$SKILL_DIR/references" "$SKILL_DIR/scripts"
cp "$SOURCE/SKILL.md" "$SOURCE/README.md" "$SOURCE/LICENSE" "$SKILL_DIR/"
cp "$SOURCE/compatibility.json" "$SKILL_DIR/"
for directory in references assets examples evals; do
  mkdir -p "$SKILL_DIR/$directory"
  cp -R "$SOURCE/$directory/." "$SKILL_DIR/$directory/"
done
cp "$SOURCE/scripts/"*.py "$SOURCE/scripts/"install.* "$SKILL_DIR/scripts/"

echo "Installed skill -> $SKILL_DIR"

if [[ "$WITH_TEMPLATE" -eq 1 && "$SKIP_TEMPLATE" -eq 0 ]]; then
  if [[ -d "$TEMPLATE_DIR/.git" ]]; then
    echo "Template already exists -> $TEMPLATE_DIR"
    git -C "$TEMPLATE_DIR" pull --ff-only
  elif [[ -e "$TEMPLATE_DIR" ]]; then
    echo "Template path exists but is not a git repository: $TEMPLATE_DIR" >&2
  else
    git clone https://github.com/gxy1110/designkit.git "$TEMPLATE_DIR"
  fi
  echo "Template -> $TEMPLATE_DIR"
fi

cat <<'EOF'

Next steps:
  export DESIGNKIT_HOME=/path/to/designkit   # if not ./designkit or ~/designkit
  verify: cd <template> && ./gradlew :app:assembleDebug
EOF
