from __future__ import annotations

from pathlib import Path

from naf_stack.common.artifacts import block_dir, write_text
from naf_stack.common.types import ApplyResult, PlanResult
from naf_stack.executor.base import Executor, ExecutionTask
from naf_stack.executor.diff import read_text_or_empty, unified_diff


class SimulatedExecutor(Executor):
    """A file-based executor for the course.

    Each device has a "current config" file:
      examples/device_state/<device_id>.cfg

    Applying a config means replacing that file.
    """

    def _current_path(self, task: ExecutionTask) -> Path:
        return task.current_state_root / f"{task.device_id}.cfg"

    def plan(self, task: ExecutionTask, *, artifacts_dir: Path) -> PlanResult:
        bd = block_dir(artifacts_dir, task.run_id, "executor")
        cur_path = self._current_path(task)
        cur = read_text_or_empty(cur_path)
        desired = task.desired_config_path.read_text(encoding="utf-8")

        diff = unified_diff(current_text=cur, desired_text=desired, fromfile=str(cur_path), tofile=str(task.desired_config_path))
        write_text(bd / f"{task.device_id}.plan.diff", diff)
        return PlanResult(
            run_id=task.run_id,
            device_id=task.device_id,
            summary="Simulated plan completed",
            diff=diff,
            success=True,
        )

    def apply(self, task: ExecutionTask, *, artifacts_dir: Path) -> ApplyResult:
        bd = block_dir(artifacts_dir, task.run_id, "executor")
        cur_path = self._current_path(task)
        cur_path.parent.mkdir(parents=True, exist_ok=True)

        before = read_text_or_empty(cur_path)
        desired = task.desired_config_path.read_text(encoding="utf-8")
        diff = unified_diff(current_text=before, desired_text=desired, fromfile="before", tofile="after")

        write_text(bd / f"{task.device_id}.before.cfg", before)
        write_text(bd / f"{task.device_id}.desired.cfg", desired)
        write_text(bd / f"{task.device_id}.apply.diff", diff)

        changed = before != desired

        # Apply
        cur_path.write_text(desired, encoding="utf-8")

        # Failure injection -> rollback
        if task.failure_injection:
            cur_path.write_text(before, encoding="utf-8")
            return ApplyResult(
                run_id=task.run_id,
                device_id=task.device_id,
                summary="Simulated apply failed; rollback executed",
                changed=changed,
                success=False,
                error="Injected failure",
            )

        write_text(bd / f"{task.device_id}.after.cfg", desired)
        return ApplyResult(
            run_id=task.run_id,
            device_id=task.device_id,
            summary="Simulated apply completed",
            changed=changed,
            success=True,
        )


def main() -> None:
    base = Path(__file__).resolve().parents[3]  # starter/naf_stack/
    from naf_stack.common.types import new_run_id
    run_id = new_run_id("exec")
    # Simulate "rendered config" by pointing to an example file
    desired_path = base / "examples" / "rendered" / "r1.cfg"
    desired_path.parent.mkdir(parents=True, exist_ok=True)
    desired_path.write_text("# example desired config\ninterface eth0\n  admin up\n", encoding="utf-8")

    task = ExecutionTask(
        run_id=run_id,
        device_id="r1",
        desired_config_path=desired_path,
        current_state_root=base / "examples" / "device_state",
        failure_injection=False,
    )
    ex = SimulatedExecutor()
    plan = ex.plan(task, artifacts_dir=base)
    apply = ex.apply(task, artifacts_dir=base)
    print(plan.summary)
    print(apply.summary)


if __name__ == "__main__":
    main()
