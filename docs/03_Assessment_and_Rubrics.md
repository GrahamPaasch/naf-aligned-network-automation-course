# Assessment and rubrics

## Daily lab checkpoints (pass/fail)

Each day ends with a checkpoint.
Students must demonstrate:

- code runs locally
- unit tests pass
- artifacts are captured in a run directory
- README notes how to run it

## Capstone rubric (100 points)

### 1) Architecture alignment (20)
- Clear separation of NAF blocks in code and runtime behavior
- Clear interfaces between blocks

### 2) Intent (15)
- Structured model
- CRUD operations
- Validation errors are actionable

### 3) Collector + Observability (20)
- Normalized observations are persisted
- Query works for at least 3 questions (examples in Day 2 lab)
- Drift detection generates events

### 4) Executor (20)
- Dry-run supported
- Apply is idempotent (re-run doesn't change anything)
- Rollback strategy is documented and exercised at least once

### 5) Orchestration + Presentation (15)
- Event-driven workflow works end-to-end
- Scheduling works (even if just a simple cron-like timer)
- A user can trigger plan/apply and view run logs through the UI surface

### 6) Operational hygiene (10)
- Logging is readable
- Run artifacts are saved
- Secrets are not hard-coded (env vars or vault stub)

## “Red flags” (automatic fail)

- Executor runs changes without a dry-run gate
- No artifact capture for applies
- Secrets committed to git
- “One script” doing all blocks with no separation

