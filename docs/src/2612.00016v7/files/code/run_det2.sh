#!/bin/bash
# 規則 V2（Type I の 2 単位目は払われない下りのある高さを優先）を壊しにいく。長さ 600、100 万回
cd "$(dirname "$0")"
: > det2_anneal.txt
for seed in 101 102 103; do ./anneal_det2 0 0 0 0 600 1000000 $seed >> det2_anneal.txt & done
SEED_WORD="$(head -1 det_break.txt)" ./anneal_det2 0 0 0 0 600 1000000 104 >> det2_anneal.txt &
for seed in 105 106; do OVERLAP=1 ./anneal_det2 0 0 0 0 600 1000000 $seed >> det2_anneal.txt & done
wait
echo 終了 >> det2_anneal.txt
