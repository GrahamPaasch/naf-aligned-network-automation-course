# Lab 03 — Intent (model + CRUD API + rendering)

## Goal

Implement **Intent**:

- structured desired state model
- CRUD operations
- documented API
- renderer that outputs configuration artifacts

---

## Starting point

Work in: `starter/naf_stack/`

Key files:

- `naf_stack/intent/models.py`
- `naf_stack/intent/store.py`
- `naf_stack/intent/api.py`
- `naf_stack/intent/render.py`

---

## Tasks

### Task 1 — Define an intent schema

Implement a minimal but realistic schema:

- `ServiceIntent` (e.g., "site connectivity" or "VLAN service")
- `DeviceIntent` (device-specific derived view)
- Governance metadata:
  - `owner`
  - `source`
  - `created_at`, `updated_at`
  - `valid_from`, `valid_until` (optional)

Use Pydantic (recommended) or dataclasses + manual validation.

### Task 2 — CRUD

Implement:

- create
- read (by id)
- list
- update
- delete

Backed by:
- SQLite
- or YAML + git-backed storage (bonus)

### Task 3 — API surface

Expose endpoints (FastAPI suggested):

- `POST /intent`
- `GET /intent/{id}`
- `GET /intent`
- `PUT /intent/{id}`
- `DELETE /intent/{id}`

### Task 4 — Rendering

Create a renderer that takes Intent and produces artifacts:

- vendor-neutral intermediate representation (IR)
- per-vendor config fragments (Jinja2 templates are fine)

Save artifacts under:

`runs/<run_id>/intent/`

### Task 5 — Tests

- validation catches bad data
- CRUD works
- renderer produces stable output

---

## Definition of done

- `pytest -q` passes
- `uvicorn naf_stack.intent.api:app --reload` runs
- OpenAPI docs show the endpoints and schemas
- artifacts are generated from a sample intent

---

## Stretch goals

- Versioned access (return intent as of a timestamp)
- Transaction: update intent + regenerate artifacts atomically
- Multiple data sources: merge “IPAM” YAML + “Service catalog” YAML

