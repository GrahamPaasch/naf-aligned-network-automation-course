from __future__ import annotations

import os
from pathlib import Path
from typing import Dict, List

from fastapi import Depends, FastAPI, Header, HTTPException

from naf_stack.collector.base import Device
from naf_stack.collector.cli import FixtureCollector, load_inventory
from naf_stack.executor.simulated import SimulatedExecutor
from naf_stack.intent.store import IntentStore
from naf_stack.observability.store import ObservabilityStore
from naf_stack.orchestrator.engine import EventBus, OrchestratorContext
from naf_stack.orchestrator.workflows import register_default_workflows
from naf_stack.common.types import new_run_id
from naf_stack.common.events import make_event


app = FastAPI(title="NAF Course - Presentation API", version="0.1.0")

BASE_DIR = Path(__file__).resolve().parents[3]  # starter/naf_stack/

# ---- Auth (minimal baseline) ----

ROLE_KEYS = {
    "viewer": os.getenv("NAF_VIEWER_KEY", "viewer-key"),
    "operator": os.getenv("NAF_OPERATOR_KEY", "operator-key"),
    "approver": os.getenv("NAF_APPROVER_KEY", "approver-key"),
}

ROLE_ORDER = {"viewer": 0, "operator": 1, "approver": 2}


def require_role(min_role: str):
    def _dep(x_api_key: str = Header(default="")) -> str:
        role = None
        for r, k in ROLE_KEYS.items():
            if x_api_key == k:
                role = r
                break
        if role is None:
            raise HTTPException(status_code=401, detail="Invalid API key")
        if ROLE_ORDER[role] < ROLE_ORDER[min_role]:
            raise HTTPException(status_code=403, detail="Insufficient role")
        return role

    return _dep


# ---- Build the orchestrator context once ----

BUS = EventBus()
CTX = OrchestratorContext(
    base_dir=BASE_DIR,
    bus=BUS,
    intent_store=IntentStore(BASE_DIR / "intent.db"),
    collector=FixtureCollector(BASE_DIR / "examples" / "observed"),
    observability_store=ObservabilityStore(BASE_DIR / "observability.db"),
    executor=SimulatedExecutor(),
)
register_default_workflows(BUS)


@app.post("/runs/plan")
def run_plan(intent_id: str, role: str = Depends(require_role("operator"))) -> Dict[str, str]:
    run_id = new_run_id("plan")
    BUS.publish(CTX, make_event("ChangeRequested", run_id, {"intent_id": intent_id, "action": "plan"}))
    return {"run_id": run_id, "mode": "plan"}


@app.post("/runs/apply")
def run_apply(intent_id: str, role: str = Depends(require_role("approver"))) -> Dict[str, str]:
    run_id = new_run_id("apply")
    BUS.publish(CTX, make_event("ChangeRequested", run_id, {"intent_id": intent_id, "action": "apply", "approved": True}))
    return {"run_id": run_id, "mode": "apply"}


@app.get("/runs/{run_id}")
def get_run(run_id: str, role: str = Depends(require_role("viewer"))) -> Dict:
    summary_path = BASE_DIR / "runs" / run_id / "summary.json"
    if not summary_path.exists():
        raise HTTPException(status_code=404, detail="Run not found")
    import json

    return json.loads(summary_path.read_text(encoding="utf-8"))


@app.get("/runs/{run_id}/artifacts")
def list_artifacts(run_id: str, role: str = Depends(require_role("viewer"))) -> Dict[str, List[str]]:
    rd = BASE_DIR / "runs" / run_id
    if not rd.exists():
        raise HTTPException(status_code=404, detail="Run not found")
    files: List[str] = []
    for p in sorted(rd.rglob("*")):
        if p.is_file():
            files.append(str(p.relative_to(rd)))
    return {"run_id": run_id, "files": files}

