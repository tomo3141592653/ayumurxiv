#!/bin/bash
# Type I の部分窓の下限を壊しにいく。[p−5,p−2] ≥ 4 と [p−4,p−2] ≥ 2。結果は sub_anneal.txt
cd "$(dirname "$0")"
: > sub_anneal.txt
i=0
for cfg in "-5 -2 4" "-4 -2 2"; do
  set -- $cfg
  for seedw in "$(cat agy_w84.txt)" "$(sed -n 1p bd_words.txt)" "$(cat agy_adj97.txt)" ""; do
    i=$((i+1))
    ( SA=$1 SB=$2 NEED=$3 SEED_WORD="$seedw" nice -n 10 ./anneal_sub -5 -1 1 1 300 4000000 $((i*31+3)) >> sub_anneal.txt ) &
  done
done
wait
