#!/usr/bin/env bash
# Launch llama.cpp on the AMD Developer Cloud GPU instance.
# Adjust MODEL_PATH and CTX_SIZE to your chosen quantization.
set -euo pipefail

MODEL_PATH="${MODEL_PATH:-/models/Qwen3.6-35B-A3B-UD-Q6_K.gguf}"
CTX_SIZE="${CTX_SIZE:-32768}"
PORT="${PORT:-8080}"

rocm-smi

llama-server \
  -m "$MODEL_PATH" \
  -ngl 999 \
  --host 0.0.0.0 \
  --port "$PORT" \
  --ctx-size "$CTX_SIZE"
