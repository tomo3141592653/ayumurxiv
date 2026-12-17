#!/bin/bash
# 重みつき (Block′) を壊しにいく焼きなまし。結果は blockw_anneal.txt
cd "$(dirname "$0")"
: > blockw_anneal.txt
i=0
for seedw in "$(sed -n 1p agy_i1_break.txt)" "$(sed -n 2p agy_i1_break.txt)" "$(cat agy_w84.txt)" "$(sed -n 1p sub_break.txt)" "$(cat t2m1_min.txt)" ""; do
  for L in 150 300; do
    i=$((i+1))
    ( SEED_WORD="$seedw" nice -n 10 ./anneal_blockw -5 -1 1 1 $L 5000000 $((i*53+17)) >> blockw_anneal.txt ) &
  done
done
wait
