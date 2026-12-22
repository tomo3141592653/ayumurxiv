#!/bin/bash
# c ごとの上からの和の最大。c=p/q で f ∝ (2q−p)D₂ − pD₀ − (p−q)D₁: 4/3 → 2,4,1  5/4 → 3,5,1  6/5 → 4,6,1  7/5 → 3,7,2
cd "$(dirname "$0")"
: > deltaw.txt
for wt in 2,4,1 3,5,1 4,6,1 3,7,2; do
  for seed in 61 62; do
    (echo -n "重み $wt: "; WEIGHTS=$wt SEED_WORD="-+-+-+-+-+-++---+++-++--++-+++--++++-+++" ./anneal_deltaw 1 0 400 600000 $seed) >> deltaw.txt &
  done
done
wait
echo 終了 >> deltaw.txt
