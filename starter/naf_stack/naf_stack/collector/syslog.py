"""Optional extension: syslog parser.

For NAF Collector, syslog is a common way to collect log signals.
In this course, parse a syslog file fixture into structured observations.
"""

from __future__ import annotations

from pathlib import Path
from typing import List

from naf_stack.common.types import Observation


def parse_syslog(*, device_id: str, syslog_text: str) -> List[Observation]:
    raise NotImplementedError("TODO: implement in Day 1 stretch goal")
