from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import Any, Dict, Literal, Optional
import json
import secrets


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def new_event_id(prefix: str = "evt") -> str:
    ts = utc_now().strftime("%Y-%m-%dT%H-%M-%SZ")
    suffix = secrets.token_hex(3)
    return f"{prefix}-{ts}-{suffix}"


EventType = Literal[
    "ChangeRequested",
    "ApprovalGranted",
    "PlanCompleted",
    "ApplyCompleted",
    "DriftDetected",
    "RunFailed",
]


@dataclass(frozen=True)
class Event:
    id: str
    type: EventType
    timestamp: datetime
    run_id: str
    payload: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        d = asdict(self)
        # datetime -> isoformat
        d["timestamp"] = self.timestamp.isoformat()
        return d

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), sort_keys=True)


def make_event(event_type: EventType, run_id: str, payload: Dict[str, Any]) -> Event:
    return Event(
        id=new_event_id(),
        type=event_type,
        timestamp=utc_now(),
        run_id=run_id,
        payload=payload,
    )

