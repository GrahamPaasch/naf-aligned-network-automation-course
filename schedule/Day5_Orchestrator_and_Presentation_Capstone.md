# Day 5: Orchestrator + Presentation + Capstone

## NAF focus

Orchestrator:
- coordinates processes across blocks
- event-driven and schedulable
- supports compensating actions (rollback)
- provides end-to-end traceability

Presentation:
- user interfaces (API/CLI/etc)
- robust authn/authz (baseline in this course)

## Outcomes

Students can:

- wire block interfaces into an end-to-end workflow
- trigger workflows from events (drift, change request)
- schedule periodic workflows (e.g., nightly drift scan)
- provide an API + CLI entry point to plan/apply and view history

## Agenda (suggested)

- 09:00–10:00 Lecture: event-driven workflows + run traceability
- 10:15–12:00 Lab 5: orchestrator event bus + workflows
- 13:00–14:30 Lab 5 continued: presentation API + authz
- 14:45–16:30 Capstone integration + demos

## Capstone scenario

1. A user submits intent change
2. Orchestrator runs **plan** workflow
3. User approves
4. Orchestrator runs **apply** workflow
5. Collector collects after state
6. Observability stores results + drift detector verifies
7. Presentation shows run logs and artifacts

Lab instructions: `labs/05_orchestrator_presentation_capstone/lab.md`

