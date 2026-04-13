"""
nsdt_engine_v8.py – NSDataTEngine v8: Unified Field Integration
LUMINARK Overwatch v8

Architecture upgrade from v7:

  v7: Geometry, Probability, Energy, Lyapunov ran as PARALLEL systems.
      analyze_full() assembled outputs post-hoc.

  v8: All four subsystems are integrated into a SINGLE field equation
      (SAPUnifiedField) evaluated once per call. Lyapunov instability
      from trace history feeds back into posterior temperature, closing
      the control loop.

Backward compatibility:
  - All v7 public method signatures preserved.
  - analyze_full() output is a superset of v7 output (new keys added).
  - record_snapshot(), get_history(), recommend_defense_action() unchanged.

New in v8:
  - analyze_full() uses SAPUnifiedField (single evaluation, not four calls)
  - _get_current_dv_dt(): extracts Lyapunov instability from trace history
  - stability_feedback: dV/dt from scanner modulates posterior temperature
  - UnifiedFieldResult embedded in analyze_full() output under "unified_field"
  - Interface contract document in module docstring

Interface Contract
------------------
All public methods accept/return the same types as v7.
analyze_full() adds:
  "unified_field"     : dict  – full UnifiedFieldResult serialised
  "stability_feedback": float – dV/dt fed into field equation
  "field_temperature" : float – effective temperature after Lyapunov adjustment
"""

import math
import datetime
import numpy as np
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, field

from sap_geometry_engine import SAPGeometry, STAGE_CENTROIDS, AXIS_WEIGHTS, AXIS_SCALES
from sap_energy_layer import SAPEnergy
from sap_lyapunov import LyapunovController, LyapunovVulnerabilityScanner
from sap_unified_field import SAPUnifiedField, UnifiedFieldResult

# v7 data structures — preserved exactly for compatibility
STAGE_LABELS = {
    0: ("PLENARA",      "Dormant/Reserve",      "Fully quiescent — optimal reserve margin"),
    1: ("SEED",         "Initializing",          "Component spin-up, first load uptake"),
    2: ("EMERGENCE",    "Early Operational",     "Activating subsystems, load rising normally"),
    3: ("BREAKTHROUGH", "Peak Performance",      "Maximum efficiency — breakthrough output"),
    4: ("FOUNDATION",   "Stable Baseline",       "Normal ops, healthy redundancy active"),
    5: ("THRESHOLD",    "Pre-Stress Warning",    "Approaching operational limits — MONITOR"),
    6: ("EXPRESSION",   "Adaptive Stress",       "System compensating — WATCH CLOSELY"),
    7: ("CRISIS",       "Failure Trajectory",    "Cascading risk detected — INTERVENE NOW"),
    8: ("RIGIDITY",     "Permanence Trap",       "Adaptation blocked — EMERGENCY PROTOCOL"),
    9: ("VOID",         "Terminal/Renewal",      "Forced shutdown OR full restoration"),
}


@dataclass
class NSDataT:
    complexity:   float = 5.0
    stability:    float = 5.0
    tension:      float = 5.0
    adaptability: float = 5.0
    coherence:    float = 5.0
    timestamp: str = field(default_factory=lambda: datetime.datetime.now().isoformat())
    source: str = "manual"
    domain: str = "power_grid"

    def to_vector(self) -> List[float]:
        return [self.complexity, self.stability, self.tension,
                self.adaptability, self.coherence]

    def to_dict(self) -> Dict:
        return {
            "complexity":   self.complexity,
            "stability":    self.stability,
            "tension":      self.tension,
            "adaptability": self.adaptability,
            "coherence":    self.coherence,
            "timestamp":    self.timestamp,
            "source":       self.source,
            "domain":       self.domain,
        }


@dataclass
class TrapScoreResult:
    raw_score:        float = 0.0
    normalized_score: float = 0.0
    rigidity_index:   float = 0.0
    adaptability_norm: float = 0.0
    stage:            int   = 0
    risk_level:       str   = "LOW"

    @property
    def alert_color(self) -> str:
        return {"LOW": "GREEN", "MODERATE": "YELLOW",
                "HIGH": "ORANGE", "CRITICAL": "RED"}.get(self.risk_level, "GRAY")


@dataclass
class TemporalSnapshot:
    timestamp:  str
    nsdt:       NSDataT
    stage:      int
    trap_score: float
    domain:     str
    event_tag:  str = ""
    dv_dt:      float = 0.0   # v8: Lyapunov instability rate at time of snapshot


class NSDataTEngine:
    """
    v8 engine: single unified field equation.
    All four subsystems (geometry, probability, energy, Lyapunov) evaluated
    in one closed-loop call to SAPUnifiedField.evaluate().
    """

    def __init__(self,
                 base_temperature: float = 0.5,
                 beta: float = 0.8,
                 gamma: float = 0.4,
                 w_H: float = 1.0,
                 w_E: float = 2.0,
                 w_v: float = 0.5):
        self.field = SAPUnifiedField(
            base_temperature=base_temperature,
            beta=beta,
            gamma=gamma,
            w_H=w_H,
            w_E=w_E,
            w_v=w_v,
        )
        self.geometry = SAPGeometry()
        self.lyapunov = LyapunovController(w_H=w_H, w_E=w_E, w_v=w_v)
        self.scanner = LyapunovVulnerabilityScanner()
        self._history: Dict[str, List[TemporalSnapshot]] = {}

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _prev_stage(self, system_id: str) -> Optional[int]:
        hist = self._history.get(system_id, [])
        return hist[-1].stage if hist else None

    def _get_velocity(self, system_id: str) -> float:
        hist = self._history.get(system_id, [])
        if len(hist) < 2:
            return 0.0
        try:
            t1 = datetime.datetime.fromisoformat(hist[-2].timestamp).timestamp()
            t2 = datetime.datetime.fromisoformat(hist[-1].timestamp).timestamp()
            dt = max(1e-3, t2 - t1)
        except Exception:
            dt = 1.0
        return (hist[-1].stage - hist[-2].stage) / dt

    def _get_current_dv_dt(self, system_id: str) -> float:
        """
        Extract the most recent Lyapunov instability rate from the trace history.
        Feeds back into the unified field equation as the stability_feedback term.
        Returns 0.0 if history is too short for meaningful rate estimation.
        """
        hist = self._history.get(system_id, [])
        if len(hist) < 3:
            return 0.0

        # Build a mini trace from the last min(20, len) snapshots
        window = hist[-20:]
        try:
            trace = np.array([s.nsdt.to_vector() for s in window])
            timestamps = np.array([
                datetime.datetime.fromisoformat(s.timestamp).timestamp()
                for s in window
            ])
            result = self.scanner.scan_code_path(trace, timestamps)
            vulns = result.get("vulnerabilities", [])
            if vulns:
                # Use the most recent instability dV value
                return float(vulns[-1].get("dV_dt", 0.0))
        except Exception:
            pass
        return 0.0

    def _detect_cynical_loop(self, system_id: str, window: int = 10) -> bool:
        hist = self._history.get(system_id, [])
        if len(hist) < 3:
            return False
        stages = [s.stage for s in hist[-window:]]
        for i in range(len(stages) - 2):
            if stages[i] == 8 and stages[i+1] == 7 and stages[i+2] == 8:
                return True
        alt = sum(
            1 for i in range(len(stages) - 1)
            if stages[i] in (7, 8) and stages[i+1] in (7, 8) and stages[i] != stages[i+1]
        )
        return alt >= 2

    # ------------------------------------------------------------------
    # Core field evaluation (single unified call)
    # ------------------------------------------------------------------

    def _evaluate_field(self, nsdt: NSDataT, system_id: str) -> UnifiedFieldResult:
        """
        Single unified field evaluation. All four subsystems run here.
        """
        x = nsdt.to_vector()
        prev = self._prev_stage(system_id)
        velocity = self._get_velocity(system_id)
        dv_dt = self._get_current_dv_dt(system_id)
        cynical = self._detect_cynical_loop(system_id)
        return self.field.evaluate(
            x=x,
            prev_stage=prev,
            dv_dt=dv_dt,
            velocity=velocity,
            cynical_loop=cynical,
        )

    # ------------------------------------------------------------------
    # Public API — v7 compatible signatures
    # ------------------------------------------------------------------

    def calculate_stage(self, nsdt: NSDataT, system_id: str = "default") -> int:
        result = self._evaluate_field(nsdt, system_id)
        return result.corrected_stage

    def calculate_micro_position(self, nsdt: NSDataT, stage: int) -> float:
        x = nsdt.to_vector()
        return SAPGeometry.compute_micro_position(
            x, stage, STAGE_CENTROIDS, AXIS_WEIGHTS, AXIS_SCALES
        )

    def calculate_trap_score(self, nsdt: NSDataT, stage: int) -> Tuple[TrapScoreResult, List[float]]:
        x = nsdt.to_vector()
        posterior = np.array(self.field._softmax(
            self.field._raw_logits(np.array(x)),
            self.field.base_temperature
        ))
        energy = SAPEnergy.compute_total_energy(x, posterior)
        normalized = min(100.0, energy * 100.0)
        grad = SAPEnergy.compute_gradient(x, posterior)
        rigidity = (nsdt.tension + (10.0 - nsdt.stability)) / 20.0
        adapt_norm = nsdt.adaptability / 10.0
        if normalized < 25:   risk = "LOW"
        elif normalized < 50: risk = "MODERATE"
        elif normalized < 75: risk = "HIGH"
        else:                  risk = "CRITICAL"
        return TrapScoreResult(
            raw_score=energy,
            normalized_score=round(normalized, 1),
            rigidity_index=round(rigidity, 3),
            adaptability_norm=round(adapt_norm, 3),
            stage=stage,
            risk_level=risk,
        ), grad

    def calculate_trap_score_legacy(self, nsdt: NSDataT, stage: int) -> TrapScoreResult:
        trap, _ = self.calculate_trap_score(nsdt, stage)
        return trap

    def check_inversion_principle(self, nsdt: NSDataT, stage: int) -> Dict:
        result = self._evaluate_field(nsdt, "inversion_check")
        meta = SAPGeometry.get_metadata(stage)
        inversion_active = (
            meta.get("physical_stability", True) and
            result.total_trap_energy > 0.6 and
            result.entropy < 1.0
        )
        if stage == 8:
            inv_type = "RIGIDITY_COLLAPSE"
        elif inversion_active:
            inv_type = "STRUCTURAL_OVERSTABILITY"
        else:
            inv_type = "NONE"
        return {
            "inversion_active": inversion_active,
            "inversion_type": inv_type,
            "physical_stability": round(nsdt.stability / 10.0, 2),
            "adaptive_coherence": round(nsdt.coherence / 10.0, 2),
            "stage8_signature": (stage == 8 and nsdt.stability >= 7.0 and nsdt.adaptability <= 3.0),
            "uri_pattern_detected": (nsdt.stability >= 6.5 and nsdt.tension >= 7.5 and nsdt.adaptability <= 2.5),
            "warning": (
                "INVERSION ACTIVE – structural stability masks internal brittleness."
                if inversion_active else "No inversion detected."
            ),
            "sap_context": meta.get("name", ""),
        }

    def predict_trajectory(self, history: List[TemporalSnapshot]) -> Dict:
        if len(history) < 2:
            return {"prediction": "INSUFFICIENT_DATA", "confidence": 0.0}
        recent = history[-5:]
        expected_vals = []
        entropy_vals = []
        dv_dt_vals = []
        for snap in recent:
            fr = self._evaluate_field(snap.nsdt, "_trajectory")
            expected_vals.append(fr.expected_stage)
            entropy_vals.append(fr.entropy)
            dv_dt_vals.append(snap.dv_dt)

        velocity = expected_vals[-1] - expected_vals[0]
        entropy_delta = entropy_vals[-1] - entropy_vals[0]
        avg_instability = float(np.mean(dv_dt_vals))

        # v8: instability rate influences trajectory classification
        if velocity > 1.5 and entropy_delta < -0.2:
            trajectory, warning_hours, confidence = "LOCKING_IN_FAILURE", 6, 0.92
        elif velocity > 1.0 or avg_instability > 0.5:
            trajectory, warning_hours, confidence = "ACCELERATING_RISK", 12, 0.85
        elif velocity < -1.0:
            trajectory, warning_hours, confidence = "RECOVERY", 72, 0.80
        elif entropy_vals[-1] > 2.0:
            trajectory, warning_hours, confidence = "UNSTABLE_UNCERTAIN", 24, 0.70
        else:
            trajectory, warning_hours, confidence = "STABLE", 72, 0.65

        stages = [s.stage for s in recent]
        traps = [s.trap_score for s in recent]
        return {
            "trajectory": trajectory,
            "current_stage": stages[-1],
            "stage_trend": stages[-1] - stages[0],
            "trap_trend": round(traps[-1] - traps[0], 3) if len(traps) > 1 else 0,
            "warning_window_hours": warning_hours,
            "confidence": confidence,
            "velocity": round(velocity, 3),
            "entropy_delta": round(entropy_delta, 3),
            "avg_instability": round(avg_instability, 4),
            "recommended_action": self._get_action(trajectory, stages[-1]),
        }

    def _get_action(self, trajectory: str, stage: int) -> str:
        if trajectory in ("LOCKING_IN_FAILURE", "ACCELERATING_RISK") or stage >= 8:
            return "EMERGENCY_PROTOCOL: Immediate intervention required"
        if trajectory == "UNSTABLE_UNCERTAIN" or stage == 7:
            return "ELEVATED_ALERT: Increase monitoring, prepare for escalation"
        if stage >= 5:
            return "WATCH_ALERT: Monitor every 15 minutes"
        if stage == 4:
            return "ROUTINE: Continue scheduled maintenance"
        if stage <= 2:
            return "OPTIMIZE: System underutilized"
        return "MONITOR: Standard observation"

    def recommend_defense_action(self, nsdt: NSDataT, system_id: str = "default") -> str:
        result = self._evaluate_field(nsdt, system_id)
        return result.lyapunov_action

    # ------------------------------------------------------------------
    # v8: analyze_full — single evaluation, unified output
    # ------------------------------------------------------------------

    def analyze_full(self, nsdt: NSDataT, system_id: str = "default") -> Dict:
        """
        Complete analysis via unified field equation.
        Single call to SAPUnifiedField.evaluate() — no redundant re-computation.

        v7-compatible keys preserved. New v8 keys:
          "unified_field"      : full UnifiedFieldResult as dict
          "stability_feedback" : dV/dt fed into field equation
          "field_temperature"  : effective temperature (base + Lyapunov adjustment)
          "posterior_raw"      : posterior before energy+stability modulation
        """
        fr = self._evaluate_field(nsdt, system_id)
        inversion = self.check_inversion_principle(nsdt, fr.corrected_stage)

        return {
            # --- v7 compatible ---
            "stage":              fr.corrected_stage,
            "expected_stage":     fr.expected_stage,
            "micro_position":     fr.micro_position,
            "posterior":          fr.posterior_modulated,
            "entropy":            fr.entropy,
            "trap_energy":        fr.total_trap_energy,
            "trap_normalized":    round(fr.total_trap_energy * 100.0, 1),
            "energy_gradient":    fr.energy_gradient,
            "arc":                fr.arc,
            "geometric_valid":    fr.geometric_valid,
            "inversion_active":   inversion["inversion_active"],
            "inversion_type":     inversion["inversion_type"],
            "stage_metadata":     {"name": fr.stage_name, "arc": fr.arc},
            "lyapunov": {
                "V":                    fr.lyapunov_V,
                "recommended_action":   fr.lyapunov_action,
                "weights": {
                    "w_H": self.field.w_H,
                    "w_E": self.field.w_E,
                    "w_v": self.field.w_v,
                },
                "cynical_loop_detected": self._detect_cynical_loop(system_id),
            },
            # --- v8 new ---
            "posterior_raw":      fr.posterior_raw,
            "stability_feedback": fr.dv_dt,
            "field_temperature":  fr.field_temperature,
            "stability_penalty":  fr.stability_penalty,
            "trap_energy_per_stage": fr.trap_energy_per_stage,
            "unified_field":      self.field.to_dict(fr),
        }

    # ------------------------------------------------------------------
    # History management
    # ------------------------------------------------------------------

    def record_snapshot(self, system_id: str, nsdt: NSDataT,
                        event_tag: str = "") -> TemporalSnapshot:
        stage = self.calculate_stage(nsdt, system_id)
        trap_result, _ = self.calculate_trap_score(nsdt, stage)
        dv_dt = self._get_current_dv_dt(system_id)
        snap = TemporalSnapshot(
            timestamp=nsdt.timestamp,
            nsdt=nsdt,
            stage=stage,
            trap_score=trap_result.raw_score,
            domain=nsdt.domain,
            event_tag=event_tag,
            dv_dt=dv_dt,
        )
        self._history.setdefault(system_id, []).append(snap)
        if len(self._history[system_id]) > 500:
            self._history[system_id] = self._history[system_id][-500:]
        return snap

    def get_history(self, system_id: str) -> List[TemporalSnapshot]:
        return self._history.get(system_id, [])
