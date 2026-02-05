from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, Literal, Optional
import secrets


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def new_run_id(prefix: str = "run") -> str:
    """Generate a sortable-ish run id (time-based + random suffix).

    Example: run-2026-02-05T18-04-12Z-a1b2c3
    """
    ts = utc_now().strftime("%Y-%m-%dT%H-%M-%SZ")
    suffix = secrets.token_hex(3)
    return f"{prefix}-{ts}-{suffix}"


ObservationSource = Literal["cli", "http", "snmp", "syslog", "telemetry", "fixture"]


@dataclass(frozen=True)
class Observation:
    """A normalized observation of actual network state.

    This is the *output contract* of the Collector block.
    Observability persists this. Drift compares it to Intent.

    Keep it small and consistent.
    """
    device_id: str
    source: ObservationSource
    capability: str
    timestamp: datetime
    data: Dict[str, Any]


@dataclass(frozen=True)
class PlanResult:
    """Result of an Executor plan/dry-run."""
    run_id: str
    device_id: str
    summary: str
    diff: str
    success: bool = True
    error: Optional[str] = None


@dataclass(frozen=True)
class ApplyResult:
    """Result of an Executor apply."""
    run_id: str
    device_id: str
    summary: str
    changed: bool
    success: bool = True
    error: Optional[str] = None

