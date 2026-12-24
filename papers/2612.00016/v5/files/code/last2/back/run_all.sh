#!/bin/bash
# T_2 ∩ [x+LO−1, x−1] − x の全部（REQ の高さを除く）× 順 2 を回す。c/back/run_all.sh の、Q の範囲と実行ファイルを引数にした版。
# 使い方: ./run_all.sh BIN LO REQ FORB K 出力フォルダ [並列=1] [GB=0.5]。環境変数 TL=1本の打ち切り秒（既定 3000）、FROM=始めの目標（既定 K）。出力のある組は飛ばす
cd "$(dirname "$0")"; B=$1 LO=$2 R=$3 F=$4 K=$5 O=$6 P=${7:-1} M=${8:-0.5}; export REQS=$R LO
export VER="$B $(sha256sum < "$B" | cut -c1-16) $(cat hs.cpp hier.h canon2.h chain.h common2.h | sha256sum | cut -c1-16)"; mkdir -p "$O"
python3 - <<'PY' | xargs -P"$P" -L1 bash -c 'f="'"$O"'/Q$0_o$1.txt"; ( set -C; : > "$f" ) 2>/dev/null && { echo "版 $VER"; q=${0//[^,]/}; a=19; [ ${#q} -ge 2 ] && a=17; [ ${#q} -eq 0 ] && a=3; timeout ${TL:-3000} '"$B $R $F $K"' $0 $1 '"$M"' $a '"${FROM:-$K}"' v; } > "$f" 2>&1'
from itertools import combinations
import os
H=[h for h in range(int(os.environ['LO'])-1,0) if str(h) not in os.environ['REQS'].split(',')]
for r in range(len(H)+1):
    for c in combinations(H,r):
        for o in (1,2): print(",".join(map(str,c)) or "-",o)
PY
echo "終わり $O $(date '+%F %T')"
