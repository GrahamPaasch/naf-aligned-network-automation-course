# Starter scaffold: `naf_stack/`

This folder contains the code scaffold students work in during the course.

## Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run tests

```bash
pytest -q
```

## Seed a sample intent + run plan/apply (simulated)

```bash
python -m naf_stack.demo
```

Inspect artifacts under:

- `runs/<run_id>/intent/`
- `runs/<run_id>/executor/`
- `runs/<run_id>/collector/`
- `runs/<run_id>/observability/`

## Start APIs

Intent API:

```bash
uvicorn naf_stack.intent.api:app --reload --port 8001
```

Presentation API:

```bash
uvicorn naf_stack.presentation.api:app --reload --port 8000
```

Then use the CLI:

```bash
python -m naf_stack.presentation.cli plan lab-intent-001 --url http://127.0.0.1:8000 --key operator-key
python -m naf_stack.presentation.cli apply lab-intent-001 --url http://127.0.0.1:8000 --key approver-key
```

