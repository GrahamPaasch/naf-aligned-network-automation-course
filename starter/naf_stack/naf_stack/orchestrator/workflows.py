from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List

from naf_stack.common.events import Event, make_event
from naf_stack.orchestrator.engine import EventBus, OrchestratorContext, summarize_run
from naf_stack.intent.render import render_all
from naf_stack.executor.base import ExecutionTask
from naf_stack.observability.drift import detect_drift
from naf_stack.collector.cli import load_inventory


def register_default_workflows(bus: EventBus) -> None:
    bus.subscribe("ChangeRequested", handle_change_requested)
    bus.subscribe("DriftDetected", handle_drift_detected)


def handle_change_requested(ctx: OrchestratorContext, event: Event) -> None:
    """Workflow: plan/apply a change request driven by intent."""
    intent_id = event.payload.get("intent_id")
    action = event.payload.get("action", "plan")  # plan|apply
    approved = bool(event.payload.get("approved", False))

    run_id = event.run_id
    base = ctx.base_dir

    intent = ctx.intent_store.get(intent_id) if intent_id else None
    if not intent:
        ctx.bus.publish(ctx, make_event("RunFailed", run_id, {"reason": "Intent not found", "intent_id": intent_id}))
        summarize_run(base, run_id, {"ok": False, "error": "Intent not found", "intent_id": intent_id})
        return

    # Render artifacts (Intent block)
    render_dir = render_all(base_dir=base, run_id=run_id, intent=intent)

    # Plan/apply per device (Executor block)
    exec_results: List[Dict[str, Any]] = []
    for dev_id in intent.devices.keys():
        task = ExecutionTask(
            run_id=run_id,
            device_id=dev_id,
            desired_config_path=render_dir / f"{dev_id}.cfg",
            current_state_root=base / "examples" / "device_state",
            failure_injection=bool(event.payload.get("inject_failure", False)),
        )
        if action == "apply":
            if not approved:
                ctx.bus.publish(ctx, make_event("RunFailed", run_id, {"reason": "Apply requires approval"}))
                summarize_run(base, run_id, {"ok": False, "error": "Apply requires approval"})
                return
            res = ctx.executor.apply(task, artifacts_dir=base)
            exec_results.append(res.__dict__)
            if not res.success:
                ctx.bus.publish(ctx, make_event("RunFailed", run_id, {"reason": res.error or "apply failed"}))
                summarize_run(base, run_id, {"ok": False, "error": res.error or "apply failed", "executor": exec_results})
                return
        else:
            res = ctx.executor.plan(task, artifacts_dir=base)
            exec_results.append(res.__dict__)
            if not res.success:
                ctx.bus.publish(ctx, make_event("RunFailed", run_id, {"reason": res.error or "plan failed"}))
                summarize_run(base, run_id, {"ok": False, "error": res.error or "plan failed", "executor": exec_results})
                return

    # If apply, do post-collection + persistence + drift check
    drift_events: List[Dict[str, Any]] = []
    if action == "apply":
        devices = load_inventory(base / "examples" / "inventory.yaml")
        observations = ctx.collector.collect(run_id=run_id, devices=devices, artifacts_dir=base)
        ctx.observability_store.put_many(run_id=run_id, observations=observations)

        for dev_id in intent.devices.keys():
            evts, _diffs = detect_drift(base_dir=base, run_id=run_id, store=ctx.observability_store, device_id=dev_id)
            for e in evts:
                drift_events.append(e.to_dict())
                ctx.bus.publish(ctx, e)

        ctx.bus.publish(ctx, make_event("ApplyCompleted", run_id, {"intent_id": intent_id, "devices": list(intent.devices.keys())}))
        summarize_run(base, run_id, {"ok": True, "mode": "apply", "intent_id": intent_id, "executor": exec_results, "drift_events": drift_events})
        return

    # Plan completed
    ctx.bus.publish(ctx, make_event("PlanCompleted", run_id, {"intent_id": intent_id, "devices": list(intent.devices.keys())}))
    summarize_run(base, run_id, {"ok": True, "mode": "plan", "intent_id": intent_id, "executor": exec_results})


def handle_drift_detected(ctx: OrchestratorContext, event: Event) -> None:
    """Workflow: respond to drift.

    Course default behavior:
    - log it
    - do NOT auto-remediate by default
    """
    # A real orchestrator might:
    # - correlate multiple drift events
    # - open an ITSM ticket
    # - create a remediation plan
    _ = ctx  # unused for now
    _ = event

