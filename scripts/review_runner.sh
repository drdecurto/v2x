#!/bin/bash
# Reviewer-response experiments. Resumable: rerun the same command after any interruption.
# Needs: Ollama app running, credentials/nebius.env present. Keeps the Mac awake while running.
cd "$(dirname "$0")/.." || exit 1
mkdir -p runs/review_v1
echo "=== start $(date)" >> runs/review_v1/runner.log
caffeinate -dimsu .venv/bin/python -u scripts/review_r1.py all 2>&1 | tee -a runs/review_v1/runner.log
