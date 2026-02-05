# Day 4: Executor (dry-run + apply + rollback)

## NAF focus

Executor:
- interacts with write interfaces (SSH/NETCONF/gNMI/REST)
- supports dry-run
- aims for transactional execution
- idempotent (re-running yields same result)

## Outcomes

Students can:

- separate “plan” vs “apply”
- implement an executor that consumes rendered artifacts
- prove idempotency with tests
- implement a rollback/compensation strategy

## Agenda (suggested)

- 09:00–10:00 Lecture: idempotency, diffs, transaction patterns
- 10:15–12:00 Lab 4: executor base + dry-run output
- 13:00–15:00 Lab 4 continued: apply + artifact capture
- 15:15–16:30 Extension: rollback strategies and failure injection

## Deliverable

- `executor.plan()` returns a diff/preview without changing state
- `executor.apply()` changes state (or simulates it) and captures artifacts
- re-run is idempotent

Lab instructions: `labs/04_executor/lab.md`

