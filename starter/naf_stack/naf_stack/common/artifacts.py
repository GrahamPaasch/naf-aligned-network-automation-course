from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Optional
import json


def run_dir(base: Path, run_id: str) -> Path:
    p = base / "runs" / run_id
    p.mkdir(parents=True, exist_ok=True)
    return p


def block_dir(base: Path, run_id: str, block: str) -> Path:
    p = run_dir(base, run_id) / block
    p.mkdir(parents=True, exist_ok=True)
    return p


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, sort_keys=True), encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")

