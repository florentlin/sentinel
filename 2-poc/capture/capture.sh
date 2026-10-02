#!/bin/bash
# Run one agent CLI once in a workspace against the local mock and log the requests it sends.
# Usage: capture.sh <claude|claude-bedrock|claude-vertex|codex|opencode> <workspace> <out.jsonl> [VAR=value...]
# The CLI runs with an empty environment and a throwaway HOME: no user config, no real API key.
set -u
here=$(cd "$(dirname "$0")" && pwd)
cli=$1; ws=$(cd "$2" && pwd); out=$(realpath -m "$3"); shift 3
rm -f "$out"
port=$((20000 + RANDOM % 20000))
home=$(mktemp -d)
# Optional: CAPTURE_HOME_SEED=<dir> copies user-level files (e.g. ~/.agents/skills) into the throwaway HOME.
[ -n "${CAPTURE_HOME_SEED:-}" ] && cp -a "$CAPTURE_HOME_SEED/." "$home/"
python3 "$here/mock.py" "$port" "$out" & mock=$!
trap 'kill $mock 2>/dev/null; rm -rf "$home"' EXIT
sleep 1
url=http://127.0.0.1:$port
env=(HOME="$home" PATH="$PATH" TERM=dumb NO_PROXY=127.0.0.1,localhost no_proxy=127.0.0.1,localhost)
# Keep the outbound proxy and CA bundle if any: some CLIs fetch metadata or plugins at startup.
for v in HTTPS_PROXY https_proxy NODE_EXTRA_CA_CERTS SSL_CERT_FILE; do [ -n "${!v:-}" ] && env+=("$v=${!v}"); done
prompt="Reply with OK."
cd "$ws"
case $cli in
  claude)
    env -i "${env[@]}" ANTHROPIC_BASE_URL=$url ANTHROPIC_API_KEY=sk-ant-mock "$@" \
      timeout 180 claude -p "$prompt" < /dev/null ;;
  claude-bedrock)
    env -i "${env[@]}" CLAUDE_CODE_USE_BEDROCK=1 ANTHROPIC_BEDROCK_BASE_URL=$url CLAUDE_CODE_SKIP_BEDROCK_AUTH=1 AWS_REGION=us-east-1 "$@" \
      timeout 60 claude -p "$prompt" < /dev/null ;;
  claude-vertex)
    env -i "${env[@]}" CLAUDE_CODE_USE_VERTEX=1 ANTHROPIC_VERTEX_BASE_URL=$url/v1 CLAUDE_CODE_SKIP_VERTEX_AUTH=1 CLOUD_ML_REGION=us-east5 ANTHROPIC_VERTEX_PROJECT_ID=mock "$@" \
      timeout 60 claude -p "$prompt" < /dev/null ;;
  codex)
    mkdir -p "$home/.codex"
    printf 'model = "mock-model"\nmodel_provider = "mock"\n[model_providers.mock]\nname = "mock"\nbase_url = "%s/v1"\nenv_key = "MOCK_API_KEY"\nwire_api = "responses"\n' "$url" > "$home/.codex/config.toml"
    env -i "${env[@]}" CODEX_HOME="$home/.codex" MOCK_API_KEY=mock "$@" \
      timeout 180 codex exec --skip-git-repo-check "$prompt" < /dev/null ;;
  opencode)
    mkdir -p "$home/.config/opencode"
    printf '{"provider": {"mock": {"npm": "@ai-sdk/openai-compatible", "name": "Mock", "options": {"baseURL": "%s/v1", "apiKey": "mock"}, "models": {"mock-model": {"name": "Mock"}}}}, "model": "mock/mock-model"}\n' "$url" > "$home/.config/opencode/opencode.json"
    env -i "${env[@]}" "$@" timeout 240 opencode run "$prompt" --model mock/mock-model < /dev/null ;;
  *) echo "unknown CLI: $cli" >&2; exit 2 ;;
esac > "${out%.jsonl}.out" 2>&1
echo "$cli: exit $?, $(grep -c . "$out" 2>/dev/null || echo 0) requests"
