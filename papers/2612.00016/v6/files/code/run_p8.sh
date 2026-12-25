#!/bin/bash
# Type II なしの組 (p, p+G) と連続三つ（G=0）の和集合 [p−5, top−1] の Σc の最小を焼きなましで探す。結果は p8_anneal.txt
cd "$(dirname "$0")"
: > p8_anneal.txt
i=0
for G in 3 1 2 0; do
  for seedw in "$(cat p3_tight.txt)" "$(cat agy_w84.txt)"; do
    i=$((i+1))
    ( PAIRG=$G SA=-5 SB=-1 NEED=30 SEED_WORD="$seedw" nice -n 10 ./anneal_p8 -5 -1 1 1 300 3000000 $((i*41+7)) >> p8_anneal.txt ) &
    if (( i % 4 == 0 )); then wait; fi
  done
done
wait
