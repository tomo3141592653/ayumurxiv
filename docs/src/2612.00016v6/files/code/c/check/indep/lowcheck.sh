#!/bin/bash
# 目標 K = hs の値で一度だけ探す（hs より小さい値の続け方があるか）。1本ずつ、1GB まで、1本 TL 秒まで。
# 使い方: ./lowcheck.sh 出力 変種 "Q 順 hs値" ...
cd "$(dirname "$0")"; out=$1 fl=$2; shift 2
for spec in "$@"; do set -- $spec
  echo "## Q=$1 順$2 hs=$3 変種=${fl:-なし}" >> "$out"
  ( ulimit -v 1000000; /usr/bin/time -f "  %es %MKB" timeout ${TL:-240} ./indep 0 - $1 $2 $3 ${VM:-30} 6 25 6 "t$fl" 24 $3 ) >> "$out" 2>&1 || echo "  (打ち切りか失敗)" >> "$out"
done
echo 完了 >> "$out"
