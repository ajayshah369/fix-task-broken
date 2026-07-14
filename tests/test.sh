#!/bin/bash
# pytest and pytest-json-ctrf are baked into the environment image
# (see environment/Dockerfile), so the verifier runs without network access.
#
# Do NOT use `set -e`: a failing pytest must still fall through so we can
# record reward 0 instead of aborting the script.

mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
rc=$?

if [ "$rc" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
