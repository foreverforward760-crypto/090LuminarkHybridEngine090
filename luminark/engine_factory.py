"""
luminark/engine_factory.py  –  Factory and adapter for all four LUMINARK builds.

Usage:
    from luminark import create_engine, EngineConfig, NSDTVector

    # By string alias
    engine = create_engine("overwatch")
    engine = create_engine("kairos")
    engine = create_engine("defense")
    engine = create_engine("unified")

    # By config object
    cfg = EngineConfig(build="unified", temperature=0.4, uf_alpha=2.0)
    engine = create_engine(cfg)

    # Common interface (all builds)
    nsdt = NSDTVector(complexity=6.5, stability=3.0, tension=7.0, adaptability=2.5, coherence=3.0)
    result = engine.analyze(nsdt)          # → SAPAnalysisResult
    print(result.summary())

All four builds expose the same .analyze() method.
Build-specific extras are in result.lyapunov, result.unified_field, result.therapeutic_note.
"""

import os
import sys
from typing import Union

from luminark.config import EngineConfig, PRESETS
from luminark.sap_types import (
    NSDTVector, SAPAnalysisResult, LyapunovState, UnifiedFieldState,
    SAP_STAGE_NAMES, SAP_STAGE_ARCS,
)

_REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BUILD_DIRS = {
    "overwatch": os.path.join(_REPO_ROOT, "build1_overwatch_strict"),
    "kairos":    os.path.join(_REPO_ROOT, "build2_kairos"),
    "defense":   os.path.join(_REPO_ROOT, "build3_active_defense"),
    "unified":   os.path.join(_REPO_ROOT, "build4_unified_field"),
}


def _add_build_path(build: str) -> None:
    p = BUILD_DIRS[build]
    if p not in sys.path:
        sys.path.insert(0, p)


# ---------------------------------------------------------------------------
# Engine adapters  –  wrap each build's engine in the common interface
# ---------------------------------------------------------------------------

class _OverwatchAdapter:
    """Adapter for Build 1 (Overwatch Strict v6.5)."""

    def __init__(self, cfg: EngineConfig):
        _add_build_path("overwatch")
        from nsdt_engine_v65 import NSDataTEngine          # type: ignore
        from sap_datastructures import (                   # type: ignore
            NSDataT as _NSDataT, TrapScoreResult, TemporalSnapshot
        )
        # Build 1 engine was designed as a drop-in: TrapScoreResult must be
        # injected into its module namespace before calling analyze_full.
        import nsdt_engine_v65 as _eng_mod                # type: ignore
        _eng_mod.TrapScoreResult = TrapScoreResult
        self._engine = NSDataTEngine(temperature=cfg.temperature, beta=cfg.beta)
        self._NSDataT = _NSDataT
        self.build = "overwatch"

    def _wrap(self, nsdt: NSDTVector) -> object:
        return self._NSDataT(
            complexity=nsdt.complexity, stability=nsdt.stability,
            tension=nsdt.tension, adaptability=nsdt.adaptability,
            coherence=nsdt.coherence, source=nsdt.source, domain=nsdt.domain,
        )

    def analyze(self, nsdt: NSDTVector, system_id: str = "default") -> SAPAnalysisResult:
        _nsdt = self._wrap(nsdt)
        result = self._engine.analyze_full(_nsdt, system_id)
        post = result.get("posterior", [0.1]*10)
        stage = result.get("stage", 0)               # build1 uses "stage" not "dominant_stage"
        energy = result.get("trap_energy", 0.0)
        normalized = min(100.0, energy * 100.0)
        if normalized < 25: risk = "LOW"
        elif normalized < 50: risk = "MODERATE"
        elif normalized < 75: risk = "HIGH"
        else: risk = "CRITICAL"
        colors = {"LOW": "GREEN", "MODERATE": "YELLOW", "HIGH": "ORANGE", "CRITICAL": "RED"}
        return SAPAnalysisResult(
            build="overwatch",
            stage=stage,
            stage_name=SAP_STAGE_NAMES.get(stage, ""),
            stage_arc=SAP_STAGE_ARCS.get(stage, ""),
            dominant_prob=max(post) if post else 0.0,
            expected_stage=result.get("expected_stage", 0.0),
            entropy=result.get("entropy", 0.0),
            trap_energy=energy,
            micro_position=result.get("micro_position", float(stage)),
            risk_level=risk,
            alert_color=colors[risk],
            geometric_valid=result.get("geometric_valid", True),
            posterior=post,
            nsdt=nsdt,
        )


class _DefenseAdapter:
    """Adapter for Build 3 (Active Defense v7)."""

    def __init__(self, cfg: EngineConfig):
        _add_build_path("defense")
        from nsdt_engine_v7 import NSDataTEngine, NSDataT as _NSDataT  # type: ignore
        self._engine = NSDataTEngine(
            temperature=cfg.temperature, beta=cfg.beta,
            w_H=cfg.w_H, w_E=cfg.w_E, w_v=cfg.w_v,
        )
        self._NSDataT = _NSDataT
        self.build = "defense"

    def _wrap(self, nsdt: NSDTVector) -> object:
        return self._NSDataT(
            complexity=nsdt.complexity, stability=nsdt.stability,
            tension=nsdt.tension, adaptability=nsdt.adaptability,
            coherence=nsdt.coherence, source=nsdt.source, domain=nsdt.domain,
        )

    def analyze(self, nsdt: NSDTVector, system_id: str = "default") -> SAPAnalysisResult:
        _nsdt = self._wrap(nsdt)
        result = self._engine.analyze_full(_nsdt, system_id)
        post = result.get("posterior", [0.1]*10)
        stage = result.get("stage", 0)               # build3 uses "stage" not "dominant_stage"
        energy = result.get("trap_energy", 0.0)
        normalized = min(100.0, energy * 100.0)
        if normalized < 25: risk = "LOW"
        elif normalized < 50: risk = "MODERATE"
        elif normalized < 75: risk = "HIGH"
        else: risk = "CRITICAL"
        colors = {"LOW": "GREEN", "MODERATE": "YELLOW", "HIGH": "ORANGE", "CRITICAL": "RED"}

        lv = result.get("lyapunov", {})
        lyap = LyapunovState(
            entropy=result.get("entropy", 0.0),
            energy=energy,
            velocity=0.0,
            V=lv.get("V", 0.0),
            action=lv.get("recommended_action", "HOLD"),  # correct key name
        ) if lv else None

        return SAPAnalysisResult(
            build="defense",
            stage=stage,
            stage_name=SAP_STAGE_NAMES.get(stage, ""),
            stage_arc=SAP_STAGE_ARCS.get(stage, ""),
            dominant_prob=max(post) if post else 0.0,
            expected_stage=result.get("expected_stage", 0.0),
            entropy=result.get("entropy", 0.0),
            trap_energy=energy,
            micro_position=result.get("micro_position", float(stage)),
            risk_level=risk,
            alert_color=colors[risk],
            geometric_valid=result.get("geometric_valid", True),
            posterior=post,
            nsdt=nsdt,
            lyapunov=lyap,
            defense_action=lv.get("recommended_action"),
        )


class _UnifiedAdapter:
    """Adapter for Build 4 (Unified Field v8)."""

    def __init__(self, cfg: EngineConfig):
        _add_build_path("unified")
        from nsdt_engine_v8 import NSDataTEngineV8, NSDataT as _NSDataT  # type: ignore
        self._engine = NSDataTEngineV8(
            temperature=cfg.temperature, beta=cfg.beta,
            w_H=cfg.w_H, w_E=cfg.w_E, w_v=cfg.w_v,
            uf_alpha=cfg.uf_alpha, uf_beta=cfg.uf_beta,
            uf_gamma=cfg.uf_gamma, uf_delta=cfg.uf_delta,
        )
        self._NSDataT = _NSDataT
        self.build = "unified"

    def _wrap(self, nsdt: NSDTVector) -> object:
        return self._NSDataT(
            complexity=nsdt.complexity, stability=nsdt.stability,
            tension=nsdt.tension, adaptability=nsdt.adaptability,
            coherence=nsdt.coherence, source=nsdt.source, domain=nsdt.domain,
        )

    def analyze(self, nsdt: NSDTVector, system_id: str = "default") -> SAPAnalysisResult:
        import numpy as np
        _nsdt = self._wrap(nsdt)
        result = self._engine.analyse_v8(_nsdt, system_id)
        post = result.get("posterior", [0.1]*10)
        stage = result.get("stage", 0)               # build4 inherits "stage" key from v7
        energy = result.get("trap_energy", 0.0)
        normalized = min(100.0, energy * 100.0)
        if normalized < 25: risk = "LOW"
        elif normalized < 50: risk = "MODERATE"
        elif normalized < 75: risk = "HIGH"
        else: risk = "CRITICAL"
        colors = {"LOW": "GREEN", "MODERATE": "YELLOW", "HIGH": "ORANGE", "CRITICAL": "RED"}

        lv = result.get("lyapunov", {})
        lyap = LyapunovState(
            entropy=result.get("entropy", 0.0),
            energy=energy,
            velocity=0.0,
            V=lv.get("V", 0.0),
            action=lv.get("recommended_action", "HOLD"),  # correct key name
        ) if lv else None

        uf_parts = result.get("unified_field_components", {})
        uf_val = result.get("unified_field", 0.0)
        x = np.array(nsdt.to_list())
        grad = self._engine.unified_field_gradient(x).tolist()
        uf = UnifiedFieldState(
            U=uf_val,
            G=uf_parts.get("G", 0.0),
            P=uf_parts.get("P", 0.0),
            E=uf_parts.get("E", 0.0),
            L=uf_parts.get("L", 0.0),
            gradient=grad,
        )

        return SAPAnalysisResult(
            build="unified",
            stage=stage,
            stage_name=SAP_STAGE_NAMES.get(stage, ""),
            stage_arc=SAP_STAGE_ARCS.get(stage, ""),
            dominant_prob=max(post) if post else 0.0,
            expected_stage=result.get("expected_stage", 0.0),
            entropy=result.get("entropy", 0.0),
            trap_energy=energy,
            micro_position=result.get("micro_position", float(stage)),
            risk_level=risk,
            alert_color=colors[risk],
            geometric_valid=result.get("geometric_valid", True),
            posterior=post,
            nsdt=nsdt,
            lyapunov=lyap,
            defense_action=lv.get("recommended_action"),
            unified_field=uf,
        )


class _KairosAdapter:
    """
    Adapter for Build 2 (Kairos Therapeutic).
    Kairos runs as an HTTP API (uvicorn api_kairos:app --port 8002).
    This adapter calls it via requests, with a graceful fallback if not running.
    """

    def __init__(self, cfg: EngineConfig, base_url: str = "http://localhost:8002"):
        self.base_url = base_url.rstrip("/")
        self.allow_regression = cfg.allow_regression
        self.build = "kairos"

    def analyze(self, nsdt: NSDTVector, system_id: str = "default") -> SAPAnalysisResult:
        try:
            import requests
            payload = {
                "system_id": system_id,
                "nsdt": nsdt.to_list(),
                "allow_regression": self.allow_regression,
            }
            resp = requests.post(f"{self.base_url}/analyze", json=payload, timeout=10)
            resp.raise_for_status()
            r = resp.json()
        except Exception as exc:
            # Kairos API not running — return a minimal result with error note
            return SAPAnalysisResult(
                build="kairos",
                stage=0,
                stage_name="PLENARA",
                stage_arc="neutral",
                nsdt=nsdt,
                extras={"error": str(exc), "note": "Start Kairos API: uvicorn api_kairos:app --port 8002"},
            )

        stage = r.get("dominant_stage", 0)
        energy = r.get("trap_energy", 0.0)
        post = r.get("posterior", [0.1]*10)
        return SAPAnalysisResult(
            build="kairos",
            stage=stage,
            stage_name=SAP_STAGE_NAMES.get(stage, ""),
            stage_arc=SAP_STAGE_ARCS.get(stage, ""),
            dominant_prob=max(post) if post else 0.0,
            expected_stage=r.get("expected_stage", 0.0),
            entropy=r.get("entropy", 0.0),
            trap_energy=energy,
            micro_position=float(stage),
            risk_level="LOW",
            alert_color="GREEN",
            geometric_valid=True,
            posterior=post,
            nsdt=nsdt,
            therapeutic_note=r.get("therapeutic_note"),
            regression_risk=r.get("regression_risk"),
        )


# ---------------------------------------------------------------------------
# Public factory function
# ---------------------------------------------------------------------------

def create_engine(
    build_or_config: Union[str, EngineConfig] = "overwatch",
    **kwargs,
) -> Union[_OverwatchAdapter, _DefenseAdapter, _UnifiedAdapter, _KairosAdapter]:
    """
    Instantiate any LUMINARK build engine via a clean, uniform interface.

    Parameters
    ----------
    build_or_config : str or EngineConfig
        Either a build name string ("overwatch", "kairos", "defense", "unified")
        or a fully specified EngineConfig object.
        String aliases also accepted: "strict"→"overwatch", "v8"→"unified",
        "active_defense"→"defense", "therapeutic"→"kairos".

    **kwargs : passed to EngineConfig if build_or_config is a string.

    Returns
    -------
    Engine adapter with a .analyze(nsdt, system_id) → SAPAnalysisResult interface.

    Examples
    --------
    >>> engine = create_engine("overwatch")
    >>> engine = create_engine("unified", temperature=0.4, uf_alpha=2.0)
    >>> engine = create_engine(EngineConfig(build="defense", w_E=3.0))
    >>> engine = create_engine(PRESETS["infrastructure"])
    """
    # Resolve aliases
    _aliases = {
        "strict": "overwatch", "v65": "overwatch",
        "v8": "unified", "v7": "defense",
        "active_defense": "defense",
        "therapeutic": "kairos", "healing": "kairos",
    }

    if isinstance(build_or_config, str):
        build = _aliases.get(build_or_config, build_or_config)
        cfg = EngineConfig(build=build, **kwargs)
    else:
        cfg = build_or_config
        cfg.build = _aliases.get(cfg.build, cfg.build)

    cfg.validate()

    dispatch = {
        "overwatch": _OverwatchAdapter,
        "defense":   _DefenseAdapter,
        "unified":   _UnifiedAdapter,
        "kairos":    _KairosAdapter,
    }

    if cfg.build not in dispatch:
        raise ValueError(f"Unknown build '{cfg.build}'. Choose from: {list(dispatch)}")

    return dispatch[cfg.build](cfg)
