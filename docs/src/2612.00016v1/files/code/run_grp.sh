#!/bin/bash
# 版 2 の仮定（三人の群・連続三つ・組）を c′ で焼きなます。結果は grp_anneal.txt（行頭に GRP）
cd "$(dirname "$0")"
: > grp_anneal.txt
i=0
for G in "1,3" "1,4" "2,3" "2,4" "3,4" "1,2" "1" "2" "4"; do
  i=$((i+1))
  case $G in 1) seed=p8c_seed_G1.txt;; 2) seed=p8c_G2_11.txt;; 4) seed=p8c_G4_9.txt;; *) seed=p8c_G3_break.txt;; esac
  ( r=$(GRP=$G SA=-5 SB=-1 NEED=60 SEED_WORD="$(cat $seed)" nice -n 10 ./anneal_p8c -5 -1 1 1 400 10000000 $((i*89+17))); echo "GRP=$G $r" >> grp_anneal.txt ) &
  if (( i % 4 == 0 )); then wait; fi
done
wait
