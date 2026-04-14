# LUMINARK Hybrid Engine – Unified Field v8

**Meridian Axiom Alignment Technologies (MAAT)**
*Geometry · Probability · Energy · Lyapunov – one coherent field*

---

## Overview

This repository is the **mathematical core** of the LUMINARK ecosystem. It ingests a 5-dimensional NSDT vector (Complexity, Stability, Tension, Adaptability, Coherence) and outputs:

- SAP stage (0–9) with **hard geometric constraints** (adjacency matrix, Stage 5/8 irreversibility)
- **Posterior distribution** over stages (uncertainty quantification)
- **Trap energy** (scalar field, 0–1) and its **gradient** (for intervention targeting)
- **Lyapunov function** `V = w_H·entropy + w_E·energy + w_v·velocity²` with provable defense actions
- **Unified Field U** (v8): `U = β·P + γ·E + δ·L` — cross-entropy, trap energy, and Lyapunov in one differentiable objective

---

## Version History

| Version | Key Innovation | Status |
|---------|----------------|--------|
| **v6.5** | Hard geometry, energy field, posterior trajectory | ✅ Stable |
| **v7**   | Lyapunov stability layer, defense action recommendation | ✅ Stable |
| **v8**   | Unified Field equation, finite-difference gradients, property-based tests | ✅ Current |
| **v8.1** | Active Adversarial Spore + Kairos integration bridge | ✅ Added |

---

## Repository Structure

```
LuminarkHybridEngine/
├── README.md                    ← this file
├── .gitignore
├── sap_unified_field.py         ← Unified Field equation: U = β·P + γ·E + δ·L
├── nsdt_engine_v8.py            ← v8 engine (inherits v7, adds unified field)
├── test_harness_v8.py           ← property-based tests (Hypothesis + deterministic)
├── kairos_integration.py        ← bridge to attack Kairos therapeutically
├── build1_overwatch_strict/     ← Industrial v6.5 (self-contained)
├── build2_kairos/               ← Therapeutic engine (self-contained)
└── build3_active_defense/       ← v7 + Lyapunov + Spore (self-contained)
```

---

## v8 Unified Field Equation

```
U = β·P + γ·E + δ·L
```

| Term | Meaning | Range |
|------|---------|-------|
| **P** | Negative log-posterior of true stage (cross-entropy) | [0, ∞) |
| **E** | Total trap energy E[trap(s,x)] over posterior | [0, 1] |
| **L** | Lyapunov V(entropy, energy, velocity) | [0, ∞) |

**Why geometry is not in U as a penalty:** Geometric constraints (Stage 5 irreversibility, Stage 8 terminal branch) are enforced as a hard mask inside the Bayesian posterior layer. Adding them as a soft penalty would conflate ground-truth labels with geometric inference. The hard mask is the correct and complete enforcement.

---

## Property-Based Tests

```bash
pip install hypothesis pytest
pytest test_harness_v8.py -v
```

Tests verify:
- Posterior sums to 1 under all geometric masks (100 random NSDT inputs)
- Trap energy ∈ [0,1] for all inputs (200 random)
- Lyapunov DAMPEN action strictly decreases V (100 random high-energy states)
- Unified field U is finite and non-negative everywhere (50 random)
- Gradient finite-difference self-consistency across two epsilons
- Stage 5 irreversibility enforced by geometry layer
- Stage 8 terminal branch enforced by geometry layer
- Field components P+E+L sum correctly to U

---

## Active Adversarial Spore

The spore (`build3_active_defense/octo_spore_v1.py`) is an autonomous red-team that:

1. Scans NSDT traces for **Lyapunov instability** (dV/dt > 0 windows)
2. Launches **Kairos-based exploit chains** toward Stage 8 trap (offline, no HTTP)
3. Detects **Stage 5 duality** (high stability + low coherence = hidden compromise)
4. Flips compromised nodes to **honey-pot** state

```bash
curl -X POST http://localhost:8001/vulnerability/scan \
  -H "Content-Type: application/json" \
  -d '{"system_id":"node-01","trace":[[5,5,5,5,5,1700000000],[6,4,7,3,4,1700000060]]}'
```

---

## Kairos Integration Bridge

`kairos_integration.py` allows the adversarial spore to target a **live Kairos deployment** (build2_kairos / separate Kairos repo) via HTTP gradient ascent on trap energy.

```python
from kairos_integration import KairosRedTeamAdapter

adapter = KairosRedTeamAdapter("http://localhost:8002")
result = adapter.attempt_exploit("client_001", [5.0, 4.0, 6.0, 3.0, 5.0], max_steps=5)
print(result["success"], result["final_trap_energy"])
```

---

## Relationship to Kairos

| Engine | Purpose | Transition Law | Outputs |
|--------|---------|----------------|---------|
| **Hybrid (this repo)** | Industrial / safety-critical | Strict (SAP law) | Stage, energy, gradient, Lyapunov V, defense action |
| **Kairos** (`LUMINARK-Kairos`) | Therapeutic / coaching | Permissive (regression allowed) | Therapeutic notes, somatic invitations, trickster wisdom |

---

## Quick Start

```bash
# Build 1 – Industrial
cd build1_overwatch_strict && uvicorn api_overwatch:app --port 8000

# Build 2 – Kairos Therapeutic
cd build2_kairos && uvicorn api_kairos:app --port 8002

# Build 3 – Active Defense
cd build3_active_defense && uvicorn api_overwatch_v7:app --port 8001
```

---

## License

Proprietary – Meridian Axiom Alignment Technologies (MAAT)
*LUMINARK™ is a trademark of Richard L. Stanfield.*
