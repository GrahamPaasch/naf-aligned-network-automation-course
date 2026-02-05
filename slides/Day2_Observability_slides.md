# Day 2 Slides / Talk Track — Observability

## Observability ≠ dashboards

- The core is **historical data + query**
- “Events” come from comparing observed vs intended (drift)
- Your future self needs reproducibility:
  - what did we see?
  - when did we see it?
  - how did we interpret it?

## Drift detection patterns

- Exact match (config hash)
- Rule-based (thresholds)
- Semantic diff (structured config)
- Policy checks

## Non-negotiables for Day 2

- Persist observations with timestamps and source metadata
- Query API answers troubleshooting questions
- Drift detector emits typed events

