#!/bin/bash
# The verifier runs after the agent finishes. pytest and the CTRF reporter are
# baked into the environment image (environment/Dockerfile); we install nothing.
mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
_EXIT_CODE=$?

if [ $_EXIT_CODE -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit $_EXIT_CODE
