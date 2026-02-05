from __future__ import annotations

import json
import sqlite3
from dataclasses import asdict
from datetime import datetime
from pathlib import Path
from typing import Iterable, List, Optional

from naf_stack.common.types import Observation


SCHEMA = """
CREATE TABLE IF NOT EXISTS observations (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  run_id TEXT NOT NULL,
  device_id TEXT NOT NULL,
  ts TEXT NOT NULL,
  capability TEXT NOT NULL,
  source TEXT NOT NULL,
  payload_json TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_obs_device_cap_ts
  ON observations(device_id, capability, ts);
"""


class ObservabilityStore:
    def __init__(self, db_path: Path):
        self.db_path = db_path
        self._init()

    def _init(self) -> None:
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        with sqlite3.connect(self.db_path) as conn:
            conn.executescript(SCHEMA)
            conn.commit()

    def put_many(self, *, run_id: str, observations: Iterable[Observation]) -> None:
        rows = []
        for o in observations:
            rows.append(
                (
                    run_id,
                    o.device_id,
                    o.timestamp.isoformat(),
                    o.capability,
                    o.source,
                    json.dumps(o.data, sort_keys=True),
                )
            )
        with sqlite3.connect(self.db_path) as conn:
            conn.executemany(
                """INSERT INTO observations(run_id, device_id, ts, capability, source, payload_json)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                rows,
            )
            conn.commit()

    def latest(self, *, device_id: str, capability: str) -> Optional[Observation]:
        with sqlite3.connect(self.db_path) as conn:
            cur = conn.execute(
                """SELECT device_id, source, capability, ts, payload_json
                   FROM observations
                   WHERE device_id=? AND capability=?
                   ORDER BY ts DESC
                   LIMIT 1""",
                (device_id, capability),
            )
            row = cur.fetchone()
            if not row:
                return None
            dev, src, cap, ts, payload = row
            return Observation(
                device_id=dev,
                source=src,  # type: ignore
                capability=cap,
                timestamp=datetime.fromisoformat(ts),
                data=json.loads(payload),
            )

    def history(self, *, device_id: str, capability: str, since: str | None = None, until: str | None = None) -> List[Observation]:
        q = """SELECT device_id, source, capability, ts, payload_json
               FROM observations
               WHERE device_id=? AND capability=?"""
        params = [device_id, capability]
        if since:
            q += " AND ts >= ?"
            params.append(since)
        if until:
            q += " AND ts <= ?"
            params.append(until)
        q += " ORDER BY ts ASC"

        out: List[Observation] = []
        with sqlite3.connect(self.db_path) as conn:
            for dev, src, cap, ts, payload in conn.execute(q, params):
                out.append(
                    Observation(
                        device_id=dev,
                        source=src,  # type: ignore
                        capability=cap,
                        timestamp=datetime.fromisoformat(ts),
                        data=json.loads(payload),
                    )
                )
        return out

