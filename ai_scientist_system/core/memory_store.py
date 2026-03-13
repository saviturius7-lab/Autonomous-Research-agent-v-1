"""Persistent JSON memory utilities with atomic writes."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


MEMORY_DIR = Path("memory")


def _path_for(name: str) -> Path:
    MEMORY_DIR.mkdir(parents=True, exist_ok=True)
    safe = name.replace(".json", "")
    return MEMORY_DIR / f"{safe}.json"


def save_memory(name: str, data: Any) -> Path:
    """Save memory data atomically to memory/<name>.json."""
    path = _path_for(name)
    tmp = path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    tmp.replace(path)
    return path


def load_memory(name: str, default: Any = None) -> Any:
    """Load memory data from memory/<name>.json, returning default if missing."""
    path = _path_for(name)
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return default
