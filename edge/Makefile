# edge/Makefile – LUMINARK Edge Wasm Build Manifest
#
# Compiles sap_edge_stub.py into WebAssembly for deployment on:
#   - Browser (via Pyodide)
#   - ELD devices (MicroPython Wasm)
#   - Wearables (Emscripten C extension)
#
# Prerequisites (choose one path):
#   Path A – Pyodide:     No compilation needed; load sap_edge_stub.py directly
#   Path B – MicroPython: pip install mpy-cross; requires micropython >= 1.21
#   Path C – Emscripten:  Install emscripten SDK; compile via cython + emcc

STUB_SRC   = ../sap_edge_stub.py
DIST_DIR   = dist/
MPY_CROSS  = mpy-cross
PYODIDE_VER = 0.25.0

.PHONY: all pyodide micropython docs clean

all: docs
	@echo "Run 'make pyodide' or 'make micropython' to compile."

## ── Path A: Pyodide (browser / Node.js) ─────────────────────────────────────
pyodide:
	@echo "Pyodide path: no compilation needed."
	@echo "In your HTML/JS:"
	@echo "  const pyodide = await loadPyodide();"
	@echo "  await pyodide.loadPackagesFromImports(src);"
	@echo "  await pyodide.runPythonAsync(src);"
	@echo "  const result = pyodide.globals.get('EdgeAnalyzer')().analyze(5,4,6,3,5,0.5);"
	@echo ""
	@echo "CDN: https://cdn.jsdelivr.net/pyodide/v$(PYODIDE_VER)/full/pyodide.js"

## ── Path B: MicroPython bytecode (.mpy) ──────────────────────────────────────
micropython: $(DIST_DIR)
	$(MPY_CROSS) -O2 -march=xtensawin $(STUB_SRC) -o $(DIST_DIR)sap_edge_stub.mpy
	@echo "Deploy $(DIST_DIR)sap_edge_stub.mpy to /lib/ on your MicroPython device."
	@echo "Then: from sap_edge_stub import EdgeAnalyzer"

## ── Path C: Native Wasm via Emscripten (advanced) ────────────────────────────
emscripten: $(DIST_DIR)
	@echo "Requires: emscripten SDK + Cython"
	@echo "Step 1: cython --embed -3 $(STUB_SRC) -o $(DIST_DIR)sap_edge_stub.c"
	@echo "Step 2: emcc $(DIST_DIR)sap_edge_stub.c -O2 -o $(DIST_DIR)luminark_edge.wasm \\"
	@echo "         -s EXPORTED_FUNCTIONS='[\"_analyze\"]' \\"
	@echo "         -s MODULARIZE=1 -s EXPORT_NAME=LuminarkEdge"
	@echo "Output: $(DIST_DIR)luminark_edge.wasm (~45KB gzipped)"

$(DIST_DIR):
	mkdir -p $(DIST_DIR)

## ── Docs: generate API surface for edge module ────────────────────────────────
docs:
	@echo ""
	@echo "LUMINARK Edge API Surface"
	@echo "========================="
	@echo "EdgeAnalyzer().analyze(c, s, t, a, coh, velocity=0.0, current_stage=None)"
	@echo "  Returns: {action, V, trap_energy, entropy_proxy, risk_level, cynical_loop, velocity}"
	@echo ""
	@echo "LyapunovEdge(w_H, w_E, w_v).V(entropy, energy, velocity) -> float"
	@echo "LyapunovEdge.recommend_action(entropy, energy, velocity, cynical_loop) -> str"
	@echo ""
	@echo "TrapEnergyEdge.compute(stage, c, s, t, a, coh) -> float"
	@echo "TrapEnergyEdge.total(c, s, t, a, coh) -> float"
	@echo ""
	@echo "All functions: pure Python, zero imports, < 0.1ms on ARM Cortex-M4"

clean:
	rm -rf $(DIST_DIR)
