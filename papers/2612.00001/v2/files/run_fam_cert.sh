#!/bin/bash
# Lemmas 8 and 9 (F1, F2): certified bounds, one run at a time
cd "$(dirname "$0")"
R="uv run --no-project --with python-flint --with numpy python cert_z.py 2e8"
{ time $R 3 240 280 20 13/60; } > final_F1.out 2>&1
{ time $R 5 280 440 40 31/420; } > final_F2.out 2>&1
grep -h "lower bound" final_F1.out final_F2.out
