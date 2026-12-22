#!/bin/bash
# Type I の部分窓 [p+SA, p+SB] ごとの Σ c′ の最小を焼きなましで探す（NEED=20 で、最小 = 20 − 不足の最大）。結果は sub2_anneal.txt
cd "$(dirname "$0")"
: > sub2_anneal.txt
i=0
for cfg in "-5 -1" "-4 -1" "-4 -2" "-6 -1" "-3 -1" "-5 -3" "-6 -2" "-3 -2"; do
  set -- $cfg
  for seedw in "$(cat agy_w84.txt)" "$(sed -n 1p sub_break.txt)"; do
    i=$((i+1))
    ( SA=$1 SB=$2 NEED=20 SEED_WORD="$seedw" nice -n 10 ./anneal_sub -5 -1 1 1 300 4000000 $((i*37+11)) >> sub2_anneal.txt ) &
  done
done
wait
