#!/usr/bin/env bash
# Onboard OpenClaw against the local llama-server endpoint and bring the
# gateway up. Run after launch_server.sh is healthy.
set -euo pipefail

PORT="${PORT:-8080}"

openclaw onboard --non-interactive --mode local \
  --auth-choice custom-api-key \
  --custom-base-url "http://localhost:${PORT}/v1" \
  --custom-model-id "qwen" --custom-provider-id "llamacpp" \
  --custom-compatibility openai --custom-api-key "llamacpp" \
  --secret-input-mode plaintext --skip-channels --skip-search \
  --skip-hooks --skip-ui --skip-health --accept-risk

openclaw config set agents.defaults.experimental.localModelLean true

pkill -f "openclaw gateway" 2>/dev/null || true
sleep 1
nohup openclaw gateway run > ~/gateway.log 2>&1 &
sleep 3
echo "Gateway starting. Recent log:"
tail -n 8 ~/gateway.log
