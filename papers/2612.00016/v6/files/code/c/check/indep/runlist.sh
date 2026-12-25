#!/bin/bash
# 使い方: ./runlist.sh 出力 REQ VMAX JMAX BMAX FMAX Q... （各 Q で順1・順2。1本ずつ、1GB まで）
cd "$(dirname "$0")"; out=$1 R=$2 V=$3 J=$4 B=$5 F=$6; shift 6
for q in "$@"; do for o in 1 2; do
  ( ulimit -v 1000000; /usr/bin/time -f "  %es %MKB" timeout ${TL:-900} ./indep $R - $q $o ${KM:-12} $V $J $B $F t ) >> "$out" 2>&1 || echo "  (失敗 REQ=$R Q=$q 順$o)" >> "$out"
done; done
echo 完了 >> "$out"
