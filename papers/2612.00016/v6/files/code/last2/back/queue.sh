#!/bin/bash
# 本番。3:31 を待って、q11（128 本）→ b10（[x−7, x] ≥ 10、x−3, x, x+1 ∈ T_1、x−1, x−2 ∉ T_1、256 本）。2 並列、表 1GB
cd "$(dirname "$0")"; while [ "$(date +%H%M)" -lt 0331 ]; do sleep 20; done
./run_all.sh ./hs6 -6 -2,0,1 -1 11 q11_k11 2 1
./run_all.sh ./hs7 -7 -3,0,1 -1,-2 10 b10_k10 2 1
