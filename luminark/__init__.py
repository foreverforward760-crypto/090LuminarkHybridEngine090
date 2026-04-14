"""
luminark  –  LUMINARK Hybrid Engine top-level package.

Exposes the full public API through a single import:

    from luminark import create_engine, NSDTVector, EngineConfig, PRESETS

Quick start:
    engine = create_engine("unified")
    nsdt   = NSDTVector(complexity=6.5, stability=3.0, tension=7.0,
                        adaptability=2.5, coherence=3.0)
    result = engine.analyze(nsdt)
    print(result.summary())

Builds available:
    "overwatch"  –  Build 1: strict infrastructure engine (v6.5)
    "kairos"     –  Build 2: therapeutic engine (HTTP; start api_kairos.py first)
    "defense"    –  Build 3: active defense + Lyapunov (v7)
    "unified"    –  Build 4: unified field U=αG+βP+γE+δL (v8)
"""

from luminark.version import __version__, __author__, __org__
from luminark.sap_types import (
    NSDTVector,
    SAPAnalysisResult,
    LyapunovState,
    UnifiedFieldState,
    SAP_STAGE_NAMES,
    NSDT_JSON_SCHEMA,
    stage_name,
)
from luminark.config import EngineConfig, PRESETS
from luminark.engine_factory import create_engine

__all__ = [
    "create_engine",
    "NSDTVector",
    "SAPAnalysisResult",
    "LyapunovState",
    "UnifiedFieldState",
    "EngineConfig",
    "PRESETS",
    "SAP_STAGE_NAMES",
    "NSDT_JSON_SCHEMA",
    "stage_name",
    "__version__",
]
