from __future__ import annotations
import os
from fastapi import FastAPI
from pydantic import BaseModel
from .engine import OkamiEngine

app = FastAPI(title="OkamiLM", version="0.1.0")
_engine = OkamiEngine(api_key=os.getenv("ANTHROPIC_API_KEY"))


class TokenProfileIn(BaseModel):
    token_address: str
    lp_locked_pct: float
    top10_holder_pct: float
    dev_sell_events_7d: int
    liquidity_change_7d: float
    holder_retention_7d: float
    contract_renounced: int
    mint_disabled: int
    age_days: int
    community_growth_7d: float
    sell_wall_ratio: float
    social_sentiment: float


@app.post("/analyze")
def analyze(body: TokenProfileIn) -> dict:
    from .models import TokenProfile
    profile = TokenProfile(**body.model_dump())
    report = _engine.analyze(profile)
    return {
        "hunt_id":        report.hunt_id,
        "token_address":  report.token_address,
        "verdict":        report.verdict.value,
        "survival_score": report.survival_score,
        "risk_flags":     report.risk_flags,
        "metrics": {
            "rug_resistance":   report.metrics.rug_resistance,
            "pack_loyalty":     report.metrics.pack_loyalty,
            "liquidity_runway": report.metrics.liquidity_runway,
            "dev_integrity":    report.metrics.dev_integrity,
            "survival_pulse":   report.metrics.survival_pulse,
        },
        "signals":   report.signals,
        "timestamp": report.timestamp,
    }


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "model": "okami-lm", "version": "0.1.0"}
