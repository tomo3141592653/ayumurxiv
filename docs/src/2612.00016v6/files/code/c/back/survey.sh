#!/bin/bash
# 128 本を SEC 秒ずつ試し、届いた K と手間を survey/ と survey.txt に出す。使い方: BIN=./hs_c7 ./survey.sh 秒
cd "$(dirname "$0")"; export SEC=${1:-20}
python3 -c "
from itertools import combinations
for r in range(7):
    for c in combinations(range(-6,0),r):
        for o in (1,2): print(','.join(map(str,c)) or '-',o)" | xargs -P3 -L1 bash -c 'nice timeout $SEC ${BIN:-./hs} 0,1,2 - 14 $0 $1 0.5 3 1 v > survey/Q$0_o$1.txt 2>&1; true'
for f in survey/*; do echo "$(basename $f .txt) $(grep -E 'まで無し|^REQ' $f | tail -1 | cut -c1-90)"; done > survey.txt
