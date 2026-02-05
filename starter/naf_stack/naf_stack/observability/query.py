from __future__ import annotations

import json
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional


def search(
    *,
    db_path: Path,
    device_id: Optional[str] = None,
    capability: Optional[str] = None,
    contains: Optional[str] = None,
    limit: int = 50,
) -> List[Dict[str, Any]]:
    """Very small query helper.

    This is NOT meant to be your final query language.
    It exists so students can experience query-as-a-feature early.
    """
    clauses = []
    params: List[Any] = []
    if device_id:
        clauses.append("device_id=?")
        params.append(device_id)
    if capability:
        clauses.append("capability=?")
        params.append(capability)

    q = "SELECT run_id, device_id, ts, capability, source, payload_json FROM observations"
    if clauses:
        q += " WHERE " + " AND ".join(clauses)
    q += " ORDER BY ts DESC"
    q += " LIMIT ?"
    params.append(limit)

    rows: List[Dict[str, Any]] = []
    with sqlite3.connect(db_path) as conn:
        for run_id, dev, ts, cap, src, payload in conn.execute(q, params):
            if contains and contains not in payload:
                continue
            rows.append(
                {
                    "run_id": run_id,
                    "device_id": dev,
                    "timestamp": ts,
                    "capability": cap,
                    "source": src,
                    "payload": json.loads(payload),
                }
            )
    return rows

