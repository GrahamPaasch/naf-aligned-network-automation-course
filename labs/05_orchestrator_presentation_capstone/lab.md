# Lab 05 — Orchestrator + Presentation + Capstone

## Goal

Implement:

- **Orchestrator**: event-driven workflows + scheduling + traceability
- **Presentation**: API + CLI entry point with basic authz
- **Capstone**: end-to-end integration of all blocks

---

## Starting point

Work in: `starter/naf_stack/`

Key files:

- `naf_stack/orchestrator/engine.py`
- `naf_stack/orchestrator/workflows.py`
- `naf_stack/orchestrator/scheduler.py`
- `naf_stack/presentation/api.py`
- `naf_stack/presentation/cli.py`

---

## Tasks

### Task 1 — Event bus

Implement a simple event bus:

- `publish(event)`
- `subscribe(event_type, handler)`

Events to support:

- `ChangeRequested` (user initiated)
- `DriftDetected` (from Observability)
- `PlanCompleted`
- `ApplyCompleted`
- `RunFailed`

### Task 2 — Workflows

Implement two workflows:

#### Workflow A: Change request

1. Validate / fetch intent
2. Render artifacts
3. Run executor **plan**
4. Require approval (in this lab: a flag or API call)
5. Run executor **apply**
6. Trigger collector post-check
7. Persist observations + drift check
8. Mark run complete

#### Workflow B: Drift response (auto-remediate optional)

1. On drift event, create a “remediation plan”
2. Plan only by default
3. Apply only if configured and approved

### Task 3 — Scheduling

Implement a scheduler that triggers:

- nightly drift scan (or every N minutes in the lab)

### Task 4 — Presentation surface

Implement:

- FastAPI endpoints:
  - `POST /runs/plan`
  - `POST /runs/apply`
  - `GET /runs/{run_id}`
  - `GET /runs/{run_id}/artifacts`
- Simple auth:
  - API key header
  - roles: `viewer`, `operator`, `approver`

Implement a CLI wrapper for the same operations.

### Task 5 — Traceability

Every run must have:

- run_id
- timestamps
- event log
- artifact directory with subfolders per block

### Task 6 — Capstone demo

Demonstrate:

- submit intent change
- plan run
- approve
- apply run
- post-check + drift verification

---

## Definition of done

- `pytest -q` passes
- API and CLI can both trigger plan/apply
- a drift event can be generated and handled
- run artifacts are complete and navigable

---

## Stretch goals

- Replace the in-process event bus with Redis/NATS/Kafka
- Add correlation rules (multiple drift events → one incident)
- ITSM webhook integration (create ticket on drift)

