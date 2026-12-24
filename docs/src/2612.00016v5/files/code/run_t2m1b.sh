#!/bin/bash
# p−1 が Type II の Type I で、高さごとの c の最小（p−2, p−3, [p−3,p−2], [p−5,p−3]）を焼きなましで。結果は t2m1b_anneal.txt
cd "$(dirname "$0")"
: > t2m1b_anneal.txt
i=0
for cfg in "-2 -2" "-3 -3" "-3 -2" "-5 -3" "-1 -1" "-4 -2"; do
  set -- $cfg
  for seedw in "$(cat t2m1_min.txt)" ""; do
    i=$((i+1))
    ( T2M1=1 SA=$1 SB=$2 NEED=20 SEED_WORD="$seedw" nice -n 10 ./anneal_sub -5 -1 1 1 300 4000000 $((i*47+13)) >> t2m1b_anneal.txt ) &
  done
done
wait
