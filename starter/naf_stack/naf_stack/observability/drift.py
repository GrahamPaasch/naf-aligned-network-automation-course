from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from typing import Dict, List, Tuple

import yaml

from naf_stack.common.events import Event, make_event
from naf_stack.common.artifacts import block_dir, write_json
from naf_stack.observability.store import ObservabilityStore


def load_intended_state(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def diff_interfaces(intended: dict, observed: dict) -> List[dict]:
    """Return a list of per-interface diffs.

    Intended format (example):
      devices:
        r1:
          interfaces:
            - name: eth0
              admin_up: true
              oper_up: true

    Observed format:
      {"interfaces": [{"name": "...", "admin_up": ..., "oper_up": ...}, ...]}
    """
    intended_by_name: Dict[str, dict] = {i["name"]: i for i in intended.get("interfaces", [])}
    observed_by_name: Dict[str, dict] = {i["name"]: i for i in observed.get("interfaces", [])}

    diffs: List[dict] = []
    for ifname, i_int in intended_by_name.items():
        i_obs = observed_by_name.get(ifname)
        if not i_obs:
            diffs.append({"interface": ifname, "issue": "missing", "intended": i_int, "observed": None})
            continue
        for key in ["admin_up", "oper_up", "speed_mbps"]:
            if key in i_int and i_obs.get(key) != i_int.get(key):
                diffs.append({"interface": ifname, "field": key, "intended": i_int.get(key), "observed": i_obs.get(key)})
    return diffs


def detect_drift(*, base_dir: Path, run_id: str, store: ObservabilityStore, device_id: str) -> Tuple[List[Event], List[dict]]:
    intended_doc = load_intended_state(base_dir / "examples" / "intended_state.yaml")
    intended_dev = intended_doc.get("devices", {}).get(device_id, {})
    events: List[Event] = []
    diffs: List[dict] = []

    latest = store.latest(device_id=device_id, capability="interfaces")
    if not latest:
        return events, diffs

    diffs = diff_interfaces(intended_dev, latest.data)
    if diffs:
        evt = make_event(
            "DriftDetected",
            run_id,
            {
                "device_id": device_id,
                "capability": "interfaces",
                "diffs": diffs,
            },
        )
        events.append(evt)

    # Artifact capture
    bd = block_dir(base_dir, run_id, "observability")
    write_json(bd / f"drift_{device_id}.json", {"diffs": diffs, "events": [e.to_dict() for e in events]})
    return events, diffs


def main() -> None:
    base = Path(__file__).resolve().parents[3]  # starter/naf_stack/
    db_path = base / "observability.db"
    store = ObservabilityStore(db_path)
    from naf_stack.common.types import new_run_id
    run_id = new_run_id("drift")

    # NOTE: drift assumes data is already in the store.
    # Run the collector + persist pipeline first.
    events, diffs = detect_drift(base_dir=base, run_id=run_id, store=store, device_id="r1")
    print(f"Drift diffs: {len(diffs)}")
    for e in events:
        print(e.to_json())


if __name__ == "__main__":
    main()
