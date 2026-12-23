#!/bin/sh
# Tests install.sh and cli/wseed in a temporary home folder.
# Usage: sh cli/test_wseed.sh   (from the seed folder; needs git)
# The seed is copied into a temporary repository, so nothing is downloaded
# and nothing outside the temporary folder is written.
set -eu

SEED="$(cd "$(dirname "$0")/.." && pwd)"
T="$(mktemp -d "${TMPDIR:-/tmp}/wseed-test-XXXXXX")"
trap 'rm -rf "$T"' EXIT

export HOME="$T/home"
export TMPDIR="$T/tmp"
unset XDG_DATA_HOME XDG_CONFIG_HOME WSEED_HOME WSEED_STATE WSEED_BIN
mkdir -p "$HOME" "$TMPDIR" "$T/origin" "$T/bin" "$T/work/My App/src" "$T/work/second"

(cd "$SEED" && tar cf - --exclude .git .) | (cd "$T/origin" && tar xf -)
git -C "$T/origin" init --quiet
git -C "$T/origin" add -A
git -C "$T/origin" -c user.name=test -c user.email=test@example.com commit --quiet -m seed
export SEED_URL="$T/origin"

cat > "$T/bin/claude" <<'EOF'
#!/bin/sh
echo "claude config=$CLAUDE_CONFIG_DIR cwd=$(pwd -P) args=$*"
EOF
chmod +x "$T/bin/claude"
export WSEED_CLAUDE="$T/bin/claude"

fails=0
count=0
check() {
  count=$((count + 1))
  if eval "$2"; then
    echo "ok $count $1"
  else
    echo "FAIL $count $1"
    fails=$((fails + 1))
  fi
}
has() { printf '%s' "$1" | grep -q -F -- "$2"; }

W="$HOME/.local/bin/wseed"
APP="$T/work/My App"
CFG="$HOME/.claude-my-app"

out="$(sh "$SEED/install.sh")"
check "install links the command" '[ -x "$W" ]'
check "install keeps a seed copy" '[ -f "$HOME/.local/share/workflow-seed/START.md" ]'
check "install says the next step" 'has "$out" "wseed start"'
out="$(sh "$SEED/install.sh")"
check "install runs again" 'has "$out" "wseed start"'

out="$(cd "$APP" && "$W" 2>&1)" && code=0 || code=$?
check "open refuses an unprepared folder" '[ "$code" -eq 2 ] && has "$out" "wseed start"'

out="$(cd "$APP" && "$W" start)"
check "start names the config directory after the folder" '[ -f "$CFG/skills/start/SKILL.md" ]'
check "start opens Claude Code on /start" 'has "$out" "claude config=$CFG cwd=$APP args=/start"'
run="$(sed -n "s/.*copied at \`\([^\`]*\)\`.*/\1/p" "$CFG/skills/start/SKILL.md")"
check "the skill points at a run copy of the seed" '[ -f "$run/START.md" ] && [ "$run" != "$HOME/.local/share/workflow-seed" ]'
check "the skill carries the commit" '! grep -q "<commit>" "$CFG/skills/start/SKILL.md"'
check "start writes nothing in the project" '[ "$(ls -A "$APP")" = "src" ]'

out="$(cd "$APP" && "$W" start 2>&1)" && code=0 || code=$?
check "a second start is refused while one is prepared" '[ "$code" -eq 2 ] && has "$out" "already prepared"'

out="$(cd "$APP/src" && "$W" open --resume)"
check "open works from a subfolder and passes arguments" 'has "$out" "claude config=$CFG cwd=$APP/src args=--resume"'
out="$(cd "$APP" && "$W")"
check "wseed alone opens the project" 'has "$out" "claude config=$CFG"'

out="$("$W" list)"
check "list marks an unfinished run" 'has "$out" "$APP" && has "$out" "/start not finished"'

# What phase 7 leaves: no run copy, no start skill, a seed-origin.md.
rm -rf "$run" "$CFG/skills/start"
echo done > "$CFG/seed-origin.md"
check "the kept seed copy survives the end of a run" '[ -f "$HOME/.local/share/workflow-seed/START.md" ]'
out="$(cd "$APP" && "$W" start 2>&1)" && code=0 || code=$?
check "start refuses a config directory that holds a workflow" '[ "$code" -eq 2 ] && has "$out" "wseed link my-app"'

out="$(cd "$T/work/second" && "$W" link "My App")"
check "link reuses a config directory" 'has "$out" "$CFG"'
out="$(cd "$T/work/second" && "$W")"
check "a linked project opens with that directory" 'has "$out" "claude config=$CFG cwd=$T/work/second"'
out="$(cd "$T/work/second" && "$W" start other 2>&1)" && code=0 || code=$?
check "start refuses a project that uses another directory" '[ "$code" -eq 2 ] && has "$out" "already uses"'
out="$(cd "$T/work/second" && "$W" link nothing 2>&1)" && code=0 || code=$?
check "link refuses a missing directory" '[ "$code" -eq 2 ]'

rm -rf "$CFG"
out="$(cd "$APP" && "$W" 2>&1)" && code=0 || code=$?
check "open says when the config directory is gone" '[ "$code" -eq 2 ] && has "$out" "no longer exists"'
out="$(cd "$APP" && "$W" start --no-open team)"
check "start takes a name and --no-open" '[ -f "$HOME/.claude-team/skills/start/SKILL.md" ] && ! has "$out" "claude config="'
check "one line per project in the record" '[ "$(grep -c -F "$APP" "$HOME/.config/workflow-seed/projects")" -eq 1 ]'

echo change >> "$T/origin/README.md"
git -C "$T/origin" -c user.name=test -c user.email=test@example.com commit --quiet -am change
out="$("$W" upgrade)"
check "upgrade brings the new commit" 'has "$out" "Updated"'
check "version prints it" '[ "$("$W" version)" = "$(git -C "$T/origin" rev-parse --short HEAD)" ]'

out="$(cd "$HOME" && "$W" start 2>&1)" && code=0 || code=$?
check "start refuses the home folder" '[ "$code" -eq 2 ]'
out="$("$W" nonsense 2>&1)" && code=0 || code=$?
check "an unknown command shows the usage" '[ "$code" -eq 2 ] && has "$out" "usage: wseed"'

echo "$count checks, $fails failed"
[ "$fails" -eq 0 ]
