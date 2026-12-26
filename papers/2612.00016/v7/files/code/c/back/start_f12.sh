#!/bin/bash
# 四連（x−2, x−1, x, x+1 ∈ T_1）で [x−5, x] の和 ≥ 12。つっかえぼうの組 D10 用、32 本。記憶 1GB
cd "$(dirname "$0")"; TL=3600 BIN=./hs_e3 ./run_all.sh -2,-1,0,1 - 12 f12 1 1; echo "f12 終わり $(date)"
