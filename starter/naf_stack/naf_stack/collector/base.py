from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List, Mapping

from naf_stack.common.types import Observation


@dataclass(frozen=True)
class Device:
    """Minimal inventory record.

    In real environments this would include:
    - mgmt address
    - platform / vendor
    - credentials reference
    - transport settings (ssh/netconf/rest)
    """
    device_id: str
    platform: str = "fixture"
    address: str = "fixture://"
    metadata: Mapping[str, str] | None = None


class Collector(ABC):
    """Collector block interface."""

    @abstractmethod
    def collect(self, *, run_id: str, devices: Iterable[Device], artifacts_dir: Path) -> List[Observation]:
        """Collect and normalize observations for the provided devices.

        - MUST return normalized Observation objects
        - SHOULD save raw artifacts for traceability
        """
        raise NotImplementedError

