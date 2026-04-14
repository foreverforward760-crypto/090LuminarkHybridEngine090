"""
examples/cross_build_comparison.py  –  Cross-build comparison table.

Runs the same 10 representative NSDT vectors (one per SAP stage territory)
through all three local builds and prints a side-by-side comparison table.

Run from the repo root:
    python examples/cross_build_comparison.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from luminark import create_engine, NSDTVector, SAP_STAGE_NAMES

STAGE_VECTORS = [
    ("S0 · Plenara",           [0.0, 0.0, 0.0, 0.0, 0.0]),
    ("S1 · Spark",             [1.0, 8.0, 1.0, 1.0, 1.0]),
    ("S2 · Forge",             [2.0, 7.0, 2.0, 2.0, 2.0]),
    ("S3 · Engine",            [4.0, 7.0, 2.5, 3.0, 4.0]),
    ("S4 · Crucible",          [3.5, 6.5, 3.0, 3.5, 5.0]),
    ("S5 · Dynamo (bifurcat)", [5.0, 4.0, 5.0, 5.0, 4.5]),
    ("S6 · Nexus",             [6.0, 5.5, 4.0, 6.0, 6.5]),
    ("S7 · Lens",              [6.5, 3.0, 7.0, 7.0, 3.5]),
    ("S8 · Vessel (trap)",     [7.5, 7.0, 8.0, 2.0, 2.0]),
    ("S9 · Transparency",      [8.0, 2.0, 8.5, 1.5, 1.5]),
]

BUILDS = ["overwatch", "defense", "unified"]

print("\n" + "="*100)
print("  LUMINARK  –  Cross-Build Comparison Table")
print("="*100)

# Build engines once
engines = {b: create_engine(b) for b in BUILDS}

# Header
hdr = f"{'Vector':<28} {'Build':<12} {'Stage':<6} {'Stage Name':<28} {'Energy':<8} {'Risk':<10} {'V / U':<10}"
print(f"\n{hdr}")
print("-"*100)

for label, values in STAGE_VECTORS:
    nsdt = NSDTVector.from_list(values)
    first = True
    for build in BUILDS:
        r = engines[build].analyze(nsdt)
        lbl = label if first else ""
        first = False

        # Extra: Lyapunov V for defense, Unified U for unified
        if build == "defense" and r.lyapunov:
            extra = f"V={r.lyapunov.V:.3f}"
        elif build == "unified" and r.unified_field:
            extra = f"U={r.unified_field.U:.3f}"
        else:
            extra = "—"

        print(f"{lbl:<28} {build:<12} {r.stage:<6} {r.stage_name:<28} "
              f"{r.trap_energy:<8.4f} {r.risk_level:<10} {extra:<10}")
    print()

print("="*100)
print("\nNotes:")
print("  V  = Lyapunov function value (Build 3: defense)")
print("  U  = Unified field value U=αG+βP+γE+δL (Build 4: unified)")
print("  Stage name: canonical SAP name (non-negotiable – never rename)\n")
