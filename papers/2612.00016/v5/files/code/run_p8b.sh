#!/bin/bash
# 組 (p, p+G) の和集合の最小を、前回の最良語と agy の語を種に長めに焼きなます。結果は p8b_anneal.txt
cd "$(dirname "$0")"
: > p8b_anneal.txt
i=0
for G in 1 2 4 1 2 4; do
  i=$((i+1))
  if [ -f p8_seed_G$G.txt ] && (( i <= 3 )); then seedw="$(cat p8_seed_G$G.txt)"; else seedw="$(sed -n 1p agy_i1_break.txt)"; fi
  ( PAIRG=$G SA=-5 SB=-1 NEED=40 SEED_WORD="$seedw" nice -n 10 ./anneal_p8 -5 -1 1 1 400 8000000 $((i*53+3)) >> p8b_anneal.txt ) &
  if (( i % 3 == 0 )); then wait; fi
done
wait
