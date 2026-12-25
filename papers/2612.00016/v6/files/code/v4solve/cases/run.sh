#!/bin/bash
# (B_1°) を下の送り手で分けた形を、みつごの証明器（c/back/hs_e3、中身は変えていない）で回す。使い方: run.sh 名 REQ FORB K [打ち切り秒=50] [並列=2] [記憶GB=0.5]
cd "$(dirname "$0")"; mkdir -p $1; export N=$1 R=$2 F=$3 K=$4 TL=${5:-50} GB=${7:-0.5} H=../../c/back/hs_e3
python3 - "$R" <<'P' | xargs -P${6:-2} -L1 bash -c 'f=$N/Q$0_o$1.txt; grep -q "^REQ" $f 2>/dev/null && exit 0; q=${0//[^,]/}; a=19; [ ${#q} -ge 2 ] && a=17; [ $0 = - ] && a=3; { sha256sum $H | cut -c1-16; nice timeout $TL $H $R $F $K $0 $1 $GB $a 1 v; } > $f 2>&1; true'
import sys
from itertools import combinations
r=set(map(int,sys.argv[1].split(",")))
for n in range(7):
    for c in combinations([h for h in range(-6,0) if h not in r],n):
        for o in (1,2): print(",".join(map(str,c)) or "-",o)
P
echo "$N: 終わった $(grep -l '^REQ' $N/*.txt | wc -l) / $(ls $N/*.txt | wc -l)、K 以上 $(grep -l '以上' $N/*.txt | wc -l)、到達 $(grep -l '到達' $N/*.txt | wc -l)"
