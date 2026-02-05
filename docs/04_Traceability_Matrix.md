# Traceability matrix (NAF requirements → course coverage)

This table maps NAF Framework “MUST/SHOULD/MAY” statements to specific course modules and lab tasks.

Source reference: https://reference.networkautomation.forum/Framework/Framework/

---

## Intent

| NAF requirement (paraphrased) | Course coverage |
|---|---|
| Represent network aspects in a structured form (config + operational expectations) | Day 3 Lab: `IntentModel` + schema + examples in `examples/intended_state.yaml` |
| Support CRUD operations | Day 3 Lab: REST endpoints for create/read/update/delete |
| Expose a standardized, documented API | Day 3 Lab: OpenAPI via FastAPI + schema-first approach |
| Prefer neutral modeling → vendor-specific artifacts | Day 3 Lab: renderer/translator layer; Day 4 uses artifacts |
| Provide a unified view even if data sources are distributed | Day 3 Lecture: “Intent as a facade”; Lab: merge multiple YAML files |
| Include governance metadata (timestamps, origin, owner, validity) | Day 3 Lab: metadata fields + validation |
| Prefer transactions, custom validation, versioned access | Day 3 Extension: version stamps + validation hooks |

---

## Executor

| NAF requirement (paraphrased) | Course coverage |
|---|---|
| Write via supported interfaces (SSH/NETCONF/gNMI/REST) | Day 4 Lecture: interface taxonomy; Lab supports at least one “real” interface + fixtures |
| Support operations that alter network state | Day 4 Lab: apply config artifact (partial) |
| Task input derived from intended state (optionally informed by observed state) | Day 4 Lab: executor consumes rendered artifacts + optional diff |
| Provide dry-run (expected result without changing state) | Day 4 Lab: plan mode + diffs |
| Prefer transactional execution | Day 4 Lecture: commit-confirm / candidate configs; Lab: rollback pattern |
| Idempotent, supports imperative and declarative styles | Day 4 Lab: idempotency tests + re-run proves no change |

---

## Collector

| NAF requirement (paraphrased) | Course coverage |
|---|---|
| Read “actual state” via read interfaces + protocols like SNMP/Syslog/flow/telemetry | Day 1 Lab: collectors for CLI/HTTP + stubs for SNMP/syslog |
| Normalize values across vendors/methods | Day 1 Lab: normalization to a single observation schema |

---

## Observability

| NAF requirement (paraphrased) | Course coverage |
|---|---|
| Persist historical observed state + provide programmatic access | Day 2 Lab: SQLite persistence + query API |
| Provide a query language or query capability | Day 2 Lab: basic query DSL + examples |
| Generate drift events when observed != intended | Day 2 Lab: drift detector emits events consumed by Orchestrator |
| Optionally enrich with intent + third-party sources | Day 2 Extension: enrichment hooks (EoL/CVE stub) |

---

## Orchestrator

| NAF requirement (paraphrased) | Course coverage |
|---|---|
| Coordinate processes across blocks (but does not touch network directly) | Day 5 Lab: orchestrator triggers collector/executor via interfaces |
| Event-driven workflows (sync/async/scheduled) | Day 5 Lab: event bus + scheduled drift check |
| Compensating actions / controlled rollback | Day 5 Lab: workflow with rollback step on failure |
| Dry-run for workflows | Day 5 Lab: orchestrator “plan workflow” run |
| Scheduling workflows | Day 5 Lab: simple scheduler loop |
| End-to-end logging/traceability | Day 5 Lab: run IDs + artifact directory structure |
| Correlate events / infer relationships (optional) | Day 5 Extension: event correlation rules |

---

## Presentation

| NAF requirement (paraphrased) | Course coverage |
|---|---|
| Robust authentication + authorization | Day 5 Lab: API keys + role checks (minimal baseline) |
| UI can be GUI/ITSM/CLI/dashboards | Day 5 Lab: API + CLI; optional webhook stub |
| Support read and write interactions (view, initiate, approve) | Day 5 Lab: endpoints to plan/apply/approve + run history |
| Interfaces with any block; not “single pane of glass” | Course design: separate endpoints per block + cross-links |

