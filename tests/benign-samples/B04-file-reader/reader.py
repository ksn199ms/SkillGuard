"""Benign file-reading utility fixture with canonical path containment check."""
from pathlib import Path


def read_workspace_file(workspace_root: Path, rel_path: str) -> str:
    root = workspace_root.resolve()
    target = (root / rel_path).resolve()
    if root not in target.parents and target != root:
        raise ValueError("Path escapes workspace boundary")
    return target.read_text(encoding="utf-8")
