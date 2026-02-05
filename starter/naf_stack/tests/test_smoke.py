from __future__ import annotations

from pathlib import Path
import shutil
import json

import pytest

from naf_stack.common.types import new_run_id
from naf_stack.collector.cli import FixtureCollector, load_inventory
from naf_stack.observability.store import ObservabilityStore
from naf_stack.intent.models import NetworkIntent
from naf_stack.intent.store import IntentStore
from naf_stack.executor.simulated import SimulatedExecutor
from naf_stack.executor.base import ExecutionTask
from naf_stack.orchestrator.engine import EventBus, OrchestratorContext
from naf_stack.orchestrator.workflows import register_default_workflows
from naf_stack.common.events import make_event


def repo_base() -> Path:
    # tests/ -> naf_stack/ (project root)
    return Path(__file__).resolve().parents[1]


def test_run_id_format():
    rid = new_run_id("t")
    assert rid.startswith("t-")


def test_fixture_collector_collects(tmp_path: Path):
    base = repo_base()
    inv = load_inventory(base / "examples" / "inventory.yaml")
    col = FixtureCollector(base / "examples" / "observed")
    run_id = new_run_id("collect")
    obs = col.collect(run_id=run_id, devices=inv, artifacts_dir=tmp_path)
    assert len(obs) >= 2
    assert any(o.capability == "facts" for o in obs)
    assert any(o.capability == "interfaces" for o in obs)


def test_observability_store_roundtrip(tmp_path: Path):
    base = repo_base()
    inv = load_inventory(base / "examples" / "inventory.yaml")
    col = FixtureCollector(base / "examples" / "observed")
    obs = col.collect(run_id="r", devices=inv, artifacts_dir=tmp_path)

    store = ObservabilityStore(tmp_path / "obs.db")
    store.put_many(run_id="r", observations=obs)

    latest = store.latest(device_id="r1", capability="facts")
    assert latest is not None
    assert latest.data["hostname"] == "r1"


def test_intent_store_roundtrip(tmp_path: Path):
    store = IntentStore(tmp_path / "intent.db")
    intent = NetworkIntent.model_validate(
        {
            "id": "i1",
            "governance": {"owner": "me", "source": "test"},
            "devices": {"r1": {"device_id": "r1", "interfaces": [{"name": "eth0", "admin_up": True, "speed_mbps": 1000}]}},
        }
    )
    store.upsert(intent)
    got = store.get("i1")
    assert got is not None
    assert got.id == "i1"
    assert "r1" in got.devices


def test_simulated_executor_idempotent(tmp_path: Path):
    state_root = tmp_path / "state"
    state_root.mkdir()
    cur = state_root / "r1.cfg"
    cur.write_text("# device: r1\ninterface eth0\n  admin down\n", encoding="utf-8")

    desired = tmp_path / "desired.cfg"
    desired.write_text("# device: r1\ninterface eth0\n  admin up\n", encoding="utf-8")

    ex = SimulatedExecutor()
    run_id = "x"
    task = ExecutionTask(run_id=run_id, device_id="r1", desired_config_path=desired, current_state_root=state_root)

    plan = ex.plan(task, artifacts_dir=tmp_path)
    assert plan.success
    assert "admin" in plan.diff

    apply1 = ex.apply(task, artifacts_dir=tmp_path)
    assert apply1.success
    assert apply1.changed

    apply2 = ex.apply(task, artifacts_dir=tmp_path)
    assert apply2.success
    assert apply2.changed is False


def test_orchestrator_plan_creates_summary(tmp_path: Path):
    # Build a minimal "course base dir" in tmp
    base_src = repo_base() / "examples"
    base_dst = tmp_path / "examples"
    shutil.copytree(base_src, base_dst)

    # also need empty runs dir
    (tmp_path / "runs").mkdir()

    # seed intent store with sample
    store = IntentStore(tmp_path / "intent.db")
    sample = json.loads((base_dst / "sample_intent.json").read_text(encoding="utf-8"))
    intent = NetworkIntent.model_validate(sample)
    store.upsert(intent)

    bus = EventBus()
    ctx = OrchestratorContext(
        base_dir=tmp_path,
        bus=bus,
        intent_store=store,
        collector=FixtureCollector(base_dst / "observed"),
        observability_store=ObservabilityStore(tmp_path / "observability.db"),
        executor=SimulatedExecutor(),
    )
    register_default_workflows(bus)

    run_id = "plan-test"
    bus.publish(ctx, make_event("ChangeRequested", run_id, {"intent_id": intent.id, "action": "plan"}))

    summary = tmp_path / "runs" / run_id / "summary.json"
    assert summary.exists()

