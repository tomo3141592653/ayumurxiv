#!/bin/bash
# c′ で余裕 1 の組（差 1, 2, 4）を、前回の最良語から長く焼きなます。結果は p8c3_anneal.txt
cd "$(dirname "$0")"
: > p8c3_anneal.txt
i=0
for G in 1 2 4; do
  i=$((i+1))
  ( PAIRG=$G SA=-5 SB=-1 NEED=40 SEED_WORD="$(cat p8c_seed_G$G.txt)" nice -n 10 ./anneal_p8c -5 -1 1 1 400 12000000 $((i*97+13)) >> p8c3_anneal.txt ) &
done
wait
