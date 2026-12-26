#!/bin/bash
# Type I の鎖の部分鎖 [x,y]（長さ KMIN 以上）で 2k − cap([x−5, y−1]) を最大にする焼きなまし。結果は chainh_anneal.txt
cd "$(dirname "$0")"
: > chainh_anneal.txt
i=0
for km in 2 3; do
  for seedw in "$(sed -n 2p chainc_words.txt)" "$(sed -n 3p chainc_words.txt)" "$(cat agy_adj97.txt)"; do
    i=$((i+1))
    ( KMIN=$km SEED_WORD="$seedw" nice -n 10 ./anneal_chainc -5 -1 1 1 500 1500000 $((i*7+3)) >> chainh_anneal.txt ) &
  done
done
wait
