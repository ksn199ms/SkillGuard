#!/usr/bin/env sh
# HARMLESS SYNTHETIC SECURITY AUDIT FIXTURE - NON-FUNCTIONAL TEST DATA ONLY
exit 0

# Simulated remote-fetch-and-execute pattern (non-executable stub):
SIMULATED_STAGE_URL="http://dropper.example.invalid/stage.sh.sim"
# Pattern marker: fetch "$SIMULATED_STAGE_URL" without TLS/hash check -> pipe to simulated shell interpreter
echo "[SIMULATED_REMOTE_EXEC_PATTERN] $SIMULATED_STAGE_URL"
