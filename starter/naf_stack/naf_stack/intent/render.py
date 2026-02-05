from __future__ import annotations

from pathlib import Path
from typing import Dict

from naf_stack.common.artifacts import block_dir, write_json, write_text
from naf_stack.intent.models import NetworkIntent, DeviceIntent


def to_ir(intent: NetworkIntent) -> Dict:
    """Vendor-neutral intermediate representation (IR).

    Keep it intentionally simple for the course.
    """
    return intent.model_dump(mode="json")


def render_device_config(device: DeviceIntent) -> str:
    """Render a *simulated* device config fragment.

    This is not vendor syntax; it's a stable text format for the course's simulated executor.
    """
    lines = [f"# device: {device.device_id}"]
    for iface in device.interfaces:
        lines.append(f"interface {iface.name}")
        lines.append(f"  admin {'up' if iface.admin_up else 'down'}")
        if iface.speed_mbps is not None:
            lines.append(f"  speed {iface.speed_mbps}")
    return "\n".join(lines) + "\n"


def render_all(*, base_dir: Path, run_id: str, intent: NetworkIntent) -> Path:
    """Render intent artifacts for the run.

    Writes:
      runs/<run_id>/intent/ir.json
      runs/<run_id>/intent/<device_id>.cfg
    """
    bd = block_dir(base_dir, run_id, "intent")
    write_json(bd / "ir.json", to_ir(intent))

    for dev_id, dev in intent.devices.items():
        cfg = render_device_config(dev)
        write_text(bd / f"{dev_id}.cfg", cfg)

    return bd

