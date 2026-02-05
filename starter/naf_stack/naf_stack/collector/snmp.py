"""Optional extension: SNMP collector (fixture-based for the course).

NAF Collector mentions SNMP as a typical protocol to capture metrics/state.

For this course, start by reading JSON fixtures that represent SNMP results.
"""

from __future__ import annotations

from pathlib import Path
from typing import Iterable, List

from naf_stack.collector.base import Collector, Device
from naf_stack.common.types import Observation


class SnmpCollector(Collector):
    def __init__(self, fixtures_root: Path):
        self.fixtures_root = fixtures_root

    def collect(self, *, run_id: str, devices: Iterable[Device], artifacts_dir: Path) -> List[Observation]:
        raise NotImplementedError("TODO: implement SNMP fixture collector as a stretch goal")

