"""
conftest.py — pytest root configuration
090LuminarkHybridEngine090

Ensures `from luminark import ...` resolves correctly on a fresh clone.
Pytest discovers this file automatically — no manual import needed.

© 2026 Richard L. Stanfield / Meridian Axiom Alignment Technologies LLC
"""
import sys
import os

# Insert repo root so both `from luminark import X` and bare `import sap_*` resolve
sys.path.insert(0, os.path.dirname(__file__))
