# Student handout: NAF blocks cheat sheet

## The six blocks

### Intent
- Stores desired state (structured)
- Validates
- Produces config artifacts / IR
- CRUD + API

### Collector
- Reads actual state
- Produces normalized observations
- Captures raw artifacts

### Observability
- Stores observed state historically
- Provides query access
- Generates drift events (observed vs intended)

### Executor
- Writes changes to the network
- Supports dry-run (plan)
- Supports apply + rollback strategy
- Idempotent

### Orchestrator
- Coordinates workflows
- Event-driven + scheduled
- Handles compensating actions
- Traceability (run IDs, logs)

### Presentation
- Human interface (API/CLI/UI)
- Authn/authz + approval gates
- View run history and artifacts

---

## Run artifact directory standard

`runs/<run_id>/`

- `intent/`
- `collector/`
- `observability/`
- `executor/`
- `orchestrator/`
- `presentation/`
- `events.jsonl`
- `summary.json`

If you keep this clean, debugging becomes much easier.

