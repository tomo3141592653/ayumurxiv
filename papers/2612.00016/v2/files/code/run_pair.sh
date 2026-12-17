#!/bin/bash
# Type I（p）と Type II（p+J）の組を壊しにいく焼きなまし。結果は pair_anneal.txt
cd "$(dirname "$0")"
: > pair_anneal.txt
i=0
for j in -6 -4 -2 -3 -5; do
  for k in 1 2; do
    i=$((i+1))
    seedw=$(awk '{print $NF}' tok_anneal.txt | grep '^[+-]*$' | sed -n "${k}p" | cut -c1-300)
    ( PAIRJ=$j SEED_WORD="$seedw" nice -n 10 ./anneal_pair -5 -1 1 1 300 3000000 $((i*17+1)) >> pair_anneal.txt ) &
  done
done
wait
