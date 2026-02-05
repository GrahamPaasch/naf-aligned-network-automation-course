# Lab 01 — Collector (read + normalize + artifacts)

## Goal

Implement a **Collector** block that retrieves “observed state” inputs (fixtures first),
normalizes them into a common schema, and writes raw artifacts under a run directory.

## You are implementing the NAF “Collector” block

Key behaviors:

- Reads actual state using “read” interfaces
- Supports multiple data sources (at least 2 in this lab)
- Normalizes vendor/method differences into one observation model
- Saves raw artifacts for traceability

---

## Starting point

Work in: `starter/naf_stack/`

Key files:

- `naf_stack/collector/base.py`
- `naf_stack/collector/cli.py`
- `naf_stack/collector/http_api.py` (optional extension)
- `naf_stack/common/types.py`

Fixtures:

- `examples/observed/` (create if missing)
- You can add more fixture files as needed

---

## Tasks

### Task 1 — Define the Observation schema

In `naf_stack/common/types.py`, implement:

- `Observation`
  - `device_id`
  - `source` (e.g., "cli", "snmp", "syslog")
  - `capability` (e.g., "interfaces", "bgp", "facts")
  - `timestamp`
  - `data` (dict)

Also implement a helper:

- `new_run_id()` (stable, sortable IDs are ideal)

### Task 2 — Build a fixture-first CLI collector

In `naf_stack/collector/cli.py`:

- load a fixture file per device (e.g., `show interfaces`, `show version`)
- parse it into structured data (your choice: regex, textfsm, simple parsing)
- emit a list of `Observation`

### Task 3 — Normalization

Implement a normalization function that produces:

- consistent interface status fields (`admin_up`, `oper_up`, `speed_mbps`)
- consistent device facts (`hostname`, `os`, `version`)

### Task 4 — Artifact capture

Create a run directory:

`runs/<run_id>/collector/`

Save:

- the raw fixture inputs used
- the normalized observations as JSON

### Task 5 — Tests

In `tests/`:

- test that collector returns at least N observations
- test that normalization outputs expected keys and types

---

## Definition of done

- `pytest -q` passes
- you can run: `python -m naf_stack.collector.cli`
- a run directory is created with artifacts

---

## Stretch goals

- Add SNMP stub collector (`naf_stack/collector/snmp.py`) that reads a JSON fixture
- Add syslog parser that turns logs into observations (error counters, interface flaps)
- Add a “rate limiter” wrapper (even for fixtures) to teach the concept

