#!/bin/bash
# 三人 (0,1,4)・(0,2,4)（最小 15）を前回の最良語から長く焼きなます。結果は tri2_anneal.txt
cd "$(dirname "$0")"
: > tri2_anneal.txt
i=0
for G in "1,4" "2,4" "1,4" "2,4"; do
  i=$((i+1))
  if (( i <= 2 )); then seed=grp_seed_${G/,/_}.txt; else seed=p8c_G4_9.txt; fi
  ( r=$(GRP=$G SA=-5 SB=-1 NEED=60 SEED_WORD="$(cat $seed)" nice -n 10 ./anneal_p8c -5 -1 1 1 400 15000000 $((i*101+29))); echo "GRP=$G $r" >> tri2_anneal.txt ) &
done
wait
