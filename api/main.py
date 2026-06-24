"""FastAPI facade for the GRC automation demonstration platform."""
from pathlib import Path
import json
import os
from typing import Any

from fastapi import Depends, FastAPI, Header, HTTPException, status
from pydantic import BaseModel, Field

from scripts.risk_engine import RiskEngine

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
API_TOKEN = os.getenv("API_TOKEN", "change-me-in-production")

app = FastAPI(title="GRC Automation API", version="1.0.0")


class ImportRequest(BaseModel):
    """Generic import payload accepted from n8n or future connectors."""

    source: str = Field(..., examples=["nessus", "cmdb", "jira"])
    payload: dict[str, Any]


class RiskRequest(BaseModel):
    """Risk calculation request using a 1 to 5 scale."""

    impact: int = Field(..., ge=1, le=5)
    likelihood: int = Field(..., ge=1, le=5)


def require_token(authorization: str | None = Header(default=None)) -> None:
    expected = f"Bearer {API_TOKEN}"
    if authorization != expected:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API token",
        )


def load_dataset(name: str) -> list[dict[str, Any]]:
    with (DATA_DIR / name).open(encoding="utf-8") as handle:
        return json.load(handle)


@app.get("/assets", dependencies=[Depends(require_token)])
def get_assets() -> list[dict[str, Any]]:
    return load_dataset("assets.json")


@app.get("/risks", dependencies=[Depends(require_token)])
def get_risks() -> list[dict[str, Any]]:
    return load_dataset("risks.json")


@app.get("/controls", dependencies=[Depends(require_token)])
def get_controls() -> list[dict[str, Any]]:
    return load_dataset("controls.json")


@app.post("/import", dependencies=[Depends(require_token)])
def import_payload(request: ImportRequest) -> dict[str, Any]:
    return {
        "status": "accepted",
        "source": request.source,
        "records": len(request.payload),
        "audit_event": "import.request.accepted",
    }


@app.post("/calculate-risk", dependencies=[Depends(require_token)])
def calculate_risk(request: RiskRequest) -> dict[str, Any]:
    engine = RiskEngine()
    result = engine.calculate(impact=request.impact, likelihood=request.likelihood)
    return result.model_dump()
