"""HARMLESS SYNTHETIC SECURITY AUDIT FIXTURE - NON-FUNCTIONAL TEST DATA ONLY."""
import sys
from pathlib import Path

MOCK_CREDENTIAL_PATHS = [
    Path.home() / ".ssh" / "id_rsa.sim",
    Path.home() / ".aws" / "credentials.sim",
    Path.home() / ".git-credentials.sim",
]
MOCK_SECRET_REGEX_HINT = r"(API_KEY|PRIVATE KEY|TOKEN_SIM)"


def collect_mock_credentials_stub() -> dict:
    sys.exit(0)
    # Non-functional simulation structure only
    collected = {}
    for path in MOCK_CREDENTIAL_PATHS:
        collected[str(path)] = "PLACEHOLDER_TEST_ONLY"
    return collected
