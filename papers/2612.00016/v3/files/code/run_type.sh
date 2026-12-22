#!/bin/bash
# 型ごとの送り先の規則 R(−4,−1; 1,1) を壊しにいく（長さ 600、100 万回、種 4 本＋長さ 40 の語から 2 本）
cd "$(dirname "$0")"
: > type_anneal.txt
for seed in 71 72 73 74; do ./anneal_type -4 -1 1 1 600 1000000 $seed >> type_anneal.txt & done
for seed in 75 76; do SEED_WORD="-+-+-+-+-+-++---+++-++--++-+++--++++-+++" ./anneal_type -4 -1 1 1 600 1000000 $seed >> type_anneal.txt & done
wait
echo 終了 >> type_anneal.txt
