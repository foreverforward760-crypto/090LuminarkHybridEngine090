#!/bin/bash
# commit_v8.1.0.sh — LuminarkHybridEngine release automation
# Run after verify_imports.py passes

set -e

echo ""
echo "=================================================="
echo "  LuminarkHybridEngine v8.1.0 — Release Commit"
echo "=================================================="

# Ensure we're on main
BRANCH=$(git rev-parse --abbrev-ref HEAD)
if [ "$BRANCH" != "main" ]; then
  echo "  ERROR: Not on main branch (current: $BRANCH)"
  exit 1
fi

# Stage all changes
git add -A

# Show what's staged
echo ""
echo "Staged changes:"
git status --short

# Commit
git commit -m "release: v8.1.0 — factory layer, frequency adapter, 0-9-0 dissolution, mathematical foundations, validation suite"

# Push
git push origin main

# Confirm
echo ""
echo "=================================================="
echo "  Push complete. Commit hash:"
git rev-parse HEAD
echo "=================================================="
