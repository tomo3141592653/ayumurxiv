#!/bin/bash
# D3: x−1, x, x+1 ∈ T_1 なら [x−5, x] の和 ≥ 14（(C) を含む）。64 本
cd "$(dirname "$0")"; TL=7200 BIN=./hs_e3 ./run_all.sh -1,0,1 - 14 d3 1 2; echo "終わり $(date)"
