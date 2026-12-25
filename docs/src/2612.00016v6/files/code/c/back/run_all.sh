#!/bin/bash
# T_2 ∩ [x−6, x−1] − x の 64 通り（REQ にある高さは T_2 に入らないので除く）× 順 2 を回す。使い方: ./run_all.sh REQ FORB K 出力フォルダ [並列=3] [GB=1.5]。出力ファイルがある組は飛ばす（途中で止めたときは、行頭 REQ の無いファイルを消してからやり直す）。7つ目に何か書くと逆順。下限の種類は Q の個数で選ぶ（1つまで 3、2つ 19、3つ以上 17。どれも健全）。環境変数 A=下限の種類を固定、TL=1本の打ち切り秒（既定 3000。打ち切ると REQ 行が出ない）。目標 K だけを試す
cd "$(dirname "$0")"; R=$1 F=$2 K=$3 O=$4 P=${5:-3} M=${6:-1.5}; export REV=$7 REQS=$1; export VER="${BIN:-./hs} $(sha256sum < "${BIN:-./hs}" | cut -c1-16) $(cat hs.cpp hier.h canon2.h chain.h common2.h | sha256sum | cut -c1-16)"; mkdir -p "$O"
python3 - <<'PY' | if [ -n "$REV" ]; then tac; else cat; fi | xargs -P"$P" -L1 bash -c 'f="'"$O"'/Q$0_o$1.txt"; ( set -C; : > "$f" ) 2>/dev/null && { echo "版 $VER"; q=${0//[^,]/}; a=19; [ ${#q} -ge 2 ] && a=17; [ ${#q} -eq 0 ] && a=3; a=${A:-$a}; nice timeout ${TL:-3000} ${BIN:-./hs} '"$R $F $K"' $0 $1 '"$M"' '"\$a $K"' v; } > "$f" 2>&1'
from itertools import combinations
import os
H=[h for h in range(-6,0) if str(h) not in os.environ['REQS'].split(',')]
for r in range(len(H)+1):
    for c in combinations(H,r):
        for o in (1,2): print(",".join(map(str,c)) or "-",o)
PY
