from __future__ import annotations

import time
from pathlib import Path
from typing import Iterable, List

from naf_stack.common.events import make_event
from naf_stack.common.types import new_run_id
from naf_stack.collector.cli import load_inventory
from naf_stack.observability.drift import detect_drift
from naf_stack.orchestrator.engine import OrchestratorContext


def drift_scan_once(ctx: OrchestratorContext, *, devices: Iterable[str]) -> str:
    """Run collector → store → drift detection for the given devices."""
    run_id = new_run_id("scan")
    base = ctx.base_dir

    inv = load_inventory(base / "examples" / "inventory.yaml")
    observations = ctx.collector.collect(run_id=run_id, devices=inv, artifacts_dir=base)
    ctx.observability_store.put_many(run_id=run_id, observations=observations)

    for dev_id in devices:
        evts, _ = detect_drift(base_dir=base, run_id=run_id, store=ctx.observability_store, device_id=dev_id)
        for e in evts:
            ctx.bus.publish(ctx, e)

    return run_id


def run_scheduler(ctx: OrchestratorContext, *, interval_seconds: int = 300, iterations: int = 3) -> None:
    """Simple scheduler loop (course default)."""
    devices = [d.device_id for d in load_inventory(ctx.base_dir / "examples" / "inventory.yaml")]
    for _ in range(iterations):
        run_id = drift_scan_once(ctx, devices=devices)
        print(f"Scheduled drift scan completed: {run_id}")
        time.sleep(interval_seconds)

