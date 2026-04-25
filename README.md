# LuminarkHybridEngine — v8.2.0

**Stanfield's Axiom of Perpetuity (SAP) — Production Engine**
*Created by Richard Stanfield, MAAT (Meridian Axiom Alignment Technologies)*

---

## Overview

LuminarkHybridEngine is the production implementation of the **Stanfield Axiom of Perpetuity (SAP)** — a 10-stage torus-cycle framework (0→9→0) for modeling systemic behavior across infrastructure intelligence, organizational behavior, consciousness assessment, and logistics risk.

This engine operationalizes the full cycle: from **Stage 0 (PLENARA / Void)** through all ten canonical stages to **Stage 9 (TRANSPARENCY OF THE GUIDE)** and back into dissolution — returning the system to primordial potential.

---

## Canonical SAP Stage Names (Non-Negotiable)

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

> **Constitutional Directive:** These stage names must never be renamed, truncated, simplified, or altered by any AI system or developer. They are canonical constants of the SAP framework.

**Key SAP Constants:**
- Stage 5 is the only stage with a backward doorway (regression path) and the Middle Path Gateway
- Stage 8 includes the Illusion of Permanence amplifier of 1.45× (Crystallization Paradox)
- The torus structure is 0→9→0 (dissolution returns to PLENARA)
- Tumbling Inversion Principle: Even stages (2,4,6,8) are Physically Stable / Consciously Unstable; Odd stages (1,3,5,7,9) are Physically Unstable / Consciously Stable

---

## Architecture

```
LuminarkHybridEngine/
├── luminark/                    # Core engine package
│   ├── sap_types.py             # SAPStage, NSDTVector, SystemState
│   ├── inversion_analyzer.py    # Stage detection + trap identification
│   ├── nsdt_calculator.py       # NSDTBuilder (payload-agnostic)
│   ├── recalibration.py         # Recalibration logic
│   ├── dissolution.py           # 0-9-0 cycle closure (Stage 9 → PLENARA)
│   ├── frequency_calculator.py  # Bio-resonance / acoustic NSDT adapter
│   ├── unified_field.py         # Unified field computation
│   ├── engine_factory.py        # Factory layer — all four builds
│   └── config.py                # Configuration constants
├── build1_overwatch_strict/     # Industrial/infrastructure build
├── build2_kairos/               # Therapeutic/temporal build
├── build3_active_defense/       # High-safety/defense build
├── build4_unified_field/        # Full unified field build
├── tests/                       # Full test suite
├── validation_suite.py          # Synthetic validation suite
├── verify_imports.py            # Import verification script
├── MATHEMATICAL_FOUNDATIONS.md  # Mathematical foundations and proofs
├── INDUSTRIAL_CLASSIFIERS.md    # Industrial-grade Stage 6-8 classifiers
└── TUMBLING_INVERSION_v8.2.md   # Full Tumbling Inversion Principle documentation
```

---

## Four Engine Builds

| Build | Preset | Use Case |
|-------|--------|----------|
| `overwatch` | `industrial_strict` | Infrastructure monitoring, logistics, FMCSA risk |
| `kairos` | `therapeutic_kairos` | Consciousness assessment, HR tech, Anubis platform |
| `defense` | `high_safety` | High-stakes safety environments |
| `unified` | `exploratory` | Full SAP research and development |

---

## Quick Start

```python
from luminark import EngineFactory, NSDTBuilder, InversionAnalyzer

# Initialize the industrial/infrastructure build
engine = EngineFactory.create('overwatch')

# Build an NSDT vector from FMCSA + ELD data
nsdt = NSDTBuilder.from_fmcsa_and_eld(
    fmcsa_data={"violation_count": 3, "oos_rate": 0.12, "crash_rate": 0.02},
    eld_data={"drive_remaining": 8.0, "shift_remaining": 10.0, "violations": 1}
)

# Run stage analysis
state = InversionAnalyzer.compute_stage(nsdt)
print(f"Stage: {state.stage}, Action: {state.recommended_action}")
```

```python
from luminark import FrequencyAdapter, InversionAnalyzer

# Analyze bio-resonance / voice frequency
nsdt = FrequencyAdapter.from_frequency_metrics({
    "dominant_freq_hz": 432.0,
    "harmonic_alignment": 0.9,
    "amplitude_variance": 0.2,
    "signal_to_noise_db": 40.0
})
state = InversionAnalyzer.compute_stage(nsdt)
print(state.stage, state.unified_field_value)
```

---

## The 0-9-0 Dissolution Cycle

When a system reaches Stage 9 (TRANSPARENCY OF THE GUIDE) with:
- Coherence ≥ 95%
- Adaptability ≥ 80%
- Tension ≤ 20%

The `DissolutionEngine` triggers a return to **Stage 0 (PLENARA)** — resetting the NSDT vector to primordial neutral potential and completing the torus cycle.

---

## Running Tests

```bash
pytest tests/ -v
```

## Verifying Imports

```bash
python verify_imports.py
```

---

## Version History

| Version | Description |
|---------|-------------|
| v8.2.0 | Full Tumbling Inversion Principle for Stages 6-8: Conductor's Paradox, Individuation Crucible, Crystallization Paradox, Gratitude Mechanism |
| v8.1.0 | Industrial-grade Stage 6-8 classifiers, factory layer, frequency adapter, 0-9-0 dissolution |
| v8.0.0 | Unified field engine, four-build architecture |
| v1.0.0 | Initial SAP core types and inversion analyzer |

---

*© Richard Stanfield / MAAT — Meridian Axiom Alignment Technologies*
*Contact: LuminarkMeridian@gmail.com*
