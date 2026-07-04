#!/bin/bash
# Verifier for the log-report task.
# pytest + pytest-json-ctrf are baked into the environment image (environment/Dockerfile).
# NOTE: intentionally no `set -e` — a failing pytest must still let us record reward 0.
set -uo pipefail

mkdir -p /logs/verifier

# Run the tests and emit a CTRF (Common Test Report Format) report.
pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
status=$?

# Binary reward: 1 only if every test passed, else 0.
if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

# Exit cleanly; the reward file is the source of truth for grading.
exit 0
