# Day 2: Observability (store, query, detect drift)

## NAF focus

Observability:
- persists actual state historically
- provides programmatic access + query capability
- generates events when actual != intended (drift)

## Outcomes

Students can:

- persist observations with timestamps + source metadata
- query observed state for troubleshooting and reporting
- generate drift events by comparing observed vs intended

## Agenda (suggested)

- 09:00–09:45 Lecture: “observability is not dashboards”
- 09:45–10:15 Demo: store + query + drift detector
- 10:30–12:00 Lab 2: Observability DB + query API
- 13:00–14:30 Lab 2 continued: drift detection + events
- 14:45–16:00 Review: query patterns + event contracts
- 16:00–16:30 Extension: enrichment stubs (EoL/CVE hooks)

## Deliverable

- observations stored in SQLite
- `GET /observations?...` returns results
- drift detector emits `DriftDetected` event

Lab instructions: `labs/02_observability/lab.md`

