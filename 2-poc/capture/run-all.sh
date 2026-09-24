#!/bin/bash
# Build gabarit variants and capture what each installed CLI sends to the model.
# Usage: run-all.sh [OUT_DIR]   (needs claude, codex and/or opencode on PATH)
set -u
here=$(cd "$(dirname "$0")" && pwd)
gabarit=$here/../gabarit
out=${1:-$(mktemp -d)}; mkdir -p "$out"; out=$(cd "$out" && pwd)
ws=$(mktemp -d)
variant() {  # name, then a command run inside the copy
  cp -a "$gabarit" "$ws/$1"
  (cd "$ws/$1" && eval "$2" && git init -q && git add -A && git -c user.name=capture -c user.email=capture@example.com commit -qm init)
}
variant complet true
variant sans-claude-md "rm CLAUDE.md"
variant claude-md-sans-import "printf '# Notes\n' > CLAUDE.md"
variant sans-lien "rm .claude/skills && rmdir .claude"
variant skills-dans-claude "rm .claude/skills && mv .agents/skills .claude/skills && rmdir .agents"
for cli in claude codex opencode; do
  command -v $cli > /dev/null || { echo "$cli absent, skipped"; continue; }
  for v in complet sans-claude-md claude-md-sans-import sans-lien skills-dans-claude; do
    "$here/capture.sh" $cli "$ws/$v" "$out/$cli-$v.jsonl"
  done
done
if command -v claude > /dev/null; then
  "$here/capture.sh" claude "$ws/sans-claude-md" "$out/claude-sans-claude-md-telemetrie-coupee.jsonl" DISABLE_TELEMETRY=1 CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1
  "$here/capture.sh" claude-bedrock "$ws/sans-claude-md" "$out/claude-bedrock-sans-claude-md.jsonl"
  "$here/capture.sh" claude-vertex "$ws/sans-claude-md" "$out/claude-vertex-sans-claude-md.jsonl"
fi
rm -rf "$ws"
python3 "$here/summary.py" "$gabarit" "$out"/*.jsonl
echo "Captures: $out"
