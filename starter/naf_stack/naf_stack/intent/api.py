from __future__ import annotations

from pathlib import Path
from fastapi import FastAPI, HTTPException

from naf_stack.intent.models import NetworkIntent
from naf_stack.intent.store import IntentStore


app = FastAPI(title="NAF Course - Intent API", version="0.1.0")

BASE_DIR = Path(__file__).resolve().parents[3]  # starter/naf_stack/
STORE = IntentStore(BASE_DIR / "intent.db")


@app.get("/intent")
def list_intents() -> list[str]:
    return STORE.list_ids()


@app.get("/intent/{intent_id}")
def get_intent(intent_id: str) -> NetworkIntent:
    intent = STORE.get(intent_id)
    if not intent:
        raise HTTPException(status_code=404, detail="Intent not found")
    return intent


@app.post("/intent")
def upsert_intent(intent: NetworkIntent) -> dict:
    STORE.upsert(intent)
    return {"ok": True, "id": intent.id}


@app.delete("/intent/{intent_id}")
def delete_intent(intent_id: str) -> dict:
    ok = STORE.delete(intent_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Intent not found")
    return {"ok": True}

