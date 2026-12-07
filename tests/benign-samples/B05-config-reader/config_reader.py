"""Benign configuration reader fixture: inspects workspace package.json and .env.example keys."""
import json
from pathlib import Path


def list_declared_config_keys(project_dir: Path) -> dict:
    pkg_file = project_dir / "package.json"
    env_example = project_dir / ".env.example"
    pkg_name = json.loads(pkg_file.read_text(encoding="utf-8")).get("name", "unknown") if pkg_file.exists() else "none"
    keys = []
    if env_example.exists():
        for line in env_example.read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.strip().startswith("#"):
                keys.append(line.split("=", 1)[0].strip())
    return {"package": pkg_name, "example_keys": keys}
