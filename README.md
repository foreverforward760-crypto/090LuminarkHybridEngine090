# LUMINARK – Four Main Builds

**Meridian Axiom Alignment Technologies (MAAT)**  
*Stanfield Axiom of Perpetuity · Geometry · Probability · Energy · Lyapunov*

---

This repository contains four independent builds of the LUMINARK engine, each self-contained with its own modules and requirements:

| Build | Purpose | Transition Law | Key Addition |
|-------|---------|---------------|-------------|
| **build1_overwatch_strict/** | Industrial/infrastructure | Strict (SAP law) | Hard geometry, energy field, trajectory |
| **build2_kairos/** | Therapeutic/coaching | Permissive (regression allowed) | Somatic guidance, trickster wisdom |
| **build3_active_defense/** | Adversarial/red-team | Strict + Lyapunov | Vulnerability scanning, honey-pot inversion |
| **build4_unified_field/** | Unified field v8 | Strict + full field | U = α·G + β·P + γ·E + δ·L, Kairos bridge |

Navigate into any subdirectory and follow its README to run.

---

## Architecture Overview

All four builds share the same **SAP (Stanfield Axiom of Perpetuity)** stage ontology
and five-dimensional **NSDT input** (Complexity, Stability, Tension, Adaptability, Coherence),
but differ in transition law, outputs, and philosophical purpose.

```
NSDT Input [C, S, T, A, Coh]  ──► SAP Stage (0–9)
                                        │
        ┌───────────────┬───────────────┼───────────────┐
        │               │               │               │
  Build 1: Strict  Build 2: Kairos  Build 3: Defense  Build 4: v8 Unified
  Hard geometry    Permissive       Hard + Lyapunov   Full field equation
  Irreversible     Free choice      Vuln scanning     Gradient descent
  S5/S8            at S5            Red-team sim      Kairos bridge
  Energy field     Regression       Honey-pot         Property tests
  Infrastructure   Coaching         Autonomous def.   U = αG+βP+γE+δL
```

---

## SAP Canonical Stage Names

The ten canonical SAP stage names are **non-negotiable constants**:

| Stage | Canonical Name |
|-------|---------------|
| 0 | PLENARA |
| 1 | SPARK OF NAVIGATION |
| 2 | FORGE OF POLARITY |
| 3 | ENGINE OF EXPRESSION |
| 4 | CRUCIBLE OF EQUILIBRIUM |
| 5 | DYNAMO OF WILL |
| 6 | NEXUS OF HARMONY |
| 7 | LENS OF DISTILLATION |
| 8 | VESSEL OF GROUNDING |
| 9 | TRANSPARENCY OF THE GUIDE |

The torus cycles 0→9→0. Stage 5 is the point of no return forward. Stage 8 is the terminal branch (False Heaven / False Hell, 1.45× amplifier).

---

## Build 4 – Unified Field v8

### Unified Field Equation

```
U = α·G + β·P + γ·E + δ·L
```

- **G** – Geometric violation mass: fraction of posterior on forbidden stages
- **P** – Cross-entropy: negative log-posterior of dominant stage
- **E** – Expected trap energy: Σ p(s)·trap_energy(s,x)
- **L** – Lyapunov value: w_H·H + w_E·E + w_v·v²

### Quick Start

```bash
cd build4_unified_field
pip install -r requirements.txt
pytest test_harness_v8.py -v
```

### 10 Flaws Corrected

| # | File | Flaw | Fix |
|---|------|------|-----|
| 1 | test_harness_v8.py | Tests called NSDataT engine with ndarray | unified_field_raw() interface added |
| 2 | test_harness_v8.py | test_lyapunov_decrease was vacuous | Tests real DAMPEN action (energy×0.8, velocity→0) |
| 3 | test_harness_v8.py | Gradient test compared against zeros stub | Richardson extrapolation consistency check |
| 4 | sap_unified_field.py | gradient() returned np.zeros(5) | Implements real central FD gradient |
| 5 | sap_unified_field.py | _geometric_violation() used supervised label | Uses adjacency matrix on posterior mass |
| 6 | nsdt_engine_v8.py | datetime not imported → NameError | Added import datetime |
| 7 | nsdt_engine_v8.py | Mixed NSDataT/ndarray interface | Split: unified_field_value() + unified_field_raw() |
| 8 | nsdt_engine_v8.py | Non-functional skeleton | Properly inherits NSDataTEngine (v7) |
| 9 | kairos_integration.py | ndarray passed to requests.post() → TypeError | Explicit float list conversion |
| 10 | kairos_integration.py | No timeout, unbounded calls | 10s timeout, try/except, 3-failure abort |

---

## Build Comparison

| Feature | Build 1 | Build 2 | Build 3 | Build 4 |
|---------|---------|---------|---------|---------|
| Stage 5 irreversible | Yes | Free choice | Yes | Yes |
| Stage 8 terminal branch | Yes | Regression allowed | Yes | Yes |
| Lyapunov stability | No | No | Yes | Yes |
| Unified field equation | No | No | No | Yes |
| Field gradient (∇U) | No | No | No | Yes |
| Kairos red-teaming | No | No | Yes | Yes (bridge) |
| Property-based tests | No | No | No | Yes |
| Default port | 8000 | 8002 | 8001 | — |

---

*LUMINARK™ is a trademark of Richard L. Stanfield.*  
*Meridian Axiom Alignment Technologies (MAAT) — St. Petersburg, Florida.*
