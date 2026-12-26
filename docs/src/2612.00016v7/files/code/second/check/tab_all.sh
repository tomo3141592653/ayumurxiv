#!/bin/bash
# 表の検査を順に: 探索で表を埋め、同じ (Q, 順) の本物の語の道の上の状態に下限を当てる
cd "$(dirname "$0")/.."; prlimit --core=1:1 --pid $$
while read -r lo req forb q o k; do
  echo "== LO=$lo REQ=$req FORB=$forb Q=$q 順$o K=$k"
  timeout 100 ./check/ws_tab $lo $req $forb $q $o $k bits=22 tab=pool.txt secs=25 seed=$RANDOM 2>&1 | grep -E "^LO|なぞり|表の|切れた|止まった" | cut -c1-250
done
