#!/bin/bash
# 枝の数え上げつきのなぞり（珍しい枝に当たった語を優先して変える）。1 本ずつ
cd "$(dirname "$0")/.."; prlimit --core=1:1 --pid $$; S=${1:-1}; T=${2:-50}
i=0; while read -r a; do i=$((i+1)); RARE=200 timeout $((T+12)) ./check/ws_tab guide $a pool.txt bits=20 secs=$T seed=$((S*10+i)) > check/cov_s${S}_$i.txt 2>&1 || echo "戻り値 $?" >> check/cov_s${S}_$i.txt; done <<'L'
-5 -2,0,1 -1
-6 -2,0,1 -1
-7 -3,0,1 -1,-2
-5 0,1,2 -
-5 -2,-1,0,1 -
-5 0,1 -
L
