from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Dict, List

from naf_stack.common.events import Event, EventType, make_event
from naf_stack.common.artifacts import run_dir, write_json, write_text


Handler = Callable[["OrchestratorContext", Event], None]


class EventBus:
    """In-process event bus (course default).

    Replace with Redis/NATS/Kafka in advanced versions.
    """

    def __init__(self):
        self._subs: Dict[EventType, List[Handler]] = {}

    def subscribe(self, event_type: EventType, handler: Handler) -> None:
        self._subs.setdefault(event_type, []).append(handler)

    def publish(self, ctx: "OrchestratorContext", event: Event) -> None:
        log_event(ctx.base_dir, event)
        for h in self._subs.get(event.type, []):
            h(ctx, event)


def log_event(base_dir: Path, event: Event) -> None:
    rd = run_dir(base_dir, event.run_id)
    p = rd / "events.jsonl"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text((p.read_text(encoding="utf-8") if p.exists() else "") + event.to_json() + "\n", encoding="utf-8")


@dataclass
class OrchestratorContext:
    base_dir: Path
    bus: EventBus
    # block integrations
    intent_store: object
    collector: object
    observability_store: object
    executor: object


def summarize_run(base_dir: Path, run_id: str, summary: dict) -> None:
    rd = run_dir(base_dir, run_id)
    write_json(rd / "summary.json", summary)

