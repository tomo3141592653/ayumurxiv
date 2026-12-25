#!/bin/bash
# 追い出し式の表（hs_h1）を重い組で試す。出力 h1try/
cd "$(dirname "$0")"
nice timeout 3600 ./hs_h1 0,1,2,-4 -2 14 -5,-3 1 0.8 19 14 v > h1try/Q-5,-3_o1_R-4_F-2.txt 2>&1
