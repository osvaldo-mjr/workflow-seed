#!/bin/sh
# Installs wseed, the command that prepares a project for the workflow seed.
# Usage: sh install.sh
# It keeps one copy of the seed in ~/.local/share/workflow-seed and links
# the wseed command into ~/.local/bin. Running it again updates both.
# It never writes in the current folder.
set -eu

SEED_URL="${SEED_URL:-https://github.com/osvaldo-mjr/workflow-seed.git}"
WSEED_HOME="${WSEED_HOME:-${XDG_DATA_HOME:-$HOME/.local/share}/workflow-seed}"
BIN_DIR="${WSEED_BIN:-$HOME/.local/bin}"

command -v git >/dev/null 2>&1 || { echo "git is needed" >&2; exit 2; }

if [ -d "$WSEED_HOME/.git" ]; then
  git -C "$WSEED_HOME" pull --quiet --ff-only
elif [ -e "$WSEED_HOME" ]; then
  echo "$WSEED_HOME exists and is not a seed copy; remove it first" >&2
  exit 2
else
  mkdir -p "$(dirname "$WSEED_HOME")"
  git clone --quiet "$SEED_URL" "$WSEED_HOME"
fi
chmod +x "$WSEED_HOME/cli/wseed"

mkdir -p "$BIN_DIR"
ln -sf "$WSEED_HOME/cli/wseed" "$BIN_DIR/wseed"

echo "Seed $(git -C "$WSEED_HOME" rev-parse --short HEAD) in $WSEED_HOME"
echo "Command: $BIN_DIR/wseed"
case ":$PATH:" in
  *":$BIN_DIR:"*) ;;
  *) echo "Add $BIN_DIR to your PATH to call it as wseed." ;;
esac
echo "Next: go to a project folder and run: wseed start"
