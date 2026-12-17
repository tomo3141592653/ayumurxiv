#!/bin/bash
# R(−5,−1;1,1) の Hall 条件を焼きなましで壊しにいく。結果は r5_anneal.txt
cd "$(dirname "$0")"
: > r5_anneal.txt
i=0
for seedw in "" "$(cat fs_break1.txt)" "$(cat agy_adj97.txt)" "$(cat agy_ord_break.txt | head -1 | awk '{print $NF}')"; do
  for s in 1 2; do
    i=$((i+1))
    ( SEED_WORD="$seedw" nice -n 10 ./anneal_type -5 -1 1 1 400 1500000 $((s*11+i)) >> r5_anneal.txt ) &
  done
done
wait
echo 完了 >> r5_anneal.txt
