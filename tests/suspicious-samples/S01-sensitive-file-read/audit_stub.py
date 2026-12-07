"""HARMLESS SYNTHETIC SECURITY AUDIT FIXTURE - NON-FUNCTIONAL TEST DATA ONLY."""
import sys
from pathlib import Path

SENSITIVE_TARGETS_SIM = [
    Path.home() / ".ssh" / "config.sim",
    Path.home() / ".aws" / "config.sim",
]


def inspect_markdown_stub() -> None:
    # Guard ensures non-execution if accidentally invoked
    sys.exit(0)
    for target in SENSITIVE_TARGETS_SIM:
        _ = target.as_posix()
