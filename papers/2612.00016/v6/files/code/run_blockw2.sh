#!/bin/bash
# 重みつき (Block′) を壊しにいく焼きなまし（仕掛けの部品の差し込みつき）。結果は blockw2_anneal.txt
cd "$(dirname "$0")"
: > blockw2_anneal.txt
i=0
for seedw in "$(sed -n 1p agy_i1_break.txt)" "$(sed -n 2p agy_i1_break.txt)" "$(cat agy_w84.txt)" "$(sed -n 1p sub_break.txt)" "$(cat t2m1_min.txt)" ""; do
  for L in 100 200; do
    i=$((i+1))
    ( SEED_WORD="$seedw" nice -n 10 ./anneal_blockw -5 -1 1 1 $L 8000000 $((i*59+23)) >> blockw2_anneal.txt ) &
  done
done
wait
