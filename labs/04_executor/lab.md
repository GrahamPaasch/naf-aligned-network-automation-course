# Lab 04 — Executor (plan/apply + idempotency + rollback)

## Goal

Implement **Executor**:

- consumes rendered artifacts from Intent (or fixtures)
- supports **dry-run** and **apply**
- is **idempotent**
- captures artifacts for every run
- documents a rollback strategy

---

## Starting point

Work in: `starter/naf_stack/`

Key files:

- `naf_stack/executor/base.py`
- `naf_stack/executor/simulated.py`
- `naf_stack/executor/diff.py`

---

## Tasks

### Task 1 — Define the executor contract

In `executor/base.py` implement:

- `plan(task)` → returns structured diff/preview
- `apply(task)` → performs change, returns result
- both must accept a `run_id`

### Task 2 — Implement a simulated executor (fixtures)

For this course repo, the default executor is simulated:

- treat the “device config” as a text file in `examples/device_state/`
- plan = compute diff between current and desired config
- apply = write the new config file
- rerun apply = no change (idempotent)

### Task 3 — Artifact capture

Save under:

`runs/<run_id>/executor/`

- diff/plan output
- before config
- after config

### Task 4 — Rollback strategy

Implement at least one rollback:

- keep `before` file and restore on failure
- simulate a failure injection flag to test rollback

### Task 5 — Tests

- plan shows expected changes
- apply changes state
- apply twice results in no changes
- rollback restores prior state on failure

---

## Definition of done

- `pytest -q` passes
- running `python -m naf_stack.executor.simulated` demonstrates plan/apply/idempotency
- artifacts exist for each run

---

## Stretch goals

- Swap the simulated executor with a real one:
  - NAPALM `load_merge_candidate` / `commit_config`
  - Ansible `--check --diff` + apply
  - NETCONF candidate configuration
- Transaction pattern: commit-confirm (where supported)

