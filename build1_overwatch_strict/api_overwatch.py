"""
api_overwatch.py – LUMINARK Overwatch Strict API (v6.5)
FastAPI server exposing SAP analysis for industrial / infrastructure use.
Hard geometry, irreversible Stage 5 & 8, energy field, posterior trajectory.
"""

import math
import os
import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel, Field, validator
from typing import Optional

from sap_datastructures import NSDataT, TrapScoreResult, TemporalSnapshot
from nsdt_engine_v65 import NSDataTEngine

app = FastAPI(
    title="LUMINARK Overwatch Strict",
    description="Industrial SAP Engine v6.5 – hard geometry, irreversible transitions",
    version="6.5.0",
)

engine = NSDataTEngine()


class NSDTInput(BaseModel):
    system_id: str = "default"
    complexity:   float = Field(..., ge=0.0, le=10.0)
    stability:    float = Field(..., ge=0.0, le=10.0)
    tension:      float = Field(..., ge=0.0, le=10.0)
    adaptability: float = Field(..., ge=0.0, le=10.0)
    coherence:    float = Field(..., ge=0.0, le=10.0)
    domain: str = "power_grid"
    record: bool = True

    @validator("complexity", "stability", "tension", "adaptability", "coherence",
               pre=True, each_item=False)
    def validate_finite(cls, v, field):
        if math.isnan(v) or math.isinf(v):
            raise ValueError(f"{field.name} must be finite")
        return v


@app.post("/analyze")
def analyze(inp: NSDTInput):
    nsdt = NSDataT(
        complexity=inp.complexity,
        stability=inp.stability,
        tension=inp.tension,
        adaptability=inp.adaptability,
        coherence=inp.coherence,
        domain=inp.domain,
    )
    result = engine.analyze_full(nsdt, inp.system_id)
    if inp.record:
        engine.record_snapshot(inp.system_id, nsdt)
    return {"system_id": inp.system_id, **result}


@app.post("/trajectory/{system_id}")
def trajectory(system_id: str):
    history = engine.get_history(system_id)
    if len(history) < 2:
        return {"system_id": system_id, "error": "insufficient history"}
    return {"system_id": system_id, **engine.predict_trajectory(history)}


@app.get("/health")
def health():
    return {"status": "ok", "engine": "LUMINARK Overwatch Strict", "version": "6.5.0"}
