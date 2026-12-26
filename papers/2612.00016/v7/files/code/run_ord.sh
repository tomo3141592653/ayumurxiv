#!/bin/bash
# agy の 5 段の送り方 Order(−2,−3,−4,−1) を壊しにいく（規則 0 なし 4 本、あり 2 本。長さ 800、200 万回）
cd "$(dirname "$0")"
: > ord_anneal.txt
for seed in 131 132 133; do ./anneal_ord 0 0 0 0 800 2000000 $seed >> ord_anneal.txt & done
SEED_WORD="-+-+-+-+-+-++---+++-++--++-+++--++++-+++" ./anneal_ord 0 0 0 0 800 2000000 134 >> ord_anneal.txt &
for seed in 135 136; do RULE0=1 ./anneal_ord 0 0 0 0 800 2000000 $seed | sed 's/^/規則0あり /' >> ord_anneal.txt & done
wait
echo 終了 >> ord_anneal.txt
