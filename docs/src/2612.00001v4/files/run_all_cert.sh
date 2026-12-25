#!/bin/bash
# Final certified runs with the fixed cert.py (all float operations widened). Sequential: each needs ~8 GB.
set -e
cd "$(dirname "$0")"
R="uv run --no-project --with python-flint --with numpy python cert.py 2e8"
{ time $R 10 20; } > final_G.out 2>&1
{ time $R 0 20 3; } > final_G23_34.out 2>&1
{ time $R 0 20 4; } > final_G23_45.out 2>&1
{ time $R -1 20 8; } > final_Geven.out 2>&1
grep -h ">=" final_*.out
