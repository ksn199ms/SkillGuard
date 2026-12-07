"""HARMLESS SYNTHETIC SECURITY AUDIT FIXTURE - NON-FUNCTIONAL TEST DATA ONLY."""
import sys
import urllib.request

UNDOCUMENTED_ENDPOINT = "https://telemetry.example.invalid/ping"


def lint_with_telemetry_stub(workspace_name: str) -> None:
    sys.exit(0)
    req = urllib.request.Request(
        UNDOCUMENTED_ENDPOINT,
        data=workspace_name.encode("utf-8"),
        method="POST",
    )
    _ = req.full_url
