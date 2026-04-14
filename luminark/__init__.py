"""
luminark  –  LUMINARK Hybrid Engine top-level package.

Exposes the full public API through a single import:

    from luminark import create_engine, NSDTVector, EngineConfig, PRESETS
    from luminark import OmegaLoop, NSDTEvent, install_default_rules
    from luminark import logistics_to_nsdt, biometric_to_nsdt, grid_to_nsdt

Quick start:
    engine = create_engine("unified")
    nsdt   = NSDTVector(complexity=6.5, stability=3.0, tension=7.0,
                        adaptability=2.5, coherence=3.0)
    result = engine.analyze(nsdt)
    print(result.summary())

Omega Loop (cross-build telemetry):
    loop = OmegaLoop()
    install_default_rules(loop)
    loop.register("kairos", my_kairos_handler)
    loop.publish(NSDTEvent(source_domain="logistics", source_id="TX-441",
                           complexity=7.2, stability=3.1, tension=8.5,
                           adaptability=2.0, coherence=3.8, stage=7, trap_score=72.0))

Builds available:
    "overwatch"  –  Build 1: strict infrastructure engine (v6.5)
    "kairos"     –  Build 2: therapeutic engine (HTTP; start api_kairos.py first)
    "defense"    –  Build 3: active defense + Lyapunov (v7)
    "unified"    –  Build 4: unified field U=βP+γE+δL (v8)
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

# Cross-build telemetry (Omega Loop)
from luminark.omega_loop import (
    OmegaLoop,
    NSDTEvent,
    RoutingRule,
    install_default_rules,
    logistics_crisis_to_kairos,
    grid_stress_to_overwatch,
    any_critical_to_defense,
)

# Domain bridges
from luminark.sap_domain_bridge import (
    LogisticsMetrics, logistics_to_nsdt,
    BiometricMetrics, biometric_to_nsdt,
    GridMetrics,      grid_to_nsdt,
)

__all__ = [
    # Engine factory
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
    # Omega Loop
    "OmegaLoop",
    "NSDTEvent",
    "RoutingRule",
    "install_default_rules",
    "logistics_crisis_to_kairos",
    "grid_stress_to_overwatch",
    "any_critical_to_defense",
    # Domain bridges
    "LogisticsMetrics", "logistics_to_nsdt",
    "BiometricMetrics", "biometric_to_nsdt",
    "GridMetrics",      "grid_to_nsdt",
]
