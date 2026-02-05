# Day 4 Slides / Talk Track — Executor

## Plan vs Apply

- Plan: “what would change?”
- Apply: “make it so”
- Both must capture artifacts

## Idempotency

- If you run apply twice, second run should be a no-op
- Tests enforce this, not vibes

## Transaction / rollback strategies

- candidate configs
- commit-confirm
- backup/restore
- compensating actions in orchestrator

## Non-negotiables for Day 4

- dry-run output (diff)
- apply output + artifacts
- idempotency test

