# LUMINARK – Three Main Builds

This repository contains three independent builds of the LUMINARK engine:

- **build1_overwatch_strict/** – Industrial‑grade SAP engine with hard geometry, irreversible Stage 5 & 8, energy field, posterior‑driven trajectory. For infrastructure, grid, corporate, AI safety.
- **build2_kairos/** – Therapeutic engine that allows regression, choice, and healing. For coaching, therapy, human development.
- **build3_active_defense/** – Active adversarial engine with Lyapunov vulnerability scanning, Kairos red‑teaming, and honey‑pot inversion. For high‑stakes autonomous defense.

Each build is self‑contained. Navigate into the subdirectory and follow its README to run.

---

## Architecture Overview

All three builds share the same **SAP (Stanfield Axiom of Perpetuity)** stage ontology and five-dimensional **NSDT input** (Complexity, Stability, Tension, Adaptability, Coherence), but differ in transition law, outputs, and philosophical goal.

```
NSDT Input [C, S, T, A, Coh]  ──► SAP Stage (0–9)
                                        │
              ┌─────────────────────────┼──────────────────────────┐
              │                         │                          │
   Build 1: Strict             Build 2: Kairos           Build 3: Active Defense
   Hard geometry               Permissive geometry       Hard geometry + Lyapunov
   Irreversible S5/S8          Free choice at S5         Vulnerability scanning
   Energy field                Regression allowed        Red-team simulation
   Trajectory prediction       Therapeutic guidance      Honey-pot inversion
   Infrastructure / Safety     Coaching / Healing        Autonomous defense
```

## Build Comparison

| Feature | Build 1 Strict | Build 2 Kairos | Build 3 Active Defense |
|---|---|---|---|
| Stage 5 irreversible | Yes | Free choice | Yes |
| Stage 8 terminal branch | Yes | Regression allowed | Yes |
| Energy field | Yes | Yes | Yes |
| Lyapunov stability | No | No | Yes |
| Therapeutic output | No | Yes | No |
| Vulnerability scanning | No | No | Yes |
| Red-team simulation | No | No | Yes |
| Default port | 8000 | 8002 | 8001 |

## Quick Start

```bash
# Build 1 – Overwatch Strict
cd build1_overwatch_strict && pip install -r requirements.txt
uvicorn api_overwatch:app --port 8000

# Build 2 – Kairos
cd build2_kairos && pip install -r requirements.txt
uvicorn api_kairos:app --port 8002

# Build 3 – Active Defense
cd build3_active_defense && pip install -r requirements.txt
uvicorn api_overwatch_v7:app --port 8001
```

---

*LUMINARK — Meridian Axiom Alignment Technologies (MAAT)*
