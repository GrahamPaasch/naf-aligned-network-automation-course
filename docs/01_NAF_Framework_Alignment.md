# NAF Framework alignment

This course is explicitly aligned to the **Network Automation Forum (NAF) Framework** building blocks:

- Intent
- Executor
- Collector
- Observability
- Orchestrator
- Presentation

Official reference: https://reference.networkautomation.forum/Framework/Framework/

---

## The reference architecture in one picture

```mermaid
flowchart TB
  %% Top: Presentation
  P[Presentation]:::b

  %% Middle: Core logic blocks
  subgraph OB[Observability]
    OS[(Observed State)]:::d
    OL[Observed Logic]:::d
  end

  subgraph IN[Intent]
    IS[(Intended State)]:::d
    IL[Intended Logic]:::d
  end

  O[Orchestrator]:::b

  %% Bottom: network touchpoints
  C[Collector]:::b
  E[Executor]:::b
  N[Network Infrastructure]:::b

  P <--> IN
  P <--> OB
  P <--> O

  C --> OB
  C <--> O
  N --> C

  O --> E
  IN --> E
  E --> N

  classDef b stroke-width:2px;
  classDef d stroke-dasharray: 5 5;
```

---

## How the course maps to the model

| NAF block | Course modules | Student deliverable |
|---|---|---|
| Collector | Day 1 | A collector pipeline that retrieves state via read interfaces, normalizes, and writes artifacts |
| Observability | Day 2 | Historical persistence + query + drift detection + event generation |
| Intent | Day 3 | Structured desired-state model + CRUD API + validation + artifact rendering |
| Executor | Day 4 | Dry-run + apply + idempotency + rollback strategy across at least one interface |
| Orchestrator | Day 5 | Event-driven workflows + scheduling + traceability across runs |
| Presentation | Day 5 | API + CLI that controls workflows, exposes audit artifacts, and enforces basic access control |

---

## Block boundaries (what to enforce in labs)

A big goal of this course is to **prevent “one tool that does everything”**.
Students should be able to point to a module and say:

- “This is Intent. It stores desired state and produces configuration artifacts.”
- “This is Collector. It reads from the network and produces normalized observations.”
- “This is Observability. It stores and queries observations and generates drift events.”
- “This is Executor. It writes changes to the network and supports dry-run.”
- “This is Orchestrator. It ties it all together, event-driven and scheduled.”
- “This is Presentation. It’s the human interface + auth.”

---

## The design principle you want students to internalize

> **Design around required functionalities first.**
> Tools come second.

The NAF model is intentionally modular so teams can build a narrow slice first,
then expand without rewriting everything.

