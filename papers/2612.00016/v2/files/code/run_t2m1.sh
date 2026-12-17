#!/bin/bash
# p−1 が Type II の Type I（[p−6,p−2] に Type II なし）で Σ_{p−5}^{p−1} c を最小にする（NEED=20、最小 = 20 − 不足）。結果は t2m1_anneal.txt
cd "$(dirname "$0")"
: > t2m1_anneal.txt
i=0
for seedw in "$(cat agy_w84.txt)" "$(sed -n 1p sub_break.txt)" "$(awk '{print $NF}' tok_anneal.txt | grep '^[+-]*$' | head -1)" "$(awk '{print $NF}' ns3_anneal.txt | grep '^[+-]*$' | head -1 | cut -c1-300)" "" ""; do
  i=$((i+1))
  ( T2M1=1 SA=-5 SB=-1 NEED=20 SEED_WORD="$seedw" nice -n 10 ./anneal_sub -5 -1 1 1 300 5000000 $((i*43+5)) >> t2m1_anneal.txt ) &
done
wait
