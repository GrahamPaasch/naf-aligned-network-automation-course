from __future__ import annotations

import json
from pathlib import Path

from naf_stack.intent.models import NetworkIntent
from naf_stack.intent.store import IntentStore
from naf_stack.collector.cli import FixtureCollector, load_inventory
from naf_stack.observability.store import ObservabilityStore
from naf_stack.executor.simulated import SimulatedExecutor
from naf_stack.orchestrator.engine import EventBus, OrchestratorContext
from naf_stack.orchestrator.workflows import register_default_workflows
from naf_stack.common.types import new_run_id
from naf_stack.common.events import make_event


def seed_intent(base: Path) -> str:
    sample_path = base / "examples" / "sample_intent.json"
    intent = NetworkIntent.model_validate_json(sample_path.read_text(encoding="utf-8"))
    store = IntentStore(base / "intent.db")
    store.upsert(intent)
    return intent.id


def run_demo_plan_and_apply(base: Path, intent_id: str) -> None:
    bus = EventBus()
    ctx = OrchestratorContext(
        base_dir=base,
        bus=bus,
        intent_store=IntentStore(base / "intent.db"),
        collector=FixtureCollector(base / "examples" / "observed"),
        observability_store=ObservabilityStore(base / "observability.db"),
        executor=SimulatedExecutor(),
    )
    register_default_workflows(bus)

    plan_id = new_run_id("plan")
    bus.publish(ctx, make_event("ChangeRequested", plan_id, {"intent_id": intent_id, "action": "plan"}))
    print(f"Plan run: {plan_id}")

    apply_id = new_run_id("apply")
    bus.publish(ctx, make_event("ChangeRequested", apply_id, {"intent_id": intent_id, "action": "apply", "approved": True}))
    print(f"Apply run: {apply_id}")


def main() -> None:
    base = Path(__file__).resolve().parents[2]  # starter/naf_stack/
    intent_id = seed_intent(base)
    print(f"Seeded intent: {intent_id}")
    run_demo_plan_and_apply(base, intent_id)
    print("Done. Inspect runs/ directories for artifacts.")


if __name__ == "__main__":
    main()
