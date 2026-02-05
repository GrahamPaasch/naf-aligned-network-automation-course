# Course overview

## Audience

Network engineers who can already do basic CLI operations and want to build **reliable automation systems**,
not just scripts.

## Prerequisites

- Python fundamentals: functions, modules, venv, exceptions
- Git basics: clone/commit/branch/PR (or the willingness to learn in Day 0)
- Basic networking: interfaces, routing, VLANs, “show” commands
- Comfort reading JSON/YAML

## Outcomes

Students will be able to:

1. Describe the **NAF Framework** blocks and explain why separating them reduces risk and rework.
2. Build a **Collector** that retrieves multi-source network state and normalizes output.
3. Implement **Observability** persistence + query + drift/event detection.
4. Create an **Intent** store with a structured model, validation, and CRUD API.
5. Implement an **Executor** with dry-run + idempotent apply + rollback patterns.
6. Build an **Orchestrator** that coordinates end-to-end workflows in response to events (and schedules).
7. Expose a **Presentation** surface (API + CLI) with basic authentication/authorization controls.
8. Integrate all blocks into a capstone “mini-platform” with tests and run artifacts.

## What this course is NOT

- A deep dive on a single vendor’s platform
- “Write one script and call it automation”
- A product pitch (tooling is treated as interchangeable implementations of blocks)

## Assessment

- Daily lab checkpoint (“it works” + tests + artifact capture)
- Capstone demo (end-to-end workflow) + short design write-up

