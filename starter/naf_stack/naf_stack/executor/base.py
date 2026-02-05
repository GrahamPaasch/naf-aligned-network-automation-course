from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from naf_stack.common.types import ApplyResult, PlanResult


@dataclass(frozen=True)
class ExecutionTask:
    """A unit of work for the Executor.

    For the course, this is “apply this rendered config to this device”.
    """
    run_id: str
    device_id: str
    desired_config_path: Path
    current_state_root: Path  # where simulated device state files live
    failure_injection: bool = False  # used to test rollback


class Executor(ABC):
    @abstractmethod
    def plan(self, task: ExecutionTask, *, artifacts_dir: Path) -> PlanResult:
        raise NotImplementedError

    @abstractmethod
    def apply(self, task: ExecutionTask, *, artifacts_dir: Path) -> ApplyResult:
        raise NotImplementedError

