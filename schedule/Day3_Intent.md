# Day 3: Intent (desired state model + API)

## NAF focus

Intent:
- stores desired state (config + operational expectations)
- supports CRUD
- exposes a documented API
- uses neutral modeling, renders vendor artifacts
- carries governance metadata (owner/origin/validity)

## Outcomes

Students can:

- design an intent schema that supports services and device-level details
- validate intent and return useful error messages
- expose CRUD endpoints
- render intent → configuration artifacts

## Agenda (suggested)

- 09:00–09:45 Lecture: “intent is not templates”
- 10:00–12:00 Lab 3: intent model + storage + CRUD API
- 13:00–14:30 Lab 3 continued: validation + versioning hooks
- 14:45–16:30 Lab 3 extension: render artifacts + examples

## Deliverable

- `Intent` objects persisted and retrievable via API
- intent validation rejects bad inputs with clear messages
- artifact renderer outputs vendor-neutral + vendor-specific files

Lab instructions: `labs/03_intent/lab.md`

