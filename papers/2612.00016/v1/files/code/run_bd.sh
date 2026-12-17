#!/bin/bash
# 有界な赤字 max S(a,b) を壊しにいく焼きなまし。結果は bd_anneal.txt
cd "$(dirname "$0")"
: > bd_anneal.txt
i=0
for seedw in "$(cat agy_w84.txt)" "$(cat ab_fail.txt | grep -o '[+-]\{10,\}' | head -1)" "$(cat agy_adj97.txt)" "" ; do
  for L in 200 600; do
    i=$((i+1))
    ( SEED_WORD="$seedw" nice -n 10 ./anneal_bd -5 -1 1 1 $L 4000000 $((i*29+7)) >> bd_anneal.txt ) &
  done
done
wait
