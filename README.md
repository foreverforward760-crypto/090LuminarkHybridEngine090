# LUMINARK Hybrid Engine – v6.5 Closure Pass

**Meridian Axiom Alignment Technologies**
*Geometry as hard boundary · Energy as field · Posterior-driven trajectory · Emergent inversion*

---

## What This Repository Contains

This repository holds the **LUMINARK v6.5** engine modules — a precision architectural upgrade to the SAP (Stanfield Axiom of Perpetuity) analysis core. v6.5 closes four foundational gaps in the prior architecture:

| Gap | v6.5 Solution |
|---|---|
| Geometry was advisory | Geometry is now a **hard enforcement boundary** |
| Trap scores were heuristic | Trap potentials are now a **true energy field** |
| Stage was argmax | Stage is now **posterior-weighted expected value** |
| Inversion was threshold-based | Inversion now **emerges** from energy + entropy |

---

## File Reference

| File | Purpose |
|---|---|
| `sap_geometry_engine.py` | Canonical state space, transition topology, adjacency matrix, micro-position projection |
| `sap_energy_layer.py` | Trap potentials as energy field, total energy expectation, finite-difference gradient |
| `nsdt_engine_v65.py` | Full `NSDataTEngine` v6.5 class — drop-in replacement with integration instructions |

---

## Architecture

```
NSDT Input (5D: Complexity, Stability, Tension, Adaptability, Coherence)
        │
        ▼
SAPConstrainedBayesian        ← posterior over all 10 SAP stages
        │
        ├──► SAPGeometry.enforce_geometry()    ← hard transition law (adjacency matrix)
        │        Stage 5: point of no return
        │        Stage 8: terminal branch only
        │        No stage skipping
        │
        ├──► SAPGeometry.compute_micro_position()   ← continuous position on centroid axis
        │
        ├──► SAPEnergy.compute_total_energy()       ← E[trap] over posterior
        │        Stage 3: avoidance disguised as discipline
        │        Stage 5: stagnation at bifurcation
        │        Stage 7: permanent isolation
        │        Stage 8: false heaven / false hell
        │
        ├──► SAPEnergy.compute_gradient()           ← ∂E/∂NSDT finite-difference gradient
        │
        └──► check_inversion_principle()            ← emergent from energy + entropy
```

---

## Integration into LatestLUMINARK_OVERWATCH_PRIME_ULTRA.py

Add these imports at the top of the main engine file:

```python
from sap_geometry_engine import SAPGeometry, STAGE_CENTROIDS, AXIS_WEIGHTS, AXIS_SCALES
from sap_energy_layer import SAPEnergy
from sap_constrained_bayesian import SAPConstrainedBayesian
```

Then replace the existing `class NSDataTEngine` block entirely with the class in `nsdt_engine_v65.py`. All other classes (domain analyzers, defense systems, `TemporalSnapshot`, `TrapScoreResult`) remain exactly unchanged.

---

## Geometric Transition Law

The adjacency matrix encodes SAP's formal transition topology:

```
Stage 0–4:  bidirectional (±1 step)
Stage 5:    POINT OF NO RETURN — cannot return to stages 0–4
Stage 6–7:  bidirectional
Stage 8:    TERMINAL BRANCH — can only hold or advance to Stage 9
Stage 9:    ascending terminus
```

Violations are **hard-corrected**, not penalized — the engine clamps to the nearest geometrically valid stage.

---

## Energy Field

Trap potentials are computed per-stage as physics-derived functions of the NSDT vector, then integrated over the full posterior distribution:

```
E_total = Σ_s  P(stage=s) · trap_energy(s, x)
```

The gradient `∂E/∂x` is computed via finite differences and returned alongside every trap score — enabling downstream optimization, early warning, and intervention targeting.

---

## Defense States (via energy field)

| Condition | State |
|---|---|
| `trap_energy > 0.75` | CRITICAL |
| `entropy > 2.2` | UNCERTAIN / HOLD |
| Stage 8 locked | TERMINAL BRANCH |
| `inversion_active = True` | STRUCTURAL OVERSTABILITY |
| Default | NORMAL |

---

## Trajectory Prediction

`predict_trajectory()` computes expected-stage velocity and entropy delta across the last 5 snapshots:

| Velocity | Entropy Δ | Trajectory | Window |
|---|---|---|---|
| > 1.5 | decreasing | LOCKING_IN_FAILURE | 6h |
| > 1.0 | any | ACCELERATING_RISK | 12h |
| < -1.0 | any | RECOVERY | 72h |
| any | entropy > 2.0 | UNSTABLE_UNCERTAIN | 24h |
| stable | stable | STABLE | 72h |

---

## Commit Convention

```
v6.5 Closure Pass – geometry as hard boundary, energy field, posterior‑driven trajectory, emergent inversion
```

---

## Roadmap

- **v7 (Bayesian SAP):** Full posterior distributions; uncertainty propagated through time
- **v7.1:** Multi-node federation — distributed centroid consensus across LUMINARK nodes
- **v8:** Real-time energy gradient descent for NSDT intervention targeting

---

## About

Built by **Meridian Axiom Alignment Technologies** under the LUMINARK brand.
The SAP (Stanfield Axiom of Perpetuity) framework is a proprietary 10-stage model for system state classification, unified by the five-dimensional NSDT engine (Complexity, Stability, Tension, Adaptability, Coherence).

---

## v7 – Lyapunov Stability Layer

The v7 engine adds a **Lyapunov function** over entropy H, energy E, and stage velocity v:

```
V(H, E, v) = w_H · H + w_E · E + w_v · v²
```

This function is positive definite and decreases under the recommended defense actions, providing **provable asymptotic stability** to a low‑risk equilibrium.

### New Files

| File | Purpose |
|---|---|
| `sap_lyapunov.py` | Lyapunov controller — `V()`, `recommend_action()`, `lyapunov_decrease()` |
| `nsdt_engine_v7.py` | Full v7 `NSDataTEngine` — v6.5 core + Lyapunov stability layer |

### Lyapunov Controller

- `LyapunovController(w_H, w_E, w_v)` — initialise with weights (default: w_H=1, w_E=2, w_v=0.5).
- `recommend_action(entropy, energy, velocity, cynical_loop)` — returns one of `"HOLD"`, `"DAMPEN"`, `"INTERVENE"`, `"BREAK_PATTERN"`.
- The action is chosen to strictly decrease V (or at least not increase it) under reasonable assumptions.

### Action Thresholds

| V value | Action |
|---|---|
| Cynical loop detected (7↔8 oscillation) | `BREAK_PATTERN` |
| V > 5.0 | `INTERVENE` |
| V > 2.0 | `DAMPEN` |
| V ≤ 2.0 | `HOLD` |

### Integration

Use `engine.recommend_defense_action(nsdt, system_id)` to get the Lyapunov‑based action, or call `engine.analyze_full()` to receive the `lyapunov` field containing `V`, `recommended_action`, weights, and cynical loop detection flag.

### Cynical Loop Detection

The engine detects a 7↔8 stage oscillation pattern (e.g., 8→7→8 repeating) in the system's history window and returns `BREAK_PATTERN` — overriding all other thresholds. This prevents the system from being trapped in a terminal-branch oscillation.

### Stability Guarantee

If the chosen action reduces at least one of H, E, or v² without increasing the others beyond a bounded amount, then V decreases monotonically until the system reaches a neighbourhood of the equilibrium. This is a formal stability argument suitable for safety‑critical deployments.

### analyze_full() Output (v7 additions)

```json
{
  "lyapunov": {
    "V": 3.42,
    "recommended_action": "DAMPEN",
    "weights": {"w_H": 1.0, "w_E": 2.0, "w_v": 0.5},
    "cynical_loop_detected": false
  }
}
```
