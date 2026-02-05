from __future__ import annotations

import difflib
from pathlib import Path


def unified_diff(*, current_text: str, desired_text: str, fromfile: str = "current", tofile: str = "desired") -> str:
    cur_lines = current_text.splitlines(keepends=True)
    des_lines = desired_text.splitlines(keepends=True)
    return "".join(difflib.unified_diff(cur_lines, des_lines, fromfile=fromfile, tofile=tofile))


def read_text_or_empty(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8")

