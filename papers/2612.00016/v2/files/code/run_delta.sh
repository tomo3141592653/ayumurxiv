#!/bin/bash
# 上から高さ h₀ までの和 Δ = Σ_{h≥h₀}(2D₂−4D₀−D₁) の最大を探す。1 本は agy の長さ 40 の語から、1 本は既定の種から
cd "$(dirname "$0")"
: > delta.txt
SEED_WORD="-+-+-+-+-+-++---+++-++--++-+++--++++-+++" ./anneal_delta 1 0 600 1500000 51 >> delta.txt &
./anneal_delta 1 0 600 1500000 52 >> delta.txt &
wait
echo 終了 >> delta.txt
