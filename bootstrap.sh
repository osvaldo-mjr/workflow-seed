#!/bin/sh
# Installs the workflow seed for one run of /start.
# Usage: sh bootstrap.sh <claude-config-dir>
# It clones the seed into a temporary folder and writes one skill,
# <claude-config-dir>/skills/start/SKILL.md, that points at the clone.
# It never writes in the current folder. /start deletes both at the end.
set -eu

SEED_URL="${SEED_URL:-https://github.com/osvaldo-mjr/workflow-seed.git}"

if [ "$#" -ne 1 ]; then
  echo "usage: sh bootstrap.sh <claude-config-dir>" >&2
  exit 2
fi

CONFIG_DIR="$1"
if [ ! -d "$CONFIG_DIR" ]; then
  echo "config dir not found: $CONFIG_DIR (create it first, for example mkdir -p ~/.claude-acme)" >&2
  exit 2
fi
CONFIG_DIR="$(cd "$CONFIG_DIR" && pwd)"

if [ -e "$CONFIG_DIR/skills/start" ]; then
  echo "a start skill already exists in $CONFIG_DIR/skills/start; finish or remove that run first" >&2
  exit 2
fi

CLONE_DIR="$(mktemp -d "${TMPDIR:-/tmp}/workflow-seed-XXXXXX")"
case "$(pwd)/" in
  "$CLONE_DIR"/*)
    echo "run this from outside $CLONE_DIR" >&2
    rmdir "$CLONE_DIR"
    exit 2
    ;;
esac

git clone --quiet --depth 1 "$SEED_URL" "$CLONE_DIR"
COMMIT="$(git -C "$CLONE_DIR" rev-parse --short HEAD)"

mkdir -p "$CONFIG_DIR/skills/start"
sed -e "s#<clone>#$CLONE_DIR#g" -e "s#<commit>#$COMMIT#g" \
  "$CLONE_DIR/start-skill/SKILL.md" > "$CONFIG_DIR/skills/start/SKILL.md"

echo "Seed $COMMIT cloned to $CLONE_DIR"
echo "Start skill written to $CONFIG_DIR/skills/start/SKILL.md"
echo "Next: open Claude Code in your project with CLAUDE_CONFIG_DIR=$CONFIG_DIR and run /start"
