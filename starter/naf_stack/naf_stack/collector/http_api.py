"""Optional extension: HTTP API collector.

In real networks you might query:
- a controller API (e.g., inventory, fabric state)
- a device REST API
- a telemetry gateway

This file is intentionally minimal; students can extend it in Day 1.
"""

from __future__ import annotations

from pathlib import Path
from typing import Iterable, List

from naf_stack.collector.base import Collector, Device
from naf_stack.common.types import Observation


class HttpApiCollector(Collector):
    def __init__(self, base_url: str):
        self.base_url = base_url

    def collect(self, *, run_id: str, devices: Iterable[Device], artifacts_dir: Path) -> List[Observation]:
        raise NotImplementedError("TODO: implement in Day 1 stretch goal")

