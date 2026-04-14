"""
api_overwatch_v7.py – LUMINARK Active Defense API (v7 + Spore)
FastAPI server with full v7 Lyapunov analysis and OctoSpore vulnerability scanning.

Endpoints:
  POST /analyze              – full v7 NSDataT analysis with Lyapunov output
  POST /defense/action       – Lyapunov-based defense action recommendation
  POST /vulnerability/scan   – OctoSpore trace scan for instabilities
  GET  /health               – health check
"""

import math
import time
import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel, Field, validator
from typing import List, Optional

from nsdt_engine_v7 import NSDataTEngine, NSDataT
from octo_spore_v1 import OctoSpore, SporeConfig

app = FastAPI(
    title="LUMINARK Active Defense",
    description="v7 Lyapunov stability + OctoSpore adversarial vulnerability scanning",
    version="7.0.0",
)

engine = NSDataTEngine()
spore = OctoSpore(SporeConfig(max_spore_depth=5, honey_pot_enabled=True))


# ── Input models ──────────────────────────────────────────────────────────────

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


class TraceInput(BaseModel):
    system_id: str = "default"
    # Each row: [complexity, stability, tension, adaptability, coherence, unix_timestamp]
    # Minimum 3 rows required for meaningful scan.
    trace: List[List[float]] = Field(
        ...,
        description="List of rows, each [C, S, T, A, Coh, unix_timestamp]"
    )

    @validator("trace")
    def validate_trace(cls, v):
        if len(v) < 3:
            raise ValueError("trace must have at least 3 rows")
        for i, row in enumerate(v):
            if len(row) < 6:
                raise ValueError(f"row {i} must have 6 values: [C,S,T,A,Coh,timestamp]")
        return v


# ── Endpoints ─────────────────────────────────────────────────────────────────

@app.post("/analyze")
def analyze(inp: NSDTInput):
    """Full v7 analysis: stage, Lyapunov V, recommended action, energy gradient."""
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


@app.post("/defense/action")
def defense_action(inp: NSDTInput):
    """Lyapunov-based defense action recommendation for a given NSDT state."""
    nsdt = NSDataT(
        complexity=inp.complexity,
        stability=inp.stability,
        tension=inp.tension,
        adaptability=inp.adaptability,
        coherence=inp.coherence,
        domain=inp.domain,
    )
    action = engine.recommend_defense_action(nsdt, inp.system_id)
    return {
        "system_id": inp.system_id,
        "recommended_action": action,
    }


@app.post("/vulnerability/scan")
def vulnerability_scan(inp: TraceInput):
    """
    OctoSpore full defense cycle:
    - Lyapunov instability scan over trace
    - Kairos red-team spore simulations on detected vulnerabilities
    - Stage 5 duality detection on most recent state
    - Honey-pot inversion if duality detected
    """
    trace_arr = np.array([[r[0], r[1], r[2], r[3], r[4]] for r in inp.trace])
    timestamps_arr = np.array([r[5] for r in inp.trace])

    result = spore.run_defense_cycle(inp.system_id, trace_arr, timestamps_arr)
    return result


@app.get("/health")
def health():
    return {
        "status": "ok",
        "engine": "LUMINARK Active Defense",
        "version": "7.0.0",
    }
