#!/bin/bash
# 値 9・10 に届くかの試し。本番の xargs の並列を1つ借りて1本ずつ回し、終わったら返す。使い方: ./probe9.sh 出力 "M 9 -" "R 10 -" …
cd "$(dirname "$0")"; out=$1; shift
X=$(pgrep -o -f '^xargs -r -P3 -L1 sh -c'); [ -n "$X" ] && kill -USR2 "$X"
while [ "$(pgrep -c -f '^\./back1_v')" -ge 3 ]; do sleep 5; done
for a in "$@"; do set -- $a; nice timeout 1500 ./back1_v6 $1 $2 $3 0 5 >> "$out"; echo "済 $a rc $?" >> "$out"; done
[ -n "$X" ] && kill -USR1 "$X" 2>/dev/null; exit 0
