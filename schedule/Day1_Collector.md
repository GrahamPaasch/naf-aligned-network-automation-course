# Day 1: Collector (read the network)

## NAF focus

Collector:
- retrieves live network state through read interfaces
- may use SNMP/Syslog/telemetry/flow/etc
- normalizes values across vendors/methods

## Outcomes

Students can:

- explain why “read pipelines” are separate from “write pipelines”
- implement collectors that return normalized observations
- capture raw artifacts for audit and reproducibility

## Agenda (suggested)

- 09:00–09:45 Lecture: Collector responsibilities + anti-patterns
- 09:45–10:30 Demo: fixture-first collector
- 10:45–12:00 Lab 1: Build collectors + normalization
- 13:00–14:30 Lab 1 continued + tests
- 14:45–15:30 Review: data contracts + artifact structure
- 15:30–16:30 Extension: SNMP/syslog stubs, enrichment hooks

## Deliverable

- `collector.collect()` returns a list of `Observation` objects
- raw artifacts saved under `runs/<run_id>/collector/`
- unit tests pass

Lab instructions: `labs/01_collector/lab.md`

