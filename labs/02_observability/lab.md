# Lab 02 — Observability (persist + query + drift events)

## Goal

Implement **Observability**:

- persist observations historically
- query them programmatically
- generate a `DriftDetected` event when observed != intended

---

## Starting point

Work in: `starter/naf_stack/`

Key files:

- `naf_stack/observability/store.py`
- `naf_stack/observability/query.py`
- `naf_stack/observability/drift.py`
- `naf_stack/common/events.py`

---

## Tasks

### Task 1 — Persistence

Implement a simple persistence layer:

- SQLite is fine (`observability.db`)
- store:
  - run_id
  - device_id
  - timestamp
  - capability
  - source
  - payload (JSON)

### Task 2 — Query API

Implement functions:

- `latest(device_id, capability)`
- `history(device_id, capability, since, until)`
- `search(capability=None, device_id=None, contains=None)`

You can implement a “query language” as:
- a very small DSL string
- or structured query params

### Task 3 — Drift detection

Compare:

- intended state (from `examples/intended_state.yaml` or Intent API stub)
- latest observed state

Emit an event:

- type: `DriftDetected`
- includes: device_id, capability, diff summary, run_id

### Task 4 — Tests

- store and retrieve observations
- drift detector generates event when mismatch exists
- drift detector does NOT generate event when match exists

---

## Definition of done

- `pytest -q` passes
- you can run: `python -m naf_stack.observability.drift`
- drift events print as JSON and are saved as artifacts

---

## Stretch goals

- Enrichment hook: attach “known maintenance window” or “EoL date” stub
- Store “derived insights” separately (health score, error counts)
- Build a tiny FastAPI endpoint for querying observations

