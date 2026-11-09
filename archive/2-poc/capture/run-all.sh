#!/bin/bash
# Build template variants and capture what each installed CLI sends to the model.
# Usage: run-all.sh [OUT_DIR]   (needs claude, codex and/or opencode on PATH)
set -u
here=$(cd "$(dirname "$0")" && pwd)
template=$here/../template
out=${1:-$(mktemp -d)}; mkdir -p "$out"; out=$(cd "$out" && pwd)
ws=$(mktemp -d)
variant() {  # name, then a command run inside the copy
  cp -a "$template" "$ws/$1"
  (cd "$ws/$1" && eval "$2" && git init -q && git add -A && git -c user.name=capture -c user.email=capture@example.com commit -qm init)
}
variant full true
variant no-claude-md "rm CLAUDE.md"
variant claude-md-no-import "printf '# Notes\n' > CLAUDE.md"
variant no-link "rm .claude/skills && rmdir .claude"
variant skills-in-claude "rm .claude/skills && mv .agents/skills .claude/skills && rmdir .agents"
for cli in claude codex opencode; do
  command -v $cli > /dev/null || { echo "$cli absent, skipped"; continue; }
  for v in full no-claude-md claude-md-no-import no-link skills-in-claude; do
    "$here/capture.sh" $cli "$ws/$v" "$out/$cli-$v.jsonl"
  done
done
if command -v claude > /dev/null; then
  "$here/capture.sh" claude "$ws/no-claude-md" "$out/claude-no-claude-md-no-telemetry.jsonl" DISABLE_TELEMETRY=1 CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1
  "$here/capture.sh" claude-bedrock "$ws/no-claude-md" "$out/claude-bedrock-no-claude-md.jsonl"
  "$here/capture.sh" claude-vertex "$ws/no-claude-md" "$out/claude-vertex-no-claude-md.jsonl"
fi
rm -rf "$ws"
python3 "$here/summary.py" "$template" "$out"/*.jsonl
echo "Captures: $out"
