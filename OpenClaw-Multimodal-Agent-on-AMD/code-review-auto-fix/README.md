# Multi-Agent Code Review & Auto-Fix System - OpenClaw on AMD ROCm

A coordinator/reviewer/fixer agent pipeline (OpenClaw) running local inference
(Qwen3.6-35B via llama.cpp) on an AMD ROCm GPU. Closes the loop from code
review to remediation with no human in the middle, verified against a
two-gate script, then generalized via a packaged skill to a second unseen repo.

Full build guide / architecture reference:
https://claude.ai/code/artifact/e9f2acac-77da-4384-bf1b-cfdf1f90859f

## Status

- [ ] Phase A — inference backend + agent runtime online
- [x] Phase B — target repo + two-gate verify.py written
- [ ] Phase C — coordinator + reviewer agents wired up
- [ ] Phase D — fixer agent closes the loop
- [ ] Phase E — skill packaged + generalization test passed
- [ ] Phase F — metrics logged, README/architecture doc written

## Layout

```
docs/            architecture notes
notebooks/       one notebook per build stage
agents/          IDENTITY.md / SOUL.md / AGENTS.md / SKILL.md content
target-repos/    demo-primary (seeded bugs) + demo-unseen (generalization test)
scripts/         setup / launch scripts for the inference backend + gateway
runs/            per-run eval logs (time-to-green, iterations, token cost)
```
