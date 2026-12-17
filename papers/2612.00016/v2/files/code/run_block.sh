#!/bin/bash
# (Block) を壊しにいく焼きなまし。結果は block_anneal.txt
cd "$(dirname "$0")"
: > block_anneal.txt
i=0
for seedw in "$(cat agy_w84.txt)" "$(sed -n 1p sub_break.txt)" "$(sed -n 2p chainh2_words.txt)" "$(cat agy_a_counter.txt | head -1)" "$(cat agy_e_counter.txt | head -1)" ""; do
  for L in 200 500; do
    i=$((i+1))
    ( SEED_WORD="$seedw" nice -n 10 ./anneal_block -5 -1 1 1 $L 5000000 $((i*41+9)) >> block_anneal.txt ) &
  done
done
wait
