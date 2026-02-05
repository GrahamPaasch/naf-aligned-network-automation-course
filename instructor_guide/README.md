# Instructor guide

## How to run this course effectively

### Enforce block boundaries

Students will try to “just hack it together” in one script.
Stop them early.

Ask: **Which NAF block does this code belong to?**

### Keep labs fixture-first

If students start blaming lab devices, you lose the week.
Use fixtures until the end-to-end system works, then swap in real collectors/executors.

### Require artifacts and tests every day

If they skip it on Day 1, the capstone becomes chaos.

---

## Common pitfalls

- Collector returns unstructured blobs (“we’ll parse later”)
- Observability is “print statements” instead of persistence
- Intent becomes “Jinja templates in YAML”
- Executor applies without plan/diff and without rollback strategy
- Orchestrator touches the network directly (should call collector/executor interfaces)
- Presentation has no authz gates

---

## Suggested grading approach

- Daily checkpoint = pass/fail
- Capstone rubric in `docs/03_Assessment_and_Rubrics.md`

---

## Suggested instructor prep

- Provide working fixture files (sample show outputs / JSON payloads)
- Provide one known-good solution branch (private)
- Decide whether to run real devices on Day 4/5

