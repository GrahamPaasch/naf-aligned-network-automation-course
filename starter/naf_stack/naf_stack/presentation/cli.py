from __future__ import annotations

import json
from typing import Optional

import requests
import typer

app = typer.Typer(help="NAF course CLI (Presentation block)")

DEFAULT_URL = "http://127.0.0.1:8000"
DEFAULT_VIEWER_KEY = "viewer-key"
DEFAULT_OPERATOR_KEY = "operator-key"
DEFAULT_APPROVER_KEY = "approver-key"


def _post(url: str, path: str, key: str, params: dict) -> dict:
    r = requests.post(url + path, params=params, headers={"X-API-Key": key}, timeout=30)
    r.raise_for_status()
    return r.json()


def _get(url: str, path: str, key: str) -> dict:
    r = requests.get(url + path, headers={"X-API-Key": key}, timeout=30)
    r.raise_for_status()
    return r.json()


@app.command()
def plan(intent_id: str, url: str = DEFAULT_URL, key: str = DEFAULT_OPERATOR_KEY):
    """Trigger a plan run."""
    out = _post(url, "/runs/plan", key, {"intent_id": intent_id})
    typer.echo(json.dumps(out, indent=2))


@app.command()
def apply(intent_id: str, url: str = DEFAULT_URL, key: str = DEFAULT_APPROVER_KEY):
    """Trigger an apply run (requires approver key)."""
    out = _post(url, "/runs/apply", key, {"intent_id": intent_id})
    typer.echo(json.dumps(out, indent=2))


@app.command()
def run(run_id: str, url: str = DEFAULT_URL, key: str = DEFAULT_VIEWER_KEY):
    """Show a run summary."""
    out = _get(url, f"/runs/{run_id}", key)
    typer.echo(json.dumps(out, indent=2))


@app.command()
def artifacts(run_id: str, url: str = DEFAULT_URL, key: str = DEFAULT_VIEWER_KEY):
    """List run artifacts."""
    out = _get(url, f"/runs/{run_id}/artifacts", key)
    typer.echo(json.dumps(out, indent=2))


def main():
    app()


if __name__ == "__main__":
    main()
