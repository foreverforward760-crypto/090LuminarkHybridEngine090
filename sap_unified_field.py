"""
sap_unified_field.py – Unified SAP Field Equation
LUMINARK Overwatch v8

Closes the integration gap identified after the v7 red-team pass:

    Geometry constrains  →  Probability estimates
    Energy penalizes     →  Lyapunov governs evolution

Previously these were four parallel systems. This module binds them into a
single closed-loop field equation:

    P_modulated(s|x) ∝ P_raw(s|x) · exp(-β·E(s,x)) · exp(-γ·dV/dt)

Where:
  - P_raw      : raw Bayesian posterior from SAPConstrainedBayesian
  - E(s, x)    : per-stage trap energy from SAPEnergy
  - dV/dt      : Lyapunov instability rate from LyapunovVulnerabilityScanner
  - β          : energy modulation coefficient (default 0.8, from v6.5)
  - γ          : stability modulation coefficient (new in v8)

The geometry adjacency matrix acts as a hard mask (zero weight for
forbidden transitions) BEFORE any soft modulation occurs.

Interface Contract
------------------
Input:  x          – List[float] of length 5 (NSDT: C, S, T, A, Coh), range [0, 10]
        prev_stage – Optional[int] – previous SAP stage (for geometric masking)
        dv_dt      – float – Lyapunov instability rate for current trace window
                     (produced by LyapunovVulnerabilityScanner; 0.0 if no trace)

Output: UnifiedFieldResult dataclass with all computed quantities.

No external side effects. Fully deterministic given identical inputs.
"""

import numpy as np
from dataclasses import dataclass, field
from typing import List, Optional, Dict
from sap_geometry_engine import (
    SAPGeometry, STAGE_CENTROIDS, AXIS_WEIGHTS, AXIS_SCALES, STAGE_METADATA
)
from sap_energy_layer import SAPEnergy


@dataclass
class UnifiedFieldResult:
    """
    Complete output of a single SAP Unified Field evaluation.
    All float fields are rounded to 6 decimal places for determinism.
    """
    # --- Geometry ---
    geometric_valid: bool          # was transition geometrically permitted?
    corrected_stage: int           # stage after geometric enforcement
    micro_position: float          # continuous position on centroid axis

    # --- Probability ---
    posterior_raw: List[float]     # posterior before energy + stability modulation
    posterior_modulated: List[float]  # posterior after full field equation
    dominant_stage: int            # argmax of posterior_modulated
    expected_stage: float          # E[stage] under modulated posterior
    entropy: float                 # Shannon entropy of modulated posterior (nats)

    # --- Energy ---
    trap_energy_per_stage: List[float]   # E(s, x) for all 10 stages
    total_trap_energy: float             # E[E(s,x)] under modulated posterior
    energy_gradient: List[float]         # ∂E/∂x (5D finite-difference)

    # --- Lyapunov ---
    dv_dt: float                   # input instability rate
    lyapunov_V: float              # V(H, E_total, velocity) at current state
    stability_penalty: float       # γ * dv_dt applied to logits
    lyapunov_action: str           # recommended defense action

    # --- Unified ---
    field_temperature: float       # effective temperature (base + Lyapunov adjustment)
    arc: str                       # SAP arc label for dominant stage
    stage_name: str                # human-readable stage name


def _weighted_distance(x: np.ndarray, centroid: np.ndarray,
                       weights: List[float], scales: List[float]) -> float:
    diff = (x - centroid) / np.array(scales)
    return float(np.sqrt(np.sum(np.array(weights) * diff * diff)))


class SAPUnifiedField:
    """
    The unified SAP field equation.

    Parameters
    ----------
    base_temperature : float  – base softmax temperature (default 0.5)
    beta             : float  – energy modulation coefficient (default 0.8)
    gamma            : float  – Lyapunov stability modulation coefficient (default 0.4)
    w_H, w_E, w_v    : float  – Lyapunov V weights (default 1.0, 2.0, 0.5)
    """

    def __init__(self,
                 base_temperature: float = 0.5,
                 beta: float = 0.8,
                 gamma: float = 0.4,
                 w_H: float = 1.0,
                 w_E: float = 2.0,
                 w_v: float = 0.5):
        self.base_temperature = base_temperature
        self.beta = beta
        self.gamma = gamma
        self.w_H = w_H
        self.w_E = w_E
        self.w_v = w_v
        self.geometry = SAPGeometry()
        self.centroids = {k: np.array(v, dtype=float) for k, v in STAGE_CENTROIDS.items()}
        self.weights = AXIS_WEIGHTS
        self.scales = AXIS_SCALES

    # ------------------------------------------------------------------
    # Step 1 – Raw logits from geometry (distance-based)
    # ------------------------------------------------------------------

    def _raw_logits(self, x: np.ndarray) -> np.ndarray:
        """Negative weighted distances → raw logits (closer = higher logit)."""
        return np.array([
            -_weighted_distance(x, self.centroids[s], self.weights, self.scales)
            for s in range(10)
        ])

    # ------------------------------------------------------------------
    # Step 2 – Geometric mask (hard adjacency enforcement)
    # ------------------------------------------------------------------

    def _apply_geometric_mask(self, logits: np.ndarray,
                               prev_stage: Optional[int]) -> np.ndarray:
        """
        Zero out logits for geometrically forbidden transitions.
        This is a hard constraint — no amount of energy or stability
        modulation can override a geometric violation.
        """
        if prev_stage is None:
            return logits
        mask = self.geometry.get_adjacency()[prev_stage]  # shape (10,)
        return np.where(mask > 0, logits, -np.inf)

    # ------------------------------------------------------------------
    # Step 3 – Energy modulation: logits -= β · E(s, x)
    # ------------------------------------------------------------------

    def _apply_energy_modulation(self, logits: np.ndarray,
                                  x: List[float]) -> tuple:
        """
        Deform the probability landscape with per-stage trap energies.
        Returns (modulated_logits, energy_per_stage).
        """
        energies = np.array([SAPEnergy.trap_energy(s, x) for s in range(10)])
        modulated = logits - self.beta * energies
        return modulated, energies.tolist()

    # ------------------------------------------------------------------
    # Step 4 – Lyapunov stability modulation: logits -= γ · dV/dt
    # ------------------------------------------------------------------

    def _apply_stability_modulation(self, logits: np.ndarray,
                                     dv_dt: float) -> tuple:
        """
        Apply Lyapunov instability rate as a uniform penalty across all logits.
        Higher instability increases effective temperature (more uncertainty),
        preventing overconfident posterior collapse during unstable traces.

        Returns (modulated_logits, stability_penalty, effective_temperature).
        """
        penalty = self.gamma * max(0.0, dv_dt)
        # Lyapunov penalty raises effective temperature (increases entropy)
        effective_temp = self.base_temperature + penalty
        effective_temp = max(0.05, effective_temp)  # floor to prevent NaN
        return logits - penalty, penalty, effective_temp

    # ------------------------------------------------------------------
    # Step 5 – Softmax with effective temperature
    # ------------------------------------------------------------------

    def _softmax(self, logits: np.ndarray, temperature: float) -> np.ndarray:
        logits_t = logits / temperature
        logits_t = logits_t - np.max(logits_t[np.isfinite(logits_t)], initial=0.0)
        exp = np.where(np.isfinite(logits_t), np.exp(logits_t), 0.0)
        total = np.sum(exp)
        if total == 0.0:
            # All logits were -inf (fully constrained): uniform over valid stages
            exp = np.where(np.isfinite(logits_t), 1.0, 0.0)
            total = np.sum(exp)
        return exp / total

    # ------------------------------------------------------------------
    # Lyapunov V computation
    # ------------------------------------------------------------------

    def _compute_lyapunov_V(self, entropy: float, total_energy: float,
                             velocity: float) -> float:
        return self.w_H * entropy + self.w_E * total_energy + self.w_v * (velocity ** 2)

    def _recommend_action(self, V: float, cynical_loop: bool = False) -> str:
        if cynical_loop:
            return "BREAK_PATTERN"
        if V > 5.0:
            return "INTERVENE"
        if V > 2.0:
            return "DAMPEN"
        return "HOLD"

    # ------------------------------------------------------------------
    # Main evaluation — the unified field equation
    # ------------------------------------------------------------------

    def evaluate(self,
                 x: List[float],
                 prev_stage: Optional[int] = None,
                 dv_dt: float = 0.0,
                 velocity: float = 0.0,
                 cynical_loop: bool = False) -> UnifiedFieldResult:
        """
        Evaluate the unified SAP field equation at point x.

        Parameters
        ----------
        x          : NSDT vector [C, S, T, A, Coh], each in [0, 10]
        prev_stage : previous SAP stage for geometric masking
        dv_dt      : Lyapunov instability rate (from scanner; 0.0 if no history)
        velocity   : stage velocity (for Lyapunov V; from engine history)
        cynical_loop : whether a 7↔8 oscillation loop has been detected

        Returns
        -------
        UnifiedFieldResult with all computed quantities.
        """
        x_arr = np.array(x, dtype=float)

        # --- Step 1: Raw logits from geometry ---
        raw_logits = self._raw_logits(x_arr)

        # --- Compute raw posterior (before any modulation, after geometry mask) ---
        masked_raw = self._apply_geometric_mask(raw_logits.copy(), prev_stage)
        posterior_raw = self._softmax(masked_raw, self.base_temperature).tolist()

        # --- Step 2: Hard geometric mask ---
        logits = self._apply_geometric_mask(raw_logits, prev_stage)

        # --- Geometric enforcement for stage assignment ---
        raw_dominant = int(np.argmax(np.where(np.isfinite(logits), logits, -np.inf)))
        corrected_stage, geo_valid = self.geometry.enforce_geometry(prev_stage, raw_dominant)

        # --- Step 3: Energy modulation ---
        logits, energy_per_stage = self._apply_energy_modulation(logits, x)

        # --- Step 4: Lyapunov stability modulation ---
        logits, stability_penalty, effective_temp = self._apply_stability_modulation(logits, dv_dt)

        # --- Step 5: Final posterior ---
        posterior_mod = self._softmax(logits, effective_temp)

        # --- Derived quantities ---
        dominant_stage = int(np.argmax(posterior_mod))
        expected_stage = float(np.sum(np.arange(10) * posterior_mod))
        entropy = float(-np.sum(posterior_mod * np.log(posterior_mod + 1e-12)))

        # --- Energy quantities ---
        total_trap_energy = float(
            SAPEnergy.compute_total_energy(x, posterior_mod)
        )
        energy_gradient = SAPEnergy.compute_gradient(x, posterior_mod)

        # --- Lyapunov ---
        lyapunov_V = self._compute_lyapunov_V(entropy, total_trap_energy, velocity)
        lyapunov_action = self._recommend_action(lyapunov_V, cynical_loop)

        # --- Micro position ---
        micro = SAPGeometry.compute_micro_position(
            x, corrected_stage, STAGE_CENTROIDS, self.weights, self.scales
        )

        # --- Stage metadata ---
        meta = STAGE_METADATA.get(corrected_stage, {})

        return UnifiedFieldResult(
            geometric_valid=geo_valid,
            corrected_stage=corrected_stage,
            micro_position=round(micro, 6),
            posterior_raw=[round(p, 6) for p in posterior_raw],
            posterior_modulated=[round(p, 6) for p in posterior_mod.tolist()],
            dominant_stage=dominant_stage,
            expected_stage=round(expected_stage, 6),
            entropy=round(entropy, 6),
            trap_energy_per_stage=[round(e, 6) for e in energy_per_stage],
            total_trap_energy=round(total_trap_energy, 6),
            energy_gradient=[round(g, 6) for g in energy_gradient],
            dv_dt=round(dv_dt, 6),
            lyapunov_V=round(lyapunov_V, 6),
            stability_penalty=round(stability_penalty, 6),
            lyapunov_action=lyapunov_action,
            field_temperature=round(effective_temp, 6),
            arc=meta.get("arc", "unknown"),
            stage_name=meta.get("name", "unknown"),
        )

    def to_dict(self, result: UnifiedFieldResult) -> Dict:
        """Serialize a UnifiedFieldResult to a plain dict for API/logging."""
        return {
            "geometric_valid": result.geometric_valid,
            "corrected_stage": result.corrected_stage,
            "micro_position": result.micro_position,
            "posterior_raw": result.posterior_raw,
            "posterior_modulated": result.posterior_modulated,
            "dominant_stage": result.dominant_stage,
            "expected_stage": result.expected_stage,
            "entropy": result.entropy,
            "trap_energy_per_stage": result.trap_energy_per_stage,
            "total_trap_energy": result.total_trap_energy,
            "energy_gradient": result.energy_gradient,
            "dv_dt": result.dv_dt,
            "lyapunov_V": result.lyapunov_V,
            "stability_penalty": result.stability_penalty,
            "lyapunov_action": result.lyapunov_action,
            "field_temperature": result.field_temperature,
            "arc": result.arc,
            "stage_name": result.stage_name,
        }
