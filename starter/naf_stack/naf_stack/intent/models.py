from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, List, Optional

from pydantic import BaseModel, Field


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Governance(BaseModel):
    owner: str = Field(..., description="Who owns this intent (team or person).")
    source: str = Field(..., description="Where it came from (git, api, form, etc).")
    created_at: datetime = Field(default_factory=utc_now)
    updated_at: datetime = Field(default_factory=utc_now)
    valid_from: Optional[datetime] = None
    valid_until: Optional[datetime] = None


class InterfaceIntent(BaseModel):
    name: str
    admin_up: bool = True
    oper_up: Optional[bool] = None  # often an expectation, not a config knob
    speed_mbps: Optional[int] = None


class DeviceIntent(BaseModel):
    device_id: str
    interfaces: List[InterfaceIntent] = Field(default_factory=list)


class NetworkIntent(BaseModel):
    id: str = Field(..., description="Unique intent identifier.")
    governance: Governance
    devices: Dict[str, DeviceIntent] = Field(default_factory=dict)

