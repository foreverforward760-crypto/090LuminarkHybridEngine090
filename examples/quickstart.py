"""
examples/quickstart.py  –  LUMINARK Engine Quickstart

Demonstrates the unified API across all three local builds.
Run from the repo root:
    python examples/quickstart.py

Requirements: pip install numpy scipy requests
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from luminark import create_engine, NSDTVector, EngineConfig, PRESETS, SAP_STAGE_NAMES

# ─────────────────────────────────────────────────────────────────────────────
# 1. Build an NSDT vector
# ─────────────────────────────────────────────────────────────────────────────

print("\n" + "="*60)
print("  LUMINARK Hybrid Engine — Quickstart Demo")
print("="*60)

# Scenario: a power grid node showing signs of stress at Stage 7 territory
nsdt = NSDTVector(
    complexity=6.8,
    stability=2.9,
    tension=7.3,
    adaptability=6.5,
    coherence=3.2,
    domain="power_grid",
    source="sensor_array_7B",
)

print(f"\nInput NSDT Vector:")
print(f"  Complexity   : {nsdt.complexity}")
print(f"  Stability    : {nsdt.stability}")
print(f"  Tension      : {nsdt.tension}")
print(f"  Adaptability : {nsdt.adaptability}")
print(f"  Coherence    : {nsdt.coherence}")
print(f"  Domain       : {nsdt.domain}")

# ─────────────────────────────────────────────────────────────────────────────
# 2. Run through three local builds with a single .analyze() call
# ─────────────────────────────────────────────────────────────────────────────

BUILDS = ["overwatch", "defense", "unified"]

print("\n" + "-"*60)
print("  Analysis Results (3 builds)")
print("-"*60)

results = {}
for build in BUILDS:
    engine = create_engine(build)
    result = engine.analyze(nsdt, system_id="demo-node")
    results[build] = result
    print(f"\n  {result.summary()}")

# ─────────────────────────────────────────────────────────────────────────────
# 3. Show build-specific extras
# ─────────────────────────────────────────────────────────────────────────────

print("\n" + "-"*60)
print("  Build-Specific Outputs")
print("-"*60)

# Defense: Lyapunov V and recommended action
r_def = results["defense"]
if r_def.lyapunov:
    print(f"\n  [defense]  Lyapunov V      : {r_def.lyapunov.V:.4f}")
    print(f"  [defense]  Defense action  : {r_def.defense_action}")

# Unified: Full field breakdown and gradient
r_uni = results["unified"]
if r_uni.unified_field:
    uf = r_uni.unified_field
    print(f"\n  [unified]  U (total field) : {uf.U:.4f}")
    print(f"  [unified]  G (geo mass)    : {uf.G:.4f}")
    print(f"  [unified]  P (cross-entr)  : {uf.P:.4f}")
    print(f"  [unified]  E (trap energy) : {uf.E:.4f}")
    print(f"  [unified]  L (Lyapunov)    : {uf.L:.4f}")
    print(f"  [unified]  ∇U              : [{', '.join(f'{g:.4f}' for g in uf.gradient)}]")

# ─────────────────────────────────────────────────────────────────────────────
# 4. JSON serialisation round-trip
# ─────────────────────────────────────────────────────────────────────────────

print("\n" + "-"*60)
print("  Serialisation Round-Trip (unified build)")
print("-"*60)

json_str = results["unified"].to_json()
restored = results["unified"].from_dict(results["unified"].to_dict())
assert restored.stage == results["unified"].stage
print(f"\n  Stage preserved : {restored.stage} → {SAP_STAGE_NAMES[restored.stage]}")
print(f"  JSON chars      : {len(json_str)}")
print("  Round-trip      : ✓ PASS")

# ─────────────────────────────────────────────────────────────────────────────
# 5. Config presets
# ─────────────────────────────────────────────────────────────────────────────

print("\n" + "-"*60)
print("  Config Presets")
print("-"*60)
for name, preset in PRESETS.items():
    print(f"\n  Preset '{name}'")
    print(f"    build={preset.build}  temp={preset.temperature}  beta={preset.beta}")
    print(f"    {preset.description}")

# ─────────────────────────────────────────────────────────────────────────────
# 6. NSDTVector JSON schema (useful for API integration)
# ─────────────────────────────────────────────────────────────────────────────

from luminark import NSDT_JSON_SCHEMA
print("\n" + "-"*60)
print("  NSDT JSON Schema (for API validation)")
print("-"*60)
print(f"\n  Schema title    : {NSDT_JSON_SCHEMA['title']}")
print(f"  Required fields : {NSDT_JSON_SCHEMA['required']}")
axes = list(NSDT_JSON_SCHEMA["properties"].keys())[:5]
print(f"  Axes            : {axes}")

print("\n" + "="*60)
print("  Quickstart complete.")
print("="*60 + "\n")
