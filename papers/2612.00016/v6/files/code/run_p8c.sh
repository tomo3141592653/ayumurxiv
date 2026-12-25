#!/bin/bash
# Type II を許した c′ で、組 (p, p+G)・連続三つ（G=0）の和集合 [p−5, top−1] の最小を、仕掛けの部品つきで焼きなます。結果は p8c_anneal.txt
cd "$(dirname "$0")"
: > p8c_anneal.txt
i=0
for G in 3 1 2 0 4 3; do
  i=$((i+1))
  if (( i % 2 )); then seedw="$(sed -n 1p agy_i1_break.txt)"; else seedw="$(sed -n 2p agy_i1_break.txt)"; fi
  ( PAIRG=$G SA=-5 SB=-1 NEED=40 SEED_WORD="$seedw" nice -n 10 ./anneal_p8c -5 -1 1 1 300 6000000 $((i*61+5)) >> p8c_anneal.txt ) &
  if (( i % 3 == 0 )); then wait; fi
done
wait
