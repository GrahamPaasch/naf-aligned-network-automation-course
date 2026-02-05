# NAF-Aligned Network Automation Course (Bootcamp + Capstone)

This repository is a **redesigned** "Python for Network Engineers / NetDevOps" style course that is
**explicitly aligned** to the **Network Automation Forum (NAF) Framework** building blocks:

- **Intent**
- **Executor**
- **Collector**
- **Observability**
- **Orchestrator**
- **Presentation**

The course is structured so students **build one block at a time**, then integrate them into a
single, working mini-platform in the capstone.

> Reference model: NAF Framework (Network Automation Architecture)  
> https://reference.networkautomation.forum/Framework/Framework/

---

## What students build

By the end of the course, students will have a minimal but realistic automation system that can:

1. **Represent desired state (Intent)** via a structured model + CRUD API.
2. **Collect actual state (Collector)** from the network (or lab simulators) via read interfaces.
3. **Persist/query actual state (Observability)** and generate **drift events**.
4. **Apply changes (Executor)** with **dry-run**, idempotency, and rollback strategy.
5. **Coordinate workflows (Orchestrator)** in an **event-driven** way + scheduled runs.
6. **Expose a user surface (Presentation)** (API + CLI) with basic authz.

The implementation is intentionally “small”—it is teachable in a week—but the interfaces are
designed to scale into real systems.

---

## Course format

- **Day 0 (optional prework):** environment + Git + API basics + lab topology
- **Day 1:** Collector
- **Day 2:** Observability
- **Day 3:** Intent
- **Day 4:** Executor
- **Day 5:** Orchestrator + Presentation + Capstone integration

See `schedule/` for the exact day plan and timings.

---

## Repository layout

- `docs/` – course overview, NAF alignment, traceability matrix, rubrics
- `schedule/` – day-by-day runbook for an instructor
- `slides/` – markdown “slide notes” you can convert to slides or teach from directly
- `labs/` – student lab instructions + checkpoints
- `starter/naf_stack/` – starter code scaffold (students implement TODOs)
- `examples/` – sample inventories, intended state, and observed artifacts

---

## Quick start (students)

1. Install Python 3.11+ and create a venv
2. Install dependencies (choose one):
   - `pip install -r starter/naf_stack/requirements.txt`
   - or use your own pinned constraints file
3. Run unit tests:
   - `cd starter/naf_stack`
   - `pytest -q`

---

## Instructor note

This repo is designed to be **copied** per cohort.
If you prefer the “solutions in a separate private repo” model, see `instructor_guide/`.

