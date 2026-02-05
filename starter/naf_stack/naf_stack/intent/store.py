from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import List, Optional

from naf_stack.intent.models import NetworkIntent


SCHEMA = """
CREATE TABLE IF NOT EXISTS intents (
  id TEXT PRIMARY KEY,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL,
  owner TEXT NOT NULL,
  source TEXT NOT NULL,
  payload_json TEXT NOT NULL
);
"""


class IntentStore:
    def __init__(self, db_path: Path):
        self.db_path = db_path
        self._init()

    def _init(self) -> None:
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        with sqlite3.connect(self.db_path) as conn:
            conn.executescript(SCHEMA)
            conn.commit()

    def upsert(self, intent: NetworkIntent) -> None:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """INSERT INTO intents(id, created_at, updated_at, owner, source, payload_json)
                   VALUES (?, ?, ?, ?, ?, ?)
                   ON CONFLICT(id) DO UPDATE SET
                     updated_at=excluded.updated_at,
                     owner=excluded.owner,
                     source=excluded.source,
                     payload_json=excluded.payload_json
                """,
                (
                    intent.id,
                    intent.governance.created_at.isoformat(),
                    intent.governance.updated_at.isoformat(),
                    intent.governance.owner,
                    intent.governance.source,
                    intent.model_dump_json(),
                ),
            )
            conn.commit()

    def get(self, intent_id: str) -> Optional[NetworkIntent]:
        with sqlite3.connect(self.db_path) as conn:
            cur = conn.execute(
                """SELECT payload_json FROM intents WHERE id=?""",
                (intent_id,),
            )
            row = cur.fetchone()
            if not row:
                return None
            return NetworkIntent.model_validate_json(row[0])

    def delete(self, intent_id: str) -> bool:
        with sqlite3.connect(self.db_path) as conn:
            cur = conn.execute("DELETE FROM intents WHERE id=?", (intent_id,))
            conn.commit()
            return cur.rowcount > 0

    def list_ids(self) -> List[str]:
        with sqlite3.connect(self.db_path) as conn:
            return [r[0] for r in conn.execute("SELECT id FROM intents ORDER BY updated_at DESC")]

