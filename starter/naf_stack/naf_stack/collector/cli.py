from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable, List

from naf_stack.collector.base import Collector, Device
from naf_stack.common.types import Observation, utc_now
from naf_stack.common.artifacts import block_dir, write_json, write_text


class FixtureCollector(Collector):
    """Collector that reads observation fixtures from disk.

    This is the default implementation for the course so everyone can run labs
    without live devices.

    Fixture layout:
      examples/observed/<device_id>/facts.json
      examples/observed/<device_id>/interfaces.json
    """

    def __init__(self, fixtures_root: Path):
        self.fixtures_root = fixtures_root

    def collect(self, *, run_id: str, devices: Iterable[Device], artifacts_dir: Path) -> List[Observation]:
        out: List[Observation] = []
        bd = block_dir(artifacts_dir, run_id, "collector")

        for dev in devices:
            dev_dir = self.fixtures_root / dev.device_id
            facts_path = dev_dir / "facts.json"
            if_path = dev_dir / "interfaces.json"

            if facts_path.exists():
                raw = facts_path.read_text(encoding="utf-8")
                write_text(bd / f"{dev.device_id}_facts.raw.json", raw)
                facts = json.loads(raw)
                out.append(
                    Observation(
                        device_id=dev.device_id,
                        source="fixture",
                        capability="facts",
                        timestamp=utc_now(),
                        data=_normalize_facts(facts),
                    )
                )

            if if_path.exists():
                raw = if_path.read_text(encoding="utf-8")
                write_text(bd / f"{dev.device_id}_interfaces.raw.json", raw)
                interfaces = json.loads(raw)
                out.append(
                    Observation(
                        device_id=dev.device_id,
                        source="fixture",
                        capability="interfaces",
                        timestamp=utc_now(),
                        data={"interfaces": [_normalize_interface(i) for i in interfaces.get("interfaces", [])]},
                    )
                )

        # Save normalized observations for this run
        write_json(bd / "observations.normalized.json", [o.__dict__ | {"timestamp": o.timestamp.isoformat()} for o in out])
        return out


def _normalize_facts(f: dict) -> dict:
    """Normalize vendor differences into a small, stable facts schema."""
    return {
        "hostname": f.get("hostname") or f.get("host") or f.get("name"),
        "os": f.get("os") or f.get("platform") or "unknown",
        "version": f.get("version") or f.get("os_version") or "unknown",
    }


def _normalize_interface(i: dict) -> dict:
    return {
        "name": i.get("name") or i.get("ifname"),
        "admin_up": bool(i.get("admin_up", i.get("admin") == "up")),
        "oper_up": bool(i.get("oper_up", i.get("oper") == "up")),
        "speed_mbps": int(i.get("speed_mbps", i.get("speed", 0)) or 0),
    }


def load_inventory(path: Path) -> List[Device]:
    import yaml

    inv = yaml.safe_load(path.read_text(encoding="utf-8"))
    return [Device(**d) for d in inv.get("devices", [])]


def main() -> None:
    base = Path(__file__).resolve().parents[3]  # starter/naf_stack/
    inventory = load_inventory(base / "examples" / "inventory.yaml")
    collector = FixtureCollector(base / "examples" / "observed")
    from naf_stack.common.types import new_run_id

    run_id = new_run_id("collect")
    obs = collector.collect(run_id=run_id, devices=inventory, artifacts_dir=base)
    print(f"Collected {len(obs)} observations into runs/{run_id}/collector/")


if __name__ == "__main__":
    main()
