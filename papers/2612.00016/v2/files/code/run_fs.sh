#!/bin/bash
# FS(5)（窓 [P−5,P−1]）を焼きなましで壊しにいく。結果は fs_anneal.txt
cd "$(dirname "$0")"
: > fs_anneal.txt
i=0
for seedw in "" "$(cat agy_adj97.txt)" "$(cat agy_ord_break.txt | head -1 | awk '{print $NF}')" "$(cat agy_v3_break.txt | head -1 | awk '{print $NF}')"; do
  for s in 1 2; do
    i=$((i+1))
    ( SEED_WORD="$seedw" nice -n 10 ./anneal_fs -5 -1 0 0 400 1500000 $((s*7+i)) >> fs_anneal.txt ) &
  done
done
wait
echo 完了 >> fs_anneal.txt
