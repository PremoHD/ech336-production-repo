import hashlib
import json
import os
from datetime import datetime, timezone
from typing import Any, Dict, Optional
from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="ECH336 Gateway & Telemetry Service", version="3.3.6")

ALLOWED_ORIGINS = [
    o.strip()
    for o in os.getenv(
        "ECH_ALLOWED_ORIGINS",
        "https://elliscare.work.gd,https://admin.elliscareinc.org,https://kjfoundation.org",
    ).split(",")
    if o.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

class TelemetryEvent(BaseModel):
    actor: str
    state: str
    action: str
    target: str
    payload: Dict[str, Any] = {}
    prev_hash: str = "GENESIS"

@app.get("/health")
def health() -> Dict[str, Any]:
    return {
        "status": "ok",
        "protocol": "ECH336",
        "telemetry_sink": os.getenv("ECH_TELEMETRY_SINK", "worldwideweb.server.backend"),
        "execution_mode": "non-local-only",
    }

@app.post("/api/ech/v1/events")
def ingest_event(
    event: TelemetryEvent,
    idempotency_key: Optional[str] = Header(default=None, alias="Idempotency-Key"),
) -> Dict[str, Any]:
    if not idempotency_key:
        raise HTTPException(status_code=400, detail="Idempotency-Key header is required")
    canonical = json.dumps(event.model_dump(), sort_keys=True, separators=(",", ":"))
    digest = hashlib.sha256(f"{event.prev_hash}:{canonical}".encode("utf-8")).hexdigest()
    return {
        "accepted": True,
        "idempotency_key": idempotency_key,
        "merkle_hash": digest,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
