#!/bin/bash
# start_split_x.sh の片の順を逆にした写し（12/24、同じ組を前から回す流れと別のフォルダで出会うため）。環境変数 WAITPID の処理が終わるのを待ってから始める
# 環境変数 X に足して分ける高さ（例 X=-6,-1）。(C) 14 で打ち切りになった組 (Q, 順) を分けて回す。h−1∈Q・h∉Q・h<0 の高さ h を、T_1 に入れる（REQ）と入れない（FORB）に分ける。
# Q にない高さは T_2 でないので、T_1 か T_1 でないかの2つで尽きる。使い方: start_split.sh Q 順 [Q 順 …]。出力 split14/Q…_o…_R…_F….txt。環境変数 BIN=証明器（既定 ./hs_e3）、OUT=出力フォルダ、M=表の GB（既定 0.8）
cd "$(dirname "$0")"; B=${BIN:-./hs_e3} D=${OUT:-split14} M=${M:-0.8}; mkdir -p "$D"
VER="$B $(sha256sum < "$B" | cut -c1-16) $(cat hs.cpp hier.h canon2.h chain.h common2.h | sha256sum | cut -c1-16)"
[ -n "$WAITPID" ] && while kill -0 "$WAITPID" 2>/dev/null; do sleep 30; done
while [ $# -ge 2 ]; do Q=$1 O=$2; shift 2
python3 - "$Q" <<'PY' | tac | while read R F; do
import sys, itertools, os
Q={int(v) for v in sys.argv[1].split(',')}
H=[h for h in range(-5,0) if h-1 in Q and h not in Q]+[int(v) for v in os.environ.get("X","").split(",") if v]
for bits in itertools.product((0,1),repeat=len(H)):
    r=['0','1','2']+[str(h) for h,b in zip(H,bits) if b]; f=[str(h) for h,b in zip(H,bits) if not b]
    print(",".join(r), ",".join(f) or "-")
PY
  f="$D/Q${Q}_o${O}_R${R}_F${F}.txt"; grep -q '^REQ' "$f" 2>/dev/null && continue
  while t=$((10#$(date +%H%M))); [ $t -ge 220 ] && [ $t -lt 330 ]; do sleep 60; done  # 2:20〜3:30 は夜の写真処理（3〜4GB）の時間なので新しく始めない（12/24 本体）
  { echo "版 $VER"; nice timeout ${TL:-7200} "$B" "$R" "$F" 14 "$Q" "$O" "$M" ${A:-19} 14 v; } > "$f" 2>&1
done; done
