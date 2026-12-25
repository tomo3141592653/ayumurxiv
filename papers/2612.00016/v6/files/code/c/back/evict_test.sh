#!/bin/bash
# 追い出し式の表（hs_h1）の検査: 目標を 1 から上げて最小の値（到達）を出し、旧版 hs_e3（大きい表）と、hs_h1 のごく小さい表（追い出しが頻繁）で一致を見る。使い方: ./evict_test.sh >> evict_test.txt（済んだ行は飛ばす。並列は P、既定 2）
cd "$(dirname "$0")"
for R in "0 -" "0,1 -1" "0,1 -" "-1,0,1 -"; do for Q in - -6 -5 -4 -3 -2 -6,-3 -5,-3 -4,-2 -5,-4,-2; do for o in 1 2; do echo "$R $Q $o"; done; done; done | while read a b c d; do grep -q "^REQ=$a FORB=$b Q=$c 順$d 旧\[下" evict_test.txt 2>/dev/null || echo "$a $b $c $d"; done |
xargs -P${P:-2} -L1 bash -c 'r=$(timeout 300 ./hs_e3 $0 $1 12 $2 $3 0.3 19 | tail -1 | grep -oE "下限 [0-9]+[^ ]*"); s=$(timeout 600 ./hs_h1 $0 $1 12 $2 $3 0.0005 19 | tail -1 | grep -oE "下限 [0-9]+[^ ]*|表あふれ [0-9]+"| tr "\n" " "); echo "REQ=$0 FORB=$1 Q=$2 順$3 旧[$r] 新小表[$s]"'
