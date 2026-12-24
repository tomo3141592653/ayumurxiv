#!/bin/bash
# run_chainh.sh の続き: 長さ 300 以下、500 万回、前回の最良語と組み込みの種から。結果は chainh2_anneal.txt
cd "$(dirname "$0")"
: > chainh2_anneal.txt
i=0
for km in 2 3; do
  best=$(grep "KMIN=$km" chainh_anneal.txt | sort -t' ' -k3 -n -r | head -1 | awk '{print $NF}' | cut -c1-300)
  for seedw in "$best" "" "" "$(cat agy_adj97.txt)"; do
    i=$((i+1))
    ( KMIN=$km SEED_WORD="$seedw" nice -n 10 ./anneal_chainc -5 -1 1 1 300 5000000 $((i*13+5)) >> chainh2_anneal.txt ) &
  done
done
wait
