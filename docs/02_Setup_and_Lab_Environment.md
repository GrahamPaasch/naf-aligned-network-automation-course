# Setup and lab environment

This course is designed to run in one of three environments:

1. **Simulated devices / recorded fixtures** (fastest, works everywhere)
2. **Container-based labs** (e.g., containerlab + NOS images, if you have them)
3. **Real lab gear / virtual routers** (best realism, most variability)

The labs are written so students can use **(1)** by default.

---

## Baseline setup (required)

- Python 3.11+
- Git
- A terminal
- A code editor

Optional but recommended:

- Docker (for local services like Redis/Postgres, or container labs)
- `make`

---

## Repo paths students will use

- Starter code: `starter/naf_stack/`
- Example inputs: `examples/`
- Lab instructions: `labs/`

---

## Using fixtures instead of live devices

The starter code includes “fixtures-first” patterns so students can:

- develop collectors using saved `show` outputs / JSON payloads
- write parsers and normalizers
- run tests in CI without a lab network

This is deliberate: it’s how you keep automation reliable.

---

## Optional: containerlab topology

If you want a real device experience, provide a prebuilt topology and images.
This repo intentionally does **not** include vendor images.

Suggested topology for a 5-day course:

- 2 leaf switches
- 2 spine switches
- 1 “services” node (syslog receiver + telemetry sink)

---

## Safety guidance for students

- Use a dedicated lab environment
- Never point collectors/executors at production unless explicitly instructed
- Always run **dry-run** first
- Always capture artifacts (before/after configs + outputs)

