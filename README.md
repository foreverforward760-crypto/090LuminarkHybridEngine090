# LuminarkHybridEngine — v8.2.0

**Stanfield's Axiom of Perpetuity (SAP) — AI-assisted software prototype**
*Conceptual framework and project direction: Richard Stanfield, according to the project owner. Code implementation: AI-generated with human direction and review.*

---

## Overview

LuminarkHybridEngine is an experimental software implementation of the owner's 0-9-0 / Stanfield's Axiom of Perpetuity framework. It applies a ten-stage classification model and related rules to structured inputs. The repository contains several engine builds, domain adapters, synthetic examples, and automated software tests.

**Status:** This repository is a research and development prototype. The presence of APIs, tests, sample datasets, and multiple engine builds does not establish production readiness, predictive accuracy, customer deployment, or independent validation. No real-world predictive performance is claimed here.

The framework's conceptual origin is attributed to Richard Stanfield by the project owner. NSDT and other technical mechanisms in the implementation are treated as supporting design and implementation constructs developed during AI-assisted engineering, not as independent origins of the framework.

---

## Canonical SAP Stage Names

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

These names represent the framework's current terminology and should be preserved unless the framework's originator directs a change.

**Framework elements represented in this codebase include:**
- The 0→9→0 cycle and dissolution concept
- Stage-specific transition and classification rules
- Stage 8 trap-related calculations, including the 1.45× value
- The Tumbling Inversion Principle and related stage interpretations

These are implemented rules and model assumptions. Their software representation does not independently establish that they are empirically validated.

---

## Architecture

The repository contains:
- `luminark/` — shared engine types, classification, calculations, adapters, and supporting logic
- `build1_overwatch_strict/` — industrial/infrastructure-oriented prototype
- `build2_kairos/` — therapeutic/temporal-oriented prototype
- `build3_active_defense/` — high-safety/defense-oriented prototype
- `build4_unified_field/` — exploratory combined build
- `tests/` — automated software tests
- `validation_suite.py` — synthetic-input validation harness
- `data/` and `results/` — datasets and generated classifications whose provenance and methodology require separate review

---

## Four Engine Builds

| Build | Intended exploration area |
|-------|----------------------------|
| `overwatch` | Infrastructure monitoring and logistics data |
| `kairos` | Therapeutic, coaching, and temporal applications |
| `defense` | Safety-oriented analysis |
| `unified` | Research and development |

These are intended use areas, not claims of validated suitability for those domains. In particular, therapeutic, medical, safety, and infrastructure use requires domain-expert review and independent validation before operational use.

---

## Example

The code includes adapters that map supplied data into an NSDT vector and apply the repository's stage-classification rules. Example inputs are illustrative. They should not be treated as actual carrier-risk assessments, clinical assessments, or measured biological resonance.

---

## Tests and Validation

Run the software tests with:

```bash
pytest tests/ -v
```

The repository also includes synthetic validation scripts. Passing unit or synthetic tests establishes only that selected code paths behave as expected for the tested inputs. It does not establish real-world accuracy, predictive validity, clinical efficacy, or production reliability.

---

## Development and Attribution

The project owner states that the underlying concepts and framework originated with him, while AI systems generated the code and suggested technical mechanisms used to implement those concepts. This README records that account; it is not a legal determination of copyright ownership or inventorship. Third-party dependencies, licenses, AI service terms, and contribution history must be reviewed before commercial transfer or licensing.

---

## Version History

| Version | Description |
|---------|-------------|
| v8.2.0 | Expanded stage interpretations and supporting engine logic |
| v8.1.0 | Added classifiers, factory layer, frequency adapter, and dissolution logic |
| v8.0.0 | Unified field engine and four-build structure |
| v1.0.0 | Initial SAP core types and inversion analyzer |

*Project contact: LuminarkMeridian@gmail.com*
